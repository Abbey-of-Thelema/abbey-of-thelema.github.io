#!/usr/bin/env python3
"""Rebuild the by-artist view on /score-sheets/ (Mother, Dec 25, 2026).

What it does, every run, from the pages themselves:
  - reads the flat list already on /score-sheets/ (every <li class="ss"> is kept word for word)
  - reads the "Score sheets" table on /house/ (merged sheets, Mother's sheets, Mother's answers)
  - writes one block between the two markers below: the songs grouped by artist, A to Z,
    each with a square for its cover.

Covers: put a square picture at /assets/covers/<key>.jpg (or .webp), then run this again.
The key for every song is printed in assets/covers/NEEDED.txt. A song with no picture
shows a plain record until its picture lands. Nothing else on the page is touched.

Run from the repo root:  python3 tools/score-sheets/by_artist.py          (write)
                         python3 tools/score-sheets/by_artist.py --check  (report only)
"""
import html, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PAGE = os.path.join(ROOT, 'score-sheets', 'index.html')
HOUSE = os.path.join(ROOT, 'house', 'index.html')
COVERS = os.path.join(ROOT, 'assets', 'covers')
START, END = '<!-- by-artist:start -->', '<!-- by-artist:end -->'
LSTART, LEND = '<!-- by-artist:list-start -->', '<!-- by-artist:list-end -->'
SSTART, SEND = '<!-- by-artist:script-start -->', '<!-- by-artist:script-end -->'

# The same song under two spellings on the two shelves.
SAME = {('another brick in the wall, part 2', 'pink floyd'): ('another brick in the wall, part ii', 'pink floyd')}


def esc(s):
    return html.escape(s, quote=True)


def plain(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def slug(s):
    s = unicodedata.normalize('NFKD', html.unescape(s)).encode('ascii', 'ignore').decode()
    s = s.lower().replace('&', ' and ').replace("'", '').replace('\u2019', '')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def sortkey(artist):
    a = unicodedata.normalize('NFKD', artist).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'^the\s+', '', a)


def read_flat(page):
    """Every sheet on the flat list, as it stands (new house rows from an earlier run are skipped)."""
    out = []
    for m in re.finditer(r'<li class="ss"(?P<attrs>[^>]*)>(?P<body>.*?)</li>', page, flags=re.S):
        if 'data-house="1"' in m.group('attrs'):
            continue
        body = m.group('body')
        href = re.search(r'class="ss-t" href="([^"]+)"', body).group(1)
        title = html.unescape(re.search(r'class="ss-t"[^>]*>(.*?)</a>', body, flags=re.S).group(1))
        by = html.unescape(re.search(r'class="ss-by">(.*?)</span>', body, flags=re.S).group(1))
        meta = html.unescape(re.search(r'class="ss-m">(.*?)</span>', body, flags=re.S).group(1))
        ym = re.search(r'\((\d{4})\)\s*$', by)
        artist = re.sub(r'\s*\(\d{4}\)\s*$', '', by)
        out.append(dict(raw=m.group(0), href=href, title=title, artist=artist,
                        year=ym.group(1) if ym else '', meta=meta))
    return out


def read_house():
    s = open(HOUSE, encoding='utf-8').read()
    sec = s[s.find('<h2>Score sheets</h2>'):]
    sec = sec[:sec.find('</table>')]
    rows = []
    for tr in re.findall(r'<tr>(.*?)</tr>', sec, flags=re.S):
        tds = re.findall(r'<td>(.*?)</td>', tr, flags=re.S)
        if len(tds) < 4:
            continue
        name = plain(tds[0])
        if ' \u00b7 ' not in name:
            continue
        title, artist = name.split(' \u00b7 ', 1)

        def link(td):
            m = re.search(r'href="([^"]+)"', td)
            return m.group(1) if m else ''
        merged = link(tds[1])
        row = dict(title=title, artist=artist, merged=merged, mother=link(tds[2]), answer=link(tds[3]),
                   year='', decode='', date='')
        f = os.path.join(ROOT, merged.strip('/'), 'index.html')
        if merged and os.path.exists(f):
            p = open(f, encoding='utf-8').read()
            main = plain(p[p.find('<main'):p.find('</main>')])
            ym = re.search(r'\((\d{4})\)', main[:500])
            if ym:
                row['year'] = ym.group(1)
            for d in re.findall(r'href="(/songs/[^"/]+/[^"/#]+/)"', p):
                if 'score-sheet' not in d and os.path.exists(os.path.join(ROOT, d.strip('/'), 'index.html')):
                    row['decode'] = d
                    break
        mf = os.path.join(ROOT, row['mother'].strip('/'), 'index.html') if row['mother'] else ''
        if not row['year'] and mf and os.path.exists(mf):
            t = re.search(r'<title>(.*?)</title>', open(mf, encoding='utf-8').read(), flags=re.S)
            ym = re.search(r'\((\d{4})\)', t.group(1)) if t else None
            if ym:
                row['year'] = ym.group(1)
        rows.append(row)
    return rows


