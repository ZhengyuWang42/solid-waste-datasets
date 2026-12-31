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

## v0.4.0 metadata extension / 工程与采样元数据

All catalog rows retain the original fields and carry the following flat columns. JSON uses `null` and CSV uses an empty cell for unknown or inapplicable values. Values with units, date ranges, multi-facility counts or qualifiers are text except `file_count` (integer). The raw files have not been generally downloaded; what the publisher describes is not a recomputed statistic.

| Field | Meaning / 含义 |
| --- | --- |
| data_kind | Operational data type distinct from origin / 数据类型，与来源独立 |
| sampling_period | Observed, experimental or reported period/age range (when known) / 采样、观测或统计时间跨度 |
| acquisition_interval | Original raw acquisition/transfer interval and qualifiers, not necessarily the released timestep / 原始采集或传输间隔 |
| released_interval | Released timestep or aggregation interval; may differ from raw sampling / 发布采样或聚合间隔 |
| reporting_interval | Reporting or update cadence, not sensor rate / 报告或更新周期 |
| engineering_scale | Documented equipment capacity, facility count or trial scale / 工程规模、设施范围 |
| variable_count | Provider-reported feature/variable count or measurement-point description / 变量或测点数量 |
| record_count | Provider-reported samples/records, with unit; counts may have overlapping samples / 记录或样本数 |
| archive_size, file_count | Published archive size and file count (including documentation); for grouped sources primary archive only / 发布档案大小及文件数，系列仅主档，不累加 |
| paper_doi, dataset_doi | DOI for associated **article** vs **data deposit**, without DOI URL prefix; known only / 论文 DOI 与数据集 DOI 分列，不把存储 DOI 误作论文 DOI |
| publisher_id | Provider persistent identifier, e.g., CSTR / 发布方持久标识 |
| campaign_id | Research/project/site overlap indicator; may be a conservative group rather than confirmed identical campaign / 项目、采样活动或潜在重叠关联标识 |
| companion_urls | Semicolon + space separated URLs for companion releases, not counted separately / 关联数据入口 |
| dedup_status | `catalog_only`, `directory_reviewed`, `family_grouped`, `pending_file_hashes`, `partial_hash_verified` (some retrieved bytes independently hashed), `publisher_digest_reviewed` (publisher hash only) (reserved `hash_verified` requires actual reviewed file evidence) / 去重证据级别 |
| metadata_note | Provenance of added fields, review limitations and important qualifiers / 元数据证据及限制 |

### data_kind vocabulary

| Value | Meaning |
| --- | --- |
| operational_timeseries | Real operation or sensor/event telemetry, including processed released series; not necessarily full-scale |
| operational_reports | Real operating ledgers, plant reports, acceptance documentation where appropriate; not assumed continuous |
| field_observation | Physical site sampling, imaging, surveys, geotechnical monitoring |
| regulatory_records | Regulatory, administrative or municipal operational reporting data |
| lab_experiment | Controlled material / laboratory measurements |
| engineering_trial | Pilot, industrial experiment or field equipment test, not routine operation |
| model_simulation | Modeled inventory, simulation or estimates; not measured plant telemetry |
| compiled | Derived or compiled records, e.g., publication and literature synthesis |
| mixed | More than one data type and/or measured + simulated components |
| unverified | Data acquisition type not established |

The canonical data file preserves separate `provenance` and `access` fields; `request` includes repositories requiring login/application before the file delivery workflow. See [roadmap](dataset-roadmap.md), [deduplication review](deduplication-v0.4.0.md) and [NBS file evidence inventory](../data/nbs-file-audit.json).

## v0.5.0 file-digest evidence / 文件校验凭据

[File-level digest manifest](../data/file-digest-audit-v0.5.0.json) records dataset ID, source path, byte length where exposed, algorithm, publisher digest, independent SHA-256 where retrieved, and observed tabular dimensions where checked. Git blob SHA-1 includes the Git object header and is not interchangeable with raw-file SHA-1 or MD5. Comparisons are made only within the same algorithm; a different hash does not exclude semantically duplicate or reformatted data. See [engineering review](engineering-operation-review-v0.5.0.md).


### v0.6.0 verification evidence

[data/file-digest-audit-v0.6.0.json](../data/file-digest-audit-v0.6.0.json) records publisher MD5 by release URL and path, publisher-displayed size, repeated hash groups, preferred occurrence and source-family decisions. Independent SHA-256 is null for all new audited objects. Current-release file count includes published ZIP bundles but never multiplies catalog or measurement counts. Survey benchmark counts, event counts and engineered rows are identified explicitly in textual metadata, not interpreted as independently confirmed tabular rows. Earlier v0.5.0 digest manifest remains historical.


## Business architecture, data types and verification levels / 业务架构、数据类型与核查等级

| Field | Meaning |
| --- | --- |
| engineering_grade | E1/E2/E3/E4/E5/EU — engineering data type derived from data_kind, not a quality score |
| verification_grade | V1/V2/V3 — evidence level derived from reviewed directory/digests and independent checked file subset |
| engineering_type_label, verification_level_label | English display labels derived from the multilingual [level definitions JSON](../data/level-definitions.json) and [CSV](../data/level-definitions.csv). Existing code fields are preserved; both dimensions are independent. |
| metadata_fields_known, metadata_fields_total | Integer count of documented fields in the ten-field metadata profile, not data quality or applicability |
| business_area_ids | Semicolon-separated distinct IDs of all mapped areas, derived from business_scenarios.json; both JSON and CSV |
| scenario_ids | CSV-only joined scenario IDs; canonical scenarios in business_scenarios.json |

See [level definitions](data-types-and-verification.md). Six stable business area IDs: upstream, sorting, treatment, resources, management, assessment. [Coverage matrix JSON](../data/coverage-matrix.json) includes area summaries and scenario rows with data-type and verification-level distributions; CSV is its flat scenario table. Each scenario count is distinct catalog IDs, not measurements or comprehensive coverage. Areas overlap. The [v0.7.0 Git object audit](../data/file-digest-audit-v0.7.0.json) pins tree, scope, object count, directory counts and canonical path/hash/size manifest digest; it does not assert underlying LFS payload verification.
