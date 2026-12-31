# 본 게임 30챕터 장소 그림. 사용: python3 tools/pixel/scenes_main30.py <폴더> [이름 …]
# 색으로 묶는다: 상아빛 종이와 밤색 책장, 등잔의 금빛. 튀는 색은 교정 잉크의 주홍과 일곱 창의 색뿐. 위에는 언제나 하얀 것
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main29 import *
from scenes_main26 import ash, tcup, pot26
from scenes_main24 import chair
import kit
S30 = {}
def scene(f): S30[f.__name__] = f; return f
RED, PAP, PAP2, INK, WAL, WAL2, GLD, TEA_, GRD = 'd83c28', 'fbf1dc', 'ecdcbc', '2c2430', '7a4a2c', '4c2c1c', 'f2bc54', '2c6c78', 'e8ac94'
ASHC = dict(hair='a4a8b0', coat='24242c', legs='1a1a20', skin='ecd0ba')
for _k, _v in {
 'lb': dict(sky=[(0, 'fffdf6'), (60, 'f8e8cc'), (90, 'f0d8b0')], glow=(205, 4, 'ffffff', .4), moon=None, stars=0, cloud=('f8ecd8', 'ffffff'), haze='f4e4c4', amb=.80, ambc=(1.03, .99, .94), lamp='ffd890', win='ffe4a0'),
 'ld': dict(sky=[(0, 'f4f0ec'), (60, 'd8c4b4'), (90, 'b89c8c')], glow=(205, 4, 'ffffff', .4), moon=None, stars=0, cloud=('e8dcd4', 'ffffff'), haze='d8c4b4', amb=.74, ambc=(1.02, .97, .98), lamp='ffd890', win='ffe4a0'),
 'lw': dict(sky=[(0, 'ffffff'), (90, 'fbf6ec')], glow=(205, 10, 'ffffff', .4), moon=None, stars=0, cloud=('ffffff', 'ffffff'), haze='fffaf0', amb=.96, ambc=(1.0, 1.0, 1.0), lamp='fff8e8', win='fffaf0'),
}.items(): kit.TH[_k] = {**kit.TH['wd'], **_v}
# ---------------------------------------------------------------- 도구
def gridm(s, m, step=12, a=.6, c=GRD, dx=0, dy=0): s.fill(m & (((s.X.astype(int) + dx) % step == 0) | ((s.Y.astype(int) + dy) % step == 0)), hexc(c), a, lit=False)
def typeset(s, x0, y0, x1, y1, seed=1, gap=5, a=.85, c=INK, fade=0, cw=3):
    """벽에 찍힌 활자 줄: 닿소리 하나에 홀소리 하나, 가끔 받침. cw 3은 아주 작은 글자"""
    r = rnd(seed); y = y0; big = cw > 2; w = 4 if big else 2
    while y < y1:
        x = x0 + r.uniform(0, 2); end = x1 - r.uniform(0, (x1 - x0) * .4); q = a * (1 - fade * (y - y0) / max(1, y1 - y0)); X = lambda *b: s.fill(s.rect(*b), hexc(c), q, lit=False)
        while x < end:
            x = float(int(x))
            if r.random() > .2:
                p = int(r.integers(5))
                if not big: X(x, y, x + 2, y + 1); p > 1 and X(x, y + 1, x + 1, y + 2); p % 2 and X(x + 1, y + 1, x + 2, y + 2.4)
                else:
                    X(x, y, x + 2, y + 1); p in (0, 2, 4) and X(x, y, x + 1, y + 3); p in (0, 1, 3) and X(x, y + 2, x + 2, y + 3); p in (1, 2) and X(x + 1, y, x + 2, y + 3)
                    if p == 4: X(x, y + 2, x + 4, y + 3); X(x + 1.6, y + 3, x + 2.6, y + 4)
                    else: X(x + 3, y - 1, x + 4, y + 4); p in (0, 3) and X(x + 4, y + 1, x + 5, y + 2)
            x += w + 2 + (cw - 3) * .5
        y += max(gap, 6 if big else 3)
def strike(s, x0, y, x1, w=1, a=.95): s.fill(s.line([(x0, y), ((x0 + x1) / 2, y - .8), (x1, y + .4)], w), hexc(RED), a, lit=False)
def curl(s, x, y, k=1.0, w=2, c=RED, d=1, tag=False):
    """돼지꼬리: 뺄 것"""
    t = np.linspace(0, 1, 60); a = t * 2 * np.pi * 2.1; r = (1 - t) * 8 * k + 2 * k; P = [(x + d * (np.cos(q) * rr * .9 + z * 14 * k), y + np.sin(q) * rr - z * 5 * k) for q, rr, z in zip(a, r, t)]
    P = [(x - d * 16 * k, y + 9 * k), (x - d * 6 * k, y + 5 * k)] + P + [(x + d * 24 * k, y - 11 * k)]; s.fill(s.line(P, w + 2), hexc('ffffff'), .5, lit=False); s.fill(s.line(P, w), hexc(c), lit=False)
    if tag: X, Y = P[-1]; m = s.poly([(X, Y - 5 * k), (X + d * 15 * k, Y - 7 * k), (X + d * 15 * k, Y + 5 * k), (X, Y + 5 * k), (X - d * 3 * k, Y)]); s.fill(m, hexc('fff6e0'), lit=False); [s.fill(s.rect(min(X + d * 3 * k, X + d * 12 * k), Y - 3 * k + i * 3 * k, max(X + d * 3 * k, X + d * 12 * k), Y - 2 * k + i * 3 * k), hexc(RED), lit=False) for i in (0, 1)]
def hook30(s, x, y, k=1.0, w=2): P = [(x, y + 10 * k), (x, y - 4 * k), (x + 3 * k, y - 8 * k), (x + 8 * k, y - 7 * k), (x + 9 * k, y - 2 * k), (x + 5 * k, y)]; s.fill(s.line(P, w), hexc(RED), lit=False)
def arcs30(s, x, y, k=1.0, w=2): [s.fill(s.line([(x - 9 * k, y + q * 3 * k), (x - 4 * k, y + q * 8 * k), (x + 4 * k, y + q * 8 * k), (x + 9 * k, y + q * 3 * k)], w), hexc(RED), lit=False) for q in (-1, 1)]
def nib30(s, x, y, k=1.0, d=1, ink=True, a=1.0, white=0.0):
    """하늘의 펜촉: 손은 없다. 아주 오래된 은빛 촉, 끝에 붉은 잉크"""
    s.glowfill(ell(s, x, y - 14 * k, 9 * k, 18 * k), hexc('fff8e0'), .22 * a); L = lambda pts, c, aa=1: s.fill(s.poly([(x + d * u * k, y + v * k) for u, v in pts]), hexc(c), aa * a, lit=False)
    L([(0, 0), (-4.4, -10), (-3.4, -20), (3.8, -21), (4.8, -11)], '5c6470'); L([(0, 0), (-4.4, -10), (-3.4, -20), (0, -20.6), (.4, -10)], 'c8d0d8'); L([(-2.6, -19), (3, -20), (3.4, -26), (-2.4, -25)], 'a87c3c'); L([(-2.2, -25), (3.2, -26), (6.4, -48), (2.0, -48)], '3c2830'); L([(-2.2, -25), (0, -25.4), (3.6, -48), (2.0, -48)], '7c5460')
    s.fill(s.line([(x, y), (x + d * .3 * k, y - 11 * k)], 1), hexc(INK), a, lit=False); s.fill(s.disc(x + d * .3 * k, y - 11.6 * k, 1.1 * k), hexc(INK), a, lit=False); ink and s.fill(s.poly([(x, y + .8), (x - 1.6 * k, y - 4 * k), (x + 1.8 * k, y - 4.4 * k)]), hexc(RED), a, lit=False)
    white and s.fill(s.poly([(x + d * u * k, y + v * k) for u, v in ((-3.6, -20 + 18 * white), (4, -21 + 18 * white), (7, -50), (1.6, -50))]), hexc('ffffff'), .85, lit=False)
