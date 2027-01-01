#!/usr/bin/env python3
"""Work out which Buffer slots need posts, and what has been used recently.

  python3 tools/plan.py [--days 3] [--scheduled FILE]

Accounts with a working Buffer API key (env BUFFER_KEY_MAIN / BUFFER_KEY_IG, or a network secret for
api.buffer.com) are read straight from Buffer, failed posts included. For any other account pass --scheduled FILE:
a JSON list of {"channel": "<name or channel id>", "dueAt": "<ISO time>"} saved from the Buffer MCP list_posts
(only that account's channels are taken from the file).
Writes <work>/plan.json and prints a short summary.
"""
import argparse, glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from autopilot_common import *


def scheduled_from_api(accts):
    out, errors, waiting = [], [], []
    for acct in accts:
        for p in list_posts(acct, ['scheduled']):
            out.append({'channel': ID2CH.get(p['channelId'], p['channelId']), 'dueAt': p['dueAt']})
        # reminders already sent to the owner's phone and not marked as published: neither failed nor published
        week = (now_eat() - timedelta(days=7)).astimezone(timezone.utc).isoformat().replace('+00:00', 'Z')
        for p in list_posts(acct, ['scheduled', 'sending', 'sent', 'error'], due_start=week):
            if p.get('schedulingType') == 'notification' and p.get('notificationStatus') == 'notified':
                waiting.append({'channel': ID2CH.get(p['channelId'], p['channelId']), 'id': p['id'], 'dueAt': p['dueAt'],
                                'status': p['status'], 'text': (p.get('text') or '')[:80]})
        start = (now_eat() - timedelta(hours=48)).astimezone(timezone.utc).isoformat().replace('+00:00', 'Z')
        for p in list_posts(acct, ['error'], due_start=start):
            if any(w['id'] == p['id'] for w in waiting):
                continue
            errors.append({'channel': ID2CH.get(p['channelId'], p['channelId']), 'id': p['id'], 'dueAt': p['dueAt'],
                           'error': (p.get('error') or {}).get('message'), 'text': (p.get('text') or '')[:80]})
    return out, errors, waiting


def log_lines():
    """LOG_ARCHIVE.md (older sections) then LOG.md, as one list of lines."""
    out = []
    for name in ('LOG_ARCHIVE.md', 'LOG.md'):
        path = os.path.join(REPO, name)
        if os.path.exists(path):
            out += open(path).read().splitlines()
    return out


# owner, 22 Dec 2026: no photos with clearly visible people who are not part of Clearon
HAS_PEOPLE = {'tractor-field_01', 'mangoes-crates_01', 'air-night-apron_01', 'water-pumps_01', 'caliper-measuring_01', 'warehouse-cartons_01'}


