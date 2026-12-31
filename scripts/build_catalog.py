#!/usr/bin/env python3
"""Validate the canonical metadata and regenerate the localized indexes."""
import argparse
import csv
import io
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit
import quality_profile as qp
ROOT = Path(__file__).resolve().parents[1]
LANG = {
 'en': dict(file='README.md', lang='Language', intro='A curated index of research datasets and public data resources for solid waste management, resource recovery and AI, from collection and sorting to treatment, recycling and environmental assessment.', counts='resources · {c} technical categories · {s} business scenarios', quick='Find data by task', rec='Recommended datasets', task='Business scenario', cat='Browse by technical category', legends='Data types and access', data='Dataset', description='Description', origin='Data origin', access='Access', license='License', fmt='Format', related='Related study / source', contribution='Use and contribute', end='Use the original source for downloads and citations. Contributions of documented datasets, especially real-world engineering data, are welcome. See [CONTRIBUTING](CONTRIBUTING.md) and [CHANGELOG](CHANGELOG.md).', more='Machine-readable catalog', review='Source review', sibling='Related project: [smart-water-datasets](https://github.com/ZhengyuWang42/smart-water-datasets).', note='Field observations appear first within each category; listed resources may be measured, experimental, administrative, or modeled.', restrict='Restricted files require permission from the provider.', links='CSV | JSON | Scenarios', updated='Updated'),
 'zh': dict(file='README.zh-CN.md',lang='语言',intro='面向固体废弃物科研、工程应用与人工智能的公开数据资源索引，覆盖环卫收运、智能分选、处理处置、资源化利用及环境评价全链条。',counts='项数据资源 · {c} 个技术类别 · {s} 个业务场景',quick='按任务快速选数据',rec='推荐数据集',task='业务场景',cat='按技术类别浏览',legends='数据类型与访问方式',data='数据集',description='简介',origin='数据来源',access='访问方式',license='许可',fmt='格式',related='论文 / 相关来源',contribution='使用与贡献',end='请通过原始来源获取数据并引用。欢迎补充有明确出处的数据集，尤其是真实工程运行数据。详见 [贡献指南](CONTRIBUTING.md) 与 [更新日志](CHANGELOG.md)。',more='机器可读目录',review='来源核查',sibling='关联项目：[smart-water-datasets](https://github.com/ZhengyuWang42/smart-water-datasets)。',note='各类别优先展示现场实测数据，兼收实验、监管统计及模型等资源。',restrict='受限文件须向数据提供方申请。',links='CSV | JSON | 业务场景',updated='更新日期'),
 'tw': dict(file='README.zh-TW.md',lang='語言',intro='面向固體廢棄物科研、工程應用與人工智慧的公開資料資源索引，涵蓋環衛清運、智慧分選、處理處置、資源化利用及環境評估全流程。',counts='項資料資源 · {c} 個技術類別 · {s} 個業務情境',quick='依任務快速選資料',rec='推薦資料集',task='業務情境',cat='依技術類別瀏覽',legends='資料類型與存取方式',data='資料集',description='簡介',origin='資料來源',access='存取方式',license='授權',fmt='格式',related='論文 / 相關來源',contribution='使用與貢獻',end='請透過原始來源取得資料並引用。歡迎補充有明確出處的資料集，尤其是真實工程運轉資料。詳見 [貢獻指南](CONTRIBUTING.md) 與 [更新日誌](CHANGELOG.md)。',more='機器可讀目錄',review='來源查核',sibling='關聯專案：[smart-water-datasets](https://github.com/ZhengyuWang42/smart-water-datasets)。',note='各類別優先展示現場實測資料，亦收錄實驗、監管統計及模型等資源。',restrict='受限檔案須向資料提供者申請。',links='CSV | JSON | 業務情境',updated='更新日期'),
 'ja': dict(file='README.ja.md',lang='言語',intro='固形廃棄物管理、資源循環、AI研究・実務のための公開データ資源索引。収集・選別、処理・処分、再資源化、環境評価を対象とします。',counts='件のデータ資源 · 技術分類 {c} · 業務シナリオ {s}',quick='目的別データ検索',rec='推奨データセット',task='業務シナリオ',cat='技術分類別一覧',legends='データ種別とアクセス',data='データセット',description='概要',origin='データ由来',access='アクセス',license='ライセンス',fmt='形式',related='論文・関連資料',contribution='利用と貢献',end='データ取得・引用には原資料をご利用ください。出典が明確なデータセット、特に現場運転データの追加を歓迎します。[貢献ガイド](CONTRIBUTING.md)・[更新履歴](CHANGELOG.md)を参照してください。',more='機械可読カタログ',review='出典確認',sibling='関連プロジェクト：[smart-water-datasets](https://github.com/ZhengyuWang42/smart-water-datasets)。',note='各分類では現場測定を優先し、実験、行政統計、モデル等の資源も掲載しています。',restrict='アクセス制限のあるファイルは提供者に申請してください。',links='CSV | JSON | 業務シナリオ',updated='更新日')
}
NAV={'en':'English','zh':'简体中文','tw':'繁體中文','ja':'日本語'}
PROV={
 'field':['Field measurement','现场实测','現場實測','現場測定'],
 'administrative':['Official reporting','监管/官方统计','監管／官方統計','行政報告・統計'],
 'experimental':['Experiment / field trial','实验/工程试验','實驗／工程試驗','実験・現場試験'],
 'mixed':['Mixed sources','混合来源','混合來源','混合資料'],
 'derived':['Derived/compiled','推算/汇编','推算／彙編','推計・集約'],
 'model':['Model/inventory','模型/清单','模型／清冊','モデル・インベントリ'],
 'unspecified':['Unconfirmed origin','采集来源待确认','採集來源待確認','取得条件未確認']}
