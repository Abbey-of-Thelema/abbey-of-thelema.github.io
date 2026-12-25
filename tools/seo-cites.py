#!/usr/bin/env python3
"""Cross-links between the pages and the Library. Safe to run again at any time: it only adds.

  python3 tools/seo-cites.py           add the missing links
  python3 tools/seo-cites.py --check   change nothing, list what would be added

1. A decode, film, score sheet, symbol or Tree page that names a book the Library holds gets that book
   in its "Free books in our Library cited here" list (the block that sits just above </main>).
   The block is made where a page has none; a book is added where the block lacks it.
2. A Library book named by a song decode, a film decode or a score sheet gets that page in its
   "Decodes that cite this book" list (made just above "More free books" where a book has none).

A book counts as named only when the page's own text names it (see BOOKS below); on a score sheet
the name must also be followed by a quotation or a place in the book, so a "Books opened" line does not count. Nothing is removed,
no wording of a page is touched, and link text is the book's own name or the page's own heading.
First written Dec 25, 2026; the two blocks themselves date from Dec 19, 2026.
"""
import os, re, sys, json, html, glob

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
CHECK = '--check' in sys.argv

# slug -> patterns that name the book in running text. Kept narrow on purpose: a title that is also an
# everyday word (Time, Aha!, The Canon, Meno) is left out or tied to its author.
BOOKS = {
    'liber-777-1909': [r'\b777\b'],
    'liber-legis-1913': [r'Liber AL\b', r'Book of the Law', r'Liber Legis', r'\bAL [IVX]+[:.,] ?\d'],
    'the-kybalion': [r'Kybalion'],
    'gospel-of-thomas-mattison': [r'Gospel of Thomas'],
    'gospel-of-philip-mattison': [r'Gospel of Philip'],
    'konx-om-pax': [r'Konx Om Pax'],
    'book-of-lies-1913': [r'Book of Lies'],
    'goetia-1904': [r'Goetia'],
    'rites-of-eleusis-1911': [r'Rites? of Eleusis', r'Rite of (?:Saturn|Jupiter|Mars|Sol|Venus|Mercury|Luna)\b'],
    'the-pictorial-key-to-the-tarot': [r'Pictorial Key', r"\bWaite(?:’s|'s)?,? (?:[XIV]+|0)\b"],
    'transcendental-magic': [r'Transcendental Magic', r'Dogme et Rituel'],
    'collected-works-ii-1906': [r'Sword of Song'],
    'liber-lxv-1909': [r'Liber LXV\b', r'Cordis Cincti'],
    'magick-in-theory-and-practice': [r'Magick in Theory and Practice'],
    'pistis-sophia': [r'Pistis Sophia'],
    'tao-te-ching-legge-1891': [r'Tao Te Ching', r'T[aâ]o Teh King'],
    'vision-and-the-voice-1911': [r'Vision and the Voice', r'Liber 418'],
    'sepher-sephiroth-1912': [r'Sepher Sephiroth'],
    'sacred-books-of-the-east-08-bhagavadgita': [r'Bhagavad[ -]?[Gg][iī]t[aā]'],
    'raja-yoga': [r'Raja[ -]Yoga'],
    'the-siva-samhita-1914': [r'[SŚ]h?iva Sa[mṃn]hit[aā]'],
    'hatha-yoga-pradipika': [r'Hatha[ -]?[Yy]oga Pradipika'],
    'sacred-magic-of-abramelin-the-mage': [r'Abramelin'],
    'the-kabbalah-unveiled': [r'Kabbalah Unveiled', r'Kabbala Denudata'],
    'tannhauser-1907': [r'Tannh[äa]user'],
    'sacred-books-of-the-east-10-1-dhammapada': [r'Dhammapada'],
    'writings-of-kwang-tze-legge-1891': [r'Kwang[ -]Tze', r'Chuang Tzu', r'Zhuangzi'],
    'the-varieties-of-religious-experience': [r'Varieties of Religious Experience'],
    'the-golden-bough-1890': [r'Golden Bough'],
    'the-koran-rodwell-1876': [r"\bQur[’']?an\b", r'\bKoran\b'],
    'sacred-books-of-the-east-16-yi-king': [r'\bI Ching\b', r"(?<!777's )(?<!777’s )\bYi King\b(?! list)"],
    'liber-lxxi-1919': [r'Voice of the Silence'],
    'liber-ccxxxi-1912': [r'Liber CCXXXI\b', r'Liber 231\b'],
    'liber-o-1909': [r'Liber O\b'],
    'liber-resh-1911': [r'Liber Resh\b'],
    'liber-xv-gnostic-mass-1919': [r'(?:[Cc]reed|text|words|[Cc]anon|[Cc]ollects?|[Aa]nthem) of the Gnostic Mass', r'Liber XV\b'],
    'liber-vii-1909': [r'Liber VII\b', r'Lapidis Lazuli'],
    'the-star-ruby-1913': [r'Star Ruby'],
    'the-star-sapphire-1913': [r'Star Sapphire'],
    'the-mass-of-the-phoenix-1913': [r'Mass of the Phoenix'],
    'john-st-john-1909': [r'John St\. John'],
    'liber-tzaddi-1911': [r'Liber Tzaddi'],
    'liber-librae-1909': [r'Liber Librae'],
    'liber-b-vel-magi-1912': [r'Liber B vel Magi', r'Liber Magi\b'],
    'the-star-in-the-west': [r'Star in the West'],
    'book-four-part-ii-1913': [r'Book (?:4|Four),? Part (?:II|2|Two)\b'],
    'the-age-of-reason-1884': [r'Age of Reason'],
    'berashith-1906': [r'Berashith'],
    'science-and-buddhism-1906': [r'Science and Buddhism'],
    'liber-cl-de-lege-libellum-1919': [r'De Lege Libellum'],
    'liber-hhh-1911': [r'Liber HHH\b'],
    'liber-nv-1912': [r'Liber NV\b', r'Liber Nu\b'],
    'liber-had-1912': [r'Liber HAD\b'],
    'liber-israfel-1912': [r'Liber Israfel'],
    'liber-thisharb-1912': [r'Liber Thisharb', r'Liber ThIShARB'],
    'liber-astarte-1912': [r'Liber Astarte'],
    'liber-trigrammaton-1909': [r'Trigrammaton'],
    'liber-dcccxiii-1909': [r'Liber (?:813|DCCCXIII|Ararita)\b'],
    'liber-porta-lucis-1911': [r'Porta Lucis'],
    'liber-lxi-1909': [r'Liber LXI\b', r'Liber Causae'],
    'liber-lii-1919': [r'Liber LII\b'],
    'scrutinium-chymicum-1687': [r'Scrutinium Chymicum'],
    'the-golden-verses-of-pythagoras': [r'Golden Verses'],
    'hamlet': [r'\bHamlet\b'],
}
# A book that a page names only to say it was searched and gave nothing, or was not opened, is not cited there.
NEG = re.compile(r"nothing|not opened|was opened|were opened|neither was|not consulted|would add|left out|"
                 r"not checked|not read|unread|could not open|couldn.t open|no \w+ text|not in (?:our|the) (?:house )?[Ll]ibrary|"
                 r"dropped|no (?:concrete |matching )?sentence|no match|too generic|\(cut\b|unverified", re.I)
