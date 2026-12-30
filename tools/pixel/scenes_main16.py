# 본 게임 16챕터 장소 그림. 사용: python3 tools/pixel/scenes_main16.py <폴더> [이름 …]
# 색으로 묶는다: 새벽의 땅 → 땅속은 검정·백은·청색 → 한 장 넘긴 뒤는 거의 하얀 종이와 하늘색 → 카이로의 저녁은 따뜻한 촛불
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main4 import ver
from scenes_main6 import fog, water, steam_, sit
from scenes_main9 import bar_, ell, boxm
from scenes_main10 import tae, han
from scenes_main12 import mesha, almaz, naser, tariq, nadia, cairo, ctower, stent, tents, lantern, truck, cat, dove, arch
from scenes_main13 import eri, asl, para, motes
from scenes_main14 import base, redland, ashland, stk, stakes, rope, goat, joe, eze, hemp, ole, vill, whit, gray, troom, gtower, VIL, crys, PST
from scenes_main15 import ribbon, shoe, boots, coil, SHR, SHD, ONE, calendar
import kit
S16 = {}
def scene(f): S16[f.__name__] = f; return f

kit.TH.update({
 # 탑 밑: 검정과 백은
 'zpc': dict(sky=[(0, '05070c'), (40, '0c1220'), (90, '182236')], glow=(205, 40, '5a88c0', .10), moon=None, stars=0, cloud=('0a0e18', '1c2638'), haze='1c2638', amb=.60, ambc=(.94, .98, 1.08),
             lamp='ffc070', win='bcd8f4', sea=('0a101c', '1c2a40', 'bcd8f4'), b1='3c4658', b2='28303f', b3='141a26', ground='343c4c', wall='4a5468', wall2='323a4a', floor='3a4252', ceil='0c1018', trim='8aa8cc'),
 # 한 장 넘긴 뒤: 하얀 종이
 'zpw': dict(sky=[(0, 'f4f6fa'), (90, 'e6eaf2')], glow=(205, 20, 'ffffff', .20), moon=None, stars=0, cloud=('e0e6f0', 'ffffff'), haze='eef1f7', amb=1.0, ambc=(.99, 1.0, 1.02),
             lamp='ffffff', win='ffffff', sea=('b8c4d8', 'dce4f0', 'ffffff'), b1='dde2ec', b2='c4ccda', b3='98a4b8', ground='eceff5', wall='f2f4f8', wall2='d4dae6', floor='e8ecf3', ceil='f8fafc', trim='7aa8d8'),
})
SIL, BLU, DK = 'dfe8f4', '6cb4ff', '05070c'
def rock(s, c1='1a2231', c2='28324a', seed=1, k=.55):
    """굴의 벽"""
    s.fill(ONE(), hexc(c1)); n = s.noise(24, 12, 4, seed=seed); s.fill(n > k, hexc(c2)); s.fill(n > k + .1, hexc(c2) * 1.25); s.fill(n < .36, hexc(c1) * .6)
def floor_(s, y, c='39425a', seed=1): m = s.Y > y + (s.noise(40, 4, 3, seed=seed) - .5) * 3; s.fill(m, hexc(c)); s.fill(m & (s.noise(11, 2, 3, seed=seed + 1) > .6), hexc(c) * 1.2, .8); s.fill(m & (s.noise(9, 2, 2, seed=seed + 2) < .34), hexc(c) * .74, .8); return m
def cave(seed, y=70, c1='1a2231', c2='28324a', f='39425a'):
    s = Scene('zpc', seed); rock(s, c1, c2, seed + 1); s.fill(ONE(), hexc('05070c'), np.clip((26 - s.Y) / 30, 0, .85), lit=False); floor_(s, y, f, seed + 2); return s
def nail(s, x0, y0, x1, y1, w0=30, w1=6, c='8d97a8', seed=1, one=True):
    """누워 있거나 서 있는 못: 회색 쇠, 빼곡한 글자, 머리의 1"""
    d = np.array([x1 - x0, y1 - y0], float); L = np.hypot(*d); d /= L; q = np.array([-d[1], d[0]]); u = (s.X - x0) * d[0] + (s.Y - y0) * d[1]; v = (s.X - x0) * q[0] + (s.Y - y0) * q[1]; t = u / L; hw = w0 / 2 * (1 - t) + w1 / 2 * t
    m = (t > 0) & (t < 1) & (np.abs(v) < hw); s.fill(m, hexc(c)); s.fill(m & (v > hw * .35), hexc(c) * .68); s.fill(m & (v < -hw * .55), hexc(c) * 1.28); s.fill(m & (s.noise(5, 2, 2, seed=seed) > .56) & (np.abs(v) < hw * .8) & ((u.astype(int) % 5) < 3), hexc(c) * .5)
    h = (t > -.05) & (t <= .012) & (np.abs(v) < w0 * .78); s.fill(h, hexc(c) * 1.1); s.fill(h & (v > w0 * .3), hexc(c) * .7); r = rnd(seed + 3); [s.fill(m & (np.abs(v - r.uniform(-.8, .8) * w0 * .4) < .6) & (t > a) & (t < a + .16), hexc('f2f6fc'), .8) for a in r.uniform(.3, .8, 5)]
    if one: a = x0 + d[0] * L * .075, y0 + d[1] * L * .075; s.fill(s.rect(a[0] - 1.4, a[1] - w0 * .24, a[0] + 1.4, a[1] + w0 * .24), hexc('0c1018')); s.fill(s.line([(a[0] - 4, a[1] - w0 * .12), (a[0], a[1] - w0 * .24)], 2), hexc('0c1018'))
    return m
def void(s, x, y, a, b, k=1.0, c='20222b'):
    """아무것도 없는 자리: 결도 그늘도 없는 한 가지 색, 가장자리의 색이 안쪽으로 미끄러진다"""
    d = np.hypot((s.X - x) / a, (s.Y - y) / b); s.fill((d < 1.22) & (d >= 1) & ((s.X.astype(int) + s.Y.astype(int) * 2) % 3 == 0), hexc('cfe0f4'), .55 * k, lit=False); s.fill((d < 1.09) & (d >= 1), hexc('eef4fc'), .8 * k, lit=False); s.fill(d < 1, hexc(c), lit=False); return d < 1
def wbeast(s, x, y, k=1.0, d=1, seed=1, legs=4, up=False):
    """하얀 천으로 된 짐승: 다리가 있는 것, 모자란 것"""
    r = rnd(seed); m = ell(s, x, y - 5 * k, 6 * k, 3 * k) | s.disc(x + d * 6.4 * k, y - (9 if up else 6.4) * k, 2.4 * k); s.fill(m, hexc(SHR)); s.fill(m & (s.Y > y - 4.4 * k), hexc(SHD)); [s.fill(s.line([(x + a * k, y - 4 * k), (x + (a + r.uniform(-1.4, 1.4)) * k, y)], max(1, int(1.2 * k))), hexc(SHR)) for a in (-4.4, -2, 2, 4.4)[:legs]]
    s.fill(s.rect(x + d * 6.4 * k - .9 * k, y - (9.6 if up else 7) * k, x + d * 6.4 * k + 1.1 * k, y - (8.4 if up else 5.8) * k), hexc('20222b'), lit=False); ribbon(s, [(x - d * 5 * k, y - 6 * k), (x - d * 9 * k, y - 8 * k), (x - d * 13 * k, y - 5 * k)], max(1, 1.4 * k), SHR, .05, .6)
