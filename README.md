# hsf-notebooks

Jupyter lessons for Thierry Roncalli's *Handbook of Sustainable Finance*.
The notebooks cover sustainable-finance concepts, data analysis and quantitative
models, with plots and worked exercises. They use
[`quanttoolbox`](https://github.com/lcrmorin/QuantToolBox) for portfolio optimization,
credit risk, copulas and other shared calculations.

The lessons follow the book's chapters. Small sample datasets are included where
redistribution is permitted; each lesson identifies its data sources and omissions.

## Navigation

Start with the [technical pre-course](PRECOURSE.md), or browse the
[main-course catalogue](INDEX.md#main-hsf-course). The [reading guide](LESSONS.md)
explains how to work through a lesson.

## Structure

```
notebooks/
  hsf/          use cases grouped by HSF chapter; see PRECOURSE.md for the technical route.
                Letters identify topics; combined letters identify merged
                lessons (for example, 13ef combines baseline and stressed transitions).
data/           small sample datasets a notebook reads directly (xlsx/csv);
                large or licensed source data stays out of git — see each
                chapter notebook's own data-provenance note
```

`quanttoolbox`'s own worked examples (bond pricing, portfolio construction,
risk budgeting, ...) live in `QuantToolBox`'s own `docs/examples/` and
aren't duplicated here.

The notebooks use the toolbox and standard libraries for routine calculations.
Model-specific equations and interpretation stay with their applications.

## Setup

Keep the `notebooks/hsf/course_support` folder alongside the notebooks. It contains the plotting helpers and longer input tables linked from the lessons.


Use QuantToolBox
[`115a341`](https://github.com/lcrmorin/QuantToolBox/commit/115a341c6314172ad1a91d8ef046df25e47816bc),
including additions not yet available in the published PyPI release. Install this version to run the lessons:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install "quanttoolbox[sklearn] @ git+https://github.com/lcrmorin/QuantToolBox.git@115a341c6314172ad1a91d8ef046df25e47816bc"
python -m ipykernel install --sys-prefix --name hsf-notebooks
jupyter lab
```

### Developing the package and notebooks together

Keep this repository and the `QuantToolBox` checkout in the same parent
folder. Install that checkout into the notebook environment so interactive
sessions use the same package checkout as the execution audit:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install -e "../QuantToolBox[sklearn]"
python -m ipykernel install --sys-prefix --name hsf-notebooks
jupyter lab
```

[Repository maintenance and execution records](MAINTENANCE.md)
