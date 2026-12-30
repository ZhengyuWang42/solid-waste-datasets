# Business coverage matrix / 业务场景覆盖矩阵

v0.7.0 · [JSON](../data/coverage-matrix.json) · [CSV](../data/coverage-matrix.csv) · [Quality grades](data-quality-tiers.md) · [Roadmap](dataset-roadmap.md)

Each count is a distinct catalog source within that scenario, not sample count, completeness or fitness. Areas overlap; totals must not be added. Grades E describe data type; V describes verification evidence. Gap status is explicit for defined target requirements.
每行统计场景内不重复的资源，不代表原始数据样本数或场景已满足；不同场景和板块可共享同一资源。

| Area / 板块 | Scenarios / 场景 | Distinct resources / 关联资源 |
| --- | ---: | ---: |
| 源头与环卫收运 | 9 | 27 |
| 智能分类与分选 | 6 | 24 |
| 处理与安全处置 | 20 | 81 |
| 资源化利用 | 8 | 32 |
| 环境监测与监管 | 8 | 23 |
| 低碳与综合运营 | 4 | 24 |

## P0/P1 target requirements / 优先缺口

`metadata_match` = published metadata matches stated target, not independently validated bytes; `partial` = meaningful partial coverage; `gap` = exact target not verified.

| Priority | Target / 目标 | Status | Direct / 直接匹配 | Proxies / 参考 | Limitation / 限制 |
| --- | --- | --- | --- | --- | --- |
| P0 | 固废处理设备真实工况、故障、维修工单及失效标签同步时序 | gap | — | [ecotrace-kiambu](../README.md#dataset-ecotrace-kiambu) · [biogas-incidents-uk](../README.md#dataset-biogas-incidents-uk) · [dbfz-biogas-scr](../README.md#dataset-dbfz-biogas-scr) · [nbs-community-equipment](../README.md#dataset-nbs-community-equipment) · [nbs-food-demo](../README.md#dataset-nbs-food-demo) | 家庭级监测、事故汇编和试验数据不能替代工业设备全寿命运行记录。 |
| P0 | 独立厨余垃圾厌氧消化厂秒/分钟级多变量DCS/SCADA | gap | — | [muscatine-codigestion](../README.md#dataset-muscatine-codigestion) · [china-food-ad-7](../README.md#dataset-china-food-ad-7) · [farm-biogas](../README.md#dataset-farm-biogas) · [ecotrace-kiambu](../README.md#dataset-ecotrace-kiambu) · [nbs-food-demo](../README.md#dataset-nbs-food-demo) | 市政协同消化、抽样工艺指标、农场和家庭监测不能替代独立厨余厂高频DCS。 |
| P0 | 在运填埋场沉降、位移、孔压、降雨及安全事件长期同步原始监测 | gap | — | [maine-crossroads-stability](../README.md#dataset-maine-crossroads-stability) · [gijon-landfill-insar](../README.md#dataset-gijon-landfill-insar) · [chemung-landfill-settlement](../README.md#dataset-chemung-landfill-settlement) · [levin-landfill-settlement](../README.md#dataset-levin-landfill-settlement) · [nl-landfill-ert](../README.md#dataset-nl-landfill-ert) · [nl-landfill-cover-wieringermeer](../README.md#dataset-nl-landfill-cover-wieringermeer) · [quebec-landfill-cover](../README.md#dataset-quebec-landfill-cover) | 新增调查、卫星及工程监测档案；未确认连续孔压和位移及安全事件标签原始同步文件。 |
| P0 | 工业分选线吞吐量、设备状态、进出料纯度及拒收量同步时序 | gap | — | [england-materials-facilities-2025](../README.md#dataset-england-materials-facilities-2025) · [wales-materials-facilities](../README.md#dataset-wales-materials-facilities) · [nl-plastic-sorting-mfa](../README.md#dataset-nl-plastic-sorting-mfa) · [spectralwaste](../README.md#dataset-spectralwaste) · [weee-rgb-mass](../README.md#dataset-weee-rgb-mass) · [agpga-waste-grasp](../README.md#dataset-agpga-waste-grasp) | 季度抽样申报、图像与抓取数据仅覆盖局部任务，并非产线控制与纯度同步时序。 |
| P1 | 真实转运站按设施和物料的每日重量、车次 | metadata_match | [seattle-transfer-tons-trips](../README.md#dataset-seattle-transfer-tons-trips) | [nyc-disposal-flow-cost](../README.md#dataset-nyc-disposal-flow-cost) · [vilnius-waste-collection](../README.md#dataset-vilnius-waste-collection) · [lithuania-truck-gps](../README.md#dataset-lithuania-truck-gps) | 官方元数据满足日汇总目标；逐车时间戳、磅单仍缺失。 |
| P1 | 资源化工厂工况、产率、产品质量及物质能量平衡联动数据 | partial | — | [nl-plastic-sorting-mfa](../README.md#dataset-nl-plastic-sorting-mfa) · [nbs-demolition-recycling](../README.md#dataset-nbs-demolition-recycling) · [zurich-ash-monitoring](../README.md#dataset-zurich-ash-monitoring) · [battery-blackmass](../README.md#dataset-battery-blackmass) · [recycled-cells](../README.md#dataset-recycled-cells) | 组分实测、示范试验与产品检验有参考价值，尚未确认工况联动连续数据。 |
| P1 | 固废设施恶臭、H₂S/VOC历史监测及工况、气象关联 | partial | — | [hk-landfill-h2s](../README.md#dataset-hk-landfill-h2s) · [hk-sentx-environment-monitoring](../README.md#dataset-hk-sentx-environment-monitoring) · [etlf-gas](../README.md#dataset-etlf-gas) | 核实官方H₂S监测入口和场地报告，未核实历史原始导出、气象对齐及溯源标签。 |
| P1 | 中国大陆危废电子联单逐笔转移、运输及接收记录 | gap | — | [epa-emanifest](../README.md#dataset-epa-emanifest) · [epa-rcra](../README.md#dataset-epa-rcra) · [taiwan-hazardous-sludge-flow](../README.md#dataset-taiwan-hazardous-sludge-flow) | 美国逐笔联单导出和台湾地区汇总申报仅作参照，非大陆逐笔业务记录。 |
| P1 | 设施级物料、能耗、排放、维护及吨处理成本关联数据 | partial | — | [nyc-disposal-flow-cost](../README.md#dataset-nyc-disposal-flow-cost) · [nbs-wte-200-facilities](../README.md#dataset-nbs-wte-200-facilities) · [japan-waste-facilities](../README.md#dataset-japan-waste-facilities) · [taiwan-wte-monthly](../README.md#dataset-taiwan-wte-monthly) · [seattle-transfer-tons-trips](../README.md#dataset-seattle-transfer-tons-trips) | 已有运行统计与成本表，尚未核实完整同厂同周期KPI关联数据。 |

## 源头与环卫收运 / Source & sanitation collection

| Scenario / 场景 | Resources | E1 | E2 | E3 | E4 | E5 | EU | V1 | V2 | V3 | Request |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 垃圾产生量预测与规划 | 9 | 0 | 5 | 0 | 0 | 4 | 0 | 9 | 0 | 0 | 2 |
| 垃圾组分与热物性分析 | 7 | 0 | 3 | 0 | 0 | 4 | 0 | 7 | 0 | 0 | 3 |
| 垃圾桶满溢预测与清运需求 | 5 | 2 | 2 | 0 | 0 | 1 | 0 | 5 | 0 | 0 | 2 |
| 环卫车辆调度与收运事件识别 | 6 | 2 | 3 | 0 | 0 | 1 | 0 | 5 | 0 | 1 | 1 |
| 源头分类、智能称重与投放溯源 | 5 | 0 | 4 | 0 | 0 | 1 | 0 | 5 | 0 | 0 | 2 |
| 道路保洁与环卫作业覆盖 | 3 | 1 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 |
| 转运站物质流与下游处置物流 | 8 | 1 | 5 | 0 | 0 | 2 | 0 | 8 | 0 | 0 | 2 |
| 收运事件识别与履约核验 | 4 | 2 | 1 | 0 | 0 | 1 | 0 | 3 | 0 | 1 | 1 |
| 转运站称重与车次 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |

## 智能分类与分选 / Intelligent classification & sorting

| Scenario / 场景 | Resources | E1 | E2 | E3 | E4 | E5 | EU | V1 | V2 | V3 | Request |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 垃圾分类与光谱材质识别 | 9 | 0 | 3 | 1 | 4 | 1 | 0 | 9 | 0 | 0 | 1 |
| 工业输送带目标检测与分割 | 8 | 0 | 5 | 2 | 0 | 0 | 1 | 8 | 0 | 0 | 0 |
| 医疗废物与电子废物识别 | 4 | 0 | 0 | 1 | 1 | 2 | 0 | 4 | 0 | 0 | 0 |
| 分选进出料品质与纯度 | 5 | 0 | 2 | 1 | 0 | 2 | 0 | 4 | 1 | 0 | 0 |
| 机器人抓取与多模态识别 | 3 | 0 | 1 | 1 | 1 | 0 | 0 | 2 | 1 | 0 | 0 |
| 分选设备运行与健康状态 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |

## 处理与安全处置 / Treatment & safe disposal

| Scenario / 场景 | Resources | E1 | E2 | E3 | E4 | E5 | EU | V1 | V2 | V3 | Request |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 焚烧炉过程建模与运行优化 | 10 | 8 | 0 | 1 | 0 | 1 | 0 | 1 | 9 | 0 | 0 |
| 烟气污染物与二噁英分析 | 14 | 5 | 5 | 3 | 0 | 1 | 0 | 7 | 7 | 0 | 0 |
| 焚烧发电效率与设施对标 | 11 | 3 | 4 | 1 | 0 | 3 | 0 | 6 | 5 | 0 | 2 |
| DCS/CEMS关联建模与软测量 | 9 | 8 | 0 | 0 | 0 | 1 | 0 | 0 | 9 | 0 | 0 |
| 协同焚烧与示范工程运行试验 | 6 | 1 | 1 | 4 | 0 | 0 | 0 | 0 | 6 | 0 | 0 |
| 厌氧消化与产气预测 | 13 | 2 | 3 | 5 | 1 | 2 | 0 | 11 | 1 | 1 | 3 |
| 堆肥过程及产品质量 | 4 | 0 | 1 | 1 | 2 | 0 | 0 | 4 | 0 | 0 | 0 |
| 渗滤液产量、处理与渗漏 | 14 | 0 | 8 | 1 | 0 | 5 | 0 | 13 | 1 | 0 | 2 |
| 填埋气与甲烷监测 | 10 | 0 | 5 | 0 | 0 | 5 | 0 | 10 | 0 | 0 | 3 |
| 填埋场开采与区域资源化评估 | 2 | 0 | 1 | 0 | 0 | 1 | 0 | 2 | 0 | 0 | 0 |
| 填埋场异常升温诊断 | 3 | 0 | 2 | 0 | 0 | 1 | 0 | 3 | 0 | 0 | 0 |
| 设施设备性能、运行维护与故障指标 | 13 | 3 | 3 | 4 | 0 | 3 | 0 | 9 | 3 | 1 | 4 |
| 填埋场岩土安全、渗透与覆盖层监测 | 13 | 0 | 8 | 1 | 0 | 4 | 0 | 12 | 1 | 0 | 1 |
| 焚烧进料品质与协同处置特性 | 4 | 0 | 1 | 2 | 0 | 1 | 0 | 2 | 2 | 0 | 1 |
| 厌氧消化微生物与工艺性能预测 | 5 | 0 | 3 | 2 | 0 | 0 | 0 | 4 | 0 | 1 | 2 |
| 填埋场覆盖层水量平衡与渗透风险 | 4 | 0 | 1 | 1 | 0 | 2 | 0 | 3 | 1 | 0 | 0 |
| 厌氧消化高频时序与异常识别 | 4 | 2 | 0 | 1 | 0 | 1 | 0 | 3 | 1 | 0 | 2 |
| 设备状态评估、故障事件与泄漏诊断 | 6 | 2 | 0 | 1 | 0 | 3 | 0 | 4 | 2 | 0 | 0 |
| 填埋场沉降测量与内部水分诊断 | 8 | 0 | 3 | 1 | 0 | 4 | 0 | 7 | 1 | 0 | 0 |
| 填埋场遥感形变与沉降 | 4 | 0 | 3 | 0 | 0 | 1 | 0 | 3 | 1 | 0 | 0 |

## 资源化利用 / Resource recovery

| Scenario / 场景 | Resources | E1 | E2 | E3 | E4 | E5 | EU | V1 | V2 | V3 | Request |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 废塑料回收与流向分析 | 4 | 0 | 0 | 0 | 0 | 4 | 0 | 4 | 0 | 0 | 0 |
| 热解产率、动力学与工艺优化 | 4 | 0 | 0 | 0 | 3 | 1 | 0 | 4 | 0 | 0 | 0 |
| 废电池与关键资源回收 | 6 | 0 | 2 | 0 | 2 | 2 | 0 | 6 | 0 | 0 | 0 |
| 焚烧灰渣表征与污染控制 | 9 | 0 | 4 | 0 | 2 | 3 | 0 | 9 | 0 | 0 | 0 |
| 再生建材配比与性能预测 | 5 | 0 | 0 | 0 | 4 | 1 | 0 | 5 | 0 | 0 | 1 |
| 建筑垃圾分选与资源回收 | 7 | 0 | 2 | 0 | 2 | 2 | 1 | 7 | 0 | 0 | 2 |
| 灰渣质量、浸出与稳定化合规 | 10 | 0 | 6 | 0 | 1 | 3 | 0 | 10 | 0 | 0 | 1 |
| 资源化工艺与产品质量 | 6 | 0 | 1 | 0 | 3 | 2 | 0 | 6 | 0 | 0 | 1 |

## 环境监测与监管 / Environment & regulation

| Scenario / 场景 | Resources | E1 | E2 | E3 | E4 | E5 | EU | V1 | V2 | V3 | Request |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 危废申报监管与流向追踪 | 8 | 0 | 6 | 1 | 0 | 1 | 0 | 8 | 0 | 0 | 1 |
| 违规堆放与散落垃圾识别 | 7 | 0 | 5 | 0 | 0 | 2 | 0 | 7 | 0 | 0 | 0 |
| PFAS与跨介质污染监测 | 3 | 0 | 2 | 0 | 0 | 1 | 0 | 3 | 0 | 0 | 1 |
| 危险废物电子联单与转移追溯 | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 1 |
| 非法倾倒现场核实与清运工单 | 4 | 0 | 3 | 0 | 0 | 1 | 0 | 4 | 0 | 0 | 0 |
| 恶臭、硫化氢与空气监测 | 4 | 1 | 3 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| 多介质污染与溯源 | 5 | 0 | 2 | 0 | 0 | 3 | 0 | 5 | 0 | 0 | 1 |
| 危废流向与申报统计 | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |

## 低碳与综合运营 / Low-carbon & integrated operations

| Scenario / 场景 | Resources | E1 | E2 | E3 | E4 | E5 | EU | V1 | V2 | V3 | Request |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 生命周期清单与环境效益比较 | 8 | 0 | 1 | 1 | 0 | 6 | 0 | 8 | 0 | 0 | 1 |
| 碳排放清单及减碳路径 | 4 | 0 | 0 | 0 | 0 | 4 | 0 | 4 | 0 | 0 | 1 |
| 设施产能、成本与综合运营评价 | 6 | 0 | 3 | 0 | 0 | 3 | 0 | 6 | 0 | 0 | 1 |
| 设施物料流及处理能力规划 | 12 | 0 | 10 | 0 | 0 | 2 | 0 | 11 | 1 | 0 | 1 |
