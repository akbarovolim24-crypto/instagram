const {chromium}=require('playwright');const path=require('path');
(async()=>{const [,,out,fps,from,to,scale]=process.argv;const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:+scale||1});
await p.goto('file://'+path.join(__dirname,'scene.html'));await p.waitForFunction('window.ready');
for(let f=+from;f<+to;f++){await p.evaluate(t=>draw(t),f/fps);
 await p.screenshot({path:`${out}/f${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:93});}
await b.close();})();
