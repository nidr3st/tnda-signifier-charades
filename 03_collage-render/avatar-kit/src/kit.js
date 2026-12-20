// 造型庫繪製：每個 slot 固定格子大小，錨點相對格子左上角
const SLOT={ // [w,h]
 head:[120,120],hat:[150,110],torso:[160,180],upperarm:[60,100],forearm:[56,96],hand:[50,50],thigh:[70,120],shin:[64,120],foot:[90,60],prop:[150,170]};
const ANCHORS={
 head:{neck:[60,104],center:[60,60],radius:44},
 hat:{headCenter:[75,78]},
 torso:{neck:[80,22],shoulderL:[32,26],shoulderR:[128,26],hipL:[52,150],hipR:[108,150]},
 upperarm:{top:[30,18],bottom:[30,82]},
 forearm:{top:[28,18],wrist:[28,78]},
 hand:{wrist:[25,25]},
 thigh:{top:[35,18],knee:[35,100]},
 shin:{top:[32,16],ankle:[32,100]},
 foot:{ankle:[28,18],toeDir:[1,0]},
 prop:{grip:[75,60]},
};
const KC={khh:{a:'#12c7b5',b:'#ff3d9a',c:'#ff8a3d',d:'#ffe14d',e:'#2a1b5e'},ams:{a:'#f28c28',b:'#2f5fa8',c:'#b5412d',d:'#f4f1ea',e:'#2b2b2b'}};
function texOf(ctx,city,slot,v){const k=KC[city];
 if(city==='khh'){const L={
  torso:[()=>PT.dots(ctx,k.a,k.b,3),()=>PT.stripes(ctx,k.d,k.a,9),()=>PT.grain(ctx,'#ff8a3d',v),()=>PT.dots(ctx,'#3a7bd5','#bfe3ff',2.6),()=>PT.stripes(ctx,'#ffffff','#2a4a9a',7)],
  arm:[()=>PT.stripes(ctx,k.b,k.d,9),()=>PT.dots(ctx,k.a,k.b,3),()=>PT.grain(ctx,'#ff8a3d',2),()=>PT.dots(ctx,'#3a7bd5','#bfe3ff',2.6)],
  leg:[()=>PT.dots(ctx,k.c,'#fff0c8',2.4),()=>PT.stripes(ctx,'#2a1b5e','#7a5be0',8),()=>PT.grain(ctx,'#3a6a5a',4),()=>PT.dots(ctx,'#e8d9a0','#b59a50',2)]};return L[slot][v%L[slot].length]()}
 const L={
  torso:[()=>PT.brick(ctx,k.a,'#b5601a'),()=>PT.delft(ctx),()=>PT.grain(ctx,'#ff7a00',6),()=>PT.grain(ctx,'#f2c230',7),()=>PT.stripes(ctx,'#f4f1ea','#2f5fa8',8)],
  arm:[()=>PT.delft(ctx),()=>PT.brick(ctx,k.a,'#b5601a'),()=>PT.stripes(ctx,'#f4f1ea','#2f5fa8',8),()=>PT.grain(ctx,'#f2c230',7)],
  leg:[()=>PT.brick(ctx,k.c,'#7a2a1c'),()=>PT.grain(ctx,'#2f5fa8',8),()=>PT.stripes(ctx,'#3a3a3a','#6a6a6a',8),()=>PT.grain(ctx,'#8a7a5a',9)]};return L[slot][v%L[slot].length]()}
