# Technical pre-course

Start here to learn the methods used throughout the sustainable-finance course.
The six topics assume basic algebra and an ability to run a Jupyter notebook;
the first topic introduces Python arrays and plotting. Each topic has a separate
implementation notebook and use-case notebook. Both run independently from top
to bottom using the [shared setup](README.md#setup).

Read an implementation to understand the calculation and its numerical checks.
Read the paired use case to practice choosing inputs, calling a library and
interpreting results. Try each exercise before revealing or running its solution.
The [pairing guide](LESSONS.md) explains how shared teaching definitions work.

## Reading order

| Order | Topic | Implementation | Use case |
|---|---|---|---|
| 1 | Numerical foundations | [Methods and checks](notebooks/hsf/implementations/00_tutorial.ipynb) | [Examples and interpretation](notebooks/hsf/00_tutorial.ipynb) |
| 2 | Linear models | [Methods and checks](notebooks/hsf/implementations/00a_linear_models.ipynb) | [Examples and interpretation](notebooks/hsf/00a_linear_models.ipynb) |
| 3 | Ridge, Lasso and ElasticNet | [Methods and checks](notebooks/hsf/implementations/15b_lasso_regularization_path.ipynb) | [Examples and interpretation](notebooks/hsf/15b_lasso_regularization_path.ipynb) |
| 4 | Logistic regression and SVM | [Methods and checks](notebooks/hsf/implementations/15d_svm_margins_and_duality.ipynb) | [Examples and interpretation](notebooks/hsf/15d_svm_margins_and_duality.ipynb) |
| 5 | Constrained optimization: LP and QP | [Methods and checks](notebooks/hsf/implementations/15c_linear_programming_duality.ipynb) | [Examples and interpretation](notebooks/hsf/15c_linear_programming_duality.ipynb) |
| 6 | Roots, interpolation, integration and ODEs | [Methods and checks](notebooks/hsf/implementations/00b_numerical_methods.ipynb) | [Examples and interpretation](notebooks/hsf/00b_numerical_methods.ipynb) |

The sequence is a suggested route, not a requirement to run all earlier notebooks.
Linear models require the array foundations; regularization and classification
build on linear models. Optimization and numerical methods can be read after
foundations. If you already know a topic, use its checks and exercise to assess
whether you need the full lesson.

## What you will learn

### 1. Numerical foundations

Check units and array shapes, solve a linear system, then explain why a small residual can coexist with sensitivity to perturbed inputs. The use case compares emissions intensities and checks a unit conversion.

- Read array shapes and use matrix products.
- Solve a linear system and interpret conditioning.
- Build and check a small data-analysis workflow.

### 2. Linear models

Construct OLS and weighted least squares, compare NumPy with scikit-learn, and inspect residuals and rank. The population example is carried over from the original tutorial; its polynomial extrapolation is an illustration, not a population forecast. Synthetic measurement data isolates the role of inverse-variance weights.

- Build a design matrix with an explicit intercept.
- Interpret least-squares residuals and inverse-variance weights.
- Distinguish a fitted curve from reliable extrapolation.

### 3. Ridge, Lasso and ElasticNet

Compare Ridge, Lasso and ElasticNet with explicit penalty conventions. Retain the Lasso CCD and ADMM algorithms for teaching. Fit scaling and tune penalties within training folds, then interpret a separate test set. Synthetic data makes the intended correlation and noise known.

- Explain L1 and L2 penalties and their scaling.
- Read coefficient paths and algorithm convergence.
- Tune a pipeline using training-only preprocessing.

### 4. Logistic regression and SVM

Connect logistic loss and hinge loss to probabilities, scores and decisions. Retain primal and dual SVM calculations and margin plots. Compare library classifiers on a synthetic held-out sample, inspect confusion matrices, and change a decision threshold.

- Distinguish probabilities, scores and class decisions.
- Interpret log loss, hinge loss, margins and dual weights.
- Use a separate test split and explain threshold trade-offs.

### 5. Constrained optimization: LP and QP

Write LP and convex QP objectives and constraints, interpret duality, and check feasibility independently of solver status. Follow an allocation as a constraint tightens, reuse a QP, and diagnose an infeasible constraint before recovering with valid inputs.

- Write an objective, constraints and bounds.
- Check feasibility and distinguish it from optimality.
- Interpret LP duality and solve repeated convex QPs.

### 6. Roots, interpolation, integration and ODEs

Compare a teaching bisection and Euler method with library solvers, inspect interpolation choices and quadrature error, and check convergence against known answers. A synthetic cooling example connects interpolation, threshold crossing, accumulated exposure and ODE dynamics.

- Choose a bracket and check a root residual.
- Separate interpolation assumptions from integration accuracy.
- Check ODE solver status, convergence and physical bounds.

## Continue into the HSF course

The main course applies these methods to financial and environmental questions:

| Foundation | Continue with |
|---|---|
| Linear models and regularization | [ESG risk and factors](notebooks/hsf/03a_esg_risk_and_factors.ipynb), [performance measurement](notebooks/hsf/03c_performance_measurement.ipynb) and [emissions forecasting](notebooks/hsf/09e_emission_trend_forecasting.ipynb) |
| Classification | [Scoring methodology](notebooks/hsf/02b_scoring_methodology.ipynb); the pre-course classifier is a method exercise, not a validated ESG or insolvency model |
| Constrained optimization | [Tracking-error objectives](notebooks/hsf/11abc_tracking_error_objectives_and_optimization.ipynb) and [carbon portfolio optimization](notebooks/hsf/16f_chap11_carbon_portfolio_optimization.ipynb) |
| Numerical methods | [Bond greenium](notebooks/hsf/04c_the_greenium.ipynb), [carbon budgets](notebooks/hsf/09a_carbon_budget_accounting.ipynb) and [biodiversity dynamics](notebooks/hsf/16c_chap5_biodiversity_dynamics.ipynb) |

**DICE stays in Chapter 8 of the main course:**
[calibration building blocks](notebooks/hsf/08h_dice_calibration_building_blocks.ipynb),
[carbon and climate dynamics](notebooks/hsf/08i_dice_carbon_climate_module.ipynb),
and [scenarios and social cost of carbon](notebooks/hsf/08j_dice_scenario_runs_and_scc.ipynb).
The pre-course teaches the underlying numerical techniques; DICE supplies the
economic and climate interpretation. Carbon-budget integration likewise remains
an applied HSF lesson. Its implementation companion holds detailed method checks.

Continue with the [main HSF course](INDEX.md#main-hsf-course).

## Sources and maintenance

Four existing lesson pairs form the basis of this route: the tutorial, Lasso,
linear-programming and SVM lessons. Their canonical filenames are retained so
existing links still work. Two new pairs cover linear models and numerical methods.
The population regression example moved from the tutorial implementation into
the linear-model use case. Existing Chapter 15 references point to the same
pre-course lessons, not duplicate notebooks.

The full collection has **74 lesson pairs (148 notebooks)**: six pre-course topics
and 68 main-course topics. The machine-readable reading order and prerequisites
are in [courses/technical.json](courses/technical.json). All examples distinguish
synthetic teaching inputs, supplied historical series and imported results.
See the [execution audit](reports/technical-precourse-2026-12-21/summary.md) for
what was rerun and the exact package source used.
