# Data Types & Verification Levels / 数据类型与核查等级

The catalog uses three independent descriptors: data generation type (E), source verification evidence (V), and documented metadata coverage. They are transparent catalog labels, **not a composite quality score or a certification of training readiness**. 中文：工程数据类型、证据核查等级与元数据完整性独立记录，不把高频、开放、样本数量或论文影响力等同于高质量。

Machine-readable definitions in four languages: [CSV](../data/level-definitions.csv) · [JSON](../data/level-definitions.json). The existing `engineering_grade` and `verification_grade` keys remain compatible; their English labels are exported as `engineering_type_label` and `verification_level_label`. Each record has one E and one V label. The counts for the two dimensions are calculated independently. E is a categorical description, not a quality ranking. V reflects verification depth only; neither is a measure of data accuracy, completeness, timeliness, accessibility or suitability for ML. 中文：E 与 V 独立统计，不能相加或合成为质量评分。

## E — Data types / 数据类型

| Label | Source type | Meaning / 含义 |
| --- | --- | --- |
| E1 | operational_timeseries | Actual operational sensor/event telemetry, including reported or processed time series / 真实工程运行或传感事件时序；不保证秒级、连续、工厂级或原始未聚合 |
| E2 | field_observation, operational_reports, regulatory_records | Field observations, measurements, operational ledgers and reporting / 现场采样、测量、工程台账和监管业务；不以报表周期代替采样频率 |
| E3 | engineering_trial | Engineering/pilot or controlled field trials / 工程及中试试验 |
| E4 | lab_experiment | Laboratory studies, controlled experiments / 实验室及受控试验 |
| E5 | compiled, mixed, model_simulation | Derived, compiled, mixed and simulated data / 汇编、衍生、混合及仿真；混合资源不整体标为实测 |
| EU | unverified | Data type not established / 类型待核实 |

E1 is most relevant to industrial time-series optimization, but E2 may be better for composition, compliance, remote sensing and environmental sampling; E3/E4 may be appropriate for material/process studies. Data applicability is task dependent and independent of access and verification.

## V — Verification levels / 核查等级

| Label | Evidentiary requirement | Limitation |
| --- | --- | --- |
| V3 | Selected retrieved bytes independently verified against Git object identity, with recorded SHA-256 in historical v0.5.0 file audit | Only the checked subset; not an entire collection or record-level audit |
| V2 | Actual publisher file directory or file-object digest reviewed; documentation in catalog/audit | No independent raw-file integrity or semantic deduplication claim; Git LFS pointers may not be payloads |
| V1 | Publisher metadata/official portal or publication data-availability statement checked | File counts, file contents, download success, license coverage and historical availability may remain unverified |

V1 includes conservative source-family grouping where no reviewed listing or digest is established. Access, license, deduplication status and original source remain separate fields. Label derivation is deterministic in [quality_profile.py](../scripts/quality_profile.py). See [engineering operation data](engineering-data.md). Historical file audits retain their original distinctions.

Examples: E1 + V1 = operational time series with source metadata reviewed; E2 + V2 = field/business records with publisher listing or digest reviewed; E4 + V3 = laboratory data with selected file bytes independently verified. V3 does not establish full-catalog or full-file quality.

## Metadata coverage / 元数据记录情况

`metadata_fields_known / metadata_fields_total` is the count of non-null/non-empty values out of these ten fields: sampling_period, acquisition_interval, released_interval, reporting_interval, engineering_scale, variable_count, record_count, file_count, paper_doi, dataset_doi. Qualifiers (e.g. portal update instead of acquisition) must be retained. Not all fields are applicable: an official regulatory portal may have no paper DOI, and a simulation may have no physical sensor interval. This metric is a documentation indicator only, not correctness, completeness of the data itself, or a reason to invent values. Unknown remains null.

## Engineering fitness assessment / 面向应用的质量评价

Before an E1 or E2 source can be designated AI-ready for a particular task, establish: (1) lawful retrieval, format and license; (2) provenance, facility/equipment IDs, time zone, unit and schema; (3) actual acquisition vs released step vs reporting cycle; (4) coverage, missingness, outliers, duplicates, measurement/calibration and timestamp alignment; (5) process regime and event/failure/maintenance annotations where needed; (6) independent validation with engineering constraints and leakage-aware evaluation. For other data modalities adapt the criteria to labels, spatial reference, specimen collection and protocol. The catalog does not claim these checks have been completed for all entries.

See the [business coverage matrix](coverage-matrix.md) for resource counts and data-type and verification-level distributions.
