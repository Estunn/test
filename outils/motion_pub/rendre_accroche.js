// node rendre_accroche.js <hook.json> <audio> <sortie.mp4> [apercu_dossier t1 t2 ...]
const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');const path=require('path');
(async()=>{const [hj,audio,out,prev,...ts]=process.argv.slice(2);const H=JSON.parse(fs.readFileSync(hj));
 const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.error('ERREUR PAGE',e.message));
 await pg.goto('file://'+path.resolve(__dirname,'pub.html'));await pg.evaluate(()=>document.fonts.ready);await pg.waitForFunction(()=>[...document.images].every(i=>i.complete));
 await pg.evaluate(w=>setWords(w),JSON.parse(fs.readFileSync(path.resolve(__dirname,'mots_v3.json'))).filter(w=>(w.start??w[1])>=4.4));await pg.evaluate(h=>{window.HOOK=h},H);
 if(prev){for(const t of ts){await pg.evaluate(t=>renderAll(t),+t);await pg.screenshot({path:`${prev}/h${H.kind}_${t}.png`})}await br.close();return}
 const F=30;const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-i','-','-i',audio,'-map','0:v','-map','1:a','-c:a','aac','-b:a','192k','-ar','48000','-af','loudnorm=I=-14:TP=-1.5','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-t',String(H.total),'-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
 for(let i=0;i<Math.round(H.total*F);i++){await pg.evaluate(t=>renderAll(t),i/F);const b=await pg.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r))}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await br.close();console.log('OK',out)})();
