const { chromium } = require('/opt/node-tools/node_modules/playwright'); const U='http://localhost:8791/';
(async()=>{
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']}); const errs=[];
 const sc=await b.newContext({viewport:{width:1280,height:720}}); const st=await sc.newPage(); await st.goto(U+'stage.html'); await st.waitForFunction('window.ready===true');
 const mk=async(me)=>{const c=await b.newContext({viewport:{width:375,height:667},deviceScaleFactor:2});const p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));await p.goto(U+'play.html?me='+me);await p.waitForFunction('window.ready===true');await p.waitForTimeout(1500);return p;};
 const ams=await mk('ams'), khh=await mk('khh'); const sl=ms=>st.waitForTimeout(ms), G=e=>st.evaluate(e);
 await sl(1200); await khh.getByRole('button',{name:'準備好'}).click(); await ams.getByRole('button',{name:'準備好'}).click(); await sl(300); await G('__stage.advance()'); await sl(1500);
 await khh.locator('.fc').nth(1).click(); await khh.locator('#main').click(); await ams.locator('.fc').nth(0).click(); await ams.locator('#main').click();
 let i=0; while((await G('__stage.G.c.stage'))!=='play'&&i++<80) await sl(150); await sl(700);
 const jb=await khh.locator('#joy').boundingBox(); await khh.mouse.move(jb.x+jb.width/2,jb.y+jb.height/2); await khh.mouse.down(); await sl(2100); await khh.mouse.up(); await sl(400);
 console.log('tapMode auto =',await khh.evaluate('__test.tapMode'),' joy visible =',await khh.locator('#joy').isVisible());
 await khh.screenshot({path:'/tmp/t11/fb_khh_tap.png'});
 const S=await khh.locator('#scene').boundingBox(); const x0=await G('__stage.G.c.x');
 await khh.mouse.click(S.x+900/1600*S.width,S.y+600/900*S.height); await sl(2500);
 console.log('x before/after tap',Math.round(x0),Math.round(await G('__stage.G.c.x')));
 console.log(errs.join('|')||'no errors'); await b.close();
})();
