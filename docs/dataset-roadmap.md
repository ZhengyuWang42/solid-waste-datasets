# Solid waste high-quality dataset roadmap / 固体废弃物高质量数据集建设路径

This is a **proposed, non-official** roadmap for this catalog, synthesized from public standards, guidance and documented research, rather than a claim that every dataset or AI-ready collection already exists.

本文件依据国内外公开标准、行业资料、数据资源与工程业务，提出固体废弃物高质量数据集建设建议。**这是本项目归纳的建议路径，不是官方发布的统一目录。** 技术分类用于唯一收录，业务场景用于跨类别检索，不等同于独立样本计数。

## 1. Roadmap / 建设路径

```mermaid
flowchart TD
  A[固体废弃物业务全链条 / Solid waste lifecycle]
  A --> B[源头与环卫收运]
  A --> C[智能分类与分选]
  A --> D[处理与安全处置]
  A --> E[资源化利用]
  A --> F[环境监测与监管]
  A --> G[低碳与综合运营]
  B --> B1[产生量、投放称重、清运、转运、保洁]
  C --> C1[RGB/NIR、输送带、分选质量、设备]
  D --> D1[焚烧DCS/CEMS、厌氧/堆肥、填埋安全]
  E --> E1[再生材料、灰渣、建筑与工业固废]
  F --> F1[危废联单、非法倾倒、污染物、恶臭]
  G --> G1[物质流、能耗、碳、成本、绩效]
  B1 --> H[标准化元数据与数据质量评估 / Data quality]
  C1 --> H
  D1 --> H
  E1 --> H
  F1 --> H
  G1 --> H
  H --> I[数据发布、版本与溯源 / FAIR-oriented release]
  I --> J[工程验证与AI应用反馈 / Application feedback]
```

The six roadmap areas are now the canonical business architecture in [business_scenarios.json](../data/business_scenarios.json): 55 mapped scenarios and 167 distinct resources (v0.7.0). The [technical taxonomy](../data/categories.json) retains 12 mutually exclusive catalog categories. Cross-area recommendations do not create new resource entries. See [coverage matrix](coverage-matrix.md) for scenario counts and [quality grades](data-quality-tiers.md) for engineering type and verification evidence.

六大板块正式统一为业务架构，与技术分类分离。源头与环卫收运、智能分类与分选、处理与安全处置、资源化利用、环境监测与监管、低碳与综合运营是跨类别检索入口。

## 2. Business scenarios and target data / 业务场景与目标数据

