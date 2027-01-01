"""받은 브금(bgm/)을 챕터 분위기에 맞게 변주한다.  쓰는 법: python3 remix.py [이름 …]   (안 적으면 아직 없는 것만)

한 곡은 처음부터 끝까지 고리(loop)로 다룬다: 자르고, 빠르기·높이를 바꾸고, 가락과 북을 나눠 섞고,
그 곡의 박자와 화음에 맞춘 소리(북·시계·심장·저음·종·바람…)를 얹는다. 결과는 bgm/<이름>.mp3.
변주 목록은 remix_list.py.
"""
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BGM = os.path.join(HERE, '..', '..', 'bgm')
LO, SR = 22050, 44100

# 곡마다: 전체 길이 안의 박 수(고리라서 딱 떨어진다)와 한 마디의 박 수
BEATS = {
    '12': (192, 4), '13': (192, 4), '14': (224, 4), '15': (216, 4), '16': (168, 4), '17': (216, 4), '19': (176, 4), '20': (256, 4),
    '21': (256, 4), '22': (332, 4), '23': (268, 4), '24': (276, 4), '25': (144, 4), '28': (160, 4), '29': (256, 4), '30': (224, 4),
    '31': (160, 4), '32': (192, 4), '33': (288, 4), '35': (168, 4), '36': (192, 4), '37': (224, 4), '39': (224, 4), '47': (240, 4),
    '48': (224, 4), '49': (264, 3), '50': (128, 4), '51': (192, 4), '52': (168, 4), '53': (192, 4), '54': (144, 4), '55': (136, 4),
    '56': (192, 4), '57': (160, 4), '59': (168, 4), '60': (208, 4), '61': (192, 4), '62': (224, 4), '63': (160, 4), '64': (224, 4),
    '65': (216, 4), '73': (280, 4), '74': (280, 4), '75': (360, 4), '76': (268, 4), '77': (384, 4), '78': (288, 4), '79': (312, 4),
    '80': (432, 4), '81': (288, 4), '82': (352, 4), '83': (160, 4), '84': (320, 4), '85': (256, 4), '86': (416, 4), '88': (224, 4),
    '89': (240, 4), '38': (144, 4), '46': (144, 4), '66': (256, 4), '34': (256, 4), '18': (256, 4),
}


def find(no):
    for f in os.listdir(BGM):
        if f.startswith(f'bgm_{no}_'):
            return os.path.join(BGM, f)
    raise SystemExit(f'곡 {no} 없음')


def load(path, sr=LO):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


