# Notebook catalogue

Choose a lesson below. The [pre-course guide](PRECOURSE.md) explains the technical
reading order, and the [reading guide](LESSONS.md) explains how to work through a lesson.

## Technical pre-course

| Order | Lesson | Topics |
|---|---|---|
| 1 | [Numerical foundations](notebooks/hsf/00_tutorial.ipynb) | Arrays, tables, plots, units and linear systems. |
| 2 | [Probability and simulation](notebooks/hsf/15a_copula_functions_and_diagrams.ipynb) | Distributions, dependence, simulation and an optional introduction to Markov chains. |
| 3 | [Linear models](notebooks/hsf/00a_linear_models.ipynb) | Least squares, precision weights, residuals and extrapolation. |
| 4 | [Constrained optimization: LP and QP](notebooks/hsf/15c_linear_programming_duality.ipynb) | Feasibility, LP duality, quadratic objectives and resource allocation. |
| 5 | [Ridge, Lasso and ElasticNet](notebooks/hsf/15b_lasso_regularization_path.ipynb) | Coefficient paths, L1/L2 penalties, algorithm convergence and model selection. |
| 6 | [Logistic regression and SVM](notebooks/hsf/15d_svm_margins_and_duality.ipynb) | Logistic probabilities, SVM margins, training splits and decision thresholds. |
| 7 | [Roots, interpolation, integration and ODEs](notebooks/hsf/00b_numerical_methods.ipynb) | Roots, interpolation, quadrature and differential equations. |

<a id="main-hsf-course"></a>

## Main HSF course

