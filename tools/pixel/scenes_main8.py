# 본 게임 8챕터 장소 그림. 사용: python3 tools/pixel/scenes_main8.py <폴더> [이름 …]
# 한 가지 색으로 묶는다: 청록 바다 + 크림 모래 + 금. 낮은 가을 햇살, 밤은 짙은 청록에 금빛 등, 바다 밑은 검푸른 물에 얼음빛 광맥
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main3 import HANJ  # noqa: F401
from scenes_main6 import fog, water, streak, steam_, liam, boat, yacht, deck, rail, blanket, LIAM, sit
from scenes_main7 import num
import kit
S8 = {}
def scene(f): S8[f.__name__] = f; return f

kit.TH.update({
 'syd': dict(sky=[(0, '3f9cc4'), (30, '7cc4d4'), (60, 'c4e6de'), (90, 'fbf2d8')], glow=(300, 14, 'fff6d0', .32), moon=None, stars=0,
             cloud=('b8dcdc', 'fffdf4'), haze='c8e2da', amb=1.0, ambc=(1.02, 1.0, .96), lamp='ffe0a0', win='e4f8f4', sea=('1f7f90', '58b8b8', 'e8fbf0'),
             b1='d8c8a8', b2='8fb0b0', b3='4a7a80', ground='e0cc9c', wall='f4ecd8', wall2='dccfb0', floor='c8a878', ceil='fbf6e8', trim='e0a83c'),
 'sydd': dict(sky=[(0, '1f4a6c'), (28, '4a7c8c'), (50, 'd89c74'), (68, 'f6c07c'), (90, 'ffe4a8')], glow=(96, 58, 'ffc870', .44), moon=None, stars=6,
              cloud=('4a6478', 'ffc090'), haze='c8a488', amb=.84, ambc=(1.02, .93, .86), lamp='ffcc70', win='ffd890', sea=('1c4c64', '6a9090', 'ffd890'),
              b1='8a7c74', b2='4c6a78', b3='26485a', ground='a89070', wall='c8b090', wall2='a08c74', floor='8a7258', ceil='3a4c58', trim='e0a83c'),
 'sydn': dict(sky=[(0, '041824'), (34, '0a2f40'), (62, '16505c'), (90, '2a7078')], glow=(205, 60, '8af0d8', .12), moon=None, stars=60,
              cloud=('0a2836', '2c5c68'), haze='1c4c58', amb=.6, ambc=(.88, 1.0, 1.04), lamp='ffcc70', win='ffdc90', sea=('041a26', '104450', 'ffd890'),
              b1='28505a', b2='163a46', b3='0a222e', ground='3a4a44', wall='5a6a64', wall2='40524e', floor='4a4a3e', ceil='0e2028', trim='e0a83c'),
 # 바다 밑의 신전: 검푸른 물, 얼음빛 광맥, 금빛 방패
 'aby': dict(sky=[(0, '020c18'), (50, '06243a'), (90, '0c3a50')], glow=(205, 40, '58d8f0', .12), moon=None, stars=0,
             cloud=('06202e', '1a4a5c'), haze='0e3a50', amb=.55, ambc=(.84, 1.0, 1.12), lamp='7ae8ff', win='7ae8ff', sea=('021018', '0a2c40', '8af0ff'),
             b1='2a5060', b2='1a3a4a', b3='0c2230', ground='1c3844', wall='3a5c68', wall2='284652', floor='24404c', ceil='081820', trim='e0a83c'),
})
AQ, GO, CO, SAND = '5ae0cc', 'f0b840', 'e87858', 'ecd8a4'
ASL = dict(hair='b04a48', coat='f06a48', legs='f0ead8', skin='f2dac8', vivid=True)     # 아슬란: 붉은 갈기, 꽃무늬 반소매
OLV = dict(hair='a8703f', coat='24405c', legs='1c2c40', skin='e6b088')                # 올리비아: 갈색 머리, 해군 외투
MAR = dict(hair='a8a8ac', coat='8a7a94', legs='4a4450', skin='e8c8ac')                # 마지: 회색 틀어 올린 머리
FIN = dict(hair='6a4a34', coat='2c7a84', legs='1c3c48')                               # 잠수부들

def asl(s, x, y, k, gold=False, **kw):
    q = k * 1.2; s.fill(s.disc(x, y - 8.2 * q, 2.1 * q), hexc('8a3036')); fig(s, x, y, q, **{**ASL, **({'coat': 'f0c050'} if gold else {})}, **kw)
    s.fill(s.poly([(x - 2.4 * q, y - 5.2 * q), (x - 2.2 * q, y - 7 * q), (x + 2.2 * q, y - 7 * q), (x + 2.4 * q, y - 5.2 * q), (x + 1.7 * q, y - 3.4 * q), (x - 1.7 * q, y - 3.4 * q)]), hexc('f0c050' if gold else 'f06a48'))
    if not gold: [s.fill(s.disc(x + a * q, y - b * q, max(.6, .42 * q)), hexc(c), lit=False) for a, b, c in ((-1.2, 6.2, 'fff4d0'), (.4, 5.2, '5ae0cc'), (1.2, 6.4, 'fff4d0'), (-.5, 4.1, 'ffe070'))]
    else: s.fill(s.rect(x - .3 * q, y - 6.6 * q, x + .3 * q, y - 3.8 * q) | s.rect(x - 2 * q, y - 5.8 * q, x + 2 * q, y - 5.4 * q), hexc('fff0b0'))
def oliv(s, x, y, k, **kw):
    fig(s, x, y, k, **OLV, **kw); s.fill(s.rect(x - 1.5 * k, y - 8.6 * k, x - .9 * k, y - 6.7 * k) | s.rect(x + .9 * k, y - 8.6 * k, x + 1.5 * k, y - 6.7 * k), hexc('a8703f')); s.fill(s.rect(x - .2 * k, y - 6.7 * k, x + .25 * k, y - 3.6 * k), hexc('e0a83c')); s.fill(s.rect(x - 2.2 * k, y - 7 * k, x - 1.1 * k, y - 6.4 * k) | s.rect(x + 1.1 * k, y - 7 * k, x + 2.2 * k, y - 6.4 * k), hexc('e0a83c'))
def marge(s, x, y, k, **kw): fig(s, x, y, k, **MAR, **kw); s.fill(s.disc(x, y - 10.2 * k, .9 * k), hexc('a8a8ac')); s.fill(s.rect(x - 1 * k, y - 8.3 * k, x + 1 * k, y - 7.8 * k), hexc('4a4a58'))

def syt(s, x, w=16, top=-4, base=56, k=1.0, ring=True):
    """물에서 곧장 솟은 청록색 탑"""
    night = s.t['amb'] < .9; s.rgb += (np.clip(1 - np.abs(s.X - x) / (w * 3), 0, 1) ** 2 * (s.Y < base))[..., None] * hexc('a8fff0') * (.16 if not night else .24) * k
    m = s.poly([(x - w * .5, base), (x - w * .36, top), (x + w * .36, top), (x + w * .5, base)]); s.fill(m, s.vgrad([(0, hexc('c8f4ec')), (base, hexc('7cd4c8'))]) if not night else s.vgrad([(0, hexc('8ae8dc')), (base, hexc('48b8b0'))]), lit=False)
    s.fill(m & (s.X > x + w * .12), hexc('58b0a8' if not night else '2a8488'), .8, lit=False)
    for i in range(9): s.fill(m & (np.abs(s.Y - (base - 5 - i * 7) - (s.X - x) * .18) < .6), hexc('e8fff8' if not night else 'c8fff4'), .6, lit=False)
    if night: s.emis = np.where(m[..., None], hexc('5ae0cc') * .35, s.emis)
    if ring: [s.fill(np.abs(np.hypot((s.X - x) / (w * q), (s.Y - base) / 2.2) - 1) < .18, hexc('f4fffb'), a, lit=False) for q, a in ((1.0, .9), (1.6, .5))]

def hbridge(s, x0, x1, y, h, hz=.3, lamps=False):
    """항구를 가로지르는 쇠 아치 다리"""
    c = lambda q, m=1: hexc(q) * m * (1 - hz) + s.C('haze') * hz; X = s.X; t = (X - x0) / (x1 - x0); on = (t > 0) & (t < 1); a1 = y - h * 4 * t * (1 - t); a2 = y - (h - 4) * 4 * t * (1 - t) + 1
    s.fill(on & (np.abs(s.Y - a1) < 1.1), c('5c6e76')); s.fill(on & (np.abs(s.Y - a2 - 1) < .8), c('6c7e86')); s.fill(on & (X.astype(int) % 7 == 0) & (s.Y > a1) & (s.Y < y), c('66787e'), .85); s.fill(on & (((X + s.Y * 1.0).astype(int) % 7) == 0) & (s.Y > a1) & (s.Y < a2 + 1), c('66787e'), .7)
    s.fill(s.rect(x0 - 40, y, x1 + 40, y + 2.4), c('4c5e66')); [s.fill(s.rect(a - 5, y - 13, a + 5, y + 14), c('c8b898')) or s.fill(s.rect(a + 1, y - 13, a + 5, y + 14), c('a49478')) or s.fill(s.rect(a - 6, y - 14, a + 6, y - 12), c('dccdb0')) for a in (x0 - 4, x1 + 4)]
    if lamps: [s.glowfill(s.disc(a, y - 1, .9), hexc('ffd890'), 1.2) for a in range(int(x0) - 34, int(x1) + 36, 9)]

def sails(s, x, y, k=1.0, hz=0.0, night=False):
    """조개껍데기를 포개 놓은 하얀 지붕"""
    c = lambda q, m=1: hexc(q) * m * (1 - hz) + s.C('haze') * hz; s.fill(s.rect(x - 34 * k, y - 4 * k, x + 38 * k, y), c('b8a88c')); s.fill(s.rect(x - 34 * k, y - 4 * k, x + 38 * k, y - 3 * k), c('d8c8a8'))
    for a, w_, h_, d in ((-18, 15, 17, -1), (-7, 17, 25, -1), (6, 17, 21, -1), (17, 13, 14, 1), (25, 11, 11, 1)):
        P = s.poly([(x + (a - d * w_ * .5) * k, y - 3.6 * k)] + [(x + (a - d * w_ * .5 + d * w_ * t) * k, y - (3.6 + h_ * np.sin(t * np.pi * .5) ** .8) * k) for t in np.linspace(0, 1, 9)] + [(x + (a + d * w_ * .42) * k, y - (3.6 + h_ * .4) * k), (x + (a + d * w_ * .2) * k, y - 3.6 * k)])
        s.fill(P, c('fbf8ee' if not night else 'c8dcd8')); s.fill(P & (((s.X * d - (x + a * k) * d) * .9 + (y - s.Y) * .5) % (3.4 * k) < .7), c('e0dccc' if not night else 'a0b8b8'), .6); s.fill(P & (s.X * d > (x + (a + d * w_ * .2) * k) * d), c('c8d4d0' if not night else '7a989c'), .75)

def gull(s, x, y, k=1.0, fly=False, d=1):
    if fly: s.fill(s.line([(x - 5 * k, y - 2 * k), (x - 2 * k, y - 3 * k), (x, y), (x + 2 * k, y - 3 * k), (x + 5 * k, y - 2 * k)], max(1, round(k))), hexc('fdfdf8')); return
    s.fill(((s.X - x) / (3.4 * k)) ** 2 + ((s.Y - y + 3 * k) / (2 * k)) ** 2 < 1, hexc('fdfdf8')); s.fill(s.poly([(x - d * 4.6 * k, y - 3 * k), (x + d * 1 * k, y - 4.6 * k), (x + d * 1 * k, y - 2.6 * k)]), hexc('a0b0b8')); s.fill(s.disc(x + d * 3 * k, y - 5.6 * k, 1.6 * k), hexc('fdfdf8')); s.fill(s.poly([(x + d * 4.2 * k, y - 6 * k), (x + d * 6.4 * k, y - 5.2 * k), (x + d * 4.2 * k, y - 4.8 * k)]), hexc('f09030')); s.fill(s.disc(x + d * 3.4 * k, y - 5.9 * k, .5 * k), hexc('1c1a20'), lit=False); s.fill(s.rect(x - .8 * k, y - 1.4 * k, x - .2 * k, y) | s.rect(x + .8 * k, y - 1.4 * k, x + 1.4 * k, y), hexc('f09030'))

def seal(s, x, y, k=1.0, d=1, gog=False, sleep=False, col='5c6a74'):
    s.fill(((s.X - x) / (8 * k)) ** 2 + ((s.Y - y + 3 * k) / (3.2 * k)) ** 2 < 1, hexc(col)); s.fill(s.poly([(x - d * 6 * k, y - 3 * k), (x - d * 11 * k, y - 4.6 * k), (x - d * 10.4 * k, y - 1 * k)]), hexc(col) * .85); hy = y - (3.4 if sleep else 7) * k
    if not sleep: s.fill(s.poly([(x + d * 3 * k, y - 4 * k), (x + d * 5 * k, y - 8 * k), (x + d * 8 * k, y - 6 * k), (x + d * 7 * k, y - 1 * k)]), hexc(col))
    s.fill(s.disc(x + d * 7 * k, hy, 2.7 * k), hexc(col)); s.fill(s.disc(x + d * 8.6 * k, hy + .8 * k, 1.4 * k), hexc('a8b0b0')); s.fill(s.disc(x + d * 9.6 * k, hy + .3 * k, .6 * k), hexc('1c1a20'), lit=False); s.fill(((s.X - x) / (6 * k)) ** 2 + ((s.Y - y + 2 * k) / (1.6 * k)) ** 2 < 1, hexc('98a4a6'), .6)
    if sleep: s.fill(s.rect(x + d * 7 * k - k, hy - .8 * k, x + d * 7 * k + k, hy - .2 * k), hexc('1c1a20'), lit=False)
    else: s.fill(s.disc(x + d * 7.4 * k, hy - .8 * k, .6 * k), hexc('1c1a20'), lit=False)
    if gog: s.fill(s.rect(x + d * 7 * k - 2.6 * k, hy - 1.8 * k, x + d * 7 * k + 2.8 * k, hy + .2 * k), hexc('f8d050')); s.fill(s.rect(x + d * 7 * k - 1.8 * k, hy - 1.3 * k, x + d * 7 * k + 2 * k, hy - .4 * k), hexc('fff8d0'), lit=False)

def heater(s, x, y, k=1.0, on=True):
    s.fill(s.rect(x - .7 * k, y - 20 * k, x + .7 * k, y - 4 * k), hexc('b8c0c0')); s.fill(s.poly([(x - 3 * k, y), (x - 2 * k, y - 5 * k), (x + 2 * k, y - 5 * k), (x + 3 * k, y)]), hexc('8a9498')); s.fill(s.poly([(x - 7 * k, y - 21.6 * k), (x, y - 25 * k), (x + 7 * k, y - 21.6 * k)]), hexc('d0d8d4'))
    m = s.rect(x - 1.8 * k, y - 21.6 * k, x + 1.8 * k, y - 18 * k)
    if on: s.glowfill(m, hexc('ff9040'), 1.0); s.lamps.append((x, y - 18 * k, 26 * k, hexc('ffa050'), .45))
    else: s.fill(m, hexc('4a4a50'))

def lionring(s, x, y, k=1.0):
    s.fill(s.disc(x, y, 6.4 * k), hexc('d8862c')); s.fill(((s.X - x) / (4.6 * k)) ** 2 + ((s.Y - y) / (4.4 * k)) ** 2 < 1, hexc('f8d050')); [s.fill(s.disc(x + a * k, y - .8 * k, .7 * k), hexc('2a2018'), lit=False) for a in (-1.7, 1.7)]; s.fill(s.disc(x, y + .9 * k, .8 * k), hexc('8a4a2a')); s.fill(s.line([(x - 1.6 * k, y + 2.4 * k), (x, y + 2 * k), (x + 1.6 * k, y + 2.4 * k)], 1), hexc('8a4a2a'))
