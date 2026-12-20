// 骨架資料格式與錄製。clip = {id,label,fps,dur,frames:[[x,y,x,y,...(14點)],...]}，只有數字，沒有影像。
(function (g) {
  const JOINTS = ['head','neck','shL','elL','wrL','shR','elR','wrR','hipL','knL','anL','hipR','knR','anR'];
  const Skel = {
    JOINTS,
    pack(j) { const a = []; for (const n of JOINTS) a.push(+j[n][0].toFixed(3), +j[n][1].toFixed(3)); return a; },
    unpack(a) { const j = {}; JOINTS.forEach((n, i) => j[n] = [a[i * 2], a[i * 2 + 1]]); return j; },
    // 取 clip 在 t 秒的姿勢（線性插值、循環）
    at(clip, t) {
      const n = clip.frames.length, f = ((t * clip.fps) % n + n) % n, i = Math.floor(f), k = f - i;
      const A = clip.frames[i], B = clip.frames[(i + 1) % n];
      return Skel.unpack(A.map((v, m) => v + (B[m] - v) * k));
    },
    // MediaPipe 33 點 → 14 點（與 v3 相同：鏡像、以髖為原點、軀幹長正規化）
    fromLandmarks(lm, ar) {
      const L = { head: 0, shL: 11, shR: 12, elL: 13, elR: 14, wrL: 15, wrR: 16, hipL: 23, hipR: 24, knL: 25, knR: 26, anL: 27, anR: 28 };
      const pt = i => [-(lm[i].x - .5) * ar, lm[i].y - .5], mid = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
      const neck = mid(pt(11), pt(12)), hip = mid(pt(23), pt(24));
      const k = 0.30 / (Math.hypot(neck[0] - hip[0], neck[1] - hip[1]) || 1), o = {};
      for (const n in L) { const p = pt(L[n]); o[n] = [(p[0] - hip[0]) * k, (p[1] - hip[1]) * k]; }
      o.neck = [(neck[0] - hip[0]) * k, (neck[1] - hip[1]) * k]; return o;
    },
    // 錄製器：每 1/fps 秒收一格，錄滿 dur 秒回呼 done(clip)。getPose() 回傳目前骨架或 null。
    record({ getPose, fps = 15, dur = 5, onTick, done }) {
      const frames = [], t0 = performance.now(); let next = 0;
      const timer = setInterval(() => {
        const el = (performance.now() - t0) / 1000; if (onTick) onTick(el);
        while (el >= next / fps && frames.length < fps * dur) { const p = getPose(el); frames.push(p ? Skel.pack(p) : (frames[frames.length - 1] || null)); next++; }
        if (frames.length >= fps * dur) { clearInterval(timer); const fix = frames.filter(Boolean); const first = fix[0]; done({ fps, dur, frames: frames.map(f => f || first), missing: frames.filter(f => !f).length }); }
      }, 1000 / fps / 2);
      return () => clearInterval(timer);
    },
  };
  g.Skel = Skel;
})(window);