def white30(s, y=14, w=150, k=1.0, cx=205):
    """내려온 하얀 것: 볼 것이 없는 데"""
    n = s.noise(40, 6, 3, seed=int(y) + 11); m = ((s.X - cx) / w) ** 2 + (np.maximum(s.Y, 0) / (y * (1 + .5 * (n - .5)))) ** 2 < 1; s.fill(m, hexc('ffffff'), lit=False); s.fill(ell(s, cx, 0, w * 1.2, y * 1.6), hexc('ffffff'), .35 * k, lit=False); s.lamps.append((cx, 0, 190, hexc('ffffff'), .30 * k)); return m
BKS = ('c8503c', '2f6c80', 'dca040', '5a8458', '8c5484', 'ece0c8', '2c4458', 'b87c3c', '4c94a0', 'a83c48', 'e8c880')
def shelf30(s, x0, y0, x1, y1, seed=1, rh=15, wood=WAL, tilt=.2, pale=0.0):
    """책장 한 칸 한 칸에 층 이름이 적힌 책"""
    bar_(s, x0, y0, x1, y1, wood); r = rnd(seed); y = y0 + 2
    while y + rh - 2 < y1 + 1:
        s.fill(s.rect(x0 + 2, y, x1 - 2, y + rh - 3), hexc(WAL2) * .8); x = x0 + 3
        while x < x1 - 4:
            w = float(r.choice([2, 3, 3, 4, 5])); h = r.uniform(.62, .96) * (rh - 3); c = hexc(BKS[int(r.integers(len(BKS)))]); c = c * (1 - pale) + hexc('f8f4ec') * pale
            if r.random() < .06: x += w; continue
            if x + w > x1 - 3: break
            b = y + rh - 3
            if r.random() < tilt * .3 and x + w + 5 < x1 - 3: s.fill(s.poly([(x, b), (x + w, b), (x + w + 4, b - h * .9), (x + 4, b - h * .9)]), c * .95); x += w + 4.4; continue
            s.fill(s.rect(x, b - h, x + w - .5, b), c); s.fill(s.rect(x, b - h, x + .8, b), np.clip(c * 1.25, 0, 1)); w > 2.5 and s.fill(s.rect(x + .8, b - h * .78, x + w - 1, b - h * .62), hexc('f8e4b0'), .85); x += w
        s.fill(s.rect(x0, y + rh - 3, x1, y + rh - 1), np.clip(hexc(wood) * 1.24, 0, 1)); y += rh
    bar_(s, x0, y0 - 1, x1, y0 + 1.6, tuple(np.clip(hexc(wood) * 1.3, 0, 1))); bar_(s, x0, y0, x0 + 2, y1, tuple(hexc(wood) * 1.12)); bar_(s, x1 - 2, y0, x1, y1, tuple(hexc(wood) * .72))
def ladder30(s, x0, y0, x1, y1, w=9, n=9): [line_(s, [(x0 + d, y0), (x1 + d * .8, y1)], 2, 'b08048') for d in (0, w)]; [line_(s, [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n), (x0 + w + (x1 - x0) * i / n - .2 * w * i / n, y0 + (y1 - y0) * i / n)], 1, 'd8a868') for i in range(1, n)]
def lamp30(s, x, y, k=1.0, r=70, p=.6): line_(s, [(x, y - 26 * k), (x, y - 6 * k)], 1, '8a6840'); s.glowfill(ell(s, x, y, 3.4 * k, 4.4 * k), hexc('ffd880'), 1.0); s.fill(np.abs(np.hypot((s.X - x) / (4.6 * k), (s.Y - y) / (5.6 * k)) - 1) < .16, hexc('b08040')); s.lamps.append((x, y, r, hexc('ffd488'), p))
def pfloor(s, y, seed=1, c0='f0e0c0', c1='d8c096'):
    """종이를 붙인 바닥"""
    m = s.Y > y; s.fill(m, s.vgrad([(y, hexc(c1)), (H, hexc(c0))])); [line_(s, [(205 + i * 24, y), (205 + i * 62, H)], 1, 'c8a878', .55) for i in range(-9, 10)]; [bar_(s, 0, y + d, W, y + d + 1, 'cfae80', .5) for d in (5, 13, 24)]; r = rnd(seed)
    for _ in range(9): x, yy = r.uniform(0, W), r.uniform(y + 4, H); s.fill(s.poly([(x, yy), (x + 12, yy - 2), (x + 15, yy + 2), (x + 3, yy + 4)]), hexc('fffaf0'), .8); s.fill(s.line([(x + 4, yy + .6), (x + 11, yy)], 1), hexc('b8a48c'), .8)
CITY = (('1c2c54', '4c6ca4', 'ffe08c', '6cc4d8'), ('24204c', '6c4c8c', 'ffd070', 'ffffff'), ('181c44', '3c5c9c', 'ffc868', '5c94e0'), ('2c2c50', '8c5c7c', 'ffe0a0', 'e06848'), ('e8904c', 'ffd894', 'fff0c0', 'e0b060'), ('f4b868', 'ffeab8', 'fff4d0', 'ffffff'), ('78b8e0', 'd8f0f4', 'ffffff', 'f0c850'))
def cwin(s, x, y, w, h, i, on=True, flag=True, lightup=False, frame='8a5a34'):
    """창 하나에 도시 하나. 탑과 이불 조각 깃발"""
    a, b, wc, tc = CITY[i % 7]; bar_(s, x - 2, y - 2, x + w + 2, y + h + 2, frame); m = s.rect(x, y, x + w, y + h); s.fill(m, s.vgrad([(y, hexc(a)), (y + h, hexc(b))]), lit=False); r = rnd(300 + i); q = x
    while q < x + w: ww = r.uniform(3, 7); hh = r.uniform(.14, .42) * h; s.fill(s.rect(q, y + h - hh, q + ww - .5, y + h) & m, hexc(a) * (.55 if i < 4 else .78), lit=False); i < 4 and [s.fill(s.rect(q + 1, y + h - hh + 2 + j * 3, q + 2.2, y + h - hh + 3 + j * 3) & m, hexc(wc), lit=False) for j in range(int(hh / 3) - 1)]; q += ww
    tx = x + w * .5; s.fill(s.poly([(tx - w * .09, y + h), (tx + w * .09, y + h), (tx + w * .06, y + h * .22), (tx - w * .06, y + h * .22)]) & m, hexc(tc), lit=False); s.fill(s.poly([(tx, y + h), (tx + w * .09, y + h), (tx + w * .06, y + h * .22), (tx, y + h * .22)]) & m, hexc(tc) * .78, lit=False)
    if flag: line_(s, [(tx, y + h * .22), (tx, y + h * .06)], 1, 'fff8e8', 1, False); fc = ('f0b0a0', '8cc0d8', 'ffd890', 'cfe8c0', 'e8c0e0', 'ffffff', 'f8c8a0')[i]; s.fill(s.poly([(tx, y + h * .06), (tx + w * .26, y + h * .09), (tx + w * .24, y + h * .2), (tx, y + h * .18)]) & m, hexc(fc), lit=False)
    bar_(s, x + w / 2 - .5, y, x + w / 2 + .5, y + h, frame, .35); s.lamps.append((x + w / 2, y + h / 2, w * 1.3, hexc(b), .28)); lightup and (s.glowfill(s.disc(tx, y + h * .16, 4), hexc('fff4b0'), 1.6), s.lamps.append((tx, y + h * .2, 80, hexc('fff0b0'), .9)))
