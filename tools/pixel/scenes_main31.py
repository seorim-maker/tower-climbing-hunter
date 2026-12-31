# 본 게임 31챕터 장소 그림. 사용: python3 tools/pixel/scenes_main31.py <폴더> [이름 …]
# 색으로 묶는다: 새벽의 남색 방, 등잔의 금빛, 그 위로 일곱 가닥 실의 색. 하얀 것은 위에서 내려온다. 마지막 장면만 해돋이의 주황
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main30 import *
from scenes_main24 import collector
from scenes_main23 import fleet
from scenes_main22 import bsnow
import scenes_main6 as S6
import kit
S31 = {}
def scene(f): S31[f.__name__] = f; return f
T31 = ('eebc3c', 'f4822e', '4c84e0', 'a070d8', 'e64c3c', '54b06c', 'f490b0')      # 시드니 서울 상하이 모스크바 카이로 콩고 뉴욕
NVY, NVY2, NVY3 = '1c2748', '141c38', '2c3a66'
HSU31 = dict(hair='7a5030', coat='34466c', legs='22262e')
YUA31 = dict(hair='94948f', coat='3a6480', legs='2a2a36')
HAN31 = dict(hair='a8a8b0', coat='27345c', legs='1e2030')
for _k, _v in {
 'nb': dict(sky=[(0, '101838'), (50, '22305c'), (90, '34447c')], glow=(205, 60, 'ffd890', .10), moon=None, stars=0, cloud=('24305c', '34447c'), haze='2c3a66', amb=.60, ambc=(.94, .97, 1.12), lamp='ffd488', win='ffd890'),
 'ns': dict(sky=[(0, '141c40'), (45, '2c3c74'), (90, '5468a0')], glow=(205, 30, 'e8f0ff', .16), moon=None, stars=40, cloud=('28366c', '5468a0'), haze='3c4c84', amb=.70, ambc=(.94, .98, 1.10), lamp='ffd488', win='ffd890'),
 'nw': dict(sky=[(0, 'ffffff'), (60, 'dce4f8'), (90, '9cacdc')], glow=(205, 0, 'ffffff', .4), moon=None, stars=0, cloud=('ffffff', 'e8ecfa'), haze='c8d4f0', amb=.80, ambc=(.97, .99, 1.05), lamp='ffe0a0', win='ffe8b8'),
 'ng': dict(sky=[(0, '5474b8'), (34, 'f0a878'), (60, 'ffd48c'), (90, 'fff0c0')], glow=(280, 52, 'fff0b0', .5), moon=None, stars=0, cloud=('c87c8c', 'ffd4a0'), haze='f8c890', amb=.90, ambc=(1.05, .99, .92), lamp='ffe0a0', win='ffe8b8'),
}.items(): kit.TH[_k] = {**kit.TH['wd'], **_v}
# ---------------------------------------------------------------- 도구
def cv(P, n=26):
    """점들을 지나는 부드러운 실"""
    P = np.array(P, float); t = np.linspace(0, 1, n); m = len(P) - 1; from_ = lambda i, u: sum(p * c for p, c in zip(P, [np.prod([1]) for _ in P]))
    if m == 1: return [tuple(P[0] + (P[1] - P[0]) * u) for u in t]
    if m == 2: return [tuple((1 - u) ** 2 * P[0] + 2 * u * (1 - u) * P[1] + u * u * P[2]) for u in t]
    return [tuple((1 - u) ** 3 * P[0] + 3 * u * (1 - u) ** 2 * P[1] + 3 * u * u * (1 - u) * P[2] + u ** 3 * P[3]) for u in t]
def yarn(s, P, c, w=2, glow=.0):
    Q = cv(P); glow and s.fill(s.line(Q, w + 3), hexc(c), glow, lit=False); s.fill(s.line(Q, w), hexc(c), lit=False); w > 1 and s.fill(s.line([(a, b - .7) for a, b in Q], 1), np.clip(hexc(c) * 1.3 + .08, 0, 1), .8, lit=False)
def spool(s, x, y, k=1.0, c='eebc3c', lie=False):
    """실패. y는 바닥"""
    if lie: x0, x1, y0, y1 = x - 7 * k, x + 7 * k, y - 9 * k, y; bar_(s, x0, y0 + k, x1, y1 - k, c, 1, False); [bar_(s, x0 + i * 2 * k, y0 + k, x0 + (i * 2 + .7) * k, y1 - k, tuple(hexc(c) * .78), 1, False) for i in range(1, 7)]; [bar_(s, a, y0 - k, a + 2 * k, y1 + .4 * k, 'b07c44') for a in (x0 - 2 * k, x1)]; return
    bar_(s, x - 4 * k, y - 11 * k, x + 4 * k, y - 1.6 * k, c, 1, False); [bar_(s, x - 4 * k, y - (10 - i * 2) * k, x + 4 * k, y - (9.3 - i * 2) * k, tuple(hexc(c) * .76), 1, False) for i in range(5)]; bar_(s, x - 4 * k, y - 11 * k, x - 2.6 * k, y - 1.6 * k, tuple(np.clip(hexc(c) * 1.25 + .06, 0, 1)), .7, False)
    bar_(s, x - 5.4 * k, y - 12.6 * k, x + 5.4 * k, y - 10.6 * k, 'c89454'); bar_(s, x - 5.4 * k, y - 2 * k, x + 5.4 * k, y, 'a87440')
def white31(s, y=16, seed=3, a=1.0, crumbs=40):
    """위에서 내려오는 하얀 것: 가장자리가 활자처럼 부스러진다"""
    n = s.noise(34, 5, 3, seed=seed); m = s.Y < y * (.72 + .62 * n); s.fill(m, hexc('ffffff'), a, lit=False); r = rnd(seed + 7)
    for _ in range(crumbs): x, q = r.uniform(0, W), y * r.uniform(.8, 1.5); s.fill(s.rect(x, q, x + 1 + (r.random() < .4), q + 1), hexc('ffffff'), r.uniform(.4, 1) * a, lit=False)
def nwall(s, y1=70, seed=5, rh=13):
    """남색으로 가라앉은 책장 벽"""
    s.fill(ONE(), hexc(NVY2)); r = rnd(seed); y = 1
    while y < y1:
        x = -2
        while x < W: w = float(r.choice([2, 3, 3, 4, 5])); h = r.uniform(.6, .95) * (rh - 3); c = hexc(BKS[int(r.integers(11))]) * .34 + hexc(NVY3) * .5; s.fill(s.rect(x, y + rh - 3 - h, x + w - .6, y + rh - 3), c); x += w
        bar_(s, 0, y + rh - 3, W, y + rh - 1.4, '4c3a38'); y += rh
