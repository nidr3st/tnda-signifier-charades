// 造型庫執行層：把骨架關節（像素座標）貼成剪貼紙娃娃。無相依套件。
// 用法：const kit = await AvatarKit.load('..');  // avatar-kit 根目錄
//       kit.draw(ctx, joints, {city:'khh',head:1,hat:2,torso:1,arm:1,leg:1,hand:1,foot:1,prop:1}, {facing:1});
// joints：{head,neck,shL,elL,wrL,shR,elR,wrR,hipL,knL,anL,hipR,knR,anR}，每個是 [x,y] 像素；單位長度見 anchors.json 的 kitScale（身高≈kitScale*0.9）。
const AvatarKit=(()=>{
 const SL=['head','hat','torso','upperarm','forearm','hand','thigh','shin','foot'];
 const img=src=>new Promise((res,rej)=>{const i=new Image();i.onload=()=>res(i);i.onerror=()=>rej(new Error('載入失敗 '+src));i.src=src});
 async function load(root){const A=await (await fetch(root+'/anchors.json')).json();const cache={};
  const get=async(city,slot,v)=>{const dir=slot==='prop'?'shared':city;const k=dir+'/'+slot+'_'+v;if(!cache[k])cache[k]=img(`${root}/parts/${dir}/${slot}_${v}.png`);return cache[k]};
  const pre=async cfg=>{const o={};for(const s of SL)o[s]=await get(cfg.city,s,cfg[s==='upperarm'||s==='forearm'?'arm':s==='thigh'||s==='shin'?'leg':s]||1);if(cfg.prop)o.prop=await get(cfg.city,'prop',cfg.prop);return o};
  const AN=A.slots;
  function seg(ctx,im,a0,a1,P0,P1,w){ // a0,a1 部件上兩個錨點；P0,P1 對應的關節
   const dx=P1[0]-P0[0],dy=P1[1]-P0[1],L=Math.hypot(dx,dy)||1,l0=Math.hypot(a1[0]-a0[0],a1[1]-a0[1]);const s=L/l0;
   const ang=Math.atan2(dy,dx)-Math.atan2(a1[1]-a0[1],a1[0]-a0[0]);
   ctx.save();ctx.translate(P0[0],P0[1]);ctx.rotate(ang);ctx.scale(s,w?s*w:s);ctx.translate(-a0[0],-a0[1]);ctx.drawImage(im,0,0);ctx.restore()}
  function pin(ctx,im,a,P,ang=0,sc=1){ctx.save();ctx.translate(P[0],P[1]);ctx.rotate(ang);ctx.scale(sc,sc);ctx.translate(-a[0],-a[1]);ctx.drawImage(im,0,0);ctx.restore()}
  const mid=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2];
  async function draw(ctx,j,cfg,opt={}){const p=await pre(cfg);const sc=(opt.scale||1);const T=AN;
   const U=opt.unit||1; // 關節座標相對 kitScale 的倍率（關節以 kitScale=400 為準時填 1）
   const a=(s,k)=>T[s].anchors[k];
   const legs=['R','L'];legs.forEach(S=>{const hip=j['hip'+S],kn=j['kn'+S],an=j['an'+S];
    seg(ctx,p.shin,a('shin','top'),a('shin','ankle'),kn,an);seg(ctx,p.thigh,a('thigh','top'),a('thigh','knee'),hip,kn);
    pin(ctx,p.foot,a('foot','ankle'),an,0,U)});
   if(cfg.prop&&opt.propBehind){pin(ctx,p.prop,a('prop','grip'),j.wrR,0,U)}
   const sh=mid(j.shL,j.shR),hp=mid(j.hipL,j.hipR);seg(ctx,p.torso,mid(a('torso','shoulderL'),a('torso','shoulderR')),mid(a('torso','hipL'),a('torso','hipR')),sh,hp);
   ['L','R'].forEach(S=>{seg(ctx,p.upperarm,a('upperarm','top'),a('upperarm','bottom'),j['sh'+S],j['el'+S]);seg(ctx,p.forearm,a('forearm','top'),a('forearm','wrist'),j['el'+S],j['wr'+S]);
    const ang=Math.atan2(j['wr'+S][1]-j['el'+S][1],j['wr'+S][0]-j['el'+S][0])-Math.PI/2;pin(ctx,p.hand,a('hand','wrist'),j['wr'+S],ang,U)});
   if(cfg.prop&&!opt.propBehind){pin(ctx,p.prop,a('prop','grip'),j.wrR,0,U)}
   const ha=Math.atan2(j.head[1]-j.neck[1],j.head[0]-j.neck[0])+Math.PI/2;pin(ctx,p.head,a('head','center'),j.head,ha,U);pin(ctx,p.hat,a('hat','headCenter'),j.head,ha,U)}
  return{anchors:A,draw,preload:pre}}
 return{load}})();
