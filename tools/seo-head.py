#!/usr/bin/env python3
"""Search and share labels for every page. Safe to run again at any time: it only adds what a page lacks.

  python3 tools/seo-head.py           add the missing labels to every page's <head>
  python3 tools/seo-head.py --check   change nothing, list what is missing

What it adds, and only inside <head>:
  - an absolute canonical address (where it was relative or missing)
  - og:title, og:description, og:url, og:type where a page had none
  - og:site_name, og:image (the share picture), twitter:card
  - a robots line that lets Google show large previews
  - the site icon links
  - structured data (JSON-LD) on pages that had none, built from the page's own title,
    description and breadcrumb line
  - breadcrumb data on pages that show a breadcrumb line but had none in their data

It never touches <body>, never removes a line, and skips pages that only redirect,
the 404 page and the design board (which is marked noindex).
First written Dec 25, 2026.
"""
import os, re, sys, json, html

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
S = 'https://abbeyofthelema.com'
IMG = S + '/assets/share/abbey-of-thelema.jpg'
IMG_ALT = 'Abbey of Thelema: an amethyst ring engraved with an eye, a rose cross and the words INRI and TARO'
SITE = {"@type": "WebSite", "name": "Abbey of Thelema", "url": S + "/"}
ORG = {"@type": "Organization", "name": "Abbey of Thelema", "url": S + "/"}
SKIP_PREFIX = ('design-board/',)
SKIP_FILES = ('404.html',)
HUBS = {'/videos/', '/videos/youtube/', '/house/', '/house/journals/', '/tree/', '/tiktok/'}
CHECK = '--check' in sys.argv


def url_of(rel):
    if rel == 'index.html':
        return '/'
    if rel.endswith('/index.html'):
        return '/' + rel[:-10]
    return '/' + rel


def esc(x):
    return html.escape(x, quote=True)


def meta(h, name, attr='name'):
    m = re.search(r'<meta[^>]+%s=["\']%s["\'][^>]*>' % (attr, re.escape(name)), h, re.I)
    if not m:
        return None
    c = re.search(r'content=(["\'])(.*?)\1', m.group(0), re.S)
    return html.unescape(c.group(2)) if c else ''


def text(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()


def short_title(t):
    return re.sub(r'\s*(\||·)\s*(Abbey of Thelema|Ziusudra)\s*$', '', t).strip()


def crumbs(s, url, name):
    m = re.search(r'<nav class="crumbs" aria-label="Breadcrumb">(.*?)</nav>', s, re.S)
    if not m:
        return None
    items = []
    for a in re.finditer(r'<a href="([^"]+)"[^>]*>(.*?)</a>', m.group(1), re.S):
        href = a.group(1)
        if not href.startswith('/'):
            continue
        items.append((text(a.group(2)), S + href))
    cur = re.search(r'<span aria-current="page">(.*?)</span>', m.group(1), re.S)
    items.append((text(cur.group(1)) if cur else name, S + url))
    if len(items) < 2:
        return None
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                for i, (n, u) in enumerate(items)]}


def structured(s, h, url, title, desc):
    name = short_title(title)
    out = []
    base = {"@context": "https://schema.org"}
    if url == '/':
        d = dict(base, **{"@type": "WebSite", "name": "Abbey of Thelema", "url": S + "/", "description": desc,
                          "inLanguage": "en", "publisher": ORG,
                          "potentialAction": {"@type": "SearchAction",
                                              "target": {"@type": "EntryPoint",
                                                         "urlTemplate": S + "/search/?q={search_term_string}"},
                                              "query-input": "required name=search_term_string"}})
        out.append(d)
    else:
        sheet = re.match(r'^(.*?) by (.*?): Score Sheet, Line by Line$', name)
        if sheet and url.startswith('/house/'):
            d = dict(base, **{"@type": "Article", "headline": name,
                              "about": {"@type": "MusicRecording", "name": sheet.group(1),
                                        "byArtist": {"@type": "MusicGroup", "name": sheet.group(2)}},
                              "author": ORG, "publisher": ORG, "inLanguage": "en",
                              "mainEntityOfPage": S + url, "url": S + url, "description": desc})
        else:
            typ = 'CollectionPage' if url in HUBS else ('AboutPage' if url == '/about/' else 'WebPage')
            d = dict(base, **{"@type": typ, "name": name, "description": desc, "url": S + url, "inLanguage": "en"})
            if url.startswith('/book/ziusudra/docs/'):
                d["isPartOf"] = {"@type": "Book", "name": "Ziusudra", "url": S + "/book/ziusudra/"}
            else:
                d["isPartOf"] = SITE
        out.append(d)
        b = crumbs(s, url, name)
        if b:
            out.append(b)
    return ['<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False).replace('</', '<\\/') + '</script>'
            for x in out]


