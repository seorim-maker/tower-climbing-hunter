# 본 게임 12챕터 장소 그림. 사용: python3 tools/pixel/scenes_main12.py <폴더> [이름 …]
# 한 가지 색으로 묶는다: 모래 금 + 핏빛 남쪽 하늘 + 나일 청록. 밤은 청록 어둠에 주황 등불만
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main3 import HANJ  # noqa: F401
from scenes_main4 import ver
from scenes_main6 import fog, water, streak, steam_, blanket, sit
from scenes_main8 import asl, palm, sand
from scenes_main9 import bar_, ell, boxm, floor_, nas as nas9
from scenes_main11 import lamp_, wet, umb
import kit
S12 = {}
def scene(f): S12[f.__name__] = f; return f

kit.TH.update({
 # 카이로의 낮: 흐린 청록 하늘이 아래로 갈수록 모래 금
 'cai': dict(sky=[(0, '6cb0b0'), (26, 'a8ccb8'), (52, 'ecdcac'), (90, 'f8d890')], glow=(300, 12, 'ffdc98', .26), moon=None, stars=0,
             cloud=('e8d8a8', 'fff6dc'), haze='f0d8a0', amb=1.0, ambc=(1.05, 1.0, .9), lamp='ffd890', win='5a7a78', sea=('1f7a7c', '4fa8a0', 'f0f4d0'),
             b1='e0c088', b2='cca46c', b3='a87c50', ground='dcb878', wall='f0dcb0', wall2='d8b884', floor='c89c64', ceil='f4e4c0', trim='2a8a88'),
 'caie': dict(sky=[(0, '1f4a58'), (24, '4a6a68'), (46, 'c4785a'), (62, 'e89a58'), (90, 'f8c878')], glow=(110, 58, 'ffa860', .46), moon=None, stars=10,
              cloud=('6a5a58', 'f0a070'), haze='c88860', amb=.82, ambc=(1.06, .92, .84), lamp='ffb860', win='ffd080', sea=('17484e', '5a7a70', 'ffc880'),
              b1='a87850', b2='7a5444', b3='4c3a3c', ground='a87c50', wall='c89868', wall2='9a7050', floor='8a6240', ceil='4a4040', trim='2a8a88'),
 'cain': dict(sky=[(0, '03161c'), (34, '082c34'), (62, '125058'), (90, '1c686c')], glow=(205, 70, '3aa8a0', .10), moon=None, stars=110,
              cloud=('08242a', '1c4a4e'), haze='144448', amb=.56, ambc=(.86, 1.0, 1.02), lamp='ffa850', win='ffb860', sea=('03181c', '0e4044', 'ffb860'),
              b1='26505a', b2='163a42', b3='0a2228', ground='3a4a44', wall='5a5a4c', wall2='40483e', floor='4a4436', ceil='0c1e20', trim='2a8a88'),
 # 전선: 핏빛 하늘
 'red': dict(sky=[(0, 'c89a68'), (24, 'd07850'), (48, 'b84038'), (70, '7a1c28'), (90, '5a1420')], glow=(205, 56, 'ff6a48', .28), moon=None, stars=0,
             cloud=('8a2a30', 'e8805a'), haze='b85040', amb=.94, ambc=(1.06, .94, .84), lamp='ffd890', win='ffd890', sea=('5a1c24', 'a04038', 'ffc890'),
             b1='c88a5c', b2='9a5a44', b3='6a3434', ground='d0a068', wall='e0c08c', wall2='c09a68', floor='b88c58', ceil='caa878', trim='2a8a88'),
 'redn': dict(sky=[(0, '041418'), (30, '0a2226'), (52, '2a1a20'), (74, '5a1820'), (90, '6a1a22')], glow=(205, 66, 'd03a38', .22), moon=None, stars=60,
              cloud=('1c1418', '7a2428'), haze='3a1c22', amb=.58, ambc=(1.0, .94, .92), lamp='ffa850', win='ffb860', sea=('120c10', '4a1a20', 'ffb860'),
              b1='4a3436', b2='30262a', b3='1c181c', ground='5a4a3a', wall='6a5a48', wall2='4a4036', floor='54463a', ceil='141416', trim='2a8a88'),
 # 새벽: 남색 위, 강은 하늘보다 조금 밝다
 'caid': dict(sky=[(0, '16384c'), (28, '3a6870'), (50, '98a48c'), (66, 'ecc084'), (90, 'fce0a4')], glow=(300, 56, 'ffd890', .42), moon=None, stars=26,
              cloud=('4a6a70', 'f0c094'), haze='a8a888', amb=.86, ambc=(1.0, .98, .92), lamp='ffb860', win='ffd890', sea=('1c5560', '7ab0a4', 'ffe8b0'),
              b1='a08c6c', b2='6a7468', b3='3c5458', ground='b09468', wall='c8b088', wall2='a08c68', floor='8a7454', ceil='4a5a5c', trim='2a8a88'),
})
SA, TQ, OR, BL = 'e4c080', '2a9a94', 'ffa850', 'b43438'
MES = dict(hair='f0cc68', coat='f8f4ea', legs='eee4cc', skin='f6dcc6', vivid=True)     # 메샤: 끝이 하늘빛인 금발, 검은 테 안경, 하얀 옷
TAR = dict(hair='1c1a20', coat='5a5a44', legs='46442f', skin='c08a5c')                 # 타리크: 붉은 목도리, 붕대 감은 손
ALM = dict(hair='8e8e94', coat='1c1a22', legs='15141a', skin='b8845c')                 # 알마즈: 잿빛 머리, 금띠 두른 검은 겉옷
NAD = dict(hair='9a9a9e', coat='eef0ea', legs='4a5254', skin='b98a62')                 # 나디아: 짧은 회색 머리, 이마의 안경

def mesha(s, x, y, k, face=1, bottle=False, **kw):
    hc = hexc('f0cc68') * max(.66, min(1, s.t['amb'] * 1.3)); tip = hexc('7cc4dc') * max(.66, min(1, s.t['amb'] * 1.3))
    b = s.poly([(x - 1.7 * k, y - 9 * k), (x + 1.7 * k, y - 9 * k), (x + 2.5 * k, y - 4 * k), (x - 2.5 * k, y - 4 * k)]); s.fill(b, hc); s.fill(b & (s.Y > y - 5.4 * k), tip)
    fig(s, x, y, k, **MES, **kw); s.fill(s.poly([(x - 1.7 * k, y - 3.4 * k), (x + 1.7 * k, y - 3.4 * k), (x + 2.2 * k, y - .7 * k), (x - 2.2 * k, y - .7 * k)]), hexc('f8f4ea')); s.fill(s.poly([(x - 1.6 * k, y - 6.8 * k), (x - .4 * k, y - 6.8 * k), (x + 1.8 * k, y - 3 * k), (x + .8 * k, y - 2.6 * k)]), hexc('d8b478'))
    s.fill(s.rect(x - 1.3 * k, y - 9.1 * k, x + 1.3 * k, y - 8.6 * k), hexc('ffffff')); s.fill(s.rect(x - .9 * k, y - 8.2 * k, x + 1.1 * k, y - 7.7 * k), hexc('22222a'), lit=False)
    if bottle: s.fill(s.rect(x + .2 * k, y - 6 * k, x + 2.8 * k, y - 2.8 * k), hexc('5ab8b8')); s.fill(s.rect(x + .9 * k, y - 6.7 * k, x + 2.1 * k, y - 6 * k), hexc('2a6a70'))
def naser(s, x, y, k, **kw): nas9(s, x, y, k, **kw)
def tariq(s, x, y, k, spear=True, **kw):
    if spear: s.fill(s.line([(x + 3 * k, y), (x + 2.4 * k, y - 13.4 * k)], max(1, int(k * .5))), hexc('6a5034')); s.fill(s.poly([(x + 1.8 * k, y - 13 * k), (x + 2.4 * k, y - 16 * k), (x + 3.1 * k, y - 13 * k)]), hexc('dfe4e4'))
    fig(s, x, y, k, **TAR, **kw); s.fill(s.poly([(x - 1.9 * k, y - 7.2 * k), (x + 1.9 * k, y - 7.2 * k), (x + 1.6 * k, y - 5.9 * k), (x - 1.4 * k, y - 5.7 * k)]), hexc('c83830')); s.fill(s.rect(x - 1.9 * k, y - 6 * k, x - 1.1 * k, y - 2.8 * k), hexc('b02c2a')); [s.fill(s.disc(x + d * 1.9 * k, y - 3.4 * k, .7 * k), hexc('f4eee0')) for d in (-1, 1)]
def almaz(s, x, y, k, **kw):
    fig(s, x, y, k, **ALM, **kw); s.fill(s.poly([(x - 1.8 * k, y - 3.6 * k), (x + 1.8 * k, y - 3.6 * k), (x + 2.2 * k, y - .4 * k), (x - 2.2 * k, y - .4 * k)]), hexc('1c1a22')); s.fill(s.rect(x - .5 * k, y - 6.9 * k, x + .4 * k, y - 4.6 * k), hexc('f4efe4')); [s.fill(s.line([(x + a * k, y - 6.9 * k), (x + b * k, y - .5 * k)], max(1, int(k * .3))), hexc('d8a840')) for a, b in ((-.7, -.6), (.6, .6))]
    s.fill(s.rect(x - 1 * k, y - 7.6 * k, x + 1 * k, y - 6.8 * k), hexc('84848a'))
def nadia(s, x, y, k, **kw): fig(s, x, y, k, **NAD, **kw); s.fill(s.rect(x - 1 * k, y - 9.2 * k, x + 1 * k, y - 8.8 * k), hexc('3a3a44')); s.fill(s.rect(x - 2.4 * k, y - 5.4 * k, x - 1.2 * k, y - 3.4 * k), hexc('c8a468'))
def cat(s, x, y, k=1.0, c='c89a5c', d=1, sleep=False):
    s.fill(ell(s, x, y - 2.4 * k, 5 * k, 2.6 * k), hexc(c)); hy = y - (3 if sleep else 6) * k; s.fill(s.disc(x + d * 4.6 * k, hy, 2.2 * k), hexc(c)); [s.fill(s.poly([(x + d * 4.6 * k + a * k, hy - 1.2 * k), (x + d * 4.6 * k + a * 1.2 * k, hy - 3.6 * k), (x + d * 4.6 * k + a * .1 * k, hy - 1.8 * k)]), hexc(c)) for a in (-1.8, 1.8)]
    s.fill(s.line([(x - d * 4 * k, y - 2 * k), (x - d * 7.4 * k, y - 3 * k), (x - d * 8 * k, y - (2 if sleep else 6.4) * k)], max(1, int(k))), hexc(c)); s.fill((s.X.astype(int) % 3 == 0) & ell(s, x - d * k, y - 3.6 * k, 3 * k, 1.4 * k), hexc(c) * .68)
def dove(s, x, y, k=1.0, d=1, c='e8e4dc'): s.fill(ell(s, x, y - 1.8 * k, 2.8 * k, 1.7 * k), hexc(c)); s.fill(s.disc(x + d * 2.2 * k, y - 3.8 * k, 1.1 * k), hexc(c)); s.fill(s.poly([(x - d * 2 * k, y - 2 * k), (x - d * 5 * k, y - 1.2 * k), (x - d * 2 * k, y - .8 * k)]), hexc(c) * .8)

def ctower(s, x, w=14, top=-4, base=52, ring=True, k=1.0):
    """모래에서 솟은 크림색 탑: 위로 갈수록 하늘에 스민다. 세로 골과 청록 띠"""
    night = s.t['amb'] < .7; s.rgb += (np.clip(1 - np.abs(s.X - x) / (w * 3), 0, 1) ** 2 * (s.Y < base))[..., None] * hexc('ffe8b0') * (.16 if not night else .15) * k
    m = s.poly([(x - w * .5, base), (x - w * .34, top), (x + w * .34, top), (x + w * .5, base)]); a = np.clip(.35 + (s.Y - top) / (base - top) * 1.1, 0, 1)
    s.fill(m, s.vgrad([(0, hexc('fff4d4')), (base, hexc('f0d49c'))]) if not night else s.vgrad([(0, hexc('d8b478')), (base, hexc('f0c078'))]), a, lit=False); s.fill(m & (s.X > x + w * .14), hexc('d4ac70' if not night else '9a7448'), a * .75, lit=False)
    s.fill(m & (np.abs((s.X - x) / (w * .16) - np.round((s.X - x) / (w * .16))) < .16), hexc('c89c60' if not night else '7a5a3a'), a * .5, lit=False)
    for i in range(5): yy = base - 6 - i * (base - top) / 5; s.fill(m & (np.abs(s.Y - yy) < .8), hexc('4fb0a6' if not night else '5ae0cc'), .8 * (1 - i * .14), lit=False)
    if night: s.emis = np.where(m[..., None], hexc('ffc878') * .26, s.emis)
    if ring: s.fill(ell(s, x, base, w * 1.0, 2.4), hexc('fff4dc' if not night else 'c89c60'), lit=False); s.fill(ell(s, x, base + 1, w * 1.3, 2.2) & (s.Y > base + .6), hexc('d8b47c' if not night else '6a4c34'), lit=False)

def cairo(s, base, seed=1, hz=.3, k=1.0, wins=0, x0=-6, x1=W + 6, col='b1', dome=.10, h=(8, 24)):
    """낮고 네모난 흙빛 집들. 옥상마다 물탱크와 비둘기장, 드물게 둥근 지붕"""
    r = rnd(seed); x = x0; c = lambda q, m=1: s.C(q) * m * (1 - hz) + s.C('haze') * hz
    while x < x1:
        w = r.uniform(10, 24) * k; hh = r.uniform(*h) * k; t = base - hh; sh = r.uniform(.86, 1.12); s.fill(s.rect(x, t, x + w, base), c(col, sh)); s.fill(s.rect(x + w * .7, t, x + w, base), c(col, sh * .82)); s.fill(s.rect(x - .5, t, x + w + .5, t + 1), c(col, sh * 1.2))
        q = r.random()
        if q < dome: s.fill(ell(s, x + w * .45, t, w * .3, w * .34) & (s.Y < t + .5), c(col, 1.18)); s.fill(s.rect(x + w * .43, t - w * .5, x + w * .47, t - w * .3), c('trim'))
        elif q < .42: s.fill(s.rect(x + w * .2, t - 4 * k, x + w * .2 + 5 * k, t - 1 * k), c('b3')); s.fill(s.rect(x + w * .2 + .6, t - 1.2 * k, x + w * .2 + 1.4, t), c('b3', .7))
        elif q < .56: s.fill(s.rect(x + w * .5, t - 8 * k, x + w * .5 + 4 * k, t), c('b2', 1.06)); s.fill((s.Y.astype(int) % 2 == 0) & s.rect(x + w * .5 + 1, t - 7 * k, x + w * .5 + 3 * k, t - 2 * k), c('b3', .7))
        n = int(r.integers(1, 5))
        for _ in range(n):
            wx, wy = x + r.uniform(1.6, max(2, w - 3)), t + r.uniform(3, max(3.4, hh - 3))
            on = r.random() < wins; (s.glowfill(s.rect(wx, wy, wx + 1.6 * k, wy + 2.4 * k), s.C('win'), .55) if on else s.fill(s.rect(wx, wy, wx + 1.6 * k, wy + 2.4 * k), c('b3', .8), .85))
        x += w + r.uniform(-1, 1.6)
def reeds(s, x0, x1, y, seed=1, h=14, c='3a6a50'):
    r = rnd(seed)
    for x in r.uniform(x0, x1, int((x1 - x0) * .8)): hh = h * r.uniform(.5, 1.1); l = r.uniform(-3, 3); s.fill(s.line([(x, y + r.uniform(0, 3)), (x + l, y - hh)], 1), hexc(c) * r.uniform(.8, 1.3)); (s.fill(s.line([(x + l, y - hh), (x + l * 1.2, y - hh - 2.4)], 2), hexc('a8824c')) if r.random() < .2 else None)