function cellDraw(ctx,slot,city,v,seed){ // 在目前原點畫一個部件；原點=格子左上
 const r=rng(seed*17+v*5+(city==='khh'?1:2)),k=KC[city];
 const S=(pts,f,o)=>sticker(ctx,pts,f,o);
 if(slot==='head'){const [cx,cy]=ANCHORS.head.center,R=44;S(torn(circ(cx,cy,R,28),r,1.8,14),headFill(ctx,cx,cy,R,city));
  ctx.save();path(ctx,circ(cx,cy,R-3));ctx.clip();iconHead(ctx,city,v,cx,cy,R);ctx.restore()}
 if(slot==='hat'){const [hx,hy]=ANCHORS.hat.headCenter;hat(ctx,city,v,hx,hy,r)}
 if(slot==='torso'){const t=[[30,24],[130,24],[116,158],[44,158]],f=texOf(ctx,city,'torso',v);S(torn([[22,20],[138,20],[120,166],[40,166]],r,3,18),f);
  ctx.save();ctx.lineWidth=0;if(v===2&&city==='khh'){ctx.fillStyle='#fff';ctx.font='700 46px sans-serif';ctx.textAlign='center';ctx.fillText('8',80,110)}
  if(v===3&&city==='khh'){ctx.fillStyle='rgba(255,255,255,.35)';ctx.fillRect(30,22,100,22)}
  if(city==='ams'&&v===2){ctx.fillStyle='#fff';ctx.font='700 30px sans-serif';ctx.textAlign='center';ctx.fillText('NL',80,104)}
  if(city==='ams'&&v===3){ctx.fillStyle='rgba(255,255,255,.35)';ctx.fillRect(28,22,104,22)}
  if(v===4||v===1&&city==='ams'){ctx.fillStyle='#d62828';ctx.beginPath();ctx.moveTo(80,22);ctx.lineTo(66,44);ctx.lineTo(94,44);ctx.fill()}ctx.restore()}
 if(slot==='upperarm')S(limbPts([30,12],[30,88],26,r),texOf(ctx,city,'arm',v));
 if(slot==='forearm')S(limbPts([28,12],[28,86],23,r),texOf(ctx,city,'arm',v));
 if(slot==='hand'){const f=[['#fff','#fff'],['#ffe9c8',0],['#2b2b2b',0],['#ffe14d',0]][v%4][0];S(torn(circ(25,25,15,12),r,1.2,10),f,{border:5});if(v===1){ctx.fillStyle='rgba(0,0,0,.15)';ctx.fillRect(18,22,14,3)}}
 if(slot==='thigh')S(limbPts([35,12],[35,106],34,r),texOf(ctx,city,'leg',v));
 if(slot==='shin')S(limbPts([32,10],[32,106],30,r),texOf(ctx,city,'leg',v));
 if(slot==='foot'){const cols=city==='khh'?['#ffe14d','#3a7bd5','#ff3d9a','#f6f0e2']:['#2f5fa8','#3a3a3a','#ffe14d','#b5412d'];const f=cols[v%4];
  const p=v===1?[[10,12],[46,12],[78,34],[78,50],[10,50]]:v===2?[[10,14],[40,14],[80,40],[80,48],[10,48]]:[[12,14],[44,14],[80,38],[80,50],[12,50]];
  S(torn(p,r,1.4,12),f,{border:6});ctx.fillStyle='#fff';ctx.fillRect(14,46,62,4)}
 if(slot==='prop')prop2(ctx,v,r)}
