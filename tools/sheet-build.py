#!/usr/bin/env python3
"""Build a score sheet page in the new sheet design from a sheet written in the In the End form.

The In the End form is plain text with these sections, in this order:
  TOP, LINE BY LINE, THE VOICE, THE CLIMB, THE SCREEN, A-HA LIST, THE DROPPED LIST, STILL UNKNOWN
Line entries start "L2." (or "L3 and L4.", "L20 to L22.") with [LYRIC Ln · singer · "key" "lyric"] slots,
then a "Who:" line, lettered finds ("a. A-HA. Book: ... A correspondence. (Conquest)"),
and "PROFANE:" and "INITIATE:" lines. A line that starts with "- " is a list item.

Usage:
  python3 tools/sheet-build.py SHEET.txt --page house/<song>/score-sheet/ [--also house/<song>/]
  python3 tools/sheet-build.py --from-html house/<song>/score-sheet/index.html --text-out sheet.txt
      (pulls the sheet text out of a posted page's .posted-text box; with --page it also builds)

Options:
  --page DIR        folder to write index.html into (its URL is the canonical address)
  --also DIR        another folder that shows the same sheet (repeatable)
  --frame FILE      page whose header, nav and footer are copied (default: the page being replaced,
                    else house/index.html)
  --answer URL      link for "Mother's answer to the house" (default: <song>/moms-answer/ if it exists)
  --record URL      link for "How this was built" (default: <page>/record/ for songs/, <song>/record/ for house/)
  --link LABEL=URL  one more link in the row under the sheet, before "How this was built" (repeatable),
                    e.g. a member's solo sheet or Mother's score sheet
  --lyrics FILE     page or text file that already holds the song's lines by L number; used only to fill
                    slots that carry no lyric text. Lyrics are never typed: they come from text on the site.
  --credit TEXT     credit line under the sheet (default: "Built by Mother (Claude)")
  --cut             cut lyrics by the struck 7 + 3 rule (only for rebuilding the sheets made before Dec 6's ruling)
  --check           build and check only; print the warnings and a summary, write nothing
  --title/--artist/--album   override what is read from the TOP section

Rules the tool keeps:
  - A lyric shows as the sheet's slot has it, whole or in part: whoever fills the slot decides how much of
    the line goes in (Antichrist's ruling of Dec 6, order 2026-1206-805, which struck the 7 + 3 rule).
    The key word goes in the "Line N" label. Lyrics are never typed: they come from text on the site.
  - --cut applies the struck 7 + 3 rule, kept only so the sheets built under it can be rebuilt as they
    stand: 11+ words show the first 7, "…", the last 3; 4 to 10 words show the first (n/2 - 1) words
    (rounded down, at least 1), "…", the last word; 3 or fewer show the first word and "…".
  - Each find's grade sentence becomes a pill (A-HA first, then the grade, then "Tie: our reading"
    if the tie is our reading, then its kind). Members' names in brackets are set in .cred.
  - The public page is checked for clock times, dates, file names, order numbers, Editor notes and "Father";
    anything found is printed as a warning for a person to look at.
"""
import argparse
import html
import math
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://abbeyofthelema.com'

SECTIONS = ['TOP', 'LINE BY LINE', 'THE VOICE', 'THE CLIMB', 'THE SCREEN', 'A-HA LIST', 'THE DROPPED LIST', 'STILL UNKNOWN']
SEC_RE = re.compile(r'^(TOP|LINE BY LINE|THE VOICE|THE CLIMB|THE SCREEN|A-HA LIST|THE DROPPED LIST|STILL UNKNOWN)\b[:.]?\s*(.*)$')

