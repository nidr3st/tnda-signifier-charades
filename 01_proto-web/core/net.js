// 同步層 v10：介面和 v9 一樣，傳輸有三種，皆免費、不租主機、不買網域。
//  p2p ：PeerJS（MIT）。大螢幕＝房主，手機與控台＝連進來的人（星狀）。網址帶 ?room=XXXX 就走這個。
//        免費公用訊號伺服器只負責「牽線」，資料走 WebRTC 直連；連不上直連時走 TURN 中繼（自己填，不放進 repo）。
//  http：tools/server.py（區網或自己開通道）。網址沒有 room 且偵測到 /api/ping 時走這個。
//  bc  ：BroadcastChannel（同瀏覽器分頁，離線單機示範）。
// 只傳小訊息：骨架 28 個數字、牌 id、狀態小 JSON；唯一的影像是已拼貼化的 320x180 小圖。
(function (g) {
  const qs = new URLSearchParams(location.search);
  const isStage = /stage\.html/.test(location.pathname) || qs.get('as') === 'stage';
  const testPage = /(nettest|stresstest)\.html/.test(location.pathname); // 強制中繼只允許在測試頁用，避免排練時誤開耗額度
  const LS = { get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} } };
  const b64j = s => JSON.parse(decodeURIComponent(escape(atob(s)))), j2b64 = o => btoa(unescape(encodeURIComponent(JSON.stringify(o))));
  const STUN = ['stun:stun.l.google.com:19302', 'stun:stun1.l.google.com:19302', 'stun:stun.cloudflare.com:3478', 'stun:global.stun.twilio.com:3478'];

  // TURN 設定：網址 ?turn=<base64 的 JSON 陣列> 一次，之後存在這支瀏覽器的 localStorage（不進 repo）。
  // JSON 例：[{"urls":["turn:host:3478","turn:host:443?transport=tcp","turns:host:443?transport=tcp"],"username":"…","credential":"…"}]
  function turnList() {
    const t = qs.get('turn'); if (t) { try { b64j(t); LS.set('tnda_turn', t); } catch (e) {} }
    const s = LS.get('tnda_turn'); if (!s) return []; try { return b64j(s); } catch (e) { return []; }
  }
  function iceConfig() {
    const turn = turnList();
    return { iceServers: [{ urls: STUN }].concat(turn), iceTransportPolicy: (testPage && qs.get('relay') === '1') ? 'relay' : 'all', iceCandidatePoolSize: 4 };
  }
  // 訊號伺服器：預設 PeerJS 免費雲端；?ps=host:port:path:secure(0/1) 可換成自己架的（或本機測試）
  function peerOpts() {
    const o = { config: iceConfig(), debug: +(qs.get('dbg') || 0) }, ps = qs.get('ps');
    if (ps) { const [host, port, path, sec] = ps.split(':'); Object.assign(o, { host, port: +port, path: path || '/', secure: sec === '1' }); }
    return o;
  }
  const rnd = () => Math.random().toString(36).slice(2, 6).toUpperCase().replace(/[01OI]/g, 'X');


  // ---- 中繼流量估計（只算「這台裝置」走中繼的位元組；TURN 後台的數字才是準的，這只是提早警示）----
  const U = {
    key: 'tnda_relay_usage', get() { try { return JSON.parse(LS.get(this.key)) || { bytes: 0, since: Date.now() }; } catch (e) { return { bytes: 0, since: Date.now() }; } },
    add(n) { if (n <= 0) return; const u = this.get(); u.bytes += n; LS.set(this.key, JSON.stringify(u)); },
    reset() { LS.set(this.key, JSON.stringify({ bytes: 0, since: Date.now() })); },
    quotaMb() { return +(LS.get('tnda_quota_mb') || 500); }, offsetMb() { return +(LS.get('tnda_quota_offset_mb') || 0); }, // offset＝人工填的後台已用量（別台裝置用掉的）
    info() { const u = this.get(), mb = u.bytes / 1048576 + this.offsetMb(), q = this.quotaMb(), pct = q ? mb / q * 100 : 0; return { mb, quotaMb: q, pct, since: u.since, level: pct >= 90 ? 'red' : pct >= 70 ? 'warn' : 'ok' }; },
  };
  function banner() {
    const i = U.info(); let el = document.getElementById('tnda-quota-bar');
    if (i.level === 'ok') { if (el) el.remove(); return; }
    if (!el) { el = document.createElement('div'); el.id = 'tnda-quota-bar'; el.style.cssText = 'position:fixed;left:0;right:0;top:0;z-index:99999;padding:8px 12px;font:700 14px sans-serif;text-align:center;color:#fff'; document.body && document.body.appendChild(el); }
    el.style.background = i.level === 'red' ? '#b00020' : '#c76a00';
    el.textContent = (i.level === 'red' ? '⚠ 中繼額度快用完了（估 ' : '⚠ 中繼額度已用一大半（估 ') + Math.round(i.pct) + '%）。請登入 TURN 後台確認剩餘額度，必要時換備援帳號。';
  }
  if (/host\.html/.test(location.pathname)) setInterval(banner, 5000); // 警示條只在主持控台（電腦）顯示；手機與大螢幕遊戲頁不顯示

  const Net = {
    mode: 'bc', info: null, bc: new BroadcastChannel('tnda-v9'), _hb: {}, room: null, isStage,
    status: 'idle', route: '', rtt: null, clients: {}, statusLog: [], _stCb: [],
    _cbState: [], _cbMsg: [], _cbFrame: [], _cbHb: [], _cbHello: [],
    async init() {
      this._fseq = 0;
      if (qs.get('room') || qs.get('net') === 'p2p') { this.mode = 'p2p'; return this._initP2P(); }
      try { const r = await fetch('/api/ping', { cache: 'no-store' }); if (r.ok) { this.mode = 'http'; this.info = await r.json(); } } catch (e) {}
      this.bc.addEventListener('message', e => { if (this.mode === 'bc' && e.data.k === 'msg' && e.data.msg.t === 'hb') this._hb[e.data.msg.role] = performance.now(); });
      return this.mode;
    },
    // ---------- 連線狀態（給畫面顯示）----------
    _set(st, extra) { if (this.status !== st) this.statusLog.push([Date.now(), st]); this.status = st; Object.assign(this, extra || {}); this._stCb.forEach(f => f(this.status)); },
    onStatus(cb) { this._stCb.push(cb); },
    statusText() {
      if (this.mode !== 'p2p') return this.mode === 'http' ? '區網伺服器' : '同瀏覽器單機（BroadcastChannel）';
      const r = this.route ? '・' + this.route : '', t = this.rtt != null ? '・延遲 ' + Math.round(this.rtt) + 'ms' : '';
      if (isStage) { const ks = Object.keys(this.clients).filter(k => this.clients[k].open); return '房 ' + this.room + '：' + (ks.length ? ks.length + ' 台 P2P 已連上' : '等人連進來') + (this.srvLocal ? '・備援通道待命' + (this.fb ? '(' + this.fb.replace(/^https?:\/\//, '').replace(/\/$/, '') + ')' : '(沒有外網網址)') : '') + (this.status === 'error' ? '（訊號伺服器連不上）' : ''); }
      if (this._srvOn) return this._srvStatus === 'ok' ? '已連上・備援通道（經主持電腦，不耗中繼額度）' : '直連失敗，改用備援通道中…'; return { connecting: '連線中…', ok: '已連上' + r + t, retry: '連不上，重試中…', lost: '斷線，重連中…', error: '連不上（訊號伺服器或網路問題）', idle: '…' }[this.status] || this.status;
    },
    // ---------- P2P ----------
    async _initP2P() {
      if (!g.Peer) throw new Error('peerjs 沒載入（要有 vendor/peerjs/peerjs.min.js）');
      this.room = (qs.get('room') || '').toUpperCase();
      if (isStage && !this.room) { this.room = rnd(); const u = new URL(location.href); u.searchParams.set('room', this.room); history.replaceState(null, '', u); }
      this.id = 'tnda-v10-' + this.room; this._q = [];
      this.info = { base: location.origin + location.pathname.replace(/[^/]*$/, '') };
      // QR 內要帶的參數：房號、自訂訊號伺服器；TURN 設定只有 stage 網址加 shareturn=1 才會帶進 QR
      const t = LS.get('tnda_turn');
      this.qsOut = '&room=' + this.room + (qs.get('ps') ? '&ps=' + qs.get('ps') : '') + (t && qs.get('shareturn') === '1' ? '&turn=' + encodeURIComponent(t) : '');
      this.fb = (qs.get('fb') || LS.get('tnda_fb') || '').replace(/\/?$/, '/'); if (this.fb === '/') this.fb = ''; if (qs.get('fb')) LS.set('tnda_fb', qs.get('fb'));
      if (isStage) { // 大螢幕：若頁面是從 tools/server.py 開的，同時開「備援通道」收發（手機 P2P 失敗時走這裡，不耗 TURN 額度）
        if (qs.get('base')) this.info.base = qs.get('base').replace(/\/?$/, '/');
        try { const r = await fetch('/api/ping', { cache: 'no-store' }); if (r.ok) { this.srvLocal = true; if (!this.fb && !/^(localhost|127\.|192\.168\.|10\.)/.test(location.hostname)) this.fb = location.origin + '/'; } } catch (e) {}
        if (this.fb) this.qsOut += '&fb=' + encodeURIComponent(this.fb);
        this._stageStart(); if (this.srvLocal) this._srvStage();
      } else { this._clientStart(); if (this.fb) this._srvClient(); }
      return 'p2p';
    },
    _stageStart() {
      this._set('connecting'); const open = () => {
        const p = this.peer = new Peer(this.id, peerOpts());
        p.on('open', () => { this._set('ok'); });
        p.on('error', e => { if (e.type === 'unavailable-id') { this._set('error'); alert('房號 ' + this.room + ' 已被另一個大螢幕用了。請重開或換房號。'); } else { this._set('error'); setTimeout(() => { try { p.destroy(); } catch (x) {} open(); }, 4000); } });
        p.on('disconnected', () => { this._set('lost'); try { p.reconnect(); } catch (e) {} });
        p.on('connection', conn => {
          const c = this.clients[conn.peer] = { conn, open: false, role: '?' };
          conn.on('open', () => { c.open = true; this._watchRoute(conn, c); if (this._lastState) { conn.send({ k: 'state', state: this._lastState }); c.prev = this._lastState; } else c.prev = null; this._cbHello.forEach(f => f()); });
          conn.on('data', d => this._stageRecv(d, conn, c));
          const gone = () => { c.open = false; };
          conn.on('close', gone); conn.on('error', gone);
        });
      };
      open(); setInterval(() => { // 把各角色「距離上次在線回報多久」廣播給控台／手機
        const n = performance.now(), ages = {}; for (const r in this._hb) ages[r] = (n - this._hb[r]) / 1000;
        this._ages = ages; this._bcast({ k: 'hbs', ages });
      }, 1000);
    },
    _stageRecv(d, conn, c) {
      if (!d) return;
      if (d.k === 'ping') { conn.send({ k: 'pong', ts: d.ts }); return; }
      if (d.k === 'msg') { if (d.msg.t === 'hb') { this._hb[d.msg.role] = performance.now(); c.role = d.msg.role; } else this._cbMsg.forEach(f => f(d.msg)); }
      else if (d.k === 'frame') this._cbFrame.forEach(f => f(d.url));
      else if (d.k === 'echo') conn.send(d); // 連線測試頁用
    },
    _bcast(o) { for (const id in this.clients) { const c = this.clients[id]; if (c.open) try { c.conn.send(o); } catch (e) {} } },
    _clientStart() {
      this._set('connecting'); let tries = 0;
      const mkPeer = () => {
        const p = this.peer = new Peer(peerOpts());
        p.on('open', () => dial());
        p.on('error', e => { if (e.type === 'peer-unavailable') { this._set('retry'); setTimeout(dial, 2000); } else { this._set('error'); this._lastErr = e.type; setTimeout(() => { try { p.destroy(); } catch (x) {} mkPeer(); }, 4000); } });
        p.on('disconnected', () => { try { p.reconnect(); } catch (e) {} });
      };
      const dial = () => {
        if (this.conn && this.conn.open) return; tries++;
        const conn = this.conn = this.peer.connect(this.id, { reliable: true, serialization: 'json' });
        const tm = setTimeout(() => { if (!conn.open) { try { conn.close(); } catch (e) {} this._set('retry'); setTimeout(dial, Math.min(8000, 1500 * tries)); } }, 10000); // 10 秒連不上就重撥
        conn.on('open', () => { clearTimeout(tm); tries = 0; this.connectedAt = Date.now(); this._set('ok'); this._watchRoute(conn, this); this._flush(); this._pingLoop(conn); });
        conn.on('data', d => { if (!d) return;
          if (d.k === 'state') { this._lastState = d.state; this._cbState.forEach(f => f(d.state)); }
          else if (d.k === 'sd') { this._lastState = Object.assign({}, this._lastState, d.d); this._cbState.forEach(f => f(this._lastState)); }
          else if (d.k === 'hbs') { this._ages = d.ages; this._cbHb.forEach(f => f(d.ages)); }
          else if (d.k === 'pong') { this.rtt = performance.now() - d.ts; }
          else if (d.k === 'echo') this._echoCb && this._echoCb(d); });
        const lost = () => { clearTimeout(tm); if (this.status === 'ok') { this._set('lost'); setTimeout(dial, 1000); } };
        conn.on('close', lost); conn.on('error', lost);
      };
      mkPeer();
    },

    // ---------- 備援通道（srv）：P2P 連不上時，改走「主持電腦上的 tools/server.py」（可經 Cloudflare Tunnel／Tailscale Funnel 讓外網連到）----------
    // 不耗 TURN 額度。大螢幕同時開 P2P 與 srv；手機以 P2P 為主，連不上或斷太久才切過去，P2P 回來就切回。
    _srvStage() {
      let since = 0, fseq = 0; this._srvAges = {};
      fetch('/api/msgs?since=999999999').then(r => r.json()).then(r => { since = r.seq; }).catch(() => {});
      setInterval(async () => { try { const r = await (await fetch('/api/msgs?since=' + since, { cache: 'no-store' })).json(); since = r.seq; r.msgs.forEach(m => this._cbMsg.forEach(f => f(m))); const f = await (await fetch('/api/frame?since=' + fseq, { cache: 'no-store' })).json(); if (f.url) { fseq = f.seq; this._cbFrame.forEach(g => g(f.url)); } } catch (e) {} }, 300);
      setInterval(async () => { try { this._srvAges = await (await fetch('/api/hb', { cache: 'no-store' })).json(); } catch (e) {} }, 1000);
    },
    _srvClient() {
      this._srvOn = false; let last = '', since0 = performance.now(), okAt = 0;
      const B = this.fb, post = (path, body) => fetch(B + 'api/' + path, { method: 'POST', body }).catch(() => {});
      this._srvPost = post;
      setInterval(() => { // 看門狗：P2P 12 秒內沒連上、或斷線超過 8 秒 → 切備援；P2P 好了 → 切回
        if (this.status === 'ok') { okAt = performance.now(); if (this._srvOn) { this._srvOn = false; this.route = this.route || ''; } }
        else { const bad = performance.now() - Math.max(okAt, since0); if (!this._srvOn && bad > (okAt ? 8000 : 12000)) { this._srvOn = true; this._srvStatus = 'trying'; } }
      }, 1000);
      setInterval(async () => { if (!this._srvOn) return; try {
        const t = await (await fetch(B + 'api/state', { cache: 'no-store' })).text(); this._srvStatus = 'ok'; if (t && t !== 'null' && t !== last) { last = t; const st = JSON.parse(t); this._lastState = st; this._cbState.forEach(f => f(st)); }
        const a = await (await fetch(B + 'api/hb', { cache: 'no-store' })).json(); this._ages = a; this._cbHb.forEach(f => f(a)); } catch (e) { this._srvStatus = 'fail'; } }, 400);
    },
    _pingLoop(conn) { const iv = setInterval(() => { if (!conn.open) return clearInterval(iv); conn.send({ k: 'ping', ts: performance.now() }); }, 2000); },
    _flush() { const q = this._q; this._q = []; q.forEach(m => this.send(m)); },
    // 看這條連線實際走哪條路：直連（host/srflx）或中繼（relay）
    async _watchRoute(conn, holder) {
      const pc = conn.peerConnection; if (!pc) return;
      const tick = async () => { try {
        const st = await pc.getStats(); let pair = null; st.forEach(r => { if (r.type === 'transport' && r.selectedCandidatePairId) pair = st.get(r.selectedCandidatePairId); });
        if (!pair) st.forEach(r => { if (r.type === 'candidate-pair' && r.state === 'succeeded' && (r.nominated || r.selected)) pair = r; });
        if (pair) { const l = st.get(pair.localCandidateId), rm = st.get(pair.remoteCandidateId); const types = [l && l.candidateType, rm && rm.candidateType]; const relay = types.includes('relay');
          holder.routeInfo = { local: l && l.candidateType, remote: rm && rm.candidateType, proto: l && l.protocol, relayProto: l && l.relayProtocol };
          if (relay) { const tot = (pair.bytesSent || 0) + (pair.bytesReceived || 0); const d = tot - (holder._lastB || 0); holder._lastB = tot; if (d > 0 && d < 5e7) U.add(d); } else holder._lastB = 0;
          holder.route = relay ? '中繼(TURN' + (holder.routeInfo.relayProto ? '/' + holder.routeInfo.relayProto : '') + ')' : (types.every(x => x === 'host') ? '直連(同網路)' : '直連(P2P)'); }
      } catch (e) {} };
      tick(); const iv = setInterval(() => { if (conn.open === false) return clearInterval(iv); tick(); }, 3000);
    },
    // ---------- 公開介面 ----------
    publish(state) {
      if (this.mode === 'p2p') { this._lastState = state; this._pubQ = state; // 省流量：①最多每 100ms 送一次（走路時畫面每格都變，不必每格都送）②只送「有變的欄位」（delta），新連入的才送完整狀態
        const flush = () => { this._pubT = null; this._pubAt = performance.now(); const st = this._pubQ; let sent = 0;
          for (const id in this.clients) { const c = this.clients[id]; if (!c.open) continue;
            if (!c.prev) { try { c.conn.send({ k: 'state', state: st }); c.prev = st; sent += 1; } catch (e) {} continue; }
            const d = {}; let n = 0; for (const k in st) if (JSON.stringify(st[k]) !== JSON.stringify(c.prev[k])) { d[k] = st[k]; n++; }
            if (n) { try { c.conn.send({ k: 'sd', d }); c.prev = st; sent += 1; } catch (e) {} } }
          if (this.srvLocal) fetch('/api/state', { method: 'POST', body: JSON.stringify(st) }).catch(() => {}); };
        const dt = performance.now() - (this._pubAt || 0); if (dt >= 100) flush(); else if (!this._pubT) this._pubT = setTimeout(flush, 100 - dt); return; }
      if (this.mode === 'http') fetch('/api/state', { method: 'POST', body: JSON.stringify(state) }).catch(() => {}); else this.bc.postMessage({ k: 'state', state });
    },
    onState(cb) {
      if (this.mode === 'p2p') { this._cbState.push(cb); return; }
      if (this.mode === 'http') { let last = ''; setInterval(async () => { try { const t = await (await fetch('/api/state', { cache: 'no-store' })).text(); if (t !== last && t) { last = t; cb(JSON.parse(t)); } } catch (e) {} }, 400); }
      else { this.bc.addEventListener('message', e => { if (e.data.k === 'state') cb(e.data.state); }); this.bc.postMessage({ k: 'hello' }); }
    },
    onHello(cb) { if (this.mode === 'p2p') { this._cbHello.push(cb); return; } this.bc.addEventListener('message', e => { if (e.data.k === 'hello') cb(); }); },
    send(msg) {
      if (this.mode === 'p2p') {
        if (this.conn && this.conn.open) { try { this.conn.send({ k: 'msg', msg }); } catch (e) {} }
        else if (this._srvOn && this._srvPost) this._srvPost('msg', JSON.stringify(msg));
        else if (!['pose', 'hb', 'vin', 'mv', 'drag'].includes(msg.t)) { this._q.push(msg); if (this._q.length > 60) this._q.shift(); } // 斷線時暫存重要操作，連回來補送
        return;
      }
      if (this.mode === 'http') fetch('/api/msg', { method: 'POST', body: JSON.stringify(msg) }).catch(() => {}); else this.bc.postMessage({ k: 'msg', msg });
    },
    onMsg(cb) {
      if (this.mode === 'p2p') { this._cbMsg.push(cb); return; }
      if (this.mode === 'http') { let since = 0; fetch('/api/msgs?since=999999999').then(r => r.json()).then(r => { since = r.seq; }); setInterval(async () => { try { const r = await (await fetch('/api/msgs?since=' + since, { cache: 'no-store' })).json(); since = r.seq; r.msgs.forEach(cb); } catch (e) {} }, 250); }
      else this.bc.addEventListener('message', e => { if (e.data.k === 'msg' && e.data.msg.t !== 'hb') cb(e.data.msg); });
    },
    // 在線回報（hb）：每個角色每秒報到一次；大螢幕據此判斷「斷線」並改播預錄
    hb(role) { const go = () => this.send({ t: 'hb', role }); go(); setInterval(go, 1000); },
    onHb(cb) { // cb({role: 距上次報到秒數})，每秒呼叫一次
      if (this.mode === 'p2p') { if (isStage) setInterval(() => { const a = Object.assign({}, this._srvAges || {}); for (const r in (this._ages || {})) a[r] = a[r] == null ? this._ages[r] : Math.min(a[r], this._ages[r]); cb(a); }, 1000); else this._cbHb.push(cb); return; }
      setInterval(async () => {
        if (this.mode === 'http') { try { cb(await (await fetch('/api/hb', { cache: 'no-store' })).json()); } catch (e) { cb({}); } }
        else { const o = {}, n = performance.now(); for (const r in this._hb) o[r] = (n - this._hb[r]) / 1000; cb(o); }
      }, 1000);
    },
    // 拼貼化後的小圖（dataURL）。
    sendFrame(url) {
      if (this.mode === 'p2p') { if (this._srvOn && !(this.conn && this.conn.open) && this._srvPost) { this._srvPost('frame', url); return; } const c = this.conn; if (c && c.open && !(c.dataChannel && c.dataChannel.bufferedAmount > 150000)) c.send({ k: 'frame', url }); return; } // 塞車就丟掉這張，不累積延遲
      if (this.mode === 'http') fetch('/api/frame', { method: 'POST', body: url }).catch(() => {}); else this.bc.postMessage({ k: 'frame', url });
    },
    onFrame(cb) {
      if (this.mode === 'p2p') { this._cbFrame.push(cb); return; }
      if (this.mode === 'http') setInterval(async () => { try { const r = await (await fetch('/api/frame?since=' + this._fseq, { cache: 'no-store' })).json(); if (r.url) { this._fseq = r.seq; cb(r.url); } } catch (e) {} }, 250);
      else this.bc.addEventListener('message', e => { if (e.data.k === 'frame') cb(e.data.url); });
    },
  };
  Net.usage = () => U.info(); Net.usageReset = () => U.reset(); g.NetUsage = U;
  g.Net = Net; g.NetCfg = { iceConfig, peerOpts, turnList, STUN, j2b64, b64j, rnd };
})(window);