# ---- 고리 위에서 하는 일들 ----
def spec(x, n=2048, h=512):
    """고리 STFT (끝이 처음으로 이어진다). 길이는 h의 배수로 맞춰 둔다"""
    fr = len(x) // h
    idx = (np.arange(fr)[:, None] * h + np.arange(n) - n // 2) % len(x)
    return np.fft.rfft(x[idx] * np.hanning(n + 1)[:-1], axis=1)


def unspec(S, L, n=2048, h=512):
    fr = S.shape[0]
    y = np.zeros(L); w = np.hanning(n + 1)[:-1]
    fx = np.fft.irfft(S, n, axis=1) * w
    nrm = np.zeros(L)
    for i in range(fr):
        idx = (np.arange(n) + i * h - n // 2) % L
        y[idx] += fx[i]; nrm[idx] += w * w
    return y / np.maximum(nrm, 1e-3)


def med(A, k, axis):
    A = np.moveaxis(A, axis, 0); r = k // 2
    P = np.concatenate([A[-r:], A, A[:r]]) if axis == 0 else np.concatenate([A[:r][::-1], A, A[-r:][::-1]])
    out = np.empty_like(A)
    for s in range(0, A.shape[0], 400):
        e = min(A.shape[0], s + 400)
        win = np.lib.stride_tricks.sliding_window_view(P[s:e + 2 * r], k, axis=0)
        out[s:e] = np.partition(win, r, axis=-1)[..., r]
    return np.moveaxis(out, 0, axis)


def hpss(x):
    """가락(가로줄)과 북(세로줄)을 나눈다"""
    S = spec(x); M = np.abs(S).astype(np.float32)
    H = med(M, 19, 0) ** 2; P = med(M, 19, 1) ** 2
    m = H / (H + P + 1e-9)
    return unspec(S * m, len(x)), unspec(S * (1 - m), len(x))


def eq(x, sr, lo=None, hi=None, tilt=0.0, notch=None):
    """lo: 아래를 깎는 자리, hi: 위를 깎는 자리, tilt: 1kHz를 가운데로 밝기(dB/옥타브)"""
    F = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / sr); f[0] = 1
    g = np.ones_like(f)
    if lo:
        g *= 1 / np.sqrt(1 + (lo / f) ** 4)
    if hi:
        g *= 1 / np.sqrt(1 + (f / hi) ** 4)
    if tilt:
        g *= 10 ** (np.clip(np.log2(f / 1000), -4, 4) * tilt / 20)
    g[0] = 0
    return np.fft.irfft(F * (g[:, None] if x.ndim == 2 else g), len(x), axis=0)


def conv(x, ir):
    """고리 위의 울림: 꼬리가 처음으로 돌아온다"""
    L = len(x)
    if len(ir) > L:
        ir = ir[:L]
    return np.fft.irfft(np.fft.rfft(x) * np.fft.rfft(ir, L), L)


def room(x, t=2.2, hi=5000, pre=0.02, seed=3):
    rng = np.random.default_rng(seed); n = int(t * 1.2 * SR); tt = np.arange(n) / SR
    out = []
    for _ in range(2):
        ir = rng.standard_normal(n) * 10 ** (-3 * tt / t) * np.minimum(1, tt / 0.01)
        ir = np.concatenate([np.zeros(int(pre * SR)), ir]); ir = eq(ir, SR, lo=180, hi=hi)
        out.append(conv(x, ir / np.sqrt((ir ** 2).sum())))
    return np.stack(out, 1)


def up(x, L):
    F = np.fft.rfft(x); G = np.zeros(L // 2 + 1, complex); k = min(len(F), len(G)); G[:k] = F[:k]
    return np.fft.irfft(G, L) * L / len(x)


def stretch(x, tempo, semi):
    if abs(tempo - 1) < 1e-4 and not semi:
        return x
    p = 3 * LO; t = np.concatenate([x[-p:], x, x[:p]]).astype(np.float32)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(LO), '-ac', '1', '-i', '-', '-af',
                          f'rubberband=tempo={tempo}:pitch={2 ** (semi / 12)}:pitchq=quality:window=standard', '-f', 'f32le', '-'], input=t.tobytes(), capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.float32).astype(np.float64); L = int(round(len(x) / tempo)); s = int(p / tempo)
    y = y[s:s + L]
    return y if len(y) == L else np.pad(y, (0, L - len(y)))


