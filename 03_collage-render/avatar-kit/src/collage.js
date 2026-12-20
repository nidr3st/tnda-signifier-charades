// 拼貼線索 v1 小樣：骨架 → 剪貼部件。全部程式繪製，照片位置用「照片替身」(漸層+網點)
function rng(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const PAPER='#f6f0e2';
function mk(w,h,fn){const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);return c}
function pat(ctx,fn,w=16,h=16){return ctx.createPattern(mk(w,h,fn),'repeat')}
const PT={
 dots:(ctx,bg,fg,r=2.6)=>pat(ctx,(g,w,h)=>{g.fillStyle=bg;g.fillRect(0,0,w,h);g.fillStyle=fg;[[4,4],[12,12]].forEach(p=>{g.beginPath();g.arc(p[0],p[1],r,0,7);g.fill()})}),
 stripes:(ctx,a,b,w=10)=>pat(ctx,(g,W,H)=>{g.fillStyle=a;g.fillRect(0,0,W,H);g.fillStyle=b;g.save();g.translate(W/2,H/2);g.rotate(-0.7);g.fillRect(-W,-w/2,W*2,w/2);g.fillRect(-W,w*1.2,W*2,w/2);g.restore()},w*2,w*2),
 brick:(ctx,a,b)=>pat(ctx,(g,w,h)=>{g.fillStyle=a;g.fillRect(0,0,w,h);g.strokeStyle=b;g.lineWidth=2;g.strokeRect(0,0,w,h/2);g.strokeRect(-w/2,h/2,w,h/2);g.strokeRect(w/2,h/2,w,h/2)},28,16),
 delft:(ctx)=>pat(ctx,(g,w,h)=>{g.fillStyle='#f4f1ea';g.fillRect(0,0,w,h);g.strokeStyle='#2f5fa8';g.lineWidth=2.2;g.beginPath();g.moveTo(0,10);g.quadraticCurveTo(7,2,14,10);g.quadraticCurveTo(21,18,28,10);g.stroke();g.beginPath();g.arc(14,22,3,0,7);g.stroke()},28,28),
 grid:(ctx,bg,ln)=>pat(ctx,(g,w,h)=>{g.fillStyle=bg;g.fillRect(0,0,w,h);g.strokeStyle=ln;g.lineWidth=1;g.strokeRect(0,0,w,h)},28,28),
 grain:(ctx,bg,seed=3)=>pat(ctx,(g,w,h)=>{g.fillStyle=bg;g.fillRect(0,0,w,h);const r=rng(seed);for(let i=0;i<260;i++){g.fillStyle=r()<.5?'rgba(0,0,0,.05)':'rgba(255,255,255,.07)';g.fillRect(r()*w,r()*h,2,2)}},128,128),
};
// 撕邊多邊形：沿每條邊加抖動點
function torn(pts,rnd,amp=3,step=22){const out=[];for(let i=0;i<pts.length;i++){const a=pts[i],b=pts[(i+1)%pts.length];const n=Math.max(1,Math.round(Math.hypot(b[0]-a[0],b[1]-a[1])/step));for(let k=0;k<n;k++){const t=k/n;out.push([a[0]+(b[0]-a[0])*t+(rnd()-.5)*amp*2,a[1]+(b[1]-a[1])*t+(rnd()-.5)*amp*2])}}return out}
function path(ctx,pts){ctx.beginPath();pts.forEach((p,i)=>i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1]));ctx.closePath()}
function sticker(ctx,pts,fill,o={}){ // 白邊貼紙＋投影
  ctx.save();ctx.globalAlpha=o.a??1;
  if(o.shadow!==false){ctx.shadowColor='rgba(0,0,0,.38)';ctx.shadowOffsetX=3;ctx.shadowOffsetY=6;ctx.shadowBlur=9}
  path(ctx,pts);ctx.lineJoin='round';ctx.lineWidth=o.border??7;ctx.strokeStyle=o.bc||PAPER;ctx.stroke();ctx.shadowColor='transparent';
  ctx.fillStyle=fill;ctx.fill();ctx.restore()}
