"""Keep the pre-course route and its links consistent with the notebooks."""

import json
import os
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
        "COURSE_MIGRATION.md", "MAINTENANCE.md", "COMPARISONS.md"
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
            if anchor and destination.suffix == ".md":
                page = destination.read_text()
                headings = re.findall(r"^#{1,6} +(.+)$", page, flags=re.MULTILINE)
                slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                assert anchor in slugs or f'id="{anchor}"' in page, link
            if anchor and destination.suffix == ".ipynb":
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


def test_advanced_comparisons_have_a_complete_independent_route():
    route = json.loads((ROOT / "courses/comparisons.json").read_text())
    guide = (ROOT / "PRECOURSE.md").read_text()
    paths = [ROOT / module["notebook"] for module in route["modules"]]
    assert len(paths) == len(set(paths))
    assert set(paths) == set((ROOT / "notebooks/hsf/comparisons").glob("*.ipynb"))
    available = {m["id"]: m for m in COURSE["modules"]}
    for order, (module, path) in enumerate(zip(route["modules"], paths), 1):
        assert module["order"] == order
        assert module["notebook"] in guide
        notebook = nbformat.read(path, as_version=4)
        assert notebook.metadata.hsf_lesson.kind == "technical-comparison"
        assert notebook.metadata.hsf_comparison == {"id": module["id"], "order": order}
        assert module["id"] not in available
        assert set(module["prerequisites"]) <= available.keys()
        navigation = [c.source for c in notebook.cells
                      if c.metadata.get("hsf_precourse_prerequisites")]
        assert len(navigation) == 1
        for prerequisite in module["prerequisites"]:
            target = ROOT / available[prerequisite]["notebook"]
            assert os.path.relpath(target, path.parent) in navigation[0]
        available[module["id"]] = module
        text = "\n".join(c.source for c in notebook.cells if c.cell_type == "markdown")
        for heading in ("### 1. Build the method", "### 2. Compare with established solutions",
                        "### 3. Conclusion"):
            assert heading in text
        assert notebook.metadata.hsf_technical_parts == module["parts"]
        anchors = re.findall(r'<a id="([^"]+)"', text)
        assert len(anchors) == len(set(anchors)), path
        for part in module["parts"]:
            assert part["id"] in anchors
            assert f'](#{part["id"]})' in text


def test_probability_and_time_series_have_distinct_routes():
    route = json.loads((ROOT / "courses/comparisons.json").read_text())
    groups = {module["id"]: module["group"] for module in route["modules"]}
    assert groups["probability_models"] == "Probability"
    assert groups["rolling_statistics"] == groups["time_series_models"] == "Time series"
    probability = next(m for m in COURSE["modules"] if m["id"] == "probability")
    core_notebook = nbformat.read(ROOT / probability["notebook"], as_version=4)
    assert not any("def stationary_distribution_" in c.source for c in core_notebook.cells)


