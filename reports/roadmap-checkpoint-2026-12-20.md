# Historical notebook work plan

This checkpoint preserves earlier evidence and planned consumers. Consult the
current chapter tracker for active work; these status labels are historical.

## Follow-up plan — 2026-12-20

This extends the chapter tracker. The
[package work plan](https://github.com/lcrmorin/QuantToolBox/blob/main/docs/migration_map.md#current-package-work-plan-2026-12-20)
and [upstream list](https://github.com/lcrmorin/QuantToolBox/blob/main/docs/library_alternatives.md#upstream-follow-up-2026-12-20)
cover package changes and external proposals. Current teaching work includes
notebook consolidation, NORTA, dedicated Lasso/SVM algorithm lessons, small helper
delegations and corrected spline conventions. These are repository-main changes;
a GitHub update does not imply a new PyPI package release.

Priority: **P1** next integration work; **P2** follow-up; **P3** deferred.
**Prepared** means an existing teaching example, not an independently validated
empirical finding. Research studies are outside this notebook publication.

Gate **L** means the compatible package checkout and exact source version recorded
by each validation artifact; it does not mean an arbitrary installed PyPI release.
The [current package manifest](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/replacements-2026-12-20/tested-package-manifest.json)
and [72-notebook audit](replacements-2026-12-20/all-notebooks.json) identify
the integrated snapshot: **1,236 package tests on both dependency profiles** and
**72 notebooks, 949 code cells and 435 figures**, using package source hash
`93bbcf4d69dd3c7656ed508f9a15d6b4b17a26b57c76d718af6a325ae73666ab`.
Follow [the setup instructions](../README.md#setup) to install the sibling package
checkout with its `sklearn` extra. Earlier manifests below remain historical
evidence for their own sources; they are not current-release claims.

Reviewed five notebook workstreams: completed evidence; teaching/consolidation;
data/provenance; release/runner dependencies; and nine package consumer families.

### Preserved execution and merge evidence

| ID | Priority / state | Individual evidence | Next concrete action | Dependency |
|---|---|---|---|---|
| N-E1 | P1 / local complete | [December 19 fix report](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/review-fixes-2026-12-19.md): 83 notebooks, 940 code cells, 425 figures. | Retain the report unchanged as historical evidence, including the then-current 09e nonconvergence. | Protected `_to_delete/hsf-review-fixes-2026-12-19` recovery copy. |
| N-E2 | P1 / local complete | [December 19 display rechecks](notebook-display-rechecks-2026-12-19.json): 3 notebooks, 36 code cells, 18 figures. | Keep these rechecks distinct from the original full batch. | N-E1; saved per-notebook source/environment hashes. |
| N-E3 | P1 / local complete | [First merge manifest](notebook-merges-2026-12-20.json): six pairs, 83 to 77; `08ru`, `08st`, `11de`, `12ij`, `13gj`, `13hi`. | Preserve original parts, links and the first recovery archive. | `_to_delete/hsf-notebook-merges-2026-12-20`; no deletion scheduled. |
| N-E4 | P1 / local complete | [Further consolidation](notebook-consolidation-2026-12-20.json): 77 to 73; `09fg`, `11abc`, `12ef`. | Keep all seven retired originals and their exact move/hash records. | `_to_delete/hsf-package-fixes-2026-12-20`; L. |
| N-E5 | P1 / local complete | [Historical 73-notebook execution audit](notebook-execution.json): 73 passed, 939 code cells, 425 PNG figures; no notebook error output/stderr. | Link this tested snapshot to future immutable package/notebook refs. | L and N-01; successful execution is not empirical model validation. |
| N-E6 | P1 / local complete | [Historical note-update reruns](notebook-note-updates-2026-12-20.json): 5 notebooks, 85 code cells, 33 figures. | Preserve this separate provenance and its reference from the full report. | N-E5; no further source edits without refreshing affected audit entries. |
| N-E7 | P1 / local complete | [Runner checks](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/fix-validation-2026-12-20/notebook-runner-tests.log): 13 tests passed. | Rerun after relevant runner changes; retain failure/concurrent-edit protection and package-import checks. | Fresh local kernels and the tested runner. |
| N-E8 | P1 / local complete | [Previous follow-up audit](notebook-followup-2026-12-20.json): 71/71 passed, 944 executed code cells and 431 figures, no captured notebook stderr; 73 to 71 via `10ab` and `11jk`; original part links retained, NORTA plots in `15a`. | Preserve [merge/preservation manifest](notebook-followup-consolidation-2026-12-20.json) and earlier audits; associate this snapshot with the next reviewed candidate ref. | L; [current index](../INDEX.md); protected follow-up recovery copy. |
| N-E9 | P1 / local checks complete | Package [projection](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/followup-2026-12-20/projection.md), [calendar](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/followup-2026-12-20/calendars.md), [OLS fit](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/followup-2026-12-20/regression-compatibility.md), [OLS diagnostics](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/followup-2026-12-20/ols-diagnostics.md) and [Whittle controls](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/followup-2026-12-20/whittle-controls.md). | Preserve independent regressions and retain the completed 1,130-test integration evidence and complete release gates. | L; behavior and inference changes are documented; no public release claimed. |
| N-E10 | P2 / comparisons complete | [Root/QP/library comparisons](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/followup-2026-12-20/comparisons.md) and [upstream assessment](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/followup-2026-12-20/upstream.md), with separate final source-pinned probes. | Retain the root/state comparison; the later reusable-QP implementation and tests are recorded in N-E12 and the package replacement report. | Host-library semantics, supported versions and measured workloads; no external submission implied. |
| N-E12 | P1 / local complete | [Replacement follow-up](replacements-2026-12-20/notebook-changes.md): eight updated/new lessons and independent dose-response, packing and spline checks. [Full audit](replacements-2026-12-20/all-notebooks.json): 72 notebooks, 949 cells, 435 figures; no captured notebook stderr. | Review package/notebook changes together and pin compatible refs before release; retain dedicated Lasso/SVM lessons. | Local `quanttoolbox[sklearn]`; verified package/cell hashes, visual checks, unchanged raw data. |

### Maintenance and explicit blockers

| ID | Priority / state | Next concrete action | Dependency / acceptance |
|---|---|---|---|
| N-01 | P1 / blocked on reviewed refs | Record compatible package/notebook commit refs and reproducible setup for the next release; main-branch publication does not create a PyPI release. | Package P-07/P-09/P-14; keep the current editable-install requirement explicit. |
| N-02 | P1 / blocked by data | List missing schemas, vintages, ownership and lawful access for 03a ESG inputs, 09bc Trucost/MSCI panels and 09fg CDP issuer histories/targets. | Actual source data and access; retain every existing missing-data or synthetic-example disclosure. |
| N-03 | P1 / blocked by data/provenance | Specify the holdings, emissions, covariance, pathway and scaling inputs needed to reproduce 11de and 11hi results, including the seven-entry `all_results` payload. | Missing stock-level inputs and documented generation procedure; imported plots are not rerun optimizations. |
| N-04 | P2 / blocked by provenance | Record what is required to reproduce 08j full DICE policy runs and the 08pq/ru/st IO/country tables. | Economic optimization setup, complete matrices, units, labels and data vintage; the package supplies only selected building blocks. |
| N-05 | P2 / blocked by source format | Identify omitted 10f carbon-pricing source files/schema and a reference export before proposing loader work. | Readable source inputs and comparison with the original table. |
| N-06 | P2 / ready, narrative audit | Inspect stale future-tense narration, beginning with 03a's references to 03b/03c as planned; prepare minimal corrections. | Current INDEX; a future notebook-source edit requires affected source-hash/audit updates. |
| N-07 | P2 / design only | Inventory warning filters and numerical assertions at changed teaching boundaries. | Zero captured stderr does not prove that no warnings were suppressed; record checks rather than hiding warnings. |
| N-08 | P1 / teaching complete | Retain the verified `10ab`, `11jk`, NORTA and lasso-ordering lessons; defer additional merging unless it improves a common learning sequence. | N-E8; all 71 notebooks rerun, source-part anchors, visual review and independent numerical checks. |
| N-09 | P1 / protected | Keep all prior outputs, data and recovery manifests in place; leave potential deletion decisions separate. | Existing cleanup/merge manifests; `_to_delete` includes protected recovery material. |

### Existing prepared studies and comparisons

These entries preserve the studies already present in the lessons. Their next
steps are specifications or comparisons, not instructions to launch new runs.

| ID | Priority / state | Existing study / evidence | Next concrete action | Dependency / metric |
|---|---|---|---|---|
| S-01 | P2 / prepared | 05c richness, incidence Chao2, species-area/endemics-area and abundance models, corrected in N-E1. | Retain the empirical 95% simulation bands and define an exact small-population rarefaction comparator before extending. | L; field-data provenance, formula/estimator bias and simulation coverage. |
| S-02 | P2 / prepared; retrospective | 09e emissions trend illustration; N-E1 records old nonconvergence, N-E5 records convergence after gradient fixes. | Preserve both histories and the full-history-calibration disclosure; prospective forecasting validation belongs to a separate research study. | L; only 14 observations and full-history calibration currently; convergence is not forecast or uncertainty evidence. |
| S-03 | P2 / prepared | 11abc mixed-norm comparison, formerly 11b. LP is authoritative; SLSQP is diagnostic. | Keep objective normalization, feasibility residuals and objective gaps visible in future extensions. | L; independent LP reference, maximum violation and achieved objective. |
| S-04 | P2 / prepared; partly data-blocked | 11hi feasible reduction ceilings: 50.9728% equity and 49.3450% duration-neutral bonds in the saved examples. | Preserve infeasible/NaN scenarios and the boundary plot; separate recomputed examples from imported stock-level results. | L and N-03; solver feasibility/target residuals, not unconditional feasibility claims. |
| S-05 | P2 / prepared independent comparison | 16d food-security, Poisson-binomial and health-economics exercises. | Keep the independent PMF implementations independent; specify exact enumeration cases before generalizing. | Notebook-local arithmetic and original inputs; total mass and maximum PMF error. |

### Package APIs used by the lessons

Each row remains a separate consumer even where notebooks or APIs overlap.
The complete topic/lesson mapping remains in the chapter table and [INDEX](../INDEX.md).
36 of 72 notebooks directly import the toolbox after the replacement follow-up; this is not a complete
transitive dependency count.

| ID | Priority / state | Consumer and available building blocks | Next concrete action | Dependency / smallest comparison |
|---|---|---|---|---|
| R-01 | P2 / prepared | ESG scoring and migration: 02a/b, 16a; scoring, generator repair and hitting-time APIs. | Specify a known small transition matrix and score transformations. | L; row sums, generator validity, finite/infinite arrival times and ranking stability. |
| R-02 | P2 / prepared; empirical extension blocked | ESG factors/decarbonization/net-zero portfolios: 03, 11, 16b/f; MVO/TE, mixed-norm, ESG tilt and quadratic-risk APIs. | Retain the independent QP comparisons, constraint checks and data-availability disclosures; new empirical frontier studies need separately owned dated inputs. | L, N-02/N-03; objective gap, maximum violation, achieved TE/carbon target; overlaps R-03/R-04. |
| R-03 | P2 / prepared | Risk parity, Black–Litterman and mixture risk in package examples. | Define diagonal-covariance risk budgets and prior/view limiting cases. | L; risk-contribution residuals and Monte Carlo VaR/ES uncertainty; overlap portfolio comparisons without duplicating them. |
| R-04 | P2 / prepared | Performance and greenium: 03c/04c/16f and package examples; backtesting and bond price/yield/sensitivities. | Retain the holdings-ledger, transaction-cost and bond shock-grid checks used by the package examples. | L; wealth/cost reconciliation, price-yield round trip, derivative and second-order approximation error. |
| R-05 | P2 / prepared | Emissions accounting/pathways/trends: 09a/e/fg, 11fg; carbon-budget, Whittle and Kalman APIs. | Keep budget identities and retrospective trend illustrations separate from claims about prospective forecasting performance. | L, S-02, N-02; integral error, MAE/RMSE and interval coverage. |
| R-06 | P2 / prepared; reproduction partly blocked | Physical climate, DICE/scenarios, EEIO and physical-risk indicators: 08/12; selected climate/geographic helpers plus notebook-local models. | Specify mass balance, reference trajectories and geographic resolution checks; list imported results explicitly. | L, N-04; DICE-2016 calibration, geography/units and resolution convergence; not a full climate/IO platform. |
| R-07 | P2 / prepared | Climate credit, migration and LGD: 13; structural/hazard/Markov/Vasicek and copula APIs. | Retain no-stress/zero-horizon checks and explicit scenario assumptions; empirical scoring needs a separate study with observed defaults and exposures. | L; repricing residuals, probability bounds, row sums; Brier/log score needs held-out defaults/exposures. |
| R-08 | P2 / prepared | Ecology, impact, policy and health: 05, 10cde, 16c/d/e; rarefaction, tranche waterfalls, Weitzman/welfare plus local models. | Specify exact small-population, cash-flow and welfare identity references; retain S-01/S-05 separately. | L where imported; conservation/identity errors and source provenance; no causal impact estimate implied. |
| R-09 | P2 / prepared | Statistics and dependence: 15 and package examples; regression, GMM/ML/VARX, copula CDF/PDF/simulation. | Use N-E10 for independent regression/VAR/SVM/spline comparisons and the NORTA lesson for dependence checks; broader statistical coverage studies remain separate. | L; bias, coverage, derivatives, marginal uniformity and Kendall tau; preserve independent implementations. |

### Research boundary

Cost-aware ESG, prospective emissions forecasting, climate-credit validation and
other empirical extensions belong to separately owned research workspaces. Their
local protocols, results and detailed planning records are preserved outside this
publication; these teaching updates do not launch or publish those studies.

### Cross-topic opportunities and negative matches

- Portfolio-library consumers, including possible skfolio/PyPortfolioOpt adapters,
  can use the feasibility/oracle cases in R-02/R-03. No integration or adoption is
  assumed; require matching objectives, constraints and units first.
- The four separate NumPy Financial PRs and their prepared tests/benchmarks are
  tracked individually in the [upstream list](https://github.com/lcrmorin/QuantToolBox/blob/main/docs/library_alternatives.md#upstream-follow-up-2026-12-20).
  Loan/rate/compounding use cases require their own feature refs and Decimal or
  recurrence references; they are not toolbox or notebook release features.
- General preprocessing/binning studies may consume numeric outputs or validation
  fixtures, but this package provides no dedicated optimal-binning engine. No
  OptBinning/feature-engine study or repository is edited by this HSF plan.
- There is no complete live ESG/NGFS/CDP ingestion pipeline, full DICE policy
  optimizer, physical-hazard geospatial engine, causal-identification system or
  competition-submission workflow here. Descriptive markets, engagement and
  accounting lessons (01/04/06/07) remain data exposition unless a separate
  empirical design and accessible inputs are supplied.
