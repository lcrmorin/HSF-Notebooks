"""Regressions for sharing teaching definitions across paired notebooks."""

import importlib.util
from pathlib import Path

import nbformat
import pytest

SPEC = importlib.util.spec_from_file_location(
    "lesson_support",
    Path(__file__).resolve().parents[1] / "notebooks/hsf/_lesson_support.py",
)
support = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(support)


def write_lesson(directory, *cells):
    path = directory / "example.ipynb"
    nbformat.write(nbformat.v4.new_notebook(cells=list(cells)), path)
    return path


def block(source, name="helpers"):
    return nbformat.v4.new_code_cell(source, metadata={"hsf_definition_block": name})


def test_defaults_and_later_globals_keep_their_original_timing(tmp_path, monkeypatch):
    monkeypatch.setattr(support, "IMPLEMENTATIONS", tmp_path)
    write_lesson(
        tmp_path,
        nbformat.v4.new_code_cell(
            "raise AssertionError('Do not run the demonstration')"
        ),
        block("def calculate(initial=level):\n    return initial, level"),
        block("def other():\n    return unavailable_name", "unused"),
    )
    namespace = {"level": 3}
    support.load_implementation("example", "helpers", namespace)
    namespace["level"] = 7
    assert namespace["calculate"]() == (3, 7)
    assert "other" not in namespace
    support.load_implementation("example", "helpers", namespace)
    assert namespace["calculate"]() == (7, 7)


def test_edits_are_visible_without_a_kernel_restart(tmp_path, monkeypatch):
    monkeypatch.setattr(support, "IMPLEMENTATIONS", tmp_path)
    namespace = {}
    write_lesson(tmp_path, block("def value():\n    return 1"))
    support.load_implementation("example", "helpers", namespace)
    write_lesson(tmp_path, block("def value():\n    return 2"))
    support.load_implementation("example", "helpers", namespace)
    assert namespace["value"]() == 2


@pytest.mark.parametrize("lesson", ["../example", "/example", "x/y", "x\\y", ""])
def test_paths_are_not_accepted_as_lesson_names(lesson):
    with pytest.raises(ValueError):
        support.load_implementation(lesson, "helpers", {})


def test_missing_duplicate_and_non_definition_blocks_fail(tmp_path, monkeypatch):
    monkeypatch.setattr(support, "IMPLEMENTATIONS", tmp_path)
    write_lesson(tmp_path, block("def value():\n    return 1"))
    with pytest.raises(KeyError):
        support.load_implementation("example", "missing", {})
    write_lesson(
        tmp_path,
        block("def value():\n    return 1"),
        block("def value():\n    return 2"),
    )
    with pytest.raises(ValueError, match="Duplicate"):
        support.load_implementation("example", "helpers", {})
    write_lesson(tmp_path, block("executed = True"))
    namespace = {}
    with pytest.raises(ValueError, match="only definitions"):
        support.load_implementation("example", "helpers", namespace)
    assert "executed" not in namespace


def test_all_pairs_have_unique_blocks_and_valid_calls():
    """Prevent stale pair links and calls after editing or renaming a block."""
    import ast

    root = Path(__file__).resolve().parents[1] / "notebooks/hsf"
    use_cases = sorted(root.glob("*.ipynb"))
    implementations = sorted((root / "implementations").glob("*.ipynb"))
    assert [p.name for p in use_cases] == [p.name for p in implementations]
    for path in use_cases:
        use_case = nbformat.read(path, as_version=4)
        companion = nbformat.read(root / "implementations" / path.name, as_version=4)
        assert use_case.metadata.hsf_lesson.kind == "use-case"
        assert companion.metadata.hsf_lesson.kind == "implementation"
        names = [
            c.metadata.hsf_definition_block
            for c in companion.cells
            if "hsf_definition_block" in c.metadata
        ]
        assert len(names) == len(set(names))
        for cell in use_case.cells:
            if cell.cell_type != "code":
                continue
            source = "\n".join(
                "" if line.lstrip().startswith("%") else line
                for line in cell.source.splitlines()
            )
            for node in ast.walk(ast.parse(source)):
                if (
                    isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Name)
                    and node.func.id == "load_implementation"
                ):
                    assert ast.literal_eval(node.args[0]) == path.stem
                    assert ast.literal_eval(node.args[1]) in names