def flux(x, h=256):
    M = np.log1p(10 * np.abs(spec(x[:len(x) // h * h], 1024, h)))
    f = np.maximum(0, M - np.roll(M, 1, 0)).sum(1)
    return f - f.mean()


def phase(x, N):
    """N박 고리에서 첫 박이 얼마나 밀려 있나 (초)"""
    f = flux(x); F = np.fft.rfft(f); D = len(x) / LO
    return (-np.angle(F[N]) / (2 * np.pi)) * D / N


MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])


def chroma(x, lo, hi):
    n, h = 8192, 2048
    S = np.abs(spec(x[:len(x) // h * h], n, h)); f = np.fft.rfftfreq(n, 1 / LO)
    m = (f > lo) & (f < hi); pc = (np.round(12 * np.log2(f[m] / 440)).astype(int) + 9) % 12
    return np.stack([S[:, m][:, pc == i].sum(1) for i in range(12)], 1)


def harmony(h, bars):
    """곡의 조와 마디마다의 화음: (으뜸음, [(밑음, 셋째음 반음수, 믿을 만한가)])"""
    C = chroma(h, 130, 2500); B = chroma(h, 45, 220); tot = C.sum(0)
    keys = [(np.corrcoef(np.roll(t, k), tot)[0, 1], k, md) for k in range(12) for t, md in ((MAJ, 4), (MIN, 3))]
    _, tonic, mode = max(keys)
    scale = {(tonic + s) % 12 for s in ((0, 2, 4, 5, 7, 9, 11) if mode == 4 else (0, 2, 3, 5, 7, 8, 10))}
    out = []; fr = len(C)
    for b in range(bars):
        s, e = int(b * fr / bars), max(int((b + 1) * fr / bars), int(b * fr / bars) + 1)
        c = C[s:e].sum(0); c = c / (c.sum() + 1e-9); q = B[s:e].sum(0); q = q / (q.sum() + 1e-9); best = []
        for r in range(12):
            for third in (3, 4):
                t = [(r) % 12, (r + third) % 12, (r + 7) % 12]
                best.append((c[t].sum() + 0.5 * q[r] + 0.04 * sum(z in scale for z in t), r, third))
        best.sort(reverse=True)
        v, r, third = best[0]
        out.append((r, third, c[[r, (r + 7) % 12]].sum() > 0.2))
    return tonic, mode, out


# ---- 소리 낱개 (44.1kHz) ----
RNG = np.random.default_rng(11)


def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)


def noise(n, lo=None, hi=None):
    return eq(RNG.standard_normal(n), SR, lo, hi)


def drum(f0, f1, d, click=0.15):
    n = int(SR * d * 5); t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t / 0.035)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, d) + click * noise(n, 300, 3500) * env(n, 0.001, 0.012)


def hz(pc, octv):
    return 440 * 2 ** ((pc - 9) / 12 + octv - 4)


def saw(f, n, k=14):
    t = np.arange(n) / SR; y = np.zeros(n)
    for i in range(1, k + 1):
        if f * i > 9000:
            break
        y += np.sin(2 * np.pi * f * i * t + RNG.random() * 6.28) / i ** 1.25
    return y


def bell(f, d=1.6):
    n = int(SR * d * 2.2); t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * m ** 0.7 / d) for a, m in ((1, 1), (.45, 2.0), (.3, 2.76), (.12, 5.4))) * np.minimum(1, t / 0.002)


def harp(f, d=1.2):
    n = int(SR * d * 2.5); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (1 + k * .8) / d) / k ** 1.1 for k in range(1, 9) if f * k < 9000) * np.minimum(1, t / 0.003)


ONE = {}


def one(name):
    if name in ONE:
        return ONE[name]
    n = lambda s: int(SR * s)
    y = {
        'taiko': lambda: drum(120, 48, 0.28) * 1.0,
        'kick': lambda: drum(140, 50, 0.13, 0.25),
        'tom': lambda: drum(190, 92, 0.17) * 0.8,
        'snare': lambda: noise(n(.25), 900, 7000) * env(n(.25), .001, .05) + .5 * np.pad(drum(220, 180, .04, 0), (0, n(.25)))[:n(.25)],
        'hat': lambda: noise(n(.09), 6500, 15000) * env(n(.09), .001, .018) * 0.5,
        'shaker': lambda: noise(n(.14), 4500, 11000) * env(n(.14), .03, .03) * 0.45,
        'tick': lambda: (np.sin(2 * np.pi * 2450 * np.arange(n(.06)) / SR) * env(n(.06), .0005, .006) + .5 * noise(n(.06), 2500, 9000) * env(n(.06), .0005, .004)) * 0.7,
        'tock': lambda: (np.sin(2 * np.pi * 1750 * np.arange(n(.07)) / SR) * env(n(.07), .0005, .008) + .4 * noise(n(.07), 1500, 7000) * env(n(.07), .0005, .005)) * 0.7,
        'heart': lambda: drum(70, 44, 0.11, 0.02) * 1.0,
        'stamp': lambda: drum(160, 62, 0.07, .9) * 0.9,
        'clack': lambda: (noise(n(.2), 350, 2600) * env(n(.2), .001, .03) + .5 * np.pad(drum(110, 70, .05), (0, n(.2)))[:n(.2)]) * 0.6,
        'type': lambda: (noise(n(.05), 1800, 9000) * env(n(.05), .0005, .006) + .4 * noise(n(.05), 300, 900) * env(n(.05), .001, .01)) * 0.6,
        'drip': lambda: np.sin(2 * np.pi * np.cumsum(900 + 700 * np.linspace(0, 1, n(.12))) / SR) * env(n(.12), .002, .025) * 0.6,
        'ping': lambda: np.sin(2 * np.pi * 1180 * np.arange(n(2.2)) / SR) * env(n(2.2), .004, .5) * 0.5,
        'chain': lambda: sum(np.sin(2 * np.pi * f * np.arange(n(.3)) / SR) for f in (2310, 3170, 4480)) / 3 * env(n(.3), .001, .05) * 0.5,
        'wipe': lambda: noise(n(.5), 1500, 8000) * np.hanning(n(.5)) * 0.35,
        'pen': lambda: noise(n(.22), 3000, 10000) * np.hanning(n(.22)) * (1 + np.sin(2 * np.pi * 38 * np.arange(n(.22)) / SR)) * 0.3,
    }[name]()
    ONE[name] = y / (np.abs(y).max() + 1e-9)
    return ONE[name]


