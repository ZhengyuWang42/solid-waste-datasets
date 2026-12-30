# Solid Waste Datasets · 固形廃棄物データセット

![Catalog](https://img.shields.io/badge/catalog-116%20entries-blue)

**Language**: [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語**

[CSV](data/datasets.csv) | [JSON](data/datasets.json) | [貢献ガイド](CONTRIBUTING.md) | [出典確認](docs/source-review.md)

固形廃棄物管理、資源循環、AI研究・実務のための公開データ資源索引。収集・選別、処理・処分、再資源化、環境評価を対象とします。

**更新日: 2026-12-30 · 116 件のデータ資源 · 技術分類 12 · 業務シナリオ 31.**

## 目次

- [目的別データ検索](#quick-start)
- [廃棄物発生量・組成・インベントリ](#stats) (8)
- [収集・運搬・配車](#collection) (4)
- [廃棄物識別・スマート選別](#sorting) (13)
- [焼却・廃棄物発電](#wte) (26)
- [有機性廃棄物・嫌気消化・堆肥化](#organic) (10)
- [埋立・浸出水・埋立地採掘](#landfill) (13)
- [資源回収・再生プロセス](#recycling) (8)
- [灰・スラグ・産業残渣](#residue) (12)
- [建設・解体廃棄物](#construction) (6)
- [有害・医療・電子廃棄物](#hazard) (5)
- [環境監視・不法投棄検出](#environment) (4)
- [ライフサイクル評価・物質フロー・炭素](#lca) (7)
- [関連資料](#related)
- [利用と貢献](#contribute)

<a id="data-types"></a>
## データ種別とアクセス

- **データ由来**: 現場測定 / 行政報告・統計 / 実験・現場試験 / 混合資料 / 推計・集約 / モデル・インベントリ / 取得条件未確認.
- **アクセス**: 公開データ入口 / データポータル / 要申請.
- **ライセンス / 形式**: [CSV](data/datasets.csv) / [JSON](data/datasets.json). アクセス制限のあるファイルは提供者に申請してください。

<a id="quick-start"></a>
## 目的別データ検索

発生・収集、処理・処分、資源回収、環境監視・管理、システム評価・脱炭素の5分野から選択できます。各資源は技術分類で一度だけ集計します。
[目的別データ検索 (JSON)](data/business_scenarios.json)

### 発生・収集

| 業務シナリオ | 推奨データセット |
| --- | --- |
| 発生量予測・計画 | [DSNY Monthly Tonnage Data](https://data.cityofnewyork.us/d/ebb7-mvp5) · [OECD Municipal Waste Generation and Treatment](https://www.oecd.org/en/data/indicators/municipal-waste.html) · [England Waste Data Interrogator (annual series)](https://www.gov.uk/guidance/how-to-access-waste-management-data-for-england) · [What a Waste Global Database (3.0)](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) · [China Industrial Solid Waste Inventory (1990–2022)](https://doi.org/10.6084/m9.figshare.28504682) · [Chinese city-level COVID-19 medical waste dataset](https://github.com/logiczhl/COVID-19-Medical-Waste-Dataset) |
| 組成・熱物性分析 | [US landfilled waste composition (v1)](https://catalog.data.gov/dataset/landfilled-waste-composition-dataset-version-1) · [DSNY Waste Characterization 2023 – Main Sort](https://data.cityofnewyork.us/dataset/DSNY-Waste-Characterization-2023-Main-Sort-Results/bpea-2i5q) · [Waste Characterization and Stochastic Analysis](https://zenodo.org/records/18928774) · [What a Waste Global Database (3.0)](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) |
| 容器充填率・収集需要 | [Ultra Sound Garbage Bin Sensor Reading Records](https://zenodo.org/records/14988663) · [StreetView-Waste](https://streetview-waste.di.ubi.pt/) (要申請) · [SmartWaste MVD – Waste Management Routing Example](https://data.mendeley.com/datasets/d2pw5j592y/1) |
| 収集車配車・イベント認識 | [Annotated IoT Dataset of Waste Collection Events](https://github.com/AI4WASTE/Dataset) · [StreetView-Waste](https://streetview-waste.di.ubi.pt/) (要申請) · [SmartWaste MVD – Waste Management Routing Example](https://data.mendeley.com/datasets/d2pw5j592y/1) |
| 産業コンベヤ検出・分割 | [ZeroWaste](https://zenodo.org/records/6412647) · [WaRP](https://github.com/AIRI-Institute/WaRP) · [SortWaste](https://github.com/sarainacio/SortWaste) · [SpectralWaste](https://zenodo.org/records/10880544) · [WS2 waste sorting segmentation](https://zenodo.org/records/14793518) · [WEEE RGB images and particle mass measurements](https://doi.org/10.48328/tudatalib-1743) · [ThermalRGBTrash](https://doi.org/10.5281/zenodo.20256622) · [Images of Mixed-Type Recyclable Waste](https://zenodo.org/records/10972941) |
| 分類・分光材質識別 | [SpectralWaste](https://zenodo.org/records/10880544) · [RealWaste](https://doi.org/10.24432/C5SS4G) · [WS2 waste sorting segmentation](https://zenodo.org/records/14793518) · [TrashNet](https://github.com/garythung/trashnet) · [Bulky Waste Classification From a Distance](https://zenodo.org/records/14616139) · [NIR/SWIR Spectral Library of Plastic-Substrate Mixtures](https://zenodo.org/records/14419753) · [VIS-NIR Hyperspectral Images of Virgin Polymer Plates](https://zenodo.org/records/18641968) · [ThermalRGBTrash](https://doi.org/10.5281/zenodo.20256622) |
| 施設別物質フロー・処理能力計画 | [EPA LMOP Landfill Technical Data](https://www.epa.gov/lmop/landfill-technical-data) · [US landfilled waste composition (v1)](https://catalog.data.gov/dataset/landfilled-waste-composition-dataset-version-1) · [Taiwan incinerator monthly operating reports](https://data.gov.tw/dataset/6366) · [England Waste Data Interrogator (annual series)](https://www.gov.uk/guidance/how-to-access-waste-management-data-for-england) · [Global Tailings Portal](https://tailing.grida.no/) · [What a Waste Global Database (3.0)](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) |

### 処理・処分

| 業務シナリオ | 推奨データセット |
| --- | --- |
| 焼却炉プロセスモデル・運転最適化 | [浙江大学 ストーカ炉・循環流動床DCS](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) · [北京魯家山 焼却運転データ](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) · [北京魯家山 デジタルツイン入力データ](https://www.nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799cb&type=1) · [北京高安屯 CO排出モデリング](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) · [北京高安屯 排ガス酸素濃度](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) · [北京高安屯 炉温モデリング](https://www.nbsdc.cn/general/dataDetail?id=69a705ad195d2650b5d799c3&type=1) · [北京高安屯 CO2濃度データ](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) · [中国 火力発電・廃棄物焼却排ガスオンライン監視](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) · [1000 t/d有機廃棄物流動床 実証試運転](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) · [Fluidised Bed Combustion of Toner Powder with Sewage Sludge](https://zenodo.org/records/19817367) |
| 排ガス・ダイオキシン分析 | [北京魯家山 排ガス汚染物質測定](https://www.nbsdc.cn/general/dataDetail?id=69a705b2195d2650b5d799cf&type=1) · [北京高安屯 CO排出モデリング](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) · [北京高安屯 排ガス酸素濃度](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) · [北京高安屯 CO2濃度データ](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) · [贛州 ENFI 3号炉 排ガスデータベース](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd0bb16e07b0603a824&type=1) · [中国 火力発電・廃棄物焼却排ガスオンライン監視](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) · [China MSWI Automatic Monitoring Disclosure](https://xxgk.envsc.cn/) · [Taiwan incinerator air pollution monitoring](https://data.gov.tw/dataset/6368) · [カナダ メトロバンクーバー 焼却CEMS](https://metrovancouver.org/services/solid-waste/reports-and-operational-certificate) · [英国 Beddington ERF 排ガス監視報告](https://www.beddingtonerf.info/emissions-archive.html) · [アイルランド ダブリン焼却DCS/CEMS暫定公開](https://dublinwastetoenergy.ie/emissions-data/) · [嘉興 1号ストーカ炉 HCl/HF現場測定](https://www.nbsdc.cn/general/dataDetail?id=66606fca195d266d328f437e&type=1) · [Pilot Rotary Kiln Hazardous Waste Dioxin Dataset](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) · [Fluidised Bed Combustion of Toner Powder with Sewage Sludge](https://zenodo.org/records/19817367) |
| 発電効率・施設比較 | [浙江大学 ストーカ炉・循環流動床DCS](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) · [北京魯家山 焼却運転データ](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) · [三河・嘉興 焼却実証施設運転日報](https://www.nbsdc.cn/general/dataDetail?id=66606fd0195d266d328f4395&type=1) · [1000 t/d有機廃棄物流動床 実証試運転](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) · [呉江 焼却発電ボイラ・タービン性能試験](https://www.nbsdc.cn/general/dataDetail?id=64edc8e1bb16e07753c356e4&type=1) · [Taiwan incinerator monthly operating reports](https://data.gov.tw/dataset/6366) · [China Sustainable Waste Incineration Inventory](https://doi.org/10.6084/m9.figshare.30119083) · [Efficiency Hierarchy of Waste Incineration in China – Source Data](https://doi.org/10.6084/m9.figshare.30801542) |
| DCS/CEMS連携・ソフトセンサー | [浙江大学 ストーカ炉・循環流動床DCS](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) · [北京魯家山 焼却運転データ](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) · [北京魯家山 排ガス汚染物質測定](https://www.nbsdc.cn/general/dataDetail?id=69a705b2195d2650b5d799cf&type=1) · [北京魯家山 デジタルツイン入力データ](https://www.nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799cb&type=1) · [北京高安屯 CO排出モデリング](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) · [北京高安屯 排ガス酸素濃度](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) · [北京高安屯 炉温モデリング](https://www.nbsdc.cn/general/dataDetail?id=69a705ad195d2650b5d799c3&type=1) · [北京高安屯 CO2濃度データ](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) · [中国 火力発電・廃棄物焼却排ガスオンライン監視](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) |
| 実炉混焼・実証運転試験 | [600 t/dストーカ炉 有機廃棄物混焼試験](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd2bb16e07b0603a834&type=1) · [分別産業有機廃棄物 混焼現場試験](https://www.nbsdc.cn/general/dataDetail?id=66606fd7195d266d328f43b5&type=1) · [1000 t/d有機廃棄物流動床 実証試運転](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) · [三河・嘉興 焼却実証施設運転日報](https://www.nbsdc.cn/general/dataDetail?id=66606fd0195d266d328f4395&type=1) · [呉江 焼却発電ボイラ・タービン性能試験](https://www.nbsdc.cn/general/dataDetail?id=64edc8e1bb16e07753c356e4&type=1) · [嘉興 1号ストーカ炉 HCl/HF現場測定](https://www.nbsdc.cn/general/dataDetail?id=66606fca195d266d328f437e&type=1) |
| 嫌気消化・ガス生成予測 | [Process Monitoring and Weather Data on Farm-Scale Biogas Digesters](https://data.mendeley.com/datasets/gk3f363sfg/1) · [Muscatine full-scale anaerobic co-digestion](https://doi.org/10.25820/data.006715) · [KALBRO Biodegradable Waste Recovery Dataset](https://zenodo.org/records/21079219) · [Pilot-Scale Anaerobic Digestion of On-Farm Agro-Residues](https://zenodo.org/records/15691684) · [Biogas Production from Concentrated Yeast Biomass](https://zenodo.org/records/3461520) |
| 堆肥化・製品品質 | [Biochar-Poultry Manure Compost](https://zenodo.org/records/4763775) · [North Sea Region Compost Dataset](https://zenodo.org/records/17660929) · [Bioplastic Compost Data](https://zenodo.org/records/4058568) · [Full-scale industrial composting experiments](https://entrepot.recherche.data.gouv.fr/dataverse/full_scale_composting) |
| 浸出水発生量・処理・漏出 | [Elevated-temperature landfill leachate](https://catalog.data.gov/dataset/dataset-of-leachate-parameters-from-an-elevated-temperature-landfill) · [PFAS in primary and secondary landfill leachate](https://catalog.data.gov/dataset/pfas-in-primary-and-secondary-leachate) · [PFAS in landfill gas condensate and aqueous liquids](https://catalog.data.gov/dataset/gas-condensate-and-aqueous-liquids-data) · [Ohio MSW Landfill Leachate Volumes and Surface Areas](https://data.mendeley.com/datasets/rmn843c3bk/4) · [Long-Term Pilot SBR Nitrification of Landfill Leachate (V2)](https://data.mendeley.com/datasets/269yr8p4ch/2) · [Integrated Two-Stage Stripping for Ammonia Recovery from Landfill Leachate](https://data.mendeley.com/datasets/nr56kpzz4s/1) · [Stable Isotopes for Localizing Landfill Leachate Leaks](https://data.mendeley.com/datasets/bmf3snst4p/1) |
| 埋立地ガス・メタン監視 | [EPA LMOP Landfill Technical Data](https://www.epa.gov/lmop/landfill-technical-data) · [Elevated-temperature landfill gas characteristics](https://catalog.data.gov/dataset/elevated-temperature-landfill-gas-characteristics) · [Quantifying Methane Emissions from United States Landfills](https://zenodo.org/records/10642570) · [Global Identification of Solid Waste Methane Super Emitters](https://zenodo.org/records/13643544) · [GHGSat Global Landfill Plume Dataset](https://zenodo.org/records/16641834) |
| 埋立地採掘・地域評価 | [EPA LMOP Landfill Technical Data](https://www.epa.gov/lmop/landfill-technical-data) · [Strategic Landfill Mining in China – Research Data](https://zenodo.org/records/17068980) |
| 埋立地異常昇温診断 | [Elevated-temperature landfill leachate](https://catalog.data.gov/dataset/dataset-of-leachate-parameters-from-an-elevated-temperature-landfill) · [Elevated-temperature landfill gas characteristics](https://catalog.data.gov/dataset/elevated-temperature-landfill-gas-characteristics) |

### 資源回収

| 業務シナリオ | 推奨データセット |
| --- | --- |
| 廃プラスチック再生・フロー | [US PET Recycling Material Flows and MRF Calculations](https://catalog.data.gov/dataset/recycling-of-plastics-in-the-united-states-data-for-pet-flows-for-material-flow-analysis-a) · [OECD Plastic Waste Estimates](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ENV.EEI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_PW%40DF_PW&df%5Bvs%5D=1.0&lc=en) · [Life-Cycle Inventory for Plastic Waste Treatment](https://doi.org/10.5281/zenodo.16728644) |
| 熱分解収率・反応速度・最適化 | [Optimization of Pyrolysis Processes for Mixed Plastic Waste (V3)](https://data.mendeley.com/datasets/zjkmpf5hfz/3) · [Chilean Oak and Polyethylene Co-Hydropyrolysis](https://data.mendeley.com/datasets/6xb48vg9rb/1) · [Sewage Sludge Pyrolysis Kinetics and Biofuel Data](https://data.mendeley.com/datasets/r4tb4nbsbc/1) · [Bio-Oil Yield from Biomass and Plastic Co-Pyrolysis (V2)](https://data.mendeley.com/datasets/46935ny6vz/2) |
| 廃電池・重要資源回収 | [Swiss MSWI bottom ash long-term monitoring](https://doi.org/10.1016/j.dib.2020.106261) · [Critical elements in MSWI fly ash, Southern Poland](https://github.com/MonikaChu/CriticalElementsFlyAshMSWI_SouthernPoland) · [NMC Black Mass Characterization](https://zenodo.org/records/14918160) · [CERBEA 18650 Recycled Cell Characterization](https://zenodo.org/records/14878726) · [FUTURAM ash, slag and sludge composition](https://doi.org/10.5281/zenodo.20340605) · [Neodymium Life Cycle and Material Flow Assumptions](https://zenodo.org/records/8370118) |
| 焼却灰の性状・汚染制御 | [Swiss MSWI bottom ash long-term monitoring](https://doi.org/10.1016/j.dib.2020.106261) · [Critical elements in MSWI fly ash, Southern Poland](https://github.com/MonikaChu/CriticalElementsFlyAshMSWI_SouthernPoland) · [Taiwan incinerator bottom ash test records](https://data.moenv.gov.tw/en/dataset/detail/FAC_S_07) · [Taiwan stabilized fly ash test records](https://data.gov.tw/dataset/88283) · [MSWI Bottom Ash EPMA and XRD Data](https://data.mendeley.com/datasets/8prbtpdstm/1) · [Fly and Bottom Ash from Biomass and Coal](https://zenodo.org/records/20034038) · [MSWI bottom ash measurements and CTGAN augmentation](https://github.com/JiayueZZZ1016/BA-CTGAN-ML) · [Fly Ash Dioxin Thermal Treatment ML Dataset](https://data.mendeley.com/datasets/btdthtxhp2/1) · [FUTURAM ash, slag and sludge composition](https://doi.org/10.5281/zenodo.20340605) |
| 再生建材配合・性能予測 | [MSWI Bottom Ash Premixed Fluidized Solidified Soil](https://data.mendeley.com/datasets/gkc753r7xm/1) · [Low-Clinker Ternary Cementitious Systems with Fly Ash and Slag](https://zenodo.org/records/18758773) · [Experimental Recycled Aggregate Concrete Dataset (V2)](https://data.mendeley.com/datasets/5wkxzmzwnz/2) · [Fly and Bottom Ash from Biomass and Coal](https://zenodo.org/records/20034038) |
| 建設廃棄物選別・資源回収 | [Beijing construction and demolition waste landfill imagery](https://zenodo.org/records/10686118) · [Construction and Demolition Waste Object Detection Dataset (CODD V3)](https://data.mendeley.com/datasets/wds85kt64j/3) · [Construction and Demolition Waste Dynamic Tracking Dataset](https://zenodo.org/records/17447590) · [FutuRaM Construction and Demolition Waste Stock and Flow](https://zenodo.org/records/20592828) · [MM-CDWaste](https://zenodo.org/records/17874659) (要申請) |
| 焼却灰品質・溶出・安定化適合性 | [Swiss MSWI bottom ash long-term monitoring](https://doi.org/10.1016/j.dib.2020.106261) · [Critical elements in MSWI fly ash, Southern Poland](https://github.com/MonikaChu/CriticalElementsFlyAshMSWI_SouthernPoland) · [Taiwan incinerator bottom ash test records](https://data.moenv.gov.tw/en/dataset/detail/FAC_S_07) · [Taiwan stabilized fly ash test records](https://data.gov.tw/dataset/88283) · [MSWI Bottom Ash EPMA and XRD Data](https://data.mendeley.com/datasets/8prbtpdstm/1) · [MSWI bottom ash measurements and CTGAN augmentation](https://github.com/JiayueZZZ1016/BA-CTGAN-ML) · [Fly Ash Dioxin Thermal Treatment ML Dataset](https://data.mendeley.com/datasets/btdthtxhp2/1) · [FUTURAM ash, slag and sludge composition](https://doi.org/10.5281/zenodo.20340605) |

### 環境監視・管理

| 業務シナリオ | 推奨データセット |
| --- | --- |
| 有害廃棄物管理・追跡 | [EPA RCRA Hazardous Waste Biennial Report](https://rcrapublic.epa.gov/rcra-hwip/data-access/filter-datasets/details/9) · [Taiwan stabilized fly ash test records](https://data.gov.tw/dataset/88283) · [Global Tailings Portal](https://tailing.grida.no/) · [Pilot Rotary Kiln Hazardous Waste Dioxin Dataset](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) · [Chinese city-level COVID-19 medical waste dataset](https://github.com/logiczhl/COVID-19-Medical-Waste-Dataset) |
| 医療・電子廃棄物識別 | [Medical-Waste-4.0](https://zenodo.org/records/7709001) · [WEEE RGB images and particle mass measurements](https://doi.org/10.48328/tudatalib-1743) · [E-Tadweer Image Dataset (ETID)](https://data.mendeley.com/datasets/bndsgcspbx/1) · [Global E-waste Statistics Partnership](https://globalewaste.org/) |
| 不法投棄・散乱ごみ検出 | [AerialWaste (V3)](https://zenodo.org/records/12607190) · [TACO: Trash Annotations in Context](https://github.com/pedropro/TACO) · [UAVVaste](https://github.com/PUTvision/UAVVaste) · [Beijing construction and demolition waste landfill imagery](https://zenodo.org/records/10686118) · [Local-to-Global Macroplastic Pollution Inventory](https://doi.org/10.5061/dryad.8cz8w9gxb) |
| PFAS・媒体間汚染監視 | [PFAS in primary and secondary landfill leachate](https://catalog.data.gov/dataset/pfas-in-primary-and-secondary-leachate) · [PFAS in landfill gas condensate and aqueous liquids](https://catalog.data.gov/dataset/gas-condensate-and-aqueous-liquids-data) |

### システム評価・脱炭素

| 業務シナリオ | 推奨データセット |
| --- | --- |
| LCI・環境効果比較 | [Full-scale industrial composting experiments](https://entrepot.recherche.data.gouv.fr/dataverse/full_scale_composting) · [Chinese Industrial Kiln Co-Processing MSW LCA](https://nbsdc.cn/general/dataDetail?id=67424119195d262b8b446a81&type=1) · [Life Cycle Inventories of Waste Management Processes](https://doi.org/10.1016/j.dib.2018.05.067) · [EPA Food Waste Management LCI Tool](https://catalog.data.gov/dataset/food-waste-management-life-cycle-inventory-tool-v1-0-0) · [Life-Cycle Inventory for Plastic Waste Treatment](https://doi.org/10.5281/zenodo.16728644) |
| 炭素インベントリ・脱炭素経路 | [Whole-Site Methane Emissions from Anaerobic Digestion Plants](https://zenodo.org/records/14165793) · [City-Specific MSW Decarbonization Pathways in China](https://zenodo.org/records/22045578) (要申請) · [Efficiency Hierarchy of Waste Incineration in China – Source Data](https://doi.org/10.6084/m9.figshare.30801542) · [Japan MSWI Carbon Management Pathways](https://zenodo.org/records/21830688) |

<a id="stats"></a>
## 廃棄物発生量・組成・インベントリ

- <a id="dataset-nyc-tonnage"></a>[DSNY Monthly Tonnage Data](https://data.cityofnewyork.us/d/ebb7-mvp5) — ニューヨーク市の計量記録による住宅・施設の月別収集量。 `現場測定` `データポータル` `CSV; API` · [論文・関連資料](https://www.nyc.gov/site/dsny/resources/statistics/dsny-monthly-curbside-collection.page)
- <a id="dataset-oecd-municipal"></a>[OECD Municipal Waste Generation and Treatment](https://www.oecd.org/en/data/indicators/municipal-waste.html) — 都市廃棄物の年間発生量・処理方法の統計。SDMXで取得可能。 `行政報告・統計` `データポータル` `SDMX; CSV` · [論文・関連資料](https://sdmx.oecd.org/public/rest/data/OECD.ENV.EPI,DSD_MUNW@DF_MUNW,/.A.MUNICIPAL.T?startPeriod=2015&dimensionAtObservation=AllDimensions)
- <a id="dataset-us-landfilled-composition"></a>[US landfilled waste composition (v1)](https://catalog.data.gov/dataset/landfilled-waste-composition-dataset-version-1) — 州報告を集約した廃棄物種類別の埋立量。施設の工程計測データではない。 `行政報告・統計` `公開データ入口` `XLSX` · [論文・関連資料](https://doi.org/10.23719/1532324)
- <a id="dataset-england-waste-returns"></a>[England Waste Data Interrogator (annual series)](https://www.gov.uk/guidance/how-to-access-waste-management-data-for-england) — 許可廃棄物処理施設の廃棄物コード・施設別年間搬入・搬出量。年版を一つのシリーズとして掲載。 `行政報告・統計` `データポータル` `XLSX` · [論文・関連資料](https://www.data.gov.uk/dataset/b90c23d6-3bf7-4e6d-9d7b-304dc2640c27/2025-waste-data-interrogator)
- <a id="dataset-what-a-waste"></a>[What a Waste Global Database (3.0)](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) — 217の国・経済圏、262都市の廃棄物発生量、組成、収集、処理統計。推計・予測も含む。 `混合資料` `データポータル` `XLSX; API` · [論文・関連資料](https://www.worldbank.org/en/publication/what-a-waste)
- <a id="dataset-china-industrial"></a>[China Industrial Solid Waste Inventory (1990–2022)](https://doi.org/10.6084/m9.figshare.28504682) — 337都市の1990–2022年産業廃棄物原データと機械学習補完値、2022年の主要6種類。 `混合資料` `公開データ入口` `XLSX` · [論文・関連資料](https://www.nature.com/articles/s41597-025-05608-2)
- <a id="dataset-nyc-composition"></a>[DSNY Waste Characterization 2023 – Main Sort](https://data.cityofnewyork.us/dataset/DSNY-Waste-Characterization-2023-Main-Sort-Results/bpea-2i5q) — 住宅、学校、公営住宅、街頭ごみ箱の組成調査と量の推計。 `混合資料` `データポータル` `CSV; API` · [論文・関連資料](https://www.nyc.gov/site/dsny/resources/statistics/waste-characterization-data.page)
- <a id="dataset-waste-properties"></a>[Waste Characterization and Stochastic Analysis](https://zenodo.org/records/18928774) — 都市ごみの組成・熱物性の文献データと確率分布。統計的生成値も含む。 `混合資料` `公開データ入口` `data archive`

<a id="collection"></a>
## 収集・運搬・配車

- <a id="dataset-portugal-bins"></a>[Ultra Sound Garbage Bin Sensor Reading Records](https://zenodo.org/records/14988663) — ポルトガルの自治体における2021–2024年の容器充填率、収集時刻、容量、種類・位置。原値と補正値。 `現場測定` `公開データ入口` `CSV; ZIP`
- <a id="dataset-ai4waste"></a>[Annotated IoT Dataset of Waste Collection Events](https://github.com/AI4WASTE/Dataset) — 収集車のGPS、速度、レーダー、アーム加速度、RFIDと収集イベントラベル。映像検証部分あり。 `現場測定` `公開データ入口` `sensor time series; labels` · [論文・関連資料](https://doi.org/10.3390/data11020038)
- <a id="dataset-streetview-waste"></a>[StreetView-Waste](https://streetview-waste.di.ubi.pt/) — 実際の収集車の二眼魚眼画像。容器検出・追跡・溢れ評価。学術利用のデータ契約が必要。 `現場測定` `要申請` `Images; annotations` · [論文・関連資料](https://github.com/DiogoJPaulo/StreetView-Waste)
- <a id="dataset-montevideo"></a>[SmartWaste MVD – Waste Management Routing Example](https://data.mendeley.com/datasets/d2pw5j592y/1) — 実在する10,937容器、134収集区域と経路行列。充填率はシミュレーション値。 固定版。その他の版は原資料参照。 `混合資料` `公開データ入口` `data; code`

<a id="sorting"></a>
## 廃棄物識別・スマート選別

- <a id="dataset-spectralwaste"></a>[SpectralWaste](https://zenodo.org/records/10880544) — 実リサイクル施設のコンベヤ試作装置で取得したRGB・900–1700 nmの224バンドHSIと分割ラベル。 `現場測定` `公開データ入口` `RGB; HSI; masks` · [論文・関連資料](https://doi.org/10.1109/IROS58592.2024.10801797)
- <a id="dataset-zerowaste"></a>[ZeroWaste](https://zenodo.org/records/6412647) — 実資源選別施設のベルト画像、分割注釈、未注釈フレーム。収録サブセットは原資料参照。 `現場測定` `公開データ入口` `images; masks` · [論文・関連資料](https://ai.bu.edu/zerowaste/)
- <a id="dataset-warp"></a>[WaRP](https://github.com/AIRI-Institute/WaRP) — 産業選別画像の28種類の資源物。検出・分類・分割サブセット。 `現場測定` `公開データ入口` `images; boxes; masks` · [論文・関連資料](https://doi.org/10.1016/j.engappai.2023.107542)
- <a id="dataset-sortwaste"></a>[SortWaste](https://github.com/sarainacio/SortWaste) — 産業コンベヤの俯瞰画像と混雑・重なり・変形した対象の密な境界箱。 `現場測定` `公開データ入口` `images; boxes` · [論文・関連資料](https://sortwaste.di.ubi.pt/)
- <a id="dataset-realwaste"></a>[RealWaste](https://doi.org/10.24432/C5SS4G) — 埋立地環境で収集された9分類・4,752画像。UCIと著者リポジトリのライセンス表示が異なるため要確認。 `現場測定` `公開データ入口` `images` · [論文・関連資料](https://github.com/sam-single/realwaste)
- <a id="dataset-ws2"></a>[WS2 waste sorting segmentation](https://zenodo.org/records/14793518) — 実際の選別前後の画像。ラベルなし学習・検証画像9,563枚、マスク付きテスト画像1,497枚。 `現場測定` `公開データ入口` `Images; masks` · [論文・関連資料](https://arxiv.org/abs/2509.06485)
- <a id="dataset-trashnet"></a>[TrashNet](https://github.com/garythung/trashnet) — 白背景上の単一物体2,527画像・6分類。産業コンベヤのデータではない。 `実験・現場試験` `公開データ入口` `images`
- <a id="dataset-bulky"></a>[Bulky Waste Classification From a Distance](https://zenodo.org/records/14616139) — 粗大ごみの材質分類用実験室マルチスペクトルデータ。 `実験・現場試験` `公開データ入口` `multispectral data`
- <a id="dataset-polymer-spectral"></a>[NIR/SWIR Spectral Library of Plastic-Substrate Mixtures](https://zenodo.org/records/14419753) — PE、PET、PLA、PP、PVC、SBRなどのプラスチックと基材の反射・吸収スペクトル。 `実験・現場試験` `公開データ入口` `CSV; ENVI`
- <a id="dataset-virgin-polymer"></a>[VIS-NIR Hyperspectral Images of Virgin Polymer Plates](https://zenodo.org/records/18641968) — 24のバージンポリマー試料のVIS/NIR原画像・融合画像。廃棄物ではなく参照材料。 `実験・現場試験` `公開データ入口` `HSI`
- <a id="dataset-weee-rgb-mass"></a>[WEEE RGB images and particle mass measurements](https://doi.org/10.48328/tudatalib-1743) — 商業WEEE処理由来の選別物を産業規模のセンサー選別機で測定。82,068件の重量記録、1,976粒子の質量、対応RGB画像。 `実験・現場試験` `公開データ入口` `CSV; PNG` · [論文・関連資料](https://doi.org/10.1016/j.wasman.2025.114904)
- <a id="dataset-thermalrgbtrash"></a>[ThermalRGBTrash](https://doi.org/10.5281/zenodo.20256622) — 選別試験における4素材のRGB・長波赤外画像。ソフトウェアで同期。 `実験・現場試験` `公開データ入口` `Paired videos; annotations` · [論文・関連資料](https://doi.org/10.3390/s26165017)
- <a id="dataset-mixed-recyclables"></a>[Images of Mixed-Type Recyclable Waste](https://zenodo.org/records/10972941) — RECLAIMのPET、HDPE、アルミなど混合資源物のベルトRGB画像。撮影条件は要確認。 `取得条件未確認` `公開データ入口` `images`

<a id="wte"></a>
## 焼却・廃棄物発電

**[廃棄物焼却DCS/CEMS出典確認](docs/wte-dcs-cems-review.md)** · [CSV](data/wte-operational-sources.csv) · [JSON](data/wte-operational-sources.json)

元の計測・伝送間隔、公開間隔、報告周期を区別し、同一観測期間の重複に注意。国家基礎学科公共科学データセンターのファイル一覧を確認済み、取得にはログインが必要。実ファイル未ダウンロード。

- <a id="dataset-nbs-zju-dcs"></a>[Zhejiang University grate/CFB incineration DCS](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) — 実DCS：蒸気130 t/hの循環流動床（225点、2021年1月8～28日）と750 t/dのストーカ炉（201点、5月18日～6月7日）。648.06 MB、3ファイル。MODBUS RTU伝送500 ms、保存行間隔は未確認。 `現場測定` `データポータル` `RAR; DOCX` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.fufXY81O)
- <a id="dataset-lujiashan"></a>[Beijing Lujiashan MSWI Process Dataset](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) — 2024年3月10～13日、60秒間隔5,761点、20変数（炉温、蒸気流量、酸素、一次空気等）。1022.08 KB。同時期の排ガス・デジタルツイン資料と重複可能。 `現場測定` `データポータル` `XLSX` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.qdjYXIaE)
- <a id="dataset-lujiashan-cems"></a>[Beijing Lujiashan flue-gas pollutant measurements](https://www.nbsdc.cn/general/dataDetail?id=69a705b2195d2650b5d799cf&type=1) — 2024年3月10～12日の実測NOx、SO2、CO、HClと補助変数。1分間隔、1.61 MB。DCS・ツインと同一観測期間。 `現場測定` `データポータル` `XLSX` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.VSrwmtIo)
- <a id="dataset-lujiashan-digital-twin"></a>[Beijing Lujiashan digital-twin input dataset](https://www.nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799cb&type=1) — 実測DCS・排ガス記録を線形補間、2024年3月10～12日、1分間隔、9.12 MB。SO2、NOx、CO、排ガス温度・流量、炉温、酸素等。同一観測期間、純粋なシミュレーションではない。 `現場測定` `データポータル` `XLSX` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.aawPDPYj)
- <a id="dataset-gaoantun"></a>[Beijing Gao'antun MSWI CO Modeling Dataset](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) — 2023年3月の1日、元DCS 1秒、公開は5分平均・外れ値除去、1.04 MB。COとプロセス変数。 `現場測定` `データポータル` `XLSX` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.tEsgF1TZ)
- <a id="dataset-gaoantun-oxygen"></a>[Beijing Gao'antun flue-gas oxygen dataset](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) — 2021年3月の1日16時間、元1秒、公開60秒平均・除外処理、857サンプル・6主要変数、61.49 KB。一次・二次空気、供給・火格子速度、アンモニア、酸素。 `現場測定` `データポータル` `XLSX` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.jYqto1Lp)
- <a id="dataset-gaoantun-furnace-temp"></a>[Beijing Gao'antun furnace-temperature modeling dataset](https://www.nbsdc.cn/general/dataDetail?id=69a705ad195d2650b5d799c3&type=1) — 2021年の1日08:00–24:00、元1秒。平均化・外れ値処理・欠損補完後857サンプル、6特徴量、63.97 KB。公開平均間隔は未記載。 `現場測定` `データポータル` `XLSX` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.Q5UrM2YD)
- <a id="dataset-gaoantun-co2"></a>[Beijing Gao'antun CO2 concentration dataset](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) — 2021年3月の1日08:00–20:00、元1秒、平均化・整列後720サンプル、CO2入出力、31.33 KB。公開間隔は未記載。 `現場測定` `データポータル` `XLSX` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.dIc2SihY)
- <a id="dataset-ganzhou-cems"></a>[Ganzhou ENFI incinerator organic-waste flue-gas database](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd0bb16e07b0603a824&type=1) — 贛州ENFIの3号炉の実測ばいじん、SO2、CO、NOx等。7.01 MB、ACCDB・説明書。時間間隔・期間は非公表。 `現場測定` `データポータル` `ACCDB; DOCX` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.NBWb3KR1)
- <a id="dataset-cfb-commissioning"></a>[1000 t/d organic-waste CFB demonstration commissioning data](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) — 1000 t/d実証施設の試運転。制御系の毎時蒸気・水、燃焼、排ガス、酸素、給料、スラグ、シフト累計値。57.52 KB、XLSX・DOCX。 `現場測定` `データポータル` `XLSX; DOCX` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.45eFvMkg)
- <a id="dataset-sanhe-jiaxing-operation"></a>[Sanhe and Jiaxing WtE stable operation reports](https://www.nbsdc.cn/general/dataDetail?id=66606fd0195d266d328f4395&type=1) — 2実証施設の3か月超の安定運転報告。生産・水処理日報、投入廃棄物、発熱量、発電、蒸気、浸出水。24.45 MB、90ファイル。日内間隔不明、高頻度DCSではない。 `現場測定` `データポータル` `XLS; XLSX; DOCX` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.yyT4RjaG)
- <a id="dataset-china-wte-cems"></a>[China MSWI Automatic Monitoring Disclosure](https://xxgk.envsc.cn/) — 5種類の排ガス汚染物質の日平均、炉温曲線、データフラグ。DCS一括データではない。 `行政報告・統計` `データポータル` `web portal` · [論文・関連資料](https://ljgk.envsc.cn/index.html)
- <a id="dataset-taiwan-wte-monthly"></a>[Taiwan incinerator monthly operating reports](https://data.gov.tw/dataset/6366) — 施設別月報の処理量、灰、活性炭、発電・売電量、稼働・停止時間。八里施設の補足資料には平均発熱量もある。 `行政報告・統計` `データポータル` `CSV; JSON; XML` · [論文・関連資料](https://data.gov.tw/dataset/123651)
- <a id="dataset-taiwan-wte-emissions"></a>[Taiwan incinerator air pollution monitoring](https://data.gov.tw/dataset/6368) — 施設・報告日、NOx、SOx、COx、HCl、ばいじん、不透過率、炉別ダイオキシン測定と異常排出。月次更新、秒単位DCSではない。桃園市は補足資料。 `行政報告・統計` `データポータル` `CSV; JSON; XML` · [論文・関連資料](https://data.gov.tw/en/datasets/76757)
- <a id="dataset-vancouver-wte-cems"></a>[Metro Vancouver WtE CEMS reports](https://metrovancouver.org/services/solid-waste/reports-and-operational-certificate) — 3炉のCEMS日平均履歴を月次公表、最新30分・24時間平均も提供。不透過率、CO、HCl、SO2、NOx、全炭化水素。全規模・一括取得未確認。 `行政報告・統計` `データポータル` `monthly reports; web tables` · [論文・関連資料](https://metrovancouver.org/services/solid-waste/continuous-environmental-monitoring-data)
- <a id="dataset-beddington-wte-cems"></a>[Beddington ERF emissions reports](https://www.beddingtonerf.info/emissions-archive.html) — 2煙突で10秒ごとに測定、規制は10分平均。事業者が月2回PDF報告書を掲載。報告書内の時間分解能と総規模は未確認。 `行政報告・統計` `データポータル` `PDF reports`
- <a id="dataset-dublin-wte-cems"></a>[Dublin WtE DCS/CEMS provisional disclosure](https://dublinwastetoenergy.ie/emissions-data/) — 実DCSの2炉の炉温、前日の30分排ガス平均、過去の日平均を公開。最終QA/QC前の暫定値で、公表文書に使用しないよう事業者が明記。一括取得なし。 `行政報告・統計` `データポータル` `HTML tables`
- <a id="dataset-hazwaste-dioxin"></a>[Pilot Rotary Kiln Hazardous Waste Dioxin Dataset](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) — 有害廃棄物のパイロット回転炉におけるダイオキシン生成・抑制の測定。 `実験・現場試験` `データポータル` `experimental data`
- <a id="dataset-toner-sludge"></a>[Fluidised Bed Combustion of Toner Powder with Sewage Sludge](https://zenodo.org/records/19817367) — 流動床燃焼試験の40分間・10秒刻みの多成分排ガス濃度。 `実験・現場試験` `公開データ入口` `time series`
- <a id="dataset-grate-cocombustion"></a>[Full-scale 600 t/d grate furnace co-combustion trial](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd2bb16e07b0603a834&type=1) — 600 t/d実炉で汚泥、消化残渣、浸出水濃縮液等を混焼。混合比、火格子動作、一次・二次空気。5.25 MB、3ファイル。通常運転DCSではなく試験、間隔非公表。 `実験・現場試験` `データポータル` `ACCDB; DOCX` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.dhMrh2kg)
- <a id="dataset-wujiang-performance"></a>[Wujiang WtE boiler/turbine performance tests](https://www.nbsdc.cn/general/dataDetail?id=64edc8e1bb16e07753c356e4&type=1) — 実プラント増設のボイラ・タービン性能試験。廃棄物・汚泥処理量、蒸気、熱効率、PM・SO2・NOx・HCl・CO・Hg。36.11 KB、2ファイル、連続DCSではない。 `実験・現場試験` `データポータル` `test report files` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.LT7ziVCk)
- <a id="dataset-source-sorted-cocombustion"></a>[Source-sorted industrial organic waste co-incineration field trial](https://www.nbsdc.cn/general/dataDetail?id=66606fd7195d266d328f43b5&type=1) — 実炉の混焼率0/10/20%試験。組成・発熱量・運転条件・煙突／ボイラ出口のダイオキシン、PAHs、NOx、SO2、HCl、HF。4.9 MB、18ファイル、間隔不明。 `実験・現場試験` `データポータル` `XLSX; XLS; PDF; CSV; DOCX` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.MbhYTiZ2)
- <a id="dataset-jiaxing-acid-gas"></a>[Jiaxing grate furnace HCl/HF field measurements](https://www.nbsdc.cn/general/dataDetail?id=66606fca195d266d328f437e&type=1) — 嘉興1号炉2021年8月9～12日、運転条件別の節炭器出口とバグフィルター前後でHF/HCl測定。26.95 KB、2ファイル。連続CEMSではない。 `実験・現場試験` `データポータル` `XLSX; DOCX` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.Arz7mnwl)
- <a id="dataset-china-flue-gas-online"></a>[China power and MSWI flue-gas online monitoring dataset](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) — 公式アーカイブ503.6 MB、211ファイル。廃棄物焼却と火力発電のフォルダが分離、焼却側に7監視点。DCS炉温、O2、NOx、SO2、HCl、CO、粉じん、圧力、湿度、流量。間隔は非公表。 `混合資料` `データポータル` `XLSX; DOCX; archive` · [論文・関連資料](https://cstr.cn/16666.11.nbsdc.d0QgCRXt)
- <a id="dataset-china-wte-inventory"></a>[China Sustainable Waste Incineration Inventory](https://doi.org/10.6084/m9.figshare.30119083) — 2002–2022年の876焼却施設の位置・処理・運用・副産物に関するインベントリと研究データ。 `混合資料` `公開データ入口` `data archive` · [論文・関連資料](https://www.nature.com/articles/s43247-025-02859-0)
- <a id="dataset-china-wte-efficiency"></a>[Efficiency Hierarchy of Waste Incineration in China – Source Data](https://doi.org/10.6084/m9.figshare.30801542) — 全国焼却のエネルギー・汚染評価の図表元データと解析コード。生の監視データは別項目。 `推計・集約` `公開データ入口` `source data; code` · [論文・関連資料](https://www.nature.com/articles/s41467-026-69897-w)

<a id="organic"></a>
## 有機性廃棄物・嫌気消化・堆肥化

- <a id="dataset-farm-biogas"></a>[Process Monitoring and Weather Data on Farm-Scale Biogas Digesters](https://data.mendeley.com/datasets/gk3f363sfg/1) — 農場規模消化槽の温度、pH、滞留時間、ガス量、メタン濃度、固形分減少と気象。 `現場測定` `公開データ入口` `ZIP`
- <a id="dataset-muscatine-codigestion"></a>[Muscatine full-scale anaerobic co-digestion](https://doi.org/10.25820/data.006715) — 2020～2023年の実施設における産業系有機廃棄物・下水汚泥の混合消化。分単位SCADA、バイオガス、分析・運転記録。 `現場測定` `公開データ入口` `Tabular data` · [論文・関連資料](https://doi.org/10.1021/acsestengg.3c00435)
- <a id="dataset-kalbro"></a>[KALBRO Biodegradable Waste Recovery Dataset](https://zenodo.org/records/21079219) — 食品廃棄物・汚泥のバッチ、実験室、パイロット共消化、BMP、組成、微生物、LCA。 `実験・現場試験` `公開データ入口` `data archive`
- <a id="dataset-agro-ad"></a>[Pilot-Scale Anaerobic Digestion of On-Farm Agro-Residues](https://zenodo.org/records/15691684) — 農業残渣のパイロット嫌気消化、高温後消化と消化残渣品質のデータ。 `実験・現場試験` `公開データ入口` `XLSX` · [論文・関連資料](https://doi.org/10.1016/j.wmb.2025.100201)
- <a id="dataset-yeast-ad"></a>[Biogas Production from Concentrated Yeast Biomass](https://zenodo.org/records/3461520) — 2018–2019年の濃縮酵母バイオマスの中温・高温嫌気消化測定。 `実験・現場試験` `公開データ入口` `XLSX`
- <a id="dataset-compost-manure"></a>[Biochar-Poultry Manure Compost](https://zenodo.org/records/4763775) — 鶏ふん・バイオ炭堆肥の温度計測と原料・混合物・製品の栄養分析。 `実験・現場試験` `公開データ入口` `CSV; XLSX`
- <a id="dataset-northsea-compost"></a>[North Sea Region Compost Dataset](https://zenodo.org/records/17660929) — 119堆肥試料の物理・化学・生物学的性質67項目の測定。 `実験・現場試験` `公開データ入口` `tabular`
- <a id="dataset-bioplastic-compost"></a>[Bioplastic Compost Data](https://zenodo.org/records/4058568) — 市民科学による4つのコンポスターの温度・外観・臭気観察。 `実験・現場試験` `公開データ入口` `spreadsheet`
- <a id="dataset-france-industrial-compost"></a>[Full-scale industrial composting experiments](https://entrepot.recherche.data.gouv.fr/dataverse/full_scale_composting) — 実規模の制御堆肥化試験。約4か月の温度、水分、品質、プラスチック分解、水・エネルギー使用量。13件のデータを一括掲載。 `実験・現場試験` `公開データ入口` `Tables; images` · [論文・関連資料](https://doi.org/10.1016/j.biortech.2024.130670)
- <a id="dataset-ad-emission"></a>[Whole-Site Methane Emissions from Anaerobic Digestion Plants](https://zenodo.org/records/14165793) — 施設構成別のメタン排出係数を支える一次・二次データ。 `混合資料` `公開データ入口` `tabular`

<a id="landfill"></a>
## 埋立・浸出水・埋立地採掘

- <a id="dataset-etlf-leachate"></a>[Elevated-temperature landfill leachate](https://catalog.data.gov/dataset/dataset-of-leachate-parameters-from-an-elevated-temperature-landfill) — 実埋立地の地下発熱事象前・発生中の浸出水量と組成。異常昇温と浸出水応答の研究に利用可能。 `現場測定` `公開データ入口` `XLSX` · [論文・関連資料](https://doi.org/10.1016/j.wasman.2023.10.001)
- <a id="dataset-pfas-primary-secondary-leachate"></a>[PFAS in primary and secondary landfill leachate](https://catalog.data.gov/dataset/pfas-in-primary-and-secondary-leachate) — 一次・二次浸出水試料のPFAS濃度。論文図表の基礎データであり連続運転記録ではない。 `現場測定` `公開データ入口` `XLSX` · [論文・関連資料](https://doi.org/10.1016/j.jhazmat.2025.138705)
- <a id="dataset-pfas-landfill-liquids"></a>[PFAS in landfill gas condensate and aqueous liquids](https://catalog.data.gov/dataset/gas-condensate-and-aqueous-liquids-data) — 浸出水、埋立ガス凝縮水、雨水、地下水のPFAS測定。媒体間比較の論文図表データ。 `現場測定` `公開データ入口` `XLSX` · [論文・関連資料](https://doi.org/10.1016/j.chemosphere.2023.137903)
- <a id="dataset-epa-lmop"></a>[EPA LMOP Landfill Technical Data](https://www.epa.gov/lmop/landfill-technical-data) — 米国2,600超の都市ごみ埋立地の稼働状況、容量、埋立量、ガス回収・エネルギー事業。 `行政報告・統計` `データポータル` `XLSX`
- <a id="dataset-ohio-leachate"></a>[Ohio MSW Landfill Leachate Volumes and Surface Areas](https://data.mendeley.com/datasets/rmn843c3bk/4) — オハイオ州の埋立地の月別浸出水量、施設ID、面積、管理方法。 第4版に図表対応ワークブックを追加。同一資源として掲載。 `行政報告・統計` `公開データ入口` `CSV; XLSX` · [論文・関連資料](https://www.sciencedirect.com/science/article/pii/S2352340923000793)
- <a id="dataset-etlf-gas"></a>[Elevated-temperature landfill gas characteristics](https://catalog.data.gov/dataset/elevated-temperature-landfill-gas-characteristics) — 複数の異常高温埋立地のガス井測定値。事業者の州当局への報告をEPAが分析した二次資料。 `行政報告・統計` `公開データ入口` `XLSX` · [論文・関連資料](https://doi.org/10.23719/1527938)
- <a id="dataset-leachate-sbr"></a>[Long-Term Pilot SBR Nitrification of Landfill Leachate (V2)](https://data.mendeley.com/datasets/269yr8p4ch/2) — 61週間のパイロットSBR運転、水質、酸化速度、微生物シーケンスデータ。 `実験・現場試験` `公開データ入口` `XLSX` · [論文・関連資料](https://doi.org/10.1016/j.jwpe.2024.106895)
- <a id="dataset-leachate-ammonia"></a>[Integrated Two-Stage Stripping for Ammonia Recovery from Landfill Leachate](https://data.mendeley.com/datasets/nr56kpzz4s/1) — CO2ストリッピング速度、アンモニア回収最適化、GC-MS、運転費の実験・モデル図表データ。 `混合資料` `公開データ入口` `XLSX`
- <a id="dataset-us-landfill-methane"></a>[Quantifying Methane Emissions from United States Landfills](https://zenodo.org/records/10642570) — 航空観測メタンプルーム画像、マスク、検出表。EPA関連表に推定排出率と不確かさ。 `推計・集約` `公開データ入口` `GeoTIFF; CSV; XLSX` · [論文・関連資料](https://catalog.data.gov/dataset/dataset-for-science-2024-publication)
- <a id="dataset-global-hsi-methane"></a>[Global Identification of Solid Waste Methane Super Emitters](https://zenodo.org/records/13643544) — 衛星ハイパースペクトル検索値、埋立地排出時系列と画像。排出率は推定。 `推計・集約` `公開データ入口` `CSV; NetCDF; images` · [論文・関連資料](https://doi.org/10.1021/acs.est.4c14196)
- <a id="dataset-ghgsat-landfill"></a>[GHGSat Global Landfill Plume Dataset](https://zenodo.org/records/16641834) — GHGSatのプルーム検出・非検出観測。埋立地排出量の不確かさ解析向け。 `推計・集約` `公開データ入口` `CSV` · [論文・関連資料](https://www.nature.com/articles/s41586-025-09683-8)
- <a id="dataset-china-landfill-mining"></a>[Strategic Landfill Mining in China – Research Data](https://zenodo.org/records/17068980) — 中国の埋立地採掘の経済・環境評価に関する図表元データ。現地生データではない。版は原資料参照。 `推計・集約` `公開データ入口` `data archive`
- <a id="dataset-leachate-isotopes"></a>[Stable Isotopes for Localizing Landfill Leachate Leaks](https://data.mendeley.com/datasets/bmf3snst4p/1) — 公表済み12埋立地事例の380観測、安定同位体・汚染指標・水化学・採取背景。 `推計・集約` `公開データ入口` `XLSX`

<a id="recycling"></a>
## 資源回収・再生プロセス

- <a id="dataset-plastic-pyrolysis"></a>[Optimization of Pyrolysis Processes for Mixed Plastic Waste (V3)](https://data.mendeley.com/datasets/zjkmpf5hfz/3) — リマ大学の混合PET/HDPE触媒熱分解実験16回と最適化・シミュレーション資料。 `実験・現場試験` `公開データ入口` `data archive`
- <a id="dataset-co-hydropyrolysis"></a>[Chilean Oak and Polyethylene Co-Hydropyrolysis](https://data.mendeley.com/datasets/6xb48vg9rb/1) — 木質バイオマスとLDPE/HDPEの触媒・非触媒熱変換の実験計画データ。 `実験・現場試験` `公開データ入口` `tabular`
- <a id="dataset-battery-blackmass"></a>[NMC Black Mass Characterization](https://zenodo.org/records/14918160) — 使用済みLi-ion電池由来NMCブラックマスの材料評価、図表・計算データ。 `実験・現場試験` `公開データ入口` `data archive`
- <a id="dataset-recycled-cells"></a>[CERBEA 18650 Recycled Cell Characterization](https://zenodo.org/records/14878726) — 回収18650形Li-ionセル360個の電気特性と外観記録。 `実験・現場試験` `公開データ入口` `tabular; images`
- <a id="dataset-sludge-pyrolysis"></a>[Sewage Sludge Pyrolysis Kinetics and Biofuel Data](https://data.mendeley.com/datasets/r4tb4nbsbc/1) — 汚泥熱分解の熱重量測定、炭のXRF、非凝縮ガス評価。 `実験・現場試験` `公開データ入口` `tabular`
- <a id="dataset-pet-mfa"></a>[US PET Recycling Material Flows and MRF Calculations](https://catalog.data.gov/dataset/recycling-of-plastics-in-the-united-states-data-for-pet-flows-for-material-flow-analysis-a) — PETのマテリアルフロー、選別・再生施設計算の2表。生の運転時系列ではない。 `推計・集約` `データポータル` `XLSX`
- <a id="dataset-copyrolysis-condensation"></a>[Bio-Oil Yield from Biomass and Plastic Co-Pyrolysis (V2)](https://data.mendeley.com/datasets/46935ny6vz/2) — 原料組成、熱分解条件、凝縮条件別のバイオオイル収率のモデリングデータ。 `推計・集約` `公開データ入口` `tabular`
- <a id="dataset-neodymium-flows"></a>[Neodymium Life Cycle and Material Flow Assumptions](https://zenodo.org/records/8370118) — 欧州のNd物質フローモデル入力。製品寿命、Nd含有量、部品重量、廃棄時の行き先。 `モデル・インベントリ` `公開データ入口` `ODS`

<a id="residue"></a>
## 灰・スラグ・産業残渣

- <a id="dataset-zurich-ash-monitoring"></a>[Swiss MSWI bottom ash long-term monitoring](https://doi.org/10.1016/j.dib.2020.106261) — スイス6焼却施設の10年間の月別混合試料、化学組成・溶出試験。論文付属データ。 `現場測定` `公開データ入口` `XLSX` · [論文・関連資料](https://doi.org/10.1016/j.wasman.2020.07.038)
- <a id="dataset-poland-fly-ash"></a>[Critical elements in MSWI fly ash, Southern Poland](https://github.com/MonikaChu/CriticalElementsFlyAshMSWI_SouthernPoland) — 焼却飛灰中の重要元素の実測データ。30試料、24分析変数。 `現場測定` `公開データ入口` `Tabular data` · [論文・関連資料](https://doi.org/10.3390/pr14193061)
- <a id="dataset-taiwan-bottom-ash"></a>[Taiwan incinerator bottom ash test records](https://data.moenv.gov.tw/en/dataset/detail/FAC_S_07) — 施設別の主灰試験日・報告日、重金属・ダイオキシン測定結果。月次更新。 `行政報告・統計` `データポータル` `CSV; JSON; XML`
- <a id="dataset-taiwan-flyash-stabilized"></a>[Taiwan stabilized fly ash test records](https://data.gov.tw/dataset/88283) — 安定化飛灰の重金属・ダイオキシン測定値と圧縮強度、施設名、報告・試験日。月次更新。 `行政報告・統計` `データポータル` `CSV; JSON; XML`
- <a id="dataset-global-tailings"></a>[Global Tailings Portal](https://tailing.grida.no/) — 事業者開示による1,800超の尾鉱施設の台帳。位置・貯留・リスク特性でありリアルタイム計測ではない。 `行政報告・統計` `データポータル` `Interactive database` · [論文・関連資料](https://tailing.grida.no/about)
- <a id="dataset-mswi-ash-epma"></a>[MSWI Bottom Ash EPMA and XRD Data](https://data.mendeley.com/datasets/8prbtpdstm/1) — 焼却主灰の電子プローブ微小分析、X線回折、鉱物・化学相データ。 `実験・現場試験` `公開データ入口` `EPMA; XRD` · [論文・関連資料](https://doi.org/10.1016/j.hazadv.2026.101134)
- <a id="dataset-bottom-ash-soil"></a>[MSWI Bottom Ash Premixed Fluidized Solidified Soil](https://data.mendeley.com/datasets/gkc753r7xm/1) — 焼却主灰を配合した流動化固化土の力学特性試験。 `実験・現場試験` `公開データ入口` `tabular`
- <a id="dataset-coal-biomass-ash"></a>[Fly and Bottom Ash from Biomass and Coal](https://zenodo.org/records/20034038) — ストーカ・流動床のバイオマス／石炭灰の建材利用向け性状データ。 `実験・現場試験` `公開データ入口` `data archive`
- <a id="dataset-low-clinker-cement"></a>[Low-Clinker Ternary Cementitious Systems with Fly Ash and Slag](https://zenodo.org/records/18758773) — フライアッシュ・高炉スラグを含む低クリンカー系セメントの性能・水和実験。 `実験・現場試験` `公開データ入口` `data archive`
- <a id="dataset-china-bottom-ash-ctgan"></a>[MSWI bottom ash measurements and CTGAN augmentation](https://github.com/JiayueZZZ1016/BA-CTGAN-ML) — 実測主灰データとCTGANによる生成データを別ファイルで提供。実測と合成を区別する。 `混合資料` `公開データ入口` `XLSX; CSV`
- <a id="dataset-flyash-dioxin"></a>[Fly Ash Dioxin Thermal Treatment ML Dataset](https://data.mendeley.com/datasets/btdthtxhp2/1) — 12文献の102試料からなる飛灰低温熱処理の組成、条件、ダイオキシンデータ。 `推計・集約` `公開データ入口` `tabular`
- <a id="dataset-futuram-ash-slag-sludge"></a>[FUTURAM ash, slag and sludge composition](https://doi.org/10.5281/zenodo.20340605) — 文献を標準化した組成データ。8,546点、518試料、183資料、11種類の産業廃棄物流。単一施設の時系列ではない。 `推計・集約` `公開データ入口` `Tabular data` · [論文・関連資料](https://www.sciencedirect.com/science/article/pii/S2352340926009613)

<a id="construction"></a>
## 建設・解体廃棄物

- <a id="dataset-beijing-cwd-landfills"></a>[Beijing construction and demolition waste landfill imagery](https://zenodo.org/records/10686118) — 北京市昌平・大興の建設廃棄物処分場の高解像度衛星画像と注釈。リモートセンシング分割用。 `現場測定` `公開データ入口` `ZIP; images` · [論文・関連資料](https://doi.org/10.1038/s41597-024-03240-0)
- <a id="dataset-codd"></a>[Construction and Demolition Waste Object Detection Dataset (CODD V3)](https://data.mendeley.com/datasets/wds85kt64j/3) — 制御された選別プラットフォームの3,129 RGB画像、16,545注釈、建設廃棄物10分類。 `実験・現場試験` `公開データ入口` `images; boxes; masks` · [論文・関連資料](https://doi.org/10.1016/j.wasman.2024.02.017)
- <a id="dataset-recycled-concrete"></a>[Experimental Recycled Aggregate Concrete Dataset (V2)](https://data.mendeley.com/datasets/5wkxzmzwnz/2) — 再生骨材コンクリートの188実験配合。圧縮強度の予測向け。 `実験・現場試験` `公開データ入口` `tabular`
- <a id="dataset-cdw-tracking"></a>[Construction and Demolition Waste Dynamic Tracking Dataset](https://zenodo.org/records/17447590) — 実験室の動くコンベヤで取得した建設廃棄物の高解像度画像1,630枚。 `実験・現場試験` `公開データ入口` `images; models`
- <a id="dataset-cdw-stock-flow"></a>[FutuRaM Construction and Demolition Waste Stock and Flow](https://zenodo.org/records/20592828) — 建設・解体廃棄物のストック・フローと回収モデル結果。建物組成入力も関連資料。 `モデル・インベントリ` `公開データ入口` `data archive` · [論文・関連資料](https://zenodo.org/records/20121343)
- <a id="dataset-mmcdwaste"></a>[MM-CDWaste](https://zenodo.org/records/17874659) — 混合建設廃棄物画像4,786枚・9材質。Zenodoのファイルはアクセス制限あり。 `取得条件未確認` `要申請` `images`

<a id="hazard"></a>
## 有害・医療・電子廃棄物

- <a id="dataset-epa-rcra"></a>[EPA RCRA Hazardous Waste Biennial Report](https://rcrapublic.epa.gov/rcra-hwip/data-access/filter-datasets/details/9) — 有害廃棄物の発生・処理・輸送・受入れ報告と過去のデータ表。 `行政報告・統計` `データポータル` `ZIP; CSV` · [論文・関連資料](https://usepa.github.io/hwip/data/downloads-help/)
- <a id="dataset-medical-waste"></a>[Medical-Waste-4.0](https://zenodo.org/records/7709001) — 医療廃棄物の一次選別用RGB・ステレオ画像。手袋、ガーゼ、保護具など。 `実験・現場試験` `公開データ入口` `RGB; stereo images` · [論文・関連資料](https://github.com/cnr-isti-silab/Medical-Waste-4.0-Dataset)
- <a id="dataset-etid"></a>[E-Tadweer Image Dataset (ETID)](https://data.mendeley.com/datasets/bndsgcspbx/1) — 公開の電子廃棄物画像とスマート回収端末画像の統合データ。元データとの重複に注意。 `混合資料` `公開データ入口` `images`
- <a id="dataset-global-ewaste"></a>[Global E-waste Statistics Partnership](https://globalewaste.org/) — 国・地域別電子廃棄物の発生、収集、リサイクル統計と推計。 `混合資料` `データポータル` `data portal`
- <a id="dataset-china-covid-medical"></a>[Chinese city-level COVID-19 medical waste dataset](https://github.com/logiczhl/COVID-19-Medical-Waste-Dataset) — 中国343都市の医療廃棄物発生量・処理能力・感染検査等の入力データ。緊急処理能力の推計も含み、施設の時系列ではない。 `混合資料` `公開データ入口` `XLSX` · [論文・関連資料](https://www.nature.com/articles/s41893-025-01550-8)

<a id="environment"></a>
## 環境監視・不法投棄検出

- <a id="dataset-aerialwaste"></a>[AerialWaste (V3)](https://zenodo.org/records/12607190) — 11,700超の航空画像、ごみ有無ラベル、多ラベル分類、一部の位置マスク。 `現場測定` `公開データ入口` `images; JSON; masks` · [論文・関連資料](https://github.com/rnt-pmi/AerialWaste)
- <a id="dataset-taco"></a>[TACO: Trash Annotations in Context](https://github.com/pedropro/TACO) — 道路、海岸、森林などの散乱ごみ画像と階層ラベル、人手注釈。 `現場測定` `公開データ入口` `images; annotations` · [論文・関連資料](https://zenodo.org/records/3587843)
- <a id="dataset-uavvaste"></a>[UAVVaste](https://github.com/PUTvision/UAVVaste) — 低高度UAVの散乱ごみ画像と検出・分割注釈。 `現場測定` `公開データ入口` `images; COCO` · [論文・関連資料](https://www.mdpi.com/2072-4292/13/5/965)
- <a id="dataset-macroplastics"></a>[Local-to-Global Macroplastic Pollution Inventory](https://doi.org/10.5061/dryad.8cz8w9gxb) — モデルによる大きなプラスチックごみ発生、収集、散乱と野焼きの空間排出インベントリ。 `推計・集約` `公開データ入口` `data archive` · [論文・関連資料](https://www.nature.com/articles/s41586-024-07758-6)

<a id="lca"></a>
## ライフサイクル評価・物質フロー・炭素

- <a id="dataset-kiln-coprocess-lca"></a>[Chinese Industrial Kiln Co-Processing MSW LCA](https://nbsdc.cn/general/dataDetail?id=67424119195d262b8b446a81&type=1) — 実証事業の生産データと文献から構築した中国の産業炉共処理LCI。 `混合資料` `データポータル` `data archive`
- <a id="dataset-oecd-plastic-flows"></a>[OECD Plastic Waste Estimates](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ENV.EEI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_PW%40DF_PW&df%5Bvs%5D=1.0&lc=en) — 1990–2019年の世界15地域のプラスチック廃棄物と最終処理先のモデル推計。 `推計・集約` `データポータル` `SDMX; CSV`
- <a id="dataset-china-city-decarbon"></a>[City-Specific MSW Decarbonization Pathways in China](https://zenodo.org/records/22045578) — 中国277都市の2023年処理経路別温室効果ガス推計とインフラ転換分析。 Zenodoファイルはアクセス制限あり。 `推計・集約` `要申請` `data archive`
- <a id="dataset-food-waste-lci"></a>[EPA Food Waste Management LCI Tool](https://catalog.data.gov/dataset/food-waste-management-life-cycle-inventory-tool-v1-0-0) — 食品廃棄物の嫌気消化、堆肥化、焼却、埋立のパラメータ化Excel LCI。運転時系列ではない。 `モデル・インベントリ` `データポータル` `XLSX; ZIP` · [論文・関連資料](https://doi.org/10.1016/j.dib.2024.111174)
- <a id="dataset-msw-lci"></a>[Life Cycle Inventories of Waste Management Processes](https://doi.org/10.1016/j.dib.2018.05.067) — 論文補足Excelの収集、選別、再生、熱処理、回収材のLCIと仮定。 `モデル・インベントリ` `公開データ入口` `XLSX supplement` · [論文・関連資料](https://www.research-collection.ethz.ch/entities/publication/60128b57-547b-4e1b-b705-898aa3ac8bc9)
- <a id="dataset-plastic-lci"></a>[Life-Cycle Inventory for Plastic Waste Treatment](https://doi.org/10.5281/zenodo.16728644) — プラスチックのリサイクル、焼却、埋立、野外処分、国際輸送の統合LCI。 `モデル・インベントリ` `公開データ入口` `data archive`
- <a id="dataset-japan-wte-carbon"></a>[Japan MSWI Carbon Management Pathways](https://zenodo.org/records/21830688) — 日本の電力地域別、焼却施設の13のCO2管理経路のモデルデータ・コード。 `モデル・インベントリ` `公開データ入口` `data; code`

<a id="related"></a>
## 関連資料

関連プロジェクト：[smart-water-datasets](https://github.com/ZhengyuWang42/smart-water-datasets)。
- [出典確認](docs/source-review.md)
- [機械可読カタログ / data dictionary](docs/data-dictionary.md)

<a id="contribute"></a>
## 利用と貢献

データ取得・引用には原資料をご利用ください。出典が明確なデータセット、特に現場運転データの追加を歓迎します。[貢献ガイド](CONTRIBUTING.md)・[更新履歴](CHANGELOG.md)を参照してください。
