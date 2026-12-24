# 본 게임 6챕터 장소 그림. 사용: python3 tools/pixel/scenes_main6.py <폴더> [이름 …]
# 한 가지 색으로 묶는다: 청록 바다 + 안개 회색 + 부표 주황 한 점. 밤은 남청에 등불 주황. 벚꽃 사흘만 연분홍 + 물빛
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main3 import LIN, BAEK, HANJ, YUAN, lin, yuan, flag, pony  # noqa: F401
from scenes_main4 import VER, HSU, SOM, ver, hs  # noqa: F401
from scenes_main5 import heli
import kit
S6 = {}
def scene(f): S6[f.__name__] = f; return f

kit.TH.update({
 # 황해의 낮: 얇게 깔린 안개, 청록 바다
 'yel': dict(sky=[(0, '6a94ac'), (24, '9bbac4'), (46, 'cbdad8'), (90, 'f0ebdc')], glow=(330, 12, 'fff6dc', .3), moon=None, stars=0,
             cloud=('a4bac2', 'f2f5f0'), haze='c2d3d3', amb=.97, ambc=(.99, 1, 1), lamp='ffd9a0', win='e8f4f0', sea=('194a58', '4f8b90', 'dcefe6'),
             b1='8a98a0', b2='66757f', b3='3b4853', ground='66757c', wall='aab6b8', wall2='8a989c', floor='6a777b', ceil='3a474e', trim='f07a34'),
 # 저녁: 부표 주황이 하늘로 번진다
 'yeld': dict(sky=[(0, '21405a'), (20, '55708a'), (38, 'b08c84'), (52, 'f0a870'), (90, 'ffd8a0')], glow=(300, 48, 'ffb46a', .5), moon=None, stars=3,
              cloud=('4a6078', 'ffba8a'), haze='c09a88', amb=.86, ambc=(1.02, .92, .84), lamp='ffbc68', win='ffd894', sea=('16384a', '4c6c78', 'ffc890'),
              b1='5a6470', b2='48525e', b3='28323c', ground='5a5e62', wall='a89a90', wall2='867a74', floor='6a645e', ceil='2e3840', trim='f07a34'),
 # 밤: 남청 + 등불 주황
 'yeln': dict(sky=[(0, '050f1e'), (34, '0d2438'), (60, '193c4e'), (90, '285260')], glow=(205, 60, 'bfe0e8', .1), moon=(336, 13, 5), stars=70,
              cloud=('0b1c2c', '34566a'), haze='24485a', amb=.6, ambc=(.86, .94, 1.08), lamp='ffb860', win='ffd08a', sea=('061522', '163848', 'ffc070'),
              b1='2e4250', b2='223240', b3='101c28', ground='2a3a44', wall='4c6068', wall2='38494f', floor='38464a', ceil='14222c', trim='f07a34'),
 # 새벽 세 시 반의 안개: 어두운 청록, 등만 주황
 'fogn': dict(sky=[(0, '08181f'), (30, '14303a'), (60, '2c4f56'), (90, '4a7072')], glow=(205, 46, 'cfe8e0', .12), moon=None, stars=0,
              cloud=('163038', '5a8084'), haze='46686c', amb=.66, ambc=(.88, .98, 1.04), lamp='ffb860', win='ffd08a', sea=('071a22', '1d444e', '9cc8c0'),
              b1='3a525a', b2='2c4048', b3='14242c', ground='3a4a50', wall='5a7074', wall2='44585c', floor='44565a', ceil='1a2a30', trim='f07a34'),
 # 게이트 안: 위와 아래가 똑같은 진줏빛 안개
 'inner': dict(sky=[(0, '7f9a9a'), (26, 'a6bdb8'), (50, 'dde8e0'), (74, 'a6bdb8'), (102, '6e8c8e')], glow=(205, 50, 'fbfff4', .3), moon=None, stars=0,
               cloud=('9ab2ae', 'eef4ec'), haze='c6d6d0', amb=.94, ambc=(.97, 1.01, 1), lamp='ffc878', win='fff0c0', sea=('5a7c80', '9ab6b2', 'f2fbf2'),
               b1='6f8084', b2='56676c', b3='2c3a40', ground='6a7a7c', wall='7c8c8c', wall2='5f6f70', floor='6e7c7a', ceil='3a4a4e', trim='f07a34'),
 # 쇠배 안 · 함정 안: 청록 쇠벽 + 알전구
 'hold': dict(sky=[(0, '0d2438'), (90, '285260')], glow=(205, 50, 'cfe8e0', .1), moon=None, stars=0, cloud=('0b1c2c', '34566a'), haze='3c5a60', amb=.62, ambc=(.98, .98, .96),
              lamp='ffc070', win='bfe0dc', sea=('061522', '163848', '9cc8c0'), b1='4a6066', b2='384c52', b3='1a282e', ground='3a4a4e', wall='6c8488', wall2='50666a', floor='4c5c5e', ceil='22343a', trim='f07a34'),
})
PENG = dict(hair='8a3a2a', coat='a52c2c', legs='1c1a20', skin='dca884')           # 펑하오: 적갈색 머리, 붉은 외투
LIAM = dict(hair='9a4e2e', coat='4a6a52', legs='3a3630', skin='c88a62')           # 딜런: 적갈색 머리와 수염, 방수 조끼
NAVK = dict(hair='1c1c22', coat='3a5068', legs='22303c')                          # 한국 해군
NAVC = dict(hair='1c1a1e', coat='dfe4e4', legs='24344a')                          # 중국 해군 (흰 정복)
WARM = 'f07a34'

def mixc(a, b, t): return hexc(a) * (1 - t) + hexc(b) * t

# ---------------------------------------------------------------- 안개와 물
def fog(s, y, h=8, k=.6, seed=1, col=None, sx=80, sy=4, cut=.34):
    """가로로 누운 안개 한 층"""
    n = s.noise(sx, sy, 4, seed=seed); d = np.exp(-((s.Y - y) / h) ** 2) * np.clip((n - cut) * 2.6, 0, 1)
    s.fill(np.ones((H, W), bool), s.C(col or s.t['cloud'][1]), np.clip(d, 0, 1) * k, lit=False)

def water(s, y0, y1=H, seed=11, glint=.55, calm=False):
    a, b, c = s.t['sea']; m = s.rect(0, y0, W, y1); s.fill(m, s.vgrad([(y0, hexc(b)), (y1, hexc(a))]), lit=False); n = s.noise(18, 1.3, 2, seed=seed)
    if not calm: s.fill(m & (n > .60) & (s.Y.astype(int) % 2 == 0), s.C(c), glint, lit=False)
    s.fill(m & (s.noise(34, 2, 2, seed=seed + 3) > .62), hexc(a), .45, lit=False); s.fill(s.rect(0, y0, W, y0 + 1), s.C(c), .35, lit=False)

def streak(s, x, y, w, n=7, col='ffc070', k=.7):
    """물에 비친 불빛"""
    for i in range(n): ww = w * (1 - i / n) * (.6 + .4 * (i % 2)); s.fill(s.rect(x - ww, y + i * 2, x + ww + 1, y + i * 2 + 1), hexc(col), k * (1 - i / n), lit=False)

# ---------------------------------------------------------------- 배
def poly_rel(s, x, y, k, d, pts): return s.poly([(x + a * k * d, y + b * k) for a, b in pts])

def shade(s, hz=0.0): return lambda h, m=1.0: hexc(h) * m * (1 - hz) + s.C('haze') * hz

def destroyer(s, x, y, L=120, d=1, hz=0.0, num=None, fl=None, hull='71828b', top='93a4aa', wake=True, lamps=False):
    """구축함 옆모습: 앞이 들린 선체, 함포, 네모난 함교, 굴뚝, 격자 마스트. y는 물 닿는 줄, L은 길이, d=1이면 오른쪽이 앞"""
    k = L / 100; c = shade(s, hz); P = lambda pts: poly_rel(s, x, y, k, d, pts); f = lambda a: x + a * k * d
    R = lambda a0, b0, a1, b1: P([(a0, b0), (a1, b0), (a1, b1), (a0, b1)])
    s.fill(P([(-50, 0), (-50, -8), (-14, -8), (-10, -9), (24, -9.5), (54, -14.5), (46, 0)]), c(hull)); s.fill(P([(-50, 0), (-50, -2), (47.4, -2), (46, 0)]), c('8a4038')); s.fill(P([(-50, -7), (-50, -8), (-14, -8), (-10, -9), (24, -9.5), (54, -14.5), (53, -13), (24, -8.4), (-10, -7.8)]), c(top, 1.12))
    s.fill(P([(24, -8.4), (53, -13), (46, 0), (30, 0)]), c(hull, 1.1))
    s.fill(R(-40, -15, -20, -8), c(top, .92)); s.fill(R(-40, -15.8, -20, -14.6), c(top, 1.15)); s.fill(R(-37, -13, -28, -8), c('3a474e'))     # 격납고
    s.fill(R(-18, -13, 16, -9), c(top, .96)); s.fill(P([(-1, -13), (1, -25), (13, -25), (17, -13)]), c(top)); s.fill(P([(0.6, -23), (1, -25), (13, -25), (13.6, -23)]), c(top, 1.18)); s.fill(R(3, -21.4, 14, -19.2), c('24343c') if not lamps else s.C('win') * .9)  # 함교 창
    s.fill(P([(-15, -13), (-13.4, -21), (-6, -21), (-5, -13)]), c(hull, .92)); s.fill(R(-13.8, -21.6, -5.6, -19.8), c('28343a'))                  # 굴뚝
    s.fill(P([(3, -25), (6, -42), (7.4, -42), (10, -25)]) & ((s.X.astype(int) + s.Y.astype(int)) % 2 == 0), c(top, .9)); s.fill(s.line([(f(6.7), y - 25 * k), (f(6.7), y - 46 * k)], 1), c(top, .8)); s.fill(R(1, -36, 12.6, -34.8), c(top, .95)); s.fill(R(3.4, -40, 10, -39), c(top, .95)); s.fill(s.disc(f(6.7), y - 31 * k, max(1.4, 2.4 * k)), c('eef2f0'))
    s.fill(P([(24, -9.4), (25.4, -14.4), (33, -14.8), (35, -10.8)]), c(top, 1.05)); s.fill(s.line([(f(33), y - 13.2 * k), (f(47), y - 16.2 * k)], max(1, round(k * 1.3))), c('4a585e'))  # 함포
    if num:
        for i, ch in enumerate(num): digit(s, f(34 if d > 0 else 41) + i * 3.6 * max(1, k * .8) * 1, y - 7.4 * k, ch, max(1, k * .75), c('f4f6f2'))
    if wake: s.fill(s.rect(min(f(-54), f(50)), y - .4, max(f(-54), f(50)), y + 1) & (s.noise(5, 1, 1, seed=int(x)) > .3), hexc('eef8f4'), .85 * (1 - hz * .6), lit=False)
    if fl: flag(s, f(-49), y - 21 * k, y - 8 * k, fl, w=9 * max(.7, k), h=6 * max(.7, k))
    if lamps:
        for a, b in ((-48, -10), (6.7, -46), (52, -16), (-24, -17), (20, -11)): s.glowfill(s.rect(f(a) - .5, y + b * k, f(a) + 1, y + b * k + 1.4), s.C('lamp'), 1.3); s.lamps.append((f(a), y + b * k, 14 * k + 6, s.C('lamp'), .5))

DG = {'0': '75557', '1': '26227', '2': '71747', '3': '71717', '4': '55711', '5': '74717', '6': '74757', '7': '71122', '8': '75757', '9': '75717'}
def digit(s, x, y, ch, q, col):
    rows = DG[ch][:5]
    for r, v in enumerate(rows):
        for b in range(3):
            if int(v) & (4 >> b): s.fill(s.rect(x + b * q, y + r * q, x + (b + 1) * q, y + (r + 1) * q), col, lit=False)

def carrier(s, x, y, L=230, d=1, hz=0.0, fl='kr', helis=(), lamps=False, num='6', wake=True):
    """한라함: 갑판이 통째로 평평한 큰 배. 함교는 한쪽에 섬처럼 서 있다"""
    k = L / 100; c = shade(s, hz); P = lambda pts: poly_rel(s, x, y, k, d, pts); f = lambda a: x + a * k * d; R = lambda a0, b0, a1, b1: P([(a0, b0), (a1, b0), (a1, b1), (a0, b1)])
    s.fill(P([(-49, 0), (-50, -10.5), (49, -10.5), (43, 0)]), c('6b7c85')); s.fill(P([(-49, 0), (-49.2, -1.6), (43.8, -1.6), (43, 0)]), c('8a4038')); s.fill(R(-51.5, -12, 51.5, -10.2), c('a6b4b6')); s.fill(R(-51.5, -10.6, 51.5, -9.8), c('3a484f'))
    s.fill(R(-34, -8.6, -20, -3.4), c('2a363c')); s.fill(R(-6, -8.6, 8, -3.4), c('2a363c')); s.fill(R(-34, -4.2, -20, -3.4) | R(-6, -4.2, 8, -3.4), c(WARM))                      # 옆문
    for a in range(-46, 44, 6): s.fill(R(a, -2.8, a + 1, -2.2), c('55666e'))
    s.fill(P([(6, -12), (7, -19), (27, -19), (28, -12)]), c('8f9fa5')); s.fill(P([(9, -19), (10, -24), (23, -24), (25, -19)]), c('a2b1b5')); s.fill(R(11, -22.6, 24, -21.2), c('22323a') if not lamps else s.C('win')); s.fill(R(8.4, -17.4, 26.4, -16.4), c('22323a') if not lamps else s.C('win') * .8)
    s.fill(P([(13, -24), (15, -33), (16.4, -33), (18.6, -24)]) & ((s.X.astype(int) + s.Y.astype(int)) % 2 == 0), c('93a4aa')); s.fill(R(11.4, -30, 20, -29.3), c('93a4aa')); s.fill(s.disc(f(15.7), y - 26.6 * k, 1.5 * k), c('eef2f0')); digit(s, f(29) if d > 0 else f(29) - 5, y - 17 * k, num, 1.5 * max(1, k * .5), c('f4f6f2'))
    for a in helis: heli(s, f(a), y - 15.2 * k, .17 * k, '5a6e72', d, False)
    if wake: s.fill(s.rect(min(f(-53), f(46)), y - .4, max(f(-53), f(46)), y + 1.2) & (s.noise(6, 1, 1, seed=int(x)) > .3), hexc('eef8f4'), .85 * (1 - hz * .6), lit=False)
    if fl: flag(s, f(-49), y - 21 * k, y - 11 * k, fl, w=6 * k, h=3.8 * k)
    if lamps:
        for a in range(-48, 50, 12): s.glowfill(s.rect(f(a), y - 12.6 * k, f(a) + 1.4, y - 12.6 * k + 1.2), s.C('lamp'), 1.2)
        s.lamps.append((f(17), y - 20 * k, 40, s.C('lamp'), .6))

