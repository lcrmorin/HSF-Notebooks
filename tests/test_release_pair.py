"""A release check rejects partial runs, stale lessons and different package sources."""

from pathlib import Path

import nbformat
import pytest


@pytest.fixture
def pair(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
    from check_release_pair import _source_hash, check_pair

    nb = nbformat.v4.new_notebook(cells=[nbformat.v4.new_code_cell("1 + 1")])
    nbformat.write(nb, tmp_path / "lesson.ipynb")
    row = dict(
        notebook="lesson.ipynb",
        status="passed",
        executed_cells=1,
        environment={"verified": True, "quanttoolbox_source_sha256": "abc"},
        source_sha256_before=_source_hash(nb),
        source_sha256_after=_source_hash(nb),
    )
    return check_pair, dict(finished_at="now", results=[row])


def test_release_requires_all_lessons_once(pair, tmp_path):
    check, report = pair
    check([report], tmp_path, "abc")
    with pytest.raises(ValueError, match="Missing"):
        check([], tmp_path, "abc")
    with pytest.raises(ValueError, match="repeated"):
        check([report, report], tmp_path, "abc")


def test_release_rejects_different_sources(pair, tmp_path):
    check, report = pair
    with pytest.raises(ValueError, match="Package"):
        check([report], tmp_path, "def")
    report["results"][0]["source_sha256_before"] = "old"
    with pytest.raises(ValueError, match="stale"):
        check([report], tmp_path, "abc")
