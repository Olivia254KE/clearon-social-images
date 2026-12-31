#!/usr/bin/env python3
"""Push assets, confirm they are live, and schedule every post in one go.

  python3 tools/publish.py captions            # caption checks (qa_check.py) for every post in posts.json
  python3 tools/publish.py push                # commit + push posters/, then confirm every file's raw URL is 200
  python3 tools/publish.py schedule [--dry-run] [--via api|mcp] [--held]
      Schedules only what fits under each channel's 10-post cap (counts from a fresh plan.json); the rest is
      saved to held.json in the repo. --held (evening check, after plan.py) schedules the posts in held.json.
  python3 tools/publish.py apitest             # one-off: checks the Buffer API keys by saving a draft per account

posts.json (in the work folder, CLEARON_WORK) is the single source for the run's posts. A list of:
  {"label": "5 A", "channel": "instagram|tiktok|youtube|x|facebook|linkedin",
   "due": "2026-12-05T07:30",                      # Nairobi time
   "text": "caption",                              # not needed for Stories
   "images": [{"path": "posters/..jpg", "alt": "..."}],   # one or more (carousel), in order
   "video": "posters/videos/..mp4",                # Instagram or Facebook Reel, TikTok or LinkedIn video (offset read from videos.json)
   "story": true,                                  # Instagram or Facebook Story (one 9:16 image in images)
   "link": "https://...",                          # FB/LinkedIn link-preview post (no media), or Story sticker
   "pdf": "posters/docs/..pdf", "pdf_title": "...", "thumb": "posters/.._01.jpg",   # LinkedIn document
   "title": "TikTok or YouTube title",
   "card": true, "fact_source": "https://clearonlogistics.co.ke/<page>/"}   # for the caption check

--via api uses the Buffer public API (env BUFFER_KEY_MAIN for info@clearonlogistics.co.ke,
BUFFER_KEY_IG for the Instagram/TikTok/YouTube account). --via mcp (or no keys) writes mcp_calls.json:
the exact create_post arguments for Claude to send through the Buffer MCP tools, one call each.
YouTube posts are always created as phone reminders (schedulingType "notification"), on both routes: the owner
publishes them by hand, so "OK" here means the reminder is set, not that the video is on YouTube.
"""
import argparse, os, re, sys, time, json, subprocess, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from autopilot_common import *

POSTS = os.path.join(WORK, 'posts.json')
VIDEOS = os.path.join(WORK, 'videos.json')


def load_posts():
    posts = load_json(POSTS)
    if not posts:
        sys.exit(f'No posts found in {POSTS}')
    return posts


def media_paths(p):
    paths = [i['path'] for i in p.get('images', [])]
    for k in ('video', 'pdf', 'thumb'):
        if p.get(k):
            paths.append(p[k])
    if p.get('video'):
        cov = p['video'][:-4] + '_cover.jpg'
        if os.path.exists(os.path.join(REPO, cov)):
            paths.append(cov)
    return paths


# ---------------- captions ----------------
def cmd_captions(_):
    caps = []
    for p in load_posts():
        c = {'platform': p['channel'], 'label': p.get('label', p['due']), 'card': bool(p.get('card'))}
        if p.get('story'):
            c.update(story=True, link=p.get('link'))
        else:
            c['text'] = p['text']
            if p.get('link'):
                c['link'] = p['link']
        if p.get('fact_source'):
            c['fact_source'] = p['fact_source']
        if p.get('images') and not p.get('story'):
            c['alts'] = [i.get('alt', '') for i in p['images']]
        caps.append(c)
    path = os.path.join(WORK, 'captions.json')
    save_json(path, caps)
    r = run(['python3', 'tools/qa_check.py', 'captions', path], check=False)
    print('\n'.join(l for l in r.stdout.splitlines() if not l.startswith('PASS')))
    if r.returncode != 0 or 'ALL CHECKS PASSED' not in r.stdout:
        sys.exit(1)


# ---------------- push ----------------
ALLOWED = ['posters', 'brand', 'tools', 'docs', 'LOG.md', 'LOG_ARCHIVE.md', 'INSIGHTS.md', 'CLAUDE.md', 'held.json']


