// v6 新畫面：第三幕「不標城市」並排、尾聲「雙城合演」。依賴 skin_collage.js 匯出的 Board._k。
(function (g) {
  const K = Board._k, PAPER = '#f6f0e2';
  let BB = null;
  function blindBg() { // 沒有城市天際線、沒有城市名：只有 A、B 兩張紙板
    if (BB) return BB;
    const cv = document.createElement('canvas'); cv.width = K.VW; cv.height = K.VH; const ctx = cv.getContext('2d'), r = rng(11);
    ctx.fillStyle = '#2a2622'; ctx.fillRect(0, 0, K.VW, K.VH); ctx.fillStyle = PT.grain(ctx, '#3a342d'); ctx.fillRect(0, 0, K.VW, K.VH);
    sticker(ctx, torn([[40, 40], [780, 40], [780, 860], [40, 860]], r, 3, 24), PT.grid(ctx, '#e4dcc4', 'rgba(120,100,60,.2)'), { border: 0 });
    sticker(ctx, torn([[820, 40], [1560, 40], [1560, 860], [820, 860]], r, 3, 24), PT.grid(ctx, '#d6dde6', 'rgba(60,90,130,.2)'), { border: 0 });
    tape(ctx, 410, 40, 150, 46, -.05); tape(ctx, 1190, 40, 150, 46, .05);
    return BB = cv;
  }
  function draw(ctx, st) { // st: {mode:'blind'|'finale', q, clips, t, since, reveal, flip}
    const k = ctx.canvas.width / K.VW; ctx.save(); ctx.scale(k, k);
    const { q, clips, t, since } = st, tt = t % 5;
    if (st.mode === 'blind') {
      ctx.drawImage(blindBg(), 0, 0);
      const left = st.flip ? 'ams' : 'khh', right = st.flip ? 'khh' : 'ams'; // flip=true：B（右）是高雄
      const stage = st.reveal ? 3 : since < 2 ? 1 : since < 5 ? 2 : 3;
      [[left, 410, st.reveal ? left : 'nA', 'A'], [right, 1190, st.reveal ? right : 'nB', 'B']].forEach(([city, x, kit, L], i) => {
        K.performer(ctx, kit, clips[q.clips[city]], q.props && q.props[city], tt, stage, i + 1, st.reveal, x);
        label(ctx, L, x, 90, 60, '#1b1b1b', '#ffe14d', i ? .04 : -.04);
        if (st.reveal) label(ctx, { khh: '高雄', ams: '阿姆斯特丹' }[city], x, 810, 40, '#fff', city === 'khh' ? '#ff3d9a' : '#2f5fa8', i ? .03 : -.03);
      });
      if (!st.reveal) label(ctx, '哪一邊是高雄？', 800, 840, 40, '#1b1b1b', PAPER, -.02);
    } else { // finale
      ctx.drawImage(K.bg(), 0, 0);
      const e = Math.min(1, since / 2.5), ease = e * e * (3 - 2 * e);
      K.performer(ctx, 'khh', clips[q.clips.khh], q.props.khh, tt, 3, 1, true, 330 + (590 - 330) * ease);
      K.performer(ctx, 'ams', clips[q.clips.ams], q.props.ams, tt, 3, 2, true, 1250 - (1250 - 1010) * ease);
      const r = rng(31); for (let i = 0; i < 26; i++) { const x = 80 + r() * 1440, y = ((t * 40 + r() * 900) % 900), c = ['#ff3d9a', '#ffe14d', '#12c7b5', '#2f5fa8', '#f28c28'][i % 5]; ctx.save(); ctx.translate(x, y); ctx.rotate(t * (i % 3 - 1) + i); ctx.fillStyle = c; ctx.fillRect(-9, -5, 18, 10); ctx.restore(); }
      label(ctx, st.unlocked ? '雙城合演：乾杯！' : '差一點相遇，再合演一次：乾杯！', 800, 810, 46, '#1b1b1b', '#ffe14d', -.02);
    }
    ctx.restore();
  }
  Board.drawV6 = draw;
})(window);
