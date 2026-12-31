# 본 게임 26챕터 장소 그림. 사용: python3 tools/pixel/scenes_main26.py <폴더> [이름 …]
# 색으로 묶는다: 바깥 = 6월의 볕과 런던의 빨강 / 탑 안 = 놋쇠와 검은 기름, 분필 하양, 작업복 주황 / 꼭대기 = 하얀 식탁보와 금빛 등
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main25 import *
from scenes_main22 import ktext
import kit
S26 = {}
def scene(f): S26[f.__name__] = f; return f
LRED, BRASS, OIL, CHK, KORG = 'd8302c', 'd0a048', '1c1a20', 'f6f6f0', 'f08a2c'
for _k, _v in {
 # 시계탑 속: 놋쇠와 검은 기름
 'xg': dict(sky=[(0, '2a2620'), (90, '5a4a38')], glow=(205, 20, 'ffe0a0', .2), moon=None, stars=0, cloud=('2a2620', '5a4a38'), haze='7a6850', amb=.74, ambc=(1.06, .99, .88), lamp='ffd890', win='fff0c0', b1='a8906c', b2='80684c', b3='4a3c2e', ground='6a5844', wall='b8a484', wall2='8c7a5e', floor='7a6850', ceil='3a3228', trim='c8a058', leaf='7a8a5c'),
 # 꼭대기의 찻방: 하양과 옅은 금빛
 'xt': dict(sky=[(0, 'f0ece0'), (90, 'fffaf0')], glow=(205, 10, 'fff8e0', .3), moon=None, stars=0, cloud=('f0ece0', 'ffffff'), haze='f4ecd8', amb=.92, ambc=(1.03, 1.0, .95), lamp='fff0c8', win='fff8e0', b1='e8e0d0', b2='c8bca4', b3='9a8c74', ground='e0d8c4', wall='f0eadc', wall2='d8ccb4', floor='cbb890', ceil='e8e0d0', trim='c8a860', leaf='a8b890'),
}.items(): kit.TH[_k] = {**kit.TH['vi'], **_v}
# ---------------------------------------------------------------- 도구
def kal(s, x, y, k, face=True, arm=None):
    """칼릭스: 그림자, 또는 얼굴을 찾은 23살(주황색 작업복, 짧은 밤색 머리)"""
    if face: fig(s, x, y, k, hair='8a5230', coat=KORG, legs='e07a20', skin='f0cca8', arm=arm); bar_(s, x - .2 * k, y - 6.8 * k, x + .2 * k, y - 3.4 * k, 'fff0c8'); bar_(s, x - 1.5 * k, y - 6.0 * k, x - .5 * k, y - 5.4 * k, 'ffffff')
    else: fig(s, x, y, k, hair='14121a', coat='16141c', legs='100e14', skin='1a1820', arm=arm); s.fill(s.disc(x, y - 8.0 * k, .95 * k) & (s.noise(3, 2, 2, seed=int(x)) > .32), hexc('eceae4'), .95, lit=False)
def kalsit(s, x, y, k, face=True):
    """상자에 걸터앉은 칼릭스. y는 엉덩이 높이"""
    kal(s, x, y + 3.2 * k, k, face); c = 'e07a20' if face else '100e14'; s.fill(s.rect(x - 2 * k, y + .2 * k, x + 2 * k, y + 3.4 * k), hexc('8a6a44')); [line_(s, [(x + a * k, y), (x + (a + .9) * k, y + .4 * k), (x + (a + 1.0) * k, y + 3.0 * k)], 1.1 * k, c) for a in (-1.0, .5)]
def ash(s, x, y, k, arm=None):
    """회색 머리를 넘겨 빗은 신사"""
    fig(s, x, y, k, hair='a4a8b0', coat='24242c', legs='1a1a20', skin='ecd0ba', arm=arm); poly_(s, [(x - .7 * k, y - 6.9 * k), (x + .7 * k, y - 6.9 * k), (x, y - 5.0 * k)], 'ffffff'); line_(s, [(x, y - 6.8 * k), (x, y - 5.2 * k)], 1, '3a4a6a')
def gear(s, x, y, r, n=16, c=BRASS, a=0.0, hub=True):
    """톱니바퀴"""
    d = np.hypot(s.X - x, s.Y - y); t = np.arctan2(s.Y - y, s.X - x) + a; m = d < r + 2.2 * (np.cos(t * n) > 0); s.fill(m, hexc(c)); s.fill((d < r * .82) & (d > r * .74), hexc(c) * .62); w = (d < r * .72) & (d > r * .3); s.fill(w & (np.abs(np.sin(t * 2.5)) > .32), hexc(OIL), .85); s.fill(m & (d > r * .9) & (t % 6.28 > 3.6) & (t % 6.28 < 5.2), np.clip(hexc(c) * 1.4, 0, 1), .8)
    if hub: s.fill(s.disc(x, y, r * .24), hexc(c) * .7); s.fill(s.disc(x, y, r * .11), hexc(OIL))
def cdoor(s, x, y, w=20, h=34, flip=False, side=1, a=.95):
    """분필로 그린 문"""
    y0, y1 = (y - h, y); [line_(s, p, 1, CHK, a, False) for p in ([(x - w / 2, y1), (x - w / 2 + 1, y0), (x + w / 2, y0 + 1), (x + w / 2 - 1, y1)], [(x - w / 2 + 3, y0 + 5), (x + w / 2 - 3, y0 + 5.6), (x + w / 2 - 4, (y0 + y1) / 2 - 2), (x - w / 2 + 3, (y0 + y1) / 2 - 2), (x - w / 2 + 3, y0 + 5)])]
    s.fill(s.disc(x + side * (w / 2 - 4), (y0 + y1) / 2 + (5 if not flip else -9), 1.7), hexc(CHK), a, lit=False); flip and line_(s, [(x - w / 2 - 4, y0 - 2), (x + w / 2 + 4, y0 - 2)], 1, CHK, a, False)
def roofs(s, y, seed, c='c8c0b0', hh=(8, 20), red=.0):
    x = -6; r = rnd(seed)
    while x < W:
        w = r.uniform(10, 22); h = r.uniform(*hh); f = r.uniform(.88, 1.1); bar_(s, x, y - h, x + w, y + 10, tuple(hexc('b8604a' if r.uniform() < red else c) * f)); [bar_(s, x + 2 + i * 4, y - h + 3 + j * 4, x + 3.4 + i * 4, y - h + 5 + j * 4, '6a7480', .7) for i in range(int(w / 4) - 1) for j in range(int(h / 4))]
        (r.uniform() > .55) and poly_(s, [(x, y - h), (x + w / 2, y - h - 6), (x + w, y - h)], '7a8a8a'); x += w + r.uniform(0, 4)
def bus(s, x, y, k=1.0, d=1, tilt=0):
    """이층 버스"""
    bar_(s, x - 17 * k, y - 25 * k, x + 17 * k, y - 2 * k, LRED); bar_(s, x - 17 * k, y - 14 * k, x + 17 * k, y - 12.6 * k, 'fff0dc'); [[bar_(s, x + (-15 + i * 6.2) * k, y + j * k, x + (-10.4 + i * 6.2) * k, y + (j + 6) * k, 'cfe4e8') for i in range(5)] for j in (-22.6, -11.4)]; [s.fill(s.disc(x + a * k, y - 2 * k, 3.2 * k), hexc('26242a')) for a in (-10, 10)]; [s.fill(s.disc(x + a * k, y - 2 * k, 1.3 * k), hexc('b8b8b8')) for a in (-10, 10)]; bar_(s, x + d * 17 * k - 1.4, y - 6 * k, x + d * 17 * k + 1.4, y - 4 * k, 'ffe8a0')
def palace(s, x0, x1, y, h=24):
    """강가의 긴 의사당"""
    bar_(s, x0, y - h, x1, y, 'd8c08c'); [bar_(s, x, y - h + 4, x + 2, y - 3, '8a7448', .7) for x in np.arange(x0 + 4, x1 - 3, 6)]; [poly_(s, [(x, y - h), (x + 5, y - h - 10), (x + 10, y - h)], 'c8ac74') for x in np.arange(x0 + 1, x1 - 9, 24)]; bar_(s, x0, y - h, x1, y - h + 1.6, 'f0dca8')
def thames(s, y0, y1, seed=1, c0='a4d8d4', c1='4c94a4'):
    r = rnd(seed); s.fill(s.rect(0, y0, W, y1), s.vgrad([(y0, hexc(c0)), (y1, hexc(c1))])); s.fill(s.rect(0, y0, W, y1) & (s.noise(40, 1.6, 2, seed=seed) > .62), hexc('6ab4bc'), .7); [bar_(s, a, b, a + 10, b + 1, 'f0fff8', .75, False) for a, b in zip(r.uniform(0, W, 40), r.uniform(y0 + 1, y1 - 2, 40))]
def eye26(s, x, y, r, n=16):
    """강 건너의 커다란 바퀴"""
    d = np.hypot(s.X - x, s.Y - y); [line_(s, [(x, y), (x + r * np.cos(a), y + r * np.sin(a))], 1, 'e8eef0', .75) for a in np.linspace(0, 2 * np.pi, n, endpoint=False)]; s.fill(np.abs(d - r) < 1.1, hexc('fbfdfd')); [line_(s, [(x, y), (x + q * r * .62, y + r * 1.2)], 2, 'f0f4f4') for q in (-1, 1)]; [(s.fill(ell(s, x + (r + 2.6) * np.cos(a), y + (r + 2.6) * np.sin(a), 2.8, 2.2), hexc('d0ecf0')), s.fill(ell(s, x + (r + 2.6) * np.cos(a), y + (r + 2.6) * np.sin(a) + .8, 1.4, 1), hexc('5a5a6a'))) for a in np.linspace(0, 2 * np.pi, n, endpoint=False)]; s.fill(s.disc(x, y, 2), hexc('ffffff'))
def grass(s, y, seed): s.fill(s.Y > y, s.vgrad([(y, hexc('b4d47c')), (H, hexc('78a84c'))])); s.fill((s.Y > y) & (s.noise(7, 3, 2, seed=seed) > .6), hexc('94c060'), .8)
def pave(s, y, seed, c0='d8ccb4', c1='b8a88c'):
    s.fill(s.Y > y, s.vgrad([(y, hexc(c0)), (H, hexc(c1))])); [s.fill(s.line([(205 + k * 22, y), (205 + k * 60, H)], 1) & (s.Y > y), hexc('a8977a'), .5) for k in range(-12, 13)]; [bar_(s, 0, y + q, W, y + q + .9, 'a8977a', .5) for q in (4, 11, 21)]
def clockdial(s, x, y, r, back=False, a=1.0):
    """시계의 유리판"""
    d = np.hypot(s.X - x, s.Y - y); s.fill(d < r, hexc('fffbe8'), a, lit=False); s.fill(np.abs(d - r) < 1.4, hexc('3a4a6a'), a); s.fill(np.abs(d - r * .74) < .7, hexc('3a4a6a'), .8 * a); f = -1 if back else 1
    [line_(s, [(x + f * r * .78 * np.sin(q), y - r * .78 * np.cos(q)), (x + f * r * .94 * np.sin(q), y - r * .94 * np.cos(q))], 2 if i % 3 == 0 else 1, '3a4a6a', a, False) for i, q in enumerate(np.linspace(0, 2 * np.pi, 12, endpoint=False))]
    h, m = 2 * np.pi * (4.2 / 12), 2 * np.pi * (12 / 60); line_(s, [(x, y), (x + f * r * .5 * np.sin(h), y - r * .5 * np.cos(h))], 3, '24304a', a, False); line_(s, [(x, y), (x + f * r * .74 * np.sin(m), y - r * .74 * np.cos(m))], 2, '24304a', a, False); s.fill(s.disc(x, y, 2.2), hexc('24304a'), a)
