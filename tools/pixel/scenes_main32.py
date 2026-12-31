# 본 게임 32챕터 장소 그림. 사용: python3 tools/pixel/scenes_main32.py <폴더> [이름 …]
# 색으로 묶는다: 어디에나 노란 선 하나. 멎은 더블린은 꿀빛 6월 / 풀린 뒤에는 주황과 남색의 저녁, 도서관의 등불 / 서울은 옅은 하늘빛 봄과 개나리
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main31 import *
from scenes_main24 import clubroom, libroom, shelf, glamp, table, apron, counter, ribbon, pencil, bigbook, DOORS, ver
from scenes_main23 import june16, cottage, kroom, kata, gull, sidesun, vest, washline
from scenes_main21 import YUNS
from scenes_main18 import goc
from scenes_main14 import eze
from scenes_main13 import eri
from scenes_main12 import mesha, dove
from scenes_main8 import asl
from scenes_main10 import bk
from scenes_main6 import petals, steam_, tentacle
from scenes_main3 import lin
import scenes_main1 as S1
import scenes_main30 as C30
import kit
S32 = {}
def scene(f): S32[f.__name__] = f; return f
YL, YL2, BRK, BRK2, STN = 'f8d030', '24222a', 'b8644a', '8c4a3a', 'b4ac9c'
for _k, _v in {
 'dj': dict(sky=[(0, '86c4e4'), (34, 'c8e0dc'), (62, 'fbe4a8')], glow=(330, 40, 'fff0b8', .4), moon=None, stars=0, cloud=('e8f0ec', 'ffffff'), haze='f4dcae', amb=.95, ambc=(1.03, 1.0, .95), lamp='ffe0a0', win='fff0c0'),
 'dk': dict(sky=[(0, '2c3468'), (34, '6c5c98'), (56, 'e8886c'), (72, 'ffc47c')], glow=(90, 60, 'ffd08c', .45), moon=None, stars=26, cloud=('4c4880', 'e08c80'), haze='a87890', amb=.74, ambc=(.98, .95, 1.06), lamp='ffd488', win='ffe0a0'),
 'sb': dict(sky=[(0, '8cc4ec'), (40, 'c4e2f4'), (70, 'f4f4e8')], glow=(300, 14, 'ffffff', .3), moon=None, stars=0, cloud=('eef6fc', 'ffffff'), haze='d4e6ee', amb=.98, ambc=(1.0, 1.0, 1.0), lamp='ffe8b0', win='fff0c0', sea=('4c94bc', '8cc8e0', 'ffffff')),
 'se': dict(sky=[(0, '6c84c4'), (34, 'f0a48c'), (60, 'ffd090')], glow=(300, 52, 'ffe0a0', .5), moon=None, stars=0, cloud=('c88c9c', 'ffd0a8'), haze='e8b49c', amb=.86, ambc=(1.03, .97, .95), lamp='ffd890', win='ffe4a0'),
 'sn': dict(sky=[(0, '141c44'), (40, '283c78'), (70, '5470a8')], glow=(205, 30, 'dce8ff', .2), moon=(338, 16, 6), stars=60, cloud=('24346c', '4c68a4'), haze='3c5088', amb=.70, ambc=(.95, .98, 1.08), lamp='ffd488', win='ffe0a0'),
}.items(): kit.TH[_k] = {**kit.TH['wd'], **_v}
# ---------------------------------------------------------------- 도구
def yline(s, x0, y0, x1, y1, w=3, posts=(), sag=2.0):
    """노란 선. 까만 빗금이 들어간다"""
    n = max(2, int(abs(x1 - x0) / 7)); P = [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * np.sin(np.pi * t)) for t in np.linspace(0, 1, n + 1)]
    for p in posts: X = x0 + (x1 - x0) * p; Y = y0 + (y1 - y0) * p; bar_(s, X - 1, Y - 3, X + 1.4, Y + 14, 'e8743a'); bar_(s, X - 4, Y + 13, X + 5, Y + 15.4, 'c85a2a'); bar_(s, X - 1, Y + 3, X + 1.4, Y + 5, 'fbf8ee')
    for i in range(n): line_(s, [P[i], P[i + 1]], w, YL if i % 2 == 0 else YL2, 1, False) if False else (line_(s, [P[i], P[i + 1]], w, YL, 1, False), line_(s, [((P[i][0] * 2 + P[i + 1][0]) / 3, (P[i][1] * 2 + P[i + 1][1]) / 3), ((P[i][0] + P[i + 1][0] * 2) / 3, (P[i][1] + P[i + 1][1] * 2) / 3)], w, YL2, 1, False))
def dial32(s, x, y, r, h=16, m=12, sec=None, c='f8f0dc', rim='8a6a3c', ticks=True):
    s.fill(s.disc(x, y, r), hexc(c), lit=False); s.fill(np.abs(np.hypot(s.X - x, s.Y - y) - r) < max(.8, r * .09), hexc(rim), lit=False); r > 7 and ticks and [s.fill(s.disc(x + r * .8 * np.cos(a), y + r * .8 * np.sin(a), max(.6, r * .05)), hexc('4c4048'), lit=False) for a in np.arange(12) * np.pi / 6]
    a = (h % 12 + m / 60) / 12 * 2 * np.pi; b = m / 60 * 2 * np.pi; line_(s, [(x, y), (x + r * .5 * np.sin(a), y - r * .5 * np.cos(a))], max(1, r * .14), '2c2430', 1, False); line_(s, [(x, y), (x + r * .76 * np.sin(b), y - r * .76 * np.cos(b))], max(1, r * .09), '2c2430', 1, False); sec is not None and line_(s, [(x, y), (x + r * .8 * np.sin(sec), y - r * .8 * np.cos(sec))], 1, 'd83c38', 1, False)
