# Contributing / 贡献指南

Contributions of real-world engineering data are especially welcome. Submit a pull request or issue with an original dataset release, DOI, authoritative data portal, or a paper that provides downloadable data or supplementary files.

- Check existing IDs, releases, mirrors and parent datasets before adding a resource.
- Add one record to `data/datasets.json`. Use the existing category, provenance and access enums; provide descriptions in English, Simplified Chinese, Traditional Chinese and Japanese. Use a stable ID and HTTPS URL. Set source review date and `review_level: metadata`.
- Document field versus pilot/lab, reported statistics, derived values or simulation; identify mixed and uncertain sources explicitly. Use dataset-specific licensing when verified, otherwise `check upstream` or `check portal terms`.
- Associate the record with at least one scenario in `data/business_scenarios.json`. Keep all four language labels synchronized.
- Run `python scripts/quality_profile.py`, `python scripts/build_catalog.py` and `python scripts/build_catalog.py --check`. E and V labels and their English display labels are derived; do not manually upgrade verification levels without evidence. See [Data Types & Verification Levels](docs/data-types-and-verification.md). Update `CHANGELOG.md`; submit metadata, not copies of third-party data.

欢迎提交真实运行数据、项目监测数据及论文关联数据集。请提交原始发布地址、数据类型、访问方式、许可和适用任务，并提供四语简介；不要把仿真、推导数据或仅有论文摘要的资源写成工程实测或公开数据。遵循上述流程生成索引，勿上传第三方数据文件。

For v0.4.0, classify the resource's `data_kind` separately from origin, and provide sampling period, acquisition vs release/reporting interval, engineering scale, variable/record counts and article/data DOI where established. Use null for unknown metadata. For NBS or other related releases, provide persistent IDs, companion URLs and a conservative family review. Only mark byte-level deduplication after obtaining and comparing actual files; see [the audit workflow](docs/deduplication-v0.4.0.md). Do not upload raw or restricted data to this public catalog.
