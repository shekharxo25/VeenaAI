const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{ const [board,out,...ts]=process.argv.slice(2); const b=await chromium.launch();
 let html=fs.readFileSync(board,'utf8').replace(/<script src="\.\/support\.js"><\/script>/,'').replace(/\{\{\s*theme\s*\}\}/g,'').replace(/<script type="text\/x-dc"[\s\S]*?<\/script>/,'');
 const tmp=path.join(path.dirname(board),'.__f.html'); fs.writeFileSync(tmp,html);
 const p=await b.newPage({viewport:{width:1440,height:1090}}); await p.goto('file://'+path.resolve(tmp),{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready);
 for(const t of ts){ await p.evaluate(t=>{document.getAnimations().forEach(a=>{a.pause(); a.currentTime=Number(t)*1000;});},t); await p.screenshot({path:`${out}/demo_${t}.png`,clip:{x:60,y:220,width:310,height:700}}); }
 fs.unlinkSync(tmp); await b.close(); })();
