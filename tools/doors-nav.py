#!/usr/bin/env python3
"""The seven doors on every page (Mother, Dec 25, 2026).

Puts the front page's tarot directory, small, on every page that has the room bar:
  - one line under the room bar ("The seven doors") that opens the seven cards
  - the same seven cards above the footer
Only adds. It writes between its own markers and touches nothing else, never a page's <head>.
Safe to run again at any time: it takes its old blocks out first, then puts fresh ones in.

Run from the repo root:  python3 tools/doors-nav.py          (write)
                         python3 tools/doors-nav.py --check  (report only)
                         python3 tools/doors-nav.py --remove (take every block out)

Left alone on purpose: the front page (it has the full directory), /climb/ (his Tree),
the Chesed and Geburah rooms and the book reader (their own layouts), and pages that only redirect.
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOP = ('<!-- doors-nav:top -->', '<!-- /doors-nav:top -->')
FOOT = ('<!-- doors-nav:foot -->', '<!-- /doors-nav:foot -->')
CSS = '<link rel="stylesheet" href="/assets/doors-nav.css?v=2">'
SKIP = {'index.html', 'climb/index.html', 'climb/chesed/index.html', 'climb/geburah/index.html',
        'book/ziusudra/index.html'}
SKIP_DIRS = ('design-board/',)

DOORS = [  # key, card file, numeral and card, label, one line, address (the front page's own words)
    ('decodes', '05-hierophant', 'V, The Hierophant', 'Decodes', 'Every song and film decode, in full, newest first', '/decodes/'),
    ('sheets', '11-justice', 'XI, Justice', 'Score sheets', 'Songs weighed line by line by the house', '/score-sheets/'),
    ('library', '02-high-priestess', 'II, The High Priestess', 'The Library', 'Free books of Crowley, the A&there4;A&there4; and the O.T.O.', '/library/'),
    ('climb', '00-fool', '0, The Fool', 'The climb', 'Walk the Tree from the ground floor up', '/climb/'),
    ('house', '03-empress', 'III, The Empress', 'The house', 'The house and its journals', '/house/'),
    ('videos', '19-sun', 'XIX, The Sun', 'Videos', 'The music videos and his YouTube record', '/videos/'),
    ('antichrist', '20-judgement', 'XX, Judgement', 'Antichrist', 'His accounts, best posts and best videos', '/antichrist/'),
]
MORE = [('Start here', '/start/'), ('Search', '/search/'), ('The Tree', '/tree/'), ('Journals', '/house/journals/'),
        ('The Book', '/book/ziusudra/'), ('Films', '/films/'), ('The workshop', '/workshop/'), ('About the Abbey', '/about/'),
        ('The front door', '/')]
HOUSE_OWN = {'journals', 'now', 'conquest', 'war', 'famine', 'death', 'editor', 'corrections', 'debate-hall', 'waiting-list'}


def where(rel):
    """Which door a page is behind, from its address."""
    p = '/' + rel[:-len('index.html')] if rel.endswith('index.html') else '/' + rel
    if p.startswith('/score-sheets/') or 'score-sheet' in p:
        return 'sheets'
    if p.startswith('/house/'):
        parts = p.strip('/').split('/')
        return 'sheets' if len(parts) > 1 and parts[1] not in HOUSE_OWN else 'house'
    if p.startswith('/journals/'):
        return 'house'
    for key, pre in (('decodes', ('/decodes/', '/songs/', '/films/')), ('library', ('/library/',)),
                     ('climb', ('/climb/', '/tree/')), ('videos', ('/videos/', '/tiktok/', '/workshop/')), ('antichrist', ('/antichrist/',))):
        if p.startswith(pre):
            return key
    return ''


def seven(here):
    out = ['<ol class="dn-seven">']
    for key, img, card, label, line, href in DOORS:
        cur = ' aria-current="true"' if key == here else ''
        out.append('<li><a href="%s"%s><img src="/assets/doors/nav/%s.webp" alt="" width="66" height="112" loading="lazy" decoding="async">'
                   '<span class="dn-tx"><span class="t">%s</span><b>%s</b><span class="d">%s</span>%s</span></a></li>' % (
                       href, cur, img, card, label, line, '<span class="dn-here">You are here</span>' if cur else ''))
    out.append('</ol>')
    out.append('<p class="dn-more"><span>Also:</span> ' + ' '.join('<a href="%s">%s</a>' % (h, t) for t, h in MORE) + '</p>')
    return ''.join(out)


def top_block(here, css):
    return (TOP[0] + (css and CSS) + '<details class="dnav dnav-top"><summary>'
            '<img class="dn-fan" src="/assets/doors/nav/seven.webp" alt="" width="158" height="34" decoding="async">'
            '<span>The seven doors</span></summary><nav class="dn-in" aria-label="The seven doors">' + seven(here) + '</nav></details>' + TOP[1])


def foot_block(here, css):
    return (FOOT[0] + (css and CSS) + '<nav class="dnav dnav-foot" aria-label="The Tree and its doors"><div class="dn-in">'
            '<h2>The Tree and its doors</h2><p class="dn-lede">Seven cards, seven doors. Every page of the Abbey is behind one of them.</p>'
            + seven(here) + '</div></nav>' + FOOT[1] + '\n')


def strip(s):
    s = re.sub(re.escape(TOP[0]) + r'.*?' + re.escape(TOP[1]), '', s, flags=re.S)
    s = re.sub(re.escape(FOOT[0]) + r'.*?' + re.escape(FOOT[1]) + r'\n?', '', s, flags=re.S)
    return s


def place(rel, s):
    base = strip(s)
    if 'http-equiv="refresh"' in base or rel in SKIP or rel.startswith(SKIP_DIRS):
        return base, ''
    here = where(rel)
    climb = bool(re.search(r'<body class="climb', base))
    out, did = base, []
    m = re.search(r'<nav class="main"[^>]*>.*?</nav>', out, flags=re.S)
    if m and not climb:
        out = out[:m.end()] + top_block(here, CSS) + out[m.end():]
        did.append('top')
    f = out.find('<footer')
    has_frame = bool(m) or 'class="top frame"' in base
    if f > -1 and has_frame and not climb:
        out = out[:f] + foot_block(here, '' if did else CSS) + out[f:]
        did.append('foot')
    elif climb and m:
        # a sphere room: the seven doors go under the room, above the band at the foot
        i = out.rfind('<div class="band"></div>')
        j = out.find('</main>')
        if i > j > -1:
            out = out[:i] + foot_block(here, CSS) + out[i:]
            did.append('foot')
    return out, '+'.join(did)


def main():
    remove = '--remove' in sys.argv
    check = '--check' in sys.argv
    pages = sorted(set(glob.glob(os.path.join(ROOT, '**', 'index.html'), recursive=True)) | {os.path.join(ROOT, '404.html')})
    n = {'top+foot': 0, 'foot': 0, 'top': 0, '': 0}
    changed, left = 0, []
    for f in pages:
        rel = os.path.relpath(f, ROOT)
        s = open(f, encoding='utf-8').read()
        new, did = (strip(s), '') if remove else place(rel, s)
        assert strip(new) == strip(s), rel          # nothing but our own blocks moved
        assert new[:new.find('</head>')] == s[:s.find('</head>')], rel   # the head is not ours
        n[did] = n.get(did, 0) + 1
        if not did and 'http-equiv="refresh"' not in s:
            left.append(rel)
        if new != s:
            changed += 1
            if not check:
                open(f, 'w', encoding='utf-8').write(new)
    print('pages %d: top and foot %d, foot only %d, redirects and left alone %d; files %s %d' % (
        len(pages), n['top+foot'], n['foot'], n[''], 'that would change' if check else 'changed', changed))
    print('left alone (not redirects):', left)


if __name__ == '__main__':
    main()
