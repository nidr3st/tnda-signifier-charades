// 同框場景（大螢幕與兩支手機共用）：場景＋兩個化身＋紙線＋遞東西＋邊緣光。輸入是一個純資料物件 v，兩端畫出來一樣。
// v = {city,visitor,tint,x,lx,wv,wl,phv,phl,rv,rl,item:{x,y}|null,itemImg,handed,prox,t,clips,cos,prop,fx}
(function (g) {
  function who(ctx, v, isV) {
    const x = isV ? v.x : v.lx, other = isV ? v.lx : v.x, walking = isV ? v.wv : v.wl, ph = isV ? v.phv : v.phl, reach = isV ? v.rv : v.rl, d = Math.abs(other - x), SC = v.sc || 300;
    let face = isV ? 1 : -1; if (d < 650) face = other >= x ? 1 : -1; // 靠近時人偶轉向對方
    let pose = walking ? Doll.walkPose(ph, 1) : Skel.at(v.clips.wait, v.t);
    if (!walking && !reach && (isV ? v.sv : v.sl)) pose = Doll.sitPose(); // F5：久沒動作，人偶坐下，一動就站起來
    if (reach) pose = Object.assign({}, pose, { elR: [.2, -.3], wrR: [.4, -.33] });
    let r; const cfg = v.cos[isV ? v.visitor : v.city], draw = () => { r = Doll.draw(ctx, { cx: x, cy: Scene.feetCy(SC), s: SC }, pose, cfg, null, { prop: isV ? (v.prop || 0) : 0 }); };
    if (face < 0) { ctx.save(); ctx.translate(x, 0); ctx.scale(-1, 1); ctx.translate(-x, 0); draw(); ctx.restore(); r = Object.assign({}, r, { wrR: [2 * x - r.wrR[0], r.wrR[1]] }); } else draw();
    return r.wrR;
  }
  function draw(ctx, v) {
    ctx.drawImage(Scene.bg(v.city, v.tint), 0, 0);
    const hl = who(ctx, v, false), hv = who(ctx, v, true);
    if (v.fx !== false) Rope.draw(ctx, hv, hl, v.prox >= 1 ? 1 : v.prox || 0, v.t);
    if (v.itemImg) { if (v.handed) ctx.drawImage(v.itemImg, hv[0] - 5, hv[1] - 70, 90, 90); else if (v.item) ctx.drawImage(v.itemImg, v.item.x - 50, v.item.y - 50, 100, 100); else if (v.rl) ctx.drawImage(v.itemImg, hl[0] - 60, hl[1] - 60, 90, 90); }
    Scene.near(ctx, v.city); if (v.tint === '半夜') { ctx.fillStyle = 'rgba(20,10,70,.5)'; ctx.fillRect(0, 0, 1600, 900); } else Scene.tint(ctx, v.tint);
    if (v.fx !== false) Rope.glow(ctx, 1600, 900, v.prox || 0);
    return { hv, hl };
  }
  g.PlayView = { draw };
})(window);
