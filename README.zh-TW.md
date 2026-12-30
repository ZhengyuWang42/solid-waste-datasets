# Solid Waste Datasets · 固體廢棄物資料集

![Catalog](https://img.shields.io/badge/catalog-76%20entries-blue)

**Language**: [English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md)

[CSV](data/datasets.csv) | [JSON](data/datasets.json) | [貢獻指南](CONTRIBUTING.md) | [來源查核](docs/source-review.md)

面向固體廢棄物科研、工程應用與人工智慧的公開資料資源索引，涵蓋環衛清運、智慧分選、處理處置、資源化利用及環境評估全流程。

**更新日期: 2026-12-30 · 76 項資料資源 · 12 個技術類別 · 25 個業務情境.**

## 分類目錄

- [依任務快速選資料](#quick-start)
- [固廢產生量、組成與清冊](#stats) (6)
- [環衛清運、運輸與調度](#collection) (3)
- [固廢識別與智慧分選](#sorting) (10)
- [垃圾焚化與能源化](#wte) (7)
- [有機固廢、厭氧消化與堆肥](#organic) (8)
- [掩埋、滲濾液與掩埋場資源化](#landfill) (9)
- [資源回收與再生利用製程](#recycling) (8)
- [灰渣、爐渣與工業固廢](#residue) (5)
- [營建與拆除廢棄物](#construction) (5)
- [有害廢棄物、醫療廢棄物與電子廢棄物](#hazard) (4)
- [環境監測與垃圾堆置識別](#environment) (4)
- [生命週期評估、物質流與碳排放](#lca) (7)
- [相關資源](#related)
- [使用與貢獻](#contribute)

<a id="data-types"></a>
## 資料類型與存取方式

- **資料來源**: 現場實測 / 監管／官方統計 / 實驗／中試 / 混合來源 / 推算／彙編 / 模型／清冊 / 採集來源待確認.
- **存取方式**: 公開資料入口 / 資料平臺 / 須申請.
- **授權 / 格式**: [CSV](data/datasets.csv) / [JSON](data/datasets.json). 受限檔案須向資料提供者申請。

<a id="quick-start"></a>
## 依任務快速選資料

涵蓋源頭與清運、處理處置、資源化利用、環境監測與監管、系統評估與低碳轉型五個板塊。每項資源在技術分類中僅收錄一次，跨情境推薦不重複計數。
[依任務快速選資料 (JSON)](data/business_scenarios.json)

### 源頭與清運

| 業務情境 | 推薦資料集 |
| --- | --- |
| 垃圾產生量預測與規劃 | [紐約環衛每月清運量](https://data.cityofnewyork.us/d/ebb7-mvp5) · [全球固體廢棄物資料庫](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) · [OECD 都市垃圾產生及處理](https://www.oecd.org/en/data/indicators/municipal-waste.html) · [中國337城市工業固廢清冊](https://doi.org/10.6084/m9.figshare.28504682) |
| 垃圾組成與熱物性分析 | [紐約2023垃圾組成調查](https://data.cityofnewyork.us/dataset/DSNY-Waste-Characterization-2023-Main-Sort-Results/bpea-2i5q) · [垃圾熱物性及組成文獻資料庫](https://zenodo.org/records/18928774) · [全球固體廢棄物資料庫](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) |
| 垃圾桶滿溢預測與清運需求 | [葡萄牙垃圾桶滿溢感測資料](https://zenodo.org/records/14988663) · [蒙特維多清運路線基準](https://data.mendeley.com/datasets/d2pw5j592y/1) |
| 環衛車輛調度與清運事件識別 | [環衛車輛多感測器清運事件](https://github.com/AI4WASTE/Dataset) · [蒙特維多清運路線基準](https://data.mendeley.com/datasets/d2pw5j592y/1) |
| 工業輸送帶目標偵測與分割 | [工業垃圾分選視覺基準](https://zenodo.org/records/6412647) · [工業回收分選廠影像資料](https://github.com/AIRI-Institute/WaRP) · [密集工業分選偵測資料](https://github.com/sarainacio/SortWaste) · [真實分選廠RGB與高光譜資料](https://zenodo.org/records/10880544) · [混合可回收物輸送帶影像](https://zenodo.org/records/10972941) |
| 垃圾分類與光譜材質識別 | [真實分選廠RGB與高光譜資料](https://zenodo.org/records/10880544) · [真實掩埋場垃圾影像分類](https://doi.org/10.24432/C5SS4G) · [經典六類垃圾影像分類](https://github.com/garythung/trashnet) · [大型垃圾多光譜分類](https://zenodo.org/records/14616139) · [塑膠與基底混合光譜庫](https://zenodo.org/records/14419753) · [原生聚合物板材高光譜](https://zenodo.org/records/18641968) |

### 處理處置

| 業務情境 | 推薦資料集 |
| --- | --- |
| 焚化爐製程建模與運轉最佳化 | [北京魯家山垃圾焚化運轉資料](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) · [北京高安屯CO排放建模資料](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) · [廢碳粉與污泥流化床煙氣資料](https://zenodo.org/records/19817367) |
| 煙氣污染物與戴奧辛分析 | [北京高安屯CO排放建模資料](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) · [全中國生活垃圾焚化自動監測公開平臺](https://xxgk.envsc.cn/) · [有害廢棄物迴轉窯中試戴奧辛實驗](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) · [廢碳粉與污泥流化床煙氣資料](https://zenodo.org/records/19817367) |
| 焚化發電效率與設施對標 | [北京魯家山垃圾焚化運轉資料](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) · [中國876座焚化廠資源與污染清冊](https://doi.org/10.6084/m9.figshare.30119083) · [中國焚化效率與能源最佳化研究資料](https://doi.org/10.6084/m9.figshare.30801542) |
| 厭氧消化與產氣預測 | [農場沼氣裝置製程及氣象監測](https://data.mendeley.com/datasets/gk3f363sfg/1) · [廚餘與污泥協同消化實驗資料](https://zenodo.org/records/21079219) · [農業廢棄物中試厭氧消化](https://zenodo.org/records/15691684) · [廢酵母生物質厭氧消化](https://zenodo.org/records/3461520) |
| 堆肥製程及產品品質 | [生物炭雞糞堆肥工藝資料](https://zenodo.org/records/4763775) · [北海地區119份堆肥性質](https://zenodo.org/records/17660929) · [家庭堆肥生物塑膠觀察資料](https://zenodo.org/records/4058568) |
| 滲濾液產量、處理與滲漏 | [俄亥俄州掩埋場滲出水量及面積](https://data.mendeley.com/datasets/rmn843c3bk/3) · [垃圾滲濾液中試SBR長期硝化資料](https://data.mendeley.com/datasets/269yr8p4ch/2) · [掩埋場滲濾液滲漏穩定同位素資料庫](https://data.mendeley.com/datasets/bmf3snst4p/1) · [滲濾液兩級吹脫氨回收](https://data.mendeley.com/datasets/nr56kpzz4s/1) |
| 掩埋氣與甲烷監測 | [美國掩埋場與掩埋氣計畫清冊](https://www.epa.gov/lmop/landfill-technical-data) · [美國掩埋場甲烷羽流與排放估計](https://zenodo.org/records/10642570) · [全球固廢甲烷超級排放源](https://zenodo.org/records/13643544) · [全球掩埋場GHGSat羽流觀測](https://zenodo.org/records/16641834) |
| 掩埋場開採與區域資源化評估 | [中國掩埋場開採資源化策略資料](https://zenodo.org/records/17068980) · [美國掩埋場與掩埋氣計畫清冊](https://www.epa.gov/lmop/landfill-technical-data) |

### 資源化利用

| 業務情境 | 推薦資料集 |
| --- | --- |
| 廢塑膠回收與流向分析 | [美國PET回收物質流與分選核算](https://catalog.data.gov/dataset/recycling-of-plastics-in-the-united-states-data-for-pet-flows-for-material-flow-analysis-a) · [OECD 塑膠廢棄物流估算](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ENV.EEI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_PW%40DF_PW&df%5Bvs%5D=1.0&lc=en) · [塑膠廢棄物處理生命週期清冊](https://doi.org/10.5281/zenodo.16728644) |
| 熱解產率、動力學與製程最佳化 | [混合廢塑膠催化熱解實驗](https://data.mendeley.com/datasets/zjkmpf5hfz/3) · [木材與聚乙烯協同加氫熱解](https://data.mendeley.com/datasets/6xb48vg9rb/1) · [生物質與塑膠共熱解產油資料](https://data.mendeley.com/datasets/46935ny6vz/2) · [污泥熱解動力學與燃料產物](https://data.mendeley.com/datasets/r4tb4nbsbc/1) |
| 廢電池與關鍵資源回收 | [廢鋰離子電池黑粉表徵](https://zenodo.org/records/14918160) · [回收18650電池性能表徵](https://zenodo.org/records/14878726) · [產品釹資源循環及物質流參數](https://zenodo.org/records/8370118) |
| 焚化灰渣表徵與污染控制 | [焚化底渣EPMA及XRD資料](https://data.mendeley.com/datasets/8prbtpdstm/1) · [飛灰低溫熱處理戴奧辛文獻資料](https://data.mendeley.com/datasets/btdthtxhp2/1) · [生物質與煤燃燒灰渣性質](https://zenodo.org/records/20034038) |
| 再生建材配比與性能預測 | [焚化底渣流態固化土力學實驗](https://data.mendeley.com/datasets/gkc753r7xm/1) · [粉煤灰及礦渣低熟料膠凝體系](https://zenodo.org/records/18758773) · [再生粒料混凝土抗壓實驗](https://data.mendeley.com/datasets/5wkxzmzwnz/2) · [生物質與煤燃燒灰渣性質](https://zenodo.org/records/20034038) |
| 營建廢棄物分選與資源回收 | [營建拆除廢棄物視覺偵測](https://data.mendeley.com/datasets/wds85kt64j/3) · [營建廢棄物移動輸送帶追蹤](https://zenodo.org/records/17447590) · [營建廢棄物存量流量及資源回收模型](https://zenodo.org/records/20592828) · [混合營建廢棄物多標籤資料](https://zenodo.org/records/17874659) (須申請) |

### 環境監測與監管

| 業務情境 | 推薦資料集 |
| --- | --- |
| 有害廢棄物申報監管與流向追蹤 | [美國有害廢棄物雙年度監管資料](https://rcrapublic.epa.gov/rcra-hwip/data-access/filter-datasets/details/9) · [有害廢棄物迴轉窯中試戴奧辛實驗](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) |
| 醫療廢棄物與電子廢棄物識別 | [醫療廢棄物RGB與立體影像](https://zenodo.org/records/7709001) · [電子廢棄物識別影像集](https://data.mendeley.com/datasets/bndsgcspbx/1) · [全球電子廢棄物統計](https://globalewaste.org/) |
| 違規堆置與散落垃圾識別 | [非法垃圾堆置遙測影像](https://zenodo.org/records/12607190) · [自然場景垃圾偵測與分割](https://github.com/pedropro/TACO) · [無人機低空垃圾識別](https://github.com/PUTvision/UAVVaste) · [全球大型塑膠污染排放清冊](https://doi.org/10.5061/dryad.8cz8w9gxb) |

### 系統評估與低碳轉型

| 業務情境 | 推薦資料集 |
| --- | --- |
| 生命週期清冊與環境效益比較 | [工業窯爐協同處置都市固廢LCA](https://nbsdc.cn/general/dataDetail?id=67424119195d262b8b446a81&type=1) · [固廢管理製程生命週期清冊](https://doi.org/10.1016/j.dib.2018.05.067) · [美國廚餘處理生命週期清冊工具](https://catalog.data.gov/dataset/food-waste-management-life-cycle-inventory-tool-v1-0-0) · [塑膠廢棄物處理生命週期清冊](https://doi.org/10.5281/zenodo.16728644) |
| 碳排放清冊及減碳路徑 | [厭氧消化廠甲烷排放資料](https://zenodo.org/records/14165793) · [中國277城市固廢碳排放與轉型](https://zenodo.org/records/22045578) (須申請) · [日本垃圾焚化碳捕捉利用路徑](https://zenodo.org/records/21830688) · [中國焚化效率與能源最佳化研究資料](https://doi.org/10.6084/m9.figshare.30801542) |

<a id="stats"></a>
## 固廢產生量、組成與清冊

- <a id="dataset-nyc-tonnage"></a>[紐約環衛每月清運量 (DSNY Monthly Tonnage Data)](https://data.cityofnewyork.us/d/ebb7-mvp5) — 紐約環衛部門過磅統計的居民及機構每月清運量。 `現場實測` `資料平臺` `CSV; API` · [論文 / 相關來源](https://www.nyc.gov/site/dsny/resources/statistics/dsny-monthly-curbside-collection.page)
- <a id="dataset-oecd-municipal"></a>[OECD 都市垃圾產生及處理 (OECD Municipal Waste Generation and Treatment)](https://www.oecd.org/en/data/indicators/municipal-waste.html) — 都市垃圾年度產生及處理方式統計，提供 SDMX 介面。 `監管／官方統計` `資料平臺` `SDMX; CSV` · [論文 / 相關來源](https://sdmx.oecd.org/public/rest/data/OECD.ENV.EPI,DSD_MUNW@DF_MUNW,/.A.MUNICIPAL.T?startPeriod=2015&dimensionAtObservation=AllDimensions)
- <a id="dataset-what-a-waste"></a>[全球固體廢棄物資料庫 (What a Waste Global Database (3.0))](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) — 217個國家及經濟體、262個城市的產生量、組成、清運及處理統計，含估算及預測。 `混合來源` `資料平臺` `XLSX; API` · [論文 / 相關來源](https://www.worldbank.org/en/publication/what-a-waste)
- <a id="dataset-china-industrial"></a>[中國337城市工業固廢清冊 (China Industrial Solid Waste Inventory (1990–2022))](https://doi.org/10.6084/m9.figshare.28504682) — 337城市1990—2022年工業廢棄物原始及機器學習補全資料，含2022年六大類。 `混合來源` `公開資料入口` `XLSX` · [論文 / 相關來源](https://www.nature.com/articles/s41597-025-05608-2)
- <a id="dataset-nyc-composition"></a>[紐約2023垃圾組成調查 (DSNY Waste Characterization 2023 – Main Sort)](https://data.cityofnewyork.us/dataset/DSNY-Waste-Characterization-2023-Main-Sort-Results/bpea-2i5q) — 居民、學校、公屋、街道垃圾實物分選調查及數量推算。 `混合來源` `資料平臺` `CSV; API` · [論文 / 相關來源](https://www.nyc.gov/site/dsny/resources/statistics/waste-characterization-data.page)
- <a id="dataset-waste-properties"></a>[垃圾熱物性及組成文獻資料庫 (Waste Characterization and Stochastic Analysis)](https://zenodo.org/records/18928774) — 生活垃圾組成及熱物性文獻彙編與機率分布，含統計模擬。 `混合來源` `公開資料入口` `data archive`

<a id="collection"></a>
## 環衛清運、運輸與調度

- <a id="dataset-portugal-bins"></a>[葡萄牙垃圾桶滿溢感測資料 (Ultra Sound Garbage Bin Sensor Reading Records)](https://zenodo.org/records/14988663) — 葡萄牙市政垃圾桶2021—2024年滿溢讀值、清運時間、容量、垃圾種類及位置，含原始與修正檔。 `現場實測` `公開資料入口` `CSV; ZIP`
- <a id="dataset-ai4waste"></a>[環衛車輛多感測器清運事件 (Annotated IoT Dataset of Waste Collection Events)](https://github.com/AI4WASTE/Dataset) — 環衛車GPS、速度、雷達、升降臂加速度及RFID，含人工複核及影片驗證的清運事件標籤。 `現場實測` `公開資料入口` `sensor time series; labels` · [論文 / 相關來源](https://doi.org/10.3390/data11020038)
- <a id="dataset-montevideo"></a>[蒙特維多清運路線基準 (SmartWaste MVD – Waste Management Routing Example)](https://data.mendeley.com/datasets/d2pw5j592y/1) — 10937個真實垃圾桶、134個清運分區及路徑矩陣；滿溢程度為模擬。 固定版本，其他版本見發佈平臺。 `混合來源` `公開資料入口` `data; code`

<a id="sorting"></a>
## 固廢識別與智慧分選

- <a id="dataset-spectralwaste"></a>[真實分選廠RGB與高光譜資料 (SpectralWaste)](https://zenodo.org/records/10880544) — 真實回收廠輸送帶原型採集同步RGB及224波段900–1700 nm高光譜影像，含分割標籤。 `現場實測` `公開資料入口` `RGB; HSI; masks` · [論文 / 相關來源](https://doi.org/10.1109/IROS58592.2024.10801797)
- <a id="dataset-zerowaste"></a>[工業垃圾分選視覺基準 (ZeroWaste)](https://zenodo.org/records/6412647) — 真實物料回收設施輸送帶影像、分割標註與未標註影格；子集見原始紀錄。 `現場實測` `公開資料入口` `images; masks` · [論文 / 相關來源](https://ai.bu.edu/zerowaste/)
- <a id="dataset-warp"></a>[工業回收分選廠影像資料 (WaRP)](https://github.com/AIRI-Institute/WaRP) — 工業分選場景28類可回收物，含偵測、分類及分割子集。 `現場實測` `公開資料入口` `images; boxes; masks` · [論文 / 相關來源](https://doi.org/10.1016/j.engappai.2023.107542)
- <a id="dataset-sortwaste"></a>[密集工業分選偵測資料 (SortWaste)](https://github.com/sarainacio/SortWaste) — 工業輸送帶俯視影像，含密集、重疊、變形可回收物偵測框。 `現場實測` `公開資料入口` `images; boxes` · [論文 / 相關來源](https://sortwaste.di.ubi.pt/)
- <a id="dataset-realwaste"></a>[真實掩埋場垃圾影像分類 (RealWaste)](https://doi.org/10.24432/C5SS4G) — 掩埋場環境採集4752張、9類垃圾影像；UCI與作者倉庫授權聲明不同，使用前核對。 `現場實測` `公開資料入口` `images` · [論文 / 相關來源](https://github.com/sam-single/realwaste)
- <a id="dataset-trashnet"></a>[經典六類垃圾影像分類 (TrashNet)](https://github.com/garythung/trashnet) — 白色背景2527張單物件影像、6類別，非工業輸送帶場景。 `實驗／中試` `公開資料入口` `images`
- <a id="dataset-bulky"></a>[大型垃圾多光譜分類 (Bulky Waste Classification From a Distance)](https://zenodo.org/records/14616139) — 大型垃圾材質識別實驗室多光譜資料。 `實驗／中試` `公開資料入口` `multispectral data`
- <a id="dataset-polymer-spectral"></a>[塑膠與基底混合光譜庫 (NIR/SWIR Spectral Library of Plastic-Substrate Mixtures)](https://zenodo.org/records/14419753) — PE、PET、PLA、PP、PVC、SBR等塑膠與基底混合物的反射/吸收光譜。 `實驗／中試` `公開資料入口` `CSV; ENVI`
- <a id="dataset-virgin-polymer"></a>[原生聚合物板材高光譜 (VIS-NIR Hyperspectral Images of Virgin Polymer Plates)](https://zenodo.org/records/18641968) — 24個原生聚合物樣品VIS/NIR原始及融合光譜，為參考材料而非真實廢塑膠。 `實驗／中試` `公開資料入口` `HSI`
- <a id="dataset-mixed-recyclables"></a>[混合可回收物輸送帶影像 (Images of Mixed-Type Recyclable Waste)](https://zenodo.org/records/10972941) — RECLAIM計畫混合可回收物RGB輸送帶影像，含PET、HDPE、鋁等；採集工況待確認。 `採集來源待確認` `公開資料入口` `images`

<a id="wte"></a>
## 垃圾焚化與能源化

- <a id="dataset-lujiashan"></a>[北京魯家山垃圾焚化運轉資料 (Beijing Lujiashan MSWI Process Dataset)](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) — 5761組60秒間隔實測，20個狀態變數，含爐溫、蒸汽流量、爐氧量及一次風。 `現場實測` `資料平臺` `XLSX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.qdjYXIaE)
- <a id="dataset-gaoantun"></a>[北京高安屯CO排放建模資料 (Beijing Gao'antun MSWI CO Modeling Dataset)](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) — 實際DCS一秒取樣經5分鐘平均及異常值剔除，含CO排放及製程變數。 `現場實測` `資料平臺` `time series`
- <a id="dataset-china-wte-cems"></a>[全中國生活垃圾焚化自動監測公開平臺 (China MSWI Automatic Monitoring Disclosure)](https://xxgk.envsc.cn/) — 公開五項煙氣污染物日平均值、爐溫曲線及資料標記；非完整DCS批次下載。 `監管／官方統計` `資料平臺` `web portal` · [論文 / 相關來源](https://ljgk.envsc.cn/index.html)
- <a id="dataset-hazwaste-dioxin"></a>[有害廢棄物迴轉窯中試戴奧辛實驗 (Pilot Rotary Kiln Hazardous Waste Dioxin Dataset)](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) — 有害廢棄物迴轉窯中試不同組成條件下戴奧辛生成與抑制實驗資料。 `實驗／中試` `資料平臺` `experimental data`
- <a id="dataset-toner-sludge"></a>[廢碳粉與污泥流化床煙氣資料 (Fluidised Bed Combustion of Toner Powder with Sewage Sludge)](https://zenodo.org/records/19817367) — 流化床燃燒試驗40分鐘、10秒間隔的多組分煙氣濃度。 `實驗／中試` `公開資料入口` `time series`
- <a id="dataset-china-wte-inventory"></a>[中國876座焚化廠資源與污染清冊 (China Sustainable Waste Incineration Inventory)](https://doi.org/10.6084/m9.figshare.30119083) — 2002—2022年876座焚化廠地理、工藝、運轉及副產物處理清冊與研究原始資料。 `混合來源` `公開資料入口` `data archive` · [論文 / 相關來源](https://www.nature.com/articles/s43247-025-02859-0)
- <a id="dataset-china-wte-efficiency"></a>[中國焚化效率與能源最佳化研究資料 (Efficiency Hierarchy of Waste Incineration in China – Source Data)](https://doi.org/10.6084/m9.figshare.30801542) — 全中國焚化能源與污染評估的圖表來源資料及程式碼，原始監測平臺另列。 `推算／彙編` `公開資料入口` `source data; code` · [論文 / 相關來源](https://www.nature.com/articles/s41467-026-69897-w)

<a id="organic"></a>
## 有機固廢、厭氧消化與堆肥

- <a id="dataset-farm-biogas"></a>[農場沼氣裝置製程及氣象監測 (Process Monitoring and Weather Data on Farm-Scale Biogas Digesters)](https://data.mendeley.com/datasets/gk3f363sfg/1) — 農場規模消化器溫度、pH、停留時間、產氣量、甲烷含量、揮發性固體去除及天氣。 `現場實測` `公開資料入口` `ZIP`
- <a id="dataset-kalbro"></a>[廚餘與污泥協同消化實驗資料 (KALBRO Biodegradable Waste Recovery Dataset)](https://zenodo.org/records/21079219) — 廚餘與污泥批次、實驗室及中試協同消化，含BMP、成分、微生物及LCA。 `實驗／中試` `公開資料入口` `data archive`
- <a id="dataset-agro-ad"></a>[農業廢棄物中試厭氧消化 (Pilot-Scale Anaerobic Digestion of On-Farm Agro-Residues)](https://zenodo.org/records/15691684) — 農業殘餘物中試厭氧消化與高溫後消化、消化殘餘物品質資料。 `實驗／中試` `公開資料入口` `XLSX` · [論文 / 相關來源](https://doi.org/10.1016/j.wmb.2025.100201)
- <a id="dataset-yeast-ad"></a>[廢酵母生物質厭氧消化 (Biogas Production from Concentrated Yeast Biomass)](https://zenodo.org/records/3461520) — 2018—2019年濃縮酵母生物質中溫、高溫消化實驗紀錄。 `實驗／中試` `公開資料入口` `XLSX`
- <a id="dataset-compost-manure"></a>[生物炭雞糞堆肥工藝資料 (Biochar-Poultry Manure Compost)](https://zenodo.org/records/4763775) — 雞糞與生物炭堆肥溫度，以及原料、混料和產品營養成分。 `實驗／中試` `公開資料入口` `CSV; XLSX`
- <a id="dataset-northsea-compost"></a>[北海地區119份堆肥性質 (North Sea Region Compost Dataset)](https://zenodo.org/records/17660929) — 119份堆肥的67種物理、化學及生物性質測定。 `實驗／中試` `公開資料入口` `tabular`
- <a id="dataset-bioplastic-compost"></a>[家庭堆肥生物塑膠觀察資料 (Bioplastic Compost Data)](https://zenodo.org/records/4058568) — 4臺家庭堆肥器的溫度、視覺及氣味觀察，公民科學資料。 `實驗／中試` `公開資料入口` `spreadsheet`
- <a id="dataset-ad-emission"></a>[厭氧消化廠甲烷排放資料 (Whole-Site Methane Emissions from Anaerobic Digestion Plants)](https://zenodo.org/records/14165793) — 按裝置配置研究廠區甲烷排放的原始及二手資料與排放係數。 `混合來源` `公開資料入口` `tabular`

<a id="landfill"></a>
## 掩埋、滲濾液與掩埋場資源化

- <a id="dataset-epa-lmop"></a>[美國掩埋場與掩埋氣計畫清冊 (EPA LMOP Landfill Technical Data)](https://www.epa.gov/lmop/landfill-technical-data) — 美國2600多座生活垃圾掩埋場狀態、容量、存量、氣體收集及能源計畫。 `監管／官方統計` `資料平臺` `XLSX`
- <a id="dataset-ohio-leachate"></a>[俄亥俄州掩埋場滲出水量及面積 (Ohio MSW Landfill Leachate Volumes and Surface Areas)](https://data.mendeley.com/datasets/rmn843c3bk/3) — 俄亥俄州掩埋場每月滲出水量、場地識別碼、面積及管理方式。 固定版本，其他版本見發佈平臺。 `監管／官方統計` `公開資料入口` `CSV` · [論文 / 相關來源](https://www.sciencedirect.com/science/article/pii/S2352340923000793)
- <a id="dataset-leachate-sbr"></a>[垃圾滲濾液中試SBR長期硝化資料 (Long-Term Pilot SBR Nitrification of Landfill Leachate (V2))](https://data.mendeley.com/datasets/269yr8p4ch/2) — 61週中試SBR運轉、滲濾液水質、氧化速率及微生物定序資料。 `實驗／中試` `公開資料入口` `XLSX` · [論文 / 相關來源](https://doi.org/10.1016/j.jwpe.2024.106895)
- <a id="dataset-leachate-ammonia"></a>[滲濾液兩級吹脫氨回收 (Integrated Two-Stage Stripping for Ammonia Recovery from Landfill Leachate)](https://data.mendeley.com/datasets/nr56kpzz4s/1) — 二氧化碳吹脫動力學、氨吹脫最佳化、GC-MS及運轉成本的實驗與模型圖表資料。 `混合來源` `公開資料入口` `XLSX`
- <a id="dataset-us-landfill-methane"></a>[美國掩埋場甲烷羽流與排放估計 (Quantifying Methane Emissions from United States Landfills)](https://zenodo.org/records/10642570) — 航空遙測甲烷羽流影像、遮罩及事件表；關聯EPA表含反演排放率及不確定性。 `推算／彙編` `公開資料入口` `GeoTIFF; CSV; XLSX` · [論文 / 相關來源](https://catalog.data.gov/dataset/dataset-for-science-2024-publication)
- <a id="dataset-global-hsi-methane"></a>[全球固廢甲烷超級排放源 (Global Identification of Solid Waste Methane Super Emitters)](https://zenodo.org/records/13643544) — 衛星高光譜反演、掩埋場排放時序及影像，排放率為反演估計。 `推算／彙編` `公開資料入口` `CSV; NetCDF; images` · [論文 / 相關來源](https://doi.org/10.1021/acs.est.4c14196)
- <a id="dataset-ghgsat-landfill"></a>[全球掩埋場GHGSat羽流觀測 (GHGSat Global Landfill Plume Dataset)](https://zenodo.org/records/16641834) — GHGSat衛星羽流偵測與未偵測紀錄，用於掩埋場排放不確定性研究。 `推算／彙編` `公開資料入口` `CSV` · [論文 / 相關來源](https://www.nature.com/articles/s41586-025-09683-8)
- <a id="dataset-china-landfill-mining"></a>[中國掩埋場開採資源化策略資料 (Strategic Landfill Mining in China – Research Data)](https://zenodo.org/records/17068980) — 中國掩埋場開採經濟環境權衡的圖表來源資料，非場地原始採樣；後續版本見原紀錄。 `推算／彙編` `公開資料入口` `data archive`
- <a id="dataset-leachate-isotopes"></a>[掩埋場滲濾液滲漏穩定同位素資料庫 (Stable Isotopes for Localizing Landfill Leachate Leaks)](https://data.mendeley.com/datasets/bmf3snst4p/1) — 12個已發表掩埋場案例彙編380筆穩定同位素、污染指標、水化學及採樣背景資料。 `推算／彙編` `公開資料入口` `XLSX`

<a id="recycling"></a>
## 資源回收與再生利用製程

- <a id="dataset-plastic-pyrolysis"></a>[混合廢塑膠催化熱解實驗 (Optimization of Pyrolysis Processes for Mixed Plastic Waste (V3))](https://data.mendeley.com/datasets/zjkmpf5hfz/3) — 利馬大學16次混合PET/HDPE催化熱解實驗及模擬最佳化資料。 `實驗／中試` `公開資料入口` `data archive`
- <a id="dataset-co-hydropyrolysis"></a>[木材與聚乙烯協同加氫熱解 (Chilean Oak and Polyethylene Co-Hydropyrolysis)](https://data.mendeley.com/datasets/6xb48vg9rb/1) — 木質生物質與LDPE/HDPE催化及非催化熱轉化實驗設計資料。 `實驗／中試` `公開資料入口` `tabular`
- <a id="dataset-battery-blackmass"></a>[廢鋰離子電池黑粉表徵 (NMC Black Mass Characterization)](https://zenodo.org/records/14918160) — 退役鋰離子電池NMC黑粉材料表徵、圖表及計算資料。 `實驗／中試` `公開資料入口` `data archive`
- <a id="dataset-recycled-cells"></a>[回收18650電池性能表徵 (CERBEA 18650 Recycled Cell Characterization)](https://zenodo.org/records/14878726) — 360顆回收18650鋰電池電性能及外觀紀錄。 `實驗／中試` `公開資料入口` `tabular; images`
- <a id="dataset-sludge-pyrolysis"></a>[污泥熱解動力學與燃料產物 (Sewage Sludge Pyrolysis Kinetics and Biofuel Data)](https://data.mendeley.com/datasets/r4tb4nbsbc/1) — 污泥熱解熱重資料、炭產物XRF及非冷凝氣體表徵。 `實驗／中試` `公開資料入口` `tabular`
- <a id="dataset-pet-mfa"></a>[美國PET回收物質流與分選核算 (US PET Recycling Material Flows and MRF Calculations)](https://catalog.data.gov/dataset/recycling-of-plastics-in-the-united-states-data-for-pet-flows-for-material-flow-analysis-a) — PET物質流、分選廠及再生廠計算的兩套表格，非原始運轉遙測。 `推算／彙編` `資料平臺` `XLSX`
- <a id="dataset-copyrolysis-condensation"></a>[生物質與塑膠共熱解產油資料 (Bio-Oil Yield from Biomass and Plastic Co-Pyrolysis (V2))](https://data.mendeley.com/datasets/46935ny6vz/2) — 原料組成、熱解工況與不同冷凝條件下生物油產率的建模資料。 `推算／彙編` `公開資料入口` `tabular`
- <a id="dataset-neodymium-flows"></a>[產品釹資源循環及物質流參數 (Neodymium Life Cycle and Material Flow Assumptions)](https://zenodo.org/records/8370118) — 歐洲釹物質流模型輸入，含產品壽命、釹含量、部件質量及報廢流向。 `模型／清冊` `公開資料入口` `ODS`

<a id="residue"></a>
## 灰渣、爐渣與工業固廢

- <a id="dataset-mswi-ash-epma"></a>[焚化底渣EPMA及XRD資料 (MSWI Bottom Ash EPMA and XRD Data)](https://data.mendeley.com/datasets/8prbtpdstm/1) — 焚化底渣電子探針微區分析、XRD及礦物/化學相組成。 `實驗／中試` `公開資料入口` `EPMA; XRD` · [論文 / 相關來源](https://doi.org/10.1016/j.hazadv.2026.101134)
- <a id="dataset-bottom-ash-soil"></a>[焚化底渣流態固化土力學實驗 (MSWI Bottom Ash Premixed Fluidized Solidified Soil)](https://data.mendeley.com/datasets/gkc753r7xm/1) — 複合焚化底渣預拌流態固化土力學性質測試。 `實驗／中試` `公開資料入口` `tabular`
- <a id="dataset-coal-biomass-ash"></a>[生物質與煤燃燒灰渣性質 (Fly and Bottom Ash from Biomass and Coal)](https://zenodo.org/records/20034038) — 爐排爐與流化床生物質、煤飛灰及底灰性質，用於建材利用評估。 `實驗／中試` `公開資料入口` `data archive`
- <a id="dataset-low-clinker-cement"></a>[粉煤灰及礦渣低熟料膠凝體系 (Low-Clinker Ternary Cementitious Systems with Fly Ash and Slag)](https://zenodo.org/records/18758773) — 粉煤灰、高爐礦渣低熟料膠凝體系性能及水化實驗資料。 `實驗／中試` `公開資料入口` `data archive`
- <a id="dataset-flyash-dioxin"></a>[飛灰低溫熱處理戴奧辛文獻資料 (Fly Ash Dioxin Thermal Treatment ML Dataset)](https://data.mendeley.com/datasets/btdthtxhp2/1) — 12篇文獻彙整102筆飛灰低溫熱處理樣本，含組成、工況及戴奧辛相關資料。 `推算／彙編` `公開資料入口` `tabular`

<a id="construction"></a>
## 營建與拆除廢棄物

- <a id="dataset-codd"></a>[營建拆除廢棄物視覺偵測 (Construction and Demolition Waste Object Detection Dataset (CODD V3))](https://data.mendeley.com/datasets/wds85kt64j/3) — 3129張RGB、16545個標註物件、10類營建廢棄物，適合偵測及分割；受控分選平臺。 `實驗／中試` `公開資料入口` `images; boxes; masks` · [論文 / 相關來源](https://doi.org/10.1016/j.wasman.2024.02.017)
- <a id="dataset-recycled-concrete"></a>[再生粒料混凝土抗壓實驗 (Experimental Recycled Aggregate Concrete Dataset (V2))](https://data.mendeley.com/datasets/5wkxzmzwnz/2) — 188種混凝土實驗配比，以再生粒料抗壓強度預測為目標。 `實驗／中試` `公開資料入口` `tabular`
- <a id="dataset-cdw-tracking"></a>[營建廢棄物移動輸送帶追蹤 (Construction and Demolition Waste Dynamic Tracking Dataset)](https://zenodo.org/records/17447590) — 受控實驗室移動輸送帶採集1630張高解析度營建廢棄物影像。 `實驗／中試` `公開資料入口` `images; models`
- <a id="dataset-cdw-stock-flow"></a>[營建廢棄物存量流量及資源回收模型 (FutuRaM Construction and Demolition Waste Stock and Flow)](https://zenodo.org/records/20592828) — 營建拆除廢棄物存量、流量及回收模型結果，關聯建築組成輸入。 `模型／清冊` `公開資料入口` `data archive` · [論文 / 相關來源](https://zenodo.org/records/20121343)
- <a id="dataset-mmcdwaste"></a>[混合營建廢棄物多標籤資料 (MM-CDWaste)](https://zenodo.org/records/17874659) — 4786張高解析度、9類混合營建廢棄物影像；Zenodo檔案受限。 `採集來源待確認` `須申請` `images`

<a id="hazard"></a>
## 有害廢棄物、醫療廢棄物與電子廢棄物

- <a id="dataset-epa-rcra"></a>[美國有害廢棄物雙年度監管資料 (EPA RCRA Hazardous Waste Biennial Report)](https://rcrapublic.epa.gov/rcra-hwip/data-access/filter-datasets/details/9) — 有害廢棄物產生、處理、轉移及接收監管申報，提供歷史報告資料表。 `監管／官方統計` `資料平臺` `ZIP; CSV` · [論文 / 相關來源](https://usepa.github.io/hwip/data/downloads-help/)
- <a id="dataset-medical-waste"></a>[醫療廢棄物RGB與立體影像 (Medical-Waste-4.0)](https://zenodo.org/records/7709001) — 醫療廢棄物初分的RGB及雙目影像，含手套、紗布、防護用品等。 `實驗／中試` `公開資料入口` `RGB; stereo images` · [論文 / 相關來源](https://github.com/cnr-isti-silab/Medical-Waste-4.0-Dataset)
- <a id="dataset-etid"></a>[電子廢棄物識別影像集 (E-Tadweer Image Dataset (ETID))](https://data.mendeley.com/datasets/bndsgcspbx/1) — 整合公開場景電子廢棄物影像及智慧回收終端採集影像，須注意與來源資料重疊。 `混合來源` `公開資料入口` `images`
- <a id="dataset-global-ewaste"></a>[全球電子廢棄物統計 (Global E-waste Statistics Partnership)](https://globalewaste.org/) — 各國家地區電子廢棄物產生、收集及回收指標，含統計與估算。 `混合來源` `資料平臺` `data portal`

<a id="environment"></a>
## 環境監測與垃圾堆置識別

- <a id="dataset-aerialwaste"></a>[非法垃圾堆置遙測影像 (AerialWaste (V3))](https://zenodo.org/records/12607190) — 11700餘張航拍遙測影像，含垃圾堆置判斷、多標籤及部分定位遮罩。 `現場實測` `公開資料入口` `images; JSON; masks` · [論文 / 相關來源](https://github.com/rnt-pmi/AerialWaste)
- <a id="dataset-taco"></a>[自然場景垃圾偵測與分割 (TACO: Trash Annotations in Context)](https://github.com/pedropro/TACO) — 道路、海灘、林地等自然場景廢棄物人工標註影像及層級分類。 `現場實測` `公開資料入口` `images; annotations` · [論文 / 相關來源](https://zenodo.org/records/3587843)
- <a id="dataset-uavvaste"></a>[無人機低空垃圾識別 (UAVVaste)](https://github.com/PUTvision/UAVVaste) — 低空無人機散落垃圾影像，含偵測及分割標註。 `現場實測` `公開資料入口` `images; COCO` · [論文 / 相關來源](https://www.mdpi.com/2072-4292/13/5/965)
- <a id="dataset-macroplastics"></a>[全球大型塑膠污染排放清冊 (Local-to-Global Macroplastic Pollution Inventory)](https://doi.org/10.5061/dryad.8cz8w9gxb) — 基於模型的空間化塑膠垃圾產生、清運、散落及露天燃燒排放清冊。 `推算／彙編` `公開資料入口` `data archive` · [論文 / 相關來源](https://www.nature.com/articles/s41586-024-07758-6)

<a id="lca"></a>
## 生命週期評估、物質流與碳排放

- <a id="dataset-kiln-coprocess-lca"></a>[工業窯爐協同處置都市固廢LCA (Chinese Industrial Kiln Co-Processing MSW LCA)](https://nbsdc.cn/general/dataDetail?id=67424119195d262b8b446a81&type=1) — 示範工程生產資料與文獻建構的本土化工業窯爐協同處置生命週期清冊。 `混合來源` `資料平臺` `data archive`
- <a id="dataset-oecd-plastic-flows"></a>[OECD 塑膠廢棄物流估算 (OECD Plastic Waste Estimates)](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ENV.EEI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_PW%40DF_PW&df%5Bvs%5D=1.0&lc=en) — 1990—2019年15個全球區域塑膠廢棄物及末端處置流向模型估算。 `推算／彙編` `資料平臺` `SDMX; CSV`
- <a id="dataset-china-city-decarbon"></a>[中國277城市固廢碳排放與轉型 (City-Specific MSW Decarbonization Pathways in China)](https://zenodo.org/records/22045578) — 2023年中國277城市分處理路徑溫室氣體排放估算與設施轉型研究。 Zenodo檔案受限。 `推算／彙編` `須申請` `data archive`
- <a id="dataset-food-waste-lci"></a>[美國廚餘處理生命週期清冊工具 (EPA Food Waste Management LCI Tool)](https://catalog.data.gov/dataset/food-waste-management-life-cycle-inventory-tool-v1-0-0) — 參數化Excel清冊涵蓋廚餘厭氧消化、堆肥、焚化及掩埋，非運轉時序。 `模型／清冊` `資料平臺` `XLSX; ZIP` · [論文 / 相關來源](https://doi.org/10.1016/j.dib.2024.111174)
- <a id="dataset-msw-lci"></a>[固廢管理製程生命週期清冊 (Life Cycle Inventories of Waste Management Processes)](https://doi.org/10.1016/j.dib.2018.05.067) — 論文附件Excel含清運、分選、回收、熱處理及回收物料清冊與假設。 `模型／清冊` `公開資料入口` `XLSX supplement` · [論文 / 相關來源](https://www.research-collection.ethz.ch/entities/publication/60128b57-547b-4e1b-b705-898aa3ac8bc9)
- <a id="dataset-plastic-lci"></a>[塑膠廢棄物處理生命週期清冊 (Life-Cycle Inventory for Plastic Waste Treatment)](https://doi.org/10.5281/zenodo.16728644) — 塑膠回收、焚化、掩埋、露天處置及跨境運輸的統一生命週期清冊。 `模型／清冊` `公開資料入口` `data archive`
- <a id="dataset-japan-wte-carbon"></a>[日本垃圾焚化碳捕捉利用路徑 (Japan MSWI Carbon Management Pathways)](https://zenodo.org/records/21830688) — 日本焚化設施13種CO2管理路徑及不同供電區域的模型資料及程式碼。 `模型／清冊` `公開資料入口` `data; code`

<a id="related"></a>
## 相關資源

關聯專案：[smart-water-datasets](https://github.com/ZhengyuWang42/smart-water-datasets)。
- [來源查核](docs/source-review.md)
- [機器可讀目錄 / data dictionary](docs/data-dictionary.md)

<a id="contribute"></a>
## 使用與貢獻

請透過原始來源取得資料並引用。歡迎補充有明確出處的資料集，尤其是真實工程運轉資料。詳見 [貢獻指南](CONTRIBUTING.md) 與 [更新日誌](CHANGELOG.md)。