def boat(s, x, y, k=1.0, d=1, hull='2f6a9a', band='f2f2ea', cabin='eae6d8', lamps=True, people=0, seed=1, hz=0.0, name=False):
    """연안 어선: 앞이 높은 선체, 뒤쪽 조타실, 집어등 한 줄"""
    c = shade(s, hz); P = lambda pts: poly_rel(s, x, y, k, d, pts); f = lambda a: x + a * k * d; R = lambda a0, b0, a1, b1: P([(a0, b0), (a1, b0), (a1, b1), (a0, b1)])
    s.fill(P([(-15, -5.4), (9, -5.8), (18, -10), (13.6, 1), (-13, 1)]), c(hull)); s.fill(P([(-15, -5.4), (9, -5.8), (18, -10), (17.2, -8), (9, -4.2), (-14.7, -3.8)]), c(band)); s.fill(P([(-13.2, -.6), (14, -.6), (13.6, 1), (-13, 1)]), c('7a3630'))
    s.fill(R(-12, -13.4, -3, -5.4), c(cabin)); s.fill(R(-13, -14.4, -2, -13.2), c('7a8a90')); s.fill(R(-10.6, -11.8, -4.2, -8.8), s.C('win') if s.t['amb'] < .9 else c('3a5058'), lit=s.t['amb'] >= .9)
    s.fill(s.line([(f(-7), y - 14 * k), (f(-7), y - 21 * k)], 1) | s.line([(f(6), y - 5.6 * k), (f(6), y - 18 * k)], max(1, round(k * .8))), c('5a4a3e')); s.fill(s.line([(f(-7), y - 20 * k), (f(6), y - 17.6 * k), (f(17), y - 10 * k)], 1), c('4a4440'), .8)
    if lamps:
        for i in range(5): a = -5 + i * 2.6; s.glowfill(s.disc(f(a), y - (18.4 - i * .5) * k, max(.8, .9 * k)), s.C('lamp'), 1.3)
        s.lamps.append((f(0), y - 15 * k, 26 * k, s.C('lamp'), .7))
    r = rnd(seed)
    for i in range(people): a = -1 + i * 3.4; fig(s, f(a), y - 5 * k, .86 * k, hair=['1c1a20', '5a4030', '8a8a90'][int(r.integers(3))], coat=['d86a3a', '4a6a5a', '3a5a8a', 'c8b070'][int(r.integers(4))])
    s.fill(s.rect(min(f(-15), f(14)), y + .6, max(f(-15), f(14)), y + 1.8) & (s.noise(4, 1, 1, seed=int(x) + seed) > .35), hexc('eef8f4'), .7 * (1 - hz), lit=False)

def rib(s, x, y, k=1.0, d=1, crew=(), hz=0.0, lamp=True, n=2, col=WARM):
    """구조정: 주황 고무 튜브 + 작은 조종대"""
    c = shade(s, hz); P = lambda pts: poly_rel(s, x, y, k, d, pts); f = lambda a: x + a * k * d
    if n: [fig(s, f(-7 + i * 6), y - 2.6 * k, 1.0 * k, hair='1c1c22', coat='3a5a6a' if i % 2 else 'd8d8c8') for i in range(n)]
    for i, q in enumerate(crew): q(f(-4 + i * 8), y - 2.6 * k)
    s.fill(P([(-16, -4.4), (12, -4.8), (19, -8), (15, 1), (-15, 1)]), c(col) * max(.72, min(1, s.t['amb'] * 1.15)), lit=False); s.fill(P([(-16, -4.4), (12, -4.8), (19, -8), (18.4, -6.4), (12, -3.2), (-16, -2.8)]), c('ffb070') * max(.78, min(1, s.t['amb'] * 1.2)), lit=False); s.fill(P([(-15.6, -1), (15.6, -1), (15, 1), (-15, 1)]), c('5a3428'))
    s.fill(P([(-16, -8), (-13, -8), (-13, -3), (-16, -3)]), c('2a343a')); s.fill(s.rect(min(f(-17), f(17)), y + .6, max(f(-17), f(17)), y + 1.8) & (s.noise(4, 1, 1, seed=int(x)) > .3), hexc('eef8f4'), .8 * (1 - hz), lit=False)
    if lamp: s.fill(s.line([(f(-11), y - 4 * k), (f(-11), y - 15 * k)], 1), c('c8ccc8')); s.glowfill(s.disc(f(-11), y - 15.4 * k, max(1, 1.2 * k)), s.C('lamp'), 1.5); s.lamps.append((f(-11), y - 15 * k, 34 * k, s.C('lamp'), .9))

def yacht(s, x, y, L=110, d=1, lamps=False):
    """하얀 배: 낮고 매끈한 선체, 뒤쪽 넓은 갑판"""
    k = L / 100; P = lambda pts: poly_rel(s, x, y, k, d, pts); f = lambda a: x + a * k * d
    s.fill(P([(-48, 0), (-50, -9), (20, -10), (56, -15), (44, 0)]), hexc('f6f6f2')); s.fill(P([(-49.4, -6.4), (24, -7), (52, -11.4), (50, -8.6), (24, -4.8), (-49, -4.4)]), hexc('2f5a64')); s.fill(P([(-48, 0), (-48.4, -1.6), (45, -1.6), (44, 0)]), hexc('b0c4c4')); s.fill(P([(-50, -9), (20, -10), (56, -15), (55, -13.8), (20, -9), (-50, -8)]), hexc('ffffff'))
    s.fill(P([(-4, -10), (4, -18), (24, -18), (40, -12), (30, -10)]), hexc('eef0ec')); s.fill(P([(6, -16.4), (23, -16.6), (34, -12.6), (6, -12.4)]), hexc('2a4048') if not lamps else s.C('win'), lit=not lamps); s.fill(P([(2, -19), (4, -18), (25, -18), (22, -20)]), hexc('d8dedc'))
    s.fill(s.line([(f(10), y - 19 * k), (f(10), y - 27 * k)], 1), hexc('c8d0d0')); s.fill(s.rect(min(f(-52), f(48)), y - .4, max(f(-52), f(48)), y + 1.2) & (s.noise(5, 1, 1, seed=int(x)) > .3), hexc('eef8f4'), .8, lit=False)

def cloudship(s, x, y, L=90, d=1, num='3', hz=0.0, lamps=True):
    """구름 도장을 단 하얀 배: 물에 깊이 잠겨 있다"""
    k = L / 100; c = shade(s, hz); P = lambda pts: poly_rel(s, x, y, k, d, pts); f = lambda a: x + a * k * d; R = lambda a0, b0, a1, b1: P([(a0, b0), (a1, b0), (a1, b1), (a0, b1)])
    s.fill(P([(-48, 0), (-50, -11), (26, -11), (52, -17), (46, 0)]), c('eef0ec')); s.fill(P([(-50, -11), (26, -11), (52, -17), (51.4, -15.4), (26, -9.6), (-50, -9.6)]), c('8ab4d0')); s.fill(P([(-48, 0), (-48.6, -3), (47, -3), (46, 0)]), c('4a6a80'), .55)
    s.fill(R(-44, -25, -20, -11), c('dfe5e4')); s.fill(R(-46, -26.4, -18, -24.8), c('8ab4d0')); [s.fill(R(a, -22.4, a + 4, -18.8), s.C('win') if lamps else c('3a5058'), lit=not lamps) for a in (-41, -34.6, -28.2)]; s.fill(s.line([(f(-32), y - 26 * k), (f(-32), y - 40 * k)], 1), c('8a989c'))
    for i in range(4): s.fill(R(-14 + i * 10, -17, -5.4 + i * 10, -11), c(['6a7a80', '58686e'][i % 2])); s.fill(R(-14 + i * 10, -17.6, -5.4 + i * 10, -16.4), c('a4b0b0'))  # 방수포 짐
    cx, cy = f(8), y - 6.2 * k
    for dx, dy, q in ((-3, .4, 1.9), (0, -.6, 2.6), (3.2, .4, 2.0)): s.fill(s.disc(cx + dx * k, cy + dy * k, q * k), c('4a86c0'))
    digit(s, cx + 7 * k, cy - 2.4 * k, num, max(1, k), c('3a5a78')); s.fill(s.rect(min(f(-51), f(49)), y - .4, max(f(-51), f(49)), y + 1.2) & (s.noise(5, 1, 1, seed=int(x)) > .3), hexc('eef8f4'), .8 * (1 - hz), lit=False)
    if lamps: s.glowfill(s.disc(f(-32), y - 40 * k, 1.2), s.C('lamp'), 1.2); s.lamps.append((f(-32), y - 30 * k, 30, s.C('lamp'), .5))

def buoy(s, x, y, k=1.0, tilt=.12, plate=True, col='f0742c'):
    """바랜 주황 부표: 원통 몸, 삼각 탑, 꺼진 등, 따개비, 명판"""
    f = lambda a, b: (x + a * k - b * k * tilt, y + b * k); P = lambda pts: s.poly([f(a, b) for a, b in pts])
    s.fill(P([(-13, 2), (-15, -9), (15, -9), (13, 2)]), hexc(col)); s.fill(P([(4, 2), (5, -9), (15, -9), (13, 2)]), hexc(col) * .76); s.fill(P([(-15, -9), (15, -9), (14.6, -7), (-14.6, -7)]), hexc('ffb478')); s.fill(P([(-13.4, 0), (13.4, 0), (13, 3), (-13, 3)]), hexc('6a4a3c'))
    s.fill(P([(-13, -4.6), (13.4, -4.6), (13.2, -3), (-13.2, -3)]), hexc('f8efe0'), .85)
    for a0, a1 in ((-9, -2.4), (9, 2.4), (0, 0)): s.fill(s.line([f(a0, -9), f(a1, -31)], max(1, round(k * 1.2))), hexc('c85a24'))
    for b in (-16, -23): w = 9 - (-b - 9) * .3; s.fill(s.line([f(-w, b), f(w, b)], max(1, round(k))), hexc('d8662a'))
    s.fill(P([(-3.4, -31), (3.4, -31), (2.6, -37), (-2.6, -37)]), hexc('dfe8e0')); s.fill(P([(-3.8, -37), (3.8, -37), (0, -40)]), hexc('8a3a1c'))
    r = rnd(7)
    for _ in range(int(16 * k)): a = r.uniform(-12, 12); xx, yy = f(a, r.uniform(-2.4, 2)); s.fill(s.rect(xx, yy, xx + 1 + (k > 1.4), yy + 1), hexc('e8e4d4'), .9)
    if plate: s.fill(P([(-7, -7.4), (4, -7.4), (4, -1.6), (-7, -1.6)]), hexc('c8ccc4')); s.fill(P([(-6, -6.2), (3, -6.2), (3, -5.6), (-6, -5.6)]) | P([(-6, -4.6), (1.6, -4.6), (1.6, -4), (-6, -4)]) | P([(-6, -3.1), (2.4, -3.1), (2.4, -2.5), (-6, -2.5)]), hexc('4a565a'))
    s.fill(((s.X - x) / (22 * k)) ** 2 + ((s.Y - y - 2.4 * k) / (2.4 * k)) ** 2 < 1, hexc('eef8f4'), .35, lit=False)

# ---------------------------------------------------------------- 갑판과 소품
def deck(s, y, col='5f6e72', seed=1, lines=True, stripe=None):
    """쇠 갑판: 원근 이음선, 미끄럼 방지 무늬, 앞 난간 없는 넓은 바닥"""
    m = s.rect(0, y, W, H); s.fill(m, s.vgrad([(y, hexc(col) * 1.12), (H, hexc(col) * .84)])); s.fill(m & (s.noise(6, 1.6, 2, seed=seed) > .6), hexc(col) * 1.08, .7)
    if lines:
        for k in range(-14, 15): s.fill(s.line([(VX + k * 26, y), (VX + k * 62, H)]) & m, hexc(col) * .8, .55)
    s.fill(s.rect(0, y, W, y + 1.6), hexc(col) * 1.35)
    if stripe: s.fill(m & (np.abs((s.X - VX) / np.maximum(s.Y - y + 14, 1) - stripe) < .16), hexc('f4f0dc'), .75)

def rail(s, y, x0=0, x1=W, h=9, col='c8d2d0', step=18, k=.95):
    for x in np.arange(x0 + 4, x1, step): s.fill(s.rect(x, y - h, x + 1, y), hexc(col), k)
    for i in range(3): s.fill(s.rect(x0, y - h + i * h / 3, x1, y - h + i * h / 3 + 1), hexc(col), k * (1 if i == 0 else .7))

def baek(s, x, y, k, **kw):
    """백승욱: 어깨가 넓고 관자놀이가 희끗하다"""
    fig(s, x, y, k * 1.1, **BAEK, **kw); q = k * 1.1; s.fill(s.poly([(x - 2.3 * q, y - 5.2 * q), (x - 2.0 * q, y - 6.9 * q), (x + 2.0 * q, y - 6.9 * q), (x + 2.3 * q, y - 5.2 * q)]), hexc('343743')); s.fill(s.rect(x - 1.3 * q, y - 8.6 * q, x - .8 * q, y - 7.8 * q), hexc('9a9aa4')); s.fill(s.rect(x - .2 * q, y - 6.6 * q, x + .3 * q, y - 4 * q), hexc('d8b060'), .8)
def peng(s, x, y, k, **kw): fig(s, x, y, k, **PENG, **kw); s.fill(s.rect(x - .7 * k, y - 6.8 * k, x + .5 * k, y - 4.6 * k), hexc('201c22')); s.fill(s.rect(x + .6 * k, y - 9.9 * k, x + 1.2 * k, y - 8.8 * k), hexc('8a3a2a'))
def liam(s, x, y, k, harpoon=True, **kw):
    q = k * 1.24; fig(s, x, y, q, **LIAM, **kw); s.fill(s.rect(x - 1.1 * q, y - 7.8 * q, x + 1.2 * q, y - 6.7 * q), hexc('9a4e2e')); s.fill(s.rect(x - 2.4 * q, y - 6.6 * q, x - 1.6 * q, y - 3.8 * q) | s.rect(x + 1.6 * q, y - 6.6 * q, x + 2.4 * q, y - 3.8 * q), hexc('c88a62'))
    if harpoon: s.fill(s.line([(x - 3.4 * q, y - 2.4 * q), (x + 1.6 * q, y - 12.4 * q)], 1), hexc('8a98a0')); s.fill(s.poly([(x + 1.2 * q, y - 12 * q), (x + 2.6 * q, y - 14.4 * q), (x + 2.4 * q, y - 11.6 * q)]), hexc('e4ecec'))
def blanket(s, x, y, k, hair='1c1a20', cup=True, col='9aa4a6'):
    """회색 담요를 두르고 앉은 사람"""
    s.fill(s.poly([(x - 3.2 * k, y), (x - 2.4 * k, y - 4.6 * k), (x, y - 5.6 * k), (x + 2.4 * k, y - 4.6 * k), (x + 3.2 * k, y)]), hexc(col)); s.fill(s.poly([(x + .8 * k, y), (x + .6 * k, y - 5 * k), (x + 2.4 * k, y - 4.6 * k), (x + 3.2 * k, y)]), hexc(col) * .84)
    s.fill(s.disc(x, y - 6.6 * k, 1.3 * k), hexc('deb898')); s.fill(s.disc(x, y - 7.1 * k, 1.4 * k) & (s.Y < y - 6.8 * k), hexc(hair))
    if cup: s.fill(s.rect(x - .7 * k, y - 3.6 * k, x + .7 * k, y - 2.2 * k), hexc('fbf8ee')); wisp(s, x, y - 4 * k, 6, .4)

def main():
    import main_kit
    os.makedirs(sys.argv[1], exist_ok=True); only = sys.argv[2:]
    for name, f in S6.items():
        if only and name not in only: continue
        main_kit.SWAP.clear(); f().finish(f'{sys.argv[1]}/{name}.png'); print('ok', name)

