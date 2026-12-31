# 본 게임 23챕터 장소 그림. 사용: python3 tools/pixel/scenes_main23.py <폴더> [이름 …]
# 색으로 묶는다: 녹슨 붉은 배와 주황색 조끼(바깥) / 하얀 안개 / 6월 오후 4시의 볕과 하얀 절벽(안쪽)
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main3 import yuan
from scenes_main4 import hs, ver
from scenes_main6 import fog, water, steam_, sit, streak, porthole, blanket
from scenes_main7 import num
from scenes_main8 import oliv
from scenes_main9 import bar_, ell, boxm
from scenes_main10 import tae, han, tree
from scenes_main11 import lamp_, wet, tcup, books
from scenes_main12 import cat, mesha, naser, truck, dunes, dove
from scenes_main13 import asl, eri, para, motes, shield
from scenes_main14 import eze
from scenes_main15 import ONE
from scenes_main18 import bulb, tube, sack, goc
from scenes_main20 import kettle, brazier, moon
from scenes_main22 import ktext, rope, skyl
import kit
S23 = {}
def scene(f): S23[f.__name__] = f; return f
INK, WHT, RED, YEL, ORG = '12141a', 'fdfdff', 'e8402c', 'ffc860', 'f07a24'
HULL, RUST = '7c3a30', 'a85a40'
kit.TH.update({
 # 인천의 새벽: 장밋빛 물과 폐선
 'va': dict(sky=[(0, '3a5470'), (36, '7888a0'), (66, 'd0a8a4'), (90, 'f4d0a8')], glow=(300, 46, 'ffd8a8', .40), moon=None, stars=0, cloud=('5a6c84', 'e0b4a8'), haze='b4a4a8', amb=.84, ambc=(1.02, .98, .97),
            lamp='ffdca0', win='ffe0a8', sea=('35506a', '8c8c9c', 'ffdcb8'), b1='8a90a0', b2='646c80', b3='42495c', ground='7a7270', wall='b8a898', wall2='94887c', floor='6a5a50', ceil='40424c', trim='4c5464'),
 # 홍해의 낮: 청록 물과 살구색 사막
 'vd': dict(sky=[(0, '3c98cc'), (36, '80c8e0'), (66, 'd4ecdc'), (90, 'fbe8c0')], glow=(96, 14, 'fff8dc', .36), moon=None, stars=0, cloud=('c4e0e8', 'ffffff'), haze='d8e0c8', amb=1.05, ambc=(1.03, 1.0, .96),
            lamp='ffe8b0', win='fff4d8', sea=('14708a', '3cb0b0', 'f4fff0'), b1='d8a878', b2='b8845c', b3='8a5c44', ground='d8b484', wall='e8dcc4', wall2='c8b89c', floor='a4785a', ceil='c8bca4', trim='6a5448'),
 # 홍해의 저녁
 've': dict(sky=[(0, '3c3c68'), (34, '9a5c78'), (62, 'f08c60'), (90, 'ffd07c')], glow=(96, 50, 'ffd890', .5), moon=None, stars=0, cloud=('6a4a70', 'ff9c74'), haze='d08870', amb=.84, ambc=(1.07, .96, .92),
            lamp='ffcf80', win='ffd488', sea=('2c4064', 'b86c6c', 'ffe0a0'), b1='9a6068', b2='6c4254', b3='402c40', ground='94644c', wall='d0a488', wall2='a87c6c', floor='70483c', ceil='402c38', trim='50384a'),
 # 배의 밤: 남색 바다와 별
 'vn': dict(sky=[(0, '060c1e'), (44, '10204a'), (74, '244870'), (90, '386a88')], glow=(300, 24, 'd0e4ff', .16), moon=None, stars=90, cloud=('0c1630', '2c4a70'), haze='22406a', amb=.56, ambc=(.92, .98, 1.10),
            lamp='ffc878', win='ffd488', sea=('061428', '143a5a', 'c0e4f4'), b1='30486a', b2='203250', b3='121e36', ground='28344a', wall='6a5a54', wall2='4c4240', floor='4a3630', ceil='1c1a22', trim='34405a'),
 # 배 속: 등불과 쇠
 'vi': dict(sky=[(0, '1a2030'), (90, '3a3a44')], glow=(205, 20, 'ffd8a0', .2), moon=None, stars=0, cloud=('1a2030', '3a3a44'), haze='5a4a44', amb=.66, ambc=(1.06, .98, .90),
            lamp='ffc878', win='a8d0dc', sea=('14445a', '3c8494', 'dcf4ec'), b1='7a6458', b2='5a4840', b3='3a2e2c', ground='5a4840', wall='8a7060', wall2='6a5448', floor='5c4234', ceil='30282a', trim='4a3a36'),
 # 도버의 겨울: 찬 잿빛과 하얀 벽
 'vg': dict(sky=[(0, '5c7488'), (40, '8ca0ac'), (70, 'bcc8c8'), (90, 'dcdcd0')], glow=(300, 30, 'f4f4ec', .26), moon=None, stars=0, cloud=('748896', 'd0d8d8'), haze='b4c0c0', amb=.90, ambc=(.97, 1.0, 1.03),
            lamp='ffdca0', win='ffe8b8', sea=('2c4a58', '64848c', 'ecf4f0'), b1='8c989c', b2='66747c', b3='3e4c58', ground='8a9080', wall='a8a89c', wall2='848880', floor='6a625a', ceil='70787c', trim='4a565e'),
 # 도버의 겨울밤
 'vh': dict(sky=[(0, '0c1422'), (44, '1e2c40'), (74, '3a4c5c'), (90, '586a74')], glow=(300, 24, 'd8e4ec', .14), moon=None, stars=30, cloud=('141e30', '40525f'), haze='3c4c58', amb=.58, ambc=(.96, .99, 1.05),
            lamp='ffcc80', win='ffd890', sea=('0c1a28', '2c4250', 'c8dce4'), b1='46545e', b2='303c48', b3='1c2632', ground='363e42', wall='6c6a64', wall2='50504e', floor='46403c', ceil='22262c', trim='3a444c'),
 # 안개 속: 하양과 옅은 청회색
 'vf': dict(sky=[(0, 'c4d4d8'), (50, 'd8e2e2'), (90, 'e8ecea')], glow=(205, 40, 'ffffff', .3), moon=None, stars=0, cloud=('d0dcde', 'f4f8f8'), haze='d4dede', amb=.96, ambc=(.97, 1.0, 1.02),
            lamp='ffe4b0', win='ffecc0', sea=('8ca8b0', 'b8ccd0', 'ffffff'), b1='a8b8bc', b2='8498a0', b3='5c727c', ground='b8c4c4', wall='d0d8d8', wall2='b0bcbe', floor='7a6a62', ceil='c0cccc', trim='6a7a80'),
 # 멈춘 여름: 2007년 6월 16일 오후 4시 12분
 'vj': dict(sky=[(0, '4c9cd4'), (36, '94cce4'), (66, 'dcf0e4'), (90, 'fff2cc')], glow=(372, 22, 'fff0c0', .3), moon=None, stars=0, cloud=('e4eef0', 'ffffff'), haze='dce8d8', amb=1.0, ambc=(1.05, 1.01, .93),
            lamp='ffe8a8', win='fff0c0', sea=('3888a4', '7cc4c4', 'fffce8'), b1='f0ece0', b2='d4ccb8', b3='a89c84', ground='9cb868', wall='f8f0e0', wall2='dccfb4', floor='c49a68', ceil='fbf4e4', trim='8a7a5c'),
})
kit.SWAP.update({}) if hasattr(kit, 'SWAP') else None
# ---------------------------------------------------------------- 도구
def line_(s, pts, w, c, a=1.0, lit=True): s.fill(s.line(pts, max(1, int(w))), hexc(c), a, lit=lit)
def poly_(s, pts, c, a=1.0, lit=True): m = s.poly(pts); s.fill(m, hexc(c), a, lit=lit); return m
def gull(s, x, y, k=1.0, c='ffffff', up=True):
    """떠 있는 갈매기"""
    d = -1 if up else .4; line_(s, [(x - 6 * k, y + d * 2.4 * k), (x - 2 * k, y - 1.4 * k), (x, y)], 1, c, 1, False); line_(s, [(x, y), (x + 2 * k, y - 1.4 * k), (x + 6 * k, y + d * 2.4 * k)], 1, c, 1, False); s.fill(ell(s, x, y + .3 * k, 2.2 * k, .9 * k), hexc(c), lit=False)
def vest(s, x, y, k=1.0, c=ORG):
    """난간에 걸린 구명조끼"""
    poly_(s, [(x - 2.6 * k, y), (x + 2.6 * k, y), (x + 3 * k, y + 7 * k), (x - 3 * k, y + 7 * k)], c); bar_(s, x - .5 * k, y, x + .5 * k, y + 7 * k, 'ffe0b0', .8); bar_(s, x - 3 * k, y + 3.4 * k, x + 3 * k, y + 4.4 * k, 'fff4d8', .9)
def freighter(s, x, y, L=120, d=1, hz=0.0, vests=True, smoke=True, name=True):
    """이름을 새로 쓴 화물선. x는 가운데, y는 물에 닿는 선"""
    k = L / 120; q = lambda a: x + d * a * k; hc = hexc(HULL) * (1 - hz) + s.C('haze') * hz; mix = lambda c: tuple(hexc(c) * (1 - hz) + s.C('haze') * hz)
    F = lambda m, c, a=1.0, lit=True: s.fill(m, np.array(mix(c)), a, lit=lit)
    hull = s.poly([(q(-60), y - 13 * k), (q(36), y - 13 * k), (q(46), y - 19 * k), (q(62), y - 20 * k), (q(52), y), (q(-54), y)]); s.fill(hull, hc); F(hull & (s.noise(7, 4, 2, seed=int(L)) > .57), RUST, .8); F(hull & (s.Y > y - 3.4 * k), '3c2428'); F(hull & (s.Y < y - 11.6 * k) & (s.Y > y - 13.2 * k), 'e8d8bc', .7)
    a0, a1 = sorted((q(-50), q(-24))); F(s.rect(a0, y - 31 * k, a1, y - 13 * k), 'f0e8d6'); F(s.rect(a0, y - 31 * k, a1, y - 29.6 * k), 'b8a890'); F(s.rect(a0 + 2 * k, y - 27.5 * k, a1 - 2 * k, y - 23.5 * k), '3a5a68'); [F(s.rect(a0 + (3 + i * 5.6) * k, y - 19 * k, a0 + (6 + i * 5.6) * k, y - 16 * k), 'ffdc98', 1, False) for i in range(4)]
    b0, b1 = sorted((q(-58), q(-51))); F(s.rect(b0, y - 36 * k, b1, y - 13 * k), 'c04a38'); F(s.rect(b0, y - 33.4 * k, b1, y - 31 * k), 'f0e0c4')
    F(s.rect(q(8) - .7 * k, y - 42 * k, q(8) + .9 * k, y - 13 * k), '8a7a60'); F(s.line([(q(8), y - 40 * k), (q(-24), y - 28 * k)], 1), '8a7a60', .8); F(s.line([(q(8), y - 40 * k), (q(46), y - 19 * k)], 1), '8a7a60', .8); F(s.rect(q(8) - 3 * k, y - 38 * k, q(8) + 3.4 * k, y - 35.6 * k), 'e8dcc0')
    if vests: [F(s.rect(q(-18 + i * 7.6) - 1.4 * k, y - 16.4 * k, q(-18 + i * 7.6) + 1.4 * k, y - 12.8 * k), ORG) for i in range(8) if i != 3]
    if name and k > .7: [F(s.rect(q(41 + i * 3.2), y - 14 * k, q(41 + i * 3.2) + 2 * k, y - 11 * k), 'fbf8ee') for i in range(4)]
    if smoke: [s.fill(ell(s, q(-55 - i * 7), y - (39 + i * 3.4) * k, (3.4 + i * 1.7) * k, (2.2 + i * .9) * k), hexc('f4f0ec'), .6 - i * .1, lit=False) for i in range(5)]
def wdeck(s, y, seed=1, c='8a6248'):
    """나무 갑판"""
    m = s.rect(0, y, W, H); s.fill(m, s.vgrad([(y, hexc(c) * 1.14), (H, hexc(c) * .8)])); [s.fill(s.line([(205 + k * 24, y), (205 + k * 60, H)]) & m, hexc(c) * .72, .8) for k in range(-15, 16)]; s.fill(m & (s.noise(22, 2, 2, seed=seed) > .64), hexc(c) * 1.12, .5); bar_(s, 0, y, W, y + 1.4, 'd8b890', .8)
def vrail(s, y, x0=0, x1=W, h=13, n=6, skip=(), c='ece2cc', vk=1.05):
    """구명조끼가 걸린 난간"""
    for x in np.arange(x0 + 5, x1, 24): bar_(s, x, y - h, x + 1.6, y, c)
    for i in range(3): bar_(s, x0, y - h + i * h / 3, x1, y - h + i * h / 3 + (1.6 if i == 0 else 1), c, 1 if i == 0 else .75)
    st = (x1 - x0) / max(1, n); [vest(s, x0 + st * (i + .5), y - h + 1, vk) for i in range(n) if i not in skip]
def drops(s, n, box, seed=1, c='ffffff', a=.8):
    r = rnd(seed); [s.fill(s.rect(x, y, x + 1, y + 1.6), hexc(c), a, lit=False) for x, y in zip(r.uniform(box[0], box[2], n), r.uniform(box[1], box[3], n))]
