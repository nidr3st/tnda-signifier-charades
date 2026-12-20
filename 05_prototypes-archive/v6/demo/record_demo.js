const pp = require('puppeteer-core'); const w = ms => new Promise(r => setTimeout(r, ms));
const HTML = `<!doctype html><meta charset=utf-8><body style="margin:0;width:1280px;height:720px;background:#14121f;color:#fff;font-family:'Noto Sans TC',sans-serif;overflow:hidden;position:relative">
<div style="position:absolute;left:24px;top:14px;font-size:22px;font-weight:700;letter-spacing:.1em">大螢幕（展場）</div>
<div style="position:absolute;left:960px;top:14px;font-size:22px;font-weight:700;letter-spacing:.1em">觀眾手機</div>
<iframe id=s src="/v6/stage.html?bots=14" style="position:absolute;left:24px;top:54px;width:896px;height:504px;border:0;border-radius:14px"></iframe>
<div style="position:absolute;left:960px;top:54px;width:284px;height:630px;border-radius:30px;background:#000;padding:12px"><iframe id=p src="/v6/play.html" style="width:260px;height:606px;border:0;border-radius:20px;background:#0d1030"></iframe></div>
<div id=cap style="position:absolute;left:24px;top:574px;width:896px;height:112px;border-radius:14px;background:#262240;padding:14px 22px;font-size:28px;line-height:1.4;box-sizing:border-box"></div>
<div style="position:absolute;left:24px;top:696px;font-size:15px;opacity:.6">示意影片 v6：動作為預錄、觀眾為真實操作的一支手機＋14 個模擬觀眾；題目與美術為第一版</div></body>`;
(async () => {
  const b = await pp.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox'] });
  const pg = await b.newPage(); await pg.setViewport({ width: 1280, height: 720 });
  await pg.setRequestInterception(true); pg.on('request', r => r.url().endsWith('/__demo.html') ? r.respond({ status: 200, contentType: 'text/html', body: HTML }) : r.continue());
  pg.on('pageerror', e => console.log('PE', e.message));
  await pg.goto('http://localhost:8766/__demo.html'); await w(3000);
  const cap = t => pg.evaluate(t => document.getElementById('cap').innerHTML = t, t);
  const S = f => pg.evaluate(f => { const w = document.getElementById('s').contentWindow; return eval('(' + f + ')')(w); }, f.toString());
  const phase = () => S(w => w.__stage.G.phase);
  const until = async (p, max = 30) => { for (let i = 0; i < max * 4; i++) { if ((await phase()) === p) return; await w(250); } };
  const rec = await pg.screencast({ path: '/home/user/shots/demo6_raw.webm' });
  await cap('<b>① 開場</b>：大螢幕出 QR，觀眾用手機掃碼加入<br>上方的「距離條」＝兩城的距離，現在 0%'); await w(3500);
  await pg.evaluate(() => { const d = document.getElementById('p').contentWindow.document; d.getElementById('nm').value = '小明'; document.getElementById('p').contentWindow.join(); }); await cap('<b>② 手機輸入暱稱加入</b><br>手機頂端也看得到同一條距離條'); await w(3000);
  // 第一幕
  await S(w => w.__stage.next()); await cap('<b>③ 第一幕「猜」</b>：阿姆斯特丹的組員演，高雄全場猜<br>每一幕開頭先說明這一幕要做什麼'); await until('watch', 8);
  await cap('<b>④ 線索逐步貼出</b>：先只有頭和身體，再出現手腳，最後貼上道具與城市小字<br>手機選項在線索 2 才開放'); await w(5500);
  let ans = await S(w => w.__stage.G.answer); await pg.evaluate(a => document.getElementById('p').contentWindow.pick(a), ans); await cap('<b>⑤ 手機點一張卡</b>，全員答完就揭曉'); await until('reveal', 15);
  await cap('<b>⑥ 揭曉：答案有後果</b><br>答對率讓<b>距離條</b>前進；答對的人貼一片到<b>共同海報</b>（沒有個人排行）'); await w(6500);
  await cap('<b>（略過第一幕的另外兩題）</b>距離條與海報累積'); await S(w => w.__stage.ff(2)); await w(2500);
  // 第二幕
  await S(w => w.__stage.next()); await cap('<b>⑦ 第二幕「換邊押注」</b>：這次高雄組員演，阿姆斯特丹的組員來猜<br>觀眾手機換成押注：對岸猜得中嗎？'); await until('watch', 8); await w(3500);
  await cap('<b>⑧ 觀眾押「猜得中」或「猜不中」</b><br>押的是人，不是知識；對岸沒真人時讀預錄答案'); await pg.evaluate(() => document.getElementById('p').contentWindow.pick(0)); await until('reveal', 15);
  await cap('<b>⑨ 揭曉：對岸的答案</b><br>押中的人貼海報，距離條再走'); await w(6500);
  await S(w => w.__stage.ff(1));
  // 第三幕
  await S(w => w.__stage.next()); await cap('<b>⑩ 第三幕「兩城對演」</b>：同一個動作兩城各演一次<br>猜哪邊是高雄（兩邊先不標城市、不上色）'); await until('watch', 8); await w(4500);
  ans = await S(w => w.__stage.G.answer); await cap('<b>⑪ 手機選「A 是高雄」或「B 是高雄」</b>'); await pg.evaluate(a => document.getElementById('p').contentWindow.pick(a), ans); await until('reveal', 15);
  await cap('<b>⑫ 揭曉：兩邊換上城市造型</b><br>看看你辨認文化的準不準'); await w(6500);
  await S(w => w.__stage.ff(1));
  // 尾聲
  await S(w => w.__stage.next()); await cap('<b>⑬ 尾聲「合演」</b>：距離走完，兩個化身相遇'); await until('finale', 10); await w(2000);
  await cap('<b>⑭ 雙城合演（乾杯），全場跟著做</b><br>共同海報完成；手機出現結果卡，可存下'); await w(8000);
  await rec.stop(); await b.close();
})();