def nfloor(s, y, seed=1, c0='cdb890', c1='8c7a68'):
    s.fill(s.Y > y, s.vgrad([(y, hexc(c1)), (H, hexc(c0))])); [line_(s, [(205 + i * 24, y), (205 + i * 62, H)], 1, '7a6858', .4) for i in range(-9, 10)]; bar_(s, 0, y, W, y + 1.2, '3c2c30'); r = rnd(seed)
    for _ in range(26): x, q = r.uniform(0, W), r.uniform(y + 3, H); s.fill(s.rect(x, q, x + r.uniform(2, 5), q + 1), hexc('4c4048'), .6)
def nroom(seed, y=70, wins=True, wy=22, wh=36, white=12, flag=True):
    s = Scene('nb', seed); nwall(s, y, seed + 1); wins and [(cwin(s, 9 + i * 57.6, wy, 44, wh, i, True, flag, False, '9c6c40'), bar_(s, 5 + i * 57.6, wy + wh + 2, 57 + i * 57.6, wy + wh + 5, 'c08a50')) for i in range(7)]; nfloor(s, y, seed + 2); white and white31(s, white, seed + 3); return s
def wx(i): return 9 + i * 57.6 + 22
def hsu(s, x, y, k, **kw): fig(s, x, y, k, **HSU31, **kw); bar_(s, x - 1.6 * k, y - 6.7 * k, x + 1.6 * k, y - 5.9 * k, 'f4f4ee')
def yua(s, x, y, k, **kw): yuan(s, x, y, k, spear=False, **kw)
def sitg(s, x, y, k, who, d=1, arm=0):
    """바닥에 앉은 사람 (옆모습). y는 바닥"""
    c = lambda n, f=1.0: tuple(np.clip(hexc(who[n]) * f, 0, 1)); poly_(s, [(x - 1.9 * k, y), (x - 1.7 * k, y - 4.2 * k), (x + 1.5 * k, y - 4.4 * k), (x + 1.9 * k, y)], c('coat')); poly_(s, [(x - .4 * k * d, y - 1.7 * k), (x + 4.4 * k * d, y - 1.9 * k), (x + 4.8 * k * d, y), (x - 1.6 * k * d, y)], c('legs', 1.3)); s.fill(s.rect(*(sorted((x + 4 * k * d, x + 5.6 * k * d))[0], y - 1.2 * k, sorted((x + 4 * k * d, x + 5.6 * k * d))[1], y)), hexc('14141a'))
    s.fill(s.disc(x + .2 * k * d, y - 5.9 * k, 1.6 * k), hexc(who.get('skin', 'e6c6ac'))); s.fill((s.disc(x, y - 6.4 * k, 1.75 * k)) & ((s.Y < y - 6.3 * k) | ((s.X - x) * d < -.5 * k)), c('hair')); line_(s, [(x + .4 * k * d, y - 3.8 * k), (x + 2.6 * k * d, y - (2.6 + arm) * k), (x + 3.8 * k * d, y - (3.2 + arm * 1.6) * k)], max(1, int(k * .9)), c('coat', 1.2)); s.fill(s.disc(x + 4 * k * d, y - (3.3 + arm * 1.7) * k, .6 * k), hexc(who.get('skin', 'e6c6ac')))
def frame31(s, x, y, k=1.0, full=False):
    """제본틀: 실을 거는 데 일곱, 등을 대는 데 하나. y는 바닥"""
    [bar_(s, x + a * k, y - 44 * k, x + (a + 4) * k, y, '8c5a34') for a in (-28, 24)]; bar_(s, x - 31 * k, y - 46 * k, x + 31 * k, y - 41 * k, 'b87c48'); bar_(s, x - 31 * k, y - 6 * k, x + 31 * k, y - 1 * k, 'a86c3c'); bar_(s, x - 24 * k, y - 13 * k, x + 24 * k, y - 10 * k, 'd8a868')
    [line_(s, [(x + (-18 + i * 6) * k, y - 41 * k), (x + (-18 + i * 6) * k, y - 12 * k)], 2 if full else 1, T31[i] if full else 'c8b088', 1 if full else .5, not full) for i in range(7)]
def sew31(s, x, y0, y1, w=9, n=7, ord_=(0, 1, 2, 3, 4, 5, 6)): [bar_(s, x - w / 2, y0 + (y1 - y0) * (i + .5) / n - 1, x + w / 2, y0 + (y1 - y0) * (i + .5) / n + 1.2, T31[j], 1, False) for i, j in enumerate(ord_[:n])]
def loaf(s, x, y, k=1.0): s.fill(ell(s, x, y - 3 * k, 8 * k, 4.4 * k) & (s.Y < y), hexc('b87838')); s.fill(ell(s, x, y - 4 * k, 6.6 * k, 2.8 * k), hexc('dca058')); line_(s, [(x - 4 * k, y - 5.4 * k), (x + 4 * k, y - 4.6 * k)], 1, 'f0c890'); line_(s, [(x - 1 * k, y - 7 * k), (x + 1 * k, y - 2.6 * k)], 1, 'f0c890')
def potb(s, x, y, k=1.0):
    """새까만 냄비와 된장찌개"""
    s.fill(ell(s, x, y - 1 * k, 17 * k, 2.6 * k), hexc('d8dce4')); poly_(s, [(x - 13 * k, y - 12 * k), (x + 13 * k, y - 12 * k), (x + 11 * k, y - 1 * k), (x - 11 * k, y - 1 * k)], '2c2a30'); s.fill(ell(s, x, y - 12 * k, 13 * k, 3.4 * k), hexc('4a4850')); s.fill(ell(s, x, y - 12 * k, 11.4 * k, 2.6 * k), hexc('c08848'), lit=False); [bar_(s, x + a * k, y - (13 + b) * k, x + (a + 3) * k, y - (11.4 + b) * k, 'fff4dc', 1, False) for a, b in ((-7, 0), (1, .6), (4, -.6))]; [bar_(s, x + a * k, y - 10 * k, x + (a + 4) * k, y - 8 * k, '2c2a30') for a in (-17, 13)]; steam_(s, x, y - 15 * k, 9, .8 * k)