def stack30(s, x, y, w=46, h=52, seed=1, blank=True, topc='fffdf6'):
    """묶지 않은 원고: 사람 키만큼"""
    r = rnd(seed); yy = y
    while yy > y - h: d = r.uniform(-2.4, 2.4); t = r.uniform(1.6, 2.8); s.fill(s.rect(x - w / 2 + d, yy - t, x + w / 2 + d, yy), hexc(('fff8e8', 'f4e8d0', 'fffdf6', 'ecdec4')[int(r.integers(4))])); s.fill(s.rect(x - w / 2 + d, yy - .7, x + w / 2 + d, yy), hexc('c8b490'), .8); yy -= t
    m = poly_(s, [(x - w / 2, yy + 1), (x + w / 2, yy + 1), (x + w / 2 - 5, yy - 5), (x - w / 2 + 5, yy - 5)], topc, 1, False); blank or strike(s, x - w * .3, yy - 2, x + w * .3); return yy
def desk30(s, x, y, w=130, h=26, c='8c5630'): poly_(s, [(x - w / 2, y), (x + w / 2, y), (x + w / 2 + 8, y + 7), (x - w / 2 - 8, y + 7)], 'b87c48'); bar_(s, x - w / 2 - 8, y + 7, x + w / 2 + 8, y + 10, tuple(hexc(c) * .8)); [bar_(s, x + a, y + 10, x + a + 5, y + h, tuple(hexc(c) * .85)) for a in (-w / 2, w / 2 - 5)]; bar_(s, x - w / 2 + 5, y + 10, x + w / 2 - 5, y + 13, tuple(hexc(c) * .7))
def bframe(s, x, y, k=1.0, thread=False): [bar_(s, x + a * k, y - 22 * k, x + (a + 2.4) * k, y, '9c6434') for a in (-13, 11)]; bar_(s, x - 15 * k, y - 23 * k, x + 15 * k, y - 20 * k, 'c08a4c'); bar_(s, x - 16 * k, y - 2 * k, x + 16 * k, y, 'b07c44'); [line_(s, [(x + a * k, y - 20 * k), (x + a * k, y - 2 * k)], 1, 'ffffff' if thread else 'd8b888', .9 if thread else .35) for a in (-7, 0, 7)]
def scis30(s, x, y, k=1.0, a=0.0):
    c, n = np.cos(a), np.sin(a); R = lambda u, v: (x + (u * c - v * n) * k, y + (u * n + v * c) * k); [s.fill(s.poly([R(0, q * .6), R(20, q * 2.4), R(21, q * .8), R(0, -q * .6)]), hexc('d8e0e8' if q > 0 else 'a8b4c0'), lit=False) for q in (1, -1)]; [s.fill(np.abs(np.hypot(s.X - R(-6, q * 3)[0], s.Y - R(-6, q * 3)[1]) - 2.8 * k) < .9, hexc('c08a3c')) for q in (1, -1)]; s.fill(s.disc(*R(0, 0), 1), hexc('6c5c50'))
def hchair(s, x, y, k=1.0, c='4a2c20', num=False):
    """첫째 의자: 등받이가 높고 딱딱하다. y는 바닥"""
    bar_(s, x - 9 * k, y - 38 * k, x + 9 * k, y - 10 * k, tuple(hexc(c) * .8)); [bar_(s, x + a * k, y - 41 * k, x + (a + 2.4) * k, y, c) for a in (-10, 7.6)]; bar_(s, x - 9 * k, y - 38 * k, x + 9 * k, y - 34.6 * k, 'c08a4c'); [bar_(s, x + a * k, y - 33 * k, x + (a + 2) * k, y - 12 * k, 'a87440') for a in (-5, -1, 3)]; bar_(s, x - 10 * k, y - 12 * k, x + 10 * k, y - 9 * k, 'c08a4c')
def sit30(s, x, y, k, who):
    """의자에 앉은 사람 (앞모습). y는 앉은 자리"""
    fig(s, x, y + 3.0 * k, k, **{a: b for a, b in who.items() if a != 'sword'}); [(s.fill(s.rect(x + a * k, y - .6 * k, x + (a + 1.7) * k, y + 1.0 * k), hexc(who['legs']) * 1.25), s.fill(s.rect(x + (a + .2) * k, y + 1.0 * k, x + (a + 1.5) * k, y + 3.4 * k), hexc(who['legs']))) for a in (-1.8, .1)]
def room30(theme, seed, wins=True, top=16, on=(), floor=66, nibp=None):
    """둥근 제본실: 천장 없는 방, 원고지 하늘, 둘레의 일곱 창과 책장"""
    s = Scene(theme, seed); s.fill(ONE(), s.vgrad([(0, hexc('fffdf6')), (40, hexc(PAP)), (90, hexc(PAP2))])); gridm(s, s.Y < 44, 14, .55); white30(s, top, 160); X = lambda a: 205 + 232 * np.sin(a); A = np.linspace(-1.18, 1.18, 8)
    s.fill(s.Y > 18 + 10 * (1 - np.cos((s.X - 205) / 232)), hexc('d8b484') if theme != 'lw' else hexc('f8f4ec')); m = (s.Y > 18 + 10 * (1 - np.cos((s.X - 205) / 232))) & (s.Y < floor + 6); s.fill(m & (s.Y.astype(int) % 11 == 0), hexc('b88c5c'), .5); s.fill(np.abs(s.Y - (19 + 10 * (1 - np.cos((s.X - 205) / 232)))) < 1.6, hexc('a0703c'))
    for i, (a, b) in enumerate(zip(A[:-1], A[1:])):
        x0, x1 = X(a) + 5, X(b) - 5; c = 1 - np.cos((a + b) / 2); wins and cwin(s, x0, 25 + c * 7, x1 - x0, 32 - c * 3, i, True, True, i in on)
        i and bar_(s, X(a) - 2.4, 20 + 8 * (1 - np.cos(a)), X(a) + 2.4, floor + 2, WAL)
    fl = floor + 7 * (1 - np.sqrt(np.clip(1 - ((s.X - 205) / 330) ** 2, 0, 1))); m = s.Y > fl; s.fill(m, s.vgrad([(floor, hexc('c89c64')), (H, hexc('ecd4a4'))])); s.fill(m & ((np.hypot((s.X - 205) / 3.2, s.Y - 40).astype(int) % 9) == 0), hexc('a87c4c'), .5); s.fill(ell(s, 205, 92, 150, 15), hexc('fff4d8'), .4); return s