function iconHead(ctx,city,v,cx,cy,R){const sky=['#ff9a5a','#ffd48a','#f27a5a','#9ad0f0','#a7dcb0'];
 if(city==='khh'){ctx.fillStyle=['#2a1b5e','#1a5f8a','#8a1a1a','#3a3a5a','#2a6a3a'][v%5];
  if(v%5===0){const b=cx-R*.1;ctx.fillRect(b-R*.12,cy-R*.2,R*.24,R*1.3);ctx.beginPath();ctx.moveTo(b-R*.3,cy+R*.2);ctx.lineTo(b-R*.12,cy-R*.2);ctx.lineTo(b-R*.12,cy-R*.9);ctx.lineTo(b-R*.02,cy-R*.2);ctx.lineTo(b+R*.02,cy-R*.9);ctx.lineTo(b+R*.12,cy-R*.2);ctx.lineTo(b+R*.3,cy+R*.2);ctx.fill()}
  if(v%5===1){ctx.fillRect(cx-R,cy+R*.45,R*2,R);ctx.fillRect(cx-R*.5,cy-R*.6,R*.12,R*1.1);ctx.fillRect(cx-R*.5,cy-R*.6,R*.9,R*.1);ctx.fillRect(cx+R*.3,cy-R*.6,R*.05,R*.5)}
  if(v%5===2){ctx.beginPath();ctx.moveTo(cx-R*.8,cy+R*.1);ctx.quadraticCurveTo(cx,cy-R*.1,cx,cy-R*.5);ctx.quadraticCurveTo(cx,cy-R*.1,cx+R*.8,cy+R*.1);ctx.lineTo(cx+R*.6,cy+R*.2);ctx.lineTo(cx-R*.6,cy+R*.2);ctx.fill();ctx.fillRect(cx-R*.5,cy+R*.2,R,R*.8)}
  if(v%5===3){ctx.fillRect(cx-R*.8,cy-R*.1,R*1.6,R*.6);ctx.fillStyle='#fff';[-.5,-.1,.3].forEach(d=>ctx.fillRect(cx+R*d,cy,R*.25,R*.25))}
  if(v%5===4){ctx.fillRect(cx-R*.08,cy,R*.16,R);ctx.beginPath();ctx.arc(cx,cy-R*.15,R*.6,0,7);ctx.fill()}}
 else{const cols=['#8a4a2a','#6a6a6a','#d9a000','#2f5fa8','#9a9a9a'];ctx.fillStyle=cols[v%5];
  if(v%5===0){[[-.7,.1],[-.3,-.1],[.1,.15],[.5,0]].forEach(([dx,t],i)=>{const bx=cx+dx*R,by=cy+t*R;ctx.fillStyle=['#8a4a2a','#b5412d','#6b3a2a','#9a5a3a'][i];ctx.beginPath();ctx.moveTo(bx,cy+R);ctx.lineTo(bx,by+R*.25);ctx.lineTo(bx+R*.2,by-R*.1);ctx.lineTo(bx+R*.4,by+R*.25);ctx.lineTo(bx+R*.4,cy+R);ctx.fill()});ctx.fillStyle='rgba(47,95,168,.6)';ctx.fillRect(cx-R,cy+R*.55,R*2,R)}
  if(v%5===1){ctx.beginPath();ctx.arc(cx,cy+R*.9,R*.9,Math.PI,0);ctx.fill();ctx.fillStyle='rgba(47,95,168,.65)';ctx.fillRect(cx-R,cy+R*.6,R*2,R)}
  if(v%5===2){ctx.fillRect(cx-R*.7,cy-R*.3,R*1.4,R*.9);ctx.fillStyle='#fff';ctx.fillRect(cx-R*.5,cy-R*.15,R*.9,R*.3);ctx.fillStyle='#222';[-.45,.45].forEach(d=>{ctx.beginPath();ctx.arc(cx+R*d,cy+R*.65,R*.12,0,7);ctx.fill()})}
  if(v%5===3){ctx.strokeStyle='#2f5fa8';ctx.lineWidth=4;ctx.beginPath();ctx.arc(cx,cy+R*.1,R*.55,0,7);ctx.stroke();for(let i=0;i<8;i++){ctx.beginPath();ctx.moveTo(cx,cy+R*.1);ctx.lineTo(cx+Math.cos(i*.785)*R*.55,cy+R*.1+Math.sin(i*.785)*R*.55);ctx.stroke()}}
  if(v%5===4){ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(cx-R*.3,cy-R*.1,R*.35,0,7);ctx.arc(cx+R*.2,cy-R*.2,R*.4,0,7);ctx.arc(cx+R*.5,cy+R*.05,R*.3,0,7);ctx.fill();ctx.fillStyle='#fff';ctx.beginPath();ctx.moveTo(cx-R*.9,cy+R*.5);ctx.quadraticCurveTo(cx-R*.5,cy+R*.2,cx-R*.1,cy+R*.5);ctx.stroke()}}}