def read_finals():
    """Mother's final sheet for a song (tools/score-sheets/final/*.txt): it is the page a song's title opens."""
    out = []
    d = os.path.join(ROOT, 'tools', 'score-sheets', 'final')
    for n in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if not n.endswith('.txt'):
            continue
        h = {}
        for line in open(os.path.join(d, n), encoding='utf-8'):
            if line.startswith('== '):
                break
            k, _, v = line.partition(':')
            h[k.strip()] = v.strip()
        if os.path.exists(os.path.join(ROOT, h['url'].strip('/'), 'index.html')):
            out.append(h)
    return out


def final_meta(h):
    return 'Final score sheet by Mother \u00b7 ' + ('decoded by Antichrist' if h.get('decode') else 'waiting for Antichrist\u2019s decode')


def artist_page(artist, hint=''):
    for s in ([hint] if hint else []) + [slug(artist), slug(re.sub(r'^the\s+', '', artist, flags=re.I))]:
        f = os.path.join(ROOT, 'songs', s, 'index.html')
        if s and os.path.exists(f) and 'http-equiv="refresh"' not in open(f, encoding='utf-8').read():
            return '/songs/%s/' % s
    return ''


def cover(key):
    for ext in ('webp', 'jpg', 'jpeg', 'png'):
        if os.path.exists(os.path.join(COVERS, key + '.' + ext)):
            return '/assets/covers/%s.%s' % (key, ext)
    return ''


