// 遊戲規則 v6（大螢幕為權威）。答案有後果：答對率推進「距離條」、答對的人貼一片到「共同海報」，沒有個人排行。
// 流程：lobby →（每幕開頭 intro 4 秒）→ watch → reveal → … → finale。與畫面、網路都無關。
(function (g) {
  const WATCH_SEC = 12, OPEN_SEC = 2, THRESH = 60, MAXGAIN = 20, LETTERS = ['A', 'B', 'C', 'D'];
  // 8 題腳本（三幕＋尾聲）。題目內容取自 questions.json，這裡只決定順序與玩法。
  const PLAN = [
    { q: 'Q03', act: 1 }, { q: 'Q01', act: 1 }, { q: 'Q07', act: 1 },
    { q: 'Q08', act: 2 }, { q: 'Q06', act: 2 },
    { q: 'Q02', act: 3 }, { q: 'Q04', act: 3 },
    { q: 'Q05', act: 4 },
  ];
  const ACTS = {
    1: { mode: 'guess', title: '第一幕　猜', city: 'ams', text: '阿姆斯特丹的組員演，高雄全場猜', phone: '看大螢幕，猜他在演什麼' },
    2: { mode: 'bet', title: '第二幕　換邊押注', city: 'khh', text: '高雄組員演，阿姆斯特丹來猜', phone: '換邊了！這一幕你要押「對岸猜得中嗎？」' },
    3: { mode: 'pick', title: '第三幕　兩城對演', city: null, text: '同一個動作，兩城各演一次，猜哪邊是高雄', phone: '同一個動作，哪邊是高雄？' },
    4: { mode: 'finale', title: '尾聲　合演', city: null, text: '距離走完，兩個化身相遇，全場跟著一起做', phone: '一起做動作！' },
  };
  function shuffle(a, rnd) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
  const Game = {
    WATCH_SEC, OPEN_SEC, THRESH, LETTERS, PLAN, ACTS,
    create() { return { phase: 'lobby', idx: -1, act: 0, round: 0, players: {}, options: [], answer: -1, votes: {}, dist: 0, distGain: 0, patches: [], mode: '', q: null }; },
    join(s, id, name) { if (!s.players[id]) s.players[id] = { name: name || '觀眾' + (Object.keys(s.players).length + 1), patches: 0 }; else if (name) s.players[id].name = name; },
    nextEntry(s) { return PLAN[s.idx + 1] || null; },
    // 開一題。entry＝PLAN 的一項，q＝questions.json 的題目
    begin(s, entry, q, now, rnd = Math.random) {
      const A = ACTS[entry.act]; s.idx = PLAN.indexOf(entry); s.act = entry.act; s.mode = A.mode; s.q = q; s.round = s.idx + 1; s.tally = null; s.gain = null; s.distGain = 0; s.votes = {};
      if (A.mode === 'finale') { s.phase = 'finale'; s.options = []; s.answer = -1; s.startedAt = now; s.unlocked = s.dist >= THRESH; if (s.unlocked) s.dist = 100; return; }
      s.phase = 'watch'; s.startedAt = now; s.endsAt = now + WATCH_SEC * 1000; s.city = A.city;
      if (A.mode === 'guess') { s.options = shuffle([q.answer, ...q.distractors.slice(0, 3)], rnd); s.answer = s.options.indexOf(q.answer); }
      else if (A.mode === 'bet') { s.options = ['猜得中', '猜不中']; s.answer = q.opp.hit ? 0 : 1; s.opp = q.opp; }
      else { s.flip = rnd() < .5; /* flip=true：B 才是高雄 */ s.options = ['A 是高雄', 'B 是高雄']; s.answer = s.flip ? 1 : 0; }
    },
    vote(s, id, c, now) { if (s.phase !== 'watch' || !s.players[id] || s.votes[id] != null || !(c >= 0 && c < s.options.length)) return false; s.votes[id] = { c, t: now }; return true; },
    reveal(s, now) {
      if (s.phase !== 'watch') return; s.phase = 'reveal'; s.tally = s.options.map(() => 0); s.gain = {}; let ok = 0;
      for (const id in s.votes) { const c = s.votes[id].c; s.tally[c]++; if (c === s.answer) { ok++; s.gain[id] = 1; s.players[id].patches++; } }
      const n = Math.max(1, Object.keys(s.players).length); s.rate = ok / n;
      s.distGain = Math.round(s.rate * MAXGAIN); s.dist = Math.min(100, s.dist + s.distGain);
      s.patches.push({ q: s.q.id, label: s.q.answer, n: ok });
    },
    allVoted(s) { const n = Object.keys(s.players).length; return n > 0 && Object.keys(s.votes).length >= n; },
  };
  g.Game = Game;
})(window);
