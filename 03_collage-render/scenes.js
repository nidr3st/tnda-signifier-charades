const W=1600,H=900;
const cv=document.getElementById('c');cv.width=W;cv.height=H;const ctx=cv.getContext('2d');
const scene=location.hash.slice(1)||'A';
const av=(k,t)=>MOTIONS[k].f(t);
function paperBg(x,y,w,h,fill,rnd,edge='all'){sticker(ctx,torn([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],rnd,5,26),fill,{border:0,shadow:true})}
const SC={
A(){ // 總覽：兩城紙張在中線用膠帶和紅線接合
  const r=rng(7);sheet(ctx,W,H,'#2a2622');ctx.fillStyle=PT.grain(ctx,'#3a342d');ctx.fillRect(0,0,W,H);
  // 高雄紙
  ctx.fillStyle=PT.dots(ctx,'#14224a','#1f3a7a',3);ctx.fillRect(30,30,800,840);
  ctx.fillStyle='#ff3d9a';ctx.fillRect(30,640,800,6);
  // 阿姆斯特丹紙（左緣撕邊）
  const seam=[];for(let y=20;y<=880;y+=22)seam.push([790+(r()-.5)*26,y]);
  sticker(ctx,[[1570,20],[1570,880],...seam.slice().reverse()],PT.grid(ctx,'#efe4c8','rgba(120,100,60,.18)'),{border:0});
  // 天際線
  skyline(ctx,'khh',60,780,640,r);skyline(ctx,'ams',840,1560,640,r);
  // 地面條
  sticker(ctx,torn([[30,640],[800,640],[800,870],[30,870]],r,3,24),PT.grain(ctx,'#2c2f58'),{border:0});
  sticker(ctx,torn([[800,640],[1570,640],[1570,870],[800,870]],r,3,24),PT.grain(ctx,'#d9c9a0'),{border:0});
  // 化身
  {const c1={cx:330,cy:440,s:400},j1=av('umb',.5);prop(ctx,c1,j1,'umb',r);drawAvatar(ctx,c1,j1,'khh',3);const c2={cx:1250,cy:440,s:400},j2=av('buy',1);prop(ctx,c2,j2,'bag',r);drawAvatar(ctx,c2,j2,'ams',5);}
  // 線索貼紙與紅線
  CL.cloud(ctx,150,140,50,r);CL.ticket(ctx,600,130,130,56,r,'晴時多雨');CL.wheel(ctx,1470,150,48,r);CL.ticket(ctx,1000,130,120,54,r,'OV-chip');
  pin(ctx,150,215,'#d62828');pin(ctx,1470,205,'#d62828');pin(ctx,600,160,'#d62828');pin(ctx,1000,160,'#d62828');
  string(ctx,[150,215],[600,160],30);string(ctx,[600,160],[1000,160],60);string(ctx,[1000,160],[1470,205],30);
  // 接縫膠帶
  tape(ctx,800,330,150,48,-.35);tape(ctx,800,760,150,48,.3);
  // 時鐘
  [['19:30',110,790],['12:30',1490,790]].forEach(([t,x,y])=>{sticker(ctx,torn(circ(x,y,62,22),r,2,12),PAPER);ctx.fillStyle='#1b1b1b';ctx.font='700 34px sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(t,x,y)});
  label(ctx,'高雄',330,70,36,'#fff','#ff3d9a',-.04);label(ctx,'阿姆斯特丹',1250,70,36,'#fff','#2f5fa8',.03);
},
B(){ // 骨架 → 部件 → 化身
  const r=rng(11);sheet(ctx,W,H,'#2a2622');ctx.fillStyle=PT.grain(ctx,'#33302a');ctx.fillRect(0,0,W,H);
  sticker(ctx,torn([[30,30],[530,30],[530,870],[30,870]],r,4,26),'#15171c',{border:0});
  sticker(ctx,torn([[560,30],[1050,30],[1050,870],[560,870]],r,4,26),PT.dots(ctx,'#14224a','#1f3a7a',3),{border:0});
  sticker(ctx,torn([[1080,30],[1570,30],[1570,870],[1080,870]],r,4,26),PT.grid(ctx,'#efe4c8','rgba(120,100,60,.2)'),{border:0});
  const j=av('buy',1.2);const c0={cx:280,cy:330,s:400};
  const BONES=[['neck','shL'],['neck','shR'],['shL','elL'],['elL','wrL'],['shR','elR'],['elR','wrR'],['neck','head'],['shL','hipL'],['shR','hipR'],['hipL','hipR'],['hipL','knL'],['knL','anL'],['hipR','knR'],['knR','anR']];
  ctx.strokeStyle='#e8e8e8';ctx.lineWidth=4;BONES.forEach(([a,b])=>{const A=P(c0,j[a]),B=P(c0,j[b]);ctx.beginPath();ctx.moveTo(A[0],A[1]);ctx.lineTo(B[0],B[1]);ctx.stroke()});
  Object.values(j).forEach(p=>{const q=P(c0,p);ctx.fillStyle='#4de1ff';ctx.beginPath();ctx.arc(q[0],q[1],8,0,7);ctx.fill()});
  const hh=P(c0,j.head);ctx.strokeStyle='#e8e8e8';ctx.beginPath();ctx.arc(hh[0],hh[1],c0.s*.085,0,7);ctx.stroke();
  drawAvatar(ctx,{cx:805,cy:330,s:400},j,'khh',3);drawAvatar(ctx,{cx:1325,cy:330,s:400},j,'ams',5);
  // 箭頭
  ctx.fillStyle='#ffe14d';[[545],[1065]].forEach(([x])=>{ctx.beginPath();ctx.moveTo(x-22,300-26);ctx.lineTo(x+22,300);ctx.lineTo(x-22,300+26);ctx.fill()});
  // 部件包
  const kitRow=(cx0,cy0,city,seed)=>{const rr=rng(seed),K=kit(ctx,city);const items=[['limb',90,.075*370*1.25],['limb',80,.075*370*1.1],['limb',70,.075*370],['limb',64,.075*370*.92],['torso'],['head'],['hand'],['foot']];
    let x=cx0;const mk=(w,h)=>[[x-w/2,cy0-h/2],[x+w/2,cy0-h/2],[x+w/2,cy0+h/2],[x-w/2,cy0+h/2]];
    const parts=[['leg',34,110],['leg',30,100],['arm',28,90],['arm',26,84]];
    parts.forEach(([t,w,h],i)=>{ctx.save();ctx.translate(x,cy0);ctx.rotate((i-1.5)*.12);ctx.translate(-x,-cy0);sticker(ctx,torn(mk(w,h),rr,2,14),K[t]);ctx.restore();x+=w+18});
    ctx.save();ctx.translate(x+12,cy0);ctx.rotate(.05);ctx.translate(-x-12,-cy0);sticker(ctx,torn([[x-34,cy0-60],[x+58,cy0-60],[x+68,cy0+70],[x-44,cy0+70]],rr,3,18),K.torso);ctx.restore();x+=110;
    drawHead(ctx,x+10,cy0,40,city,rr);x+=84;sticker(ctx,torn(circ(x,cy0+18,22,12),rr,1.5,10),K.hand);x+=44;sticker(ctx,torn([[x-22,cy0],[x+30,cy0+8],[x+28,cy0+36],[x-22,cy0+36]],rr,2,12),K.foot)};
  kitRow(578,740,'khh',21);kitRow(1096,740,'ams',22);
  label(ctx,'骨架',280,640,30,'#fff','#15171c');label(ctx,'高雄部件包',800,610,30,'#fff','#ff3d9a');label(ctx,'阿姆斯特丹部件包',1320,610,30,'#fff','#2f5fa8');
},
C(){ // 線索隨動作拼出：四格
  const r=rng(13);sheet(ctx,W,H,'#2a2622');ctx.fillStyle=PT.grain(ctx,'#3a342d');ctx.fillRect(0,0,W,H);
  const cells=[[20,20],[810,20],[20,460],[810,460]];const cw=770,ch=420;
  cells.forEach(([x,y],i)=>{sticker(ctx,torn([[x,y],[x+cw,y],[x+cw,y+ch],[x,y+ch]],r,4,26),i==3?PT.grid(ctx,'#efe4c8','rgba(120,100,60,.18)'):PT.dots(ctx,'#14224a','#1f3a7a',3),{border:0});tape(ctx,x+60,y+8,90,32,-.4);});
  const T=['0–1 秒','2–3 秒','4–5 秒','揭曉'];
  const pose=t=>av('umb',t);
  // 1：只拼出一半（頭和身體），其餘是虛線輪廓
  {const c={cx:405,cy:250,s:290};const j=pose(.3);ctx.save();ctx.setLineDash([10,8]);ctx.strokeStyle='rgba(255,255,255,.5)';ctx.lineWidth=3;['armL','armR','legL','legR'].forEach(()=>{});
   [['hipL','knL'],['knL','anL'],['hipR','knR'],['knR','anR'],['shL','elL'],['elL','wrL'],['shR','elR'],['elR','wrR']].forEach(([a,b])=>{const A=P(c,j[a]),B=P(c,j[b]);ctx.beginPath();ctx.moveTo(A[0],A[1]);ctx.lineTo(B[0],B[1]);ctx.stroke()});ctx.restore();
   drawAvatar(ctx,c,j,'khh',3,{only:['torso','head']})}
  // 2：全身＋殘影＋手腕紙條軌跡
  {const c={cx:1250,cy:250,s:270};[[-230,.3,1.05],[-115,.55,.7]].forEach(([dx,a,t],i)=>drawAvatar(ctx,{cx:c.cx+dx,cy:c.cy,s:c.s},pose(t),'khh',3+i,{a,shadow:false}));drawAvatar(ctx,c,pose(.3),'khh',3);
   // 軌跡紙條
   ctx.save();ctx.strokeStyle='#ffe14d';ctx.lineWidth=14;ctx.lineCap='round';ctx.globalAlpha=.8;ctx.setLineDash([22,14]);ctx.beginPath();for(let i=0;i<=24;i++){const p=P(c,pose(.3-0.7+i/24*0.7).wrL);i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1])}ctx.stroke();ctx.restore()}
  // 3：加環境線索貼紙＋紅線
  {const c={cx:405,cy:690,s:290};ctx.save();ctx.fillStyle='rgba(47,95,168,.5)';ctx.beginPath();ctx.ellipse(405,822,130,16,0,0,7);ctx.fill();ctx.restore();prop(ctx,c,pose(.3),'umb',r);drawAvatar(ctx,c,pose(.3),'khh',3);CL.cloud(ctx,160,520,50,r);CL.ticket(ctx,640,520,120,52,r,'公車');
   pin(ctx,160,590,'#d62828');pin(ctx,640,550,'#d62828');string(ctx,[160,590],[640,550],40)}
  // 4：揭曉：四張選項卡
  {const opts=[['umbrella','撐傘走路',1],['car','招計程車',0],['box','搬箱子',0],['ball','投籃',0]];
   opts.forEach(([k,t,ok],i)=>{const x=960+(i%2)*270,y=560+(i>>1)*190;ctx.save();ctx.translate(x+120,y);ctx.rotate((i%2?.04:-.04));sticker(ctx,[[-108,-80],[108,-80],[108,80],[-108,80]],PAPER,{border:0});ctx.restore();
     ctx.save();ctx.translate(x+120,y);ctx.rotate((i%2?.04:-.04));if(k==='umbrella')CL.umbrella(ctx,0,-6,48,r);if(k==='car')CL.car(ctx,0,-10,52,r);if(k==='box')CL.box(ctx,0,-6,50,r);if(k==='ball')CL.ball(ctx,0,-14,40,r);ctx.fillStyle='#1b1b1b';ctx.font='700 26px "WenQuanYi Zen Hei"';ctx.textAlign='center';ctx.fillText(t,0,64);
     if(ok){ctx.strokeStyle='#1aa05a';ctx.lineWidth=10;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(70,-70);ctx.lineTo(90,-48);ctx.lineTo(125,-96);ctx.stroke()}ctx.restore()});
   {const c={cx:890,cy:660,s:200};prop(ctx,c,pose(.3),'umb',r);drawAvatar(ctx,c,pose(.3),'khh',3)}}
  T.forEach((t,i)=>label(ctx,t,cells[i][0]+100,cells[i][1]+390,28,'#1b1b1b',PAPER,-.03));
},
D(){ // 在場感：螢幕當門 ＋ 手機 AR
  const r=rng(17);sheet(ctx,W,H,'#18161a');
  // 地板
  ctx.fillStyle=PT.stripes(ctx,'#3b2f26','#33281f',14);ctx.fillRect(0,640,W,260);
  // 大螢幕
  ctx.fillStyle='#0b0b0d';ctx.fillRect(60,70,960,570);
  ctx.save();ctx.beginPath();ctx.rect(80,90,920,530);ctx.clip();
  ctx.fillStyle=PT.dots(ctx,'#14224a','#1f3a7a',3);ctx.fillRect(80,90,460,530);
  ctx.fillStyle=PT.grid(ctx,'#efe4c8','rgba(120,100,60,.2)');ctx.fillRect(540,90,460,530);
  skyline(ctx,'khh',90,530,560,r);skyline(ctx,'ams',550,990,560,r);ctx.restore();
  tape(ctx,540,330,120,40,-.4);
  // 光從螢幕灑到地上
  const g=ctx.createLinearGradient(0,640,0,800);g.addColorStop(0,'rgba(255,140,200,.35)');g.addColorStop(1,'rgba(255,140,200,0)');ctx.fillStyle=g;ctx.fillRect(60,640,960,160);
  // 化身站在螢幕底邊，腳超出邊框一點點（撕紙邊）
  {const c1={cx:330,cy:440,s:420},j1=av('umb',.5);prop(ctx,c1,j1,'umb',r);drawAvatar(ctx,c1,j1,'khh',3);const c2={cx:700,cy:440,s:420},j2=av('buy',1);prop(ctx,c2,j2,'bag',r);drawAvatar(ctx,c2,j2,'ams',5);}
  ctx.fillStyle='rgba(0,0,0,.35)';ctx.beginPath();ctx.ellipse(380,655,120,16,0,0,7);ctx.fill();ctx.beginPath();ctx.ellipse(700,655,120,16,0,0,7);ctx.fill();
  // 真人剪影，等比例
  {const f='#0e0d10',o={border:3,bc:'#4a4550'};sticker(ctx,torn(circ(1000,520,30,16),r,2,10),f,o);sticker(ctx,torn([[970,560],[1030,560],[1040,700],[1030,700],[1030,860],[1005,860],[1000,730],[995,860],[970,860],[970,700],[960,700]],r,2,14),f,o);}
  label(ctx,'螢幕底邊 = 地面',520,730,34,'#1b1b1b',PAPER,-.02);
  // 手機
  ctx.save();ctx.translate(1300,430);
  ctx.fillStyle='#0b0b0d';ctx.beginPath();ctx.roundRect(-150,-330,300,620,32);ctx.fill();
  ctx.save();ctx.beginPath();ctx.roundRect(-136,-314,272,588,22);ctx.clip();
  ctx.fillStyle=PT.grain(ctx,'#a4875e');ctx.fillRect(-136,-314,272,588); // 桌面（相機畫面替身）
  ctx.fillStyle=PT.grain(ctx,'#cfc6b8',9);ctx.fillRect(-136,-314,272,260);
  ctx.fillStyle='#8a6a40';ctx.fillRect(-136,-60,272,14);
  ctx.strokeStyle='#ffe14d';ctx.lineWidth=4;ctx.setLineDash([12,8]);ctx.beginPath();ctx.ellipse(0,152,95,26,0,0,7);ctx.stroke();ctx.setLineDash([]);
  ctx.fillStyle='rgba(0,0,0,.3)';ctx.beginPath();ctx.ellipse(0,152,70,14,0,0,7);ctx.fill();
  ctx.restore();ctx.restore();
  {const c={cx:1300,cy:512,s:165},j=av('buy',1);prop(ctx,c,j,'bag',r);drawAvatar(ctx,c,j,'ams',5);}
  label(ctx,'手機放到桌上看',1300,800,32,'#1b1b1b',PAPER,.03);
},
};
SC[scene]();document.title='done';
