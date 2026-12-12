import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '@oai/artifact-tool';
const root=path.resolve(import.meta.dirname,'..'),audit=path.join(import.meta.dirname,'tio-recheck-20261212');
await fs.mkdir(audit,{recursive:true});
const file=path.join(root,'outputs/rekap-nilai-kipp-20261211/rekap-nilai-akhir-kipp.xlsx');
try{await fs.access(path.join(audit,'before.xlsx.bak'));}catch{await fs.copyFile(file,path.join(audit,'before.xlsx.bak'));}
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(file)),s=wb.worksheets.getItem('Sheet-3');
const i=wb.worksheets.getItem('Sheet-1').getRange('C8:C72').values.findIndex(x=>x[0]==='18225057');if(i<0)throw Error('Missing Tio');
const row=i+8,detail=88+5*i;
await fs.writeFile(path.join(audit,'before.png'),new Uint8Array(await(await wb.render({sheetName:'Sheet-3',range:`B${detail}:M${detail}`,scale:1.2,format:'png'})).arrayBuffer()));
if(process.argv.includes('--preview'))process.exit(0);
const note='Pemeriksaan ulang 12 Desember 2026 atas tautan main yang diberikan dosen: blob 8f121bbce5032770b195a49e04ae2c9fdb98a1ce masih sama. Berkas berakhir di tengah baris Action pada tabel TAIDA sebelum transkrip U001–U004. Tujuan dan rencana tersedia; dialog diri, respons, revisi pesan, uji ulang serta refleksi belum ditampilkan. Skor parsial sebelumnya [3,2,2,BT,BT,2] dipertahankan; CPMK2 dan nilai akhir tetap BT, bukan nol.';
s.getRange(`P${detail}`).values=[[note]];
s.getRange(`O${row}`).values=[['12 Des 2026: UTS-1 diperiksa ulang dari tautan dosen; blob sama dan berkas masih terpotong. CPMK2 serta nilai akhir tetap BT. Empat sesi profesional dipertahankan.']];
wb.recalculate();if(wb.worksheets.getItem('Sheet-1').getRange(`G${row}`).values[0][0]!=='BT')throw Error('CPMK2 changed');
await(await SpreadsheetFile.exportXlsx(wb)).save(file);console.log(JSON.stringify({row,detail,note}));
