#!/usr/bin/env python3
"""One page per Path 32 video, with every song in it (Mother, Dec 29, 2026).

  python3 tools/video-songs/build.py 1-5      writes videos/path-32/part-1-5/index.html

Data:  tools/video-songs/part-1-5.txt   "# chapter|start|what it teaches", then one song a line:
                                         start|title|artist|year|what its line says  (~ after a start = not checked)
       tools/video-songs/links.txt      the one page each song links to. Add a line when a song gets its page, run again.
The header, the menus and the footer are taken from song-index/2026/index.html, so they stay in step with the site.
After it: seo-sitemap.py, and the page's own line in search/index.html."""
import os, re, sys, json, html
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
T = R + 'tools/video-songs/'
P = {'1-5': dict(n='1.5', name='The World', length='56 minutes', made='Dec 29, 2026', post='https://x.com/IAO_AntiChrist/status/2137431323883000311',
    lede='Heard a song in the video? Find it here. These are all {n} songs, in the order they come in, each with its time and one plain line on what it says about the world.')}
key = sys.argv[1]; v = P[key]
e = lambda s: html.escape(s, quote=False)
q = lambda s: html.escape(s, quote=True)
S = 'https://abbeyofthelema.com'; U = f'/videos/path-32/part-{key}/'
links = {}
for l in open(T + 'links.txt', encoding='utf-8'):
    l = l.rstrip('\n')
    if l and l[0] != '#':
        f = l.split('|'); links[f[0], f[1]] = f[2:]
        assert os.path.exists(R + f[2].strip('/') + '/index.html'), f[2]
ch, used = [], set()
for l in open(T + f'part-{key}.txt', encoding='utf-8'):
    l = l.rstrip('\n')
    if not l: continue
    f = l.lstrip('# ').split('|')
    if l[0] == '#': ch.append((f, [])); continue
    assert len(f) == 5, l
    ch[-1][1].append(f)
songs = [s for c in ch for s in c[1]]; N = len(songs)
KIND = {'decode': 'Read Antichrist’s decode', 'sheet': 'Read the score sheet', 'index': 'Read the brief sheet'}
def row(s, i):
    t, title, by, yr, says = s; near = t.endswith('~'); t = t.strip('~')
    k = links.get((title, by)); a = ''
    if k:
        used.add((title, by))
        extra = f' <span>({e(k[2])})</span>' if len(k) > 2 else ''
        a = f'<p class="vs-go"><a href="{k[0]}">{KIND[k[1]]}</a>{extra}</p>'
    ti = f'<a class="vs-t" href="{k[0]}">{e(title)}</a>' if k else f'<span class="vs-t">{e(title)}</span>'
    return (f'<li{" class=has" if k else ""} data-hay="{q((title + " " + by).lower().replace("’", chr(39)))}"><span class="vs-at">{"about " if near else ""}{t}</span>'
            f'<div class="vs-b">{ti}<span class="vs-by">{e(by)} · {yr}</span><p class="vs-says">{e(says)}</p>{a}</div></li>')
sec, toc, i = [], [], 0
for n, (c, ss) in enumerate(ch):
    cid = 'c-' + re.sub(r'[^a-z0-9]+', '-', c[0].lower().replace('’', '')).strip('-')
    toc.append(f'<li><a href="#{cid}">{e(c[0])}</a> <span>{c[1]}</span></li>')
    rows = ''.join(row(s, i) + '\n' for s in ss)
    sec.append(f'<section class="vs-ch" id="{cid}"><h2>{e(c[0])}</h2><p class="vs-l">Starts at {c[1]}. {e(c[2])}</p>\n<ul class="vs-list">\n{rows}</ul></section>')
