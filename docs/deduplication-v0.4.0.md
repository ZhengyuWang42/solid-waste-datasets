# v0.4.0 source-family review and file deduplication / 关联资源与文件级去重核查

Reviewed 2026-12-30. Baseline: v0.3.0 116 catalog entries. Review level: source metadata, publisher search results and previously observed directory listings; **no new raw file downloads or content hashes from NBS**. NBSDC [official access instructions](https://nbsdc.cn/general/openAPI) state that the API is metadata-only for institutions and actual files require a resource application. The detail-page file directory did not render in this review; the browser navigation timed out. We cannot claim file-level identity or absence of duplicate records.

本轮区分三个概念：**资源目录去重、同项目关联归组、文件内容去重**。前两者已做；文件内容校验需要获取真实文件后执行，不能用名称、大小、项目编号替代。原始数据仍由发布机构托管，本仓库仅索引。

## Decisions / 收录决策

25 prior candidates → 22 added catalog entries (138 total). No existing resource removed. Links to companion releases are retained where grouped. "One resource family" is an index unit, not a statement that files are identical.

| Prior candidates | Catalog decision and rationale |
| --- | --- |
| 1 | [nbs-community-platform](../README.md#dataset-nbs-community-platform): digital classification/weighing platform; daily indicators described; file grain unknown |
| 2 + 3 | [nbs-community-waste-survey](../README.md#dataset-nbs-community-waste-survey): merge generation/composition/behavior survey and material-flow release conservatively; underlying sample overlap unknown |
| 4 | [nbs-community-equipment](../README.md#dataset-nbs-community-equipment): distinct equipment test modality; not continuous failure labels |
| 5 | [nbs-community-waste-images](../README.md#dataset-nbs-community-waste-images): mixed field + reused-source images, not all independent; audit image hashes/license before training |
| 6 + 15 | [nbs-jiaxing-material-characterization](../README.md#dataset-nbs-jiaxing-material-characterization): thermochemical and heavy-metal data links in one family, linked by site/campaign to existing Jiaxing co-incineration resources; not evidence of duplicate files |
| 7 | [nbs-wte-200-facilities](../README.md#dataset-nbs-wte-200-facilities): 200-facility statistics, distinct from 876-facility inventory; possible facility/year overlap |
| 8 | Deferred: [food-waste oil extraction and coupled AD demonstration operating indicator release](https://www.nbsdc.cn/general/dataDetail?id=6660687f195d266d328f2455&type=1). Publisher list describes demonstration aims/capacity criteria; underlying data file contents/actual operating indicators not established |
| 9 | [nbs-dry-ad](../README.md#dataset-nbs-dry-ad): provider listing 85.96 MB / 60 files; abstract 76.50 MB. Both values preserved, full-scale status unverified |
| 10 | [nbs-leachate-pfas-ghg](../README.md#dataset-nbs-leachate-pfas-ghg): three related releases under one research family (below) |
| 11–14 | Lanzhou onsite landfill control, Lhasa characterization, demolition and antibiotic-residue demonstration: new resources, measurement/campaign or report types differentiated |
| 16–17 | Taizhou field-verified inventory (harmonized images may duplicate earlier datasets) and Nanjing fly ash CPT / laboratory tests (Mendeley v2 only) |
| 18–25 | Korea RFID daily weights, Eurobodalla bin portal, SweepNYC, NYC disposal/transport/price family, LA cleanup requests, EPA e-Manifest, Japan facility survey and Brazil geotechnical C&D landfill |
 
## NBS related release clusters / 关联发布与潜在文件重叠

| Group | Evidence & counting decision | Limits |
| --- | --- | --- |
| Community digital classification and sanitation | Platform, image and equipment modalities distinct; survey/material flow grouped into one record. Same research topic/site is not automatically an identical file. | Image source re-use, shared community records and project identifiers require original file inspection. |
| Jiaxing co-incineration / characterization | New thermochemical and heavy-metal releases grouped; existing co-incineration, acid gas and stable-operation report records retained as distinct modalities. Their campaign IDs flag possible overlap. | Compare sample IDs, facility, date, conditions and file hashes; cannot sum as independent runs. |
| 2022YFE0135200 leachate | [Primary comprehensive release](https://www.nbsdc.cn/general/dataDetail?id=69dbc189f175606608ebb481&type=1) CSTR 16666.11.nbsdc.OsWf2pDi, publisher-listed 295.78 MB / 30 files. Companion [generation & GHG](https://www.nbsdc.cn/general/dataDetail?id=69dbc18bf175606608ebb486&type=1) and [new pollutant occurrence](https://www.nbsdc.cn/general/dataDetail?id=69dbc18af175606608ebb483&type=1) linked only; sizes not added. | Mixed measured and modeled products; underlying sampling and workbook overlap undetermined. |
| Lujiashan 2024-03 | v0.3.0 publisher file lists and CSTR per release; DCS, CEMS, digital-twin records kept distinct but same campaign. | Data streams overlap in period; no byte comparison or duplicate row verification. |
| Gao'antun 2021 / 2023 | Separate CSTR, reported intervals; 2021 time windows may overlap (same 857-sample description for oxygen and temperature). | Keep release provenance; no independence claim. |
| Other NBS releases | Current public listing identifies 2021YFC1910400 dry AD (60 files), 2022YFC3803400 demolition (42 subdatasets, 1520 files), 2019YFC1906600 antibiotic residue (27 files). | Counts include documentation/software, not number of unique training files. |

Machine-readable [NBS file evidence inventory](../data/nbs-file-audit.json) includes the prior WtE file-list evidence and v0.4.0 source metadata, without invented file names or hashes. From the prior directory evidence, 11 explicit file names could be parsed and compared after Unicode/case normalization; no exact cross-release basename match was found. Unlisted names cannot be checked and equal content may have different filenames. This is a filename-level screen only, not content deduplication. Compare catalog `campaign_id`, `companion_urls` and `dedup_status` fields.

## Reproducible file-level audit / 文件级核验工作流

1. Obtain permission and fetch archives from original provider. Preserve separate folders using release IDs, even when a catalog family is counted once. Extract unsupported archives with trusted tools if permitted; preserve original archive.
2. Place authorized downloads in a local directory (not this public repo), e.g. `raw_downloads/nbs-leachate-pfas-ghg/`, `raw_downloads/leachate-ghg-companion/`.
3. Run the read-only utility:
   ```bash
   python scripts/audit_dataset_files.py raw_downloads --output local-file-audit.json
   ```
   It streams SHA-256 for files and ZIP members, recognizes byte-identical content even with changed names, and groups duplicates across release folders. It records path/name/size/hash and does not delete, upload, or modify source files. For RAR/7z and nested archives, extract legitimately first; ZIP members are read without writing to disk. Do not publish file paths, proprietary filenames, or hashes if license/access terms prohibit doing so.
4. Review exact matches and distinct-content same-name collisions; Excel exports/PDFs can share observations despite different checksums. Compare normalized timestamps, unique IDs, physical units, data schemas and sample provenance for semantic row-level overlap. Same hash proves byte equality, different hash does **not** prove independent observations.
5. Update the file audit and family decision only after reviewing downloaded content. Resource counts are never sums of companion archive counts, file counts or source image counts.

## Unconfirmed research leads / 暂缓收录线索

- [Food-waste full-scale methane forecasting](https://www.sciencedirect.com/science/article/pii/S0043135425011820): reported full-scale operation 2015–2024, raw data entry not confirmed.
- [Interpretable biogas forecasting](https://doi.org/10.1016/j.psep.2026.109495): reported 731 days and 43 variables, raw download not confirmed.
- [Field-scale PFAS pollution](https://zenodo.org/records/21704498): repository shows a paper PDF, no confirmed machine-readable dataset.
- [GeoWaste dumpsites](https://github.com/AmaniMaalouf/GeoWaste_Database_Repository): indexed description, direct repository retrieval failed during preceding review.
- NBS retired mobile phone dismantling demonstration videos: approval-only catalogue clue, direct file entry not established.

