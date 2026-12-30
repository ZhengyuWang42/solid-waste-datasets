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