def wbook(s, cx, y, w, h, tilt=0.0, seams=True):
    """하늘에 엎어 놓은 하얀 책. y는 등(아래쪽 뾰족한 데)"""
    for d, c in ((-1, 'ffffff'), (1, 'e6ecfa')):
        P = [(cx, y), (cx + d * w * .55, y - h * (.52 + tilt * d)), (cx + d * w, y - h * (.72 + tilt * d)), (cx + d * w, y - h * 1.4), (cx, y - h * 1.1)]; s.fill(s.poly(P), hexc(c), lit=False)
        seams and [s.fill(s.line([(cx + d * 2, y - 2 - i * 3.4), (cx + d * w * .55, y - h * (.52 + tilt * d) - 2 - i * 3.6), (cx + d * w, y - h * (.72 + tilt * d) - 2 - i * 3.6)], 1), hexc('c4d0ec' if d < 0 else 'aebee4'), .75 - i * .12, lit=False) for i in range(5)]
    s.fill(s.poly([(cx - 5, y - 7), (cx, y + 1), (cx + 5, y - 7), (cx, y - 12)]), hexc('d0daf0'), lit=False)
def hands31(s, x, y, d, sleeve, k=1.0, skin='e6c6ac', L=170):
    """옆에서 뻗어 온 팔과 손. d가 1이면 왼쪽에서"""
    poly_(s, [(x - d * L * k, y - 9 * k), (x - d * 14 * k, y - 5 * k), (x - d * 14 * k, y + 5 * k), (x - d * L * k, y + 8 * k)], sleeve); poly_(s, [(x - d * 15 * k, y - 4.4 * k), (x - d * 2 * k, y - 5 * k), (x + d * 2 * k, y - 1 * k), (x, y + 4 * k), (x - d * 15 * k, y + 4.4 * k)], skin); [line_(s, [(x - d * 3 * k, y + (-3.4 + i * 2.6) * k), (x + d * 6 * k, y + (-3 + i * 2.4) * k)], max(1, int(2 * k)), tuple(hexc(skin) * (.98 - i * .03))) for i in range(4)]
def paper(s, x, y, w, h, a=0.0, c='fffaf0', seed=1, rows=3, ink=.8, col=None):
    """비스듬한 종이 한 장과 글 줄"""
    ca, sa = np.cos(a), np.sin(a); R = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca); poly_(s, [R(-w / 2, -h / 2), R(w / 2, -h / 2), R(w / 2, h / 2), R(-w / 2, h / 2)], c, 1, False); r = rnd(seed)
    for i in range(rows): v = -h / 2 + h * (i + .8) / (rows + .4); s.fill(s.line([R(-w * .38, v), R(w * r.uniform(.05, .4), v)], 1), hexc(col or INK), ink, lit=False)
def crowdl(s, y, k, seed=1, x0=0, x1=W, step=13, lamps=True):
    """등을 든 사람들"""
    r = rnd(seed); P = [(x + r.uniform(-3, 3), y + r.uniform(-2, 2), k * r.uniform(.9, 1.1)) for x in np.arange(x0, x1, step)]; crowd(s, P, seed=seed); lamps and [(s.glowfill(s.disc(x + 3 * q, b - 4 * q, 1.2 * q), hexc('ffe4a0'), 1.0), s.lamps.append((x + 3 * q, b - 4 * q, 22, hexc('ffd488'), .5))) for i, (x, b, q) in enumerate(P) if i % 2 == 0]
# ================================================================ 방
@scene
def bnd_spool():
    """불이 켜진 창: 실패가 날아들고 찻잔이 깨진다"""
    s = nroom(31001, 72, True, 20, 38, 11); s.lamps += [(140, 60, 120, hexc('ffd488'), .55), (320, 70, 110, hexc('ffd488'), .45)]; desk30(s, 150, 74, 150, 26, '7a4a2c'); stack30(s, 196, 74, 34, 20, 31002, True)
    for i, (x, y) in enumerate(((72, 62), (90, 47), (112, 40), (136, 41), (158, 48), (176, 58))): s.fill(s.disc(x, y, 1), hexc('ffffff'), .0)
    yarn(s, [(26, 40), (70, 2), (138, 18), (172, 50)], T31[0], 3, .3); spool(s, 176, 60, 1.25, T31[0], True); [s.fill(s.poly([(x, y), (x + 4, y - 3), (x + 5, y + 2)]), hexc('f4f4f0'), lit=False) for x, y in ((120, 68), (130, 62), (112, 60), (126, 54), (138, 66))]; [s.fill(s.disc(x, y, 1.2), hexc('b87838'), lit=False) for x, y in ((118, 58), (133, 56), (124, 64))]
    [spool(s, 88 + i * 12, 76, .72, T31[i + 1]) for i in (0, 1)]; frame31(s, 326, 98, 1.25); ash(s, 290, 98, 8.2); tae(s, 226, 100, 8.0); han(s, 252, 100, 8.4); return s
@scene
def bnd_supper():
    """냄비를 가운데 두고 둘러앉은 다섯"""
    s = nroom(31011, 62, True, 12, 34, 8); s.lamps += [(205, 80, 170, hexc('ffcf80'), 1.0), (205, 60, 90, hexc('ffd890'), .5)]; s.fill(ell(s, 205, 96, 170, 20), hexc('f0d8a4'), .35); potb(s, 205, 92, 1.35)
    sitg(s, 120, 96, 7.4, HSU31, 1, .4); bar_(s, 109, 50, 131, 52, 'ffffff', .0); sitg(s, 156, 88, 6.6, YUA31, 1, .2); [line_(s, [(156 + d * 9, 48), (156 + d * 13, 60)], 3, '94948f') for d in (-1, 1)]; sitg(s, 292, 96, 7.4, ASHC, -1, .5); sitg(s, 256, 88, 6.8, dict(HAN), -1, .2); sitg(s, 62, 100, 7.4, dict(TAE), 1, .2)
    loaf(s, 168, 99, 1.1); loaf(s, 340, 98, .9); [(s.fill(ell(s, x, y, 6, 1.8), hexc('f4f4f0')), s.fill(ell(s, x, y - .4, 4.4, 1.1), hexc('c08848'))) for x, y in ((98, 98), (236, 98), (270, 99), (188, 101), (318, 99))]; return s
@scene
def bnd_windows():
    """일곱 창에서 책상으로 모이는 일곱 가닥 실"""
    s = nroom(31021, 74, True, 16, 44, 10); s.lamps += [(205, 82, 150, hexc('ffd488'), .7)]
    for i in range(7):
        x = wx(i); r = rnd(31030 + i); [s.fill(ell(s, x - 14 + j * 7 + r.uniform(-1, 1), 60, 2.6, 6) | s.disc(x - 14 + j * 7, 52.6, 2.2), hexc('1c2030' if i < 4 else '5c3c38'), 1, lit=False) for j in range(5)]; [s.fill(s.disc(x - 10 + j * 14, 55, 1.2), hexc('ffe8a8'), lit=False) for j in range(2)]
    desk30(s, 205, 80, 190, 22, '7a4a2c'); [yarn(s, [(wx(i), 60), (wx(i) + (205 - wx(i)) * .1, 78), (145 + i * 20 + (wx(i) - 205) * .12, 66), (145 + i * 20, 74)], T31[i], 2, .25) for i in range(7)]; [spool(s, 145 + i * 20, 84, 1.0, T31[i]) for i in range(7)]
    bar_(s, 5, 58, W - 4, 61, 'c08a50', .0); return s
