# Chapter tracker

Teaching coverage for all 16 chapters is implemented, subject to the documented
data omissions and imported results. This is not a claim that every empirical
result has been independently reproduced. The collection contains **72 notebooks**;
see [INDEX.md](INDEX.md) for filenames and merged-part navigation, and the
[follow-up plan](#follow-up-plan-2026-12-20) for current actions and blockers.

Status legend: ⬜ not started · 🟨 in progress · ✅ notebook done

Letters identify topics within a chapter. Related topics are combined where
they form one lesson (for example, `13abc` and `13ef`); the original codes
remain visible as part labels inside the merged notebooks.

| # | Chapter | Sections | Status | Notes |
|---|---|---|---|---|
| 0 | Tutorial | 11 | ✅ | `00_tutorial.ipynb` — arrays, strings, plotting, structs, N-D arrays, regression, user functions. NumPy/Matplotlib only. |
| 1 | Introduction | 12 | ✅ | `01_introduction.ipynb`. Needs only pandas/numpy/matplotlib. Reads `pri_regulation_2024.xlsx`/`pri_signatory_2024.xlsx` directly, using the most recent PRI data vintage. |
| 2a | ESG Scoring — Ratings & transitions | 19 | ✅ | `02a_ratings_and_transitions.ipynb`. Rating-scale construction (normal- and beta-based) plus discrete- and continuous-time Markov rating-transition analysis: n-step transitions, stationary distribution (3 methods), monthly↔annual conversion, expected hitting time, generator matrices, and rating stability compared against a real credit-transition matrix. Uses `quanttoolbox.sustainable_finance.entropy.estimate_markov_generator`. |
| 2b | ESG Scoring — Scoring methodology | 25 | ✅ | `02b_scoring_methodology.ipynb`. Weight aggregation/variance propagation, Bates- and Beta-distribution score transforms, basket variance/confidence bands under constant correlation, the q/z/qz/zq/bz scoring-and-aggregation framework (applied to real SEC CEO pay-ratio data), Shannon-entropy scoring, and the LPI/RLI case studies. Gini/selection/precision/ROC/performance/discriminant/KS curves are read directly from their source `.xlsx` data. Backtesting uses spline smoothing (`csaps`). |
| 3a | ESG Investing — Risk premia & factor models | 18 | ✅ | `03a_esg_risk_and_factors.ipynb`. ESG and the cost of debt (illustrative), one- and two-factor (market + ESG) structural risk models with Sherman-Morrison-Woodbury covariance inversion, ESG-tilted minimum-variance portfolios, and a Markowitz mean-variance review (efficient frontier, tangency portfolio/capital market line, beta/pi/alpha decomposition, reverse optimization). All sections are self-contained (hardcoded illustrative parameters). One LASSO regression against proprietary ESG panel data is skipped — that dataset isn't available. |
| 3b | ESG Investing — Pastor-Stambaugh, Pedersen & tracking error | 17 | ✅ | `03b_pastor_pedersen_te.ipynb`. The Pastor-Stambaugh-Taylor ESG taste-for-sustainability model, an "aware vs. unaware investor" market decomposition, the greenium as an endogenous function of ESG-investor market share, a statistical-power/years-to-detect-alpha analysis, the Pedersen-Fitzgibbons-Pomorski ESG-efficient frontier, a CAPM/Tangency/PST/ACLT comparison, and tracking-error-constrained portfolios. All sections self-contained/synthetic. |
| 3c | ESG Investing — Performance measurement | 26 | ✅ | `03c_performance_measurement.ipynb`. Concludes the chapter: bond and equity ESG-index alpha vs. conventional benchmarks (real data), ESG-score distribution by credit quality (kernel density estimation), LASSO factor-intensity paths for ESG vs. style factors (real data), tracking-error-optimal portfolio weights/cost, a synthetic score-performance-pattern taxonomy, and ESG-quintile sorted-portfolio return/alpha analysis. |
| 4ab | ESG Products — Markets, labels, regulation & GSS bonds | 23 | ✅ | `04ab_esg_markets_and_labelled_bonds.ipynb`. Part 1 (04a): ESG fund markets, SFDR and GSS instruments. Part 2 (04b): green, social and sustainability bond issuance and outstanding amounts, with CBI breakdowns by market, region, sector and issuer. |
| 4c | ESG Products — The greenium | 7 | ✅ | `04c_the_greenium.ipynb`. How the greenium is measured (bond-price/YTM example, duration-matched interpolation), a matched Bund/Bobl pair decomposed by yield metric, cross-pair consistency across 7 matched German government bonds, and summary statistics/currency breakdown across a broader weekly corporate-bond panel. Real data throughout. |
| 4d | ESG Products — Real assets & impact investing | 4 | ✅ | `04d_real_assets_impact.ipynb`. PRI signatory growth, impact-fund AUM (dry powder vs. deployed capital), and institutional investors' real-asset allocation mix (private equity/debt, real estate, infrastructure) 2014-2023. Real data throughout. |
| 5a | Impact Investing — Market & instruments | 17 | ✅ | `05a_impact_market_instruments.ipynb`. Opens Chapter 5 with the market/instrument layer: private impact-fund AUM/fund-count/capital-raised (real data), the ImpactAssets 50 fund universe by asset class, blended-finance tranche waterfalls (deterministic scenarios plus a one-factor Gaussian-copula Monte Carlo), the blue-economy fund segment, a counterfactual impact-measurement illustration, and SDG-alignment scoring at country and fund level. |
| 5b | Impact Investing — Biodiversity I: extinction & diversity theory | 21 | ✅ | `05b_biodiversity_extinction_theory.ipynb`. First of three notebooks on Chapter 5's biodiversity/natural-capital case study (continued in 5c, 5d). The Phanerozoic fossil record of extinction (real genus-diversity data), how extinction rates are measured through to the E/MSY metric, IUCN Red List status, and island-biogeography theory (immigration/extinction equilibrium, extinction debt, species-area relationship) tested against real island-survey data. |
| 5c | Impact Investing — Biodiversity II: species-abundance & community-ecology models | 18 | ✅ | `05c_biodiversity_abundance_models.ipynb`. Second of three biodiversity notebooks. How ecologists characterize community diversity from field data: species-abundance distributions and octave binning (real survey data from three independent field studies), classic abundance-model families (geometric/log-series/log-normal/broken-stick), species accumulation and richness estimation (rarefaction, Chao2), and species-area/endemics-area relationships tested against real data. |
| 5d | Impact Investing — Biodiversity III: land use, food systems & forestry | 26 | ✅ | `05d_biodiversity_land_use_food_systems.ipynb`. Third biodiversity notebook. Nine real-data themes: bee-colony stocks, crop production/area/yield concentration and trend, livestock and agricultural-input intensification, food-balance energy/protein/fat supply, agricultural trade openness, world cereal trends, ecological footprint vs. biocapacity by region, food-security indicators, global forest cover and forestry flows, and thermoplastic production. |
| 5e | Impact Investing — Biodiversity IV: pollution & environmental health | 13 | ✅ | `05e_biodiversity_pollution.ipynb`. Fourth biodiversity notebook: dose-response/toxicology curve theory, the US EPA Air Quality Index applied to six cities' real PM2.5 records, pollution-attention and marine-plastic-source statistics, air-pollution disease burden, the cost-of-pollution dataset by country, the EU circular-economy investment gap, and global/cross-country freshwater-withdrawal trends. |
| 5f | Impact Investing — Biodiversity V: bioeconomic & fisheries models | 27 | ✅ | `05f_biodiversity_bioeconomic_models.ipynb`. Fifth and final biodiversity notebook (completes Chapter 5). Bioeconomic population-dynamics theory built up in stages: logistic growth with harvesting (equilibrium-vs-effort bifurcation, four harvest-policy types), Lotka-Volterra predator-prey (basic model, phase-plane, closed orbits, predator harvesting, functional-response types), and a 4-species competitive system. Real-data sections: historical whale-stock recovery, UK fish catch, North Sea cod stock, world capture-fisheries vs. aquaculture, fish discards, rhino populations, and a natural-capital option-value chart. Closes with the Biodiversity Intactness Index, blended-finance/IPBES summary tables, and a mitigation-hierarchy waterfall diagram. |
| 6 | Engagement | 32 | ✅ | `06_engagement.ipynb`. Shareholder engagement: fossil-fuel divestment commitments by institution type, institutional-ownership concentration and cross-country ownership shares, aggregate proxy-voting outcome trends, and a real multi-year proxy-voting dataset (2019-2023) — vote-support distributions, AUM-weighted vs. unweighted averages, region×topic breakdowns, a multi-manager time series, top-25 manager rankings by AUM and by vote support, "Say on Pay"/"Say on Climate" resolution charts, and top asset owners by AUM. |
| 7 | Accounting | 2 | ✅ | `07_accounting.ipynb`. The UN SEEA global implementation-assessment table (Central Framework and Ecosystem Accounting adoption, developed vs. developing countries) and the country-level implementation-stage data behind a reference world map, reproduced as ranked bar charts. |
| 8 | Economic Modeling | 220 | ✅ | Largest chapter overall, split across 18 notebooks (original topics `08a`–`08u`, with EEIO lessons combined in `08pq_eeio_fundamentals_and_carbon_tiers.ipynb`, `08ru_eeio_multiregion_and_trade_carbon.ipynb` and `08st_eeio_carbon_tax_and_country_applications.ipynb`) in three parts. **Part 1 — physical climate science** (`08a`-`08g`): blackbody radiation and greenhouse models, IPCC AR6 feedback decomposition and climate sensitivity, the bistable "Snowball Earth" ice-albedo model, bifurcation theory and the Rössler chaotic attractor, independent temperature-anomaly records and the Global Carbon Budget, regional CO2 shares and multi-gas GWP-100 accounting, and palaeoclimate/bibliometric surveys. **Part 2 — DICE / integrated assessment / social cost of carbon** (`08h`-`08o`): DICE's calibration blocks and carbon/climate module, precomputed optimal-control scenario runs and SCC arithmetic, the four RCP pathways, IAMC15/SR1.5 and SSP scenario databases, NGFS transition scenarios, and EDGAR-based emissions tracking. **Part 3 — environmentally-extended input-output (EEIO) carbon accounting** (`08p`-`08u`): Leontief input-output fundamentals, carbon-intensity tier decomposition, multi-region toy accounting, carbon-tax price pass-through, WIOD/EXIOBASE carbon-tax-by-country tables, and the OECD/non-OECD trade carbon balance. A handful of sections across the chapter need datasets (a multi-region trade table, some country-level lookups, a few proprietary panels) that aren't available — those are noted directly in the relevant notebooks rather than built with placeholder data. |
| 9 | Risk Measures | 50 | ✅ | 5 notebooks covering carbon budgets (`09a`), GHG accounting and portfolio intensity (`09bc_ghg_accounting_and_portfolio_intensity.ipynb`), GWP (`09d`), forecasting (`09e`), pathway alignment and issuer commitment tracking (`09fg_transition_pathways_and_commitment_tracking.ipynb`). The merged 09bc retains the unavailable Trucost/MSCI dataset disclosures; 09g remains partial where CDP data is missing. |
| 10 | Transition Risk | 32 | ✅ | 4 notebooks: project appraisal and transition investment (`10ab_project_appraisal_and_transition_investment.ipynb`, retaining parts `10a`/`10b`), externalities and environmental policy (`10cde_externalities_and_environmental_policy.ipynb`), carbon-pricing data (`10f`) and stranded assets (`10g`). The `10cde` lesson progresses from Pigouvian taxation to comparative statics and Weitzman policy choice under uncertainty. Data-format limitations in 10f remain documented. |
| 11 | Portfolio Optimization | 77 | ✅ | 6 notebooks. Objective construction, quadratic identities and L1 alternatives (`11abc_tracking_error_objectives_and_optimization.ipynb`), decarbonization mechanisms and imported frontier results (`11de_decarbonization_mechanisms_and_results.ipynb`), net-zero pathways and budgets (`11fg_net_zero_pathways_and_carbon_budgets.ipynb`), optimization and stock-level results (`11hi_net_zero_optimization_and_results.ipynb`), thematic instruments and core-satellite allocation (`11jk_thematic_instruments_and_core_satellite.ipynb`, retaining parts `11j`/`11k`) and Barahhou decomposition (`11l`). Missing stock-level inputs remain disclosed; Part 2 of 11hi displays precomputed results rather than recomputing them. |
| 12 | Physical Risk | 50 | ✅ | 6 notebooks: crop/climate tables (`12a`), geodesy/maps (`12b`), grid-resolution formulas and assessment-report comparisons (`12cd_climate_model_grid_resolution.ipynb`), country vulnerability and hazard indicators (`12ef_country_vulnerability_and_hazard_indicators.ipynb`), loss metrics and sector/country exposure (`12gh_physical_risk_losses_and_exposures.ipynb`), hazard distributions and vulnerability curves (`12ij_physical_hazards_and_damage_curves.ipynb`). Original data-provenance notes are retained within each merged part. |
| 13 | Stress Testing | 36 | ✅ | 5 notebooks: structural credit models and climate shocks (`13abc_structural_credit_and_climate_shocks.ipynb`), jump-diffusion/hazards (`13d`), baseline and stressed rating transitions (`13ef_rating_transitions_and_climate_stress.ipynb`), conditional default and portfolio distributions (`13gj_conditional_default_and_portfolio_distributions.ipynb`), and LGD models and calibration (`13hi_lgd_models_and_calibration.ipynb`). All original numerical cross-checks are retained. |
| 14 | Conclusion | 0 | ✅ | No content — nothing to build. |
| 15 | Technical Appendix | 9 | ✅ | Four lessons: copulas, lasso, linear programming and SVM geometry. `15a_copula_functions_and_diagrams` (all major copula families, including a from-scratch Frank-copula level-curve derivation and a plotted NORTA lesson with an analytical lognormal-correlation check), `15b_lasso_regularization_path` (explicit CCD/ADMM convergence, coefficient-path and library-adapter comparisons), `15c_linear_programming_duality` (LP duality, complementary shadow prices, verified to numerical precision), and `15d_svm_margins_and_duality` (new synthetic teaching companion: primal/dual QPs, library classifier, slack, dual weights and margin plots). |
| 16 | Exercise Solution | 10 | ✅ | Worked solutions to exercises from earlier chapters, across 6 notebooks (`16a`-`16f`): `16a` (ESG-score distributions and diversification thresholds, transition/turnover matrices), `16b` (mean-variance/tracking-error portfolio optimization API, ESG-efficient-frontier construction), `16c` (species colonization/extinction hazard-rate model and equilibrium dynamics), `16d` (log-normal food-security model, Poisson-binomial distribution, Weibull value-of-statistical-life), `16e` (Cobb-Douglas consumer welfare under a price shock, CV/EV measures), `16f` (carbon-intensity/WACI portfolio arithmetic, CI-constrained tracking-error optimization, mixed-norm reformulation). |
| 17 | Data | 0 | ⬜ | Empty folder — likely just a pointer to where chapter datasets live, not a chapter itself. |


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
and [72-notebook audit](reports/replacements-2026-12-20/all-notebooks.json) identify
the integrated snapshot: **1,236 package tests on both dependency profiles** and
**72 notebooks, 949 code cells and 435 figures**, using package source hash
`93bbcf4d69dd3c7656ed508f9a15d6b4b17a26b57c76d718af6a325ae73666ab`.
Follow [the setup instructions](README.md#setup) to install the sibling package
checkout with its `sklearn` extra. Earlier manifests below remain historical
evidence for their own sources; they are not current-release claims.

Reviewed five notebook workstreams: completed evidence; teaching/consolidation;
data/provenance; release/runner dependencies; and nine package consumer families.

### Preserved execution and merge evidence

| ID | Priority / state | Individual evidence | Next concrete action | Dependency |
|---|---|---|---|---|
| N-E1 | P1 / local complete | [December 19 fix report](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/review-fixes-2026-12-19.md): 83 notebooks, 940 code cells, 425 figures. | Retain the report unchanged as historical evidence, including the then-current 09e nonconvergence. | Protected `_to_delete/hsf-review-fixes-2026-12-19` recovery copy. |
| N-E2 | P1 / local complete | [December 19 display rechecks](reports/notebook-display-rechecks-2026-12-19.json): 3 notebooks, 36 code cells, 18 figures. | Keep these rechecks distinct from the original full batch. | N-E1; saved per-notebook source/environment hashes. |
| N-E3 | P1 / local complete | [First merge manifest](reports/notebook-merges-2026-12-20.json): six pairs, 83→77; `08ru`, `08st`, `11de`, `12ij`, `13gj`, `13hi`. | Preserve original parts, links and the first recovery archive. | `_to_delete/hsf-notebook-merges-2026-12-20`; no deletion scheduled. |
| N-E4 | P1 / local complete | [Further consolidation](reports/notebook-consolidation-2026-12-20.json): 77→73; `09fg`, `11abc`, `12ef`. | Keep all seven retired originals and their exact move/hash records. | `_to_delete/hsf-package-fixes-2026-12-20`; L. |
| N-E5 | P1 / local complete | [Historical 73-notebook execution audit](reports/notebook-execution.json): 73 passed, 939 code cells, 425 PNG figures; no notebook error output/stderr. | Link this tested snapshot to future immutable package/notebook refs. | L and N-01; successful execution is not empirical model validation. |
| N-E6 | P1 / local complete | [Historical note-update reruns](reports/notebook-note-updates-2026-12-20.json): 5 notebooks, 85 code cells, 33 figures. | Preserve this separate provenance and its reference from the full report. | N-E5; no further source edits without refreshing affected audit entries. |
| N-E7 | P1 / local complete | [Runner checks](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/fix-validation-2026-12-20/notebook-runner-tests.log): 13 tests passed. | Rerun after relevant runner changes; retain failure/concurrent-edit protection and package-import checks. | Fresh local kernels and the tested runner. |
| N-E8 | P1 / local complete | [Previous follow-up audit](reports/notebook-followup-2026-12-20.json): 71/71 passed, 944 executed code cells and 431 figures, no captured notebook stderr; 73→71 via `10ab` and `11jk`; original part links retained, NORTA plots in `15a`. | Preserve [merge/preservation manifest](reports/notebook-followup-consolidation-2026-12-20.json) and earlier audits; associate this snapshot with the next reviewed candidate ref. | L; [current index](INDEX.md); protected follow-up recovery copy. |
| N-E9 | P1 / local checks complete | Package [projection](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/followup-2026-12-20/projection.md), [calendar](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/followup-2026-12-20/calendars.md), [OLS fit](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/followup-2026-12-20/regression-compatibility.md), [OLS diagnostics](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/followup-2026-12-20/ols-diagnostics.md) and [Whittle controls](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/followup-2026-12-20/whittle-controls.md). | Preserve independent regressions and retain the completed 1,130-test integration evidence and complete release gates. | L; behavior and inference changes are documented; no public release claimed. |
| N-E10 | P2 / comparisons complete | [Root/QP/library comparisons](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/followup-2026-12-20/comparisons.md) and [upstream assessment](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/followup-2026-12-20/upstream.md), with separate final source-pinned probes. | Retain the root/state comparison; the later reusable-QP implementation and tests are recorded in N-E12 and the package replacement report. | Host-library semantics, supported versions and measured workloads; no external submission implied. |
| N-E12 | P1 / local complete | [Replacement follow-up](reports/replacements-2026-12-20/notebook-changes.md): eight updated/new lessons and independent dose-response, packing and spline checks. [Full audit](reports/replacements-2026-12-20/all-notebooks.json): 72 notebooks, 949 cells, 435 figures; no captured notebook stderr. | Review package/notebook changes together and pin compatible refs before release; retain dedicated Lasso/SVM lessons. | Local `quanttoolbox[sklearn]`; verified package/cell hashes, visual checks, unchanged raw data. |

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
The complete topic/lesson mapping remains in the chapter table and [INDEX](INDEX.md).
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