DATA_KIND={
 'operational_timeseries':['Operational telemetry','真实工程运行时序 / 传感记录','真實工程運轉時序／感測紀錄','現場運転時系列・センサー'],
 'operational_reports':['Operational reports / ledgers','工程运行报表 / 台账','工程運轉報表／臺帳','運転報告・台帳'],
 'field_observation':['Field sampling / observations','现场采样 / 实测','現場採樣／實測','現地採取・観測'],
 'regulatory_records':['Regulatory / administrative records','监管业务 / 行政记录','監管業務／行政紀錄','行政・規制記録'],
 'lab_experiment':['Laboratory experiments','实验室实验','實驗室實驗','室内実験'],
 'engineering_trial':['Engineering / pilot trials','工程 / 中试试验','工程／中試試驗','実証・パイロット試験'],
 'model_simulation':['Models / simulations / inventories','模型 / 仿真 / 推算清单','模型／模擬／推算清冊','モデル・シミュレーション・推計'],
 'compiled':['Compiled / derived data','整理汇编 / 衍生数据','整理彙編／衍生資料','整理・派生データ'],
 'mixed':['Mixed data types','混合数据','混合資料','混合データ'],
 'unverified':['Unverified','类型待核实','類型待查核','種別未確認']}
META_FIELDS=['data_kind','sampling_period','acquisition_interval','released_interval','reporting_interval','engineering_scale','variable_count','record_count','archive_size','file_count','paper_doi','dataset_doi','publisher_id','campaign_id','companion_urls','dedup_status','metadata_note']
DEDUP={'catalog_only','directory_reviewed','family_grouped','pending_file_hashes','partial_hash_verified','publisher_digest_reviewed','hash_verified'}
ACCESS={'public':['Public data entry','公开数据入口','公開資料入口','公開データ入口'],'portal':['Data portal','数据平台','資料平臺','データポータル'],'request':['Request required','需申请','須申請','要申請']}
def load(name): return json.loads((ROOT/'data'/name).read_text(encoding='utf-8'))
def valid_url(url): return urlsplit(url).scheme=='https' and bool(urlsplit(url).netloc) and ' ' not in url
def normalized(url):
 u=urlsplit(url)
 if u.netloc.lower().removeprefix('www.')=='nbsdc.cn':
  from urllib.parse import parse_qs
  q=parse_qs(u.query)
  if 'id' in q: return 'nbsdc:'+q['id'][0].lower()
 return url.lower().rstrip('/').removeprefix('https://doi.org/').removeprefix('https://dx.doi.org/')