def felucca(s, x, y, k=1.0, d=1, hz=0.0, up=True, sail='fbf4e0'):
    c = lambda q, m=1: hexc(q) * m * (1 - hz) + s.C('haze') * hz; s.fill(s.poly([(x - 15 * k, y - 3.4 * k), (x + 16 * k, y - 4.4 * k), (x + 11 * k, y), (x - 11 * k, y)]), c('8a5a38')); s.fill(s.poly([(x - 15 * k, y - 3.4 * k), (x + 16 * k, y - 4.4 * k), (x + 15.4 * k, y - 3.2 * k), (x - 14.4 * k, y - 2.2 * k)]), c('f0dcb0')); s.fill(s.rect(x - .6 * k, y - 22 * k, x + .5 * k, y - 3 * k), c('7a5434'))
    if up: m = s.poly([(x - d * 12 * k, y - 7 * k), (x + d * 9 * k, y - 37 * k), (x + d * 10 * k, y - 6 * k)]); s.fill(m, c(sail)); s.fill(m & ((s.X - x) * d > 3 * k), c(sail, .86)); s.fill(s.line([(x - d * 13 * k, y - 5.6 * k), (x + d * 9.4 * k, y - 38 * k)], max(1, int(k))), c('7a5434'))
    else: s.fill(s.line([(x - d * 12 * k, y - 9 * k), (x + d * 12 * k, y - 25 * k)], max(2, int(2.4 * k))), c(sail, .94)); s.fill(s.line([(x - d * 13 * k, y - 9.6 * k), (x + d * 13 * k, y - 27 * k)], max(1, int(k * .8))), c('7a5434'))
def stent(s, x, y, w, h, c='ece0c4', open_=True, tag=False, hz=0.0):
    """전선의 천막"""
    q = lambda a, m=1: hexc(a) * m * (1 - hz) + s.C('haze') * hz; m = s.poly([(x - w / 2, y), (x - w * .42, y - h * .5), (x, y - h), (x + w * .42, y - h * .5), (x + w / 2, y)]); s.fill(m, q(c)); s.fill(m & (s.X > x + w * .04), q(c, .84)); s.fill(s.line([(x, y - h), (x + w * .06, y)], 1), q(c, .7))
    if open_: s.fill(s.poly([(x - w * .13, y), (x, y - h * .62), (x + w * .1, y)]), q('4a3830')); s.fill(s.poly([(x - w * .13, y), (x - w * .05, y - h * .42), (x - w * .2, y - 1)]), q(c, 1.1))
    if tag: s.fill(s.rect(x - w * .3, y - h * .42, x - w * .3 + max(4, w * .16), y - h * .28), q('f0c850'))
def tents(s, y, n, k, seed=1, x0=0, x1=W, hz=0.0, tag=False, cols=('ece0c4', 'e0cfa8', 'd8d8c8')):
    r = rnd(seed); xs = np.linspace(x0, x1, n) + r.uniform(-3, 3, n)
    for x in xs: stent(s, x, y + r.uniform(-1, 1), 22 * k, 13 * k, cols[int(r.integers(len(cols)))], k > .5, tag, hz)
def fogwall(s, base, top, seed=1, k=1.0, white=.4):
    """걸어오는 안개: 붉고 검은 벽, 속은 하얗다"""
    n = s.noise(40, 14, 4, seed=seed); e = top + (n - .5) * 34; m = np.clip((s.Y - e) / 9, 0, 1) * (s.Y < base + 1); n2 = s.noise(24, 9, 4, seed=seed + 1); s.fill(np.ones((H, W), bool), hexc('4a1018'), m * .96 * k, lit=False); s.fill(np.ones((H, W), bool), hexc('a82c30'), m * np.clip((n2 - .46) * 3.4, 0, 1) * .85 * k, lit=False)
    s.fill(np.ones((H, W), bool), hexc('e86850'), m * np.clip((n2 - .66) * 5, 0, 1) * .7 * k, lit=False); s.fill(np.ones((H, W), bool), hexc('160a10'), m * np.clip((s.noise(18, 11, 3, seed=seed + 2) - .60) * 4, 0, 1) * .8 * k, lit=False)
    if white: s.fill(np.ones((H, W), bool), hexc('fff0e4'), m * np.clip((s.Y - top - 12) / 26, 0, 1) * np.clip((s.noise(34, 12, 3, seed=seed + 3) - .56) * 3.4, 0, 1) * white * k, lit=False)
def plamp(s, x, y, k=1.0, on=True, cover=0.0):
    """정화등: 세 발 쇠기둥 위의 큰 유리등"""
    for a in (-7, 0, 7): s.fill(s.line([(x + a * k, y), (x + a * .24 * k, y - 26 * k)], max(1, int(1.2 * k))), hexc('6a5a4c'))
    s.fill(s.line([(x - 4.4 * k, y - 10 * k), (x + 4.4 * k, y - 10 * k)], 1), hexc('6a5a4c')); s.fill(s.rect(x - 6 * k, y - 28 * k, x + 6 * k, y - 25.6 * k), hexc('8a765c')); g = s.poly([(x - 4.6 * k, y - 28 * k), (x - 5.4 * k, y - 36 * k), (x + 5.4 * k, y - 36 * k), (x + 4.6 * k, y - 28 * k)])
    if on: s.glowfill(g, hexc('ffd890'), 1.15); s.glowfill(s.rect(x - 1.8 * k, y - 35 * k, x + 1.8 * k, y - 29 * k), hexc('fffbe4'), 1.2); s.lamps.append((x, y - 32 * k, 74 * k, hexc('ffb860'), .85 * (1 - cover)))
    else: s.fill(g, hexc('4a4a4c')); s.fill(g & (s.X < x - 1 * k), hexc('6a6a68'))
    s.fill(s.poly([(x - 7 * k, y - 36 * k), (x, y - 41 * k), (x + 7 * k, y - 36 * k)]), hexc('7a6650')); s.fill(s.rect(x - .6 * k, y - 43 * k, x + .6 * k, y - 40 * k), hexc('7a6650')); [s.fill(s.rect(x + a * k - .4, y - 36 * k, x + a * k + .4, y - 28 * k), hexc('5a4a3c')) for a in (-5, 0, 5)]
    if cover: s.fill(s.poly([(x - 9 * k, y - 35 * k), (x - 4 * k, y - 42 * k), (x + 3 * k, y - 44 * k), (x + 9 * k, y - 36 * k), (x + 6 * k, y - (36 - 6 * cover) * k), (x - 5 * k, y - (36 - 8 * cover) * k)]), hexc('17121a'))
def dunes(s, y, seed=1, c=SA, amp=6, hz=0.0):
    n = np.sin(s.X / 46 + seed) * amp * .6 + np.sin(s.X / 19 + seed * 2.1) * amp * .25; m = s.Y > y + n; col = hexc(c) * (1 - hz) + s.C('haze') * hz; s.fill(m, col); s.fill(m & (s.Y < y + n + 1.4), col * 1.14); s.fill(m & (np.sin((s.Y - y - n) * 1.5 + np.sin(s.X / 24) * 2) > .82) & (s.noise(20, 3, 2, seed=seed) > .46), col * .87, .7); return m
def arch(s, x0, x1, y0, y1, c, pt=True):
    """끝이 살짝 뾰족한 아치 구멍"""
    x, w, r_ = (x0 + x1) / 2, (x1 - x0) / 2, min((x1 - x0) * (.62 if pt else .5), (y1 - y0) * .7); m = s.rect(x0, y0 + r_, x1, y1) | ((np.abs(s.X - x) / w) ** 1.7 + (np.clip(y0 + r_ - s.Y, 0, 99) / r_) ** 1.5 < 1) & (s.Y <= y0 + r_ + .5); (s.fill(m, hexc(c)) if c is not None else None); return m
def lantern(s, x, y, k=1.0, c=OR, r=26, cord=0): cord and s.fill(s.rect(x - .4, y - cord, x + .4, y - 4 * k), hexc('2a2420')); s.fill(s.poly([(x - 2.6 * k, y - 3 * k), (x, y - 6 * k), (x + 2.6 * k, y - 3 * k)]), hexc('8a6a3c')); s.glowfill(s.poly([(x - 2.4 * k, y - 3 * k), (x + 2.4 * k, y - 3 * k), (x + 1.6 * k, y + 2 * k), (x - 1.6 * k, y + 2 * k)]), hexc(c), 1.0); s.lamps.append((x, y, r, hexc(c), .6))
def screen(s, x0, y0, x1, y1, c='8a5a34', gap='f0dcb0', q=4):
    """나무 살창"""
    m = s.rect(x0, y0, x1, y1); s.fill(m, hexc(gap)); s.fill(m & (((s.X.astype(int) + s.Y.astype(int)) % q == 0) | ((s.X.astype(int) - s.Y.astype(int)) % q == 0)), hexc(c)); s.fill(m & ~s.rect(x0 + 1.4, y0 + 1.4, x1 - 1.4, y1 - 1.4), hexc(c) * .86)
def truck(s, x, y, k=1.0, d=1, c='c8b48c', tilt=0.0, tarp='8a9478', logo=True):
    """구호 트럭"""
    P = lambda pts: s.poly([(x + (a * d) * k - b * tilt * k * d, y + b * k + a * tilt * k) for a, b in pts]); s.fill(P([(-17, -15), (6, -15), (6, -3), (-17, -3)]), hexc(tarp)); s.fill(P([(-17, -15), (6, -15), (6, -13.4), (-17, -13.4)]), hexc(tarp) * 1.2); [s.fill(P([(a, -15), (a + .8, -15), (a + .8, -3), (a, -3)]), hexc(tarp) * .8) for a in (-11, -5, 1)]
    s.fill(P([(6.6, -11), (13, -11), (16, -6), (16, -2.6), (6.6, -2.6)]), hexc(c)); s.fill(P([(8.4, -10), (12.4, -10), (14.4, -6.2), (8.4, -6.2)]), hexc('4a6a70')); s.fill(P([(-18, -3.4), (17, -3.4), (17, -1.6), (-18, -1.6)]), hexc('4a4038')); logo and s.fill(P([(-9, -11), (-3, -11), (-3, -6), (-9, -6)]), hexc('f4efe0'))
    for a in (-12, -6.6, 11): cx, cy = x + a * d * k + 1 * tilt * k * d, y - 1.4 * k + a * tilt * k; s.fill(s.disc(cx, cy, 2.7 * k), hexc('22201f')); s.fill(s.disc(cx, cy, 1.1 * k), hexc('8a8274'))

# ================================================================ 떠나기
@scene
def cai_lobby():
    """새벽 3시의 본부 로비: 대리석 기둥, 번호가 도는 전광판, 정장 상의에 잠옷 바지"""
    s = Scene('cai', 4001); s.fill(np.ones((H, W), bool), hexc('6a6a64')); s.fill(s.rect(0, 0, W, 72), s.vgrad([(0, hexc('4a4c4c')), (72, hexc('8a877a'))])); win = s.rect(24, 8, 118, 62); s.fill(win, s.vgrad([(8, hexc('081c24')), (62, hexc('14424a'))]), lit=False); r = rnd(4002)
    x = 24
    while x < 118: w, h = r.integers(6, 13), r.integers(14, 38); m = win & s.rect(x, 62 - h, x + w, 62); s.fill(m, hexc('0a2028'), lit=False); [s.glowfill(win & s.rect(a, b, a + 1, b + 1.6), hexc('ffb860'), .6) for a, b in zip(r.uniform(x + 1, x + w - 1, 4), r.uniform(64 - h, 60, 4))]; x += int(w)
    s.fill(win & (s.X.astype(int) % 24 == 0), hexc('3a3c3c')); [bar_(s, x, 0, x + 13, 74, 'b8b2a0') or bar_(s, x + 9, 0, x + 13, 74, '8f8a7c') or bar_(s, x - 2, 70, x + 15, 75, 'd0c8b4') or bar_(s, x - 2, 0, x + 15, 4, 'd0c8b4') for x in (6, 124, 276, 392)]
    bar_(s, 150, 10, 264, 34, '20262a'); s.glowfill(s.rect(152, 12, 262, 32), hexc('0c1e20'), .1)                                                                                                     # 전광판: 글씨가 지나간다
    [s.glowfill(s.rect(a, 17, a + w, 19) | s.rect(a + 1, 21, a + w - 1, 23), hexc(OR), .9) for a, w in ((156, 8), (167, 5), (175, 9), (188, 7), (198, 10), (212, 6), (222, 9), (235, 8), (247, 10))]; [s.glowfill(s.rect(a, 27, a + 5, 28.4), hexc('5ad0c4'), .7) for a in (196, 203, 210)]; s.lamps += [(207, 24, 90, hexc('ffb060'), .5), (70, 20, 60, hexc('5ab0b0'), .2)]
    floor_(s, 74, '8c8674'); bar_(s, 158, 60, 256, 80, '5a4a3a'); bar_(s, 155, 57, 259, 61, 'b89464'); [bar_(s, x, 55, x + 9, 57, 'f6f2e4') for x in (166, 198, 236)]; [s.fill(s.rect(x, 52, x + 3.4, 57), hexc('f4f0e4')) for x in (184, 189, 222, 247)]
    # 여섯 나라의 대표: 위는 정장, 아래는 잠옷
    for x, y, k, c, l, hr in ((168, 88, 2.5, '2a3040', '9cc0d8', '3a2a22'), (186, 91, 2.6, '3a2a34', 'e8a8a0', 'a8a4a0'), (207, 90, 2.6, '26303a', 'f0e0b0', '1c1a20'), (227, 91, 2.6, '40342c', 'a8d0a8', '6a4a30'), (246, 88, 2.5, '22242e', 'd8c0e0', '2a2020'), (264, 92, 2.6, '2c3a44', 'f4f0e4', 'c8b890')): fig(s, x, y, k, hair=hr, coat=c, legs=l, arm='out' if x in (186, 246) else None); s.fill(s.rect(x - 1.3 * k, y - 3.4 * k, x + 1.3 * k, y) & (s.X.astype(int) % 3 == 0), hexc(l) * .8); s.fill(s.rect(x - 1.7 * k, y - .7 * k, x + 1.7 * k, y), hexc('c85a50'))
    ver(s, 118, 94, 3.0); s.fill(s.rect(124, 76, 130, 83), hexc('fbf8ee')); s.fill(s.line([(125, 79), (129, 79)], 1), hexc('c03a34')); fig(s, 306, 97, 3.2, **TAE, sword=True); fig(s, 336, 98, 3.2, **HAN)
    for x, y in ((372, 84), (380, 84)): bar_(s, x, y - 8, x + 6, y, 'f6f0e0'); bar_(s, x, y - 8, x + 6, y - 6.4, 'a87850'); steam_(s, x + 3, y - 10, 3)
    bar_(s, 364, 84, 392, 87, '9a7a50'); bar_(s, 368, 87, 370, 99, '5a4a3a'); bar_(s, 386, 87, 388, 99, '5a4a3a'); s.lamps += [(330, 20, 80, hexc('ffd8a0'), .3), (200, 60, 130, hexc('ffc888'), .25)]; return s

