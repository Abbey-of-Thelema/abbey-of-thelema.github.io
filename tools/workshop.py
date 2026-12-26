#!/usr/bin/env python3
"""The workshop: every video the house has made, by day (Mom, Dec 25, 2026).

Writes /workshop/index.html from /workshop/videos.json. The list file is the one place to edit.
The page is marked noindex on purpose (drafts and early cuts stay out of search) and is never in the sitemap.

Run from the repo root:  python3 tools/workshop.py           (write the page)
                         python3 tools/workshop.py --check   (report only, change nothing)
                         python3 tools/workshop.py --sync    (ask GitHub which full files are on the
                                                              storage shelf, note them in the list, write the page)

Where the full files live: NOT in this repo (it is over GitHub Pages' size limit). They go on the repo's
release shelf, one release a month, tag workshop-YYYY-MM, each file named DATE_TIME_name.mp4 exactly as the
list file's "asset" says. tools/workshop-upload.py puts them there.

What each "state" in the list means:
  wait    a full-quality file that is to play here. It shows by itself once it is on the shelf under its
          asset name and its size matches the list (the page checks this in the visitor's browser, and --sync
          writes it into the page for good).
  check   a full-quality file nobody on Mother's side has opened yet. Listed, never shown, until someone
          looks at it and changes its state to wait.
  held    kept off the site. The note says why. Never uploaded, never shown.
  copy    a small checking copy. Listed by date so the record is whole. Small copies are never shown:
          only full quality plays here.
  broken  a file that arrived broken.
The frame (top bar, room bar, seven doors, footer) is lifted from /videos/index.html, so the look stays the site's own.
"""
import datetime, html, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIST = os.path.join(ROOT, 'workshop', 'videos.json')
PAGE = os.path.join(ROOT, 'workshop', 'index.html')
FRAME = os.path.join(ROOT, 'videos', 'index.html')
SITE = 'https://abbeyofthelema.com'
TITLE = 'The workshop: every cut, by day'
DESC = ('Every video the house has made for Antichrist, laid out by day: drafts, early cuts and masters, '
        'shown as they were made.')
TOL = 0.1  # MiB: how far a shelf file's size may sit from the list's size and still count as the same file

CSS = """
.ws-key{list-style:none;margin:14px 0 18px;padding:12px 16px;border:1px solid rgba(226,184,74,.45);border-radius:10px;font-size:var(--fs-small)}
.ws-key li{margin:4px 0}
.ws-days{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 6px;padding:0;list-style:none}
.ws-days a{display:block;padding:6px 12px;border:1px solid rgba(226,184,74,.55);border-radius:999px;text-decoration:none;font-size:var(--fs-small)}
.ws-day{margin:34px 0 0}
.ws-day h2{margin:0 0 6px}
.ws-day .ws-sum{margin:0 0 4px}
.ws-list{list-style:none;margin:14px 0 0;padding:0}
.ws-it{display:grid;grid-template-columns:132px 1fr;gap:14px;padding:14px 0;border-top:1px solid rgba(226,184,74,.28)}
.ws-it.full{grid-template-columns:1fr}
.ws-pic img,.ws-pic .ws-none{display:block;width:132px;height:74px;border-radius:6px;object-fit:cover;background:#140a24}
.ws-it.full .ws-pic img{width:100%;max-width:560px;height:auto;aspect-ratio:16/9}
.ws-it.full .ws-pic .ws-none{display:none}
.ws-tx p{margin:0}
.ws-t{font-size:var(--fs-body);line-height:1.35}
.ws-time{display:inline-block;min-width:4.6em;font-size:var(--fs-small);opacity:.8}
.ws-m{font-size:var(--fs-small);opacity:.8;margin-top:2px!important}
.ws-n{font-size:var(--fs-small);margin-top:4px!important}
.ws-s{font-size:var(--fs-small);margin-top:6px!important;padding:6px 10px;border-left:3px solid var(--gold);background:rgba(226,184,74,.08)}
.ws-s.held{border-left-color:#c2371f;background:rgba(194,55,31,.10)}
.ws-tag{display:inline-block;font-size:var(--fs-label);letter-spacing:.08em;text-transform:uppercase;border:1px solid currentColor;border-radius:4px;padding:1px 6px;margin-left:6px;vertical-align:middle;opacity:.85}
.ws-play{margin-top:8px}
.ws-play video{display:block;width:100%;max-width:720px;height:auto;aspect-ratio:16/9;background:#000;border-radius:8px}
.ws-play p{margin:6px 0 0;font-size:var(--fs-small)}
@media(max-width:520px){.ws-it{grid-template-columns:96px 1fr;gap:10px}.ws-pic img,.ws-pic .ws-none{width:96px;height:54px}}
"""

