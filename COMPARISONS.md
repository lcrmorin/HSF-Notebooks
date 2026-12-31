# Advanced technical lessons

The [reading table](PRECOURSE.md#reading-order) pairs each advanced lesson with the main technique it builds on. Open a notebook for prerequisites, named sections and exercises.

Each advanced lesson connects a basic implementation, a library comparison and
a practical conclusion. QuantToolBox is the course interface where its contract
fits the problem. No lesson needs an earlier notebook's execution state.

## Run the lessons

Follow the [shared setup](README.md#setup) first. In that environment, install the comparison libraries and restart Jupyter.

```bash
python -m pip install -r requirements-comparisons.txt
jupyter lab
```

For package development, use the [editable checkout](README.md#developing-the-package-and-notebooks-together).

The extra portfolio and differentiation libraries are needed only for these
comparisons. Library versions are recorded in the execution results. No lesson
downloads market data or depends on an earlier notebook's execution state.

[HSF course](INDEX.md#main-hsf-course)