@scene
def cai_leave():
    """일요일의 국장실: 일요일 신문 여섯 부의 붉은 1면, 한 장짜리 종이를 내미는 손"""
    s = Scene('cai', 4011); s.fill(np.ones((H, W), bool), hexc('cfc0a0')); s.fill(s.rect(0, 0, W, 6), hexc('e8dcc0')); w_ = s.rect(140, 10, 300, 56); s.fill(w_, s.vgrad([(10, hexc('8ea8a8')), (56, hexc('c8ccb8'))]), lit=False); r = rnd(4012); x = 140
    while x < 300: w, h = r.integers(8, 18), r.integers(8, 28); s.fill(w_ & s.rect(x, 56 - h, x + w, 56), hexc('8a9c9a') * r.uniform(.86, 1.1), lit=False); x += int(w)
    s.fill(w_ & s.rect(214, 10, 221, 56), hexc('eef0ea'), .9, lit=False); s.fill(w_ & (s.Y.astype(int) % 5 == 0) & (s.X < 190), hexc('efe4c8'), .9); [bar_(s, x, 8, x + 3, 58, 'f0e6cc') for x in (138, 192, 246, 299)]; bar_(s, 136, 56, 304, 59, 'f4ecd4')
    for x0, x1 in ((8, 122), (318, 402)):
        bar_(s, x0, 14, x1, 78, '8a6844'); [bar_(s, x0 + 3, y, x1 - 3, y + 14, '5a4430') for y in (17, 35, 53)]
        for y in (31, 49, 67):
            x = x0 + 5
            while x < x1 - 8: w = r.uniform(3, 6); bar_(s, x, y - r.uniform(8, 12), x + w - .6, y, ('2a6a6c', 'b87c44', '9a3c38', 'e0d0a8', '4a5a5c')[int(r.integers(5))]); x += w
    bar_(s, 330, 20, 392, 32, 'dfe2da'); [s.fill(s.line([(334 + i * 6, 34), (332 + i * 6 - 3, 42)], 1), hexc('ffffff'), .6, lit=False) for i in range(10)]     # 으르렁거리는 에어컨
    floor_(s, 78, 'a8845c', 'wood'); m = s.poly([(96, 74), (316, 74), (332, 86), (82, 86)]); s.fill(m, hexc('8a5c38')); bar_(s, 82, 86, 332, 100, '6a4428'); s.fill(s.rect(82, 86, 332, 87.4), hexc('b07c4c'))
    for i, x in enumerate((104, 126, 148, 246, 268, 290)): q = s.poly([(x, 75.4), (x + 18, 75.4), (x + 20, 83), (x - 1, 83)]); s.fill(q, hexc('f0ead8')); s.fill(s.poly([(x + 2, 76.6), (x + 16, 76.6), (x + 17, 80), (x + 1.6, 80)]), hexc('b43030')); s.fill(s.rect(x + 2, 81, x + 16, 82), hexc('6a6258'), .8)
    fig(s, 205, 84, 3.4, **HANJ); s.fill(s.rect(190, 74.6, 220, 84), hexc('8a5c38')); s.fill(s.rect(204, 61, 206, 70), hexc('a83a3a')); s.fill(s.poly([(196, 76), (216, 76), (218, 84), (194, 84)]), hexc('ffffff')); [s.fill(s.rect(199, y, 213, y + 1), hexc('8a92a0')) for y in (78, 80)]; bar_(s, 199, 82, 206, 83.2, '2a6a9a'); s.fill(s.disc(232, 77, 4), hexc('6ab0a8')); [s.fill(s.disc(230 + i * 2, 75 + (i % 2), 1.2), hexc(c)) for i, c in enumerate(('e85a4a', 'f0c040', 'f8f0e0'))]
    fig(s, 150, 101, 3.5, **TAE, sword=True); fig(s, 262, 102, 3.5, **HAN); s.lamps += [(205, 40, 150, hexc('fff0cc'), .35)]; return s

@scene
def cai_pack():
    """망원동 밤: 바닥에 늘어놓은 짐, 지도 위의 놋쇠판과 나침반, 남서쪽으로 그은 선"""
    s = Scene('cain', 4021); s.fill(np.ones((H, W), bool), hexc('8a7a5c')); w_ = s.rect(250, 10, 330, 54); s.fill(w_, s.vgrad([(10, hexc('0a2830')), (54, hexc('1a5054'))]), lit=False); r = rnd(4022); x = 250
    while x < 330: w, h = r.integers(8, 16), r.integers(8, 22); s.fill(w_ & s.rect(x, 54 - h, x + w, 54), hexc('0c2226'), lit=False); [s.glowfill(w_ & s.rect(a, b, a + 2, b + 2), hexc('ffb860'), .6) for a, b in zip(r.uniform(x + 1, x + w - 2, 2), r.uniform(56 - h, 52, 2))]; x += int(w)
    bar_(s, 288, 8, 291, 56, '5a4a38'); s.fill(s.rect(246, 6, 334, 10) | s.rect(246, 54, 334, 58), hexc('6a5642')); bar_(s, 0, 60, W, 63, '6a5642'); bar_(s, 20, 30, 118, 84, '5a6a68'); bar_(s, 14, 26, 22, 90, '6a4c34'); s.fill(s.rect(22, 58, 150, 74), hexc('d8ccb0')); s.fill(s.rect(22, 66, 156, 84), hexc('3a7a78')); s.fill(s.rect(22, 66, 156, 68), hexc('5aa09a')); s.fill(ell(s, 42, 58, 16, 5), hexc('f4ecd8')); bar_(s, 150, 60, 157, 90, '6a4c34')
    floor_(s, 84, '8a6440', 'wood'); m = s.poly([(168, 78), (346, 76), (366, 98), (150, 100)]); s.fill(m, hexc('f0e4c4')); n = s.noise(22, 5, 3, seed=4023); s.fill(m & (n > .54), hexc('d8b878')); s.fill(m & (n < .36), hexc('8cc0b8')); [s.fill(s.line([(a, 77), (b, 99)], 1), hexc('c8b48c'), .8) for a, b in ((212, 204), (256, 258), (300, 312))]
    s.fill(s.line([(330, 80), (252, 88), (196, 95)], 1), hexc('c03028')); s.fill(s.disc(196, 95, 3.4), hexc('c03028'), .8); s.fill(ell(s, 326, 82, 7, 4), hexc('c8963c')); s.fill(ell(s, 326, 82, 5.4, 2.8), hexc('e8c068')); s.fill(s.line([(329, 80.6), (322, 83.4)], 1), hexc('6a4418')); s.fill(ell(s, 300, 84, 6, 3.6), hexc('b88a40')); s.fill(ell(s, 300, 84, 4.6, 2.6), hexc('fbf6e4')); s.fill(s.line([(302.6, 82.4), (297.6, 85.4)], 1), hexc('c03028'))
    # 배낭, 양말, 물통, 장검
    s.fill(s.poly([(66, 99), (64, 78), (74, 70), (92, 70), (102, 78), (100, 99)]), hexc('3f5a4c')); s.fill(s.rect(72, 84, 94, 97), hexc('4f6e5c')); s.fill(s.rect(76, 66, 90, 72), hexc('2a3c34')); [s.fill(s.rect(x, 90, x + 6, 98), hexc(c)) or s.fill(s.rect(x, 95, x + 9, 98), hexc(c)) for x, c in ((108, 'e8e0d0'), (120, 'c8d0d0'), (132, 'e0c8a0'))]; [bar_(s, x, 84, x + 6, 98, '4a9a98') or bar_(s, x + 1, 81, x + 5, 84, '2a5a5c') for x in (30, 40)]
    s.fill(s.line([(352, 100), (398, 62)], 4), hexc('22242c')); s.fill(s.line([(390, 69), (402, 58)], 3), hexc('b8865a')); s.fill(s.line([(386, 66), (394, 76)], 2), hexc('9aa0a4')); lamp_(s, 214, 30, 170, 1.15, 'ffb868', False); s.lamps.append((90, 60, 90, hexc('ffc890'), .5)); bar_(s, 213, 0, 215, 22, '2a2420'); s.fill(s.poly([(204, 30), (210, 21), (218, 21), (224, 30)]), hexc('d8a860')); s.glowfill(ell(s, 214, 30.6, 6, 1.8), hexc('fff0c8'), 1.0); return s

@scene
def cai_card():
    """48층의 밤: 비 올 듯한 창, 열린 여행 가방, 옷 위에 놓인 하얀 카드 한 장"""
    s = Scene('cain', 4031); s.fill(np.ones((H, W), bool), hexc('2c3236')); glass_wall(s, 0, 4, W, 66, 7, 296, 46, 4032, '1c2226', True); r = rnd(4033); [s.fill(s.line([(x, y), (x - 1.5, y + r.uniform(3, 8))], 1), hexc('a8d0d0'), .4, lit=False) for x, y in zip(r.uniform(0, W, 40), r.uniform(6, 56, 40))]
    bar_(s, 0, 66, W, 68, '4a4c48'); floor_(s, 68, '5c5648', 'wood'); m = s.poly([(70, 70), (330, 70), (372, 102), (28, 102)]); s.fill(m, hexc('74706a')); s.fill(m & (s.noise(16, 4, 3, seed=4034) > .58), hexc('88847c')); s.fill(s.poly([(70, 70), (330, 70), (332, 72), (68, 72)]), hexc('a09a8c'))
    # 가방: 뚜껑이 뒤로 열렸다
    s.fill(s.poly([(134, 70), (140, 40), (270, 40), (276, 70)]), hexc('26282c')); s.fill(s.poly([(140, 68), (145, 44), (265, 44), (270, 68)]), hexc('6a5444')); [s.fill(s.line([(148, 48 + i * 6), (263, 48 + i * 6)], 1), hexc('59463a')) for i in range(4)]; s.fill(s.poly([(134, 70), (276, 70), (288, 94), (122, 94)]), hexc('6a5444')); s.fill(s.poly([(122, 94), (288, 94), (288, 101), (122, 101)]), hexc('26282c')); bar_(s, 196, 95, 214, 100, 'c8a050')
    s.fill(s.poly([(142, 72), (200, 72), (198, 92), (132, 92)]), hexc('1c1d24')); s.fill(s.poly([(206, 72), (268, 72), (278, 92), (208, 92)]), hexc('e8e4dc')); [s.fill(s.line([(a, 73), (a + b, 91)], 1), hexc('34363e')) for a, b in ((156, -4), (176, -2))]; [s.fill(s.line([(a, 73), (a + b, 91)], 1), hexc('c4beb0')) for a, b in ((226, 3), (246, 5))]
    s.fill(s.poly([(184, 74), (224, 73), (228, 87), (182, 88)]), hexc('14161a'), .5); c = s.poly([(182, 72), (222, 71), (226, 85), (180, 86)]); s.glowfill(c, hexc('fffdf6'), .5); [s.fill(s.line([(187, y), (218, y - .6)], 1), hexc('5a5660'), .8) for y in (75.4, 78, 80.6)]; s.fill(s.disc(218, 82.6, 1.6), hexc('b02c34'))
    bar_(s, 336, 44, 338, 78, '8a8274'); s.fill(s.poly([(326, 46), (331, 34), (343, 34), (348, 46)]), hexc('f0d8a0')); s.lamps += [(337, 46, 90, hexc('ffb868'), .8), (204, 76, 60, hexc('fff4e0'), .5), (60, 30, 70, hexc('4aa8a8'), .25)]; s.fill(s.poly([(314, 90), (320, 78), (354, 78), (360, 90)]), hexc('4a3c34')); [s.fill(s.disc(x, 77, 2), hexc('ffffff')) for x in (328, 332, 337)]; return s

@scene
def cai_airbase():
    """밤 9시의 활주로: 꼬리의 사자가 회색으로 덮인 수송기, 상자 열한 개를 든 다리 둘"""
    s = Scene('cain', 4041); s.sky(horizon=60, cloud_y=(8, 30)); fog(s, 26, 10, .5, 4042); s.skyline(62, 48, 4043, .5, 'b2', .1, wins=30); s.fill(s.rect(0, 62, W, H), s.vgrad([(62, hexc('4a5250')), (H, hexc('6a6a5e'))])); [s.glowfill(s.disc(x, 64, 1), hexc(c), 1.0) for x, c in zip(range(8, W, 23), ('ffb860', '5ad0c4') * 9)]; [s.fill(s.poly([(205 + i * 60, 66), (207 + i * 60, 66), (212 + i * 100, H), (204 + i * 100, H)]), hexc('d8c890'), .5) for i in (-3, 3)]
    g, gd, gl = hexc('8a9290'), hexc('646c6c'), hexc('b4bab4')                                                       # 배가 집채만 한 수송기: 뒷문이 열렸다
    b = ell(s, 176, 46, 128, 21) & (s.X < 300); s.fill(b, g); s.fill(b & (s.Y > 52), gd); s.fill(b & (s.Y < 32), gl); s.fill(s.poly([(66, 40), (40, -6), (76, -6), (104, 32)]), g); s.fill(s.poly([(72, 40), (56, -6), (76, -6), (104, 32)]), gd, .6); s.fill(s.poly([(30, 2), (92, 2), (90, 6), (32, 6)]), gd)
    [s.fill(s.poly([(66 + 7 * np.cos(a - .2), 13 + 7 * np.sin(a - .2)), (66 + 12 * np.cos(a), 13 + 12 * np.sin(a)), (66 + 7 * np.cos(a + .2), 13 + 7 * np.sin(a + .2))]), hexc('a4a89e')) for a in np.linspace(0, 6.28, 13)[:-1]]; s.fill(s.disc(66, 13, 9), hexc('a0a49c')); s.fill(ell(s, 66, 14, 6, 6.4), hexc('949a92')); [s.fill(s.disc(66 + a, 12, .8), hexc('6a7070')) for a in (-2.2, 2.2)]; s.fill(s.poly([(150, 34), (238, 30), (330, 20), (330, 23), (232, 38), (156, 42)]), gd); [s.fill(ell(s, x, y, 13, 5), hexc('565e60')) or s.fill(ell(s, x + 11, y, 3, 4.4), hexc('24282c')) for x, y in ((224, 42), (276, 35))]
    [s.fill(ell(s, 282 + a, 42 - a * .3, 3, 2.4), hexc('1c2a30')) for a in (0, 6, 12)]; op = s.poly([(74, 40), (118, 36), (122, 66), (70, 66)]); s.glowfill(op, hexc('d89850'), .22); [boxm(s, x, 64, 9, 8, c) for x, c in ((78, 'b8905c'), (89, '9aa088'), (102, 'c8a468'))]; s.fill(s.poly([(66, 66), (122, 66), (104, 82), (30, 82)]), hexc('5a6060')); s.fill(s.rect(150, 64, 160, 72) | s.rect(250, 64, 258, 72), hexc('24262a'))
    asl(s, 150, 88, 2.9, True, arm='up'); ver(s, 186, 90, 2.7); bar_(s, 178, 84, 182, 90, '6a4a34'); fig(s, 306, 97, 3.2, **TAE, sword=True); fig(s, 334, 98, 3.2, **HAN)
    for i, (dx, dy, c) in enumerate(((-9, 0, 'c89a5c'), (1, 0, '9aa088'), (-8, 8, 'e0c080'), (1, 8, 'c89a5c'), (-10, 16, '7a9a94'), (0, 16, 'd8b070'), (-7, 24, 'c89a5c'), (2, 24, 'b0866c'), (-9, 32, 'e0c080'), (0, 32, '9aa088'), (-4, 40, 'f4f0e4'))): boxm(s, 250 + dx, 86 - dy, 9.4, 7.6, c, i % 2 == 0)
    s.fill(s.rect(247, 86, 249.6, 95) | s.rect(252, 86, 254.6, 95), hexc('2a3a5c')); s.fill(s.rect(246, 94, 250, 96) | s.rect(251.6, 94, 256, 96), hexc('f0ece0')); s.fill(s.rect(249, 47, 254, 49) | s.rect(250.6, 45.4, 252.4, 50.6), hexc('d04038')); lamp_(s, 380, 26, 100, .8, 'ffb060'); bar_(s, 379, 28, 381, 74, '3a3e40'); s.lamps += [(98, 54, 70, hexc('ffc070'), .5)]; return s

