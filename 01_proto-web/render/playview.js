// 同框場景（大螢幕與兩支手機共用）：場景＋兩個化身（兩人之間不畫連接線）＋遞東西＋邊緣光。輸入是一個純資料物件 v，兩端畫出來一樣。
// v = {city,visitor,tint,x,lx,wv,wl,phv,phl,rv,rl,item:{x,y}|null,itemImg,handed,prox,t,clips,cos,prop,fx}
(function (g) {
  // 站位（有分層資料時）：遊戲的 x（0..1600）沿著可站的人行道從近端走到遠端；人高依公式 c*(腳底y－地平線y) 縮放。沒有分層就用原本的平面站位。
  const OY = -300, IH = 1200, K = 1600 / 1920; // 1920×1440 的分層圖填滿 1600 寬、貼底取景
  const NEAR = [.925, .9], FAR = [.935, .62];
  const lay = city => Scene.LAY && Scene.LAY[city];
  function pos(city, gx, sc, side) {
    const L = lay(city); if (!L) return { x: gx, foot: Scene.FEET, s: sc || 300, y: Scene.feetCy(sc || 300) };
    const t = Math.max(0, Math.min(1, gx / 1600)), nx = NEAR[0] + (FAR[0] - NEAR[0]) * t, ny = NEAR[1] + (FAR[1] - NEAR[1]) * t, h = L.g.c * (ny - L.g.horizon_y_norm) * IH;
    const s = h / .9, foot = ny * IH + OY; return { x: (nx + (side || 0) * .035) * 1600, foot, s, y: foot - .32 * s, h, near: ny >= .77 };
  }
  // 手指點在畫面上的位置 → 遊戲的 x（找最近的站位）
  function gx(city, wx, wy, ground, side) {
    if (!lay(city)) return wx; let best = 0, bd = 1e9;
    for (let x = 0; x <= 1600; x += 20) { const p = pos(city, x, 0, side), d = Math.hypot(wx - p.x, wy - (ground ? p.foot : p.foot - p.h * .5)); if (d < bd) { bd = d; best = x; } }
    return best;
  }
  const hit = (city, g, wx, wy, side) => { const L = lay(city); if (!L) return false; const p = pos(city, g, 0, side); return Math.abs(wx - p.x) < p.h * .35 && wy > p.foot - p.h * 1.05 && wy < p.foot + 20; };
  function shadow(ctx, p) { // 腳底接觸陰影：寬 0.55×人高、高 0.10×人高、黑 35%、模糊 6px；再疊一層更小更深
    const w = .55 * p.h, h = .10 * p.h; ctx.save();
    ctx.filter = 'blur(6px)'; ctx.fillStyle = 'rgba(0,0,0,.35)'; ctx.beginPath(); ctx.ellipse(p.x, p.foot, w / 2, h / 2, 0, 0, 7); ctx.fill();
    ctx.filter = 'blur(2px)'; ctx.fillStyle = 'rgba(0,0,0,.5)'; ctx.beginPath(); ctx.ellipse(p.x, p.foot, w / 4, h / 4, 0, 0, 7); ctx.fill(); ctx.restore();
  }
  function who(ctx, v, isV) {
    const gxp = isV ? v.x : v.lx, other = isV ? v.lx : v.x, walking = isV ? v.wv : v.wl, ph = isV ? v.phv : v.phl, reach = isV ? v.rv : v.rl, d = Math.abs(other - gxp), P = pos(v.city, gxp, v.sc || 300, isV ? -1 : 1), SC = P.s, x = P.x;
    let face = isV ? 1 : -1; if (d < 650) face = other >= gxp ? 1 : -1; // 靠近時人偶轉向對方
    let pose = walking ? Doll.walkPose(ph, 1) : Skel.at(v.clips.wait, v.t);
    if (!walking && !reach && (isV ? v.sv : v.sl)) pose = Doll.sitPose(); // F5：久沒動作，人偶坐下，一動就站起來
    if (reach) pose = Object.assign({}, pose, { elR: [.2, -.3], wrR: [.4, -.33] });
    let r; const cfg = v.cos[isV ? v.visitor : v.city], draw = () => { r = Doll.draw(ctx, { cx: x, cy: P.y, s: SC }, pose, cfg, null, { prop: isV ? (v.prop || 0) : 0 }); };
    if (lay(v.city)) shadow(ctx, P);
    if (face < 0) { ctx.save(); ctx.translate(x, 0); ctx.scale(-1, 1); ctx.translate(-x, 0); draw(); ctx.restore(); r = Object.assign({}, r, { wrR: [2 * x - r.wrR[0], r.wrR[1]] }); } else draw();
    return r.wrR;
  }
  function draw(ctx, v) {
    ctx.drawImage(Scene.bg(v.city, v.tint), 0, 0);
    const L = lay(v.city); let hl, hv;
    if (L) { // 遠的先畫；每個人偶畫完接著蓋上對應的遮擋層（比腳底更近的東西，例如車、欄杆）
      const items = [['l', pos(v.city, v.lx, 0, 1)], ['v', pos(v.city, v.x, 0, -1)]].sort((a, b) => a[1].foot - b[1].foot);
      items.forEach(([k, p], i) => { const w = who(ctx, v, k === 'v'); if (k === 'v') hv = w; else hl = w; const nxt = items[i + 1], occ = p.near ? 'near' : 'far'; if (!nxt || (nxt[1].near ? 'near' : 'far') !== occ) ctx.drawImage(L.occ[occ], 0, OY, 1600, IH); });
    } else { hl = who(ctx, v, false); hv = who(ctx, v, true); }
    if (v.itemImg) { if (v.handed) ctx.drawImage(v.itemImg, hv[0] - 5, hv[1] - 70, 90, 90); else if (v.item) ctx.drawImage(v.itemImg, v.item.x - 50, v.item.y - 50, 100, 100); else if (v.rl) ctx.drawImage(v.itemImg, hl[0] - 60, hl[1] - 60, 90, 90); }
    Scene.near(ctx, v.city); if (v.tint === '半夜') { ctx.fillStyle = 'rgba(20,10,70,.5)'; ctx.fillRect(0, 0, 1600, 900); } else Scene.tint(ctx, v.tint);
    if (v.fx !== false) EdgeGlow.glow(ctx, 1600, 900, v.prox || 0);
    return { hv, hl };
  }
  g.PlayView = { draw, pos, gx, hit, layered: lay };
})(window);
