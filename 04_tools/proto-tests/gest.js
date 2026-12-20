const { chromium } = require('/opt/node-tools/node_modules/playwright');
const O='/tmp/t11/g_'; const U='http://localhost:8791/';
(async()=>{
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']}); const errs=[];
 const sc=await b.newContext({viewport:{width:1280,height:720}}); const st=await sc.newPage(); st.on('pageerror',e=>errs.push('stage '+e.message)); await st.goto(U+'stage.html'); await st.waitForFunction('window.ready===true');
 const mk=async(me)=>{const c=await b.newContext({viewport:{width:375,height:667},deviceScaleFactor:2});const p=await c.newPage();p.on('pageerror',e=>errs.push(me+' '+e.message));await p.goto(U+'play.html?me='+me);await p.waitForFunction('window.ready===true');await p.waitForTimeout(1500);return p;};
 const ams=await mk('ams'), khh=await mk('khh'); const sl=ms=>st.waitForTimeout(ms), G=e=>st.evaluate(e);
 await sl(1500); await khh.getByRole('button',{name:'準備好'}).click(); await ams.getByRole('button',{name:'準備好'}).click(); await sl(300); await G('__stage.advance()'); await sl(1500);
 await khh.locator('.fc').nth(1).click(); await khh.locator('#main').click(); await ams.locator('.fc').nth(0).click(); await ams.locator('#main').click();
 let i=0; while((await G('__stage.G.c.stage'))!=='play'&&i++<80) await sl(150); await sl(700);
 await khh.screenshot({path:O+'1_khh_play.png'}); await ams.screenshot({path:O+'1_ams_play.png'});
 const synth=(p,sel,type,x,y)=>p.evaluate(([sel,type,x,y])=>{const el=document.querySelector(sel);el.dispatchEvent(new PointerEvent(type,{clientX:x,clientY:y,pointerId:7,bubbles:true,cancelable:true,isPrimary:false}));},[sel,type,x,y]);
 const jb=await khh.locator('#joy').boundingBox(), ab=await ams.locator('#joy').boundingBox();
 const jx=jb.x+jb.width/2, jy=jb.y+jb.height/2, ax=ab.x+ab.width/2, ay=ab.y+ab.height/2;
 await khh.mouse.move(jx,jy); await khh.mouse.down(); await khh.mouse.move(jx+90,jy,{steps:4});
 await synth(ams,'#joy','pointerdown',ax,ay); await synth(ams,'#joy','pointermove',ax-90,ay);
 const t0=Date.now(); let near=false; while(Date.now()-t0<9000&&!near){ await sl(250); near=await G('__stage.G.c.near'); }
 console.log('near',near, await G('JSON.stringify({x:__stage.G.c.x,lx:__stage.G.c.lx,pt:__stage.G.c.pt})'));
 await st.screenshot({path:O+'2_stage_near.png'}); await khh.screenshot({path:O+'2_khh_near.png'}); await ams.screenshot({path:O+'2_ams_near.png'});
 await khh.mouse.up(); await synth(ams,'#joy','pointerup',ax-90,ay); await sl(600);
 // 伸手＋遞接
 const S=await khh.locator('#scene').boundingBox(); const V=await khh.evaluate('JSON.stringify(__test.V)'); const v=JSON.parse(V);
 const cx=(w)=>S.x+w/1600*S.width, cy=(w)=>S.y+w/900*S.height;
 await khh.mouse.move(cx(v.x),cy(700)); await khh.mouse.down(); await sl(550);
 const SA=await ams.locator('#scene').boundingBox(); const va=JSON.parse(await ams.evaluate('JSON.stringify(__test.V)'));
 const ax2=w=>SA.x+w/1600*SA.width, ay2=w=>SA.y+w/900*SA.height;
 await synth(ams,'#scene','pointerdown',ax2(va.lx),ay2(700)); await sl(550);
 console.log('reach',await G('JSON.stringify({rv:__stage.G.c.rV,rl:__stage.G.c.rL})'));
 await synth(ams,'#scene','pointermove',ax2(va.lx)-20,ay2(650)); await sl(150); await synth(ams,'#scene','pointermove',ax2((va.lx+va.x)/2),ay2(650)); await sl(150); await synth(ams,'#scene','pointermove',ax2(va.x),ay2(650)); await sl(200);
 await st.screenshot({path:O+'3_stage_give.png'}); await ams.screenshot({path:O+'3_ams_give.png'});
 await synth(ams,'#scene','pointerup',ax2(va.x),ay2(650)); await sl(400); await khh.mouse.up();
 console.log('handed',await G('__stage.G.c.handed'), await G('JSON.stringify(__mlog.slice(-6))'));
 await sl(2200); console.log('done',await G('JSON.stringify({d:__stage.G.c.done,m:__stage.G.c.meet,ci:__stage.G.c.carryInfo})'));
 await st.screenshot({path:O+'4_stage_done.png'}); await khh.screenshot({path:O+'4_khh_done.png'}); await ams.screenshot({path:O+'4_ams_done.png'});
 console.log(errs.join('\n')||'no errors'); await b.close();
})();