def ring(s, x, y, k, c='f07a6a', c2='fff4e4'): m = (np.hypot(s.X - x, (s.Y - y) * 1.6) < 6 * k) & (np.hypot(s.X - x, (s.Y - y) * 1.6) > 2.6 * k); s.fill(m, hexc(c)); s.fill(m & (((np.arctan2((s.Y - y) * 1.6, s.X - x) / 1.047 + 8) % 1) < .42), hexc(c2))
def tent(s, x, y, w, h, c='5ab8b0', c2='fbf6e4'): m = s.poly([(x - w / 2, y - h * .55), (x, y - h), (x + w / 2, y - h * .55)]); s.fill(m, hexc(c2)); s.fill(m & ((s.X - x + 400).astype(int) // 5 % 2 == 0), hexc(c)); s.fill(s.rect(x - w / 2, y - h * .55, x - w / 2 + 1.4, y) | s.rect(x + w / 2 - 1.4, y - h * .55, x + w / 2, y), hexc('c8b088')); s.fill(s.rect(x - w / 2 + 2, y - h * .26, x + w / 2 - 2, y), hexc('c89a5c'))
def lhouse(s, x, base, k=1.0, on=False, hz=0.0):
    c = lambda q, m=1: hexc(q) * m * (1 - hz) + s.C('haze') * hz; m = s.poly([(x - 8 * k, base), (x - 5 * k, base - 46 * k), (x + 5 * k, base - 46 * k), (x + 8 * k, base)]); s.fill(m, c('fbf8ec')); s.fill(m & (s.X > x + 2 * k), c('ccd4cc')); [s.fill(m & (np.abs(s.Y - base + b * k) < 3 * k), c('2f8c94')) for b in (12, 30)]
    s.fill(s.rect(x - 7 * k, base - 49 * k, x + 7 * k, base - 46 * k), c('4a6068')); L = s.rect(x - 4 * k, base - 57 * k, x + 4 * k, base - 49 * k); s.fill(L, c('b8e0dc')); s.fill(s.poly([(x - 6 * k, base - 57 * k), (x, base - 63 * k), (x + 6 * k, base - 57 * k)]), c('d8583c')); s.fill(s.rect(x - .5 * k, base - 57 * k, x + .5 * k, base - 49 * k), c('4a6068'))
    if on: s.glowfill(L, hexc('fff0b0'), 1.3); s.lamps.append((x, base - 53 * k, 70 * k, hexc('ffe0a0'), .8))
def palm(s, x, base, h=50, seed=1, d=1):
    r = rnd(seed); tx = x + d * h * .16; s.fill(s.line([(x, base), (x + d * h * .05, base - h * .5), (tx, base - h)], max(2, int(h * .07))), hexc('9a7c58')); s.fill(s.line([(x + 1, base), (x + d * h * .05 + 1, base - h * .5), (tx + 1, base - h)], 1), hexc('7a6044'))
    for i in range(9): a = -np.pi + i * np.pi / 8 + r.uniform(-.1, .1); L = h * .42; pts = [(tx + np.cos(a) * L * t, base - h + np.sin(a) * L * t * .7 + (t ** 2) * L * .62) for t in np.linspace(0, 1, 6)]; s.fill(s.line(pts, max(2, int(h * .06))), hexc(['3f8a5c', '5aa468', '2f7450'][i % 3])); s.fill(s.line([(a_, b_ + h * .05) for a_, b_ in pts[1:]], 1), hexc('2f7450'), .8)
def clouds(s, seed=1, y=14): fog(s, y, 6, .85, seed, 'fffdf4', 70, 5, .46)
def shore(s, y=52, seed=1, top=36, hz=.42, wins=0, x0=0, x1=W):
    """건너편 도시. 물 위로 내려오지 않게 y에서 자른다"""
    keep = s.rgb.copy(), s.emis.copy(), s.lit.copy(); s.skyline(y, top, seed, hz, 'b1', .06, wins=wins, x0=x0, x1=x1); low = s.Y >= y; s.rgb[low], s.emis[low], s.lit[low] = keep[0][low], keep[1][low], keep[2][low]
def sand(s, y, col=SAND, seed=1): m = s.rect(0, y, W, H); s.fill(m, s.vgrad([(y, hexc(col) * 1.04), (H, hexc(col) * .9)])); s.fill(m & (s.noise(5, 1.6, 2, seed=seed) > .62), hexc(col) * .9, .6); s.fill(m & (s.noise(3, 1, 1, seed=seed + 1) > .8), hexc('fff8e0'), .6)
def planks(s, y, col='b89468', seed=1):
    m = s.rect(0, y, W, H); s.fill(m, s.vgrad([(y, hexc(col) * 1.06), (H, hexc(col) * .84)])); [s.fill(s.line([(205 + i * 20, y), (205 + i * 52, H)], 1) & m, hexc(col) * .66, .8) for i in range(-12, 13)]; s.fill(s.rect(0, y, W, y + 1.4), hexc(col) * 1.3)

# ================================================================ 지도의 장소 (혼자 가는 곳: 두 사람을 그리지 않는다)
@scene
def syd_house_day():
    """바다가 벽인 거실: 천장까지 열린 유리, 수평선과 항구, 쪽지가 놓인 아침 식탁"""
    s = Scene('syd', 1401); s.sky(horizon=54, cloud_y=(12, 30)); water(s, 52, H, 1402); shore(s, 52, 1403, 42, .5, x0=230); syt(s, 330, 13, -4, 54); hbridge(s, 246, 296, 51, 14, .5); sails(s, 216, 54, .5, .3); yacht(s, 96, 62, 46); [gull(s, x, y, .9, True) for x, y in ((60, 20), (76, 26), (180, 15))]
    s.fill(s.rect(0, 0, W, 6), hexc('fbf6e8')); s.fill(s.rect(0, 5, W, 7), hexc('e0a83c')); [s.fill(s.rect(x, 0, x + 2.4, 74), hexc('f4ecd8')) or s.fill(s.rect(x + 2.4, 0, x + 3.2, 74), hexc('c8b890')) for x in (0, 80, 162, 244, 326, 406)]
    s.fill(s.rect(0, 72, W, H), s.vgrad([(72, hexc('ecd8b0')), (H, hexc('c8a878'))])); s.fill(s.rect(0, 71, W, 73), hexc('fffaf0')); [s.fill(s.line([(205 + i * 40, 73), (205 + i * 86, H)], 1), hexc('b8966a'), .6) for i in range(-6, 7)]; s.rgb += (s.poly([(250, 73), (330, 73), (290, H), (150, H)]) * .1)[..., None] * hexc('fff4c8')
    s.fill(s.poly([(118, 82), (250, 82), (262, 88), (106, 88)]), hexc('fffcf2')); s.fill(s.rect(106, 88, 262, 90), hexc('d8c8a4')); [s.fill(s.rect(x, 90, x + 4, H), hexc('e0a83c')) for x in (114, 250)]
    s.fill(s.poly([(150, 83), (176, 82.6), (180, 86.4), (151, 87)]), hexc('ffffff')); [s.fill(s.line([(154, a), (173, a - .4)], 1), hexc('5a6a80')) for a in (84, 85.8)]; [s.fill(((s.X - x) / 8) ** 2 + ((s.Y - 84) / 2) ** 2 < 1, hexc('e8e0cc')) or s.fill(((s.X - x) / 5) ** 2 + ((s.Y - 83) / 1.8) ** 2 < 1, hexc(c)) for x, c in ((130, 'd8954a'), (206, 'f0c878'), (234, 'e87858'))]; s.fill(s.rect(188, 76, 194, 84), hexc('f8b030')); s.fill(s.rect(188, 76, 194, 77.4), hexc('fff4d0')); steam_(s, 130, 78, 3)
    s.fill(s.poly([(296, 84), (300, 66), (390, 64), (398, 84)]), hexc('5ab8b0')); s.fill(s.poly([(290, 80), (402, 80), (404, 94), (288, 94)]), hexc('74ccc0')); [s.fill(s.disc(x, 74, 6), hexc(c)) for x, c in ((312, 'f0c050'), (380, 'e87858'))]; palm(s, 32, 98, 44, 1404); s.fill(s.rect(22, 88, 42, H), hexc('e87858')); return s

@scene
def syd_room_day():
    """‘제일 작은 방’: 넓은 침대, 배 그림이 그려진 천장, 창 밖의 바다"""
    s = Scene('syd', 1411); s.fill(np.ones((H, W), bool), hexc('f0e6ce')); w_ = s.rect(210, 14, 372, 66); keep = np.copy(w_); s.fill(w_, s.vgrad([(14, hexc('5cb0cc')), (44, hexc('d4eee4'))]), lit=False); s.fill(w_ & (s.Y > 42), s.vgrad([(42, hexc('6cc4c0')), (66, hexc('2a8c98'))]), lit=False); s.fill(w_ & (s.noise(14, 1.4, 2, seed=1412) > .62) & (s.Y > 43), hexc('eafcf4'), .7, lit=False); s.fill(w_ & (s.noise(26, 5, 3, seed=1413) > .58) & (s.Y < 36), hexc('ffffff'), .85, lit=False)
    [s.fill(s.rect(x, 12, x + 3, 68), hexc('fffaf0')) for x in (208, 262, 316, 370)]; s.fill(s.rect(206, 11, 376, 14) | s.rect(204, 66, 378, 69), hexc('fffaf0')); [s.fill(s.poly([(x, 10), (x + 15 * d, 10), (x + 9 * d, 44), (x + 13 * d, 74), (x, 74)]), hexc('74ccc0')) for x, d in ((198, 1), (386, -1))]
    s.fill(s.poly([(0, 0), (W, 0), (W, 5), (0, 8)]), hexc('fffaf0')); s.fill(s.rect(20, 10, 170, 50), hexc('fbf4e0')); hull = s.poly([(52, 34), (138, 34), (128, 45), (62, 45)]); s.fill(hull, hexc('f8d050')); s.fill(s.poly([(92, 12), (92, 32), (66, 32)]), hexc('f8f0e0')); s.fill(s.poly([(96, 14), (96, 32), (120, 32)]), hexc('e87858')); s.fill(s.rect(93, 10, 95, 34), hexc('9a7c58')); s.fill(s.disc(112, 29, 3.4), hexc('e4bc9c')); s.fill(s.line([(109, 30.4), (112, 29.6), (115, 30.4)], 1), hexc('4a3020')); s.fill(s.line([(40, 47), (56, 45), (70, 48), (90, 45), (110, 48), (130, 45), (150, 47)], 2), hexc('58b8b8'))
    s.fill(s.rect(0, 74, W, H), s.vgrad([(74, hexc('d8b888')), (H, hexc('b8966a'))])); s.fill(s.rect(0, 73, W, 75), hexc('fffaf0')); [s.fill(s.rect(0, y, W, y + 1), hexc('a8865c'), .6) for y in (80, 88)]
    s.fill(s.rect(26, 52, 34, 92), hexc('e0a83c')); s.fill(s.rect(30, 70, 190, 90), hexc('fffdf6')); s.fill(s.rect(30, 78, 190, 92), hexc('74ccc0')); s.fill(s.rect(30, 78, 190, 80), hexc('a8e4d8')); [s.fill(((s.X - x) / 13) ** 2 + ((s.Y - 69) / 5) ** 2 < 1, hexc('ffffff')) for x in (48, 66)]; s.fill(s.rect(34, 92, 40, 99) | s.rect(180, 92, 186, 99), hexc('e0a83c'))
    s.fill(s.rect(206, 78, 236, 98), hexc('c89a5c')); s.fill(s.rect(208, 80, 234, 87), hexc('e0b478')); s.fill(s.rect(219, 82.6, 223, 84.4), hexc('e0a83c')); s.fill(s.poly([(210, 70), (232, 70), (230, 78), (212, 78)]), hexc('f0803c')); s.fill(s.rect(219, 70, 223, 78), hexc('fff4d0')); s.lamps += [(290, 50, 140, hexc('fff4d0'), .5)]
    s.fill(s.poly([(296, 92), (302, 76), (356, 76), (362, 92)]), hexc('f8ecd0')); s.fill(s.rect(292, 90, 366, 95), hexc('e0c898')); return s

@scene
def syd_beach_day():
    """잔치 준비 중인 해변: 줄지어 선 난로, 쌓인 튜브, 멀리 탑"""
    s = Scene('syd', 1421); s.sky(horizon=46, cloud_y=(10, 26)); water(s, 44, H, 1422); syt(s, 96, 12, -4, 46); s.fill(s.poly([(300, 46), (340, 32), (W, 26), (W, 60), (296, 58)]), hexc('a8c094')); s.fill(s.poly([(300, 47), (340, 40), (W, 38), (W, 60), (296, 58)]), hexc('dcc898')); [s.fill(s.rect(x, y, x + 9, y + 7), hexc(c)) or s.fill(s.poly([(x - 1, y), (x + 4.5, y - 4), (x + 10, y)]), hexc('d8785a')) for x, y, c in ((344, 26, 'fbf6e8'), (364, 22, 'f0e0c0'), (386, 20, 'fbf6e8'))]
    m = s.poly([(0, 78), (120, 66), (260, 58), (W, 54), (W, H), (0, H)]); s.fill(m, s.vgrad([(54, hexc('f4e4b8')), (H, hexc('dcc488'))])); s.fill(m & (s.noise(5, 1.6, 2, seed=1423) > .64), hexc('d0b478'), .5); e = s.line([(0, 78), (120, 66), (260, 58), (W, 54)], 3); s.fill(e, hexc('ffffff'), .95, lit=False); s.fill(s.line([(0, 74), (120, 62), (250, 55)], 1), hexc('eafcf4'), .8, lit=False)
    for i in range(9): heater(s, 132 + i * 30, 70 + i * -1.2, .62, False)
    for i in range(6): heater(s, 60 + i * 58, 92 - i * 1.6, 1.0, False)
    r = rnd(1424)
    for i in range(16): x, y = 250 + (i % 6) * 11 + (i // 6) * 5, 96 - (i // 6) * 7; ring(s, x, y, .95, ['f07a6a', '5ab8b0', 'f8d050'][i % 3])
    lionring(s, 330, 92, 1.1); lionring(s, 346, 95, 1.0); fig(s, 208, 88, 2.3, coat='e87858', hair='5a4030'); fig(s, 228, 90, 2.35, coat='fbf6e8', hair='3a2a22'); s.fill(s.rect(212, 70, 232, 72), hexc('b8c0c0')); seal(s, 36, 92, 1.3); [gull(s, x, y, 1, True) for x, y in ((180, 16), (200, 22), (300, 12))]; return s

@scene
def syd_opera():
    """하얀 지붕의 계단: 포개진 조개껍데기 지붕, 샌드위치와 갈매기, 줄에 매달린 청소부"""
    s = Scene('syd', 1431); s.sky(horizon=58, cloud_y=(12, 34)); water(s, 56, 78, 1432); hbridge(s, 10, 92, 54, 22, .3); shore(s, 56, 1433, 44, .5, x1=20); syt(s, 384, 13, -4, 58); s.fill(s.rect(110, 62, 366, 78), hexc('b8a484')); sails(s, 232, 66, 3.0)
    s.fill(s.line([(196, 0), (196, 22)], 1), hexc('4a5a60')); fig(s, 196, 32, 1.5, coat='f0803c', hair='3a2a22'); s.fill(s.rect(199, 26, 203, 29), hexc('74ccc0'))
    for i in range(6): y = 66 + i * 6; s.fill(s.poly([(96 - i * 18, y), (380 + i * 8, y), (384 + i * 8, y + 6), (92 - i * 18, y + 6)]), hexc('e8d8b4') * (1 - i * .025)); s.fill(s.poly([(92 - i * 18, y + 4.4), (384 + i * 8, y + 4.4), (384 + i * 8, y + 6), (92 - i * 18, y + 6)]), hexc('bca47c'))
    r = rnd(1434)
    for x, y, k in ((130, 82, 1.9), (150, 83, 1.9), (318, 84, 2.0), (274, 77, 1.7), (92, 92, 2.3), (346, 94, 2.4)): fig(s, x, y, k, coat=['e87858', '5ab8b0', 'f0c050', 'fbf6e8', '4a7a9a', 'b85a6a'][int(r.integers(6))], hair=['5a4030', 'd8b070', '2a2428'][int(r.integers(3))])
    s.fill(s.rect(95, 80, 100, 82), hexc('f4e0a8')); s.fill(s.rect(349, 81, 354, 83), hexc('f4e0a8')); [gull(s, x, y, k, d=d) for x, y, k, d in ((112, 95, 1.2, -1), (324, 97, 1.3, 1), (334, 99, 1.2, 1), (180, 90, 1.0, 1))]; [gull(s, x, y, 1.1, True) for x, y in ((60, 14), (84, 22), (330, 20))]; return s

@scene
def syd_ferry():
    """초록 페리와 선착장: 난간의 갈매기 둘, 감자튀김 한 봉지"""
    s = Scene('syd', 1441); s.sky(horizon=54, cloud_y=(10, 28)); shore(s, 54, 1442, 36, .45); water(s, 52, H, 1443); hbridge(s, 250, 362, 50, 28, .25); sails(s, 206, 54, .7, .2); syt(s, 392, 10, -4, 54, ring=False)
    P = lambda pts: s.poly(pts); s.fill(P([(52, 58), (222, 58), (232, 70), (216, 78), (60, 78), (42, 70)]), hexc('2a7a58')); s.fill(P([(52, 58), (222, 58), (226, 62), (48, 62)]), hexc('f8e8b0')); s.fill(s.rect(66, 46, 208, 58), hexc('f8ecc8')); [s.fill(s.rect(x, 49, x + 8, 55), hexc('4a7a80')) for x in range(72, 204, 12)]; s.fill(s.rect(60, 44, 214, 47), hexc('2a7a58')); s.fill(s.rect(104, 34, 168, 44), hexc('f8ecc8')); [s.fill(s.rect(x, 36, x + 7, 41), hexc('4a7a80')) for x in range(108, 164, 11)]; s.fill(s.rect(100, 32, 172, 35), hexc('2a7a58')); s.fill(s.rect(130, 20, 142, 32), hexc('d8a840')); s.fill(s.rect(130, 20, 142, 23), hexc('2a5a48')); steam_(s, 137, 16, 5, .5); s.fill(s.rect(44, 77, 226, 79) & (s.noise(5, 1, 1, seed=3) > .3), hexc('ffffff'), .9, lit=False); num(s, '15', 76, 62.6, 1.6, 'f8ecc8', .1)
    planks(s, 86, 'c0a070'); rail(s, 88, 0, W, 15, 'fbf6e8', 34); gull(s, 262, 74, 1.9, d=-1); gull(s, 344, 74, 1.9, d=1); s.fill(P([(294, 88), (314, 88), (317, 76), (291, 76)]), hexc('fbf6e8')); s.fill(P([(294, 88), (314, 88), (315, 83), (293, 83)]), hexc('e87858')); [s.fill(s.line([(296 + i * 2.6, 80), (293 + i * 3.4, 68 + (i * 7) % 4)], 2), hexc('f8c850')) for i in range(8)]; s.fill(s.rect(20, 40, 24, 88), hexc('5a7a7a')); s.fill(s.rect(6, 40, 40, 52), hexc('2a7a58')); num(s, '15', 14, 43, 1.7, 'f8ecc8', .1); return s

@scene
def syd_rocks():
    """항구에서 제일 오래된 돌담길: 천막 시장, 화살표가 새겨진 돌, 부메랑"""
    s = Scene('syd', 1451); s.sky(horizon=60, cloud_y=(8, 24)); hbridge(s, 120, 300, 40, 36, .4); s.fill(s.rect(0, 58, W, H), hexc('c8b48c'))
    r = rnd(1452)
    for x0, x1, y, c in ((0, 78, 8, 'd8bc88'), (78, 132, 20, 'c8a878'), (280, 336, 18, 'd0b080'), (336, W, 6, 'dcc090')):
        m = s.rect(x0, y, x1, 72); s.fill(m, hexc(c)); yy = np.floor(s.Y / 6); s.fill(m & ((s.Y % 6 < .9) | (((s.X + (yy % 2) * 6) % 12) < .9)), hexc(c) * .82, .8); s.fill(s.rect(x0 - 1, y - 2, x1 + 1, y + 1), hexc('8a7458'))
        for xx in range(int(x0) + 8, int(x1) - 8, 20): s.fill(s.rect(xx, y + 10, xx + 9, y + 24), hexc('fbf6e8')); s.fill(s.rect(xx + 1.2, y + 11.2, xx + 7.8, y + 23), hexc('4a7a80')); s.fill(s.rect(xx - 1, y + 24, xx + 10, y + 25.6), hexc('8a7458'))
    s.fill(s.poly([(132, 60), (280, 60), (W, H), (0, H)]), hexc('d0bc94')); [s.fill(s.line([(206 + i * 14, 60), (206 + i * 44, H)], 1), hexc('b09c74'), .6) for i in range(-6, 7)]; [s.fill(s.rect(0, y, W, y + 1) & s.poly([(132, 60), (280, 60), (W, H), (0, H)]), hexc('b09c74'), .6) for y in (64, 70, 78, 89)]
    for x, y, w_, h_, c in ((160, 70, 30, 24, '5ab8b0'), (256, 70, 30, 24, 'e87858'), (62, 90, 78, 46, 'e87858'), (346, 90, 80, 46, '5ab8b0')): tent(s, x, y, w_, h_, c)
    for i, c in enumerate(('d83a3a', 'd84a3a', 'e8604a', 'd83a3a', 'c83a3a')): s.fill(s.disc(36 + i * 10, 77, 3.4), hexc(c)); s.fill(s.rect(35 + i * 10, 73, 38 + i * 10, 74.6), hexc('5a9a58'))
    for i in range(4): x = 318 + i * 15; s.fill(s.poly([(x - 6, 80), (x, 70), (x + 6, 80), (x + 3.6, 80), (x, 74), (x - 3.6, 80)]), hexc('b8744a')); s.fill(s.disc(x, 72.6, 1), hexc('f8d050'))
    s.fill(s.rect(188, 84, 224, 99), hexc('dcc090')); s.fill(s.rect(188, 84, 224, 86), hexc('f0dcb0')); [s.fill(s.line([(194 + i * 8, 95), (197 + i * 8, 90), (200 + i * 8, 95)], 1) | s.line([(197 + i * 8, 90), (197 + i * 8, 97)], 1), hexc('8a6a44')) for i in range(4)]
    for x, y, k, c in ((132, 82, 2.0, 'fbf6e8'), (214, 72, 1.5, 'e87858'), (194, 70, 1.4, '4a7a9a'), (272, 84, 2.1, 'f0c050')): fig(s, x, y, k, coat=c, hair=['5a4030', 'd8b070', '2a2428'][int(r.integers(3))])
    marge(s, 112, 98, 2.7); s.fill(s.rect(119, 86, 130, 96), hexc('5ab8b0')); s.fill(s.line([(118, 80), (120, 86)], 1), hexc('4a4450')); s.fill(s.disc(121.5, 97, 1.8) | s.disc(128, 97, 1.8), hexc('2a2a30')); [s.fill(s.disc(121 + i * 3, 85, 2), hexc('d84a3a')) for i in range(3)]; [s.fill(s.line([(140 + i * 26, 30 + abs(i - 2.5) * 1.6), (166 + i * 26, 30 + abs(i - 1.5) * 1.6)], 1), hexc('8a7458')) for i in range(5)]; [s.fill(s.poly([(x, 31), (x + 6, 31), (x + 3, 37)]), hexc(['e87858', 'f8d050', '5ab8b0'][i % 3])) for i, x in enumerate(range(140, 276, 10))]; return s

@scene
def syd_garden():
    """항구 옆 식물원의 해 질 녘: 큰 무화과나무에서 날아오르는 박쥐들"""
    s = Scene('sydd', 1461); s.sky(horizon=62, cloud_y=(12, 30)); shore(s, 62, 1462, 44, .45, 60); water(s, 60, 74, 1463); syt(s, 262, 13, -4, 62); s.fill(s.rect(0, 72, W, H), hexc('5a7850')); s.fill(s.rect(0, 72, W, H) & (s.noise(5, 2, 2, seed=1464) > .6), hexc('6c8c58'), .8); s.fill(s.poly([(150, H), (236, 74), (250, 74), (230, H)]), hexc('d8b888'))
    for x, w_, seed in ((66, 90, 1465), (366, 74, 1466)):
        s.fill(s.poly([(x - 12, 88), (x - 6, 60), (x - 16, 40), (x, 52), (x + 14, 38), (x + 7, 62), (x + 13, 88)]), hexc('4a3a34')); [s.fill(s.line([(x, 64), (x + a, 90)], 2), hexc('4a3a34')) for a in (-20, -9, 10, 21)]
        r = rnd(seed); m = np.zeros((H, W), bool); L = np.zeros((H, W))
        for i in range(24): a, b, q = x + r.normal(0, w_ * .32), 24 + r.normal(0, 9), r.uniform(8, 14); e = np.hypot((s.X - a) / 1.4, s.Y - b) < q; m |= e; L = np.where(e, (b - s.Y) / q + r.uniform(-.3, .3), L)
        s.fill(m, hexc('2c4c40')); s.fill(m & (L > .1), hexc('3f6650')); s.fill(m & (L > .6), hexc('6c8c58')); ys, xs = np.where(m & (s.Y > 24))
        for i in r.integers(0, len(xs), 22): s.fill(((s.X - xs[i]) / 1.6) ** 2 + ((s.Y - ys[i] - 3) / 3.2) ** 2 < 1, hexc('241c28')); s.fill(s.disc(xs[i], ys[i] + 6, 1.1), hexc('8a5438'))
    r = rnd(1467)
    for i in range(70): t = r.random(); x, y, k = 120 + t * 220 + r.normal(0, 16), 44 - t * 34 + r.normal(0, 7), 1.7 - t * .9; s.fill(s.poly([(x - 5 * k, y - 1.6 * k), (x - 2.4 * k, y - 2.4 * k), (x, y - .4 * k), (x + 2.4 * k, y - 2.4 * k), (x + 5 * k, y - 1.6 * k), (x + 2.6 * k, y + .8 * k), (x, y + 1.6 * k), (x - 2.6 * k, y + .8 * k)]), hexc('241c2c') if t < .7 else hexc('4a3c48'), lit=False)
    fig(s, 196, 96, 2.6, coat='5a8a6a', hair='8a8a90'); s.fill(((s.X - 198) / 13) ** 2 + ((s.Y - 70) / 8) ** 2 < 1, hexc('000000'), 0); s.fill((((s.X - 199) / 13) ** 2 + ((s.Y - 71) / 9) ** 2 < 1) & (s.Y < 71), hexc('e87858')); s.fill(s.rect(198.4, 70, 199.6, 86), hexc('8a6a4a')); return s

@scene
def syd_fishmarket():
    """어시장: 얼음 위의 생선, 펠리컨 세 마리, 뒤집힌 얼음 상자"""
    s = Scene('syd', 1471); s.fill(np.ones((H, W), bool), hexc('d8e8e0')); s.fill(s.rect(0, 0, W, 14), hexc('4a8a90')); [s.fill(s.rect(x, 0, x + 3, 14), hexc('3a7078')) for x in range(0, W, 26)]; [s.glowfill(s.disc(x, 17, 3), hexc('fff0c0'), 1.0) or s.fill(s.poly([(x - 6, 15), (x, 10), (x + 6, 15)]), hexc('e0a83c')) for x in (50, 126, 206, 286, 360)]
    s.fill(s.rect(150, 22, 262, 60), s.vgrad([(22, hexc('7cc4d4')), (44, hexc('dcf0e4'))]), lit=False); s.fill(s.rect(150, 46, 262, 60), hexc('4aacac'), lit=False); boat(s, 200, 56, .8, 1, 'e87858'); [s.fill(s.rect(x, 20, x + 4, 62), hexc('4a8a90')) for x in (148, 260)]
    s.fill(s.rect(0, 74, W, H), hexc('8aa4a4')); s.fill(s.rect(0, 74, W, H) & (s.noise(16, 2, 2, seed=1472) > .58), hexc('b8d4d0'), .7)
    r = rnd(1473)
    for x0, x1 in ((4, 140), (270, 406)):
        s.fill(s.poly([(x0 + 6, 54), (x1 - 6, 54), (x1, 72), (x0, 72)]), hexc('eef8f8')); s.fill(s.poly([(x0 + 6, 54), (x1 - 6, 54), (x1, 72), (x0, 72)]) & (s.noise(2, 1.4, 1, seed=1474) > .6), hexc('c0dce0')); s.fill(s.rect(x0, 72, x1, 84), hexc('2f8c94')); s.fill(s.rect(x0, 72, x1, 74), hexc('5ac0bc'))
        for i in range(11): x, y = x0 + 14 + (i % 6) * 21 + (i // 6) * 9, 59 + (i // 6) * 8; c = ['e88a6a', '8ab0c4', 'c8d4d8', 'f0a050'][int(r.integers(4))]; s.fill(((s.X - x) / 8) ** 2 + ((s.Y - y) / 2.6) ** 2 < 1, hexc(c)); s.fill(s.poly([(x + 6, y), (x + 11, y - 3), (x + 11, y + 3)]), hexc(c) * .9); s.fill(s.disc(x - 5, y - .6, .8), hexc('1c1a20'), lit=False)
    for x, d, k in ((24, 1, 1.5), (52, 1, 1.35), (384, -1, 1.5)): y = 98; s.fill(((s.X - x) / (7 * k)) ** 2 + ((s.Y - y + 7 * k) / (4.4 * k)) ** 2 < 1, hexc('fbf8ee')); s.fill(s.poly([(x - d * 8 * k, y - 8 * k), (x + d * 3 * k, y - 9 * k), (x - d * 4 * k, y - 4 * k)]), hexc('2a2a34')); s.fill(s.line([(x + d * 4 * k, y - 9 * k), (x + d * 3 * k, y - 15 * k), (x + d * 6 * k, y - 18 * k)], 3), hexc('fbf8ee')); s.fill(s.disc(x + d * 6 * k, y - 18 * k, 2 * k), hexc('fbf8ee')); s.fill(s.poly([(x + d * 7 * k, y - 18.6 * k), (x + d * 17 * k, y - 14.6 * k), (x + d * 9 * k, y - 12 * k)]), hexc('f0a050')); s.fill(s.disc(x + d * 6.6 * k, y - 18.6 * k, .6 * k), hexc('1c1a20'), lit=False); s.fill(s.rect(x - 2 * k, y - 3 * k, x - k, y) | s.rect(x + k, y - 3 * k, x + 2 * k, y), hexc('f0a050'))
    s.fill(s.rect(176, 82, 236, 98), hexc('b8d8dc')); s.fill(s.rect(176, 82, 236, 84), hexc('eefafa')); [s.fill(s.rect(176, y, 236, y + 1), hexc('8ab0b8')) for y in (88, 93)]; liam(s, 256, 99, 2.9, harpoon=False); s.fill(s.line([(249, 76), (222, 80), (222, 66)], 4), hexc('c88a62')); s.fill(s.disc(222, 65, 3), hexc('c88a62')); s.fill(s.rect(150, 74, 172, 92), hexc('24403c')); s.fill(s.rect(148.6, 72.6, 173.4, 74), hexc('c89a5c')); num(s, '0', 157, 79, 2.0, 'fbf8ee', .1); return s

@scene
def syd_lighthouse_day():
    """항만사령부의 하얀 등대: 절벽 위, 놋쇠 규칙판, 예인선이 매인 선착장"""
    s = Scene('syd', 1481); s.sky(horizon=58, cloud_y=(10, 30)); water(s, 56, H, 1482); syt(s, 60, 14, -4, 58); shore(s, 56, 1483, 48, .55, x0=90, x1=180)
    c = s.poly([(190, H), (206, 74), (226, 66), (260, 60), (W, 56), (W, H)]); s.fill(c, s.vgrad([(56, hexc('e0c898')), (H, hexc('b89868'))])); s.fill(c & (np.abs((s.Y + s.X * .1) % 9 - 4) < .8), hexc('a8875c'), .7); s.fill(s.poly([(226, 67), (260, 61), (W, 57), (W, 64), (256, 68), (222, 73)]), hexc('8ab07c')); lhouse(s, 306, 64, 1.05); s.fill(s.rect(318, 46, 376, 64), hexc('fbf6e8')); s.fill(s.poly([(314, 47), (326, 37), (370, 37), (380, 47)]), hexc('d8785a')); [s.fill(s.rect(x, 51, x + 7, 58), hexc('4a7a80')) for x in (326, 342, 358)]
    s.fill(s.rect(246, 48, 282, 70), hexc('c08a3c')); s.fill(s.rect(248, 50, 280, 68), hexc('f0c870')); [s.fill(s.rect(252, 56 + i * 3, 274 - (i * 5) % 9, 57 + i * 3), hexc('8a5e28')) for i in range(4)]; s.fill(s.rect(252, 52, 276, 54), hexc('e0b458')); s.fill(s.rect(262, 70, 266, 78), hexc('8a6a44'))
    s.fill(s.poly([(60, 90), (214, 82), (222, 88), (70, 98)]), hexc('c0a070')); [s.fill(s.rect(x, 90, x + 4, H), hexc('8a6a44')) for x in (86, 130, 174)]; boat(s, 122, 84, 1.35, 1, 'd8583c', 'fbf6e8', 'f8ecc8', lamps=False); s.fill(s.rect(94, 56, 100, 66), hexc('2a3a44')); steam_(s, 97, 52, 4, .5); [gull(s, x, y, 1, True) for x, y in ((160, 20), (190, 30), (240, 14))]
    for i, x in enumerate((190, 204)): fig(s, x, 87, 1.9, coat=['f0c050', '4a7a9a'][i], hair='8a8a90')
    n = s.poly([(150, 90), (200, 87), (204, 93), (156, 96)]); s.fill(n & (((s.X + s.Y) % 4 < 1) | ((s.X - s.Y) % 4 < 1)), hexc('fbf6e8'), .9); return s

@scene
def syd_guild():
    """길드 본부 로비: 천장에 매달린 요트, 훈련용 방패, 파이 이름이 붙은 문들"""
    s = Scene('syd', 1491); s.fill(np.ones((H, W), bool), hexc('f4ead0')); s.fill(s.rect(0, 0, W, 5), hexc('e0a83c')); [s.fill(s.rect(x, 5, x + 10, 74), hexc('fffaf0')) or s.fill(s.rect(x + 7, 5, x + 10, 74), hexc('d8c8a4')) for x in (0, 100, 300, 400)]
    [s.fill(s.line([(x, 5), (x2, 26)], 1), hexc('8a7458')) for x, x2 in ((130, 146), (276, 262), (180, 184), (230, 226))]; yacht(s, 206, 40, 150)
    for i, (x, c) in enumerate(((20, '2f8c94'), (60, 'd8785a'), (322, '2f8c94'), (362, 'd8785a'))): s.fill(s.rect(x, 34, x + 26, 74), hexc('c8a878')); s.fill(s.rect(x + 2, 36, x + 24, 74), hexc(c)); s.fill(s.disc(x + 20, 56, 1.2), hexc('f8d050')); s.fill(((s.X - x - 13) / 8) ** 2 + ((s.Y - 28) / 3.6) ** 2 < 1, hexc('e0a050')); s.fill((((s.X - x - 13) / 8) ** 2 + ((s.Y - 27) / 3) ** 2 < 1) & (s.Y < 27.6), hexc('f8d088')); s.fill(s.rect(x + 10, 25, x + 16, 26), hexc('a86a30'))
    s.fill(s.rect(0, 74, W, H), hexc('58a8a4')); [s.fill(s.line([(205 + i * 26, 74), (205 + i * 62, H)], 1), hexc('3f8a88'), .8) for i in range(-9, 10)]; [s.fill(s.rect(0, y, W, y + 1), hexc('3f8a88'), .7) for y in (79, 87)]; s.fill(s.rect(0, 73, W, 75), hexc('e0a83c'))
    s.fill(s.poly([(216, 58), (246, 56), (250, 82), (231, 99), (212, 84)]), hexc('f0c050')); s.fill(s.poly([(231, 57), (246, 56), (250, 82), (231, 99)]), hexc('c8902c')); s.fill(s.disc(231, 76, 7), hexc('fff0b0')); s.fill(s.disc(231, 76, 4), hexc('d8862c'))
    for i, x in enumerate((262, 276, 290)): fig(s, x, 97 - i, 2.4, **FIN)
    fig(s, 120, 98, 2.6, coat='e87858', hair='8a5a3a'); s.fill(s.rect(128, 78, 150, 84), hexc('4a7a80')); s.fill(s.poly([(150, 79), (206, 70), (206, 88), (150, 83)]), hexc('d8f8f8'), .7, lit=False); s.fill(s.poly([(150, 80), (206, 76), (206, 82), (150, 82)]), hexc('ffffff'), .8, lit=False); return s

@scene
def syd_yard():
    """조선소 옆 부두: 용접 불꽃, 드럼통 식탁, 맨 끝의 깜깜한 문"""
    s = Scene('syd', 1501); s.sky(horizon=50, cloud_y=(8, 22)); water(s, 62, H, 1502); [s.fill(s.rect(x, 4, x + 5, 60), hexc('d8785a')) or s.fill(s.poly([(x - 30, 8), (x + 34, 4), (x + 34, 9), (x - 30, 12)]), hexc('d8785a')) or s.fill(s.line([(x - 24, 11), (x - 24, 30)], 1), hexc('4a5a60')) for x in (92, 230)]
    s.fill(s.poly([(116, 62), (112, 26), (282, 22), (300, 62)]), hexc('6a8a94')); s.fill(s.poly([(116, 62), (115, 48), (293, 48), (300, 62)]), hexc('c85a44')); [s.fill(s.rect(x, 22, x + 1, 62), hexc('587880')) for x in range(126, 290, 14)]; [s.fill(s.rect(112, y, 292, y + 1), hexc('587880')) for y in (32, 40)]; [s.fill(s.rect(x, 20, x + 2, 78), hexc('c8a878')) for x in range(120, 300, 30)]; s.fill(s.rect(112, 56, 304, 58), hexc('c8a878'))
    for x, y in ((166, 44), (252, 36)): s.glowfill(s.disc(x, y, 2.2), hexc('ffffff'), 1.4); s.lamps.append((x, y, 34, hexc('c8f0ff'), 1.0)); r = rnd(int(x)); [s.glowfill(s.rect(x + a, y + b, x + a + 1.2, y + b + 1.2), hexc('ffd070'), 1.0) for a, b in zip(r.uniform(-12, 12, 16), r.uniform(-3, 18, 16))]
    s.fill(s.poly([(312, 72), (312, 18), (360, 8), (W, 14), (W, 76)]), hexc('2c4048')); s.fill(s.poly([(312, 18), (360, 8), (W, 14), (W, 17), (360, 11), (312, 21)]), hexc('4a626a')); s.fill(s.rect(336, 30, 396, 74), hexc('12222a')); s.fill(s.rect(365, 30, 367, 74), hexc('2c4048')); [s.fill(s.rect(361, y, 371, y + 6), hexc(c)) or s.fill(s.rect(363, y - 3, 369, y), hexc('8a8a8a')) for y, c in ((40, '8a5a3a'), (50, 'f0d060'), (60, '8a5a3a'))]; s.fill(s.rect(337, 72, 365, 74), hexc('f0c030'), .7)
    s.fill(s.rect(0, 74, W, H), hexc('a8a088')); s.fill(s.rect(0, 73, W, 75.4), hexc('c8c0a4')); s.fill(s.rect(0, 75, W, H) & (s.noise(9, 2, 2, seed=1503) > .62), hexc('948c74'), .7); m = s.rect(320, 78, 400, 92) & (s.noise(8, 2, 2, seed=1504) > .5); s.fill(m, hexc('f4fbfb'), .85)
    for x in (30, 70, 118, 158): s.fill(s.rect(x - 9, 82, x + 9, 98), hexc('d8785a' if x % 4 else '2f8c94')); s.fill(((s.X - x) / 9) ** 2 + ((s.Y - 82) / 2.6) ** 2 < 1, hexc('f0dcb0')); s.fill(s.rect(x - 9, 88, x + 9, 89.4), hexc('000000'), .25)
    r = rnd(1505); [fig(s, x, 96, 2.4, coat=['3a6a80', 'c89a5c', '4a5a60'][i % 3], hair=['5a4030', '8a8a90', '2a2428'][i % 3]) for i, x in enumerate((12, 48, 94, 138, 180))]; [s.fill(s.rect(x - 4, 79, x + 4, 81.6), hexc('f4e0a8')) for x in (30, 70, 118, 158)]; seal(s, 300, 84, 1.2, 1, sleep=True); return s

@scene
def syd_point():
    """사암을 깎아 만든 의자: 물에서 솟은 탑을 마주 본다. 반들반들한 놋쇠판, 낚싯대"""
    s = Scene('syd', 1511); s.sky(horizon=56, cloud_y=(12, 32)); water(s, 54, H, 1512); shore(s, 54, 1513, 44, .5, x1=150); hbridge(s, 24, 96, 52, 20, .45); syt(s, 226, 30, -4, 60); streak(s, 226, 64, 16, 12, 'e8fff8', .7); [gull(s, x, y, 1.1, True) for x, y in ((150, 18), (170, 26), (300, 16), (316, 22))]
    m = s.poly([(0, H), (0, 78), (60, 74), (110, 80), (150, 92), (170, H)]) | s.poly([(262, H), (280, 84), (300, 78), (306, 60), (322, 56), (392, 54), (W, 50), (W, H)]); s.fill(m, s.vgrad([(50, hexc('ecd4a0')), (H, hexc('c09c68'))])); s.fill(m & (np.abs((s.Y + 2 * np.sin(s.X / 11)) % 7 - 3) < .7), hexc('b08c5c'), .7)
    s.fill(s.poly([(300, 80), (306, 60), (322, 56), (326, 80)]), hexc('d8bc88')); s.fill(s.poly([(300, 80), (388, 78), (396, 86), (296, 88)]), hexc('f8e4b4')); s.fill(s.poly([(296, 88), (396, 86), (396, 98), (296, 100)]), hexc('c8a874')); s.fill(s.rect(376, 56, 392, 80), hexc('d8bc88'))
    s.fill(s.rect(334, 62, 366, 75), hexc('a87830')); s.glowfill(s.rect(335.4, 63.4, 364.6, 73.6), hexc('f8d478'), .12); [s.fill(s.rect(339, y, 361 - (i % 2) * 5, y + 1), hexc('8a5e28')) for i, y in enumerate((65.4, 68, 70.6))]; [s.fill(s.disc(x, 77.6, 1.5), hexc(c)) for x, c in ((338, 'd8d8dc'), (343, 'd8954a'), (352, 'e87858'), (360, 'f0d070'))]
    fig(s, 66, 90, 2.6, coat='4a7a80', hair='e0e0dc'); s.fill(s.line([(71, 74), (112, 56), (124, 54)], 1), hexc('8a6a44')); s.fill(s.line([(124, 54), (130, 84)], 1), hexc('fbfbf6'), .8, lit=False); s.fill(s.rect(80, 82, 92, 91), hexc('5ab8b0')); s.fill(s.rect(80, 82, 92, 84), hexc('a8e4d8')); return s

# ================================================================ 이야기 장면: 서울의 금요일 밤
def aroom(s, seed, wall='3c3428', floor='4a3c30'):
    s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc(wall) * .7), (72, hexc(wall) * 1.15)])); s.fill(s.rect(0, 74, W, H), s.vgrad([(74, hexc(floor) * 1.15), (H, hexc(floor) * .8)])); s.fill(s.rect(0, 73, W, 75), hexc('e0a83c'))