def mistwall(s, y0, y1, x0=0, x1=W, seed=1, c='e4eaea', top=None):
    """하늘까지 선 안개의 벽"""
    t = y0 + 5 * np.sin(s.X / 37 + seed) + 3 * np.sin(s.X / 13) if top is None else top; m = (s.Y > t) & (s.Y < y1) & (s.X > x0) & (s.X < x1); s.fill(m, hexc(c), .95, lit=False)
    s.fill(m & (s.noise(12, 34, 3, seed=seed) > .56), hexc('c4d0d4'), .6, lit=False); s.fill(m & (s.noise(9, 40, 3, seed=seed + 1) > .62), hexc('fbfdfd'), .8, lit=False); drops(s, 150, (x0, y0 + 6, x1, y1), seed + 2, 'ffffff', .9); drops(s, 70, (x0, y0 + 6, x1, y1), seed + 3, '9cb0b8', .7)
def stopwave(s, x, y, w, h, d=1, c='5a8a94'):
    """부서지다가 만 파도: 길게 밀려온 등, 앞으로 말린 물마루, 공중에 걸린 거품 낱알"""
    t = np.linspace(0, 1, 24); back = [(-1.9 + 2.0 * a, (a ** 1.9) * (1 - .06 * np.sin(a * 9))) for a in t]; lip = [(.1 + .52 * np.sin(a * 1.75), 1.0 - .44 * a ** 1.7) for a in t]; face = [(.5 - .56 * np.sin(a * 1.57), .56 + .02 - .28 * a) for a in t]; foot = [(-.06 + .5 * a ** 2.2, .30 * (1 - a) ** 1.4) for a in t]
    P = lambda L: [(x + d * u * w, y - v * h) for u, v in L]; m = s.poly(P(back + lip + face + foot)); s.fill(m, s.vgrad([(y - h, hexc(c) * 1.5), (y - h * .5, hexc(c) * 1.02), (y, hexc(c) * .72)])); inner = s.poly(P(face + foot + [(-.35, 0), (-.3, .4), (.0, .72), (.4, .7)])) & m; s.fill(inner, hexc(c) * .62)
    for q in (.25, .45, .65, .82): s.fill(s.line(P([(u * 1 - .02, v * q) for u, v in back[4:]]), 1) & m, hexc('a4d0d0'), .7, lit=False)
    s.fill(s.line(P(back[9:] + lip), 3), hexc('ffffff'), .97, lit=False); r = rnd(int(x + h)); [s.fill(ell(s, x + d * a * w, y - b * h, z, z * .8), hexc('ffffff'), .95, lit=False) for a, b, z in zip(r.uniform(.36, .66, 12), r.uniform(.5, .96, 12), r.uniform(1.4, 3.2, 12))]
    s.fill(ell(s, x + d * w * .1, y, w * 1.2, 1.8), hexc('f4fbfb'), .85, lit=False); [s.fill(s.rect(x + d * a - z / 2, y - q, x + d * a + z / 2, y - q + z), hexc('ffffff'), .95, lit=False) for a, q, z in zip(r.uniform(w * .3, w * 1.25, 52), h * r.uniform(.1, 1.2, 52), r.choice([1, 1, 2, 2.2], 52))]
def cliffs(s, pts, seed=1, c='fbf6e8', turf='8cb45c'):
    """하얀 백악 절벽. pts는 윗선"""
    P = [(pts[0][0], H)] + pts + [(pts[-1][0], H)]; m = s.poly(P); s.fill(m, hexc(c)); s.fill(m & (s.noise(4, 22, 2, seed=seed) > .58), hexc('d4ccb8'), .8); s.fill(m & (s.noise(40, 2, 2, seed=seed + 1) > .66), hexc('c4baa2'), .6); top = s.poly(pts + [(x, y + 4.4) for x, y in reversed(pts)]); s.fill(top, hexc(turf)); s.fill(top & (s.noise(4, 2, 2, seed=seed + 2) > .6), hexc(turf) * 1.2); return m
def pebble(s, y, seed=1, c='d8ccb0'):
    """자갈밭"""
    m = s.rect(0, y, W, H) & (s.Y > y + 1.2 * np.sin(s.X / 19)); s.fill(m, s.vgrad([(y, hexc(c) * 1.08), (H, hexc(c) * .84)])); r = rnd(seed)
    for x, b in zip(r.uniform(0, W, 230), r.uniform(y + 2, H, 230)): z = .8 + (b - y) / 26; s.fill(ell(s, x, b, 1.5 * z, .8 * z), hexc(('b8a888', 'ece2cc', 'a89c8c', 'c8b088')[int(r.integers(4))]), .85)
def liner(s, x, y, L=170, hz=0.0, people=True, d=1):
    """하얀 여객선 ‘화이트 클리프’. x 가운데, y 배 밑"""
    k = L / 170; q = lambda a: x + d * a * k; M = lambda c: hexc(c) * (1 - hz) + s.C('haze') * hz
    hull = s.poly([(q(-84), y - 17 * k), (q(82), y - 18 * k), (q(72), y - 3 * k), (q(60), y), (q(-74), y), (q(-82), y - 6 * k)]); s.fill(hull, M('f4f6f4')); s.fill(hull & (s.Y > y - 5 * k), M('2c4a78')); s.fill(hull & (s.Y > y - 1.6 * k), M('8a3a34')); [s.fill(s.disc(q(-70 + i * 9), y - 10 * k, 1.3 * k), M('3a5264')) for i in range(15)]
    for i, (a, b, u, v) in enumerate(((-74, 56, 17, 25), (-66, 44, 25, 32), (-54, 30, 32, 38))): x0, x1 = sorted((q(a), q(b))); s.fill(s.rect(x0, y - v * k, x1, y - u * k), M('fbfbf6')); s.fill(s.rect(x0, y - v * k, x1, y - (v - 1.2) * k), M('c4ccd0')); [s.fill(s.rect(w, y - (v - 3) * k, w + 3 * k, y - (v - 5.6) * k), M('4a6878')) for w in np.arange(x0 + 3 * k, x1 - 4 * k, 6 * k)]
    x0, x1 = sorted((q(-30), q(-14))); s.fill(s.rect(x0, y - 48 * k, x1, y - 38 * k), M('d8a040')); s.fill(s.rect(x0, y - 48 * k, x1, y - 45 * k), M('2c4a78'))
    if people: r = rnd(77); [fig(s, q(a), y - 24.6 * k, .66 * k, hair=('2a2622', '8a6a4a', 'c8c0b8')[i % 3], coat=('d86a4a', '4a7ab0', 'e0b850', '7a9a6a', 'c890a0')[i % 5]) for i, a in enumerate(r.uniform(-70, 54, 26))]
def cottage(s, x, y, k=1.0, lit_=True):
    """하얀 집: 회벽, 이끼 낀 지붕, 노란 부엌 창"""
    bar_(s, x - 26 * k, y - 22 * k, x + 26 * k, y, 'fdf8ec'); s.fill(s.rect(x - 26 * k, y - 22 * k, x + 26 * k, y) & (s.noise(5, 5, 2, seed=int(x)) > .62), hexc('e4dac4'), .7); poly_(s, [(x - 30 * k, y - 21 * k), (x - 21 * k, y - 38 * k), (x + 21 * k, y - 38 * k), (x + 30 * k, y - 21 * k)], '7a6a4c'); m = s.poly([(x - 30 * k, y - 21 * k), (x - 21 * k, y - 38 * k), (x + 21 * k, y - 38 * k), (x + 30 * k, y - 21 * k)]); s.fill(m & (s.noise(6, 3, 2, seed=int(x) + 1) > .5), hexc('7c9a4a'), .9); s.fill(m & (s.Y.astype(int) % 4 == 0), hexc('4c4432'), .45)
    bar_(s, x + 11 * k, y - 46 * k, x + 17 * k, y - 36 * k, 'b87a5c'); bar_(s, x + 10 * k, y - 47.6 * k, x + 18 * k, y - 45.6 * k, '8a5a44'); bar_(s, x - 4 * k, y - 15 * k, x + 4 * k, y, '5a86a0'); s.fill(s.disc(x + 2.4 * k, y - 7 * k, .8 * k), hexc('f0d060'))
    for a in (-18, 16): bar_(s, x + (a - 5.4) * k, y - 16.4 * k, x + (a + 5.4) * k, y - 6.6 * k, '8a7a5c'); (s.glowfill if lit_ else s.fill)(s.rect(x + (a - 4.4) * k, y - 15.4 * k, x + (a + 4.4) * k, y - 7.6 * k), hexc('ffdc70'), .55 if lit_ else 1); bar_(s, x + a * k - .5, y - 15.4 * k, x + a * k + .6, y - 7.6 * k, '8a7a5c'); bar_(s, x + (a - 5.4) * k, y - 6.6 * k, x + (a + 5.4) * k, y - 5.2 * k, 'c0604a')
def washline(s, x0, y0, x1, y1, items, k=1.0, sway=0):
    """빨랫줄: items = 폭·길이·색"""
    line_(s, [(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 + 3), (x1, y1)], 1, '8a7a64'); [bar_(s, x - .8, y - 1, x + .8, y + 26 * k, '8a6a48') for x, y in ((x0, y0), (x1, y1))]; x = x0 + 6
    for w, h, c in items: t = (x + w / 2 - x0) / (x1 - x0); y = y0 + (y1 - y0) * t + 3 * (1 - abs(2 * t - 1)); poly_(s, [(x, y), (x + w, y), (x + w + sway, y + h), (x + sway, y + h)], c); line_(s, [(x + w * .5, y), (x + w * .5 + sway, y + h)], 1, 'd8d0c0', .6); x += w + 4 * k
def wknight(s, x, y, k=1.0, d=1, flag=False, a=.92):
    """물의 기사: 물결로 된 말, 빈 갑옷, 긴 창"""
    q = lambda v: x + d * v * k; B, L, F_ = '3c8ca0', '9cdce0', 'f4ffff'
    body = ell(s, x, y - 12 * k, 13 * k, 5.6 * k) | s.poly([(q(7), y - 13 * k), (q(15), y - 24 * k), (q(20), y - 25 * k), (q(26), y - 19 * k), (q(24), y - 17 * k), (q(18), y - 18 * k), (q(13), y - 9 * k)]); s.fill(body, hexc(B), a); s.fill(body & (s.noise(5, 4, 2, seed=int(x)) > .55), hexc(L), .8, lit=False)
    for v, w in ((-10, -13), (-6, -4), (6, 10), (10, 17)): line_(s, [(q(v), y - 9 * k), (q((v + w) / 2 + 2), y - 5 * k), (q(w), y)], 2.6 * k, B, a); s.fill(ell(s, q(w), y - .6, 3 * k, 1.4 * k), hexc(F_), .9, lit=False)
    [line_(s, [(q(12 + i * 1.6), y - (18 + i * 2) * k), (q(6 + i * 1.4), y - (20 + i * 2.6) * k)], 1.4 * k, F_, .9, False) for i in range(4)]; line_(s, [(q(-12), y - 13 * k), (q(-19), y - 17 * k), (q(-22), y - 11 * k)], 2 * k, L, .9, False)
    arm = s.poly([(q(-4.6), y - 15 * k), (q(-4), y - 27 * k), (q(4.4), y - 27 * k), (q(5), y - 15 * k)]); s.fill(arm, hexc('8a9490')); s.fill(arm & (s.noise(3, 3, 2, seed=int(x) + 2) > .56), hexc('5c8a78')); s.fill(ell(s, q(-4.6), y - 25.6 * k, 3 * k, 2.4 * k) | ell(s, q(5), y - 25.6 * k, 3 * k, 2.4 * k), hexc('a8b0a8')); s.fill(s.disc(q(.4), y - 31 * k, 4 * k), hexc('9aa49c')); bar_(s, min(q(0), q(4.2)), y - 32 * k, max(q(0), q(4.2)), y - 30.4 * k, '0c1c24'); s.glowfill(s.rect(min(q(1), q(3)), y - 31.8 * k, max(q(1), q(3)), y - 30.8 * k), hexc('7cf0f0'), .6); [s.fill(s.disc(q(v), y - w * k, .9 * k), hexc('e8e0cc')) for v, w in ((-2, 34), (1.6, 34.6), (3.4, 27))]
    line_(s, [(q(-10), y - 21 * k), (q(38), y - 18 * k)], 1.8 * k, 'c8b088'); poly_(s, [(q(37), y - 19.6 * k), (q(45), y - 17.6 * k), (q(37), y - 16.4 * k)], 'e8f0f0')
    if flag: line_(s, [(q(-6), y - 20 * k), (q(-8), y - 48 * k)], 1.4 * k, 'c8b088'); X0, X1 = sorted((q(-8), q(-32))); bar_(s, X0, y - 48 * k, X1, y - 33 * k, 'f8f0dc'); [bar_(s, X0 + 2 * k, y - (45.6 - i * 3) * k, X1 - 3 * k, y - (44.6 - i * 3) * k, '3a6a8a') for i in range(4)]
def kata(s, x, y, k, **kw):
    """카타리나: 회갈색 묶은 머리, 깃을 세운 남색 제복, 쌍안경"""
    fig(s, x, y, k, hair='8a7a6c', coat='1e2a4a', legs='1a2034', **kw); bar_(s, x - 1.2 * k, y - 7.4 * k, x + 1.3 * k, y - 6.6 * k, '16203a'); s.fill(s.disc(x - 1.4 * k, y - 8.6 * k, .7 * k), hexc('8a7a6c')); [s.fill(s.disc(x + a * k, y - 5.6 * k, .62 * k), hexc('0e1016')) for a in (-.6, .6)]; bar_(s, x + .9 * k, y - 6.4 * k, x + 1.3 * k, y - 4.2 * k, 'd8b860')