# ================================================================ 바깥 바다
@scene
def sea_bridge_table():
    """두 배 사이의 다리, 한가운데의 탁자: 동쪽 의자와 서쪽 의자, 뒤로 물의 벽"""
    s = Scene('yel', 601); s.sky(horizon=44, cloud_y=(8, 24)); water(s, 44, H, 601, .6)
    hole_far(s, 205, 47, 92, 8); fog(s, 43, 6, .75, 602); fog(s, 30, 5, .35, 603)
    for x, d, f_ in ((120, 1, 'kr'), (292, -1, 'cn')): destroyer(s, x, 46, 40, d, .45, None, None, wake=True)
    two_ships(s); bridge(s)
    # 사람들
    ver(s, 205, 73, 2.0); yuan(s, 118, 78, 2.2); baek(s, 158, 82, 2.3); lin(s, 290, 77, 2.15, -1.0); peng(s, 252, 82, 2.3)
    s.fill(s.rect(150, 74, 153, 85) | s.rect(150, 74, 164, 76), hexc('4a3628')); s.fill(s.rect(258, 74, 261, 85) | s.rect(247, 74, 261, 76), hexc('4a3628'))
    s.fill(s.rect(172, 70, 238, 73), hexc('f2ede0')); s.fill(s.poly([(172, 73), (238, 73), (234, 80), (176, 80)]), hexc('d4c8ae')); s.fill(s.rect(178, 80, 181, 86) | s.rect(229, 80, 232, 86), hexc('8a6a46'))
    for i, x in enumerate((180, 189, 198, 211, 220, 229)): s.fill(s.rect(x, 65.4, x + 5, 70), hexc('fbfbf4'), lit=False); s.fill(s.rect(x, 67, x + 5, 68.2), hexc('2f6a9a' if i < 3 else 'c8443a'), lit=False); wisp(s, x + 2, 64, 6, .5)
    s.fill(s.rect(202, 67.6, 208, 70), hexc('fdfbf4'), lit=False); s.lamps.append((205, 66, 70, hexc('fff2d8'), .25)); return s

def two_ships(s, bunting=False):
    # 두 배의 뱃전: 왼쪽은 한국(회청), 오른쪽은 중국(옅은 회색)
    s.fill(s.poly([(0, 34), (104, 40), (112, 78), (104, H), (0, H)]), hexc('6b7d87')); s.fill(s.poly([(0, 34), (104, 40), (105, 44), (0, 39)]), hexc('a4b4b8')); s.fill(s.poly([(0, 39), (105, 44), (105.6, 46), (0, 41.6)]), hexc('45545c'))
    s.fill(s.poly([(W, 34), (306, 40), (298, 78), (306, H), (W, H)]), hexc('8b979a')); s.fill(s.poly([(W, 34), (306, 40), (305, 44), (W, 39)]), hexc('c0cac8')); s.fill(s.poly([(W, 39), (305, 44), (304.4, 46), (W, 41.6)]), hexc('5a666a'))
    for side, xs in ((0, range(8, 104, 16)), (1, range(312, 408, 16))):
        for x in xs: t = (104 - x) / 104 if not side else (x - 306) / 104; yy = 40 - 6 * t; s.fill(s.rect(x, yy - 11, x + 1, yy), hexc('dfe8e4'));
    s.fill(s.line([(0, 23), (104, 29)], 1) | s.line([(0, 28), (104, 34)], 1) | s.line([(W, 23), (306, 29)], 1) | s.line([(W, 28), (306, 34)], 1), hexc('dfe8e4'))
    for x in range(10, 100, 22): s.fill(s.disc(x, 56 + x * .03, 3), hexc('3a4a52')); s.fill(s.disc(x, 56 + x * .03, 1.6), hexc('9ab0b4'))
    for x in range(322, 410, 22): s.fill(s.disc(x, 58 - x * .004, 3), hexc('4e5a5e')); s.fill(s.disc(x, 58 - x * .004, 1.6), hexc('b4c4c4'))
    flag(s, 22, 4, 34, 'kr', 22, 13); flag(s, 366, 4, 34, 'cn', 22, 13)

def bridge(s):
    # 물결과 그림자
    s.fill(s.poly([(106, 84), (304, 84), (300, 94), (110, 94)]), hexc('123a46'), .5, lit=False)
    # 다리: 판자, 밧줄 난간
    s.fill(s.poly([(96, 74), (314, 74), (318, 84), (92, 84)]), hexc('b98f5e')); s.fill(s.poly([(92, 84), (318, 84), (318, 88), (92, 88)]), hexc('6f4f34')); [s.fill(s.line([(VX + (x - VX) * 1.0, 74), (VX + (x - VX) * 1.03, 84)]), hexc('8a6641')) for x in range(100, 316, 8)]
    for x in (100, 142, 268, 310): s.fill(s.rect(x, 60, x + 2, 76), hexc('6f4f34'))
    s.fill(s.line([(100, 61), (121, 65), (142, 61)], 1) | s.line([(268, 61), (289, 65), (310, 61)], 1) | s.line([(100, 68), (142, 68)], 1) | s.line([(268, 68), (310, 68)], 1), hexc('d8c49a'))

def hole_far(s, cx, y, w, h, col='2a7a88'):
    """멀리서 본 물의 구멍: 물이 벽처럼 서서 돈다"""
    e = lambda a, b, dy=0: ((s.X - cx) / a) ** 2 + ((s.Y - y - dy) / b) ** 2
    s.fill(e(w + 5, h + 2) < 1, hexc('dcefe8'), .85, lit=False); s.fill(e(w, h) < 1, hexc(col), lit=False); a = np.arctan2((s.Y - y) / h, (s.X - cx) / w); s.fill((e(w, h) < 1) & (np.sin(a * 24) > .4), hexc('6ab4b8'), .8, lit=False); s.fill(e(w * .74, h * .6, h * .26) < 1, hexc('0e2c3c'), lit=False)

@scene
def fog_ring():
    """안개 속의 고리: 서로 묶인 어선들, 들어가는 주황 구조정, 저 뒤로 지나가는 검은 쇠배"""
    s = Scene('fogn', 605); s.sky(horizon=36, cloud_y=(8, 22)); water(s, 40, H, 605, .4)
    ironship(s, 250, 41, 172, 1, solid='0c1c24', k=.92)   # 안개 뒤로 지나가는 검은 쇠배
    fog(s, 34, 6, .55, 606); fog(s, 41, 4, .8, 607); fog(s, 12, 8, .4, 608)
    # 뒤쪽 반원의 어선들
    far = [(66, 50, 'b8443a'), (112, 46, '2f6a9a'), (160, 44, 'b8443a'), (210, 43, '3a7a5a'), (260, 44, 'b8443a'), (308, 46, '2f6a9a'), (352, 50, 'b8443a')]
    s.fill(s.line([(x + 8, y - 4) for x, y, _ in far], 1), hexc('d8c49a'), .9)
    for i, (x, y, h_) in enumerate(far): boat(s, x, y, .72, 1 if i % 2 else -1, h_, people=1, seed=i, hz=.32)
    fog(s, 48, 5, .6, 609); fog(s, 58, 4, .35, 610)
    # 앞쪽 어선 네 척과 밧줄
    near = [(52, 76, '2f6a9a', 1), (142, 82, 'b8443a', 1), (276, 82, '3a7a5a', -1), (364, 76, 'b8443a', -1)]
    for i, (x, y, h_, d) in enumerate(near): boat(s, x, y, 1.45, d, h_, people=3, seed=20 + i)
    s.fill(s.line([(78, 68), (96, 74), (118, 72)], 1) | s.line([(170, 72), (208, 80), (248, 72)], 1) | s.line([(300, 72), (320, 74), (338, 68)], 1), hexc('e8d4a8'))
    # 구조정 두 척
    rib(s, 208, 96, 1.35, 1, crew=(lambda x, y: hs(s, x, y, 1.75, arm='out'), lambda x, y: fig(s, x, y, 1.75, **TAE, sword=True)), n=0)
    rib(s, 92, 99, 1.0, 1, crew=(lambda x, y: yuan(s, x, y, 1.35),), n=1, hz=.05); rib(s, 330, 99, 1.0, -1, crew=(lambda x, y: fig(s, x, y, 1.4, **HAN),), n=1, hz=.05)
    fog(s, 92, 5, .3, 611); return s

def ironship(s, x, y, L=200, d=1, solid=None, k=1.0, hz=0.0):
    """백 년 묵은 쇠배: 앞으로 숙은 충각 뱃머리, 굴뚝 둘, 돛대 둘, 앞뒤 포탑. solid면 그림자만"""
    q = L / 100; c = shade(s, hz); C = (lambda h, m=1.0: hexc(solid)) if solid else c; P = lambda pts: poly_rel(s, x, y, q, d, pts); f = lambda a: x + a * q * d
    F = lambda m, h, z=1.0: s.fill(m, C(h, z), k, lit=not solid)
    F(P([(-50, 0), (-48, -8), (-30, -7.4), (34, -7.4), (49, -10), (54, 0)]), '4a585c'); F(P([(-20, -7), (-18, -12), (18, -12), (20, -7)]), '5c6c70'); F(P([(6, -12), (7, -19), (16, -19), (17, -12)]), '6a7a7e')
    for a in (-9, 1): F(P([(a, -12), (a + .6, -27), (a + 5.4, -27), (a + 6, -12)]), '39464a'); F(P([(a + .3, -27.6), (a + 5.7, -27.6), (a + 5.7, -25.6), (a + .3, -25.6)]), '20292c')
    for a in (-16, 13): F(s.line([(f(a), y - 11 * q), (f(a), y - 44 * q)], max(1, round(q * .8))), '3a4446'); F(s.line([(f(a - 5), y - 34 * q), (f(a + 5), y - 34 * q)], 1), '3a4446'); F(s.line([(f(a), y - 43 * q), (f(a + (22 if a > 0 else -22)), y - 9 * q)], 1), '3a4446')
    for a, e in ((28, 1), (-30, -1)): F(P([(a - 6, -7), (a - 5, -11.6), (a + 5, -11.6), (a + 6, -7)]), '536266'); F(s.line([(f(a + 4 * e), y - 10 * q), (f(a + 16 * e), y - 12.4 * q)], max(1, round(q * 1.1))), '2e393c')
    if not solid:
        for b in (-5.6, -2.6): s.fill(P([(-49, b), (50, b), (50, b + .5), (-49, b + .5)]) & (s.X.astype(int) % 3 == 0), c('8a9a98'), .8)

@scene
def sea_gate_day():
    """헬기에서 내려다본 구멍: 도는 물의 벽, 밧줄로 묶인 어선들, 양쪽으로 줄 선 회색 배 일곱 척씩"""
    s = Scene('yel', 611); s.t = dict(s.t, sky=[(0, '7d9fb8'), (14, 'c0cfd0'), (24, 'f6e6c8')], glow=(70, 18, 'ffeccc', .45)); s.sky(horizon=22, cloud_y=(4, 12)); water(s, 22, H, 611, .55); fog(s, 22, 4, .8, 612)
    cx, cy = 205, 60; e = lambda a, b, dy=0: ((s.X - cx) / a) ** 2 + ((s.Y - cy - dy) / b) ** 2; d = np.hypot((s.X - cx) / 112, (s.Y - cy) / 30); a = np.arctan2((s.Y - cy) / 30, (s.X - cx) / 112)
    s.fill(e(119, 33) < 1, hexc('e2f4ee'), .85, lit=False); s.fill(e(112, 30) < 1, hexc('2c7d8c'), lit=False); wall = (d < 1) & (e(80, 18.6, 7) > 1); w1 = np.sin(a * 22 + d * 16)
    s.fill(wall & (w1 > .2), hexc('58a8b0'), lit=False); s.fill(wall & (w1 > .82), hexc('eafaf4'), lit=False); s.fill(wall & (s.Y < cy - 6), hexc('123c4a'), .28, lit=False)
    s.fill(e(80, 18.6, 7) < 1, hexc('0f3040'), lit=False); s.fill(e(58, 12.4, 8.6) < 1, hexc('0b2433'), lit=False); s.fill((e(80, 18.6, 7) < 1) & (s.noise(12, 1, 2, seed=611) > .62) & (s.Y.astype(int) % 2 == 0), hexc('3d8090'), .7, lit=False)
    pts = [(cx + 56 * np.cos(i / 17 * 2 * np.pi + .2), cy + 8 + 12 * np.sin(i / 17 * 2 * np.pi + .2)) for i in range(17)]; s.fill(s.line(pts + pts[:1], 1), hexc('f0deae'), lit=False)
    for i, (x, y) in sorted(enumerate(pts), key=lambda v: v[1][1]):
        q = .9 + (y - cy) / 40; s.fill(s.poly([(x - 5 * q, y - 1.4), (x + 5 * q, y - 1.4), (x + 4 * q, y + 1.8), (x - 4 * q, y + 1.8)]), hexc('3a78a8' if i % 2 else 'd0503e'), lit=False); s.fill(s.rect(x - 2 * q, y - 4, x + 1.6 * q, y - 1.2), hexc('f8f6ea'), lit=False); s.glowfill(s.rect(x - .5, y - 5.4, x + .8, y - 4.2), hexc('ffc870'), 1.2)
    for i in range(7):  # 두 줄로 선 배: 멀수록 작게
        q = (i / 6) ** 1.35; y = 27 + q * 66; L = 17 + q * 52
        destroyer(s, 92 - q * 62, y, L, 1, .5 * (1 - q), None, 'kr' if i > 4 else None); destroyer(s, 318 + q * 62, y, L, -1, .5 * (1 - q), None, 'cn' if i > 4 else None, hull='8d999c', top='b2bcbb')
    heli(s, 196, 26, .62, '3a5058', 1); fog(s, 74, 4, .22, 613); return s

@scene
def carrier_dusk():
    """한라함 뒤쪽 갑판의 저녁: 구조 준비물, 난간에 선 한 사람, 구름 도장의 하얀 배 셋"""
    s = Scene('yeld', 615); s.sky(horizon=46, cloud_y=(10, 28)); s.glowfill(s.disc(318, 47, 10) & (s.Y < 47), hexc('ffe0a4'), 1.3); water(s, 47, H, 615, .5)
    for i in range(16): y = 48 + i * 1.8; w = 5 + i * 1.4; s.fill(s.rect(318 - w, y, 318 + w, y + 1), hexc('ffd294'), .6, lit=False)
    destroyer(s, 34, 51, 60, 1, .45, None, None, hull='c8cfcc', top='e4e8e4'); destroyer(s, 386, 50, 46, -1, .5, None, None, hull='c8cfcc', top='e4e8e4')
    cloudship(s, 116, 60, 84, 1, '3', .1); cloudship(s, 214, 57, 74, 1, '5', .18); cloudship(s, 296, 55, 64, 1, '6', .28); fog(s, 50, 3, .35, 616)
    deck(s, 76, '5c5f62', 617, stripe=1.9); rail(s, 77, 0, W, 13, 'd8c4ac', 22)
    fig(s, 176, 90, 2.75, **TAE, sword=True)
    for x, y in ((38, 92), (54, 94), (46, 86)): s.fill(np.abs(np.hypot((s.X - x) / 1.7, s.Y - y) - 4) < 1.2, hexc('e0b878')); s.fill(np.hypot((s.X - x) / 1.7, s.Y - y) < 1.8, hexc('8a6a44'))   # 감아 둔 밧줄
    for i in range(3): s.fill(s.rect(256 + i * 22, 84 - (i % 2) * 2, 274 + i * 22, 97), hexc('8a6a48')); s.fill(s.rect(256 + i * 22, 82 - (i % 2) * 2, 274 + i * 22, 86), hexc('a8b2b2')); s.fill(s.rect(256 + i * 22, 90, 274 + i * 22, 91), hexc('6a4c32'))  # 담요 상자
    for x in (100, 346): s.fill(s.rect(x, 74, x + 2, 95), hexc('3a3c40')); s.fill(s.rect(x - 4, 70, x + 6, 76), hexc('2a2c30')); s.glowfill(s.rect(x - 3, 71, x + 5, 75), hexc('ffd890'), 1.3); s.lamps.append((x + 1, 74, 60, hexc('ffc878'), .8))
    fig(s, 372, 95, 2.3, hair='1c1c22', coat='e07a34', arm='out'); fig(s, 14, 99, 2.4, hair='1c1c22', coat='3a5068'); return s

