# -*- coding: utf-8 -*-
"""Local preview + one-click update endpoint for the Skill Station board.

Run: python server.py [port]   (default 127.0.0.1:8765)
"""
import os, sys, json, threading, subprocess
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import install_skill

BASE = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(BASE, 'skill-station.html')
STATUS = os.path.join(BASE, 'data', 'update_status.json')
INSTALL_STATUS = os.path.join(BASE, 'data', 'install_status.json')
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
lock = threading.Lock()


def run_update(quick=False):
    cmd = [sys.executable, os.path.join(BASE, 'update_board.py')]
    if quick:
        cmd.append('--quick')
    try:
        subprocess.run(cmd, cwd=BASE, check=False)
    except Exception as e:
        print('update subprocess error:', e, flush=True)


class Handler(BaseHTTPRequestHandler):
    def _json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.startswith('/api/status'):
            if os.path.isfile(STATUS):
                self._json(json.load(open(STATUS, encoding='utf-8')))
            else:
                self._json({'ok': None, 'message': 'no update run yet'})
            return
        if self.path.startswith('/api/install-status'):
            if os.path.isfile(INSTALL_STATUS):
                self._json(json.load(open(INSTALL_STATUS, encoding='utf-8')))
            else:
                self._json({'history': []})
            return
        if self.path in ('/', '/skill-station.html'):
            if not os.path.isfile(HTML):
                self.send_error(404, 'skill-station.html missing')
                return
            body = open(HTML, 'rb').read()
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_error(404)

    def do_POST(self):
        if self.path.startswith('/api/update'):
            if not lock.acquire(blocking=False):
                self._json({'started': False, 'busy': True, 'message': '更新正在进行中'}, 409)
                return
            try:
                length = int(self.headers.get('Content-Length', '0') or '0')
                raw = self.rfile.read(length).decode('utf-8', 'replace') if length else ''
                quick = 'quick' in raw.lower()
                threading.Thread(target=lambda: (run_update(quick), lock.release()), daemon=True).start()
                self._json({'started': True, 'mode': 'quick' if quick else 'full'})
            except Exception as e:
                lock.release()
                self._json({'started': False, 'message': str(e)}, 500)
            return
        if self.path.startswith('/api/install'):
            try:
                length = int(self.headers.get('Content-Length', '0') or '0')
                body = json.loads(self.rfile.read(length).decode('utf-8') or '{}') if length else {}
            except Exception as e:
                self._json({'ok': False, 'error': 'bad json: ' + str(e)}, 400)
                return
            items = body.get('skills')
            if items is None:
                items = [{k: body.get(k) for k in ('repo', 'path', 'name')}]
            if not isinstance(items, list) or not items:
                self._json({'ok': False, 'error': 'skills list required'}, 400)
                return
            results = []
            for it in items[:12]:
                if not isinstance(it, dict) or not it.get('repo') or not it.get('path'):
                    results.append({'ok': False, 'error': 'repo and path required'})
                    continue
                results.append(install_skill.install_one(str(it['repo']), str(it['path']), it.get('name')))
            if any(r.get('ok') for r in results):
                subprocess.run([sys.executable, os.path.join(BASE, 'update_board.py'), '--quick'],
                               cwd=BASE, capture_output=True, check=False)
            self._json({'ok': all(r.get('ok') for r in results), 'results': results})
            return
        self.send_error(404)

    def log_message(self, fmt, *args):
        print('[%s] %s' % (self.address_string(), fmt % args), flush=True)


if __name__ == '__main__':
    print(f'Serving Skill Station at http://127.0.0.1:{PORT}/', flush=True)
    ThreadingHTTPServer(('127.0.0.1', PORT), Handler).serve_forever()
