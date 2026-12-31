"""Verify a full course run against the package source selected for this edition."""

import argparse
import json
from pathlib import Path

import nbformat
from execute_notebooks import ROOT, _source_hash


def check_pair(reports, lessons, expected_package):
    pending = {
        p.relative_to(lessons).as_posix(): p
        for p in lessons.rglob("*.ipynb")
        if ".ipynb_checkpoints" not in p.parts
    }
    if not pending:
        raise ValueError("No lessons found")
    for report in reports:
        if not report.get("finished_at"):
            raise ValueError("Incomplete execution report")
        for row in report["results"]:
            name = row["notebook"]
            if name not in pending:
                raise ValueError(f"Unexpected or repeated notebook: {name}")
            path = pending.pop(name)
            environment = row.get("environment") or {}
            if row["status"] != "passed" or not environment.get("verified"):
                raise ValueError(f"Unverified execution: {name}")
            if environment.get("quanttoolbox_source_sha256") != expected_package:
                raise ValueError(f"Package source mismatch: {name}")
            lesson = nbformat.read(path, as_version=4)
            count = sum(cell.cell_type == "code" for cell in lesson.cells)
            digest = _source_hash(lesson)
            if (
                row["source_sha256_before"] != digest
                or row["source_sha256_after"] != digest
                or row["executed_cells"] != count
            ):
                raise ValueError(f"Incomplete or stale result: {name}")
    if pending:
        raise ValueError("Missing notebooks: " + ", ".join(sorted(pending)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reports", type=Path, nargs="+")
    args = parser.parse_args()
    expected = (ROOT / "courses/quanttoolbox.sha256").read_text().strip()
    check_pair([json.loads(p.read_text()) for p in args.reports], ROOT / "notebooks/hsf", expected)
    print("Every lesson ran against the selected QuantToolBox source.")


if __name__ == "__main__":
    main()