@scene
def white_boat_dusk():
    """하얀 배 위의 저녁: 의자 하나, 파라솔 하나, 얼음 통 하나. 물결을 거슬러 오는 종이배"""
    s = Scene('yeld', 621); s.sky(horizon=44, cloud_y=(8, 26)); s.glowfill(s.disc(92, 45, 11) & (s.Y < 45), hexc('ffe0a4'), 1.3); water(s, 45, H, 621, .6)
    for i in range(24): y = 46 + i * 2.2; w = 5 + i * 1.5; s.fill(s.rect(92 - w, y, 92 + w, y + 1), hexc('ffd294'), .55, lit=False)
    for x, L, d, f_ in ((176, 30, 1, .5), (206, 26, 1, .55), (238, 30, -1, .5), (268, 34, 1, .5), (304, 28, -1, .55), (344, 36, -1, .5), (384, 30, -1, .5)): destroyer(s, x, 47, L, d, f_, None, None, wake=False)
    fog(s, 46, 3, .5, 622)
    s.fill(s.poly([(150, 76), (W, 70), (W, H), (138, H)]), hexc('f4ede2')); s.fill(s.poly([(150, 76), (W, 70), (W, 73), (149, 79)]), hexc('ffffff')); s.fill(s.poly([(118, 82), (150, 76), (140, H), (106, H)]), hexc('d8d0c8')); [s.fill(s.line([(158 + i * 22, 77 - i * .5), (142 + i * 27, H)]), hexc('d6c4ae'), .8) for i in range(13)]
    for x in range(160, 410, 26): s.fill(s.rect(x, 63 - (x - 150) * .02, x + 1, 76 - (x - 150) * .02), hexc('e8ecea'))
    s.fill(s.line([(152, 64), (W, 58)], 1) | s.line([(152, 69), (W, 63)], 1), hexc('f4f6f2'))
    s.fill(s.rect(266, 30, 268, 90), hexc('d8d0c4')); s.fill(s.poly([(226, 36), (267, 20), (308, 36)]), hexc('f07a34')); s.fill(s.poly([(246, 28), (267, 20), (260, 36), (240, 36)]) | s.poly([(267, 20), (288, 28), (294, 36), (274, 36)]), hexc('fff0dc')); s.fill(s.rect(226, 36, 308, 38), hexc('c85a24'))
    s.fill(s.poly([(224, 92), (228, 76), (250, 84), (252, 92)]), hexc('b98f5e')); s.fill(s.poly([(226, 78), (230, 74), (252, 82), (250, 86)]), hexc('f4ede2')); fig(s, 238, 90, 2.7, **HAN)
    s.fill(s.rect(286, 80, 300, 92), hexc('b8c8cc')); s.fill(s.rect(285, 79, 301, 81), hexc('e8f0f0')); [s.fill(s.rect(287 + i * 4, 76 + i % 2, 290 + i * 4, 80), hexc('eafaff'), lit=False) for i in range(3)]; s.fill(s.rect(294, 70, 296, 79), hexc('3a7a5a'))
    s.fill(s.rect(312, 84, 330, 86), hexc('b98f5e')); s.fill(s.rect(316, 86, 318, 94) | s.rect(325, 86, 327, 94), hexc('8a6641')); s.fill(s.rect(314, 78, 328, 84), hexc('fbf8ee')); s.fill(s.rect(316, 76, 324, 78), hexc('6a4030'))
    paperboat(s, 76, 87, 1.7); [s.fill(np.abs(((s.X - 76) / (18 + i * 9)) ** 2 + ((s.Y - 88) / (2.6 + i * 1.6)) ** 2 - 1) < .18, hexc('fff0d8'), .55 - i * .2, lit=False) for i in range(2)]; return s

def paperboat(s, x, y, k=1.0, col='fffdf6'):
    s.fill(s.poly([(x - 8 * k, y - 4 * k), (x + 8 * k, y - 4 * k), (x + 5 * k, y), (x - 5 * k, y)]), hexc(col), lit=False); s.fill(s.poly([(x - 3.6 * k, y - 4 * k), (x, y - 9 * k), (x + 3.6 * k, y - 4 * k)]), hexc(col), lit=False); s.fill(s.poly([(x, y - 9 * k), (x + 3.6 * k, y - 4 * k), (x, y - 4 * k)]), hexc('d4d8dc'), lit=False); s.fill(s.poly([(x + .6 * k, y - 4 * k), (x + 8 * k, y - 4 * k), (x + 5 * k, y), (x, y)]), hexc('e2e4e4'), lit=False)

@scene
def mast_night():
    """마스트 꼭대기의 바둑: 발밑으로 동쪽 일곱, 서쪽 일곱 군함의 불, 한가운데의 검은 구멍"""
    s = Scene('yeln', 625); s.sky(horizon=30, cloud_y=(8, 20)); water(s, 31, H, 625, .16); fog(s, 32, 3, .5, 626)
    cx, cy = 268, 62; e = lambda a, b, dy=0: ((s.X - cx) / a) ** 2 + ((s.Y - cy - dy) / b) ** 2; a = np.arctan2((s.Y - cy) / 20, (s.X - cx) / 66)
    s.fill(e(70, 22) < 1, hexc('4a8a96'), .55, lit=False); s.fill(e(66, 20) < 1, hexc('0e3440'), lit=False); s.fill((e(66, 20) < 1) & (np.sin(a * 20 + np.hypot((s.X - cx) / 66, (s.Y - cy) / 20) * 12) > .62), hexc('2f6c78'), .9, lit=False); s.fill(e(46, 12, 4) < 1, hexc('030a12'), lit=False)
    for i in range(6): x, y = cx - 30 + i * 12, cy + 4 + 7 * np.sin(i * 2.1); s.glowfill(s.rect(x, y, x + 2, y + 1), hexc('ffc070'), 1.2)
    for i in range(7):
        q = (i / 6) ** 1.3; y = 34 + q * 56; L = 14 + q * 40
        for d, x in ((1, 186 - q * 34), (-1, 346 + q * 44)): destroyer(s, x, y, L, d, .1, None, None, hull='1c3440', top='2a4854', wake=False, lamps=True); streak(s, x + 6 * d, y + 2, 2 + q * 5, 4)
    s.fill(s.poly([(88, 72), (100, 72), (106, H), (82, H)]) & ((s.X.astype(int) + s.Y.astype(int)) % 4 < 3), hexc('6a7e86')); s.fill(s.poly([(26, 70), (166, 70), (166, 75), (26, 75)]), hexc('8a9ca2')); s.fill(s.rect(26, 74, 166, 76), hexc('3e4e56')); s.fill(s.line([(26, 75), (84, 100)], 1) | s.line([(166, 75), (104, 100)], 1), hexc('6a7e86')); s.fill(s.rect(94, 18, 96, 71), hexc('8a9ca2'))
    s.glowfill(s.disc(95, 17, 2), hexc('ff5a3a'), 1.6); s.lamps.append((95, 17, 30, hexc('ff6a4a'), .6)); s.fill(s.rect(70, 38, 120, 40), hexc('7a8c92')); s.fill(s.disc(95, 32, 5), hexc('c8d4d4'))
    sit(s, 62, 71, 2.6, HAN); sit(s, 130, 71, 2.6, LIN, face=-1); pony(s, 130, 78.5, 2.6, lean=-1.0)
    s.fill(s.poly([(84, 68), (108, 68), (111, 71), (81, 71)]), hexc('d8b070')); r = rnd(4); [s.fill(s.rect(85 + r.uniform(0, 21), 68 + r.uniform(0, 2), 86.4 + r.uniform(0, 21), 69.4), hexc('16181c' if i % 2 else 'fbfbf4'), lit=False) for i in range(9)]
    for i in range(3): s.fill(np.abs(np.abs(s.X - 96) + np.abs(s.Y - 62) * 1.4 - 22 - i * 3) < .5, hexc('7ad0e8'), .4 - i * .1, lit=False)   # 접힌 공간
    s.lamps.append((96, 64, 60, hexc('ffd8a0'), 1.0)); return s

def sit(s, x, y, k, who, face=1):
    """난간에 걸터앉은 사람: 다리가 아래로 늘어진다. y는 앉은 자리"""
    for dx in (.1, 1.1): s.fill(s.rect(x + dx * k * face, y - .4 * k, x + (dx + .95) * k * face, y + 3.2 * k) if face > 0 else s.rect(x - (dx + .95) * k, y - .4 * k, x - dx * k, y + 3.2 * k), hexc(who['legs']))
    fig(s, x, y + 3.0 * k, k, **who); s.fill(s.rect(x - 1.4 * k, y, x + 1.4 * k, y + 3.0 * k), hexc(who['legs']), 0)

@scene
def fog_boats():
    """새벽 세 시 반, 벽처럼 선 안개 앞의 구조정들. 한 사람은 물 위에 서 있고 한 사람은 허공에 앉아 있다"""
    s = Scene('fogn', 631); s.t = dict(s.t, stars=26); s.sky(horizon=20, cloud_y=(4, 10)); water(s, 66, H, 631, .4)
    n = s.noise(46, 9, 4, seed=632); top = 14 + 9 * np.sin(s.X / 47 + 1) + 5 * np.sin(s.X / 19) + n * 8; m = (s.Y > top) & (s.Y < 70)
    s.fill(m, s.vgrad([(8, hexc('4d7074')), (40, hexc('7a9c9a')), (70, hexc('a4beb6'))]), lit=False)
    for i in range(9): y0 = 20 + i * 5.4; w = y0 + 2.6 * np.sin(s.X / 31 + i * 1.7) + 1.2 * np.sin(s.X / 11 + i); s.fill(m & (np.abs(s.Y - w) < .9 + .4 * (i % 2)) & (s.noise(30, 3, 2, seed=640 + i) > .46), hexc('d8ebe2' if i % 2 else '55797c'), .55, lit=False)
    s.fill(m & (s.noise(26, 12, 3, seed=633) > .58), hexc('c6dcd2'), .35, lit=False); s.fill(m & (np.abs(s.Y - top) < 2.4), hexc('d8ebe2'), .4, lit=False); fog(s, 67, 4, .8, 634)
    for x, y, k, d in ((32, 76, .85, 1), (84, 73, .72, 1), (330, 73, .72, -1), (380, 76, .85, -1)): rib(s, x, y, k, d, n=2, hz=.22)
    for x, y, k, d in ((66, 94, 1.3, 1), (350, 94, 1.3, -1)): rib(s, x, y, k, d, n=2)
    rib(s, 206, 97, 1.75, 1, crew=(lambda x, y: ver(s, x - 6, y, 2.0), lambda x, y: fig(s, x - 5, y, 2.1, **TAE, sword=True), lambda x, y: fig(s, x + 0, y, 2.15, **HAN)), n=0)
    baek(s, 128, 84, 2.2); [s.fill(np.abs(((s.X - 128) / (11 + i * 8)) ** 2 + ((s.Y - 84.6) / (1.8 + i * 1.3)) ** 2 - 1) < .22, hexc('d8f0e8'), .8 - i * .3, lit=False) for i in range(3)]
    yuan(s, 286, 85, 2.0); s.glowfill(s.disc(291.6, 59, 2.6), hexc('fbfdff'), 2.0); s.lamps.append((292, 60, 56, hexc('f4fbff'), 1.2)); s.fill(poly_rel(s, 284, 87, .9, -1, [(-15, -3), (14, -3.4), (18, -6), (14, 1), (-14, 1)]), hexc(WARM) * .85, lit=False)
    lin(s, 246, 63, 1.9, -1.0); [s.fill(np.abs(np.abs(s.X - 247) * .5 + np.abs(s.Y - 60) - 9 - i * 2.4) < .5, hexc('9ae4f4'), .5 - i * .15, lit=False) for i in range(3)]
    fog(s, 90, 4, .2, 635); return s

# ================================================================ 함정 안
def rivets(s, m, step=7, col='8ea4a6', k=.7): s.fill(m & (s.X.astype(int) % step == 2) & (s.Y.astype(int) % step == 2), hexc(col), k)

def porthole(s, x, y, r=6, sky=('9bbac4', '4f8b90'), glow=0):
    s.fill(s.disc(x, y, r + 1.8), hexc('b8c4c0')); m = s.disc(x, y, r); s.fill(m & (s.Y < y + r * .2), hexc(sky[0]), lit=False); s.fill(m & (s.Y >= y + r * .2), hexc(sky[1]), lit=False); s.fill(s.disc(x - r * .4, y - r * .5, r * .25), hexc('ffffff'), .6, lit=False)
    if glow: s.lamps.append((x, y, r * 6, hexc(sky[0]), glow))

@scene
def deck_blankets():
    """해 뜨는 갑판의 백서른한 명: 똑같은 회색 담요, 똑같은 종이컵. 양 끝에서 머릿수를 세는 장교 둘"""
    s = Scene('yel', 641); s.t = dict(s.t, sky=[(0, '6a88a8'), (20, 'b0b4bc'), (36, 'f0c8a0'), (46, 'ffe6b8')], glow=(96, 40, 'ffe0a8', .6), amb=.95, ambc=(1.03, .98, .93), sea=('235360', '5e9094', 'ffe6c0'))
    s.sky(horizon=42, cloud_y=(8, 22)); s.glowfill(s.disc(96, 41, 9) & (s.Y < 42), hexc('fff2c8'), 1.4); water(s, 42, 60, 641, .6); fog(s, 42, 3, .5, 642)
    for x, d in ((22, 1), (164, -1), (236, 1)): destroyer(s, x, 46, 34, d, .5, None, None, wake=False)
    deck(s, 54, '6f7e80', 643, stripe=-1.7); rail(s, 55, 0, 300, 10, 'e4ece6', 20)
    # 섬처럼 선 함교
    s.fill(s.poly([(306, 70), (312, 8), (398, 8), (404, 70)]), hexc('8e9ea4')); s.fill(s.poly([(382, 70), (380, 8), (398, 8), (404, 70)]), hexc('74858c')); s.fill(s.rect(314, 18, 384, 26), hexc('21323a')); [s.fill(s.rect(x, 18, x + 1.4, 26), hexc('a4b4b8')) for x in range(326, 384, 12)]; s.fill(s.rect(310, 28, 400, 30), hexc('c4d0d0')); s.fill(s.rect(330, 44, 350, 70), hexc('3a4a52')); digit(s, 360, 36, '6', 5, hexc('f2f5f0')); s.fill(s.rect(340, 0, 342, 8) | s.rect(332, 3, 350, 4), hexc('8e9ea4')); s.glowfill(s.rect(334, 40, 346, 42), hexc('ffd890'), 1.0)
    r = rnd(641); hairs = ['1c1a20', '3a2a22', '5a4030', '8a8a90', 'c8c8cc', '26262e']
    for j, (y, k, x0, x1, st) in enumerate(((64, .95, 20, 300, 11), (74, 1.35, 12, 312, 16.5), (86, 1.85, 74, 330, 23))):
        for i, x in enumerate(np.arange(x0, x1, st)): blanket(s, x + r.uniform(-2, 2) + j * 3, y + r.uniform(-1, 1), k, hairs[int(r.integers(6))], cup=j > 0, col=['98a4a6', 'a4aeae', '8f9b9e'][int(r.integers(3))])
    fig(s, 18, 96, 2.7, arm='out', **NAVK); s.fill(s.rect(14, 69.4, 22, 71.6), hexc('24384a')); fig(s, 392, 97, 2.7, **NAVC); s.fill(s.rect(388, 70.4, 396, 72.6), hexc('fbfbf8')); s.fill(s.rect(382, 82, 388, 89), hexc('b98f5e')); s.fill(s.rect(383, 83, 387, 88), hexc('fdfbf4'))
    hs(s, 50, 100, 2.8, arm='out'); fig(s, 346, 99, 2.8, **TAE, sword=True); fig(s, 366, 98, 2.85, **HAN); s.lamps.append((96, 44, 220, hexc('ffd8a0'), .35)); return s

