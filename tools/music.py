"""Original soundtracks for the Clearon videos, generated in code (no samples, no licences).

Nine genuinely different styles: each has its own instruments, groove, tempo range and harmony, so two videos in a
row never share a drum pattern or a chord loop. The bar grid starts at the first slide and the tempo is nudged so
the end card also lands on a bar line: the music changes when the picture changes.

  from music import STYLES, compose
  stereo, sr = compose(style, seed, intro, body, end, cuts, sfx)     # float array, shape (n, 2)
"""
import numpy as np

SR = 44100
# style: (bpm low, bpm high, one-line description)
STYLES = {
    'amapiano':  (110, 114, 'log drum, soft electric piano, shaker'),
    'highlife':  (112, 124, 'two interlocking clean guitars, congas, walking bass'),
    'lofi':      (76, 86, 'warm electric piano, lazy swung drums'),
    'kalimba':   (92, 104, 'thumb piano melody, hand percussion, no kick'),
    'cinematic': (84, 96, 'short strings, big low drums, builds'),
    'house':     (118, 124, 'piano stabs, four-on-the-floor, off-beat bass'),
    'acoustic':  (90, 102, 'strummed guitar, stomp and claps'),
    'funk':      (100, 110, 'syncopated bass, muted guitar, tight snare'),
    'marimba':   (104, 116, 'marimba pattern, plucked bass, light clicks'),
}


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def T(d):
    return np.arange(int(d * SR)) / SR


def filt(x, lo=None, hi=None):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    g = np.ones(len(f))
    if hi: g /= np.sqrt(1 + (f / hi) ** 6)
    if lo: g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1)) ** 6)
    return np.fft.irfft(F * g, len(x))


# ---------- instruments (mono, peak about 1) ----------
def guitar(m, d, rs, bright=0.5, mute=False):
    """Plucked string (Karplus-Strong), computed one period at a time."""
    p = max(2, int(round(SR / hz(m)))); n = int(d * SR)
    buf = rs.uniform(-1, 1, p)
    for _ in range(int(3 * (1 - bright)) + 1): buf = 0.5 * (buf + np.roll(buf, 1))
    dec = 0.965 if mute else 0.996
    out = []
    for _ in range(n // p + 1):
        out.append(buf); buf = dec * (0.5 * (buf + np.roll(buf, 1)) if mute else 0.72 * buf + 0.28 * np.roll(buf, 1))
    x = np.concatenate(out)[:n]; x -= x.mean()
    x *= np.minimum(1, (d - T(d)[:n]) / 0.03)
    return x / (np.abs(x).max() + 1e-9)


def kalimba(m, d, rs):
    t = T(d); f = hz(m)
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 3.5) + 0.25 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 14)
            + 0.18 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 30)) * np.minimum(1, t / 0.002) * 0.8


def marimba(m, d, rs):
    t = T(d); f = hz(m)
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 6) + 0.35 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 18)
            + 0.12 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t * 45)) * np.minimum(1, t / 0.002) * 0.8


def epiano(m, d, rs):
    t = T(d); f = hz(m)
    mod = 1.1 * np.exp(-t * 5) * np.sin(2 * np.pi * f * t) + 0.35 * np.exp(-t * 22) * np.sin(2 * np.pi * f * 14 * t)
    trem = 1 + 0.12 * np.sin(2 * np.pi * 4.6 * t)
    return np.sin(2 * np.pi * f * t + mod) * np.exp(-t * 1.6) * trem * np.minimum(1, t / 0.004) * np.clip((d - t) / 0.08, 0, 1)


def piano(m, d, rs):
    t = T(d); f = hz(m); x = 0
    for k in range(1, 9):
        x = x + np.sin(2 * np.pi * f * k * np.sqrt(1 + 0.0004 * k * k) * t) * np.exp(-t * (1.6 + 1.1 * k)) / k ** 1.25
    return 0.55 * x * np.minimum(1, t / 0.003) * np.clip((d - t) / 0.06, 0, 1)


