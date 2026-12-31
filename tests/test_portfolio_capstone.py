"""Financial identities and time ordering exercised by the worked lessons."""

import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
LESSONS = ROOT / "notebooks" / "hsf"


def snippets(prefix):
    file = next(LESSONS.glob(f"{prefix}_*.ipynb"))
    cells = json.loads(file.read_text())["cells"]
    return ["".join(c["source"]) for c in cells if c["cell_type"] == "code"]


@pytest.fixture(scope="module")
def capstone():
    namespace = {}
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(LESSONS))  # Match the notebook kernel’s working directory.
        for source in snippets("14"):
            if "plt.subplots(" in source:
                continue
            if "attribution.plot.barh" in source:
                source = source.split("ax = attribution.plot.barh")[0]
            exec(source, namespace)
    return namespace


def test_late_filing_keeps_prior_observation_until_published(capstone):
    frame = capstone["intensities"]
    assert frame.loc["2025-08", "Aster"].item() == 500
    assert frame.loc["2025-09", "Aster"].item() == 190
    assert capstone["coverage"].min() == pytest.approx(5 / 6)
    assert (capstone["trades"] > capstone["decisions"]).all()
    assert pd.Timestamp("2024-12-30") in capstone["decisions"]


def test_unattainable_cut_is_rejected_and_costs_are_funded(capstone):
    assert (capstone["cuts"]["Tilt"] >= 0.25 - 1e-7).all()
    assert (capstone["cuts"]["Exclude"].iloc[:-1] < 0.25).sum() == 3
    with pytest.raises(ValueError, match="feasible"):
        capstone["allocate"](capstone["ci"][-1], 0.5)
    for name, result in capstone["net"].items():
        assert result.transaction_costs[0] == result.transaction_costs[-1] == 0
        assert result.transaction_costs.sum() > 0
        assert result.backtest[-1] < capstone["gross"][name].backtest[-1]


def test_waci_attribution_and_pass_through(capstone):
    effects = capstone["attribution"]
    assert effects.loc["Benchmark", "Weights"] == pytest.approx(0)
    waci = capstone["waci"]
    np.testing.assert_allclose(effects.sum(axis=1), waci.iloc[-2] - waci.iloc[0])
    shock = capstone["equity_shock"]
    np.testing.assert_allclose(shock(75, 0.5), 0.5 * shock(75, 0.0))
    np.testing.assert_allclose(shock(75, 1.0), 0.0)


def test_engagement_implied_market_uses_share_in_denominator():
    data = {"np": np, "pd": pd}
    exec(next(cell for cell in snippets("06") if "share_of_fourth =" in cell), data)
    assert data["share_of_fourth"] == pytest.approx(0.01917917405891549)


def test_rating_root_can_round_trip_and_still_be_invalid():
    from scipy.linalg import expm, fractional_matrix_power, logm
    from quanttoolbox.sustainable_finance.entropy import estimate_markov_generator

    sheet = pd.read_excel(ROOT / "data/esg_transition_matrix.xlsx", sheet_name="Provider #2 1Y", header=None)
    annual = sheet.iloc[13:20, 1:8].to_numpy(dtype=float)
    raw = np.real_if_close(fractional_matrix_power(annual, 1/12))
    np.testing.assert_allclose(np.linalg.matrix_power(raw, 12), annual, atol=1e-12)
    assert (raw < -1e-12).sum() == 12
    for generator in estimate_markov_generator(logm(annual).real):
        monthly = expm(generator / 12)
        assert monthly.min() >= -1e-12
        np.testing.assert_allclose(monthly.sum(axis=1), 1.0, atol=1e-12)



def test_first_unattainable_cut_is_an_invested_date(capstone):
    failures = capstone["failures"]
    assert failures.index[0].strftime("%Y-%m") == "2025-09"
    assert failures.iloc[0] == pytest.approx(0.4767, abs=0.0001)
    assert capstone["decisions"][-1] not in failures.index