@scene
def ship_briefing():
    """나란히 놓인 텔레비전 두 대, 같은 자막. 책상 위에는 나라마다 온 것"""
    s = Scene('hold', 645); s.t = dict(s.t, amb=.8, wall='7d9496', wall2='62787c', floor='5a696a', ceil='34464c'); s.room(bx0=84, bx1=326, by0=9, by1=62, windows=0, floor_kind='tiles'); rivets(s, s.rect(84, 9, 326, 57))
    for x in (100, 310): porthole(s, x, 26, 7, ('b8d4d8', '4f8b90'), .5)
    for i, (x, c1, c2) in enumerate(((130, '2f5a9a', '7ab0e0'), (212, 'a83232', 'f0b070'))):
        s.fill(s.rect(x - 3, 12, x + 71, 50), hexc('1a2228')); m = s.rect(x, 15, x + 68, 47); s.glowfill(m, hexc(c2) * .75, .35); s.fill(s.rect(x, 33, x + 68, 47) & (s.noise(9, 1.4, 2, seed=645 + i) > .5), hexc('3a7a88'), .8, lit=False); s.fill(s.rect(x, 30, x + 68, 36), hexc('2a6070'), lit=False)
        boat(s, x + 24, 38, .85, 1, 'b8443a' if i else '2f6a9a', lamps=False, seed=i); rib(s, x + 50, 40, .8, -1, lamp=False); s.glowfill(s.rect(x, 40, x + 68, 47), hexc(c1), .5); s.fill(s.rect(x + 5, 42, x + 62, 43.4) | s.rect(x + 5, 44.6, x + 46, 45.8), hexc('ffffff'), .95, lit=False); s.glowfill(s.rect(x + 3, 17, x + 13, 20), hexc('ff4a3a'), .8); s.lamps.append((x + 34, 32, 70, hexc(c2), .5))
    s.pendant(205, 0, 5, 90, .7)
    # 긴 탁자 위의 상자들
    s.fill(s.rect(70, 74, 340, 78), hexc('b8a888')); s.fill(s.rect(74, 78, 336, 92), hexc('6a5a48')); s.fill(s.rect(74, 78, 336, 80), hexc('4e4236'))
    s.fill(s.rect(86, 60, 118, 74), hexc('5a6a78')); s.fill(s.rect(86, 60, 118, 63), hexc('8a9aa6')); s.fill(s.rect(94, 65, 110, 70), hexc('f4f4ee')); [s.fill(s.rect(a, 56, a + 5, 57.4) | s.rect(a + 2, 57, a + 3, 60), hexc('22282e')) for a in (88, 98, 108)]  # 드론 상자
    s.fill(s.rect(128, 62, 156, 74), hexc('8a6a48')); s.fill(s.rect(128, 62, 156, 64), hexc('b08a60')); [s.glowfill(s.disc(133 + i * 6, 61, 2.6), hexc('a8d8f0'), .5) for i in range(4)]; s.fill(s.rect(138, 67, 147, 71), hexc('c83a34'))                      # 제설용 마석
    for i in range(5): s.fill(s.rect(170, 70 - i * 3.4, 204, 73.4 - i * 3.4), hexc(['c4cacb', 'aeb8ba'][i % 2])); s.fill(s.rect(182, 70.6 - i * 3.4, 189, 72.6 - i * 3.4), hexc('fff6d8'))                                                          # 담요마다 쪽지
    for i in range(5): s.fill(s.poly([(222 + i * 7, 74), (224 + i * 7, 67), (233 + i * 7, 68), (231 + i * 7, 74)]), hexc('f8f6ee')); s.fill(s.line([(224 + i * 7, 67), (228 + i * 7, 71), (233 + i * 7, 68)], 1), hexc('b8b4a8'))                      # 우려 다섯 통
    s.fill(s.rect(278, 64, 304, 74), hexc('f4f4f0')); s.fill(s.rect(288, 66, 294, 72) | s.rect(285, 68, 297, 70), hexc('d84a4a')); s.fill(s.rect(286, 61, 296, 64), hexc('c8c8c4'))                                                                      # 의사의 가방
    s.fill(s.rect(312, 68, 330, 74), hexc('2a3238')); s.fill(s.line([(326, 68), (329, 56)], 1), hexc('2a3238')); s.glowfill(s.rect(314, 70, 319, 72), hexc('ffb060'), 1.0)                                                                               # 무전기
    hs(s, 44, 99, 3.0); ver(s, 372, 99, 3.0); fig(s, 172, 101, 2.9, **TAE, sword=True); fig(s, 232, 102, 2.95, **HAN); return s

@scene
def sickbay_night():
    """의무실의 밤: 불은 절반, 침대 여섯 개 가운데 하나만 찼다. 그 옆 의자에 앉은 사람"""
    s = Scene('hold', 647); s.t = dict(s.t, amb=.42, ambc=(.86, .96, 1.06), wall='8aa0a0', wall2='6a8084', floor='5c6c6e'); s.room(bx0=70, bx1=340, by0=8, by1=58, windows=0, floor_kind='tiles'); rivets(s, s.rect(70, 8, 340, 53), 9)
    for x in (112, 205, 298): porthole(s, x, 25, 7.5, ('16344a', '0c2030')); s.glowfill(s.rect(x - 3 + (x % 5), 27, x - 1 + (x % 5), 28), hexc('ffc070'), 1.0)
    for i, x in enumerate((92, 162, 232, 302)): s.fill(s.rect(x - 2, 40, x + 26, 42), hexc('c8d2d0')); s.fill(s.rect(x - 2, 42, x, 60) | s.rect(x + 24, 42, x + 26, 60), hexc('8a9a9c')); s.fill(s.rect(x, 50, x + 24, 56), hexc('dfe7e4')); s.fill(s.rect(x + 2, 46, x + 11, 51), hexc('f6f8f4')); s.fill(s.rect(x + 12, 49, x + 24, 56), hexc('8fb0b4'))
    s.fill(s.rect(8, 30, 48, 98), hexc('3e5056')); s.fill(s.rect(12, 34, 44, 98), hexc('b4c8c0')); s.fill(s.rect(12, 80, 44, 98), hexc('8a9c98')); s.lamps.append((28, 40, 60, hexc('e8f4e0'), .9)); fig(s, 30, 97, 2.9, **TAE)
    # 앞쪽 침대: 석고 다리를 매단 어부
    s.fill(s.rect(170, 78, 292, 88), hexc('e8eeea')); s.fill(s.rect(170, 86, 292, 90), hexc('a4b4b4')); s.fill(s.rect(172, 90, 175, 100) | s.rect(287, 90, 290, 100), hexc('8a9a9c')); s.fill(s.rect(166, 62, 170, 100), hexc('b4c2c2')); s.fill(s.rect(292, 70, 296, 100), hexc('b4c2c2'))
    s.fill(s.poly([(173, 78), (175, 70), (196, 70), (199, 78)]), hexc('fbfcf8')); s.fill(s.disc(189, 70.5, 5), hexc('c89a78')); s.fill(s.disc(188, 67.6, 5) & (s.Y < 68.4), hexc('1c1a1e')); s.fill(s.poly([(196, 79), (200, 71), (236, 70), (262, 76), (292, 79)]), hexc('7fa4aa')); s.fill(s.poly([(196, 79), (198, 75), (262, 78), (262, 80)]), hexc('a4c4c6'))
    s.fill(s.poly([(244, 71), (276, 56), (281, 61), (252, 77)]), hexc('fbfbf4')); s.fill(s.poly([(274, 57), (280, 50), (286, 54), (281, 61)]), hexc('fbfbf4')); s.fill(s.line([(272, 58), (272, 12)], 1) | s.rect(266, 11, 296, 13), hexc('c8d2d0')); s.fill(s.rect(294, 11, 296, 72), hexc('8a9a9c'))
    # 의자에 앉은 간병인, 협탁의 물컵
    s.fill(s.rect(134, 80, 154, 83) | s.rect(134, 66, 137, 83) | s.rect(135, 83, 137, 99) | s.rect(151, 83, 153, 99), hexc('5a6a6e')); fig(s, 146, 97, 3.1, **HSU); s.fill(s.rect(142.4, 75, 149.6, 77), hexc('f4f4ee'), lit=False); s.fill(s.poly([(140, 77), (152, 75), (152, 78), (140, 80)]), hexc('e8d8d0')); s.fill(s.rect(150, 76, 152, 78), hexc('c86a5a'))
    s.fill(s.rect(302, 80, 326, 100), hexc('6a7c80')); s.fill(s.rect(300, 78, 328, 81), hexc('a4b4b4')); s.fill(s.rect(308, 70, 314, 78), hexc('cfeaf0'), .9); s.fill(s.rect(308, 72, 314, 78), hexc('7ac0d4'), .8)
    s.fill(s.rect(318, 60, 320, 78), hexc('b8a070')); s.fill(s.poly([(312, 54), (326, 54), (329, 62), (309, 62)]), hexc('f0b060')); s.glowfill(s.rect(310, 61, 328, 63), hexc('ffe4a8'), 1.4); s.lamps.append((312, 66, 150, hexc('ffc880'), 1.25)); s.lamps.append((190, 60, 80, hexc('ffc880'), .35)); return s

@scene
def white_boat_night():
    """하얀 배의 밤: 등불 하나, 펼친 책, 종이 위에 떠오른 녹슨 글씨. 멀리 함대의 불"""
    s = Scene('yeln', 651); s.t = dict(s.t, moon=(60, 13, 6)); s.sky(horizon=44, cloud_y=(8, 24)); water(s, 45, H, 651, .14); streak(s, 60, 48, 11, 16, 'dfe8e8', .5)
    for x, L, d in ((146, 30, 1), (178, 26, 1), (206, 30, 1), (246, 30, -1), (282, 34, -1), (318, 28, -1), (356, 36, -1), (392, 30, -1)): destroyer(s, x, 47, L, d, .2, None, None, hull='1c3440', top='2a4854', wake=False, lamps=True)
    fog(s, 47, 3, .35, 652)
    s.fill(s.poly([(150, 76), (W, 70), (W, H), (138, H)]), hexc('8e9698')); s.fill(s.poly([(150, 76), (W, 70), (W, 73), (149, 79)]), hexc('b4bcbc')); s.fill(s.poly([(118, 82), (150, 76), (140, H), (106, H)]), hexc('78848a')); [s.fill(s.line([(158 + i * 22, 77 - i * .5), (142 + i * 27, H)]), hexc('6e7678'), .8) for i in range(13)]
    for x in range(160, 410, 26): s.fill(s.rect(x, 63 - (x - 150) * .02, x + 1, 76 - (x - 150) * .02), hexc('c8d4d4'))
    s.fill(s.line([(152, 64), (W, 58)], 1) | s.line([(152, 69), (W, 63)], 1), hexc('dfe8e6')); s.fill(s.rect(342, 22, 344, 88), hexc('c8c4ba')); s.fill(s.poly([(338, 30), (343, 18), (348, 30), (346, 62), (340, 62)]), hexc('d86a30')); s.fill(s.poly([(343, 18), (346, 30), (345, 62), (343, 62)]), hexc('fff0dc'))   # 접은 파라솔
    s.fill(s.poly([(222, 94), (226, 76), (250, 84), (254, 94)]), hexc('a88050')); s.fill(s.poly([(224, 78), (228, 74), (254, 82), (252, 86)]), hexc('eee6da')); fig(s, 238, 92, 3.0, **HAN)
    s.fill(s.poly([(244, 82), (263, 78), (263, 90), (245, 93)]), hexc('6a4a34')); s.fill(s.poly([(263, 78), (282, 82), (281, 93), (263, 90)]), hexc('5a3c2a')); s.fill(s.poly([(246, 80), (263, 76), (263, 88), (247, 91)]), hexc('f0f4e6') * .92, lit=False); s.fill(s.poly([(263, 76), (280, 80), (279, 91), (263, 88)]), hexc('d4e2d4') * .92, lit=False); s.fill(s.line([(263, 76), (263, 88)], 1), hexc('7a8a84'), lit=False)
    for i in range(4): s.fill(s.line([(249, 82.6 + i * 2.2), (260, 80 + i * 2.2)], 1) | s.line([(266, 80 + i * 2.2), (277, 82.6 + i * 2.2)], 1), hexc('7ab8a4'), .8, lit=False)
    glyph = ['01110 10001 11111 10001 11111', '11111 10101 11111 00100 11111', '11111 00100 11111 10001 11111', '10101 11111 10101 11111 00100', '11111 10001 10101 10001 11111', '00100 11111 01010 11111 10001']; r = rnd(9)
    for i in range(9):  # 종이 위로 떠오르는 네모난 푸른 녹 글씨
        x, y, k = 246 + i % 3 * 12 + r.uniform(-2, 2), 66 - (i // 3) * 13 + r.uniform(-2, 2), 1.0 - (i // 3) * .2; m = np.zeros((H, W), bool)
        for gy, row in enumerate(glyph[i % 6].split()):
            for gx, c in enumerate(row):
                if c == '1': m |= s.rect(int(x) + gx * 1.5, int(y) + gy * 1.6, int(x) + gx * 1.5 + 1.5, int(y) + gy * 1.6 + 1.6)
        s.glowfill(m, hexc(['5ae0b8', '46c8a4', '8af0d4'][i % 3]) * k, .5)
    s.lamps.append((262, 70, 54, hexc('6ae0c0'), .55)); s.fill(s.rect(288, 82, 312, 84), hexc('a88050')); s.fill(s.rect(292, 84, 294, 94) | s.rect(306, 84, 308, 94), hexc('7a5a38')); s.fill(s.rect(296, 72, 304, 82), hexc('5a4a38')); s.glowfill(s.rect(297.4, 74, 302.6, 80), hexc('ffd080'), 1.3); s.lamps.append((300, 76, 96, hexc('ffb868'), .62)); return s

# ================================================================ 게이트 안
def tentacle(s, pts, r0, r1=1.0, col='4d7f86', suck=1, hi=True):
    """가늘어지는 다리: 점을 지나는 곡선을 따라 원을 찍고, 밑면에 빨판"""
    P = [np.array(p, float) for p in pts]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; path = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1:i + 3]; n = max(4, int(np.hypot(*(c - b)) / 1.6))
        for t in np.linspace(0, 1, n, endpoint=False): path.append(.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3))
    path.append(P[-2]); n = len(path); body = np.zeros((H, W), bool); top = body.copy(); dots = body.copy(); low = body.copy()
    for i, (x, y) in enumerate(path):
        r = r0 + (r1 - r0) * i / n; x2, y2 = path[min(i + 1, n - 1)]; dx, dy = x2 - x, y2 - y; q = np.hypot(dx, dy) or 1; nx, ny = -dy / q, dx / q
        if ny > 0: nx, ny = -nx, -ny
        body |= s.disc(x, y, r); top |= s.disc(x + nx * r * .45, y + ny * r * .45, r * .5); low |= s.disc(x - nx * r * .6, y - ny * r * .6, r * .5)
        if suck and i % max(3, int(r * 1.7)) == 0 and r > 1.3: dots |= s.disc(x - nx * r * .55, y - ny * r * .55, max(.7, r * .28))
    s.fill(body, hexc(col)); s.fill(low, hexc(col) * .72); 
    if hi: s.fill(top, hexc(col) * 1.28)
    s.fill(dots, hexc('d8e8dc')); return body

