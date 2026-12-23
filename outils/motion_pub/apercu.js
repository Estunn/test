// Captures fixes à des instants donnés : node apercu.js mots.json sortie_dossier t1 t2 ...
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const [words,dir,...ts]=process.argv.slice(2);const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});
pg.on('pageerror',e=>console.error('ERREUR PAGE',e.message));pg.on('console',m=>m.type()=='error'&&console.error('CONSOLE',m.text()));
await pg.goto('file://'+path.resolve(__dirname,'pub.html'));await pg.evaluate(()=>document.fonts.ready);await pg.waitForFunction(()=>[...document.images].every(i=>i.complete));
await pg.evaluate(w=>setWords(w),JSON.parse(fs.readFileSync(words)));
for(const t of ts){await pg.evaluate(t=>render(t),+t);await pg.screenshot({path:`${dir}/f_${t}.png`})}await br.close()})();
