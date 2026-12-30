# Solid Waste Datasets · 固体废弃物数据集

![Catalog](https://img.shields.io/badge/catalog-138%20entries-blue)

**Language**: [English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

[CSV](data/datasets.csv) | [JSON](data/datasets.json) | [高质量数据集建设路径](docs/dataset-roadmap.md) | [关联资源与文件级去重核查](docs/deduplication-v0.4.0.md) | [贡献指南](CONTRIBUTING.md) | [来源核查](docs/source-review.md)

面向固体废弃物科研、工程应用与人工智能的公开数据资源索引，覆盖环卫收运、智能分选、处理处置、资源化利用及环境评价全链条。

**v0.4.0 · 更新日期: 2026-12-30 · 138 项数据资源 · 12 个技术类别 · 40 个业务场景.**

## 分类目录

- [按任务快速选数据](#quick-start)
- [固废产生量、组分与清单](#stats) (11)
- [环卫收集、运输与调度](#collection) (10)
- [固废识别与智能分选](#sorting) (14)
- [垃圾焚烧与能源化](#wte) (27)
- [有机固废、厌氧消化与堆肥](#organic) (11)
- [填埋、渗滤液与填埋场资源化](#landfill) (16)
- [资源回收与再生利用工艺](#recycling) (8)
- [灰渣、炉渣与工业固废](#residue) (13)
- [建筑与拆除垃圾](#construction) (8)
- [危险废物、医疗废物与电子废物](#hazard) (7)
- [环境监测与垃圾堆放识别](#environment) (6)
- [生命周期评价、物质流与碳排放](#lca) (7)
- [相关资源](#related)
- [使用与贡献](#contribute)

<a id="data-types"></a>
## 数据类型与访问方式

- **数据类型**: 真实工程运行时序 / 传感记录 / 工程运行报表 / 台账 / 现场采样 / 实测 / 监管业务 / 行政记录 / 实验室实验 / 工程 / 中试试验 / 模型 / 仿真 / 推算清单 / 整理汇编 / 衍生数据 / 混合数据 / 类型待核实.
- **数据来源**: 现场实测 / 监管/官方统计 / 实验/工程试验 / 混合来源 / 推算/汇编 / 模型/清单 / 采集来源待确认.
- **访问方式**: 公开数据入口 / 数据平台 / 需申请.
- **许可 / 格式**: [CSV](data/datasets.csv) / [JSON](data/datasets.json). 受限文件须向数据提供方申请。
- **[采样与工程元数据](docs/data-dictionary.md)**: JSON/CSV 区分原始采集、发布数据间隔及报告周期，提供采样时间跨度、工程规模、变量/记录数量、数据集及论文 DOI、关联发布系列等字段；未知值留空。报表频率不是传感器采样频率。

<a id="quick-start"></a>
## 按任务快速选数据

覆盖源头与收运、处理处置、资源化利用、环境监测与监管、系统评价与低碳转型五个板块。每项资源在技术分类中仅收录一次，跨场景推荐不重复计数。
[按任务快速选数据 (JSON)](data/business_scenarios.json)

### 源头与收运

| 业务场景 | 推荐数据集 |
| --- | --- |
| 垃圾产生量预测与规划 | [纽约环卫月度清运量](https://data.cityofnewyork.us/d/ebb7-mvp5) · [OECD 城市垃圾产生和处理](https://www.oecd.org/en/data/indicators/municipal-waste.html) · [英格兰废物设施年度申报数据](https://www.gov.uk/guidance/how-to-access-waste-management-data-for-england) · [全球固废数据库](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) · [中国337城市工业固废清单](https://doi.org/10.6084/m9.figshare.28504682) · [中国城市COVID-19医疗废物数据](https://github.com/logiczhl/COVID-19-Medical-Waste-Dataset) · [社区生活垃圾产量、组分、投放行为与物质流调查系列](https://www.nbsdc.cn/general/dataDetail?id=675f82ac195d2602b17dabb7&type=1) (需申请) · [拉萨市城市垃圾理化特性分析](https://www.nbsdc.cn/general/dataDetail?id=64edc5ccbb16e07753c33e5c&type=1) (需申请) · [韩国RFID厨余垃圾日级称重](https://www.data.go.kr/data/15127528/fileData.do) |
| 垃圾组分与热物性分析 | [美国填埋废物组分数据（v1）](https://catalog.data.gov/dataset/landfilled-waste-composition-dataset-version-1) · [纽约2023垃圾成分调查](https://data.cityofnewyork.us/dataset/DSNY-Waste-Characterization-2023-Main-Sort-Results/bpea-2i5q) · [垃圾热物性及组成文献数据库](https://zenodo.org/records/18928774) · [全球固废数据库](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) · [社区生活垃圾产量、组分、投放行为与物质流调查系列](https://www.nbsdc.cn/general/dataDetail?id=675f82ac195d2602b17dabb7&type=1) (需申请) · [拉萨市城市垃圾理化特性分析](https://www.nbsdc.cn/general/dataDetail?id=64edc5ccbb16e07753c33e5c&type=1) (需申请) · [嘉兴垃圾理化与焚烧重金属实测系列](https://www.nbsdc.cn/general/dataDetail?id=66606fc9195d266d328f4376&type=1) (需申请) |
| 垃圾桶满溢预测与清运需求 | [葡萄牙垃圾桶满溢传感器数据](https://zenodo.org/records/14988663) · [街景垃圾容器巡检数据](https://streetview-waste.di.ubi.pt/) (需申请) · [蒙得维的亚收运路径基准](https://data.mendeley.com/datasets/d2pw5j592y/1) · [澳大利亚Eurobodalla智能垃圾桶历史传感器数据](https://eurobodalla.opendatasoft.com/explore/assets/bin-sensors-ubidots-historical/) · [生活垃圾分类数字化监管平台数据](https://www.nbsdc.cn/general/dataDetail?id=66bca1e5195d262dd2a08c16&type=1) (需申请) |
| 环卫车辆调度与收运事件识别 | [环卫车辆多传感器收运事件](https://github.com/AI4WASTE/Dataset) · [街景垃圾容器巡检数据](https://streetview-waste.di.ubi.pt/) (需申请) · [蒙得维的亚收运路径基准](https://data.mendeley.com/datasets/d2pw5j592y/1) · [纽约DSNY道路清扫作业](https://data.cityofnewyork.us/d/c23c-uwsm) |
| 工业输送带目标检测与分割 | [工业垃圾分选视觉基准](https://zenodo.org/records/6412647) · [工业回收分选厂图像数据](https://github.com/AIRI-Institute/WaRP) · [密集工业分选检测数据](https://github.com/sarainacio/SortWaste) · [真实分选厂RGB与高光谱数据](https://zenodo.org/records/10880544) · [WS2工业垃圾分选分割](https://zenodo.org/records/14793518) · [废弃电器电子设备RGB图像与粒子质量](https://doi.org/10.48328/tudatalib-1743) · [ThermalRGBTrash热红外与RGB垃圾图像](https://doi.org/10.5281/zenodo.20256622) · [混合可回收物输送带图像](https://zenodo.org/records/10972941) |
| 垃圾分类与光谱材质识别 | [真实分选厂RGB与高光谱数据](https://zenodo.org/records/10880544) · [真实填埋场垃圾图像分类](https://doi.org/10.24432/C5SS4G) · [WS2工业垃圾分选分割](https://zenodo.org/records/14793518) · [经典六类垃圾图像分类](https://github.com/garythung/trashnet) · [大件垃圾多光谱分类](https://zenodo.org/records/14616139) · [塑料与基底混合光谱库](https://zenodo.org/records/14419753) · [原生聚合物板材高光谱](https://zenodo.org/records/18641968) · [ThermalRGBTrash热红外与RGB垃圾图像](https://doi.org/10.5281/zenodo.20256622) · [社区生活垃圾分类图像数据集](https://www.nbsdc.cn/general/dataDetail?id=66bca1e3195d262dd2a08c10&type=1) (需申请) |
| 设施物料流及处理能力规划 | [美国填埋场与填埋气项目清单](https://www.epa.gov/lmop/landfill-technical-data) · [美国填埋废物组分数据（v1）](https://catalog.data.gov/dataset/landfilled-waste-composition-dataset-version-1) · [台湾焚烧厂月度运行报告](https://data.gov.tw/dataset/6366) · [英格兰废物设施年度申报数据](https://www.gov.uk/guidance/how-to-access-waste-management-data-for-england) · [全球尾矿库信息平台](https://tailing.grida.no/) · [全球固废数据库](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) · [纽约垃圾处置设施物质流与费用系列](https://data.cityofnewyork.us/City-Government/DSNY-Disposal-Facilities-Used-by-Year/6r9j-qrwz/about_data) · [日本一般废弃物处理设施年度调查](https://www.e-stat.go.jp/stat-search/files?cycle=7&layout=datalist&tclass1=000001245404&tclass2=000001245405&toukei=00650101&tstat=000001245431) · [中国200座生活垃圾焚烧厂基础信息及运行数据](https://www.nbsdc.cn/general/dataDetail?id=64edc8fcbb16e07753c357b0&type=1) (需申请) |
| 源头分类、智能称重与投放溯源 | [生活垃圾分类数字化监管平台数据](https://www.nbsdc.cn/general/dataDetail?id=66bca1e5195d262dd2a08c16&type=1) (需申请) · [社区生活垃圾产量、组分、投放行为与物质流调查系列](https://www.nbsdc.cn/general/dataDetail?id=675f82ac195d2602b17dabb7&type=1) (需申请) · [韩国RFID厨余垃圾日级称重](https://www.data.go.kr/data/15127528/fileData.do) · [纽约环卫月度清运量](https://data.cityofnewyork.us/d/ebb7-mvp5) |
| 道路保洁与环卫作业覆盖 | [纽约DSNY道路清扫作业](https://data.cityofnewyork.us/d/c23c-uwsm) · [洛杉矶非法倾倒及废物清理工单](https://catalog.data.gov/dataset/lasan-solid-resources-abandoned-waste-collection-activity) · [环卫车辆多传感器收运事件](https://github.com/AI4WASTE/Dataset) |
| 转运站物质流与下游处置物流 | [纽约垃圾处置设施物质流与费用系列](https://data.cityofnewyork.us/City-Government/DSNY-Disposal-Facilities-Used-by-Year/6r9j-qrwz/about_data) · [英格兰废物设施年度申报数据](https://www.gov.uk/guidance/how-to-access-waste-management-data-for-england) · [日本一般废弃物处理设施年度调查](https://www.e-stat.go.jp/stat-search/files?cycle=7&layout=datalist&tclass1=000001245404&tclass2=000001245405&toukei=00650101&tstat=000001245431) · [社区生活垃圾产量、组分、投放行为与物质流调查系列](https://www.nbsdc.cn/general/dataDetail?id=675f82ac195d2602b17dabb7&type=1) (需申请) |

### 处理处置

| 业务场景 | 推荐数据集 |
| --- | --- |
| 焚烧炉过程建模与运行优化 | [浙江大学炉排炉与循环流化床焚烧DCS](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) · [北京鲁家山垃圾焚烧运行数据](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) · [北京鲁家山数字孪生系统数据](https://www.nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799cb&type=1) · [北京高安屯CO排放建模数据](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) · [北京高安屯烟气含氧量数据](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) · [北京高安屯炉膛温度建模数据](https://www.nbsdc.cn/general/dataDetail?id=69a705ad195d2650b5d799c3&type=1) · [北京高安屯二氧化碳排放浓度数据](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) · [火电与生活垃圾焚烧烟气在线监测数据](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) · [1000 t/d有机固废流化床示范试运行数据](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) · [废墨粉与污泥流化床烟气数据](https://zenodo.org/records/19817367) |
| 烟气污染物与二噁英分析 | [北京鲁家山烟气污染物检测数据](https://www.nbsdc.cn/general/dataDetail?id=69a705b2195d2650b5d799cf&type=1) · [北京高安屯CO排放建模数据](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) · [北京高安屯烟气含氧量数据](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) · [北京高安屯二氧化碳排放浓度数据](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) · [赣州中国恩菲3号炉烟气排放数据库](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd0bb16e07b0603a824&type=1) · [火电与生活垃圾焚烧烟气在线监测数据](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) · [全国生活垃圾焚烧自动监测公开平台](https://xxgk.envsc.cn/) · [台湾焚烧厂烟气排放监测](https://data.gov.tw/dataset/6368) · [加拿大大温哥华垃圾焚烧厂CEMS排放](https://metrovancouver.org/services/solid-waste/reports-and-operational-certificate) · [英国Beddington焚烧厂排放监测报告](https://www.beddingtonerf.info/emissions-archive.html) · [爱尔兰都柏林焚烧厂DCS/CEMS临时公开数据](https://dublinwastetoenergy.ie/emissions-data/) · [嘉兴嘉源康恒炉排炉HCl/HF实测](https://www.nbsdc.cn/general/dataDetail?id=66606fca195d266d328f437e&type=1) · [危废回转窑中试二噁英实验](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) · [废墨粉与污泥流化床烟气数据](https://zenodo.org/records/19817367) |
| 焚烧发电效率与设施对标 | [浙江大学炉排炉与循环流化床焚烧DCS](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) · [北京鲁家山垃圾焚烧运行数据](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) · [三河与嘉兴焚烧示范工程稳定运行报表](https://www.nbsdc.cn/general/dataDetail?id=66606fd0195d266d328f4395&type=1) · [1000 t/d有机固废流化床示范试运行数据](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) · [吴江垃圾焚烧发电扩建工程锅炉汽机性能试验](https://www.nbsdc.cn/general/dataDetail?id=64edc8e1bb16e07753c356e4&type=1) · [台湾焚烧厂月度运行报告](https://data.gov.tw/dataset/6366) · [中国876座焚烧厂资源与污染清单](https://doi.org/10.6084/m9.figshare.30119083) · [中国焚烧效率与能源优化研究数据](https://doi.org/10.6084/m9.figshare.30801542) · [中国200座生活垃圾焚烧厂基础信息及运行数据](https://www.nbsdc.cn/general/dataDetail?id=64edc8fcbb16e07753c357b0&type=1) (需申请) · [日本一般废弃物处理设施年度调查](https://www.e-stat.go.jp/stat-search/files?cycle=7&layout=datalist&tclass1=000001245404&tclass2=000001245405&toukei=00650101&tstat=000001245431) · [嘉兴垃圾理化与焚烧重金属实测系列](https://www.nbsdc.cn/general/dataDetail?id=66606fc9195d266d328f4376&type=1) (需申请) |
| DCS/CEMS关联建模与软测量 | [浙江大学炉排炉与循环流化床焚烧DCS](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) · [北京鲁家山垃圾焚烧运行数据](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) · [北京鲁家山烟气污染物检测数据](https://www.nbsdc.cn/general/dataDetail?id=69a705b2195d2650b5d799cf&type=1) · [北京鲁家山数字孪生系统数据](https://www.nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799cb&type=1) · [北京高安屯CO排放建模数据](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) · [北京高安屯烟气含氧量数据](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) · [北京高安屯炉膛温度建模数据](https://www.nbsdc.cn/general/dataDetail?id=69a705ad195d2650b5d799c3&type=1) · [北京高安屯二氧化碳排放浓度数据](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) · [火电与生活垃圾焚烧烟气在线监测数据](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) |
| 协同焚烧与示范工程运行试验 | [600 t/d炉排炉有机固废协同焚烧试验](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd2bb16e07b0603a834&type=1) · [源头分类工业有机固废协同焚烧实测](https://www.nbsdc.cn/general/dataDetail?id=66606fd7195d266d328f43b5&type=1) · [1000 t/d有机固废流化床示范试运行数据](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) · [三河与嘉兴焚烧示范工程稳定运行报表](https://www.nbsdc.cn/general/dataDetail?id=66606fd0195d266d328f4395&type=1) · [吴江垃圾焚烧发电扩建工程锅炉汽机性能试验](https://www.nbsdc.cn/general/dataDetail?id=64edc8e1bb16e07753c356e4&type=1) · [嘉兴嘉源康恒炉排炉HCl/HF实测](https://www.nbsdc.cn/general/dataDetail?id=66606fca195d266d328f437e&type=1) |
| 厌氧消化与产气预测 | [农场沼气装置过程及气象监测](https://data.mendeley.com/datasets/gk3f363sfg/1) · [美国Muscatine全规模协同厌氧消化](https://doi.org/10.25820/data.006715) · [餐厨垃圾与污泥协同消化实验数据](https://zenodo.org/records/21079219) · [农业废弃物中试厌氧消化](https://zenodo.org/records/15691684) · [废酵母生物质厌氧消化](https://zenodo.org/records/3461520) · [厨余垃圾有机固渣高效干式厌氧发酵技术研发](https://www.nbsdc.cn/general/dataDetail?id=67fb650f195d265448044b96&type=1) (需申请) |
| 堆肥过程及产品质量 | [生物炭鸡粪堆肥工艺数据](https://zenodo.org/records/4763775) · [北海地区119份堆肥性质](https://zenodo.org/records/17660929) · [家庭堆肥生物塑料观察数据](https://zenodo.org/records/4058568) · [法国工业规模堆肥监测试验](https://entrepot.recherche.data.gouv.fr/dataverse/full_scale_composting) |
| 渗滤液产量、处理与渗漏 | [异常升温填埋场渗滤液](https://catalog.data.gov/dataset/dataset-of-leachate-parameters-from-an-elevated-temperature-landfill) · [填埋场一级与二级渗滤液PFAS](https://catalog.data.gov/dataset/pfas-in-primary-and-secondary-leachate) · [填埋气冷凝液及其他水相PFAS](https://catalog.data.gov/dataset/gas-condensate-and-aqueous-liquids-data) · [俄亥俄州填埋场渗滤液量及面积](https://data.mendeley.com/datasets/rmn843c3bk/4) · [垃圾渗滤液中试SBR长期硝化数据](https://data.mendeley.com/datasets/269yr8p4ch/2) · [渗滤液两级吹脱氨回收](https://data.mendeley.com/datasets/nr56kpzz4s/1) · [填埋场渗滤液渗漏稳定同位素数据库](https://data.mendeley.com/datasets/bmf3snst4p/1) · [中国生活垃圾渗滤液新污染物与温室气体研究系列](https://www.nbsdc.cn/general/dataDetail?id=69dbc189f175606608ebb481&type=1) (需申请) · [兰州黄土区生活垃圾填埋场衍生污染物场内控制](https://www.nbsdc.cn/general/dataDetail?id=64edc5bbbb16e07753c33dc9&type=1) (需申请) |
| 填埋气与甲烷监测 | [美国填埋场与填埋气项目清单](https://www.epa.gov/lmop/landfill-technical-data) · [异常升温填埋场填埋气特征](https://catalog.data.gov/dataset/elevated-temperature-landfill-gas-characteristics) · [美国填埋场甲烷羽流与排放估计](https://zenodo.org/records/10642570) · [全球固废甲烷超级排放源](https://zenodo.org/records/13643544) · [全球填埋场GHGSat羽流观测](https://zenodo.org/records/16641834) · [兰州黄土区生活垃圾填埋场衍生污染物场内控制](https://www.nbsdc.cn/general/dataDetail?id=64edc5bbbb16e07753c33dc9&type=1) (需申请) · [中国生活垃圾渗滤液新污染物与温室气体研究系列](https://www.nbsdc.cn/general/dataDetail?id=69dbc189f175606608ebb481&type=1) (需申请) |
| 填埋场开采与区域资源化评估 | [美国填埋场与填埋气项目清单](https://www.epa.gov/lmop/landfill-technical-data) · [中国填埋场开采资源化策略数据](https://zenodo.org/records/17068980) |
| 填埋场异常升温诊断 | [异常升温填埋场渗滤液](https://catalog.data.gov/dataset/dataset-of-leachate-parameters-from-an-elevated-temperature-landfill) · [异常升温填埋场填埋气特征](https://catalog.data.gov/dataset/elevated-temperature-landfill-gas-characteristics) |
| 设施设备性能、运行维护与故障指标 | [社区垃圾分类与清洁收集装备试验](https://www.nbsdc.cn/general/dataDetail?id=675f82bb195d2602b17dabdf&type=1) (需申请) · [吴江垃圾焚烧发电扩建工程锅炉汽机性能试验](https://www.nbsdc.cn/general/dataDetail?id=64edc8e1bb16e07753c356e4&type=1) · [台湾焚烧厂月度运行报告](https://data.gov.tw/dataset/6366) · [抗生素菌渣无害化处理与资源化利用示范工程](https://www.nbsdc.cn/general/dataDetail?id=66607259195d266d328f4e81&type=1) (需申请) |
| 填埋场岩土安全、渗透与覆盖层监测 | [南京固化飞灰填埋场岩土与化学特性](https://data.mendeley.com/datasets/w9bytmcp6v/2) · [巴西建筑拆除垃圾填埋场岩土工程数据](https://data.mendeley.com/datasets/j2pprx5w8d/1) · [兰州黄土区生活垃圾填埋场衍生污染物场内控制](https://www.nbsdc.cn/general/dataDetail?id=64edc5bbbb16e07753c33dc9&type=1) (需申请) · [全球尾矿库信息平台](https://tailing.grida.no/) · [异常升温填埋场渗滤液](https://catalog.data.gov/dataset/dataset-of-leachate-parameters-from-an-elevated-temperature-landfill) |
| 焚烧进料品质与协同处置特性 | [嘉兴垃圾理化与焚烧重金属实测系列](https://www.nbsdc.cn/general/dataDetail?id=66606fc9195d266d328f4376&type=1) (需申请) · [源头分类工业有机固废协同焚烧实测](https://www.nbsdc.cn/general/dataDetail?id=66606fd7195d266d328f43b5&type=1) · [600 t/d炉排炉有机固废协同焚烧试验](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd2bb16e07b0603a834&type=1) · [垃圾热物性及组成文献数据库](https://zenodo.org/records/18928774) |

### 资源化利用

| 业务场景 | 推荐数据集 |
| --- | --- |
| 废塑料回收与流向分析 | [美国PET回收物质流与分选核算](https://catalog.data.gov/dataset/recycling-of-plastics-in-the-united-states-data-for-pet-flows-for-material-flow-analysis-a) · [OECD 塑料废物流估算](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ENV.EEI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_PW%40DF_PW&df%5Bvs%5D=1.0&lc=en) · [塑料废物处理生命周期清单](https://doi.org/10.5281/zenodo.16728644) |
| 热解产率、动力学与工艺优化 | [混合废塑料催化热解实验](https://data.mendeley.com/datasets/zjkmpf5hfz/3) · [木材与聚乙烯协同加氢热解](https://data.mendeley.com/datasets/6xb48vg9rb/1) · [污泥热解动力学与燃料产物](https://data.mendeley.com/datasets/r4tb4nbsbc/1) · [生物质与塑料共热解产油数据](https://data.mendeley.com/datasets/46935ny6vz/2) |
| 废电池与关键资源回收 | [瑞士生活垃圾焚烧底渣长期监测](https://doi.org/10.1016/j.dib.2020.106261) · [波兰南部垃圾焚烧飞灰关键元素](https://github.com/MonikaChu/CriticalElementsFlyAshMSWI_SouthernPoland) · [废锂离子电池黑粉表征](https://zenodo.org/records/14918160) · [回收18650电池性能表征](https://zenodo.org/records/14878726) · [FUTURAM灰渣及污泥组分](https://doi.org/10.5281/zenodo.20340605) · [产品钕资源循环及物质流参数](https://zenodo.org/records/8370118) |
| 焚烧灰渣表征与污染控制 | [瑞士生活垃圾焚烧底渣长期监测](https://doi.org/10.1016/j.dib.2020.106261) · [波兰南部垃圾焚烧飞灰关键元素](https://github.com/MonikaChu/CriticalElementsFlyAshMSWI_SouthernPoland) · [台湾焚烧厂底渣原始检测](https://data.moenv.gov.tw/en/dataset/detail/FAC_S_07) · [台湾焚烧厂飞灰稳定化检测](https://data.gov.tw/dataset/88283) · [焚烧炉渣EPMA和XRD数据](https://data.mendeley.com/datasets/8prbtpdstm/1) · [生物质与煤燃烧灰渣性质](https://zenodo.org/records/20034038) · [中国垃圾焚烧底渣检测与CTGAN扩增](https://github.com/JiayueZZZ1016/BA-CTGAN-ML) · [飞灰低温热处理二噁英文献数据](https://data.mendeley.com/datasets/btdthtxhp2/1) · [FUTURAM灰渣及污泥组分](https://doi.org/10.5281/zenodo.20340605) |
| 再生建材配比与性能预测 | [焚烧底渣流态固化土力学实验](https://data.mendeley.com/datasets/gkc753r7xm/1) · [粉煤灰及矿渣低熟料胶凝体系](https://zenodo.org/records/18758773) · [再生骨料混凝土抗压实验](https://data.mendeley.com/datasets/5wkxzmzwnz/2) · [生物质与煤燃烧灰渣性质](https://zenodo.org/records/20034038) · [拆除垃圾现场模块化处置与高品质再生产品开发及应用](https://www.nbsdc.cn/general/dataDetail?id=6a96f68cf17560735848d365&type=1) (需申请) |
| 建筑垃圾分选与资源回收 | [北京建筑垃圾堆填场遥感影像](https://zenodo.org/records/10686118) · [建筑拆除垃圾视觉检测](https://data.mendeley.com/datasets/wds85kt64j/3) · [建筑垃圾运动输送带跟踪](https://zenodo.org/records/17447590) · [建筑垃圾存量流量与资源回收模型](https://zenodo.org/records/20592828) · [混合建筑垃圾多标签数据](https://zenodo.org/records/17874659) (需申请) · [拆除垃圾现场模块化处置与高品质再生产品开发及应用](https://www.nbsdc.cn/general/dataDetail?id=6a96f68cf17560735848d365&type=1) (需申请) · [巴西建筑拆除垃圾填埋场岩土工程数据](https://data.mendeley.com/datasets/j2pprx5w8d/1) |
| 灰渣质量、浸出与稳定化合规 | [瑞士生活垃圾焚烧底渣长期监测](https://doi.org/10.1016/j.dib.2020.106261) · [波兰南部垃圾焚烧飞灰关键元素](https://github.com/MonikaChu/CriticalElementsFlyAshMSWI_SouthernPoland) · [台湾焚烧厂底渣原始检测](https://data.moenv.gov.tw/en/dataset/detail/FAC_S_07) · [台湾焚烧厂飞灰稳定化检测](https://data.gov.tw/dataset/88283) · [焚烧炉渣EPMA和XRD数据](https://data.mendeley.com/datasets/8prbtpdstm/1) · [中国垃圾焚烧底渣检测与CTGAN扩增](https://github.com/JiayueZZZ1016/BA-CTGAN-ML) · [飞灰低温热处理二噁英文献数据](https://data.mendeley.com/datasets/btdthtxhp2/1) · [FUTURAM灰渣及污泥组分](https://doi.org/10.5281/zenodo.20340605) · [嘉兴垃圾理化与焚烧重金属实测系列](https://www.nbsdc.cn/general/dataDetail?id=66606fc9195d266d328f4376&type=1) (需申请) · [南京固化飞灰填埋场岩土与化学特性](https://data.mendeley.com/datasets/w9bytmcp6v/2) |

### 环境监测与监管

| 业务场景 | 推荐数据集 |
| --- | --- |
| 危废申报监管与流向追踪 | [美国危险废物双年度监管数据](https://rcrapublic.epa.gov/rcra-hwip/data-access/filter-datasets/details/9) · [台湾焚烧厂飞灰稳定化检测](https://data.gov.tw/dataset/88283) · [全球尾矿库信息平台](https://tailing.grida.no/) · [危废回转窑中试二噁英实验](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) · [中国城市COVID-19医疗废物数据](https://github.com/logiczhl/COVID-19-Medical-Waste-Dataset) · [美国EPA危险废物电子联单](https://rcrapublic.epa.gov/rcra-public-export/?outputType=CSV) · [抗生素菌渣无害化处理与资源化利用示范工程](https://www.nbsdc.cn/general/dataDetail?id=66607259195d266d328f4e81&type=1) (需申请) |
| 医疗废物与电子废物识别 | [医疗废物RGB与立体图像](https://zenodo.org/records/7709001) · [废弃电器电子设备RGB图像与粒子质量](https://doi.org/10.48328/tudatalib-1743) · [电子废物识别图像集](https://data.mendeley.com/datasets/bndsgcspbx/1) · [全球电子废物统计](https://globalewaste.org/) |
| 违规堆放与散落垃圾识别 | [非法垃圾堆放遥感图像](https://zenodo.org/records/12607190) · [自然场景垃圾检测与分割](https://github.com/pedropro/TACO) · [无人机低空垃圾识别](https://github.com/PUTvision/UAVVaste) · [北京建筑垃圾堆填场遥感影像](https://zenodo.org/records/10686118) · [全球大塑料污染排放清单](https://doi.org/10.5061/dryad.8cz8w9gxb) · [台州固废遥感与现场核实点位](https://data.mendeley.com/datasets/353mxrnnjz/1) · [洛杉矶非法倾倒及废物清理工单](https://catalog.data.gov/dataset/lasan-solid-resources-abandoned-waste-collection-activity) |
| PFAS与跨介质污染监测 | [填埋场一级与二级渗滤液PFAS](https://catalog.data.gov/dataset/pfas-in-primary-and-secondary-leachate) · [填埋气冷凝液及其他水相PFAS](https://catalog.data.gov/dataset/gas-condensate-and-aqueous-liquids-data) · [中国生活垃圾渗滤液新污染物与温室气体研究系列](https://www.nbsdc.cn/general/dataDetail?id=69dbc189f175606608ebb481&type=1) (需申请) |
| 危险废物电子联单与转移追溯 | [美国EPA危险废物电子联单](https://rcrapublic.epa.gov/rcra-public-export/?outputType=CSV) · [美国危险废物双年度监管数据](https://rcrapublic.epa.gov/rcra-hwip/data-access/filter-datasets/details/9) · [抗生素菌渣无害化处理与资源化利用示范工程](https://www.nbsdc.cn/general/dataDetail?id=66607259195d266d328f4e81&type=1) (需申请) |
| 非法倾倒现场核实与清运工单 | [台州固废遥感与现场核实点位](https://data.mendeley.com/datasets/353mxrnnjz/1) · [洛杉矶非法倾倒及废物清理工单](https://catalog.data.gov/dataset/lasan-solid-resources-abandoned-waste-collection-activity) · [非法垃圾堆放遥感图像](https://zenodo.org/records/12607190) · [北京建筑垃圾堆填场遥感影像](https://zenodo.org/records/10686118) |

### 系统评价与低碳转型

| 业务场景 | 推荐数据集 |
| --- | --- |
| 生命周期清单与环境效益比较 | [法国工业规模堆肥监测试验](https://entrepot.recherche.data.gouv.fr/dataverse/full_scale_composting) · [工业窑炉协同处置城市固废LCA](https://nbsdc.cn/general/dataDetail?id=67424119195d262b8b446a81&type=1) · [固废管理过程生命周期清单](https://doi.org/10.1016/j.dib.2018.05.067) · [美国厨余处理生命周期清单工具](https://catalog.data.gov/dataset/food-waste-management-life-cycle-inventory-tool-v1-0-0) · [塑料废物处理生命周期清单](https://doi.org/10.5281/zenodo.16728644) · [纽约垃圾处置设施物质流与费用系列](https://data.cityofnewyork.us/City-Government/DSNY-Disposal-Facilities-Used-by-Year/6r9j-qrwz/about_data) · [中国生活垃圾渗滤液新污染物与温室气体研究系列](https://www.nbsdc.cn/general/dataDetail?id=69dbc189f175606608ebb481&type=1) (需申请) |
| 碳排放清单及减碳路径 | [厌氧消化厂甲烷排放数据](https://zenodo.org/records/14165793) · [中国277城市固废碳排放与转型](https://zenodo.org/records/22045578) (需申请) · [中国焚烧效率与能源优化研究数据](https://doi.org/10.6084/m9.figshare.30801542) · [日本垃圾焚烧碳捕集利用路径](https://zenodo.org/records/21830688) |
| 设施产能、成本与综合运营评价 | [中国200座生活垃圾焚烧厂基础信息及运行数据](https://www.nbsdc.cn/general/dataDetail?id=64edc8fcbb16e07753c357b0&type=1) (需申请) · [纽约垃圾处置设施物质流与费用系列](https://data.cityofnewyork.us/City-Government/DSNY-Disposal-Facilities-Used-by-Year/6r9j-qrwz/about_data) · [日本一般废弃物处理设施年度调查](https://www.e-stat.go.jp/stat-search/files?cycle=7&layout=datalist&tclass1=000001245404&tclass2=000001245405&toukei=00650101&tstat=000001245431) · [中国876座焚烧厂资源与污染清单](https://doi.org/10.6084/m9.figshare.30119083) · [中国焚烧效率与能源优化研究数据](https://doi.org/10.6084/m9.figshare.30801542) · [台湾焚烧厂月度运行报告](https://data.gov.tw/dataset/6366) |

<a id="stats"></a>
## 固废产生量、组分与清单

- <a id="dataset-nyc-tonnage"></a>[纽约环卫月度清运量 (DSNY Monthly Tonnage Data)](https://data.cityofnewyork.us/d/ebb7-mvp5) — 纽约环卫部门称重统计的居民和机构月度收运量。 `监管业务 / 行政记录` `数据平台` `CSV; API` · [论文 / 相关来源](https://www.nyc.gov/site/dsny/resources/statistics/dsny-monthly-curbside-collection.page)
- <a id="dataset-nbs-lhasa-waste-properties"></a>[拉萨市城市垃圾理化特性分析 (Lhasa municipal waste physicochemical characterization)](https://www.nbsdc.cn/general/dataDetail?id=64edc5ccbb16e07753c33e5c&type=1) — 高原城市垃圾理化实测，涉及季节性垃圾、厨余、包装与污泥；此前元数据约7352 KB。 `现场采样 / 实测` `需申请` `Characterization data (format unverified)`
- <a id="dataset-oecd-municipal"></a>[OECD 城市垃圾产生和处理 (OECD Municipal Waste Generation and Treatment)](https://www.oecd.org/en/data/indicators/municipal-waste.html) — 城市垃圾年度产生及处理方式统计，提供 SDMX 接口。 `监管业务 / 行政记录` `数据平台` `SDMX; CSV` · [论文 / 相关来源](https://sdmx.oecd.org/public/rest/data/OECD.ENV.EPI,DSD_MUNW@DF_MUNW,/.A.MUNICIPAL.T?startPeriod=2015&dimensionAtObservation=AllDimensions)
- <a id="dataset-us-landfilled-composition"></a>[美国填埋废物组分数据（v1） (US landfilled waste composition (v1))](https://catalog.data.gov/dataset/landfilled-waste-composition-dataset-version-1) — 依据各州申报资料汇编按废物类型分类的填埋量；并非设施过程遥测。 `监管业务 / 行政记录` `公开数据入口` `XLSX` · [论文 / 相关来源](https://doi.org/10.23719/1532324)
- <a id="dataset-england-waste-returns"></a>[英格兰废物设施年度申报数据 (England Waste Data Interrogator (annual series))](https://www.gov.uk/guidance/how-to-access-waste-management-data-for-england) — 许可废物设施按废物代码、站点统计的年度进入及移出量；历年版本按同一系列收录。 `监管业务 / 行政记录` `数据平台` `XLSX` · [论文 / 相关来源](https://www.data.gov.uk/dataset/b90c23d6-3bf7-4e6d-9d7b-304dc2640c27/2025-waste-data-interrogator)
- <a id="dataset-japan-waste-facilities"></a>[日本一般废弃物处理设施年度调查 (Japan municipal waste treatment facility annual survey)](https://www.e-stat.go.jp/stat-search/files?cycle=7&layout=datalist&tclass1=000001245404&tclass2=000001245405&toukei=00650101&tstat=000001245431) — 日本官方2024年度设施级表格，焚烧、大件垃圾、资源化、填埋等设施，非DCS。 `监管业务 / 行政记录` `公开数据入口` `Excel`
- <a id="dataset-what-a-waste"></a>[全球固废数据库 (What a Waste Global Database (3.0))](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) — 217个国家和经济体、262个城市的产生量、组分、收运及处理统计，含估算与预测。 `混合数据` `数据平台` `XLSX; API` · [论文 / 相关来源](https://www.worldbank.org/en/publication/what-a-waste)
- <a id="dataset-china-industrial"></a>[中国337城市工业固废清单 (China Industrial Solid Waste Inventory (1990–2022))](https://doi.org/10.6084/m9.figshare.28504682) — 337城市1990—2022年工业固废原始与机器学习补全数据，含2022年六大类。 `混合数据` `公开数据入口` `XLSX` · [论文 / 相关来源](https://www.nature.com/articles/s41597-025-05608-2) · [DOI: 10.1038/s41597-025-05608-2](https://doi.org/10.1038/s41597-025-05608-2)
- <a id="dataset-nyc-composition"></a>[纽约2023垃圾成分调查 (DSNY Waste Characterization 2023 – Main Sort)](https://data.cityofnewyork.us/dataset/DSNY-Waste-Characterization-2023-Main-Sort-Results/bpea-2i5q) — 居民、学校、公屋、街道垃圾实物分拣调查及数量推算。 `混合数据` `数据平台` `CSV; API` · [论文 / 相关来源](https://www.nyc.gov/site/dsny/resources/statistics/waste-characterization-data.page)
- <a id="dataset-waste-properties"></a>[垃圾热物性及组成文献数据库 (Waste Characterization and Stochastic Analysis)](https://zenodo.org/records/18928774) — 生活垃圾组分及热物性文献汇编与概率分布，包含统计模拟。 `混合数据` `公开数据入口` `data archive`
- <a id="dataset-nbs-community-waste-survey"></a>[社区生活垃圾产量、组分、投放行为与物质流调查系列 (Community waste generation, composition, behavior and material-flow survey family)](https://www.nbsdc.cn/general/dataDetail?id=675f82ac195d2602b17dabb7&type=1) — 社区垃圾产量、组分与投放行为现场调查；关联发布覆盖北京四类社区收集处理流程及物质流/价值流模型，按系列合并，样本重叠待核实。 `混合数据` `需申请` `Survey data; model documentation` · [论文 / 相关来源](https://www.nbsdc.cn/general/dataDetail?id=675f82ad195d2602b17dabbb&type=1)

<a id="collection"></a>
## 环卫收集、运输与调度

- <a id="dataset-portugal-bins"></a>[葡萄牙垃圾桶满溢传感器数据 (Ultra Sound Garbage Bin Sensor Reading Records)](https://zenodo.org/records/14988663) — 葡萄牙市政垃圾桶2021—2024年超声波满溢读数、收运时间、容量、垃圾类型及位置；含原始及修正文件。 `真实工程运行时序 / 传感记录` `公开数据入口` `CSV; ZIP`
- <a id="dataset-ai4waste"></a>[环卫车辆多传感器收运事件 (Annotated IoT Dataset of Waste Collection Events)](https://github.com/AI4WASTE/Dataset) — 环卫车GPS、速度、雷达、举升臂加速度及RFID；含人工复核和视频验证的收运事件标签。 `真实工程运行时序 / 传感记录` `公开数据入口` `sensor time series; labels` · [论文 / 相关来源](https://doi.org/10.3390/data11020038)
- <a id="dataset-streetview-waste"></a>[街景垃圾容器巡检数据 (StreetView-Waste)](https://streetview-waste.di.ubi.pt/) — 真实清运车辆双鱼眼街景图像，用于垃圾容器检测、跟踪和满溢识别；须按学术数据协议申请。 `现场采样 / 实测` `需申请` `Images; annotations` · [论文 / 相关来源](https://github.com/DiogoJPaulo/StreetView-Waste)
- <a id="dataset-nbs-community-platform"></a>[生活垃圾分类数字化监管平台数据 (Community waste sorting digital supervision platform)](https://www.nbsdc.cn/general/dataDetail?id=66bca1e5195d262dd2a08c16&type=1) — 京津冀与长三角社区示范，智能称重、分类投放溯源、每日参与率和准确率；未确认原始粒度。 `工程运行报表 / 台账` `需申请` `Data tables (format unverified)`
- <a id="dataset-eurobodalla-bin-sensors"></a>[澳大利亚Eurobodalla智能垃圾桶历史传感器数据 (Eurobodalla smart bin historical sensor data)](https://eurobodalla.opendatasoft.com/explore/assets/bin-sensors-ubidots-historical/) — 地方政府垃圾桶满溢传感器用于收运需求判断；历史数据入口，导出完整性及间隔待核实。 `真实工程运行时序 / 传感记录` `数据平台` `Sensor data portal`
- <a id="dataset-korea-rfid-food-waste"></a>[韩国RFID厨余垃圾日级称重 (Korea RFID food waste daily weights)](https://www.data.go.kr/data/15127528/fileData.do) — 韩国环境公团RFID按量收费系统，2021年至2024年1月地方行政区日级排放量，不是户级原始数据。 `监管业务 / 行政记录` `公开数据入口` `CSV` · [论文 / 相关来源](https://www.data.go.kr/data/3045421/openapi.do)
- <a id="dataset-nyc-street-sweeping"></a>[纽约DSNY道路清扫作业 (NYC DSNY SweepNYC street cleaning)](https://data.cityofnewyork.us/d/c23c-uwsm) — 道路路段、最近一次GPS触发的机械清扫时间及道路中心线版本；不是完整车辆轨迹。 `监管业务 / 行政记录` `公开数据入口` `CSV; API`
- <a id="dataset-nyc-disposal-flow-cost"></a>[纽约垃圾处置设施物质流与费用系列 (NYC DSNY disposal facility flows and cost family)](https://data.cityofnewyork.us/City-Government/DSNY-Disposal-Facilities-Used-by-Year/6r9j-qrwz/about_data) — 年度设施吨数、吨处理价格、车次及运营方；关联去向表含吨数、运输方式与下游处置地点。 `监管业务 / 行政记录` `公开数据入口` `CSV; JSON; API` · [论文 / 相关来源](https://data.cityofnewyork.us/d/99xv-he3n)
- <a id="dataset-nbs-community-equipment"></a>[社区垃圾分类与清洁收集装备试验 (Community smart waste collection equipment field tests)](https://www.nbsdc.cn/general/dataDetail?id=675f82bb195d2602b17dabdf&type=1) — 智慧分类亭、封闭厢房与地埋垃圾箱验收试验；能耗、故障率及暴露时间，不是连续故障时序。 `工程 / 中试试验` `需申请` `Engineering test records (format unverified)`
- <a id="dataset-montevideo"></a>[蒙得维的亚收运路径基准 (SmartWaste MVD – Waste Management Routing Example)](https://data.mendeley.com/datasets/d2pw5j592y/1) — 10937个真实垃圾桶、134个收运分区及路径矩阵；满溢程度为模拟。 固定版本，其他版本见发布平台。 `混合数据` `公开数据入口` `data; code`

<a id="sorting"></a>
## 固废识别与智能分选

- <a id="dataset-spectralwaste"></a>[真实分选厂RGB与高光谱数据 (SpectralWaste)](https://zenodo.org/records/10880544) — 真实回收厂输送带原型采集同步RGB和224波段900–1700 nm高光谱图像，含分割标签。 `现场采样 / 实测` `公开数据入口` `RGB; HSI; masks` · [论文 / 相关来源](https://doi.org/10.1109/IROS58592.2024.10801797)
- <a id="dataset-zerowaste"></a>[工业垃圾分选视觉基准 (ZeroWaste)](https://zenodo.org/records/6412647) — 真实物料回收设施输送带图像、分割标注和未标注帧；各子集见原始记录。 `现场采样 / 实测` `公开数据入口` `images; masks` · [论文 / 相关来源](https://ai.bu.edu/zerowaste/)
- <a id="dataset-warp"></a>[工业回收分选厂图像数据 (WaRP)](https://github.com/AIRI-Institute/WaRP) — 工业分选场景28类可回收物，含检测、分类及分割子集。 `现场采样 / 实测` `公开数据入口` `images; boxes; masks` · [论文 / 相关来源](https://doi.org/10.1016/j.engappai.2023.107542)
- <a id="dataset-sortwaste"></a>[密集工业分选检测数据 (SortWaste)](https://github.com/sarainacio/SortWaste) — 工业输送带俯视图像，含密集、重叠、变形可回收物的检测框。 `现场采样 / 实测` `公开数据入口` `images; boxes` · [论文 / 相关来源](https://sortwaste.di.ubi.pt/)
- <a id="dataset-realwaste"></a>[真实填埋场垃圾图像分类 (RealWaste)](https://doi.org/10.24432/C5SS4G) — 填埋场环境采集4752张、9类垃圾图像；UCI与作者仓库许可声明不一致，使用前核对。 `现场采样 / 实测` `公开数据入口` `images` · [论文 / 相关来源](https://github.com/sam-single/realwaste)
- <a id="dataset-ws2"></a>[WS2工业垃圾分选分割 (WS2 waste sorting segmentation)](https://zenodo.org/records/14793518) — 真实垃圾分选前后图像；9,563张无标注训练与验证图像、1,497张带掩膜测试图像。 `现场采样 / 实测` `公开数据入口` `Images; masks` · [论文 / 相关来源](https://arxiv.org/abs/2509.06485)
- <a id="dataset-trashnet"></a>[经典六类垃圾图像分类 (TrashNet)](https://github.com/garythung/trashnet) — 白色背景2527张单物体图像、6类别，非工业传送带场景。 `实验室实验` `公开数据入口` `images`
- <a id="dataset-bulky"></a>[大件垃圾多光谱分类 (Bulky Waste Classification From a Distance)](https://zenodo.org/records/14616139) — 大件垃圾材质识别实验室多光谱数据。 `实验室实验` `公开数据入口` `multispectral data`
- <a id="dataset-polymer-spectral"></a>[塑料与基底混合光谱库 (NIR/SWIR Spectral Library of Plastic-Substrate Mixtures)](https://zenodo.org/records/14419753) — PE、PET、PLA、PP、PVC、SBR等塑料及基底混合物的反射/吸收光谱。 `实验室实验` `公开数据入口` `CSV; ENVI`
- <a id="dataset-virgin-polymer"></a>[原生聚合物板材高光谱 (VIS-NIR Hyperspectral Images of Virgin Polymer Plates)](https://zenodo.org/records/18641968) — 24个原生聚合物样品VIS/NIR原始及融合光谱，为参考材料而非真实废塑料。 `实验室实验` `公开数据入口` `HSI`
- <a id="dataset-weee-rgb-mass"></a>[废弃电器电子设备RGB图像与粒子质量 (WEEE RGB images and particle mass measurements)](https://doi.org/10.48328/tudatalib-1743) — 商业电子废物处理产线的物料在工业规模传感分选机上测量；82,068条称重记录、1,976个提取颗粒质量及关联RGB图像。 `工程 / 中试试验` `公开数据入口` `CSV; PNG` · [论文 / 相关来源](https://doi.org/10.1016/j.wasman.2025.114904)
- <a id="dataset-thermalrgbtrash"></a>[ThermalRGBTrash热红外与RGB垃圾图像 (ThermalRGBTrash)](https://doi.org/10.5281/zenodo.20256622) — 分选试验中通过软件同步的四种材质RGB与长波红外图像。 `工程 / 中试试验` `公开数据入口` `Paired videos; annotations` · [论文 / 相关来源](https://doi.org/10.3390/s26165017)
- <a id="dataset-nbs-community-waste-images"></a>[社区生活垃圾分类图像数据集 (Community domestic waste image dataset)](https://www.nbsdc.cn/general/dataDetail?id=66bca1e3195d262dd2a08c10&type=1) — 9620张可回收物来自既有公开平台，约5700张厨余垃圾来自北京社区实拍；不能把全部图像视为独立新增样本。 `混合数据` `需申请` `Images`
- <a id="dataset-mixed-recyclables"></a>[混合可回收物输送带图像 (Images of Mixed-Type Recyclable Waste)](https://zenodo.org/records/10972941) — RECLAIM项目混合可回收物RGB输送带图像，含PET、HDPE、铝等；采集工况待确认。 `类型待核实` `公开数据入口` `images`

<a id="wte"></a>
## 垃圾焚烧与能源化

**[垃圾焚烧DCS/CEMS专项核查](docs/wte-dcs-cems-review.md)** · [CSV](data/wte-operational-sources.csv) · [JSON](data/wte-operational-sources.json)

区别原始采集/传输间隔、发布数据间隔与报表周期；同厂同期文件可能重叠。国家基础学科公共科学数据中心已核查文件目录，获取需登录，尚未下载原始文件。

- <a id="dataset-nbs-zju-dcs"></a>[浙江大学炉排炉与循环流化床焚烧DCS (Zhejiang University grate/CFB incineration DCS)](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) — 实际DCS：130 t/h蒸汽循环流化床（225测点，2021-01-08至28）和750 t/d炉排炉（201测点，2021-05-18至06-07）；648.06 MB、3文件。MODBUS RTU传输500 ms，存档行间隔待验。 `真实工程运行时序 / 传感记录` `数据平台` `RAR; DOCX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.fufXY81O)
- <a id="dataset-lujiashan"></a>[北京鲁家山垃圾焚烧运行数据 (Beijing Lujiashan MSWI Process Dataset)](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) — 2024-03-10至13，5761个60秒时间点，20变量（炉温、蒸汽流量、氧量、一次风等）；1022.08 KB。与烟气及数字孪生同厂同期。 `真实工程运行时序 / 传感记录` `数据平台` `XLSX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.qdjYXIaE)
- <a id="dataset-lujiashan-cems"></a>[北京鲁家山烟气污染物检测数据 (Beijing Lujiashan flue-gas pollutant measurements)](https://www.nbsdc.cn/general/dataDetail?id=69a705b2195d2650b5d799cf&type=1) — 2024-03-10至12实测NOx、SO2、CO、HCl及辅助变量，1分钟、1.61 MB。与鲁家山DCS/孪生同批次。 `真实工程运行时序 / 传感记录` `数据平台` `XLSX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.VSrwmtIo)
- <a id="dataset-lujiashan-digital-twin"></a>[北京鲁家山数字孪生系统数据 (Beijing Lujiashan digital-twin input dataset)](https://www.nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799cb&type=1) — 实际DCS及烟气记录经线性插值，2024-03-10至12，1分钟、9.12 MB；含SO2、NOx、CO、烟温/流量、炉温、氧量。非纯仿真，与鲁家山其他两档同批次。 `真实工程运行时序 / 传感记录` `数据平台` `XLSX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.aawPDPYj)
- <a id="dataset-gaoantun"></a>[北京高安屯CO排放建模数据 (Beijing Gao'antun MSWI CO Modeling Dataset)](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) — 2023年3月某日，原DCS 1秒采集、发布5分钟均值并剔除异常值，1.04 MB；含CO及过程变量。 `真实工程运行时序 / 传感记录` `数据平台` `XLSX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.tEsgF1TZ)
- <a id="dataset-gaoantun-oxygen"></a>[北京高安屯烟气含氧量数据 (Beijing Gao'antun flue-gas oxygen dataset)](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) — 2021年3月某日16小时，原始1秒、发布60秒均值并过滤，857样本、6关键变量、61.49 KB；一次/二次风、给料/炉排速度、氨水及氧量。 `真实工程运行时序 / 传感记录` `数据平台` `XLSX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.jYqto1Lp)
- <a id="dataset-gaoantun-furnace-temp"></a>[北京高安屯炉膛温度建模数据 (Beijing Gao'antun furnace-temperature modeling dataset)](https://www.nbsdc.cn/general/dataDetail?id=69a705ad195d2650b5d799c3&type=1) — 2021年某日08:00–24:00，原始1秒，经均值、异常值处理及缺失补全，857样本、6特征变量、63.97 KB；最终平均间隔未明确。 `真实工程运行时序 / 传感记录` `数据平台` `XLSX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.Q5UrM2YD)
- <a id="dataset-gaoantun-co2"></a>[北京高安屯二氧化碳排放浓度数据 (Beijing Gao'antun CO2 concentration dataset)](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) — 2021年3月某日08:00–20:00，原始1秒，经均值与对齐，720样本、CO2输入输出、31.33 KB；最终间隔未明确。 `真实工程运行时序 / 传感记录` `数据平台` `XLSX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.dIc2SihY)
- <a id="dataset-ganzhou-cems"></a>[赣州中国恩菲3号炉烟气排放数据库 (Ganzhou ENFI incinerator organic-waste flue-gas database)](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd0bb16e07b0603a824&type=1) — 赣州中国恩菲3号焚烧炉实测颗粒物、SO2、CO、NOx等，7.01 MB、ACCDB与说明；间隔及覆盖期未公布。 `真实工程运行时序 / 传感记录` `数据平台` `ACCDB; DOCX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.NBWb3KR1)
- <a id="dataset-cfb-commissioning"></a>[1000 t/d有机固废流化床示范试运行数据 (1000 t/d organic-waste CFB demonstration commissioning data)](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) — 1000 t/d实际示范工程试运行，控制系统记录每小时汽水、燃烧、烟气、氧量、给料与出渣及班次累计量；57.52 KB、2文件。 `真实工程运行时序 / 传感记录` `数据平台` `XLSX; DOCX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.45eFvMkg)
- <a id="dataset-sanhe-jiaxing-operation"></a>[三河与嘉兴焚烧示范工程稳定运行报表 (Sanhe and Jiaxing WtE stable operation reports)](https://www.nbsdc.cn/general/dataDetail?id=66606fd0195d266d328f4395&type=1) — 两座实际示范厂超3个月稳定运行报表，含生产及水处理日报、入炉垃圾、热值、发电、蒸汽和渗滤液。24.45 MB、90文件；日内间隔未明，非高频DCS。 `工程运行报表 / 台账` `数据平台` `XLS; XLSX; DOCX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.yyT4RjaG)
- <a id="dataset-china-wte-cems"></a>[全国生活垃圾焚烧自动监测公开平台 (China MSWI Automatic Monitoring Disclosure)](https://xxgk.envsc.cn/) — 公开五项烟气污染物日均值、炉温曲线及数据标记；非完整DCS批量数据下载。 `监管业务 / 行政记录` `数据平台` `web portal` · [论文 / 相关来源](https://ljgk.envsc.cn/index.html)
- <a id="dataset-taiwan-wte-monthly"></a>[台湾焚烧厂月度运行报告 (Taiwan incinerator monthly operating reports)](https://data.gov.tw/dataset/6366) — 厂级月度上报焚烧处理量、灰渣、活性炭、发售电量及运行停炉小时数；八里厂补充入口含平均热值。 `监管业务 / 行政记录` `数据平台` `CSV; JSON; XML` · [论文 / 相关来源](https://data.gov.tw/dataset/123651)
- <a id="dataset-taiwan-wte-emissions"></a>[台湾焚烧厂烟气排放监测 (Taiwan incinerator air pollution monitoring)](https://data.gov.tw/dataset/6368) — 厂名、申报日期、NOx、SOx、COx、HCl、颗粒物、不透光率、分炉二噁英检测及异常排放；按月更新，非秒级DCS。桃园市为补充入口。 `监管业务 / 行政记录` `数据平台` `CSV; JSON; XML` · [论文 / 相关来源](https://data.gov.tw/en/datasets/76757)
- <a id="dataset-vancouver-wte-cems"></a>[加拿大大温哥华垃圾焚烧厂CEMS排放 (Metro Vancouver WtE CEMS reports)](https://metrovancouver.org/services/solid-waste/reports-and-operational-certificate) — 3台炉，历史CEMS日均值按月报发布，另公开最新30分钟/24小时均值；含不透光率、CO、HCl、SO2、NOx、总烃。总规模和批量导出待验。 `监管业务 / 行政记录` `数据平台` `monthly reports; web tables` · [论文 / 相关来源](https://metrovancouver.org/services/solid-waste/continuous-environmental-monitoring-data)
- <a id="dataset-beddington-wte-cems"></a>[英国Beddington焚烧厂排放监测报告 (Beddington ERF emissions reports)](https://www.beddingtonerf.info/emissions-archive.html) — 两烟囱，厂内每10秒测量、10分钟均值用于监管；运营方每月两次提供PDF排放报告。报告内时间分辨率及总文件规模未确认。 `监管业务 / 行政记录` `数据平台` `PDF reports`
- <a id="dataset-dublin-wte-cems"></a>[爱尔兰都柏林焚烧厂DCS/CEMS临时公开数据 (Dublin WtE DCS/CEMS provisional disclosure)](https://dublinwastetoenergy.ie/emissions-data/) — 实际DCS自动公开两台炉温、前一日30分钟烟气均值和历史日均值。未完成最终质控，运营方注明不得用于出版文档；无批量原始数据下载。 `监管业务 / 行政记录` `数据平台` `HTML tables`
- <a id="dataset-hazwaste-dioxin"></a>[危废回转窑中试二噁英实验 (Pilot Rotary Kiln Hazardous Waste Dioxin Dataset)](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) — 危废回转窑中试不同组分条件下二噁英生成与抑制实验数据。 `工程 / 中试试验` `数据平台` `experimental data`
- <a id="dataset-toner-sludge"></a>[废墨粉与污泥流化床烟气数据 (Fluidised Bed Combustion of Toner Powder with Sewage Sludge)](https://zenodo.org/records/19817367) — 流化床燃烧试验40分钟、10秒间隔的多组分烟气浓度。 `工程 / 中试试验` `公开数据入口` `time series`
- <a id="dataset-grate-cocombustion"></a>[600 t/d炉排炉有机固废协同焚烧试验 (Full-scale 600 t/d grate furnace co-combustion trial)](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd2bb16e07b0603a834&type=1) — 600 t/d实际炉排炉协同焚烧污泥、沼渣及渗滤液浓缩液等，配比、炉排动作时间和一二次风。5.25 MB、3文件；非日常连续DCS，间隔未公布。 `工程 / 中试试验` `数据平台` `ACCDB; DOCX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.dhMrh2kg)
- <a id="dataset-wujiang-performance"></a>[吴江垃圾焚烧发电扩建工程锅炉汽机性能试验 (Wujiang WtE boiler/turbine performance tests)](https://www.nbsdc.cn/general/dataDetail?id=64edc8e1bb16e07753c356e4&type=1) — 真实扩建工程锅炉、汽机性能试验，垃圾/污泥处理量、蒸汽、热效率和颗粒物、SO2、NOx、HCl、CO、Hg；36.11 KB、2文件，非连续DCS。 `工程 / 中试试验` `数据平台` `test report files` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.LT7ziVCk)
- <a id="dataset-source-sorted-cocombustion"></a>[源头分类工业有机固废协同焚烧实测 (Source-sorted industrial organic waste co-incineration field trial)](https://www.nbsdc.cn/general/dataDetail?id=66606fd7195d266d328f43b5&type=1) — 实际工程0/10/20%掺烧工况，原料组分、热值、工况及烟囱/锅炉出口污染物（二噁英、PAHs、NOx、SO2、HCl、HF）；4.9 MB、18文件，间隔未明。 `工程 / 中试试验` `数据平台` `XLSX; XLS; PDF; CSV; DOCX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.MbhYTiZ2)
- <a id="dataset-jiaxing-acid-gas"></a>[嘉兴嘉源康恒炉排炉HCl/HF实测 (Jiaxing grate furnace HCl/HF field measurements)](https://www.nbsdc.cn/general/dataDetail?id=66606fca195d266d328f437e&type=1) — 嘉兴嘉源康恒1号炉2021-08-09至12实测，不同工况省煤器后、布袋前后HF/HCl，26.95 KB、2文件；非连续CEMS。 `工程 / 中试试验` `数据平台` `XLSX; DOCX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.Arz7mnwl)
- <a id="dataset-china-flue-gas-online"></a>[火电与生活垃圾焚烧烟气在线监测数据 (China power and MSWI flue-gas online monitoring dataset)](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) — 原平台503.6 MB、211文件；垃圾焚烧与火电目录分开，焚烧分支有7个烟气监测点子目录。含DCS炉温、O2、NOx、SO2、HCl、CO、颗粒物、压力、湿度、流量；间隔未公布。 `混合数据` `数据平台` `XLSX; DOCX; archive` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.d0QgCRXt)
- <a id="dataset-china-wte-inventory"></a>[中国876座焚烧厂资源与污染清单 (China Sustainable Waste Incineration Inventory)](https://doi.org/10.6084/m9.figshare.30119083) — 2002—2022年876座焚烧厂地理、工艺、运行及副产物处理清单及研究源数据。 `混合数据` `公开数据入口` `data archive` · [论文 / 相关来源](https://www.nature.com/articles/s43247-025-02859-0) · [DOI: 10.1038/s43247-025-02859-0](https://doi.org/10.1038/s43247-025-02859-0)
- <a id="dataset-china-wte-efficiency"></a>[中国焚烧效率与能源优化研究数据 (Efficiency Hierarchy of Waste Incineration in China – Source Data)](https://doi.org/10.6084/m9.figshare.30801542) — 全国焚烧能源与污染评估的图表源数据及代码，原始监测平台另行索引。 `整理汇编 / 衍生数据` `公开数据入口` `source data; code` · [论文 / 相关来源](https://www.nature.com/articles/s41467-026-69897-w) · [DOI: 10.1038/s41467-026-69897-w](https://doi.org/10.1038/s41467-026-69897-w)
- <a id="dataset-nbs-wte-200-facilities"></a>[中国200座生活垃圾焚烧厂基础信息及运行数据 (China 200 MSWI facility operating inventory)](https://www.nbsdc.cn/general/dataDetail?id=64edc8fcbb16e07753c357b0&type=1) — 全国200座设施技术、规模、单位投资、运行时间、负荷、吨发电量、灰渣产生量；摘要55.7 KB，非DCS。 `整理汇编 / 衍生数据` `需申请` `Facility-level statistics (format unverified)`

<a id="organic"></a>
## 有机固废、厌氧消化与堆肥

- <a id="dataset-farm-biogas"></a>[农场沼气装置过程及气象监测 (Process Monitoring and Weather Data on Farm-Scale Biogas Digesters)](https://data.mendeley.com/datasets/gk3f363sfg/1) — 农场规模消化器温度、pH、停留时间、产气量、甲烷含量、挥发性固体去除及天气。 `真实工程运行时序 / 传感记录` `公开数据入口` `ZIP`
- <a id="dataset-muscatine-codigestion"></a>[美国Muscatine全规模协同厌氧消化 (Muscatine full-scale anaerobic co-digestion)](https://doi.org/10.25820/data.006715) — 2020—2023年市政设施高浓度工业有机废物与污泥协同厌氧消化；分钟级SCADA、沼气及实验室与运行记录。 `真实工程运行时序 / 传感记录` `公开数据入口` `Tabular data` · [论文 / 相关来源](https://doi.org/10.1021/acsestengg.3c00435)
- <a id="dataset-kalbro"></a>[餐厨垃圾与污泥协同消化实验数据 (KALBRO Biodegradable Waste Recovery Dataset)](https://zenodo.org/records/21079219) — 餐厨垃圾与污泥批次、实验室及中试协同消化，含BMP、成分、微生物及LCA。 `工程 / 中试试验` `公开数据入口` `data archive`
- <a id="dataset-agro-ad"></a>[农业废弃物中试厌氧消化 (Pilot-Scale Anaerobic Digestion of On-Farm Agro-Residues)](https://zenodo.org/records/15691684) — 农业残余物中试厌氧消化与高温后消化、消化残余物质量数据。 `工程 / 中试试验` `公开数据入口` `XLSX` · [论文 / 相关来源](https://doi.org/10.1016/j.wmb.2025.100201)
- <a id="dataset-yeast-ad"></a>[废酵母生物质厌氧消化 (Biogas Production from Concentrated Yeast Biomass)](https://zenodo.org/records/3461520) — 2018—2019年浓缩酵母生物质中温、高温消化实验记录。 `实验室实验` `公开数据入口` `XLSX`
- <a id="dataset-compost-manure"></a>[生物炭鸡粪堆肥工艺数据 (Biochar-Poultry Manure Compost)](https://zenodo.org/records/4763775) — 鸡粪与生物炭堆肥温度，以及原料、混料和产品营养成分。 `实验室实验` `公开数据入口` `CSV; XLSX`
- <a id="dataset-northsea-compost"></a>[北海地区119份堆肥性质 (North Sea Region Compost Dataset)](https://zenodo.org/records/17660929) — 119份堆肥的67种物理、化学及生物性质测定。 `实验室实验` `公开数据入口` `tabular`
- <a id="dataset-bioplastic-compost"></a>[家庭堆肥生物塑料观察数据 (Bioplastic Compost Data)](https://zenodo.org/records/4058568) — 4台家庭堆肥器的温度、视觉与气味观察，公民科学数据。 `现场采样 / 实测` `公开数据入口` `spreadsheet`
- <a id="dataset-france-industrial-compost"></a>[法国工业规模堆肥监测试验 (Full-scale industrial composting experiments)](https://entrepot.recherche.data.gouv.fr/dataverse/full_scale_composting) — 工业规模受控堆肥试验，约四个月监测温度、含水率、堆肥品质、塑料降解及水能消耗；13个子数据合并收录。 `工程 / 中试试验` `公开数据入口` `Tables; images` · [论文 / 相关来源](https://doi.org/10.1016/j.biortech.2024.130670)
- <a id="dataset-nbs-dry-ad"></a>[厨余垃圾有机固渣高效干式厌氧发酵技术研发 (Dry anaerobic fermentation of food-waste solids)](https://www.nbsdc.cn/general/dataDetail?id=67fb650f195d265448044b96&type=1) — pH、TS/VS、COD、氮、VFA、产气、微生物及装备试验资料；全规模未确认。目录85.96 MB、60文件（摘要76.50 MB）。 `工程 / 中试试验` `需申请` `XLSX; PDF; DOCX; images` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.iHKoCX4U)
- <a id="dataset-ad-emission"></a>[厌氧消化厂甲烷排放数据 (Whole-Site Methane Emissions from Anaerobic Digestion Plants)](https://zenodo.org/records/14165793) — 按装置配置研究厂区甲烷排放的原始及二手数据与排放因子。 `混合数据` `公开数据入口` `tabular`

<a id="landfill"></a>
## 填埋、渗滤液与填埋场资源化

- <a id="dataset-etlf-leachate"></a>[异常升温填埋场渗滤液 (Elevated-temperature landfill leachate)](https://catalog.data.gov/dataset/dataset-of-leachate-parameters-from-an-elevated-temperature-landfill) — 真实填埋场地下放热事件前后渗滤液体量与组分，可研究异常升温及渗滤液响应。 `现场采样 / 实测` `公开数据入口` `XLSX` · [论文 / 相关来源](https://doi.org/10.1016/j.wasman.2023.10.001)
- <a id="dataset-pfas-primary-secondary-leachate"></a>[填埋场一级与二级渗滤液PFAS (PFAS in primary and secondary landfill leachate)](https://catalog.data.gov/dataset/pfas-in-primary-and-secondary-leachate) — 一级与二级渗滤液实测PFAS浓度；论文图表支撑数据，非连续运行遥测。 `现场采样 / 实测` `公开数据入口` `XLSX` · [论文 / 相关来源](https://doi.org/10.1016/j.jhazmat.2025.138705)
- <a id="dataset-pfas-landfill-liquids"></a>[填埋气冷凝液及其他水相PFAS (PFAS in landfill gas condensate and aqueous liquids)](https://catalog.data.gov/dataset/gas-condensate-and-aqueous-liquids-data) — 渗滤液、填埋气冷凝液、雨水及地下水的PFAS实测；用于跨介质对比的论文图表数据。 `现场采样 / 实测` `公开数据入口` `XLSX` · [论文 / 相关来源](https://doi.org/10.1016/j.chemosphere.2023.137903)
- <a id="dataset-nbs-lanzhou-landfill-control"></a>[兰州黄土区生活垃圾填埋场衍生污染物场内控制 (Lanzhou loess landfill onsite pollution control)](https://www.nbsdc.cn/general/dataDetail?id=64edc5bbbb16e07753c33dc9&type=1) — 2021—2022年现场试验，填埋气、恶臭、渗滤液水量水质、覆盖层蒸发；此前目录约695 KB。 `现场采样 / 实测` `需申请` `Field measurement tables (format unverified)`
- <a id="dataset-nanjing-flyash-landfill"></a>[南京固化飞灰填埋场岩土与化学特性 (Nanjing solidified fly ash landfill geotechnical properties)](https://data.mendeley.com/datasets/w9bytmcp6v/2) — 实际填埋场静力触探及固化飞灰样品试验，填埋龄期0、1、3、6、11个月，渗透、强度及持水性。 `现场采样 / 实测` `公开数据入口` `Research data; test curves` · [论文 / 相关来源](https://doi.org/10.1016/j.enggeo.2019.04.019)
- <a id="dataset-epa-lmop"></a>[美国填埋场与填埋气项目清单 (EPA LMOP Landfill Technical Data)](https://www.epa.gov/lmop/landfill-technical-data) — 美国2600多座生活垃圾填埋场状态、容量、存量、气体收集与能源项目。 `监管业务 / 行政记录` `数据平台` `XLSX`
- <a id="dataset-ohio-leachate"></a>[俄亥俄州填埋场渗滤液量及面积 (Ohio MSW Landfill Leachate Volumes and Surface Areas)](https://data.mendeley.com/datasets/rmn843c3bk/4) — 俄亥俄州填埋场月度渗滤液量、场地标识、面积和管理方式。 第4版增加图表支撑工作簿，同一资源仅计一次。 `监管业务 / 行政记录` `公开数据入口` `CSV; XLSX` · [论文 / 相关来源](https://www.sciencedirect.com/science/article/pii/S2352340923000793)
- <a id="dataset-etlf-gas"></a>[异常升温填埋场填埋气特征 (Elevated-temperature landfill gas characteristics)](https://catalog.data.gov/dataset/elevated-temperature-landfill-gas-characteristics) — 多个异常升温填埋场气井监测值；运营方上报州监管部门、EPA进行二次分析，并非EPA原始遥测。 `监管业务 / 行政记录` `公开数据入口` `XLSX` · [论文 / 相关来源](https://doi.org/10.23719/1527938)
- <a id="dataset-leachate-sbr"></a>[垃圾渗滤液中试SBR长期硝化数据 (Long-Term Pilot SBR Nitrification of Landfill Leachate (V2))](https://data.mendeley.com/datasets/269yr8p4ch/2) — 61周中试SBR运行、渗滤液水质、氧化速率及微生物测序数据。 `工程 / 中试试验` `公开数据入口` `XLSX` · [论文 / 相关来源](https://doi.org/10.1016/j.jwpe.2024.106895)
- <a id="dataset-leachate-ammonia"></a>[渗滤液两级吹脱氨回收 (Integrated Two-Stage Stripping for Ammonia Recovery from Landfill Leachate)](https://data.mendeley.com/datasets/nr56kpzz4s/1) — 二氧化碳吹脱动力学、氨吹脱优化、GC-MS及运行成本的实验和模型图表数据。 `混合数据` `公开数据入口` `XLSX`
- <a id="dataset-nbs-leachate-pfas-ghg"></a>[中国生活垃圾渗滤液新污染物与温室气体研究系列 (China landfill leachate PFAS, antibiotics and greenhouse gas research family)](https://www.nbsdc.cn/general/dataDetail?id=69dbc189f175606608ebb481&type=1) — 全国代表性设施PFAS、苏州盛泽现场监测、工艺效果、迁移模型与情景分析；主档295.78 MB/30文件，另两项关联发布不重复计数、不累加大小。 `混合数据` `需申请` `XLSX; PDF; PNG; DFSU; DOCX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.OsWf2pDi) · [关联发布 1](https://www.nbsdc.cn/general/dataDetail?id=69dbc18bf175606608ebb486&type=1) · [关联发布 2](https://www.nbsdc.cn/general/dataDetail?id=69dbc18af175606608ebb483&type=1)
- <a id="dataset-us-landfill-methane"></a>[美国填埋场甲烷羽流与排放估计 (Quantifying Methane Emissions from United States Landfills)](https://zenodo.org/records/10642570) — 航空遥感甲烷羽流图像、掩膜和事件表；关联EPA表含反演排放率及不确定性。 `整理汇编 / 衍生数据` `公开数据入口` `GeoTIFF; CSV; XLSX` · [论文 / 相关来源](https://catalog.data.gov/dataset/dataset-for-science-2024-publication)
- <a id="dataset-global-hsi-methane"></a>[全球固废甲烷超级排放源 (Global Identification of Solid Waste Methane Super Emitters)](https://zenodo.org/records/13643544) — 卫星高光谱反演、填埋场排放时序及图像，排放率属于反演估计。 `整理汇编 / 衍生数据` `公开数据入口` `CSV; NetCDF; images` · [论文 / 相关来源](https://doi.org/10.1021/acs.est.4c14196)
- <a id="dataset-ghgsat-landfill"></a>[全球填埋场GHGSat羽流观测 (GHGSat Global Landfill Plume Dataset)](https://zenodo.org/records/16641834) — GHGSat卫星羽流检测与未检测记录，用于填埋场排放不确定性研究。 `整理汇编 / 衍生数据` `公开数据入口` `CSV` · [论文 / 相关来源](https://www.nature.com/articles/s41586-025-09683-8) · [DOI: 10.1038/s41586-025-09683-8](https://doi.org/10.1038/s41586-025-09683-8)
- <a id="dataset-china-landfill-mining"></a>[中国填埋场开采资源化策略数据 (Strategic Landfill Mining in China – Research Data)](https://zenodo.org/records/17068980) — 中国填埋场开采经济环境权衡的图表源数据，非场地原始采样；后续版本见原记录。 `整理汇编 / 衍生数据` `公开数据入口` `data archive`
- <a id="dataset-leachate-isotopes"></a>[填埋场渗滤液渗漏稳定同位素数据库 (Stable Isotopes for Localizing Landfill Leachate Leaks)](https://data.mendeley.com/datasets/bmf3snst4p/1) — 12个已发表填埋场案例汇编380条稳定同位素、污染指标、水化学及采样背景数据。 `整理汇编 / 衍生数据` `公开数据入口` `XLSX`

<a id="recycling"></a>
## 资源回收与再生利用工艺

- <a id="dataset-plastic-pyrolysis"></a>[混合废塑料催化热解实验 (Optimization of Pyrolysis Processes for Mixed Plastic Waste (V3))](https://data.mendeley.com/datasets/zjkmpf5hfz/3) — 利马大学16次混合PET/HDPE催化热解实验及模拟优化资料。 `实验室实验` `公开数据入口` `data archive`
- <a id="dataset-co-hydropyrolysis"></a>[木材与聚乙烯协同加氢热解 (Chilean Oak and Polyethylene Co-Hydropyrolysis)](https://data.mendeley.com/datasets/6xb48vg9rb/1) — 木质生物质与LDPE/HDPE催化及非催化热转化实验设计数据。 `实验室实验` `公开数据入口` `tabular`
- <a id="dataset-battery-blackmass"></a>[废锂离子电池黑粉表征 (NMC Black Mass Characterization)](https://zenodo.org/records/14918160) — 退役锂离子电池NMC黑粉材料表征、图表及计算数据。 `实验室实验` `公开数据入口` `data archive`
- <a id="dataset-recycled-cells"></a>[回收18650电池性能表征 (CERBEA 18650 Recycled Cell Characterization)](https://zenodo.org/records/14878726) — 360只回收18650锂电池电性能及外观记录。 `实验室实验` `公开数据入口` `tabular; images`
- <a id="dataset-sludge-pyrolysis"></a>[污泥热解动力学与燃料产物 (Sewage Sludge Pyrolysis Kinetics and Biofuel Data)](https://data.mendeley.com/datasets/r4tb4nbsbc/1) — 污泥热解热重数据、炭产物XRF及非冷凝气体表征。 `实验室实验` `公开数据入口` `tabular`
- <a id="dataset-pet-mfa"></a>[美国PET回收物质流与分选核算 (US PET Recycling Material Flows and MRF Calculations)](https://catalog.data.gov/dataset/recycling-of-plastics-in-the-united-states-data-for-pet-flows-for-material-flow-analysis-a) — PET物质流、分选厂及再生厂计算的两套表格，非原始运行遥测。 `整理汇编 / 衍生数据` `数据平台` `XLSX`
- <a id="dataset-copyrolysis-condensation"></a>[生物质与塑料共热解产油数据 (Bio-Oil Yield from Biomass and Plastic Co-Pyrolysis (V2))](https://data.mendeley.com/datasets/46935ny6vz/2) — 原料组成、热解工况与不同冷凝条件下生物油产率的建模数据。 `模型 / 仿真 / 推算清单` `公开数据入口` `tabular`
- <a id="dataset-neodymium-flows"></a>[产品钕资源循环及物质流参数 (Neodymium Life Cycle and Material Flow Assumptions)](https://zenodo.org/records/8370118) — 欧洲钕物质流模型输入，含产品寿命、钕含量、部件质量及报废流向。 `模型 / 仿真 / 推算清单` `公开数据入口` `ODS`

<a id="residue"></a>
## 灰渣、炉渣与工业固废

- <a id="dataset-zurich-ash-monitoring"></a>[瑞士生活垃圾焚烧底渣长期监测 (Swiss MSWI bottom ash long-term monitoring)](https://doi.org/10.1016/j.dib.2020.106261) — 瑞士六座焚烧厂十年期月度混合样品、化学组分与浸出检测资料；论文附表。 `现场采样 / 实测` `公开数据入口` `XLSX` · [论文 / 相关来源](https://doi.org/10.1016/j.wasman.2020.07.038)
- <a id="dataset-poland-fly-ash"></a>[波兰南部垃圾焚烧飞灰关键元素 (Critical elements in MSWI fly ash, Southern Poland)](https://github.com/MonikaChu/CriticalElementsFlyAshMSWI_SouthernPoland) — 焚烧飞灰关键元素分析实测数据，30个样品、24个分析变量。 `现场采样 / 实测` `公开数据入口` `Tabular data` · [论文 / 相关来源](https://doi.org/10.3390/pr14193061)
- <a id="dataset-nbs-jiaxing-material-characterization"></a>[嘉兴垃圾理化与焚烧重金属实测系列 (Jiaxing waste thermochemical and heavy-metal characterization family)](https://www.nbsdc.cn/general/dataDetail?id=66606fc9195d266d328f4376&type=1) — 2021年8月清华及嘉兴康恒采样，工业/元素/热重分析（摘要约80 MB）；关联重金属实测覆盖垃圾及焚烧产物，同工程可能重叠。 `现场采样 / 实测` `需申请` `Thermochemical measurements; Python database; metal analysis` · [论文 / 相关来源](https://www.nbsdc.cn/general/dataDetail?id=66606fcb195d266d328f4382&type=1)
- <a id="dataset-taiwan-bottom-ash"></a>[台湾焚烧厂底渣原始检测 (Taiwan incinerator bottom ash test records)](https://data.moenv.gov.tw/en/dataset/detail/FAC_S_07) — 底渣检测日期与申报日期、设施名称、重金属和二噁英检测结果；平台按月更新。 `监管业务 / 行政记录` `数据平台` `CSV; JSON; XML`
- <a id="dataset-taiwan-flyash-stabilized"></a>[台湾焚烧厂飞灰稳定化检测 (Taiwan stabilized fly ash test records)](https://data.gov.tw/dataset/88283) — 稳定化飞灰重金属、二噁英与抗压强度检测值，含设施、申报和检测日期；按月更新。 `监管业务 / 行政记录` `数据平台` `CSV; JSON; XML`
- <a id="dataset-global-tailings"></a>[全球尾矿库信息平台 (Global Tailings Portal)](https://tailing.grida.no/) — 运营方披露的1,800余处尾矿设施清单，含位置、储存和风险属性；非实时监测。 `监管业务 / 行政记录` `数据平台` `Interactive database` · [论文 / 相关来源](https://tailing.grida.no/about)
- <a id="dataset-mswi-ash-epma"></a>[焚烧炉渣EPMA和XRD数据 (MSWI Bottom Ash EPMA and XRD Data)](https://data.mendeley.com/datasets/8prbtpdstm/1) — 焚烧底渣电子探针微区分析、XRD及矿物/化学相组成。 `实验室实验` `公开数据入口` `EPMA; XRD` · [论文 / 相关来源](https://doi.org/10.1016/j.hazadv.2026.101134)
- <a id="dataset-bottom-ash-soil"></a>[焚烧底渣流态固化土力学实验 (MSWI Bottom Ash Premixed Fluidized Solidified Soil)](https://data.mendeley.com/datasets/gkc753r7xm/1) — 复合焚烧底渣预拌流态固化土力学性质测试。 `实验室实验` `公开数据入口` `tabular`
- <a id="dataset-coal-biomass-ash"></a>[生物质与煤燃烧灰渣性质 (Fly and Bottom Ash from Biomass and Coal)](https://zenodo.org/records/20034038) — 炉排炉与流化床生物质、煤飞灰和底灰性质，用于建材利用评价。 `实验室实验` `公开数据入口` `data archive`
- <a id="dataset-low-clinker-cement"></a>[粉煤灰及矿渣低熟料胶凝体系 (Low-Clinker Ternary Cementitious Systems with Fly Ash and Slag)](https://zenodo.org/records/18758773) — 粉煤灰、高炉矿渣低熟料胶凝体系性能及水化实验数据。 `实验室实验` `公开数据入口` `data archive`
- <a id="dataset-china-bottom-ash-ctgan"></a>[中国垃圾焚烧底渣检测与CTGAN扩增 (MSWI bottom ash measurements and CTGAN augmentation)](https://github.com/JiayueZZZ1016/BA-CTGAN-ML) — 仓库提供底渣实测表格和独立CTGAN生成数据；原始测量与合成扩增必须区分。 `混合数据` `公开数据入口` `XLSX; CSV`
- <a id="dataset-flyash-dioxin"></a>[飞灰低温热处理二噁英文献数据 (Fly Ash Dioxin Thermal Treatment ML Dataset)](https://data.mendeley.com/datasets/btdthtxhp2/1) — 12篇文献整理102条飞灰低温热处理样本，含组成、工况及二噁英相关数据。 `整理汇编 / 衍生数据` `公开数据入口` `tabular`
- <a id="dataset-futuram-ash-slag-sludge"></a>[FUTURAM灰渣及污泥组分 (FUTURAM ash, slag and sludge composition)](https://doi.org/10.5281/zenodo.20340605) — 文献标准化汇编：8,546个数据点、518个样品、183个来源、11类工业废物流；非单厂连续监测。 `整理汇编 / 衍生数据` `公开数据入口` `Tabular data` · [论文 / 相关来源](https://www.sciencedirect.com/science/article/pii/S2352340926009613)

<a id="construction"></a>
## 建筑与拆除垃圾

- <a id="dataset-beijing-cwd-landfills"></a>[北京建筑垃圾堆填场遥感影像 (Beijing construction and demolition waste landfill imagery)](https://zenodo.org/records/10686118) — 北京市昌平、大兴建筑垃圾堆填场真实高分辨率卫星影像及标注，用于遥感分割。 `现场采样 / 实测` `公开数据入口` `ZIP; images` · [论文 / 相关来源](https://doi.org/10.1038/s41597-024-03240-0)
- <a id="dataset-brazil-cdw-landfill-geotech"></a>[巴西建筑拆除垃圾填埋场岩土工程数据 (Brazil construction and demolition waste landfill geotechnical data)](https://data.mendeley.com/datasets/j2pprx5w8d/1) — 实际建筑垃圾堆填场踏勘、动力触探、渗透性、五条测线表观电阻率及粒度分析。 `现场采样 / 实测` `公开数据入口` `Geophysical/geotechnical measurements`
- <a id="dataset-codd"></a>[建筑拆除垃圾视觉检测 (Construction and Demolition Waste Object Detection Dataset (CODD V3))](https://data.mendeley.com/datasets/wds85kt64j/3) — 3129张RGB、16545个标注对象、10类建筑垃圾，适合检测和分割；受控分选平台。 `实验室实验` `公开数据入口` `images; boxes; masks` · [论文 / 相关来源](https://doi.org/10.1016/j.wasman.2024.02.017)
- <a id="dataset-recycled-concrete"></a>[再生骨料混凝土抗压实验 (Experimental Recycled Aggregate Concrete Dataset (V2))](https://data.mendeley.com/datasets/5wkxzmzwnz/2) — 188种混凝土实验配合比，以再生骨料抗压强度预测为目标。 `实验室实验` `公开数据入口` `tabular`
- <a id="dataset-cdw-tracking"></a>[建筑垃圾运动输送带跟踪 (Construction and Demolition Waste Dynamic Tracking Dataset)](https://zenodo.org/records/17447590) — 受控实验室运动输送带采集1630张高分辨率建筑垃圾图像。 `实验室实验` `公开数据入口` `images; models`
- <a id="dataset-nbs-demolition-recycling"></a>[拆除垃圾现场模块化处置与高品质再生产品开发及应用 (Modular on-site demolition waste treatment and recycled products)](https://www.nbsdc.cn/general/dataDetail?id=6a96f68cf17560735848d365&type=1) — 42个子集，涉及拆除垃圾、预处理、智能识别、再生混凝土、材料及工程验证；602.28 MB、1520文件含软件及报告。 `混合数据` `需申请` `Mixed files (data, reports, images, software)` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.FoCuVyg1)
- <a id="dataset-cdw-stock-flow"></a>[建筑垃圾存量流量与资源回收模型 (FutuRaM Construction and Demolition Waste Stock and Flow)](https://zenodo.org/records/20592828) — 建筑拆除垃圾存量、流量及回收模型结果，关联建筑组分输入。 `模型 / 仿真 / 推算清单` `公开数据入口` `data archive` · [论文 / 相关来源](https://zenodo.org/records/20121343)
- <a id="dataset-mmcdwaste"></a>[混合建筑垃圾多标签数据 (MM-CDWaste)](https://zenodo.org/records/17874659) — 4786张高分辨率、9类混合建筑垃圾图像；Zenodo文件受限。 `类型待核实` `需申请` `images`

<a id="hazard"></a>
## 危险废物、医疗废物与电子废物

- <a id="dataset-nbs-antibiotic-residue-demo"></a>[抗生素菌渣无害化处理与资源化利用示范工程 (Antibiotic residue clean treatment demonstration)](https://www.nbsdc.cn/general/dataDetail?id=66607259195d266d328f4e81&type=1) — 衡水示范工程单线1.65万吨/年，环评、检测报告及运行台账；48.22 MB、27文件，未确认连续时序。 `工程运行报表 / 台账` `需申请` `JPG; PDF; PNG; DOCX` · [论文 / 相关来源](https://cstr.cn/16666.11.nbsdc.asCyeWY4)
- <a id="dataset-epa-rcra"></a>[美国危险废物双年度监管数据 (EPA RCRA Hazardous Waste Biennial Report)](https://rcrapublic.epa.gov/rcra-hwip/data-access/filter-datasets/details/9) — 危废产生、处理、转移及接收监管申报，提供历史报告数据表。 `监管业务 / 行政记录` `数据平台` `ZIP; CSV` · [论文 / 相关来源](https://usepa.github.io/hwip/data/downloads-help/)
- <a id="dataset-epa-emanifest"></a>[美国EPA危险废物电子联单 (US EPA hazardous waste electronic manifest)](https://rcrapublic.epa.gov/rcra-public-export/?outputType=CSV) — 真实危废转移联单、运输者、废物明细、拒收等表；通常延迟90日公开并有例外，有别于双年度报告。 `监管业务 / 行政记录` `数据平台` `CSV; fixed-width ZIP` · [论文 / 相关来源](https://www.epa.gov/e-manifest/frequent-questions-about-e-manifest)
- <a id="dataset-medical-waste"></a>[医疗废物RGB与立体图像 (Medical-Waste-4.0)](https://zenodo.org/records/7709001) — 医疗废物初分的RGB及双目图像，含手套、纱布、防护用品等。 `实验室实验` `公开数据入口` `RGB; stereo images` · [论文 / 相关来源](https://github.com/cnr-isti-silab/Medical-Waste-4.0-Dataset)
- <a id="dataset-etid"></a>[电子废物识别图像集 (E-Tadweer Image Dataset (ETID))](https://data.mendeley.com/datasets/bndsgcspbx/1) — 整合公开场景电子废物图像与智能回收终端采集图像，需注意与来源数据重叠。 `混合数据` `公开数据入口` `images`
- <a id="dataset-global-ewaste"></a>[全球电子废物统计 (Global E-waste Statistics Partnership)](https://globalewaste.org/) — 各国家地区电子废物产生、收集和回收指标，含统计与估算。 `混合数据` `数据平台` `data portal`
- <a id="dataset-china-covid-medical"></a>[中国城市COVID-19医疗废物数据 (Chinese city-level COVID-19 medical waste dataset)](https://github.com/logiczhl/COVID-19-Medical-Waste-Dataset) — 343个城市医疗废物产生量、处置能力及疫情检测等输入数据；含应急能力估算，非设施实时监测。 `混合数据` `公开数据入口` `XLSX` · [论文 / 相关来源](https://www.nature.com/articles/s41893-025-01550-8) · [DOI: 10.1038/s41893-025-01550-8](https://doi.org/10.1038/s41893-025-01550-8)

<a id="environment"></a>
## 环境监测与垃圾堆放识别

- <a id="dataset-aerialwaste"></a>[非法垃圾堆放遥感图像 (AerialWaste (V3))](https://zenodo.org/records/12607190) — 11700余张航拍遥感图像，含垃圾堆放判断、多标签及部分定位掩膜。 `现场采样 / 实测` `公开数据入口` `images; JSON; masks` · [论文 / 相关来源](https://github.com/rnt-pmi/AerialWaste)
- <a id="dataset-taco"></a>[自然场景垃圾检测与分割 (TACO: Trash Annotations in Context)](https://github.com/pedropro/TACO) — 道路、海滩、林地等自然场景废弃物人工标注图像与层级分类。 `现场采样 / 实测` `公开数据入口` `images; annotations` · [论文 / 相关来源](https://zenodo.org/records/3587843)
- <a id="dataset-uavvaste"></a>[无人机低空垃圾识别 (UAVVaste)](https://github.com/PUTvision/UAVVaste) — 低空无人机散落垃圾图像，含检测和分割标注。 `现场采样 / 实测` `公开数据入口` `images; COCO` · [论文 / 相关来源](https://www.mdpi.com/2072-4292/13/5/965)
- <a id="dataset-la-illegal-dumping"></a>[洛杉矶非法倾倒及废物清理工单 (Los Angeles abandoned waste collection activity)](https://catalog.data.gov/dataset/lasan-solid-resources-abandoned-waste-collection-activity) — 市政环卫非法倾倒、大件、电子废物及金属家电清理服务记录；目录末次更新2020-11-30。 `监管业务 / 行政记录` `公开数据入口` `CSV; JSON; XML` · [论文 / 相关来源](https://data.lacity.org/d/97ra-aqza)
- <a id="dataset-taizhou-field-optical"></a>[台州固废遥感与现场核实点位 (Taizhou field-verified solid waste inventory and optical benchmark)](https://data.mendeley.com/datasets/353mxrnnjz/1) — 278个现场核实点位；6000张来自四套既有数据的整合图像、8033标注框；原图许可需分别核对。 `混合数据` `公开数据入口` `Images; YOLO/COCO annotations; tables`
- <a id="dataset-macroplastics"></a>[全球大塑料污染排放清单 (Local-to-Global Macroplastic Pollution Inventory)](https://doi.org/10.5061/dryad.8cz8w9gxb) — 基于模型的空间化塑料垃圾产生、收运、散落及露天焚烧排放清单。 `模型 / 仿真 / 推算清单` `公开数据入口` `data archive` · [论文 / 相关来源](https://www.nature.com/articles/s41586-024-07758-6) · [DOI: 10.1038/s41586-024-07758-6](https://doi.org/10.1038/s41586-024-07758-6)

<a id="lca"></a>
## 生命周期评价、物质流与碳排放

- <a id="dataset-kiln-coprocess-lca"></a>[工业窑炉协同处置城市固废LCA (Chinese Industrial Kiln Co-Processing MSW LCA)](https://nbsdc.cn/general/dataDetail?id=67424119195d262b8b446a81&type=1) — 示范工程生产数据与文献构建的本土化工业窑炉协同处置生命周期清单。 `混合数据` `数据平台` `data archive`
- <a id="dataset-oecd-plastic-flows"></a>[OECD 塑料废物流估算 (OECD Plastic Waste Estimates)](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ENV.EEI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_PW%40DF_PW&df%5Bvs%5D=1.0&lc=en) — 1990—2019年15个全球区域塑料废弃物及末端处置流向模型估算。 `模型 / 仿真 / 推算清单` `数据平台` `SDMX; CSV`
- <a id="dataset-china-city-decarbon"></a>[中国277城市固废碳排放与转型 (City-Specific MSW Decarbonization Pathways in China)](https://zenodo.org/records/22045578) — 2023年中国277城市分处理路径温室气体排放估算与设施转型研究。 Zenodo文件受限。 `模型 / 仿真 / 推算清单` `需申请` `data archive`
- <a id="dataset-food-waste-lci"></a>[美国厨余处理生命周期清单工具 (EPA Food Waste Management LCI Tool)](https://catalog.data.gov/dataset/food-waste-management-life-cycle-inventory-tool-v1-0-0) — 参数化Excel清单覆盖厨余厌氧消化、堆肥、焚烧及填埋，非运行时序。 `模型 / 仿真 / 推算清单` `数据平台` `XLSX; ZIP` · [论文 / 相关来源](https://doi.org/10.1016/j.dib.2024.111174)
- <a id="dataset-msw-lci"></a>[固废管理过程生命周期清单 (Life Cycle Inventories of Waste Management Processes)](https://doi.org/10.1016/j.dib.2018.05.067) — 论文附录Excel含收运、分选、回收、热处理及回收物料清单与假设。 `模型 / 仿真 / 推算清单` `公开数据入口` `XLSX supplement` · [论文 / 相关来源](https://www.research-collection.ethz.ch/entities/publication/60128b57-547b-4e1b-b705-898aa3ac8bc9) · [DOI: 10.1016/j.dib.2018.05.067](https://doi.org/10.1016/j.dib.2018.05.067)
- <a id="dataset-plastic-lci"></a>[塑料废物处理生命周期清单 (Life-Cycle Inventory for Plastic Waste Treatment)](https://doi.org/10.5281/zenodo.16728644) — 塑料回收、焚烧、填埋、露天处置及跨境运输的统一生命周期清单。 `模型 / 仿真 / 推算清单` `公开数据入口` `data archive`
- <a id="dataset-japan-wte-carbon"></a>[日本垃圾焚烧碳捕集利用路径 (Japan MSWI Carbon Management Pathways)](https://zenodo.org/records/21830688) — 日本焚烧设施13种CO2管理路径及不同供电区域的模型数据和代码。 `模型 / 仿真 / 推算清单` `公开数据入口` `data; code`

<a id="related"></a>
## 相关资源

关联项目：[smart-water-datasets](https://github.com/ZhengyuWang42/smart-water-datasets)。
- [来源核查](docs/source-review.md)
- [机器可读目录 / data dictionary](docs/data-dictionary.md)
- [高质量数据集建设路径](docs/dataset-roadmap.md)
- [关联资源与文件级去重核查](docs/deduplication-v0.4.0.md)

<a id="contribute"></a>
## 使用与贡献

请通过原始来源获取数据并引用。欢迎补充有明确出处的数据集，尤其是真实工程运行数据。详见 [贡献指南](CONTRIBUTING.md) 与 [更新日志](CHANGELOG.md)。