@scene
def syd_gold_door():
    """옥션 로비: 금빛 방패가 걸린 회전문, 떨리는 샹들리에, 계단 위의 주인"""
    s = Scene('sydn', 1601); aroom(s, 1601, '44382c', '54443a'); [s.fill(s.rect(x, 0, x + 8, 74), hexc('5c4a38')) or s.fill(s.rect(x, 0, x + 1.4, 74), hexc('e0a83c'), .8) for x in (20, 100, 300, 382)]; [s.fill(s.line([(205 + i * 22, 75), (205 + i * 56, H)], 1), hexc('8a6c4c'), .5) for i in range(-9, 10)]
    # 회전문
    s.fill(s.rect(140, 6, 268, 76), hexc('241e1a')); g = s.rect(146, 12, 262, 74); s.fill(g, s.vgrad([(12, hexc('0a2f40')), (74, hexc('2a7078'))]), lit=False); r = rnd(1602); [s.glowfill(s.rect(x, y, x + 1.4, y + 1.6), hexc(c), .8) for x, y, c in zip(r.uniform(148, 260, 34), r.uniform(28, 70, 34), ['ffd890', 'ff9a6a', 'a8fff0'] * 12)]
    s.fill(s.rect(138, 4, 270, 13), hexc('e0a83c')); s.fill(s.rect(138, 4, 270, 6), hexc('fff0b0')); [s.fill(s.rect(x, 13, x + 3, 74), hexc('e0a83c')) for x in (144, 261)]; s.fill(s.rect(202, 13, 206, 74), hexc('f8d478')); s.fill(s.poly([(204, 14), (168, 18), (168, 74), (204, 76)]), hexc('c8f0f0'), .22, lit=False); s.fill(s.line([(168, 18), (168, 74)], 2), hexc('e0a83c')); s.fill(s.poly([(206, 14), (244, 20), (244, 70), (206, 75)]), hexc('c8f0f0'), .16, lit=False); s.fill(s.line([(244, 20), (244, 70)], 2), hexc('e0a83c'))
    # 방패를 등에 진 사람
    x, y = 214, 96; s.fill(s.poly([(x - 34, 26), (x + 4, 22), (x + 6, 70), (x - 15, 90), (x - 36, 72)]), hexc('f0c050')); s.fill(s.poly([(x - 14, 24), (x + 4, 22), (x + 6, 70), (x - 15, 90)]), hexc('c8902c')); s.fill(s.disc(x - 15, 52, 12), hexc('fff0b0')); s.fill(s.disc(x - 15, 52, 8.6), hexc('d8862c')); s.fill(s.disc(x - 15, 52, 5), hexc('f8d478')); s.fill(s.line([(x - 34, 26), (x + 4, 22), (x + 6, 70), (x - 15, 90), (x - 36, 72), (x - 34, 26)], 1), hexc('fff8d8')); asl(s, x + 8, y + 3, 4.0, arm='up')
    # 샹들리에
    cx, cy = 334, 20; s.fill(s.rect(cx - .6, 0, cx + .8, cy - 6), hexc('e0a83c'))
    for q, yy in ((26, 0), (18, 7), (9, 13)):
        s.fill(((s.X - cx) / q) ** 2 + ((s.Y - cy - yy) / 2) ** 2 < 1, hexc('e0a83c')); [s.glowfill(s.rect(cx + a, cy + yy - 4, cx + a + 1.6, cy + yy - 1), hexc('fff0b0'), 1.1) or s.fill(s.rect(cx + a, cy + yy + 2 + (int(a) % 3), cx + a + 1.2, cy + yy + 6 + (int(a) % 3)), hexc('d8f4f0'), lit=False) for a in np.linspace(-q + 2, q - 3, max(3, q // 4))]
    s.lamps += [(cx, cy + 6, 110, hexc('ffd890'), 1.0), (205, 40, 90, hexc('ffd890'), .7), (60, 20, 80, hexc('ffd890'), .6)]
    [s.fill(np.abs(np.hypot(s.X - cx, (s.Y - cy) * 1.2) - q) < .5, hexc('fff0c8'), .35, lit=False) for q in (34, 40)]
    for i in range(5): s.fill(s.poly([(330 - i * 3, 62 + i * 6), (W, 62 + i * 6), (W, 68 + i * 6), (326 - i * 3, 68 + i * 6)]), hexc('6a5644') * (1 + i * .05)); s.fill(s.rect(330 - i * 3, 62 + i * 6, W, 63.2 + i * 6), hexc('c89a5c'))
    fig(s, 372, 64, 2.8, coat='f0c050', hair='1c1420', legs='c8902c'); s.fill(s.poly([(376, 44), (386, 38), (388, 48)]), hexc('d8342c')); marge(s, 262, 98, 2.7); s.fill(s.rect(268, 80, 275, 88), hexc('e8e0cc')); s.fill(s.rect(269, 81, 274, 83), hexc('5ae0cc'), lit=False)
    fig(s, 78, 98, 2.9, **TAE, sword=True); fig(s, 40, 99, 2.95, **HAN); s.indoor = True; return s

@scene
def syd_stone_break():
    """하역장 옆 휴게실: 자판기 두 대, 긴 의자, 종이컵 옆의 검은 돌"""
    s = Scene('sydn', 1611); s.fill(np.ones((H, W), bool), hexc('4a5c5c')); s.fill(s.rect(0, 46, W, 72), hexc('3c4c4e')); s.fill(s.rect(0, 45, W, 47), hexc('6a8080')); s.fill(s.rect(0, 72, W, H), hexc('3a4444')); s.fill(s.rect(0, 72, W, H) & (s.noise(10, 2, 2, seed=1612) > .6), hexc('465252'), .8); s.fill(s.rect(0, 71, W, 73), hexc('24302f'))
    for x, c, c2 in ((40, '2f8c94', '5ae0cc'), (96, 'c85a44', 'f0b840')):
        s.fill(s.rect(x, 12, x + 46, 84), hexc(c)); s.fill(s.rect(x + 40, 12, x + 46, 84), hexc(c) * .7); s.glowfill(s.rect(x + 4, 17, x + 32, 56), hexc('e8fff4'), .5)
        for j in range(3): [s.fill(s.rect(x + 6 + i * 6.4, 20 + j * 12, x + 10 + i * 6.4, 28 + j * 12), hexc(['e87858', '5ab8b0', 'f0b840', '8a5a3a'][(i + j) % 4]), lit=False) for i in range(4)]; s.fill(s.rect(x + 4, 29 + j * 12, x + 32, 30 + j * 12), hexc('8aa0a0'), lit=False)
        s.fill(s.rect(x + 8, 66, x + 30, 76), hexc('101c20')); s.glowfill(s.rect(x + 35, 26, x + 38, 29), hexc(c2), 1.2); s.lamps.append((x + 20, 44, 80, hexc('d8fff4'), .9))
    s.fill(s.rect(318, 6, 404, 74), hexc('243034')); [s.fill(s.rect(320, y, 402, y + 1), hexc('38484c')) for y in range(10, 74, 5)]; s.fill(s.rect(318, 70, 404, 74), hexc('f0b840')); [s.fill(s.poly([(a, 74), (a + 4, 70), (a + 9, 70), (a + 5, 74)]), hexc('1c2428')) for a in range(318, 400, 10)]
    s.glowfill(s.rect(180, 4, 280, 6), hexc('e8fff4'), .8); s.lamps.append((230, 14, 120, hexc('e0fff4'), .8)); s.fill(s.rect(166, 80, 300, 84), hexc('c89a5c')); s.fill(s.rect(166, 80, 300, 81.4), hexc('f0c888')); [s.fill(s.rect(x, 84, x + 4, 98), hexc('6a5a4a')) for x in (176, 286)]
    [s.fill(s.poly([(x, 71), (x + 9, 71), (x + 8, 80), (x + 1, 80)]), hexc('fbf6e8')) or s.fill(s.rect(x + 1, 74, x + 8, 76), hexc(c)) or steam_(s, x + 4, 66, 3) for x, c in ((196, 'e87858'), (208, '5ab8b0'), (220, 'f0b840'))]
    st = s.poly([(240, 80), (238, 74), (242, 68), (250, 66), (257, 70), (259, 76), (256, 80)]); s.fill(st, hexc('050608'), lit=False); s.fill(s.line([(242, 69), (250, 67), (256, 70)], 1), hexc('2a3440'), lit=False); [s.fill(np.abs(np.hypot(s.X - 249, s.Y - 73) - q) < .5, hexc('c8f4f0'), .4 - q * .01, lit=False) for q in (16, 22, 28)]
    asl(s, 122, 99, 3.4); marge(s, 276, 79, 2.4); fig(s, 336, 99, 2.9, **TAE, sword=True); fig(s, 306, 100, 2.95, **HAN); s.indoor = True; return s

@scene
def syd_jet_cabin():
    """수영장이 있는 비행기: 기울어진 물, 사자 튜브, 창밖의 구름"""
    s = Scene('syd', 1621); s.fill(np.ones((H, W), bool), hexc('f8ecd0')); s.fill(s.rect(0, 0, W, 8), hexc('e0a83c')); s.fill(s.rect(0, 7, W, 9), hexc('fff4d0')); [s.glowfill(s.rect(x, 3, x + 30, 5), hexc('fffaf0'), .6) for x in range(20, 400, 60)]
    for i in range(8):
        x = 26 + i * 52; m = ((s.X - x) / 13) ** 4 + ((s.Y - 30) / 14) ** 4 < 1; s.fill(((s.X - x) / 16) ** 4 + ((s.Y - 30) / 17) ** 4 < 1, hexc('e0c890')); s.fill(m, s.vgrad([(16, hexc('3f9cc4')), (34, hexc('a4dce0')), (44, hexc('fbf2d8'))]), lit=False); s.fill(m & (s.noise(18, 5, 3, seed=1622 + i) + (s.Y - 30) / 36 > .78), hexc('ffffff'), .95, lit=False)
    s.fill(s.rect(0, 54, W, 57), hexc('e0a83c')); s.fill(s.rect(0, 57, W, H), hexc('ecd8b0')); s.fill(s.rect(0, 57, W, H) & (((s.X + s.Y * 2).astype(int) % 16) == 0), hexc('d8bc84'), .6)
    s.fill(s.poly([(86, 66), (324, 66), (344, 94), (66, 94)]), hexc('fffaf0')); p = s.poly([(94, 69), (316, 69), (332, 90), (78, 90)]); s.fill(p, s.vgrad([(69, hexc('4ac8c4')), (90, hexc('8af0e0'))]), lit=False); w_ = p & (s.Y < 73 + (s.X - 205) * .018); s.fill(w_, hexc('c8b890'), lit=False); s.fill(p & (s.noise(12, 1.6, 2, seed=1624) > .6), hexc('eafff8'), .8, lit=False); s.lamps.append((205, 80, 120, hexc('a8fff0'), .5))
    lionring(s, 150, 78, 1.3); ring(s, 262, 82, 1.3); ring(s, 286, 77, 1.0, '5ab8b0'); [s.fill(((s.X - x) / 6) ** 2 + ((s.Y - y) / 1.8) ** 2 < 1, hexc('ffffff'), lit=False) or s.fill(s.disc(x, y - 2, 2), hexc(c)) for x, y, c in ((190, 82, 'e87858'), (212, 78, 'f0b840'), (232, 85, '8a5a3a'))]
    for x, d in ((14, 1), (396, -1)): s.fill(s.poly([(x - d * 14, 96), (x - d * 14, 52), (x, 50), (x + d * 4, 78), (x + d * 24, 78), (x + d * 24, 96)]), hexc('e0a83c')); s.fill(s.poly([(x, 50), (x + d * 4, 78), (x + d * 24, 78), (x + d * 24, 82), (x + d * 1, 82), (x - d * 3, 51)]), hexc('f8d888')); s.fill(s.rect(x - 10, 58, x + 10, 61), hexc('d8583c'), .8)
    s.fill(s.rect(188, 46, 226, 54), hexc('2f8c94')); [s.fill(s.rect(191, y, 222 - (y * 7) % 11, y + 1), hexc('fbf6e8')) for y in (48, 50.4)]
    asl(s, 118, 98, 3.0, arm='up'); marge(s, 352, 99, 2.7); s.fill(s.rect(342, 80, 350, 90), hexc('b85a6a')); s.fill(s.rect(342, 80, 345, 83), hexc('ffffff')); fig(s, 306, 99, 2.8, **TAE); fig(s, 56, 99, 2.85, **HAN); return s

@scene
def syd_harbour_night():
    """밤의 항구: 불 켜진 다리, 물에서 솟은 청록색 탑, 부두에서 기다리는 사령관"""
    s = Scene('sydn', 1631); s.sky(horizon=58, cloud_y=(10, 28)); shore(s, 56, 1632, 34, .35, 130); water(s, 54, H, 1633); hbridge(s, 40, 168, 50, 34, .2, True); sails(s, 214, 57, .8, .05, True); syt(s, 306, 24, -4, 60); [streak(s, x, 58, 3, 12, 'ffd890', .7) for x in (46, 74, 100, 128, 160, 250, 366)]; streak(s, 306, 64, 12, 14, '8af0e0', .7)
    s.lamps += [(306, 40, 120, hexc('8af0e0'), .5), (104, 48, 90, hexc('ffd890'), .5)]
    s.fill(s.poly([(0, 84), (W, 80), (W, H), (0, H)]), hexc('6a5c48')); s.fill(s.poly([(0, 84), (W, 80), (W, 82), (0, 86)]), hexc('a89068')); [s.fill(s.line([(205 + i * 20, 82), (205 + i * 48, H)], 1), hexc('4c4234'), .8) for i in range(-12, 13)]; [s.lamp(x, 58, 44, 1.0, scale=1.2) for x in (24, 150, 262, 392)]
    boat(s, 58, 82, 1.0, 1, 'c84a3a', lamps=True); oliv(s, 214, 97, 3.1); s.fill(s.poly([(219, 82), (226, 80), (225, 86), (219, 87)]), hexc('1c2c40')); liam(s, 250, 98, 2.9); asl(s, 172, 99, 3.0, arm='up'); fig(s, 336, 99, 2.9, **TAE, sword=True); fig(s, 362, 100, 2.95, **HAN); [s.fill(s.poly([(x, 100), (x + 11, 100), (x + 11, 90), (x, 90)]), hexc(c)) for x, c in ((376, '8a5a3a'), (300, '3a5a6a'))]; return s

@scene
def syd_chart_room():
    """해도실: 벽 가득한 바다 지도, 놋쇠 탁자 위에 떠 있는 조그만 바다"""
    s = Scene('syd', 1641); s.fill(np.ones((H, W), bool), hexc('b89468')); r = rnd(1642)
    for i in range(11): x0 = 4 + i * 37; y0 = 4 + (i % 3) * 3; m = s.rect(x0, y0, x0 + 34, y0 + 52); s.fill(m, hexc('f4e8c4')); n = s.noise(12, 9, 3, seed=1643 + i); s.fill(m & (n > .54), hexc('8cc8c0')); s.fill(m & (np.abs(n - .54) < .018), hexc('3a7a80')); s.fill(m & (np.abs(n - .66) < .014), hexc('4a9a9c'), .8); [s.fill(m & s.line([(x0 + a, y0 + b), (x0 + a + 7, y0 + b - 3)], 1), hexc('d8483a')) for a, b in zip(r.uniform(3, 26, 3), r.uniform(6, 48, 3))]; s.fill(m & (s.Y < y0 + 1), hexc('e0a83c'))
    w_ = s.rect(166, 6, 244, 46); s.fill(s.rect(163, 3, 247, 49), hexc('8a6a44')); s.fill(w_, s.vgrad([(6, hexc('5cb0cc')), (28, hexc('d4eee4'))]), lit=False); s.fill(w_ & (s.Y > 28), s.vgrad([(28, hexc('58b8b8')), (46, hexc('1f7f90'))]), lit=False); s.fill(w_ & s.rect(196, 6, 206, 30), hexc('8adccf'), lit=False); s.fill(s.rect(204, 6, 206, 46), hexc('8a6a44')); s.lamps.append((205, 30, 140, hexc('fff4d0'), .6))
    s.fill(s.rect(0, 66, W, H), hexc('8a6a48')); [s.fill(s.rect(0, y, W, y + 1), hexc('6a5038'), .8) for y in (72, 80, 90)]; s.fill(s.rect(0, 65, W, 67), hexc('e0a83c'))
    s.fill(s.poly([(116, 84), (294, 84), (300, 90), (110, 90)]), hexc('c8902c')); s.fill(s.rect(110, 90, 300, 93), hexc('8a5e28')); [s.fill(s.rect(x, 93, x + 6, H), hexc('a87830')) for x in (124, 280)]
    b = s.poly([(122, 62), (288, 62), (296, 85), (114, 85)]); s.fill(b, s.vgrad([(62, hexc('8af0e0')), (85, hexc('2f9ca4'))]), .92, lit=False); s.fill(b & (s.noise(9, 1.4, 2, seed=1660) > .6), hexc('f4fffc'), .9, lit=False); hl = ((s.X - 232) / 26) ** 2 + ((s.Y - 75) / 6) ** 2 < 1; s.fill(hl, hexc('c8b088'), lit=False); s.glowfill(s.line([(214, 75), (224, 73), (232, 76), (244, 74), (252, 77)], 2), hexc('5af0ff'), 1.0); s.fill(s.rect(146, 54, 149, 66), hexc('fbf8ec')); s.glowfill(s.disc(147.5, 54, 1.6), hexc('fff0b0'), 1.0); s.fill(s.rect(176, 40, 180, 66), hexc('8adccf'), lit=False); [s.fill(s.rect(x, 83, x + 5, 88), hexc('ffffff'), .9, lit=False) for x in (118, 140, 170, 206, 260)]
    oliv(s, 206, 60, 2.7, arm='out'); s.fill(s.poly([(224, 50), (238, 47), (240, 61), (226, 62)]), hexc('8af0e0'), .8, lit=False)
    asl(s, 86, 98, 3.0); marge(s, 58, 99, 2.6); liam(s, 330, 98, 2.8, harpoon=False); fig(s, 362, 100, 2.9, **TAE); fig(s, 388, 101, 2.9, **HAN); return s

@scene
def syd_buoy_shed():
    """등대 아래 창고: 물에 뜬 주황색 부표, 해마다 덧칠한 글씨, 조개가 담긴 상자"""
    s = Scene('sydd', 1651); s.fill(np.ones((H, W), bool), hexc('5c4c3c')); [s.fill(s.rect(x, 0, x + 1, 80), hexc('48392c')) for x in range(6, W, 13)]
    d = s.rect(150, 4, 300, 80); s.fill(s.rect(146, 0, 304, 80), hexc('3a2e24')); s.fill(d, s.vgrad([(4, hexc('4a7c8c')), (34, hexc('d89c74')), (50, hexc('ffd890'))]), lit=False); s.fill(d & (s.Y > 50), s.vgrad([(50, hexc('8a9c90')), (80, hexc('1c4c64'))]), lit=False); s.fill(d & (s.Y > 50) & (s.noise(12, 1.3, 2, seed=1652) > .6), hexc('ffe0a0'), .8, lit=False); s.lamps.append((225, 46, 130, hexc('ffc880'), .9)); syt_m = s.poly([(268, 52), (270, 4), (278, 4), (281, 52)]); s.fill(syt_m & d, hexc('a8e0d4'), lit=False)
    s.fill(s.rect(0, 80, W, H), hexc('8a6c4c')); s.fill(s.rect(0, 79, W, 81), hexc('c89a6c')); [s.fill(s.line([(205 + i * 22, 80), (205 + i * 50, H)], 1), hexc('6a5038'), .8) for i in range(-11, 12)]
    P = lambda pts: s.poly([(212 + a, 80 - b) for a, b in pts]); s.fill(P([(-17, 0), (-18, 30), (15, 32), (17, 2)]), hexc('f07830')); s.fill(P([(4, 1), (4, 32), (15, 32), (17, 2)]), hexc('c85c24')); s.fill(((s.X - 210.6) / 16.6) ** 2 + ((s.Y - 49) / 4) ** 2 < 1, hexc('ffa050')); s.fill(P([(-17.6, 9), (-17.8, 21), (4, 22), (4, 10)]), hexc('fbf6e8')); num(s, '8', 202, 60, 2.0, 'c85c24', .1); s.fill(P([(-4, 34), (-4, 46), (-1, 46), (-1, 34)]), hexc('8a8a8a')); s.fill(s.line([(228, 64), (262, 70), (296, 60)], 2), hexc('e0cc9c')); s.fill(s.rect(190, 78, 236, 80), hexc('ffffff'), .8, lit=False)
    for x0, n in ((8, 0), (318, 1)):
        for j in range(3): y = 22 + j * 20; s.fill(s.rect(x0, y, x0 + 84, y + 2.4), hexc('8a6c4c')); [s.fill(s.rect(x0 + 4 + i * 16, y - 9 - (i + j + n) % 3 * 2, x0 + 14 + i * 16, y), hexc(['b8744a', '4a7a80', 'c8a870', '6a5a50', 'e0a83c'][(i * 2 + j + n) % 5])) or s.fill(s.rect(x0 + 6 + i * 16, y + 3, x0 + 11 + i * 16, y + 6), hexc('fbf6e8')) for i in range(5)]
    s.fill(s.rect(104, 74, 132, 88), hexc('8a5a34')); s.fill(s.rect(102, 72, 134, 75), hexc('c08a50')); [s.fill(s.disc(x, 71, q), hexc(c)) for x, q, c in ((110, 3, 'fbe8d8'), (118, 4.4, 'f8c8b0'), (127, 3, 'fbf4e0'))]
    oliv(s, 274, 98, 3.1); fig(s, 158, 99, 3.0, **TAE); return s

@scene
def syd_shield_room():
    """망가진 방패의 방: 벽에 마흔 몇 개, 하나마다 이름표. 가운데 낮은 자리에 구멍 난 한 장"""
    s = Scene('sydn', 1661); s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('24383c')), (72, hexc('3c5450'))])); r = rnd(1662)
    for i in range(44):
        x, y = 14 + (i % 15) * 27 + (i // 15) * 9, 13 + (i // 15) * 21
        if 168 < x < 246 and y > 20: continue
        k = r.uniform(.75, 1.0); c = ['c8902c', '8a9498', 'd8a848', '6a7a80'][int(r.integers(4))]; q = int(r.integers(4)); m = s.poly([(x - 9 * k, y - 9 * k), (x + 9 * k, y - 9 * k), (x + 9 * k, y + 2 * k), (x, y + 10 * k), (x - 9 * k, y + 2 * k)]) if q != 1 else s.disc(x, y, 9 * k)
        s.fill(m, hexc(c)); s.fill(m & (s.X > x + 1), hexc(c) * .74); s.fill(m & (np.hypot(s.X - x, s.Y - y) < 3 * k), hexc('f8e0a0')); 
        if q == 0: s.fill(s.line([(x - 6, y - 8), (x - 1, y), (x - 3, y + 5)], 1), hexc('141e22'))
        if q == 1: s.fill(m & (s.X > x + 4 * k) & (s.Y > y), hexc('30464a'))
        if q == 2: [s.fill(s.line([(x - 7 + j * 4, y - 6), (x - 3 + j * 4, y + 3)], 1), hexc('4a3418')) for j in range(3)]
        s.fill(s.line([(x, y + 9 * k), (x + 2, y + 12 * k)], 1), hexc('c8b890')); s.fill(s.rect(x - 1, y + 11 * k, x + 7, y + 14.4 * k), hexc('fbf6e8'))
    s.fill(s.rect(0, 72, W, H), hexc('6a5844')); s.fill(s.rect(0, 71, W, 73), hexc('e0a83c')); [s.fill(s.rect(0, y, W, y + 1), hexc('54452f'), .8) for y in (79, 89)]
    s.rgb += (s.poly([(196, 0), (218, 0), (262, 78), (150, 78)]) * .16)[..., None] * hexc('ffe8b0'); s.lamps += [(206, 48, 80, hexc('ffd890'), 1.1), (60, 30, 90, hexc('ffd890'), .5), (350, 30, 90, hexc('ffd890'), .5)]
    m = s.poly([(178, 28), (234, 28), (234, 54), (206, 76), (178, 54)]); s.fill(m, hexc('f0c050')); s.fill(m & (s.X > 208), hexc('c8902c')); s.fill(s.line([(178, 28), (234, 28), (234, 54), (206, 76), (178, 54), (178, 28)], 2), hexc('fff0b0')); s.fill(s.disc(205, 47, 7), hexc('0a1216'), lit=False); [s.fill(s.line([(205 + np.cos(a) * 7, 47 + np.sin(a) * 7), (205 + np.cos(a) * 14, 47 + np.sin(a) * 13)], 1), hexc('6a4818')) for a in (.4, 1.5, 2.6, 3.9, 5.2)]; s.fill(s.rect(222, 62, 250, 71), hexc('fbf6e8')); [s.fill(s.rect(225, y, 246, y + 1), hexc('4a4a50')) for y in (64.4, 67.4)]
    s.fill(s.rect(192, 84, 222, 87), hexc('a87c50')); s.fill(s.rect(194, 87, 197, 99) | s.rect(217, 87, 220, 99), hexc('7a5a3a')); fig(s, 128, 99, 3.0, **TAE); s.indoor = True; return s

@scene
def syd_kitchen_night():
    """세 번째 부엌: 의자 두 개, 시리얼 그릇, 냉장고 자석 밑의 사진"""
    s = Scene('sydn', 1671); s.fill(np.ones((H, W), bool), hexc('6a7468')); [s.fill(s.rect(x, 26, x + 1, 56) , hexc('566056')) for x in range(0, W, 9)]; [s.fill(s.rect(0, y, W, y + 1), hexc('566056')) for y in (26, 34, 42, 50)]; s.fill(s.rect(0, 74, W, H), hexc('5c5040')); [s.fill(s.poly([(x + (y - 74) * (x - 205) * .02, y), (x + 14 + (y - 74) * (x + 14 - 205) * .02, y), (x + 14 + (y - 66) * (x + 14 - 205) * .02, y + 8), (x + (y - 66) * (x - 205) * .02, y + 8)]), hexc('74664e')) for j, y in enumerate((74, 82, 90)) for x in range(-6 + (j % 2) * 14, 420, 28)]
    s.fill(s.rect(20, 56, 210, 74), hexc('8a7a60')); s.fill(s.rect(18, 53, 212, 57), hexc('e8dcc0')); [s.fill(s.rect(x, 60, x + 34, 72), hexc('74664e')) for x in range(26, 200, 42)]; s.fill(s.rect(60, 40, 82, 53), hexc('d8583c')); s.fill(s.rect(63, 38, 78, 41), hexc('a8683a')); s.fill(s.rect(63, 36, 78, 38.6), hexc('2a1c18')); steam_(s, 71, 32, 3, .3); [s.fill(s.rect(x, 44, x + 7, 53), hexc(c)) for x, c in ((100, '5ab8b0'), (112, 'f0b840'), (124, 'fbf6e8'))]
    w_ = s.rect(108, 4, 184, 24); s.fill(s.rect(105, 2, 187, 26), hexc('e8dcc0')); s.fill(w_, s.vgrad([(4, hexc('0a2f40')), (24, hexc('2a7078'))]), lit=False); r = rnd(1672); [s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('ffd890'), .7) for x, y in zip(r.uniform(110, 182, 12), r.uniform(16, 23, 12))]; s.fill(s.rect(145, 4, 147, 24), hexc('e8dcc0'))
    s.fill(s.rect(300, 10, 356, 88), hexc('d8e0d8')); s.fill(s.rect(346, 10, 356, 88), hexc('a8b4b0')); s.fill(s.rect(300, 38, 356, 39.4), hexc('8a9894')); s.fill(s.rect(304, 26, 306, 34) | s.rect(304, 46, 306, 60), hexc('6a7874')); s.fill(s.rect(318, 46, 340, 61), hexc('fbf6e8')); s.fill(s.rect(319.4, 47.4, 338.6, 58), hexc('58b8b8')); [s.fill(s.disc(321 + i * 2, 54 - (i % 2), 1.5), hexc(['f0b840', 'e87858', '8a5a3a'][i % 3])) for i in range(9)]; s.fill(s.disc(329, 46, 1.4), hexc('d8342c')); [s.fill(s.disc(x, y, 1.6), hexc(c)) for x, y, c in ((314, 20, 'f0b840'), (324, 28, '5ab8b0'), (336, 19, 'e87858'))]
    s.fill(s.rect(206, 0, 207, 18), hexc('2a3430')); s.fill(s.poly([(194, 26), (200, 17), (213, 17), (219, 26)]), hexc('e0a83c')); s.glowfill(s.rect(197, 26, 216, 28), hexc('fff0b0'), 1.2); s.lamps += [(206, 40, 110, hexc('ffd890'), 1.2)]
    s.fill(s.poly([(152, 80), (260, 80), (268, 86), (144, 86)]), hexc('c89a6c')); s.fill(s.rect(144, 86, 268, 89), hexc('8a6844')); s.fill(s.rect(202, 89, 210, H), hexc('6a5038')); s.fill((((s.X - 184) / 9) ** 2 + ((s.Y - 79) / 5) ** 2 < 1) & (s.Y > 78.4), hexc('5ab8b0')); s.fill(((s.X - 184) / 9) ** 2 + ((s.Y - 78.4) / 1.8) ** 2 < 1, hexc('f0c878')); s.fill(s.rect(222, 64, 234, 81), hexc('f0803c')); s.fill(s.disc(228, 72, 3.4), hexc('f8d050'))
    asl(s, 156, 97, 3.5); fig(s, 262, 98, 3.0, **TAE); s.indoor = True; return s

