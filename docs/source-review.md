# Source review / 来源核查

Reviewed: 2026-12-31

The catalog indexes distinct resources, not mirrored files. Source checks use provider metadata, publication data-availability statements or official portal information; NBS raw files were not retrieved; selected public Git tables were independently checked in v0.5.0. Access and license are separate. “Check upstream” means no dataset-specific license confirmed; portal terms can differ from paper or software licenses. Public entry does not guarantee unrestricted reuse.

本目录以独立发布资源为计数单位，不收录仅有论文摘要、没有可确认数据入口的项目；通过发布元数据、论文数据可用性说明或官方平台核查，国家数据中心原始文件未获取；v0.5.0 已独立验证部分公开 Git 表格。公开访问不代表开放许可，未知许可按上游要求核对。

## Review decisions / 核查记录

- NBS incineration resources: original publisher file directories and CSTR identifiers confirmed, login requirement observed; file contents and post-login retrieval untested. Lujiashan and Gao’antun sub-releases are kept separately but marked for campaign overlap.
- China MSWI disclosure portal refers to official emissions reporting; nationwide analytical deposits are separate derived/mixed outputs, not duplicate raw DCS archives.
- RealWaste: UCI and the author repository display different license notices; resolve before reuse.
- MM-CDWaste and the 277-city Chinese decarbonization deposit: restricted files, listed for discovery and permission requests, not open downloads.
- Montevideo: real bin locations but simulated fill. Ohio: upgraded from v3 to v4; the same dataset is counted once.
- China landfill-mining: figure/source data, not raw site sampling; upstream version selector available.
- Excluded the Taman Beringin leachate paper (Zenodo 10036243) and a magnet-recovery candidate (Zenodo 22123519) because standalone data files were not established. The Lapite dumpsite paper (Zenodo 18045009) was excluded for the same reason. Substituted documented pilot SBR, ammonia stripping and neodymium material-flow data.
- Related links are a paper, mirror, documentation or complementary source; they do not add to the count. Dataset-specific licenses are only recorded when identified; no blanket license applied to upstream materials.

- See [v0.2.0 supplementary source review / 第二轮深度核查](source-review-v0.2.0.md) for evidence, deduplication and pending candidates.
- See [DCS/CEMS focused review / 焚烧专项核查](wte-dcs-cems-review.md) and [structured metadata CSV](../data/wte-operational-sources.csv) for v0.3.0 size, file count, period, acquisition/released interval, and retrieval entry.

## Inventory / 资源清单

- See [v0.6.0 focused engineering review](engineering-operation-review-v0.6.0.md) and [publisher MD5 evidence](../data/file-digest-audit-v0.6.0.json): two equal-digest groups; no independent bytes or complete record-level deduplication.
- See [v0.5.0 engineering data and digest review](engineering-operation-review-v0.5.0.md) and [file-digest evidence](../data/file-digest-audit-v0.5.0.json).
- See [v0.4.0 source-family review and file deduplication](deduplication-v0.4.0.md). New groups are catalog-level conservative merges; files not retrieved, no raw hashes asserted.
- See [Engineering source verification](engineering-operation-review-v0.7.0.md), [coverage matrix](coverage-matrix.md) and [data types and verification levels](data-types-and-verification.md). AGPGA Git object identities are not independent underlying LFS hashes.
- See [engineering operation data](engineering-data.md) and [dataset roadmap](dataset-roadmap.md).

