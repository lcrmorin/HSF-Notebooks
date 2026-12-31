"""Execute lessons in fresh kernels and record their actual environments.

Example (with notebook dependencies and a Python kernel installed)::

    python scripts/execute_notebooks.py --kernel hsf-notebooks --jobs 2

The default toolbox source is the absolute sibling QuantToolBox/src checkout.
Successful runs replace notebook outputs; failed runs preserve the original
notebook and save a partial copy alongside the JSON report. Use --pattern to
rerun a subset. Use --installed to test the package installed in the kernel,
and --output-dir for an execution that leaves the source notebooks untouched.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile
import textwrap
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_TOOLBOX_SOURCE = (ROOT.parent / "QuantToolBox" / "src").resolve()
ENVIRONMENT_MIME = "application/vnd.hsf.execution-environment+json"
PACKAGES = (
    "quanttoolbox",
    "numpy",
    "scipy",
    "pandas",
    "matplotlib",
    "nbformat",
    "nbclient",
    "ipykernel",
    "openpyxl",
    "xlrd",
    "csaps",
    "scikit-learn",
    "pyproj",
    "basemap",
    "cvxpy",
    "qpsolvers",
    "statsmodels",
    "numdifftools",
    "skfolio",
    "PyPortfolioOpt",
    "osqp",
)


def _source_hash(notebook):
    """Hash cell types and source text, independently of outputs and timing."""
    sources = [
        {"cell_type": cell.cell_type, "source": cell.source} for cell in notebook.cells
    ]
    return hashlib.sha256(
        json.dumps(sources, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()


def _notebook_label(path):
    try:
        return path.relative_to((ROOT / "notebooks" / "hsf").resolve()).as_posix()
    except ValueError:
        return path.name


def _discover_notebooks(patterns, kind):
    root = ROOT / "notebooks" / "hsf"
    paths = {
        path for pattern in patterns for path in root.glob(pattern) if path.is_file()
    }
    if kind != "use-case":
        paths.update(
            path
            for pattern in patterns
            for path in (root / "implementations").glob(pattern)
            if path.is_file()
        )
    return sorted(
        path
        for path in paths
        if path.suffix == ".ipynb"
        and (kind == "both" or (path.parent == root) == (kind == "use-case"))
    )


def _atomic_write(path, text):
    """Replace a file only after its complete new contents are on disk."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as handle:
            temporary = Path(handle.name)
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        if path.exists():
            temporary.chmod(path.stat().st_mode & 0o777)
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def _bootstrap_cell(toolbox_source):
    """Create a transient cell whose diagnostics come from the selected kernel."""
    code = f"""\
    def _hsf_capture_execution_environment():
        import hashlib
        import sys
        from importlib.metadata import PackageNotFoundError, version
        from pathlib import Path
        from IPython.display import display

        source = {str(toolbox_source) if toolbox_source is not None else None!r}
        expected = (Path(source) / "quanttoolbox" / "__init__.py").resolve() if source else None
        environment = dict(
            python=sys.version, executable=sys.executable,
            cwd=str(Path.cwd()), expected_toolbox_source=str(expected) if source else None,
            quanttoolbox_source=None, quanttoolbox_source_sha256=None,
            toolbox_hash_scope="quanttoolbox/**/*.py", packages={{}},
            verified=False,
        )
        for name in {PACKAGES!r}:
            try:
                environment["packages"][name] = version(name)
            except PackageNotFoundError:
                environment["packages"][name] = None
        try:
            if expected is not None and not expected.is_file():
                raise RuntimeError(f"Local toolbox checkout is missing: {{expected}}")
            if source:
                sys.path.insert(0, source)
            import quanttoolbox
            imported = Path(quanttoolbox.__file__).resolve()
            environment["quanttoolbox_source"] = str(imported)
            if source is None:
                from importlib.metadata import distribution
                expected = Path(distribution("quanttoolbox").locate_file("quanttoolbox/__init__.py")).resolve()
                environment["expected_toolbox_source"] = str(expected)
            if imported != expected:
                raise RuntimeError(
                    f"Expected local toolbox {{expected}}, imported {{imported}}"
                )
            digest = hashlib.sha256()
            for path in sorted(expected.parent.rglob("*.py")):
                digest.update(path.relative_to(expected.parent).as_posix().encode("utf-8"))
                digest.update(b"\\0")
                digest.update(path.read_bytes())
                digest.update(b"\\0")
            environment["quanttoolbox_source_sha256"] = digest.hexdigest()
            environment["verified"] = True
        except Exception as exc:
            environment["bootstrap_error"] = f"{{type(exc).__name__}}: {{exc}}"
            raise
        finally:
            display({{{ENVIRONMENT_MIME!r}: environment}}, raw=True)

    try:
        _hsf_capture_execution_environment()
    finally:
        del _hsf_capture_execution_environment
    """
    return nbformat.v4.new_code_cell(textwrap.dedent(code))