@scene
def syd_bait_freezer():
    """미끼 창고: 전원 뽑힌 냉동고 안에서 녹지 않는 얼음 한 덩어리"""
    s = Scene('sydn', 1681); s.fill(np.ones((H, W), bool), hexc('34484c')); [s.fill(s.rect(0, y, W, y + 1), hexc('2a3c40')) for y in range(6, 72, 9)]; s.fill(s.rect(0, 74, W, H), hexc('4a4c44')); s.fill(s.rect(0, 74, W, H) & (s.noise(14, 2, 2, seed=1682) > .6), hexc('6a7470'), .6)
    [s.fill(s.line([(x, 0), (x, 20 + (x % 5) * 3)], 1), hexc('8a9890')) or s.fill(((s.X - x) / 3) ** 2 + ((s.Y - 28 - (x % 5) * 3) / 8) ** 2 < 1, hexc('98a8a8')) for x in (30, 46, 62, 344, 362, 380)]; [s.fill(s.rect(x, y, x + 26, y + 13), hexc(c)) or s.fill(s.rect(x, y, x + 26, y + 2), hexc('c8a878')) or s.fill(s.rect(x + 4, y + 5, x + 20, y + 7), hexc('4a3a2a'), .7) for x, y, c in ((8, 74, '8a6a48'), (36, 78, '9a7850'), (18, 61, '7a5c40'), (372, 76, '8a6a48'), (376, 63, '9a7850'))]
    P = s.poly; s.fill(P([(138, 58), (278, 58), (286, 66), (130, 66)]), hexc('8aa8a8')); s.fill(s.rect(130, 66, 286, 96), hexc('d0dcd8')); s.fill(s.rect(130, 66, 286, 96) & (s.noise(5, 4, 3, seed=1683) > .62), hexc('a8683c'), .8); s.fill(P([(138, 58), (146, 14), (270, 14), (278, 58)]), hexc('b8c8c4')); s.fill(P([(146, 54), (152, 19), (264, 19), (270, 54)]), hexc('8aa09c')); s.fill(P([(142, 60), (274, 60), (279, 65), (137, 65)]), hexc('e8f8f8'))
    [s.fill(((s.X - x) / 9) ** 2 + ((s.Y - 62) / 1.8) ** 2 < 1, hexc('7a9cac')) or s.fill(s.disc(x - 6, 61.6, .7), hexc('141e22'), lit=False) for x in (152, 170, 242, 260)]
    ice = P([(186, 64), (182, 52), (190, 40), (204, 34), (220, 38), (230, 50), (226, 64)]); s.glowfill(ice, hexc('9ae4f0'), .55); s.fill(ice & (s.X < 200), hexc('e8ffff'), .7, lit=False); [s.fill(ice & (np.abs(s.Y - (yy - 5 * np.sin((s.X - 182) / 48 * np.pi * 1.3) ** 2)) < .9), hexc('ffffff'), .95, lit=False) for yy in (47, 54, 61)]; s.fill(ice & (s.X > 218), hexc('4aa4bc'), .7, lit=False); s.lamps += [(206, 50, 90, hexc('a8f0ff'), 1.1), (330, 20, 80, hexc('ffd890'), .7)]
    s.fill(s.line([(286, 90), (300, 97), (318, 94)], 1), hexc('1c2428')); s.fill(s.rect(318, 91, 325, 96), hexc('1c2428')); [s.fill(s.line([(321, 90), (321 + a, 84)], 1), hexc('c8d4d0'), .6) for a in (-5, 0, 5)]; s.glowfill(s.disc(330, 12, 3), hexc('ffe0a0'), 1.0); s.fill(s.rect(329.4, 0, 330.6, 9), hexc('1c2428'))
    liam(s, 336, 99, 3.2, harpoon=False); fig(s, 100, 99, 3.05, **HAN); s.indoor = True; return s

