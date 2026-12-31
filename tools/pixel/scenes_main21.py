# 본 게임 21챕터 장소 그림. 사용: python3 tools/pixel/scenes_main21.py <폴더> [이름 …]
# 색으로 묶는다: 강 밑의 잿빛 청록, 도는 붉은 등, 화면의 흰빛. 땅 위는 시월의 마른 하늘과 커피 갈색
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main3 import yuan
from scenes_main4 import ver, hs, SOM, HSU
from scenes_main5 import chair
from scenes_main6 import fog, water, steam_, sit, streak
from scenes_main7 import num
from scenes_main9 import bar_, ell, boxm, tv
from scenes_main10 import tae, han
from scenes_main11 import lamp_, wet, tcup, books
from scenes_main12 import cat
from scenes_main13 import motes, eri, para
from scenes_main15 import ONE
from scenes_main17 import folks, cars, siren
from scenes_main18 import bulb, tube, sack, hanj, goc, poster, tilewall
import kit
S21 = {}
def scene(f): S21[f.__name__] = f; return f
RED, PAP, TEAL, COF, LINE = 'ff4434', 'f2ecdc', '5f7c80', '8a5a38', 'b8342c'
YUNS = dict(hair='2a2622', coat='c8e04a', legs='2a3040')          # 윤성구: 형광 조끼
KR = ('1c1a20', '3a2a22', '8a8488')
kit.TH.update({
 # 시월 낮: 마르고 높은 하늘
 'rd': dict(sky=[(0, '5a92c0'), (36, '92bcd8'), (68, 'd4e2e6'), (90, 'f4ead8')], glow=(300, 18, 'fff2d0', .24), moon=None, stars=0, cloud=('c0d2dc', 'fafaf6'), haze='c8d6da', amb=1.0, ambc=(1.02, 1.0, .97),
            lamp='ffe4b0', win='eaf2f4', sea=('4a7e94', '84b0be', 'f8f4e4'), b1='bcbab2', b2='9c9e9c', b3='6e7478', ground='a8a08e', wall='e0d6c2', wall2='c0b49c', floor='9a7a58', ceil='eee6d6', trim='8a5a38'),
 # 시월 저녁: 커피색 노을
 're': dict(sky=[(0, '2c3a5c'), (34, '6a6078'), (62, 'c08468'), (90, 'f2c48c')], glow=(300, 64, 'ffc080', .40), moon=None, stars=5, cloud=('46506c', 'dca080'), haze='a07c74', amb=.82, ambc=(1.03, .95, .88),
            lamp='ffcc84', win='ffd48c', sea=('34486a', '8a7478', 'ffcc94'), b1='7c6664', b2='54505c', b3='2e3446', ground='64585a', wall='b89a7c', wall2='92785e', floor='6e5442', ceil='443e48', trim='8a5a38'),
 # 시월 밤: 먹청색
 'rn': dict(sky=[(0, '080f1e'), (44, '14243a'), (74, '2a4050'), (90, '3e5258')], glow=(205, 66, 'cfe4ea', .12), moon=None, stars=26, cloud=('121f30', '3c5058'), haze='2c404c', amb=.64, ambc=(.92, .98, 1.04),
            lamp='ffd490', win='ffdc98', sea=('08141e', '1e343e', 'ffd8a0'), b1='34444e', b2='22303a', b3='101a24', ground='2c383e', wall='565e62', wall2='40484c', floor='4a4038', ceil='181f26', trim='8a5a38'),
 # 강 밑: 잿빛 청록과 붉은 등
 'ru': dict(sky=[(0, '0a1214'), (90, '1e2c2e')], glow=(205, 50, 'ff6a50', .08), moon=None, stars=0, cloud=('0a1214', '2a3a3c'), haze='22302f', amb=.58, ambc=(.92, 1.02, 1.04),
            lamp='ffe8d0', win='ffe8d0', sea=('0a1416', '243638', 'ff7a60'), b1='4a6064', b2='33464a', b3='182426', ground='30403f', wall='6c8488', wall2='526a6e', floor='3e4e50', ceil='141c1e', trim='b8342c'),
})
# ---------------------------------------------------------------- 도구
def redlamp(s, x, y, k=1.0, r=110, a=.55):
    """천장의 도는 붉은 등: 갓과 두 갈래 빛"""
    bar_(s, x - 4 * k, y - 4 * k, x + 4 * k, y - 2 * k, '20282a'); s.glowfill(s.disc(x, y, 2.6 * k), hexc(RED), 1.1); s.lamps.append((x, y, r, hexc(RED), a))
    for d in (-1, 1): s.fill(s.poly([(x, y), (x + d * 78 * k, y + 7 * k), (x + d * 78 * k, y + 24 * k)]), hexc('ff5a44'), .13, lit=False)
def shoes_(s, x, y, k=1.0, c='2a2426'):
    for d in (0, 1): s.fill(ell(s, x + d * 5.4 * k, y - 1.2 * k, 2.2 * k, 1.5 * k) | s.rect(x + (d * 5.4 - 2.2) * k, y - 3 * k, x + (d * 5.4 + .2) * k, y), hexc(c)); s.fill(ell(s, x + d * 5.4 * k - .8 * k, y - 2.4 * k, 1 * k, .6 * k), hexc('0c0a0c'))
def slip(s, x, y, w=30, h=40, rows=7, c=PAP, ink='5a5048', stamp=True, tilt=0):
    P = s.poly([(x, y), (x + w, y + tilt), (x + w - tilt * .5, y + h + tilt), (x - tilt * .5, y + h)]); s.fill(P, hexc(c)); r = rnd(int(x + y * 7 + w))
    for i in range(rows): yy = y + h * (i + 1.4) / (rows + 2); s.fill(P & s.rect(x + w * .12, yy, x + w * r.uniform(.5, .88), yy + max(1, h * .035)), hexc(ink), .8)
    if stamp: s.fill((np.abs(np.hypot(s.X - x - w * .76, s.Y - y - h * .84) - w * .11) < max(.8, w * .03)), hexc('c0382c'), .85)
def tapel(s, x, y, w=14, c='f4ecc8'): s.fill(s.rect(x, y, x + w, y + 4), hexc(c)); s.fill(s.rect(x + 2, y + 1.6, x + w - 3, y + 2.6), hexc('4a4a58'))
def wfold(s, x, y, k=1.0, c='6a7a80', down=False):
    """접이식 의자"""
    if down: s.fill(s.line([(x - 6 * k, y - 1 * k), (x + 6 * k, y - 3 * k)], max(1, int(2 * k))), hexc(c)); s.fill(s.line([(x - 5 * k, y - 3 * k), (x + 6 * k, y - 0 * k)], max(1, int(k))), hexc(c) * .7); return
    s.fill(s.rect(x - 3 * k, y - 11 * k, x + 3 * k, y - 7 * k), hexc(c)); s.fill(s.rect(x - 3.4 * k, y - 5.6 * k, x + 3.4 * k, y - 4.2 * k), hexc(c) * 1.15)
    [s.fill(s.line([(x + a * k, y - 11 * k), (x + b * k, y)], max(1, int(.8 * k))), hexc(c) * .7) for a, b in ((-3, 3), (3, -3))]
def corridor(seed, amb=.58, wl=None, lamps=True, x0=172, x1=238, y0=24, y1=66, lineon=True, tile=True):
    """지하 6층 복도. wl = 물 높이(화면 y). 벽의 붉은 줄은 무릎 높이"""
    s = Scene('ru', seed); s.t = dict(s.t, amb=amb); s.fill(ONE(), hexc('5c7478'))
    s.fill(s.poly([(0, 0), (W, 0), (x1, y0), (x0, y0)]), hexc('223032')); s.fill(s.poly([(0, H), (W, H), (x1, y1), (x0, y1)]), hexc('4a5c5e'))
    lw = s.poly([(0, 0), (x0, y0), (x0, y1), (0, H)]); rw = s.poly([(W, 0), (x1, y0), (x1, y1), (W, H)]); s.fill(lw, hexc('6a8488')); s.fill(rw, hexc('5e787c'))
    if tile:                                                                                   # 벽의 이음과 바닥의 이음
        for q in (.2, .38, .54, .68, .8, .9): xa, xb = x0 * q, W - (W - x1) * q; s.fill(lw & (np.abs(s.X - xa) < .8), hexc('4a6064')); s.fill(rw & (np.abs(s.X - xb) < .8), hexc('425a5e')); yy = H - (H - y1) * q; s.fill(s.poly([(0, H), (W, H), (x1, y1), (x0, y1)]) & (np.abs(s.Y - yy) < .5), hexc('3c4c4e'))
        s.fill((lw | rw) & (s.noise(30, 8, 2, seed=seed + 3) > .62), hexc('4e666a'), .6)
    if lineon:
        for a, b, c, d in ((0, 78, x0, 56), (W, 78, x1, 56)): s.fill(s.line([(a, b), (c, d)], 2), hexc(LINE)); s.fill(s.line([(a, b + 3), (c, d + 1)], 1), hexc('8a3a34'), .7)
    for q in (.10, .46): xa = x0 * q; xb = x0 * (q + .2); ya = y0 * (q + .1); s.fill(s.poly([(xa + 6, ya + 16), (xb, ya + 20), (xb, 102 - (102 - y1) * (q + .2)), (xa + 6, 102 - (102 - y1) * q)]), hexc('3c5054')); s.fill(s.rect(xb + 3, ya + 24, xb + 11 - q * 6, ya + 28), hexc('d8e0dc')); s.fill(s.rect(xb + 4, ya + 25.6, xb + 9 - q * 6, ya + 26.6), hexc('4a5456'))
    s.fill(s.rect(x0, y0, x1, y1), hexc('28383a'))
    if lamps: [redlamp(s, x, y, k) for x, y, k in ((102, 14, 1.0), (308, 14, 1.0), (178, 23, .55), (232, 23, .55))]
    if wl is not None: flood_(s, wl, seed + 9)
    return s
def flood_(s, wl, seed=1, ash=True, red=True):
    m = s.Y > wl; s.fill(m, hexc('1c3236'), .82, lit=False); r = rnd(seed); s.fill(np.abs(s.Y - wl) < .8, hexc('7a9698'), .8)
    for x, y in zip(r.uniform(0, W, 60), r.uniform(wl + 2, H, 60)): a = r.uniform(5, 18) * (.4 + (y - wl) / 40); s.fill(s.rect(x, y, x + a, y + 1), hexc('c0483c' if red and r.uniform() < .5 else '4a686c'), .55, lit=False)
    if ash: [s.fill(s.rect(x, y, x + 1.6, y + 1), hexc('9aa4a2'), .8) for x, y in zip(r.uniform(0, W, 46), r.uniform(wl + 1, H, 46))]