def build():
    page = open(PAGE, encoding='utf-8').read()
    flat = read_flat(page)
    house = read_house()
    finals = read_finals()
    songs = {}   # (title lower, artist lower) -> song
    order = []

    def song(title, artist):
        k = (title.lower(), artist.lower())
        k = SAME.get(k, k)
        if k not in songs:
            songs[k] = dict(title=title, artist=artist, year='', sheet='', meta='', merged='', mother='',
                            answer='', decode='', aslug='', sslug='', final='', fmeta='')
            order.append(k)
        return songs[k]

    for f in flat:
        s = song(f['title'], f['artist'])
        s.update(sheet=f['href'], meta=f['meta'], year=f['year'])
        m = re.match(r'/songs/([^/]+)/([^/#]+?)(?:-score-sheet)?/', f['href'])
        if m:
            s['aslug'], s['sslug'] = m.group(1), m.group(2)
    for h in house:
        s = song(h['title'], h['artist'])
        s.update(merged=h['merged'], mother=h['mother'], answer=h['answer'])
        s['year'] = s['year'] or h['year']
        s['decode'] = h['decode']
        if not s['aslug']:
            dm = re.match(r'/songs/([^/]+)/', h['decode'] or h['mother'] or '')
            s['aslug'] = dm.group(1) if dm else slug(h['artist'])
            s['sslug'] = h['merged'].strip('/').split('/')[-1]

    for h in finals:
        s = song(h['song'], h['artist'])
        s.update(final=h['url'], fmeta=final_meta(h))
        s['year'] = s['year'] or h['year']
        if not s['aslug']:
            s['aslug'], s['sslug'] = h['url'].strip('/').split('/')[1:3]

    artists = {}
    for k in order:
        s = songs[k]
        artists.setdefault(s['artist'], []).append(s)
    names = sorted(artists, key=sortkey)
    letters = {}
    for a in names:
        c = sortkey(a)[:1].upper()
        letters.setdefault(c if c.isalpha() else '0-9', []).append(a)

    needed, have = [], 0
    sheets_n = sum((1 if s['final'] else 0) + (1 if s['sheet'] else 0) + (1 if s['merged'] else 0) for s in songs.values())
    out = [START,
           '<link rel="stylesheet" href="/assets/score-sheets-by-artist.css">',
           '<div class="bya" id="ssart">',
           '<nav class="bya-az" aria-label="Jump to a letter">' +
           ''.join('<a href="#ss-%s">%s</a>' % (esc(l.lower()), esc(l)) for l in letters) + '</nav>',
           '<p class="bya-all"><button type="button" id="ssopen" hidden>Open every letter</button></p>']
    for l, arts in letters.items():
        n = sum(len(artists[a]) for a in arts)
        out.append('<details class="bya-l" id="ss-%s" open><summary><b>%s</b><span class="bya-names">%s</span>'
                   '<span class="bya-n">%d</span></summary>' % (
                       esc(l.lower()), esc(l), esc(', '.join(arts)), n))
        out.append('<ul class="bya-arts">')
        for a in arts:
            sl = sorted(artists[a], key=lambda s: s['title'].lower().lstrip('(.\u2026'))
            ap = artist_page(a, sl[0]['aslug'])
            hay = ' '.join([a] + [s['title'] for s in sl]).lower()
            out.append('<li class="bya-a" data-artist="%s" data-hay="%s">' % (esc(a.lower()), esc(hay)))
            out.append('<h3>%s</h3>' % ('<a href="%s">%s</a>' % (ap, esc(a)) if ap else esc(a)))
            out.append('<ul class="bya-songs">')
            for s in sl:
                key = '%s-%s' % (s['aslug'], s['sslug'])
                needed.append((key, s['title'], a))
                cv = cover(key)
                have += 1 if cv else 0
                img = ('<img src="%s" alt="" width="72" height="72" loading="lazy" decoding="async">' % cv) if cv else ''
                first = s['final'] or s['sheet'] or s['merged']
                meta = s['fmeta'] or (s['meta'] if s['sheet'] else 'Merged sheet from the house')
                more = []
                if s['final'] and s['sheet']:
                    more.append(('First sheet', s['sheet']))
                if (s['final'] or s['sheet']) and s['merged']:
                    more.append(('Merged sheet', s['merged']))
                if s['mother'] and s['mother'] != s['final']:
                    more.append(('Mother\u2019s sheet', s['mother']))
                if s['answer']:
                    more.append(('Mother\u2019s answer', s['answer']))
                if s['decode']:
                    more.append(('Antichrist\u2019s decode', s['decode']))
                out.append('<li class="bya-s" data-hay="%s"><span class="bya-cv%s" aria-hidden="true">%s</span>'
                           '<span class="bya-b"><span class="bya-h"><a class="bya-t" href="%s">%s</a>%s</span><span class="bya-m">%s</span>%s</span></li>' % (
                               esc((s['title'] + ' ' + a).lower()), ' has' if cv else '', img, esc(first), esc(s['title']),
                               (' <span class="bya-y">%s</span>' % s['year']) if s['year'] else '', esc(meta),
                               ('<span class="bya-x">' + ''.join('<a href="%s">%s</a>' % (esc(h), esc(t)) for t, h in more) + '</span>') if more else ''))
            out.append('</ul></li>')
        out.append('</ul></details>')
    out.append('</div>')
    out.append(END)
    block = '\n'.join(out)

    # house merged sheets join the flat list too, after the rows that were there
    extra = [LSTART]
    for i, h in enumerate(finals):
        extra.append('<li class="ss" data-house="1" data-date="%s" data-order="%d" data-key="%s" data-artist="%s" data-hay="%s">'
                     '<a class="ss-t" href="%s">%s</a><span class="ss-by">%s (%s)</span><span class="ss-m">%s</span></li>' % (
                         h.get('date', '2026-12-29'), i, esc(h['song'].lower()), esc(h['artist'].lower()),
                         esc((h['song'] + ' ' + h['artist'] + ' final mother').lower()), esc(h['url']), esc(h['song']), esc(h['artist']), h['year'], esc(final_meta(h))))
    for i, h in enumerate(house):
        if not h['merged']:
            continue
        y = (' (%s)' % h['year']) if h['year'] else ''
        extra.append('<li class="ss" data-house="1" data-date="2026-12-06" data-order="%d" data-key="%s" data-artist="%s" data-hay="%s">'
                     '<a class="ss-t" href="%s">%s</a><span class="ss-by">%s%s</span><span class="ss-m">Merged sheet from the house</span></li>' % (
                         100 + i, esc(h['title'].lower()), esc(h['artist'].lower()),
                         esc((h['title'] + ' ' + h['artist'] + ' merged').lower()), esc(h['merged']), esc(h['title']), esc(h['artist']), y))
    extra.append(LEND)
    return page, block, '\n'.join(extra), dict(songs=len(songs), artists=len(names), sheets=sheets_n,
                                                 have=have, needed=needed, flat=len(flat), house=len(house),
                                                 allartists=names)