def oldman(s, x, y, k, d=1): fig(s, x, y, k, hair='e0dcd4', coat='8a7a5c', legs='5a5048'); line_(s, [(x + d * 2 * k, y - 4.6 * k), (x + d * 2.8 * k, y)], .5 * k, '5a3a22')
def barefoot(s, x, y, k=1.0, d=1, c='ffffff', a=.95):
    """옆으로 걸어간 맨발 자국: 뒤꿈치, 오목한 발바닥, 발가락 다섯"""
    for u, v, p, q in ((-3.2, .3, 2.0, 1.7), (-1.4, .7, 2.4, 1.25), (.6, .3, 2.2, 1.8), (1.8, 0, 2.0, 2.2)): s.fill(ell(s, x + d * u * k, y + v * k, p * k, q * k), hexc(c), a, lit=False)
    for u, v, q in ((5.0, -1.6, .85), (5.5, -.2, .6), (5.3, 1.0, .55), (4.7, 2.0, .5), (3.8, 2.9, .5)): s.fill(s.disc(x + d * u * k, y + v * k, max(.6, q * k)), hexc(c), a, lit=False)
def shipin(seed, bx0=40, bx1=370, by1=66, wall='8a6a5a'):
    """배 안의 방: 둥근 리벳 벽, 파이프"""
    s = Scene('vi', seed); s.fill(ONE(), hexc(wall) * .5); s.fill(s.rect(0, 0, W, by1), s.vgrad([(0, hexc(wall) * .62), (by1, hexc(wall))])); [bar_(s, x, 4, x + 1.4, by1, '4a3630', .6) for x in range(18, W, 46)]; s.fill(s.rect(0, 0, W, by1) & (s.X.astype(int) % 46 == 20) & (s.Y.astype(int) % 7 == 3), hexc('c0a088'), .8); bar_(s, 0, 5, W, 9, '6a5248'); bar_(s, 0, 5, W, 6.2, 'b08c74'); bar_(s, 0, 12, W, 14, '9a4a38'); s.fill(s.rect(0, by1, W, H), s.vgrad([(by1, hexc('6c4c3a')), (H, hexc('4a3228'))])); [s.fill(s.line([(205 + k * 26, by1), (205 + k * 62, H)]) & (s.Y > by1), hexc('3a261e'), .8) for k in range(-14, 15)]; bar_(s, 0, by1 - 1.4, W, by1, '3a2824'); return s
def fleet(s, y, n, seed, k0=16, k1=30, hz=.35, x0=0, x1=W):
    """차례를 기다리는 짐배들"""
    r = rnd(seed); cs = ('a84a3c', '3c6a8a', '4a7a5c', '8a6a4a', '5a5a7a')
    for i in range(n):
        x = x0 + (x1 - x0) * (i + r.uniform(.2, .8)) / n; L = r.uniform(k0, k1); yy = y + r.uniform(-1, 1.6); c = hexc(cs[i % 5]) * (1 - hz) + s.C('haze') * hz; s.fill(s.poly([(x - L / 2, yy - L * .13), (x + L / 2, yy - L * .15), (x + L * .42, yy), (x - L * .46, yy)]), c); s.fill(s.rect(x - L * .4, yy - L * .32, x - L * .2, yy - L * .13), hexc('f0e8d8') * (1 - hz) + s.C('haze') * hz); [s.fill(s.rect(x - L * .12 + j * L * .13, yy - L * .22, x - L * .02 + j * L * .13, yy - L * .14), hexc(cs[(i + j + 1) % 5]) * (1 - hz) + s.C('haze') * hz) for j in range(4)]
        if dim(s): s.glowfill(s.rect(x - L * .34, yy - L * .27, x - L * .28, yy - L * .22), hexc('ffe0a0'), .9)
# ================================================================ 떠나는 날
@scene
def voy_dock():
    """새벽의 폐선장: 모로 누운 배들 사이에 하나만 똑바로 떠 있는 붉은 화물선"""
    s = Scene('va', 5401); s.sky(horizon=50, cloud_y=(8, 30)); s.skyline(52, 38, 5402, .6, 'b1', .04, wins=18); water(s, 52, 84, 5403, .7); fog(s, 58, 6, .5, 5404, 'f0dcd8')
    for x, y, L, t, c in ((40, 74, 90, .22, '6a5a58'), (372, 70, 84, -.2, '5a5a62')):  # 누운 배
        poly_(s, [(x - L * .5, y - 12 + t * 40), (x + L * .5, y - 14 - t * 40), (x + L * .4, y + 6), (x - L * .42, y + 6)], c); m = s.poly([(x - L * .5, y - 12 + t * 40), (x + L * .5, y - 14 - t * 40), (x + L * .4, y + 6), (x - L * .42, y + 6)]); s.fill(m & (s.noise(6, 6, 2, seed=int(x)) > .52), hexc('94604a'), .8); poly_(s, [(x - 14, y - 12), (x - 9 + t * 30, y - 32), (x + 11 + t * 30, y - 34), (x + 14, y - 14)], '8a8480'); [s.fill(ell(s, x + a, y - 13 - a * t * .8, 4, 2.4), hexc('6a8a50')) for a in (-30, -20, 24)]
    freighter(s, 206, 79, 176, 1); s.fill(s.poly([(0, 84), (W, 80), (W, H), (0, H)]), hexc('6c625e')); s.fill(s.poly([(0, 84), (W, 80), (W, H), (0, H)]) & (s.noise(20, 2, 2, seed=5405) > .58), hexc('8a7c74'), .7); [bar_(s, x, 78, x + 6, 88, '3c3432') for x in (20, 128, 300, 392)]
    rope(s, [(131, 80), (146, 74), (158, 66)], 2); goc(s, 92, 100, 7.0); tae(s, 236, 101, 7.4); han(s, 270, 101, 7.8); hs(s, 318, 100, 7.0); boxm(s, 334, 100, 22, 12, 'c89a64'); boxm(s, 338, 88, 16, 9, 'b88a54'); vest(s, 350, 74, 1.1); vest(s, 366, 92, 1.0); cat(s, 158, 98, 1.5, '3a3a42', 1); return s
@scene
def voy_deck():
    """떠나는 갑판: 흰 페인트와 까만 칠판, 과자를 던지는 사람과 갈매기 떼"""
    s = Scene('va', 5411); s.t = dict(s.t, amb=.98, sky=[(0, '5a8cb0'), (36, '9cc0d0'), (66, 'e8d0c0'), (90, 'fce4c0')], ambc=(1.03, .99, .96)); s.sky(horizon=46, cloud_y=(8, 24)); s.skyline(48, 37, 5412, .72, 'b1', .02); water(s, 48, 62, 5413, .7); wdeck(s, 60, 5414); vrail(s, 62, 118, W, 14, 9, (3,))
    bar_(s, 0, 6, 104, 74, 'f0e6d2'); bar_(s, 0, 6, 104, 9, 'b8a88c'); bar_(s, 10, 14, 44, 34, '3c5c6a'); bar_(s, 10, 14, 44, 16, '7cacb8'); bar_(s, 78, 34, 98, 74, 'a87850'); bar_(s, 50, 16, 74, 52, '5a4a3a'); bar_(s, 51.4, 17.4, 72.6, 50.6, '24382f'); ktext(s, '항해', 53, 18, .55, 'f4f8f0'); ktext(s, '규칙', 53, 27, .55, 'f4f8f0'); bar_(s, 54, 40, 68, 41, 'c8d8cc', .5)
    bar_(s, 168, 84, 182, 96, 'e8e8e4'); s.fill(ell(s, 175, 84, 7, 2), hexc('ffffff')); line_(s, [(178, 84), (186, 72)], 1.6, 'b88a50'); bar_(s, 183, 69, 189, 74, 'fbfbf4')
    r = rnd(5415); [gull(s, x, y, k) for x, y, k in ((250, 14, 1.2), (290, 22, 1.0), (322, 10, 1.3), (356, 20, 1.0), (382, 9, .9), (226, 26, .9))]; [s.fill(s.rect(x, y, x + 2, y + 1.6), hexc('ffc850'), lit=False) for x, y in zip(r.uniform(292, 350, 9), r.uniform(28, 44, 9))]
    goc(s, 128, 99, 6.9); tae(s, 216, 101, 7.3); han(s, 248, 101, 7.7); asl(s, 330, 101, 7.2, arm='up'); yuan(s, 374, 100, 6.8); hs(s, 292, 100, 6.9); return s
@scene
def voy_engine():
    """기관실: 엔진 옆에 벽돌로 쌓은 화로, 푸른 쇠 한 덩이"""
    s = shipin(5421, wall='5c4a48'); r = rnd(5422); bar_(s, 0, 60, W, 66, '3a2e2c'); poly_(s, [(18, 72), (24, 28), (150, 28), (156, 72)], '66747a'); poly_(s, [(18, 72), (24, 28), (150, 28), (152, 40), (22, 42)], '8a9a9e'); [(s.fill(s.disc(x, 26, 7.4), hexc('4a565c')), s.fill(s.disc(x, 26, 4.8), hexc('a0b0b2')), bar_(s, x - 2, 8, x + 2, 22, 'b0643c')) for x in (42, 72, 102, 132)]; [s.fill(s.disc(x, 56, 6.6), hexc('38444a')) for x in (52, 88, 124)]; [s.fill(s.disc(x, 56, 3), hexc('c8b070')) for x in (52, 88, 124)]
    for i, y in enumerate(range(34, 74, 6)): [bar_(s, x, y, x + 13, y + 5.2, ('b8543c', 'a4462f', 'c46a4c')[(i + int(x)) % 3]) for x in np.arange(226 + (i % 2) * 7, 312, 14)]
    s.glowfill(s.poly([(248, 74), (248, 54), (258, 46), (280, 46), (290, 54), (290, 74)]), hexc('ff7a2a'), .9); s.glowfill(s.poly([(256, 74), (260, 60), (270, 52), (278, 62), (282, 74)]), hexc('ffd060'), 1.2); s.lamps += [(268, 62, 170, hexc('ff8a40'), 1.3), (60, 14, 70, hexc('ffd090'), .4)]; bar_(s, 262, 0, 276, 34, '3a3234'); bar_(s, 262, 0, 266, 34, '6a5a58')
    bar_(s, 186, 84, 206, 98, '6a4a30'); poly_(s, [(178, 84), (212, 84), (208, 78), (184, 78), (172, 80)], '4a5058'); s.glowfill(s.poly([(189, 78), (190, 72), (197, 70), (203, 73), (204, 78)]), hexc('70c8f8'), .55); s.lamps.append((197, 74, 46, hexc('80d0ff'), .8))
    goc(s, 232, 100, 7.4, arm='out'); tae(s, 156, 101, 7.4); [bar_(s, 330 + i * 9, 20, 331.6 + i * 9, 40 + (i % 3) * 3, '9a7a54') for i in range(7)]; [bar_(s, 327 + i * 9, 40 + (i % 3) * 3, 335 + i * 9, 45 + (i % 3) * 3, '8a9298') for i in range(7)]; cat(s, 322, 97, 1.7, '3a3a42', -1); return s
@scene
def voy_hold():
    """화물칸: 빈 상자 마흔 개, 그 가운데 하나에서 불빛과 김이 샌다. 양산을 쓴 사람"""
    s = shipin(5431, wall='5a4c44'); s.t = dict(s.t, amb=.5); r = rnd(5432)
    for row, (y, w, h) in enumerate(((44, 34, 18), (62, 38, 19), (80, 42, 21))):
        for i in range(12):
            x = -8 + i * (w + 1) + row * 5
            if (row == 2 and 150 < x + w / 2 < 268) or (row == 1 and 176 < x + w / 2 < 250): continue
            bar_(s, x, y - h, x + w, y, ('a07848', '8c683e', 'b08a56')[(i + row) % 3]); [bar_(s, x, y - h + j * h / 3, x + w, y - h + j * h / 3 + 1, '5a4028', .8) for j in range(1, 3)]; bar_(s, x + 1, y - h, x + 3, y, '6a4c2e'); bar_(s, x + w - 3, y - h, x + w - 1, y, '6a4c2e')
    poly_(s, [(152, 96), (152, 44), (264, 44), (264, 96)], '7a5834'); s.glowfill(s.rect(158, 48, 258, 92), hexc('ffb868'), .22); s.fill(s.rect(158, 48, 258, 92), hexc('c88a50'), .85); poly_(s, [(140, 40), (266, 30), (268, 35), (142, 46)], 'b08a56'); ktext(s, '냉동 고등어', 145, 33, .56, '4a2010')
    s.glowfill(s.disc(208, 55, 3), hexc('fff0b0'), 1.2); s.lamps += [(208, 58, 130, hexc('ffc070'), 1.5)]; bar_(s, 207.4, 46, 208.8, 53, '3a2a20'); eri(s, 228, 92, 5.6, 'open', 1); s.fill(ell(s, 228, 92, 15, 3), hexc('b04a5a')); s.fill(ell(s, 184, 92, 13, 3), hexc('4a6a9a')); tcup(s, 206, 90, .9); tcup(s, 194, 91, .9); steam_(s, 206, 86, 4)
    han(s, 116, 101, 7.8); cat(s, 288, 98, 1.7, '3a3a42', -1); return s