@scene
def bnd_deck():
    """서울 창: 유리 너머의 갑판. 앞치마를 두른 남색 정장과 솥, 엎어 놓은 그릇 2개"""
    s = Scene('ns', 31041); s.sky(horizon=60, cloud_y=(20, 40)); s.skyline(58, 40, 31042, .45, 'b1', .1, 60); s.sea(60); [S6.boat(s, x, y, k, d, lamps=True, people=0, seed=i) for i, (x, y, k, d) in enumerate(((60, 66, .8, 1), (112, 64, .7, -1), (352, 66, .8, 1), (300, 63, .6, -1)))]
    s.fill(s.poly([(36, 78), (374, 78), (400, H), (10, H)]), hexc('8a6448')); [line_(s, [(36 + i * 28, 78), (10 + i * 33, H)], 1, '5c4030', .7) for i in range(13)]; bar_(s, 36, 72, 374, 74, 'e8e4d8'); [bar_(s, 36 + i * 30, 66, 38 + i * 30, 80, 'e8e4d8') for i in range(12)]
    s.lamps += [(214, 78, 140, hexc('ffb860'), 1.0), (120, 50, 60, hexc('ffd890'), .5)]; bar_(s, 196, 86, 232, 94, '3a3034'); s.glowfill(s.rect(202, 88, 226, 93), hexc('ff9040'), 1.0); poly_(s, [(190, 66), (238, 66), (232, 86), (196, 86)], '4c4a52'); s.fill(ell(s, 214, 66, 24, 5), hexc('6a6872')); s.fill(ell(s, 214, 66, 21, 3.8), hexc('c08848'), lit=False); steam_(s, 214, 58, 12, 1.2)
    k = 8.6; fig(s, 168, 98, k, **HAN31); poly_(s, [(168 - 1.1 * k, 98 - 5.8 * k), (168 + 1.1 * k, 98 - 5.8 * k), (168 + 1.5 * k, 98 - 1.7 * k), (168 - 1.5 * k, 98 - 1.7 * k)], 'e07c34'); [line_(s, [(168 + d * .9 * k, 98 - 5.8 * k), (168 + d * .6 * k, 98 - 6.9 * k)], 2, 'e07c34') for d in (-1, 1)]; line_(s, [(184, 58), (204, 62)], 2, 'c8ccd4'); bar_(s, 172, 60, 177, 66, 'c8662a'); line_(s, [(174, 56), (174, 62)], 1, 'ffe08c')
    for x in (270, 304): bar_(s, x - 8, 82, x + 8, 85, 'b07c44'); [bar_(s, x + a, 85, x + a + 2, 98, '7a5230') for a in (-7, 5)]; bar_(s, x - 8, 62, x - 6, 84, '7a5230'); bar_(s, x + 6, 62, x + 8, 84, '7a5230'); bar_(s, x - 8, 64, x + 8, 69, 'b07c44'); s.fill(ell(s, x, 82, 7, 6) & (s.Y < 82), hexc('f0ece0')); bar_(s, x - 3, 74.6, x + 3, 76.6, 'd8d0c0'); line_(s, [(x - 6, 79), (x + 6, 79)], 1, '5c84c0')
    [bar_(s, *b, 'a87444') for b in ((0, 0, 14, H), (396, 0, W, H), (0, 0, W, 6), (0, 97, W, H))]; bar_(s, 203, 0, 206, H, 'a87444', .55); bar_(s, 0, 97, W, 99, 'd8a468'); s.t = dict(s.t, amb=.74); return s
@scene
def bnd_return():
    """복도: 반납대 앞 접이식 의자의 회수인. 장갑 위의 하얀 주사위"""
    s = Scene('nb', 31051); nwall(s, 74, 31052, 15); nfloor(s, 74, 31053); bar_(s, 40, 14, 118, 78, '6e4526'); bar_(s, 44, 18, 114, 78, '8a5830'); bar_(s, 52, 34, 106, 48, '0c0a10'); bar_(s, 52, 28, 106, 32, GLD); s.fill(s.rect(52, 34, 106, 36), hexc('000000')); [line_(s, [(44, y), (114, y)], 1, '6e4526') for y in (54, 66)]
    lamp30(s, 206, 32, 1.4, 150, 1.0); s.lamps += [(260, 60, 110, hexc('ffd488'), .5)]; [line_(s, P, 3, '5a6478') for P in ([(176, 74), (206, 98)], [(206, 74), (176, 98)])]; bar_(s, 172, 72, 212, 76, '7a869c'); collector(s, 192, 90, 1.12, True, .12); s.fill(ell(s, 224, 66, 5, 4), hexc('fbfbf8'))
    c = (240, 60); P = [(c[0] + 8 * np.cos(a), c[1] + 8 * np.sin(a)) for a in np.linspace(.5, .5 + 2 * np.pi, 7)[:-1]]; s.fill(s.poly(P), hexc('ffffff'), lit=False); [s.fill(s.line([c, p], 1), hexc('b8c0d4'), .8, lit=False) for p in P[::2]]; s.fill(s.rect(238, 57, 239.4, 60), hexc('d83c38'), lit=False); s.lamps.append((240, 60, 44, hexc('ffffff'), .6)); han(s, 282, 100, 9.4); line_(s, [(270, 56), (252, 66)], 3, '2c2d38'); s.fill(s.disc(250, 67, 2.4), hexc('f0dccb'))
    poly_(s, [(340, 74), (340, 24), (392, 24), (392, 74)], '6e4526'); poly_(s, [(346, 74), (346, 30), (386, 30), (386, 74)], 'ffe0a0', 1, False); s.lamps.append((366, 56, 90, hexc('ffd890'), .7)); return s