def bell(s, x, y, k=1.0):
    poly_(s, [(x - 20 * k, y), (x + 20 * k, y), (x + 14 * k, y - 10 * k), (x + 10 * k, y - 30 * k), (x - 10 * k, y - 30 * k), (x - 14 * k, y - 10 * k)], '6a5a3c'); bar_(s, x - 21 * k, y - 3 * k, x + 21 * k, y, '8a764c'); line_(s, [(x - 7 * k, y - 28 * k), (x - 12 * k, y - 8 * k)], 2, 'b89c64', .8); s.fill(s.disc(x, y + 2 * k, 4 * k), hexc('4a3e2a'))
def sheet26(s, x, y, w, d=6, seed=1):
    """이어 붙인 이불보: 여덟 귀로 당긴 둥근 천"""
    cs = ('ffffff', 'f0b0a0', 'fff4d0', 'a8d4ec', 'ffffff', 'f4e0f0', 'cfe8c0', 'ffd890'); m = ell(s, x, y, w, d); s.fill(m, hexc('ffffff')); n = 8; [s.fill(m & (s.X > x - w + i * 2 * w / n) & (s.X < x - w + (i + 1) * 2 * w / n) & ((s.Y > y) == bool(j)), hexc(cs[(i * 3 + j * 5) % 8])) for i in range(n) for j in (0, 1)]; [line_(s, [(x - w + i * 2 * w / n, y - d), (x - w + i * 2 * w / n, y + d)], 1, 'c89868', .0) for i in range(n)]; s.fill(m & (np.abs(s.Y - y) < .6), hexc('d8a070'), .8); s.fill(m & (((s.X - x + w) % (2 * w / n)) < .9), hexc('d8a070'), .8)
    s.fill(np.abs(((s.X - x) / w) ** 2 + ((s.Y - y) / d) ** 2 - 1) < .09, hexc('b88a5a'), .9)
def cups3(s, x, y, gap=16, k=1.2, steam=True):
    for i in range(3): q = x + (i - 1) * gap; tcup(s, q, y, k, 'ffffff'); steam and [s.fill(ell(s, q + (j % 2) * 1.6, y - 10 * k - j * 4, 2 + j * .5, 1.8), hexc('ffffff'), .7 - j * .16, lit=False) for j in range(3)]
def toproom(seed, sun=True):
    """꼭대기의 둥근 방: 창 여덟, 하얀 등, 내려다보이는 런던"""
    s = Scene('xt', seed); s.fill(ONE(), s.vgrad([(0, hexc('f6f0e2')), (H, hexc('e0d4bc'))])); X = lambda a: 205 + 236 * np.sin(a); A = np.linspace(-1.12, 1.12, 9)
    for i, (a, b) in enumerate(zip(A[:-1], A[1:])):
        x0, x1 = X(a) + 3, X(b) - 3; c = 1 - np.cos((a + b) / 2); y0, y1 = 8 + c * 6, 62 - c * 2; bar_(s, x0 - 2, y0 - 2, x1 + 2, y1 + 2, 'ffffff'); s.fill(s.rect(x0, y0, x1, y1), s.vgrad([(y0, hexc('7cbfe4')), (y1 - 14, hexc('d8f0ec')), (y1, hexc('f4ecc8'))]), lit=False); m = s.rect(x0, y0, x1, y1); rr = rnd(seed + i); q = x0
        while q < x1: w = rr.uniform(4, 9); h = rr.uniform(3, 11); s.fill(s.rect(q, y1 - h, q + w - .6, y1) & m, hexc(('c8b89c', 'b8604a', 'd8ccb0', 'a89a88')[int(rr.integers(4))]), lit=False); q += w
        (i in (2, 5)) and s.fill(m & (np.abs(s.Y - (y1 - 4)) < 1.4), hexc('6ab4bc'), lit=False); bar_(s, (x0 + x1) / 2 - .6, y0, (x0 + x1) / 2 + .6, y1, 'ffffff'); bar_(s, x0, (y0 + y1) / 2 - 6, x1, (y0 + y1) / 2 - 5, 'ffffff')
    fl = 66 + 9 * (1 - np.sqrt(np.clip(1 - ((s.X - 205) / 320) ** 2, 0, 1))); m = s.Y > fl; s.fill(m, s.vgrad([(66, hexc('c8b08a')), (H, hexc('e4d0a8'))])); s.fill(m & (((s.X * .5 + s.Y * 1.7) % 20 < 10) ^ ((s.X * .5 - s.Y * 1.7) % 20 < 10)), hexc('b89c74'), .35); bar_(s, 0, 0, W, 4, 'c8a860'); s.glowfill(s.disc(205, 2, 9), hexc('fffff0'), 1.0); s.lamps.append((205, 4, 120, hexc('fffbe8'), .32)); return s
def wtable(s, x, y, w=120, h=22):
    """하얀 식탁보를 씌운 둥근 탁자"""
    poly_(s, [(x - w / 2, y), (x + w / 2, y), (x + w / 2 - 5, y + h), (x - w / 2 + 5, y + h)], 'ece6da'); [line_(s, [(x - w / 2 + 8 + i * (w - 16) / 7, y + 3), (x - w / 2 + 10 + i * (w - 20) / 7, y + h)], 1, 'cfc6b4', .8) for i in range(8)]; s.fill(ell(s, x, y, w / 2 + 1, 5), hexc('ffffff')); s.fill(np.abs(((s.X - x) / (w / 2 + 1)) ** 2 + ((s.Y - y) / 5) ** 2 - 1) < .07, hexc('d8ccb4'))
def wchair(s, x, y, k=1.0, d=1, cushion=None): chair(s, x, y, k, 'fbf8f0', cushion, d)
def pot26(s, x, y, k=1.0): s.fill(ell(s, x, y - 5 * k, 6.4 * k, 5 * k), hexc('ffffff')); line_(s, [(x + 5 * k, y - 5 * k), (x + 10 * k, y - 9 * k)], 2 * k, 'ffffff'); s.fill(np.abs(np.hypot(s.X - x + 7 * k, s.Y - y + 5 * k) - 3 * k) < .8, hexc('d8ccb4')); s.fill(ell(s, x, y - 10 * k, 3 * k, 1.4 * k), hexc('c8a860')); s.fill(s.disc(x, y - 11.6 * k, 1.1 * k), hexc('c8a860'))
def wbf(s, x, y, w=30, h=24, tilt=0): bar_(s, x, y, x + w, y + h, 'fffaf0'); [bar_(s, x + 4, y + 4 + i * 5, x + w - 5 - (i % 2) * 6, y + 5 + i * 5, '8a98ac') for i in range(int(h / 5) - 1)]
def balloon(s, x, y, c=LRED, L=20): line_(s, [(x, y + 4), (x - 2, y + L * .6), (x + 1, y + L)], 1, 'f8f8f0'); s.fill(ell(s, x, y, 4.4, 5.4), hexc(c)); s.fill(ell(s, x - 1.4, y - 2, 1.2, 1.6), hexc('ffffff'), .8)
def kid(s, x, y, k, hair='8a5230', coat='f8e08a'): fig(s, x, y, k * .72, hair=hair, coat=coat, legs='f0d8c0', skin='f0cca8'); [s.fill(ell(s, x + d * 1.2 * k, y - 5.4 * k, .5 * k, 1.1 * k), hexc(hair)) for d in (-1, 1)]
# ================================================================ 강가
@scene
def ldn_arrive():
    """다리 곁에 다리를 접고 앉는 하얀 집, 멎은 바퀴와 유람선, 꼭대기에 불이 켜진 시계탑"""
    s = june16(7001, 48, ((60, 9, 26), (190, 13, 30), (396, 8, 20)), ((214, 24, 1.0), (330, 14, .9))); roofs(s, 52, 7002); eye26(s, 168, 28, 21); thames(s, 56, 82, 7003); palace(s, 300, W, 60, 20); bigben(s, 284, 62, 66, 1.1)
    bar_(s, 196, 58, W, 62, '7a9a7c'); [s.fill(ell(s, x, 70, 17, 9) & (s.Y < 70) & (s.Y > 62), hexc('6ab4bc')) for x in range(216, W, 42)]; [bar_(s, x - 24, 62, x - 18, 74, 'a8b89c') for x in range(216, W + 30, 42)]; bus(s, 356, 59, .56); bus(s, 236, 59, .56, -1)
    bar_(s, 128, 66, 182, 74, 'fbfbf4'); bar_(s, 134, 60, 176, 67, 'e8f0f0'); [bar_(s, 137 + i * 6, 62, 141 + i * 6, 65, '4a7a8c') for i in range(6)]; bar_(s, 128, 72, 182, 74, LRED); s.fill(ell(s, 126, 75, 9, 4), hexc('ffffff'), .95, lit=False); s.fill(ell(s, 119, 71, 4, 4), hexc('ffffff'), .95, lit=False)
    pave(s, 82, 7004); bar_(s, 0, 81, W, 84, 'e8dcc4'); [bar_(s, x, 74, x + 1.6, 84, '3a4a44') for x in range(190, W, 26)]; bar_(s, 190, 74, W, 75.6, '3a4a44'); s.fill(ell(s, 70, 97, 76, 5), hexc('8a7a60'), .6); [(poly_(s, [(x - 9, 84), (x + 9, 84), (x + 15 * d, 95), (x + 5 * d, 95)], '8a7a5c'), s.fill(ell(s, x + 8 * d, 95, 12, 3.4), hexc('6a5c44'))) for x, d in ((28, -1), (112, 1))]; cottage(s, 70, 88, 1.14)
    ver(s, 226, 101, 6.6); poly_(s, [(234, 58), (256, 56), (258, 72), (236, 74)], 'fff4d0'); line_(s, [(238, 62), (252, 70)], 1, '6a9ac0'); line_(s, [(246, 58), (244, 73)], 1, 'd87a5a'); hs(s, 278, 101, 6.6); eri(s, 376, 101, 7.0, 'open', -1); s.fill(ell(s, 214, 72, 2.4, 1.6), hexc('ffffff')); sidesun(s, .45); return s
