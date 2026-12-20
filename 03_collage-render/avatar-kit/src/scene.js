// 場景底圖 1920x1080，三層：far / mid / near（透明）。人物腳線 y=900
const GROUND=900;
function sky(ctx,c1,c2){const g=ctx.createLinearGradient(0,0,0,GROUND);g.addColorStop(0,c1);g.addColorStop(1,c2);ctx.fillStyle=g;ctx.fillRect(0,0,1920,1080)}
function waterBand(ctx,y0,y1,base,r){ctx.fillStyle=base;ctx.fillRect(0,y0,1920,y1-y0);ctx.fillStyle='rgba(255,255,255,.35)';for(let i=0;i<70;i++){const y=y0+r()*(y1-y0-6),x=r()*1900;ctx.fillRect(x,y,60+r()*140,4)}}
function ground(ctx,col1,col2,r){const g=ctx.createLinearGradient(0,GROUND-10,0,1080);ctx.fillStyle=PT.grain(ctx,col1,5);ctx.fillRect(0,GROUND,1920,180);ctx.fillStyle=col2;ctx.fillRect(0,GROUND,1920,8);}
function scene(ctx,name,layer){const r=rng(name==='ams'?41:77);const A=name==='ams';
 if(layer==='far'){sky(ctx,A?'#fde9c9':'#fff1c7',A?'#cfe6f5':'#ffd6e0');
  ctx.fillStyle=A?'#ffd89a':'#ffb347';ctx.beginPath();ctx.arc(A?1500:380,A?330:300,90,0,7);ctx.fill();
  for(let i=0;i<4;i++)CL.cloud(ctx,200+i*480+(r()*80),120+r()*120,50+r()*20,r,true);
  if(A){skyline(ctx,'ams',0,1920,640,r)}else{ // 高雄遠景：大樓群與 85
   const rr=rng(5);let x=0;while(x<1920){const w=70+rr()*80,h=160+rr()*240;sticker(ctx,torn([[x,700],[x,700-h],[x+w,700-h],[x+w,700]],rr,2,18),PT.dots(ctx,'#9ab6d6','#c8dcef',2),{border:4});x+=w+8}
   sticker(ctx,torn([[1250,700],[1250,430],[1230,380],[1260,350],[1260,200],[1290,120],[1300,200],[1310,120],[1340,200],[1340,350],[1370,380],[1350,430],[1350,700]],r,2,20),PT.dots(ctx,'#1a7f8e','#7ff0e0',2.2))}
 }
 if(layer==='mid'){
  if(A){waterBand(ctx,640,GROUND,'#7fb3d9',r);
   // 兩岸運河屋（左右）
   skyline(ctx,'ams',0,640,640,r);skyline(ctx,'ams',1280,1920,640,r);
   // 拱橋：橋面在 y=GROUND-?，人走在橋前的路上，橋在中景
   sticker(ctx,torn([[560,700],[1360,700],[1360,640],[1200,610],[720,610],[560,640]],r,2,22),PT.brick(ctx,'#a85a3a','rgba(0,0,0,.25)'));
   ctx.fillStyle='rgba(47,95,168,.7)';ctx.beginPath();ctx.ellipse(960,700,160,66,0,Math.PI,0);ctx.fill();
   ctx.strokeStyle='#2b2b2b';ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(560,610);ctx.lineTo(1360,610);ctx.stroke();for(let x=580;x<1360;x+=60){ctx.beginPath();ctx.moveTo(x,610);ctx.lineTo(x,650);ctx.stroke()}
   // 咖啡亭（目標）
   sticker(ctx,torn([[1450,720],[1700,720],[1700,560],[1450,560]],r,2,18),'#2f5fa8');sticker(ctx,torn([[1430,560],[1720,560],[1740,500],[1410,500]],r,2,16),PT.stripes(ctx,'#fff','#d62828',16));
   sticker(ctx,torn([[1490,610],[1660,610],[1660,670],[1490,670]],r,1.5,12),'#f6f0e2');ctx.save();ctx.translate(1530,500);ctx.scale(.5,.5);STK.coffee(ctx,r);ctx.restore();wrapText(ctx,'咖啡',1575,700,34,'#fff');
  }else{ // 高雄：騎樓街屋與招牌
   let x=0,i=0;const cols=['#f2c230','#ff7a7a','#7fd0c0','#ffb36b','#a7c0ff'];while(x<1900){const w=240+r()*80;sticker(ctx,torn([[x,GROUND-20],[x,520],[x+w,520],[x+w,GROUND-20]],r,2,20),PT.grain(ctx,cols[i%5],i),{border:5});
    sticker(ctx,torn([[x+10,520],[x+w-10,520],[x+w-30,570],[x+30,570]],r,2,14),PT.stripes(ctx,'#fff',['#d62828','#12c7b5','#ff3d9a'][i%3],14),{border:4});
    ctx.fillStyle='#f6f0e2';ctx.fillRect(x+30,600,w-60,90);ctx.fillStyle='#3a2a20';ctx.fillRect(x+30,600,w-60,6);
    const names=['早餐','蛋餅','豆漿','便利','藥局','麵店'];wrapText(ctx,names[i%6],x+w/2,555,36,'#222');x+=w+16;i++}
   // 早餐店（目標）：最右
   sticker(ctx,torn([[1560,GROUND-20],[1560,470],[1900,470],[1900,GROUND-20]],r,2,18),'#ffd23f');sticker(ctx,torn([[1550,470],[1910,470],[1890,540],[1570,540]],r,2,16),PT.stripes(ctx,'#ff8a3d','#fff',16));wrapText(ctx,'蛋餅 早餐',1730,505,40,'#fff');
   sticker(ctx,torn([[1600,620],[1860,620],[1860,780],[1600,780]],r,2,16),PT.grain(ctx,'#d9b77a'));
  }}
 if(layer==='near'){ground(ctx,A?'#bba488':'#7c7a86',A?'#6a5a48':'#5a5864',r);
  if(A){ctx.fillStyle='rgba(0,0,0,.12)';for(let i=0;i<40;i++){ctx.beginPath();ctx.ellipse(r()*1920,GROUND+20+r()*140,30+r()*30,10,0,0,7);ctx.fill()} // 石板
   sticker(ctx,torn([[100,GROUND],[100,520],[124,520],[124,GROUND]],r,1.5,14),'#2b2b2b',{border:3});sticker(ctx,torn([[70,520],[154,520],[130,470],[94,470]],r,1.5,10),'#ffe9a0',{border:3}); // 路燈
   CL.wheel(ctx,300,860,60,r);CL.wheel(ctx,430,860,60,r);ctx.strokeStyle='#2f5fa8';ctx.lineWidth=9;ctx.beginPath();ctx.moveTo(300,860);ctx.lineTo(350,780);ctx.lineTo(430,860);ctx.stroke(); // 停著的單車
  }else{ctx.strokeStyle='#f6f0e2';ctx.lineWidth=10;ctx.setLineDash([60,50]);ctx.beginPath();ctx.moveTo(0,GROUND+90);ctx.lineTo(1920,GROUND+90);ctx.stroke();ctx.setLineDash([]);
   sticker(ctx,torn([[1532,GROUND],[1532,420],[1552,420],[1552,GROUND]],r,1.5,14),'#2b2b2b',{border:3});sticker(ctx,torn([[1492,420],[1592,420],[1592,330],[1492,330]],r,1.5,10),'#2b2b2b',{border:3});ctx.fillStyle='#d62828';ctx.beginPath();ctx.arc(1542,360,22,0,7);ctx.fill(); // 紅綠燈
   ctx.fillStyle='#2e7d46';ctx.beginPath();ctx.arc(60,330,150,0,7);ctx.fill();ctx.fillStyle='#5a3a2a';ctx.fillRect(40,330,36,GROUND-330); // 榕樹
   ctx.fillStyle='#ff3d9a';sticker(ctx,torn([[860,GROUND-10],[960,GROUND-70],[1060,GROUND-70],[1080,GROUND-10]],r,1.5,12),'#ff3d9a');ctx.fillStyle='#222';[[880,GROUND-6],[1060,GROUND-6]].forEach(([x,y])=>{ctx.beginPath();ctx.arc(x,y,30,0,7);ctx.fill()}) // 停著的機車
  }}}
