# 중요한 장면 그림(키 그림) 도구. 576x180으로 그려 3배로 저장한다 (16:5, 보통 장면보다 크고 세밀하다).
# 덩어리는 solid()로 그린다: 실루엣을 부풀려 만든 높이에서 면의 방향을 구하고, 빛 방향대로 색 단계를 골라 점묘로 찍는다.
import numpy as np
from PIL import Image, ImageDraw
from pxlib import Canvas, hexc, BAYER4

KW, KH = 576, 180


def ramp(*hexes): return np.array([hexc(h) for h in hexes])


class Key(Canvas):
    def __init__(s, seed=1, sun=(-.5, -.7), rimdir=(.8, -.3), rimcol='ffffff', rimk=.6):
        super().__init__(KW, KH, seed)
        s.th = np.tile(BAYER4, (KH // 4 + 1, KW // 4 + 1))[:KH, :KW]
        s.sun, s.rimdir, s.rimcol, s.rimk = sun, rimdir, hexc(rimcol), rimk

    # ---- 모양
    def curve(s, pts, width):
        """굵기가 변하는 부드러운 선. pts: [(x, y, 굵기 배율)]"""
        p = np.array([(*q, 1.0)[:3] if len(q) == 2 else q for q in pts], float)
        t = np.linspace(0, len(p) - 1, 40 * len(p)); i = np.clip(t.astype(int), 0, len(p) - 2); f = (t - i)[:, None]
        pp = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); a, b, c, d = pp[i], pp[i + 1], pp[i + 2], pp[i + 3]
        q = .5 * ((2 * b) + (-a + c) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (-a + 3 * b - 3 * c + d) * f ** 3)
        m = Image.new('L', (s.w, s.h), 0); dr = ImageDraw.Draw(m)
        for x, y, k in q:
            r = max(.5, width * k / 2); dr.ellipse([x - r, y - r, x + r, y + r], fill=255)
        return np.array(m) > 127

    def ell(s, cx, cy, rx, ry, ang=0):
        a = np.deg2rad(ang); dx, dy = s.X - cx, s.Y - cy
        return ((dx * np.cos(a) + dy * np.sin(a)) / rx) ** 2 + ((-dx * np.sin(a) + dy * np.cos(a)) / ry) ** 2 <= 1

    # ---- 칠
    def tones(s, mask, v, rp, spread=1.0, a=1.0, glow=0):
        """v(0~1)를 색 단계 rp에 점묘로 옮긴다"""
        n = len(rp); k = np.clip(np.floor(np.clip(v, 0, .999) * n + s.th * spread), 0, n - 1).astype(int)
        col = rp[k]; am = (mask * a)[..., None]
        s.rgb = s.rgb * (1 - am) + col * am; s.emis *= 1 - am
        if glow: s.emis += col * am * glow

    def solid(s, mask, rp, puff=6, tex=0, texs=(6, 6), seed=1, base=.42, k=.75, rim=None, line=.45, sun=None, flat=0):
        """빛을 받은 덩어리. puff: 둥근 정도, tex: 거친 정도, line: 윤곽선 어둡기"""
        m = mask.astype(float); h = np.zeros_like(m)
        for r in {max(1, puff // 3), puff}: h += np.minimum(s.blur(m, r, 2), 1) * r
        h *= m
        if tex: h = h + s.noise(*texs, 3, seed=seed) * tex * m
        gy, gx = np.gradient(h); L = np.array(sun or s.sun); z = 1.0
        nn = np.sqrt(gx ** 2 + gy ** 2 + z * z); d = (-gx * L[0] - gy * L[1] + z * .35) / nn
        v = base + k * (d - .35) * (1 - flat)
        s.tones(mask, v, rp)
        if line:
            inn = mask & np.roll(mask, 1, 0) & np.roll(mask, -1, 0) & np.roll(mask, 1, 1) & np.roll(mask, -1, 1)
            e = mask & ~inn; s.rgb = np.where(e[..., None], s.rgb * (1 - line), s.rgb)
        rk = s.rimk if rim is None else rim
        if rk:
            dx, dy = int(np.sign(s.rimdir[0])), int(np.sign(s.rimdir[1]))
            e = mask & ~np.roll(np.roll(mask, -dy, 0), -dx, 1)
            s.rgb = np.where(e[..., None], s.rgb * (1 - rk) + s.rimcol * rk, s.rgb)
        return h

    def paint(s, mask, col, a=1.0, glow=0):
        c = hexc(col) if isinstance(col, str) else np.array(col); am = (mask * a)[..., None]
        s.rgb = s.rgb * (1 - am) + c * am; s.emis = s.emis * (1 - am) + c * am * glow

    def add(s, field, col, k=1.0):
        s.rgb = s.rgb + np.clip(field, 0, None)[..., None] * hexc(col) * k

    def mul(s, field): s.rgb = s.rgb * np.clip(field, 0, 2)[..., None]

    # ---- 하늘·공기
    def sky(s, stops): s.rgb[:] = s.vgrad([(y, hexc(c)) for y, c in stops]); s.emis[:] = 0

    def clouds(s, dark, light, y0, y1, sx=90, sy=16, cut=.5, seed=1, a=.9, lift=2):
        n = s.noise(sx, sy, 4, seed=seed); band = np.clip((s.Y - y0) / max(1, (y1 - y0) * .25), 0, 1) * np.clip((y1 - s.Y) / max(1, (y1 - y0) * .35), 0, 1)
        d = np.clip((n * (.6 + .4 * band) - cut * (1.15 - .15 * band)) * 7, 0, 1) * (band > 0)
        up = np.clip((n - np.roll(n, -lift, 0)) * 14 + .45, 0, 1)
        s.tones(d > .05, up, ramp(dark, *(_mix(dark, light, t) for t in (.35, .7)), light), a=np.clip(d * a, 0, 1))

    def stars(s, n, y1, seed=1):
        r = np.random.default_rng(seed)
        for x, y, b in zip(r.integers(0, KW, n), (r.random(n) ** 1.3 * y1).astype(int), r.random(n)): s.rgb[y, x] = s.rgb[y, x] * .3 + np.array([.9, .94, 1]) * (.35 + .65 * b)

    def fog(s, col, y0, y1, a=.6, sx=120, sy=14, seed=1, floor=.25):
        n = s.noise(sx, sy, 3, seed=seed); b = np.clip((s.Y - y0) / max(1, (y1 - y0)), 0, 1)
        k = np.clip((n - .3) * 1.9 + floor, 0, 1) * b * a; s.rgb = s.rgb * (1 - k[..., None]) + hexc(col) * k[..., None]; s.emis *= (1 - k[..., None])

    def shaft(s, pts, col, k=.3, soft=5):
        s.add(s.blur(s.poly(pts).astype(float), soft, 2), col, k)

    def halo(s, x, y, r, col, k=.5, p=2, sq=1.0): s.add(np.clip(1 - np.hypot(s.X - x, (s.Y - y) * sq) / r, 0, 1) ** p, col, k)

    def rain(s, n, seed=1, col='c8d8f0', ln=(5, 12), slope=.25, a=.35, box=None):
        r = np.random.default_rng(seed); x0, y0, x1, y1 = box or (-20, -10, KW + 20, KH)
        m = Image.new('L', (KW, KH), 0); d = ImageDraw.Draw(m)
        for _ in range(n):
            x, y, l = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(*ln); d.line([(x, y), (x - l * slope, y + l)], fill=int(120 + 135 * r.random()))
        k = np.array(m) / 255 * a; s.rgb = s.rgb * (1 - k[..., None]) + hexc(col) * k[..., None]

    def motes(s, n, box, cols, seed=1, size=(1, 1), glow=.6):
        r = np.random.default_rng(seed); x0, y0, x1, y1 = box
        for _ in range(n):
            x, y, w = r.uniform(x0, x1), r.uniform(y0, y1), int(r.integers(size[0], size[1] + 1)); m = s.rect(x, y, x + w, y + max(1, w - int(r.integers(0, 2)))); s.paint(m, cols[int(r.integers(len(cols)))], .9, glow)

    def water(s, y0, deep, mid, lightc, y1=KH, mirror=.45, seed=4, wob=3, clear=.0):
        """위 그림이 비치는 물. y0가 수면"""
        y = np.arange(KH); src = np.clip(2 * y0 - y - 1, 0, KH - 1).astype(int)
        n = s.noise(26, 1.6, 2, seed=seed); dx = ((n - .5) * wob * (1 + (s.Y - y0) / 26)).astype(int); xs = np.clip(s.X.astype(int) + dx, 0, KW - 1)
        refl = s.rgb[np.repeat(src[:, None], KW, 1), xs]; m = s.rect(0, y0, KW, y1)
        g = s.vgrad([(y0, hexc(mid)), (y1, hexc(deep))]); w = g * (1 - mirror) + refl * mirror
        s.rgb = np.where(m[..., None], w, s.rgb); s.emis = np.where(m[..., None], 0, s.emis)
        g2 = m & (s.noise(20, 1.2, 2, seed=seed + 1) > .66 - .05 * clear); s.paint(g2, lightc, .5)

    # ---- 마무리
    def finish(s, path, ncolors=200, vig=.35, glow=(9, .8, 3, .55), dither=.03):
        s.rgb = s.rgb + s.blur(s.emis, glow[0]) * glow[1] + s.blur(s.emis, glow[2]) * glow[3]
        v = 1 - vig * np.clip(np.hypot((s.X - KW / 2) / (KW * .62), (s.Y - KH / 2) / (KH * .78)) - .55, 0, 1) ** 1.4 * 1.6; s.mul(v)
        img = np.clip(s.rgb, 0, 1); im8 = (img * 255).astype(np.uint8)
        # 색을 고를 때 넓은 배경색에 작은 색(머리, 금장식)이 먹히지 않게, 색마다 넓이의 제곱근만큼만 센다
        q, idx, n = np.unique((im8 >> 3).reshape(-1, 3).astype(int) @ [1024, 32, 1], return_inverse=True, return_counts=True)
        mean = np.stack([np.bincount(idx.ravel(), im8.reshape(-1, 3)[:, c]) / n for c in range(3)], 1)[n > 5]; n = n[n > 5]
        px = np.repeat(mean, np.ceil(np.sqrt(n)).astype(int), 0).astype(np.uint8); base = Image.fromarray(np.resize(px, (len(px) // 64 + 1, 64, 3)))
        q = base.quantize(ncolors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); n = len(q.getcolors(256))
        own = [tuple(int(v * 255) for v in c) for rp in (GREEN, NAVY[1:], WHITE[1:]) for c in rp]                                      # 두 사람의 머리·옷 색은 어떤 조명에서도 남긴다
        pal = Image.new('P', (1, 1)); pal.putpalette((q.getpalette()[:n * 3] + [v for c in own for v in c] + [0] * 768)[:768])
        d = np.clip(img + s.th[..., None] * dither, 0, 1)
        out = Image.fromarray((d * 255).astype(np.uint8)).quantize(palette=pal, dither=Image.Dither.NONE)
        out.resize((KW * 3, KH * 3), Image.NEAREST).save(path)
        return out


def _mix(a, b, t):
    c = hexc(a) * (1 - t) + hexc(b) * t; return '%02x%02x%02x' % tuple(int(round(v * 255)) for v in c)


# ---- 두 사람 (뒷모습·옆모습). (x, y)는 발밑, h는 키
def _pts(x, y, k, flip, pts): return [(x + (-a if flip else a) * k, y - b * k) for a, b in pts]


NAVY = ramp('0b1022', '16203c', '24345c', '35497a', '4d66a0')
COAT = ramp('07070c', '101018', '1c1c28', '2c2c3c', '46465c')
GREEN = ramp('153a26', '22603c', '349055', '55b878', '8ce0a0')
WHITE = ramp('7c7f98', 'a8abc4', 'd0d2e2', 'eeeef6', 'ffffff')
SKIN = ramp('6e4a40', 'a87862', 'd8a88c', 'f0ccb0', 'ffe8d4')
STEEL = ramp('2a3040', '56607a', '8e9ab4', 'ccd6e8', 'ffffff')


def taeha(s, x, y, h=64, flip=False, pose='ready'):
    """강태하 뒷모습: 녹색 머리, 관리국 남색 점퍼, 장검. pose: ready(칼을 뽑아 비스듬히) / low(칼집째) / up(머리 위로)"""
    k = h / 100; P = lambda *p: s.poly(_pts(x, y, k, flip, p)); r = s.rimk
    s.solid(P((-13, 0), (-4, 0), (-1, 26), (0, 46), (-12, 46), (-15, 24)), COAT, 3, rim=r * .6)
    s.solid(P((3, 0), (14, 0), (14, 24), (12, 46), (-1, 46), (2, 24)), COAT, 3, rim=r * .6)
    s.solid(P((-16, 0), (-3, 0), (-4, 6), (-13, 7)) | P((3, 0), (17, 0), (14, 7), (4, 6)), ramp('050508', '101016', '22222c'), 2)
    if pose == 'up': s.solid(P((9, 76), (17, 70), (30, 92), (24, 97)), NAVY, 3)
    s.solid(P((-15, 42), (14, 42), (17, 60), (17, 76), (9, 83), (-9, 83), (-17, 76), (-17, 58)), NAVY, 5, tex=1.2, seed=3)
    s.paint(P((-13, 66), (13, 66), (13, 69), (-13, 69)), 'dce6f4', .85)          # 등판 반사띠
    s.paint(P((-15, 42), (14, 42), (14, 45), (-15, 45)), '0a0c16', .8)
    if pose == 'ready':
        s.solid(P((11, 78), (18, 73), (27, 55), (21, 51)), NAVY, 3); s.solid(P((-11, 79), (-18, 74), (-12, 56), (-5, 58)), NAVY, 3)
        blade(s, *_pts(x, y, k, flip, [(23, 53)])[0], *_pts(x, y, k, flip, [(70, 30)])[0], k)
    elif pose == 'up':
        s.solid(P((-9, 79), (-17, 74), (6, 92), (13, 97)), NAVY, 3); blade(s, *_pts(x, y, k, flip, [(26, 95)])[0], *_pts(x, y, k, flip, [(-22, 128)])[0], k)
    else:
        s.solid(P((11, 78), (18, 73), (20, 48), (13, 47)), NAVY, 3); s.solid(P((-11, 79), (-18, 74), (-20, 48), (-13, 47)), NAVY, 3)
        s.solid(P((12, 52), (16, 55), (40, 18), (36, 15)), ramp('12141e', '262a3a', '4a5068'), 2); s.paint(P((7, 60), (10, 63), (16, 55), (12, 52)), 'b8865a')
    s.solid(P((-5, 80), (5, 80), (5, 87), (-5, 87)), SKIN, 2, rim=0)
    s.solid(s.ell(x, y - 92 * k, 9.6 * k, 10.4 * k) | P((-9, 88), (-7, 80), (-3, 84), (0, 79), (3, 84), (7, 80), (9, 88)) | P((-10, 96), (-12, 88), (-6, 86)) | P((10, 96), (12, 89), (6, 86)) | P((-3, 101), (1, 105), (5, 101)), GREEN, 4, tex=1.6, texs=(3, 5), seed=8, base=.55, rim=.35)


def hanryeong(s, x, y, h=68, flip=False, pose='hand', wind=1.0, COAT=COAT, LEG=COAT):
    """신한령 뒷모습: 백발, 바람에 날리는 긴 검은 코트. pose: hand(한 손을 앞으로) / pocket(주머니에 손)"""
    k = h / 100; P = lambda *p: s.poly(_pts(x, y, k, flip, p)); w = 18 * wind
    s.solid(P((-9, 0), (-2, 0), (0, 30), (-9, 30)) | P((2, 0), (10, 0), (9, 30), (1, 30)), LEG, 3, rim=.2)
    s.solid(P((-14, 74), (14, 74), (13, 48), (16, 26), (12, 11), (3, 14), (-2, 9), (-12 - w * .5, 12), (-20 - w, 17), (-15 - w * .3, 34), (-13, 50)), COAT, 6, tex=2.4, texs=(4, 14), seed=5)
    s.solid(P((-15, 60), (15, 60), (16, 76), (8, 84), (-8, 84), (-16, 76)), COAT, 5)
    s.paint(P((-14, 49), (14, 49), (14, 51), (-14, 51)), '000004', .6)
    if pose == 'hand':
        s.solid(P((10, 79), (17, 73), (40, 71), (40, 77), (18, 82)), COAT, 3); s.solid(P((40, 71), (46, 71), (49, 75), (44, 78), (40, 77)), SKIN, 2)
    else: s.solid(P((11, 79), (18, 73), (21, 50), (13, 46)), COAT, 3)
    s.solid(P((-11, 79), (-18, 73), (-21, 50), (-13, 46)), COAT, 3)
    s.solid(P((-7, 80), (7, 80), (8, 88), (-8, 88)), COAT, 2)
    s.solid(s.ell(x, y - 93 * k, 9.4 * k, 10 * k) | P((-9, 90), (-11, 80), (-4, 84), (0, 79), (4, 84), (9, 80), (9, 90)) | P((-9, 96), (-14 - w * .2, 92), (-9, 88)), WHITE, 4, tex=1.6, texs=(3, 6), seed=6, base=.62)


def blade(s, x0, y0, x1, y1, k, glow=.25):
    """장검: 감개를 덧감은 자루 + 코등이 + 날"""
    dx, dy = x1 - x0, y1 - y0; n = np.hypot(dx, dy); ux, uy = dx / n, dy / n; w = max(1.0, 1.7 * k)
    s.paint(s.line([(x0 - ux * 12 * k, y0 - uy * 12 * k), (x0 + ux * 2 * k, y0 + uy * 2 * k)], max(2, int(3.2 * k))), 'b8865a'); s.paint(s.line([(x0 - uy * 5 * k, y0 + ux * 5 * k), (x0 + uy * 5 * k, y0 - ux * 5 * k)], max(1, int(2.4 * k))), 'd8c8a0')
    s.paint(s.poly([(x0 - uy * w, y0 + ux * w), (x0 + uy * w, y0 - ux * w), (x1 + uy * w * .6 - ux * 3, y1 - ux * w * .6 - uy * 3), (x1, y1), (x1 - uy * w * .6 - ux * 4, y1 + ux * w * .6 - uy * 4)]), 'aebcd4', 1, glow * .5)
    s.paint(s.line([(x0 + uy * w * .6, y0 - ux * w * .6), (x1, y1)], 1), 'ffffff', 1, glow)


def person(s, x, y, h, rp, hair='1c1a20', skin='e0b898', flip=False, arm=None, long=False):
    """곁의 사람들 (작게, 뒷모습이나 실루엣)"""
    k = h / 100; P = lambda *p: s.poly(_pts(x, y, k, flip, p)); hr = ramp(_mix(hair, '000000', .5), hair, _mix(hair, 'ffffff', .35))
    s.solid(P((-10, 0), (-2, 0), (0, 46), (-11, 46)) | P((2, 0), (11, 0), (11, 46), (0, 46)), COAT, 2, rim=.2)
    s.solid(P((-12, 40 if not long else 14), (12, 40 if not long else 14), (15, 76), (8, 83), (-8, 83), (-15, 76)), rp, 4)
    if arm: s.solid(P((9, 80), (15, 74), (arm[0] + 2, arm[1] - 5), (arm[0], arm[1])), rp, 2)
    s.solid(s.ell(x, y - 91 * k, 8.5 * k, 9.5 * k), ramp(_mix(skin, '000000', .45), skin, _mix(skin, 'ffffff', .3)), 3); s.solid(s.ell(x, y - 94 * k, 9.2 * k, 8 * k), hr, 3)


def seated(s, x, y, h, who):
    """플라스틱 의자에 앉은 뒷모습. (x, y)는 의자 다리 끝, h는 앉은 키"""
    k = h / 100; P = lambda *p: s.poly(_pts(x, y, k, False, p)); body, hair = (NAVY, GREEN) if who == 'taeha' else (COAT, WHITE); ch = ramp('16244a', '24407a', '3a62a8', '7a9ed8')
    s.solid(P((-20, 0), (-15, 0), (-14, 30), (-19, 30)) | P((15, 0), (20, 0), (19, 30), (14, 30)), ch, 2)
    s.solid(P((-20, 26), (20, 26), (20, 72), (13, 84), (-13, 84), (-20, 72)), body, 8, tex=1.2, seed=3 if who == 'taeha' else 5)
    if who == 'taeha': s.paint(P((-17, 63), (17, 63), (17, 67), (-17, 67)), 'dce6f4', .85)
    s.solid(P((-22, 22), (22, 22), (21, 50), (-21, 50)), ch, 4); s.paint(P((-13, 28), (13, 28), (13, 32), (-13, 32)) | P((-13, 37), (13, 37), (13, 41), (-13, 41)), '0e1630', .7)
    s.solid(P((-6, 82), (6, 82), (6, 90), (-6, 90)), SKIN if who == 'taeha' else body, 2, rim=0)
    s.solid(s.ell(x, y - 97 * k, 12 * k, 13 * k) | P((-11, 92), (-9, 83), (-4, 88), (0, 82), (4, 88), (9, 83), (11, 92)), hair, 5, tex=1.8, texs=(3, 6), seed=8, base=.58)