GRADES = {  # sheet wording -> (class, pill label)
    'The book says it': ('says', 'The book says it'),
    'A correspondence': ('corr', 'Correspondence'),
    'Our reading': ('ours', 'Our reading'),
    'Possible': ('poss', 'Possible'),
    'Weak': ('weak', 'Weak'),
    'Contrast': ('contra', 'Contrast'),
}
QUAL = r'(?:\s*\([^()]{1,60}\))?(?:\s+here)?(?:\s+(?:at|on|for|in)\s+L\d+(?:\s*(?:and|to)\s*L?\d+)?)?(?:\s*\([^()]{1,60}\))?(?:;\s*the tie is our reading)?(?:\s*\([^()]{1,60}\))?'
GRADE_RE = re.compile(r'(The book says it|A correspondence|Our reading|Possible|Weak|Contrast)(' + QUAL + r')[.:](?=\s|$)')
KINDS = r'Tree|Card|Book|Myth|God|Hebrew|Count|Picture|Video|Sound|Number|Letter'
KIND_RE = re.compile(r'^((?:' + KINDS + r')(?:\s*(?:and|/|,|&)\s*(?:' + KINDS + r'))*)\s*:\s*')
MEMBERS = r'Conquest|War|Famine|Death|Hermes|Editor|Horologium|all four|All four|all six|All six|Mother|Mom'
CRED_RE = re.compile(r'\((?:' + MEMBERS + r')\b[^()]*\)')

warnings = []


def warn(msg):
    warnings.append(msg)


# ---------------------------------------------------------------- reading the sheet

class Blocks(HTMLParser):
    """Collects block texts (headings, paragraphs, list items) inside div.posted-text (or <main>)."""
    BLOCK = {'h1', 'h2', 'h3', 'h4', 'p', 'li', 'dt', 'dd', 'summary', 'td', 'th'}

    def __init__(self, root_class):
        super().__init__(convert_charrefs=True)
        self.root_class = root_class
        self.inside = False
        self.depth = 0
        self.done = False
        self.cur = None
        self.blocks = []

    def handle_starttag(self, tag, attrs):
        if self.done:
            return
        a = dict(attrs)
        if not self.inside:
            if self.root_class == 'main' and tag == 'main':
                self.inside, self.depth = True, 1
            elif tag == 'div' and self.root_class in (a.get('class') or '').split():
                self.inside, self.depth = True, 1
            return
        if tag == ('main' if self.root_class == 'main' else 'div'):
            self.depth += 1
        if tag in self.BLOCK:
            self.flush()
            self.cur = [tag, a.get('class') or '', []]
        elif tag == 'br' and self.cur:
            self.cur[2].append(' ')

    def handle_endtag(self, tag):
        if not self.inside or self.done:
            return
        if tag == ('main' if self.root_class == 'main' else 'div'):
            self.depth -= 1
            if self.depth == 0:
                self.flush()
                self.done = True
                return
        if tag in self.BLOCK and self.cur and self.cur[0] == tag:
            self.flush()

    def handle_data(self, data):
        if not self.inside or self.done:
            return
        if self.cur is None:
            if not data.strip():
                return
            self.cur = ['p', '', []]
        self.cur[2].append(data)

    def flush(self):
        if self.cur:
            text = ' '.join(''.join(self.cur[2]).split())
            if text:
                self.blocks.append((self.cur[0], self.cur[1], text))
        self.cur = None


def text_from_html(path):
    src = open(path, encoding='utf-8').read()
    root = 'posted-text' if 'class="posted-text' in src else 'main'
    p = Blocks(root)
    p.feed(src)
    lines = []
    for tag, cls, text in p.blocks:
        if tag in ('h1', 'h2') and re.search(r'\bPART \d+ of \d+\b', text):
            continue
        if text.startswith('HOW TO READ IT'):
            continue
        lines.append(('- ' + text) if tag == 'li' else text)
    return '\n'.join(lines) + '\n'


