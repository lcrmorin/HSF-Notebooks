# Standard-statistics notebook audit — 2026-12-21

All **72 notebooks passed** against the package's new standard-library adapters:
**949 code cells executed**, **435 PNG figures**, no error outputs and no captured
notebook stderr. The [execution receipt](all-notebooks.json) records the imported
package source, actual kernel dependencies and notebook cell sources.

The tested package commit is [`94424d5`](https://github.com/lcrmorin/QuantToolBox/commit/94424d57101dec2f026e2b99b062d8e1cebb1206).
Every kernel used package source hash
`1ecc4ea43f3975ffaa5d6ec1e0727be0fabf11fc9e59e2eaad9d88e4521725ef`.
The [package audit](https://github.com/lcrmorin/QuantToolBox/blob/main/reports/standard-statistics-2026-12-21/summary.md)
records 1,427 passing tests on both dependency profiles, 96 examples and the
distribution, sample-moment and rolling-volatility checks.

The [preservation check](preservation.json) verifies that all notebook cell sources
and all **166 data files** remain unchanged. Notebook outputs were refreshed;
original files and hashes were saved before execution. Dedicated teaching lessons
15b and 15d remain intact, as do the other notebook algorithms and source mappings.
The README pins the compatible package implementation.

The [controller log](notebooks.log) retains a local-kernel transport notice.
Existing notebook warning filters remain: no captured stderr does not prove that
no warning was suppressed. This audit confirms execution and input preservation,
not independent reproduction of proprietary data or imported empirical results.

No package release or PyPI publication is part of this batch. The previous
[integration audit](../integration-2026-12-21/summary.md) remains a separate record
of its original package and notebook versions.