def brickm(s, m, c, seed=1, k=.86):
    s.fill(m, hexc(c)); s.fill(m & ((s.Y.astype(int) % 4 == 0) | (((s.X + (s.Y.astype(int) // 4 % 2) * 4).astype(int) % 8 == 0))), hexc(c) * k, .7); s.fill(m & (s.noise(5, 3, 2, seed=seed) > .66), hexc(c) * 1.12, .5)
def crabtower(s, x, y, k=1.0, up=False, night=False, m=12, legs=True, tilt=0):
    """시계탑을 등에 진 집게. y는 바닥"""
    g = 14 * k if up else 6 * k
    if legs:
        for d in (-1, 1):
            for i in range(3): a, b, q = (12 + i * 11) * k, (22 + i * 13) * k, (24 - i * 5 + (8 if up else 0)) * k; line_(s, [(x + d * 7 * k, y - g - 3 * k), (x + d * a, y - q), (x + d * b, y)], max(2, 4.4 * k), '8c8478' if i % 2 else 'a09888'); s.fill(s.disc(x + d * a, y - q, 3 * k), hexc('c4bcac'))
        for d in (-1, 1): X, Y = x + d * 30 * k, y - (36 if up else 14) * k; line_(s, [(x + d * 8 * k, y - g - 5 * k), (x + d * 20 * k, y - g - 10 * k), (X, Y)], max(2, 5.4 * k), 'a09888'); poly_(s, [(X - d * 3 * k, Y + 3 * k), (X + d * 3 * k, Y - 10 * k), (X + d * 10 * k, Y - 13 * k), (X + d * 8 * k, Y - 3 * k)], 'c4bcac'); poly_(s, [(X + d * 1 * k, Y + 4 * k), (X + d * 12 * k, Y - 2 * k), (X + d * 15 * k, Y - 8 * k), (X + d * 11 * k, Y + 5 * k)], 'b0a898')
        s.fill(ell(s, x, y - g - 1 * k, 13 * k, 6 * k), hexc('9c8c80')); [(line_(s, [(x + d * 4 * k, y - g), (x + d * 5 * k, y - g + 5 * k)], 1, '4c4440'), s.fill(s.disc(x + d * 5 * k, y - g + 5 * k, 1.4 * k), hexc('1c1a20'))) for d in (-1, 1)]
    t = tilt; T = lambda u, v: (x + u * k + t * v * k, y - g - v * k); brickm(s, s.poly([T(-10, 3), T(10, 3), T(9, 52), T(-9, 52)]), BRK if not night else '6c4a5c', 7); poly_(s, [T(4, 3), T(10, 3), T(9, 52), T(4, 52)], BRK2 if not night else '4c344c', .45); [poly_(s, [T(-11, v), T(11, v), T(11, v + 2.4), T(-11, v + 2.4)], 'e0d0b0' if not night else '8c7c94') for v in (28, 50)]
    poly_(s, [T(-11, 52), T(11, 52), T(0, 70)], '4c5c68' if not night else '2c2c4c'); line_(s, [T(0, 70), T(0, 76)], 1, 'e0b050'); [poly_(s, [T(u, v), T(u + 3, v), T(u + 3, v + 7), T(u, v + 7)], '3c3438' if not night else 'ffd890', 1, not night) for u, v in ((-6, 14), (2, 14))]; X, Y = T(0, 40); dial32(s, X, Y, 7.4 * k, 16, m, .3 if k > .8 else None)
def lcrab(s, x, y, k=1.0, kind='post', d=1):
    """작은 집게: 남의 물건을 지고 다닌다. y는 바닥"""
    for i in range(3): line_(s, [(x + (i * 3 - 3) * k, y - 3 * k), (x + (i * 5 - 7) * k, y - 4.4 * k), (x + (i * 6 - 8) * k, y)], max(1, 1.4 * k), 'a88c7c')
    s.fill(ell(s, x + 2 * d * k, y - 3 * k, 6 * k, 3 * k), hexc('c8a088')); line_(s, [(x + 6 * d * k, y - 3 * k), (x + 10 * d * k, y - 6 * k)], max(1, 2 * k), 'c8a088'); poly_(s, [(x + 9 * d * k, y - 5 * k), (x + 14 * d * k, y - 9 * k), (x + 12 * d * k, y - 4 * k)], 'e0b89c'); s.fill(s.disc(x + 7 * d * k, y - 6.4 * k, .9 * k), hexc('1c1a20'))
    if kind == 'post': bar_(s, x - 6 * k, y - 21 * k, x + 4 * k, y - 4 * k, '3c8c54'); bar_(s, x - 7 * k, y - 23 * k, x + 5 * k, y - 20 * k, '2c6c40'); bar_(s, x - 4 * k, y - 17 * k, x + 2 * k, y - 16 * k, '14281c')
    elif kind == 'phone': bar_(s, x - 7 * k, y - 27 * k, x + 5 * k, y - 4 * k, 'e0402c'); [bar_(s, x - 5 * k + a * 4 * k, y - 23 * k + b * 6 * k, x - 2 * k + a * 4 * k, y - 18.6 * k + b * 6 * k, 'f4ecd4') for a in (0, 1) for b in (0, 1, 2)]; bar_(s, x - 8 * k, y - 29 * k, x + 6 * k, y - 26 * k, 'b82c20')
    elif kind == 'pot': s.fill(ell(s, x - 2 * k, y - 9 * k, 8 * k, 6.4 * k), hexc('ffffff')); bar_(s, x - 5 * k, y - 17 * k, x + 1 * k, y - 15 * k, 'dce4ec'); s.fill(s.disc(x - 2 * k, y - 18 * k, 1.4 * k), hexc('4c84c4')); line_(s, [(x + 5 * k, y - 10 * k), (x + 10 * k, y - 15 * k)], max(1, 2 * k), 'ffffff'); [s.fill(s.disc(x - 5 * k + i * 3 * k, y - 9 * k, 1 * k), hexc('4c84c4')) for i in range(3)]
    elif kind == 'umb': s.fill(ell(s, x - 1 * k, y - 8 * k, 11 * k, 9 * k) & (s.Y < y - 7 * k), hexc('e0503c')); s.fill(ell(s, x - 1 * k, y - 8 * k, 4 * k, 9 * k) & (s.Y < y - 7 * k), hexc('f4e8d0'))
    elif kind == 'hat': bar_(s, x - 9 * k, y - 8 * k, x + 7 * k, y - 6 * k, 'e8d08c'); bar_(s, x - 5 * k, y - 14 * k, x + 3 * k, y - 7 * k, 'e8d08c'); bar_(s, x - 5 * k, y - 9.4 * k, x + 3 * k, y - 7.8 * k, 'c84a3c')
JCOL = ('f4ead0', 'a8c8e4', 'e8b8ac', 'f0d890', 'c8b4dc', 'a4d0b4', 'f0a080')
def june(s, x, y, k, i=0, d=1, run=False, hat=False, bag=False):
    """2007년 6월의 사람: 반팔, 밝은 옷"""
    c = JCOL[i % 7]; h = ('6a4a34', '3a2a24', 'c89a54', 'a4603c', '8a8480')[(i * 3) % 5]
    if run: line_(s, [(x, y - 4 * k), (x + 2.6 * k * d, y - 2 * k), (x + 2 * k * d, y)], max(2, k * 1.0), '7a6c60'); line_(s, [(x, y - 4 * k), (x - 1.4 * k * d, y - 1.8 * k), (x - 3.4 * k * d, y - 1.4 * k)], max(2, k * 1.0), '6a5c54'); poly_(s, [(x - 1.6 * k + .5 * k * d, y - 7 * k), (x + 1.6 * k + .5 * k * d, y - 7 * k), (x + 1.7 * k, y - 3.4 * k), (x - 1.7 * k, y - 3.4 * k)], c); line_(s, [(x + 1.4 * k * d, y - 6.4 * k), (x + 3.4 * k * d, y - 5.4 * k)], max(1, k * .7), 'f0ccb0'); s.fill(s.disc(x + .8 * k * d, y - 8.4 * k, 1.5 * k), hexc('f0ccb0')); s.fill(s.disc(x + .7 * k * d, y - 8.8 * k, 1.6 * k) & ((s.Y < y - 8.7 * k) | ((s.X - x - .7 * k * d) * d < -.4 * k)), hexc(h))
    else: fig(s, x, y, k, hair=h, coat=c, legs='7a6c60', skin='f0ccb0')
    if hat: bar_(s, x - 2.2 * k, y - 9.6 * k, x + 2.2 * k, y - 9 * k, 'f0dc9a'); bar_(s, x - 1.3 * k, y - 10.8 * k, x + 1.3 * k, y - 9.4 * k, 'f0dc9a')
    if bag: poly_(s, [(x + 1.8 * k * d, y - 4.4 * k), (x + 4 * k * d, y - 4.4 * k), (x + 3.7 * k * d, y - 2 * k), (x + 2.1 * k * d, y - 2 * k)], 'c89050'); s.fill(s.disc(x + 2.6 * k * d, y - 4.8 * k, .8 * k) | s.disc(x + 3.4 * k * d, y - 4.8 * k, .7 * k), hexc('f08a30'))
def child32(s, x, y, k, book=True): fig(s, x, y, k * .66, hair='a4603c', coat='f0d890', legs='7a8ca8', skin='f4d0b4'); book and (poly_(s, [(x - 1.5 * k, y - 3.7 * k), (x + 1.5 * k, y - 3.7 * k), (x + 1.4 * k, y - 1.9 * k), (x - 1.4 * k, y - 1.9 * k)], '2f6ac0'), bar_(s, x - .1 * k, y - 3.7 * k, x + .2 * k, y - 1.9 * k, 'f4f4ee'))
LEADC = dict(hair='c8c4bc', coat='6c8468', legs='4c4a48', skin='ecc8ac')      # 앞장선 사람
def lead(s, x, y, k, spread=False):
    fig(s, x, y, k, **LEADC); bar_(s, x + .3 * k, y - 5.8 * k, x + 1.3 * k, y - 5.1 * k, 'ffffff')
    if spread: [(line_(s, [(x + d * 1.4 * k, y - 6 * k), (x + d * 4.6 * k, y - 6.6 * k)], max(2, k), LEADC['coat']), s.fill(s.disc(x + d * 5 * k, y - 6.7 * k, .7 * k), hexc(LEADC['skin']))) for d in (-1, 1)]
def yunsg(s, x, y, k, horn=True):
    fig(s, x, y, k, **YUNS); bar_(s, x - 1.7 * k, y - 5.4 * k, x + 1.7 * k, y - 4.9 * k, 'f4f8f0', 1, False); [bar_(s, x + a * k, y - 4.4 * k, x + (a + .7) * k, y - 2.9 * k, '24242c') for a in (-1.5, -.3, .9)]
    if horn: poly_(s, [(x + 1.6 * k, y - 5 * k), (x + 2.6 * k, y - 5.4 * k), (x + 5 * k, y - 7 * k), (x + 5 * k, y - 3.4 * k), (x + 2.6 * k, y - 4.4 * k)], 'f4f4f0'); bar_(s, x + 4.7 * k, y - 7 * k, x + 5.3 * k, y - 3.4 * k, 'e0503c')
def dhouses(s, y=70, h0=40, x0=0, x1=W, w=34, i0=0, dim=1.0, lit_=False, doors=True, hz=0.0):
    """더블린의 벽돌집: 색색의 문"""
    x, i = x0, i0; Hz = hexc(s.t['haze']); q = lambda c, f=1.0: tuple(np.clip(hexc(c) * dim * f * (1 - hz) + Hz * hz, 0, 1))
    while x < x1:
        h = h0 + (i * 7 % 5) * 2; c = ('b86a4a', 'd8c8a8', 'c47a58', 'e0d4bc', 'a85c44', 'd09a78')[i % 6]; bar_(s, x, y - h, x + w, y, q(c)); s.fill(s.rect(x, y - h, x + w, y) & (s.Y.astype(int) % 3 == 0), np.array(q(c, .9)), .5); bar_(s, x, y - h, x + w, y - h + 2, q('f0e8d8')); [bar_(s, x + a, y - h - 6, x + a + 4, y - h, q('a8684a')) for a in (4, w - 8)]
        for a in range(3):
            for b in range(2): on = lit_ and (i * 5 + a * 3 + b * 7) % 4 < 2; bar_(s, x + 4 + a * 10, y - h + 4 + b * 11, x + 10 + a * 10, y - h + 12 + b * 11, q('f8f4e8')); bar_(s, x + 5 + a * 10, y - h + 5 + b * 11, x + 9 + a * 10, y - h + 11 + b * 11, 'ffe0a0' if on else q('5a7a8a'), 1, not on)
        if doors: dx = x + 6 + (i % 3) * 9; bar_(s, dx - 1.4, y - 20, dx + 9.4, y, q('fbf8ee')); s.fill(ell(s, dx + 4, y - 19, 5.4, 4) & (s.Y < y - 18.6), np.array(q('fbf8ee'))); s.fill(ell(s, dx + 4, y - 19, 4, 2.8) & (s.Y < y - 18.6), hexc('ffe8a8') if lit_ else np.array(q('a8d0dc'))); bar_(s, dx, y - 18, dx + 8, y, q(DOORS[i % 8])); s.fill(s.disc(dx + 6.4, y - 8, .8), hexc('ffe070'))
        x += w; i += 1
def cobble(s, y, seed=1, c0='d8c8a4', c1='b8a47c', d='a08c6c'):
    m = s.Y > y; s.fill(m, s.vgrad([(y, hexc(c0)), (H, hexc(c1))])); s.fill(m & (s.noise(7, 2, 2, seed=seed) > .6), hexc(d), .55); bar_(s, 0, y, W, y + 1.4, 'ece0c4' if hexc(c0).sum() > 1.6 else tuple(hexc(c0) * 1.2))
def drops32(s, P, c='f4922c', k=1.0): [s.fill(s.disc(x, y, r * k), hexc(c), lit=False) for x, y, r in P]
def library(s, x, y, w=150, h=58, night=False, seed=1):
    """도서관 앞면: 기둥 6개와 계단"""
    c = 'ece4d0' if not night else '8c84a0'; q = lambda f: tuple(np.clip(hexc(c) * f, 0, 1)); s.fill(ell(s, x, y - h + 2, w * .3, 15) & (s.Y < y - h + 3), hexc('8cbca0' if not night else '4c6480')); poly_(s, [(x - w / 2 - 4, y - h + 12), (x + w / 2 + 4, y - h + 12), (x, y - h - 6)], q(1.02)); poly_(s, [(x - w / 2 + 8, y - h + 10), (x + w / 2 - 8, y - h + 10), (x, y - h - 2)], q(.9)); bar_(s, x - w / 2 - 4, y - h + 12, x + w / 2 + 4, y - h + 17, q(1.0)); bar_(s, x - w / 2, y - h + 17, x + w / 2, y, q(.72)); [bar_(s, x - w / 2 + 4 + i * (w - 16) / 5, y - h + 17, x - w / 2 + 12 + i * (w - 16) / 5, y - 6, q(1.06)) for i in range(6)]
    bar_(s, x - 8, y - 28, x + 8, y - 5, '7a5236'); bar_(s, x - 6, y - 26, x + 6, y - 5, 'ffdf9c', 1, False); [bar_(s, x - w / 2 - 4 - i * 4, y - 6 + i * 3, x + w / 2 + 4 + i * 4, y - 3 + i * 3, q(1.08 - i * .06)) for i in range(3)]
def blanketp(s, x, y, k, c, i=0): june(s, x, y, k, i); poly_(s, [(x - 1.5 * k, y - 7.1 * k), (x + 1.5 * k, y - 7.1 * k), (x + 2.5 * k, y - 2 * k), (x - 2.5 * k, y - 2 * k)], c); line_(s, [(x, y - 7 * k), (x + .2 * k, y - 2.2 * k)], 1, tuple(hexc(c) * .76)); [bar_(s, x - 2.3 * k, y - (3.4 + j * 1.4) * k, x + 2.3 * k, y - (3.1 + j * 1.4) * k, 'ffffff', .4) for j in range(2)]
def forsyth(s, x, y, w=60, h=22, seed=1, snowy=True, night=False):
    """개나리 덤불. 위에 눈이 얇게 얹혔다"""
    r = rnd(seed); c = ('f4c820', 'fce040', 'e8b018') if not night else ('a89040', 'c4a84c', '8c7434')
    for i in range(int(w / 3)): a = r.uniform(-.5, .5); X = x + a * w; L = h * r.uniform(.6, 1.1) * (1 - abs(a) * .8); T = X + a * w * .5 + r.uniform(-3, 3); P = [(X, y), (X + (T - X) * .5, y - L), (T + a * 14, y - L * .74)]; s.fill(s.line(cv(P, 10), 1), hexc('8a7450')); [s.fill(s.rect(px + r.uniform(-1.4, 1.4), py + r.uniform(-1, 1), px + 2.2, py + 1.8), hexc(c[int(r.integers(3))])) for px, py in cv(P, 12)[2:]]; snowy and r.random() < .6 and s.fill(ell(s, X + (T - X) * .6, y - L * .93, 3.6, 1.1), hexc('ffffff' if not night else 'b8c8e8'))
def wtower(s, x, w=15, top=-4, base=60, night=False):
    bar_(s, x - w / 2, top, x + w / 2, base, 'ffffff' if not night else 'dce6ff', 1, not night); bar_(s, x + w * .18, top, x + w / 2, base, 'd8e2ee' if not night else 'a8b8e0', 1, not night); [bar_(s, x - w / 2, y, x + w / 2, y + 1, 'c8d4e4' if not night else '94a8d8', .8, not night) for y in range(int(top) + 6, int(base), 9)]; s.fill(ell(s, x, base, w * 1.3, 2.6), hexc('e8e4d4' if not night else '8c9cc4')); night and s.lamps.append((x, 30, 70, hexc('dce8ff'), .5))
def crowd32(s, y, k, x0, x1, step, seed=1, cols=('4c5c7c', 'c8604c', '5c7c64', 'e0b050', '7c5c84', '3c4454', 'a8b4c4')):
    r = rnd(seed); [fig(s, x + r.uniform(-2, 2), y + r.uniform(-1, 1), k * r.uniform(.92, 1.06), hair=('2a2622', '5a4030', '8a8a90', '1c1a20')[int(r.integers(4))], coat=cols[int(r.integers(len(cols)))], legs=('2a2a34', '4a4a5c', '5c5048')[int(r.integers(3))]) for x in np.arange(x0, x1, step)]
MORN = (('78b8e0', 'd8f0f4', 'ffffff', '6cc4d8'), ('8cb4e4', 'ffe4c0', 'fff4d0', 'ffffff'), ('a4b4dc', 'ffd4b0', 'fff0c0', '5c94e0'), ('1c2c54', '4c6ca4', 'ffe08c', 'e06848'), ('24204c', '6c4c8c', 'ffd070', 'e0b060'), ('181c44', '3c5c9c', 'ffc868', 'ffffff'), ('5c5494', 'f0a080', 'ffe0a0', 'f0c850'))      # 서울이 아침 8시일 때의 일곱 도시
# ================================================================ 100층의 아침
@scene
def end_clock():
    """여덟째 창: 멎은 시계탑의 문자판에서 초침이 떤다"""
    C30.CITY = MORN; s = Scene('ng', 32001); s.fill(ONE(), hexc('c08c5c')); s.fill(ONE() & (s.Y.astype(int) % 13 == 0), hexc('a06c40'), .6); [cwin(s, 6 + i * 44, 12, 36, 42, i, True, True, False, '9c6c40') for i in range(3)]; [cwin(s, 276 + i * 44, 12, 36, 42, i + 3, True, True, False, '9c6c40') for i in range(3)]
    bar_(s, 146, 0, 264, 72, '8a5834'); m = s.rect(152, 4, 258, 66); s.fill(m, s.vgrad([(4, hexc('8cc8e4')), (44, hexc('fce4a4')), (66, hexc('e8cc90'))]), lit=False)
    brickm(s, s.rect(168, 14, 242, 66), BRK, 32002); bar_(s, 164, 8, 246, 13, 'e8d8b8'); poly_(s, [(166, 8), (244, 8), (226, 4), (184, 4)], '4c5c68'); dial32(s, 205, 38, 23, 16, 12, .16); [line_(s, [(205, 38), (205 + 18 * np.sin(a), 38 - 18 * np.cos(a))], 1, 'd83c38', .35, False) for a in (.04, .28)]; [gull(s, x, y, .8) for x, y in ((160, 22), (250, 30))]; [bar_(s, *b, 'a87444') for b in ((152, 64, 258, 68), (152, 4, 155, 66), (255, 4, 258, 66))]; s.lamps += [(205, 40, 130, hexc('ffe8a8'), .7)]
    nfloor(s, 74, 32003, 'e4c890', 'b08c60'); desk30(s, 116, 78, 66, 22, '8c5630'); bar_(s, 92, 66, 140, 79, 'fffaf0', 1, False); [bar_(s, 94, 68 + i * 2.2, 140, 68.8 + i * 2.2, 'd8c8a4', 1, False) for i in range(5)]; bar_(s, 88, 64, 95, 80, 'fff4e0', 1, False); [bar_(s, 88, 65 + i * 2, 95, 66.4 + i * 2, T31[i], 1, False) for i in range(7)]
    ash(s, 262, 101, 7.6); s.fill(s.disc(246, 66, 4), hexc('f0c860')); s.fill(s.disc(246, 66, 2.8), hexc('fffaf0')); hsu(s, 34, 101, 7.0); s.fill(s.disc(44, 41, 2.6), hexc('e6c6ac')); line_(s, [(44, 58), (47, 48), (44, 42)], 3, '34466c'); tae(s, 164, 101, 7.4); han(s, 306, 101, 7.8); yua(s, 358, 101, 6.6); poly_(s, [(372, 90), (386, 84), (386, 100), (372, 96)], 'e04c3c'); return s
@scene
def end_plan():
    """벽에 편 멎은 섬의 지도. 강, 거리 여섯, 노란 선"""
    s = Scene('ng', 32011); nwall(s, 74, 32012, 13); s.fill(s.Y < 74, hexc('b8845c'), .30); nfloor(s, 74, 32013, 'dcc08c', 'a8845c'); bar_(s, 106, 2, 304, 70, '8a5834'); bar_(s, 110, 5, 300, 67, 'f8ecc8', 1, False); r = rnd(32014)
    [bar_(s, x, y, x + r.uniform(8, 16), y + r.uniform(4, 8), ('ecd4a4', 'e8c898', 'f0dcb4')[int(r.integers(3))], 1, False) for x in range(114, 290, 17) for y in range(8, 62, 11)]; s.fill((np.abs(s.Y - (42 + 4 * np.sin(s.X / 26))) < 3.6) & s.rect(110, 5, 300, 67), hexc('7cbccc'), lit=False); [line_(s, P, 2, 'fffaf0', 1, False) for P in ([(110, 24), (300, 30)], [(160, 5), (176, 67)], [(236, 5), (228, 67)], [(110, 58), (300, 56)])]
    P = [(148, 14), (214, 9), (266, 18), (276, 40), (250, 60), (188, 62), (142, 52), (134, 30), (148, 14)]; [yline(s, *P[i], *P[i + 1], 2, (), 0) for i in range(8)]; [(s.fill(s.disc(x, y, 3), hexc('e04434'), lit=False), s.fill(s.disc(x - .8, y - .8, 1), hexc('ffffff'), lit=False)) for x, y in ((158, 26), (196, 18), (238, 24), (254, 48), (206, 52), (166, 50))]; ktext(s, '7분', 278, 8, .9, 'c83c30')
    line_(s, [(112, 76), (128, 48)], 2, 'd8b078'); s.lamps += [(205, 40, 170, hexc('ffe4b0'), .6)]; yunsg(s, 92, 101, 7.6); som(s, 48, 101, 7.0); poly_(s, [(56, 62), (68, 60), (70, 78), (58, 80)], 'a87444'); poly_(s, [(58, 64), (67, 62.4), (68.6, 76), (60, 78)], 'fffaf0'); s.fill(s.disc(65, 74, 1.8), hexc('d83c38')); tae(s, 320, 101, 7.4); han(s, 352, 101, 7.8); ash(s, 388, 101, 7.2); hsu(s, 16, 101, 6.8); return s
# ================================================================ 멎은 더블린
@scene
def end_dub():
    """멎은 오후 4시의 거리: 못처럼 박힌 갈매기, 뛰다 만 사람들. 등을 든 사람들이 안아 옮긴다"""
    s = Scene('dj', 32021); s.t = dict(s.t, glow=(150, 40, 'fff0b8', .25)); s.sky(horizon=60, clouds=False); [s.fill(ell(s, x, y, w, 4), hexc('ffffff'), .95, lit=False) for x, y, w in ((60, 12, 22), (76, 9, 14), (200, 8, 26), (222, 12, 16))]; dhouses(s, 72, 40, 0, 300, 34); crabtower(s, 352, 74, .92); dhouses(s, 74, 26, 388, 430, 34, 2); cobble(s, 72, 32022); [gull(s, x, y, k) for x, y, k in ((40, 22, 1.1), (140, 18, 1.0), (180, 26, .9), (262, 16, 1.1), (306, 24, 1.0))]
    yline(s, 0, 80, W, 77, 3, (.12, .44, .76), 3); [june(s, x, y, 5.4, i, d, True, i % 3 == 0, i % 2 == 0) for i, (x, y, d) in enumerate(((236, 92, -1), (262, 95, -1), (290, 91, -1), (318, 95, -1)))]; drops32(s, [(300, 80, 1.6), (306, 76, 1.2), (311, 83, 1.4), (296, 73, 1.0), (318, 78, 1.1)])
    vols = (('3c74b8', 20), ('e07a34', 78), ('c8a04c', 112)); [(fig(s, x, 99, 6.6, hair=('2a2622', '6a4a34', '1c1a20')[i], coat=c, legs='3a3a48'), lantern28(s, x + 13, 76, 1.2)) for i, (c, x) in enumerate(vols)]; poly_(s, [(40, 58), (60, 57), (62, 68), (40, 68)], 'a8c8e4'); s.fill(s.disc(35, 62, 5.6), hexc('f0ccb0')); s.fill(s.disc(34, 61, 5.8) & (s.X < 34), hexc('a4603c')); poly_(s, [(60, 59), (76, 62), (76, 68), (60, 68)], '7a6c60'); [bar_(s, x, 67, x + 6, 70, 'e6c6ac') for x in (28, 66)]
    tae(s, 148, 101, 7.4); han(s, 178, 101, 7.8); lantern28(s, 162, 78, 1.2); poly_(s, [(206, 96), (220, 96), (218, 101), (208, 101)], 'c89050'); sidesun(s, .5); return s
@scene
def end_phone():
    """사서실: 매달린 채 멎은 하늘색 전화기의 수화기"""
    s = libroom(32031, 72, '9a7450', '7a5636', 'xl', .82); shelf(s, 6, 100, 8, 66, 5, 32032); bar_(s, 128, 8, 214, 54, 'e8dcc0'); s.fill(s.rect(132, 12, 210, 50), s.vgrad([(12, hexc('8cc8e4')), (50, hexc('fce0a0'))]), lit=False); bar_(s, 170, 8, 173, 54, 'e8dcc0'); bar_(s, 128, 29, 214, 32, 'e8dcc0'); gull(s, 150, 22, 1.0); [s.fill(ell(s, x, y, 9, 2.4), hexc('ffffff'), .9, lit=False) for x, y in ((190, 20), (198, 23))]; poly_(s, [(132, 54), (212, 54), (270, H), (150, H)], 'ffe0a0', .28, False)
    dial32(s, 372, 24, 13, 16, 12, .16); table(s, 196, 340, 70, 30, '9c6438', 3); bar_(s, 224, 74, 330, 90, '8a5430'); [bar_(s, 262 + i * 34, 80, 270 + i * 34, 82, 'd8a850') for i in (0, 1)]
    poly_(s, [(238, 70), (274, 70), (268, 57), (244, 57)], '7cc4e8'); bar_(s, 246, 53, 250, 58, '5ca4cc'); bar_(s, 262, 53, 266, 58, '5ca4cc'); s.fill(s.disc(256, 63, 5), hexc('f4fafc')); s.fill(s.disc(256, 63, 2), hexc('5ca4cc')); [s.fill(s.disc(256 + 3.6 * np.cos(a), 63 + 3.6 * np.sin(a), .7), hexc('3c6c8c')) for a in np.arange(9) * .66]
    t = np.linspace(0, 1, 40); P = [(236 - 26 * a + 2.4 * np.sin(a * 44), 66 + 16 * a + 9 * np.sin(np.pi * a)) for a in t]; s.fill(s.line(P, 1), hexc('5ca4cc'), lit=False); poly_(s, [(202, 78), (207, 76), (213, 92), (208, 94)], '7cc4e8'); s.fill(s.disc(204, 78, 4) | s.disc(211, 92, 4), hexc('7cc4e8')); [bar_(s, 300 + i, 66 - i * 2, 322 + i, 68 - i * 2, c) for i, c in enumerate(('c85a4a', '4c7ca4', 'e8d8b0'))]
    ash(s, 182, 101, 8.6); tae(s, 112, 101, 8.0); s.lamps += [(190, 40, 150, hexc('ffe4a8'), .6)]; return s
def lectern(s, x, y, k=1.0, left=6, right=2):
    """독서대와 펴 놓은 책. left·right는 쪽의 두께"""
    bar_(s, x - 2 * k, y - 26 * k, x + 2 * k, y, '7a5030'); poly_(s, [(x - 11 * k, y), (x + 11 * k, y), (x + 4 * k, y - 4 * k), (x - 4 * k, y - 4 * k)], '8c5c38'); poly_(s, [(x - 22 * k, y - 26 * k), (x + 22 * k, y - 26 * k), (x + 19 * k, y - 38 * k), (x - 19 * k, y - 38 * k)], 'a06c40'); [poly_(s, [(x + d * .4 * k, y - 28 * k), (x + d * 20 * k, y - 28 * k - 0), (x + d * 18 * k, y - (38 + 0) * k), (x + d * .4 * k, y - 38 * k)], 'fffaf0', 1, False) for d in (-1, 1)]
    [bar_(s, x - 20 * k, y - (28 - i * .9) * k, x - .4 * k, y - (27.4 - i * .9) * k, ('e8dcc0', 'cdbb98')[i % 2]) for i in range(left)]; [bar_(s, x + .4 * k, y - (28 - i * .9) * k, x + 20 * k, y - (27.4 - i * .9) * k, ('e8dcc0', 'cdbb98')[i % 2]) for i in range(right)]; [bar_(s, x + d * 9 * k - 7 * k, y - (36 - i * 2) * k, x + d * 9 * k + (6 - i % 2 * 3) * k, y - (35.3 - i * 2) * k, '8c8498', .8, False) for d in (-1, 1) for i in range(4)]; ribbon(s, [(x, y - 27 * k), (x + 1 * k, y - 18 * k), (x - 2 * k, y - 9 * k)], max(1, 2 * k))
@scene
def end_read():
    """목요일의 방: 독서대 앞에서 소리 내어 읽는 사람. 오른쪽이 얇다"""
    s = clubroom(32041, .78); glamp(s, 262, 72, 1.6, 140, 1.0); table(s, 236, 318, 72, 28, 'a86c40', 2); [s.fill(ell(s, 294, 70, 9, 2), hexc('ffffff'))]; [s.fill(s.disc(289 + i * 5, 68, 2), hexc('d8964a')) for i in range(3)]
    chair(s, 176, 100, 1.5, '8a5a38'); apron(s, 176, 92, 7.6, True, 1, None, '6a8a9a', False); line_(s, [(166, 30), (178, 25)], 2, 'e8b84c', 1, False); lectern(s, 212, 101, 1.12, 8, 2); line_(s, [(186, 58), (200, 66)], 3, '6a8a9a'); poly_(s, [(160, 72), (150, 74), (150, 92), (158, 92)], 'ffffff'); han(s, 118, 101, 8.4); s.lamps += [(205, 60, 120, hexc('ffd890'), .5)]; return s
@scene
def end_line():
    """시장 골목: 좌판을 밟은 채 멎은 몬스터 셋, 허공의 오렌지 물방울, 끝에서 끝까지 노란 선"""
    s = Scene('dj', 32051); s.sky(horizon=50, clouds=False); dhouses(s, 70, 46, 0, W, 34, 1, .96, False, False); cobble(s, 70, 32052)
    for i, (x, c) in enumerate(((20, 'e0503c'), (92, '4c9c78'), (164, 'f0a83c'))): [bar_(s, x + j * 8, 34, x + 8 + j * 8, 42, c if j % 2 == 0 else 'fbf4e0') for j in range(7)]; [s.fill(s.disc(x + 4 + j * 8, 42, 4) & (s.Y > 41), hexc(c if j % 2 == 0 else 'fbf4e0')) for j in range(7)]; [bar_(s, x + a, 42, x + a + 2, 74, '7a5a3c') for a in (2, 52)]; bar_(s, x, 62, x + 56, 74, 'a87848'); [s.fill(s.disc(x + 5 + j * 6, 61 - (j % 2), 3), hexc(('f08a2c', 'd84034', '8cb840')[i])) for j in range(9)]
    lcrab(s, 66, 64, 1.5, 'phone', 1); lcrab(s, 138, 66, 1.4, 'pot', 1); lcrab(s, 214, 78, 1.5, 'post', 1); r = rnd(32053); drops32(s, [(100 + r.uniform(-22, 40), 46 + r.uniform(-12, 14), r.uniform(.8, 1.8)) for _ in range(20)]); drops32(s, [(236 + r.uniform(-12, 26), 60 + r.uniform(-14, 12), r.uniform(.8, 1.6)) for _ in range(12)])
    [june(s, x, y, 5.6, i, 1, True, i == 1, True) for i, (x, y) in enumerate(((258, 84), (282, 82), (306, 86)))]; bar_(s, 246, 92, 252, 94.6, 'c84a4a'); yline(s, -4, 90, 414, 84, 4, (.1, .5, .8), 2); tae(s, 44, 101, 7.8); yunsg(s, 86, 101, 7.6); hsu(s, 372, 101, 7.4); s.fill(np.abs(np.hypot(s.X - 356, s.Y - 78) - 5) < 2.4, hexc(YL), lit=False); sidesun(s, .5); return s
def hapenny(s, x=205, y=84, w=150, h=16):
    """하얀 아치 다리"""
    a = lambda q, e: q - e * (1 - ((s.X - x) / w) ** 2); m = np.abs(s.X - x) < w; s.fill(m & (s.Y > a(y, h)) & (s.Y < a(y + 8, h)), hexc('d8ccb0')); [s.fill(m & (np.abs(s.Y - a(q, h)) < .9), hexc('ffffff')) for q in (y - 14, y - 8, y)]; s.fill(m & (s.Y > a(y - 14, h)) & (s.Y < a(y, h)) & (s.X.astype(int) % 7 == 0), hexc('ffffff'))
@scene
def end_bridge():
    """유리처럼 멎은 강 위의 하얀 다리. 파란 책의 아이 앞에 두 팔을 벌리고 선 사람"""
    s = Scene('dj', 32061); s.t = dict(s.t, glow=(40, 30, 'fff0b8', .3)); s.sky(horizon=56, clouds=False); dhouses(s, 62, 30, 0, W, 34, 3, 1.0, False, False, .34); s.fill(s.Y > 62, s.vgrad([(62, hexc('a8d8d4')), (H, hexc('4c98a4'))])); s.fill((s.Y > 62) & (s.noise(34, 1.6, 2, seed=32062) > .62), hexc('eafaf4'), .8); bar_(s, 0, 60, W, 63, 'c8b894'); [gull(s, x, y, k) for x, y, k in ((64, 14, 1.1), (110, 24, .9), (232, 10, 1.0), (196, 20, .8))]
    crabtower(s, 338, 92, 1.12, True); hapenny(s, 180, 92, 176, 14); child32(s, 172, 78, 5.8); lead(s, 206, 79, 7.2, True); han(s, 112, 82, 7.8); [s.fill(ell(s, 160 + i * 30, 97, 9, 1.4), hexc('ffffff'), .6, lit=False) for i in range(4)]; sidesun(s, .5); return s
@scene
def end_square():
    """도서관 앞 광장: 거리마다 사람이 섰다"""
    s = Scene('dj', 32071); s.t = dict(s.t, glow=(205, 20, 'fff0b8', .25)); s.sky(horizon=58, clouds=False); [s.fill(ell(s, x, y, w, 3.6), hexc('ffffff'), .95, lit=False) for x, y, w in ((50, 14, 20), (344, 10, 24))]; dhouses(s, 72, 34, -10, 120, 34, 0, 1, False, True, .1); dhouses(s, 72, 34, 292, 430, 34, 4, 1, False, True, .1); crabtower(s, 372, 72, .7); library(s, 205, 72, 150, 56); cobble(s, 73, 32072)
    [(line_(s, [(x + 9, 30), (x + 9, 96)], 1, '7a5a3c'), poly_(s, [(x + 9, 30), (x + 25, 32), (x + 24, 42), (x + 9, 41)], c, 1, False)) for x, c in ((22, T31[0]), (52, T31[2]), (84, T31[3]), (318, T31[4]), (348, T31[5]), (380, T31[6]))]; [fig(s, x, 97, 5.6, hair=h, coat=c, legs='3a3a48') for x, h, c in ((14, 'c8503c', 'f4f0e4'), (44, '1c1a20', '2c4c84'), (76, 'b8b0a0', '3a3438'), (328, '3a2a24', 'c8ac78'), (358, '2a1c18', '7c786c'), (390, 'c89a54', '5c6c88'))]
    yline(s, 104, 84, 306, 84, 3, (.0, 1.0), 2); tae(s, 184, 101, 7.8); han(s, 222, 101, 8.2); bar_(s, 196, 66, 201, 75, '24242c'); line_(s, [(200, 66), (201, 58)], 1, '24242c'); hsu(s, 142, 101, 7.0); yua(s, 268, 101, 6.6); sidesun(s, .4); return s
# ================================================================ 풀린 저녁과 도서관의 등불
@scene
def end_dusk():
    """1분 사이에 1월의 저녁이 된 거리. 옆으로 누운 시계탑, 일곱 도시의 담요"""
    s = Scene('dk', 32081); s.sky(horizon=62, cloud_y=(12, 34)); dhouses(s, 72, 40, 0, W, 34, 2, .55, True, True, .12); cobble(s, 72, 32082, '7c6c80', '4c4460', '5c5070'); poly_(s, [(0, 73), (170, 73), (120, H), (0, H)], 'f0a070', .22, False)
    brickm(s, s.poly([(226, 90), (320, 82), (324, 60), (228, 66)]), '8c5450', 32083); poly_(s, [(320, 84), (326, 56), (352, 72)], '3c4460'); [poly_(s, [(x, 91), (x + 4, 90), (x + 6, 63), (x + 2, 64)], 'c4a890') for x in (266, 312)]; dial32(s, 292, 73, 9, 16, 19); [line_(s, [(x, 90), (x - 10, 74), (x - 26, 84), (x - 30, 94)], 4, '8c8088') for x in (232, 214)]; r = rnd(32084); [bar_(s, x, y, x + r.uniform(3, 7), y + r.uniform(2, 4), ('a86458', '7c4c54')[int(r.integers(2))]) for x, y in zip(r.uniform(196, 380, 26), r.uniform(84, 100, 26))]
    [(blanketp(s, x, y, 6.2, T31[i], i), steam_(s, x + 6, y - 52, 3, .3)) for i, (x, y) in enumerate(((20, 96), (46, 100), (74, 95), (330, 99), (358, 95), (386, 100)))]; hsu(s, 104, 101, 7.2); [bar_(s, 96, 66 + i * 4, 122, 69.4 + i * 4, T31[(i + 2) % 7]) for i in range(4)]; tae(s, 150, 101, 7.6); han(s, 182, 101, 8.0)
    [(bar_(s, x, 34, x + 1.6, 78, '2c2438'), s.glowfill(s.disc(x + .8, 33, 3), hexc('ffe0a0'), 1.0), s.lamps.append((x, 40, 80, hexc('ffd488'), .8))) for x in (128, 210, 372)]; return s
@scene
def end_twopages():
    """나란한 두 장: 반듯한 글씨와 둥근 글씨. 맨 아래에 비워 둔 한 줄씩"""
    s = Scene('nb', 32091); s.fill(ONE(), hexc('7a4a2c')); s.fill(ONE() & (s.noise(70, 3, 3, seed=5) > .55), hexc('66402a'), .8); s.lamps += [(205, 30, 230, hexc('ffdc98'), 1.0), (60, 20, 90, hexc('ffd488'), .4), (346, 80, 70, hexc('ffd8a0'), .6)]; bar_(s, 66, 3, 344, 99, 'd8c49c'); poly_(s, [(70, 2), (203, 6), (203, 98), (70, 94)], 'fffaf0', 1, False); poly_(s, [(207, 6), (340, 2), (340, 94), (207, 98)], 'fffaf0', 1, False); bar_(s, 203, 6, 207, 98, 'cbb48c', 1, False)
    ktext(s, '강선묵', 80, 7, 1.0, '2c4c8c'); ktext(s, '윤소정', 217, 7, 1.0, 'b0486c'); [typeset(s, x0 + (j % 2) * 3, 25 + j * 9, x0 + w * 1.5, 29 + j * 9, 32092 + j * 2 + q, 8, .95, c, cw=5) for q, x0 in enumerate((82, 219)) for j, (w, c) in enumerate((((72, '3c5c9c'), (60, 'b8703c'), (76, '1c1c24'), (66, '3c7c54'), (50, '5c5470')), ((66, 'b8405c'), (76, '2c6c80'), (58, '1c1c24'), (72, 'c86434'), (62, '3c5c9c')))[q])]
    [(line_(s, [(x, 88), (x + 104, 88)], 1, 'a89878', 1, False), line_(s, [(x - 8, 84), (x - 2, 84), (x - 4, 82)], 1, '8c8498', 1, False), line_(s, [(x - 2, 84), (x - 4, 86)], 1, '8c8498', 1, False)) for x in (90, 226)]
    poly_(s, [(W, 104), (W, 70), (378, 64), (358, 74), (360, 104)], '2c3f66'); poly_(s, [(362, 72), (340, 74), (330, 82), (338, 92), (360, 92)], 'e6c6ac'); [line_(s, [(342, 78 + i * 5), (326 + i, 82 + i * 4)], 4, 'dcb89c') for i in range(3)]; line_(s, [(326, 86), (352, 60)], 3, 'e8b84c', 1, False); line_(s, [(324, 88), (327, 85)], 2, '2c2430', 1, False); [line_(s, [(20 + i * 9, 80 + i * 4), (26 + i * 9, 78 + i * 5)], 2, 'e8b84c') for i in range(3)]; s.t = dict(s.t, amb=.62); return s
@scene
def end_lastread():
    """한 장 남은 책. 새끼손가락에 감긴 붉은 올, 책등에서 흔들리는 책갈피"""
    s = Scene('nb', 32101); s.fill(ONE(), hexc('6e4028')); s.fill(ONE() & (s.noise(60, 3, 3, seed=8) > .56), hexc('5a3420'), .8); s.lamps += [(205, 24, 220, hexc('ffd890'), 1.05), (70, 72, 90, hexc('ffd8a0'), .5), (330, 66, 90, hexc('ffd8a0'), .5)]
    [poly_(s, [(84 - i * .6, 14 + i * 2.0), (203, 16 + i * 2.0), (203, 78 + i * 2.0), (84 - i * .6, 76 + i * 2.0)], ('fff6e4', 'dccaa4')[i % 2], 1, False) for i in range(10, -1, -1)]; [poly_(s, [(207, 16 + i * 2), (326, 14 + i * 2), (326, 76 + i * 2), (207, 78 + i * 2)], ('fff6e4', 'dccaa4')[i % 2], 1, False) for i in range(1, -1, -1)]; bar_(s, 203, 16, 207, 80, 'c0a478', 1, False)
    typeset(s, 94, 22, 192, 70, 32102, 7, .85, '5c5068', cw=5); typeset(s, 216, 22, 310, 60, 32103, 7, .85, '5c5068', cw=5); line_(s, [(218, 68), (310, 68)], 1, 'a89878', 1, False); P = [(205, 78), (209, 88), (200, 96), (206, 106)]; ribbon(s, P, 4)
    poly_(s, [(-4, 104), (-4, 62), (30, 56), (58, 66), (60, 82), (40, 104)], '6a8a9a'); poly_(s, [(54, 66), (80, 60), (96, 64), (98, 74), (80, 82), (56, 84)], 'f0d4bc'); [line_(s, [(84, 64 + i * 5), (106 - i * 2, 63 + i * 5)], 4, 'e4c4a8') for i in range(3)]; line_(s, [(98, 62), (122, 42)], 3, 'e8b84c', 1, False); line_(s, [(122, 42), (125, 39)], 3, 'e88c8c', 1, False)
    poly_(s, [(W + 4, 104), (W + 4, 54), (376, 48), (344, 58), (342, 76), (366, 104)], '23242e'); poly_(s, [(348, 58), (322, 54), (306, 60), (304, 70), (322, 80), (348, 78)], 'f0dccb'); [line_(s, [(320, 58 + i * 5.4), (298 + i * 3, 61 + i * 5)], 5, 'e8d0bc') for i in range(4)]; line_(s, [(306, 74), (311, 79)], 3, 'e0303c', 1, False); s.fill(s.line(cv([(308, 78), (280, 92), (236, 84), (207, 84)], 24), 1), hexc('e0303c'), lit=False); s.t = dict(s.t, amb=.60); return s
@scene
def end_club():
    """목요일 저녁 7시: 의자가 모자란 독서회. 빈 의자 하나에는 앞치마와 찻잔 2개"""
    s = clubroom(32111, .82); bar_(s, 232, 8, 310, 36, 'fbf4e0'); ktext(s, '오늘 함', 242, 11, 1.0, 'c83c30'); bar_(s, 240, 32, 296, 33, 'a8987c'); s.lamps += [(205, 50, 210, hexc('ffd890'), .5)]
    mesha(s, 78, 88, 6.0); goc(s, 108, 88, 6.2); ver(s, 138, 88, 6.0); ash(s, 206, 86, 6.6); eri(s, 270, 88, 6.0, None); kata(s, 300, 88, 6.0); yua(s, 330, 88, 5.8); hsu(s, 358, 88, 6.2)
    table(s, 60, 372, 72, 28, 'a86c40', 4); bigbook(s, 206, 73, 40, 7, 32112); [(s.fill(ell(s, x, 71, 9, 2), hexc('ffffff')), [s.fill(s.disc(x - 5 + i * 5, 69, 2), hexc('d8964a')) for i in range(3)]) for x in (110, 300)]; [tcup(s, x, 73, .9) for x in (80, 146, 256, 330, 356)]; glamp(s, 168, 73, 1.1, 80, .6); glamp(s, 238, 73, 1.1, 80, .6)
    chair(s, 34, 100, 1.35, '8a5a38'); poly_(s, [(26, 68), (42, 68), (43, 86), (25, 86)], 'ffffff'); [bar_(s, 27 + i * 3, 83, 28.4 + i * 3, 84, 'e0705c') for i in range(5)]; tcup(s, 30, 88, .8); tcup(s, 40, 88, .8, 'a8d0e8'); sitg(s, 168, 102, 5.4, TAE, 1); sitg(s, 248, 102, 5.8, HAN, -1); return s
@scene
def end_title():
    """등을 이쪽으로 돌린 책. 일곱 땀과 비어 있는 제목 칸, 새 펜"""
    s = Scene('nb', 32121); nwall(s, 62, 32122, 15); s.fill(s.Y < 62, hexc('6a4028'), .35); bar_(s, 0, 62, W, H, 'a06438'); s.fill((s.Y > 62) & (s.noise(70, 3, 3, seed=9) > .56), hexc('8a5430'), .8); bar_(s, 0, 62, W, 64, 'c88c50'); s.lamps += [(205, 40, 200, hexc('ffdc98'), 1.0)]; glamp(s, 340, 82, 2.4, 160, .9); s.lamps.append((30, 82, 70, hexc('ffd8a0'), .6))
    s.fill(ell(s, 190, 88, 110, 6), hexc('5a3420'), .5); poly_(s, [(98, 26), (268, 26), (284, 18), (114, 18)], 'fff6e4', 1, False); [line_(s, [(114 - i * 3, 18 + i * 1.6), (284 - i * 3, 18 + i * 1.6)], 1, 'dccaa4', 1, False) for i in range(5)]; bar_(s, 98, 26, 268, 86, '2c3c74', 1, True); bar_(s, 98, 26, 268, 30, '4c60a0'); bar_(s, 98, 82, 268, 86, '1c284c'); poly_(s, [(268, 26), (284, 18), (284, 78), (268, 86)], '1c284c')
    [(bar_(s, x, 26, x + 4, 86, T31[i], 1, False), bar_(s, x + 4, 26, x + 5, 86, '141c38', .6)) for i, x in enumerate((106, 116, 126, 236, 246, 256, 136))]; bar_(s, 150, 38, 228, 74, 'c89a48'); bar_(s, 152, 40, 226, 72, 'fffaf0', 1, False); line_(s, [(160, 62), (204, 62)], 1, 'cdbb98', 1, False)
    poly_(s, [(24, 86), (76, 78), (78, 82), (26, 90)], '24242c'); poly_(s, [(76, 78), (90, 78), (78, 82)], 'e8c050', 1, False); bar_(s, 52, 80, 56, 86, 'e8c050'); poly_(s, [(-4, 104), (-4, 70), (8, 72), (20, 82), (14, 104)], '24242c'); poly_(s, [(8, 74), (22, 76), (34, 84), (26, 92), (12, 92)], 'ecd0ba'); [s.fill(s.disc(30 + i * 1.5, 82 + i * 4, 2.4), hexc('3c3840')) for i in range(3)]; s.t = dict(s.t, amb=.66); return s
@scene
def end_hall():
    """지하의 복도: 접이식 의자의 회수인. 무릎 위에 과자 2개"""
    s = Scene('nb', 32131); nwall(s, 74, 32132, 15); s.fill(s.Y < 74, hexc('6a4028'), .28); nfloor(s, 74, 32133, 'c8a878', '8c7054'); poly_(s, [(18, 76), (18, 14), (84, 14), (84, 76)], '6e4526'); bar_(s, 24, 20, 78, 76, 'ffdc98', 1, False); bar_(s, 25, 22, 77, 41, 'fbf4e0', 1, False); ktext(s, '오늘 함', 27, 23, .92, 'c83c30'); s.lamps += [(52, 56, 130, hexc('ffd890'), .9)]; [s.fill(ell(s, x, 60, 4, 10) | s.disc(x, 48, 3.4), hexc('8a5834'), .9, lit=False) for x in (38, 48, 62)]
    lamp30(s, 214, 30, 1.4, 150, 1.0); [line_(s, P, 3, '5a6478') for P in ([(186, 74), (216, 98)], [(216, 74), (186, 98)])]; bar_(s, 182, 72, 222, 76, '7a869c'); collector(s, 202, 90, 1.12, True, .0); [s.fill(s.disc(x, 68, 3.6), hexc('d8964a')) for x in (206, 215)]; [s.fill(s.disc(x - 1, 67, 1), hexc('f0c080')) for x in (206, 215)]
    han(s, 292, 101, 9.0); [s.fill(ell(s, 270, 58 - i * 2.4, 13, 2.6), hexc('ffffff' if i % 2 == 0 else 'd8e0ec')) for i in range(6)]; line_(s, [(284, 52), (274, 60)], 3, '2c2d38'); s.fill(s.disc(272, 61, 2.6), hexc('f0dccb')); bar_(s, 340, 30, 394, 74, '6e4526'); bar_(s, 346, 42, 388, 52, '0c0a10'); bar_(s, 346, 36, 388, 40, GLD); ktext(s, '반납', 352, 56, .7, 'f2bc54'); return s
@scene
def end_two():
    """책 2권을 앞에 놓고 나란히 앉은 두 사람. 두께가 정반대다"""
    s = clubroom(32141, .66); s.lamps += [(205, 56, 160, hexc('ffd890'), .9)]; glamp(s, 205, 73, 1.7, 120, .9); fig(s, 160, 94, 9.2, **TAE); fig(s, 252, 94, 9.7, **HAN); table(s, 96, 316, 74, 27, 'a86c40', 3)
    [bar_(s, 138 - i * .3, 72 - i * 1.4, 182 + i * .3, 73.2 - i * 1.4, ('fff6e4', 'dccaa4')[i % 2], 1, False) for i in range(8)]; bar_(s, 136, 60, 184, 62.4, '2c3c74'); bar_(s, 150, 60, 170, 62.4, 'fffaf0', 1, False); bar_(s, 136, 72.6, 184, 74.6, '2c3c74'); [bar_(s, 136, 61 + i * 1.7, 139, 62.2 + i * 1.7, T31[i], 1, False) for i in range(7)]; poly_(s, [(232, 74), (272, 74), (268, 70), (236, 70)], 'ffffff', 1, False); line_(s, [(252, 70), (252, 74)], 1, 'c8d0e0', 1, False)
    [(line_(s, [(x - d * 14, 54), (x - d * 4, 62), (x + d * 6, 68)], 4, c), s.fill(s.disc(x + d * 7, 68, 3), hexc(k))) for x, d, c, k in ((162, 1, '2c3f66', 'e6c6ac'), (250, 1, '23242e', 'f0dccb'))]; line_(s, [(168, 67), (175, 54)], 2, 'e8b84c', 1, False); line_(s, [(256, 67), (263, 54)], 2, 'd85040', 1, False); [chair(s, x, 100, 1.2, '6a4028') for x in (52, 356)]; return s
# ================================================================ 서울의 봄
def spring(theme, seed, wins=0, night=False, tx=205, y=60, fs=True):
    """강 한가운데의 흰 탑, 눈이 얹힌 개나리"""
    s = Scene(theme, seed); s.sky(horizon=y, cloud_y=(12, 34)); s.skyline(y, y - 20, seed + 1, .5, 'b1', .08, wins); wtower(s, tx, 17, -4, y + 9, night); hexs = ('8cc8e0', '4c8cb4') if theme == 'sb' else (('f4b88c', '5c78a8') if theme == 'se' else ('3c5490', '1c2c5c')); m = s.Y > y; tw = s.rect(tx - 9, 0, tx + 9, y + 9); s.fill(m & ~tw, s.vgrad([(y, hexc(hexs[0])), (92, hexc(hexs[1]))])); s.fill(m & ~tw & (s.noise(34, 1.5, 2, seed=seed + 2) > .63), hexc('ffffff' if not night else '94b0e4'), .7); s.fill(ell(s, tx, y + 10, 24, 3), hexc('e8e4d0' if not night else '7c8cb8')); return s
def bank(s, y=86, seed=1, c0='a8cc70', c1='74a048', snowy=True):
    m = s.Y > y + 1.6 * np.sin(s.X / 40); s.fill(m, s.vgrad([(y, hexc(c0)), (H, hexc(c1))])); s.fill(m & (s.noise(5, 2, 2, seed=seed) > .62), hexc(c1), .6); snowy and s.fill(m & (s.noise(30, 4, 3, seed=seed + 1) > .60), hexc('ffffff'), .85)
@scene
def end_spring():
    """3월의 한강: 노란 데에 하얀 것이 얹혔다. 녹는 하얀 것"""
    s = spring('sb', 32201); [S6.boat(s, x, y, .8, d, lamps=False, people=2, seed=i) for i, (x, y, d) in enumerate(((118, 74, 1), (300, 71, -1)))]; bank(s, 86, 32202); [forsyth(s, x, y, w, h, 32203 + i) for i, (x, y, w, h) in enumerate(((40, 100, 84, 32), (128, 102, 60, 20), (286, 102, 64, 22), (372, 100, 86, 34)))]; [gull(s, x, y, k) for x, y, k in ((90, 22, 1.0), (262, 30, .9), (330, 18, 1.1))]; tae(s, 186, 100, 4.4); han(s, 224, 100, 4.6); return s
@scene
def end_spring_dusk():
    s = spring('se', 32211, 50); [S6.boat(s, x, y, .8, d, lamps=True, people=2, seed=i) for i, (x, y, d) in enumerate(((118, 74, 1), (300, 71, -1)))]; bank(s, 86, 32212, 'a89868', '5c6c4c'); [forsyth(s, x, y, w, h, 32213 + i) for i, (x, y, w, h) in enumerate(((40, 100, 84, 32), (128, 102, 60, 20), (286, 102, 64, 22), (372, 100, 86, 34)))]; [gull(s, x, y, k) for x, y, k in ((90, 22, 1.0), (330, 18, 1.1))]; return s
@scene
def end_spring_night():
    s = spring('sn', 32221, 150, True); [S6.boat(s, x, y, .8, d, lamps=True, people=0, seed=i) for i, (x, y, d) in enumerate(((118, 74, 1), (300, 71, -1)))]; bank(s, 86, 32222, '3c5468', '243850'); [forsyth(s, x, y, w, h, 32223 + i, True, True) for i, (x, y, w, h) in enumerate(((40, 100, 84, 32), (128, 102, 60, 20), (286, 102, 64, 22), (372, 100, 86, 34)))]; [(bar_(s, x, 62, x + 1.6, 92, '1c2440'), s.glowfill(s.disc(x + .8, 61, 2.6), hexc('ffe4a8'), 1.0), s.lamps.append((x, 70, 70, hexc('ffd890'), .9))) for x in (84, 250, 338)]; return s
@scene
def end_sunday():
    """일요일의 편의점 앞: 컵라면 2개와 라면 뚜껑. 벤치에서 모자를 덮고 자는 사람"""
    s = spring('sb', 32231, 0, False, 128, 52); bank(s, 74, 32232); bar_(s, 0, 88, W, H, 'd8d0c0'); [line_(s, [(x, 88), (x - 12, H)], 1, 'b8b0a0', .7) for x in range(10, 430, 26)]; forsyth(s, 300, 90, 70, 26, 32233); forsyth(s, 386, 92, 60, 30, 32234)
    bar_(s, 0, 8, 74, 90, 'f4f4ee'); bar_(s, 0, 14, 74, 30, '3c8c5c'); ktext(s, '편의점', 8, 13, .92, 'ffffff', .2); bar_(s, 6, 36, 68, 86, 'a8d4e4'); bar_(s, 36, 36, 38, 86, 'f4f4ee'); [bar_(s, 10 + i * 7, 60 + j * 9, 15 + i * 7, 67 + j * 9, ('e8604c', 'f0c040', '5ca0d0', '6cb068')[(i + j) % 4]) for i in range(8) if i != 3 for j in range(3)]
    bar_(s, 184, 22, 186, 76, 'e8e8e8'); s.fill(ell(s, 185, 24, 46, 16) & (s.Y < 25), hexc('e8604c')); [s.fill(ell(s, 185, 24, 46 * q, 16) & (s.Y < 25) & ~ell(s, 185, 24, 46 * q - 9, 16), hexc('fbf4e8')) for q in (1.0, .56)]; fig(s, 146, 100, 7.6, **TAE); fig(s, 226, 100, 8.0, **HAN); s.fill(ell(s, 186, 78, 34, 5), hexc('ffffff')); bar_(s, 183, 80, 189, 98, 'd8d8d8'); s.fill(ell(s, 186, 99, 16, 2.4), hexc('d0d0d0'))
    for x in (172, 201): poly_(s, [(x - 6, 66), (x + 6, 66), (x + 4.6, 77), (x - 4.6, 77)], 'f0503c'); bar_(s, x - 5.4, 69, x + 5.4, 72, 'fbe8a0'); s.fill(ell(s, x, 66, 6.4, 1.8), hexc('fbf4e8')); line_(s, [(x - 8, 65), (x + 9, 63)], 1, 'c89058'); steam_(s, x, 61, 4, .3)
    s.fill(ell(s, 187, 79, 5, 1.8), hexc('d8dce4')); bar_(s, 288, 82, 392, 86, 'a8744c'); [bar_(s, x, 86, x + 4, 98, '7c5438') for x in (296, 380)]; bar_(s, 288, 70, 392, 73, 'a8744c'); poly_(s, [(312, 74), (366, 76), (384, 82), (384, 84), (308, 84)], '2c4478'); line_(s, [(322, 78), (346, 80), (362, 79)], 1, '5ac0e0', 1, False); bar_(s, 370, 79, 388, 84, '22242e'); s.fill(ell(s, 302, 78, 8, 6), hexc('1c1a22')); poly_(s, [(292, 80), (296, 68), (308, 68), (313, 80)], '2c3c5c'); paper(s, 336, 74, 14, 9, -.1, 'ffffff', 32235, 2); line_(s, [(300, 84), (296, 96)], 3, '1c1a22')
    [dove(s, x, y, 1.0, d) for x, y, d in ((104, 99, 1), (270, 99, -1), (118, 96, -1))]; return s
@scene
def end_hanhome():
    """망원동의 낮은 상: 그릇 넷, 두부가 주먹만 한 찌개, 앞치마를 두른 사람"""
    s = Scene('sb', 32241); s.fill(ONE(), hexc('f0e2c4')); s.fill((s.Y < 72) & (s.noise(16, 10, 2, seed=2) > .64), hexc('e8d4b0'), .6); bar_(s, 0, 70, W, 73, 'b08858'); s.fill(s.Y > 73, s.vgrad([(73, hexc('e0b878')), (H, hexc('ecc88c'))])); [bar_(s, 0, y, W, y + 1, 'c89c60', .6) for y in (80, 90)]
    bar_(s, 150, 6, 238, 46, 'c89c68'); s.fill(s.rect(154, 10, 234, 42), s.vgrad([(10, hexc('f8b890')), (42, hexc('ffe4b0'))]), lit=False); [bar_(s, 160 + i * 9, 34 - (i * 5 % 9), 167 + i * 9, 42, 'c08c80', 1, False) for i in range(8)]; bar_(s, 193, 6, 195, 46, 'c89c68'); poly_(s, [(154, 73), (236, 73), (290, H), (130, H)], 'ffe8b0', .3, False); s.t = dict(s.t, amb=.86); s.lamps += [(205, 60, 160, hexc('ffe0a8'), .16)]
    bar_(s, 262, 14, 300, 52, 'fffdf4'); [(bar_(s, 266, 18 + i * 4, 284 + (i * 5) % 9, 19 + i * 4, '8c8498'), i % 2 == 0 and s.fill(np.abs(np.hypot(s.X - 294, s.Y - 18.6 - i * 4) - 1.8) < .7, hexc('d83c38'))) for i in range(8)]; bar_(s, 20, 26, 96, 72, 'd8c4a0'); bar_(s, 18, 40, 98, 44, 'f4ece0'); [bar_(s, 24 + i * 19, 47, 40 + i * 19, 70, 'e8d8b8') for i in range(4)]; potb(s, 78, 41, .5)
    k = 8.4; fig(s, 318, 99, k, **HAN31); poly_(s, [(318 - 1.1 * k, 99 - 5.8 * k), (318 + 1.1 * k, 99 - 5.8 * k), (318 + 1.5 * k, 99 - 1.7 * k), (318 - 1.5 * k, 99 - 1.7 * k)], 'e07c34'); line_(s, [(306, 56), (292, 62)], 4, '27345c'); s.fill(s.disc(290, 63, 3), hexc('e6c6ac')); line_(s, [(290, 63), (278, 70)], 2, 'c8ccd4'); s.fill(ell(s, 276, 71, 4, 2), hexc('c8ccd4')); [bar_(s, 314, 45 + 2.2, 317, 48.4, '3c4458'), bar_(s, 319.4, 47.2, 322.4, 48.4, '3c4458')]
    sitg(s, 126, 100, 8.0, TAE, 1, .3); s.fill(ell(s, 206, 84, 62, 7), hexc('b07840')); s.fill(ell(s, 206, 82.6, 62, 7), hexc('d09c5c')); [bar_(s, x, 88, x + 4, 99, '8c5c34') for x in (160, 248)]; potb(s, 206, 84, .98); [bar_(s, 200 + i * 9, 68 - i, 208 + i * 9, 74 - i, 'fffaf0', 1, False) for i in (-1, 0, 1)]; [(s.fill(ell(s, x, 82, 6, 2.6), hexc('ffffff')), s.fill(ell(s, x, 81, 4.8, 1.6), hexc(c))) for x, c in ((160, 'c08848'), (252, 'c08848'), (178, 'f0ece4'), (236, 'f0ece4'))]; return s
@scene
def end_kitchen32():
    """절벽 위의 부엌, 아침 8시: 앞치마를 두른 하얀 머리, 오븐 속의 과자"""
    s = kroom(32251); bar_(s, 150, 10, 270, 56, 'fbf8ee'); m = s.rect(154, 14, 266, 52); s.fill(m, s.vgrad([(14, hexc('9cd0f0')), (36, hexc('e4f2f0'))]), lit=False); s.fill(m & (s.Y > 36), s.vgrad([(36, hexc('5cb0c0')), (52, hexc('3c8ca4'))]), lit=False); s.fill(m & (s.Y > 36) & (s.noise(20, 1.4, 2, seed=3) > .62), hexc('ffffff'), .8, lit=False); [gull(s, x, y, .9) for x, y in ((180, 24), (232, 20), (250, 30))]; bar_(s, 209, 10, 211, 56, 'fbf8ee'); bar_(s, 146, 55, 274, 59, 'd8b078'); poly_(s, [(154, 72), (266, 72), (318, H), (130, H)], 'fff0b8', .4, False)
    [bar_(s, *b, 'fbf8ee') for b in ((40, 6, 46, 74), (88, 6, 94, 74), (40, 6, 94, 12))]; bar_(s, 46, 12, 88, 74, '8a7454'); [bar_(s, 95, y, 95 + w, y + 1.2, '4a4a52', 1, False) for y, w in ((60, 4), (56, 4), (52, 4), (48, 4), (44, 4), (20, 7), (24, 6))]; bar_(s, 106, 26, 134, 48, 'fffdf4'); [bar_(s, 109, 30 + i * 4, 130 - i * 2, 31 + i * 4, '6c84a8') for i in range(4)]; s.fill(s.disc(120, 27, 1.2), hexc('d0d8e0'))
    bar_(s, 336, 34, 404, 74, '4a4244'); bar_(s, 332, 31, 408, 36, '2c282a'); s.glowfill(s.rect(346, 46, 394, 64), hexc('ff9c48'), .9); [s.fill(s.disc(352 + i * 9, 58, 3), hexc('b86c30'), lit=False) for i in range(5)]; s.lamps.append((370, 54, 80, hexc('ffa858'), .9)); bar_(s, 362, 0, 378, 31, '3a3436'); bar_(s, 338, 24, 356, 31, 'c8402c')
    k = 8.8; han(s, 300, 101, k); poly_(s, [(300 - 1.3 * k, 101 - 4.6 * k), (300 + 1.3 * k, 101 - 4.6 * k), (300 + 1.9 * k, 101 - 1.4 * k), (300 - 1.9 * k, 101 - 1.4 * k)], 'ffffff'); [bar_(s, 288 + i * 4, 85, 290 + i * 4, 86, 'e0705c') for i in range(6)]; line_(s, [(288, 56), (276, 50)], 1, 'ffffff'); table(s, 116, 246, 78, 22, 'c08a54'); s.fill(ell(s, 182, 77, 16, 3), hexc('ffffff')); [s.fill(s.disc(172 + i * 5, 75 - (i % 2) * 2, 2.6), hexc('d8964a')) for i in range(5)]; tcup(s, 218, 78, 1.0); child32(s, 144, 100, 7.4, False); s.fill(s.disc(153, 76, 2), hexc('d8964a')); return s
@scene
def end_roof():
    """망원동 옥상의 저녁: 평상 둘, 알전구, 모자란 숟가락. 다 왔다"""
    s = Scene('se', 32261); s.sky(horizon=60, cloud_y=(10, 32)); s.skyline(62, 40, 32262, .5, 'b1', .05, 60); wtower(s, 330, 13, -2, 62); s.fill(s.rect(0, 62, W, 72), s.vgrad([(62, hexc('ffc890')), (72, hexc('8c84b0'))])); bar_(s, 0, 70, W, H, 'a89484'); bar_(s, 0, 68, W, 72, 'd0b8a0'); s.fill((s.Y > 72) & (s.noise(8, 3, 2, seed=4) > .62), hexc('94806f'), .6)
    P = [(x, 10 + 9 * np.sin(np.pi * ((x % 137) / 137.0))) for x in range(0, W + 4, 4)]; s.fill(s.line(P, 1), hexc('4c4048')); [(s.glowfill(s.disc(x, 12.6 + 9 * np.sin(np.pi * ((x % 137) / 137.0)), 1.9), hexc('ffe89c'), 1.0), s.lamps.append((x, 18, 44, hexc('ffd890'), .5))) for x in range(12, W, 24)]
    goc(s, 34, 88, 6.4); eri(s, 66, 88, 6.0, None); som(s, 96, 88, 5.9); bk(s, 128, 88, 6.4); fig(s, 160, 88, 6.1, hair='1c1a20', coat='3c3c40', legs='2a2a30'); yunsg(s, 250, 88, 6.0, False); yua(s, 282, 88, 5.8); hsu(s, 316, 88, 6.2)
    bar_(s, 44, 78, 334, 83, 'c08c58'); bar_(s, 44, 83, 334, 86, '8c6038'); [bar_(s, x, 86, x + 5, 97, '7a5230') for x in (52, 186, 322)]; potb(s, 206, 79, .8); [(s.fill(ell(s, x, 77.6, 6, 2), hexc('ffffff')), s.fill(ell(s, x, 77, 4.6, 1.2), hexc(c))) for x, c in ((70, 'e8a048'), (96, 'f4f0e8'), (124, '6ca050'), (152, 'f4f0e8'), (250, 'f4f0e8'), (276, 'e0604c'), (302, 'd8964a'))]; bar_(s, 312, 68, 330, 78, 'c8ccd4'); bar_(s, 314, 66, 328, 69, 'f4f4f4')
    tae(s, 14, 102, 7.2); han(s, 384, 102, 7.8); line_(s, [(372, 60), (362, 48)], 3, '23242e'); s.fill(s.disc(361, 46, 2.6), hexc('f0dccb')); [bar_(s, x, 84, x + 9, 100, '6c7c94') for x in (352,)]; return s
@scene
def end_office():
    """월요일 8시 반: 서류 위의 삼각김밥 2개, 아무것도 안 감은 왼쪽 팔, 커피 2잔"""
    s = Scene('sb', 32271); s.fill(ONE(), hexc('eceae2')); S1.glass_wall(s, 96, 6, 314, 56, n=6, tower_x=196, seed=101); bar_(s, 94, 56, 316, 60, 'd8d2c6'); s.fill(s.Y > 70, s.vgrad([(70, hexc('b89470')), (H, hexc('cca884'))])); bar_(s, 0, 68, W, 71, 'c8c4b8'); [line_(s, [(205 + i * 22, 71), (205 + i * 52, H)], 1, 'a07c58', .6) for i in range(-9, 10)]
    bar_(s, 18, 14, 78, 44, 'f6f4ee'); bar_(s, 18, 14, 78, 18, '2f4a7a'); [bar_(s, 24, 23 + i * 5, 66 - i * 6, 24 + i * 5, '8a94a8') for i in range(4)]; bar_(s, 336, 12, 398, 44, '2a2c34'); s.glowfill(s.rect(339, 15, 395, 41), hexc('8cc4e8'), .3); wtower(s, 367, 6, 17, 39)
    desk30(s, 196, 78, 132, 22, '9c7450'); [bar_(s, 150, 76 - i * 2.2, 186, 77.6 - i * 2.2, ('fbf8ee', 'dcd4c0')[i % 2]) for i in range(7)]; [(poly_(s, [(x - 7, 62), (x + 7, 62), (x, 50)], 'fdfdfb'), bar_(s, x - 3, 56.6, x + 3, 62, '26302a')) for x in (160, 177)]; bar_(s, 224, 56, 254, 75, '2a2c34'); s.glowfill(s.rect(226, 58, 252, 72), hexc('9cd0f0'), .4); bar_(s, 236, 75, 242, 79, '2a2c34'); tae(s, 118, 101, 7.8); hsu(s, 300, 101, 7.8); line_(s, [(290, 54), (280, 62), (270, 56)], 4, '34466c'); line_(s, [(281, 62), (270, 55)], 3, 'e6c6ac'); s.fill(s.disc(269, 54, 2.6), hexc('e6c6ac')); som(s, 356, 101, 7.4); poly_(s, [(340, 58), (326, 66), (334, 80), (348, 72)], 'c8a870'); line_(s, [(366, 56), (374, 66)], 3, 'e8c878'); s.fill(s.disc(375, 68, 2.4), hexc('f0ccb0')); [(bar_(s, x, 62, x + 6, 71, 'ffffff'), bar_(s, x, 60, x + 6, 62, '8c5c3c')) for x in (374, 210)]; return s
@scene
def end_home32():
    """48층의 느지막한 아침: 태블릿 1대, 파란 뚜껑의 냄비, 과자 2개, 손바닥만 한 하얀 책"""
    s = Scene('sb', 32281); s.fill(ONE(), hexc('eceae6')); S1.glass_wall(s, 30, 6, 380, 66, n=7, tower_x=112, seed=151, horizon=50); bar_(s, 0, 0, W, 6, 'f6f5f2'); s.fill(s.Y > 66, s.vgrad([(66, hexc('c8bcae')), (H, hexc('dcd0c0'))])); [poly_(s, [(34 + i * 50, 67), (78 + i * 50, 67), (62 + i * 50, H), (10 + i * 50, H)], 'fff4d8', .5, False) for i in range(7)]
    bar_(s, 196, 62, 330, 84, 'f4f2ee'); bar_(s, 188, 70, 338, 92, 'dedad2'); bar_(s, 196, 72, 330, 80, 'eceae4'); [bar_(s, x, 72, x + 1, 80, 'c8c4bc') for x in (240, 286)]; bar_(s, 214, 60, 236, 75, '1a1c24'); s.glowfill(s.rect(216, 62, 234, 73), hexc('8cc8f0'), .5); hsu(s, 225, 75, 1.4)
    bar_(s, 346, 58, W, 100, 'd0c8bc'); bar_(s, 342, 55, W, 60, 'f0ece4'); bar_(s, 384, 36, 404, 55, '3a2c2c'); bar_(s, 388, 46, 398, 55, '1c1a20'); poly_(s, [(350, 45), (376, 45), (373, 55), (353, 55)], 'd8dce4'); s.fill(ell(s, 363, 45, 13, 3), hexc('3c78d0')); s.fill(s.disc(363, 41.6, 1.6), hexc('2c5ca8'))
    s.fill(ell(s, 88, 88, 44, 5), hexc('b8a890')); s.fill(ell(s, 88, 86, 44, 5), hexc('e8dcc8')); [bar_(s, x, 90, x + 3, 101, 'a08c70') for x in (60, 114)]; s.fill(ell(s, 106, 85, 9, 2.4), hexc('ffffff')); [s.fill(s.disc(x, 83, 2.6), hexc('d8964a')) for x in (103, 109)]; poly_(s, [(62, 87), (82, 87), (79, 82), (65, 82)], 'ffffff', 1, False); line_(s, [(65, 82), (62, 87)], 1, 'c8d0e0', 1, False); line_(s, [(68, 84), (76, 84)], 1, '8c94a8', 1, False); han(s, 152, 101, 8.8); return s
@scene
def end_station():
    """물에 잠긴 폐역: 객차뱀의 불 6개, 대기실의 아이 셋 앞에 선 방호막"""
    s = Scene('sunk', 32291); S1.platform(s); [bar_(s, x - 9, 0, x + 9, 78, '5a7a72') or bar_(s, x + 3, 0, x + 9, 78, '42605a') or bar_(s, x - 9, 40, x + 9, 44, 'c8a04a') for x in (16, 392)]; bar_(s, 0, 24, W, 72, '1c2c2c', .88)
    P = [(430, 30), (356, 26), (300, 48), (250, 62), (196, 52)]; Q = cv([(430, 34), (330, 16), (270, 74), (186, 50)], 60); [s.fill(s.disc(a, b, 13), hexc(('9ca8a4', '8a9692')[int(i / 6) % 2])) for i, (a, b) in enumerate(Q)]; [(s.fill(s.disc(a, b - 2, 5), hexc('ffe8a8'), lit=False), s.lamps.append((a, b, 40, hexc('ffe0a0'), .5))) for a, b in Q[6::9]]; [s.fill(s.disc(a, b + 8, 3.4), hexc('3aa06a')) for a, b in Q[::3]]
    poly_(s, [(200, 34), (166, 44), (150, 60), (166, 70), (204, 66)], 'a4b0ac'); poly_(s, [(152, 58), (170, 55), (196, 60), (172, 66)], '1c1a20'); [poly_(s, [(158 + i * 8, 57), (163 + i * 8, 57), (160.5 + i * 8, 62)], 'f4ece0', 1, False) for i in range(4)]; [s.glowfill(s.disc(x, y, 2.4), hexc('fff0c0'), 1.0) for x, y in ((176, 46), (190, 42), (166, 51), (182, 53), (196, 50), (172, 41))]; s.lamps.append((176, 48, 80, hexc('fff0c0'), 1.0))
    s.fill(s.Y > 80, s.vgrad([(80, hexc('1c4844')), (H, hexc('0c2828'))])); s.fill((s.Y > 80) & (s.noise(26, 1.6, 2, seed=5) > .60), hexc('5cb4a4'), .7); bar_(s, 16, 26, 84, 80, '4a6a64'); bar_(s, 20, 30, 80, 78, 'ffe8b0', .9, False); bar_(s, 49, 30, 51, 78, '4a6a64'); [fig(s, x, 79, 3.6, hair=h, coat='f0ece0', legs='34466c') for x, h in ((30, '2a2622'), (42, '5a4030'), (66, '1c1a20'))]; s.lamps.append((50, 56, 80, hexc('ffe4a8'), .8)); s.fill((np.abs(np.hypot((s.X - 74) / 1.0, (s.Y - 84) / 1.1) - 42) < 1.6) & (s.Y < 86), hexc('ffe070'), .9, lit=False); s.fill((np.hypot((s.X - 74), (s.Y - 84) / 1.1) < 42) & (s.Y < 84), hexc('ffe070'), .14, lit=False)
    hsu(s, 98, 98, 6.8); tae(s, 258, 100, 7.4); han(s, 316, 92, 7.8); s.fill((s.Y > 90) & (s.noise(26, 1.6, 2, seed=6) > .56), hexc('2c6c64'), .8); s.indoor = True; return s
BK32 = ('a83c3c', '2f5a7a', '4a6a44', 'd8a440', '5a3a6a', 'b86a3a', '3a7a74', 'e0d0ac', '7a2c44', '3c4c8c')
# ================================================================ 세 가지 끝
@scene
def end_open():
    """탑의 문이 열려 있다. 연필을 귀에 꽂은 사람들의 줄이 선착장까지"""
    s = Scene('sb', 32301); s.sky(horizon=60, cloud_y=(12, 32)); s.skyline(60, 42, 32302, .55, 'b1', .06); s.fill(s.Y > 60, s.vgrad([(60, hexc('8cc8e0')), (H, hexc('4c8cb4'))])); s.fill((s.Y > 60) & (s.noise(34, 1.5, 2, seed=32303) > .62), hexc('ffffff'), .7); poly_(s, [(214, 78), (410, 74), (410, H), (180, H)], 'd8d0bc'); poly_(s, [(-4, 88), (230, 84), (214, 97), (-4, 100)], 'b89468'); [line_(s, [(x, 86), (x - 3, 98)], 1, '8c6c48') for x in range(8, 220, 12)]; [bar_(s, x, 97, x + 4, H, '7a5a3c') for x in (20, 80, 140)]
    bar_(s, 252, -4, 364, 82, 'ffffff'); bar_(s, 326, -4, 364, 82, 'dce4ee'); [bar_(s, 252, y, 364, y + 1.2, 'c8d4e4') for y in (6, 20)]; s.fill((s.rect(284, 40, 328, 82)) | (ell(s, 306, 40, 22, 14) & (s.Y < 41)), hexc('c8b088')); m = s.rect(288, 42, 324, 82) | (ell(s, 306, 42, 18, 11) & (s.Y < 43)); s.fill(m, s.vgrad([(30, hexc('fff4c8')), (82, hexc('ffd890'))]), lit=False); s.lamps.append((306, 62, 110, hexc('ffe0a0'), .7)); [line_(s, [(296 + i * 3, 82 - i * 6), (322 - i, 82 - i * 6)], 1, 'c89c5c', .8, False) for i in range(1, 6)]; [fig(s, x, y, k, hair='3a2a24', coat=c, legs='3a3a48') for x, y, k, c in ((304, 78, 3.2, 'c8604c'), (314, 66, 2.6, '4c7ca4'))]
    r = rnd(32304); L = [(18 + i * 21, 97 - i * .4, 5.4 - i * .04) for i in range(12)] + [(268, 90, 5.0), (286, 88, 4.6)]; [fig(s, x, y + r.uniform(-1, 1), k, hair=('2a2622', '8a8a90', '5a4030', '1c1a20', 'c89a54')[i % 5], coat=('4c7ca4', 'e0a040', '7c9c6c', 'c8604c', 'e8e0d0', '8c6c9c')[i % 6], legs=('2a2a34', '5c5048')[i % 2]) for i, (x, y, k) in enumerate(L)]; [line_(s, [(x + 3, y - 7.4 * k), (x + 9, y - 8.4 * k)], 2, 'f0b030', 1, False) for x, y, k in L[::2]]; [gull(s, x, y, 1.0) for x, y in ((60, 20), (150, 30), (214, 16))]; forsyth(s, 392, 102, 50, 24, 32305); return s
@scene
def end_pen():
    """다리 밑: 혼자 앉아 있던 사람이 종이를 두 번 읽는다. 펜을 든 두 사람"""
    s = Scene('sb', 32311); s.sky(horizon=54, clouds=True, cloud_y=(20, 36)); s.skyline(56, 38, 32312, .55, 'b1', .06); wtower(s, 96, 13, 14, 58); s.fill(s.rect(0, 56, W, 72), s.vgrad([(56, hexc('8cc8e0')), (72, hexc('5c9cc0'))])); s.fill(s.rect(0, 56, W, 72) & (s.noise(34, 1.5, 2, seed=32313) > .62), hexc('ffffff'), .7); bank(s, 72, 32314); bar_(s, 0, 0, W, 14, '9ca4ac'); bar_(s, 0, 13, W, 17, '7c848e'); [(poly_(s, [(x - 14, 16), (x + 14, 16), (x + 10, 80), (x - 10, 80)], 'b0b6bc'), poly_(s, [(x + 3, 16), (x + 14, 16), (x + 10, 80), (x + 3, 80)], '8c949c')) for x in (30, 380)]
    forsyth(s, 330, 92, 70, 28, 32315); forsyth(s, 66, 94, 44, 20, 32316); bar_(s, 150, 80, 236, 84, 'a8744c'); bar_(s, 150, 66, 236, 69, 'a8744c'); [bar_(s, x, 84, x + 4, 98, '7c5438') for x in (158, 224)]; fig(s, 178, 91, 6.8, hair='3a3430', coat='7c8c9c', legs='4a4a5c'); bar_(s, 168, 80, 188, 88, '4a4a5c'); [bar_(s, x, 87, x + 5, 99, '3c3c4c') for x in (170, 181)]; paper(s, 192, 66, 15, 11, -.12, 'ffffff', 32317, 3); s.fill(s.disc(186, 69, 2), hexc('e6c6ac')); bar_(s, 214, 71, 219, 80, 'a8dcec'); bar_(s, 215, 69, 218, 71, '4c84c4')
    tae(s, 270, 100, 7.8); han(s, 304, 100, 8.2); line_(s, [(260, 64), (248, 72)], 2, '24242c', 1, False); line_(s, [(248, 72), (244, 75)], 2, 'e8c050', 1, False); s.fill(s.disc(259, 65, 2.6), hexc('e6c6ac')); [dove(s, x, y, 1.0, d) for x, y, d in ((128, 98, 1), (142, 101, -1), (114, 100, 1), (206, 101, -1))]; [s.fill(s.rect(x, 101, x + 1.4, 102), hexc('e8c080')) for x in range(118, 146, 5)]; return s
@scene
def end_shelf():
    """창가 셋째 칸: 책 한 권만큼 빈자리. ‘대출 중’"""
    s = Scene('sb', 32321); s.fill(ONE(), hexc('c89868')); bar_(s, 238, 0, W, 88, 'f0e6d0'); m = s.rect(246, 4, 402, 78); s.fill(m, s.vgrad([(4, hexc('8cc8ec')), (50, hexc('e0f0ec'))]), lit=False); s.Y0 = 0; x = 246
    for i in range(6): c = ('b86a4a', 'd8c8a8', 'c47a58', 'e0d4bc', 'a85c44', 'd09a78')[i]; h = 26 + (i * 7 % 5) * 2; s.fill(s.rect(x, 78 - h, x + 27, 78) & m, hexc(c)); [s.fill(s.rect(x + 4 + a * 8, 82 - h, x + 8 + a * 8, 89 - h) & m, hexc('f8f4e8')) for a in range(3)]; s.fill(s.rect(x + 9, 64, x + 16, 78) & m, hexc(DOORS[i])); x += 27
    [gull(s, a, b, 1.0) for a, b in ((280, 20), (330, 30), (376, 16))]; [bar_(s, *b, 'f0e6d0') for b in ((322, 4, 326, 78), (246, 38, 402, 41))]; bar_(s, 240, 78, 408, 84, 'fbf4e4'); s.fill(s.Y > 88, s.vgrad([(88, hexc('b07c4c')), (H, hexc('cc9c64'))])); s.lamps += [(330, 40, 210, hexc('fff0c8'), .5)]
    bar_(s, 0, 0, 236, 92, '8a5834'); r = rnd(32322)
    for j, y in enumerate((26, 54, 86)):
        bar_(s, 6, y - 24, 230, y, '5a3820'); x = 8
        while x < 226:
            w = r.uniform(4, 8); h = r.uniform(15, 22); gap = j == 1 and 104 < x < 153
            if not gap: c = BK32[int(r.integers(len(BK32)))]; bar_(s, x, y - h, x + w - .6, y, c); bar_(s, x, y - h * .74, x + w - .6, y - h * .64, 'f4e4b4', .8); bar_(s, x, y - h, x + 1, y, tuple(np.clip(hexc(c) * 1.3, 0, 1)), .6)
            x += w
        bar_(s, 2, y, 234, y + 3, 'b07c4c')
    bar_(s, 110, 31, 154, 54, '3c2414'); bar_(s, 113, 35, 151, 54, 'fffaf0', 1, False); ktext(s, '대출', 116, 35, .92, 'c83c30'); s.lamps.append((132, 44, 40, hexc('ffe8b0'), .8)); line_(s, [(238, 88), (120, H)], 1, 'fff0c8', .0); child32(s, 214, 101, 9.0, False); line_(s, [(208, 74), (196, 62)], 2, 'f0d890'); s.fill(s.disc(195, 61, 2.2), hexc('f4d0b4')); return s
if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(S32); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); finish28(S32[n](), os.path.join(out, n + ".png")); print("ok", n)
