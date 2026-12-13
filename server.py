"""Run with python3 server.py and open http://localhost:3000."""
import json
import os
import time
from datetime import datetime, timezone
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock
from urllib.request import urlopen
from urllib.parse import urlsplit

ROOT = Path(__file__).parent.resolve()
ASSETS = {'/assets/' + file.name for file in (ROOT / 'assets').iterdir()
          if file.is_file() and not file.is_symlink() and file.suffix in ('.png','.ttf','.txt')}
OUTFITS = {
    'cleveland': 'character_liverromaine',
    'peter': 'character_zebrascramble_bacon',
    'bob': 'character_cyclopsprey',
    'hank': 'character_hedgesprig',
}
lock = Lock()
cache = None

def parse_shop(shop, now):
    data = shop['data']
    if data['date'][:10] != now.date().isoformat() or not data['entries']:
        raise ValueError('Missing or outdated shop')
    ids = set()
    for entry in data['entries']:
        if entry.get('inDate') and datetime.fromisoformat(entry['inDate'].replace('Z','+00:00')) > now:
            continue
        if entry.get('outDate') and datetime.fromisoformat(entry['outDate'].replace('Z','+00:00')) <= now:
            continue
        for item in entry.get('brItems') or []:
            ids.add(item['id'].lower())
    if not ids:
        raise ValueError('Shop contained no Battle Royale items')
    return {'checked': now.isoformat(), 'available': {key: value in ids for key,value in OUTFITS.items()}}

def check():
    global cache
    with lock:
        now = datetime.now(timezone.utc)
        if cache and time.monotonic() - cache[0] < 5 and cache[1]['checked'][:10] == now.date().isoformat():
            return cache[1]
        with urlopen('https://fortnite-api.com/v2/shop',timeout=7) as response:
            result = parse_shop(json.loads(response.read(8 * 1024 * 1024)), datetime.now(timezone.utc))
        cache = (time.monotonic(), result)
        return result

class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('Content-Security-Policy', "default-src 'self'; style-src 'self' 'unsafe-inline'; object-src 'none'; base-uri 'none'; form-action 'none'")
        super().end_headers()

    def do_HEAD(self):
        self.send_error(405)

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == '/shop':
            try:
                payload = json.dumps(check()).encode()
            except Exception as error:
                self.log_error('Shop error: %s',error)
                self.send_error(503)
                return
            self.send_response(200)
            self.send_header('Content-Type','application/json')
            self.send_header('Cache-Control','no-store')
            self.send_header('Content-Length',str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
        elif path in ('/','/index.html','/style.css','/app.js') or path in ASSETS:
            super().do_GET()
        else:
            self.send_error(404)

if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0',int(os.getenv('PORT','3000'))),partial(Handler,directory=ROOT)).serve_forever()
