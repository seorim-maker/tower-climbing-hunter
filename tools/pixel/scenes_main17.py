# 본 게임 17챕터 장소 그림. 사용: python3 tools/pixel/scenes_main17.py <폴더> [이름 …]
# 색으로 묶는다: 카이로의 마지막 저녁은 따뜻한 등불 → 적색 경보는 비에 젖은 검정과 붉은 반사, 노란 불 하나 → 새벽은 청회색, 붉은 것은 전광판의 자막뿐
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main3 import yuan
from scenes_main4 import ver, hs
from scenes_main5 import seo, chair, heli
from scenes_main6 import fog, water, steam_, sit, baek
from scenes_main9 import bar_, ell, boxm, tv
from scenes_main10 import tae, han
from scenes_main11 import lamp_, wet, umb, chandel, rtable, tcup, tchair, pot
from scenes_main12 import mesha, naser, tariq, cairo, ctower, lantern, cat
from scenes_main13 import eri, asl, rainlines, motes
from scenes_main15 import ONE
import kit
S17 = {}
def scene(f): S17[f.__name__] = f; return f

kit.TH.update({
 # 적색 경보의 밤: 비에 젖은 검정, 지평선만 붉다
 'red': dict(sky=[(0, '0a0c14'), (40, '1a141e'), (90, '5a2024')], glow=(205, 70, 'ff4030', .26), moon=None, stars=0, cloud=('0c0d14', '3a1c24'), haze='3a1a20', amb=.60, ambc=(1.02, .94, .98),
             lamp='ffb070', win='ffc890', sea=('0c0e16', '3a1a20', 'ff6a50'), b1='4a3038', b2='2c222c', b3='17151e', ground='30303a', wall='4a4a54', wall2='34343e', floor='34363f', ceil='16161c', trim='d84a3a'),
 # 태풍 속의 구름
 'stm': dict(sky=[(0, '141a28'), (50, '2a3448'), (90, '4a5468')], glow=(205, 50, '8aa0c0', .10), moon=None, stars=0, cloud=('1c2434', '5a667c'), haze='3a465c', amb=.70, ambc=(.96, .99, 1.06),
             lamp='ffe0a0', win='ffe0a0', sea=('101622', '2c3850', '9ab0cc'), b1='4a566c', b2='343e52', b3='1c2434', ground='3a4458', wall='5a6478', wall2='3e485c', floor='465064', ceil='1a2030', trim='8aa8cc'),
 # 새벽: 물에 씻긴 청회색
 'dwn': dict(sky=[(0, '4a6078'), (34, '7a90a4'), (62, 'b8c4c8'), (90, 'dcd8cc')], glow=(330, 58, 'ffe8c0', .20), moon=None, stars=14, cloud=('6a8094', 'b4c2ca'), haze='9aaab4', amb=.88, ambc=(.96, 1.0, 1.05),
             lamp='ffe8b0', win='ffe8b8', sea=('4a6070', '8a9ca6', 'f0ecdc'), b1='8494a2', b2='647684', b3='44545f', ground='76848c', wall='9aa6ac', wall2='76848c', floor='727e86', ceil='8a989f', trim='4a6a7a'),
 # 해 뜨는 순간
 'dwx': dict(sky=[(0, '6a88a4'), (34, 'a4b8c4'), (58, 'f0dcb8'), (90, 'fff0cc')], glow=(330, 52, 'fff0c0', .55), moon=None, stars=0, cloud=('8aa0b0', 'ffe8c4'), haze='d0ccc0', amb=.98, ambc=(1.03, 1.0, .96),
             lamp='fff0c8', win='fff0c8', sea=('6a8290', 'c8c8bc', 'fff8e0'), b1='a4aeb2', b2='82909a', b3='5c6c78', ground='98a0a0', wall='b4bab8', wall2='8c979c', floor='8e9696', ceil='a0a8a8', trim='4a6a7a'),
 # 접힌 길: 종이 같은 벽
 'fld': dict(sky=[(0, '20242e'), (90, '3a404e')], glow=(205, 40, 'c8d4e8', .08), moon=None, stars=0, cloud=('20242e', '4a5262'), haze='4a5262', amb=.72, ambc=(.98, 1.0, 1.05),
             lamp='ffd070', win='dfe8f4', sea=('20242e', '4a5262', 'dfe8f4'), b1='6a7282', b2='4c5464', b3='2c323e', ground='5a6070', wall='8a92a0', wall2='5c6474', floor='4c5260', ceil='2c323e', trim='c8d4e4'),
})
YEL, RED = 'ffcf50', 'ff4030'
KR = ('1c1a20', '3a2a22', '26262e')
def redwet(s, y, seed, k=1.0): wet(s, y, seed, k, ('ff5040', 'ffb060', 'd83a34', '8a9ab8'))
def dome(s, x, y, a, b, k=1.0, core=True):
    """노란 막: 지붕처럼 펼친 등불"""
    d = np.hypot((s.X - x) / a, (s.Y - y) / b); m = (d < 1) & (s.Y < y + 1); s.fill(m, hexc(YEL), .20 * k, lit=False); s.fill(m & (d > .93), hexc('ffeeb0'), .85 * k, lit=False); s.fill(m & (d > .84) & (d <= .93), hexc(YEL), .30 * k, lit=False); [s.fill(m & (np.abs(d - q) < .012), hexc('fff0c0'), .28 * k, lit=False) for q in (.45, .66)]; core and s.lamps.append((x, y - b * .3, a * 1.5, hexc('ffc860'), 1.0 * k))
def cars(s, xs, y, seed=1, k=1.0, on=True, d=1):
    """버려진 차들"""
    r = rnd(seed)
    for x in xs: c = ('4a5668', '8a3a3a', 'c8ccd0', '2c2e38', '6a7a6a', 'b8a070')[int(r.integers(6))]; s.fill(s.rect(x - 13 * k, y - 6 * k, x + 13 * k, y - 1.6 * k), hexc(c)); s.fill(s.poly([(x - 8 * k, y - 6 * k), (x - 5.6 * k, y - 10.4 * k), (x + 5 * k, y - 10.4 * k), (x + 8.6 * k, y - 6 * k)]), hexc(c) * .9); s.fill(s.poly([(x - 6.4 * k, y - 6.2 * k), (x - 4.8 * k, y - 9.4 * k), (x + 4.2 * k, y - 9.4 * k), (x + 6.8 * k, y - 6.2 * k)]), hexc('28343e')); [s.fill(s.disc(x + a * k, y - 1.4 * k, 2.2 * k), hexc('0e0f14')) for a in (-8, 8)]; s.fill(s.rect(x - 13 * k, y - 5.4 * k, x - 11.6 * k, y - 4 * k), hexc('ff4030'), lit=False); on and (s.glowfill(s.rect(x + d * 12 * k - 1, y - 5.2 * k, x + d * 12 * k + 1.4, y - 3.6 * k), hexc('fff0c0'), .9), s.fill(s.poly([(x + d * 13 * k, y - 4.6 * k), (x + d * 46 * k, y - 9 * k), (x + d * 46 * k, y + 2 * k)]), hexc('fff0c8'), .12, lit=False))
def siren(s, x, y, c=RED, r=30): s.glowfill(s.rect(x - 2, y - 1.4, x + 2, y + 1), hexc(c), 1.0); s.lamps.append((x, y, r, hexc(c), .8))
def gwh(s, x, base, k=1.0, lit_=True):
    """광화문: 돌 축대의 홍예 셋, 두 겹의 지붕"""
    P = lambda pts: s.poly([(x + a * k, base + b * k) for a, b in pts]); s.fill(P([(-42, 0), (-38, -17), (38, -17), (42, 0)]), s.C('b1') * 1.1); s.fill(P([(-42, 0), (-38, -17), (38, -17), (42, 0)]) & ((s.Y.astype(int) % 4 == 0)), s.C('b2')); [s.fill((s.rect(x + (a - 4.4) * k, base - 7 * k, x + (a + 4.4) * k, base) | ell(s, x + a * k, base - 7 * k, 4.4 * k, 4.4 * k)), hexc('0c0d14')) for a in (-20, 0, 20)]
    for w, y, h in ((36, -17, 7), (24, -31, 6)): s.fill(P([(-w * .8, y), (-w * .8, y - h * .8), (w * .8, y - h * .8), (w * .8, y)]), hexc('5a3430')); [s.fill(P([(a, y), (a, y - h * .8), (a + 1.4, y - h * .8), (a + 1.4, y)]), hexc('7a4a3a')) for a in np.arange(-w * .78, w * .78, 6)]; s.fill(P([(-w * 1.12, y - h * .8 + 1.6), (-w * .94, y - h * 1.1), (-w * .56, y - h * 2), (w * .56, y - h * 2), (w * .94, y - h * 1.1), (w * 1.12, y - h * .8 + 1.6), (w * .9, y - h * .8), (-w * .9, y - h * .8)]), s.C('b3')); s.fill(P([(-w * .58, y - h * 2.1), (w * .58, y - h * 2.1), (w * .58, y - h * 1.9), (-w * .58, y - h * 1.9)]), s.C('b1') * 1.2)