def rails(s, y0, x=205, w0=5, w1=80, vy=None): [s.fill(s.line([(x + a * w0, y0), (x + a * w1, H)], 1), hexc('a8b8d0')) for a in (-1, 1)]; [s.fill(s.line([(x - (w0 + (w1 - w0) * t) * 1.24, y0 + (H - y0) * t), (x + (w0 + (w1 - w0) * t) * 1.24, y0 + (H - y0) * t)], 1), hexc('54422e')) for t in np.linspace(.02, .98, 10) ** 1.7]
def skyhole(s, x, y, a, b, seed=1, night=False, tow=True, tuft=True):
    """땅속에서 올려다본 동그란 하늘, 가장자리의 풀, 하얀 탑의 옆구리"""
    n = s.noise(18, 7, 3, seed=seed); d = np.hypot((s.X - x) / a, (s.Y - y) / b) * (1 + (n - .5) * .12); m = d < 1; top, bot = ('0a1434', '2a3c78') if night else ('3f9cec', 'a8dcfc'); s.fill(m, s.vgrad([(max(0, y - b), hexc(top)), (y + b, hexc(bot))]), lit=False)
    if night: r = rnd(seed + 1); [s.fill(m & s.rect(u, v, u + 1, v + 1), hexc('ffffff'), f, lit=False) for u, v, f in zip(r.uniform(x - a, x + a, 170), r.uniform(y - b, y + b, 170), r.uniform(.4, 1, 170))]; s.fill(m & (s.noise(34, 8, 3, seed=seed + 2) > .58), hexc('a8b8f0'), .20, lit=False)
    else: c = m & (s.noise(40, 6, 4, seed=seed + 2) > .62); s.fill(c, hexc('ffffff'), .9, lit=False)
    if tow: t = m & (s.X > x + a * .46) & (s.X < x + a * .86); s.fill(t, hexc('f6f8fc' if not night else '8a98c0'), lit=False); s.fill(t & (s.X > x + a * .72), hexc('c8d2e4' if not night else '5a6894'), lit=False); [s.fill(t & (np.abs(s.Y - q) < .6), hexc('b0bccf' if not night else '4a5880'), lit=False) for q in np.arange(-2, y + b, 6)]
    e = (d >= 1) & (d < 1.08); s.fill(e, hexc('8a4a34'), .95)
    if tuft: r = rnd(seed + 4); [s.fill(s.line([(x + np.cos(q) * a * 1.02, y + np.sin(q) * b * 1.02), (x + np.cos(q) * a * .97 + r.uniform(-2, 2), y + np.sin(q) * b * .9 - 3)], 1), hexc('4a9a4a'), lit=False) for q in r.uniform(.15, 3.0, 26)]
    return m
def scratch(s, n, box, seed=1, c='b8c2d2', a=.7):
    """지우다 만 연필선"""
    r = rnd(seed)
    for _ in range(n): x, y, L, q = r.uniform(box[0], box[2]), r.uniform(box[1], box[3]), r.uniform(6, 26), r.uniform(-.5, .5); s.fill(s.line([(x, y), (x + L, y + L * q * .5)], 1) & (s.noise(3, 1, 1, seed=seed + 1) > .42), hexc(c), a * r.uniform(.3, 1), lit=False)
def lying(s, x, y, k, hair, coat, skin, d=1, legs=None): s.fill(ell(s, x, y - 1.6 * k, 4.6 * k, 1.6 * k), hexc(coat)); s.fill(s.disc(x - d * 5.4 * k, y - 1.7 * k, 1.5 * k), hexc(hair)); s.fill(ell(s, x - d * 4.8 * k, y - 1.3 * k, 1.0 * k, 1.0 * k), hexc(skin)); s.fill(s.rect(min(x + d * 4 * k, x + d * 7.6 * k), y - 2 * k, max(x + d * 4 * k, x + d * 7.6 * k), y - .5 * k), hexc(legs or coat) * .85)
def alm16(s, x, y, k, **kw):
    """맨발의 알마즈: 금띠도 염주도 없고, 머리가 다 하얗다"""
    fig(s, x, y, k, hair='f0f0f2', coat='1c1a22', legs='15141a', skin='b8845c', **kw); s.fill(s.poly([(x - 1.8 * k, y - 3.6 * k), (x + 1.8 * k, y - 3.6 * k), (x + 2.2 * k, y - .8 * k), (x - 2.2 * k, y - .8 * k)]), hexc('1c1a22')); s.fill(s.rect(x - .5 * k, y - 6.9 * k, x + .4 * k, y - 4.6 * k), hexc('f4efe4')); s.fill(s.rect(x - 1 * k, y - 7.6 * k, x + 1 * k, y - 6.8 * k), hexc('e8e8ec')); [s.fill(ell(s, x + a * k, y - .3 * k, .9 * k, .5 * k), hexc('b8845c')) for a in (-.9, .9)]
def mug(s, x, y, q=3): s.fill(s.rect(x - q, y - q * 1.7, x + q, y), hexc('f8f4ec')); s.fill(ell(s, x, y - q * 1.7, q, q * .34), hexc('2a1610')); s.fill(ell(s, x, y + .4, q * 2, q * .5), hexc('e0dcd4'))
def flash(s, x, y, tx, ty, c='dce8ff'): d = np.arctan2(s.Y - y, s.X - x) - np.arctan2(ty - y, tx - x); s.fill((np.abs(np.arctan2(np.sin(d), np.cos(d))) < .16), hexc(c), .16, lit=False)

# ================================================================ 29일: 땅이 숨을 들이쉰다
@scene
def zp_stakes():
    """남쪽으로 기운 말뚝, 상류로 돌아온 빨래, 트럭에 등을 보인 사람"""
    s = base('eqm', 8001, 50, True, (6, 22)); water(s, 54, 64, 8002, .5); [s.fill(ell(s, x, 58 + (i % 3) * 2, 6, 1.6), hexc(c)) or s.fill(s.line([(x + 7, 58 + (i % 3) * 2), (x + 15, 58 + (i % 3) * 2)], 1), hexc('ffd8c0'), .6, lit=False) for i, (x, c) in enumerate(((96, 'e8e0d8'), (170, 'c87a9a'), (232, 'e8b848'), (318, '8ab4c0')))]; redland(s, 64, 8003)
    [truck(s, 300 + i * 38, 74 + i * 2, .62, 1, 'c8b48c' if i > 1 else 'f0e8e4', 0, '8a9478' if i > 1 else 'fbf6f0') for i in range(3)]; bar_(s, 22, 42, 24, 72, '6a4a3a'); bar_(s, 94, 42, 96, 74, '6a4a3a'); rope(s, 23, 44, 95, 46, 4); [s.fill(s.poly([(x, 47 + (i % 2)), (x + 10, 48), (x + 12, 60), (x + 2, 60)]), hexc(c)) for i, (x, c) in enumerate(((30, 'f0e8e0'), (44, 'c87a9a'), (58, '8ab4c0'), (72, 'f4e0b0'), (82, 'e8e0d8')))]
    [stk(s, 14 + i * 29, 80 + (i % 2) * 2, .95, .42) for i in range(14)]; [s.fill(s.line([(x, 84 + (i % 3) * 5), (x + 16, 86 + (i % 3) * 5)], 1), hexc('7a3428'), .7) for i, x in enumerate(range(6, 400, 17))]
    joe(s, 206, 97, 5.4); s.fill(s.rect(214, 92, 252, 94), hexc('f0d878')); [s.fill(s.rect(216 + i * 4, 92, 217 + i * 4, 93.4), hexc('4a3a28')) for i in range(9)]; fig(s, 60, 78, 3.0, hair='d8d4d0', coat='8a4a6a', legs='4a3a34', skin='6a4430', arm='up'); ver(s, 168, 98, 4.4); mesha(s, 142, 98, 4.4); eze(s, 282, 98, 4.8); tae(s, 108, 101, 4.8); han(s, 84, 102, 4.8); vill(s, ((330, 90, 2.4), (346, 91, 2.2), (360, 92, 2.5, 'up')), 8004); return s
@scene
def zp_plan():
    """2008년의 도면: 선로 하나, 누워 있는 못"""
    s = troom(8011, False); m = s.poly([(112, 58), (300, 58), (326, 94), (86, 94)]); boxm(s, 104, 106, 204, 18, 'a87c50', False); s.fill(m, hexc('2a5a9a')); s.fill(m & (s.noise(30, 8, 3, seed=8012) > .58), hexc('24508c')); [s.fill(m & (np.abs(s.Y - y) < .5), hexc('4a7ab8'), .7) for y in range(62, 94, 7)]; [s.fill(m & s.line([(112 + i * 17, 58), (86 + i * 21.8, 94)], 1), hexc('4a7ab8'), .6) for i in range(12)]
    W_ = hexc('f0f6ff'); s.fill(s.line([(112, 72), (252, 72)], 1) | s.line([(111, 75), (252, 75)], 1), W_); [s.fill(s.rect(114 + i * 9, 71, 115 + i * 9, 77), W_) for i in range(16)]; s.fill(s.rect(98, 68, 112, 80), W_); s.fill(s.rect(100, 70, 110, 78), hexc('24508c')); n = s.poly([(262, 64), (268, 64), (268, 84), (262, 84)]) | s.poly([(268, 67), (310, 73), (310, 75), (268, 81)]); s.fill(n, W_); s.fill(s.poly([(264, 66), (266, 66), (266, 82), (264, 82)]) | s.poly([(269, 69), (302, 73.6), (269, 79)]), hexc('24508c')); [s.fill(s.rect(120 + i * 26, 84, 138 + i * 26, 85), W_, .8) for i in range(5)]
    [s.fill(ell(s, x, y, 3.6, 2), hexc('8a7a70')) for x, y in ((118, 60), (294, 60), (94, 91), (318, 91))]; ole(s, 206, 58, 3.6); tae(s, 72, 98, 5.2); han(s, 342, 99, 5.2); mesha(s, 48, 96, 4.6, arm='up'); eri(s, 368, 97, 4.6, p='closed'); asl(s, 24, 97, 5.0); ver(s, 394, 96, 4.4); return s