| ID / source | Origin | Type | Access | License | Related source |
| --- | --- | --- | --- | --- | --- |
| [nyc-tonnage](https://data.cityofnewyork.us/d/ebb7-mvp5) | field | regulatory_records | portal | check portal terms | [source](https://www.nyc.gov/site/dsny/resources/statistics/dsny-monthly-curbside-collection.page) |
| [nbs-lhasa-waste-properties](https://www.nbsdc.cn/general/dataDetail?id=64edc5ccbb16e07753c33e5c&type=1) | field | field_observation | request | check upstream | — |
| [oecd-municipal](https://www.oecd.org/en/data/indicators/municipal-waste.html) | administrative | regulatory_records | portal | check upstream | [source](https://sdmx.oecd.org/public/rest/data/OECD.ENV.EPI,DSD_MUNW@DF_MUNW,/.A.MUNICIPAL.T?startPeriod=2015&dimensionAtObservation=AllDimensions) |
| [us-landfilled-composition](https://catalog.data.gov/dataset/landfilled-waste-composition-dataset-version-1) | administrative | regulatory_records | public | EPA ScienceHub terms | [source](https://doi.org/10.23719/1532324) |
| [england-waste-returns](https://www.gov.uk/guidance/how-to-access-waste-management-data-for-england) | administrative | regulatory_records | portal | check portal terms | [source](https://www.data.gov.uk/dataset/b90c23d6-3bf7-4e6d-9d7b-304dc2640c27/2025-waste-data-interrogator) |
| [japan-waste-facilities](https://www.e-stat.go.jp/stat-search/files?cycle=7&layout=datalist&tclass1=000001245404&tclass2=000001245405&toukei=00650101&tstat=000001245431) | administrative | regulatory_records | public | check upstream | — |
| [what-a-waste](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) | mixed | mixed | portal | CC BY 4.0 | [source](https://www.worldbank.org/en/publication/what-a-waste) |
| [china-industrial](https://doi.org/10.6084/m9.figshare.28504682) | mixed | mixed | public | check upstream | [source](https://www.nature.com/articles/s41597-025-05608-2) |
| [nyc-composition](https://data.cityofnewyork.us/dataset/DSNY-Waste-Characterization-2023-Main-Sort-Results/bpea-2i5q) | mixed | mixed | portal | check portal terms | [source](https://www.nyc.gov/site/dsny/resources/statistics/waste-characterization-data.page) |
| [waste-properties](https://zenodo.org/records/18928774) | mixed | mixed | public | check upstream | — |
| [nbs-community-waste-survey](https://www.nbsdc.cn/general/dataDetail?id=675f82ac195d2602b17dabb7&type=1) | mixed | mixed | request | check upstream | [source](https://www.nbsdc.cn/general/dataDetail?id=675f82ad195d2602b17dabbb&type=1) |
| [portugal-bins](https://zenodo.org/records/14988663) | field | operational_timeseries | public | check upstream | — |
| [ai4waste](https://github.com/AI4WASTE/Dataset) | field | operational_timeseries | public | CC BY 4.0 | [source](https://doi.org/10.3390/data11020038) |
| [streetview-waste](https://streetview-waste.di.ubi.pt/) | field | field_observation | request | Data access agreement | [source](https://github.com/DiogoJPaulo/StreetView-Waste) |
| [nbs-community-platform](https://www.nbsdc.cn/general/dataDetail?id=66bca1e5195d262dd2a08c16&type=1) | field | operational_reports | request | check upstream | — |
| [eurobodalla-bin-sensors](https://eurobodalla.opendatasoft.com/explore/assets/bin-sensors-ubidots-historical/) | field | operational_timeseries | portal | check upstream | — |
| [lithuania-truck-gps](https://data.gov.lt/datasets/2918/) | field | operational_timeseries | public | CC BY 4.0 | — |
| [korea-rfid-food-waste](https://www.data.go.kr/data/15127528/fileData.do) | administrative | regulatory_records | public | Korean public data portal: no restrictions stated | [source](https://www.data.go.kr/data/3045421/openapi.do) |
| [nyc-street-sweeping](https://data.cityofnewyork.us/d/c23c-uwsm) | administrative | regulatory_records | public | check upstream | — |
| [nyc-disposal-flow-cost](https://data.cityofnewyork.us/City-Government/DSNY-Disposal-Facilities-Used-by-Year/6r9j-qrwz/about_data) | administrative | regulatory_records | public | check upstream | [source](https://data.cityofnewyork.us/d/99xv-he3n) |
| [vilnius-waste-collection](https://data.gov.lt/datasets/3897/) | administrative | operational_reports | public | CC BY 4.0 | — |
| [seattle-transfer-tons-trips](https://data.seattle.gov/Built-Environment/SPU-Solid-Waste-Tons-and-Trips-Data/293h-ej5h) | administrative | operational_reports | portal | public domain | — |
| [nbs-community-equipment](https://www.nbsdc.cn/general/dataDetail?id=675f82bb195d2602b17dabdf&type=1) | experimental | engineering_trial | request | check upstream | — |
| [montevideo](https://data.mendeley.com/datasets/d2pw5j592y/1) | mixed | mixed | public | check upstream | — |
| [spectralwaste](https://zenodo.org/records/10880544) | field | field_observation | public | check upstream | [source](https://doi.org/10.1109/IROS58592.2024.10801797) |
| [zerowaste](https://zenodo.org/records/6412647) | field | field_observation | public | check upstream | [source](https://ai.bu.edu/zerowaste/) |
| [warp](https://github.com/AIRI-Institute/WaRP) | field | field_observation | public | check upstream | [source](https://doi.org/10.1016/j.engappai.2023.107542) |
| [sortwaste](https://github.com/sarainacio/SortWaste) | field | field_observation | public | check upstream | [source](https://sortwaste.di.ubi.pt/) |
| [realwaste](https://doi.org/10.24432/C5SS4G) | field | field_observation | public | conflicting notices; verify upstream | [source](https://github.com/sam-single/realwaste) |
| [ws2](https://zenodo.org/records/14793518) | field | field_observation | public | check upstream | [source](https://arxiv.org/abs/2509.06485) |
| [england-materials-facilities-2025](https://www.data.gov.uk/dataset/f4242037-4775-4856-89d7-bedc32e76443/materials-facilities-data-england-2025) | administrative | regulatory_records | portal | Environment Agency conditional licence; one-year limited internal/personal use (check terms) | [source](https://www.gov.uk/government/publications/materials-facilities-waste-sampling-and-reporting/report-your-materials-facility-data-to-your-regulator) |
| [wales-materials-facilities](https://datamap.gov.wales/documents/2648) | administrative | regulatory_records | portal | check upstream | [source](https://www.data.gov.uk/dataset/fa632068-7d32-4623-9f39-028acdd5137d/materials-facilities-reporting1) |
| [trashnet](https://github.com/garythung/trashnet) | experimental | lab_experiment | public | check upstream | — |
| [bulky](https://zenodo.org/records/14616139) | experimental | lab_experiment | public | check upstream | — |
| [polymer-spectral](https://zenodo.org/records/14419753) | experimental | lab_experiment | public | check upstream | — |
| [virgin-polymer](https://zenodo.org/records/18641968) | experimental | lab_experiment | public | check upstream | — |
| [weee-rgb-mass](https://doi.org/10.48328/tudatalib-1743) | experimental | engineering_trial | public | check upstream | [source](https://doi.org/10.1016/j.wasman.2025.114904) |
| [thermalrgbtrash](https://doi.org/10.5281/zenodo.20256622) | experimental | engineering_trial | public | CC BY 4.0 | [source](https://doi.org/10.3390/s26165017) |
| [agpga-waste-grasp](https://github.com/seedahi/AGPGA-data) | experimental | lab_experiment | public | conflicting upstream terms; check before reuse | [source](https://doi.org/10.1371/journal.pone.0349864) |
| [nir-mfco](https://doi.org/10.5281/zenodo.7638775) | experimental | engineering_trial | public | check upstream | [source](https://doi.org/10.1016/j.dib.2023.109054) |
| [nbs-community-waste-images](https://www.nbsdc.cn/general/dataDetail?id=66bca1e3195d262dd2a08c10&type=1) | mixed | mixed | request | check upstream | — |
| [mixed-recyclables](https://zenodo.org/records/10972941) | unspecified | unverified | public | check upstream | — |
| [nbs-zju-dcs](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) | field | operational_timeseries | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.fufXY81O) |
| [lujiashan](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) | field | operational_timeseries | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.qdjYXIaE) |
| [lujiashan-cems](https://www.nbsdc.cn/general/dataDetail?id=69a705b2195d2650b5d799cf&type=1) | field | operational_timeseries | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.VSrwmtIo) |
| [lujiashan-digital-twin](https://www.nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799cb&type=1) | field | operational_timeseries | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.aawPDPYj) |
| [gaoantun](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) | field | operational_timeseries | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.tEsgF1TZ) |
| [gaoantun-oxygen](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) | field | operational_timeseries | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.jYqto1Lp) |
| [gaoantun-furnace-temp](https://www.nbsdc.cn/general/dataDetail?id=69a705ad195d2650b5d799c3&type=1) | field | operational_timeseries | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.Q5UrM2YD) |
| [gaoantun-co2](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) | field | operational_timeseries | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.dIc2SihY) |
| [ganzhou-cems](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd0bb16e07b0603a824&type=1) | field | operational_timeseries | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.NBWb3KR1) |
| [cfb-commissioning](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) | field | operational_timeseries | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.45eFvMkg) |
| [sanhe-jiaxing-operation](https://www.nbsdc.cn/general/dataDetail?id=66606fd0195d266d328f4395&type=1) | field | operational_reports | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.yyT4RjaG) |
| [china-wte-cems](https://xxgk.envsc.cn/) | administrative | regulatory_records | portal | check portal terms | [source](https://ljgk.envsc.cn/index.html) |
| [taiwan-wte-monthly](https://data.gov.tw/dataset/6366) | administrative | regulatory_records | portal | Open Government Data License 1.0 | [source](https://data.gov.tw/dataset/123651) |
| [taiwan-wte-emissions](https://data.gov.tw/dataset/6368) | administrative | regulatory_records | portal | Open Government Data License 1.0 | [source](https://data.gov.tw/en/datasets/76757) |
| [vancouver-wte-cems](https://metrovancouver.org/services/solid-waste/reports-and-operational-certificate) | administrative | regulatory_records | portal | check upstream | [source](https://metrovancouver.org/services/solid-waste/continuous-environmental-monitoring-data) |
| [beddington-wte-cems](https://www.beddingtonerf.info/emissions-archive.html) | administrative | regulatory_records | portal | check upstream | — |
| [dublin-wte-cems](https://dublinwastetoenergy.ie/emissions-data/) | administrative | regulatory_records | portal | operator terms; provisional data not for publication | — |
| [hazwaste-dioxin](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) | experimental | engineering_trial | portal | check portal terms | — |
| [toner-sludge](https://zenodo.org/records/19817367) | experimental | engineering_trial | public | check upstream | — |
| [grate-cocombustion](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd2bb16e07b0603a834&type=1) | experimental | engineering_trial | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.dhMrh2kg) |
| [wujiang-performance](https://www.nbsdc.cn/general/dataDetail?id=64edc8e1bb16e07753c356e4&type=1) | experimental | engineering_trial | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.LT7ziVCk) |
| [source-sorted-cocombustion](https://www.nbsdc.cn/general/dataDetail?id=66606fd7195d266d328f43b5&type=1) | experimental | engineering_trial | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.MbhYTiZ2) |
| [jiaxing-acid-gas](https://www.nbsdc.cn/general/dataDetail?id=66606fca195d266d328f437e&type=1) | experimental | engineering_trial | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.Arz7mnwl) |
| [china-flue-gas-online](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) | mixed | mixed | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.d0QgCRXt) |
| [china-wte-inventory](https://doi.org/10.6084/m9.figshare.30119083) | mixed | mixed | public | check upstream | [source](https://www.nature.com/articles/s43247-025-02859-0) |
| [china-wte-efficiency](https://doi.org/10.6084/m9.figshare.30801542) | derived | compiled | public | check upstream | [source](https://www.nature.com/articles/s41467-026-69897-w) |
| [nbs-wte-200-facilities](https://www.nbsdc.cn/general/dataDetail?id=64edc8fcbb16e07753c357b0&type=1) | derived | compiled | request | check upstream | — |
| [farm-biogas](https://data.mendeley.com/datasets/gk3f363sfg/1) | field | mixed | public | CC BY 4.0 | — |
| [muscatine-codigestion](https://doi.org/10.25820/data.006715) | field | operational_timeseries | public | check upstream | [source](https://doi.org/10.1021/acsestengg.3c00435) |
| [china-food-ad-7](https://github.com/yedeng-lab/Phylogeny-of-Methanogenic-Genes-in-Anaerobic-Digestion) | field | field_observation | public | check upstream | [source](https://doi.org/10.1093/ismejo/wrag083) |
| [europe-ad-80](https://link.springer.com/article/10.1186/s13068-024-02525-1) | field | field_observation | public | CC0 for article data unless otherwise stated | [source](https://doi.org/10.1186/s13068-024-02525-1) |
| [lux-bel-ad-20](https://link.springer.com/article/10.1186/s13068-018-1195-8) | field | field_observation | public | check upstream | [source](https://doi.org/10.1186/s13068-018-1195-8) |
| [ecotrace-kiambu](https://zenodo.org/records/23414472) | field | operational_timeseries | public | CC BY 4.0 | [source](https://github.com/ghe-bomad/ecotrace-pilot-data-kiambu/tree/v1.1.1) |
| [synergy-biogas-ny](https://der.nyserda.ny.gov/reports/view/performance/?project=96) | field | operational_timeseries | portal | check upstream | [source](https://dataint.s3.amazonaws.com/docs/proj_96/Database_Notes_-_Synergy.pdf) |
| [kalbro](https://zenodo.org/records/21079219) | experimental | engineering_trial | public | check upstream | — |
| [agro-ad](https://zenodo.org/records/15691684) | experimental | engineering_trial | public | check upstream | [source](https://doi.org/10.1016/j.wmb.2025.100201) |
| [yeast-ad](https://zenodo.org/records/3461520) | experimental | lab_experiment | public | check upstream | — |
| [compost-manure](https://zenodo.org/records/4763775) | experimental | lab_experiment | public | check upstream | — |
| [northsea-compost](https://zenodo.org/records/17660929) | experimental | lab_experiment | public | check upstream | — |
| [bioplastic-compost](https://zenodo.org/records/4058568) | experimental | field_observation | public | check upstream | — |
| [france-industrial-compost](https://entrepot.recherche.data.gouv.fr/dataverse/full_scale_composting) | experimental | engineering_trial | public | Etalab Open Licence 2.0 | [source](https://doi.org/10.1016/j.biortech.2024.130670) |
| [nbs-dry-ad](https://www.nbsdc.cn/general/dataDetail?id=67fb650f195d265448044b96&type=1) | experimental | engineering_trial | request | CC0 1.0 (provider) | [source](https://cstr.cn/16666.11.nbsdc.iHKoCX4U) |
| [nbs-wet-ad](https://www.nbsdc.cn/general/dataDetail?id=67fb6512195d265448044b9e&type=1) | experimental | engineering_trial | request | CC0 1.0 (provider) | [source](https://cstr.cn/16666.11.nbsdc.Qt5nmW6A) |
| [dbfz-biogas-scr](https://data.mendeley.com/datasets/tfzxxfsdt6/1) | experimental | engineering_trial | public | CC BY 4.0 | — |
| [ad-emission](https://zenodo.org/records/14165793) | mixed | mixed | public | check upstream | — |
| [nbs-food-demo](https://www.nbsdc.cn/general/dataDetail?id=67fb6518195d265448044bb0&type=1) | mixed | mixed | request | CC0 1.0 (provider) | [source](https://cstr.cn/16666.11.nbsdc.sLmUONDB) |
| [biogas-component-methane-loss](https://zenodo.org/records/7474206) | mixed | mixed | public | CC BY 4.0 | [source](https://doi.org/10.1016/j.wasman.2022.12.012) |
| [biogas-incidents-uk](https://data.mendeley.com/datasets/znffspfdbk/1) | derived | compiled | public | CC BY 4.0 | [source](https://openresearch.surrey.ac.uk/esploro/outputs/dataset/Historical-Incidents-data-Interpretation/991154295102346) |
| [etlf-leachate](https://catalog.data.gov/dataset/dataset-of-leachate-parameters-from-an-elevated-temperature-landfill) | field | field_observation | public | EPA ScienceHub terms | [source](https://doi.org/10.1016/j.wasman.2023.10.001) |
| [pfas-primary-secondary-leachate](https://catalog.data.gov/dataset/pfas-in-primary-and-secondary-leachate) | field | field_observation | public | EPA ScienceHub terms | [source](https://doi.org/10.1016/j.jhazmat.2025.138705) |
| [pfas-landfill-liquids](https://catalog.data.gov/dataset/gas-condensate-and-aqueous-liquids-data) | field | field_observation | public | EPA ScienceHub terms | [source](https://doi.org/10.1016/j.chemosphere.2023.137903) |
| [nbs-lanzhou-landfill-control](https://www.nbsdc.cn/general/dataDetail?id=64edc5bbbb16e07753c33dc9&type=1) | field | field_observation | request | check upstream | — |
| [nanjing-flyash-landfill](https://data.mendeley.com/datasets/w9bytmcp6v/2) | field | field_observation | public | CC BY 4.0 | [source](https://doi.org/10.1016/j.enggeo.2019.04.019) |
| [quebec-landfill-cover](https://zenodo.org/records/10582140) | field | field_observation | public | check upstream | [source](https://doi.org/10.1002/hyp.70119) |
| [nj-landfill-methane](https://doi.org/10.5061/dryad.ghx3ffc34) | field | field_observation | request | CC0 1.0 | [source](https://doi.org/10.1021/acs.est.5c16757) |
| [nl-landfill-cover-wieringermeer](https://research.tudelft.nl/en/datasets/dataset-of-measurements-of-a-lysimeter-containg-a-landfill-cover-/) | field | engineering_trial | portal | check upstream | [source](https://doi.org/10.1016/j.wasman.2024.07.002) |
| [maine-crossroads-stability](https://www1.maine.gov/dep/ftp/crossroadslandfill/archive/crossroads-phase14/annual-report/Summary%20of%202019%20Site%20Wide%20Stability%20Monitoring/) | field | operational_reports | public | check upstream | [source](https://www.maine.gov/dep/ftp/crossroadslandfill/archive/crossroads-phase14/application/supplemental-info/slug-test-data/) |
| [ste-sophie-landfill-temperature-settlement](https://pmc.ncbi.nlm.nih.gov/articles/PMC12038077/) | field | field_observation | public | check upstream | [source](https://doi.org/10.1177/0734242X241270938) |
| [epa-lmop](https://www.epa.gov/lmop/landfill-technical-data) | administrative | regulatory_records | portal | check portal terms | — |
| [ohio-leachate](https://data.mendeley.com/datasets/rmn843c3bk/4) | administrative | regulatory_records | public | check upstream | [source](https://www.sciencedirect.com/science/article/pii/S2352340923000793) |
| [etlf-gas](https://catalog.data.gov/dataset/elevated-temperature-landfill-gas-characteristics) | administrative | regulatory_records | public | EPA ScienceHub terms | [source](https://doi.org/10.23719/1527938) |
| [chemung-landfill-settlement](https://extapps.dec.ny.gov/fs/projects/SWMF/Annual%20Reports_Solid%20Waste%20Management%20Facility/Annual%20Reports_by%20Activity%20Type/Landfill/Landfill%20Annual%20Reports%20-%202024/R8/08D04_Chemung_County_Area_3_cdd_R8_2024.2025-02-28.AR.pdf) | administrative | operational_reports | public | check upstream | — |
| [levin-landfill-settlement](https://www.horowhenua.govt.nz/Growth-Projects/Projects/Levin-Landfill) | administrative | operational_reports | portal | check upstream | — |
| [leachate-sbr](https://data.mendeley.com/datasets/269yr8p4ch/2) | experimental | engineering_trial | public | CC BY 4.0 | [source](https://doi.org/10.1016/j.jwpe.2024.106895) |
| [leachate-ammonia](https://data.mendeley.com/datasets/nr56kpzz4s/1) | mixed | mixed | public | CC BY 4.0 | — |
| [nbs-leachate-pfas-ghg](https://www.nbsdc.cn/general/dataDetail?id=69dbc189f175606608ebb481&type=1) | mixed | mixed | request | check upstream | [source](https://cstr.cn/16666.11.nbsdc.OsWf2pDi) |
| [nl-landfill-in-situ](https://research.tudelft.nl/en/datasets/research-data-supporting-the-phd-dissertation-landfill-response-t/) | mixed | mixed | portal | check upstream | [source](https://doi.org/10.4233/uuid:0c8dd8ff-f5cb-4b15-bd9a-1c9252f0c9e5) |
| [nl-landfill-ert](https://research.tudelft.nl/en/datasets/data-and-scripts-underlying-the-manuscript-quantifying-water-cont/) | mixed | mixed | portal | check upstream | [source](https://doi.org/10.1029/2025GL117384) |
| [us-landfill-methane](https://zenodo.org/records/10642570) | derived | compiled | public | check upstream | [source](https://catalog.data.gov/dataset/dataset-for-science-2024-publication) |
| [global-hsi-methane](https://zenodo.org/records/13643544) | derived | compiled | public | check upstream | [source](https://doi.org/10.1021/acs.est.4c14196) |
| [ghgsat-landfill](https://zenodo.org/records/16641834) | derived | compiled | public | check upstream | [source](https://www.nature.com/articles/s41586-025-09683-8) |
| [china-landfill-mining](https://zenodo.org/records/17068980) | derived | compiled | public | check upstream | — |
| [leachate-isotopes](https://data.mendeley.com/datasets/bmf3snst4p/1) | derived | compiled | public | CC BY 4.0 | — |
| [epa-landfill-liner](https://catalog.data.gov/dataset/head-on-liner-raw-data) | derived | compiled | public | EPA ScienceHub license (see provider) | [source](https://doi.org/10.1061/joeedu.eeeng-7218) |
| [gijon-landfill-insar](https://doi.org/10.5281/zenodo.18187548) | derived | compiled | portal | CC BY 4.0 | [source](https://doi.org/10.3390/ijgi15040168) |
| [plastic-pyrolysis](https://data.mendeley.com/datasets/zjkmpf5hfz/3) | experimental | lab_experiment | public | check upstream | — |
| [co-hydropyrolysis](https://data.mendeley.com/datasets/6xb48vg9rb/1) | experimental | lab_experiment | public | check upstream | — |
| [battery-blackmass](https://zenodo.org/records/14918160) | experimental | lab_experiment | public | check upstream | — |
| [recycled-cells](https://zenodo.org/records/14878726) | experimental | lab_experiment | public | check upstream | — |
| [sludge-pyrolysis](https://data.mendeley.com/datasets/r4tb4nbsbc/1) | experimental | lab_experiment | public | check upstream | — |
| [nl-plastic-sorting-mfa](https://data.mendeley.com/datasets/djj6fmbjzs/1) | mixed | mixed | public | CC BY 4.0 | [source](https://doi.org/10.1016/j.wasman.2019.09.012) |
| [pet-mfa](https://catalog.data.gov/dataset/recycling-of-plastics-in-the-united-states-data-for-pet-flows-for-material-flow-analysis-a) | derived | compiled | portal | check portal terms | — |
| [copyrolysis-condensation](https://data.mendeley.com/datasets/46935ny6vz/2) | derived | model_simulation | public | check upstream | — |
| [neodymium-flows](https://zenodo.org/records/8370118) | model | model_simulation | public | check upstream | — |
| [zurich-ash-monitoring](https://doi.org/10.1016/j.dib.2020.106261) | field | field_observation | public | check upstream | [source](https://doi.org/10.1016/j.wasman.2020.07.038) |
| [poland-fly-ash](https://github.com/MonikaChu/CriticalElementsFlyAshMSWI_SouthernPoland) | field | field_observation | public | check upstream | [source](https://doi.org/10.3390/pr14193061) |
| [nbs-jiaxing-material-characterization](https://www.nbsdc.cn/general/dataDetail?id=66606fc9195d266d328f4376&type=1) | field | field_observation | request | check upstream | [source](https://www.nbsdc.cn/general/dataDetail?id=66606fcb195d266d328f4382&type=1) |
| [taiwan-bottom-ash](https://data.moenv.gov.tw/en/dataset/detail/FAC_S_07) | administrative | regulatory_records | portal | Open Government Data License | — |
| [taiwan-flyash-stabilized](https://data.gov.tw/dataset/88283) | administrative | regulatory_records | portal | Open Government Data License 1.0 | — |
| [global-tailings](https://tailing.grida.no/) | administrative | regulatory_records | portal | check portal terms | [source](https://tailing.grida.no/about) |
| [mswi-ash-epma](https://data.mendeley.com/datasets/8prbtpdstm/1) | experimental | lab_experiment | public | check upstream | [source](https://doi.org/10.1016/j.hazadv.2026.101134) |
| [bottom-ash-soil](https://data.mendeley.com/datasets/gkc753r7xm/1) | experimental | lab_experiment | public | check upstream | — |
| [coal-biomass-ash](https://zenodo.org/records/20034038) | experimental | lab_experiment | public | check upstream | — |
| [low-clinker-cement](https://zenodo.org/records/18758773) | experimental | lab_experiment | public | check upstream | — |
| [china-bottom-ash-ctgan](https://github.com/JiayueZZZ1016/BA-CTGAN-ML) | mixed | mixed | public | check upstream | — |
| [flyash-dioxin](https://data.mendeley.com/datasets/btdthtxhp2/1) | derived | compiled | public | check upstream | — |
| [futuram-ash-slag-sludge](https://doi.org/10.5281/zenodo.20340605) | derived | compiled | public | check upstream | [source](https://www.sciencedirect.com/science/article/pii/S2352340926009613) |
| [beijing-cwd-landfills](https://zenodo.org/records/10686118) | field | field_observation | public | check upstream | [source](https://doi.org/10.1038/s41597-024-03240-0) |
| [brazil-cdw-landfill-geotech](https://data.mendeley.com/datasets/j2pprx5w8d/1) | field | field_observation | public | check upstream | — |
| [codd](https://data.mendeley.com/datasets/wds85kt64j/3) | experimental | lab_experiment | public | check upstream | [source](https://doi.org/10.1016/j.wasman.2024.02.017) |
| [recycled-concrete](https://data.mendeley.com/datasets/5wkxzmzwnz/2) | experimental | lab_experiment | public | check upstream | — |
| [cdw-tracking](https://zenodo.org/records/17447590) | experimental | lab_experiment | public | check upstream | — |
| [nbs-demolition-recycling](https://www.nbsdc.cn/general/dataDetail?id=6a96f68cf17560735848d365&type=1) | mixed | mixed | request | check upstream | [source](https://cstr.cn/16666.11.nbsdc.FoCuVyg1) |
| [cdw-stock-flow](https://zenodo.org/records/20592828) | model | model_simulation | public | check upstream | [source](https://zenodo.org/records/20121343) |
| [mmcdwaste](https://zenodo.org/records/17874659) | unspecified | unverified | request | restricted; check upstream | — |
| [nbs-antibiotic-residue-demo](https://www.nbsdc.cn/general/dataDetail?id=66607259195d266d328f4e81&type=1) | field | operational_reports | request | check upstream | [source](https://cstr.cn/16666.11.nbsdc.asCyeWY4) |
| [epa-rcra](https://rcrapublic.epa.gov/rcra-hwip/data-access/filter-datasets/details/9) | administrative | regulatory_records | portal | check portal terms | [source](https://usepa.github.io/hwip/data/downloads-help/) |
| [epa-emanifest](https://rcrapublic.epa.gov/rcra-public-export/?outputType=CSV) | administrative | regulatory_records | portal | check upstream | [source](https://www.epa.gov/e-manifest/frequent-questions-about-e-manifest) |
| [taiwan-hazardous-sludge-flow](https://data.moenv.gov.tw/dataset/detail/WR_P_192) | administrative | regulatory_records | portal | Taiwan government open data terms; check upstream | — |
| [medical-waste](https://zenodo.org/records/7709001) | experimental | lab_experiment | public | check upstream | [source](https://github.com/cnr-isti-silab/Medical-Waste-4.0-Dataset) |
| [etid](https://data.mendeley.com/datasets/bndsgcspbx/1) | mixed | mixed | public | check upstream | — |
| [global-ewaste](https://globalewaste.org/) | mixed | mixed | portal | check portal terms | — |
| [china-covid-medical](https://github.com/logiczhl/COVID-19-Medical-Waste-Dataset) | mixed | mixed | public | check upstream | [source](https://www.nature.com/articles/s41893-025-01550-8) |
| [aerialwaste](https://zenodo.org/records/12607190) | field | field_observation | public | CC BY-NC-ND 4.0; imagery terms | [source](https://github.com/rnt-pmi/AerialWaste) |
| [taco](https://github.com/pedropro/TACO) | field | field_observation | public | check upstream | [source](https://zenodo.org/records/3587843) |
| [uavvaste](https://github.com/PUTvision/UAVVaste) | field | field_observation | public | check upstream | [source](https://www.mdpi.com/2072-4292/13/5/965) |
| [hk-landfill-h2s](https://data.gov.hk/en-data/dataset/hk-epd-hsmdteam-h2s-monitoring) | field | operational_timeseries | portal | check upstream | [source](https://airsensor.pedia.epd.gov.hk/) |
| [hk-sentx-environment-monitoring](https://sentx-ema.com.hk/ema-reports.html) | field | operational_reports | portal | check upstream | [source](https://sentx-ema.com.hk/data_search_OM.php) |
| [la-illegal-dumping](https://catalog.data.gov/dataset/lasan-solid-resources-abandoned-waste-collection-activity) | administrative | regulatory_records | public | CC0 1.0 (Data.gov metadata) | [source](https://data.lacity.org/d/97ra-aqza) |
| [taizhou-field-optical](https://data.mendeley.com/datasets/353mxrnnjz/1) | mixed | mixed | public | CC BY 4.0 (new study materials; upstream image terms vary) | — |
| [macroplastics](https://doi.org/10.5061/dryad.8cz8w9gxb) | derived | model_simulation | public | check upstream | [source](https://www.nature.com/articles/s41586-024-07758-6) |
| [kiln-coprocess-lca](https://nbsdc.cn/general/dataDetail?id=67424119195d262b8b446a81&type=1) | mixed | mixed | portal | check portal terms | — |
| [oecd-plastic-flows](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ENV.EEI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_PW%40DF_PW&df%5Bvs%5D=1.0&lc=en) | derived | model_simulation | portal | check portal terms | — |
| [china-city-decarbon](https://zenodo.org/records/22045578) | derived | model_simulation | request | restricted; check upstream | — |
| [food-waste-lci](https://catalog.data.gov/dataset/food-waste-management-life-cycle-inventory-tool-v1-0-0) | model | model_simulation | portal | check portal terms | [source](https://doi.org/10.1016/j.dib.2024.111174) |
| [msw-lci](https://doi.org/10.1016/j.dib.2018.05.067) | model | model_simulation | public | check upstream | [source](https://www.research-collection.ethz.ch/entities/publication/60128b57-547b-4e1b-b705-898aa3ac8bc9) |
| [plastic-lci](https://doi.org/10.5281/zenodo.16728644) | model | model_simulation | public | CC BY 4.0 | — |
| [japan-wte-carbon](https://zenodo.org/records/21830688) | model | model_simulation | public | check upstream | — |