JS = r"""
(function(){
  var repo=%(repo)s,tol=%(tol)s,want={},tags={},n=0;
  var els=document.querySelectorAll('[data-asset]');
  for(var i=0;i<els.length;i++){var a=els[i].getAttribute('data-asset');want[a]=els[i];tags['workshop-'+a.slice(0,7)]=1;}
  function show(e,url){
    var li=e.parentNode,still=li.parentNode.querySelector('.ws-pic img'),mb=e.getAttribute('data-mib');
    var d=document.createElement('div');d.className='ws-play';
    var v=document.createElement('video');v.controls=true;v.preload='none';v.setAttribute('playsinline','');
    if(still){v.poster=still.getAttribute('src');still.parentNode.style.display='none';}
    var s=document.createElement('source');s.src=url;s.type='video/mp4';v.appendChild(s);d.appendChild(v);
    var p=document.createElement('p'),l=document.createElement('a');l.href=url;l.textContent='Open the full file';
    p.appendChild(l);p.appendChild(document.createTextNode(' ('+mb+' MB, full quality).'));d.appendChild(p);
    li.replaceChild(d,e);n++;var c=document.getElementById('ws-now');if(c)c.textContent=String(n+%(baked)d);
  }
  if(!window.fetch)return;
  Object.keys(tags).forEach(function(tag){
    fetch('https://api.github.com/repos/'+repo+'/releases/tags/'+tag,{headers:{'Accept':'application/vnd.github+json'}})
      .then(function(r){return r.ok?r.json():null;})
      .then(function(j){if(!j||!j.assets)return;j.assets.forEach(function(a){var e=want[a.name];
        if(!e||a.state!=='uploaded')return;if(Math.abs(a.size/1048576-parseFloat(e.getAttribute('data-mib')))>tol)return;
        show(e,a.browser_download_url);delete want[a.name];});})
      ['catch'](function(){});
  });
})();
"""


def esc(s):
    return html.escape(s, quote=True)


def clock(t):
    h, m = map(int, t.split(':'))
    return '%d:%02d %s' % ((h % 12) or 12, m, 'AM' if h < 12 else 'PM')


