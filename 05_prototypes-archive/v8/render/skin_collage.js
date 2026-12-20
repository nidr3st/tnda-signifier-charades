// 拼貼皮膚 v5：雙城證物板。依賴 collage_kit.js（kit/drawAvatar/sticker/CL…）。
// 介面：Board.draw(ctx, st)；st = {w,h, phase, city, q, clips, t(秒,動畫), since(秒,自watch開始), answerText, clocks}
// 另註冊 Avatar 皮膚 'collage'（單一化身＋紙張，給 S 鍵比較用）。
(function (g) {
  const VW = 1600, VH = 900, FONT = '"Noto Sans TC","WenQuanYi Zen Hei",sans-serif';
  // 材質記憶：kit() 每次呼叫會重建 pattern，快取後每格才不卡
  const _kit = g.kit, KC = {}; g.kit = (ctx, city) => KC[city] || (KC[city] = _kit(ctx, city));
  let BG = null;
  function bg() {
    if (BG) return BG;
    const cv = document.createElement('canvas'); cv.width = VW; cv.height = VH; const ctx = cv.getContext('2d'), r = rng(7);
    ctx.fillStyle = '#2a2622'; ctx.fillRect(0, 0, VW, VH); ctx.fillStyle = PT.grain(ctx, '#3a342d'); ctx.fillRect(0, 0, VW, VH);
    ctx.fillStyle = PT.dots(ctx, '#14224a', '#1f3a7a', 3); ctx.fillRect(30, 30, 800, 840);
    const seam = []; for (let y = 20; y <= 880; y += 22) seam.push([790 + (r() - .5) * 26, y]);
    sticker(ctx, [[1570, 20], [1570, 880], ...seam.slice().reverse()], PT.grid(ctx, '#efe4c8', 'rgba(120,100,60,.18)'), { border: 0 });
    skyline(ctx, 'khh', 60, 780, 640, r); skyline(ctx, 'ams', 840, 1560, 640, r);
    sticker(ctx, torn([[30, 640], [800, 640], [800, 870], [30, 870]], r, 3, 24), PT.grain(ctx, '#2c2f58'), { border: 0 });
    sticker(ctx, torn([[800, 640], [1570, 640], [1570, 870], [800, 870]], r, 3, 24), PT.grain(ctx, '#d9c9a0'), { border: 0 });
    ctx.fillStyle = '#ff3d9a'; ctx.fillRect(30, 640, 770, 6);
    tape(ctx, 800, 330, 150, 48, -.35); tape(ctx, 800, 760, 150, 48, .3);
    label(ctx, '高雄', 330, 70, 40, '#fff', '#ff3d9a', -.04); label(ctx, '阿姆斯特丹', 1250, 70, 40, '#fff', '#2f5fa8', .03);
    return BG = cv;
  }
  const CX = { khh: 330, ams: 1250 }, CY = 440, S = 400;
  const hand = (c, j, n) => P(c, j[n]);
  // 道具：依手腕位置、方向畫出（全部貼紙風）
  function drawProp(ctx, kind, c, j, r) {
    if (!kind) return;
    const R = hand(c, j, 'wrR'), L = hand(c, j, 'wrL'), Hd = hand(c, j, 'head'), s = c.s;
    const dir = (a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1; return [dx / l, dy / l]; };
    if (kind === 'umb') CL.umbrella(ctx, R[0], R[1] - s * .07, s * .2, r);
    else if (kind === 'hood') { sticker(ctx, torn([[Hd[0] - s * .13, Hd[1] + s * .05], [Hd[0] - s * .12, Hd[1] - s * .09], [Hd[0], Hd[1] - s * .15], [Hd[0] + s * .12, Hd[1] - s * .09], [Hd[0] + s * .13, Hd[1] + s * .05]], r, 2, 12), '#ffd23f'); }
    else if (kind === 'fan') { const a = -1.2; sticker(ctx, torn([[R[0], R[1]], ...[0, 1, 2, 3, 4, 5].map(i => [R[0] + Math.cos(a + i * .22) * s * .2, R[1] + Math.sin(a + i * .22) * s * .2])], r, 1.5, 10), PT.stripes(ctx, '#ff3d9a', '#fff', 7)); }
    else if (kind === 'bowl') { sticker(ctx, torn([[L[0] - s * .09, L[1] - s * .02], [L[0] + s * .09, L[1] - s * .02], [L[0] + s * .06, L[1] + s * .07], [L[0] - s * .06, L[1] + s * .07]], r, 1.5, 10), '#fff', { border: 5, bc: '#2f5fa8' }); ctx.fillStyle = '#fff'; ctx.strokeStyle = '#2f5fa8'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(L[0], L[1] - s * .02, s * .075, Math.PI, 0); ctx.fill(); ctx.stroke(); ctx.strokeStyle = '#6b3a1d'; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(R[0] - 6, R[1] + 10); ctx.lineTo(R[0] + 8, R[1] - s * .14); ctx.moveTo(R[0] + 4, R[1] + 10); ctx.lineTo(R[0] + 16, R[1] - s * .14); ctx.stroke(); }
    else if (kind === 'fork') { ctx.save(); ctx.lineCap = 'round'; const f = (w, col) => { ctx.strokeStyle = col; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(L[0], L[1] + 8); ctx.lineTo(L[0], L[1] - s * .14); for (let k = -1; k <= 1; k++) { ctx.moveTo(L[0] + k * 8, L[1] - s * .14); ctx.lineTo(L[0] + k * 8, L[1] - s * .22); } ctx.moveTo(R[0], R[1] + 8); ctx.lineTo(R[0] + 4, R[1] - s * .22); ctx.stroke(); }; f(13, '#2b2b2b'); f(7, '#e3e7ee'); ctx.restore(); }
    else if (kind === 'paddle') { const d = dir(L, R), n = [-d[1], d[0]], A = [L[0] - d[0] * s * .12, L[1] - d[1] * s * .12], B = [R[0] + d[0] * s * .26, R[1] + d[1] * s * .26]; ctx.save(); ctx.strokeStyle = '#8a5a2a'; ctx.lineWidth = 8; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.stroke(); ctx.restore(); sticker(ctx, torn([[B[0] + n[0] * 14, B[1] + n[1] * 14], [B[0] + d[0] * 46 + n[0] * 12, B[1] + d[1] * 46 + n[1] * 12], [B[0] + d[0] * 46 - n[0] * 12, B[1] + d[1] * 46 - n[1] * 12], [B[0] - n[0] * 14, B[1] - n[1] * 14]], r, 1.5, 10), '#2f5fa8', { border: 4 }); }
    else if (kind === 'cup') { sticker(ctx, torn([[R[0] - s * .05, R[1] - s * .08], [R[0] + s * .05, R[1] - s * .08], [R[0] + s * .035, R[1] + s * .05], [R[0] - s * .035, R[1] + s * .05]], r, 1, 8), '#ffe14d', { border: 4 }); ctx.fillStyle = '#fff'; ctx.fillRect(R[0] - s * .05, R[1] - s * .1, s * .1, s * .02); }
    else if (kind === 'tea') { const m = [(L[0] + R[0]) / 2, (L[1] + R[1]) / 2]; sticker(ctx, torn([[m[0] - s * .05, m[1] - s * .12], [m[0] + s * .05, m[1] - s * .12], [m[0] + s * .04, m[1] + s * .08], [m[0] - s * .04, m[1] + s * .08]], r, 1, 8), PT.dots(ctx, '#e8c27a', '#fff', 2), { border: 4 }); ctx.fillStyle = '#12c7b5'; ctx.fillRect(m[0] - s * .06, m[1] - s * .14, s * .12, s * .025); ctx.strokeStyle = '#d62828'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(m[0] + 4, m[1] - s * .14); ctx.lineTo(m[0] + 14, m[1] - s * .25); ctx.stroke(); }
    else if (kind === 'racket') { const d = dir(hand(c, j, 'elR'), R), cx = R[0] + d[0] * s * .17, cy = R[1] + d[1] * s * .17; ctx.save(); ctx.strokeStyle = '#222'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(R[0], R[1]); ctx.lineTo(cx, cy); ctx.stroke(); ctx.translate(cx + d[0] * s * .1, cy + d[1] * s * .1); ctx.rotate(Math.atan2(d[1], d[0]) + Math.PI / 2); sticker(ctx, torn(circ(0, 0, s * .1, 18).map(p => [p[0] * .7, p[1] * 1.15]), r, 1.2, 10), '#fff7', { border: 5, bc: '#e8742a' }); ctx.restore(); }
  }
  function dashedBody(ctx, c, j) { // 第 1 階段：四肢只有虛線輪廓（還看不出在做什麼）
    ctx.save(); ctx.strokeStyle = 'rgba(246,240,226,.7)'; ctx.lineWidth = 5; ctx.setLineDash([10, 12]); ctx.lineCap = 'round';
    [['shL', 'elL'], ['elL', 'wrL'], ['shR', 'elR'], ['elR', 'wrR'], ['hipL', 'knL'], ['knL', 'anL'], ['hipR', 'knR'], ['knR', 'anR']].forEach(([a, b]) => { const A = P(c, j[a]), B = P(c, j[b]); ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.stroke(); });
    ctx.restore();
  }
  function trail(ctx, c, clip, t) { // 手腕軌跡（虛線黃）
    ctx.save(); ctx.strokeStyle = '#ffe14d'; ctx.lineWidth = 5; ctx.setLineDash([4, 9]); ctx.lineCap = 'round';
    ['wrL', 'wrR'].forEach(n => { ctx.beginPath(); for (let k = 0; k <= 12; k++) { const p = P(c, Skel.at(clip, t - k * .06)[n]); k ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); } ctx.stroke(); });
    ctx.restore();
  }
  function performer(ctx, city, clip, prop, t, stage, seedBase, full, x, sc, y) {
    const c = { cx: x == null ? CX[city] : x, cy: y == null ? CY : y, s: sc == null ? S : sc }, j = Skel.at(clip, t), r = rng(5 + seedBase), seed = city === 'khh' ? 3 : 5;
    if (stage >= 2) { [.36, .18].forEach((d, i) => { drawAvatar(ctx, c, Skel.at(clip, t - d), city, seed, { a: .18 + i * .1, shadow: false, only: ['armL', 'armL2', 'armR', 'armR2', 'legL', 'legL2', 'legR', 'legR2', 'hand'] }); }); trail(ctx, c, clip, t); }
    if (stage >= 2 || full) drawAvatar(ctx, c, j, city, seed); else { dashedBody(ctx, c, j); drawAvatar(ctx, c, j, city, seed, { only: ['head', 'torso'] }); }
    if (stage >= 3 || full) drawProp(ctx, prop, c, j, r);
  }
  function qmark(ctx, city, t, text) {
    const x = CX[city], y = CY - 20, r = rng(9); ctx.save(); ctx.translate(x, y + Math.sin(t * 2) * 6);
    sticker(ctx, torn(circ(0, 0, 130, 26), r, 3, 16), PT.grain(ctx, '#f6f0e2')); ctx.fillStyle = '#d62828'; ctx.font = '900 190px ' + FONT; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('?', 0, 10); ctx.restore();
    if (text) label(ctx, text, x, y + 190, 30, '#1b1b1b', PAPER, .02);
  }
  // 環境貼紙（依題目，不再一律下雨雲）：雨雲／太陽／水波
  function envSticker(ctx, id, city, r) {
    const x = city === 'khh' ? 130 : 1470, y = 215;
    if (id === 'Q03') CL.cloud(ctx, x, y - 20, 46, r);
    else if (id === 'Q01' && city === 'khh') { sticker(ctx, torn(circ(x, y, 52, 22), r, 2, 12), '#ffd23f'); ctx.strokeStyle = '#ff8a3d'; ctx.lineWidth = 6; for (let i = 0; i < 12; i++) { const a = i * .5236; ctx.beginPath(); ctx.moveTo(x + Math.cos(a) * 66, y + Math.sin(a) * 66); ctx.lineTo(x + Math.cos(a) * 88, y + Math.sin(a) * 88); ctx.stroke(); } }
    else if (id === 'Q04') { sticker(ctx, torn([[x - 80, y - 26], [x + 80, y - 26], [x + 80, y + 36], [x - 80, y + 36]], r, 2, 14), PT.stripes(ctx, '#2f5fa8', '#9ec3e6', 8)); }
  }
  const OTHER = c => c === 'khh' ? 'ams' : 'khh', NAME = { khh: '高雄', ams: '阿姆斯特丹' };
  const Board = {
    VW, VH,
    // st: {phase,city,q,clips,t,since,clocks}
    draw(ctx, st) {
      const k = ctx.canvas.width / VW; ctx.save(); ctx.scale(k, k);
      ctx.drawImage(bg(), 0, 0);
      const { phase, city, q, clips, t, since } = st, r = rng(21);
      if (!q) { // 等待：兩邊都放待機動作，貼「等待加入」
        const clip = clips[Object.keys(clips)[0]]; if (clip) { performer(ctx, 'khh', clips.hot || clip, 'fan', t, 3, 1, true); performer(ctx, 'ams', clips.cold || clip, null, t, 3, 2, true); }
        label(ctx, '等觀眾掃碼加入…', 800, 800, 40, '#1b1b1b', '#ffe14d', -.02); ctx.restore(); return;
      }
      const reveal = phase === 'reveal', stage = reveal ? 3 : since < 2 ? 1 : since < 5 ? 2 : 3, oc = OTHER(city);
      const clip = clips[q.clips[city]], tt = t % 5;
      performer(ctx, city, clip, q.props && q.props[city], tt, stage, 1, reveal);
      if (q.type === 'A') {
        const oclip = clips[q.clips[oc]];
        if (reveal && oclip) performer(ctx, oc, oclip, q.props && q.props[oc], tt, 3, 2, true); else qmark(ctx, oc, t, '等這一邊的動作…');
      } else if (reveal) qmark(ctx, oc, t, st.oppLabel || (NAME[oc] + '沒有這個日常')); else qmark(ctx, oc, t, st.oppWait || '');
      // 線索貼紙與紅線（第 3 階段才出現；揭曉一律顯示）
      if (stage >= 3 && q.clue) {
        const A = q.clue[city], B = q.clue[oc], xa = CX[city], xb = CX[oc];
        pin(ctx, xa, 700, '#d62828'); CL.ticket(ctx, xa, 760, 300, 100, r, A);
        if (reveal && q.type === 'A' && B) { pin(ctx, xb, 700, '#d62828'); CL.ticket(ctx, xb, 760, 300, 100, r, B); string(ctx, [xa, 700], [xb, 700], 50); }
        envSticker(ctx, q.id, city, r);
      }
      // 時鐘
      [['khh', 110, 790], ['ams', 1490, 790]].forEach(([c, x, y]) => { sticker(ctx, torn(circ(x, y, 62, 22), rng(3), 2, 12), PAPER); ctx.fillStyle = '#1b1b1b'; ctx.font = '700 32px sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(st.clocks[c], x, y); });
      // 階段提示（左下小貼紙）
      ctx.restore();
    },
  };
  Board._k = { bg, performer, qmark, drawProp, CX, CY, S, VW, VH, FONT };
  g.Board = Board;
  // 單一化身皮膚（S 鍵比較用）：紙張底＋拼貼化身
  Avatar.register('collage', { bg: '#efe4c8', draw(ctx, c, j, a) { drawAvatar(ctx, c, j, 'ams', 5); } });
})(window);
