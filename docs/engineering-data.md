# Engineering operation data / 工程运行数据

This guide connects operational telemetry, field monitoring and engineering trials to practical solid-waste research tasks. See the [data catalog](../data/datasets.json), [business coverage matrix](coverage-matrix.md) and [data types and verification levels](data-types-and-verification.md) for source types, access and evidence levels.

本页按工程应用组织数据资源，区分现场运行时序、长期现场观测、工程试验与运行报表。链接指向原始发布方或论文补充材料；元数据和许可见目录条目。

## Equipment condition and maintenance / 设备预测性维护与故障诊断

| Resource | Engineering application | 数据适用范围 |
| --- | --- | --- |
| [ecoTrace household biogas telemetry](../README.md#dataset-ecotrace-kiambu) | Sensor condition and irregular observations | 家庭级沼气传感时序，适用于传感异常识别；不代表大型工业设备失效寿命数据 |
| [UK biogas and wastewater incidents](../README.md#dataset-biogas-incidents-uk) | Incident taxonomy and risk factors | 历史事件汇编，非同步传感器和维修工单 |
| [Biogas CHP field trial](../README.md#dataset-dbfz-biogas-scr) | Equipment performance under test conditions | 工程试验而非带故障标签的全寿命时序 |
| [Synergy Biogas](../README.md#dataset-synergy-biogas-ny) | Power/biogas performance monitoring | 真实协同消化设施小时级运行指标，可用于性能偏差分析；不提供已确认的设备故障标签或维修记录 |
| [SpectralWaste](../README.md#dataset-spectralwaste) | Recognition of materials liable to interfere with sorting machinery | 现场图像与高光谱标签适用于干扰物检测，非故障事件记录 |
| [Food-waste monitoring demonstration](../README.md#dataset-nbs-food-demo) | Monitoring platform and associated demonstration evidence | 原始文件须申请，不能从目录判断其是否包含设备故障时序 |

For predictive maintenance, align equipment identity, operating state, condition sensors, alarm/failure events and maintenance timestamps. Performance anomalies or missing sensor values alone are not confirmed failures.

## Anaerobic digestion / 厨余垃圾厌氧消化

| Resource | Measurement or release cadence | 数据适用范围 |
| --- | --- | --- |
| [Synergy Biogas, New York](https://der.nyserda.ny.gov/reports/view/performance/?project=96) · [instrumentation notes](https://dataint.s3.amazonaws.com/docs/proj_96/Database_Notes_-_Synergy.pdf) | 1-minute source logs; hourly/daily/monthly public CSV | 奶牛粪污与厨余协同消化，1,426 kW发电机，门户展示2012-08至2017-03实际绩效记录。原始日志及15分钟后台汇总未确认可公开获取 |
| [Muscatine full-scale co-digestion](../README.md#dataset-muscatine-codigestion) | 1-minute released SCADA, separate daily records | 市政协同消化，含过程记录；不应标记为独立厨余厂 |
| [Seven full-scale Chinese food-waste AD systems](../README.md#dataset-china-food-ad-7) | Field sampling events | 真实厨余工程工艺指标与微生物观测；不等同于DCS历史库 |
| [Dry AD](../README.md#dataset-nbs-dry-ad) · [wet AD](../README.md#dataset-nbs-wet-ad) | Publisher metadata / restricted files | 国家基础学科公共科学数据中心厨余处理关联试验资料；目录信息不代表文件已下载 |

**Access:** Synergy's performance page documents a "Download Data" section with date range and HR/DAY/MTH selections. It also shows measured monthly summaries. Its integrator notes distinguish original one-minute acquisition, fifteen-minute backend aggregation and hourly calculations. Some published monthly performance values appear implausible; use quality flags and check units, missingness and physical consistency. No original minute file or downloaded CSV payload is independently verified here.

## Landfill monitoring / 填埋场岩土安全

- [Ste. Sophie landfill temperature study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12038077/) (Waste Management & Research, [DOI](https://doi.org/10.1177/0734242X241270938)): field temperature trends from October 2009 to June 2022, 12 embedded instrument bundles across two vertical columns. The supplementary-material section lists `sj-xlsx-2-wmr-10.1177_0734242X241270938.xlsx` and a DOCX file. The related [settlement study](https://doi.org/10.1016/j.wasman.2024.02.019) identifies a supplement titled “Settlement Data”. Temperature and settlement publications form one research family; the latter file has not been separately retrieved. Sampling frequency and aligned pore-pressure/safety-event records are not established; some instruments stopped recording.
- [Maine Crossroads monitoring archive](../README.md#dataset-maine-crossroads-stability): field stability report and activity/placement spreadsheets; distinguishes installation of instruments from availability of their raw history.
- [Remote deformation – Gijón](../README.md#dataset-gijon-landfill-insar) and [landfill ERT](../README.md#dataset-nl-landfill-ert): complementary remote deformation and subsurface characterization.
- [Québec landfill cover](../README.md#dataset-quebec-landfill-cover): field cover measurements for hydrological assessment, distinct published data scope from Ste. Sophie internal temperature/settlement; sample-level overlap not assessed.

温度、沉降、测斜、孔压、降雨与遥感形变应按测点、深度、时间基准和监测方法进行关联。远程形变产品、报告和活动台账不能直接当作在线多传感器原始时序。

## Industrial sorting and material quality / 工业智能分选与物料质量

| Resource | Data and application | 数据适用范围 |
| --- | --- | --- |
| [NIR-MFCO](https://doi.org/10.5281/zenodo.7638775) · [Data in Brief](https://doi.org/10.1016/j.dib.2023.109054) · [Resources, Conservation and Recycling](https://doi.org/10.1016/j.resconrec.2023.106873) | 880 controlled conveyor trials, NIR false-color images linked to known mass composition; 11 HDPE shares, 4 bed arrangements | 可进行铺展工况及组分联合建模；60秒为单次最大记录时长而非采样频率，实验与技术规模受控试验，并非连续生产线 |
| [WEEE RGB/mass](../README.md#dataset-weee-rgb-mass) · [raw-image companion](https://tudatalib.ulb.tu-darmstadt.de/handle/tudatalib/4842) | Industrial WEEE samples, controlled industrial-scale sensor-sorter experiments, RGB and particle-mass observations | 可研究颗粒质量与视觉特征关联；同一关联资料家族只计一次，不等于产线吞吐量或出料纯度 |
| [SpectralWaste](../README.md#dataset-spectralwaste) | Real recycling-site prototype conveyor RGB and hyperspectral imagery | 现场目标识别与物料分割 |
| [England materials facility reporting](../README.md#dataset-england-materials-facilities-2025) · [Wales](../README.md#dataset-wales-materials-facilities) | Operator-sampled incoming/outgoing material quality | 真实分选设施质量申报，季度报告不等同于工况时序 |

A joint industrial model should match sensor records to the sampled flow, reference mass or composition and production interval. Controlled trials and regulatory reports support different tasks and should not be treated as time-synchronized industrial histories.

## Sources and traceability / 来源与可追溯性

The new resource families were compared with existing identifiers, primary URLs and dataset DOIs. Publications and related releases are linked as companions rather than extra resources. Public portal data, article file listings and research data-availability declarations are separate evidence levels. The three new families and WEEE companion were not independently downloaded or hashed; their internal file/row overlap has not been assessed. Existing [source review](source-review.md), historical digest manifests and [data dictionary](data-dictionary.md) describe the verification scope.