# ================================================================ 계단과 서가
@scene
def fin_stair():
    """종이 계단: 원고지 벽, 책등을 이은 난간, 활자가 박히고 펜촉이 줄을 긋는다"""
    s = Scene('lb', 9801); s.fill(ONE(), s.vgrad([(0, hexc('fffdf6')), (H, hexc('f0dcb4'))])); gridm(s, ONE(), 13, .6); white30(s, 12, 120, cx=300)
    typeset(s, 24, 20, 150, 60, 9802, 6, .9, fade=.2); [strike(s, x, y, x + w, 2) for x, y, w in ((30, 28, 40), (84, 40, 34), (26, 52, 60))]; typeset(s, 40, 9, 90, 13, 9803, 6, .8, RED, cw=3); nib30(s, 122, 41, 1.15, 1)
    n = 12
    for i in range(n): x0 = 118 + i * 21; y0 = 98 - i * 6.4; poly_(s, [(x0, y0), (W + 2, y0), (W + 2, y0 + 7), (x0, y0 + 7)], 'e4cc9c'); bar_(s, x0, y0 - 1.4, W, y0 + .6, 'fffaf0', 1, False); s.fill(s.rect(x0, y0 + .6, W, y0 + 6.4) & (s.X.astype(int) % 26 == 3), hexc('c8a878')); line_(s, [(x0, y0), (x0, y0 + 6.4)], 1, 'b8946a')
    r = rnd(9804); [(s.fill(s.poly([(150 + i * 13, 84 - i * 4 - 16), (161 + i * 13, 84 - i * 4 - 19.4), (161 + i * 13, 84 - i * 4 - 12), (150 + i * 13, 84 - i * 4 - 8.6)]), hexc(BKS[int(r.integers(11))])), s.fill(s.line([(152 + i * 13, 84 - i * 4 - 13), (159 + i * 13, 84 - i * 4 - 15)], 1), hexc('ffe0a0'))) for i in range(20)]
    tae(s, 206, 78, 6.6); han(s, 244, 66, 6.8); s.lamps += [(120, 40, 60, hexc('fff0d0'), .4), (30, 96, 90, hexc('ffd890'), .7)]; bar_(s, 0, 60, 16, 98, 'd89c5c'); bar_(s, 0, 64, 12, 98, 'ffe4a0', 1, False); return s
@scene
def fin_shelves():
    """하늘까지 솟은 책장, 사다리, 등잔, 멀리 안쪽의 나무 문"""
    s = Scene('lb', 9811); s.fill(ONE(), s.vgrad([(0, hexc('fffdf6')), (60, hexc('f4e0b8'))])); gridm(s, s.Y < 46, 14, .55); white30(s, 13, 150)
    bar_(s, 150, 34, 260, 74, 'e0bc88'); shelf30(s, 150, 24, 184, 74, 9812, 10); shelf30(s, 226, 24, 260, 74, 9813, 10); poly_(s, [(190, 74), (190, 42), (205, 34), (220, 42), (220, 74)], '8c5830'); poly_(s, [(193, 74), (193, 44), (205, 37), (217, 44), (217, 74)], 'a86c3c'); bar_(s, 199, 50, 211, 58, 'fffdf4', 1, False); typeset(s, 200, 51.5, 212, 57, 9814, 3, .7, cw=2); s.fill(s.disc(214, 60, 1.2), hexc(GLD)); s.glowfill(s.rect(193, 73, 217, 75), hexc('ffd890'), 1)
    shelf30(s, 84, 8, 146, 82, 9815, 12); shelf30(s, 264, 8, 326, 82, 9816, 12); pfloor(s, 74, 9817); shelf30(s, 84, 8, 146, 82, 9815, 12); shelf30(s, 264, 8, 326, 82, 9816, 12); shelf30(s, -6, -6, 78, 94, 9818, 16); shelf30(s, 332, -6, 416, 94, 9819, 16)
    ladder30(s, 92, 98, 66, -4, 11, 12); ladder30(s, 312, 92, 336, -4, 10, 12); [lamp30(s, x, y, 1.0, 66, .7) for x, y in ((160, 26), (250, 26), (82, 36), (328, 36))]; tae(s, 190, 98, 6.8); han(s, 222, 98, 7.1); r = rnd(9820); [s.fill(s.rect(x, y, x + 3, y + 1.2), hexc(INK), .5, lit=False) for x, y in zip(r.uniform(100, 310, 16), r.uniform(10, 60, 16))]; return s
@scene
def fin_marks():
    """벽에서 떨어져 나온 붉은 교정 부호들"""
    s = Scene('lb', 9831); s.fill(ONE(), s.vgrad([(0, hexc('fffaf0')), (H, hexc('f4deb8'))])); gridm(s, s.Y < 74, 13, .6); typeset(s, 10, 8, 400, 70, 9832, 6.4, .5); r = rnd(9833); [strike(s, x, y, x + w, 1 + int(r.integers(2))) for x, y, w in zip(r.uniform(4, 340, 20), r.uniform(8, 68, 20), r.uniform(20, 70, 20))]; pfloor(s, 76, 9834)
    s.fill(ell(s, 288, 92, 60, 7), hexc('8c4030'), .3); curl(s, 268, 56, 2.5, 6, RED, 1, True); [curl(s, x, y, k, 3, RED, d) for x, y, k, d in ((130, 84, .8, 1), (366, 84, .7, -1), (60, 34, .7, 1))]; [hook30(s, x, y, k, 3) for x, y, k in ((96, 86, 1.0), (176, 40, .9), (386, 60, 1.1))]; [arcs30(s, x, y, k, 3) for x, y, k in ((154, 90, .9), (222, 26, .8), (340, 36, 1.0))]
    tae(s, 34, 100, 8.0); han(s, 66, 99, 8.2); s.lamps += [(270, 50, 110, hexc('ffb8a0'), .5)]; return s
@scene
def fin_door():
    """반 뼘 열린 제본실 문: 문틈의 불빛과 찻김, 위에서 붉은 잉크를 찍는 펜촉"""
    s = Scene('ld', 9841); s.fill(ONE(), s.vgrad([(0, hexc('f8f0e4')), (H, hexc('e8d0a8'))])); gridm(s, s.Y < 78, 13, .6); typeset(s, 12, 14, 128, 66, 9842, 6.6, .75); [strike(s, x, y, x + w, 2) for x, y, w in ((14, 22, 60), (40, 36, 70), (16, 50, 40), (60, 62, 50))]; typeset(s, 300, 16, 396, 50, 9843, 6.6, .55); pfloor(s, 78, 9844, 'e8d4ac', 'c8a878')
    bar_(s, 178, 12, 262, 80, WAL); bar_(s, 184, 17, 256, 80, 'fff0c0', 1, False); s.lamps.append((230, 52, 150, hexc('ffdc98'), 1.0)); poly_(s, [(238, 80), (256, 80), (300, H), (214, H)], 'fff0c0', .5, False); poly_(s, [(184, 17), (236, 21), (236, 84), (184, 80)], '9c6236'); [line_(s, [(184 + i * 13, 18 + i), (184 + i * 13, 80 + i)], 1, '6c4022') for i in range(1, 4)]; poly_(s, [(194, 36), (224, 38), (224, 58), (194, 56)], 'fffdf4', 1, False); typeset(s, 197, 40, 224, 54, 9845, 4, .75, cw=2); s.fill(s.disc(230, 56, 1.8), hexc(GLD)); steam_(s, 247, 40, 10, .7)
    nib30(s, 336, 40, 1.0, -1); s.fill(ell(s, 344, 46, 9, 4), hexc(RED)); s.fill(ell(s, 344, 44.6, 8, 2.6), hexc('f07060')); bar_(s, 335, 46, 353, 56, 'c8d8dc', .8); bar_(s, 335, 50, 353, 56, RED, .8); bar_(s, 326, 56, 362, 58.4, WAL); tae(s, 128, 100, 8.6); han(s, 300, 100, 8.9); [line_(s, [(128 + 12 + i * 2, 100 - 54), (128 + 11 + i * 2, 100 - 60)], 1, 'e6c6ac') for i in range(3)]; line_(s, [(284, 46), (276, 40)], 3, '23242e'); s.fill(s.disc(275, 38.6, 2), hexc('f0dccb')); return s
