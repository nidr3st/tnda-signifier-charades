// 遊戲規則 v7（大螢幕為權威）：兩城同時對稱作答。每格兩步：①我自己會怎麼做 ②我猜對岸怎麼做。
// 高雄側＝真人手機（及模擬觀眾）；阿姆斯特丹側＝預錄示範資料（rounds.json 的 ams）。
// 揭曉：兩邊各有「真相層」（自己選的）與「想像層」（對岸猜的），最高票各自留下；兩邊都一致＝對上，否則落差。
// 題庫是樹：每格 next_on_match / next_on_gap；一局固定走 4 格；後續題的前提文字用剛揭曉的真相（{a}=阿姆斯特丹真相、{k}=高雄真相）。
(function (g) {
  const STEP_SEC = 10, PASTE_SEC = 16, LETTERS = ['A', 'B', 'C', 'D'], TOTAL = 4;
  const argmax = a => a.indexOf(Math.max(...a));
  const pct = t => { const n = t.reduce((a, b) => a + b, 0) || 1; return t.map(x => Math.round(x / n * 100)); };
  const INTRO = { title: '兩城同時蓋一天', text: '高雄和阿姆斯特丹同時作答：先選自己會怎麼做，再猜對岸。每個人的選擇都變成貼紙，飛到板子上堆疊', phone: '兩城同時作答：先選你自己會怎麼做，再猜對岸' };
  const FIN = { title: '尾聲　雙城海報', text: '四格蓋完了。每個人貼一張貼紙到雙城海報', phone: '選一張貼紙，貼到雙城海報' };
  const Game = {
    STEP_SEC, PASTE_SEC, LETTERS, TOTAL, INTRO, FIN,
    create() { return { phase: 'lobby', node: null, nid: null, round: 0, players: {}, options: [], votes1: {}, votes2: {}, slots: [], step: 0, rev: null }; },
    join(s, id, name) { if (!s.players[id]) s.players[id] = { name: name || '觀眾' + (Object.keys(s.players).length + 1), hit: 0, tot: 0, sticker: -1 }; else if (name) s.players[id].name = name; },
    premise(s, node) { const p = s.slots[s.slots.length - 1]; return !node.premise ? '' : p ? node.premise.replace('{a}', p.truth.ams).replace('{k}', p.truth.khh) : node.premise; },
    begin(s, nid, tree, now) { const n = tree[nid]; s.nid = nid; s.node = n; s.round = s.slots.length + 1; s.options = n.options.map(o => o[1]); s.votes1 = {}; s.votes2 = {}; s.rev = null; s.premiseText = Game.premise(s, n); s.phase = 'step'; s.step = 1; s.startedAt = now; s.endsAt = now + STEP_SEC * 1000; },
    beginPaste(s, now) { s.phase = 'paste'; s.startedAt = now; s.endsAt = now + PASTE_SEC * 1000; },
    vote(s, id, c, now) {
      if (s.phase === 'paste') { if (!s.players[id] || !(c >= 0 && c < 6)) return false; s.players[id].sticker = c; return true; }
      if (s.phase !== 'step' || !s.players[id]) return false; const V = s.step === 1 ? s.votes1 : s.votes2;
      if (V[id] != null || !(c >= 0 && c < 4)) return false; V[id] = c; return true;
    },
    voted(s) { return Object.keys(s.step === 1 ? s.votes1 : s.votes2).length; },
    allVoted(s) { const n = Object.keys(s.players).length; return n > 0 && s.phase === 'step' && Game.voted(s) >= n; },
    advance(s, now) { if (s.phase !== 'step') return; if (s.step === 1) { s.step = 2; s.startedAt = now; s.endsAt = now + STEP_SEC * 1000; } else Game.reveal(s, now); },
    reveal(s, now) {
      const n = s.node, k1 = [0, 0, 0, 0], k2 = [0, 0, 0, 0]; Object.values(s.votes1).forEach(c => k1[c]++); Object.values(s.votes2).forEach(c => k2[c]++);
      const a1 = n.ams.self, a2 = n.ams.guess, L = s.options;
      const truth = { khh: argmax(k1), ams: argmax(a1) }, imag = { khh: argmax(a2) /* 阿姆斯特丹想像的高雄 */, ams: argmax(k2) /* 高雄想像的阿姆斯特丹 */ };
      const khhMatch = truth.khh === imag.khh, amsMatch = truth.ams === imag.ams, match = khhMatch && amsMatch;
      for (const id in s.votes2) { s.players[id].tot++; if (s.votes2[id] === truth.ams) s.players[id].hit++; } // 猜準＝猜中阿姆斯特丹真相
      const nextId = match ? n.next_on_match : n.next_on_gap;
      s.rev = { counts: { khh: { self: k1, guess: k2 }, ams: { self: a1.slice(), guess: a2.slice() } }, pct: { khhTruth: pct(k1), amsTruth: pct(a1), khhImag: pct(a2), amsImag: pct(k2) }, truth, imag, khhMatch, amsMatch, match, nextId, lines: n.lines };
      s.slots.push({ id: s.nid, title: n.title, truth: { khh: L[truth.khh], ams: L[truth.ams] }, imag: { khh: L[imag.khh], ams: L[imag.ams] }, khhMatch, amsMatch, match });
      s.phase = 'reveal';
    },
    stickerCounts(s) { const c = [0, 0, 0, 0, 0, 0]; Object.values(s.players).forEach(p => { if (p.sticker >= 0) c[p.sticker]++; }); return c; },
  };
  g.Game = Game;
})(window);
