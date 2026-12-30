# Solid Waste Datasets

![Catalog](https://img.shields.io/badge/catalog-76%20entries-blue)

**Language**: **English** | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

[CSV](data/datasets.csv) | [JSON](data/datasets.json) | [Contributing](CONTRIBUTING.md) | [Source review](docs/source-review.md)

A curated index of research datasets and public data resources for solid waste management, resource recovery and AI, from collection and sorting to treatment, recycling and environmental assessment.

**Updated: 2026-12-30 · 76 resources · 12 technical categories · 25 business scenarios.**

## Contents

- [Find data by task](#quick-start)
- [Waste generation, composition & inventories](#stats) (6)
- [Collection, transport & sanitation](#collection) (3)
- [Waste identification & intelligent sorting](#sorting) (10)
- [Incineration & waste-to-energy](#wte) (7)
- [Organic waste, digestion & composting](#organic) (8)
- [Landfills, leachate & landfill mining](#landfill) (9)
- [Material recovery & recycling processes](#recycling) (8)
- [Ash, slag & industrial solid residues](#residue) (5)
- [Construction & demolition waste](#construction) (5)
- [Hazardous, medical & electronic waste](#hazard) (4)
- [Environmental monitoring & litter detection](#environment) (4)
- [Life-cycle assessment, material flow & carbon](#lca) (7)
- [Related resources](#related)
- [Use and contribute](#contribute)

<a id="data-types"></a>
## Data types and access

- **Data origin**: Field measurement / Official reporting / Lab/pilot experiment / Mixed sources / Derived/compiled / Model/inventory / Unconfirmed origin.
- **Access**: Public data entry / Data portal / Request required.
- **License / Format**: [CSV](data/datasets.csv) / [JSON](data/datasets.json). Restricted files require permission from the provider.

<a id="quick-start"></a>
## Find data by task

Choose from five business areas. Each resource is counted once in the technical index; cross-scenario recommendations do not increase the total.
[Find data by task (JSON)](data/business_scenarios.json)

### Source & collection

| Business scenario | Recommended datasets |
| --- | --- |
| Waste generation forecasting & planning | [DSNY Monthly Tonnage Data](https://data.cityofnewyork.us/d/ebb7-mvp5) · [What a Waste Global Database (3.0)](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) · [OECD Municipal Waste Generation and Treatment](https://www.oecd.org/en/data/indicators/municipal-waste.html) · [China Industrial Solid Waste Inventory (1990–2022)](https://doi.org/10.6084/m9.figshare.28504682) |
| Composition & calorific-property analysis | [DSNY Waste Characterization 2023 – Main Sort](https://data.cityofnewyork.us/dataset/DSNY-Waste-Characterization-2023-Main-Sort-Results/bpea-2i5q) · [Waste Characterization and Stochastic Analysis](https://zenodo.org/records/18928774) · [What a Waste Global Database (3.0)](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) |
| Bin fill level & collection demand | [Ultra Sound Garbage Bin Sensor Reading Records](https://zenodo.org/records/14988663) · [SmartWaste MVD – Waste Management Routing Example](https://data.mendeley.com/datasets/d2pw5j592y/1) |
| Vehicle routing & collection event recognition | [Annotated IoT Dataset of Waste Collection Events](https://github.com/AI4WASTE/Dataset) · [SmartWaste MVD – Waste Management Routing Example](https://data.mendeley.com/datasets/d2pw5j592y/1) |
| Industrial conveyor detection & segmentation | [ZeroWaste](https://zenodo.org/records/6412647) · [WaRP](https://github.com/AIRI-Institute/WaRP) · [SortWaste](https://github.com/sarainacio/SortWaste) · [SpectralWaste](https://zenodo.org/records/10880544) · [Images of Mixed-Type Recyclable Waste](https://zenodo.org/records/10972941) |
| Waste classification & spectral material identification | [SpectralWaste](https://zenodo.org/records/10880544) · [RealWaste](https://doi.org/10.24432/C5SS4G) · [TrashNet](https://github.com/garythung/trashnet) · [Bulky Waste Classification From a Distance](https://zenodo.org/records/14616139) · [NIR/SWIR Spectral Library of Plastic-Substrate Mixtures](https://zenodo.org/records/14419753) · [VIS-NIR Hyperspectral Images of Virgin Polymer Plates](https://zenodo.org/records/18641968) |

### Treatment & disposal

| Business scenario | Recommended datasets |
| --- | --- |
| Incinerator process modeling & control | [Beijing Lujiashan MSWI Process Dataset](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) · [Beijing Gao'antun MSWI CO Modeling Dataset](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) · [Fluidised Bed Combustion of Toner Powder with Sewage Sludge](https://zenodo.org/records/19817367) |
| Flue gas & dioxin analysis | [Beijing Gao'antun MSWI CO Modeling Dataset](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) · [China MSWI Automatic Monitoring Disclosure](https://xxgk.envsc.cn/) · [Pilot Rotary Kiln Hazardous Waste Dioxin Dataset](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) · [Fluidised Bed Combustion of Toner Powder with Sewage Sludge](https://zenodo.org/records/19817367) |
| Waste-to-energy efficiency & fleet benchmarking | [Beijing Lujiashan MSWI Process Dataset](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) · [China Sustainable Waste Incineration Inventory](https://doi.org/10.6084/m9.figshare.30119083) · [Efficiency Hierarchy of Waste Incineration in China – Source Data](https://doi.org/10.6084/m9.figshare.30801542) |
| Anaerobic digestion & biogas prediction | [Process Monitoring and Weather Data on Farm-Scale Biogas Digesters](https://data.mendeley.com/datasets/gk3f363sfg/1) · [KALBRO Biodegradable Waste Recovery Dataset](https://zenodo.org/records/21079219) · [Pilot-Scale Anaerobic Digestion of On-Farm Agro-Residues](https://zenodo.org/records/15691684) · [Biogas Production from Concentrated Yeast Biomass](https://zenodo.org/records/3461520) |
| Composting process & product quality | [Biochar-Poultry Manure Compost](https://zenodo.org/records/4763775) · [North Sea Region Compost Dataset](https://zenodo.org/records/17660929) · [Bioplastic Compost Data](https://zenodo.org/records/4058568) |
| Leachate volume, treatment & leakage | [Ohio MSW Landfill Leachate Volumes and Surface Areas](https://data.mendeley.com/datasets/rmn843c3bk/3) · [Long-Term Pilot SBR Nitrification of Landfill Leachate (V2)](https://data.mendeley.com/datasets/269yr8p4ch/2) · [Stable Isotopes for Localizing Landfill Leachate Leaks](https://data.mendeley.com/datasets/bmf3snst4p/1) · [Integrated Two-Stage Stripping for Ammonia Recovery from Landfill Leachate](https://data.mendeley.com/datasets/nr56kpzz4s/1) |
| Landfill gas & methane monitoring | [EPA LMOP Landfill Technical Data](https://www.epa.gov/lmop/landfill-technical-data) · [Quantifying Methane Emissions from United States Landfills](https://zenodo.org/records/10642570) · [Global Identification of Solid Waste Methane Super Emitters](https://zenodo.org/records/13643544) · [GHGSat Global Landfill Plume Dataset](https://zenodo.org/records/16641834) |
| Landfill mining & regional assessment | [Strategic Landfill Mining in China – Research Data](https://zenodo.org/records/17068980) · [EPA LMOP Landfill Technical Data](https://www.epa.gov/lmop/landfill-technical-data) |

### Resource recovery

| Business scenario | Recommended datasets |
| --- | --- |
| Plastic recycling & material flows | [US PET Recycling Material Flows and MRF Calculations](https://catalog.data.gov/dataset/recycling-of-plastics-in-the-united-states-data-for-pet-flows-for-material-flow-analysis-a) · [OECD Plastic Waste Estimates](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ENV.EEI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_PW%40DF_PW&df%5Bvs%5D=1.0&lc=en) · [Life-Cycle Inventory for Plastic Waste Treatment](https://doi.org/10.5281/zenodo.16728644) |
| Pyrolysis yield, kinetics & optimization | [Optimization of Pyrolysis Processes for Mixed Plastic Waste (V3)](https://data.mendeley.com/datasets/zjkmpf5hfz/3) · [Chilean Oak and Polyethylene Co-Hydropyrolysis](https://data.mendeley.com/datasets/6xb48vg9rb/1) · [Bio-Oil Yield from Biomass and Plastic Co-Pyrolysis (V2)](https://data.mendeley.com/datasets/46935ny6vz/2) · [Sewage Sludge Pyrolysis Kinetics and Biofuel Data](https://data.mendeley.com/datasets/r4tb4nbsbc/1) |
| Waste batteries & critical resource recovery | [NMC Black Mass Characterization](https://zenodo.org/records/14918160) · [CERBEA 18650 Recycled Cell Characterization](https://zenodo.org/records/14878726) · [Neodymium Life Cycle and Material Flow Assumptions](https://zenodo.org/records/8370118) |
| Ash characterization & contaminant control | [MSWI Bottom Ash EPMA and XRD Data](https://data.mendeley.com/datasets/8prbtpdstm/1) · [Fly Ash Dioxin Thermal Treatment ML Dataset](https://data.mendeley.com/datasets/btdthtxhp2/1) · [Fly and Bottom Ash from Biomass and Coal](https://zenodo.org/records/20034038) |
| Recycled building materials & performance | [MSWI Bottom Ash Premixed Fluidized Solidified Soil](https://data.mendeley.com/datasets/gkc753r7xm/1) · [Low-Clinker Ternary Cementitious Systems with Fly Ash and Slag](https://zenodo.org/records/18758773) · [Experimental Recycled Aggregate Concrete Dataset (V2)](https://data.mendeley.com/datasets/5wkxzmzwnz/2) · [Fly and Bottom Ash from Biomass and Coal](https://zenodo.org/records/20034038) |
| Construction waste sorting & material recovery | [Construction and Demolition Waste Object Detection Dataset (CODD V3)](https://data.mendeley.com/datasets/wds85kt64j/3) · [Construction and Demolition Waste Dynamic Tracking Dataset](https://zenodo.org/records/17447590) · [FutuRaM Construction and Demolition Waste Stock and Flow](https://zenodo.org/records/20592828) · [MM-CDWaste](https://zenodo.org/records/17874659) (Request required) |

### Environment & management

| Business scenario | Recommended datasets |
| --- | --- |
| Hazardous waste oversight & tracking | [EPA RCRA Hazardous Waste Biennial Report](https://rcrapublic.epa.gov/rcra-hwip/data-access/filter-datasets/details/9) · [Pilot Rotary Kiln Hazardous Waste Dioxin Dataset](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) |
| Medical & e-waste recognition | [Medical-Waste-4.0](https://zenodo.org/records/7709001) · [E-Tadweer Image Dataset (ETID)](https://data.mendeley.com/datasets/bndsgcspbx/1) · [Global E-waste Statistics Partnership](https://globalewaste.org/) |
| Illegal dumping & litter detection | [AerialWaste (V3)](https://zenodo.org/records/12607190) · [TACO: Trash Annotations in Context](https://github.com/pedropro/TACO) · [UAVVaste](https://github.com/PUTvision/UAVVaste) · [Local-to-Global Macroplastic Pollution Inventory](https://doi.org/10.5061/dryad.8cz8w9gxb) |

### Life cycle & systems assessment

| Business scenario | Recommended datasets |
| --- | --- |
| Life-cycle inventory & environmental comparison | [Chinese Industrial Kiln Co-Processing MSW LCA](https://nbsdc.cn/general/dataDetail?id=67424119195d262b8b446a81&type=1) · [Life Cycle Inventories of Waste Management Processes](https://doi.org/10.1016/j.dib.2018.05.067) · [EPA Food Waste Management LCI Tool](https://catalog.data.gov/dataset/food-waste-management-life-cycle-inventory-tool-v1-0-0) · [Life-Cycle Inventory for Plastic Waste Treatment](https://doi.org/10.5281/zenodo.16728644) |
| Carbon inventory & decarbonization | [Whole-Site Methane Emissions from Anaerobic Digestion Plants](https://zenodo.org/records/14165793) · [City-Specific MSW Decarbonization Pathways in China](https://zenodo.org/records/22045578) (Request required) · [Japan MSWI Carbon Management Pathways](https://zenodo.org/records/21830688) · [Efficiency Hierarchy of Waste Incineration in China – Source Data](https://doi.org/10.6084/m9.figshare.30801542) |

<a id="stats"></a>
## Waste generation, composition & inventories

- <a id="dataset-nyc-tonnage"></a>[DSNY Monthly Tonnage Data](https://data.cityofnewyork.us/d/ebb7-mvp5) — Monthly residential and institutional collection tonnage from municipal weigh records. `Field measurement` `Data portal` `CSV; API` · [Related study / source](https://www.nyc.gov/site/dsny/resources/statistics/dsny-monthly-curbside-collection.page)
- <a id="dataset-oecd-municipal"></a>[OECD Municipal Waste Generation and Treatment](https://www.oecd.org/en/data/indicators/municipal-waste.html) — Annual municipal waste generation and treatment statistics with SDMX access. `Official reporting` `Data portal` `SDMX; CSV` · [Related study / source](https://sdmx.oecd.org/public/rest/data/OECD.ENV.EPI,DSD_MUNW@DF_MUNW,/.A.MUNICIPAL.T?startPeriod=2015&dimensionAtObservation=AllDimensions)
- <a id="dataset-what-a-waste"></a>[What a Waste Global Database (3.0)](https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database) — Country and city waste generation, composition, collection and treatment statistics, including estimates and projections. `Mixed sources` `Data portal` `XLSX; API` · [Related study / source](https://www.worldbank.org/en/publication/what-a-waste)
- <a id="dataset-china-industrial"></a>[China Industrial Solid Waste Inventory (1990–2022)](https://doi.org/10.6084/m9.figshare.28504682) — City-level original and ML-completed industrial waste data, including six major waste types in 2022. `Mixed sources` `Public data entry` `XLSX` · [Related study / source](https://www.nature.com/articles/s41597-025-05608-2)
- <a id="dataset-nyc-composition"></a>[DSNY Waste Characterization 2023 – Main Sort](https://data.cityofnewyork.us/dataset/DSNY-Waste-Characterization-2023-Main-Sort-Results/bpea-2i5q) — Sorting study of residential, school, public-housing and street-bin waste; amounts extrapolated from composition. `Mixed sources` `Data portal` `CSV; API` · [Related study / source](https://www.nyc.gov/site/dsny/resources/statistics/waste-characterization-data.page)
- <a id="dataset-waste-properties"></a>[Waste Characterization and Stochastic Analysis](https://zenodo.org/records/18928774) — Literature-derived material properties and statistical distributions for municipal waste; separates observations from probabilistic sampling. `Mixed sources` `Public data entry` `data archive`

<a id="collection"></a>
## Collection, transport & sanitation

- <a id="dataset-portugal-bins"></a>[Ultra Sound Garbage Bin Sensor Reading Records](https://zenodo.org/records/14988663) — 2021–2024 municipal container fill readings, collection timestamps, capacity, waste type and location; raw and corrected CSV files. `Field measurement` `Public data entry` `CSV; ZIP`
- <a id="dataset-ai4waste"></a>[Annotated IoT Dataset of Waste Collection Events](https://github.com/AI4WASTE/Dataset) — Truck GPS, velocity, radar, lift-arm acceleration and RFID; manually reviewed collection labels and a video-validated subset. `Field measurement` `Public data entry` `sensor time series; labels` · [Related study / source](https://doi.org/10.3390/data11020038)
- <a id="dataset-montevideo"></a>[SmartWaste MVD – Waste Management Routing Example](https://data.mendeley.com/datasets/d2pw5j592y/1) — Real locations of 10,937 bins in 134 circuits, route matrices and simulated fill levels; not real fill telemetry. Version pinned; consult upstream versions. `Mixed sources` `Public data entry` `data; code`

<a id="sorting"></a>
## Waste identification & intelligent sorting

- <a id="dataset-spectralwaste"></a>[SpectralWaste](https://zenodo.org/records/10880544) — Synchronized RGB and 224-band 900–1700 nm hyperspectral imagery from a prototype conveyor setup in a plastics/cartons/cans recycling facility. `Field measurement` `Public data entry` `RGB; HSI; masks` · [Related study / source](https://doi.org/10.1109/IROS58592.2024.10801797)
- <a id="dataset-zerowaste"></a>[ZeroWaste](https://zenodo.org/records/6412647) — Real materials recovery facility belt images with segmentation annotations and unlabeled frames; inspect the deposit for included subsets. `Field measurement` `Public data entry` `images; masks` · [Related study / source](https://ai.bu.edu/zerowaste/)
- <a id="dataset-warp"></a>[WaRP](https://github.com/AIRI-Institute/WaRP) — 28 recyclable categories with detection, classification and segmentation subsets from industrial sorting images. `Field measurement` `Public data entry` `images; boxes; masks` · [Related study / source](https://doi.org/10.1016/j.engappai.2023.107542)
- <a id="dataset-sortwaste"></a>[SortWaste](https://github.com/sarainacio/SortWaste) — Top-down industrial conveyor images with dense bounding boxes for cluttered, overlapping and deformed recyclables. `Field measurement` `Public data entry` `images; boxes` · [Related study / source](https://sortwaste.di.ubi.pt/)
- <a id="dataset-realwaste"></a>[RealWaste](https://doi.org/10.24432/C5SS4G) — 4,752 images of nine waste material classes collected in a landfill environment; UCI and author repository display differing license notices. `Field measurement` `Public data entry` `images` · [Related study / source](https://github.com/sam-single/realwaste)
- <a id="dataset-trashnet"></a>[TrashNet](https://github.com/garythung/trashnet) — 2,527 single-object images in six classes on a white background; not industrial belt data. `Lab/pilot experiment` `Public data entry` `images`
- <a id="dataset-bulky"></a>[Bulky Waste Classification From a Distance](https://zenodo.org/records/14616139) — Laboratory multispectral data for classifying bulky waste material. `Lab/pilot experiment` `Public data entry` `multispectral data`
- <a id="dataset-polymer-spectral"></a>[NIR/SWIR Spectral Library of Plastic-Substrate Mixtures](https://zenodo.org/records/14419753) — Reflectance and absorbance spectra of polymer-substrate mixtures, including PE, PET, PLA, PP, PVC and SBR. `Lab/pilot experiment` `Public data entry` `CSV; ENVI`
- <a id="dataset-virgin-polymer"></a>[VIS-NIR Hyperspectral Images of Virgin Polymer Plates](https://zenodo.org/records/18641968) — Raw and fused VIS/NIR images of 24 virgin polymer samples; reference material rather than actual waste. `Lab/pilot experiment` `Public data entry` `HSI`
- <a id="dataset-mixed-recyclables"></a>[Images of Mixed-Type Recyclable Waste](https://zenodo.org/records/10972941) — RECLAIM project RGB belt images of multiple recyclables, including PET, HDPE and aluminium; verify acquisition setting. `Unconfirmed origin` `Public data entry` `images`

<a id="wte"></a>
## Incineration & waste-to-energy

- <a id="dataset-lujiashan"></a>[Beijing Lujiashan MSWI Process Dataset](https://nbsdc.cn/general/dataDetail?id=69a705b1195d2650b5d799cd&type=1) — 5,761 measurements at 60-second spacing, 20 variables including furnace temperature, steam flow, oxygen and primary air. `Field measurement` `Data portal` `XLSX` · [Related study / source](https://cstr.cn/16666.11.nbsdc.qdjYXIaE)
- <a id="dataset-gaoantun"></a>[Beijing Gao'antun MSWI CO Modeling Dataset](https://nbsdc.cn/general/dataDetail?id=69a705b0195d2650b5d799c9&type=1) — Plant DCS measurements originally sampled every second, released after five-minute averaging and outlier removal; CO and process variables. `Field measurement` `Data portal` `time series`
- <a id="dataset-china-wte-cems"></a>[China MSWI Automatic Monitoring Disclosure](https://xxgk.envsc.cn/) — Public daily averages of five flue-gas pollutants, furnace-temperature curves and data flags; no claim of bulk DCS download. `Official reporting` `Data portal` `web portal` · [Related study / source](https://ljgk.envsc.cn/index.html)
- <a id="dataset-hazwaste-dioxin"></a>[Pilot Rotary Kiln Hazardous Waste Dioxin Dataset](https://www.nbsdc.cn/general/dataDetail?id=6693f1af195d2603bb01e286&type=1) — Pilot-scale hazardous waste rotary-kiln measurements of dioxin formation and suppression for varying feeds. `Lab/pilot experiment` `Data portal` `experimental data`
- <a id="dataset-toner-sludge"></a>[Fluidised Bed Combustion of Toner Powder with Sewage Sludge](https://zenodo.org/records/19817367) — Flue-gas composition time series at 10-second intervals for 40 minutes during a fluidized-bed combustion trial. `Lab/pilot experiment` `Public data entry` `time series`
- <a id="dataset-china-wte-inventory"></a>[China Sustainable Waste Incineration Inventory](https://doi.org/10.6084/m9.figshare.30119083) — Facility geospatial and operational inventories (2002–2022) supporting pollutant control and by-product recovery analysis. `Mixed sources` `Public data entry` `data archive` · [Related study / source](https://www.nature.com/articles/s43247-025-02859-0)
- <a id="dataset-china-wte-efficiency"></a>[Efficiency Hierarchy of Waste Incineration in China – Source Data](https://doi.org/10.6084/m9.figshare.30801542) — Figure source data and analysis code for nationwide energy and pollutant assessment; raw monitoring portal indexed separately. `Derived/compiled` `Public data entry` `source data; code` · [Related study / source](https://www.nature.com/articles/s41467-026-69897-w)

<a id="organic"></a>
## Organic waste, digestion & composting

- <a id="dataset-farm-biogas"></a>[Process Monitoring and Weather Data on Farm-Scale Biogas Digesters](https://data.mendeley.com/datasets/gk3f363sfg/1) — Digester process parameters including temperature, pH, HRT, biogas rate, methane content and solids reduction, with weather data. `Field measurement` `Public data entry` `ZIP`
- <a id="dataset-kalbro"></a>[KALBRO Biodegradable Waste Recovery Dataset](https://zenodo.org/records/21079219) — Food waste/sludge batch, lab and pilot co-digestion, BMP, composition, microbial analysis and LCA data. `Lab/pilot experiment` `Public data entry` `data archive`
- <a id="dataset-agro-ad"></a>[Pilot-Scale Anaerobic Digestion of On-Farm Agro-Residues](https://zenodo.org/records/15691684) — Pilot-scale digester observations for thermophilic post-digestion and digestate quality. `Lab/pilot experiment` `Public data entry` `XLSX` · [Related study / source](https://doi.org/10.1016/j.wmb.2025.100201)
- <a id="dataset-yeast-ad"></a>[Biogas Production from Concentrated Yeast Biomass](https://zenodo.org/records/3461520) — 2018–2019 experimental digesting of concentrated yeast biomass under mesophilic and thermophilic conditions. `Lab/pilot experiment` `Public data entry` `XLSX`
- <a id="dataset-compost-manure"></a>[Biochar-Poultry Manure Compost](https://zenodo.org/records/4763775) — Composting temperature probes and nutrient analyses of feedstocks, mixes and final compost. `Lab/pilot experiment` `Public data entry` `CSV; XLSX`
- <a id="dataset-northsea-compost"></a>[North Sea Region Compost Dataset](https://zenodo.org/records/17660929) — 67 measured physical, chemical and biological characteristics of 119 composts. `Lab/pilot experiment` `Public data entry` `tabular`
- <a id="dataset-bioplastic-compost"></a>[Bioplastic Compost Data](https://zenodo.org/records/4058568) — Citizen-science observations of four composters with temperature and visual/smell records. `Lab/pilot experiment` `Public data entry` `spreadsheet`
- <a id="dataset-ad-emission"></a>[Whole-Site Methane Emissions from Anaerobic Digestion Plants](https://zenodo.org/records/14165793) — Primary and secondary data supporting facility methane emission factors by plant configuration. `Mixed sources` `Public data entry` `tabular`

<a id="landfill"></a>
## Landfills, leachate & landfill mining

- <a id="dataset-epa-lmop"></a>[EPA LMOP Landfill Technical Data](https://www.epa.gov/lmop/landfill-technical-data) — More than 2,600 US municipal landfills with status, capacity, waste in place, gas collection and energy projects. `Official reporting` `Data portal` `XLSX`
- <a id="dataset-ohio-leachate"></a>[Ohio MSW Landfill Leachate Volumes and Surface Areas](https://data.mendeley.com/datasets/rmn843c3bk/3) — Monthly leachate volumes, landfill IDs, areas and management methods in Ohio. Version pinned; consult upstream versions. `Official reporting` `Public data entry` `CSV` · [Related study / source](https://www.sciencedirect.com/science/article/pii/S2352340923000793)
- <a id="dataset-leachate-sbr"></a>[Long-Term Pilot SBR Nitrification of Landfill Leachate (V2)](https://data.mendeley.com/datasets/269yr8p4ch/2) — 61 weeks of pilot SBR operation, leachate characterization, oxidation rates and microbial sequencing data. `Lab/pilot experiment` `Public data entry` `XLSX` · [Related study / source](https://doi.org/10.1016/j.jwpe.2024.106895)
- <a id="dataset-leachate-ammonia"></a>[Integrated Two-Stage Stripping for Ammonia Recovery from Landfill Leachate](https://data.mendeley.com/datasets/nr56kpzz4s/1) — Experimental and model figure data for CO2 stripping kinetics, ammonia stripping optimization, GC-MS and operating cost. `Mixed sources` `Public data entry` `XLSX`
- <a id="dataset-us-landfill-methane"></a>[Quantifying Methane Emissions from United States Landfills](https://zenodo.org/records/10642570) — Airborne plume imagery, masks and detection table; complementary EPA spreadsheet contains inferred emissions and uncertainty. `Derived/compiled` `Public data entry` `GeoTIFF; CSV; XLSX` · [Related study / source](https://catalog.data.gov/dataset/dataset-for-science-2024-publication)
- <a id="dataset-global-hsi-methane"></a>[Global Identification of Solid Waste Methane Super Emitters](https://zenodo.org/records/13643544) — Satellite hyperspectral retrievals, landfill emission time series and imagery; emission rates are inferred. `Derived/compiled` `Public data entry` `CSV; NetCDF; images` · [Related study / source](https://doi.org/10.1021/acs.est.4c14196)
- <a id="dataset-ghgsat-landfill"></a>[GHGSat Global Landfill Plume Dataset](https://zenodo.org/records/16641834) — Satellite plume observations, detections and non-detections for landfill emission uncertainty analysis. `Derived/compiled` `Public data entry` `CSV` · [Related study / source](https://www.nature.com/articles/s41586-025-09683-8)
- <a id="dataset-china-landfill-mining"></a>[Strategic Landfill Mining in China – Research Data](https://zenodo.org/records/17068980) — Figure source data for landfill mining economic and environmental trade-offs in China; not raw site sampling. Follow the record version selector. `Derived/compiled` `Public data entry` `data archive`
- <a id="dataset-leachate-isotopes"></a>[Stable Isotopes for Localizing Landfill Leachate Leaks](https://data.mendeley.com/datasets/bmf3snst4p/1) — 380 observations compiled from 12 published landfill cases: stable isotopes, contaminants, hydrochemistry and sampling context. `Derived/compiled` `Public data entry` `XLSX`

<a id="recycling"></a>
## Material recovery & recycling processes

- <a id="dataset-plastic-pyrolysis"></a>[Optimization of Pyrolysis Processes for Mixed Plastic Waste (V3)](https://data.mendeley.com/datasets/zjkmpf5hfz/3) — 16 mixed PET/HDPE catalytic pyrolysis experiments and optimization/simulation materials from Universidad de Lima. `Lab/pilot experiment` `Public data entry` `data archive`
- <a id="dataset-co-hydropyrolysis"></a>[Chilean Oak and Polyethylene Co-Hydropyrolysis](https://data.mendeley.com/datasets/6xb48vg9rb/1) — Designed experiments on biomass and LDPE/HDPE catalytic and non-catalytic thermal conversion. `Lab/pilot experiment` `Public data entry` `tabular`
- <a id="dataset-battery-blackmass"></a>[NMC Black Mass Characterization](https://zenodo.org/records/14918160) — Characterization data and calculations from NMC black mass derived from end-of-life lithium-ion batteries. `Lab/pilot experiment` `Public data entry` `data archive`
- <a id="dataset-recycled-cells"></a>[CERBEA 18650 Recycled Cell Characterization](https://zenodo.org/records/14878726) — Electrical measurements and visual documentation for 360 recycled 18650 lithium-ion cells. `Lab/pilot experiment` `Public data entry` `tabular; images`
- <a id="dataset-sludge-pyrolysis"></a>[Sewage Sludge Pyrolysis Kinetics and Biofuel Data](https://data.mendeley.com/datasets/r4tb4nbsbc/1) — Thermogravimetric sludge pyrolysis measurements, biochar XRF and non-condensable gas characterization. `Lab/pilot experiment` `Public data entry` `tabular`
- <a id="dataset-pet-mfa"></a>[US PET Recycling Material Flows and MRF Calculations](https://catalog.data.gov/dataset/recycling-of-plastics-in-the-united-states-data-for-pet-flows-for-material-flow-analysis-a) — Two spreadsheets for PET material flow and material recovery facility/reclaimer calculations, not raw plant telemetry. `Derived/compiled` `Data portal` `XLSX`
- <a id="dataset-copyrolysis-condensation"></a>[Bio-Oil Yield from Biomass and Plastic Co-Pyrolysis (V2)](https://data.mendeley.com/datasets/46935ny6vz/2) — Modeling data covering feedstock composition, process conditions and oil yield under varying condensation conditions. `Derived/compiled` `Public data entry` `tabular`
- <a id="dataset-neodymium-flows"></a>[Neodymium Life Cycle and Material Flow Assumptions](https://zenodo.org/records/8370118) — European neodymium flow-model inputs including product life, magnet content, component mass and end-of-life fate. `Model/inventory` `Public data entry` `ODS`

<a id="residue"></a>
## Ash, slag & industrial solid residues

- <a id="dataset-mswi-ash-epma"></a>[MSWI Bottom Ash EPMA and XRD Data](https://data.mendeley.com/datasets/8prbtpdstm/1) — Electron microprobe measurements and X-ray diffraction of MSWI bottom ash minerals and chemical phases. `Lab/pilot experiment` `Public data entry` `EPMA; XRD` · [Related study / source](https://doi.org/10.1016/j.hazadv.2026.101134)
- <a id="dataset-bottom-ash-soil"></a>[MSWI Bottom Ash Premixed Fluidized Solidified Soil](https://data.mendeley.com/datasets/gkc753r7xm/1) — Mechanical-property tests of compound bottom ash premixed fluidized solidified soil. `Lab/pilot experiment` `Public data entry` `tabular`
- <a id="dataset-coal-biomass-ash"></a>[Fly and Bottom Ash from Biomass and Coal](https://zenodo.org/records/20034038) — Physical and chemical characterization of grate and fluidized-bed ashes for construction applications. `Lab/pilot experiment` `Public data entry` `data archive`
- <a id="dataset-low-clinker-cement"></a>[Low-Clinker Ternary Cementitious Systems with Fly Ash and Slag](https://zenodo.org/records/18758773) — Laboratory cementitious-system performance and hydration data incorporating fly ash and blast furnace slag. `Lab/pilot experiment` `Public data entry` `data archive`
- <a id="dataset-flyash-dioxin"></a>[Fly Ash Dioxin Thermal Treatment ML Dataset](https://data.mendeley.com/datasets/btdthtxhp2/1) — 102 samples from 12 publications, with ash composition, treatment conditions and dioxin-related data. `Derived/compiled` `Public data entry` `tabular`

<a id="construction"></a>
## Construction & demolition waste

- <a id="dataset-codd"></a>[Construction and Demolition Waste Object Detection Dataset (CODD V3)](https://data.mendeley.com/datasets/wds85kt64j/3) — 3,129 RGB images, 16,545 annotated objects and 10 CDW classes for detection and segmentation; controlled sorting platform imagery. `Lab/pilot experiment` `Public data entry` `images; boxes; masks` · [Related study / source](https://doi.org/10.1016/j.wasman.2024.02.017)
- <a id="dataset-recycled-concrete"></a>[Experimental Recycled Aggregate Concrete Dataset (V2)](https://data.mendeley.com/datasets/5wkxzmzwnz/2) — 188 laboratory concrete mixes with recycled aggregate for compressive strength prediction. `Lab/pilot experiment` `Public data entry` `tabular`
- <a id="dataset-cdw-tracking"></a>[Construction and Demolition Waste Dynamic Tracking Dataset](https://zenodo.org/records/17447590) — 1,630 high-resolution CDW images captured on a moving conveyor in a controlled laboratory setup. `Lab/pilot experiment` `Public data entry` `images; models`
- <a id="dataset-cdw-stock-flow"></a>[FutuRaM Construction and Demolition Waste Stock and Flow](https://zenodo.org/records/20592828) — Modeled construction and demolition waste stocks, flows and recovery; related building-composition inputs. `Model/inventory` `Public data entry` `data archive` · [Related study / source](https://zenodo.org/records/20121343)
- <a id="dataset-mmcdwaste"></a>[MM-CDWaste](https://zenodo.org/records/17874659) — 4,786 high-resolution images and nine material classes for mixed CDW; file access is restricted. `Unconfirmed origin` `Request required` `images`

<a id="hazard"></a>
## Hazardous, medical & electronic waste

- <a id="dataset-epa-rcra"></a>[EPA RCRA Hazardous Waste Biennial Report](https://rcrapublic.epa.gov/rcra-hwip/data-access/filter-datasets/details/9) — Reported generation, management, shipment and receipt of hazardous waste; downloadable historic reporting tables. `Official reporting` `Data portal` `ZIP; CSV` · [Related study / source](https://usepa.github.io/hwip/data/downloads-help/)
- <a id="dataset-medical-waste"></a>[Medical-Waste-4.0](https://zenodo.org/records/7709001) — RGB and stereo image samples for primary medical waste sorting, including gloves, gauze and protective equipment. `Lab/pilot experiment` `Public data entry` `RGB; stereo images` · [Related study / source](https://github.com/cnr-isti-silab/Medical-Waste-4.0-Dataset)
- <a id="dataset-etid"></a>[E-Tadweer Image Dataset (ETID)](https://data.mendeley.com/datasets/bndsgcspbx/1) — Integrated public real-world e-waste images and additional images from a smart collection kiosk; check overlap with constituent datasets. `Mixed sources` `Public data entry` `images`
- <a id="dataset-global-ewaste"></a>[Global E-waste Statistics Partnership](https://globalewaste.org/) — Country and regional e-waste generation, collection and recycling metrics from official statistics and estimates. `Mixed sources` `Data portal` `data portal`

<a id="environment"></a>
## Environmental monitoring & litter detection

- <a id="dataset-aerialwaste"></a>[AerialWaste (V3)](https://zenodo.org/records/12607190) — More than 11,700 aerial images with waste-presence labels, multilabel classes and some localization masks. `Field measurement` `Public data entry` `images; JSON; masks` · [Related study / source](https://github.com/rnt-pmi/AerialWaste)
- <a id="dataset-taco"></a>[TACO: Trash Annotations in Context](https://github.com/pedropro/TACO) — Manually annotated litter images from roads, beaches and woodland with hierarchical labels. `Field measurement` `Public data entry` `images; annotations` · [Related study / source](https://zenodo.org/records/3587843)
- <a id="dataset-uavvaste"></a>[UAVVaste](https://github.com/PUTvision/UAVVaste) — Low-altitude UAV litter imagery with detection and segmentation annotations. `Field measurement` `Public data entry` `images; COCO` · [Related study / source](https://www.mdpi.com/2072-4292/13/5/965)
- <a id="dataset-macroplastics"></a>[Local-to-Global Macroplastic Pollution Inventory](https://doi.org/10.5061/dryad.8cz8w9gxb) — Model-based spatial inventory of macroplastic waste generation, collection and emissions, including open burning and debris. `Derived/compiled` `Public data entry` `data archive` · [Related study / source](https://www.nature.com/articles/s41586-024-07758-6)

<a id="lca"></a>
## Life-cycle assessment, material flow & carbon

- <a id="dataset-kiln-coprocess-lca"></a>[Chinese Industrial Kiln Co-Processing MSW LCA](https://nbsdc.cn/general/dataDetail?id=67424119195d262b8b446a81&type=1) — China-specific LCI based on demonstration project production data and literature for industrial kiln co-processing. `Mixed sources` `Data portal` `data archive`
- <a id="dataset-oecd-plastic-flows"></a>[OECD Plastic Waste Estimates](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ENV.EEI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_PW%40DF_PW&df%5Bvs%5D=1.0&lc=en) — Modeled plastic waste quantities and end-of-life fates for 15 global regions, 1990–2019. `Derived/compiled` `Data portal` `SDMX; CSV`
- <a id="dataset-china-city-decarbon"></a>[City-Specific MSW Decarbonization Pathways in China](https://zenodo.org/records/22045578) — 2023 treatment-pathway direct greenhouse gas emission estimates for 277 Chinese cities, with infrastructure transition analysis. Files restricted on Zenodo. `Derived/compiled` `Request required` `data archive`
- <a id="dataset-food-waste-lci"></a>[EPA Food Waste Management LCI Tool](https://catalog.data.gov/dataset/food-waste-management-life-cycle-inventory-tool-v1-0-0) — Parameterized Excel inventory for food waste AD, composting, incineration and landfill; not operational time series. `Model/inventory` `Data portal` `XLSX; ZIP` · [Related study / source](https://doi.org/10.1016/j.dib.2024.111174)
- <a id="dataset-msw-lci"></a>[Life Cycle Inventories of Waste Management Processes](https://doi.org/10.1016/j.dib.2018.05.067) — Article supplementary Excel inventories for collection, sorting, recycling, thermal treatment and recovered materials, with assumptions. `Model/inventory` `Public data entry` `XLSX supplement` · [Related study / source](https://www.research-collection.ethz.ch/entities/publication/60128b57-547b-4e1b-b705-898aa3ac8bc9)
- <a id="dataset-plastic-lci"></a>[Life-Cycle Inventory for Plastic Waste Treatment](https://doi.org/10.5281/zenodo.16728644) — Harmonized inventory framework for recycling, incineration, landfill, open disposal and transport. `Model/inventory` `Public data entry` `data archive`
- <a id="dataset-japan-wte-carbon"></a>[Japan MSWI Carbon Management Pathways](https://zenodo.org/records/21830688) — Machine-readable modeling data/code for thirteen CO2 management pathways across Japanese electricity regions. `Model/inventory` `Public data entry` `data; code`

<a id="related"></a>
## Related resources

Related project: [smart-water-datasets](https://github.com/ZhengyuWang42/smart-water-datasets).
- [Source review](docs/source-review.md)
- [Machine-readable catalog / data dictionary](docs/data-dictionary.md)

<a id="contribute"></a>
## Use and contribute

Use the original source for downloads and citations. Contributions of documented datasets, especially real-world engineering data, are welcome. See [CONTRIBUTING](CONTRIBUTING.md) and [CHANGELOG](CHANGELOG.md).