@scene
def zp_rail():
    """굴속의 대합실: 까만 칠판의 교대표, 못에 걸린 작업모, 등을 돌린 사람"""
    s = cave(8021, 74, '222a3a', '303a50', '3c4458'); s.lamps += [(150, 60, 130, hexc('ffd8a0'), 1.0), (330, 70, 70, hexc('b8d0f0'), .4)]; bar_(s, 54, 10, 262, 68, '6a5440'); bar_(s, 57, 13, 259, 65, '1a2622'); c = hexc('dfe8e4'); s.fill(s.rect(66, 16, 180, 17.6), c)
    for col in range(3):
        for i in range(13):
            if col * 13 + i > 37: continue
            x, y = 64 + col * 65, 21 + i * 3.3; last = col * 13 + i == 37; w = (i * 7 + col * 5) % 9; s.fill(s.rect(x, y, x + 15 + w, y + 1), c, .85); s.fill(s.rect(x + 28, y, x + 36, y + 1), c, .6)
            if not last: s.fill(s.rect(x + 39, y, x + 45 + (w % 5), y + 1), hexc('f0d8a0'), .55); s.fill(s.line([(x + 54, y - .6), (x + 56.4, y + 1.6)], 1) | s.line([(x + 56.4, y - .6), (x + 54, y + 1.6)], 1), hexc('f49080'))
            else: s.glowfill(s.rect(x - 1, y - .6, x + 24, y + 1.6), hexc('ffffff'), .25)
    [bar_(s, 274 + i * 15, 26, 275 + i * 15, 29, 'a8b0bc') or s.fill(ell(s, 274.6 + i * 15, 33, 5.4, 4) & (s.Y < 34), hexc(k)) or s.fill(s.rect(268.6 + i * 15, 33, 280.6 + i * 15, 35), hexc(k) * .8) for i, k in enumerate(('c89a48', 'c89a48', '8a94a4', 'c89a48', '8a94a4'))]
    for i in range(3): bar_(s, 70 + i * 64, 78 + (i % 2), 122 + i * 64, 81 + (i % 2), '7a6048'); [bar_(s, x, 81, x + 2, 88, '4a3a30') for x in (74 + i * 64, 116 + i * 64)]
    [s.fill(s.line([(262, y), (W, y + 3)], 1), hexc('a8b8d0')) for y in (88, 95)]; [s.fill(s.line([(268 + i * 16, 87), (264 + i * 16, 98)], 1), hexc('5a4632')) for i in range(9)]
    bar_(s, 336, 78, 396, 86, '6a7484'); s.fill(s.rect(336, 78, 396, 80), hexc('98a4b8')); [s.fill(s.disc(x, 88, 3.6), hexc('1a1e28')) or s.fill(s.disc(x, 88, 1.4), hexc('a8b4c8')) for x in (346, 386)]; asl(s, 352, 78, 3.4); ver(s, 376, 78, 3.3)
    lantern(s, 210, 78, 1.7, r=100); tae(s, 168, 100, 5.2); han(s, 140, 101, 5.2); x, y, k = 300, 100, 5.6; eze(s, x, y, k); s.fill(s.rect(x - 1.3 * k, y - 8.8 * k, x + 1.3 * k, y - 6.6 * k), hexc('2a2022')); return s
@scene
def zp_husk():
    """허물처럼 벗어 둔 천, 나란한 구두, 금띠 위의 반지"""
    s = cave(8031, 66); s.lamps += [(120, 70, 130, hexc('ffd0a0'), .8), (300, 60, 120, hexc('a8c8f0'), .5)]; [s.fill(s.line([(0, y), (92, y - 3)], 1), hexc('a8b8d0')) for y in (84, 93)]; [s.fill(s.line([(8 + i * 12, 81), (4 + i * 12, 96)], 1), hexc('5a4632')) for i in range(8)]; bar_(s, 91, 74, 95, 95, '8a94a4')
    ribbon(s, [(118, 92), (142, 84), (170, 94), (202, 83), (234, 90), (262, 80), (290, 84)], 9, SHR, .08, .55); ribbon(s, [(126, 99), (160, 92), (186, 99), (216, 93)], 5, SHR, .05, .5); [s.fill(ell(s, 300 + i * 13, 80 - i * 2.2 + (i % 2) * 3, 2.6, 1.1), hexc('1c2432')) for i in range(7)]
    [s.fill(ell(s, x, 97, 6, 2.2), hexc('0a0a10')) or s.fill(ell(s, x + 1, 95.6, 4, 1.6), hexc('343848')) for x in (238, 252)]; s.fill(s.line([(270, 98), (278, 94), (290, 97), (304, 93), (316, 97)], 3), hexc('d8a840')); s.fill(s.line([(270, 97), (278, 93), (290, 96), (304, 92)], 1), hexc('ffe08a')); s.fill(ell(s, 292, 92, 3.6, 2.4), hexc('d8a840')); s.fill(ell(s, 292, 92, 2.0, 1.2), hexc('39425a')); s.glowfill(s.disc(292, 89, 1.8), hexc('ff4030'), 1.0)
    x, y, k = 348, 90, 5.0; s.fill(s.poly([(x - 9, y), (x - 8, y - 20), (x - 3, y - 25), (x + 6, y - 25), (x + 11, y - 18), (x + 12, y)]), hexc('2a2834')); s.fill(s.disc(x + 1, y - 31, 6.4), hexc('1c1a20')); s.fill(ell(s, x, y - 29.6, 4.8, 5), hexc('c8a07c')); [s.fill(s.rect(x + a, y - 31, x + a + 1.6, y - 29.4), hexc('16141c'), lit=False) for a in (-3, 1.4)]; s.fill(s.poly([(x - 8, y - 4), (x - 26, y + 2), (x - 26, y + 6), (x - 2, y + 4)]), hexc('201e28')); s.fill(ell(s, x - 28, y + 4, 4, 3), hexc('0c0a10')); [s.fill(ell(s, x + a, y - 13, 3.4, 2.4), hexc('d8b08c')) for a in (-12, -4)]; ribbon(s, [(x - 2, y + 2), (x + 10, y + 5), (x + 24, y + 1)], 3, SHR, .05, .4)
    tae(s, 156, 82, 4.8); han(s, 182, 81, 4.8); eze(s, 206, 78, 4.8); ver(s, 322, 82, 3.8, arm='out'); asl(s, 130, 82, 4.6); s.lamps.append((292, 90, 30, hexc('ff7050'), .5)); return s
@scene
def zp_camp():
    """빨려 붙은 돌문 앞의 밤: 무릎의 방패, 베고 자는 방패, 하얗게 된 손끝"""
    s = cave(8041, 70); m = ell(s, 318, 40, 56, 58) & (s.Y < 78); s.fill(m, hexc('5a667c')); s.fill(m & (s.noise(16, 6, 3, seed=8042) > .56), hexc('6c7a92')); s.fill(m & ~ell(s, 318, 40, 50, 53), hexc('2a3344')); s.fill(s.rect(317, 0, 319, 78), hexc('141a26')); r = rnd(8043); [s.fill(s.line([(x, y), (318 + (x - 318) * .9, 42 + (y - 42) * .9)], 1), hexc('c8daf0'), .5, lit=False) for x, y in zip(r.uniform(240, 396, 34), r.uniform(4, 84, 34))]
    lantern(s, 168, 84, 2.4, r=170); s.fill(ell(s, 168, 88, 14, 3), hexc('5a6078')); s.lamps.append((168, 76, 90, hexc('ffc070'), .8))
    x, y = 214, 98; eze(s, x, y, 7.0, sh=False); s.fill(s.poly([(x - 16, y), (x - 13, y - 14), (x + 13, y - 14), (x + 17, y)]), hexc('6e6c6c')); hemp(s, x - 4, y - 14, 15, 11, .9); s.fill(s.poly([(x + 8, y - 32), (x + 14, y - 30), (x + 8, y - 16), (x + 3, y - 18)]), hexc('7c5034')); s.fill(s.disc(x + 3, y - 17, 3), hexc('7c5034')); [s.fill((np.abs(np.hypot((s.X - x - 1) / q, (s.Y - y + 17) / (q * .7)) - 1) < .07), hexc('ffe8c0'), .5, lit=False) for q in (8, 13)]
    x = 118; tae(s, x, 100, 6.6); s.fill(s.poly([(x + 10, 62), (x + 26, 70), (x + 24, 75), (x + 8, 69)]), hexc('2c3f66')); s.fill(ell(s, x + 28, 73, 4.4, 3), hexc('f4d4bc')); [s.glowfill(s.rect(x + 31, 70 + i * 2, x + 34, 71.4 + i * 2), hexc('ffffff'), .8) for i in range(3)]
    lying(s, 54, 96, 5.0, 'c8502c', 'f4efe4', 'eac0a0', 1, '4a4a5a'); s.fill(ell(s, 24, 95, 13, 5), hexc('c8a050')); s.fill(ell(s, 24, 94, 9, 3), hexc('e8c878')); s.fill(ell(s, 62, 86, 12, 3) & (s.Y < 87), hexc('f4efe4')); lying(s, 318, 98, 4.0, '9a96a0', '7a7c88', 'eac8b0', -1); boxm(s, 306, 95, 14, 9, '3a4a5a', False); s.glowfill(s.rect(309, 88, 316, 91), hexc('80e8b0'), .7); return s