@scene
def voy_mess():
    """새벽 4시의 식당: 전등 하나, 냄비 하나, 마주 앉은 두 사람"""
    s = shipin(5441, wall='7a665a'); s.t = dict(s.t, amb=.46); [porthole(s, x, 32, 9, ('1c3a5c', '0e2038'), 0) for x in (70, 340)]; bar_(s, 288, 28, 316, 66, 'd8dcd8'); bar_(s, 288, 44, 316, 45, '8a9490'); bar_(s, 312, 32, 313.4, 42, '6a7470'); s.fill(s.disc(128, 27, 8), hexc('f4ecd8')); line_(s, [(128, 27), (123.4, 28.6)], 1, INK); line_(s, [(128, 27), (133, 26)], 1, INK)
    bulb(s, 206, 24, 130, 1.5); bar_(s, 122, 72, 290, 76, 'b8865a'); bar_(s, 122, 76, 290, 78, '7a5434'); [bar_(s, x, 78, x + 4, 98, '6a4830') for x in (134, 274)]; s.fill(ell(s, 206, 68, 16, 4), hexc('d8b850')); bar_(s, 190, 62, 222, 69, 'e0c060'); s.fill(ell(s, 206, 62, 16, 3.4), hexc('f0a050')); bar_(s, 184, 64, 191, 66, 'c0a040'); bar_(s, 221, 64, 228, 66, 'c0a040'); steam_(s, 206, 58, 6, .5); poly_(s, [(238, 72), (252, 64), (258, 66), (246, 73)], 'f0e4c4')
    fig(s, 156, 92, 7.2, hair='4a9e68', coat='2c3f66', legs='20242e', vivid=True); han(s, 258, 92, 7.5); bar_(s, 122, 72, 290, 76, 'b8865a'); bar_(s, 122, 76, 290, 78, '7a5434'); bar_(s, 134, 78, 138, 98, '6a4830'); bar_(s, 274, 78, 278, 98, '6a4830'); cat(s, 332, 94, 1.6, '3a3a42', 1, True); return s

# ================================================================ 홍해의 사흘
def redsea(theme, seed, lit=False):
    """홍해의 끝: 사막 산, 백 척의 짐배, 갑판과 구명조끼 난간"""
    s = Scene(theme, seed); s.sky(horizon=44, cloud_y=(6, 20)); r = rnd(seed)
    for i, (y, c, a) in enumerate(((44, 'b1', 9), (46, 'b2', 6))): t = y - a * (.5 + .5 * np.sin(s.X / (46 - i * 12) + i * 2)) - 4 * s.noise(20, 60, 2, seed=seed + i); s.fill((s.Y > t) & (s.Y < 48), s.C(c) * (.8 if i else 1) + s.C('haze') * (0 if i else .15))
    water(s, 47, 66, seed + 3, .8); fleet(s, 50, 13, seed + 4, 12, 20, .45); fleet(s, 56, 9, seed + 5, 20, 32, .22); fleet(s, 64, 5, seed + 6, 34, 48, .04); return s
def redprops(s, seed):
    wdeck(s, 68, seed); vrail(s, 71, 0, W, 14, 14, (4, 9), vk=1.1)
    bar_(s, 34, 80, 78, 82, 'c89a64'); [bar_(s, x, 82, x + 2, 96, '8a6240') for x in (38, 72)]; r = rnd(seed); [s.fill(np.abs(np.hypot((s.X - x) / 1.5, s.Y - 78) - 2.6) < 1.1, hexc('d8964a')) for x in (42, 51, 60, 69)]
@scene
def voy_red():
    """홍해의 낮: 청록 물에 백 척. 이쪽 난간에는 주황 조끼"""
    s = redsea('vd', 5451); redprops(s, 5452); [gull(s, x, y, k) for x, y, k in ((140, 14, 1.1), (170, 20, .9), (330, 12, 1.2))]; yuan(s, 118, 100, 6.8); asl(s, 336, 101, 7.0); hs(s, 292, 100, 6.8); cat(s, 206, 96, 1.7, '3a3a42', 1); vest(s, 240, 88, 1.2); vest(s, 254, 89, 1.2); return s
@scene
def voy_redeve():
    """홍해의 저녁: 배마다 화덕을 켜고 냄새를 보낸다"""
    s = redsea('ve', 5461); redprops(s, 5462); s.glowfill(s.disc(96, 44, 9) & (s.Y < 46), hexc('ffe0a0'), 1.0); brazier(s, 206, 98, 1.0); steam_(s, 206, 70, 8, .5); goc(s, 168, 100, 6.8); hs(s, 246, 100, 6.8); asl(s, 336, 101, 7.0); r = rnd(5463); [steam_(s, x, 50, 3, .3) for x in r.uniform(20, 390, 9)]; return s
@scene
def voy_rednight():
    """홍해의 밤: 별이 물까지 내려온다. 불 켠 배들"""
    s = redsea('vn', 5471); r = rnd(5472); [s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('e8f4ff'), .8) for x, y in zip(r.uniform(0, W, 70), r.uniform(48, 68, 70))]; skyl(s, 1, .5, .3, 120, False, None); redprops(s, 5473); s.lamps += [(120, 60, 90, hexc('ffc878'), .9)]; bar_(s, 119, 46, 121, 70, '6a5a48'); s.glowfill(s.disc(120, 45, 3), hexc('ffe0a0'), 1.1); han(s, 262, 101, 7.4); tae(s, 230, 101, 7.1); cat(s, 296, 97, 1.7, '3a3a42', -1); return s
@scene
def voy_cabin():
    """왼쪽 선실: 이층 침대, 숫돌과 칼, 천장에서 노는 물빛"""
    s = shipin(5481, wall='8a7a68'); s.t = dict(s.t, amb=.86); porthole(s, 206, 30, 13, ('8cd4e0', '2c98a4'), .9); r = rnd(5482); [s.fill(s.line([(x, 2 + y), (x + 12, 1 + y), (x + 22, 3 + y)], 1), hexc('c8f4f0'), .7, lit=False) for x, y in zip(r.uniform(90, 330, 16), r.uniform(14, 24, 16))]
    for y, c in ((38, '4a6a9a'), (74, 'c86a4a')): bar_(s, 34, y, 142, y + 4, '9a6e48'); bar_(s, 36, y - 7, 140, y, 'f2ece0'); bar_(s, 60, y - 8, 140, y - 1, c); bar_(s, 38, y - 10, 58, y - 5, 'fbf8ee')
    [bar_(s, x, 18, x + 3, 96, '7a5434') for x in (32, 141)]; [bar_(s, 141, y, 154, y + 1.6, '7a5434') for y in range(30, 92, 10)]; bar_(s, 153, 26, 155, 96, '7a5434'); s.fill(s.disc(50, 25, 4.4), hexc('6a4430')); vest(s, 164, 40, 1.4); vest(s, 176, 42, 1.4); bar_(s, 160, 38, 182, 39.4, '8a7a64')
    bar_(s, 244, 74, 330, 78, 'b8865a'); [bar_(s, x, 78, x + 3, 98, '7a5434') for x in (250, 322)]; bar_(s, 262, 69, 290, 74, '6a7a80'); line_(s, [(252, 66), (326, 72)], 2, 'dce8ee'); line_(s, [(314, 71), (330, 73)], 3, '2a2a34'); bar_(s, 300, 62, 309, 74, 'e8e0cc'); [bar_(s, 350 + i * 12, 30, 351.4 + i * 12, 36, '8a7a64') for i in range(3)]; poly_(s, [(344, 36), (368, 36), (372, 72), (340, 72)], '2c3f66'); bar_(s, 355, 36, 357, 72, 'c8d0dc', .7); return s
@scene
def voy_cabinh():
    """오른쪽 선실: 상자를 이어 붙인 짧은 침대, 벽에 붙은 사탕 봉투, 창가의 검은 돌"""
    s = shipin(5491, wall='7c7480'); s.t = dict(s.t, amb=.84); porthole(s, 246, 30, 13, ('a4dce8', '3c9cac'), .9); bar_(s, 60, 74, 172, 80, '9a6e48'); bar_(s, 62, 64, 170, 74, 'f4f0e8'); bar_(s, 90, 63, 170, 73, '3a3c4a'); bar_(s, 64, 58, 88, 66, 'ffffff'); [bar_(s, x, 80, x + 3, 96, '7a5434') for x in (62, 166)]; boxm(s, 173, 96, 34, 24, 'b88a54'); cat(s, 190, 71, 1.9, '3a3a42', 1, True)
    bar_(s, 116, 26, 132, 44, 'fbf4dc'); ktext(s, '두 개', 118, 28, .5, '7a4a3a'); bar_(s, 120, 38, 128, 39, 'b8a080'); s.fill(s.rect(122, 24, 126, 28), hexc('e86a5a')); bar_(s, 226, 46, 268, 49, 'a87c50'); s.fill(ell(s, 247, 44, 5, 3), hexc('16161c')); s.fill(ell(s, 245.4, 43, 1.4, .8), hexc('6a7080')); tcup(s, 262, 46, .7)
    poly_(s, [(306, 26), (334, 26), (340, 78), (300, 78)], '1c1c26'); poly_(s, [(316, 26), (324, 26), (326, 78), (314, 78)], 'f4f2f0'); bar_(s, 319, 20, 321, 26, '8a7a64'); bar_(s, 352, 74, 388, 96, '8a6a48'); bar_(s, 352, 74, 388, 77, 'b89068'); r = rnd(5492); [bar_(s, 355 + i * 6, 68 + (i % 2), 359 + i * 6, 74, c) for i, c in enumerate(('e8e0cc', 'd86a5a', '6a9ac0', 'f0d060', '7ab07a'))]; return s
@scene
def voy_bridge():
    """조타실: 큰 키, 나침반, 규칙이 는 까만 칠판, 순번 114번"""
    s = shipin(5501, wall='d8ccb4'); s.t = dict(s.t, amb=.98, ambc=(1.02, 1.0, .96)); bar_(s, 96, 12, 316, 46, '5a4a3c'); s.fill(s.rect(100, 15, 312, 43), s.vgrad([(15, hexc('7cc8e0')), (30, hexc('d8ecdc')), (31, hexc('3cb0b0')), (43, hexc('1c8090'))]), lit=False); m = (s.Y > 29 - 5 * (.5 + .5 * np.sin(s.X / 30))) & (s.Y < 31.6) & s.rect(100, 15, 312, 43); s.fill(m, hexc('d0a070'), lit=False); r = rnd(5502)
    [bar_(s, x, y - 2, x + w, y, c, 1, False) for x, y, w, c in zip(r.uniform(104, 300, 12), r.uniform(33, 41, 12), r.uniform(6, 12, 12), ['a84a3c', '3c5a8a', 'f0e8d8', '4a7a5c'] * 3)]; [bar_(s, x, 12, x + 3, 46, '5a4a3c') for x in (168, 241)]; s.lamps.append((206, 30, 160, hexc('fff4d8'), .35))
    bar_(s, 92, 58, 320, 63, 'a87850'); bar_(s, 96, 63, 316, 84, '7a5438'); s.fill(ell(s, 262, 57, 11, 4), hexc('c8a050')); s.fill(ell(s, 262, 55.6, 9, 3), hexc('f4f0e0')); line_(s, [(256, 56.6), (268, 54.6)], 1, 'd84030'); bar_(s, 120, 50, 146, 58, '3a4248'); s.glowfill(s.rect(123, 52, 133, 56), hexc('9cf0b0'), .7)
    s.fill(np.abs(np.hypot(s.X - 200, s.Y - 60) - 17) < 1.8, hexc('8a5430')); [line_(s, [(200, 60), (200 + 22 * np.cos(a), 60 + 22 * np.sin(a))], 2, 'a86a3c') for a in np.arange(0, 6.28, .785)]; s.fill(s.disc(200, 60, 4), hexc('d8b050'))
    bar_(s, 330, 10, 396, 72, '6a4a30'); bar_(s, 333, 13, 393, 69, '22362e'); ktext(s, '항해 규칙', 340, 14, .66, 'fbfff8'); [bar_(s, 338, 30 + i * 7, 338 + w, 31.4 + i * 7, 'd4e4d8', .85) for i, w in enumerate((44, 36, 30, 40, 26))]; bar_(s, 20, 20, 70, 48, 'fbf6e4'); num(s, '114', 27, 26, 3.0, 'c83a2c') if False else ktext(s, '114번', 24, 26, .92, 'c83a2c'); bar_(s, 352, 72, 366, 74, 'fbfbf4'); return s
@scene
def voy_mast():
    """망루: 까마득한 아래로 배와 바다. 창대에 널린 양말 세 짝"""
    s = Scene('vd', 5511); s.t = dict(s.t, sea=('1a8c9c', '2ca4a8', 'f4fff0')); s.fill(ONE(), s.vgrad([(0, hexc('90d4e0')), (14, hexc('5cc4c4')), (H, hexc('0c6a84'))]), lit=False); s.fill((s.noise(18, 3, 2, seed=5512) > .6), hexc('7cd8d0'), .4, lit=False); t = 10 - 6 * np.abs(np.sin(s.X / 40)); s.fill((s.Y > t) & (s.Y < 13), hexc('d8a878')); fleet(s, 20, 12, 5513, 10, 16, .3); fleet(s, 32, 9, 5514, 16, 24, .15); fleet(s, 50, 6, 5515, 26, 36, 0)
    poly_(s, [(110, H), (128, 68), (300, 68), (330, H)], '8a6248'); [bar_(s, x, 70, x + 5, 76, ORG) for x in range(136, 300, 22)]; [s.fill(s.line([(205 + k * 16, 68), (205 + k * 22, H)]) & s.poly([(110, H), (128, 68), (300, 68), (330, H)]), hexc('6a4836'), .8) for k in range(-6, 7)]
    bar_(s, 200, 60, 208, H, '9a7a54'); poly_(s, [(158, 84), (250, 84), (244, 98), (164, 98)], 'e8dcc0'); bar_(s, 156, 81, 252, 85, 'b89a70'); yuan(s, 184, 86, 7.0); poly_(s, [(158, 84), (250, 84), (244, 98), (164, 98)], 'e8dcc0'); [bar_(s, x, 85, x + 1, 98, 'b8a480') for x in range(168, 246, 9)]; bar_(s, 156, 81, 252, 85, 'b89a70'); cat(s, 226, 81, 1.6, '3a3a42', -1)
    line_(s, [(252, 78), (352, 22)], 2.4, '8a6a48'); poly_(s, [(350, 24), (364, 14), (356, 28)], 'dce8ee'); poly_(s, [(346, 26), (336, 38), (344, 36), (342, 46), (351, 30)], 'd83a3a')
    for x, y, c in ((272, 67, 'f8f4e8'), (290, 57, 'f0c04a'), (308, 47, 'f8f4e8')): poly_(s, [(x, y), (x + 6, y - 3), (x + 7, y + 11), (x + 12, y + 14), (x + 10, y + 18), (x + 1, y + 14)], c); bar_(s, x, y, x + 6, y + 2, 'c84a4a')
    [gull(s, x, y, 1.4) for x, y in ((70, 40), (44, 60), (378, 58))]; return s