@scene
def fin_footnote():
    """벽 맨 아래의 가로줄과 네 줄: 손가락으로 짚어 읽는다"""
    s = Scene('lb', 9851); s.fill(ONE(), hexc('fff8e8')); gridm(s, ONE(), 15, .5); typeset(s, 14, -2, 396, 34, 9852, 8, .55, cw=4); [strike(s, x, y, x + w, 2) for x, y, w in ((20, 7, 90), (140, 15, 120), (300, 7, 70), (60, 23, 70), (220, 31, 130))]
    bar_(s, 18, 42, 150, 43.6, INK, 1, False); [(s.fill(s.rect(20, 50 + i * 11, 22, 52 + i * 11), hexc(RED), lit=False), typeset(s, 27, 50 + i * 11, 27 + w * 1.5, 54 + i * 11, 9853 + i, 9, 1, cw=4)) for i, w in enumerate((118, 170, 130, 180))]
    poly_(s, [(W, 98), (W, 66), (356, 62), (330, 70), (334, 84), (352, 98)], '2c3f66'); poly_(s, [(336, 68), (314, 63), (296, 65), (290, 69), (298, 72), (314, 72), (310, 82), (326, 86), (340, 84)], 'e6c6ac'); [line_(s, [(300, 74 + i * 4), (322, 76 + i * 3)], 3, 'dcb89c') for i in range(3)]; line_(s, [(290, 69), (310, 67)], 4, 'e6c6ac'); s.fill(ell(s, 292, 69, 3, 2.4), hexc(INK), .8)
    s.lamps += [(120, 70, 170, hexc('ffe0a0'), .4), (320, 72, 90, hexc('ffe4c0'), .22)]; s.t = dict(s.t, amb=.76); return s
@scene
def fin_windows():
    """창 일곱: 도시가 하나씩, 탑마다 이불 조각의 깃발. 실 한 가닥이 창에서 창으로"""
    s = Scene('lb', 9861); s.fill(ONE(), hexc('e8c898')); s.fill(ONE() & (s.Y.astype(int) % 12 == 0), hexc('c8a06c'), .6); gridm(s, s.Y < 8, 13, .6); bar_(s, 0, 8, W, 10, WAL); bar_(s, 0, 78, W, 82, WAL); pfloor(s, 82, 9862)
    [cwin(s, 10 + i * 57, 18, 46, 52, i) for i in range(7)]; P = [(10 + i * 57 + 23 + 10, 24 + (3 if i % 2 else 0)) for i in range(7)]; Q = []
    for a, b in zip(P[:-1], P[1:]): t = np.linspace(0, 1, 12); Q += [(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + 9 * u * (1 - u) * 2) for u in t]
    s.fill(s.line(Q, 3), hexc('ffffff'), .35, lit=False); s.fill(s.line(Q, 1), hexc('ffffff'), lit=False); han(s, 176, 101, 8.6); line_(s, [(188, 53), (P[3][0], P[3][1] + 6)], 1, 'ffffff', .8, False); return s
# ================================================================ 제본실
@scene
def fin_room():
    """둥근 제본실: 첫째 의자와 창가의 둘째 의자, 찻잔 셋, 사람 키만 한 원고"""
    s = room30('lb', 9871); desk30(s, 214, 74, 128, 26); yy = stack30(s, 236, 77, 44, 48, 9872); s.lamps.append((236, yy, 46, hexc('ffffff'), .6)); bframe(s, 178, 77, .9); s.fill(ell(s, 270, 76, 5, 3), hexc('fff4e0')); bar_(s, 266, 69, 274, 76, 'c89c5c'); scis30(s, 196, 78, .7, .1)
    hchair(s, 138, 98, 1.25); chair(s, 350, 90, 1.15, '8c5830', '3c5080', -1); bar_(s, 66, 78, 116, 81, 'c08a50'); [bar_(s, x, 81, x + 3, 98, '8c5830') for x in (70, 110)]; [tcup(s, x, 78, 1.1, 'ffffff') for x in (76, 90, 104)]; steam_(s, 90, 62, 8, .8); pot26(s, 60, 99, 1.1); ash(s, 44, 99, 8.0); tae(s, 306, 101, 7.6); han(s, 330, 101, 8.0); lamp30(s, 170, 34, .9, 60, .6); return s
@scene
def fin_room2():
    """깨진 잔에서 번지는 차, 비어 있는 첫 줄, 흔들리는 일곱 깃발"""
    s = room30('ld', 9881, on=()); desk30(s, 205, 72, 150, 28); yy = stack30(s, 205, 75, 60, 46, 9882); s.glowfill(s.rect(184, yy - 3, 226, yy - 1), hexc('ffffff'), .9); s.lamps.append((205, yy, 90, hexc('ffffff'), .7)); hchair(s, 262, 99, 1.5); sit30(s, 262, 84, 6.8, HAN); tae(s, 296, 101, 8.0); ash(s, 118, 100, 8.4)
    s.fill(ell(s, 142, 97, 20, 3.4), hexc('b87840'), .8); [s.fill(s.poly([(x, y), (x + 5, y - 3), (x + 7, y + 1)]), hexc('ffffff')) for x, y in ((130, 97), (140, 95), (150, 98))]; nib30(s, 205, 24, .9, 1); return s
@scene
def fin_chair():
    """첫째 의자에 앉은 사람. 80억 장이 이쪽을 향해 있다"""
    s = room30('lb', 9891, top=20); r = rnd(9892); [stack30(s, x, 96 - d, 30, h, 9893 + i) for i, (x, d, h) in enumerate(((40, 8, 40), (80, 2, 26), (330, 4, 34), (372, 8, 48)))]; desk30(s, 205, 78, 150, 22); hchair(s, 205, 84, 1.55); sit30(s, 205, 70, 6.8, HAN); desk30(s, 205, 78, 150, 22); poly_(s, [(176, 84), (234, 84), (228, 78), (182, 78)], 'fffdf6', 1, False); s.glowfill(s.rect(188, 80, 222, 81.6), hexc('ffffff'), .8); s.lamps.append((205, 78, 100, hexc('ffffff'), .7))
    ash(s, 128, 98, 8.0); tae(s, 286, 100, 8.2); nib30(s, 246, 26, .9, 1); [s.fill(s.line([(205 + d * 34, 24), (205 + d * 54, 60)], 1), hexc('fff8e0'), .5, lit=False) for d in (-1, 1)]; return s