@scene
def bnd_frost():
    """서리 낀 유리에 거꾸로 적히는 늙은 글씨. 유리 밖의 펜"""
    s = Scene('ns', 31061); s.fill(ONE(), s.vgrad([(0, hexc('ffffff')), (40, hexc('bcccec')), (H, hexc('5c74b0'))])); n = s.noise(26, 8, 4, seed=4); s.fill(n > .5, hexc('e8f0ff'), .6); r = rnd(31062)
    for i in range(34): x, y, a = r.uniform(20, 390), r.uniform(6, 92), r.uniform(0, 3.1); [s.fill(s.line([(x, y), (x + np.cos(a + d) * q, y + np.sin(a + d) * q)], 1), hexc('ffffff'), .7, lit=False) for d in (0, 1.05, 2.1, 3.14, 4.2, 5.2) for q in (r.uniform(4, 9),)]
    [typeset(s, 128, 16 + i * 14, 128 + w * 1.6, 20 + i * 14, 31063 + i, 12, .95, '1c2c5c', cw=5) for i, w in enumerate((92, 118, 70, 104, 50))]; [s.fill(s.line([(128, 23 + i * 14), (128 + w, 23 + i * 14)], 1), hexc('2c4480'), .3, lit=False) for i, w in enumerate((92, 118, 70, 104))]
    nib30(s, 214, 78, 2.0, 1, False); [s.fill(s.rect(214 + a, 78 + b, 215.6 + a, 79.4 + b), hexc('ffffff'), lit=False) for a, b in ((-3, 3), (2, 6), (-6, 8), (5, 3), (0, 11))]
    [bar_(s, *b, '7a5230') for b in ((0, 0, 104, H), (330, 0, W, H))]; [bar_(s, *b, 'a87444') for b in ((98, 0, 106, H), (328, 0, 336, H), (98, 94, 336, 99), (98, 0, 336, 4))]; bar_(s, 0, 0, 98, H, NVY2); bar_(s, 336, 0, W, H, NVY2); s.fill((s.X < 98) & (s.Y.astype(int) % 15 == 0), hexc('4c3a38')); s.fill((s.X > 336) & (s.Y.astype(int) % 15 == 0), hexc('4c3a38'))
    tae(s, 78, 104, 9.6); han(s, 352, 104, 10.0); s.lamps += [(60, 90, 100, hexc('ffd488'), .7), (372, 90, 100, hexc('ffd488'), .7), (214, 50, 160, hexc('dce8ff'), .4)]; return s
@scene
def bnd_page():
    """강태하의 장: 글씨가 여러 가지다. 귀퉁이의 된장 자국"""
    s = Scene('nb', 31071); s.fill(ONE(), hexc('6e4526')); s.fill(ONE() & (s.noise(60, 3, 3, seed=2) > .55), hexc('5c3820'), .8); [stack30(s, x, 112, 90, 70, 31072 + i, True, 'f4ecd8') for i, x in enumerate((36, 372))]
    poly_(s, [(96, 8), (312, 2), (322, 98), (104, 106)], 'fffaf0', 1, False); poly_(s, [(96, 8), (100, 8), (108, 106), (104, 106)], 'e0d4bc', 1, False)
    typeset(s, 116, 14, 196, 18, 31073, 9, 1, '3c5c9c', cw=5); typeset(s, 206, 13, 300, 17, 31074, 9, 1, '2c2430', cw=4); typeset(s, 118, 27, 184, 31, 31075, 9, 1, '1c1c24', cw=4); typeset(s, 196, 27, 292, 31, 31076, 9, 1, 'c86434', cw=6); typeset(s, 120, 40, 250, 44, 31077, 9, 1, '3c7c54', cw=4); typeset(s, 122, 52, 214, 56, 31078, 9, 1, 'b8405c', cw=6); typeset(s, 224, 51, 300, 55, 31079, 9, 1, '5c5470', cw=3); typeset(s, 124, 64, 190, 68, 31080, 9, 1, '2c6c80', cw=5); typeset(s, 200, 64, 296, 68, 31081, 9, 1, '3c2c34', cw=4)
    [s.fill(np.abs(np.hypot(s.X - x, s.Y - y) - q) < 1, hexc('d83c38'), .9, lit=False) for x, y, q in ((276, 80, 6), (276, 80, 3.4))]; s.fill(ell(s, 146, 86, 15, 7) & (s.noise(8, 5, 2, seed=9) > .3), hexc('b87c40'), .55, lit=False); s.fill(np.abs(np.hypot((s.X - 146) / 1.6, s.Y - 86) - 8) < .8, hexc('a06430'), .6, lit=False)
    poly_(s, [(W, 104), (W, 66), (370, 62), (346, 72), (344, 90), (362, 104)], '2c3f66'); poly_(s, [(348, 72), (326, 68), (306, 76), (304, 84), (318, 92), (346, 92)], 'e6c6ac'); [line_(s, [(318, 76 + i * 5), (296 + i * 2, 80 + i * 4)], 4, 'dcb89c') for i in range(3)]; s.lamps += [(210, 40, 190, hexc('ffe0a0'), .6)]; s.t = dict(s.t, amb=.66); return s
@scene
def bnd_blankpage():
    """하얀 첫째 쪽: 비스듬한 불빛에 떠오르는 눌린 자국"""
    s = Scene('nb', 31091); nwall(s, H, 31092, 15); lamp30(s, 60, 48, 2.4, 230, 1.1); s.lamps += [(60, 48, 120, hexc('ffd488'), .6)]; poly_(s, [(120, 6), (296, 2), (306, 92), (128, 98)], 'ffffff', 1, False); poly_(s, [(120, 6), (150, 5), (158, 97), (128, 98)], 'fff0cc', .8, False)
    for i, (y, x1, sd) in enumerate(((22, 268, 1), (38, 220, 2), (56, 280, 3), (72, 200, 4))): typeset(s, 146, y + .9, x1, y + 5, 31093 + sd, 12, .55, 'ffffff', cw=6); typeset(s, 145, y, x1, y + 4, 31093 + sd, 12, .30, '8c9cc8', cw=6)
    poly_(s, [(W, 100), (W, 40), (350, 36), (318, 48), (320, 74), (348, 98)], '23242e'); poly_(s, [(324, 48), (300, 44), (284, 50), (282, 60), (296, 70), (324, 74)], 'f0dccb'); [line_(s, [(300, 50 + i * 6), (276 + i * 2, 54 + i * 5)], 5, 'e4ccba') for i in range(3)]; s.t = dict(s.t, amb=.62); return s
