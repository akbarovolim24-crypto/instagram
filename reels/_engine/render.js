// node _engine/render.js <scene dir> <outdir> <fps> <workers> [t1,t2,... | all] [query]
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const root=path.join(__dirname,'..');
const mime={'.html':'text/html','.js':'text/javascript','.json':'application/json','.jpg':'image/jpeg','.png':'image/png'};
(async()=>{
 const [,,scene,out,fps,workers,times='all',q='']=process.argv;fs.mkdirSync(out,{recursive:true});
 const srv=http.createServer((r,s)=>{const f=path.join(root,decodeURIComponent(r.url.split('?')[0]));
  fs.readFile(f,(e,d)=>{if(e){s.writeHead(404);return s.end()}s.writeHead(200,{'content-type':mime[path.extname(f)]||'application/octet-stream'});s.end(d)})}).listen(0);
 const port=srv.address().port;let list,next=0;
 await Promise.all([...Array(+workers)].map(async(_,w)=>{
  const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const p=await b.newPage({viewport:{width:1080,height:1920}});
  p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text()));
  await p.goto(`http://127.0.0.1:${port}/${scene}/scene.html?${q}`);await p.waitForFunction('window.ready',{timeout:60000});
  const dur=await p.evaluate('DUR');
  if(!list)list=times=='all'?[...Array(Math.round(dur*fps)).keys()].map(f=>[f/fps,`f${String(f).padStart(5,'0')}`]):times.split(',').map(t=>[+t,`t${t}`]);
  while(next<list.length){const [t,n]=list[next++];if(times=='all'&&fs.existsSync(`${out}/${n}.jpg`))continue;
   const d=await p.evaluate(t=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',.94)},t);
   fs.writeFileSync(`${out}/${n}.jpg`,Buffer.from(d.split(',')[1],'base64'));}
  await b.close();}));
 srv.close();
})();
