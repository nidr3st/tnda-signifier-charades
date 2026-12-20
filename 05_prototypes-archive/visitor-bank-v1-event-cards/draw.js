// 隨機抽三回合。瀏覽器與 Node 都能用：const rounds = VisitorDraw.draw(D, {seed, startCity, fixedRounds})
// 回傳與 content.json 的 rounds 同格式，可直接 D.rounds = rounds。
(function (root) {
  function mulberry(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  function shuffle(arr, r) { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
  function once(D, r, opt) {
    const R = D.draw, slots = R.slots, n = R.rounds || 3;
    const first = opt.startCity || (r() < .5 ? 'khh' : 'ams');
    const out = [];
    for (let i = 0; i < n; i++) {
      const city = i % 2 === 0 ? first : (first === 'khh' ? 'ams' : 'khh'), tod = slots[i % slots.length];
      const pool = D.scenarios.filter(s => s.city === city && s.tod === tod);
      const sc = pool[Math.floor(r() * pool.length)];
      const cards = shuffle(sc.cards, r).slice(0, R.cardsPerRound);
      out.push({ city, visitor: city === 'khh' ? 'ams' : 'khh', tod, goal: sc.goal, goalLabel: sc.goalLabel, prop: sc.prop, cards, scenario: sc.id });
    }
    return out;
  }
  function ok(D, rounds) {
    const ids = rounds.flatMap(x => x.cards), seen = {};
    if (new Set(ids).size !== ids.length) return false;
    ids.forEach(id => { const t = D.events[id].type; seen[t] = (seen[t] || 0) + 1; });
    return Object.values(seen).every(v => v <= 2);
  }
  function draw(D, opt) {
    opt = opt || {};
    if (opt.fixedRounds) return opt.fixedRounds;
    const r = mulberry(opt.seed == null ? Math.floor(Math.random() * 2 ** 31) : opt.seed);
    let last;
    for (let k = 0; k < 50; k++) { last = once(D, r, opt); if (ok(D, last)) return last; }
    return last; // 放寬：50 次都抽不到就用最後一次
  }
  // 標題備選（取代 stage.html 的 pickTitles 前半）：回傳最多 3 個
  function titles(D, round, usedEventIds, stickerKinds) {
    const sc = D.scenarios.find(s => s.id === round.scenario), out = [];
    (usedEventIds || []).forEach(id => out.push(D.events[id].title));
    const sk = { dragon: '被小龍打斷的行程', wind: '被風吹回頭的路', coffee: '天上掉下一杯咖啡' };
    (stickerKinds || []).forEach(k => { if (sk[k]) out.push(sk[k]); });
    if (sc) sc.titles.forEach(t => out.push(t));
    out.push('慢慢走到那裡');
    return [...new Set(out)].slice(0, 3);
  }
  const api = { draw, titles };
  if (typeof module !== 'undefined') module.exports = api; else root.VisitorDraw = api;
})(typeof window !== 'undefined' ? window : this);
