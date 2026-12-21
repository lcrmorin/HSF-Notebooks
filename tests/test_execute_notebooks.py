"""Runner regressions, including isolated real-kernel execution."""

from __future__ import annotations

import importlib.util
import json
import sys
import uuid
from pathlib import Path

import nbformat
import pytest

SPEC = importlib.util.spec_from_file_location(
    "execute_notebooks",
    Path(__file__).resolve().parents[1] / "scripts" / "execute_notebooks.py",
)
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)


@pytest.fixture
def kernel_factory(tmp_path, monkeypatch):
    """Install kernelspecs only inside the test directory, with a hostile import path."""
    data = tmp_path / "jupyter"
    fake_source = tmp_path / "installed-release"
    package = fake_source / "quanttoolbox"
    package.mkdir(parents=True)
    (package / "__init__.py").write_text('__version__ = "wrong-installed-release"\n')
    monkeypatch.setenv("JUPYTER_PATH", str(data))
    monkeypatch.setenv("JUPYTER_RUNTIME_DIR", str(tmp_path / "runtime"))
    monkeypatch.setenv("IPYTHONDIR", str(tmp_path / "ipython"))

    def create(preload=False):
        name = f"hsf-test-{uuid.uuid4().hex}"
        directory = data / "kernels" / name
        directory.mkdir(parents=True)
        argv = [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"]
        if preload:
            argv = [
                sys.executable,
                "-c",
                "import quanttoolbox; from ipykernel.kernelapp import IPKernelApp; "
                "IPKernelApp.launch_instance()",
                "-f",
                "{connection_file}",
            ]
        (directory / "kernel.json").write_text(
            json.dumps(
                {
                    "argv": argv,
                    "display_name": name,
                    "language": "python",
                    "env": {
                        "PYTHONPATH": str(fake_source),
                        "IPYTHONDIR": str(tmp_path / "ipython"),
                    },
                }
            )
        )
        return name

    return create


def _notebook(path, *sources):
    path.parent.mkdir(parents=True, exist_ok=True)
    notebook = nbformat.v4.new_notebook(
        cells=[
            nbformat.v4.new_markdown_cell("# A retained lesson"),
            *[
                nbformat.v4.new_code_cell(
                    source,
                    execution_count=42,
                    outputs=[
                        nbformat.v4.new_output(
                            "stream", name="stdout", text="old output\n"
                        )
                    ],
                )
                for source in sources
            ],
        ]
    )
    nbformat.write(notebook, path)
    return path.read_bytes()


def test_real_kernel_uses_local_checkout_and_reports_its_own_environment(
    tmp_path,
    monkeypatch,
    kernel_factory,
):
    lesson = tmp_path / "project" / "notebooks" / "hsf" / "lesson.ipynb"
    _notebook(
        lesson,
        """import json, sys, numpy, quanttoolbox
from pathlib import Path
print(json.dumps(dict(toolbox=str(Path(quanttoolbox.__file__).resolve()),
                     executable=sys.executable, cwd=str(Path.cwd()),
                     numpy=numpy.__version__)))""",
    )
    report_path = tmp_path / "report.json"
    old_report = '{"previous": "audit evidence"}\n'
    report_path.write_text(old_report)
    elsewhere = tmp_path / "unrelated-working-directory"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    monkeypatch.setattr(runner, "ROOT", tmp_path / "project")
    monkeypatch.setattr(
        runner,
        "_controller_environment",
        lambda: {
            "python": "controller-only version",
            "executable": "/controller/python",
            "packages": {},
        },
    )

    assert (
        runner.main(
            [
                "--pattern",
                "lesson.ipynb",
                "--jobs",
                "1",
                "--timeout",
                "30",
                "--kernel",
                kernel_factory(),
                "--report",
                str(report_path),
            ]
        )
        == 0
    )

    report = json.loads(report_path.read_text())
    result = report["results"][0]
    environment = result["environment"]
    executed = nbformat.read(lesson, as_version=4)
    payload = json.loads(executed.cells[1].outputs[0].text)
    expected = str(
        (runner.DEFAULT_TOOLBOX_SOURCE / "quanttoolbox" / "__init__.py").resolve()
    )
    assert environment["verified"] is True
    assert environment["quanttoolbox_source"] == payload["toolbox"] == expected
    assert environment["executable"] == payload["executable"] == sys.executable
    assert environment["cwd"] == payload["cwd"] == str(lesson.parent.resolve())
    assert environment["packages"]["numpy"] == payload["numpy"]
    assert len(environment["quanttoolbox_source_sha256"]) == 64
    assert report["python"] == environment["python"] != report["controller"]["python"]
    assert report["executable"] != report["controller"]["executable"]
    assert report["packages"] == environment["packages"]
    assert Path(report["previous_report"]).read_text() == old_report
    assert result["source_sha256_before"] == result["source_sha256_after"]
    assert result["code_cells"] == result["executed_cells"] == 1
    assert len(executed.cells) == 2
    assert executed.cells[1].execution_count == 1
    assert all(runner.ENVIRONMENT_MIME not in str(cell) for cell in executed.cells)


def test_failed_bootstrap_preserves_original_and_does_not_run_lesson(
    tmp_path, kernel_factory
):
    source = tmp_path / "broken-toolbox" / "src"
    package = source / "quanttoolbox"
    package.mkdir(parents=True)
    (package / "__init__.py").write_text(
        'raise RuntimeError("broken local checkout")\n'
    )
    lesson, marker = tmp_path / "lesson.ipynb", tmp_path / "must-not-exist.txt"
    original = _notebook(
        lesson, f"from pathlib import Path\nPath({str(marker)!r}).touch()"
    )
    result = runner.run_notebook(
        lesson, kernel_factory(), 30, tmp_path / "reports", source
    )
    assert result["status"] == "failed"
    assert result["error_stage"] == "bootstrap"
    assert "broken local checkout" in result["error"]
    assert result["environment"]["verified"] is False
    assert result["environment"]["executable"] == sys.executable
    assert lesson.read_bytes() == original
    assert not marker.exists()
    assert result["executed_cells"] == 0
    assert result["source_sha256_before"] == result["source_sha256_after"]
    partial = nbformat.read(result["failed_notebook"], as_version=4)
    assert len(partial.cells) == 2
    assert all(runner.ENVIRONMENT_MIME not in str(cell) for cell in partial.cells)


def test_preloaded_release_is_rejected_instead_of_claiming_local_source(
    tmp_path, kernel_factory
):
    lesson = tmp_path / "lesson.ipynb"
    original = _notebook(lesson, "print('must not run')")
    result = runner.run_notebook(
        lesson, kernel_factory(preload=True), 30, tmp_path / "reports"
    )
    assert result["status"] == "failed"
    assert result["error_stage"] == "bootstrap"
    assert "Expected local toolbox" in result["error"]
    assert "installed-release" in result["environment"]["quanttoolbox_source"]
    assert result["environment"]["verified"] is False
    assert lesson.read_bytes() == original
    assert result["executed_cells"] == 0


def test_lesson_error_preserves_original_and_saves_partial_outputs(
    tmp_path, kernel_factory
):
    lesson = tmp_path / "lesson.ipynb"
    original = _notebook(
        lesson,
        "import sys\nprint('new output')\nprint('diagnostic', file=sys.stderr)",
        "raise ValueError('lesson failure')",
        "print('must not run')",
    )
    result = runner.run_notebook(lesson, kernel_factory(), 30, tmp_path / "reports")
    assert result["status"] == "failed"
    assert result["error_stage"] == "execution"
    assert result["environment"]["verified"] is True
    assert lesson.read_bytes() == original
    assert result["code_cells"] == 3
    assert result["executed_cells"] == 2
    assert result["stderr"] == [{"cell": 1, "text": "diagnostic\n"}]
    partial = nbformat.read(result["failed_notebook"], as_version=4)
    assert partial.cells[1].outputs[0].text == "new output\n"
    assert partial.cells[2].outputs[-1].ename == "ValueError"
    assert partial.cells[3].outputs == []
    assert result["source_sha256_before"] == result["source_sha256_after"]


def test_edit_during_execution_is_not_overwritten(tmp_path, kernel_factory):
    lesson = tmp_path / "lesson.ipynb"
    _notebook(
        lesson,
        f"""from pathlib import Path
path = Path({str(lesson)!r})
path.write_bytes(path.read_bytes() + b'\\n')""",
    )
    original = lesson.read_bytes()
    result = runner.run_notebook(lesson, kernel_factory(), 30, tmp_path / "reports")
    assert result["status"] == "failed"
    assert result["error_stage"] == "save"
    assert "changed during execution" in result["error"]
    assert lesson.read_bytes() == original + b"\n"


@pytest.mark.parametrize(
    "option,value",
    [("--jobs", "0"), ("--jobs", "-1"), ("--timeout", "0"), ("--timeout", "-1")],
)
def test_nonpositive_execution_limits_are_rejected(option, value):
    with pytest.raises(SystemExit) as exc:
        runner.main([option, value])
    assert exc.value.code == 2


def test_missing_local_checkout_is_rejected(tmp_path):
    with pytest.raises(SystemExit) as exc:
        runner.main(["--toolbox-source", str(tmp_path / "missing")])
    assert exc.value.code == 2


def test_source_hash_ignores_outputs_but_detects_edits():
    notebook = nbformat.v4.new_notebook(cells=[nbformat.v4.new_code_cell("1 + 1")])
    before = runner._source_hash(notebook)
    notebook.cells[0].execution_count = 1
    notebook.cells[0].outputs = [
        nbformat.v4.new_output("stream", name="stdout", text="2\n")
    ]
    notebook.cells[0].metadata["execution"] = {"iopub.status.busy": "timestamp"}
    assert runner._source_hash(notebook) == before
    notebook.cells[0].source = "1 + 2"
    assert runner._source_hash(notebook) != before


def test_atomic_write_failure_keeps_previous_report(tmp_path, monkeypatch):
    path = tmp_path / "report.json"
    path.write_text("previous audit\n")

    def fail(*args):
        raise OSError("replacement failed")

    monkeypatch.setattr(runner.os, "replace", fail)
    with pytest.raises(OSError, match="replacement failed"):
        runner._atomic_write(path, "new audit\n")
    assert path.read_text() == "previous audit\n"
    assert list(tmp_path.iterdir()) == [path]


def test_summary_does_not_misrepresent_different_kernel_environments():
    report = {
        "results": [
            {
                "environment": {
                    "python": "first",
                    "executable": "/first",
                    "packages": {},
                }
            },
            {
                "environment": {
                    "python": "second",
                    "executable": "/second",
                    "packages": {},
                }
            },
        ]
    }
    runner._update_kernel_summary(report)
    assert report["python"] is None
    assert report["executable"] is None
    assert report["packages"] == {}


def test_pair_discovery_preserves_kind_and_unique_report_labels(tmp_path, monkeypatch):
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    root = tmp_path / "notebooks/hsf"
    _notebook(root / "01_example.ipynb", "x = 1")
    _notebook(root / "implementations/01_example.ipynb", "x = 2")
    _notebook(root / "02_example.ipynb", "x = 3")
    paths = runner._discover_notebooks(["01*"], "both")
    assert [runner._notebook_label(p) for p in paths] == [
        "01_example.ipynb",
        "implementations/01_example.ipynb",
    ]
    assert runner._discover_notebooks(["01*"], "use-case") == [
        root / "01_example.ipynb"
    ]
    assert runner._discover_notebooks(["01*"], "implementation") == [
        root / "implementations/01_example.ipynb"
    ]


def test_dependency_hashes_ignore_outputs_but_detect_helper_edits(
    tmp_path, monkeypatch
):
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    root = tmp_path / "notebooks/hsf"
    path = root / "lesson.ipynb"
    companion = root / "implementations/lesson.ipynb"
    _notebook(path, "value = 1")
    _notebook(companion, "def helper():\n    return 1")
    support = root / "_lesson_support.py"
    support.write_text("# loader\n")
    before = runner._lesson_dependencies(path)
    notebook = nbformat.read(companion, as_version=4)
    notebook.cells[1].outputs = []
    nbformat.write(notebook, companion)
    assert runner._lesson_dependencies(path) == before
    notebook.cells[1].source = "def helper():\n    return 2"
    nbformat.write(notebook, companion)
    assert runner._lesson_dependencies(path) != before
    support.write_text("# changed loader\n")
    assert all(
        runner._lesson_dependencies(path)[key] != value for key, value in before.items()
    )


def test_helper_edit_during_execution_preserves_saved_outputs(
    tmp_path, monkeypatch, kernel_factory
):
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    root = tmp_path / "notebooks/hsf"
    lesson = root / "lesson.ipynb"
    companion = root / "implementations/lesson.ipynb"
    _notebook(companion, "def helper():\n    return 1")
    support = root / "_lesson_support.py"
    support.write_text("# original loader\n")
    original = _notebook(
        lesson,
        f"from pathlib import Path\nPath({str(support)!r}).write_text('# edited loader\\n')",
    )
    result = runner.run_notebook(lesson, kernel_factory(), 30, tmp_path / "reports")
    assert result["status"] == "failed"
    assert result["error_stage"] == "save"
    assert "implementation changed" in result["error"]
    assert lesson.read_bytes() == original
    assert support.read_text() == "# edited loader\n"
