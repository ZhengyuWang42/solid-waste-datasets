"""Evidence-aware labels and deterministic coverage matrix, not a composite quality score."""
import csv
import io
import json
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ENGINEERING={
 'operational_timeseries':'E1','field_observation':'E2','operational_reports':'E2','regulatory_records':'E2',
 'engineering_trial':'E3','lab_experiment':'E4','compiled':'E5','model_simulation':'E5','mixed':'E5','unverified':'EU'}
META=('sampling_period','acquisition_interval','released_interval','reporting_interval','engineering_scale','variable_count','record_count','file_count','paper_doi','dataset_doi')
# Display labels derive from one multilingual glossary; code values remain stable.
VERSION='v0.8.1'
def load(name): return json.loads((ROOT/'data'/name).read_text(encoding='utf-8'))
LEVELS=load('level-definitions.json')
LEVEL_BY_CODE={r['code']:r for r in LEVELS}
GRADE_LABELS={r['code']:r['label_en'] for r in LEVELS if r['dimension']=='engineering_type'}
VERIFICATION_LABELS={r['code']:r['label_en'] for r in LEVELS if r['dimension']=='verification_level'}
def validate_levels():
 assert list(GRADE_LABELS)==['E1','E2','E3','E4','E5','EU']
 assert list(VERIFICATION_LABELS)==['V3','V2','V1']
 assert set(ENGINEERING.values())==set(GRADE_LABELS)
 assert len(LEVELS)==len(LEVEL_BY_CODE)==9
 for row in LEVELS:
  assert all(isinstance(row[f'{field}_{lang}'],str) and row[f'{field}_{lang}'].strip()
             for field in ('label','definition') for lang in ('en','zh','tw','ja'))
def glossary_csv():
 validate_levels()
 b=io.StringIO(newline='');w=csv.DictWriter(b,fieldnames=list(LEVELS[0]),lineterminator='\n')
 w.writeheader();w.writerows(LEVELS)
 return b.getvalue()
def grades(ds):
 v5=load('file-digest-audit-v0.5.0.json')['files']
 v6=load('file-digest-audit-v0.6.0.json')['files']
 v7=load('file-digest-audit-v0.7.0.json')
 ind={f['dataset_id'] for f in v5 if f['sha256']}
 listed={f['dataset_id'] for f in v5+v6}|{v7['dataset_id']}
 for d in ds:
  v='V3' if d['id'] in ind else 'V2' if d['id'] in listed or d['dedup_status']=='directory_reviewed' else 'V1'
  e=ENGINEERING[d['data_kind']]
  yield dict(engineering_grade=e,verification_grade=v,
             metadata_fields_known=sum(d.get(k) is not None and d.get(k)!='' for k in META),metadata_fields_total=len(META),
             engineering_type_label=GRADE_LABELS[e],verification_level_label=VERIFICATION_LABELS[v])
def grade_records(ds,groups):
 for d,grade in zip(ds,grades(ds)):
  d.update(grade)
  d['business_area_ids']=';'.join(g['id'] for g in groups if any(d['id'] in s['dataset_ids'] for s in g['scenarios']))
 return ds
def validate(ds,groups):
 validate_levels()
 assert [g['id'] for g in groups]==['upstream','sorting','treatment','resources','management','assessment']
 for d,grade in zip(ds,grades(ds)):
  assert all(d[k]==v for k,v in grade.items()),d['id']
  assert d['business_area_ids']==';'.join(g['id'] for g in groups if any(d['id'] in s['dataset_ids'] for s in g['scenarios']))
def coverage(ds,groups):
 lookup={d['id']:d for d in ds}; rows=[]
 for g in groups:
  for s in g['scenarios']:
   sub=[lookup[i] for i in s['dataset_ids']]
   n=Counter(d['engineering_grade'] for d in sub);v=Counter(d['verification_grade'] for d in sub)
   rows.append(dict(area_id=g['id'],area_en=g['en'],area_zh=g['zh'],area_tw=g['tw'],area_ja=g['ja'],
   scenario_id=s['id'],scenario_en=s['en'],scenario_zh=s['zh'],scenario_tw=s['tw'],scenario_ja=s['ja'],
   resource_count=len(sub),**{k:n[k] for k in GRADE_LABELS},**{k:v[k] for k in VERIFICATION_LABELS},
   request_required=sum(d['access']=='request' for d in sub),
   dataset_ids=s['dataset_ids']))
 for r in rows:
  assert sum(r[k] for k in GRADE_LABELS)==sum(r[k] for k in VERIFICATION_LABELS)==r['resource_count']
 totals=[]
 for g in groups:
  ids=sorted({i for s in g['scenarios'] for i in s['dataset_ids']})
  totals.append(dict(area_id=g['id'],area_zh=g['zh'],scenario_count=len(g['scenarios']),distinct_resources=len(ids)))
 data=dict(version=VERSION,resource_count=len(ds),area_count=len(groups),scenario_count=len(rows),area_summary=totals,scenarios=rows,level_definitions_path="level-definitions.json")
 b=io.StringIO(newline='');w=csv.DictWriter(b,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader()
 for r in rows:w.writerow({**r,'dataset_ids':';'.join(r['dataset_ids'])})
 md=['# Business coverage matrix / 业务场景覆盖矩阵','','[JSON](../data/coverage-matrix.json) · [CSV](../data/coverage-matrix.csv) · [Data types and verification levels](data-types-and-verification.md) · [Level definitions CSV](../data/level-definitions.csv) · [Roadmap](dataset-roadmap.md)','','Each count is a distinct catalog source within that scenario, not sample count, completeness or fitness. Areas overlap; totals must not be added. E describes the data generation type (not quality rank); V describes the depth of verification evidence (not data quality or access).','每行统计场景内不重复的资源，不代表原始数据样本数或场景已满足；不同场景和板块可共享同一资源。E表示数据类型，V表示核查证据程度，两者均不代表质量评分。','',
 '| Area / 板块 | Scenarios / 场景 | Distinct resources / 关联资源 |','| --- | ---: | ---: |']
 for r in totals:md.append(f"| {r['area_zh']} | {r['scenario_count']} | {r['distinct_resources']} |")
 for g in groups:
  md+=['',f"## {g['zh']} / {g['en']}",'','| Scenario / 场景 | Resources | E1 | E2 | E3 | E4 | E5 | EU | V1 | V2 | V3 | Request |','| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
  for r in rows:
   if r['area_id']==g['id']:md.append('| '+r['scenario_zh']+' | '+' | '.join(str(r[k]) for k in ['resource_count',*GRADE_LABELS,'V1','V2','V3','request_required'])+' |')
 return {'data/coverage-matrix.json':json.dumps(data,ensure_ascii=False,indent=2)+'\n','data/coverage-matrix.csv':b.getvalue(),'docs/coverage-matrix.md':'\n'.join(md)+'\n','data/level-definitions.csv':glossary_csv()}
if __name__=='__main__':
 ds=load('datasets.json');groups=load('business_scenarios.json')
 (ROOT/'data/datasets.json').write_text(json.dumps(grade_records(ds,groups),ensure_ascii=False,indent=2)+'\n')
