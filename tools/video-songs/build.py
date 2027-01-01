#!/usr/bin/env python3
"""One page per Path 32 video, with every song in it, and every song in the site's search (Mother, Dec 29, 2026; all parts Jan 1, 2027).

  python3 tools/video-songs/build.py          writes videos/path-32/part-*/index.html and the "In a video" lines in search/index.html

Data:  tools/video-songs/part-1-5.txt   "# chapter|start|what it teaches", then one song a line:
                                         start|title|artist|year|what its line says  (~ after a start = not checked; no start = not timed yet)
       tools/video-songs/pages.txt      every page the site has for a song. Add a line when a song gets its page, run again.
The header, the menus and the footer are taken from song-index/2026/index.html, so they stay in step with the site.
The songs are Hermes's lists of the finished videos (Jan 1, 2027). A start can hold several times, "0:11 1:03", and no start means no time was kept.
This script owns every "In a video" line in search/index.html, one line a song. If another job has changed them, run it again.
After it: master.py for the csv and the gap list; the page's dates in sitemap.xml."""
import os, re, sys, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import master as M
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
T = R + 'tools/video-songs/'
X = 'https://x.com/IAO_AntiChrist/status/'
LOST = 'The song list is the house’s own list for the finished video. The finished video’s times weren’t kept, so there are no times here yet, and the order can be a little off.'
P = {
 '1-1': dict(n='1.1', name='The Clock', watch=('X', X + '2136017318559752635'), made='Jan 1, 2027', timed=True,
    lede='Heard a song in the video? Find it here. These are all {n} songs, each with about when it comes in and one plain line on what it says about the clock, and what’s holding you.',
    about='about when each one comes in, the artist, the year, and what its line says about the clock',
    note='The song list is the house’s own list for the finished video. Its times were pieced together from what was left of the build files, so each one is close, not exact, and a few songs have no time yet.'),
 '1-2': dict(n='1.2', name='The Box', watch=('YouTube', 'https://www.youtube.com/watch?v=V5YOZejqB3g'), made='Jan 1, 2027', timed=True,
    lede='Heard a song in the video? Find it here. These are all {n} songs, in the order they come in, each with its times and one plain line on what it says about the box.',
    about='the time each one comes in, the artist, the year, and what its line says about the box',
    note='The songs and the times come from the house’s record of the finished video, which runs 21 minutes. A time can be a second or two off.'),
 '1-3': dict(n='1.3', name='The Door', watch=('X', X + '2136647200277254229'), made='Jan 1, 2027',
    lede='Heard a song in the video? Find it here. These are all {n} songs, in order, each with one plain line on what it says about the door.',
    about='what its line says about the door', note=LOST),
 '1-4': dict(n='1.4', name='The Ring', watch=('X', X + '2136932223907504455'), made='Jan 1, 2027',
    lede='Heard a song in the video? Find it here. These are all {n} songs, in order, each with one plain line on what it says about the ring.',
    about='what its line says about the ring', note=LOST),
 '1-5': dict(n='1.5', name='The World', watch=('X', X + '2137431323883000311'), made='Dec 29, 2026', timed=True,
    lede='Heard a song in the video? Find it here. These are all {n} songs, in the order they come in, each with its time and one plain line on what it says about the world.',
    about='the time each one comes in, the artist, the year, and what its line says about the world',
    note='The times and years were read off the song labels in the finished chapters of the video, which runs 56 minutes. A time can be a second or two off. Ring of Fire has no label, so its time is close, not checked.'),
 '1-6': dict(n='1.6', name='3 Gates Out of the Kingdom', made='Jan 1, 2027', timed=True, order='by chapter',
    lede='Heard a song in the video? Find it here. These are all {m} songs in it, with every time each one plays and one plain line on what it says. Two of Antichrist’s own songs play whole, and they’re here too.',
    about='every time it plays, the artist, the year, and what its line says about the calling, the water, the dream and the Sun',
    note='The songs and the times come from the house’s build list for the finished video, which runs just under two hours. Many songs play two or three times, so each one sits in the chapter that teaches it, with every time it plays. If you’re watching the video in pieces, the times count from the start of the first piece.'),
}
e = lambda s: html.escape(s, quote=False)
q = lambda s: html.escape(s, quote=True)
S = 'https://abbeyofthelema.com'
SONGS = M.load()
for s in SONGS.values():
    for k, u, w in s['pages']: assert not u or os.path.exists(R + u.strip('/') + '/index.html'), u