@scene
def ldn_river():
    """강가의 산책길: 빨간 버스가 선 다리, 유모차, 난간의 사람들, 등을 든 일행"""
    s = june16(7011, 48, ((70, 10, 28), (230, 14, 30), (380, 10, 22)), ((120, 18, 1.0), (300, 24, 1.0), (344, 12, .9))); roofs(s, 52, 7012); s.fill(ell(s, 330, 42, 15, 11) & (s.Y < 43), hexc('d8dcd8')); bar_(s, 314, 42, 346, 54, 'e4dcc8'); bar_(s, 328, 26, 332, 33, 'c8a850'); thames(s, 56, 78, 7013); palace(s, 0, 96, 60, 20); bigben(s, 112, 62, 64, 1.1)
    bar_(s, 126, 58, W, 62, '7a9a7c'); [s.fill(ell(s, x, 70, 17, 9) & (s.Y < 70) & (s.Y > 62), hexc('6ab4bc')) for x in range(150, W, 42)]; [bar_(s, x - 24, 62, x - 18, 74, 'a8b89c') for x in range(150, W + 30, 42)]; bus(s, 176, 59, .6); bus(s, 262, 59, .6, -1); bus(s, 376, 59, .6)
    pave(s, 78, 7014); bar_(s, 0, 77, W, 80, 'e8dcc4'); [bar_(s, x, 68, x + 1.6, 80, '3a4a44') for x in range(4, W, 26)]; bar_(s, 0, 68, W, 69.6, '3a4a44'); [(bar_(s, x, 30, x + 2.4, 86, '3a4a44'), s.fill(s.disc(x + 1.2, 28, 4), hexc('fff4d0')), bar_(s, x - 4, 85, x + 6, 88, '3a4a44')) for x in (48, 392)]
    crowd(s, [(76, 94, 5.2), (92, 95, 5.4), (146, 93, 5.2), (352, 95, 5.4), (370, 94, 5.2)], ('d86a4a', '4a7ab0', 'e0b850', 'f0e8d8', 'c890a0'), 7015); poly_(s, [(112, 84), (128, 84), (126, 92), (114, 92)], '3a5a8a'); [s.fill(s.disc(x, 95, 2), hexc('26242a')) for x in (115, 125)]; line_(s, [(128, 84), (134, 78)], 2, '6a6a70')
    asl(s, 206, 101, 7.2, ); ember(s, 224, 82, 1.2, 50, .5); yuan(s, 250, 101, 6.5); hs(s, 292, 101, 6.8); ember(s, 307, 84, 1.2, 50, .5); goc(s, 28, 101, 6.6); cat(s, 326, 99, 1.6, '3a3a42', 1); sidesun(s, .45); return s
# ================================================================ 떠나기 전
@scene
def ldn_sheet():
    """마당에 펼친 이불보: 귀를 잡은 여덟 사람, 지붕 높이까지 튀어 오른 사슴"""
    s = june16(7021, 50, ((40, 10, 24), (330, 12, 28)), ((90, 20, 1.0),)); roofs(s, 54, 7022); bigben(s, 352, 78, 78, 1.3); pave(s, 74, 7023, 'd8d0b8', 'b8ac90'); cottage(s, 52, 80, 1.24); X, Y = 212, 78
    for f, x, y, k in ((eri, 142, 84, 6.0), (ver, 178, 74, 5.4), (mesha, 212, 72, 5.2), (eze, 246, 74, 5.5), (goc, 284, 84, 5.9)): f(s, x, y, k, *(('fold',) if f is eri else ()))
    sheet26(s, X, Y + 4, 76, 11, 7024); asl(s, X, 57, 4.5, arm='up'); [line_(s, [(X + a, 60), (X + a * 1.3, 69)], 1, 'ffffff', .9, False) for a in (-14, -7, 7, 14)]; hs(s, 158, 102, 6.6); yuan(s, 212, 103, 6.3, spear=False); tae(s, 330, 101, 7.6); ktext(s, '82킬로!', 258, 6, .9, 'fffff4', 0, .95); sidesun(s, .5); return s
@scene
def ldn_attic():
    """다락의 창가: 탑이 보이는 창, 안 보이게 접은 도면, 외투와 하얀 장갑"""
    s = attic(7031); bar_(s, 150, 8, 262, 60, 'c8a070'); s.fill(s.rect(155, 12, 257, 56), s.vgrad([(12, hexc('6cb4e0')), (56, hexc('f4ecc8'))]), lit=False); m = s.rect(155, 12, 257, 56); r = rnd(7032); x = 155
    while x < 257: w = r.uniform(6, 13); h = r.uniform(4, 13); s.fill(s.rect(x, 56 - h, x + w - .8, 56) & m, hexc(('c8b89c', 'b8604a', 'd8ccb0')[int(r.integers(3))]), lit=False); x += w
    bigben(s, 214, 57, 40, .78); bar_(s, 204, 12, 207, 56, 'c8a070'); bar_(s, 150, 58, 262, 62, 'e8c898'); han(s, 128, 101, 8.0); table(s, 176, 330, 80, 20, 'b07a4c', 2); poly_(s, [(196, 80), (238, 80), (232, 74), (200, 74)], 'fff8e0'); [line_(s, [(203 + i * 6, 79), (205 + i * 6, 75)], 1, '4a7ab0') for i in range(5)]; line_(s, [(200, 77), (234, 77)], 1, 'c0342c'); [s.fill(s.disc(252 + i * 7, 79 - (i % 2), 2.2), hexc('ffffff')) for i in range(4)]
    poly_(s, [(286, 80), (306, 80), (304, 75), (292, 75)], 'fbfbf8'); [line_(s, [(294 + i * 3, 75), (293 + i * 3.6, 71)], 2, 'fbfbf8') for i in range(4)]; bar_(s, 352, 26, 354, 98, '8a5a34'); [line_(s, [(353, 30 + i * 3), (353 + d * 10, 26 + i * 3)], 2, '8a5a34') for i in (0,) for d in (-1, 1)]; poly_(s, [(343, 30), (364, 30), (370, 84), (338, 84)], '23242e'); line_(s, [(353, 32), (353, 82)], 1, '3a3c4a'); s.lamps.append((206, 40, 120, hexc('fff0c8'), .5)); return s
# ================================================================ 시계탑 속
def shaft26(seed, amb=.72):
    """탑 속의 네모난 계단통: 돌벽, 좁은 창, 비스듬한 햇빛"""
    s = Scene('xg', seed); s.t = dict(s.t, amb=amb); s.fill(ONE(), s.vgrad([(0, hexc('8c7a5e')), (H, hexc('b09a74'))])); [bar_(s, 0, y, W, y + 1, '6a5a44', .6) for y in range(6, H, 11)]; [bar_(s, x + (j % 2) * 13, 6 + j * 11, x + (j % 2) * 13 + 1, 17 + j * 11, '6a5a44', .5) for j in range(9) for x in range(-6, W, 27)]; s.fill(s.noise(16, 9, 2, seed=seed) > .62, hexc('c4ae88'), .4); return s
def flight(s, x0, y0, x1, y1, n=16, h=6.5):
    dx, dy = (x1 - x0) / n, (y1 - y0) / n
    for i in range(n): x, y = x0 + i * dx, y0 + i * dy; a, b = sorted((x, x + dx)); bar_(s, a, y, b + 1, y + h + 16, '7a6a50'); bar_(s, a, y, b + 1, y + 2.4, 'e4d2a8'); s.fill(ell(s, (a + b) / 2, y + .4, abs(dx) * .32, 1.2), hexc('8a7858'), .9)
def slit(s, x, y, w=11, h=30):
    bar_(s, x - w / 2 - 3, y - 3, x + w / 2 + 3, y + h + 3, 'd8c49c'); s.fill(s.rect(x - w / 2, y, x + w / 2, y + h), s.vgrad([(y, hexc('8cd0ec')), (y + h, hexc('fff4d0'))]), lit=False); s.fill(s.poly([(x - w / 2, y), (x + w / 2, y), (x - 40, y + 86), (x - 84, y + 86)]), hexc('fff0c0'), .20, lit=False); s.lamps.append((x, y + h / 2, 70, hexc('fff0c0'), .7))
@scene
def ldn_stairs():
    """닳은 돌계단, 분필로 그린 문들, 옷걸이에 걸린 주황색 작업복"""
    s = shaft26(7041); slit(s, 214, 8); slit(s, 376, 4, 11, 26); cdoor(s, 40, 58, 22, 38, False, -1); cdoor(s, 126, 42, 20, 34, True); cdoor(s, 288, 42, 21, 34, False, 1); flight(s, -8, 62, 178, 100, 13); poly_(s, [(170, 90), (W, 90), (W, H), (150, H)], 'c8b48c'); bar_(s, 178, 90, W, 92, 'ead8b0'); flight(s, 420, 34, 318, 88, 8)
    bar_(s, 250, 38, 252.4, 92, '6a4a30'); bar_(s, 244, 90, 258, 93, '6a4a30'); [line_(s, [(251, 42), (251 + d * 12, 38)], 2, '6a4a30') for d in (-1, 1)]; poly_(s, [(238, 42), (264, 42), (267, 66), (262, 90), (240, 90), (235, 66)], KORG); line_(s, [(251, 44), (251, 90)], 1, 'fff0c8'); bar_(s, 240, 50, 249, 54, 'ffffff'); poly_(s, [(238, 42), (264, 42), (262, 45), (240, 45)], 'd8c8b0', .9); [bar_(s, 237, 72, 265, 74, 'fff4c0')]
    tae(s, 200, 101, 7.8); han(s, 156, 88, 7.6); motes(s, 26, (150, 10, 240, 90), 'fff4d0', 7042, .6); return s
@scene
def ldn_guard():
    """벽에서 걸어 나온 분필 근위병: 얼굴의 반이 털모자, 앞에서만 보이는 병정"""
    s = shaft26(7051, .7); slit(s, 60, 6); poly_(s, [(0, 84), (W, 84), (W, H), (0, H)], 'c8b48c'); bar_(s, 0, 84, W, 86, 'ead8b0'); cdoor(s, 300, 84, 52, 70, False, 1); cdoor(s, 300, 80, 40, 60, False, 1, .7); x = 246
    [line_(s, p, 2, CHK, .98, False) for p in ([(x - 11, 40), (x - 12, 66), (x + 12, 66), (x + 11, 40)], [(x - 11, 40), (x + 11, 40)], [(x, 42), (x, 65)], [(x - 6, 66), (x - 10, 80), (x - 4, 94)], [(x + 6, 66), (x + 10, 80), (x + 4, 94)], [(x - 11, 44), (x - 17, 56), (x - 13, 62)], [(x + 11, 44), (x + 18, 50), (x + 16, 60)], [(x + 17, 20), (x + 17, 74)])]; bar_(s, x - 10, 41, x + 10, 65, 'd86a5a', .35, False)
    s.fill(ell(s, x, 18, 12, 14), hexc(CHK), .95, lit=False); s.fill(ell(s, x, 18, 12, 14) & (s.noise(2.6, 2.6, 2, seed=7052) > .5), hexc('8a8478'), .7, lit=False); s.fill(s.rect(x - 7, 27, x + 7, 38), hexc('b8a484')); [line_(s, p, 2, CHK, .95, False) for p in ([(x - 7, 28), (x - 7, 36), (x + 7, 36), (x + 7, 28)], [(x - 3, 33), (x + 3, 33)])]; [s.fill(s.disc(x, 46 + i * 6, 1.2), hexc('ffe070'), lit=False) for i in range(3)]
    ktext(s, '차 마시는 사람만', 130, 6, .8, CHK, 0, .95); ktext(s, '통과', 158, 20, .8, CHK, 0, .95); tae(s, 128, 101, 7.8, arm='out'); han(s, 84, 101, 8.0); poly_(s, [(152, 48), (168, 46), (169, 56), (153, 58)], 'fffaf0'); s.fill(s.disc(161, 52, 1.6), hexc('c0342c')); motes(s, 30, (210, 20, 330, 98), 'ffffff', 7053, .8); return s
