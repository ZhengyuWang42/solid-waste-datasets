# Changelog

## v0.8.1 — 2026-12-31

- Renamed the public data-quality terminology to **Data Types & Verification Levels / 数据类型与核查等级** in all four languages, clarifying that E is a categorical source type and V reflects verification evidence only. Neither measures dataset quality, completeness or AI readiness.
- Added a multilingual [level glossary](data/level-definitions.json) and [CSV](data/level-definitions.csv), with definitions and resource counts presented directly in the four READMEs. Added derived English display labels to dataset CSV/JSON, preserving existing E/V fields, codes, assignments, and access and license fields.
- Updated the coverage matrix, data dictionary, engineering guide, roadmap, source review and contributor instructions. Kept the old guide URL as a compatibility link; added deterministic glossary and data-label validation. No new datasets or source re-verification in this documentation and metadata patch.

## v0.8.0 — 2026-12-31

- Expanded engineering-data discovery from 167 to 170 resources: Synergy Biogas operational aggregates, Ste. Sophie landfill long-term temperature/settlement field research, and NIR-MFCO controlled conveyor composition trials. Distinguished operating data, field observations and engineering experiments.
- Enriched the existing WEEE RGB/mass entry with linked raw-image release and data article; grouped companion publications and files under one source family. No additional raw payload hashes verified.
- Added a stable [engineering operation data guide](docs/engineering-data.md), streamlined four localized README navigation sections, and retained six business areas, 12 technical categories and 55 scenarios. Public coverage matrix now presents scenario and evidence-grade distributions. Updated generator, tests, CSV/JSON, documentation and change history.

## v0.7.0 — 2026-12-31

- Reorganized five business areas into six canonical areas aligned with the solid-waste construction roadmap; retained 12 technical categories and all historical resource IDs, expanded 46 → 55 mapped scenarios.
- Added 10 distinct source families (157 → 167): transfer-station daily tons/trips, landfill boundary H2S and site environmental monitoring, landfill stability archive and InSAR, multimodal waste grasping, two official sorting/material-facility quality reporting sources, measured plastic-composition/MFA, and hazardous-sludge flow records.
- Added E1–E5/EU engineering data-type labels, V1–V3 evidence grades and metadata field coverage counts to every catalog row; kept access, licensing, sampling and source type independent.
- Added generated business coverage matrix (Markdown, JSON, CSV) and descriptions of engineering-data applicability, with transfer-station daily aggregates clearly labeled.
- Reviewed the complete AGPGA Git data-object tree (8,651 objects, no equal Git blob digests within scope, no matches to v0.5.0 Git objects; 6,386 small objects may be LFS pointers). No independent payload, semantic or row-level deduplication claimed. Existing file audits preserved.
- Synced four localized READMEs, machine-readable dataset catalog, business taxonomy, coverage files, roadmap, data dictionary and review documentation. Added deterministic validation for grade and coverage consistency.

## v0.6.0 — 2026-12-30

- Added 10 distinct source families (147 → 157) across equipment condition/events, biogas telemetry, landfill settlement, cover seepage, ERT and liner performance. Retained 12 technical categories; expanded 43 → 46 scenarios.
- Prioritized field and official engineering records and journal-linked deposits; distinguished household biogas from dedicated food-waste factory SCADA, incident documents and discrete tests from failure/RUL series, and survey reports from continuous instruments.
- Enriched Muscatine minute-level SCADA with period, 25 source tags and 500,884 reported minute observations, plus the derived record count; clarified farm digester cadence and existing whole-site methane emission overlap.
- Followed the EvEmBi latest-version link, grouping 7474131/7474206 and comparing 12 publisher MD5 file objects across these releases and ecoTrace: 2 duplicate groups / 3 redundant occurrences, no newly independently downloaded or hashed binary files. Grouped annual reports and mirrors conservatively; no claim of full archive or row-level deduplication.
- Published [focused engineering review and deferred journal leads](docs/engineering-operation-review-v0.6.0.md) and [digest evidence](data/file-digest-audit-v0.6.0.json). Updated four READMEs, CSV/JSON, task index, roadmap, source review, data dictionary and generator validation.

## v0.5.0 — 2026-12-30