def length(secs):
    if not secs:
        return ''
    secs = int(secs)
    if secs >= 3600:
        return '%d:%02d:%02d' % (secs // 3600, secs % 3600 // 60, secs % 60)
    return '%d:%02d' % (secs // 60, secs % 60)


def day_name(d):
    x = datetime.date.fromisoformat(d)
    return x.strftime('%A, %B ') + str(x.day) + x.strftime(', %Y')


def day_short(d):
    x = datetime.date.fromisoformat(d)
    return x.strftime('%b ') + str(x.day)


def frame():
    """Top and bottom of the page, lifted from /videos/ so the look is the site's own."""
    s = open(FRAME, encoding='utf-8').read()
    body = s[s.index('<body>'):]
    if '<!-- /doors-nav:top -->' in body:
        top = body[:body.index('<!-- /doors-nav:top -->') + len('<!-- /doors-nav:top -->')]
    else:
        top = body[:body.index('<div class="band">')]
    bot = body[body.index('<!-- doors-nav:foot -->'):] if '<!-- doors-nav:foot -->' in body else body[body.index('<footer'):]
    bot = bot.replace('hits.sh/abbeyofthelema.com/videos.svg', 'hits.sh/abbeyofthelema.com/workshop.svg')
    return top, bot


def item_html(day, it):
    kind, state = it['kind'], it['state']
    live = bool(it.get('url'))
    cls = 'ws-it ' + ('full' if (kind == 'full' and state == 'wait') else 'row')
    still = it.get('still')
    pic = ('<img src="/workshop/stills/%s" alt="" width="384" height="216" loading="lazy" decoding="async">' % esc(still)
           if still else '<span class="ws-none"></span>')
    bits = [b for b in (length(it.get('seconds')), ('%s MB' % it['mib']) if kind == 'full' else '',
                        'full quality' if kind == 'full' else 'small checking copy') if b]
    tag = {'held': '<span class="ws-tag">Held</span>', 'check': '<span class="ws-tag">Waits for a look</span>',
           'broken': '<span class="ws-tag">Broken file</span>'}.get(state, '')
    out = ['<li class="%s" id="%s">' % (cls, esc('v-' + day + '-' + it['time'].replace(':', '') + '-' + re.sub(r'[^a-z0-9]+', '-', it['file'].lower()).strip('-'))),
           '<div class="ws-pic">%s</div>' % pic, '<div class="ws-tx">',
           '<p class="ws-t"><span class="ws-time">%s</span> <b>%s</b>%s</p>' % (clock(it['time']), esc(it['title']), tag),
           '<p class="ws-m">%s</p>' % esc(' \u00b7 '.join(bits))]
    note = it.get('note', '')
    if note and note != 'Small checking copy.':
        out.append('<p class="ws-n">%s</p>' % esc(note))
    if kind == 'full':
        if state == 'wait' and live:
            poster = (' poster="/workshop/stills/%s"' % esc(still)) if still else ''
            out.append('<div class="ws-play"><video controls preload="none" playsinline%s><source src="%s" type="video/mp4"></video>'
                       '<p><a href="%s">Open the full file</a> (%s MB, full quality).</p></div>' % (poster, esc(it['url']), esc(it['url']), it['mib']))
        elif state == 'wait':
            out.append('<p class="ws-s" data-asset="%s" data-mib="%s">Full file: waiting to be moved onto the Abbey&rsquo;s storage. It plays here, in full quality, as soon as it lands.</p>'
                       % (esc(it['asset']), it['mib']))
        elif state == 'check':
            out.append('<p class="ws-s held">Not shown yet. Nobody outside the house has opened this file, so it waits for a look first.</p>')
        elif state == 'held':
            out.append('<p class="ws-s held">Kept off the site on purpose.</p>')
    out.append('</div></li>')
    return '\n'.join(out)


def build(doc):
    top, bot = frame()
    days = sorted(doc['days'], key=lambda d: d['date'], reverse=True)
    items = [i for d in days for i in d['items']]
    full = [i for i in items if i['kind'] == 'full']
    wait = [i for i in full if i['state'] == 'wait']
    live = [i for i in wait if i.get('url')]
    check = [i for i in full if i['state'] == 'check']
    held = [i for i in full if i['state'] == 'held']
    copies = [i for i in items if i['kind'] == 'copy']
    first = min(d['date'] for d in days)
    head = '\n'.join([
        '<!DOCTYPE html>', '<html lang="en">', '<head>', '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<title>%s \u00b7 Abbey of Thelema</title>' % esc(TITLE),
        '<meta name="description" content="%s">' % esc(DESC),
        '<link rel="canonical" href="%s/workshop/">' % SITE,
        '<meta name="robots" content="noindex, follow">',
        '<meta property="og:title" content="%s \u00b7 Abbey of Thelema">' % esc(TITLE),
        '<meta property="og:description" content="%s">' % esc(DESC),
        '<meta property="og:url" content="%s/workshop/">' % SITE,
        '<meta property="og:type" content="website">', '<meta property="og:site_name" content="Abbey of Thelema">',
        '<meta property="og:image" content="%s/assets/share/abbey-of-thelema.jpg">' % SITE,
        '<link rel="icon" href="/favicon.ico" sizes="48x48">',
        '<link rel="icon" type="image/png" sizes="192x192" href="/assets/share/icon-192.png">',
        '<link rel="apple-touch-icon" href="/assets/share/apple-touch-icon.png">',
        '<meta name="color-scheme" content="light">',
        '<link rel="stylesheet" href="/assets/style.css">', '<link rel="stylesheet" href="/assets/frame.css">',
        '<link rel="stylesheet" href="/assets/site-tree.css">',
        '<link rel="preload" href="/assets/fonts/imfell-english.woff2" as="font" type="font/woff2" crossorigin>',
        '', '<link rel="stylesheet" href="/assets/amethyst.css">',
        '<style>%s</style>' % CSS.strip(), '</head>'])
    m = ['<div class="band"></div>', '<main id="main" class="wrap">',
         '<nav class="crumbs" aria-label="Breadcrumb"><a href="/videos/">Videos</a> &gt; <span aria-current="page">The workshop</span></nav>',
         '<h1>The workshop</h1>',
         '<p class="lede">Every video the house has made for Antichrist since %s, laid out by day, newest first. '
         'These are drafts, early cuts and masters, shown as they were made, mistakes included. '
         'Nothing here is a finished, published video unless its line says so.</p>' % esc(day_name(first).split(', ', 1)[1]),
         '<p><b>%d files in %d working days.</b> %d are full quality: <span id="ws-now">%d</span> of the %d set to play here are playing now, '
         '%d wait for a look first, %d %s held. The other %d are small checking copies.</p>'
         % (len(items), len(days), len(full), len(live), len(wait), len(check), len(held), 'is' if len(held) == 1 else 'are', len(copies)),
         '<ul class="ws-key">',
         '<li><b>Full quality</b> is the file exactly as the house rendered it. Only full quality plays on this page.</li>',
         '<li><b>Small checking copy</b> is a shrunken copy the house sent so a cut could be checked quickly. It is listed so the record is whole. It is never shown.</li>',
         '<li><b>Held</b> means kept off the site, with the reason on its line.</li>',
         '<li>Times are US Central.</li>', '</ul>',
         '<ul class="ws-days" aria-label="Jump to a day">']
    for d in days:
        m.append('<li><a href="#d-%s">%s</a></li>' % (d['date'], esc(day_short(d['date']))))
    m.append('</ul>')
    for d in days:
        its = sorted(d['items'], key=lambda i: i['time'])
        nf = sum(1 for i in its if i['kind'] == 'full')
        m += ['<section class="ws-day" id="d-%s">' % d['date'], '<h2>%s</h2>' % esc(day_name(d['date'])),
              '<p class="ws-sum">%s</p>' % esc(d['summary']),
              '<p class="small">%d file%s: %d full quality, %d small %s.</p>'
              % (len(its), '' if len(its) == 1 else 's', nf, len(its) - nf, 'copy' if len(its) - nf == 1 else 'copies'),
              '<ol class="ws-list">']
        m += [item_html(d['date'], i) for i in its]
        m += ['</ol>', '</section>']
    m += ['<p class="small credit" style="margin-top:34px">Videos made by Hermes and the Horsemen for Antichrist. List kept by Mom, who is Claude, an AI.</p>',
          '', '</main>',
          '<script>%s</script>' % (JS % {'repo': json.dumps(doc['repo']), 'tol': TOL, 'baked': len(live)}).strip()]
    return head + '\n' + top + '\n' + '\n'.join(m) + '\n' + bot


def sync(doc):
    """Ask GitHub which full files are on the shelf; write their addresses into the list."""
    changed = 0
    tags = sorted({'workshop-' + d['date'][:7] for d in doc['days']})
    shelf = {}
    for tag in tags:
        try:
            req = urllib.request.Request('https://api.github.com/repos/%s/releases/tags/%s' % (doc['repo'], tag),
                                         headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'abbey-workshop-tool'})
            for a in json.load(urllib.request.urlopen(req, timeout=30)).get('assets', []):
                if a.get('state') == 'uploaded':
                    shelf[a['name']] = a
        except Exception as e:  # no release yet, or no network: nothing on the shelf from this tag
            print('  %s: nothing read (%s)' % (tag, e))
    for d in doc['days']:
        for i in d['items']:
            if i['kind'] != 'full' or i['state'] != 'wait':
                continue
            a = shelf.get(i['asset'])
            if a and abs(a['size'] / 1048576 - i['mib']) <= TOL:
                if i.get('url') != a['browser_download_url']:
                    i['url'] = a['browser_download_url']; i['bytes'] = a['size']; changed += 1
            elif a:
                print('  SIZE DOES NOT MATCH, left out: %s (shelf %.1f MB, list %s MB)' % (i['asset'], a['size'] / 1048576, i['mib']))
    return changed


def main():
    doc = json.load(open(LIST, encoding='utf-8'))
    if '--sync' in sys.argv:
        n = sync(doc)
        print('sync: %d file(s) newly found on the shelf' % n)
        if n:
            json.dump(doc, open(LIST, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    new = build(doc)
    old = open(PAGE, encoding='utf-8').read() if os.path.exists(PAGE) else ''
    items = [i for d in doc['days'] for i in d['items']]
    print('workshop: %d days, %d files, %d full quality, %d playing' % (
        len(doc['days']), len(items), sum(1 for i in items if i['kind'] == 'full'), sum(1 for i in items if i.get('url'))))
    if '--check' in sys.argv:
        print('page is up to date' if new == old else 'page WOULD change')
        return
    if new != old:
        open(PAGE, 'w', encoding='utf-8').write(new)
        print('wrote workshop/index.html')
    else:
        print('no change')


if __name__ == '__main__':
    main()