def cmd_push(a):
    run('git add -A -- ' + ' '.join(x for x in ALLOWED if os.path.exists(os.path.join(REPO, x))
                                     or run(['git', 'ls-files', x], check=False).stdout.strip())
        + " ':!tools/__pycache__'")
    if run('git diff --cached --quiet', check=False).returncode != 0:
        run(['git', 'commit', '-qm', a.message or f'Autopilot assets {now_eat():%Y-%m-%d %H:%M}'])
    for attempt in (1, 2):
        r = run('git push -q origin main', check=False)
        if r.returncode == 0:
            break
        run('git pull -q --rebase origin main', check=False)
    else:
        sys.exit('PUSH FAILED twice: use the fallback (reuse older live images).')
    posts = load_json(POSTS, [])
    paths = sorted({m for p in posts for m in media_paths(p)})
    bad = []
    for _ in range(4):
        bad = [m for m in paths if http_status(RAW + m) != 200]
        if not bad:
            break
        time.sleep(15)
    print(f'Pushed. Raw URLs live: {len(paths) - len(bad)}/{len(paths)}')
    if bad:
        sys.exit('NOT LIVE: ' + ', '.join(bad))


# ---------------- schedule ----------------
def build_input(p, via):
    ch = p['channel']
    due = parse_dt(p['due'])
    if due < now_eat() + timedelta(minutes=10):
        raise ValueError(f'{p.get("label")} {ch} {p["due"]}: too soon or in the past')
    vids = load_json(VIDEOS, {})
    inp = {'channelId': CHANNELS[ch]['id'],
           'schedulingType': 'notification' if ch in REMINDER_CHANNELS else 'automatic',
           'mode': 'customScheduled',
           'dueAt': due.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z') if via == 'api'
           else due.strftime('%Y-%m-%dT%H:%M:%S+03:00'),
           'text': p.get('text', '')}
    assets = []
    for im in p.get('images', []):
        assets.append({'image': {'url': RAW + im['path'], 'metadata': {'altText': im.get('alt', '')}}})
    if p.get('video'):
        off = p.get('video_offset', (vids.get(p['video']) or {}).get('offset'))
        if off is None:
            raise ValueError(f'No thumbnail offset recorded for {p["video"]} (make it with build.py video)')
        v = {'url': RAW + p['video']}
        if ch in ('instagram', 'tiktok'):       # the only channels that take a chosen cover frame
            v['metadata'] = {'thumbnailOffset': int(off)}
        assets.append({'video': v})
    if p.get('pdf'):
        assets.append({'document': {'url': RAW + p['pdf'], 'title': p.get('pdf_title', 'Guide'),
                                    'thumbnailUrl': RAW + p['thumb']}})
    if assets:
        inp['assets'] = assets
    md = {}
    if ch == 'facebook':
        if p.get('story'):
            md['facebook'] = {'type': 'story'}   # same 9:16 image as the Instagram Story; no link sticker
        else:
            # short videos go out as Reels; the weekly long-form stays an ordinary video post
            md['facebook'] = {'type': 'reel' if p.get('video') and not p.get('long_video') else 'post'}
        if p.get('link') and not assets:
            md['facebook']['linkAttachment'] = {'url': p['link']}
    elif ch == 'linkedin':
        if p.get('link') and not assets:
            md['linkedin'] = {'linkAttachment': {'url': p['link']}}
    elif ch == 'instagram':
        if p.get('story'):
            md['instagram'] = {'type': 'story', 'shouldShareToFeed': False}
            if p.get('link'):
                md['instagram']['link'] = p['link']
        else:
            md['instagram'] = {'type': 'reel' if p.get('video') else 'post', 'shouldShareToFeed': True}
    elif ch == 'tiktok':
        md['tiktok'] = {'title': p.get('title', '')[:89]}
    elif ch == 'youtube':
        t = p.get('title', '').strip()
        if not p.get('video') or not t or len(t) > 100 or re.search('[<>]', t + inp['text']):
            raise ValueError(f'{p.get("label")} youtube: needs a video, a title of 1-100 characters, and no < or >')
        md['youtube'] = {'title': t, 'type': 'regularVideo' if p['video'].endswith('_wide.mp4') else 'short', 'categoryId': '27', 'privacy': 'public', 'madeForKids': False}
    if p.get('story'):
        if ch not in ('instagram', 'facebook'):
            raise ValueError(f'{p.get("label")} {ch}: Stories go only to Instagram and Facebook')
        if len(assets) != 1 or 'image' not in assets[0]:
            raise ValueError(f'{p.get("label")} {ch}: a Story needs exactly one 9:16 image')
    if md:
        inp['metadata'] = md
    if ch in ('instagram', 'tiktok') and not assets and not p.get('story'):
        raise ValueError(f'{p.get("label")} {ch}: needs an image or video')
    return inp


CREATE = '''mutation C($input: CreatePostInput!){createPost(input:$input){
  ... on PostActionSuccess { post { id status dueAt schedulingType } }
  ... on MutationError { message } }}'''


