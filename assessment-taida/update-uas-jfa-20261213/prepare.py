import pathlib,json,shutil,statistics
from openpyxl import load_workbook
A=pathlib.Path(__file__).resolve().parent;R=A.parents[1]
F=R/'outputs/rekap-nilai-kipp-20261211/rekap-nilai-akhir-kipp.xlsx'
assert not (A/'before.xlsx.bak').exists()
shutil.copy2(F,A/'before.xlsx.bak');shutil.copy2(F.parent/'fixed-links.json',A/'before-links.json')
w=load_workbook(F,data_only=True);data=json.loads((A/'source-check.json').read_text(encoding='utf-8'))
specs=[('18225051','jevoncleverr/kipp-students',['portfolio/UAS/bukti/paper.qmd','portfolio/UAS/bukti/PPT.qmd'],[[3,3,3,2,3],[3,3,3,2,2]],[3,3,3,3,2]),('18225097','g7zel/kipp-students',['portfolio/UAS/paper-taida-murni.qmd','portfolio/UAS/slides-ai-belajar.qmd'],[[4,4,4,4,4],[4,4,4,4,4]],[4,4,4,3,4])]
reasons={
'18225051':[
['Target: mahasiswa Informatika ITB tahun pertama/kedua dan kesulitan adaptasi jelas; perubahan sasaran belum berindikator operasional.','Attention: contoh tugas, praktikum dan ujian dekat dengan sasaran; belum ada kasus/data spesifik yang diuji.','Interest: active recall, spaced repetition, time blocking, peer learning dan AI dijelaskan relevansinya; belum dibandingkan secara mendalam.','Desire: manfaat masih normatif tanpa hasil uji, trade-off atau batas penerapan yang cukup.','Action: tantangan tujuh hari, sesi harian, catatan progres dan evaluasi memberi langkah awal layak; durasi dan cara cek pemahaman belum rinci.'],
['Target: sasaran dan konteks perkuliahan sesuai; indikator masih umum.','Attention: pertanyaan tugas menumpuk relevan, belum disertai kasus/bukti spesifik.','Interest: lima metode dan manfaatnya jelas; kedalaman mekanisme masih dasar.','Desire: janji pemahaman, keseimbangan dan kepercayaan diri masih normatif; tidak ada bukti atau trade-off.','Action: enam anjuran umum dan evaluasi mingguan; tantangan tujuh hari pada paper tidak ikut diwujudkan dalam deck.']],
'18225097':[
['Target: mahasiswa S1 pengguna AI; tiga keluaran terukur, satu tugas minggu ini dan penjelasan ulang besok tanpa catatan.','Attention: kontras latihan +48% dan ujian tanpa AI -17% disertai populasi, konteks dan sumber, bukan sekadar slogan.','Interest: contoh perintah jawaban jadi dibanding petunjuk, mekanisme retrieval/umpan balik serta alternatif tutor dan batas studi dijelaskan.','Desire: tabel koreksi dua arah, keputusan saran AI, dua penguji dan kegagalan durasi; biaya 10–15 menit dan batas generalisasi dipisahkan dari bukti hasil belajar.','Action: empat langkah, pemicu minggu ini, catatan terima/tolak, penjelasan 2–3 menit besok serta tabel hasil dan jalur komentar PR #26.'],
['Target: audiens S1, satu tugas minggu ini dan pemeriksaan esok hari sejalan dengan ajakan akhir.','Attention: kontras AI biasa/tutor dengan angka, sumber dan batas satu sekolah membuat persoalan dapat diperiksa.','Interest: data retrieval, contoh kebiasaan dan catatan pembicara menghubungkan usaha mandiri dengan penggunaan AI sebagai pemeriksa.','Desire: koreksi dua arah pada S-V02, durasi penguji 7 menit ke 4:55, biaya dan batas dua penguji dinyatakan; uji tutorial dibedakan dari uji hasil belajar.','Action: pilih tugas, 10–15 menit mandiri, cek saran ke sumber, jelaskan 2–3 menit besok dan catat hasil; jalur masukan PR tersedia.']]}
notes={
'18225051':'Proyek tertulis [3,3,3,3,2]. P1=3: sasaran dan contoh audiens teknis/nonteknis sesuai. P2 naik 2 ke 3: K-V02 berisi alur konsep, contoh CNN berlabel ilustrasi, latihan dengan indikator dan rujukan; belum ada hasil uji nyata. P3=3: review PR #9 memberi empat koreksi spesifik lalu review lanjutan menyetujui tindak lanjut; dua review terverifikasi atas akun jevoncleverr. P4=3: latihan/evaluasi dan tindak lanjut PR jelas, uji pengguna K-V02 masih direncanakan. P5=2: deklarasi AI ada, tetapi metadata ai_usage masih belum diisi dan portfolio showcase memakai TAIDA foresight yang berbeda dari Target–Attention–Interest–Desire–Action pada materi. Rencana dan contoh pertanyaan showcase tidak diperlakukan sebagai pelaksanaan aktual. Tidak ditemukan bukti kontribusi learning path individual baru; nilai bukan nilai tim.',
'18225097':'Proyek tertulis [4,4,4,3,4]. P1=4: prasyarat, keluaran dan durasi untuk pengguna S1 operasional serta disesuaikan sesudah masukan. P2=4: tutorial sembilan langkah, contoh sumber, koreksi makna dan batas dua pengguna jelas. P3 naik 3 ke 4: reviewer menyoroti estimasi dan rubrik, Fayza menjawab rinci, merevisi menjadi 25 menit/indikator terukur lalu meminta pemeriksaan ulang; komentar persetujuan terverifikasi. Masukan pengguna tentang PDF terbuka dan kesalahan paper ditindaklanjuti. P4=3 dipertahankan: hasil, langkah dan tindak lanjut jelas; belum ada bukti kuat pengelolaan kepentingan berbeda menjadi keputusan bersama yang ditinjau ulang. P5=4: mengoreksi empat pergeseran kata AI, menjelaskan keputusan terima/tolak dan keterbatasan uji. Instruksi tutorial masih mewajibkan satu penolakan AI tanpa syarat; ini dicatat sebagai batas. Tidak mengklaim kontribusi K-V02/P-V02 milik rekan atau seluruh learning path sebagai karya pribadi.'}
results=[]
for nim,repo,paths,vectors,ps in specs:
 r=next(r for r in range(8,73)if w['Sheet-1'].cell(r,3).value==nim)
 p={'nim':nim,'nama':w['Sheet-1'].cell(r,4).value,'date':'2026-12-13','decision':'Penilaian ulang UAS dan pembaruan spreadsheet/buku atas instruksi dosen; aspek tertulis saja.','row':r,'artifacts':[],'project_scores':ps,'project_note':notes[nim]}
 for k,path in enumerate(paths):
  s=next(x for x in data['sources']if x['repo']==repo and x['path']==path)
  p['artifacts'].append({'jenis':['paper','slide'][k],'scores':vectors[k],'score4':statistics.mean(vectors[k]),'url':s['display_url'],'sha':s['sha'],'reasons':reasons[nim][k]})
 p['sources']=[x for x in data['sources']if x['repo']==repo]+[x for x in data['projects']if ('01-knowledge'in x['path'])==(nim=='18225051')]
 p['project_evidence']=[x['display_url']for x in p['sources']if not x['path']in paths]
 p['project_evidence']+=['https://github.com/azral1962/kipp-triune-academic-commons/pull/9#pullrequestreview-6214213835','https://github.com/azral1962/kipp-triune-academic-commons/pull/9#pullrequestreview-6214298187']if nim=='18225051'else['https://github.com/azral1962/kipp-triune-academic-commons/pull/26#issuecomment-7455199026','https://github.com/azral1962/kipp-triune-academic-commons/pull/26#issuecomment-7455247980']
 results.append(p)
