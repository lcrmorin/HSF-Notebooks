# Sustainable finance course

Explore the concepts and quantitative models in Thierry Roncalli's *Handbook of Sustainable Finance* through Jupyter lessons, plots and worked examples. The course connects ESG measurement and investment decisions to biodiversity, climate economics and financial risk. Shared calculations use [QuantToolBox](https://github.com/lcrmorin/QuantToolBox).

Start with a question below or review the [technical pre-course](PRECOURSE.md). The **Main** lessons lead to a portfolio decision in Chapter 14. **Advanced** lessons explore specialist applications and longer problems.

[Course table](INDEX.md) · [Reading guide](LESSONS.md) · [Setup](#setup)

## Choose a starting question

- **Can two scores rank the same company differently?** Start with [measurement](#chapter-1), compare [scoring rules](#chapter-2) and try [Exercise 2.1](notebooks/hsf/16a_chap2_esg_scoring.ipynb).
- **How much can we cut portfolio emissions exposure?** Follow [factor risk](#chapter-3), [carbon accounting](#chapter-9) and [constrained portfolios](#chapter-11). Write an investment memo for the [capstone](#chapter-14).
- **How does a scenario become a loss?** Connect [climate dynamics](#chapter-8) to [physical damage](#chapter-12) and [credit stress](#chapter-13). At each step, identify the additional assumption that links the two models.

<a id="main-hsf-course"></a>

<a id="chapter-1"></a>

## 1. Introduction

What makes an investment sustainable, and how can we tell whether it has an impact? The [introductory lesson](notebooks/hsf/01_introduction.ipynb) explores investment strategies, investor commitments and regulation through observed market trends. It establishes a distinction used throughout the course: participation in a sustainable-finance initiative is different from evidence of environmental or social outcomes.

<a id="chapter-2"></a>

## 2. ESG ratings and scores

ESG ratings summarize several judgments in a score or category. Begin with [ratings and transitions](notebooks/hsf/02a_ratings_and_transitions.ipynb) to construct rating scales and describe how companies move between categories. Then study [scoring methodology](notebooks/hsf/02b_scoring_methodology.ipynb): aggregation, scaling and thresholds can change a ranking even when the underlying observations stay the same.

**Advanced** · For practice, [Exercise 2.1: ESG scoring](notebooks/hsf/16a_chap2_esg_scoring.ipynb) connects score distributions, diversification and rating turnover. Use it after the two lessons to examine how modeling choices affect the final assessment.

<a id="chapter-3"></a>

## 3. ESG investing

ESG considerations can enter expected returns, factor exposures and portfolio constraints. Start with [ESG risk and factor models](notebooks/hsf/03a_esg_risk_and_factors.ipynb), then turn to [performance measurement](notebooks/hsf/03c_performance_measurement.ipynb) to interpret index comparisons and portfolio results. Keep three questions separate: whether a portfolio has a higher ESG score, whether its risks differ, and whether it earns a higher return.

**Advanced** · The lesson on [investor preferences and ESG models](notebooks/hsf/03b_pastor_pedersen_te.ipynb) explains how tastes for sustainability can affect prices and efficient portfolios. [Exercise 3.1: ESG-constrained portfolios](notebooks/hsf/16b_chap3_esg_investing.ipynb) provides practice with integration, selection and exclusion policies.

<a id="chapter-4"></a>

## 4. Markets, bonds and real assets

Sustainability labels appear across funds, bonds and real assets. [ESG markets and labelled bonds](notebooks/hsf/04ab_esg_markets_and_labelled_bonds.ipynb) introduces market classifications, issuance and regional differences. Follow it with [the greenium](notebooks/hsf/04c_the_greenium.ipynb) to study green–conventional bond price differences and why matching comparable instruments matters.

**Advanced** · For a broader view of investment vehicles, the lesson on [real assets and impact funds](notebooks/hsf/04d_real_assets_impact.ipynb) examines allocations and the distinction between committed and deployed capital.

<a id="chapter-5"></a>

## 5. Biodiversity and natural capital

Biodiversity connects ecological systems to production, health and investment. Begin with [impact-finance instruments](notebooks/hsf/05a_impact_market_instruments.ipynb), then study [extinction and diversity](notebooks/hsf/05b_biodiversity_extinction_theory.ipynb) to understand species richness and habitat loss. [Bioeconomics and natural-capital valuation](notebooks/hsf/05f_biodiversity_bioeconomic_models.ipynb) brings ecological dynamics into resource-management decisions, including harvesting and the value of waiting.

**Advanced** · Explore how we measure [species abundance](notebooks/hsf/05c_biodiversity_abundance_models.ipynb), how [land use and food systems](notebooks/hsf/05d_biodiversity_land_use_food_systems.ipynb) place pressure on ecosystems, and how [pollution affects health](notebooks/hsf/05e_biodiversity_pollution.ipynb). Apply these ideas in [Exercise 5.1: Species-richness dynamics](notebooks/hsf/16c_chap5_biodiversity_dynamics.ipynb) and [Exercise 5.2: Food security and health valuation](notebooks/hsf/16d_chap5_risk_and_health_economics.ipynb).

<a id="chapter-6"></a>

## 6. Engagement

Investors influence companies through ownership, voting and engagement as well as portfolio selection. The lesson on [engagement and voting](notebooks/hsf/06_engagement.ipynb) uses divestment commitments and proxy-voting records to compare behavior across managers, regions and topics. Examine how asset-weighted and equally weighted summaries can tell different stories, and what voting records do and do not establish about outcomes.

<a id="chapter-7"></a>

## 7. Environmental-economic accounting

Environmental-economic accounts organize information about natural resources and their relationship with economic activity. In [environmental-economic accounting](notebooks/hsf/07_accounting.ipynb), use the UN SEEA implementation survey to compare what countries measure and how far their accounting systems have developed. The lesson prepares you to ask about coverage and comparability before interpreting differences in environmental indicators.

<a id="chapter-8"></a>

## 8. Climate science and economic models

Climate-related financial analysis brings together physical mechanisms, emissions accounts and economic scenarios. Start with [energy balance and climate sensitivity](notebooks/hsf/08ab_energy_balance_and_climate_sensitivity.ipynb), then compare the models with [observed warming and emissions](notebooks/hsf/08efo_observed_warming_emissions_and_tracking.ipynb). The [DICE lesson](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb) connects calibration, carbon-cycle dynamics and economic scenarios. Continue with [climate and transition scenarios](notebooks/hsf/08klmn_climate_scenarios_and_transition_risk.ipynb), then use [input-output carbon accounting](notebooks/hsf/08pqru_input_output_carbon_accounting.ipynb) to trace direct and indirect emissions through production networks.

**Advanced** · For physical-science extensions, explore [nonlinear climate dynamics](notebooks/hsf/08cd_nonlinear_climate_dynamics.ipynb) and [palaeoclimate evidence](notebooks/hsf/08g_palaeoclimate_consensus.ipynb). For economic applications, continue into the input-output lesson's [multi-region footprints](notebooks/hsf/08pqru_input_output_carbon_accounting.ipynb#part-08r) and [embodied-carbon trade](notebooks/hsf/08pqru_input_output_carbon_accounting.ipynb#part-08u), then study [carbon-tax pass-through](notebooks/hsf/08st_eeio_carbon_tax_and_country_applications.ipynb). Each model's assumptions and data coverage determine which comparisons it can support.

<a id="chapter-9"></a>

## 9. Carbon trajectories and budgets

An emissions target describes an endpoint; a carbon budget depends on the entire path. Begin with [GHG accounting and portfolio intensity](notebooks/hsf/09bc_ghg_accounting_and_portfolio_intensity.ipynb) to establish units and reporting boundaries. Then connect [emissions forecasts and carbon budgets](notebooks/hsf/09ae_emissions_forecasts_and_carbon_budgets.ipynb) before evaluating [transition pathways and commitments](notebooks/hsf/09fg_transition_pathways_and_commitment_tracking.ipynb).

**Advanced** · The lesson on [warming potentials and radiative forcing](notebooks/hsf/09d_gwp_radiative_forcing.ipynb) explains how different gases are compared, and why the chosen time horizon affects that comparison.

<a id="chapter-10"></a>

## 10. Carbon pricing and transition investment

Carbon pricing changes incentives, project values and the distribution of costs. Start with [project appraisal and transition investment](notebooks/hsf/10ab_project_appraisal_and_transition_investment.ipynb) to connect cash flows, discounting and investment decisions. Then use [externalities and environmental policy](notebooks/hsf/10cde_externalities_and_environmental_policy.ipynb) to compare taxes, quantity controls and policy choice under uncertainty.

**Advanced** · The lesson on [carbon pricing and stranded assets](notebooks/hsf/10fg_carbon_pricing_and_stranded_assets.ipynb) connects pricing schemes to scenario-dependent asset values. [Exercise 10.1: Consumer welfare](notebooks/hsf/16e_chap10_transition_risk_welfare.ipynb) examines who bears the cost of a price change and how that cost is measured.

<a id="chapter-11"></a>

## 11. Portfolio construction and net zero

A portfolio climate objective must become explicit constraints on weights and exposures. Begin with [tracking-error portfolio construction](notebooks/hsf/11abc_tracking_error_objectives_and_optimization.ipynb), then examine [portfolio decarbonization](notebooks/hsf/11de_decarbonization_mechanisms_and_results.ipynb) to understand the trade-off between emissions reduction and benchmark-relative risk. Extend the analysis to [net-zero pathways, portfolios and risk](notebooks/hsf/11fghil_net_zero_pathways_portfolios_and_risk.ipynb), where the emissions path and cumulative budget matter alongside today's holdings.

**Advanced** · The lesson on [thematic and core-satellite portfolios](notebooks/hsf/11jk_thematic_instruments_and_core_satellite.ipynb) studies how climate allocations fit into a broader portfolio. In [Exercise 11.1: Carbon-constrained bond portfolios](notebooks/hsf/16f_chap11_carbon_portfolio_optimization.ipynb), combine carbon objectives with duration and spread-risk constraints.

<a id="chapter-12"></a>

## 12. Physical climate risk

Physical climate losses depend on hazard, exposure and vulnerability. Study [vulnerability, exposure and losses](notebooks/hsf/12efgh_vulnerability_exposure_and_losses.ipynb) to distinguish country indicators, exposed assets and financial-loss measures. Then use [hazards and damage curves](notebooks/hsf/12ij_physical_hazards_and_damage_curves.ipynb) to connect event probabilities and intensities to damage.

**Advanced** · The lessons on [geography and model resolution](notebooks/hsf/12bcd_geography_and_climate_model_resolution.ipynb) and [crop and climate indices](notebooks/hsf/12a_crop_climate_indices.ipynb) explain the spatial and sector-specific inputs behind those calculations. Read them when an application requires more detail about location, grid size or agricultural conditions.

<a id="chapter-13"></a>

## 13. Credit risk and climate stress

Credit risk combines the chance of default, its timing and the loss if default occurs. Start with [structural and jump credit risk](notebooks/hsf/13abcd_structural_and_jump_credit_risk.ipynb) to model default through firm value and shocks. Then study [rating transitions and climate stress](notebooks/hsf/13ef_rating_transitions_and_climate_stress.ipynb) to translate rating migrations into default probabilities under alternative scenarios.

**Advanced** · The lessons on [portfolio default distributions](notebooks/hsf/13gj_conditional_default_and_portfolio_distributions.ipynb) and [loss given default and calibration](notebooks/hsf/13hi_lgd_models_and_calibration.ipynb) add dependence and loss severity. These extensions help explain why a portfolio's loss distribution cannot be described by a single average default probability.

<a id="chapter-14"></a>

## 14. Sustainable portfolio capstone

A client wants a 25% reduction in carbon intensity. In [Did our portfolio decarbonize?](notebooks/hsf/14_sustainable_portfolio_capstone.ipynb), manage six fictional companies using only information available at each month-end. A late disclosure changes the choices. Compare exclusion with a minimum-tracking-error tilt and account for the trades, fees and risk.

Write a short investment memo explaining how much of the change came from your holdings and how much came from the companies. Then test a carbon charge and explain what you would need to know before claiming an environmental improvement.

<a id="chapter-15"></a>

## 15. Technical methods

The book's technical appendix is covered by the [technical pre-course](PRECOURSE.md): numerical foundations, probability, optimization, linear models and classification. Its advanced lessons extend these methods to dependence, time series and specialized estimation. Read the Main sequence before the course, or return to an individual method through the prerequisite links in each application.

<a id="chapter-16"></a>

## 16. Applied exercises

Choose an **Advanced** exercise after its corresponding chapter. The first number identifies that chapter. For example, **5.2** is the second exercise for Chapter 5. Each notebook opens with the full problem and follows it with numbered solutions.

- **Scores and portfolios.** Compare [ESG scoring rules (2.1)](notebooks/hsf/16a_chap2_esg_scoring.ipynb), then examine how [ESG constraints change holdings (3.1)](notebooks/hsf/16b_chap3_esg_investing.ipynb).
- **Biodiversity and health.** Explore [species-richness dynamics (5.1)](notebooks/hsf/16c_chap5_biodiversity_dynamics.ipynb) or compare [food security and health valuation measures (5.2)](notebooks/hsf/16d_chap5_risk_and_health_economics.ipynb).
- **Transition costs.** Study [consumer welfare (10.1)](notebooks/hsf/16e_chap10_transition_risk_welfare.ipynb) or measure the active risk of [carbon-constrained bond portfolios (11.1)](notebooks/hsf/16f_chap11_carbon_portfolio_optimization.ipynb).

## Numerical examples

Use the [QuantToolBox examples](https://lcrmorin.github.io/QuantToolBox/examples/) to isolate a calculation before applying it. Price [one bond](https://lcrmorin.github.io/QuantToolBox/examples/bond/) and measure the error in a duration approximation. Then ask in [Chapter 4](#chapter-4) whether a difference in yields can be attributed to a green label. For portfolios, compare [four assets with and without short sales](https://lcrmorin.github.io/QuantToolBox/examples/mean_variance/) before studying the effect of ESG constraints in [Chapter 3](#chapter-3).

The same six fictional companies appear in [numerical foundations](notebooks/hsf/00_tutorial.ipynb#decision-dates), [carbon accounting](notebooks/hsf/09bc_ghg_accounting_and_portfolio_intensity.ipynb#part-09c) and the [capstone](#chapter-14). Start with a late filing, choose a way to aggregate the observations and then decide which trades the client can make. Each lesson loads its own inputs.

## Setup

Use Python 3.12 and keep the [QuantToolBox checkout](https://github.com/lcrmorin/QuantToolBox)
beside `hsf-notebooks`. The advanced lessons use the corrected spline integrals,
mixture probabilities, copula boundaries and active-share solver from the
companion source. The published 0.4.0 package predates those changes.
Run these commands from `hsf-notebooks`.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt "../QuantToolBox[sklearn]"
python -m pip check
python -m ipykernel install --sys-prefix --name hsf-notebooks
jupyter lab
```

For the [geography lesson](notebooks/hsf/12bcd_geography_and_climate_model_resolution.ipynb), add `python -m pip install -r requirements-maps.txt`. For [advanced technical lessons](COMPARISONS.md), add `python -m pip install -r requirements-comparisons.txt`. The two sets of extras can be installed together.

### Developing the package and notebooks together

Use `python -m pip install -e "../QuantToolBox[sklearn]"` in the same environment to pick up source edits. Restart the kernel after changing package code. Keep the course and package revisions together when sharing a working environment.

[Repository maintenance and execution records](MAINTENANCE.md)
