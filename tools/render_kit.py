"""Shared render helpers for Clearon posters (fonts, logo, footer, photo data URIs, Playwright render + qa_dom check).
Usage: from render_kit import *; render(page(body_html, css), out_path[, w, h]).
Needs: npm i @fontsource/anton @fontsource/poppins lucide-static (set CLEARON_NODE_MODULES to that node_modules)."""
import base64, io, os, sys, json
from PIL import Image
from playwright.sync_api import sync_playwright

REPO = os.environ.get('CLEARON_REPO', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NM = os.environ.get('CLEARON_NODE_MODULES', os.path.join(REPO, '..', 'node_modules'))

def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, 'rb').read()).decode()

def photo(name, width=1600):
    im = Image.open(f'{REPO}/brand/backgrounds/{name}.jpg').convert('RGB')
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=92)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

def icon(name, size=40, color='#00b9ab', stroke=2):
    svg = open(f'{NM}/lucide-static/icons/{name}.svg').read()
    svg = svg.replace('width="24"', f'width="{size}"').replace('height="24"', f'height="{size}"')
    svg = svg.replace('stroke="currentColor"', f'stroke="{color}"').replace('stroke-width="2"', f'stroke-width="{stroke}"')
    return svg

FONTS = f"""
@font-face{{font-family:Anton;src:url({b64(NM+'/@fontsource/anton/files/anton-latin-400-normal.woff2','font/woff2')})}}
""" + "".join(
    f"@font-face{{font-family:Poppins;font-weight:{w};src:url({b64(NM+f'/@fontsource/poppins/files/poppins-latin-{w}-normal.woff2','font/woff2')})}}"
    for w in (400, 500, 600, 700))

LOGO_W = b64(f'{REPO}/brand/logo_white.png', 'image/png')
LOGO_C = b64(f'{REPO}/brand/logo_color.png', 'image/png')

