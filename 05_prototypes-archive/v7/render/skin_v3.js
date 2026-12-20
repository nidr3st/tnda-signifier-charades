// 皮膚：沿用 v3 的程式繪製化身（骨架／高雄／阿姆斯特丹）。拼貼美術完成後，另寫 skin_collage.js 呼叫 Avatar.register('collage', {bg, draw(ctx,c,j,a)}) 即可。
(function(){ const { TAU, BONES, P, line, dot } = Avatar.util;
const STYLES = {
  stick: { bg: '#15171c', draw(ctx, c, j, a) { ctx.globalAlpha = a; BONES.forEach(([x, y]) => line(ctx, c, j[x], j[y], 3, '#e8e8e8')); Object.values(j).forEach(p => dot(ctx, c, p, 4, '#fff')); dot(ctx, c, j.head, 14, 'rgba(0,0,0,0)', '#e8e8e8'); ctx.globalAlpha = 1; } },
  khh: { bg: '#0b1030', draw(ctx, c, j, a) {
    ctx.globalAlpha = a; ctx.shadowColor = '#ff3d9a'; ctx.shadowBlur = 18 * a;
    const limb = (x, y, w, col) => line(ctx, c, j[x], j[y], w * c.s / 300, col);
    // 軀幹
    ctx.beginPath(); [j.shL, j.shR, j.hipR, j.hipL].forEach((p, i) => { const q = P(ctx, c, p); i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); }); ctx.closePath(); ctx.fillStyle = '#12c7b5'; ctx.fill();
    limb('shL','elL',22,'#ff3d9a'); limb('elL','wrL',20,'#ff3d9a'); limb('shR','elR',22,'#ff3d9a'); limb('elR','wrR',20,'#ff3d9a');
    limb('hipL','knL',26,'#ff8a3d'); limb('knL','anL',24,'#ff8a3d'); limb('hipR','knR',26,'#ff8a3d'); limb('hipR','knR',26,'#ff8a3d'); limb('knR','anR',24,'#ff8a3d');
    ctx.shadowBlur = 0;
    dot(ctx, c, j.wrL, 0.034 * c.s, '#fff'); dot(ctx, c, j.wrR, 0.034 * c.s, '#fff');
    dot(ctx, c, j.anL, 0.03 * c.s, '#ffe14d'); dot(ctx, c, j.anR, 0.03 * c.s, '#ffe14d');
    dot(ctx, c, j.head, 0.075 * c.s, '#ffd9b8');
    const h = P(ctx, c, j.head); ctx.beginPath(); ctx.arc(h[0], h[1] - 0.01 * c.s, 0.085 * c.s, Math.PI, 0); ctx.closePath(); ctx.fillStyle = '#ff3d9a'; ctx.fill();
    ctx.fillStyle = '#0b1030'; ctx.fillRect(h[0] - 0.07 * c.s, h[1] - 0.035 * c.s, 0.14 * c.s, 0.03 * c.s); // 面罩
    ctx.globalAlpha = 1; } },
  ams: { bg: '#f3e9d2', draw(ctx, c, j, a) {
    ctx.globalAlpha = a; const O = '#2b2b2b';
    const limb = (x, y, w, col) => { line(ctx, c, j[x], j[y], (w + 6) * c.s / 300, O); line(ctx, c, j[x], j[y], w * c.s / 300, col); };
    ctx.beginPath(); [j.shL, j.shR, j.hipR, j.hipL].forEach((p, i) => { const q = P(ctx, c, p); i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); }); ctx.closePath(); ctx.fillStyle = '#f28c28'; ctx.fill(); ctx.strokeStyle = O; ctx.lineWidth = 4; ctx.stroke();
    limb('hipL','knL',26,'#2f5fa8'); limb('knL','anL',24,'#2f5fa8'); limb('hipR','knR',26,'#2f5fa8'); limb('knR','anR',24,'#2f5fa8');
    limb('shL','elL',22,'#b5412d'); limb('elL','wrL',20,'#b5412d'); limb('shR','elR',22,'#b5412d'); limb('elR','wrR',20,'#b5412d');
    dot(ctx, c, j.wrL, 0.034 * c.s, '#fff', O); dot(ctx, c, j.wrR, 0.034 * c.s, '#fff', O);
    dot(ctx, c, j.anL, 0.03 * c.s, '#7a3b1d', O); dot(ctx, c, j.anR, 0.03 * c.s, '#7a3b1d', O);
    dot(ctx, c, j.head, 0.075 * c.s, '#f7d2b0', O);
    const h = P(ctx, c, j.head); ctx.beginPath(); ctx.arc(h[0], h[1] - 0.01 * c.s, 0.08 * c.s, Math.PI, 0); ctx.closePath(); ctx.fillStyle = '#2f5fa8'; ctx.fill(); ctx.strokeStyle = O; ctx.lineWidth = 3; ctx.stroke();
    const n = P(ctx, c, j.neck); ctx.fillStyle = '#e8c547'; ctx.strokeStyle = O; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(n[0], n[1] + 0.005 * c.s, 0.075 * c.s, 0.028 * c.s, 0, 0, TAU); ctx.fill(); ctx.stroke(); // 圍巾
    ctx.globalAlpha = 1; } },
};
Avatar.register('stick', STYLES.stick); Avatar.register('khh', STYLES.khh); Avatar.register('ams', STYLES.ams);
})();