@scene
def syd_lighthouse_night():
    """등대 꼭대기: 한 바퀴 도는 불빛, 난간, 식은 홍차"""
    s = Scene('sydn', 1691); s.sky(horizon=64, cloud_y=(14, 34)); shore(s, 62, 1692, 48, .4, 90, 0, 210); water(s, 60, H, 1693); hbridge(s, 60, 132, 59, 18, .3, True); syt(s, 30, 12, -4, 62)
    s.rgb += (s.poly([(300, 22), (300, 32), (0, 6), (0, -30)]) * np.clip((s.X + 60) / 420, 0, 1) * .5)[..., None] * hexc('fff0c0'); s.rgb += (s.poly([(330, 24), (330, 31), (W, 46), (W, 20)]) * .3)[..., None] * hexc('fff0c0')
    s.fill(s.rect(286, 6, 346, 42), hexc('1c3038')); L = s.rect(290, 10, 342, 40); s.glowfill(L, hexc('ffe8a8'), .7); [s.fill(s.rect(x, 10, x + 1.6, 40), hexc('1c3038'), lit=False) for x in (306, 324)]; s.glowfill(s.disc(316, 26, 8), hexc('ffffff'), 1.4); s.fill(s.poly([(280, 8), (316, -8), (352, 8)]), hexc('b84a38')); s.lamps.append((316, 28, 130, hexc('ffe0a0'), 1.2))
    s.fill(s.rect(278, 42, 354, 90), hexc('d8dcd0')); s.fill(s.rect(330, 42, 354, 90), hexc('a0aca4')); s.fill(s.rect(278, 58, 354, 68), hexc('2f7c84')); s.fill(s.rect(100, 86, W, H), hexc('6a7470')); s.fill(s.rect(100, 86, W, 88), hexc('a8b4ac')); rail(s, 88, 100, 280, 17, 'c8d4cc', 20); rail(s, 88, 354, W, 17, 'c8d4cc', 20)
    oliv(s, 226, 98, 3.3); s.fill(s.rect(233, 82, 239, 87), hexc('fbf6e8')); s.fill(s.rect(234, 82.4, 238, 83.6), hexc('8a4a2a')); fig(s, 168, 99, 3.1, **HAN); [streak(s, x, 64, 2, 10, 'ffd890', .6) for x in (64, 96, 128)]; return s

