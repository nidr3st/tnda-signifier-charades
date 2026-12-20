// v7 畫面：兩塊板（高雄左、阿姆斯特丹右）同一格四張動作卡，每票一張貼紙從投票者那一側飛到板上堆疊。
// Board.drawV7(ctx, st)；st.mode = 'slot' | 'poster'
//  slot：st = {title, options[{card,label}], ev[{side,step,card,t0}], now, step, rev(揭曉時)}
//  ev：每票一筆。真相＝自己那一板 step1；想像＝對方那一板 step2（高雄猜的貼到阿姆斯特丹板、阿姆斯特丹猜的貼到高雄板）
(function (g) {
  const K = Board._k, PAPER = '#f6f0e2', NAMES = { khh: '高雄', ams: '阿姆斯特丹' }, CC = { khh: '#ff3d9a', ams: '#2f8fff' };
  const X0 = { khh: 40, ams: 820 }, CW = 185, FLY = 750;
  let BG = null;
  function bg() {
    if (BG) return BG; const cv = document.createElement('canvas'); cv.width = K.VW; cv.height = K.VH; const ctx = cv.getContext('2d'), r = rng(9);
    ctx.fillStyle = '#2a2622'; ctx.fillRect(0, 0, K.VW, K.VH); ctx.fillStyle = PT.grain(ctx, '#3a342d'); ctx.fillRect(0, 0, K.VW, K.VH);
    sticker(ctx, torn([[20, 20], [800, 20], [800, 880], [20, 880]], r, 3, 26), PT.dots(ctx, '#14224a', '#1f3a7a', 3), { border: 0 });
    sticker(ctx, torn([[800, 20], [1580, 20], [1580, 880], [800, 880]], r, 3, 26), PT.grain(ctx, '#d9c9a0'), { border: 0 });
    ctx.fillStyle = '#ff3d9a'; ctx.fillRect(20, 20, 6, 860); tape(ctx, 800, 200, 120, 44, -.3); tape(ctx, 800, 700, 120, 44, .3);
    return BG = cv;
  }
  const pileXY = (city, pile, ci, k, n) => { // 第 k 張（0 起）在 city 板、pile(truth|imag)、第 ci 欄的位置
    const cx = X0[city] + CW * (ci + .5), x = cx + (pile === 'truth' ? -45 : 45), sp = Math.min(25, 300 / Math.max(1, n)); return [x, 836 - k * sp, sp];
  };
  function stk(ctx, x, y, col, imag, a) {
    ctx.save(); ctx.globalAlpha = a; ctx.shadowColor = 'rgba(0,0,0,.35)'; ctx.shadowOffsetY = 3; ctx.shadowBlur = 4;
    ctx.fillStyle = imag ? '#eee' : col; ctx.strokeStyle = imag ? col : '#fff'; ctx.lineWidth = imag ? 4 : 3; if (imag) ctx.setLineDash([8, 5]); ctx.fillRect(x - 36, y - 10, 72, 20); ctx.strokeRect(x - 36, y - 10, 72, 20); ctx.restore();
  }
  function slot(ctx, st) {
    const { clips, cards, t, now, ev, options, rev } = st; ctx.drawImage(bg(), 0, 0);
    label(ctx, st.title, 800, 66, 54, '#1b1b1b', '#ffe14d', -.012);
    // 各板各欄的堆疊：lane[city][pile][card] = 該堆的所有貼紙（依時間）
    const lane = { khh: { truth: [[], [], [], []], imag: [[], [], [], []] }, ams: { truth: [[], [], [], []], imag: [[], [], [], []] } };
    ev.slice().sort((a, b) => a.t0 - b.t0).forEach(e => { if (e.step === 1) lane[e.side].truth[e.card].push(e); else lane[e.side === 'khh' ? 'ams' : 'khh'].imag[e.card].push(e); });
    ['khh', 'ams'].forEach(city => {
      label(ctx, NAMES[city] + (city === 'ams' ? '（預錄示範資料）' : ''), X0[city] + 370, 130, 32, '#fff', CC[city], city === 'khh' ? -.02 : .02);
      options.forEach((o, i) => {
        const cx = X0[city] + CW * (i + .5), top = rev ? (rev.truth[city] === i) : false, itop = rev ? (rev.imag[city] === i) : false, dim = rev && !top && !itop;
        ctx.save(); ctx.globalAlpha = dim ? .45 : 1;
        sticker(ctx, torn([[cx - 86, 188], [cx + 86, 188], [cx + 86, 880], [cx - 86, 880]], rng(i + 3), 2, 24), PAPER, { border: top || itop ? 7 : 4, bc: top && itop ? '#e0a800' : top ? '#ff9a3d' : itop ? '#7c8aa6' : PAPER });
        label(ctx, 'ABCD'[i], cx - 62, 210, 30, '#fff', ['#d6304a', '#2b6fd6', '#d6a31c', '#2a9d5c'][i], -.05);
        const cd = cards[o.card]; K.performer(ctx, city, clips[cd.clip], cd.prop || null, (t + i * .7 + (city === 'ams' ? .3 : 0)) % 5, 3, i + 1, true, cx, 150, 335);
        label(ctx, o.label, cx, 440, 24, '#1b1b1b', '#ffe14d', i % 2 ? .02 : -.02);
        [['truth', -45], ['imag', 45]].forEach(([pile, dx]) => {
          const list = lane[city][pile][i], n = list.length; let landed = 0;
          list.forEach((e, k) => {
            const age = now - e.t0, [tx, ty] = pileXY(city, pile, i, k, n), from = e.side;
            if (age >= FLY) { landed++; stk(ctx, tx, ty, CC[from], pile === 'imag', 1); }
            else if (age > 0) { const u = age / FLY, ease = u * u * (3 - 2 * u), sx = from === 'khh' ? -30 : 1630; const x = sx + (tx - sx) * ease, y = 450 + (ty - 450) * ease - Math.sin(u * Math.PI) * 140; stk(ctx, x, y, CC[from], pile === 'imag', .9); }
          });
          ctx.fillStyle = '#1b1b1b'; ctx.font = '900 26px sans-serif'; ctx.textAlign = 'center'; ctx.fillText(landed || '', cx + dx, 870);
        });
        ctx.restore();
      });
      ctx.fillStyle = '#1b1b1b'; ctx.font = '700 20px sans-serif'; ctx.textAlign = 'center'; ctx.fillStyle = city === 'khh' ? '#fff' : '#1b1b1b';
      ctx.fillText('左堆＝自己選的（真相）　右堆＝對岸猜的（想像）', X0[city] + 370, 166);
    });
    if (rev) ['khh', 'ams'].forEach(city => {
      const ok = rev.truth[city] === rev.imag[city], tc = X0[city] + CW * (rev.truth[city] + .5), ic = X0[city] + CW * (rev.imag[city] + .5);
      if (ok) label(ctx, '想像＝真相　對上', X0[city] + 370, 520, 34, '#1b1b1b', '#ffd23f', -.03);
      else { string(ctx, [ic + 45, 600], [tc - 45, 600], 70); label(ctx, '落差', (tc + ic) / 2, 520, 44, '#fff', '#d62828', .04); label(ctx, '想像「' + options[rev.imag[city]].label + '」≠ 真相「' + options[rev.truth[city]].label + '」', X0[city] + 370, 570, 24, '#1b1b1b', '#ffb3c7', -.02); }
    });
  }
  function poster(ctx, st) {
    ctx.drawImage(K.bg(), 0, 0); label(ctx, '高雄 × 阿姆斯特丹　一起蓋的一天', 800, 160, 50, '#1b1b1b', '#ffe14d', -.015);
    const COL = ['#ffe14d', '#ff9ec7', '#9fe3d6', '#a9c8ff', '#ffc08a', '#d4f08a'], r = rng(17);
    (st.stickers || []).forEach((s, i) => { const col = i % 7, row = Math.floor(i / 7); const x = 130 + col * 218 + (r() - .5) * 50, y = 245 + (row % 3) * 80 + (r() - .5) * 20 + (col % 2) * 26; label(ctx, s.text, x, y, 34, '#1b1b1b', COL[s.k], (r() - .5) * .3); });
    (st.slots || []).forEach((s, i) => { const x = 60 + i * 385, y = 560; sticker(ctx, torn([[x, y], [x + 345, y], [x + 345, y + 150], [x, y + 150]], rng(i + 40), 2, 20), s.match ? '#fff0b0' : '#ffd9d4', { border: 5, bc: s.match ? '#e0a800' : '#d62828' }); ctx.fillStyle = '#1b1b1b'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.font = '700 30px sans-serif'; ctx.fillText((i + 1) + ' ' + s.title, x + 20, y + 34); ctx.font = '700 22px sans-serif'; ctx.fillText('高雄：' + s.truth.khh, x + 20, y + 78); ctx.fillText('阿姆斯特丹：' + s.truth.ams, x + 20, y + 112); ctx.font = '900 26px sans-serif'; ctx.fillStyle = s.match ? '#8a6a00' : '#a11'; ctx.textAlign = 'right'; ctx.fillText(s.match ? '✓ 對上' : '≠ 落差', x + 328, y + 34); });
    const gp = (st.slots || []).map((s, i) => [s, i]).filter(([s]) => !s.match).map(([s, i]) => [60 + i * 385 + 172, 556]);
    for (let i = 1; i < gp.length; i++) string(ctx, gp[i - 1], gp[i], 38, '#d62828', 6); gp.forEach(p => pin(ctx, p[0], p[1], '#d62828'));
    if (gp.length) label(ctx, '紅線＝兩城想像跟真實有落差（' + gp.length + ' 處）', 800, 750, 30, '#fff', '#d62828', -.01);
    label(ctx, st.summary, 800, 815, 44, '#fff', '#1b1b1b', 0);
  }
  Board.drawV7 = (ctx, st) => { const k = ctx.canvas.width / K.VW; ctx.save(); ctx.scale(k, k); if (st.mode === 'poster') poster(ctx, st); else slot(ctx, st); ctx.restore(); };
})(window);
