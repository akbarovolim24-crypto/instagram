// node _engine/deck.js <stills dir> <out dir>
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const [,,st,out]=process.argv;
(async()=>{const root=path.join(__dirname,'..');const s=http.createServer((r,w)=>{const u=decodeURIComponent(r.url);const f=u.startsWith('/_stills/')?path.join(st,u.slice(9)):path.join(root,u);fs.readFile(f,(e,d)=>{w.writeHead(e?404:200,{'content-type':f.endsWith('html')?'text/html':'image/jpeg'});w.end(d)})}).listen(0);
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('requestfailed',r=>console.log('fail',r.url()));p.on('response',r=>r.status()>399&&console.log(r.status(),r.url()));
await p.goto(`http://127.0.0.1:${s.address().port}/_engine/deck.html`,{waitUntil:'networkidle'});await p.waitForFunction('window.ready');
for(const n of await p.evaluate('names')){const d=path.join(out,n.startsWith('story')?'stories':n.split('_')[0]);fs.mkdirSync(d,{recursive:true});await p.locator('#'+n).screenshot({path:`${d}/${n}.jpg`,type:'jpeg',quality:94});
 const o=await p.evaluate(n=>{const e=document.getElementById(n),t=e.querySelector('.t'),a=e.getBoundingClientRect(),b=t.getBoundingClientRect();return [b.top-a.top,a.bottom-b.bottom,t.scrollWidth-t.clientWidth]},n);if(o[0]<60||o[1]<60||o[2]>0)console.log('overflow',n,o)}
await b.close();s.close()})();
