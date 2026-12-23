#!/usr/bin/env python3
"""Narrated long videos (owner approved the format on 23 Dec 2026): real photos, text that appears as the voice says it,
a computer voice and original music. One script file makes a widescreen film (YouTube, Facebook, LinkedIn) or a vertical
cut (Instagram, TikTok).

  python3 tools/long_video.py setup                      # once per session: voice model and packages (about 700 MB)
  python3 tools/long_video.py voice  spec.json           # speak every line, find the word timings, print what was heard
  python3 tools/long_video.py stills spec.json           # one picture per scene and a contact sheet: look at it before rendering
  python3 tools/long_video.py check  spec.json           # cues, photo sizes and speech all fit (render also runs it)
  python3 tools/long_video.py render spec.json out.mp4   # the film (minutes: run it in the background)
Work files go to <work>/long/<name>/. Also writes out.srt, out_cover.jpg and the chapter times for the description.

spec.json: {"name": "...", "size": "wide|tall", "mood": "coastal", "seed": 1, "steps": 6, "max_mb": 75, "scenes": [...]}
Every scene: {"id", "type", "say": [sentence, ...], "photo": "name" or "name:x0,y0,x1,y1", "step": n for the progress bar}
A new part of the picture appears with each sentence. To time the parts by word instead, give "cues":
["word", ...], one word per part, in the order they are spoken (across all sentences of the scene). Write abbreviations for the voice: "V.A.T.", "Clear-On".
Types: hook (lines), title (text, tag), chapter (n, text), points (head, points), list (head, items [icon, text]),
versus (left/right: [title, text]), cards (head, cards [value, label], note), three (head, tiles [icon, text]), end (head, ask).
Facts: read the source page in the run; dates and rates carry a "stamp" ("Rules and rates: December 2026").
"""
import json, os, re, subprocess, sys, wave
from multiprocessing import Process
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from autopilot_common import WORK, REPO

BASE = os.path.join(WORK, 'long'); MODEL = os.path.join(BASE, 'model'); VENV = os.path.join(BASE, 'venv')
VOICE = 'bf_emma'                                             # Kokoro-82M, Apache 2.0: free for commercial use
HF = 'https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main'
FPS, TR = 30, .6


def setup():
    os.makedirs(MODEL, exist_ok=True)
    if not os.path.exists(VENV + '/bin/python'):
        subprocess.run([sys.executable, '-m', 'venv', '--system-site-packages', VENV], check=True)
        subprocess.run([VENV + '/bin/pip', 'install', '-q', 'kokoro-onnx', 'soundfile', 'faster-whisper'], check=True)
    for url, f in ((f'{HF}/onnx/model.onnx', 'model.onnx'), (f'{HF}/voices/{VOICE}.bin', VOICE + '.bin')):
        if not os.path.exists(f'{MODEL}/{f}'):
            subprocess.run(['curl', '-sfL', '-o', f'{MODEL}/{f}', url], check=True)
    print('Voice ready')


# ---------------- voice (runs inside the venv) ----------------
def speak(spec, d, part, n):
    from kokoro_onnx import Kokoro
    import soundfile as sf
    vz = f'{d}/voices{part}.npz'
    with open(vz, 'wb') as f:
        np.savez(f, **{VOICE: np.fromfile(f'{MODEL}/{VOICE}.bin', np.float32).reshape(-1, 1, 256)})
    k = Kokoro(f'{MODEL}/model.onnx', vz)
    L = [(s['id'], i, t) for s in spec['scenes'] for i, t in enumerate(s['say'])]
    for j, (s, i, t) in enumerate(L):
        out, txt = f'{d}/{s}_{i}.wav', f'{d}/{s}_{i}.txt'
        if j % n != part or (os.path.exists(txt) and os.path.exists(out) and open(txt).read() == t):
            continue
        a, sr = k.create(t, voice=VOICE, speed=spec.get('speed', .96), lang='en-gb')
        sf.write(out, a, sr); open(txt, 'w').write(t)


