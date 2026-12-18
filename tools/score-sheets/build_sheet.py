#!/usr/bin/env python3
"""Build one final score sheet page in the Dec 5, 2026 outline.

Usage: write a content file like sheets/every-breath-you-take.py, then from the repository root run
    python3 tools/score-sheets/sheets/<song>.py .
Lines are written {L12} in the content file. The page prints the words given for that
line in SHEET['line_text'] (filled by whoever builds the page), or "line 12" if none is given.
"""
import html, json, os, re, shutil

STR = {
    'book': ('s-book', 'The book says it'),
    'corr': ('s-corr', 'A correspondence'),
    'ours': ('s-ours', 'Our reading'),
    'poss': ('s-poss', 'Possible'),
    'weak': ('s-weak', 'Weak'),
}

# Tree of Life drawing used by the decode list (viewBox 0 0 320 602)
XY = {1: (160, 34), 2: (268, 112), 3: (52, 112), 4: (268, 218), 5: (52, 218),
      6: (160, 262), 7: (268, 358), 8: (52, 358), 9: (160, 430), 10: (160, 552)}
PATHS = {11: (1, 2), 12: (1, 3), 13: (1, 6), 14: (2, 3), 15: (2, 6), 16: (2, 4), 17: (3, 6),
         18: (3, 5), 19: (4, 5), 20: (4, 6), 21: (4, 7), 22: (5, 6), 23: (5, 8), 24: (6, 7),
         25: (6, 9), 26: (6, 8), 27: (7, 8), 28: (7, 9), 29: (7, 10), 30: (8, 9), 31: (8, 10),
         32: (9, 10)}


def route_svg(lit_paths, lit_spheres, label, width=62):
    def line(p, **kw):
        a, b = PATHS[p]
        (x1, y1), (x2, y2) = XY[a], XY[b]
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'
    out = [f'<svg viewBox="0 0 320 602" width="{width}" height="{round(width*602/320)}" role="img" '
           f'aria-label="{html.escape(label)}" focusable="false">',
           '<g stroke="rgba(226,184,74,.30)" stroke-width="10" stroke-linecap="round">']
    out += [line(p) for p in sorted(PATHS)]
    out.append('</g><g stroke="#f3c34f" stroke-width="26" stroke-linecap="round">')
    out += [line(p) for p in lit_paths]
    out.append('</g>')
    for s in range(1, 11):
        x, y = XY[s]
        if s in lit_spheres:
            out.append(f'<circle cx="{x}" cy="{y}" r="40" fill="#f3c34f" stroke="#fff3c4" stroke-width="10"/>')
        else:
            out.append(f'<circle cx="{x}" cy="{y}" r="30" fill="#0b1024" stroke="rgba(226,184,74,.55)" stroke-width="9"/>')
    out.append('</svg>')
    return ''.join(out)


class Fmt:
    """{L12} becomes the words the content file gives for line 12 in its line_text, or "line 12" if it gives none."""
    def __init__(self, line_text):
        self.t = {int(k): v for k, v in (line_text or {}).items()}

    def __call__(self, s):
        s = html.escape(s, quote=False)
        s = re.sub(r'\}\s+\{L', '}, {L', s)
        def slot(m):
            n = int(m.group(1))
            t = self.t.get(n)
            return ('\u201c' + html.escape(t, quote=False) + '\u201d') if t else f'line {n}'
        s = re.sub(r'\{L(\d+)\}', slot, s)
        if s.startswith('line '):
            s = 'L' + s[1:]
        s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
        return s


def chip(key, note=''):
    cls, word = STR[key]
    text = word + (', ' + note if note else '') + '.'
    return f'<span class="str {cls}">{html.escape(text)}</span>'


def who(w):
    return f' <span class="who">({html.escape(w)})</span>' if w else ''


def render_link(f, L):
    k = L.get('str', 'corr')
    parts = [f'<li class="k-{k}">']
    head = f'<b class="srcname">{f(L["src"])}:</b> ' if L.get('src') else ''
    q = ''
    if L.get('q'):
        end = '' if L['q'].rstrip()[-1:] in '.?!,;:' else '.'
        q = f'“{f(L["q"])}”{end} '
    parts.append(f'<p>{head}{q}{f(L.get("why", ""))}</p>')
    parts.append(f'<p class="verdict">{chip(k, L.get("note", ""))}{who(L.get("who", ""))}</p></li>')
    return ''.join(parts)


