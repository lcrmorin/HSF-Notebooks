# Course consolidation validation — 2026-12-21

The collection now has **74 lessons in 81 notebooks**: seven pre-course topics
with separate implementation and use-case notebooks, and 67 main-course lessons
with one applied notebook each. The 67 redundant main-course companions are
preserved in recovery storage and in the preceding Git revision.

## What changed

- Shared data handling, numerical methods, quadratic identities, norm geometry,
  probability transforms, Markov-chain and event-count comparisons are grouped
  in the [pre-course](../../PRECOURSE.md).
- The existing copula pair becomes its seventh topic: probability and simulation.
  This reuses an existing lesson rather than adding another pair.
- DICE stays in Chapter 8. Its equations and time-step conventions sit alongside
  its scenarios. Carbon budgets and model-specific portfolio/credit checks stay
  with their applications.
- **262 definition blocks** returned to their original execution positions.
  No notebook executes another notebook's code. The loader and its specific tests
  were retired; runner failure handling and concurrent-edit checks remain.
- Common checks were consolidated. A status-only print and an unused `S_exp`
  wrapper were retired; the exponential-survival calculation is already covered
  by the numerical-method lesson. All other formerly marked definitions remain
  in active notebooks.

## Validation

- **81/81 notebooks passed**, with **1,104 executed code cells**,
  **460 saved PNG figures**, and **zero notebook stderr outputs**.
- **19 runner/navigation/structure tests passed**. They verify independent layouts,
  prerequisite order, relative links and explicit section anchors, as well as
  package provenance, atomic saves, failure preservation and edits during execution.
- All **905 original applied code cells** are preserved in order, apart from
  replacing loader calls with their exact definitions and removing the loader import.
  Every original explicit applied anchor is preserved (148 in total).
- All **166 data files** retain their original bytes; none were added or removed.
- Source hashes in the final report match every saved notebook.
- All **160 original recovery files** and all 69 retired notebook/loader/test files
  were checked against their saved hashes. Exact paths and bytes are in the
  construction record. Recovery copies remain protected.
- New probability and relocated optimization plots were visually inspected.

## Evidence

- [Full execution](all-notebooks.json), [validation totals](validation.json),
  [tests](notebook-tests-final.txt) and [construction/migration record](construction.json).
- [Readable migration catalogue](../../COURSE_MIGRATION.md).
- [Earlier full package validation](https://github.com/lcrmorin/QuantToolBox/blob/58f17469d8cedd9875b9423e3cf2e97f05abfeb2/reports/technical-precourse-2026-12-21/summary.md).
  Package code is unchanged in this consolidation. The changed documentation and
  its eight interoperability recipes were checked again.

Each kernel verified the package source, numerically unchanged from `94424d5`,
with SHA-256 `1ecc4ea43f3975ffaa5d6ec1e0727be0fabf11fc9e59e2eaad9d88e4521725ef`. Exact dependencies and source
hashes are recorded per notebook. Initial targeted runs found two missing imports
in moved pre-course examples; both were fixed before this full successful run.
Those exploratory reports and partial outputs remain local.

Successful execution does not validate empirical claims, unavailable inputs or
imported scenario results. No research experiment or PyPI release was performed.
