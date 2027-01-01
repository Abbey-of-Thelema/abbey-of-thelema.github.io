#!/usr/bin/env python3
"""The master list of every song in Path 32, Parts 1.1 to 1.6, and what the site has for each (Mother, Jan 1, 2027).

  python3 tools/video-songs/master.py FOLDER    writes the csv and the gap list into FOLDER

Reads part-*.txt and pages.txt beside it. One line a song, in the order the songs first come in."""
import os, re, sys, csv, unicodedata, collections
T = os.path.dirname(os.path.abspath(__file__)) + '/'
PARTS = ['1-1', '1-2', '1-3', '1-4', '1-5', '1-6']
HORSE = ['Conquest', 'War', 'Famine', 'Death']
SHEET = ('final', 'mother', 'merged', 'one')
def nk(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower()
    return re.sub(r'[^a-z0-9]', '', s)
def ak(a): return nk(re.sub(r'^The ', '', re.split(r' ft\. | and | & |,', a)[0].strip()))
def key(t, a): return nk(t), ak(a)
def load():
    songs = collections.OrderedDict()
    for p in PARTS:
        ch = ''
        for l in open(T + f'part-{p}.txt', encoding='utf-8'):
            l = l.rstrip('\n')
            if not l: continue
            if l[0] == '#': ch = l[2:].split('|')[0]; continue
            st, t, a, y, says = l.split('|')
            s = songs.setdefault(key(t, a), dict(t=t, a=a, y=y, parts=[], ch=ch, pages=[], own=a == 'Antichrist'))
            if p.replace('-', '.') not in s['parts']: s['parts'].append(p.replace('-', '.'))
    for l in open(T + 'pages.txt', encoding='utf-8'):
        l = l.rstrip('\n')
        if l and l[0] != '#':
            t, a, k, u, w = l.split('|'); x = songs.get(key(t, a))  # a song cut from the finished video keeps its line here
            if x: x['pages'].append((k, u, w))
    return songs
def state(s):
    k = {x[0] for x in s['pages']}
    if 'final' in k: return 'final sheet by Mother'
    if 'mother' in k: return 'Mother’s first sheet and ' + ('all four Horsemen' if 'merged' in k else 'one Horseman')
    if 'merged' in k: return 'all four Horsemen'
    if 'one' in k: return 'one Horseman'
    if 'started' in k: return 'started, one Horseman, in progress'
    if 'house' in k: return ('his decode; ' if 'decode' in k else '') + 'a sheet in the house’s files, not on the site'
    if 'decode' in k: return 'his decode, no sheet'
    if 'brief' in k: return 'brief sheet only'
    if 'watched' in k: return 'video watched, no sheet'
    return 'nothing yet'
if __name__ == '__main__':
    out = sys.argv[1].rstrip('/') + '/'; S = [s for s in load().values() if not s['own']]
    with open(out + 'MASTER-SONGS-1.1-TO-1.6-2027-01-01.csv', 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f); w.writerow(['#', 'Song', 'Artist', 'Year', 'Parts', 'First chapter', 'Its own page', 'Where it stands', 'His decode', *[h + '’s sheet' for h in HORSE], 'Mother’s first sheet', 'Mother’s final sheet', 'Brief sheet', 'In progress page'])
        for i, s in enumerate(S, 1):
            g = lambda k: next((x[1] for x in s['pages'] if x[0] == k), '')
            who = ' '.join(x[2] for x in s['pages'] if x[0] in ('merged', 'one'))
            w.writerow([i, s['t'], s['a'], s['y'], ', '.join(s['parts']), s['ch'], 'yes' if any(x[1] for x in s['pages']) else 'no', state(s), g('decode'),
                        *['yes' if h in who else '' for h in HORSE], g('mother'), g('final'), g('brief'), g('started') or g('watched')])
    c = collections.Counter(state(s) for s in S); nosheet = [s for s in S if not any(x[0] in SHEET for x in s['pages'])]
    with open(out + 'GAP-LIST-NO-SHEET-2027-01-01.txt', 'w', encoding='utf-8') as f:
        f.write(f'PATH 32 · SONGS WITH NO SCORE SHEET ON THE SITE · January 1, 2027\n\n{len(S)} songs in Parts 1.1 to 1.6, each counted once. {len(S) - len(nosheet)} have a score sheet. {len(nosheet)} don’t, and they’re listed here in video order.\nA note in brackets says what the site already has. The songs are from Hermes’s lists of the finished videos (Jan 1, 6:57 AM Phoenix). “A sheet in the house’s files” is his word; those files have not been opened here.\n')
        last = ''
        for n, s in enumerate(nosheet, 1):
            p = s['parts'][0]
            if p != last: f.write(f'\nPART {p}\n'); last = p
            st = state(s); also = ', also in ' + ', '.join(s['parts'][1:]) if s['parts'][1:] else ''
            f.write(f'{n}. {s["t"]}, {s["a"]} ({s["y"]}){also}{"" if st == "nothing yet" else " [" + st + "]"}\n')
    print(len(S), 'songs', dict(c)); print('no sheet', len(nosheet))
    for p in PARTS:
        q = p.replace('-', '.'); x = [s for s in S if q in s['parts']]; print(q, len(x), 'songs', sum(any(y[0] in SHEET for y in s['pages']) for s in x), 'with a sheet; first here', sum(s['parts'][0] == q for s in x))
    print('no page', sum(not any(x[1] for x in s['pages']) for s in S), 'more than one part', sum(len(s['parts']) > 1 for s in S))
