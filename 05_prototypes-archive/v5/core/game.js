// 遊戲規則（大螢幕為權威）：lobby → watch → reveal → watch …。與畫面、網路都無關，可單獨測試。
(function (g) {
  const WATCH_SEC = 12, OPEN_SEC = 2, LETTERS = ['A', 'B', 'C', 'D'];
  function shuffle(a, rnd) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
  const Game = {
    WATCH_SEC, OPEN_SEC, LETTERS,
    create() { return { phase: 'lobby', round: 0, players: {}, clipId: null, options: [], answer: -1, endsAt: 0, votes: {}, board: [] }; },
    join(s, id, name) { if (!s.players[id]) s.players[id] = { name: name || '觀眾' + (Object.keys(s.players).length + 1), score: 0 }; else if (name) s.players[id].name = name; },
    // 題目：佔位用。q = {clip, answer:'騎機車', distractors:[…]}，題庫另有討論串，格式維持這樣即可。
    start(s, q, now, rnd = Math.random) {
      const opts = shuffle([q.answer, ...q.distractors.slice(0, 3)], rnd);
      Object.assign(s, { phase: 'watch', round: s.round + 1, clipId: q.clip, options: opts, answer: opts.indexOf(q.answer), endsAt: now + WATCH_SEC * 1000, votes: {}, startedAt: now });
    },
    vote(s, id, choice, now) { if (s.phase !== 'watch' || !s.players[id] || s.votes[id] != null || !(choice >= 0 && choice < 4)) return false; s.votes[id] = { c: choice, t: now }; return true; },
    reveal(s, now) {
      if (s.phase !== 'watch') return; s.phase = 'reveal'; s.tally = [0, 0, 0, 0]; s.gain = {};
      for (const id in s.votes) { const v = s.votes[id]; s.tally[v.c]++; if (v.c === s.answer) { const left = Math.max(0, (s.endsAt - v.t) / 1000); const pts = 100 + Math.round(left * 5); s.players[id].score += pts; s.gain[id] = pts; } else s.gain[id] = 0; }
      s.board = Object.entries(s.players).map(([id, p]) => ({ id, name: p.name, score: p.score })).sort((a, b) => b.score - a.score).slice(0, 5);
    },
    allVoted(s) { const n = Object.keys(s.players).length; return n > 0 && Object.keys(s.votes).length >= n; },
  };
  g.Game = Game;
})(window);
