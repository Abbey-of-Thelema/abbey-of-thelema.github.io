#!/usr/bin/env python3
"""Keeps sitemap.xml and llms.txt in step with the pages. Safe to run again at any time.

  python3 tools/seo-sitemap.py           write sitemap.xml and llms.txt
  python3 tools/seo-sitemap.py --check   change nothing, say what is out of date

sitemap.xml
  - lists pages only, never PDFs (PDFs came out on Dec 20, 2026 so Google sends people to the page)
  - a page is listed when it is a real page: not a redirect stub, not marked noindex, not the 404 page,
    and its canonical address is its own address
  - lastmod is the day the page's file last changed in git (commits that only add head labels,
    with a message starting "Search labels", are not counted)
  - entries already there keep their place; new pages are added at the end; nothing is removed
    (entries whose page is gone are only reported)

llms.txt
  - rewrites only the sections named in SECTIONS below, from each page's own title and description
  - every other section (Start here, Library books, Antichrist, The House, Requests) is left as it is
First written Dec 25, 2026.
"""
import os, re, sys, json, html, subprocess

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
S = 'https://abbeyofthelema.com'
CHECK = '--check' in sys.argv


def url_of(rel):
    if rel == 'index.html':
        return '/'
    if rel.endswith('/index.html'):
        return '/' + rel[:-10]
    return '/' + rel


def pages():
    out = {}
    for d, ds, fs in os.walk(R):
        ds[:] = [x for x in ds if x != '.git']
        for f in fs:
            if not f.endswith('.html'):
                continue
            rel = os.path.join(d, f)[len(R):]
            s = open(R + rel, encoding='utf-8').read()
            m = re.search(r'<head[^>]*>(.*?)</head>', s, re.S | re.I)
            h = m.group(1) if m else ''
            url = url_of(rel)
            t = re.search(r'<title[^>]*>(.*?)</title>', h, re.S)
            de = re.search(r'<meta name="description" content="([^"]*)"', h)
            c = re.search(r'<link rel="canonical" href="([^"]*)"', h)
            rob = re.search(r'<meta name="robots" content="([^"]*)"', h)
            ogt = re.search(r'<meta property="og:type" content="([^"]*)"', h)
            lds = []
            for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
                try:
                    lds.append(json.loads(x))
                except Exception:
                    pass
            canon = c.group(1) if c else ''
            if canon.startswith('/'):
                canon = S + canon
            out[url] = dict(rel=rel, title=html.unescape(t.group(1).strip()) if t else '',
                            desc=html.unescape(de.group(1)) if de else '', canon=canon,
                            refresh=bool(re.search(r'http-equiv=["\']refresh', h)),
                            noindex=bool(rob and 'noindex' in rob.group(1)),
                            ogtype=ogt.group(1) if ogt else '', ld=lds)
    return out


def listed(url, p):
    return not (p['refresh'] or p['noindex'] or url == '/404.html' or (p['canon'] and p['canon'] != S + url))


def git_dates():
    # Commits whose message starts with "Search labels" only add head labels, so they do not count as a change to the page.
    out = subprocess.run(['git', '-C', R, 'log', '--format=@%cs|%s', '--name-only', '--', '*.html'],
                         capture_output=True, text=True).stdout
    d = {}; cur = None
    for line in out.split('\n'):
        if line.startswith('@'):
            day, _, subject = line[1:].partition('|')
            cur = None if subject.startswith('Search labels') else day
        elif line.strip() and cur and line.strip() not in d:
            d[line.strip()] = cur
    return d


def short(t):
    return re.sub(r'\s*(\||·)\s*Abbey of Thelema\s*$', '', t).strip()


def label(p):
    for x in p['ld']:
        if isinstance(x, dict) and x.get('@type') in ('Article', 'CollectionPage', 'Book', 'WebPage', 'AboutPage'):
            n = x.get('headline') or x.get('name')
            if n:
                return short(n)
    return short(p['title'])


