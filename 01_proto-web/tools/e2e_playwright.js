const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const O='/tmp/t9/', U='http://localhost:8790/';
(async()=>{
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream','--use-file-for-fake-video-capture=/tmp/t9/fake.y4m']});
 const ctxs=await b.newContext({viewport:{width:1280,height:720},permissions:['camera']}); const st=await ctxs.newPage();
 const mk=async(me)=>{const c=await b.newContext({viewport:{width:390,height:800},permissions:['camera']});const p=await c.newPage();p.on('pageerror',e=>errs.push(me+' PE '+e.message));await p.goto(U+'play.html?me='+me);return p;};
 const errs=[]; st.on('pageerror',e=>errs.push('stage PE '+e.message));
 await st.goto(U+'stage.html'); await st.waitForFunction('window.ready===true');
 let ams=await mk('ams'), khh=await mk('khh'); await st.waitForTimeout(2500);
 const G=(e)=>st.evaluate(e); const sleep=ms=>st.waitForTimeout(ms);
 await st.screenshot({path:O+'t2_01_lobby.png'}); await ams.screenshot({path:O+'t2_phone_ams_lobby.png'});
 await G('__stage.advance()'); await sleep(1500);
 const phase=async()=>G('({p:__stage.G.phase,c:__stage.G.cell,s:__stage.G.side})');
 async function playCell(local,vis,n,shots){
  await local.locator('.card').first().click(); await vis.locator('.card').first().click(); await sleep(900);
  if(shots){await local.screenshot({path:O+`t2_phone_local_c${n}_picked.png`});await vis.screenshot({path:O+`t2_phone_vis_c${n}_picked.png`});}
  const wb=vis.locator('button',{hasText:'按住：走'}); const bb=await wb.boundingBox(); await vis.mouse.move(bb.x+bb.width/2,bb.y+bb.height/2); await vis.mouse.down();
  let k=0; while(!(await G('__stage.G.c&&__stage.G.c.reached')) && k++<40){await sleep(500); if(shots&&k==6){await vis.screenshot({path:O+`t2_phone_vis_c${n}_walking.png`});await st.screenshot({path:O+`t2_stage_c${n}_walking.png`});}}
  await vis.mouse.up(); await sleep(800);
  if(shots)await vis.screenshot({path:O+`t2_phone_vis_c${n}_atgoal.png`});
  await vis.locator('button',{hasText:'放下牌'}).click(); await sleep(1300);
  if(shots){await st.screenshot({path:O+`t2_stage_c${n}_reveal.png`});await local.screenshot({path:O+`t2_phone_local_c${n}_revealed.png`});}
  await sleep(4500);
 }
 for(let n=1;n<=4;n++){ await playCell(ams,khh,n,n===1||n===2); console.log('cell',n,JSON.stringify(await phase())); }
 // 抵達
 await sleep(500); console.log('arrival?',JSON.stringify(await phase()));
 await st.screenshot({path:O+'t2_arr_poster.png'}); 
 await ams.locator('button',{hasText:'現在'}).click(); await sleep(1000); await st.screenshot({path:O+'t2_arr_tearing.png'}); await sleep(7000);
 await st.screenshot({path:O+'t2_arr_live.png'}); await ams.screenshot({path:O+'t2_phone_ams_arrival.png'});
 console.log('arrLive',await G('__stage.G.arrLive'));
 await sleep(8000); await G('__stage.advance()'); await sleep(2500); await st.screenshot({path:O+'t2_swap.png'});
 await G('__stage.advance()'); await sleep(1000);
 // 斷線備案：關掉兩支手機
 await ams.context().close(); await khh.context().close();
 for(let i=0;i<8;i++){await sleep(5000); if(i==3) await st.screenshot({path:O+'t2_prerec_mid.png'});}
 console.log('after dc',JSON.stringify(await phase()), await G('JSON.stringify(__stage.G.c&&{l:__stage.G.c.lsrc,v:__stage.G.c.vsrc,reached:__stage.G.c.reached})'));
 await st.screenshot({path:O+'t2_prerec_end.png'});
 console.log(errs.join('\n')); await b.close();
})();