def build(S, root):
    f = Fmt(S.get('line_text'))
    url = 'https://abbeyofthelema.com/' + S['dir'].strip('/') + '/'
    page = os.path.join(root, S['dir'], 'index.html')
    old = open(page, encoding='utf-8').read()

    # keep the copy as filed, once
    if S.get('keep_as_filed') and not os.path.exists(os.path.join(root, S['dir'], 'as-filed', 'index.html')):
        keep_as_filed(root, S, old, url)

    body_start = old[old.index('<body'):old.index('<main id="main" class="wrap">')]
    tail = old[old.index('</main>'):]

    title = f'{S["title"]} by {S["artist"]} ({S["year"]}) Meaning: Score Sheet | Abbey of Thelema'
    desc = S['meta_description']
    ld = {"@context": "https://schema.org", "@type": "Article",
          "headline": f'{S["title"]} by {S["artist"]} ({S["year"]}): Meaning on the Tree of Life, Score Sheet',
          "about": {"@type": "MusicRecording", "name": S['title'],
                    "byArtist": {"@type": "MusicGroup", "name": S['artist']}, "datePublished": S['year']},
          "author": {"@type": "Organization", "name": "Abbey of Thelema"},
          "datePublished": S['first_posted'], "dateModified": S['iso_date'], "inLanguage": "en",
          "mainEntityOfPage": url, "url": url, "description": desc}
    head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="article">