- Added 9 distinct catalog resources (138 → 147): 5 journal-linked full-scale or field-monitoring studies, 2 NBS food-waste source families, and 2 official real collection/GPS resources. Retained 12 technical categories; expanded 40 → 43 business scenarios.
- Enriched AI4WASTE (vehicle sensors/events), dry AD (actual sensor-file names) and SpectralWaste (equipment-interference material recognition, not failure records).
- Reviewed NBS dry/wet AD and Huai’an platform/four-site demonstration directories. Grouped 2021YFC1910405-002/003 conservatively under one entry; potential same-stem XLSX/PDF and shared campaign content flagged. Raw file access blocked by permissions; no log-in attempted and no NBS content hashes asserted.
- Compared 502 file objects (500 Git blob digests, 2 publisher MD5 values); independently verified 5 retrieved tabular files with SHA-256 after Git blob verification. No same-algorithm digest duplicates in this audited scope. No claim of cross-format, record-level or all-catalog deduplication.
- Added [engineering and file review](docs/engineering-operation-review-v0.5.0.md), [digest manifest](data/file-digest-audit-v0.5.0.json), validation, and updated roadmap, source review, data dictionary, four READMEs, JSON and CSV.

## v0.4.0 — 2026-12-30

- Reviewed 25 candidate resources; added 22 catalog entries (116 → 138), merging community survey/material-flow and Jiaxing material-property/heavy-metal companion releases, deferring the food-waste coupled AD operating-indicator candidate. Grouped the three leachate releases and NYC companion tables without counting links as separate resources. Existing records retained.
- Expanded the task index from 31 to 40 scenarios across the existing 12 technical categories: smart weighing/traceability, street cleaning, transfer logistics, equipment tests/O&M, landfill safety, WtE feedstock quality, hazardous waste manifests, illegal-dumping verification, facility economics and operations benchmarking.
- Added [solid-waste dataset roadmap](docs/dataset-roadmap.md) and public standards/references; classified each resource by data type, separate from provenance and access.
- Extended canonical JSON and CSV with acquisition/release/reporting intervals, observed period, engineering scale, variable and record counts, archive size/count, paper and dataset DOI, provider/campaign identifiers, companions and deduplication evidence. Unknown values are null/blank.
- Added [source-family review](docs/deduplication-v0.4.0.md), [NBS file evidence inventory](data/nbs-file-audit.json), read-only SHA-256 audit utility and tests. Actual NBS files were not obtained; no claim of completed content/row-level deduplication.
- Regenerated all four READMEs and CSV; updated schema dictionary and CI validation.

## v0.3.0 — 2026-12-30

- Added 16 distinct resources (100 → 116): 13 NBS releases and 3 overseas plant emissions disclosure resources; refined 3 existing NBS entries and retained 12 technical categories.
- Confirmed NBS detail pages, CSTR identifiers, publisher file lists, archive sizes and disclosed intervals for 16 engineering-data releases. Distinguished transmission/acquisition interval from released averages and report periods; login/authorization and raw files remain unverified.
- Grouped same-campaign Lujiashan releases and possible Gao’antun overlaps without double-counting mirrors or assuming independent underlying samples.
- Added DCS/CEMS alignment & soft sensing and full-scale co-incineration/operating trials scenarios (29 → 31).
- Added [focused evidence review](docs/wte-dcs-cems-review.md), [structured CSV](data/wte-operational-sources.csv) and [JSON](data/wte-operational-sources.json); synchronized all four README editions, canonical catalog/CSV and validation generator.

## v0.2.0 — 2026-12-30

- Added 24 distinct resources (76 → 100); retained 12 technical categories and expanded the task index from 25 to 29 business scenarios.
- Focused on real engineering records, field sampling and journal-linked research deposits, while keeping official reports, industrial-scale experiments and compiled/synthetic records explicitly differentiated.
- Added full-scale co-digestion, sorting facility imagery, elevated-temperature landfill and PFAS sampling, incinerator operation/emissions and ash quality records, plus material-flow, medical waste and tailings resources.
- Upgraded Ohio landfill leachate from v3 to v4 without a new entry; grouped the full-scale composting sub-deposits, annual waste returns and overlapping regional incinerator reports.
- Updated four README languages, canonical JSON, CSV, business scenarios, [source review and deduplication decisions](docs/source-review-v0.2.0.md), and the generator.
- Source review is at provider metadata/publication level; no claim of raw-file download or unrestricted access, and unconfirmed leads are not counted.

## v0.1.0 — 2026-12-30

- Initial catalog: 76 distinct dataset and data-portal resources, 12 technical categories, 25 business scenarios.
- Four synchronized README editions (English, 简体中文, 繁體中文, 日本語).
- Canonical JSON metadata, CSV export, technical taxonomy and business-scenario mapping.
- Prioritized field observations and engineering operation records; distinguished official reporting, experiments, derived datasets, modeling inputs/outputs and uncertain acquisition conditions.
- Added source-review notes, access and licensing fields, contribution guidance, generated-file validation and GitHub Actions CI.
- Indexed links only; original data remains with its respective publishers.
