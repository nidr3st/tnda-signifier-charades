const pp = require('puppeteer-core'); const w = ms => new Promise(r => setTimeout(r, ms));
const HTML = `<!doctype html><meta charset=utf-8><body style="margin:0;width:1280px;height:720px;background:#14121f;color:#fff;font-family:'Noto Sans TC',sans-serif;overflow:hidden;position:relative">
<div style="position:absolute;left:24px;top:14px;font-size:22px;font-weight:700;letter-spacing:.1em">大螢幕（展場）</div>
<div style="position:absolute;left:960px;top:14px;font-size:22px;font-weight:700;letter-spacing:.1em">觀眾手機</div>
<iframe id=s src="/v5/stage.html?bots=14" style="position:absolute;left:24px;top:54px;width:896px;height:504px;border:0;border-radius:14px"></iframe>
<div style="position:absolute;left:960px;top:54px;width:284px;height:610px;border-radius:30px;background:#000;padding:12px"><iframe id=p src="/v5/play.html" style="width:260px;height:586px;border:0;border-radius:20px;background:#0d1030"></iframe></div>
<div id=cap style="position:absolute;left:24px;top:580px;width:896px;height:110px;border-radius:14px;background:#262240;padding:16px 22px;font-size:30px;line-height:1.4;box-sizing:border-box"></div>
<div id=step style="position:absolute;left:24px;top:696px;font-size:15px;opacity:.6">示意影片：動作為程式預錄、題目與美術為佔位／第一版</div></body>`;
(async () => {
  const b = await pp.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required'] });
  const pg = await b.newPage(); await pg.setViewport({ width: 1280, height: 720 });
  await pg.setRequestInterception(true); pg.on('request', r => r.url().endsWith('/__demo.html') ? r.respond({ status: 200, contentType: 'text/html', body: HTML }) : r.continue());
  pg.on('pageerror', e => console.log('PE', e.message));
  await pg.goto('http://localhost:8765/__demo.html'); await w(3500);
  const cap = t => pg.evaluate(t => document.getElementById('cap').innerHTML = t, t);
  const S = f => pg.evaluate(f => { const w = document.getElementById('s').contentWindow; return eval('(' + f + ')')(w); }, f.toString());
  const Pf = f => pg.evaluate(f => { const w = document.getElementById('p').contentWindow; return eval('(' + f + ')')(w); }, f.toString());
  const rec = await pg.screencast({ path: '/home/user/shots/demo_raw.webm' });
  await cap('<b>① 大螢幕出現 QR</b><br>觀眾用手機掃碼加入，不用安裝 App'); await w(3500);
  await Pf(w => { w.document.getElementById('nm').value = '小明'; w.join(); }); await cap('<b>② 手機輸入暱稱加入</b><br>大螢幕即時看到人數'); await w(3500);
  for (let q = 0; q < 2; q++) {
    await S(w => w.__stage.next()); const t0 = Date.now();
    await cap(`<b>③ 第 ${q + 1} 題開始：只看到頭和身體</b><br>手腳是虛線，手機先鎖住不能選`); await w(2300);
    await cap('<b>④ 線索 2：手腳和軌跡出現</b><br>這時手機選項才開放'); await w(3000);
    await cap('<b>⑤ 線索 3：道具與城市小字貼上</b><br>觀眾邊看邊用手機選卡'); await w(1500);
    const ans = await S(w => w.__stage.G.answer); await Pf((w, a) => 0).catch(() => {});
    await pg.evaluate((a) => document.getElementById('p').contentWindow.pick(a), q === 0 ? ans : (ans + 1) % 4);
    await cap(`<b>⑥ 手機點一張卡送出</b><br>${q === 0 ? '（這題選對）' : '（這題故意選錯）'}　大螢幕顯示已作答人數`);
    for (let i = 0; i < 40; i++) { await w(500); if (await S(w => w.__stage.G.phase) === 'reveal') break; }
    await cap('<b>⑦ 揭曉：正確答案、每個選項票數</b><br>另一城市的版本並排，手機顯示對錯與得分'); await w(6500);
  }
  await rec.stop(); await b.close();
})();