<meta name="color-scheme" content="light">
<link rel="stylesheet" href="/assets/style.css">
<link rel="stylesheet" href="/assets/frame.css">
<link rel="stylesheet" href="/assets/site-tree.css">
<link rel="stylesheet" href="/assets/score-sheet.css">
<link rel="preload" href="/assets/fonts/imfell-english.woff2" as="font" type="font/woff2" crossorigin>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
'''
    # the Score Sheets room is linked once it exists
    room = os.path.exists(os.path.join(root, 'score-sheets', 'index.html'))
    home = '<a href="/score-sheets/">Score sheets</a>' if room else '<a href="/decodes/">The decodes</a>'
    # a sheet that sits in another room (the House) may give its own breadcrumb and place line
    crumbs = S.get('crumbs_html') or (f'{home} &gt; '
             f'<span aria-current="page">{html.escape(S["title"])} (score sheet)</span>')
    place = S.get('place_html') or ('Your place on the Tree: <a href="/climb/yesod/">Yesod</a>, the Decodes. '
             '<a href="/climb/tiphareth/">Up</a> to Tiphareth. <a href="/climb/">Down</a> to Malkuth, the door.')
    M = ['<main id="main" class="wrap">',
         f'<nav class="crumbs" aria-label="Breadcrumb">{crumbs}</nav>',
         f'<p class="place">{place}</p>',
         '<article class="sheet">',
         '<p class="kicker">Score sheet</p>',
         f'<h1>{html.escape(S["title"])}: Meaning on the Tree of Life</h1>',
         f'<p class="byline">{f(S["byline"])}</p>']

    # the glance box
    g = S['glance']
    M.append('<section class="glance" aria-label="The song at a glance">')
    M.append(route_svg(S['route']['paths'], S['route']['spheres'], S['route']['label']))
    M.append('<dl>' + ''.join(f'<dt>{html.escape(k)}</dt><dd>{f(v)}</dd>' for k, v in g) + '</dl></section>')

    # contents, so a long sheet can be walked by tapping
    toc = [('song', 'The song'), ('climb', 'The climb'), ('best', 'The best finds'), ('lines', 'Line by line'),
           ('voice', 'The voice'), ('screen', 'The screen'), ('story', 'The story'),
           ('dropped', 'Weak and dropped'), ('unknown', 'Still unknown'), ('who', 'Who found what')]
    M.append('<nav class="toc" aria-label="On this sheet"><span class="lbl">On this sheet:</span> '
             + ' · '.join(f'<a href="#{i}">{t}</a>' for i, t in toc) + '</nav>')

    # 1 the song
    M.append('<section id="song"><h2>The song</h2><ul class="song">')
    for k, v in S['song']:
        M.append(f'<li><span class="lbl">{html.escape(k)}:</span> {f(v)}</li>')
    M.append('</ul></section>')

    # 2 the climb
    M.append('<section id="climb"><h2>The climb</h2>')
    for c in S['climb']:
        if c.get('card'):
            img, cap = c['card']
            M.append(f'<figure class="cardpic"><img src="{img}" alt="{html.escape(cap)}, from the 1909 Waite deck" '
                     f'width="90" height="159" loading="lazy"><figcaption>{html.escape(cap)}</figcaption></figure>')
        M.append(f'<p><span class="lbl">{html.escape(c["h"])}:</span> {f(c["text"])}'
                 + (f' {chip(c["str"], c.get("note", ""))}' if c.get('str') else '')
                 + who(c.get('who', '')) + '</p>')
    M.append('<div class="clear"></div></section>')

    # 3 the best finds
    M.append('<section id="best"><h2>The best finds</h2><ol class="best">')
    for b in S['best']:
        M.append(f'<li class="k-{b["str"]}">')
        M.append(f'<p class="where"><span class="part">{html.escape(b["part"])}</span>{f(b["where"])}</p>')
        M.append(f'<blockquote class="src"><cite>{html.escape(b["cite"])}</cite>'
                 + ''.join(f'<p>“{f(q)}”</p>' for q in b['quote']) + '</blockquote>')
        for w in b['why']:
            M.append(f'<p>{f(w)}</p>')
        M.append(f'<p class="verdict">{chip(b["str"], b.get("note", ""))}{who(b["who"])}</p></li>')
    M.append('</ol></section>')

    # 4 line by line
    M.append('<section id="lines"><h2>Line by line</h2>')
    if S.get('lines_note'):
        M.append(f'<p>{f(S["lines_note"])}</p>')
    for ln in S['lines']:
        M.append('<div class="line">')
        M.append(f'<p class="where"><span class="part">{html.escape(ln["part"])}</span>{f(ln["where"])}</p>')
        M.append(f'<p class="hear"><span class="lbl">What anyone hears:</span> {f(ln["hear"])}</p>')
        M.append(f'<p class="tree"><span class="lbl">What the Tree shows:</span> {f(ln["tree"])}</p>')
        if ln.get('links'):
            M.append('<ul class="links">' + ''.join(render_link(f, L) for L in ln['links']) + '</ul>')
        M.append('</div>')
    M.append('</section>')

    # 5 to 9
    for sid, h, key in (('voice', 'The voice', 'voice'), ('screen', 'The screen', 'screen'),
                        ('story', 'The story', 'story'), ('dropped', 'Weak and dropped', 'dropped'),
                        ('unknown', 'Still unknown', 'unknown')):
        M.append(f'<section id="{sid}"><h2>{h}</h2><ul class="plain">')
        M += [f'<li>{f(x)}</li>' for x in S[key]]
        M.append('</ul></section>')

    # 10 who found what
    M.append('<section id="who"><h2>Who found what</h2><dl class="who-found">')
    for k, v in S['who']:
        M.append(f'<dt>{html.escape(k)}</dt><dd>{f(v)}</dd>')
    M.append('</dl></section>')

    M.append('<section class="made" aria-label="How this sheet was made">'
             + ''.join(f'<p>{f(x)}</p>' for x in S['made']) + '</section>')
    M.append('</article>')
    M.append('<nav class="sub" aria-label="More">' + (('<a href="/score-sheets/">All score sheets</a> · <a href="/decodes/">Antichrist\u2019s decodes</a>') if room else '<a href="/decodes/">All decodes</a>') + '</nav>\n')
    out = head + body_start + '\n'.join(M) + '\n' + tail
    open(page, 'w', encoding='utf-8').write(out)
    return page


def keep_as_filed(root, S, old, url):
    """Copy the page as the house filed it to as-filed/, kept out of search, with one line on top."""
    af_url = url + 'as-filed/'
    s = old.replace(f'<link rel="canonical" href="{url}">',
                    f'<link rel="canonical" href="{af_url}">\n<meta name="robots" content="noindex,follow">')
    s = s.replace(f'<meta property="og:url" content="{url}">', f'<meta property="og:url" content="{af_url}">')
    s = re.sub(r'<title>(.*?) \| Abbey of Thelema</title>', r'<title>\1 (as filed) | Abbey of Thelema</title>', s, count=1)
    note = ('<p class="as-filed-note">This is the sheet exactly as the house filed it, with how it was made. '
            f'The final score sheet for this song is <a href="{url.replace("https://abbeyofthelema.com", "")}">here</a>.</p>')
    if '<article>' in s:
        s = s.replace('<article>', '<article>\n' + note, 1)
    else:
        s = s.replace('<main id="main" class="wrap">', '<main id="main" class="wrap">\n' + note, 1)
    s = s.replace('<link rel="stylesheet" href="/assets/site-tree.css">',
                  '<link rel="stylesheet" href="/assets/site-tree.css">\n<link rel="stylesheet" href="/assets/score-sheet.css">', 1)
    d = os.path.join(root, S['dir'], 'as-filed')
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