@scene
def cai_arrive():
    """새벽 5시의 공항: 스물네 줄 가운데 한 줄만 켜진 도착판, 침상이 된 회전대"""
    s = Scene('caid', 4051); s.fill(np.ones((H, W), bool), hexc('b8a888')); w_ = s.rect(256, 8, W, 60); s.fill(w_, s.vgrad([(8, hexc('24505c')), (38, hexc('7a5a58')), (60, hexc('b83c38'))]), lit=False); s.fill(w_ & (s.noise(30, 6, 3, seed=4052) > .56), hexc('d8685a'), .5, lit=False); ctower(s, 352, 9, 8, 56, False); keep = ~w_ & (s.X > 340) & (s.X < 366) & (s.Y < 8); s.fill(keep, hexc('b8a888')); r = rnd(4053); x = 256
    while x < W: w, h = r.integers(8, 18), r.integers(3, 10); s.fill(w_ & s.rect(x, 60 - h, x + w, 60), hexc('5a3a38'), lit=False); x += int(w)
    [bar_(s, x, 6, x + 2.4, 62, '6a6252') for x in (254, 294, 334, 374)]; bar_(s, 252, 33, W, 34.4, '6a6252'); bar_(s, 252, 60, W, 63, '8a8068'); bar_(s, 0, 0, W, 7, 'cfc4a4')
    bar_(s, 22, 9, 232, 57, '20262a'); [s.fill(s.rect(26, y, 228, y + 4.6), hexc('10181a')) for y in range(12, 54, 6)]; [s.fill(s.rect(126, y, 128, y + 4.6), hexc('20262a')) for y in range(12, 54, 6)]     # 도착판
    [s.glowfill(s.rect(a, 25, a + w, 27.6), hexc(OR), 1.0) for a, w in ((30, 6), (38, 4), (44, 8), (56, 14), (74, 5), (98, 10), (111, 9))]; [s.fill(s.rect(a, y + 1.6, a + 3, y + 2.4), hexc('3a4a48'), .8, lit=False) for y in range(12, 54, 6) if y != 24 for a in range(30, 224, 12)]; s.lamps.append((75, 26, 70, hexc('ffb060'), .45))
    floor_(s, 63, 'c0ac84'); belt = ell(s, 150, 82, 128, 13); s.fill(belt, hexc('6a6454')); s.fill(ell(s, 150, 81, 124, 11), hexc('34383a')); s.fill(ell(s, 150, 81, 80, 5), hexc('a89a7c')); [s.fill(ell(s, 150, 81, 124, 11) & ~ell(s, 150, 81, 80, 5) & (s.X.astype(int) % 14 == 0), hexc('4a5052'))]
    for x, y, c, hr in ((46, 82, 'f0e8d4', '1c1a20'), (86, 90, 'd8e0d8', '3a2a22'), (150, 91.6, 'f0e8d4', '8a8a8c'), (212, 90, 'e4d4b0', '1c1a20')): s.fill(s.rect(x - 12, y - 4, x + 13, y), hexc(c)); s.fill(s.rect(x - 14, y - 4.6, x - 8, y - 1), hexc('ffffff')); s.fill(s.disc(x - 9, y - 4.6, 2.4), hexc('b98a62')); s.fill(s.disc(x - 10, y - 5.6, 2.2) & (s.Y < y - 5), hexc(hr)); s.fill(s.rect(x + 1, y - 4, x + 3, y), hexc('c04038'))
    bar_(s, 120, 64, 148, 77, '5a8a88'); s.fill(ell(s, 134, 72, 6, 2.6), hexc('d8b070')); s.fill(s.line([(139, 71), (142, 66)], 2), hexc('d8b070')); [s.fill(s.rect(a, 73, a + 1.2, 76), hexc('d8b070')) for a in (130, 137)]                                                     # 관광 안내소의 낙타
    tariq(s, 262, 95, 3.4); fig(s, 330, 99, 3.4, **TAE, sword=True); fig(s, 360, 100, 3.4, **HAN); ver(s, 392, 97, 2.9); asl(s, 304, 92, 2.6, True); s.lamps += [(330, 30, 120, hexc('ff8a68'), .4)]; return s

# ================================================================ 전선 기지
def base_day(s, seed, wall=22, tag=False):
    s.sky(horizon=58, cloud_y=(4, 16)); fogwall(s, 58, wall, seed + 1, .96, .5); dunes(s, 55, seed % 7 + 1, 'd8a870', 4, .15); tents(s, 62, 22, .42, seed + 2, hz=.18, tag=tag); tents(s, 69, 14, .74, seed + 3, hz=.06, tag=tag)
@scene
def cai_water():
    """전선 기지: 줄 맞춘 천막, 그 너머에 선 붉은 벽, 물통을 안고 뛰어오는 사람"""
    s = Scene('red', 4061); base_day(s, 4062); m = s.rect(0, 70, W, H); s.fill(m, s.vgrad([(70, hexc('dcb074')), (H, hexc('c8965c'))])); s.fill(m & (s.noise(7, 1.8, 2, seed=4063) > .62), hexc('b88850'), .6)
    stent(s, 52, 90, 78, 40, 'efe4c8'); s.fill(s.rect(50, 58, 58, 66) , hexc('f8f4ea')); s.fill(s.rect(52.6, 59.4, 55.4, 64.6) | s.rect(51.4, 60.8, 56.6, 63.2), hexc('c83a34')); truck(s, 372, 92, 1.7, -1, tarp='8c9a80')
    for x, y, k, c in ((116, 80, 1.9, 'b8986c'), (128, 81, 1.9, '6a8a80'), (140, 79, 1.8, 'c8785a'), (152, 81, 1.9, 'e0d0a8'), (96, 82, 2.0, '7a5a4c')): fig(s, x, y, k, hair='1c1a20', coat=c, skin='b08058', legs=c)
    [bar_(s, x, 74, x + 6, 81, '4aa09a') or bar_(s, x + 1.4, 72, x + 4.6, 74, '2a6a68') for x in (164, 172, 180)]; mesha(s, 206, 94, 3.5, bottle=True); s.fill(s.line([(196, 95), (188, 96)], 1), hexc('fff0d0'), .8); s.fill(s.line([(194, 90), (187, 90.6)], 1), hexc('fff0d0'), .6)
    fig(s, 262, 99, 3.5, **TAE, sword=True); fig(s, 290, 100, 3.5, **HAN); ver(s, 318, 97, 3.0); s.glowfill(s.disc(214, 76, 1.4), hexc('ffffff'), .9); s.lamps += [(208, 78, 46, hexc('fff4d8'), .5)]; return s

@scene
def cai_map():
    """지도 천막: 문짝으로 만든 책상, 지도 위의 돌 일곱 개. 다섯은 까맣고 둘은 희다"""
    s = Scene('red', 4071); s.fill(np.ones((H, W), bool), hexc('cfae7c')); s.fill(s.poly([(0, 0), (W, 0), (W, 16), (205, 2), (0, 16)]), hexc('a8845a')); [s.fill(s.line([(205 + i * 14, 0), (205 + i * 62, 74)], 1), hexc('b8946a')) for i in range(-6, 7)]; op = s.poly([(150, 74), (158, 22), (252, 22), (260, 74)]); s.fill(op, s.vgrad([(22, hexc('d07850')), (56, hexc('8a2430')), (74, hexc('d8a870'))]), lit=False); keep = s.rgb.copy(), s.emis.copy()
    fogwall(s, 64, 30, 4072, .95, .5); tents(s, 67, 7, .5, 4073, 156, 254, .1); s.fill(s.rect(140, 67.6, 270, 76), hexc('d8ac70'), lit=False); q = ~op; s.rgb[q], s.emis[q] = keep[0][q], keep[1][q]; [s.fill(s.poly([(205 + d * 55, 74), (205 + d * 47, 22), (205 + d * 62, 20), (205 + d * 72, 74)]), hexc('e4cc9c')) for d in (-1, 1)]; bar_(s, 86, 6, 90, 82, '7a5a3c'); bar_(s, 320, 6, 324, 82, '7a5a3c')
    s.fill(s.rect(0, 74, W, H), s.vgrad([(74, hexc('c89a64')), (H, hexc('b08450'))])); bar_(s, 10, 30, 74, 58, 'e8e0cc'); [s.fill(s.line([(16, 54 - a), (30, 48 - a * .6), (48, 42 - a), (68, 34 - a * .2)], 1), hexc(c)) for a, c in ((0, 'b43438'), (6, '2a8a88'))]; bar_(s, 338, 50, 400, 80, 'b8c4c0'); bar_(s, 340, 52, 398, 78, 'd8e0da'); bar_(s, 366, 52, 368, 78, '9aa8a4'); s.glowfill(s.disc(345, 55, 1), hexc('5ae0a0'), .9); boxm(s, 344, 50, 22, 10, 'c89a5c'); boxm(s, 370, 50, 24, 12, '9aa088')     # 냉동고
    m = s.poly([(112, 76), (298, 76), (318, 92), (92, 92)]); s.fill(m, hexc('8a6844')); bar_(s, 92, 92, 318, 94.4, '6a4c30'); [bar_(s, x, 94, x + 4, H, '5a4028') for x in (100, 306)]; s.fill(s.disc(300, 85, 1.6), hexc('d8b060')); mp = s.poly([(126, 77.4), (282, 77.4), (296, 90.6), (110, 90.6)]); s.fill(mp, hexc('f0e2bc')); s.fill(mp & (s.Y > 86), hexc('d88a70'), .8); s.fill(mp & (np.abs(s.X - 176 - np.sin(s.Y * .5) * 5) < 3), hexc('4aa09a'))
    for x, y, c in ((142, 87.6, 0), (164, 85, 0), (198, 88.4, 0), (224, 84.4, 0), (246, 88.8, 0), (208, 81.4, 1), (266, 82, 1)): s.fill(ell(s, x, y + 1, 4.4, 2), hexc('8a6844'), .6); s.fill(ell(s, x, y - .6, 4, 2.4), hexc('201c22' if not c else 'fffdf4')); s.fill(ell(s, x - 1, y - 1.4, 1.6, .8), hexc('6a6068' if not c else 'ffffff'))
    s.fill(ell(s, 290, 80, 6, 2.2), hexc('d8a050')); naser(s, 236, 78.6, 3.2, arm='out'); s.fill(s.rect(222, 76, 250, 79), hexc('8a6844'), 0); s.fill(ell(s, 248.4, 60, 3.2, 2), hexc('e0ac5c')); fig(s, 122, 101, 3.6, **TAE, sword=True); fig(s, 288, 102, 3.6, **HAN); asl(s, 344, 96, 2.8, True); ver(s, 78, 96, 3.0); lantern(s, 205, 14, 1.4, r=90, cord=10); return s

@scene
def cai_front():
    """전선의 마당: 정화등 두 개 사이, 빨랫줄과 등받이 없는 의자 하나"""
    s = Scene('red', 4081); s.sky(horizon=56, cloud_y=(4, 16)); fogwall(s, 56, 14, 4082, 1.0, .55); dunes(s, 53, 3, 'd0985f', 4, .12); m = s.rect(0, 62, W, H); s.fill(m, s.vgrad([(62, hexc('dcae72')), (H, hexc('c48f56'))])); s.fill(m & (s.noise(7, 1.8, 2, seed=4083) > .6), hexc('b48450'), .6)
    for i in range(30): s.fill(ell(s, 6 + i * 14, 62.6 + (i % 2), 7.4, 2.8), hexc('b8986c' if i % 2 else 'a88858'))                                                                       # 모래주머니
    plamp(s, 66, 74, 1.36); plamp(s, 346, 74, 1.36); s.fill(s.line([(110, 50), (205, 57), (300, 50)], 1), hexc('6a5a4c')); [bar_(s, x, 48, x + 2, 78, '7a5a3c') for x in (109, 299)]
    for x, c, w, h in ((122, 'f0e8d4', 14, 14), (142, '5a8a80', 10, 12), (158, 'e4d4b0', 16, 15), (182, 'c8685a', 10, 11), (200, 'f4eee0', 12, 15), (220, '8a9478', 14, 13), (242, 'f0e8d4', 11, 12), (262, 'd8b070', 16, 13)): y = 50 + 7 * (1 - ((x + w / 2 - 205) / 95) ** 2); s.fill(s.poly([(x, y), (x + w, y), (x + w + 1.5, y + h), (x + 1, y + h)]), hexc(c)); s.fill(s.rect(x + w * .7, y, x + w, y + h), hexc(c) * .86)
    s.fill(ell(s, 205, 84, 11, 2), hexc('8a5c38')); s.fill(s.rect(195, 78, 215, 81), hexc('9a7048')); [s.fill(s.line([(205 + a, 81), (205 + a * 1.2, 91)], 2), hexc('7a5434')) for a in (-8, 8)]; fig(s, 150, 88, 2.7, hair='1c1a20', coat='8a8460', legs='6a6448', skin='b08058'); fig(s, 248, 90, 2.7, hair='2a2020', coat='8a8460', legs='6a6448', skin='b98a62')
    for x, y in ((104, 92), (270, 95)): s.fill(s.rect(x, y - 5, x + 26, y), hexc('9a8a60')); s.fill(s.disc(x + 3, y - 5.6, 2.8), hexc('b08058')); s.fill(s.disc(x + 2, y - 6.6, 2.4) & (s.Y < y - 5.6), hexc('1c1a20')); s.fill(s.rect(x + 8, y - 6, x + 26, y - 1), hexc('6a7a8a'))
    s.fill(ell(s, 180, 95, 9, 2.6), hexc('5a4438')); s.glowfill(s.poly([(175, 95), (180, 86), (185, 95)]), hexc('ff9a48'), .9); s.fill(ell(s, 180, 88, 6, 3), hexc('4a4a48')); steam_(s, 180, 84, 4); return s

@scene
def cai_camp():
    """난민촌의 천막 골목: 골목 이름 팻말, 빨래, 화덕의 연기, 뛰는 아이들"""
    s = Scene('cai', 4091); s.sky(horizon=50, cloud_y=(6, 24)); s.fill(s.rect(0, 44, W, 56), hexc('d8806a'), .5, lit=False); fog(s, 48, 5, .6, 4092, 'e8a080'); dunes(s, 50, 2, 'e4c084', 3, .2); tents(s, 58, 24, .4, 4093, hz=.24); tents(s, 64, 16, .6, 4094, hz=.12)
    m = s.rect(0, 64, W, H); s.fill(m, s.vgrad([(64, hexc('e8c488')), (H, hexc('d0a468'))])); s.fill(m & (s.noise(7, 1.8, 2, seed=4095) > .6), hexc('c4985c'), .6)
    for x, y, w, h, c in ((122, 76, 46, 27, 'e8dcbc'), (288, 76, 46, 27, 'dcd4c0'), (66, 90, 78, 44, 'f0e6cc'), (346, 90, 80, 44, 'ecdcb4')): stent(s, x, y, w, h, c)
    for x, y, d in ((168, 78, 1), (244, 80, -1)): bar_(s, x, y - 22, x + 1.8, y, '8a6240'); s.fill(s.poly([(x - 9 * d + 1, y - 21), (x + 11 * d + 1, y - 21), (x + 14 * d + 1, y - 17.5), (x + 11 * d + 1, y - 14), (x - 9 * d + 1, y - 14)]), hexc('2a8a88')); [s.fill(s.rect(x - 5 + i * 4, y - 19, x - 3 + i * 4, y - 16), hexc('fbf4e0')) for i in range(3)]
    s.fill(s.line([(104, 52), (170, 60)], 1) | s.line([(250, 60), (308, 52)], 1), hexc('8a6240')); [s.fill(s.rect(x, y, x + 8, y + 9), hexc(c)) for x, y, c in ((112, 54, 'c8685a'), (124, 55.4, 'f4eee0'), (137, 57, '5a9a94'), (152, 58.6, 'f0c050'), (258, 59, 'f4eee0'), (272, 57, '7a9ab0'), (286, 55.6, 'e8a870'))]
    s.fill(ell(s, 205, 78, 11, 7) & (s.Y < 79), hexc('b07850')); s.glowfill(ell(s, 205, 77, 4.6, 3.4) & (s.Y < 79), hexc('ff9a48'), .9); s.fill(s.rect(203, 62, 207, 72), hexc('9a6844')); steam_(s, 205, 58, 7, .45); s.fill(ell(s, 224, 80, 7, 1.6), hexc('8a6240')); [s.fill(ell(s, 224, 78 - i * 1.6, 5, 1.2), hexc('e8b468')) for i in range(4)]
    for x, y, k, c, hr in ((186, 84, 2.3, 'c87858', '1c1a20'), (232, 86, 2.4, '5a8a88', '3a2a22'), (150, 92, 1.8, 'f0c050', '1c1a20'), (166, 94, 1.7, 'e8604a', '2a2020'), (178, 97, 1.6, '4aa0a0', '1c1a20')): fig(s, x, y, k, hair=hr, coat=c, legs='6a5a48', skin='b98a62', arm='up' if k < 2 else None)
    s.fill(s.disc(194, 97, 2.4), hexc('f8f4ea')); bar_(s, 262, 84, 286, 98, 'b83c38'); bar_(s, 260, 81, 288, 85, 'd05048'); bar_(s, 268, 87, 280, 88.6, '3a1818'); [bar_(s, 266 + i * 5, 79 - i, 273 + i * 5, 82 - i, 'fbf6e4') for i in range(3)]; return s     # 우편함

