import pathlib,json,io,math,collections
from openpyxl import load_workbook
A=pathlib.Path(__file__).resolve().parent; R=A.parents[1]
F=R/'outputs/rekap-nilai-kipp-20261211/rekap-nilai-akhir-kipp.xlsx'
old=load_workbook(io.BytesIO((A/'before.xlsx.bak').read_bytes()));oldv=load_workbook(io.BytesIO((A/'before.xlsx.bak').read_bytes()),data_only=True)
w=load_workbook(F);v=load_workbook(F,data_only=True)
ds=[json.loads((A/(n+'.json')).read_text(encoding='utf-8')) for n in ['18225051','18225097','18225017']]
allowed=set();link_cells=set();rows={d['row'] for d in ds}
for d in ds:
 rr=88+2*(d['row']-8)
 for r in [rr,rr+1]:
  allowed.update(('Sheet-4',f'{c}{r}') for c in 'EFGHIMN');link_cells.add(('Sheet-4',f'M{r}'))
 allowed.update(('Sheet-4',f'{c}{d["row"]}') for c in 'HIJKL')
assert old.sheetnames==w.sheetnames
changed=[]
for sn in old.sheetnames:
 assert old[sn].freeze_panes==w[sn].freeze_panes
 assert old[sn].print_area==w[sn].print_area
 assert str(old[sn].data_validations)==str(w[sn].data_validations)
 assert list(old[sn].tables)==list(w[sn].tables)
 for row in old[sn]:
  for c in row:
   n=w[sn][c.coordinate]
   if c.value!=n.value:
    assert (sn,c.coordinate) in allowed,(sn,c.coordinate,c.value,n.value)
    changed.append([sn,c.coordinate])
   assert c._style==n._style,(sn,c.coordinate,'style')
   if (sn,c.coordinate) not in link_cells:assert (c.hyperlink.target if c.hyperlink else None)==(n.hyperlink.target if n.hyperlink else None),(sn,c.coordinate,'link')
near=lambda a,b: math.isclose(a,b,abs_tol=1e-9) if isinstance(a,(int,float)) and isinstance(b,(int,float)) else a==b
for d in ds:
 r=d['row'];rr=88+2*(r-8)
 assert v['Sheet-4'].cell(r,2).value==d['nim']
 for k,a in enumerate(d['artifacts']):
  assert [v['Sheet-4'].cell(rr+k,c).value for c in range(5,10)]==a['scores']
  assert near(v['Sheet-4'].cell(rr+k,11).value,sum(a['scores'])/5)
  assert w['Sheet-4'].cell(rr+k,13).hyperlink.target==a['url']
 assert [v['Sheet-4'].cell(r,c).value for c in range(8,13)]==d['project_scores']
 assert near(v['Sheet-4'].cell(r,14).value,d['project_score4'])
 assert near(v['Sheet-4'].cell(r,16).value,d['uas4'])
 assert near(v['Sheet-1'].cell(r,9).value,d['cpmk4'])
 assert near(v['Sheet-1'].cell(r,12).value,d['final100'])
 assert v['Sheet-1'].cell(r,13).value==d['letter']
for r in range(8,73):
 for c in [6,7,8]:assert near(v['Sheet-1'].cell(r,c).value,oldv['Sheet-1'].cell(r,c).value)
 if r not in rows:
  for c in range(6,15):assert near(v['Sheet-1'].cell(r,c).value,oldv['Sheet-1'].cell(r,c).value)
errors=[(s.title,c.coordinate,c.value) for s in v for row in s for c in row if c.data_type=='e'];assert not errors,errors
assert w.calculation.calcMode=='autoNoTable' and w.calculation.iterate
report={'passed':True,'updated_students':3,'updated_cells':changed,'UTS_and_weekly_preserved':True,'other_students_preserved':True,'formula_errors':0,'source_links_verified':6,'results':[{k:d[k] for k in ['nim','uas4','cpmk4','final100','letter']} for d in ds]}
(A/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(report,ensure_ascii=False))