def general(s, x, y, k, back=True, hat=True, kneel=False, col='22323e', cape=True):
    """안개의 장군: 챙 모자, 낡은 해군 외투, 견장"""
    q = k; h = 0 if not kneel else 2.6 * k
    s.fill(s.poly([(x - 2.6 * q, y), (x - 2.2 * q, y - 7 * q + h), (x + 2.2 * q, y - 7 * q + h), (x + 2.6 * q, y)]), hexc(col)); s.fill(s.poly([(x + .3 * q, y), (x + .3 * q, y - 7 * q + h), (x + 2.2 * q, y - 7 * q + h), (x + 2.6 * q, y)]), hexc(col) * .78)
    s.fill(s.rect(x - 2.7 * q, y - 7.3 * q + h, x - 1.1 * q, y - 6.6 * q + h) | s.rect(x + 1.1 * q, y - 7.3 * q + h, x + 2.7 * q, y - 6.6 * q + h), hexc('c8a24a')); s.fill(s.rect(x - 2.4 * q, y - 3.7 * q + h * .6, x + 2.4 * q, y - 3.2 * q + h * .6), hexc('8a6a34'))
    s.fill(s.disc(x, y - 8.2 * q + h, 1.2 * q), hexc('8a9a98' if back else 'b4c4bc'))
    if back: s.fill(s.rect(x - 1.2 * q, y - 9 * q + h, x + 1.2 * q, y - 7.4 * q + h), hexc('c4d0cc'))
    else: s.glowfill(s.rect(x - .8 * q, y - 8.4 * q + h, x - .2 * q, y - 8 * q + h) | s.rect(x + .3 * q, y - 8.4 * q + h, x + .9 * q, y - 8 * q + h), hexc('d8fff0'), 1.0)
    if hat: s.fill(s.poly([(x - 1.9 * q, y - 9 * q + h), (x - 2.1 * q, y - 10.4 * q + h), (x + 2.1 * q, y - 10.4 * q + h), (x + 1.9 * q, y - 9 * q + h)]), hexc('e4ebe4')); s.fill(s.rect(x - 1.7 * q, y - 9.2 * q + h, x + 1.7 * q, y - 8.7 * q + h), hexc('1a262e')); s.fill(s.rect(x - .4 * q, y - 10 * q + h, x + .4 * q, y - 9.2 * q + h), hexc('d8b050'))

def inner(s, seed, base=51):
    """위와 아래가 똑같은 안개"""
    s.sky(horizon=base, clouds=False)
    for i, (y, h, k) in enumerate(((12, 7, .5), (26, 6, .55), (38, 5, .6), (base, 5, .9), (base + 13, 5, .55), (base + 26, 6, .45), (base + 40, 7, .35))): fog(s, y, h, k, seed + i)
    s.fill((np.abs(s.Y - base) < .6), hexc('ffffff'), .35, lit=False)

@scene
def inner_sea():
    """게이트 안쪽: 위아래가 똑같은 바다, 자로 그은 거품의 선, 그 너머에서 나오는 쇠배"""
    s = Scene('inner', 655); inner(s, 655, 46); ironship(s, 232, 60, 226, -1)
    m = s.rect(0, 60, W, 90); ref = np.roll(s.rgb[::-1], 0, 0); src = s.rgb.copy()   # 물에 비친 배
    for y in range(60, 92): s.rgb[y] = np.where((np.abs(s.X[y] - 232) < 124)[:, None], src[max(0, 119 - y)] * .5 + src[y] * .5, s.rgb[y])
    s.fill(m & (s.noise(20, 1.4, 2, seed=656) > .6) & (s.Y.astype(int) % 2 == 0), hexc('eef8f0'), .45, lit=False)
    r = rnd(657)
    for i in range(13):  # 배 둘레를 떠다니는 글자 비슷한 것
        x, y = 128 + i * 17 + r.uniform(-4, 4), 14 + 6 * np.sin(i * 1.4) + r.uniform(-2, 2); q = r.uniform(3, 4.6); s.fill((s.rect(x, y, x + q, y + 1) | s.rect(x + q * .4, y, x + q * .4 + 1, y + q) | s.rect(x, y + q, x + q, y + q + 1)) & (r.random((H, W)) > .1), hexc('fbfff8'), .85, lit=False)
    fog(s, 58, 3, .55, 658); s.fill((np.abs(s.Y - 72.5 - .5 * np.sin(s.X / 9)) < 1.0), hexc('ffffff'), .95, lit=False); s.fill((np.abs(s.Y - 74.6) < 1) & (s.noise(5, 1, 1, seed=659) > .5), hexc('f4fff8'), .8, lit=False)
    destroyer(s, 74, 94, 112, 1, .0, None, 'kr'); destroyer(s, 338, 94, 112, -1, .0, None, 'cn', hull='8d999c', top='b2bcbb'); fog(s, 97, 4, .25, 660); return s

@scene
def ghost_deck():
    """이름 없는 쇠배의 갑판: 백 년 닦은 바닥, 뱃머리의 모자 쓴 등, 배를 붙든 여덟 다리"""
    s = Scene('inner', 661); inner(s, 661, 44); vx, vy = 205, 40
    s.fill(s.poly([(-10, H), (182, 55), (205, 49), (228, 55), (420, H)]), hexc('8c8674')); F = s.poly([(-10, H), (182, 55), (205, 49), (228, 55), (420, H)])
    for i in range(-11, 12): s.fill(s.line([(vx + i * 2.1, 52), (vx + i * 21, H)]) & F, hexc('6a6556'), .7)
    s.fill(F & (s.noise(16, 3, 2, seed=662) > .62), hexc('a49d88'), .5); s.fill(s.line([(-10, 100), (182, 54), (205, 48), (228, 54), (420, 100)], 2), hexc('3a484c'))
    for t in np.linspace(.04, .96, 9):   # 양쪽 난간
        for sg in (-1, 1): q = t ** 1.5; x = 205 + sg * (22 + q * 176); y = 54 + q * 44; h = 7 + q * 17; s.fill(s.rect(x, y - h, x + 1 + q, y), hexc('50605f'))
    for hh in (1.0, .55): s.fill(s.line([(205 - 198, 98 - 24 * hh), (183, 54 - 7 * hh), (205, 48 - 6 * hh), (227, 54 - 7 * hh), (205 + 198, 98 - 24 * hh)], 1), hexc('6e807e'))
    s.glowfill(F & (np.hypot((s.X - 205) / 2.6, s.Y - 58) < 11) & (s.X.astype(int) % 5 == 0), hexc('5ae0c8'), .9); s.lamps.append((205, 60, 60, hexc('5ae0c8'), .5))
    # 돛대(왼쪽)와 굴뚝(오른쪽)
    s.fill(s.rect(62, 0, 72, 90), hexc('4a585a')); s.fill(s.rect(68, 0, 72, 90), hexc('364244')); s.fill(s.rect(30, 14, 108, 18), hexc('4a585a')); s.fill(s.rect(30, 17, 108, 18.4), hexc('2e393b')); s.fill(s.line([(66, 4), (190, 52)], 1) | s.line([(66, 4), (8, 74)], 1) | s.line([(34, 18), (60, 86)], 1), hexc('4a585a')); s.fill(s.rect(56, 84, 78, 91), hexc('5c6c6c'))
    s.fill(s.poly([(318, 88), (322, 0), (366, 0), (372, 88)]), hexc('5a6a6c')); s.fill(s.poly([(350, 88), (350, 0), (366, 0), (372, 88)]), hexc('435254')); [s.fill(s.poly([(319, y), (370, y), (370, y + 2), (319, y + 2)]), hexc('7c8e8c')) for y in (22, 52, 78)]; rivets(s, s.poly([(318, 88), (322, 0), (366, 0), (372, 88)]), 6, '9aaca6')
    # 다리: 장군에게서 갈라져 난간·돛대·굴뚝을 붙든다
    C1, C2 = '4d8086', '427278'
    tentacle(s, [(200, 58), (168, 62), (128, 56), (84, 66), (60, 58), (56, 44), (72, 38), (80, 46), (70, 54)], 5.0, 1.6, C1); tentacle(s, [(198, 60), (160, 72), (112, 74), (60, 86), (22, 82), (6, 66)], 5.0, 2.0, C2); tentacle(s, [(212, 58), (244, 60), (286, 52), (322, 62), (352, 56), (374, 42), (362, 32), (340, 36)], 5.0, 1.6, C1); tentacle(s, [(214, 60), (252, 72), (300, 76), (350, 90), (392, 82), (408, 62)], 5.0, 2.0, C2)
    tentacle(s, [(202, 57), (180, 54), (158, 46), (146, 34), (154, 26), (162, 34)], 3.6, 1.0, C2); tentacle(s, [(210, 57), (230, 53), (252, 46), (262, 34), (254, 27), (247, 34)], 3.6, 1.0, C2)
    general(s, 205, 63, 3.2)
    fig(s, 158, 99, 2.7, **TAE, sword=True); fig(s, 182, 100, 2.8, **HAN); yuan(s, 118, 98, 2.6); baek(s, 252, 99, 2.6); lin(s, 284, 98, 2.6, -1.0); fog(s, 66, 4, .28, 667); fog(s, 20, 8, .35, 668); return s

@scene
def ghost_mess():
    """쇠배의 식당: 엎어 놓은 그릇 삼백 벌, 맨 끝에 마주 놓인 두 벌"""
    s = Scene('hold', 671); s.t = dict(s.t, amb=.56, wall='6f8a8c', wall2='516a6c', floor='6a5e4c', ceil='1e2e33'); s.room(bx0=150, bx1=260, by0=17, by1=52, windows=0, floor_kind='planks'); rivets(s, s.rect(0, 0, W, 52), 8, '8aa29e', .45)
    for t in (.12, .36, .62):   # 옆벽의 둥근 창: 진줏빛 안개
        for sg in (-1, 1): x = 205 + sg * (205 - t * 150); porthole(s, x, 33 + t * 3, 9 - t * 7.4, ('dcebe2', 'b4cac4'), .5)
    s.fill(s.rect(196, 24, 214, 52), hexc('2c3e42')); s.fill(s.rect(199, 27, 211, 52), hexc('46595c'))
    for cx0, cx1, w0, w1 in ((205, 205, 7, 58), (178, 34, 6, 62), (232, 376, 6, 62)):   # 세 줄의 긴 식탁
        s.fill(s.poly([(cx0 - w0, 56), (cx0 + w0, 56), (cx1 + w1, 100), (cx1 - w1, 100)]), hexc('a08058')); s.fill(s.poly([(cx1 - w1, 100), (cx1 + w1, 100), (cx1 + w1, H), (cx1 - w1, H)]), hexc('5a4430')); s.fill(s.line([(cx0, 56), (cx1, 100)], 1), hexc('7a6042'))
        for i in range(9):
            q = (i / 8) ** 1.7; y = 58 + q * 38; cx = cx0 + (cx1 - cx0) * q; w = w0 + (w1 - w0) * q; r_ = 1.4 + q * 7.4
            for sg in (-1, 1):
                x = cx + sg * w * .58
                if cx0 == 205 and i == 0: continue
                m = (((s.X - x) / r_) ** 2 + ((s.Y - y) / (r_ * .72)) ** 2 < 1) & (s.Y < y + r_ * .18); s.fill(m, hexc('e8ebe2')); s.fill(m & (s.X > x + r_ * .3), hexc('b8c0b8')); s.fill(s.rect(x - r_ * .42, y - r_ * .92, x + r_ * .42, y - r_ * .62), hexc('c8cec4')); s.fill(s.rect(x - r_, y + r_ * .06, x + r_, y + r_ * .22), hexc('7a90a0'))
    for x in (201.4, 208.6): s.fill(((s.X - x) / 2.6) ** 2 + ((s.Y - 57.6) / 1.5) ** 2 < 1, hexc('fdfdf4'), lit=False); s.fill(((s.X - x) / 1.7) ** 2 + ((s.Y - 57.1) / .8) ** 2 < 1, hexc('8a5a34'), lit=False)
    s.lamps.append((205, 55, 74, hexc('ffc878'), 1.6))
    for x, y, L in ((205, 30, 1.0), (126, 24, 1.5), (284, 24, 1.5), (52, 14, 2.2), (358, 14, 2.2)): s.fill(s.line([(x, 0), (x, y)], 1), hexc('14222a')); s.fill(s.poly([(x - 4 * L, y + 3 * L), (x + 4 * L, y + 3 * L), (x + 1.6 * L, y), (x - 1.6 * L, y)]), hexc('2e4a4c')); s.glowfill(s.rect(x - 2 * L, y + 3 * L, x + 2 * L, y + 4.2 * L), hexc('ffd898'), 1.2); s.lamps.append((x, y + 5 * L, 46 * L, hexc('ffc070'), .75))
    fig(s, 132, 99, 2.9, **TAE, sword=True); fig(s, 278, 100, 3.0, **HAN); return s

def bow_stage(s, seed):
    """뱃머리 가까이: 옆에서 본 갑판, 거품의 선이 이어지는 자리"""
    inner(s, seed, 48); s.fill(s.poly([(0, 78), (330, 72), (400, 58), (410, 58), (410, H), (0, H)]), hexc('7d8a86')); s.fill(s.poly([(0, 78), (330, 72), (400, 58), (410, 58), (410, 61), (331, 75), (0, 81)]), hexc('b4beb4')); D = s.poly([(0, 81), (331, 75), (410, 61), (410, H), (0, H)])
    for i in range(18): s.fill(s.line([(i * 26, 82), (i * 30 - 50, H)]) & D, hexc('62706d'), .7)
    rivets(s, D, 9, 'a8b4ac', .5); s.fill(s.line([(0, 64), (330, 58), (404, 42)], 1) | s.line([(0, 71), (330, 65), (404, 50)], 1), hexc('5f706f'))
    for x in range(6, 404, 24): b = 78 - x * .018 if x < 330 else 72 - (x - 330) * .2; s.fill(s.rect(x, b - 14, x + 1.4, b), hexc('5f706f'))

def core(s, x, y, r=15, seal=True, pulse=1.0):
    """사람 키만 한 검은 구슬: 두 탑의 무늬가 겹쳐 뛰고 한가운데 청동 도장"""
    s.lamps.append((x, y, r * 6, hexc('5ae0c8'), .7 * pulse)); s.glowfill(s.disc(x, y, r + 1.6), hexc('7af0d8'), .7 * pulse); s.fill(s.disc(x, y, r), hexc('0a1418'), lit=False); d = np.hypot(s.X - x, s.Y - y); a = np.arctan2(s.Y - y, s.X - x); m = d < r
    s.glowfill(m & (np.abs(np.sin(d * .9 + a * 3)) < .24), hexc('5ad8c8'), .7); s.glowfill(m & (np.abs(np.sin(d * .8 - a * 4 + 1)) < .18), hexc('ff9a50'), .6); s.fill(s.disc(x - r * .4, y - r * .45, r * .2), hexc('ffffff'), .5, lit=False)
    if seal: q = r * .36; s.fill(s.rect(x - q, y - q, x + q, y + q), hexc('4a9a80'), lit=False); s.fill(s.rect(x - q, y - q, x + q, y - q + 1.4), hexc('9ae0c4'), lit=False); s.fill((s.rect(x - q + 2, y - q + 2.6, x + q - 2, y - q + 3.8) | s.rect(x - q + 2, y + .4, x + q - 2, y + 1.6) | s.rect(x - 1, y - q + 2.6, x + .4, y + q - 1.6)), hexc('1e4a40'), lit=False)

