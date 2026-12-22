#!/usr/bin/env python3
"""Clearon Logistics: corporate vertical video from posters or carousel slides.

Usage:
  python3 tools/make_video.py --out posters/videos/NAME.mp4 [--seed N] [--headline "TEXT"] SLIDE1.jpg [SLIDE2.jpg ...]

Slides may be 1080x1350 posters/slides or 1080x1920 Story versions; 4:5 images
are placed on a blurred, darkened 9:16 background automatically.

Prints THUMBNAIL_OFFSET_MS (pass it to Buffer as the video's thumbnailOffset)
and writes <out>_cover.jpg, a cover frame taken from the middle of the first slide.

Structure (about 1.6 s intro + 6 s per slide, adjustable with --slide-seconds, + 5 s end card, adjustable with --end-seconds):
  - Intro: deep navy, logo scales in, teal rule draws across, short tagline.
  - Slides: slow push-in on each slide.
  - Transitions: eased brand wipe (teal panel, then navy panel, angled edges)
    with a whoosh in the soundtrack.
  - End card: "Chat with us on WhatsApp", number, email, website.
  - Transitions: brand wipe, vertical wipe, split panels or push-through zoom
    (--transition; the end card always enters with the brand wipe).
  - Soundtrack: original corporate track generated here, in one of three moods
    (--mood piano, pluck, ambient or maritime: sea swell, distant ship horn, container clanks), with bass, beat, whooshes and a riser. The seed varies key,
    tempo and progression so videos do not all sound the same.

Animated looks (22 Dec 2026, after the owner found the videos too predictable). All default to "auto", which
takes the option used longest ago (history: posters/videos/styles.json), so no two videos in a row match:
  --layers DIR[,DIR]  slides split by render_kit.render_layers(): the photo drifts, the text builds up on the beat
  --intro  photo | dark | light | logo        --end  navy | paper | photo
  --transition slide | stack | doors | iris | cut | pan   (older: wipe, wipe_up, split, zoom)
  --mood   one of the nine styles in tools/music.py, "track:<file>" for a track in brand/music/, or an older mood

Needs: Pillow, numpy, playwright (chromium or /usr/bin/google-chrome), ffmpeg,
and the npm packages @fontsource/anton and @fontsource/poppins installed in
./node_modules or in the directory given by --node-modules.
"""
import argparse, base64, os, random, subprocess, sys, tempfile, wave
import json, io
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

W, H, FPS = 1080, 1920, 30
NAVY, DEEP, TEAL, BLUE = (0, 34, 68), (0, 26, 53), (0, 185, 171), (48, 121, 255)
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INTRO, SLIDE, TRANS, END = 1.6, 6.0, 0.8, 5.0
MOTION = 'still'


# ---------- helpers ----------
def ease(x):
    x = min(max(x, 0.0), 1.0)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def b64(path):
    with open(path, 'rb') as f:
        return base64.b64encode(f.read()).decode()


def find_node_modules(hint):
    for d in [hint, os.path.join(os.getcwd(), 'node_modules'), os.path.join(REPO, 'node_modules'),
              '/home/claude/posters/node_modules']:
        if d and os.path.isdir(os.path.join(d, '@fontsource', 'anton')):
            return d
    sys.exit('Fonts not found: run `npm install @fontsource/anton @fontsource/poppins` first.')


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import music

HISTORY = os.path.join(REPO, 'posters', 'videos', 'styles.json')
BACKDROP = None   # optional real photo (path) used behind 4:5 posters and on the intro/end cards


def brand_frame():
    """Clean 9:16 brand frame: deep navy vertical gradient, or a darkened real photo if --backdrop is set.
    (Replaces the old blurred copy of the poster, which looked smeared and artificial.)"""
    if BACKDROP:
        ph = Image.open(BACKDROP).convert('RGB')
        s = max(W / ph.width, H / ph.height)
        ph = ph.resize((round(ph.width * s), round(ph.height * s)), Image.LANCZOS)
        l, t = (ph.width - W) // 2, (ph.height - H) // 2
        ph = ph.crop((l, t, l + W, t + H))
        ph = ImageEnhance.Brightness(ph).enhance(0.45)
        return Image.blend(ph, Image.new('RGB', (W, H), DEEP), 0.40)
    g = np.linspace(0, 1, H)[:, None, None]
    top, bot = np.array(NAVY, float), np.array(DEEP, float)
    arr = (top * (1 - g) + bot * g) * np.ones((1, W, 1))
    return Image.fromarray(arr.astype(np.uint8))


def to_vertical(path):
    im = Image.open(path).convert('RGB')
    if im.size == (W, H):
        return im
    if abs(im.width / im.height - 9 / 16) < 0.02:
        return im.resize((W, H), Image.LANCZOS)
    bg = brand_frame()
    # the poster is placed 1:1 (no resampling when it is 1080 wide) so text stays pixel-sharp
    fg = im if im.width == W else im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    y = (H - fg.height) // 2
    bg.paste(fg, (0, y))
    d = ImageDraw.Draw(bg)
    d.rectangle((0, y - 4, W, y - 1), fill=TEAL)                    # thin teal rules frame the poster
    d.rectangle((0, y + fg.height, W, y + fg.height + 3), fill=TEAL)
    return bg


