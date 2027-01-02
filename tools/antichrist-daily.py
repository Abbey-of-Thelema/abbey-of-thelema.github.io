#!/usr/bin/env python3
"""Writes the daily record and the newest videos from tools/antichrist-daily.json.

  python3 tools/antichrist-daily.py

To add a day: put the day in "days" (newest first), set "last" to that date, put any new
YouTube video at the top of "videos", then run this. A day between "first" and "last" that is
not in "days" prints as a day with nothing found. Nothing outside the marked blocks changes:
  antichrist/daily-record/index.html   days, months
  antichrist/index.html                latest entries, newest videos
  videos/index.html                    newest videos
  videos/youtube/index.html            newest uploads, counts
"videos" fields: room = show in the Antichrist room (its words may be empty), song = in the
music section, series = in the Path 32 section, draft = a cut or a test, only in the YouTube index. Leave out private or personal uploads.
Songs and the Path 32 list in the room are plain HTML, edited by hand.
First written Dec 29, 2026.
"""
import json, os, re, html
from datetime import date, timedelta
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
D = json.load(open(R + 'tools/antichrist-daily.json', encoding='utf8'))
V = {v['id']: v for v in D['videos']}
e = lambda s: html.escape(s, quote=False)
W = lambda i: f'https://www.youtube.com/watch?v={i}'
T = lambda i: f'https://i.ytimg.com/vi/{i}/mqdefault.jpg'


def nice(d, week=False):
    if d == 'between':  # YouTube gave no exact day
        return 'Between November 12 and December 13, 2026'
    if len(d) == 7:
        return date.fromisoformat(d + '-01').strftime('%B %Y')
    d = date.fromisoformat(d)
    return (d.strftime('%A, ') if week else '') + d.strftime('%B ') + f'{d.day}, {d.year}'


def put(f, name, body):
    s = open(R + f, encoding='utf8').read()
    a, b = f'<!-- daily:{name} -->', f'<!-- /daily:{name} -->'
    assert s.count(a) == 1 and s.count(b) == 1, (f, name)
    i, j = s.index(a) + len(a), s.index(b)
    s = s[:i] + body + s[j:]
    open(R + f, 'w', encoding='utf8').write(s)


def item(x):
    if 'house' in x:
        return f'<li class="dr-h"><b>At the house:</b> {x["house"]}</li>'
    if 'video' in x:
        v = V[x['video']]
        ln = f' <span class="small">{v["len"]}</span>' if v['len'] else ''
        return (f'<li class="dr-v"><a class="dr-t" href="{W(v["id"])}" rel="noopener" tabindex="-1" aria-hidden="true"><img src="{T(v["id"])}" alt="" width="320" height="180" loading="lazy" decoding="async"></a>'
                f'<div><a href="{W(v["id"])}" rel="noopener">{e(v["title"])}</a>{ln}' + (f'<br>{x["text"]}' if x['text'] else '') + '</div></li>')
    return f'<li><a href="{x["link"]}" rel="noopener">{x["label"]}</a>. {x["text"]}</li>'


# the record
first, last = date.fromisoformat(D['first']), date.fromisoformat(D['last'])
out, months, d, empty = [], [], last, []


def flush():
    if not empty:
        return
    lo, hi = empty[-1], empty[0]
    w = nice(str(hi)) if lo == hi else f'{lo.strftime("%B")} {lo.day} to {hi.day}, {hi.year}'
    out.append('<p class="dr-none">' + ''.join(f'<span id="{x}"></span>' for x in empty) + f'<b>{w}.</b> Nothing kept for {"this day" if lo == hi else "these days"}.</p>')
    empty.clear()


while d >= first:
    k = d.strftime('%Y-%m')
    if k not in months:
        flush()
        months.append(k)
        out.append(f'<h2 class="dr-m" id="m-{k}">{d.strftime("%B %Y")}</h2>')
    if D['days'].get(str(d)):
        flush()
        out.append(f'<section class="rm" id="{d}">\n<h2>{nice(str(d), True)}</h2>\n<ul class="dr">\n' + '\n'.join(item(x) for x in D['days'][str(d)]) + '\n</ul>\n</section>')
    else:
        empty.append(d)
    d -= timedelta(1)
