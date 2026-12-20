// 同步層（假同步）：兩種傳輸，介面一樣，皆免費、不用主機。
//  http：用 tools/server.py（你的筆電當小伺服器，同一個 Wi-Fi 的手機都能連）。
//  bc  ：BroadcastChannel，同一個瀏覽器的不同分頁（單機示範，完全離線）。
// 大螢幕 publish(state) 並收 msg（join/vote）；手機收 state 並 send(msg)。
(function (g) {
  const Net = {
    mode: 'bc',
    async init() { try { const r = await fetch('/api/ping', { cache: 'no-store' }); if (r.ok) { this.mode = 'http'; this.info = await r.json(); } } catch (e) {} this.bc = new BroadcastChannel('charades-proto'); return this.mode; },
    publish(state) { if (this.mode === 'http') fetch('/api/state', { method: 'POST', body: JSON.stringify(state) }).catch(() => {}); else this.bc.postMessage({ k: 'state', state }); },
    onState(cb) {
      if (this.mode === 'http') { let last = ''; setInterval(async () => { try { const t = await (await fetch('/api/state', { cache: 'no-store' })).text(); if (t !== last && t) { last = t; cb(JSON.parse(t)); } } catch (e) {} }, 500); }
      else this.bc.addEventListener('message', e => { if (e.data.k === 'state') cb(e.data.state); });
    },
    send(msg) { if (this.mode === 'http') fetch('/api/msg', { method: 'POST', body: JSON.stringify(msg) }).catch(() => {}); else this.bc.postMessage({ k: 'msg', msg }); },
    onMsg(cb) {
      if (this.mode === 'http') { let since = 0; fetch('/api/msgs?since=999999999').then(r=>r.json()).then(r=>{since=r.seq}); setInterval(async () => { try { const r = await (await fetch('/api/msgs?since=' + since, { cache: 'no-store' })).json(); since = r.seq; r.msgs.forEach(cb); } catch (e) {} }, 400); }
      else this.bc.addEventListener('message', e => { if (e.data.k === 'msg') cb(e.data.msg); });
    },
  };
  g.Net = Net;
})(window);
