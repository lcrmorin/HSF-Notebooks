# Repository maintenance

Use the three manifests to count lessons. The Main technical route is in
[courses/technical.json](courses/technical.json), the advanced route in
[courses/comparisons.json](courses/comparisons.json), and chapter membership in
[courses/main.json](courses/main.json).

The [source comparison](COURSE_MIGRATION.md#matlab-source-corrections) records the chapter scripts and the corresponding Python calculations. The reading tables use **Main** and **Advanced**. The `optional` field in existing reading rows retains its original key for compatibility. The `track_labels` mapping, the route metadata and the first Markdown cell give the displayed track.

## Checking a paired checkout

Install the comparison and map dependencies for the full run. Use the same QuantToolBox source for both the environment and the runner. The [student setup](README.md#setup) installs a regular build. To check a wheel in its selected kernel, use the installed option below. The output directory keeps the original course files unchanged.

```bash
python -m pip install -r requirements-comparisons.txt -r requirements-maps.txt pytest
python -m pytest tests
python scripts/execute_notebooks.py --installed --output-dir .runs/notebooks --report .runs/run.json --kernel hsf-notebooks
```

The [course workflow](.github/workflows/course.yml) runs the tests for every change. It executes just the edited lessons for notebook-only pull requests and the full collection for other changes, pushes to main and manual runs. The repository variable QUANTTOOLBOX_REF can select a matching package commit. The default is the companion repository’s main branch. For a release, pin the tested revision before publishing the course.

## Paired numerical examples and release checks

A lesson’s ``examples`` field lists the QuantToolBox page slugs in reading order. With the two source trees side by side, ``python -m pytest tests/test_package_examples.py`` checks the links and executes the shared portfolio, count and accumulation calculations. Standalone course installations can read the lessons independently.

Ordinary development can follow the companion branch. For a release, select a tested package revision with ``QUANTTOOLBOX_REF`` and enable ``verify_release`` when starting the course workflow. The [selected source digest](courses/quanttoolbox.sha256) covers the Python files actually loaded in each kernel. This also distinguishes local builds that share a version number. After the full run, verify the pairing locally with one report or several disjoint reports.

```bash
python scripts/check_release_pair.py .runs/run.json
```

When advancing the package revision, compare the kernel’s ``quanttoolbox_source_sha256`` with the candidate wheel and review the numerical tests before recording its digest. The check rejects missing or repeated notebooks, stale lesson sources and a different package build.

## Previous validation of the 65-notebook edition

That edition pinned QuantToolBox
[`0b44478`](https://github.com/lcrmorin/QuantToolBox/commit/0b44478ef71ec342f95918574c67659ce866fc9f).
All 65 notebooks, 27 notebook tests, 1,589 package tests on each dependency
profile and 99 examples passed. The package documentation and installed
artifact checks also passed. The notebook runs executed 1,057 code cells and
produced 460 figure outputs.

Six lessons use the [shared package functions](https://github.com/lcrmorin/QuantToolBox/blob/0b44478ef71ec342f95918574c67659ce866fc9f/docs/examples/course_functions.md)
while retaining eighteen explicit teaching implementations and comparisons.
The technical route has six core and nine optional lessons, with probability
and time series separate. Input-output accounting and carbon-pricing topics
are grouped into related parts; all six Chapter 16 applied exercise notebooks
remain separate. Local recovery archives and intermediate execution logs are
not publication inputs.

## Previous course integration

The [shorter-lessons report](reports/shorter-lessons-2026-12-21/summary.md)
records all 59 notebooks passing against the new EEIO, constrained-L1 and explicit
DICE course APIs. Plotting helpers and long literal inputs are in
`notebooks/hsf/course_support`; optional teaching references are in `docs/reference`.
The report includes the final notebook/package source hashes and helper/data manifest.

## Validation

```bash
python -m pytest tests
python scripts/execute_notebooks.py --kernel hsf-notebooks
# Main technical lessons only.
python scripts/execute_notebooks.py --kernel hsf-notebooks --pattern '00*.ipynb' '15*.ipynb'
# Advanced technical comparisons only.
python scripts/execute_notebooks.py --kernel hsf-notebooks --pattern 'comparisons/*.ipynb'
```

The runner records the actual kernel and package source, preserves failed runs
separately, and refuses to overwrite a notebook edited during execution.
The [previous editorial execution record](reports/main-course-editorial-2026-12-21/summary.md)
contains results and a manifest of retired or simplified material.
The [migration catalogue](COURSE_MIGRATION.md) maps former file locations;
[chapter maintenance](CHAPTERS.md) tracks remaining data and provenance work.

## Chapter guides and exercise numbering

The [editorial verification](reports/chapter-guides-2026-12-21/summary.md) records
chapter introductions and the Chapter 16 exercise mapping. These changes affect
Markdown and navigation only; executable cells and saved outputs are unchanged.

## Historical execution records

The following records describe the layouts and sources that existed when they
were produced. Their notebook and test counts are not current totals.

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
separate from general-use estimators: [15b](notebooks/hsf/00a_linear_models.ipynb#regularization)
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
the technical and comparison patterns above to choose those lessons,
`--jobs 1` to reduce memory use,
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