@scene
def zp_card():
    """돌문 앞의 카드 한 장: 문 쪽으로 눕는 머리카락, 손수건 속에서 꿈틀거리는 천"""
    s = cave(8051, 76, '141b29', '202a3e', '303a50'); m = s.X > 268; s.fill(m, hexc('4e5a70')); s.fill(m & (s.noise(18, 8, 3, seed=8052) > .55), hexc('5e6c84')); s.fill(s.rect(262, 0, 270, H), hexc('0a0e16')); s.glowfill(s.rect(265, 0, 266.6, H), hexc('c8e0ff'), .5); r = rnd(8053); [s.fill(s.line([(x, y), (x + 16, y + (50 - y) * .06)], 1), hexc('c8daf0'), .55, lit=False) for x, y in zip(r.uniform(150, 246, 26), r.uniform(4, 92, 26))]; s.lamps += [(256, 50, 90, hexc('a8ccff'), .6), (110, 60, 120, hexc('c8d8f0'), .5)]
    x, y, k = 206, 102, 8.6; han(s, x, y, k); [s.fill(s.line([(x + a, y - 74 + i * 2.4), (x + a + 12, y - 74 + i * 1.6), (x + 24 - abs(i - 4), y - 72 + i * 1.8)], 2), hexc('f2f2f6')) for i, a in enumerate((-6, -4, -2, 0, 2, 3, 3, 2))]
    m = s.poly([(76, 34), (152, 26), (158, 62), (82, 70)]); s.fill(s.poly([(80, 38), (156, 30), (162, 66), (86, 74)]), hexc('0a0e16')); s.fill(m, hexc('fbfcff')); s.fill(m & (s.Y > 58), hexc('dfe5f0')); s.fill(s.line([(90, 47), (142, 41.6)], 2), hexc('20283a')); s.fill(s.poly([(150, 50), (176, 56), (178, 62), (152, 60)]), hexc('1a1a22')); s.fill(ell(s, 152, 55, 5, 4), hexc('fbe8dc')); s.fill(s.rect(146, 52, 154, 54), hexc('fbe8dc')); s.lamps.append((116, 46, 60, hexc('ffffff'), .7))
    s.fill(s.poly([(62, 92), (104, 88), (118, 98), (80, 102)]), hexc('f4eee4')); s.fill(s.poly([(62, 92), (104, 88), (102, 91), (66, 95)]), hexc('fffdf8')); ribbon(s, [(84, 94), (92, 86), (84, 80), (94, 74), (104, 78)], 4, SHR, .4, .6); [s.fill((np.abs(np.hypot((s.X - 98) / q, (s.Y - 80) / q) - 1) < .07), hexc('dce8ff'), .5, lit=False) for q in (12, 18)]; return s
def nailroom(seed, hole=True, y=66):
    """못이 누운 방: 끝이 안 보이는 천장, 탑만 한 못, 그 자리의 구멍"""
    s = cave(seed, y, '0f1522', '182134', '39435a'); s.lamps += [(205, 60, 240, hexc('b8d4f8'), .7)]; nail(s, 14, 24, 236, 52, 46, 14, '8892a6', seed + 5); s.fill(s.poly([(0, 60), (250, 62), (236, 68), (0, 70)]), hexc('141a28'), .8); hole and void(s, 300, 80, 62, 14); return s
@scene
def zp_wedge():
    """상자 하나의 탁자: 맨발의 노인, 잔 하나, 빈 의자, 아무것도 없는 자리"""
    s = nailroom(8061); boxm(s, 268, 72, 24, 15, 'a87c50', False); mug(s, 276, 57, 2.4); s.fill(s.rect(283, 54, 289, 57), hexc('8a94a4')); s.glowfill(s.rect(284, 52, 288, 54), hexc('60a8ff'), .9); s.fill(ell(s, 286, 49, 4, 3), hexc('b87848')); steam_(s, 286, 44, 6, .6); s.lamps += [(284, 54, 80, hexc('ffd0a0'), .9)]
    x, y, k = 312, 74, 4.8; s.fill(s.rect(x - 6, y - 16, x + 8, y - 13), hexc('7a5438')); [bar_(s, a, y - 13, a + 2, y, '5a3a28') for a in (x - 5, x + 6)]; s.fill(s.poly([(x - 6, y - 15), (x - 5, y - 32), (x + 6, y - 32), (x + 8, y - 15)]), hexc('1c1a22')); s.fill(s.poly([(x - 6, y - 17), (x - 16, y - 15), (x - 15, y - 1), (x - 10, y - 1), (x - 9, y - 10), (x + 4, y - 10)]), hexc('15141a')); s.fill(ell(s, x - 14, y, 4, 1.6), hexc('b8845c')); s.fill(s.disc(x - 1, y - 38, 6), hexc('f0f0f2')); s.fill(ell(s, x - 2.6, y - 36.6, 4, 4.4), hexc('b8845c')); s.fill(ell(s, x - 2.6, y - 33, 3.8, 2.6), hexc('e8e8ec')); s.fill(s.rect(x - 2, y - 30, x + 1, y - 20), hexc('f4efe4')); s.fill(s.line([(x - 4, y - 26), (x - 18, y - 20), (x - 25, y - 21)], 3), hexc('1c1a22'))
    s.fill(s.rect(240, 59, 254, 62), hexc('7a5438')); [bar_(s, a, 62, a + 2, 75, '5a3a28') for a in (241, 251)]; bar_(s, 240, 42, 242.4, 60, '7a5438'); bar_(s, 240, 44, 243, 47, '9a7048')
    tae(s, 136, 100, 5.4); han(s, 164, 101, 5.4); eze(s, 104, 99, 5.2); asl(s, 72, 100, 5.2); ver(s, 42, 99, 4.6); return s
@scene
def zp_hole():
    """맨발이 가장자리를 넘는다. 선로에 벗어 둔 천이 기어 온다"""
    s = nailroom(8071, False, 60); void(s, 236, 76, 104, 20); s.lamps += [(236, 70, 130, hexc('d8e8ff'), .8)]; x, y, k = 236, 70, 6.6; alm16(s, x, y + 6, k); d = np.hypot((s.X - 236) / 104, (s.Y - 76) / 20); s.fill((d < 1) & (s.Y > y + 1) & (np.abs(s.X - x) < 20), hexc('20222b'), lit=False); [s.fill((np.abs(np.hypot((s.X - x) / q, (s.Y - y - 1) / (q * .22)) - 1) < .10), hexc('eef4fc'), .8 - q * .012, lit=False) for q in (14, 24, 36)]
    ribbon(s, [(20, 98), (54, 90), (82, 97), (112, 86), (140, 82)], 7, SHR, .15, .5); ribbon(s, [(398, 92), (376, 84), (358, 92), (336, 82)], 6, SHR, .15, .5); r = rnd(8072); [s.fill(s.line([(a, b), (a + (236 - a) * .12, b + (76 - b) * .12)], 1), hexc('c8daf0'), .5, lit=False) for a, b in zip(r.uniform(60, 400, 40), r.uniform(30, 100, 40))]
    tae(s, 84, 101, 5.6); han(s, 110, 102, 5.6); eze(s, 56, 100, 5.4); asl(s, 372, 100, 5.4); ver(s, 344, 100, 4.8); return s
