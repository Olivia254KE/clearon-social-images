#!/usr/bin/env python3
"""Build posts.json from one master entry per asset, so Claude writes each message once, not once per platform.

  python3 tools/captions.py build 2026-12-19 [more dates]   # reads <work>/masters.json and <work>/plan.json
  python3 tools/captions.py show                            # print every built caption, for reading over

Claude still writes every sentence: a long text (Instagram, Facebook, LinkedIn), a short text (TikTok),
an X text, and the closing line for cards ("question"). The script only does the mechanical part the same way every time: plain
links, "link in bio", the contact line, hashtags per platform, alt text, the slot each asset goes to (CLAUDE.md §7,
from plan.py's empty slots), videos on the A/B video slots (Instagram, TikTok, YouTube Shorts, Facebook Reels; B on LinkedIn), Stories, the LinkedIn PDF and X's 4-image limit.
Any platform text can be replaced word for word with "override": {"<platform>": "<full caption>"}.

masters.json: a list of
  {"date": "2026-12-19", "letter": "a|b|c|d|e|link", "page": "importing-footwear-from-china-to-kenya",
   "long": "...", "short": "... (keep it under about 250 characters)", "x": "... (under about 200)",
   "linkedin": "... (optional, default: long)",
   "ig_long": "... (optional, default: long; narrated weeks: the text for the vertical cut)",
   "question": "closing line (cards: required): a useful next step, never a vote or a request for comments", "hashtags": ["ChinaToKenya", "Footwear"],
   "images": [{"path": "posters/...jpg", "alt": "..."}],            # carousel: every slide, in order
   "video": "posters/videos/...mp4", "title": "TikTok title (optional)",
   "yt_title": "YouTube title for A and B: the words a buyer would search for, under 100 characters",
   "youtube": true,                                                  # on B: use it for the day's one Short instead of A
   "video_wide": "posters/videos/..._wide.mp4",                      # narrated film (long_video.py): YouTube, Facebook and LinkedIn
                                                                     # get this one, Instagram and TikTok the vertical "video"
   "chapters": "0:00 Start\n0:14 ...",                               # added to the YouTube description
   "video_offset": 4300,                                             # days built ahead (docs/ready): cover time in ms
   "greeting": true,                                                 # on C: holiday greeting, first post of the day everywhere
   "long_video": true,                                               # weekly long-form: a normal Facebook video post instead of a Reel
   "pdf": "posters/docs/...pdf", "pdf_title": "...",                 # carousel: LinkedIn document
   "linkedin_slot": "a",                                             # a C/D/E carousel replaces A (default) or B on LinkedIn
   "story": {"path": "posters/stories/...jpg", "alt": "..."},        # A and B
   "x_slides": [1, 2, 6, 7]}                                         # optional, carousel slides for X
Texts carry no contact line, URL, "link in bio" or follow line: the script adds them. The follow line goes on one post
per channel per day (see add_follow_lines).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from autopilot_common import *

MASTERS = os.path.join(WORK, 'masters.json')
POSTS = os.path.join(WORK, 'posts.json')
TAGS = {'instagram': 6, 'tiktok': 4, 'youtube': 3, 'linkedin': 0, 'facebook': 0, 'x': 0}


def tags(m, ch):
    n = TAGS[ch]
    return ' '.join('#' + t.lstrip('#') for t in (m.get('hashtags') or [])[:n])


def join(*parts):
    return '\n\n'.join(p.strip() for p in parts if p and p.strip())


def page_url(m):
    if not m.get('page'):
        return None
    return SITE + m['page'].strip('/') + '/'     # plain link, no tracking tags (owner, 31 Dec 2026)


def caption(m, ch):
    over = (m.get('override') or {}).get(ch)
    if over:
        return over
    q, url, card = m.get('question', ''), page_url(m), m['letter'] in ('c', 'd', 'e')
    if ch == 'instagram':
        return join((m.get('ig_long') or m['long']) + (' Guide: link in bio.' if url else ''), CONTACT, q, tags(m, ch))
    if ch == 'tiktok':
        return join(m['short'] + (' Guide: link in bio.' if url else ''), CONTACT, q, tags(m, ch))
    if ch == 'youtube':
        # title first: the owner pastes it into YouTube's 100-character box, then the rest as the description
        return join(yt_title(m), m['long'], m.get('chapters'), url and '📖 ' + url, CONTACT, tags(m, ch))
    if ch == 'facebook':
        link_post = m['letter'] == 'link'
        return join(m['long'], None if link_post else (url and '📖 ' + url), CONTACT, q)
    if ch == 'linkedin':
        link_post = m['letter'] == 'link'
        return join(m.get('linkedin') or m['long'], None if link_post else (url and 'Guide: ' + url), CONTACT,
                    q if card else '')
    if ch == 'x':
        return '\n'.join(p for p in (m['x'], url, CONTACT_X) if p)
    raise ValueError(ch)


# Holiday greeting (owner, 23 Dec 2026): card C with "greeting": true opens the day on every platform; what it
# displaces moves to C's slot. On LinkedIn, which has no card slot, it replaces the article link that day.
GREETING_SWAP = {'instagram': {'A video': 'C', 'C': 'A video'}, 'tiktok': {'A video': 'C', 'C': 'A video'},
                 'x': {'link': 'C', 'C': 'link'}, 'facebook': {'link': 'C', 'C': 'link'}, 'linkedin': {'link': 'C'}}


def pick(slot_what, ch, by_letter, day_masters):
    """(master, kind) for a slot; kind is feed, video, story or link. None if the day has no such asset."""
    if (by_letter.get('c') or {}).get('greeting'):
        slot_what = GREETING_SWAP.get(ch, {}).get(slot_what, slot_what)
    w = slot_what.split()
    if w[0] == 'Story':
        m = by_letter.get(w[1].lower())
        return (m, 'story') if m and m.get('story') else None
    if w[0] == 'link':
        m = by_letter.get('link')
        return (m, 'link') if m else None
    letter = w[0].lower()
    if ch == 'linkedin':
        # a carousel of the day goes to LinkedIn as a PDF, in its own slot (A/B) or the one it replaces (default A, so video B keeps its slot)
        for cm in day_masters:
            if cm.get('pdf') and (cm['letter'] == letter or cm.get('linkedin_slot', 'a') == letter
                                  and cm['letter'] not in 'ab'):
                return cm, 'pdf'
    m = by_letter.get(letter)
    if not m:
        return None
    if ch == 'youtube':                         # videos only: no still to fall back on
        b = by_letter.get('b') or {}
        if b.get('video') and (b.get('long_video') or b.get('youtube')):
            m = b                               # the weekly long-form, or B when it is the better search topic
        return (m, 'video') if m.get('video') else None
    if m.get('long_video') and m.get('video') and ch in ('facebook', 'linkedin'):
        return m, 'video'                       # the weekly long-form video also replaces the still here
    return (m, 'video') if len(w) > 1 and w[1] == 'video' and m.get('video') else (m, 'feed')


def tiktok_title(text, limit=89):
    """First sentence of the short text, cut at a word boundary under TikTok's title limit."""
    line = text.strip().split('\n')[0]
    first = re.split(r'(?<=[.?!])\s', line)[0]
    if len(first) < 40:                         # "Did you know?" alone says nothing: take more of the line
        first = line
    if len(first) <= limit:
        return first
    return first[:limit].rsplit(' ', 1)[0].rstrip(',;:') + '…'