class Track:
    def __init__(self, L, beats, per, chords, tonic, mode):
        self.L, self.beats, self.per, self.chords, self.tonic, self.mode = L, beats, per, chords, tonic, mode
        self.bars = beats // per; self.T = L / beats           # 한 박의 길이 (표본 수)
        self.dry = np.zeros((L, 2)); self.send = np.zeros(L)

    def put(self, y, at, g=1.0, pan=0.0, wet=0.2):
        idx = (int(round(at)) + np.arange(len(y))) % self.L
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        np.add.at(self.dry, (idx, 0), y * g * l * 1.2); np.add.at(self.dry, (idx, 1), y * g * r * 1.2)
        np.add.at(self.send, idx, y * g * wet)

    def level(self, arr, b):
        """한 곡 안에서 소리가 들고 나는 꼴 (0~1). 처음과 끝이 이어진다"""
        x = b / self.bars
        pts = {'flat': [1, 1], 'build': [.25, .6, .85, 1, 1, .45, .75, 1, .25], 'waves': [.4, 1, .5, 1, .4], 'late': [0, 0, .5, .8, 1, 1, .6, .3, 0],
               'full': [.8, 1, 1, 1, .35, .8, 1, 1, .8], 'thin': [.5, .8, .3, .7, .5]}[arr]
        return float(np.interp(x, np.linspace(0, 1, len(pts)), pts))

    # 마디마다 되풀이되는 무늬: 'x'는 세게, 'o'는 여리게. 칸 수는 한 마디를 고르게 나눈 것. '|'로 마디를 잇는다
    def hits(self, name, pat, g=.3, arr='flat', pan=0.0, wet=.15, swing=0.0):
        pats = pat.split('|')
        for b in range(self.bars):
            p = pats[b % len(pats)]; lv = self.level(arr, b)
            if lv <= .02:
                continue
            for i, c in enumerate(p):
                if c == '.':
                    continue
                nm = name
                if name == 'clock':
                    nm = 'tick' if c == 'x' else 'tock'
                at = (b * self.per + (i + (swing if i % 2 else 0)) * self.per / len(p)) * self.T
                v = (1 if c == 'x' else .55) * (0.92 + .16 * RNG.random())
                self.put(one(nm), at, g * lv * v, pan, wet)

    def poly(self, name, count, g=.15, arr='flat', pan=0.0, wet=.25, off=0.0):
        """고리 전체를 count번으로 고르게 나눠 치는 소리 (박자와 어긋나는 시계)"""
        for i in range(count):
            at = (i + off) * self.L / count
            self.put(one(name), at, g * self.level(arr, at / self.L * self.bars), pan, wet)

    def scatter(self, name, count, g=.1, arr='flat', wet=.5, seed=5):
        r = np.random.default_rng(seed)
        for at in np.sort(r.random(count)) * self.L:
            self.put(one(name), at, g * (.4 + .6 * r.random()) * self.level(arr, at / self.L * self.bars), r.uniform(-.8, .8), wet)

    def notes(self, kind, pat, g=.12, octv=4, arr='flat', d=1.2, wet=.4, pan=0.0):
        """화음을 따라가는 가락: 무늬의 숫자 1·3·5·8은 밑음·셋째·다섯째·한 옥타브 위"""
        pats = pat.split('|'); cache = {}
        for b in range(self.bars):
            r, th, ok = self.chords[b]; lv = self.level(arr, b); p = pats[b % len(pats)]
            if lv <= .02:
                continue
            for i, c in enumerate(p):
                if c == '.' or (c == '3' and not ok):
                    continue
                s = {'1': 0, '3': th, '5': 7, '8': 12, '0': 15 if th == 3 else 16}[c]
                f = hz(r, octv) * 2 ** (s / 12); k = (kind, round(f, 2))
                if k not in cache:
                    cache[k] = bell(f, d) if kind == 'bell' else harp(f, d) if kind == 'harp' else self.stab(f, d)
                    cache[k] = cache[k] / (np.abs(cache[k]).max() + 1e-9)
                self.put(cache[k], (b * self.per + i * self.per / len(p)) * self.T, g * lv, pan + .25 * np.sin(i * 2.1), wet)

    def stab(self, f, d):
        n = int(SR * d * 3)
        return eq(saw(f, n) + .7 * saw(f * 1.004, n), SR, hi=900 + f * 2) * env(n, .006, d)

    def sustain(self, g=.1, octv=3, arr='flat', trem=0, hi=1400, fifth=True, third=False, drone=False, wet=.35):
        """활로 긋는 낮은 소리. trem: 한 박에 떠는 횟수, drone: 화음과 상관없이 으뜸음만"""
        y = np.zeros(self.L); bl = self.per * self.T
        for b in range(self.bars):
            r, th, ok = self.chords[b]
            if drone:
                r = self.tonic
            fs = [hz(r, octv)] + ([hz(r, octv) * 2 ** (7 / 12)] if fifth else []) + ([hz(r, octv) * 2 ** (th / 12)] if third and ok else [])
            n = int(bl * 1.12); e = np.minimum(1, np.minimum(np.arange(n) / (bl * .1), (n - np.arange(n)) / (bl * .12)))
            s = sum(saw(f * k, n, 10) for f in fs for k in (1, 1.0035)) * e * self.level(arr, b)
            idx = (int(b * bl) + np.arange(n)) % self.L; np.add.at(y, idx, s)
        y = eq(y, SR, lo=45, hi=hi)
        if trem:
            t = np.arange(self.L) / self.T; y *= .55 + .45 * np.cos(2 * np.pi * trem * t) ** 1
        y /= np.sqrt((y ** 2).mean()) + 1e-9
        self.dry += (y * g)[:, None] * .8; self.send += y * g * wet

    def air(self, kind, g=.05):
        """고리 전체에 깔리는 바깥 소리"""
        L = self.L; t = np.arange(L) / L * 2 * np.pi
        D = L / SR; sw = lambda sec, p=0.0: .5 + .5 * np.sin(t * max(1, round(D / sec)) + p)
        for ch in (0, 1):
            n = lambda lo, hi: (lambda z: z / np.sqrt((z ** 2).mean()))(noise(L, lo, hi))
            if kind == 'wind':
                y = n(250, 900) * (.25 + .75 * sw(11, ch) ** 2) + .4 * n(900, 2600) * sw(7, 1 + ch) ** 3
            elif kind == 'sea':
                y = n(120, 1300) * (.15 + sw(9, ch * .6) ** 3) + .35 * n(2000, 7000) * sw(9, ch * .6 - .7) ** 5
            elif kind == 'rain':
                y = n(1500, 9000) * (.8 + .2 * sw(13, ch)) + .4 * n(200, 700)
            elif kind == 'under':
                y = n(50, 260) * (.5 + .5 * sw(12, ch))
            elif kind == 'hiss':
                y = n(3500, 9000) * (.2 + sw(6, ch) ** 4)
            elif kind == 'dust':
                z = np.zeros(L); k = RNG.integers(0, L, int(D * 7)); z[k] = RNG.standard_normal(len(k)) * 40; y = eq(z, SR, 900, 6000) * 3 + .25 * n(300, 5000)
            self.dry[:, ch] += y * g

    def swell(self, every=8, g=.12, seed=2):
        """몇 마디마다 한 번, 거꾸로 부풀어 오르는 소리"""
        for b in range(every - 1, self.bars, every):
            n = int(self.per * self.T); z = noise(n, 400, 5200) * (np.linspace(0, 1, n) ** 3)
            self.put(z / 3, b * self.per * self.T, g, 0, .3)