@scene
def zp_beastroom():
    """천을 두른 구멍이 일어선다. 하얀 짐승들은 전부 위로 간다"""
    s = cave(8081, 78, '0f1522', '1a2438', '39435a'); s.fill(ONE(), hexc('dfeaff'), np.clip(1.0 - np.hypot((s.X - 220) / 150, (s.Y - 40) / 66), 0, 1) * .30, lit=False); s.lamps += [(220, 40, 220, hexc('dce8ff'), 1.0)]; x = 220
    m = s.poly([(x - 60, 96), (x - 52, 46), (x - 30, 18), (x - 12, 6), (x + 12, 6), (x + 30, 18), (x + 52, 46), (x + 60, 96)]); s.fill(m, hexc(SHR) * .94); s.fill(m & (s.X > x + 14), hexc(SHD)); [s.fill(m & s.line([(x + a * .3, 14), (x + a, 96)], 2), hexc('8e96b0')) for a in (-46, -28, -12, 10, 26, 44)]; void(s, x, 24, 13, 14, 1.0); t = np.clip((s.Y - 42) / 54, 0, 1); s.fill((s.Y > 42) & (s.Y < 96) & (np.abs(s.X - x) < 3 + 16 * t), hexc('ffffff')); s.fill((s.Y > 42) & (s.Y < 96) & (np.abs(s.X - x) < 1.4 + 15 * t), hexc('20222b'), lit=False)
    for i, (a, b, q, d, l) in enumerate(((112, 50, 1.5, 1, 4), (78, 30, 1.2, 1, 2), (140, 20, 1.0, 1, 3), (46, 60, 1.5, 1, 4), (322, 44, 1.5, -1, 4), (356, 24, 1.1, -1, 2), (300, 16, .9, -1, 4), (384, 58, 1.4, -1, 3), (26, 26, .9, 1, 4))): wbeast(s, a, b, q, d, 8082 + i, l, True)
    r = rnd(8083); [s.fill(s.line([(a, b), (a, b - 9)], 1), hexc('dce8ff'), .6, lit=False) for a, b in zip(r.uniform(10, 400, 44), r.uniform(10, 74, 44))]; tae(s, 112, 101, 5.8); han(s, 84, 102, 5.8); eze(s, 142, 100, 5.8); asl(s, 330, 101, 5.8); ver(s, 366, 101, 5.0); return s
@scene
def zp_gloves():
    """벗은 장갑: 소리가 빠진 그림자, 한 걸음 뒤에 선 사람"""
    s = cave(8091, 72, '0c111c', '161e30', '353f56'); s.fill(ONE(), hexc('dfeaff'), np.clip(1.0 - np.hypot((s.X - 330) / 120, (s.Y - 40) / 60), 0, 1) * .5, lit=False); m = s.poly([(292, 82), (300, 36), (318, 12), (342, 12), (360, 36), (368, 82)]); s.fill(m, hexc(SHR) * .9); s.fill(m & (s.X > 338), hexc(SHD)); void(s, 330, 26, 9, 10); s.lamps += [(330, 40, 180, hexc('dce8ff'), .9), (180, 60, 130, hexc('c0d8ff'), .6)]
    x, y, k = 206, 101, 9.6; d = np.hypot((s.X - x) / 92, (s.Y - 96) / 13); s.fill(d < 1, hexc('04050a'), .92, lit=False); [s.fill((np.abs(np.hypot((s.X - x) / (92 * q), (s.Y - 96) / (13 * q)) - 1) < .012), hexc('9fc0ec'), .5, lit=False) for q in (1.0, 1.14, 1.3)]; han(s, x, y, k); s.fill(s.poly([(x + 13, y - 52), (x + 30, y - 40), (x + 27, y - 34), (x + 11, y - 42)]), hexc('1a1a22')); s.fill(s.poly([(x + 27, y - 41), (x + 34, y - 41), (x + 36, y - 34), (x + 28, y - 33)]), hexc('fbe8dc')); [s.fill(s.line([(x + 33, y - 40 + i * 2), (x + 41, y - 42 + i * 3)], 1), hexc('fbe8dc')) for i in range(4)]; s.fill(s.poly([(x + 27, y - 34), (x + 33, y - 33), (x + 30, y - 20), (x + 25, y - 22)]), hexc('0a0a12'))
    tae(s, 150, 99, 6.4); s.glowfill(s.line([(163, 72), (176, 66), (188, 68)], 1), hexc(BLU), .8); eze(s, 104, 96, 5.0); asl(s, 74, 97, 5.0); ver(s, 42, 96, 4.4); return s

# ================================================================ 30일: 한 장
def whiteroom(seed, hole=(205, 18, 86, 26), night=False, y=64):
    """하얗게 지워진 방과 동그란 하늘"""
    s = Scene('zpw', seed); s.fill(ONE(), s.vgrad([(0, hexc('e4e9f2')), (60, hexc('f8fafd')), (H, hexc('eef1f7'))]) if not night else s.vgrad([(0, hexc('1c2440')), (60, hexc('39446a')), (H, hexc('4c5880'))])); scratch(s, 60, (0, 30, W, 62), seed + 1, 'b8c2d2' if not night else '6a78a0', .8); s.fill(s.Y > y, hexc('f4f6fa' if not night else '59658c')); s.fill(s.line([(0, y), (W, y)], 1), hexc('cdd5e2' if not night else '6a78a0'), .8); scratch(s, 26, (0, y + 6, W, H), seed + 2, 'c8d0de' if not night else '7482aa', .7); skyhole(s, *hole, seed + 3, night)
    c = np.clip(1 - np.abs(s.X - hole[0] - (s.Y - hole[1]) * .1) / (hole[2] * .8 + (s.Y - hole[1]) * .3), 0, 1) * (s.Y > hole[1]); s.fill(ONE(), hexc('ffffff' if not night else '9ab0ec'), c * (.5 if not night else .22), lit=False); return s
@scene
def zp_zero():
    """제로 페이지: 지워진 방, 땅속에서 본 하늘, 한가운데의 한 사람"""
    s = whiteroom(8101, (205, 20, 116, 34)); x, y = 205, 101; [s.fill((np.abs(np.hypot((s.X - x) / q, (s.Y - 98) / (q * .13)) - 1) < .02), hexc('a8c4e8'), .8 - q * .003, lit=False) for q in (34, 70, 120)]; han(s, x, y, 5.4); s.fill(ell(s, x, y, 12, 1.6), hexc('b0bccf'), .7)
    for i, (a, b, q, d) in enumerate(((66, 46, 1.4, 1), (346, 40, 1.4, -1), (30, 66, 1.1, 1), (382, 68, 1.2, -1))): c = s.rgb.copy(); wbeast(s, a, b, q, d, 8102 + i, 4, True); m = (np.abs(s.rgb - c).sum(-1) > .01); s.rgb = c; e = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); s.fill(e & (s.noise(3, 2, 1, seed=8103) > .46), hexc('a8b4c8'), .8, lit=False)
    lying(s, 268, 97, 3.6, 'f0f0f2', '1c1a22', 'b8845c'); tae(s, 128, 100, 4.2); eze(s, 100, 99, 4.2); asl(s, 72, 99, 4.2); ver(s, 48, 98, 3.8); [s.fill(ell(s, 52 + i * 2, 78 - i * 5, 3 + i, 2 + i * .6), hexc('8a909c'), .5 - i * .08, lit=False) for i in range(5)]; return s
@scene
def zp_twenty():
    """스무 걸음: 하필 한 사람한테만 떨어지는 돌"""
    s = whiteroom(8111, (292, 12, 96, 26)); r = rnd(8112)
    for i in range(20): a = 74 + i * 11; s.fill(ell(s, a, 97 + (i % 2) * 2, 2.6, .9), hexc('c0cad9'))
    for i in range(24): a, b, q = 318 + r.normal(0, 15), r.uniform(8, 66), r.uniform(2, 6.4); P = [(a + np.cos(t) * q * r.uniform(.7, 1.2), b + np.sin(t) * q * r.uniform(.6, 1.0)) for t in np.linspace(0, 5.4, 6)]; m = s.poly(P); s.fill(m, hexc('8a5a48' if i % 3 else 'a89a94')); s.fill(m & (s.X > a + q * .2), hexc('5e3c34' if i % 3 else '7c7270')); s.fill(s.line([(a, b - q - 2), (a, b - q - 11)], 1), hexc('9aa8bc'), .7, lit=False)
    x, y, k = 318, 101, 6.0; s.fill(ell(s, x, y - 1, 18, 3), hexc('b0bccf'), .8); han(s, x, y, k); tae(s, 60, 101, 6.0, arm='out'); s.glowfill(s.line([(74, 78), (92, 72), (104, 77), (118, 71)], 1), hexc(BLU), .9); [s.fill(s.line([(118 + i * 5, 72 + (i % 2) * 2), (120 + i * 5, 72 + (i % 2) * 2)], 1), hexc(BLU), .7 - i * .08, lit=False) for i in range(8)]; ver(s, 22, 99, 4.4, arm='up'); return s