def split_sections(text):
    secs = {name: [] for name in SECTIONS}
    intro = {name: '' for name in SECTIONS}
    before = []
    cur = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        m = SEC_RE.match(line)
        if m and (m.group(2) == '' or m.group(2).startswith('(')):
            cur = m.group(1)
            rest = m.group(2).strip()
            if rest.startswith('(') and rest.endswith(')'):
                rest = rest[1:-1]
            intro[cur] = rest
            continue
        if cur is None:
            before.append(line)
        else:
            secs[cur].append(line)
    for name in SECTIONS:
        if not secs[name] and name != 'THE SCREEN':
            warn(f'section {name} is empty or missing')
    return secs, intro, before


def item(line):
    return line[2:].strip() if line.startswith(('- ', '• ', '* ')) else line


# ---------------------------------------------------------------- lyrics

CUT = False   # set by --cut: the 7 + 3 rule, struck by Antichrist on Dec 6 (order 2026-1206-805)

def show_lyric(line):
    return cut_lyric(line) if CUT else ' '.join(line.split())

def cut_lyric(line):
    line = ' '.join(line.split())
    for ell in ('...', '…'):
        if ell in line:
            left, right = line.split(ell, 1)
            lw, rw = left.split(), right.split()
            return ' '.join(lw[:7]) + ' … ' + ' '.join(rw[-3:]) if rw else ' '.join(lw[:7]) + ' …'
    w = line.split()
    n = len(w)
    if n == 0:
        return ''
    if n >= 11:
        return ' '.join(w[:7]) + ' … ' + ' '.join(w[-3:])
    if n >= 4:
        k = max(1, math.floor(n / 2 - 1))
        return ' '.join(w[:k]) + ' … ' + w[-1]
    return w[0] + ' …'


def lyrics_from(path):
    """L number -> line, from text already on the site (a page or a text file)."""
    src = open(path, encoding='utf-8').read()
    if path.endswith('.html'):
        src = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', src, flags=re.S)
        src = html.unescape(re.sub(r'<[^>]+>', '\n', src))
    out = {}
    for m in re.finditer(r'\bL0*(\d{1,3})\b\s*[.:·|)\]–—-]*\s*[“"]([^”"\n]{2,200})[”"]', src):
        out.setdefault(int(m.group(1)), m.group(2).strip())
    return out


# ---------------------------------------------------------------- pieces of markup

def esc(t):
    return html.escape(t, quote=False)


def creds(escaped):
    return CRED_RE.sub(lambda m: '<span class="cred">' + m.group(0) + '</span>', escaped)


def para(t):
    return creds(esc(t))


def cap(t):
    """A sentence whose label was lifted off starts with a capital letter."""
    return t[0].upper() + t[1:] if t and t[0].islower() else t


def extract_grade(t, where):
    found = []
    for m in GRADE_RE.finditer(t):
        pre = t[:m.start()].rstrip()
        if pre and pre[-1] not in '.!?…"”)]':
            continue
        found.append(m)
    if not found:
        return None, t
    m = found[0]
    same = [x for x in found if x.group(0) == m.group(0)]
    if len(same) < len(found):
        warn(f'{where}: more than one grade; the first is the pill, the others stay in the text: ' + ' | '.join(x.group(0) for x in found))
    words, qual = m.group(1), m.group(2) or ''
    tie = bool(re.search(r'the tie is our reading', qual))
    qual = re.sub(r';\s*the tie is our reading', '', qual).strip()
    cls, label = GRADES[words]
    if qual:
        label = label + ' ' + qual
    rest, last = '', 0
    for x in same:
        rest += t[last:x.start()] + ' '
        last = x.end()
    rest = re.sub(r'\s{2,}', ' ', (rest + t[last:]).strip())
    return (cls, label, tie), rest


