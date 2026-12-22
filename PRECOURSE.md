# Technical pre-course

Start with basic algebra and the [shared setup](README.md#setup). The core route
builds the methods used in the HSF course. Optional lessons deepen those methods
when a particular application needs them. Run each notebook from top to bottom;
named parts let you return to a technique without repeating the whole route.

Use NumPy, pandas and SciPy for the numerical foundations, and QuantToolBox for
its statistical and optimization methods. Comparisons explain the toolbox's
choices, benefits and limits.

## Reading order

Read the main column in order. The optional column gives related extensions;
prerequisites and section links are inside each notebook.

| Number | Main | Optional |
|---|---|---|
| 1 | [Numerical foundations](notebooks/hsf/00_tutorial.ipynb) | — |
| 2 | [Numerical methods](notebooks/hsf/00b_numerical_methods.ipynb) | [Roots, splines and derivatives](notebooks/hsf/comparisons/numerical_methods.ipynb) |
| 3 | [Probability and simulation](notebooks/hsf/15a_copula_functions_and_diagrams.ipynb) | [Mixtures and dependence](notebooks/hsf/comparisons/probability_models.ipynb) |
| 4 | [Constrained optimization](notebooks/hsf/15c_linear_programming_duality.ipynb) | [Portfolio objectives and repeated solves](notebooks/hsf/comparisons/portfolio_optimization.ipynb) |
| 5 | [Linear models and regularization](notebooks/hsf/00a_linear_models.ipynb) | [Robust and quantile regression](notebooks/hsf/comparisons/robust_quantile.ipynb); [kernel methods](notebooks/hsf/comparisons/kernel_methods.ipynb); [restricted estimation](notebooks/hsf/comparisons/restricted_estimators.ipynb) |
| 6 | [Logistic regression and SVM](notebooks/hsf/15d_svm_margins_and_duality.ipynb) | [Support-vector regression](notebooks/hsf/comparisons/svm_regression.ipynb) |
| 7 | — | [Rolling statistics](notebooks/hsf/comparisons/rolling_statistics.ipynb); [time-series models: Markov chains, VAR and Kalman filtering](notebooks/hsf/comparisons/time_series_models.ipynb) |

For physical modeling, foundations and numerical methods provide a short route.
For statistical modeling, you can defer numerical methods. Optimization precedes
linear models and regularization so that penalties and constraints are already
familiar when you study coefficient paths.

Probability models describe distributions and dependence. Time-series models add
temporal order, transitions and information available at each date. For the
rating-transition application, you can read the [Markov section](notebooks/hsf/comparisons/time_series_models.ipynb#markov-chains)
directly after probability; the later VAR and Kalman sections use linear models.

See the [optional lesson setup](COMPARISONS.md#run-the-lessons) for additional dependencies.
[Structured records and multidimensional arrays](docs/reference/00_tutorial.md)
remain a reference for foundations.

[Main HSF course](README.md#main-hsf-course)
