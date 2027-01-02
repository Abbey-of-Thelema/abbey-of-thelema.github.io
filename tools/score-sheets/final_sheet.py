#!/usr/bin/env python3
"""Build the final score sheet pages (one per song, by Mother) from tools/score-sheets/final/*.txt.

    python3 tools/score-sheets/final_sheet.py            build every sheet in final/
    python3 tools/score-sheets/final_sheet.py NAME ...   build only these

The text files hold the words; this holds the look. The frame (top bar, seven doors, foot) is copied from
FRAME so a new page always matches the rest of the site. `decode:` empty in a text file = waiting for his decode."""
import html, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'tools/score-sheets/final'
FRAME = ROOT / 'songs/queen/bohemian-rhapsody-score-sheet/index.html'
SITE = 'https://abbeyofthelema.com'
LABEL = {'aha': 'A-HA', 'says': 'The book says it', 'corr': 'Correspondence', 'ours': 'Our reading',
         'poss': 'Possible', 'weak': 'Weak', 'contra': 'Contrast'}
KIND = {'tree': 'Tree', 'card': 'Card', 'book': 'Book', 'count': 'The words'}
XY = {1: (160, 34), 2: (268, 112), 3: (52, 112), 4: (268, 218), 5: (52, 218), 6: (160, 262), 7: (268, 358),
      8: (52, 358), 9: (160, 430), 10: (160, 552)}
EDGES = '1-2 1-3 1-6 2-3 2-6 2-4 3-6 3-5 4-5 4-6 4-7 5-6 5-8 6-7 6-9 6-8 7-8 7-9 7-10 8-9 8-10 9-10'.split()
BOOKS = [  # words that name a book in a find -> Library page
 (r'\b777\b', 'liber-777-1909', '777 (Liber 777)'), (r'Liber AL|Book of the Law', 'liber-legis-1913', 'Liber AL vel Legis (The Book of the Law)'),
 (r'Waite', 'the-pictorial-key-to-the-tarot', 'The Pictorial Key to the Tarot'), (r'Gospel of Thomas|\bThomas,? \d', 'gospel-of-thomas-mattison', 'The Gospel of Thomas'),
 (r'Wake World|Konx Om Pax', 'konx-om-pax', 'Konx Om Pax (The Wake World)'), (r'Kybalion', 'the-kybalion', 'The Kybalion'),
 (r'Kwang Tze|butterfly', 'writings-of-kwang-tze-legge-1891', 'The Writings of Kwang Tze'), (r'Tao Teh King|Tao Te', 'tao-te-ching-legge-1891', 'The Tao Teh King'),
 (r'Magick in Theory', 'magick-in-theory-and-practice', 'Magick in Theory and Practice'), (r'Book Four|Book 4', 'book-four-part-ii-1913', 'Book Four, Part II'),
 (r'Liber HHH', 'liber-hhh-1911', 'Liber HHH'), (r'Koran', 'the-koran-rodwell-1876', 'The Koran'), (r'Golden Bough', 'the-golden-bough-1890', 'The Golden Bough'),
 (r'Hamlet', 'hamlet', 'Hamlet'), (r'William James|Varieties', 'the-varieties-of-religious-experience', 'The Varieties of Religious Experience'),
 (r'Yi King', 'sacred-books-of-the-east-16-yi-king', 'The Yi King'), (r'Tannh', 'tannhauser-1907', 'Tannhäuser'),
 (r'Kabbalah Unveiled', 'the-kabbalah-unveiled', 'The Kabbalah Unveiled'), (r'Dhammapada', 'sacred-books-of-the-east-10-1-dhammapada', 'The Dhammapada'),
 (r'Bhagavad|Gita', 'sacred-books-of-the-east-08-bhagavadgita', 'The Bhagavadgîtâ'), (r'Siva Samhita', 'the-siva-samhita-1914', 'The Siva Samhita'),
 (r'Raja Yoga', 'raja-yoga', 'Raja Yoga'), (r'Hatha Yoga', 'hatha-yoga-pradipika', 'The Hatha Yoga Pradipika'), (r'Book of Lies', 'book-of-lies-1913', 'The Book of Lies'),
 (r'Liber Resh', 'liber-resh-1911', 'Liber Resh'), (r'Transcendental Magic|L[ée]vi', 'transcendental-magic', 'Transcendental Magic'),
 (r'Abramelin', 'sacred-magic-of-abramelin-the-mage', 'The Sacred Magic of Abramelin the Mage'), (r'Goetia', 'goetia-1904', 'The Goetia'),
 (r'\bMeno\b', 'meno', 'Meno'), (r'Gospel of Philip', 'gospel-of-philip-mattison', 'The Gospel of Philip'), (r'Liber LXV|Heart Girt', 'liber-lxv-1909', 'Liber LXV'),
 (r'Vision and the Voice', 'vision-and-the-voice-1911', 'The Vision and the Voice')]