def mech(seed, amb=.70):
    """시계 기계실: 층층이 물린 톱니, 추, 빨간 손잡이"""
    s = Scene('xg', seed); s.t = dict(s.t, amb=amb); s.fill(ONE(), s.vgrad([(0, hexc('5a4a38')), (H, hexc('80684c'))])); [bar_(s, 0, y, W, y + 1, '463a2c', .6) for y in range(6, 84, 13)]; clockdial(s, 62, 34, 44, True, .9); s.lamps.append((62, 34, 130, hexc('fff0c0'), .75)); s.fill(s.poly([(30, 0), (100, 0), (220, H), (60, H)]), hexc('fff0c0'), .10, lit=False)
    [gear(s, *g) for g in ((190, 20, 24, 20, 'a07a38', .1), (236, 46, 30, 24, BRASS, .3), (184, 60, 17, 14, 'b88c40', .2), (276, 14, 19, 16, '8a6a34', 0), (292, 62, 14, 12, 'c89a44', .1))]; bar_(s, 150, 76, 330, 82, '3a3430'); bar_(s, 156, 30, 160, 82, '3a3430'); bar_(s, 316, 10, 320, 82, '3a3430'); s.fill(s.Y > 82, s.vgrad([(82, hexc('6a5438')), (H, hexc('8c7048'))])); [bar_(s, x, 82, x + 1, H, '4a3a28', .7) for x in range(0, W, 24)]
    return s
