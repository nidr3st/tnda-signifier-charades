#!/usr/bin/env python3
"""最簡區網同步伺服器（只用標準庫，免費、不租主機）。
在 repo 根目錄執行：python3 01_proto-web/tools/server.py  → 大螢幕開 http://localhost:8000/01_proto-web/stage.html
手機（同一個 Wi-Fi）開終端機印出的 http://<筆電IP>:8000/01_proto-web/play.html
伺服器不懂遊戲，只幫忙轉傳：最新 state（大螢幕寫、手機讀）與訊息佇列 msg（手機寫、大螢幕讀）。"""
import json, os, socket, sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
STATE = {'state': '', 'msgs': [], 'seq': 0}
class H(SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
    def end_headers(s): s.send_header('Cache-Control', 'no-store'); super().end_headers()
    def _json(s, o, raw=False):
        b = (o if raw else json.dumps(o)).encode(); s.send_response(200); s.send_header('Content-Type', 'application/json'); s.send_header('Content-Length', str(len(b))); s.end_headers(); s.wfile.write(b)
    def do_GET(s):
        u = urlparse(s.path)
        if u.path == '/api/ping': return s._json({'ok': 1, 'play': f'http://{lan_ip()}:{s.server.server_port}/01_proto-web/play.html'})
        if u.path == '/api/state': return s._json(STATE['state'] or 'null', raw=True)
        if u.path == '/api/msgs':
            since = int(parse_qs(u.query).get('since', ['0'])[0]); return s._json({'seq': STATE['seq'], 'msgs': [m for i, m in STATE['msgs'] if i > since]})
        return super().do_GET()
    def do_POST(s):
        n = int(s.headers.get('Content-Length', 0)); body = s.rfile.read(n).decode()
        if s.path == '/api/state': STATE['state'] = body
        elif s.path == '/api/msg':
            STATE['seq'] += 1; STATE['msgs'].append((STATE['seq'], json.loads(body))); STATE['msgs'] = STATE['msgs'][-500:]
        s._json({'ok': 1})
def lan_ip():
    t = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try: t.connect(('10.255.255.255', 1)); return t.getsockname()[0]
    except Exception: return '127.0.0.1'
    finally: t.close()
if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    print(f'大螢幕：http://localhost:{port}/01_proto-web/stage.html\n控台  ：http://localhost:{port}/01_proto-web/host.html\n造型  ：http://localhost:{port}/01_proto-web/costume.html\n訪客  ：http://localhost:{port}/01_proto-web/visitor.html\n在地人：http://{lan_ip()}:{port}/01_proto-web/local.html\n手機  ：http://{lan_ip()}:{port}/01_proto-web/play.html'); ThreadingHTTPServer(('0.0.0.0', port), H).serve_forever()
