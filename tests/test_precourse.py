"""Keep the pre-course route and its links consistent with the notebooks."""

import json
import re
from pathlib import Path
from urllib.parse import unquote

import nbformat

ROOT = Path(__file__).resolve().parents[1]
COURSE = json.loads((ROOT / "courses/technical.json").read_text())


def test_reading_order_and_prerequisites():
    seen = set()
    paths = set()
    guide = (ROOT / "PRECOURSE.md").read_text()
    for order, module in enumerate(COURSE["modules"], 1):
        assert module["order"] == order
        assert module["id"] not in seen
        assert set(module["prerequisites"]) <= seen
        seen.add(module["id"])
        for kind in ("implementation", "use_case"):
            path = module[kind]
            assert path not in paths
            paths.add(path)
            assert path in guide
            notebook = nbformat.read(ROOT / path, as_version=4)
            assert notebook.metadata.hsf_precourse == {
                "id": module["id"], "order": order
            }
            assert notebook.metadata.hsf_lesson.kind == kind.replace("_", "-")
            assert sum(bool(c.metadata.get("hsf_precourse_navigation")) for c in notebook.cells) == 1
    assert COURSE["dice_course"] not in paths
    assert COURSE["dice_course"] in guide
    assert (ROOT / COURSE["dice_course"]).is_file()
    assert 'id="main-hsf-course"' in (ROOT / "INDEX.md").read_text()


def test_local_course_links_resolve():
    documents = [ROOT / name for name in (
        "PRECOURSE.md", "INDEX.md", "README.md", "LESSONS.md", "CHAPTERS.md",
        "COURSE_MIGRATION.md"
    )]
    documents += sorted((ROOT / "notebooks/hsf").rglob("*.ipynb"))
    for path in documents:
        text = path.read_text() if path.suffix == ".md" else "\n".join(
            c.source for c in nbformat.read(path, as_version=4).cells
            if c.cell_type == "markdown"
        )
        for link in re.findall(r'\[[^\]]*\]\(([^\s)]+)(?:\s+"[^"]*")?\)', text):
            if "://" in link or link.startswith(("mailto:", "data:")):
                continue
            target, _, anchor = unquote(link).partition("#")
            destination = path.parent / target if target else path
            assert destination.exists(), f"{path.relative_to(ROOT)}: {link}"
            if anchor.startswith(("part-", "model-", "technique-", "exercise-solution", "probability-transforms", "quadratic-identities", "norm-geometry")) and destination.suffix == ".ipynb":
                notebook = nbformat.read(destination, as_version=4)
                assert any(f'id="{anchor}"' in c.source for c in notebook.cells), link


def test_main_course_has_prerequisite_navigation():
    stems = {m["stem"] for m in COURSE["modules"]}
    for path in (ROOT / "notebooks/hsf").rglob("*.ipynb"):
        if path.stem not in stems:
            notebook = nbformat.read(path, as_version=4)
            assert sum(bool(c.metadata.get("hsf_precourse_prerequisites")) for c in notebook.cells) == 1


def test_implementations_exist_only_for_precourse_topics():
    expected = {ROOT / m["implementation"] for m in COURSE["modules"]}
    actual = set((ROOT / "notebooks/hsf/implementations").glob("*.ipynb"))
    assert actual == expected


def test_no_notebook_loads_another_notebooks_code():
    for path in (ROOT / "notebooks/hsf").rglob("*.ipynb"):
        notebook = nbformat.read(path, as_version=4)
        for cell in notebook.cells:
            if cell.cell_type == "code":
                assert "load_implementation" not in cell.source, path
                assert "_lesson_support" not in cell.source, path
                assert "%run" not in cell.source, path