@scene
def syd_yellow_sub():
    """불 꺼진 부두: 쇠사슬에 매달린 노란 잠수정, 세 겹으로 긁힌 바닥, 잠든 물개"""
    s = Scene('sydn', 1701); s.fill(np.ones((H, W), bool), hexc('162a32')); [s.fill(s.rect(x, 0, x + 2, 70), hexc('20383f')) for x in range(10, W, 28)]; s.fill(s.rect(0, 0, W, 8), hexc('0c1a20')); s.fill(s.rect(30, 8, W - 30, 12), hexc('4a5c5c')); w_ = s.rect(330, 16, 392, 40); s.fill(w_, s.vgrad([(16, hexc('0a2f40')), (40, hexc('2a7078'))]), lit=False); s.fill(s.disc(372, 23, 4), hexc('f4f0e0'), lit=False); [s.fill(s.rect(x, 16, x + 1.4, 40), hexc('0c1a20')) for x in (350, 371)]; s.rgb += (s.poly([(330, 40), (392, 40), (300, 96), (180, 96)]) * .13)[..., None] * hexc('a8f0e8')
    s.fill(s.rect(0, 70, W, H), hexc('24363a')); pool = s.poly([(120, 74), (292, 74), (318, H), (94, H)]); s.fill(pool, s.vgrad([(74, hexc('0c3440')), (H, hexc('041a26'))]), lit=False); s.fill(pool & (s.noise(10, 1.4, 2, seed=1702) > .62), hexc('5ac8c8'), .5, lit=False); s.fill(s.line([(120, 74), (292, 74)], 2), hexc('6a7c7c')); s.fill(s.line([(120, 74), (94, H)], 2) | s.line([(292, 74), (318, H)], 2), hexc('e0a83c'), .8)
    [s.fill(s.line([(x, 12), (x, 32)], 1), hexc('8a9898')) for x in (160, 250)]; b = ((s.X - 205) / 58) ** 2 + ((s.Y - 47) / 17) ** 2 < 1; s.fill(b, hexc('f8c830')); s.fill(b & (s.Y > 50), hexc('c8902c')); s.fill(b & (s.Y < 37), hexc('ffe890'), .8); r = rnd(1703)
    for j, (yy, c) in enumerate(((56, '8a6a34'), (59, '6a7478'), (62, 'a8b4b4'))): [s.fill(b & s.line([(x, yy), (x + r.uniform(6, 16), yy + r.uniform(-1, 1))], 1), hexc(c)) for x in r.uniform(150, 250, 14)]
    s.fill(s.rect(186, 24, 222, 34), hexc('f8c830')); s.fill(s.rect(184, 23, 224, 26), hexc('ffe890')); [s.fill(s.disc(x, 45, 6.4), hexc('8a5e28')) or s.fill(s.disc(x, 45, 5), hexc('1c4a5a'), lit=False) or s.fill(s.disc(x - 1.6, 43.4, 1.4), hexc('a8f0f0'), lit=False) for x in (178, 200, 222)]
    s.fill(s.poly([(262, 47), (280, 36), (280, 58)]), hexc('c8902c')); s.fill(s.rect(279, 34, 283, 60), hexc('8a9898')); s.fill(((s.X - 286) / 2.4) ** 2 + ((s.Y - 47) / 12) ** 2 < 1, hexc('a8b4b4')); s.fill(s.poly([(148, 50), (132, 52), (132, 55), (148, 56)]), hexc('8a9898')); seal(s, 206, 25, 1.25, 1, sleep=True)
    fig(s, 66, 99, 3.1, **HAN); s.fill(s.rect(20, 76, 46, 92), hexc('6a5038')); s.fill(s.rect(20, 76, 46, 78), hexc('a87c50')); s.fill(s.line([(24, 74), (42, 66)], 2), hexc('8a9898')); [s.fill(s.rect(356 + i * 11, 78, 364 + i * 11, 87), hexc(c)) or s.fill((np.abs(np.hypot(s.X - 360 - i * 11, s.Y - 77) - 3) < .8) & (s.Y < 77.6), hexc('a8b4b4')) for i, c in enumerate(('8a5a3a', 'e0c050', '8a5a3a'))]; s.lamps += [(205, 46, 90, hexc('c8f4e8'), .6), (66, 80, 50, hexc('c8f4e8'), .4)]; s.indoor = True; return s

def blk(s, x, y, k=1.0):
    """검은 돌"""
    st = s.poly([(x - 9 * k, y), (x - 10 * k, y - 6 * k), (x - 6 * k, y - 11 * k), (x + 2 * k, y - 12 * k), (x + 8 * k, y - 8 * k), (x + 9 * k, y - 2 * k), (x + 6 * k, y)]); s.fill(st, hexc('050608'), lit=False); s.fill(s.line([(x - 6 * k, y - 10 * k), (x + 1 * k, y - 11 * k), (x + 6 * k, y - 7 * k)], 1), hexc('34404c'), lit=False)
def conch(s, x, y, k=1.0):
    """소라"""
    s.fill(s.poly([(x - 8 * k, y), (x - 11 * k, y - 4 * k), (x - 6 * k, y - 9 * k), (x + 2 * k, y - 8 * k), (x + 10 * k, y - 3 * k), (x + 4 * k, y)]), hexc('f8dcc0')); s.fill(((s.X - x + 3 * k) / (4.6 * k)) ** 2 + ((s.Y - y + 3 * k) / (2.4 * k)) ** 2 < 1, hexc('e88a78')); [s.fill(s.line([(x + a * k, y - 8.4 * k + a * .4 * k), (x + (a + 1.6) * k, y - 1.4 * k)], 1), hexc('c8906c')) for a in (1, 4, 7)]; s.fill(s.poly([(x - 6 * k, y - 9 * k), (x - 5 * k, y - 11.6 * k), (x - 3 * k, y - 8.8 * k)]), hexc('fbeedd'))
def veins(s, m, seed, n=14, k=.9):
    """푸른 광맥: 벽을 타고 뻗는 핏줄"""
    r = rnd(seed)
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(0, H); pts = [(x, y)]
        for _ in range(5): x += r.uniform(-16, 16); y += r.uniform(-9, 9); pts.append((x, y))
        s.glowfill(s.line(pts, 1) & m, hexc('5ae0ff'), k)
def diver(s, x, y, k, **kw): fig(s, x, y, k, **{**FIN, **kw}); s.fill(s.rect(x - 1.1 * k, y - 8.6 * k, x + 1.1 * k, y - 7.6 * k), hexc('8af0ff'), lit=False)
def shieldm(s, x, y, k, back=False): m = s.poly([(x - 6 * k, y - 8 * k), (x + 6 * k, y - 8 * k), (x + 6 * k, y + 2 * k), (x, y + 8 * k), (x - 6 * k, y + 2 * k)]); s.fill(m, hexc('f0c050')); s.fill(m & (s.X > x + k), hexc('c8902c')); s.fill(s.disc(x, y - k, 2.6 * k), hexc('fff0b0'))
def garland(s, x0, x1, y, n, seed=1): [s.fill(s.poly([(a, y + 2 * np.sin((a - x0) / (x1 - x0) * np.pi)), (a + 5, y + 2 * np.sin((a - x0) / (x1 - x0) * np.pi)), (a + 2.5, y + 5 + 2 * np.sin((a - x0) / (x1 - x0) * np.pi))]), hexc(['e87858', '5ab8b0', 'f0b840', 'fbf6e8'][i % 4])) for i, a in enumerate(np.linspace(x0, x1 - 5, n))]

@scene
def syd_beach_party():
    """여름이라고 우기는 해변: 난로 백이십 대, 천막, 외투를 팔에 건 손님들, 입구의 주인"""
    s = Scene('syd', 1711); s.sky(horizon=50, cloud_y=(10, 26)); shore(s, 48, 1712, 40, .5, 0, 0, 150); water(s, 48, 66, 1713); syt(s, 330, 15, -4, 50); hbridge(s, 40, 112, 47, 14, .5)
    sand(s, 62, SAND, 1714); s.fill(s.rect(0, 61, W, 63), hexc('fbf6e8'), .8); s.rgb += (s.Y > 62)[..., None] * hexc('ffb060') * .05
    [tent(s, x, 74 + (i % 2) * 2, 34, 24, c) for i, (x, c) in enumerate(((36, 'e87858'), (84, '5ab8b0'), (252, 'f0b840'), (300, 'e87858'), (380, '5ab8b0')))]; garland(s, 104, 232, 40, 16); s.fill(s.rect(103, 38, 105, 80), hexc('c8b088')); s.fill(s.rect(231, 38, 233, 80), hexc('c8b088'))
    [heater(s, x, y, k) for x, y, k in ((14, 72, .8), (60, 71, .75), (122, 71, .8), (214, 71, .8), (276, 72, .8), (326, 72, .8), (352, 73, .85))]; crowd(s, [(x, y, k) for x, y, k in ((24, 78, 1.3), (48, 80, 1.4), (70, 79, 1.3), (98, 82, 1.5), (114, 78, 1.2), (136, 76, 1.1), (222, 78, 1.2), (238, 82, 1.5), (266, 80, 1.4), (290, 81, 1.4), (314, 79, 1.3), (340, 80, 1.4), (366, 82, 1.5), (396, 80, 1.4))], cols=('e87858', '5ab8b0', 'f0b840', 'fbf6e8', '6a4a6a', '3a5a6a'), seed=1715)
    [s.fill(s.rect(x, 80 - h, x + 15, 88), hexc(c)) or s.fill(s.rect(x, 80 - h, x + 15, 82 - h), hexc('fbf6e8')) for x, h, c in ((140, 6, 'b8c0c0'), (156, 12, 'f0b840'), (172, 3, 'c88a5a'))]; lionring(s, 163.5, 61, 1.0)
    [heater(s, x, 99, 1.35) for x in (10, 124, 398)]; asl(s, 206, 100, 3.4, arm='up'); marge(s, 258, 99, 2.7); s.fill(s.rect(263, 78, 270, 86), hexc('fbf6e8')); liam(s, 300, 99, 2.9); s.fill(s.rect(318, 80, 372, 90), hexc('c89a5c')); s.fill(s.rect(316, 78, 374, 81), hexc('f0c888')); [s.fill(((s.X - x) / 4) ** 2 + ((s.Y - 77) / 2) ** 2 < 1, hexc('d89850')) or steam_(s, x, 73, 2, .5) for x in (326, 338, 350, 362)]
    fig(s, 58, 99, 2.9, **TAE); fig(s, 88, 100, 2.95, **HAN); [gull(s, x, y, .8, True) for x, y in ((150, 18), (166, 24), (390, 20))]; gull(s, 344, 77, .8); return s

@scene
def syd_beach_alarm():
    """난로가 한꺼번에 꺼지고 바다가 뒤로 물러난 해변. 금빛 갑옷이 물 쪽을 본다"""
    s = Scene('syd', 1721); s.t = dict(s.t, amb=.86, ambc=(.94, .98, 1.02)); s.sky(horizon=46, cloud_y=(4, 30)); s.fill(s.Y < 46, hexc('5c8c9c'), .4); fog(s, 14, 12, .7, 1722, '7c98a0', 50, 6, .4); syt(s, 330, 15, -4, 44); shore(s, 44, 1723, 38, .55, 0, 0, 130); water(s, 43, 50, 1724)
    wet = s.rect(0, 50, W, 72); s.fill(wet, s.vgrad([(50, hexc('6a8480')), (72, hexc('b8a888'))])); s.fill(wet & (s.noise(16, 1.4, 2, seed=1725) > .58), hexc('a8c8c8'), .7, lit=False); [s.fill(s.line([(a, 72), (205 + (a - 205) * .3, 50)], 1) & wet, hexc('5a706c'), .4) for a in range(-200, 640, 30)]; [s.fill(((s.X - x) / 4) ** 2 + ((s.Y - y) / 1) ** 2 < 1, hexc('c8dce0')) for x, y in ((70, 60), (150, 66), (232, 57), (282, 64), (360, 61))]
    sand(s, 70, 'd8c49c', 1726); [heater(s, x, y, k, False) for x, y, k in ((20, 82, .9), (70, 80, .85), (128, 82, .9), (288, 81, .9), (346, 80, .85), (392, 82, .9))]; tent(s, 50, 84, 34, 24, 'e87858'); tent(s, 366, 86, 36, 25, '5ab8b0')
    s.fill(s.rect(243, 26, 246, 84), hexc('8a9498')); s.fill(s.poly([(238, 32), (224, 25), (224, 41), (238, 36)]), hexc('d8583c')); s.fill(s.poly([(250, 32), (264, 25), (264, 41), (250, 36)]), hexc('d8583c')); s.glowfill(s.disc(244.5, 24, 3), hexc('ff5a3a'), 1.3); s.lamps.append((244, 26, 60, hexc('ff6a4a'), .7)); [s.fill(np.abs(np.hypot(s.X - 244.5, (s.Y - 32) * 1.1) - q) < .6, hexc('ffb0a0'), .4, lit=False) for q in (28, 36, 44)]
    r = rnd(1727); [fig(s, x, y, 1.4, coat=c, arm=a) for x, y, c, a in zip((96, 108, 150, 316, 328, 384), (88, 86, 88, 88, 86, 90), ('e87858', 'f0b840', '3a5a6a', '5ab8b0', 'fbf6e8', '6a4a6a'), (None, 'up', None, None, 'up', None))]
    asl(s, 194, 100, 3.6, gold=True); shieldm(s, 214, 80, 1.5); oliv(s, 270, 99, 3.0, arm='out'); liam(s, 306, 100, 2.9); fig(s, 142, 100, 2.95, **TAE, sword=True); fig(s, 114, 101, 3.0, **HAN); lionring(s, 40, 95, .9); return s

@scene
def syd_boat_deck():
    """항구 어귀의 예인선 위: 여덟 사람, 검게 파인 물, 흰 줄"""
    s = Scene('syd', 1731); s.t = dict(s.t, amb=.86, ambc=(.94, .98, 1.02)); s.sky(horizon=46, cloud_y=(4, 30)); s.fill(s.Y < 46, hexc('5c8c9c'), .4); fog(s, 12, 10, .7, 1732, '7c98a0', 50, 6, .4); syt(s, 60, 14, -4, 48); water(s, 46, H, 1733); s.fill(s.poly([(300, 47), (330, 34), (372, 28), (W, 30), (W, 48)]), hexc('8a8068')); lhouse(s, 366, 30, .42, True); s.fill(s.poly([(0, 47), (0, 38), (20, 42), (34, 47)]), hexc('8a8068'))
    for q, c, a in ((1.0, '4a8a98', .7), (.8, '1c4a5c', .9), (.56, '082030', 1), (.32, '020810', 1)): s.fill(((s.X - 236) / (92 * q)) ** 2 + ((s.Y - 57) / (9 * q)) ** 2 < 1, hexc(c), a, lit=False)
    [s.fill(np.abs(np.hypot((s.X - 236) / 92, (s.Y - 57) / 9) - q) < .03, hexc('d8f4f0'), .7, lit=False) for q in (1.02, .7)]
    s.fill(s.poly([(18, 80), (392, 80), (W, 90), (W, H), (0, H), (0, 90)]), hexc('8a6a4c')); s.fill(s.poly([(18, 80), (392, 80), (392, 82), (18, 82)]), hexc('c89a6c')); [s.fill(s.line([(205 + i * 20, 82), (205 + i * 34, H)], 1), hexc('6a4e36'), .8) for i in range(-10, 11)]; s.fill(s.rect(0, 74, W, 76), hexc('d84a3a')); [s.fill(s.rect(x, 70, x + 3, 82), hexc('fbf6e8')) for x in range(14, 400, 38)]; s.fill(s.rect(0, 70, W, 71.4), hexc('fbf6e8'))
    s.fill(s.rect(4, 34, 62, 92), hexc('fbf6e8')); s.fill(s.rect(0, 30, 68, 36), hexc('d84a3a')); s.fill(s.rect(12, 42, 34, 58), hexc('2a5a6c'), lit=False); s.fill(s.rect(38, 42, 54, 58), hexc('2a5a6c'), lit=False); s.fill(s.rect(4, 62, 62, 65), hexc('2f8c94')); ring(s, 34, 76, 1.1)
    asl(s, 206, 99, 3.5, gold=True); shieldm(s, 226, 80, 1.5); oliv(s, 92, 98, 3.0, arm='out'); liam(s, 340, 98, 3.0); diver(s, 262, 97, 2.6); diver(s, 288, 98, 2.7, hair='c88a4a'); diver(s, 312, 97, 2.6, hair='2a2a34'); fig(s, 164, 99, 2.95, **TAE, sword=True); fig(s, 130, 100, 3.0, **HAN)
    s.fill(s.line([(240, 86), (240, 66), (238, 56)], 1), hexc('fbf6e8'), lit=False); return s