@scene
def bnd_twelve():
    """사다리를 내려오는 하얀 사람 12명. 버려지는 종이"""
    s = Scene('nb', 31101); nwall(s, 78, 31102, 13); white31(s, 24, 31103, 1, 90); nfloor(s, 78, 31104); s.lamps += [(205, 84, 160, hexc('ffd488'), .55), (205, 10, 200, hexc('dce8ff'), .3)]; WW = dict(hair='ffffff', coat='f4f6fc', legs='dce2f0', skin='fbfcff')
    for i in range(6): x = 26 + i * 70; ladder30(s, x - 4, 92, x + 4, -4, 9, 12)
    for i in range(6): x = 30 + i * 70; y = (52, 34, 60, 42, 56, 38)[i]; fig(s, x + 1, y, 5.0, **WW); s.lamps.append((x, y - 18, 34, hexc('e8f0ff'), .5))
    stack30(s, 205, 96, 70, 30, 31105, True); [(fig(s, x, y, 7.4, **WW), s.lamps.append((x, y - 30, 50, hexc('e8f0ff'), .5))) for x, y in ((108, 98), (146, 100), (262, 100), (302, 98), (66, 101), (344, 101))]; [paper(s, x, y, 11, 7, a, 'fffdf6', i, 2) for i, (x, y, a) in enumerate(((166, 56, .4), (184, 42, -.5), (238, 48, .7), (226, 62, -.2), (128, 72, .9), (284, 66, -.8), (204, 30, .1)))]
    tae(s, 20, 102, 7.6); han(s, 392, 102, 8.0); return s
@scene
def bnd_count():
    """모자란 장: 창마다 들어온 팔이 책의 등을 번갈아 붙든다"""
    s = Scene('nb', 31111); nwall(s, H, 31112, 15); s.lamps += [(205, 50, 200, hexc('ffd488'), .95)]; bar_(s, 168, 4, 242, 98, 'f4e8d0', 1, False); [bar_(s, 168, y, 242, y + .8, 'cdbb98', .9, False) for y in range(6, 98, 3)]; bar_(s, 168, 4, 172, 98, 'fffdf6', 1, False); bar_(s, 238, 4, 242, 98, 'cbb893', 1, False)
    for i, (y, d, c, sk) in enumerate(((14, 1, '3a6480', 'f0dccb'), (26, -1, '24242c', 'ecd0ba'), (38, 1, '34466c', 'e6c6ac'), (50, -1, 'eebc3c', 'f2dac8'), (62, 1, '24386a', 'e0bc9c'), (74, -1, 'c8ac78', 'a8703c'), (86, 1, '585668', '6e4630'))): hands31(s, 168 + (10 if d > 0 else 64), y, d, c, 1.35, sk)
    [yarn(s, [(0, 10 + i * 13), (60, 4 + i * 14), (110, 14 + i * 12)], T31[i], 1, .2) for i in range(7) if i % 2 == 1]; return s
@scene
def bnd_line():
    """책상에 나란히 놓인 두 장. 팔꿈치가 닿는다"""
    s = Scene('nb', 31121); s.fill(ONE(), hexc('7a4a2c')); s.fill(ONE() & (s.noise(70, 3, 3, seed=5) > .55), hexc('66402a'), .8); [bar_(s, 0, y, W, y + 1, '583420', .7) for y in (22, 60)]; s.lamps += [(205, 34, 210, hexc('ffdc98'), .9)]
    paper(s, 138, 38, 92, 62, -.07, 'ffffff', 1, 0); typeset(s, 106, 20, 160, 24, 31122, 9, .35, '8c9cc8', cw=5); typeset(s, 104, 48, 150, 52, 31123, 9, 1, '2c3c6c', cw=4); paper(s, 268, 40, 92, 62, .06, 'fffaf0', 1, 0); [typeset(s, 232, 16 + i * 8, 232 + w * 1.5, 20 + i * 8, 31124 + i, 7, .9, c, cw=4) for i, (w, c) in enumerate(((44, '3c5c9c'), (52, '1c1c24'), (40, 'c86434'), (50, '3c7c54'), (36, 'b8405c')))]
    poly_(s, [(40, H), (92, H), (170, 76), (160, 64), (112, 74), (30, 92)], '2c3f66'); poly_(s, [(160, 64), (174, 58), (180, 66), (170, 77)], 'e6c6ac'); line_(s, [(180, 54), (152, 53)], 2, 'e8b84c', 1, False); line_(s, [(176, 62), (188, 44)], 2, 'e8b84c', 1, False)
    poly_(s, [(372, H), (318, H), (240, 78), (250, 66), (300, 74), (384, 92)], '23242e'); poly_(s, [(250, 66), (238, 60), (230, 67), (238, 79)], 'f0dccb'); line_(s, [(234, 64), (222, 46)], 2, 'd85040', 1, False); [bar_(s, x, y, x + 9, y + 9, 'f4f4f0', 1, False) for x, y in ((14, 14), (386, 20))]; tcup(s, 32, 40, 1.4); spool(s, 368, 34, 1.3, T31[3]); spool(s, 388, 38, 1.3, T31[1]); return s
# ================================================================ 바깥
@scene
def bnd_world():
    """온 세상이 적는다: 일곱 탑의 도시에 하얀 가루가 내리고 종이가 새 떼처럼 날아오른다"""
    s = Scene('ns', 31131); s.sky(horizon=80, cloud_y=(18, 36)); cols = ('46b3ae', 'f4f1e6', '4a7fd6', 'c9d2de', 'e8c987', 'ffffff', 'e9b93e')
    s.skyline(74, 52, 31132, .55, 'b1', .1, 160)
    for i, x in enumerate((30, 88, 146, 205, 264, 322, 380)): h = 58 + (i % 2) * 8; poly_(s, [(x - 5, 84), (x + 5, 84), (x + 3, 84 - h), (x - 3, 84 - h)], cols[i], 1, False); poly_(s, [(x, 84), (x + 5, 84), (x + 3, 84 - h), (x, 84 - h)], tuple(hexc(cols[i]) * .78), 1, False); line_(s, [(x, 84 - h), (x, 78 - h)], 1, 'ffffff', 1, False); poly_(s, [(x, 78 - h), (x + 7, 79.6 - h), (x, 82 - h)], T31[i], 1, False)
    s.skyline(86, 74, 31133, .2, 'b2', .05, 150); s.fill(s.Y > 86, hexc('28345c')); white31(s, 12, 31134, .9, 60); s.snow(520, .95); crowdl(s, 100, 4.6, 31136, 4, W, 15); r = rnd(31137)
    for i in range(46): t = r.random(); x = 205 + (r.uniform(-1, 1) * (60 + 150 * (1 - t))); y = 82 - t * 74; k = .5 + (1 - t) * .7; a = r.uniform(-.9, .9); paper(s, x, y, 9 * k, 6 * k, a, 'fffdf4', i, 1 if k > .8 else 0, .7)
    return s
