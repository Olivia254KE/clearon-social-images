#!/usr/bin/env python3
"""Keep LOG.md short and give runs a compact view of what was already posted.

  python3 tools/log_tools.py digest [--days 56] [--devices 7]
      One line per asset posted in the last N days (date, letter, name, format/headline, source pages),
      read from LOG.md and LOG_ARCHIVE.md, plus the "Device note" lines of the last few days.
      Use it for the repeat checks (facts, quotes, questions, scenarios, devices) instead of reading LOG.md.
  python3 tools/log_tools.py archive [--keep-days 14]
      Moves LOG.md sections older than that to the end of LOG_ARCHIVE.md (nothing is deleted).
"""
import argparse, os, re, sys
from datetime import datetime, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from autopilot_common import REPO, now_eat

LOG = os.path.join(REPO, 'LOG.md')
ARCHIVE = os.path.join(REPO, 'LOG_ARCHIVE.md')
DATE = re.compile(r'20\d\d-\d\d-\d\d')
ASSET = re.compile(r'`posters/(20\d\d-\d\d-\d\d)_([a-e])_([a-z0-9-]+?)(?:_v\d+)?(?:_\d\d)?(?:\.\.\d\d)?\.(?:jpg|pdf)`')
SLUG = re.compile(r'\b([a-z0-9]+(?:-[a-z0-9]+){2,})/')


def split_sections(text):
    """[(heading_date or None, section text)]; the part before the first '## ' heading has date None."""
    parts = re.split(r'(?m)^(?=## )', text)
    out, prev = [], None
    for i, part in enumerate(parts):
        if i == 0 and not part.startswith('## '):
            out.append((None, part)); continue
        m = DATE.search(part.splitlines()[0])
        d = datetime.strptime(m.group(), '%Y-%m-%d').date() if m else prev
        prev = d
        out.append((d, part))
    return out


def cmd_archive(a):
    text = open(LOG).read()
    secs = split_sections(text)
    cut = now_eat().date() - timedelta(days=a.keep_days)
    keep, move = [], []
    for d, part in secs:
        (move if d is not None and d < cut else keep).append(part)
    if not move:
        print('Nothing to archive.'); return
    head = '' if os.path.exists(ARCHIVE) else \
        '# Clearon social schedule log: archive\n\nOlder LOG.md sections, moved by tools/log_tools.py archive.\n\n'
    with open(ARCHIVE, 'a') as f:
        f.write(head + ''.join(move))
    with open(LOG, 'w') as f:
        f.write(''.join(keep))
    print(f'Archived {len(move)} sections (before {cut}); LOG.md now {os.path.getsize(LOG) // 1024} KB.')


def short(s, n):
    s = re.sub(r'\s+', ' ', s).strip()
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


def cmd_digest(a):
    text = ''.join(open(p).read() for p in (ARCHIVE, LOG) if os.path.exists(p))
    today = now_eat().date()
    since = today - timedelta(days=a.days)
    assets = {}
    for line in text.splitlines():
        m = ASSET.search(line)
        if not m or not line.lstrip().startswith('-'):
            continue
        d = datetime.strptime(m.group(1), '%Y-%m-%d').date()
        if d < since:
            continue
        rest = re.sub(r'(?:,\s*)?(?:PDF\s*)?`[^`]*`', '', line[m.end():]).lstrip(' :—-,')
        rest = re.split(r'\bQA:', rest)[0]
        pages = sorted(set(SLUG.findall(rest)))
        key = (m.group(1), m.group(2))
        # the newest mention of an asset wins (a _v2 or a later fix replaces the first description)
        assets[key] = f'{m.group(1)} {m.group(2).upper()} {m.group(3)}: {short(rest, a.width)}' + \
                      (f' [{", ".join(pages)}]' if pages else '')
    print(f'# Assets since {since} ({len(assets)}), oldest first')
    for k in sorted(assets):
        print(assets[k])
    dev_since = today - timedelta(days=a.devices)
    print(f'\n# Device notes since {dev_since}')
    for d, part in split_sections(text):
        if d and d >= dev_since:
            for line in part.splitlines():
                if line.startswith('Device note'):
                    print(f'{d}: {short(line.split(":", 1)[1], 400)}')


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('digest'); p.add_argument('--days', type=int, default=56)
    p.add_argument('--devices', type=int, default=7); p.add_argument('--width', type=int, default=220)
    p = sub.add_parser('archive'); p.add_argument('--keep-days', type=int, default=14)
    a = ap.parse_args()
    {'digest': cmd_digest, 'archive': cmd_archive}[a.cmd](a)


if __name__ == '__main__':
    main()
