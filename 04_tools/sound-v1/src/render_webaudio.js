// 用瀏覽器內建的 Web Audio（PannerNode HRTF）與 Google Resonance Audio（Apache-2.0）離線渲染耳機測試檔。
// 用法: node render_webaudio.js jobs.json outdir   （需 playwright；resonance-audio 位置見 RES_DIR）
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const RES = process.env.RES_JS || '/tmp/web/node_modules/resonance-audio/build/resonance-audio.min.js';
const readWav = p => { const b = fs.readFileSync(p); const n = (b.length - 44) / 2; const f = new Float32Array(n); for (let i = 0; i < n; i++) f[i] = b.readInt16LE(44 + 2 * i) / 32768; return f; };
const writeWav = (p, L, R, sr) => { const n = L.length, b = Buffer.alloc(44 + n * 4); b.write('RIFF', 0); b.writeUInt32LE(36 + n * 4, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(2, 22); b.writeUInt32LE(sr, 24); b.writeUInt32LE(sr * 4, 28); b.writeUInt16LE(4, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(n * 4, 40);
  for (let i = 0; i < n; i++) { b.writeInt16LE(Math.max(-32768, Math.min(32767, Math.round(L[i] * 32767))), 44 + 4 * i); b.writeInt16LE(Math.max(-32768, Math.min(32767, Math.round(R[i] * 32767))), 46 + 4 * i); } fs.writeFileSync(p, b); };
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2])), outd = process.argv[3]; fs.mkdirSync(outd, { recursive: true });
  const br = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); const pg = await br.newPage();
  await pg.setContent('<html><body></body></html>'); await pg.addScriptTag({ path: RES });
  for (const j of jobs) {
    const src = readWav(j.src); const buf = Buffer.from(src.buffer).toString('base64');
    const res = await pg.evaluate(async ({ job, buf }) => {
      const sr = 48000, f = new Float32Array(Uint8Array.from(atob(buf), c => c.charCodeAt(0)).buffer);
      const dur = job.dur || (f.length / sr), tail = job.tail || 1.5, len = Math.ceil((dur + tail) * sr);
      const ctx = new OfflineAudioContext(2, len, sr), ab = ctx.createBuffer(1, f.length, sr); ab.copyToChannel(f, 0);
      const s = ctx.createBufferSource(); s.buffer = ab; s.loop = false;
      const pos0 = t => { const a = pos(t, true); return a; };
      const pos = (t, raw, azOff, elOff) => { let k = 0; const T = job.traj; while (k < T.length - 2 && T[k + 1][0] < t) k++; const a = T[k], b = T[Math.min(k + 1, T.length - 1)]; const u = b[0] > a[0] ? Math.min(1, Math.max(0, (t - a[0]) / (b[0] - a[0]))) : 0;
        const az = (a[1] + (b[1] - a[1]) * u + (azOff || 0) - (job.sway ? job.sway * Math.sin(2 * Math.PI * (job.swayHz || 0.4) * t) : 0)) * Math.PI / 180, el = Math.min(Math.PI / 2, (a[2] + (b[2] - a[2]) * u + (elOff || 0)) * Math.PI / 180), r = a[3] + (b[3] - a[3]) * u;
        const bkn = Math.max(0, -Math.cos(az) * Math.cos(el)); if (raw) return [0, 0, 0, bkn]; const rr = r * (1 + (job.rearDist || 0) * bkn);
        return [-rr * Math.cos(el) * Math.sin(az), rr * Math.sin(el), -rr * Math.cos(el) * Math.cos(az)]; };   // 方位 0＝正前、+90＝左（Web Audio：前＝−Z、右＝+X）
      const step = 0.02;
      // 後方補強（job.rearEq=強度、job.rearDist=後方推遠倍率）：依「在後面的程度」b=max(0,−cos(方位)·cos(仰角)) 動態調音色與距離
      const bk = t => { const q = pos0(t); return Math.max(0, q[3]); };
      let head = s;
      if (job.rearBands) {   // 自訂後方音色缺口：[[頻率, Q, 最大增益dB], …]，依「在後面的程度」縮放；不做整段變暗
        let prev = head;
        for (const [fq, qq, gg] of job.rearBands) { const b = ctx.createBiquadFilter(); b.type = 'peaking'; b.frequency.value = fq; b.Q.value = qq;
          for (let t = 0; t <= dur; t += step) b.gain.setValueAtTime(gg * bk(t), t); prev.connect(b); prev = b; }
        head = prev;
      }
      if (job.rearEq) {
        const mk = (f, q) => { const b = ctx.createBiquadFilter(); b.type = 'peaking'; b.frequency.value = f; b.Q.value = q; return b; };
        const f1 = mk(1000, 1.2), f2 = mk(3500, 1.0), f3 = mk(8000, 0.8);
        for (let t = 0; t <= dur; t += step) { const b = bk(t) * job.rearEq; f1.gain.setValueAtTime(6 * b, t); f2.gain.setValueAtTime(-7 * b, t); f3.gain.setValueAtTime(-3 * b, t); }
        s.connect(f1); f1.connect(f2); f2.connect(f3); head = f3;
      }
      if (job.farShelf) {    // 溫和空氣吸收：只把高頻（farShelf.freq 以上）隨距離降 farShelf.db dB，中高頻細節保留
        const sh = ctx.createBiquadFilter(); sh.type = 'highshelf'; sh.frequency.value = job.farShelf.freq;
        const r0 = Math.min(...job.traj.map(p => p[3])), r1 = Math.max(...job.traj.map(p => p[3]));
        for (let t = 0; t <= dur; t += step) { const r = pos(t, false).reduce((a, v) => a + v * v, 0) ** 0.5; const u = Math.min(1, Math.max(0, Math.log(r / r0) / Math.log(r1 / r0))); sh.gain.setValueAtTime(job.farShelf.db * u, t); }
        head.connect(sh); head = sh;
      }
      if (job.farLp) {   // 空氣吸收（加強）：隨距離把低通從 16 kHz 拉到 farLp Hz
        const lpf = ctx.createBiquadFilter(); lpf.type = 'lowpass'; lpf.Q.value = 0.7;
        const r0 = Math.min(...job.traj.map(p => p[3])), r1 = Math.max(...job.traj.map(p => p[3]));
        for (let t = 0; t <= dur; t += step) { const r = job.traj.length ? pos(t, false).reduce((a, v) => a + v * v, 0) ** 0.5 : 1; const u = Math.min(1, Math.max(0, Math.log(r / r0) / Math.log(r1 / r0))); lpf.frequency.setValueAtTime(16000 * Math.pow(job.farLp / 16000, u), t); }
        head.connect(lpf); head = lpf;
      }
      if (job.engine === 'panner') {
        const p = ctx.createPanner(); p.panningModel = 'HRTF'; p.distanceModel = job.distanceModel || 'inverse'; p.refDistance = job.refDistance || 1; p.rolloffFactor = job.rolloff == null ? 1 : job.rolloff;
        for (let t = 0; t <= dur; t += step) { const q = pos(t); p.positionX.setValueAtTime(q[0], t); p.positionY.setValueAtTime(q[1], t); p.positionZ.setValueAtTime(q[2], t); }
        head.connect(p); p.connect(ctx.destination);
        for (const [dly, off, eo, gdb] of (job.reflections || [])) {   // 早期反射：延遲的副本，從「聲源方位＋偏移」來，同樣過 HRTF；反射會跟著聲源在前面或後面
          const d = ctx.createDelay(0.1); d.delayTime.value = dly; const g = ctx.createGain(); g.gain.value = Math.pow(10, gdb / 20); const pp = ctx.createPanner(); pp.panningModel = 'HRTF'; pp.distanceModel = 'inverse'; pp.refDistance = job.refDistance || 1; pp.rolloffFactor = job.rolloff == null ? 1 : job.rolloff;
          for (let t = 0; t <= dur; t += step) { const q = pos(t, false, off, eo); pp.positionX.setValueAtTime(q[0], t); pp.positionY.setValueAtTime(q[1], t); pp.positionZ.setValueAtTime(q[2], t); }
          head.connect(d); d.connect(g); g.connect(pp); pp.connect(ctx.destination); }
      } else {   // resonance
        const sc = new ResonanceAudio(ctx, { ambisonicOrder: 3 }); sc.output.connect(ctx.destination);
        const rm = job.room || {}; sc.setRoomProperties(rm.dim || { width: 20, height: 5, depth: 14 }, rm.mat || { left: 'plaster-smooth', right: 'plaster-smooth', front: 'plaster-smooth', back: 'plaster-smooth', down: 'wood-panel', up: 'acoustic-ceiling-tiles' });
        const so = sc.createSource({ position: pos(0), minDistance: job.minDist || 1, maxDistance: 100, rolloff: job.rolloffModel || 'logarithmic', gain: job.gain == null ? 1 : job.gain }); head.connect(so.input);
        const upd = t => { const q = pos(Math.min(t, dur)); so.setPosition(q[0], q[1], q[2]); };
        for (let t = step * 5; t < dur; t += step * 5) ctx.suspend(t).then(() => { upd(t); ctx.resume(); });
      }
      s.start(0); const out = await ctx.startRendering();
      const enc = a => { const u = new Uint8Array(a.buffer); let s = ''; for (let i = 0; i < u.length; i += 8192) s += String.fromCharCode.apply(null, u.subarray(i, i + 8192)); return btoa(s); };
      return { L: enc(out.getChannelData(0)), R: enc(out.getChannelData(1)) };
    }, { job: j, buf });
    const dec = s => new Float32Array(Uint8Array.from(Buffer.from(s, 'base64')).buffer);
    const L = dec(res.L), R = dec(res.R); writeWav(path.join(outd, j.name + '.wav'), L, R, 48000); console.log('ok', j.name, (L.length / 48000).toFixed(1) + 's');
  }
  await br.close();
})().catch(e => { console.error(e); process.exit(1); });
