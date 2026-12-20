// 紙線＋邊緣光：用「視覺」提示兩人在靠近（不寫字、不靠震動）。距離越近線越收緊，夠近時打結貼膠帶，螢幕邊緣的光越亮。
(function (g) {
  function draw(ctx, a, b, k, t = 0) { // a,b＝兩手的位置；k＝0（遠）~1（靠近）
    const dist = Math.hypot(b[0] - a[0], b[1] - a[1]), sag = (1 - k) * Math.min(40, dist * .08) + k * 46, cx = (a[0] + b[0]) / 2, cy = (a[1] + b[1]) / 2 + sag;
    ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    [[17, '#1b1b1b'], [11, '#f6f0e2']].forEach(([w, c]) => { ctx.lineWidth = w; ctx.strokeStyle = c; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.quadraticCurveTo(cx, cy, b[0], b[1]); ctx.stroke(); });
    if (k >= 1) { const mx = (a[0] + 2 * cx + b[0]) / 4, my = (a[1] + 2 * cy + b[1]) / 4; ctx.translate(mx, my); ctx.rotate(-.12); ctx.fillStyle = 'rgba(255,210,63,.95)'; ctx.strokeStyle = '#1b1b1b'; ctx.lineWidth = 4; ctx.fillRect(-34, -14, 68, 28); ctx.strokeRect(-34, -14, 68, 28); }
    ctx.restore();
  }
  function glow(ctx, W, H, k) { // 邊緣光
    if (k <= .02) return; const a = Math.min(.55, k * .6), w = 150; ctx.save();
    [[0, 0, w, 0], [W, 0, W - w, 0], [0, 0, 0, w], [0, H, 0, H - w]].forEach(([x0, y0, x1, y1]) => { const gr = ctx.createLinearGradient(x0, y0, x1, y1); gr.addColorStop(0, `rgba(255,214,90,${a})`); gr.addColorStop(1, 'rgba(255,214,90,0)'); ctx.fillStyle = gr; ctx.fillRect(0, 0, W, H); });
    ctx.restore();
  }
  g.Rope = { draw, glow };
})(window);