def pendulum(s, x, y=60): line_(s, [(x + 16, -4), (x, y)], 3, '8a8a92'); s.fill(ell(s, x - 1, y + 5, 14, 8), hexc('c89a48')); s.fill(ell(s, x - 4, y + 2, 7, 3), hexc('f0cc78'), .8); [s.fill(ell(s, x - 1 + (i % 3 - 1) * 5, y - 3 - (i // 3) * 1.6, 2.6, 1), hexc(('b0683a', 'c88048')[i % 2])) for i in range(7)]; s.fill(ell(s, x + 1, y - 7, 2.6, 1), hexc('fbfbf8'), lit=False)
def lever(s, x, y): bar_(s, x - 9, y - 16, x + 9, y + 16, 'e8dcc4'); bar_(s, x - 7, y - 14, x + 7, y + 14, '3a3430'); line_(s, [(x, y - 4), (x + 3, y + 14)], 4, LRED); s.fill(s.disc(x + 3, y + 16, 3.4), hexc('ff5048')); bar_(s, x - 13, y - 26, x + 13, y - 17, 'f8d850'); [poly_(s, [(x - 13 + i * 7, y - 17), (x - 10 + i * 7, y - 17), (x - 7 + i * 7, y - 26), (x - 10 + i * 7, y - 26)], '2a2620') for i in range(4)]
@scene
def ldn_mech():
    """멎은 톱니와 추, 빨간 손잡이, 상자에 걸터앉아 다리를 흔드는 그림자"""
    s = mech(7061); pendulum(s, 252, 74); lever(s, 366, 40); bar_(s, 330, 78, 368, 98, '8a6a44'); bar_(s, 330, 78, 368, 80, 'b08a5c'); bar_(s, 348, 80, 350, 98, '6a4e30'); kal(s, 348, 99, 7.4, False); bar_(s, 330, 80, 368, 98, '8a6a44'); bar_(s, 330, 79, 368, 81, 'b08a5c'); [line_(s, [(348 + a, 78), (348 + a + b, 82), (348 + a + b * 1.6, 96)], 6, '100e14') for a, b in ((-4, -4), (5, 4))]
    cdoor(s, 304, 60, 20, 34, True); tae(s, 112, 101, 7.9, arm='out'); han(s, 160, 101, 8.1); motes(s, 30, (180, 6, 330, 80), 'fff4d0', 7062, .7); return s
@scene
def ldn_kalix():
    """얼굴을 찾은 사람: 상자에 손바닥을 위로 하고 앉은 주황색 작업복, 바닥의 분필과 수첩"""
    s = mech(7071, .80); pendulum(s, 268, 74); lever(s, 226, 32); s.fill(s.poly([(150, 0), (246, 0), (300, H), (130, H)]), hexc('fff0c0'), .16, lit=False); kal(s, 206, 100, 7.8, True); bar_(s, 186, 80, 226, 99, '8a6a44'); bar_(s, 186, 79, 226, 82, 'b08a5c'); [line_(s, [(206 + a, 78), (206 + a + b, 83), (206 + a + b * 1.3, 97)], 7, 'e07a20') for a, b in ((-5, -4), (5, 4))]; [s.fill(ell(s, 206 + d * 11, 77, 3.6, 1.8), hexc('f0cca8')) for d in (-1, 1)]; s.fill(ell(s, 217, 77, 2.4, 1), hexc('d8483c'), .8); [s.fill(s.disc(206 + a, 37 + b, .8), hexc('b87848')) for a, b in ((-3, 0), (3, 0), (-4.4, 1.4), (4.4, 1.4))]
    poly_(s, [(146, 98), (170, 98), (168, 92), (149, 92)], 'fffaf0'); [line_(s, [(151, 93.6 + i * 1.6), (166, 93.6 + i * 1.6)], 1, '6a7a94', .8) for i in range(3)]; line_(s, [(238, 97), (246, 95)], 2, 'ffffff'); tae(s, 116, 101, 7.9); han(s, 314, 101, 8.1); s.lamps.append((206, 50, 80, hexc('fff0c8'), .6)); return s
# ================================================================ 꼭대기
@scene
def ldn_tea():
    """꼭대기의 둥근 방: 하얀 식탁보, 하얀 의자 넷, 서서 기다리던 회색 머리의 신사"""
    s = toproom(7101); [wchair(s, x, y, k, d, c) for x, y, k, d, c in ((140, 92, 1.5, 1, None), (268, 92, 1.5, -1, '3a9ab0'))]; wtable(s, 204, 74, 116, 24); cups3(s, 196, 74, 22, 1.2); pot26(s, 246, 74, .9); s.fill(ell(s, 164, 74, 9, 2), hexc('ffffff')); [s.fill(ell(s, 160 + i * 4, 72.6 - (i % 2), 2.4, 1.2), hexc('b8743c')) for i in range(3)]
    ash(s, 328, 101, 8.0, arm=None); tae(s, 84, 101, 7.9); han(s, 48, 101, 8.1); poly_(s, [(98, 68), (116, 68), (116, 80), (98, 80)], '4a8ac0'); poly_(s, [(102, 68), (107, 62), (112, 68)], 'ffffff'); return s
@scene
def ldn_cups():
    """한 줄로 놓인 잔 셋: 김이 오르는 하얀 잔과 식탁 위에 얹은 신사의 손"""
    s = toproom(7111); s.fill(s.Y > 58, s.vgrad([(58, hexc('fffdf8')), (H, hexc('ece4d4'))])); bar_(s, 0, 57, W, 59, 'd8ccb4'); [line_(s, [(x, 60), (x - 14 + x * .07, H)], 1, 'dcd2be', .7) for x in range(20, W, 46)]
    for i in range(3):
        x = 118 + i * 74; s.fill(ell(s, x, 92, 27, 6), hexc('d0c4ac'), .6); s.fill(ell(s, x, 90, 25, 5.4), hexc('ffffff')); s.fill(np.abs(((s.X - x) / 25) ** 2 + ((s.Y - 90) / 5.4) ** 2 - 1) < .09, hexc('c8a860')); poly_(s, [(x - 15, 70), (x + 15, 70), (x + 10, 89), (x - 10, 89)], 'ffffff'); poly_(s, [(x + 4, 70), (x + 15, 70), (x + 10, 89), (x + 4, 89)], 'e4dccc'); s.fill(ell(s, x, 70, 15, 3.6), hexc('fbf8f0')); s.fill(ell(s, x, 70.4, 12.6, 2.6), hexc(('c07838', 'a85c28', '8a4420')[i])); s.fill(np.abs(np.hypot((s.X - x - 17) / .8, s.Y - 78) - 5.4) < 1.2, hexc('f0eadc')); [s.fill(ell(s, x + 3 * np.sin(j * 1.3 + i), 60 - j * 8, 4 + j * .9, 3.4), hexc('ffffff'), .75 - j * .13, lit=False) for j in range(5)]
    [ktext(s, t, x, 78, .7, 'b89048', 0, .9) for t, x in (('1', 115), ('2', 189), ('3', 263))]; poly_(s, [(340, 57), (W, 50), (W, 88), (352, 80)], '24242c'); poly_(s, [(334, 60), (346, 58), (354, 80), (340, 80)], 'ffffff'); s.fill(ell(s, 326, 72, 13, 8), hexc('ecd0ba')); [line_(s, [(322, 67 + i * 4), (308 - (i % 2) * 2, 68 + i * 4)], 4, 'ecd0ba') for i in range(4)]; pot26(s, 44, 90, 2.4); s.lamps.append((205, 20, 140, hexc('fff8e0'), .3)); return s
@scene
def ldn_glass():
    """유리 바깥의 좁은 복도: 거꾸로 선 숫자, 유리 너머의 두 그림자, 위에서 써 내려온 늙은 글씨"""
    s = Scene('xt', 7121); s.t = dict(s.t, amb=.80); s.fill(ONE(), s.vgrad([(0, hexc('d8d0bc')), (H, hexc('b8ac94'))])); bar_(s, 92, 4, 400, 84, 'c8a860'); s.fill(s.rect(96, 8, 396, 82), s.vgrad([(8, hexc('fffef4')), (82, hexc('e8ecec'))]), lit=False); m = s.rect(96, 8, 396, 82); s.fill(m & (s.noise(26, 14, 2, seed=7122) > .56), hexc('f8f6ea'), .7, lit=False); s.fill(m & (np.abs(np.hypot((s.X - 246), (s.Y + 60)) - 128) < 1.2), hexc('9ab0c8'), .7, lit=False)
    g = 'a8b4c0'; [s.fill(q & m, hexc(g), .85, lit=False) for q in (s.poly([(286, 82), (289, 42), (305, 42), (308, 82)]), s.disc(297, 34, 9), s.poly([(342, 82), (344, 44), (360, 44), (363, 82)]), s.disc(352, 37, 8.4), s.rect(312, 66, 338, 82))]; [s.fill(ell(s, 326 + (j % 2) * 2, 58 - j * 6, 3 + j, 2.6), hexc('d8dee4'), .8, lit=False) for j in range(4)]; line_(s, [(305, 52), (322, 58)], 5, g, .85, False); line_(s, [(345, 54), (326, 58)], 5, g, .85, False)
    for i, a in enumerate((-.82, -.42, 0)): u = 'IV Ⅶ'.split(); x, y = 246 + 114 * np.sin(a), -60 + 114 * np.cos(a); [line_(s, [(x + q, y - 7), (x + q, y + 7)], 2, '6a86a8', .8, False) for q in ((-7, -3) if i == 0 else (-5, -1, 3))]; line_(s, [(x + 5, y + 7), (x + 9, y - 7)], 2, '6a86a8', .8, False); line_(s, [(x + 13, y + 7), (x + 9, y - 7)], 2, '6a86a8', .8, False)
    [bar_(s, x, 8, x + 2, 82, 'c8a860') for x in (196, 296 - 44)]; ktext(s, '각주 1. 정리함.', 118, 58, .92, '3a3a50', 0, .95); line_(s, [(114, 66), (202, 65)], 2, 'c0342c', 1, False); s.fill(s.Y > 84, s.vgrad([(84, hexc('a8987c')), (H, hexc('c8b48c'))])); tae(s, 62, 101, 8.0); bar_(s, 0, 8, 40, 82, 'ffffff'); s.fill(s.rect(4, 12, 36, 78), s.vgrad([(12, hexc('7cbfe4')), (60, hexc('d8f0ec')), (78, hexc('f4ecc8'))]), lit=False); r = rnd(7123)
    [s.fill(s.rect(4 + i * 6.4, 78 - h, 10 + i * 6.4, 78), hexc(c), lit=False) for i, (h, c) in enumerate(((8, 'c8b89c'), (14, 'b8604a'), (6, 'd8ccb0'), (11, 'a89a88'), (7, 'c8b89c')))]; bar_(s, 19, 12, 21, 78, 'ffffff'); s.lamps.append((246, 40, 130, hexc('fffbe8'), .4)); return s
@scene
def ldn_chair4():
    """넷째 의자: 방석, 펼친 도면의 여덟 칸, 내민 손"""
    s = toproom(7131); wtable(s, 214, 76, 170, 22); poly_(s, [(150, 77), (270, 77), (258, 69), (166, 69)], 'f4e6c4'); poly_(s, [(168, 75.6), (252, 75.6), (244, 70.4), (176, 70.4)], 'fffaf0'); [line_(s, [(168 + i * 10.5, 75.6), (176 + i * 8.5, 70.4)], 1, '8a6a44') for i in range(9)]; line_(s, [(172, 73), (248, 73)], 1, '8a6a44'); s.fill(s.poly([(169, 75.4), (178, 75.4), (180, 73.2), (171, 73.2)]), hexc('e0b050'))
    wchair(s, 108, 99, 1.8, 1, '3a9ab0'); han(s, 110, 97, 8.0, arm='out'); bar_(s, 96, 82, 124, 86, 'fbf8f0'); ash(s, 318, 101, 8.1); line_(s, [(306, 50), (282, 56)], 6, '24242c'); s.fill(ell(s, 277, 57, 5, 3), hexc('ecd0ba')); bar_(s, 281, 54, 285, 60, 'ffffff'); cups3(s, 214, 69, 26, .01, False); tcup(s, 146, 77, 1.2); tcup(s, 284, 77, 1.2); s.fill(s.rect(348, 6, 408, 74), hexc('eef0ec'), .92, lit=False); [bar_(s, x, 4, x + 2, 76, 'c8a860') for x in (347, 407)]; s.fill(s.poly([(368, 74), (370, 40), (386, 40), (389, 74)]), hexc('a8b8c4'), .9, lit=False); s.fill(s.disc(378, 33, 8), hexc('9ab8a8'), .9, lit=False); return s
@scene
def ldn_sham():
    """활짝 열린 서쪽 창: 식탁을 사이에 두고 마주 선 두 사람, 의자에 앉아 잔을 든 구경꾼"""
    s = toproom(7141); bar_(s, 28, 0, 112, 80, 'ffffff'); s.fill(s.rect(32, 0, 108, 78), s.vgrad([(0, hexc('5cb0e0')), (50, hexc('c8ecf0')), (78, hexc('fff0c8'))]), lit=False); r = rnd(7142); [s.fill(s.rect(32 + i * 8.6, 78 - h, 40 + i * 8.6, 78), hexc(c), lit=False) for i, (h, c) in enumerate(((7, 'c8b89c'), (11, 'b8604a'), (5, 'd8ccb0'), (9, 'a89a88'), (13, 'c8b89c'), (6, 'b8604a'), (10, 'd8ccb0'), (5, 'a89a88'), (8, 'c8b89c')))]; [s.fill(ell(s, x, y, w, 2.6), hexc('ffffff'), .95, lit=False) for x, y, w in ((56, 18, 13), (64, 15, 9), (92, 30, 9))]
    poly_(s, [(28, 0), (14, -4), (14, 88), (28, 80)], 'e8e0d0'); poly_(s, [(17, 2), (26, 4), (26, 76), (17, 82)], 'bfe4ec'); poly_(s, [(112, 0), (126, -4), (126, 88), (112, 80)], 'e8e0d0'); poly_(s, [(114, 4), (123, 2), (123, 82), (114, 76)], 'bfe4ec'); wtable(s, 206, 80, 66, 18); pot26(s, 206, 80, .8); tae(s, 92, 101, 8.0, arm='out'); han(s, 158, 101, 8.2); line_(s, [(147, 50), (126, 46)], 5, '1c1d26'); s.fill(s.disc(124, 46, 2.6), hexc('f0dccb'))
    [line_(s, [(118 - i * 3, 36 + i * 8), (132 + i * 2, 34 + i * 9)], 1, 'ffffff', .9, False) for i in range(3)]; wchair(s, 322, 101, 2.0, -1); ash(s, 320, 98, 7.8); bar_(s, 304, 74, 336, 101, 'd2bc92'); [bar_(s, q, 84, q + 3, 101, 'c8c0b0') for q in (312, 330)]; bar_(s, 306, 78, 336, 83, 'fbf8f0'); [line_(s, [(320 + a, 78), (308 + a, 84), (306 + a, 99)], 6, '1a1a20') for a in (0, 9)]; tcup(s, 300, 56, 1.3); line_(s, [(309, 54), (302, 57)], 4, '24242c'); return s
@scene
def ldn_fall():
    """4초: 탑의 하얀 벽을 따라 떨어지는 사람과 까마득한 마당의 색색 이불보"""
    s = june16(7151, 40, ((60, 12, 30), (330, 10, 26)), ((90, 26, 1.0), (374, 22, .9))); s.fill(ONE(), s.vgrad([(0, hexc('7cc4e8')), (H, hexc('dcf0dc'))])); [[s.fill(ell(s, x + a * w, y + b * 4, w * c, 4 * e), hexc('ffffff'), .96, lit=False) for a, b, c, e in ((0, 0, .6, 1), (-.5, .5, .42, .7), (.5, .4, .46, .8))] for x, y, w in ((60, 14, 30), (350, 10, 26))]
    r = rnd(7152); s.fill(s.Y > 62, hexc('c8bc9c')); [bar_(s, x, 62 + (i % 4) * 10, x + r.uniform(14, 26), 69 + (i % 4) * 10, ('b8604a', 'a89a88', 'd8ccb0', '8a8a88', 'c87a5a')[i % 5]) for i, x in enumerate(np.tile(np.arange(-6, W, 27), 4))]; s.fill(s.poly([(250, H), (300, 62), (330, 62), (372, H)]), hexc('6ab4bc')); poly_(s, [(96, H), (120, 70), (238, 70), (256, H)], 'd8d0b8'); cottage(s, 220, 84, .5); sheet26(s, 168, 89, 32, 7, 7153)
    [(s.fill(s.disc(168 + 36 * np.cos(a), 88 + 9 * np.sin(a), 2.2), hexc(c)), bar_(s, 166.6 + 36 * np.cos(a), 89 + 9 * np.sin(a), 169.4 + 36 * np.cos(a), 93 + 9 * np.sin(a), d)) for a, c, d in ((0, 'b03a30', 'ffc040'), (.8, '6a4a34', '3a5a9a'), (1.57, '84847f', '3a6480'), (2.35, '2a2a30', '6a4a3a'), (3.14, 'f4f4f8', 'f0f0ea'), (3.9, 'd8c070', '5ab0c0'), (4.7, '4a3428', '8a8074'), (5.5, '9a9a9c', '6a6a70'))]
    poly_(s, [(0, 0), (86, 0), (64, H), (0, H)], 'f8f4e8'); poly_(s, [(70, 0), (86, 0), (64, H), (52, H)], 'd8ccb0'); [line_(s, [(8 + i * 15, 0), (4 + i * 11, H)], 1, 'd0c4a8', .9) for i in range(5)]; bar_(s, 14, 4, 48, 20, 'ffffff'); s.fill(s.rect(17, 6, 45, 18), hexc('7cbfe4'), lit=False); han(s, 34, 38, 3.0) if False else None; s.fill(s.disc(40, 11, 4), hexc('f4f4f8'), lit=False); line_(s, [(42, 16), (64, 21)], 3, '1c1d26'); s.fill(s.disc(66, 21, 2), hexc('f0dccb'))
    c, d = 178, 38; [line_(s, [(c + a, 2), (c + a, 16 + b)], 1, 'ffffff', .85, False) for a, b in ((-30, 0), (-18, 6), (-4, -2), (10, 4), (24, 0))]; poly_(s, [(c - 14, d - 5), (c + 12, d - 8), (c + 14, d + 6), (c - 12, d + 8)], '2c3f66'); s.fill(s.disc(c + 22, d - 2, 8), hexc('e6c6ac')); poly_(s, [(c + 18, d - 10), (c + 30, d - 9), (c + 33, d - 1), (c + 28, d + 4), (c + 25, d - 4)], '4a9e68', 1, False); [line_(s, p, 5, '2c3f66') for p in ([(c + 8, d - 6), (c + 4, d - 20)], [(c + 9, d + 4), (c + 20, d + 16)])]; [line_(s, p, 6, '20242e') for p in ([(c - 13, d - 1), (c - 30, d - 12)], [(c - 13, d + 5), (c - 32, d + 6)])]; [s.fill(s.disc(*p, 2.4), hexc('e6c6ac')) for p in ((c + 3, d - 22), (c + 22, d + 18))]; line_(s, [(168, 58), (150, 40)], 3, '2a2a34') ; return s
@scene
def ldn_room():
    """닫힌 창과 남은 두 사람: 돌려받은 방석, 접시에 싼 과자, 비어 있는 첫째 의자"""
    s = toproom(7161); wtable(s, 214, 78, 96, 20); tcup(s, 190, 78, 1.2); tcup(s, 238, 78, 1.2); poly_(s, [(204, 77), (226, 77), (222, 66), (215, 63), (208, 66)], 'f4e6c4'); line_(s, [(209, 67), (221, 67)], 1, 'c0342c'); wchair(s, 70, 100, 2.2, 1); s.lamps.append((70, 60, 40, hexc('ffffff'), .5)); han(s, 142, 101, 8.1); poly_(s, [(128, 74), (156, 74), (158, 82), (126, 82)], '3a9ab0'); s.fill(ell(s, 142, 74, 14, 2.4), hexc('6ac0d0')); bar_(s, 150, 80, 156, 84, 'ffffff'); ash(s, 302, 101, 8.0); bar_(s, 336, 4, 398, 70, 'ffffff'); s.fill(s.rect(340, 8, 394, 66), s.vgrad([(8, hexc('7cbfe4')), (66, hexc('f4ecc8'))]), lit=False); bar_(s, 366, 8, 368, 66, 'ffffff'); bar_(s, 362, 38, 372, 41, 'c8a860'); return s
# ================================================================ 크리스마스 저녁
def xstar(s, x, y, r=5): line_(s, [(x, 0), (x, y - r)], 1, 'd8c8a0'); a = [(x + (r if i % 2 == 0 else r * .45) * np.sin(i * np.pi / 5), y - (r if i % 2 == 0 else r * .45) * np.cos(i * np.pi / 5)) for i in range(10)]; s.glowfill(s.poly(a), hexc('ffc860'), .9); s.lamps.append((x, y, 34, hexc('ffd080'), .5))
def night26(seed):
    s = ktable(seed); s.t = dict(s.t, amb=.60, ambc=(1.08, .96, .82)); bar_(s, 34, 10, 110, 56, 'a84a3c'); [bar_(s, x, 10, x + 3, 56, '8a3a30') for x in range(38, 110, 9)]; bar_(s, 30, 8, 114, 12, 'c89a4a'); [xstar(s, x, y) for x, y in ((136, 14), (180, 20), (226, 12), (272, 20), (318, 14))]; return s
@scene
def ldn_night():
    """불씨를 넣은 과자 별, 촛불 하나와 케이크 두 조각, 현관에 앉은 주황색 손님"""
    s = night26(7171); wtable(s, 206, 78, 96, 22); s.fill(ell(s, 206, 78, 48, 4.6), hexc('d8a068')); tae(s, 146, 101, 7.9); han(s, 268, 101, 8.1); [(s.fill(ell(s, x, 78, 9, 2), hexc('ffffff')), poly_(s, [(x - 5, 77), (x + 6, 77), (x + 6, 71), (x - 5, 72)], 'c8885a'), bar_(s, x - 5, 70.4, x + 6, 72, 'fff4e4')) for x in (186, 228)]; candle26(s, 206, 77); poly_(s, [(238, 77), (254, 77), (252, 73), (240, 73)], 'fff8e4'); bar_(s, 336, 30, 340, 98, 'a87c4c'); s.fill(s.Y > 98, hexc('6a4c34'))
    kal(s, 372, 111, 6.6); bar_(s, 352, 94, 392, H, '9a7450'); s.fill(ell(s, 372, 95, 15, 5), hexc('e07a20')); poly_(s, [(366, 88), (379, 88), (380, 94), (365, 94)], 'fffaf0'); [line_(s, [(368, 89.6 + i * 1.5), (377, 89.6 + i * 1.5)], 1, '6a7a94') for i in range(3)]; [s.fill(ell(s, x, 99, 4.4, 1.8), hexc('4a3a30')) for x in (346, 354)]; cat(s, 326, 99, 1.4, '3a3a42', 1, True); return s
def candle26(s, x, y): bar_(s, x - 1.4, y - 12, x + 1.4, y, 'fff8e8'); s.glowfill(ell(s, x, y - 15, 1.8, 3.4), hexc('ffd070'), 1.0); s.lamps.append((x, y - 15, 90, hexc('ffcc80'), .8))
@scene
def ldn_radio():
    """식탁의 라디오: 둘러앉은 사람들, 등불에 비춘 이름 칸이 하얀 헌터증"""
    s = night26(7181); T = 76
    for f, x, k in ((hs, 118, 6.4), (yuan, 150, 6.0), (goc, 252, 6.3), (mesha, 284, 5.8), (asl, 318, 6.5)): f(s, x, 94, k, **({'spear': False} if f is yuan else {}))
    s.fill(ell(s, 206, T + 6, 116, 11), hexc('b87c4c')); s.fill(ell(s, 206, T + 4, 114, 9), hexc('d8a068')); [bar_(s, x, T + 14, x + 5, H, '8a5a34') for x in (124, 284)]; bar_(s, 184, 52, 230, 80, '8a5434'); bar_(s, 184, 52, 230, 54, 'b8784c'); s.glowfill(s.rect(188, 57, 226, 64), hexc('ffd890'), .9); line_(s, [(206, 57), (206, 64)], 1, 'c0342c', 1, False); [s.fill(s.disc(x, 72, 3), hexc('e8c890')) for x in (194, 220)]; [bar_(s, 200 + i * 3, 68, 201 + i * 3, 77, '4a2c20') for i in range(5)]; line_(s, [(222, 52), (240, 30)], 1, 'c8c8c8')
    tae(s, 70, 101, 7.8); han(s, 32, 101, 8.0); ver(s, 368, 101, 6.9); ember(s, 344, 74, 1.4, 60, .7); poly_(s, [(332, 44), (358, 43), (359, 58), (333, 59)], 'dfe8f0'); bar_(s, 335, 47, 342, 55, '4a9e68'); bar_(s, 345, 48, 356, 51, 'ffffff', 1, False); [line_(s, [(345, 53.4 + i * 2), (354, 53 + i * 2)], 1, '8a98ac') for i in range(2)]; return s
# ================================================================ 멎은 토요일의 런던
@scene
def ldn_park():
    """공원의 잔디밭: 담요들, 혼자 앉아 길 쪽을 보는 아이, 떠 있는 원반"""
    s = june16(7201, 44, ((60, 10, 28), (210, 14, 30), (360, 9, 24)), ((120, 24, 1.0),)); [s.fill(ell(s, x, y, w, w * .7), hexc(c)) for x, y, w, c in ((20, 36, 34, '6a9a50'), (70, 40, 26, '7cac5c'), (330, 38, 34, '6a9a50'), (386, 34, 32, '7cac5c'), (280, 42, 20, '8cb868'))]; [bar_(s, x - 2, 40, x + 2, 56, '7a5a40') for x in (20, 70, 330, 386)]; grass(s, 52, 7202); s.fill(ell(s, 206, 54, 70, 3.4), hexc('a8dce0'))
    for x, y, w, c in ((40, 66, 26, 'e8483c'), (112, 63, 22, '4a7ab0'), (300, 65, 26, 'e0b850'), (376, 70, 26, '5a9a6a'), (70, 86, 30, 'f0b0a0'), (346, 92, 32, '4a7ab0')): poly_(s, [(x - w, y + 5), (x + w, y + 5), (x + w - 6, y - 3), (x - w + 6, y - 3)], c); [line_(s, [(x - w + 6 + i * 9, y - 3), (x - w + i * 10, y + 5)], 1, 'ffffff', .5) for i in range(int(w / 5))]
    sitters(s, [(32, 68, 4.2), (50, 67, 4.2), (106, 64, 3.8), (120, 65, 3.8), (292, 67, 4.2), (310, 66, 4.2), (368, 72, 4.4), (386, 71, 4.4), (60, 89, 5), (82, 88, 5), (336, 94, 5.2), (358, 95, 5.2)], 7203); poly_(s, [(166, 100), (252, 100), (240, 84), (178, 84)], 'fff0c8'); [line_(s, [(180 + i * 12, 84), (170 + i * 15, 100)], 1, 'e8483c', .8) for i in range(6)]
    kid(s, 206, 103, 9.0); s.fill(s.rect(190, 90, 222, 103), hexc('fff0c8')); s.fill(ell(s, 206, 92, 13, 5), hexc('f8e08a')); [s.fill(ell(s, x, 97, 3.6, 1.6), hexc('d8302c')) for x in (238, 246)]; s.fill(ell(s, 262, 36, 7, 2), hexc('ff7a4a')); sidesun(s, .45); return s
@scene
def ldn_tube():
    """지하철역: 가득 찬 에스컬레이터, 둥근 표지, 노선도"""
    s = Scene('xt', 7211); s.t = dict(s.t, amb=.86); s.fill(ONE(), hexc('e8e4d4')); [bar_(s, x, 0, x + 1, H, 'c8c4b0', .8) for x in range(0, W, 13)]; [bar_(s, 0, y, W, y + 1, 'c8c4b0', .8) for y in range(5, H, 9)]; bar_(s, 0, 12, W, 18, '2a6a4c'); poly_(s, [(96, H), (170, 14), (250, 14), (330, H)], '8a8a90'); poly_(s, [(112, H), (178, 14), (208, 14), (208, H)], '5a5a64'); poly_(s, [(214, H), (212, 14), (244, 14), (314, H)], '5a5a64')
    for i in range(13): t = i / 12; y = 18 + t ** 1.5 * 84; bar_(s, 178 - t ** 1.5 * 64, y, 207, y + 1.4 + t * 2, 'b8b8c0'); bar_(s, 213, y, 244 + t ** 1.5 * 68, y + 1.4 + t * 2, 'b8b8c0')
    r = rnd(7212); [fig(s, 236 + t * 44, 26 + t * 74, 1.8 + t * 4.4, hair=('2a2622', '8a6a4a', 'c8a050', '4a3428')[i % 4], coat=('d86a4a', '4a7ab0', 'e0b850', '7a9a6a', 'c890a0')[i % 5]) for i, t in enumerate((0, .18, .4, .68, 1.0))]; [fig(s, 194 - t * 32, 26 + t * 74, 1.8 + t * 4.4, hair=('c8a050', '2a2622', '8a6a4a')[i % 3], coat=('f0e8d8', '6a5a8a', '3a8a7a')[i % 3]) for i, t in enumerate((.08, .3))]
    [bar_(s, x, 34 + i * 0, x + 26, 68, ('d86a4a', '4a7ab0', 'e0b850')[i]) for i, x in enumerate((342, 374))]; [ktext(s, t, x, y, .62, 'ffffff', 0, .95) for t, x, y in (('왼쪽', 344, 38), ('비움', 344, 50), ('틈', 380, 38), ('조심', 376, 50))]; s.fill(np.abs(np.hypot(s.X - 48, s.Y - 46) - 17) < 4.4, hexc(LRED)); bar_(s, 24, 41, 72, 51, '2a4a9a'); bar_(s, 30, 45, 66, 47, 'ffffff'); han(s, 108, 101, 7.8); [s.lamps.append((x, 6, 80, hexc('fff8e0'), .3)) for x in (100, 206, 312)]; return s
@scene
def ldn_toy():
    """장난감 가게: 다섯 층의 빨간 진열장, 문 앞의 곰 탈, 멎은 비눗방울"""
    s = Scene('vj', 7221); s.fill(ONE(), hexc('c02c2c')); [bar_(s, 0, y, W, y + 3, 'f0c860') for y in (0, 30, 60)]; r = rnd(7222)
    for j, (y0, y1) in enumerate(((3, 30), (33, 60))):
        for i in range(9):
            x = 4 + i * 46; bar_(s, x, y0 + 2, x + 40, y1 - 1, 'fff0c8'); k = (i + j * 2) % 5; c = ('4a7ab0', 'e0a840', '5a9a6a', 'd86a4a', '8a6ab0')[(i + j) % 5]
            if k == 0: s.fill(ell(s, x + 20, y1 - 8, 9, 7), hexc('b87c4c')); s.fill(s.disc(x + 20, y1 - 17, 5.4), hexc('c88c5a')); [s.fill(s.disc(x + 20 + d * 4.6, y1 - 21, 2.2), hexc('b87c4c')) for d in (-1, 1)]
            elif k == 1: [bar_(s, x + 5 + q * 10, y1 - 10 - (q % 2) * 9, x + 14 + q * 10, y1 - 1 - (q % 2) * 9, ('d8302c', '4a7ab0', 'f0c860')[q]) for q in range(3)]; bar_(s, x + 5, y1 - 10, x + 34, y1 - 1, c)
            elif k == 2: bar_(s, x + 7, y1 - 12, x + 32, y1 - 4, c); bar_(s, x + 22, y1 - 18, x + 32, y1 - 12, c); [s.fill(s.disc(x + 11 + q * 9, y1 - 3, 3), hexc('26242a')) for q in range(3)]
            elif k == 3: s.fill(s.disc(x + 20, y1 - 11, 9), hexc(c)); s.fill(s.rect(x + 11, y1 - 12, x + 29, y1 - 10), hexc('ffffff'))
            else: poly_(s, [(x + 20, y1 - 24), (x + 31, y1 - 12), (x + 20, y1 - 3), (x + 9, y1 - 12)], c); line_(s, [(x + 20, y1 - 24), (x + 20, y1 - 3)], 1, 'ffffff')
    s.fill(s.Y > 63, s.vgrad([(63, hexc('e8d4b0')), (H, hexc('d0b488'))])); [[bar_(s, x + (j % 2) * 20, 63 + j * 10, x + 20 + (j % 2) * 20, 73 + j * 10, 'c89a78', .5) for x in range(0, W, 40)] for j in range(4)]; fig(s, 126, 101, 8.0, hair='b87c4c', coat='c88c5a', legs='b87c4c', skin='c88c5a', arm='up'); [s.fill(s.disc(126 + d * 9, 27, 4), hexc('b87c4c')) for d in (-1, 1)]; [s.fill(s.disc(126 + d * 4, 36, 1.4), hexc('1c1a20')) for d in (-1, 1)]; s.fill(ell(s, 126, 41, 4, 2.6), hexc('f0d8b0')); poly_(s, [(117, 46), (135, 46), (126, 50)], LRED)
    [(s.fill(np.abs(np.hypot(s.X - x, s.Y - y) - q) < .8, hexc('ffffff'), .9, lit=False), s.fill(s.disc(x - q * .4, y - q * .4, 1), hexc('ffffff'), lit=False)) for x, y, q in ((166, 48, 5), (182, 34, 7), (204, 54, 4), (224, 40, 6), (250, 28, 5), (156, 24, 3.4))]; kid(s, 212, 101, 7.6, 'c8a050', '4a7ab0'); hs(s, 296, 101, 7.2); mesha(s, 336, 101, 6.6); bar_(s, 366, 74, W, H, 'a83028'); bar_(s, 362, 71, W, 76, 'f0c860'); s.lamps.append((205, 30, 160, hexc('fff0c8'), .35)); return s
@scene
def ldn_museum():
    """박물관의 큰 홀: 천장에 걸린 고래의 뼈, 그 밑에 줄 선 아이들"""
    s = Scene('xt', 7231); s.t = dict(s.t, amb=.9); s.fill(ONE(), s.vgrad([(0, hexc('d8c4a0')), (H, hexc('e8d8b8'))])); [s.fill(np.abs(np.hypot((s.X - x) / 1.0, (s.Y - 40) / 1.2) - 24) < 2 if False else (np.hypot((s.X - x) / 20, (s.Y - 44) / 30) < 1) & (s.Y < 74), hexc('b89c74')) for x in (30, 88, 146, 204, 262, 320, 378)]; [s.fill((np.hypot((s.X - x) / 16, (s.Y - 46) / 27) < 1) & (s.Y < 74), hexc('8cc0d8' if x == 204 else '8a7050'), lit=x != 204) for x in (30, 88, 146, 204, 262, 320, 378)]
    [bar_(s, x - 3, 30, x + 3, 74, 'c8b088') for x in (1, 59, 117, 175, 233, 291, 349, 407)]; s.fill(s.Y > 73, s.vgrad([(73, hexc('c8b48c')), (H, hexc('e0cca0'))])); [[poly_(s, [(x, 73 + j * 9), (x + 11, 73 + j * 9), (x + 11, 82 + j * 9), (x, 82 + j * 9)], 'a89068', .5) for x in range((j % 2) * 11, W, 22)] for j in range(4)]
    B = 'f8f4e6'; pts = [(66 + i * 9, 24 - 7 * np.sin(i / 27 * np.pi) + i * .35) for i in range(28)]; line_(s, pts, 5, B); [line_(s, [(x, y), (x - 3, y + 15 - abs(i - 8) * .9), (x + 3, y + 21 - abs(i - 8) * 1.4)], 2, B) for i, (x, y) in enumerate(pts[6:20])]; [line_(s, [(x, y - 1), (x + 1, y - 6)], 2, B) for x, y in pts[::2]]; poly_(s, [(66, 16), (34, 24), (10, 36), (30, 34), (68, 30)], B); line_(s, [(70, 32), (40, 44), (12, 42)], 3, B); s.fill(s.disc(56, 24, 2.4), hexc('8a7050')); poly_(s, [(312, 30), (344, 16), (336, 32), (346, 46)], B); [line_(s, [(x, 0), (x, 16)], 1, '6a5a44', .8) for x in (110, 200, 290)]
    [fig(s, 86 + i * 24, 100 - (i % 2) * 3, 4.4 + (i % 3) * .3, hair=('2a2622', 'c8a050', '8a6a4a', '4a3428')[i % 4], coat=('d86a4a', '4a7ab0', 'e0b850', '5a9a6a', 'c890a0')[i % 5], legs='4a4a5a') for i in range(9)]; fig(s, 316, 101, 6.0, hair='c8c0b8', coat='6a5a8a', legs='4a4a5a', arm='up'); eze(s, 360, 101, 7.0); s.lamps.append((204, 30, 120, hexc('fff4d8'), .4)); return s
@scene
def ldn_cast():
    """방송국의 지하 스튜디오: 켜진 ‘방송 중’ 등, 커다란 마이크, 유리 너머의 조정실"""
    s = Scene('vi', 7241); s.t = dict(s.t, amb=.74); s.fill(ONE(), hexc('4a5a68')); [[poly_(s, [(x, y), (x + 9, y), (x + 4.5, y + 7)], '3a4854', .9) for x in range((y // 9 % 2) * 6, W, 12)] for y in range(0, 74, 9)]; bar_(s, 34, 10, 176, 60, 'c8b088'); s.fill(s.rect(38, 14, 172, 56), hexc('2a343c')); s.glowfill(s.rect(38, 14, 172, 56), hexc('ffe0a0'), .24); [bar_(s, 44 + i * 9, 46, 49 + i * 9, 55, ('5a8a6a', 'c86a4a', 'c8a050')[i % 3]) for i in range(14)]; fig(s, 104, 74, 5.2, hair='6a4a34', coat='c8b088'); bar_(s, 38, 46, 172, 56, '5a4a3c'); bar_(s, 34, 56, 176, 60, 'c8b088'); bar_(s, 84, 60, 124, 76, '414f5b'); [s.glowfill(s.disc(46 + i * 9, 51, 1.6), hexc(('ff6a4a', '8ae08a', 'ffd060')[i % 3]), .9) for i in range(14)]
    bar_(s, 196, 8, 266, 26, '3a1c1c'); s.glowfill(s.rect(199, 10, 263, 24), hexc('ff4a3a'), .85); ktext(s, '방송 중', 207, 9, .92, 'ffffff'); s.lamps += [(231, 18, 80, hexc('ff8a70'), .5), (230, 50, 110, hexc('ffe0a8'), .7)]; s.fill(s.Y > 80, hexc('6a4a3a')); table(s, 180, 352, 78, 22, 'b8824e', 2); bar_(s, 262, 40, 278, 66, 'c8ccd0'); [bar_(s, 262, y, 278, y + 1.4, '6a7078') for y in range(43, 66, 4)]; s.fill(ell(s, 270, 40, 8, 5), hexc('dfe4e8')); bar_(s, 268, 66, 272, 77, '8a9098'); s.fill(ell(s, 270, 77.6, 10, 2), hexc('8a9098'))
    [poly_(s, [(x, 78), (x + 22, 78), (x + 20, 74), (x + 2, 74)], 'fffaf0') for x in (200, 228)]; [line_(s, [(203, 75 + i), (218, 75 + i)], 1, '6a7a94', .7) for i in (0, 1.6)]; tcup(s, 306, 78, 1.3); wclock(s, 322, 22, 12, 4, 12); chair(s, 300, 100, 1.6, '7a4c30'); fig(s, 382, 101, 7.0, hair='c8a050', coat='8a5a6a'); [s.fill(s.disc(382 + d * 9, 45, 3.4), hexc('26242a')) for d in (-1, 1)]; line_(s, [(374, 38), (382, 33), (390, 38)], 2, '26242a'); return s
@scene
def ldn_foot():
    """탑 아래: 까마득한 벽, 문고리의 쪽지, 바닥에 분필로 그린 사방치기"""
    s = june16(7251, 40, ((330, 10, 30), (60, 12, 26)), ((300, 24, 1.0), (366, 32, .9))); roofs(s, 52, 7252); palace(s, 236, W, 70, 28); pave(s, 68, 7253); poly_(s, [(104, 72), (236, 72), (226, -4), (114, -4)], 'd8c08c'); [line_(s, [(118 + i * 13, -4), (109 + i * 15, 72)], 1, 'b09a68', .9) for i in range(9)]; [bar_(s, 100, y, 240, y + 2.4, 'f0dca8') for y in (16, 44)]; [bar_(s, 124 + i * 30, 22, 134 + i * 30, 40, '6a7a88') for i in range(4)]; bar_(s, 98, 66, 242, 74, 'c8ac74')
    bar_(s, 150, 40, 190, 72, '8a7448'); s.fill(ell(s, 170, 42, 20, 10), hexc('8a7448')); bar_(s, 154, 44, 186, 72, '5a3a28'); s.fill(ell(s, 170, 45, 16, 8), hexc('5a3a28')); line_(s, [(170, 38), (170, 72)], 1, '3a2418'); s.fill(s.disc(175, 59, 1.6), hexc('e8c060')); poly_(s, [(177, 58), (187, 57), (187, 65), (178, 66)], 'ffffff')
    P = lambda u, v: (262 + u * 26 + v * -10, 80 + v * 11) ; q = [(0, 0), (1, -.5), (1, .5), (2, 0), (3, -.5), (3, .5), (4, 0), (5, 0)]
    for i, (u, v) in enumerate(q): x = 208 + u * 27; y = 88 + v * 11; poly_(s, [(x, y - 5), (x + 26, y - 5), (x + 23, y + 5.6), (x - 3, y + 5.6)], 'e8e0cc', .5); line_(s, [(x, y - 5), (x + 26, y - 5), (x + 23, y + 5.6), (x - 3, y + 5.6), (x, y - 5)], 1, 'ffffff', 1, False); ktext(s, str(i + 1), x + 9, y - 6.4, .74, ('f0483c', '2a7ac8', '3a9a5a')[i % 3])
    fig(s, 372, 101, 5.4, hair='2a2622', coat='e0b850', arm='up'); tae(s, 60, 101, 7.8); sidesun(s, .4); return s
@scene
def ldn_pier():
    """유람선 선착장: 손글씨가 붙은 매표소, 한곳을 보고 선 줄, 묶인 배"""
    s = june16(7261, 46, ((70, 10, 28), (230, 14, 30)), ((180, 20, 1.0), (330, 16, 1.0))); roofs(s, 50, 7262); thames(s, 54, 84, 7263); eye26(s, 360, 26, 20); bar_(s, 214, 62, 372, 76, 'fbfbf4'); poly_(s, [(208, 74), (384, 74), (374, 84), (218, 84)], '2a5a8a'); bar_(s, 224, 50, 354, 64, 'e8f0f0'); [bar_(s, 230 + i * 12, 53, 239 + i * 12, 60, '4a7a8c') for i in range(10)]; bar_(s, 214, 72, 378, 75, LRED); [bar_(s, 228 + i * 26, 44, 229.6 + i * 26, 51, 'c8c8c8') for i in range(5)]
    s.fill(s.Y > 84, s.vgrad([(84, hexc('a8845c')), (H, hexc('8a6844'))])); [bar_(s, x, 84, x + 1, H, '6a4e34', .8) for x in range(0, W, 13)]; bar_(s, 18, 26, 98, 88, '2a7a6a'); poly_(s, [(10, 28), (106, 28), (96, 16), (20, 16)], LRED); [poly_(s, [(10 + i * 16, 28), (18 + i * 16, 28), (22 + i * 14, 16), (15 + i * 14, 16)], 'ffffff') for i in range(6)]; bar_(s, 26, 34, 90, 66, 'fff0c8'); s.fill(s.rect(29, 37, 87, 63), hexc('8ab4bc')); fig(s, 44, 84, 5.0, hair='8a6a4a', coat='3a5a8a'); bar_(s, 18, 66, 98, 88, '2a7a6a'); bar_(s, 22, 64, 94, 68, 'e8d8b0')
    poly_(s, [(58, 36), (92, 36), (91, 62), (58, 63)], 'fffff4'); ktext(s, '3분만', 60, 36, .74, 'c0342c'); ktext(s, '더', 70, 48, .74, 'c0342c'); [fig(s, x, 100 - (i % 2) * 2, 5.4, hair=('2a2622', 'c8a050', '8a6a4a', 'c8c0b8', '4a3428')[i % 5], coat=('d86a4a', '4a7ab0', 'e0b850', 'f0e8d8', 'c890a0')[i % 5], legs='4a4a5a') for i, x in enumerate((126, 148, 172, 196, 220))]; yuan(s, 296, 101, 6.6); [bar_(s, x, 74, x + 4, 90, '4a4a50') for x in (260, 392)]; line_(s, [(262, 78), (326, 86), (394, 78)], 1, 'e8d8b0'); sidesun(s, .45); return s
@scene
def ldn_tbridge():
    """반쯤 열리다 멎은 다리: 탑 두 개, 끝에 걸린 아이스크림 차"""
    s = june16(7271, 46, ((60, 10, 28), (206, 12, 34), (370, 10, 24)), ((150, 26, 1.0), (266, 32, .9))); roofs(s, 52, 7272); thames(s, 60, H, 7273); C, D = 'd8ccb0', 'b4a684'
    for x in (112, 298): bar_(s, x - 17, 14, x + 17, 80, C); bar_(s, x + 6, 14, x + 17, 80, D); [bar_(s, x - 11 + i * 12, y, x - 5 + i * 12, y + 9, '6a7a88') for i in range(2) for y in (20, 36)]; [poly_(s, [(x + a - 5, 14), (x + a, 0), (x + a + 5, 14)], '5a7a94') for a in (-13, 13)]; poly_(s, [(x - 9, 14), (x, -4), (x + 9, 14)], '5a7a94'); s.fill(ell(s, x, 66, 10, 14), hexc('6a7a88')); bar_(s, x - 24, 80, x + 24, 92, 'a89a7c')
    bar_(s, 129, 22, 281, 27, '6ab0d8'); [line_(s, [(129 + i * 12, 27), (135 + i * 12, 22), (141 + i * 12, 27)], 1, 'ffffff') for i in range(12)]; [line_(s, [(x0, 20), (x1, 62)], 2, '6ab0d8') for x0, x1 in ((95, -10), (315, W + 10))]; [bar_(s, a, 62, b, 68, '5a9ac4') for a, b in ((0, 96), (314, W))]; poly_(s, [(130, 62), (130, 69), (190, 40), (187, 34)], '5a9ac4'); poly_(s, [(280, 62), (280, 69), (222, 40), (225, 34)], '5a9ac4'); line_(s, [(130, 61), (187, 33)], 1, 'ffffff'); line_(s, [(280, 61), (225, 33)], 1, 'ffffff')
    a = -.46; q = lambda u, v: (176 + u * np.cos(a) - v * np.sin(a), 37 + u * np.sin(a) + v * np.cos(a)); poly_(s, [q(-13, -2), q(13, -2), q(13, -17), q(-13, -17)], 'fff4e8'); poly_(s, [q(-13, -2), q(13, -2), q(13, -7), q(-13, -7)], 'f0a0b8'); poly_(s, [q(-9, -9), q(3, -9), q(3, -15), q(-9, -15)], '6a98a8'); [s.fill(s.disc(*q(u, -1.6), 2.8), hexc('26242a')) for u in (-8, 8)]; poly_(s, [q(-2, -17), q(4, -17), q(1, -26)], 'd8a058'); s.fill(s.disc(*q(1, -27), 4.4), hexc('ffe0ec'))
    bus(s, 40, 63, .8); bus(s, 362, 63, .8, -1); s.fill(s.poly([(0, 98), (96, 90), (180, 96), (240, H), (0, H)]), hexc('b8a88c')); goc(s, 34, 101, 0.01) if False else None; asl(s, 58, 102, 6.6); hs(s, 100, 102, 6.2); sidesun(s, .4); return s
@scene
def ldn_globe():
    """지붕 없는 둥근 극장: 칼을 맞댄 채 멎은 배우 둘, 세 층의 관객"""
    s = Scene('vj', 7281); s.fill(ONE(), hexc('8a5a34')); s.fill(ell(s, 205, -14, 170, 26), s.vgrad([(0, hexc('6cb4e0')), (14, hexc('c8ecf0'))]), lit=False); [poly_(s, [(205 + d * 60, 8), (205 + d * 176, -2), (205 + d * 206, 14), (205 + d * 66, 14)], 'c8a45c') for d in (-1, 1)]; r = rnd(7282)
    for j, y in enumerate((16, 36, 56)):
        bar_(s, 0, y, W, y + 18, '3a241a'); [(s.fill(s.disc(x, y + 8, 3), hexc(('e6c6ac', 'c89a78', 'f0d4bc')[i % 3])), bar_(s, x - 3.4, y + 11, x + 3.4, y + 18, ('d86a4a', '4a7ab0', 'e0b850', '7a9a6a', 'c890a0')[(i + j) % 5]), s.fill(s.disc(x, y + 6.4, 3) & (s.Y < y + 7), hexc(('2a2622', 'c8a050', '8a6a4a', 'c8c0b8')[(i * 3 + j) % 4]))) for i, x in enumerate(np.arange(6, W, 11)) if abs(x - 205) > 78]; bar_(s, 0, y + 15, W, y + 20, 'a87444'); [bar_(s, x, y, x + 3, y + 20, 'c08a54') for x in range(20, W, 46) if abs(x - 205) > 78]
    bar_(s, 126, 8, 284, 76, '7a3c2c'); poly_(s, [(118, 12), (292, 12), (262, -4), (148, -4)], 'd8a848'); [bar_(s, x, 12, x + 7, 78, 'd8485c') for x in (138, 264)]; [bar_(s, x - 1, 10, x + 8, 15, 'f0d080') for x in (138, 264)]; bar_(s, 184, 34, 226, 76, '4a2418'); [poly_(s, [(170, 14), (240, 14), (236, 34), (222, 26), (205, 34), (188, 26), (174, 34)], '3a5a8a')]; poly_(s, [(108, 74), (302, 74), (324, 90), (86, 90)], 'c89a64'); bar_(s, 86, 90, 324, 99, '8a5a34'); [line_(s, [(205 + k * 16, 74), (205 + k * 20, 90)], 1, 'a87c4c', .8) for k in range(-5, 6)]
    fig(s, 180, 85, 5.8, hair='2a2622', coat='2a2a34', legs='3a3a48', arm='up'); fig(s, 230, 85, 5.8, hair='c8a050', coat='c0342c', legs='6a3a34'); line_(s, [(195, 31), (222, 45)], 2, 'f4f8fa', 1, False); line_(s, [(221, 49), (194, 40)], 2, 'f4f8fa', 1, False); line_(s, [(229 - 9, 49), (229 - 5, 48)], 3, 'c0342c'); [(s.fill(s.disc(x, 96, 4), hexc(('2a2622', 'c8a050', '8a6a4a', 'c8c0b8')[i % 4])), bar_(s, x - 5, 99, x + 5, H, ('d86a4a', '4a7ab0', 'e0b850')[i % 3])) for i, x in enumerate(range(8, W, 15))]; han(s, 356, 101, 7.6); s.lamps.append((205, 20, 140, hexc('fff4d0'), .3)); return s
@scene
def ldn_box():
    """빨간 전화 부스와 생선 튀김집: 끓는 모양 그대로 멎은 기름"""
    s = june16(7291, 40, ((60, 10, 26), (300, 9, 26)), ()); [bar_(s, x0, y, x1, 78, c) for x0, x1, y, c in ((0, 96, 6, 'c87a5a'), (96, 176, 14, 'e0d4bc'), (356, W, 10, 'b8604a'))]; [[bar_(s, x, y, x + 12, y + 16, 'ffffff'), bar_(s, x + 1.4, y + 1.4, x + 10.6, y + 14.6, '6a8a98')] for x in (12, 40, 68, 108, 142, 370, 392) for y in (18, 46)]; bar_(s, 176, 12, 356, 78, '2a6a7a'); bar_(s, 172, 12, 360, 28, 'f8e8c0'); ktext(s, '생선 튀김', 188, 11, 1.0, '2a5a7a'); bar_(s, 184, 34, 292, 66, 'fff0c8'); s.fill(s.rect(188, 37, 288, 63), hexc('8a6a50')); s.glowfill(s.rect(188, 37, 288, 63), hexc('ffd890'), .5)
    fig(s, 214, 72, 4.8, hair='8a6a4a', coat='ffffff', arm='up'); bar_(s, 184, 63, 292, 78, '2a6a7a'); bar_(s, 232, 52, 284, 63, 'b8bcc4'); s.fill(ell(s, 258, 52, 24, 3), hexc('e8b040')); [s.fill(s.disc(240 + i * 7, 48 - (i * 5) % 7, 1.8), hexc('ffe090'), lit=False) for i in range(6)]; [s.fill(ell(s, 248 + i * 16, 50, 7, 2.6), hexc('d88a30')) for i in range(2)]; bar_(s, 184, 63, 292, 67, 'e8d0a0'); bar_(s, 306, 34, 344, 78, '1c4a5a'); s.fill(s.rect(310, 38, 340, 66), hexc('ffe0a0'), lit=False); pave(s, 76, 7292, 'c8bca4', 'a89a80')
    x = 122; bar_(s, x - 19, 14, x + 19, 96, LRED); poly_(s, [(x - 21, 16), (x + 21, 16), (x + 16, 8), (x - 16, 8)], 'e84a40'); bar_(s, x - 15, 14, x + 15, 27, 'fff8e8'); ktext(s, '전화', x - 11, 14.4, .8, '2a2a34'); s.fill(s.rect(x - 14, 28, x + 14, 88), hexc('b8dce0')); [bar_(s, x - 14, y, x + 14, y + 1.6, LRED) for y in range(37, 88, 10)]; [bar_(s, x + a, 28, x + a + 1.6, 88, LRED) for a in (-7, 5)]; bar_(s, x - 5, 46, x + 6, 62, '2a2a34'); s.fill(s.disc(x, 53, 2.4), hexc('c8c8c8')); bar_(s, x + 11, 14, x + 19, 96, 'a82420', .6)
    fig(s, 184, 101, 6.0, hair='c8a050', coat='4a7ab0'); poly_(s, [(194, 66), (206, 66), (200, 80)], 'fffaf0'); [line_(s, [(197 + i * 2.4, 66), (196 + i * 3, 60)], 2, 'e8b040') for i in range(3)]; ver(s, 300, 101, 6.8); cat(s, 236, 99, 1.6, '3a3a42', 1); s.lamps.append((238, 50, 70, hexc('ffd890'), .4)); return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(S26); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S26[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