@scene
def voy_bow():
    """뱃머리: 흰 페인트로 쓴 이름, 밧줄에 매달린 붓과 통, 구경하는 옆 배"""
    s = Scene('vd', 5521); s.sky(horizon=40, cloud_y=(6, 18)); t = 40 - 7 * np.abs(np.sin(s.X / 50)); s.fill((s.Y > t) & (s.Y < 42), hexc('d8ac7c')); water(s, 41, H, 5522, .9); fleet(s, 46, 10, 5523, 12, 22, .4, 180, W); freighter(s, 336, 78, 96, -1, .05, False, True, False)
    hull = poly_(s, [(0, 0), (0, H), (112, H), (196, 14), (206, 2), (200, 0)], HULL); s.fill(hull & (s.noise(12, 7, 2, seed=5524) > .57), hexc(RUST), .8); s.fill(hull & (s.X - 112 > (H - s.Y) * .955 - 9), hexc('5a2a26'), .8); [s.fill(hull & (np.abs(s.Y - y) < .6), hexc('5a2a26'), .6) for y in (30, 58, 86)]
    [poly_(s, p, 'fdfbf2') for p in ([(0, 30), (52, 28), (53, 36), (0, 38)], [(112, 24), (121, 24), (119, 58), (110, 58)], [(0, 66), (20, 65), (20, 72), (0, 73)])]; [line_(s, [(x, y), (x + 1, y + h)], 1, 'fdfbf2') for x, y, h in ((14, 38, 9), (40, 36, 13), (113, 58, 9), (117, 58, 5), (10, 73, 6))]
    rope(s, [(142, 0), (144, 40)], 2); rope(s, [(160, 0), (158, 40)], 2); tae(s, 151, 56, 5.2); bar_(s, 138, 44, 166, 46, 'b88a54'); bar_(s, 168, 48, 178, 58, 'e4e4de'); line_(s, [(173, 48), (172, 0)], 1, 'd8b890'); fish = rnd(5525); [s.fill(ell(s, x, y, 3, 1), hexc('124a5c'), .7, lit=False) for x, y in zip(fish.uniform(130, 200, 14), fish.uniform(84, 100, 14))]; [gull(s, x, y, 1.1) for x, y in ((250, 12), (276, 20))]; return s
@scene
def voy_boat():
    """빵 배: 난간까지 줄을 타고 올라오는 바구니, 노 젓는 누나와 소리치는 동생"""
    s = Scene('vd', 5531); s.sky(horizon=30, cloud_y=(4, 12)); t = 30 - 6 * np.abs(np.sin(s.X / 44 + 1)); s.fill((s.Y > t) & (s.Y < 32), hexc('d8ac7c')); water(s, 31, H, 5532, .9); fleet(s, 36, 11, 5533, 12, 22, .4); fleet(s, 46, 5, 5534, 26, 36, .15, 120, W)
    hull = s.poly([(100, 82), (112, 92), (238, 92), (258, 78), (246, 81), (108, 81)]); s.fill(hull, hexc('e0a03c')); s.fill(hull & (s.Y < 84), hexc('3c8ac0')); r = rnd(5535); fig(s, 128, 86, 5.0, hair='2a1e1c', coat='c8486a', legs='3a4a6a', skin='a8744c'); fig(s, 226, 85, 4.2, hair='2a1e1c', coat='f0c84a', legs='6a4a3a', skin='a8744c', arm='up'); line_(s, [(134, 66), (92, 96)], 2, '8a5a34'); s.fill(hull & (s.Y > 81), hexc('e0a03c')); s.fill(hull & (s.Y < 84), hexc('3c8ac0')); bar_(s, 146, 72, 212, 82, 'a87444'); [s.fill(np.abs(np.hypot(s.X - x, s.Y - y) - 3) < 1.3, hexc(('d8964a', 'e8b060')[i % 2])) for i, (x, y) in enumerate(((152, 70), (160, 69), (168, 70), (156, 64), (164, 63)))]; [s.fill(s.disc(x, y, 2.4), hexc('6a3a6a')) for x, y in ((180, 71), (185, 70), (190, 71), (183, 67))]; [s.fill(ell(s, x, 71, 2, 2.6), hexc('fbf6ea')) for x in (198, 203, 208)]
    side = poly_(s, [(296, 0), (W, 0), (W, H), (322, H)], HULL); s.fill(side & (s.noise(10, 7, 2, seed=5536) > .57), hexc(RUST), .8); bar_(s, 290, 0, W, 4, 'ece2cc'); [vest(s, x, 5, 1.6) for x in (316, 344, 372, 400)]; line_(s, [(278, 0), (276, 40)], 1, 'e8dcc0'); poly_(s, [(264, 40), (290, 40), (286, 54), (268, 54)], 'b88a4c'); s.fill(np.abs(np.hypot(s.X - 277, (s.Y - 40) * .7) - 10) < .9, hexc('8a6434')); [s.fill(np.abs(np.hypot(s.X - x, s.Y - 38) - 2.6) < 1.2, hexc('d8964a')) for x in (271, 278, 284)]; return s
@scene
def voy_suez():
    """저녁 운하: 모래 위를 가는 배, 나란히 달리는 트럭과 두 팔을 흔드는 사람"""
    s = Scene('ve', 5541); s.sky(horizon=42, cloud_y=(8, 24)); s.glowfill(s.disc(330, 40, 9) & (s.Y < 44), hexc('ffe8b0'), 1.1); dunes(s, 46, 5542, 'c8845c', 7, .3); s.fill(s.rect(0, 48, W, 70), hexc('b87850')); s.fill(s.rect(0, 48, W, 70) & (s.noise(24, 2, 2, seed=5543) > .6), hexc('d89868'), .6); [(bar_(s, x, 32, x + 1.4, 52, '4a3444'), s.glowfill(s.disc(x + .7, 31, 2), hexc('ffe8b0'), 1.1), s.lamps.append((x, 32, 40, hexc('ffd890'), .6))) for x in range(16, W, 56)]
    truck(s, 100, 66, 1.35, 1, 'c8b48c'); mesha(s, 82, 52, 3.3, arm='up'); naser(s, 98, 52, 3.2); eze(s, 113, 52, 3.2); water(s, 70, 92, 5544, .9); r = rnd(5545); [s.fill(ell(s, 62 - i * 13, 65 - i * 1.4, 7 - i * .8, 3), hexc('e8b890'), .5 - i * .08, lit=False) for i in range(6)]
    wdeck(s, 88, 5546); vrail(s, 91, 0, W, 15, 14, (5, 6, 7)); hs(s, 158, 102, 6.6); asl(s, 312, 103, 6.8, arm='up'); han(s, 262, 103, 7.2); tae(s, 230, 103, 6.9); return s
@scene
def voy_twin():
    """지중해의 밤: 모루 위에 나란히 놓인 푸른 줄의 장검과 골무. 두건을 벗은 대장장이"""
    s = Scene('vn', 5551); s.sky(horizon=46, cloud_y=(10, 24)); water(s, 48, 66, 5552, .7); moon(s, 326, 16, 8) if False else s.glowfill(s.disc(326, 16, 8), hexc('f0f4ff'), .9); [s.fill(ell(s, 326 + a, 52 + i * 3, 12 - i * 2, .7), hexc('e8f0ff'), .7, lit=False) for i, a in enumerate((0, 3, -4, 2))]; wdeck(s, 64, 5553); vrail(s, 67, 0, W, 13, 13, (6,))
    brazier(s, 118, 98, 1.0); s.lamps += [(206, 70, 120, hexc('90d4ff'), .8)]; poly_(s, [(168, 80), (246, 80), (236, 88), (222, 90), (222, 98), (192, 98), (192, 90), (178, 88)], '4a525c'); bar_(s, 166, 78, 248, 81, '7c8894'); line_(s, [(172, 75), (232, 73)], 3, 'e8f2f8'); s.glowfill(s.line([(174, 74), (230, 72.4)], 1), hexc('70d0ff'), .9); line_(s, [(160, 76), (173, 75)], 3, '2a2a34'); bar_(s, 171.6, 71, 174, 79, 'c8a050'); s.glowfill(s.rect(238, 71, 243, 77), hexc('a8e4ff'), .45); s.fill(s.rect(238, 71, 243, 72.6), hexc('ffffff'))
    fig(s, 140, 100, 7.2, hair='4a4644', coat='6a5040', legs='2a2a30'); s.fill(s.rect(134, 34, 146, 38), hexc('f0d8c4')); s.fill(s.poly([(132, 45), (149, 45), (141, 55)]), hexc('a8a4a0')); tae(s, 272, 101, 7.3); han(s, 304, 101, 7.7); hs(s, 356, 100, 6.8); yuan(s, 384, 100, 6.7); eri(s, 40, 101, 6.6, 'open'); return s

# ================================================================ 도버: 바깥
def hung(s, x, y, k, t, c='8a9aa0', a=.55):
    """안개 속 허공에 기운 채 매달린 배"""
    p = lambda u, v: (x + (u * np.cos(t) - v * np.sin(t)) * k, y + (u * np.sin(t) + v * np.cos(t)) * k); poly_(s, [p(-20, -4), p(20, -5), p(15, 4), p(-17, 4)], c, a, False); poly_(s, [p(-10, -12), p(4, -12), p(6, -4), p(-12, -4)], c, a * .9, False); line_(s, [p(-3, -12), p(-3, -22)], 1, c, a, False)
def fortwall(s, x0, x1, y0, y1):
    """강철 벽"""
    m = s.rect(x0, y0, x1, y1); s.fill(m, s.vgrad([(y0, hexc('7c8a92')), (y1, hexc('56646c'))])); s.fill(m & (s.X.astype(int) % 26 == 3), hexc('3c4850'), .8); s.fill(m & (s.X.astype(int) % 26 == 7) & (s.Y.astype(int) % 8 == 2), hexc('a8b4b8'), .9); s.fill(m & (s.noise(5, 20, 2, seed=int(x0) + 9) > .62), hexc('8a5a44'), .5); bar_(s, x0, y0, x1, y0 + 2, 'b4c0c4')
@scene
def voy_base():
    """절벽 위의 기지: 하늘까지 선 안개, 부서지다 만 파도, 허공에 기운 배들. 벽에 줄지어 놓인 공책"""
    s = Scene('vg', 5601); s.sky(horizon=50, cloud_y=(4, 18)); mistwall(s, 8, 74, 0, 262, 5602); [hung(s, x, y, k, t) for x, y, k, t in ((52, 32, .8, .4), (110, 24, .6, -.3), (158, 38, .9, .22), (214, 26, .7, -.5), (84, 50, .5, .1), (236, 46, .5, .5))]; water(s, 72, H, 5603, .5); stopwave(s, 60, 90, 44, 44); stopwave(s, 150, 88, 36, 34); stopwave(s, 226, 84, 24, 22)
    c = s.poly([(262, H), (276, 78), (288, 74), (300, 62), (W, 58), (W, H)]); s.fill(c, hexc('eceae0')); s.fill(c & (s.noise(4, 18, 2, seed=5604) > .58), hexc('bcbcb0'), .9); poly_(s, [(296, 66), (302, 60), (W, 56), (W, 62)], '7a8a60'); fortwall(s, 338, W, 20, 60); bar_(s, 344, 48, W, 50, '9a7a54'); [bar_(s, 347 + i * 4, 40 + (i % 3), 350 + i * 4, 48, ('8a4a3a', '3a5a7a', '5a6a44', 'b89a5a')[i % 4]) for i in range(16)]; bar_(s, 354, 27, 364, 34, 'fbf4dc'); kata(s, 322, 63, 4.6)
    ver(s, 384, 100, 5.2); tae(s, 300, 100, 5.4); han(s, 322, 100, 5.6); hs(s, 352, 100, 5.0); drops(s, 40, (262, 0, W, 50), 5605, 'eef4f4', .6); return s