@scene
def syd_abyss_gate():
    """바다 바닥에 누운 문: 한 뼘 열린 틈의 파란 빛, 핏줄 같은 광맥, 어둠 속의 등불 셋"""
    s = Scene('aby', 1741); s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('041422')), (60, hexc('0e3448')), (H, hexc('0a2434'))])); rock = (s.noise(26, 18, 3, seed=1742) > .5) & (s.Y < 66); s.fill(rock, hexc('184052'), .7); veins(s, s.Y < 66, 1743, 18, .7)
    for x, h, w_ in ((30, 70, 16), (92, 58, 13), (318, 58, 13), (384, 70, 16)):
        s.fill(s.rect(x - w_, 66 - h, x + w_, 74), hexc('3a6474')); s.fill(s.rect(x + w_ * .3, 66 - h, x + w_, 74), hexc('24485a')); [s.fill(s.rect(x - w_ + a * w_ / 3, 66 - h, x - w_ + a * w_ / 3 + 1, 74), hexc('1c3a4a')) for a in range(1, 6)]; s.fill(s.poly([(x - w_ - 3, 74), (x - w_, 69), (x + w_, 69), (x + w_ + 3, 74)]), hexc('4a7a8a'))
    [s.fill(s.line([(205 + d * 34, -2), (205 + d * 74, 18), (205 + d * 88, 50)], 5), hexc('c8dcd8')) or s.fill(s.line([(205 + d * 35, 0), (205 + d * 75, 20), (205 + d * 89, 50)], 2), hexc('7a9ca4')) for d in (-1, 1)]; [s.fill(s.line([(205 + d * 16, -2), (205 + d * 46, 16), (205 + d * 58, 44)], 4), hexc('8ab0b4')) for d in (-1, 1)]
    s.fill(s.poly([(172, 14), (238, 14), (244, 58), (166, 58)]), hexc('01060c'), lit=False)
    for x, y, k in ((190, 34, 1.0), (206, 28, .8), (221, 36, .9)): s.glowfill(s.rect(x - 2.6 * k, y - 3 * k, x + 2.6 * k, y + 3 * k), hexc('ffd880'), 1.2); s.fill(s.rect(x - .4, y - 3 * k, x + .4, y + 3 * k), hexc('8a5a28'), lit=False); s.lamps.append((x, y, 26, hexc('ffca70'), .8))
    s.fill(s.rect(0, 66, W, H), hexc('1c4252')); s.fill(s.rect(0, 66, W, H) & (s.noise(12, 2.4, 3, seed=1744) > .56), hexc('2a5a6a'), .8); veins(s, s.Y > 68, 1745, 10, .6)
    P = s.poly; s.fill(P([(132, 70), (278, 70), (304, 90), (106, 90)]), hexc('0a1c28')); s.fill(P([(134, 71), (201, 71), (199, 89), (110, 89)]), hexc('5a8a98')); s.fill(P([(209, 71), (276, 71), (300, 89), (211, 89)]), hexc('4a7888')); s.glowfill(P([(202, 70), (208, 70), (210, 90), (200, 90)]), hexc('8af4ff'), 1.4); s.rgb += (P([(202, 70), (208, 70), (240, 0), (170, 0)]) * .12)[..., None] * hexc('8af4ff'); s.lamps.append((205, 80, 110, hexc('6ae8ff'), 1.0))
    for d in (-1, 1): [s.fill(np.abs(np.hypot((s.X - 205 - d * 46) / 1.9, (s.Y - 80)) - q) < .6, hexc('bfe4e8'), .8) for q in (3, 6)]; s.fill(s.disc(205 + d * 14, 80, 1.8), hexc('e0a83c'))
    asl(s, 170, 99, 3.2, gold=True); shieldm(s, 187, 82, 1.35); oliv(s, 262, 99, 2.7); liam(s, 288, 100, 2.7); diver(s, 316, 98, 2.4); diver(s, 336, 99, 2.4, hair='c88a4a'); diver(s, 358, 98, 2.4, hair='2a2a34'); fig(s, 132, 100, 2.8, **TAE, sword=True); fig(s, 106, 100, 2.85, **HAN); s.indoor = True; return s

@scene
def syd_abyss_hall():
    """신전 안쪽: 천장까지 선 물의 똬리, 그 안의 용, 활짝 열린 문"""
    s = Scene('aby', 1751); s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('031420')), (70, hexc('0c3044')), (H, hexc('082030'))])); veins(s, s.Y < 72, 1752, 16, .6); s.fill(s.rect(0, 74, W, H), hexc('1c4252')); s.fill(s.rect(0, 74, W, H) & (s.noise(12, 2.4, 3, seed=1753) > .56), hexc('2a5a6a'), .8)
    cx, cy = 226, 42; ang = np.arctan2((s.Y - cy) * 1.8, s.X - cx); rad = np.hypot((s.X - cx), (s.Y - cy) * 1.8)
    for r1, c, c2 in ((112, '2f8cb0', '8ae0f0'), (82, '0e3c5c', '3a84a4'), (54, '041420', '1c5068')): m = (rad < r1 + 6 * np.sin(ang * 3 + r1)) & (s.Y < 80); s.fill(m, hexc(c), lit=False); s.fill(m & (np.sin(rad * .34 + ang * 3) > .55) & (rad > r1 - 28), hexc(c2), .75, lit=False); s.glowfill(m & (rad > r1 + 6 * np.sin(ang * 3 + r1) - 2), hexc('c8f8ff'), .5)
    # 똬리 안의 용
    b = [(cx - 26, 56), (cx - 8, 62), (cx + 18, 56), (cx + 26, 42), (cx + 14, 30), (cx - 6, 32), (cx - 12, 42), (cx - 26, 34), (cx - 34, 24)]; s.fill(s.line(b, 9), hexc('5a8e9c')); s.fill(s.line([(a, c - 2) for a, c in b], 3), hexc('a8d8d8')); s.fill(s.poly([(cx - 58, 24), (cx - 44, 15), (cx - 28, 17), (cx - 26, 30), (cx - 42, 31)]), hexc('6aa0ac')); s.fill(s.poly([(cx - 58, 24), (cx - 42, 31), (cx - 56, 28)]), hexc('e8f4ec')); s.glowfill(s.rect(cx - 45, 20.4, cx - 39, 22), hexc('ffe8a0'), 1.2); [s.fill(s.line([(cx - 32, 17), (cx - 20 + a, 6 + a)], 2), hexc('d8e8dc')) for a in (0, 6)]
    s.lamps += [(cx, cy, 150, hexc('58d8f0'), .9)]
    for d, x in ((-1, 88), (1, 366)): s.fill(s.poly([(x, 0), (x + d * 44, 0), (x + d * 44, 92), (x, 82)]), hexc('4a7888')); s.fill(s.poly([(x, 0), (x + d * 6, 0), (x + d * 6, 84), (x, 82)]), hexc('7ab0bc')); [s.fill(np.abs(np.hypot((s.X - x - d * 26), (s.Y - 40) / 1.3) - q) < .7, hexc('8ac0c8')) for q in (6, 11)]; s.fill(s.disc(x + d * 10, 46, 2.6), hexc('e0a83c'))
    asl(s, 170, 100, 3.6, gold=True, arm='up'); s.lamps.append((170, 78, 60, hexc('ffd060'), 1.1)); shieldm(s, 190, 80, 1.5); oliv(s, 118, 98, 2.7); liam(s, 292, 99, 2.9); fig(s, 142, 100, 2.8, **TAE, sword=True); fig(s, 92, 101, 2.85, **HAN); diver(s, 60, 98, 2.4); diver(s, 40, 99, 2.4, hair='c88a4a'); diver(s, 20, 98, 2.4, hair='2a2a34'); s.indoor = True; return s

@scene
def syd_frozen_altar():
    """제단: 부서지다 만 물결 모양의 얼음, 수백 줄의 선, 드릴 자국, 얼어붙은 발자국"""
    s = Scene('aby', 1761); s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('051a28')), (60, hexc('123a4c')), (H, hexc('0c2836'))])); [s.fill(s.rect(0, y, W, y + 1), hexc('082030')) for y in (12, 26, 40, 54)]; [s.fill(s.rect(x + (j % 2) * 19, y, x + (j % 2) * 19 + 1, y + 14), hexc('082030')) for j, y in enumerate((0, 12, 26, 40)) for x in range(8, W, 38)]
    for i in range(5): s.fill(s.poly([(150 - i * 6, 8 + i * 5), (262 + i * 6, 8 + i * 5), (264 + i * 6, 13 + i * 5), (148 - i * 6, 13 + i * 5)]), hexc('2a5666') * (1 - i * .07)); s.fill(s.rect(150 - i * 6, 8 + i * 5, 262 + i * 6, 9 + i * 5), hexc('5a94a4') * (1 - i * .08))
    s.fill(s.rect(0, 60, W, H), hexc('1c4252')); s.fill(s.rect(0, 60, W, H) & (s.noise(12, 2.4, 3, seed=1762) > .58), hexc('2a5a6a'), .6)
    s.fill(((s.X - 206) / 84) ** 2 + ((s.Y - 78) / 15) ** 2 < 1, hexc('2a5868')); s.fill(s.rect(134, 62, 278, 78), hexc('4a7888')); s.fill(((s.X - 206) / 72) ** 2 + ((s.Y - 78) / 12) ** 2 < 1, hexc('3a6474')); top = ((s.X - 206) / 72) ** 2 + ((s.Y - 62) / 11) ** 2 < 1; s.fill(top, hexc('8ab8c0')); [s.fill(s.disc(x, y, 1.6), hexc('06141c'), lit=False) for x, y in ((180, 80), (190, 82), (200, 83))]; [s.fill(s.line([(x - 3, y), (x + 3, y)], 1), hexc('d8f0f0'), .5) for x, y in ((180, 78), (190, 80), (200, 81))]
    q = np.hypot((s.X - 206) / 72, (s.Y - 62) / 11); a = np.arctan2((s.Y - 62) / 11, (s.X - 206) / 72); [s.fill(top & (np.abs(q - z) < .022), hexc('1c4a5a'), .9) for z in (.92, .8, .66)]; s.fill(top & (q > .66) & (q < .92) & ((a * 38 / np.pi % 1) < .34), hexc('1c4a5a'), .8)
    ice = s.poly([(166, 64), (172, 44), (184, 30), (202, 20), (222, 20), (238, 30), (243, 42), (232, 38), (222, 40), (218, 48), (226, 56), (244, 64)]); s.glowfill(ice, hexc('8ae0f4'), .6); s.fill(ice & (s.X + s.Y < 236), hexc('d8faff'), .8, lit=False); [s.fill(s.line([(170 + i * 9, 62), (180 + i * 8, 40 - i * 2), (206 + i * 6, 24 + i)], 1) & ice, hexc('ffffff'), .9, lit=False) for i in range(5)]; r = rnd(1763); [s.fill(s.poly([(x, y - 2.4), (x + 1.8, y), (x, y + 2.4), (x - 1.8, y)]), hexc('c8f8ff'), lit=False) for x, y in zip(r.uniform(236, 266, 8), r.uniform(18, 44, 8))]; s.lamps.append((206, 40, 130, hexc('8af0ff'), 1.3))
    s.glowfill(((s.X - 262) / 7) ** 2 + ((s.Y - 92) / 2.4) ** 2 < 1, hexc('c8f8ff'), .6); s.glowfill(((s.X - 252) / 3) ** 2 + ((s.Y - 92.4) / 2) ** 2 < 1, hexc('c8f8ff'), .6)
    oliv(s, 316, 99, 3.0); asl(s, 348, 100, 3.0, gold=True); liam(s, 384, 100, 2.9, harpoon=False); fig(s, 108, 99, 3.0, **TAE, sword=True); fig(s, 76, 100, 3.05, **HAN); diver(s, 30, 99, 2.6); s.indoor = True; return s

@scene
def syd_beach_dusk():
    """저녁의 언덕과 부두: 담요를 두른 이천 명, 다시 켜진 난로, 커다란 장화를 신은 아이"""
    s = Scene('sydd', 1771); s.sky(horizon=52, cloud_y=(8, 34)); shore(s, 50, 1772, 38, .45, 50, 0, 150); water(s, 50, H, 1773); syt(s, 60, 14, -4, 52); hbridge(s, 92, 156, 49, 14, .45, True)
    s.fill(s.poly([(150, 74), (206, 54), (276, 38), (344, 28), (W, 24), (W, H), (120, H)]), hexc('9a8a5c')); s.fill(s.poly([(150, 74), (206, 54), (276, 38), (344, 28), (W, 24), (W, 27), (344, 31), (276, 41), (206, 57), (150, 77)]), hexc('d8b878')); lhouse(s, 384, 28, .5, True); r = rnd(1774); cols = ['e87858', '5ab8b0', 'f0b840', 'fbf0dc', '8a5a6a', '3a6a7a']
    for i in range(92): x = r.uniform(206, 404); t = (x - 206) / 198; y0 = 58 - 30 * t ** .8; y = y0 + (i / 92) * (82 - y0) + 2; k = .7 + (y - 28) / 60; s.fill(s.poly([(x - 2.6 * k, y), (x - 1.6 * k, y - 5 * k), (x + 1.6 * k, y - 5 * k), (x + 2.6 * k, y)]), hexc(cols[i % 6]) * r.uniform(.85, 1.05)); s.fill(s.disc(x, y - 6.4 * k, 1.5 * k), hexc(['e8c4a4', 'c89068', '9a6a48'][i % 3]))
    [heater(s, x, y, k) for x, y, k in ((226, 62, .7), (262, 58, .7), (304, 54, .75), (346, 56, .8), (392, 60, .85), (286, 78, 1.0), (366, 80, 1.0))]
    s.fill(s.poly([(0, 88), (W, 84), (W, H), (0, H)]), hexc('b08c60')); s.fill(s.poly([(0, 88), (W, 84), (W, 86), (0, 90)]), hexc('f0c890')); [s.fill(s.line([(205 + i * 20, 86), (205 + i * 46, H)], 1), hexc('80623e'), .8) for i in range(-12, 13)]; s.fill(s.rect(148, 66, 156, 98), hexc('7a5a3a')); s.fill(s.rect(147, 64, 157, 67), hexc('fbf6e8')); s.fill(s.rect(149.6, 70, 150.6, 74), hexc('fbf6e8'), lit=False); [s.fill(s.rect(149, y, 155 - y % 3, y + 1), hexc('fbf6e8'), lit=False) for y in (76, 79, 82)]
    boat(s, 46, 84, 1.05, 1, 'c84a3a', lamps=True); asl(s, 196, 100, 3.7); diver(s, 206, 78, 2.0); fig(s, 224, 100, 1.9, hair='c87a4a', coat='f0b840', legs='2f6a74'); s.fill(s.rect(220, 93, 224, 100) | s.rect(225, 93, 229, 100), hexc('2f6a74')); oliv(s, 132, 99, 3.0); s.fill(s.rect(137, 82, 140, 84), hexc('fbf6e8')); liam(s, 330, 99, 2.8); fig(s, 262, 99, 2.9, **TAE, sword=True); fig(s, 288, 100, 2.95, **HAN); return s

@scene
def syd_night_shore():
    """사람들이 돌아간 밤의 물가: 소라와 검은 돌을 나란히 놓고 앉은 두 사람"""
    s = Scene('sydn', 1781); s.sky(horizon=54, cloud_y=(20, 36)); shore(s, 52, 1782, 40, .4, 90, 0, 170); water(s, 50, 78, 1783); syt(s, 318, 14, -4, 54); hbridge(s, 60, 126, 49, 15, .3, True); [streak(s, x, 54, 2.4, 9, 'ffd890', .6) for x in (66, 84, 102, 120, 146)]; streak(s, 318, 58, 11, 16, '8af0e0', .6)
    sand(s, 76, '8a8468', 1784); s.fill((np.abs(s.Y - 76 - 1.4 * np.sin(s.X / 22)) < 1), hexc('d8f4ec'), .9, lit=False); s.fill((np.abs(s.Y - 80 - 1.2 * np.sin(s.X / 17 + 1)) < .6), hexc('a8d0cc'), .6, lit=False)
    fig(s, 168, 96, 2.8, **TAE); fig(s, 244, 96, 2.85, **HAN); [s.fill(((s.X - x) / 11) ** 2 + ((s.Y - 97) / 2) ** 2 < 1, hexc('4a4838'), .7) for x in (168, 244)]
    conch(s, 199, 95, .9); blk(s, 217, 95, .72); [s.fill(np.abs(np.hypot(s.X - 208, (s.Y - 90) * 1.3) - q) < .5, hexc('c8f8f0'), .5 - q * .012, lit=False) for q in (18, 24, 30)]; s.lamps += [(208, 86, 70, hexc('a8f0e0'), .6)]
    [heater(s, x, 92, 1.1, x == 92) for x in (26, 60, 92, 352, 386)]; s.fill(s.rect(296, 90, 306, 97), hexc('6a5a7a')); s.fill(s.rect(300, 87, 302, 90), hexc('6a5a7a')); return s

@scene
def syd_jet_window():
    """돌아가는 비행기: 물을 뺀 수영장, 구름 위의 아침, 서류를 안은 집사"""
    s = Scene('syd', 1791); s.fill(np.ones((H, W), bool), hexc('f8ecd0')); s.fill(s.rect(0, 0, W, 6), hexc('e0a83c')); s.fill(s.rect(0, 5, W, 7), hexc('fff4d0'))
    m = ((s.X - 205) / 116) ** 4 + ((s.Y - 34) / 24) ** 4 < 1; s.fill(((s.X - 205) / 121) ** 4 + ((s.Y - 34) / 28) ** 4 < 1, hexc('e0c890')); s.fill(m, s.vgrad([(10, hexc('2f8cb8')), (32, hexc('9ad8e0')), (46, hexc('fbf2d8'))]), lit=False); s.fill(m & (s.noise(40, 6, 3, seed=1792) + (s.Y - 34) / 30 > .74), hexc('ffffff'), .96, lit=False); s.fill(m & (s.Y > 50), hexc('e4f0f0'), .8, lit=False); s.fill(m & s.poly([(230, 58), (330, 34), (334, 37), (262, 58)]), hexc('d8dcd8')); s.fill(m & s.poly([(318, 38), (330, 26), (334, 27), (330, 37)]), hexc('e0a83c')); s.lamps.append((205, 34, 150, hexc('fff4d0'), .7))
    for x in (26, 384): o = ((s.X - x) / 13) ** 4 + ((s.Y - 32) / 14) ** 4 < 1; s.fill(((s.X - x) / 16) ** 4 + ((s.Y - 32) / 17) ** 4 < 1, hexc('e0c890')); s.fill(o, s.vgrad([(18, hexc('3f9cc4')), (46, hexc('fbf2d8'))]), lit=False)
    s.fill(s.rect(0, 64, W, H), hexc('ecd8b0')); s.fill(s.rect(0, 62, W, 65), hexc('e0a83c')); s.fill(s.poly([(116, 72), (296, 72), (314, 94), (98, 94)]), hexc('fffaf0')); p = s.poly([(123, 75), (289, 75), (303, 91), (109, 91)]); s.fill(p, hexc('8ac8c0')); [s.fill(p & s.line([(205 + i * 14, 75), (205 + i * 18, 91)], 1), hexc('d8f0ea')) for i in range(-7, 8)]; [s.fill(p & (np.abs(s.Y - y) < .5), hexc('d8f0ea')) for y in (79, 84)]; s.fill(((s.X - 214) / 26) ** 2 + ((s.Y - 87) / 2.6) ** 2 < 1, hexc('4ab8b8'), .9, lit=False); lionring(s, 152, 82, 1.15)
    for x, d in ((14, 1), (396, -1)): s.fill(s.poly([(x - d * 14, 96), (x - d * 14, 56), (x, 54), (x + d * 4, 80), (x + d * 24, 80), (x + d * 24, 96)]), hexc('e0a83c')); s.fill(s.poly([(x, 54), (x + d * 4, 80), (x + d * 24, 80), (x + d * 24, 84), (x + d, 84), (x - d * 3, 55)]), hexc('f8d888'))
    marge(s, 338, 99, 2.9); s.fill(s.rect(328, 76, 340, 88), hexc('fbf6e8')); s.fill(s.rect(329, 78, 338, 79) | s.rect(329, 81, 337, 82) | s.rect(329, 84, 338, 85), hexc('8a8a94')); s.fill(s.rect(326, 74, 342, 76), hexc('b85a6a')); asl(s, 250, 99, 3.1); fig(s, 76, 99, 2.9, **TAE); fig(s, 50, 100, 2.95, **HAN); return s