def validate(ds, cats, groups):
 ids=[d['id'] for d in ds]; ci=[c['id'] for c in cats]
 assert len(ids)==len(set(ids)), 'duplicate dataset id'
 assert len(ci)==len(set(ci)), 'duplicate category'
 assert len({normalized(d['url']) for d in ds})==len(ds), 'duplicate primary URL'
 for c in cats:
  assert all(c[k] for k in LANG)
  assert any(d['category']==c['id'] for d in ds), c['id']
 for d in ds:
  assert re.fullmatch('[a-z0-9-]+',d['id'])
  assert d['category'] in ci and d['provenance'] in PROV and d['access'] in ACCESS
  assert valid_url(d['url']) and (not d['related_url'] or valid_url(d['related_url']))
  assert d['format'] and d['license'] and d['source_reviewed'] and d['review_level']=='metadata'
  for k in LANG: assert d['name_'+k] and d['description_'+k], d['id']
  assert set(META_FIELDS)<=set(d), d['id']
  assert d['data_kind'] in DATA_KIND and d['dedup_status'] in DEDUP
  assert d['metadata_note']
  for field in META_FIELDS:
   if field not in ('file_count',): assert d[field] is None or isinstance(d[field],str), (d['id'],field)
  assert d['file_count'] is None or isinstance(d['file_count'],int) and d['file_count']>0
  for field in ('paper_doi','dataset_doi'):
   assert d[field] is None or re.fullmatch(r'10\.\d{4,9}/\S+',d[field]), (d['id'],field)
  for u in (d['companion_urls'] or '').split('; '):
   if u: assert valid_url(u) and normalized(u) not in {normalized(x['url']) for x in ds}, (d['id'],u)
  if d['dedup_status']=='hash_verified':
   raise AssertionError('Catalog cannot claim hash verification without a reviewed file manifest')
 doi=[d['dataset_doi'].lower() for d in ds if d['dataset_doi']]
 assert len(doi)==len(set(doi)), 'duplicate dataset DOI' 
 scids=[]; groupids=[]; used=set()
 for g in groups:
  groupids.append(g['id']);assert all(g[k] for k in LANG)
  for s in g['scenarios']:
   scids.append(s['id']); assert all(s[k] for k in LANG)
   assert s['dataset_ids'] and len(s['dataset_ids'])==len(set(s['dataset_ids']))
   assert set(s['dataset_ids'])<=set(ids),s
   used.update(s['dataset_ids'])
 assert len(scids)==len(set(scids)) and len(groupids)==len(set(groupids))
 assert used==set(ids), 'unmapped dataset(s)'
def esc(s): return str(s).replace('|',r'\|').replace('\n',' ')
def link(label,url): return f'[{esc(label)}]({url})'
def label(d,k):
 if k=='en': return d['name_en']
 name=d['name_'+k]
 return name if name==d['name_en'] else f"{name} ({d['name_en']})" 
def table(headers, rows):
 return ['| '+' | '.join(headers)+' |','| '+' | '.join('---' for _ in headers)+' |']+['| '+' | '.join(row)+' |' for row in rows]+['']
def validate_wte(ds, rows):
 lookup={d['id']:d for d in ds}
 assert rows and len({r['dataset_id'] for r in rows})==len(rows)
 identifiers=[r['persistent_id'] for r in rows if r['persistent_id']]
 assert len(identifiers)==len(set(identifiers)), 'duplicate publisher identifier'
 for r in rows:
  d=lookup[r['dataset_id']]
  assert d['category']=='wte' and r['landing_url']==d['url'] and r['related_url']==d['related_url']
  assert r['license']==d['license'] and r['format']==d['format']
  assert r['file_count'] is None or isinstance(r['file_count'], int) and r['file_count']>0
  assert (r['archive_size'] is None)==(r['file_count'] is None)
  assert r['source_interval'] and r['released_interval'] and r['campaign'] and r['verification']
  if r['persistent_id']:
   assert r['related_url']=='https://cstr.cn/'+r['persistent_id'] and r['archive_size']
def validate_file_audit(ds, manifest):
 lookup={d['id']:d for d in ds if 'nbsdc.cn/' in d['url']}
 assert len(manifest)==len(lookup) and set(r['dataset_id'] for r in manifest)==set(lookup), 'NBS audit coverage'
 name_index={}
 for r in manifest:
  raw=r['provider_file_directory_evidence'] or ''
  observed=[v.strip() for v in raw.split(';') if re.search(r'\.(xlsx|xls|rar|zip|accdb|docx|csv|pdf)$',v.strip(),re.I)]
  assert r['observed_filenames']==observed
  for n in observed: name_index.setdefault(unicodedata.normalize('NFKC',n).casefold(),set()).add(r['dataset_id'])
 for r in manifest:
  assert r['filename_collision_keys']==[unicodedata.normalize('NFKC',n).casefold() for n in r['observed_filenames'] if len(name_index[unicodedata.normalize('NFKC',n).casefold()])>1]
  d=lookup[r['dataset_id']]
  for key in ('campaign_id','publisher_id','companion_urls','archive_size','file_count'):
   assert r[key]==d[key], (r['dataset_id'],key)
  assert r['landing_url']==d['url'] and r['status']==d['dedup_status']
  assert not r['raw_files_retrieved'] and r['sha256'] is None, 'unverified content-hash claim'