def strings(m, d, rs, attack=0.25):
    t = T(d); f = hz(m); x = 0
    for det in (-0.006, -0.002, 0.003, 0.007):
        ph = rs.uniform(); x = x + 2 * ((f * (1 + det) * t + ph) % 1) - 1
    x = filt(x / 4, hi=min(6000, f * 6))
    return x * np.minimum(1, t / attack) * np.clip((d - t) / min(0.25, d / 3), 0, 1)


def bass(m, d, rs, grit=1.5):
    t = T(d); f = hz(m)
    x = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t) * np.exp(-t * 6)
    return np.tanh(grit * x) * np.exp(-t * 2.2) * np.minimum(1, t / 0.006) * np.clip((d - t) / 0.04, 0, 1)


def logdrum(m, d, rs):
    t = T(d); f = hz(m)
    ph = 2 * np.pi * np.cumsum(f * (1 + 0.9 * np.exp(-t * 45))) / SR
    return np.tanh(2.4 * np.sin(ph) * np.exp(-t * 4.5)) * np.clip((d - t) / 0.03, 0, 1)


def kick(rs, f=48, dec=10, click=0.2):
    t = T(0.35)
    return np.sin(2 * np.pi * np.cumsum(f + 110 * np.exp(-t * 38)) / SR) * np.exp(-t * dec) + click * rs.randn(len(t)) * np.exp(-t * 300)


def snare(rs, tone=190, dec=17):
    t = T(0.3)
    return 0.55 * filt(rs.randn(len(t)), lo=900, hi=9000) * np.exp(-t * dec) + 0.6 * np.sin(2 * np.pi * tone * t) * np.exp(-t * 26)


def clap(rs):
    t = T(0.25); x = np.zeros(len(t)); nz = filt(rs.randn(len(t)), lo=800, hi=5500)
    for k, o in enumerate((0, 0.011, 0.023)):
        i = int(o * SR); x[i:] += nz[:len(t) - i] * np.exp(-t[:len(t) - i] * (90 if k < 2 else 20))
    return 0.6 * x


def hat(rs, dec=70):
    t = T(0.12); return 0.5 * filt(rs.randn(len(t)), lo=6500) * np.exp(-t * dec)


def shaker(rs):
    t = T(0.11); return 0.5 * filt(rs.randn(len(t)), lo=3800, hi=11000) * np.sin(np.pi * np.minimum(1, t / 0.11)) ** 2


def rim(rs):
    t = T(0.08); return (np.sin(2 * np.pi * 1720 * t) + 0.6 * np.sin(2 * np.pi * 820 * t)) * np.exp(-t * 90) * 0.6


def conga(rs, f=210):
    t = T(0.35); return np.sin(2 * np.pi * np.cumsum(f * (1 + 0.25 * np.exp(-t * 60))) / SR) * np.exp(-t * 13)


def bigdrum(rs, f=62):
    t = T(1.1)
    return np.tanh(1.6 * np.sin(2 * np.pi * np.cumsum(f * (1 + 0.6 * np.exp(-t * 30))) / SR) * np.exp(-t * 4)) + 0.12 * filt(rs.randn(len(t)), hi=1500) * np.exp(-t * 22)


# ---------- mixer ----------
class Mix:
    def __init__(self, seconds):
        self.n = int((seconds + 3) * SR); self.dry = np.zeros((self.n, 2)); self.wet = np.zeros((self.n, 2))

    def add(self, x, t, vol=1.0, pan=0.0, rev=0.15):
        i = int(t * SR)
        if i < 0 or i >= self.n: return
        x = x[:self.n - i]
        lr = np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)], 1) * vol * 1.2
        self.dry[i:i + len(x)] += lr; self.wet[i:i + len(x)] += lr * rev

    def out(self, rs, room):
        t = T(room); ir = rs.randn(len(t), 2) * np.exp(-t * 6 / room)[:, None]
        L = self.n + len(t); N = 2 ** int(np.ceil(np.log2(L))); w = np.zeros((self.n, 2))
        for c in (0, 1):
            h = filt(ir[:, c], lo=250, hi=6500); h /= np.sqrt((h ** 2).sum())
            w[:, c] = np.fft.irfft(np.fft.rfft(self.wet[:, c], N) * np.fft.rfft(h, N), N)[:self.n]
        return self.dry + w


