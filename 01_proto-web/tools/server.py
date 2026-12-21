#!/usr/bin/env python3
"""最簡同步伺服器（只用標準庫，免費、不租主機、不買網域）。
在 repo 根目錄執行：python3 01_proto-web/tools/server.py 8790
伺服器不懂遊戲，只轉傳：大螢幕寫 state、其他頁讀；其他頁寫 msg 佇列、大螢幕讀；
在線回報 hb（每秒一次的「我還在」，用來判斷誰最近還在線）；拼貼化後的小圖 frame（只留最新一張）。"""
import json, os, socket, sys, time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
S = {'state': '', 'msgs': [], 'seq': 0, 'hb': {}, 'frame': '', 'fseq': 0}
class H(SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
    def end_headers(s):
        s.send_header('Cache-Control', 'no-store'); s.send_header('Access-Control-Allow-Origin', '*'); s.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS'); s.send_header('Access-Control-Allow-Headers', '*'); super().end_headers()
    def do_OPTIONS(s): s.send_response(204); s.end_headers()
    def _json(s, o, raw=False):
        b = (o if raw else json.dumps(o)).encode(); s.send_response(200); s.send_header('Content-Type', 'application/json'); s.send_header('Content-Length', str(len(b))); s.end_headers(); s.wfile.write(b)
    def do_GET(s):
        u = urlparse(s.path); q = parse_qs(u.query)
        if u.path == '/api/ping': return s._json({'ok': 1, 'base': f'http://{lan_ip()}:{s.server.server_port}/'})
        if u.path == '/api/state': return s._json(S['state'] or 'null', raw=True)
        if u.path == '/api/msgs':
            since = int(q.get('since', ['0'])[0]); return s._json({'seq': S['seq'], 'msgs': [m for i, m in S['msgs'] if i > since]})
        if u.path == '/api/hb': n = time.time(); return s._json({r: round(n - t, 2) for r, t in S['hb'].items()})
        if u.path == '/api/frame':
            since = int(q.get('since', ['0'])[0]); return s._json({'seq': S['fseq'], 'url': S['frame'] if S['fseq'] > since else ''})
        return super().do_GET()
    def do_POST(s):
        n = int(s.headers.get('Content-Length', 0)); body = s.rfile.read(n).decode()
        if s.path == '/api/state': S['state'] = body
        elif s.path == '/api/frame': S['frame'] = body; S['fseq'] += 1
        elif s.path == '/api/msg':
            m = json.loads(body)
            if m.get('t') == 'hb': S['hb'][m.get('role', '?')] = time.time()
            else: S['seq'] += 1; S['msgs'].append((S['seq'], m)); S['msgs'] = S['msgs'][-500:]
        s._json({'ok': 1})
def lan_ip():
    t = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try: t.connect(('10.255.255.255', 1)); return t.getsockname()[0]
    except Exception: return '127.0.0.1'
    finally: t.close()
if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8790; ip = lan_ip()
    print(f'首頁   ：http://localhost:{port}/index.html\n大螢幕 ：http://localhost:{port}/stage.html\n控台   ：http://localhost:{port}/host.html\n在地人（手機）：http://{ip}:{port}/play.html?me=ams\n訪客（手機）  ：http://{ip}:{port}/play.html?me=khh')
    ThreadingHTTPServer(('0.0.0.0', port), H).serve_forever()
