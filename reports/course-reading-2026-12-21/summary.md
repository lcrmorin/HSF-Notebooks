# Course reading and minimal checks

The technical pre-course has seven notebooks, each combining methods, examples
and exercises. The main course has 54 notebooks. Every current notebook was
executed from top to bottom in a fresh kernel: **61 notebooks, 1027 executed
code cells, 455 PNG figures**, no errors or notebook stderr in the final
results. The runner verified the local package import in each kernel.

## Student-facing changes

- The pre-course guide contains its learning route, short reading guidance and one
  main-course link. The DICE placement note, cross-course application table,
  file-count/update history and source-audit material were removed from that page.
- The catalogue links to one combined notebook per technical topic.
- 67 generic model-check sections and 24 generic convention-check headings were
  removed. Small arithmetic demonstrations and duplicated solver examples were retired.
- 22 long result-check sections were reduced to relevant input, accounting,
  probability or feasibility checks. Pass/fail summary tables and counters were removed.
- DICE equations and its actual carbon-conservation/equilibrium check remain with
  the model. The finite-portfolio simulation and limiting-distribution discussion
  remains a substantive use case. General algorithm comparisons remain in the
  pre-course where they teach the method.
- Maintainer instructions and execution history are separate in `MAINTENANCE.md`.

## Execution and interpretation

The first full run exposed obsolete report counters in two input-output lessons
and a missing pandas import in the welfare results table. Those were corrected
and the affected notebooks rerun. The rounded regional accounting data retains
the original comparison tolerance (`rtol=1e-5`, `atol=1e-8`). A final editorial
correction to the structural-credit text was also rerun.

The [validated execution record](validated-notebooks.json) selects the latest
fresh-kernel result for every current notebook and verifies its cell-source hash.
It records the input run filenames and hashes; initial failures and partial runs
remain in local recovery evidence. These checks establish execution and the
specified numerical invariants, not teaching quality or empirical validity.

All 21 runner/navigation/structure tests passed. Existing package tests already
cover Bates distributions, structural-credit derivatives, quadratic risk forms
and solver failure handling; those checks were not duplicated into new course tests.

All 166 data files are unchanged. Seven retired implementation notebooks have
verified recovery copies; no archive or recovery material was deleted.
The [construction record](construction.json) and [verification record](verification.json)
record the changes and preservation checks. Package numerical source remains
unchanged from `94424d5`; no package API or PyPI release was changed.
