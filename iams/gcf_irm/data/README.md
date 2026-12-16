# Data accompanying this overview

**Edition:** December 2026 augmented research compilation. Data reference date: **2026-12-12**. CSV export: **2026-12-16**. Individual records retain earlier source-observation dates. **2026 names the compilation edition, not a filing-year filter; historical records are included.**

| File | Rows | Meaning |
| --- | --- | --- |
| [cases-2026.csv](cases-2026.csv) | 26 | Official-publication record observations; native IDs and repeated rows retained |
| [independent-index-2026.csv](independent-index-2026.csv) | 10 | Accountability Console observations, kept separate from official records |
| [reported-figures.csv](reported-figures.csv) | 1 | Reported or compiled assertions with units, periods and interpretation status |
| [report-data.csv](report-data.csv) | 6 | Selected report measures in long form; each path identifies a separate measure |
| [year-counts.csv](year-counts.csv) | 9 | Counts by population, native date role and year; not a common annual workload series |
| [selected-case-events.csv](selected-case-events.csv) | 10 | Attributed events from selected documentary case histories; not a complete institutional register |
| [source-observations.csv](source-observations.csv) | 1 | Official source versions and representations; resolves source IDs in the case and figure CSVs |

## Reading the files

The layers are not concatenated into a unique-complaint total. A title match does not establish that official, independent-index and researcher rows are the same proceeding. IDs, source-row positions, original statuses, date roles and missing values are retained. Blank cells mean not supplied in that exported field; they are not zero or evidence of absence. UTF-8 CSV quoting preserves embedded commas and line breaks.

`cases-2026.csv` contains the public compilation’s selected records, not a new crawl or a complete lifetime register. `received_date` and `source_date` remain different columns. `process_kind`, `phase_as_reported` and `phase_observed_at` retain the source’s recorded process information; detailed event assertions are in the separate chronology files where available. Full source status strings are retained even where they describe several stages.

`report-data.csv` preserves a measure path, label, value, period and source where available. A numeric value can describe a workload, classification, stage or another source-specific measure. Do not add rows without checking definitions. `reported-figures.csv` retains conflicting or insufficiently rechecked assertions rather than silently resolving them.

The [shared data guide](../../../supporting-research/methods/data-guide.md) defines the export fields and interpretation rules. The [data manifest](../../../supporting-research/sources/data-manifest.csv) records row counts and hashes; [input editions](../../../supporting-research/sources/compilation-sources.csv) identify the public compilation used.
