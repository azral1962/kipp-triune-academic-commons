import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '@oai/artifact-tool';
const root=path.resolve(import.meta.dirname,'..'),audit=path.join(root,process.env.KIPP_UAS_AUDIT || 'assessment-taida/update-uas-20261213');
const file=path.join(root,'outputs/rekap-nilai-kipp-20261211/rekap-nilai-akhir-kipp.xlsx'),backup=path.join(audit,'before.xlsx.bak');
try{await fs.access(backup);}catch{await fs.copyFile(file,backup);await fs.copyFile(path.join(root,'outputs/rekap-nilai-kipp-20261211/fixed-links.json'),path.join(audit,'before-links.json'));}
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(backup)),s=wb.worksheets.getItem('Sheet-4'),m=wb.worksheets.getItem('Sheet-1');
const ds=await Promise.all((process.env.KIPP_UAS_NIMS || '18225091,18225033,18225017').split(',').map(async nim=>JSON.parse(await fs.readFile(path.join(audit,nim+'.json'),'utf8'))));
const preview=async(name,sh,range)=>fs.writeFile(path.join(audit,name),new Uint8Array(await(await wb.render({sheetName:sh,range,scale:1.2,format:'png'})).arrayBuffer()));
if(process.argv.includes('--preview')){const r=88+2*(ds[1].row-8);await preview('before.png','Sheet-4',`B${r}:L${r+1}`);process.exit(0);}
const links=JSON.parse(await fs.readFile(path.join(audit,'before-links.json'),'utf8'));
for(const d of ds){
 if(m.getRange(`C${d.row}`).values[0][0]!==d.nim)throw Error('Identity mismatch');
 const rr=88+2*(d.row-8);
 for(let k=0;k<2;k++){const a=d.artifacts[k],r=rr+k;s.getRange(`E${r}:I${r}`).values=[a.scores];s.getRange(`M${r}`).values=[['Buka '+a.jenis]];s.getRange(`N${r}`).values=[['Pembaruan UAS dosen, 13 Desember 2026. '+a.reasons.join(' ')+' Blob '+a.sha]];const link={sheet:'Sheet-4',cell:`M${r}`,url:a.url,label:'Buka '+a.jenis};const old=links.find(x=>x.sheet===link.sheet&&x.cell===link.cell);if(old)Object.assign(old,link);else links.push(link);}
 s.getRange(`H${d.row}:L${d.row}`).values=[d.project_scores];
 s.getRange(`N${rr}`).values=[['Pembaruan UAS dosen, 13 Desember 2026. '+d.artifacts[0].reasons.join(' ')+' '+d.project_note+' Blob '+d.artifacts[0].sha]];
}
wb.recalculate();
const near=(a,b)=>{if(typeof a!=='number'||Math.abs(a-b)>1e-9)throw Error(`Mismatch ${a} vs ${b}`);};
for(const d of ds){near(s.getRange(`P${d.row}`).values[0][0],d.uas4);near(m.getRange(`I${d.row}`).values[0][0],d.cpmk4);near(m.getRange(`L${d.row}`).values[0][0],d.final100);if(m.getRange(`M${d.row}`).values[0][0]!==d.letter)throw Error('Letter');}
// Check dependent TAIDA and semester calculations on a temporary missing artifact.
const d=ds[1],r=88+2*(d.row-8),original=s.getRange(`E${r}`).values[0][0];s.getRange(`E${r}`).values=[['BT']];wb.recalculate();near(s.getRange(`G${d.row}`).values[0][0],d.artifacts[1].score4);s.getRange(`E${r}`).values=[[original]];wb.recalculate();
for(const d of ds){const r=88+2*(d.row-8);await preview(`after-${d.nim}.png`,'Sheet-4',`B${r}:L${r+1}`);}
await fs.writeFile(path.join(audit,'inspect.ndjson'),(await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:30},maxChars:1500})).ndjson);
await(await SpreadsheetFile.exportXlsx(wb)).save(file);await fs.writeFile(path.join(root,'outputs/rekap-nilai-kipp-20261211/fixed-links.json'),JSON.stringify(links,null,2));console.log('UAS updated; three dependent final grades reconciled.');