def yt_title(m):
    return m.get('yt_title') or m.get('title') or tiktok_title(m['short'])


def build_post(m, kind, ch, due):
    p = {'label': f"{int(m['date'][8:]):d} {m['letter'].upper() if m['letter'] != 'link' else 'link'}",
         'channel': ch, 'due': due}
    if m.get('page'):
        p['fact_source'] = SITE + m['page'].strip('/') + '/'
    if kind == 'story':
        p['story'] = True
        p['label'] += ' Story'
        p['images'] = [m['story']]
        if ch == 'instagram':
            p['link'] = page_url(m) if m['letter'] == 'a' else WA
        return p
    p['text'] = caption(m, ch)
    if m['letter'] in ('c', 'd', 'e'):
        p['card'] = True
    if kind == 'link':
        if ch in ('facebook', 'linkedin'):
            p['link'] = page_url(m)
        return p
    if kind == 'pdf':
        p.update(pdf=m['pdf'], pdf_title=m.get('pdf_title', ''), thumb=m['images'][0]['path'])
        p['text'] = 'Swipe through %d pages 👉 ' % len(m['images']) + p['text']
        return p
    if kind == 'video':
        if m.get('video_offset') is not None and not (m.get('video_wide') and ch in ('youtube', 'facebook', 'linkedin')):
            p['video_offset'] = m['video_offset']     # days built ahead: the cover time travels with the masters
        p['video'] = m['video_wide'] if m.get('video_wide') and ch in ('youtube', 'facebook', 'linkedin') else m['video']
        if m.get('long_video'):
            p['long_video'] = True              # on Facebook: an ordinary video post, not a Reel
    else:
        imgs = m['images']
        if ch == 'x' and len(imgs) > 4:
            idx = m.get('x_slides') or [1, 2, 3, len(imgs)]
            imgs = [imgs[i - 1] for i in idx]
        p['images'] = imgs[:10]
    if ch == 'youtube':
        p['title'] = yt_title(m)
    if ch == 'tiktok':
        p['title'] = m.get('title') or tiktok_title(m['short'])
    return p


