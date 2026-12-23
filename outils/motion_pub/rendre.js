// Rend pub.html image par image (Playwright) et assemble la vidéo avec la voix (ffmpeg).
// Usage : node rendre.js <mots.json> <voix.mp3> <sortie.mp4> [duree] [fps] [debut] [fin]
const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');const path=require('path');
(async()=>{
 const [words,voice,out,dur='36',fps='30',from,to]=process.argv.slice(2);
 const D=+dur,F=+fps,a=from?+from:0,b=to?+to:D;
 const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 pg.on('pageerror',e=>console.error('ERREUR PAGE',e.message));
 await pg.goto('file://'+path.resolve(__dirname,'pub.html'));await pg.evaluate(()=>document.fonts.ready);
 await pg.waitForFunction(()=>[...document.images].every(i=>i.complete));
 await pg.evaluate(w=>setWords(w),JSON.parse(fs.readFileSync(words)));
 const args=['-y','-loglevel','error','-f','image2pipe','-framerate',String(F),'-i','-'];
 if(!from)args.push('-i',voice,'-map','0:v','-map','1:a','-c:a','aac','-b:a','192k','-ar','48000','-af','loudnorm=I=-14:TP=-1.5');
 args.push('-c:v','libx264','-pix_fmt','yuv420p','-preset','medium','-crf','19','-r',String(F),'-t',String(b-a),'-movflags','+faststart',out);
 const ff=spawn('ffmpeg',args,{stdio:['pipe','inherit','inherit']});
 for(let i=Math.round(a*F);i<Math.round(b*F);i++){await pg.evaluate(t=>render(t),i/F);const buf=await pg.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%150==0)console.log('image',i)}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await br.close();console.log('OK',out);
})();