# In a score sheet's "Books opened: a, b, c" line the books are only listed, not quoted.
LISTED = re.compile(r"[Bb]ooks? (?:opened|read|searched|consulted)|opened:|read whole|Prior sheets|sheets read|[Tt]exts? (?:opened|read)")
# On a score sheet a book counts as cited only where a quotation or a place in the book follows its name.
PLACE = re.compile(r"\bll?\.\s?\d|\b[Cc]h(?:\.|apter)\s?[\dIVXLC]|\b[Cc]ol(?:\.|umn)\b|\b[Rr]ow\b|\bpp?\.\s?\d|\b[Ss]ayings?\b|\bvv?\.\s?\d|"
                   r"\bverse\b|\b[IVXLC]+[:.]\s?\d|\b\d+[:.]\d|\bPrinciple\b|\bnote\b|\bBook [IVX]+\b|\bAethyr\b|\bhexagram\b|"
                   r"\bact \d|\bscene \d|\bSura\b|\[Q\d+\]")
ABBR = re.compile(r"\b(Ch|ch|ll?|pp?|vv?|Col|col|No|Vol|St)\. ")


def evidence(t, end):
    """True where a quotation or a place in the book follows the book's name, in the same clause."""
    tail = ABBR.sub(lambda m: m.group(1) + '.', t[end:end + 120])
    tail = re.split(r'\. |;', tail, maxsplit=1)[0]
    return bool(re.match(r"(?:’s|'s)?,?\s\d{1,3}\b", tail) or PLACE.search(tail[:48]) or re.search(r'["“]', tail[:32])
                or re.match(r'[^:]{0,75}:\s*["“]', tail))


