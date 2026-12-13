import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '@oai/artifact-tool';
const root=path.resolve(import.meta.dirname,'..'),audit=path.join(root,'assessment-uts/adopt-jrf-20261213'),out=path.join(root,'outputs/rekap-nilai-kipp-20261211');
const results=JSON.parse(await fs.readFile(path.join(audit,'results.json'),'utf8'));
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(audit,'before.xlsx.bak'))),s=wb.worksheets.getItem('Sheet-3'),m=wb.worksheets.getItem('Sheet-1');
const preview=async(name,range)=>fs.writeFile(path.join(audit,name),new Uint8Array(await(await wb.render({sheetName:'Sheet-3',range,scale:1.2,format:'png'})).arrayBuffer()));
const tio=results.find(x=>x.nim==='18225037'),tr=88+5*(tio.row-8);
if(process.argv.includes('--preview')){await preview('before-ragawa.png',`B${tr}:M${tr}`);process.exit(0);}
const links=JSON.parse(await fs.readFile(path.join(audit,'before-links.json'),'utf8'));
for(const r of results){const d=JSON.parse(await fs.readFile(path.join(audit,r.nim+'.json'),'utf8'));if(m.getRange(`C${r.row}`).values[0][0]!==d.nim)throw Error('NIM mismatch');const detail=88+5*(r.row-8);
 for(let k=0;k<5;k++){const x=d.sessions[k],rr=detail+k;if(s.getRange(`D${rr}`).values[0][0]!==x.sesi)throw Error('Session mismatch');s.getRange(`E${rr}:J${rr}`).values=[x.scores];s.getRange(`N${rr}`).values=[['Penilaian ulang AI diadopsi dosen — 13 Des 2026']];s.getRange(`O${rr}`).values=[['Buka laporan '+x.sesi]];s.getRange(`P${rr}`).values=[[x.reason+' Batas: '+d.limitations+' Blob: '+x.blob_sha]];
 const link={sheet:'Sheet-3',cell:`O${rr}`,url:x.url,label:'Buka laporan '+x.sesi},old=links.find(y=>y.sheet===link.sheet&&y.cell===link.cell);if(old)Object.assign(old,link);else links.push(link);}
 s.getRange(`O${r.row}`).values=[['13 Desember 2026: penilaian ulang independen diadopsi dosen; makalah tetap BT. '+(d.nim==='18225057'?'UTS1 kini lengkap, menggantikan catatan berkas terpotong 12 Desember. ':d.nim==='18225077'?'UTS2a tetap BT: rekonstruksi ilustratif bukan bukti performa. ':'')+'Lihat rincian sesi dan audit adopsi.']];
}
s.getRange('B82').values=[['Riwayat: pemeriksaan ulang/adopsi dosen 11–13 Desember 2026. Jevon, Ragawa, dan Fayza diperbarui 13 Desember; skor, BT, alasan dan URL versi sumber tercatat pada rincian sesi.']];
wb.recalculate();const near=(a,b)=>{if(typeof a!=='number'||Math.abs(a-b)>1e-9)throw Error(`${a} vs ${b}`);};
for(const d of results){near(m.getRange(`G${d.row}`).values[0][0],d.cpmk2_4);near(s.getRange(`L${d.row}`).values[0][0],d.cpmk4_uts_4);near(m.getRange(`I${d.row}`).values[0][0],d.cpmk4_semester_4);near(m.getRange(`L${d.row}`).values[0][0],d.final100);if(m.getRange(`M${d.row}`).values[0][0]!==d.letter)throw Error('Grade mismatch');}
const original=s.getRange(`E${tr}`).values[0][0];s.getRange(`E${tr}`).values=[['BT']];wb.recalculate();if(m.getRange(`L${tio.row}`).values[0][0]!=='BT')throw Error('Missing dimension must block final');s.getRange(`E${tr}`).values=[[0]];wb.recalculate();near(m.getRange(`G${tio.row}`).values[0][0],20/6);s.getRange(`E${tr}`).values=[[original]];wb.recalculate();
await preview('after-ragawa.png',`B${tr}:M${tr}`);
await fs.writeFile(path.join(audit,'inspect.ndjson'),(await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:30},maxChars:1500})).ndjson);
await(await SpreadsheetFile.exportXlsx(wb)).save(path.join(out,'rekap-nilai-akhir-kipp.xlsx'));await fs.writeFile(path.join(out,'fixed-links.json'),JSON.stringify(links,null,2));console.log('Adopted three UTS reassessments; latest UAS and weekly scores retained.');
