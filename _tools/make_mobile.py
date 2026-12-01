#!/usr/bin/env python3
"""Refresh the phone-width (390px) mobile boards from the desktop pages.

Each canvas page has a "· Mobile" board, a copy of the desktop page at phone width.
After changing a desktop page, run this from the top of the repo:

  python3 _tools/make_mobile.py

It rewrites _source/pages/Charlie-Baker-<page>-mobile.dc.html from the desktop file and keeps
each mobile board's current height. If a page got much longer or shorter, pass new heights:

  python3 _tools/make_mobile.py '{"work": 11200}'

Then upload the mobile files to the canvas next to their desktop boards (same file names), and if a
height changed, set that board's "h" in the canvas's project/canvas.json to the same number.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_source', 'pages')
PAGES = ['portfolio', 'about', 'clients', 'work']


def current_height(page):
    p = os.path.join(SRC, f'Charlie-Baker-{page}-mobile.dc.html')
    if os.path.exists(p):
        m = re.search(r'"\$preview":\{"width":390,"height":(\d+)', open(p, encoding='utf-8').read())
        if m:
            return int(m.group(1))
    return 4000


def main():
    heights = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}
    for page in PAGES:
        s = open(os.path.join(SRC, f'Charlie-Baker-{page}.dc.html'), encoding='utf-8').read()
        for other in PAGES:
            s = s.replace(f'Charlie-Baker-{other}.dc.html', f'Charlie-Baker-{other}-mobile.dc.html')
        h = heights.get(page, current_height(page))
        s, n = re.subn(r'("\$preview":\{"width":)\d+(,"height":)\d+', lambda m: m.group(1) + '390' + m.group(2) + str(h), s, count=1)
        if n != 1:
            sys.exit(f'Could not find the board size in Charlie-Baker-{page}.dc.html')
        s = re.sub(r'<title>(.*?)</title>', lambda m: '<title>' + m.group(1) + ' · Mobile</title>', s, count=1)
        s = s.replace('<x-dc>', f'<!-- Mobile view of Charlie-Baker-{page}.dc.html: a copy at phone width (390px). Edit the desktop board; this one is regenerated from it. -->\n<x-dc>', 1)
        open(os.path.join(SRC, f'Charlie-Baker-{page}-mobile.dc.html'), 'w', encoding='utf-8').write(s)
        print(f'Charlie-Baker-{page}-mobile.dc.html  (390 x {h})')


if __name__ == '__main__':
    main()