| Area / 板块 | Desired collections / 数据集建设方向 | Existing starting resources (not exhaustive) |
| --- | --- | --- |
| Source & sanitation collection / 源头与环卫收运 | Waste composition, household/community classification, RFID mass, bin fill, vehicle dispatch, cleaning and transfer, weighbridge receipts | [Community digital supervision](https://www.nbsdc.cn/general/dataDetail?id=66bca1e5195d262dd2a08c16&type=1), [Korean RFID](https://www.data.go.kr/data/15127528/fileData.do), [SweepNYC](https://data.cityofnewyork.us/d/c23c-uwsm), [AI4WASTE](https://github.com/AI4WASTE/Dataset) |
| Intelligent classification & sorting / 智能分类与分选 | Optical/NIR/hyperspectral, segmentation, contamination and purity, belt throughput, robotics, motor failure | [SpectralWaste](https://zenodo.org/records/10880544), [ZeroWaste](https://zenodo.org/records/6412647), [community equipment test](https://www.nbsdc.cn/general/dataDetail?id=675f82bb195d2602b17dabdf&type=1) |
| Treatment / 处理与安全处置 | Furnace DCS and CEMS alignment, pollutant emissions, heat value, feed characteristics, digestion, composting, landfill gas, leachate, settlement/slope/cover, alarms | [WtE focused review](wte-dcs-cems-review.md), [Muscatine SCADA](https://doi.org/10.25820/data.006715), [Lanzhou site control](https://www.nbsdc.cn/general/dataDetail?id=64edc5bbbb16e07753c33dc9&type=1), [Nanjing fly ash geotechnical data](https://data.mendeley.com/datasets/w9bytmcp6v/2) |
| Recovery / 资源化利用 | Recycled product quality, process yield, metallurgy, plastics, batteries, ash/leaching, recycled aggregates, construction and industrial residues | [Jiaxing characterization](https://www.nbsdc.cn/general/dataDetail?id=66606fc9195d266d328f4376&type=1), [demolition/recycled products](https://www.nbsdc.cn/general/dataDetail?id=6a96f68cf17560735848d365&type=1), [Zurich ash](https://doi.org/10.1016/j.dib.2020.106261) |
| Environment & regulation / 环境监测与监管 | Hazardous waste manifests, transfer chain, site imagery/verified locations, enforcement and cleanup, pollutant tracing, leachate PFAS and odor | [EPA e-Manifest](https://rcrapublic.epa.gov/rcra-public-export/?outputType=CSV), [Taizhou](https://data.mendeley.com/datasets/353mxrnnjz/1), [LA cleanup](https://catalog.data.gov/dataset/lasan-solid-resources-abandoned-waste-collection-activity), [leachate PFAS/greenhouse gas family](https://www.nbsdc.cn/general/dataDetail?id=69dbc189f175606608ebb481&type=1) |
| Low-carbon & integrated operations / 低碳与综合运营 | Material flow, capacity and load, per-tonne cost, energy, carbon and environmental lifecycle, O&M cost | [NYC facility flows](https://data.cityofnewyork.us/City-Government/DSNY-Disposal-Facilities-Used-by-Year/6r9j-qrwz/about_data), [200 MSWI facilities](https://www.nbsdc.cn/general/dataDetail?id=64edc8fcbb16e07753c357b0&type=1), [Japan facility survey](https://www.e-stat.go.jp/stat-search/files?cycle=7&layout=datalist&tclass1=000001245404&tclass2=000001245405&toukei=00650101&tstat=000001245431) |

**Priority research gaps / 优先建设缺口:** Full-scale, synchronised operation and maintenance/failure logs; transfer-station minute/hourly weighbridge data; continuous gas/settlement/slope alarms; high-frequency AD operational data; plant-level product quality and mass/energy balance. Existing acceptance tests, inventories, field samples or management reports are useful proxies but are not substitutes for the corresponding continuous telemetry.

### v0.7.0 construction framework / 六大板块建设方向

| 板块 | 建设方向（各项可对应多个业务场景） | 优先缺口 |
| --- | --- | --- |
| 源头与环卫收运 | 垃圾产生量与组分；分类投放与智能称重；满溢监测；车辆定位/调度；中转站重量与车次；道路保洁及履约 | P1 逐车作业与磅单、收运-转运联动 |
| 智能分类与分选 | RGB/NIR/高光谱识别；工业输送带检测；多模态机器人抓取；分选纯度与杂质；分选设备状态与运维；特殊废物分选 | P0 产线工况、质量、产率及故障联合时序 |
| 处理与安全处置 | 焚烧DCS/CEMS；炉况/热值与排放；厨余厌氧与堆肥；填埋气与渗滤液；岩土安全、覆盖与沉降；设备运维；安全报警 | P0 独立厨余高频DCS、设备故障数据、连续填埋岩土监测 |
| 资源化利用 | 废塑料；电子废物及动力电池；炉渣与飞灰；建筑固废；工业固废；有价金属回收；再生产品质量及产率 | P1 全流程物质能量平衡与产品质量联动 |
| 环境监测与监管 | 非法倾倒遥感；固废现场核查；危废联单；新污染物；恶臭及场界；多介质溯源；风险预警 | P1 中国大陆逐笔联单、恶臭与工况/气象历史联动 |
| 低碳与综合运营 | 物质流；生命周期评价；能耗与排放；设施产能；吨处理成本；运营绩效 | P1 同厂、同周期跨业务指标关联 |

**建设实施流程 / Implementation:** 场景与需求定义 → 数据源及采集单元确认 → 数据标准化、清洗与关联 → 工程类型及核查证据标记 → 质量评价和版本去重 → 授权共享与AI应用反馈。按 [data-quality-tiers.md](data-quality-tiers.md) 区分工程类型 E 与核查证据 V；按 [coverage-matrix.md](coverage-matrix.md) 识别每个具体目标的直接匹配、参考数据与未闭合缺口。新增入口包括分选设施输入输出质量、转运日收运量与车次、填埋场场界 H₂S、InSAR 形变与工程安全监测报告；不得将其误写成原始连续 DCS/SCADA。

## 3. Chinese public references / 国内参考文件

| Document | Role in this roadmap | Official source |
| --- | --- | --- |
| 城镇环卫收运数字化信息系统建设与运维规范 DB3307/T 143—2025 | 环卫收运数字化架构、基础数据、业务系统与运维；参考第5章总体架构 | [PDF](https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web3582/site/attach/0/46a37eb7d6514a94a2d8fd376acf065d.pdf) |
| 固体废物信息化管理通则（2024年版） | 固废产生、贮存、转移、利用处置的信息管理 | [生态环境部固管中心](https://www.meescc.cn/zhxx/tzgg/202407/t20240705_1080942.shtml) |
| 城市环境卫生基础数据 DB4401/T 250—2024 | 城市环卫基础数据组织 | [国家标准信息公共服务平台](https://std.samr.gov.cn/db/search/stdDBDetailed?id=14C7AFCBB5B45389E06397BE0A0A3D7D) |
| 社区厨余垃圾收运数据智能采集规范 DB4401/T 249—2024 | 智能采集、称重与清运数据 | [国家标准信息公共服务平台](https://std.samr.gov.cn/db/search/stdDBDetailed?id=14C7AFCBB5B35389E06397BE0A0A3D7D) |
| 固体废物分类与代码目录、固体废物污染环境防治信息发布指南 | 分类、代码及公开信息框架 | [生态环境部](https://www.mee.gov.cn/ywgz/gtfwyhxpgl/gtfw/202404/t20240403_1070030.shtml) |
| “无废城市”建设项目指导目录（2025年） | 业务场景和工程建设项目参考，不是公开数据集目录 | [生态环境部固管中心](https://www.meescc.cn/zhxx/tzgg/202412/t20241216_1098647.shtml) |
| 上海市生活垃圾智慧收运线路建设工作指引（2025版试行） | 收运线路、智能称重、作业监督；公开报道，非完整标准原文 | [上海市政府报道](https://www.shanghai.gov.cn/nw31406/20251209/bab92ca65cb14287b9721aca7f06e7a0.html) |
| 江苏省固体废物AI应用研究专题研讨会（2026年） | 遥感、电子标签、非现场监管等高质量数据集建设方向；会议报道，非正式目录 | [江苏省生态环境厅](https://sthjt.jiangsu.gov.cn/art/2026/10/26/art_84029_11848047.html) |
| 固定污染源“一套数”建设有关成果 | 跨监管系统数据标准化与统一要素思路；报道 | [生态环境部信息中心](https://www.eicmee.cn/zxdt/202612/t20261201_1188021.html) |
| 智慧环卫数字化平台建设探讨 | 上海环境卫生工程设计院报告，运营与监管平台参考；行业报道 | [报告介绍](https://www.solidwaste.com.cn/news/359162.html) |
| 高质量数据集建设有关政策 | 场景牵引、供需对接、质量反馈参考 | [国家数据局](https://www.nda.gov.cn/sjj/zwgk/zcfb/0608/20260608172117399715004_pc.html) |

## 4. International references / 国际参考

| Reference | Application | Source |
| --- | --- | --- |
| UN-Habitat Waste Wise Cities Tool (WaCT) | Household waste survey, collection, recovery chain and controlled facility assessment; field data collection methodology, not a ready-made training corpus | [Publication](https://unhabitat.org/knowledge/publications/waste-wise-cities-tool) · [PDF](https://unhabitat.org/sites/default/files/2021-10/Waste%20wise%20cities%20tool%20-%20EN%2013.pdf) |
| US EPA RCRA electronic manifest system | Waste shipment, transporter, receiving facility, waste code and manifest linkage, disclosure rules | [EPA e-Manifest](https://www.epa.gov/e-manifest/learn-about-hazardous-waste-electronic-manifest-system-e-manifest) |
| Japan General Waste Treatment Survey | Facility-level annual infrastructure and treatment capacity data | [e-Stat facility tables](https://www.e-stat.go.jp/stat-search/files?cycle=7&layout=datalist&tclass1=000001245404&tclass2=000001245405&toukei=00650101&tstat=000001245431) |
| World Bank What a Waste | Cross-country waste indicators, urban waste survey and comparisons | [Global Database](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) |

## 5. Dataset quality and publication / 数据质量及发布

1. **Define the application and unit of observation / 确定业务与观测单元:** facility, furnace, vehicle, community, reporting event, image, specimen, sample location or simulation condition.
2. **Separate types / 识别数据类型:** operational time series, operational reports, field observations, regulatory records, engineering trials, laboratory experiments, model/simulation, compiled or mixed data. Preserve source provenance separately.
3. **Document measurement / 记录采集条件:** timestamps/time zone, acquisition interval vs released/averaged frequency vs reporting cadence, operating period, equipment/scale, field definitions and units, sample/variable counts, quality flags, missing values.
4. **Link evidence / 证据可追溯:** original source, dataset DOI/CSTR distinct from paper DOI, access route, license, version and data dictionary.
5. **Avoid double-counting / 关联与去重:** map provider IDs, project/campaign and overlapping time/site spans; compare actual file hashes and normalized record keys after legitimate retrieval. Same project does not imply equal files or independent samples. See [file audit](deduplication-v0.4.0.md).
6. **Release and validate / 发布与验证:** machine-readable catalog, examples and reproducible validation; evaluation using the intended data type and application. Unknown metadata stays null; do not invent granularity.

### v0.5.0 engineering priorities / 工程数据补充重点

- [Real full-scale food-waste AD](https://github.com/yedeng-lab/Phylogeny-of-Methanogenic-Genes-in-Anaerobic-Digestion): pair operational factors with microbial and gas-performance observations; do not treat sample-event tables as continuous DCS.
- [Actual collection events](https://data.gov.lt/datasets/3897/) and [vehicle GPS](https://data.gov.lt/datasets/2918/): align asset and event keys, actual versus scheduled service and sensor timestamps.
- [Landfill cover monitoring](https://zenodo.org/records/10582140): pair infiltration and meteorology; settlement, slope and pore-pressure instrumentation remain gaps.
- [Food-waste monitoring platform](https://www.nbsdc.cn/general/dataDetail?id=67fb6518195d265448044bb0&type=1): seek historian, equipment identifiers, alarm/failure and maintenance logs, not just software screenshots. Access restricted; failure labels not verified. See [verification review](engineering-operation-review-v0.5.0.md).


### v0.6.0 targeted gaps / 专项工程数据缺口

- Predictive maintenance: connect real equipment state/fault observations to maintenance work orders and lifetime; [ecoTrace](https://zenodo.org/records/23414472) provides minute telemetry and a real sensor-firmware fault but is household scale. [UK incidents](https://data.mendeley.com/datasets/znffspfdbk/1) provide incident interpretations, not raw sensor traces.
- AD: [Muscatine](https://doi.org/10.25820/data.006715) is full-scale municipal co-digestion (minute SCADA, not a dedicated food-waste facility). Dedicated second-level food-waste historian remains a priority gap.
- Landfill safety: combine settlement surveys, internal moisture/ERT, cover drainage, leachate and pore pressure, e.g. [Chemung annual report](https://extapps.dec.ny.gov/fs/projects/SWMF/Annual%20Reports_Solid%20Waste%20Management%20Facility/Annual%20Reports_by%20Activity%20Type/Landfill/Landfill%20Annual%20Reports%20-%202024/R8/08D04_Chemung_County_Area_3_cdd_R8_2024.2025-02-28.AR.pdf), [Wieringermeer cover trial](https://doi.org/10.4121/1900C71A-9980-4848-81BB-6815E4478B2C) and [ERT measurements](https://doi.org/10.4121/3D08EE40-04F3-4B8F-94C1-018090AD2A09); ensure monitoring point IDs and survey baselines. Continuous pore-pressure/displacement plus failure annotation is still an identified gap.
- [v0.6.0 review](engineering-operation-review-v0.6.0.md): evidence, file-family decisions and pending literature.

### v0.7.0 priority review / 优先场景核查

- [P0/P1 review and candidate decisions](engineering-operation-review-v0.7.0.md).
- [Business coverage matrix](coverage-matrix.md) · [CSV](../data/coverage-matrix.csv) · [JSON](../data/coverage-matrix.json).
- [Data quality grades](data-quality-tiers.md): independent engineering data type, verification evidence and metadata documentation.
