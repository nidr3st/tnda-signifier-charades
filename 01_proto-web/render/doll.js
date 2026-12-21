// 紙娃娃形象（分層：頭、身體、雙臂、雙腿＋帽子／配件），由 14 點骨架驅動。
// 造型庫（美術串的 avatar-kit）完成前先用這套程式畫的佔位部件；換素材只需替換 Doll.draw 內各部件。
// 依賴 collage_kit.js 的全域：sticker torn circ rng PT。
(function (g) {
  const OUT = '#1b1b1b', SKIN = '#f3c9a0';
  const HAIR = ['#2b2118', '#5a3a22', '#2b2118'];
  // 程序化走路骨架（單位同 clips：身高≈1，原點在髖）
  function walkPose(ph, amp = 1, o = {}) {
    const a = Math.sin(ph) * .5 * amp, b = -a, L = .16;
    const leg = (hx, ang) => { const kx = hx + Math.sin(ang) * L, ky = Math.cos(ang) * L, bend = Math.max(0, -ang) * 1.2, ax = kx + Math.sin(ang * .3 - bend) * L, ay = ky + Math.cos(ang * .3 - bend) * L; return [[kx, ky], [ax, ay]]; };
    const arm = (sx, ang) => { const ex = sx + Math.sin(ang) * .13, ey = -.3 + Math.cos(ang) * .13, wx = ex + Math.sin(ang * 1.3) * .12, wy = ey + Math.cos(ang * 1.3) * .12; return [[ex, ey], [wx, wy]]; };
    const lL = leg(-.07, a), lR = leg(.07, b), aL = arm(-.12, b * .9), aR = arm(.12, a * .9), lean = o.lean || 0, bob = -Math.abs(Math.sin(ph)) * .012 * amp;
    return { head: [lean, -.42 + bob], neck: [lean * .6, -.3 + bob], shL: [-.12 + lean * .6, -.3 + bob], elL: aL[0], wrL: aL[1], shR: [.12 + lean * .6, -.3 + bob], elR: aR[0], wrR: aR[1], hipL: [-.07, 0], knL: lL[0], anL: lL[1], hipR: [.07, 0], knR: lR[0], anR: lR[1] };
  }
  // F5：坐姿（側面，朝右；髖降低、大腿向前、小腿垂下、雙手放膝上）
  function sitPose() { const h = .13, hx = .04; return { head: [0, -.42 + h], neck: [0, -.3 + h], shL: [-.12, -.3 + h], elL: [-.1, -.15 + h], wrL: [.04, -.04 + h], shR: [.12, -.3 + h], elR: [.14, -.15 + h], wrR: [.2, -.05 + h], hipL: [-.07 + hx, h], knL: [.1 + hx, h - .01], anL: [.1 + hx, .32], hipR: [.07 + hx, h], knR: [.2 + hx, h], anR: [.2 + hx, .32] }; }
  const KIT = { A: null, IM: {}, root: '' };
  const SL = ['head', 'hat', 'torso', 'upperarm', 'forearm', 'hand', 'thigh', 'shin', 'foot'], img = src => new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = () => rej(new Error('載入失敗 ' + src)); i.src = src; });
  const cnt = { head: 5, hat: 4, torso: 5, arm: 4, leg: 4, hand: 4, foot: 4 };
  // 預載兩城全部部件（約 80 張小圖），之後 draw 是同步的，方便逐格錄影與測試
  async function load(root) {
    KIT.root = root; KIT.A = await (await fetch(root + '/anchors.json')).json(); const jobs = [];
    ['khh', 'ams'].forEach(city => { KIT.IM[city] = {}; SL.forEach(sl => { const key = sl === 'upperarm' || sl === 'forearm' ? 'arm' : sl === 'thigh' || sl === 'shin' ? 'leg' : sl, n = cnt[key]; for (let v = 1; v <= n; v++) jobs.push(img(`${root}/parts/${city}/${sl}_${v}.png`).then(im => (KIT.IM[city][sl + '_' + v] = im))); }); });
    KIT.IM.shared = {}; for (let v = 1; v <= 6; v++) jobs.push(img(`${root}/parts/shared/prop_${v}.png`).then(im => (KIT.IM.shared['prop_' + v] = im)));
    await Promise.all(jobs); return KIT.A.variantNames;
  }
  const P = (c, p) => [c.cx + p[0] * c.s, c.cy + p[1] * c.s], mid = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
  function seg(ctx, im, a0, a1, P0, P1) { const dx = P1[0] - P0[0], dy = P1[1] - P0[1], L = Math.hypot(dx, dy) || 1, l0 = Math.hypot(a1[0] - a0[0], a1[1] - a0[1]), s = L / l0, ang = Math.atan2(dy, dx) - Math.atan2(a1[1] - a0[1], a1[0] - a0[0]); ctx.save(); ctx.translate(P0[0], P0[1]); ctx.rotate(ang); ctx.scale(s, s); ctx.translate(-a0[0], -a0[1]); ctx.drawImage(im, 0, 0); ctx.restore(); }
  function pin(ctx, im, a, Pt, ang = 0, sc = 1) { ctx.save(); ctx.translate(Pt[0], Pt[1]); ctx.rotate(ang); ctx.scale(sc, sc); ctx.translate(-a[0], -a[1]); ctx.drawImage(im, 0, 0); ctx.restore(); }
  // c={cx,cy,s}：關節座標 = c + 正規化關節*s；cfg={city,head,hat,torso,arm,leg,hand,foot,prop?}
  function draw(ctx, c, j, cfg, parts, o = {}) {
    const A = KIT.A.slots, city = cfg.city, IM = KIT.IM[city], p = n => P(c, j[n]), U = c.s / 487, a = (s, k) => A[s].anchors[k];
    const part = (sl) => IM[sl + '_' + (cfg[sl === 'upperarm' || sl === 'forearm' ? 'arm' : sl === 'thigh' || sl === 'shin' ? 'leg' : sl] || 1)];
    const J = {}; ['head', 'neck', 'shL', 'elL', 'wrL', 'shR', 'elR', 'wrR', 'hipL', 'knL', 'anL', 'hipR', 'knR', 'anR'].forEach(n => J[n] = p(n));
    ctx.save(); if (o.alpha != null) ctx.globalAlpha = o.alpha;
    ctx.fillStyle = 'rgba(0,0,0,.22)'; const ax = (J.anL[0] + J.anR[0]) / 2, ay = Math.max(J.anL[1], J.anR[1]) + 4; ctx.beginPath(); ctx.ellipse(ax, ay, c.s * .2, c.s * .03, 0, 0, 7); ctx.fill();
    ['R', 'L'].forEach(S => { const hip = J['hip' + S], kn = J['kn' + S], an = J['an' + S]; seg(ctx, part('shin'), a('shin', 'top'), a('shin', 'ankle'), kn, an); seg(ctx, part('thigh'), a('thigh', 'top'), a('thigh', 'knee'), hip, kn); pin(ctx, part('foot'), a('foot', 'ankle'), an, 0, U); });
    seg(ctx, part('torso'), mid(a('torso', 'shoulderL'), a('torso', 'shoulderR')), mid(a('torso', 'hipL'), a('torso', 'hipR')), mid(J.shL, J.shR), mid(J.hipL, J.hipR));
    ['L', 'R'].forEach(S => { seg(ctx, part('upperarm'), a('upperarm', 'top'), a('upperarm', 'bottom'), J['sh' + S], J['el' + S]); seg(ctx, part('forearm'), a('forearm', 'top'), a('forearm', 'wrist'), J['el' + S], J['wr' + S]); const ang = Math.atan2(J['wr' + S][1] - J['el' + S][1], J['wr' + S][0] - J['el' + S][0]) - Math.PI / 2; pin(ctx, part('hand'), a('hand', 'wrist'), J['wr' + S], ang, U); });
    const pr = o.prop != null ? o.prop : cfg.prop; if (pr) pin(ctx, KIT.IM.shared['prop_' + pr], a('prop', 'grip'), J.wrR, 0, U);
    const ha = Math.atan2(J.head[1] - J.neck[1], J.head[0] - J.neck[0]) + Math.PI / 2; pin(ctx, part('head'), a('head', 'center'), J.head, ha, U); pin(ctx, part('hat'), a('hat', 'headCenter'), J.head, ha, U);
    ctx.restore(); return { head: J.head, wrR: J.wrR, wrL: J.wrL, top: J.head[1] - c.s * .12 };
  }
  g.Doll = { walkPose, sitPose, draw, P, load, cnt, get kit() { return KIT; } };
})(window);
