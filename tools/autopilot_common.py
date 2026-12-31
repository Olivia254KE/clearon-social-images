"""Shared settings and helpers for the Clearon autopilot scripts (plan.py, build.py, publish.py)."""
import json, os, re, subprocess, urllib.request, urllib.error
from datetime import datetime, timedelta, timezone

REPO = os.environ.get('CLEARON_REPO', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.environ.get('CLEARON_WORK', os.path.join(os.path.dirname(REPO), 'clearon-work'))
os.makedirs(WORK, exist_ok=True)
HELD = os.path.join(REPO, 'held.json')   # posts built but not yet scheduled (channel cap); kept in the repo
RAW = 'https://raw.githubusercontent.com/Olivia254KE/clearon-social-images/main/'
EAT = timezone(timedelta(hours=3))
SITE = 'https://clearonlogistics.co.ke/'
WA = 'https://wa.me/254115007849'
CONTACT = '📞 +254 115007849 · 💬 WhatsApp: wa.me/254115007849 · ✉️ info@clearonlogistics.co.ke'
CONTACT_X = '📞/💬 WhatsApp +254 115007849'

# account key env var, organisation id, channel id, service
ACCOUNTS = {
    'main': {'env': 'BUFFER_KEY_MAIN', 'org': '6950cc33552e44be216a8b21', 'mcp': 'mcp__Buffer__create_post'},
    'ig':   {'env': 'BUFFER_KEY_IG',   'org': '677a36b2d01115824d984204', 'mcp': 'mcp__Buffer_2__create_post'},
}
CHANNELS = {
    'linkedin':  {'acct': 'main', 'id': '6a643da9e2638b94d7cf91fd'},
    'facebook':  {'acct': 'main', 'id': '6a643d7ce2638b94d7cf918e'},
    'x':         {'acct': 'main', 'id': '6aa15a02cd8b9c702c37883d'},
    'instagram': {'acct': 'ig',   'id': '6af1ae8d62b70b94b0ce6f76'},
    'tiktok':    {'acct': 'ig',   'id': '6af1b02e62b70b94b0ce7c97'},
    'youtube':   {'acct': 'ig',   'id': '6b2b9d6101be4a856cc5279a'},   # replaced Threads on 23 Dec 2026 (owner)
}
# Channels that go out as Buffer phone reminders ("notification publishing"): Buffer's free plan no longer posts to
# YouTube by itself (owner, 31 Dec 2026). The owner publishes by hand when the phone reminder arrives.
REMINDER_CHANNELS = {'youtube'}
ID2CH = {v['id']: k for k, v in CHANNELS.items()}

# daily slots: (HH:MM, what goes there). "Story A"/"Story B" are Instagram Stories. Owner, 23 Dec 2026:
# Facebook carries videos A and B as Reels (no Facebook Stories) and LinkedIn carries video B.
SLOTS = {
    'instagram': [('07:30', 'A video'), ('08:00', 'Story A'), ('10:00', 'C'), ('13:00', 'D'),
                  ('18:00', 'B video'), ('18:30', 'Story B'), ('20:30', 'E')],
    'tiktok':    [('07:30', 'A video'), ('10:00', 'C'), ('13:00', 'D'), ('18:00', 'B video'), ('20:30', 'E')],
    'youtube':   [('07:30', 'A video')],         # one Short a day (YouTube limit reported by Buffer, 23 Dec 2026)
    'x':         [('08:00', 'link'), ('10:30', 'A'), ('12:00', 'C'), ('17:00', 'B'), ('20:00', 'D')],
    'facebook':  [('10:00', 'link'), ('13:00', 'A video'), ('17:00', 'C'), ('20:00', 'B video')],
    'linkedin':  [('11:00', 'link'), ('13:00', 'A'), ('17:00', 'B video')],
}
MAX_PER_CHANNEL = 10
FILLED_WINDOW_MIN = 45
MIN_LEAD_HOURS = 2


def now_eat():
    return datetime.now(EAT)


def parse_dt(s):
    s = s.replace('Z', '+00:00')
    d = datetime.fromisoformat(s)
    if d.tzinfo is None:
        d = d.replace(tzinfo=EAT)
    return d.astimezone(EAT)


def utm(page_url, platform, date, slot):
    base = page_url if page_url.endswith('/') else page_url + '/'
    return f'{base}?utm_source={platform}&utm_medium=social&utm_campaign=autopilot&utm_content={date}_{slot}'


def load_json(path, default=None):
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def save_json(path, data):
    with open(path, 'w') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


def run(cmd, cwd=REPO, check=True):
    r = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), capture_output=True, text=True)
    if check and r.returncode != 0:
        raise SystemExit(f'FAILED: {cmd}\n{r.stdout}\n{r.stderr}')
    return r


def http_status(url):
    req = urllib.request.Request(url, method='HEAD')
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


# ---------------- Buffer public API (GraphQL) ----------------
API = 'https://api.buffer.com'
UPLOAD_URL = 'https://uploads.buffer.com/uploads/url'


_API_OK = {}


def have_api(acct):
    """True when this account's Buffer API key works: an env key (BUFFER_KEY_MAIN / BUFFER_KEY_IG), or a key the
    cloud environment's proxy adds to api.buffer.com requests (then one small probe query decides). The proxy holds
    one key per host, so at most one account can go through it; the other uses the Buffer MCP connector."""
    if acct not in _API_OK:
        ok = False
        try:
            gql(acct, 'query Q($input:PostsInput!){posts(first:1,input:$input){edges{node{id}}}}',
                {'input': {'organizationId': ACCOUNTS[acct]['org'], 'filter': {'status': ['scheduled']}}})
            ok = True
        except Exception:
            ok = False
        _API_OK[acct] = ok
    return _API_OK[acct]


def gql(acct, query, variables=None):
    # no env key: send a placeholder; a network secret saved for api.buffer.com replaces it in the proxy
    key = os.environ.get(ACCOUNTS[acct]['env']) or 'proxy-injected'
    body = json.dumps({'query': query, 'variables': variables or {}}).encode()
    req = urllib.request.Request(API, data=body, headers={
        'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            out = json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'Buffer API HTTP {e.code}: {e.read()[:500]!r}')
    if out.get('errors'):
        raise RuntimeError(f'Buffer API error: {out["errors"]}')
    return out['data']


def list_posts(acct, statuses, due_start=None, due_end=None):
    """All posts of an organisation with the given statuses (paged)."""
    q = '''query P($first:Int,$after:String,$input:PostsInput!){posts(first:$first,after:$after,input:$input){
      edges{node{id status dueAt channelId channelService text schedulingType notificationStatus error{message}}}
      pageInfo{hasNextPage endCursor}}}'''
    filt = {'status': statuses}
    if due_start or due_end:
        filt['dueAt'] = {k: v for k, v in (('start', due_start), ('end', due_end)) if v}
    inp = {'organizationId': ACCOUNTS[acct]['org'], 'filter': filt,
           'sort': [{'field': 'dueAt', 'direction': 'asc'}]}
    posts, after = [], None
    while True:
        d = gql(acct, q, {'first': 100, 'after': after, 'input': inp})['posts']
        posts += [e['node'] for e in (d.get('edges') or [])]
        if not d['pageInfo']['hasNextPage']:
            return posts
        after = d['pageInfo']['endCursor']