class _ProvenanceNotebookClient(NotebookClient):
    """Keep the transient bootstrap out of the lesson's execution history."""

    async def async_execute_cell(
        self, cell, cell_index, execution_count=None, store_history=True
    ):
        if cell_index == 0:
            result = await super().async_execute_cell(
                cell, cell_index, execution_count=execution_count, store_history=False
            )
            self.code_cells_executed = 0
            return result
        return await super().async_execute_cell(
            cell,
            cell_index,
            execution_count=execution_count,
            store_history=store_history,
        )


def _kernel_environment(bootstrap):
    for output in bootstrap.get("outputs", []):
        environment = output.get("data", {}).get(ENVIRONMENT_MIME)
        if environment is not None:
            return dict(environment)
    return None


def run_notebook(
    path, kernel, timeout, report_dir, toolbox_source=DEFAULT_TOOLBOX_SOURCE, output_dir=None
):
    start = time.monotonic()
    path, report_dir = Path(path).resolve(), Path(report_dir).resolve()
    if toolbox_source is not None:
        toolbox_source = Path(toolbox_source).resolve()
    notebook, bootstrap, original = None, None, None
    result = {
        "notebook": _notebook_label(path),
        "status": "passed",
        "error": None,
        "environment": None,
        "source_sha256_before": None,
        "source_sha256_after": None,
    }
    stage = "load"
    try:
        original = path.read_bytes()
        notebook = nbformat.reads(original.decode("utf-8"), as_version=4)
        nbformat.validate(notebook)
        result["source_sha256_before"] = _source_hash(notebook)
        for cell in notebook.cells:
            if cell.cell_type == "code":
                cell.outputs = []
                cell.execution_count = None
        bootstrap = _bootstrap_cell(toolbox_source)
        notebook.cells.insert(0, bootstrap)
        stage = "bootstrap"
        try:
            _ProvenanceNotebookClient(
                notebook,
                timeout=timeout,
                kernel_name=kernel,
                resources={"metadata": {"path": str(path.parent)}},
                record_timing=True,
            ).execute()
        finally:
            result["environment"] = _kernel_environment(bootstrap)
            notebook.cells.pop(0)
        environment = result["environment"]
        if environment is None or not environment.get("verified"):
            raise RuntimeError("The kernel did not verify its local toolbox import")
        stage = "save"
        nbformat.validate(notebook)
        if path.read_bytes() != original:
            raise RuntimeError(
                "Notebook changed during execution; original left untouched"
            )
        destination = path if output_dir is None else Path(output_dir) / _notebook_label(path)
        if output_dir is not None and destination.resolve() == path:
            raise ValueError("Choose a separate output directory")
        _atomic_write(destination, nbformat.writes(notebook))
        result["output"] = str(destination)
    except Exception as exc:  # noqa: BLE001 - record failures and continue the batch
        result["status"] = "failed"
        result["error"] = f"{type(exc).__name__}: {exc}"
        if stage == "bootstrap" and (result["environment"] or {}).get("verified"):
            stage = "execution"
        result["error_stage"] = stage
        if notebook is not None:
            stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
            failed_path = report_dir / "failed" / f"{path.stem}-{stamp}{path.suffix}"
            _atomic_write(failed_path, nbformat.writes(notebook))
            result["failed_notebook"] = str(failed_path)
    cells = notebook.cells if notebook is not None else []
    if notebook is not None:
        result["source_sha256_after"] = _source_hash(notebook)
    result["seconds"] = round(time.monotonic() - start, 2)
    result["code_cells"] = sum(c.cell_type == "code" for c in cells)
    result["executed_cells"] = sum(
        c.cell_type == "code" and c.execution_count is not None for c in cells
    )
    result["stderr"] = [
        {"cell": i, "text": output.text}
        for i, cell in enumerate(cells)
        for output in cell.get("outputs", [])
        if output.output_type == "stream" and output.name == "stderr"
    ]
    result["figures"] = sum(
        "image/png" in output.get("data", {})
        for cell in cells
        for output in cell.get("outputs", [])
    )
    return result


