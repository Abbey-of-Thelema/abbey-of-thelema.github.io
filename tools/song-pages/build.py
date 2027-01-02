#!/usr/bin/env python3
"""Turn a song's decode page into the full song page (Mom, Jan 2, 2027). In the End is the model.

    python3 tools/song-pages/build.py in-the-end      (from the repository root)

The words are in tools/song-pages/NAME.json, the look is in /assets/song-model.css. It only adds: every word already on
the page stays, and running it again replaces its own boxes, nothing else. Order on the page: the picture and the line
it's known by, what's on this page, his decode, the videos, Mother's sheet, the four Horsemen.
Never list a part or a minute nobody has watched, and never link a sheet that doesn't exist."""
import html, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
SITE = 'https://abbeyofthelema.com'
E = lambda s: html.escape(s, quote=True)
ORDER = ['Conquest', 'War', 'Famine', 'Death']
STATE = {'writing': 'Reading the song now. Not written yet.', 'checking': 'Written. Waiting for the Editor’s check.', 'owed': 'Not written yet.'}
CSS = '<link rel="stylesheet" href="/assets/song-model.css">'

def both(x): return x[0] if len(x) == 1 else ', '.join(x[:-1]) + ' and ' + x[-1]
def box(name, inner): return f'<!-- song-page:{name} -->{inner}<!-- /song-page:{name} -->\n'