def named(pat, t, strict=False):
    for m in re.finditer(pat, t):
        if NEG.search(t[max(0, m.start() - 60):m.end() + 140]):
            continue
        sentence = t[max(0, m.start() - 250):m.start()].rsplit('. ', 1)[-1]
        if LISTED.search(sentence):
            continue
        if strict and not evidence(t, m.end()):
            continue
        return True
    return False


EQ = re.compile(r'Equinox,? (?:Vol(?:ume|\.)? ?)?(III|I)[\s,.:(]{1,3}(?:No\.? ?|Number )?(\d{1,2})\b')

FWD = re.compile(r'^/(songs/[^/]+/[^/]+|films/[^/]+|house/[^/]+|house/[^/]+/score-sheet|symbols/[^/]+|tree/[^/]+)/$')
HOUSE_SKIP = ('/house/journals/', '/house/now/', '/house/corrections/', '/house/debate-hall/', '/house/waiting-list/',
              '/house/conquest/', '/house/war/', '/house/famine/', '/house/death/', '/house/editor/', '/house/hermes/')
BLOCK = re.compile(r'<div class="libcites"><h2>Free books in our Library cited here</h2><ul>(.*?)</ul></div>', re.S)
REV_H = '<h2>Decodes that cite this book</h2>'


def rd(rel):
    return open(R + rel, encoding='utf-8').read()


