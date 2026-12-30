# Solid Waste Datasets · 固體廢棄物資料集

![Catalog](https://img.shields.io/badge/catalog-138%20entries-blue)

**Language**: [English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md)

[CSV](data/datasets.csv) | [JSON](data/datasets.json) | [高品質資料集建設路徑](docs/dataset-roadmap.md) | [關聯資源與檔案級去重查核](docs/deduplication-v0.4.0.md) | [貢獻指南](CONTRIBUTING.md) | [來源查核](docs/source-review.md)

面向固體廢棄物科研、工程應用與人工智慧的公開資料資源索引，涵蓋環衛清運、智慧分選、處理處置、資源化利用及環境評估全流程。

**v0.4.0 · 更新日期: 2026-12-30 · 138 項資料資源 · 12 個技術類別 · 40 個業務情境.**

## 分類目錄

- [依任務快速選資料](#quick-start)
- [固廢產生量、組成與清冊](#stats) (11)
- [環衛清運、運輸與調度](#collection) (10)
- [固廢識別與智慧分選](#sorting) (14)
- [垃圾焚化與能源化](#wte) (27)
- [有機固廢、厭氧消化與堆肥](#organic) (11)
- [掩埋、滲濾液與掩埋場資源化](#landfill) (16)
- [資源回收與再生利用製程](#recycling) (8)
- [灰渣、爐渣與工業固廢](#residue) (13)
- [營建與拆除廢棄物](#construction) (8)
- [有害廢棄物、醫療廢棄物與電子廢棄物](#hazard) (7)
- [環境監測與垃圾堆置識別](#environment) (6)
- [生命週期評估、物質流與碳排放](#lca) (7)
- [相關資源](#related)
- [使用與貢獻](#contribute)

<a id="data-types"></a>
## 資料類型與存取方式

- **資料類型**: 真實工程運轉時序／感測紀錄 / 工程運轉報表／臺帳 / 現場採樣／實測 / 監管業務／行政紀錄 / 實驗室實驗 / 工程／中試試驗 / 模型／模擬／推算清冊 / 整理彙編／衍生資料 / 混合資料 / 類型待查核.
- **資料來源**: 現場實測 / 監管／官方統計 / 實驗／工程試驗 / 混合來源 / 推算／彙編 / 模型／清冊 / 採集來源待確認.
- **存取方式**: 公開資料入口 / 資料平臺 / 須申請.
- **授權 / 格式**: [CSV](data/datasets.csv) / [JSON](data/datasets.json). 受限檔案須向資料提供者申請。
- **[採樣與工程中繼資料](docs/data-dictionary.md)**: JSON/CSV 區分原始採集、發布資料間隔及報告週期，提供採樣時間跨度、工程規模、變數／紀錄數量、資料集及論文 DOI、關聯發布系列等欄位；未知值留空。報表頻率不是感測器採樣頻率。

<a id="quick-start"></a>
## 依任務快速選資料

涵蓋源頭與清運、處理處置、資源化利用、環境監測與監管、系統評估與低碳轉型五個板塊。每項資源在技術分類中僅收錄一次，跨情境推薦不重複計數。
[依任務快速選資料 (JSON)](data/business_scenarios.json)

### 源頭與清運

| 業務情境 | 推薦資料集 |
| --- | --- |
| 垃圾產生量預測與規劃 | [紐約環衛每月清運量](https://data.cityofnewyork.us/d/ebb7-mvp5) · [OECD 都市垃圾產生及處理](https://www.oecd.org/en/data/indicators/municipal-waste.html) · [英格蘭廢棄物設施年度申報資料](https://www.gov.uk/guidance/how-to-access-waste-management-data-for-england) · [全球固體廢棄物資料庫](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) · [中國337城市工業固廢清冊](https://doi.org/10.6084/m9.figshare.28504682) · [中國城市COVID-19醫療廢棄物資料](https://github.com/logiczhl/COVID-19-Medical-Waste-Dataset) · [社區生活垃圾產量、組成、投放行為與物質流調查系列](https://www.nbsdc.cn/general/dataDetail?id=675f82ac195d2602b17dabb7&type=1) (須申請) · [拉薩市城市垃圾理化特性分析](https://www.nbsdc.cn/general/dataDetail?id=64edc5ccbb16e07753c33e5c&type=1) (須申請) · [韓國RFID廚餘垃圾日級秤重](https://www.data.go.kr/data/15127528/fileData.do) |
| 垃圾組成與熱物性分析 | [美國掩埋廢棄物組成資料（v1）](https://catalog.data.gov/dataset/landfilled-waste-composition-dataset-version-1) · [紐約2023垃圾組成調查](https://data.cityofnewyork.us/dataset/DSNY-Waste-Characterization-2023-Main-Sort-Results/bpea-2i5q) · [垃圾熱物性及組成文獻資料庫](https://zenodo.org/records/18928774) · [全球固體廢棄物資料庫](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) · [社區生活垃圾產量、組成、投放行為與物質流調查系列](https://www.nbsdc.cn/general/dataDetail?id=675f82ac195d2602b17dabb7&type=1) (須申請) · [拉薩市城市垃圾理化特性分析](https://www.nbsdc.cn/general/dataDetail?id=64edc5ccbb16e07753c33e5c&type=1) (須申請) · [嘉興垃圾理化與焚化重金屬實測系列](https://www.nbsdc.cn/general/dataDetail?id=66606fc9195d266d328f4376&type=1) (須申請) |
| 垃圾桶滿溢預測與清運需求 | [葡萄牙垃圾桶滿溢感測資料](https://zenodo.org/records/14988663) · [街景垃圾容器巡檢資料](https://streetview-waste.di.ubi.pt/) (須申請) · [蒙特維多清運路線基準](https://data.mendeley.com/datasets/d2pw5j592y/1) · [澳洲Eurobodalla智慧垃圾桶歷史感測器資料](https://eurobodalla.opendatasoft.com/explore/assets/bin-sensors-ubidots-historical/) · [生活垃圾分類數位監管平臺資料](https://www.nbsdc.cn/general/dataDetail?id=66bca1e5195d262dd2a08c16&type=1) (須申請) |
| 環衛車輛調度與清運事件識別 | [環衛車輛多感測器清運事件](https://github.com/AI4WASTE/Dataset) · [街景垃圾容器巡檢資料](https://streetview-waste.di.ubi.pt/) (須申請) · [蒙特維多清運路線基準](https://data.mendeley.com/datasets/d2pw5j592y/1) · [紐約DSNY道路清掃作業](https://data.cityofnewyork.us/d/c23c-uwsm) |
| 工業輸送帶目標偵測與分割 | [工業垃圾分選視覺基準](https://zenodo.org/records/6412647) · [工業回收分選廠影像資料](https://github.com/AIRI-Institute/WaRP) · [密集工業分選偵測資料](https://github.com/sarainacio/SortWaste) · [真實分選廠RGB與高光譜資料](https://zenodo.org/records/10880544) · [WS2工業垃圾分選分割](https://zenodo.org/records/14793518) · [廢電器電子設備RGB影像與粒子質量](https://doi.org/10.48328/tudatalib-1743) · [ThermalRGBTrash熱紅外與RGB垃圾影像](https://doi.org/10.5281/zenodo.20256622) · [混合可回收物輸送帶影像](https://zenodo.org/records/10972941) |
| 垃圾分類與光譜材質識別 | [真實分選廠RGB與高光譜資料](https://zenodo.org/records/10880544) · [真實掩埋場垃圾影像分類](https://doi.org/10.24432/C5SS4G) · [WS2工業垃圾分選分割](https://zenodo.org/records/14793518) · [經典六類垃圾影像分類](https://github.com/garythung/trashnet) · [大型垃圾多光譜分類](https://zenodo.org/records/14616139) · [塑膠與基底混合光譜庫](https://zenodo.org/records/14419753) · [原生聚合物板材高光譜](https://zenodo.org/records/18641968) · [ThermalRGBTrash熱紅外與RGB垃圾影像](https://doi.org/10.5281/zenodo.20256622) · [社區生活垃圾分類影像資料集](https://www.nbsdc.cn/general/dataDetail?id=66bca1e3195d262dd2a08c10&type=1) (須申請) |
| 設施物料流及處理能力規劃 | [美國掩埋場與掩埋氣計畫清冊](https://www.epa.gov/lmop/landfill-technical-data) · [美國掩埋廢棄物組成資料（v1）](https://catalog.data.gov/dataset/landfilled-waste-composition-dataset-version-1) · [臺灣焚化廠營運月報](https://data.gov.tw/dataset/6366) · [英格蘭廢棄物設施年度申報資料](https://www.gov.uk/guidance/how-to-access-waste-management-data-for-england) · [全球尾礦庫資訊平臺](https://tailing.grida.no/) · [全球固體廢棄物資料庫](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) · [紐約垃圾處置設施物質流與費用系列](https://data.cityofnewyork.us/City-Government/DSNY-Disposal-Facilities-Used-by-Year/6r9j-qrwz/about_data) · [日本一般廢棄物處理設施年度調查](https://www.e-stat.go.jp/stat-search/files?cycle=7&layout=datalist&tclass1=000001245404&tclass2=000001245405&toukei=00650101&tstat=000001245431) · [中國200座生活垃圾焚化廠基礎資訊及運轉資料](https://www.nbsdc.cn/general/dataDetail?id=64edc8fcbb16e07753c357b0&type=1) (須申請) |
| 源頭分類、智慧秤重與投放溯源 | [生活垃圾分類數位監管平臺資料](https://www.nbsdc.cn/general/dataDetail?id=66bca1e5195d262dd2a08c16&type=1) (須申請) · [社區生活垃圾產量、組成、投放行為與物質流調查系列](https://www.nbsdc.cn/general/dataDetail?id=675f82ac195d2602b17dabb7&type=1) (須申請) · [韓國RFID廚餘垃圾日級秤重](https://www.data.go.kr/data/15127528/fileData.do) · [紐約環衛每月清運量](https://data.cityofnewyork.us/d/ebb7-mvp5) |
| 道路保潔與環衛作業覆蓋 | [紐約DSNY道路清掃作業](https://data.cityofnewyork.us/d/c23c-uwsm) · [洛杉磯非法傾倒及廢棄物清理工單](https://catalog.data.gov/dataset/lasan-solid-resources-abandoned-waste-collection-activity) · [環衛車輛多感測器清運事件](https://github.com/AI4WASTE/Dataset) |
| 轉運站物質流與下游處置物流 | [紐約垃圾處置設施物質流與費用系列](https://data.cityofnewyork.us/City-Government/DSNY-Disposal-Facilities-Used-by-Year/6r9j-qrwz/about_data) · [英格蘭廢棄物設施年度申報資料](https://www.gov.uk/guidance/how-to-access-waste-management-data-for-england) · [日本一般廢棄物處理設施年度調查](https://www.e-stat.go.jp/stat-search/files?cycle=7&layout=datalist&tclass1=000001245404&tclass2=000001245405&toukei=00650101&tstat=000001245431) · [社區生活垃圾產量、組成、投放行為與物質流調查系列](https://www.nbsdc.cn/general/dataDetail?id=675f82ac195d2602b17dabb7&type=1) (須申請) |

### 處理處置

| 業務情境 | 推薦資料集 |
| --- | --- |
| 焚化爐製程建模與運轉最佳化 | [浙江大學爐排爐與循環流化床焚化DCS](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) · [北京魯家山垃圾焚化運轉資料](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) · [北京魯家山數位孿生系統資料](https://www.nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799cb&type=1) · [北京高安屯CO排放建模資料](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) · [北京高安屯煙氣含氧量資料](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) · [北京高安屯爐膛溫度建模資料](https://www.nbsdc.cn/general/dataDetail?id=69a705ad195d2650b5d799c3&type=1) · [北京高安屯二氧化碳排放濃度資料](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) · [火力發電與生活垃圾焚化煙氣線上監測資料](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) · [1000 t/d有機固廢流化床示範試運轉資料](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) · [廢碳粉與污泥流化床煙氣資料](https://zenodo.org/records/19817367) |
| 煙氣污染物與戴奧辛分析 | [北京魯家山煙氣污染物檢測資料](https://www.nbsdc.cn/general/dataDetail?id=69a705b2195d2650b5d799cf&type=1) · [北京高安屯CO排放建模資料](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) · [北京高安屯煙氣含氧量資料](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) · [北京高安屯二氧化碳排放濃度資料](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) · [贛州中國恩菲3號爐煙氣排放資料庫](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd0bb16e07b0603a824&type=1) · [火力發電與生活垃圾焚化煙氣線上監測資料](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) · [全中國生活垃圾焚化自動監測公開平臺](https://xxgk.envsc.cn/) · [臺灣焚化廠空污監測資料](https://data.gov.tw/dataset/6368) · [加拿大大溫哥華垃圾焚化廠CEMS排放](https://metrovancouver.org/services/solid-waste/reports-and-operational-certificate) · [英國Beddington焚化廠排放監測報告](https://www.beddingtonerf.info/emissions-archive.html) · [愛爾蘭都柏林焚化廠DCS/CEMS暫時公開資料](https://dublinwastetoenergy.ie/emissions-data/) · [嘉興嘉源康恒爐排爐HCl/HF實測](https://www.nbsdc.cn/general/dataDetail?id=66606fca195d266d328f437e&type=1) · [有害廢棄物迴轉窯中試戴奧辛實驗](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) · [廢碳粉與污泥流化床煙氣資料](https://zenodo.org/records/19817367) |
| 焚化發電效率與設施對標 | [浙江大學爐排爐與循環流化床焚化DCS](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) · [北京魯家山垃圾焚化運轉資料](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) · [三河與嘉興焚化示範工程穩定運轉報表](https://www.nbsdc.cn/general/dataDetail?id=66606fd0195d266d328f4395&type=1) · [1000 t/d有機固廢流化床示範試運轉資料](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) · [吳江垃圾焚化發電擴建工程鍋爐汽機性能試驗](https://www.nbsdc.cn/general/dataDetail?id=64edc8e1bb16e07753c356e4&type=1) · [臺灣焚化廠營運月報](https://data.gov.tw/dataset/6366) · [中國876座焚化廠資源與污染清冊](https://doi.org/10.6084/m9.figshare.30119083) · [中國焚化效率與能源最佳化研究資料](https://doi.org/10.6084/m9.figshare.30801542) · [中國200座生活垃圾焚化廠基礎資訊及運轉資料](https://www.nbsdc.cn/general/dataDetail?id=64edc8fcbb16e07753c357b0&type=1) (須申請) · [日本一般廢棄物處理設施年度調查](https://www.e-stat.go.jp/stat-search/files?cycle=7&layout=datalist&tclass1=000001245404&tclass2=000001245405&toukei=00650101&tstat=000001245431) · [嘉興垃圾理化與焚化重金屬實測系列](https://www.nbsdc.cn/general/dataDetail?id=66606fc9195d266d328f4376&type=1) (須申請) |
| DCS/CEMS關聯建模與軟量測 | [浙江大學爐排爐與循環流化床焚化DCS](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) · [北京魯家山垃圾焚化運轉資料](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) · [北京魯家山煙氣污染物檢測資料](https://www.nbsdc.cn/general/dataDetail?id=69a705b2195d2650b5d799cf&type=1) · [北京魯家山數位孿生系統資料](https://www.nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799cb&type=1) · [北京高安屯CO排放建模資料](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) · [北京高安屯煙氣含氧量資料](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) · [北京高安屯爐膛溫度建模資料](https://www.nbsdc.cn/general/dataDetail?id=69a705ad195d2650b5d799c3&type=1) · [北京高安屯二氧化碳排放濃度資料](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) · [火力發電與生活垃圾焚化煙氣線上監測資料](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) |
| 協同焚化與示範工程運轉試驗 | [600 t/d爐排爐有機固廢協同焚化試驗](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd2bb16e07b0603a834&type=1) · [源頭分類工業有機固廢協同焚化實測](https://www.nbsdc.cn/general/dataDetail?id=66606fd7195d266d328f43b5&type=1) · [1000 t/d有機固廢流化床示範試運轉資料](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) · [三河與嘉興焚化示範工程穩定運轉報表](https://www.nbsdc.cn/general/dataDetail?id=66606fd0195d266d328f4395&type=1) · [吳江垃圾焚化發電擴建工程鍋爐汽機性能試驗](https://www.nbsdc.cn/general/dataDetail?id=64edc8e1bb16e07753c356e4&type=1) · [嘉興嘉源康恒爐排爐HCl/HF實測](https://www.nbsdc.cn/general/dataDetail?id=66606fca195d266d328f437e&type=1) |
| 厭氧消化與產氣預測 | [農場沼氣裝置製程及氣象監測](https://data.mendeley.com/datasets/gk3f363sfg/1) · [美國Muscatine全規模共消化](https://doi.org/10.25820/data.006715) · [廚餘與污泥協同消化實驗資料](https://zenodo.org/records/21079219) · [農業廢棄物中試厭氧消化](https://zenodo.org/records/15691684) · [廢酵母生物質厭氧消化](https://zenodo.org/records/3461520) · [廚餘垃圾有機固渣高效乾式厭氧發酵技術研發](https://www.nbsdc.cn/general/dataDetail?id=67fb650f195d265448044b96&type=1) (須申請) |
| 堆肥製程及產品品質 | [生物炭雞糞堆肥工藝資料](https://zenodo.org/records/4763775) · [北海地區119份堆肥性質](https://zenodo.org/records/17660929) · [家庭堆肥生物塑膠觀察資料](https://zenodo.org/records/4058568) · [法國工業規模堆肥監測試驗](https://entrepot.recherche.data.gouv.fr/dataverse/full_scale_composting) |
| 滲濾液產量、處理與滲漏 | [異常升溫掩埋場滲出水](https://catalog.data.gov/dataset/dataset-of-leachate-parameters-from-an-elevated-temperature-landfill) · [掩埋場一級與二級滲出水PFAS](https://catalog.data.gov/dataset/pfas-in-primary-and-secondary-leachate) · [掩埋氣冷凝液及其他水相PFAS](https://catalog.data.gov/dataset/gas-condensate-and-aqueous-liquids-data) · [俄亥俄州掩埋場滲出水量及面積](https://data.mendeley.com/datasets/rmn843c3bk/4) · [垃圾滲濾液中試SBR長期硝化資料](https://data.mendeley.com/datasets/269yr8p4ch/2) · [滲濾液兩級吹脫氨回收](https://data.mendeley.com/datasets/nr56kpzz4s/1) · [掩埋場滲濾液滲漏穩定同位素資料庫](https://data.mendeley.com/datasets/bmf3snst4p/1) · [中國生活垃圾滲濾液新污染物與溫室氣體研究系列](https://www.nbsdc.cn/general/dataDetail?id=69dbc189f175606608ebb481&type=1) (須申請) · [蘭州黃土地區生活垃圾掩埋場衍生污染物場內控制](https://www.nbsdc.cn/general/dataDetail?id=64edc5bbbb16e07753c33dc9&type=1) (須申請) |
| 掩埋氣與甲烷監測 | [美國掩埋場與掩埋氣計畫清冊](https://www.epa.gov/lmop/landfill-technical-data) · [異常升溫掩埋場掩埋氣特徵](https://catalog.data.gov/dataset/elevated-temperature-landfill-gas-characteristics) · [美國掩埋場甲烷羽流與排放估計](https://zenodo.org/records/10642570) · [全球固廢甲烷超級排放源](https://zenodo.org/records/13643544) · [全球掩埋場GHGSat羽流觀測](https://zenodo.org/records/16641834) · [蘭州黃土地區生活垃圾掩埋場衍生污染物場內控制](https://www.nbsdc.cn/general/dataDetail?id=64edc5bbbb16e07753c33dc9&type=1) (須申請) · [中國生活垃圾滲濾液新污染物與溫室氣體研究系列](https://www.nbsdc.cn/general/dataDetail?id=69dbc189f175606608ebb481&type=1) (須申請) |
| 掩埋場開採與區域資源化評估 | [美國掩埋場與掩埋氣計畫清冊](https://www.epa.gov/lmop/landfill-technical-data) · [中國掩埋場開採資源化策略資料](https://zenodo.org/records/17068980) |
| 掩埋場異常升溫診斷 | [異常升溫掩埋場滲出水](https://catalog.data.gov/dataset/dataset-of-leachate-parameters-from-an-elevated-temperature-landfill) · [異常升溫掩埋場掩埋氣特徵](https://catalog.data.gov/dataset/elevated-temperature-landfill-gas-characteristics) |
| 設施設備性能、運轉維護與故障指標 | [社區垃圾分類與清潔收集設備試驗](https://www.nbsdc.cn/general/dataDetail?id=675f82bb195d2602b17dabdf&type=1) (須申請) · [吳江垃圾焚化發電擴建工程鍋爐汽機性能試驗](https://www.nbsdc.cn/general/dataDetail?id=64edc8e1bb16e07753c356e4&type=1) · [臺灣焚化廠營運月報](https://data.gov.tw/dataset/6366) · [抗生素菌渣無害化處理與資源化利用示範工程](https://www.nbsdc.cn/general/dataDetail?id=66607259195d266d328f4e81&type=1) (須申請) |
| 掩埋場岩土安全、滲透與覆蓋層監測 | [南京固化飛灰掩埋場岩土與化學特性](https://data.mendeley.com/datasets/w9bytmcp6v/2) · [巴西建築拆除垃圾掩埋場岩土工程資料](https://data.mendeley.com/datasets/j2pprx5w8d/1) · [蘭州黃土地區生活垃圾掩埋場衍生污染物場內控制](https://www.nbsdc.cn/general/dataDetail?id=64edc5bbbb16e07753c33dc9&type=1) (須申請) · [全球尾礦庫資訊平臺](https://tailing.grida.no/) · [異常升溫掩埋場滲出水](https://catalog.data.gov/dataset/dataset-of-leachate-parameters-from-an-elevated-temperature-landfill) |
| 焚化進料品質與協同處置特性 | [嘉興垃圾理化與焚化重金屬實測系列](https://www.nbsdc.cn/general/dataDetail?id=66606fc9195d266d328f4376&type=1) (須申請) · [源頭分類工業有機固廢協同焚化實測](https://www.nbsdc.cn/general/dataDetail?id=66606fd7195d266d328f43b5&type=1) · [600 t/d爐排爐有機固廢協同焚化試驗](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd2bb16e07b0603a834&type=1) · [垃圾熱物性及組成文獻資料庫](https://zenodo.org/records/18928774) |

### 資源化利用

| 業務情境 | 推薦資料集 |
| --- | --- |
| 廢塑膠回收與流向分析 | [美國PET回收物質流與分選核算](https://catalog.data.gov/dataset/recycling-of-plastics-in-the-united-states-data-for-pet-flows-for-material-flow-analysis-a) · [OECD 塑膠廢棄物流估算](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ENV.EEI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_PW%40DF_PW&df%5Bvs%5D=1.0&lc=en) · [塑膠廢棄物處理生命週期清冊](https://doi.org/10.5281/zenodo.16728644) |
| 熱解產率、動力學與製程最佳化 | [混合廢塑膠催化熱解實驗](https://data.mendeley.com/datasets/zjkmpf5hfz/3) · [木材與聚乙烯協同加氫熱解](https://data.mendeley.com/datasets/6xb48vg9rb/1) · [污泥熱解動力學與燃料產物](https://data.mendeley.com/datasets/r4tb4nbsbc/1) · [生物質與塑膠共熱解產油資料](https://data.mendeley.com/datasets/46935ny6vz/2) |
| 廢電池與關鍵資源回收 | [瑞士生活垃圾焚化底渣長期監測](https://doi.org/10.1016/j.dib.2020.106261) · [波蘭南部垃圾焚化飛灰關鍵元素](https://github.com/MonikaChu/CriticalElementsFlyAshMSWI_SouthernPoland) · [廢鋰離子電池黑粉表徵](https://zenodo.org/records/14918160) · [回收18650電池性能表徵](https://zenodo.org/records/14878726) · [FUTURAM灰渣及污泥組成](https://doi.org/10.5281/zenodo.20340605) · [產品釹資源循環及物質流參數](https://zenodo.org/records/8370118) |
| 焚化灰渣表徵與污染控制 | [瑞士生活垃圾焚化底渣長期監測](https://doi.org/10.1016/j.dib.2020.106261) · [波蘭南部垃圾焚化飛灰關鍵元素](https://github.com/MonikaChu/CriticalElementsFlyAshMSWI_SouthernPoland) · [臺灣焚化廠底渣原始檢測](https://data.moenv.gov.tw/en/dataset/detail/FAC_S_07) · [臺灣焚化廠飛灰穩定化檢測](https://data.gov.tw/dataset/88283) · [焚化底渣EPMA及XRD資料](https://data.mendeley.com/datasets/8prbtpdstm/1) · [生物質與煤燃燒灰渣性質](https://zenodo.org/records/20034038) · [中國垃圾焚化底渣檢測與CTGAN擴增](https://github.com/JiayueZZZ1016/BA-CTGAN-ML) · [飛灰低溫熱處理戴奧辛文獻資料](https://data.mendeley.com/datasets/btdthtxhp2/1) · [FUTURAM灰渣及污泥組成](https://doi.org/10.5281/zenodo.20340605) |
| 再生建材配比與性能預測 | [焚化底渣流態固化土力學實驗](https://data.mendeley.com/datasets/gkc753r7xm/1) · [粉煤灰及礦渣低熟料膠凝體系](https://zenodo.org/records/18758773) · [再生粒料混凝土抗壓實驗](https://data.mendeley.com/datasets/5wkxzmzwnz/2) · [生物質與煤燃燒灰渣性質](https://zenodo.org/records/20034038) · [拆除垃圾現場模組化處置與高品質再生產品開發及應用](https://www.nbsdc.cn/general/dataDetail?id=6a96f68cf17560735848d365&type=1) (須申請) |
| 營建廢棄物分選與資源回收 | [北京營建廢棄物堆填場遙測影像](https://zenodo.org/records/10686118) · [營建拆除廢棄物視覺偵測](https://data.mendeley.com/datasets/wds85kt64j/3) · [營建廢棄物移動輸送帶追蹤](https://zenodo.org/records/17447590) · [營建廢棄物存量流量及資源回收模型](https://zenodo.org/records/20592828) · [混合營建廢棄物多標籤資料](https://zenodo.org/records/17874659) (須申請) · [拆除垃圾現場模組化處置與高品質再生產品開發及應用](https://www.nbsdc.cn/general/dataDetail?id=6a96f68cf17560735848d365&type=1) (須申請) · [巴西建築拆除垃圾掩埋場岩土工程資料](https://data.mendeley.com/datasets/j2pprx5w8d/1) |
| 灰渣品質、溶出與穩定化合規 | [瑞士生活垃圾焚化底渣長期監測](https://doi.org/10.1016/j.dib.2020.106261) · [波蘭南部垃圾焚化飛灰關鍵元素](https://github.com/MonikaChu/CriticalElementsFlyAshMSWI_SouthernPoland) · [臺灣焚化廠底渣原始檢測](https://data.moenv.gov.tw/en/dataset/detail/FAC_S_07) · [臺灣焚化廠飛灰穩定化檢測](https://data.gov.tw/dataset/88283) · [焚化底渣EPMA及XRD資料](https://data.mendeley.com/datasets/8prbtpdstm/1) · [中國垃圾焚化底渣檢測與CTGAN擴增](https://github.com/JiayueZZZ1016/BA-CTGAN-ML) · [飛灰低溫熱處理戴奧辛文獻資料](https://data.mendeley.com/datasets/btdthtxhp2/1) · [FUTURAM灰渣及污泥組成](https://doi.org/10.5281/zenodo.20340605) · [嘉興垃圾理化與焚化重金屬實測系列](https://www.nbsdc.cn/general/dataDetail?id=66606fc9195d266d328f4376&type=1) (須申請) · [南京固化飛灰掩埋場岩土與化學特性](https://data.mendeley.com/datasets/w9bytmcp6v/2) |

### 環境監測與監管

| 業務情境 | 推薦資料集 |
| --- | --- |
| 有害廢棄物申報監管與流向追蹤 | [美國有害廢棄物雙年度監管資料](https://rcrapublic.epa.gov/rcra-hwip/data-access/filter-datasets/details/9) · [臺灣焚化廠飛灰穩定化檢測](https://data.gov.tw/dataset/88283) · [全球尾礦庫資訊平臺](https://tailing.grida.no/) · [有害廢棄物迴轉窯中試戴奧辛實驗](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) · [中國城市COVID-19醫療廢棄物資料](https://github.com/logiczhl/COVID-19-Medical-Waste-Dataset) · [美國EPA危險廢棄物電子聯單](https://rcrapublic.epa.gov/rcra-public-export/?outputType=CSV) · [抗生素菌渣無害化處理與資源化利用示範工程](https://www.nbsdc.cn/general/dataDetail?id=66607259195d266d328f4e81&type=1) (須申請) |
| 醫療廢棄物與電子廢棄物識別 | [醫療廢棄物RGB與立體影像](https://zenodo.org/records/7709001) · [廢電器電子設備RGB影像與粒子質量](https://doi.org/10.48328/tudatalib-1743) · [電子廢棄物識別影像集](https://data.mendeley.com/datasets/bndsgcspbx/1) · [全球電子廢棄物統計](https://globalewaste.org/) |
| 違規堆置與散落垃圾識別 | [非法垃圾堆置遙測影像](https://zenodo.org/records/12607190) · [自然場景垃圾偵測與分割](https://github.com/pedropro/TACO) · [無人機低空垃圾識別](https://github.com/PUTvision/UAVVaste) · [北京營建廢棄物堆填場遙測影像](https://zenodo.org/records/10686118) · [全球大型塑膠污染排放清冊](https://doi.org/10.5061/dryad.8cz8w9gxb) · [台州固廢遙測與現場查核點位](https://data.mendeley.com/datasets/353mxrnnjz/1) · [洛杉磯非法傾倒及廢棄物清理工單](https://catalog.data.gov/dataset/lasan-solid-resources-abandoned-waste-collection-activity) |
| PFAS與跨介質污染監測 | [掩埋場一級與二級滲出水PFAS](https://catalog.data.gov/dataset/pfas-in-primary-and-secondary-leachate) · [掩埋氣冷凝液及其他水相PFAS](https://catalog.data.gov/dataset/gas-condensate-and-aqueous-liquids-data) · [中國生活垃圾滲濾液新污染物與溫室氣體研究系列](https://www.nbsdc.cn/general/dataDetail?id=69dbc189f175606608ebb481&type=1) (須申請) |
| 危險廢棄物電子聯單與轉移追溯 | [美國EPA危險廢棄物電子聯單](https://rcrapublic.epa.gov/rcra-public-export/?outputType=CSV) · [美國有害廢棄物雙年度監管資料](https://rcrapublic.epa.gov/rcra-hwip/data-access/filter-datasets/details/9) · [抗生素菌渣無害化處理與資源化利用示範工程](https://www.nbsdc.cn/general/dataDetail?id=66607259195d266d328f4e81&type=1) (須申請) |
| 非法傾倒現場查核與清運工單 | [台州固廢遙測與現場查核點位](https://data.mendeley.com/datasets/353mxrnnjz/1) · [洛杉磯非法傾倒及廢棄物清理工單](https://catalog.data.gov/dataset/lasan-solid-resources-abandoned-waste-collection-activity) · [非法垃圾堆置遙測影像](https://zenodo.org/records/12607190) · [北京營建廢棄物堆填場遙測影像](https://zenodo.org/records/10686118) |

### 系統評估與低碳轉型

| 業務情境 | 推薦資料集 |
| --- | --- |
| 生命週期清冊與環境效益比較 | [法國工業規模堆肥監測試驗](https://entrepot.recherche.data.gouv.fr/dataverse/full_scale_composting) · [工業窯爐協同處置都市固廢LCA](https://nbsdc.cn/general/dataDetail?id=67424119195d262b8b446a81&type=1) · [固廢管理製程生命週期清冊](https://doi.org/10.1016/j.dib.2018.05.067) · [美國廚餘處理生命週期清冊工具](https://catalog.data.gov/dataset/food-waste-management-life-cycle-inventory-tool-v1-0-0) · [塑膠廢棄物處理生命週期清冊](https://doi.org/10.5281/zenodo.16728644) · [紐約垃圾處置設施物質流與費用系列](https://data.cityofnewyork.us/City-Government/DSNY-Disposal-Facilities-Used-by-Year/6r9j-qrwz/about_data) · [中國生活垃圾滲濾液新污染物與溫室氣體研究系列](https://www.nbsdc.cn/general/dataDetail?id=69dbc189f175606608ebb481&type=1) (須申請) |
| 碳排放清冊及減碳路徑 | [厭氧消化廠甲烷排放資料](https://zenodo.org/records/14165793) · [中國277城市固廢碳排放與轉型](https://zenodo.org/records/22045578) (須申請) · [中國焚化效率與能源最佳化研究資料](https://doi.org/10.6084/m9.figshare.30801542) · [日本垃圾焚化碳捕捉利用路徑](https://zenodo.org/records/21830688) |
| 設施產能、成本與綜合營運評估 | [中國200座生活垃圾焚化廠基礎資訊及運轉資料](https://www.nbsdc.cn/general/dataDetail?id=64edc8fcbb16e07753c357b0&type=1) (須申請) · [紐約垃圾處置設施物質流與費用系列](https://data.cityofnewyork.us/City-Government/DSNY-Disposal-Facilities-Used-by-Year/6r9j-qrwz/about_data) · [日本一般廢棄物處理設施年度調查](https://www.e-stat.go.jp/stat-search/files?cycle=7&layout=datalist&tclass1=000001245404&tclass2=000001245405&toukei=00650101&tstat=000001245431) · [中國876座焚化廠資源與污染清冊](https://doi.org/10.6084/m9.figshare.30119083) · [中國焚化效率與能源最佳化研究資料](https://doi.org/10.6084/m9.figshare.30801542) · [臺灣焚化廠營運月報](https://data.gov.tw/dataset/6366) |

<a id="stats"></a>
## 固廢產生量、組成與清冊

- <a id="dataset-nyc-tonnage"></a>[紐約環衛每月清運量 (DSNY Monthly Tonnage Data)](https://data.cityofnewyork.us/d/ebb7-mvp5) — 紐約環衛部門過磅統計的居民及機構每月清運量。 `監管業務／行政紀錄` `資料平臺` `CSV; API` · [論文 / 相關來源](https://www.nyc.gov/site/dsny/resources/statistics/dsny-monthly-curbside-collection.page)
- <a id="dataset-nbs-lhasa-waste-properties"></a>[拉薩市城市垃圾理化特性分析 (Lhasa municipal waste physicochemical characterization)](https://www.nbsdc.cn/general/dataDetail?id=64edc5ccbb16e07753c33e5c&type=1) — 高原城市垃圾理化實測，涉及季節性垃圾、廚餘、包裝與污泥；此前中繼資料約7352 KB。 `現場採樣／實測` `須申請` `Characterization data (format unverified)`
- <a id="dataset-oecd-municipal"></a>[OECD 都市垃圾產生及處理 (OECD Municipal Waste Generation and Treatment)](https://www.oecd.org/en/data/indicators/municipal-waste.html) — 都市垃圾年度產生及處理方式統計，提供 SDMX 介面。 `監管業務／行政紀錄` `資料平臺` `SDMX; CSV` · [論文 / 相關來源](https://sdmx.oecd.org/public/rest/data/OECD.ENV.EPI,DSD_MUNW@DF_MUNW,/.A.MUNICIPAL.T?startPeriod=2015&dimensionAtObservation=AllDimensions)
- <a id="dataset-us-landfilled-composition"></a>[美國掩埋廢棄物組成資料（v1） (US landfilled waste composition (v1))](https://catalog.data.gov/dataset/landfilled-waste-composition-dataset-version-1) — 依各州申報資料彙編按廢棄物類別分類的掩埋量；並非設施過程遙測。 `監管業務／行政紀錄` `公開資料入口` `XLSX` · [論文 / 相關來源](https://doi.org/10.23719/1532324)
- <a id="dataset-england-waste-returns"></a>[英格蘭廢棄物設施年度申報資料 (England Waste Data Interrogator (annual series))](https://www.gov.uk/guidance/how-to-access-waste-management-data-for-england) — 許可廢棄物設施依廢棄物代碼、場址統計的年度進入及移出量；歷年版本依同一系列收錄。 `監管業務／行政紀錄` `資料平臺` `XLSX` · [論文 / 相關來源](https://www.data.gov.uk/dataset/b90c23d6-3bf7-4e6d-9d7b-304dc2640c27/2025-waste-data-interrogator)
- <a id="dataset-japan-waste-facilities"></a>[日本一般廢棄物處理設施年度調查 (Japan municipal waste treatment facility annual survey)](https://www.e-stat.go.jp/stat-search/files?cycle=7&layout=datalist&tclass1=000001245404&tclass2=000001245405&toukei=00650101&tstat=000001245431) — 日本官方2024年度設施級表格，焚化、大件垃圾、資源化、掩埋等設施，非DCS。 `監管業務／行政紀錄` `公開資料入口` `Excel`
- <a id="dataset-what-a-waste"></a>[全球固體廢棄物資料庫 (What a Waste Global Database (3.0))](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) — 217個國家及經濟體、262個城市的產生量、組成、清運及處理統計，含估算及預測。 `混合資料` `資料平臺` `XLSX; API` · [論文 / 相關來源](https://www.worldbank.org/en/publication/what-a-waste)
- <a id="dataset-china-industrial"></a>[中國337城市工業固廢清冊 (China Industrial Solid Waste Inventory (1990–2022))](https://doi.org/10.6084/m9.figshare.28504682) — 337城市1990—2022年工業廢棄物原始及機器學習補全資料，含2022年六大類。 `混合資料` `公開資料入口` `XLSX` · [論文 / 相關來源](https://www.nature.com/articles/s41597-025-05608-2) · [DOI: 10.1038/s41597-025-05608-2](https://doi.org/10.1038/s41597-025-05608-2)
- <a id="dataset-nyc-composition"></a>[紐約2023垃圾組成調查 (DSNY Waste Characterization 2023 – Main Sort)](https://data.cityofnewyork.us/dataset/DSNY-Waste-Characterization-2023-Main-Sort-Results/bpea-2i5q) — 居民、學校、公屋、街道垃圾實物分選調查及數量推算。 `混合資料` `資料平臺` `CSV; API` · [論文 / 相關來源](https://www.nyc.gov/site/dsny/resources/statistics/waste-characterization-data.page)
- <a id="dataset-waste-properties"></a>[垃圾熱物性及組成文獻資料庫 (Waste Characterization and Stochastic Analysis)](https://zenodo.org/records/18928774) — 生活垃圾組成及熱物性文獻彙編與機率分布，含統計模擬。 `混合資料` `公開資料入口` `data archive`
- <a id="dataset-nbs-community-waste-survey"></a>[社區生活垃圾產量、組成、投放行為與物質流調查系列 (Community waste generation, composition, behavior and material-flow survey family)](https://www.nbsdc.cn/general/dataDetail?id=675f82ac195d2602b17dabb7&type=1) — 社區垃圾產量、組成與投放行為現場調查；關聯發布涵蓋北京四類社區清運處理流程及物質流／價值流模型，合併為系列，樣本重疊待查。 `混合資料` `須申請` `Survey data; model documentation` · [論文 / 相關來源](https://www.nbsdc.cn/general/dataDetail?id=675f82ad195d2602b17dabbb&type=1)

<a id="collection"></a>
## 環衛清運、運輸與調度

- <a id="dataset-portugal-bins"></a>[葡萄牙垃圾桶滿溢感測資料 (Ultra Sound Garbage Bin Sensor Reading Records)](https://zenodo.org/records/14988663) — 葡萄牙市政垃圾桶2021—2024年滿溢讀值、清運時間、容量、垃圾種類及位置，含原始與修正檔。 `真實工程運轉時序／感測紀錄` `公開資料入口` `CSV; ZIP`
- <a id="dataset-ai4waste"></a>[環衛車輛多感測器清運事件 (Annotated IoT Dataset of Waste Collection Events)](https://github.com/AI4WASTE/Dataset) — 環衛車GPS、速度、雷達、升降臂加速度及RFID，含人工複核及影片驗證的清運事件標籤。 `真實工程運轉時序／感測紀錄` `公開資料入口` `sensor time series; labels` · [論文 / 相關來源](https://doi.org/10.3390/data11020038)
- <a id="dataset-streetview-waste"></a>[街景垃圾容器巡檢資料 (StreetView-Waste)](https://streetview-waste.di.ubi.pt/) — 真實清運車輛雙魚眼街景影像，用於垃圾容器偵測、追蹤及滿溢辨識；須依學術資料協議申請。 `現場採樣／實測` `須申請` `Images; annotations` · [論文 / 相關來源](https://github.com/DiogoJPaulo/StreetView-Waste)
- <a id="dataset-nbs-community-platform"></a>[生活垃圾分類數位監管平臺資料 (Community waste sorting digital supervision platform)](https://www.nbsdc.cn/general/dataDetail?id=66bca1e5195d262dd2a08c16&type=1) — 京津冀與長三角社區示範，智慧秤重、分類投放溯源、每日參與率與準確率；原始粒度未確認。 `工程運轉報表／臺帳` `須申請` `Data tables (format unverified)`
- <a id="dataset-eurobodalla-bin-sensors"></a>[澳洲Eurobodalla智慧垃圾桶歷史感測器資料 (Eurobodalla smart bin historical sensor data)](https://eurobodalla.opendatasoft.com/explore/assets/bin-sensors-ubidots-historical/) — 地方政府垃圾桶滿溢感測器用於清運需求判斷；歷史資料入口，匯出完整性及間隔待查。 `真實工程運轉時序／感測紀錄` `資料平臺` `Sensor data portal`
- <a id="dataset-korea-rfid-food-waste"></a>[韓國RFID廚餘垃圾日級秤重 (Korea RFID food waste daily weights)](https://www.data.go.kr/data/15127528/fileData.do) — 韓國環境公團RFID按量收費系統，2021年至2024年1月地方行政區日級排放量，非戶級原始資料。 `監管業務／行政紀錄` `公開資料入口` `CSV` · [論文 / 相關來源](https://www.data.go.kr/data/3045421/openapi.do)
- <a id="dataset-nyc-street-sweeping"></a>[紐約DSNY道路清掃作業 (NYC DSNY SweepNYC street cleaning)](https://data.cityofnewyork.us/d/c23c-uwsm) — 道路路段、最近一次GPS觸發的機械清掃時間及道路中心線版本；非完整車輛軌跡。 `監管業務／行政紀錄` `公開資料入口` `CSV; API`
- <a id="dataset-nyc-disposal-flow-cost"></a>[紐約垃圾處置設施物質流與費用系列 (NYC DSNY disposal facility flows and cost family)](https://data.cityofnewyork.us/City-Government/DSNY-Disposal-Facilities-Used-by-Year/6r9j-qrwz/about_data) — 年度設施噸數、噸處理價格、車次及營運方；關聯去向表含噸數、運輸方式與下游處置地點。 `監管業務／行政紀錄` `公開資料入口` `CSV; JSON; API` · [論文 / 相關來源](https://data.cityofnewyork.us/d/99xv-he3n)
- <a id="dataset-nbs-community-equipment"></a>[社區垃圾分類與清潔收集設備試驗 (Community smart waste collection equipment field tests)](https://www.nbsdc.cn/general/dataDetail?id=675f82bb195d2602b17dabdf&type=1) — 智慧分類亭、封閉廂房與地埋垃圾桶驗收試驗；能耗、故障率及暴露時間，非連續故障時序。 `工程／中試試驗` `須申請` `Engineering test records (format unverified)`
- <a id="dataset-montevideo"></a>[蒙特維多清運路線基準 (SmartWaste MVD – Waste Management Routing Example)](https://data.mendeley.com/datasets/d2pw5j592y/1) — 10937個真實垃圾桶、134個清運分區及路徑矩陣；滿溢程度為模擬。 固定版本，其他版本見發佈平臺。 `混合資料` `公開資料入口` `data; code`

<a id="sorting"></a>
## 固廢識別與智慧分選

- <a id="dataset-spectralwaste"></a>[真實分選廠RGB與高光譜資料 (SpectralWaste)](https://zenodo.org/records/10880544) — 真實回收廠輸送帶原型採集同步RGB及224波段900–1700 nm高光譜影像，含分割標籤。 `現場採樣／實測` `公開資料入口` `RGB; HSI; masks` · [論文 / 相關來源](https://doi.org/10.1109/IROS58592.2024.10801797)
- <a id="dataset-zerowaste"></a>[工業垃圾分選視覺基準 (ZeroWaste)](https://zenodo.org/records/6412647) — 真實物料回收設施輸送帶影像、分割標註與未標註影格；子集見原始紀錄。 `現場採樣／實測` `公開資料入口` `images; masks` · [論文 / 相關來源](https://ai.bu.edu/zerowaste/)
- <a id="dataset-warp"></a>[工業回收分選廠影像資料 (WaRP)](https://github.com/AIRI-Institute/WaRP) — 工業分選場景28類可回收物，含偵測、分類及分割子集。 `現場採樣／實測` `公開資料入口` `images; boxes; masks` · [論文 / 相關來源](https://doi.org/10.1016/j.engappai.2023.107542)
- <a id="dataset-sortwaste"></a>[密集工業分選偵測資料 (SortWaste)](https://github.com/sarainacio/SortWaste) — 工業輸送帶俯視影像，含密集、重疊、變形可回收物偵測框。 `現場採樣／實測` `公開資料入口` `images; boxes` · [論文 / 相關來源](https://sortwaste.di.ubi.pt/)
- <a id="dataset-realwaste"></a>[真實掩埋場垃圾影像分類 (RealWaste)](https://doi.org/10.24432/C5SS4G) — 掩埋場環境採集4752張、9類垃圾影像；UCI與作者倉庫授權聲明不同，使用前核對。 `現場採樣／實測` `公開資料入口` `images` · [論文 / 相關來源](https://github.com/sam-single/realwaste)
- <a id="dataset-ws2"></a>[WS2工業垃圾分選分割 (WS2 waste sorting segmentation)](https://zenodo.org/records/14793518) — 真實垃圾分選前後影像；9,563張無標註訓練與驗證影像、1,497張附遮罩測試影像。 `現場採樣／實測` `公開資料入口` `Images; masks` · [論文 / 相關來源](https://arxiv.org/abs/2509.06485)
- <a id="dataset-trashnet"></a>[經典六類垃圾影像分類 (TrashNet)](https://github.com/garythung/trashnet) — 白色背景2527張單物件影像、6類別，非工業輸送帶場景。 `實驗室實驗` `公開資料入口` `images`
- <a id="dataset-bulky"></a>[大型垃圾多光譜分類 (Bulky Waste Classification From a Distance)](https://zenodo.org/records/14616139) — 大型垃圾材質識別實驗室多光譜資料。 `實驗室實驗` `公開資料入口` `multispectral data`
- <a id="dataset-polymer-spectral"></a>[塑膠與基底混合光譜庫 (NIR/SWIR Spectral Library of Plastic-Substrate Mixtures)](https://zenodo.org/records/14419753) — PE、PET、PLA、PP、PVC、SBR等塑膠與基底混合物的反射/吸收光譜。 `實驗室實驗` `公開資料入口` `CSV; ENVI`
- <a id="dataset-virgin-polymer"></a>[原生聚合物板材高光譜 (VIS-NIR Hyperspectral Images of Virgin Polymer Plates)](https://zenodo.org/records/18641968) — 24個原生聚合物樣品VIS/NIR原始及融合光譜，為參考材料而非真實廢塑膠。 `實驗室實驗` `公開資料入口` `HSI`
- <a id="dataset-weee-rgb-mass"></a>[廢電器電子設備RGB影像與粒子質量 (WEEE RGB images and particle mass measurements)](https://doi.org/10.48328/tudatalib-1743) — 商業電子廢棄物處理產線的物料在工業規模感測分選機上量測；82,068筆秤重紀錄、1,976個萃取顆粒質量及關聯RGB影像。 `工程／中試試驗` `公開資料入口` `CSV; PNG` · [論文 / 相關來源](https://doi.org/10.1016/j.wasman.2025.114904)
- <a id="dataset-thermalrgbtrash"></a>[ThermalRGBTrash熱紅外與RGB垃圾影像 (ThermalRGBTrash)](https://doi.org/10.5281/zenodo.20256622) — 分選試驗中透過軟體同步的四種材質RGB與長波紅外影像。 `工程／中試試驗` `公開資料入口` `Paired videos; annotations` · [論文 / 相關來源](https://doi.org/10.3390/s26165017)
- <a id="dataset-nbs-community-waste-images"></a>[社區生活垃圾分類影像資料集 (Community domestic waste image dataset)](https://www.nbsdc.cn/general/dataDetail?id=66bca1e3195d262dd2a08c10&type=1) — 9620張可回收物來自既有公開平臺，約5700張廚餘垃圾來自北京社區實拍；不可把全部影像視為獨立新增樣本。 `混合資料` `須申請` `Images`
- <a id="dataset-mixed-recyclables"></a>[混合可回收物輸送帶影像 (Images of Mixed-Type Recyclable Waste)](https://zenodo.org/records/10972941) — RECLAIM計畫混合可回收物RGB輸送帶影像，含PET、HDPE、鋁等；採集工況待確認。 `類型待查核` `公開資料入口` `images`

<a id="wte"></a>
## 垃圾焚化與能源化

**[垃圾焚化DCS/CEMS專項查核](docs/wte-dcs-cems-review.md)** · [CSV](data/wte-operational-sources.csv) · [JSON](data/wte-operational-sources.json)

區分原始採集／傳輸間隔、發布資料間隔及報表週期；同廠同期檔案可能重疊。國家基礎學科公共科學資料中心已查核檔案目錄，取得需登入，尚未下載原始檔案。

- <a id="dataset-nbs-zju-dcs"></a>[浙江大學爐排爐與循環流化床焚化DCS (Zhejiang University grate/CFB incineration DCS)](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) — 實際DCS：130 t/h蒸汽循環流化床（225測點，2021-01-08至28）及750 t/d爐排爐（201測點，2021-05-18至06-07）；648.06 MB、3檔。MODBUS RTU傳輸500 ms，存檔列間隔待驗。 `真實工程運轉時序／感測紀錄` `資料平臺` `RAR; DOCX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.fufXY81O)
- <a id="dataset-lujiashan"></a>[北京魯家山垃圾焚化運轉資料 (Beijing Lujiashan MSWI Process Dataset)](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) — 2024-03-10至13，5761個60秒時間點，20變數（爐溫、蒸汽流量、氧量、一次風等）；1022.08 KB。與煙氣及數位孿生同廠同期。 `真實工程運轉時序／感測紀錄` `資料平臺` `XLSX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.qdjYXIaE)
- <a id="dataset-lujiashan-cems"></a>[北京魯家山煙氣污染物檢測資料 (Beijing Lujiashan flue-gas pollutant measurements)](https://www.nbsdc.cn/general/dataDetail?id=69a705b2195d2650b5d799cf&type=1) — 2024-03-10至12實測NOx、SO2、CO、HCl及輔助變數，1分鐘、1.61 MB。與魯家山DCS／孿生同批次。 `真實工程運轉時序／感測紀錄` `資料平臺` `XLSX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.VSrwmtIo)
- <a id="dataset-lujiashan-digital-twin"></a>[北京魯家山數位孿生系統資料 (Beijing Lujiashan digital-twin input dataset)](https://www.nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799cb&type=1) — 實際DCS及煙氣紀錄經線性插值，2024-03-10至12，1分鐘、9.12 MB；含SO2、NOx、CO、煙溫／流量、爐溫、氧量。非純模擬，與另兩檔同批次。 `真實工程運轉時序／感測紀錄` `資料平臺` `XLSX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.aawPDPYj)
- <a id="dataset-gaoantun"></a>[北京高安屯CO排放建模資料 (Beijing Gao'antun MSWI CO Modeling Dataset)](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) — 2023年3月某日，原DCS 1秒取樣、發布5分鐘平均值並剔除異常值，1.04 MB；含CO及製程變數。 `真實工程運轉時序／感測紀錄` `資料平臺` `XLSX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.tEsgF1TZ)
- <a id="dataset-gaoantun-oxygen"></a>[北京高安屯煙氣含氧量資料 (Beijing Gao'antun flue-gas oxygen dataset)](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) — 2021年3月某日16小時，原始1秒、發布60秒平均值並過濾，857樣本、6關鍵變數、61.49 KB；一次／二次風、給料／爐排速度、氨水及氧量。 `真實工程運轉時序／感測紀錄` `資料平臺` `XLSX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.jYqto1Lp)
- <a id="dataset-gaoantun-furnace-temp"></a>[北京高安屯爐膛溫度建模資料 (Beijing Gao'antun furnace-temperature modeling dataset)](https://www.nbsdc.cn/general/dataDetail?id=69a705ad195d2650b5d799c3&type=1) — 2021年某日08:00–24:00，原始1秒，經平均、異常值處理及缺失補全，857樣本、6特徵變數、63.97 KB；最終平均間隔未明示。 `真實工程運轉時序／感測紀錄` `資料平臺` `XLSX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.Q5UrM2YD)
- <a id="dataset-gaoantun-co2"></a>[北京高安屯二氧化碳排放濃度資料 (Beijing Gao'antun CO2 concentration dataset)](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) — 2021年3月某日08:00–20:00，原始1秒，經平均與對齊，720樣本、CO2輸入輸出、31.33 KB；最終間隔未明示。 `真實工程運轉時序／感測紀錄` `資料平臺` `XLSX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.dIc2SihY)
- <a id="dataset-ganzhou-cems"></a>[贛州中國恩菲3號爐煙氣排放資料庫 (Ganzhou ENFI incinerator organic-waste flue-gas database)](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd0bb16e07b0603a824&type=1) — 贛州中國恩菲3號焚化爐實測粒狀物、SO2、CO、NOx等，7.01 MB、ACCDB與說明；間隔及涵蓋期未公布。 `真實工程運轉時序／感測紀錄` `資料平臺` `ACCDB; DOCX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.NBWb3KR1)
- <a id="dataset-cfb-commissioning"></a>[1000 t/d有機固廢流化床示範試運轉資料 (1000 t/d organic-waste CFB demonstration commissioning data)](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) — 1000 t/d實際示範工程試運轉，控制系統紀錄每小時汽水、燃燒、煙氣、氧量、給料與出渣及班次累計量；57.52 KB、2檔。 `真實工程運轉時序／感測紀錄` `資料平臺` `XLSX; DOCX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.45eFvMkg)
- <a id="dataset-sanhe-jiaxing-operation"></a>[三河與嘉興焚化示範工程穩定運轉報表 (Sanhe and Jiaxing WtE stable operation reports)](https://www.nbsdc.cn/general/dataDetail?id=66606fd0195d266d328f4395&type=1) — 兩座實際示範廠超3個月穩定運轉報表，含生產及水處理日報、入爐垃圾、熱值、發電、蒸汽和滲濾液。24.45 MB、90檔；日內間隔未明，非高頻DCS。 `工程運轉報表／臺帳` `資料平臺` `XLS; XLSX; DOCX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.yyT4RjaG)
- <a id="dataset-china-wte-cems"></a>[全中國生活垃圾焚化自動監測公開平臺 (China MSWI Automatic Monitoring Disclosure)](https://xxgk.envsc.cn/) — 公開五項煙氣污染物日平均值、爐溫曲線及資料標記；非完整DCS批次下載。 `監管業務／行政紀錄` `資料平臺` `web portal` · [論文 / 相關來源](https://ljgk.envsc.cn/index.html)
- <a id="dataset-taiwan-wte-monthly"></a>[臺灣焚化廠營運月報 (Taiwan incinerator monthly operating reports)](https://data.gov.tw/dataset/6366) — 廠級每月申報焚化處理量、灰渣、活性碳、發售電量及操作停爐時數；八里廠補充入口含平均熱值。 `監管業務／行政紀錄` `資料平臺` `CSV; JSON; XML` · [論文 / 相關來源](https://data.gov.tw/dataset/123651)
- <a id="dataset-taiwan-wte-emissions"></a>[臺灣焚化廠空污監測資料 (Taiwan incinerator air pollution monitoring)](https://data.gov.tw/dataset/6368) — 廠名、申報日期、NOx、SOx、COx、HCl、粒狀物、不透光率、分爐戴奧辛檢測及異常排放；每月更新，非秒級DCS。桃園市為補充入口。 `監管業務／行政紀錄` `資料平臺` `CSV; JSON; XML` · [論文 / 相關來源](https://data.gov.tw/en/datasets/76757)
- <a id="dataset-vancouver-wte-cems"></a>[加拿大大溫哥華垃圾焚化廠CEMS排放 (Metro Vancouver WtE CEMS reports)](https://metrovancouver.org/services/solid-waste/reports-and-operational-certificate) — 3台爐，歷史CEMS日平均值按月報發布，另公開最新30分鐘／24小時平均值；含不透光率、CO、HCl、SO2、NOx、總烴。總規模及批次匯出待驗。 `監管業務／行政紀錄` `資料平臺` `monthly reports; web tables` · [論文 / 相關來源](https://metrovancouver.org/services/solid-waste/continuous-environmental-monitoring-data)
- <a id="dataset-beddington-wte-cems"></a>[英國Beddington焚化廠排放監測報告 (Beddington ERF emissions reports)](https://www.beddingtonerf.info/emissions-archive.html) — 兩煙囪，廠內每10秒量測、10分鐘平均值用於監管；營運方每月兩次提供PDF排放報告。報告內時間解析度及總檔案規模未確認。 `監管業務／行政紀錄` `資料平臺` `PDF reports`
- <a id="dataset-dublin-wte-cems"></a>[愛爾蘭都柏林焚化廠DCS/CEMS暫時公開資料 (Dublin WtE DCS/CEMS provisional disclosure)](https://dublinwastetoenergy.ie/emissions-data/) — 實際DCS自動公開兩台爐溫、前一日30分鐘煙氣平均值及歷史日平均值。未完成最終品管，營運方說明不應用於出版文件；無批次原始資料下載。 `監管業務／行政紀錄` `資料平臺` `HTML tables`
- <a id="dataset-hazwaste-dioxin"></a>[有害廢棄物迴轉窯中試戴奧辛實驗 (Pilot Rotary Kiln Hazardous Waste Dioxin Dataset)](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) — 有害廢棄物迴轉窯中試不同組成條件下戴奧辛生成與抑制實驗資料。 `工程／中試試驗` `資料平臺` `experimental data`
- <a id="dataset-toner-sludge"></a>[廢碳粉與污泥流化床煙氣資料 (Fluidised Bed Combustion of Toner Powder with Sewage Sludge)](https://zenodo.org/records/19817367) — 流化床燃燒試驗40分鐘、10秒間隔的多組分煙氣濃度。 `工程／中試試驗` `公開資料入口` `time series`
- <a id="dataset-grate-cocombustion"></a>[600 t/d爐排爐有機固廢協同焚化試驗 (Full-scale 600 t/d grate furnace co-combustion trial)](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd2bb16e07b0603a834&type=1) — 600 t/d實際爐排爐協同焚化污泥、沼渣及滲濾液濃縮液等，配比、爐排動作時間和一二次風。5.25 MB、3檔；非日常連續DCS，間隔未公布。 `工程／中試試驗` `資料平臺` `ACCDB; DOCX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.dhMrh2kg)
- <a id="dataset-wujiang-performance"></a>[吳江垃圾焚化發電擴建工程鍋爐汽機性能試驗 (Wujiang WtE boiler/turbine performance tests)](https://www.nbsdc.cn/general/dataDetail?id=64edc8e1bb16e07753c356e4&type=1) — 真實擴建工程鍋爐、汽機性能試驗，垃圾／污泥處理量、蒸汽、熱效率及粒狀物、SO2、NOx、HCl、CO、Hg；36.11 KB、2檔，非連續DCS。 `工程／中試試驗` `資料平臺` `test report files` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.LT7ziVCk)
- <a id="dataset-source-sorted-cocombustion"></a>[源頭分類工業有機固廢協同焚化實測 (Source-sorted industrial organic waste co-incineration field trial)](https://www.nbsdc.cn/general/dataDetail?id=66606fd7195d266d328f43b5&type=1) — 實際工程0/10/20%摻燒工況，原料組成、熱值、工況及煙囪／鍋爐出口污染物（戴奧辛、PAHs、NOx、SO2、HCl、HF）；4.9 MB、18檔，間隔未明。 `工程／中試試驗` `資料平臺` `XLSX; XLS; PDF; CSV; DOCX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.MbhYTiZ2)
- <a id="dataset-jiaxing-acid-gas"></a>[嘉興嘉源康恒爐排爐HCl/HF實測 (Jiaxing grate furnace HCl/HF field measurements)](https://www.nbsdc.cn/general/dataDetail?id=66606fca195d266d328f437e&type=1) — 嘉興嘉源康恒1號爐2021-08-09至12實測，不同工況省煤器後、布袋前後HF/HCl，26.95 KB、2檔；非連續CEMS。 `工程／中試試驗` `資料平臺` `XLSX; DOCX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.Arz7mnwl)
- <a id="dataset-china-flue-gas-online"></a>[火力發電與生活垃圾焚化煙氣線上監測資料 (China power and MSWI flue-gas online monitoring dataset)](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) — 原平臺503.6 MB、211檔；垃圾焚化與火電目錄分開，焚化分支有7個煙氣監測點子目錄。含DCS爐溫、O2、NOx、SO2、HCl、CO、粒狀物、壓力、濕度、流量；間隔未公布。 `混合資料` `資料平臺` `XLSX; DOCX; archive` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.d0QgCRXt)
- <a id="dataset-china-wte-inventory"></a>[中國876座焚化廠資源與污染清冊 (China Sustainable Waste Incineration Inventory)](https://doi.org/10.6084/m9.figshare.30119083) — 2002—2022年876座焚化廠地理、工藝、運轉及副產物處理清冊與研究原始資料。 `混合資料` `公開資料入口` `data archive` · [論文 / 相關來源](https://www.nature.com/articles/s43247-025-02859-0) · [DOI: 10.1038/s43247-025-02859-0](https://doi.org/10.1038/s43247-025-02859-0)
- <a id="dataset-china-wte-efficiency"></a>[中國焚化效率與能源最佳化研究資料 (Efficiency Hierarchy of Waste Incineration in China – Source Data)](https://doi.org/10.6084/m9.figshare.30801542) — 全中國焚化能源與污染評估的圖表來源資料及程式碼，原始監測平臺另列。 `整理彙編／衍生資料` `公開資料入口` `source data; code` · [論文 / 相關來源](https://www.nature.com/articles/s41467-026-69897-w) · [DOI: 10.1038/s41467-026-69897-w](https://doi.org/10.1038/s41467-026-69897-w)
- <a id="dataset-nbs-wte-200-facilities"></a>[中國200座生活垃圾焚化廠基礎資訊及運轉資料 (China 200 MSWI facility operating inventory)](https://www.nbsdc.cn/general/dataDetail?id=64edc8fcbb16e07753c357b0&type=1) — 全國200座設施技術、規模、單位投資、運轉時間、負載率、噸發電量、灰渣量；摘要55.7 KB，非DCS。 `整理彙編／衍生資料` `須申請` `Facility-level statistics (format unverified)`

<a id="organic"></a>
## 有機固廢、厭氧消化與堆肥

- <a id="dataset-farm-biogas"></a>[農場沼氣裝置製程及氣象監測 (Process Monitoring and Weather Data on Farm-Scale Biogas Digesters)](https://data.mendeley.com/datasets/gk3f363sfg/1) — 農場規模消化器溫度、pH、停留時間、產氣量、甲烷含量、揮發性固體去除及天氣。 `真實工程運轉時序／感測紀錄` `公開資料入口` `ZIP`
- <a id="dataset-muscatine-codigestion"></a>[美國Muscatine全規模共消化 (Muscatine full-scale anaerobic co-digestion)](https://doi.org/10.25820/data.006715) — 2020—2023年市政設施高濃度工業有機廢棄物與污泥共消化；分鐘級SCADA、沼氣及實驗室與操作紀錄。 `真實工程運轉時序／感測紀錄` `公開資料入口` `Tabular data` · [論文 / 相關來源](https://doi.org/10.1021/acsestengg.3c00435)
- <a id="dataset-kalbro"></a>[廚餘與污泥協同消化實驗資料 (KALBRO Biodegradable Waste Recovery Dataset)](https://zenodo.org/records/21079219) — 廚餘與污泥批次、實驗室及中試協同消化，含BMP、成分、微生物及LCA。 `工程／中試試驗` `公開資料入口` `data archive`
- <a id="dataset-agro-ad"></a>[農業廢棄物中試厭氧消化 (Pilot-Scale Anaerobic Digestion of On-Farm Agro-Residues)](https://zenodo.org/records/15691684) — 農業殘餘物中試厭氧消化與高溫後消化、消化殘餘物品質資料。 `工程／中試試驗` `公開資料入口` `XLSX` · [論文 / 相關來源](https://doi.org/10.1016/j.wmb.2025.100201)
- <a id="dataset-yeast-ad"></a>[廢酵母生物質厭氧消化 (Biogas Production from Concentrated Yeast Biomass)](https://zenodo.org/records/3461520) — 2018—2019年濃縮酵母生物質中溫、高溫消化實驗紀錄。 `實驗室實驗` `公開資料入口` `XLSX`
- <a id="dataset-compost-manure"></a>[生物炭雞糞堆肥工藝資料 (Biochar-Poultry Manure Compost)](https://zenodo.org/records/4763775) — 雞糞與生物炭堆肥溫度，以及原料、混料和產品營養成分。 `實驗室實驗` `公開資料入口` `CSV; XLSX`
- <a id="dataset-northsea-compost"></a>[北海地區119份堆肥性質 (North Sea Region Compost Dataset)](https://zenodo.org/records/17660929) — 119份堆肥的67種物理、化學及生物性質測定。 `實驗室實驗` `公開資料入口` `tabular`
- <a id="dataset-bioplastic-compost"></a>[家庭堆肥生物塑膠觀察資料 (Bioplastic Compost Data)](https://zenodo.org/records/4058568) — 4臺家庭堆肥器的溫度、視覺及氣味觀察，公民科學資料。 `現場採樣／實測` `公開資料入口` `spreadsheet`
- <a id="dataset-france-industrial-compost"></a>[法國工業規模堆肥監測試驗 (Full-scale industrial composting experiments)](https://entrepot.recherche.data.gouv.fr/dataverse/full_scale_composting) — 工業規模受控堆肥試驗，約四個月監測溫度、含水率、堆肥品質、塑膠降解及水能消耗；13個子資料合併收錄。 `工程／中試試驗` `公開資料入口` `Tables; images` · [論文 / 相關來源](https://doi.org/10.1016/j.biortech.2024.130670)
- <a id="dataset-nbs-dry-ad"></a>[廚餘垃圾有機固渣高效乾式厭氧發酵技術研發 (Dry anaerobic fermentation of food-waste solids)](https://www.nbsdc.cn/general/dataDetail?id=67fb650f195d265448044b96&type=1) — pH、TS/VS、COD、氮、VFA、產氣、微生物及設備試驗資料；全規模未確認。目錄85.96 MB、60檔案（摘要76.50 MB）。 `工程／中試試驗` `須申請` `XLSX; PDF; DOCX; images` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.iHKoCX4U)
- <a id="dataset-ad-emission"></a>[厭氧消化廠甲烷排放資料 (Whole-Site Methane Emissions from Anaerobic Digestion Plants)](https://zenodo.org/records/14165793) — 按裝置配置研究廠區甲烷排放的原始及二手資料與排放係數。 `混合資料` `公開資料入口` `tabular`

<a id="landfill"></a>
## 掩埋、滲濾液與掩埋場資源化

- <a id="dataset-etlf-leachate"></a>[異常升溫掩埋場滲出水 (Elevated-temperature landfill leachate)](https://catalog.data.gov/dataset/dataset-of-leachate-parameters-from-an-elevated-temperature-landfill) — 真實掩埋場地下放熱事件前後滲出水量與組成，可研究異常升溫及滲出水反應。 `現場採樣／實測` `公開資料入口` `XLSX` · [論文 / 相關來源](https://doi.org/10.1016/j.wasman.2023.10.001)
- <a id="dataset-pfas-primary-secondary-leachate"></a>[掩埋場一級與二級滲出水PFAS (PFAS in primary and secondary landfill leachate)](https://catalog.data.gov/dataset/pfas-in-primary-and-secondary-leachate) — 一級與二級滲出水實測PFAS濃度；論文圖表支撐資料，非連續操作遙測。 `現場採樣／實測` `公開資料入口` `XLSX` · [論文 / 相關來源](https://doi.org/10.1016/j.jhazmat.2025.138705)
- <a id="dataset-pfas-landfill-liquids"></a>[掩埋氣冷凝液及其他水相PFAS (PFAS in landfill gas condensate and aqueous liquids)](https://catalog.data.gov/dataset/gas-condensate-and-aqueous-liquids-data) — 滲出水、掩埋氣冷凝液、雨水及地下水的PFAS實測；用於跨介質比較的論文圖表資料。 `現場採樣／實測` `公開資料入口` `XLSX` · [論文 / 相關來源](https://doi.org/10.1016/j.chemosphere.2023.137903)
- <a id="dataset-nbs-lanzhou-landfill-control"></a>[蘭州黃土地區生活垃圾掩埋場衍生污染物場內控制 (Lanzhou loess landfill onsite pollution control)](https://www.nbsdc.cn/general/dataDetail?id=64edc5bbbb16e07753c33dc9&type=1) — 2021—2022年現場試驗，掩埋氣、惡臭、滲濾液量與水質、覆蓋層蒸發；此前目錄約695 KB。 `現場採樣／實測` `須申請` `Field measurement tables (format unverified)`
- <a id="dataset-nanjing-flyash-landfill"></a>[南京固化飛灰掩埋場岩土與化學特性 (Nanjing solidified fly ash landfill geotechnical properties)](https://data.mendeley.com/datasets/w9bytmcp6v/2) — 實際掩埋場靜力觸探與固化飛灰樣品試驗，填埋齡期0、1、3、6、11個月，滲透、強度及持水性。 `現場採樣／實測` `公開資料入口` `Research data; test curves` · [論文 / 相關來源](https://doi.org/10.1016/j.enggeo.2019.04.019)
- <a id="dataset-epa-lmop"></a>[美國掩埋場與掩埋氣計畫清冊 (EPA LMOP Landfill Technical Data)](https://www.epa.gov/lmop/landfill-technical-data) — 美國2600多座生活垃圾掩埋場狀態、容量、存量、氣體收集及能源計畫。 `監管業務／行政紀錄` `資料平臺` `XLSX`
- <a id="dataset-ohio-leachate"></a>[俄亥俄州掩埋場滲出水量及面積 (Ohio MSW Landfill Leachate Volumes and Surface Areas)](https://data.mendeley.com/datasets/rmn843c3bk/4) — 俄亥俄州掩埋場每月滲出水量、場地識別碼、面積及管理方式。 第4版新增圖表支撐活頁簿，同一資源僅計一次。 `監管業務／行政紀錄` `公開資料入口` `CSV; XLSX` · [論文 / 相關來源](https://www.sciencedirect.com/science/article/pii/S2352340923000793)
- <a id="dataset-etlf-gas"></a>[異常升溫掩埋場掩埋氣特徵 (Elevated-temperature landfill gas characteristics)](https://catalog.data.gov/dataset/elevated-temperature-landfill-gas-characteristics) — 多個異常升溫掩埋場氣井監測值；營運方申報州監管部門、EPA進行二次分析，並非EPA原始遙測。 `監管業務／行政紀錄` `公開資料入口` `XLSX` · [論文 / 相關來源](https://doi.org/10.23719/1527938)
- <a id="dataset-leachate-sbr"></a>[垃圾滲濾液中試SBR長期硝化資料 (Long-Term Pilot SBR Nitrification of Landfill Leachate (V2))](https://data.mendeley.com/datasets/269yr8p4ch/2) — 61週中試SBR運轉、滲濾液水質、氧化速率及微生物定序資料。 `工程／中試試驗` `公開資料入口` `XLSX` · [論文 / 相關來源](https://doi.org/10.1016/j.jwpe.2024.106895)
- <a id="dataset-leachate-ammonia"></a>[滲濾液兩級吹脫氨回收 (Integrated Two-Stage Stripping for Ammonia Recovery from Landfill Leachate)](https://data.mendeley.com/datasets/nr56kpzz4s/1) — 二氧化碳吹脫動力學、氨吹脫最佳化、GC-MS及運轉成本的實驗與模型圖表資料。 `混合資料` `公開資料入口` `XLSX`
- <a id="dataset-nbs-leachate-pfas-ghg"></a>[中國生活垃圾滲濾液新污染物與溫室氣體研究系列 (China landfill leachate PFAS, antibiotics and greenhouse gas research family)](https://www.nbsdc.cn/general/dataDetail?id=69dbc189f175606608ebb481&type=1) — 全國代表性設施PFAS、蘇州盛澤現場監測、工藝效果、遷移模型與情境分析；主檔295.78 MB／30檔案，另兩項關聯發布不重複計數、不累加大小。 `混合資料` `須申請` `XLSX; PDF; PNG; DFSU; DOCX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.OsWf2pDi) · [關聯發布 1](https://www.nbsdc.cn/general/dataDetail?id=69dbc18bf175606608ebb486&type=1) · [關聯發布 2](https://www.nbsdc.cn/general/dataDetail?id=69dbc18af175606608ebb483&type=1)
- <a id="dataset-us-landfill-methane"></a>[美國掩埋場甲烷羽流與排放估計 (Quantifying Methane Emissions from United States Landfills)](https://zenodo.org/records/10642570) — 航空遙測甲烷羽流影像、遮罩及事件表；關聯EPA表含反演排放率及不確定性。 `整理彙編／衍生資料` `公開資料入口` `GeoTIFF; CSV; XLSX` · [論文 / 相關來源](https://catalog.data.gov/dataset/dataset-for-science-2024-publication)
- <a id="dataset-global-hsi-methane"></a>[全球固廢甲烷超級排放源 (Global Identification of Solid Waste Methane Super Emitters)](https://zenodo.org/records/13643544) — 衛星高光譜反演、掩埋場排放時序及影像，排放率為反演估計。 `整理彙編／衍生資料` `公開資料入口` `CSV; NetCDF; images` · [論文 / 相關來源](https://doi.org/10.1021/acs.est.4c14196)
- <a id="dataset-ghgsat-landfill"></a>[全球掩埋場GHGSat羽流觀測 (GHGSat Global Landfill Plume Dataset)](https://zenodo.org/records/16641834) — GHGSat衛星羽流偵測與未偵測紀錄，用於掩埋場排放不確定性研究。 `整理彙編／衍生資料` `公開資料入口` `CSV` · [論文 / 相關來源](https://www.nature.com/articles/s41586-025-09683-8) · [DOI: 10.1038/s41586-025-09683-8](https://doi.org/10.1038/s41586-025-09683-8)
- <a id="dataset-china-landfill-mining"></a>[中國掩埋場開採資源化策略資料 (Strategic Landfill Mining in China – Research Data)](https://zenodo.org/records/17068980) — 中國掩埋場開採經濟環境權衡的圖表來源資料，非場地原始採樣；後續版本見原紀錄。 `整理彙編／衍生資料` `公開資料入口` `data archive`
- <a id="dataset-leachate-isotopes"></a>[掩埋場滲濾液滲漏穩定同位素資料庫 (Stable Isotopes for Localizing Landfill Leachate Leaks)](https://data.mendeley.com/datasets/bmf3snst4p/1) — 12個已發表掩埋場案例彙編380筆穩定同位素、污染指標、水化學及採樣背景資料。 `整理彙編／衍生資料` `公開資料入口` `XLSX`

<a id="recycling"></a>
## 資源回收與再生利用製程

- <a id="dataset-plastic-pyrolysis"></a>[混合廢塑膠催化熱解實驗 (Optimization of Pyrolysis Processes for Mixed Plastic Waste (V3))](https://data.mendeley.com/datasets/zjkmpf5hfz/3) — 利馬大學16次混合PET/HDPE催化熱解實驗及模擬最佳化資料。 `實驗室實驗` `公開資料入口` `data archive`
- <a id="dataset-co-hydropyrolysis"></a>[木材與聚乙烯協同加氫熱解 (Chilean Oak and Polyethylene Co-Hydropyrolysis)](https://data.mendeley.com/datasets/6xb48vg9rb/1) — 木質生物質與LDPE/HDPE催化及非催化熱轉化實驗設計資料。 `實驗室實驗` `公開資料入口` `tabular`
- <a id="dataset-battery-blackmass"></a>[廢鋰離子電池黑粉表徵 (NMC Black Mass Characterization)](https://zenodo.org/records/14918160) — 退役鋰離子電池NMC黑粉材料表徵、圖表及計算資料。 `實驗室實驗` `公開資料入口` `data archive`
- <a id="dataset-recycled-cells"></a>[回收18650電池性能表徵 (CERBEA 18650 Recycled Cell Characterization)](https://zenodo.org/records/14878726) — 360顆回收18650鋰電池電性能及外觀紀錄。 `實驗室實驗` `公開資料入口` `tabular; images`
- <a id="dataset-sludge-pyrolysis"></a>[污泥熱解動力學與燃料產物 (Sewage Sludge Pyrolysis Kinetics and Biofuel Data)](https://data.mendeley.com/datasets/r4tb4nbsbc/1) — 污泥熱解熱重資料、炭產物XRF及非冷凝氣體表徵。 `實驗室實驗` `公開資料入口` `tabular`
- <a id="dataset-pet-mfa"></a>[美國PET回收物質流與分選核算 (US PET Recycling Material Flows and MRF Calculations)](https://catalog.data.gov/dataset/recycling-of-plastics-in-the-united-states-data-for-pet-flows-for-material-flow-analysis-a) — PET物質流、分選廠及再生廠計算的兩套表格，非原始運轉遙測。 `整理彙編／衍生資料` `資料平臺` `XLSX`
- <a id="dataset-copyrolysis-condensation"></a>[生物質與塑膠共熱解產油資料 (Bio-Oil Yield from Biomass and Plastic Co-Pyrolysis (V2))](https://data.mendeley.com/datasets/46935ny6vz/2) — 原料組成、熱解工況與不同冷凝條件下生物油產率的建模資料。 `模型／模擬／推算清冊` `公開資料入口` `tabular`
- <a id="dataset-neodymium-flows"></a>[產品釹資源循環及物質流參數 (Neodymium Life Cycle and Material Flow Assumptions)](https://zenodo.org/records/8370118) — 歐洲釹物質流模型輸入，含產品壽命、釹含量、部件質量及報廢流向。 `模型／模擬／推算清冊` `公開資料入口` `ODS`

<a id="residue"></a>
## 灰渣、爐渣與工業固廢

- <a id="dataset-zurich-ash-monitoring"></a>[瑞士生活垃圾焚化底渣長期監測 (Swiss MSWI bottom ash long-term monitoring)](https://doi.org/10.1016/j.dib.2020.106261) — 瑞士六座焚化廠十年期每月混合樣品、化學組成與溶出檢測資料；論文附表。 `現場採樣／實測` `公開資料入口` `XLSX` · [論文 / 相關來源](https://doi.org/10.1016/j.wasman.2020.07.038)
- <a id="dataset-poland-fly-ash"></a>[波蘭南部垃圾焚化飛灰關鍵元素 (Critical elements in MSWI fly ash, Southern Poland)](https://github.com/MonikaChu/CriticalElementsFlyAshMSWI_SouthernPoland) — 焚化飛灰關鍵元素分析實測資料，30個樣品、24個分析變數。 `現場採樣／實測` `公開資料入口` `Tabular data` · [論文 / 相關來源](https://doi.org/10.3390/pr14193061)
- <a id="dataset-nbs-jiaxing-material-characterization"></a>[嘉興垃圾理化與焚化重金屬實測系列 (Jiaxing waste thermochemical and heavy-metal characterization family)](https://www.nbsdc.cn/general/dataDetail?id=66606fc9195d266d328f4376&type=1) — 2021年8月清華及嘉興康恒採樣，工業／元素／熱重分析（摘要約80 MB）；關聯重金屬實測涵蓋垃圾及焚化產物，同工程可能重疊。 `現場採樣／實測` `須申請` `Thermochemical measurements; Python database; metal analysis` · [論文 / 相關來源](https://www.nbsdc.cn/general/dataDetail?id=66606fcb195d266d328f4382&type=1)
- <a id="dataset-taiwan-bottom-ash"></a>[臺灣焚化廠底渣原始檢測 (Taiwan incinerator bottom ash test records)](https://data.moenv.gov.tw/en/dataset/detail/FAC_S_07) — 底渣檢測日期與申報日期、設施名稱、重金屬與戴奧辛檢測結果；平臺每月更新。 `監管業務／行政紀錄` `資料平臺` `CSV; JSON; XML`
- <a id="dataset-taiwan-flyash-stabilized"></a>[臺灣焚化廠飛灰穩定化檢測 (Taiwan stabilized fly ash test records)](https://data.gov.tw/dataset/88283) — 穩定化飛灰重金屬、戴奧辛與抗壓強度檢測值，含設施、申報及檢測日期；每月更新。 `監管業務／行政紀錄` `資料平臺` `CSV; JSON; XML`
- <a id="dataset-global-tailings"></a>[全球尾礦庫資訊平臺 (Global Tailings Portal)](https://tailing.grida.no/) — 營運方揭露的1,800餘處尾礦設施清單，含位置、儲存及風險屬性；非即時監測。 `監管業務／行政紀錄` `資料平臺` `Interactive database` · [論文 / 相關來源](https://tailing.grida.no/about)
- <a id="dataset-mswi-ash-epma"></a>[焚化底渣EPMA及XRD資料 (MSWI Bottom Ash EPMA and XRD Data)](https://data.mendeley.com/datasets/8prbtpdstm/1) — 焚化底渣電子探針微區分析、XRD及礦物/化學相組成。 `實驗室實驗` `公開資料入口` `EPMA; XRD` · [論文 / 相關來源](https://doi.org/10.1016/j.hazadv.2026.101134)
- <a id="dataset-bottom-ash-soil"></a>[焚化底渣流態固化土力學實驗 (MSWI Bottom Ash Premixed Fluidized Solidified Soil)](https://data.mendeley.com/datasets/gkc753r7xm/1) — 複合焚化底渣預拌流態固化土力學性質測試。 `實驗室實驗` `公開資料入口` `tabular`
- <a id="dataset-coal-biomass-ash"></a>[生物質與煤燃燒灰渣性質 (Fly and Bottom Ash from Biomass and Coal)](https://zenodo.org/records/20034038) — 爐排爐與流化床生物質、煤飛灰及底灰性質，用於建材利用評估。 `實驗室實驗` `公開資料入口` `data archive`
- <a id="dataset-low-clinker-cement"></a>[粉煤灰及礦渣低熟料膠凝體系 (Low-Clinker Ternary Cementitious Systems with Fly Ash and Slag)](https://zenodo.org/records/18758773) — 粉煤灰、高爐礦渣低熟料膠凝體系性能及水化實驗資料。 `實驗室實驗` `公開資料入口` `data archive`
- <a id="dataset-china-bottom-ash-ctgan"></a>[中國垃圾焚化底渣檢測與CTGAN擴增 (MSWI bottom ash measurements and CTGAN augmentation)](https://github.com/JiayueZZZ1016/BA-CTGAN-ML) — 儲存庫提供底渣實測表格與獨立CTGAN生成資料；原始量測與合成擴增須區分。 `混合資料` `公開資料入口` `XLSX; CSV`
- <a id="dataset-flyash-dioxin"></a>[飛灰低溫熱處理戴奧辛文獻資料 (Fly Ash Dioxin Thermal Treatment ML Dataset)](https://data.mendeley.com/datasets/btdthtxhp2/1) — 12篇文獻彙整102筆飛灰低溫熱處理樣本，含組成、工況及戴奧辛相關資料。 `整理彙編／衍生資料` `公開資料入口` `tabular`
- <a id="dataset-futuram-ash-slag-sludge"></a>[FUTURAM灰渣及污泥組成 (FUTURAM ash, slag and sludge composition)](https://doi.org/10.5281/zenodo.20340605) — 文獻標準化彙編：8,546個資料點、518個樣品、183個來源、11類工業廢棄物流；非單廠連續監測。 `整理彙編／衍生資料` `公開資料入口` `Tabular data` · [論文 / 相關來源](https://www.sciencedirect.com/science/article/pii/S2352340926009613)

<a id="construction"></a>
## 營建與拆除廢棄物

- <a id="dataset-beijing-cwd-landfills"></a>[北京營建廢棄物堆填場遙測影像 (Beijing construction and demolition waste landfill imagery)](https://zenodo.org/records/10686118) — 北京市昌平、大興營建廢棄物堆填場真實高解析度衛星影像及標註，用於遙測分割。 `現場採樣／實測` `公開資料入口` `ZIP; images` · [論文 / 相關來源](https://doi.org/10.1038/s41597-024-03240-0)
- <a id="dataset-brazil-cdw-landfill-geotech"></a>[巴西建築拆除垃圾掩埋場岩土工程資料 (Brazil construction and demolition waste landfill geotechnical data)](https://data.mendeley.com/datasets/j2pprx5w8d/1) — 實際建築垃圾堆填場踏勘、動力觸探、滲透性、五條測線表觀電阻率及粒徑分析。 `現場採樣／實測` `公開資料入口` `Geophysical/geotechnical measurements`
- <a id="dataset-codd"></a>[營建拆除廢棄物視覺偵測 (Construction and Demolition Waste Object Detection Dataset (CODD V3))](https://data.mendeley.com/datasets/wds85kt64j/3) — 3129張RGB、16545個標註物件、10類營建廢棄物，適合偵測及分割；受控分選平臺。 `實驗室實驗` `公開資料入口` `images; boxes; masks` · [論文 / 相關來源](https://doi.org/10.1016/j.wasman.2024.02.017)
- <a id="dataset-recycled-concrete"></a>[再生粒料混凝土抗壓實驗 (Experimental Recycled Aggregate Concrete Dataset (V2))](https://data.mendeley.com/datasets/5wkxzmzwnz/2) — 188種混凝土實驗配比，以再生粒料抗壓強度預測為目標。 `實驗室實驗` `公開資料入口` `tabular`
- <a id="dataset-cdw-tracking"></a>[營建廢棄物移動輸送帶追蹤 (Construction and Demolition Waste Dynamic Tracking Dataset)](https://zenodo.org/records/17447590) — 受控實驗室移動輸送帶採集1630張高解析度營建廢棄物影像。 `實驗室實驗` `公開資料入口` `images; models`
- <a id="dataset-nbs-demolition-recycling"></a>[拆除垃圾現場模組化處置與高品質再生產品開發及應用 (Modular on-site demolition waste treatment and recycled products)](https://www.nbsdc.cn/general/dataDetail?id=6a96f68cf17560735848d365&type=1) — 42個子集，涉及拆除垃圾、預處理、智慧識別、再生混凝土、材料及工程驗證；602.28 MB、1520檔案含軟體與報告。 `混合資料` `須申請` `Mixed files (data, reports, images, software)` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.FoCuVyg1)
- <a id="dataset-cdw-stock-flow"></a>[營建廢棄物存量流量及資源回收模型 (FutuRaM Construction and Demolition Waste Stock and Flow)](https://zenodo.org/records/20592828) — 營建拆除廢棄物存量、流量及回收模型結果，關聯建築組成輸入。 `模型／模擬／推算清冊` `公開資料入口` `data archive` · [論文 / 相關來源](https://zenodo.org/records/20121343)
- <a id="dataset-mmcdwaste"></a>[混合營建廢棄物多標籤資料 (MM-CDWaste)](https://zenodo.org/records/17874659) — 4786張高解析度、9類混合營建廢棄物影像；Zenodo檔案受限。 `類型待查核` `須申請` `images`

<a id="hazard"></a>
## 有害廢棄物、醫療廢棄物與電子廢棄物

- <a id="dataset-nbs-antibiotic-residue-demo"></a>[抗生素菌渣無害化處理與資源化利用示範工程 (Antibiotic residue clean treatment demonstration)](https://www.nbsdc.cn/general/dataDetail?id=66607259195d266d328f4e81&type=1) — 衡水示範工程單線1.65萬噸／年，環評、檢測報告及運轉臺帳；48.22 MB、27檔案，未確認連續時序。 `工程運轉報表／臺帳` `須申請` `JPG; PDF; PNG; DOCX` · [論文 / 相關來源](https://cstr.cn/16666.11.nbsdc.asCyeWY4)
- <a id="dataset-epa-rcra"></a>[美國有害廢棄物雙年度監管資料 (EPA RCRA Hazardous Waste Biennial Report)](https://rcrapublic.epa.gov/rcra-hwip/data-access/filter-datasets/details/9) — 有害廢棄物產生、處理、轉移及接收監管申報，提供歷史報告資料表。 `監管業務／行政紀錄` `資料平臺` `ZIP; CSV` · [論文 / 相關來源](https://usepa.github.io/hwip/data/downloads-help/)
- <a id="dataset-epa-emanifest"></a>[美國EPA危險廢棄物電子聯單 (US EPA hazardous waste electronic manifest)](https://rcrapublic.epa.gov/rcra-public-export/?outputType=CSV) — 真實危險廢棄物轉移聯單、運輸者、廢物明細、拒收等表；通常延遲90日公開並有例外，與雙年度報告不同。 `監管業務／行政紀錄` `資料平臺` `CSV; fixed-width ZIP` · [論文 / 相關來源](https://www.epa.gov/e-manifest/frequent-questions-about-e-manifest)
- <a id="dataset-medical-waste"></a>[醫療廢棄物RGB與立體影像 (Medical-Waste-4.0)](https://zenodo.org/records/7709001) — 醫療廢棄物初分的RGB及雙目影像，含手套、紗布、防護用品等。 `實驗室實驗` `公開資料入口` `RGB; stereo images` · [論文 / 相關來源](https://github.com/cnr-isti-silab/Medical-Waste-4.0-Dataset)
- <a id="dataset-etid"></a>[電子廢棄物識別影像集 (E-Tadweer Image Dataset (ETID))](https://data.mendeley.com/datasets/bndsgcspbx/1) — 整合公開場景電子廢棄物影像及智慧回收終端採集影像，須注意與來源資料重疊。 `混合資料` `公開資料入口` `images`
- <a id="dataset-global-ewaste"></a>[全球電子廢棄物統計 (Global E-waste Statistics Partnership)](https://globalewaste.org/) — 各國家地區電子廢棄物產生、收集及回收指標，含統計與估算。 `混合資料` `資料平臺` `data portal`
- <a id="dataset-china-covid-medical"></a>[中國城市COVID-19醫療廢棄物資料 (Chinese city-level COVID-19 medical waste dataset)](https://github.com/logiczhl/COVID-19-Medical-Waste-Dataset) — 343個城市醫療廢棄物產生量、處置能力及疫情檢測等輸入資料；含應急能力估算，非設施即時監測。 `混合資料` `公開資料入口` `XLSX` · [論文 / 相關來源](https://www.nature.com/articles/s41893-025-01550-8) · [DOI: 10.1038/s41893-025-01550-8](https://doi.org/10.1038/s41893-025-01550-8)

<a id="environment"></a>
## 環境監測與垃圾堆置識別

- <a id="dataset-aerialwaste"></a>[非法垃圾堆置遙測影像 (AerialWaste (V3))](https://zenodo.org/records/12607190) — 11700餘張航拍遙測影像，含垃圾堆置判斷、多標籤及部分定位遮罩。 `現場採樣／實測` `公開資料入口` `images; JSON; masks` · [論文 / 相關來源](https://github.com/rnt-pmi/AerialWaste)
- <a id="dataset-taco"></a>[自然場景垃圾偵測與分割 (TACO: Trash Annotations in Context)](https://github.com/pedropro/TACO) — 道路、海灘、林地等自然場景廢棄物人工標註影像及層級分類。 `現場採樣／實測` `公開資料入口` `images; annotations` · [論文 / 相關來源](https://zenodo.org/records/3587843)
- <a id="dataset-uavvaste"></a>[無人機低空垃圾識別 (UAVVaste)](https://github.com/PUTvision/UAVVaste) — 低空無人機散落垃圾影像，含偵測及分割標註。 `現場採樣／實測` `公開資料入口` `images; COCO` · [論文 / 相關來源](https://www.mdpi.com/2072-4292/13/5/965)
- <a id="dataset-la-illegal-dumping"></a>[洛杉磯非法傾倒及廢棄物清理工單 (Los Angeles abandoned waste collection activity)](https://catalog.data.gov/dataset/lasan-solid-resources-abandoned-waste-collection-activity) — 市政環衛非法傾倒、大件、電子廢棄物及金屬家電清理服務紀錄；目錄末次更新2020-11-30。 `監管業務／行政紀錄` `公開資料入口` `CSV; JSON; XML` · [論文 / 相關來源](https://data.lacity.org/d/97ra-aqza)
- <a id="dataset-taizhou-field-optical"></a>[台州固廢遙測與現場查核點位 (Taizhou field-verified solid waste inventory and optical benchmark)](https://data.mendeley.com/datasets/353mxrnnjz/1) — 278個現場查核點位；6000張來自四套既有資料的整合影像、8033標註框；原圖授權須分別查核。 `混合資料` `公開資料入口` `Images; YOLO/COCO annotations; tables`
- <a id="dataset-macroplastics"></a>[全球大型塑膠污染排放清冊 (Local-to-Global Macroplastic Pollution Inventory)](https://doi.org/10.5061/dryad.8cz8w9gxb) — 基於模型的空間化塑膠垃圾產生、清運、散落及露天燃燒排放清冊。 `模型／模擬／推算清冊` `公開資料入口` `data archive` · [論文 / 相關來源](https://www.nature.com/articles/s41586-024-07758-6) · [DOI: 10.1038/s41586-024-07758-6](https://doi.org/10.1038/s41586-024-07758-6)

<a id="lca"></a>
## 生命週期評估、物質流與碳排放

- <a id="dataset-kiln-coprocess-lca"></a>[工業窯爐協同處置都市固廢LCA (Chinese Industrial Kiln Co-Processing MSW LCA)](https://nbsdc.cn/general/dataDetail?id=67424119195d262b8b446a81&type=1) — 示範工程生產資料與文獻建構的本土化工業窯爐協同處置生命週期清冊。 `混合資料` `資料平臺` `data archive`
- <a id="dataset-oecd-plastic-flows"></a>[OECD 塑膠廢棄物流估算 (OECD Plastic Waste Estimates)](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ENV.EEI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_PW%40DF_PW&df%5Bvs%5D=1.0&lc=en) — 1990—2019年15個全球區域塑膠廢棄物及末端處置流向模型估算。 `模型／模擬／推算清冊` `資料平臺` `SDMX; CSV`
- <a id="dataset-china-city-decarbon"></a>[中國277城市固廢碳排放與轉型 (City-Specific MSW Decarbonization Pathways in China)](https://zenodo.org/records/22045578) — 2023年中國277城市分處理路徑溫室氣體排放估算與設施轉型研究。 Zenodo檔案受限。 `模型／模擬／推算清冊` `須申請` `data archive`
- <a id="dataset-food-waste-lci"></a>[美國廚餘處理生命週期清冊工具 (EPA Food Waste Management LCI Tool)](https://catalog.data.gov/dataset/food-waste-management-life-cycle-inventory-tool-v1-0-0) — 參數化Excel清冊涵蓋廚餘厭氧消化、堆肥、焚化及掩埋，非運轉時序。 `模型／模擬／推算清冊` `資料平臺` `XLSX; ZIP` · [論文 / 相關來源](https://doi.org/10.1016/j.dib.2024.111174)
- <a id="dataset-msw-lci"></a>[固廢管理製程生命週期清冊 (Life Cycle Inventories of Waste Management Processes)](https://doi.org/10.1016/j.dib.2018.05.067) — 論文附件Excel含清運、分選、回收、熱處理及回收物料清冊與假設。 `模型／模擬／推算清冊` `公開資料入口` `XLSX supplement` · [論文 / 相關來源](https://www.research-collection.ethz.ch/entities/publication/60128b57-547b-4e1b-b705-898aa3ac8bc9) · [DOI: 10.1016/j.dib.2018.05.067](https://doi.org/10.1016/j.dib.2018.05.067)
- <a id="dataset-plastic-lci"></a>[塑膠廢棄物處理生命週期清冊 (Life-Cycle Inventory for Plastic Waste Treatment)](https://doi.org/10.5281/zenodo.16728644) — 塑膠回收、焚化、掩埋、露天處置及跨境運輸的統一生命週期清冊。 `模型／模擬／推算清冊` `公開資料入口` `data archive`
- <a id="dataset-japan-wte-carbon"></a>[日本垃圾焚化碳捕捉利用路徑 (Japan MSWI Carbon Management Pathways)](https://zenodo.org/records/21830688) — 日本焚化設施13種CO2管理路徑及不同供電區域的模型資料及程式碼。 `模型／模擬／推算清冊` `公開資料入口` `data; code`

<a id="related"></a>
## 相關資源

關聯專案：[smart-water-datasets](https://github.com/ZhengyuWang42/smart-water-datasets)。
- [來源查核](docs/source-review.md)
- [機器可讀目錄 / data dictionary](docs/data-dictionary.md)
- [高品質資料集建設路徑](docs/dataset-roadmap.md)
- [關聯資源與檔案級去重查核](docs/deduplication-v0.4.0.md)

<a id="contribute"></a>
## 使用與貢獻

請透過原始來源取得資料並引用。歡迎補充有明確出處的資料集，尤其是真實工程運轉資料。詳見 [貢獻指南](CONTRIBUTING.md) 與 [更新日誌](CHANGELOG.md)。
