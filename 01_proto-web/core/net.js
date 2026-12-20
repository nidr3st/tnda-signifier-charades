// 同步層（假同步）：介面固定，傳輸有兩種，皆免費、不租主機、不買網域。
//  http：tools/server.py（你的電腦當小伺服器；同一個 Wi-Fi 或自己開的通道都能連）
//  bc  ：BroadcastChannel（同一個瀏覽器的分頁；完全離線，也可放 GitHub Pages 單機示範）
// 只傳小訊息：骨架是 28 個數字、狀態是小 JSON；唯一的影像是「已拼貼化」的 320x180 小圖（抵達的一刻）。
// 尚未做：跨國 P2P（PeerJS）。見 README「已知缺口」。
(function (g) {
  const Net = {
    mode: 'bc', info: null, bc: new BroadcastChannel('tnda-v9'), _hb: {},
    async init() {
      try { const r = await fetch('/api/ping', { cache: 'no-store' }); if (r.ok) { this.mode = 'http'; this.info = await r.json(); } } catch (e) {}
      this._fseq = 0;
      this.bc.addEventListener('message', e => { if (this.mode === 'bc' && e.data.k === 'msg' && e.data.msg.t === 'hb') this._hb[e.data.msg.role] = performance.now(); });
      return this.mode;
    },
    publish(state) { if (this.mode === 'http') fetch('/api/state', { method: 'POST', body: JSON.stringify(state) }).catch(() => {}); else this.bc.postMessage({ k: 'state', state }); },
    onState(cb) {
      if (this.mode === 'http') { let last = ''; setInterval(async () => { try { const t = await (await fetch('/api/state', { cache: 'no-store' })).text(); if (t !== last && t) { last = t; cb(JSON.parse(t)); } } catch (e) {} }, 400); }
      else { this.bc.addEventListener('message', e => { if (e.data.k === 'state') cb(e.data.state); }); this.bc.postMessage({ k: 'hello' }); } // 晚進來的頁面要求大螢幕重發狀態
    },
    onHello(cb) { this.bc.addEventListener('message', e => { if (e.data.k === 'hello') cb(); }); },
    send(msg) { if (this.mode === 'http') fetch('/api/msg', { method: 'POST', body: JSON.stringify(msg) }).catch(() => {}); else this.bc.postMessage({ k: 'msg', msg }); },
    onMsg(cb) {
      if (this.mode === 'http') { let since = 0; fetch('/api/msgs?since=999999999').then(r => r.json()).then(r => { since = r.seq; }); setInterval(async () => { try { const r = await (await fetch('/api/msgs?since=' + since, { cache: 'no-store' })).json(); since = r.seq; r.msgs.forEach(cb); } catch (e) {} }, 250); }
      else this.bc.addEventListener('message', e => { if (e.data.k === 'msg' && e.data.msg.t !== 'hb') cb(e.data.msg); });
    },
    // 心跳：每個角色每秒報到一次；大螢幕據此判斷「斷線」並改播預錄
    hb(role) { const go = () => this.send({ t: 'hb', role }); go(); setInterval(go, 1000); },
    onHb(cb) { // cb({role: 距上次報到秒數 | null})，每秒呼叫一次
      setInterval(async () => {
        if (this.mode === 'http') { try { cb(await (await fetch('/api/hb', { cache: 'no-store' })).json()); } catch (e) { cb({}); } }
        else { const o = {}, n = performance.now(); for (const r in this._hb) o[r] = (n - this._hb[r]) / 1000; cb(o); }
      }, 1000);
    },
    // 拼貼化後的小圖（dataURL）。http 走 /api/frame，bc 走廣播。
    sendFrame(url) { if (this.mode === 'http') fetch('/api/frame', { method: 'POST', body: url }).catch(() => {}); else this.bc.postMessage({ k: 'frame', url }); },
    onFrame(cb) {
      if (this.mode === 'http') setInterval(async () => { try { const r = await (await fetch('/api/frame?since=' + this._fseq, { cache: 'no-store' })).json(); if (r.url) { this._fseq = r.seq; cb(r.url); } } catch (e) {} }, 250);
      else this.bc.addEventListener('message', e => { if (e.data.k === 'frame') cb(e.data.url); });
    },
  };
  g.Net = Net;
})(window);
