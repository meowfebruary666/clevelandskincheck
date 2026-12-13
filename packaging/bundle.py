"""Bundle only the app and its static assets for offline rendering."""
from base64 import b64encode
from hashlib import sha256
from pathlib import Path

def encode(raw):
    return b64encode(raw).decode('ascii')

def data(name):
    file = Path('assets') / name
    mime = 'font/ttf' if file.suffix == '.ttf' else 'image/png'
    return 'data:' + mime + ';base64,' + encode(file.read_bytes())

html = Path('index.html').read_text().replace('<html lang=', '<html data-bundled lang=')
html = '\n'.join(line for line in html.splitlines() if 'rel="preload"' not in line and '<script src=' not in line)
css = Path('style.css').read_text().replace('assets/fredoka.ttf', data('fredoka.ttf'))
html = html.replace('<link rel="stylesheet" href="style.css">', '<style>'+css+'</style>')
js = Path('app.js').read_text()
js = js.replace('<a href="https://fortnite-api.com/" target="_blank" rel="noopener">fortnite-api</a>', 'fortnite-api')
images = {p.stem:data(p.name) for p in Path('assets').glob('*.png')}
import json
js = 'const images = '+json.dumps(images)+';\n'+js.replace('assets/${key}.png','${images[key]}')
for key in ('cleveland','portrait'):
    html = html.replace('assets/'+key+'.png',images[key])
digest = encode(sha256(js.encode()).digest())
policy = (f"default-src 'none'; script-src 'sha256-{digest}'; style-src 'unsafe-inline'; "
          "img-src data:; font-src data:; connect-src https://fortnite-api.com/v2/shop; "
          "base-uri 'none'; form-action 'none'; object-src 'none'")
html = html.replace('<meta charset="utf-8">', f'<meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="{policy}">')
html = html.replace('</body>', '<script>'+js+'</script></body>')
out = Path('build/web')
out.mkdir(exist_ok=True, parents=True)
(out/'index.html').write_text(html)
(out/'OFL.txt').write_bytes(Path('assets/OFL.txt').read_bytes())
Path('dist').mkdir(exist_ok=True)