@scene
def zp_bind():
    """손목과 손목: 푸른 실과 은빛 실, 지워진 땅의 풀 한 포기"""
    s = Scene('zpw', 8121); s.fill(ONE(), hexc('9fb4d2')); s.fill(ONE(), hexc('c8d6ea'), np.clip(1.15 - np.hypot((s.X - 205) / 230, (s.Y - 44) / 76), 0, 1)); scratch(s, 40, (0, 4, W, 98), 8122, 'e4ecf6', .7)
    s.fill(s.poly([(0, 60), (96, 44), (122, 44), (126, 64), (100, 70), (0, 92)]), hexc('2c3f66')); s.fill(s.poly([(0, 78), (100, 60), (126, 58), (126, 64), (100, 70), (0, 92)]), hexc('1e2c4a')); s.fill(s.poly([(118, 42), (130, 42), (134, 65), (122, 67)]), hexc('e8eef8')); s.fill(s.poly([(130, 44), (176, 40), (214, 44), (216, 58), (178, 64), (134, 63)]), hexc('f4d4bc')); s.fill(s.poly([(134, 57), (178, 58), (216, 53), (216, 58), (178, 64), (134, 63)]), hexc('dcb09a'))
    s.fill(s.poly([(W, 30), (300, 38), (282, 38), (280, 60), (304, 60), (W, 62)]), hexc('1a1a22')); s.fill(s.poly([(W, 50), (304, 52), (280, 54), (280, 60), (304, 60), (W, 62)]), hexc('0e0e14')); s.fill(s.poly([(284, 38), (276, 38), (274, 60), (283, 60)]), hexc('f4f6fa')); s.fill(s.poly([(276, 41), (240, 40), (204, 48), (206, 58), (240, 62), (275, 59)]), hexc('fbe8dc')); s.fill(s.poly([(275, 54), (240, 56), (206, 54), (206, 58), (240, 62), (275, 59)]), hexc('e4c8c0'))
    [s.fill(s.poly([(214, 43 + i * 4), (246, 40 + i * 4.6), (248, 44 + i * 4.6), (214, 47 + i * 4)]), hexc('f4d4bc')) or s.fill(s.line([(214, 47 + i * 4), (247, 44.4 + i * 4.6)], 1), hexc('d0a08a')) for i in range(4)]; s.fill(s.poly([(196, 45), (212, 36), (222, 37), (218, 43), (206, 49)]), hexc('f4d4bc'))
    t = np.linspace(0, 1, 90); X = 150 + t * 118; [[s.glowfill(s.line([p, q], 2), hexc(c), .16) for p, q in zip(P, P[1:])] for c, ph in (('2a86f0', 0), ('ffffff', 3.14)) for P in [list(zip(X, 51 + np.sin(t * 22 + ph) * 13))]]; [s.fill(s.line([(150 - i * 12, 60 + i * 2), (138 - i * 12, 63 + i * 2)], 1), hexc(BLU), .8 - i * .12, lit=False) for i in range(5)]; [s.fill(s.line([(268 + i * 12, 46 - i), (280 + i * 12, 45 - i)], 1), hexc('ffffff'), .8 - i * .12, lit=False) for i in range(5)]
    s.fill(s.line([(150, H), (176, 92), (204, 95), (236, 90), (262, H)], 1), hexc('6a7c9c')); [s.fill(s.line([(206, 95), (206 + a, 95 - b)], 1), hexc(c)) for a, b, c in ((-6, 9, '4a9a4a'), (-2, 14, '62b85a'), (3, 13, '4a9a4a'), (7, 8, '62b85a'))]; motes(s, 34, (120, 4, 300, 92), 'ffffff', 8123, .5); return s
@scene
def zp_bells():
    """0.8초: 일곱 도시의 같은 순간, 커튼 친 방의 점들, 12층에 켜진 불"""
    s = Scene('zpc', 8131); w = W / 7; P = [('6aa0c8', 'f0c890', '3c4c60'), ('c89080', 'f4d0a0', '4c3a44'), ('3a4a80', 'e88a70', '2a2c48'), ('0c1228', '2c3860', '10162a'), ('8cc0c0', 'f0dcac', 'a07850'), ('14161e', '2a2c38', '0c0e14'), ('c8ccd2', 'eceef0', '7a7c84')]
    for i, (a, b, c) in enumerate(P):
        x0 = i * w; m = (s.X >= x0) & (s.X < x0 + w); s.fill(m, s.vgrad([(0, hexc(a)), (70, hexc(b)), (H, hexc(b))])); cx = x0 + w / 2; r = rnd(8132 + i)
        if i != 5:
            t = m & (np.abs(s.X - cx) < (5.4 if i != 6 else 9)) & (s.Y < 74); tc = 'f4f6fa' if i in (0, 4) else ('fbfcfe' if i == 6 else 'c8d4ec'); s.fill(t, hexc(tc)); s.fill(t & (s.X > cx + 2), hexc(tc) * .8); [s.fill(t & (np.abs(s.Y - q) < .5), hexc(tc) * .66) for q in range(2, 74, 6)]
            for q in range(9): h = r.uniform(6, 22) * (0 if i == 6 else 1); a0 = x0 + q * w / 9; s.fill(m & s.rect(a0, 74 - h, a0 + w / 9 + 1, 78) & (np.abs(s.X - cx) > 6), hexc(c) * r.uniform(.85, 1.15)); (i == 3) and s.glowfill(m & s.rect(a0 + 2, 70 - h * .5, a0 + 3, 71 - h * .5), hexc('ffd880'), .8)
            s.fill(m & (s.Y > 76), hexc(('4a6a8a', '6a5a50', '3a5078', '1a2038', '3a8a8a', '000000', 'a8a4a2')[i]))
        [s.fill(m & (np.abs(np.hypot(s.X - cx, (s.Y - 30)) - q) < .6), hexc('ffffff'), .5, lit=False) for q in (12, 19, 26)] if i != 5 else None
    Q = lambda i, d=0: i * w + w / 2 + d
    fig(s, Q(0, -13), 100, 4.0, hair='8a5a3a', coat='e8b040', legs='3a4a68', skin='f0c8a4'); s.fill(s.rect(Q(0, -6), 82, Q(0, 2), 88), hexc('fffdf4')); fig(s, Q(1, 13), 100, 3.8, hair='1c1a20', coat='c83a3a', legs='2a2a34', skin='f0ccac'); [s.fill(s.disc(Q(1, -20) + j * 5, 90 + (j % 2) * 4, 2), hexc('f8f0d8')) for j in range(5)]; fig(s, Q(2, -13), 100, 3.8, hair='6a4428', coat='6a9a5a', legs='c8b48c', skin='d8a47c'); s.fill(ell(s, Q(2, 14), 84, 12, 2), hexc('f0f8ff')); fig(s, Q(3, 13), 100, 3.8, hair='e0c890', coat='4a5a8a', legs='2a2a34', skin='f4d4bc'); tariq(s, Q(4, -14), 100, 3.6, False, arm='up')
    x0 = 5 * w; m = (s.X >= x0) & (s.X < x0 + w); r = rnd(8139); s.fill(m & (s.X < x0 + 12), hexc('3a2030')); [s.fill(m & s.rect(x0 + j * 4, 0, x0 + j * 4 + 1, H), hexc('24141e')) for j in range(3)]; [s.fill(m & s.rect(a, b, a + 1, b + 1), hexc('c8ccd8'), f, lit=False) for a, b, f in zip(r.uniform(x0 + 14, x0 + w - 2, 190), r.uniform(4, 94, 190), r.uniform(.3, 1, 190))]; s.fill(m & s.disc(x0 + 34, 46, 2.4), hexc('ffffff'), lit=False); s.fill(m & s.line([(x0 + 36, 48), (x0 + 48, 62)], 2), hexc('d8b060')); s.fill(m & s.poly([(x0 + 44, 58), (x0 + w, 66), (x0 + w, 80), (x0 + 46, 68)]), hexc('e8d8cc')); s.fill(m & s.poly([(x0 + 54, 60), (x0 + w, 62), (x0 + w, 84), (x0 + 54, 74)]), hexc('1a1a24'))
    s.glowfill(s.rect(Q(6, -4), 34, Q(6, 1), 39), hexc('ffc850'), 1.2); s.lamps.append((Q(6), 36, 34, hexc('ffc860'), 1.0)); s.fill(s.rect(0, 0, W, 0), hexc('0a0c14')); [s.fill(s.rect(i * w - .8, 0, i * w + .8, H), hexc('0a0c14'), lit=False) for i in range(1, 7)]; s.glowfill(s.rect(0, 49, W, 50), hexc('ffffff'), .28); return s
