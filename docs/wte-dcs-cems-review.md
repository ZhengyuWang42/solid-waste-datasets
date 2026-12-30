# Waste-to-energy DCS / CEMS source review · 垃圾焚烧真实运行数据专项核查

Reviewed / 核查日期：2026-12-30

[Full catalog](../README.md) · [专项 CSV](../data/wte-operational-sources.csv) · [专项 JSON](../data/wte-operational-sources.json) · [Source review](source-review.md)

## 1. 核查范围与获取方法 / Scope and retrieval

本轮聚焦真实运行、工程试验和实际 CEMS 披露。国家基础学科公共科学数据中心（NBS，项目归档库）的 16 个独立发布条目已查看原始详情及文件目录；其中 13 项新增，3 项修订。另新增 3 个境外运营方报表或在线公示入口。全国自动监测公开平台作为既有资源保留在专项表中，不重复计数。

- **NBS 实际入口**：下表链接即原始数据详情，持久标识为对应 CSTR。页面提供文件列表及「加入购物车」入口；未登录点击代表性条目时提示需注册或登录。登录后的申请、审批、下载及文件内容未实测，不应视为免登录直链或已经下载。
- 许可：16 个 NBS 条目页面链接标注 CC0 1.0；仍须遵循实际获取权限和平台流程。未对文件内第三方权利逐项审查。
- 规模：NBS 原页面显示的整个发布包大小和文件数量，不是解压后大小、有效时间点数或焚烧单行业子集大小。
- 频率：区分设备采集或传输间隔、实际公开行间隔、平均窗口和报表更新周期。未披露时明确标为未知，而非从行数或项目名称强推。
- 原始文件未下载，未核对真实时间戳、列名、缺测率或跨包逐样本重复。

The focused catalog covers real plant historian/process data, controlled full-scale field tests, and operator/regulatory disclosure. NBS detail pages and file directories (not data contents) were checked. Sign-in is required for the cart/retrieval flow; final authorization and delivery were not tested. Published archive size is not decompressed size. Acquisition or transmission intervals are not necessarily the released row interval; reporting frequency is not measurement frequency.

## 2. 核心过程与排放数据 / Priority DCS and emissions resources