E = lambda s: html.escape(s, quote=False)
def rich(s):
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', E(s))
    return s.replace('A∴A∴', 'A&there4;A&there4;')
def paras(ls): return ''.join(f'<p>{rich(x)}</p>\n' for x in ls)
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

def since(d):
    import datetime; x = datetime.date.fromisoformat(d); return f'{x:%B} {x.day}, {x.year}'

def parse(path):
    head, secs, cur = {}, [], None
    for raw in path.read_text().splitlines():
        s = raw.strip()
        if not s: continue
        if s.startswith('== '):
            k, _, t = s[3:].partition('|'); cur = (k.strip(), t.strip(), []); secs.append(cur)
        elif cur is None:
            k, _, v = s.partition(':'); head[k.strip()] = v.strip()
        else: cur[2].append(s)
    return head, secs

def split_credit(ls):
    c = [x[7:].strip() for x in ls if x.startswith('credit:')]
    return [x for x in ls if not x.startswith('credit:')], (f'<p class="cred">Found by: {rich(c[0])}</p>\n' if c else '')

def tree(route, lit, alt):
    line = lambda e: '<line x1="%d" y1="%d" x2="%d" y2="%d"/>' % (*XY[int(e.split('-')[0])], *XY[int(e.split('-')[1])])
    for e in route.split():
        a, b = sorted(map(int, e.split('-')))
        assert f'{a}-{b}' in EDGES, f'no path {e} on the Tree'
    o = f'<svg viewBox="0 0 320 602" role="img" aria-label="{html.escape(alt)}" focusable="false"><g stroke="rgba(226,184,74,.30)" stroke-width="10" stroke-linecap="round">'
    o += ''.join(map(line, EDGES)) + '</g><g stroke="#f3c34f" stroke-width="26" stroke-linecap="round">' + ''.join(map(line, route.split())) + '</g>'
    on = set(map(int, lit.split()))
    for n, (x, y) in XY.items():
        o += (f'<circle cx="{x}" cy="{y}" r="40" fill="#f3c34f" stroke="#fff3c4" stroke-width="10"/>' if n in on else
              f'<circle cx="{x}" cy="{y}" r="30" fill="#0b1024" stroke="rgba(226,184,74,.55)" stroke-width="9"/>')
    return o + '</svg>'

def find(s):
    p = [x.strip() for x in s[2:].split(' | ')]
    assert len(p) >= 3, s
    *grades, kind = p[0].split()
    assert all(g in LABEL for g in grades) and kind in KIND, p[0]
    pills = ''.join(f'<span class="pill {g}">{LABEL[g]}</span>' for g in grades)
    nc = ' Quoted as the house has it. The book isn\'t in our Library.' if len(p) > 3 and p[3] == 'nc' else ''
    return grades, kind, (f'<li class="find" data-g="{" ".join(grades)}"><div class="row">{pills}<span class="kind">{KIND[kind]}</span></div>'
            + (f'<p>{rich(p[1])}</p></li>\n' if p[2] == '-' else f'<p>{rich(p[1])} <span class="cred">({rich(p[2])}.{nc})</span></p></li>\n'))  # "-" = the sheet's own author, no name needed