def listen(spec, d):
    """Speech recognition: what a listener would hear, and the time of each cue word."""
    from faster_whisper import WhisperModel
    m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=os.cpu_count()); cues = {}; bad = 0
    for s in spec['scenes']:
        every = []
        for i, t in enumerate(s['say']):
            a = decode(f'{d}/{s["id"]}_{i}.wav', 16000)
            w = [x for g in m.transcribe(np.pad(a, (1600, 8000)), word_timestamps=True)[0] for x in g.words]
            heard = ''.join(x.word for x in w).strip()
            norm = lambda q: re.sub(r'[^a-z0-9]', '', q.lower())
            flag = '' if norm(heard) == norm(t) else '   <-- written: ' + t
            bad += bool(flag); print(f'{s["id"]}_{i}: {heard}{flag}')
            every += [(i, max(0, round(x.start - .1, 2)), norm(x.word)) for x in w]
        if s.get('cues'):
            k = -1; cues[s['id']] = []
            for c in s['cues']:                               # in spoken order, across all lines of the scene
                k = next((j for j in range(k + 1, len(every)) if norm(c) in every[j][2]), None)
                if k is None: sys.exit(f'Cue word "{c}" not heard in {s["id"]}: choose another word')
                cues[s['id']].append(every[k][:2])
    json.dump(cues, open(f'{d}/cues.json', 'w')); print(f'{bad} lines heard differently: check them (numbers and names often are)')


def decode(f, sr):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32)