@scene
def cai_hospital():
    """체육관 병원: 농구대에 걸린 수액 봉지, 줄지은 침상, 점수판"""
    s = Scene('cai', 4101); s.fill(np.ones((H, W), bool), hexc('d8c8a0')); s.fill(s.rect(0, 0, W, 8), hexc('a89468')); [s.fill(s.line([(x, 0), (x + 12, 8), (x + 24, 0)], 1), hexc('7a6a4c')) for x in range(0, W, 24)]; [s.fill(s.rect(x, 12, x + 40, 28), s.vgrad([(12, hexc('d88a68')), (28, hexc('f0c898'))]), lit=False) or s.fill(s.rect(x + 19, 12, x + 21, 28) | s.rect(x, 19, x + 40, 20), hexc('a89468')) for x in (12, 66, 304, 358)]
    bar_(s, 0, 46, W, 64, '6aa49c'); bar_(s, 0, 45, W, 47, 'f0e6c8'); bar_(s, 160, 8, 250, 30, '24302e'); [s.glowfill(s.rect(a, 12, a + 6, 24) & ~s.rect(a + 2, 14, a + 4, 17) & ~s.rect(a + 2, 19, a + 4, 22), hexc(OR), .9) for a in (168, 178, 226, 236)]; [s.glowfill(s.rect(204, y, 206, y + 2), hexc(OR), .9) for y in (15, 20)]; s.lamps.append((205, 18, 60, hexc('ffb060'), .3))
    floor_(s, 64, 'cfa468', 'wood'); s.fill(np.abs(np.hypot((s.X - 205) / 5.4, (s.Y - 84)) - 13) < .5, hexc('b8483c'), .8); s.fill(s.poly([(0, 64), (W, 64), (W, 65), (0, 65)]), hexc('f4e4bc'))
    bar_(s, 118, 22, 121, 66, '6a5a48'); bar_(s, 100, 16, 140, 36, 'f4f0e2'); bar_(s, 112, 24, 128, 33, 'c04038'); bar_(s, 113.4, 25.4, 126.6, 31.6, 'f4f0e2'); s.fill(ell(s, 120, 37, 8, 1.6), hexc('e06a3c')); [bar_(s, x, 40, x + 5, 49, 'c8ecea') or bar_(s, x + .8, 44, x + 4.2, 48, '8accc8') or s.fill(s.line([(x + 2.5, 49), (x + 2.5 + b, 70)], 1), hexc('d8ecec')) for x, b in ((110, -14), (118, 0), (126, 14))]
    r = rnd(4102)
    for y, k, n in ((70, .8, 9), (82, 1.15, 6)):
        for i in range(n):
            x = 14 + i * (W - 10) / n
            if abs(x + 16 * k - 205) < 26 and y > 80: continue
            s.fill(s.rect(x, y - 3 * k, x + 32 * k, y), hexc('f4efe0')); s.fill(s.rect(x + 9 * k, y - 4.4 * k, x + 32 * k, y), hexc(('5a9a94', 'c8a468', 'b8b4a0', '7a8a6c')[int(r.integers(4))])); s.fill(s.rect(x, y - 5 * k, x + 8 * k, y - 2 * k), hexc('ffffff')); s.fill(s.disc(x + 5 * k, y - 4.8 * k, 2 * k), hexc('b08058')); s.fill(s.disc(x + 4.4 * k, y - 5.6 * k, 1.9 * k) & (s.Y < y - 4.8 * k), hexc(('1c1a20', '3a2a22', '8a8a8c')[int(r.integers(3))])); s.fill(s.rect(x, y, x + 1.4, y + 5 * k) | s.rect(x + 31 * k, y, x + 32 * k, y + 5 * k), hexc('8a8a80')); s.fill(s.rect(x + 28 * k, y - 8 * k, x + 32 * k, y - 4 * k), hexc('fbf8ee' if r.random() < .5 else 'd8c8a0'))
    nadia(s, 214, 95, 3.7); fig(s, 64, 98, 2.8, hair='1c1a20', coat='f4f0e4', legs='5a8a88', skin='b08058'); s.fill(s.rect(330, 90, 356, 92), hexc('b8b4a8')); bar_(s, 332, 84, 340, 90, 'f4f0e4'); bar_(s, 344, 82, 349, 90, '6ab0a8'); [s.fill(s.disc(x, 97, 2), hexc('4a4a48')) for x in (334, 352)]; bar_(s, 331, 92, 355, 95.6, '9a968a'); return s

@scene
def cai_mansion():
    """나일 섬의 하얀 저택: 물을 뿜는 분수, 강가 테라스의 작은 탁자와 잔 둘"""
    s = Scene('caie', 4111); s.sky(horizon=54, cloud_y=(8, 26)); water(s, 52, H, 4112); cairo(s, 53, 4113, .5, .62, .4, 150, W, 'b2'); s.rgb[s.Y >= 53] = s.rgb[s.Y >= 53]; ctower(s, 236, 11, -4, 53)
    for i in range(3): fx = 268 + i * 44; felucca(s, fx, 60 + i * 1.6, .5, 1, .3)
    wc, ws = hexc('fbf4e2'), hexc('d4b898'); s.fill(s.poly([(0, 66), (176, 66), (210, H), (0, H)]), hexc('d8b888')); s.fill(s.rect(0, 12, 132, 72), wc); s.fill(s.rect(104, 12, 132, 72), ws); bar_(s, -2, 9, 136, 13, 'fffaf0'); bar_(s, -2, 38, 134, 40, 'e8d4b0'); s.fill(ell(s, 52, 10, 26, 17) & (s.Y < 10), hexc('2a8a88')); s.fill(ell(s, 46, 8, 14, 12) & (s.Y < 10), hexc('4ab0a8')); bar_(s, 51, -8, 53, 0, 'e0b040')
    for x in (6, 28, 50, 72): m = arch(s, x, x + 15, 44, 72, '6a4a3a'); s.glowfill(m & s.rect(x + 2, 50, x + 13, 72), hexc('ffc070'), .5)
    for x in (8, 30, 52, 74): arch(s, x, x + 11, 18, 35, None); screen(s, x, 21, x + 11, 35, '7a5236', 'ffd08a', 3)
    m = arch(s, 108, 126, 40, 72, '5a3e34'); s.glowfill(s.rect(112, 50, 122, 72), hexc('ffb860'), .4); bar_(s, 112, 30, 124, 35, 'd8a840')
    for x, h in ((148, 54), (20, 46)): palm(s, x, 78, h, 4114 + x)
    s.fill(ell(s, 74, 90, 40, 6), hexc('f4ead0')); s.fill(ell(s, 74, 89, 36, 4.4), hexc('5ab8b0')); s.fill(s.rect(71, 72, 77, 88), hexc('f4ead0')); s.fill(ell(s, 74, 72, 14, 2.6), hexc('fffaf0')); [s.fill(s.line([(74, 66)] + [(74 + d * t * 20, 66 - 10 * np.sin(t * 3.0) + t * 20) for t in np.linspace(.1, 1, 8)], 1), hexc('eafffb'), .9, lit=False) for d in (-1, -.55, .55, 1)]
    t = s.poly([(150, 80), (W, 74), (W, H), (140, H)]); s.fill(t, hexc('e4cca0')); s.fill(t & ((s.X + s.Y * 1.4).astype(int) % 26 < 13) & ((s.Y.astype(int) - 74) % 12 < 6), hexc('d0b080')); [bar_(s, x, 66, x + 3, 79 - (x - 150) * .02, 'fbf4e2') for x in range(166, W, 9)]; s.fill(s.poly([(160, 66), (W, 62), (W, 65), (160, 69)]), hexc('fffaf0'))
    s.fill(ell(s, 292, 86, 20, 4), hexc('fbf4e2')); s.fill(ell(s, 292, 87.4, 20, 3.6) & (s.Y > 87), hexc('c8a878')); bar_(s, 290, 88, 294, 99, '8a6a48'); s.fill(ell(s, 292, 100, 9, 2), hexc('8a6a48')); [s.fill(s.poly([(x - 3, 81), (x + 3, 81), (x + 2, 85.4), (x - 2, 85.4)]), hexc('ffffff')) or s.fill(ell(s, x, 81, 3, .9), hexc('1c1210')) or s.fill(ell(s, x, 86, 4.4, 1.2), hexc('ffffff')) or steam_(s, x, 78, 4) for x in (284, 301)]; s.fill(s.disc(293, 84.6, 1.2), hexc('e88a30')); [s.fill(s.disc(289 + i * 1.8, 87.6 + (i % 2) * .5, .8), hexc('e89a38')) for i in range(5)]
    for x, d in ((262, 1), (322, -1)): s.fill(s.poly([(x - 7, 92), (x + 7, 92), (x + 6, 95), (x - 6, 95)]), hexc('2a8a88')); bar_(s, x - 7 * d - 1.4, 76, x - 7 * d + 1.4, 95, '8a6a48'); bar_(s, x - 6, 95, x - 4.4, H, '8a6a48'); bar_(s, x + 4.4, 95, x + 6, H, '8a6a48')
    lantern(s, 384, 58, 1.3, r=60); s.lamps += [(66, 56, 70, hexc('ffb860'), .5)]; return s

# ================================================================ 트럭 다섯 대
def pit(s, x, y, a, b, deep=True):
    d = np.hypot((s.X - x) / a, (s.Y - y) / b); an = np.arctan2((s.Y - y) / b, (s.X - x) / a); m = d < 1; s.fill(m, hexc('c8925a')); [s.fill(m & (d < q), hexc(c)) for q, c in ((.84, 'b47c48'), (.66, '96603a'), (.48, '6e402c'), (.30, '3a1e1c'))]; s.fill(m & (np.sin(an * 5 + d * 13) > .55), hexc('e4b478'), .55); s.fill(np.abs(d - 1) < .03, hexc('f0cc90'))
    if deep:
        s.fill(d < .2, hexc('140a0c'))
        for q, n, l in ((.50, 26, 5.4), (.36, 20, 4.2), (.24, 14, 3)):
            for i in range(n): t = i / n * 6.283 + q * 3; px, py = x + np.cos(t) * a * q, y + np.sin(t) * b * q; s.fill(s.poly([(px - 1.7, py - .4), (px + 1.7, py - .4), (px - np.cos(t) * l, py - np.sin(t) * l * .5 + l * .5)]), hexc('f8ecd0'))
def sandarm(s, x, y, tx, ty, w=12): s.fill(s.poly([(x - w, y), (tx - w * .4, ty + 2), (tx - w * .7, ty - 5), (tx - w * .1, ty - 1), (tx + w * .3, ty - 6), (tx + w * .5, ty + 2), (x + w, y)]), hexc('b07a48')); s.fill(s.poly([(x, y), (tx, ty), (tx + w * .5, ty + 2), (x + w, y)]), hexc('8a5834'))
@scene
def cai_trucks():
    """마른 골짜기의 구덩이: 도는 모래, 원을 그린 이빨 세 줄, 비탈에 박힌 트럭"""
    s = Scene('red', 4121); s.sky(horizon=40, cloud_y=(2, 12)); fogwall(s, 47, 20, 4122, .8, .3); r = rnd(4123)
    for d in (-1, 1): m = s.poly([(205 + d * 60, 46), (205 + d * 110, 22), (205 + d * 160, 16), (205 + d * 215, 4), (205 + d * 215, 62), (205 + d * 60, 56)]); s.fill(m, hexc('b87a4c')); s.fill(m & ((s.Y + np.sin(s.X / 17) * 2).astype(int) % 7 < 2), hexc('8e5638')); s.fill(m & (s.noise(12, 4, 3, seed=4124) > .6), hexc('d49a60'))
    m = s.rect(0, 46, W, H); s.fill(m, s.vgrad([(46, hexc('d8a468')), (H, hexc('c48c54'))])); s.fill(m & (s.noise(8, 1.8, 2, seed=4125) > .6), hexc('b07a48'), .6); pit(s, 205, 76, 150, 24)
    for x, y, k, d, t in ((92, 74, .9, 1, .34), (150, 62, .72, 1, .3), (262, 61, .72, -1, .3), (322, 72, .9, -1, .36), (290, 96, 1.1, -1, -.16)): sandarm(s, x + d * 6, y + 12, x - d * 2, y - 2, 11 * k); truck(s, x, y, k, d, tilt=t); sandarm(s, x + d * 12, y + 10, x + d * 9, y - 6, 6 * k)
    for x, y in zip(r.uniform(60, 350, 60), r.uniform(40, 96, 60)): s.fill(s.line([(x, y), (x + 5, y - 1.4)], 1), hexc('f0cc90'), .7, lit=False)
    mesha(s, 34, 95, 3.1); asl(s, 62, 97, 2.9, True); fig(s, 366, 99, 3.3, **TAE, sword=True); fig(s, 391, 98, 3.3, **HAN); return s

@scene
def cai_cheer():
    """기지로 돌아오는 길: 양쪽에 늘어선 사람들, 트럭 지붕으로 날아오는 납작한 빵"""
    s = Scene('cai', 4131); s.sky(horizon=50, cloud_y=(4, 22)); s.fill(s.rect(0, 44, W, 54), hexc('e0906c'), .5, lit=False); dunes(s, 48, 4, 'e4c084', 4, .16); tents(s, 56, 22, .5, 4132, hz=.16); m = s.rect(0, 58, W, H); s.fill(m, s.vgrad([(58, hexc('e8c488')), (H, hexc('cfa264'))])); s.fill(s.poly([(150, 58), (260, 58), (372, H), (38, H)]), hexc('d8b078')); [s.fill(s.poly([(205 + d * 16, 60), (205 + d * 20, 60), (205 + d * 66, H), (205 + d * 54, H)]), hexc('c09258'), .7) for d in (-1, 1)]
    r = rnd(4133); cols = ('c86a50', '4a9a94', 'f0e4c8', 'e0b050', '7a6a8a', 'a8b088', 'b88a5c', '5a7a90')
    for row, (y, k, n) in enumerate(((66, 1.7, 13), (74, 2.1, 11), (84, 2.7, 8), (97, 3.4, 6))):
        for d in (-1, 1):
            for i in range(n): x = 205 + d * ((36 + row * 24) + i * (150 - row * 16) / n * 1.12 + r.uniform(-2, 2)); (fig(s, x, y + r.uniform(-1, 1), k, hair=('1c1a20', '3a2a22', 'e8e0d0', '2a2426', 'c8685a')[int(r.integers(5))], coat=cols[int(r.integers(8))], legs='6a5a48', skin=('b08058', '9a6a48', 'c89a70')[int(r.integers(3))], arm='up' if r.random() < .6 else None) if -6 < x < W + 6 else None)
    s.fill(s.rect(174, 50, 236, 78), hexc('8a9478')); s.fill(s.rect(174, 50, 236, 53), hexc('b0b898')); s.fill(s.rect(180, 54, 230, 66), hexc('4a6a70')); s.fill(s.poly([(180, 54), (204, 54), (190, 66), (180, 66)]), hexc('8ab0b0')); s.fill(s.rect(172, 68, 238, 82), hexc('c8b48c')); [s.fill(s.rect(190, y, 220, y + 1.4), hexc('6a5a44')) for y in (71, 74, 77)]; [s.glowfill(s.disc(x, 74, 3), hexc('fff0c0'), .5) for x in (180, 230)]; [s.fill(s.rect(x, 80, x + 10, 90), hexc('22201f')) for x in (174, 226)]; bar_(s, 170, 81, 240, 84, '6a5a48')
    asl(s, 188, 51, 2.4, True, arm='up'); mesha(s, 206, 51, 2.3); fig(s, 222, 51, 2.4, **TAE); fig(s, 234, 51.4, 2.4, **HAN)
    for x, y, a in ((150, 26, .3), (168, 36, -.4), (136, 44, .6), (246, 22, -.3), (262, 34, .5), (281, 45, -.5), (214, 16, .1), (188, 20, .4), (232, 32, -.2), (304, 52, .3), (112, 54, -.3)): u = ((s.X - x) * np.cos(a) + (s.Y - y) * np.sin(a)) / 5.4; v = (-(s.X - x) * np.sin(a) + (s.Y - y) * np.cos(a)) / 2.2; s.fill(u * u + v * v < 1, hexc('e0a858')); s.fill((u + .1) ** 2 + (v + .3) ** 2 < .5, hexc('f8d898'))
    return s

