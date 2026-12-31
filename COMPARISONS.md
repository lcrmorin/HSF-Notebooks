# Advanced technical lessons

Choose a question from the [reading table](PRECOURSE.md#reading-order). Each notebook starts with a small implementation, compares it with QuantToolBox and another library, and explains when the choice affects the result.

- **Can one observation change the fitted line?** Move a point in the [numerical example](https://lcrmorin.github.io/QuantToolBox/examples/robust_regression/), then use [robust and quantile regression](notebooks/hsf/comparisons/robust_quantile.ipynb) to see how the loss function changes the estimate.
- **Which prediction errors can we ignore?** Compare the [classification margin](https://lcrmorin.github.io/QuantToolBox/examples/svm/#classification) with the [regression tolerance](https://lcrmorin.github.io/QuantToolBox/examples/svm/#regression). In [support-vector regression](notebooks/hsf/comparisons/svm_regression.ipynb), identify which observations determine the fit.
- **What changes when the portfolio target moves?** In [portfolio optimization](notebooks/hsf/comparisons/portfolio_optimization.ipynb), trace the effect of constraints and see which calculations can be reused across solves.

## Run the lessons

Follow the [shared setup](README.md#setup) first. In that environment, install the comparison libraries and restart Jupyter.

```bash
python -m pip install -r requirements-comparisons.txt
jupyter lab
```

For package development, use the [editable checkout](README.md#developing-the-package-and-notebooks-together).

The comparison libraries include portfolio optimization and numerical differentiation tools. Each lesson runs independently with local inputs.

[HSF course](INDEX.md#main-hsf-course)