# ---------------- pictures ----------------
def pictures(spec):
    import render_kit as rk
    wide = spec['size'] == 'wide'; W, H = (1920, 1080) if wide else (1080, 1920)
    N = spec.get('steps', 0); ic = rk.icon
    M = 80 if wide else 64
    css = ('.footer{display:none!important}.x{position:absolute}.big{font-family:Anton;text-transform:uppercase;line-height:1.06}'
           + ('.logo{top:52px;left:80px;width:132px}' if wide else '.logo{top:250px;left:64px;width:150px}'))
    def box(p, w, h):
        from PIL import Image
        n, _, b = p.partition(':'); im = Image.open(f'{REPO}/brand/backgrounds/{n}.jpg'); iw, ih = im.size
        if b: return n, tuple(map(int, b.split(',')))
        r = w / h; cw, ch = (iw, iw / r) if iw / ih < r else (ih * r, ih)
        x, y = (iw - cw) / 2, (ih - ch) / 2; return n, tuple(map(int, (x, y, x + cw, y + ch)))
    def img(p, l=0, t=0, w=W, h=H):
        n, b = box(p, w, h)
        return f'<img class="kb x" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;object-fit:cover" src="{rk.photo_crop(n, b)}">'
    veil = lambda c: f'<div class="x" style="inset:0;background:{c}"></div>'
    side = veil('linear-gradient(90deg,rgba(0,26,53,.96) 0,rgba(0,26,53,.88) 36%,rgba(0,26,53,.3) 68%,rgba(0,26,53,0) 100%)') if wide else \
        veil('linear-gradient(180deg,rgba(0,26,53,.96) 0,rgba(0,26,53,.9) 40%,rgba(0,26,53,.25) 66%,rgba(0,26,53,0) 100%)')
    def bar(s, light=False):
        if not N or not s.get('step'): return ''
        seg = ''.join(f'<i style="flex:1;height:12px;border-radius:6px;background:{"#3079ff" if k < s["step"] else ("#a9b9cc" if light else "rgba(255,255,255,.35)")}"></i>' for k in range(N))
        if wide and s['type'] == 'chapter':
            names = [c['text'] for c in spec['scenes'] if c['type'] == 'chapter']; w = (W - 2 * M) / len(names); o = ''
            for k, nm in enumerate(names):
                on, done = k + 1 == s['step'], k + 1 < s['step']; x = M + k * w
                if k < len(names) - 1: o += f'<i class="x" style="left:{x + 18:.0f}px;top:899px;width:{w:.0f}px;height:6px;background:{"#3079ff" if done else "rgba(255,255,255,.4)"}"></i>'
                d = 44 if on else 28
                o += (f'<i class="x" style="left:{x + 18 - d / 2:.0f}px;top:{902 - d / 2:.0f}px;width:{d}px;height:{d}px;border-radius:50%;background:{"#fff" if on else "#3079ff" if done else "#7f93ac"};border:{10 if on else 0}px solid #3079ff;box-sizing:border-box"></i>'
                      f'<div class="x" style="left:{x:.0f}px;top:944px;width:{w - 16:.0f}px;font-size:34px;line-height:1.2;font-weight:{700 if on else 500};opacity:{1 if on else .8}">{nm}</div>')
            return f'<div class="x" style="left:0;right:0;bottom:0;height:330px;background:linear-gradient(0deg,rgba(0,26,53,.95) 0,rgba(0,26,53,.8) 55%,rgba(0,26,53,0) 100%)"></div>' + o
        y = 'bottom:34px' if wide else 'top:206px'
        return f'<div class="x" style="left:{M}px;right:{M}px;{y};display:flex;gap:12px">{seg}</div>'
    stamp = lambda s, c='#fff': f'<div class="x" style="right:{1000 if wide and s["type"] == "points" else M}px;{"top:64px" if wide else "top:300px"};font-size:34px;font-weight:600;color:{c}">{s["stamp"]}</div>' if s.get('stamp') else ''
    def txt(t, k, top, fs, left=M, w=None, c='#fff', cls='big', extra=''):
        b = f'b{k}' if k else ''
        return f'<div class="x {cls} {b}" style="left:{left}px;top:{top}px;width:{w or W - 2 * M}px;font-size:{fs}px;color:{c};{extra}">{t}</div>'
    # rows wait dimmed and light up when they are spoken, so no screen is ever half empty
    def rows(items, left, top, w, gap, fs, first=1):
        o = ''
        for i, it in enumerate(items):
            inner = lambda bg, op: (f'position:absolute;left:{left}px;top:{top + i * gap}px;width:{w}px;height:{gap - 18}px;background:{bg};opacity:{op};color:#002244;border-radius:16px;'
                                    f'display:flex;align-items:center;gap:26px;padding:0 32px')
            new = '<span style="margin-left:auto;background:#1f63e0;color:#fff;font-size:34px;font-weight:700;border-radius:10px;padding:4px 18px">NEW</span>' if len(it) > 2 else ''
            c = f'<span style="flex:none;display:flex">{ic(it[0], 58, "#1f63e0")}</span><span style="font-size:{fs}px;font-weight:700;line-height:1.15">{it[1]}</span>{new}'
            o += f'<div style="{inner("#8c9fb8", "1")}"><span style="display:contents;opacity:.6">{c}</span></div><div class="b{i + first}" style="{inner("#fff", "1")}">{c}</div>'
        return o
    def wrap(t, n):                                             # lines a text takes at about n characters a line
        k, l = 1, 0
        for w in t.split():
            if l and l + 1 + len(w) > n: k, l = k + 1, len(w)
            else: l += len(w) + (1 if l else 0)
        return k
    out = {}
    for s in spec['scenes']:
        t, logo, bg = s['type'], 'white', '#002244'
        if t == 'hook':
            y = [660, 860] if wide else [1180, 1500]
            b = img(s['photo']) + veil('linear-gradient(0deg,rgba(0,26,53,.97) 0,rgba(0,26,53,.82) 34%,rgba(0,26,53,0) 72%)') + rk.scrim_top(300 if wide else 520, .8)
            b += ''.join(txt(l, k, y[k - 1], [140, 104][k - 1] if wide else [128, 104][k - 1], c=['#fff', '#8fb8ff'][k - 1]) for k, l in enumerate(s['lines'], 1))
        elif t == 'title':
            b = img(s['photo']) + veil('rgba(0,26,53,.78)') + txt(s['text'], 0, 330 if wide else 620, 134 if wide else 122, extra='text-align:center;text-wrap:balance')
            b += f'<div class="x b1" style="left:0;width:{W}px;top:{720 if wide else 1180}px;text-align:center"><span style="background:#fff;color:#002244;border-radius:16px;font-size:54px;font-weight:700;padding:20px 48px">{s["tag"]}</span></div>'
        elif t == 'chapter':
            b = img(s['photo']) + side + txt(s['n'], 0, 230 if wide else 520, 420, c='#3079ff', extra='line-height:.95')
            b += f'<div class="x b1" style="left:{400 if wide else M}px;top:{320 if wide else 960}px;width:{1400 if wide else 950}px"><div style="font-size:38px;font-weight:700;letter-spacing:6px">STEP {s["n"]} OF {N}</div><div class="big" style="font-size:{134 if wide else 128}px;margin-top:8px;text-shadow:0 2px 26px rgba(0,26,53,.9)">{s["text"]}</div></div>'
        elif t == 'points':                                     # photo on one side, statements on the other
            b = (img(s['photo'], 960, 0, 960, H) if wide else img(s['photo'], 0, 1060, W, 860)); y = 230 if wide else 462; k = 1
            b += txt(s['head'], 1, y, 104 if wide else 118, w=820 if wide else 950); y += s.get('head_lines', wrap(s['head'], 18)) * (112 if wide else 128) + 34
            for p in s['points']:
                k += 1; b += f'<div class="x b{k}" style="left:{M}px;top:{y}px;width:{800 if wide else 950}px;display:flex;gap:24px;font-size:{46 if wide else 48}px;font-weight:700;line-height:1.28"><i style="flex:none;width:10px;border-radius:5px;background:#3079ff"></i><span>{p}</span></div>'; y += (62 if wide else 64) * wrap(p, 33 if wide else 35) + 34
            if y > (1010 if wide else 1050) + 30: sys.exit(f'{s["id"]}: too much text for one screen (shorten a point or split the scene)')
        elif t == 'list':
            n = len(s['items']); light = s.get('photo') is None
            if wide:
                b = (img(s['photo'], 0, 0, 900, H) + '<div class="x" style="left:0;top:0;width:900px;height:1080px;background:linear-gradient(180deg,rgba(0,26,53,.72),rgba(0,26,53,.86))"></div>' if s.get('photo') else '<div class="x" style="left:0;top:0;width:900px;height:1080px;background:#002244"></div>')
                g = min(150, 760 // n); b += txt(s['head'], 0, 330, 118, w=760) + rows(s['items'], 960, (1010 - g * n) // 2 + 30, 880, g, s.get('fs', 46)); bg = '#dfe6ef'
            else:
                b = (img(s['photo']) + veil('linear-gradient(180deg,rgba(0,26,53,.95) 0,rgba(0,26,53,.86) 42%,rgba(0,26,53,.2) 66%,rgba(0,26,53,.35) 100%)') if s.get('photo') else ''); g = min(170, 800 // n)
                b += txt(s['head'], 0, 466, 122) + rows(s['items'], M, 1480 - g * n, W - 2 * M - 60, g, s.get('fs', 48))
        elif t == 'versus':
            b = img(s['photo']) + veil('rgba(0,26,53,.72)') + txt(s['head'], 0, 200 if wide else 466, 104 if wide else 112, extra='text-align:center' if wide else '')
            for k, (h, p) in enumerate((s['left'], s['right'])):
                l, tp, w, h2 = ((M + k * 900, 430, 860, 380) if wide else (M, 740 + k * 370, 950, 340))
                b += f'<div class="x" style="left:{l}px;top:{tp}px;width:{w}px;height:{h2}px;background:rgba(140,159,184,.4);border-radius:22px"></div>'
                b += f'<div class="x b{k + 1}" style="left:{l}px;top:{tp}px;width:{w}px;height:{h2}px;background:{["#fff", "#1f63e0"][k]};color:{["#002244", "#fff"][k]};border-radius:22px;padding:40px 44px"><div class="big" style="font-size:{72 if wide else 68}px">{h}</div><div style="font-size:{46 if wide else 44}px;font-weight:600;line-height:1.3;margin-top:22px">{p}</div></div>'
            b += txt(s['note'], 3, 870 if wide else 1490, 60 if wide else 54, cls='', extra='font-weight:700;' + ('text-align:center' if wide else ''))
        elif t == 'cards':
            b = txt(s['head'], 0, 120 if wide else 466, 108 if wide else 118, left=330 if wide else M, w=1300 if wide else 950, c='#002244'); n = len(s['cards'])
            for k, (v, l) in enumerate(s['cards']):
                w = (1760 - 32 * (n - 1)) // n if wide else 460
                x, y, h = (M + k * (w + 32), 330, 430) if wide else (M + (k % 2) * 490, 640 + (k // 2) * 350, 325)
                b += (f'<div class="x" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#e3e9f1;color:#5c6f88;border-radius:22px;padding:32px 34px"><div style="height:{165 if wide else 130}px"></div>'
                      f'<div style="font-size:40px;font-weight:700;line-height:1.25;margin-top:12px">{l}</div></div>')
                b += f'<div class="x b{k + 1}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{["#002244", "#1f63e0"][k % 2]};color:#fff;border-radius:22px;padding:32px 34px"><div class="big" style="font-size:{(140 if len(v) < 5 else 70) if wide else (120 if len(v) < 5 else 68)}px;height:{165 if wide else 130}px;display:flex;align-items:center">{v}</div><div style="font-size:40px;font-weight:700;line-height:1.25;margin-top:12px">{l}</div></div>'
            b += txt(s['note'], n + 1, 830 if wide else 1370, 54, cls='', c='#002244', extra='font-weight:700;' + ('text-align:center' if wide else '')); bg, logo = '#ffffff', 'color'
        elif t == 'three':
            b = img(s['photo']) + veil('rgba(0,26,53,.72)') + txt(s['head'], 1, 190 if wide else 466, 118, extra='text-align:center' if wide else '')
            for k, (i, l) in enumerate(s['tiles']):
                l_, tp, w, h, d = ((190 + k * 530, 460, 480, 380, 'column') if wide else (M, 720 + k * 250, 950, 220, 'row'))
                b += f'<div class="x" style="left:{l_}px;top:{tp}px;width:{w}px;height:{h}px;background:rgba(140,159,184,.4);border-radius:22px"></div>'
                b += f'<div class="x b{k + 2}" style="left:{l_}px;top:{tp}px;width:{w}px;height:{h}px;background:#fff;color:#002244;border-radius:22px;display:flex;flex-direction:{d};align-items:center;justify-content:{"center" if wide else "flex-start"};gap:28px;padding:0 44px">{ic(i, 120, "#1f63e0")}<span class="big" style="font-size:74px">{l}</span></div>'
        elif t == 'end':
            y = [230, 560, 760, 850] if wide else [600, 960, 1180, 1420]
            b = img(s['photo']) + veil('rgba(0,26,53,.87)') + txt(s['head'], 1, y[0], 116, extra='text-align:center')
            b += f'<div class="x b2" style="left:0;width:{W}px;top:{y[1]}px;text-align:center"><span style="background:#fff;color:#002244;border-radius:22px;display:inline-flex;align-items:center;gap:24px;font-size:{84 if wide else 74}px;font-weight:700;padding:26px 52px;white-space:nowrap">{ic("message-circle", 80, "#1f63e0", 2.4)}+254 115007849</span></div>'
            b += txt(s['ask'], 2, y[2], 48, cls='', extra='text-align:center;font-weight:700;text-wrap:balance') + txt('info@clearonlogistics.co.ke<br>clearonlogistics.co.ke', 2, y[3], 38, cls='', extra='text-align:center;font-weight:500;line-height:1.5')
        else: sys.exit(f'Unknown scene type {t}')
        light = t == 'cards'
        out[s['id']] = rk.page(b + bar(s, light) + stamp(s, '#44566f' if light or (wide and t == 'list') else '#fff'), css + f'body{{background:{bg}}}', W, H, logo)
    return out, W, H


def stills(spec, d, only=()):
    import render_kit as rk
    from PIL import Image
    pics, W, H = pictures(spec)
    for k, h in pics.items():
        if only and k not in only: continue
        rk.render_layers(h, f'{d}/lay_{k}', W, H, strict=True); rk.render(h, f'{d}/still_{k}.jpg', W, H, check=False)
    w, h = (480, 270) if W > H else (270, 480); n = 4 if W > H else 7; ks = list(pics)
    S = Image.new('RGB', (n * (w + 6), -(-len(ks) // n) * (h + 6)))
    for i, k in enumerate(ks): S.paste(Image.open(f'{d}/still_{k}.jpg').resize((w, h)), (i % n * (w + 6), i // n * (h + 6)))
    S.save(f'{d}/sheet.jpg'); print(f'{d}/sheet.jpg')


# ---------------- film ----------------
def timeline(spec, d, sr):
    cues = json.load(open(f'{d}/cues.json')); segs, voice, srt, t = [], [], [], 0
    for n, s in enumerate(spec['scenes']):
        x = .5; at = []
        for i, say in enumerate(s['say']):
            a = decode(f'{d}/{s["id"]}_{i}.wav', sr); on = np.where(np.abs(a) > .012)[0]
            cut = max(0, on[0] - int(.03 * sr)); a = a[cut:on[-1] + int(.12 * sr)]
            if s.get('cues'): at += [max(x, x + c - cut / sr) for l, c in cues[s['id']] if l == i]
            else: at.append(x)
            voice.append((t + x, a)); srt.append((t + x, t + x + len(a) / sr, say)); x += len(a) / sr + .32
        if n == 0: at[0] = -1                                     # the first words are on screen from the first frame
        # every part stays readable: at least 2.8 s after the last one appears (chapter cards are one short line)
        dur = max(x + (.2 if s['type'] == 'chapter' else .45), 0 if s['type'] == 'chapter' else at[-1] + 3.1) + (3.5 if s['type'] == 'end' else 0)
        segs.append((s, t, dur, at)); t += dur
    return segs, voice, srt, t


def preflight(spec, d):
    """Find what would stop the render halfway: too few cues, a photo too small to be sharp, or old speech."""
    from PIL import Image
    cues = json.load(open(f'{d}/cues.json')); bad = []
    for s in spec['scenes']:
        j = json.load(open(f'{d}/lay_{s["id"]}/layers.json')); n = len(cues[s['id']]) if s.get('cues') else len(s['say'])
        if n < j['states'] - 1: bad.append(f'{s["id"]}: {j["states"] - 1} parts on screen but {n} cues')
        if j['photo']:
            w, h = Image.open(f'{d}/lay_{s["id"]}/photo.png').size
            if min(w / j['photo'][2], h / j['photo'][3]) < .995: bad.append(f'{s["id"]}: photo is {w}x{h} but fills {j["photo"][2]}x{j["photo"][3]}')
        bad += [f'{s["id"]}_{i}: text changed after the voice was made' for i, t in enumerate(s['say']) if open(f'{d}/{s["id"]}_{i}.txt').read() != t]
    if bad: sys.exit('Fix first:\n  ' + '\n  '.join(bad))


def looks(spec):
    import random
    r = random.Random(spec.get('seed', 1)); out = []; pool = ['stack', 'slide', 'pan', 'iris', 'cut']
    for s in spec['scenes'][1:]:
        out.append('doors' if s['type'] == 'chapter' else r.choice([p for p in pool if p not in out[-2:]]))
    return out


def part(spec, d, segs, st, W, H, f0, f1, out, rate):
    import make_video as mv
    mv.W, mv.H = W, H; C = {}
    def fr(k, l):
        if k not in C:
            for q in [q for q in C if q < k - 1]: del C[q]
            s, _, _, at = segs[k]; L = mv.Layers(f'{d}/lay_{s["id"]}', .5, .3, .07, k)
            if len(at) < len(L.times): sys.exit(f'{s["id"]}: {len(L.times)} parts on screen but {len(at)} cues')
            L.times = at[:len(L.times)]; L.wipe = False; C[k] = L
        return C[k].frame(max(0, l), segs[k][2])
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
                           '-color_range', 'tv', '-c:v', 'libx264', '-threads', '1', '-preset', 'fast', '-crf', '17', '-maxrate', str(rate), '-bufsize', str(2 * rate), '-profile:v', 'high',
                           '-g', '60', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        t = f / FPS; k = max(i for i, s in enumerate(segs) if s[1] <= t); im = None
        for q in (k, k + 1):
            if 0 < q < len(segs) and abs(t - segs[q][1]) < TR / 2:
                bt = segs[q][1]
                im = mv.TRANSITIONS[st[q - 1]](fr(q - 1, min(t - segs[q - 1][1], segs[q - 1][2] - 1e-3)), fr(q, t - bt), (t - bt + TR / 2) / TR)
        ff.stdin.write((im or fr(k, t - segs[k][1])).tobytes())
    ff.stdin.close()
    if ff.wait(): sys.exit(1)


def smooth(x, n):
    c = np.cumsum(np.pad(np.asarray(x, float), (n // 2 + 1, n - n // 2 - 1), mode='edge')); return (c[n - 1:] - np.concatenate([[0], c[:-n]]))[:len(x)] / n


def mix(spec, segs, voice, st, total, out):
    import music
    sr = music.SR; v = np.zeros(int(total * sr) + sr)
    for t, a in voice: i = int(t * sr); v[i:i + len(a)] += a
    v = v[:int(total * sr)]; ends = segs[-1][2]
    m = np.asarray(music.compose(spec.get('mood', 'coastal'), spec.get('seed', 1), segs[0][2], total - segs[0][2] - ends, ends, [s[1] for s in segs[1:]], st)[0], float)
    m = m if m.ndim == 2 else np.stack([m, m], 1); m = np.pad(m, ((0, max(0, len(v) - len(m))), (0, 0)))[:len(v)]
    talk = smooth(np.abs(v) > .02, int(.5 * sr)) > .02           # the music steps back while the voice speaks
    duck = smooth(np.where(talk, .15, .5), int(.35 * sr)); rms = lambda x: np.sqrt((x ** 2).mean())
    y = (v * .13 / rms(v[np.abs(v) > .02]))[:, None] + m * .13 / rms(m) * duck[:, None]
    y[-int(1.5 * sr):] *= np.linspace(1, 0, int(1.5 * sr))[:, None]; y *= .85 / np.abs(y).max()
    w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()


def render(spec, d, out):
    import music
    W, H = (1920, 1080) if spec['size'] == 'wide' else (1080, 1920); st = looks(spec)
    preflight(spec, d)
    segs, voice, srt, total = timeline(spec, d, music.SR); n = int(total * FPS); N = os.cpu_count() or 2
    rate = int(min(7e6, .86 * spec.get('max_mb', 75) * 8e6 / total - 2e5)); print(f'{total:.0f} s, up to {rate / 1e6:.1f} Mbit/s; transitions: {", ".join(st)}', flush=True)
    e = [n * i // N for i in range(N + 1)]
    P = [Process(target=part, args=(spec, d, segs, st, W, H, e[i], e[i + 1], f'{d}/part{i}.mp4', rate)) for i in range(N)]
    P.append(Process(target=mix, args=(spec, segs, voice, st, total, f'{d}/mix.wav')))
    for p in P: p.start()
    for p in P: p.join()
    if any(p.exitcode for p in P): sys.exit('Render failed')
    open(f'{d}/parts.txt', 'w').write(''.join(f"file 'part{i}.mp4'\n" for i in range(N)))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{d}/parts.txt', '-i', f'{d}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-14:TP=-2:LRA=9', '-ar', '48000', '-movflags', '+faststart', out], check=True)
    f = lambda x: '%02d:%02d:%02d,%03d' % (x // 3600, x // 60 % 60, x % 60, x * 1000 % 1000); stem = os.path.splitext(out)[0]
    clean = lambda s: s.replace('V.A.T.', 'VAT').replace('Clear-On', 'Clearon')
    open(f'{d}/captions.srt', 'w').write('\n'.join(f'{i}\n{f(a)} --> {f(b)}\n{clean(t)}\n' for i, (a, b, t) in enumerate(srt, 1)))
    s = next((x for x in segs if x[0]['type'] == 'title'), segs[0])
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{s[1] + s[2] - .8:.2f}', '-i', out, '-frames:v', '1', '-q:v', '2', stem + '_cover.jpg'], check=True)
    if spec.get('steps'):
        print('Chapters for the description:\n0:00 Start'); [print(f'{int(t // 60)}:{int(t % 60):02d} {x["text"]}') for x, t, *_ in segs if x['type'] == 'chapter']
    from autopilot_common import load_json, save_json
    rel = os.path.relpath(os.path.abspath(out), REPO); off = int((s[1] + s[2] - .8) * 1000)
    vids = load_json(os.path.join(WORK, 'videos.json'), {}); vids[rel] = {'offset': off, 'cover': stem + '_cover.jpg', 'style': spec.get('mood')}
    save_json(os.path.join(WORK, 'videos.json'), vids)           # publish.py reads the cover offset here
    if rel.startswith('posters/videos/'):                        # the look history that build.py video and qa_check.py use
        h = os.path.join(REPO, 'posters/videos/styles.json'); H_ = [x for x in load_json(h, []) if x['file'] != os.path.basename(out)]
        json.dump(H_ + [{'file': os.path.basename(out), 'mood': spec.get('mood'), 'intro': 'narrated-' + spec['size'], 'end': 'photo', 'transitions': st}], open(h, 'w'), indent=0)
    print(f'THUMBNAIL_OFFSET_MS={off}\n{out} {os.path.getsize(out) / 1e6:.0f} MB')


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ('setup', 'voice', 'stills', 'check', 'render', '_speak', '_listen'): sys.exit(__doc__)
    if a[0] == 'setup': return setup()
    spec = json.load(open(a[1])); d = f'{BASE}/{spec["name"]}_{spec["size"]}'; os.makedirs(d, exist_ok=True)
    if a[0] == '_speak': return speak(spec, d, int(a[2]), int(a[3]))
    if a[0] == '_listen': return listen(spec, d)
    if a[0] == 'voice':
        me = [VENV + '/bin/python', os.path.abspath(__file__)]; env = dict(os.environ, OMP_NUM_THREADS='2')
        P = [subprocess.Popen(me + ['_speak', a[1], str(i), '2'], env=env) for i in range(2)]
        if any([p.wait() for p in P]): sys.exit('Voice failed: run setup first')
        return sys.exit(subprocess.run(me + ['_listen', a[1]]).returncode)
    if a[0] == 'stills': return stills(spec, d, a[2:])
    if a[0] == 'check': return preflight(spec, d) or print('Ready to render')
    render(spec, d, a[2])


if __name__ == '__main__':
    main()
