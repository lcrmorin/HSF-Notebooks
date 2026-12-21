# hsf-notebooks

Jupyter lessons for Thierry Roncalli's *Handbook of Sustainable Finance*.
The notebooks cover sustainable-finance concepts, data analysis and quantitative
models, with plots and worked exercises. They use
[`quanttoolbox`](https://github.com/lcrmorin/QuantToolBox) for portfolio optimization,
credit risk, copulas and other shared calculations.

The lessons follow the book's chapters. Small sample datasets are included where
redistribution is permitted; each lesson identifies its data sources and omissions.

## Navigation

The collection contains **68 notebook files**: seven technical pre-course topics
have 14 implementation and use-case notebooks; the main course has 54 notebooks.
Related HSF topics share a notebook with Markdown part titles and a contents list.
All 74 previous topic units remain represented, grouped into 61 reading units.
Start with the [pre-course](PRECOURSE.md) or [main-course catalogue](INDEX.md#main-hsf-course).
The [reading guide](LESSONS.md) explains the structure; the
[migration catalogue](COURSE_MIGRATION.md) maps original files to current parts.

## Structure

```
notebooks/
  hsf/          use cases grouped by HSF chapter; see PRECOURSE.md for the technical route.
    implementations/  seven shared technical lessons; no main-course companions.
                Letters identify topics; combined letters identify merged
                lessons (for example, 13ef combines baseline and stressed transitions).
data/           small sample datasets a notebook reads directly (xlsx/csv);
                large or licensed source data stays out of git — see each
                chapter notebook's own data-provenance note
```

`quanttoolbox`'s own worked examples (bond pricing, portfolio construction,
risk budgeting, ...) live in `QuantToolBox`'s own `docs/examples/` and
aren't duplicated here.

## Status

Teaching coverage for all 16 chapters is implemented, subject to the explicitly
documented data omissions and imported results. This does not mean every empirical
result has been independently reproduced. See [`CHAPTERS.md`](CHAPTERS.md) for the
chapter tracker and [current follow-up plan](CHAPTERS.md#follow-up-plan-2026-12-20).

Shared calculations use `quanttoolbox` and standard libraries. Model-specific
functions and checks stay in their applied lesson. Common teaching algorithms
live in the pre-course. No notebook executes another notebook's code.

## Setup

The latest audit used QuantToolBox
[`94424d5`](https://github.com/lcrmorin/QuantToolBox/commit/94424d57101dec2f026e2b99b062d8e1cebb1206),
including additions not yet available in the published PyPI release. The saved
audit records the exact package source hash and notebook cell sources. Use this
pinned package for the saved lessons:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install "quanttoolbox[sklearn] @ git+https://github.com/lcrmorin/QuantToolBox.git@94424d57101dec2f026e2b99b062d8e1cebb1206"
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

## Execution audit

The [course-flow audit](reports/course-flow-2026-12-21/summary.md) passes **68/68
notebooks**, with **1125 executed code cells and 456 PNG figures**. All
**21 runner/navigation/structure tests** pass, with no notebook errors or stderr.
The audit verifies preserved main-course calculations, mapped anchors and all
166 unchanged data files.

### Previous consolidation audit: 81 notebooks

The [consolidation audit](reports/course-consolidation-2026-12-21/summary.md) passed
81 notebooks, 1,104 code cells, 460 figures and 19 runner/navigation/structure tests.
Earlier reports retain their original counts and tested source versions.

### Previous technical pre-course audit: 148 notebooks

The [technical pre-course audit](reports/technical-precourse-2026-12-21/summary.md)
passes **148/148 notebooks: 74 implementation companions and 74 use cases**,
with **1,427 executed code cells and 459 PNG figures**.
All **28 runner/helper/navigation tests** pass. There are no notebook errors or
stderr outputs. All 166 data files and original main-course cell sources remain
unchanged; prerequisite navigation connects the main course to the six-topic
pre-course. DICE remains in Chapter 8. The report records exact source and kernel
versions and links the package's current/minimum test and example checks.

### Previous lesson-pair audit: 144 notebooks

The [lesson-pair audit](reports/lesson-pairs-2026-12-21/summary.md) passes
**144/144 notebooks: 72 implementation companions and 72 use cases**, with
**1,399 executed code cells and 443 PNG figures**. The runner/helper suite passes
**25 tests**. All 166 data files, original applied filenames and explicit part
anchors are preserved. No error outputs or notebook stderr were captured.

Each kernel verified the pinned package source. The final validation records both
the notebook source and any shared definitions it loads. Earlier audit snapshots
below remain records of their own source versions.

### Previous standard-statistics audit: 72 notebooks

The [standard-statistics audit](reports/standard-statistics-2026-12-21/summary.md)
passes **72/72 notebooks, 949 code cells and 435 PNG figures** against the new
library adapters. Every kernel verified the same tested package source. No errors
or notebook stderr were captured; cell sources and all 166 data files are unchanged.
Dedicated teaching algorithms remain intact. The package passes 1,427 tests on both
current and minimum supported dependencies.

### Previous integration audit: 72 notebooks

The previous [integration audit](reports/integration-2026-12-21/summary.md) passes
**72/72 notebooks, 949 code cells and 435 PNG figures** against the updated package.
Every kernel verified the same tested package source. No errors or notebook stderr
were captured; notebook cell sources and all 166 data files were preserved.
The notebook runner's 13 tests also pass. Dedicated teaching lessons remain below.

Existing warning filters remain; zero captured stderr does not establish that no
warning was suppressed. Execution does not establish full empirical reproduction
where source data or imported-result provenance is unavailable.

### Previous replacement audit: 72 notebooks

The [wording review](reports/language-cleanup-2026-12-21.md) changed explanations
and a table label. The later integration run above includes those changes. The
execution reports below remain records of their original source versions.

The previous [full replacement audit](reports/replacements-2026-12-20/all-notebooks.json)
passes **72/72 notebooks, 949 code cells and 435 PNG figures**, with no error
outputs or captured notebook stderr. Every kernel verified the local package,
and the report records the notebook cell sources used for that run. Existing warning filters remain;
zero captured stderr does not establish that no warning was suppressed.

At that audit, the collection had **72 notebooks**. Dedicated algorithm lessons remain
separate from general-use estimators: [15b](notebooks/hsf/15b_lasso_regularization_path.ipynb)
shows CCD/ADMM convergence and checks against the library Lasso adapter;
[15d](notebooks/hsf/15d_svm_margins_and_duality.ipynb) compares explicit SVM primal/dual
formulations with the library classifier, using margin, slack and dual-weight plots.

The [replacement follow-up](reports/replacements-2026-12-20/notebook-changes.md)
records the small helper delegations, corrected spline convention and targeted
execution of all eight changed/new lessons, followed by the full 72-notebook run. The earlier full-collection audits
below remain separate source snapshots. The local package and its `sklearn`
extra are required for these new comparisons; a published package release is
not assumed to include the new APIs.

### Previous follow-up audit: 71 notebooks

The previous collection had **71 notebooks**, following two teaching consolidations:

- **10ab:** project appraisal followed by decarbonization investment pathways;
- **11jk:** thematic instruments followed by core-satellite allocation.

Both retain the original part links and exercise numbering. The copula lesson
(`15a`) now follows the NORTA transformation from correlated normal draws through
uniforms to lognormal marginals, with plots and an analytical correlation check.
The [previous follow-up report](reports/notebook-followup-2026-12-20.json) records
fresh-kernel execution against the final local package changes: **71/71 notebooks
passed, 944 code cells executed, 431 PNG figures**, with no error outputs or
captured notebook stderr. Existing warning filters elsewhere remain in place;
zero captured stderr is not proof that no warning was suppressed. The controller's
local-kernel transport notice remains in the run log. The
[merge manifest](reports/notebook-followup-consolidation-2026-12-20.json) records
all four original-to-archive moves, retained source cells and preservation checks.
The earlier 73-notebook audit below is a separate snapshot.

### Previous audit: 73 notebooks

Before this follow-up, on 2026-12-20, all **73 notebooks** ran successfully from fresh kernels
against the corrected local package: **939 code cells** and
**425 PNG figures**, with no error outputs or notebook stderr.
The full run was followed by fresh-kernel reruns of five lessons after final
explanation updates. Existing warning filters elsewhere remain in place.

Three further consolidations follow the earlier six pair merges:

- **09fg:** transition pathways and scoring, then issuer commitment tracking;
- **11abc:** constrained portfolios, quadratic identities, then L1 alternatives;
- **12ef:** country vulnerability/readiness, observed impacts and projected hazards.

Shared setup, original part anchors and local exercise numbering are retained.
The 66 retained lessons outside the merges and explanation updates keep their
cell sources unchanged. The IPCC precipitation loader now masks missing-value
sentinels before unit conversion; all current input values remain unchanged.
Credit-model notes describe almost-sure hitting times, zero-horizon default
and finite threshold caps. The Merton plot checks finite probabilities rather
than replacing missing results with zero. Issuer-chart notes distinguish
supplied red points from the re-anchored schematic trend line.

The emissions-trend lesson (`09e`) now reports convergence without its former
covariance warning after the Whittle derivative corrections. Its noise
calibration still uses the full historical sample: the filtered curves are
retrospective illustrations, not out-of-sample forecast evidence. Convergence
alone does not establish reliable uncertainty estimates from 14 observations.

The [historical execution report](reports/notebook-execution.json) records each actual
kernel executable, imported package path, dependencies and source hashes.
The [follow-up report](reports/notebook-note-updates-2026-12-20.json) records
the five final reruns. Notebook formats, links, part anchors and source hashes
were checked; representative plots from each new lesson, the corrected
emissions-trend fit and Merton calibration were visually reviewed.
Execution and targeted regression checks do not prove every model or dataset
in the collection correct.

The audit used a local validation copy of the current notebooks and all
166 data files. Canonical inputs were checked against captured hashes before
applying the results. The [merge and recovery manifest](reports/notebook-consolidation-2026-12-20.json)
records all three consolidations and exact recovery paths.

The previous 77 notebooks, outputs, guides and report are preserved under
`../_to_delete/hsf-package-fixes-2026-12-20/hsf-notebooks/`; the seven retired
active files are moved under that archive's `retired-notebooks/` directory.
This is protected recovery material despite the parent directory name.
Earlier originals and audits remain in the preceding review backups,
including `../_to_delete/hsf-notebook-merges-2026-12-20/`.

### Repeating the audit

To repeat the audit from this directory after the setup above:

```bash
python scripts/execute_notebooks.py --kernel hsf-notebooks
```

The runner resolves the sibling `QuantToolBox/src` to an absolute path and
checks that each fresh kernel imports that checkout. It works independently
of the launching directory and any inherited `PYTHONPATH`. For another
checkout location, pass `--toolbox-source /absolute/path/QuantToolBox/src`.
A missing or mismatched local package fails the run instead of falling back
to an installed release.

Each result records the kernel's Python executable, dependency versions,
imported toolbox path and Python source-tree hash, plus notebook source
hashes before and after execution. Controller metadata is recorded separately.
The report's legacy top-level environment fields summarize the kernels only
when their values agree. The temporary environment check is removed before
saving the lesson and does not change its execution numbering.

Successful runs refresh notebook outputs, so back up any outputs you want
to retain. Failed runs leave the original notebook intact and save a dated
partial copy in `reports/failed/`. Edits made to a notebook while it runs
are also preserved. Report writes are atomic; before replacing an existing
report, the runner saves it as a dated `*.pre-run-*.json` file alongside it.
Use `--pattern '04c*'` to rerun a main-course lesson,
`--kind implementation` or `--kind use-case` to choose technical implementations or applied lessons, `--jobs 1` to reduce memory use,
`--timeout 1200` to allow longer individual cells, or `--report` to keep a
subset audit separate from the full report.

## Scope

This repository publishes teaching notebooks and their numerical checks.
Research protocols, pilot outputs and empirical validation studies are maintained
separately and are not included in this publication. New research work needs its
own data, ownership and validation plan.

Package reliability fixes and library comparisons are tracked in the
[package work plan](https://github.com/lcrmorin/QuantToolBox/blob/main/docs/migration_map.md#current-package-work-plan-2026-12-20).

## Data provenance

Chapter notebooks read directly from each topic's original source data
(e.g. PRI signatory/regulation databases, GSIR reports). Where a dataset
is small and freely redistributable it's committed under `data/`; where
it isn't, the notebook documents where to obtain it and reads it from a
path you provide. Where a notebook is missing a section because the
underlying data isn't available, that's noted in the notebook itself
rather than silently skipped.

## Runner checks

The runner has focused tests for local-package selection, actual kernel
provenance, failure preservation, and concurrent edits. In the environment
used above, install `pytest` and run `python -m pytest tests/test_execute_notebooks.py`.
For headless output refreshes, keep the notebook inline plotting backend;
forcing `MPLBACKEND=Agg` prevents embedded figures.
