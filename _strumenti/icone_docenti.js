// Icone dell'app «Area docenti» (2026-11-30, Erila: installata come app riportava al sito generale).
// Logo ETNIE + pillola «docenti». Uso: node _strumenti/icone_docenti.js  -> docenti/icona-192.png, icona-512.png, apple-touch-icon.png
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();
const logo='data:image/png;base64,'+fs.readFileSync('icone/logo-etnie.png').toString('base64');
async function shot(s,out){const p=await b.newPage({viewport:{width:s,height:s}});
await p.setContent(`<html><body style="margin:0;font-family:Inter,system-ui,sans-serif"><div style="width:${s}px;height:${s}px;background:radial-gradient(circle at 35% 35%,#fff 0,#fff 45%,#e6f4f1 80%,#cdebe5 100%);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:${s*.02}px">
<img src="${logo}" style="width:${s*.78}px">
<div style="color:#fff;background:linear-gradient(90deg,#0f766e,#14967f);box-shadow:0 ${s*.015}px ${s*.04}px #0f766e55;border-radius:${s}px;font-weight:800;font-size:${s*.1}px;padding:${s*.012}px ${s*.07}px ${s*.022}px">docenti</div></div></body></html>`);
await p.waitForTimeout(200);await p.screenshot({path:out});await p.close();}
await shot(180,'docenti/apple-touch-icon.png');await shot(192,'docenti/icona-192.png');await shot(512,'docenti/icona-512.png');await b.close()})()