@scene
def yeonnam_shadows():
    """연남동의 일요일 오후: 서른 명 줄, 선글라스를 낀 산책객, 그림 그리는 학생, 흰 풍선 장수"""
    s = Scene('sp', 1801); s.sky(horizon=50, cloud_y=(8, 22)); s.skyline(54, 38, 1801, .5, 'b2', .05); s.fill(s.rect(0, 58, W, H), hexc('c2bab0')); [s.fill(s.rect(0, y, W, y + 1), hexc('b0a69a'), .7) for y in (66, 76, 88)]
    for x0, x1, y0, c in ((0, 74, 8, 'c48a78'), (74, 190, 2, 'f0dcc0'), (246, 330, 6, 'a8b4a0'), (330, W, 12, 'b89a88')): s.fill(s.rect(x0, y0, x1, 66), hexc(c)); s.fill(s.rect(x0, y0, x1, y0 + 3), hexc(c) * .72); s.fill(s.rect(x1 - 1, y0, x1, 66), hexc(c) * .7); [s.fill(s.rect(x, y0 + 9, x + 12, y0 + 22), hexc('d8ecf0')) or s.fill(s.rect(x + 5.4, y0 + 9, x + 6.4, y0 + 22), hexc('ffffff')) for x in range(x0 + 8, x1 - 12, 21)]
    # 마카롱 가게
    s.fill(s.rect(84, 40, 180, 66), hexc('8a5a4a')); g = s.rect(88, 43, 150, 63); s.fill(g, hexc('fff4e4')); [s.fill(((s.X - x) / 3) ** 2 + ((s.Y - y) / 1.9) ** 2 < 1, hexc(c)) for j, y in enumerate((49, 56)) for x, c in zip(range(93, 150, 8), ['f4a8b8', 'c8e0a8', 'f8d888', 'c8a8d8', 'e87858', 'a8d8e0', 'f4a8b8', 'c89a78'][j:] + ['f8d888'])]; [s.fill(s.rect(88, y, 150, y + 1), hexc('d8b898')) for y in (52, 59)]; s.fill(s.rect(156, 43, 174, 66), hexc('d8ecf0')); [s.fill(s.poly([(80 + i * 13, 34), (93 + i * 13, 34), (92 + i * 13, 43), (79 + i * 13, 43)]), hexc('f4a8b8' if i % 2 else 'fffaf4')) for i in range(8)]; s.fill(s.disc(132, 27, 7), hexc('f4a8b8')); s.fill(s.rect(125, 26, 139, 28.4), hexc('fff4e4'))
    r = rnd(1802); crowd(s, [(178 - i * 11.5 + r.uniform(-1.5, 1.5), 74 + r.uniform(-1, 1), 1.45) for i in range(15)], cols=('e8a090', '8ab0c0', 'f0d0a0', 'b0a8c8', 'fbf6e8', '8aa888'), seed=1803)
    # 나무와 그늘
    s.fill(s.rect(216, 24, 221, 68), hexc('8a6a50')); s.fill((((s.X - 218) / 26) ** 2 + ((s.Y - 20) / 17) ** 2 < 1) & (s.noise(4, 4, 2, seed=1804) > .3), hexc('8ab870')); s.fill((((s.X - 214) / 20) ** 2 + ((s.Y - 14) / 10) ** 2 < 1) & (s.noise(4, 4, 2, seed=1805) > .5), hexc('b0d488'))
    # 세 그림자: 산책객 · 학생 · 풍선 장수
    fig(s, 268, 82, 2.0, hair='2a2a34', coat='8a94a0', legs='3a3e4a'); s.fill(s.rect(265.6, 64.6, 270.6, 66.4), hexc('14141c'), lit=False); s.fill(s.rect(300, 78, 322, 80), hexc('a87c50')); s.fill(s.rect(302, 80, 304, 88) | s.rect(318, 80, 320, 88), hexc('6a5040')); fig(s, 311, 84, 2.0, hair='3a2a28', coat='6aa0a8', legs='3a4a5a'); s.fill(s.poly([(313, 72), (324, 69), (325, 78), (314, 80)]), hexc('fffdf6'))
    fig(s, 372, 84, 2.1, hair='6a6a70', coat='d8d4cc', legs='8a8a90'); [s.fill(s.line([(376, 72), (x, y + 5)], 1), hexc('a8a49c')) or s.fill(((s.X - x) / 5) ** 2 + ((s.Y - y) / 6) ** 2 < 1, hexc('ffffff')) or s.fill(((s.X - x - 1.6) / 2.6) ** 2 + ((s.Y - y + 1) / 4) ** 2 < 1, hexc('e4e8ec')) for x, y in ((364, 40), (376, 34), (388, 41), (370, 50), (383, 52))]
    fig(s, 118, 99, 2.8, **TAE); fig(s, 146, 100, 2.85, **HAN); s.fill(s.poly([(196, 86), (212, 86), (214, 99), (194, 99)]), hexc('8a6a50')); s.fill(s.rect(197, 88, 211, 95), hexc('fffaf0')); [s.fill(s.rect(199, y, 208, y + 1), hexc('8a5a4a')) for y in (89.6, 92.4)]; return s

@scene
def yeonnam_wallroom():
    """막다른 골목: 보이지 않는 벽에 볼을 붙인 세 사람, 마카롱 상자 다섯 개"""
    s = Scene('sp', 1811); s.sky(horizon=30, cloud_y=(4, 14)); s.fill(s.rect(0, 26, W, 74), hexc('b88a78'))
    for j, y in enumerate(range(26, 74, 6)): s.fill(s.rect(0, y, W, y + .9), hexc('96685a')); [s.fill(s.rect(x, y, x + .9, y + 6), hexc('96685a')) for x in range((j % 2) * 7, W, 14)]
    s.fill(s.rect(0, 24, W, 27), hexc('d8c4b0')); s.fill(s.poly([(0, 0), (70, 8), (70, 74), (0, 92)]), hexc('e8d4b8')); s.fill(s.poly([(66, 8), (70, 8), (70, 74), (66, 75)]), hexc('b89a80')); s.fill(s.poly([(W, 0), (342, 8), (342, 74), (W, 92)]), hexc('9aa896')); s.fill(s.poly([(342, 8), (346, 8), (346, 75), (342, 74)]), hexc('6a7a6a')); [s.fill(s.poly([(x, 24), (x + 18, 26), (x + 18, 46), (x, 47)]), hexc('d8ecf0')) for x in (14, 40)]; [s.fill(s.poly([(x, 26), (x + 18, 24), (x + 18, 47), (x, 46)]), hexc('d8ecf0')) for x in (354, 380)]
    s.fill(s.poly([(70, 73), (342, 73), (W + 30, H), (-30, H)]), hexc('c2bab0')); s.fill(s.rect(76, 60, 98, 76), hexc('5a8a6a')); s.fill(s.rect(75, 58, 99, 61), hexc('7ab088')); [s.fill(s.rect(x, 62, x + 8, 74), hexc('c87a52')) or s.fill(s.disc(x + 4, 58, 6), hexc('7aa860')) for x in (310, 324)]; s.fill(s.rect(170, 34, 200, 52), hexc('fffaf0')); [s.fill(s.rect(173, y, 196 - y % 5, y + 1), hexc('8a5a4a')) for y in (38, 42, 46)]
    # 벽
    p = s.poly([(214, 10), (306, 16), (306, 92), (214, 98)]); s.fill(p, hexc('d8f4ff'), .2, lit=False); s.fill(s.line([(214, 10), (306, 16), (306, 92), (214, 98), (214, 10)], 1), hexc('ffffff'), .85, lit=False); [s.fill(p & s.line([(a, 8), (a - 26, 100)], 2), hexc('ffffff'), .4, lit=False) for a in (246, 254, 296)]
    fig(s, 236, 94, 2.8, hair='2a2a34', coat='8a94a0', legs='3a3e4a', arm='out'); s.fill(s.rect(233, 69, 239, 71.4), hexc('14141c'), lit=False); fig(s, 260, 93, 2.7, hair='3a2a28', coat='6aa0a8', legs='3a4a5a', arm='up'); fig(s, 285, 93, 2.8, hair='6a6a70', coat='d8d4cc', legs='8a8a90'); s.fill(((s.X - 296) / 5) ** 2 + ((s.Y - 50) / 6) ** 2 < 1, hexc('ffffff')); s.fill(s.line([(296, 56), (291, 74)], 1), hexc('a8a49c')); [s.fill(((s.X - x) / 3.4) ** 2 + ((s.Y - y) / 2) ** 2 < 1, hexc('ffffff'), .7, lit=False) for x, y in ((240, 72), (264, 71), (281, 71))]
    s.fill(s.rect(110, 82, 186, 86), hexc('a87c50')); s.fill(s.rect(112, 86, 116, 99) | s.rect(180, 86, 184, 99), hexc('7a5a3a')); [s.fill(s.rect(114 + i * 14, 75, 126 + i * 14, 82), hexc('fff4f4')) or s.fill(s.rect(114 + i * 14, 75, 126 + i * 14, 77), hexc('f4a8b8')) or s.fill(s.rect(119.4 + i * 14, 75, 120.6 + i * 14, 82), hexc('e87890')) for i in range(5)]
    fig(s, 90, 99, 2.95, **TAE); fig(s, 200, 100, 3.0, **HAN, arm='out'); return s

@scene
def taeha_shell_row():
    """밤의 원룸: 식탁 위에 한 줄로 놓인 조개 열한 개, 신문지, 낡은 점퍼 차림의 손님, 창밖의 흰 탑"""
    s = Scene('spn', 1821); s.t = dict(s.t, wall='b8a88c', wall2='9c8c72', floor='8a6844', trim='6a5a40', amb=.72); s.room(bx0=100, bx1=312, by0=9, by1=66, windows=0); s.window(122, 12, 190, 44, 'rect'); w_ = s.rect(123, 13, 189, 43); s.fill(w_, s.vgrad([(13, hexc('141c3c')), (43, hexc('3a4a74'))]), lit=False); r = rnd(1822); [s.glowfill(s.rect(x, y, x + 1.4, y + 1.4), hexc('ffd890'), .6) for x, y in zip(r.uniform(125, 187, 18), r.uniform(34, 42, 18))]; s.glowfill(s.poly([(160, 43), (162, 13), (169, 13), (171, 43)]), hexc('f4f8ff'), .7); s.fill(s.rect(155, 12, 157, 44), hexc('6a5a40'))
    s.fill(s.rect(118, 44, 194, 47), hexc('a88a62')); [s.fill(s.rect(x, 39, x + 6, 44), hexc('c87a52')) or s.fill(s.disc(x + 3, 37, 3), hexc('5a9a5a')) for x in (124,)]
    s.fill(s.rect(210, 40, 308, 66), hexc('b0a488')); s.fill(s.rect(208, 37, 310, 41), hexc('d8ccb4')); [s.fill(s.rect(x, 44, x + 20, 64), hexc('c4b898')) for x in (212, 235, 258)]; s.fill(s.rect(282, 12, 308, 66), hexc('c0c8cc')); s.fill(s.rect(282, 30, 308, 31), hexc('8a9498')); s.fill(s.rect(218, 29, 236, 37), hexc('c8a048')); s.fill(s.rect(216, 28, 238, 30), hexc('e0ba60'))
    s.pendant(206, 0, 10, 180, 1.0); s.glowfill(s.rect(199, 10, 213, 12), hexc('fff0c8'), .8)
    s.fill(s.poly([(110, 78), (302, 78), (312, 87), (100, 87)]), hexc('c0905c')); s.fill(s.rect(100, 87, 312, 90), hexc('8a6442')); s.fill(s.rect(108, 90, 113, 101) | s.rect(299, 90, 304, 101), hexc('6a4c34'))
    [s.fill(((s.X - 122 - i * 12.6) / (2 + i * .28)) ** 2 + ((s.Y - 82 + i * .12) / (1.4 + i * .2)) ** 2 < 1, hexc(['f8d8c4', 'fbf4e4', 'f0b8a0', 'e8dcc8', 'd8a890'][i % 5])) or s.fill(s.line([(122 + i * 12.6, 81 - i * .3), (122 + i * 12.6, 83 + i * .1)], 1), hexc('b8886c')) for i in range(11)]; s.fill(s.poly([(258, 80), (270, 79), (273, 85), (257, 86)]), hexc('d8d4c8')); s.fill(s.rect(260, 82, 268, 83), hexc('8a8a88'))
    s.fill(s.rect(282, 70, 302, 81), hexc('b8905c')); s.fill(s.rect(282, 70, 302, 72), hexc('d8b07c')); s.fill(s.poly([(278, 70), (284, 66), (287, 70)]), hexc('c89c68')); [s.fill(s.poly([(x, 97), (x + 8, 94), (x + 12, 98), (x + 4, 100)]), hexc('d0ccc0')) for x in (136, 246, 166)]
    fig(s, 78, 99, 3.2, **TAE); fig(s, 334, 99, 3.25, hair='a8a8b0', coat='8a7a5c', legs='4a4840'); s.fill(s.rect(329.6, 76, 338.4, 78), hexc('6a5c44')); return s

@scene
def hq_roof_two_towers():
    """옥상의 밤: 전광판 속 뉴욕의 탑과 강 건너 서울의 탑이 같은 박자로 밝아진다. 여행 가방 둘과 사자 튜브"""
    s = Scene('spn', 1831); s.sky(horizon=60, cloud_y=(10, 26)); s.skyline(60, 24, 1831, .35, 'b2', .15, wins=110); tower(s, 304, 17, base=60); cloud_cap(s, 304, 22); s.glowfill(s.poly([(299, 60), (300, 0), (308, 0), (309, 60)]), hexc('ffffff'), .5); river(s, 60, 66); s.fill(s.rect(0, 66, W, H), hexc('3c4052')); s.fill(s.rect(0, 66, W, H) & ((s.Y.astype(int) % 9) == 0), hexc('343848'))
    # 전광판
    s.fill(s.rect(44, 6, 168, 52), hexc('1a1c2c')); s.fill(s.rect(96, 52, 102, 60) | s.rect(112, 52, 118, 60), hexc('1a1c2c')); b = s.rect(47, 9, 165, 49); s.fill(b, s.vgrad([(9, hexc('26305c')), (44, hexc('8a6a94'))]), lit=False); r = rnd(1832); x = 48
    while x < 163: w_ = r.uniform(5, 11); h = r.uniform(8, 22); s.fill(b & s.rect(x, 44 - h, x + w_, 44), hexc('1c2448'), lit=False); [s.fill(s.rect(x + 1 + i * 3, 44 - h + 3 + j * 4, x + 2 + i * 3, 44 - h + 4.4 + j * 4), hexc('ffd890'), lit=False) for i in range(int(w_ // 3)) for j in range(int(h // 5)) if r.random() < .5]; x += w_ + .6
    s.glowfill(s.poly([(98, 44), (101, 9), (111, 9), (114, 44)]), hexc('f4f8ff'), 1.0); [s.fill(s.rect(97, y, 115, y + 1), hexc(c), .8, lit=False) for y, c in ((16, 'ff8a9a'), (24, '8ad0ff'), (32, 'ffe08a'), (40, 'a8ffb0'))]; s.fill(s.rect(47, 44, 165, 49), hexc('c83a4a'), lit=False); [s.fill(s.rect(a, 46, a + 5, 47.4), hexc('ffffff'), lit=False) for a in range(52, 160, 8)]; s.emis = np.where(b[..., None], np.maximum(s.emis, s.rgb * .35), s.emis); s.lamps += [(106, 34, 110, hexc('a8b8ff'), .8), (304, 30, 110, hexc('f4f8ff'), .7)]
    for cx in (106, 304): [s.fill((np.abs(np.hypot(s.X - cx, (s.Y - 28)) - q) < .6) & (s.Y < 60), hexc('ffffff'), .3, lit=False) for q in (30, 38)]
    s.fill(s.rect(0, 62, W, 64), hexc('8a92b0')); [s.fill(s.rect(x, 62, x + 1.4, 74), hexc('6a7290')) for x in range(6, W, 20)]; s.fill(s.rect(0, 72, W, 74), hexc('5a6078'))
    fig(s, 246, 97, 3.1, hair='4a3a30', coat='6a6e78', legs='4a4e58', skin='ead0b8'); s.fill(s.rect(238, 78, 243, 84), hexc('fbf6e8')); [s.fill(s.rect(x, 80, x + 16, 98), hexc(c)) or s.fill(s.rect(x, 80, x + 16, 82), hexc('a8acb8')) or s.fill(s.rect(x + 5, 75, x + 6, 80) | s.rect(x + 10, 75, x + 11, 80) | s.rect(x + 5, 75, x + 11, 76), hexc('c8ccd4')) for x, c in ((270, '5a6070'), (290, '4c5262'))]; lionring(s, 320, 90, 1.25)
    fig(s, 176, 98, 3.0, **TAE); fig(s, 146, 99, 3.05, **HAN); return s

def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(S8); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S8[n]().finish(os.path.join(out, n + '.png'), ncolors=128); print('ok', n)
if __name__ == '__main__': main()