function hat(ctx,city,v,hx,hy,r){const S=(p,f,o)=>sticker(ctx,p,f,o);const top=hy-40;
 if(city==='khh'){
  if(v===0){S(torn([[hx-42,hy-30],[hx-34,top-6],[hx+34,top-6],[hx+42,hy-30]],r,1.5,12),'#ff3d9a');S(torn([[hx+10,hy-32],[hx+62,hy-26],[hx+60,hy-18],[hx+10,hy-22]],r,1,10),'#c01a70')} // 鴨舌帽
  if(v===1){S(torn([[hx-58,hy-26],[hx-34,top],[hx+34,top],[hx+58,hy-26],[hx+30,hy-34],[hx-30,hy-34]],r,1.5,12),PT.stripes(ctx,'#fff','#12c7b5',8))} // 漁夫帽
  if(v===2){S(torn(circ(hx,hy-26,44,24).filter(p=>p[1]<hy-22),r,1.2,12),'#ffe14d');ctx.fillStyle='#222';ctx.fillRect(hx-30,hy-36,60,8)} // 安全帽
  if(v===3){S(torn([[hx-52,hy-20],[hx-30,top-8],[hx+30,top-8],[hx+52,hy-20]],r,1.5,12),'#ffd23f')}}
 else{
  if(v===0){S(torn([[hx-40,hy-26],[hx-30,top-14],[hx+30,top-14],[hx+40,hy-26]],r,1.5,12),PT.stripes(ctx,'#2f5fa8','#f4f1ea',9));S(torn(circ(hx,top-14,9,10),r,1,8),'#fff')} // 針織帽
  if(v===1){S(torn([[hx-42,hy-30],[hx-34,top-6],[hx+34,top-6],[hx+42,hy-30]],r,1.5,12),'#f28c28');S(torn([[hx-62,hy-26],[hx-10,hy-32],[hx-10,hy-22],[hx-62,hy-18]],r,1,10),'#b5601a')}
  if(v===2){S(torn(circ(hx,hy-26,44,24).filter(p=>p[1]<hy-22),r,1.2,12),'#d62828');ctx.fillStyle='#fff';ctx.fillRect(hx-4,hy-70,8,40)}
  if(v===3){S(torn([[hx-54,hy-18],[hx-28,top-10],[hx+28,top-10],[hx+54,hy-18]],r,1.5,12),'#f2c230')}}}
function prop2(ctx,v,r){const S=(p,f,o)=>sticker(ctx,p,f,o);
 if(v===0){S(torn([[15,70],[40,26],[75,12],[110,26],[135,70]],r,1.5,12),PT.stripes(ctx,'#ff3d9a','#fff',8));ctx.strokeStyle='#222';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(75,70);ctx.lineTo(75,130);ctx.arc(63,130,12,0,Math.PI);ctx.stroke()}
 if(v===1){S(torn([[45,60],[105,60],[110,150],[40,150]],r,2,12),PT.grain(ctx,'#d9b77a'));S(torn([[70,60],[84,10],[104,16],[96,60]],r,1.5,10),'#e8c27a',{border:4})}
 if(v===2){S(torn([[50,52],[100,52],[94,120],[56,120]],r,1.5,10),'#f6f0e2');S(torn([[48,44],[102,44],[102,56],[48,56]],r,1,8),'#5a3a2a',{border:4});ctx.strokeStyle='#f6f0e2';ctx.lineWidth=5;ctx.beginPath();ctx.arc(104,86,12,-1.2,1.2);ctx.stroke();ctx.strokeStyle='rgba(255,255,255,.7)';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(70,36);ctx.quadraticCurveTo(64,24,72,14);ctx.stroke()}
 if(v===3){S(torn([[55,40],[95,40],[95,100],[55,100]],r,1.2,10),'#2b2b2b');ctx.fillStyle='#8fd0ff';ctx.fillRect(60,48,30,44)}
 if(v===4){S(torn([[35,30],[115,30],[120,150],[30,150]],r,2,12),PT.grain(ctx,'#3a6a5a'));ctx.fillStyle='#2a4a3a';ctx.fillRect(45,60,60,28)}
 if(v===5){S(torn([[20,40],[130,40],[130,110],[20,110]],r,2,14),PT.dots(ctx,'#e8e2d0','#c8c0a8',1.4));ctx.fillStyle='#222';for(let i=0;i<4;i++)ctx.fillRect(34,54+i*12,80,4)}}
