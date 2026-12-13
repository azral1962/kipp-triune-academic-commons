import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '@oai/artifact-tool';
const runDate=process.argv.find(x=>x.startsWith('--date='))?.split('=')[1]??'20261212';
if(!/^\d{8}$/.test(runDate))throw Error('Invalid date');
const root=path.resolve(import.meta.dirname,'..'),audit=path.join(import.meta.dirname,'refresh-weekly-'+runDate);
const input=JSON.parse(await fs.readFile(path.join(audit,'input.json'),'utf8'));
const file=path.join(root,'outputs/rekap-nilai-kipp-20261211/rekap-nilai-akhir-kipp.xlsx');
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(audit,'before.xlsx.bak')));
const s=wb.worksheets.getItem('Sheet-2'),m=wb.worksheets.getItem('Sheet-1');
const preview=async(name,sheetName,range)=>fs.writeFile(path.join(audit,name),new Uint8Array(await(await wb.render({sheetName,range,scale:1.2,format:'png'})).arrayBuffer()));
if(process.argv.includes('--preview')){await preview('before.png','Sheet-2','B7:L13');console.log('Preview ready');process.exit(0);}
for(const d of input.rows){if(s.getRange(`B${d.row}`).values[0][0]!==d.nim)throw Error('NIM mismatch');s.getRange(`E${d.row}:R${d.row}`).values=[d.scores];s.getRange(`X${d.row}`).values=[[d.total]];}
s.getRange('B76').values=[['Sumber skor mingguan: assessments/bahan/nilai-sementara.md. '+input.source_updated]];
s.getRange('B77').values=[['SHA256: '+input.source_sha256]];
wb.recalculate();
// Temporary missing and zero inputs must propagate through the existing mapping.
const r=8,original=s.getRange(`F${r}`).values[0][0];
s.getRange(`F${r}`).values=[['BT']];wb.recalculate();if(Math.abs(m.getRange(`F${r}`).values[0][0]-3)>1e-9)throw Error('BT exclusion failed');
s.getRange(`F${r}`).values=[[0]];wb.recalculate();if(Math.abs(m.getRange(`F${r}`).values[0][0]-2)>1e-9)throw Error('Zero handling failed');
s.getRange(`F${r}`).values=[[original]];wb.recalculate();
await preview('after.png','Sheet-2','B7:L13');await preview('after-final.png','Sheet-1','C8:M16');
await fs.writeFile(path.join(audit,'inspect.ndjson'),(await wb.inspect({kind:'region',sheetId:'Sheet-1',range:'C8:M16',include:'values,formulas',maxChars:6000})).ndjson);
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:20},maxChars:1500})).ndjson);
await(await SpreadsheetFile.exportXlsx(wb)).save(file);console.log('Weekly scores refreshed; BT and zero propagation verified.');
