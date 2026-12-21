# Notebook integration audit — 2026-12-21

All **72 notebooks passed** against the integrated QuantToolBox implementation:
**949 code cells executed**, **435 PNG figures**, no error outputs and no captured
notebook stderr. The [execution receipt](all-notebooks.json) records each actual
kernel environment, package source hash and notebook cell-source hash.

The tested implementation is package commit
[`eb3b3ac`](https://github.com/lcrmorin/QuantToolBox/commit/eb3b3ace98ebebb5516059e1bc851794d62a655b).
Its source hash was
`c43dc213b3765837c511295efaf1eb98f58bf20ce335c67f1246373cf8dcd7ce`
in every kernel. The [package audit](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/integration-2026-12-21/summary.md)
records 1,383 passing tests on both dependency profiles, 96 examples and the new
QP, regression, Bates and interoperability checks.

The notebook cell sources were unchanged by this execution pass. Saved outputs
were refreshed; dedicated algorithm lessons 15b and 15d remain. Original notebooks
and all input-file hashes were captured before execution. The
[preservation check](preservation.json) records the source and 166-data-file checks.
The package/notebook setup and active maintenance plan were updated; historical
plans and evidence remain linked separately.

The notebook runner's **13 tests passed**, including local-package selection,
environment reporting, source-change protection and failed-execution preservation.
The [successful test log](runner-tests-authorized.log) follows an initial attempt
whose five kernel-start tests were blocked by local port permissions; that earlier
[log](runner-tests.log) is retained. The successful notebook batch is recorded in
[the execution log](notebooks.log).

Existing warning filters remain; no captured stderr is not proof that no warning
was suppressed. A local-kernel transport notice appears in the controller log.
This audit confirms execution, source selection and preservation, not independent
reproduction of unavailable proprietary inputs or imported empirical results.

Use the pinned package setup in the [README](../../README.md) to reproduce this
batch, or its separate editable instructions for joint development. Release
publication and separately owned research are outside this update.
