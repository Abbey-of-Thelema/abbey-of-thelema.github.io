#!/usr/bin/env python3
"""Put every page of the sitemap into the site's own search (/search/).

Adds what is missing and corrects the number in the intro line. Never removes
or rewords an entry. Run it after new pages are in sitemap.xml.
  python3 tools/seo-search.py          add
  python3 tools/seo-search.py --check  only say what is missing
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(ROOT, 'search', 'index.html')
SITE = 'https://abbeyofthelema.com'
SKIP = ('/book/ziusudra/',)  # the book has one entry; its working papers stay behind it
LABELS = {'song-index': 'Song index', 'songs': 'Song', 'house': 'House', 'library': 'Library', 'films': 'Film',
          'antichrist': 'Antichrist room', 'climb': 'Climb', 'tree': 'Tree', 'symbols': 'Symbols', 'videos': 'Video'}

s = open(PAGE, encoding='utf-8').read()
m = re.search(r'(<script type="application/json" id="search-data">)(.*?)(</script>)', s, re.S)
data = json.loads(m.group(2))
have = {x['p'] for x in data}
added = []
for loc in re.findall(r'<loc>(.*?)</loc>', open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()):
    p = loc.replace(SITE, '')
    f = os.path.join(ROOT, p.strip('/'), 'index.html')
    if p in have or p.startswith(SKIP) or not os.path.exists(f):
        continue
    t = open(f, encoding='utf-8').read()
    title = html.unescape(re.search(r'<title>(.*?)</title>', t, re.S).group(1))
    title = re.sub(r'\s*[|·]\s*Abbey of Thelema\s*$', '', title)
    d = re.search(r'<meta name="description" content="(.*?)"', t, re.S)
    first = p.strip('/').split('/')[0]
    added.append({'t': title, 'd': html.unescape(d.group(1)) if d else '',
                  's': LABELS.get(first, first.replace('-', ' ').capitalize()), 'u': p, 'p': p})
print('in search %d, to add %d' % (len(data), len(added)))
for x in added[:200]:
    print('  +', x['p'])
if '--check' not in sys.argv:
    out = json.dumps(data + added, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    s = s[:m.start(2)] + out + s[m.end(2):]
    s = re.sub(r'All \d+ pages and books are listed', 'All %d pages and books are listed' % len(data + added), s)
    open(PAGE, 'w', encoding='utf-8').write(s)