MAJ = [[0, 5, 7, 5], [0, 9, 5, 7], [0, 4, 5, 7], [0, 7, 5, 5], [5, 0, 7, 9]]
MIN = [[0, 8, 3, 10], [0, 5, 10, 3], [0, 3, 8, 7], [5, 7, 0, 0]]
MAJ_Q = {0: (0, 4, 7, 11), 2: (0, 3, 7, 10), 4: (0, 3, 7, 10), 5: (0, 4, 7, 11), 7: (0, 4, 7, 10), 9: (0, 3, 7, 10)}
MIN_Q = {0: (0, 3, 7, 10), 3: (0, 4, 7, 11), 5: (0, 3, 7, 10), 7: (0, 3, 7, 10), 8: (0, 4, 7, 11), 10: (0, 4, 7, 10)}


def compose(style, seed, intro, body, end, cuts, sfx=()):
    """intro/body/end in seconds; cuts: times of all transitions; sfx: name of the transition at each cut."""
    rs = np.random.RandomState((seed * 7919 + sum(map(ord, style))) % (2 ** 31))
    lo, hi, _ = STYLES[style]
    want = rs.uniform(lo, hi)
    beats = max(4, round(body * want / 60))                # the slides last a whole number of beats, so the end card
    bar = 4 * body / beats                                 # lands on the beat (whole bars would force 90 or 120 bpm)
    bars_body = int(np.ceil(beats / 4 - 1e-6))
    b = bar / 4; s = b / 4                                 # beat, sixteenth
    minor = style in ('amapiano', 'cinematic', 'funk') or (style in ('lofi', 'house') and rs.rand() < 0.6)
    prog = (MIN if minor else MAJ)[rs.randint(len(MIN if minor else MAJ))]
    Q = MIN_Q if minor else MAJ_Q
    key = int(rs.randint(-5, 7))                           # any of the 12 keys
    penta = [0, 3, 5, 7, 10] if minor else [0, 2, 4, 7, 9]
    total = intro + body + end
    mx = Mix(total); lim = [total]
    def add(x, t, *a):                                     # nothing from the slides starts after the cut to the end card
        if t < lim[0] - .02: mx.add(x, t, *a)
    swing = {'lofi': 0.32, 'funk': 0.12, 'amapiano': 0.10}.get(style, 0.0)
    at = lambda t0, k: t0 + k * s + (swing * s if k % 2 else 0) + rs.uniform(-0.004, 0.004)
    vel = lambda: rs.uniform(0.82, 1.0)

    def motif():
        """A two-bar tune on the pentatonic scale: a rhythm and a contour that then repeat with variations."""
        steps = sorted(rs.choice([0, 2, 3, 4, 6, 8, 10, 11, 12, 14], size=rs.randint(5, 8), replace=False))
        idx = rs.randint(2, 5); notes = []
        for k in steps:
            idx = int(np.clip(idx + rs.choice([-2, -1, -1, 1, 1, 2]), 0, 7)); notes.append((k, idx))
        return notes
    A, B = motif(), motif()
    pn = lambda idx, base: base + key + penta[idx % 5] + 12 * (idx // 5)
    chord = lambda deg, base: [base + key + deg + q - (12 if deg > 6 else 0) for q in Q[deg]]

    nb = bars_body
    # bar -1 is the intro (sparse), bars 0..nb-1 the slides (full), then the end card (breaks down to a last chord)
    end_bars = int(np.ceil(end / bar))
    for i in list(range(-int(np.ceil(intro / bar)), 0)) + list(range(nb + end_bars)):
        phase = 'intro' if i < 0 else 'body' if i < nb else 'end'
        t0 = intro + i * bar if i < nb else intro + body + (i - nb) * bar
        lim[0] = intro if i < 0 else intro + body if i < nb else total
        full = phase == 'body'
        last = i == nb + end_bars - 1
        deg = prog[i % 4] if not last else prog[0] if 0 not in prog else 0
        ch = chord(deg, 60); root = 36 + key + deg - (12 if deg > 6 or key + deg > 8 else 0)
        tune = A if i % 2 == 0 else B
        lift = full and (nb < 3 or i >= nb // 2)           # second half of the body adds a layer
        def drum(x, k, v, pan=0.0, rev=0.06): add(x, at(t0, k), v * vel(), pan, rev)
        if t0 + bar < 0: continue

        if phase == 'end':                                 # a held chord and low note, so the breakdown never drops out
            [add(strings(m, bar + .35, rs, .08), t0, .075, p, .35) for m, p in zip(ch[:3], (-.5, 0, .5))]
            add(bass(root + 12, bar * .98, rs, .8) + .5 * strings(root + 12, bar * .98, rs, .05), t0, .20, 0, .08)

        if style == 'amapiano':
            for k in (0, 6, 11): [add(epiano(m, b * 1.6, rs), at(t0, k), 0.10 * vel(), p, 0.35) for m, p in zip(ch, (-.4, -.1, .2, .45))]
            for k in range(16): drum(shaker(rs), k, 0.16 if k % 4 == 2 else 0.09, 0.35)
            if phase != 'intro':
                for k, o in ((0, 0), (3, 0), (6, 12), (7, 7), (10, 0), (13, -2 if i % 2 else 3), (14, 0)):
                    if full or k in (0, 6, 10): add(logdrum(root + o, b * 0.9, rs), at(t0, k), 0.34 * vel(), 0, 0.05)
                for k in (0, 4, 8, 12): drum(kick(rs, 50, 13, .1), k, 0.40 if full else 0.2)
            if full: [drum(rim(rs), k, 0.16, -0.4, 0.2) for k in (4, 7, 12, 15)]
            if lift: [add(kalimba(pn(j, 72), b, rs), at(t0, k), 0.13, 0.3, 0.5) for k, j in tune[:4]]
        elif style == 'highlife':
            pat1 = [0, 2, 1, 3, 2, 1, 2, 3]; ch3 = ch[:3] + [ch[0] + 12]
            for k in range(8): add(guitar(ch3[pat1[k]] + 12, b * 0.9, rs, .75), at(t0, 2 * k), 0.17 * vel(), -0.5, 0.18)
            if phase != 'intro':
                for k, j in tune: add(guitar(pn(j, 72), b * 0.8, rs, .85), at(t0, k), 0.18 * vel(), 0.5, 0.22)
                for k, o in ((0, 0), (6, 7), (8, 12), (12, 7), (14, 4 if not minor else 3)): add(bass(root + o, b * .9, rs), at(t0, k), 0.32, 0, .03)
            for k, f in ((3, 260), (6, 205), (7, 205), (11, 260), (14, 205), (15, 180)): drum(conga(rs, f), k, 0.22, 0.25, 0.12)
            if full:
                for k in range(0, 16, 2): drum(hat(rs, 90), k, 0.13, -0.2)
                drum(kick(rs, 55, 14), 0, 0.4); drum(kick(rs, 55, 14), 10, 0.33); drum(rim(rs), 4, 0.2); drum(rim(rs), 12, 0.2)
        elif style == 'lofi':
            for k in (0, 7): [add(epiano(m, bar * .55, rs), at(t0, k) + 0.012 * n, 0.12 * vel(), p, .3) for n, (m, p) in enumerate(zip(ch, (-.3, -.1, .1, .3)))]
            if phase != 'intro':
                add(bass(root, b * 1.8, rs, .9), at(t0, 0), .34, 0, .02); add(bass(root + 7, b, rs, .9), at(t0, 10), .24, 0, .02)
                for k in (0, 7, 10): drum(kick(rs, 46, 9, .05), k, .46 if full else .25)
            if full:
                drum(snare(rs, 170, 14), 4, .26, .05, .2); drum(snare(rs, 170, 14), 12, .26, .05, .2)
                for k in range(0, 16, 2): drum(hat(rs, 60), k, .11 if k % 4 else .07, .25)
            if lift: [add(guitar(pn(j, 60), b * 1.6, rs, .2), at(t0, k), .16, -.35, .45) for k, j in tune[:4]]
        elif style == 'kalimba':
            for k, j in tune: add(kalimba(pn(j, 72), b * 2, rs), at(t0, k), .25 * vel(), -.2, .4)
            for k in (0, 6, 8, 14): add(kalimba(ch[(k // 2) % 3], b * 2, rs), at(t0, k), .18, .3, .4)
            if phase != 'intro':
                [add(strings(m, bar + .2, rs, .6), t0, .045, p, .4) for m, p in zip(ch[:3], (-.5, 0, .5))]
                add(bass(root + 12, b * 2.4, rs, .8), at(t0, 0), .22, 0, .1)
            if full:
                for k, f in ((0, 120), (5, 230), (8, 150), (11, 230), (14, 260)): drum(conga(rs, f), k, .26, .2, .2)
                for k in range(16): drum(shaker(rs), k, .10 if k % 2 else .05, -.45)
        elif style == 'cinematic':
            for k in range(0, 16, 2): add(strings(ch[[0, 2, 1, 2][k // 2 % 4]], s * 1.7, rs, .012), at(t0, k), (.20 if k % 8 == 0 else .13) * (1 if phase != 'intro' else .7), -.35, .35)
            if phase != 'intro': [add(strings(m - 12, bar + .3, rs, .5), t0, .09, p, .45) for m, p in zip(ch[:3], (-.6, 0, .6))]
            if full:
                for k in ((0, 6, 8, 14) if lift else (0, 8)): drum(bigdrum(rs, 58 if k else 50), k, .5 if k == 0 else .3, 0, .35)
                if lift: [add(strings(pn(j, 72), b * 1.3, rs, .06), at(t0, k), .11, .3, .5) for k, j in tune[:4]]
            if phase == 'end' and i == nb: add(bigdrum(rs, 44), t0, .6, 0, .6)
        elif style == 'house':
            for k in ((0, 3, 6, 10, 13) if i % 2 == 0 else (0, 3, 6, 11, 14)): [add(piano(m, s * 2.2, rs), at(t0, k), .15 * vel(), p, .22) for m, p in zip([ch[0]] + [x for x in ch[1:]] + [ch[0] + 12], (-.4, -.2, 0, .2, .4))]
            if phase != 'intro':
                for k in (0, 4, 8, 12): drum(kick(rs, 50, 11), k, .5 if full else .3)
                for k in (2, 6, 10, 14): add(bass(root + (12 if k == 14 else 0), s * 1.8, rs), at(t0, k), .3, 0, .02); drum(hat(rs, 35), k, .16, .2)
            if full: drum(clap(rs), 4, .28, 0, .2); drum(clap(rs), 12, .28, 0, .2)
        elif style == 'acoustic':
            v5 = [ch[0] - 12, ch[2] - 12, ch[0], ch[1], ch[2]]
            for k, up in ((0, 0), (4, 0), (6, 1), (10, 1), (12, 0), (14, 1)):
                for n, m in enumerate(v5[::-1] if up else v5): add(guitar(m, b * 1.5, rs, .6), at(t0, k) + n * .011, .11 * vel() * (.7 if up else 1), -.25, .15)
            if full:
                drum(bigdrum(rs, 70), 0, .32, 0, .1); drum(bigdrum(rs, 70), 8, .28, 0, .1); drum(clap(rs), 4, .30, .1, .3); drum(clap(rs), 12, .30, .1, .3)
            if lift: [add(piano(pn(j, 72), b * 1.5, rs), at(t0, k), .16, .35, .4) for k, j in tune[:5]]
            if phase != 'intro': add(bass(root + 12, b * 1.8, rs, .8), at(t0, 0), .24, 0, .05); add(bass(root + 12, b, rs, .8), at(t0, 10), .18, 0, .05)
        elif style == 'funk':
            for k, o in ((0, 0), (3, 12), (4, 0), (7, 10), (10, 0), (11, 3), (14, 7)):
                if phase != 'end' or k in (0, 3, 10): add(bass(root + 12 + o, s * 1.7, rs, 2.6), at(t0, k), .30 * vel(), 0, .04)
            if phase != 'intro':
                for k in (2, 5, 6, 9, 13): [add(guitar(m + 12, s * 1.3, rs, .8, True), at(t0, k), .12 * vel(), .45, .1) for m in ch[1:4]]
            if full:
                for k in (0, 6, 10): drum(kick(rs, 54, 14), k, .45)
                drum(snare(rs, 215, 20), 4, .32); drum(snare(rs, 215, 20), 12, .32)
                for k in range(16): drum(hat(rs, 95), k, .12 if k % 4 == 2 else .07, -.25)
            if lift: [add(epiano(m, b * 1.2, rs), at(t0, 8), .09, -.35, .3) for m in ch]
        else:                                              # marimba
            for k in range(0, 16, 2): add(marimba(ch[[0, 2, 1, 2, 3, 2, 1, 2][k // 2]] + 12 * (k % 8 == 6), b, rs), at(t0, k), .24 * vel(), -.3, .2)
            if phase != 'intro':
                for k, j in tune: add(marimba(pn(j, 84), b, rs), at(t0, k), .15 * vel(), .4, .3)
                for k, o in ((0, 0), (6, 0), (10, 7)): add(guitar(root + 12 + o, b * 1.4, rs, .1), at(t0, k), .36, 0, .05)
            if full:
                drum(kick(rs, 58, 16, .05), 0, .38); drum(kick(rs, 58, 16, .05), 10, .3); drum(rim(rs), 4, .13, .3); drum(rim(rs), 12, .13, .3)
                for k in range(0, 16, 2): drum(shaker(rs), k, .12, -.3)
        if last: break

    lim[0] = total
    # a closing chord that rings out under the WhatsApp card
    t_end = intro + body + max(0, int((end - 1.6) / bar)) * bar
    if t_end < total - .5:
        inst = {'highlife': guitar, 'acoustic': guitar, 'kalimba': kalimba, 'marimba': marimba, 'cinematic': strings, 'house': piano}.get(style, epiano)
        for n, m in enumerate(chord(0, 60)[:3] + [72 + key]): add(inst(m, 2.2, rs), t_end + n * .03, .16, (-.4, -.1, .2, .4)[n], .5)

    # transition sounds: quiet, and matched to what the picture does
    for t, name in zip(cuts, sfx):
        if name == 'doors':                                # two soft metal clunks as the doors shut
            tt = T(.5); c = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * d) for f, d in ((131, 10), (212, 13), (547, 22), (883, 30)))
            add(c, t - .06, .10, -.2, .4); add(c * .7, t - .02, .08, .2, .4)
        elif name in ('cut',):
            pass
        else:
            L = .55; x = T(L) / L; nz = filt(rs.randn(len(x)), lo=300, hi=2600) * np.sin(np.pi * x) ** 3
            i0 = int((t - L / 2) * SR); g = .16
            if i0 > 0: mx.dry[i0:i0 + len(x)] += np.stack([nz * (1 - x), nz * x], 1) * g * 2

    y = mx.out(rs, {'cinematic': 2.2, 'kalimba': 1.6, 'lofi': 1.1}.get(style, .8))[:int(total * SR)]
    y = np.stack([filt(y[:, 0], lo=32, hi=15000), filt(y[:, 1], lo=32, hi=15000)], 1)
    fo = int(1.2 * SR); y[-fo:] *= (np.linspace(1, 0, fo) ** 1.5)[:, None]; y[:400] *= np.linspace(0, 1, 400)[:, None]
    k0 = int(intro * SR); q = lambda z: np.sqrt((z ** 2).mean()) + 1e-9
    if k0 > SR // 2:                                       # a quiet opening loses the scroll: lift it to 4 dB under the body
        g = np.clip(.63 * q(y[k0:k0 + int(body * SR)]) / q(y[:k0]), 1, 3.2); env = np.ones(len(y)); env[:k0] = g
        f = int(.12 * SR); env[k0 - f:k0] = np.linspace(g, 1, f); y *= env[:, None]
    y *= .16 / (np.sqrt((y ** 2).mean()) + 1e-9)           # same loudness for every style (about -16 dBFS RMS)
    y = np.tanh(y * 1.1) / 1.1
    pk = np.abs(y).max()
    if pk > .74: y *= .74 / pk                             # headroom: true peak stays below -1 dBTP after AAC
    return y, 240 / bar
