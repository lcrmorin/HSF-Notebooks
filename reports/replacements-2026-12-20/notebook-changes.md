# Notebook replacement follow-up — 2026-12-20

The collection has 72 notebooks. Seven existing lessons were edited and one
new, dedicated SVM teaching lesson was added. Package code and experiments are
owned separately; no research pilot or company-level dataset was changed here.

## Delegations and numerical conventions

| Lesson | Change | Behavior retained or checked |
|---|---|---|
| `00_tutorial` | Coefficient fit uses `numpy.linalg.lstsq`. | Matrix-inverse demonstrations remain in their own algebra section. |
| `09e_emission_trend_forecasting` | Coefficient-only fits use `lstsq` instead of normal-equation inverses; inference still uses package OLS. | Same regression designs, forecasts and full-sample-calibration disclosure. Calendar-year fitted values agree within 1e-7. |
| `05e_biodiversity_pollution` | Five dose-response helpers now import from `quanttoolbox.stats.dose_response`. | Positive/negative slopes and all positional parameter mappings checked on 1,000 positive doses. Curve formulas agree to rounding error. Provenance text now identifies the shared functions. |
| `11abc_tracking_error_objectives_and_optimization` | Local `xpnd` loop replaced by package `xpnd(..., method="r")`. | Row-wise lower-triangle order, diagonal inclusion and symmetric expansion agree exactly for sizes 1, 2, 3 and 8. |
| `11hi_net_zero_optimization_and_results`, `11l_net_zero_barahhou_te_decomposition` | Replace the variance-scaled `UnivariateSpline(s=...)` approximation with `csaps(..., smooth=p)`. | Same inputs, units, penalty values and upper fitted-domain masks. Actual `p` semantics now match the other csaps lessons. Intermediate curves intentionally change. |
| `15b_lasso_regularization_path` | Initial OLS uses `lstsq`; paths explicitly select `backend="ccd"`; add CCD/ADMM convergence plots and general-use Lasso comparison. | Existing coefficient path and finite-grid entry-order lesson remain. Objective corrected in text to `0.5*SSE + lambda*L1`. |

The [independent checks](notebook-delegation-checks.json) cover 10 dose-response
cases, four packing cases, three calendar-year designs and all 96 calls to the
two corrected spline helpers using the existing supplied datasets. The csaps
outputs agree with the separate package spline implementation within
**1.71e-13** inside the fitted domain, and every missing-output mask is unchanged.
The [check script](notebook-delegation-checks.py) records the exact input files and
uses the preserved pre-change notebook snapshot for the old implementations.

The smoothing correction is a behavior change, not just a renaming. Across the
tracking-error curves, the largest old/new difference is **14.59 bps in 11hi**
and **32.70 bps in 11l**. The report records every call's scale and difference;
for 11hi turnover, the maximum helper-level change is 7.35 percentage points
before the caller's existing division by two. The 11l DTS curve changes by up
to 1.05 in its displayed bps units. The `p=1` asset-share curve changes by at
most 0.0062 percentage points because csaps uses natural cubic boundaries.
Representative [11hi](11hi-smoothing-comparison.png) and
[11l](11l-smoothing-comparison.png) comparisons were visually inspected.
These are smooth displays of supplied results, not recomputed stock-level
optimizations or newly validated research findings.

Intentional alternatives remain explicit: six earlier notebooks already use
csaps; `11de` uses natural cubic interpolation; `13ef` requires the package's
spline inversion; `05e` uses a documented residual-target smoothing choice for
one freshwater series and does not claim `p` equivalence. The `10ab` IRR helper
selects the largest admissible real root, so it was not silently exchanged for
a library IRR with different multiple-root behavior. The `08i` DICE helpers
retain their chapter-specific timestep, units and return structures.

## Dedicated teaching algorithms

[15b](../../notebooks/hsf/15b_lasso_regularization_path.ipynb) keeps explicit CCD and
ADMM iterates. Its new two-panel plot shows objective error and independently
computed Lasso optimality residuals against `lasso_fit`. It explains objective
normalization (`alpha=lambda/n`), the activity tolerance, and why one CCD sweep
and one ADMM step do not imply equal computational work. Assertions check
coefficient/optimality agreement and the library regularization path.

[15d](../../notebooks/hsf/15d_svm_margins_and_duality.ipynb) is a new synthetic
teaching companion, separate from the existing 15c LP-duality lesson. Three
figures compare primal/dual/library boundaries, slack and dual weights, then
vary C. It checks primal objective agreement, score agreement, primal-dual gap,
dual equality and box feasibility. The general classifier handles linear
soft-margin hinge loss; the notebook does not claim equivalence for hard
margins, squared hinge or SVR. Historical `margin` and support-index meanings
are explained. All four new algorithm figures were visually reviewed.

The index, chapter tracker, README and current-state handoff banner link these
lessons. Setup now requests the local `quanttoolbox[sklearn]` extra; direct
SciPy/pandas floors match the package. There are 36 direct toolbox consumers
among the 72 notebooks. Existing user changes, archives and raw data stay in
place.

## Execution and preservation

[Targeted fresh-kernel execution](changed-notebooks.json) passed **8/8 notebooks,
98 code cells and 42 PNG figures**, with no captured notebook stderr or error
outputs. Per-notebook source hashes match the final sources. Existing warning
filters elsewhere remain; absence of captured stderr does not prove no warning
was suppressed. The controller's local-kernel TCP notice is retained in the
[log](changed-notebooks-final.log). The initial connection-blocked attempt and
first successful run are preserved separately.

The [preservation manifest](notebook-preservation.json) records unchanged cell
sources for the other 64 notebooks, all 166 data-file hashes, changed/new
sources and the pre-change recovery location. This targeted run is separate
from the parent's full package/72-notebook integration run; it is not evidence
for a release or every model's empirical validity. No commit, push or publication
was performed during that validation checkpoint. The package/teaching changes
are included in the subsequent 2026-12-21 main-branch publication.

## Full integration checkpoint

After the targeted work, the [full audit](all-notebooks.json) passed all
**72 notebooks, 949 code cells and 435 PNG figures**, with no error outputs or
captured notebook stderr. [Final file/cell hashes](final-notebook-manifest.json)
match the executed sources; all kernels used package source hash
`93bbcf4d69dd3c7656ed508f9a15d6b4b17a26b57c76d718af6a325ae73666ab`.
The [controller log](all-notebooks.log) retains Jupyter's local TCP transport
notices separately from notebook output. Existing notebook warning filters were
not removed. The runner's 13 tests also passed with kernel access.