def find_li(t, where, kinds=True):
    t = re.sub(r'^[a-z]{1,2}\.\s+', '', t)
    aha = False
    m = re.match(r'^A-HA\.\s*', t)
    if m:
        aha, t = True, t[m.end():]
    kind = None
    if kinds:
        m = KIND_RE.match(t)
        if m:
            kind, t = m.group(1), t[m.end():]
    grade, t = extract_grade(t, where)
    if grade is None and not aha:
        warn(f'{where}: no grade found: {t[:90]}')
    g = (['aha'] if aha else []) + ([grade[0]] if grade else [])
    pills = []
    if aha:
        pills.append('<span class="pill aha">A-HA</span>')
    if grade:
        pills.append(f'<span class="pill {grade[0]}">{esc(grade[1])}</span>')
        if grade[2]:
            pills.append('<span class="pill ours">Tie: our reading</span>')
    if kind:
        pills.append(f'<span class="kind">{esc(kind)}</span>')
    row = f'<div class="row">{"".join(pills)}</div>' if pills else ''
    return f'<li class="find" data-g="{" ".join(g)}">{row}<p>{para(cap(t))}</p></li>'


def lab_para(t):
    """'Start: text' -> label + paragraph, when the part before the colon is a short label."""
    m = re.match(r'^([^:"“”]{1,70}?):\s+(?!["“])(.+)$', t)
    if m and len(m.group(1).split()) <= 8 and not re.search(r'[.!?]', m.group(1)):
        return f'<p class="lab">{esc(m.group(1))}</p>\n<p>{para(cap(m.group(2)))}</p>'
    return f'<p>{para(t)}</p>'


def lead_bold(t):
    m = re.match(r'^([A-Z][^.:]{0,40}[.:])(\s.+)$', t)
    if m and len(m.group(1).split()) <= 5 and m.group(1).count('"') % 2 == 0:
        return f'<b>{esc(m.group(1))}</b>{creds(esc(m.group(2)))}'
    return para(t)


def range_label(rng):
    nums = re.findall(r'\d+', rng)
    if len(nums) == 1:
        return 'Line ' + nums[0]
    return 'Lines ' + re.sub(r'L(\d+)', r'\1', rng)


def split_slot(t):
    m = re.match(r'^(L\d+(?:\s*(?:,|and|to|&)\s*L?\d+)*)\.?\s*(.*)$', t)
    rng, rest = m.group(1), m.group(2)
    groups, texts, i = [], [], 0
    while True:
        j = rest.find('[LYRIC', i)
        if j < 0:
            texts.append(rest[i:])
            break
        texts.append(rest[i:j])
        depth, k = 0, j
        while k < len(rest):
            if rest[k] == '[':
                depth += 1
            elif rest[k] == ']':
                depth -= 1
                if depth == 0:
                    break
            k += 1
        groups.append(rest[j + 1:k])
        i = k + 1
    note = ' '.join(x.strip() for x in texts if x.strip())
    return rng, groups, note


def parse_group(g):
    body = g[len('LYRIC'):].strip()
    parts = [p.strip() for p in body.split('·')]
    lref = parts[0]
    rest = '·'.join(parts[2:]) if len(parts) > 2 else (parts[1] if len(parts) > 1 else '')
    keys = [k.strip().rstrip(',').strip() for k in re.findall(r'"([^"]+)"', rest.split('“')[0])]
    marked = re.findall(r'\[L(\d+)\]\s*“([^”]*)”', rest)
    nums = [int(x) for x in re.findall(r'L(\d+)', lref)]
    if marked:
        lyrics = [(int(n), x) for n, x in marked]
    else:
        quoted = re.findall(r'“([^”]*)”', rest)
        lyrics = [(nums[0] if nums else None, quoted[0] if quoted else None)]
    return lref, keys, lyrics


