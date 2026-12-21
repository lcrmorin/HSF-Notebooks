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
        path = module["notebook"]
        assert path not in paths
        paths.add(path)
        assert path in guide
        notebook = nbformat.read(ROOT / path, as_version=4)
        assert notebook.metadata.hsf_precourse == {
            "id": module["id"], "order": order
        }
        assert notebook.metadata.hsf_lesson.kind == "technical"
        assert sum(bool(c.metadata.get("hsf_precourse_navigation")) for c in notebook.cells) == 1
    main = json.loads((ROOT / "courses/main.json").read_text())
    dice = [lesson["notebook"] for chapter in main["chapters"]
            if chapter["chapter"] == 8 for lesson in chapter["lessons"]
            if "dice" in lesson["notebook"]]
    assert len(dice) == 1 and dice[0] not in paths
    assert 'id="main-hsf-course"' in (ROOT / "INDEX.md").read_text()


def test_local_course_links_resolve():
    documents = [ROOT / name for name in (
        "PRECOURSE.md", "INDEX.md", "README.md", "LESSONS.md", "CHAPTERS.md",
        "COURSE_MIGRATION.md", "MAINTENANCE.md"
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
            if anchor.startswith(("part-", "model-", "technique-", "exercise-solution", "probability-transforms", "quadratic-identities", "norm-geometry", "methods", "application", "optional-reference")) and destination.suffix == ".ipynb":
                notebook = nbformat.read(destination, as_version=4)
                assert any(f'id="{anchor}"' in c.source for c in notebook.cells), link


def test_main_course_has_prerequisite_navigation():
    stems = {m["stem"] for m in COURSE["modules"]}
    for path in (ROOT / "notebooks/hsf").rglob("*.ipynb"):
        if path.stem not in stems:
            notebook = nbformat.read(path, as_version=4)
            assert sum(bool(c.metadata.get("hsf_precourse_prerequisites")) for c in notebook.cells) == 1


def test_no_retired_implementation_notebooks_remain_active():
    assert not list((ROOT / "notebooks/hsf/implementations").glob("*.ipynb"))


def test_no_notebook_loads_another_notebooks_code():
    for path in (ROOT / "notebooks/hsf").rglob("*.ipynb"):
        notebook = nbformat.read(path, as_version=4)
        for cell in notebook.cells:
            if cell.cell_type == "code":
                assert "load_implementation" not in cell.source, path
                assert "_lesson_support" not in cell.source, path
                assert "%run" not in cell.source, path


def test_main_course_route_covers_each_application_once():
    route = json.loads((ROOT / "courses/main.json").read_text())
    technical = {ROOT / m["notebook"] for m in COURSE["modules"]}
    expected = set((ROOT / "notebooks/hsf").glob("*.ipynb")) - technical
    lessons = [lesson for chapter in route["chapters"] for lesson in chapter["lessons"]]
    paths = [ROOT / lesson["notebook"] for lesson in lessons]
    assert len(paths) == len(set(paths))
    assert set(paths) == expected
    catalogue = (ROOT / "INDEX.md").read_text()
    for lesson in lessons:
        assert lesson["notebook"] in catalogue
        notebook = nbformat.read(ROOT / lesson["notebook"], as_version=4)
        assert notebook.metadata.get("hsf_parts", []) == lesson["parts"]
        anchors = re.findall(r'<a id="([^"]+)"', "\n".join(
            cell.source for cell in notebook.cells if cell.cell_type == "markdown"
        ))
        assert len(anchors) == len(set(anchors)), lesson["notebook"]
        for part in lesson["parts"]:
            assert part["anchor"] in anchors
            assert f'{lesson["notebook"]}#{part["anchor"]}' in catalogue


def test_grouped_parts_begin_with_an_independent_setup():
    route = json.loads((ROOT / "courses/main.json").read_text())
    for chapter in route["chapters"]:
        for lesson in chapter["lessons"]:
            if not lesson["parts"]:
                continue
            notebook = nbformat.read(ROOT / lesson["notebook"], as_version=4)
            for part in lesson["parts"]:
                heading = next(i for i, cell in enumerate(notebook.cells)
                               if f'id="{part["anchor"]}"' in cell.source)
                reset = notebook.cells[heading + 1]
                assert reset.cell_type == "code"
                assert reset.metadata.get("hsf_part_reset") == part["anchor"][5:]
                assert 'run_line_magic("reset", "-f")' in reset.source
