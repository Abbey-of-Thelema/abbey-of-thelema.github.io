#!/usr/bin/env python3
"""Put the workshop's full-quality video files on the storage shelf (Mom, Dec 25, 2026).

The shelf is this repo's GitHub releases, one a month, tag workshop-YYYY-MM. Files there do not count
against the site's size, are public, and the workshop page plays them by itself once they land.

  python3 tools/workshop-upload.py FOLDER [FOLDER ...]        look only: say what would go up
  python3 tools/workshop-upload.py --go FOLDER [FOLDER ...]   upload

What it does, and nothing else:
  - reads workshop/videos.json and takes only the lines whose state is "wait" (full quality, set to play)
  - finds each file under the folders you name, by its file name (capital letters do not matter)
    AND its size (within 0.1 MB of the list), so an older render with the same name is never sent by mistake
  - makes the month's release if it is not there yet, then uploads the file under the list's "asset" name
  - skips a file that is already on the shelf
It never uploads a line whose state is "held" or "check", never renders, never copies a file on disk,
and never deletes anything, here or on GitHub.

Needs the gh command, signed in to GitHub with rights to push to this repo.
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOL = 0.1
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
NOTES = ("Drafts and early cuts from the Abbey of Thelema's video work, in full quality, as the house made them. "
         "Nothing here is a finished, published video unless its line on the workshop page says so. "
         "The dated list is at https://abbeyofthelema.com/workshop/")


def gh(*args, **kw):
    return subprocess.run(['gh'] + list(args), capture_output=True, text=True, **kw)


def main():
    go = '--go' in sys.argv
    folders = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not folders:
        print(__doc__); sys.exit(1)
    doc = json.load(open(os.path.join(ROOT, 'workshop', 'videos.json'), encoding='utf-8'))
    repo = doc['repo']
    disk = {}
    for f in folders:
        for d, _, fs in os.walk(f):
            for n in fs:
                if n.lower().endswith('.mp4'):
                    disk.setdefault(n.lower(), []).append(os.path.join(d, n))
    todo, missing, left = [], [], []
    for day in doc['days']:
        for i in day['items']:
            if i['kind'] != 'full':
                continue
            if i['state'] != 'wait':
                left.append('%s  %s  (%s)' % (day['date'], i['file'], i['state'])); continue
            hit = [p for p in disk.get(i['file'].lower(), []) if abs(os.path.getsize(p) / 1048576 - i['mib']) <= TOL]
            if hit:
                todo.append((day['date'], i, hit[0]))
            else:
                near = ['%s (%.1f MB)' % (p, os.path.getsize(p) / 1048576) for p in disk.get(i['file'].lower(), [])]
                missing.append('%s  %s  %s MB%s' % (day['date'], i['file'], i['mib'], ('  same name, other size: ' + ', '.join(near)) if near else ''))
    print('FOUND, %s: %d' % ('uploading' if go else 'would upload', len(todo)))
    for date, i, p in todo:
        print('  %s  ->  %s' % (p, i['asset']))
    print('NOT FOUND under the folders given: %d' % len(missing))
    for m in missing:
        print('  ' + m)
    print('LEFT ON PURPOSE (held, or waiting for a look): %d' % len(left))
    for m in left:
        print('  ' + m)
    if not go:
        print('\nLook only. Run again with --go to upload.'); return
    shelf = {}
    for date, i, p in todo:
        tag = 'workshop-' + date[:7]
        if tag not in shelf:
            r = gh('api', 'repos/%s/releases/tags/%s' % (repo, tag))
            if r.returncode != 0:
                y, m = date[:4], int(date[5:7])
                r = gh('api', '-X', 'POST', 'repos/%s/releases' % repo, '-f', 'tag_name=' + tag, '-f', 'target_commitish=main',
                       '-f', 'name=Workshop \u00b7 %s %s' % (MONTHS[m - 1], y), '-f', 'body=' + NOTES)
                if r.returncode != 0:
                    print('COULD NOT MAKE THE RELEASE %s: %s' % (tag, r.stderr.strip())); sys.exit(2)
            shelf[tag] = json.loads(r.stdout)
        rel = shelf[tag]
        if any(a['name'] == i['asset'] and a.get('state') == 'uploaded' for a in rel.get('assets', [])):
            print('already on the shelf: ' + i['asset']); continue
        url = 'https://uploads.github.com/repos/%s/releases/%s/assets?name=%s' % (repo, rel['id'], i['asset'])
        print('uploading %s (%.1f MB) ...' % (i['asset'], os.path.getsize(p) / 1048576), flush=True)
        r = gh('api', '-X', 'POST', url, '-H', 'Content-Type: video/mp4', '--input', p)
        print('  done' if r.returncode == 0 else '  FAILED: ' + r.stderr.strip()[:300])
    print('\nFinished. The workshop page shows each file by itself within a minute or two. Nothing was deleted.')


if __name__ == '__main__':
    main()