def seam(x, N, per, bars):
    """긴 곡에서 이어 붙이기 좋은 bars마디를 고른다 (끝 뒤에 올 소리가 처음과 가장 닮은 자리)"""
    bl = len(x) / (N / per); C = chroma(x, 60, 3000); C = C / (C.sum(1, keepdims=True) + 1e-9); fr = len(C) / len(x)
    E = np.sqrt(np.convolve(x ** 2, np.ones(2048) / 2048, 'same'))
    best = None; total = N // per
    for b in range(0, total, 4):
        p, q = int(b * bl), int((b + bars) * bl) % len(x)
        w = int(bl * 1.0)
        a = C[(np.arange(int(p * fr), int((p + w) * fr) + 1)) % len(C)].mean(0); c = C[(np.arange(int(q * fr), int((q + w) * fr) + 1)) % len(C)].mean(0)
        ea, ec = E[(p + np.arange(0, w, 500)) % len(x)].mean(), E[(q + np.arange(0, w, 500)) % len(x)].mean()
        # 중간이 너무 조용하지 않은 쪽
        lvl = E[(p + np.arange(0, int(bars * bl), 4000)) % len(x)].mean()
        s = np.abs(a - c).sum() + .5 * abs(np.log(ea / (ec + 1e-6) + 1e-6)) - .6 * lvl / (E.mean() + 1e-9)
        if best is None or s < best[0]:
            best = (s, b)
    s0 = int(best[1] * bl); n = int(round(bars * bl)); f = int(bl / per / 2)
    idx = (s0 + np.arange(n + f)) % len(x); y = x[idx].copy(); r = np.linspace(0, 1, f)
    y[:f] = y[:f] * np.sin(r * np.pi / 2) + y[n:n + f] * np.cos(r * np.pi / 2)
    return y[:n]