def sid(t, a): return 's-' + '-'.join(M.key(t, a))
ORDER = ['final', 'mother', 'merged', 'one']
def best(s):
    """his decode, and the one sheet to open"""
    g = {k: (u, w) for k, u, w in reversed(s['pages']) if u}
    return g.get('decode'), next(((k, *g[k]) for k in ORDER if k in g), None), g.get('brief'), g.get('watched')
def parts(ps):
    return ('Parts ' + ', '.join(ps[:-1]) + ' and ' + ps[-1]) if len(ps) > 1 else 'Part ' + ps[0]
LAB = {'final': 'Read Mother’s score sheet', 'mother': 'Read Mother’s score sheet', 'merged': 'Read the four Horsemen’s sheet'}
def links(s):
    d, sh, br, wa = best(s); a = []
    if d: a.append((d[0], 'Read Antichrist’s decode', ''))
    if sh: a.append((sh[1], LAB.get(sh[0]) or 'Read ' + sh[2].split(' ')[0] + '’s score sheet', sh[2].partition('(')[2].rstrip(')')))
    elif br: a.append((br[0], 'Read the brief sheet', ''))
    elif wa: a.append((wa[0], 'See the work so far', ''))
    return a, bool(sh)
def page(key):
    v = P[key]; U = f'/videos/path-32/part-{key}/'; timed = v.get('timed')
    ch = []
    for l in open(T + f'part-{key}.txt', encoding='utf-8'):
        l = l.rstrip('\n')
        if not l: continue
        f = l.lstrip('# ').split('|')
        if l[0] == '#': ch.append((f, [])); continue
        assert len(f) == 5, l
        ch[-1][1].append(f)
    songs = [s for c in ch for s in c[1]]; N = len(songs); own = sum(s[2] == 'Antichrist' for s in songs)
    def row(f):
        t, title, by, yr, says = f; near = t.endswith('~'); t, *again = t.replace('~', '').split() or ['']
        s = SONGS[M.key(title, by)]; a, sheet = links(s)
        b = ''.join(f'<a href="{u}">{e(x)}</a>' + (f' <span>({e(n)})</span>' if n else '') for u, x, n in a)
        b = f'<p class="vs-go">{b}</p>' if b else ''
        if not sheet and not s['own']: b += '<p class="vs-wait">No score sheet yet.</p>'
        ti = f'<a class="vs-t" href="{a[0][0]}">{e(title)}</a>' if a else f'<span class="vs-t">{e(title)}</span>'
        more = [x for x in s['parts'] if x != v['n']]
        also = f' · also in {parts(more)}' if more else ''
        at = f'<span class="vs-at">{"about " if near else ""}{t}</span>' if timed else ''
        again = f'<p class="vs-wait">Plays again at {again[0] if len(again) == 1 else ", ".join(again[:-1]) + " and " + again[-1]}.</p>' if timed and again else ''
        return (f'<li id="{sid(title, by)}"{" class=has" if a else ""} data-hay="{q((title + " " + by).lower().replace("’", chr(39)))}">{at}'
                f'<div class="vs-b">{ti}<span class="vs-by">{e(by)} · {yr}{also}</span><p class="vs-says">{e(says)}</p>{again}{b}</div></li>')
    sec, toc = [], []
    for c, ss in ch:
        cid = 'c-' + re.sub(r'[^a-z0-9]+', '-', c[0].lower().replace('’', '')).strip('-')
        toc.append(f'<li><a href="#{cid}">{e(c[0])}</a> <span>{c[1] if timed and c[1] else str(len(ss)) + (" song" if len(ss) == 1 else " songs")}</span></li>')
        rows = ''.join(row(s) + '\n' for s in ss)
        sec.append(f'<section class="vs-ch" id="{cid}"><h2>{e(c[0])}</h2><p class="vs-l">{f"Starts at {c[1]}. " if timed and c[1] else ""}{e(c[2])}</p>\n<ul class="vs-list{"" if timed else " vs-plain"}">\n{rows}</ul></section>')
    have = [(s, *links(SONGS[M.key(s[1], s[2])])) for s in songs]; have = [h for h in have if h[1]]
    ns = sum(h[2] for h in have); nd = len(have) - ns
    hv = ''.join(f'<li><a href="{h[1][0][0]}">{e(h[0][1])}</a>, {e(h[0][2])}</li>' for h in have)
    hs = f'{ns} of the {N - own} {"has" if ns == 1 else "have"} a score sheet you can read now.' + (f' {nd} more {"has" if nd == 1 else "have"} a decode, a brief sheet, or work you can see so far.' if nd else '') + ' The rest are waiting for theirs.'
    title = f'Every Song in Path 32, Part {v["n"]}: {v["name"]} | Abbey of Thelema'
    desc = (f'All {N} songs in Antichrist’s video Path 32, Part {v["n"]}, {v["name"]}, {v.get("order", "in the order they play")}: {v["about"]}.' if timed else
            f'Every song in Antichrist’s video Path 32, Part {v["n"]}, {v["name"]}: {N - own} songs in order, with the artist, the year, and {v["about"]}.')
    v['desc'] = desc
    shell = open(R + 'song-index/2026/index.html', encoding='utf-8').read()
    head, rest = shell.split('<main id="main"', 1)
    foot = rest.split('</main>', 1)[1]
    foot = re.sub(r'<script>.*?</script>', '', foot, flags=re.S)
    head = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(title)}</title>', head, flags=re.S)
    for a in ('name="description"', 'property="og:description"'):
        head = re.sub(rf'<meta {a} content="[^"]*">', lambda m: f'<meta {a} content="{q(desc)}">', head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{q(title)}">', head)
    head = head.replace(S + '/song-index/2026/">', S + U + '">')
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Videos", "item": S + "/videos/"},
            {"@type": "ListItem", "position": 2, "name": f"Path 32, Part {v['n']}", "item": S + U}]},
          {"@context": "https://schema.org", "@type": "ItemList", "name": f"Songs in Path 32, Part {v['n']}: {v['name']}", "numberOfItems": N,
           "itemListElement": [{"@type": "ListItem", "position": k + 1, "item": {"@type": "MusicRecording", "name": s[1], "byArtist": {"@type": "MusicGroup", "name": s[2]}}} for k, s in enumerate(songs)]}]
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)
    head = head.replace('</head>', ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld) + '</head>')
    head = head.replace('<link rel="stylesheet" href="/assets/song-index.css">', '<link rel="stylesheet" href="/assets/video-songs.css?v=3">')
    w = v.get('watch')
    watch = f'<p class="vs-go" style="margin:0 0 18px"><a href="{w[1]}" target="_blank" rel="noopener">Watch Part {v["n"]} on {w[0]}</a></p>\n' if w else ''
    sib = ''.join(f'<li>{"<b>" if k == key else f'<a href="/videos/path-32/part-{k}/">'}{o["n"]}{" ·" if o["name"][0].isdigit() else ""} {e(o["name"])}{"</b>" if k == key else "</a>"}</li>' for k, o in P.items())
    main = f'''<main id="main" class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/videos/">Videos</a> &gt; <span aria-current="page">Path 32, Part {v["n"]}</span></nav>
<article class="sheet vs">
<p class="kicker">Path 32 · the video series</p>
<h1>Every song in Part {v["n"]}, {e(v["name"])}</h1>
<p class="lede">{e(v["lede"].format(n=N, m=N - own))}</p>
{watch}<div class="vs-find"><label for="vq">Find a song</label><input id="vq" type="search" placeholder="A song or an artist" autocomplete="off"><p class="vs-say" id="vsay" aria-live="polite">{N} songs</p><p class="vs-all" id="vall" hidden><a href="/search/">Look in every part</a></p></div>
<nav class="vs-parts" aria-label="The songs in each part"><ul>{sib}</ul></nav>
<details class="vs-toc"><summary>The chapters</summary><ol>{"".join(toc)}</ol></details>
<section class="vs-have"><h2>Songs with their own page</h2><p>{hs}</p><ul>{hv}</ul></section>
{chr(10).join(sec)}
<p class="vs-none" id="vnone" hidden>No song by that name in this video.</p>
<section class="vs-note"><h2>How this list was made</h2><p>{e(v["note"])} Each song is listed once, where its line first comes in, though some come back later. Put together by Mother, {v["made"]}.</p></section>
<nav class="sub" aria-label="More"><a href="/score-sheets/">Score sheets</a> · <a href="/song-index/">The song index</a> · <a href="/decodes/">Antichrist’s decodes</a></nav>
</article>
</main>'''
    js = '''<script>
(function(){
var q=document.getElementById('vq'),say=document.getElementById('vsay'),none=document.getElementById('vnone'),all=document.getElementById('vall');if(!q)return;
var li=[].slice.call(document.querySelectorAll('.vs-list>li')),ch=[].slice.call(document.querySelectorAll('.vs-ch')),rest=[].slice.call(document.querySelectorAll('.vs-toc,.vs-have,.vs-l,.vs-parts'));
function plain(s){s=s.toLowerCase().replace(/[\\u2018\\u2019]/g,"'");return (s.normalize?s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,''):s).replace(/['.,!?()]/g,'').replace(/\\s+/g,' ').trim()}
var hay=li.map(function(x){return plain(x.getAttribute('data-hay'))});
function go(){var s=plain(q.value),w=s.split(' '),n=0;
  li.forEach(function(x,i){var ok=w.every(function(k){return hay[i].indexOf(k)>-1});x.hidden=!ok;if(ok)n++});
  ch.forEach(function(c){c.hidden=!c.querySelector('li:not([hidden])')});
  rest.forEach(function(r){r.hidden=!!s});none.hidden=n>0;
  all.hidden=!s;if(s)all.firstChild.href='/search/?q='+encodeURIComponent(q.value.trim());
  say.textContent=s?(n===1?'1 song':n+' songs'):li.length+' songs';}
q.addEventListener('input',go);if(q.value)go();
})();
</script>'''
    foot = foot.replace('</body>', js + '\n</body>')
    os.makedirs(R + U.strip('/'), exist_ok=True)
    open(R + U.strip('/') + '/index.html', 'w', encoding='utf-8').write(head + main + foot)
    print(U, N, 'songs', ns, 'with a sheet,', nd, 'with something else')
