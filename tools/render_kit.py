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
    png = pg.screenshot(type='png'); pg.close()
    im = Image.open(io.BytesIO(png)).convert('RGB')
    im.save(out, 'JPEG', quality=93, optimize=False, progressive=False)
    print(os.path.basename(out), 'ISSUES:' if issues else 'OK', issues if issues else '')
    return issues

def photo_crop(name, box):
    im = Image.open(f'{REPO}/brand/backgrounds/{name}.jpg').convert('RGB').crop(box)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=93)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
