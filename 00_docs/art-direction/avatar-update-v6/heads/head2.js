// 新頭部：像人（橢圓＋耳＋頸），城市放在「材質」與「配件」上，不放在臉上
function ovalPts(cx,cy,rx,ry,n=30){const p=[];for(let i=0;i<n;i++){const a=i/n*Math.PI*2;p.push([cx+Math.cos(a)*rx,cy+Math.sin(a)*ry*(Math.sin(a)>0?1.0:0.96)])}return p}
const FACE='#f1e2c4';
function neck(ctx,r){sticker(ctx,torn([[53,84],[67,84],[69,110],[51,110]],r,.6,10),FACE,{border:4.5})}
function ears(ctx,r,cx,cy){[[cx-34,cy+2],[cx+34,cy+2]].forEach(([x,y])=>sticker(ctx,torn(circ(x,y,8,10),r,.8,8),FACE,{border:4}))}
function landmarkBadge(ctx,city,x,y,R){ // 小圓章：地標縮在配件裡
  sticker(ctx,circ(x,y,R,20),city==='khh'?'#12c7b5':'#2f5fa8',{border:3.5});
  ctx.save();path(ctx,circ(x,y,R-2));ctx.clip();ctx.fillStyle='#f6f0e2';
  if(city==='khh'){ctx.beginPath();ctx.moveTo(x-R*.5,y+R);ctx.lineTo(x-R*.2,y-R*.1);ctx.lineTo(x-R*.2,y-R*.8);ctx.lineTo(x,y-R*.2);ctx.lineTo(x+R*.2,y-R*.8);ctx.lineTo(x+R*.2,y-R*.1);ctx.lineTo(x+R*.5,y+R);ctx.fill()}
  else{ctx.fillRect(x-R*.55,y-R*.2,R*.5,R*1.3);ctx.beginPath();ctx.moveTo(x-R*.55,y-R*.2);ctx.lineTo(x-R*.3,y-R*.7);ctx.lineTo(x-R*.05,y-R*.2);ctx.fill();ctx.fillRect(x+R*.05,y+R*.1,R*.5,R);ctx.beginPath();ctx.moveTo(x+R*.05,y+R*.1);ctx.lineTo(x+R*.3,y-R*.3);ctx.lineTo(x+R*.55,y+R*.1);ctx.fill()}
  ctx.restore()}
function headNew(ctx,city,variant,v,seed){const r=rng(seed*31+v*7+(city==='khh'?1:2)),cx=60,cy=56,rx=33,ry=42;
  const K=KC[city];
  neck(ctx,r);
  if(variant==='A'){ // 窗頭：橢圓小窗，內是城市天空與地標剪影（仍保留，但人形）
    ears(ctx,r,cx,cy);sticker(ctx,torn(ovalPts(cx,cy,rx,ry),r,1.6,12),headFill(ctx,cx,cy,44,city));
    ctx.save();path(ctx,ovalPts(cx,cy,rx-3,ry-3));ctx.clip();iconHead(ctx,city,v,cx,cy+8,40);ctx.restore()}
  if(variant==='B'){ // 紙娃娃頭 v2：頭髮是大塊圓頂、有瀏海；無五官
    ears(ctx,r,cx,cy);sticker(ctx,torn(ovalPts(cx,cy,rx,ry),r,1.2,12),FACE);
    ctx.save();ctx.globalAlpha=.4;ctx.fillStyle=city==='khh'?'#ff7aa0':'#e8895a';[[cx-17,cy+16],[cx+17,cy+16]].forEach(([x,y])=>{ctx.beginPath();ctx.ellipse(x,y,6,4,0,0,7);ctx.fill()});ctx.restore();
    const hairFill=city==='khh'?[PT.dots(ctx,'#2a1b5e','#ff3d9a',2.4),PT.stripes(ctx,'#12c7b5','#2a1b5e',7)][v%2]:[PT.grain(ctx,'#e0872a',5),PT.delft(ctx)][v%2];
    const hair=[[cx-40,cy+8],[cx-44,cy-22],[cx-26,cy-48],[cx+2,cy-58],[cx+32,cy-48],[cx+45,cy-20],[cx+40,cy+8],[cx+30,cy-6],[cx+24,cy-22],[cx+2,cy-26],[cx-20,cy-24],[cx-30,cy-6]];
    sticker(ctx,torn(hair,r,1.6,11),hairFill,{border:5});
    landmarkBadge(ctx,city,cx+20,cy-38,13)}
  if(variant==='C'){ // 半臉拼貼（Höch 式）：右半張臉換成一片城市材質，其餘是紙臉
    ears(ctx,r,cx,cy);sticker(ctx,torn(ovalPts(cx,cy,rx,ry),r,1.2,12),FACE);
    const faceFill=city==='khh'?PT.dots(ctx,'#bfe3ff','#3a7bd5',3):PT.brick(ctx,'#d98a5a','#8a3a22');
    const half=[[cx+4,cy-34],[cx+16,cy-40],[cx+30,cy-24],[cx+33,cy+8],[cx+24,cy+34],[cx+6,cy+42],[cx+10,cy+14],[cx+2,cy-8]];
    sticker(ctx,torn(half,r,1.4,9),faceFill,{border:4});
    const hairC=city==='khh'?'#ff3d9a':'#f2c230';
    const cap=[[cx-40,cy+2],[cx-40,cy-26],[cx-20,cy-48],[cx+10,cy-54],[cx+36,cy-34],[cx+40,cy-8],[cx+30,cy-18],[cx+4,cy-24],[cx-18,cy-18],[cx-30,cy-4]];
    sticker(ctx,torn(cap,r,1.6,11),hairC,{border:5});
    landmarkBadge(ctx,city,cx-22,cy-34,12)}
}
