#!/usr/bin/env python3
"""Validate the canonical metadata and regenerate the localized indexes."""
import argparse
import csv
import io
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit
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
ACCESS={'public':['Public data entry','公开数据入口','公開資料入口','公開データ入口'],'portal':['Data portal','数据平台','資料平臺','データポータル'],'request':['Request required','需申请','須申請','要申請']}
def load(name): return json.loads((ROOT/'data'/name).read_text(encoding='utf-8'))
def valid_url(url): return urlsplit(url).scheme=='https' and bool(urlsplit(url).netloc) and ' ' not in url
def normalized(url): return url.lower().rstrip('/').removeprefix('https://doi.org/').removeprefix('https://dx.doi.org/')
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
 return d['name_en'] if k in ('ja','en') else f"{d['name_zh' if k=='zh' else 'name_tw']} ({d['name_en']})"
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
 task_note={'en':'Choose from five business areas. Each resource is counted once in the technical index; cross-scenario recommendations do not increase the total.', 'zh':'覆盖源头与收运、处理处置、资源化利用、环境监测与监管、系统评价与低碳转型五个板块。每项资源在技术分类中仅收录一次，跨场景推荐不重复计数。', 'tw':'涵蓋源頭與清運、處理處置、資源化利用、環境監測與監管、系統評估與低碳轉型五個板塊。每項資源在技術分類中僅收錄一次，跨情境推薦不重複計數。', 'ja':'発生・収集、処理・処分、資源回収、環境監視・管理、システム評価・脱炭素の5分野から選択できます。各資源は技術分類で一度だけ集計します。'}
 wte_title={'en':'Incinerator DCS/CEMS source verification','zh':'垃圾焚烧DCS/CEMS专项核查','tw':'垃圾焚化DCS/CEMS專項查核','ja':'廃棄物焼却DCS/CEMS出典確認'}
 wte_note={'en':'Plant data: distinguish original acquisition/transfer interval, released interval and reporting cadence; same-campaign files may overlap. NBS file directories verified, login required for retrieval; raw files not downloaded.', 'zh':'区别原始采集/传输间隔、发布数据间隔与报表周期；同厂同期文件可能重叠。国家基础学科公共科学数据中心已核查文件目录，获取需登录，尚未下载原始文件。', 'tw':'區分原始採集／傳輸間隔、發布資料間隔及報表週期；同廠同期檔案可能重疊。國家基礎學科公共科學資料中心已查核檔案目錄，取得需登入，尚未下載原始檔案。', 'ja':'元の計測・伝送間隔、公開間隔、報告周期を区別し、同一観測期間の重複に注意。国家基礎学科公共科学データセンターのファイル一覧を確認済み、取得にはログインが必要。実ファイル未ダウンロード。'}
 for i,(k,l) in enumerate(LANG.items()):
  out=[f'# {titles[k]}','',f'![Catalog](https://img.shields.io/badge/catalog-{len(ds)}%20entries-blue)','',"**Language**: "+' | '.join(f'**{NAV[x]}**' if x==k else link(NAV[x],LANG[x]['file']) for x in LANG),'',f"[CSV](data/datasets.csv) | [JSON](data/datasets.json) | [{contribute_labels[k]}](CONTRIBUTING.md) | [{l['review']}](docs/source-review.md)",'',l['intro'],'',f"**{l['updated']}: {max(d['source_reviewed'] for d in ds)} · {len(ds)} {l['counts'].format(c=len(cats),s=n)}.**",'',f"## {contents[k]}",'','- '+link(l['quick'],'#quick-start')]
  out += ['- '+link(c[k],f"#{c['id']}")+f" ({sum(d['category']==c['id'] for d in ds)})" for c in cats]
  out += ['- '+link(related_labels[k],'#related'),'- '+link(l['contribution'],'#contribute'),'','<a id="data-types"></a>',f"## {l['legends']}",'',f"- **{l['origin']}**: "+' / '.join(v[i] for v in PROV.values())+'.',f"- **{l['access']}**: "+' / '.join(v[i] for v in ACCESS.values())+'.',f"- **{l['license']} / {l['fmt']}**: [CSV](data/datasets.csv) / [JSON](data/datasets.json). "+l['restrict'],'','<a id="quick-start"></a>',f"## {l['quick']}",'',task_note[k],f"[{l['quick']} (JSON)](data/business_scenarios.json)",'']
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
    tags=f"`{PROV[d['provenance']][i]}` `{ACCESS[d['access']][i]}` `{esc(d['format'])}`"
    related=' · '+link(l['related'],d['related_url']) if d['related_url'] else ''
    out += [f'- {a} — {desc} {tags}{related}']
   out += ['']
  out+=['<a id="related"></a>',f"## {related_labels[k]}",'',l['sibling'],f"- [{l['review']}](docs/source-review.md)",f"- [{l['more']} / data dictionary](docs/data-dictionary.md)",'','<a id="contribute"></a>',f"## {l['contribution']}",'',l['end'],'']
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
 audit=['# Source review / 来源核查','','Reviewed: '+max(d['source_reviewed'] for d in ds),'','The catalog indexes distinct resources, not mirrored files. Source checks use provider metadata, publication data-availability statements or official portal information; files were not downloaded or inspected. Access and license are separate. “Check upstream” means no dataset-specific license confirmed; portal terms can differ from paper or software licenses. Public entry does not guarantee unrestricted reuse.','', '本目录以独立发布资源为计数单位，不收录仅有论文摘要、没有可确认数据入口的项目；通过发布元数据、论文数据可用性说明或官方平台核查，尚未逐文件下载或验证。公开访问不代表开放许可，未知许可按上游要求核对。','','## Review decisions / 核查记录','','- NBS incineration resources: original publisher file directories and CSTR identifiers confirmed, login requirement observed; file contents and post-login retrieval untested. Lujiashan and Gao’antun sub-releases are kept separately but marked for campaign overlap.','- China MSWI disclosure portal refers to official emissions reporting; nationwide analytical deposits are separate derived/mixed outputs, not duplicate raw DCS archives.','- RealWaste: UCI and the author repository display different license notices; resolve before reuse.','- MM-CDWaste and the 277-city Chinese decarbonization deposit: restricted files, listed for discovery and permission requests, not open downloads.','- Montevideo: real bin locations but simulated fill. Ohio: upgraded from v3 to v4; the same dataset is counted once.','- China landfill-mining: figure/source data, not raw site sampling; upstream version selector available.','- Excluded the Taman Beringin leachate paper (Zenodo 10036243) and a magnet-recovery candidate (Zenodo 22123519) because standalone data files were not established. The Lapite dumpsite paper (Zenodo 18045009) was excluded for the same reason. Substituted documented pilot SBR, ammonia stripping and neodymium material-flow data.','- Related links are a paper, mirror, documentation or complementary source; they do not add to the count. Dataset-specific licenses are only recorded when identified; no blanket license applied to upstream materials.','','- See [v0.2.0 supplementary source review / 第二轮深度核查](source-review-v0.2.0.md) for evidence, deduplication and pending candidates.','- See [DCS/CEMS focused review / 焚烧专项核查](wte-dcs-cems-review.md) and [structured metadata CSV](../data/wte-operational-sources.csv) for v0.3.0 size, file count, period, acquisition/released interval, and retrieval entry.','','## Inventory / 资源清单','']
 audit+=table(['ID / source','Origin','Access','License','Related source'],[[link(d['id'],d['url']),d['provenance'],d['access'],esc(d['license']),link('source',d['related_url']) if d['related_url'] else '—'] for d in ds])
 outputs['docs/source-review.md']='\n'.join(audit)
 return outputs
def main():
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true'); a=p.parse_args()
 ds,cats,groups=load('datasets.json'),load('categories.json'),load('business_scenarios.json')
 wte=load('wte-operational-sources.json');validate(ds,cats,groups);validate_wte(ds,wte);outputs=generate(ds,cats,groups,wte)
 for filename,content in outputs.items():
  path=ROOT/filename
  if a.check:
   assert path.exists() and path.read_text(encoding='utf-8')==content, f'{filename} stale; run python scripts/build_catalog.py'
  else: path.write_text(content,encoding='utf-8')
 print(f'PASS: {len(ds)} resources, {len(cats)} categories, {sum(len(g["scenarios"]) for g in groups)} scenarios, {len(outputs)} generated files')
 print('Origins:',dict(Counter(d['provenance'] for d in ds)), 'Access:',dict(Counter(d['access'] for d in ds)))
if __name__=='__main__': main()