old=json.loads((R/'assessment-taida/update-uas-20261213/18225017.json').read_text(encoding='utf-8'))
assert data['aquilla']['head']=='e2f496a72dea9305f66b7f57bd0e55c5b575bf36'
assert [data['aquilla'][k]['sha']for k in ['paper','slide']]==[x['sha']for x in old['artifacts']]
old['decision']='Diperiksa ulang atas instruksi dosen; commit dan blob paper/slide tetap sama. Skor terdahulu dipertahankan.'
old['project_note']='Pemeriksaan ulang 13 Desember: commit repo masih e2f496a72dea; blob paper 6ff97a00efc0 dan slide a68b24957728 sama. '+old['project_note']
old['project_evidence']=[s['display_url']for s in old['sources']if s.get('display_url')]
results.append(old)
for p in results:
 r=p['row'];cs=[w['Sheet-1'].cell(r,c).value for c in range(6,10)]
 p['before']={'cpmk':cs,'uts4':w['Sheet-3'].cell(r,12).value,'uas4':w['Sheet-4'].cell(r,16).value,'final100':w['Sheet-1'].cell(r,12).value,'letter':w['Sheet-1'].cell(r,13).value}
 p['project_score4']=sum(a*b for a,b in zip(p['project_scores'],[.1875,.25,.25,.1875,.125]));p['taida4']=statistics.mean(a['score4']for a in p['artifacts']);p['uas4']=statistics.mean([p['taida4'],p['project_score4']]);p['cpmk4']=statistics.mean([p['before']['uts4'],p['uas4']]);p['final100']=statistics.mean(cs[:3]+[p['cpmk4']])*25
 p['letter']=next(g for cut,g in [(90,'A'),(80,'AB'),(70,'B'),(60,'BC'),(50,'C'),(40,'D'),(0,'E')]if p['final100']>=cut)
 (A/(p['nim']+'.json')).write_text(json.dumps(p,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps([{k:p[k]for k in ['nim','taida4','project_score4','uas4','cpmk4','final100','letter']}for p in results]))
