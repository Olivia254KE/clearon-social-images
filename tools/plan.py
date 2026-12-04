#!/usr/bin/env python3
"""Work out which Buffer slots need posts, and what has been used recently.

  python3 tools/plan.py [--days 3] [--scheduled FILE]

With BUFFER_KEY_MAIN and BUFFER_KEY_IG set, it reads the queues and failed posts straight from Buffer.
Without keys, pass --scheduled FILE: a JSON list of {"channel": "<name or channel id>", "dueAt": "<ISO time>"}
(save it from the Buffer MCP list_posts results).
Writes <work>/plan.json and prints a short summary.
"""
import argparse, glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from autopilot_common import *


def scheduled_from_api():
    out, errors = [], []
    for acct in ACCOUNTS:
        if not have_api(acct):
            return None, None
        for p in list_posts(acct, ['scheduled']):
            out.append({'channel': ID2CH.get(p['channelId'], p['channelId']), 'dueAt': p['dueAt']})
        start = (now_eat() - timedelta(hours=48)).astimezone(timezone.utc).isoformat().replace('+00:00', 'Z')
        for p in list_posts(acct, ['error'], due_start=start):
            errors.append({'channel': ID2CH.get(p['channelId'], p['channelId']), 'id': p['id'], 'dueAt': p['dueAt'],
                           'error': (p.get('error') or {}).get('message'), 'text': (p.get('text') or '')[:80]})
    return out, errors


def recent_usage(days_photo=7, days_page=28):
    log = open(os.path.join(REPO, 'LOG.md')).read().splitlines()
    photos = {os.path.basename(p)[:-4] for p in glob.glob(os.path.join(REPO, 'brand/backgrounds/*.jpg'))}
    today = now_eat().date()
    used_photos, used_pages = {}, {}
    last = []
    for line in log:
        dates = [datetime.strptime(d, '%Y-%m-%d').date() for d in re.findall(r'20\d\d-\d\d-\d\d', line)]
        if not dates and line.startswith((' ', '\t')):
            dates = last          # indented sub-bullet: belongs to the asset above
        last = dates or last
        if not dates:
            continue
        age = (today - max(dates)).days
        if age <= days_photo:
            for ph in photos:
                if ph in line:
                    used_photos[ph] = max(used_photos.get(ph, ''), str(max(dates)))
        if age <= days_page:
            for slug in re.findall(r'\b([a-z0-9]+(?:-[a-z0-9]+){2,})/', line):
                used_pages[slug] = max(used_pages.get(slug, ''), str(max(dates)))
    # same photo under two names
    twins = [('container-doors_01', 'container-doors_03'), ('container-doors_02', 'container-doors-lowangle_01'),
             ('ship-tugs_01', 'ship-tugs-wide_01'), ('port-sea-banner_01', 'port-sea-panorama_01')]
    for a, b in twins:
        for x, y in ((a, b), (b, a)):
            if x in used_photos and y not in used_photos:
                used_photos[y] = used_photos[x] + ' (same photo as ' + x + ')'
    free = sorted(photos - set(used_photos))
    return used_photos, free, used_pages


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--days', type=int, default=3)
    ap.add_argument('--scheduled')
    a = ap.parse_args()

    errors = None
    if a.scheduled:
        sched = load_json(a.scheduled, [])
    else:
        sched, errors = scheduled_from_api()
        if sched is None:
            sys.exit('No Buffer API keys set: pass --scheduled FILE (see the help text).')
    for s in sched:
        s['channel'] = ID2CH.get(s['channel'], s['channel'])
        s['t'] = parse_dt(s['dueAt'])

    now = now_eat()
    earliest = now + timedelta(hours=MIN_LEAD_HOURS)
    plan = {'generated': now.isoformat(), 'counts': {}, 'empty': [], 'errors': errors}
    for ch, slots in SLOTS.items():
        mine = [s['t'] for s in sched if s['channel'] == ch and s['t'] > now]
        count = len(mine)
        plan['counts'][ch] = count
        for d in range(a.days + 1):
            day = (now + timedelta(days=d)).date()
            for hhmm, what in slots:
                h, m = map(int, hhmm.split(':'))
                t = datetime(day.year, day.month, day.day, h, m, tzinfo=EAT)
                if t < earliest or count >= MAX_PER_CHANNEL:
                    continue
                if any(abs((x - t).total_seconds()) <= FILLED_WINDOW_MIN * 60 for x in mine):
                    continue
                plan['empty'].append({'channel': ch, 'due': t.strftime('%Y-%m-%dT%H:%M'), 'what': what})
                count += 1
    plan['empty'].sort(key=lambda e: (e['due'], e['channel']))
    plan['photos_used_7d'], plan['photos_free'], plan['pages_used_28d'] = recent_usage()
    save_json(os.path.join(WORK, 'plan.json'), plan)

    print('Scheduled now:', ', '.join(f'{k} {v}' for k, v in plan['counts'].items()))
    by_day = {}
    for e in plan['empty']:
        by_day.setdefault(e['due'][:10], []).append(f"{e['channel']} {e['due'][11:]} {e['what']}")
    for d, items in by_day.items():
        print(f'EMPTY {d}: ' + '; '.join(items))
    if errors:
        print('FAILED POSTS (48h):')
        for e in errors:
            print(f"  {e['channel']} {e['dueAt']} {e['id']}: {e['error']} | {e['text']}")
    elif errors is None:
        print('Failed posts: not checked (no API keys) - check them with the Buffer MCP.')
    print('Photos free to use (not in last 7 days):', ', '.join(plan['photos_free']))
    print('Pages used in last 28 days:', ', '.join(sorted(plan['pages_used_28d'])))
    print('Plan written to', os.path.join(WORK, 'plan.json'))


if __name__ == '__main__':
    main()
