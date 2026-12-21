// 邊緣光：用「視覺」提示兩人在靠近（不寫字、不靠震動）。兩人之間不畫任何連接線；越近，螢幕邊緣的光越亮。
(function (g) {
  function glow(ctx, W, H, k) { // 邊緣光
    if (k <= .02) return; const a = Math.min(.55, k * .6), w = 150; ctx.save();
    [[0, 0, w, 0], [W, 0, W - w, 0], [0, 0, 0, w], [0, H, 0, H - w]].forEach(([x0, y0, x1, y1]) => { const gr = ctx.createLinearGradient(x0, y0, x1, y1); gr.addColorStop(0, `rgba(255,214,90,${a})`); gr.addColorStop(1, 'rgba(255,214,90,0)'); ctx.fillStyle = gr; ctx.fillRect(0, 0, W, H); });
    ctx.restore();
  }
  g.EdgeGlow = { glow };
})(window);
