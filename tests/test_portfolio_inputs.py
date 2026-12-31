"""Financial invariants for the visible functions in Numerical foundations."""

import ast
import json
from pathlib import Path

import pandas as pd
import pytest


@pytest.fixture(scope="module")
def exposure():
    path = Path(__file__).resolve().parents[1] / "notebooks/hsf/00_tutorial.ipynb"
    cells = json.loads(path.read_text())["cells"]
    scope = {"pd": pd}
    names = {"weighted_intensity", "decision_exposure"}
    for cell in cells:
        if cell["cell_type"] != "code":
            continue
        for node in ast.parse("".join(cell["source"])).body:
            if isinstance(node, ast.FunctionDef) and node.name in names:
                function = compile(ast.Module(body=[node], type_ignores=[]), str(path), "exec")
                exec(function, scope)  # noqa: S102 - run only the two lesson definitions.
    return scope["weighted_intensity"], scope["decision_exposure"]


def test_reordered_reporting_file_preserves_exposure(exposure):
    weighted, _ = exposure
    holdings = pd.Series({"A": 0.8, "B": 0.2})
    observations = pd.Series({"B": 10.0, "A": 30.0})
    assert weighted(holdings, observations) == pytest.approx(26.0)
    assert weighted(holdings[::-1], observations) == pytest.approx(26.0)


@pytest.mark.parametrize(
    "observations, message",
    [
        (pd.Series([10, 30], index=["A", "A"]), "duplicate"),
        (pd.Series({"A": 30.0}), "Uncovered"),
        (pd.Series({"A": 30.0, "B": float("nan")}), "Uncovered"),
    ],
)
def test_incomplete_or_ambiguous_inputs_require_a_decision(exposure, observations, message):
    weighted, _ = exposure
    with pytest.raises(ValueError, match=message):
        weighted(pd.Series({"A": 0.8, "B": 0.2}), observations)


def test_late_disclosure_only_changes_decisions_after_publication(exposure):
    _, as_of = exposure
    holdings = pd.Series({"A": 0.8, "B": 0.2})
    # File order is deliberately different from publication order.
    reports = pd.DataFrame(
        {
            "issuer": ["A", "B", "A"],
            "available": pd.to_datetime(["2024-04-04", "2024-03-20", "2023-03-10"]),
            "intensity": [14.0, 10.0, 30.0],
        }
    )
    assert as_of(holdings, reports, "2024-04-03") == pytest.approx(26.0)
    assert as_of(holdings, reports, "2024-04-04") == pytest.approx(13.2)
    reports.loc[0, "intensity"] = 1000.0
    assert as_of(holdings, reports, "2024-04-03") == pytest.approx(26.0)