def avenue(theme, seed, hz=60, wins=40, gate=True, rain=True, y=66):
    """세종대로: 넓은 길, 양쪽의 빌딩, 끝의 광화문"""
    s = Scene(theme, seed); s.sky(horizon=hz, cloud_y=(2, 26)); s.skyline(hz + 4, 22, seed + 1, .55, 'b1', .04, wins=wins // 2); tower(s, 318, 15, -4, hz); s.t['amb'] < .7 and rnd(0)
    for d, x0, x1 in ((-1, 0, 118), (1, 292, W)): s.skyline(y + 2, 6, seed + 3 + d, .16, 'b2', 0, wins=wins, x0=x0, x1=x1)
    gate and gwh(s, 205, y + 1, .82); s.fill(s.rect(0, y, W, H), s.C('ground')); s.fill(s.rect(0, y, W, H) & (s.noise(26, 3, 3, seed=seed + 6) > .58), s.C('ground') * 1.14); bar_(s, 0, y, W, y + 1.4, '6a6a74' if s.t['amb'] < .8 else 'aab4b8')
    [s.fill(s.poly([(205 + a * 12, y + 2), (205 + a * 12 + 2, y + 2), (205 + a * 74 + 6, H), (205 + a * 74 - 2, H)]) & ((np.clip(s.Y - y, 0, None) ** .7).astype(int) % 2 == 0), hexc('d8d4c8'), .55) for a in (-1.6, -.5, .5, 1.6)]; return s
def folks(s, spots, seed=1, bl=True):
    """담요를 두른 사람들"""
    r = rnd(seed)
    for x, y, k in spots: c = ('9aa4a6', 'c88a5a', '7a8ab0', 'b0a088', '8a6a7a')[int(r.integers(5))]; fig(s, x, y, k, hair=KR[int(r.integers(3))], coat=c); bl and s.fill(s.poly([(x - 1.8 * k, y - 6.8 * k), (x + 1.8 * k, y - 6.8 * k), (x + 2.5 * k, y - 1.4 * k), (x - 2.5 * k, y - 1.4 * k)]), hexc(c))
def sitb(s, x, y, k, hair, c):
    """담요를 쓰고 앉은 사람"""
    s.fill(s.poly([(x - 2.6 * k, y), (x - 1.8 * k, y - 4.4 * k), (x + 1.8 * k, y - 4.4 * k), (x + 2.8 * k, y)]), hexc(c)); s.fill(s.disc(x, y - 5.2 * k, 1.25 * k), hexc('e6c6ac')); s.fill(s.disc(x, y - 5.6 * k, 1.35 * k) & (s.Y < y - 5.2 * k), hexc(hair))
def door(s, x, y, w, h, frost=False, edge='c8d8f0'):
    """까만 문"""
    s.fill(s.rect(x - w / 2 - 2, y - h - 2, x + w / 2 + 2, y), hexc(edge), .9, lit=False); s.fill(s.rect(x - w / 2, y - h, x + w / 2, y), hexc('04050a'), lit=False); s.glowfill(s.rect(x - w / 2 - 1, y - h - 1, x - w / 2, y) | s.rect(x + w / 2, y - h - 1, x + w / 2 + 1, y), hexc(edge), .5)
    if frost: r = rnd(int(x)); [s.fill(s.poly([(a, y - h - 2), (a + 3, y - h - 2), (a + 1.5, y - h + q)]), hexc('eaf4ff'), lit=False) for a, q in zip(np.linspace(x - w / 2, x + w / 2 - 3, 8), r.uniform(3, 11, 8))]
def legs(s, x, y, k=1.0, n=8, ghost=2, seed=1):
    """다리가 우산살처럼 긴 것"""
    r = rnd(seed); s.fill(ell(s, x, y - 34 * k, 26 * k, 11 * k), hexc('0c0d14')); s.fill(ell(s, x - 6 * k, y - 38 * k, 16 * k, 5 * k), hexc('2a2c3a'))
    for i in range(n):
        a = np.linspace(-1, 1, n)[i]; q = i % 2; c = hexc('14151f') if i < n - ghost else hexc('5a6078'); L = [(x + a * 20 * k, y - 32 * k), (x + a * 46 * k, y - (52 - abs(a) * 10 + q * 6) * k), (x + a * 62 * k, y - (24 + q * 4) * k), (x + a * (58 + q * 10) * k, y + q * 3 * k)]; s.fill(s.line(L, max(1, int((3 if i < n - ghost else 1.6) * k))), c, 1.0 if i < n - ghost else .6); s.fill(s.line([(p[0] - 1, p[1] - 1) for p in L[:3]], 1), hexc('6a7088'), .55, lit=False)

# ================================================================ 카이로
@scene
def red_farewell():
    """골목의 저녁: 의자 아홉, 문짝 식탁, 가게 텔레비전 속의 서울"""
    s = Scene('cain', 9001); s.sky(horizon=52, cloud_y=(4, 18)); ctower(s, 214, 12, -4, 52, True, .6); cairo(s, 56, 9002, .28, .7, 40, 90, 320, 'b2'); s.lamps += [(205, 60, 260, hexc('ffc070'), .85)]
    for x0, x1, c in ((0, 104, 'a8744a'), (306, W, '9a6844')): m = s.rect(x0, 0, x1, 78); s.fill(m, hexc(c)); s.fill(m & (s.noise(10, 5, 2, seed=9003 + x0) > .6), hexc(c) * 1.14); s.fill(m & ((s.Y.astype(int) % 7) == 0) & (s.noise(6, 2, 2, seed=9004) > .5), hexc(c) * .8)
    s.fill(s.rect(312, 22, 384, 78), hexc('2a1c18')); s.fill(s.rect(315, 25, 381, 78), hexc('5a3a2a')); s.glowfill(s.rect(315, 25, 381, 60), hexc('ffb860'), .25); s.fill(s.poly([(306, 22), (390, 22), (396, 30), (300, 30)]), hexc('2a8a88')); [s.fill(s.rect(306 + i * 14, 22, 312 + i * 14, 30), hexc('f0e8d8')) for i in range(6)]
    bar_(s, 324, 34, 372, 60, '14161c'); s.glowfill(s.rect(326, 36, 370, 58), hexc('88b4d8'), .5); m = s.rect(326, 36, 370, 58); s.fill(m, hexc('8ab8dc'), lit=False); s.fill(m & (s.Y > 48), hexc('6a9a5a'), lit=False); s.fill(m & (s.Y > 46) & (s.Y < 49), hexc('7aa0c0'), lit=False); [s.fill(s.rect(329 + i * 7, 51 + (i % 2) * 2, 333 + i * 7, 53 + (i % 2) * 2), hexc(('e8a040', 'd8506a', 'f0f0e8')[i % 3]), lit=False) for i in range(6)]; s.fill(s.rect(326, 55, 370, 58), hexc('24407a'), lit=False); s.fill(np.abs(np.hypot(s.X - 334, s.Y - 56.5) - 1) < .6, hexc('ffffff'), lit=False)
    s.fill(s.rect(0, 74, W, H), hexc('8a6a4c')); s.fill(s.rect(0, 74, W, H) & (s.noise(14, 3, 3, seed=9005) > .58), hexc('9a7a58')); [s.fill(s.line([(104, 14 + i * 9), (205, 22 + i * 9), (306, 12 + i * 9)], 1), hexc('2a2420')) or [s.glowfill(s.disc(112 + j * 21, 15 + i * 9 + (4 - abs(j - 4.4)) * 1.7, 1.7), hexc(('ffb848', 'ff7a5a', '7ae0c8', 'ffe080')[(i + j) % 4]), .9) for j in range(10)] for i in range(2)]
    m = s.poly([(140, 78), (276, 78), (290, 88), (126, 88)]); s.fill(m, hexc('2a8a88')); s.fill(m & ((s.X.astype(int) % 34) < 2), hexc('1c6a6a')); s.fill(s.rect(126, 88, 290, 90), hexc('1a5a5a')); s.fill(ell(s, 270, 83, 2, 1.4), hexc('d8b048')); [bar_(s, x, 90, x + 3, 100, '4a3424') for x in (132, 280)]; [s.fill(ell(s, x, 83 + (i % 2), 6, 2.2), hexc('fbf4e6')) or s.fill(ell(s, x, 82.4 + (i % 2), 4, 1.4), hexc(c)) for i, (x, c) in enumerate(((150, 'd89a40'), (172, '6a9a4a'), (196, 'c8a070'), (220, '8a3a2a'), (246, 'e8c060')))]; lantern(s, 208, 80, 1.0, r=80)
    for x, y in ((112, 96), (150, 101), (236, 101), (300, 95), (88, 90)): chair(s, x, y, .9, '7a5438')
    naser(s, 122, 91, 4.6); mesha(s, 156, 78, 4.2); tariq(s, 184, 78, 4.4, False); asl(s, 238, 78, 4.6); eri(s, 268, 79, 4.4, p='closed'); ver(s, 300, 90, 4.4); tae(s, 176, 101, 5.0); han(s, 214, 102, 5.0); cat(s, 340, 98, 1.2, 'c89a5c', -1); return s
@scene
def red_lamps():
    """새벽 1시 40분의 서울 길: 줄지은 가로등, 한 군데만 넓은 사이, 입김"""
    s = Scene('rnn', 9011); s.sky(horizon=60, cloud_y=(2, 24)); s.skyline(64, 30, 9012, .5, 'b1', .03, wins=60); tower(s, 60, 15, -4, 62); s.fill(s.rect(0, 62, W, 74), s.C('b3')); [s.fill(s.rect(x, 44 + (i % 3) * 4, x + 34, 74), s.C('b2') * (1 + .08 * (i % 2))) or [s.fill(s.rect(x + 5 + j * 9, 52 + (i % 3) * 4, x + 10 + j * 9, 58 + (i % 3) * 4), hexc('ffd890' if (i * 3 + j) % 7 == 0 else '1c242e'), lit=False) for j in range(3)] for i, x in enumerate(range(0, W, 36))]
    s.fill(s.rect(0, 74, W, H), hexc('5a626a')); s.fill(s.rect(0, 74, W, H) & ((s.X + s.Y).astype(int) % 9 == 0), hexc('4a525a')); bar_(s, 0, 73, W, 75, '7a848c')
    for x in (22, 78, 134, 262, 318, 374): bar_(s, x - 1, 22, x + 1, 86, '6a747c'); s.fill(s.line([(x, 22), (x + 9, 19)], 2), hexc('6a747c')); lamp_(s, x + 10, 21, 62, .95, 'ffe0a0', False); s.glowfill(s.rect(x + 6, 19, x + 14, 22), hexc('ffe8b0'), 1.0); s.fill(s.poly([(x + 6, 22), (x + 14, 22), (x + 34, 90), (x - 14, 90)]), hexc('ffe0a0'), .10, lit=False); s.fill(ell(s, x + 10, 91, 24, 4), hexc('ffe0a0'), .18, lit=False)
    x = 198; s.fill(s.rect(x - 26, 82, x + 26, 94), hexc('39424c')); [s.fill(s.line([(x - 22 + i * 5, 93 - i * 2.2), (x + 22 - i * 5, 93 - i * 2.2)], 1), hexc('9ab4cc'), .55 - i * .1, lit=False) for i in range(4)]; motes(s, 26, (x - 26, 50, x + 26, 92), 'c8e4ff', 9013, .5)
    hs(s, 168, 97, 7.4, arm='out'); s.fill(s.rect(164.8, 39, 171.4, 41), hexc('f0c89a')); [s.fill(ell(s, 186 + i * 8, 38 - i * 3, 5 + i * 2, 2.6 + i), hexc('e8f0f8'), .5 - i * .12, lit=False) for i in range(4)]; yuan(s, 240, 97, 6.4, spear=True); s.fill(s.rect(6, 6, 52, 13), hexc('0c0f14'), .6, lit=False); s.glowfill(s.disc(12, 9.5, 1.8), hexc('ff4a3a'), .8); [s.fill(s.rect(18 + i * 6, 8, 22 + i * 6, 11), hexc('ffffff'), .8, lit=False) for i in range(5)]
    for a in ((0, 0, 14, 1.6), (0, 0, 1.6, 10), (W - 14, H - 1.6, W, H), (W - 1.6, H - 10, W, H)): s.fill(s.rect(*a), hexc('ffffff'), .7, lit=False)
    return s
@scene
def red_leave():
    """옥상의 바닥: 접힌 휴가 신청서와 빈칸, 멀리 비행장의 불"""
    s = Scene('cain', 9021); s.sky(horizon=54, clouds=False); r = rnd(9022); [s.fill(s.rect(x, y, x + 1, y + 1), hexc('e8ffff'), f, lit=False) for x, y, f in zip(r.uniform(0, W, 150), r.uniform(0, 48, 150), r.uniform(.3, 1, 150))]; ctower(s, 92, 11, -4, 54, True, .5); cairo(s, 60, 9023, .2, .8, 30, 0, W, 'b2'); [s.glowfill(s.disc(290 + i * 11, 56 - i * .3, 1.2), hexc('ffd070' if i % 3 else '70c8ff'), .9) for i in range(11)]
    bar_(s, 0, 62, W, 70, 'a0946f'); bar_(s, 0, 69, W, H, '6a624e'); s.fill(s.rect(0, 70, W, H) & (s.noise(16, 3, 3, seed=9024) > .58), hexc('7a705a')); s.lamps += [(214, 76, 130, hexc('ffd890'), .7)]
    m = s.poly([(150, 74), (262, 72), (278, 99), (140, 101)]); s.fill(s.poly([(153, 77), (266, 75), (282, 101), (144, 102)]), hexc('2a2620')); s.fill(m, hexc('f8f4e8')); s.fill(s.line([(207, 73), (209, 100)], 1), hexc('d8d0bc')); ink = hexc('3a3a48'); s.fill(s.line([(186, 77), (228, 76)], 2), ink); [s.fill(s.line([(156, y), (196, y - .6)], 1), ink, .7) for y in (83, 87)]; s.fill(s.line([(214, 83), (232, 82.6)], 1) | s.line([(214, 85.6), (232, 85.2)], 1), hexc('c83a30')); s.fill(s.poly([(156, 91), (262, 89), (268, 97), (152, 98.6)]), hexc('8a8a90')); s.fill(s.poly([(157.4, 92), (261, 90), (266.6, 96), (154, 97.6)]), hexc('fffdf6'))
    x, y, k = 116, 98, 7.0; tae(s, x, y, k); s.fill(s.line([(x + 9, y - 42), (x + 24, y - 26), (x + 36, y - 20)], 4), hexc('2c3f66')); s.fill(ell(s, x + 37, y - 19, 3, 2.4), hexc('f4d4bc')); s.fill(s.line([(x + 38, y - 19), (x + 44, y - 12)], 1), hexc('e8b040')); s.fill(s.poly([(300, 98), (304, 78), (342, 76), (350, 97)]), hexc('4a5a3a')); s.fill(s.poly([(304, 78), (342, 76), (344, 84), (306, 86)]), hexc('5e7048')); bar_(s, 318, 74, 330, 78, '2e3824'); lantern(s, 286, 90, 1.4, r=70); return s
@scene
def red_card():
    """안에서 잠긴 창의 창턱에 선 하얀 카드 한 장, 찻잔"""
    s = Scene('cain', 9031); s.fill(ONE(), hexc('3a2c34')); s.fill(s.noise(20, 8, 3, seed=9032) > .58, hexc('45343c')); bar_(s, 100, 4, 318, 74, '6a4a34'); m = s.rect(106, 9, 312, 70); s.fill(m, s.vgrad([(8, hexc('0c1436')), (70, hexc('3a3a60'))]), lit=False); r = rnd(9033); [s.fill(s.rect(x, y, x + 1, y + 1), hexc('ffffff'), f, lit=False) for x, y, f in zip(r.uniform(107, 311, 60), r.uniform(10, 44, 60), r.uniform(.3, 1, 60))]; [s.fill(s.rect(110 + i * 13, 60 - h, 121 + i * 13, 70), hexc('14142a'), lit=False) or s.fill(s.rect(114 + i * 13, 66 - h * .6, 116 + i * 13, 68 - h * .6), hexc('ffc860'), lit=False) for i, h in enumerate(r.uniform(2, 14, 15))]
    bar_(s, 207, 8, 211, 71, '6a4a34'); bar_(s, 104, 36, 314, 39, '6a4a34'); bar_(s, 203, 40, 215, 46, 'c89a48'); s.fill(s.rect(207, 44, 211, 53), hexc('e8c070')); bar_(s, 88, 72, 330, 78, '8a6448'); bar_(s, 88, 78, 330, 82, '5a3e2c')
    s.lamps += [(150, 60, 110, hexc('ffffff'), .6), (290, 70, 120, hexc('ffc070'), .6)]; m = s.poly([(118, 73), (170, 73), (167, 40), (121, 40)]); s.fill(s.poly([(122, 75), (178, 77), (172, 74), (124, 74)]), hexc('2a1e18')); s.fill(m, hexc('fdfdff')); s.fill(m & (s.X > 162), hexc('dce0ea')); s.fill(s.line([(127, 55), (161, 55)], 2), hexc('14182a')); s.fill(s.rect(127, 57.5, 161, 58.4), hexc('14182a'), .2)
    tcup(s, 246, 73, 1.9, 'ffffff', False); s.fill(s.rect(0, 82, W, H), hexc('4a3438')); x, y, k = 356, 102, 8.6; han(s, x, y, k); s.fill(s.poly([(20, 96), (26, 74), (78, 72), (86, 96)]), hexc('17181f')); s.fill(s.poly([(26, 74), (78, 72), (79, 78), (26, 80)]), hexc('2c2e38')); s.glowfill(s.disc(50, 84, 2.4), hexc('d8a840'), .3); lantern(s, 298, 66, 1.3, r=60); return s

# ================================================================ 적색 경보
@scene
def red_cloud():
    """갈라진 구름 속의 까만 문, 얼음 낀 문틀, 작은 비행기 한 대, 서쪽 끝의 붉은 점"""
    s = Scene('stm', 9041); n = s.noise(60, 16, 5, seed=9042); s.fill(ONE(), s.vgrad([(0, hexc('141a28')), (60, hexc('2c3850')), (102, hexc('4a566c'))]), lit=False); s.fill(n > .50, hexc('38445a')); s.fill(n > .58, hexc('4c5a72')); s.fill(n > .68, hexc('66768e')); d = np.hypot((s.X - 286) / 84, (s.Y - 46) / 60); s.fill(d < 1 + (n - .5) * .7, hexc('0c111c')); s.fill((d < 1.12 + (n - .5) * .7) & (d >= 1 + (n - .5) * .7), hexc('9ab0cc'), .7)
    door(s, 286, 84, 46, 70, True); s.lamps += [(286, 48, 90, hexc('a8c8f0'), .6)]; r = rnd(9043)
    for i in range(13): x, y = r.uniform(170, 262), r.uniform(20, 86); q = r.uniform(1.6, 3.4); s.fill(s.poly([(x - 2.6 * q, y - q), (x, y), (x + 2.6 * q, y - q * 1.2), (x + q * .4, y + q)]), hexc('04050a'), lit=False)
    x, y = 116, 56; P = lambda pts: s.poly([(x + a, y + b) for a, b in pts]); s.fill(ell(s, x, y, 46, 7), hexc('e8eaf0')); s.fill(ell(s, x, y + 1.4, 45, 5.4) & (s.Y > y + 1), hexc('a8b0c0')); s.fill(P([(-44, -1), (-56, -20), (-46, -20), (-30, -5)]), hexc('c8ccd8')); s.fill(P([(-8, 2), (16, 2), (-14, 22), (-24, 22)]), hexc('8a94a8')); s.fill(P([(2, -4), (14, -4), (-8, -14), (-14, -14)]), hexc('b4bccc')); s.fill(ell(s, x - 26, y - 6, 9, 3), hexc('9aa4b8')); [s.glowfill(ell(s, x - 14 + i * 8, y - 1.4, 1.7, 2), hexc('ffe0a0'), .8) for i in range(6)]; s.fill(P([(38, -4), (45, -1), (36, -1)]), hexc('28343e')); s.glowfill(s.disc(x - 22, y + 22, 1.6), hexc('ff5040'), 1.0); s.fill(s.poly([(x - 20, y + 16), (x - 10, y + 14), (x - 8, y + 20), (x - 16, y + 22)]), hexc('04050a'), lit=False)
    s.glowfill(s.disc(16, 88, 5), hexc('ff3020'), 1.0); s.fill(ell(s, 16, 92, 34, 7), hexc('ff4030'), .30, lit=False); s.lamps.append((16, 88, 60, hexc('ff4030'), .8)); rainlines(s, 170, 9044, a=.4); return s
@scene
def red_runway():
    """불이 절반만 켜진 활주로, 아래에서부터 빨간 서울, 비를 접는 사람"""
    s = Scene('red', 9051); s.sky(horizon=60, cloud_y=(2, 28)); s.skyline(62, 30, 9052, .42, 'b2', .05, wins=60); tower(s, 268, 14, -4, 60); s.fill(ONE(), hexc('ff3020'), np.exp(-((s.Y - 60) / 15) ** 2) * .28, lit=False); [s.fill(ell(s, x + i * 2, 50 - i * 8, 5 + i * 3.4, 6), hexc('241a22'), .55 - i * .06) for x in (150, 236, 352) for i in range(6)]
    s.fill(s.rect(0, 62, W, H), hexc('262832')); redwet(s, 64, 9053, .8); s.fill(s.poly([(196, 62), (214, 62), (320, H), (90, H)]), hexc('30333f')); [s.fill(s.poly([(204, 66 + i * i * 1.5), (206, 66 + i * i * 1.5), (208 + i, 69 + i * i * 1.7), (202 - i, 69 + i * i * 1.7)]), hexc('c8ccd4'), .8) for i in range(5)]
    for i in range(9): q = (i / 8) ** 1.8; [s.glowfill(s.disc(205 + a * (10 + 108 * q), 63 + 37 * q, .8 + 1.4 * q), hexc('ffe0a0'), .9) if (i % 2 or a > 0) else s.fill(s.disc(205 + a * (10 + 108 * q), 63 + 37 * q, .8 + 1.4 * q), hexc('4a4a54')) for a in (-1, 1)]
    P = lambda pts: s.poly([(20 + a, 62 + b) for a, b in pts]); s.fill(P([(-24, -18), (52, -20), (68, -8), (60, 2), (-24, 4)]), hexc('d8dce4')); s.fill(P([(-24, -5), (66, -5), (60, 2), (-24, 4)]), hexc('8a92a4')); [s.glowfill(ell(s, 2 + i * 11, 52, 2.4, 3), hexc('ffdc98'), .5) for i in range(5)]; s.fill(s.rect(60, 46, 70, 66), hexc('ffe8b8'), lit=False); s.fill(s.poly([(58, 66), (72, 66), (102, 92), (86, 94)]), hexc('6a7284')); [s.fill(s.line([(60 + i * 4.4, 67 + i * 4), (73 + i * 4.6, 66 + i * 4)], 1), hexc('b8c0d0')) for i in range(7)]; s.lamps.append((66, 56, 60, hexc('ffd890'), .8))
    x, y = 236, 70; s.fill(np.hypot((s.X - x) / 30, (s.Y - y) / 34) < 1, hexc('1c1e28'), .5, lit=False)
    rainlines(s, 260, 9054, 'c8d0e0', .5); s.fill((np.abs(np.hypot((s.X - x) / 31, (s.Y - y) / 35) - 1) < .02), hexc('d8ecff'), .6, lit=False); [s.fill(s.line([(x + d * (6 + i * 5), 36 + i * i * 1.2), (x + d * (14 + i * 5), 41 + i * i * 1.5)], 1), hexc('eaf6ff'), .8, lit=False) for d in (-1, 1) for i in range(5)]
    seo(s, x, 98, 6.4); s.lamps.append((x, 60, 50, hexc('d0e4ff'), .6)); tae(s, 130, 98, 5.8); han(s, 158, 99, 5.8); fig(s, 98, 88, 3.4, hair='26222a', coat='34466a', legs='1c1e28', skin='b8845c'); siren(s, 372, 74); bar_(s, 352, 76, 394, 90, '2a5a9a'); bar_(s, 352, 82, 394, 85, 'e8ecf0'); [s.fill(s.disc(q, 91, 3.6), hexc('0e0f14')) for q in (361, 385)]; return s
@scene
def red_three():
    """접힌 물웅덩이 너머의 불 셋: 다리, 네거리, 광장"""
    s = Scene('red', 9061); pan = ((0, 134), (138, 272), (276, W)); s.fill(ONE(), hexc('0a0b12')); s.sky(horizon=62, cloud_y=(2, 26)); s.skyline(66, 34, 9062, .4, 'b2', .03, wins=110)
    m = s.rect(0, 0, 134, H); s.fill(m & (s.Y > 62), hexc('141822')); water(s, 62, H, 9063, .4); s.fill(m & (s.Y > 62) & (s.noise(20, 2, 3, seed=9064) > .6), hexc('c83a30'), .5); s.fill(s.poly([(0, 50), (134, 54), (134, 61), (0, 58)]), hexc('8a8e98')); s.fill(s.poly([(0, 50), (134, 54), (134, 55), (0, 51)]), hexc('c8ccd4')); [s.fill(s.rect(x, 58, x + 7, 88), hexc('5a5e6a')) for x in (18, 62, 108)]; [s.fill(s.line([(x, 90), (x + 5, 78), (x - 2, 66), (x + 6, 58)], 3), hexc('06070c')) for x in (60, 66, 104)]; cars(s, (12, 34, 56, 82, 106, 126), 53.6, 9065, .5, False); [s.fill(s.rect(x, 48.6, x + 1.4, 50), hexc('ff4030'), lit=False) for x in range(6, 130, 9)]; fog(s, 60, 3, .3, 9066, 'a83028')
    m = s.rect(138, 0, 272, H); s.fill(m & (s.Y > 60), hexc('1c1d27')); s.skyline(66, 14, 9067, .1, 'b3', 0, wins=70, x0=138, x1=272); s.fill(m & (s.Y > 66), hexc('24262f')); wet(s, 68, 9068, .8, ('ff5040', 'ffb060')); s.fill(s.poly([(176, 66), (234, 66), (246, 92), (164, 92)]), hexc('07080e')); [s.fill(s.line([(176 - i * 1.8, 68 + i * 4), (234 + i * 1.8, 68 + i * 4)], 1), hexc('5a5e6c'), .8) for i in range(6)]; bar_(s, 172, 54, 238, 60, '2a5a7a'); s.glowfill(s.rect(178, 56, 206, 58), hexc('ffffff'), .5); [s.glowfill(s.rect(188 + i * 9, 78 + (i % 2) * 5, 190.4 + i * 9, 79.4 + (i % 2) * 5), hexc('ff5040'), 1.0) for i in range(4)]; [bar_(s, x, 88, x + 7, 98, '2c3a4e') or fig(s, x + 9, 99, 2.4, coat='2a3a5a') for x in (150, 252)]
    m = s.rect(276, 0, W, H); s.fill(m & (s.Y > 62), hexc('26272f')); gwh(s, 344, 64, .84); wet(s, 66, 9069, .7, ('ffcf50', 'ff5040')); s.fill(s.poly([(306, 92), (320, 80), (366, 80), (384, 92), (378, 99), (312, 99)]), hexc('4a4c56')); [s.fill(s.poly([(a, 92), (a + 5, 84), (a + 14, 86), (a + 11, 94)]), hexc(c)) for a, c in ((312, '6a6c78'), (328, '5a5c68'), (346, '70727e'), (362, '5c5e6a'))]; s.glowfill(s.line([(318, 92), (334, 88), (350, 92), (372, 89)], 2), hexc(YEL), 1.0); s.lamps.append((344, 90, 60, hexc('ffc850'), 1.2))
    s.lamps += [(66, 54, 80, hexc('ff5040'), .6), (205, 70, 90, hexc('ff5040'), .5)]; rainlines(s, 220, 9070, 'c8d0e0', .4)
    for x in (134, 272): s.fill(s.poly([(x - 1, 0), (x + 5, 0), (x + 5, H), (x - 1, H)]), hexc('05060a'), lit=False); s.glowfill(s.rect(x + 1.6, 0, x + 2.6, H), hexc('d8ecff'), .7)
    return s
@scene
def red_lampman():
    """불이 다 나간 광화문, 계단 꼭대기에서 노란 지붕을 받친 사람"""
    s = avenue('red', 9081, 58, 14, True, True, 64); redwet(s, 66, 9082, .7); x = 128; s.fill(s.poly([(76, 88), (92, 74), (166, 74), (186, 88), (190, 102), (70, 102)]), hexc('4c4e5a')); s.fill(s.poly([(96, 102), (104, 82), (156, 82), (166, 102)]), hexc('0a0a10')); [s.fill(s.line([(97 + i, 100 - i * 4), (165 - i, 100 - i * 4)], 1), hexc('6a6c78'), .7) for i in range(5)]; [s.fill(s.poly([(a, b), (a + 8, b - 7), (a + 18, b - 4), (a + 14, b + 4)]), hexc(c)) for a, b, c in ((70, 90, '6a6c78'), (160, 88, '70727e'), (176, 98, '5a5c68'), (62, 100, '5a5c68'))]
    dome(s, x, 80, 78, 66, 1.0); hs(s, x, 80, 6.2, arm='up'); s.fill(s.line([(x - 8.6, 41), (x - 16, 22)], 3), hexc('34466c')); s.glowfill(s.disc(x + 16, 21, 2.6), hexc('fff0b0'), 1.0); s.glowfill(s.disc(x - 16, 21, 2.6), hexc('fff0b0'), 1.0)
    folks(s, [(112, 99, 3.2), (146, 99, 3.0), (196, 97, 3.2), (212, 98, 3.0), (228, 96, 3.1)], 9083); fig(s, 180, 98, 3.4, hair='26262e', coat='e8743a'); s.fill(s.rect(175, 78, 185, 79.6), hexc('f8f0a0')); legs(s, 346, 88, .82, 8, 2, 9084); tae(s, 50, 100, 5.4); han(s, 26, 101, 5.4); siren(s, 262, 76); cars(s, (262,), 86, 9085, .9, False); rainlines(s, 160, 9086, 'c8d0e0', .4); s.lamps.append((346, 50, 60, hexc('8a9ac0'), .5)); return s
@scene
def red_avenue():
    """전조등이 켜진 세종대로, 길을 건너오는 다리들"""
    s = avenue('red', 9091, 56, 14, True, True, 62); redwet(s, 64, 9092, .7); door(s, 300, 66, 26, 44, False, 'ff8a70'); s.lamps += [(300, 44, 70, hexc('ff6a50'), .7)]; legs(s, 270, 86, 1.12, 9, 3, 9093); cars(s, (22, 62), 78, 9094, .9, True); cars(s, (30, 82), 94, 9095, 1.2, True); cars(s, (392, 356), 80, 9096, .9, True, -1); s.fill(ell(s, 272, 92, 70, 5), hexc('05060a'), .5); rainlines(s, 200, 9097, 'c8d0e0', .45); dome(s, -4, 98, 70, 60, .7); s.lamps.append((120, 86, 110, hexc('fff0c8'), .6)); return s
@scene
def red_blankets():
    """비 그친 돌계단: 담요 쓴 사람들, 컵라면의 김, 손가락으로 세는 사람"""
    s = avenue('red', 9101, 58, 16, True, False, 64); redwet(s, 66, 9102, .5); [s.fill(s.poly([(0, 78 + i * 7), (150 - i * 6, 78 + i * 7), (156 - i * 6, 85 + i * 7), (0, 85 + i * 7)]), hexc(c)) for i, c in enumerate(('565864', '4a4c58', '5a5c68', '464854'))]; s.lamps += [(110, 74, 130, hexc('ffd890'), .9), (250, 70, 80, hexc(YEL), .5)]
    r = rnd(9103); [sitb(s, x, y, k, KR[i % 3], ('9aa4a6', 'c88a5a', '7a8ab0', 'b0a088', '8a6a7a', '6a8a7a')[i % 6]) for i, (x, y, k) in enumerate(((14, 82, 3.0), (32, 83, 3.2), (54, 82, 2.6), (74, 83, 3.1), (96, 82, 3.0), (120, 83, 2.8), (22, 92, 3.4), (48, 93, 3.4), (88, 92, 3.3), (112, 93, 3.1)))]; s.fill(ell(s, 68, 97, 15, 5), hexc('c8a060')); [s.fill(s.disc(62 + i * 11, 93.6, 3.2), hexc(('2a2226', '4a3428')[i])) for i in range(2)]; [bar_(s, x, 87, x + 6, 93, 'e85a3a') or bar_(s, x, 86, x + 6, 88, 'f8f0e0') or steam_(s, x + 3, 82, 4, .5) for x in (134, 100)]
    x, y, k = 214, 98, 7.4; hs(s, x, y, k); s.fill(s.line([(x - 10, y - 44), (x - 22, y - 40), (x - 32, y - 42)], 4), hexc('34466c')); s.fill(ell(s, x - 34, y - 42, 3.4, 2.4), hexc('e6c6ac')); s.fill(s.line([(x - 36, y - 42.6), (x - 41, y - 43.4)], 1), hexc('e6c6ac')); s.fill(s.rect(x - 7, y - 60, x - 3, y - 57), hexc('f0c89a'))
    m = s.rect(306, 30, W, 102); s.fill(m, hexc('5a5c68')); s.fill(m & ((s.Y.astype(int) % 10 == 0) | ((s.X + (s.Y // 10) * 7).astype(int) % 18 == 0)), hexc('464854')); s.fill(m & (s.noise(8, 20, 2, seed=9104) > .56), hexc('3c3e4a'), .6); s.fill(s.rect(338, 48, 366, 98), hexc('74767f')); [s.fill(s.poly([(a, 102), (a + 6, 88), (a + 18, 90), (a + 20, 102)]), hexc(c)) for a, c in ((288, '6a6c78'), (302, '565864'), (376, '6a6c78'), (392, '5a5c68'))]; fig(s, 274, 94, 4.2, hair='26262e', coat='e8743a'); s.fill(s.rect(279, 74, 288, 86), hexc('f8f6ec')); [s.fill(s.rect(280.4, 76 + i * 2, 286.4, 77 + i * 2), hexc('5a5a6a')) for i in range(4)]; tae(s, 248, 100, 5.4); han(s, 302, 100, 5.4); return s
@scene
def red_knock():
    """문 없는 벽에 그려진 문: 하얀 안쪽, 얼굴 없는 그림자, 두 팔을 벌린 노란 불"""
    s = Scene('red', 9111); m = ONE(); s.fill(m, hexc('43454f')); s.fill(((s.Y.astype(int) % 17) == 0) | ((s.X + (s.Y // 17) * 23).astype(int) % 46 == 0), hexc('2e303a')); s.fill(s.noise(10, 22, 3, seed=9112) > .60, hexc('2c2e38'), .7); s.fill(s.rect(0, 84, W, H), hexc('2a2c36')); redwet(s, 85, 9113, .6); s.fill(s.rect(248, 6, 318, 92), hexc('5c5e68'))
    s.fill(s.rect(258, 14, 306, 90), hexc('05060a'), lit=False); s.fill(s.rect(260, 16, 304, 90), hexc('f6f8fc'), lit=False); s.fill(s.poly([(306, 14), (330, 8), (330, 100), (306, 90)]), hexc('0a0b12'), lit=False); s.fill(s.line([(308, 17), (328, 12), (328, 96), (308, 88)], 1), hexc('8a90a0'), .8, lit=False); s.fill(s.disc(325, 54, 2.4), hexc('c8a050'), lit=False); s.lamps += [(282, 60, 150, hexc('e8f0ff'), .9)]
    x, y, k = 282, 90, 6.6; c = hexc('1c1e28'); s.fill(s.poly([(x - 9, y), (x - 11, y - 30), (x - 7, y - 45), (x + 7, y - 45), (x + 11, y - 30), (x + 9, y)]), c, lit=False); s.fill(ell(s, x, y - 53, 7.4, 8.6), c, lit=False); s.fill(s.line([(x - 8, y - 40), (x - 26, y - 44), (x - 38, y - 46)], 4), c, lit=False); s.fill(s.line([(x - 38, y - 46), (x - 45, y - 47)], 2), c, lit=False)
    s.fill(s.line([(236, 42), (150, 47), (40, 53)], 1), hexc('ffffff'), .85, lit=False); x = 158; dome(s, x, 98, 50, 80, .8); hs(s, x, 98, 7.6, arm='out'); s.fill(s.line([(x - 11, 50), (x - 27, 51)], 4), hexc('34466c')); r = rnd(9114); [s.glowfill(s.poly([(a, b), (a + q, b - q * 1.4), (a + q * 1.6, b + q * .4)]), hexc('ffe080'), .9) for a, b, q in zip(r.uniform(96, 214, 16), r.uniform(24, 84, 16), r.uniform(1.6, 4, 16))]
    tae(s, 62, 100, 6.0); han(s, 30, 101, 6.0); sitb(s, 378, 98, 3.2, KR[0], '7a8ab0'); sitb(s, 396, 99, 3.0, KR[1], 'c88a5a'); return s
@scene
def red_fold():
    """접힌 길: 종이 같은 벽 사이로 아홉 걸음, 등에 업힌 사람, 손안의 노란 점"""
    s = Scene('fld', 9121); s.fill(ONE(), hexc('14161e'))
    for i in range(7): q = i / 6; x0, x1 = 205 - 206 * (1 - q) ** 1.5 - 14, 205 + 206 * (1 - q) ** 1.5 + 14; c = hexc('8a92a4') * (.45 + .62 * q); s.fill(s.poly([(x0 - 30, 0), (x0, 8 * q), (x0 + 5, H - 34 * q), (x0 - 30, H)]) | s.poly([(x1 + 30, 0), (x1, 8 * q), (x1 - 5, H - 34 * q), (x1 + 30, H)]), c * (1.0 if i % 2 else .78)); s.fill(s.line([(x0, 8 * q), (x0 + 5, H - 34 * q)], 1) | s.line([(x1, 8 * q), (x1 - 5, H - 34 * q)], 1), hexc('eef4fc'), .75, lit=False)
    m = s.rect(196, 10, 214, 66); s.fill(m, hexc('ffffff'), lit=False); s.lamps += [(205, 34, 120, hexc('f0f6ff'), .34)]; s.fill(s.poly([(190, 66), (220, 66), (330, H), (80, H)]), hexc('5a6274')); [s.fill(s.line([(190 - 110 * t, 66 + 36 * t), (220 + 110 * t, 66 + 36 * t)], 1), hexc('eef4fc'), .8, lit=False) for t in (np.arange(1, 10) / 9) ** 1.7]
    [s.fill(s.poly([(20 + i * 6, 20 + i * 20), (40 + i * 6, 16 + i * 20), (42 + i * 6, 26 + i * 20), (22 + i * 6, 30 + i * 20)]), hexc('c8a070') * (1.2 - i * .2), .5) or s.fill(s.rect(24 + i * 6, 22 + i * 20, 27 + i * 6, 25 + i * 20), hexc('ffd890'), .7, lit=False) for i in range(3)]
    x, y, k = 212, 98, 8.0; s.fill(s.poly([(x - 34, y - 50), (x - 12, y - 56), (x - 2, y - 44), (x - 8, y - 26), (x - 30, y - 24)]), hexc('34466c')); s.fill(s.poly([(x - 32, y - 28), (x - 14, y - 26), (x - 20, y - 4), (x - 29, y - 5)]), hexc('22262e')); s.fill(ell(s, x - 25, y - 2, 6, 3), hexc('0c0c12')); s.fill(s.disc(x - 25, y - 60, 9.4), hexc('e6c6ac')); s.fill(s.disc(x - 27, y - 63, 10) & ((s.Y < y - 62) | (s.X < x - 31)), hexc('7a5030')); s.fill(s.rect(x - 22, y - 60, x - 17, y - 57.6), hexc('f0b080')); s.fill(s.poly([(x - 36, y - 52), (x - 13, y - 54), (x - 13, y - 48), (x - 34, y - 46)]), hexc('e4e6e4')); s.fill(s.line([(x - 26, y - 42), (x - 16, y - 35)], 1), hexc('fff0c0'), lit=False)
    tae(s, x, y, k); s.fill(s.line([(x - 14, y - 50), (x + 2, y - 48), (x + 9, y - 42)], 4), hexc('2c3a5c')); s.fill(ell(s, x + 10, y - 41, 3, 2.6), hexc('e6c6ac')); s.fill(s.line([(x - 12, y - 30), (x - 24, y - 24)], 5), hexc('2c3f66'))
    s.glowfill(s.poly([(x + 21, y - 30), (x + 26, y - 34), (x + 29, y - 28), (x + 24, y - 25)]), hexc('ffd860'), 1.0); s.lamps.append((x + 25, y - 30, 40, hexc('ffd060'), .5)); r = rnd(9122); [s.glowfill(s.rect(a, b, a + 1.6, b + 1.6), hexc('ffe8a0'), .7) for a, b in zip(r.uniform(150, 190, 12), r.uniform(20, 90, 12))]; return s
@scene
def red_door():
    """문턱에 걸터앉은 그림자와 마주 선 사람, 길 건너로 옮겨 가는 담요들"""
    s = Scene('red', 9131); s.fill(ONE(), hexc('43454f')); s.fill(((s.Y.astype(int) % 17) == 0) | ((s.X + (s.Y // 17) * 23).astype(int) % 46 == 0), hexc('2e303a')); s.fill(s.noise(10, 22, 3, seed=9132) > .60, hexc('2c2e38'), .7); s.fill(s.rect(0, 0, 150, 72), hexc('10121a')); [s.fill(s.rect(6 + i * 24, 18 + (i % 3) * 8, 26 + i * 24, 72), hexc('24222c')) for i in range(6)]; s.glowfill(s.rect(20, 50, 24, 54), hexc('ff5040'), .8); s.fill(s.rect(0, 72, W, H), hexc('2a2c36')); redwet(s, 74, 9133, .6); folks(s, [(18 + i * 15, 76 + (i % 2), 1.7) for i in range(8)], 9134); siren(s, 132, 66)
    s.fill(s.rect(246, 8, 296, 88), hexc('05060a'), lit=False); s.fill(s.rect(248, 10, 294, 88), hexc('f6f8fc'), lit=False); s.fill(s.poly([(296, 8), (318, 3), (318, 97), (296, 88)]), hexc('0a0b12'), lit=False); s.fill(s.line([(298, 11), (316, 7), (316, 93), (298, 86)], 1), hexc('8a90a0'), .8, lit=False); s.fill(s.disc(313, 50, 2.4), hexc('c8a050'), lit=False); s.lamps += [(270, 50, 150, hexc('e8f0ff'), .9)]
    x, y = 268, 88; c = hexc('1c1e28'); s.fill(s.poly([(x - 9, y - 4), (x - 10, y - 26), (x - 6, y - 38), (x + 6, y - 38), (x + 10, y - 26), (x + 9, y - 4)]), c, lit=False); s.fill(ell(s, x - 1, y - 46, 7.2, 8.4), c, lit=False); [s.fill(s.line([(x + a, y - 6), (x + a - 13, y - 3), (x + a - 12 + b, y + 11)], 5), c, lit=False) for a, b in ((-1, -4), (5, 3))]; s.fill(s.line([(x + 8, y - 32), (x + 13, y - 18), (x + 10, y - 6)], 3), c, lit=False)
    han(s, 186, 100, 8.0); s.glowfill(s.disc(198, 62, 2), hexc('ffd860'), .6); [s.glowfill(s.poly([(a, b), (a + 3, b - 3), (a + 4, b + 1)]), hexc('ffd860'), .8) for a, b in ((150, 96), (222, 94), (164, 90), (236, 98))]; return s
@scene
def red_ward():
    """유리 너머의 침대와 비어 있는 이름 칸, 복도의 창과 까만 비닐봉지"""
    s = Scene('dwn', 9141); s.t = dict(s.t, amb=.70, ambc=(.95, .99, 1.05)); s.fill(ONE(), hexc('8a98a2')); s.fill(s.rect(0, 0, W, 8), hexc('6a7880')); [s.glowfill(s.rect(x, 2, x + 34, 5), hexc('ffffff'), .8 if i % 2 == 0 else .1) for i, x in enumerate(range(14, W, 66))]; s.fill(s.rect(0, 78, W, H), hexc('6a767e')); s.fill(s.rect(0, 78, W, H) & (((s.X + s.Y).astype(int) % 24) == 0), hexc('7a868e')); bar_(s, 0, 74, W, 79, '4a8a7a')
    bar_(s, 142, 10, 372, 76, '4a5860'); m = s.rect(146, 14, 368, 72); s.fill(m, hexc('c4d0d4')); s.fill(m & (s.Y > 60), hexc('98a6ac')); s.lamps += [(290, 30, 120, hexc('f0f8ff'), .34)]
    bar_(s, 196, 50, 304, 56, 'f8fafa'); bar_(s, 196, 56, 304, 60, 'a8b4ba'); [bar_(s, x, 60, x + 2.4, 70, '7a8890') for x in (200, 298)]; bar_(s, 190, 34, 196, 64, 'b0bcc2'); s.fill(s.poly([(214, 50), (222, 44), (276, 43), (300, 48), (300, 54), (214, 54)]), hexc('e8f0f2')); s.fill(s.poly([(222, 46), (276, 45), (300, 49), (300, 52), (222, 50)]), hexc('ccd8dc')); s.fill(ell(s, 205, 47, 9, 4), hexc('ffffff')); s.fill(ell(s, 207, 44, 5.4, 4), hexc('e6c6ac')); s.fill(ell(s, 204.6, 42.4, 6, 4) & ((s.Y < 43) | (s.X < 203)), hexc('7a5030')); s.fill(s.line([(238, 47), (250, 50)], 3), hexc('e6c6ac')); s.fill(s.rect(249, 48, 253, 51), hexc('f0b080'))
    bar_(s, 184, 20, 216, 30, 'ffffff'); s.fill(s.rect(186, 22, 214, 28), hexc('eef2f2')); s.fill(s.rect(188, 26, 212, 26.8), hexc('c0ccd0')); bar_(s, 318, 22, 348, 44, '2a363e'); s.fill(s.line([(320, 34), (326, 34), (329, 27), (332, 40), (335, 34), (346, 34)], 1), hexc('60f0a0'), lit=False); bar_(s, 331, 44, 334, 68, '7a8890'); s.fill(s.line([(318, 40), (290, 46)], 1), hexc('5a6a72')); s.fill(m & (np.abs((s.X - s.Y * .7) % 88) < 9), hexc('ffffff'), .16, lit=False)
    [bar_(s, x, 84, x + 26, 87, '4a7a9a') or bar_(s, x, 72, x + 26, 78, '5a8aaa') or [bar_(s, x + a, 87, x + a + 2, 97, '5a666e') for a in (2, 22)] for x in (18, 46, 74, 102)]; x, y, k = 32, 96, 5.0; s.fill(s.poly([(x - 8, 86), (x - 7, 68), (x - 4, 62), (x + 4, 62), (x + 7, 68), (x + 8, 86)]), hexc('3a6480')); s.fill(s.rect(x - 7, 84, x + 7, 97), hexc('2a2a36')); s.fill(s.disc(x, 56, 6.4), hexc('f0d4c0')); s.fill(s.disc(x, 53.6, 7) & (s.Y < 56), hexc('84847f')); [s.fill(s.poly([(x + d * 7, 50), (x + d * 11, 58), (x + d * 9, 70), (x + d * 6, 62)]), hexc('84847f')) for d in (-1, 1)]; s.fill(s.line([(6, 82), (120, 76)], 2), hexc('5a4a3a')); s.fill(s.poly([(120, 74), (134, 75.4), (120, 78)]), hexc('e8f0f4')); s.fill(s.poly([(114, 77), (118, 88), (110, 92), (112, 78)]), hexc('d8343a')); s.fill(ell(s, x + 8, 80, 3, 2.4), hexc('fdfdfa'))
    x = 88; s.fill(s.poly([(x - 8, 88), (x - 7, 70), (x + 7, 70), (x + 8, 88)]), hexc('b87a8a')); s.fill(s.poly([(x - 5, 88), (x - 4, 73), (x + 4, 73), (x + 5, 88)]), hexc('f0ece0')); s.fill(s.rect(x - 6, 86, x + 6, 97), hexc('5a4a5a')); s.fill(s.disc(x, 65, 5.6), hexc('e0bc9c')); s.fill(s.disc(x, 62, 6.4) & (s.Y < 64.4), hexc('c8c4c4')); s.fill(s.poly([(x - 7, 80), (x + 7, 80), (x + 9, 90), (x - 9, 90)]), hexc('17181f')); s.fill(ell(s, x, 97, 6, 1.4), hexc('9ab0bc'), .8); tae(s, 176, 101, 5.8); han(s, 388, 102, 5.8); return s
@scene
def red_roof():
    """새벽 4시의 옥상: 하얀 연기 몇 줄, 헬기장의 상자들, 난간에 선 두 사람"""
    s = Scene('dwn', 9151); s.sky(horizon=58, cloud_y=(4, 24)); s.rgb *= .84; s.skyline(62, 30, 9152, .56, 'b1', .06, wins=16); tower(s, 96, 16, -4, 60); [s.fill(ell(s, x + np.sin(i * .8 + x) * 3 + i * 1.5, 56 - i * 7, 3 + i * 1.9, 5), hexc('dfe6ea'), .46 - i * .05, lit=False) for x in (150, 226, 262, 366) for i in range(8)]; s.skyline(76, 52, 9153, .28, 'b2', .02, wins=18); s.glowfill(s.disc(338, 32, 1.4), hexc('ffffff'), 1.4); s.fill(s.rect(331, 32, 346, 33) | s.rect(338, 25, 339, 40), hexc('ffffff'), .7, lit=False); heli(s, 40, 20, .5, '3a4a5a', 1)
    s.fill(s.rect(0, 82, W, H), hexc('6a767c')); wet(s, 84, 9154, .4, ('dfe8f0', 'ffe8c0')); bar_(s, 0, 70, W, 72, 'a8b4ba'); [bar_(s, x, 72, x + 1.4, 84, '8a969e') for x in range(4, W, 15)]; bar_(s, 0, 81, W, 84, '8a969e')
    for x, y, w, h, c in ((292, 98, 34, 15, 'c89a64'), (328, 98, 30, 13, 'd8c0a0'), (300, 83, 30, 12, 'b88a54'), (362, 99, 36, 18, '6a7a8a'), (334, 85, 24, 11, 'e0ccaa')): boxm(s, x, y, w, h, c, False); s.fill(s.rect(x + w * .3, y - h * .66, x + w * .7, y - h * .4), hexc('5a4030'), .8)
    [lantern(s, x, y, 1.0, 'f0e0a0', 6) for x, y in ((308, 68), (322, 68))]; lantern(s, 246, 68, 1.2, r=50); tae(s, 172, 97, 6.6); han(s, 212, 98, 6.6); [bar_(s, x, 65, x + 4, 70, 'e8c890') for x in (118, 126)]; seo(s, 24, 62, 2.6); s.fill(s.rect(8, 60, 40, 64), hexc('4a5a64')); return s

# ================================================================ 새벽의 광장
def bigscreen(s, x0, y0, x1, y1, seed=1, cap=True):
    """전광판: 하얀 방의 원탁, 잔을 든 하얀 머리, 붉은 자막"""
    w, h = x1 - x0, y1 - y0; X = lambda t: x0 + w * t; Y = lambda t: y0 + h * t; bar_(s, x0 - 4, y0 - 4, x1 + 4, y1 + 4, '1c222a'); m = s.rect(x0, y0, x1, y1); L = lambda q, c, a=1.0: s.fill(q & m, hexc(c), a, lit=False); L(m, 'e8e4dc'); L(s.Y > Y(.62), 'cfc8bc'); L(((s.X.astype(int) - int(x0)) % max(6, int(w / 11)) == 0) & (s.Y < Y(.62)), 'd4cec4'); L(s.poly([(X(.40), Y(0)), (X(.60), Y(0)), (X(.55), Y(.12)), (X(.45), Y(.12))]), 'c8a860'); [L(s.disc(X(t), Y(.13), max(1, h * .025)), 'fff4c8') for t in (.42, .46, .5, .54, .58)]
    L(ell(s, X(.5), Y(.80), w * .36, h * .17), 'ffffff'); L(ell(s, X(.5), Y(.83), w * .36, h * .17) & ~ell(s, X(.5), Y(.80), w * .36, h * .17), 'b8b2a8')
    for t, c in ((.14, '3a3a48'), (.26, '6a5040'), (.74, '3a4a5a'), (.87, '4a3a4a')): L(ell(s, X(t), Y(.66), w * .040, h * .17), c); L(s.disc(X(t), Y(.44), h * .062), c); L(m & s.rect(X(t) - w * .05, Y(.40), X(t) + w * .05, Y(.49)), 'e8e4dc', .55)
    x, k = X(.5), h / 14; L(s.poly([(x - 2.4 * k, Y(.84)), (x - 2.0 * k, Y(.50)), (x + 2.0 * k, Y(.50)), (x + 2.4 * k, Y(.84))]), '17181f'); L(ell(s, x, Y(.365), 1.55 * k, 1.8 * k), 'fbe8dc'); L((s.disc(x, Y(.325), 1.95 * k) & (s.Y < Y(.335))) | s.rect(x - 1.9 * k, Y(.30), x - 1.25 * k, Y(.47)) | s.rect(x + 1.25 * k, Y(.30), x + 1.9 * k, Y(.44)), 'fdfdff'); [L(s.rect(x + a * k - .5, Y(.36), x + a * k + max(1, .26 * k), Y(.36) + max(1.2, .4 * k)), '0a0a10') for a in (-.75, .5)]; L(s.line([(x - .6 * k, Y(.44)), (x, Y(.452)), (x + .7 * k, Y(.434))], 1), 'b86a60'); L(s.line([(x + 1.7 * k, Y(.60)), (x + 3.3 * k, Y(.52)), (x + 3.6 * k, Y(.44))], max(2, int(.8 * k))), '17181f'); L(s.poly([(x + 3.0 * k, Y(.36)), (x + 4.6 * k, Y(.36)), (x + 4.2 * k, Y(.44)), (x + 3.3 * k, Y(.44))]), 'ffffff'); L(s.line([(x + 3.1 * k, Y(.36)), (x + 4.5 * k, Y(.36))], 1), 'c88a40')
    if cap: L(s.rect(x0, Y(.86), x1, Y(.985)), 'd02824'); r = rnd(seed); a = X(.05); [(L(s.rect(q[0], Y(.90), q[0] + q[1], Y(.95)), 'ffffff')) for q in [(a + i * w * .062, w * (.045 if i % 4 else .034)) for i in range(15)]]
    s.lamps.append((X(.5), Y(.5), w * .8, hexc('f4f0e8'), .5))
@scene
def red_screen():
    """동이 트기 전의 광장: 건물 벽 가득한 화면, 고개를 든 사람들, 빈 동그라미"""
    s = avenue('dwn', 9161, 58, 6, False, False, 66); s.fill(s.rect(10, 0, 200, 68), hexc('5a6a78')); s.fill(s.rect(10, 0, 200, 68) & (s.X.astype(int) % 9 == 0), hexc('4a5a68')); bigscreen(s, 26, 4, 184, 62, 9162); s.fill(s.rect(10, 62, 200, 70), hexc('3c4a56')); [s.fill(s.rect(x, 63, x + 14, 70), hexc('26323c')) for x in range(16, 196, 20)]
    wet(s, 74, 9163, .5, ('e8e4dc', 'dfe8f0')); s.fill(ell(s, 268, 92, 62, 9), hexc('98a6ae'), .5)
    P = [(16, 92, 3.6), (40, 97, 3.8), (64, 91, 3.4), (88, 98, 3.9), (112, 92, 3.4), (136, 99, 3.8), (164, 94, 3.5), (186, 100, 3.8), (330, 88, 3.4), (350, 98, 4.0), (374, 90, 3.6), (396, 97, 3.8)]; folks(s, P, 9164); [s.fill(s.rect(x + 1.6 * k, y - 6.6 * k, x + 2.7 * k, y - 4.6 * k), hexc('e8e4dc'), lit=False) for x, y, k in P[::2]]
    han(s, 274, 99, 7.0); tae(s, 228, 98, 6.4); fig(s, 306, 99, 3.0, hair='3a2a22', coat='e8b048', legs='4a5a7a', arm='up'); return s
@scene
def red_warrant():
    """광장 가장자리의 까만 차 여섯 대, 허리마다 달린 무전기, 세 걸음"""
    s = avenue('dwn', 9171, 58, 4, True, False, 64); wet(s, 70, 9172, .5, ('ffe8c0', 'dfe8f0')); bigscreen(s, 18, 10, 84, 40, 9173); bar_(s, 48, 44, 54, 66, '3c4a56')
    for i, x in enumerate((24, 66, 108, 300, 342, 386)): c = '14161e'; y = 78 + (i % 2); s.fill(s.rect(x - 19, y - 11, x + 19, y - 2), hexc(c)); s.fill(s.poly([(x - 14, y - 11), (x - 10, y - 18), (x + 10, y - 18), (x + 15, y - 11)]), hexc(c) * 1.3); s.fill(s.poly([(x - 11, y - 11.4), (x - 8, y - 16.6), (x + 8, y - 16.6), (x + 12, y - 11.4)]), hexc('46586a')); [s.fill(s.disc(x + a, y - 2, 3.2), hexc('08090c')) for a in (-11, 11)]; s.fill(s.rect(x - 19, y - 7, x + 19, y - 6), hexc('4a5464')); s.glowfill(s.rect(x + 17, y - 9, x + 19.4, y - 7), hexc('fff4d8'), .7)
    for x, y, k in ((46, 90, 4.0), (88, 92, 4.2), (126, 88, 3.9), (292, 88, 3.9), (324, 92, 4.2), (364, 90, 4.0)): fig(s, x, y, k, hair='26262e', coat='34466c', legs='20242c'); s.fill(s.rect(x + 1.0 * k, y - 4.2 * k, x + 2.0 * k, y - 2.6 * k), hexc('0c0e14')); s.fill(s.line([(x + 1.8 * k, y - 4.2 * k), (x + 1.8 * k, y - 5.8 * k)], 1), hexc('0c0e14')); s.glowfill(s.rect(x + 1.2 * k, y - 3.8 * k, x + 1.6 * k, y - 3.4 * k), hexc('60f0a0'), .6)
    x = 174; tae(s, x, 100, 7.2); s.fill(s.line([(x + 10, 56), (x + 20, 48), (x + 13, 42)], 4), hexc('2c3f66')); bar_(s, x + 9, 34, x + 14, 44, '14161c'); s.fill(s.line([(x + 13, 34), (x + 13, 25)], 1), hexc('14161c')); s.glowfill(s.rect(x + 10, 36, x + 12, 37.6), hexc('60f0a0'), .8); han(s, 246, 100, 7.2); [s.fill(ell(s, q, 99, 4, 1.2), hexc('54626c')) for q in (194, 210, 226)]; return s
@scene
def red_end():
    """해가 뜬다: 거울이 된 젖은 광장, 가운데의 빈자리, 전깃줄의 새 한 마리"""
    s = avenue('dwx', 9181, 58, 0, True, False, 64); s.glowfill(s.disc(336, 52, 9), hexc('fff8e0'), 1.2); s.rgb += (np.exp(-np.hypot((s.X - 336) / 120, (s.Y - 52) / 46) ** 2) * .30)[..., None] * hexc('ffe8b0'); m = s.Y > 65; ref = s.rgb[::-1].copy(); s.fill(m & (s.noise(40, 2, 3, seed=9182) > .34), hexc('f4e4c4'), .45); s.fill(m & (np.abs(s.X - 336 + (s.noise(8, 2, 2, seed=9183) - .5) * 20) < 9 + (s.Y - 64) * .3), hexc('fffaf0'), .75, lit=False); [s.fill(s.rect(a, b, a + 9, b + 1), hexc('fffaf0'), .6, lit=False) for a, b in zip(rnd(9184).uniform(0, W, 60), rnd(9185).uniform(68, 101, 60))]
    s.fill(s.line([(0, 14), (110, 20), (230, 17), (W, 10)], 1), hexc('4a5660')); x = 150; s.fill(ell(s, x, 16.4, 4, 2.4), hexc('5a6470')); s.fill(s.disc(x + 3.6, 13.4, 1.8), hexc('5a6470')); s.fill(s.poly([(x - 3, 16), (x - 9, 18.4), (x - 3, 18)]), hexc('4a5460')); s.fill(s.rect(x + 5, 13, x + 7, 14), hexc('d8a040'))
    s.fill(ell(s, 236, 92, 34, 5.4), hexc('fffaf0'), .55); [s.fill(ell(s, a, 92 + b, 4.4, 1.6), hexc('6a7478'), .8) or s.fill(ell(s, a + 5, 92 + b, 1.6, 1.1), hexc('6a7478'), .8) for a, b in ((230, -1.4), (240, 2))]; x = 168; tae(s, x, 101, 7.0); s.fill(s.line([(x + 10, 58), (x + 22, 60), (x + 30, 58)], 4), hexc('2c3f66')); s.fill(ell(s, x + 32, 57.4, 3.6, 2), hexc('f4d4bc'))
    for x, y, k in ((40, 92, 4.0), (78, 96, 4.2), (108, 88, 3.7), (312, 92, 4.0), (352, 96, 4.2), (388, 90, 3.8)): fig(s, x, y, k, hair='26262e', coat='34466c', legs='20242c'); s.fill(ell(s, x, y + 1, 3 * k, .6 * k), hexc('8a8a80'), .5)
    s.lamps += [(336, 52, 260, hexc('fff0c8'), .5)]; return s

def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(S17); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S17[n]().finish(os.path.join(out, n + '.png'), ncolors=232); print('ok', n)
if __name__ == '__main__': main()