def patch(rel):
    p = R + rel
    s = open(p, encoding='utf-8').read()
    m = re.search(r'<head[^>]*>(.*?)</head>', s, re.S | re.I)
    if not m:
        return None
    h = m.group(1)
    if re.search(r'http-equiv=["\']refresh', h, re.I):
        return None
    rob = meta(h, 'robots')
    if rob and 'noindex' in rob:
        return None
    url = url_of(rel)
    t = re.search(r'<title[^>]*>(.*?)</title>', h, re.S | re.I)
    title = html.unescape(t.group(1).strip()) if t else ''
    desc = meta(h, 'description') or ''
    notes = []
    new_h = h
    # 1 canonical: make a relative one absolute
    c = re.search(r'<link rel="canonical" href="(/[^"]*)">', new_h)
    if c:
        new_h = new_h.replace(c.group(0), '<link rel="canonical" href="%s%s">' % (S, c.group(1)), 1)
        notes.append('canonical made absolute')
    add = []
    if not re.search(r'<link[^>]+rel=["\']canonical', new_h, re.I):
        add.append('<link rel="canonical" href="%s%s">' % (S, url)); notes.append('canonical')
    if meta(h, 'og:title', 'property') is None and title:
        add.append('<meta property="og:title" content="%s">' % esc(title)); notes.append('og:title')
    if meta(h, 'og:description', 'property') is None and desc:
        add.append('<meta property="og:description" content="%s">' % esc(desc)); notes.append('og:description')
    if meta(h, 'og:url', 'property') is None:
        add.append('<meta property="og:url" content="%s%s">' % (S, url)); notes.append('og:url')
    if meta(h, 'og:type', 'property') is None:
        add.append('<meta property="og:type" content="website">'); notes.append('og:type')
    if meta(h, 'og:site_name', 'property') is None:
        add.append('<meta property="og:site_name" content="Abbey of Thelema">'); notes.append('og:site_name')
    if meta(h, 'og:image', 'property') is None:
        add += ['<meta property="og:image" content="%s">' % IMG,
                '<meta property="og:image:width" content="1200">',
                '<meta property="og:image:height" content="630">',
                '<meta property="og:image:alt" content="%s">' % esc(IMG_ALT)]
        notes.append('og:image')
    if meta(h, 'twitter:card') is None:
        add.append('<meta name="twitter:card" content="summary_large_image">'); notes.append('twitter:card')
    if rob is None:
        add.append('<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">')
        notes.append('robots')
    if not re.search(r'<link[^>]+rel=["\'](?:shortcut )?icon["\']', h, re.I):
        add += ['<link rel="icon" href="/favicon.ico" sizes="48x48">',
                '<link rel="icon" type="image/png" sizes="192x192" href="/assets/share/icon-192.png">',
                '<link rel="apple-touch-icon" href="/assets/share/apple-touch-icon.png">']
        notes.append('icon')
    if add:
        og = list(re.finditer(r'<meta property="og:[^>]*>', new_h))
        if og:
            at = og[-1].end()
        else:
            d = re.search(r'<meta name="description"[^>]*>', new_h) or re.search(r'</title>', new_h)
            at = d.end() if d else 0
        new_h = new_h[:at] + '\n' + '\n'.join(add) + new_h[at:]
    if 'application/ld+json' not in s and title:
        ld = structured(s, h, url, title, desc)
        new_h = new_h.rstrip('\n') + '\n' + '\n'.join(ld) + '\n'
        notes.append('structured data')
    elif '"BreadcrumbList"' not in s and title and '%s%s"' % (S, url) in (re.search(r'<link rel="canonical"[^>]*>', new_h) or [''])[0]:
        # a page that shows a breadcrumb line but had no breadcrumb data: build it from that line
        b = crumbs(s, url, short_title(title))
        if b:
            new_h = new_h.rstrip('\n') + '\n<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False).replace('</', '<\\/') + '</script>\n'
            notes.append('breadcrumb data')
    if not notes:
        return []
    if not CHECK:
        new = s[:m.start(1)] + new_h + s[m.end(1):]
        # nothing outside <head> may change, and no old head line may be lost
        assert new[m.start(1) + len(new_h):] == s[m.end(1):] and new[:m.start(1)] == s[:m.start(1)]
        old_lines = [l for l in h.split('\n') if l.strip() and 'rel="canonical" href="/' not in l]
        assert all(l in new_h for l in old_lines), rel
        open(p, 'w', encoding='utf-8').write(new)
    return notes


def main():
    changed = 0; tally = {}
    for d, ds, fs in os.walk(R):
        ds[:] = [x for x in ds if x != '.git']
        for f in sorted(fs):
            if not f.endswith('.html'):
                continue
            rel = os.path.join(d, f)[len(R):]
            if rel in SKIP_FILES or rel.startswith(SKIP_PREFIX):
                continue
            n = patch(rel)
            if n:
                changed += 1
                for k in n:
                    tally[k] = tally.get(k, 0) + 1
                if CHECK:
                    print(url_of(rel), '|', ', '.join(n))
    print(('would change' if CHECK else 'changed'), changed, 'pages', tally)


if __name__ == '__main__':
    main()
