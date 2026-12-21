# Lesson-pair validation — 2026-12-21

**72 lessons, 144 independently executed notebooks: all passed.**
The final sources produced **1399 code cells and 443 PNG figures**.
No error outputs or notebook stderr were captured. Existing warning filters remain;
this is not evidence that no warning was suppressed.

## What changed

- Every lesson has a linked implementation notebook and a use-case notebook.
  Existing applied filenames and explicit part anchors are retained.
- Long definitions and method comparisons are in implementation companions.
  Shared definitions load at their original execution positions; defaults and
  scenario globals retain their previous timing. The companions' demonstrations
  are not implicitly run by an application.
- Carbon-budget calculations, pathways, sector totals and target comparisons
  remain in the use case. Quadrature and closed-form integration checks are separate.
- Lasso and SVM use cases use the library-backed estimators. Their full CCD/ADMM
  and primal/dual teaching lessons remain in the implementation notebooks.
- Other moved method comparisons cover stationary distributions, quadratic
  portfolio identities, geodetic coordinates, credit derivatives, ODE solvers,
  default-distribution calculations and Poisson-binomial methods. Scenario/model
  comparisons and applied feasibility checks remain beside their results.
- Routine calls use SciPy normal distributions (12ij), the package Bates density
  (16a), Poisson-binomial PMF and stable lognormal density (16d), and the package's
  authoritative L1 portfolio result (16f). The capstone compares L1 and L2
  objectives without presenting an unchecked SLSQP candidate as an applied result.
- DICE, imported-result and unavailable-data limitations remain explicit. Small
  implementation fixtures check conventions, not empirical validity.

## Evidence

[Final validation](validation.json) verifies the current source hash for every
notebook and its shared definitions. It combines the [full run](all-notebooks.json)
with [two final Lasso/SVM label reruns](plot-label-checks.json) and
[two 11abc reruns after removing an empty code cell](empty-cell-cleanup.json); no original
execution report was rewritten. Each result names its execution report.

All kernels verified QuantToolBox source hash
`1ecc4ea43f3975ffaa5d6ec1e0727be0fabf11fc9e59e2eaad9d88e4521725ef`,
the unchanged numerical implementation at package commit
`94424d57101dec2f026e2b99b062d8e1cebb1206`. This batch changes package documentation,
not its numerical source or dependencies. The previous package audit remains the
record of 1,427 passing tests on current and minimum dependencies and 96 examples;
those package tests were not rerun locally for this documentation change.

The notebook runner and paired-loader suite passes **25 tests**, including
namespace/default timing, definition selection, missing or duplicate blocks,
edit visibility, paired discovery, kernel provenance and preservation when a
notebook or its helper changes during execution. [Test output](tests.txt).

[Structural checks](structural-checks.json) validate all notebook formats, Python
cell syntax, local links and original explicit part anchors. All **166 data files**
match their [captured hashes](data-sha256.json). Carbon-budget, Lasso and SVM figures
were visually inspected; the Lasso legend and SVM boundary/margin explanation were
then clarified and rerun. The package's strict documentation build passes.

[Retained-output comparison](retained-output-comparison.json) checks unchanged
source cells across the paired lessons. It records 698 matched cells,
695 with byte-identical output after excluding execution counters, and
3 reviewed output differences (stream grouping, the simplified event-count table,
and axes-spine styling in the moved norm-geometry plot). This is supplementary evidence;
it does not assert numerical equivalence for rewritten cells.

## Preservation and scope

The [per-lesson manifest](lesson-manifest.json) records original hashes, definition
blocks and removed unused loading calls. Original 72 notebooks and guides are
preserved at `/Users/lucasmorin/Desktop/hsf_project/_to_delete/hsf-lesson-pairs-2026-12-21/`.
That is protected recovery material despite its parent directory's name.
Initial exploratory run reports and failed partial notebooks remain local and
are not part of this publication. No data, research artifacts or prior reports
were deleted. No PyPI release was created.