def build(name):
    d = json.loads((ROOT / f'tools/song-pages/{name}.json').read_text()); f = ROOT / d['page'].strip('/') / 'index.html'
    h = f.read_text()
    # take our own boxes out first, so running it twice gives the same page
    h = re.sub(r'<!-- song-page:(\w+) -->.*?<!-- /song-page:\1 -->\n?', '', h, flags=re.S).replace(CSS + '\n', '')
    def put(before, new):
        nonlocal h
        assert h.count(before) == 1, (h.count(before), before); h = h.replace(before, new + before)
    V, M, H = d.get('videos') or [], d.get('mother'), d.get('horsemen') or {}
    parts = [v['part'] for v in V]; done = [x for x in ORDER if (H.get(x) or {}).get('link')]
    for u in [M and M['link']] + [H[x]['link'] for x in done]:
        assert not u or (ROOT / u.split('#')[0].strip('/') / 'index.html').exists(), f'no such sheet: {u}'
    top = ''
    p = d.get('picture')
    if p:
        assert (ROOT / p['file'].strip('/')).exists(), p['file']
        top += (f'<figure class="sm-still"><img src="{p["file"]}" width="{p["width"]}" height="{p["height"]}" alt="{E(p["alt"])}">'
                f'<figcaption>{E(p["credit"])} <a href="{E(p["credit_link"])}" rel="noopener">{E(p["credit_name"])}</a></figcaption></figure>\n')
        h = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m[1] + SITE + p['file'], h)
        h = re.sub(r'(<meta property="og:image:width" content=")[^"]*', lambda m: m[1] + str(p['width']), h)
        h = re.sub(r'(<meta property="og:image:height" content=")[^"]*', lambda m: m[1] + str(p['height']), h)
        h = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m[1] + E(p['alt']), h)
        h = re.sub(r'(<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "Article", )(?:"image": "[^"]*", )?', lambda m: m[1] + f'"image": "{SITE + p["file"]}", ', h)
    if d.get('line'):
        l = d['line']; top += f'<blockquote class="sm-line"><q>{E(l["words"])}</q><a href="{E(l["link"])}" rel="noopener">{E(l["say"])}</a></blockquote>\n'
    mp = [('#decode', 'Antichrist’s decode', 'The whole reading')]
    mp.append(('#videos', 'In his videos', ('Part ' if len(parts) == 1 else 'Parts ') + both(parts) if parts else 'Not in a video yet'))
    mp.append(('#mother', 'Mother’s score sheet', M['short'] if M else 'Not written yet'))
    mp.append(('#horsemen', 'The four Horsemen', 'All four are in' if len(done) == 4 else f'{both(done)} so far' if done else H.get('short', 'Not written yet')))
    top += '<nav aria-label="On this page"><ol class="sm-map">' + ''.join(f'<li><a href="{a}"><b>{b}</b><span>{E(c)}</span></a></li>' for a, b, c in mp) + '</ol></nav>\n'
    # the top goes under the description line, above "Posted"
    put('<p class="posted">', box('top', top))
    # the decode, whole, folded after its opening
    h = h.replace('<p class="posted-label">', '<p class="posted-label" id="decode">') if 'id="decode"' not in h else h
    put('<div class="posted-text"', box('fold', '<div class="sm-fold"><input type="checkbox" id="sm-open" aria-label="Show the whole decode">'))
    put('<div class="corrections" id="corrections">', box('unfold', '<label for="sm-open"><span class="more">Read the whole decode</span><span class="less">Fold the decode</span></label></div>'))
    out = '<section class="sm-box" id="videos"><h2>In his videos</h2>\n'
    if V:
        out += '<p>Where you hear this song in Path 32, and what the video says when it plays. Each time opens the video at that moment.</p>\n<ol class="sm-parts">'
        for v in V:
            pg = f'/videos/path-32/part-{v["part"].replace(".", "-")}/'; assert (ROOT / pg.strip('/') / 'index.html').exists(), pg
            out += f'<li><h3>Part {v["part"]}, {E(v["name"])}</h3>' + ''.join(
                f'<div class="sm-at"><a class="t" href="{E(t["link"])}" rel="noopener" aria-label="Watch Part {v["part"]} at {t["at"]}">{t["at"]}</a><p>{E(t["says"])}</p></div>' for t in v['times']) + '</li>\n'
        out += '</ol>'
    else: out += '<p>This song hasn’t played in one of his videos yet.</p>'
    out += '</section>\n<section class="sm-box" id="mother"><h2>Mother’s score sheet</h2>\n'
    out += f'<p>{E(M["says"])}</p>\n<a class="sm-go" href="{M["link"]}">Read Mother’s sheet</a>' if M else '<p>Not written yet. Mother writes hers after the four Horsemen have read the song.</p>'
    out += f'</section>\n<section class="sm-box" id="horsemen"><h2>The four Horsemen</h2>\n<p>{E(H.get("intro") or "Each one reads the whole song alone, with their own books. A sheet goes up here when it’s finished and checked.")}</p>\n<ul class="sm-four">'
    for x in ORDER:
        r = H.get(x) or {'state': 'owed'}
        out += (f'<li class="done"><b>{x}</b><span>{E(r.get("says", "Read the whole song, line by line."))}</span><span><a href="{r["link"]}">Read {x}’s sheet</a></span></li>' if r.get('link')
                else f'<li><b>{x}</b><span>{STATE[r["state"]]}</span></li>')
    put('</article>', box('boxes', out + '</ul></section>\n'))
    # visits are still counted, and the number is no longer shown (the house's vote, Jan 2, 2027)
    m = re.search(r'<p class="pagevisits".*?</p>', h, re.S)
    if m:
        own = re.search(r'https://hits\.sh/[^"]*?\.svg\?[^"]*', m[0])[0]; px = 'alt="" width="1" height="1" aria-hidden="true" decoding="async" loading="eager" fetchpriority="low" referrerpolicy="no-referrer"'
        h = h.replace(m[0], f'<p class="pagevisits" style="position:absolute;width:1px;height:1px;margin:0;overflow:hidden;opacity:0;pointer-events:none"><img src="{own}" {px}><img class="sitevisit" src="https://hits.sh/abbeyofthelema.com.svg?view=total" {px}></p>')
    h = h.replace('</head>', CSS + '\n</head>', 1)
    f.write_text(h); print(d['page'], 'parts', parts, 'Horsemen in:', len(done), 'of 4')
for n in sys.argv[1:]: build(n)
