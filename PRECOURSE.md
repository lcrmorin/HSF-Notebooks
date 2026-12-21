# Technical pre-course

Learn the techniques used throughout the HSF course. Each of the seven topics has
an implementation notebook for methods and checks, and a use-case notebook for a
library-based workflow. Both run independently using the [shared setup](README.md#setup).
Try the exercises before running their solutions.

## Reading order

| Order | Topic | Implementation | Use case |
|---|---|---|---|
| 1 | Numerical foundations | [Methods and checks](notebooks/hsf/implementations/00_tutorial.ipynb) | [Examples and interpretation](notebooks/hsf/00_tutorial.ipynb) |
| 2 | Probability and simulation | [Methods and checks](notebooks/hsf/implementations/15a_copula_functions_and_diagrams.ipynb) | [Examples and interpretation](notebooks/hsf/15a_copula_functions_and_diagrams.ipynb) |
| 3 | Linear models | [Methods and checks](notebooks/hsf/implementations/00a_linear_models.ipynb) | [Examples and interpretation](notebooks/hsf/00a_linear_models.ipynb) |
| 4 | Constrained optimization: LP and QP | [Methods and checks](notebooks/hsf/implementations/15c_linear_programming_duality.ipynb) | [Examples and interpretation](notebooks/hsf/15c_linear_programming_duality.ipynb) |
| 5 | Ridge, Lasso and ElasticNet | [Methods and checks](notebooks/hsf/implementations/15b_lasso_regularization_path.ipynb) | [Examples and interpretation](notebooks/hsf/15b_lasso_regularization_path.ipynb) |
| 6 | Logistic regression and SVM | [Methods and checks](notebooks/hsf/implementations/15d_svm_margins_and_duality.ipynb) | [Examples and interpretation](notebooks/hsf/15d_svm_margins_and_duality.ipynb) |
| 7 | Roots, interpolation, integration and ODEs | [Methods and checks](notebooks/hsf/implementations/00b_numerical_methods.ipynb) | [Examples and interpretation](notebooks/hsf/00b_numerical_methods.ipynb) |

Probability now precedes statistical fitting, and constrained optimization precedes
Lasso and SVM. The route builds concepts in that order; notebooks do not share
execution state. If you already know a method, use its checks and exercise to decide
whether to skip it.

**A shorter route for physical models:** foundations, then numerical methods.
Numerical methods needs only foundations and can be read before the statistical
sequence. The Markov-chain extension is useful for rating transitions, not a
prerequisite for every later topic.

## What you will learn

### 1. Numerical foundations

Start with arrays, functions and plots. Handle missing observations, groups, ratios and units before solving linear systems and inspecting conditioning. The use case compares invented journey measurements. Structured records and higher-dimensional arrays are an optional reference.

**Prerequisites:** Basic algebra and the ability to run a notebook.

### 2. Probability and simulation

Begin with CDFs, quantiles and marginal transforms. Separate marginal distributions from dependence, then compare independent event-count algorithms with simulation. The paired use case explores copula diagrams and transformed samples. Markov chains are an optional extension to read before Chapter 2 rating transitions.

**Prerequisites:** Numerical foundations.

### 3. Linear models

Build a design matrix, fit OLS and weighted least squares, then inspect residuals, rank and extrapolation. A historical population illustration and synthetic measurements keep the technique separate from the ESG factor applications.

**Prerequisites:** Numerical foundations, Probability and simulation.

### 4. Constrained optimization: LP and QP

Write constraints and bounds, check feasibility and interpret LP duality. Continue to quadratic objectives and penalty geometry before reading Lasso or SVM. The use case allocates generic activities under budget and resource limits; the main course supplies portfolio and carbon constraints.

**Prerequisites:** Numerical foundations, Linear models.

### 5. Ridge, Lasso and ElasticNet

Follow Ridge, Lasso and ElasticNet paths with explicit penalty conventions. Compare teaching CCD and ADMM algorithms with the standard-library fit. The use case focuses on training-only preprocessing, cross-validation and held-out errors, without repeating the coefficient-path lesson.

**Prerequisites:** Linear models, Constrained optimization: LP and QP.

### 6. Logistic regression and SVM

Start with probabilities, scores and decisions. Compare logistic and hinge loss, then inspect SVM margins and primal/dual agreement. The use case compares fitted classifiers on held-out synthetic observations and explores decision thresholds, without repeating the margin diagrams.

**Prerequisites:** Probability and simulation, Linear models, Constrained optimization: LP and QP.

### 7. Roots, interpolation, integration and ODEs

Bracket a root, compare interpolants, integrate a curve and solve an ODE. Check convergence against known answers. The synthetic cooling use case connects these steps; DICE and carbon budgets remain applications in the main course.

**Prerequisites:** Numerical foundations.

## Continue into the HSF course

| Technique | Main-course application |
|---|---|
| Probability and simulation | [Ratings and transitions](notebooks/hsf/02a_ratings_and_transitions.ipynb), [portfolio default distributions](notebooks/hsf/13gj_conditional_default_and_portfolio_distributions.ipynb) |
| Linear models and regularization | [ESG risk and factors](notebooks/hsf/03a_esg_risk_and_factors.ipynb), [performance measurement](notebooks/hsf/03c_performance_measurement.ipynb), [emissions forecasts and budgets](notebooks/hsf/09ae_emissions_forecasts_and_carbon_budgets.ipynb) |
| Classification | [Scoring methodology](notebooks/hsf/02b_scoring_methodology.ipynb); the synthetic classifier exercise is not a validated ESG or insolvency model |
| Constrained optimization | [Tracking-error objectives](notebooks/hsf/11abc_tracking_error_objectives_and_optimization.ipynb), [net-zero portfolios](notebooks/hsf/11fghil_net_zero_pathways_portfolios_and_risk.ipynb) |
| Numerical methods | [Bond greenium](notebooks/hsf/04c_the_greenium.ipynb), [carbon budgets](notebooks/hsf/09ae_emissions_forecasts_and_carbon_budgets.ipynb#part-09a), [biodiversity dynamics](notebooks/hsf/16c_chap5_biodiversity_dynamics.ipynb) |

**DICE stays in Chapter 8:** [calibration, dynamics and scenarios](notebooks/hsf/08hij_dice_calibration_dynamics_and_scenarios.ipynb)
now form three named parts of one notebook. The pre-course teaches numerical
methods; the main course explains their economic and climate interpretation.
Carbon-budget integration likewise remains an HSF use case.

## Course structure and maintenance

The collection has **68 notebook files**: 14 pre-course notebooks for seven topics,
and 54 main-course notebooks. Grouped main-course notebooks contain related topics
under Markdown part headings. All 74 previous topic units remain represented;
there are 61 reading units after grouping. There are no main-course implementation
companions or notebook code loaders.

See the [catalogue](INDEX.md), [reading guide](LESSONS.md) and
[migration catalogue](COURSE_MIGRATION.md). Machine-readable routes are in
[courses/technical.json](courses/technical.json) and [courses/main.json](courses/main.json).
The [course-flow audit](reports/course-flow-2026-12-21/summary.md) records execution,
source preservation, recovery copies and link checks. Earlier audits retain their
historical counts.