function circ(cx,cy,r,n=28){const p=[];for(let i=0;i<n;i++){const a=i/n*Math.PI*2;p.push([cx+Math.cos(a)*r,cy+Math.sin(a)*r])}return p}
function limbPts(A,B,w,rnd){const dx=B[0]-A[0],dy=B[1]-A[1],L=Math.hypot(dx,dy)||1,nx=-dy/L*w/2,ny=dx/L*w/2;const e=w*.12;
  return torn([[A[0]+nx,A[1]+ny],[B[0]+nx*.8,B[1]+ny*.8],[B[0]-nx*.8,B[1]-ny*.8],[A[0]-nx,A[1]-ny]],rnd,e,16)}
// 城市配色與材質
function kit(ctx,city){
  if(city==='khh')return{torso:PT.dots(ctx,'#12c7b5','#ff3d9a',3),arm:PT.stripes(ctx,'#ff3d9a','#ffe14d',9),leg:PT.dots(ctx,'#ff8a3d','#fff0c8',2.4),hand:'#fff',foot:'#ffe14d',head:['#ff9a5a','#ff3d9a','#2a1b5e']};
  return{torso:PT.brick(ctx,'#f28c28','#b5601a'),arm:PT.delft(ctx),leg:PT.brick(ctx,'#b5412d','#7a2a1c'),hand:'#fff',foot:'#2f5fa8',head:['#fbeec4','#9ec3e6','#cfe3f2']}}
function headFill(ctx,x,y,r,city){const g=ctx.createLinearGradient(x,y-r,x,y+r);const h=kit(ctx,city).head;g.addColorStop(0,h[0]);g.addColorStop(.6,h[1]);g.addColorStop(1,h[2]);return g}
// 臉部替身：圓形「照片」，裡面是城市地標剪影（真實版換成照片剪裁）
function drawHead(ctx,x,y,r,city,rnd,a=1){
  sticker(ctx,torn(circ(x,y,r),rnd,r*.04,14),headFill(ctx,x,y,r,city),{a});
  ctx.save();ctx.globalAlpha=a;path(ctx,circ(x,y,r-3));ctx.clip();
  if(city==='khh'){ctx.fillStyle='#2a1b5e';const b=x-r*.1;ctx.fillRect(b-r*.12,y-r*.2,r*.24,r*1.3);ctx.beginPath();ctx.moveTo(b-r*.3,y+r*.2);ctx.lineTo(b-r*.12,y-r*.2);ctx.lineTo(b-r*.12,y-r*.9);ctx.lineTo(b-r*.02,y-r*.2);ctx.lineTo(b+r*.02,y-r*.9);ctx.lineTo(b+r*.12,y-r*.2);ctx.lineTo(b+r*.3,y+r*.2);ctx.fill();ctx.fillRect(x+r*.3,y+r*.1,r*.5,r);ctx.fillStyle='#ffe14d';ctx.beginPath();ctx.arc(x+r*.35,y-r*.45,r*.2,0,7);ctx.fill()}
  else{ctx.fillStyle='#8a4a2a';[[-.7,.1,.4],[-.3,-.1,.38],[.1,.15,.4],[.5,0,.4]].forEach(([dx,top,w],i)=>{const bx=x+dx*r,by=y+top*r;ctx.fillStyle=['#8a4a2a','#b5412d','#6b3a2a','#9a5a3a'][i];ctx.beginPath();ctx.moveTo(bx,y+r);ctx.lineTo(bx,by+r*.25);ctx.lineTo(bx+w*r*.5,by-r*.1);ctx.lineTo(bx+w*r,by+r*.25);ctx.lineTo(bx+w*r,y+r);ctx.fill();ctx.fillStyle='#f6f0e2';ctx.fillRect(bx+w*r*.3,by+r*.4,w*r*.4,r*.18)});ctx.fillStyle='rgba(47,95,168,.6)';ctx.fillRect(x-r,y+r*.55,r*2,r)}
  ctx.restore()}