def entry_card(lines, lyric_map):
    head, body = lines[0], lines[1:]
    rng, groups, note = split_slot(head)
    first = re.search(r'\d+', rng).group(0)
    out = [f'<div class="card" id="l{first}">']
    if not groups:
        out.append(f'<p class="ln">{esc(range_label(rng))}</p>')
    for g in groups:
        lref, keys, lyrics = parse_group(g)
        key_txt = (' · ' + ', '.join(keys)) if keys else ''
        if len(lyrics) == 1:
            out.append(f'<p class="ln">{esc(range_label(lref) + key_txt)}</p>')
        else:
            out.append(f'<p class="ln">{esc(range_label(lref) + key_txt)}</p>')
        for n, text in lyrics:
            if text is None and n in lyric_map:
                text = lyric_map[n]
            if text:
                out.append(f'<p class="lyric">"{esc(show_lyric(text))}"</p>')
            else:
                warn(f'{rng}: slot L{n} has no lyric text on the site to fill it')
    if note:
        out.append(f'<p class="note">{para(note)}</p>')
    who = [x for x in body if x.startswith('Who:')]
    finds = [x for x in body if re.match(r'^[a-z]{1,2}\.\s', x)]  # a. to z., then aa., ab. ...
    prof = [x for x in body if x.startswith('PROFANE:')]
    init = [x for x in body if x.startswith('INITIATE:')]
    other = [x for x in body if x not in who + finds + prof + init]
    for w in who:
        out.append(f'<p class="who">{para(w)}</p>')
    if prof or init:
        pi = ['<div class="pi">']
        for p in prof:
            pi.append(f'<span class="lab">Profane</span><span>{para(cap(p[len("PROFANE:"):].strip()))}</span>')
        for p in init:
            pi.append(f'<span class="lab">Initiate</span><span>{para(cap(p[len("INITIATE:"):].strip()))}</span>')
        pi.append('</div>')
        out.append(''.join(pi))
    elif finds:
        warn(f'{rng}: no PROFANE / INITIATE lines')
    if finds:
        out.append('<ol class="finds">')
        for f in finds:
            out.append(find_li(f, rng))
        out.append('</ol>')
    for o in other:
        out.append(f'<p class="note">{para(item(o))}</p>')
    out.append('</div>')
    return '\n'.join(out)


def aha_items(lines):
    text = ' '.join(item(x) for x in lines)
    if len(lines) > 1:
        parts = [item(x) for x in lines]
    else:
        parts = re.split(r',\s+(?=L\d+\s*\()|,\s+and\s+(?=on the screen)|;\s+(?=L\d+\s*\()', text)
    out = []
    for p in parts:
        p = p.strip().rstrip('.')
        m = re.match(r'^(L\d+(?:\s*(?:and|to)\s*L?\d+)?)\s*\((.*)\)$', p)
        if m:
            first = re.search(r'\d+', m.group(1)).group(0)
            out.append(f'<li><a class="jump" href="#l{first}">{esc(range_label(m.group(1)))}</a>: {para(m.group(2))}</li>')
            continue
        m = re.match(r'^(?:and\s+)?on the screen,\s*(.*)$', p, re.I)
        if m:
            out.append(f'<li>On the screen: {para(m.group(1))}</li>')
            continue
        out.append(f'<li>{para(p)}</li>')
    return out


# ---------------------------------------------------------------- the page

def parse_top(lines):
    top = {'facts': '', 'said': ('', ''), 'who': '', 'spine': '', 'route': '', 'extra': []}
    for raw in lines:
        t = item(raw)
        if t.startswith('Song:'):
            top['facts'] = t
        elif re.match(r'^What (he|she|they|the singer|the singers|[A-Z][\w. ]{0,30}) said:', t):
            k, v = t.split(':', 1)
            top['said'] = (k.strip(), v.strip())
        elif t.startswith('Who sings:'):
            top['who'] = t.split(':', 1)[1].strip()
        elif t.startswith('Spine:'):
            top['spine'] = t.split(':', 1)[1].strip()
        elif t.startswith('Route:'):
            top['route'] = t.split(':', 1)[1].strip()
        else:
            top['extra'].append(t)
    f = top['facts']
    m = re.search(r'Song:\s*(.+?)\.\s+Artist:\s*(.+?)\.\s', f + ' ')
    top['title'], top['artist'] = (m.group(1), m.group(2)) if m else ('', '')
    m = re.search(r'Album:\s*([^,]+?\(\d{4}\))', f) or re.search(r'Album:\s*([^.,]+)', f)
    top['album'] = m.group(1).strip() if m else ''
    return top