def test_technical_navigation_matches_the_reading_routes():
    routes = [COURSE, json.loads((ROOT / "courses/comparisons.json").read_text())]
    for route in routes:
        modules = route["modules"]
        for index, module in enumerate(modules):
            path = ROOT / module["notebook"]
            notebook = nbformat.read(path, as_version=4)
            navigation = next(c.source for c in notebook.cells if
                              c.metadata.get("hsf_precourse_navigation") or
                              c.metadata.get("hsf_precourse_prerequisites"))
            for label, adjacent in (("Previous:", index-1), ("Next:", index+1)):
                if 0 <= adjacent < len(modules):
                    target = ROOT / modules[adjacent]["notebook"]
                    assert f"{label} [" in navigation
                    assert os.path.relpath(target, path.parent) in navigation
                else:
                    assert label not in navigation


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
    destinations = [path for row in route["reading_rows"]
                    for track in ("main", "optional") for path in row[track]]
    assert len(destinations) == len(set(destinations))
    assert {ROOT / path.partition("#")[0] for path in destinations} == expected
    seen_bases = set()
    chapter_by_path = {lesson["notebook"]: chapter["chapter"]
                       for chapter in route["chapters"] for lesson in chapter["lessons"]}
    for row in route["reading_rows"]:
        for track in ("main", "optional"):
            for destination in row[track]:
                path, _, anchor = destination.partition("#")
                # An Advanced section can share a notebook with a Main lesson.
                if path in seen_bases:
                    assert track == "optional" and anchor
                seen_bases.add(path)
                if anchor:
                    notebook = nbformat.read(ROOT / path, as_version=4)
                    assert any(f'id="{anchor}"' in c.source for c in notebook.cells)
                chapter = chapter_by_path[path]
                if chapter == 16:
                    assert track == "optional"
                    chapter = int(re.search(r"_chap(\d+)_", path).group(1))
                assert chapter == row["chapter"]
                if "_dice_" in path:
                    assert track == "main" and row["chapter"] == 8
    catalogue = (ROOT / "INDEX.md").read_text()
    chapter_guide = (ROOT / "README.md").read_text()
    for lesson in lessons:
        assert lesson["notebook"] in catalogue
        assert lesson["notebook"] in chapter_guide
        notebook = nbformat.read(ROOT / lesson["notebook"], as_version=4)
        assert notebook.metadata.get("hsf_parts", []) == lesson["parts"]
        anchors = re.findall(r'<a id="([^"]+)"', "\n".join(
            cell.source for cell in notebook.cells if cell.cell_type == "markdown"
        ))
        assert len(anchors) == len(set(anchors)), lesson["notebook"]
        for part in lesson["parts"]:
            assert part["anchor"] in anchors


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
                setup = notebook.cells[heading + 1]
                assert setup.cell_type == "code"
                assert setup.metadata.get("hsf_part_setup") == part["anchor"][5:]
                assert setup.source.strip() and 'run_line_magic("reset"' not in setup.source


def test_track_labels_match_tables_and_notebooks():
    main = json.loads((ROOT / "courses/main.json").read_text())
    assert main["track_labels"] == {"main": "Main", "optional": "Advanced"}
    assignments = {}
    for route, label in (("technical", "Main"), ("comparisons", "Advanced")):
        data = json.loads((ROOT / f"courses/{route}.json").read_text())
        assert data["track"] == label
        assignments.update({m["notebook"]: label for m in data["modules"]})

    for chapter in main["chapters"]:
        for lesson in chapter["lessons"]:
            assignments[lesson["notebook"]] = lesson["track"]
    for row in main["reading_rows"]:
        for key, label in main["track_labels"].items():
            for destination in row[key]:
                if "#" not in destination:
                    assert assignments[destination] == label, destination

    lessons = {p.relative_to(ROOT).as_posix() for p in (ROOT / "notebooks/hsf").rglob("*.ipynb")}
    assert assignments.keys() == lessons
    displayed = set()
    for name in ("INDEX.md", "PRECOURSE.md"):
        table = (ROOT / name).read_text()
        assert "| Number | Main | Advanced |" in table
        for line in table.splitlines():
            if not line.startswith("| ") or ".ipynb" not in line:
                continue
            _, left, right = line.strip("|").split("|")
            for column, label in ((left, "Main"), (right, "Advanced")):
                for target in re.findall(r"\]\(([^)]+\.ipynb(?:#[^)]+)?)\)", column):
                    path, _, anchor = target.partition("#")
                    if anchor and assignments[path] != label:
                        # Two regional sections extend the main input-output lesson.
                        parts = json.loads((ROOT / path).read_text())["metadata"]["hsf_parts"]
                        assert any(p["anchor"] == anchor and p["track"] == label for p in parts)
                    else:
                        assert assignments[path] == label, target
                    displayed.add(path)
    assert displayed == lessons
    for path, label in assignments.items():
        doc = json.loads((ROOT / path).read_text())
        assert doc["metadata"]["hsf_lesson"]["track"] == label, path
        heading = "".join(doc["cells"][0]["source"]).splitlines()
        assert heading[2].startswith(f"**{label}** · "), path
