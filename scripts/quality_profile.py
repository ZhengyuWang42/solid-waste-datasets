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
GRADE_LABELS={'E1':'Operational telemetry / 真实运行时序','E2':'Field / reported records / 现场或监管台账','E3':'Engineering or pilot trials / 工程及中试','E4':'Laboratory experiments / 实验室','E5':'Mixed, derived or modeled / 混合、衍生或模型','EU':'Unverified type / 类型待核实'}
VERIFICATION_LABELS={'V3':'Selected independently verified bytes / 部分独立字节哈希','V2':'Publisher file listing or digest / 发布方目录或摘要','V1':'Metadata only / 来源元数据'}
def load(name): return json.loads((ROOT/'data'/name).read_text())
def grades(ds):
 v5=load('file-digest-audit-v0.5.0.json')['files']
 v6=load('file-digest-audit-v0.6.0.json')['files']
 v7=load('file-digest-audit-v0.7.0.json')
 ind={f['dataset_id'] for f in v5 if f['sha256']}
 listed={f['dataset_id'] for f in v5+v6}|{v7['dataset_id']}
 for d in ds:
  v='V3' if d['id'] in ind else 'V2' if d['id'] in listed or d['dedup_status']=='directory_reviewed' else 'V1'
  yield dict(engineering_grade=ENGINEERING[d['data_kind']],verification_grade=v,
             metadata_fields_known=sum(d.get(k) is not None and d.get(k)!='' for k in META),metadata_fields_total=len(META))
def grade_records(ds,groups):
 for d,grade in zip(ds,grades(ds)):
  d.update(grade)
  d['business_area_ids']=';'.join(g['id'] for g in groups if any(d['id'] in s['dataset_ids'] for s in g['scenarios']))
 return ds
def validate(ds,groups,targets):
 assert [g['id'] for g in groups]==['upstream','sorting','treatment','resources','management','assessment']
 lookup={d['id']:d for d in ds}; sc={s['id']:s for g in groups for s in g['scenarios']}
 for d,grade in zip(ds,grades(ds)):
  assert all(d[k]==v for k,v in grade.items()),d['id']
  assert d['business_area_ids']==';'.join(g['id'] for g in groups if any(d['id'] in s['dataset_ids'] for s in g['scenarios']))
 assert len({t['id'] for t in targets})==len(targets)
 for t in targets:
  assert t['scenario_id'] in sc and t['priority'] in ['P0','P1']
  assert t['status'] in ['gap','partial','metadata_match']
  assert not set(t['direct_ids'])&set(t['proxy_ids'])
  assert set(t['direct_ids']+t['proxy_ids'])<=set(lookup)
  assert len(t['direct_ids']+t['proxy_ids'])==len(set(t['direct_ids']+t['proxy_ids']))
  assert bool(t['direct_ids'])==(t['status']=='metadata_match')
  assert set(t['direct_ids'])<=set(sc[t['scenario_id']]['dataset_ids'])
def coverage(ds,groups,targets):
 lookup={d['id']:d for d in ds}; rows=[]
 for g in groups:
  for s in g['scenarios']:
   sub=[lookup[i] for i in s['dataset_ids']]
   n=Counter(d['engineering_grade'] for d in sub);v=Counter(d['verification_grade'] for d in sub)
   rows.append(dict(area_id=g['id'],area_en=g['en'],area_zh=g['zh'],area_tw=g['tw'],area_ja=g['ja'],
   scenario_id=s['id'],scenario_en=s['en'],scenario_zh=s['zh'],scenario_tw=s['tw'],scenario_ja=s['ja'],
   resource_count=len(sub),**{k:n[k] for k in GRADE_LABELS},**{k:v[k] for k in VERIFICATION_LABELS},
   request_required=sum(d['access']=='request' for d in sub),
   target_ids=[t['id'] for t in targets if t['scenario_id']==s['id']],dataset_ids=s['dataset_ids']))
 for r in rows:
  assert sum(r[k] for k in GRADE_LABELS)==sum(r[k] for k in VERIFICATION_LABELS)==r['resource_count']
 totals=[]
 for g in groups:
  ids=sorted({i for s in g['scenarios'] for i in s['dataset_ids']})
  totals.append(dict(area_id=g['id'],area_zh=g['zh'],scenario_count=len(g['scenarios']),distinct_resources=len(ids)))
 data=dict(version='v0.7.0',resource_count=len(ds),area_count=len(groups),scenario_count=len(rows),area_summary=totals,scenarios=rows,priority_targets=targets)
 b=io.StringIO(newline='');w=csv.DictWriter(b,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader()
 for r in rows:w.writerow({**r,'target_ids':';'.join(r['target_ids']),'dataset_ids':';'.join(r['dataset_ids'])})
 md=['# Business coverage matrix / 业务场景覆盖矩阵','','v0.7.0 · [JSON](../data/coverage-matrix.json) · [CSV](../data/coverage-matrix.csv) · [Quality grades](data-quality-tiers.md) · [Roadmap](dataset-roadmap.md)','','Each count is a distinct catalog source within that scenario, not sample count, completeness or fitness. Areas overlap; totals must not be added. Grades E describe data type; V describes verification evidence. Gap status is explicit for defined target requirements.','每行统计场景内不重复的资源，不代表原始数据样本数或场景已满足；不同场景和板块可共享同一资源。','',
 '| Area / 板块 | Scenarios / 场景 | Distinct resources / 关联资源 |','| --- | ---: | ---: |']
 for r in totals:md.append(f"| {r['area_zh']} | {r['scenario_count']} | {r['distinct_resources']} |")
 md+=['','## P0/P1 target requirements / 优先缺口','','`metadata_match` = published metadata matches stated target, not independently validated bytes; `partial` = meaningful partial coverage; `gap` = exact target not verified.','','| Priority | Target / 目标 | Status | Direct / 直接匹配 | Proxies / 参考 | Limitation / 限制 |','| --- | --- | --- | --- | --- | --- |']
 def links(ids):return ' · '.join(f'[{i}](../README.md#dataset-{i})' for i in ids) or '—'
 for t in targets:md.append(f"| {t['priority']} | {t['target_zh']} | {t['status']} | {links(t['direct_ids'])} | {links(t['proxy_ids'])} | {t['limitation_zh']} |")
 for g in groups:
  md+=['',f"## {g['zh']} / {g['en']}",'','| Scenario / 场景 | Resources | E1 | E2 | E3 | E4 | E5 | EU | V1 | V2 | V3 | Request |','| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
  for r in rows:
   if r['area_id']==g['id']:md.append('| '+r['scenario_zh']+' | '+' | '.join(str(r[k]) for k in ['resource_count',*GRADE_LABELS,'V1','V2','V3','request_required'])+' |')
 return {'data/coverage-matrix.json':json.dumps(data,ensure_ascii=False,indent=2)+'\n','data/coverage-matrix.csv':b.getvalue(),'docs/coverage-matrix.md':'\n'.join(md)+'\n'}
if __name__=='__main__':
 ds=load('datasets.json');groups=load('business_scenarios.json')
 (ROOT/'data/datasets.json').write_text(json.dumps(grade_records(ds,groups),ensure_ascii=False,indent=2)+'\n')
