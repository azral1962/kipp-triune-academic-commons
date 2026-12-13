import pathlib,json,shutil,statistics,hashlib
from openpyxl import load_workbook
A=pathlib.Path(__file__).resolve().parent;R=A.parents[1]
F=R/'outputs/rekap-nilai-kipp-20261211/rekap-nilai-akhir-kipp.xlsx'
assert not (A/'before.xlsx.bak').exists(),'Backup already exists; inspect before rerun'
shutil.copy2(F,A/'before.xlsx.bak');shutil.copy2(F.parent/'fixed-links.json',A/'before-links.json')
w=load_workbook(F,data_only=True);sources=R/'assessment-uts/recheck-jrf-20261213'
avg=lambda xs:statistics.mean([x for x in xs if isinstance(x,(int,float))])
results=[]
for nim in ['18225051','18225037','18225097']:
 p=json.loads((sources/(nim+'.json')).read_text(encoding='utf-8'));r=next(r for r in range(8,73) if w['Sheet-1'].cell(r,3).value==nim)
 for s in p['sessions']:
  assert len(s['ref'])==40 and len(s['blob_sha'])==40 and s['source_text'] and len(s['scores'])==6
 c=[w['Sheet-1'].cell(r,j).value for j in range(6,10)];u=w['Sheet-4'].cell(r,16).value
 p.update(status='Diadopsi dosen atas instruksi 13 Desember 2026',decision_type='Penilaian ulang independen UTS diadopsi; sumber versi terbaru diverifikasi sama',row=r,policy='Enam dimensi berbobot sama; BT bukan nol. CPMK2 menggunakan UTS1; CPMK4-UTS menggunakan sesi profesional numerik dengan cakupan. Nilai UAS dan mingguan terkini dipertahankan. Makalah tetap BT.',before_current={'cpmk':c,'uas4':u,'final100':w['Sheet-1'].cell(r,12).value,'letter':w['Sheet-1'].cell(r,13).value},uas_existing_4=u)
 p['cpmk4_semester_4']=avg([p['cpmk4_uts_4'],u]);p['final100']=avg([c[0],p['cpmk2_4'],c[2],p['cpmk4_semester_4']])*25
 p['letter']=next(g for cut,g in [(90,'A'),(80,'AB'),(70,'B'),(60,'BC'),(50,'C'),(40,'D'),(0,'E')] if p['final100']>=cut)
 for s in p['sessions']:
  s['ai_rows']=[s['reason']];s['source_sha256']=hashlib.sha256(s['source_text'].encode()).hexdigest()
 (A/(nim+'.json')).write_text(json.dumps(p,ensure_ascii=False,indent=2),encoding='utf-8')
 results.append({k:p[k] for k in ['nim','nama','row','cpmk2_4','cpmk4_uts_4','cpmk4_semester_4','uas_existing_4','final100','letter']})
(A/'results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(results,ensure_ascii=False))