@scene
def ghost_bow():
    """뱃머리: 무릎을 꿇고도 선 앞을 떠나지 않는 장군, 그 뒤의 코어, 선 이쪽의 사람들"""
    s = Scene('inner', 675); bow_stage(s, 675); s.fill(s.poly([(222, 77), (226, 77), (206, H), (199, H)]), hexc('fdfff8'), lit=False); s.fill((np.abs(s.X - 224 + (s.Y - 77) * .84) < 6) & (s.Y > 78) & (s.noise(3, 2, 1, seed=676) > .62), hexc('ffffff'), .8, lit=False)
    core(s, 336, 62, 21); C1, C2 = '4d8086', '427278'
    tentacle(s, [(268, 84), (292, 92), (322, 90), (352, 97), (388, 92), (406, 98)], 5.6, 1.6, C2); tentacle(s, [(262, 86), (244, 95), (226, 93), (216, 98)], 5.0, 1.4, C1); tentacle(s, [(272, 82), (296, 80), (312, 86), (344, 82), (372, 86), (398, 76)], 5.0, 1.4, C1); tentacle(s, [(258, 84), (240, 82), (228, 87), (218, 84)], 4.0, 1.0, C2)
    general(s, 262, 90, 4.2, back=False, kneel=True); s.fill(s.line([(240, 60), (240, 96)], 2), hexc('dfe8e4')); s.fill(s.rect(235, 62, 246, 64.4), hexc('c8a24a')); s.fill(s.rect(238.6, 55, 242, 62), hexc('6a4a30')); s.fill(s.line([(254, 74), (241, 62)], 3), hexc('1c2a34'))
    peng(s, 176, 96, 2.9, arm='out'); [s.fill(np.abs(np.hypot((s.X - 192 - i * 5) / 1.7, s.Y - 76 + i * 2) - 3.4 - i * 2.6 - np.arctan2(s.Y - 76, s.X - 192) * .5) < 1.0, hexc('f0382c'), .95 - i * .2, lit=False) for i in range(4)]
    baek(s, 146, 97, 2.8); yuan(s, 112, 96, 2.8); fig(s, 70, 98, 2.9, **TAE, sword=True); fig(s, 44, 99, 3.0, **HAN); lin(s, 18, 97, 2.8); fog(s, 40, 7, .4, 677); return s

@scene
def ghost_farewell():
    """근무 끝: 모자를 벗은 장군이 거품으로 풀린다. 안개 저쪽에서 대답하는 다른 배, 같은 순간의 경례 둘"""
    s = Scene('inner', 681); s.t = dict(s.t, sky=[(0, '9db8b4'), (26, 'd0ddd0'), (50, 'fff8e2'), (74, 'd0ddd0'), (102, '8ba6a4')], glow=(228, 44, 'fff4d0', .55))
    bow_stage(s, 681); ironship(s, 330, 50, 150, -1, solid='8fa8a6', k=.75); fog(s, 50, 4, .85, 682); s.glowfill(s.disc(318, 24, 1.6), hexc('ffe4a0'), 1.4); s.lamps.append((318, 24, 24, hexc('ffe4a0'), .6))
    s.rgb += (np.clip(1 - np.abs(s.X - 214 - (s.Y - 30) * .25) / 20, 0, 1) * (s.Y < 96) * .14)[..., None] * hexc('fff6dc')
    for i, p_ in enumerate(([(214, 92), (188, 96), (166, 92), (146, 97)], [(218, 92), (244, 97), (268, 93), (290, 98)], [(212, 90), (194, 88), (178, 92)], [(222, 90), (240, 88), (256, 92)])): tentacle(s, p_, 4.2, .8, ['6a9c9c', '5e8f90'][i % 2])
    general(s, 216, 93, 4.4, back=False, hat=False, col='3a4c56'); s.fill(s.poly([(228, 70), (244, 68), (245, 73), (229, 75)]), hexc('e4ebe4')); s.fill(s.rect(229, 73, 246, 75), hexc('1a262e')); s.fill(s.line([(224, 66), (231, 72)], 3), hexc('3a4c56')); s.fill(s.poly([(209, 55), (212, 52), (221, 52), (222, 57), (218, 55), (212, 55)]), hexc('f0f4ee'))
    r = rnd(683)
    for _ in range(190):
        z = r.random(); sg = r.choice([-1, 1])
        if z < .55: x, y = 216 + sg * (13 + r.exponential(6)), 95 - r.beta(1.1, 1.9) * 80      # 어깨 밖으로 흩어지는 거품
        elif z < .8: x, y = 216 + r.normal(0, 13), 96 - abs(r.normal(0, 3.2))                  # 발치
        else: x, y = 216 + sg * r.uniform(2, 26), 92 - r.uniform(40, 84)                       # 위로 떠오르는 것
        if abs(x - 216) < 11 and 56 < y < 88: continue
        q = r.uniform(.6, 2.2); s.fill(s.disc(x, y, q), hexc('ffffff'), .85, lit=False)
        if q > 1.6: s.fill(s.disc(x + .5, y + .5, q - 1), hexc('cfe4de'), .8, lit=False)
    baek(s, 92, 98, 3.0, arm='up'); peng(s, 342, 97, 3.0, arm='up'); fig(s, 126, 97, 2.8, **TAE, sword=True); fig(s, 50, 98, 2.9, **HAN); yuan(s, 372, 96, 2.7, -1.0); lin(s, 308, 97, 2.7, -1.0); return s

@scene
def buoy_dawn():
    """안개가 걷힌 자리: 진짜 하늘, 따개비 붙은 주황 부표와 쇠 명판, 다가온 구조정"""
    s = Scene('yel', 685); s.t = dict(s.t, sky=[(0, '4f8ab8'), (22, '86b6d0'), (40, 'cfe2dc'), (50, 'fdf0d0')], glow=(96, 40, 'fff2c8', .55), sea=('1c5464', '5a9a9c', 'f4fbe8')); s.sky(horizon=46, cloud_y=(8, 24)); s.glowfill(s.disc(96, 44, 7) & (s.Y < 46), hexc('fffbe0'), 1.4); water(s, 46, H, 685, .65)
    for i in range(24): y = 47 + i * 2.3; w = 4 + i * 1.5; s.fill(s.rect(96 - w, y, 96 + w, y + 1), hexc('fff8dc'), .6, lit=False)
    for x, y, sx in ((18, 40, 70), (392, 38, 80)):  # 물러나는 안개
        for i in range(5): s.fill(((s.X - x) / (sx - i * 10)) ** 2 + ((s.Y - y + i * 5) / (9 - i)) ** 2 + (s.noise(20, 5, 3, seed=690 + i) - .5) * 1.4 < 1, hexc('f2f6ee'), .5, lit=False)
    destroyer(s, 212, 49, 40, 1, .45, None, None, wake=False); destroyer(s, 356, 50, 44, -1, .5, None, None, wake=False)
    for x in (150, 172, 238, 330): s.fill(s.line([(x - 4, 16 + x % 9), (x, 18 + x % 9), (x + 4, 16 + x % 9)], 1), hexc('3a5058'), lit=False)
    rib(s, 116, 91, 2.0, 1, crew=(lambda x, y: ver(s, x - 10, y, 2.2), lambda x, y: fig(s, x - 6, y, 2.3, **HAN), lambda x, y: fig(s, x - 1, y, 2.4, **TAE, sword=True, arm='out')), n=0, lamp=False)
    [s.fill(np.abs(((s.X - 268) / (34 + i * 17)) ** 2 + ((s.Y - 86) / (4.4 + i * 3.2)) ** 2 - 1) < .11, hexc('f4fbf0'), .6 - i * .16, lit=False) for i in range(3)]; buoy(s, 268, 82, 1.72); s.lamps.append((230, 50, 160, hexc('fff0c8'), .3)); return s

@scene
def deck_return():
    """돌아가는 배 위: 조타실 창 밑의 무전기, 창을 두 손으로 쥔 사람, 난간에 기대 조는 사람, 갈매기"""
    s = Scene('yel', 693); s.t = dict(s.t, sky=[(0, '4f8ab8'), (24, '8fbcd2'), (44, 'd8e6dc'), (90, 'f8f0dc')], sea=('1c5464', '4f9098', 'f0faec')); s.sky(horizon=40, cloud_y=(8, 24)); water(s, 40, 74, 693, .7); carrier(s, 316, 45, 120, -1, .4, None, (-30, -10), wake=True); destroyer(s, 214, 44, 34, 1, .5, None, None, wake=False)
    s.fill(((s.X - 236) / 90) ** 2 + ((s.Y - 72) / 6) ** 2 < 1, hexc('f0faf0'), .35, lit=False)
    for x, y, q in ((150, 14, 1.3), (176, 22, 1.0), (240, 12, 1.1), (268, 24, .8), (372, 16, 1.2)): s.fill(s.line([(x - 6 * q, y - 2 * q), (x - 2 * q, y - 3 * q), (x, y), (x + 2 * q, y - 3 * q), (x + 6 * q, y - 2 * q)], max(1, round(q))), hexc('fdfdf8'), lit=False); s.fill(s.rect(x - 1, y - 1, x + 2, y + 1), hexc('4a5a60'), lit=False)
    deck(s, 74, '6f7f80', 694); rail(s, 75, 112, W, 14, 'e8f0ea', 22)
    s.fill(s.poly([(0, 0), (112, 0), (112, 76), (0, 84)]), hexc('a6b4b6')); s.fill(s.poly([(104, 0), (118, 0), (118, 75), (104, 77)]), hexc('7f9096')); rivets(s, s.poly([(0, 0), (104, 0), (104, 76), (0, 84)]), 9, 'c8d2d0', .6)
    for x in (10, 42, 74): s.fill(s.rect(x - 1, 9, x + 25, 34), hexc('66757c')); s.fill(s.rect(x + 1, 11, x + 23, 32), hexc('274049')); s.fill(s.poly([(x + 3, 32), (x + 12, 11), (x + 17, 11), (x + 8, 32)]), hexc('5a8a94'), .7)
    s.fill(s.rect(8, 40, 64, 62), hexc('38484e')); s.fill(s.rect(10, 42, 62, 60), hexc('4c5e64')); s.fill((np.hypot(s.X - 22, s.Y - 51) < 7) & ((s.X.astype(int) + s.Y.astype(int)) % 2 == 0), hexc('16222a')); s.glowfill(s.rect(34, 45, 58, 50), hexc('ffb050'), 1.0); s.fill(s.rect(46, 45, 47, 50), hexc('7a3a1a'), lit=False); [s.fill(s.disc(37 + i * 9, 55, 2.4), hexc('c8d2d0')) for i in range(3)]; s.lamps.append((46, 47, 40, hexc('ffb050'), .5))
    for i in range(3): s.fill(np.abs(np.hypot((s.X - 22) / 1.1, s.Y - 51) - 10 - i * 4) < .7, hexc('ffd8a0'), (.7 - i * .2) * 1.0, lit=False)
    ver(s, 88, 95, 2.9); s.fill(s.rect(94, 78, 98, 82), hexc('e8c870'), lit=False); fig(s, 132, 97, 3.0, **TAE, sword=True); fig(s, 160, 98, 3.05, **HAN)
    fig(s, 236, 93, 3.0, **YUAN); pony(s, 236, 93, 3.0, '2a2022', 1.0, 'e83a3a'); s.fill(s.line([(229, 97), (247, 58)], 2), hexc('c8b8a0')); s.fill(s.poly([(245, 60), (249, 61), (250, 52)]), hexc('c8d0d8')); s.fill(s.rect(246, 62, 252, 65), hexc('e83a3a')); s.fill(s.rect(233, 78, 242, 81), hexc('e6c6ac'))
    lin(s, 292, 96, 2.9, -1.0); baek(s, 330, 97, 2.8); hs(s, 380, 92, 2.9); s.fill(s.rect(384, 66, 389, 68), hexc('ffffff'), .8, lit=False); s.fill(s.rect(389, 61, 395, 63) | s.rect(392, 63, 394, 64) | s.rect(389, 65, 395, 67), hexc('ffffff'), .8, lit=False); return s