# Follow line (owner, 23 Dec 2026): one post per channel per day asks people to follow. Wording rotates by date.
FOLLOW = ['Follow Clearon Logistics for practical tips on importing to and exporting from Kenya.',
          'Follow Clearon Logistics for clear guidance on shipping and customs clearance in Kenya.',
          'Import or export through Kenya? Follow Clearon Logistics for tips you can use on your next shipment.']
FOLLOW_X = 'Follow @ClearonKenya for import tips.'


def add_follow_lines(posts, masters):
    """Add the line just above the contact line of one post per channel and day: A first, then B, a card, the article
    link. Skipped: Stories, holiday greetings, "override" captions (word for word) and X posts it would push over 280."""
    skip = {(m['date'], m['letter']) for m in masters if m.get('greeting')}
    over = {(m['date'], m['letter'], ch) for m in masters for ch in (m.get('override') or {})}
    days, done = {}, []
    for p in posts:
        days.setdefault((p['channel'], p['due'][:10]), []).append(p)
    for (ch, d), group in sorted(days.items()):
        def letter(p):
            return p['label'].split()[1].lower()
        contact = CONTACT_X if ch == 'x' else CONTACT
        line = FOLLOW_X if ch == 'x' else FOLLOW[int(d[8:]) % len(FOLLOW)]
        if ch == 'youtube':
            line = line.replace('Follow Clearon', 'Subscribe to Clearon')
        for p in sorted(group, key=lambda p: 'abcde'.find(letter(p)) if letter(p) != 'link' else 9):
            text = p.get('text') or ''
            if (d, letter(p)) in skip or (d, letter(p), ch) in over or contact not in text:
                continue
            new = text.replace(contact, line + ('\n' if ch == 'x' else '\n\n') + contact, 1)
            if ch == 'x' and len(re.sub(r'https?://\S+', 'x' * 23, new)) > 280:
                continue
            p['text'] = new
            done.append((ch, d))
            break
    return [f'{ch} {d}' for ch, d in sorted(days) if (ch, d) not in done]


def cmd_build(dates):
    masters = load_json(MASTERS)
    if not masters:
        sys.exit(f'No masters in {MASTERS}')
    plan = load_json(os.path.join(WORK, 'plan.json'))
    if not plan:
        sys.exit('No plan.json: run plan.py first.')
    built, missing = [], []
    for e in plan['empty']:
        d = e['due'][:10]
        if d not in dates:
            continue
        day = [m for m in masters if m['date'] == d]
        by_letter = {m['letter']: m for m in day}
        got = pick(e['what'], e['channel'], by_letter, day)
        if not got:
            missing.append(f"{e['channel']} {e['due']} {e['what']}")
            continue
        built.append(build_post(got[0], got[1], e['channel'], e['due']))
    no_follow = add_follow_lines(built, masters)
    old = [p for p in (load_json(POSTS, []) or []) if p['due'][:10] not in dates]
    save_json(POSTS, old + built)
    print(f'{len(built)} posts built for {", ".join(dates)} ({len(old)} other posts kept) -> {POSTS}')
    if no_follow:
        print('No follow line on (no post had room or qualified): ' + '; '.join(no_follow))
    if missing:
        print('No asset for (left empty): ' + '; '.join(missing))


def cmd_show(_):
    for p in load_json(POSTS, []):
        print(f"--- {p['channel']} {p['due']} {p['label']}")
        print(p.get('text') or f"[story] link={p.get('link')}")


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in ('build', 'show'):
        sys.exit(__doc__)
    {'build': cmd_build, 'show': cmd_show}[sys.argv[1]](sys.argv[2:])