@scene
def bnd_whitebook():
    """하늘에 엎어진 하얀 책이 이쪽 책의 등을 찾아 내려온다"""
    s = Scene('nw', 31141); s.fill(ONE(), s.vgrad([(0, hexc('8094cc')), (50, hexc('5468a8')), (H, hexc('34447c'))])); s.fill(s.noise(80, 9, 3, seed=6) > .56, hexc('7084c0'), .5); wbook(s, 205, 58, 214, 46); s.lamps += [(205, 54, 170, hexc('ffffff'), .5), (205, 92, 120, hexc('ffd488'), .5)]; nfloor(s, 86, 31142, 'c8b48c', '8c7a68')
    [bar_(s, 160 - i * .4, 90 - i * 2.2, 250 + i * .4, 92 - i * 2.2, ('fff8e8', 'e8dcc0')[i % 2], 1, False) for i in range(8)]; [yarn(s, [(148, 60 + i * 3), (180, 70 + (i % 3) * 3), (196 + i * 3, 74)], T31[i], 1, .2) for i in range(7)]; [bar_(s, 184 + i * 7, 74, 187 + i * 7, 92, T31[i], 1, False) for i in range(4)]
    tae(s, 132, 100, 8.4); line_(s, [(142, 62), (178, 74)], 3, '34508a'); han(s, 296, 100, 8.8); [spool(s, 214 + i * 10, 74 - abs(np.sin(i * .52)) * 13, .72, T31[i]) for i in range(7)]; hsu(s, 90, 98, 6.8); yua(s, 342, 98, 6.6); ash(s, 368, 99, 7.0); return s
@scene
def bnd_badend():
    """얇아진 종로의 낮: 건널목에서 스쳐 지나가는 두 사람, 아랫단이 빈 책"""
    s = Scene('nw', 31151); s.fill(ONE(), s.vgrad([(0, hexc('f8fafe')), (H, hexc('dfe6f2'))])); s.skyline(66, 34, 31152, .82, 'b1', .05); poly_(s, [(150, 66), (160, 66), (158, 8), (152, 8)], 'ffffff'); s.fill(s.Y > 66, hexc('cfd6e2')); [poly_(s, [(96 + i * 26, 70), (108 + i * 26, 70), (96 + i * 34, 100), (78 + i * 34, 100)], 'f8fafc') for i in range(6)]
    fig(s, 122, 98, 8.6, **{**TAE, 'hair': '9cc0a8', 'coat': 'a4b0c8', 'legs': 'a0a4b0', 'skin': 'f0e4dc'}); [bar_(s, 134 + i * 7, 70 + i, 142 + i * 7, 80 + i, 'd8a8a0') for i in (0, 1)]; fig(s, 214, 97, 9.0, **{**HAN, 'coat': '9a9ca8', 'legs': '8c8e98', 'skin': 'f8f0ea'})
    bar_(s, 288, 6, W, 90, 'c8b8ac'); bar_(s, 296, 14, 404, 80, 'eef4f8', 1, False); bar_(s, 288, 80, W, 86, 'b0a094'); poly_(s, [(322, 34), (378, 32), (380, 74), (324, 76)], 'ffffff', 1, False); poly_(s, [(322, 34), (328, 34), (330, 76), (324, 76)], 'd0d8e4', 1, False); [bar_(s, 336, 40 + i * 5, 370, 41 + i * 5, 'aeb8c8', .8, False) for i in range(3)]; s.fill(np.abs(s.Y - 58) < .6 * ((s.X > 334) & (s.X < 372)), hexc('b8c0d0'), lit=False)
    [s.fill(ell(s, x, 60, 5, 5.4) | s.rect(x - 4.6, 48, x - 2.6, 60) | s.rect(x - 1.8, 46, x + .2, 60) | s.rect(x + 1, 47, x + 3, 60) | s.rect(x + 3.6, 50, x + 5.2, 60), hexc('ffffff'), .85, lit=False) for x in (308, 396)]; s.t = dict(s.t, amb=.96); return s
# ================================================================ 끝
@scene
def bnd_toss():
    """종이 바닥을 구르는 하얀 주사위. 일곱 가닥이 팽팽하다"""
    s = Scene('nb', 31161); s.fill(ONE(), s.vgrad([(0, hexc('24305c')), (46, hexc('3c4c84')), (47, hexc('c8b48c')), (H, hexc('f0dcb0'))])); [cwin(s, 4 + i * 59, 2, 46, 28, i, True, True, False, 'c08a50') for i in range(7)]; bar_(s, 0, 44, W, 47, '6e4526'); s.lamps += [(214, 64, 200, hexc('ffe4a8'), 1.0)]; r = rnd(31162)
    for i in range(7): yarn(s, [(27 + i * 59, 28), (27 + i * 59 + (205 - 27 - i * 59) * .3, 52), (150 + i * 18, 40), (130 + i * 25, 98 + abs(i - 3) * 2)], T31[i], 2, .25)
    [s.fill(ell(s, x, y, 7, 1.8), hexc('5c4a40'), .35) for x, y in ((92, 84), (120, 78), (152, 74))]; [s.fill(np.abs(np.hypot((s.X - x) / 1.2, s.Y - y) - q) < .8, hexc('ffffff'), a, lit=False) for x, y, q, a in ((104, 72, 7, .35), (136, 66, 9, .5))]
    c = (206, 62); A = np.linspace(-.35, -.35 + 2 * np.pi, 7)[:-1]; P = [(c[0] + 30 * np.cos(a), c[1] + 28 * np.sin(a)) for a in A]; s.fill(ell(s, 210, 92, 34, 5), hexc('4c3c40'), .5); s.fill(s.poly(P), hexc('f4f6fc'), lit=False); I = [(c[0] + 15 * np.cos(a), c[1] + 14 * np.sin(a)) for a in (1.4, 1.4 + 2.094, 1.4 + 4.189)]; s.fill(s.poly(I), hexc('ffffff'), lit=False)
    [s.fill(s.poly([P[j], P[(j + 1) % 6], I[q]]), hexc(cc), lit=False) for j, q, cc in ((0, 0, 'c8d0e4'), (1, 0, 'b4bed8'), (2, 1, 'd4dcec'), (3, 1, 'e4eaf6'), (4, 2, 'eef2fa'), (5, 2, 'dce2f0'))]; [s.fill(s.line([I[j], I[(j + 1) % 3]], 1), hexc('8c98b8'), lit=False) for j in range(3)]; [s.fill(s.line([P[j], I[q]], 1), hexc('9ca8c4'), .8, lit=False) for j, q in ((0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1), (4, 2), (5, 2), (0, 2))]; s.fill(s.poly([(206, 54), (209, 56), (206, 68), (203, 60)]), hexc('d83c38'), lit=False)
    hands31(s, 340, 40, -1, '23242e', 1.5, 'f0dccb'); return s
