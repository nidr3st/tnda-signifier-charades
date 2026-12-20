// 檢查題庫：node test_bank.js（在此資料夾執行）
const fs = require('fs'), V = require('./draw.js'), D = JSON.parse(fs.readFileSync('content.json', 'utf8'));
let bad = 0; const fail = m => { bad++; console.log('FAIL', m); };
const GEN = ['早上', '中午', '晚上'];            // v8 stage.html 的 pickTitles 只認得這三個時段
const stk = D.stickers.map(s => s.id);
// 1 結構：每個事件的 type 有圖示、每個場景卡片存在且 type 不重複、時段合法
D.scenarios.forEach(s => {
  if (!GEN.includes(s.tod)) fail('tod ' + s.id);
  if (s.cards.length < 3 || s.cards.length > 4) fail('cards ' + s.id);
  const ts = s.cards.map(id => { if (!D.events[id]) fail('no event ' + id); return D.events[id].type; });
  if (new Set(ts).size !== ts.length) fail('dup type ' + s.id);
  if (s.titles.length < 3) fail('titles ' + s.id);
  s.stickerFit.forEach(k => stk.includes(k) || fail('sticker ' + k));
  if (![1, 2, 3, 4, 5, 6].includes(s.prop)) fail('prop ' + s.id);
});
Object.entries(D.events).forEach(([id, e]) => { if (!D.icons[e.type]) fail('icon ' + id); if (!e.label || !e.title || !e.dur) fail('field ' + id); });
// 2 每城每時段都有場景；夜間不出現 sun
['khh', 'ams'].forEach(c => GEN.forEach(t => D.scenarios.filter(s => s.city === c && s.tod === t).length >= 2 || fail('slot ' + c + t)));
D.scenarios.filter(s => s.tod === '晚上').forEach(s => s.cards.forEach(id => D.events[id].type === 'sun' && fail('sun at night ' + id)));
// 3 抽 2000 天
const cnt = {}, tcnt = {}, cityPat = {}; let relaxed = 0;
for (let i = 0; i < 2000; i++) {
  const r = V.draw(D, { seed: i }); const ids = r.flatMap(x => x.cards);
  if (r.length !== 3) fail('len'); if (r.some((x, k) => x.tod !== GEN[k])) fail('order');
  if (r.some((x, k) => k && x.city === r[k - 1].city)) fail('alternate'); if (r.some(x => x.visitor === x.city)) fail('visitor');
  if (r.some(x => x.cards.length !== 3)) fail('3 cards');
  const types = {}; ids.forEach(id => { const t = D.events[id].type; types[t] = (types[t] || 0) + 1; tcnt[t] = (tcnt[t] || 0) + 1; });
  if (new Set(ids).size !== 9) fail('dup id'); if (Object.values(types).some(v => v > 2)) relaxed++;
  r.forEach(x => cnt[x.scenario] = (cnt[x.scenario] || 0) + 1); const p = r.map(x => x.city).join('>'); cityPat[p] = (cityPat[p] || 0) + 1;
}
console.log('場景出現次數（2000 天×3 回合）', cnt); console.log('城市順序', cityPat); console.log('事件 type 次數', tcnt); console.log('放寬（同 type 出現 3 次以上）的天數', relaxed);
// 4 標題
const t = V.titles(D, D.rounds[0], [D.rounds[0].cards[0]], ['dragon']); console.log('標題範例', t); if (t.length !== 3) fail('titles');
console.log(bad ? '有 ' + bad + ' 項失敗' : '全部通過');
process.exit(bad ? 1 : 0);
