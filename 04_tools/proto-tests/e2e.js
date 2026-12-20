const { chromium } = require('/opt/node-tools/node_modules/playwright');
const V=process.argv[2]||'v1', O='/tmp/t11/'+V+'_', U='http://localhost:8791/';
const log=(...a)=>console.log(...a); const fails=[];
const ok=(c,m)=>{ if(!c){fails.push(m);} log((c?'PASS ':'FAIL ')+m); };
(async()=>{
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
 const errs=[]; const sc=await b.newContext({viewport:{width:1280,height:720}}); const st=await sc.newPage(); st.on('pageerror',e=>errs.push('stage '+e.message));
 await st.goto(U+'stage.html'); await st.waitForFunction('window.ready===true');
 const mk=async(me,url)=>{const c=await b.newContext({viewport:{width:375,height:667},deviceScaleFactor:2});const p=await c.newPage();p.on('pageerror',e=>errs.push(me+' '+e.message));await p.goto(U+url);await p.waitForFunction('window.ready===true');return p;};
 const ams=await mk('ams','play.html?me=ams'), khh=await mk('khh','play.html?me=khh'), host=await mk('host','host.html');
 const sleep=ms=>st.waitForTimeout(ms), G=e=>st.evaluate(e), shot=async(n)=>{await st.screenshot({path:O+n+'_stage.png'});await khh.screenshot({path:O+n+'_khh.png'});await ams.screenshot({path:O+n+'_ams.png'}).catch(()=>{});await host.screenshot({path:O+n+'_host.png'});};
 await sleep(2500);
 await khh.getByRole('button',{name:'準備好'}).click(); await ams.getByRole('button',{name:'準備好'}).click(); await sleep(400); await shot('01lobby');
 await host.locator('#nx').click(); await sleep(1800); // 控台開始
 ok(await G('__stage.G.phase')==='cell','控台按「開始」大螢幕進入第一段');
 // 訪客是 khh（side A：city=ams）。先試：還沒翻開就按走，不該動
 const x0=await G('__stage.G.c.x'); const mb=await khh.locator('#main').boundingBox();
 await shot('02start');
 // 拿起一張牌
 await khh.locator('.fc').nth(1).click(); await sleep(300); await khh.screenshot({path:O+'03_khh_lifted.png'});
 ok(await khh.locator('#main').innerText()==='放進我的半格','拿起後主按鈕寫「放進我的半格」');
 await khh.locator('#main').click(); await sleep(600);
 ok(await G('__stage.G.c.vcard')!==null&&await G('__stage.G.c.reveal')<0,'訪客不用走路就能放牌，且只放一邊不翻開');
 await shot('04khh_placed');
 const pubHidden=await khh.evaluate('JSON.stringify(__play.S).includes("vpick")');
 ok(!pubHidden,'牌背朝上時狀態裡沒有 vpick／lpick');
 // 試按住走（還沒翻開）
 await khh.locator('#main').hover(); 
 await ams.locator('.fc').nth(0).click(); await sleep(200); await ams.screenshot({path:O+'05_ams_lifted.png'});
 await ams.locator('#main').click(); await sleep(400);
 await shot('06both_placed_revealing'); await sleep(1500); await shot('07revealed');
 ok(await G('__stage.G.c.reveal')>=0,'兩邊都放後一起翻開');
 ok(await G('__stage.G.c.stage')==='brief','翻開後先進「看場景」階段');
 await sleep(3500); ok(await G('__stage.G.c.stage')==='play','3 秒後開始同框演 10 秒'); await sleep(600);
 const synth=(p,sel,type,x,y)=>p.evaluate(([sel,type,x,y])=>{const el=document.querySelector(sel);el.dispatchEvent(new PointerEvent(type,{clientX:x,clientY:y,pointerId:7,bubbles:true,cancelable:true,isPrimary:false}));},[sel,type,x,y]);
 await khh.screenshot({path:O+'07b_khh_play.png'}); await ams.screenshot({path:O+'07b_ams_play.png'});
 const jb=await khh.locator('#joy').boundingBox(), ab=await ams.locator('#joy').boundingBox(); const jx=jb.x+jb.width/2,jy=jb.y+jb.height/2,ax=ab.x+ab.width/2,ay=ab.y+ab.height/2;
 const x1=await G('__stage.G.c.x');
 await khh.mouse.move(jx,jy); await khh.mouse.down(); await khh.mouse.move(jx+90,jy,{steps:4}); await sleep(1500); await st.screenshot({path:O+'08drag_one_stage.png'});
 ok(await G('__stage.G.c.x')>x1+100,'手指在下方條上往右拖，訪客人偶往右走');
 ok(await G('__stage.G.c.near')===false,'只有一個人動時還沒靠近');
 await synth(ams,'#joy','pointerdown',ax,ay); await synth(ams,'#joy','pointermove',ax-90,ay);
 let t0=Date.now(),near=false; while(Date.now()-t0<9000&&!near){await sleep(250);near=await G('__stage.G.c.near');}
 ok(near,'兩人都拖曳後靠近'); await st.screenshot({path:O+'09near_stage.png'}); await khh.mouse.up(); await synth(ams,'#joy','pointerup',ax-90,ay); await sleep(500);
 const S1=await khh.locator('#scene').boundingBox(), v=JSON.parse(await khh.evaluate('JSON.stringify(__test.V)')), SA=await ams.locator('#scene').boundingBox(), va=JSON.parse(await ams.evaluate('JSON.stringify(__test.V)'));
 await khh.mouse.move(S1.x+v.x/1600*S1.width,S1.y+700/900*S1.height); await khh.mouse.down(); await sleep(550);
 await synth(ams,'#scene','pointerdown',SA.x+va.lx/1600*SA.width,SA.y+700/900*SA.height); await sleep(550);
 ok(await G('__stage.G.c.rV&&__stage.G.c.rL'),'長按自己的人偶＝兩人都伸手');
 const aw=w=>SA.x+w/1600*SA.width; for(const f of [.2,.6,1]) { await synth(ams,'#scene','pointermove',aw(va.lx+(va.x-va.lx)*f),SA.y+650/900*SA.height); await sleep(150); }
 await st.screenshot({path:O+'10give_stage.png'}); await synth(ams,'#scene','pointerup',aw(va.x),SA.y+650/900*SA.height); await sleep(300); await khh.mouse.up();
 ok(await G('__stage.G.c.handed'),'在地人拖物件遞、訪客同位置接住');
 let k=0; while(!(await G('__stage.G.c.done'))&&k++<20) await sleep(300); await sleep(1000);
 ok(await G('__stage.G.c.carryInfo&&__stage.G.c.carryInfo.label')==='咖啡','遞成功＝帶著咖啡');
 ok(await G('__stage.G.c.done'),'遞接後定格＝這一段完成'); await shot('09done'); const cellDone=await G('__stage.G.cell');
 await sleep(9000); ok(await G('__stage.G.cell')===cellDone&&await G('__stage.G.phase')==='cell','完成後畫面停住 9 秒不自動跳');
 await host.screenshot({path:O+'10_host_done.png'});
 await host.locator('#nx').click(); await sleep(1500); ok(await G('__stage.G.cell')===cellDone+1,'主持按「下一段」才進第 2 段'); await shot('11cell2');
 // ---- 失敗路徑：關掉 ams 手機（在地人）----
 await ams.context().close(); await sleep(6500); await shot('12ams_gone'); 
 ok(!(await khh.locator('#banner').isVisible())&&!(await G('bannerList()')),'斷線時手機與大螢幕不出現紅色警示條（只有控台有）');
 ok((await host.locator('#card').getAttribute('class')).includes('bad'),'控台顯示斷線卡');
 ok(await host.locator('#px').isVisible(),'控台出現「代放一張（預錄）」');
 await host.locator('#px').click(); await sleep(800); ok(await G('__stage.G.c.lsrc')==='prerec','代放：系統用預錄補上在地人的牌'); await khh.locator('.fc').first().click(); await khh.locator('#main').click(); await sleep(2000); await shot('13proxy');
 await host.locator('#px').click(); await sleep(16000); ok(await G('__stage.G.c.done')&&await G('__stage.G.c.meet'),'代走後兩人自己走進會合圈');  await shot('14proxy_done');
 // ---- 自己斷線橫幅 ----
 await khh.context().setOffline(true); await sleep(1500); await khh.screenshot({path:O+'15_khh_self_offline.png'}); ok((await khh.locator('#conn').getAttribute('class'))==='bad','自己斷網：手機右上角連線點變紅（不放警示條）'); await khh.context().setOffline(false);
 log(errs.join('\n')||'no page errors'); log('FAILS:',fails.length,fails.join(' | ')); await b.close();
})();
