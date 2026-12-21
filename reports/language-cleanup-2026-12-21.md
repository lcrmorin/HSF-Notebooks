# Notebook wording review — 2026-12-21

Reviewed all 72 notebooks and the navigation guides. Updated 100 Markdown cells
across 49 notebooks: simpler explanations, clearer titles, current lesson links,
and fewer implementation-history notes. Data sources, omissions and model caveats
remain with their lessons. Lesson 16f now correctly describes portfolio carbon
intensity as a ratio of emissions to revenue, rather than a mean of issuer ratios.

The [validation receipt](language-cleanup-2026-12-21.json) records before/after hashes
for all 72 notebooks. All notebooks validate; local Markdown links and preserved
section anchors were checked. Cell metadata, numerical results and images are
unchanged. One code-cell string and its saved text/HTML output changed from
“swap x<->y” to “swap x and y”; the calculation is unchanged.

No numerical rerun was needed for these prose and display-label edits. Previous
execution audits still describe their original source versions; this receipt
identifies the later editorial versions. Data files and previous audit reports
were not modified. Originals remain in the workspace recovery archive.

The [package source catalogue](https://github.com/lcrmorin/QuantToolBox/blob/main/docs/migration_map.md)
records source/destination files for package examples and notebook-derived helpers.
The helper mapping does not claim complete section-level provenance for every
notebook.