@scene
def cai_wrist():
    """해 진 뒤의 물탱크 옆: 상자에 앉은 사람의 손에서 번지는 하얀빛"""
    s = Scene('redn', 4141); s.sky(horizon=60, cloud_y=(20, 40)); fogwall(s, 62, 44, 4142, .75, .3); tents(s, 64, 15, .6, 4143, hz=.2, cols=('9a8a70', '8a7c68', 'a8987c')); [s.glowfill(s.disc(x, 62, 1), hexc(OR), 1.0) for x in range(18, W, 41)]; m = s.rect(0, 66, W, H); s.fill(m, s.vgrad([(66, hexc('8a7050')), (H, hexc('6a5640'))])); s.fill(m & (s.noise(7, 1.8, 2, seed=4144) > .6), hexc('58462f'), .6)
    t = s.rect(24, 12, 116, 62); s.fill(t, hexc('5a9a94')); s.fill(t & (s.X > 84), hexc('3a6a68')); s.fill(t & (s.X < 34), hexc('8ac4bc')); [s.fill(s.rect(24, y, 116, y + 1), hexc('34605e')) for y in (24, 37, 50)]; s.fill(ell(s, 70, 12, 46, 6), hexc('7ab8b0')); [bar_(s, x, 62, x + 5, 92, '6a5a48') for x in (28, 66, 106)]; s.fill(s.line([(30, 90), (108, 64)], 1) | s.line([(30, 64), (108, 90)], 1), hexc('6a5a48')); bar_(s, 116, 54, 124, 57, '9aa09a'); bar_(s, 122, 56, 125, 61, '9aa09a'); [s.fill(s.rect(123, y, 124.4, y + 2), hexc('c8f0f0'), .9, lit=False) for y in (64, 71, 79, 86)]; s.fill(ell(s, 124, 92, 8, 1.8), hexc('4a7a80'))
    boxm(s, 176, 96, 34, 15, 'b8905c'); boxm(s, 212, 97, 22, 11, '9a8a5c'); boxm(s, 180, 81, 16, 8, 'c8a468', False); mesha(s, 200, 92, 4.4); s.fill(s.rect(192, 84, 210, 97), hexc('b8905c'), 0); fig(s, 238, 101, 4.6, **{**TAE}, sword=True)
    s.fill(s.line([(207, 66), (222, 72)], 3), hexc('f8f4ea')); s.fill(s.line([(231, 70), (222, 73)], 3), hexc('2c3f66')); s.glowfill(s.disc(221, 72, 3), hexc('ffffff'), 1.2); s.lamps += [(221, 72, 74, hexc('f4fff8'), 1.0), (150, 40, 60, hexc('ffb060'), .3)]; r = rnd(4145); [s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('ffffff'), .9) for x, y in zip(221 + r.normal(0, 13, 26), 68 + r.normal(0, 10, 26))]
    fig(s, 300, 99, 4.2, **HAN); lantern(s, 352, 58, 1.5, r=80, cord=0); bar_(s, 351, 36, 353, 98, '6a5a48'); bar_(s, 340, 74, 364, 77, '8a7450'); bar_(s, 348, 68, 354, 74, 'e8e4d8'); return s

@scene
def cai_roof():
    """정전된 카이로의 옥상: 등불 하나 없는 동네, 강 위의 은하수, 탑이 그 줄을 가른다"""
    s = Scene('cain', 4151); s.sky(horizon=70, clouds=False); r = rnd(4152); band = np.exp(-((s.Y - 26 + (s.X - 205) * .11) / 12) ** 2); n = s.noise(30, 9, 4, seed=4153); s.rgb += (band * np.clip(n - .28, 0, 1) * .85)[..., None] * hexc('a8e0d8'); s.rgb += (np.exp(-((s.Y - 25 + (s.X - 205) * .11) / 5) ** 2) * np.clip(s.noise(18, 5, 3, seed=4154) - .42, 0, 1) * 1.1)[..., None] * hexc('ffe8c0'); s.rgb *= (1 - .5 * np.exp(-((s.Y - 28 + (s.X - 205) * .11) / 3) ** 2) * (s.noise(22, 4, 3, seed=4155) > .60))[..., None]
    for _ in range(420): x = r.uniform(0, W); y = 26 - (x - 205) * .11 + r.normal(0, 10); s.fill(s.rect(x, y, x + 1, y + 1) & (s.Y < 62), hexc(('ffffff', 'ffe8c0', 'b8f0ec')[int(r.integers(3))]), r.uniform(.3, 1), lit=False)
    [s.fill(s.rect(x, y, x + 1, y + 1), hexc('e8ffff'), .8, lit=False) for x, y in zip(r.uniform(0, W, 130), r.uniform(0, 58, 130))]; sx, sy = 372, 44; s.glowfill(s.disc(sx, sy, 1.2), hexc('ffffff'), 1.2); s.fill(s.rect(sx - 5, sy, sx + 6, sy + 1) | s.rect(sx, sy - 5, sx + 1, sy + 6), hexc('ffffff'), .55, lit=False)     # 번호만 있는 별
    water(s, 62, 72, 4156, .5); cairo(s, 63, 4157, .3, .5, 0, 0, W, 'b2'); ctower(s, 150, 10, -4, 62, True, .5); cairo(s, 84, 4158, .05, 1.0, 0, -4, W, 'b3', .08, (6, 16))
    fl = s.poly([(0, 82), (W, 82), (W, H), (0, H)]); s.fill(fl, hexc('6a6250')); s.fill(fl & (s.noise(9, 3, 2, seed=4159) > .6), hexc('7c7460')); bar_(s, 0, 76, W, 84, '7a705a'); bar_(s, 0, 75, W, 77, '9a8e70'); bar_(s, 22, 44, 66, 80, '6a6450'); bar_(s, 20, 42, 68, 45, '8a8066'); bar_(s, 36, 56, 48, 80, '2a3a38')
    s.fill(s.rect(318, 60, 340, 80), hexc('3a5a58')); s.fill(ell(s, 329, 60, 11, 2), hexc('4a7270')); [bar_(s, x, 80, x + 2, 88, '4a4436') for x in (320, 336)]; s.fill(s.line([(300, 82), (306, 50)], 1) | s.line([(300, 56), (314, 53)], 1) | s.line([(301, 61), (312, 58.6)], 1), hexc('4a5450'))
    fig(s, 178, 100, 3.6, **TAE, sword=True); mesha(s, 206, 99, 3.5, arm='up'); fig(s, 236, 101, 3.6, **HAN); s.lamps += [(206, 40, 190, hexc('9ae0dc'), .55), (206, 92, 70, hexc('c8f0e8'), .55)]; return s

@scene
def cai_medal():
    """기지의 위문: 모래 위에 먼저 깐 붉은 양탄자, 카메라 넷, 고개가 기우는 훈장"""
    s = Scene('caie', 4161); s.sky(horizon=56, cloud_y=(6, 24)); fogwall(s, 57, 38, 4162, .8, .3); tents(s, 60, 16, .62, 4163, hz=.12, tag=True); m = s.rect(0, 62, W, H); s.fill(m, s.vgrad([(62, hexc('dcae72')), (H, hexc('b88650'))])); s.fill(m & (s.noise(7, 1.8, 2, seed=4164) > .6), hexc('a87a48'), .6); stent(s, 44, 84, 74, 38, 'ece0c4', True, True); stent(s, 366, 84, 74, 38, 'e4d4b0', True, True)
    s.fill(s.poly([(120, 72), (290, 72), (322, 92), (88, 92)]), hexc('a82830')); s.fill(s.poly([(120, 72), (290, 72), (291, 74), (118.6, 74)]), hexc('d8a840')); s.fill(s.poly([(91, 90), (319, 90), (322, 92), (88, 92)]), hexc('d8a840'))
    for x, d in ((98, 1), (300, -1)): s.fill(s.rect(x - 20, 60, x + 20, 72), hexc('14151a')); s.fill(s.poly([(x - 13, 60), (x - 8, 54), (x + 10, 54), (x + 14, 60)]), hexc('1c1e24')); s.fill(s.poly([(x - 10, 59.6), (x - 7, 55.4), (x + 9, 55.4), (x + 11, 59.6)]), hexc('6a8a90')); s.fill(s.rect(x - 20, 62, x + 20, 63), hexc('4a4e58')); [s.fill(s.disc(x + a, 72, 4), hexc('22201f')) or s.fill(s.disc(x + a, 72, 1.8), hexc('a8a8a0')) for a in (-12, 12)]
    almaz(s, 184, 88, 3.9); mesha(s, 214, 88, 3.6); s.fill(s.line([(209, 64.4), (214, 71), (219, 64.4)], 1), hexc('2a8a88')); s.glowfill(s.disc(214, 73.4, 3), hexc('f0c040'), .5); s.fill(s.disc(214, 73.4, 1.4), hexc('c03830')); s.fill(s.line([(191, 70), (208, 70)], 2), hexc('1c1a22')); [s.fill(s.disc(192 + i * 1.6, 73 + i * 1.2, .9), hexc('e89a38')) for i in range(4)]
    for x, y, d in ((130, 98, 1), (156, 101, 1), (262, 101, -1), (290, 98, -1)): fig(s, x, y, 3.0, hair='2a2426', coat='4a4e54', legs='2a2c32', skin='b98a62'); s.fill(s.rect(x + d * 1 - 3.4, y - 27, x + d * 1 + 3.4, y - 22), hexc('17181c')); s.fill(s.disc(x + d * 3.4, y - 24.4, 1.8), hexc('4a7078'))
    s.glowfill(s.disc(264, 74, 2.4), hexc('ffffff'), 1.0); s.lamps += [(262, 74, 60, hexc('ffffff'), .6), (205, 60, 110, hexc('ffd8a0'), .3)]; naser(s, 330, 94, 3.0); fig(s, 354, 99, 3.3, **TAE, sword=True); fig(s, 380, 100, 3.3, **HAN); ver(s, 62, 96, 3.0); [fig(s, x, 92, 2.7, hair='1c1a20', coat='1c1e24', legs='17181c', skin='b98a62') for x in (34,)]; s.fill(s.disc(40, 74, 4), hexc('e8506a')); s.fill(s.disc(44, 76, 3), hexc('f8f0e0')); return s

@scene
def cai_lamps():
    """밤의 전선: 정화등 두 개, 그 사이에 잠든 사람, 남쪽에서 일어선 벽"""
    s = Scene('redn', 4171); s.sky(horizon=60, clouds=False); fogwall(s, 66, 16, 4172, 1.0, .5); dunes(s, 62, 5, '6a5240', 3); m = s.rect(0, 70, W, H); s.fill(m, s.vgrad([(70, hexc('9a7c56')), (H, hexc('84684a'))])); s.fill(m & (s.noise(7, 1.8, 2, seed=4173) > .6), hexc('6e5439'), .6); [s.fill(ell(s, 6 + i * 14, 70.6 + (i % 2), 7.4, 2.8), hexc('9a8260' if i % 2 else '8a7454')) for i in range(30)]
    plamp(s, 82, 82, 1.6); plamp(s, 330, 82, 1.6); n = s.noise(10, 3, 2, seed=4174); [s.fill(ell(s, x, 17 + 2, 10, 3) & (n > .4), hexc('17121a')) for x in (82, 330)]
    boxm(s, 180, 94, 24, 14, 'b8905c'); boxm(s, 204, 95, 20, 11, 'e8e0cc'); s.fill(s.rect(212, 87, 216, 92) | s.rect(210.6, 88.4, 217.4, 90.4), hexc('c83a34'))
    s.fill(s.poly([(198, 98), (201, 84), (213, 84), (222, 98)]), hexc('f8f4ea')); s.fill(s.poly([(203, 98), (206, 90), (226, 92), (230, 98)]), hexc('b8986c')); b = s.poly([(199, 78), (208, 76), (212, 82), (211, 92), (200, 92)]); s.fill(b, hexc('e4c060')); s.fill(b & (s.Y > 87), hexc('7cc4dc')); s.fill(s.disc(207, 80, 4.4), hexc('f6dcc6')); s.fill(s.disc(205.6, 78, 4.8) & (s.Y < 79.4), hexc('f0cc68')); s.fill(s.rect(202, 75.4, 210, 76.8), hexc('ffffff')); s.fill(s.rect(207, 80, 211, 81), hexc('22222a'), lit=False); s.glowfill(s.disc(211, 90, 1.8), hexc('f0c040'), .4)
    naser(s, 246, 96, 3.3); ver(s, 270, 98, 3.1); asl(s, 140, 96, 3.2, True); fig(s, 296, 101, 3.4, **TAE, sword=True); fig(s, 160, 101, 3.4, **HAN); s.lamps.append((206, 80, 110, hexc('ffc888'), .62)); return s

@scene
def cai_glass():
    """새벽 4시: 유리처럼 굳은 모래에 별이 비친다. 안개는 저만치 물러났다"""
    s = Scene('caid', 4181); s.sky(horizon=54, cloud_y=(20, 34)); r = rnd(4182); [s.fill(s.rect(x, y, x + 1, y + 1), hexc('f4fff8'), .9, lit=False) for x, y in zip(r.uniform(0, W, 90), r.uniform(0, 30, 90))]; fogwall(s, 54, 42, 4183, .8, .2); dunes(s, 53, 3, 'b8946a', 2, .2); g = s.rect(0, 57, W, H); s.fill(g, s.vgrad([(57, hexc('e8c890')), (70, hexc('7aa09a')), (H, hexc('1c4854'))]), lit=False)
    n = s.noise(26, 7, 3, seed=4184); s.fill(g & (n > .58), hexc('c8e8dc'), .28, lit=False); s.fill(g & (n < .36), hexc('0e3440'), .4, lit=False)
    for _ in range(26):
        x, y = r.uniform(0, W), r.uniform(62, 100); pts = [(x, y)]
        for _ in range(3): pts.append((pts[-1][0] + r.uniform(-16, 16), pts[-1][1] + r.uniform(-2, 5)))
        s.fill(s.line(pts, 1) & g, hexc('eafff4'), .55, lit=False)
    [s.fill(s.rect(x, y, x + 1, y + 1) & g, hexc('ffffff'), .95, lit=False) for x, y in zip(r.uniform(0, W, 110), r.uniform(62, H, 110))]; plamp(s, 56, 80, 1.5); plamp(s, 356, 80, 1.5); [streak(s, x, 82, 7, 9, 'ffd890', .55) for x in (56, 356)]
    naser(s, 150, 92, 3.1); s.fill(s.poly([(152, 74), (164, 73), (165, 81), (153, 82)]), hexc('f0e2bc')); mesha(s, 206, 90, 3.0); tariq(s, 92, 92, 2.9); fig(s, 262, 97, 3.4, **TAE, sword=True); fig(s, 292, 98, 3.4, **HAN); fig(s, 372, 91, 2.5, hair='1c1a20', coat='8a8460', legs='6a6448', skin='b08058', arm='up')
    for x, y, h, c in ((206, 91, 18, 'f8f4ea'), (262, 98, 5, '2c3f66'), (292, 99, 5, '23242e'), (150, 93, 9, 'c8ac78')): s.fill(s.rect(x - 5, y, x + 5, y + h) & (s.Y.astype(int) % 2 == 0), hexc(c), .45, lit=False)
    return s

def nile(sun):
    s = Scene('caid' if sun else 'cain', 4191); s.sky(horizon=56, cloud_y=(10, 32)); sx = 262; not sun and s.fill(s.rect(0, 0, W, 57), s.vgrad([(0, hexc('0a2434')), (34, hexc('1c4a58')), (56, hexc('7a8a80'))]), .72, lit=False)
    if sun: s.glowfill(s.disc(sx, 49, 9), hexc('fff0b8'), 1.0); s.rgb += (np.clip(1 - np.hypot((s.X - sx) / 150, (s.Y - 50) / 46), 0, 1) ** 2 * .5)[..., None] * hexc('ffb860'); keep = s.rgb[56:].copy(); cairo(s, 56, 4192, .42, .62, .2 if sun else .35, -4, W, 'b2'); ctower(s, 232, 12, -4, 56); water(s, 56, H, 4193, .6)
    for i in range(22 if sun else 0): y = 57 + i * 2; w = 5 + i * 1.9 + 4 * np.sin(i * 1.7); s.fill(s.rect(sx - w, y, sx + w, y + 1), hexc('ffe4a0'), .85 - i * .024, lit=False)
    felucca(s, 146, 74, 1.12, 1, .06); streak(s, 146, 76, 14, 7, 'f4ecd0', .5); felucca(s, 356, 63, .5, -1, .3)
    b = s.poly([(0, 84), (90, 88), (200, 92), (300, 97), (330, H), (0, H)]); s.fill(b, hexc('a88858')); s.fill(b & (s.noise(8, 2, 2, seed=4194) > .6), hexc('8e7046')); s.fill(s.line([(0, 84), (90, 88), (200, 92), (300, 97)], 1), hexc('ffe8b0'), .8, lit=False); reeds(s, 0, 44, 90, 4195, 26); reeds(s, 352, W, 101, 4196, 30, '2e5a4a')
    [s.fill(s.poly([(x, 98), (x + 7, 97.4), (x + 7.6, 99.4), (x, 100)]), hexc('8a5a38')) or s.fill(ell(s, x + 1.8, 98, 2, 1), hexc('2a1c18')) for x in (222, 232)]; r = rnd(4197); [s.fill(s.line([(x, y), (x + 3, y - 1.4), (x + 6, y)], 1), hexc('2c4a50'), .9, lit=False) for x, y in ((78, 20), (90, 25), (101, 18), (300, 24), (312, 29))]; not sun and s.lamps.append((240, 90, 110, hexc('d8f0e4'), .55)); return s
