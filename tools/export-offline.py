#!/usr/bin/env python3
"""Export an independent, single-file HTML deck, including the two local brand logos."""
from pathlib import Path
import argparse
import base64
import json
import mimetypes
import re

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output', nargs='?', default=None)
parser.add_argument('--demo', action='store_true', help='Export the six-slide seminar example')
args = parser.parse_args()
output = Path(args.output or root / ('seminar-offline.html' if args.demo else 'prezentare-offline.html')).expanduser().resolve()
assets = root / 'docs' / 'assets'
source = 'seminar-exemplu.md' if args.demo else 'slide-uri.md'
page = 'seminar-exemplu.html' if args.demo else 'index.html'
html = (root / 'docs' / 'prezentare' / page).read_text(encoding='utf-8')
brand = {}
for image in (assets / 'brand').iterdir():
    if image.is_file():
        mime = mimetypes.guess_type(image.name)[0] or 'application/octet-stream'
        brand[image.name] = 'data:' + mime + ';base64,' + base64.b64encode(image.read_bytes()).decode('ascii')

def inline_brand(text):
    return re.sub(r'(?:\.\./assets/)?brand/([\w.-]+)', lambda match: brand.get(match[1], match[0]), text)

def js_json(value):
    return json.dumps(value, ensure_ascii=False).replace('<', '\\u003c').replace('>', '\\u003e')

html = inline_brand(html)
for css in ('base.css', 'deck.css'):
    html = html.replace(f'<link rel="stylesheet" href="../assets/{css}">', '<style>\n' + inline_brand((assets/css).read_text(encoding='utf-8')) + '\n</style>')
markdown = (root / 'docs' / 'prezentare' / source).read_text(encoding='utf-8')
html = html.replace('<script src="../assets/site.js"></script>', '<script>window.CDA_OFFLINE=true;window.CDA_BRAND='+js_json(brand)+';window.CDA_EMBEDDED_MARKDOWN='+js_json(markdown)+';</script>\n<script>\n'+(assets/'site.js').read_text(encoding='utf-8')+'\n</script>')
html = html.replace('<script src="../assets/deck.js"></script>', '<script>\n'+(assets/'deck.js').read_text(encoding='utf-8')+'\n</script>')
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(html, encoding='utf-8')
print(output)