BASE = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:%(w)dpx;height:%(h)dpx;overflow:hidden}
body{font-family:Poppins;color:#fff;background:#002244;position:relative}
.logo{position:absolute;top:44px;left:56px;width:120px;z-index:20}
.h{font-family:Anton;text-transform:uppercase;line-height:1.04;letter-spacing:.5px}
.teal{color:#00b9ab}.blue{color:#3079ff}
.pill{position:absolute;top:58px;right:56px;z-index:20;background:#00b9ab;color:#002244;font-weight:700;font-size:20px;letter-spacing:2px;padding:8px 20px;border-radius:30px;text-transform:uppercase}
.pill.w{background:#fff;color:#002244}
.footer{position:absolute;left:0;right:0;bottom:0;height:92px;background:#001a35;border-top:3px solid #00b9ab;display:flex;align-items:center;justify-content:center;gap:56px;z-index:30;font-size:26px;font-weight:600}
.footer span{display:flex;align-items:center;gap:12px}
.footer small{font-size:17px;font-weight:500;opacity:.8}
.wa{display:inline-flex;align-items:center;justify-content:center;gap:14px;background:#3079ff;color:#fff;font-weight:700;font-size:30px;border-radius:14px;padding:22px 34px}
.bg{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover}
"""

def footer():
    return (f'<div class="footer"><span>{icon("message-circle",30,"#00b9ab")}+254 115007849 <small>WhatsApp</small></span>'
            f'<span>{icon("mail",30,"#00b9ab")}info@clearonlogistics.co.ke</span></div>')

def page(body, css='', w=1080, h=1350, logo='white'):
    lg = LOGO_W if logo == 'white' else LOGO_C
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}{BASE % {'w': w, 'h': h}}{css}</style></head>
<body><img class="logo" src="{lg}">{body}{footer()}</body></html>"""

_pw = None
def render(html, out, w=1080, h=1350, check=True):
    global _pw
    if _pw is None:
        p = sync_playwright().start(); _pw = (p, p.chromium.launch())
    br = _pw[1]
    pg = br.new_page(viewport={'width': w, 'height': h}, device_scale_factor=1)
    pg.set_content(html); pg.wait_for_timeout(300)
    pg.evaluate("document.fonts.ready")
    issues = pg.evaluate(open(f'{REPO}/tools/qa_dom.js').read()) if check else []
    if check: issues = issues + scrim_edges(pg)
    png = pg.screenshot(type='png'); pg.close()
    im = Image.open(io.BytesIO(png)).convert('RGB')
    im.save(out, 'JPEG', quality=93, optimize=False, progressive=False)
    print(os.path.basename(out), 'ISSUES:' if issues else 'OK', issues if issues else '')
    return issues

def scrim_top(height=380, dark=.86):
    """Shade behind the logo on a photo: a full-width fade from the top. Never a dark patch in the corner:
    on open sky a corner patch looks like a smudge, and its box edge can show as a straight line."""
    return (f'<div style="position:absolute;top:0;left:0;right:0;height:{height}px;background:linear-gradient(180deg,'
            f'rgba(0,26,53,{dark}) 0,rgba(0,26,53,{dark * .72:.2f}) 38%,rgba(0,26,53,0) 100%)"></div>')

def photo_crop(name, box):
    im = Image.open(f'{REPO}/brand/backgrounds/{name}.jpg').convert('RGB').crop(box)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=93)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


# ---------- layers for animated videos ----------
def vpage(body, css='', logo='white', bg='#002244'):
    """A 9:16 video scene. Logo top left; keep words between y=420 and y=1480 and left of x=960 (the apps' buttons and
    captions cover the rest). No footer: the contact details are on the end card, where they are big enough to read."""
    return page(body, f'body{{background:{bg}}}.logo{{top:250px;left:64px;width:150px}}.footer{{display:none!important}}' + css, 1080, 1920, logo)

def render_layers(html, outdir, w=1080, h=1920, strict=True):
    """Split a page into a moving photo and sharp overlays, for make_video.py --layers.
    - <img class="kb"> is the photo that drifts slowly (optional). Its text and gradients stay on top, pixel-sharp.
    - elements with class b1, b2, b3 ... appear one after the other (in time with the music).
    Writes photo.png + state_N.npz (colour and transparency of everything else) and layers.json."""
    import numpy as np
    global _pw
    if _pw is None:
        p = sync_playwright().start(); _pw = (p, p.chromium.launch())
    os.makedirs(outdir, exist_ok=True)
    pg = _pw[1].new_page(viewport={'width': w, 'height': h}, device_scale_factor=1)
    pg.set_content(html); pg.wait_for_timeout(300); pg.evaluate("document.fonts.ready")
    shot = lambda: np.asarray(Image.open(io.BytesIO(pg.screenshot(type='png'))).convert('RGB')).astype(np.float32)
    n = pg.evaluate("""() => { let m = 0; document.querySelectorAll('*').forEach(e => { for (const c of e.classList)
        if (/^b\\d+$/.test(c)) m = Math.max(m, +c.slice(1)); }); return m; }""")
    kb = pg.evaluate("""() => { const e = document.querySelector('img.kb'); if (!e) return null; const r = e.getBoundingClientRect();
        return {src: e.src, box: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)]}; }""")
    # after upload the platforms shrink and compress the video: small text turns to mush on a phone
    small = pg.evaluate("""() => { const r = []; document.querySelectorAll('body *').forEach(e => { if (e.closest('svg') || e.closest('.logo')) return;
        const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()); if (!own) return;
        const f = parseFloat(getComputedStyle(e).fontSize); if (f < 34 && e.getBoundingClientRect().width > 0) r.push(f + 'px "' + e.textContent.trim().slice(0, 30) + '"'); }); return r; }""")
    if small and strict: raise SystemExit('TEXT TOO SMALL FOR VIDEO (34px or more): ' + '; '.join(small))
    if kb:
        raw = base64.b64decode(kb['src'].split(',', 1)[1])
        Image.open(io.BytesIO(raw)).convert('RGB').save(os.path.join(outdir, 'photo.png'))
    px = lambda c: f"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='9' height='9'%3E%3Crect width='9' height='9' fill='{c}'/%3E%3C/svg%3E"
    for k in range(n + 1):
        pg.evaluate("""k => document.querySelectorAll('*').forEach(e => { for (const c of e.classList)
            if (/^b\\d+$/.test(c)) e.style.opacity = +c.slice(1) <= k ? '' : '0'; })""", k)
        if kb:                                      # black and white backing give exact transparency
            res = []
            for c in ('black', 'white'):
                pg.evaluate("s => new Promise(ok => { const e = document.querySelector('img.kb'); e.onload = ok; e.style.objectFit='fill'; e.src = s; })", px(c))
                pg.wait_for_timeout(60); res.append(shot())
            hole = np.clip((res[1] - res[0]).mean(2) / 255, 0, 1)        # how much photo shows through
            np.savez_compressed(os.path.join(outdir, f'state_{k}.npz'), rgb=res[0].astype(np.uint8), hole=(hole * 255).round().astype(np.uint8))
        else:
            np.savez_compressed(os.path.join(outdir, f'state_{k}.npz'), rgb=shot().astype(np.uint8))
    pg.close()
    json.dump({'states': n + 1, 'photo': kb['box'] if kb else None, 'size': [w, h]}, open(os.path.join(outdir, 'layers.json'), 'w'))
    return outdir


def scrim_edges(pg):
    """Find see-through gradients that stop dead at the edge of their own box: they leave a straight line or a
    smudge across the photo. Each one is drawn alone on white; its box edges must already be white."""
    import numpy as np
    out = []
    els = pg.evaluate("""() => { const W = innerWidth, H = innerHeight, r = []; let i = 0;
      document.querySelectorAll('*').forEach(e => { const b = getComputedStyle(e).backgroundImage;
        if (!/gradient/.test(b) || !/rgba\\([^)]*, 0\\)|transparent/.test(b)) return;
        const q = e.getBoundingClientRect(); if (q.width < 60 || q.height < 60) return;
        e.dataset.scr = i++; r.push([e.dataset.scr, q.left, q.top, q.right, q.bottom, b.slice(0, 40)]); }); return r; }""")
    if not els: return out
    W, H = pg.viewport_size['width'], pg.viewport_size['height']
    for i, l, t, r, b, name in els:
        st = pg.add_style_tag(content=f'body *{{visibility:hidden!important}}body,html{{background:#fff!important}}[data-scr="{i}"]{{visibility:visible!important;color:transparent!important}}')
        a = np.asarray(Image.open(io.BytesIO(pg.screenshot(type='png'))).convert('L')).astype(int)
        st.evaluate('e => e.remove()')
        l, t, r, b = (int(round(v)) for v in (l, t, r, b))
        x0, x1, y0, y1 = max(l, 0), min(r, W), max(t, 0), min(b, H)
        for side, line in (('left', a[y0:y1, l] if l > 2 else None), ('right', a[y0:y1, r - 1] if r < W - 2 else None),
                           ('top', a[t, x0:x1] if t > 2 else None), ('bottom', a[b - 1, x0:x1] if b < H - 100 else None)):
            if line is not None and len(line) and 255 - line.min() > 14:
                out.append(f'scrim has a hard {side} edge (darkness {255 - line.min()} at the box edge): fade it to 0 ({name}…)')
    return out
