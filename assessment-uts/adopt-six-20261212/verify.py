"""Read-only reconciliation of the six approved UTS updates."""
import json,pathlib,hashlib,math,collections
from openpyxl import load_workbook
B=pathlib.Path(__file__).resolve().parent;R=B.parent.parent;F=R/'outputs/rekap-nilai-kipp-20261211/rekap-nilai-akhir-kipp.xlsx'
N=['18225033','18225045','18225013','18225057','18225065','18225081']
with (B/'before-adoption.xlsx.bak').open('rb')as h:old=load_workbook(h,data_only=True)
with (B/'before-adoption.xlsx.bak').open('rb')as h:oldf=load_workbook(h,data_only=False)
w=load_workbook(F,data_only=True);f=load_workbook(F,data_only=False)
num=lambda x:isinstance(x,(int,float))and not isinstance(x,bool)
def eq(a,b):return math.isclose(a,b,abs_tol=1e-9)if num(a)and num(b)else a==b
def avg(xs):
 a=[x for x in xs if num(x)];return sum(a)/len(a)if a else'BT'
def letter(x):return next(s for c,s in [(90,'A'),(80,'AB'),(70,'B'),(60,'BC'),(50,'C'),(40,'D'),(0,'E')]if x>=c)if num(x)else'BT'
assert f.sheetnames==oldf.sheetnames
for s in f:
 assert s.freeze_panes==oldf[s.title].freeze_panes
 assert len(s.data_validations.dataValidation)==len(oldf[s.title].data_validations.dataValidation)
for sn in ['Sheet-2','Sheet-4']:
 for row in oldf[sn]:
  for c in row:assert f[sn][c.coordinate].value==c.value,(sn,c.coordinate)
reports=[];students=0
for r in range(8,73):
 nim=str(w['Sheet-1'].cell(r,3).value);start=88+(r-8)*5
 for col in range(2,16):
  assert f['Sheet-1'].cell(r,col).value==oldf['Sheet-1'].cell(r,col).value
  if nim not in N:assert eq(w['Sheet-1'].cell(r,col).value,old['Sheet-1'].cell(r,col).value)
 sessions=[]
 for k in range(5):
  rr=start+k;scores=[w['Sheet-3'].cell(rr,j).value for j in range(5,11)]
  v=sum(scores)/6 if all(num(x)for x in scores)else'BT';sessions.append(v)
  assert eq(w['Sheet-3'].cell(rr,12).value,v)
  if nim not in N:
   for col in range(2,17):assert eq(w['Sheet-3'].cell(rr,col).value,old['Sheet-3'].cell(rr,col).value)
 if w['Sheet-1'].cell(r,5).value!='Mahasiswa':continue
 students+=1;u4=avg(sessions[1:]);c4=avg([u4,w['Sheet-4'].cell(r,16).value])
 assert eq(w['Sheet-1'].cell(r,7).value,sessions[0]);assert eq(w['Sheet-3'].cell(r,12).value,u4);assert eq(w['Sheet-1'].cell(r,9).value,c4)
 cs=[w['Sheet-1'].cell(r,j).value for j in range(6,10)];final=sum(cs)/4*25 if all(num(x)for x in cs)else'BT'
 assert eq(w['Sheet-1'].cell(r,12).value,final);assert w['Sheet-1'].cell(r,13).value==letter(final)
 if nim in N:
  d=json.loads((R/f'assessment-uts/adopt-ai-{nim}/adoption.json').read_text(encoding='utf-8'))
  for k,s in enumerate(d['sessions']):
   assert [w['Sheet-3'].cell(start+k,j).value for j in range(5,11)]==s['scores']
   assert f['Sheet-3'].cell(start+k,15).hyperlink.target==s['url']
  for key,value in [('c2',sessions[0]),('uts4',u4),('c4',c4),('final',final),('letter',letter(final))]:assert eq(d['expected'][key],value)
  assert w['Sheet-3'].cell(r,13).value=='BT'
  reports.append({'nim':nim,'nama':d['nama'],'CPMK2_100':sessions[0]*25 if num(sessions[0])else'BT','CPMK4_100':c4*25,'nilai_akhir':final,'huruf':letter(final)})
assert students==63 and len(reports)==6
assert not[(s.title,c.coordinate)for s in w for row in s for c in row if c.data_type=='e']
oldbook=json.loads((B/'book-before.json').read_text(encoding='utf-8'));newbook={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest()for p in (R/'assessments').rglob('*')if p.is_file()}
assert oldbook==newbook
links=json.loads((F.parent/'fixed-links.json').read_text(encoding='utf-8'))
for x in links:assert f[x['sheet']][x['cell']].hyperlink.target==x['url']
report={'passed':True,'all_63_students_reconciled':True,'only_six_students_updated':True,'weekly_and_UAS_unchanged':True,'book_unchanged':True,'book_updated':False,'formula_errors':0,'native_links':len(links),'results':reports}
(B/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');(F.parent/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(report,ensure_ascii=False))
