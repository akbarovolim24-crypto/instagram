// node render.js <outdir> <fps> <from> <to>   — renders frames of scene.html with Playwright
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const [,,out,fps,from,to]=process.argv;const b=await chromium.launch({args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
const crops=path.join(__dirname,'crops.json');
if(fs.existsSync(crops)) await p.addInitScript(`window.CROPS=${fs.readFileSync(crops,'utf8')}`);
await p.goto('file://'+path.join(__dirname,'scene.html'));await p.waitForFunction('window.ready');
for(let f=+from;f<+to;f++){await p.evaluate(t=>draw(t),f/fps);
 await p.screenshot({path:`${out}/f${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:93});}
await b.close();})();
