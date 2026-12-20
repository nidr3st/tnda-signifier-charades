// 鏡頭拼貼化（本機運算，原始影像不離開這台裝置）：
// 鏡頭畫面 → 縮成 320x180 → 色塊化（每通道 4 階，暖色偏移）→ 邊緣描黑線 → 紙張顆粒。
// 輸出的小圖已經不是照片，之後才傳出去。到大螢幕再加白邊、撕邊（貼紙感）。
// 未實測：iPhone Safari 的即時幀率。這裡只用 2D canvas（320x180＝57,600 點），預期很輕，但要真機驗。
(function (g) {
  const W = 320, H = 180;
  function create(video) {
    const a = document.createElement('canvas'); a.width = W; a.height = H; const ax = a.getContext('2d', { willReadFrequently: true });
    const o = document.createElement('canvas'); o.width = W; o.height = H; const ox = o.getContext('2d');
    const lum = new Float32Array(W * H);
    // 影格 → 拼貼化小圖（回傳 canvas）
    function frame() {
      const vw = video.videoWidth || W, vh = video.videoHeight || H, k = Math.max(W / vw, H / vh), dw = vw * k, dh = vh * k;
      ax.drawImage(video, (W - dw) / 2, (H - dh) / 2, dw, dh);
      const im = ax.getImageData(0, 0, W, H), d = im.data, L = 4, step = 255 / (L - 1);
      for (let i = 0, p = 0; i < d.length; i += 4, p++) { lum[p] = .3 * d[i] + .59 * d[i + 1] + .11 * d[i + 2]; }
      const out = ox.createImageData(W, H), q = out.data;
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        const p = y * W + x, i = p * 4;
        let r = d[i], gg = d[i + 1], b = d[i + 2];
        const m = (r + gg + b) / 3; r = m + (r - m) * 1.5; gg = m + (gg - m) * 1.5; b = m + (b - m) * 1.5; // 加飽和
        r = Math.round(Math.min(255, Math.max(0, r)) / step) * step; gg = Math.round(Math.min(255, Math.max(0, gg)) / step) * step; b = Math.round(Math.min(255, Math.max(0, b)) / step) * step;
        r = r * .92 + 16; gg = gg * .9 + 14; b = b * .85 + 10; // 偏紙張暖色
        let e = 0;
        if (x > 0 && y > 0 && x < W - 1 && y < H - 1) { const gx = lum[p + 1] - lum[p - 1] + (lum[p - W + 1] - lum[p - W - 1] + lum[p + W + 1] - lum[p + W - 1]) * .5, gy = lum[p + W] - lum[p - W] + (lum[p + W - 1] - lum[p - W - 1] + lum[p + W + 1] - lum[p - W + 1]) * .5; e = Math.hypot(gx, gy); }
        const grain = ((x * 7 + y * 13) % 5) - 2;
        if (e > 70) { r = 27; gg = 27; b = 27; } else { r += grain; gg += grain; b += grain; }
        q[i] = r; q[i + 1] = gg; q[i + 2] = b; q[i + 3] = 255;
      }
      ox.putImageData(out, 0, 0); return o;
    }
    return { frame, W, H };
  }
  g.CollageCam = { create, W, H };
})(window);
