#!/usr/bin/env python3
"""Make videos and run every automatic check for a day's assets.

  python3 tools/build.py video <make_video.py arguments...>
      Runs tools/make_video.py and records the thumbnail offset, cover and style in <work>/videos.json
      (publish.py reads the offset from there).
  python3 tools/build.py check 2026-12-05 [2026-12-06 ...]
      For those dates: builds missing/stale carousel PDFs, runs qa_check on images, Stories and videos,
      makes review sheets for the reviewer, and runs the caption checks on posts.json.
      Prints ALL CHECKS PASSED or the problems.
  python3 tools/build.py recent 2026-12-19 [--days 7]
      One small contact sheet per earlier day (feed images only, labelled), for the reviewer's "no repeat
      from the last 7 days" check: give it these sheets instead of the full-size paths.
"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from autopilot_common import *

VIDEOS = os.path.join(WORK, 'videos.json')


def cmd_video(args):
    r = run(['python3', 'tools/make_video.py'] + args, check=False)
    out = r.stdout + r.stderr
    print('\n'.join(out.strip().splitlines()[-5:]))
    if r.returncode != 0:
        sys.exit('make_video.py failed')
    mp4 = args[args.index('--out') + 1]
    rec = {}
    for key, pat in (('offset', r'THUMBNAIL_OFFSET_MS=(\d+)'), ('cover', r'COVER_JPG=(\S+)'), ('style', r'STYLE (.+)')):
        m = re.search(pat, out)
        if m:
            rec[key] = int(m.group(1)) if key == 'offset' else m.group(1).strip()
    vids = load_json(VIDEOS, {})
    vids[mp4] = rec
    save_json(VIDEOS, vids)


def make_pdfs(date):
    from PIL import Image
    made = []
    series = {}
    for f in sorted(glob.glob(os.path.join(REPO, f'posters/{date}_*_[0-9][0-9].jpg'))):
        series.setdefault(re.sub(r'_\d\d\.jpg$', '', f), []).append(f)
    for base, files in series.items():
        pdf = os.path.join(REPO, 'posters/docs', os.path.basename(base) + '.pdf')
        if os.path.exists(pdf) and os.path.getmtime(pdf) >= max(map(os.path.getmtime, files)):
            continue
        os.makedirs(os.path.dirname(pdf), exist_ok=True)
        ims = [Image.open(x).convert('RGB') for x in files]
        ims[0].save(pdf, save_all=True, append_images=ims[1:], resolution=150)
        made.append(os.path.relpath(pdf, REPO))
    return made


def current(files):
    """Drop files replaced by a later _vN version."""
    def split(f):
        m = re.match(r'(.*?)(?:_v(\d+))?((?:_\d\d)?(?:_story|_cover)?\.\w+)$', f); return m.group(1), int(m.group(2) or 1), m.group(3)
    top = {}
    for f in files:
        b, v, _ = split(f); top[b] = max(top.get(b, 1), v)
    return [f for f in files if split(f)[1] == top[split(f)[0]]]


def cmd_check(dates):
    ok = True
    for d in dates:
        pdfs = make_pdfs(d)
        if pdfs:
            print('PDF made:', ', '.join(pdfs))
    imgs = current(sorted(f for d in dates for f in glob.glob(os.path.join(REPO, f'posters/{d}_*.jpg')))) \
        + current(sorted(f for d in dates for f in glob.glob(os.path.join(REPO, f'posters/stories/{d}_*.jpg'))))
    if imgs:
        r = run(['python3', 'tools/qa_check.py', 'images'] + imgs, check=False)
        bad = [l for l in r.stdout.splitlines() if l.startswith('FAIL')]
        print(f'Images: {len(imgs)} checked' + ('' if not bad else '\n' + '\n'.join(bad)))
        ok &= not bad and r.returncode == 0
    vids = load_json(VIDEOS, {})
    for d in dates:
        for mp4 in current(sorted(glob.glob(os.path.join(REPO, f'posters/videos/{d}_*.mp4')))):
            rel = os.path.relpath(mp4, REPO)
            off = (vids.get(rel) or {}).get('offset')
            if off is None:
                print(f'FAIL {rel}: no offset recorded (make it with build.py video)'); ok = False; continue
            r = run(['python3', 'tools/qa_check.py', 'videos', '--thumb-ms', str(off), '--sheet-dir', WORK, mp4],
                    check=False)
            bad = [l for l in r.stdout.splitlines() if l.startswith('FAIL')]
            print(f'Video {os.path.basename(mp4)}: ' + ('pass' if not bad and r.returncode == 0 else '\n'.join(bad)))
            ok &= not bad and r.returncode == 0
    # review sheets, 8 images per sheet
    covers = current(sorted(glob.glob(os.path.join(REPO, f'posters/videos/{dates[0]}_*_cover.jpg'))))
    sheet_in = imgs + covers
    for i in range(0, len(sheet_in), 8):
        out = os.path.join(WORK, f'sheet_{dates[0]}_{i // 8 + 1}.jpg')
        run(['python3', 'tools/qa_check.py', 'sheet', '--out', out] + sheet_in[i:i + 8], check=False)
        print('Review sheet:', out)
    if os.path.exists(os.path.join(WORK, 'posts.json')):
        r = run(['python3', 'tools/publish.py', 'captions'], check=False)
        print('Captions:', r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr.strip())
        ok &= r.returncode == 0
    print('ALL CHECKS PASSED' if ok else 'CHECKS FAILED')
    sys.exit(0 if ok else 1)


def cmd_recent(args):
    from datetime import date
    from PIL import Image, ImageDraw
    d0 = date.fromisoformat(args[0])
    days = int(args[args.index('--days') + 1]) if '--days' in args else 7
    tw, th, pad = 216, 270, 24
    for k in range(1, days + 1):
        d = (d0 - timedelta(days=k)).isoformat()
        files = sorted(f for f in glob.glob(os.path.join(REPO, f'posters/{d}_*.jpg'))
                       if not re.search(r'_(0[2-9]|1\d)\.jpg$', f))   # carousels: hook slide only
        if not files:
            continue
        # newest version only: drop x.jpg when x_v2.jpg exists
        names = {os.path.basename(f) for f in files}
        files = [f for f in files if not any(n != os.path.basename(f) and n.startswith(os.path.basename(f)[:-4] + '_v')
                                             for n in names)]
        per_row = min(8, len(files))
        rows = (len(files) + per_row - 1) // per_row
        sh = Image.new('RGB', (per_row * (tw + 8) + 8, rows * (th + pad + 8) + 8), (255, 255, 255))
        dr = ImageDraw.Draw(sh)
        for i, f in enumerate(files):
            x, y = 8 + (i % per_row) * (tw + 8), 8 + (i // per_row) * (th + pad + 8)
            sh.paste(Image.open(f).convert('RGB').resize((tw, th)), (x, y))
            dr.text((x, y + th + 4), os.path.basename(f)[11:-4][:34], fill=(0, 0, 0))
        out = os.path.join(WORK, f'recent_{d}.jpg')
        sh.save(out, quality=85)
        print(f'Recent sheet {d} ({len(files)} images): {out}')


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('video', 'check', 'recent'):
        sys.exit(__doc__)
    if sys.argv[1] == 'video':
        cmd_video(sys.argv[2:])
    elif sys.argv[1] == 'recent':
        cmd_recent(sys.argv[2:])
    else:
        cmd_check(sys.argv[2:])
