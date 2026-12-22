"""Behavioral contracts for calculations deliberately kept visible in lessons."""

import ast
import json
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _appraisal_irr():
    path = ROOT / "notebooks/hsf/10ab_project_appraisal_and_transition_investment.ipynb"
    notebook = json.loads(path.read_text())
    for cell in notebook["cells"]:
        if cell["cell_type"] != "code":
            continue
        for node in ast.parse("".join(cell["source"])).body:
            if isinstance(node, ast.FunctionDef) and node.name == "internal_rate_return_teaching":
                namespace = {"np": np}
                exec(compile(ast.Module(body=[node], type_ignores=[]), str(path), "exec"), namespace)
                return namespace[node.name]
    raise AssertionError("Project appraisal must expose the IRR convention")


def test_conventional_cashflow_has_unique_admissible_irr():
    assert _appraisal_irr()([-100, 110]) == pytest.approx(.1)


def test_irr_does_not_choose_between_multiple_roots():
    with pytest.raises(ValueError, match="Multiple IRRs"):
        _appraisal_irr()([-100, 230, -132])


def test_no_admissible_irr_is_explicit():
    assert np.isnan(_appraisal_irr()([100, 110]))
