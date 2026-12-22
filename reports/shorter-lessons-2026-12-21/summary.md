# Shorter lessons and shared numerical routines

Completed 22 December 2026; work and recovery capture began 21 December.

## Result

The active collection remains **59 notebooks**. Notebook code fell from **27,018 to 23,441 physical lines** (3,577 fewer, 13.2%). This counts blank lines and comments, not executable statements or total maintained code. Plotting code, data literals and optional examples remain accessible in course files; numerical engines now live in QuantToolBox.

The teaching algorithms remain in the seven pre-course notebooks. DICE remains in Chapter 8. Exercises, equations, domain assumptions and meaningful probability/feasibility checks remain with the lessons.

## Course changes

- 65 plotting/data-preparation helpers are in `notebooks/hsf/course_support`, with source links from lessons. Repeated solver/data-reconstruction details no longer interrupt the worked calculations.
- 10 long literal input tables are in documented fixtures. Every extracted value, including missing values and integer keys, was checked against its preserved source cell.
- Four optional reference pages preserve advanced arrays, additional biodiversity indicators/financing, research-participation rankings and thermoplastic production, including their original code and figures. The saved reference figures are preserved outputs, not new empirical results.
- The welfare exercise uses the existing package results directly, removes repeated closed-form computations labelled as numerical checks, and retains both diagrams and a CV/EV comparison.
- Geography uses the existing resolution formula. The taxonomy drawing is a course helper. PRI participation is introduced once and linked from the real-assets lesson.
- Extinction-pulse comparisons share a three-panel figure. Core versus optional reading is clearer; compact techniques remain visible where the calculation is the lesson.
- The project-appraisal example rejects ambiguous multiple IRRs rather than silently selecting the largest root. Three focused notebook tests cover that convention.

## Package changes

- `sustainable_finance.eeio`: single/multiple-destination footprints, intensity tiers, propagation lengths and carbon-tax incidence. Matrix orientation, units, zero-output handling and pass-through scenario shapes are explicit.
- `optim.l1_minimize.solve_l1_linear_program`: exact transformed-L1 epigraph LP with arbitrary linear constraints and bounds. The net-zero lesson retains its duration/carbon constraints and feasibility diagnostics.
- `sustainable_finance.dice`: explicit configurable DICE-2013R course calibration. The five-year trajectory matches the preserved lesson to a maximum absolute difference of 8.9e-16. Shorter steps now scale transfers, forcing ramps and land decay consistently; the heat-exchange coefficient is not scaled twice. Historical `climate.py` behavior is preserved and its differing conventions are documented.
- API pages and a plotted EEIO/DICE example describe the new capabilities. No package release was published.

## Verification

- **59/59 notebooks passed**, with **1,000 executed code cells and 447 figures**, no notebook errors and no captured notebook stderr.
- **24/24 notebook tests passed**.
- **1,458/1,458 package tests passed on each of the current and minimum dependency profiles**, including 31 new numerical API tests.
- **97/97 documentation examples passed**; the two new example plots were rendered and visually inspected.
- Strict documentation build, targeted type checks, package lint and whitespace checks passed.
- Original 166 tracked workbook/data files are unchanged. Existing research, old reports and recovery material were preserved.
- Final notebook cell hashes and the exact package source hash are verified by the [combined execution record](validated-notebooks.json). It combines the complete collection run with subsequent reruns of corrected/final-edited lessons; earlier failures remain as debugging evidence.
- [Helper/data hashes](support-manifest.json), [preservation checks](preservation.json), [extraction mappings](course-extractions.json) and [size comparisons](size-comparison.json) record the local result. Representative welfare, extinction, DICE and taxonomy figures were visually reviewed.

The minimum dependency run emits existing dependency deprecation/runtime warnings; passing is not a warning-free claim. Notebook warning filters remain. Execution does not independently validate imported empirical result tables or make unavailable source matrices reproducible.

## Recovery and publication

Recovery: `/Users/lucasmorin/Desktop/hsf_project/_to_delete/hsf-shorter-lessons-2026-12-21/`, with hashes in its manifest. This is protected recovery material.

This verification accompanies the repository update. The notebook setup pins the compatible package commit; publishing these repositories does not publish a PyPI release.

## Per-notebook size comparison