def upload_by_url(acct, url):
    key = os.environ.get(ACCOUNTS[acct]['env']) or 'proxy-injected'
    body = json.dumps({'url': url, 'metadata': {'name': url.rsplit('/', 1)[-1],
                                                 'organizationId': ACCOUNTS[acct]['org']}}).encode()
    req = urllib.request.Request(UPLOAD_URL, data=body, headers={
        'Authorization': f'Bearer {key}', 'Content-Type': 'application/json', 'Prefer': 'wait=30'})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return json.loads(r.read())['id']
    except urllib.error.HTTPError as e:      # one refused upload must not stop the other posts
        raise RuntimeError(f'Buffer upload HTTP {e.code} for {url}')


def with_asset_ids(acct, inp):
    """Fallback when the API wants uploaded asset ids instead of URLs."""
    new = []
    for a in inp.get('assets', []):
        (kind, v), = a.items()
        aid = upload_by_url(acct, v['url'])
        item = {'id': aid}
        if kind == 'video':
            if v.get('metadata'): item['metadata'] = v['metadata']
        if kind == 'document':
            item['title'] = v['title']
        new.append({kind: item})
    out = dict(inp)
    out['assets'] = new
    return out


def create_api(acct, inp):
    for attempt in range(5):
        try:
            d = gql(acct, CREATE, {'input': inp})['createPost']
        except RuntimeError as e:
            if attempt == 0 and inp.get('assets') and 'url' in json.dumps(inp['assets']):
                inp = with_asset_ids(acct, inp)        # schema wants asset ids
                continue
            return None, str(e)
        if 'post' in d:
            if d['post'].get('schedulingType') != inp['schedulingType']:
                print(f"WARNING {d['post']['id']}: Buffer saved it as {d['post'].get('schedulingType')}, not {inp['schedulingType']}")
            return d['post']['id'], None
        msg = d.get('message', str(d))
        if 'processing' in msg.lower():
            time.sleep(20)
            continue
        if attempt == 0 and inp.get('assets') and ('asset' in msg.lower() or 'url' in msg.lower()):
            inp = with_asset_ids(acct, inp)
            continue
        return None, msg
    return None, 'asset still processing after retries'


def split_by_room(posts):
    """Posts that fit under each channel's 10-post cap (plan.json counts), and the rest. Feed posts get the room
    first, soonest first; Stories come last (INSIGHTS: they are the first thing to skip when the cap is tight)."""
    plan = load_json(os.path.join(WORK, 'plan.json'))
    if not plan or (now_eat() - parse_dt(plan['generated'])).total_seconds() > 3 * 3600:
        sys.exit('plan.json is missing or over 3 h old: run plan.py first (the cap check needs fresh counts).')
    room = {ch: MAX_PER_CHANNEL - n for ch, n in plan['counts'].items()}
    fit, held = [], []
    for p in sorted(posts, key=lambda p: (bool(p.get('story')), p['due'])):
        if room.get(p['channel'], 0) > 0:
            room[p['channel']] -= 1
            fit.append(p)
        else:
            held.append(p)
    return fit, held


def save_held(held):
    """held.json lives in the repo so the 20:51 run (a fresh container) can schedule it without rebuilding."""
    vids = load_json(VIDEOS, {})
    for h in held:
        if h.get('video') and 'video_offset' not in h:
            off = (vids.get(h['video']) or {}).get('offset')
            if off is not None:
                h['video_offset'] = int(off)
    if held:
        save_json(HELD, held)
    elif os.path.exists(HELD):
        os.remove(HELD)


