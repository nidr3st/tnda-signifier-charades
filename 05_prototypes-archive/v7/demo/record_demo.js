const pp = require('puppeteer-core'); const w = ms => new Promise(r => setTimeout(r, ms));
const HTML = `<!doctype html><meta charset=utf-8><body style="margin:0;width:1280px;height:720px;background:#14121f;color:#fff;font-family:'Noto Sans TC',sans-serif;overflow:hidden;position:relative">
<div style="position:absolute;left:24px;top:14px;font-size:22px;font-weight:700;letter-spacing:.1em">大螢幕（展場）</div>
<div style="position:absolute;left:960px;top:14px;font-size:22px;font-weight:700;letter-spacing:.1em">觀眾手機</div>
<iframe id=s src="/05_prototypes-archive/v7/stage.html?bots=14" style="position:absolute;left:24px;top:54px;width:896px;height:504px;border:0;border-radius:14px"></iframe>
<div style="position:absolute;left:960px;top:54px;width:284px;height:630px;border-radius:30px;background:#000;padding:12px"><iframe id=p src="/05_prototypes-archive/v7/play.html" style="width:260px;height:606px;border:0;border-radius:20px;background:#0d1030"></iframe></div>
<div id=cap style="position:absolute;left:24px;top:574px;width:896px;height:112px;border-radius:14px;background:#262240;padding:14px 22px;font-size:27px;line-height:1.4;box-sizing:border-box"></div>
<div style="position:absolute;left:24px;top:696px;font-size:15px;opacity:.6">示意影片 v7：動作卡與阿姆斯特丹（預錄）答案是假資料；高雄是一支真實操作的手機＋14 個模擬觀眾</div></body>`;
(async () => {
  const b = await pp.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox'] });
  const pg = await b.newPage(); await pg.setViewport({ width: 1280, height: 720 });
  await pg.setRequestInterception(true); pg.on('request', r => r.url().endsWith('/__demo.html') ? r.respond({ status: 200, contentType: 'text/html', body: HTML }) : r.continue());
  pg.on('pageerror', e => console.log('PE', e.message));
  await pg.goto('http://localhost:8767/__demo.html'); await w(3000);
  const cap = t => pg.evaluate(t => document.getElementById('cap').innerHTML = t, t);
  const S = f => pg.evaluate(f => { const w = document.getElementById('s').contentWindow; return eval('(' + f + ')')(w); }, f.toString());
  const P = (n) => pg.evaluate(n => document.getElementById('p').contentWindow.pick(n), n);
  const G = () => S(w => ({ phase: w.__stage.G.phase, step: w.__stage.G.step, n: w.__stage.G.slots.length }));
  const until = async (f, max = 40) => { for (let i = 0; i < max * 4; i++) { if (f(await G())) return; await w(250); } };
  const rec = await pg.screencast({ path: '/home/user/shots/demo7_raw.webm' });
  await cap('<b>① 開場</b>：大螢幕出 QR，觀眾用手機掃碼加入'); await w(3500);
  await pg.evaluate(() => { const f = document.getElementById('p').contentWindow; f.document.getElementById('nm').value = '小明'; f.join(); }); await cap('<b>② 手機輸入暱稱加入</b>'); await w(2500);
  await S(w => w.__stage.next()); await cap('<b>③ 兩城同時蓋一天</b>：高雄（真人手機）和阿姆斯特丹（預錄示範資料）同時作答<br>先選自己會怎麼做，再猜對岸'); await w(4800);
  // 第 1 格
  await until(g => g.phase === 'step'); await cap('<b>④ 第 1 格「早上上班」· 第 1 步：你自己會怎麼做？</b><br>每個人的選擇變成一張貼紙，從左右兩側飛到自己那一板'); await w(5500);
  await P(1); await cap('<b>⑤ 手機點一張</b>（也可以看到左右兩板的貼紙一張張飛進來堆高）'); await until(g => g.step === 2 || g.phase === 'reveal');
  await cap('<b>⑥ 第 2 步：猜對岸</b><br>猜的貼紙<b>飛過去</b>疊在對方的板上，虛線＝想像'); await w(5000); await P(0); await until(g => g.phase === 'reveal');
  await cap('<b>⑦ 揭曉：最高票留下</b><br>想像和真相一致＝「對上」（金邊）。兩邊都對上，下一格走「對上」那條路'); await w(7500);
  // 第 2 格（落差）
  await S(w => w.__stage.next()); await until(g => g.phase === 'step'); await cap('<b>⑧ 第 2 格「下雨了」</b>：題目的前提用剛揭曉的真相（早上誰騎什麼）<br>貼紙一樣兩邊同時飛進來'); await w(6500);
  await P(1); await until(g => g.step === 2 || g.phase === 'reveal'); await cap('<b>⑨ 第 2 步：猜對岸</b>'); await w(5000); await P(0); await until(g => g.phase === 'reveal');
  await cap('<b>⑩ 這格有落差</b>：想像和真相不同，板上留下<b>紅線</b>，不用多做任何動作<br>下一格改走「落差」那條路'); await w(8000);
  await cap('<b>（略過中間兩格）</b>題庫是樹：每格依「對上／落差」走到不同的下一格，一局固定 4 格'); await S(w => w.__stage.ff(2)); await w(3000);
  // 尾聲
  await S(w => w.__stage.next()); await cap('<b>⑪ 尾聲：雙城海報</b>'); await until(g => g.phase === 'intro' || g.phase === 'paste', 8); await w(4500); await until(g => g.phase === 'paste');
  await S(w => { const g = w.__stage.G; for (let i = 0; i < 14; i++) if (g.players['bot' + i]) g.players['bot' + i].sticker = i % 6; }); await P(2); await cap('<b>⑫ 每人貼一張貼紙到雙城海報</b><br>下方是這一天 4 格的結果，整局的紅線都連在這裡'); await w(6000);
  await S(w => w.__stage.next()); await cap('<b>⑬ 海報完成</b>：看到兩城的想像跟真實差在哪幾格<br>手機出現結果卡，可以存下'); await w(8000);
  await rec.stop(); await b.close();
})();