function P(c,p){return[c.cx+p[0]*c.s,c.cy+p[1]*c.s]}
// 化身：骨架 j → 剪貼部件。opts.parts 可只畫指定部件；opts.a 透明度
function drawAvatar(ctx,c,j,city,seed=1,o={}){
  const rnd=rng(seed),K=kit(ctx,city),a=o.a??1,W=c.s*0.075,only=o.only;
  const has=n=>!only||only.includes(n);
  const pt=n=>P(c,j[n]);
  const limb=(n,A,B,w,f)=>{if(has(n))sticker(ctx,limbPts(pt(A),pt(B),w,rnd),f,{a,shadow:o.shadow})};
  limb('legR','hipR','knR',W*1.25,K.leg);limb('legR2','knR','anR',W*1.1,K.leg);limb('legL','hipL','knL',W*1.25,K.leg);limb('legL2','knL','anL',W*1.1,K.leg);
  if(has('foot')){[['anL',-1],['anR',1]].forEach(([n,s])=>{const p=pt(n);sticker(ctx,torn([[p[0]-W*.5,p[1]-W*.2],[p[0]+W*.5*s+s*W*.4,p[1]],[p[0]+W*.4*s,p[1]+W*.45],[p[0]-W*.5,p[1]+W*.45]],rnd,2,12),K.foot,{a,shadow:o.shadow})})}
  if(has('torso')){const t=['shL','shR','hipR','hipL'].map(pt);const m=[(t[0][0]+t[1][0])/2,(t[0][1]+t[1][1])/2];sticker(ctx,torn([[t[0][0]-W*.2,t[0][1]-W*.1],[t[1][0]+W*.2,t[1][1]-W*.1],[t[2][0]+W*.3,t[2][1]+W*.2],[t[3][0]-W*.3,t[3][1]+W*.2]],rnd,3,18),K.torso,{a,shadow:o.shadow})}
  limb('armL','shL','elL',W,K.arm);limb('armL2','elL','wrL',W*.92,K.arm);limb('armR','shR','elR',W,K.arm);limb('armR2','elR','wrR',W*.92,K.arm);
  if(has('hand'))['wrL','wrR'].forEach(n=>{const p=pt(n);sticker(ctx,torn(circ(p[0],p[1],W*.55,12),rnd,1.5,10),K.hand,{a,shadow:o.shadow})});
  if(has('head')){const h=pt('head');drawHead(ctx,h[0],h[1],c.s*.1,city,rnd,a)}}
