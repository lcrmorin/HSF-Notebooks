# Main-course editorial review

The collection has seven technical lessons and 52 main-course notebooks.
All **59 notebooks** executed from start to finish in fresh kernels: **1029 code cells and 455 PNG figures**, with no errors or notebook stderr.
The [execution record](validated-notebooks.json) verifies the imported package source and current notebook cell hashes.
The full run was followed by six targeted reruns after final prose cross-reference corrections; both source records are retained.
All 21 runner, navigation and grouping tests passed.

## Lesson changes

- Student-facing titles and catalogue links describe topics instead of source codes such as `11j` or `11k`. The catalogue no longer lists nested check anchors or “One focused application”.
- Update reports, old passing-check counts, implementation history and stale model-note references were removed from main-course prose. Data provenance and limitations remain beside the relevant examples.
- Worked-example headings describe their subject. Ordinary section numbering remains where the explanation refers to it.
- Each of the 46 subject lessons ends with a review question and a collapsible suggested answer. The six applied-exercise notebooks collect their worked problems after setup. Executable examples remain in dependency order.
- DICE's long pass/fail table and structural-credit diagnostic banners were replaced by short physical/accounting identities and interpretable values. Probability, feasibility and calibration-residual checks remain where useful.

## Chapter 8 grouping

- Observed warming and emissions now includes country emissions and COP comparisons.
- Climate scenario families now includes NGFS macroeconomic transition scenarios.
- DICE and the three input-output lessons remain distinct because they teach different models or stages. The main course falls from 54 to 52 notebooks.

## Preservation and scope

All 1027 previous executable cells are accounted for. Seven cells changed only to simplify diagnostics or their wording; the two new part boundaries reset the namespace before independent setup.
All 166 data files and 126 snapshot files match their recorded hashes.
Four superseded active files have verified recovery copies. No earlier reports, research files, data or recovery material were deleted.
Exact paths and hashes are in the [verification record](verification.json); grouping is in the [construction record](construction.json), and diagnostic edits in [code changes](code-changes.json).

Package numerical source remains unchanged from `94424d5`. Successful execution establishes runnable lessons and the stated numerical invariants, not independent validation of supplied empirical results. No PyPI release was made.