@scene
def bnd_pen():
    """활짝 열린 창과 창틀의 펜. 노래가 들어온다"""
    s = Scene('ns', 31171); s.fill(ONE(), s.vgrad([(0, hexc('3c5498')), (50, hexc('8c94c8')), (H, hexc('f0b898'))])); s.fill(s.noise(70, 7, 3, seed=8) > .56, hexc('b0a8d0'), .4); s.skyline(88, 70, 31172, .4, 'b2', .05, 60); r = rnd(31173); [paper(s, x, y, 7, 5, a, 'ffffff', i, 0) for i, (x, y, a) in enumerate(zip(r.uniform(140, 290, 16), r.uniform(6, 70, 16), r.uniform(-1, 1, 16)))]
    bar_(s, 0, 0, 112, H, NVY2); bar_(s, 300, 0, W, H, NVY2); [s.fill(((s.X < 112) | (s.X > 300)) & (s.Y.astype(int) % 15 == q), hexc('4c3a38')) for q in (0, 1)]; [bar_(s, *b, 'a87444') for b in ((106, 0, 114, H), (298, 0, 306, H), (106, 88, 306, 95))]; poly_(s, [(114, 0), (88, 0), (74, 90), (106, 92)], 'c08a50', .9); poly_(s, [(108, 6), (92, 6), (80, 84), (104, 86)], '9cb4e0', .7); poly_(s, [(298, 0), (324, 0), (338, 90), (306, 92)], 'c08a50', .9); poly_(s, [(304, 6), (320, 6), (332, 84), (308, 86)], '9cb4e0', .7)
    s.lamps += [(206, 60, 150, hexc('ffe8c0'), .6), (60, 96, 90, hexc('ffd488'), .6), (360, 96, 90, hexc('ffd488'), .6)]; nib30(s, 206, 88, 2.1, 1, False); [s.fill(np.abs(np.hypot(s.X - 206, (s.Y - 90) * 2) - q) < 1, hexc('ffffff'), a, lit=False) for q, a in ((12, .8), (20, .5), (28, .3))]; tae(s, 60, 104, 9.6); han(s, 356, 104, 10.0); line_(s, [(72, 52), (108, 66)], 4, '34508a'); s.fill(s.disc(110, 67, 3), hexc('e6c6ac')); return s
@scene
def bnd_dawn():
    """해돋이: 등에 일곱 색이 선 책. 자는 두 사람, 손끝이 까만 애시포드, 새로 생긴 창의 시계"""
    s = Scene('ng', 31181); s.fill(ONE(), hexc('c89868')); s.fill(ONE() & (s.Y.astype(int) % 13 == 0), hexc('a87848'), .5); bar_(s, 120, 4, 292, 60, 'a87444'); m = s.rect(125, 9, 287, 56); s.fill(m, s.vgrad([(9, hexc('6c8cd0')), (30, hexc('f8b888')), (44, hexc('ffe0a0')), (56, hexc('ffd080'))]), lit=False); s.glowfill(s.disc(214, 40, 9) & m, hexc('fff8d8'), .9); [s.fill(ell(s, x, y, w, 2) & m, hexc('ffd8c0'), .8, lit=False) for x, y, w in ((160, 18, 20), (250, 24, 26), (190, 27, 14))]
    r = rnd(31182); x = 125
    while x < 287: w = r.uniform(5, 11); h = r.uniform(4, 14); s.fill(s.rect(x, 48 - h, x + w - .5, 49) & m, hexc('8c6c84'), lit=False); x += w
    s.fill(s.rect(125, 48, 287, 56), s.vgrad([(48, hexc('f8a860')), (56, hexc('6c7cb0'))]), lit=False); [s.fill(s.poly([(x, 51), (x + 9, 51), (x + 7, 54), (x + 1.4, 54)]), hexc('4c3c54'), lit=False) for x in range(130, 280, 16)]; [bar_(s, x, 4, x + 2, 60, 'a87444') for x in (178, 233)]; poly_(s, [(130, 60), (282, 60), (330, H), (84, H)], 'ffe0a0', .35, False)
    bar_(s, 340, 10, 394, 58, 'a87444'); bar_(s, 345, 14, 389, 54, '3c5468', 1, False); s.fill(s.disc(367, 34, 15), hexc('f8f0dc'), lit=False); s.fill(np.abs(np.hypot(s.X - 367, s.Y - 34) - 15) < 1.2, hexc('8a6a3c'), lit=False); [s.fill(s.disc(367 + 12 * np.cos(a), 34 + 12 * np.sin(a), .8), hexc('4c4048'), lit=False) for a in np.arange(12) * np.pi / 6]; line_(s, [(367, 34), (373, 37)], 2, '2c2430', 1, False); line_(s, [(367, 34), (378, 30.4)], 1, '2c2430', 1, False); line_(s, [(367, 34), (368, 22)], 1, 'd83c38', 1, False)
    s.fill(s.Y > 74, s.vgrad([(74, hexc('d8b078')), (H, hexc('f4dcac'))])); bar_(s, 0, 73, W, 75, '8a5c38'); desk30(s, 206, 78, 100, 24, '9c6438')
    bar_(s, 178, 64, 232, 80, 'fffaf0', 1, False); [bar_(s, 180, 66 + i * 2.4, 232, 66.8 + i * 2.4, 'd8c8a4', 1, False) for i in range(6)]; poly_(s, [(176, 63), (234, 63), (240, 60), (184, 60)], 'f0b0a0', 1, False); bar_(s, 174, 62, 182, 81, 'fff4e0', 1, False); [bar_(s, 174, 63 + i * 2.5, 182, 64.7 + i * 2.5, T31[i], 1, False) for i in range(7)]
    stack30(s, 56, 97, 44, 34, 31183, True, 'fff8e4'); sitg(s, 88, 97, 6.6, HSU31, 1); s.fill(ell(s, 90.6, 60, 2, 1.8), hexc('8c4c44')); sitg(s, 116, 101, 6.0, YUA31, 1); [line_(s, [(116 + d * 8, 64), (115 + d * 11, 78)], 3, '94948f') for d in (-1, 1)]; poly_(s, [(136, 84), (150, 78), (150, 94), (136, 89)], 'e04c3c'); bar_(s, 131, 84, 137, 89, 'f4f4f0')
    ktext(s, 'z', 100, 46, .5, '6c4c34'); ktext(s, 'z', 107, 39, .4, '6c4c34')
    sitg(s, 300, 98, 6.6, ASHC, -1, .3); s.fill(s.disc(300 - 4 * 6.6, 98 - 3.8 * 6.6, 3), hexc('1c1a22')); tae(s, 164, 101, 6.8); han(s, 254, 101, 7.1); s.lamps += [(206, 44, 150, hexc('ffe0a0'), .3)]; return s
if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(S31); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); finish28(S31[n](), os.path.join(out, n + ".png")); print("ok", n)