@scene
def cai_nile():
    """해 뜨기 전의 나일: 하늘은 남색이고 강은 하늘보다 조금 밝다. 물가의 신발 한 켤레"""
    return nile(False)
@scene
def cai_nile_dawn():
    """해 뜨는 나일: 탑 옆으로 오르는 해, 금빛 강, 바람 없이 떠 있는 돛배"""
    return nile(True)

@scene
def cai_alley():
    """강변 골목의 새벽 찻집: 반쯤 올라간 셔터, 쌓인 찻잔, 어깨에 줄무늬가 있는 고양이"""
    s = Scene('cain', 4201); s.sky(horizon=70, clouds=False); s.fill(s.rect(170, 0, 240, 62), s.vgrad([(0, hexc('14404a')), (40, hexc('4a7a78')), (62, hexc('d8a878'))]), lit=False); ctower(s, 206, 7, -4, 58, False); cairo(s, 62, 4202, .4, .6, .3, 168, 242, 'b2')
    for x0, x1, xi in ((0, 172, 184), (W, 238, 226)): m = s.poly([(x0, -4), (x1, -4), (xi, 14), (xi, 66), (x1, 78), (x0, 88)]); s.fill(m, hexc('9a7c58')); s.fill(m & (s.noise(12, 6, 3, seed=4203 + x1) > .58), hexc('ac8e66'))
    gd = s.poly([(0, 88), (172, 78), (184, 66), (226, 66), (238, 78), (W, 88), (W, H), (0, H)]); s.fill(gd, hexc('7a6a50')); s.fill(gd & (((s.X * .5 + s.Y * 2).astype(int) % 9 == 0) | (s.Y.astype(int) % 6 == 0)), hexc('5e5040'), .7); s.fill(s.poly([(190, 66), (220, 66), (262, H), (150, H)]), hexc('a89070'), .35)
    bar_(s, 24, 26, 146, 84, '4a3a2c'); s.glowfill(s.rect(28, 46, 142, 82), hexc('e8a050'), .42); [bar_(s, 28, y, 142, y + 3.4, '5a8a88') or bar_(s, 28, y + 3.4, 142, y + 4, '2a4a4a') for y in range(28, 48, 4)]; bar_(s, 18, 18, 152, 26, '2a7a78'); [s.fill(s.rect(x, 20, x + 5, 24), hexc('f8e8b8')) for x in (52, 60, 70, 78, 90, 98, 108)]; bar_(s, 34, 66, 136, 84, '7a5234'); bar_(s, 32, 64, 138, 67, 'c08a50')
    [s.fill(s.rect(x, 58, x + 4, 64), hexc('fff4dc')) or s.fill(s.rect(x, 60, x + 4, 63.4), hexc('b04a30')) for x in (42, 49, 56)]; s.fill(ell(s, 84, 58, 9, 6), hexc('c88a40')); s.fill(s.poly([(92, 56), (100, 50), (101, 53), (93, 60)]), hexc('c88a40')); steam_(s, 84, 48, 4); [s.fill(ell(s, 116, 63 - i * 1.8, 7, 1.4), hexc('e8b468')) for i in range(4)]
    s.fill(ell(s, 166, 91, 12, 2.6), hexc('c88a40')); bar_(s, 165, 92, 167, 101, '6a4a30'); [s.fill(s.rect(x, 85, x + 3.4, 90), hexc('fff4dc')) for x in (160, 168)]; bar_(s, 128, 92, 146, 95, '8a5a38'); [bar_(s, x, 95, x + 2, 102, '5a3e28') for x in (129, 143)]; bar_(s, 262, 40, 290, 84, '6a4a34'); bar_(s, 266, 44, 286, 84, '8a6244'); screen(s, 306, 26, 344, 56, '6a4630', '2a3a38'); screen(s, 362, 34, 398, 60, '6a4630', 'c88a48')
    fig(s, 262, 99, 3.8, **HAN); cat(s, 250, 100, 1.5, 'd8a868', 1, True); [s.fill(s.line([(246 + i * 2.6, 95.4), (248 + i * 2.6, 93.6)], 1), hexc('6a4424')) for i in range(3)]; lantern(s, 158, 34, 1.4, r=70, cord=16); s.lamps += [(84, 60, 100, hexc('ffb050'), .8), (240, 84, 70, hexc('ffc890'), .5), (205, 40, 60, hexc('ffc8a0'), .3)]; return s

# ================================================================ 허브: 강가의 도시
def city(theme, seed, wins):
    s = Scene(theme, seed); night = theme == 'cain'; s.sky(horizon=54, cloud_y=(8, 28) if not night else (20, 40)); s.fill(s.rect(0, 44, W, 56) & (s.X > 280), hexc('c84a40' if not night else '7a2028'), .32, lit=False); cairo(s, 55, seed + 1, .5, .55, wins, -4, W, 'b1', .12)
    for x, w, h in ((34, 34, 17), (62, 26, 13), (10, 20, 10)): m = s.poly([(x - w / 2, 55), (x, 55 - h), (x + w / 2, 55)]); s.fill(m, s.haze(.4)('b1') * 1.04); s.fill(m & (s.X > x), s.haze(.4)('b2'))                                                     # 옛 무덤들
    ctower(s, 124, 17, -6, 58); water(s, 58, H, seed + 2, .6); streak(s, 124, 60, 9, 12, 'fff0c8' if not night else 'ffc070', .5)
    if wins: [streak(s, x, 60, 2.4, 6, 'ffb860', .5) for x in range(168, 400, 23)]
    m = s.poly([(232, 64), (300, 60), (W, 58), (W, 76), (250, 78)]); s.fill(m, s.C('b1') * .94); reeds(s, 236, 300, 78, seed + 3, 9, '4a7a54'); keep = s.rgb.copy(), s.emis.copy(), s.lit.copy(); cairo(s, 74, seed + 4, .06, 1.12, wins * 1.2, 256, W + 8, 'b1', .14, (16, 40)); [palm(s, x, 78, h, seed + x) for x, h in ((262, 30), (318, 24), (244, 22))]
    felucca(s, 62, 80, 1.05, 1, .04); felucca(s, 178, 70, .62, -1, .16); felucca(s, 206, 90, 1.25, 1, 0); [streak(s, x, y, w, 5, 'fbf4e0', .35) for x, y, w in ((62, 82, 12), (206, 92, 14))]
    q = s.poly([(0, 92), (150, 97), (W, 90), (W, H), (0, H)]); s.fill(q, s.C('b1') * .8); s.fill(q & (s.Y < 94), s.C('b1')); [bar_(s, x, 86, x + 2, 97, '6a4a34') for x in (300, 330, 360, 390)]; s.fill(s.line([(300, 89), (W, 87)], 1), hexc('6a4a34')); return s
@scene
def cai_day():
    """낮의 카이로: 청록 강 위의 흰 돛들, 강 건너의 탑, 남쪽 끝의 붉은 하늘"""
    return city('cai', 4211, 0)
@scene
def cai_evening():
    """해 질 녘의 카이로: 등이 하나씩 켜지는 옥상들"""
    return city('caie', 4211, .45)
@scene
def cai_night():
    """밤의 카이로: 강에 떨어진 주황 불빛"""
    return city('cain', 4211, .8)

# ================================================================ 지도의 장소 (두 주인공은 그리지 않는다)
@scene
def cai_room_t():
    """옥상 동쪽 방: 침대, 의자, 전기를 기다리는 선풍기, 창 너머 비둘기장"""
    s = Scene('cai', 4221); s.fill(np.ones((H, W), bool), hexc('e8d4a8')); s.fill(s.rect(0, 0, W, 68) & (s.noise(20, 9, 3, seed=4222) > .6), hexc('dcc494')); bar_(s, 0, 46, W, 68, '7ab4a8'); bar_(s, 0, 45, W, 47, 'f4e8c8'); w_ = s.rect(180, 8, 316, 56); s.fill(w_, s.vgrad([(8, hexc('7cbcb8')), (56, hexc('f4dca4'))]), lit=False)
    keep = s.rgb.copy(), s.lit.copy(), s.emis.copy(); cairo(s, 56, 4223, .3, .8, 0, 176, 320); bar_(s, 214, 16, 282, 52, 'a87850'); s.fill(s.poly([(210, 17), (248, 8), (286, 17)]), hexc('8a5a3c'))
    for y in (19, 30, 41):
        for x in (218, 231, 244, 257, 270): bar_(s, x, y, x + 9, y + 9, '4a3426'); ((x + y) % 3 != 0) and dove(s, x + 4.4, y + 9, .9, 1 if x < 248 else -1, ('f0ece4', 'a8b0b8', 'd8c8b0')[(x + y) % 3])
    q = ~w_ & (s.Y < 60); s.rgb[q], s.lit[q], s.emis[q] = keep[0][q], keep[1][q], keep[2][q]; [bar_(s, x, 6, x + 3, 58, 'f4e8c8') for x in (178, 315)]; bar_(s, 174, 5, 322, 8, 'f4e8c8'); bar_(s, 172, 56, 324, 60, 'f8f0d8'); dove(s, 196, 56, 1.5, 1, 'f0ece4')
    floor_(s, 68, 'c8a06c', 'tile'); bar_(s, 18, 40, 24, 92, '6a4a34'); s.fill(s.rect(22, 66, 150, 84), hexc('fbf4e2')); s.fill(s.rect(22, 72, 154, 90), hexc('d88a58')); s.fill((s.X.astype(int) % 12 < 4) & s.rect(22, 72, 154, 90), hexc('2a8a88')); s.fill(ell(s, 40, 65, 15, 5), hexc('ffffff')); bar_(s, 150, 62, 156, 94, '6a4a34')
    bar_(s, 208, 74, 234, 77, '9a6a44'); bar_(s, 208, 54, 211, 77, '9a6a44'); bar_(s, 231, 54, 234, 77, '9a6a44'); bar_(s, 209, 57, 233, 61, 'b88454'); [bar_(s, x, 77, x + 2.4, 94, '8a5a3c') for x in (209, 231)]                                     # 의자
    s.fill(s.disc(362, 48, 17), hexc('4a7a78')); s.fill(s.disc(362, 48, 15), hexc('d8e4d8')); [s.fill(ell(s, 362 + np.cos(a) * 7, 48 + np.sin(a) * 7, 6.4, 4.4), hexc('5aa8a0')) for a in (.5, 2.6, 4.7)]; s.fill(s.disc(362, 48, 2.6), hexc('2a4a4a')); [s.fill(np.abs(np.hypot(s.X - 362, s.Y - 48) - q_) < .5, hexc('7a9a94'), .8) for q_ in (6, 11)]; bar_(s, 360, 65, 364, 92, '4a7a78'); s.fill(ell(s, 362, 93, 13, 3), hexc('4a7a78')); s.fill(s.line([(364, 92), (384, 96), (W, 88)], 1), hexc('2a3a3a')); s.fill(s.poly([(200, 68), (300, 68), (262, H), (120, H)]), hexc('fff0c0'), .22, lit=False); return s

@scene
def cai_room_h():
    """옥상 서쪽 방: 침대 하나, 문 하나, 하늘이 전부. 강과 탑이 한꺼번에 들어온다"""
    s = Scene('caie', 4231); s.fill(np.ones((H, W), bool), hexc('e0c89c')); w_ = s.rect(96, 6, 340, 66); s.sky(horizon=50, cloud_y=(10, 28)); cairo(s, 50, 4232, .45, .5, .4, 90, 344, 'b2'); ctower(s, 236, 13, -4, 52); water(s, 52, 70, 4233, .7); streak(s, 236, 54, 8, 6, 'ffe0a0', .6); felucca(s, 158, 64, .7, 1, .1); q = ~w_; s.fill(q, hexc('dcc498')); s.fill(q & (s.noise(20, 9, 3, seed=4234) > .6), hexc('cfb484'))
    for y in (6, 66): bar_(s, 92, y - 3, 344, y + 1, 'f8ecd0')
    [bar_(s, x, 4, x + 3, 67, 'f8ecd0') for x in (94, 216, 338)]; [s.fill(s.poly([(x, 3), (x + d * 20, 3), (x + d * 13, 34), (x + d * 17, 72), (x, 72)]), hexc('fbf4e4'), .85) for x, d in ((90, 1), (346, -1))]
    floor_(s, 72, 'b08a5c', 'tile'); bar_(s, 14, 14, 62, 76, '2a7a78'); bar_(s, 18, 18, 58, 76, '3a9a94'); [bar_(s, x, y, x + 14, y + 22, '2a7a78') for x in (22, 40) for y in (22, 48)]; s.fill(s.disc(54, 50, 1.6), hexc('e0b040'))
    s.fill(s.rect(150, 76, 318, 88), hexc('ffffff')); s.fill(s.rect(150, 82, 322, 97), hexc('f4ead4')); s.fill(s.rect(150, 82, 322, 84), hexc('fffdf6')); s.fill(s.poly([(196, 80), (322, 80), (324, 97), (190, 97)]), hexc('2a8a88')); s.fill(s.poly([(196, 80), (322, 80), (322, 82), (195.6, 82)]), hexc('5ab8b0')); [s.fill(ell(s, x, 77, 13, 5), hexc('ffffff')) for x in (166,)]; bar_(s, 142, 62, 150, 100, '6a4a34'); bar_(s, 320, 72, 326, 100, '6a4a34')
    lantern(s, 374, 40, 1.8, r=70, cord=30); bar_(s, 362, 78, 392, 81, '8a5a3c'); [bar_(s, x, 81, x + 2, 98, '6a4a34') for x in (364, 388)]; s.fill(s.poly([(370, 78), (372, 70), (380, 70), (382, 78)]), hexc('4a9a94')); [s.fill(s.line([(376, 70), (376 + a, 58)], 1), hexc('4a8a5c')) for a in (-5, 0, 5)]; s.fill(s.disc(376, 57, 2), hexc('f0c8d0')); s.lamps += [(216, 40, 150, hexc('ffb880'), .4)]; return s