def ctrl(seed, amb=.62, x=205, show=None, red_=True, chairs=1):
    """관제실: 화면 넷(하나만 산다), 긴 책상, 쇠 상자의 종이테이프"""
    s = Scene('ru', seed); s.t = dict(s.t, amb=amb, ambc=(.98, 1.0, 1.0)); s.fill(ONE(), hexc('62787c')); s.fill(s.rect(0, 0, W, 5), hexc('2a3638')); [s.fill(s.rect(a, 5, a + 1, 74), hexc('4e6468')) for a in range(18, W, 44)]; s.fill(s.rect(0, 5, W, 74) & (s.noise(34, 9, 2, seed=seed + 1) > .64), hexc('54696d'), .7)
    s.fill(s.rect(0, 76, W, H), hexc('3a484a')); s.fill(s.rect(0, 76, W, H) & (((s.X + s.Y * 2).astype(int) % 26) == 0), hexc('2e3a3c'))
    s.fill(s.line([(0, 63), (W, 63)], 2), hexc(LINE), .75)
    for i, a in enumerate((x - 112, x - 52, x + 34, x + 88)): w, h = 46, 28; bar_(s, a - 2, 12, a + w + 2, 12 + h + 4, '1a2022'); s.fill(s.rect(a, 14, a + w, 14 + h), hexc('0a0e10'), lit=False); s.fill(s.line([(a + 4, 18), (a + 14, 18)], 1), hexc('2e3a3e'), lit=False)
    # 살아 있는 화면 (둘째 칸을 넓게)
    a = x - 52; bar_(s, a - 4, 9, a + 84, 54, '20282a'); m = s.rect(a, 12, a + 80, 51); s.glowfill(m, hexc('9ab4b8'), .55); s.lamps.append((a + 40, 34, 170, hexc('c4e4ea'), .55)); s.scr = (a, 12, a + 80, 51)
    if show: show(s, a, 12, m)
    [s.fill(m & (s.Y.astype(int) == y), hexc('5c7478'), .30, lit=False) for y in range(12, 52, 3)]
    if red_: s.glowfill(s.disc(a + 88, 14, 1.8), hexc(RED), 1.2); s.lamps.append((a + 88, 14, 44, hexc(RED), .7))
    bar_(s, x - 130, 66, x + 130, 71, '8a7a62'); bar_(s, x - 130, 71, x + 130, 74, '5c5040'); [bar_(s, b, 74, b + 6, 92, '4c4234') for b in (x - 124, x + 118)]
    bar_(s, x + 44, 55, x + 82, 66, '4a5458'); bar_(s, x + 46, 57, x + 60, 64, '2c3436'); [s.glowfill(s.disc(x + 66 + i * 5, 60, 1.2), hexc(c), .8) for i, c in enumerate((RED, 'ffd070', '8af0a0'))]; tapel(s, x + 62, 62, 17)
    return s
def twobysofa(s, a, y, m, k=4.6, blur=0):
    """화면 속: 한 의자에 반씩 걸터앉은 두 사람 (안경 다리의 고무줄, 웃는 입)"""
    s.glowfill(m, hexc('8aa6aa'), .5); s.glowfill(m & (s.Y > y + 27), hexc('6a8488'), .45); x = a + 40; Y = y + 47
    fig(s, x - 9, Y, k, hair='2e2a2a', coat='d8dcd8', legs='3a4448'); s.fill(s.rect(x - 9 - 1.4 * k, Y - 8.3 * k, x - 9 + 1.4 * k, Y - 7.7 * k), hexc('2a2a2a')); s.fill(s.rect(x - 9 - 2.0 * k, Y - 8.5 * k, x - 9 - 1.2 * k, Y - 7.5 * k), hexc('d8a040'))
    fig(s, x + 9, Y - 2, k, hair='4a3226', coat='e8e4d8', legs='3a4448'); s.fill(s.rect(x + 9 - 1.9 * k, Y - 2 - 9 * k, x + 9 - 1.1 * k, Y - 2 - 6 * k) | s.rect(x + 9 + 1.1 * k, Y - 2 - 9 * k, x + 9 + 1.9 * k, Y - 2 - 6 * k), hexc('4a3226'))
    s.fill(s.rect(x - 24, Y - 9, x + 24, Y - 4) & m, hexc('5a4a3a')); s.fill(~m & s.rect(a - 4, y + 39, a + 84, y + 42), hexc('20282a'))
def bridge(s, y, xs, c='3a4a56', h=8, lit_=True):
    bar_(s, 0, y, W, y + 3, c); [bar_(s, x, y + 3, x + 5, y + 3 + h, c) for x in xs]; lit_ and [s.glowfill(s.disc(x + 14, y - 2, 1), hexc('ffd490'), 1.0) for x in xs]
def dome_(s, x, base, k=1.0, c='c8ccc8', lit_=False):
    """강변 전망대: 둥근 지붕과 유리 띠, 옥상의 망원경"""
    bar_(s, x - 30 * k, base - 26 * k, x + 30 * k, base, c); s.fill(ell(s, x, base - 26 * k, 30 * k, 12 * k) & (s.Y < base - 26 * k), hexc(c) * 1.08); g = s.rect(x - 27 * k, base - 22 * k, x + 27 * k, base - 12 * k); s.fill(g, hexc('ffd890' if lit_ else '3a5058')); [s.fill(g & (np.abs(s.X - x - a * k) < .8), hexc(c) * .8) for a in range(-21, 27, 8)]
    bar_(s, x - 6 * k, base - 10 * k, x + 6 * k, base, '28363c'); [(bar_(s, x + a * k, base - 42 * k, x + (a + 1.4) * k, base - 36 * k, '4a5458'), s.fill(s.line([(x + (a - 3) * k, base - 43 * k), (x + (a + 4) * k, base - 41 * k)], max(1, int(2 * k))), hexc('5a666a'))) for a in (-12, 0, 11)]