@scene
def fin_four():
    """한 뼘의 실: 두 손목 사이에 팽팽한 하얀 실 한 가닥"""
    s = Scene('ld', 9901); s.fill(ONE(), s.vgrad([(0, hexc('f8ecd8')), (H, hexc('dcb888'))])); shelf30(s, -4, -6, 414, 104, 9902, 15); [cwin(s, 24 + i * 56, 6, 30, 26, i) for i in range(7)]; s.fill(s.Y > 34, hexc('2c1a18'), .55)
    poly_(s, [(-2, 58), (96, 50), (104, 74), (-2, 90)], '2c3f66'); poly_(s, [(94, 50), (112, 50), (116, 70), (100, 75)], 'fffaf0'); poly_(s, [(112, 51), (134, 50), (154, 56), (158, 64), (150, 71), (128, 73), (115, 70)], 'e6c6ac'); [line_(s, [(146, 57 + i * 4), (166 - i * 2, 60 + i * 4)], 4, 'dcb89c') for i in range(4)]
    poly_(s, [(W + 2, 58), (314, 50), (306, 74), (W + 2, 90)], '23242e'); poly_(s, [(316, 50), (298, 50), (294, 70), (310, 75)], 'fffaf0'); poly_(s, [(298, 51), (276, 50), (256, 56), (252, 64), (260, 71), (282, 73), (295, 70)], 'f4e2d2'); [line_(s, [(264, 57 + i * 4), (244 + i * 2, 60 + i * 4)], 4, 'e8d0c0') for i in range(4)]
    T = [(120, 60)] + [(120 + (292 - 120) * u, 60 - 1.5 * np.sin(u * 3.14)) for u in np.linspace(0, 1, 20)]; s.fill(s.line(T, 5), hexc('ffffff'), .35, lit=False); s.fill(s.line(T, 2), hexc('ffffff'), lit=False); [s.fill(s.line([(x, 50), (x + 2, 71)], 2), hexc('ffffff'), lit=False) for x in (118, 121, 124, 288, 291, 294)]; s.lamps.append((205, 58, 60, hexc('ffffff'), .35)); scis30(s, 192, 84, 1.6, -.3); return s
@scene
def fin_scissors():
    """가위의 손잡이가 이쪽을 향해 있다: 긴 날, 실패, 풀 단지, 비어 있는 첫 줄"""
    s = Scene('ld', 9911); s.fill(ONE(), hexc('a86c3c')); s.fill(ONE() & (s.noise(60, 3, 3, seed=9912) > .56), hexc('8c5630'), .8); [bar_(s, 0, y, W, y + 1, '6c4022', .7) for y in (22, 56, 84)]; poly_(s, [(190, -4), (400, -8), (404, 60), (184, 56)], 'fffaf0', 1, False); gridm(s, s.poly([(190, -4), (400, -8), (404, 60), (184, 56)]), 14, .5); s.glowfill(s.rect(214, 12, 372, 17), hexc('ffffff'), .7); typeset(s, 214, 26, 380, 54, 9913, 8, .35, cw=4)
    scis30(s, 168, 74, 4.6, -.12); s.fill(ell(s, 54, 46, 24, 12), hexc('d8dcd0')); bar_(s, 30, 30, 78, 46, 'eceee4'); s.fill(ell(s, 54, 30, 24, 9), hexc('fffdf4')); s.fill(ell(s, 54, 31, 19, 6), hexc('f4e4bc')); line_(s, [(60, 30), (92, 6)], 4, 'b08048')
    bar_(s, 326, 66, 352, 94, 'fffdf8'); [bar_(s, 326, y, 352, y + 1, 'd0d4d8') for y in range(68, 94, 3)]; bar_(s, 322, 62, 356, 67, 'b07c44'); bar_(s, 322, 93, 356, 98, '8c5830'); T = [(326, 78), (300, 86), (270, 80), (240, 90), (216, 88)]; s.fill(s.line(T, 2), hexc('ffffff'), lit=False); s.lamps += [(205, 40, 200, hexc('ffe8c0'), .6)]; return s
@scene
def fin_ash():
    """잉크 없는 만년필로 허공에 규칙을 적는 사람: 벽 한 면의 눌린 글씨"""
    s = room30('ld', 9921, top=22); [(poly_(s, [(x, y), (x + w, y - 5), (x + w, y + 11), (x, y + 16)], 'fffaf0', .92, False), typeset(s, x + 5, y + 3, x + w + 14, y + 12, sd, 5, .8, '8c7c70', cw=4)) for x, y, w, sd in ((20, 26, 90, 1), (66, 48, 84, 2), (250, 40, 92, 3), (300, 20, 94, 4))]; s.fill(s.rect(292, 45, 306, 51), hexc('3c6cb8'), .55, lit=False); s.fill(s.rect(104, 52, 118, 58), hexc('3c6cb8'), .55, lit=False)
    desk30(s, 205, 80, 110, 20); stack30(s, 226, 83, 40, 40, 9922); hchair(s, 160, 99, 1.3); ash(s, 205, 100, 10.0, arm='up'); line_(s, [(231, 8), (238, 0)], 3, '1c1c24'); line_(s, [(229, 11), (231, 8)], 2, 'e8c870'); s.lamps.append((230, 10, 70, hexc('fff0c0'), .9)); tae(s, 92, 101, 8.4); han(s, 326, 101, 8.7); r = rnd(9923); [poly_(s, [(x, y), (x + 9, y - 3), (x + 12, y + 2), (x + 3, y + 5)], 'fffdf6', .95, False) for x, y in zip(r.uniform(10, 390, 20), r.uniform(10, 92, 20))]; return s
@scene
def fin_write():
    """0시: 하늘의 펜이 첫 줄에 닿는다. 꽁무니부터 하얘진다"""
    s = room30('ld', 9931, top=30, on=(0, 1, 2, 3, 4, 5, 6)); poly_(s, [(96, 98), (314, 98), (290, 62), (120, 62)], 'fffdf6', 1, False); gridm(s, s.poly([(96, 98), (314, 98), (290, 62), (120, 62)]), 12, .5); s.glowfill(s.rect(136, 70, 274, 72), hexc('ffffff'), .6)
    ktext(s, '하나만 남는', 150, 68, 1.0, INK); nib30(s, 252, 80, 1.6, 1, False, 1, .55); s.lamps.append((236, 74, 110, hexc('ffffff'), .9)); [s.fill(s.disc(x, y, r), hexc('ffffff'), .9, lit=False) for x, y, r in ((262, 18, 5), (272, 8, 4), (256, 30, 3), (280, 20, 3))]; tae(s, 66, 100, 8.8); han(s, 346, 100, 9.0); return s