def recent_usage(days_photo=7, days_page=28):
    log = log_lines()
    photos = {os.path.basename(p)[:-4] for p in glob.glob(os.path.join(REPO, 'brand/backgrounds/*.jpg'))} - HAS_PEOPLE
    today = now_eat().date()
    used_photos, used_pages = {}, {}
    # each section (from one heading to the next) is dated by the newest date anywhere in it, because
    # undated prose ("Photos (…)", reviewer notes) often sits above the asset lines that carry the set's date
    find = lambda l: [datetime.strptime(d, '%Y-%m-%d').date() for d in re.findall(r'20\d\d-\d\d-\d\d', l)]
    sec_of, sec_max, sec = [], {}, -1
    for line in log:
        if line.startswith('#'):
            sec += 1
        sec_of.append(sec)
        ds = find(line) + ([sec_max[sec]] if sec_max.get(sec) else [])
        sec_max[sec] = max(ds) if ds else None
    last = []
    for line, sec in zip(log, sec_of):
        dates = find(line)
        if not dates and line.startswith((' ', '\t')):
            dates = last          # indented sub-bullet: belongs to the asset above
        last = dates or last
        if not dates and sec_max.get(sec):
            dates = [sec_max[sec]]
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
    ap.add_argument('--evening', action='store_true',
                    help='20:51 check: print "Evening check: tomorrow full" or what is missing, and stop')
    a = ap.parse_args()

    # accounts whose API key works are read from the API; the rest come from --scheduled FILE (MCP list_posts)
    api_accts = [x for x in ACCOUNTS if have_api(x)]
    mcp_accts = [x for x in ACCOUNTS if x not in api_accts]
    sched, errors, waiting = scheduled_from_api(api_accts)
    if mcp_accts:
        if not a.scheduled:
            sys.exit('No working Buffer API key for: ' + ', '.join(mcp_accts) + '. Save their queues from the MCP '
                     'list_posts as {"channel","dueAt"} JSON and pass --scheduled FILE.')
        mine = {ch for ch, c in CHANNELS.items() if c['acct'] in mcp_accts}
        extra = [s for s in load_json(a.scheduled, []) if ID2CH.get(s['channel'], s['channel']) in mine]
        sched += extra
        errors = errors if api_accts else None
    print('Queues: ' + ', '.join([f'{x} via API' for x in api_accts] + [f'{x} via --scheduled' for x in mcp_accts]))
    for s in sched:
        s['channel'] = ID2CH.get(s['channel'], s['channel'])
        s['t'] = parse_dt(s['dueAt'])

    now = now_eat()
    earliest = now + timedelta(hours=MIN_LEAD_HOURS)
    plan = {'generated': now.isoformat(), 'counts': {}, 'empty': [], 'errors': errors, 'reminders_waiting': waiting}
    for ch, slots in SLOTS.items():
        mine = [s['t'] for s in sched if s['channel'] == ch and s['t'] > now]
        # a reminder Buffer still holds as scheduled after its time takes room under the cap too
        count = len(mine) + sum(1 for w in waiting if w['channel'] == ch and w['status'] == 'scheduled'
                                and parse_dt(w['dueAt']) <= now)
        plan['counts'][ch] = count
        for d in range(a.days + 1):
            day = (now + timedelta(days=d)).date()
            for hhmm, what in slots:
                h, m = map(int, hhmm.split(':'))
                t = datetime(day.year, day.month, day.day, h, m, tzinfo=EAT)
                if t < earliest:
                    continue
                if any(abs((x - t).total_seconds()) <= FILLED_WINDOW_MIN * 60 for x in mine):
                    continue
                e = {'channel': ch, 'due': t.strftime('%Y-%m-%dT%H:%M'), 'what': what}
                if count >= MAX_PER_CHANNEL:
                    e['over_cap'] = True   # still built: publish.py schedule saves it to held.json
                plan['empty'].append(e)
                count += 1
    plan['empty'].sort(key=lambda e: (e['due'], e['channel']))
    if a.evening:
        return evening(sched, plan, now)
    plan['photos_used_7d'], plan['photos_free'], plan['pages_used_28d'] = recent_usage()
    save_json(os.path.join(WORK, 'plan.json'), plan)

    print('Scheduled now:', ', '.join(f'{k} {v}' for k, v in plan['counts'].items()))
    by_day = {}
    for e in plan['empty']:
        by_day.setdefault(e['due'][:10], []).append(f"{e['channel']} {e['due'][11:]} {e['what']}"
                                                  + (' (over cap: will be held)' if e.get('over_cap') else ''))
    for d, items in by_day.items():
        print(f'EMPTY {d}: ' + '; '.join(items))
    if waiting:
        print('REMINDERS WAITING for the owner to publish (not failed, not published; do not post again):')
        for w in waiting:
            print(f"  {w['channel']} {w['dueAt']} {w['id']} | {w['text']}")
    if errors:
        print('FAILED POSTS (48h):')
        for e in errors:
            print(f"  {e['channel']} {e['dueAt']} {e['id']}: {e['error']} | {e['text']}")
    elif errors is None:
        print('Failed posts: not checked (no API keys) - check them with the Buffer MCP.')
    if errors is not None and mcp_accts:
        print('Failed posts for ' + ', '.join(mcp_accts) + ': not checked here - check them with the Buffer MCP.')
    print('Photos free to use (not in last 7 days):', ', '.join(plan['photos_free']))
    print('Pages used in last 28 days:', ', '.join(sorted(plan['pages_used_28d'])))
    print('Plan written to', os.path.join(WORK, 'plan.json'))


def evening(sched, plan, now):
    """Tomorrow is full when every channel except YouTube has at least one post tomorrow and no held post is waiting."""
    tomorrow = (now + timedelta(days=1)).date()
    # YouTube may stay empty: it only takes a video, one a day
    missing = [ch for ch in SLOTS if ch != 'youtube' and not any(s['channel'] == ch and s['t'].date() == tomorrow for s in sched)]
    held = [h for h in load_json(HELD, []) if parse_dt(h['due']) > now]
    # a channel whose finished posts for tomorrow wait in held.json needs scheduling, not a rebuild
    waiting = {h['channel'] for h in held if parse_dt(h['due']).date() == tomorrow}
    missing = [ch for ch in missing if ch not in waiting]
    save_json(os.path.join(WORK, 'plan.json'), plan)
    if not missing and not held:
        print('Evening check: tomorrow full')
        return
    print('Evening check: work needed.')
    if missing:
        print('  No posts tomorrow on: ' + ', '.join(missing) + ' (run the full brief for tomorrow)')
    if held:
        print(f'  {len(held)} held posts waiting (publish.py schedule --held): '
              + '; '.join(f"{h['channel']} {h['due']} {h.get('label', '')}" for h in held))
    room = {ch: MAX_PER_CHANNEL - n for ch, n in plan['counts'].items()}
    print('  Room now: ' + ', '.join(f'{k} {v}' for k, v in room.items()))


if __name__ == '__main__':
    main()