flush()
put('antichrist/daily-record/index.html', 'days', '\n' + '\n\n'.join(out) + '\n')
put('antichrist/daily-record/index.html', 'months', ''.join(f'<a href="#m-{k}">{nice(k)}</a>' for k in months))

# the room: the three latest days
lat = []
for k in list(D['days'])[:3]:
    x = next((i for i in D['days'][k] if 'house' not in i), D['days'][k][0])
    t = x.get('label') or (e(V[x['video']]['title']) if 'video' in x else 'At the house')
    u = date.fromisoformat(k)
    lat.append(f'<li><a href="/antichrist/daily-record/#{k}"><b>{u.strftime("%b")} {u.day}</b> {t}</a></li>')
put('antichrist/index.html', 'latest', '<ul class="ar-old">' + ''.join(lat) + '</ul>')


def card(v, note, h=''):
    m = nice(v['date']) + (f' &middot; {v["len"]}' if v['len'] else '')
    return (f'<li><a href="{W(v["id"])}" rel="noopener"><img src="{T(v["id"])}" width="320" height="180" loading="lazy" decoding="async" alt=""><b>{e(v["title"])}</b>'
            f'<span class="meta">{m}.{" " + e(note) if note else ""}</span></a></li>')


put('antichrist/index.html', 'videos', '\n' + '\n'.join(card(v, v['room']) for v in [v for v in D['videos'] if 'room' in v][:6]) + '\n')
put('videos/index.html', 'videos', '\n' + '\n'.join(card(v, '') for v in [v for v in D['videos'] if v['kind'] == 'video' and len(v['date']) == 10 and 'draft' not in v][:12]) + '\n')

# the YouTube index
f = 'videos/youtube/index.html'
yv = lambda vs: ''.join(
    f'<li class="yv" data-hay="{html.escape(v["title"].lower())}"><a href="{W(v["id"])}" rel="noopener"><img src="{T(v["id"])}" alt="" width="320" height="180" loading="lazy" decoding="async"><span class="yv-t">{e(v["title"])}</span></a>'
    f'<span class="yv-m">{nice(v["date"])}{" &middot; Short" if v["kind"] == "short" else ""}</span></li>' for v in vs)
new = [v for v in D['videos'] if v['date'][:4].isdigit() and int(v['date'][:4]) > 2026]
put(f, 'uploads', yv([v for v in D['videos'] if v not in new]))
# every year after 2026 gets its own shelf, above 2026
Y = sorted({v['date'][:4] for v in new}, reverse=True)
n = lambda y: sum(v['date'][:4] == y for v in new)
put(f, 'newer', '\n'.join(f'<section class="yr" id="y{y}"><h2>{y} <span class="yr-n">{n(y)} video{"" if n(y) == 1 else "s"}</span></h2><ul class="yvs">{yv([v for v in new if v["date"][:4] == y])}</ul></section>' for y in Y))
put(f, 'chips', ''.join(f'<a href="#y{y}">{y} <span>{n(y)}</span></a>' for y in Y))
s = open(R + f, encoding='utf8').read()
ids = re.findall(r'<li class="yv"[^>]*><a href="[^"]*v=([\w-]+)"', s)
assert len(ids) == len(set(ids)), 'a video is in the index twice'
y = s[s.index('id="y2026"'):s.index('id="y2025"')].count('<li class="yv"')
s = re.sub(r'(#y2026">2026 <span>)\d+', rf'\g<1>{y}', s)
s = re.sub(r'(id="y2026"><h2>2026 <span class="yr-n">)\d+', rf'\g<1>{y}', s)
s = re.sub(r'(<span id="yt-n">)\d+', rf'\g<1>{len(ids)}', s)
s = re.sub(r'(<span id="yt-d">)[^<]*', rf'\g<1>{nice(D["videos"][0]["date"])}', s)
open(R + f, 'w', encoding='utf8').write(s)
print('days', len(D['days']), 'record', first, 'to', last, '| uploads', len(ids), '| 2026', y)