miss = set(links) - used
if miss: print('not in this video:', miss)
have = [s for s in songs if (s[1], s[2]) in links]
hv = ''.join(f'<li><a href="{links[s[1], s[2]][0]}">{e(s[1])}</a>, {e(s[2])}</li>' for s in have)
title = f'Every Song in Path 32, Part {v["n"]}: {v["name"]} | Abbey of Thelema'
desc = f'All {N} songs in Antichrist’s video Path 32, Part {v["n"]}, {v["name"]}, in the order they play: the time each one comes in, the artist, the year, and what its line says about the world.'
shell = open(R + 'song-index/2026/index.html', encoding='utf-8').read()
head, rest = shell.split('<main id="main"', 1)
foot = rest.split('</main>', 1)[1]
foot = re.sub(r'<script>.*?</script>', '', foot, flags=re.S)
head = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', head, flags=re.S)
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
head = head.replace('<link rel="stylesheet" href="/assets/song-index.css">', '<link rel="stylesheet" href="/assets/video-songs.css">')
watch = f'<p class="vs-go" style="margin:0 0 18px"><a href="{v["post"]}" target="_blank" rel="noopener">Watch Part {v["n"]} on X</a></p>\n' if v.get('post') else ''
main = f'''<main id="main" class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/videos/">Videos</a> &gt; <span aria-current="page">Path 32, Part {v["n"]}</span></nav>
<article class="sheet vs">
<p class="kicker">Path 32 · the video series</p>
<h1>Every song in Part {v["n"]}, {e(v["name"])}</h1>
<p class="lede">{e(v["lede"].format(n=N))}</p>
{watch}<div class="vs-find"><label for="vq">Find a song</label><input id="vq" type="search" placeholder="A song or an artist" autocomplete="off"><p class="vs-say" id="vsay" aria-live="polite">{N} songs</p></div>
<details class="vs-toc"><summary>The chapters</summary><ol>{"".join(toc)}</ol></details>
<section class="vs-have"><h2>Songs with their own page</h2><p>{len(have)} of the {N} have a decode or a score sheet you can read now. The rest are waiting for theirs.</p><ul>{hv}</ul></section>
{chr(10).join(sec)}
<p class="vs-none" id="vnone" hidden>No song by that name in this video.</p>
<section class="vs-note"><h2>How this list was made</h2><p>The times and years were read off the song labels in the finished chapters of the video, which runs {v["length"]}. A time can be a second or two off. Ring of Fire has no label, so its time is close, not checked. Each song is listed once, where its line first comes in, though some come back later. Put together by Mother, {v["made"]}.</p></section>
<nav class="sub" aria-label="More"><a href="/score-sheets/">Score sheets</a> · <a href="/song-index/">The song index</a> · <a href="/decodes/">Antichrist’s decodes</a></nav>
</article>
</main>'''
js = '''<script>
(function(){
var q=document.getElementById('vq'),say=document.getElementById('vsay'),none=document.getElementById('vnone');if(!q)return;
var li=[].slice.call(document.querySelectorAll('.vs-list>li')),ch=[].slice.call(document.querySelectorAll('.vs-ch')),rest=[].slice.call(document.querySelectorAll('.vs-toc,.vs-have,.vs-l'));
function plain(s){s=s.toLowerCase().replace(/[\\u2018\\u2019]/g,"'");return (s.normalize?s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,''):s).replace(/['.,!?()]/g,'').replace(/\\s+/g,' ').trim()}
var hay=li.map(function(x){return plain(x.getAttribute('data-hay'))});
function go(){var s=plain(q.value),w=s.split(' '),n=0;
  li.forEach(function(x,i){var ok=w.every(function(k){return hay[i].indexOf(k)>-1});x.hidden=!ok;if(ok)n++});
  ch.forEach(function(c){c.hidden=!c.querySelector('li:not([hidden])')});
  rest.forEach(function(r){r.hidden=!!s});none.hidden=n>0;
  say.textContent=s?(n===1?'1 song':n+' songs'):li.length+' songs';}
q.addEventListener('input',go);if(q.value)go();
})();
</script>'''
foot = foot.replace('</body>', js + '\n</body>')
out = head + main + foot
os.makedirs(R + U.strip('/'), exist_ok=True)
open(R + U.strip('/') + '/index.html', 'w', encoding='utf-8').write(out)
print(N, 'songs,', len(have), 'with a page ->', U)