@scene
def fin_floor():
    """바닥에 앉은 세 사람: 둘째 줄부터의 하얀 종이, 깨진 잔"""
    s = room30('lb', 9941, top=20); desk30(s, 300, 74, 110, 26); stack30(s, 300, 77, 50, 50, 9942); hchair(s, 368, 96, 1.2); poly_(s, [(150, 98), (214, 98), (206, 86), (160, 86)], 'fffdf6', 1, False); bar_(s, 166, 88, 200, 89.4, INK, 1, False); [bar_(s, 164 - i, 91 + i * 2.4, 206, 91.6 + i * 2.4, GRD, .9, False) for i in range(3)]
    sit30(s, 136, 92, 7.2, ASHC); poly_(s, [(136 - 5, 92 - 28), (136 + 5, 92 - 28), (136, 92 - 16)], 'ffffff'); line_(s, [(146, 80), (160, 90)], 3, '24242c'); line_(s, [(158, 92), (166, 84)], 1, 'e8a83c'); sit30(s, 236, 92, 7.2, TAE); sit30(s, 92, 92, 7.4, HAN); [s.fill(s.poly([(x, 97), (x + 5, 94), (x + 7, 98)]), hexc('ffffff')) for x in (112, 176, 190)]; s.fill(ell(s, 180, 98, 30, 2), hexc('b87840'), .5); lamp30(s, 180, 34, .9, 80, .8); return s
@scene
def fin_after():
    """책상 다리에 등을 기댄 두 사람. 벽은 하얗고 옆에서 사각사각 적는 소리"""
    s = room30('lb', 9951, top=22); desk30(s, 180, 66, 210, 34, '8c5630'); stack30(s, 120, 69, 50, 40, 9952); s.fill(s.rect(76, 74, 284, 98), hexc('6c4024'), .5); sit30(s, 168, 88, 9.0, TAE); sit30(s, 200, 88, 9.4, HAN); [line_(s, [(x, 74), (x + 3, 77)], 2, 'ffffff', 1, False) for x in (184,)]; sit30(s, 330, 82, 7.0, ASHC); poly_(s, [(325, 55), (335, 55), (330, 66)], 'ffffff'); line_(s, [(330, 56), (330, 65)], 1, '3a4a6a'); bar_(s, 294, 86, 366, 98, '6c4024'); desk30(s, 330, 82, 70, 16); poly_(s, [(306, 86), (344, 86), (340, 80), (312, 80)], 'fffdf6', 1, False); typeset(s, 314, 81, 340, 86, 9953, 2.4, .9, cw=2); lamp30(s, 366, 78, 1.0, 90, 1.0); lamp30(s, 230, 40, .8, 60, .5); return s
@scene
def fin_touch():
    """하얀 것이 책장 꼭대기에 닿는다. 창 하나에 불이 켜지고, 창밖의 펜이 두드린다"""
    s = room30('ld', 9961, top=34, on=(1, 4)); shelf30(s, -6, 6, 46, 96, 9962, 15); shelf30(s, 364, 6, 416, 96, 9963, 15); m = (s.Y < 60) & ((s.X < 47) | (s.X > 363)); [s.fill(m & (s.Y < yy + 7 * s.noise(10, 7, 2, seed=9966 + yy)), hexc('ffffff'), aa, lit=False) for yy, aa in ((40, .4), (30, .5), (20, .75), (10, .95))]; desk30(s, 205, 78, 120, 22); stack30(s, 222, 81, 48, 34, 9965); bframe(s, 176, 81, .9); nib30(s, 318, 52, .7, -1, False, .95, .2)
    ash(s, 262, 100, 7.4); tae(s, 128, 101, 8.4); han(s, 96, 100, 8.7); [poly_(s, [(x, y), (x + 9, y - 3), (x + 12, y + 2), (x + 3, y + 5)], 'fffdf6', .95, False) for x, y in ((60, 60), (150, 54), (286, 70), (250, 42), (196, 40))]; return s
# ================================================================ 다른 길
@scene
def fin_dark1():
    """까만 획이 그어지는 첫 줄. 칼집을 든 사람과 치켜든 손"""
    s = room30('ld', 9971, top=20); s.fill(s.Y < 70, hexc('342c48'), .42); [s.fill(s.rect(205 + 232 * np.sin(a) + 5, 24, 205 + 232 * np.sin(b) - 5, 60), hexc('ffffff'), .92, lit=False) for a, b in ((-1.18, -.843), (.506, .843))]; desk30(s, 236, 78, 130, 22); poly_(s, [(204, 84), (270, 84), (262, 78), (212, 78)], 'fffdf6', 1, False); [line_(s, [(222 + i * 9, 79.6), (227 + i * 9, 82.4)], 2, INK, 1, False) for i in range(3)]
    hchair(s, 262, 86, 1.6); sit30(s, 262, 71, 7.0, HAN); desk30(s, 236, 78, 130, 22); poly_(s, [(204, 84), (270, 84), (262, 78), (212, 78)], 'fffdf6', 1, False); [line_(s, [(218 + i * 10, 79.6), (223 + i * 10, 82.6)], 2, INK, 1, False) for i in range(3)]; line_(s, [(250, 48), (222, 40)], 4, '23242e'); s.glowfill(s.disc(219, 39, 3), hexc('fbfdff'), 1.6); [s.fill(np.abs(np.hypot(s.X - 219, s.Y - 39) - rr) < .7, hexc('dce8ff'), .6, lit=False) for rr in (10, 17, 25)]
    fig(s, 158, 100, 9.4, **TAE); line_(s, [(146, 72), (184, 58)], 5, '2a2a34'); line_(s, [(184, 58), (190, 55.6)], 3, 'b8865a'); ash(s, 66, 100, 7.4); return s
@scene
def fin_dark2():
    """세 번째 글자의 빈칸 위에서 떨고 있는 까만 손끝"""
    s = Scene('ld', 9981); s.fill(ONE(), hexc('fff8ea')); gridm(s, ONE(), 1000, 0); [line_(s, [(x, 6), (x, 98)], 1, GRD, .9, False) for x in (40, 130, 220, 310, 400)]; [bar_(s, 40, y, 400, y + 1, GRD, .9, False) for y in (8, 96)]; s.fill(s.X < 40, hexc('d8b484'))
    ktext(s, '강', 58, 16, 4.6, INK); ktext(s, '태', 148, 16, 4.6, INK); line_(s, [(240, 30), (262, 33)], 5, INK, 1, False); line_(s, [(244, 42), (266, 40)], 5, INK, 1, False)
    poly_(s, [(W + 2, 98), (W + 2, 40), (380, 34), (350, 44), (330, 62), (340, 84), (366, 98)], '23242e'); poly_(s, [(352, 46), (326, 42), (298, 40), (276, 44), (270, 49), (280, 53), (300, 52), (304, 62), (318, 70), (336, 70)], '3a3038'); line_(s, [(270, 48), (296, 45)], 6, '241c24'); poly_(s, [(352, 46), (338, 43), (330, 58), (338, 70), (350, 66)], 'fffaf0'); s.fill(s.disc(269, 49, 2), hexc(INK), lit=False); s.lamps += [(260, 40, 150, hexc('fff0d8'), .6)]; s.t = dict(s.t, amb=.74); return s
