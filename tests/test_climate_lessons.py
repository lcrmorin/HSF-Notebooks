"""Numerical checks for the examples students can reproduce in Chapters 8, 9 and 11."""

import ast
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from quanttoolbox.sustainable_finance.dice import dice2013_matrices
from quanttoolbox.sustainable_finance.physical_risk import ice_albedo
from scipy.optimize import brentq, minimize_scalar

LESSONS = Path(__file__).resolve().parents[1] / "notebooks" / "hsf"


def lesson_functions(prefix, *names, **inputs):
    """Run only the named teaching functions, without executing plots or loading data."""
    (path,) = LESSONS.glob(f"{prefix}_*.ipynb")
    notebook = json.loads(path.read_text())
    namespace = {"np": np, "pd": pd, **inputs}
    for cell in notebook["cells"]:
        if cell["cell_type"] != "code":
            continue
        for node in ast.parse("".join(cell["source"])).body:
            if isinstance(node, ast.FunctionDef) and node.name in names:
                body = ast.Module(body=[node], type_ignores=[])
                exec(compile(body, str(path), "exec"), namespace)  # noqa: S102 - selected, versioned lesson functions
    return namespace


def test_ice_albedo_two_crossings_and_tangent():
    model = lesson_functions(
        "08cd",
        "equilibria",
        "heat_flux",
        "peak",
        ice_albedo=ice_albedo,
        brentq=brentq,
        minimize_scalar=minimize_scalar,
    )
    roots = model["equilibria"]
    np.testing.assert_allclose(roots(1.9235), [233.3773, 280.0005, 283.2621], atol=1e-4)
    fold = brentq(lambda eta: model["peak"](eta)[1], 1.8, 2.0)
    assert len(roots(fold - 1e-5)) == 1
    assert len(roots(fold)) == 2
    assert len(roots(fold + 1e-5)) == 3


def test_annual_pulse_conserves_mass_relative_to_no_removal():
    phi, inputs, *_ = dice2013_matrices(1, emissions_unit="GtCO2")
    response = lesson_functions(
        "08hij", "carbon_response", Phi_CC_1=phi, B_CC_1=inputs
    )["carbon_response"]
    diff = response(-1) - response(0)
    np.testing.assert_allclose(diff[0], 0)
    np.testing.assert_allclose(diff[1:].sum(axis=1) * 44 / 12, -1, atol=1e-8)


def test_ensemble_retains_observed_zeros_and_missing_dates():
    summary = lesson_functions("08klmn", "scenario_summary")["scenario_summary"]
    band = summary([2020, 2021, 2022], [[np.nan, np.nan], [0, np.nan], [2, 6]])
    assert band["count"].tolist() == [0, 1, 2]
    assert np.isnan(band.loc[2020, 0.50])
    assert band.loc[2021, 0.50] == 0
    assert band.loc[2022, 0.75] == 5


def test_two_company_intensity_measures_use_their_own_denominators():
    blend = lesson_functions("09bc", "portfolio_intensities")["portfolio_intensities"]
    waci, ratio = blend(
        np.array([0.5, 0.5]), np.array([5.0, 50.0]), np.array([0.2, 4.0]), 10.0
    )
    assert waci == pytest.approx((25 + 12.5) / 2)
    assert ratio == pytest.approx(55 / 4.2)


def test_discrete_bisection_counts_both_endpoints_and_rejects_unreachable_targets():
    example = lesson_functions("11fghil", "annual_sum", "bisect_budget")
    assert example["annual_sum"](0) == 1100
    rate = example["bisect_budget"](750)
    assert 100 * (1 - (1 - rate) ** 11) / rate == pytest.approx(750)
    with pytest.raises(ValueError):
        example["bisect_budget"](1200)
