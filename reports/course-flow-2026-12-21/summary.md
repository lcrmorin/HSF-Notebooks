# Course flow and notebook grouping

All **68 notebooks passed** in fresh kernels: **1125 code cells**, **456 PNG
figures**, no notebook errors or stderr outputs. All **21 runner, navigation and
structure tests passed**. The kernel verified the local package source for every
notebook. Package numerical source remains unchanged from `94424d5`. The code-cell count includes 23 small
part-boundary setup cells; the net increase from 1,104 to 1,125 is these 23 cells
minus the two repeated plot cells removed.

## Teaching sequence

The pre-course route is foundations, probability, linear models, constrained
optimization, regularization, classification and numerical methods. Readers of
physical models can go directly from foundations to numerical methods. Markov
chains and advanced array handling are labelled optional extensions.

CDFs and quantiles now precede dependence and simulation. Optimization precedes
Lasso and SVM; logistic loss precedes SVM primal/dual objectives. The regression
and classification use cases focus on training, tuning and held-out results,
without repeating coefficient-path or margin diagrams. Generic measurements and
resource allocation replace carbon examples in the pre-course. Carbon accounting,
portfolio interpretation and DICE remain in the main course.

The review also corrected the stale claim that the package lacks a Frank
level-curve helper, qualified Lasso active-set interpretation, and made the final
optimization exercise's inputs explicit after an initial ordering check exposed
a reused matrix. That initial failed run remains in local recovery evidence.

## Main-course groups

23 original notebooks now form ten notebooks with contents lists and named
Markdown parts:

| Group | Original topic codes |
|---|---|
| Energy balance and climate sensitivity | 08a, 08b |
| Nonlinear climate dynamics | 08c, 08d |
| Observed warming and emissions | 08e, 08f |
| DICE calibration, dynamics and scenarios | 08h, 08i, 08j |
| Climate scenario families and databases | 08k, 08l, 08m |
| Emissions forecasts and cumulative budgets | 09e, 09a |
| Net-zero pathways, portfolios and risk | 11fg, 11hi, 11l |
| Geography and climate-model resolution | 12b, 12cd |
| Vulnerability, exposure and losses | 12ef, 12gh |
| Structural and jump credit risk | 13abc, 13d |

Large, distinct ESG and biodiversity lessons remain separate. The main course has
54 notebooks, plus 14 notebooks for seven pre-course topics: **68 files instead of
81**. All 74 previous topic units remain represented, grouped into 61 reading units.

## Preservation and limitations

- All 254 code cells from the 23 merged notebooks remain verbatim. Their 254
  visible text/table outputs match the previous run after normalizing stream chunks.
- The other 722 main-course code cells remain unchanged. Two exact repeated
  credit-distribution plot cells were replaced with links to their first figures;
  the numerical comparisons and final Monte Carlo overlay remain.
- All 250 original main-course explicit anchors remain or have mapped destinations.
  The catalogue and migration guide link to current parts.
- All 166 data files are byte-for-byte unchanged. No research datasets were added.
- The 23 originals were moved to verified, collision-free recovery destinations
  within the HSF workspace. No recovery material was deleted. Exact paths, bytes
  and hashes are in the construction record.
- Merged parts reset the Python namespace before their own original setup. They
  retain distinct parameters and model conventions; grouping does not imply that
  one model's fitted values feed another model.
- Existing data omissions, imported curves and model-vintage caveats remain.
  Passing execution is not empirical validation of unavailable source data.

## Evidence

- [Full fresh-kernel run](all-notebooks.json)
- [Runner and course tests](notebook-tests.txt)
- [Construction, source-cell hashes and recovery moves](construction.json)
- [Source, anchor, data and link preservation](preservation.json)
- [Reading order](../../PRECOURSE.md), [main catalogue](../../INDEX.md),
  [old-to-new locations](../../COURSE_MIGRATION.md)

Package numerical source SHA-256:
`1ecc4ea43f3975ffaa5d6ec1e0727be0fabf11fc9e59e2eaad9d88e4521725ef`.
