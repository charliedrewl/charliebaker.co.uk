#!/usr/bin/env python3
"""Build charliebaker.co.uk from the Claude Design pages.

What it does
  Reads the four live pages in _source/pages/ (copied from the Claude Design canvas),
  turns them into the website's pages (/, /about/, /work/, /clients/) at the top of this repo,
  and checks every image and video they use exists in /assets.

How to run (from the top of the repo)
  python3 _tools/build.py

Then commit and push. GitHub Pages publishes the site a minute or two later.
Only the Python standard library is needed.
"""
import datetime
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_source', 'pages')
SITE = 'https://charliebaker.co.uk'

# Images the canvas stores as uploaded "blobs", and the file each one is saved as in /assets/img.
# When a new uploaded image appears on the canvas, download it into assets/img and add it here.
BLOBS = {
    '4f3848cb4ffccf218e6460f1a9e1c9c9': 'avatar.jpg',
    '1740b7ba05e7caac7dec877bb58a08a5': 'charlie.jpg',
    '0a7f4e18ddf22d950d57ea938496620b': 'podcast-dewey-robbins.jpg',
    '43449ee02c19e7ec08edbb0de44d5c33': 'podcast-adam-andrascik.jpg',
    '491bb8fb316ed6bf212f929211415f3c': 'podcast-dimitri-novikov.jpg',
    'd1e9fea1a7bb7bfd0b9b4ea17cfd070e': 'podcast-james-mcdonald.jpg',
}

# Canvas page -> (output file, web address, browser-tab title, search description)
PAGES = {
    'portfolio': ('index.html', '/', 'Charlie Baker · Senior UX & Product Designer',
                  'Charlie Baker, senior UX and product designer. Product design, design systems, marketing sites, UX strategy and brand for PepsiCo, Mozilla, Google Cloud, Disney and more.'),
    'about': ('about/index.html', '/about/', 'About · Charlie Baker',
              'About Charlie Baker: senior UX and product designer, design partner to product and marketing teams for over 13 years.'),
    'work': ('work/index.html', '/work/', 'Work · Charlie Baker',
             'Selected work by Charlie Baker: product design, design systems, marketing sites, UX strategy and brand activations.'),
    'clients': ('clients/index.html', '/clients/', 'Clients · Charlie Baker',
                'Brands Charlie Baker has designed and built for, from first sketch to launch and beyond.'),
}


def build_page(key):
    dst, url, title, desc = PAGES[key]
    s = open(os.path.join(SRC, f'Charlie-Baker-{key}.dc.html'), encoding='utf-8').read()
    for k2, (_, u2, _, _) in PAGES.items():
        s = s.replace(f'Charlie-Baker-{k2}.dc.html', u2)
    for blob, name in BLOBS.items():
        s = s.replace('/_blob/' + blob, '/assets/img/' + name)
    unknown = sorted(set(re.findall(r'/_blob/([0-9a-f]+)', s)))
    s = re.sub(r'(["\'(])\./assets/', r'\1/assets/', s)
    s = re.sub(r'(["\'(])assets/', r'\1/assets/', s)
    s = s.replace('<script src="./support.js"></script>', '<script src="/support.js"></script>')
    used = set(re.findall(r'/assets/([^"\')\s?#]+)', s))
    s = re.sub(r'<title>.*?</title>', '<title>' + title + '</title>', s, count=1)
    s = re.sub(r'<meta name="description"[^>]*>\n?', '', s)
    head = (f'<meta name="description" content="{desc}">\n<link rel="canonical" href="{SITE}{url}">\n'
            f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Charlie Baker">\n<meta property="og:title" content="{title}">\n'
            f'<meta property="og:description" content="{desc}">\n<meta property="og:url" content="{SITE}{url}">\n'
            f'<meta property="og:image" content="{SITE}/assets/img/og.jpg">\n<meta name="twitter:card" content="summary_large_image">\n'
            '<meta name="theme-color" content="#ffffff">\n<link rel="icon" type="image/png" href="/assets/img/favicon.png">\n<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">\n')
    s = s.replace('<script src="/support.js"></script>', head + '<script src="/support.js"></script>', 1)
    tag = '<script src="/cal-embed.js" defer></script>\n'
    s = s.replace('</body>', tag + '</body>', 1) if '</body>' in s else s + tag
    out = os.path.join(ROOT, dst)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    return used, unknown


def main():
    used, unknown = set(), []
    for key in PAGES:
        u, b = build_page(key)
        used |= u
        unknown += b
    missing = sorted(p for p in used if not os.path.exists(os.path.join(ROOT, 'assets', p)))
    today = datetime.date.today().isoformat()
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n' for _, u, _, _ in PAGES.values())
        + '</urlset>\n')
    print(f'Built {len(PAGES)} pages, {len(used)} assets in use.')
    ok = True
    if missing:
        ok = False
        print('MISSING from /assets (copy these from the Claude Design canvas assets folder):')
        for p in missing:
            print('  assets/' + p)
    if unknown:
        ok = False
        print('NEW uploaded images on the canvas (download each into assets/img and add it to BLOBS):')
        for b in sorted(set(unknown)):
            print('  /_blob/' + b)
    if ok:
        print('All good. Commit and push to publish.')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