def validate_digest_audit(ds, manifest):
 lookup={d['id']:d for d in ds}
 files=manifest['files']
 assert len({(f['dataset_id'],f['path']) for f in files})==len(files), 'duplicate audited file path'
 index={}
 for f in files:
  assert f['dataset_id'] in lookup and f['path']
  lengths={'git-blob-sha1':40,'md5':32}
  assert f['algorithm'] in lengths and re.fullmatch('[a-f0-9]{'+str(lengths[f['algorithm']])+'}',f['digest'])
  assert f['bytes'] is None or isinstance(f['bytes'],int) and f['bytes']>=0
  if f['sha256']:
   assert re.fullmatch('[a-f0-9]{64}',f['sha256']) and f['source']=='connector_bytes_git_verified'
   assert f['bytes'] is not None
   index.setdefault(('sha256',f['sha256']),[]).append(f)
  index.setdefault((f['algorithm'],f['digest']),[]).append(f)
 duplicates=[v for v in index.values() if len(v)>1]
 assert not duplicates and manifest['duplicate_groups']==[], 'review duplicate digest groups before release'
 assert manifest['counts']=={'file_objects':len(files),'sha256_verified':sum(bool(f['sha256']) for f in files),'duplicate_groups':len(duplicates)}
 for src in manifest['sources']:
  count=sum(f['dataset_id']==src['dataset_id'] and f['algorithm']=='git-blob-sha1' for f in files)
  assert count==src['file_count']==lookup[src['dataset_id']]['file_count']
 for d in ds:
  subset=[f for f in files if f['dataset_id']==d['id']]
  if d['dedup_status']=='partial_hash_verified': assert any(f['sha256'] for f in subset)
  if d['dedup_status']=='publisher_digest_reviewed': assert subset and all(not f['sha256'] for f in subset)

def validate_v6_digest_audit(ds, manifest):
 lookup={d['id']:d for d in ds}
 files=manifest['files']; idx={}
 assert len({(f['release_url'],f['path']) for f in files})==len(files)
 for f in files:
  assert f['dataset_id'] in lookup and valid_url(f['release_url']) and f['path']
  assert f['algorithm']=='md5' and re.fullmatch('[a-f0-9]{32}',f['digest'])
  assert f['source']=='publisher_file_listing' and f['independent_sha256'] is None
  idx.setdefault(f['digest'],[]).append({'release_url':f['release_url'],'path':f['path']})
 expected={k:v for k,v in idx.items() if len(v)>1}
 observed={g['digest']:g['occurrences'] for g in manifest['duplicate_groups']}
 assert observed==expected and len(observed)==len(manifest['duplicate_groups'])
 for g in manifest['duplicate_groups']: assert g['preferred'] in g['occurrences']
 assert manifest['counts']==dict(file_objects=len(files),distinct_md5=len(idx),duplicate_groups=len(expected),redundant_occurrences=sum(len(v)-1 for v in expected.values()),independent_sha256=0)
 for f in manifest['family_decisions']: assert f['dataset_id'] in lookup and f['decision']
 for d in ds:
  current=[f for f in files if f['dataset_id']==d['id'] and f['release_url']==d['url']]
  if current: assert len(current)==d['file_count']