for k in P: page(k)
# ---- search: one line a song, whichever parts it is in
f = R + 'search/index.html'; s = open(f, encoding='utf-8').read()
m = re.search(r'(<script type="application/json" id="search-data">)(.*?)(</script>)', s, re.S); data = json.loads(m.group(2))
keep = [x for x in data if x['s'] != 'In a video' and not re.match(r'/videos/path-32/part-', x['u'])]
i = next((n for n, x in enumerate(data) if re.match(r'/videos/path-32/part-', x['u']) and x['s'] == 'Video'), len(keep)); i = min(i, len(keep))
vids = [dict(t=f'Every Song in Path 32, Part {v["n"]}: {v["name"]}', d=v['desc'], s='Video', u=f'/videos/path-32/part-{k}/', p=f'/videos/path-32/part-{k}/') for k, v in P.items()]
says = {}
for k in P:
    for l in open(T + f'part-{k}.txt', encoding='utf-8'):
        if l.strip() and l[0] != '#': g = l.rstrip('\n').split('|'); says.setdefault(M.key(g[1], g[2]), (k, g))
inv = []
for key, x in SONGS.items():
    k, g = says[key]; a, sheet = links(x); ps = x['parts']
    where = parts(ps) if len(ps) > 1 else f'Part {ps[0]}: {P[k]["name"]}'
    u = a[0][0] if a else f'/videos/path-32/part-{k}/#' + sid(x['t'], x['a'])
    inv.append(dict(t=f'{x["t"]} by {x["a"]}', d=f'In Path 32, {where}. {g[4]}' + ('' if sheet or x['own'] else ' No score sheet yet.'), s='In a video', u=u, p=u))
data = keep[:i] + vids + keep[i:] + inv
new = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
s = s[:m.start(2)] + new + s[m.end(2):]
s, n = re.subn(r'All [\d,]+ pages, books and video songs are listed', f'All {len(data):,} pages, books and video songs are listed', s); assert n == 1
open(f, 'w', encoding='utf-8').write(s); print('search', len(keep), 'pages and books', len(inv), 'songs', len(data))
# ---- the song counts on the Videos page and in the Antichrist room, and the lines in llms.txt
COUNT = {k: sum(1 for l in open(T + f'part-{k}.txt', encoding='utf-8') if l.strip() and l[0] != '#') for k in P}
for g in ('videos/index.html', 'antichrist/index.html', 'llms.txt'):
    t = old = open(R + g, encoding='utf-8').read()
    for k, v in P.items():
        t = re.sub(rf'(href="/videos/path-32/part-{k}/"[^>]*>ALL )\d+( SONGS)', rf'\g<1>{COUNT[k]}\2', t)
        t = re.sub(rf'(\(https://abbeyofthelema\.com/videos/path-32/part-{k}/\): ).*', lambda m: m[1] + v['desc'], t)
    if t != old: open(R + g, 'w', encoding='utf-8').write(t); print('updated', g)