def build(path):
    h, secs = parse(path); S = {k: (t, ls) for k, t, ls in secs}
    song, artist, url, dec = h['song'], h['artist'], h['url'], h.get('decode', '')
    n = {'all': 0, 'aha': 0, 'books': 0}; body = []; nav = []
    def sec(title, inner, id_, short=None):
        nav.append((id_, short or title)); body.append(f'<h2 class="sec" id="{id_}">{E(title)}</h2>\n{inner}')
    card = lambda x, c='': f'<div class="card{c}">\n{x}</div>\n'
    # line by line first, so the counts are known
    entries, cur = [], None
    for s in S['lines'][1]:
        if s.startswith('@ '): cur = {'t': s[2:], 'f': []}; entries.append(cur)
        elif s.startswith('- '): cur['f'].append(s)
        else:
            k, _, v = s.partition(':'); assert k in ('who', 'hear', 'p', 'i', 'sung', 'fold'), s; cur[k] = v.strip()
    # optional entry line, "sung: a few of the words as she sings them". Entries that have it go first, in song order,
    # with the sung words on top. The rest fold into one closed box under them.
    # optional head line, "form: 2" (the song page model, Jan 2, 2027): every entry must have its sung words, the A-HA lines
    # lead, each card starts with its strongest find, "fold: yes" puts an entry in the closed box, and "line 9" is a link to it.
    f2 = h.get('form') == '2'; RANK = ['aha', 'says', 'corr', 'ours', 'contra', 'poss', 'weak']
    top, more, rest = '', '', ''
    for e in entries:
        ln, _, kw = e['t'].partition('|'); out = ''; ranked = []
        for f in e['f']:
            g, k, li = find(f); out += li; ranked.append((6 if 'weak' in g else min(map(RANK.index, g)), li)); n['all'] += 1; n['aha'] += 'aha' in g; n['books'] += 'says' in g
        if f2: out = ''.join(li for _, li in sorted(ranked, key=lambda x: x[0]))
        one = (f'<div class="card" id="{slug(ln)}">\n<p class="ln">{E(ln.strip())}</p>\n<p class="lyric{" sung" if f2 else ""}">{"“" + E(e["sung"]) + "”" if e.get("sung") else E(kw.strip())}</p>\n'
                  f'<p class="who">Who: {rich(e["who"])}</p>\n' + (f'<p class="hear">{rich(e["hear"])}</p>\n' if e.get('hear') else '') +
                  f'<div class="pi"><span class="lab">Profane</span><span>{rich(e["p"])}</span><span class="lab">Initiate</span><span>{rich(e["i"])}</span></div>\n'
                  + (f'<ol class="finds">\n{out}</ol>\n' if out else '') + '</div>\n')
        if e.get('fold') or not e.get('sung'): rest += one
        elif f2 and not any(f[2:].startswith('aha') for f in e['f']): more += one
        else: top += one
    if f2:  # every entry must show the words it rests on
        bare = [e['t'] for e in entries if not e.get('sung')]; assert not bare, f'no sung words on: {bare}'
        lead = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', rich(h['lead']))
        lines = top + f'<h3 class="tier">{rich(h["more"])}</h3>\n' + more + f'<details class="rest"><summary>{rich(h["rest"])}</summary>\n{rest}</details>\n'
    else:
        strong = sum(1 for e in entries if e.get('sung'))
        lines = top + (f'<details class="rest"><summary>The other {len(entries) - strong} entries, still being worked on</summary>\n{rest}</details>\n' if top and rest else rest)
        lead = (f'These {strong} have the most under them, in the order she sings them. Her words are on top. Then what anyone hears, then what the Tree hears.' if top else
            'Each line is shown by its number and a key word or two, so you can follow along with the lyrics.')
    sec('The reading', card(paras(S['reading'][1])), 'reading', 'Reading')
    ls, c = split_credit(S['big'][1]); sec('The big A-HA', card(paras(ls) + c, ' bigone'), 'big')
    dl = lambda ls: '<dl class="facts">' + ''.join('<dt>%s</dt><dd>%s</dd>\n' % tuple(rich(x.strip()) for x in s.split(' | ', 1)) for s in ls) + '</dl>\n'
    sec('The song', card(dl(S['facts'][1])), 'facts')
    sec('Line by line', f'<p class="note">{lead}</p>\n' + lines, 'lines')
    for k in ('voices', 'senses', 'you', 'screen'):
        if k not in S: continue
        t, ls = S[k]; ls, c = split_credit(ls)
        if k == 'voices':
            cl = [x[6:].strip() for x in ls if x.startswith('close:')]; ls = [x for x in ls if not x.startswith('close:')]
            inner = '<ol class="plain">' + ''.join(f'<li>{rich(x)}</li>\n' for x in ls) + '</ol>\n' + paras(cl) + c
        else: inner = paras(ls) + c
        sec(t or 'On screen', card(inner), k, {'voices': 'The proofs', 'senses': 'The words', 'you': 'Who is the you?', 'screen': 'On screen'}[k])
    sec('The climb', card(dl(S['climb'][1])), 'climb')
    out = '<p class="note">The song holds both. We don\'t pick one for you.</p>\n'
    for s in S['endings'][1]:
        a, b, c = [x.strip() for x in s.split(' | ')]; out += card(f'<h3>{rich(a)}</h3><p>{rich(b)}</p>' + ('' if c == '-' else f'<p class="cred">({rich(c)})</p>') + '\n')
    sec('Two endings', out, 'endings')
    ul = lambda ls: '<ul class="plain">' + ''.join(f'<li>{rich(x)}</li>\n' for x in ls) + '</ul>\n'
    sec('Who found what', card(dl(S['found'][1])), 'found')
    sec('What we dropped, and why', card(ul(S['dropped'][1])), 'dropped', 'Dropped')
    sec('What we don\'t know', card(ul(S['unknown'][1])), 'unknown', 'Not known')
    links = ''
    if dec: links += f'<a href="{dec}">Read Antichrist\'s decode</a>'
    for s in S['links'][1]:
        a, u = [x.strip() for x in s.split(' | ')]; p = u.split('#')[0]
        assert (ROOT / p.strip('/') / 'index.html').exists(), u
        if u != dec: links += f'<a href="{u}">{E(a)}</a>'
    sec('The sheets behind this one', f'<div class="links">{links}<a href="/score-sheets/">All score sheets</a></div>\n', 'sheets', 'House sheets')
    state = (f'<p class="state"><span><b>Antichrist has decoded this song.</b> <a href="{dec}">Read his decode</a>. It comes first. This is the score sheet under it.</span></p>' if dec else
             '<p class="state"><span><b>Waiting for Antichrist\'s decode.</b> This is the final score sheet. His reading comes next, and it will go above this one.</span></p>')
    # optional head line, "video: text with [words](address) in it": a second box, under the state
    vid = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', rich(h['video'])) if h.get('video') else ''
    vid = vid.replace('<a href="http', '<a rel="noopener" href="http')
    if vid: state += f'\n<p class="state"><span>{vid}</span></p>'
    # optional head line, "lede:", for a sheet that wasn't built from the four Horsemen's sheets
    lede = rich(h.get('lede') or 'All four Horsemen scored this song. Mother worked from their sheets, checked the quotes against the books in our Library and wrote this one: {all} finds, line by line, {aha} of them A-HAs.').replace('{all}', str(n['all'])).replace('{aha}', str(n['aha']))
    hero = (f'<div class="hero"><span class="tag">Final score sheet</span><h1>{E(song)}</h1><p class="by">{E(artist)} · {E(h["album"])} ({h["year"]})</p>\n{state}\n'
        f'<div class="glancebox">{tree(h["route"], h["lit"], h["routealt"])}<dl class="facts"><dt>Way in</dt><dd>{rich(h["gate"])}</dd><dt>Where it goes</dt><dd>{rich(h["lands"])}</dd>'
        f'<dt>Where it stops</dt><dd>{rich(h["stops"])}</dd><dt>The higher self</dt><dd>{rich(h["self"])}</dd></dl></div>\n'
        f'<p class="lede" style="margin-top:14px">{lede}</p>\n'
        '<p class="lab">The grades</p><div class="key">' + ''.join(f'<span class="pill {k}">{v}</span>' for k, v in LABEL.items()) + '</div>\n'
        '<p class="note"><b>The book says it</b> means those words are in that book. Tying them to the song is always our reading. <b>Profane</b> is what anyone hears. <b>Initiate</b> is what the Tree hears.</p></div>\n')
    if f2:
        at = {}
        for e in entries:
            ln = e['t'].partition('|')[0].strip(); q = list(map(int, re.findall(r'\d+', ln)))
            for x in range(q[0], q[-1] + 1): at[x] = slug(ln)
        link = lambda m: re.sub(r'\d+', lambda d: f'<a class="to" href="#{at[int(d[0])]}">{d[0]}</a>', m[0])
        body = [re.sub(r'\blines? \d+(?:(?:, | and | to )(?:line )?\d+)*(?![^<]*</summary)', link, x) for x in body]
    jump = '<nav class="jump" aria-label="On this page">' + ''.join(f'<a href="#{i}">{E(t)}</a>' for i, t in nav) + '</nav>\n'
    text = re.sub(r'<[^>]+>', ' ', ''.join(body))
    cites = [(s, t) for pat, s, t in BOOKS if re.search(pat, text)]
    for s, _ in cites: assert (ROOT / 'library' / s / 'index.html').exists(), s
    cite = '<div class="libcites"><h2>Free books in our Library cited here</h2><ul>' + ''.join(f'<li><a href="/library/{s}/">{E(t)}</a></li>' for s, t in cites) + '</ul></div>\n'
    main = ('<main id="main" class="wrap">\n<div class="sheet">\n' + hero + jump + ''.join(body) + '</div>\n<p class="small credit">Built by Mother (Claude)</p>\n' + cite + '</main>')
    page = FRAME.read_text()
    title = f'What Does {song} by {artist} Mean? The Final Score Sheet | Abbey of Thelema'
    full = SITE + url; desc = html.escape(h['desc'])
    page = re.sub(r'<main id="main".*?</main>', lambda m: main, page, flags=re.S)
    page = re.sub(r'<title>.*?</title>', lambda m: f'<title>{E(title)}</title>', page)
    page = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m[1] + html.escape(title), page)
    page = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m[1] + desc, page)
    # optional head line, "share: /assets/share/songs/x.jpg | what the picture shows": the song's own 1200x630 share picture
    share = SITE + '/assets/share/abbey-of-thelema.jpg'
    if h.get('share'):
        pic, alt = [x.strip() for x in h['share'].split('|', 1)]
        assert (ROOT / pic.strip('/')).exists(), pic
        share = SITE + pic
        page = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m[1] + share, page)
        page = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m[1] + html.escape(alt), page)
    old = SITE + '/songs/queen/bohemian-rhapsody-score-sheet/'
    page = page.replace(f'<link rel="canonical" href="{old}">', f'<link rel="canonical" href="{full}">').replace(f'og:url" content="{old}"', f'og:url" content="{full}"')
    ld = [{'@context': 'https://schema.org', '@type': 'Article', 'headline': f'{song} by {artist} meaning: the final score sheet, line by line',
           'about': {'@type': 'MusicRecording', 'name': song, 'byArtist': {'@type': 'MusicGroup', 'name': artist}, 'datePublished': h['year']},
           'author': {'@type': 'Organization', 'name': 'Abbey of Thelema'}, 'publisher': {'@type': 'Organization', 'name': 'Abbey of Thelema', 'url': SITE + '/'},
           'inLanguage': 'en', 'mainEntityOfPage': full, 'url': full, 'description': h['desc'], 'image': share},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
           {'@type': 'ListItem', 'position': 1, 'name': 'Song meanings', 'item': SITE + '/songs/'},
           {'@type': 'ListItem', 'position': 2, 'name': 'Score sheets', 'item': SITE + '/score-sheets/'},
           {'@type': 'ListItem', 'position': 3, 'name': f'{song} score sheet', 'item': full}]}]
    page = re.sub(r'(<script type="application/ld\+json">.*?</script>\s*)+', lambda m: ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld), page, count=1, flags=re.S)
    page = page.replace('<link rel="stylesheet" href="/assets/sheet.css">', '<link rel="stylesheet" href="/assets/sheet.css">\n<link rel="stylesheet" href="/assets/final-sheet.css?v=' + ('4' if f2 else '3') + '">')
    page = page.replace('/songs/queen/bohemian-rhapsody-score-sheet.svg', url.rstrip('/') + '.svg').replace('Visits to this page since December 19, 2026', 'Visits to this page since ' + since(h.get('date', '2026-12-29')))
    left = [m for m in re.findall(r'bohemian-rhapsody-score-sheet[^"]*', page.replace(main, ''))]
    assert not left, left
    # optional head line, "count: hidden": the visit is still counted, the number isn't shown (the house's vote, Jan 2, 2027)
    if h.get('count') == 'hidden':
        px = 'alt="" width="1" height="1" aria-hidden="true" decoding="async" loading="eager" fetchpriority="low" referrerpolicy="no-referrer"'
        def quiet(m):
            own = re.search(r'https://hits\.sh/[^"]*?\.svg\?[^"]*', m[0])[0]
            return ('<p class="pagevisits" style="position:absolute;width:1px;height:1px;margin:0;overflow:hidden;opacity:0;pointer-events:none">'
                    f'<img src="{own}" {px}><img class="sitevisit" src="https://hits.sh/abbeyofthelema.com.svg?view=total" {px}></p>')
        page = re.sub(r'<p class="pagevisits".*?</p>', quiet, page, flags=re.S)
    out = ROOT / url.strip('/') / 'index.html'; out.parent.mkdir(parents=True, exist_ok=True); out.write_text(page)
    print(f'{url}  entries {len(entries)}  finds {n["all"]}  A-HA {n["aha"]}  says {n["books"]}  library {len(cites)}  {len(page)//1024} KB  words {len(text.split())}')

names = sys.argv[1:] or sorted(p.stem for p in SRC.glob('*.txt'))
for x in names: build(SRC / f'{x}.txt')
