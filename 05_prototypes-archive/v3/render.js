const BONES = [['neck','shL'],['neck','shR'],['shL','elL'],['elL','wrL'],['shR','elR'],['elR','wrR'],['neck','head'],['shL','hipL'],['shR','hipR'],['hipL','hipR'],['hipL','knL'],['knL','anL'],['hipR','knR'],['knR','anR']];
function P(ctx, c, p) { return [c.cx + p[0] * c.s, c.cy + p[1] * c.s]; }
function line(ctx, c, a, b, w, col) { const A = P(ctx, c, a), B = P(ctx, c, b); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.stroke(); }
function dot(ctx, c, p, r, fill, stroke) { const A = P(ctx, c, p); ctx.beginPath(); ctx.arc(A[0], A[1], r, 0, TAU); ctx.fillStyle = fill; ctx.fill(); if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = 3; ctx.stroke(); } }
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
// 軌跡風格：需要時間序列
function drawTrail(ctx, c, f, t, span) {
  ctx.fillStyle = '#0a0a0f'; ctx.fillRect(c.x, c.y, c.w, c.h);
  const cols = { wrL: '#4de1ff', wrR: '#ff6ad5', anL: '#ffd84d', anR: '#7dff6a', head: '#ffffff' };
  const N = 48;
  Object.keys(cols).forEach(k => { for (let i = 0; i < N; i++) { const tt = t - span * (1 - i / N), tt2 = t - span * (1 - (i + 1) / N); const p = f(tt)[k], q = f(tt2)[k]; ctx.globalAlpha = Math.pow(i / N, 1.6); line(ctx, c, p, q, (k === 'head' ? 6 : 22) * c.s / 300 * (0.3 + i / N), cols[k]); } });
  ctx.globalAlpha = 0.35; const j = f(t); BONES.forEach(([x, y]) => line(ctx, c, j[x], j[y], 3, '#8a8fa0')); dot(ctx, c, j.head, 0.07 * c.s, 'rgba(0,0,0,0)', '#8a8fa0'); ctx.globalAlpha = 1;
}
