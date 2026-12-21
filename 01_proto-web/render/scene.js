// 場景與精靈（全部程式畫的拼貼貼紙）。依賴 collage_kit.js（sticker torn circ rng PT skyline CL）與 doll.js。
(function (g) {
  const W = 1600, H = 900, FEET = 815, GOALX = { ams: 1180, khh: 1330 };
  const BGC = {}, IMG = { sc: {}, stk: {}, ic: {} }, VEH = 880;
  const img = src => new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = () => rej(new Error('載入失敗 ' + src)); i.src = src; });
  async function load(root) { // 造型庫的場景三層、貼紙、事件圖示
    const jobs = [];
    ['ams', 'khh'].forEach(c => ['far', 'mid', 'near'].forEach(l => jobs.push(img(`${root}/scenes/${c}_morning_${l}.png`).then(i => IMG.sc[c + l] = i))));
    ['umbrella', 'wind', 'crowd', 'dragon', 'tulip', 'coffee'].forEach(k => jobs.push(img(`${root}/stickers/${k}.png`).then(i => IMG.stk[k] = i)));
    ['rain', 'tram', 'bikerush', 'market', 'bridgeup', 'scooter', 'queue', 'sun', 'redlight'].forEach(k => jobs.push(img(`${root}/icons/events/${k}.png`).then(i => IMG.ic[k] = i)));
    if (!/[?&]bg=paper\b/.test(location.search)) ['ams', 'khh'].forEach(c => jobs.push(img(`${root}/../backgrounds/${c}.webp`).then(i => PHOTO[c] = i).catch(() => {}))); // 照片背景（失敗就用原本的紙雕場景）
    if (!/[?&]bg=paper\b/.test(location.search)) jobs.push(loadLayers('ams', `${root}/../backgrounds/layers`).catch(() => {}));
    await Promise.all(jobs);
  }
  // 分層站位（阿姆斯特丹）：背景→腳底陰影→人偶→遮擋層；任何一張載入失敗就退回原本的照片背景
  const LAY = {};
  async function loadLayers(c, dir) {
    const [back, near, far, gj] = await Promise.all([img(`${dir}/${c}2_back.webp`), img(`${dir}/${c}2_occ_near.webp`), img(`${dir}/${c}2_occ_far.webp`), fetch(`${dir}/${c}2_ground.json`).then(r => r.json())]);
    LAY[c] = { back, occ: { near, far }, g: gj };
  }
  // 照片背景：授權清楚的照片（經重建與打光改作），一律標「示意」；高雄為 CC BY 2.0，必須顯示作者與授權
  const PHOTO = {}, CREDIT = { ams: '示意｜照片：Fons Heijnsbroek（CC0），經重建與打光改作', khh: '示意｜照片：xiquinhosilva｜CC BY 2.0｜經重建與打光改作' };
  function photoBg(city) {
    const im = (LAY[city] && LAY[city].back) || PHOTO[city], cv = document.createElement('canvas'); cv.width = W; cv.height = H; const ctx = cv.getContext('2d');
    const k = Math.max(W / im.width, H / im.height), w = im.width * k, h = im.height * k; ctx.drawImage(im, (W - w) / 2, -(h - H) * (LAY[city] ? 1 : .8), w, h); // 填滿並偏下取景（人物站在下方）
    ctx.textAlign = 'left'; ctx.font = '18px "Noto Sans TC","WenQuanYi Zen Hei",sans-serif'; ctx.textBaseline = 'middle'; const t = CREDIT[city], tw = ctx.measureText(t).width;
    ctx.fillStyle = 'rgba(14,12,22,.62)'; ctx.fillRect(16, 100, tw + 20, 30); ctx.fillStyle = '#fff'; ctx.fillText(t, 26, 115);
    return cv;
  }
  const TINT = { '早上': null, '中午': 'rgba(255,255,200,.10)', '晚上': 'rgba(60,30,110,.30)' };
  function bg(city, tod) { // 遠＋中景合成（人物在其後）；近景另畫在人物前
    const k = city; if (BGC[k]) return BGC[k];
    if (PHOTO[city] || LAY[city]) return BGC[k] = photoBg(city);
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const ctx = cv.getContext('2d'); ctx.drawImage(IMG.sc[city + 'far'], 0, 0, W, H); ctx.drawImage(IMG.sc[city + 'mid'], 0, 0, W, H); return BGC[k] = cv;
  }
  function near(ctx, city) { if (PHOTO[city] || LAY[city]) return; ctx.drawImage(IMG.sc[city + 'near'], 0, 0, W, H); }
  function tint(ctx, tod) { if (TINT[tod]) { ctx.fillStyle = TINT[tod]; ctx.fillRect(0, 0, W, H); } }
  const feetCy = s => FEET - .32 * s; // 骨架髖位置：腳著地
  function R(ctx, x, y, w, h, fill, seed = 1, bd = 4) { sticker(ctx, torn([[x - w / 2, y - h / 2], [x + w / 2, y - h / 2], [x + w / 2, y + h / 2], [x - w / 2, y + h / 2]], rng(seed), 1.5, 10), fill, { border: bd }); }
  function circle(ctx, x, y, r, fill, bd = 4) { sticker(ctx, torn(circ(x, y, r, 18), rng(3), 1.2, 8), fill, { border: bd }); }
  function tram(ctx, x, alpha = 1) {
    ctx.save(); ctx.globalAlpha = alpha; const y = 800;
    R(ctx, x, y, 420, 150, '#2f5fa8', 3); R(ctx, x, y + 38, 420, 26, '#fff', 4, 2);
    for (let i = 0; i < 5; i++) R(ctx, x - 160 + i * 80, y - 14, 56, 54, '#cfe6f5', 5 + i, 3);
    ctx.strokeStyle = '#1b1b1b'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(x - 60, y - 75); ctx.lineTo(x - 20, y - 115); ctx.lineTo(x + 70, y - 115); ctx.stroke();
    circle(ctx, x - 140, y + 78, 24, '#222'); circle(ctx, x + 140, y + 78, 24, '#222'); ctx.restore();
  }
  function wheel(ctx, x, y, r) { ctx.strokeStyle = '#1b1b1b'; ctx.lineWidth = 7; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.stroke(); }
  function rider(ctx, E, x, kind, t, seed) { // kind: bike|moto
    const s = kind === 'bike' ? 170 : 190, cy = VEH - (kind === 'bike' ? 80 : 90), cfg = { city: E.city, head: 1 + seed % 5, hat: kind === 'bike' ? 3 : 2, torso: 1 + seed % 5, arm: 1 + seed % 4, leg: 1 + seed % 4, hand: 1, foot: 1 + seed % 4 };
    ctx.save(); wheel(ctx, x - 62, VEH - 28, 28); wheel(ctx, x + 62, VEH - 28, 28);
    ctx.strokeStyle = kind === 'bike' ? '#d62828' : '#444'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(x - 62, VEH - 28); ctx.lineTo(x - 5, VEH - 78); ctx.lineTo(x + 62, VEH - 28); ctx.moveTo(x - 5, VEH - 78); ctx.lineTo(x + 40, VEH - 90); ctx.stroke();
    if (kind === 'moto') R(ctx, x, VEH - 58, 120, 40, '#e8742a', seed, 4);
    Doll.draw(ctx, { cx: x, cy: cy - 22, s }, Skel.at(E.clips[kind], t), cfg, E.parts, {}); ctx.restore();
  }
  function walker(ctx, E, x, t, i, o = {}) { // 路人：走路紙娃娃（造型庫部件，雨天穿黃雨衣款）
    const s = o.s || 230, rain = !!o.coat, cfg = { city: E.city, head: 1 + (i * 2 + 1) % 5, hat: rain ? 4 : 1 + i % 4, torso: rain ? 4 : 1 + (i * 2) % 5, arm: rain ? 4 : 1 + i % 4, leg: 1 + (i + 1) % 4, hand: rain ? 4 : 1, foot: 1 + i % 4 };
    Doll.draw(ctx, { cx: x, cy: (o.feet || FEET) - .32 * s, s }, Doll.walkPose(t * 7 + i, .9), cfg, E.parts, {});
  }
  function stall(ctx, x, a) { ctx.save(); ctx.globalAlpha = a; ctx.translate(0, (1 - a) * 40); sticker(ctx, torn([[x - 90, 640], [x + 90, 640], [x + 110, 690], [x - 110, 690]], rng(x), 2, 10), PT.stripes(ctx, ['#ff3d9a', '#12a595', '#e8742a'][x % 3], '#fff', 12), { border: 4 }); R(ctx, x, 725, 180, 60, '#b98d5e', x + 1, 4); circle(ctx, x - 40, 690, 14, '#d62828', 3); circle(ctx, x + 10, 690, 14, '#ffd23f', 3); circle(ctx, x + 55, 690, 14, '#12a595', 3); ctx.restore(); }
  function bridgeUp(ctx, k) { // 橋面抬起，步道前放下紅白路障桿
    ctx.save(); [[-1, 560], [1, 1040]].forEach(([sd, bx]) => { ctx.save(); ctx.translate(sd < 0 ? 470 : 1130, 590); ctx.rotate(sd * k * -.9); sticker(ctx, torn([[0, -12], [sd * -330, -12], [sd * -330, 14], [0, 14]], rng(8), 1.5, 8), '#8a5a2a', { border: 5 }); ctx.restore(); });
    ctx.save(); ctx.translate(820, 720); ctx.rotate(-(1 - k) * 1.2); sticker(ctx, torn([[0, -10], [260, -10], [260, 10], [0, 10]], rng(4), 1, 8), PT.stripes(ctx, '#d62828', '#fff', 14), { border: 4 }); ctx.restore(); ctx.strokeStyle = '#333'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(820, 780); ctx.lineTo(820, 700); ctx.stroke(); ctx.restore();
  }
  function dragon(ctx, x, y, t) {
    ctx.save(); ctx.translate(x, y + Math.sin(t * 6) * 14); const r = rng(2);
    sticker(ctx, torn([[-60, -10], [-10, -40], [60, -20], [90, 6], [40, 30], [-30, 28]], r, 2, 10), '#3ebd6b', { border: 5 });
    sticker(ctx, torn([[-10, -30], [20, -90 + Math.sin(t * 12) * 20], [40, -25]], r, 1, 6), '#ffd23f', { border: 4 });
    sticker(ctx, torn([[-60, 0], [-130, 10 + Math.sin(t * 8) * 20], [-60, 20]], r, 1, 6), '#3ebd6b', { border: 4 });
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(70, -4, 9, 0, 7); ctx.fill(); ctx.fillStyle = '#000'; ctx.beginPath(); ctx.arc(72, -4, 4, 0, 7); ctx.fill(); ctx.restore();
  }
  function tulip(ctx, x, h) { ctx.save(); ctx.strokeStyle = '#2a8a3a'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(x, 800); ctx.lineTo(x, 800 - h); ctx.stroke(); sticker(ctx, torn([[x - 22, 800 - h], [x - 18, 800 - h - 36], [x, 800 - h - 22], [x + 18, 800 - h - 36], [x + 22, 800 - h]], rng(x), 1, 6), ['#d62828', '#ffd23f', '#ff3d9a'][x % 3], { border: 4 }); ctx.restore(); }
  function cup(ctx, x, y, s = 1) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); sticker(ctx, torn([[-24, -50], [24, -50], [18, 10], [-18, 10]], rng(4), 1, 6), '#fff', { border: 4 }); ctx.fillStyle = '#6b3a1d'; ctx.fillRect(-20, -42, 40, 10); ctx.fillStyle = '#d62828'; ctx.fillRect(-22, -22, 44, 12); ctx.restore(); }
  function tea(ctx, x, y, s = 1) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); sticker(ctx, torn([[-24, -48], [24, -48], [18, 10], [-18, 10]], rng(4), 1, 6), PT.dots(ctx, '#e8c27a', '#fff', 2), { border: 4 }); ctx.fillStyle = '#12c7b5'; ctx.fillRect(-26, -56, 52, 10); ctx.strokeStyle = '#d62828'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(4, -56); ctx.lineTo(14, -84); ctx.stroke(); ctx.restore(); }
  function steam(ctx, x, y, t) { ctx.save(); ctx.strokeStyle = 'rgba(255,255,255,.8)'; ctx.lineWidth = 5; ctx.lineCap = 'round'; [-10, 6].forEach((dx, i) => { ctx.beginPath(); ctx.moveTo(x + dx, y); ctx.bezierCurveTo(x + dx + 10 * Math.sin(t * 4 + i), y - 14, x + dx - 10, y - 28, x + dx + 6 * Math.sin(t * 5), y - 44); ctx.stroke(); }); ctx.restore(); }
  function wind(ctx, t, a) { ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = '#fff'; ctx.lineWidth = 8; ctx.lineCap = 'round'; for (let i = 0; i < 9; i++) { const y = 200 + i * 64, x = ((t * 1600 * .9 + i * 260) % 2000) - 200; ctx.beginPath(); ctx.moveTo(x, y); ctx.bezierCurveTo(x + 80, y - 20, x + 160, y + 20, x + 240, y); ctx.stroke(); } ctx.restore(); }
  function sunS(ctx, a, t) { ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = 'rgba(255,240,150,.28)'; ctx.fillRect(0, 0, W, H); circle(ctx, 1380, 150, 90, '#ffd23f', 5); ctx.strokeStyle = '#ff8a3d'; ctx.lineWidth = 9; for (let i = 0; i < 14; i++) { const an = i * .449 + t * .6; ctx.beginPath(); ctx.moveTo(1380 + Math.cos(an) * 115, 150 + Math.sin(an) * 115); ctx.lineTo(1380 + Math.cos(an) * 160, 150 + Math.sin(an) * 160); ctx.stroke(); } ctx.restore(); }
  function rain(ctx, t, a) { ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = 'rgba(40,60,100,.28)'; ctx.fillRect(0, 0, W, H); ctx.strokeStyle = 'rgba(210,230,255,.85)'; ctx.lineWidth = 3; const r = rng(5); for (let i = 0; i < 150; i++) { const x = r() * W, sp = 900 + r() * 500, y = (r() * H + t * sp) % H; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 10, y + 36); ctx.stroke(); } ctx.fillStyle = 'rgba(150,190,230,.55)'; for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.ellipse(250 + i * 260, 805 + (i % 2) * 10, 70, 10, 0, 0, 7); ctx.fill(); } CL.cloud && CL.cloud(ctx, 400, 110, 60, rng(3)); CL.cloud && CL.cloud(ctx, 900, 90, 70, rng(4)); ctx.restore(); }
  function redlight(ctx, a) { ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = '#333'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(840, 800); ctx.lineTo(840, 520); ctx.stroke(); R(ctx, 840, 480, 70, 130, '#222', 6, 4); circle(ctx, 840, 450, 24, '#ff2a2a', 3); circle(ctx, 840, 510, 24, '#444', 3); ctx.restore(); }
  function bubble(ctx, x, y, s, col = '#ffe14d', col2 = '#1b1b1b') { ctx.save(); circle(ctx, x, y, 34, col, 4); ctx.fillStyle = col2; ctx.font = '900 44px "Noto Sans TC","WenQuanYi Zen Hei",sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(s, x, y + 3); ctx.restore(); }
  g.Scene = { LAY, W, H, FEET, GOALX, IMG, load, near, tint, bg, feetCy, tram, rider, walker, stall, bridgeUp, dragon, tulip, cup, tea, steam, wind, sunS, rain, redlight, bubble, R, circle };
})(window);