def cmd_schedule(a):
    if a.held:
        waiting = load_json(HELD, [])
        posts = [h for h in waiting if parse_dt(h['due']) > now_eat() + timedelta(minutes=10)]
        for h in waiting:
            if h not in posts:
                print('EXPIRED (slot passed before there was room):', h['channel'], h['due'], h.get('label', ''))
        if not posts:
            save_held([]); print('No held posts to schedule.'); return
        print(f'{len(posts)} held posts loaded from held.json')
    else:
        posts = load_posts()
    # Buffer loads media from the public links when a post is created and when it is published. Links that don't
    # answer (e.g. the repository was made private, 24 Dec 2026) mean refused or failed posts: keep those in held.json.
    status = {m: http_status(RAW + m) for m in sorted({m for p in posts for m in media_paths(p)})}
    offline = [p for p in posts if any(status[m] != 200 for m in media_paths(p))]
    posts = [p for p in posts if p not in offline]
    if offline:
        print(f'MEDIA LINKS DOWN for {len(offline)} posts (is the repository public and pushed?): kept in held.json, not sent.')
    if not a.ignore_cap:
        posts, held = split_by_room(posts)
        if not a.dry_run:
            save_held(held + offline)
        if held:
            print(f'HELD {len(held)} (channel at 10 posts; saved to held.json, commit it): '
                  + '; '.join(f"{h['channel']} {h['due']} {h.get('label', '')}" for h in held))
    elif offline and not a.dry_run:
        save_held(offline)
    # per account: the API where its key works, otherwise the Buffer MCP connector (or --via for everything)
    via_of = {acct: a.via or ('api' if have_api(acct) else 'mcp') for acct in ACCOUNTS}
    print('Route: ' + ', '.join(f'{acct} via {v}' for acct, v in via_of.items()))
    inputs = []
    for p in posts:
        try:
            inputs.append((p, build_input(p, via_of[CHANNELS[p['channel']]['acct']])))
        except ValueError as e:
            print('SKIP', e)
    mcp_inputs = [(p, inp) for p, inp in inputs if via_of[CHANNELS[p['channel']]['acct']] == 'mcp']
    inputs = [(p, inp) for p, inp in inputs if via_of[CHANNELS[p['channel']]['acct']] == 'api']
    if mcp_inputs:
        calls = []
        for p, inp in mcp_inputs:
            calls.append({'label': p.get('label'), 'channel': p['channel'],
                          'tool': ACCOUNTS[CHANNELS[p['channel']]['acct']]['mcp'], 'args': dict(inp)})
        path = os.path.join(WORK, 'mcp_calls.json')
        save_json(path, calls)
        print(f'{len(calls)} create_post calls written to {path}. Send each one with its "tool" and "args" exactly.')
    if not inputs:
        return
    results = []
    for p, inp in inputs:
        acct = CHANNELS[p['channel']]['acct']
        if a.dry_run:
            print('DRY', p['channel'], p['due'], json.dumps(inp)[:200])
            continue
        try:
            pid, err = create_api(acct, inp)
        except RuntimeError as e:
            pid, err = None, str(e)
        results.append({'label': p.get('label'), 'channel': p['channel'], 'due': p['due'], 'id': pid, 'error': err})
        print(('OK   ' if pid else 'FAIL ') + f"{p['channel']:9} {p['due']} {p.get('label', '')} {pid or err}")
    if a.dry_run:
        return
    save_json(os.path.join(WORK, 'schedule_results.json'), results)
    lines = [f'\n### Scheduled by publish.py ({now_eat():%Y-%m-%d %H:%M} EAT)']
    lines += [f"- {r['channel']} {r['due']} {r['label']}: " + (r['id'] or 'ERROR ' + r['error']) for r in results]
    with open(os.path.join(REPO, 'LOG.md'), 'a') as f:
        f.write('\n'.join(lines) + '\n')
    fails = [r for r in results if not r['id']]
    print(f'Scheduled {len(results) - len(fails)}/{len(results)}; LOG.md updated.')
    if fails:
        sys.exit(1)


def cmd_apitest(_):
    """Checks the API keys and post format by saving one DRAFT per account (drafts never publish)."""
    for acct, ch in (('main', 'x'), ('ig', 'instagram')):
        if not have_api(acct):
            print(f'{acct}: no key ({ACCOUNTS[acct]["env"]})'); continue
        img = 'posters/2026-12-03_c_five-year-audit.jpg'
        p = {'channel': ch, 'due': (now_eat() + timedelta(days=30)).strftime('%Y-%m-%dT%H:%M'),
             'text': 'API test draft (safe to delete)', 'images': [{'path': img, 'alt': 'test'}]}
        inp = build_input(p, 'api')
        inp['saveToDraft'] = True
        pid, err = create_api(acct, inp)
        print(f'{acct}: ' + (f'OK, draft {pid} saved in Buffer (delete it there)' if pid else f'FAILED: {err}'))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('captions'); sub.add_parser('apitest')
    pp = sub.add_parser('push'); pp.add_argument('--message')
    ps = sub.add_parser('schedule'); ps.add_argument('--dry-run', action='store_true')
    ps.add_argument('--via', choices=['api', 'mcp'])
    ps.add_argument('--held', action='store_true', help='schedule the posts waiting in held.json (evening check)')
    ps.add_argument('--ignore-cap', action='store_true', help='skip the 10-post cap check (not normally needed)')
    a = ap.parse_args()
    {'captions': cmd_captions, 'push': cmd_push, 'schedule': cmd_schedule, 'apitest': cmd_apitest}[a.cmd](a)


if __name__ == '__main__':
    main()
