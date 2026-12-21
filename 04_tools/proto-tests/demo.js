const { chromium } = require('/opt/node-tools/node_modules/playwright');
const U='http://localhost:8791/tools/demo-frame.html', OUT='/tmp/demo/'; require('fs').mkdirSync(OUT,{recursive:true});
(async()=>{
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
 const ctx=await b.newContext({viewport:{width:2540,height:820},recordVideo:{dir:OUT,size:{width:2540,height:820}}}); const pg=await ctx.newPage(); const errs=[]; pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto(U);
 const fr=id=>pg.frameLocator('#'+id), st=()=>pg.frames().find(f=>f.url().includes('stage.html')), fm=n=>pg.frames().find(f=>f.url().includes('me='+n));
 const sl=ms=>pg.waitForTimeout(ms), cap=(t,real=true)=>pg.evaluate(([t,r])=>cap(t,r),[t,real]); const G=e=>st().evaluate(e);
 const waitStage=async n=>{let i=0;while((await G('__stage.G.c&&__stage.G.c.stage'))!==n&&i++<250)await sl(150);};
 const click=async(id,sel,nth)=>{const l=fr(id).locator(sel); await (nth!=null?l.nth(nth):l).click();};
 // 在 iframe 內合成指標事件（第二根手指用；fx,fy＝元素內的比例位置）
 const synth=(n,sel,type,fx,fy)=>fm(n).evaluate(([sel,type,fx,fy])=>{const el=document.querySelector(sel),r=el.getBoundingClientRect();el.dispatchEvent(new PointerEvent(type,{clientX:r.left+fx*r.width,clientY:r.top+fy*r.height,pointerId:7,bubbles:true,cancelable:true,isPrimary:false}));},[sel,type,fx,fy]);
 const Vof=n=>fm(n).evaluate('JSON.parse(JSON.stringify(__test.V))');
 async function playPhase(handover,onlyVisitor){
  await waitStage('play'); let jb=null; for(let q=0;q<20&&!jb;q++){jb=await fr('khh').locator('#joy').boundingBox(); if(!jb) await sl(100);} const jx=jb.x+jb.width/2, jy=jb.y+jb.height/2;
  await st().evaluate('__stage.G.c.pt=0');
  await pg.mouse.move(jx,jy); await pg.mouse.down(); await pg.mouse.move(jx+90,jy,{steps:8});
  if(!onlyVisitor){ await synth('ams','#joy','pointerdown',.5,.5); await synth('ams','#joy','pointermove',.2,.5); }
  let t0=Date.now(), near=false; while(Date.now()-t0<(onlyVisitor?3500:9000)&&!near){ await sl(200); near=await G('__stage.G.c.near'); if(process.env.STOP1) console.log(await G('JSON.stringify({pt:+__stage.G.c.pt.toFixed(1),x:Math.round(__stage.G.c.x),lx:Math.round(__stage.G.c.lx),mv:[__stage.G.mvV,__stage.G.mvL]})')); if(await G('__stage.G.c.done')) break; }
  await pg.mouse.up(); if(!onlyVisitor) await synth('ams','#joy','pointerup',.2,.5); await sl(800);
  if(!handover) return near;
  if(!(await G('__stage.G.c.near'))||(await G('__stage.G.c.done'))) return near;
  await cap('靠近之後：長按自己的人偶＝伸手。在地人把咖啡拖向訪客，訪客同時長按、在同一個位置接住');
  const sb=await fr('khh').locator('#scene').boundingBox(), v=await Vof('khh');
  await pg.mouse.move(sb.x+v.x/1600*sb.width, sb.y+700/900*sb.height); await pg.mouse.down(); await sl(700);
  const va=await Vof('ams'); await synth('ams','#scene','pointerdown',va.lx/1600,700/900); await sl(900);
  for(const f of [.15,.4,.7,1]){ await synth('ams','#scene','pointermove',(va.lx+(va.x-va.lx)*f)/1600,650/900); await sl(350); }
  await sl(500); await synth('ams','#scene','pointerup',va.x/1600,650/900); await sl(400); await pg.mouse.up();
  let k=0; while(!(await G('__stage.G.c.done'))&&k++<30) await sl(200); return near;
 }
 await sl(4000);
 try{
 await st().evaluate('__stage.D.timing.localAbsentAfter=25;__stage.D.timing.playSec=16');
 await cap('1/7 開場：兩位組員用手機連上同一個畫面。高雄組員先換一個造型');
 await sl(2500); await fr('khh').getByText('換造型').click(); await sl(2500);
 await cap('換造型頁：每個部位一個下拉選單，存好後大螢幕的化身跟著換');
 await fr('khh').locator('select').first().selectOption({index:2}); await sl(1500); await fr('khh').locator('select').nth(2).selectOption({index:2}); await sl(1500);
 await fr('khh').getByText('存好，用這個形象').click(); await sl(2500);
 await pg.evaluate("document.getElementById('khh').src='../play.html?me=khh'"); await sl(3500);
 await cap('兩位按「準備好」（按鈕變綠、可再按取消）'); await fr('khh').getByRole('button',{name:'準備好'}).click(); await sl(1800); await fr('ams').getByRole('button',{name:'準備好'}).click(); await sl(3000);
 await cap('主持在控台按「開始：第一段」'); await fr('host').locator('#nx').click(); await sl(3500);
 // 第一段
 await cap('2/7 第一段・放牌：高雄是訪客，阿姆斯特丹是在地人。兩人手上的牌互相看不到'); await sl(4000);
 await cap('高雄先拿起一張牌（點一下，牌抬高）。不用先走路'); await click('khh','.fc',1); await sl(3500);
 await cap('按「放進我的半格」：牌背朝上放進右半格，對方看不到內容'); await click('khh','#main'); await sl(4500);
 await cap('阿姆斯特丹也拿起一張牌、放進左半格'); await click('ams','.fc',0); await sl(3000); await click('ams','#main'); await sl(1200);
 await cap('兩邊都放了：兩張牌一起翻開，兩支手機都出現同一個場景。訪客看到「早餐店前有人在等你」，在地人看到「有人要來找你」（不寫「要走到一起」）');
 await playPhaseIntro();
 async function playPhaseIntro(){ await sl(6500); }
 await cap('同框演 10 秒：大拇指在下面的條上左右拖，人偶就走。兩人越近，邊緣的光越亮（無連接線），人偶轉向對方');
 const rr=await playPhase(true,false); console.log('phase1',rr,await G('JSON.stringify({pt:__stage.G.c.pt,h:__stage.G.c.handed,rv:__stage.G.c.rV,rl:__stage.G.c.rL,d:__stage.G.c.done,log:__mlog.slice(-8)})')); if(process.env.STOP1){await ctx.close();await b.close();return;}
 await cap('定格：兩人靠近了。遞過去的咖啡＝訪客「帶著咖啡」，下一段在地人手上多一張牌。畫面停住，不自動跳'); await sl(9000);
 await cap('主持在控台按「下一段：中午」，才進第二段'); await fr('host').locator('#nx').click(); await sl(3500);
 await cap('第二段：阿姆斯特丹手上多了一張「加牌」（因為上一段帶著咖啡）'); await sl(5500);
 // 斷線
 await cap('3/7 失敗路徑：阿姆斯特丹手機斷線（這裡把那支手機的分頁關掉）');
 await pg.evaluate("document.getElementById('ams').src='about:blank'"); await sl(7500);
 await cap('只有主持控台出現紅色警示與「代放一張（預錄）」；大螢幕與手機不放警示條'); await sl(6500);
 await cap('主持按「代放一張（預錄）」：系統用預錄補上在地人的牌，牌上標「預錄」'); await fr('host').locator('#px').click(); await sl(4500);
 await cap('高雄照常放牌'); await click('khh','.fc',0); await sl(2500); await click('khh','#main'); await sl(5000);
 await cap('同框演：阿姆斯特丹離線，系統用預錄讓他走向訪客；高雄自己拖曳');
 await playPhase(false,true); await sl(7000);
 await cap('阿姆斯特丹手機回來了（重新開啟頁面）：狀態自動接回'); await pg.evaluate("document.getElementById('ams').src='../play.html?me=ams'"); await sl(6000);
 await fr('host').locator('#nx').click(); await sl(2500);
 // 第三、四段
 await cap('4/7 第三段：同樣的流程（遞接成功）');
 await click('khh','.fc',0); await sl(700); await click('khh','#main'); await sl(700); await click('ams','.fc',1); await sl(700); await click('ams','#main'); await sl(3000);
 await playPhase(true,false); await sl(5000); await fr('host').locator('#nx').click(); await sl(2500);
 await cap('第四段：只有高雄在動、對方沒跟上，時間到就定格成「晚到的版本」（不扣分、不算失敗）');
 await click('khh','.fc',0); await sl(700); await click('khh','#main'); await sl(700); await click('ams','.fc',1); await sl(700); await click('ams','#main'); await sl(3000);
 await playPhase(false,true); let kk=0; while(!(await G('__stage.G.c.done'))&&kk++<80) await sl(300); await sl(6000);
 await fr('host').locator('#nx').click(); await sl(2500);
 // 抵達
 await cap('5/7 四段完成：海報拼好，等在地人按「現在」'); await sl(5000);
 await cap('阿姆斯特丹按「現在」。真的會開鏡頭拼貼化；這支錄影沒有攝影機，改播預錄示意（畫面標紅「預錄示意」）',false); await fr('ams').locator('#main').click(); await sl(4000);
 await cap('海報撕開，露出「抵達的一刻」（預錄示意），訪客化身疊進來同框',false); await sl(13000);
 await cap('主持按「換邊」：角色對調'); await fr('host').locator('#nx').click(); await sl(5500);
 await cap('6/7 第二邊：阿姆斯特丹組員當訪客去高雄。主持按開始'); await fr('host').locator('#nx').click(); await sl(3500);
 await cap('第二邊為了展示長度：主持切到「預錄」，系統自己放牌、走路、遞接（加速播放）',false);
 await fr('host').locator('#pre').click(); await st().evaluate('window.__speed=4');
 let k=0; while((await G('__stage.G.phase'))==='cell'&&k++<300) await sl(500);
 await st().evaluate('window.__speed=1'); await sl(2500);
 await cap('第二邊四段完成。主持代按「現在」，播抵達的一刻（預錄示意）',false); await fr('host').locator('#nx').click(); await sl(14000);
 await cap('7/7 主持按「看兩張海報」'); await fr('host').locator('#nx').click(); await sl(3000); await cap('結束：兩張城市一天海報並排（沒有分數、沒有排名）'); await sl(8000);
 await pg.screenshot({path:OUT+'last.png'});
 }catch(e){console.log('ERR',e.stack.split('\n').slice(0,3).join('|'));await pg.screenshot({path:OUT+'err.png'});}
 console.log('errors:',errs.join('|')||'none'); await ctx.close(); await b.close();
})();