SCRIPT = SSTART + r"""
<script>
/* Score sheets by artist (Mother, Dec 25, 2026). Without this script every letter is open and every sheet shows. */
(function(){
  var art=document.getElementById('ssart'), list=document.getElementById('sslist'); if(!art||!list) return;
  var q=document.getElementById('ssq'), a=document.getElementById('ssa'), o=document.getElementById('sso'), c=document.getElementById('sscount'), none=document.getElementById('ssnone'), all=document.getElementById('ssopen');
  var ls=[].slice.call(art.querySelectorAll('details.bya-l')), as=[].slice.call(art.querySelectorAll('li.bya-a')), ss=[].slice.call(art.querySelectorAll('li.bya-s'));
  var rows=[].slice.call(list.querySelectorAll('li.ss')), narrow=window.matchMedia&&window.matchMedia('(max-width:719px)').matches;
  if(narrow){ls.forEach(function(d){d.open=false;}); if(all) all.hidden=false;}
  function openHash(){var h=location.hash; if(h.indexOf('#ss-')!==0) return; var d=document.getElementById(h.slice(1)); if(d&&d.tagName==='DETAILS'){d.open=true; d.scrollIntoView();}}
  [].forEach.call(art.querySelectorAll('.bya-az a'),function(l){l.addEventListener('click',function(){var d=document.getElementById(l.getAttribute('href').slice(1)); if(d) d.open=true;});});
  if(all) all.addEventListener('click',function(){var op=ls.some(function(d){return !d.open;}); ls.forEach(function(d){d.open=op;}); all.textContent=op?'Close every letter':'Open every letter';});
  function go(){
    var s=(q.value||'').trim().toLowerCase(), ar=a.value, by=o.value==='byartist', n=0;
    art.hidden=!by; list.hidden=by;
    if(by){
      as.forEach(function(li){
        var okA=!ar||li.getAttribute('data-artist')===ar, any=0;
        [].forEach.call(li.querySelectorAll('li.bya-s'),function(r){var ok=okA&&(!s||r.getAttribute('data-hay').indexOf(s)>-1); r.hidden=!ok; if(ok){any++; n++;}});
        li.hidden=!any;
      });
      ls.forEach(function(d){var any=d.querySelector('li.bya-a:not([hidden])'); d.hidden=!any; if((s||ar)&&any) d.open=true;});
      c.textContent=(n===ss.length)?c.getAttribute('data-all'):('Showing '+n+' of '+ss.length+' songs');
    }else{
      rows.forEach(function(r){var ok=(!ar||r.getAttribute('data-artist')===ar)&&(!s||r.getAttribute('data-hay').indexOf(s)>-1); r.hidden=!ok; if(ok) n++;});
      rows.slice().sort(function(x,y){
        var k=o.value;
        if(k==='az'||k==='artist'){var f=k==='az'?'data-key':'data-artist',p=x.getAttribute(f),r=y.getAttribute(f); if(p!==r) return p<r?-1:1;}
        var d=x.getAttribute('data-date'),e=y.getAttribute('data-date'); if(d!==e) return d<e?1:-1;
        return (+x.getAttribute('data-order'))-(+y.getAttribute('data-order'));
      }).forEach(function(r){list.appendChild(r);});
      c.textContent=(n===rows.length)?(n+' score sheets, '+(o.value==='new'?'newest first':o.value==='az'?'song A to Z':'artist A to Z')):('Showing '+n+' of '+rows.length);
    }
    none.hidden=n>0;
  }
  q.addEventListener('input',go); a.addEventListener('change',go); o.addEventListener('change',go);
  window.addEventListener('hashchange',openHash); go(); openHash();
})();
</script>
""" + SEND


