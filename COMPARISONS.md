# Optional technical lessons

The [reading table](PRECOURSE.md#reading-order) places main lessons beside their
optional extensions. Open a notebook for prerequisites, named sections and exercises.

Each optional lesson connects a basic implementation, a library comparison and
a practical conclusion. QuantToolBox is the course interface where its contract
fits the problem. No lesson needs an earlier notebook's execution state.

## Run the lessons

Use Python 3.12 and the shared [setup](README.md#setup). The same pinned package
revision supports the main course and these optional comparisons. Add the comparison
libraries in the notebook environment:

```bash
python -m pip install -r requirements-comparisons.txt
python -m pip install "quanttoolbox[sklearn] @ git+https://github.com/lcrmorin/QuantToolBox.git@0b44478ef71ec342f95918574c67659ce866fc9f"
python -m ipykernel install --sys-prefix --name hsf-notebooks
jupyter lab
```

For package development, use the [editable checkout](README.md#developing-the-package-and-notebooks-together).

The extra portfolio and differentiation libraries are needed only for these
comparisons. Library versions are recorded in the execution results. No lesson
downloads market data or depends on an earlier notebook's execution state.

[Main HSF course](INDEX.md#main-hsf-course)
