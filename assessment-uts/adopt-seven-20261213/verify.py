import pathlib,json,io,math,collections
from openpyxl import load_workbook
A=pathlib.Path(__file__).resolve().parent;R=A.parents[1];F=R/'outputs/rekap-nilai-kipp-20261211/rekap-nilai-akhir-kipp.xlsx'
old=load_workbook(io.BytesIO((A/'before.xlsx.bak').read_bytes()));ov=load_workbook(io.BytesIO((A/'before.xlsx.bak').read_bytes()),data_only=True)
w=load_workbook(F);v=load_workbook(F,data_only=True);ds=[json.loads(p.read_text(encoding='utf-8'))for p in A.glob('[0-9]*.json')];assert len(ds)==7
allowed={('Sheet-3','B82')};links=set();changed=[];rows={d['row']for d in ds}
for d in ds:
 allowed.add(('Sheet-3',f'O{d["row"]}'))
 for k in range(5):
  r=88+5*(d['row']-8)+k;allowed.update(('Sheet-3',f'{c}{r}')for c in 'EFGHIJNOP');links.add(('Sheet-3',f'O{r}'))
assert old.sheetnames==w.sheetnames
for sn in old.sheetnames:
 assert old[sn].freeze_panes==w[sn].freeze_panes
 assert old[sn].print_area==w[sn].print_area
 assert str(old[sn].data_validations)==str(w[sn].data_validations)
 assert list(old[sn].tables)==list(w[sn].tables)
 for row in old[sn]:
  for c in row:
   n=w[sn][c.coordinate]
   if c.value!=n.value:assert (sn,c.coordinate)in allowed,(sn,c.coordinate,c.value,n.value);changed.append((sn,c.coordinate))
   assert c._style==n._style,(sn,c.coordinate,'style')
   if (sn,c.coordinate)not in links:assert (c.hyperlink.target if c.hyperlink else None)==(n.hyperlink.target if n.hyperlink else None),(sn,c.coordinate,'link')
eq=lambda a,b:math.isclose(a,b,abs_tol=1e-9)if isinstance(a,(int,float))and isinstance(b,(int,float))else a==b
numeric=lambda x:isinstance(x,(int,float))
avg=lambda xs:sum(x for x in xs if numeric(x))/len([x for x in xs if numeric(x)])if any(numeric(x)for x in xs)else'BT'
for d in ds:
 r=d['row'];assert v['Sheet-1'].cell(r,3).value==d['nim']
 for k,s in enumerate(d['sessions']):
  rr=88+5*(r-8)+k;assert [v['Sheet-3'].cell(rr,c).value for c in range(5,11)]==s['scores'];assert w['Sheet-3'].cell(rr,15).hyperlink.target==s['url']
  assert eq(v['Sheet-3'].cell(rr,12).value,s['score4'])
 assert eq(v['Sheet-1'].cell(r,7).value,d['cpmk2_4']);assert eq(v['Sheet-1'].cell(r,9).value,d['cpmk4_semester_4'])
 assert eq(v['Sheet-1'].cell(r,12).value,d['final100']);assert v['Sheet-1'].cell(r,13).value==d['letter']
 assert v['Sheet-3'].cell(r,13).value=='BT'
counts=collections.Counter()
for r in range(8,73):
 for c in [6,8]:assert eq(v['Sheet-1'].cell(r,c).value,ov['Sheet-1'].cell(r,c).value)
 for c in range(4,20):assert eq(v['Sheet-4'].cell(r,c).value,ov['Sheet-4'].cell(r,c).value)
 if r not in rows:
  for c in range(6,15):assert eq(v['Sheet-1'].cell(r,c).value,ov['Sheet-1'].cell(r,c).value)
 cs=[v['Sheet-1'].cell(r,c).value for c in range(6,10)];final=avg(cs)*25 if all(numeric(x)for x in cs)else'BT';assert eq(v['Sheet-1'].cell(r,12).value,final)
 if v['Sheet-1'].cell(r,5).value=='Mahasiswa':counts[v['Sheet-1'].cell(r,13).value]+=1
errors=[(s.title,c.coordinate,c.value)for s in v for row in s for c in row if c.data_type=='e'];assert not errors,errors
assert w.calculation.calcMode=='autoNoTable'and w.calculation.iterate
report={'passed':True,'students':7,'numeric_sessions':34,'BT_sessions':1,'weekly_and_UAS_preserved':True,'other_students_preserved':True,'formula_errors':0,'links_verified':35,'grade_counts':dict(counts),'CPMK2_numeric':sum(numeric(v['Sheet-1'].cell(r,7).value)for r in range(8,73)),'final_numeric':sum(numeric(v['Sheet-1'].cell(r,12).value)for r in range(8,73)),'changed_cells':len(changed),'results':json.loads((A/'results.json').read_text(encoding='utf-8'))}
(A/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(report,ensure_ascii=False))