@scene
def voy_watch():
    """관측실: 의자 하나, 벽 가득한 20년 치 공책, 6시를 가리키는 시계"""
    s = Scene('vh', 5611); s.t = dict(s.t, amb=.72); s.fill(ONE(), hexc('5c5a56')); s.fill(s.rect(0, 0, W, 70), s.vgrad([(0, hexc('44464a')), (70, hexc('74706a'))])); s.fill(s.rect(0, 70, W, H), hexc('4c4238')); [s.fill(s.line([(205 + k * 26, 70), (205 + k * 60, H)]) & (s.Y > 70), hexc('342c26'), .8) for k in range(-14, 15)]
    r = rnd(5612)
    for y in (22, 38, 54, 70): bar_(s, 0, y, 128, y + 2, '8a6a48'); [bar_(s, 2 + i * 4, y - r.uniform(9, 12), 5 + i * 4, y, ('8a4a3a', '3a5a7a', '5a6a44', 'b89a5a', '6a4a6a')[int(r.integers(5))]) for i in range(31)]
    bar_(s, 156, 12, 292, 54, '30383e'); s.fill(s.rect(160, 16, 288, 50), hexc('8a9aa4'), lit=False); s.fill(s.rect(160, 16, 288, 50) & (s.noise(12, 30, 3, seed=5613) > .54), hexc('b8c4ca'), lit=False); drops(s, 60, (160, 16, 288, 50), 5614, 'e8f0f2', .9); [hung(s, x, y, .5, t, '6a7a84', .7) for x, y, t in ((190, 32, .3), (246, 26, -.4))]; bar_(s, 223, 12, 226, 54, '30383e'); s.lamps += [(224, 34, 130, hexc('c8d8e0'), .5), (330, 30, 110, hexc('ffcc80'), 1.0)]
    s.fill(s.disc(330, 26, 9), hexc('f0ead8')); s.fill(np.abs(np.hypot(s.X - 330, s.Y - 26) - 9) < 1, hexc('4a3a2c')); line_(s, [(330, 26), (330, 19)], 1, INK); line_(s, [(330, 26), (330, 31)], 2, INK); bar_(s, 360, 22, 362, 32, '4a3a2c'); [s.fill(s.disc(a, 42, 4.4), hexc('16181c')) for a in (357, 366)]; line_(s, [(357, 38), (361, 30), (366, 38)], 1, '2a2a2c')
    bar_(s, 166, 68, 226, 71, '8a6a48'); poly_(s, [(176, 66), (196, 65), (198, 68), (174, 68)], 'f8f2e0'); line_(s, [(200, 67), (212, 64)], 1.4, 'e0b040'); bar_(s, 200, 56, 214, 67, '3a4a44'); s.glowfill(s.rect(203, 59, 208, 62), hexc('9cf0b0'), .7)
    bar_(s, 262, 76, 284, 79, '9a7048'); bar_(s, 262, 58, 265, 78, '9a7048'); [bar_(s, x, 79, x + 2, 97, '7a5434') for x in (263, 281)]; kata(s, 318, 100, 7.2); tae(s, 238, 101, 7.4); return s
@scene
def voy_pier():
    """방파제 끝: 규정집을 깔고 앉은 사람, 100미터 앞에서 멎은 안개"""
    s = Scene('vh', 5621); s.t = dict(s.t, amb=.74, sky=[(0, '2a3a50'), (40, '56687a'), (70, '94989c'), (90, 'c0b0a4')]); s.sky(horizon=48, cloud_y=(6, 20)); mistwall(s, 2, 62, 0, 200, 5622, 'b8c4ca'); [hung(s, x, y, .7, t, '6c7c86', .5) for x, y, t in ((44, 28, .3), (128, 20, -.3))]; water(s, 58, H, 5623, .4); stopwave(s, 40, 76, 30, 28, 1, '4a7480')
    poly_(s, [(130, 86), (W, 72), (W, H), (120, H)], '8a8880'); poly_(s, [(130, 86), (W, 72), (W, 76), (130, 90)], 'b4b2a8'); [line_(s, [(x, 84 - (x - 150) * .05), (x - 8, H)], 1, '64625c') for x in range(170, W, 38)]; bar_(s, 368, 34, 371, 76, '3a4048'); s.glowfill(s.disc(369.5, 33, 3.4), hexc('ffe0a0'), 1.1); s.lamps += [(369, 36, 150, hexc('ffcc80'), 1.2)]
    bar_(s, 216, 85, 262, 91, '3a4a7a'); bar_(s, 217, 86.4, 260, 90, 'f0e8d4'); ver(s, 232, 92, 6.8); s.fill(s.rect(222, 78, 243, 93), hexc('6a6c74')); poly_(s, [(228, 78), (250, 80), (250, 92), (244, 92), (243, 85), (228, 85)], '4a4c54'); poly_(s, [(192, 90), (206, 86), (214, 90), (200, 95)], 'f8f2e0'); s.fill(s.disc(250, 71, 2.6), hexc('e0c060')); han(s, 296, 98, 7.7); return s
@scene
def voy_radio():
    """통신실의 밤: 전원을 안 꽂은 나무 라디오 하나가 켜져 있다"""
    s = Scene('vh', 5631); s.fill(ONE(), hexc('4c4a48')); s.fill(s.rect(0, 0, W, 72), s.vgrad([(0, hexc('34363a')), (72, hexc('605c56'))])); s.fill(s.rect(0, 72, W, H), hexc('40362e')); [bar_(s, x, 10, x + 44, 56, '3a444a') for x in (18, 66)]; r = rnd(5632); [s.fill(s.disc(x, y, 2.4), hexc('8a9490')) for x in range(26, 108, 12) for y in (20, 32)]; [bar_(s, x, 42, x + 8, 48, '20282c') for x in range(22, 106, 12)]
    bar_(s, 130, 74, 306, 78, '8a6240'); bar_(s, 136, 78, 300, 96, '5c402a'); poly_(s, [(172, 74), (172, 40), (180, 30), (256, 30), (264, 40), (264, 74)], '9a5e34'); poly_(s, [(176, 72), (176, 42), (182, 34), (254, 34), (260, 42), (260, 72)], 'b87840'); s.glowfill(s.rect(186, 40, 250, 52), hexc('ffd880'), .9); [bar_(s, x, 42, x + 1, 50, '7a4a24', 1, False) for x in range(190, 250, 6)]; bar_(s, 222, 40, 223.4, 52, 'e03a2a', 1, False); s.fill(ell(s, 218, 63, 18, 8), hexc('6a4024')); [bar_(s, 202, y, 234, y + 1, 'c89050', .8) for y in (58, 61, 64, 67)]; [s.fill(s.disc(x, 62, 4), hexc('4a2c18')) for x in (188, 248)]
    s.lamps += [(218, 46, 170, hexc('ffc870'), 1.4)]; line_(s, [(264, 70), (280, 78), (286, 92), (300, 95), (316, 93)], 1.4, '1c1a1a'); bar_(s, 316, 90, 324, 97, '2a2624'); [bar_(s, 324, y, 329, y + 1, 'd8d0b8') for y in (91, 95)]; s.fill(s.rect(338, 60, 350, 68), hexc('d8d4c8')); [bar_(s, x, 62, x + 1.4, 66, '30302c') for x in (341, 346)]
    [s.fill((np.abs(np.hypot(s.X - 218, s.Y - 46) - q) < .7) & (s.Y < 40) & (np.abs(s.X - 218) < q * .7), hexc('ffe8a8'), .5 - q * .004, lit=False) for q in (44, 56, 68)]; tae(s, 116, 101, 7.4); kata(s, 370, 101, 7.2); return s
@scene
def voy_laundry():
    """세탁실: 바닥의 젖은 맨발 자국, 각 잡아 갠 마흔 명 치 빨래"""
    s = Scene('vh', 5641); s.t = dict(s.t, amb=.80, ambc=(.98, 1.0, 1.02)); s.fill(ONE(), hexc('8a9698')); s.fill(s.rect(0, 0, W, 68) & ((s.X.astype(int) % 14 == 0) | (s.Y.astype(int) % 10 == 0)), hexc('6c787c'), .6); s.fill(s.rect(0, 68, W, H), hexc('6a7272')); s.fill(s.rect(0, 68, W, H) & (s.noise(26, 2, 2, seed=5642) > .58), hexc('a0b0b0'), .5); tube(s, 60, 150, 4, 1.0); tube(s, 250, 340, 4, 1.0)
    for x in (24, 66, 108): bar_(s, x, 34, x + 38, 72, 'dce0dc'); bar_(s, x, 34, x + 38, 40, 'b4bcba'); s.fill(s.disc(x + 19, 56, 11), hexc('8a9698')); s.fill(s.disc(x + 19, 56, 8.6), hexc('2c4450')); s.fill(ell(s, x + 16, 52, 3, 2), hexc('a8c8d0'), .8)
    bar_(s, 170, 62, 372, 66, 'a8845c'); [bar_(s, x, 66, x + 3, 92, '7a5c3c') for x in (174, 364)]; r = rnd(5643)
    for i in range(8): x = 176 + i * 24; n = 5 + int(r.integers(4)); [(bar_(s, x, 62 - (j + 1) * 4, x + 20, 62 - j * 4 - .6, ('2c3c5c', 'f4f0e6', '8a9468', 'c8c0b0', '3c4c6c')[int(r.integers(5))])) for j in range(n)]
    s.fill(s.disc(186, 62 - 27, 1.3), hexc('f0d060')); [barefoot(s, 190 + i * 27, 80 + (i % 2) * 12, 1.7, 1, 'cfeaf2', .85) for i in range(7)]; han(s, 150, 101, 7.8); cat(s, 390, 96, 1.6, '3a3a42', -1); return s
@scene
def voy_wall():
    """새벽의 강철 벽 밑: 벽 위의 등불 하나, 까마득한 쇠, 작은 배"""
    s = Scene('vh', 5651); s.sky(horizon=60, cloud_y=(4, 16)); mistwall(s, -8, 40, 0, W, 5652, '8a9aa4'); fortwall(s, 0, W, 16, 78); [bar_(s, x, 10, x + 14, 18, '6a7880') for x in range(4, W, 28)]; [bar_(s, x, 18, x + 3, 78, '8c9aa2', .7) for x in (128, 276)]; bar_(s, 140, 30, 268, 78, '4a565e'); s.fill(s.rect(140, 30, 268, 78) & (s.Y.astype(int) % 9 == 0), hexc('2c363e')); ktext(s, '제8조', 180, 38, 1.1, 'c8a850')
    s.glowfill(s.disc(204, 9, 3.4), hexc('ffe8b0'), 1.3); s.lamps += [(204, 10, 170, hexc('ffd890'), 1.4)]; kata(s, 190, 17, 2.0); water(s, 78, H, 5653, .5); fog(s, 80, 8, .6, 5654, 'a8b8c0'); freighter(s, 206, 96, 150, 1, 0, True, True, False); s.lamps.append((150, 74, 60, hexc('ffd890'), .7)); s.glowfill(s.disc(214, 45, 1.8), hexc('ffe0a0'), 1.0); return s
@scene
def voy_sea():
    """안개 안쪽의 바다: 하얀 방향들, 뱃머리의 하얀 머리, 책장처럼 일어선 물결"""
    s = Scene('vf', 5661); s.fill(ONE(), s.vgrad([(0, hexc('d4e0e2')), (60, hexc('eef2f0')), (H, hexc('b4c8ce'))]), lit=False); s.fill((s.noise(40, 10, 3, seed=5662) > .55), hexc('fbfdfc'), .7, lit=False); s.fill((s.noise(30, 8, 3, seed=5663) > .62), hexc('bccace'), .6, lit=False)
    for i in range(12):
        x = (i * 71) % 420 - 10; y = 44 + (i * 17) % 44; w = 26 + i % 4 * 8; m = s.poly([(x, y), (x + w * .5, y - 12 - i % 3 * 4), (x + w, y - 4), (x + w * .6, y + 2)]); s.fill(m, hexc('f8f6ec'), .95, lit=False); s.fill(m & (np.abs((s.Y - y) + (s.X - x) * .2) % 4 < 1), hexc('9ab0b8'), .7, lit=False)
    [hung(s, x, y, k, t, '9aacb2', .6) for x, y, k, t in ((66, 26, .9, .4), (330, 20, 1.1, -.35), (380, 48, .6, .2))]; s.fill(s.rect(0, 80, W, H), hexc('9cb8c0'), .7, lit=False); drops(s, 160, (0, 0, W, 90), 5664, 'ffffff', .9); r = rnd(5665); [s.fill(s.rect(x, y, x + a, y + 1), hexc('f4fafa'), .8, lit=False) for x, y, a in zip(r.uniform(0, W, 40), r.uniform(82, H, 40), r.uniform(6, 26, 40))]
    freighter(s, 190, 107, 290, 1, 0, True, False, False); s.glowfill(s.rect(74, 41, 127, 50.6), hexc('ffe4a8'), .45); fig(s, 100, 63, 2.8, **TAE); bar_(s, 69, 50.8, 132, 66, 'f0e8d6'); s.fill((np.abs(np.hypot(s.X - 100, s.Y - 52) - 5) < 1), hexc('8a5430')); han(s, 312, 61, 4.6); fog(s, 98, 7, .75, 5666, 'f0f6f6'); return s
@scene
def voy_hang():
    """물 위 15미터에 뜬 하얀 여객선. 난간의 사람들, 빈손을 뻗은 붉은 목도리의 할머니"""
    s = Scene('vf', 5671); s.fill(ONE(), s.vgrad([(0, hexc('c4d4d8')), (70, hexc('e4ecec')), (H, hexc('a8bec6'))]), lit=False); s.fill((s.noise(40, 12, 3, seed=5672) > .56), hexc('f8fbfa'), .7, lit=False); liner(s, 206, 66, 224, .03); s.fill(s.rect(118, 48, 186, 58), hexc('f4f6f4')); ktext(s, '화이트 클리프', 118, 47, .72, '2c4a78')
    fig(s, 248, 35, 1.9, hair='f0ece4', coat='7a5a9a'); line_(s, [(250, 23), (259, 21)], 2, '7a5a9a'); s.fill(s.disc(260, 21, 1.2), hexc('e6c6ac')); poly_(s, [(246, 21), (250, 23), (240, 25), (228, 20), (236, 19)], 'e03030', 1, False); vest(s, 243, 23, .9); s.fill(ell(s, 206, 88, 170, 7), hexc('88a0aa'), .8, lit=False); water_ = rnd(5673); [s.fill(s.rect(x, y, x + a, y + 1), hexc('eef6f6'), .8, lit=False) for x, y, a in zip(water_.uniform(0, W, 60), water_.uniform(82, H, 60), water_.uniform(6, 28, 60))]
    [s.fill(s.rect(x, y, x + 1, y + 3), hexc('ffffff'), .95, lit=False) for x, y in zip(water_.uniform(60, 350, 90), water_.uniform(66, 90, 90))]; freighter(s, 200, 99, 78, 1, 0, True, False, False); return s