def render_cards(nm, headline, tagline='MOMBASA PORT · JKIA · CHINA · INDIA'):
    """Render intro background and end card with headless Chrome (brand fonts)."""
    from playwright.sync_api import sync_playwright
    f = lambda pkg, file: f"data:font/woff2;base64,{b64(os.path.join(nm, '@fontsource', pkg, 'files', file))}"
    logo = 'data:image/png;base64,' + b64(os.path.join(REPO, 'brand', 'logo_white.png'))
    css = f"""
    @font-face{{font-family:Anton;src:url({f('anton','anton-latin-400-normal.woff2')})}}
    @font-face{{font-family:Poppins;font-weight:500;src:url({f('poppins','poppins-latin-500-normal.woff2')})}}
    @font-face{{font-family:Poppins;font-weight:700;src:url({f('poppins','poppins-latin-700-normal.woff2')})}}
    *{{margin:0;padding:0;box-sizing:border-box}}
    body{{width:{W}px;height:{H}px;overflow:hidden;font-family:Poppins;color:#fff;
      background:radial-gradient(120% 80% at 50% 35%,#003366 0%,#002244 45%,#001a35 100%)}}
    .grid{{display:none}}
    .c{{position:absolute;left:0;right:0;text-align:center}}
    """
    intro_html = f"""<html><head><style>{css}</style></head><body><div class=grid></div>
      <div class=c style="top:1180px;font-weight:500;font-size:34px;letter-spacing:10px;color:#9fe9e2">
      CLEARING &amp; FORWARDING · KENYA</div>
      <div class=c style="top:1250px;font-family:Anton;font-size:64px;letter-spacing:2px">{headline}</div>
      </body></html>"""
    end_html = f"""<html><head><style>{css}</style></head><body><div class=grid></div>
      <img src="{logo}" style="position:absolute;left:390px;top:330px;width:300px">
      <div class=c style="top:820px;font-family:Anton;font-size:92px;line-height:1.05">CHAT WITH US<br><span style="color:#00b9ab">ON WHATSAPP</span></div>
      <div class=c style="top:1110px"><div style="display:inline-block;background:#00b9ab;color:#001a35;
        border-radius:999px;padding:26px 64px;font-weight:700;font-size:64px">+254 115007849</div></div>
      <div class=c style="top:1330px;font-weight:500;font-size:40px">info@clearonlogistics.co.ke</div>
      <div class=c style="top:1400px;font-weight:500;font-size:34px;color:#9fe9e2">clearonlogistics.co.ke</div>
      <div class=c style="top:1640px;font-weight:500;font-size:28px;letter-spacing:8px;opacity:.75">
      {tagline}</div></body></html>"""
    out = {}
    with sync_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        pg = b.new_page(viewport={'width': W, 'height': H})
        for k, html in (('intro', intro_html), ('end', end_html)):
            pg.set_content(html); pg.wait_for_timeout(300)
            fn = os.path.join(tempfile.gettempdir(), f'clearon_{k}.png')
            pg.screenshot(path=fn); out[k] = Image.open(fn).convert('RGB')
        b.close()
    return out


# ---------- visuals ----------
def push_in(img, p, amount=0.0, progress=True):
    """Hold the slide pixel-exact. A thin teal progress line runs along the bottom band
    (below 4:5 posters) so the frame still feels alive without resampling the text."""
    f = img.copy()
    if MOTION == 'zoom' and amount:
        s = 1 + amount * p
        w, h = W * s, H * s
        f = img.transform((W, H), Image.AFFINE, (1 / s, 0, (w - W) / 2 / s, 0, 1 / s, (h - H) / 2 / s), Image.BICUBIC)
    if not progress:          # first slide doubles as the video cover: keep it free of player-like UI
        return f
    d = ImageDraw.Draw(f)
    y = 1700
    d.rectangle((90, y, W - 90, y + 3), fill=(0, 60, 95))
    d.rectangle((90, y, 90 + int((W - 180) * ease(p)), y + 3), fill=TEAL)
    return f


def wipe(a, b, p):
    """Brand wipe: teal panel leads, navy panel follows; angled edges; switch at midpoint."""
    base = (a if p < 0.5 else b).copy()
    d = ImageDraw.Draw(base)
    slant, band, blue = 220, 70, 26
    panel = W + slant + 40                  # navy panel just wide enough to cover at the midpoint
    total_w = panel + band + blue
    span = W + slant + total_w              # front edge travels from x=0 (off-screen) to fully past
    lead = ease(p) * span                   # front edge x at the top; screen fully covered at p=0.5
    def para(x1, x2, color):
        d.polygon([(x1, 0), (x2, 0), (x2 - slant, H), (x1 - slant, H)], fill=color)
    para(lead - blue, lead, BLUE)                       # thin blue accent at the very front
    para(lead - blue - band, lead - blue, TEAL)         # teal band
    para(lead - total_w, lead - blue - band, DEEP)      # navy panel behind
    return base


def wipe_up(a, b, p):
    """Vertical brand wipe: blue edge, teal band and navy panel rise from the bottom."""
    base = (a if p < 0.5 else b).copy()
    d = ImageDraw.Draw(base)
    slant, band, blue = 160, 70, 26
    total_h = H + slant + 40 + band + blue
    span = H + slant + total_h
    lead = H - ease(p) * span                # front edge y on the left side, moving up
    def para(y1, y2, color):                 # y1 < y2, top edge y1
        d.polygon([(0, y1), (W, y1 - slant), (W, y2 - slant), (0, y2)], fill=color)
    para(lead, lead + blue, BLUE)
    para(lead + blue, lead + blue + band, TEAL)
    para(lead + blue + band, lead + total_h, DEEP)
    return base


def split(a, b, p):
    """Two navy panels with teal inner edges close from the sides, then open on the next slide."""
    q = ease(p * 2) if p < 0.5 else ease((1 - p) * 2)
    base = (a if p < 0.5 else b).copy()
    d = ImageDraw.Draw(base)
    half = int((W / 2 + 6) * q)
    edge = 10
    if half > 0:
        d.rectangle((0, 0, half, H), fill=DEEP)
        d.rectangle((max(0, half - edge), 0, half, H), fill=TEAL)
        d.rectangle((W - half, 0, W, H), fill=DEEP)
        d.rectangle((W - half, 0, min(W, W - half + edge), H), fill=TEAL)
    return base