def _controller_environment():
    packages = {}
    for name in ("nbformat", "nbclient"):
        try:
            packages[name] = version(name)
        except PackageNotFoundError:
            packages[name] = None
    return {"python": sys.version, "executable": sys.executable, "packages": packages}


def _update_kernel_summary(report):
    """Retain legacy summary keys only when all recorded kernels agree."""
    environments = [item["environment"] for item in report["results"]]
    for key in ("python", "executable", "quanttoolbox_source", "packages"):
        values = [
            environment.get(key) if environment else None
            for environment in environments
        ]
        report[key] = (
            values[0]
            if values and all(value == values[0] for value in values)
            else None
        )


def _positive_integer(value):
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pattern", nargs="+", default=["*.ipynb", "comparisons/*.ipynb"])
    parser.add_argument(
        "--kind", choices=("both", "implementation", "use-case"), default="both"
    )
    parser.add_argument("--jobs", type=_positive_integer, default=2)
    parser.add_argument(
        "--timeout", type=_positive_integer, default=600, help="Seconds per cell"
    )
    parser.add_argument("--kernel", default="python3")
    parser.add_argument("--output-dir", type=Path, help="Write executed copies outside the lesson tree")
    backend = parser.add_mutually_exclusive_group()
    backend.add_argument("--installed", action="store_true", help="Verify a regular kernel installation instead of a checkout")
    backend.add_argument(
        "--toolbox-source",
        type=Path,
        default=DEFAULT_TOOLBOX_SOURCE,
        help="Local toolbox src directory (default: absolute sibling QuantToolBox/src)",
    )
    parser.add_argument(
        "--report", type=Path, default=ROOT / "reports" / "notebook-execution.json"
    )
    args = parser.parse_args(argv)
    if args.output_dir is not None:
        args.output_dir = args.output_dir.resolve()
        if args.output_dir.is_relative_to((ROOT / "notebooks").resolve()):
            parser.error("--output-dir must be outside the source notebook tree")
    args.toolbox_source = None if args.installed else args.toolbox_source.resolve()
    expected = None if args.installed else args.toolbox_source / "quanttoolbox" / "__init__.py"
    if expected is not None and not expected.is_file():
        parser.error(f"Local toolbox checkout is missing: {expected}")
    paths = _discover_notebooks(args.pattern, args.kind)
    if not paths:
        parser.error("No matching notebooks")
    args.report = args.report.resolve()
    args.report.parent.mkdir(parents=True, exist_ok=True)
    previous_report = None
    if args.report.exists():
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        previous_report = args.report.with_name(
            f"{args.report.stem}.pre-run-{stamp}{args.report.suffix}"
        )
        with previous_report.open("xb") as handle:
            handle.write(args.report.read_bytes())
    report = {
        "started_at": datetime.now(timezone.utc).isoformat(),
        "controller": _controller_environment(),
        "environment_source": "kernel",
        "python": None,
        "executable": None,
        "quanttoolbox_source": None,
        "packages": None,
        "expected_toolbox_source": str(expected) if expected else None,
        "toolbox_mode": "installed" if args.installed else "checkout",
        "previous_report": str(previous_report) if previous_report else None,
        "kernel": args.kernel,
        "timeout_seconds_per_cell": args.timeout,
        "results": [],
    }
    _atomic_write(args.report, json.dumps(report, indent=2) + "\n")
    print(f"Running {len(paths)} notebooks; toolbox: {expected or 'kernel installation'}", flush=True)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures = {
            pool.submit(
                run_notebook,
                path,
                args.kernel,
                args.timeout,
                args.report.parent,
                args.toolbox_source,
                args.output_dir,
            ): path
            for path in paths
        }
        for future in as_completed(futures):
            result = future.result()
            report["results"].append(result)
            report["results"].sort(key=lambda item: item["notebook"])
            _update_kernel_summary(report)
            _atomic_write(args.report, json.dumps(report, indent=2) + "\n")
            print(
                f"{len(report['results'])}/{len(paths)} {result['status']} "
                f"{result['notebook']} ({result['seconds']}s, "
                f"{len(result['stderr'])} stderr outputs)",
                flush=True,
            )
    report["finished_at"] = datetime.now(timezone.utc).isoformat()
    _atomic_write(args.report, json.dumps(report, indent=2) + "\n")
    return int(any(item["status"] == "failed" for item in report["results"]))


if __name__ == "__main__":
    sys.exit(main())
