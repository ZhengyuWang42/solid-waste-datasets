# Catalog data dictionary / 数据字典

`data/datasets.json` is the canonical dataset catalog (a JSON array). The CSV is generated from it, with a semicolon-separated `scenario_ids` column joined from the business-scenario mapping.

| Field | Meaning |
| --- | --- |
| id | Permanent slug, unique within this catalog |
| category | ID from categories.json |
| name_en, name_zh, name_tw, name_ja | Resource display names; Japanese may preserve the official English title |
| description_en, description_zh, description_tw, description_ja | Localized descriptions |
| provenance | field / administrative / experimental / mixed / derived / model / unspecified |
| access | public (public data entry), portal (official or research data portal), request (files restricted) |
| url | Primary data entry or data portal |
| related_url | Optional associated paper, alternate data release, documentation or companion source |
| format | Reported format or broad data modality |
| license | Dataset-specific license where established, otherwise a verification marker |
| source_reviewed | Date of source metadata review |
| review_level | metadata; no raw-file validation |
| scenario_ids | CSV-only list of related business scenarios |

`data/categories.json` contains stable technical category IDs and four-language labels. `data/business_scenarios.json` contains ordered groups, scenario descriptions in four languages and dataset IDs; the same resource can support more than one scenario without inflating dataset counts.

## Focused WtE operational metadata / 焚烧运行专项元数据

`data/wte-operational-sources.json` is a supplemental canonical table keyed by dataset ID; `data/wte-operational-sources.csv` is its generated flat export. It is a subset of the main catalog, not extra entries. Blank CSV / null JSON means unpublished or unverified.

| Field | Meaning |
| --- | --- |
| dataset_id, site, record_type | Catalog FK, site or scope, and actual measurement/report type |
| persistent_id, landing_url, related_url | Publisher CSTR (if any), original data detail, related persistent ID or companion page |
| download_route | Actual navigation to file listing, disclosure or retrieval workflow; not a claim of successful download |
| archive_size, file_count | Provider-displayed size and count (full release, including documentation) |
| period, source_interval, released_interval | Stated period, acquisition/transfer interval, released sampling/averaging/reporting interval (kept separate) |
| record_count, variable_count | Provider-declared number of measurements/features, not independently recomputed |
| format, file_evidence | Observed formats and publisher-listed files/directories or web-table evidence |
| campaign | Shared/potentially shared field campaign; do not infer statistically independent observations |
| license, verification, notes | Upstream rights label, evidence level, access limitations and uncertainty |

See [DCS/CEMS source review](wte-dcs-cems-review.md). The generator validates catalog joins, unique publisher identifiers and reports; raw file validation is not claimed.