# ================================================================ 도버: 안쪽. 2007년 6월 16일 오후 4시 12분
def june16(seed, hy=52, cl=((66, 12, 26), (150, 18, 30), (250, 9, 24), (330, 16, 22)), gl=((96, 24, 1.2), (128, 16, 1.0), (170, 26, 1.1), (206, 14, .9), (236, 22, 1.2), (288, 18, 1.0), (306, 28, .9), (352, 24, 1.1), (30, 20, 1.0))):
    """구름 네 개, 갈매기 아홉 마리. 하나도 안 움직인다"""
    s = Scene('vj', seed); s.t = dict(s.t, cloud=('94cce4', 'a4d4e8')); s.sky(horizon=hy, clouds=False); [[s.fill(ell(s, x + a * w, y + b * 4, w * c, 4 * e), hexc('ffffff'), .96, lit=False) for a, b, c, e in ((0, 0, .6, 1), (-.5, .5, .42, .7), (.5, .4, .46, .8), (.1, -.7, .34, .8))] for x, y, w in cl]; [gull(s, x, y, k) for x, y, k in gl]; return s
def sidesun(s, k=.5): s.lamps += [(430, 10, 300, hexc('ffd888'), k * .55)]
def sitters(s, spots, seed=1):
    """앉아서 멎은 사람들"""
    r = rnd(seed); cs = ('d86a4a', '4a7ab0', 'e0b850', '7a9a6a', 'c890a0', 'f0e8d8', '6a5a8a')
    for x, y, k in spots: c = cs[int(r.integers(7))]; s.fill(ell(s, x, y - 1.5 * k, 2.3 * k, 1.5 * k), hexc('4a4a5a')); poly_(s, [(x - 1.7 * k, y - 1.6 * k), (x - 1.4 * k, y - 4.8 * k), (x + 1.4 * k, y - 4.8 * k), (x + 1.7 * k, y - 1.6 * k)], c); s.fill(s.disc(x, y - 6 * k, 1.25 * k), hexc('e6c6ac')); s.fill(s.disc(x, y - 6.4 * k, 1.35 * k) & (s.Y < y - 6.1 * k), hexc(('2a2622', '8a6a4a', 'c8a050', 'c8c0b8')[int(r.integers(4))]))
def stairs(s, x0, y0, x1, y1, n=16, w=10):
    """절벽의 계단"""
    for i in range(n): t = i / n; x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t; bar_(s, x - w * (1 - t * .5) / 2, y, x + w * (1 - t * .5) / 2, y + 1.6, 'a89878'); bar_(s, x - w * (1 - t * .5) / 2, y + 1.6, x + w * (1 - t * .5) / 2, y + 3, '8a7a5c', .7)
@scene
def voy_cliff():
    """여름 볕의 하얀 절벽, 이처럼 난 바위, 물 위에 그대로 남은 맨발 자국"""
    s = june16(5701, 58); water(s, 58, H, 5702, .5); cliffs(s, [(196, 62), (204, 30), (228, 20), (268, 16), (330, 10), (W, 8)], 5703); s.fill(s.rect(190, 60, W, H), hexc('58a8b0'), 0); m = s.rect(0, 62, W, H); s.fill(m, s.vgrad([(62, hexc('8cd0cc')), (H, hexc('3c8ca4'))])); s.fill(m & (s.noise(40, 1.6, 2, seed=5704) > .62), hexc('c8f0e8'), .7, lit=False)
    for x, y, h, w in ((216, 70, 20, 9), (250, 74, 30, 11), (292, 72, 24, 10), (334, 78, 36, 13), (384, 76, 28, 12), (162, 80, 18, 8), (120, 74, 12, 6)): poly_(s, [(x - w, y), (x - w * .3, y - h), (x + w * .2, y - h * .9), (x + w, y)], 'ece4d0'); poly_(s, [(x + w * .1, y), (x + w * .2, y - h * .9), (x + w, y)], 'bcb094'); s.fill(ell(s, x, y, w * 1.2, 1.6), hexc('f4fffa'), .8, lit=False)
    [barefoot(s, 30 + i * 32, 95 - i * 1.6 + (i % 2) * 5, 1.9 - i * .11, -1, 'fdfffa') for i in range(8)]; cottage(s, 284, 17, .36); sidesun(s, .5); return s
@scene
def voy_conchA():
    """자갈밭에 낮게 선 등대. 밑에 다리가 있다"""
    s = june16(5711, 54); water(s, 54, 72, 5712, .5); cliffs(s, [(250, 60), (262, 26), (300, 14), (360, 8), (W, 6)], 5713); pebble(s, 70, 5714); x, y = 150, 84
    for a, b, h in ((-34, -58, 12), (-24, -40, 15), (24, 40, 15), (34, 58, 12), (-12, -20, 13), (12, 20, 13)): line_(s, [(x + a, y - 10), (x + (a + b) / 2, y - h - 6), (x + b, y + 8)], 5, 'b86a50'); line_(s, [(x + a, y - 11), (x + (a + b) / 2, y - h - 7), (x + b, y + 7)], 2, 'e8a078')
    s.fill(ell(s, x, y - 8, 40, 11), hexc('c87a5c')); s.fill(ell(s, x, y - 11, 36, 7), hexc('e8a884')); poly_(s, [(x - 24, y - 12), (x - 16, y - 58), (x + 16, y - 58), (x + 24, y - 12)], 'fbf6ea'); [poly_(s, [(x - 24 + i * 1.75, y - 12 - i * 10), (x + 24 - i * 1.75, y - 12 - i * 10), (x + 23 - i * 1.75, y - 17 - i * 10), (x - 23 + i * 1.75, y - 17 - i * 10)], 'd8503c') for i in (0, 2, 4)]; bar_(s, x - 19, y - 61, x + 19, y - 58, '4a4a4a'); s.glowfill(s.rect(x - 11, y - 72, x + 11, y - 61), hexc('fff0a0'), 1.1); [bar_(s, a, y - 72, a + 1.4, y - 61, '4a4a4a', 1, False) for a in (x - 11, x - 4, x + 3, x + 10)]; poly_(s, [(x - 14, y - 72), (x, y - 82), (x + 14, y - 72)], 'c8402c'); bar_(s, x - 5, y - 24, x + 5, y - 12, '5a86a0')
    poly_(s, [(x + 11, y - 70), (W, 30), (W, 66), (x + 11, y - 62)], 'fff6c0', .34, False); [s.fill(s.disc(x + a, y - 4, 2.4), hexc('16181c')) for a in (-10, 10)]; tae(s, 276, 101, 7.3); han(s, 316, 101, 7.7); eze(s, 366, 101, 7.0); sidesun(s, .35); return s
@scene
def voy_beach():
    """시계탑 4시 12분. 바닷가 끝에서 절벽 계단까지 멎은 피란민의 줄"""
    s = june16(5721, 50); water(s, 50, 66, 5722, .5); cliffs(s, [(214, 56), (226, 28), (262, 16), (330, 10), (W, 8)], 5723); pebble(s, 64, 5724); stairs(s, 262, 68, 330, 14, 18, 14)
    bar_(s, 46, 22, 66, 72, 'e8dcc0'); bar_(s, 43, 19, 69, 23, 'c8b48c'); poly_(s, [(44, 19), (56, 6), (68, 19)], '6a8a9a'); s.fill(s.disc(56, 33, 8), hexc('fffdf4')); s.fill(np.abs(np.hypot(s.X - 56, s.Y - 33) - 8) < 1.1, hexc('5a4a34')); line_(s, [(56, 33), (60.6, 35)], 2, INK); line_(s, [(56, 33), (61, 28.4)], 1, INK); r = rnd(5725)
    crowd(s, [(268 + i * 3.6 + r.uniform(-2, 2), 66 - i * 2.9, 1.5 - i * .045) for i in range(18)], seed=1); crowd(s, [(x, 74 + r.uniform(-1, 1), 2.3) for x in np.arange(92, 262, 8.6)], seed=2, cols=('d86a4a', '4a7ab0', 'e0b850', '7a9a6a', 'c890a0', 'f0e8d8', '6a5a8a')); crowd(s, [(x, 84 + r.uniform(-1, 1), 3.2) for x in np.arange(78, 236, 13)], seed=3, cols=('d86a4a', '4a7ab0', 'e0b850', '7a9a6a', 'c890a0', 'f0e8d8')); [boxm(s, x, 85, 7, 5, c, False) for x, c in ((96, '8a5a3a'), (150, 'a84a3c'), (206, '4a5a6a'))]
    s.fill(s.rect(128, 70, 137, 80), hexc('d8b050'), .4); [bar_(s, x, 70, x + 1, 80, 'c89a40') for x in range(128, 138, 2)]; hs(s, 262, 100, 6.8); yuan(s, 292, 100, 6.7); tae(s, 340, 101, 7.3); han(s, 384, 101, 7.7); s.glowfill(s.disc(172, 74, 1.6), hexc('fff8f0'), .2); sidesun(s, .5); return s
@scene
def voy_lance():
    """줄의 끝: 물의 기사들과 할아버지의 등 사이, 두 뼘"""
    s = june16(5731, 46, ((60, 12, 24), (170, 16, 28), (300, 10, 24), (380, 20, 20)), ((110, 14, 1.0), (134, 20, .9), (206, 10, 1.1), (240, 18, 1.0), (268, 8, .9), (340, 16, 1.0), (30, 22, 1.0), (84, 24, .8), (320, 24, .8))); water(s, 46, 62, 5732, .4); pebble(s, 60, 5733)
    [wknight(s, x, y, k, 1) for x, y, k in ((18, 72, .72), (58, 70, .7), (96, 74, .74), (134, 71, .7), (32, 84, .95), (84, 86, 1.0))]; wknight(s, 158, 97, 1.5, 1, True); oldman(s, 252, 97, 6.0); sitters(s, [], 1); crowd(s, [(x, y, k) for x, y, k in ((286, 82, 4.0), (304, 80, 3.8), (326, 82, 4.0), (346, 80, 3.8), (362, 83, 4.1), (380, 80, 3.8), (398, 82, 4.0))], seed=5, cols=('d86a4a', '4a7ab0', 'e0b850', '7a9a6a', 'c890a0', 'f0e8d8')); tae(s, 300, 101, 6.6); han(s, 384, 102, 7.4); sidesun(s, .45); return s
@scene
def voy_charge():
    """4시 13분: 바다가 소리를 낸다. 달려드는 물의 말들, 막아선 등과 황금빛 막"""
    s = june16(5741, 40, ((60, 8, 24), (300, 8, 26), (380, 14, 18)), ((250, 10, 1.4), (286, 18, 1.2), (322, 8, 1.3), (350, 20, 1.1), (200, 14, 1.2))); water(s, 40, 58, 5742, .9); pebble(s, 58, 5743); r = rnd(5744); m = (s.X < 200) & (s.Y > 54 + 6 * np.sin(s.X / 17)) & (s.Y < 92); s.fill(m, hexc('5cb0b8'), .75, lit=False); s.fill(m & (s.noise(16, 5, 3, seed=5745) > .54), hexc('eafcfa'), .85, lit=False)
    [wknight(s, x, y, k, 1) for x, y, k in ((22, 76, .95), (70, 72, .9), (112, 78, 1.0))]; wknight(s, 58, 98, 1.45, 1); wknight(s, 134, 99, 1.6, 1, True); [s.fill(s.rect(x, y, x + z, y + z), hexc('ffffff'), .95, lit=False) for x, y, z in zip(r.uniform(0, 236, 110), r.uniform(28, 98, 110), r.choice([1, 2, 2.6], 110))]
    d = np.hypot((s.X - 246) / 1.0, (s.Y - 92) / 1.7); s.fill((d < 40) & (d > 37.6) & (s.X < 262), hexc('ffd860'), .95, lit=False); s.fill((d < 38) & (s.X < 262) & (s.X > 208), hexc('ffe890'), .22, lit=False); s.lamps.append((222, 70, 80, hexc('ffd870'), .8)); asl(s, 238, 101, 6.6); tae(s, 278, 101, 7.2); han(s, 312, 101, 7.6); crowd(s, [(x, y, k) for x, y, k in ((344, 84, 4.0), (360, 81, 3.7), (376, 85, 4.1), (392, 81, 3.8), (406, 84, 4.0), (352, 72, 2.9), (370, 71, 2.8), (388, 72, 2.9))], seed=6, cols=('d86a4a', '4a7ab0', 'e0b850', '7a9a6a', 'c890a0', 'f0e8d8')); oldman(s, 352, 101, 6.0); return s