def line(url, p):
    return '- [%s](%s%s): %s' % (label(p).replace('[', '(').replace(']', ')'), S, url, re.sub(r'\s+', ' ', p['desc']).strip())


def is_sheet(url, p):
    return bool(re.search(r'-score-sheet/$|^/songs/[^/]+/[^/]+/score-sheet/$', url) or re.search(r'^/house/[^/]+/score-sheet/$', url)
                or (url.startswith('/house/') and 'Score Sheet' in p['title'] and url.count('/') == 3))


SECTIONS = [
    ("## Song meanings: Antichrist's decodes, one page each",
     lambda u, p: re.match(r'^/songs/[^/]+/[^/]+/$', u) and not is_sheet(u, p)),
    ("## Film meanings: Antichrist's decodes",
     lambda u, p: re.match(r'^/films/[^/]+/$', u)),
    ("## Score sheets: songs read line by line by the house",
     lambda u, p: is_sheet(u, p)),
    ("## Song meanings by artist",
     lambda u, p: re.match(r'^/songs/[^/]+/$', u)),
    ("## Symbol meanings",
     lambda u, p: re.match(r'^/symbols/[^/]+/$', u)),
    ("## The Tree of Life, sphere by sphere",
     lambda u, p: re.match(r'^/(tree|climb)/[^/]+/$', u)),
]


def main():
    P = pages()
    ok = {u: p for u, p in P.items() if listed(u, p)}
    # ---- sitemap
    sm = open(R + 'sitemap.xml', encoding='utf-8').read()
    dates = git_dates()
    have = re.findall(r'<loc>([^<]+)</loc>', sm)
    gone = [u for u in have if u[len(S):] not in ok]
    new = sm
    changed = 0
    for u in have:
        path = u[len(S):]
        if path in ok and dates.get(ok[path]['rel']):
            d = dates[ok[path]['rel']]
            pat = re.compile(r'(<loc>%s</loc>)(?:<lastmod>([^<]*)</lastmod>)?' % re.escape(u))
            m = pat.search(new)
            if m and m.group(2) != d:
                new = new[:m.start()] + m.group(1) + '<lastmod>%s</lastmod>' % d + new[m.end():]
                changed += 1
    missing = sorted(u for u in ok if S + u not in set(have))
    add = ''.join('<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n' % (S, u, dates.get(ok[u]['rel']) or '') for u in missing)
    add = add.replace('<lastmod></lastmod>', '')
    if add:
        new = new.replace('</urlset>', add + '</urlset>')
    assert '.pdf</loc>' not in new
    print('sitemap: %d entries, %d dates updated, %d pages added, %d entries whose page is gone or moved' % (
        new.count('<url>'), changed, len(missing), len(gone)))
    for u in missing:
        print('  added', u)
    for u in gone:
        print('  CHECK (still listed, page gone, redirected or canonical elsewhere):', u)
    # ---- llms.txt
    ll = open(R + 'llms.txt', encoding='utf-8').read()
    new_ll = ll
    for head, test in SECTIONS:
        rows = [line(u, p) for u, p in sorted(ok.items()) if test(u, p)]
        if not rows:
            continue
        sec = head + '\n\n' + '\n'.join(rows) + '\n'
        if head + '\n' in new_ll:
            new_ll = re.sub(re.escape(head) + r'\n.*?(?=\n## |\Z)', lambda m: sec, new_ll, count=1, flags=re.S)
        else:
            new_ll = new_ll.replace('## Library\n', sec + '\n## Library\n', 1)
        print('llms.txt: %s: %d pages' % (head[3:], len(rows)))
    if CHECK:
        print('sitemap.xml', 'is up to date' if new == sm else 'NEEDS AN UPDATE')
        print('llms.txt', 'is up to date' if new_ll == ll else 'NEEDS AN UPDATE')
        return
    open(R + 'sitemap.xml', 'w', encoding='utf-8').write(new)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(new_ll)


if __name__ == '__main__':
    main()
