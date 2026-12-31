# Course source and location catalogue

## MATLAB source corrections

Use these notes to compare a worked result with the [original chapter scripts](https://github.com/lcrmorin/hfs-archive/tree/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF). The links identify the exact source lines. The comparisons use the scripts, the supplied inputs where available and independent Python calculations. The [QuantToolBox correction register](https://github.com/lcrmorin/QuantToolBox/blob/main/docs/matlab_bugs_found.md) covers reusable functions.

### Confirmed chapter issues

| Lesson | Evidence from the source | How to read the Python result |
|---|---|---|
| [Ice-albedo equilibria](notebooks/hsf/08cd_nonlinear_climate_dynamics.ipynb) | [chap8_physic4i.m](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/8.%20Economic%20Modeling/chap8_physic4i.m#L17-L24) looks for one crossing between 280 and 350 K. At η = 1.9235 the endpoints have the same sign, with two crossings inside. | Splitting the interval at the flux maximum recovers both warm equilibria near 280.0005 and 283.2621 K. The cold equilibrium is near 233.3773 K. |
| [DICE equilibrium](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb) | [chap8_dice12a.m](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/8.%20Economic%20Modeling/chap8_dice12a.m#L35-L40) inverts `I − Φ` for a [carbon matrix](https://github.com/lcrmorin/QuantToolBox/blob/0b44478ef71ec342f95918574c67659ce866fc9f/reference/hsf_toolbox_matlab/hsf/dice_temperature_matrix.m#L7-L11) whose columns sum to one. The matrix being inverted is singular. | Carbon moves between reservoirs. With continuing positive net inflows there is no finite total stock at equilibrium. The temperature response to constant forcing has a separate steady state. |
| [DICE pulse response](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb) | [chap8_dice12c.m](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/8.%20Economic%20Modeling/chap8_dice12c.m#L8-L13) selects five-year steps. The [200 observations include the initial state](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/8.%20Economic%20Modeling/chap8_dice12c.m#L35-L44), yet the [axis counts from 1 to 200 in years](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/8.%20Economic%20Modeling/chap8_dice12c.m#L75-L92). | The original series spans 199 five-year intervals, or 995 years. The course uses annual transitions from year zero and checks a one-year pulse against the no-pulse baseline. The source issue is the time axis. |
| [Climate scenario ranges](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb) | [chap8_iam_scenario11.m](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/8.%20Economic%20Modeling/chap8_iam_scenario11.m#L11-L30) overwrites early means and spreads with zero. Its [legend](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/8.%20Economic%20Modeling/chap8_iam_scenario11.m#L71-L73) calls the bands confidence intervals. | The third supplied series has no finite observations in 2015–20. In 2022 it has 30 and their spread is nonzero. Show the available count and empirical quantiles, leaving years without data blank. |
| [Annual reductions](notebooks/hsf/09ae_emissions_forecasts_and_carbon_budgets.ipynb) | [chap9_carbon_budget5.m](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/9.%20Risk%20Measures/chap9_carbon_budget5.m#L10-L22) uses 0.001 for the first curve but [labels it 0%](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/9.%20Risk%20Measures/chap9_carbon_budget5.m#L46-L48). | The legend reads **0.1%**. The example treats 580, 420 and 300 GtCO₂ as thresholds because the script leaves the event behind its probabilities unclear. |
| [Feasible bond portfolios](notebooks/hsf/11abc_tracking_error_objectives_and_optimization.ipynb) | [chap11_basic4.m](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/11.%20Portfolio%20Optimization/chap11_basic4.m#L51-L82) sweeps cuts up to 68%, collecting weights without the optimization exit flag. It plots achieved cuts, but accepts candidates without checking the constraints. | Under the same bounds the lowest intensity is 63.1975 against 184.39 for the benchmark. The maximum cut is 65.726%, leaving 23 of 241 requests infeasible. They are shaded and excluded from the fitted curve. |
| [Exercise 3.1, attribution](notebooks/hsf/16b_chap3_esg_investing.ipynb) | [chap16_chap3_exercise1.m](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/16.%20Exercise%20Solution/chap16_chap3_exercise1.m#L283-L322) uses the constrained portfolio’s asset alphas to report equal-weight alpha against the unconstrained portfolio. This duplicates the constrained result. | Use the beta and risk premium of the same benchmark in each column. The equal-weight alphas are approximately **0 bp** against the unconstrained portfolio and **30.31 bp** against the constrained one. |
| [Exercise 11.1, bond weights](notebooks/hsf/16f_chap11_carbon_portfolio_optimization.ipynb) | [chap16_chap11_exercise1.m](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/16.%20Exercise%20Solution/chap16_chap11_exercise1.m#L300-L340) prints the Euclidean distance as `AS(x)`. [Chapter 11](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/11.%20Portfolio%20Optimization/chap11_basic4.m#L23-L34) distinguishes that norm from active share. | Label the L2 distance separately. Active share is half the sum of absolute active weights. The quadratic objective is unchanged. |

### Cases where the distinction matters

- **Ratings.** A twelfth root can reconstruct an annual matrix and still contain negative probabilities. The [literal matrix](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/2.%20ESG%20Scoring/chap2_rating_markov0.m#L1-L11) has 11 such entries in its principal root at a tolerance of `1e-12`. The more precise workbook used in [the lesson](notebooks/hsf/02a_ratings_and_transitions.ipynb) gives 12. Check the input and stochasticity before comparing counts.
- **Engagement and emissions.** The [institutional market-share calculation](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/6.%20Engagement/chap6_institutional1.m#L8-L15) and [two-company emissions calculation](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/9.%20Risk%20Measures/chap9_carbon_ci1.m#L18-L42) already use the correct denominators. The [engagement](notebooks/hsf/06_engagement.ipynb) and [intensity](notebooks/hsf/09bc_ghg_accounting_and_portfolio_intensity.ipynb) lessons clarify those formulas. The equal-weight case gives 18.75 for weighted average intensity and about 13.10 for the ratio of totals.
- **Cumulative budgets.** [The continuous calculation](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/11.%20Portfolio%20Optimization/chap11_net_zero3.m#L29-L36) integrates over elapsed time. The [annual budget exercise](notebooks/hsf/11fghil_net_zero_pathways_portfolios_and_risk.ipynb) sums dated flows including both endpoints. These are different conventions. The source’s strict sign test also excludes exact endpoint solutions.
- **Credit calibration.** [chap13_credit18.m](https://github.com/lcrmorin/hfs-archive/blob/1023b2e3d2c946150b70d990823ceea89faebb6f/HSF/13.%20Stress%20Testing/chap13_credit18.m#L19-L26) minimizes squared error from a single starting point. The [advanced calibration lesson](notebooks/hsf/13hi_lgd_models_and_calibration.ipynb) shows why a target can admit two correlations or none. A single fitted value cannot establish uniqueness.

## Main-course grouping, 22 December 2026

| Former notebook | Current lesson section |
|---|---|
| `10f_carbon_pricing_landscape.ipynb` | [Carbon pricing and stranded assets](notebooks/hsf/10fg_carbon_pricing_and_stranded_assets.ipynb#part-10f) |
| `10g_stranded_fossil_assets.ipynb` | [Carbon pricing and stranded assets](notebooks/hsf/10fg_carbon_pricing_and_stranded_assets.ipynb#part-10g) |
| `08pq_eeio_fundamentals_and_carbon_tiers.ipynb` | [Input-output carbon accounting](notebooks/hsf/08pqru_input_output_carbon_accounting.ipynb#part-08p) |
| `08ru_eeio_multiregion_and_trade_carbon.ipynb` | [Input-output carbon accounting](notebooks/hsf/08pqru_input_output_carbon_accounting.ipynb#part-08r) |

Applied exercise notebooks remain separate in Chapter 16.

## Main-course grouping, 21 December 2026

| Former notebook | Current lesson |
|---|---|
| `08ef_observed_warming_and_emissions.ipynb` | [Observed warming, emissions and country comparisons](notebooks/hsf/08efo_observed_warming_emissions_and_tracking.ipynb#part-08e) |
| `08o_cop_emissions_tracking.ipynb` | [Country emissions and COP comparisons](notebooks/hsf/08efo_observed_warming_emissions_and_tracking.ipynb#part-08o) |
| `08klm_climate_scenario_families.ipynb` | [Climate scenarios and transition risk](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb#part-08k) |
| `08n_iam_ngfs_transition_scenarios.ipynb` | [NGFS macroeconomic transition scenarios](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb#part-08n) |

Source codes remain in compatibility anchors and this catalogue; student-facing headings use topic names.

This catalogue records former paths and their current destinations. Historical
notebooks and run reports remain available in Git and verified recovery copies.
The student-facing reading order is in [PRECOURSE.md](PRECOURSE.md).

## Technical lessons

Each former implementation notebook is now part of the corresponding lesson.
Methods, examples and exercises are in one file.

| Former implementation | Current lesson |
|---|---|
| `notebooks/hsf/implementations/00_tutorial.ipynb` | [Numerical foundations](notebooks/hsf/00_tutorial.ipynb#methods) |
| `notebooks/hsf/implementations/15a_copula_functions_and_diagrams.ipynb` | [Probability and simulation](notebooks/hsf/15a_copula_functions_and_diagrams.ipynb#methods) |
| `notebooks/hsf/implementations/00a_linear_models.ipynb` | [Linear models](notebooks/hsf/00a_linear_models.ipynb#methods) |
| `notebooks/hsf/implementations/15c_linear_programming_duality.ipynb` | [Constrained optimization: LP and QP](notebooks/hsf/15c_linear_programming_duality.ipynb#methods) |
| `notebooks/hsf/implementations/15b_lasso_regularization_path.ipynb` | [Ridge, Lasso and ElasticNet](notebooks/hsf/00a_linear_models.ipynb#regularization-methods) |
| `notebooks/hsf/implementations/15d_svm_margins_and_duality.ipynb` | [Logistic regression and SVM](notebooks/hsf/15d_svm_margins_and_duality.ipynb#methods) |
| `notebooks/hsf/implementations/00b_numerical_methods.ipynb` | [Roots, interpolation, integration and ODEs](notebooks/hsf/00b_numerical_methods.ipynb#methods) |

## Grouped main-course topics

The following 23 original notebooks now form ten related lessons. Each destination
has Markdown part headings and retains the original calculations. Old filenames
can be found at the [preceding revision](https://github.com/lcrmorin/HSF-Notebooks/tree/100428e4a842f294a47cb0e1c6d99450990770b6/notebooks/hsf).
The [construction record](reports/course-flow-2026-12-21/construction.json)
contains exact source-cell hashes and verified local recovery paths.

| Original notebook | Current notebook and part |
|---|---|
| `08a_physics_energy_balance.ipynb` | [Energy balance and climate sensitivity: 08a](notebooks/hsf/08ab_energy_balance_and_climate_sensitivity.ipynb#part-08a) |
| `08b_physics_feedbacks_sensitivity.ipynb` | [Energy balance and climate sensitivity: 08b](notebooks/hsf/08ab_energy_balance_and_climate_sensitivity.ipynb#part-08b) |
| `08c_physics_ice_albedo.ipynb` | [Nonlinear climate dynamics: 08c](notebooks/hsf/08cd_nonlinear_climate_dynamics.ipynb#part-08c) |
| `08d_physics_bifurcations_chaos.ipynb` | [Nonlinear climate dynamics: 08d](notebooks/hsf/08cd_nonlinear_climate_dynamics.ipynb#part-08d) |
| `08e_anthropogenic_temperature_carbon_budget.ipynb` | [Observed warming and emissions: 08e](notebooks/hsf/08efo_observed_warming_emissions_and_tracking.ipynb#part-08e) |
| `08f_anthropogenic_shares_intensity_multigas.ipynb` | [Observed warming and emissions: 08f](notebooks/hsf/08efo_observed_warming_emissions_and_tracking.ipynb#part-08f) |
| `08h_dice_calibration_building_blocks.ipynb` | [DICE: calibration, dynamics and scenarios: 08h](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb#part-08h) |
| `08i_dice_carbon_climate_module.ipynb` | [DICE: calibration, dynamics and scenarios: 08i](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb#part-08i) |
| `08j_dice_scenario_runs_and_scc.ipynb` | [DICE: calibration, dynamics and scenarios: 08j](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb#part-08j) |
| `08k_iam_rcp_pathways.ipynb` | [Climate scenario families and databases: 08k](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb#part-08k) |
| `08l_iam_scenario_databases.ipynb` | [Climate scenario families and databases: 08l](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb#part-08l) |
| `08m_iam_ssp_pathways.ipynb` | [Climate scenario families and databases: 08m](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb#part-08m) |
| `09e_emission_trend_forecasting.ipynb` | [Emissions forecasts and carbon budgets: 09e](notebooks/hsf/09ae_emissions_forecasts_and_carbon_budgets.ipynb#part-09e) |
| `09a_carbon_budget_accounting.ipynb` | [Emissions forecasts and carbon budgets: 09a](notebooks/hsf/09ae_emissions_forecasts_and_carbon_budgets.ipynb#part-09a) |
| `11fg_net_zero_pathways_and_carbon_budgets.ipynb` | [Net-zero pathways, portfolios and risk: 11fg](notebooks/hsf/11fghil_net_zero_pathways_portfolios_and_risk.ipynb#part-11fg) |
| `11hi_net_zero_optimization_and_results.ipynb` | [Net-zero pathways, portfolios and risk: 11hi](notebooks/hsf/11fghil_net_zero_pathways_portfolios_and_risk.ipynb#part-11hi) |
| `11l_net_zero_barahhou_te_decomposition.ipynb` | [Net-zero pathways, portfolios and risk: 11l](notebooks/hsf/11fghil_net_zero_pathways_portfolios_and_risk.ipynb#part-11l) |
| `12b_geodesy_wind_and_map_projections.ipynb` | [Geography and climate-model resolution: 12b](notebooks/hsf/12bcd_geography_and_climate_model_resolution.ipynb#part-12b) |
| `12cd_climate_model_grid_resolution.ipynb` | [Geography and climate-model resolution: 12cd](notebooks/hsf/12bcd_geography_and_climate_model_resolution.ipynb#part-12cd) |
| `12ef_country_vulnerability_and_hazard_indicators.ipynb` | [Vulnerability, exposure and physical losses: 12ef](notebooks/hsf/12efgh_vulnerability_exposure_and_losses.ipynb#part-12ef) |
| `12gh_physical_risk_losses_and_exposures.ipynb` | [Vulnerability, exposure and physical losses: 12gh](notebooks/hsf/12efgh_vulnerability_exposure_and_losses.ipynb#part-12gh) |
| `13abc_structural_credit_and_climate_shocks.ipynb` | [Structural and jump credit risk: 13abc](notebooks/hsf/13abcd_structural_and_jump_credit_risk.ipynb#part-13abc) |
| `13d_jump_diffusion_and_hazard_curves.ipynb` | [Structural and jump credit risk: 13d](notebooks/hsf/13abcd_structural_and_jump_credit_risk.ipynb#part-13d) |

## Earlier implementation companions

The earlier consolidation moved shared methods to the pre-course and restored
application definitions to their execution positions. Its
[construction record](reports/course-consolidation-2026-12-21/construction.json)
retains the original evidence. The table below points to current destinations;
former paths are relative to `notebooks/hsf/`. Retired companion versions remain
available at [their preceding revision](https://github.com/lcrmorin/HSF-Notebooks/tree/46f6a1154c874e532f1c8ebba5d3625daed62421/notebooks/hsf/implementations).

| Former companion | Applied material | Shared technique or model check |
|---|---|---|
| `implementations/08n_iam_ngfs_transition_scenarios.ipynb` | [Applied lesson](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb#model-notes-08n) | [Related explanation](notebooks/hsf/15a_copula_functions_and_diagrams.ipynb#technique-08k) |
| `implementations/08g_palaeoclimate_consensus.ipynb` | [Applied lesson](notebooks/hsf/08g_palaeoclimate_consensus.ipynb#model-notes) | [Related explanation](notebooks/hsf/00b_numerical_methods.ipynb#methods) |
| `implementations/09fg_transition_pathways_and_commitment_tracking.ipynb` | [Applied lesson](notebooks/hsf/09fg_transition_pathways_and_commitment_tracking.ipynb#model-notes) | [Related explanation](notebooks/hsf/09fg_transition_pathways_and_commitment_tracking.ipynb#model-check) |
| `implementations/13ef_rating_transitions_and_climate_stress.ipynb` | [Applied lesson](notebooks/hsf/13ef_rating_transitions_and_climate_stress.ipynb#model-notes) | [Related explanation](notebooks/hsf/comparisons/time_series_models.ipynb#technique-13ef) |
| `implementations/08ru_eeio_multiregion_and_trade_carbon.ipynb` | [Applied lesson](notebooks/hsf/08pqru_input_output_carbon_accounting.ipynb#model-notes) | [Related explanation](notebooks/hsf/08pqru_input_output_carbon_accounting.ipynb#model-check) |
| `implementations/12cd_climate_model_grid_resolution.ipynb` | [Applied lesson](notebooks/hsf/12bcd_geography_and_climate_model_resolution.ipynb#model-notes-12cd) | [Related explanation](notebooks/hsf/12bcd_geography_and_climate_model_resolution.ipynb#model-check-12cd) |
| `implementations/05c_biodiversity_abundance_models.ipynb` | [Applied lesson](notebooks/hsf/05c_biodiversity_abundance_models.ipynb#model-notes) | [Related explanation](notebooks/hsf/05c_biodiversity_abundance_models.ipynb#model-check) |
| `implementations/11jk_thematic_instruments_and_core_satellite.ipynb` | [Applied lesson](notebooks/hsf/11jk_thematic_instruments_and_core_satellite.ipynb#model-notes) | [Related explanation](notebooks/hsf/11jk_thematic_instruments_and_core_satellite.ipynb#model-check) |
| `implementations/05d_biodiversity_land_use_food_systems.ipynb` | [Applied lesson](notebooks/hsf/05d_biodiversity_land_use_food_systems.ipynb#model-notes) | [Related explanation](notebooks/hsf/00_tutorial.ipynb#technique-05d) |
| `implementations/13d_jump_diffusion_and_hazard_curves.ipynb` | [Applied lesson](notebooks/hsf/13abcd_structural_and_jump_credit_risk.ipynb#model-notes-13d) | [Related explanation](notebooks/hsf/13abcd_structural_and_jump_credit_risk.ipynb#model-check-13d) |
| `implementations/08k_iam_rcp_pathways.ipynb` | [Applied lesson](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb#model-notes-08k) | [Related explanation](notebooks/hsf/15a_copula_functions_and_diagrams.ipynb#technique-08k) |
| `implementations/08e_anthropogenic_temperature_carbon_budget.ipynb` | [Applied lesson](notebooks/hsf/08efo_observed_warming_emissions_and_tracking.ipynb#model-notes-08e) | [Related explanation](notebooks/hsf/00a_linear_models.ipynb#methods) |
| `implementations/09d_gwp_radiative_forcing.ipynb` | [Applied lesson](notebooks/hsf/09d_gwp_radiative_forcing.ipynb#model-notes) | [Related explanation](notebooks/hsf/00b_numerical_methods.ipynb#methods) |
| `implementations/05a_impact_market_instruments.ipynb` | [Applied lesson](notebooks/hsf/05a_impact_market_instruments.ipynb#model-notes) | [Related explanation](notebooks/hsf/05a_impact_market_instruments.ipynb#model-check) |
| `implementations/02a_ratings_and_transitions.ipynb` | [Applied lesson](notebooks/hsf/02a_ratings_and_transitions.ipynb#model-notes) | [Related explanation](notebooks/hsf/comparisons/time_series_models.ipynb#technique-02a) |
| `implementations/08o_cop_emissions_tracking.ipynb` | [Applied lesson](notebooks/hsf/08efo_observed_warming_emissions_and_tracking.ipynb#model-notes-08o) | [Related explanation](notebooks/hsf/00_tutorial.ipynb#technique-08o) |
| `implementations/07_accounting.ipynb` | [Applied lesson](notebooks/hsf/07_accounting.ipynb#model-notes) | [Related explanation](notebooks/hsf/00_tutorial.ipynb#technique-07) |
| `implementations/11de_decarbonization_mechanisms_and_results.ipynb` | [Applied lesson](notebooks/hsf/11de_decarbonization_mechanisms_and_results.ipynb#model-notes) | [Related explanation](notebooks/hsf/11de_decarbonization_mechanisms_and_results.ipynb#model-check) |
| `implementations/08c_physics_ice_albedo.ipynb` | [Applied lesson](notebooks/hsf/08cd_nonlinear_climate_dynamics.ipynb#model-notes-08c) | [Related explanation](notebooks/hsf/00b_numerical_methods.ipynb#methods) |
| `implementations/08b_physics_feedbacks_sensitivity.ipynb` | [Applied lesson](notebooks/hsf/08ab_energy_balance_and_climate_sensitivity.ipynb#model-notes-08b) | [Related explanation](notebooks/hsf/15a_copula_functions_and_diagrams.ipynb#technique-08b) |
| `implementations/16f_chap11_carbon_portfolio_optimization.ipynb` | [Applied lesson](notebooks/hsf/16f_chap11_carbon_portfolio_optimization.ipynb#model-notes) | [Related explanation](notebooks/hsf/15c_linear_programming_duality.ipynb#technique-16f) |
| `implementations/03c_performance_measurement.ipynb` | [Applied lesson](notebooks/hsf/03c_performance_measurement.ipynb#model-notes) | [Related explanation](notebooks/hsf/00a_linear_models.ipynb#methods) |
| `implementations/05f_biodiversity_bioeconomic_models.ipynb` | [Applied lesson](notebooks/hsf/05f_biodiversity_bioeconomic_models.ipynb#model-notes) | [Related explanation](notebooks/hsf/00b_numerical_methods.ipynb#methods) |
| `implementations/08i_dice_carbon_climate_module.ipynb` | [Applied lesson](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb#model-notes-08i) | [Related explanation](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb#model-check-08i) |
| `implementations/10f_carbon_pricing_landscape.ipynb` | [Applied lesson](notebooks/hsf/10fg_carbon_pricing_and_stranded_assets.ipynb#part-10f) | [Related explanation](notebooks/hsf/10fg_carbon_pricing_and_stranded_assets.ipynb#part-10f) |
| `implementations/16d_chap5_risk_and_health_economics.ipynb` | [Applied lesson](notebooks/hsf/16d_chap5_risk_and_health_economics.ipynb#model-notes) | [Related explanation](notebooks/hsf/15a_copula_functions_and_diagrams.ipynb#technique-16d) |
| `implementations/16a_chap2_esg_scoring.ipynb` | [Applied lesson](notebooks/hsf/16a_chap2_esg_scoring.ipynb#model-notes) | [Related explanation](notebooks/hsf/16a_chap2_esg_scoring.ipynb#model-check) |
| `implementations/11l_net_zero_barahhou_te_decomposition.ipynb` | [Applied lesson](notebooks/hsf/11fghil_net_zero_pathways_portfolios_and_risk.ipynb#model-notes-11l) | [Related explanation](notebooks/hsf/11de_decarbonization_mechanisms_and_results.ipynb#model-check) |
| `implementations/02b_scoring_methodology.ipynb` | [Applied lesson](notebooks/hsf/02b_scoring_methodology.ipynb#model-notes) | [Related explanation](notebooks/hsf/00_tutorial.ipynb#technique-02b) |
| `implementations/08f_anthropogenic_shares_intensity_multigas.ipynb` | [Applied lesson](notebooks/hsf/08efo_observed_warming_emissions_and_tracking.ipynb#model-notes-08f) | [Related explanation](notebooks/hsf/00_tutorial.ipynb#technique-05d) |
| `implementations/10cde_externalities_and_environmental_policy.ipynb` | [Applied lesson](notebooks/hsf/10cde_externalities_and_environmental_policy.ipynb#model-notes) | [Related explanation](notebooks/hsf/00b_numerical_methods.ipynb#methods) |
| `implementations/16b_chap3_esg_investing.ipynb` | [Applied lesson](notebooks/hsf/16b_chap3_esg_investing.ipynb#model-notes) | [Related explanation](notebooks/hsf/16b_chap3_esg_investing.ipynb#model-check) |
| `implementations/03b_pastor_pedersen_te.ipynb` | [Applied lesson](notebooks/hsf/03b_pastor_pedersen_te.ipynb#model-notes) | [Related explanation](notebooks/hsf/16b_chap3_esg_investing.ipynb#model-check) |
| `implementations/08h_dice_calibration_building_blocks.ipynb` | [Applied lesson](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb#model-notes-08h) | [Related explanation](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb#model-check-08h) |
| `implementations/09bc_ghg_accounting_and_portfolio_intensity.ipynb` | [Applied lesson](notebooks/hsf/09bc_ghg_accounting_and_portfolio_intensity.ipynb#model-notes) | [Related explanation](notebooks/hsf/09bc_ghg_accounting_and_portfolio_intensity.ipynb#model-check) |
| `implementations/12a_crop_climate_indices.ipynb` | [Applied lesson](notebooks/hsf/12a_crop_climate_indices.ipynb#model-notes) | [Related explanation](notebooks/hsf/00_tutorial.ipynb#technique-12a) |
| `implementations/08l_iam_scenario_databases.ipynb` | [Applied lesson](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb#model-notes-08l) | [Related explanation](notebooks/hsf/15a_copula_functions_and_diagrams.ipynb#technique-08k) |
| `implementations/05b_biodiversity_extinction_theory.ipynb` | [Applied lesson](notebooks/hsf/05b_biodiversity_extinction_theory.ipynb#model-notes) | [Related explanation](notebooks/hsf/00b_numerical_methods.ipynb#methods) |
| `implementations/04d_real_assets_impact.ipynb` | [Applied lesson](notebooks/hsf/04d_real_assets_impact.ipynb#model-notes) | [Related explanation](notebooks/hsf/04d_real_assets_impact.ipynb#model-check) |
| `implementations/08a_physics_energy_balance.ipynb` | [Applied lesson](notebooks/hsf/08ab_energy_balance_and_climate_sensitivity.ipynb#model-notes-08a) | [Related explanation](notebooks/hsf/08ab_energy_balance_and_climate_sensitivity.ipynb#model-check-08a) |
| `implementations/11hi_net_zero_optimization_and_results.ipynb` | [Applied lesson](notebooks/hsf/11fghil_net_zero_pathways_portfolios_and_risk.ipynb#model-notes-11hi) | [Related explanation](notebooks/hsf/11de_decarbonization_mechanisms_and_results.ipynb#model-check) |
| `implementations/10ab_project_appraisal_and_transition_investment.ipynb` | [Applied lesson](notebooks/hsf/10ab_project_appraisal_and_transition_investment.ipynb#model-notes) | [Related explanation](notebooks/hsf/10ab_project_appraisal_and_transition_investment.ipynb#model-check) |
| `implementations/08d_physics_bifurcations_chaos.ipynb` | [Applied lesson](notebooks/hsf/08cd_nonlinear_climate_dynamics.ipynb#model-notes-08d) | [Related explanation](notebooks/hsf/08cd_nonlinear_climate_dynamics.ipynb#model-check-08d) |
| `implementations/12ij_physical_hazards_and_damage_curves.ipynb` | [Applied lesson](notebooks/hsf/12ij_physical_hazards_and_damage_curves.ipynb#model-notes) | [Related explanation](notebooks/hsf/15a_copula_functions_and_diagrams.ipynb#technique-12ij) |
| `implementations/08j_dice_scenario_runs_and_scc.ipynb` | [Applied lesson](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb#model-notes-08j) | [Related explanation](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb#model-check-08j) |
| `implementations/11fg_net_zero_pathways_and_carbon_budgets.ipynb` | [Applied lesson](notebooks/hsf/11fghil_net_zero_pathways_portfolios_and_risk.ipynb#model-notes-11fg) | [Related explanation](notebooks/hsf/09fg_transition_pathways_and_commitment_tracking.ipynb#model-check) |
| `implementations/11abc_tracking_error_objectives_and_optimization.ipynb` | [Applied lesson](notebooks/hsf/11abc_tracking_error_objectives_and_optimization.ipynb#model-notes) | [Related explanation](notebooks/hsf/11abc_tracking_error_objectives_and_optimization.ipynb#model-notes) |
| `implementations/13gj_conditional_default_and_portfolio_distributions.ipynb` | [Applied lesson](notebooks/hsf/13gj_conditional_default_and_portfolio_distributions.ipynb#model-notes) | [Related explanation](notebooks/hsf/13gj_conditional_default_and_portfolio_distributions.ipynb#model-check) |
| `implementations/12ef_country_vulnerability_and_hazard_indicators.ipynb` | [Applied lesson](notebooks/hsf/12efgh_vulnerability_exposure_and_losses.ipynb#model-notes-12ef) | [Related explanation](notebooks/hsf/12efgh_vulnerability_exposure_and_losses.ipynb#model-check-12ef) |
| `implementations/12gh_physical_risk_losses_and_exposures.ipynb` | [Applied lesson](notebooks/hsf/12efgh_vulnerability_exposure_and_losses.ipynb#model-notes-12gh) | [Related explanation](notebooks/hsf/12efgh_vulnerability_exposure_and_losses.ipynb#model-check-12ef) |
| `implementations/09a_carbon_budget_accounting.ipynb` | [Applied lesson](notebooks/hsf/09ae_emissions_forecasts_and_carbon_budgets.ipynb#model-notes-09a) | [Related explanation](notebooks/hsf/09ae_emissions_forecasts_and_carbon_budgets.ipynb#model-check-09a) |
| `implementations/03a_esg_risk_and_factors.ipynb` | [Applied lesson](notebooks/hsf/03a_esg_risk_and_factors.ipynb#model-notes) | [Related explanation](notebooks/hsf/16b_chap3_esg_investing.ipynb#model-check) |
| `implementations/12b_geodesy_wind_and_map_projections.ipynb` | [Applied lesson](notebooks/hsf/12bcd_geography_and_climate_model_resolution.ipynb#model-notes-12b) | [Related explanation](notebooks/hsf/12bcd_geography_and_climate_model_resolution.ipynb#model-check-12cd) |
| `implementations/01_introduction.ipynb` | [Applied lesson](notebooks/hsf/01_introduction.ipynb#model-notes) | [Related explanation](notebooks/hsf/00_tutorial.ipynb#technique-01) |
| `implementations/06_engagement.ipynb` | [Applied lesson](notebooks/hsf/06_engagement.ipynb#model-notes) | [Related explanation](notebooks/hsf/00_tutorial.ipynb#technique-05d) |
| `implementations/05e_biodiversity_pollution.ipynb` | [Applied lesson](notebooks/hsf/05e_biodiversity_pollution.ipynb#model-notes) | [Related explanation](notebooks/hsf/00_tutorial.ipynb#technique-05e) |
| `implementations/13abc_structural_credit_and_climate_shocks.ipynb` | [Applied lesson](notebooks/hsf/13abcd_structural_and_jump_credit_risk.ipynb#model-notes-13abc) | [Related explanation](notebooks/hsf/13abcd_structural_and_jump_credit_risk.ipynb#model-check-13d) |
| `implementations/16c_chap5_biodiversity_dynamics.ipynb` | [Applied lesson](notebooks/hsf/16c_chap5_biodiversity_dynamics.ipynb#model-notes) | [Related explanation](notebooks/hsf/00b_numerical_methods.ipynb#methods) |
| `implementations/16e_chap10_transition_risk_welfare.ipynb` | [Applied lesson](notebooks/hsf/16e_chap10_transition_risk_welfare.ipynb#model-notes) | [Related explanation](notebooks/hsf/00b_numerical_methods.ipynb#methods) |
| `implementations/04ab_esg_markets_and_labelled_bonds.ipynb` | [Applied lesson](notebooks/hsf/04ab_esg_markets_and_labelled_bonds.ipynb#model-notes) | [Related explanation](notebooks/hsf/04d_real_assets_impact.ipynb#model-check) |
| `implementations/08st_eeio_carbon_tax_and_country_applications.ipynb` | [Applied lesson](notebooks/hsf/08st_eeio_carbon_tax_and_country_applications.ipynb#model-notes) | [Related explanation](notebooks/hsf/08pqru_input_output_carbon_accounting.ipynb#model-check) |
| `implementations/08pq_eeio_fundamentals_and_carbon_tiers.ipynb` | [Applied lesson](notebooks/hsf/08pqru_input_output_carbon_accounting.ipynb#part-08p) | [Related explanation](notebooks/hsf/08pqru_input_output_carbon_accounting.ipynb#model-check) |
| `implementations/08m_iam_ssp_pathways.ipynb` | [Applied lesson](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb#model-notes-08m) | [Related explanation](notebooks/hsf/15a_copula_functions_and_diagrams.ipynb#technique-08k) |
| `implementations/13hi_lgd_models_and_calibration.ipynb` | [Applied lesson](notebooks/hsf/13hi_lgd_models_and_calibration.ipynb#model-notes) | [Related explanation](notebooks/hsf/13gj_conditional_default_and_portfolio_distributions.ipynb#model-check) |
| `implementations/09e_emission_trend_forecasting.ipynb` | [Applied lesson](notebooks/hsf/09ae_emissions_forecasts_and_carbon_budgets.ipynb#model-notes-09e) | [Related explanation](notebooks/hsf/00_tutorial.ipynb#technique-09e) |
| `implementations/10g_stranded_fossil_assets.ipynb` | [Applied lesson](notebooks/hsf/10fg_carbon_pricing_and_stranded_assets.ipynb#part-10g) | [Related explanation](notebooks/hsf/10fg_carbon_pricing_and_stranded_assets.ipynb#part-10g) |
| `implementations/04c_the_greenium.ipynb` | [Applied lesson](notebooks/hsf/04c_the_greenium.ipynb#model-notes) | [Related explanation](notebooks/hsf/04c_the_greenium.ipynb#model-check) |

## Technical lesson destinations

| Former notebook | Current lesson section |
|---|---|
| `notebooks/hsf/15b_lasso_regularization_path.ipynb` | [Open lesson](notebooks/hsf/00a_linear_models.ipynb#regularization) |
| `notebooks/hsf/comparisons/10_root_finding.ipynb` | [Open lesson](notebooks/hsf/comparisons/numerical_methods.ipynb#root-finding) |
| `notebooks/hsf/comparisons/09_splines.ipynb` | [Open lesson](notebooks/hsf/comparisons/numerical_methods.ipynb#splines) |
| `notebooks/hsf/comparisons/11_numerical_differentiation.ipynb` | [Open lesson](notebooks/hsf/comparisons/numerical_methods.ipynb#numerical-differentiation) |
| `notebooks/hsf/comparisons/01_gaussian_mixtures.ipynb` | [Open lesson](notebooks/hsf/comparisons/probability_models.ipynb#gaussian-mixtures) |
| `notebooks/hsf/comparisons/02_robust_regression.ipynb` | [Open lesson](notebooks/hsf/comparisons/robust_quantile.ipynb#robust-regression) |
| `notebooks/hsf/comparisons/08_quantile.ipynb` | [Open lesson](notebooks/hsf/comparisons/robust_quantile.ipynb#quantile) |
| `notebooks/hsf/comparisons/03_kernel_methods.ipynb` | [Open lesson](notebooks/hsf/comparisons/kernel_methods.ipynb#kernel-methods) |
| `notebooks/hsf/comparisons/06_restricted_estimators.ipynb` | [Open lesson](notebooks/hsf/comparisons/restricted_estimators.ipynb#restricted-estimators) |
| `notebooks/hsf/comparisons/04_svm_regression.ipynb` | [Open lesson](notebooks/hsf/comparisons/svm_regression.ipynb#svm-regression) |
| `notebooks/hsf/comparisons/12_rolling_statistics.ipynb` | [Open lesson](notebooks/hsf/comparisons/rolling_statistics.ipynb#rolling-statistics) |
| `notebooks/hsf/comparisons/05_var.ipynb` | [Open lesson](notebooks/hsf/comparisons/time_series_models.ipynb#var) |
| `notebooks/hsf/comparisons/07_kalman.ipynb` | [Open lesson](notebooks/hsf/comparisons/time_series_models.ipynb#kalman) |
| `notebooks/hsf/comparisons/13_portfolio_interoperability.ipynb` | [Open lesson](notebooks/hsf/comparisons/portfolio_optimization.ipynb#portfolio-interoperability) |
| `notebooks/hsf/comparisons/14_solver_reuse.ipynb` | [Open lesson](notebooks/hsf/comparisons/portfolio_optimization.ipynb#solver-reuse) |
| Probability: copula families and NORTA | [Probability models](notebooks/hsf/comparisons/probability_models.ipynb#dependence) |
| Probability: Markov chains | [Time-series models](notebooks/hsf/comparisons/time_series_models.ipynb#markov-chains) |