def generate(ds,cats,groups,wte):
 lookup={d['id']:d for d in ds}; n=sum(len(g['scenarios']) for g in groups)
 idxs={d['id']:[s['id'] for g in groups for s in g['scenarios'] if d['id'] in s['dataset_ids']] for d in ds}
 rank={'field':0,'administrative':1,'experimental':2,'mixed':3,'derived':4,'model':5,'unspecified':6}
 ds=sorted(ds,key=lambda d:([c['id'] for c in cats].index(d['category']),rank[d['provenance']]))
 outputs={}
 titles={'en':'Solid Waste Datasets','zh':'Solid Waste Datasets · 固体废弃物数据集','tw':'Solid Waste Datasets · 固體廢棄物資料集','ja':'Solid Waste Datasets · 固形廃棄物データセット'}
 contents={'en':'Contents','zh':'分类目录','tw':'分類目錄','ja':'目次'}
 contribute_labels={'en':'Contributing','zh':'贡献指南','tw':'貢獻指南','ja':'貢献ガイド'}
 related_labels={'en':'Related resources','zh':'相关资源','tw':'相關資源','ja':'関連資料'}
 task_note={'en':'Six business areas, one technical source index. Cross-scenario recommendations do not increase the total.', 'zh':'覆盖源头与环卫收运、智能分类与分选、处理与安全处置、资源化利用、环境监测与监管、低碳与综合运营六大板块。每项资源在技术分类中仅收录一次，跨场景推荐不重复计数。', 'tw':'涵蓋源頭與環衛清運、智慧分類與分選、處理與安全處置、資源化利用、環境監測與監管、低碳與綜合營運六大板塊。每項資源在技術分類中僅收錄一次，跨情境推薦不重複計數。', 'ja':'発生源・環境衛生収集、スマート分類・選別、処理・安全処分、資源回収、環境監視・規制、低炭素・総合運営の6分野。各資源は技術分類で一度だけ集計します。'}
 coverage_title={'en':'Business coverage matrix','zh':'业务场景覆盖矩阵','tw':'業務情境覆蓋矩陣','ja':'業務カバレッジ一覧'}
 quality_title={'en':'Data Types & Verification Levels','zh':'数据类型与核查等级','tw':'資料類型與查核等級','ja':'データ種別と検証レベル'}
 engineering_title={'en':'Engineering operation data','zh':'工程运行数据','tw':'工程運轉資料','ja':'現場運転データ'}
 level_note={
 'en':'E identifies how data were generated, not a quality ranking. V describes source-verification evidence, not data accuracy, completeness, openness or suitability for AI. Each resource has one E and one V label; counts are separate.',
 'zh':'E 表示数据产生方式，并非质量排序；V 表示来源核查证据的深度，并非数据准确性、完整性、开放性或 AI 训练适用性的评价。每项资源分别对应一个 E 标签及一个 V 标签，两组数量独立统计。',
 'tw':'E 表示資料產生方式，並非品質排序；V 表示來源查核證據的深度，並非資料準確性、完整性、開放性或 AI 訓練適用性的評價。每項資源分別對應一個 E 標籤及一個 V 標籤，兩組數量獨立統計。',
 'ja':'E はデータの生成方法を示し、品質の順位ではありません。V は出典検証の証拠の深さであり、精度・完全性・公開性・AI 学習への適合性を評価するものではありません。各資源に E と V が一つずつ付与され、別々に集計します。'}
 level_columns={
 'en':['Label','Type or verification level','Meaning','Resources'],
 'zh':['标签','数据类型 / 核查等级','含义','资源数'],
 'tw':['標籤','資料類型 / 查核等級','含義','資源數'],
 'ja':['ラベル','データ種別・検証レベル','意味','資源数']}
 type_section={'en':'E — Data types','zh':'E — 数据类型','tw':'E — 資料類型','ja':'E — データ種別'}
 verify_section={'en':'V — Verification levels','zh':'V — 核查等级','tw':'V — 查核等級','ja':'V — 検証レベル'}
 glossary_title={'en':'Level definitions','zh':'等级字典','tw':'等級字典','ja':'レベル定義'}
 area_count_labels={'en':'6 business areas','zh':'6 大业务板块','tw':'6 大業務板塊','ja':'6 業務分野'}
 wte_title={'en':'Incinerator DCS/CEMS source verification','zh':'垃圾焚烧DCS/CEMS专项核查','tw':'垃圾焚化DCS/CEMS專項查核','ja':'廃棄物焼却DCS/CEMS出典確認'}
 wte_note={'en':'Plant data: distinguish original acquisition/transfer interval, released interval and reporting cadence; same-campaign files may overlap. NBS file directories verified, login required for retrieval; raw files not downloaded.', 'zh':'区别原始采集/传输间隔、发布数据间隔与报表周期；同厂同期文件可能重叠。国家基础学科公共科学数据中心已核查文件目录，获取需登录，尚未下载原始文件。', 'tw':'區分原始採集／傳輸間隔、發布資料間隔及報表週期；同廠同期檔案可能重疊。國家基礎學科公共科學資料中心已查核檔案目錄，取得需登入，尚未下載原始檔案。', 'ja':'元の計測・伝送間隔、公開間隔、報告周期を区別し、同一観測期間の重複に注意。国家基礎学科公共科学データセンターのファイル一覧を確認済み、取得にはログインが必要。実ファイル未ダウンロード。'}
 roadmap_title={'en':'Dataset construction roadmap','zh':'高质量数据集建设路径','tw':'高品質資料集建設路徑','ja':'高品質データセット整備ロードマップ'}
 review_v5={'en':'Engineering data and file-digest review','zh':'工程数据与文件校验核查','tw':'工程資料與檔案校驗查核','ja':'現場運転データ・ファイル検証'}
 review_v6={'en':'Maintenance, AD and landfill safety review','zh':'设备运维、厌氧消化与填埋安全专项核查','tw':'設備運維、厭氧消化與掩埋安全專項查核','ja':'設備保全・嫌気性消化・埋立地安全性の確認'}
 audit_title={'en':'Source-family and file deduplication audit','zh':'关联资源与文件级去重核查','tw':'關聯資源與檔案級去重查核','ja':'関連資料・ファイル重複確認'}
 kind_title={'en':'Data type','zh':'数据类型','tw':'資料類型','ja':'データ種別'}
 meta_title={'en':'Sampling and engineering metadata','zh':'采样与工程元数据','tw':'採樣與工程中繼資料','ja':'サンプリング・設備メタデータ'}
 meta_note={
 'en':'The machine-readable catalog distinguishes original acquisition, released interval and reporting frequency, observation period, facility scale, variables/records, dataset and paper DOI, and related release families. Missing metadata stays null (blank in CSV); a reporting interval is not a sensor interval.',
 'zh':'JSON/CSV 区分原始采集、发布数据间隔及报告周期，提供采样时间跨度、工程规模、变量/记录数量、数据集及论文 DOI、关联发布系列等字段；未知值留空。报表频率不是传感器采样频率。',
 'tw':'JSON/CSV 區分原始採集、發布資料間隔及報告週期，提供採樣時間跨度、工程規模、變數／紀錄數量、資料集及論文 DOI、關聯發布系列等欄位；未知值留空。報表頻率不是感測器採樣頻率。',
 'ja':'JSON/CSVでは原計測間隔、公開間隔、報告周期、観測期間、施設規模、変数・レコード数、データ・論文DOI、関連公開を区別します。不明値はnull（CSVは空欄）とし、報告周期を測定間隔と混同しません。'}
 for i,(k,l) in enumerate(LANG.items()):
  out=[f'# {titles[k]}','',f'![Catalog](https://img.shields.io/badge/catalog-{len(ds)}%20entries-blue)','',"**Language**: "+' | '.join(f'**{NAV[x]}**' if x==k else link(NAV[x],LANG[x]['file']) for x in LANG),'',f"[CSV](data/datasets.csv) | [JSON](data/datasets.json) | [{roadmap_title[k]}](docs/dataset-roadmap.md) | [{coverage_title[k]}](docs/coverage-matrix.md) | [{quality_title[k]}](docs/data-types-and-verification.md) | [{engineering_title[k]}](docs/engineering-data.md) | [{contribute_labels[k]}](CONTRIBUTING.md) | [{l['review']}](docs/source-review.md)",'',l['intro'],'',f"**{qp.VERSION} · {l['updated']}: {max(d['source_reviewed'] for d in ds)} · {len(ds)} {l['counts'].format(c=len(cats),s=n)} · {area_count_labels[k]}.**",'',f"## {contents[k]}",'','- '+link(quality_title[k],'#data-types-verification'),'- '+link(l['quick'],'#quick-start')]
  out += ['- '+link(c[k],f"#{c['id']}")+f" ({sum(d['category']==c['id'] for d in ds)})" for c in cats]
  out += ['- '+link(related_labels[k],'#related'),'- '+link(l['contribution'],'#contribute'),'','<a id="data-types"></a>',f"## {l['legends']}",'',f"- **{kind_title[k]}**: "+' / '.join(v[i] for v in DATA_KIND.values())+'.',f"- **{l['origin']}**: "+' / '.join(v[i] for v in PROV.values())+'.',f"- **{l['access']}**: "+' / '.join(v[i] for v in ACCESS.values())+'.',f"- **{l['license']} / {l['fmt']}**: [CSV](data/datasets.csv) / [JSON](data/datasets.json). "+l['restrict'],f"- **[{meta_title[k]}](docs/data-dictionary.md)**: "+meta_note[k],f"- [{coverage_title[k]}](docs/coverage-matrix.md) · [CSV](data/coverage-matrix.csv) · [JSON](data/coverage-matrix.json)",'']
  grade_counts=Counter(d['engineering_grade'] for d in ds); verify_counts=Counter(d['verification_grade'] for d in ds)
  out+=['<a id="data-types-verification"></a>',f"## {quality_title[k]}",'',level_note[k],
        f"[{quality_title[k]}](docs/data-types-and-verification.md) · [{glossary_title[k]} (CSV)](data/level-definitions.csv) · [{glossary_title[k]} (JSON)](data/level-definitions.json)",'']
  for dimension,title,counts in [('engineering_type',type_section[k],grade_counts),('verification_level',verify_section[k],verify_counts)]:
   out += [f"### {title}",'']+table(level_columns[k],[[f"`{r['code']}`",esc(r['label_'+k]),esc(r['definition_'+k]),str(counts[r['code']])] for r in qp.LEVELS if r['dimension']==dimension])
  out+=['<a id="quick-start"></a>',f"## {l['quick']}",'',task_note[k],f"[{l['quick']} (JSON)](data/business_scenarios.json)",'']
  def recommendation(x):
   d=lookup[x]
   return link(d['name_'+k],d['url']) + (f" ({ACCESS['request'][i]})" if d['access']=='request' else '')
  for g in groups:
   out += [f"### {g[k]}",'']+table([l['task'],l['rec']],[[esc(s[k]),' · '.join(recommendation(x) for x in s['dataset_ids'])] for s in g['scenarios']])
  for c in cats:
   out += [f'<a id="{c["id"]}"></a>',f"## {c[k]}",'']
   if c['id']=='wte':
    out += [f"**[{wte_title[k]}](docs/wte-dcs-cems-review.md)** · [CSV](data/wte-operational-sources.csv) · [JSON](data/wte-operational-sources.json)",'',wte_note[k],'']
   for d in ds:
    if d['category']!=c['id']: continue
    a=f'<a id="dataset-{d["id"]}"></a>'+link(label(d,k),d['url'])
    desc=esc(d['description_'+k])
    tags=f"`{d['engineering_grade']}` `{d['verification_grade']}` `{DATA_KIND[d['data_kind']][i]}` `{ACCESS[d['access']][i]}` `{esc(d['format'])}`"
    related=' · '+link(l['related'],d['related_url']) if d['related_url'] else ''
    companion_label={'en':'Companion','zh':'关联发布','tw':'關聯發布','ja':'関連公開'}[k]
    for j,u in enumerate((d['companion_urls'] or '').split('; '),1):
     if u and u!=d['related_url']: related+=' · '+link(f'{companion_label} {j}',u)
    if d['paper_doi'] and d['related_url']!='https://doi.org/'+d['paper_doi']:
     related+=' · '+link('DOI: '+d['paper_doi'],'https://doi.org/'+d['paper_doi'])
    out += [f'- {a} — {desc} {tags}{related}']
   out += ['']
  out+=['<a id="related"></a>',f"## {related_labels[k]}",'',l['sibling'],f"- [{l['review']}](docs/source-review.md)",f"- [{l['more']} / data dictionary](docs/data-dictionary.md)",f"- [{roadmap_title[k]}](docs/dataset-roadmap.md)",f"- [{audit_title[k]}](docs/deduplication-v0.4.0.md)",f"- [{engineering_title[k]}](docs/engineering-data.md)",'','<a id="contribute"></a>',f"## {l['contribution']}",'',l['end'],'']
  rendered='\n'.join(out)
  anchors=set(re.findall(r'<a id="([^"]+)"></a>',rendered))
  assert all(ref in anchors for ref in re.findall(r'\]\(#([^)]*)\)',rendered)), l['file']
  assert all(d['url'] in rendered for d in ds), l['file']
  assert sum(1 for d in ds if 'id="dataset-'+d['id']+'"' in rendered)==len(ds), l['file']
  outputs[l['file']]=rendered
 fields=list(ds[0])+['scenario_ids']
 buf=io.StringIO(newline=''); w=csv.DictWriter(buf,fieldnames=fields,lineterminator='\n');w.writeheader()
 for d in ds: w.writerow({**d,'scenario_ids':';'.join(idxs[d['id']])})
 outputs['data/datasets.csv']=buf.getvalue()
 wte_buf=io.StringIO(newline=''); wte_writer=csv.DictWriter(wte_buf,fieldnames=list(wte[0]),lineterminator='\n'); wte_writer.writeheader(); wte_writer.writerows(wte)
 outputs['data/wte-operational-sources.csv']=wte_buf.getvalue()
 audit=['# Source review / 来源核查','','Reviewed: '+max(d['source_reviewed'] for d in ds),'','The catalog indexes distinct resources, not mirrored files. Source checks use provider metadata, publication data-availability statements or official portal information; NBS raw files were not retrieved; selected public Git tables were independently checked in v0.5.0. Access and license are separate. “Check upstream” means no dataset-specific license confirmed; portal terms can differ from paper or software licenses. Public entry does not guarantee unrestricted reuse.','', '本目录以独立发布资源为计数单位，不收录仅有论文摘要、没有可确认数据入口的项目；通过发布元数据、论文数据可用性说明或官方平台核查，国家数据中心原始文件未获取；v0.5.0 已独立验证部分公开 Git 表格。公开访问不代表开放许可，未知许可按上游要求核对。','','## Review decisions / 核查记录','','- NBS incineration resources: original publisher file directories and CSTR identifiers confirmed, login requirement observed; file contents and post-login retrieval untested. Lujiashan and Gao’antun sub-releases are kept separately but marked for campaign overlap.','- China MSWI disclosure portal refers to official emissions reporting; nationwide analytical deposits are separate derived/mixed outputs, not duplicate raw DCS archives.','- RealWaste: UCI and the author repository display different license notices; resolve before reuse.','- MM-CDWaste and the 277-city Chinese decarbonization deposit: restricted files, listed for discovery and permission requests, not open downloads.','- Montevideo: real bin locations but simulated fill. Ohio: upgraded from v3 to v4; the same dataset is counted once.','- China landfill-mining: figure/source data, not raw site sampling; upstream version selector available.','- Excluded the Taman Beringin leachate paper (Zenodo 10036243) and a magnet-recovery candidate (Zenodo 22123519) because standalone data files were not established. The Lapite dumpsite paper (Zenodo 18045009) was excluded for the same reason. Substituted documented pilot SBR, ammonia stripping and neodymium material-flow data.','- Related links are a paper, mirror, documentation or complementary source; they do not add to the count. Dataset-specific licenses are only recorded when identified; no blanket license applied to upstream materials.','','- See [v0.2.0 supplementary source review / 第二轮深度核查](source-review-v0.2.0.md) for evidence, deduplication and pending candidates.','- See [DCS/CEMS focused review / 焚烧专项核查](wte-dcs-cems-review.md) and [structured metadata CSV](../data/wte-operational-sources.csv) for v0.3.0 size, file count, period, acquisition/released interval, and retrieval entry.','','## Inventory / 资源清单','']
 audit+=['- See [v0.6.0 focused engineering review](engineering-operation-review-v0.6.0.md) and [publisher MD5 evidence](../data/file-digest-audit-v0.6.0.json): two equal-digest groups; no independent bytes or complete record-level deduplication.', '- See [v0.5.0 engineering data and digest review](engineering-operation-review-v0.5.0.md) and [file-digest evidence](../data/file-digest-audit-v0.5.0.json).', '- See [v0.4.0 source-family review and file deduplication](deduplication-v0.4.0.md). New groups are catalog-level conservative merges; files not retrieved, no raw hashes asserted.','- See [Engineering source verification](engineering-operation-review-v0.7.0.md), [coverage matrix](coverage-matrix.md) and [data types and verification levels](data-types-and-verification.md). AGPGA Git object identities are not independent underlying LFS hashes.','- See [engineering operation data](engineering-data.md) and [dataset roadmap](dataset-roadmap.md).','']
 audit+=table(['ID / source','Origin','Type','Access','License','Related source'],[[link(d['id'],d['url']),d['provenance'],d['data_kind'],d['access'],esc(d['license']),link('source',d['related_url']) if d['related_url'] else '—'] for d in ds])
 outputs['docs/source-review.md']='\n'.join(audit)
 return outputs
def main():
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true'); a=p.parse_args()
 ds,cats,groups=load('datasets.json'),load('categories.json'),load('business_scenarios.json')
 wte=load('wte-operational-sources.json');validate(ds,cats,groups);validate_wte(ds,wte);validate_file_audit(ds,load('nbs-file-audit.json'));validate_digest_audit(ds,load('file-digest-audit-v0.5.0.json'));validate_v6_digest_audit(ds,load('file-digest-audit-v0.6.0.json'));qp.validate(ds,groups);outputs=generate(ds,cats,groups,wte);outputs.update(qp.coverage(ds,groups))
 for filename,content in outputs.items():
  path=ROOT/filename
  if a.check:
   assert path.exists() and path.read_text(encoding='utf-8')==content, f'{filename} stale; run python scripts/build_catalog.py'
  else: path.write_text(content,encoding='utf-8')
 print(f'PASS: {len(ds)} resources, {len(cats)} categories, {sum(len(g["scenarios"]) for g in groups)} scenarios, {len(outputs)} generated files')
 print('Origins:',dict(Counter(d['provenance'] for d in ds)), 'Access:',dict(Counter(d['access'] for d in ds)))
if __name__=='__main__': main()
