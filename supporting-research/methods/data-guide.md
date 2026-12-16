# Guide to the supporting CSVs

The archive distributes content and data that can be used directly. No application, execution environment or scripts are needed. CSVs use UTF-8, a header row and standard quoting for embedded commas, quotes and line breaks. Load identifiers as text so leading zeros and year/sequence labels survive spreadsheet import.

## Editions and provenance

The case files are projections of the published mechanism-specific **2026 augmented research compilations**, reference date **12 December 2026**, exported on **16 December 2026**. **2026 identifies the compilation edition, not a filter on filing year: historical records are included.** Source observation dates remain attached to records. A source last observed in November is not described as freshly observed in December merely because it appears in the compiled edition.

The [compilation-source table](../sources/compilation-sources.csv) identifies each input by public URL, full SHA-256 digest and reference date. The [data manifest](../sources/data-manifest.csv) gives every distributed data file’s row count and hash. Those hashes establish file identity; they do not independently verify the underlying claims. No PDF source bodies or private archive metadata are included.

## Official-publication case fields

`cases-2026.csv` keeps one row per source-defined observation in the mechanism compilation. CAO’s complaint registry and case-centre export have different `population_id` values and must not be counted as disjoint sets of underlying complaints.

| Field | Meaning |
| --- | --- |
| `observation_id` | Stable ID for this compiled source observation, not a cross-source complaint identity |
| `population_id` | The distinct register or record population |
| `native_id`, `native_case_key` | Original reference and any retained normalized native key; repeated references stay repeated |
| `title`, `country`, `region`, `project_number` | Project or case attributes in the compilation, with missing values left blank |
| `received_date` | Receipt date where that field exists; not substituted for registration |
| `source_date`, `date_role`, `date_precision` | Other recorded date and its institutional meaning and precision |
| `source_year`, `year_as_reported`, `year_role` | Separate native year fields; not always a calendar receipt year |
| `status`, `status_interpretation` | Retained label and any explanation of its limits; compound statuses need not identify a latest phase |
| `function_requested`, `record_type` | Function and proceeding type where recorded |
| `process_kind`, `phase_as_reported`, `phase_observed_at`, `process_source_url` | Recorded process kind and phase, with observation date and public source; detailed assertions are in the chronology CSVs |
| `source_row`, `source_id`, `record_url` | Locator and attribution supporting the record |
| `observed_at` | The record’s observation date or the identified source-population snapshot date |
| `counting_unit`, `compilation_date` | Unit represented by the row and the date of the compiled edition |

`source-observations.csv` resolves official source IDs to public URLs, retained source hashes and access/representation labels.

The exported common fields are selected for readable research use. The public input edition can retain additional custody, reconciliation or interface metadata; those are not reproduced as case attributes. No case identity or status is invented to fill a blank.

## Augmented case attributes and chronologies

MICI’s `case-details-2026.csv` retains financing institution, sector, governing policy label, registration and eligibility outcomes and recorded function participation. Its `milestone-events-2026.csv` preserves native date fields, original values, date roles and chronology flags. **Planned deadlines remain distinct from recorded events.**

CAO’s `case-history-events-2026.csv` preserves public tracker phase assertions, original date wording, point/interval/start distinctions, precision, source qualifiers and chronology flags. One case can have repeated or overlapping phases. A later stage does not prove every earlier stage occurred, and undated status text does not supply a missing boundary.

Selected-event files for other mechanisms document identified proceedings and sources. They are not converted into full institutional registers. ADB’s `cro-crp-crosswalk.csv` supplies two documentary links between receipt and forwarding records, rather than merging records by title.

## Independent index and researcher data

`independent-index-2026.csv` retains Accountability Console observations, native filing dates, status vocabulary, source URLs and index observation date. Keep it separate from the official layer until a supported match is reviewed.

`researcher-cases-2019.csv` is the Susan Park **version 2** layer through 3 July 2019. `researcher-codings-2019.csv` retains source column labels, source rows and coded values. The matching `researcher-codebook.csv` explains reason and finding codes and distinguishes proposed attribute alignments from accepted decisions. A blank code, a monitoring-report count and a status are different observations.

Attribution: **Susan Park (2019), University of Sydney; compiled by Roland Harris and updated by Eda Gunaydin. CC BY 4.0.** CSV projections and proposed alignments are adaptations. The codebook is version-specific; later versions of the author’s database are not asserted to have been incorporated.

## Summary and report data

`year-counts.csv` counts retained records by population, date role and source year. It does not establish comparable annual intake, particularly where a native year is fiscal or describes registration. Partial 2026 remains partial.

`report-data.csv` records selected numerical report fields with their source dataset, measure path, label, value, period and locator where available. The unit is not assumed to be complaints when the source does not define it. `reported-figures.csv` preserves compiled assertions and interpretation status, including differences that have not been resolved. These two files are different representations of evidence, not numbers to add together.

Case groups, implementation topics and document-index entries have dedicated files where relevant. ICM case groups can contain several complaints. Niche Cocoa implementation topics are not equal-sized actions or a remedy score. An IKI document list contains several documents for some case references. **No empty case CSV is created to stand in for an unestablished portfolio.**

## Missingness and safe interpretation

Blank cells mean that the exported field was not supplied. Explicit numeric zero remains zero. No automatic forward-fill, name-based deduplication, conversion of a code into an outcome, or insertion of 1 January for year-only dates is performed. Preserve the source’s uncertainty before making a comparative claim.