def fence(s, y, x0, x1, h=18, c='d8dcd4', stripe='e8a030'):
    for x in np.arange(x0, x1, 16): bar_(s, x, y - h, x + 15.2, y, c); s.fill(s.rect(x, y - h, x + 15.2, y) & (((s.X + s.Y).astype(int) // 5 % 2) == 0) & (s.Y > y - h * .35), hexc(stripe))
def mixer(s, x, y, k=1.0, d=1, c='d8d4c4', cab='c06a34'):
    """레미콘"""
    P = lambda L: s.poly([(x + a * k * d, y + b * k) for a, b in L])
    s.fill(P([(-24, -7), (22, -7), (22, -4), (-24, -4)]), hexc('2c3436')); s.fill(P([(12, -20), (21, -20), (25, -12), (25, -5), (12, -5)]), hexc(cab)); s.fill(P([(14.6, -18), (20, -18), (23, -12), (14.6, -12)]), hexc('a8c8d0')); s.fill(P([(-22, -20), (-14, -26), (4, -24), (10, -16), (6, -8), (-16, -8)]), hexc(c))
    s.fill(P([(-18, -23), (-14, -25.4), (-6, -8), (-11, -8)]) | P([(-6, -25), (-1, -24.6), (6, -10), (2, -8)]), hexc('5a8a9a')); s.fill(P([(-27, -19), (-21, -23), (-20, -18), (-26, -10)]), hexc('6a7070'))
    [(s.fill(s.disc(x + a * k * d, y - 3 * k, 3.6 * k), hexc('16181a')), s.fill(s.disc(x + a * k * d, y - 3 * k, 1.4 * k), hexc('8a9090'))) for a in (-17, -9, 17)]; s.glowfill(s.disc(x + 25 * k * d, y - 7 * k, 1.2 * k), hexc('fff0c0'), 1.0)
def lilies(s, x, y, k=1.0): [s.fill(s.line([(x, y), (x + a * k, y - 7 * k)], 1), hexc('5a7a5a')) or s.fill(s.disc(x + a * k, y - 8 * k, 1.6 * k), hexc('fbfbf6')) for a in (-3, 0, 3)]
def tagneck(s, x, y, k=1.0, c='e8ecea'): s.fill(s.line([(x - 3 * k, y - 9 * k), (x, y), (x + 3 * k, y - 9 * k)], 1), hexc('4a7aa0')); bar_(s, x - 3 * k, y, x + 3 * k, y + 8 * k, c); bar_(s, x - 2 * k, y + 1.4 * k, x + .4 * k, y + 4.6 * k, '9a8a7a'); s.fill(s.rect(x - 2 * k, y + 5.8 * k, x + 2 * k, y + 6.6 * k), hexc('4a5458'))
# ================================================================ 땅 위, 시작
@scene
def riv_office():
    """12층 국장실: 빈 상자 열일곱 개, 의자 등받이의 남색 겉옷, 비 묻은 창"""
    s = Scene('rd', 2101); s.t = dict(s.t, amb=.84, ambc=(.97, 1.0, 1.02)); s.sky(horizon=64, cloud_y=(4, 40)); s.fill(ONE(), hexc('b8c4c8'), .35); s.skyline(60, 30, 2102, .55, 'b2', .1); w = s.rect(120, 6, 300, 60)
    s.fill(~w, hexc('b8a88c')); [bar_(s, x, 6, x + 3, 60, 'ded4be') for x in (120, 178, 238, 297)]; bar_(s, 116, 3, 304, 7, 'ded4be'); bar_(s, 114, 60, 306, 65, 'ded4be'); s.rain(.28); s.fill(~w & (s.Y < 80), hexc('b8a88c'))
    for x in (8, 60, 316, 368): bar_(s, x, 14, x + 36, 74, 'a8987c'); bar_(s, x + 2, 16, x + 34, 72, 'c0b094')
    s.fill(s.rect(0, 78, W, H), hexc('7a5e48')); s.fill(s.rect(0, 78, W, H) & ((s.X.astype(int) + s.Y.astype(int) * 3) % 41 == 0), hexc('6a5040'))
    s.fill(s.rect(178, 38, 212, 76), hexc('3a3432')); s.fill(s.poly([(172, 42), (218, 42), (224, 76), (166, 76)]), hexc('2a3a66')); s.fill(s.poly([(190, 42), (200, 42), (196, 62)]), hexc('1c2a4c')); s.fill(s.line([(178, 48), (174, 74)], 2), hexc('1c2a4c')); s.fill(s.line([(212, 48), (216, 74)], 2), hexc('1c2a4c'))
    bar_(s, 130, 70, 270, 75, '7a5238'); bar_(s, 134, 75, 266, 94, '5c3c2a'); tcup(s, 238, 70, 1.1); slip(s, 150, 66, 22, 5, 1, stamp=False)
    for x, y in ((6, 100), (42, 100), (78, 100), (12, 82), (48, 82), (84, 82), (20, 64), (58, 64), (30, 46)): boxm(s, x, y, 33, 17, ('c89a64', 'bc8e5a', 'd0a470')[(x + y) % 3])
    for x, y in ((300, 100), (336, 100), (372, 100), (310, 82), (346, 82), (380, 82), (330, 64), (366, 64)): boxm(s, x, y, 33, 17, ('c89a64', 'bc8e5a', 'd0a470')[(x + y) % 3])
    fig(s, 284, 101, 6.2, **SOM); bar_(s, 276, 58, 288, 72, '5a7a9a'); tae(s, 128, 102, 6.6); return s
@scene
def riv_attic():
    """비 오는 다락: 기울어진 천장의 작은 창, 신문 위의 고양이, 아래에서 올라오는 화덕 빛"""
    s = Scene('rn', 2111); s.t = dict(s.t, amb=.72, ambc=(.98, 1.0, 1.02)); s.fill(ONE(), hexc('5a4c40')); s.fill(s.poly([(0, 60), (150, 0), (W, 0), (W, 78), (0, 78)]), hexc('6a5a4a')); s.fill(s.poly([(0, 60), (150, 0), (0, 0)]), hexc('4a3c32'))
    [s.fill(s.line([(x, 0), (x - 60, 24)], 3), hexc('3a2e26')) for x in (60, 120)]; [s.fill(s.rect(x, 0, x + 2, 78), hexc('544638')) for x in (188, 236, 330, 380)]; bar_(s, 0, 0, W, 4, '3a2e26')
    w = s.rect(246, 14, 318, 56); s.fill(w, hexc('5c7484'), lit=False); r = rnd(2112); s.fill(w & s.poly([(246, 44), (262, 36), (278, 45), (290, 34), (318, 43), (318, 56), (246, 56)]), hexc('34485a'), lit=False); [s.fill(w & s.line([(x, y), (x - 2, y + 6)], 1), hexc('b8ccd4'), .7, lit=False) for x, y in zip(r.uniform(248, 318, 44), r.uniform(12, 54, 44))]
    s.lamps.append((282, 36, 150, hexc('b8d4e0'), .55)); [bar_(s, *a, '4a3a2c') for a in ((243, 11, 321, 14), (243, 56, 321, 60), (243, 11, 246, 60), (318, 11, 321, 60), (281, 14, 283, 56))]
    s.fill(s.rect(0, 78, W, H), hexc('5c4634')); [s.fill(s.rect(0, y, W, y + 1), hexc('463426')) for y in (84, 91, 98)]
    g = s.rect(40, 88, 104, H); s.fill(g, hexc('1c1410'), lit=False); s.glowfill(g & (s.Y > 95), hexc('ff9a4a'), .5); s.lamps.append((72, 100, 110, hexc('ff9a50'), .7)); [s.fill(s.rect(x, 78, x + 3, H), hexc('7a5a3e')) for x in (50, 92)]; [s.fill(s.rect(50, y, 95, y + 2), hexc('7a5a3e')) for y in (84, 93)]
    bar_(s, 140, 72, 232, 84, '8a94a0'); bar_(s, 140, 68, 168, 74, 'e8e4dc'); bar_(s, 226, 88, 312, 94, PAP); [s.fill(s.rect(x, y, x + 16, y + 1), hexc('5a5450')) for x in (230, 252, 274, 294) for y in (89.4, 91.6)]; cat(s, 268, 90, 1.7, '34323a', 1, True)
    bar_(s, 340, 62, 376, 78, '7a5238'); s.fill(s.disc(350, 70, 5), hexc('3a2a20')); s.glowfill(s.rect(360, 66, 373, 69), hexc('ffd070'), .8); s.fill(s.line([(366, 62), (380, 44)], 1), hexc('c8ccd0')); han(s, 196, 101, 7.4); return s
@scene
def riv_dome():
    """폐쇄된 전망대 1층: 매표소 창구, 2014년 11월의 달력, 승강기, 창밖의 강변 불빛"""
    s = Scene('rn', 2121); s.t = dict(s.t, amb=.56); s.fill(ONE(), hexc('5c686c')); m = s.rect(236, 12, W, 58); s.sky(horizon=50, cloud_y=(6, 26)); s.skyline(50, 22, 2122, .5, 'b2', .1, wins=60); s.sea(50); bridge(s, 46, range(240, W, 38)); [streak(s, x, 52, 5, 4) for x in range(246, W, 34)]
    s.fill(~m, hexc('6a7678')); s.fill(ell(s, 205, 0, 240, 12), hexc('3a4648')); [s.fill(m & (np.abs(s.X - x) < 1.4), hexc('3a4648')) for x in range(236, W, 34)]; s.fill(s.rect(236, 56, W, 60), hexc('3a4648'))
    s.fill(s.rect(0, 80, W, H), hexc('4e5a5c')); s.fill(ell(s, 205, 96, 150, 12), hexc('5c6a6c')); s.fill(np.abs(ell(s, 205, 96, 120, 9).astype(int) - ell(s, 205, 96, 114, 8).astype(int)) > 0, hexc('a8885a'))
    bar_(s, 16, 26, 88, 80, '7a5a44'); bar_(s, 22, 32, 82, 54, '2a3234'); [bar_(s, x, 32, x + 1.6, 54, '7a5a44') for x in (41, 61)]; bar_(s, 12, 54, 92, 58, '9a7656'); bar_(s, 24, 14, 80, 24, PAP); [s.fill(s.rect(28, y, 28 + w, y + 1.4), hexc('4a4a50')) for y, w in ((16.6, 32), (20, 40))]
    bar_(s, 98, 28, 124, 58, 'f8f4e8'); s.fill(s.rect(98, 28, 124, 34), hexc('b8342c')); num(s, '11', 107, 36, 1, '3a3a40'); [s.fill(s.rect(101 + (i % 7) * 3.2, 45 + (i // 7) * 3, 102.8 + (i % 7) * 3.2, 46.6 + (i // 7) * 3), hexc('6a6a70')) for i in range(28)]; num(s, '2014', 103, 29, 1, 'ffffff')
    bar_(s, 142, 16, 196, 80, '8a9698'); bar_(s, 146, 20, 192, 80, 'a8b4b6'); s.fill(s.rect(168.4, 20, 169.6, 80), hexc('4a5658')); bar_(s, 202, 44, 212, 62, '3a4648'); [s.glowfill(s.disc(207, y, 1.8), hexc(c), .9) for y, c in ((49, 'ffd070'), (57, '8a9698'))]
    s.lamps += [(207, 50, 60, hexc('ffd070'), .5), (320, 40, 190, hexc('b8ccd8'), .45)]
    poster(s, 218, 26, 14, 20); tae(s, 262, 100, 7.6); han(s, 300, 101, 8.0); s.lamps.append((262, 76, 90, hexc('fff0c8'), .7)); s.fill(s.poly([(255, 78), (186, 60), (186, 96)]), hexc('fff4cc'), .14, lit=False); return s
@scene
def riv_door():
    """강 밑의 쇠문: 낮게 달린 왼쪽 번호판과 높이 달린 오른쪽 번호판, 도는 붉은 등 넷"""
    s = Scene('ru', 2131); s.t = dict(s.t, amb=.62); s.fill(ONE(), hexc('5c7074')); s.fill(s.rect(0, 0, W, 8), hexc('1e2a2c')); [s.fill(s.rect(x, 8, x + 1, 82), hexc('465a5e')) for x in range(20, W, 36)]; s.fill(s.rect(0, 8, W, 82) & (s.noise(28, 9, 2, seed=2132) > .62), hexc('4c6064'), .7); s.fill(s.rect(0, 82, W, H), hexc('38484a'))
    bar_(s, 132, 8, 278, 84, '2c3a3c'); bar_(s, 140, 14, 270, 84, '7a8a8c'); s.fill(s.rect(204, 14, 206, 84), hexc('2c3a3c')); [bar_(s, x, y, x + 44, y + 3, '5c6c6e') for x in (150, 216) for y in (26, 50, 72)]; [s.fill(s.disc(x, y, 1.2), hexc('4a5a5c')) for x in (145, 199, 211, 265) for y in range(20, 82, 10)]; s.fill(np.abs(np.hypot(s.X - 205, s.Y - 50) - 9) < 2, hexc('b8c4c4')); s.fill(s.line([(196, 50), (214, 50)], 2) | s.line([(205, 41), (205, 59)], 2), hexc('b8c4c4'))
    for x, y in ((104, 58), (286, 32)):
        bar_(s, x, y, x + 20, y + 24, '20282a'); [bar_(s, x + 2.4 + (i % 3) * 5.4, y + 6 + (i // 3) * 4.4, x + 6.6 + (i % 3) * 5.4, y + 9.4 + (i // 3) * 4.4, 'd8e0dc' if i not in ((0, 1, 2, 3) if x == 104 else (0, 1, 9)) else '9a9080') for i in range(12)]; s.glowfill(s.rect(x + 2, y + 1.6, x + 18, y + 4.4), hexc(RED), .8); s.lamps.append((x + 10, y + 8, 40, hexc('ff8a70'), .6))
    [redlamp(s, x, 14, .9, 90, .6) for x in (48, 122, 288, 362)]; tae(s, 82, 101, 7.8); s.fill(s.line([(88, 74), (104, 70)], 4), hexc('2c3a34')); han(s, 326, 102, 8.6); s.fill(s.line([(318, 66), (306, 48)], 4), hexc('23242e')); s.fill(s.disc(305, 46, 2.2), hexc('f0dccc')); return s
@scene
def riv_hall():
    """지하 6층 복도: 무릎 높이의 붉은 줄, 문패들, 하얀 천을 덮은 바퀴 탁자"""
    s = corridor(2141, .62); bar_(s, 184, 34, 226, 66, '4a5c60'); bar_(s, 188, 38, 222, 66, '7a8e92'); s.glowfill(s.disc(216, 53, 1.2), hexc(RED), 1.0)
    bar_(s, 178, 64, 232, 67, 'f4f4ee'); s.fill(s.poly([(176, 66), (234, 66), (238, 82), (172, 82)]), hexc('e4e8e4')); [s.fill(s.line([(x, 67), (x + d, 81)], 1), hexc('b8c2c0')) for x, d in ((186, -2), (198, -1), (212, 1), (224, 2))]; [s.fill(s.disc(x, 86, 2), hexc('1c2426')) for x in (180, 230)]; [bar_(s, x - .5, 82, x + .5, 85, '6a7a7c') for x in (180, 230)]; s.lamps.append((205, 66, 80, hexc('ffffff'), .5))
    tae(s, 134, 102, 8.0); han(s, 284, 103, 8.6); s.fill(s.poly([(140, 74), (196, 56), (196, 92)]), hexc('fff4cc'), .12, lit=False); return s
def kilnroom(seed, amb=.60, fire=True):
    s = Scene('ru', seed); s.t = dict(s.t, amb=amb); s.fill(ONE(), hexc('54666a')); s.fill(s.rect(0, 0, W, 6), hexc('1c2628')); [bar_(s, 0, y, W, y + 3, '3c4e52') for y in (12, 20)]; [bar_(s, x, 6, x + 4, 78, '46585c') for x in range(26, W, 58)]
    s.fill(s.rect(0, 78, W, H), hexc('36444a')); m = s.rect(150, 14, 262, 78); s.fill(m, hexc('1a2224')); fire and (s.glowfill(ell(s, 206, 60, 38, 16), hexc('ff7a34'), .9), s.glowfill(ell(s, 206, 63, 24, 9), hexc('ffd880'), .9), s.lamps.append((206, 60, 190, hexc('ff8a44'), .85)))
    fire or s.fill(ell(s, 206, 60, 38, 16), hexc('0c1012'), lit=False); s.fill(np.abs(np.sqrt(((s.X - 206) / 40) ** 2 + ((s.Y - 60) / 18) ** 2) - 1) < .10, hexc('7a8a8c'))
    [bar_(s, 150, y, 262, y + 2.4, '8a9698') for y in (14, 20, 26, 32)]                         # 올라간 셔터
    s.fill(s.poly([(170, 78), (242, 78), (286, H), (126, H)]), hexc('20282a')); [s.fill(s.poly([(170 - 44 * q, 78 + 24 * q), (242 + 44 * q, 78 + 24 * q), (242 + 44 * q, 80 + 24 * q), (170 - 44 * q, 80 + 24 * q)]), hexc('3a4648')) for q in (.05, .22, .42, .66, .9)]
    return s
@scene
def riv_kiln_room():
    """폐기실: 저 혼자 올라간 셔터, 불이 들어온 화로, 화로 쪽으로 흐르는 벨트"""
    s = kilnroom(2151); bar_(s, 26, 34, 84, 62, 'e8e0c8'); [s.fill(s.rect(26, y, 84, y + 2) & (((s.X - s.Y).astype(int) // 5 % 2) == 0), hexc('c8382c')) for y in (34, 60)]; [s.fill(s.rect(34, y, 34 + w, y + 2), hexc('5a5048')) for y, w in ((42, 40), (48, 30), (54, 36))]
    for x, d in ((112, 1), (300, -1)): s.fill(s.line([(x, 6), (x + d * 6, 34), (x + d * 24, 46)], 4), hexc('7a8a8e')); s.fill(s.disc(x + d * 6, 34, 4), hexc('5a686c')); s.fill(s.line([(x + d * 24, 46), (x + d * 32, 40)], 2) | s.line([(x + d * 24, 46), (x + d * 32, 52)], 2), hexc('9aa8aa'))
    redlamp(s, 340, 12, 1.0); [boxm(s, x, y, 24, 14, 'a8875c') for x, y in ((330, 96), (358, 98), (344, 82))]; tae(s, 90, 102, 7.8); han(s, 312, 102, 8.2); return s
@scene
def riv_slip():
    """멎은 화로 앞: 손바닥 위의 누런 처리증, 같은 도장 셋"""
    s = kilnroom(2161, .50, False); s.glowfill(ell(s, 206, 64, 26, 7), hexc('c0481c'), .5); s.lamps.append((206, 60, 120, hexc('d8602c'), .45)); s.fill(ONE(), hexc('10181a'), .35)
    X, Y = 146, 6; P = s.poly([(X, Y + 3), (X + 118, Y - 2), (X + 122, H), (X - 4, H)]); s.fill(P, hexc('d8c48c')); s.fill(P & (s.noise(26, 12, 2, seed=2162) > .60), hexc('c4ac70'), .7); s.lamps.append((206, 40, 130, hexc('fff0cc'), .75))
    s.fill(s.rect(X + 24, Y + 6, X + 92, Y + 11), hexc('4a4034')); s.fill(s.rect(X + 14, Y + 15, X + 106, Y + 16), hexc('4a4034'))
    for i, y in enumerate((24, 46, 68)): num(s, str(i + 1), X + 12, Y + y, 1.3, '4a4034'); s.fill(s.rect(X + 24, Y + y, X + 74 - i * 5, Y + y + 3), hexc('4a4034')); s.fill(s.rect(X + 24, Y + y + 6, X + 56, Y + y + 8), hexc('6a5c48')); s.fill(np.abs(np.hypot(s.X - X - 96, s.Y - Y - y - 4) - 8) < 1.6, hexc('b8342c'), .9); s.fill(s.rect(X + 91, Y + y + 3, X + 101, Y + y + 5), hexc('b8342c'), .9)
    for x, d in ((134, 1), (276, -1)): s.fill(s.poly([(x - 14 * d, H), (x + 4 * d, 74), (x + 16 * d, 70), (x + 20 * d, 78), (x + 12 * d, H)]), hexc('d8b496')); s.fill(s.poly([(x - 40 * d, H), (x - 10 * d, 82), (x + 2 * d, H)]), hexc('2c3a34'))
    return s
@scene
def riv_film():
    """관제실: 빨간 불이 들어온 화면 하나, 화면 속에 반씩 걸터앉은 두 사람"""
    s = ctrl(2171, show=twobysofa); chair(s, 200, 100, 1.7, '6a7a80'); tae(s, 128, 103, 8.0); han(s, 268, 103, 8.4); bar_(s, 96, 60, 108, 66, 'd8d0c0'); tcup(s, 122, 66, 1.0); return s
@scene
def riv_keys():
    """관제실 문가: 겉옷 없이 어깨가 젖은 사람, 확성기와 서류철, 책상 위의 열쇠 두 개"""
    s = ctrl(2181, .60, x=150, show=lambda s, a, y, m: s.fill(m & (s.noise(5, 2, 2, seed=2182) > .55), hexc('5c7478'), .6, lit=False)); bar_(s, 312, 8, 380, 90, '20282a'); bar_(s, 318, 13, 374, 90, '3c4c50'); s.glowfill(s.rect(318, 13, 374, 20), hexc(RED), .3); s.lamps.append((346, 40, 90, hexc('ff8a70'), .55))
    k = 8.0; x, y = 346, 101; fig(s, x, y, k, hair='a8a8b0', coat='e4e8ec', legs='1e2030'); s.fill(s.rect(x - .4 * k, y - 6.8 * k, x + .4 * k, y - 4.4 * k), hexc('8a3a3c')); s.fill(s.rect(x - 1.8 * k, y - 6.8 * k, x + 1.8 * k, y - 5.9 * k), hexc('a8b8c4'), .7)
    s.fill(s.poly([(x - 24, y - 34), (x - 10, y - 30), (x - 10, y - 24), (x - 24, y - 18)]), hexc('d8d4c4')); s.fill(s.rect(x - 11, y - 30, x - 5, y - 24), hexc('b83c30')); bar_(s, x + 11, y - 34, x + 24, y - 16, '7a8a94'); bar_(s, x + 13, y - 32, x + 22, y - 24, PAP)
    for a in (190, 212): s.glowfill(np.abs(np.hypot(s.X - a, s.Y - 64) - 3.4) < 1.2, hexc('f0c860'), .7); s.glowfill(s.rect(a + 3, 63.4, a + 13, 65) | s.rect(a + 9, 65, a + 10.6, 67.4) | s.rect(a + 12, 65, a + 13.4, 67), hexc('f0c860'), .7)
    s.lamps.append((204, 60, 44, hexc('ffe0a0'), .7)); tae(s, 104, 103, 8.0); han(s, 62, 103, 8.4); return s
def fourlines(s, a, y, m):
    r = rnd(2175); s.emis = np.where(m[..., None], 0, s.emis); s.fill(m, hexc('20444c'), lit=False)
    for i in range(4):
        yy = y + 5 + i * 9; [s.glowfill(s.rect(a + 5 + j * 6, yy, a + 5 + j * 6 + r.uniform(2, 5), yy + 2), hexc('f4fcf8'), r.uniform(.25, .9)) for j in range(9) if j != 3 + i]; s.fill(np.abs((s.X > a + 4 + (3 + i) * 6) & (s.X < a + 11 + (3 + i) * 6) & (np.abs(s.Y - yy - 1) < 3)) & ~((s.X > a + 5 + (3 + i) * 6) & (s.X < a + 10 + (3 + i) * 6) & (np.abs(s.Y - yy - 1) < 2)), hexc('ffd070'), lit=False)
@scene
def riv_lines():
    """관제실: 화면에 번진 네 줄, 줄 밑으로 튀어나온 작은 받침대 넷"""
    s = ctrl(2173, .60, show=fourlines); [(bar_(s, 160 + i * 18, 55, 172 + i * 18, 58, 'c8d4d4'), s.glowfill(s.rect(160 + i * 18, 58, 172 + i * 18, 59), hexc('ffd070'), .6)) for i in range(4)]; [chair(s, x, 100, 1.7, '6a7a80') for x in (176, 216)]; tae(s, 128, 103, 8.0); han(s, 268, 103, 8.4); return s
@scene
def riv_wallphone():
    """복도의 벽 전화: 벽 속으로 들어가는 줄, 수화기를 든 사람"""
    s = Scene('ru', 2191); s.t = dict(s.t, amb=.60); s.fill(ONE(), hexc('5e767a')); s.fill(s.rect(0, 0, W, 6), hexc('1e2a2c')); [s.fill(s.rect(x, 6, x + 1, 84), hexc('48605f')) for x in range(12, W, 48)]; s.fill(s.rect(0, 6, W, 84) & (s.noise(30, 9, 2, seed=2192) > .63), hexc('4e666a'), .7); s.fill(s.rect(0, 84, W, H), hexc('38484a')); s.fill(s.rect(0, 66, W, 68), hexc(LINE)); s.fill(s.rect(0, 69, W, 70), hexc('8a3a34'), .6)
    [(bar_(s, 0, y, W, y + 3, '3c5054'), bar_(s, 0, y, W, y + 1, '6a8084')) for y in (12, 19)]
    x, y = 226, 28; bar_(s, x - 13, y, x + 13, y + 30, '2a3234'); bar_(s, x - 11, y + 2, x + 11, y + 28, 'c8c4b0'); [bar_(s, x - 6 + (i % 3) * 5, y + 13 + (i // 3) * 3.6, x - 3 + (i % 3) * 5, y + 15.4 + (i // 3) * 3.6, '4a5456') for i in range(12)]; s.glowfill(s.disc(x + 7, y + 6, 1.4), hexc('ffd070'), 1.1); s.lamps.append((x + 4, y + 12, 80, hexc('ffe4a8'), .8)); s.fill(s.line([(x, y), (x, 22)], 2), hexc('1c2426'))
    r = [(x - 13 - q * 3, y + 20 + 3 * np.sin(q * 1.9) + q * .9) for q in range(11)]; s.fill(s.line(r, 1), hexc('20282a')); han(s, 178, 103, 9.0); bar_(s, 188, 28, 193, 42, '20282a'); redlamp(s, 60, 14, 1.0); redlamp(s, 350, 14, 1.0); return s
@scene
def riv_handprint():
    """꺾이는 벽: 한 뼘 작은 붉은 손자국과 꼬리표, 위로 가는 비상 사다리"""
    s = Scene('ru', 2201); s.t = dict(s.t, amb=.60); s.fill(ONE(), hexc('5e767a')); s.fill(s.poly([(268, 0), (W, 0), (W, H), (268, 86)]), hexc('46595d')); s.fill(s.poly([(0, 86), (268, 86), (W, H), (0, H)]), hexc('38484a')); s.fill(s.rect(0, 0, 268, 86) & (s.noise(30, 9, 2, seed=2202) > .62), hexc('4e666a'), .7); s.fill(s.rect(266, 0, 269, 87), hexc('38484c'))
    s.fill(s.rect(0, 66, 268, 68), hexc(LINE)); s.fill(s.line([(268, 67), (W, 78)], 2), hexc(LINE)); s.lamps.append((204, 36, 100, hexc('ffe8d8'), .8))
    x, y, c = 200, 44, hexc('b83028'); s.fill(ell(s, x, y, 7, 7.6), c); [s.fill(s.line([(x + a, y - 4), (x + b, y - e)], 3), c) for a, b, e in ((-5, -8, 14), (-2, -3, 18), (2, 2, 18.4), (5, 7, 16))]; s.fill(s.line([(x + 5, y + 2), (x + 13, y - 3)], 3), c); s.fill(s.rect(x - 3, y + 7, x - 2, y + 15) | s.rect(x + 2, y + 7, x + 3, y + 12), c, .7)
    bar_(s, 220, 36, 250, 54, PAP); s.fill(s.disc(223, 39, 1), hexc('4a5456')); [s.fill(s.rect(224, a, 224 + b, a + 1), hexc('5a5048')) for a, b in ((41, 22), (44, 18), (47, 23), (50, 14))]
    [bar_(s, a, 0, a + 3, 96, 'a8b4b4') for a in (318, 346)]; [bar_(s, 318, b, 349, b + 2.4, 'c4d0d0') for b in range(4, 96, 11)]; s.glowfill(s.rect(312, 0, 355, 3), hexc('dcecf0'), .6); s.lamps.append((334, 4, 90, hexc('cfe4ec'), .6)); redlamp(s, 70, 13, 1.1); han(s, 148, 103, 9.2); s.fill(s.line([(158, 62), (178, 46)], 5), hexc('23242e')); s.fill(s.disc(180, 44, 3), hexc('f0dccc')); return s
@scene
def riv_trucks():
    """메우는 밤: 줄지어 선 레미콘, 전망대로 내려간 고무관 넷, 길 건너에 앉은 사람들"""
    s = Scene('rn', 2211); s.sky(horizon=54, cloud_y=(8, 34)); s.skyline(50, 22, 2212, .5, 'b2', .12, wins=110); s.sea(50); bridge(s, 47, range(0, 170, 40)); [streak(s, x, 52, 6, 5) for x in (18, 60, 96, 140, 250, 300, 360)]
    s.fill(s.rect(0, 66, W, H), hexc('38444a')); s.fill(s.rect(0, 66, W, H) & (s.noise(16, 3, 2, seed=2213) > .56), hexc('424e54')); dome_(s, 204, 72, 1.15, '8a9694'); fence(s, 76, 0, 170, 12, 'a8b0a8'); fence(s, 76, 244, W, 12, 'a8b0a8'); s.lamps += [(204, 60, 120, hexc('fff0d0'), .8)]; s.glowfill(s.rect(197, 60, 211, 72), hexc('fff0c8'), .5)
    for i, a in enumerate((60, 132, 278, 350)): s.fill(s.line([(a, 88), (a + (204 - a) * .5, 82), (200 + i * 3, 70)], 3), hexc('4a5254')); s.fill(s.line([(a, 87), (a + (204 - a) * .5, 81), (200 + i * 3, 69)], 1), hexc('8a9696'))
    [mixer(s, x, y, k, d) for x, y, k, d in ((36, 90, 1.05, 1), (106, 90, 1.05, 1), (300, 90, 1.05, -1), (372, 90, 1.05, -1))]; [mixer(s, x, 78, .55, 1 if x < 200 else -1) for x in (10, 60, 112, 296, 346, 394)]
    [s.glowfill(s.disc(x, 62, 1.6), hexc('ffb040'), 1.0) for x in (36, 106, 300, 372)]; [s.lamps.append((x, 72, 60, hexc('ffb040'), .5)) for x in (106, 300)]
    for i, x in enumerate((8, 26, 44, 330, 350, 370, 392)): wfold(s, x, 102, 1.2); fig(s, x, 105, 4.0, hair=KR[i % 3], coat=('7a5a4a', '4a5a7a', '8a8a7a', '6a4a5a')[i % 4], legs='2a2e36')
    k = 7.4; X = 258; fig(s, X, 102, k, **YUNS); s.fill(s.rect(X - 1.7 * k, 102 - 5.4 * k, X + 1.7 * k, 102 - 4.9 * k), hexc('f4f8f0')); [bar_(s, X + a, 102 - 6 * k, X + a + 4, 102 - 4.4 * k, '1c2022') for a in (-9, 5)]; s.fill(s.rect(X - 1.5 * k, 102 - 10.2 * k, X + 1.5 * k, 102 - 9.0 * k), hexc('f0f0e8')); tae(s, 152, 103, 7.4); han(s, 124, 103, 7.8); return s
def tenth(s, a, y, m):
    s.glowfill(m, hexc('3a4c50'), .5); s.glowfill(m & (s.Y > y + 22), hexc('5a3434'), .55); s.glowfill(s.disc(a + 62, y + 6, 2), hexc(RED), 1.0); s.fill(m & (np.abs(s.Y - y - 22) < .7), hexc('b8c8c8'), lit=False)
    x = a + 36; s.glowfill(s.disc(x, y + 11, 5), hexc('ffffff'), .7); s.fill(s.poly([(x - 5, y + 15), (x + 5, y + 15), (x + 7, y + 30), (x - 7, y + 30)]) & m, hexc('d8e0e4'), lit=False); s.fill(s.disc(x + 14, y + 20, 4.4), hexc('2c4a3a'), lit=False); s.fill(s.poly([(x + 8, y + 23), (x + 30, y + 21), (x + 31, y + 28), (x + 8, y + 30)]) & m, hexc('5a7a8a'), lit=False)
    s.fill(s.rect(x + 13, y + 22, x + 22, y + 27), hexc('8a5a38'), lit=False); [s.glowfill(s.line([(x + 4, y + 17), (x + 9 + i * 3, y + 23)], 1), hexc('ffffff'), .8) for i in range(3)]
    num(s, '041144', a + 4, y + 32, 1, 'f4f8f4')
@scene
def riv_tenth():
    """마지막 10초: 붉은 물 속에서 한 아이가 다른 아이를 끌어 올리는 화면, 그 앞의 두 사람"""
    s = ctrl(2221, .46, show=tenth); s.lamps.append((192, 36, 150, hexc('ffb0a0'), .35)); k = 8.0; [chair(s, x, 102, 1.8, '4a5a60') for x in (170, 218)]; tae(s, 124, 104, k); han(s, 266, 104, k * 1.05); return s
@scene
def riv_crack():
    """복도 끝의 갈라진 벽: 튀는 고무관, 계단으로 쏟아지는 회색 물, 틈에서 새는 붉은 빛"""
    s = corridor(2231, .56, x0=132, x1=278, y0=14, y1=76); s.fill(s.rect(132, 14, 278, 76), hexc('566a6e')); s.fill(s.rect(132, 14, 278, 76) & (s.noise(18, 7, 2, seed=2232) > .6), hexc('46585c'))
    C = s.poly([(202, 14), (209, 26), (203, 38), (214, 50), (206, 62), (212, 76), (200, 76), (196, 60), (204, 50), (194, 38), (200, 26), (197, 14)]); s.glowfill(C, hexc('ff6a50'), .95); s.glowfill(s.line([(203, 14), (205, 28), (199, 38), (209, 50), (201, 62), (206, 76)], 2), hexc('fff0dc'), .9); s.lamps += [(205, 46, 170, hexc('ff6a50'), .9)]
    [s.fill(s.line(L, 1), hexc('1c2628')) for L in ([(205, 28), (234, 20), (256, 30)], [(196, 40), (168, 34), (146, 44)], [(212, 52), (240, 58), (270, 52)], [(198, 62), (176, 70)])]
    r = rnd(2233); [s.fill(s.poly([(x, y), (x + 6, y - 2), (x + 7, y + 4), (x + 1, y + 5)]), hexc('7a8e92')) for x, y in zip(r.uniform(160, 252, 14), r.uniform(66, 96, 14))]
    s.fill(s.line([(20, 0), (44, 30), (30, 54), (66, 74), (84, 66)], 8), hexc('2c3436')); s.fill(s.line([(18, 0), (42, 29), (28, 53), (64, 72)], 2), hexc('6a7678')); q = rnd(2234)
    for i in range(46): t = q.uniform(0, 1); x1 = 84 + t * 66; s.fill(s.line([(84 + q.uniform(-3, 3), 64 + q.uniform(-3, 3)), (84 + (x1 - 84) * .55, 66 + q.uniform(0, 5)), (x1, 102)], 2 if i % 3 else 3), hexc(('8a9490', 'a4aeaa', '6e7a78', 'c4ccc8')[i % 4]), .85)
    s.fill(s.rect(0, 92, W, H) & (s.noise(20, 3, 2, seed=2235) > .42), hexc('7c8886'), .75); [s.fill(ell(s, x, y, 5, 2.4), hexc('c4ccc8'), .8) for x, y in ((96, 97), (118, 95), (138, 98), (152, 96))]
    tae(s, 176, 103, 8.0); han(s, 246, 104, 8.6); return s
def eyesin(s, spots, c=RED):
    for x, y, k in spots: s.glowfill(ell(s, x, y, 2.4 * k, 1.5 * k), hexc(c), 1.1); s.glowfill(ell(s, x, y, 1.1 * k, .7 * k), hexc('ffe8c0'), 1.0)
@scene
def riv_flood():
    """물에 잠긴 복도: 붉은 눈이 등불처럼 켜진 긴 그림자, 떠다니는 재와 구두"""
    s = corridor(2241, .48, wl=72, x0=150, x1=262, y0=18, y1=70); s.fill(s.rect(150, 18, 262, 70), hexc('10181a'), lit=False)
    def eel(pts, w0, w1, eye=1.0, step=2):
        n = len(pts)
        for i in range(n): w = w0 + (w1 - w0) * i / n; x, y = pts[i]; s.fill(ell(s, x, y, w * .62, w * .5), hexc('1a2826'), lit=False); s.fill(ell(s, x, y - w * .26, w * .6, w * .16), hexc('40605c'), lit=False)
        eyesin(s, [(pts[i][0], pts[i][1] + 1, eye * (1 - .5 * i / n)) for i in range(4, n - 3, step * 2)])
    T = np.linspace(0, 1, 60); eel([(262 + 130 * t, 52 - 30 * np.sin(t * 4.6)) for t in T], 15, 6, .8); eel([(214 + 176 * t, 44 + 26 * np.sin(t * 7.4 + .3) + 12 * t) for t in T], 22, 8, 1.15)
    hx, hy = 206, 46; s.fill(ell(s, hx, hy, 20, 14), hexc('1a2826'), lit=False); s.fill(ell(s, hx + 2, hy - 8, 16, 4), hexc('40605c'), lit=False); s.glowfill(s.poly([(hx - 22, hy - 4), (hx + 2, hy + 1), (hx - 18, hy + 12), (hx - 24, hy + 5)]), hexc('8a1c18'), .5)
    [s.fill(s.poly([(hx - 20 + i * 4.4, hy - 4 + i), (hx - 17 + i * 4.4, hy - 3.4 + i), (hx - 18.6 + i * 4.4, hy + 1 + i)]), hexc('e8e0c8'), lit=False) for i in range(5)]; [s.fill(s.poly([(hx - 18 + i * 4.4, hy + 11 - i * 2), (hx - 15 + i * 4.4, hy + 10 - i * 2), (hx - 16.6 + i * 4.4, hy + 6 - i * 1.6)]), hexc('e8e0c8'), lit=False) for i in range(4)]; eyesin(s, [(hx - 4, hy - 6, 1.9)])
    s.lamps += [(205, 44, 180, hexc('ff5a40'), .75), (120, 50, 80, hexc('ff5a40'), .5)]; flood_(s, 73, 2243); [shoes_(s, x, y, .9) for x, y in ((24, 84), (330, 92))]; [redlamp(s, x, y, .8) for x, y in ((104, 12), (306, 12))]
    tae(s, 128, 106, 8.0); han(s, 74, 107, 8.6); s.fill(s.rect(40, 92, 160, H), hexc('1c3236'), .72, lit=False); s.glowfill(s.line([(82, 70), (102, 76), (121, 72)], 1), hexc('fff4dc'), .9); return s
@scene
def riv_tied():
    """물이 빠진 자리에 홀로 선 문: 이름표 목걸이 둘로 묶은 손잡이, 가지런한 신발 두 켤레"""
    s = Scene('ru', 2251); s.t = dict(s.t, amb=.56, ambc=(.98, 1.0, 1.02)); s.fill(ONE(), hexc('24363a')); s.fill(s.noise(90, 26, 3, seed=2252) > .56, hexc('2c4246'), .8); s.fill(s.rect(0, 74, W, H), hexc('3c5256')); r = rnd(2253); [s.fill(s.rect(x, y, x + a, y + 1), hexc('6a8488'), .7) for x, y, a in zip(r.uniform(0, W, 50), r.uniform(76, H, 50), r.uniform(8, 34, 50))]
    s.rgb += (np.clip(1 - np.hypot((s.X - 205) / 110, (s.Y - 48) / 60), 0, 1) ** 1.6)[..., None] * hexc('a8d0d8') * .34; bar_(s, 172, 8, 238, 84, '8a7a5c'); bar_(s, 177, 12, 233, 84, '6a5438'); [bar_(s, a, b, a + 22, b + 28, '5a462e') for a in (181, 207) for b in (18, 52)]; s.glowfill(s.rect(177, 83, 233, 85), hexc('d8f0f4'), .9); [s.glowfill(s.rect(a, 12, a + 1, 84), hexc('d8f0f4'), .7) for a in (176, 233)]; s.lamps += [(205, 80, 130, hexc('d0ecf0'), .8), (205, 40, 90, hexc('fff0d8'), .5)]
    s.fill(s.disc(224, 50, 3.4), hexc('d8b060')); [s.fill(np.abs(np.hypot((s.X - 224) / 1.4, s.Y - 50 - i * 2.2) - 4) < 1, hexc('4a8ab0')) for i in range(3)]; tagneck(s, 218, 60, 1.0); tagneck(s, 230, 62, 1.0, 'f4f0e0')
    shoes_(s, 190, 95, 1.5, '2a2220'); shoes_(s, 212, 95, 1.3, '7a4a34'); s.fill(ell(s, 205, 96, 34, 2), hexc('1c2c30'), .3); tae(s, 126, 103, 8.0); han(s, 288, 103, 8.6); return s
@scene
def riv_dawn():
    """새벽의 둔치: 멎은 트럭의 줄, 넘어진 의자를 세우는 사람과 귤만 한 불, 확성기를 무릎에 둔 사람"""
    s = Scene('re', 2261); s.t = dict(s.t, sky=[(0, '3a5070'), (34, '7a90a4'), (62, 'd8b8a0'), (90, 'f8dcb0')], glow=(92, 54, 'ffe0b0', .45), ambc=(.98, .98, .98), stars=2, cloud=('6a7c90', 'f0ccb0')); s.sky(horizon=52, cloud_y=(8, 30)); s.skyline(48, 20, 2262, .6, 'b2', .1, wins=16); s.sea(48); streak(s, 92, 50, 22, 9, 'ffe8c0', .8); bridge(s, 44, range(120, W, 40), '5a6670', lit_=False); fog(s, 50, 8, .4, 2263)
    s.fill(s.rect(0, 62, W, H), hexc('7a8474')); s.fill(s.rect(0, 62, W, H) & (s.noise(12, 3, 2, seed=2264) > .55), hexc('6a7666')); s.fill(s.poly([(0, 78), (W, 72), (W, 80), (0, 88)]), hexc('a09c90')); [mixer(s, x, 72, .62, -1) for x in (206, 250, 294, 338, 382)]; dome_(s, 150, 66, .62, 'b0b8b4')
    for i, (x, y, d) in enumerate(((26, 92, 1), (52, 90, 1), (78, 92, 1), (104, 90, 1), (130, 94, 0), (166, 90, 0), (196, 96, 0), (226, 91, 0), (252, 98, 0), (180, 100, 0))): wfold(s, x, y, 1.3, down=not d)
    hs(s, 118, 100, 7.0); s.glowfill(s.disc(118, 63, 3.4), hexc('ffb840'), 1.1); s.lamps.append((118, 64, 80, hexc('ffc060'), .9)); wfold(s, 308, 102, 1.8); fig(s, 308, 107, 6.6, hair='a8a8b0', coat='e4e8ec', legs='1e2030'); s.fill(s.poly([(296, 76), (308, 80), (308, 86), (296, 92)]), hexc('d8d4c4')); s.fill(s.rect(307, 80, 313, 86), hexc('b83c30'))
    tae(s, 352, 103, 7.4); han(s, 380, 103, 7.8); fig(s, 40, 82, 4.6, **YUNS); return s

# ================================================================ 끝난 뒤
@scene
def riv_hearing():
    """청문회장: 증인석의 남색 양복과 식은 차, 문 앞 우산꽂이의 낚싯대 열두 자루와 구두 한 짝"""
    s = Scene('rd', 2271); s.t = dict(s.t, amb=.80, ambc=(1.04, .99, .92)); s.fill(ONE(), hexc('b89a74')); [s.fill(s.rect(x, 0, x + 1, 74), hexc('a0845f')) for x in range(6, W, 18)]; bar_(s, 0, 0, W, 6, '5c4030'); bar_(s, 96, 8, 314, 40, '7a5a40'); s.fill(s.disc(205, 22, 11), hexc('d8b050')); s.fill(s.disc(205, 22, 8), hexc('7a5a40')); s.fill(ell(s, 205, 22, 5, 5), hexc('d8b050')); [s.lamps.append((x, 4, 110, hexc('fff0d0'), .5)) for x in (60, 205, 350)]
    bar_(s, 70, 36, 340, 40, '9a7654'); bar_(s, 70, 40, 340, 56, '6a4a34')
    for i, x in enumerate(range(88, 340, 30)): fig(s, x, 46, 3.4, hair=('8a8488', '1c1a20', '3a2a22')[i % 3], coat=('2c3040', '4a3a40', '34343c')[i % 3]); bar_(s, x - 6, 38, x + 6, 41, 'f0ece0')
    bar_(s, 70, 41, 340, 56, '7a563c'); s.fill(s.rect(0, 66, W, H), hexc('6e5442')); s.fill(s.rect(0, 66, W, H) & ((s.X.astype(int) + 3 * s.Y.astype(int)) % 37 == 0), hexc('5e4636'))
    hanj(s, 205, 92, 6.4); bar_(s, 160, 74, 250, 79, '9a7250'); bar_(s, 164, 79, 246, 97, '6e4c34'); tcup(s, 232, 74, 1.1); s.fill(s.line([(196, 74), (198, 66)], 1), hexc('1c1c20')); s.fill(s.disc(198, 65, 1.6), hexc('1c1c20')); s.lamps.append((205, 60, 90, hexc('fff4dc'), .6))
    for i, x in enumerate(range(12, 146, 19)): fig(s, x, 112, 5.4, hair=KR[i % 3], coat=('5a6a7a', '7a5a4a', '6a7a5a', '4a4a5a')[i % 4])
    for i, x in enumerate(range(268, 340, 19)): fig(s, x, 112, 5.4, hair=KR[(i + 1) % 3], coat=('7a5a4a', '4a4a5a', '6a6a7a')[i % 3])
    bar_(s, 352, 72, 392, 96, '3a4a50'); r = rnd(2272); [s.fill(s.line([(356 + i * 3, 74), (350 + i * 4.2 + r.uniform(-3, 3), 8 + r.uniform(0, 12))], 1), hexc(('8a5a38', 'b88a58', '4a5a5a')[i % 3])) for i in range(12)]; shoes_(s, 399, 98, .01); s.fill(ell(s, 401, 95, 5, 2.6) | s.rect(398, 88, 402, 95), hexc('2a2220')); return s
@scene
def riv_fourth():
    """비워 가는 국장실: 상자 하나, 화분과 돋보기, 책상에 편 장부의 빈칸"""
    s = Scene('re', 2281); s.sky(horizon=58, cloud_y=(8, 36)); s.skyline(58, 28, 2282, .5, 'b2', .1, wins=30); w = s.rect(120, 6, 300, 60); s.fill(~w, hexc('a8927a')); [bar_(s, x, 6, x + 3, 60, 'cbb899') for x in (120, 178, 238, 297)]; bar_(s, 116, 3, 304, 7, 'cbb899'); bar_(s, 114, 60, 306, 65, 'cbb899'); s.lamps += [(260, 44, 190, hexc('ffd09a'), .6)]
    for x in (8, 60, 316, 368): bar_(s, x, 14, x + 36, 74, '97826a'); bar_(s, x + 2, 16, x + 34, 72, 'b09a80')
    s.fill(s.rect(0, 78, W, H), hexc('6a4e3c')); s.fill(s.poly([(150, 78), (290, 78), (340, H), (120, H)]), hexc('ffcf96'), .16)
    bar_(s, 96, 70, 262, 75, '8a6040'); bar_(s, 100, 75, 258, 96, '64422e'); s.fill(s.poly([(136, 58), (222, 58), (230, 70), (128, 70)]), hexc(PAP)); s.fill(s.line([(179, 58), (179, 70)], 1), hexc('b8ac94')); [s.fill(s.rect(138 - (y - 58) * .6, y, 172, y + 1), hexc('5a5048')) for y in (61, 64, 67)]; s.glowfill(s.rect(186, 61, 220, 68), hexc('fff8e0'), .35); s.fill(s.rect(186, 61, 220, 68) & ~s.rect(187, 62, 219, 67), hexc('b8342c'))
    boxm(s, 288, 98, 42, 24, 'c89a64', tag=False); s.fill(s.rect(290, 70, 328, 75), hexc('2a1c14')); s.fill(ell(s, 300, 68, 6, 5), hexc('5a8a4a')); s.fill(ell(s, 306, 62, 4, 6), hexc('6a9a54')); bar_(s, 296, 71, 306, 76, 'b8603c'); s.fill(np.abs(np.hypot(s.X - 319, s.Y - 68) - 4.4) < 1.2, hexc('d8b050')); s.fill(s.line([(322, 71), (326, 76)], 2), hexc('5a3a26')); [tcup(s, 312, 76, 1.2)]
    hanj(s, 262, 101, 7.4); tae(s, 82, 102, 7.4); return s
@scene
def riv_seven():
    """맑은 저녁의 다락: 창턱에 편 종이 뭉치, 그 위에 앉으려는 고양이"""
    s = Scene('re', 2291); s.t = dict(s.t, amb=.76); s.fill(ONE(), hexc('6e5a48')); s.fill(s.poly([(0, 60), (150, 0), (0, 0)]), hexc('4a3a30')); [s.fill(s.rect(x, 0, x + 2, 78), hexc('5a4838')) for x in (188, 380)]; bar_(s, 0, 0, W, 4, '3a2c24')
    w = s.rect(206, 8, 346, 60); t = np.clip((s.Y - 8) / 52, 0, 1)[..., None]; s.rgb = np.where(w[..., None], hexc('6a6a8a') * (1 - t) + hexc('f4b478') * t, s.rgb); s.emis = np.where(w[..., None], .30, s.emis); [s.fill(w & s.poly([(x, 60), (x + 8, y), (x + 30, y - 3), (x + 40, 60)]), hexc('4a4454'), lit=False) for x, y in ((206, 48), (240, 44), (276, 50), (308, 46))]; s.lamps.append((276, 40, 170, hexc('ffc890'), .7))
    [bar_(s, *a, '4a3426') for a in ((202, 5, 350, 8), (202, 60, 350, 66), (202, 5, 206, 66), (346, 5, 350, 66), (275, 8, 278, 60))]; bar_(s, 194, 64, 358, 69, '7a583c')
    s.fill(s.poly([(222, 58), (268, 57), (272, 65), (218, 65)]), hexc(PAP)); [s.fill(s.rect(224, y, 224 + a, y + .9), hexc('5a5048')) for y, a in ((59.4, 40), (61.4, 34), (63.4, 42))]; s.fill(s.poly([(276, 58), (304, 57), (308, 65), (274, 65)]), hexc('fdf8ec')); s.glowfill(s.rect(278, 62, 304, 63.4), hexc('ffe8a0'), .5); s.fill(s.rect(278, 60, 298, 60.9), hexc('5a5048')); cat(s, 324, 64, 1.8, '34323a', -1)
    s.fill(s.rect(0, 78, W, H), hexc('604632')); [s.fill(s.rect(0, y, W, y + 1), hexc('4a3426')) for y in (84, 91, 98)]; bar_(s, 60, 70, 160, 84, '8a94a0'); bar_(s, 60, 66, 90, 73, 'e8e4dc'); han(s, 184, 103, 8.6); s.fill(s.line([(194, 66), (216, 61)], 4), hexc('23242e')); return s
def taeroom(theme, seed, amb=.80):
    s = Scene(theme, seed); s.t = dict(s.t, amb=amb); s.fill(ONE(), hexc('c0a684')); s.fill(s.rect(0, 0, W, 4), hexc('8a7258')); s.fill(s.rect(0, 80, W, H), hexc('9a7250')); [s.fill(s.rect(0, y, W, y + 1), hexc('84603f')) for y in (86, 94)]
    w = s.rect(20, 12, 92, 52); s.fill(w, hexc('18243a'), lit=False); r = rnd(seed); [s.glowfill(s.rect(x, y, x + 2, y + 2), hexc('ffd488'), .9) for x, y in zip(r.uniform(22, 88, 20), r.uniform(30, 50, 20))]; [bar_(s, *a, 'e8dcc4') for a in ((17, 9, 95, 12), (17, 52, 95, 56), (17, 9, 20, 56), (92, 9, 95, 56), (55, 12, 57, 52))]
    bar_(s, 336, 14, 384, 84, 'e4e8e8'); s.fill(s.rect(336, 40, 384, 41.4), hexc('a8b0b0')); bar_(s, 340, 24, 342, 36, '8a9494'); bar_(s, 340, 46, 342, 62, '8a9494'); [bar_(s, x, y, x + 9, y + 7, c) for x, y, c in ((350, 18, 'f8e070'), (364, 22, 'f0b0a0'), (354, 30, 'a8d0e0'))]
    return s
@scene
def riv_table():
    """자취방의 저녁 식탁: 받침 위의 파란 뚜껑 냄비, 밥 네 그릇, 빈 자리 앞의 이름표 목걸이 둘"""
    s = taeroom('re', 2301, .82); bulb(s, 205, 20, 190, .95, 'ffd89a'); X = 205; bar_(s, 122, 66, 288, 71, 'a87848'); [bar_(s, x, 71, x + 4, 98, '7a5432') for x in (128, 278)]
    [chair(s, x, 100, 1.8, 'b08a58') for x in (104, 306)]; tae(s, 98, 106, 7.6); han(s, 316, 106, 8.0); bar_(s, 122, 66, 288, 71, 'a87848')
    s.fill(np.abs(ell(s, X, 66, 21, 3)), hexc('4a5458')); [s.fill(s.rect(X + a, 65, X + a + 1.4, 67), hexc('98a8ac')) for a in range(-18, 20, 5)]; s.fill(s.rect(X - 17, 50, X + 17, 64) | ell(s, X, 63, 17, 3), hexc('4a7ac0')); s.fill(s.rect(X - 22, 53, X - 16, 56) | s.rect(X + 16, 53, X + 22, 56), hexc('34589a')); s.fill(ell(s, X, 50, 17, 3), hexc('a8602c')); s.fill(s.poly([(X + 22, 64), (X + 28, 44), (X + 32, 45), (X + 27, 65)]), hexc('5a8ad0')); steam_(s, X - 4, 48, 6, .5)
    for x in (142, 172, 240, 268): s.fill(ell(s, x, 62, 7, 4), hexc('fbfaf4')); s.fill(ell(s, x, 59.4, 6, 2.6), hexc('ffffff')); wisp(s, x, 56, 7, .35)
    for x, c in ((172, 'e8ecea'), (240, 'f4f0e0')): s.fill(s.line([(x - 9, 70), (x - 5, 66), (x + 3, 70)], 1), hexc('4a8ab0')); bar_(s, x - 8, 70, x - 1, 80, c); s.fill(s.rect(x - 6.4, 71.6, x - 3.6, 75), hexc('9a8a7a')); s.fill(s.rect(x - 6.6, 77, x - 2.4, 78), hexc('4a5458'))
    s.lamps.append((X, 58, 110, hexc('ffe0b0'), .55)); return s
@scene
def riv_same():
    """밤의 자취방: 식탁에 맞춰 놓은 두 뭉치의 종이, 소리를 줄인 텔레비전 속 두 나라의 탑"""
    s = taeroom('rn', 2311, .56); bulb(s, 128, 24, 150, .7, 'ffd89a'); a, y = 222, 16; bar_(s, a - 4, y - 4, a + 92, y + 48, '20262a'); m = s.rect(a, y, a + 88, y + 44); s.glowfill(m, hexc('4a6a9a'), .6); s.lamps.append((a + 44, y + 22, 170, hexc('a8c8f0'), .65))
    s.fill(s.rect(a + 43, y, a + 45, y + 34), hexc('20262a'), lit=False); [s.glowfill(m & s.poly([(x - 4, y + 34), (x - 3, y + 2), (x + 3, y + 2), (x + 4, y + 34)]), hexc('f0f4ff'), .8) for x in (a + 22, a + 66)]; [s.fill(m & s.rect(a + i * 7, y + 26 + (i * 5) % 7, a + i * 7 + 6, y + 34), hexc('24344e'), lit=False) for i in range(13)]; bar_(s, a, y + 34, a + 88, y + 44, 'b8342c', lit=False); s.fill(s.rect(a + 5, y + 37, a + 74, y + 41), hexc('ffffff'), lit=False)
    bar_(s, 214, 64, 322, 80, '6a4c36'); bar_(s, 60, 72, 200, 77, 'a87848'); [bar_(s, x, 77, x + 4, 100, '7a5432') for x in (66, 190)]; s.fill(s.poly([(86, 64), (126, 64), (126, 72), (82, 72)]), hexc(PAP)); s.fill(s.poly([(128, 64), (168, 64), (172, 72), (128, 72)]), hexc('fbf6e8')); [s.fill(s.rect(x, q, x + 30, q + 1), hexc('5a5048')) for x in (90, 134) for q in (66, 68, 70)]
    tae(s, 58, 106, 7.6); han(s, 204, 106, 8.0); return s
# ================================================================ 허브의 하늘
def riverpark(theme, seed, wins=0, night=False):
    s = Scene(theme, seed); s.sky(horizon=54, cloud_y=(8, 34)); s.skyline(52, 22, seed + 1, .55, 'b2', .12, wins=wins); s.sea(52); bridge(s, 47, range(230, W, 42), '5a6a72' if not night else '2c3a44', lit_=night)
    s.fill(s.poly([(0, 64), (170, 60), (W, 66), (W, H), (0, H)]), hexc('8a9268' if not night else '3c4a40')); s.fill(s.poly([(0, 64), (170, 60), (W, 66), (W, H), (0, H)]) & (s.noise(14, 3, 2, seed=seed + 2) > .56), hexc('9ca074' if not night else '465448')); s.fill(s.poly([(0, 84), (W, 76), (W, 86), (0, 96)]), hexc('b0aa9c' if not night else '4e565a'))
    r = rnd(seed + 3)
    for x in np.arange(8, 200, 5.2): h = r.uniform(14, 26); s.fill(s.line([(x, 78), (x + 3, 78 - h)], 1), hexc('b8a070' if not night else '6a6a5a')); s.fill(ell(s, x + 5, 78 - h, 4.4, 1.8), hexc('f0e4cc' if not night else '9aa09a'))
    for x, h in ((352, 40), (392, 34)): bar_(s, x - 2, 82 - h, x + 2, 82, '5a4434'); [s.fill(ell(s, x + a, 82 - h + b, c, c * .62), hexc(k)) for a, b, c, k in ((-8, 2, 13, 'c0602c' if not night else '4a3a34'), (8, 0, 13, 'd88a34' if not night else '5a4838'), (0, -7, 12, 'c8762c' if not night else '54423a'))]
    dome_(s, 262, 74, .95, 'c8ccc4' if not night else '7c8886'); fence(s, 78, 214, 246, 9, 'd8dcd4' if not night else '8a9290'); fence(s, 78, 280, 326, 9, 'd8dcd4' if not night else '8a9290'); return s
@scene
def riv_park():
    """시월 낮의 강변: 억새, 닫힌 전망대와 가림막, 자전거"""
    s = riverpark('rd', 2321); [mixer(s, x, 78, .5, -1) for x in (338, 366)]
    for x, c in ((70, 'c8402c'), (150, '4a7ab0')): [s.fill(np.abs(np.hypot(s.X - x - a, s.Y - 88) - 4.4) < .9, hexc('22262a')) for a in (-7, 7)]; s.fill(s.line([(x - 7, 88), (x - 1, 81), (x + 6, 81), (x + 7, 88)], 1) | s.line([(x - 1, 81), (x + 1, 88), (x + 6, 81)], 1), hexc(c)); fig(s, x, 87, 2.8, hair=KR[x % 3], coat=c)
    return s
@scene
def riv_parkeve():
    """저녁의 강변: 커피색 노을, 억새 사이로 켜지는 가로등"""
    s = riverpark('re', 2331, 70); [mixer(s, x, 78, .5, -1) for x in (338, 366)]; [s.lamp(x, 84, 40, .9) for x in (40, 128, 306)]; streak(s, 300, 54, 14, 7, 'ffd8a0', .7); return s
@scene
def riv_parknight():
    """밤의 강변: 꺼진 전망대, 비상등을 켠 트럭 줄, 다리의 불"""
    s = riverpark('rn', 2341, 120, True); [mixer(s, x, 78, .5, -1) for x in (324, 350, 376)]; [(s.glowfill(s.disc(x, 66, 1.4), hexc('ffb040'), 1.0), s.lamps.append((x, 68, 46, hexc('ffb040'), .5))) for x in (324, 350, 376)]; [s.lamp(x, 86, 44, .9) for x in (40, 128, 210)]; [streak(s, x, 54, 5, 5) for x in (60, 150, 240, 300)]; return s
# ================================================================ 일상의 장소
@scene
def riv_glass():
    """50년 된 안경점: 벽 한 면의 안경다리, 확대경을 쓴 주인, 동그란 거울"""
    s = Scene('rd', 2351); s.t = dict(s.t, amb=.84, ambc=(1.03, .99, .93)); s.fill(ONE(), hexc('b4c4b4')); bar_(s, 0, 0, W, 4, '6a5a44'); bar_(s, 130, 8, W - 10, 66, '8a6a48')
    r = rnd(2352)
    for j in range(5):
        bar_(s, 134, 18 + j * 11, W - 14, 19.4 + j * 11, '6a4e34')
        for i in range(13): x = 142 + i * 19.6; y = 14 + j * 11; c = hexc(('1c1c20', '6a4a2a', '8a2a2a', '3a5a7a', 'c8a050', '4a4a50')[int(r.integers(6))]); [s.fill(np.abs(np.hypot((s.X - x - a) / 1.15, s.Y - y) - 2.8) < .9, c) for a in (0, 8)]; s.fill(s.rect(x + 2.6, y - .6, x + 5.6, y + .6), c)
    bar_(s, 14, 12, 104, 74, '6a5a44'); m = s.rect(18, 16, 100, 72); t = np.clip((s.Y - 16) / 56, 0, 1)[..., None]; s.rgb = np.where(m[..., None], hexc('a8d0e4') * (1 - t) + hexc('f4ead8') * t, s.rgb); s.emis = np.where(m[..., None], .12, s.emis); s.fill(m & (s.Y > 50), hexc('c0b8a8'), lit=False); [s.fill(np.abs(np.hypot((s.X - 46 - a) / 1.2, s.Y - 34) - 9) < 1.8, hexc('b8342c')) for a in (0, 27)]; s.fill(s.rect(56, 33, 63, 35), hexc('b8342c')); s.lamps.append((60, 40, 170, hexc('fff4dc'), .5))
    s.fill(s.rect(0, 82, W, H), hexc('8a7258')); fig(s, 268, 90, 7.4, hair='d8d8d4', coat='5a7a6a'); s.fill(np.abs(np.hypot(s.X - 266, s.Y - 31) - 3) < 1, hexc('d8b050')); bar_(s, 150, 68, 390, 74, 'c8a878'); bar_(s, 154, 74, 386, H, '9a7c56'); s.fill(s.rect(166, 78, 374, 94), hexc('c4dce0'), .5); [s.fill(np.abs(np.hypot((s.X - x - a) / 1.2, s.Y - 88) - 3) < .9, hexc('2a2a2e')) for x in range(176, 370, 26) for a in (0, 9)]
    s.fill(np.abs(np.hypot(s.X - 200, s.Y - 56) - 8) < 1.6, hexc('d8b050')); s.fill(s.disc(200, 56, 6.6), hexc('dcecf0')); bar_(s, 199, 64, 201, 68, 'd8b050'); lamp_(s, 330, 54, 80, .7); bar_(s, 329, 56, 331, 68, '4a4a40'); tae(s, 124, 103, 7.4); return s
@scene
def riv_clinic():
    """진료실: 양산만 그려진 간판, 유리 약장, 긴 의자와 하얀 가운"""
    s = Scene('rd', 2361); s.t = dict(s.t, amb=.84, ambc=(.98, .99, 1.02)); s.fill(ONE(), hexc('dcdce0')); s.fill(s.rect(0, 56, W, 82), hexc('a8b0b8')); bar_(s, 0, 54, W, 57, '7a8490'); bar_(s, 0, 0, W, 4, 'b8bcc4'); s.fill(s.rect(0, 82, W, H), hexc('c4c4c0')); s.fill(s.rect(0, 82, W, H) & ((s.X.astype(int) // 14 + s.Y.astype(int) // 5) % 2 == 0), hexc('5a6068'), .55)
    bar_(s, 230, 10, 330, 78, '6a5040'); r = rnd(2362)
    for j in range(3):
        s.fill(s.rect(234, 14 + j * 21, 326, 31 + j * 21), hexc('e8eef0'), .8); bar_(s, 234, 31 + j * 21, 326, 33 + j * 21, '8a6a50')
        for i in range(11): x = 238 + i * 8; h = r.uniform(7, 14); bar_(s, x, 31 + j * 21 - h, x + 5.4, 31 + j * 21, ('4a2a3a', '8a5a38', '3a6a5a', 'd8c8a0', '5a5a8a', '2a2a30')[int(r.integers(6))]); s.fill(s.rect(x + 1, 31 + j * 21 - h * .6, x + 4.4, 31 + j * 21 - h * .3), hexc('f4f0e4'))
    s.fill(s.rect(281, 14, 283, 76), hexc('6a5040')); bar_(s, 36, 10, 92, 40, 'f8f8f4'); s.fill(s.rect(36, 10, 92, 40) & ~s.rect(37.4, 11.4, 90.6, 38.6), hexc('2a2a30')); para(s, 64, 26, 13)
    bar_(s, 24, 66, 150, 72, '6a3a40'); s.fill(s.poly([(24, 66), (24, 52), (34, 50), (44, 66)]), hexc('6a3a40')); [bar_(s, x, 72, x + 4, 86, '4a3426') for x in (30, 140)]; lamp_(s, 180, 34, 80, .22, 'fff0d8', False); bar_(s, 179, 36, 181, 82, '4a4a50'); s.fill(s.poly([(172, 36), (188, 36), (184, 26), (176, 26)]), hexc('f0e4c8')); eri(s, 206, 101, 8.0, 'none'); han(s, 358, 103, 8.0); return s
@scene
def riv_paper():
    """종이 복원실: 줄에 널린 젖은 종이, 탄 조각을 맞추는 긴 탁자"""
    s = Scene('rd', 2371); s.t = dict(s.t, amb=.82, ambc=(1.02, 1.0, .95)); s.fill(ONE(), hexc('d0c4ac')); bar_(s, 0, 0, W, 4, '7a6248'); s.fill(s.rect(0, 80, W, H), hexc('9a8060')); r = rnd(2372)
    for j, y in enumerate((12, 34)):
        s.fill(s.line([(0, y), (205, y + 3), (W, y)], 1), hexc('5a4a3a'))
        for i in range(12): x = 10 + i * 34 + j * 14; w = r.uniform(16, 24); h = r.uniform(13, 18); q = y + 3 * (1 - abs(x - 205) / 205); P = s.poly([(x, q), (x + w, q), (x + w + r.uniform(-1, 1), q + h), (x + r.uniform(-1, 1), q + h)]); s.fill(P, hexc(('f4ecd8', 'e8dcc0', 'dcc8a0')[int(r.integers(3))])); [s.fill(P & s.rect(x + 3, q + 3 + z * 3, x + w * r.uniform(.5, .9), q + 4 + z * 3), hexc('6a5c4c'), .7) for z in range(4)]; i % 4 == j and s.fill(P & (np.hypot(s.X - x - w, s.Y - q - h) < 9), hexc('3a2a20')); bar_(s, x + w * .5 - 1, q - 1, x + w * .5 + 1, q + 2.4, 'c89a5c')
    fig(s, 176, 92, 7.0, hair='2a2622', coat='8a9a8a'); bar_(s, 170, 37, 182, 41, 'f4f4f4'); bar_(s, 60, 72, 350, 78, 'b08a5c'); bar_(s, 66, 78, 344, 94, '7a5a3c'); s.fill(s.rect(110, 68, 300, 72), hexc('f8f4e8')); [s.fill(s.poly([(x, 68), (x + 7, 67), (x + 9, 71), (x + 2, 72)]), hexc(('dcc8a0', 'e8dcc0', '5a4434')[i % 3])) for i, x in enumerate(np.arange(116, 292, 12))]; lamp_(s, 230, 48, 120, .8); s.fill(s.line([(230, 46), (244, 38), (252, 72)], 2), hexc('3a4448')); s.fill(s.poly([(222, 50), (238, 50), (234, 43), (226, 43)]), hexc('3a6a5a'))
    han(s, 376, 103, 7.8); return s
@scene
def riv_rehab():
    """재활실: 평행봉, 계단 네 칸, 고무공, 벽의 큰 글씨"""
    s = Scene('rd', 2381); s.t = dict(s.t, amb=.86); s.fill(ONE(), hexc('d0dcd6')); s.fill(s.rect(0, 50, W, 80), hexc('a8c8c0')); bar_(s, 0, 49, W, 51, 'f8f8f4'); s.fill(s.rect(0, 80, W, H), hexc('c8b088')); [s.fill(s.rect(x, 80, x + 1, H), hexc('b89c74')) for x in range(0, W, 22)]
    for x0 in (20, 330): m = s.rect(x0, 8, x0 + 56, 44); t = np.clip((s.Y - 8) / 36, 0, 1)[..., None]; s.rgb = np.where(m[..., None], hexc('8cc0e0') * (1 - t) + hexc('f0f4ec') * t, s.rgb); s.emis = np.where(m[..., None], .08, s.emis); [bar_(s, *a, 'f4f8f4') for a in ((x0 - 2, 6, x0 + 58, 8), (x0 - 2, 44, x0 + 58, 47), (x0 + 27, 8, x0 + 29, 44))]; s.lamps.append((x0 + 28, 30, 120, hexc('fffaf0'), .10))
    bar_(s, 112, 12, 298, 40, 'fbfbf4'); [bar_(s, 124 + i * 40, 18, 154 + i * 40, 21, '4a8a7a') or bar_(s, 128 + i * 40, 25, 131 + i * 40, 34, '4a8a7a') or bar_(s, 136 + i * 40, 24, 150 + i * 40, 27, '4a8a7a') for i in range(4)]; bar_(s, 262, 33, 290, 36, 'c8785a')
    [bar_(s, 110, y, 268, y + 2.6, 'c89a5c') for y in (60, 66)]; [bar_(s, x, 60, x + 2.4, 92, '8a9698') for x in (114, 188, 262)]; [bar_(s, 306 + i * 14, 88 - i * 7, 320 + i * 14, 96, ('d8c8a8', 'c8b490')[i % 2]) for i in range(4)]; bar_(s, 360, 40, 363, 74, '8a9698')
    for x, y, q, c in ((56, 94, 11, 'e8704a'), (84, 97, 7, '4a8ac8'), (28, 98, 6, 'f0c040')): s.fill(s.disc(x, y - q * .4, q), hexc(c)); s.fill(s.disc(x - q * .3, y - q * .8, q * .28), hexc('ffffff'), .6)
    hs(s, 170, 98, 7.0); fig(s, 232, 100, 6.4, hair='3a2a22', coat='7ac0b0', legs='4a6a78'); return s
@scene
def riv_hall2():
    """상가 2층: 반은 미리 펴 둔 접이식 의자 예순 개, 문에 붙은 종이, 커피 주전자"""
    s = Scene('re', 2391); s.t = dict(s.t, amb=.80, ambc=(1.02, .99, .95)); s.fill(ONE(), hexc('b4a894')); bar_(s, 0, 0, W, 5, '6a6054'); tube(s, 90, 150, 5, .8, 'fff4e0'); tube(s, 260, 320, 5, .8, 'fff4e0'); s.fill(s.rect(0, 76, W, H), hexc('7c7264')); s.fill(s.rect(0, 76, W, H) & ((s.X.astype(int) // 20 + s.Y.astype(int) // 8) % 2 == 0), hexc('8a8072'))
    bar_(s, 24, 16, 70, 78, '7a5c40'); bar_(s, 27, 19, 67, 78, '96744f'); s.fill(s.disc(62, 50, 2), hexc('d8b050')); bar_(s, 34, 26, 60, 42, 'fbf8ee'); num(s, '11', 37, 30, 1, 'b8342c'); num(s, '3', 51, 30, 1, 'b8342c'); s.fill(s.rect(37, 37.6, 57, 38.8), hexc('4a4a50'))
    bar_(s, 94, 14, 250, 48, '3c5a50'); bar_(s, 94, 48, 250, 51, '8a6a48'); [s.fill(s.rect(104, y, 104 + w, y + 1.6), hexc('e8ece4'), .8) for y, w in ((21, 60), (28, 96), (35, 82), (41, 40))]
    for j, (y, k) in enumerate(((78, 1.0), (87, 1.25), (98, 1.55))): [wfold(s, x, y, k, ('5a7a8a', '8a6a5a')[j % 2]) for x in np.arange(100 - j * 12, 268 + j * 14, 15 + j * 3.4)]
    [(bar_(s, 296 + i * 4, 50, 299 + i * 4, 84, ('6a8a9a', '9a7a6a')[i % 2])) for i in range(12)]; bar_(s, 352, 64, 404, 68, 'c8a878'); [bar_(s, x, 68, x + 3, 88, '7a5c40') for x in (356, 398)]; s.fill(ell(s, 366, 56, 7, 8), hexc('b8c0c0')); [tcup(s, x, 64, .8) for x in (382, 392)]; steam_(s, 366, 47, 5, .4); s.lamps.append((366, 50, 70, hexc('ffe0b0'), .5))
    fig(s, 78, 100, 6.6, hair='8a8488', coat='6a4a4a'); tae(s, 284, 102, 7.2); return s
@scene
def riv_er():
    """응급실 앞: 구급차, 다시 그은 노란 선, 붉은 십자등"""
    s = Scene('rn', 2401); s.fill(ONE(), hexc('5c686e')); s.fill(s.rect(0, 0, W, 10), hexc('3a464c')); bar_(s, 120, 8, 300, 22, 'e8ecec'); s.glowfill(s.rect(124, 11, 296, 19), hexc('ff5a48'), .75); [s.fill(s.rect(196 + a, 12 + b, 196 + c, 12 + d), hexc('ffffff'), lit=False) for a, b, c, d in ((6, 0, 10, 6), (4, 1.6, 12, 4.4))]; s.lamps.append((210, 16, 170, hexc('ff8a78'), .5))
    bar_(s, 150, 24, 270, 78, '8a9a9e'); s.glowfill(s.rect(154, 28, 266, 78), hexc('a8c4c8'), .28); s.fill(s.rect(209, 28, 211, 78), hexc('6a7a7e')); s.lamps.append((210, 54, 130, hexc('e4f4f4'), .42)); [s.fill(s.rect(x, 24, x + 1, 78), hexc('4a565c')) for x in range(6, 150, 20)]; [s.fill(s.rect(x, 24, x + 1, 78), hexc('4a565c')) for x in range(284, W, 20)]
    s.fill(s.rect(0, 78, W, H), hexc('3c464a')); s.fill(s.rect(0, 78, W, H) & (s.noise(12, 3, 2, seed=2402) > .56), hexc('444e52')); s.fill(s.poly([(96, 80), (100, 80), (72, H), (66, H)]) | s.poly([(320, 80), (324, 80), (354, H), (348, H)]), hexc('f0c030')); s.fill(s.poly([(102, 80), (104, 80), (78, H), (75, H)]) | s.poly([(316, 80), (318, 80), (346, H), (343, H)]), hexc('a89048'), .55); [s.fill(s.poly([(x, 86), (x + 14, 86), (x + 10, 92), (x - 6, 92)]), hexc('f0c030')) for x in range(118, 306, 32)]
    x, y = 58, 96; bar_(s, x - 46, y - 44, x + 26, y - 6, 'f0f4f4'); s.fill(s.poly([(x + 26, y - 38), (x + 38, y - 38), (x + 48, y - 22), (x + 48, y - 6), (x + 26, y - 6)]), hexc('f0f4f4')); s.fill(s.poly([(x + 29, y - 35), (x + 37, y - 35), (x + 44, y - 22), (x + 29, y - 22)]), hexc('5a7a88')); s.fill(s.rect(x - 46, y - 20, x + 48, y - 15), hexc('d8402c')); s.fill(s.rect(x - 14, y - 38, x - 8, y - 24) | s.rect(x - 18, y - 34, x - 4, y - 28), hexc('d8402c')); [(s.fill(s.disc(x + a, y - 5, 7), hexc('16181a')), s.fill(s.disc(x + a, y - 5, 3), hexc('8a9090'))) for a in (-28, 32)]; siren(s, x + 6, y - 46, 'ff4030', 40); siren(s, x + 18, y - 46, '5a8aff', 34)
    folks(s, ((330, 97, 6.0), (356, 99, 6.0)), 2403, False); fig(s, 180, 98, 6.8, hair='3a2a22', coat='7ac0b0', legs='4a6a78'); return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(S21); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S21[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