@scene
def deck_feast():
    """두 배 사이의 잔치: 다리 위의 불판과 조개, 고기 파이 상자, 저 뒤의 초록 배. 바람에 섞이는 두 깃발"""
    s = Scene('yel', 697); s.t = dict(s.t, sky=[(0, '4a90c8'), (24, '8cc4de'), (44, 'd8eee4'), (90, 'fff6dc')], sea=('1a5e6c', '4fa0a4', 'f4fff0'), glow=(205, 4, 'fffbe0', .4), amb=1.0); s.sky(horizon=42, cloud_y=(8, 22)); water(s, 42, H, 697, .75)
    destroyer(s, 206, 50, 118, 1, .12, None, None, hull='3f8a5e', top='e8f0e0'); s.fill(s.rect(176, 41, 232, 44), hexc('f0c040'), .9)
    for x, y in ((140, 24), (268, 18), (250, 28)): s.fill(s.line([(x - 5, y - 2), (x, y), (x + 5, y - 2)], 1), hexc('ffffff'), lit=False)
    two_ships(s); s.fill(s.line([(104, 30), (150, 38), (205, 40), (260, 38), (306, 30)], 1), hexc('f4ead0')); [s.fill(s.poly([(x, y), (x + 5, y), (x + 2.5, y + 5)]), hexc(['f07a34', 'f4f0e0', '3f9aa4', 'f0c040'][i % 4]), lit=False) for i, (x, y) in enumerate([(110 + j * 11, 31.5 + 9 * (1 - ((j - 8.5) / 8.5) ** 2)) for j in range(18)])]; bridge(s)
    s.fill(s.rect(178, 71, 232, 74), hexc('2e3234')); s.fill(s.rect(180, 74, 230, 80), hexc('4a4e50')); s.glowfill(s.rect(182, 75, 228, 78) & (s.X.astype(int) % 4 < 2), hexc('ff8a3a'), 1.2); s.fill(s.rect(184, 80, 186, 87) | s.rect(224, 80, 226, 87), hexc('2e3234')); s.lamps.append((205, 74, 40, hexc('ff9a50'), .6))
    for i in range(9): x = 182 + i * 5.4; s.fill(s.poly([(x, 71), (x + 1, 68.4), (x + 3.4, 68.4), (x + 4.4, 71)]), hexc(['f4e8d4', 'd8b89a', 'e8d0b4'][i % 3]))
    for x in (190, 206, 222): steam_(s, x, 66, 6)
    baek(s, 150, 82, 2.2); peng(s, 262, 82, 2.2); fig(s, 168, 83, 2.0, hair='c8c8cc', coat='4a6a8a'); fig(s, 243, 83, 2.0, hair='d8d8dc', coat='8a4a3a'); yuan(s, 122, 80, 2.0); hs(s, 134, 82, 2.0); lin(s, 284, 81, 2.0, -1.0); ver(s, 300, 82, 1.9)
    s.fill(s.rect(0, 92, W, H), hexc('8a9a9a')); s.fill(s.rect(0, 92, W, 94), hexc('c8d4d0')); liam(s, 60, 101, 2.7)
    for i in range(6): x, y = 84 + (i % 3) * 18, 92 - (i // 3) * 9; s.fill(s.rect(x, y, x + 17, y + 9), hexc('d8a860')); s.fill(s.rect(x, y, x + 17, y + 2), hexc('f0cc88')); s.fill(s.rect(x + 6, y + 3.4, x + 11, y + 7), hexc('c85a34'))
    for i in range(4): s.fill(((s.X - 90 - i * 13) / 4.4) ** 2 + ((s.Y - 82) / 2.4) ** 2 < 1, hexc('b8703a')); s.fill(((s.X - 90 - i * 13) / 3.2) ** 2 + ((s.Y - 81.2) / 1.4) ** 2 < 1, hexc('f0b868')); steam_(s, 90 + i * 13, 78, 4)
    fig(s, 182, 101, 2.6, **TAE, sword=True); fig(s, 212, 102, 2.65, **HAN); r = rnd(697)
    for i, x in enumerate((262, 288, 318, 346, 374)): fig(s, x, 101 + r.uniform(-1, 1), 2.4, hair=['1c1a20', '8a8a90', '5a4030'][i % 3], coat=['e07a34', '3a6a9a', 'c8b070', '6a8a6a', 'a84a3a'][i])
    return s

def steam_(s, x, y, n=5, k=.4):
    for i in range(n): s.fill(s.disc(x + 1.4 * np.sin(i * 1.3), y - i * 3, 1.6 + i * .5), hexc('ffffff'), k * (1 - i / (n + 1)), lit=False)

# ================================================================ 서울: 벚꽃 사흘
def cherry(s, x, base, h=70, w=60, seed=1, lean=0.0, lit_up=False):
    """크게 핀 벚나무: 굽은 줄기, 겹겹의 꽃구름(농도로 덩어리를 만들고, 위는 밝게 아래는 어둡게)"""
    r = rnd(seed); day = s.t['amb'] > .8; col = '5a4440' if day else '3a2c34'; tx, ty = x + lean * h * .5, base - h * .46; ends = []; tw = max(3, int(h * .085))
    s.fill(s.poly([(x - tw * .9, base), (x + tw * .9, base), (x + tw * .5 + lean * h * .14, base - h * .2), (tx + tw * .4, ty), (tx - tw * .4, ty), (x - tw * .45 + lean * h * .12, base - h * .2)]), hexc(col)); s.fill(s.line([(x + tw * .35, base), (x + tw * .1 + lean * h * .14, base - h * .2), (tx, ty)], 1), hexc('8a6e64' if day else '5e4850'), .8)
    for i in range(7):
        a = -np.pi / 2 + (i - 3) * .44 + r.uniform(-.1, .1); L = h * r.uniform(.30, .46); ex, ey = tx + np.cos(a) * L * w / 50, ty + np.sin(a) * L * .78 - h * .04
        s.fill(s.line([(tx, ty + r.uniform(-1, 5)), ((tx + ex) / 2, (ty + ey) / 2 + r.uniform(-2, 2)), (ex, ey)], 2 if h > 50 else 1), hexc(col)); ends.append((ex, ey))
    n1, n2 = s.noise(1.6, 1.4, 2, seed=seed) - .5, s.noise(5, 3.4, 2, seed=seed + 1) - .5; puffs = []
    for ex, ey in ends: puffs += [(ex + r.normal(0, w * .05), ey + r.normal(0, h * .035), h * r.uniform(.10, .145)) for _ in range(2 if h > 50 else 1)]
    puffs += [(tx + dx * w + r.normal(0, w * .02), ty - dy * h + r.normal(0, h * .02), h * q * r.uniform(.9, 1.1)) for dx, dy, q in ((0, .30, .15), (-.2, .24, .14), (.2, .25, .14), (-.34, .12, .13), (.34, .13, .13), (-.12, .12, .14), (.13, .10, .14), (.0, .42, .12), (-.46, .03, .10), (.46, .04, .10), (-.27, .36, .10), (.27, .35, .10))]
    m = np.zeros((H, W), bool); L = np.zeros((H, W))
    for bx, by, q in sorted(puffs, key=lambda a: a[1]):
        u, v = (s.X - bx) / (q * 1.45), (s.Y - by) / q; a = u ** 2 + v ** 2 + n1 * 1.1 + n2 * .8 < 1; L = np.where(a, -v * .62 - u * .16 + n1 * 1.2 - (by - (ty - h * .16)) / h * .55, L); m |= a
    m &= ~((n1 > .30) & (n2 > .08))   # 꽃 사이로 하늘이 비친다
    tone = ['d88eac', 'eaaec4', 'f8cedc', 'fff2f6'] if day else (['7a5080', 'b07aa2', 'e0a8c6', 'ffdeec'] if s.t.get('moon') or lit_up else ['a86480', 'd4869a', 'f0aaa8', 'ffd6c0'])
    for j, lo in enumerate((-9, -.42, -.02, .42)): s.fill(m & (L > lo), hexc(tone[j]))
    if lit_up: s.emis = np.where(m[..., None], np.maximum(s.emis, 0) + hexc(tone[1]) * .13, s.emis)

def petals(s, n, seed=1, box=(0, 0, W, H), col='ffdce8'):
    r = rnd(seed); x0, y0, x1, y1 = box
    for _ in range(n): x, y = r.uniform(x0, x1), r.uniform(y0, y1); s.fill(s.rect(x, y, x + 1 + (r.random() < .3), y + 1), hexc(col), .9, lit=False)

def blossom(theme, sky=None, night=False, dusk=False):
    """벚꽃 핀 한강변: 큰 나무 둘 사이로 강과 흰 탑, 산책길, 돗자리"""
    s = Scene(theme, 701)
    if sky: s.t = dict(s.t, sky=sky)
    s.sky(horizon=50, cloud_y=(8, 24)); s.skyline(52, 32, 702, .55, 'b2', .1, wins=110 if night or dusk else 0); tower(s, 236, 18, -4, 56); cloud_cap(s, 236, 20, 3, .9, 703); river(s, 52, 70, .8)
    if night: streak(s, 236, 57, 8, 6, 'dfe6ff', .6)
    s.fill(s.rect(0, 68, W, 80), hexc('9ab87c' if not night else '4a6a58')); s.fill(s.rect(0, 68, W, 80) & (s.noise(5, 2, 2, seed=704) > .58), hexc('b4cc90' if not night else '5a7a62'), .8); s.fill(s.poly([(0, 80), (W, 77), (W, 96), (0, H)]), hexc('cdb6ac' if not night else '6a6474')); s.fill(s.rect(0, 94, W, H), hexc('9ab87c' if not night else '46624f')); s.fill(s.poly([(0, 80), (W, 77), (W, 78.4), (0, 81.6)]), hexc('f0e4dc' if not night else '8a8498'))
    for x in (134, 306): s.lamp(x, 62, 58 if night else 40, 1.2 if night else (.9 if dusk else .15), scale=.9)
    r = rnd(705)
    for x, c in ((158, 'e86a5a'), (268, '5a9ac8')): s.fill(s.poly([(x - 18, 77), (x + 14, 77), (x + 18, 70.6), (x - 13, 70.6)]), hexc(c)); s.fill(s.poly([(x - 18, 77), (x + 14, 77), (x + 14.4, 75.6), (x - 17, 75.6)]), hexc('ffffff'), .5); s.fill(s.rect(x - 2, 69, x + 5, 73), hexc('b98f5e')); fig(s, x - 8, 76, 1.35, coat='f0c060', hair='2a2020'); fig(s, x + 10, 76, 1.35, coat='6a8a9a', hair='5a4030')
    crowd(s, [(190, 90, 2.0), (200, 90.6, 1.9), (330, 88, 1.9), (112, 91, 2.0), (244, 87, 1.7)], cols=('f0c8a0', '6a8ab0', 'e8e0d4', 'd87a7a', '8aa87a'), seed=706); s.fill(s.poly([(212, 90), (218, 90), (219, 86.4), (213, 86.4)]), hexc('d8b080')); s.fill(s.rect(217, 84, 221, 87), hexc('d8b080'))  # 산책하는 개
    cherry(s, 52, 92, 88, 88, 711, .10, night); cherry(s, 366, 90, 84, 84, 712, -.08, night); cherry(s, 128, 72, 34, 36, 713, .0, night); cherry(s, 300, 71, 32, 34, 714, .0, night)
    s.fill((s.Y > 78) & (s.noise(4, 1.6, 2, seed=715) > .66) & ((np.abs(s.X - 52) < 74) | (np.abs(s.X - 366) < 74)), hexc('f6cad8' if not night else 'a87c98'), .8)
    if night: s.lamps += [(66, 84, 74, hexc('ffd0c0'), .55), (352, 82, 72, hexc('ffd0c0'), .55)]
    petals(s, 120, 716, col='ffe0ea' if not night else 'f0b8d0'); return s

@scene
def blossom_day(): return blossom('sp', [(0, '7fb0dc'), (34, 'b4d0e8'), (64, 'f0dfe6'), (90, 'fbeef0')])
@scene
def blossom_evening(): return blossom('spd', dusk=True)
@scene
def blossom_night(): return blossom('spn', night=True)

@scene
def ramen_night():
    """강변 편의점 앞의 파라솔 탁자, 밤: 김 오르는 라면 셋, 젖지 않은 창으로 새는 흰 불빛, 지는 꽃잎"""
    s = Scene('spn', 721); s.sky(horizon=50, cloud_y=(8, 22)); s.skyline(50, 28, 721, .35, 'b2', .12, wins=130); tower(s, 92, 18, -4, 55); cloud_cap(s, 92, 20, 3, .9, 722); river(s, 51, 70, .8); streak(s, 92, 56, 8, 6, 'dfe6ff', .6)
    s.fill(s.rect(0, 69, W, H), hexc('4c5058')); s.fill(s.rect(0, 69, W, 71), hexc('7a8090')); s.fill(s.rect(0, 71, W, H) & (s.noise(6, 2, 2, seed=723) > .62), hexc('565b64'))
    s.fill(s.rect(262, 8, W, 88), hexc('3c4654')); s.fill(s.rect(258, 6, W, 20), hexc('2a7a86')); s.glowfill(s.rect(258, 10, W, 16), hexc('f4fbf4'), .8); s.glowfill(s.rect(258, 12, W, 14), hexc('f07a34'), .7); m = s.rect(268, 24, 372, 80); s.fill(m, hexc('b4cec8') * .92, lit=False); s.fill(s.rect(268, 24, 372, 27), hexc('f4fff8'), lit=False)
    r = rnd(724)
    for j in range(4):  # 진열대
        y = 30 + j * 12; s.fill(s.rect(270, y + 9, 370, y + 10.4), hexc('8aa4a4'), lit=False)
        for i in range(17): x = 271 + i * 5.9; hh = r.uniform(4, 8); s.fill(s.rect(x, y + 9 - hh, x + 4.4, y + 9), hexc(['e8584a', 'f0b840', '4a9ac0', '6ab07a', 'e890a8', 'f4f0e0', '8a6ab0'][int(r.integers(7))]), lit=False)
    for x in (268, 302, 337, 371): s.fill(s.rect(x, 22, x + 2, 82), hexc('5a6876'), lit=False)
    s.fill(s.rect(376, 26, 406, 88), hexc('5a6876')); s.fill(s.rect(379, 29, 403, 84), hexc('a8c4c0') * .92, lit=False); s.fill(s.rect(379, 29, 403, 32), hexc('f4fff8'), lit=False); s.fill(s.rect(381, 62, 401, 84), hexc('8aa8a4') * .9, lit=False); s.fill(s.rect(390.4, 29, 391.6, 84), hexc('5a6876'), lit=False); s.fill(s.rect(262, 80, 374, 88), hexc('2e3844')); s.lamps += [(320, 78, 130, hexc('e0fff0'), .7), (390, 84, 60, hexc('e0fff0'), .5)]; s.rgb += (s.poly([(262, 88), (406, 88), (398, H), (230, H)]) * .16)[..., None] * hexc('d8fff0')
    s.fill(s.rect(178, 14, 180, 92), hexc('c8ccd0')); s.fill(s.poly([(120, 34), (179, 10), (238, 34)]), hexc('e8503c')); s.fill(s.poly([(140, 26), (179, 10), (168, 34), (130, 34)]) | s.poly([(179, 10), (218, 26), (228, 34), (190, 34)]), hexc('fbf4e8')); s.fill(s.rect(120, 34, 238, 36.4), hexc('b03428'))
    for x in (138, 220): s.fill(s.rect(x - 7, 78, x + 7, 98), hexc('d84a3a')); s.fill(s.rect(x - 5, 80, x + 5, 90), hexc('b83a2e'))
    fig(s, 138, 96, 3.0, **TAE); fig(s, 220, 96, 3.1, **HAN); lin(s, 194, 87, 2.9)
    s.fill(s.poly([(142, 80), (216, 80), (222, 86), (136, 86)]), hexc('f4f4f0')); s.fill(s.poly([(136, 86), (222, 86), (221, 88.4), (137, 88.4)]), hexc('b8bcc0')); s.fill(s.rect(156, 88, 158, 100) | s.rect(200, 88, 202, 100), hexc('9aa0a8'))
    for x in (154, 174, 205): s.fill(s.poly([(x - 5, 75), (x + 6, 75), (x + 4.6, 83), (x - 3.6, 83)]), hexc('e84a3a')); s.fill(s.rect(x - 6, 74, x + 7, 75.8), hexc('fbf6ea')); s.fill(s.rect(x - 4, 77.6, x + 5, 79.4), hexc('f8d050')); s.fill(s.line([(x + 1, 74), (x + 7, 66)], 1), hexc('d8b078')); steam_(s, x, 71, 4, .4)
    s.fill(s.rect(186, 79, 190, 83), hexc('ff9a3a')); s.fill(s.rect(191, 80, 194, 83), hexc('ffb050')); s.lamps.append((180, 70, 70, hexc('ffe4b8'), .7)); cherry(s, 24, 84, 78, 66, 725, .16, True); petals(s, 60, 726, col='f0b8d0'); return s

@scene
def director_evening():
    """국장실의 저녁: 강 위로 지는 해, 켜지 않은 초록 등, 찻잔 두 개, 창가에 선 사람"""
    s = Scene('spd', 731); s.t = dict(s.t, wall='7a5c4c', wall2='5e463c', floor='563c32', ceil='33241f', trim='9a7650', amb=.7, ambc=(1.06, .92, .84)); s.room(bx0=100, bx1=310, by0=10, by1=66, windows=0); glass_wall(s, 130, 13, 280, 50, n=5, tower_x=236, seed=109, frame='4a3228', night=False)
    s.glowfill(s.disc(176, 40, 5) & (s.Y < 42), hexc('ffe0a0'), 1.1); s.lamps += [(176, 38, 120, hexc('ffb070'), .8), (150, 84, 110, hexc('ff9a5a'), .45)]
    for i in range(5): x0 = 131 + i * 30; s.rgb += (s.poly([(x0, 66), (x0 + 28, 66), (x0 + 2 - i * 3, 96), (x0 - 42 - i * 3, 96)]) * .10)[..., None] * hexc('ffb070')
    for x0, x1 in ((102, 126), (284, 308)):  # 책장
        s.fill(s.rect(x0, 14, x1, 64), hexc('44302a'))
        for y in (16, 28, 40, 52):
            for j in range(6): s.fill(s.rect(x0 + 2 + j * 3.6, y + (j % 3), x0 + 4.6 + j * 3.6, y + 10), hexc(['8a3a32', '2f4a7a', 'c8a860', '4a6a5a', '6a5a7a'][(j + int(y)) % 5]))
    fig(s, 254, 68, 2.5, **HANJ); s.fill(s.rect(150, 62, 240, 82), hexc('64442f')); s.fill(s.rect(146, 59, 244, 63), hexc('9a6a48')); s.fill(s.rect(150, 70, 240, 71), hexc('4a2e20'))
    s.fill(s.poly([(158, 48), (172, 48), (175, 55), (155, 55)]), hexc('3a7a5a')); s.fill(s.rect(164, 55, 166, 60), hexc('c8a860')); s.fill(s.rect(186, 57, 200, 60), hexc('fdfbf4'), lit=False); s.fill(s.rect(210, 54, 216, 60) | s.rect(226, 54, 232, 60), hexc('e8efea')); wisp(s, 213, 52); wisp(s, 229, 52); s.fill(s.rect(178, 52, 184, 59), hexc('c8a860')); s.fill(s.rect(179, 53, 183, 58), hexc('8ab0c0'))   # 작은 사진틀
    s.fill(s.rect(332, 50, 366, 86), hexc('545a60')); s.fill(s.rect(335, 53, 363, 83), hexc('747c84')); s.fill(s.disc(349, 68, 5), hexc('d0d0cc')); s.fill(s.disc(349, 68, 2), hexc('3a4048'))
    for x in (62, 118): s.fill(s.poly([(x - 20, 98), (x - 17, 78), (x + 17, 78), (x + 20, 98)]), hexc('46302a')); s.fill(s.rect(x - 16, 84, x + 16, 90), hexc('7a4c3c'))
    fig(s, 182, 98, 2.9, **TAE); return s

if __name__ == '__main__': main()
