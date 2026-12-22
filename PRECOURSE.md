# Technical pre-course

Learn the numerical and statistical methods used in the HSF course. Each lesson
combines the method, worked examples and exercises in one notebook. Start with
basic algebra and the [shared setup](README.md#setup).

## Reading order

| Order | Lesson | Topics |
|---|---|---|
| 1 | [Numerical foundations](notebooks/hsf/00_tutorial.ipynb) | Arrays, tables, plots, units and linear systems. |
| 2 | [Probability and simulation](notebooks/hsf/15a_copula_functions_and_diagrams.ipynb) | Distributions, dependence, simulation and an optional introduction to Markov chains. |
| 3 | [Linear models](notebooks/hsf/00a_linear_models.ipynb) | Least squares, precision weights, residuals and extrapolation. |
| 4 | [Constrained optimization: LP and QP](notebooks/hsf/15c_linear_programming_duality.ipynb) | Feasibility, LP duality, quadratic objectives and resource allocation. |
| 5 | [Ridge, Lasso and ElasticNet](notebooks/hsf/15b_lasso_regularization_path.ipynb) | Coefficient paths, L1/L2 penalties, algorithm convergence and model selection. |
| 6 | [Logistic regression and SVM](notebooks/hsf/15d_svm_margins_and_duality.ipynb) | Logistic probabilities, SVM margins, training splits and decision thresholds. |
| 7 | [Roots, interpolation, integration and ODEs](notebooks/hsf/00b_numerical_methods.ipynb) | Roots, interpolation, quadrature and differential equations. |

Probability provides the background for statistical fitting. Linear models and
constrained optimization introduce the objectives used by regularization and
classification.

For physical modeling, take the shorter route from numerical foundations directly
to numerical methods. The Markov-chain extension and [advanced-array reference](docs/reference/00_tutorial.md) are optional reading you can return to when needed.

Run each notebook from top to bottom. Use the plots to interpret the calculation,
and try the exercises before reading their worked solutions.

[Main HSF course](INDEX.md#main-hsf-course)
