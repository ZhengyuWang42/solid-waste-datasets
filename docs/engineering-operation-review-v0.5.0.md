# Engineering-operation data and file verification / 工程运行数据与文件核查

**Review date: 2026-12-30 · v0.5.0**

Scope: literature-linked full-scale/field engineering datasets, food-waste AD, actual collection, landfill monitoring, and equipment O&M. This is a source and file-evidence review, not an archive of third-party data. The catalog counts releases/source families, not individual tables, formats, papers, or repeated observations. Paper DOI denotes a verified related journal article, not an independent check of its current citation-index coverage.

## 1. New resources / 新增资源

| ID / upstream | Paper DOI or source | Engineering scope and release granularity | Verified data entry |
| --- | --- | --- | --- |
| [china-food-ad-7](https://github.com/yedeng-lab/Phylogeny-of-Methanogenic-Genes-in-Anaerobic-Digestion) | [The ISME Journal](https://doi.org/10.1093/ismejo/wrag083) | 7 actual Chinese food-waste AD plants, May–Sep 2022; typically every 14 days, minimum spacing 7 days; 128 samples (64 feed + 64 sludge) | `AD_Data/` file tree; companion [Zenodo archive](https://doi.org/10.5281/zenodo.18832853); 4 actual table bytes checked, see §3 |
| [europe-ad-80](https://link.springer.com/article/10.1186/s13068-024-02525-1) | [Biotechnology for Biofuels and Bioproducts](https://doi.org/10.1186/s13068-024-02525-1) | 80 full-scale reactors; Germany, Netherlands, Austria; operator-supplied volume, temperature, HRT, OLR, feedstocks, energy, methane and biogas plus field chemistry and microbiome; mixed feedstocks | Supplements 7 and 8 ZIP (metadata/analysis tables), 9 XLSX (sequence IDs); BioProject PRJNA1020035; files not independently retrieved |
| [lux-bel-ad-20](https://link.springer.com/article/10.1186/s13068-018-1195-8) | [Biotechnology for Biofuels](https://doi.org/10.1186/s13068-018-1195-8) | 20 actual reactors; monthly during one year; >250 samples reported, mixed feedstocks; pH, TS, VS, TIC, ammonium, VFA, 16S | Supplementary file 2, Table S1; not downloaded |
| [nbs-wet-ad](https://www.nbsdc.cn/general/dataDetail?id=67fb6512195d265448044b9e&type=1) | [CSTR](https://cstr.cn/16666.11.nbsdc.Qt5nmW6A) | Wet slurry AD, fertilizer extraction, anammox; engineering trials; capacity, period, interval unconfirmed | Root file directory, 49 files, listing 195.58 MB (abstract 52.6 MB); restricted |
| [nbs-food-demo](https://www.nbsdc.cn/general/dataDetail?id=67fb6518195d265448044bb0&type=1) | [CSTR](https://cstr.cn/16666.11.nbsdc.sLmUONDB) | Huai’an monitoring platform/history and four demonstration sites; biogas, collection amount, electricity and equipment-diagnosis materials; interval/columns unconfirmed | Historical XLSX and [companion engineering demonstration](https://www.nbsdc.cn/general/dataDetail?id=67fb6519195d265448044bb2&type=1) operation XLSX/PDF names verified; restricted |
| [quebec-landfill-cover](https://zenodo.org/records/10582140) | [Hydrological Processes](https://doi.org/10.1002/hyp.70119), [related article 1](https://doi.org/10.1080/10962247.2022.2126557), [related article 2](https://doi.org/10.1080/09593330.2022.2139635) | 3 large field cover plots / 4 lysimeters at Saint-Nicéphore landfill; hourly percolation Jun 2018–Oct 2022; daily meteorology Jul 2017–Dec 2022; soil sensors and hydraulic data | Zenodo 96.9 MB record; 2 visible MD5 values; no independent bytes |
| [nj-landfill-methane](https://doi.org/10.5061/dryad.ghx3ffc34) | [Environmental Science & Technology](https://doi.org/10.1021/acs.est.5c16757) | Active New Jersey landfill, 2.5 years of tower measurements; 30 s merged release, wind 30 s, radiation 1 min, temperature/pressure 5 min, boundary-layer height 1 h | Dryad current version, 5 files, 562.52 MB; login required, no download |
| [lithuania-truck-gps](https://data.gov.lt/datasets/2918/) | Lithuania official portal; no paper verified | Actual GPS data from four municipal/operator streams; encrypted registration ID, time and location. Monthly portal refresh does not establish sampling interval | Four CSV streams; API/JSON/JSONL/RDF representations are not separate datasets |
| [vilnius-waste-collection](https://data.gov.lt/datasets/3897/) | Lithuania official portal; no paper verified | Actual container collections, planned operations, bulky orders; collection/schedule since Jan 2023, bulky orders since late Oct 2023 | Three CSVs and alternate serializations; join via inventory number; actual versus scheduled not interchangeable |

Five journal-linked releases, two NBS source families and two administrative/operational portals are added. The AD study data are full-scale field samples rather than plant historian data. Quebec covers infiltration and leachate risk; New Jersey covers gas emission monitoring. Neither establishes slope displacement, settlement, or geotechnical failure labels. Portal metadata for collection does not itself establish GPS interval or sensor completeness.

## 2. NBS original file directories / 国家基础学科公共科学数据中心原始文件核查

Local-browser inspection of publisher pages was performed without signing in, following the user's instruction to skip authentication. A raw pH spreadsheet click returned **暂无权限，请先注册或登录**. No NBS raw bytes or independent file checksums were retrieved. The wet-AD nested directory did not finish loading; root names were visible. For the monitoring platform and demo, exposed file/directory names were inspected without retrieving the raw files. CC0 was displayed by the provider; this does not bypass access restrictions.

| Release | Exposed evidence | Open issues |
| --- | --- | --- |
| [2021YFC1910403-001 dry AD](https://www.nbsdc.cn/general/dataDetail?id=67fb650f195d265448044b96&type=1) | 60 files / 85.96 MB (abstract 76.50 MB); folder 006 基于自动化传感监测的干式厌氧发酵装备运行数据; `产沼气装置pH.xlsx`, `产沼气装置化学需氧量.xlsx`, `产沼气装置氨氮.xlsx`, `水解酸化装置溶解性化学需氧量.xlsx` | pH file access blocked; cadence, rows, engineering capacity and duplicate content not verified |
| [2021YFC1910403-005 wet AD](https://www.nbsdc.cn/general/dataDetail?id=67fb6512195d265448044b9e&type=1) | 49 files / 195.58 MB (abstract 52.6 MB); root directories 001高效湿式厌氧发酵技术数据, 002高效提取制肥技术数据, 003厌氧氨氧化脱氮技术数据, 004相关专利、论文和第三方评价分析报告; description DOCX | Nested listing timed out; no hash or interval |
| [2021YFC1910405-002 monitoring platform](https://www.nbsdc.cn/general/dataDetail?id=67fb6518195d265448044bb0&type=1) | 128 files / 106.95 MB (abstract 70 MB); `001淮安市智能监控管控平台各参数历史数据.xlsx`; software, parameter-display, reports and description document | Historical time range, equipment diagnostics/failure labels and cadence unknown |
| [2021YFC1910405-003 demonstration](https://www.nbsdc.cn/general/dataDetail?id=67fb6519195d265448044bb2&type=1) | 38 files / 192.6 MB (abstract 107 MB); Huai’an, Loudi, Guangfeng, Yushu directories; Huai’an `006 淮安示范工程运行数据.xlsx` and `006 淮安示范工程运行数据.pdf`; permits, acceptance, project evaluation and photos also listed; [CSTR](https://cstr.cn/16666.11.nbsdc.nNnUnW57) | Same-stem XLSX/PDF may be alternate representations; overlap with platform history unresolved. One catalog family, not two independent plant datasets; size/count of primary only |

All four belong to project **2021YFC1910400**. Different wet/dry processes are retained separately; platform/demonstration are grouped conservatively. Common project or same filename does not prove identical bytes. Compare hashes across releases after lawful retrieval; when files differ by formatting, compare normalized tables, timestamps and equipment/site keys before counting records. See [NBS file evidence](../data/nbs-file-audit.json) for exact observed names and collision keys.

## 3. File-level evidence and deduplication / 文件级证据与去重

| Source scope | Objects/checksums | Independent file verification |
| --- | ---: | --- |
| China seven-plant AD repository, pinned AD_Data tree excluding README/code | 476 Git blob SHA-1 digests | 4 retrieved table files |
| [AI4WASTE](https://github.com/AI4WASTE/Dataset) pinned vehicle CSV tree | 24 Git blob SHA-1 digests | 1 event CSV |
| [Quebec cover dataset](https://zenodo.org/records/10582140) visible checksum entries | 2 publisher MD5 values | 0 |
| **Total** | **502 file objects** | **5 independent SHA-256 digests** |

Zero identical digest groups were found within the compared algorithms. Git blob SHA-1 includes the object header; publisher MD5 is not comparable to Git SHA-1. SHA-256 was calculated independently for five retrieved files only after verifying their exact bytes against the pinned Git blob digests.

| Actual table inspected | Data rows (excluding header) | Columns (including IDs/time where applicable) |
| --- | ---: | ---: |
| AD_Data/Climatic_Factors.txt | 64 | 11 |
| AD_Data/Environmental_Factors.txt | 64 | 20 |
| AD_Data/Metagenome_Sample_List.txt | 64 | 3 |
| AD_Data/Performance_Indicators.txt | 64 | 6 |
| dataset_by_vehicle/102/collection_events.csv | 347 | 8 |

Full evidence: [digest manifest](../data/file-digest-audit-v0.5.0.json). No original datasets are redistributed. The manifest captures observed publisher digests and partial independent hashes, not proof of complete cross-format, sample-level or all-catalog deduplication. The source Git trees are pinned to reproducible commits/objects. Existing [hash audit utility](../scripts/audit_dataset_files.py) remains available for later downloads.

## 4. Existing resource enrichment and unresolved gaps / 已有资源与待补缺口

- [AI4WASTE](https://github.com/AI4WASTE/Dataset), [related data article](https://doi.org/10.3390/data11020038): 12,391 labeled collection events reported; 5-vehicle/25-day manually reviewed and 3-vehicle/8-day video-validated subsets, not assumed disjoint. Nominal sensor acquisition 500 ms, transmitted in 20 s batches; irregular intervals/loss possible. Real GPS, speed, radar, lift-arm acceleration and RFID, not independently verified fault or work-order labels.
- [SpectralWaste](https://zenodo.org/records/10880544): real conveyor prototype and waste materials that may clog/interfere with equipment (film, baskets, tape, filaments). Supports visual blockage-risk work; does not establish failure events, alarms, maintenance or remaining useful life.
- True equipment O&M remains a priority: matched time series for motor currents, vibration, temperature, hydraulic pressure, alarms, work orders, replacement and downtime for actual collection vehicles, sorting lines, AD mixers/pumps and WtE equipment are not evidenced by the newly reviewed releases.
- True landfill geotechnical safety remains a priority: synchronized settlement, inclinometer, pore pressure, rainfall and inspections from actual site monitoring; infiltration and gas studies are not a substitute.
- Deferred/excluded: [BIN-CT deposit](https://zenodo.org/records/12705629) exposed an article PDF rather than a confirmed dataset; [Beyond sorting](https://doi.org/10.1016/j.resconrec.2025.108570) data on request without confirmed file entry; Potenza DInSAR [article](https://doi.org/10.12760/01-2015-1-03) without verified raw ground monitoring files. Other route-optimization case studies and a full-scale AD high-frequency study without a confirmed public data file are not separately counted. Unverified provenance in a third-party long-history table is not taken as proof of actual operation.

## 5. Reproduction / 复核

Run `python scripts/build_catalog.py --check` and `python -m unittest discover -s scripts -p 'test_*.py' -v`. Catalog validation checks unique primary URLs/IDs/data DOIs, companion handling, scenario coverage, NBS directory evidence, and the v0.5.0 digest constraints. It does not authenticate external sources or redownload the datasets.