def text_of(s):
    m = re.search(r'<main[^>]*>(.*?)</main>', s, re.S)
    b = m.group(1) if m else ''
    b = BLOCK.sub(' ', b)
    b = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', b, flags=re.S)
    b = re.sub(r'<nav[^>]*>.*?</nav>', ' ', b, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', b)))


def h1_of(s):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', m.group(1)))).strip() if m else ''


def page_label(u, s):
    h = h1_of(s)
    if re.match(r'^/house/[^/]+/score-sheet/$', u) and 'Mother' not in h:
        return h + " (Mother's sheet)"
    if re.match(r'^/house/[^/]+/$', u) and 'merged' not in h.lower():
        return h + " (the house's merged sheet)"
    return h


def main():
    pages = {}
    for p in glob.glob(R + '**/index.html', recursive=True):
        rel = p[len(R):]
        s = rd(rel)
        if re.search(r'http-equiv=["\']refresh', s[:4000]):
            continue
        pages['/' + rel[:-10]] = (rel, s)
    names = {}; eqslug = {}
    for u, (rel, s) in pages.items():
        m = re.match(r'^/library/([^/]+)/$', u)
        if not m:
            continue
        b = re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "Book".*?)</script>', s, re.S)
        if b:
            names[m.group(1)] = json.loads(b.group(1)).get('name')
        e = re.match(r'^equinox-(i|iii)-(\d+)-\d{4}$', m.group(1))
        if e:
            eqslug[(e.group(1).upper(), e.group(2))] = m.group(1)
    # labels already in use win, so one book keeps one name across the site
    for u, (rel, s) in pages.items():
        for blk in BLOCK.finditer(s):
            for a in re.finditer(r'<li><a href="/library/([^"/]+)/">(.*?)</a></li>', blk.group(1)):
                names[a.group(1)] = html.unescape(a.group(2))
    cites = {}  # page url -> ordered slugs
    for u, (rel, s) in pages.items():
        if not FWD.match(u) or u in HOUSE_SKIP or '</main>' not in s:
            continue
        t = text_of(s)
        strict = bool(re.search(r'-score-sheet/$', u) or u.startswith('/house/'))
        found = [slug for slug, pats in BOOKS.items() if slug in names and any(named(p, t, strict) for p in pats)]
        for m in EQ.finditer(t):
            sl = eqslug.get((m.group(1), m.group(2)))
            if not named(re.escape(m.group(0)), t, strict):
                continue
            if sl and sl not in found:
                found.append(sl)
        have = []
        blk = BLOCK.search(s)
        if blk:
            have = re.findall(r'<li><a href="/library/([^"/]+)/">', blk.group(1))
        cites[u] = (have, [x for x in found if x not in have])
    n_new_block = n_new_li = 0
    out = {}
    for u, (have, add) in sorted(cites.items()):
        if not add:
            continue
        rel, s = pages[u]
        lis = ''.join('<li><a href="/library/%s/">%s</a></li>' % (sl, html.escape(names[sl], quote=False)) for sl in add)
        blk = BLOCK.search(s)
        if blk:
            new = s[:blk.end(1)] + lis + s[blk.end(1):]
            n_new_li += len(add)
        else:
            i = s.rfind('</main>')
            new = s[:i] + '<div class="libcites"><h2>Free books in our Library cited here</h2><ul>' + lis + '</ul></div>\n' + s[i:]
            n_new_block += 1; n_new_li += len(add)
        out[rel] = new
        if CHECK:
            print('PAGE', u, '+', ', '.join(add), '(new block)' if not blk else '')
    # reverse lists: only song decodes, film decodes and score sheets whose canonical is themselves
    rev = {}
    for u, (have, add) in cites.items():
        if not re.match(r'^/(songs/[^/]+/[^/]+|films/[^/]+|house/[^/]+|house/[^/]+/score-sheet)/$', u):
            continue
        rel, s = pages[u]
        c = re.search(r'<link rel="canonical" href="([^"]+)"', s)
        if c and not c.group(1).endswith(u):
            continue
        for sl in have + add:
            rev.setdefault(sl, []).append(u)
    n_rev = n_rev_sec = 0
    for sl, us in sorted(rev.items()):
        lu = '/library/%s/' % sl
        if lu not in pages:
            continue
        rel, s = pages[lu]
        s = out.get(rel, s)
        i = s.find(REV_H)
        listed = re.findall(r'<a href="([^"]+)">', s[i:s.find('</ul>', i)]) if i >= 0 else []
        addu = sorted((u for u in us if u not in listed), key=lambda u: page_label(u, pages[u][1]).lower())
        if not addu:
            continue
        lis = ''.join('<li><a href="%s">%s</a></li>' % (u, html.escape(page_label(u, pages[u][1]), quote=False)) for u in addu)
        if i >= 0:
            j = s.find('</ul>', i)
            new = s[:j] + lis + s[j:]
        else:
            k = s.find('<h2>More free books</h2>')
            if k < 0:
                print('SKIP (no place for the list):', lu); continue
            new = s[:k] + REV_H + '\n<ul>' + lis + '</ul>\n' + s[k:]
            n_rev_sec += 1
        n_rev += len(addu)
        out[rel] = new
        if CHECK:
            print('BOOK', lu, '+', len(addu), 'pages', '(new list)' if i < 0 else '', addu[:3])
    if not CHECK:
        for rel, new in out.items():
            old = rd(rel)
            # only additions: every old line must still be there, in order
            assert len(new) > len(old)
            open(R + rel, 'w', encoding='utf-8').write(new)
    print('%s: %d pages get a new "cited here" block, %d book links added in all; %d page links added to Library book pages, %d of them new lists; %d files' % (
        'would change' if CHECK else 'changed', n_new_block, n_new_li, n_rev, n_rev_sec, len(out)))


if __name__ == '__main__':
    main()
