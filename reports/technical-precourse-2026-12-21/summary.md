# Technical pre-course validation — 2026-12-21

The [technical pre-course](../../PRECOURSE.md) contains six paired topics:
numerical foundations, linear models, regularization, classification, constrained
optimization and numerical methods. Four pairs extend existing lessons; two are
new. The collection now contains 74 pairs (148 notebooks), of which 68 pairs remain
in the main HSF course. DICE stays in Chapter 8 and carbon budgets in Chapter 9.

## Checks completed

- **148/148 notebooks passed** from fresh kernels: **1,427 code cells**,
  **459 saved PNG figures**, and **zero notebook stderr outputs**.
- **28 runner, helper and course-navigation tests passed**. They cover pair
  loading, failure recovery, concurrent edits, prerequisite order, local links
  and retained merged-part anchors.
- All notebook cell-source and companion hashes match the final saved files.
- All **166 data files** retain their original bytes; no data was added or removed.
- All original cell sources in **136 main-course notebooks** are preserved.
  Their only source change is prerequisite navigation, including in the six DICE
  implementation/use-case notebooks.
- All **54 existing code cells** in the four reused pre-course pairs are preserved.
  The population example moved from the tutorial to the linear-model use case.
- All **149 recovery files** match the pre-edit backup manifest.
- Representative new plots were visually inspected for labels and readability.

## Evidence and environment

- [Full execution report](all-notebooks.json): per-notebook outcomes, exact kernel
  dependencies, code-cell counts, figures, source hashes and companion hashes.
- [Validation totals](validation.json) and [preservation checks](preservation.json).
- [Notebook tests](notebook-tests.txt) and [construction record](construction.json).
- [Package checks](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/technical-precourse-2026-12-21/summary.md):
  1,427 tests on both current and minimum profiles, 96 examples, eight library
  interoperability blocks, strict documentation and installed-distribution checks.

Notebook kernels use the local QuantToolBox source, numerically unchanged from
[`94424d5`](https://github.com/lcrmorin/QuantToolBox/commit/94424d57101dec2f026e2b99b062d8e1cebb1206),
with source SHA-256 `1ecc4ea43f3975ffaa5d6ec1e0727be0fabf11fc9e59e2eaad9d88e4521725ef`.
The full notebook run uses the recorded current environment; the two dependency
profiles above refer to package tests, not two complete notebook runs.

The initial 12-notebook pre-course run passed. A first runner-test invocation
could not open local kernel connections in the restricted runtime (six tests
failed before lesson execution); the authorized rerun passed all 28. Those initial
local logs remain available and are not substitutes for the final evidence above.

Passing teaching examples checks numerical execution and stated identities. It
does not validate empirical claims, supplied data, imported scenario results or
DICE calibration against new observations. No research experiment or PyPI release
was performed.
