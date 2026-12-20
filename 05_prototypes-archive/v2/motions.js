// 簡化骨架（14 個點）與 5 種示範動作。座標單位：身高約 1，y 向下，原點在髖部中心。
const D = (a, l) => [Math.sin(a * Math.PI / 180) * l, Math.cos(a * Math.PI / 180) * l]; // a=0 向下，90 向右，180 向上
const add = (p, v) => [p[0] + v[0], p[1] + v[1]];
function body(o) {
  // o: lean(度), bob, head:[dx], arms:{L:[a1,a2],R:[a1,a2]}, legs:{L:[a1,a2,lift],R:[...]}
  const H = [o.dx || 0, o.bob || 0];
  const up = D(180 + (o.lean || 0), 0.30);
  const neck = add(H, up);
  const perp = D(90 + (o.lean || 0), 1);
  const sh = (s) => add(neck, [perp[0] * 0.12 * s, perp[1] * 0.12 * s]);
  const hip = (s) => add(H, [0.07 * s, 0]);
  const head = add(neck, [ (o.headx || 0), -0.12]);
  const arm = (s, ang) => { const a = sh(s); const e = add(a, D(ang[0], 0.17)); const w = add(e, D(ang[1], 0.16)); return [a, e, w]; };
  const leg = (s, g) => { const h = hip(s); const lf = g[2] || 0; const k = add(h, D(g[0], 0.22 * (1 - 0.35 * lf))); const n = add(k, D(g[1], 0.22 * (1 - 0.25 * lf))); return [h, k, n]; };
  const L = arm(-1, o.arms.L), R = arm(1, o.arms.R), lL = leg(-1, o.legs.L), lR = leg(1, o.legs.R);
  return { head, neck, shL: L[0], elL: L[1], wrL: L[2], shR: R[0], elR: R[1], wrR: R[2], hipL: lL[0], knL: lL[1], anL: lL[2], hipR: lR[0], knR: lR[1], anR: lR[2] };
}
const S = Math.sin, TAU = Math.PI * 2;
const MOTIONS = {
  moto: { name: '騎機車', f: t => { const w = TAU * t / 1.6; return body({ lean: 5 * S(w), bob: 0.006 * S(w * 6), arms: { L: [-62, -100 + 6 * S(w * 4)], R: [62, 100 - 6 * S(w * 4)] }, legs: { L: [-22, -4, 0.2], R: [22, 4, 0.2] } }); } },
  bike: { name: '騎單車', f: t => { const w = TAU * t / 1.2; const a = (S(w) + 1) / 2, b = (S(w + Math.PI) + 1) / 2; return body({ bob: 0.012 * S(w * 2), arms: { L: [-34, -12], R: [34, 12] }, legs: { L: [-8 - 14 * a, -2 + 12 * a, a * 1.7], R: [8 + 14 * b, 2 - 12 * b, b * 1.7] } }); } },
  buy: { name: '買早餐', f: t => { const w = TAU * t / 2.0; return body({ lean: 6 + 5 * S(w), arms: { L: [-25, -165], R: [100 + 12 * S(w), 128 + 18 * S(w)] }, legs: { L: [-6, -2], R: [6, 2] } }); } },
  umb: { name: '撐傘走路', f: t => { const w = TAU * t / 1.4; return body({ lean: 4 * S(w), bob: 0.01 * Math.abs(S(w)), arms: { L: [-10 + 6 * S(w), -6], R: [150, 172] }, legs: { L: [-3, 0, Math.max(0, S(w))], R: [3, 0, Math.max(0, -S(w))] } }); } },
  wait: { name: '等紅綠燈', f: t => { const w = TAU * t / 3.0; return body({ headx: 0.035 * S(w), arms: { L: [-6, -3], R: [18, 150] }, legs: { L: [-4, 0, 0], R: [4, 0, Math.max(0, S(w * 2)) * 0.5] } }); } },
};