@scene
def voy_seven():
    """7분: 물에 내려앉은 하얀 여객선, 난간을 사이에 둔 할머니와 안경 쓴 어른"""
    s = june16(5751, 62, ((50, 10, 20), (380, 12, 18)), ((30, 26, 1.0), (386, 26, 1.0))); s.fill(s.rect(0, 62, W, H), s.vgrad([(62, hexc('7cc4c8')), (H, hexc('3c8ca4'))])); s.fill(s.rect(0, 62, W, H) & (s.noise(40, 1.6, 2, seed=5752) > .62), hexc('d0f4ec'), .7, lit=False)
    bar_(s, 60, 0, W, 78, 'f8f8f2'); s.fill(s.rect(60, 0, W, 78) & (s.noise(30, 3, 2, seed=5753) > .64), hexc('dce4e4'), .7); bar_(s, 60, 74, W, 90, '2c4a78'); bar_(s, 60, 88, W, 91, '8a3a34'); [(s.fill(s.disc(x, 82, 3.6), hexc('c8d4d8')), s.fill(s.disc(x, 82, 2.6), hexc('1c3048'))) for x in range(84, W, 34)]; bar_(s, 60, 0, W, 6, 'c4ccd0'); [(bar_(s, x, 12, x + 18, 24, '4a6878'), bar_(s, x + 2, 14, x + 9, 18, '9cc4cc')) for x in range(74, W, 34)]
    r = rnd(5754); crowd(s, [(x, 56, 4.2) for x in (92, 112, 136, 332, 352, 372, 396)], seed=7, cols=('d86a4a', '4a7ab0', 'e0b850', '7a9a6a', 'c890a0')); fig(s, 196, 57, 5.4, hair='f0ece4', coat='7a5a9a', legs='4a4058'); bar_(s, 189, 18, 203, 22, 'e03030'); poly_(s, [(190, 21), (180, 34), (184, 36), (195, 23)], 'e03030'); ver(s, 232, 57, 5.6); s.fill(s.disc(214, 32, 3.4), hexc('f0d060')); s.fill(s.disc(214, 32, 2.4), hexc('fffdf0')); line_(s, [(214, 32), (214, 30)], 1, INK); line_(s, [(206, 32), (222, 32)], 1.6, 'e6c6ac') if False else None
    [bar_(s, x, 40, x + 1.6, 58, 'dcd4c0') for x in range(64, W, 22)]; [bar_(s, 60, y, W, y + 1.4, 'ece4d0') for y in (40, 47, 54)]; bar_(s, 60, 57, W, 60, 'b8c0c0'); ktext(s, '화이트 클리프', 288, 60, .84, '2c4a78'); han(s, 22, 100, 7.2); fog(s, 94, 4, .3, 5755, 'ffffff'); [s.fill(np.abs(((s.X - 240) / (60 + i * 60)) ** 2 + ((s.Y - 96) / (3 + i * 2.6)) ** 2 - 1) < .1, hexc('f4fffa'), .8, lit=False) for i in range(3)]; bar_(s, 0, 94, 44, H, '9a6e50'); return s
def kroom(seed):
    """하얀 집의 부엌: 볕, 노란 창, 푸른 문, 화덕"""
    s = Scene('vj', seed); s.fill(ONE(), hexc('f4e8d0')); s.fill(s.rect(0, 0, W, 72), s.vgrad([(0, hexc('e4d4b4')), (72, hexc('fbf2dc'))])); s.fill(s.rect(0, 0, W, 72) & (s.noise(18, 12, 2, seed=seed) > .64), hexc('ead8b4'), .6); [bar_(s, x, 0, x + 6, 9, '9a7a54') for x in range(10, W, 58)]; bar_(s, 0, 7, W, 10, 'b8945c'); s.fill(s.rect(0, 72, W, H), hexc('c89a68')); [s.fill(s.line([(205 + k * 26, 72), (205 + k * 60, H)]) & (s.Y > 72), hexc('9a7048'), .8) for k in range(-14, 15)]; bar_(s, 0, 70, W, 72, 'a8845c'); s.lamps += [(340, 30, 220, hexc('ffdc8c'), .3)]; return s
@scene
def voy_kitchen():
    """부엌: 김 나는 찻잔 셋, 연필 자국이 층층이 난 문틀, 창밖의 빨랫줄"""
    s = kroom(5761); bar_(s, 232, 14, 332, 56, 'a87c4c'); s.fill(s.rect(236, 18, 328, 52), s.vgrad([(18, hexc('8cd0ec')), (40, hexc('d8f0e4'))]), lit=False); s.fill(s.rect(236, 42, 328, 52), hexc('8cb858'), lit=False); line_(s, [(240, 26), (284, 29), (326, 25)], 1, '8a7a64', 1, False); [bar_(s, x, 27 + i % 2, x + w, 27 + h, c, 1, False) for i, (x, w, h, c) in enumerate(((248, 12, 12, 'ffffff'), (264, 7, 7, 'a8d0e8'), (296, 13, 13, 'ffffff'), (312, 9, 8, 'ffffff')))]; fig(s, 282, 50, 2.5, **HAN); bar_(s, 280, 18, 282, 52, 'a87c4c'); bar_(s, 228, 55, 336, 59, 'c89a60'); [(bar_(s, x, 48, x + 6, 55, 'c0604a'), s.fill(ell(s, x + 3, 46, 5, 4), hexc('5a9a4a'))) for x in (238, 316)]
    bar_(s, 70, 8, 76, 74, 'fbf8ee'); bar_(s, 118, 8, 124, 74, 'fbf8ee'); bar_(s, 70, 8, 124, 14, 'fbf8ee'); bar_(s, 76, 14, 118, 74, '6a5a44'); s.fill(s.rect(76, 14, 118, 74), hexc('8a7454')); [bar_(s, 119, y, 119 + w, y + 1.2, '4a4a52', 1, False) for y, w in ((58, 4), (54, 4), (50.6, 4), (46.6, 4), (42.6, 4))]; bar_(s, 71.4, 26, 74.4, 34, 'b0a084'); poly_(s, [(71, 26), (73, 23), (75, 26)], '8a7a5c')
    bar_(s, 356, 34, 404, 74, '4a4244'); bar_(s, 352, 31, 408, 36, '2c282a'); s.glowfill(s.rect(366, 48, 394, 62), hexc('ff8a40'), .8); s.lamps.append((380, 54, 70, hexc('ffa050'), .8)); kettle(s, 380, 32, .9); bar_(s, 372, 0, 388, 18, '3a3436'); poly_(s, [(146, 74), (310, 74), (324, 80), (132, 80)], 'c08a54'); bar_(s, 132, 80, 324, 83, '8a5c34'); [bar_(s, x, 83, x + 4, H, '7a5030') for x in (142, 310)]; [(tcup(s, x, 78, 1.2, c), steam_(s, x, 72, 4)) for x, c in ((176, 'ffffff'), (228, 'a8d0e8'), (278, 'ffffff'))]; [(bar_(s, x, 88, x + 8, 92, c), bar_(s, x, 84, x + 4, 90, c)) for x, c in ()]; tae(s, 98, 101, 7.4); return s
@scene
def voy_yard():
    """뒷마당의 빨랫줄: 이불보와 작은 잠옷 사이, 종이로 쓴 듯 얼굴이 번진 앞치마의 사람. 일곱 살 키의 허공에 댄 손"""
    s = june16(5771, 60, ((70, 14, 26), (190, 10, 24), (330, 14, 28)), ((40, 26, 1.0), (150, 22, .9), (372, 22, 1.0))); hill = 62 - 5 * np.sin(s.X / 70 + 1); s.fill(s.Y > hill, s.vgrad([(56, hexc('a8c870')), (H, hexc('6c9a48'))])); s.fill((s.Y > hill) & (s.noise(5, 3, 2, seed=5772) > .62), hexc('c8dc88'), .7); [poly_(s, [(x - w, y), (x + w, y), (x + w * 1.1, y + h), (x - w * 1.1, y + h)], '8aa858') for x, y, w, h in ((66, 64, 9, 3), (52, 68, 11, 3.6), (34, 73, 14, 4.4), (10, 80, 18, 6))]
    cottage(s, 356, 82, 1.35); washline(s, 88, 28, 310, 26, ((44, 40, 'ffffff'), (24, 22, 'f4f8fc'), (17, 19, 'a8d4ec'), (40, 38, 'ffffff'), (9, 12, 'fbf4e0'), (26, 24, 'ffffff')), 1.9, 3); P = 'f8f2e4'; x, y, k = 214, 98, 6.6
    fig(s, x, y, k, hair='cabfa8', coat='dfe6ea', legs='e8dcc4', skin='f4ead8'); poly_(s, [(x - 1.5 * k, y - 6.2 * k), (x + 1.5 * k, y - 6.2 * k), (x + 2.0 * k, y - 2.2 * k), (x - 2.0 * k, y - 2.2 * k)], 'ffffff'); s.fill(s.disc(x, y - 8 * k, 1.2 * k) & (s.noise(5, 2, 2, seed=5773) > .5), hexc('a8a094'), .8); [bar_(s, x - 1.3 * k, y - (5.6 - i * .8) * k, x + 1.3 * k, y - (5.45 - i * .8) * k, 'b8ac98', .8) for i in range(5)]; line_(s, [(x + 1.5 * k, y - 6 * k), (x + 3.6 * k, y - 4.9 * k)], 3, 'dfe6ea'); s.fill(s.disc(x + 3.8 * k, y - 4.7 * k, 2), hexc('f4ead8')); poly_(s, [(x - 2.6 * k, y - 4.4 * k), (x - 1.9 * k, y - 4.4 * k), (x - 1.8 * k, y - 2.6 * k), (x - 1.2 * k, y - 2.3 * k), (x - 1.4 * k, y - 1.7 * k), (x - 2.6 * k, y - 2.2 * k)], 'e07a5a')
    han(s, 158, 101, 7.8); sidesun(s, .5); return s
@scene
def voy_frame():
    """문틀에 등을 댄 하얀 머리. 떠오른 연필이 새 줄을 긋는다"""
    s = kroom(5781); bar_(s, 176, 0, 186, 76, 'fdfaf0'); bar_(s, 262, 0, 272, 76, 'fdfaf0'); bar_(s, 176, 0, 272, 6, 'fdfaf0'); s.fill(s.rect(186, 6, 262, 74), s.vgrad([(6, hexc('9cd4e8')), (44, hexc('e4f0d8')), (46, hexc('9cc060')), (74, hexc('7ca848'))]), lit=False); han(s, 243, 100, 8.2); [bar_(s, 263, y, 263 + w, y + 1.4, '3a3a44', 1, False) for y, w in ((70, 7), (66, 7), (62, 7), (58, 7), (54, 7), (29, 8))]
    for i, y in enumerate((69, 65, 61, 57, 53)): [bar_(s, 276 + j * 3, y, 278 + j * 3, y + 2, 'a08c70', .9) for j in range(4)]
    line_(s, [(246, 24), (272, 24)], 2, 'f0b840'); poly_(s, [(246, 23), (242, 24.6), (246, 26)], '2a2a2c'); bar_(s, 270, 23, 274, 26, 'e07a6a'); s.lamps.append((258, 24, 40, hexc('fff0b0'), .6)); ktext(s, '27', 278, 22, .8, '4a4a58'); poly_(s, [(302, 30), (318, 30), (315, 34), (305, 34)], 'b85a44'); bar_(s, 306, 26, 310, 30, 'e8dcc0'); [s.fill(s.disc(x, 28, .9), hexc(c)) for x, c in ((313, '4a9e68'), (315.6, 'ffffff'))]
    bar_(s, 336, 20, 392, 52, 'a87c4c'); s.fill(s.rect(340, 24, 388, 48), hexc('ffe08c'), lit=False); bar_(s, 363, 20, 365, 52, 'a87c4c'); poly_(s, [(30, 76), (128, 76), (138, 82), (20, 82)], 'c08a54'); bar_(s, 20, 82, 138, 85, '8a5c34'); [(tcup(s, x, 80, 1.2, c), steam_(s, x, 74, 4)) for x, c in ((50, 'ffffff'), (80, 'a8d0e8'), (110, 'ffffff'))]; tae(s, 152, 101, 7.4); return s
@scene
def voy_house():
    """절벽 위의 하얀 집이 한 뼘 들린다. 서쪽 끝까지 이어진 네모난 자국. 아래에 멎은 배"""
    s = june16(5791, 50, ((150, 10, 28), (250, 16, 22), (320, 9, 26)), ((200, 24, 1.0), (226, 16, .9), (282, 26, 1.0), (386, 18, 1.1))); water(s, 50, H, 5792, .4); c = s.poly([(0, 44), (120, 48), (230, 56), (262, 60), (270, 74), (276, H), (0, H)]); s.fill(c, hexc('fbf6e8')); s.fill(c & (s.noise(4, 22, 2, seed=5793) > .58), hexc('d0c8b4'), .8); t = s.poly([(0, 44), (120, 48), (230, 56), (262, 60), (264, 76), (150, 84), (0, 88)]); s.fill(t, hexc('8cb45c')); s.fill(t & (s.noise(5, 3, 2, seed=5794) > .62), hexc('b4d078'), .8)
    [poly_(s, [(x - w, y), (x + w, y - .4), (x + w * 1.1, y + h), (x - w * 1.1, y + h)], '6a8c44') for x, y, w, h in ((112, 60, 13, 5), (78, 55, 10, 3.6), (52, 51.6, 8, 2.8), (32, 49, 6, 2), (16, 47, 5, 1.6), (4, 45.6, 4, 1.2))]; poly_(s, [(148, 71), (218, 71), (224, 78), (144, 78)], '5a7a3a'); cottage(s, 183, 70, 1.25); [bar_(s, x, 70, x + 3, 74 + (i % 2) * 2, '8a6a48') for i, x in enumerate((156, 172, 190, 206))]; [s.fill(s.rect(x, y, x + 2, y + 1.4), hexc('7a5a3a')) for x, y in ((150, 75), (164, 77), (182, 76), (200, 78), (214, 75))]; r = rnd(5795)
    freighter(s, 334, 88, 84, -1, 0, True, False, False); [s.fill(ell(s, 374 + i * 5, 58 - i * 4, 4 + i, 3), hexc('ffffff'), .95, lit=False) for i in range(4)]; tae(s, 236, 72, 3.0); han(s, 246, 73, 3.1); goc(s, 258, 74, 2.8); sidesun(s, .5); return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(S23); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S23[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