@scene
def cai_bazaar():
    """향신료 시장 골목: 원뿔로 쌓은 가루, 천으로 가린 하늘, 매달린 등"""
    s = Scene('cai', 4241); s.fill(np.ones((H, W), bool), hexc('c49a68')); s.fill(s.rect(160, 0, 250, 60), s.vgrad([(0, hexc('f4e4b8')), (60, hexc('f8dca0'))]), lit=False); arch(s, 178, 232, 18, 62, 'e8c088'); arch(s, 186, 224, 24, 62, 'f8e8bc')
    for x0, x1, xi in ((0, 150, 178), (W, 260, 232)): m = s.poly([(x0, 0), (x1, 0), (xi, 16), (xi, 62), (x1, 72), (x0, 90)]); s.fill(m, hexc('b88a5c')); s.fill(m & (s.noise(12, 6, 3, seed=4242 + x1) > .58), hexc('c89c6c'))
    for i, (x, c) in enumerate(((0, 'c8584a'), (58, 'f0d8a0'), (116, '2a8a88'), (176, 'e8a850'), (236, 'c8584a'), (296, 'f0e4c0'), (354, '2a8a88'))): s.fill(s.poly([(x, -2), (x + 62, -2), (x + 56, 11 + (i % 2) * 3), (x + 30, 15 + (i % 3) * 2), (x + 6, 10)]), hexc(c)); s.fill(s.poly([(x + 6, 10), (x + 30, 15 + (i % 3) * 2), (x + 56, 11 + (i % 2) * 3), (x + 30, 13)]), hexc(c) * .7)
    s.fill(s.poly([(0, 90), (150, 72), (178, 62), (232, 62), (260, 72), (W, 90), (W, H), (0, H)]), hexc('d8b480')); s.fill((s.noise(7, 2, 2, seed=4243) > .62) & (s.Y > 72), hexc('c09660'), .7); [bar_(s, x, 34, x + 26, 66, '5a3c2c') for x in (20, 74, 312, 362)]; screen(s, 114, 28, 140, 48); screen(s, 270, 28, 296, 48)
    for x0, x1, y in ((4, 134, 84), (276, 407, 84)):
        bar_(s, x0, y, x1, y + 14, '7a5234'); bar_(s, x0 - 2, y - 2, x1 + 2, y, 'a87444')
        for i, x in enumerate(np.linspace(x0 + 11, x1 - 11, 6)): c = ('e0a020', 'b03028', '8a5a2c', 'd86a28', '7a1c34', '8a9a40')[(i + (x0 > 200) * 3) % 6]; s.fill(s.rect(x - 9, y - 6, x + 9, y - 1), hexc('d8c090')); s.fill(s.poly([(x - 8.4, y - 5.6), (x, y - 20), (x + 8.4, y - 5.6)]), hexc(c)); s.fill(s.poly([(x, y - 20), (x + 8.4, y - 5.6), (x + 1.4, y - 5.6)]), hexc(c) * .78); bar_(s, x - 1.6, y - 19, x + 2, y - 14, 'fbf6e4')
    for x, y, k, c, h_ in ((40, 78, 2.6, '4a7a78', 'e8e0d0'), (344, 78, 2.6, 'b85a48', '1c1a20')): fig(s, x, y - 2, k, hair=h_, coat=c, legs=c, skin='a8784c'); s.fill(s.rect(x - 14, 70, x + 14, 78), hexc('7a5234'), 0)
    for x, y, k, c in ((190, 72, 1.9, 'e0d0a8'), (206, 74, 2.0, '7a5a6a'), (222, 71, 1.8, '5a8a88'), (172, 82, 2.5, 'c8785a')): fig(s, x, y, k, hair='1c1a20', coat=c, legs='6a5a48', skin='b08058')
    s.fill(ell(s, 238, 91, 12, 2.6), hexc('c88a40')); bar_(s, 237, 92, 239, 101, '6a4a30'); [s.fill(s.rect(x, 85, x + 4, 91), hexc('fff4dc')) or s.fill(s.rect(x, 87, x + 4, 90.4), hexc('a83828')) for x in (230, 240)]; steam_(s, 233, 82, 4); [lantern(s, x, y, 1.2, c, 28, 10) for x, y, c in ((152, 30, OR), (258, 32, '5ad0c4'), (96, 26, 'f07858'), (312, 26, OR))]; return s

@scene
def cai_pier():
    """돛배 선착장: 바람이 없어 접어 둔 흰 돛들, 상자 위의 카드 판"""
    s = Scene('cai', 4251); s.sky(horizon=50, cloud_y=(8, 24)); water(s, 50, H, 4252, .5); cairo(s, 51, 4253, .45, .55, 0); ctower(s, 76, 14, -6, 52); streak(s, 76, 54, 8, 9, 'fff0c8', .5); reeds(s, 340, W, 60, 4254, 12, '5a8a5c')
    felucca(s, 292, 62, .7, -1, .16, False); felucca(s, 130, 68, .9, 1, .1); felucca(s, 236, 78, 1.25, 1, 0, False); felucca(s, 348, 82, 1.35, -1, 0, False); [streak(s, x, y, 14, 5, 'f4e4c0', .35) for x, y in ((236, 80), (348, 84), (130, 70))]
    p = s.poly([(0, 82), (190, 88), (226, H), (0, H)]); s.fill(p, hexc('b08454')); [s.fill(p & (np.abs((s.X - 205) * .8 + (s.Y - 60) * 1.2 + i * 22) < .9), hexc('7a5634'), .8) for i in range(0, 14)]; s.fill(s.line([(0, 82), (190, 88)], 2), hexc('d8ac74')); [bar_(s, x, y, x + 5, y + 18, '6a4a30') or bar_(s, x - 1, y - 1, x + 6, y + 2, 'e8d4a8') for x, y in ((20, 74), (96, 76), (176, 80))]; s.fill(s.line([(178, 82), (200, 86), (222, 77)], 1), hexc('e8d4a8'))
    boxm(s, 96, 96, 24, 9, 'c89a5c', False); [s.fill(s.poly([(x, 85), (x + 5, 84.6), (x + 5.6, 88), (x + .6, 88.4)]), hexc(c)) for x, c in ((99, 'ffffff'), (105, 'ffffff'), (111, 'd05048'))]
    for x, y, c, h_ in ((82, 97, 'e0d0a8', '8a8a8c'), (134, 98, '4a7a78', '1c1a20'), (62, 98, 'b86a50', 'e8e0d0')): blanket(s, x, y, 2.5, h_, False, c); s.fill(s.disc(x, y - 16.6, 3.2), hexc('a8784c')); s.fill(s.disc(x, y - 18, 3.5) & (s.Y < y - 17), hexc(h_))
    cat(s, 158, 95, 1.2, '6a6460', 1, True); return s

@scene
def cai_bakery():
    """새벽 빵 가게: 화덕 셋, 부풀어 오르는 납작빵, 벽을 따라 꺾이는 줄"""
    s = Scene('cain', 4261); s.fill(np.ones((H, W), bool), hexc('9a7450')); s.fill(s.noise(14, 6, 3, seed=4262) > .58, hexc('ac845c')); br = s.rect(20, 4, 250, 78); s.fill(br, hexc('a8623c')); s.fill(br & ((s.Y.astype(int) % 6 == 0) | ((s.X.astype(int) + (s.Y.astype(int) // 6 % 2) * 6) % 12 == 0)), hexc('7a4028'))
    for x in (34, 108, 182): m = arch(s, x, x + 54, 22, 60, '2a1410', False); s.glowfill(m & s.rect(x + 3, 30, x + 51, 60), hexc('ff8a30'), .85); s.glowfill(ell(s, x + 27, 58, 22, 9) & (s.Y < 60), hexc('ffd070'), 1.0); [s.fill(ell(s, x + a, 56 - (a % 3), 6, 3.4), hexc('e8b060')) or s.fill(ell(s, x + a - 1, 55 - (a % 3), 3.4, 1.6), hexc('fff0c0')) for a in (13, 27, 41)]; s.lamps.append((x + 27, 46, 74, hexc('ff9a40'), .8)); bar_(s, x - 3, 60, x + 57, 64, 'c88a5c')
    bar_(s, 60, 0, 92, 4, '3a2a24'); floor_(s, 78, '8a6844', 'tile'); bar_(s, 24, 76, 256, 80, 'c89458'); bar_(s, 24, 80, 256, 97, '7a5234')
    for x in range(34, 250, 17): [s.fill(ell(s, x, 75 - i * 2, 7.4, 1.7), hexc(('e8b468', 'f4cc88')[i % 2])) for i in range(1 + (x * 7) % 5)]
    fig(s, 96, 76, 3.0, hair='f4f0e4', coat='f4f0e4', legs='c8c0b0', skin='a8784c'); s.fill(s.line([(102, 58), (126, 56)], 2), hexc('8a5a34')); s.fill(ell(s, 130, 56, 6, 1.8), hexc('b88450')); fig(s, 172, 76, 3.0, hair='1c1a20', coat='4a9a94', legs='4a4a48', skin='a8784c', arm='up')
    bar_(s, 262, 0, W, 72, '1c4a50'); s.fill(s.rect(262, 0, W, 72), s.vgrad([(0, hexc('05222a')), (72, hexc('1c5a5e'))]), lit=False); r = rnd(4263); [s.fill(s.rect(x, y, x + 1, y + 1), hexc('ffffff'), .8, lit=False) for x, y in zip(r.uniform(264, W, 26), r.uniform(0, 34, 26))]; cairo(s, 60, 4264, .2, .7, .25, 262, W + 6, 'b2'); s.fill(s.rect(252, 0, 262, 100), hexc('8a6444')); s.fill(s.rect(262, 60, W, 80), hexc('6a5a44'))
    for i, (x, y, k) in enumerate([(272 + j * 13, 70, 1.9) for j in range(10)] + [(394 - j * 15, 82, 2.4) for j in range(8)] + [(280 + j * 21, 98, 3.0) for j in range(6)]): fig(s, x, y, k, hair=('1c1a20', 'e8e0d0', '3a2a22', '8a8a8c', 'c8685a')[i * 7 % 5], coat=('c86a50', '4a9a94', 'e8dcc0', 'e0b050', '7a6a8a', '8a9478')[i * 5 % 6], legs='5a4a3c', skin='b08058')
    lantern(s, 330, 30, 1.3, r=90, cord=30); s.lamps.append((290, 80, 80, hexc('ffb060'), .5)); return s

@scene
def cai_plaza():
    """탑 광장: 하늘로 스미는 탑의 발밑, 여섯이 새겨진 분수, 인형 파는 수레"""
    s = Scene('cai', 4271); s.sky(horizon=62, cloud_y=(8, 26)); cairo(s, 63, 4272, .3, .85, 0); s.fill(s.rect(0, 62, W, H), s.vgrad([(62, hexc('f0d8a4')), (H, hexc('d8b478'))])); [s.fill(s.poly([(205, 58), (205 + i * 80 - 4, H), (205 + i * 80 + 4, H)]) & (s.Y > 63), hexc('c89c60'), .55) for i in range(-3, 4)]; [s.fill(s.rect(0, y, W, y + 1), hexc('c89c60'), .5) for y in (68, 76, 87)]
    ctower(s, 205, 66, -30, 66, True); [arch(s, x, x + 9, 48, 66, '6a4a34') for x in (187, 200, 213)]; m = arch(s, 200, 210, 44, 66, None); s.glowfill(m & s.rect(200, 50, 210, 66), hexc('ffe8b0'), .5)
    s.fill(ell(s, 205, 89, 66, 9), hexc('f8ecd0')); s.fill(ell(s, 205, 88, 60, 6.6), hexc('4fb0a6')); s.fill(ell(s, 205, 92, 66, 9) & (s.Y > 91) & ~ell(s, 205, 88, 62, 7), hexc('e0c898')); [s.fill(s.line([(205 + d * 4, 86)] + [(205 + d * (4 + t * 34), 86 - 26 * np.sin(t * 3.14)) for t in np.linspace(.08, 1, 10)], 1), hexc('f4fffb'), .9, lit=False) for d in (-1, -.6, .6, 1)]
    n6 = s.rect(200, 93, 211, 101); s.fill(s.rect(188, 92.6, 222, H), hexc('fffaf0')); s.fill(s.rect(201, 94, 209, 102) & ~s.rect(203, 95.4, 209, 97) & ~s.rect(203, 98.6, 207, 100.6), hexc('2a8a88'))
    bar_(s, 314, 74, 366, 90, 'c8584a'); [s.fill(s.poly([(310 + i * 10, 58), (320 + i * 10, 58), (320 + i * 10, 66), (315 + i * 10, 69), (310 + i * 10, 66)]), hexc('fbf4e0' if i % 2 else '2a8a88')) for i in range(6)]; [bar_(s, x, 66, x + 1.6, 76, '8a5a3c') for x in (314, 364)]; [s.fill(s.disc(x, 93, 5), hexc('5a3c2c')) or s.fill(s.disc(x, 93, 3), hexc('d8b070')) for x in (324, 356)]; [s.fill(s.poly([(x - 3, 75), (x - 2, 67), (x + 2, 67), (x + 3, 75)]), hexc('fff0c8')) or s.fill(s.rect(x - 2.4, 71, x + 2.4, 72), hexc('2a8a88')) for x in (322, 331, 340, 349, 358)]
    [bar_(s, 62 + i * 14, 66, 72 + i * 14, 80, c) or s.fill(s.rect(65 + i * 14, 70, 69 + i * 14, 76), hexc('2a8a88')) for i, c in enumerate(('fbf4e0', 'f0c050', 'e88a68', '8ac4bc'))]; bar_(s, 56, 64, 122, 66, '8a5a3c'); [bar_(s, x, 64, x + 2, 90, '8a5a3c') for x in (56, 120)]
    for x, y, k, c in ((92, 94, 2.7, '4a7a78'), (140, 84, 2.1, 'e0d0a8'), (152, 86, 2.1, 'c8785a'), (276, 82, 2.0, '7a6a8a'), (340, 98, 2.8, 'e8dcc0'), (296, 96, 1.8, 'f0c050'), (24, 88, 2.3, 'b8986c'), (386, 86, 2.2, '5a8a88')): fig(s, x, y, k, hair='1c1a20', coat=c, legs='6a5a48', skin='b08058')
    [dove(s, x, y, 1.1, d) for x, y, d in ((158, 97, 1), (170, 99, -1), (246, 98, 1), (258, 96, -1), (118, 98, 1))]; return s

@scene
def cai_cafe():
    """고양이 찻집: 의자 열둘 가운데 여덟이 예약석, 예약 손님은 자고 있다"""
    s = Scene('cai', 4281); s.fill(np.ones((H, W), bool), hexc('ecd8ac')); bar_(s, 0, 40, W, 66, '4a9a94'); [s.fill(s.poly([(x, 42), (x + 8, 53), (x, 64), (x - 8, 53)]), hexc('f0dca8')) or s.fill(s.poly([(x, 46), (x + 5, 53), (x, 60), (x - 5, 53)]), hexc('c8584a')) for x in range(8, W, 18)]; bar_(s, 0, 39, W, 41, 'f8ecd0')
    for x in (24, 300): m = arch(s, x, x + 82, 4, 38, None, True); s.fill(m, s.vgrad([(4, hexc('8cc4bc')), (38, hexc('f8e0a8'))]), lit=False); s.fill(s.rect(x + 40, 4, x + 42, 38) | s.rect(x, 24, x + 82, 25.4), hexc('8a5a3c'))
    bar_(s, 128, 8, 280, 38, '7a5234'); [bar_(s, 132, y, 276, y + 1.4, 'b88454') for y in (17, 27, 37)]; r = rnd(4282); [bar_(s, x, y - r.uniform(5, 8), x + 5, y, ('e0a020', 'b03028', '2a8a88', 'fff4dc', '8a5a2c')[int(r.integers(5))]) for y in (17, 27, 37) for x in range(135, 272, 8)]
    floor_(s, 66, 'd0a878', 'tile'); cc = ('d89a50', '4a4648', 'f0ece4', '8a8684', 'c87840', 'e8c890', '5a5250', 'd8d0c4'); k = 0
    for i, (x, y) in enumerate(((30, 78), (70, 76), (112, 79), (160, 77), (206, 79), (250, 76), (296, 78), (340, 76), (384, 79), (92, 99), (196, 101), (318, 100))):
        q = 1.0 if y < 90 else 1.3; c = ('2a8a88', 'c8584a', 'e0a840')[i % 3]; bar_(s, x - 9 * q, y - 6 * q, x + 9 * q, y - 3.6 * q, c); bar_(s, x - 9 * q, y - 19 * q, x - 7 * q, y + 2 * q, '7a5234'); bar_(s, x + 7 * q, y - 19 * q, x + 9 * q, y + 2 * q, '7a5234'); [bar_(s, x - 8 * q, y - a * q, x + 8 * q, y - (a - 1.8) * q, '9a6a44') for a in (18, 14)]
        if i not in (2, 6, 9, 11): cat(s, x - .6, y - 6 * q, .98 * q, cc[k], 1 if k % 2 else -1, True); s.fill(s.poly([(x - 4, y - 3 * q), (x + 4, y - 3 * q), (x + 4, y + 1), (x - 4, y + 1)]), hexc('fffaf0')); k += 1
    for x, y in ((136, 88), (264, 90)): s.fill(ell(s, x, y, 19, 4), hexc('c88a40')); s.fill(ell(s, x, y - .8, 16, 2.8), hexc('e8b468')); bar_(s, x - 1.4, y + 3, x + 1.4, H, '6a4a30'); [s.fill(s.rect(x + a, y - 7, x + a + 4.4, y - 1), hexc('fff4dc')) or s.fill(s.rect(x + a, y - 5, x + a + 4.4, y - 1.6), hexc('b04a30')) for a in (-10, 4)]; steam_(s, x - 8, y - 10, 4)
    fig(s, 206, 66, 2.7, hair='8a8a8c', coat='f0e4c8', legs='c8b48c', skin='a8784c'); lantern(s, 118, 18, 1.4, r=50, cord=14); lantern(s, 290, 18, 1.4, '5ad0c4', 40, 14); return s

def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(S12); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S12[n]().finish(os.path.join(out, n + '.png'), ncolors=128); print('ok', n)
if __name__ == '__main__': main()