Read the chapters in order, or use the introductions below to choose a topic. Longer applied exercises are collected in [Chapter 16](#chapter-16) and linked from the chapters they support.

<a id="chapter-1"></a>

## Chapter 1. Introduction

Sustainable finance brings environmental and social considerations into investment decisions. Start by examining the growth of investment strategies, investor commitments and regulation, while distinguishing market participation from evidence of impact.

- [Introduction](notebooks/hsf/01_introduction.ipynb)
  Read trends in sustainable-investment strategies, PRI participation and ESG regulation.

<a id="chapter-2"></a>

## Chapter 2. ESG ratings and scores

ESG ratings compress several judgments into a score or category. Learn how aggregation, scaling and thresholds affect those judgments, then use transition matrices to describe how ratings change over time.

- [Ratings and rating transitions](notebooks/hsf/02a_ratings_and_transitions.ipynb)
  Construct rating scales and examine migration probabilities, long-run distributions and continuous-time transition rates.

- [Scoring methodology](notebooks/hsf/02b_scoring_methodology.ipynb)
  Compare score aggregation, rescaling, uncertainty and selection rules using worked examples and observed indicators.

**Applied practice:** [Exercise 2.1: ESG scoring and aggregation](notebooks/hsf/16a_chap2_esg_scoring.ipynb#exercise-2-1).

<a id="chapter-3"></a>

## Chapter 3. ESG investing

ESG considerations can enter expected returns, investor preferences and portfolio constraints. Compare these mechanisms before assessing performance: a higher ESG score, a different factor exposure and a higher realized return are separate findings.

- [ESG risk premia, factor models, and ESG-tilted minimum variance](notebooks/hsf/03a_esg_risk_and_factors.ipynb)
  Connect ESG exposures to covariance, expected returns and minimum-variance portfolio weights.

- [Pastor-Stambaugh, Pedersen-Fitzgibbons-Pomorski, and tracking error](notebooks/hsf/03b_pastor_pedersen_te.ipynb)
  Compare preference-based ESG models and their implications for efficient portfolios and tracking error.

- [ESG investing performance measurement](notebooks/hsf/03c_performance_measurement.ipynb)
  Interpret index performance, factor exposures and sorted-portfolio comparisons across markets and periods.

**Applied practice:** [Exercise 3.1: CAPM and ESG-constrained portfolios](notebooks/hsf/16b_chap3_esg_investing.ipynb#exercise-3-1).

<a id="chapter-4"></a>

## Chapter 4. Markets, bonds and real assets

Sustainability labels appear across funds, bonds and real assets. Explore how these markets are measured, then study the greenium and the role of matching comparable instruments when interpreting price differences.

- [ESG markets and labelled bonds](notebooks/hsf/04ab_esg_markets_and_labelled_bonds.ipynb)
  Compare fund classifications, labelled-bond issuance and market composition across regions and issuers.

  [ESG product market overview, labels & regulation](notebooks/hsf/04ab_esg_markets_and_labelled_bonds.ipynb#part-04a) · [The green, social & sustainability (GSS) bond market](notebooks/hsf/04ab_esg_markets_and_labelled_bonds.ipynb#part-04b)

- [The greenium](notebooks/hsf/04c_the_greenium.ipynb)
  Estimate green–conventional bond differences while accounting for duration and the choice of yield or spread measure.

- [Real assets and impact investing vehicles](notebooks/hsf/04d_real_assets_impact.ipynb)
  Examine real-asset allocations, impact-fund capital and the distinction between committed and deployed funds.

<a id="chapter-5"></a>

## Chapter 5. Biodiversity and natural capital

Biodiversity links ecological systems to production, health and investment. Begin with impact-finance instruments, then study species and ecosystems before considering land use, pollution, resource management and natural-capital valuation.

- [Impact investing market and instruments](notebooks/hsf/05a_impact_market_instruments.ipynb)
  Explore impact funds, blended-finance waterfalls, outcome comparisons and SDG-alignment measures.

- [Biodiversity as an asset class I: extinction and diversity theory](notebooks/hsf/05b_biodiversity_extinction_theory.ipynb)
  Relate habitat area, immigration and extinction to species richness and delayed ecological loss.

- [Biodiversity as an asset class II: species-abundance and community-ecology models](notebooks/hsf/05c_biodiversity_abundance_models.ipynb)
  Use abundance and sampling data to study diversity, rarefaction and species-richness estimation.

- [Biodiversity, land use and food systems](notebooks/hsf/05d_biodiversity_land_use_food_systems.ipynb)
  Connect yields, agricultural inputs, food availability and forest indicators to pressure on ecosystems.

- [Biodiversity, pollution and environmental health](notebooks/hsf/05e_biodiversity_pollution.ipynb)
  Compare dose-response mechanisms with observed pollution, health burdens and water-use indicators.

- [Biodiversity, bioeconomic models and natural capital valuation](notebooks/hsf/05f_biodiversity_bioeconomic_models.ipynb)
  Study harvesting and ecological dynamics, then examine how timing and uncertainty affect natural-capital value.

**Applied practice:** [Exercise 5.1: Species-richness dynamics](notebooks/hsf/16c_chap5_biodiversity_dynamics.ipynb#exercise-5-1) · [Exercise 5.2: Food security, aggregate risk and health valuation](notebooks/hsf/16d_chap5_risk_and_health_economics.ipynb#exercise-5-2).

<a id="chapter-6"></a>

## Chapter 6. Engagement

Investors can influence companies through ownership, voting and engagement as well as portfolio selection. Use divestment and proxy-voting data to distinguish stated commitments, voting behaviour and the weighting choices behind aggregate comparisons.

- [Engagement](notebooks/hsf/06_engagement.ipynb)
  Compare voting support by year, manager, region and topic, using both equal and asset-based weights.

<a id="chapter-7"></a>

## Chapter 7. Accounting

Environmental-economic accounts organize information about natural resources and their relationship with economic activity. Examine the UN SEEA implementation survey to understand what countries measure and why accounting coverage matters before comparing environmental outcomes.

- [Environmental-economic accounting](notebooks/hsf/07_accounting.ipynb)
  Read accounting implementation by account type and country without treating adoption as a performance score.

<a id="chapter-8"></a>

## Chapter 8. Climate science and economic models

Climate-related financial analysis needs a physical model, an emissions account and an economic scenario. Work from energy balance and observed records to DICE and scenario databases, then trace carbon and policy costs through production networks.

### Physical climate and observations

Begin with mechanisms, then compare the records that describe warming and emissions.

- [Energy balance and climate sensitivity](notebooks/hsf/08ab_energy_balance_and_climate_sensitivity.ipynb)
  Derive radiative equilibrium and explore how greenhouse layers and feedbacks affect warming and adjustment time.

  [Planetary energy balance](notebooks/hsf/08ab_energy_balance_and_climate_sensitivity.ipynb#part-08a) · [Feedbacks and climate sensitivity](notebooks/hsf/08ab_energy_balance_and_climate_sensitivity.ipynb#part-08b)

- [Nonlinear climate dynamics](notebooks/hsf/08cd_nonlinear_climate_dynamics.ipynb)
  Study multiple equilibria, tipping thresholds and chaotic dynamics through simple physical models.

  [Ice-albedo feedback](notebooks/hsf/08cd_nonlinear_climate_dynamics.ipynb#part-08c) · [Bifurcations and chaos](notebooks/hsf/08cd_nonlinear_climate_dynamics.ipynb#part-08d)

- [Observed warming, emissions and country comparisons](notebooks/hsf/08efo_observed_warming_emissions_and_tracking.ipynb)
  Compare temperature baselines, carbon flows, emissions responsibility and country-level intensity measures.

  [Temperature records and global carbon accounting](notebooks/hsf/08efo_observed_warming_emissions_and_tracking.ipynb#part-08e) · [Emission shares, intensity and multiple gases](notebooks/hsf/08efo_observed_warming_emissions_and_tracking.ipynb#part-08f) · [Country emissions and COP comparisons](notebooks/hsf/08efo_observed_warming_emissions_and_tracking.ipynb#part-08o)

- [Palaeoclimate Records and the Scientific Consensus](notebooks/hsf/08g_palaeoclimate_consensus.ipynb)
  Read climate evidence across geological and instrumental timescales, alongside surveys of the research community.

### Integrated assessment and scenarios

Connect climate dynamics to economic assumptions and conditional policy pathways.

- [DICE: calibration, dynamics and scenarios](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb)
  Build economic inputs and climate dynamics, then interpret supplied policy scenarios and the social cost of carbon.

  [Calibration building blocks](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb#part-08h) · [Carbon-cycle and climate dynamics](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb#part-08i) · [Scenarios and the social cost of carbon](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb#part-08j)

- [Climate scenarios and transition risk](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb)
  Distinguish concentration pathways, socioeconomic assumptions and macroeconomic transition scenarios.

  [RCP pathways](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb#part-08k) · [IAMC and AR6 scenario databases](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb#part-08l) · [SSP pathways](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb#part-08m) · [NGFS macroeconomic transition scenarios](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb#part-08n)

### Carbon through production networks

Follow emissions and policy costs through supply chains using input-output accounting.

- [Input-output fundamentals and carbon tiers](notebooks/hsf/08pq_eeio_fundamentals_and_carbon_tiers.ipynb)
  Use the Leontief system to separate direct emissions from successive upstream production requirements.

  [EEIO Input-Output Fundamentals](notebooks/hsf/08pq_eeio_fundamentals_and_carbon_tiers.ipynb#part-08p) · [EEIO Carbon-Intensity Tier Decomposition](notebooks/hsf/08pq_eeio_fundamentals_and_carbon_tiers.ipynb#part-08q)

- [Multi-region footprints and embodied-carbon trade](notebooks/hsf/08ru_eeio_multiregion_and_trade_carbon.ipynb)
  Allocate footprints across regions and compare production-based with consumption-based emissions.

  [Multi-region toy accounting](notebooks/hsf/08ru_eeio_multiregion_and_trade_carbon.ipynb#part-08r) · [OECD/non-OECD trade carbon balance](notebooks/hsf/08ru_eeio_multiregion_and_trade_carbon.ipynb#part-08u)

- [Carbon-tax pass-through: mechanisms and country applications](notebooks/hsf/08st_eeio_carbon_tax_and_country_applications.ipynb)
  Trace producer and consumer tax incidence in a small economy, then interpret supplied country-level results.

  [Carbon-tax pass-through in a four-sector economy](notebooks/hsf/08st_eeio_carbon_tax_and_country_applications.ipynb#part-08s) · [Imported country results from WIOD and EXIOBASE](notebooks/hsf/08st_eeio_carbon_tax_and_country_applications.ipynb#part-08t)

<a id="chapter-9"></a>

## Chapter 9. Carbon trajectories and budgets

An emissions target describes an endpoint; a carbon budget depends on the entire path. Connect forecasts, greenhouse-gas accounting and warming metrics to evaluate pathways and read corporate commitments with clear units and boundaries.

- [Emissions forecasts and carbon budgets](notebooks/hsf/09ae_emissions_forecasts_and_carbon_budgets.ipynb)
  Fit emissions trends and compare cumulative budgets under explicitly stated pathways.

  [Emissions trend forecasting](notebooks/hsf/09ae_emissions_forecasts_and_carbon_budgets.ipynb#part-09e) · [Cumulative carbon budgets](notebooks/hsf/09ae_emissions_forecasts_and_carbon_budgets.ipynb#part-09a)

- [GHG accounting and portfolio intensity](notebooks/hsf/09bc_ghg_accounting_and_portfolio_intensity.ipynb)
  Distinguish emissions scopes, financed emissions and weighted-average portfolio carbon intensity.

  [GHG Protocol worked examples](notebooks/hsf/09bc_ghg_accounting_and_portfolio_intensity.ipynb#part-09b) · [Sector and portfolio carbon intensity (data requirements)](notebooks/hsf/09bc_ghg_accounting_and_portfolio_intensity.ipynb#part-09c)

- [Global Warming Potential and radiative forcing](notebooks/hsf/09d_gwp_radiative_forcing.ipynb)
  Study atmospheric persistence and radiative effects to explain why warming equivalents depend on the time horizon.

- [Transition pathways and net-zero commitment tracking](notebooks/hsf/09fg_transition_pathways_and_commitment_tracking.ipynb)
  Compare historical trends, targets and scenario paths using illustrative issuer histories and accounting definitions.

  [Transition pathways, PAC/CAT-style scoring, and carbon-accounting addenda](notebooks/hsf/09fg_transition_pathways_and_commitment_tracking.ipynb#part-09f) · [CDP-style net-zero commitment tracking](notebooks/hsf/09fg_transition_pathways_and_commitment_tracking.ipynb#part-09g)

<a id="chapter-10"></a>

## Chapter 10. Carbon pricing

Carbon pricing changes incentives, project values and the distribution of costs. Start with cash flows and externalities, compare policy instruments under uncertainty, then examine observed pricing schemes and scenario-dependent stranded assets.

- [Project appraisal and transition investment](notebooks/hsf/10ab_project_appraisal_and_transition_investment.ipynb)
  Compare project cash flows and welfare effects before examining sector-level transition-investment needs.

  [Cost-benefit analysis](notebooks/hsf/10ab_project_appraisal_and_transition_investment.ipynb#part-10a) · [Decarbonization investment pathways](notebooks/hsf/10ab_project_appraisal_and_transition_investment.ipynb#part-10b)

- [Externalities and environmental policy](notebooks/hsf/10cde_externalities_and_environmental_policy.ipynb)
  Use external-cost diagrams and uncertain abatement costs to compare taxes, quantity limits and welfare losses.

  [Externalities and Pigouvian taxation](notebooks/hsf/10cde_externalities_and_environmental_policy.ipynb#part-10c) · [Externality comparative statics](notebooks/hsf/10cde_externalities_and_environmental_policy.ipynb#part-10d) · [Weitzman's "prices vs. quantities"](notebooks/hsf/10cde_externalities_and_environmental_policy.ipynb#part-10e)

- [The real-world carbon-pricing landscape](notebooks/hsf/10f_carbon_pricing_landscape.ipynb)
  Read carbon-price levels alongside emissions coverage, revenues and differences between market segments.

- [Stranded fossil-fuel assets](notebooks/hsf/10g_stranded_fossil_assets.ipynb)
  Translate scenario-dependent production shortfalls into discounted losses of producer value.

**Applied practice:** [Exercise 10.1: Consumer welfare after a price change](notebooks/hsf/16e_chap10_transition_risk_welfare.ipynb#exercise-10-1).

<a id="chapter-11"></a>

## Chapter 11. Portfolio construction and net zero

A portfolio climate objective must become explicit constraints on weights and exposures. Study the trade-off between carbon reduction and benchmark-relative risk, then extend the analysis to net-zero pathways and core-satellite allocations.

- [Tracking-error objectives and portfolio scenarios](notebooks/hsf/11abc_tracking_error_objectives_and_optimization.ipynb)
  Formulate benchmark-relative portfolios with carbon, sector and exposure constraints under different risk objectives.

  [Tracking-error optimization basics](notebooks/hsf/11abc_tracking_error_objectives_and_optimization.ipynb#part-11a) · [Objective construction](notebooks/hsf/11abc_tracking_error_objectives_and_optimization.ipynb#part-11c) · [Absolute-deviation portfolios](notebooks/hsf/11abc_tracking_error_objectives_and_optimization.ipynb#part-11b)

- [Decarbonization: portfolio mechanisms and frontier results](notebooks/hsf/11de_decarbonization_mechanisms_and_results.ipynb)
  Compare optimization, exclusions and simple reweighting, paying attention to feasibility and supplied frontier results.

  [Decarbonization toy examples](notebooks/hsf/11de_decarbonization_mechanisms_and_results.ipynb#part-11d) · [Decarbonization results: risk-vs-reduction frontiers](notebooks/hsf/11de_decarbonization_mechanisms_and_results.ipynb#part-11e)

- [Net-zero pathways, portfolios and risk](notebooks/hsf/11fghil_net_zero_pathways_portfolios_and_risk.ipynb)
  Turn reduction pathways into portfolio targets and interpret the resulting carbon budgets and risk exposures.

  [Pathways and cumulative budgets](notebooks/hsf/11fghil_net_zero_pathways_portfolios_and_risk.ipynb#part-11fg) · [Portfolio optimization and results](notebooks/hsf/11fghil_net_zero_pathways_portfolios_and_risk.ipynb#part-11hi) · [Tracking-error decomposition](notebooks/hsf/11fghil_net_zero_pathways_portfolios_and_risk.ipynb#part-11l)

- [Thematic instruments and core-satellite allocation](notebooks/hsf/11jk_thematic_instruments_and_core_satellite.ipynb)
  Examine thematic instruments, then study how sleeve weights and correlations affect a core-satellite portfolio.

  [Taxonomy and thematic instruments](notebooks/hsf/11jk_thematic_instruments_and_core_satellite.ipynb#part-11j) · [Net-zero core-satellite allocation](notebooks/hsf/11jk_thematic_instruments_and_core_satellite.ipynb#part-11k)

**Applied practice:** [Exercise 11.1: Carbon-constrained bond portfolios](notebooks/hsf/16f_chap11_carbon_portfolio_optimization.ipynb#exercise-11-1).

<a id="chapter-12"></a>

## Chapter 12. Physical climate risk

Physical climate losses depend on hazard, exposure and vulnerability. Learn the spatial and probability tools needed to connect climate indicators to damage, keeping model resolution, asset exposure and loss measures distinct.

- [Crop and Climate Indices](notebooks/hsf/12a_crop_climate_indices.ipynb)
  Calculate growing heat and read crop-water requirements and extreme-climate indicators.

- [Geography and climate-model resolution](notebooks/hsf/12bcd_geography_and_climate_model_resolution.ipynb)
  Translate coordinates and angular grids into physical distances and spatial resolution.

  [Coordinates, wind and map projections](notebooks/hsf/12bcd_geography_and_climate_model_resolution.ipynb#part-12b) · [Climate-model grids and resolution](notebooks/hsf/12bcd_geography_and_climate_model_resolution.ipynb#part-12cd)

- [Vulnerability, exposure and physical losses](notebooks/hsf/12efgh_vulnerability_exposure_and_losses.ipynb)
  Compare vulnerability and readiness indicators with exposed assets and financial-loss measures.

  [Country vulnerability and hazard indicators](notebooks/hsf/12efgh_vulnerability_exposure_and_losses.ipynb#part-12ef) · [Losses and exposed assets](notebooks/hsf/12efgh_vulnerability_exposure_and_losses.ipynb#part-12gh)

- [Physical-risk models: hazard intensity and damage](notebooks/hsf/12ij_physical_hazards_and_damage_curves.ipynb)
  Connect hazard distributions and return periods to intensity-dependent flood and wind damage.

  [Extreme-Value Distributions for Hazard Modeling](notebooks/hsf/12ij_physical_hazards_and_damage_curves.ipynb#part-12i) · [Physical Vulnerability (Damage) Curves](notebooks/hsf/12ij_physical_hazards_and_damage_curves.ipynb#part-12j)

<a id="chapter-13"></a>

## Chapter 13. Credit risk

Credit risk combines the chance of default, its timing and the loss if default occurs. Compare firm-value and rating-transition models, then introduce common-factor dependence and loss-severity calibration to interpret climate stress.

- [Structural and jump credit risk](notebooks/hsf/13abcd_structural_and_jump_credit_risk.ipynb)
  Study default through firm value, climate-related adjustments and sudden asset-value shocks.

  [Structural credit models and climate shocks](notebooks/hsf/13abcd_structural_and_jump_credit_risk.ipynb#part-13abc) · [Jump diffusion and hazard curves](notebooks/hsf/13abcd_structural_and_jump_credit_risk.ipynb#part-13d)

- [Rating transitions and climate stress](notebooks/hsf/13ef_rating_transitions_and_climate_stress.ipynb)
  Translate rating migrations into default timing and calibrate a stressed transition system.

  [Rating-Transition Markov Generator: Baseline Hazard Curves](notebooks/hsf/13ef_rating_transitions_and_climate_stress.ipynb#part-13e) · [Rating-Transition Markov Generator: Climate-Stressed Default-Rate Calibration](notebooks/hsf/13ef_rating_transitions_and_climate_stress.ipynb#part-13f)

- [Conditional default and portfolio default-rate distributions](notebooks/hsf/13gj_conditional_default_and_portfolio_distributions.ipynb)
  Connect conditional default probabilities to finite-portfolio simulations and the large-portfolio limit.

  [Single-obligor conditional default](notebooks/hsf/13gj_conditional_default_and_portfolio_distributions.ipynb#part-13g) · [Default-rate distributions](notebooks/hsf/13gj_conditional_default_and_portfolio_distributions.ipynb#part-13j)

- [LGD models and climate-correlation calibration](notebooks/hsf/13hi_lgd_models_and_calibration.ipynb)
  Separate default frequency from loss severity and inspect the residuals of stressed correlation calibrations.

  [Structural and assumed conditional LGD](notebooks/hsf/13hi_lgd_models_and_calibration.ipynb#part-13h) · [Implied LGD and climate-correlation calibration](notebooks/hsf/13hi_lgd_models_and_calibration.ipynb#part-13i)

<a id="chapter-16"></a>

## Chapter 16. Applied exercises

These longer exercises apply ideas from earlier chapters. The first number identifies the chapter being practised: Exercise 5.2 is the second applied exercise for Chapter 5. Start with the linked chapter, then work through the problem inputs, calculations and interpretation.

### Chapter 2: ESG ratings and scores

- [Exercise 2.1 — ESG scoring and aggregation](notebooks/hsf/16a_chap2_esg_scoring.ipynb#exercise-2-1)
  Combine weighted-score distributions, ESG tilts, diversification and rating-bucket turnover.

[Read Chapter 2](#chapter-2).

### Chapter 3: ESG investing

- [Exercise 3.1 — CAPM and ESG-constrained portfolios](notebooks/hsf/16b_chap3_esg_investing.ipynb#exercise-3-1)
  Build CAPM and ESG-constrained portfolios, then compare integration, selection and exclusion policies.

[Read Chapter 3](#chapter-3).

### Chapter 5: Biodiversity and natural capital

- [Exercise 5.1 — Species-richness dynamics](notebooks/hsf/16c_chap5_biodiversity_dynamics.ipynb#exercise-5-1)
  Find species-richness equilibria, study stability and fit competing species–area relationships.

- [Exercise 5.2 — Food security, aggregate risk and health valuation](notebooks/hsf/16d_chap5_risk_and_health_economics.ipynb#exercise-5-2)
  Calculate undernourishment probabilities, aggregate event risk and survival-based health values.

[Read Chapter 5](#chapter-5).

### Chapter 10: Carbon pricing

- [Exercise 10.1 — Consumer welfare after a price change](notebooks/hsf/16e_chap10_transition_risk_welfare.ipynb#exercise-10-1)
  Compare compensating and equivalent variation for a two-good consumer facing a price change.

[Read Chapter 10](#chapter-10).

### Chapter 11: Portfolio construction and net zero

- [Exercise 11.1 — Carbon-constrained bond portfolios](notebooks/hsf/16f_chap11_carbon_portfolio_optimization.ipynb#exercise-11-1)
  Measure benchmark emissions and optimize bond portfolios under carbon, duration and spread-risk constraints.

[Read Chapter 11](#chapter-11).