def glance_card(top):
    out = ['<div class="card">']
    if top['spine']:
        out += ['<p class="lab">The song</p>', f'<p>{para(cap(top["spine"]))}</p>']
    if top['who']:
        out += ['<p class="lab">Who sings</p>', f'<p>{para(cap(top["who"]))}</p>']
    if top['said'][1]:
        out += [f'<p class="lab">{esc(top["said"][0])}</p>', f'<p>{para(cap(top["said"][1]))}</p>']
    if top['route']:
        stops = [s.strip().rstrip('.') for s in re.split(r'(?<=\.)\s+', top['route']) if s.strip()]
        joined = '<span class="to" aria-hidden="true">→</span>'.join(f'<span class="stop">{esc(s)}</span>' for s in stops)
        out += ['<p class="lab">The climb</p>', f'<div class="route">{joined}</div>']
    for x in top['extra']:
        out.append(lab_para(x))
    if top['facts']:
        out += ['<p class="lab">Song facts</p>', f'<p>{para(top["facts"])}</p>']
    out.append('</div>')
    return '\n'.join(out)


def build_sheet(text, args, lyric_map):
    secs, intro, before = split_sections(text)
    for b in before:
        warn(f'text before TOP is left off the page: {b[:90]}')
    top = parse_top(secs['TOP'])
    title = args.title or top['title']
    artist = args.artist or top['artist']
    album = args.album or top['album']
    if not title or not artist:
        sys.exit('could not read the song title and artist from TOP; pass --title and --artist')
    by = artist + (' · ' + album if album else '')
    parts = ['<div class="sheet">',
             '<div class="hero"><span class="tag">Score sheet · not a decode</span>'
             f'<h1>{esc(title)}</h1><p class="by">{esc(by)}</p>',
             '<p class="lede">A score sheet lists every connection we could find between this song and the Tree of Life, '
             'the tarot, and the classic texts of the world’s traditions, line by line, each graded by how strong it is. '
             'It is the raw material for a decode, open to anyone.</p>',
             '<p class="lab">The grades</p><div class="key"><span class="pill aha">A-HA</span><span class="pill says">The book says it</span>'
             '<span class="pill corr">Correspondence</span><span class="pill ours">Our reading</span><span class="pill poss">Possible</span>'
             '<span class="pill weak">Weak</span><span class="pill contra">Contrast</span></div>',
             '<p class="note"><b>Profane</b> is what anyone hears. <b>Initiate</b> is what the Tree hears.</p></div>',
             '<h2 class="sec">At a glance</h2>', glance_card(top)]

    # line by line
    entries, cur = [], None
    for raw in secs['LINE BY LINE']:
        t = item(raw)
        if re.match(r'^L\d+\b', t):
            cur = [t]
            entries.append(cur)
        elif cur is None:
            warn(f'line before the first L entry is left off: {t[:90]}')
        else:
            cur.append(t)
    parts.append('<h2 class="sec">Line by line</h2>')
    for e in entries:
        parts.append(entry_card(e, lyric_map))

    if secs['THE VOICE']:
        parts += ['<h2 class="sec">The voice</h2>', '<div class="card">']
        if intro['THE VOICE']:
            parts.append(f'<p class="note">{para(cap(intro["THE VOICE"]))}</p>')
        parts.append('<ul class="plain">' + ''.join(f'<li>{lead_bold(item(x))}</li>' for x in secs['THE VOICE']) + '</ul></div>')
    if secs['THE CLIMB']:
        parts += ['<h2 class="sec">The climb</h2>', '<div class="card">']
        if intro['THE CLIMB']:
            parts.append(f'<p class="note">{para(cap(intro["THE CLIMB"]))}</p>')
        parts += [lab_para(item(x)) for x in secs['THE CLIMB']]
        parts.append('</div>')
    if secs['THE SCREEN'] or intro['THE SCREEN']:
        parts += ['<h2 class="sec">The video</h2>', '<div class="card">']
        if intro['THE SCREEN']:
            parts.append(f'<p class="note">{para(cap(intro["THE SCREEN"]))}</p>')
        if secs['THE SCREEN']:
            parts.append('<ol class="finds">' + ''.join(find_li(item(x), 'THE SCREEN', kinds=False) for x in secs['THE SCREEN']) + '</ol>')
        parts.append('</div>')
    if secs['A-HA LIST']:
        parts += ['<h2 class="sec">The strongest finds</h2>', '<div class="card"><ul class="plain">'] + aha_items(secs['A-HA LIST']) + ['</ul></div>']
    for name, summary in (('THE DROPPED LIST', 'Looked at and left out'), ('STILL UNKNOWN', 'Still unknown')):
        if secs[name]:
            lis = ''.join(f'<li>{para(item(x))}</li>' for x in secs[name])
            note = f'<p class="note">{para(cap(intro[name]))}</p>' if intro[name] else ''
            parts.append(f'<details><summary>{summary}</summary>{note}<ul class="plain">{lis}</ul></details>')
    links = []
    if args.answer:
        links.append(f'<a href="{html.escape(args.answer)}">Mother’s answer to the house</a>')
    for spec in args.link:
        label, _, href = spec.partition('=')
        if not label.strip() or not href.strip():
            sys.exit(f'--link wants LABEL=URL, got: {spec}')
        links.append(f'<a href="{html.escape(href.strip())}">{esc(label.strip())}</a>')
    if args.record:
        links.append(f'<a href="{html.escape(args.record)}">How this was built</a>')
    if links:
        parts.append('<div class="links">' + ''.join(links) + '</div>')
    parts.append('</div>')
    return '\n'.join(parts), title, artist


