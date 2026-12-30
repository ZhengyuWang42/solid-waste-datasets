# Source review / 来源核查

Reviewed: 2026-12-30

The catalog indexes distinct resources, not mirrored files. Source checks use provider metadata, publication data-availability statements or official portal information; files were not downloaded or inspected. Access and license are separate. “Check upstream” means no dataset-specific license confirmed; portal terms can differ from paper or software licenses. Public entry does not guarantee unrestricted reuse.

本目录以独立发布资源为计数单位，不收录仅有论文摘要、没有可确认数据入口的项目；通过发布元数据、论文数据可用性说明或官方平台核查，尚未逐文件下载或验证。公开访问不代表开放许可，未知许可按上游要求核对。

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

| ID / source | Origin | Access | License | Related source |
| --- | --- | --- | --- | --- |
| [nyc-tonnage](https://data.cityofnewyork.us/d/ebb7-mvp5) | field | portal | check portal terms | [source](https://www.nyc.gov/site/dsny/resources/statistics/dsny-monthly-curbside-collection.page) |
| [oecd-municipal](https://www.oecd.org/en/data/indicators/municipal-waste.html) | administrative | portal | check upstream | [source](https://sdmx.oecd.org/public/rest/data/OECD.ENV.EPI,DSD_MUNW@DF_MUNW,/.A.MUNICIPAL.T?startPeriod=2015&dimensionAtObservation=AllDimensions) |
| [us-landfilled-composition](https://catalog.data.gov/dataset/landfilled-waste-composition-dataset-version-1) | administrative | public | EPA ScienceHub terms | [source](https://doi.org/10.23719/1532324) |
| [england-waste-returns](https://www.gov.uk/guidance/how-to-access-waste-management-data-for-england) | administrative | portal | check portal terms | [source](https://www.data.gov.uk/dataset/b90c23d6-3bf7-4e6d-9d7b-304dc2640c27/2025-waste-data-interrogator) |
| [what-a-waste](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) | mixed | portal | CC BY 4.0 | [source](https://www.worldbank.org/en/publication/what-a-waste) |
| [china-industrial](https://doi.org/10.6084/m9.figshare.28504682) | mixed | public | check upstream | [source](https://www.nature.com/articles/s41597-025-05608-2) |
| [nyc-composition](https://data.cityofnewyork.us/dataset/DSNY-Waste-Characterization-2023-Main-Sort-Results/bpea-2i5q) | mixed | portal | check portal terms | [source](https://www.nyc.gov/site/dsny/resources/statistics/waste-characterization-data.page) |
| [waste-properties](https://zenodo.org/records/18928774) | mixed | public | check upstream | — |
| [portugal-bins](https://zenodo.org/records/14988663) | field | public | check upstream | — |
| [ai4waste](https://github.com/AI4WASTE/Dataset) | field | public | CC BY 4.0 | [source](https://doi.org/10.3390/data11020038) |
| [streetview-waste](https://streetview-waste.di.ubi.pt/) | field | request | Data access agreement | [source](https://github.com/DiogoJPaulo/StreetView-Waste) |
| [montevideo](https://data.mendeley.com/datasets/d2pw5j592y/1) | mixed | public | check upstream | — |
| [spectralwaste](https://zenodo.org/records/10880544) | field | public | check upstream | [source](https://doi.org/10.1109/IROS58592.2024.10801797) |
| [zerowaste](https://zenodo.org/records/6412647) | field | public | check upstream | [source](https://ai.bu.edu/zerowaste/) |
| [warp](https://github.com/AIRI-Institute/WaRP) | field | public | check upstream | [source](https://doi.org/10.1016/j.engappai.2023.107542) |
| [sortwaste](https://github.com/sarainacio/SortWaste) | field | public | check upstream | [source](https://sortwaste.di.ubi.pt/) |
| [realwaste](https://doi.org/10.24432/C5SS4G) | field | public | conflicting notices; verify upstream | [source](https://github.com/sam-single/realwaste) |
| [ws2](https://zenodo.org/records/14793518) | field | public | check upstream | [source](https://arxiv.org/abs/2509.06485) |
| [trashnet](https://github.com/garythung/trashnet) | experimental | public | check upstream | — |
| [bulky](https://zenodo.org/records/14616139) | experimental | public | check upstream | — |
| [polymer-spectral](https://zenodo.org/records/14419753) | experimental | public | check upstream | — |
| [virgin-polymer](https://zenodo.org/records/18641968) | experimental | public | check upstream | — |
| [weee-rgb-mass](https://doi.org/10.48328/tudatalib-1743) | experimental | public | check upstream | [source](https://doi.org/10.1016/j.wasman.2025.114904) |
| [thermalrgbtrash](https://doi.org/10.5281/zenodo.20256622) | experimental | public | CC BY 4.0 | [source](https://doi.org/10.3390/s26165017) |
| [mixed-recyclables](https://zenodo.org/records/10972941) | unspecified | public | check upstream | — |
| [nbs-zju-dcs](https://www.nbsdc.cn/general/dataDetail?id=64edfd41bb16e0300cd4e4b9&type=1) | field | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.fufXY81O) |
| [lujiashan](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) | field | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.qdjYXIaE) |
| [lujiashan-cems](https://www.nbsdc.cn/general/dataDetail?id=69a705b2195d2650b5d799cf&type=1) | field | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.VSrwmtIo) |
| [lujiashan-digital-twin](https://www.nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799cb&type=1) | field | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.aawPDPYj) |
| [gaoantun](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) | field | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.tEsgF1TZ) |
| [gaoantun-oxygen](https://www.nbsdc.cn/general/dataDetail?id=69a705ae195d2650b5d799c5&type=1) | field | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.jYqto1Lp) |
| [gaoantun-furnace-temp](https://www.nbsdc.cn/general/dataDetail?id=69a705ad195d2650b5d799c3&type=1) | field | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.Q5UrM2YD) |
| [gaoantun-co2](https://www.nbsdc.cn/general/dataDetail?id=69a705af195d2650b5d799c7&type=1) | field | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.dIc2SihY) |
| [ganzhou-cems](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd0bb16e07b0603a824&type=1) | field | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.NBWb3KR1) |
| [cfb-commissioning](https://www.nbsdc.cn/general/dataDetail?id=64edc8fbbb16e07753c357ad&type=1) | field | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.45eFvMkg) |
| [sanhe-jiaxing-operation](https://www.nbsdc.cn/general/dataDetail?id=66606fd0195d266d328f4395&type=1) | field | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.yyT4RjaG) |
| [china-wte-cems](https://xxgk.envsc.cn/) | administrative | portal | check portal terms | [source](https://ljgk.envsc.cn/index.html) |
| [taiwan-wte-monthly](https://data.gov.tw/dataset/6366) | administrative | portal | Open Government Data License 1.0 | [source](https://data.gov.tw/dataset/123651) |
| [taiwan-wte-emissions](https://data.gov.tw/dataset/6368) | administrative | portal | Open Government Data License 1.0 | [source](https://data.gov.tw/en/datasets/76757) |
| [vancouver-wte-cems](https://metrovancouver.org/services/solid-waste/reports-and-operational-certificate) | administrative | portal | check upstream | [source](https://metrovancouver.org/services/solid-waste/continuous-environmental-monitoring-data) |
| [beddington-wte-cems](https://www.beddingtonerf.info/emissions-archive.html) | administrative | portal | check upstream | — |
| [dublin-wte-cems](https://dublinwastetoenergy.ie/emissions-data/) | administrative | portal | operator terms; provisional data not for publication | — |
| [hazwaste-dioxin](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) | experimental | portal | check portal terms | — |
| [toner-sludge](https://zenodo.org/records/19817367) | experimental | public | check upstream | — |
| [grate-cocombustion](https://www.nbsdc.cn/general/dataDetail?id=64ef2dd2bb16e07b0603a834&type=1) | experimental | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.dhMrh2kg) |
| [wujiang-performance](https://www.nbsdc.cn/general/dataDetail?id=64edc8e1bb16e07753c356e4&type=1) | experimental | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.LT7ziVCk) |
| [source-sorted-cocombustion](https://www.nbsdc.cn/general/dataDetail?id=66606fd7195d266d328f43b5&type=1) | experimental | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.MbhYTiZ2) |
| [jiaxing-acid-gas](https://www.nbsdc.cn/general/dataDetail?id=66606fca195d266d328f437e&type=1) | experimental | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.Arz7mnwl) |
| [china-flue-gas-online](https://www.nbsdc.cn/general/dataDetail?id=64edfcd6bb16e0300cd4e128&type=1) | mixed | portal | CC0 1.0 (publisher metadata) | [source](https://cstr.cn/16666.11.nbsdc.d0QgCRXt) |
| [china-wte-inventory](https://doi.org/10.6084/m9.figshare.30119083) | mixed | public | check upstream | [source](https://www.nature.com/articles/s43247-025-02859-0) |
| [china-wte-efficiency](https://doi.org/10.6084/m9.figshare.30801542) | derived | public | check upstream | [source](https://www.nature.com/articles/s41467-026-69897-w) |
| [farm-biogas](https://data.mendeley.com/datasets/gk3f363sfg/1) | field | public | CC BY 4.0 | — |
| [muscatine-codigestion](https://doi.org/10.25820/data.006715) | field | public | check upstream | [source](https://doi.org/10.1021/acsestengg.3c00435) |
| [kalbro](https://zenodo.org/records/21079219) | experimental | public | check upstream | — |
| [agro-ad](https://zenodo.org/records/15691684) | experimental | public | check upstream | [source](https://doi.org/10.1016/j.wmb.2025.100201) |
| [yeast-ad](https://zenodo.org/records/3461520) | experimental | public | check upstream | — |
| [compost-manure](https://zenodo.org/records/4763775) | experimental | public | check upstream | — |
| [northsea-compost](https://zenodo.org/records/17660929) | experimental | public | check upstream | — |
| [bioplastic-compost](https://zenodo.org/records/4058568) | experimental | public | check upstream | — |
| [france-industrial-compost](https://entrepot.recherche.data.gouv.fr/dataverse/full_scale_composting) | experimental | public | Etalab Open Licence 2.0 | [source](https://doi.org/10.1016/j.biortech.2024.130670) |
| [ad-emission](https://zenodo.org/records/14165793) | mixed | public | check upstream | — |
| [etlf-leachate](https://catalog.data.gov/dataset/dataset-of-leachate-parameters-from-an-elevated-temperature-landfill) | field | public | EPA ScienceHub terms | [source](https://doi.org/10.1016/j.wasman.2023.10.001) |
| [pfas-primary-secondary-leachate](https://catalog.data.gov/dataset/pfas-in-primary-and-secondary-leachate) | field | public | EPA ScienceHub terms | [source](https://doi.org/10.1016/j.jhazmat.2025.138705) |
| [pfas-landfill-liquids](https://catalog.data.gov/dataset/gas-condensate-and-aqueous-liquids-data) | field | public | EPA ScienceHub terms | [source](https://doi.org/10.1016/j.chemosphere.2023.137903) |
| [epa-lmop](https://www.epa.gov/lmop/landfill-technical-data) | administrative | portal | check portal terms | — |
| [ohio-leachate](https://data.mendeley.com/datasets/rmn843c3bk/4) | administrative | public | check upstream | [source](https://www.sciencedirect.com/science/article/pii/S2352340923000793) |
| [etlf-gas](https://catalog.data.gov/dataset/elevated-temperature-landfill-gas-characteristics) | administrative | public | EPA ScienceHub terms | [source](https://doi.org/10.23719/1527938) |
| [leachate-sbr](https://data.mendeley.com/datasets/269yr8p4ch/2) | experimental | public | CC BY 4.0 | [source](https://doi.org/10.1016/j.jwpe.2024.106895) |
| [leachate-ammonia](https://data.mendeley.com/datasets/nr56kpzz4s/1) | mixed | public | CC BY 4.0 | — |
| [us-landfill-methane](https://zenodo.org/records/10642570) | derived | public | check upstream | [source](https://catalog.data.gov/dataset/dataset-for-science-2024-publication) |
| [global-hsi-methane](https://zenodo.org/records/13643544) | derived | public | check upstream | [source](https://doi.org/10.1021/acs.est.4c14196) |
| [ghgsat-landfill](https://zenodo.org/records/16641834) | derived | public | check upstream | [source](https://www.nature.com/articles/s41586-025-09683-8) |
| [china-landfill-mining](https://zenodo.org/records/17068980) | derived | public | check upstream | — |
| [leachate-isotopes](https://data.mendeley.com/datasets/bmf3snst4p/1) | derived | public | CC BY 4.0 | — |
| [plastic-pyrolysis](https://data.mendeley.com/datasets/zjkmpf5hfz/3) | experimental | public | check upstream | — |
| [co-hydropyrolysis](https://data.mendeley.com/datasets/6xb48vg9rb/1) | experimental | public | check upstream | — |
| [battery-blackmass](https://zenodo.org/records/14918160) | experimental | public | check upstream | — |
| [recycled-cells](https://zenodo.org/records/14878726) | experimental | public | check upstream | — |
| [sludge-pyrolysis](https://data.mendeley.com/datasets/r4tb4nbsbc/1) | experimental | public | check upstream | — |
| [pet-mfa](https://catalog.data.gov/dataset/recycling-of-plastics-in-the-united-states-data-for-pet-flows-for-material-flow-analysis-a) | derived | portal | check portal terms | — |
| [copyrolysis-condensation](https://data.mendeley.com/datasets/46935ny6vz/2) | derived | public | check upstream | — |
| [neodymium-flows](https://zenodo.org/records/8370118) | model | public | check upstream | — |
| [zurich-ash-monitoring](https://doi.org/10.1016/j.dib.2020.106261) | field | public | check upstream | [source](https://doi.org/10.1016/j.wasman.2020.07.038) |
| [poland-fly-ash](https://github.com/MonikaChu/CriticalElementsFlyAshMSWI_SouthernPoland) | field | public | check upstream | [source](https://doi.org/10.3390/pr14193061) |
| [taiwan-bottom-ash](https://data.moenv.gov.tw/en/dataset/detail/FAC_S_07) | administrative | portal | Open Government Data License | — |
| [taiwan-flyash-stabilized](https://data.gov.tw/dataset/88283) | administrative | portal | Open Government Data License 1.0 | — |
| [global-tailings](https://tailing.grida.no/) | administrative | portal | check portal terms | [source](https://tailing.grida.no/about) |
| [mswi-ash-epma](https://data.mendeley.com/datasets/8prbtpdstm/1) | experimental | public | check upstream | [source](https://doi.org/10.1016/j.hazadv.2026.101134) |
| [bottom-ash-soil](https://data.mendeley.com/datasets/gkc753r7xm/1) | experimental | public | check upstream | — |
| [coal-biomass-ash](https://zenodo.org/records/20034038) | experimental | public | check upstream | — |
| [low-clinker-cement](https://zenodo.org/records/18758773) | experimental | public | check upstream | — |
| [china-bottom-ash-ctgan](https://github.com/JiayueZZZ1016/BA-CTGAN-ML) | mixed | public | check upstream | — |
| [flyash-dioxin](https://data.mendeley.com/datasets/btdthtxhp2/1) | derived | public | check upstream | — |
| [futuram-ash-slag-sludge](https://doi.org/10.5281/zenodo.20340605) | derived | public | check upstream | [source](https://www.sciencedirect.com/science/article/pii/S2352340926009613) |
| [beijing-cwd-landfills](https://zenodo.org/records/10686118) | field | public | check upstream | [source](https://doi.org/10.1038/s41597-024-03240-0) |
| [codd](https://data.mendeley.com/datasets/wds85kt64j/3) | experimental | public | check upstream | [source](https://doi.org/10.1016/j.wasman.2024.02.017) |
| [recycled-concrete](https://data.mendeley.com/datasets/5wkxzmzwnz/2) | experimental | public | check upstream | — |
| [cdw-tracking](https://zenodo.org/records/17447590) | experimental | public | check upstream | — |
| [cdw-stock-flow](https://zenodo.org/records/20592828) | model | public | check upstream | [source](https://zenodo.org/records/20121343) |
| [mmcdwaste](https://zenodo.org/records/17874659) | unspecified | request | restricted; check upstream | — |
| [epa-rcra](https://rcrapublic.epa.gov/rcra-hwip/data-access/filter-datasets/details/9) | administrative | portal | check portal terms | [source](https://usepa.github.io/hwip/data/downloads-help/) |
| [medical-waste](https://zenodo.org/records/7709001) | experimental | public | check upstream | [source](https://github.com/cnr-isti-silab/Medical-Waste-4.0-Dataset) |
| [etid](https://data.mendeley.com/datasets/bndsgcspbx/1) | mixed | public | check upstream | — |
| [global-ewaste](https://globalewaste.org/) | mixed | portal | check portal terms | — |
| [china-covid-medical](https://github.com/logiczhl/COVID-19-Medical-Waste-Dataset) | mixed | public | check upstream | [source](https://www.nature.com/articles/s41893-025-01550-8) |
| [aerialwaste](https://zenodo.org/records/12607190) | field | public | CC BY-NC-ND 4.0; imagery terms | [source](https://github.com/rnt-pmi/AerialWaste) |
| [taco](https://github.com/pedropro/TACO) | field | public | check upstream | [source](https://zenodo.org/records/3587843) |
| [uavvaste](https://github.com/PUTvision/UAVVaste) | field | public | check upstream | [source](https://www.mdpi.com/2072-4292/13/5/965) |
| [macroplastics](https://doi.org/10.5061/dryad.8cz8w9gxb) | derived | public | check upstream | [source](https://www.nature.com/articles/s41586-024-07758-6) |
| [kiln-coprocess-lca](https://nbsdc.cn/general/dataDetail?id=67424119195d262b8b446a81&type=1) | mixed | portal | check portal terms | — |
| [oecd-plastic-flows](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ENV.EEI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_PW%40DF_PW&df%5Bvs%5D=1.0&lc=en) | derived | portal | check portal terms | — |
| [china-city-decarbon](https://zenodo.org/records/22045578) | derived | request | restricted; check upstream | — |
| [food-waste-lci](https://catalog.data.gov/dataset/food-waste-management-life-cycle-inventory-tool-v1-0-0) | model | portal | check portal terms | [source](https://doi.org/10.1016/j.dib.2024.111174) |
| [msw-lci](https://doi.org/10.1016/j.dib.2018.05.067) | model | public | check upstream | [source](https://www.research-collection.ethz.ch/entities/publication/60128b57-547b-4e1b-b705-898aa3ac8bc9) |
| [plastic-lci](https://doi.org/10.5281/zenodo.16728644) | model | public | CC BY 4.0 | — |
| [japan-wte-carbon](https://zenodo.org/records/21830688) | model | public | check upstream | — |
