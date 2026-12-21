# Implementation and use-case notebooks

Each of the 74 lessons has two notebooks, listed side by side in the
[catalogue](INDEX.md). The existing filenames remain the use cases, so links to
lessons and their original part anchors still work.

| Notebook | Question it answers | What belongs there |
|---|---|---|
| Implementation | How does the calculation work, and how can we check it? | Definitions, derivations, numerical conventions, independent algorithms and library comparisons. |
| Use case | What do these inputs and scenarios imply? | Data provenance, parameter choices, calculations, plots and interpretation. |

A comparison of scenarios or models can be central to a use case. Calculating
carbon budgets, comparing emissions pathways and interpreting cumulative-emissions
plots stay in the carbon-budget use case. Comparing quadrature with an analytical
integral belongs in its implementation companion. Portfolio feasibility checks,
accounting identities and probability bounds stay close to the applied result.

Begin with the six-topic [technical pre-course](PRECOURSE.md) when you need the
foundations. Each main-course pair links to relevant prerequisites. DICE stays
in Chapter 8; carbon-budget integration stays in Chapter 9.

## Reading a lesson

Open either notebook directly; neither requires a previous kernel session.
Implementation notebooks start with the method and its conventions. Short examples
check an isolated identity or convention; longer lessons retain the original
algorithm demonstrations. These checks do not replace the full applied runs or
establish empirical validity.

Use cases call the package or standard libraries for routine calculations. Where a
lesson needs its own helper, it loads the named definition from the implementation
notebook. The helper is defined at the same point in the execution sequence as
before. Its defaults capture the current inputs, and its body sees subsequent
scenario changes in that use-case kernel. The companion's demonstrations, plots
and data reads are not run implicitly.

This mechanism keeps one editable copy of each teaching helper. It is local to this
collection, not a QuantToolBox API or a general notebook importer. Some helpers
read scenario variables from the notebook namespace; their implementation notes
identify those dependencies. Their full input setup remains in the use case.

## Editing and running

Edit a helper's marked code cell in the implementation notebook, then rerun the
corresponding loading cell in the use case. Keep the definition-block identifier
in cell metadata; it is how the companion finds that definition. An unknown or
duplicate identifier raises an error. Restart and run all cells before saving a
final result. Keep the repository layout intact when downloading a notebook: a use
case may need its companion and `_lesson_support.py`, as well as `data/`.

From the repository root, using the environment described in the [README](README.md):

```bash
# Both notebooks for every lesson (148 notebooks).
python scripts/execute_notebooks.py --kernel hsf-notebooks

# Both notebooks for a single lesson.
python scripts/execute_notebooks.py --kernel hsf-notebooks --pattern '09a*'

# One side of the collection.
python scripts/execute_notebooks.py --kernel hsf-notebooks --kind implementation
python scripts/execute_notebooks.py --kernel hsf-notebooks --kind use-case
```

Each notebook runs in a fresh kernel. Reports distinguish
`09a_carbon_budget_accounting.ipynb` from
`implementations/09a_carbon_budget_accounting.ipynb`. Applied runs also record
source hashes for their companion and loader. A helper edit during execution
prevents saving that run as a successful output refresh.

## Boundaries

Explicit Lasso CCD/ADMM and SVM primal/dual algorithms remain in their implementation
lessons. Their use cases use the library-backed estimators. Domain-specific
conventions, such as DICE time steps, IRR root selection and benchmark-relative
portfolio objectives, stay explicit rather than being replaced by a superficially
similar library call.

Unavailable datasets, imported curves and model-provenance gaps remain disclosed
in the applied lessons. A successful numerical run does not resolve those gaps.
Research experiments and new empirical claims belong in their owning projects.
