// Shared helpers: easing, captions, title plate
window.W=1080;window.H=1920;window.GOLD='#E8B04A';window.NAVY='#0B1A2E';window.WHITE='#F4F1EA';
window.CLEAN=new URLSearchParams(location.search).has('clean'); // no text, for carousels and stories
window.NOCAP=CLEAN||new URLSearchParams(location.search).has('lbl'); // keep map labels, drop captions and title
window.cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
window.sm=(t,a,b)=>{const x=cl((t-a)/(b-a));return x*x*x*(x*(x*6-15)+10)};
window.out3=x=>1-Math.pow(1-cl(x),3);
window.win=(t,a,b,f=.2)=>cl((t-a)/f)*cl((b-t)/f);
window.font=(s,w=700)=>`${w} ${s}px "Inter Display","Inter",sans-serif`;
window.label=(g,s,x,y,o={})=>{g.save();g.globalAlpha*=o.a??1;g.font=font(o.s||40,o.w||600);g.textAlign=o.al||'center';g.textBaseline='middle';
 g.shadowColor='rgba(0,5,15,.95)';g.shadowBlur=14;g.lineJoin='round';g.strokeStyle='rgba(4,10,22,.75)';g.lineWidth=(o.s||40)/7;
 String(s).split('\n').forEach((l,i,A)=>{const yy=y+(i-(A.length-1)/2)*(o.s||40)*1.16;g.strokeText(l,x,yy);g.fillStyle=o.c||WHITE;g.fillText(l,x,yy)});g.restore()};
window.caption=(g,caps,t)=>{if(NOCAP)return;const c=caps.find(c=>t>=c[0]&&t<c[1]);if(!c)return;const L=c[2].split('\n');g.save();
 g.globalAlpha=cl((t-c[0])/.08);g.font=font(46,600);g.textAlign='center';g.textBaseline='middle';
 const w=Math.max(...L.map(l=>g.measureText(l).width))+56,h=L.length*58+26,y=1490-h/2;
 g.fillStyle='rgba(5,11,24,.72)';g.beginPath();g.roundRect(540-w/2,y,w,h,20);g.fill();g.fillStyle='#fff';L.forEach((l,i)=>g.fillText(l,540,y+13+29+i*58));g.restore()};
window.plate=(g,s,t,a,b,y=300)=>{if(NOCAP)return;const k=out3((t-a)/.25+.55)*cl((b-t)/.25);if(k<=0)return;const L=s.split('\n');g.save();g.globalAlpha=cl(k*1.4);
 g.translate(540,y);const z=.94+.06*k;g.scale(z,z);g.font=font(60,800);g.textAlign='center';g.textBaseline='middle';
 const w=Math.max(...L.map(l=>g.measureText(l).width))+72,h=L.length*74+38;g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=30;g.fillStyle=GOLD;
 g.beginPath();g.roundRect(-w/2,-h/2,w,h,22);g.fill();g.shadowBlur=0;g.fillStyle=NAVY;L.forEach((l,i)=>g.fillText(l,0,-h/2+19+37+i*74+2));g.restore()};