def apply(page, block, extra, info):
    # 1. the by-artist block sits right above the flat list
    if START in page:
        page = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda m: block, page, flags=re.S)
    else:
        page = page.replace('<ul class="sslist" id="sslist">', block + '\n<ul class="sslist" id="sslist">', 1)
    # 2. house merged sheets at the end of the flat list
    if LSTART in page:
        page = re.sub(re.escape(LSTART) + r'.*?' + re.escape(LEND), lambda m: extra, page, flags=re.S)
    else:
        i = page.find('</ul>', page.find('<ul class="sslist" id="sslist">'))
        page = page[:i] + extra + '\n' + page[i:]
    # 3. "By artist" is the first choice in the Order box; the three old choices stay
    if 'value="byartist"' not in page:
        page = page.replace('<select id="sso"><option value="new">', '<select id="sso"><option value="byartist" selected>By artist</option><option value="new">', 1)
    # 4. every artist is in the Artist box
    sel = re.search(r'(<select id="ssa"><option value="">Every artist</option>)(.*?)(</select>)', page, flags=re.S)
    opts = ''.join('<option value="%s">%s</option>' % (esc(a.lower()), esc(a)) for a in sorted(info['allartists'], key=lambda x: x.lower()))
    page = page[:sel.start(2)] + opts + page[sel.end(2):]
    # 5. the count line, and what it says when nothing is filtered
    line = '%d songs by %d artists, A to Z' % (info['songs'], info['artists'])
    page = re.sub(r'<p class="count" id="sscount"[^>]*>.*?</p>',
                  '<p class="count" id="sscount" aria-live="polite" data-all="%s">%s</p>' % (line, line), page, count=1, flags=re.S)
    # 6. the script: the old one is replaced by one that runs both views
    if SSTART in page:
        page = re.sub(re.escape(SSTART) + r'.*?' + re.escape(SEND), lambda m: SCRIPT, page, flags=re.S)
    else:
        m = re.search(r'<script>\s*/\* Score sheet list: search, artist and order.*?</script>', page, flags=re.S)
        page = page[:m.start()] + SCRIPT + page[m.end():]
    return page


def main():
    page, block, extra, info = build()
    new = apply(page, block, extra, info)
    old_links = set(re.findall(r'href="([^"]+)"', page))
    new_links = set(re.findall(r'href="([^"]+)"', new))
    print('songs %(songs)d, artists %(artists)d, sheets linked %(sheets)d, flat rows kept %(flat)d, house rows %(house)d, covers %(have)d' % info)
    print('links before %d, after %d, missing %d' % (len(old_links), len(new_links), len(old_links - new_links)), sorted(old_links - new_links))
    for raw in [f['raw'] for f in read_flat(page)]:
        assert raw in new, 'a flat row changed'
    if '--check' in sys.argv:
        return
    os.makedirs(COVERS, exist_ok=True)
    with open(os.path.join(COVERS, 'NEEDED.txt'), 'w', encoding='utf-8') as f:
        f.write('Song covers for /score-sheets/. One square picture per song, 600 x 600, JPEG, under 80 KB.\n'
                'Name each file exactly as below and put it in this folder, then run: python3 tools/score-sheets/by_artist.py\n'
                'A line marked HERE already has its picture.\n\n')
        for key, title, artist in info['needed']:
            f.write('%s.jpg\t%s\t%s\t%s\n' % (key, title, artist, 'HERE' if cover(key) else 'needed'))
    open(PAGE, 'w', encoding='utf-8').write(new)
    print('written')


if __name__ == '__main__':
    main()