def zoom_fade(a, b, p):
    """Push through navy: the outgoing slide scales up into deep navy, a teal line flashes,
    then the incoming slide settles in from slightly larger. Never shows two slides at once."""
    navy = Image.new('RGB', (W, H), DEEP)
    if p < 0.5:
        q = ease(p * 2)
        s = 1 + 0.10 * q
        w, h = int(W * s), int(H * s)
        big = a.resize((w, h), Image.BICUBIC).crop(((w - W) // 2, (h - H) // 2, (w - W) // 2 + W, (h - H) // 2 + H))
        f = Image.blend(big, navy, q)
    else:
        q = ease((p - 0.5) * 2)
        s = 1.06 - 0.06 * q
        w, h = int(W * s), int(H * s)
        big = b.resize((w, h), Image.BICUBIC).crop(((w - W) // 2, (h - H) // 2, (w - W) // 2 + W, (h - H) // 2 + H))
        f = Image.blend(navy, big, q)
    if 0.35 < p < 0.65:
        d = ImageDraw.Draw(f)
        k = 1 - abs(p - 0.5) / 0.15
        L = int(W * 0.7 * k)
        d.rectangle((W // 2 - L // 2, H // 2 - 3, W // 2 + L // 2, H // 2 + 3), fill=TEAL)
    return f



# ---------- newer transitions: the old and new slide never sit on top of each other ----------
def slide_push(a, b, p):
    """The next slide pushes the old one up and out."""
    y = int(ease(p) * (H + 24)); f = Image.new('RGB', (W, H), DEEP)
    f.paste(a, (0, -y)); f.paste(b, (0, H + 24 - y)); return f


def stack(a, b, p):
    """The old slide steps back and dims while the next one slides over it from the right, like a dealt card."""
    q = ease(p); s = 1 - 0.10 * q
    small = ImageEnhance.Brightness(a.resize((int(W * s), int(H * s)), Image.BILINEAR)).enhance(1 - 0.6 * q)
    f = Image.new('RGB', (W, H), DEEP); f.paste(small, ((W - small.width) // 2, (H - small.height) // 2))
    x = int(W * (1 - q))
    if x < W:
        ImageDraw.Draw(f).rectangle((x - 10, 0, x, H), fill=DEEP); f.paste(b, (x, 0))
    return f


_door = None


def doors(a, b, p):
    """Two container doors swing shut across the frame, then open on the next slide."""
    global _door
    if _door is None:
        x = np.arange(W); rib = (x % 90) / 90.0
        shade = 1 + 0.16 * np.where(rib < .12, rib / .12, np.where(rib < .5, 1, np.where(rib < .62, 1 - (rib - .5) / .06, -1)))
        arr = (np.array((10, 58, 104), float)[None, None] * shade[None, :, None]) * np.ones((H, 1, 1))
        _door = Image.fromarray(arr.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(_door)
        for cx in (150, 400, W - 400, W - 150):                    # locking bars, keepers and handles
            d.rectangle((cx - 9, 0, cx + 9, H), fill=(196, 208, 220)); d.rectangle((cx + 4, 0, cx + 9, H), fill=(140, 156, 174))
            for cy in (170, 640, 1280, 1750): d.rectangle((cx - 26, cy - 22, cx + 26, cy + 22), fill=(120, 138, 158))
        for cx, sx in ((400, -1), (W - 400, 1)): d.rectangle((min(cx, cx + 150 * sx), 1010, max(cx, cx + 150 * sx), 1036), fill=(214, 224, 234))
        d.rectangle((W // 2 - 5, 0, W // 2 + 5, H), fill=DEEP)
    q = ease(min(1, p / 0.42)) if p < 0.5 else ease(min(1, (1 - p) / 0.42))
    f = (a if p < 0.5 else b).copy(); w = int(W / 2 * q)
    if w > 0:
        L = _door.crop((0, 0, W // 2, H)).resize((w, H), Image.BILINEAR); R = _door.crop((W // 2, 0, W, H)).resize((w, H), Image.BILINEAR)
        k = 0.55 + 0.45 * q
        f.paste(ImageEnhance.Brightness(L).enhance(k), (0, 0)); f.paste(ImageEnhance.Brightness(R).enhance(k), (W - w, 0))
    return f


def iris(a, b, p):
    """The next slide opens from a circle with a navy ring."""
    R = int(ease(p) * 1130); f = a.copy(); m = Image.new('L', (W // 2, H // 2), 0)
    if R > 0:
        ImageDraw.Draw(f).ellipse((W // 2 - R - 46, H // 2 - R - 46, W // 2 + R + 46, H // 2 + R + 46), fill=DEEP)
        ImageDraw.Draw(m).ellipse((W // 4 - R // 2, H // 4 - R // 2, W // 4 + R // 2, H // 4 + R // 2), fill=255)
        f.paste(b, (0, 0), m.resize((W, H), Image.BILINEAR))
    return f


def pan(a, b, p):
    """The camera moves sideways to the next slide."""
    x = int(ease(p) * (W + 24)); f = Image.new('RGB', (W, H), DEEP)
    f.paste(a, (-x, 0)); f.paste(b, (W + 24 - x, 0)); return f


def cut(a, b, p):
    """A straight cut on the beat; the next slide lands slightly large and settles."""
    if p < .5: return a.copy()
    z = 1 + .05 * (1 - ease(min(1, (p - .5) * 2)))
    return b.copy() if z < 1.001 else b.transform((W, H), Image.AFFINE, (1 / z, 0, W * (1 - 1 / z) / 2, 0, 1 / z, H * (1 - 1 / z) / 2), Image.BICUBIC)


TRANSITIONS = {'wipe': wipe, 'wipe_up': wipe_up, 'split': split, 'zoom': zoom_fade, 'slide': slide_push, 'stack': stack,
               'doors': doors, 'iris': iris, 'cut': cut, 'pan': pan}
NEW_TRANSITIONS = ['slide', 'stack', 'doors', 'iris', 'cut', 'pan']     # what auto and mix choose from (the panel wipes ran every day until 22 Dec 2026)


class Layers:
    """A page from render_kit.render_layers(): moving photo below, sharp overlays that appear step by step on top."""
    def __init__(self, d, beat=.5, first=.25, zoom=.06, seed=0, build=3.2):
        j = json.load(open(os.path.join(d, 'layers.json'))); self.box = j['photo']
        w, h = j['size']
        if (w, h) != (W, H): sys.exit(f'{d}: layers must be {W}x{H} (use the Story layout)')
        self.st = []
        for k in range(j['states']):
            z = np.load(os.path.join(d, f'state_{k}.npz')); self.st.append((z['rgb'].astype(np.float32), z['hole'].astype(np.float32) / 255 if 'hole' in z else None))
        if self.box:
            self.photo = Image.open(os.path.join(d, 'photo.png')).convert('RGB'); pw, ph = self.photo.size
            if min(pw / self.box[2], ph / self.box[3]) < .995:
                sys.exit(f'BLURRY PHOTO in {d}: it is {pw}x{ph} but fills {self.box[2]}x{self.box[3]}. Use a larger original, a different crop or a smaller photo area.')
        step = beat if beat >= .42 else beat * 2
        n = len(self.st) - 1
        if n * step > build: step = build / n                      # everything is on screen early enough to read
        self.times = [first + k * step for k in range(n)]; self.zoom = zoom; self.dir = 1 if seed % 2 else -1; self.wipe = seed % 3 == 0
        self.bb = []
        for k in range(n):                                         # where each step changes the picture
            df = np.abs(self.st[k + 1][0] - self.st[k][0]).max(2) > 3
            if self.st[k][1] is not None: df |= np.abs(self.st[k + 1][1] - self.st[k][1]) > .02
            ys, xs = np.where(df.any(1))[0], np.where(df.any(0))[0]
            self.bb.append((xs[0], xs[-1] + 1, ys[0], ys[-1] + 1) if len(xs) else None)

    def frame(self, t, dur):
        k = sum(1 for x in self.times if x <= t); rgb, hole = self.st[k]
        if k and t - self.times[k - 1] < .36 and self.bb[k - 1]:
            q = ease((t - self.times[k - 1]) / .36); x0, x1, y0, y1 = self.bb[k - 1]
            if self.wipe:
                g = np.clip((q * (x1 - x0 + 160) - np.arange(x1 - x0)) / 160, 0, 1)[None, :, None].astype(np.float32)
            else: g = np.float32(q)
            sl = (slice(y0, y1), slice(x0, x1)); a, b = self.st[k - 1], self.st[k]; rgb = rgb.copy()
            rgb[sl] = a[0][sl] * (1 - g) + b[0][sl] * g
            if hole is not None:
                hole = hole.copy(); g2 = g[..., 0] if self.wipe else g; hole[sl] = a[1][sl] * (1 - g2) + b[1][sl] * g2
        if self.box:
            bx, by, bw, bh = self.box; pw, ph = self.photo.size; s0 = min(pw / bw, ph / bh)
            # the camera glides across the spare part of the photo and zooms only as far as real pixels allow: an enlarged
            # photo looks blurry, and the platforms' compression makes it worse
            p = t / dur; p = p if self.dir > 0 else 1 - p
            s = max(1.0, s0 * (1 - self.zoom * p)) if s0 >= 1 else s0
            gx, gy = pw - bw * s, ph - bh * s; c = .5 + (p - .5) * min(1, 260 / max(1, gx, gy)); ox, oy = gx * c, gy * c
            y0, y1 = max(0, by), min(H, by + bh); x0, x1 = max(0, bx), min(W, bx + bw)
            im = self.photo.transform((x1 - x0, y1 - y0), Image.AFFINE, (s, 0, ox + (x0 - bx) * s, 0, s, oy + (y0 - by) * s), Image.BICUBIC)
            rgb = rgb.copy() if rgb is self.st[k][0] else rgb
            rgb[y0:y1, x0:x1] += np.asarray(im, np.float32) * hole[y0:y1, x0:x1, None]
        return Image.fromarray(rgb.clip(0, 255).astype(np.uint8))


def _card_css():
    return ('.logo{left:50%!important;margin-left:-105px;top:300px!important;width:210px!important}.footer{display:none!important}'
            '.c{position:absolute;left:56px;right:56px;text-align:center}.gh{opacity:.58}.w{position:relative;display:inline-block;margin:0 .13em}.w span{position:absolute;left:0;top:0}')


def intro_layers(kind, headline, photo, out):
    """Opening card. The headline is readable from the very first frame; its words then light up on the beat."""
    import render_kit as rk
    size = 150 if max(map(len, headline.split())) <= 10 and len(headline) <= 30 else 122
    words = headline.split(); light = kind == 'light'
    if kind == 'photo':
        body = (f'<img class="kb" src="{photo}" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:cover">'
                '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,26,53,.97) 0,rgba(0,26,53,.93) 24%,rgba(0,26,53,.12) 42%,rgba(0,26,53,.12) 48%,rgba(0,26,53,.62) 62%,#001a35 92%)"></div>'
                f'<div class="c" style="bottom:270px"><div class="h" style="font-size:{size}px;line-height:1.06;text-wrap:balance">{headline}</div>'
                '<div class="b1" style="margin-top:44px;font-size:36px;font-weight:600;letter-spacing:4px;color:#fff">CLEARING &amp; FORWARDING, KENYA</div></div>')
        return rk.render_layers(rk.page(body, _card_css(), W, H), out)
    fg, hi = ('#002244', '#1f5fd6') if light else ('#ffffff', '#5fe3d8')
    ws = ''.join(f'<span class="w" style="color:{fg}"><i class="gh" style="font-style:normal">{w}</i><span class="b{i + 1}" style="color:{hi if i == len(words) - 1 else fg}">{w}</span></span>' for i, w in enumerate(words))
    body = (f'<div class="c h" style="top:690px;font-size:{size + 16}px;line-height:1.1">{ws}</div>'
            f'<div class="c b{len(words)}" style="top:1560px;font-size:36px;font-weight:600;letter-spacing:4px;color:{fg}">CLEARING &amp; FORWARDING, KENYA</div>')
    bg = 'body{background:#f5f1ea}' if light else 'body{background:radial-gradient(120% 80% at 50% 40%,#003a70,#002244 50%,#001a35)}'
    return rk.render_layers(rk.page(body, _card_css() + bg, W, H, logo='color' if light else 'white'), out)


def end_layers(kind, ask, photo, out):
    import render_kit as rk
    light = kind == 'paper'; fg = '#002244' if light else '#fff'; acc = '#1f5fd6' if light else '#5fe3d8'
    pill = 'background:#002244;color:#fff' if light else 'background:#fff;color:#002244'
    bg = (f'<img class="kb" src="{photo}" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:cover"><div style="position:absolute;inset:0;background:rgba(0,26,53,.84)"></div>' if kind == 'photo' else '')
    body = (f'{bg}<div class="c h" style="top:640px;font-size:118px;color:{fg}">Chat with us<br><span style="color:{acc}">on WhatsApp</span></div>'
            f'<div class="c b1" style="top:960px"><div style="display:inline-flex;align-items:center;gap:24px;{pill};border-radius:24px;padding:28px 52px;font-weight:700;font-size:62px;white-space:nowrap">{rk.icon("message-circle", 66, "#fff" if light else "#1f5fd6", 2.4)}+254 115007849</div></div>'
            f'<div class="c b2" style="top:1160px;font-size:40px;font-weight:600;line-height:1.35;text-wrap:balance;color:{fg}">{ask}</div>'
            f'<div class="c b3" style="top:1420px;font-size:34px;font-weight:500;line-height:1.6;color:{fg}">info@clearonlogistics.co.ke<br>clearonlogistics.co.ke</div>')
    css = _card_css() + ('body{background:#f5f1ea}' if light else 'body{background:radial-gradient(120% 80% at 50% 35%,#003366,#002244 45%,#001a35)}')
    return rk.render_layers(rk.page(body, css, W, H, logo='color' if light else 'white'), out)


def history(out):
    """Earlier videos, oldest first (this file itself is left out, so a re-render keeps its look)."""
    try: hist = json.load(open(HISTORY))
    except (OSError, ValueError): hist = []
    return [h for h in hist if h['file'] != os.path.basename(out)]


def freshest(options, hist, key, seed, avoid=()):
    """The option used longest ago; never-used ones first, in an order that depends on the seed."""
    opts = [o for o in options if o not in avoid] or list(options); random.Random(seed).shuffle(opts)
    last = {}
    for i, h in enumerate(hist):
        for v in (h.get(key) if isinstance(h.get(key), list) else [h.get(key)]): last[v] = i
    return min(opts, key=lambda o: last.get(o, -1))


def intro_frame(bg, logo, t):
    f = bg.copy()
    p = ease(t / 0.8)
    s = 0.82 + 0.18 * p
    lw = int(360 * s); lh = int(logo.height * lw / logo.width)
    lg = logo.resize((lw, lh), Image.LANCZOS)
    # no fade from black: the very first frame already shows the logo and headline,
    # so the video never looks blank before it plays
    alpha = lg.split()[3].point(lambda v: int(v * (0.7 + 0.3 * min(1, t / 0.5))))
    f.paste(lg, ((W - lw) // 2, 760 - lh // 2), alpha)
    d = ImageDraw.Draw(f)
    q = 0.35 + 0.65 * ease(t / 0.8)
    half = int(300 * q)
    d.rectangle((W // 2 - half, 1110, W // 2 + half, 1116), fill=TEAL)
    return f


def end_frame(card, t):
    q = ease(t / 0.7)
    f = Image.new('RGB', (W, H), DEEP)
    f.paste(card, (0, int(80 * (1 - q))))
    return Image.blend(Image.new('RGB', (W, H), DEEP), f, min(1, t / 0.5))


# ---------- audio ----------
def soundtrack(total, trans_times, seed, mood='piano'):
    rnd = random.Random(seed)
    sr = 44100
    n = int(total * sr) + sr
    out = np.zeros(n)
    bpm = rnd.choice([104, 108, 112, 116])
    beat = 60 / bpm
    root = rnd.choice([60, 62, 57, 65])            # C, D, A, F
    progs = [[0, 7, 9, 5], [0, 5, 9, 7], [9, 5, 0, 7], [0, 9, 5, 7]]
    prog = rnd.choice(progs)
    minor_deg = {9, 4, 2}
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)

    def add(sig, start):
        s = int(start * sr)
        if s >= n: return
        e = min(n, s + len(sig)); out[s:e] += sig[:e - s]

    def piano(f, dur, vol):
        t = np.arange(int(dur * sr)) / sr
        env = np.exp(-t * 3.2) * np.minimum(1, t / 0.005)
        return vol * env * (np.sin(2 * np.pi * f * t) + 0.45 * np.sin(4 * np.pi * f * t) * np.exp(-t * 4)
                            + 0.18 * np.sin(6 * np.pi * f * t) * np.exp(-t * 6))

    def pad(fs, dur, vol):
        t = np.arange(int(dur * sr)) / sr
        env = np.minimum(1, t / 0.4) * np.minimum(1, (dur - t) / 0.4)
        sig = sum(np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.003 * t) for f in fs)
        return vol * env * sig / len(fs)

    def pluck(f, dur, vol):
        t = np.arange(int(dur * sr)) / sr
        env = np.exp(-t * 9) * np.minimum(1, t / 0.003)
        saw = 2 * ((f * t) % 1) - 1
        return vol * env * (0.6 * saw + 0.4 * np.sin(2 * np.pi * f * t))

    bar = 4 * beat
    nbars = int(total / bar) + 1
    for i in range(nbars):
        deg = prog[i % 4]
        r = root + deg - (12 if deg >= 7 else 0)
        third = 3 if deg in minor_deg else 4
        chord = [r, r + third, r + 7]
        t0 = i * bar
        add(pad([hz(m) for m in chord], bar + 0.2, 0.05), t0)
        add(piano(hz(r - 24), bar, 0.16), t0)                      # bass
        if mood == 'pluck':                                         # bright 16th-note plucks
            arp = [chord[0], chord[2], chord[1] + 12, chord[2], chord[0] + 12, chord[2], chord[1] + 12, chord[2]] * 2
            for k, m in enumerate(arp):
                add(pluck(hz(m + 12), 0.35, 0.05), t0 + k * beat / 4)
        elif mood == 'maritime':                                    # open, steady, ocean-going feel
            add(pad([hz(m + 12) for m in chord], bar + 0.4, 0.045), t0)
            for k, m in enumerate([chord[0], chord[2], chord[1] + 12, chord[2]]):
                add(piano(hz(m + 12), 1.4, 0.055), t0 + k * beat)
        elif mood == 'ambient':                                     # slow, wide pad with a soft pulse
            add(pad([hz(m + 12) for m in chord], bar + 0.4, 0.05), t0)
            for k in range(4):
                add(piano(hz(chord[k % 3] + 12), 1.6, 0.04), t0 + k * beat)
        else:                                                       # piano 8th-note arpeggio
            arp = [chord[0], chord[1], chord[2], chord[1] + 12, chord[2], chord[1], chord[0] + 12, chord[2]]
            for k, m in enumerate(arp):
                add(piano(hz(m + 12), 0.9, 0.07), t0 + k * beat / 2)
    nbeats = int(total / beat) + 1
    for k in range(nbeats):
        t0 = k * beat
        if t0 < 0.6: continue                                       # let the intro breathe
        if mood in ('ambient', 'maritime') and k % 2: continue      # lighter rhythm
        tt = np.arange(int(0.3 * sr)) / sr
        if k % 2 == 0:                                              # kick on 1 and 3
            add(0.45 * np.sin(2 * np.pi * (48 + 90 * np.exp(-tt * 28)) * tt) * np.exp(-tt * 9), t0)
        else:                                                       # clap on 2 and 4
            nz = np.random.RandomState(k).randn(int(0.12 * sr))
            env = np.exp(-np.arange(len(nz)) / sr * 30)
            add(0.10 * np.convolve(nz, [1, -1], 'same') * env, t0)
        hh = np.random.RandomState(k + 999).randn(int(0.04 * sr))  # off-beat hat
        add(0.025 * np.diff(hh, prepend=0) * np.exp(-np.arange(len(hh)) / sr * 90), t0 + beat / 2)
    if mood == 'maritime':                                          # shipping sound design
        L = int(total * sr)                                         # sea bed: slow swelling waves
        nz = np.random.RandomState(seed % 9973).randn(L)
        sea = np.convolve(nz, np.ones(60) / 60, 'same')
        tt = np.arange(L) / sr
        swell = 0.55 + 0.45 * np.sin(2 * np.pi * tt / 5.5) ** 2
        add(0.20 * sea * swell, 0.0)
        H_ = int(2.2 * sr); th = np.arange(H_) / sr                 # distant ship horn on the intro
        henv = np.minimum(1, th / 0.25) * np.minimum(1, (2.2 - th) / 0.6)
        horn = sum(np.sin(2 * np.pi * f * th * (1 + 0.003 * np.sin(2 * np.pi * 5 * th))) * w
                   for f, w in ((73.4, 1.0), (110.0, 0.7), (146.8, 0.35), (220.0, 0.15)))
        add(0.16 * henv * horn, 0.15)
        for tt0 in trans_times[1:-1]:                                # container clank on cuts
            C = int(0.5 * sr); tc = np.arange(C) / sr
            clank = sum(np.sin(2 * np.pi * f * tc) * np.exp(-tc * d) for f, d in
                        ((523, 9), (811, 12), (1247, 16), (1873, 22), (2610, 30)))
            add(0.05 * clank, tt0 - 0.02)
    for tt0 in trans_times:                                         # whoosh on each wipe
        L = int(0.7 * sr); x = np.arange(L) / L
        nz = np.random.RandomState(int(tt0 * 100)).randn(L)
        sm = np.convolve(nz, np.ones(25) / 25, 'same')
        add(0.22 * sm * np.sin(np.pi * x) ** 2, tt0 - 0.2)
    L = int(1.1 * sr); x = np.arange(L) / L                         # intro riser
    add(0.12 * np.convolve(np.random.RandomState(7).randn(L), np.ones(15) / 15, 'same') * x ** 2, 0.0)
    fade = np.ones(n); fo = int(1.6 * sr); end = int(total * sr)
    fade[end - fo:end] = np.linspace(1, 0, fo); fade[end:] = 0
    fade[:int(0.05 * sr)] = np.linspace(0, 1, int(0.05 * sr))
    out *= fade
    out = np.tanh(out * 1.4) / np.tanh(1.4)
    out /= max(1e-9, np.max(np.abs(out))) / 0.74   # about -2.6 dBFS sample peak: headroom so AAC never overshoots 0 dBTP
    return out[:end], sr


# ---------- main ----------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('slides', nargs='+')
    ap.add_argument('--out', required=True)
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--headline', default='IMPORT SMARTER')
    ap.add_argument('--node-modules', default=None)
    ap.add_argument('--transition', default='auto', choices=['auto', 'mix'] + list(TRANSITIONS),
                    help='auto: a different one at each cut, least recently used first; mix: vary style at each cut')
    ap.add_argument('--mood', default='auto', help='auto (style used longest ago), a style from tools/music.py, track:<file in brand/music>, '
                         'or an older mood: piano, pluck, ambient, maritime')
    ap.add_argument('--intro', default='auto', choices=['auto', 'photo', 'dark', 'light', 'logo'])
    ap.add_argument('--end', default='auto', choices=['auto', 'navy', 'paper', 'photo', 'classic'])
    ap.add_argument('--ask', default='Send us your invoice and packing list', help='one line on the end card: what to send')
    ap.add_argument('--hook-photo', default=None, help='photo for the photo intro/end card: name in brand/backgrounds, optionally name:x0,y0,x1,y1')
    ap.add_argument('--layers', default=None, help='comma-separated render_layers folders, one per slide (use "-" for a still slide)')
    ap.add_argument('--slide-seconds', type=float, default=None,
                    help='seconds each slide stays on screen (default 6.0; use 7-8 for text-heavy posters)')
    ap.add_argument('--end-seconds', type=float, default=None,
                    help='seconds the WhatsApp end card holds (default 5.0, long enough to note the number)')
    ap.add_argument('--backdrop', default=None,
                    help='optional real photo (e.g. brand/backgrounds/x.jpg) shown darkened behind 4:5 posters')
    ap.add_argument('--tagline', default='MOMBASA PORT · JKIA · CHINA · INDIA',
                    help='end-card bottom line (default unchanged)')
    ap.add_argument('--motion', default='still', choices=['still', 'zoom'],
                    help='still (default): slides held pixel-sharp; zoom: slow bicubic push-in')
    a = ap.parse_args()
    global SLIDE, END, BACKDROP, MOTION
    BACKDROP, MOTION = a.backdrop, a.motion
    if a.slide_seconds: SLIDE = a.slide_seconds
    if a.end_seconds: END = a.end_seconds

    nm = find_node_modules(a.node_modules)
    os.environ['CLEARON_NODE_MODULES'] = os.path.abspath(nm)
    hist = history(a.out); tracks = os.path.join(REPO, 'brand', 'music')
    own = ['track:' + f for f in sorted(os.listdir(tracks)) if f.lower().endswith(('.mp3', '.wav', '.m4a', '.ogg'))] if os.path.isdir(tracks) else []
    known = list(music.STYLES) + ['piano', 'pluck', 'ambient', 'maritime']
    # at least every second video has a Kenyan sound: after one that doesn't, pick from the Kenyan styles (owner's tracks count too)
    local = music.LOCAL + own
    pool = local if not hist or hist[-1]['mood'] not in local else [m for m in list(music.STYLES) if m not in local]
    mood = a.mood if a.mood != 'auto' else freshest(pool, hist, 'mood', a.seed)
    if mood not in known and not os.path.exists(os.path.join(tracks, mood.split(':', 1)[-1])): sys.exit(f'Unknown --mood {mood}')
    photo = None
    if a.hook_photo:
        name, _, bx = a.hook_photo.partition(':'); ph = Image.open(os.path.join(REPO, 'brand', 'backgrounds', name + '.jpg')).convert('RGB')
        if bx: ph = ph.crop(tuple(map(int, bx.split(','))))
        w = min(ph.width, ph.height * W / H + 200); l = (ph.width - w) / 2; ph = ph.crop((round(l), 0, round(l + w), ph.height))   # 200px spare for the camera move
        if ph.width < W: sys.exit(f'BLURRY --hook-photo: {ph.width}px wide at 9:16, needs {W}. Use a larger original (brand/backgrounds/*_tall.jpg).')
        buf = io.BytesIO(); ph.save(buf, 'JPEG', quality=95); photo = 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()
    nophoto = () if photo else ('photo',)
    intro = a.intro if a.intro != 'auto' else freshest(['photo', 'dark', 'light'], hist, 'intro', a.seed, nophoto)
    endk = a.end if a.end != 'auto' else freshest(['navy', 'paper', 'photo'], hist, 'end', a.seed + 1, nophoto)
    if 'photo' in (intro, endk) and not photo: sys.exit('--intro/--end photo needs --hook-photo')
    global INTRO
    if intro != 'logo': INTRO = 2.0
    cards = render_cards(nm, a.headline.upper(), a.tagline.upper()) if intro == 'logo' or endk == 'classic' else {}
    logo = Image.open(os.path.join(REPO, 'brand', 'logo_white.png')).convert('RGBA')
    slides = [to_vertical(s) for s in a.slides]
    lays = (a.layers.split(',') if a.layers else []) + ['-'] * len(slides)

    # timeline: intro, [slide, wipe] ..., end; wipes overlap segment boundaries
    segs = [('intro', INTRO)] + [('slide', SLIDE)] * len(slides) + [('end', END)]
    total = sum(d for _, d in segs)
    bounds, t = [], 0.0
    for _, d in segs:
        bounds.append(t); t += d
    trans_times = bounds[1:]
    nframes = int(total * FPS)

    tmp = tempfile.mkdtemp()
    wav = os.path.join(tmp, 'a.wav')
    rnd = random.Random(a.seed)
    names = NEW_TRANSITIONS
    if a.transition in ('auto', 'mix'):
        styles = []; h2 = list(hist)
        for k in range(len(trans_times)):                          # a different one at every cut, freshest first
            styles.append(freshest(names, h2, 'transitions', a.seed + k, styles[-1:])); h2.append({'transitions': [styles[-1]]})
    else:
        styles = [a.transition] * len(trans_times)
    print(f'STYLE intro={intro} transitions={",".join(styles)} end={endk} mood={mood}')
    beat = .5
    if mood in music.STYLES:
        audio, bpm = music.compose(mood, a.seed, INTRO, SLIDE * len(slides), END, trans_times, styles); sr = music.SR; beat = 60 / bpm
        print(f'MUSIC {mood} {bpm:.0f} bpm: {music.STYLES[mood][2]}')
    elif mood.startswith('track:'):
        raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-stream_loop', '-1', '-i', os.path.join(tracks, mood[6:]), '-t', str(total), '-ac', '2',
                              '-ar', '44100', '-af', f'loudnorm=I=-16:TP=-2.5,afade=t=out:st={total - 1.5}:d=1.5', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
        audio, sr = np.frombuffer(raw, np.float32).reshape(-1, 2), 44100
    else:
        audio, sr = soundtrack(total, trans_times, a.seed, mood)
    if audio.ndim == 1: audio = np.stack([audio, audio], 1)
    st = (audio * 32767).astype(np.int16)
    with wave.open(wav, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(st.tobytes())

    ilay = None if intro == 'logo' else Layers(intro_layers(intro, a.headline, photo, os.path.join(tmp, 'intro')), min(beat, .42), .04, .10, 1, 1.1)
    elay = None if endk == 'classic' else Layers(end_layers(endk, a.ask, photo, os.path.join(tmp, 'end')), beat, .45, .05, a.seed)
    slay = [Layers(d, beat, .45, .05, a.seed + k, max(.6, min(3.2, SLIDE - 3.4))) if d != '-' else None for k, d in enumerate(lays[:len(slides)])]

    def seg_frame(i, local):
        kind = segs[i][0]
        if kind == 'intro': return ilay.frame(local, INTRO) if ilay else intro_frame(cards['intro'], logo, local)
        if kind == 'end': return elay.frame(local, END) if elay else end_frame(cards['end'], local)
        if slay[i - 1]: return slay[i - 1].frame(local, SLIDE)
        return push_in(slides[i - 1], local / SLIDE, 0.03 if MOTION == 'zoom' else 0.0, progress=i > 1)

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    cap = 15e6 if total <= 40 else 60e6                              # long videos get room, or they would turn blurry
    rate = int(min(12e6 if total <= 40 else 6e6, .9 * cap * 8 / total - 256e3))   # one export: compressing twice costs sharpness
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                           '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                           '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '13', '-maxrate', str(rate), '-bufsize', str(2 * rate), '-profile:v', 'high', *(['-tune', 'stillimage'] if not any(slay) else []),
                           '-g', '60', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '256k', '-af', 'lowpass=f=15000', '-shortest', '-movflags', '+faststart', a.out],
                          stdin=subprocess.PIPE)
    half = TRANS / 2
    for fi in range(nframes):
        t = fi / FPS
        i = max(k for k, b in enumerate(bounds) if b <= t)
        local = t - bounds[i]
        frame = seg_frame(i, local)
        # wipe around each boundary
        for k, bt in enumerate(trans_times, start=1):
            if bt - half <= t < bt + half:
                p = (t - (bt - half)) / TRANS
                prev_f = seg_frame(k - 1, min(t - bounds[k - 1], segs[k - 1][1] - 1e-3))
                next_f = seg_frame(k, max(0.0, t - bt))
                frame = TRANSITIONS[styles[k - 1]](prev_f, next_f, p)
        ff.stdin.write(frame.tobytes())
    ff.stdin.close(); ff.wait()
    if os.path.getsize(a.out) > cap: sys.exit(f'Video over {cap / 1e6:.0f} MB: use fewer or shorter slides')
    # cover / thumbnail: the middle of the first slide (the poster itself, fully visible)
    thumb_ms = int((INTRO + SLIDE / 2) * 1000)
    cover = os.path.splitext(a.out)[0] + '_cover.jpg'
    seg_frame(1, SLIDE / 2).save(cover, 'JPEG', quality=95)
    if os.path.dirname(os.path.abspath(a.out)) == os.path.dirname(HISTORY):
        json.dump((hist + [{'file': os.path.basename(a.out), 'mood': mood, 'intro': intro, 'end': endk, 'transitions': styles}])[-60:],
                  open(HISTORY, 'w'), indent=0)
    print(a.out, f'{total:.1f}s')
    print(f'THUMBNAIL_OFFSET_MS={thumb_ms}')
    print(f'COVER_JPG={cover}')


if __name__ == '__main__':
    main()