| Notebook | Code lines before | Code lines after | Cells after |
|---|---:|---:|---:|
| [00_tutorial.ipynb](../../notebooks/hsf/00_tutorial.ipynb) | 248 | 180 | 57 |
| [00a_linear_models.ipynb](../../notebooks/hsf/00a_linear_models.ipynb) | 150 | 146 | 23 |
| [00b_numerical_methods.ipynb](../../notebooks/hsf/00b_numerical_methods.ipynb) | 137 | 133 | 19 |
| [01_introduction.ipynb](../../notebooks/hsf/01_introduction.ipynb) | 279 | 226 | 16 |
| [02a_ratings_and_transitions.ipynb](../../notebooks/hsf/02a_ratings_and_transitions.ipynb) | 329 | 327 | 41 |
| [02b_scoring_methodology.ipynb](../../notebooks/hsf/02b_scoring_methodology.ipynb) | 699 | 635 | 52 |
| [03a_esg_risk_and_factors.ipynb](../../notebooks/hsf/03a_esg_risk_and_factors.ipynb) | 524 | 466 | 43 |
| [03b_pastor_pedersen_te.ipynb](../../notebooks/hsf/03b_pastor_pedersen_te.ipynb) | 527 | 509 | 38 |
| [03c_performance_measurement.ipynb](../../notebooks/hsf/03c_performance_measurement.ipynb) | 744 | 593 | 49 |
| [04ab_esg_markets_and_labelled_bonds.ipynb](../../notebooks/hsf/04ab_esg_markets_and_labelled_bonds.ipynb) | 301 | 267 | 54 |
| [04c_the_greenium.ipynb](../../notebooks/hsf/04c_the_greenium.ipynb) | 176 | 158 | 23 |
| [04d_real_assets_impact.ipynb](../../notebooks/hsf/04d_real_assets_impact.ipynb) | 72 | 61 | 13 |
| [05a_impact_market_instruments.ipynb](../../notebooks/hsf/05a_impact_market_instruments.ipynb) | 374 | 374 | 45 |
| [05b_biodiversity_extinction_theory.ipynb](../../notebooks/hsf/05b_biodiversity_extinction_theory.ipynb) | 545 | 547 | 51 |
| [05c_biodiversity_abundance_models.ipynb](../../notebooks/hsf/05c_biodiversity_abundance_models.ipynb) | 577 | 552 | 47 |
| [05d_biodiversity_land_use_food_systems.ipynb](../../notebooks/hsf/05d_biodiversity_land_use_food_systems.ipynb) | 1032 | 949 | 60 |
| [05e_biodiversity_pollution.ipynb](../../notebooks/hsf/05e_biodiversity_pollution.ipynb) | 483 | 469 | 32 |
| [05f_biodiversity_bioeconomic_models.ipynb](../../notebooks/hsf/05f_biodiversity_bioeconomic_models.ipynb) | 798 | 631 | 45 |
| [06_engagement.ipynb](../../notebooks/hsf/06_engagement.ipynb) | 485 | 444 | 42 |
| [07_accounting.ipynb](../../notebooks/hsf/07_accounting.ipynb) | 99 | 99 | 15 |
| [08ab_energy_balance_and_climate_sensitivity.ipynb](../../notebooks/hsf/08ab_energy_balance_and_climate_sensitivity.ipynb) | 686 | 686 | 53 |
| [08cd_nonlinear_climate_dynamics.ipynb](../../notebooks/hsf/08cd_nonlinear_climate_dynamics.ipynb) | 930 | 896 | 39 |
| [08efo_observed_warming_emissions_and_tracking.ipynb](../../notebooks/hsf/08efo_observed_warming_emissions_and_tracking.ipynb) | 933 | 889 | 65 |
| [08g_palaeoclimate_consensus.ipynb](../../notebooks/hsf/08g_palaeoclimate_consensus.ipynb) | 462 | 396 | 21 |
| [08hij_dice_calibration_dynamics_and_scenarios.ipynb](../../notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb) | 1035 | 919 | 76 |
| [08klmn_climate_scenarios_and_transition_risk.ipynb](../../notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb) | 878 | 714 | 68 |
| [08pq_eeio_fundamentals_and_carbon_tiers.ipynb](../../notebooks/hsf/08pq_eeio_fundamentals_and_carbon_tiers.ipynb) | 454 | 409 | 33 |
| [08ru_eeio_multiregion_and_trade_carbon.ipynb](../../notebooks/hsf/08ru_eeio_multiregion_and_trade_carbon.ipynb) | 408 | 373 | 25 |
| [08st_eeio_carbon_tax_and_country_applications.ipynb](../../notebooks/hsf/08st_eeio_carbon_tax_and_country_applications.ipynb) | 381 | 303 | 29 |
| [09ae_emissions_forecasts_and_carbon_budgets.ipynb](../../notebooks/hsf/09ae_emissions_forecasts_and_carbon_budgets.ipynb) | 626 | 587 | 36 |
| [09bc_ghg_accounting_and_portfolio_intensity.ipynb](../../notebooks/hsf/09bc_ghg_accounting_and_portfolio_intensity.ipynb) | 234 | 234 | 26 |
| [09d_gwp_radiative_forcing.ipynb](../../notebooks/hsf/09d_gwp_radiative_forcing.ipynb) | 195 | 154 | 17 |
| [09fg_transition_pathways_and_commitment_tracking.ipynb](../../notebooks/hsf/09fg_transition_pathways_and_commitment_tracking.ipynb) | 842 | 359 | 37 |
| [10ab_project_appraisal_and_transition_investment.ipynb](../../notebooks/hsf/10ab_project_appraisal_and_transition_investment.ipynb) | 241 | 235 | 23 |
| [10cde_externalities_and_environmental_policy.ipynb](../../notebooks/hsf/10cde_externalities_and_environmental_policy.ipynb) | 496 | 354 | 38 |
| [10f_carbon_pricing_landscape.ipynb](../../notebooks/hsf/10f_carbon_pricing_landscape.ipynb) | 82 | 82 | 15 |
| [10g_stranded_fossil_assets.ipynb](../../notebooks/hsf/10g_stranded_fossil_assets.ipynb) | 186 | 186 | 13 |
| [11abc_tracking_error_objectives_and_optimization.ipynb](../../notebooks/hsf/11abc_tracking_error_objectives_and_optimization.ipynb) | 381 | 381 | 28 |
| [11de_decarbonization_mechanisms_and_results.ipynb](../../notebooks/hsf/11de_decarbonization_mechanisms_and_results.ipynb) | 582 | 538 | 33 |
| [11fghil_net_zero_pathways_portfolios_and_risk.ipynb](../../notebooks/hsf/11fghil_net_zero_pathways_portfolios_and_risk.ipynb) | 1339 | 1016 | 66 |
| [11jk_thematic_instruments_and_core_satellite.ipynb](../../notebooks/hsf/11jk_thematic_instruments_and_core_satellite.ipynb) | 381 | 261 | 20 |
| [12a_crop_climate_indices.ipynb](../../notebooks/hsf/12a_crop_climate_indices.ipynb) | 56 | 56 | 11 |
| [12bcd_geography_and_climate_model_resolution.ipynb](../../notebooks/hsf/12bcd_geography_and_climate_model_resolution.ipynb) | 904 | 409 | 54 |
| [12efgh_vulnerability_exposure_and_losses.ipynb](../../notebooks/hsf/12efgh_vulnerability_exposure_and_losses.ipynb) | 521 | 483 | 63 |
| [12ij_physical_hazards_and_damage_curves.ipynb](../../notebooks/hsf/12ij_physical_hazards_and_damage_curves.ipynb) | 213 | 213 | 22 |
| [13abcd_structural_and_jump_credit_risk.ipynb](../../notebooks/hsf/13abcd_structural_and_jump_credit_risk.ipynb) | 484 | 466 | 47 |
| [13ef_rating_transitions_and_climate_stress.ipynb](../../notebooks/hsf/13ef_rating_transitions_and_climate_stress.ipynb) | 343 | 287 | 28 |
| [13gj_conditional_default_and_portfolio_distributions.ipynb](../../notebooks/hsf/13gj_conditional_default_and_portfolio_distributions.ipynb) | 358 | 329 | 49 |
| [13hi_lgd_models_and_calibration.ipynb](../../notebooks/hsf/13hi_lgd_models_and_calibration.ipynb) | 289 | 271 | 33 |
| [15a_copula_functions_and_diagrams.ipynb](../../notebooks/hsf/15a_copula_functions_and_diagrams.ipynb) | 568 | 451 | 58 |
| [15b_lasso_regularization_path.ipynb](../../notebooks/hsf/15b_lasso_regularization_path.ipynb) | 278 | 274 | 25 |
| [15c_linear_programming_duality.ipynb](../../notebooks/hsf/15c_linear_programming_duality.ipynb) | 178 | 174 | 29 |
| [15d_svm_margins_and_duality.ipynb](../../notebooks/hsf/15d_svm_margins_and_duality.ipynb) | 185 | 179 | 25 |
| [16a_chap2_esg_scoring.ipynb](../../notebooks/hsf/16a_chap2_esg_scoring.ipynb) | 419 | 397 | 37 |
| [16b_chap3_esg_investing.ipynb](../../notebooks/hsf/16b_chap3_esg_investing.ipynb) | 433 | 433 | 45 |
| [16c_chap5_biodiversity_dynamics.ipynb](../../notebooks/hsf/16c_chap5_biodiversity_dynamics.ipynb) | 430 | 430 | 32 |
| [16d_chap5_risk_and_health_economics.ipynb](../../notebooks/hsf/16d_chap5_risk_and_health_economics.ipynb) | 267 | 263 | 29 |
| [16e_chap10_transition_risk_welfare.ipynb](../../notebooks/hsf/16e_chap10_transition_risk_welfare.ipynb) | 184 | 40 | 12 |
| [16f_chap11_carbon_portfolio_optimization.ipynb](../../notebooks/hsf/16f_chap11_carbon_portfolio_optimization.ipynb) | 577 | 548 | 49 |