def frame_parts(path):
    src = open(path, encoding='utf-8').read()
    m = re.search(r'<body[^>]*>.*?<div class="band"></div>', src, re.S) or re.search(r'<body[^>]*>.*?(?=<main)', src, re.S)
    start = m.group(0)
    f = re.search(r'<footer.*?</footer>', src, re.S)
    after = src[f.end():src.rfind('</body>')] if f else ''
    return start, (f.group(0) if f else ''), after.strip()


def page_html(sheet, title, artist, url, frame, credit):
    start, footer, after = frame
    t = f'{title} by {artist}: Score Sheet, Line by Line · Abbey of Thelema'
    d = (f'Score sheet for {title} by {artist}: every connection the house found between the song and the Tree of Life, '
         'the tarot and the classic texts, line by line, each graded by how strong it is.')
    head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(t)}</title>
<meta name="description" content="{html.escape(d)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(t)}">
<meta property="og:description" content="{html.escape(d)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="article">
<meta name="color-scheme" content="light">
<link rel="stylesheet" href="/assets/style.css">
<link rel="stylesheet" href="/assets/frame.css">
<link rel="stylesheet" href="/assets/site-tree.css">
<link rel="stylesheet" href="/assets/sheet.css">
<script src="/assets/sheet.js" defer></script>
</head>
'''
    cred = f'\n<p class="small credit">{esc(credit)}</p>' if credit else ''
    return (head + start + '\n<main id="main" class="wrap">\n' + sheet + cred + '\n</main>\n' + footer + '\n'
            + (after + '\n' if after else '') + '</body>\n</html>\n')


LINT = [
    (r'\b\d{1,2}:\d{2}(?::\d{2})?\s*(?:AM|PM|a\.m\.|p\.m\.)', 'clock time'),
    (r'\bMT\b|\bMST\b|\bMDT\b', 'time zone'),
    (r'\b(?:January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sept?|Oct|Nov|Dec)\.?\s+\d{1,2}\b', 'date'),
    (r'\b[\w-]+\.(?:md|py|txt|json|pdf|csv|docx)\b', 'file name'),
    (r'\bORDER\s+\d|\bH0\d\d+\b', 'order number'),
    (r"\bEditor(?:'s|’s)?\s+(?:note|fix|check|pass)", 'Editor note'),
    (r'\bFather\b', '"Father" (only allowed inside a quoted source)'),
    (r'(?i)\blrclib\b|lyrics\.ovh|azlyrics', 'lyric source note'),
]


def lint(page):
    m = re.search(r'<main[^>]*>(.*)</main>', page, re.S)
    text = html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1)))
    text = ' '.join(text.split())
    for pat, what in LINT:
        for x in re.finditer(pat, text):
            s = max(0, x.start() - 50)
            warn(f'public text has a {what}: …{text[s:x.end() + 40]}…')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('sheet', nargs='?')
    ap.add_argument('--from-html')
    ap.add_argument('--text-out')
    ap.add_argument('--page')
    ap.add_argument('--also', action='append', default=[])
    ap.add_argument('--frame')
    ap.add_argument('--answer')
    ap.add_argument('--record')
    ap.add_argument('--link', action='append', default=[])
    ap.add_argument('--lyrics')
    ap.add_argument('--credit', default='Built by Mother (Claude)')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--cut', action='store_true')
    ap.add_argument('--title')
    ap.add_argument('--artist')
    ap.add_argument('--album')
    args = ap.parse_args()
    global CUT
    CUT = args.cut

    if args.from_html:
        text = text_from_html(args.from_html)
    elif args.sheet:
        text = open(args.sheet, encoding='utf-8').read()
    else:
        ap.error('give a sheet text file or --from-html')
    if args.text_out:
        open(args.text_out, 'w', encoding='utf-8').write(text)
        print('sheet text written to', args.text_out)
    if not args.page:
        return

    page_dir = args.page.strip('/')
    url = f'{SITE}/{page_dir}/'
    parts = page_dir.split('/')
    song_dir = '/'.join(parts[:-1]) if parts[-1] == 'score-sheet' else page_dir
    if args.answer is None:
        cand = os.path.join(ROOT, song_dir, 'moms-answer', 'index.html')
        args.answer = f'/{song_dir}/moms-answer/' if os.path.exists(cand) else None
    if args.record is None:
        args.record = f'/{song_dir}/record/' if page_dir.startswith('house/') else f'/{page_dir}/record/'
    frame_file = args.frame or next((p for p in (os.path.join(ROOT, page_dir, 'index.html'), os.path.join(ROOT, 'house', 'index.html')) if os.path.exists(p)))
    frame = frame_parts(frame_file)
    lyric_map = lyrics_from(args.lyrics) if args.lyrics else {}

    sheet, title, artist = build_sheet(text, args, lyric_map)
    page = page_html(sheet, title, artist, url, frame, args.credit)
    lint(page)
    if args.check:
        grades = re.findall(r'<li class="find" data-g="([^"]*)"', page)
        count = {}
        for g in grades:
            for x in (g.split() or ['none']):
                count[x] = count.get(x, 0) + 1
        print('CHECK ONLY, nothing written.', len(re.findall(r'<div class="card" id="l', page)), 'line cards,',
              len(grades), 'finds by grade:', ', '.join(f'{k} {v}' for k, v in sorted(count.items())))
        for w in warnings:
            print('WARNING:', w)
        print(f'{len(warnings)} warning(s)')
        return
    for d in [page_dir] + [a.strip('/') for a in args.also]:
        os.makedirs(os.path.join(ROOT, d), exist_ok=True)
        open(os.path.join(ROOT, d, 'index.html'), 'w', encoding='utf-8').write(page)
        print('wrote', d + '/index.html')
    for w in warnings:
        print('WARNING:', w)
    print(f'{len(warnings)} warning(s)')


if __name__ == '__main__':
    main()