@scene
def fin_darkend():
    """아무것도 없는 아침: 책 한 권, 빈 의자에 걸린 검은 코트, 유리 바깥의 한 사람"""
    s = Scene('lw', 9991); s.fill(ONE(), s.vgrad([(0, hexc('ffffff')), (H, hexc('f4eee2'))])); s.fill(s.Y > 78, hexc('ece4d4')); bar_(s, 262, 8, 384, 78, 'e8e4dc'); s.fill(s.rect(266, 12, 380, 78), s.vgrad([(12, hexc('dce8ee')), (78, hexc('f8fafa'))]), lit=False); bar_(s, 322, 8, 325, 78, 'e8e4dc'); s.fill(ell(s, 346, 82, 20, 3), hexc('c8c4bc'), .5); fig(s, 350, 78, 7.0, **HAN); s.fill(s.rect(326, 12, 380, 78), hexc('ffffff'), .5, lit=False); [s.fill(s.poly([(a, 12), (a + 8, 12), (a - 12, 78), (a - 20, 78)]), hexc('ffffff'), .5, lit=False) for a in (300, 366)]
    desk30(s, 150, 72, 100, 26, 'd8ccb8'); poly_(s, [(130, 76), (170, 76), (166, 70), (134, 70)], 'fffefa', 1, False); bar_(s, 140, 72, 158, 73, INK, .9, False); hchair(s, 226, 98, 1.25, 'c8bca4'); poly_(s, [(214, 47), (238, 47), (243, 54), (241, 84), (211, 84), (209, 54)], '23242e'); [poly_(s, [(226 + d * 13, 48), (226 + d * 19, 56), (226 + d * 18, 76), (226 + d * 13, 76)], '2c2d3a') for d in (-1, 1)]; line_(s, [(226, 48), (226, 84)], 1, '44465a'); poly_(s, [(220, 47), (232, 47), (226, 58)], '3c3e50'); fig(s, 84, 98, 8.6, **TAE); s.lamps.append((320, 30, 200, hexc('ffffff'), .3)); return s
# ================================================================ 서가의 구석
@scene
def fin_drawer():
    """오탈자 서랍과 활자함: 달그락거리는 납 글자"""
    s = Scene('lb', 9995); s.fill(ONE(), hexc('8c5630')); s.fill(ONE() & (s.noise(60, 3, 3, seed=2) > .56), hexc('7a4828'), .8)
    for i in range(3):
        for j in range(2): x, y = 14 + i * 62, 8 + j * 46; bar_(s, x, y, x + 56, y + 40, 'a86c3c'); bar_(s, x + 3, y + 3, x + 53, y + 37, '9c6236'); bar_(s, x + 12, y + 9, x + 44, y + 19, 'fffaf0', 1, False); typeset(s, x + 16, y + 12, x + 46, y + 16, i * 3 + j, 6, .9, RED if (i + j) % 2 else INK, cw=4); s.fill(s.disc(x + 28, y + 28, 3), hexc(GLD))
    poly_(s, [(72, 60), (138, 60), (146, 84), (64, 84)], '5c3820'); r = rnd(4); [s.fill(s.rect(x, y, x + 4, y + 3), hexc(('2c2430', RED, '6c5c60')[int(r.integers(3))]), lit=False) for x, y in zip(r.uniform(72, 134, 40), r.uniform(62, 80, 40))]; bar_(s, 62, 84, 148, 96, 'b87c48'); s.fill(s.disc(105, 90, 3), hexc(GLD))
    bar_(s, 206, 6, 402, 96, '5c3820')
    for i in range(11):
        for j in range(5): x, y = 210 + i * 17.4, 9 + j * 17.4; bar_(s, x, y, x + 15.4, y + 15.4, '3c2418'); (r.random() > .62) and [(bar_(s, x + a, y + b, x + a + 5, y + b + 5, 'b8c0c8'), bar_(s, x + a + 1, y + b + 1, x + a + 3.4, y + b + 2, '5c6470')) for a, b in ((2, 3), (8, 7), (3, 9))]
    s.glowfill(s.rect(210 + 17.4 * 9 + 5, 9 + 17.4 * 4 + 5, 210 + 17.4 * 9 + 10, 9 + 17.4 * 4 + 10), hexc('ffe8b0'), 1.0); [s.fill(s.rect(x, y, x + 5, y + 4), hexc('d8dce0'), lit=False) for x, y in ((288, 20), (270, 4), (250, 0))]; s.lamps += [(105, 60, 110, hexc('ffd890'), .7), (330, 50, 140, hexc('ffd890'), .5)]; return s
@scene
def fin_ladder():
    """책장 꼭대기: 띄엄띄엄 꽂힌 하얀 책 12권, 바로 위의 하얀 것"""
    s = Scene('lb', 9996); s.fill(ONE(), s.vgrad([(0, hexc('ffffff')), (H, hexc('f8e4c0'))])); gridm(s, s.Y < 40, 14, .5); white30(s, 26, 210); bar_(s, 0, 74, W, 98, WAL); bar_(s, 0, 72, W, 76, 'a86c3c'); [bar_(s, x, 40, x + 5, 74, WAL) for x in (0, W - 5)]
    for i in range(12): x = 22 + i * 32; w = 9 + (i * 7) % 4; h = 28 + (i * 5) % 7; bar_(s, x, 72 - h, x + w, 72, 'fdfbf6'); bar_(s, x, 72 - h, x + 1.4, 72, 'd8d0c4'); bar_(s, x + w - 1, 72 - h, x + w, 72, 'e8e2d6'); s.fill(ell(s, x + w / 2, 73, w * .8, 1.4), hexc(WAL2), .4)
    shelf30(s, 0, 80, W, 100, 9997, 19); ladder30(s, 196, 98, 192, 30, 14, 7); tae(s, 160, 73, 6.4); han(s, 256, 73, 6.6); poly_(s, [(172, 52), (184, 50), (186, 58), (174, 60)], 'fffefa', 1, False); return s
@scene
def fin_return():
    """반납대: 놋쇠 글씨, 깜깜한 구멍, 날짜 도장"""
    s = Scene('lb', 9998); s.fill(ONE(), hexc('9c6236')); s.fill(ONE() & (s.noise(50, 4, 3, seed=3) > .56), hexc('8a5230'), .8); [bar_(s, 0, y, W, y + 1.4, '6c4022') for y in (8, 88)]; bar_(s, 60, 18, 262, 26, GLD); typeset(s, 70, 20, 256, 25, 11, 8, .9, '6c4418', cw=5); bar_(s, 56, 36, 266, 72, 'b87c48'); bar_(s, 62, 41, 260, 67, '140e10'); s.fill(s.rect(62, 41, 260, 46), hexc('000000')); poly_(s, [(212, 66), (246, 61), (250, 72), (214, 78)], 'c83c48'); poly_(s, [(214, 74), (250, 68), (250, 72), (214, 78)], 'fff4e0')
    bar_(s, 296, 74, 392, 80, 'c89058'); bar_(s, 296, 80, 392, 98, '7a4a2c'); bar_(s, 328, 56, 360, 74, '3c3440'); bar_(s, 324, 70, 364, 75, '5c5460'); [bar_(s, 331 + i * 7, 60, 336 + i * 7, 68, 'e8e0d0') for i in range(4)]; bar_(s, 339, 32, 349, 56, 'b87c48'); s.fill(ell(s, 344, 30, 8, 7), hexc('d89c5c')); poly_(s, [(372, 72), (396, 70), (398, 76), (374, 78)], 'fffdf6', 1, False); s.fill(s.rect(376, 72, 392, 75), hexc('8c5cc0'), .7, lit=False); lamp30(s, 288, 34, 1.2, 130, .9); return s
if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(S30); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); finish28(S30[n](), os.path.join(out, n + ".png")); print("ok", n)