@scene
def zp_sky():
    """놀라 숨을 참는 구멍, 우는 못, 뚫린 천장의 하늘"""
    s = whiteroom(8141, (214, 14, 104, 28)); nail(s, 14, 60, 150, 76, 26, 8, 'a4aebf', 8142); s.fill(s.poly([(0, 74), (158, 80), (150, 84), (0, 82)]), hexc('c0cad9'), .8); void(s, 246, 84, 46, 9, 1.0, '3a4050'); [s.fill(s.line([(a, 95 - (i % 3)), (a - 3, 88 - (i % 2) * 2)], 1), hexc('62b85a')) for i, a in enumerate((186, 190, 194, 199))]
    alm16(s, 316, 98, 5.0); eze(s, 276, 99, 5.0, sh=False); s.fill(s.rect(0, 0, 0, 0), hexc('000000')); tae(s, 166, 101, 5.0); han(s, 142, 102, 5.0); asl(s, 350, 99, 5.0); ver(s, 380, 98, 4.4); s.fill(s.poly([(386, 78), (394, 78), (395, 86), (386, 86)]), hexc('3a4a5a')); s.fill(s.line([(388, 80), (393, 85)], 1), hexc('f08060')); return s
@scene
def zp_relay():
    """밤의 못: 한 사람에 5분, 지상까지 이어진 줄"""
    s = whiteroom(8151, (205, 10, 150, 36), True, 70); nail(s, 205, 6, 205, 92, 34, 16, '9aa8c4', 8152); s.fill(ell(s, 205, 92, 26, 5), hexc('2a3454')); s.lamps += [(205, 70, 170, hexc('ffcf90'), .8)]; vill(s, [(188, 96, 3.6, 'out')], 8153); joe(s, 160, 99, 4.8); ole(s, 246, 98, 4.4); s.fill(s.disc(253, 78, 2.6), hexc('f0e8d0'))
    P = [(270 + i * 11, 96 - i * 2.2 - (i % 2), 3.2 - i * .1) for i in range(12)]; vill(s, P, 8154); s.fill(s.line([(388, 72), (380, 40), (362, 16)], 1), hexc('d8b478')); vill(s, [(384, 60, 1.8), (378, 40, 1.5), (370, 26, 1.3)], 8155); [lantern(s, x, y, q, r=70) for x, y, q in ((232, 88, 1.3), (316, 76, 1.1), (366, 62, .9), (96, 92, 1.5))]
    x, y, k = 68, 98, 6.4; s.fill(ell(s, x, y, 22, 5), hexc('45517a')); eze(s, x, y, k, sh=False); s.fill(s.poly([(x - 14, y), (x - 12, y - 13), (x + 12, y - 13), (x + 15, y)]), hexc('6e6c6c')); hemp(s, x + 1, y - 13, 13, 9, .2); s.fill(s.line([(x + 1, y - 21), (x + 1, y - 5)], 1), hexc('f0dcb0')); tae(s, 116, 100, 5.0); han(s, 28, 101, 5.0); return s

# ================================================================ 31일
@scene
def zp_dawn():
    """0미터: 바로 선 말뚝, 줄자, 끝이 안 붙은 동그라미"""
    s = base('eqm', 8161, 52, True, (6, 20)); s.fill(ONE(), hexc('ffe8c0'), np.clip((62 - s.Y) / 62, 0, 1) * .16, lit=False); s.fill(s.poly([(292, 54), (300, -6), (322, -6), (330, 54)]), hexc('f4f0f2')); s.fill(s.poly([(313, 54), (314, -6), (322, -6), (330, 54)]), hexc('d0c4d0')); [s.fill(s.rect(294, y, 328, y + .8), hexc('c0b4c0'), .8) for y in range(2, 54, 5)]; s.glowfill(s.rect(306, 14, 310, 18), hexc('ffc040'), 1.2); s.lamps.append((308, 16, 34, hexc('ffc860'), .9)); redland(s, 56, 8162)
    [stk(s, 12 + i * 28, 70 + (i % 2), .85) for i in range(15)]; rope(s, 0, 60, W, 61, 2); r = rnd(8163); [s.fill(s.line([(a, 74 + b), (a + q, 71 + b)], 1), hexc('62b85a')) for a, b, q in zip(r.uniform(0, W, 60), r.uniform(0, 26, 60), r.uniform(-2, 2, 60))]
    vill(s, [(20 + i * 15, 84 + (i % 3) * 3, 2.6, ('up', None, 'up')[i % 3]) for i in range(6)] + [(320 + i * 14, 84 + (i % 3) * 3, 2.6, (None, 'up')[i % 2]) for i in range(6)], 8164); goat(s, 296, 97, 2.2, -1); x, y = 206, 99; joe(s, x, y, 6.4); s.fill(s.poly([(x + 12, 58), (x + 46, 56), (x + 48, 84), (x + 13, 86)]), hexc('fbf6ea')); s.fill(s.poly([(x + 12, 58), (x + 46, 56), (x + 46.4, 61), (x + 12.2, 63)]), hexc('b03a34'))
    for j in range(2):
        for i in range(5): u, v = x + 17 + i * 6.4, 68 + j * 9 - i * .3; d = np.hypot(s.X - u, s.Y - v); g = np.arctan2(s.Y - v, s.X - u); s.fill((d < 3.1) & (d > 1.7) & (((i, j) != (4, 1)) | (g < -.5) | (g > .5)), hexc('e03828'))
    s.fill(s.line([(110, 98), (190, 98)], 2), hexc('f0d878')); s.fill(s.disc(106, 96, 4), hexc('d8a030')); eze(s, 152, 98, 5.2); ole(s, 120, 97, 4.6); mesha(s, 268, 98, 4.8, arm='up'); tae(s, 92, 101, 5.0); han(s, 66, 102, 5.0); return s
@scene
def zp_button():
    """상자 위의 빈 종이와 망가진 측정기, 손바닥의 단추 둘"""
    s = troom(8171, True); boxm(s, 122, 104, 166, 22, 'a87c50', False); m = s.poly([(122, 82), (288, 82), (276, 70), (134, 70)]); s.fill(m, hexc('c89a68')); s.fill(m & (s.noise(30, 1.4, 2, seed=8172) > .56), hexc('b88a58')); s.fill(s.poly([(172, 72), (218, 72), (222, 81), (168, 81)]), hexc('fffdf6')); s.fill(s.line([(178, 74.4), (196, 74.4)], 1), hexc('8a94a8'), .7); s.fill(s.line([(224, 80), (240, 74)], 1), hexc('2a3a6a')); boxm(s, 142, 79, 20, 12, '3a4a5a', False); s.fill(s.rect(145, 69, 157, 74), hexc('12161e')); s.fill(s.line([(146, 70), (151, 73), (149, 74)], 1) | s.line([(151, 73), (156, 70)], 1), hexc('c8d8e8')); [s.fill(ell(s, 150 + i, 62 - i * 5, 2.6 + i, 2), hexc('9aa0ac'), .4, lit=False) for i in range(3)]
    ver(s, 206, 68, 5.4); s.lamps += [(206, 60, 150, hexc('fff0d8'), .5)]; tae(s, 92, 101, 6.2); han(s, 318, 102, 6.2); asl(s, 40, 98, 5.2); eze(s, 372, 99, 5.6, sh=False)
    s.fill(s.poly([(230, H), (236, 92), (262, 90), (270, 94), (268, H)]), hexc('f4d4bc')); [s.glowfill(s.disc(a, 95, 3.4), hexc('f0c050'), .5) or s.fill(s.disc(a, 95, 2.4), hexc('d89a30')) or [s.fill(s.rect(a + p - .5, 95 + q - .5, a + p + .5, 95 + q + .5), hexc('5a3a10')) for p in (-1, 1) for q in (-1, 1)] for a in (245, 257)]; return s

