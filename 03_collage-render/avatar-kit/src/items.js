// 事件卡圖示（512）與亂入貼紙（256），透明底、白邊貼紙風
const RR=(s)=>rng(s);
function blob(ctx,pts,f,r,o){sticker(ctx,torn(pts,r,2,16),f,o)}
function wrapText(ctx,t,x,y,sz,col='#1b1b1b'){ctx.fillStyle=col;ctx.font=`700 ${sz}px "WenQuanYi Zen Hei",sans-serif`;ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(t,x,y)}
const ICON={
 rain(ctx,r){CL.cloud(ctx,256,170,95,r);ctx.fillStyle='#2f5fa8';for(let i=0;i<9;i++){ctx.beginPath();ctx.ellipse(120+i*34,330+(i%3)*28,9,26,.25,0,7);ctx.fill()}},
 tram(ctx,r){blob(ctx,[[40,170],[470,170],[470,370],[40,370]],PT.stripes(ctx,'#f4f1ea','#f4f1ea',1),r);blob(ctx,[[40,250],[470,250],[470,370],[40,370]],'#2f5fa8',r,{border:0,shadow:false});
  ctx.fillStyle='#8fd0ff';[70,180,290,400].forEach(x=>ctx.fillRect(x,195,70,60));ctx.fillStyle='#222';[110,370].forEach(x=>{ctx.beginPath();ctx.arc(x,380,26,0,7);ctx.fill()});ctx.strokeStyle='#222';ctx.lineWidth=6;ctx.beginPath();ctx.moveTo(180,170);ctx.lineTo(230,110);ctx.lineTo(330,110);ctx.stroke();wrapText(ctx,'TRAM',256,318,40,'#fff')},
 bikerush(ctx,r){ctx.strokeStyle='#8a8a8a';ctx.lineWidth=8;ctx.lineCap='round';[[40,200,150],[30,260,140],[50,320,150]].forEach(([x,y,l])=>{ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+l,y);ctx.stroke()});
  CL.wheel(ctx,230,330,70,r);CL.wheel(ctx,410,330,70,r);ctx.strokeStyle='#2f5fa8';ctx.lineWidth=12;ctx.beginPath();ctx.moveTo(230,330);ctx.lineTo(300,230);ctx.lineTo(410,330);ctx.moveTo(300,230);ctx.lineTo(270,230);ctx.moveTo(300,230);ctx.lineTo(380,215);ctx.stroke();
  ctx.fillStyle='#d62828';ctx.beginPath();ctx.arc(380,205,16,0,7);ctx.fill();wrapText(ctx,'!',256,110,90,'#d62828')},
 market(ctx,r){blob(ctx,[[60,200],[450,200],[450,420],[60,420]],PT.grain(ctx,'#d9b77a'),r);blob(ctx,[[40,110],[470,110],[490,200],[20,200]],PT.stripes(ctx,'#d62828','#fff',14),r);
  ['#e83b3b','#f2c230','#6ab04c','#ff8a3d'].forEach((c,i)=>{ctx.fillStyle=c;ctx.beginPath();ctx.arc(110+i*95,330,38,0,7);ctx.fill()});ctx.fillStyle='#3a2a20';ctx.fillRect(60,380,390,16)},
 bridgeup(ctx,r){ctx.fillStyle='#2f5fa8';ctx.fillRect(20,390,470,70);ctx.fillStyle='rgba(255,255,255,.35)';[60,160,260,360].forEach(x=>ctx.fillRect(x,410,80,8));
  [[-1,70],[1,442]].forEach(([d,x])=>{ctx.save();ctx.translate(x,390);ctx.rotate(d*-1.05);sticker(ctx,[[0,0],[d*190,0],[d*190,-34],[0,-34]].map(p=>[p[0],p[1]]),PT.stripes(ctx,'#f4f1ea','#d62828',12));ctx.restore()});
  ctx.fillStyle='#222';ctx.fillRect(30,260,16,130);ctx.fillRect(464,260,16,130);ctx.fillStyle='#d62828';ctx.beginPath();ctx.arc(38,250,14,0,7);ctx.arc(472,250,14,0,7);ctx.fill();wrapText(ctx,'橋升起',256,110,48,'#222')},
 scooter(ctx,r){ctx.strokeStyle='#8a8a8a';ctx.lineWidth=8;ctx.lineCap='round';[[20,210,130],[10,270,120],[30,330,130]].forEach(([x,y,l])=>{ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+l,y);ctx.stroke()});
  ctx.fillStyle='#222';[[220,360],[420,360]].forEach(([x,y])=>{ctx.beginPath();ctx.arc(x,y,48,0,7);ctx.fill();ctx.fillStyle='#f6f0e2';ctx.beginPath();ctx.arc(x,y,18,0,7);ctx.fill();ctx.fillStyle='#222'});
  blob(ctx,[[190,340],[270,220],[360,230],[430,340]],'#ff3d9a',r);blob(ctx,[[330,200],[400,200],[420,250],[340,250]],'#f6f0e2',r);ctx.strokeStyle='#222';ctx.lineWidth=10;ctx.beginPath();ctx.moveTo(400,230);ctx.lineTo(380,150);ctx.lineTo(440,140);ctx.stroke();wrapText(ctx,'!',140,120,90,'#d62828')},
 queue(ctx,r){blob(ctx,[[250,230],[480,230],[480,430],[250,430]],PT.grain(ctx,'#e8c27a'),r);blob(ctx,[[230,160],[500,160],[500,230],[230,230]],PT.stripes(ctx,'#ff8a3d','#fff',14),r);
  [[80,330],[140,330],[200,330]].forEach(([x,y],i)=>{sticker(ctx,torn(circ(x,y-70,26,12),r,1,8),'#ffe9c8',{border:5});sticker(ctx,torn([[x-24,y-40],[x+24,y-40],[x+28,y+70],[x-28,y+70]],r,1.5,12),['#3a7bd5','#ff3d9a','#12c7b5'][i],{border:5})});wrapText(ctx,'早餐',365,196,40,'#fff')},
 sun(ctx,r){ctx.fillStyle='#ffb000';for(let i=0;i<14;i++){const a=i/14*Math.PI*2;ctx.beginPath();ctx.moveTo(256+Math.cos(a-.12)*140,230+Math.sin(a-.12)*140);ctx.lineTo(256+Math.cos(a)*215,230+Math.sin(a)*215);ctx.lineTo(256+Math.cos(a+.12)*140,230+Math.sin(a+.12)*140);ctx.fill()}
  blob(ctx,circ(256,230,125,26),'#ffd23f',r);ctx.fillStyle='#8fd0ff';ctx.beginPath();ctx.moveTo(380,380);ctx.quadraticCurveTo(410,430,380,450);ctx.quadraticCurveTo(350,430,380,380);ctx.fill()},
 redlight(ctx,r){blob(ctx,[[170,40],[340,40],[340,360],[170,360]],'#2b2b2b',r);ctx.fillStyle='#d62828';ctx.beginPath();ctx.arc(256,110,48,0,7);ctx.fill();ctx.fillStyle='#4a4a4a';[[256,200],[256,290]].forEach(([x,y])=>{ctx.beginPath();ctx.arc(x,y,48,0,7);ctx.fill()});ctx.fillStyle='#555';ctx.fillRect(244,360,24,120)},
};
const STK={
 umbrella(ctx,r){CL.umbrella(ctx,128,120,90,r)},
 wind(ctx,r){ctx.strokeStyle='#5a90c0';ctx.lineWidth=14;ctx.lineCap='round';sticker(ctx,torn([[20,70],[236,70],[236,190],[20,190]],r,2,16),'#cfe6f5');[[60,100,150],[40,130,170],[70,160,140]].forEach(([x,y,l])=>{ctx.beginPath();ctx.moveTo(x,y);ctx.bezierCurveTo(x+l*.5,y-30,x+l*.8,y+30,x+l,y);ctx.stroke()})},
 crowd(ctx,r){[[70,150,'#3a7bd5'],[128,140,'#ff3d9a'],[186,150,'#12c7b5'],[100,170,'#f2c230'],[160,175,'#ff8a3d']].forEach(([x,y,c])=>{sticker(ctx,torn(circ(x,y-38,17,12),r,1,8),'#ffe9c8',{border:4});sticker(ctx,torn([[x-22,y-18],[x+22,y-18],[x+26,y+50],[x-26,y+50]],r,1.5,12),c,{border:4})})},
 dragon(ctx,r){ctx.strokeStyle='#e0362c';ctx.lineWidth=34;ctx.lineCap='round';ctx.lineJoin='round';ctx.save();ctx.shadowColor='rgba(0,0,0,.35)';ctx.shadowOffsetY=6;ctx.shadowBlur=8;ctx.beginPath();ctx.moveTo(30,190);ctx.bezierCurveTo(60,100,100,210,130,130);ctx.bezierCurveTo(150,80,190,110,200,70);ctx.stroke();ctx.restore();
  ctx.strokeStyle='#ffe14d';ctx.lineWidth=10;ctx.setLineDash([2,18]);ctx.beginPath();ctx.moveTo(30,190);ctx.bezierCurveTo(60,100,100,210,130,130);ctx.bezierCurveTo(150,80,190,110,200,70);ctx.stroke();ctx.setLineDash([]);
  sticker(ctx,torn([[190,40],[236,48],[240,84],[196,92]],r,1.5,10),'#e0362c');ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(214,58,6,0,7);ctx.fill();ctx.fillStyle='#222';ctx.beginPath();ctx.arc(215,58,3,0,7);ctx.fill();ctx.strokeStyle='#ffe14d';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(200,40);ctx.lineTo(188,18);ctx.moveTo(220,38);ctx.lineTo(228,16);ctx.stroke()},
 tulip(ctx,r){ctx.strokeStyle='#4a9a3a';ctx.lineWidth=12;ctx.beginPath();ctx.moveTo(128,230);ctx.lineTo(128,110);ctx.stroke();sticker(ctx,torn([[128,230],[80,190],[128,170]],r,1,10),'#6ab04c',{border:4});sticker(ctx,torn([[128,230],[176,180],[128,160]],r,1,10),'#6ab04c',{border:4});
  sticker(ctx,torn([[84,60],[98,110],[128,125],[158,110],[172,60],[150,80],[128,40],[106,80]],r,1.5,10),'#e8344a')},
 coffee(ctx,r){sticker(ctx,torn([[70,80],[186,80],[170,220],[86,220]],r,1.5,12),'#f6f0e2');sticker(ctx,torn([[64,62],[192,62],[192,86],[64,86]],r,1,10),'#5a3a2a',{border:4});ctx.strokeStyle='#f6f0e2';ctx.lineWidth=9;ctx.beginPath();ctx.arc(190,140,24,-1.3,1.3);ctx.stroke();ctx.fillStyle='#8a5a3a';ctx.fillRect(86,130,84,30);ctx.strokeStyle='rgba(255,255,255,.85)';ctx.lineWidth=6;[100,128,156].forEach(x=>{ctx.beginPath();ctx.moveTo(x,50);ctx.quadraticCurveTo(x-10,30,x,12);ctx.stroke()})},
};
