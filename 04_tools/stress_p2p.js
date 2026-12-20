#!/usr/bin/env node
// 壓力測試（自動、本機）：一個大螢幕頁＋N 個手機頁，模擬遊戲流量、同時反覆斷線重連、送影格，最後印出回報。
// 用法：先在 01_proto-web/ 跑 python3 tools/server.py 8790；再 node 04_tools/stress_p2p.js [N=6] [soakSec=120]
// 本機測試用自架總機：PS=localhost:9000:/:0（npm i peer 後 node -e "require('peer').PeerServer({port:9000,path:'/',host:'0.0.0.0'})"）。沒設 PS 就用 PeerJS 免費雲端（要能連外網）。
// 需要 playwright（npm i playwright）與 Chrome。沙盒／無 mDNS 環境加 NOMDNS=1。
const { chromium } = require(process.env.PW || 'playwright');
const N = +(process.argv[2] || 6), SOAK = +(process.argv[3] || 120), U = process.env.URL || 'http://localhost:8790/', PS = process.env.PS ? '&ps=' + process.env.PS : '', room = 'S' + Math.random().toString(36).slice(2, 5).toUpperCase();
(async () => {
  const args = ['--no-sandbox']; if (process.env.NOMDNS) args.push('--disable-features=WebRtcHideLocalIpsWithMdns');
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined, channel: process.env.CHROME ? undefined : 'chrome', args });
  const errs = [], mk = async url => { const c = await b.newContext({ viewport: { width: 420, height: 800 } }); const p = await c.newPage(); p.on('pageerror', e => errs.push(e.message)); await p.goto(url); return p; };
  const host = await mk(`${U}stresstest.html?room=${room}&as=stage${PS}`); await host.waitForTimeout(3000);
  const cl = []; for (let i = 1; i <= N; i++) cl.push(await mk(`${U}stresstest.html?room=${room}&me=p${i}${PS}`));
  await host.waitForTimeout(8000); for (const p of cl) await p.click('#b1');
  console.log(`房 ${room}：${N} 台已連，開始模擬流量；一半的手機同時做 10 次斷線重連，一台送影格`);
  const half = cl.slice(0, Math.ceil(N / 2)); for (const p of half) p.click('#b2'); cl[cl.length - 1].click('#b3');
  await host.waitForTimeout(Math.max(SOAK, 120) * 1000);
  console.log('===== 大螢幕端 =====\n' + await host.textContent('#rep'));
  for (const p of cl) console.log('--- 手機 ---\n' + await p.textContent('#rep'));
  if (errs.length) console.log('頁面錯誤：', [...new Set(errs)].join(' | '));
  await b.close();
})();