// 場景小物
function tape(ctx,x,y,w,h,rot,col='rgba(255,226,120,.72)'){ctx.save();ctx.translate(x,y);ctx.rotate(rot);ctx.shadowColor='rgba(0,0,0,.25)';ctx.shadowOffsetY=2;ctx.shadowBlur=3;ctx.fillStyle=col;ctx.beginPath();const z=5;ctx.moveTo(-w/2,-h/2);for(let i=0;i<=h;i+=z)ctx.lineTo(-w/2+(i%10?2:-2),-h/2+i);ctx.lineTo(-w/2,h/2);ctx.lineTo(w/2,h/2);for(let i=h;i>=0;i-=z)ctx.lineTo(w/2+(i%10?-2:2),-h/2+i);ctx.lineTo(w/2,-h/2);ctx.closePath();ctx.fill();ctx.restore()}
function pin(ctx,x,y,col='#d62828'){ctx.save();ctx.shadowColor='rgba(0,0,0,.4)';ctx.shadowOffsetY=3;ctx.shadowBlur=4;ctx.fillStyle=col;ctx.beginPath();ctx.arc(x,y,9,0,7);ctx.fill();ctx.shadowColor='transparent';ctx.fillStyle='rgba(255,255,255,.55)';ctx.beginPath();ctx.arc(x-3,y-3,3,0,7);ctx.fill();ctx.restore()}
function string(ctx,A,B,sag=40,col='#d62828',w=3.5){ctx.save();ctx.strokeStyle=col;ctx.lineWidth=w;ctx.shadowColor='rgba(0,0,0,.35)';ctx.shadowOffsetY=4;ctx.shadowBlur=4;ctx.beginPath();ctx.moveTo(A[0],A[1]);ctx.quadraticCurveTo((A[0]+B[0])/2,Math.max(A[1],B[1])+sag,B[0],B[1]);ctx.stroke();ctx.restore()}
function label(ctx,t,x,y,sz=34,col='#1b1b1b',bg=PAPER,rot=0){ctx.save();ctx.translate(x,y);ctx.rotate(rot);ctx.font=`700 ${sz}px "WenQuanYi Zen Hei",sans-serif`;const w=ctx.measureText(t).width+sz*.9,h=sz*1.5;sticker(ctx,[[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]],bg,{border:4});ctx.fillStyle=col;ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(t,0,2);ctx.restore()}
// 線索貼紙
const CL={
 cloud(ctx,x,y,s,rnd,noRain){const cs=[[x-s*.55,y+s*.05,s*.45],[x-s*.1,y-s*.25,s*.55],[x+s*.45,y-s*.05,s*.5],[x+s*.05,y+s*.2,s*.5]];
  ctx.save();ctx.shadowColor='rgba(0,0,0,.35)';ctx.shadowOffsetY=6;ctx.shadowBlur=9;ctx.fillStyle=PAPER;ctx.strokeStyle=PAPER;ctx.lineWidth=14;cs.forEach(([a,b,r])=>{ctx.beginPath();ctx.arc(a,b,r,0,7);ctx.stroke();ctx.fill()});ctx.restore();
  ctx.fillStyle=PT.dots(ctx,'#cfd8e6','#8fa3c0',2);cs.forEach(([a,b,r])=>{ctx.beginPath();ctx.arc(a,b,r,0,7);ctx.fill()});
  if(!noRain){ctx.fillStyle='#2f5fa8';for(let i=0;i<5;i++){ctx.beginPath();ctx.ellipse(x-s*.7+i*s*.36,y+s*.95+(i%2)*s*.15,s*.06,s*.14,.2,0,7);ctx.fill()}}},
 umbrella(ctx,x,y,s,rnd,fill){sticker(ctx,torn([[x-s,y],[x-s*.6,y-s*.7],[x,y-s*.95],[x+s*.6,y-s*.7],[x+s,y]],rnd,2,14),fill||PT.stripes(ctx,'#ff3d9a','#fff',8));ctx.strokeStyle='#222';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x,y+s*.9);ctx.arc(x-s*.2,y+s*.9,s*.2,0,Math.PI);ctx.stroke()},
 wheel(ctx,x,y,r,rnd){sticker(ctx,torn(circ(x,y,r,24),rnd,2,12),PT.grain(ctx,'#f6f0e2'));ctx.strokeStyle='#2f5fa8';ctx.lineWidth=5;ctx.beginPath();ctx.arc(x,y,r*.82,0,7);ctx.stroke();ctx.lineWidth=2;for(let i=0;i<10;i++){ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+Math.cos(i*.628)*r*.82,y+Math.sin(i*.628)*r*.82);ctx.stroke()}},
 ticket(ctx,x,y,w,h,rnd,txt){sticker(ctx,torn([[x-w/2,y-h/2],[x+w/2,y-h/2],[x+w/2,y+h/2],[x-w/2,y+h/2]],rnd,1.5,14),'#ffe14d');ctx.fillStyle='#1b1b1b';ctx.font='700 '+h*.32+'px "WenQuanYi Zen Hei"';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(txt,x,y);ctx.setLineDash([6,5]);ctx.strokeStyle='#1b1b1b';ctx.beginPath();ctx.moveTo(x+w*.28,y-h/2);ctx.lineTo(x+w*.28,y+h/2);ctx.stroke();ctx.setLineDash([])},
 car(ctx,x,y,s,rnd){sticker(ctx,torn([[x-s,y],[x-s*.8,y-s*.35],[x-s*.4,y-s*.4],[x-s*.2,y-s*.8],[x+s*.5,y-s*.8],[x+s*.7,y-s*.4],[x+s,y-s*.3],[x+s,y+s*.2],[x-s,y+s*.2]],rnd,2,14),'#ffd23f');ctx.fillStyle='#222';[-.55,.55].forEach(d=>{ctx.beginPath();ctx.arc(x+d*s,y+s*.2,s*.2,0,7);ctx.fill()})},
 box(ctx,x,y,s,rnd){sticker(ctx,torn([[x-s,y-s*.6],[x+s,y-s*.6],[x+s,y+s*.6],[x-s,y+s*.6]],rnd,2,14),PT.grain(ctx,'#c99a5b'));tape(ctx,x,y-s*.6,s*.5,s*.5,0,'rgba(240,230,200,.8)')},
 ball(ctx,x,y,r,rnd){sticker(ctx,torn(circ(x,y,r,22),rnd,2,12),'#e8742a');ctx.strokeStyle='#2a1a10';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(x-r,y);ctx.lineTo(x+r,y);ctx.moveTo(x,y-r);ctx.lineTo(x,y+r);ctx.arc(x-r*1.05,y,r*.8,-.9,.9);ctx.moveTo(x+r*.2,y);ctx.arc(x+r*1.05,y,r*.8,Math.PI-.9,Math.PI+.9);ctx.stroke()},
};
// 城市天際線剪貼（照片替身）
function skyline(ctx,city,x0,x1,base,rnd){
  if(city==='khh'){ // 高雄：85 大樓、港口吊車、貨櫃
    const bx=x0+(x1-x0)*.62;sticker(ctx,torn([[bx-34,base],[bx-34,base-150],[bx-62,base-210],[bx-34,base-230],[bx-34,base-330],[bx-12,base-420],[bx,base-330],[bx+12,base-420],[bx+34,base-330],[bx+34,base-230],[bx+62,base-210],[bx+34,base-150],[bx+34,base]],rnd,2,18),PT.dots(ctx,'#1a7f8e','#7ff0e0',2.2));
    for(let i=0;i<1;i++){const gx=x0+(x1-x0)*.82;sticker(ctx,torn([[gx,base],[gx,base-230],[gx+120,base-230],[gx+120,base-210],[gx+20,base-210],[gx+20,base]],rnd,2,14),'#ff8a3d')}
    ['#ff3d9a','#ffe14d','#12c7b5','#ff8a3d'].forEach((c,i)=>sticker(ctx,torn([[x0+20+i*70,base],[x0+20+i*70,base-46],[x0+80+i*70,base-46],[x0+80+i*70,base]],rnd,1.5,14),c,{border:5}));
  }else{ // 阿姆斯特丹：運河屋、山形牆
    const cols=['#8a4a2a','#b5412d','#6b3a2a','#9a5a3a','#7a3a24','#a85a3a'];let x=x0+10;let i=0;
    while(x<x1-50){const w=58+rnd()*18,h=210+rnd()*110;const top=base-h;const g=i%4,m=x+w/2;
      let gable;
      if(g===0)gable=[[x,top],[x,top-14],[x+w*.16,top-14],[x+w*.16,top-28],[x+w*.32,top-28],[x+w*.32,top-42],[x+w*.68,top-42],[x+w*.68,top-28],[x+w*.84,top-28],[x+w*.84,top-14],[x+w,top-14],[x+w,top]]; // 階梯
      else if(g===1){gable=[[x,top]];for(let k=0;k<=10;k++){const t=k/10;gable.push([x+w*t,top-8-Math.sin(t*Math.PI)*34-(t>.35&&t<.65?10:0)])}gable.push([x+w,top])} // 鐘形
      else if(g===2)gable=[[x,top],[x,top-12],[x+w*.2,top-20],[x+w*.3,top-44],[x+w*.5,top-52],[x+w*.7,top-44],[x+w*.8,top-20],[x+w,top-12],[x+w,top]]; // 頸形
      else gable=[[x,top],[m,top-46],[x+w,top]]; // 三角
      sticker(ctx,torn([[x,base],...gable,[x+w,base]],rnd,1.6,16),PT.brick(ctx,cols[i%6],'rgba(0,0,0,.25)'));
      // 高窗（三排、窄而高）與白窗框
      ctx.fillStyle='#f6f0e2';for(let r=0;r<4;r++)for(let q=0;q<2;q++)ctx.fillRect(x+w*.14+q*w*.44,top+16+r*54,w*.28,40);
      // 吊貨橫樑與吊鉤
      ctx.fillStyle='#3a2a20';ctx.fillRect(m-3,top-22,6,4);ctx.fillRect(m-1,top-22,2,12);ctx.fillRect(m-14,top-20,28,4);
      ctx.strokeStyle='#3a2a20';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(m+12,top-18);ctx.lineTo(m+12,top+4);ctx.stroke();
      x+=w+4;i++}}}
function sheet(ctx,W,H,bg){ctx.fillStyle=bg;ctx.fillRect(0,0,W,H)}

function prop(ctx,c,j,kind,rnd){const w=P(c,j.wrR);const s=c.s*(kind==='bag'?.12:.2);
 if(kind==='umb')CL.umbrella(ctx,w[0],w[1]-s*.35,s,rnd);
 if(kind==='bag'){const x=w[0],y=w[1];sticker(ctx,torn([[x-s*.45,y],[x+s*.45,y],[x+s*.5,y+s*1.1],[x-s*.5,y+s*1.1]],rnd,2,12),PT.grain(ctx,'#d9b77a'));sticker(ctx,torn([[x-s*.1,y],[x+s*.15,y-s*.9],[x+s*.35,y-s*.85],[x+s*.2,y]],rnd,1.5,10),'#e8c27a',{border:4});}
}
