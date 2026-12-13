import pathlib,json,re,hashlib,shutil,sys,math,collections,io
from openpyxl import load_workbook
R=pathlib.Path(__file__).resolve().parent.parent
run_date=next((x.split('=',1)[1] for x in sys.argv if x.startswith('--date=')),'20261212')
assert re.fullmatch(r'\d{8}',run_date)
A=R/('assessment-portal/refresh-weekly-'+run_date); A.mkdir(exist_ok=True)
F=R/'outputs/rekap-nilai-kipp-20261211/rekap-nilai-akhir-kipp.xlsx'
S=R/'assessments/bahan/nilai-sementara.md'
weeks=['A01','A02','A03','A04','A05','A06','A07','A09','A10','A11','A12','A13','A14','A15']
rows={}
for line in S.read_text(encoding='utf-8').splitlines():
 if not line.startswith('|'):continue
 c=[x.strip() for x in line.strip('|').split('|')]
 if c[0]=='No.':headers=c;continue
 if not c[0].isdigit():continue
 d=dict(zip(headers,c)); scores=[int(d[k]) if d[k].isdigit() else 'BT' for k in weeks]
 assert all(x=='BT' or 1<=x<=4 for x in scores)
 total=sum(x for x in scores if isinstance(x,int))
 assert d['Total']==str(total) or (total==0 and d['Total']=='—')
 rows[d['NIM']]={'nim':d['NIM'],'name':d['Nama'],'scores':scores,'total':total if total else 'BT'}
assert len(rows)==65
def avg(a):
 a=[x for x in a if isinstance(x,(int,float))]; return sum(a)/len(a) if a else 'BT'
def equal(a,b):return math.isclose(a,b,abs_tol=1e-9) if isinstance(a,(int,float)) and isinstance(b,(int,float)) else a==b
if '--verify' not in sys.argv:
 assert not (A/'before.xlsx.bak').exists(),'Backup already exists; inspect before rerun'
 shutil.copy2(F,A/'before.xlsx.bak')
 w=load_workbook(F,data_only=True);s=w['Sheet-2'];changes=[];ordered=[]
 for r in range(8,73):
  d=rows[s.cell(r,2).value];assert s.cell(r,3).value==d['name'];d={**d,'row':r};ordered.append(d)
  for i,x in enumerate(d['scores']):
   old=s.cell(r,5+i).value
   if old!=x:changes.append({'nim':d['nim'],'name':d['name'],'week':weeks[i],'before':old,'after':x})
 data={'source_sha256':hashlib.sha256(S.read_bytes()).hexdigest(),'source_updated':next(x for x in S.read_text(encoding='utf-8').splitlines() if x.startswith('Diperbarui:')),'rows':ordered,'changes':changes}
 (A/'input.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps({'changed_scores':len(changes),'students_changed':len(set(x['nim'] for x in changes))}))
else:
 data=json.loads((A/'input.json').read_text(encoding='utf-8'))
 old=load_workbook(io.BytesIO((A/'before.xlsx.bak').read_bytes()),data_only=False);oldv=load_workbook(io.BytesIO((A/'before.xlsx.bak').read_bytes()),data_only=True)
 w=load_workbook(F,data_only=False);v=load_workbook(F,data_only=True);assert old.sheetnames==w.sheetnames
 allowed={('Sheet-2',f'{chr(69+i)}{r}') for r in range(8,73) for i in range(14)}|{('Sheet-2',f'X{r}') for r in range(8,73)}|{('Sheet-2','B76'),('Sheet-2','B77')}
 for sn in old.sheetnames:
  assert old[sn].freeze_panes==w[sn].freeze_panes
  assert str(old[sn].data_validations)==str(w[sn].data_validations)
  assert old[sn].print_area==w[sn].print_area
  assert list(old[sn].tables)==list(w[sn].tables)
  for row in old[sn]:
   for c in row:
    n=w[sn][c.coordinate]
    if (sn,c.coordinate) not in allowed:assert c.value==n.value,(sn,c.coordinate,c.value,n.value)
    assert c._style==n._style,(sn,c.coordinate,'style changed')
    assert (c.hyperlink.target if c.hyperlink else None)==(n.hyperlink.target if n.hyperlink else None),(sn,c.coordinate,'link')
 final_changes=[];stats=[0,0];letters=collections.Counter()
 for d in data['rows']:
  r=d['row'];ss=v['Sheet-2'];assert ss.cell(r,2).value==d['nim']
  assert [ss.cell(r,c).value for c in range(5,19)]==d['scores'];assert ss.cell(r,24).value==d['total']
  kind=ss.cell(r,4).value
  a=d['scores'];c1=avg(a[1:4]) if kind=='Mahasiswa' else 'BT';c3=avg([a[i] for i in [3,4,5,6,7,8,9,10,11]]) if kind=='Mahasiswa' else 'BT'
  assert equal(ss.cell(r,20).value,c1);assert equal(ss.cell(r,22).value,c3)
  m=v['Sheet-1'];assert equal(m.cell(r,6).value,c1);assert equal(m.cell(r,8).value,c3)
  for i,x in enumerate([c1,c3]):stats[i]+=isinstance(x,(int,float))
  for col in [7,9]:assert equal(m.cell(r,col).value,oldv['Sheet-1'].cell(r,col).value)
  cs=[m.cell(r,c).value for c in range(6,10)];final=avg(cs)*25 if all(isinstance(x,(int,float)) for x in cs) else 'BT'
  assert equal(m.cell(r,12).value,final)
  grade=next((g for cut,g in [(90,'A'),(80,'AB'),(70,'B'),(60,'BC'),(50,'C'),(40,'D'),(0,'E')] if isinstance(final,(int,float)) and final>=cut),'BT')
  if kind=='Mahasiswa':assert m.cell(r,13).value==grade;letters[grade]+=1
  if not equal(final,oldv['Sheet-1'].cell(r,12).value):final_changes.append({'nim':d['nim'],'name':d['name'],'before':oldv['Sheet-1'].cell(r,12).value,'after':final,'grade':grade})
 errors=[(s.title,c.coordinate,c.value) for s in v for row in s for c in row if c.data_type=='e'];assert not errors,errors
 assert w.calculation.calcMode=='autoNoTable' and w.calculation.iterate
 result={'passed':True,'source_rows':65,'changed_scores':len(data['changes']),'students_changed':len(set(x['nim'] for x in data['changes'])),'numeric_CPMK1_CPMK3':stats,'grade_counts':dict(letters),'final_changes':final_changes,'formula_errors':0,'UTS_UAS_preserved':True}
 (A/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False))
