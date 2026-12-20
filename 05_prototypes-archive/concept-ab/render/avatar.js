// 渲染層：與資料、遊戲流程完全分開。換皮＝新增一個 skin_xxx.js 並呼叫 Avatar.register。
// 介面：Avatar.draw(ctx, skinId, joints, box)  box={x,y,w,h}；joints 為 14 點骨架物件（座標單位：身高≈1，原點在髖部）
(function (g) {
  const TAU = Math.PI * 2;
  const BONES = [['neck','shL'],['neck','shR'],['shL','elL'],['elL','wrL'],['shR','elR'],['elR','wrR'],['neck','head'],['shL','hipL'],['shR','hipR'],['hipL','hipR'],['hipL','knL'],['knL','anL'],['hipR','knR'],['knR','anR']];
  const P = (ctx, c, p) => [c.cx + p[0] * c.s, c.cy + p[1] * c.s];
  function line(ctx, c, a, b, w, col) { const A = P(ctx, c, a), B = P(ctx, c, b); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.stroke(); }
  function dot(ctx, c, p, r, fill, stroke) { const A = P(ctx, c, p); ctx.beginPath(); ctx.arc(A[0], A[1], r, 0, TAU); ctx.fillStyle = fill; ctx.fill(); if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = 3; ctx.stroke(); } }
  const Avatar = {
    skins: {}, util: { TAU, BONES, P, line, dot },
    register(id, skin) { this.skins[id] = skin; },
    list() { return Object.keys(this.skins); },
    draw(ctx, skinId, j, box) {
      const sk = this.skins[skinId] || this.skins.stick;
      const c = { cx: box.x + box.w / 2, cy: box.y + box.h * 0.53, s: box.h * 0.84 };
      ctx.save(); ctx.beginPath(); ctx.rect(box.x, box.y, box.w, box.h); ctx.clip();
      ctx.fillStyle = sk.bg; ctx.fillRect(box.x, box.y, box.w, box.h);
      sk.draw(ctx, c, j, 1);
      ctx.restore();
    },
  };
  g.Avatar = Avatar;
})(window);