def render(name, src, tempo=1.0, semi=0, bars=None, harm=1.0, perc=1.0, lo=None, hi=None, tilt=0.0, wet=.2, size=2.2, gate=None, flip=False, echo=None, swallow=None,
           mix=1.0, rms=-16.5, layers=()):
    global RNG
    RNG = np.random.default_rng(abs(hash_(name)))
    N, per = BEATS[src]; x = load(find(src))
    if bars and bars < N // per:
        x = seam(x, N, per, bars); N = bars * per
    # 받은 곡은 모두 첫 박에서 시작한다. 늘이면서 밀린 만큼만 되돌린다
    ph0 = phase(x, N) / tempo; x = stretch(x, tempo, semi)
    L2 = len(x); pad = (-L2) % 512
    if pad:                                          # STFT 칸에 맞춰 아주 조금 늘린다 (0.02초 아래)
        x = np.interp(np.linspace(0, L2, L2 + pad, endpoint=False), np.arange(L2 + 1), np.append(x, x[0]))
    bt = len(x) / LO / N; ph = (phase(x, N) - ph0 + bt / 2) % bt - bt / 2; x = np.roll(x, -int(round(ph * LO)))
    h, p = hpss(x)
    tonic, mode, chords = harmony(h, N // per)
    if flip:                                         # 가락만 마디째 거꾸로
        bl = len(h) / (N // per); h = np.concatenate([h[int(round(b * bl)):int(round((b + 1) * bl))][::-1] for b in range(N // per)])
        m = int(.012 * LO)
        for b in range(N // per):
            c = int(round(b * bl)); i = (c + np.arange(-m, m)) % len(h); h[i] *= np.abs(np.linspace(-1, 1, 2 * m))
    L = len(x) * 2; tk = Track(L, N, per, chords, tonic, mode)
    h, p = up(h, L), up(p, L)
    if gate:                                         # 길게 끄는 소리를 잘게 끊는다: (한 박에 몇 번, 깊이, 얼마나 짧게)
        div, dep, duty = gate; t = (np.arange(L) / tk.T * div) % 1
        g = np.clip(np.minimum(t / .06, (duty - t) / .18 + 1), 0, 1); h = h * (1 - dep + dep * g) * (1 + dep * .5)
    y = h * harm + p * perc
    if echo:                                         # (박, 세기): 같은 소리가 어긋나 겹친다
        bt, g = echo; d = int(round(bt * tk.T)); y = y + g * np.roll(y, d) + g * g * np.roll(y, 2 * d)
    y = eq(y, SR, lo, hi, tilt)
    if swallow:                                      # 몇 마디마다 소리가 삼켜졌다 돌아온다
        bl = tk.per * tk.T; dull = eq(y, SR, None, 260) * .8; m = np.zeros(L)
        for b in range(swallow - 1, tk.bars, swallow):
            s = int(b * bl); k = int(bl); m[(s + np.arange(k)) % L] = np.minimum(1, np.minimum(np.arange(k) / (bl * .35), (k - np.arange(k)) / (bl * .03)))
        y = y * (1 - m) + dull * m
    y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * .15 * mix
    side = room(y, size, 4200, seed=7)
    out = np.stack([y, y], 1) * (1 - wet * .35) + side * wet
    for ly in layers:
        fn, *a = ly; kw = a.pop() if a and isinstance(a[-1], dict) else {}
        getattr(tk, fn)(*a, **kw)
    add = (tk.dry + room(tk.send, size, 5000, seed=9)) * {'b': .58, 'q': 1.7}.get(name[4], 1)
    ratio = 20 * np.log10(np.sqrt((add ** 2).mean()) / (np.sqrt((out ** 2).mean()) + 1e-9) + 1e-9)   # 얹은 소리가 바탕보다 얼마나 작은가
    out = out + add
    out = eq(out, SR, 32)
    # 크기 맞추기: 다른 곡과 비슷한 크기로, 튀는 데는 둥글게
    tg = 10 ** (rms / 20)
    for _ in range(3):
        out = out * tg / np.sqrt((out ** 2).mean()); a = np.abs(out); k = .72
        out = np.where(a > k, np.sign(out) * (k + (1 - k) * np.tanh((a - k) / (1 - k))), out)
    return out, dict(N=N, per=per, tonic=tonic, mode=mode, ok=sum(c[2] for c in chords), T=tk.T, ratio=ratio, ph=ph * 1000)


def hash_(s):
    v = 7
    for c in s:
        v = (v * 131 + ord(c)) % 2 ** 31
    return v


def save(name, y, kbps=96):
    p = os.path.join(BGM, name + '.mp3')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'libmp3lame', '-b:a', f'{kbps}k', '-map_metadata', '-1', p],
                   input=y.astype(np.float32).tobytes(), check=True)
    return p


def job(name):
    from remix_list import LIST
    kw = dict(LIST[name]); src = kw.pop('src')
    y, info = render(name, src, **kw); p = save(name, y, 96 if name[4] == 'b' else 80)
    a = np.abs(y)
    return f"{name:28s} {len(y) / SR:6.1f}s {os.path.getsize(p) / 1e6:4.2f}MB {60 * SR / info['T']:5.1f}박/분 조{info['tonic']}{'단' if info['mode'] == 3 else '장'} 화음{info['ok']}/{info['N'] // info['per']} 최대{a.max():.2f} 얹음{info['ratio']:+.0f}dB 박{info['ph']:+.0f}ms 이음새{np.abs(y[0] - y[-1]).max() / (np.abs(np.diff(y[:, 0])).max() + 1e-9):.2f}"


if __name__ == '__main__':
    sys.path.insert(0, HERE)
    from multiprocessing import Pool
    from remix_list import LIST
    todo = sys.argv[1:] or [n for n in LIST if not os.path.exists(os.path.join(BGM, n + '.mp3'))]
    with Pool(4) as P:
        for r in P.imap_unordered(job, todo):
            print(r, flush=True)