# ================================================================ 카이로의 저녁
@scene
def zp_street():
    """이어 붙인 식탁들, 떼어 온 문짝, 까만 남쪽"""
    s = Scene('cain', 8181); s.sky(horizon=50, cloud_y=(4, 18)); r = rnd(8182); s.lamps += [(205, 60, 260, hexc('ffc070'), .8)]
    for sd in (0, 1):
        for i, (w, top, c) in enumerate(((74, -8, 'b8804c'), (52, 6, 'a06c48'), (34, 18, '8a5c44'), (20, 28, '6c4a40'))): a = sum((74, 52, 34, 20)[:i]); x0, x1 = (a, a + w) if not sd else (W - a - w, W - a); b = 84 - i * 8; m = s.rect(x0, top, x1, b); s.fill(m, hexc(c)); s.fill(m & (s.noise(10, 5, 2, seed=8183 + i + sd * 7) > .6), hexc(c) * 1.12); s.fill(s.rect(x0, top, x1, top + 2), hexc(c) * 1.3); [s.glowfill(s.rect(x0 + q, top + 14, x0 + q + w * .13, top + 14 + w * .22), hexc('ffd070'), .6) for q in (w * .2, w * .62)]; d = x0 + w * .36, x0 + w * .36 + w * .24; s.fill(s.rect(d[0], b - w * .46, d[1], b), hexc('1a1418' if (i + sd) % 2 else '2a8a88')); (i + sd) % 2 and s.fill(s.rect(d[0], b - w * .46, d[1], b), hexc('ffc870'), .35, lit=False)
    s.fill(s.poly([(0, 86), (182, 52), (228, 52), (W, 86), (W, H), (0, H)]), hexc('8a6a4c')); s.fill(s.rect(181, 28, 229, 52), hexc('05141a'), lit=False); [s.fill(s.rect(a, b, a + 1, b + 1), hexc('e8ffff'), .9, lit=False) for a, b in zip(r.uniform(182, 228, 20), r.uniform(28, 48, 20))]
    for i in range(4): y = 14 + i * 7; q = 1 - i * .2; L = [(205 - 150 * q, y - 6), (205 - 70 * q, y + 3), (205, y + 5), (205 + 70 * q, y + 3), (205 + 150 * q, y - 6)]; s.fill(s.line(L, 1), hexc('2a2420')); [s.glowfill(s.disc(205 + t * 146 * q, y + 5.6 - abs(t) * 9, 1.6 * q + .5), hexc(('ffb848', 'ff7a5a', '7ae0c8', 'ffe080')[j % 4]), .9) for j, t in enumerate(np.linspace(-.95, .95, 11))]
    X = lambda t, d: 205 + d * (6 + 34 * t)
    for i in range(6): t0, t1 = (i / 6) ** 1.5, ((i + .94) / 6) ** 1.5; y0, y1 = 54 + 46 * t0, 54 + 46 * t1; h = (0, 1.6, -1.2, 1.8, -.8, 1.0)[i] * (.6 + t1); m = s.poly([(X(t0, -1), y0 + h), (X(t0, 1), y0 + h), (X(t1, 1), y1 + h), (X(t1, -1), y1 + h)]); s.fill(m, hexc(('d8a870', 'f0e8d8', '2a8a88', 'e8c890', 'c87850', 'f0e8d8')[i])); s.fill(s.poly([(X(t1, -1), y1 + h), (X(t1, 1), y1 + h), (X(t1, 1), y1 + h + 3), (X(t1, -1), y1 + h + 3)]), hexc('5a3a28')); [s.fill(ell(s, 205 + a * (6 + 34 * t1) * .6, (y0 + y1) / 2 + h, 1.6 + 5 * t1, .8 + 1.8 * t1), hexc('fbf4e6')) or s.fill(ell(s, 205 + a * (6 + 34 * t1) * .6, (y0 + y1) / 2 + h - .4, 1.0 + 3.6 * t1, .5 + 1.2 * t1), hexc(('d89a40', '8a3a2a', '6a9a4a')[(i + j) % 3])) for j, a in enumerate((-.9, 0, .9))]
    [vill(s, [(X((i / 7) ** 1.4, d) + d * (4 + 9 * (i / 7)), 60 + 40 * (i / 7) ** 1.4, 1.3 + 2.0 * (i / 7), 'up' if (i + d) % 3 == 0 else None)], 8190 + i + d, 'b98a62') for i in range(5) for d in (-1, 1)]
    tariq(s, 142, 98, 5.4, False, arm='up'); s.fill(s.line([(150, 50), (156, 38)], 2), hexc('a8b0b8')); s.fill(ell(s, 157, 36, 4, 3), hexc('c8d0d8')); mesha(s, 116, 99, 5.2); naser(s, 268, 98, 5.2); asl(s, 294, 99, 5.6, arm='up'); ver(s, 322, 98, 4.8); tae(s, 88, 102, 5.6); han(s, 350, 102, 5.6); cat(s, 384, 100, 1.1, 'c89a5c', -1); return s
@scene
def zp_roof():
    """옥상의 난간: 양쪽 끝의 두 사람, 가운데의 비둘기 셋, 은하수 끝의 별"""
    s = Scene('cain', 8191); s.sky(horizon=70, clouds=False); r = rnd(8192); L = lambda x: 24 - (x - 205) * .09; band = np.exp(-((s.Y - L(s.X)) / 13) ** 2); s.rgb += (band * np.clip(s.noise(30, 9, 4, seed=8193) - .26, 0, 1) * .95)[..., None] * hexc('a8d4f0'); s.rgb += (np.exp(-((s.Y - L(s.X)) / 5) ** 2) * np.clip(s.noise(18, 5, 3, seed=8194) - .42, 0, 1) * 1.1)[..., None] * hexc('ffe8c8'); s.rgb *= (1 - .5 * np.exp(-((s.Y - L(s.X) - 2) / 3) ** 2) * (s.noise(22, 4, 3, seed=8195) > .60))[..., None]
    for _ in range(460): x = r.uniform(0, W); y = L(x) + r.normal(0, 10); s.fill(s.rect(x, y, x + 1, y + 1) & (s.Y < 60), hexc(('ffffff', 'ffe8c0', 'b8e4ff')[int(r.integers(3))]), r.uniform(.3, 1), lit=False)
    [s.fill(s.rect(x, y, x + 1, y + 1), hexc('e8ffff'), .8, lit=False) for x, y in zip(r.uniform(0, W, 130), r.uniform(0, 56, 130))]; sx, sy = 344, 36; s.glowfill(s.disc(sx, sy, 1.8), hexc('ffffff'), 1.6); s.fill(s.rect(sx - 8, sy, sx + 9, sy + 1) | s.rect(sx, sy - 8, sx + 1, sy + 9), hexc('ffffff'), .7, lit=False)
    water(s, 60, 70, 8196, .5); cairo(s, 61, 8197, .3, .5, 0, 0, W, 'b2'); ctower(s, 76, 10, -4, 60, True, .5); cairo(s, 84, 8198, .05, 1.0, .03, -4, W, 'b3', .08, (6, 16)); s.fill(s.poly([(0, 88), (W, 88), (W, H), (0, H)]), hexc('5a5444')); bar_(s, 0, 80, W, 90, '7a705a'); bar_(s, 0, 78, W, 81, 'a0946f')
    for x, col, lg, hr, sk, d in ((112, '2c3f66', '23304a', '3f7a56', 'f4d4bc', 1), (298, '1a1a22', '14141a', 'f2f2f6', 'fbe8dc', -1)): k = 5.6; y = 79; s.fill(s.poly([(x - 8, y), (x - 7, y - 17), (x - 3, y - 21), (x + 3, y - 21), (x + 7, y - 17), (x + 8, y)]), hexc(col)); s.fill(s.disc(x, y - 27, 6), hexc(hr)); s.fill(ell(s, x + d * 1.6, y - 25.6, 4, 4.2), hexc(sk)); s.fill(s.disc(x - d * 1, y - 29, 5) & (s.Y < y - 27), hexc(hr)); s.fill(s.rect(x - 7, y - 1, x + 7, y + 3), hexc(lg)); [s.fill(s.rect(x + a - 2, y + 2, x + a + 2, y + 15), hexc(lg)) or s.fill(ell(s, x + a + d, y + 15, 3.6, 1.8), hexc('0c0c12')) for a in (-4, 4)]; s.fill(s.line([(x + d * 6, y - 16), (x + d * 12, y)], 3), hexc(col)); s.glowfill(s.rect(x + d * 12 - 2, y - 3, x + d * 12 + 1, y - 2.2), hexc('dce8ff'), .9)
    [dove(s, x, 79, 1.25, d, c) for x, d, c in ((192, 1, 'e8e4dc'), (206, 1, 'b8bcc8'), (222, -1, 'e8e4dc'))]; s.lamps += [(205, 40, 230, hexc('b0d4f8'), .7), (120, 60, 70, hexc('c8dcf8'), .35), (292, 60, 70, hexc('c8dcf8'), .35)]; return s
def city2(theme, wins):
    """안개가 없어진 카이로: 남쪽 끝의 붉은빛이 사라졌다"""
    import scenes_main12 as s12
    keep = s12.hexc; bad = {'c84a40': '9cd0dc', '7a2028': '0c3038'}; s12.hexc = lambda h: keep(bad.get(h, h))
    try: return s12.city(theme, 4211, wins)
    finally: s12.hexc = keep
@scene
def zp_city_day(): return city2('cai', 0)
@scene
def zp_city_eve(): return city2('caie', .45)
@scene
def zp_city_night(): return city2('cain', .8)
def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(S16); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S16[n]().finish(os.path.join(out, n + '.png'), ncolors=232); print('ok', n)
if __name__ == '__main__': main()
