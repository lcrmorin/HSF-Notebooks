"""Check the course against the numerical guides in a paired checkout."""

import json
import re
import textwrap
from pathlib import Path

import numpy as np
import pytest
from scipy.integrate import quad_vec
from scipy.stats import binom, norm

from quanttoolbox.stats.distributions import poisson_binomial_pmf
from quanttoolbox.sustainable_finance.carbon import reduction_rate_for_budget

ROOT = Path(__file__).resolve().parents[1]
GUIDES = ROOT.parent / "QuantToolBox" / "docs" / "examples"
EXAMPLES = "https://lcrmorin.github.io/QuantToolBox/examples/"
LESSONS = "https://github.com/lcrmorin/HSF-Notebooks/blob/main/notebooks/hsf/"


def _modules():
    for name in ("technical", "comparisons", "main"):
        course = json.loads((ROOT / "courses" / f"{name}.json").read_text())
        if "modules" in course:
            yield from course["modules"]
        else:
            for chapter in course["chapters"]:
                yield from chapter["lessons"]


def test_lesson_examples_match_reading_routes():
    for module in _modules():
        path = ROOT / module["notebook"]
        lesson = json.loads(path.read_text())
        prose = "\n".join(
            "".join(c["source"]) for c in lesson["cells"] if c["cell_type"] == "markdown"
        )
        links = re.findall(re.escape(EXAMPLES) + r"([a-z_]+)/", prose)
        expected = module.get("examples", [])
        assert list(dict.fromkeys(links)) == expected, path
        assert lesson["metadata"]["hsf_lesson"].get("examples", []) == expected, path


@pytest.fixture(scope="module")
def guides():
    if not GUIDES.is_dir():
        pytest.skip("The paired example tests need a sibling QuantToolBox source checkout")
    return {p.stem: p.read_text() for p in GUIDES.glob("*.md")}


def test_example_links_work_in_both_directions(guides):
    lesson_dir = ROOT / "notebooks" / "hsf"
    routes = {
        (ROOT / m["notebook"]).relative_to(lesson_dir).as_posix(): m.get("examples", [])
        for m in _modules()
    }
    linked = {slug for links in routes.values() for slug in links}
    gallery = {
        slug for slug in re.findall(r"\]\(([a-z_]+)\.md\)", guides["index"])
        if "```python" in guides[slug]
    }
    assert linked == gallery

    # These three numerical guides are self-contained. Lessons use them for
    # a calculation, while the guides have no course prerequisites.
    standalone = {"copulas", "interpolation", "projections"}
    for slug in sorted(gallery):
        targets = re.findall(re.escape(LESSONS) + r"([^\s)]+)", guides[slug])
        assert targets or slug in standalone, slug
        for target in targets:
            path, _, anchor = target.partition("#")
            assert slug in routes[path], (slug, target)
            if anchor:
                cells = json.loads((lesson_dir / path).read_text())["cells"]
                assert any(f'id="{anchor}"' in "".join(c["source"]) for c in cells), target


def test_example_section_links_reach_the_named_heading(guides):
    for module in _modules():
        lesson = json.loads((ROOT / module["notebook"]).read_text())
        prose = "\n".join(
            "".join(c["source"]) for c in lesson["cells"] if c["cell_type"] == "markdown"
        )
        for slug, anchor in re.findall(re.escape(EXAMPLES) + r"([a-z_]+)/#([\w-]+)", prose):
            headings = re.findall(r"^#{1,6} +(.+)$", guides[slug], re.MULTILINE)
            slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
            assert anchor in slugs or f'id="{anchor}"' in guides[slug], (slug, anchor)


def _first_block(page, monkeypatch):
    """Run the actual worked calculation in isolation, with GUI display disabled."""
    import matplotlib.pyplot as plt

    monkeypatch.setattr(plt, "show", lambda: plt.close("all"))
    code = re.search(r"```python\s*\n(.*?)```", page, re.S).group(1)
    scope = {}
    exec(textwrap.dedent(code), scope)
    return scope


def _lesson_example(prefix, example, **inputs):
    (path,) = (ROOT / "notebooks" / "hsf").glob(f"{prefix}_*.ipynb")
    (cell,) = (
        c
        for c in json.loads(path.read_text())["cells"]
        if c["metadata"].get("hsf_example") == example
    )
    exec(compile("".join(cell["source"]), str(path), "exec"), inputs)
    return inputs


def test_four_assets_match_with_and_without_shorts(guides, monkeypatch):
    guide = _first_block(guides["mean_variance"], monkeypatch)
    lesson = _lesson_example("03a", "mean_variance")
    np.testing.assert_allclose(lesson["shared_mu"], guide["mu"])
    np.testing.assert_allclose(lesson["shared_cov"], guide["cov_matrix"])
    for case, name in (("shared_signed", "mvo"), ("shared_long", "long_only")):
        np.testing.assert_allclose(lesson[case].weights, guide[name].weights, atol=1e-6)
    assert guide["mvo"].weights[3] == pytest.approx(-0.38477, abs=1e-5)
    assert guide["long_only"].weights[3] == pytest.approx(0, abs=1e-7)


def test_discrete_budget_matches_classroom_bisection(guides, monkeypatch):
    guide = _first_block(guides["accumulation"], monkeypatch)
    lesson = _lesson_example(
        "11fghil", "accumulation", reduction_rate_for_budget=reduction_rate_for_budget
    )
    np.testing.assert_allclose(lesson["teaching_rate"], guide["rate"], atol=1e-9)
    assert lesson["annual_sum"](guide["rate"]) == pytest.approx(750)
    assert guide["integral"] == pytest.approx(677.917884, abs=1e-5)


def test_independent_and_correlated_counts_match_teaching_methods(guides, monkeypatch):
    guide = _first_block(guides["credit_counts"], monkeypatch)
    independent = _lesson_example(
        "15a", "independent_counts", np=np, poisson_binomial_pmf=poisson_binomial_pmf
    )
    credit = _lesson_example(
        "13gj",
        "credit_counts",
        np=np,
        binom=binom,
        norm=norm,
        quad_vec=quad_vec,
        n=1000,
        PD=0.20,
    )
    np.testing.assert_allclose(independent["pmf_equal"], guide["independent"], atol=1e-12)
    np.testing.assert_allclose(credit["small_counts"], guide["correlated"], atol=1e-9)
    assert credit["small_counts"][10:].sum() == pytest.approx(0.08236529, abs=1e-8)
