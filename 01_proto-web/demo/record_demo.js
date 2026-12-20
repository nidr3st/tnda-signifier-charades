// 錄示意影片：逐格步進（不看即時時間），輸出 JPEG 影格，再用 ffmpeg 合成。
// 用法：在 repo 根目錄執行 python3 -m http.server 8770，然後 node record_demo.js [輸出資料夾]（需 puppeteer-core 與 Chrome）
const pp = require('puppeteer-core'), fs = require('fs'); const OUT = process.argv[2] || '/tmp/v8frames', FPS = 12, DT = 1 / FPS;
const HTML = `<!doctype html><meta charset=utf-8><body style="margin:0;width:1280px;height:720px;background:#14121f;color:#fff;font-family:'Noto Sans TC','WenQuanYi Zen Hei',sans-serif;position:relative;overflow:hidden">
<iframe id=s src="/01_proto-web/stage.html?manual=1&bots=10" style="position:absolute;left:16px;top:16px;width:800px;height:450px;border:0;border-radius:12px"></iframe>
<div id=ph>
 <div style="position:absolute;left:836px;top:16px;width:207px;height:413px;border-radius:22px;background:#000;padding:4px;box-sizing:border-box;overflow:hidden"><iframe id=l src="/01_proto-web/local.html" style="width:390px;height:780px;border:0;transform:scale(.52);transform-origin:0 0;background:#14121f"></iframe></div>
 <div style="position:absolute;left:1057px;top:16px;width:207px;height:413px;border-radius:22px;background:#000;padding:4px;box-sizing:border-box;overflow:hidden"><iframe id=p src="/01_proto-web/play.html" style="width:390px;height:780px;border:0;transform:scale(.52);transform-origin:0 0;background:#14121f"></iframe></div>
 <div style="position:absolute;left:836px;top:436px;width:207px;text-align:center;font-size:16px;font-weight:700">在地人手機：事件卡</div><div style="position:absolute;left:1057px;top:436px;width:207px;text-align:center;font-size:16px;font-weight:700">觀眾手機：貼紙</div>
</div>
<div id=cs style="display:none;position:absolute;left:880px;top:16px;width:340px;height:520px;border-radius:22px;background:#000;padding:4px;box-sizing:border-box;overflow:hidden"><iframe id=c src="/01_proto-web/costume.html" style="width:390px;height:780px;border:0;transform:scale(.85);transform-origin:0 0;background:#14121f"></iframe></div>
<div id=cap style="position:absolute;left:16px;top:482px;width:800px;height:222px;border-radius:14px;background:#262240;padding:16px 22px;box-sizing:border-box;font-size:26px;line-height:1.45"></div>
<div id=lg style="position:absolute;left:836px;top:476px;width:428px;font-size:14px;line-height:1.6;color:#b9b3d6">黃＝可操作　灰＝已鎖定　橘＝阿姆斯特丹　藍＝高雄　紅＝備案<br>沒有分數、沒有成功失敗。<br><b style="color:#ff8a8a">預錄＝示意</b>：訪客動作、阿姆斯特丹側、機器人貼紙都是示意；內容為假設，沒找組員確認。</div></body>`;
(async () => {
  fs.rmSync(OUT, { recursive: true, force: true }); fs.mkdirSync(OUT, { recursive: true });
  const b = await pp.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox'] });
  const pg = await b.newPage(); await pg.setViewport({ width: 1280, height: 720 });
  await pg.setRequestInterception(true); pg.on('request', r => r.url().endsWith('/__demo.html') ? r.respond({ status: 200, contentType: 'text/html', body: HTML }) : r.continue());
  pg.on('pageerror', e => console.log('PE', e.message));
  await pg.goto('http://localhost:8770/__demo.html'); await pg.waitForFunction("document.getElementById('s').contentWindow.ready===true && document.getElementById('c').contentWindow.ready===true", { timeout: 40000 });
  const w = ms => new Promise(r => setTimeout(r, ms)); let n = 0;
  const W = id => `document.getElementById('${id}').contentWindow`;
  const cap = h => pg.evaluate(h => document.getElementById('cap').innerHTML = h, h);
  const st = f => pg.evaluate(`(${f})(${W('s')})`);
  const frame = async () => { await st(w => w.__stage.step(1 / 12)); await w(25); await pg.screenshot({ path: `${OUT}/${String(n++).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 82 }); };
  const run = async sec => { for (let i = 0; i < Math.round(sec * FPS); i++) await frame(); };
  const ff = sec => st(`w => w.__stage.ff(${sec})`);
  const rt = () => st(w => w.__stage.G.rt);
  const phase = () => st(w => w.__stage.G.phase);
  const clickIn = (id, sel, i) => pg.evaluate((id, sel, i) => { const d = document.getElementById(id).contentDocument; d.querySelectorAll(sel)[i].click(); }, id, sel, i);
  const setSel = (i, v) => pg.evaluate((i, v) => { const d = document.getElementById('c').contentDocument, s = d.querySelectorAll('select')[i]; s.value = v; s.dispatchEvent(new Event('change')); }, i, v);
  const until = async (t) => { while ((await rt()) < t) await frame(); };
  // ---- 0 造型與開場 ----
  await pg.evaluate("document.getElementById('ph').style.display='none';document.getElementById('cs').style.display='block';document.getElementById('lg').style.display='none'");
  await cap('<b>① 開場：兩位組員先做自己的形象</b><br>從造型庫選頭、帽子、上衣…（佔位版，美術庫 v1）'); await run(2.5);
  await clickIn('c', 'button.ams', 0); await run(1); await setSel(1, 3); await setSel(2, 4); await run(1); await clickIn('c', '.btn:not(.khh):not(.ams)', 0); await run(1.2);
  await clickIn('c', 'button.khh', 0); await run(.6); await setSel(1, 4); await setSel(2, 3); await run(1); await clickIn('c', '.btn:not(.khh):not(.ams)', 0);
  await cap('<b>大螢幕等主持開始</b><br>觀眾掃 QR 進入；左右是兩位組員做好的形象'); await run(2.5);
  await pg.evaluate("document.getElementById('cs').style.display='none';document.getElementById('ph').style.display='block';document.getElementById('lg').style.display='block'");
  // ---- 回合 1：高雄訪客在阿姆斯特丹 ----
  await st(w => w.__stage.onMsg({ t: 'host', cmd: 'start' })); await cap('<b>② 第 1 回合：高雄組員去阿姆斯特丹的早上</b><br>目標很簡單：08:30 前走到橋邊拿咖啡。<br>訪客用身體動作走、停、拿（這裡是預錄動作，標「預錄」）'); await run(5);
  await cap('<b>③ 訪客走路中</b><br>鏡頭骨架驅動形象；鏡頭失敗時自動改預錄'); await until(9.8);
  await cap('<b>④ 在地人丟出事件卡「下雨了」</b><br>事件馬上發生在場景，訪客自己想辦法'); await clickIn('l', '.card', 0); await run(6);
  await cap('<b>⑤ 全場手機送貼紙：小龍亂入</b><br>貼紙是這座城市的荒謬事件，不是題目'); await clickIn('p', '.card', 3); await run(5.5);
  await cap('<b>⑥ 在地人再丟「電車來了」</b><br>訪客停下來等，落差一眼看到，沒有對錯'); await clickIn('l', '.card', 1); await until(26); 
  await cap('<b>⑦ 繼續走到橋邊拿咖啡</b><br>到終點只是收格，不會跳出「過關」'); await until(34.9);
  await cap('<b>⑧ 時間到，這一格收起來</b><br>訪客從 3 個備選標題選一個，沒有分數'); await run(3); await st(w => w.__stage.pickTitle(1)); await run(2.6);
  await cap('<b>⑨ 換邊</b><br>下一回合：阿姆斯特丹組員去高雄'); await run(2.2); await st(w => w.__stage.onMsg({ t: 'host', cmd: 'swap' }));
  // ---- 回合 2：阿姆斯特丹訪客在高雄（快轉中段）----
  await cap('<b>⑩ 第 2 回合：阿姆斯特丹組員去高雄的中午</b><br>在地人換成高雄組員，事件卡也換成高雄的：午後雨、機車、太陽'); await run(4.5);
  await ff(5); await until(9.9); await clickIn('l', '.card', 1); await cap('<b>⑪ 高雄在地人丟「機車衝過來」</b>'); await run(5);
  await clickIn('l', '.card', 2); await cap('<b>⑫ 再丟「太陽很大」：訪客搧著風走</b>'); await run(5);
  await cap('<b>（快轉到收格）</b>'); await ff(36 - (await rt()) + .1); await run(1); await st(w => w.__stage.pickTitle(0)); await run(2.5); await st(w => w.__stage.onMsg({ t: 'host', cmd: 'swap' }));
  // ---- 回合 3 ----
  await cap('<b>⑬ 第 3 回合：高雄組員再去阿姆斯特丹（晚上）</b>'); await run(3); await ff(7); await until(9.9); await clickIn('l', '.card', 1); await cap('<b>⑭ 在地人丟「橋升起」</b><br>路被擋住，訪客只好等'); await run(5.5);
  await ff(36 - (await rt()) + .1); await run(1); await st(w => w.__stage.pickTitle(0)); await run(3);
  // ---- 結尾 ----
  await cap('<b>⑮ 三格收成一天</b><br>每一格留下訪客的應對動畫與標題；沒有分數、沒有輸贏'); await run(8);
  await b.close(); console.log('frames', n);
})();