| 原始数据入口 / Source | 规模 / Size and files | 时间范围 / Period | 采集 → 发布 / Acquisition → released | 核查要点 |
| --- | --- | --- | --- | --- |
| [浙江大学炉排炉与循环流化床 DCS](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) | 648.06 MB；3 | CFB 2021-01-08–28；炉排 2021-05-18–06-07 | MODBUS RTU 500 ms 传输 → 存档时间步未知 | 130 t/h 蒸汽循环流化床225测点；750 t/d炉排炉201测点；2个RAR、说明DOCX |
| [北京鲁家山焚烧过程](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) | 1022.08 KB；1 XLSX | 2024-03-10–13 | 未注明 → 60 s | 5761时间点、20变量 |
| [北京鲁家山烟气污染物](https://www.nbsdc.cn/general/dataDetail?id=69a705b2195d2650b5d799cf&type=1) | 1.61 MB；1 XLSX | 2024-03-10–12 | 未注明 → 1 min | NOx、SO2、CO、HCl及辅助变量 |
| [北京鲁家山数字孪生](https://www.nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799cb&type=1) | 9.12 MB；1 XLSX | 2024-03-10–12 | 未注明 → 1 min | DCS、烟气实测及线性插值；非纯模拟 |
| [北京高安屯 CO](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) | 1.04 MB；1 XLSX | 2023年3月某日 | 1 s → 5 min均值、剔除异常 | CO+过程变量 |
| [北京高安屯烟气氧量](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) | 61.49 KB；1 XLSX | 2021年3月某日16 h | 1 s → 60 s均值、过滤 | 857样本、6关键变量 |
| [北京高安屯炉膛温度](https://www.nbsdc.cn/general/dataDetail?id=69a705ad195d2650b5d799c3&type=1) | 63.97 KB；1 XLSX | 2021年某日 08:00–24:00 | 1 s → 平均、异常及缺失值处理；发布间隔未知 | 857样本、6特征变量 |
| [北京高安屯 CO2](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) | 31.33 KB；1 XLSX | 2021年3月某日 08:00–20:00 | 1 s → 平均对齐；发布间隔未知 | 720样本；不能把名义1分钟当作已核实 |
| [火电与垃圾焚烧烟气排放在线监控](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) | 503.6 MB；211 | 未公布 | 未公布 | 已核实垃圾焚烧与火电目录分开；焚烧分支7个烟气监测点子目录，含DCS炉温及多种烟气变量；503.6 MB是全包 |
| [赣州中国恩菲3号炉烟气数据库](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd0bb16e07b0603a824&type=1) | 7.01 MB；2（ACCDB、DOCX） | 未公布 | 实时监测，间隔未公布 | 颗粒物、SO2、CO、NOx等 |
| [1000 t/d流化床示范工程试运行](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) | 57.52 KB；2 | 未公布 | 未注明 → 小时记录、班次累计 | 控制系统汽水、燃烧、氧量、烟气、给料、出渣 |

## 3. 工程报表与受控试验 / Actual reports and controlled industrial trials

| 数据入口 | 规模 | 实际数据类型及频率 |
| --- | --- | --- |
| [三河与嘉兴稳定运行](https://www.nbsdc.cn/general/dataDetail?id=66606fd0195d266d328f4395&type=1) | 24.45 MB；90 | 两座示范厂超3个月稳定运行报表，生产/水处理日报，热值、发电、蒸汽等；日内分辨率未知 |
| [600 t/d炉排炉多种有机固废协同焚烧](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd2bb16e07b0603a834&type=1) | 5.25 MB；3 | 实际工程污泥、沼渣等掺烧受控试验；配比、炉排、一二次风；间隔未知 |
| [吴江扩建工程锅炉汽机性能](https://www.nbsdc.cn/general/dataDetail?id=64edc8e1bb16e07753c356e4&type=1) | 36.11 KB；2 | 实际工程性能测试，汽轮机/锅炉效率、烟气排放；非连续时间序列 |
| [源头分类工业有机固废协同焚烧](https://nbsdc.cn/general/dataDetail?id=66606fd7195d266d328f43b5&type=1) | 4.9 MB；18 | 0/10/20%掺烧，原料、热值、工况、NOx/SO2/HCl及二噁英等污染物；非日常连续DCS |
| [嘉兴嘉源康恒1号炉酸性气体测量](https://nbsdc.cn/general/dataDetail?id=66606fca195d266d328f437e&type=1) | 26.95 KB；2 | 2021-08-09–12，省煤器后与布袋前后HF/HCl工况采样；非连续CEMS |

All persistent identifiers, publisher-listed file evidence, access paths, scope and uncertainty fields are in the [structured table](../data/wte-operational-sources.json).

## 4. 境外真实排放及监管公开 / Overseas plant disclosures

| 入口 | 采集 / 公开频率 | 获取边界 |
| --- | --- | --- |
| [加拿大 Metro Vancouver WtE 报告](https://metrovancouver.org/services/solid-waste/reports-and-operational-certificate)；[连续监测页面](https://metrovancouver.org/services/solid-waste/continuous-environmental-monitoring-data) | 3台炉，历史日均值按月公布；在线最新30分钟和24小时均值 | 报告栏目已核实；历史半小时批量下载、报表文件总量未核实 |
| [英国 Beddington ERF](https://www.beddingtonerf.info/emissions-archive.html) | 现场10秒测量，10分钟监管平均；每月两次PDF报告 | 官方报告入口确认，JS加载归档；未验证各PDF内时间分辨率、文件总量，不是10秒公开数据 |
| [爱尔兰 Dublin WtE](https://dublinwastetoenergy.ie/emissions-data/) | 两台炉DCS炉温、前一日30分钟排放均值、历史日均 | 实际网页表格已核实；无批量历史文件入口确认，临时数据未完成最终质控，运营方明确不应在出版文件中使用 |
| [中国内地垃圾焚烧自动监测公开平台](https://xxgk.envsc.cn/)（既有） | 五类烟气污染物日均值、另有炉温曲线及标记 | 全国监管查询，非完整秒级DCS历史库；不重复收录 |

These are real monitoring disclosures, not full high-frequency historian downloads. Vancouver's current table is dynamically populated; report file contents have not been inspected. Beddington's 10-second measurement rate is not the confirmed released resolution. Dublin's provisional data has an explicit publication-use limitation; it is listed for discovery, not as research-ready data.

## 5. 去重与暂不收录 / Deduplication and deferred leads

- 鲁家山三份发布档：CSTR、文件名称及数据范围不同，但同厂2024年3月同期，可能存在交叉列和时间点；专项表共用 campaign 标识。数字孪生包含插值结果。不得将三包样本数直接相加。
- 高安屯2021年氧量、炉温、CO2：同厂、相近时间窗，尤其氧量和炉温同为857样本，尚未证明是否同日，标记潜在重复组；2023年CO属于不同年度发布。
- 503.6 MB混合行业档：更新既有条目，以原平台替代二级索引作为核查证据；不把火电算成焚烧数据，也不将同一档内监测点目录当成新独立数据集。
- 工程试验与常态DCS分开；三河/嘉兴运行报表与嘉兴工况实测存在潜在场地重合，但文件类型、项目目的不同。CSTR与详情页视为同一资源。
- 本轮未对下列线索计数：仅论文或请求授权、无已确认的可直接获取数据文件；实验室/小试或模拟数据；原始监测记录未核实到垃圾焚烧子集。

| 候选 / Lead | 暂不收录原因 / Reason |
| --- | --- |
| [Benchmark Operational Condition Multimodal Dataset Construction for MSWI (2026)](https://www.mdpi.com/2071-1050/18/5/2282) | 论文数据可用性声明要求联系通讯作者；没有公共文件入口 |
| [AI technique development for energy-efficient WtE (2024)](https://www.sciencedirect.com/science/article/pii/S2214157X2401102X) | 数据按申请提供，暂非公开下载档 |
| [Data mining of 713 Chinese MSWI factories](https://doi.org/10.1016/j.jenvman.2025.126219) | 论文报道大规模小时数据；未找到独立公共数据文件入口，未核验可用性声明 |
| [Reworld CEMS FAQ](https://www.reworldwaste.com/continuous-emissions-monitoring-system-faqs) | 运营方说明1分钟测量及日度披露；未确认具体焚烧厂历史文件下载入口 |
| [台湾固定污染源CEMS 6分钟](https://data.gov.tw/en/datasets/31968)、[15分钟](https://data.gov.tw/dataset/31969)、[1小时](https://data.gov.tw/dataset/31970) | 官方数据覆盖多类固定污染源，尚未核实垃圾焚烧厂对应管制编号及实际时序文件；不与既有焚化厂报告条目重复计数 |
| [嘉兴重金属测定](https://www.nbsdc.cn/general/dataDetail?id=66606fcb195d266d328f4382&type=1) | 1.56 MB、2文件；实际固废和焚烧产物/稳定化飞灰重金属采样，属于灰渣方向而非DCS/CEMS，本轮暂不纳入 |
| 火焰温度实验、0.3 MWth流化床小试、模拟资料 | 实验室或小试、仿真不满足本轮真实工程连续运行重点 |

以上去重属于发布条目与采集批次元数据层级，不代表原始文件逐行去重完成。真实工程运行档的时间戳、缺失情况、列和交叉重复须在取得文件后核验。
