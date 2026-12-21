# Reading the course

The collection has **61 reading units in 68 notebooks**:

| Part | Lessons | Notebook files | How to read it |
|---|---:|---:|---|
| Technical pre-course | 7 | 14 | An implementation notebook teaches each technique; its use case shows a library-based workflow. |
| Main HSF course | 54 | 54 | Related topics share a notebook with Markdown part headings; equations, inputs, plots and interpretation stay together. |

Start with the [technical pre-course](PRECOURSE.md) or go directly to the
[main course](INDEX.md#main-hsf-course). Prerequisite links identify relevant
techniques. The pre-course is a reference you can revisit, not a requirement to
execute earlier notebooks before opening an application.

## What belongs where

Common methods are taught once: arrays and data handling, linear models,
regularization, classification, constrained optimization, numerical methods,
and probability and simulation. Explicit Lasso CCD/ADMM, SVM primal/dual,
Markov-chain and event-count algorithms remain available in the pre-course.
Routine application calculations use the package or established libraries.

Model-specific definitions stay beside the application. DICE retains its equations,
time steps and calibration notes in Chapter 8. Carbon-budget integration remains
in Chapter 9. Portfolio feasibility, accounting identities, probability bounds and
model-specific checks stay with the result they help interpret. Such checks do not
need a separate implementation notebook.

All 74 previous topic units remain represented, now organized into 61 reading units.

Each notebook runs from top to bottom in a fresh kernel. Grouped lessons reset the
Python namespace at part boundaries and repeat their own small setup, so unrelated
parameters cannot leak from one original topic into another. Run parts in order;
inputs and conventions are stated again when they differ. It contains its own
lesson-specific functions at the point where they are needed. No notebook imports
or executes another notebook's cells. This preserves the timing of defaults and
scenario variables while removing the companion loader.

## Running and editing

Use the [shared environment](README.md#setup) and retain the repository's data
layout. Edit a model-specific function in its applied notebook. Edit a reusable
technique demonstration in the pre-course; applications link to the explanation
but do not depend on executing it.

```bash
# All 68 notebooks, independently.
python scripts/execute_notebooks.py --kernel hsf-notebooks

# One main-course lesson.
python scripts/execute_notebooks.py --kernel hsf-notebooks --pattern '09ae*'

# The seven technical implementation notebooks.
python scripts/execute_notebooks.py --kernel hsf-notebooks --kind implementation

# All 61 applied notebooks, including the seven pre-course use cases.
python scripts/execute_notebooks.py --kernel hsf-notebooks --kind use-case
```

The runner verifies the package source in each kernel, records cell-source hashes,
and refuses to overwrite a notebook edited during execution. Failed partial runs
are saved separately. Earlier audit reports describe their historical layouts.
The [migration catalogue](COURSE_MIGRATION.md) maps retired companion paths to
their current lessons and shared techniques.

## Interpretation and data

Unavailable datasets, imported curves and model-provenance gaps remain disclosed.
Successful execution checks the calculations and assertions; it does not validate
empirical claims or reproduce unavailable inputs. Research experiments remain
separate from the course and package.
