# 본 게임에서 가장 중요한 장면의 큰 그림 (key_kit). 사용: python3 tools/pixel/keys_main.py <폴더> [이름 …]
# 파일은 main/img/keys/<이름>.png. 같은 이름의 장면·보스 그림 대신 크게 나온다 (main/js/game-ui.js plate).
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from key_kit import *
from key_kit import _mix
K = {}
def key(f): K[f.__name__] = f; return f
def rnd(n): return np.random.default_rng(n)


@key
def car_serpent():
    """물에 잠긴 폐역. 열차가 통째로 입이 되어 물 위로 솟는다. 앞에 두 사람"""
    s = Key(11, sun=(.2, -.9), rimdir=(1, -1), rimcol='b8ffe4', rimk=.55)
    s.sky([(0, '020807'), (60, '0b2220'), (118, '1d4a44')]); s.halo(330, 70, 230, '7affd0', .34)
    r = rnd(3)
    for i, x in enumerate(range(-10, 600, 74)):                                             # 기둥과 천장
        p = s.poly([(x, 0), (x + 24, 0), (x + 20, 122), (x + 4, 122)]); s.solid(p, ramp('06100f', '0f2422', '1c3e3a', '34625a'), 5, tex=2, texs=(9, 5), seed=i, rim=.2)
        s.paint(p & (np.abs(s.Y - 40) < 2.2), 'b0903a', .7)
    s.solid(s.poly([(0, 0), (KW, 0), (KW, 10), (0, 15)]), ramp('030807', '0a1816', '16302c'), 4, tex=2, texs=(20, 4), rim=0)
    for x0 in (60, 214, 420): s.paint(s.poly([(x0, 13), (x0 + 60, 12), (x0 + 60, 15), (x0, 16)]), 'e4fff4', .95, .9); s.shaft([(x0, 14), (x0 + 60, 13), (x0 + 110, 125), (x0 - 40, 125)], 'a8ffe0', .11, 6)
    body = ramp('0c1a1a', '27423f', '4e7a72', '8cb8a8', 'd8f4e4', 'ffffff')
    seg = [(560, 40, 46), (520, 92, 42), (470, 60, 44)]                                      # 뒤로 구불거리는 객차
    for i, (cx, cy, rr) in enumerate(seg):
        a = (-14, 12, -20)[i]; m = s.poly([(cx + u * np.cos(np.deg2rad(a)) - v * np.sin(np.deg2rad(a)), cy + u * np.sin(np.deg2rad(a)) + v * np.cos(np.deg2rad(a))) for u, v in ((-rr, -17), (rr, -17), (rr, 17), (-rr, 17))])
        s.solid(m, body, 6, tex=1.4, texs=(12, 4), seed=20 + i); ca, sa = np.cos(np.deg2rad(a)), np.sin(np.deg2rad(a))
        for u in (-30, -12, 6, 24):
            q = s.poly([(cx + (u + p) * ca - (v) * sa, cy + (u + p) * sa + v * ca) for p, v in ((0, -10), (13, -10), (13, 2), (0, 2))]); s.paint(q, 'fff0a8', 1, .55)
    up = s.poly([(250, 66), (262, 22), (300, 6), (372, 4), (436, 30), (470, 62), (440, 80), (330, 62)]); lo = s.poly([(262, 104), (330, 106), (440, 80), (470, 92), (440, 122), (360, 142), (286, 138), (258, 122)])
    s.paint(s.poly([(256, 62), (330, 60), (446, 76), (446, 92), (330, 108), (262, 108)]), '010404')            # 목구멍
    for i in range(9): s.paint(s.poly([(300 + i * 15, 80 + i * .6), (308 + i * 15, 80 + i * .6), (308 + i * 15, 83), (300 + i * 15, 83)]), 'fff6c0', .9 - i * .06, .7)      # 안쪽 객실등
    s.halo(420, 84, 60, 'ffe890', .25)
    s.solid(up, body, 12, tex=1.3, texs=(40, 3), seed=31, base=.5); s.solid(lo, body, 10, tex=1.3, texs=(40, 3), seed=32, base=.34)
    for a, b in (((262, 50), (468, 66)), ((262, 55), (466, 70))): s.paint(up & s.line([a, b], 2), 'c8a02e', .8)                                          # 노선 띠
    for x in (372, 398, 404, 430): s.paint(up & s.line([(x, 6), (x + 4, 76)], 1), '1a302c', .8)                                                              # 문틈
    s.paint(lo & s.line([(262, 124), (450, 108)], 1), '10201e', .8); s.paint((up | lo) & (s.noise(5, 5, 2, seed=40) > .74), '5a3a22', .5)                   # 녹
    for q in ([(280, 24), (316, 16), (322, 32), (290, 40)], [(330, 14), (362, 13), (364, 30), (334, 31)]): m = s.poly(q); s.paint(m, 'ffe27a', 1, .8); s.paint(m & (s.X + s.Y * .6 < q[0][0] + q[0][1] * .6 + 12), 'ffffff', .8)   # 앞유리 = 눈
    s.paint(s.poly([(378, 22), (424, 34), (424, 42), (378, 30)]), '0a1010'); [s.paint(s.rect(382 + i * 5, 26 + i * 1.2, 385 + i * 5, 30 + i * 1.2), 'ff9a3a', 1, .7) for i in range(8)]       # 행선판
    teeth = ramp('3a6a5c', '86c8b0', 'd8ffee', 'ffffff')
    for i in range(12):
        x = 262 + i * 14.4; y = 61 + max(0, i - 4) * 2.0; l = 21 - i * 1.05; s.solid(s.poly([(x - 5, y - 3), (x + 6, y - 2), (x + 1, y + l)]), teeth, 2, line=.2)
        y2 = 108 - max(0, i - 4) * 2.6; s.solid(s.poly([(x + 1, y2 + 3), (x + 12, y2 + 2), (x + 5, y2 - l * .82)]), teeth, 2, line=.2, base=.36)
    for x, y, l in zip(r.uniform(256, 460, 46), r.uniform(100, 136, 46), r.uniform(8, 34, 46)): s.paint(s.line([(x, y), (x + 1, y + l)], 1), 'b8ffe6', .55, .25)            # 떨어지는 물
    s.water(134, '010605', '0c2a27', 'a8f0d8', mirror=.55, wob=7, clear=1)
    for cx, a in ((330, .9), (450, .5), (290, .7)): e = np.abs(np.hypot((s.X - cx) / 70, (s.Y - 142) / 9) - 1) < .1; s.paint(e, 'd8fff0', a * .6)
    s.motes(110, (230, 60, 560, 150), ('d8fff0', 'ffffff', '8ae8c8'), 9, (1, 2), .35)
    s.solid(s.poly([(0, 180), (0, 146), (60, 143), (150, 150), (196, 160), (210, 180)]), ramp('030807', '0b1a18', '1a3632', '3a6a5e'), 6, tex=3, texs=(12, 5), seed=5)          # 부서진 승강장
    s.paint(s.poly([(0, 150), (120, 151), (170, 157), (0, 156)]), 'c8a02e', .55)
    s.shaft([(250, 70), (260, 110), (60, 170), (30, 120)], 'a8ffe0', .12, 7)
    hanryeong(s, 62, 160, 62, pose='pocket', wind=1.2); taeha(s, 122, 165, 62, pose='ready')
    return s



def curtain(s, x0, x1, seed=1, y1=150, rp=('16030a', '3a0714', '6a0f22', '9c1b30', 'd0384a'), n=8):
    """무거운 벨벳 막 (주름마다 빛이 다르다)"""
    m = s.rect(x0, 0, x1, y1); v = .5 + .42 * np.sin((s.X - x0) / (x1 - x0) * n * 2 * np.pi + .5 * np.sin(s.Y / 21 + seed)) - .18 * (s.Y / y1); s.tones(m, v, ramp(*rp))


def planks(s, y0, rp, y1=KH, vx=KW / 2, seed=1):
    """원근 마룻바닥"""
    m = s.rect(0, y0, KW, y1); d = np.maximum(s.Y - y0 + 6, 1) / (y1 - y0 + 6); u = (s.X - vx) / d / 26 + .5; e = np.abs(u - np.round(u)) < .03 / np.maximum(d, .2)
    s.tones(m, .30 + .34 * d + .22 * (s.noise(40, 2, 2, seed=seed) - .5) + .1 * (np.sin(np.floor(u + .5) * 12.9) > .2), ramp(*rp)); s.paint(m & e, rp[0], .55)


def white_mask(s, cx, cy, r, slit='101018'):
    s.solid(s.ell(cx, cy, r, r * 1.28), ramp('6a6e88', 'a8acc4', 'dcdeec', 'f8f8ff', 'ffffff'), int(max(3, r * .7)), base=.6, line=.6); s.paint(s.rect(cx - r * .72, cy - r * .16, cx + r * .72, cy + max(1, r * .1)), slit)


@key
def mask_exec():
    """불 꺼진 경매장 무대: 깨진 유리 지붕의 달빛, 문짝만 한 재단기 날을 내리긋는 흰 가면, 뒤의 재단사 셋"""
    s = Key(21, sun=(-.2, -.9), rimdir=(-1, -1), rimcol='c8d8ff', rimk=.6); r = rnd(5)
    s.sky([(0, '03040c'), (70, '0c1230'), (140, '1a1636')]); s.stars(60, 60, 3); s.halo(300, -10, 170, '9ab4ff', .5)
    for x in range(-40, 620, 62): s.paint(s.line([(x, 0), (300 + (x - 300) * .72, 58)], 2), '0a0d1c'); s.paint(s.line([(x + 1, 0), (301 + (x - 300) * .72, 58)], 1), '4a5a90', .5)          # 유리 지붕 뼈대
    for y in (18, 40): s.paint(s.line([(0, y), (KW, y)], 2), '0a0d1c')
    hole = s.poly([(196, 0), (214, 26), (236, 20), (250, 44), (288, 34), (312, 52), (340, 30), (372, 40), (392, 14), (410, 0)]); s.halo(300, 10, 100, 'dce8ff', .35)
    for i in range(26): x = 200 + i * 8.2; y = 14 + 30 * np.sin((x - 200) / 210 * 3.14) + r.uniform(-6, 6); s.paint(s.poly([(x, y), (x + 5, y - 3), (x + 2, y + r.uniform(5, 13))]), 'cfe0ff', .8, .2)
    s.fog('0a0a18', 40, 80, .3); curtain(s, 0, 150, 1, 132); curtain(s, 440, 576, 2, 132); s.paint(s.rect(150, 58, 440, 132), '0c0716', .72)
    curtain(s, 150, 440, 3, 130, ('0c0208', '1e0510', '360a1a', '521226', '7a2036'), 13)
    for x in (150, 440): s.paint(s.rect(x - 2, 0, x + 2, 132), '8a6428', .8)
    planks(s, 130, ('0a0610', '1a1018', '2c1a22', '48302e', '7a5a4a'), vx=300, seed=6)
    s.shaft([(236, 0), (372, 0), (470, 180), (150, 180)], 'a8c0ff', .30, 9); s.halo(310, 150, 120, '8aa8ff', .22, sq=3)
    suit = ramp('05050b', '0e0e18', '1a1a28', '2e3046', '56607e')
    for x, h, d in ((470, 82, 1), (510, 88, 1), (548, 80, -1)):                                      # 재단사 셋
        y = 150; k = h / 100; s.solid(s.poly([(x - 13 * k, y), (x + 13 * k, y), (x + 16 * k, y - 72 * k), (x + 8 * k, y - 82 * k), (x - 8 * k, y - 82 * k), (x - 16 * k, y - 72 * k)]), suit, 5); s.paint(s.poly([(x - 4 * k, y - 82 * k), (x + 4 * k, y - 82 * k), (x, y - 62 * k)]), 'c8ccdc'); white_mask(s, x, y - 93 * k, 8 * k)
        hx = x - 26 * k; s.solid(s.poly([(x - 14 * k, y - 74 * k), (hx, y - 56 * k), (hx + 4, y - 50 * k), (x - 8 * k, y - 60 * k)]), suit, 3)
        for a in (-1, 1): s.paint(s.line([(hx, y - 54 * k), (hx - 20 * k, y - (54 + a * 7) * k)], 2), 'dce4f8', 1, .15); s.paint(s.disc(hx + 4, y - (54 - a * 3) * k, 2), 'aab4cc')
    x = 372                                                                                          # 집행관
    s.solid(s.poly([(x - 34, 180), (x + 40, 180), (x + 46, 92), (x + 30, 64), (x + 8, 56), (x - 14, 58), (x - 36, 72), (x - 42, 100)]), suit, 11, tex=1.2, texs=(5, 16), seed=9)
    s.paint(s.poly([(x - 8, 58), (x + 10, 57), (x + 3, 98)]), 'd4d8e8'); s.paint(s.poly([(x - 1, 60), (x + 4, 60), (x + 6, 92), (x + 2, 98), (x - 1, 90)]), '7a1428'); [s.paint(s.line([(x + a, 58), (x + 2, 104)], 2), '3c4260') for a in (-11, 13)]
    white_mask(s, x + 1, 36, 19)
    bl = s.poly([(176, 34), (262, 4), (304, 118), (214, 146)]); s.solid(bl, ramp('3a4258', '66708c', '9aa6c0', 'd0daec', 'ffffff'), 6, tex=1.6, texs=(50, 2), seed=12, base=.55)       # 문짝만 한 날
    s.paint(s.poly([(176, 34), (184, 31), (222, 143), (214, 146)]), 'ffffff', 1, .55); s.paint(s.poly([(252, 8), (262, 4), (304, 118), (294, 121)]), '20242f'); [s.paint(s.disc(a, b, 3), '1a1e28') for a, b in ((270, 40), (281, 72), (291, 102))]
    s.solid(s.curve([(x - 30, 76, 1.2), (x - 62, 84, 1), (x - 84, 72, .8)], 17), suit, 5); s.solid(s.curve([(x + 34, 74, 1.2), (x + 10, 104, 1), (x - 72, 110, .8)], 16), suit, 5)
    for a, b in ((x - 88, 70), (x - 76, 110)): s.solid(s.ell(a, b, 8, 7), ramp('8a8ea8', 'c8cadc', 'f4f4ff', 'ffffff'), 3)
    cut = s.curve([(150, 30, .2), (190, 96, 1), (246, 160, .3)], 7); s.paint(cut, 'ffffff', 1, .7); s.paint(s.poly([(214, 146), (330, 160), (250, 176), (180, 168)]), 'f4f6ff', .55)                       # 그어진 자리는 하얗게 빈다
    s.motes(150, (150, 0, 470, 176), ('ffffff', 'c8d8ff', '8aa0d8'), 4, (1, 2), .4)
    taeha(s, 70, 172, 70, pose='ready'); hanryeong(s, 126, 168, 74, pose='pocket', wind=1.3)
    return s


@key
def tide_crab():
    """하늘에 강이 흐르는 바닥: 등딱지에 물결 네 겹이 켜진 거대한 참게, 치켜든 두 집게"""
    s = Key(31, sun=(0, -.95), rimdir=(0, -1), rimcol='d8fff4', rimk=.5); r = rnd(7)
    s.sky([(0, '0a3c4c'), (34, '1c6a74'), (80, '5fb0a8'), (128, 'b8e0cc')]); cx = 330
    n = s.noise(60, 5, 4, seed=3); w = s.Y < 26 + 7 * np.sin(s.X / 31) + 5 * np.sin(s.X / 13 + 1); s.tones(w, n * .9 + .08 - s.Y / 150, ramp('04222e', '0c3e4c', '1a6070', '3c949a', '8ed8cc')); e = w & ~np.roll(w, -2, 0); s.paint(e, 'f0fff4', .9, .5)      # 하늘의 강
    for i, x in enumerate((20, 96, 188, 470, 548)): s.shaft([(x, 26), (x + 18, 26), (x + 44, 150), (x - 34, 150)], 'e8fff0', .13, 6)
    for x, h in ((30, 74), (150, 66), (520, 80)): s.solid(s.poly([(x - 9, 128), (x + 9, 128), (x + 7, 128 - h), (x - 7, 128 - h)]), ramp('2a5a5c', '4a8480', '7eb4a6', 'b4dcc8'), 4, tex=2, seed=x, rim=.3)
    s.fog('c8ecd8', 60, 130, .55, seed=5); s.water(126, '0b3e48', '3e8c8a', 'e8fff0', mirror=.35, wob=5)
    shell = ramp('1c1408', '3e2c10', '6a4c1c', '9a7430', 'c8a452', 'f0dc94'); claw = ramp('2c0e06', '5c200e', '96401c', 'c86c34', 'f0a864')
    for d in (-1, 1):                                                                                # 다리
        for i in range(4): a = 60 + i * 26; s.solid(s.curve([(cx + d * (56 + i * 8), 100, 1.3), (cx + d * (100 + i * 22), 70 + i * 8, 1), (cx + d * (118 + i * 27), 104 + i * 6, .8), (cx + d * (124 + i * 30), 142 + i * 5, .25)], 13 - i), shell, 4, tex=1.5, seed=i, base=.34)
    body = s.ell(cx, 92, 112, 45) & (s.Y < 118); s.solid(body, shell, 20, tex=3.4, texs=(9, 7), seed=11, base=.42)
    for a in np.linspace(200, 340, 15): x, y = cx + 112 * np.cos(np.deg2rad(a)), 92 + 45 * np.sin(np.deg2rad(a)); s.solid(s.poly([(x - 6, y + 4), (x + 6, y + 4), (x + (x - cx) * .1, y - 11)]), shell, 2)
    for i in range(4):                                                                               # 물결 네 겹
        pts = [(cx - 78 + i * 9 + t * (134 - i * 14) / 8, 66 + i * 10 + 3.6 * np.sin(t * 1.9 + i)) for t in range(9)]; s.paint(s.curve(pts, 3.4), '3ce8d8', 1, .42); s.paint(s.curve(pts, 1.4), 'e8fffa', 1, .3)
    s.paint(np.abs(np.hypot(s.X - cx - 74, s.Y - 80) - 8) < 2.2, '8afff0', 1, 1); s.paint(s.disc(cx + 74, 80, 3), 'ffffff', 1, 1); s.halo(cx, 82, 130, '5affea', .08)
    s.solid(s.poly([(cx - 74, 112), (cx + 74, 112), (cx + 46, 134), (cx - 46, 134)]), ramp('2a1c0a', '5a4018', '8e6a2e', 'c8a45a'), 6, tex=2, seed=14, base=.32)                                     # 얼굴
    for d in (-1, 1): s.solid(s.curve([(cx + d * 26, 126, 1), (cx + d * 33, 113, .8)], 8), claw, 2); s.solid(s.disc(cx + d * 34, 110, 8.5), ramp('02080a', '0c1a1c', '1c3a3c', '5a8a8a'), 4); s.paint(s.disc(cx + d * 34 - 3, 107, 2.2), 'ffffff', 1, .6)
    s.paint(s.rect(cx - 18, 124, cx + 18, 130), '120a04'); [s.paint(s.line([(cx + a, 124), (cx + a - 2, 131)], 1), 'c8a45a') for a in range(-14, 16, 6)]
    def pincer(px, py, k, d):
        s.solid(s.curve([(cx + d * 84, 96, 1.2), (px + d * 6 * k, 88, 1), (px, py + 26 * k, 1.1)], 15 * k ** .5), claw, 6, tex=1.6, seed=21)
        s.solid(s.poly([(px - 24 * k, py + 26 * k), (px + 22 * k, py + 28 * k), (px + 34 * k, py), (px + 26 * k, py - 34 * k), (px + 8 * k, py - 44 * k), (px + 12 * k, py - 12 * k), (px, py), (px - 14 * k, py - 10 * k), (px - 22 * k, py - 40 * k), (px - 36 * k, py - 14 * k), (px - 36 * k, py + 8 * k)]), claw, 9, tex=2.6, texs=(7, 7), seed=22)
        for i in range(4): s.paint(s.poly([(px + (10 - i * .5) * k, py - (34 - i * 8) * k), (px + (3) * k, py - (30 - i * 8) * k), (px + (11) * k, py - (27 - i * 8) * k)]), 'ffe8c0')
        s.paint(np.abs(np.hypot(s.X - px, s.Y - py - 16 * k) - 6 * k) < 1.4, '5affea', 1, .9)
    pincer(212, 58, 1.05, -1); pincer(470, 74, .72, 1)
    for x, y, l in zip(r.uniform(cx - 100, cx + 100, 44), r.uniform(112, 124, 44), r.uniform(8, 30, 44)): s.paint(s.line([(x, y), (x, y + l)], 1), 'e8fff8', .7, .2)
    for x, y in ((250, 156), (300, 166), (372, 160), (430, 168), (500, 158)): s.solid(s.ell(x, y, 10, 5), shell, 3, base=.5); [s.solid(s.ell(x + d * 12, y - 5, 4, 3), claw, 2) for d in (-1, 1)]; [s.paint(s.line([(x + d * 7, y + 2), (x + d * 15, y + 6)], 1), '6a4c1c') for d in (-1, 1)]      # 새끼 게
    s.motes(90, (100, 40, 560, 170), ('e8fff8', 'a8f0e0'), 9, (1, 2), .3)
    s.solid(s.poly([(0, 180), (0, 150), (90, 148), (176, 158), (196, 180)]), ramp('0c2c30', '1c4c4c', '3a7470', '78aca0'), 6, tex=3, seed=6)
    taeha(s, 54, 166, 58, pose='ready'); hanryeong(s, 100, 162, 62, pose='hand', wind=.9); person(s, 142, 166, 54, ramp('3a4a50', '8a9a9c', 'dce8e4', 'ffffff'), arm=(24, 96), long=True); person(s, 20, 168, 54, ramp('0a3a44', '1a5a68', '3a8a92'), arm=None)
    return s


@key
def fake_master():
    """무대 한가운데의 가짜 극단장: 붉은 연미복, 하얀 대본에서 쏟아지는 문장, 옷걸이째 선 빈 연미복 두 벌, 객석의 뒷머리"""
    s = Key(41, sun=(0, -.9), rimdir=(0, -1), rimcol='ffe6b0', rimk=.6); r = rnd(9); cx = 310
    s.sky([(0, '08040e'), (80, '1c1030'), (140, '3a1c3e')])
    for i, (x, h) in enumerate(((150, 60), (196, 78), (240, 56), (392, 60), (440, 80), (486, 58))): [s.solid(s.poly([(x - 20 + j * 5, 124 - j * h / 4.2), (x + 20 - j * 5, 124 - j * h / 4.2), (x, 124 - (j + 2) * h / 4.2)]), ramp('06120e', '0e2a20', '1c4a36', '3a7a56'), 3, rim=.25) for j in range(3)]          # 판자 숲
    s.fog('5a2a50', 50, 130, .4, seed=4); planks(s, 122, ('1c0a08', '3e1a10', '6e3218', 'a45a28', 'dc9a50'), vx=cx, seed=8)
    s.shaft([(cx - 20, -8), (cx + 24, -8), (cx + 108, 160), (cx - 104, 160)], 'ffe8b0', .40, 6); s.paint(s.ell(cx, 156, 104, 14), 'ffdc90', .32); s.shaft([(60, 0), (90, 0), (220, 150), (120, 160)], 'ffc878', .12, 7); s.shaft([(520, 0), (550, 0), (500, 160), (400, 150)], 'ffc878', .12, 7)
    red = ramp('28040a', '5a0a16', '9a1626', 'd42c38', 'ff7a66'); wh = ramp('8a8478', 'c8c0b0', 'f0ead8', 'ffffff')
    for x, d in ((178, 1), (448, -1)):                                                               # 빈 연미복
        s.paint(s.line([(x, 0), (x, 44)], 1), 'c8a050'); s.paint(s.line([(x - 18, 56), (x, 46), (x + 18, 56)], 2), 'c8a050'); s.solid(s.poly([(x - 20, 54), (x - 6, 50), (x, 78), (x + 6, 50), (x + 20, 54), (x + 17, 100), (x + 26, 144), (x + 6, 122), (x, 104), (x - 6, 122), (x - 26, 144), (x - 17, 100)]), red, 6, tex=1, texs=(4, 12), seed=x, base=.36)
        for e in (-1, 1): s.solid(s.curve([(x + e * 19, 58, 1.1), (x + e * 32, 82, 1), (x + e * 34, 104, .9)], 11), red, 4, base=.36); s.solid(s.poly([(x + e * 30, 106), (x + e * 38, 105), (x + e * 36, 134)]), ramp('8a94a8', 'dce4f0', 'ffffff'), 2)
        s.paint(s.poly([(x - 4, 52), (x + 4, 52), (x, 74)]), '08040a')
    s.solid(s.poly([(cx - 26, 92), (cx - 8, 112), (cx - 46, 172), (cx - 62, 164)]) | s.poly([(cx + 26, 92), (cx + 8, 112), (cx + 46, 172), (cx + 62, 164)]), red, 6, tex=1.2, texs=(4, 14), seed=31)                                           # 꼬리
    for d in (-1, 1): s.solid(s.poly([(cx + d * 3, 104), (cx + d * 18, 104), (cx + d * 16, 168), (cx + d * 5, 168)]), COAT, 4); s.solid(s.poly([(cx + d * 3, 164), (cx + d * 22, 166), (cx + d * 22, 172), (cx + d * 3, 172)]), ramp('0a0a10', '2a2a36', '8a8a9c'), 2)
    s.solid(s.poly([(cx - 26, 110), (cx - 32, 62), (cx - 12, 52), (cx + 12, 52), (cx + 32, 62), (cx + 26, 110)]), red, 9, tex=1, seed=33); s.solid(s.poly([(cx - 11, 53), (cx + 11, 53), (cx + 4, 98), (cx - 4, 98)]), wh, 4)
    s.paint(s.poly([(cx - 9, 53), (cx, 58), (cx + 9, 53), (cx + 9, 62), (cx, 58), (cx - 9, 62)]), '0a060c'); [s.paint(s.disc(cx + d * 17, 72 + i * 11, 1.8), 'ffd060', 1, .2) for d in (-1, 1) for i in range(3)]; [s.solid(s.ell(cx + d * 30, 62, 9, 5, d * 20), ramp('7a5010', 'c89020', 'ffe070'), 2) for d in (-1, 1)]
    s.solid(s.curve([(cx + 29, 66, 1.2), (cx + 56, 50, 1), (cx + 74, 26, .8)], 14), red, 5); s.solid(s.disc(cx + 76, 23, 6), wh, 3); s.paint(s.line([(cx + 66, 40), (cx + 100, -8)], 2), 'f4e0b0', 1, .3)
    s.solid(s.curve([(cx - 29, 66, 1.2), (cx - 50, 86, 1), (cx - 68, 80, .8)], 14), red, 5); s.solid(s.disc(cx - 70, 80, 6), wh, 3)
    s.solid(s.poly([(cx - 128, 62), (cx - 96, 70), (cx - 66, 62), (cx - 62, 92), (cx - 96, 101), (cx - 126, 92)]), ramp('b8b0a0', 'e8e4d8', 'ffffff', 'ffffff'), 3, base=.7); s.paint(s.line([(cx - 96, 70), (cx - 96, 101)], 1), '8a8070'); [s.paint(s.line([(cx + a, 74 + i * 6 + (a > -96) * 0), (cx + a + 22, 75 + i * 6)], 1), '8a8090') for a in (-122, -90) for i in range(3)]; s.halo(cx - 96, 80, 60, 'ffffff', .4)
    s.solid(s.ell(cx, 36, 13, 16), ramp('4a2c20', '9a6a50', 'd8a888', 'ffe0c4'), 5); s.paint(s.curve([(cx - 15, 40, .4), (cx - 6, 44, 1), (cx, 42, .6), (cx + 6, 44, 1), (cx + 15, 40, .4)], 4), '180c0c'); [s.paint(s.rect(cx + d * 6 - 2, 32, cx + d * 6 + 2, 35), 'ffffff', 1, .5) for d in (-1, 1)]
    s.solid(s.poly([(cx - 14, 24), (cx + 14, 24), (cx + 16, -4), (cx - 16, -4)]), COAT, 5); s.solid(s.ell(cx, 25, 23, 4), COAT, 2); s.paint(s.rect(cx - 14, 18, cx + 14, 22), 'c89030')
    for i in range(130):                                                                             # 쏟아지는 문장
        t = r.random(); a = -2.7 + t * 2.4; q = 34 + 190 * r.random() ** .7; x, y = cx - 96 + q * np.cos(a) + 60 * t * t * 2, 74 + q * .5 * np.sin(a) + r.uniform(-8, 8); w = int(r.integers(2, 6)); s.paint(s.rect(x, y, x + w, y + 2), 'ffffff', .95, .35)
    for i in range(34): x, y = r.uniform(120, 500), r.uniform(40, 168); a = r.uniform(0, 3); s.paint(s.poly([(x, y), (x + 7 * np.cos(a), y + 5 * np.sin(a)), (x + 5, y + 5)]), 'fff8e8', .9)
    curtain(s, 0, 96, 1, 160); curtain(s, 488, 576, 2, 160); s.tones((s.Y < 5 + 7 * np.abs(np.sin(s.X / 36))), .62 + .3 * np.sin(s.X / 5) - s.Y / 60, ramp('16030a', '3a0714', '6a0f22', '9c1b30', 'd0384a')); e = np.abs(s.Y - 5 - 7 * np.abs(np.sin(s.X / 36))) < 1.4; s.paint(e, 'e8b040', 1, .15)
    for i, x in enumerate(range(-4, 590, 25)): s.solid(s.ell(x + r.uniform(-4, 4), 182, 11, 14 + r.uniform(-2, 3)), ramp('060308', '120a12', '2a1620', '5a3434'), 5, seed=i, rim=.35)
    taeha(s, 66, 166, 62, pose='ready'); hanryeong(s, 112, 163, 66, pose='pocket', wind=.6)
    return s


@key
def door_hand():
    """한강 교각의 하얀 문에서 뻗어 나온 거대한 손: 잉크 낀 손톱, 펜촉 같은 칼, 지운 자리마다 하얘지는 공기"""
    s = Key(51, sun=(.75, -.5), rimdir=(1, -1), rimcol='ffffff', rimk=.7); r = rnd(11)
    s.sky([(0, '03050f'), (60, '0b1434'), (110, '22305e')]); s.stars(70, 70, 5); s.clouds('0a1130', '3a4a80', 6, 70, 110, 12, .52, 8, .7)
    x = 0
    while x < 440: w, h = int(r.integers(10, 26)), int(r.integers(12, 40)); s.paint(s.rect(x, 112 - h, x + w, 112), '0d1430'); [s.paint(s.rect(x + int(a), 112 - int(b), x + int(a) + 1, 112 - int(b) + 1), 'ffd890', .9, .3) for a, b in zip(r.uniform(1, w - 1, 5), r.uniform(3, h, 5))]; x += w
    s.solid(s.poly([(212, 114), (215, 0), (231, 0), (234, 114)]), ramp('5a6aa0', '8a9ad0', 'b4c2ee', 'd8e2ff'), 6, base=.5); s.halo(223, 50, 70, 'c8d8ff', .2)                          # 강 위의 탑
    s.water(112, '04081a', '16204a', 'd8e0ff', mirror=.5, wob=5, y1=150); s.tones(s.Y > 146, .18 + (s.Y - 146) / 90 + .2 * s.noise(12, 3, 3, seed=5), ramp('05070f', '0e1220', '1e2436', '3a425a'))
    s.solid(s.rect(424, 0, 576, 156), ramp('0c0f1c', '1c2234', '343c54', '5c6680', '8e98b0'), 8, tex=3, texs=(22, 9), seed=7, base=.3)                                            # 교각
    s.solid(s.poly([(380, 0), (576, 0), (576, 14), (380, 20)]), ramp('080a14', '161a2a', '2a3044'), 4)
    s.paint(s.rect(456, 18, 540, 150), 'ffffff', 1, .55); s.paint(s.rect(461, 23, 535, 150), '010106'); s.solid(s.poly([(540, 18), (570, 8), (570, 166), (540, 150)]), ramp('9aa4c4', 'd0d8f0', 'ffffff', 'ffffff'), 4, base=.7, line=.3); s.paint(s.disc(549, 86, 3.4), '3a4260')
    s.halo(470, 84, 190, 'e4ecff', .38); s.shaft([(456, 20), (456, 150), (180, 178), (250, 60)], 'dce6ff', .12, 9)
    cuff = ramp('05060e', '10121e', '1e2234', '343a54'); s.solid(s.poly([(500, 52), (500, 124), (404, 116), (400, 62)]), cuff, 14, tex=1.2, texs=(18, 5), seed=9); s.solid(s.poly([(410, 58), (396, 60), (398, 118), (412, 119)]), ramp('8a94b4', 'd0d8ec', 'ffffff', 'ffffff'), 5)
    sk = ramp('4a3c50', '8a7078', 'c4a8a4', 'ecd6c8', 'fff6ec')
    def finger(pts, w, seed, base=.46, nailang=0):
        s.solid(s.curve(pts, w), sk, 6, seed=seed, base=base, line=.55); x, y, _ = pts[-1]; s.solid(s.ell(x - 1, y, 6.5, 3.8, nailang), ramp('020206', '0c0c18', '2a2c44', '8a90b8'), 2, line=.1)
        for px, py, k in pts[1:-1]: s.paint(s.line([(px - 2, py - w * k * .34), (px + 1, py - w * k * .1)], 1), '7a5c62', .6)                                   # 마디 주름
    finger([(356, 112, 1.2), (322, 132, .95), (290, 142, .8), (268, 136, .55)], 17, 13, .30, 20)
    finger([(352, 106, 1.25), (308, 126, 1.0), (272, 130, .82), (250, 122, .55)], 18, 14, .36, 24)
    s.solid(s.poly([(404, 60), (408, 118), (372, 126), (336, 116), (322, 86), (340, 60), (372, 50)]), sk, 15, tex=.7, texs=(26, 5), seed=15)                                            # 손등
    for a, b in ((352, 60), (346, 78), (350, 96)): s.paint(s.curve([(a, b, .5), (a + 26, b + 4, 1), (a + 52, b + 5, .3)], 2.4), 'fff8f0', .4); s.paint(s.curve([(a, b + 4, .5), (a + 26, b + 8, 1), (a + 50, b + 8, .3)], 1.6), '8a7078', .5)      # 힘줄
    pen = s.line([(318, 18), (196, 126)], 9); s.solid(pen, ramp('04040a', '12121e', '30344c', '9aa4c8'), 4, line=.3); s.solid(s.poly([(198, 116), (209, 129), (168, 153)]), ramp('5a6484', 'b4c0dc', 'ffffff', 'ffffff'), 3); s.paint(s.line([(203, 123), (170, 151)], 1), '1a1e30'); s.paint(s.poly([(172, 146), (178, 150), (150, 168)]), 'ffffff', 1, 1)
    finger([(350, 98, 1.3), (314, 112, 1.0), (276, 110, .85), (246, 98, .55)], 18, 17, .42, 24)
    finger([(352, 62, 1.35), (316, 48, 1.0), (276, 58, .85), (244, 84, .52)], 19, 16, .5, -44)
    finger([(368, 112, 1.3), (330, 100, 1.1), (296, 84, .95), (270, 78, .6)], 19, 18, .52, 14)
    for pts, w in (([(14, 40, .3), (60, 22, 1), (120, 36, .8), (176, 20, .3)], 13), ([(40, 74, .3), (92, 58, 1), (148, 72, .8), (196, 58, .3)], 10), ([(118, 172, .2), (136, 172, 1), (152, 167, .8)], 7)):           # 지운 자리
        m = s.curve(pts, w); s.paint(m, 'ffffff', 1, .75); s.motes(26, (pts[0][0], pts[0][1] - 14, pts[-1][0], pts[-1][1] + 14), ('ffffff', 'c8d4ff'), int(pts[0][0]), (1, 2), .5)
    s.motes(60, (150, 20, 420, 170), ('ffffff', '000008', 'c8d4ff'), 15, (1, 2), .3)
    hanryeong(s, 52, 172, 66, pose='pocket', wind=1.2); taeha(s, 104, 175, 63, pose='ready')
    return s



@key
def fog_general():
    """유령선 갑판: 칼을 세워 든 해군 외투의 장군, 여덟 다리가 돛대와 굴뚝을 붙든다. 한쪽 다리에는 톱니, 한쪽에는 글씨"""
    s = Key(61, sun=(-.3, -.9), rimdir=(-1, -1), rimcol='f4fffa', rimk=.55); r = rnd(13); cx = 320
    s.sky([(0, '5c7a7e'), (60, '9ab8b4'), (120, 'dcece4')]); s.halo(cx, 60, 190, 'ffffff', .42); s.clouds('6a8a8c', 'dcece6', 0, 110, 130, 18, .46, 6, .6)
    wood = ramp('0c1a1e', '1c3236', '35565a', '5c8484', '90b4ae')
    for x, w in ((150, 7), (508, 8)): s.solid(s.rect(x - w / 2, 0, x + w / 2, 130), wood, 3, rim=.3); s.solid(s.rect(x - 56, 22, x + 56, 27), wood, 2); [s.paint(s.line([(x, 4), (x + d * 78, 126)], 1), '2a464a', .8) for d in (-1, 1)]; [s.paint(s.line([(x + d * a, 27), (x + d * (a * .8), 48 + a * .3)], 1), '4a6a6c', .7) for d in (-1, 1) for a in (18, 34, 50)]
    s.solid(s.poly([(208, 126), (212, 8), (256, 8), (260, 126)]), wood, 9, tex=2, texs=(16, 5), seed=3); s.solid(s.poly([(398, 126), (402, 14), (446, 14), (450, 126)]), wood, 9, tex=2, texs=(16, 5), seed=4)                                    # 굴뚝
    s.fog('e4f2ec', 10, 120, .75, 150, 22, seed=5, floor=.3); s.paint(s.line([(0, 110), (KW, 110)], 2), '35565a'); [s.paint(s.line([(x, 110), (x, 130)], 1), '35565a') for x in range(6, 576, 22)]
    planks(s, 126, ('14262a', '28444a', '46686a', '6e9490', 'a8c8c0'), vx=cx, seed=9); s.fog('dcece6', 90, 150, .35, seed=8)
    ten = ramp('06242e', '0e4450', '1e6e76', '48a09c', '9ce0d0')
    T8 = [[(cx - 30, 142, 1.4), (230, 158, 1.2), (150, 128, .9), (176, 74, .7), (134, 44, .5), (160, 24, .25)], [(cx - 26, 136, 1.4), (258, 120, 1.1), (216, 92, .9), (262, 58, .7), (214, 30, .5), (244, 14, .25)], [(cx + 26, 136, 1.4), (386, 120, 1.1), (440, 94, .9), (398, 60, .7), (448, 34, .5), (420, 16, .25)], [(cx + 30, 142, 1.4), (420, 158, 1.2), (500, 128, .9), (486, 78, .7), (530, 46, .5), (500, 26, .25)],
          [(cx - 30, 152, 1.3), (230, 176, 1.1), (170, 160, .8), (146, 172, .4)], [(cx + 30, 152, 1.3), (420, 176, 1.1), (490, 160, .8), (556, 170, .4)]]
    for i, pts in enumerate(T8):
        s.solid(s.curve(pts, 19), ten, 6, tex=1.2, texs=(5, 5), seed=30 + i); q = np.array(pts)
        for t in np.linspace(.6, len(pts) - 1.4, 11): a = int(t); f = t - a; x, y, k = q[a] * (1 - f) + q[a + 1] * f; s.paint(s.disc(x, y + 5 * k, 2.2 * k), 'd8fff0', .75)
    for i, (x, y, R) in enumerate(((196, 150, 9), (170, 140, 7), (222, 158, 8), (158, 112, 6), (244, 128, 6))):                                                                      # 톱니
        t = np.arctan2(s.Y - y, s.X - x); d = np.hypot(s.X - x, s.Y - y); g = (d < R * (1 + .22 * (np.sin(t * 9) > 0))) & (d > R * .42); s.solid(g, ramp('4a2e08', '8a5a14', 'c89030', 'ffd878'), 2, line=.3)
    for i, (x, y) in enumerate(((414, 150), (442, 158), (470, 152), (498, 138), (494, 108), (408, 122), (520, 160))):                                                                # 글씨
        for a, b, c, d in [((0, 0, 7, 1), (0, 3, 7, 4), (3, 0, 4, 8), (0, 7, 7, 8)), ((0, 0, 1, 8), (0, 0, 7, 1), (6, 0, 7, 5), (2, 7, 7, 8)), ((0, 1, 7, 2), (1, 4, 6, 5), (3, 4, 4, 8), (0, 7, 3, 8))][i % 3]: s.paint(s.rect(x + a, y + b, x + c, y + d), 'ffffff', 1, .7)
    navy = ramp('050a14', '0e182a', '1c2c46', '35496a', '7088a8'); gold = ramp('5a3a08', 'a87418', 'e8b43c', 'fff0a0')
    s.solid(s.poly([(cx - 30, 158), (cx - 36, 98), (cx - 40, 66), (cx - 18, 54), (cx + 18, 54), (cx + 40, 66), (cx + 36, 98), (cx + 32, 158), (cx + 6, 150), (cx, 158), (cx - 6, 150)]), navy, 11, tex=1.2, texs=(5, 16), seed=40)
    for d in (-1, 1):
        s.paint(s.poly([(cx + d * 3, 58), (cx + d * 17, 55), (cx + d * 9, 82)]), '35496a'); [s.solid(s.disc(cx + d * 9, 88 + i * 13, 2.5), gold, 1, line=0) for i in range(5)]
        s.solid(s.ell(cx + d * 34, 63, 14, 6, d * 14), gold, 3); [s.paint(s.line([(cx + d * (26 + i * 4), 67), (cx + d * (26 + i * 4), 74)], 1), 'e8b43c') for i in range(6)]
    s.paint(s.rect(cx - 37, 112, cx + 37, 117), '0a0e18'); s.solid(s.rect(cx - 6, 110, cx + 6, 119), gold, 2)
    s.solid(s.curve([(cx + 36, 68, 1.1), (cx + 50, 94, 1), (cx + 44, 120, .9)], 17), navy, 5); s.solid(s.disc(cx + 43, 124, 7), ramp('8a94a4', 'd4dce4', 'ffffff'), 3)
    s.solid(s.curve([(cx - 36, 68, 1.1), (cx - 58, 84, 1), (cx - 62, 58, .9)], 17), navy, 5); s.solid(s.disc(cx - 63, 53, 8), ramp('8a94a4', 'd4dce4', 'ffffff'), 3)                      # 세워 든 칼
    s.solid(s.poly([(cx - 67, 46), (cx - 61, 46), (cx - 63, -20), (cx - 68, -14)]), STEEL, 2, base=.75); s.halo(cx - 65, 16, 40, 'ffffff', .35); s.solid(s.ell(cx - 64, 46, 13, 4, 6), gold, 2)
    bone = ramp('5a6a70', '94a8a8', 'd0dcd8', 'ffffff'); s.solid(s.poly([(cx - 13, 26), (cx + 13, 26), (cx + 11, 46), (cx, 52), (cx - 11, 46)]), bone, 5); [s.paint(s.ell(cx + d * 6, 33, 4, 3), '0a1a20') for d in (-1, 1)]; [s.paint(s.rect(cx + d * 6 - 1, 32, cx + d * 6 + 1, 34), 'aafff0', 1, 1) for d in (-1, 1)]
    s.solid(s.poly([(cx - 12, 40), (cx, 43), (cx + 12, 40), (cx + 13, 58), (cx + 5, 74), (cx, 80), (cx - 6, 72), (cx - 13, 58)]), ramp('8a9ca0', 'c4d4d4', 'eef6f4', 'ffffff'), 5, tex=2.4, texs=(3, 14), seed=41)                                   # 수염
    s.solid(s.poly([(cx - 18, 27), (cx + 18, 27), (cx + 21, 12), (cx + 12, 6), (cx - 12, 6), (cx - 21, 12)]), ramp('8a9ca8', 'c8d4dc', 'ffffff', 'ffffff'), 4); s.paint(s.rect(cx - 18, 21, cx + 18, 26), '0e182a'); s.solid(s.ell(cx, 28, 19, 3.6), navy, 2); s.solid(s.disc(cx, 18, 5), gold, 2)
    s.fog('eaf6f2', 128, 180, .5, 90, 10, seed=12, floor=.1); s.paint(s.curve([(130, 172, .4), (240, 166, 1), (330, 170, 1), (440, 165, .4)], 4), 'ffffff', .9, .4)                       # 그어 놓은 선
    s.motes(40, (0, 20, 576, 170), ('ffffff', 'd8f4ec'), 7, (1, 2), .2); hanryeong(s, 44, 174, 68, pose='pocket', wind=1.4); taeha(s, 92, 176, 64, pose='ready'); person(s, 536, 176, 58, ramp('10141e', '222a3a', '40506a')); return s


@key
def sh_keeper():
    """약재 서랍 구천 개의 방: 도장 얼굴, 서랍 가슴의 청동 문지기가 커다란 도장을 치켜든다"""
    s = Key(71, sun=(-.3, -.9), rimdir=(1, -1), rimcol='ffe8a8', rimk=.6); r = rnd(15); cx = 322
    s.sky([(0, '140804'), (90, '3a1c0c'), (140, '5a2e14')]); wd = ramp('140805', '30160a', '582c12', '8a4e22', 'c08040')
    for y in range(-2, 118, 11):
        for x in range(-6, 580, 17): k = 1 - abs(x - cx) / 420; o = int(r.integers(0, 9) == 0); m = s.rect(x, y, x + 16, y + 10); s.tones(m, .12 + .42 * k + .10 * r.random() + .14 * (s.Y - y < 1) - .1 * (s.Y - y > 8), wd); s.paint(s.rect(x + 4, y + 2, x + 12, y + 5), 'e0c890', .28 + .3 * k); s.paint(s.rect(x + 7, y + 6, x + 9, y + 8), 'ffc850', .5 * k + .2); (s.solid(s.rect(x, y + 3, x + 16, y + 13), wd, 2, base=.6), s.paint(s.rect(x + 2, y + 3, x + 14, y + 5), '0a0402')) if o else None
    for x in (88, 246, 404, 562): s.solid(s.rect(x - 5, 0, x + 5, 122), wd, 3, base=.5)
    for x in (52, 168, 478): s.paint(s.line([(x, 0), (x, 20)], 1), '3a1c0c'); s.solid(s.ell(x, 30, 11, 9), ramp('8a2a0a', 'e07020', 'ffc050', 'fff0a8'), 5, base=.7); s.halo(x, 30, 74, 'ffa040', .42); s.emis += np.where(s.ell(x, 30, 9, 7)[..., None], hexc('ffb050') * .6, 0)
    planks(s, 120, ('140a06', '34180c', '5e3016', '905426', 'c88c48'), vx=cx, seed=10); s.halo(cx, 130, 200, 'ffb050', .22, sq=2.4)
    for x, y, w in ((196, 158, 34), (438, 160, 36)): m = s.poly([(x - w, y - 9), (x + w * .8, y - 9), (x + w, y + 9), (x - w * 1.2, y + 9)]); s.paint(m, 'c81e1e', .5); e = m & ~(np.roll(m, 2, 0) & np.roll(m, -2, 0) & np.roll(m, 3, 1) & np.roll(m, -3, 1)); s.paint(e, 'ff5a40', 1, .4)            # 찍힐 자리
    br = ramp('0e1c16', '2a3a24', '6a5420', 'a87c2c', 'e0b450', 'fff0b0'); pat = lambda m, sd: s.paint(m & (s.noise(8, 8, 3, seed=sd) > .66), '4a9a7a', .5)
    def part(m, puff, sd, base=.42): s.solid(m, br, puff, tex=1.6, texs=(9, 6), seed=sd, base=base); pat(m, sd)
    for d in (-1, 1): part(s.poly([(cx + d * 8, 172), (cx + d * 48, 172), (cx + d * 42, 142), (cx + d * 10, 142)]), 7, 40 + d); part(s.poly([(cx + d * 9, 146), (cx + d * 40, 146), (cx + d * 36, 118), (cx + d * 6, 118)]), 7, 43 + d, .36)
    part(s.poly([(cx - 52, 124), (cx + 52, 124), (cx + 62, 62), (cx + 46, 50), (cx - 46, 50), (cx - 62, 62)]), 14, 47)
    for i in range(3):                                                                               # 서랍 가슴
        for j in range(4): x, y = cx - 42 + j * 21.5, 60 + i * 20; m = s.rect(x, y, x + 19, y + 17); s.solid(m, wd, 3, base=.62, line=.6); s.paint(s.rect(x + 5, y + 3, x + 14, y + 7), 'f0dca0', .9); s.solid(s.disc(x + 9.5, y + 12, 2), ramp('8a5a14', 'ffd060', 'fff8c0'), 1, line=0)
    s.solid(s.rect(cx + 1, 78, cx + 22, 98), wd, 3, base=.7); s.paint(s.rect(cx + 3, 78, cx + 20, 82), '0a0402'); s.motes(8, (cx + 3, 70, cx + 20, 80), ('6aa04a', 'c8e08a'), 3, (1, 2), .1)                                        # 열린 서랍의 약초
    part(s.poly([(cx - 22, 50), (cx + 22, 50), (cx + 19, 42), (cx - 19, 42)]), 3, 50); part(s.poly([(cx - 27, 44), (cx + 27, 44), (cx + 27, 6), (cx - 27, 6)]), 6, 51, .5); s.paint(s.rect(cx - 22, 10, cx + 22, 40), 'b01a1a'); [s.paint(s.rect(cx + a, b, cx + c, d), 'ffe8c0', 1, .25) for a, b, c, d in ((-18, 13, 18, 15), (-18, 13, -16, 37), (16, 13, 18, 37), (-18, 35, 18, 37), (-10, 20, 10, 22), (-10, 20, -8, 30), (8, 20, 10, 30), (-10, 28, 10, 30), (-2, 15, 0, 20), (-2, 30, 0, 35))]                 # 도장 얼굴
    part(s.poly([(cx - 20, 7), (cx + 20, 7), (cx + 12, -6), (cx - 12, -6)]), 4, 52)
    part(s.ell(cx + 62, 62, 18, 16), 8, 53); part(s.curve([(cx + 66, 62, 1.1), (cx + 100, 84, 1), (cx + 114, 62, .95)], 24), 8, 54); part(s.ell(cx + 113, 60, 14, 12), 6, 55)
    part(s.poly([(cx + 105, 56), (cx + 121, 56), (cx + 118, 34), (cx + 108, 34)]), 4, 56); part(s.poly([(cx + 76, 34), (cx + 150, 34), (cx + 146, 8), (cx + 80, 8)]), 8, 57, .55); s.paint(s.rect(cx + 76, 31, cx + 150, 37), 'e02a20', 1, .35); s.paint(s.rect(cx + 84, 12, cx + 142, 14), 'fff0b0', .6)                                              # 치켜든 도장
    part(s.ell(cx - 62, 62, 18, 16), 8, 58); part(s.curve([(cx - 66, 64, 1.1), (cx - 94, 88, 1), (cx - 104, 116, .95)], 24), 8, 59); part(s.ell(cx - 105, 120, 13, 11), 5, 60)
    bx, by = cx - 105, 124; s.paint(s.line([(bx, by), (bx, by + 8)], 1), 'ffe090'); s.solid(s.line([(bx - 32, by + 11), (bx + 32, by + 5)], 3), ramp('8a5a14', 'e0a830', 'fff0a0'), 1)
    for d, yy in ((-1, by + 11), (1, by + 5)): [s.paint(s.line([(bx + d * 32, yy), (bx + d * 32 + e * 10, yy + 20)], 1), 'e0b450', .8) for e in (-1, 1)]; s.solid(s.ell(bx + d * 32, yy + 21, 13, 4), ramp('5a3a08', 'c89030', 'ffe890'), 2)
    s.motes(70, (120, 20, 520, 170), ('ffd878', 'ffb050', '5ac8a0'), 17, (1, 2), .35)
    hanryeong(s, 60, 172, 70, pose='pocket', wind=.7); taeha(s, 118, 175, 66, pose='ready')
    for x, y, c1, h, w in ((60, 107, 'f8f8ff', 18, 2.6), (118, 108, 'e88a98', 7, 4)): [s.solid(s.ell(x + d * 6, y - h * .5, w, h * .62, d * 9), ramp(_mix(c1, '000000', .4), c1, 'ffffff'), 2) for d in (-1, 1)]                                                          # 토끼·돼지 가면의 귀
    return s


@key
def syd_angler():
    """검은 바다 밑: 창문 셋을 등불로 매단, 버스 두 대만 한 물고기. 이빨이 가지런히 웃는다"""
    s = Key(81, sun=(-.8, -.4), rimdir=(-1, -1), rimcol='8ae4ff', rimk=.45); r = rnd(17)
    s.sky([(0, '01060e'), (90, '04182a'), (180, '08283a')]); s.shaft([(300, -10), (360, -10), (520, 180), (260, 180)], '3a9ac0', .10, 12)
    for x, h, w in ((20, 120, 26), (84, 90, 18), (500, 130, 30), (556, 96, 22)): s.solid(s.poly([(x - w, 180), (x + w, 180), (x + w * .5, 180 - h), (x - w * .4, 176 - h)]), ramp('020a14', '06182a', '0c2c40', '1c4a5c'), 9, tex=4, texs=(10, 8), seed=x, rim=.15)
    skin = ramp('01070e', '06172a', '0e2e44', '1e5064', '4a8a92', 'a8e0d8'); cx, cy = 372, 98
    s.solid(s.poly([(486, 84), (564, 34), (556, 92), (572, 150), (484, 118)]), skin, 8, tex=3, texs=(20, 3), seed=4, base=.3)                                                             # 꼬리
    s.solid(s.poly([(330, 48), (372, 6), (420, 14), (446, 34), (474, 40), (490, 72), (400, 64)]), skin, 7, tex=3, texs=(4, 18), seed=5, base=.34)                                          # 등지느러미
    up = s.poly([(214, 88), (226, 58), (262, 36), (320, 26), (400, 36), (462, 66), (500, 96), (460, 124), (400, 112), (330, 92), (262, 86)]); lo = s.poly([(222, 126), (262, 132), (330, 124), (400, 108), (470, 104), (452, 140), (380, 166), (290, 168), (238, 152)])
    s.paint(s.poly([(214, 86), (330, 88), (420, 108), (330, 130), (228, 132)]), '01030a'); s.halo(300, 110, 60, '7a1a30', .35)
    s.solid(lo, skin, 14, tex=3.4, texs=(9, 6), seed=7, base=.30); s.solid(up, skin, 18, tex=3.4, texs=(9, 6), seed=6, base=.40)
    for i in range(26): x, y = r.uniform(300, 480), r.uniform(44, 150); s.paint((up | lo) & s.disc(x, y, 1.4), '6affea', .9, .8)                                                            # 발광점
    tt = ramp('5a7a80', 'b0d0cc', 'f0fff8', 'ffffff')
    for i in range(13): x = 220 + i * 14; y = 86 + max(0, i - 7) * 2.6; l = 24 - abs(i - 4) * 1.5; s.solid(s.poly([(x - 5, y - 2), (x + 6, y - 1), (x + 1, y + l)]), tt, 2, base=.6, line=.25); y2 = 130 - max(0, i - 6) * 2.4; s.solid(s.poly([(x + 2, y2 + 3), (x + 13, y2 + 2), (x + 6, y2 - l * .8)]), tt, 2, base=.5, line=.25)
    s.solid(s.disc(290, 58, 13), ramp('3a4a2a', 'b8b060', 'fff8b0', 'ffffff'), 5, base=.7); s.paint(s.disc(287, 59, 5), '05060a'); s.paint(s.disc(285, 56, 1.8), 'ffffff', 1, .6); s.emis += np.where(s.disc(290, 58, 12)[..., None], hexc('e8e070') * .3, 0)
    s.solid(s.curve([(330, 128, 1.2), (356, 150, 1), (350, 176, .3)], 26), skin, 7, tex=3, texs=(3, 12), seed=8, base=.42)
    stalk = [(300, 30, 1.2), (262, 0, 1), (206, 4, .8), (150, 30, .7), (112, 74, .5)]; s.solid(s.curve(stalk, 5), skin, 2, base=.6)
    for i, (x, y, sz) in enumerate(((206, 28, 15), (158, 56, 17), (110, 92, 19))):                                                                                                        # 창문 등불: 부엌·현관·아이 방
        s.paint(s.line([(x, y - sz - 16), (x, y - sz)], 1), '4a8a92'); s.halo(x, y, 78, 'ffc860', .5); s.solid(s.rect(x - sz * .8, y - sz, x + sz * .8, y + sz), ramp('3a2008', '6a4418', 'a87838'), 2); w = s.rect(x - sz * .62, y - sz * .82, x + sz * .62, y + sz * .82); s.paint(w, 'ffd878', 1, .8)
        s.paint(s.rect(x - 1, y - sz * .82, x + 1, y + sz * .82) | s.rect(x - sz * .62, y - 1, x + sz * .62, y + 1), '6a4418')
        if i == 0: s.paint(s.rect(x - 7, y + 5, x + 1, y + 10) | s.rect(x - 5, y + 3, x - 1, y + 5), '8a4a20')
        if i == 1: s.paint(s.disc(x + 4, y + 1, 3) | s.rect(x + 1, y + 4, x + 8, y + 13), '8a4a20')
        if i == 2: s.paint(s.disc(x - 5, y + 6, 4) | s.disc(x - 8, y + 2, 1.8) | s.disc(x - 2, y + 2, 1.8), '8a4a20')
    s.tones(s.Y > 158 + 6 * s.noise(60, 9, 2, seed=9), .12 + .3 * s.noise(14, 4, 3, seed=10) + .28 * np.clip(1 - np.hypot(s.X - 120, (s.Y - 160) * 2) / 170, 0, 1), ramp('01060c', '04141f', '0e2c38', '3a5a4c', '8a8a54'))
    for _ in range(46): x, y = r.uniform(0, 576), r.uniform(0, 170); q = r.uniform(1, 3); s.paint(np.abs(np.hypot(s.X - x, s.Y - y) - q) < .7, 'a8e8ff', .55)
    s.motes(60, (0, 0, 576, 170), ('5ac8e0', 'd8f8ff'), 19, (1, 1), .25)
    taeha(s, 42, 172, 58, pose='ready'); hanryeong(s, 84, 175, 61, pose='pocket', wind=1.5); return s


@key
def syd_drake():
    """세 겹 바다가 도는 구덩이: 파란 물, 검은 물, 소리 없는 물. 한가운데 잠을 설친 용, 앞에서 방패를 든 사람과 두 사람"""
    s = Key(82, sun=(-.3, -.8), rimdir=(-1, -1), rimcol='e8ffff', rimk=.5); r = rnd(19); cx, cy = 326, 84
    dx, dy = (s.X - cx) / 1.75, s.Y - cy; d = np.hypot(dx, dy); t = np.arctan2(dy, dx); sw = np.sin(t * 3 + d / 9 + 4 * s.noise(50, 22, 3, seed=2)); fo = np.sin(t * 7 + d / 5 + 6 * s.noise(24, 12, 3, seed=3))
    s.tones(d >= 0, .42 + .26 * sw + .16 * fo, ramp('03203c', '08406a', '1470a0', '3aa8d0', 'a0ecff')); s.tones((d < 84), .26 + .2 * sw + .12 * fo, ramp('01040c', '04101e', '0a2034', '184058', '4a90a8')); s.tones(d < 52, .5 + .22 * sw, ramp('0c1a24', '1c3440', '3a5a64', '7a9ca0', 'c0d8d4'))
    for R, c in ((84, 'd8fcff'), (52, 'ffffff')): e = np.abs(d - R - 2.4 * np.sin(t * 9 + 1)) < 1.5; s.paint(e, c, .9, .35)
    s.shaft([(cx - 30, -10), (cx + 40, -10), (cx + 90, 180), (cx - 80, 180)], 'd8f8ff', .16, 12)
    sc = ramp('03242e', '0a4a54', '1c7e80', '4ab8a8', 'a4f0d4', 'f4fff4'); bodypts = [(430, 176, .5), (478, 140, .8), (470, 92, 1.0), (418, 84, 1.12), (394, 122, 1.18), (346, 136, 1.2), (300, 112, 1.15), (304, 70, 1.02), (268, 46, .86)]
    m = s.curve(bodypts, 42); s.solid(m, sc, 13, tex=2.6, texs=(5, 5), seed=6); q = np.array(bodypts)
    for k in np.linspace(.4, 7.7, 34):                                                               # 등 가시와 배 비늘
        a = int(k); f = k - a; x, y, w = q[a] * (1 - f) + q[a + 1] * f; tx, ty = q[a + 1][:2] - q[a][:2]; n = np.hypot(tx, ty); nx, ny = ty / n, -tx / n; R = 21 * w; s.solid(s.poly([(x + nx * R * .8 - tx / n * 5, y + ny * R * .8 - ty / n * 5), (x + nx * R * .8 + tx / n * 5, y + ny * R * .8 + ty / n * 5), (x + nx * (R + 11), y + ny * (R + 11))]), ramp('0a5a6a', '3ab0c0', 'c8fff4'), 2, line=.3)
        s.paint(m & s.line([(x - nx * R * .35, y - ny * R * .35), (x - nx * R, y - ny * R)], 1), 'e8fff0', .35)
    hx, hy = 252, 44                                                                                 # 머리
    s.solid(s.poly([(hx - 74, hy + 24), (hx - 66, hy + 12), (hx - 34, hy + 2), (hx - 14, hy - 18), (hx + 18, hy - 22), (hx + 38, hy - 4), (hx + 34, hy + 20), (hx + 6, hy + 30), (hx - 30, hy + 30)]), sc, 11, tex=2.2, texs=(6, 5), seed=8, base=.5); s.paint(s.curve([(hx - 73, hy + 23, .6), (hx - 40, hy + 20, 1), (hx - 6, hy + 24, .7)], 2.4), '03141a'); [s.paint(s.poly([(hx - 68 + i * 9, hy + 22), (hx - 63 + i * 9, hy + 21), (hx - 66 + i * 9, hy + 29)]), 'ffffff') for i in range(6)]
    for x1, y1, x2, y2 in ((8, -18, 50, -46), (26, -14, 72, -28)): s.solid(s.curve([(hx + x1, hy + y1, 1.2), (hx + (x1 + x2) / 2 + 3, hy + (y1 + y2) / 2 - 7, .9), (hx + x2, hy + y2, .3)], 9), ramp('5a6a60', 'a8b8a0', 'f4f8e0'), 3)
    s.solid(s.ell(hx - 8, hy - 3, 9, 7), ramp('8a7a10', 'ffe060', 'ffffb8'), 3, base=.7); s.paint(s.rect(hx - 9, hy - 8, hx - 7, hy + 3), '06100c'); s.solid(s.poly([(hx - 19, hy - 5), (hx - 6, hy - 12), (hx + 4, hy - 5), (hx - 7, hy - 2)]), sc, 2, base=.35); s.paint(s.curve([(hx - 16, hy + 6, .5), (hx - 7, hy + 9, 1), (hx + 2, hy + 5, .5)], 2), '0a3a44'); s.paint(s.disc(hx - 64, hy + 13, 1.6), '03141a')          # 반쯤 감긴 눈
    for a, b in ((-60, 12), (-52, 16)): s.paint(s.curve([(hx + a, hy + b, 1), (hx + a - 32, hy + b + 20, .7), (hx + a - 54, hy + b + 4, .3)], 2), 'c8fff4', .9)
    for x0, y0 in ((548, 18), (90, 20), (500, 40)):                                                                                                                                    # 번개
        x, y = x0, y0; pts = [(x, y)]
        for _ in range(5): x += r.uniform(-15, 15); y += r.uniform(9, 17); pts.append((x, y))
        s.paint(s.line(pts, 1), 'ffffff', 1, 1)
    s.solid(s.poly([(0, 180), (0, 146), (96, 144), (190, 154), (232, 180)]), ramp('02101a', '0a2632', '1c4650', '4a7e80'), 7, tex=3.4, texs=(12, 5), seed=9)
    gx, gy = 178, 170; s.halo(gx + 22, 134, 78, 'ffd060', .5); person(s, gx, gy, 74, ramp('5a3408', 'a86c18', 'e8b040', 'fff0a0'), hair='b04a48', arm=(28, 62)); s.solid(s.ell(gx + 24, 128, 15, 23), ramp('6a4008', 'b87c1c', 'f0c04c', 'ffffc8'), 7, base=.62); s.paint(np.abs(np.hypot((s.X - gx - 24) / 15, (s.Y - 128) / 23) - .72) < .06, 'fff8c0', 1, .5); s.paint(s.disc(gx + 24, 128, 4), 'ffffff', 1, .8)          # 금빛 방패
    s.motes(120, (120, 0, 560, 176), ('ffffff', 'a0ecff'), 21, (1, 2), .3); s.rain(90, 5, 'd0f4ff', (6, 16), .4, .3)
    hanryeong(s, 54, 168, 64, pose='hand', wind=1.6); taeha(s, 112, 170, 60, pose='ready'); return s



@key
def ny_foreman():
    """마천루의 난간: 돌 망치를 쥔 우두머리 이무깃돌과 난간의 열한 마리, 갈라진 번개, 유리 안쪽의 만찬"""
    s = Key(91, sun=(-.4, -.85), rimdir=(-1, -1), rimcol='dce8ff', rimk=.6); r = rnd(23); cx = 330
    s.sky([(0, '060a1c'), (70, '16204a'), (130, '34407a')]); s.clouds('0c1434', '5a6cac', 0, 100, 120, 20, .47, 5, .85)
    for lay, (c, w, hh) in enumerate((('1c2756', (12, 26), (30, 74)), ('0f1738', (16, 34), (18, 52)))):                                                                                   # 도시
        x = -4
        while x < 580:
            w0, h0 = int(r.integers(*w)), int(r.integers(*hh)); top = 128 - h0; s.paint(s.rect(x, top, x + w0, 140), c); (s.paint(s.line([(x + w0 / 2, top), (x + w0 / 2, top - 10)], 1), c) if r.random() < .3 else None)
            for _ in range(int(w0 * h0 / 26)): a, b = x + int(r.integers(1, w0 - 1)), top + int(r.integers(2, h0)); s.paint(s.rect(a, b, a + 1, b + 1), 'ffdc98', .9, .25)
            x += w0 + int(r.integers(0, 3))
    pts = [(214, -6), (226, 18), (208, 34), (232, 58), (216, 74), (240, 104), (230, 128)]; s.halo(222, 50, 150, 'c8d8ff', .45); s.paint(s.line(pts, 4), 'dce8ff', 1, 1); s.paint(s.line(pts, 2), 'ffffff', 1, 1); [s.paint(s.line(q, 1), 'ffffff', 1, .8) for q in ([(208, 34), (186, 52), (190, 66), (172, 84)], [(232, 58), (256, 70), (252, 86)], [(216, 74), (198, 92), (202, 104)])]
    st = ramp('0c1226', '232f56', '445690', '7c92c8', 'bccdf0', 'f4f8ff')
    def garg(x, y, k, sd):                                                                           # 난간의 돌들
        P = lambda *p: s.poly([(x + a * k, y - b * k) for a, b in p]); s.solid(P((-22, 22), (-40, 48), (-20, 42), (-12, 30)) | P((22, 22), (40, 48), (20, 42), (12, 30)), st, 3, seed=sd, base=.26); s.solid(P((-15, 0), (15, 0), (13, 24), (6, 32), (-6, 32), (-13, 24)), st, 4, tex=1.5, seed=sd, base=.34); s.solid(s.ell(x, y - 37 * k, 9 * k, 9 * k) | P((-8, 42), (-13, 56), (-3, 46)) | P((8, 42), (13, 56), (3, 46)), st, 3, seed=sd + 1, base=.38); [s.paint(s.rect(x + d * 4 * k - 1, y - 39 * k, x + d * 4 * k + 1, y - 38 * k + 1), 'ffffff', 1, .8) for d in (-1, 1)]
    for i, x in enumerate((150, 188, 226, 432, 468, 504, 540, 574)): garg(x, 140, .62 + .1 * (i % 2), 50 + i)
    s.solid(s.rect(130, 138, KW, 180), st, 9, tex=2.4, texs=(24, 6), seed=6, base=.24); s.solid(s.rect(130, 134, KW, 142), st, 3, tex=1, seed=7, base=.5); [s.paint(s.line([(x, 144), (x, 180)], 1), '141c38', .7) for x in range(150, 576, 38)]; [s.solid(s.poly([(x, 180), (x + 5, 154), (x + 19, 154), (x + 24, 180)]), st, 4, base=.3) for x in range(146, 576, 38)]
    for d in (-1, 1):                                                                                # 날개
        w = s.poly([(cx + d * 26, 72), (cx + d * 58, 18), (cx + d * 104, -6), (cx + d * 128, 22), (cx + d * 116, 48), (cx + d * 100, 42), (cx + d * 94, 74), (cx + d * 76, 64), (cx + d * 62, 98), (cx + d * 34, 104)]); s.solid(w, st, 5, tex=2.4, texs=(9, 9), seed=8 + d, base=.26); [s.solid(s.line([(cx + d * 34, 78), (cx + d * a, b)], 3), st, 1, base=.6, line=.1) for a, b in ((104, -4), (116, 46), (94, 72), (62, 96))]
    def part(m, puff, sd, base=.44): s.solid(m, st, puff, tex=2.8, texs=(7, 7), seed=sd, base=base)
    for d in (-1, 1): part(s.poly([(cx + d * 8, 150), (cx + d * 52, 150), (cx + d * 48, 116), (cx + d * 26, 96), (cx + d * 6, 112)]), 11, 20 + d, .36); part(s.poly([(cx + d * 6, 158), (cx + d * 58, 158), (cx + d * 54, 146), (cx + d * 8, 146)]), 4, 23 + d); [s.solid(s.poly([(cx + d * (14 + i * 13), 152), (cx + d * (24 + i * 13), 152), (cx + d * (20 + i * 13), 166)]), ramp('5a6a9a', 'c8d4f0', 'ffffff'), 2) for i in range(4)]
    part(s.poly([(cx - 34, 132), (cx + 34, 132), (cx + 46, 78), (cx + 30, 56), (cx - 30, 56), (cx - 46, 78)]), 15, 26); [s.paint(s.curve([(cx - 22 + i, 90 + i * 9, .5), (cx, 94 + i * 9, 1), (cx + 22 - i, 90 + i * 9, .5)], 2.2), '1c284c', .75) for i in range(5)]
    part(s.curve([(cx - 42, 74, 1.2), (cx - 66, 104, 1), (cx - 48, 130, .9)], 24), 8, 27); part(s.ell(cx - 46, 134, 13, 10), 5, 28)
    part(s.poly([(cx - 27, 60), (cx - 30, 34), (cx - 18, 16), (cx + 18, 16), (cx + 30, 34), (cx + 27, 60), (cx + 12, 72), (cx - 12, 72)]), 11, 29, .5)                                   # 얼굴
    for d in (-1, 1): s.solid(s.curve([(cx + d * 20, 20, 1.3), (cx + d * 34, 4, 1), (cx + d * 26, -14, .3)], 13), st, 4, base=.6); s.solid(s.poly([(cx + d * 28, 36), (cx + d * 50, 26), (cx + d * 30, 50)]), st, 3); s.solid(s.poly([(cx + d * 3, 34), (cx + d * 24, 24), (cx + d * 24, 32), (cx + d * 5, 39)]), st, 2, base=.7); s.paint(s.poly([(cx + d * 6, 39), (cx + d * 20, 33), (cx + d * 18, 41)]), 'ffffff', 1, 1)
    part(s.ell(cx, 46, 10, 7), 4, 30, .6); s.paint(s.poly([(cx - 21, 54), (cx + 21, 54), (cx + 14, 66), (cx - 14, 66)]), '050814'); [s.solid(s.poly([(cx - 20 + i * 7, 53), (cx - 14 + i * 7, 53), (cx - 17 + i * 7, 62)]), ramp('8a9ac0', 'ffffff'), 1, line=.2) for i in range(6)]; [s.solid(s.poly([(cx + d * 13, 67), (cx + d * 19, 67), (cx + d * 16, 52)]), ramp('8a9ac0', 'ffffff'), 1, line=.2) for d in (-1, 1)]
    hm = s.poly([(cx + 58, 0), (cx + 118, -10), (cx + 126, 26), (cx + 66, 38)])
    s.solid(s.line([(cx + 74, 108), (cx + 94, 12)], 8), ramp('1c1810', '4a3a24', '8a6c40', 'c8a468'), 3); part(s.curve([(cx + 42, 74, 1.2), (cx + 72, 92, 1), (cx + 80, 70, .9)], 24), 8, 31); part(s.ell(cx + 81, 66, 12, 10), 5, 32); part(hm, 9, 33, .55); s.paint(s.line([(cx + 62, 14), (cx + 122, 3)], 2), '1c284c', .7)      # 돌 망치
    for i in range(12): a = -2.8 + i * .22; s.paint(s.line([(cx - 46 + 16 * np.cos(a), 140 + 8 * np.sin(a)), (cx - 46 + (24 + 8 * (i % 2)) * np.cos(a), 140 + (14 + 6 * (i % 2)) * np.sin(a))], 1), 'ffffff', .9, .5)
    s.solid(s.rect(0, 0, 132, 180), ramp('0c0a14', '1c1826', '342e40', '5a5064'), 6, tex=1.6, texs=(18, 8), seed=9, base=.3)                                                               # 유리 안쪽
    g = s.rect(0, 10, 120, 146); s.rgb = np.where(g[..., None], s.vgrad([(10, hexc('ffe8a8')), (90, hexc('f0a850')), (146, hexc('a85a2c'))]), s.rgb); s.emis = np.where(g[..., None], s.rgb * .22, s.emis)
    for i, x in enumerate((10, 26, 42, 58, 74, 90, 108)): h = 62 + 7 * ((i * 5) % 3); s.paint(s.poly([(x - 8, 146), (x + 8, 146), (x + 8, 146 - h * .62), (x + 5, 146 - h * .8), (x - 5, 146 - h * .8), (x - 8, 146 - h * .62)]) | s.ell(x, 146 - h * .9, 5.4, 7), '3a1c18', .92)
    for x in (22, 62, 102): s.paint(s.line([(x, 10), (x, 26)], 1), '8a5a2c'); s.paint(s.ell(x, 30, 12, 5), 'fff8dc', 1, .6)
    for x in (0, 40, 80, 119): s.paint(s.rect(x, 10, x + 2, 146), '1c1826')
    s.shaft([(120, 20), (120, 146), (260, 176), (230, 120)], 'ffc878', .16, 8); s.solid(s.poly([(0, 180), (0, 146), (300, 160), (320, 180)]), ramp('141a30', '2a3354', '4a5684', '8a92b8'), 5, tex=1.6, texs=(26, 3), seed=10, base=.38)
    s.rain(110, 8, 'c8d8ff', (5, 12), .3, .22, (130, -10, 600, 180)); taeha(s, 160, 172, 62, pose='ready'); hanryeong(s, 106, 170, 67, pose='pocket', wind=1.3); return s


@key
def la_ten():
    """재가 쏟아지는 붉은 거리: 열 겹으로 번진 늙은 개, 가슴에 박힌 시계, 검은 점 셋으로 빨려 드는 재"""
    s = Key(101, sun=(.5, -.6), rimdir=(1, -1), rimcol='ffb070', rimk=.6); r = rnd(29)
    s.sky([(0, '1c0408'), (50, '5a1410'), (100, 'b83a1c'), (134, 'f08a3c')]); s.halo(420, 122, 210, 'ffb050', .5, sq=1.6); s.clouds('2a0609', 'd85a28', 0, 110, 110, 16, .44, 6, .9)
    x = -4
    while x < 580: w, h = int(r.integers(14, 34)), int(r.integers(12, 52)); c = s.poly([(x, 140), (x, 134 - h), (x + w * .4, 134 - h - r.uniform(-8, 8)), (x + w * .6, 134 - h * .6), (x + w, 134 - h * r.uniform(.4, 1)), (x + w, 140)]); s.solid(c, ramp('14050a', '2a0c10', '4a1814', '7a2c1a'), 3, seed=x, base=.3, rim=.4); x += w - 2                      # 부서진 스카이라인
    for x, l in ((36, -12), (120, 8), (520, 10)): s.paint(s.curve([(x, 138, 1), (x + l * .3, 100, .8), (x + l, 74, .6)], 4), '1c080a'); [s.paint(s.curve([(x + l, 74, 1), (x + l + 14 * np.cos(a), 74 - 8 * np.sin(a), .9), (x + l + 25 * np.cos(a), 78 - 5 * np.sin(a) + 7, .3)], 4), '1c080a') for a in np.linspace(-.1, 3.2, 7)]       # 불탄 야자수
    s.fog('f0803a', 90, 140, .45, seed=4); s.tones(s.Y > 134, .24 + .3 * s.noise(18, 4, 3, seed=5) + .22 * np.clip(1 - np.abs(s.X - 400) / 260, 0, 1), ramp('1c070a', '3e1210', '6e2416', 'a8442a', 'e07a44'))
    for hx, hy, R in ((250, 164, 26), (352, 172, 30), (468, 160, 28)):                                                                                                                      # 검은 점 셋
        d = np.hypot((s.X - hx) / R, (s.Y - hy) / (R * .28)); s.paint(d < 1, '050103'); s.paint(np.abs(d - 1.12) < .10, 'ff9a4a', .9, .4)
        for i in range(26): a = r.uniform(0, 6.28); q0, q1 = r.uniform(1.4, 3.6), 0; x, y = hx + R * q0 * np.cos(a), hy + R * .28 * q0 * np.sin(a) - r.uniform(0, 40) * (q0 - 1) / 2; s.paint(s.line([(x, y), (x + (hx - x) * .22, y + (hy - y) * .22)], 1), 'e8c8b0', .8)
    fur = ramp('0c0608', '241214', '46241e', '7a4830', 'c08a5c', 'ffd8a8')
    P = lambda pts, ox=0, oy=0: s.poly([(a + ox, b + oy) for a, b in pts])
    BODY = [(248, 92), (282, 60), (330, 50), (366, 62), (404, 66), (438, 60), (458, 82), (452, 110), (424, 108), (392, 98), (346, 112), (300, 126), (262, 116)]; TAIL = [(446, 74), (480, 46), (506, 22), (500, 44), (470, 84)]
    HEAD = [(282, 66), (250, 80), (222, 78), (178, 72), (168, 60), (172, 50), (206, 46), (226, 30), (252, 24), (280, 36)]
    for i in range(10, 0, -1):                                                                       # 열 겹
        o = i * 11; m = P(BODY, o, -i * .8) | P(TAIL, o, -i * .8) | P(HEAD, o, -i * .8); s.tones(m, .3 + .04 * (10 - i) + (s.Y < 70) * .16, ramp('4a1410', '8a2c1a', 'd05a2c', 'ff9a58'), a=.10 + .032 * (10 - i)); e = m & ~np.roll(m, 1, 0); s.paint(e, 'ffc890', .16 + .05 * (10 - i), .1)
    LEGS = [[(272, 108, 1.4), (262, 134, 1), (268, 160, .8), (256, 166, .9)], [(300, 112, 1.4), (304, 138, 1), (298, 164, .8), (286, 170, .9)], [(424, 104, 1.7), (446, 128, 1), (430, 146, .8), (436, 164, .7), (424, 168, .9)], [(402, 106, 1.6), (416, 132, 1), (400, 150, .8), (404, 168, .7), (392, 172, .9)]]
    for i, l in enumerate(LEGS): s.solid(s.curve(l, 18), fur, 6, tex=2.2, texs=(3, 9), seed=30 + i, base=(.28, .42)[i % 2])
    s.solid(P(TAIL), fur, 5, tex=2.6, texs=(4, 6), seed=35); s.solid(P(BODY), fur, 15, tex=3.6, texs=(4, 9), seed=36)
    for i in range(6): s.paint(s.curve([(352 + i * 14, 72, .4), (346 + i * 14, 92, 1), (352 + i * 14, 110, .4)], 2), '180a0c', .6)                                                          # 갈비뼈
    s.solid(P([(262, 84), (296, 44), (326, 60), (318, 112), (276, 118)]), fur, 12, tex=4, texs=(4, 9), seed=37); s.solid(P(HEAD), fur, 9, tex=2.6, texs=(5, 6), seed=38, base=.48)
    s.solid(P([(212, 76), (178, 80), (172, 90), (196, 98), (236, 90)]), fur, 5, tex=2, seed=39, base=.34); s.paint(P([(172, 70), (230, 76), (228, 88), (176, 84)]), '240406'); [s.paint(P([(174 + i * 8, 70), (180 + i * 8, 71), (176 + i * 8, 80)]), 'fff0d0') for i in range(6)]; [s.paint(P([(178 + i * 8, 87), (183 + i * 8, 87), (181 + i * 8, 79)]), 'fff0d0') for i in range(5)]
    for q in ([(252, 28), (262, 2), (274, 32)], [(238, 30), (240, 8), (254, 28)]): s.solid(P(q), fur, 3, base=.4)
    s.solid(s.ell(172, 54, 6, 5), ramp('050204', '1c1014', '5a4a4a'), 2); s.paint(s.poly([(216, 48), (232, 44), (230, 52), (220, 54)]), 'ffe060', 1, .9); s.paint(s.disc(225, 49, 1.4), '1c0608'); [s.paint(s.line([(196 + i * 6, 58), (204 + i * 6, 62)], 1), 'e8d8c8', .5) for i in range(5)]
    cxx, cyy = 292, 92; s.halo(cxx, cyy, 60, 'fff0c0', .4); s.solid(s.disc(cxx, cyy, 23), ramp('4a2c08', '9a6418', 'e8b040', 'fff0a0'), 5); s.solid(s.disc(cxx, cyy, 18.5), ramp('c8bca0', 'f4ecd8', 'ffffff', 'ffffff'), 4, base=.8, rim=0); s.emis += np.where(s.disc(cxx, cyy, 18)[..., None], hexc('fff0c0') * .28, 0)
    for i in range(12): a = i * np.pi / 6; s.paint(s.line([(cxx + 15 * np.cos(a), cyy + 15 * np.sin(a)), (cxx + 17.5 * np.cos(a), cyy + 17.5 * np.sin(a))], 1), '2a1408')
    s.paint(s.line([(cxx, cyy), (cxx - 9, cyy + 6)], 2), '2a1408'); s.paint(s.line([(cxx, cyy), (cxx + 1, cyy - 14)], 1), '2a1408'); s.paint(s.line([(cxx, cyy), (cxx + 12, cyy - 8)], 1), 'd82a1c'); s.paint(np.abs(np.hypot(s.X - cxx, s.Y - cyy) - 28) < .8, 'ffd890', .5, .4); s.paint((np.abs(np.hypot(s.X - cxx, s.Y - cyy) - 36) < .8) & (s.X > cxx), 'ffd890', .3, .3)
    s.motes(150, (0, 0, 576, 176), ('2a1412', 'e8c8b0', '5a2a20', 'ff9a4a'), 33, (1, 3), .05); s.motes(60, (150, 40, 560, 170), ('ffb050', 'ffe0a0'), 34, (1, 1), .7)
    s.solid(s.poly([(0, 180), (0, 152), (110, 150), (176, 162), (190, 180)]), ramp('120608', '2a0e10', '4c1c16', '8a3a26'), 6, tex=3.6, texs=(9, 5), seed=40); hanryeong(s, 52, 166, 66, pose='hand', wind=1.6); taeha(s, 112, 170, 63, pose='ready'); return s


@key
def tea_unknown():
    """초상화의 방: 끌로 지워진 명패를 단 대리석 기사, 뒤에서 한꺼번에 눈을 뜬 그림들, 지워지는 바닥"""
    s = Key(111, sun=(-.2, -.95), rimdir=(1, -1), rimcol='fff0c8', rimk=.45); r = rnd(37); cx = 330
    s.sky([(0, '15101c'), (120, '3a2c3c')]); m = s.Y < 128; s.tones(m, .22 + .36 * np.clip(1 - np.hypot(s.X - cx, (s.Y - 30) * 1.4) / 260, 0, 1) + .06 * (((s.X + (s.Y // 14) * 7) % 14) < 7) * ((s.Y % 14) < 7), ramp('140e1a', '241a2c', '382a40', '544058', '7a5e70'))
    gold = ramp('3a2408', '7a4e14', 'c08a2c', 'ffd870')
    fr = [(18, 12, 46, 40), (76, 6, 38, 48), (126, 14, 50, 36), (188, 8, 36, 46), (430, 10, 40, 46), (482, 6, 48, 38), (540, 12, 40, 44), (24, 66, 38, 44), (76, 68, 48, 38), (138, 62, 38, 46), (190, 66, 34, 40), (440, 68, 48, 38), (500, 58, 36, 48), (546, 70, 40, 38)]
    for i, (x, y, w, h) in enumerate(fr):                                                            # 눈을 뜬 초상화들
        s.solid(s.rect(x - 4, y - 4, x + w + 4, y + h + 4), gold, 3, tex=1.4, texs=(3, 3), seed=i); bg = [('1c2a24', '3a5244'), ('2a1c1c', '5a3a30'), ('1c2034', '3c4668')][i % 3]; s.tones(s.rect(x, y, x + w, y + h), .2 + .7 * (1 - np.hypot(s.X - x - w / 2, s.Y - y - h * .4) / 34), ramp(bg[0], bg[1])); ax, ay = x + w / 2, y + h * .46
        coat = ['5a1c24', '24365a', '3a3a34', '6a5a2c'][i % 4]; s.solid(s.ell(ax, y + h + 8, w * .42, h * .42) & s.rect(x, y, x + w, y + h), ramp(_mix(coat, '000000', .5), coat, _mix(coat, 'ffffff', .3)), 5, rim=0); s.solid(s.ell(ax, ay, 8, 10), ramp('6a4438', 'b08468', 'e8c4a4'), 4, rim=0); hc = ['d8d4cc', '3a2418', '8a8480', 'a86a30'][(i * 3) % 4]; s.solid(s.ell(ax, ay - 6, 9.5, 6), ramp(_mix(hc, '000000', .5), hc), 2, rim=0)
        for d in (-1, 1): s.paint(s.ell(ax + d * 3.6, ay, 2.8, 2.2), 'ffffff', 1, .7); s.paint(s.rect(ax + d * 3.6 - .8, ay - 1, ax + d * 3.6 + .9, ay + 1.4), '10060a')
    for y in (59, 122): s.solid(s.rect(0, y, KW, y + 4), gold, 2, base=.3)
    planks(s, 126, ('140c10', '2c1c1c', '4c302a', '7a5440', 'b88a64'), vx=cx, seed=11); fl = (s.Y > 132) & (s.noise(60, 9, 3, seed=12) > .54); s.paint(fl, 'f8f8ff', .95, .12); s.paint(fl & ~np.roll(fl, 1, 0), 'a8acc8', .8)
    s.shaft([(cx - 26, -10), (cx + 30, -10), (cx + 120, 178), (cx - 116, 178)], 'fff0c8', .24, 8)
    mb = ramp('3a3e56', '6e7490', 'a4aac0', 'd4d8e4', 'f6f6fa', 'ffffff'); st = lambda m, puff, sd, base=.42: (s.solid(m, mb, puff, tex=1.2, texs=(12, 12), seed=sd, base=base), s.paint(m & (np.abs(s.noise(26, 18, 3, seed=sd + 3) - .5) < .012), '8a90a8', .7))
    for d in (-1, 1): st(s.poly([(cx + d * 8, 172), (cx + d * 42, 172), (cx + d * 38, 138), (cx + d * 9, 138)]), 8, 60 + d); st(s.poly([(cx + d * 6, 142), (cx + d * 40, 142), (cx + d * 34, 112), (cx + d * 4, 112)]), 8, 63 + d, .34); st(s.ell(cx + d * 24, 140, 13, 7), 5, 66 + d, .5); st(s.poly([(cx + d * 4, 176), (cx + d * 50, 176), (cx + d * 42, 166), (cx + d * 8, 166)]), 4, 68 + d)
    st(s.poly([(cx - 38, 120), (cx + 38, 120), (cx + 50, 72), (cx + 38, 56), (cx - 38, 56), (cx - 50, 72)]), 14, 70); s.paint(s.curve([(cx + 26, 58, .6), (cx + 14, 78, 1), (cx + 28, 96, .8), (cx + 16, 118, .5)], 2.2), '3a3e56', .9); s.paint(s.curve([(cx + 14, 78, 1), (cx, 84, .4)], 1.8), '3a3e56', .9)
    for d in (-1, 1): st(s.ell(cx + d * 54, 66, 22, 17), 9, 73 + d, .5); s.paint(np.abs(np.hypot((s.X - cx - d * 54) / 22, (s.Y - 66) / 17) - .72) < .05, '8a90a8', .8)
    st(s.curve([(cx + 60, 74, 1.1), (cx + 74, 102, 1), (cx + 58, 126, .9)], 23), 8, 76); st(s.ell(cx + 55, 130, 12, 10), 5, 77); st(s.curve([(cx - 60, 74, 1.1), (cx - 84, 92, 1), (cx - 98, 72, .9)], 23), 8, 78)
    st(s.poly([(cx - 104, 66), (cx - 94, 60), (cx - 128, -14), (cx - 146, -18), (cx - 142, -4)]), 4, 80, .6); s.paint(s.line([(cx - 100, 62), (cx - 138, -10)], 1), '6e7490', .8); st(s.poly([(cx - 122, 74), (cx - 82, 56), (cx - 80, 62), (cx - 119, 80)]), 3, 81, .5); st(s.ell(cx - 97, 74, 12, 10), 5, 79)      # 돌 검
    st(s.poly([(cx - 21, 58), (cx - 22, 30), (cx - 12, 14), (cx + 12, 14), (cx + 22, 30), (cx + 21, 58), (cx, 64)]), 9, 82, .5); s.paint(s.rect(cx - 17, 33, cx + 17, 39), '080a14'); [s.paint(s.rect(cx + d * 8 - 2, 34, cx + d * 8 + 2, 37), 'ffd060', 1, 1) for d in (-1, 1)]; [s.paint(s.rect(cx + a, 44, cx + a + 2, 55), '3a3e56') for a in (-11, -4, 3, 9)]; s.paint(s.line([(cx, 14), (cx, 33)], 1), '8a90a8')
    st(s.curve([(cx - 2, 16, .8), (cx + 14, 0, 1.2), (cx + 42, 8, 1), (cx + 52, 32, .4)], 15), 6, 83, .58)                                                                                 # 투구 깃
    s.solid(s.rect(cx - 27, 74, cx + 27, 96), gold, 4, base=.55); s.paint(s.rect(cx - 24, 77, cx + 24, 93), 'c8983c'); [s.paint(s.line([(a, b), (a + r.uniform(4, 9), b + r.uniform(-4, 4))], 1), '4a2e0c', .85) for a, b in zip(r.uniform(cx - 23, cx + 14, 26), r.uniform(79, 91, 26))]; [s.paint(s.disc(cx + a, b, 1.3), '4a2e0c') for a in (-25, 25) for b in (76, 94)]      # 끌로 지워진 명패
    for a, b, w in zip(r.uniform(170, 500, 30), r.uniform(134, 176, 30), r.uniform(3, 10, 30)): s.solid(s.poly([(a, b), (a + w, b - w * .5), (a + w * 1.3, b + 3)]), mb, 2)
    s.motes(70, (120, 0, 540, 176), ('fff0c8', 'ffffff'), 38, (1, 1), .4); hanryeong(s, 44, 176, 70, pose='pocket', wind=.6); taeha(s, 148, 178, 66, pose='ready'); return s



@key
def riverside_table():
    """밤 아홉 시의 강가: 컵라면 둘을 놓고 나란히 앉은 뒷모습, 물 위에 뜬 65, 멀리 불 켜진 4층"""
    s = Key(121, sun=(-.2, -.8), rimdir=(1, -1), rimcol='dce8ff', rimk=.6); r = rnd(41); tx = 288
    s.sky([(0, '050818'), (56, '101a40'), (104, '2c3a72')]); s.stars(120, 80, 6); s.halo(96, 24, 60, 'f0f4ff', .4); s.solid(s.disc(96, 24, 9), ramp('c8d0ec', 'f4f6ff', 'ffffff'), 4, base=.8, rim=0, line=0); s.clouds('0c1434', '46548c', 0, 74, 120, 11, .5, 9, .8)
    for lay, (c, hh, b) in enumerate((('18224e', (14, 40), 104), ('0c1230', (8, 26), 108))):
        x = -4
        while x < 580:
            w, h = int(r.integers(10, 28)), int(r.integers(*hh)); s.paint(s.rect(x, b - h, x + w, 112), c); [s.paint(s.rect(x + int(a), b - int(q), x + int(a) + 1, b - int(q) + 1), 'ffd890', .9, .35) for a, q in zip(r.uniform(1, w - 1, 6), r.uniform(1, h, 6))]; x += w + int(r.integers(0, 4))
    s.paint(s.rect(476, 66, 542, 110), '0a0f28'); [s.paint(s.rect(480 + i * 8, 71 + j * 8, 485 + i * 8, 75 + j * 8), '18204a') for i in range(8) for j in range(5)]; s.paint(s.rect(504, 79, 517, 83), 'fff4d8', 1, .9); s.halo(510, 81, 34, 'ffe8b0', .4)                               # 불 켜진 4층
    for x0 in range(0, 576, 58): s.paint(s.rect(x0, 101, x0 + 58, 103), '1c2650'); s.paint(s.rect(x0 + 26, 103, x0 + 30, 112), '141c40'); s.paint(s.rect(x0 + 27, 98, x0 + 29, 100), 'ffc870', 1, .7)                                                                          # 다리
    s.solid(s.poly([(tx - 26, 112), (tx - 21, -6), (tx + 21, -6), (tx + 26, 112)]), ramp('8a98cc', 'bccaf2', 'e8eeff', 'ffffff'), 9, tex=.6, texs=(8, 20), seed=7, base=.62, rim=0); s.halo(tx, 50, 130, 'c8d8ff', .34); s.emis += np.where(s.poly([(tx - 24, 112), (tx - 20, -6), (tx + 20, -6), (tx + 24, 112)])[..., None], hexc('b8c8ff') * .20, 0); s.clouds('3a4880', 'c8d4f8', -14, 16, 60, 8, .36, 11, .85)
    seg = {'6': 'abcdefg'.replace('b', ''), '5': 'afgcd'}                                             # 탑의 숫자
    for i, ch in enumerate('65'):
        x, y = tx - 14 + i * 16, 42; bars = dict(a=(0, 0, 11, 3), b=(8, 0, 11, 12), c=(8, 11, 11, 23), d=(0, 20, 11, 23), e=(0, 11, 3, 23), f=(0, 0, 3, 12), g=(0, 10, 11, 13)); [s.paint(s.rect(x + bars[q][0], y + bars[q][1], x + bars[q][2], y + bars[q][3]), '2a7a9a', 1, .25) for q in seg[ch]]
    s.water(112, '050a22', '1a2658', 'ffe0a8', mirror=.62, wob=5, y1=152); s.paint(s.rect(0, 112, KW, 152) & (np.abs(s.X - tx) < 24 + (s.Y - 112) * .4) & (s.noise(18, 1.2, 2, seed=12) > .46), 'dce8ff', .55, .25)
    s.solid(s.poly([(0, 180), (0, 150), (KW, 150), (KW, 180)]), ramp('0a0e1c', '182036', '2a3450', '46527a'), 5, tex=1.8, texs=(18, 4), seed=13, base=.36); s.paint(s.rect(0, 150, KW, 151), '5a6a9a', .6)
    s.solid(s.rect(0, 58, 92, 176), ramp('1c2a30', '3a5458', '6a8c88', 'a8ccc0'), 4, base=.5); s.paint(s.rect(6, 72, 86, 150), 'd8f8ec', 1, .55); s.paint(s.rect(0, 58, 92, 68), 'fffff0', 1, .7); s.halo(60, 112, 130, 'd8fff0', .26)                                                 # 편의점 진열창
    for j in range(5):
        s.paint(s.rect(6, 86 + j * 14, 86, 88 + j * 14), '6a8c88')
        for i in range(12): c = ('e85a5a', 'f0b840', '4a9ad0', '5ab87a', 'f08ab0', 'ffffff')[int(r.integers(6))]; h = int(r.integers(6, 11)); s.paint(s.rect(8 + i * 6.4, 86 + j * 14 - h, 12.6 + i * 6.4, 86 + j * 14), c, .9)
    s.shaft([(92, 70), (92, 160), (300, 180), (220, 120)], 'd8fff0', .10, 10)
    tb = ramp('5a6a8a', '9aaac8', 'd8e4f4', 'ffffff'); s.solid(s.poly([(tx - 52, 134), (tx + 52, 134), (tx + 64, 144), (tx - 64, 144)]), tb, 3, base=.62); s.solid(s.rect(tx - 64, 143, tx + 64, 147), tb, 1, base=.4); [s.solid(s.rect(tx + d * 48 - 2, 147, tx + d * 48 + 2, 174), tb, 1, base=.4) for d in (-1, 1)]
    for d in (-1, 1):                                                                                # 컵라면
        x = tx + d * 17; s.solid(s.poly([(x - 9, 120), (x + 9, 120), (x + 6.5, 139), (x - 6.5, 139)]), ramp('8a1c1c', 'd83a2c', 'ff7a50', 'ffd8b0'), 4, base=.55); s.paint(s.rect(x - 7, 127, x + 7, 131), 'fff4e0'); s.solid(s.ell(x, 119.5, 10, 2.6), ramp('c8c8d0', 'ffffff'), 1, base=.8); s.paint(s.line([(x - 12, 117), (x + 12, 119)], 1), 'd8a860'); s.paint(s.line([(x - 12, 119), (x + 12, 117)], 1), 'e8c080')
        for i in range(30): s.paint(s.rect(x + 2.4 * np.sin(i / 4 + d) + d * i * .12, 114 - i, x + 2.4 * np.sin(i / 4 + d) + 2 + d * i * .12, 115 - i), 'ffffff', .42 * (1 - i / 30))
    seated(s, tx - 78, 178, 74, 'taeha'); seated(s, tx + 78, 178, 78, 'hanryeong'); return s


def _names(mic):
    s = Key(131, sun=(-.95, -.15), rimdir=(-1, -1), rimcol='ffd8a0', rimk=.75); r = rnd(43)
    s.sky([(0, '2a3468'), (34, '6a5a8c'), (62, 'd87c6a'), (86, 'ffb868'), (100, 'ffe8b0')]); s.halo(70, 100, 230, 'ffd890', .55, sq=1.5); s.solid(s.disc(70, 101, 13), ramp('ffe8a0', 'fff8d8', 'ffffff'), 5, base=.9, rim=0, line=0); s.clouds('5a4a80', 'ffb888', 0, 78, 150, 9, .47, 14, .85); s.stars(30, 26, 8)
    s.water(102, '3a3a6c', 'b87a78', 'fff0c0', mirror=.6, wob=6, y1=136); s.paint(s.rect(0, 102, 260, 136) & (np.abs(s.X - 70) < 14 + (s.Y - 102) * .9) & (s.noise(16, 1.1, 2, seed=15) > .42), 'fff4d0', .8, .35)
    s.tones(s.Y > 134, .30 + .3 * s.noise(30, 3, 3, seed=16) + .34 * np.clip(1 - s.X / 420, 0, 1), ramp('3a2430', '6a4440', 'a87050', 'e0a468', 'ffdca0'))
    wl = s.poly([(212, 20), (KW, 2), (KW, 150), (212, 138)]); s.solid(wl, ramp('0a0a12', '16161f', '26262f', '40404a', '6a6470'), 6, tex=1, texs=(30, 30), seed=17, base=.34)                                                              # 이름의 벽
    g = np.clip(1 - (s.X - 212) / 330, 0, 1) ** 1.4 * wl; s.add(g, 'ff9a50', .22); s.solid(s.poly([(204, 24), (212, 20), (212, 138), (204, 134)]), ramp('8a5a3a', 'e8a868', 'ffe0a8'), 2, base=.8)
    for c in range(12):
        x = 222 + c * 29.5; t0, t1 = 20 - (x - 212) * .05 + 7, 138 + (x - 212) * .033 - 24
        for y in np.arange(t0, t1, 4.1): q = x; [s.paint(s.rect(q + a, y, q + a + b, y + 1), 'e8d8b8', float(np.clip(1.05 - (x - 212) / 460, .35, 1)), .06) for a, b in ((0, int(r.integers(5, 9))), (11, int(r.integers(6, 12))))]
        s.paint(s.line([(x - 4, t0 - 4), (x - 4, t1 + 6)], 1), '08080e', .8)
    if mic: s.paint(s.rect(541, 96, 566, 98), 'fff8e0', 1, .9); s.halo(553, 97, 44, 'fff0c0', .5)          # 마지막 이름
    else: s.paint(s.rect(541, 94, 566, 101), '3a3640')
    for i in range(24): x, y = 16 + (i % 8) * 24 + (i // 8) * 7, 146 + (i // 8) * 11; ch = ramp('3a3a58', '7a7a9a', 'f0d8b0'); s.solid(s.rect(x, y - 9, x + 10, y - 3), ch, 1, line=.2, base=.6); s.paint(s.rect(x, y - 2, x + 12, y), '4a4a68'); s.paint(s.line([(x + 1, y), (x + 10, y + 6)], 1), '2a2438'); s.paint(s.line([(x + 10, y), (x + 1, y + 6)], 1), '2a2438'); s.paint(s.rect(x - 16, y + 6, x + 10, y + 7), '4a2c34', .35)              # 접이의자와 그림자
    def shadow(x, y, w): s.paint(s.poly([(x - 4, y), (x + 4, y), (x + w, y + 7), (x + w - 14, y + 8)]), '2a1826', .4)
    pal = [ramp('2a1a28', '5a3a4a', 'a87a70'), ramp('1a2438', '3a4a68', '8a94a8'), ramp('3a2418', '7a5030', 'd09a60'), ramp('1c2c28', '3c5a4e', '8aa88a')]; hair = ('2a1c1a', 'd8d4cc', '6a3a20', '1c1a22', 'a88a60')
    if not mic:
        mx = 262; s.paint(s.line([(mx, 172), (mx, 122)], 2), '14121a'); s.paint(s.line([(mx, 122), (mx + 8, 116)], 2), '14121a'); s.solid(s.ell(mx + 10, 115, 3.4, 2.6), ramp('14121a', '6a6470', 'ffd8a0'), 1); s.paint(s.rect(mx - 8, 171, mx + 9, 174), '14121a')
        for i, x in enumerate((284, 306, 327, 348, 368)): shadow(x, 172, 46); person(s, x, 172 - (i % 2) * 2, 54 + (i * 7) % 6, pal[i % 4], hair=hair[i % 5], long=i in (1, 4))
        shadow(424, 174, 48); person(s, 424, 174, 60, ramp('3a2a30', '7a5a4a', 'c89870'), hair='a86a30', arm=(30, 60)); s.solid(s.rect(441, 135, 453, 140), ramp('6a6a74', 'd8d8e0', 'ffffff'), 1, base=.8); s.halo(447, 137, 24, 'fff0c0', .5)                                   # 하모니카를 내미는 손
        shadow(470, 173, 40); person(s, 470, 173, 56, ramp('4a1c28', '8a3a4a', 'd88a80'), hair='b0a8a0', flip=True, arm=(22, 58), long=True)
        shadow(508, 176, 50); taeha(s, 508, 176, 64, pose='low'); shadow(546, 176, 50); hanryeong(s, 546, 176, 68, pose='pocket', wind=.8)
    else:
        for i, x in enumerate((226, 246, 480, 502)): shadow(x, 166, 40); person(s, x, 166, 50 + (i * 5) % 6, pal[i % 4], hair=hair[(i * 2) % 5], long=i == 2)
        shadow(306, 175, 56); person(s, 306, 175, 66, ramp('4a1c28', '8a3a4a', 'e09a88'), hair='b0a8a0', arm=(32, 64), long=True); mx = 278; s.paint(s.line([(mx, 176), (mx, 124)], 2), '14121a'); s.paint(s.line([(mx, 124), (mx + 9, 118)], 2), '14121a'); s.solid(s.ell(mx + 11, 117, 3.6, 2.8), ramp('14121a', '6a6470', 'ffd8a0'), 1); s.paint(s.rect(mx - 9, 175, mx + 10, 178), '14121a')
        cl = s.poly([(322, 128), (382, 124), (386, 156), (370, 152), (354, 158), (338, 153), (324, 158)]); s.solid(cl, ramp('101018', '22222e', '3c3a4a', '6a6070'), 4, tex=2, texs=(6, 14), seed=18); [s.paint(s.curve([(330, 135 + i * 7, .6), (350, 133 + i * 7, 1), (376 - i * 6, 132 + i * 7, .7)], 2), 'fff4dc', 1, .35) for i in range(3)]; s.paint(s.line([(364, 146), (372, 138)], 1), 'ffffff', 1, .8); s.halo(354, 140, 46, 'ffe0a8', .35)      # 흰 실로 새긴 이름
        shadow(420, 176, 50); taeha(s, 420, 176, 65, pose='low'); shadow(454, 177, 50); hanryeong(s, 454, 177, 69, pose='pocket', wind=.8)
    s.motes(46, (0, 30, 520, 172), ('ffe0a0', 'fff8e0'), 44, (1, 1), .6); return s


@key
def la_names_dawn():
    """귤색 새벽의 벽 앞: 줄을 서서 이름을 읽는 사람들, 내민 하모니카, 재투성이로 올라온 두 사람"""
    return _names(False)


@key
def la_mic_dawn():
    """마이크 앞의 재봉사: 흰 실로 새긴 이름, 벽 끝에 켜진 마지막 한 줄"""
    return _names(True)


def _roof(red):
    s = Key(141, sun=(.3, -.8) if not red else (.8, -.4), rimdir=(1, -1), rimcol='ffcf90' if not red else 'ff9a6a', rimk=.55); r = rnd(47)
    s.sky([(0, '141826'), (60, '3a3440'), (110, '8a5a40'), (128, 'b87a48')] if not red else [(0, '1c0610'), (50, '5a1420'), (100, 'b0342a'), (128, 'e86a38')])
    s.clouds(*(('1c1e2c', 'a87050') if not red else ('2a0812', 'e85a34')), 0, 104, 130, 18, .40, 21, .95); s.halo(150, 126, 230, 'ff9a50' if not red else 'ff5a30', .28, sq=1.5)
    cs = (('2c2c3e', (40, 92)), ('1a1b2a', (26, 66))) if not red else (('4a1a26', (40, 92)), ('260c18', (26, 66)))
    for c, hh in cs:
        x = -6
        while x < 580:
            w, h = int(r.integers(18, 42)), int(r.integers(*hh)); top = 134 - h; s.paint(s.rect(x, top, x + w, 140), c); s.paint(s.rect(x, top, x + w, top + 1), _mix(c, 'ffb070', .35)); (s.paint(s.rect(x + w * .3, top - 9, x + w * .7, top), c), s.paint(s.line([(x + w * .5, top - 24), (x + w * .5, top - 9)], 1), c)) if r.random() < .4 else None
            for a in range(x + 3, x + w - 2, 4):
                for b in range(top + 4, 132, 5): (s.paint(s.rect(a, b, a + 2, b + 2), 'ffd088' if r.random() < .7 else 'c8e0f0', .85, .2) if r.random() < .27 else None)
            x += w + int(r.integers(0, 5))
    s.fog('8a5a48' if not red else 'c84a30', 60, 136, .4, seed=22)
    s.water(134, '0c0e18' if not red else '18060c', '2c2a36' if not red else '4a1620', 'ffc890', mirror=.5, wob=6, clear=-1); s.solid(s.rect(0, 128, KW, 137), ramp('0a0c14', '1c1e2a', '38384a', '6a6070') if not red else ramp('14060c', '2c0e18', '5a2028', 'a8483c'), 4, tex=1.4, texs=(24, 4), seed=23)                      # 젖은 옥상
    wood = ramp('0c0a0e', '241a18', '463026', '7a5238', 'b8865a'); tx = 196
    for x in (-34, -12, 12, 34): s.solid(s.line([(tx + x * .9, 66), (tx + x * 1.15, 160)], 4), wood, 2, base=.4)
    s.paint(s.line([(tx - 34, 100), (tx + 36, 140)], 2) | s.line([(tx + 34, 100), (tx - 36, 140)], 2), '241a18'); tk = s.rect(tx - 44, 14, tx + 44, 70); s.tones(tk, .5 - .42 * np.abs((s.X - tx + 12) / 50) ** 1.6 + .10 * s.noise(3, 30, 2, seed=24) - .22 * ((s.X.astype(int) - int(tx)) % 8 == 0), wood); [s.paint(tk & (np.abs(s.Y - y) < 1.2), '0c0a0e', .8) for y in (22, 36, 50, 63)]                        # 나무 물탱크
    s.solid(s.poly([(tx - 50, 15), (tx, -14), (tx + 50, 15)]), wood, 7, base=.36); s.solid(s.rect(tx - 48, 69, tx + 48, 73), wood, 2); s.solid(s.line([(tx + 50, 18), (tx + 50, 160)], 3), ramp('14141c', '3a3a46', '7a7a86'), 1); [s.paint(s.line([(x, 73), (x, 73 + l)], 1), 'ffe8c8', .55, .2) for x, l in zip(r.uniform(tx - 46, tx + 46, 20), r.uniform(6, 30, 20))]
    br = s.rect(432, 30, KW, 162); row = (s.Y // 5).astype(int); s.solid(br, ramp('140c10', '34201e', '5e3a2c', '8e5a40'), 9, tex=1.6, texs=(7, 4), seed=25, base=.4); s.paint(br & ((s.Y.astype(int) % 5 == 0) | ((s.X.astype(int) + (row % 2) * 6) % 12 == 0)), '140c10', .45); s.solid(s.rect(426, 24, KW, 31), ramp('1c161c', '4a3c40', '8a7068'), 2)                                              # 계단실
    if red: s.paint(s.rect(474, 62, 520, 158), 'ffe0a0', 1, .7); s.solid(s.poly([(520, 62), (548, 54), (548, 168), (520, 158)]), ramp('3a1c18', '7a3c2c', 'c87a50'), 3); s.shaft([(474, 64), (520, 64), (470, 180), (330, 180)], 'ffd890', .42, 7); s.halo(490, 112, 120, 'ffc870', .36)
    else: s.solid(s.rect(474, 62, 520, 158), ramp('1c1a20', '3a343a', '5e5250', '8a7868'), 3, base=.5); s.paint(s.rect(474, 62, 477, 158), 'ffe8a8', 1, .9); s.shaft([(472, 64), (478, 64), (470, 180), (424, 180)], 'ffd890', .34, 5); s.halo(476, 112, 56, 'ffd890', .32); s.paint(s.disc(481, 112, 1.6), 'e8c890')
    s.paint(s.line([(462, 48), (532, 48)], 2), '1c161c'); s.paint(s.rect(494, 49, 500, 53), 'fff0c0', 1, .9 if not red else .4)
    cream = ramp('3a3440', '6e6468', 'a89a92', 'dccfc0', 'fff4e4') if not red else ramp('3a1c24', '7a4440', 'b87a68', 'e8b89a', 'fff0d8')
    for x, c in ((262, '2a4a8a'), (344, 'e8dccc')): m = s.rect(x - 9, 160, x + 9, 180) & (s.noise(12, 1.3, 2, seed=x) > .38); s.paint(m, c, .4)
    taeha(s, 262, 164, 74, pose='low'); hanryeong(s, 344, 162, 78, pose='pocket', wind=.25, COAT=cream)
    if red:                                                                                          # 무전기를 두 손으로 든 사람
        person(s, 434, 168, 66, ramp('24283a', '4a5068', '9098a8'), hair='9c9aa2', arm=(16, 78)); s.solid(s.rect(424, 110, 432, 124), ramp('101014', '2c2c34', '5a5a64'), 2); s.paint(s.rect(425.5, 112, 430.5, 116), 'ff5a3a', 1, .9); s.paint(s.line([(425, 110), (420, 90)], 1), '9098a8'); [s.paint((np.abs(np.hypot(s.X - 420, s.Y - 90) - R) < .8), 'ffb080', .75 - R / 60, .5) for R in (9, 18, 28)]
    for _ in range(46): x, y = r.uniform(0, KW), r.uniform(140, 178); q = r.uniform(3, 8); s.paint(np.abs(np.hypot((s.X - x) / q, (s.Y - y) / (q * .34)) - 1) < .16, 'ffd8b0' if red else 'c8d0e0', .45)                                                                                        # 빗방울 동심원
    dry = s.rgb.copy(); s.rain(420, 31, 'd8dcec' if not red else 'ffc8b0', (7, 18), .22, .42); u = s.poly([(tx - 44, 74), (tx + 44, 74), (tx + 62, 164), (tx - 30, 164)]); s.rgb = np.where(u[..., None], dry * .7 + s.rgb * .3, s.rgb); return s


@key
def tea_roof_rain():
    """자정 무렵의 옥상: 나무 물탱크 밑, 두 걸음 떨어진 두 사람, 손가락 하나만큼 열린 문"""
    return _roof(False)


@key
def tea_roof_red():
    """붉어진 구름 아래의 옥상: 무전기를 두 손으로 든 사람, 활짝 열린 문"""
    return _roof(True)


@key
def cai_fogwall():
    """안개벽: 하얗게 빛나는 속을 다섯 발로 걷는 것. 한 발은 벽 밖으로 나와 있다. 검은 모래가 쌓이는 등 두 개, 그 사이에 선 두 사람"""
    s = Key(121, sun=(-.1, -.9), rimdir=(0, -1), rimcol='ffe8dc', rimk=.5); r = rnd(121); cx = 300
    s.sky([(0, '14060c'), (70, '3c0c16'), (140, '6a1820')]); n = s.noise(110, 30, 4, seed=122); s.paint(np.ones((KH, KW), bool), '8e1f28', np.clip((n - .44) * 3.2, 0, 1) * .9); s.paint(np.ones((KH, KW), bool), 'd8483c', np.clip((s.noise(70, 18, 4, seed=123) - .60) * 4, 0, 1) * .8); s.paint(np.ones((KH, KW), bool), '0c0408', np.clip((s.noise(60, 24, 4, seed=124) - .58) * 4, 0, 1) * .85)
    g = np.exp(-(((s.X - cx) / 130) ** 2 + ((s.Y - 88) / 72) ** 2) * 1.1); w = np.clip(g * 1.5 - (1 - s.noise(44, 16, 4, seed=125)) * .62, 0, 1); s.paint(np.ones((KH, KW), bool), 'e8c8bc', w * .95, .15); s.paint(np.ones((KH, KW), bool), 'ffffff', np.clip(g * 1.7 - 1.02 - (1 - n) * .3, 0, 1), .3)
    for i in range(7): x = 40 + i * 84 + r.uniform(-14, 14); s.shaft([(x, -10), (x + 26, -10), (x + 50, 150), (x - 10, 150)], '000000' if i % 2 else 'ff6a50', -.12 if i % 2 else .07, 9)
    b = ramp('0a0308', '1a0810', '34121a', '5e242a', 'a85850')
    # 다섯 다리: 뒤의 둘은 안개에 묻히고, 앞의 하나는 손처럼 벽 밖으로 나온다
    for pts, q, c in (([(326, 52, 1.2), (372, 12, .9), (392, 84, .7), (384, 152, .45)], 13, 1), ([(276, 54, 1.2), (246, 20, .9), (232, 88, .7), (242, 152, .45)], 13, 1), ([(344, 56, 1.3), (410, 26, 1.0), (440, 96, .75), (430, 160, .5)], 16, 0), ([(262, 58, 1.3), (206, 24, 1.0), (180, 98, .75), (190, 162, .5)], 16, 0)):
        m = s.curve(pts, q); s.solid(m, b if not c else ramp('4a1a20', '7a3a3c', 'a86a64', 'd8a098'), 4, tex=1.6, texs=(4, 8), seed=130 + q, rim=.35 if not c else .1)
        [s.paint(s.disc(px, py, q * .34), '0a0308' if not c else '6a3034', .8) for px, py, _ in pts[1:3]]
    s.solid(s.ell(306, 50, 62, 24, -4), b, 14, tex=3, texs=(7, 6), seed=140); [s.paint(s.curve([(272 + i * 15, 32, .6), (268 + i * 15, 50, 1), (274 + i * 15, 70, .5)], 2.4), '8a3a38', .7) for i in range(6)]
    s.solid(s.curve([(256, 44, 1.2), (232, 40, 1.0), (214, 52, .8)], 30), b, 8, tex=2, texs=(5, 5), seed=141); s.solid(s.ell(212, 52, 21, 15, 18), b, 7, tex=2, texs=(5, 5), seed=142)
    for x, y, q in ((203, 48, 4.2), (214, 44, 3.2), (224, 47, 2.6), (207, 58, 2.4)): s.paint(s.disc(x, y, q + 1.4), '0a0308'); s.paint(s.disc(x, y, q), 'ff5038', 1, 1.0); s.paint(s.disc(x - .8, y - .8, q * .4), 'ffe8c0', 1, 1)
    [s.solid(s.curve([(x, y, 1), (x + a * .5, y - 14, .7), (x + a, y - 30, .3)], 6), b, 2, rim=.3) for x, y, a in ((218, 40, -16), (230, 38, 6), (206, 42, -28))]
    s.solid(s.curve([(238, 60, 1.2), (196, 92, 1.0), (150, 78, .9), (118, 118, .7)], 19), b, 6, tex=2, texs=(5, 7), seed=143, rim=.6)                                                       # 벽 밖으로 내민 손
    for a, l in ((-34, 14), (-26, 26), (-10, 34), (8, 32), (20, 20)): s.solid(s.curve([(118, 116, 1), (118 + a * .6, 116 + l * .5, .9), (118 + a, 116 + l, .35)], 7), b, 2, rim=.55)
    s.fog('b83c38', 60, 150, .45, 110, 18, seed=126, floor=.1); s.fog('f0d0c4', 118, 156, .35, 120, 8, seed=127, floor=.1)
    for x, k, d in ((468, 1.0, -1), (520, .7, -1), (66, .8, 1)):                                                                                     # 안개 짐승
        s.solid(s.ell(x, 140 - 9 * k, 26 * k, 9 * k), b, 5, tex=2.4, texs=(4, 4), seed=int(x), rim=.45); s.solid(s.ell(x + d * 26 * k, 134 - 9 * k, 10 * k, 8 * k), b, 3, rim=.45); [s.solid(s.curve([(x + a * k, 134, 1), (x + a * k * 1.2, 150, .5)], 5 * k), b, 2, rim=.3) for a in (-20, -9, 8, 20)]; s.paint(s.disc(x + d * 30 * k, 122 + 2 / k, 1.6), 'ffb060', 1, 1)
    gd = ramp('1c100e', '3a2620', '6a4a34', 'a87c50', 'e0b478'); s.solid(s.Y > 148 + 3 * np.sin(s.X / 40), gd, 5, tex=3, texs=(14, 3), seed=128, base=.46); s.paint((s.Y > 150) & (s.noise(16, 2, 2, seed=129) > .68), '1c100e', .5)
    for x in (30, 548):                                                                                                                              # 정화등: 검은 모래가 눈처럼 쌓인다
        st = ramp('241a16', '4a3a30', '8a7058', 'd0b088'); [s.solid(s.line([(x + a, 176), (x + a * .25, 84)], 4), st, 1) for a in (-26, 0, 26)]; s.solid(s.line([(x - 17, 142), (x + 17, 142)], 3), st, 1); s.solid(s.rect(x - 21, 76, x + 21, 84), st, 2); gl = s.poly([(x - 15, 77), (x - 19, 40), (x + 19, 40), (x + 15, 77)]); s.paint(gl, 'ffcf80', 1, .9); s.paint(s.ell(x, 62, 7, 13), 'fff8e0', 1, 1); [s.paint(s.line([(x + a * .8, 77), (x + a, 40)], 2), '3a2a20') for a in (-18, -6, 6, 18)]; s.halo(x, 62, 150, 'ffb060', .42)
        s.solid(s.poly([(x - 30, 48), (x - 20, 30), (x - 6, 20), (x + 8, 17), (x + 24, 32), (x + 31, 46), (x + 20, 54), (x + 12, 48), (x + 2, 62), (x - 8, 52), (x - 18, 58)]), ramp('060408', '120c14', '241a26', '4a3a4a'), 5, tex=2.4, texs=(4, 3), seed=int(x)); [s.paint(s.rect(x + a, q, x + a + 1.4, q + 2.6), '0a060c') for a, q in zip(r.uniform(-26, 26, 34), r.uniform(56, 150, 34))]
        s.solid(s.ell(x, 176, 32, 7), ramp('060408', '120c14', '2c2030'), 3, tex=2, texs=(5, 2), seed=9)
    s.motes(150, (0, 0, KW, 170), ('060308', '180a10', '3a1418'), 11, (1, 2), 0); s.motes(30, (170, 60, 430, 150), ('ffffff', 'ffd8c8'), 12, (1, 1), .3)
    sh = ramp('5a3a10', 'a87418', 'e8b43c', 'fff0a0'); person(s, 462, 174, 74, ramp('8a6a3a', 'c8a468', 'f4e4c0'), hair='a83c38'); s.solid(s.ell(440, 152, 15, 22), sh, 6); s.solid(s.ell(440, 152, 9, 14), ramp('8a8a80', 'd8d4c0', 'ffffff'), 4)     # 방패를 땅에 꽂은 사람
    taeha(s, 296, 172, 74, pose='ready'); hanryeong(s, 366, 170, 78, pose='hand', wind=1.5); return s


def _nile(sun):
    s = Key(151 if sun else 152, sun=(.1, -.9), rimdir=(1, -1), rimcol='ffe8b0' if sun else 'c8f0ec', rimk=.6 if sun else .4); r = rnd(151); sx = 388
    s.sky([(0, '1c4456'), (44, '5a8684'), (78, 'd0a878'), (104, 'ffd890')] if sun else [(0, '061a28'), (50, '103a4a'), (84, '3a6a6c'), (104, '8a9a88')]); s.stars(60 if sun else 170, 60, 3)
    s.clouds(*(('4a6a6c', 'ffc48c') if sun else ('0c2836', '4a7a7c')), 4, 84, 150, 12, .50, 21, .85); (s.halo(sx, 98, 230, 'ffb050', .55, sq=1.3), s.paint(s.disc(sx, 98, 15), 'fff4c8', 1, 1.0)) if sun else s.halo(sx, 104, 200, 'd8c890', .22, sq=2)
    hz = 'e8b880' if sun else '4a7472'; x = -4
    while x < KW:                                                                                                                                    # 강 건너의 낮은 집들
        w, h = r.uniform(12, 30), r.uniform(6, 20); c = _mix('7a6450' if sun else '16343c', hz, r.uniform(.25, .5)); s.paint(s.rect(x, 106 - h, x + w, 108), c); s.paint(s.rect(x, 106 - h, x + w, 107 - h), _mix(c, 'ffe0a8', .4)); (s.paint(s.ell(x + w * .5, 106 - h, w * .3, w * .3) & (s.Y < 107 - h), _mix(c, 'ffffff', .12)) if r.random() < .16 else None); (s.paint(s.rect(x + 3, 106 - h - 6, x + 8, 106 - h), c) if r.random() < .4 else None)
        [s.paint(s.rect(a, b, a + 1.6, b + 2.4), 'ffc070', 1, .7) for a, b in zip(r.uniform(x + 2, x + w - 3, 2), r.uniform(108 - h, 103, 2)) if r.random() < (.25 if sun else .5)]; x += w
    tx = 330; tw = s.poly([(tx - 15, 108), (tx - 10, -6), (tx + 10, -6), (tx + 15, 108)]); s.tones(tw, .62 - .024 * (tx - s.X) * (-1 if sun else 1) + .05 * s.noise(4, 26, 2, seed=31), ramp('8a6a48', 'b8926a', 'e0c090', 'fce8bc', 'fffaf0') if sun else ramp('2a4a50', '4a6a68', '8a9a84', 'c8c4a0', 'f0e4c0')); [s.paint(tw & (np.abs(s.Y - y) < 1.5), '5ab8b0', .9, .1) for y in (12, 34, 56, 78, 98)]; [s.paint(tw & (np.abs(s.X - tx - a * (1 + s.Y / 220)) < .6), '7a5c3c' if sun else '2a4448', .45) for a in (-6, -2, 2, 6)]; s.halo(tx, 50, 70, 'ffe8b8', .2); s.paint(s.ell(tx, 108, 34, 4), 'f4e0b4' if sun else '8a9a84')
    s.water(108, '143c48' if sun else '06202c', '5a9a92' if sun else '1c4a54', 'ffe8b0' if sun else '9ad0c8', mirror=.62, wob=8, clear=1)
    if sun:
        for i in range(34): y = 109 + i * 2; w = 5 + i * 2.0 + 6 * np.sin(i * 1.9); s.paint(s.rect(sx - w, y, sx + w, y + 1.2), 'fff0b8', .9 - i * .02, .35)
    # 바람 없이 떠 있는 돛배
    bx, by = 150, 130; hull = ramp('2a1810', '5a3822', '8e5c38', 'd09a64'); s.solid(s.poly([(bx - 46, by - 9), (bx + 50, by - 12), (bx + 34, by + 1), (bx - 32, by + 1)]), hull, 4); s.paint(s.poly([(bx - 46, by - 9), (bx + 50, by - 12), (bx + 48, by - 9), (bx - 44, by - 6)]), 'f0dcb0'); s.solid(s.line([(bx, by - 10), (bx - 1, by - 74)], 3), hull, 1); sl = s.poly([(bx - 38, by - 20), (bx + 24, by - 122), (bx + 29, by - 18)]); s.tones(sl, .42 + .008 * (s.X - bx) + .22 * np.sin((s.X - bx) / 13 + s.Y / 24) * .5 + .15, ramp('8a7a64', 'c0a884', 'ead8b0', 'fff6dc') if sun else ramp('2a4448', '5a7472', '94a89c', 'd0dcc8')); s.solid(s.line([(bx - 41, by - 15), (bx + 25, by - 125)], 3), hull, 1)
    for i in range(12): w = 34 - i * 2.4; s.paint(s.rect(bx - w + 6 * np.sin(i * 2.1), by + 3 + i * 2, bx + w + 6 * np.sin(i * 2.1), by + 4 + i * 2), 'f0dcb0' if sun else '6a8a86', .42 - i * .03)
    sd = ramp('2a1e18', '5a4430', '8e6e48', 'c89c64', 'f4d090') if sun else ramp('0c1418', '22302e', '3e4c42', '6a725c', 'a8a888'); bk = s.poly([(0, 150), (120, 152), (300, 160), (470, 157), (KW, 150), (KW, KH), (0, KH)]); s.solid(bk, sd, 7, tex=2.6, texs=(16, 3), seed=32, base=.5); s.paint(s.line([(0, 149), (120, 151), (300, 159), (470, 156), (KW, 149)], 1), 'ffffff', .7)
    for x0, x1, n in ((-6, 70, 46), (512, 582, 44)):                                                                                                  # 갈대
        for x in r.uniform(x0, x1, n): h, l = r.uniform(30, 84), r.uniform(-12, 12); y = r.uniform(158, 180); c = _mix('24483c' if sun else '0c2a2c', 'c8b878' if sun else '4a7a70', r.uniform(0, .5)); s.paint(s.curve([(x, y, 1), (x + l * .3, y - h * .6, .8), (x + l, y - h, .4)], 2.2), c); (s.solid(s.line([(x + l, y - h), (x + l * 1.1, y - h - 9)], 3), ramp('4a3018', '8a6030', 'd8a860'), 1, line=.2) if r.random() < .3 else None)
    # 물에 발을 담그고 앉은 세 사람의 뒷모습
    gold = ramp('8a6428', 'c89a48', 'f0cc70', 'fff0b0'); wh = ramp('8a8a88', 'c8c4b8', 'f0ece0', 'ffffff'); mx, my = 292, 176
    s.solid(s.poly([(mx - 24, my), (mx - 19, my - 26), (mx - 11, my - 40), (mx + 11, my - 40), (mx + 19, my - 26), (mx + 25, my)]), wh, 7, tex=1.6, texs=(5, 12), seed=33); s.solid(s.poly([(mx - 13, my - 39), (mx - 3, my - 41), (mx + 21, my - 10), (mx + 12, my - 5)]), ramp('8a6a40', 'c8a068', 'ecd0a0'), 3)
    hr = s.poly([(mx - 11, my - 58), (mx + 11, my - 58), (mx + 15, my - 34), (mx + 13, my - 10), (mx + 4, my - 5), (mx - 5, my - 8), (mx - 13, my - 6), (mx - 15, my - 32)]); s.solid(hr, gold, 5, tex=2.2, texs=(3, 14), seed=34, base=.56); f = np.clip((s.Y - (my - 26)) / 18, 0, 1); s.paint(hr, '6ac0e0', f * .85); s.solid(s.ell(mx, my - 57, 12, 13), gold, 5, tex=1.6, texs=(3, 6), seed=35, base=.6); s.paint(s.poly([(mx - 12, my - 63), (mx + 12, my - 63), (mx + 12, my - 60), (mx - 12, my - 60)]), 'ffffff', .95)
    for px, body, hair, kk in ((226, NAVY, GREEN, 1.12), (358, COAT, WHITE, 1.16)):
        q = lambda *p: s.poly([(px + a * kk, my - b * kk) for a, b in p]); s.solid(q((-24, 0), (-21, 24), (-15, 40), (15, 40), (21, 24), (24, 0)), body, 8, tex=1.2, seed=36); s.solid(q((-24, 4), (-30, 18), (-21, 34), (-14, 30)) | q((24, 4), (30, 18), (21, 34), (14, 30)), body, 3); body is NAVY and s.paint(q((-17, 29), (17, 29), (17, 32), (-17, 32)), 'dce6f4', .85); s.solid(q((-5, 38), (5, 38), (5, 46), (-5, 46)), SKIN if body is NAVY else body, 2, rim=0)
        s.solid(s.ell(px, my - 54 * kk, 11 * kk, 12 * kk) | q((-10, 50), (-8, 41), (-3, 46), (0, 40), (4, 46), (8, 41), (10, 50)), hair, 4, tex=1.8, texs=(3, 6), seed=37, base=.58)
    [(s.solid(s.ell(x, 172, 8, 3.4, 6), ramp('4a2e1c', '8a5a38', 'c89a64'), 2), s.paint(s.ell(x + 2, 171, 4, 1.6, 6), '1c120e')) for x in (424, 440)]; s.solid(s.line([(196, 178), (168, 172)], 4), ramp('12141e', '262a3a', '4a5068'), 1); s.paint(s.line([(168, 172), (156, 169.4)], 4), 'b8865a')
    [s.paint(s.line([(x - 6, y - 2), (x, y), (x + 6, y - 2)], 1), '1c343c', .9) for x, y in ((446, 34), (462, 42), (476, 32), (90, 26), (430, 48))]; s.motes(36, (0, 100, KW, 176), ('fff0c0', 'ffffff') if sun else ('b8f0e8', 'ffffff'), 13, (1, 1), .5); return s


@key
def cai_nile():
    """해 뜨기 전의 나일: 남색 하늘 아래 물에 발을 담그고 앉은 세 사람의 뒷모습"""
    return _nile(False)


@key
def cai_nile_dawn():
    """해 뜨는 나일: 탑 옆으로 오르는 해, 물에 발을 담그고 앉은 세 사람의 뒷모습"""
    return _nile(True)


# ================================================================ 13챕터
G_ = {'man': ('.11..', '.11..', '1111.', '.11.1', '.11..', '1..1.'), 'bird': ('.1...', '111..', '.111.', '.1111', '..1..', '.11..'), 'eye': ('.....', '.111.', '11.11', '.111.', '.1...', '..1..'), 'sun': ('.....', '.111.', '1.1.1', '11111', '.111.', '.....'), 'wheat': ('1.1.1', '.111.', '1.1.1', '.111.', '..1..', '..1..'),
      'wave': ('.....', '1.1.1', '.1.1.', '.....', '1.1.1', '.1.1.'), 'ankh': ('.11..', '1..1.', '.11..', '1111.', '.11..', '.11..'), 'jar': ('.11..', '.11..', '1111.', '1111.', '.11..', '.11..'), 'fire': ('..1..', '.11..', '.111.', '11.11', '1.1.1', '.111.')}
def _gl(s, n, x, y, k, col, a=.8, glow=0): [s.paint(s.rect(x + i * k, y + j * k, x + (i + 1) * k, y + (j + 1) * k), col, a, glow) for j, row in enumerate(G_[n]) for i, c in enumerate(row) if c == '1']
STG = ramp('5a3c1e', '94692f', 'c89a50', 'ecc880', 'fff0c0'); STR = ramp('1c080e', '3e1418', '6a262a', '9a4442', 'd88068')
def _twoworlds(seed, cx=288, lean=.45, y0=118):
    """왼쪽은 금빛 낮, 오른쪽은 검붉은 밤. 갈라지는 선은 비스듬하다"""
    s = Key(seed, sun=(-.6, -.7), rimdir=(-1, -1), rimcol='fff0c8', rimk=.45); L = s.X < cx + (s.Y - y0) * lean; Lf = s.blur(L.astype(float), 1, 1)
    s.sky([(0, '3c7a96'), (50, '9ab49c'), (100, 'f0d088'), (140, 'fce8b0')]); s.clouds('8aa898', 'fff4d0', 4, 96, 120, 14, .52, seed + 1, .8); a = s.rgb.copy(); s.sky([(0, '120a1e'), (50, '3c1026'), (100, '8a2a2c'), (140, 'c8583c')]); s.stars(160, 80, seed + 2); s.clouds('1e0a1a', '9a3a38', 4, 100, 120, 14, .50, seed + 3, .85); s.rgb = a * Lf[..., None] + s.rgb * (1 - Lf[..., None]); s.emis[:] = 0; r = rnd(seed + 4)
    for x, w, q in ((34, 30, 1.0), (104, 25, .9), (166, 20, .8), (412, 20, .8), (474, 25, .9), (546, 30, 1.0)):                                                      # 기둥
        rp = STG if x < cx else STR; b = y0 + 8 * q; m = s.poly([(x - w * .5, b), (x - w * .40, -4), (x + w * .40, -4), (x + w * .5, b)]); s.solid(m, rp, 7, tex=1.6, texs=(6, 8), seed=x, base=.5); s.solid(s.rect(x - w * .7, b - 5, x + w * .7, b + 4), rp, 2); s.solid(s.rect(x - w * .62, 6, x + w * .62, 13), rp, 2); nm = list(G_)
        for j in range(int((b - 30) / 15)): _gl(s, nm[int(r.integers(len(nm)))], x - w * .20, 20 + j * 15, w * .08, '6a4424' if x < cx else '1a070c', .75); s.paint(s.rect(x - w * .42, 17 + j * 15, x + w * .42, 18 + j * 15), '6a4424' if x < cx else '1a070c', .5)
    gd = s.Y > y0 + 3 * np.sin(s.X / 44); w_ = .5 + .5 * np.sin((s.Y - y0) * .62 + np.sin(s.X / 34) * 2.2 + s.noise(60, 6, 2, seed=seed + 5) * 3); v = .34 + .4 * w_ + .10 * s.noise(9, 3, 2, seed=seed + 6); s.tones(gd & L, v, ramp('8a5c24', 'c08c38', 'e8b85c', 'fce09a')); s.tones(gd & ~L, v, ramp('2a0a12', '561a22', '8a2e32', 'c05048')); d = np.abs(s.X - (cx + (s.Y - y0) * lean)); s.paint(gd & (d < 1.6), 'fff4d8', 1, .7); s.add(np.clip(1 - d / 18, 0, 1) ** 2 * gd, 'ffd8a0', .35); return s, L
def _sundisc(s, x, y, r, face=True):
    for i in range(16): a = i / 16 * 6.2832; q = 1.42 if i % 2 == 0 else 1.26; s.solid(s.poly([(x + r * .98 * np.cos(a - .15), y + r * .98 * np.sin(a - .15)), (x + r * q * np.cos(a), y + r * q * np.sin(a)), (x + r * .98 * np.cos(a + .15), y + r * .98 * np.sin(a + .15))]), STG, 4, base=.55)
    s.solid(s.disc(x, y, r), STG, 9, tex=1.6, texs=(6, 6), seed=5, base=.5); s.paint(np.abs(np.hypot(s.X - x, s.Y - y) - r * .90) < 1.0, '7a5024'); face and s.solid(s.disc(x, y, r * .80), ramp('94692f', 'c89a50', 'ecc880', 'fff0c0'), 6, tex=1.4, texs=(5, 5), seed=6, base=.62)
def _hglass(s, x, y, w, h, c0, c1, up=True, k=1.0):
    """모래시계 (y는 가운데)"""
    X, Y = s.X - x, s.Y - y; hw, hh = w / 2, h / 2; q = np.abs(Y) / hh; g = (np.abs(X) < hw * np.clip(q, .07, 1) ** .72 * .88) & (q < .90); s.paint(g, 'e8f4f0', .34, .1); m = g & (((Y < 0) & (q < .72)) | ((Y > 0) & (q > .46)) | (np.abs(X) < w * .03)); s.tones(m, .5 - X / w * .8 + .3 * s.noise(3, 3, 2, seed=9), ramp(c0, _mx(c0, c1, .5), c1, 'fff0e0'), glow=.55 * k); s.paint(g & (X < -hw * np.clip(q, .07, 1) ** .72 * .62) & (q > .2), 'ffffff', .75, .2)
    fr = ramp('5a3a18', 'a87830', 'e8bc5c', 'fff2b8'); [s.solid(s.rect(x - hw * 1.12, y + d * hh - 4, x + hw * 1.12, y + d * hh + 4), fr, 3, base=.55) for d in (-1, 1)]; [s.solid(s.rect(x + d * hw * 1.0 - 1.6, y - hh, x + d * hw * 1.0 + 1.6, y + hh), fr, 1, base=.55) for d in (-1, 1)]
def _mx(a, b, t): return _mix(a, b, t)
def _erines(s, x, y, h, flip=False):
    person(s, x, y, h, ramp('8a8a92', 'c8c6cc', 'f0eef0', 'ffffff'), hair='e8e8f0', long=True, flip=flip)
def _mesha_back(s, x, y, k, arm=None):
    gold = ramp('8a6428', 'c89a48', 'f0cc70', 'fff0b0'); wh = ramp('8a8a88', 'c8c4b8', 'f0ece0', 'ffffff'); s.solid(s.poly([(x - 9 * k, y), (x - 7 * k, y - 26 * k), (x + 7 * k, y - 26 * k), (x + 10 * k, y)]), wh, 4, tex=1, texs=(4, 9), seed=33); hr = s.poly([(x - 5 * k, y - 36 * k), (x + 5 * k, y - 36 * k), (x + 8 * k, y - 12 * k), (x - 8 * k, y - 12 * k)]); s.solid(hr, gold, 3, tex=1.4, texs=(3, 10), seed=34, base=.56); s.paint(hr, '6ac0e0', np.clip((s.Y - (y - 21 * k)) / (9 * k), 0, 1) * .85); s.solid(s.ell(x, y - 35 * k, 6 * k, 6.4 * k), gold, 3, base=.6); s.paint(s.rect(x - 6 * k, y - 38 * k, x + 6 * k, y - 36.4 * k), 'ffffff', .95)

@key
def hg_priest():
    """거꾸로 선 사제: 천장에서 내려온 하얀 몸, 얼굴 대신 들어 있는 모래시계, 두 손에서 흘러 도는 두 빛깔의 모래, 그 밑의 두 사람"""
    s, L = _twoworlds(131, 288, .45, 126); cx = 288; s.halo(cx, 96, 190, 'ffe0b0', .35); fl = ramp('4a3018', '8a6230', 'c89a50', 'f0d08c'); s.solid(s.rect(cx - 150, -4, cx + 150, 9), fl, 3); s.solid(s.rect(cx, -4, cx + 150, 9), STR, 3); s.paint(s.rect(cx - 150, 8, cx + 150, 10), '1a0c08', .6)
    for d, rp, col in ((-1, ramp('b07820', 'e8b040', 'ffe080', 'fff8d0'), 'ffc850'), (1, ramp('5a0c18', 'a81c2c', 'e8404a', 'ffa090'), 'ff4450')):                       # 두 손에서 시작해 두 사람 뒤로 도는 모래의 강
        P = [(cx + d * 104, 70, .35), (cx + d * 150, 92 if d < 0 else 48, .8), (cx + d * 210, 128 if d < 0 else 24, 1.2), (cx + d * 262, 104 if d < 0 else 60, 1.4), (cx + d * 236, 52 if d < 0 else 104, 1.2), (cx + d * 180, 22 if d < 0 else 124, .8), (cx + d * 128, 34 if d < 0 else 112, .3)]
        m = s.curve(P, 17); n = s.noise(7, 4, 3, seed=132 + d); s.tones(m & (n > .36), .2 + n * .8, rp, a=.95, glow=.38); s.add(s.blur(m.astype(float), 9), col, .30); r = rnd(133 + d); [s.paint(s.rect(x, y, x + 1.4, y + 1.4), rp[-2], 1, .8) for x, y in zip(r.uniform(min(cx, cx + d * 280), max(cx, cx + d * 280), 110), r.uniform(8, 134, 110))]
    wh = ramp('6a6070', 'a8a0a4', 'dcd6cc', 'fbf6ea', 'ffffff'); sk = ramp('5a3c28', '94683e', 'c89a68', 'e8c898')
    [s.solid(s.poly([(cx + d * 6, 24), (cx + d * 17, 24), (cx + d * 16, 5), (cx + d * 24, 2), (cx + d * 5, 2)]), sk, 3) for d in (-1, 1)]                                # 천장을 디딘 발
    rb = s.poly([(cx - 19, 18), (cx + 19, 18), (cx + 34, 42), (cx + 44, 74), (cx + 66, 112), (cx + 46, 104), (cx + 38, 122), (cx + 24, 104), (cx + 14, 118), (cx, 104), (cx - 14, 119), (cx - 24, 104), (cx - 38, 123), (cx - 46, 104), (cx - 67, 113), (cx - 44, 74), (cx - 34, 42)]); s.solid(rb, wh, 14, tex=3, texs=(7, 34), seed=134, base=.5)
    [s.paint(s.curve([(cx + a * .4, 22, .5), (cx + a * .8, 60, 1), (cx + a * 1.3, 100, .4)], 2.6), '8a8088', .55) for a in (-36, -22, -8, 9, 23, 37)]; gb = ramp('6a4414', 'b07c28', 'ecbc50', 'fff0a8'); s.solid(s.poly([(cx - 24, 24), (cx + 24, 24), (cx + 26, 31), (cx - 26, 31)]), gb, 2); s.solid(s.poly([(cx - 41, 66), (cx + 41, 66), (cx + 45, 78), (cx - 45, 78)]), gb, 3); [s.solid(s.disc(cx + a, 72, 3.4), ramp('0e4a50', '2a9a94', '8ae0d0'), 2) for a in (-32, -16, 0, 16, 32)]
    for d in (-1, 1):                                                                                                                                                  # 벌린 두 팔
        s.solid(s.curve([(cx + d * 34, 76, 1.5), (cx + d * 62, 64, 1.2), (cx + d * 92, 66, .9)], 17), wh, 6, tex=1.6, texs=(5, 9), seed=135 + d, base=.52); s.solid(s.poly([(cx + d * 58, 62), (cx + d * 72, 60), (cx + d * 86, 94), (cx + d * 64, 84)]), wh, 5, tex=1.4, seed=137); s.solid(s.curve([(cx + d * 78, 65, 1), (cx + d * 82, 65, 1)], 17), gb, 2); s.solid(s.ell(cx + d * 101, 68, 8, 6), sk, 3); [s.solid(s.curve([(cx + d * 104, 68, 1), (cx + d * (113 + i % 2 * 2), 60 + i * 5, .6)], 3.6), sk, 1) for i in range(4)]
    s.paint(s.line([(cx + 4, 40), (cx - 2, 52), (cx + 6, 62), (cx + 1, 84), (cx + 9, 98)], 3), '3a1410'); s.paint(s.line([(cx + 4, 40), (cx - 2, 52), (cx + 6, 62), (cx + 1, 84), (cx + 9, 98)], 1), 'ffb060', 1, .9)       # 가슴의 금
    s.solid(s.ell(cx, 100, 25, 9), wh, 5, base=.45); s.solid(s.ell(cx, 99, 17, 5.4), ramp('2a1418', '4a2024', '6a3034'), 2); s.halo(cx, 128, 70, 'ff8a70', .55); _hglass(s, cx, 128, 40, 50, 'a01828', 'ff5a5a', True)
    _sundisc(s, cx, 196, 34, False); s.add(np.clip(1 - np.hypot((s.X - cx) / 120, (s.Y - 170) / 34), 0, 1) ** 2, 'ffe8a0', .7)
    sh = ramp('5a3a10', 'a87418', 'e8b43c', 'fff0a0'); person(s, 92, 172, 66, ramp('8a6a3a', 'c8a468', 'f4e4c0'), hair='a83c38'); s.solid(s.ell(112, 150, 13, 19), sh, 5); s.solid(s.ell(112, 150, 8, 12), ramp('8a8a80', 'd8d4c0', 'ffffff'), 3); person(s, 60, 168, 56, ramp('3a3c46', '5e626e', '8a8e9a'), hair='9c9aa2')
    _erines(s, 508, 168, 58); s.solid(s.ell(515, 112, 26, 14) & (s.Y < 113), ramp('8a8088', 'c8c0c4', 'f0ecea', 'ffffff'), 5, base=.6); s.paint(s.rect(514.4, 112, 515.6, 146), 'c8b8a8'); _mesha_back(s, 548, 168, 1.35)
    taeha(s, 196, 176, 84, pose='ready'); hanryeong(s, 384, 175, 88, flip=True, pose='hand', wind=1.6); s.motes(60, (0, 0, 280, 176), ('fff0c0', 'ffd070'), 138, (1, 2), .8); s.motes(60, (300, 0, KW, 176), ('ff8a80', 'ffb0a0'), 139, (1, 2), .8); return s

@key
def hg_altar():
    """내려앉은 돌 해: 달아오르는 글씨의 고리, 가운데에는 갈라진 땅과 그것을 붙든 못 하나. 양쪽에서 저마다 반쪽을 읽는 두 사람"""
    s, L = _twoworlds(141, 288, .45, 132); x, y, r = 288, 74, 64; s.halo(x, y, 230, 'ffd890', .45); s.solid(s.poly([(x - 150, 182), (x - 118, 146), (x + 118, 146), (x + 150, 182)]), STG, 6, tex=2, texs=(12, 4), seed=142); s.solid(s.poly([(x + 14, 146), (x + 118, 146), (x + 150, 182), (x + 30, 182)]), STR, 6, tex=2, texs=(12, 4), seed=143); s.solid(s.rect(x - 128, 139, x + 128, 148), STG, 3); s.solid(s.rect(x + 8, 139, x + 128, 148), STR, 3); _sundisc(s, x, y, r); nm = list(G_); rr = rnd(144)
    for q, n, k in ((.70, 22, 1.5), (.54, 16, 1.3)):                                                                                                                  # 달아오르는 글씨 두 고리
        for i in range(n): a = i / n * 6.2832 + q; px, py = x + r * q * np.cos(a), y + r * q * np.sin(a); f = .35 + .65 * (i / n if q > .6 else 1 - i / n); _gl(s, nm[int(rr.integers(len(nm)))], px - 2.5 * k, py - 3 * k, k, _mx('8a4a20', 'ff7a30', f), 1, .75 * f)
    s.solid(s.disc(x, y, 27), ramp('5a3a1c', '94692f', 'c89a50'), 2); pit = s.disc(x, y, 24); s.paint(pit, '1c0a0c'); s.tones(pit & (s.Y > y - 2), .3 + .6 * s.noise(4, 3, 2, seed=145), ramp('5a2a20', '94482c', 'd88a4c')); ck = s.poly([(x - 12, y - 3), (x + 13, y - 3), (x + 6, y + 6), (x + 8, y + 14), (x + 1, y + 25), (x - 3, y + 15), (x - 8, y + 8)]) & pit; s.paint(ck, '0a0406'); s.paint(ck & ~np.roll(ck, 1, 1), 'c83a3a', .9, .5); s.paint(ck & ~np.roll(ck, -1, 1), 'c83a3a', .9, .5)
    s.halo(x, y, 34, 'fff0c0', .7); s.paint(s.poly([(x - 4, y - 15), (x + 4, y - 15), (x + 2.6, y + 10), (x, y + 18), (x - 2.6, y + 10)]), 'fff4d0', 1, .9); s.paint(s.rect(x - 9, y - 20, x + 9, y - 14), 'fffbe8', 1, 1.0); s.paint(s.rect(x - .8, y - 19, x + .9, y - 15), '8a2018'); s.paint(s.rect(x - 1.8, y - 18.4, x - .6, y - 17.4), '8a2018')
    for d, c in ((-1, 'ffe0a0'), (1, 'ff9a80')): s.shaft([(x + d * 40, 60), (x + d * 52, 96), (x + d * 168, 176), (x + d * 110, 178)], c, .24, 8)
    wh = ramp('6a6070', 'b8b0ac', 'ece6d8', 'ffffff'); s.solid(s.poly([(432, 168), (446, 160), (478, 158), (500, 165), (488, 173), (450, 174)]), wh, 5, tex=2, texs=(9, 3), seed=146); s.paint(s.line([(444, 165), (486, 163)], 2), 'd8a840'); _hglass(s, 470, 152, 13, 18, 'a87820', 'f0c860', False, .5)                                       # 개어 놓은 것처럼 접힌 하얀 옷
    person(s, 342, 178, 60, ramp('3a3c46', '5e626e', '8a8e9a'), hair='9c9aa2', flip=True, arm=(24, 78)); s.solid(s.poly([(302, 124), (330, 120), (333, 132), (304, 137)]), ramp('c8b890', 'f0e6c8', 'ffffff'), 2, base=.7); s.paint(s.poly([(304, 133), (333, 128), (333, 131), (304, 136)]), '26262e')                                                      # 먹지를 대는 사람
    sh = ramp('8a6a3a', 'c8a468', 'f4e4c0'); person(s, 70, 172, 70, sh, hair='a83c38'); _mesha_back(s, 38, 172, 1.5); _erines(s, 540, 172, 62)
    taeha(s, 172, 180, 92, pose='low'); hanryeong(s, 408, 180, 96, flip=True, pose='pocket', wind=.6); s.motes(90, (100, 0, 480, 150), ('fff0c0', 'ffb070'), 147, (1, 2), .9); return s

@key
def hg_corridor():
    """깨끗한 손목: 등 뒤에서 본 사람과 들어 올린 왼팔, 거기서 한 올씩 풀려 벽의 모래로 올라가는 검은 줄"""
    s = Key(151, sun=(.2, -.8), rimdir=(1, -1), rimcol='ffd8c0', rimk=.6); s.rgb[:] = hexc('1a070b'); vx, vy = 318, 70; q = np.clip(np.abs(s.X - vx) / 300, 0, 1); n = s.noise(26, 8, 4, seed=152); wv = .5 + .5 * np.sin(s.Y * .55 + np.abs(s.X - vx) * .05 + n * 7); m = (q > .10) & (np.abs(s.Y - vy) < 22 + q * 150); s.tones(m, (.12 + .55 * wv * n + .22 * q), ramp('16060a', '340e14', '5c1a22', '8e2a32', 'c84a4c')); s.paint(m & (wv > .9) & (n > .5), 'e85a58', .7, .3); s.paint((q <= .10) & (np.abs(s.Y - vy) < 60), '0c0407'); s.halo(vx, vy, 60, 'ff9070', .30)
    fl = s.poly([(290, 96), (346, 96), (470, 182), (166, 182)]); s.tones(fl, .25 + .5 * s.noise(18, 3, 2, seed=153), ramp('2a1014', '4a2024', '703638')); [s.paint(fl & (np.abs(s.Y - a) < .8), '1c090c', .8) for a in (102, 111, 124, 142, 166)]; r = rnd(154); [s.paint(s.rect(x, y, x + 1.4, y + h), 'ff8a78', .8 * a, .5) for x, y, h, a in zip(r.uniform(0, KW, 170), r.uniform(0, KH, 170), r.uniform(2, 9, 170), r.uniform(.3, 1, 170)) if abs(x - vx) > 40]
    s.halo(330, 62, 150, 'ffd0b8', .75); s.halo(330, 58, 70, 'fff0e4', .55)
    sk = ramp('8a5a44', 'c89274', 'ecc0a0', 'fcdfc8', 'fff4e8'); wh = ramp('6a6470', 'aca6a4', 'dcd6ca', 'f8f4ea', 'ffffff'); gold = ramp('7a5420', 'b8883c', 'e8c060', 'fae090', 'fffad0')
    s.solid(s.curve([(238, 190, 1.35), (262, 150, 1.25), (292, 122, 1.0), (300, 116, .9)], 46), wh, 14, tex=3, texs=(8, 14), seed=155, base=.5); [s.paint(s.curve([(256 + i * 9, 150 - i * 8, .4), (272 + i * 9, 150 - i * 9, 1), (284 + i * 9, 158 - i * 10, .3)], 2.6), '8a8488', .7) for i in range(4)]           # 걷어 내린 소매
    s.solid(s.curve([(296, 118, 1.18), (312, 92, 1.0), (326, 66, .80), (331, 54, .84)], 23), sk, 8, base=.58); s.solid(s.curve([(330, 56, .9), (334, 44, 1.15), (337, 34, 1.05)], 24), sk, 7, base=.6)                                                                         # 팔뚝과 손바닥
    for pts, w in (([(327, 32, 1), (322, 18, .95), (320, 6, .7)], 6.4), ([(334, 28, 1), (333, 12, .95), (333, -1, .7)], 6.6), ([(341, 29, 1), (344, 14, .95), (346, 2, .7)], 6.4), ([(347, 34, 1), (353, 22, .9), (357, 12, .65)], 5.6), ([(325, 44, 1.1), (314, 38, 1), (306, 28, .75)], 7)): s.solid(s.curve(pts, w), sk, 3, base=.6, rim=.4)
    [s.paint(s.curve([(329, 40, .5), (337, 44, 1), (345, 38, .5)], 1.6), 'b87c5e', .8), s.paint(s.curve([(331, 34, .5), (338, 36, 1), (346, 32, .5)], 1.4), 'b87c5e', .7)]; s.paint(s.disc(321, 74, 1.5), '5a3424')                                                                       # 작은 점 하나
    for i, (a, b, c, d) in enumerate(((304, 104, 392, 96), (311, 92, 420, 70), (318, 80, 404, 42), (324, 68, 436, 26), (329, 58, 418, 6), (308, 98, 230, 74), (315, 84, 216, 44), (322, 70, 240, 16))):                                                        # 풀려 나가는 검은 줄
        k = 1 if c > a else -1; P = [(a + 3 * k, b, .9), (a + (c - a) * .3, b - 8 + 5 * np.sin(i), 1), (a + (c - a) * .62, (b + d) / 2 + 7 * np.cos(i * 1.7), .8), (c, d, .35)]; s.paint(s.curve(P, 3.0), '0a0306', .96); x1, y1 = c, d; [s.paint(s.curve([(x1 - k * 12 * j, y1 + 5 * j, .6), (x1 - k * (12 * j - 8), y1 - 9 + 3 * j, .3)], 2), '0a0306', .9) for j in (0, 1)]
    s.solid(s.ell(236, 64, 13, 15), sk, 6, base=.52); s.solid(s.poly([(246, 62), (253, 67), (247, 70)]), sk, 1); s.paint(s.curve([(228, 58, .8), (250, 60, 1), (256, 60, .9)], 3.6), '14141c'); s.paint(s.ell(251, 63.5, 5, 5.6) & ~s.ell(251, 63.5, 3.6, 4.2), '14141c')
    hr = s.poly([(122, 28), (142, 10), (168, 2), (196, 4), (222, 18), (236, 44), (236, 84), (246, 130), (248, 184), (86, 184), (90, 130), (102, 84), (110, 50)]); s.solid(hr, gold, 16, tex=6, texs=(5, 46), seed=156, base=.5); [s.paint(s.curve([(120 + i * 17, 34 - abs(i - 3) * 3, .4), (112 + i * 19, 100, 1), (100 + i * 22, 180, .5)], 2.2), 'a8742c' if i % 2 else 'fff0b0', .5) for i in range(7)]; s.paint(hr, '6ac4e4', np.clip((s.Y - 122) / 46, 0, 1) * .82)
    s.solid(s.poly([(106, 42), (122, 22), (172, 12), (220, 22), (238, 42), (236, 52), (216, 34), (172, 25), (126, 34), (108, 54)]), wh, 4, base=.62)
    taeha(s, 512, 178, 96, flip=True, pose='low'); s.fog('3a1016', 150, 180, .35, 120, 10, seed=158, floor=.1); s.motes(40, (250, 0, 430, 130), ('fff0e0', 'ffc8a8'), 159, (1, 2), .7); return s


# ---- 14챕터: 색이 빠진 회색, 붉은 결정, 흰 안개
GR = ramp('26262a', '46464c', '6a6a70', '92929a', 'bcbcc2', 'e4e4e8'); FOGC = ramp('8e8e96', 'b4b4ba', 'd4d4d8', 'ececee', 'ffffff'); VINE = ramp('4a0814', '8c1424', 'cc2438', 'f05a66', 'ffb0b4')
def _vine(s, pts, w=9, seed=1, spk=5):
    """유리 같은 붉은 결정 넝쿨"""
    m = s.curve(pts, w); s.solid(m, VINE, 4, tex=1.6, texs=(3, 6), seed=seed, base=.5, rim=.7); s.add(s.blur(m.astype(float), 7), 'e02c44', .42); r = rnd(seed)
    for _ in range(spk): q = pts[int(r.integers(len(pts)))]; a = r.uniform(-2.7, -.4); L = w * r.uniform(1.2, 2.6); s.solid(s.poly([(q[0] - w * .4, q[1]), (q[0] + np.cos(a) * L, q[1] + np.sin(a) * L), (q[0] + w * .4, q[1] + 1)]), VINE, 2, base=.6)
def _gruin(s, x0, x1, top, base, hz, seed):
    rp = np.array([c * (1 - hz) + hexc('a8a8ae') * hz for c in GR[:5]]); n = s.noise(9, 40, 2, seed=seed); m = (s.X > x0) & (s.X < x1) & (s.Y > top + (n - .5) * 16) & (s.Y < base); s.solid(m, rp, 5, tex=2, texs=(10, 8), seed=seed, base=.46); nx = max(2, int((x1 - x0) / 13)); [s.paint(s.rect(x0 + (i + .3) * (x1 - x0) / nx, y, x0 + (i + .72) * (x1 - x0) / nx, y + 7) & m, rp[0], .85) for i in range(nx) for y in np.arange(top + 13, base - 6, 14)]
def _mouthface(s, x, y, r, seed=1, depth=True):
    """눈코 없이 입만 있는 얼굴"""
    m = s.ell(x, y, r * .82, r); s.solid(m, FOGC, max(3, int(r * .5)), tex=.8, texs=(6, 6), seed=seed, base=.60, line=.25); rr = rnd(seed); o = r * rr.uniform(.3, .46); s.solid(s.ell(x, y + r * .30, r * .40, o + r * .08), FOGC, 2, base=.4, line=0); s.paint(s.ell(x, y + r * .30, r * .32, o), '16161c'); depth and s.paint(s.ell(x, y + r * .36, r * .2, o * .66), '050507'); [s.paint(s.ell(x + d * r * .34, y - r * .28, r * .2, r * .09), 'b0b0b8', .8) for d in (-1, 1)]
def _eze_back(s, x, y, h, sh=True, stone=False):
    k = h / 100; P = lambda *p: s.poly([(x + a * k, y - b * k) for a, b in p]); cl = ramp('2e2c2e', '54524f', '7e7b78', 'a8a5a0', 'cfccc6'); br = ramp('2e1a12', '54321f', '7c5034', 'a87450'); hr = ramp('0e0a0c', '231a1c', '3c2e2e', '5c4a48')
    [s.solid(P((a, 0), (a + 9, 0), (a + 9, 28), (a, 28)), br, 3, rim=.3) for a in (-11, 2)]; s.solid(P((-15, 74), (15, 74), (22, 40), (25, 18), (14, 22), (4, 15), (-6, 21), (-16, 14), (-25, 20), (-21, 44)), cl, 7, tex=2.6, texs=(4, 13), seed=44); s.solid(P((-16, 62), (16, 62), (15, 78), (7, 85), (-7, 85), (-15, 78)), cl, 5, tex=1.4, seed=45)
    if sh: hp = ramp('4a3420', '7c5a38', 'b08c5a', 'd8b880', 'f0dcb0'); m = s.ell(x, y - 52 * k, 19 * k, 25 * k); s.solid(m, hp, 8, base=.5); s.paint(m & ((((s.X + s.Y).astype(int)) % 5 == 0) | (((s.X - s.Y).astype(int)) % 5 == 0)), '5c4228', .6); s.paint(m & ~s.ell(x, y - 52 * k, 16.4 * k, 22 * k), 'e0c48c', .7); s.paint(s.ell(x, y - 52 * k, 6 * k, 8 * k) & ~s.ell(x, y - 52 * k, 4.4 * k, 6 * k), '5c4228')
    s.solid(s.ell(x, y - 93 * k, 9.6 * k, 10.4 * k), hr, 4, tex=1.4, texs=(3, 4), seed=46); [s.solid(s.curve([(x + a * k, y - 96 * k, 1), (x + a * 1.25 * k, y - 84 * k, 1), (x + a * 1.35 * k, y - (72 + (i % 3) * 2) * k, .8)], 3.6 * k), hr, 1, tex=1, texs=(2, 3), seed=47 + i, rim=.4) for i, a in enumerate((-9, -6, -3, 0, 3, 6, 9))]
def _alone(seed, me):
    """하얀 안개 속: 옆자리에 오려 낸 것 같은 윤곽만 남고, 손끝의 쇠붙이 하나만 빛난다"""
    s = Key(seed, sun=(.2, -.8), rimdir=(1, -1) if me == 't' else (-1, -1), rimcol='ffffff', rimk=.55); s.rgb[:] = hexc('d6d6da'); n = s.noise(120, 22, 4, seed=seed); s.tones(np.ones((KH, KW), bool), .30 + n * .62 + (90 - s.Y) * .0012, FOGC); d = 1 if me == 't' else -1; cx = 288; x0, x1 = cx - d * 92, cx + d * 104
    r = rnd(seed + 1); P = sorted([(r.uniform(20, 556), r.uniform(14, 92), r.uniform(7, 19)) for _ in range(26)], key=lambda q: q[2])
    b0 = s.rgb.copy(); [_mouthface(s, x, y, q, seed + i) for i, (x, y, q) in enumerate(P) if abs(x - x0) > 46 and abs(x - x1) > 46]; s.rgb = b0 * .62 + s.rgb * .38; s.fog('f4f4f6', 90, 176, .95, 130, 14, seed=seed + 40, floor=.3)
    b, e = s.rgb.copy(), s.emis.copy(); (hanryeong(s, x1, 184, 158, flip=d < 0, pose='pocket', wind=.7) if me == 't' else taeha(s, x1, 184, 150, flip=True, pose='low')); m = np.abs(s.rgb - b).sum(-1) > .012; s.rgb, s.emis = b, e                                              # 사라진 사람의 자리
    m = s.blur(m.astype(float), 2) > .5; o = m & ~(np.roll(m, 2, 0) & np.roll(m, -2, 0) & np.roll(m, 2, 1) & np.roll(m, -2, 1)); s.paint(m, 'fbfbfc', .94, .10); s.paint(o, '6e6e78', .9); s.paint(o & (s.noise(7, 6, 2, seed=seed + 7) > .55), 'f4f4f6', .95); [s.paint(s.rect(x, y, x + w, y + w), 'ffffff', .9, .3) for x, y, w in zip(r.uniform(x1 - 40, x1 + 40, 40), r.uniform(20, 170, 40), r.integers(1, 4, 40))]
    (taeha(s, x0, 186, 156, pose='low') if me == 't' else hanryeong(s, x0, 186, 164, flip=True, pose='pocket', wind=1.2)); hx, hy = x0 + d * 50, 74; sk = SKIN; s.solid(s.curve([(x0 + d * 24, 82, 1.2), (x0 + d * 40, 90, 1.0), (hx - d * 2, hy + 10, .9)], 15), NAVY if me == 't' else COAT, 4); s.solid(s.ell(hx, hy + 6, 7, 6), sk, 3); s.paint(s.curve([(x0 + d * 8, 58, 1), (x0 + d * 26, 62, 1), (hx, hy - 8, 1)], 1.6), 'a8b0bc')
    tg = s.poly([(hx - 6, hy - 14), (hx + 6, hy - 14), (hx + 7, hy + 5), (hx - 7, hy + 5)]); s.paint(s.blur(tg.astype(float), 9, 2) > .06, 'ffdc90', .55); s.solid(tg, STEEL, 2, base=.40, line=.7); s.paint(s.disc(hx, hy - 11, 1.4), '30343e'); [s.paint(s.rect(hx - 4.4, hy - 6 + i * 4, hx + (4.4 if i == 0 else 2.4), hy - 4.6 + i * 4), 'fff0b0', 1, .35) for i in range(2)]; s.halo(hx, hy - 4, 60, 'ffe0a0', .16); s.fog('ffffff', 128, 178, .95, 90, 9, seed=seed + 60, floor=.2); s.motes(26, (hx - 60, hy - 50, hx + 60, hy + 40), ('fff4d0', 'ffffff'), seed + 61, (1, 2), .7); return s

@key
def eq_fog():
    """이름을 먹는 안개: 회색 거리 끝까지 쌓인 입뿐인 얼굴들, 한가운데의 벌어진 입, 그 앞의 두 사람"""
    s = Key(161, sun=(.0, -.8), rimdir=(0, -1), rimcol='ffffff', rimk=.45); s.sky([(0, '54545a'), (90, '8a8a92'), (180, 'a4a4aa')]); s.clouds('3e3e44', '8c8c94', 0, 60, 120, 14, .46, 162); [_gruin(s, a, b, t, 134, h, 163 + i) for i, (a, b, t, h) in enumerate(((60, 118, 34, .55), (120, 168, 58, .7), (410, 462, 50, .7), (458, 520, 28, .55)))]; [_gruin(s, a, b, t, 170, .12, 170 + i) for i, (a, b, t) in enumerate(((-10, 74, 2), (508, 590, -6)))]
    gd = s.rect(0, 128, KW, KH); s.tones(gd, .22 + .5 * s.noise(24, 3, 3, seed=174), GR[:5]); cx, cy = 288, 66; n = s.noise(60, 24, 4, seed=175); q = np.hypot((s.X - cx) / (196 + (n - .5) * 150 + np.clip(s.Y - 80, 0, 99) * 1.2), (s.Y - cy) / 104); al = np.clip(1.7 - q * 1.6, 0, 1); s.tones(np.ones((KH, KW), bool), .24 + s.noise(30, 14, 4, seed=176) * .8, FOGC, a=np.clip(al * 1.6, 0, .97))
    r = rnd(177); P = []
    for _ in range(420):
        x, y, z = r.uniform(110, 466), r.uniform(8, 136), r.uniform(7, 19)
        if np.hypot((x - cx) / 176, (y - cy) / 84) < 1 and np.hypot((x - cx) / 60, (y - cy) / 58) > .98 and all(np.hypot(x - a, y - b) > (z + c) * .70 for a, b, c in P): P.append((x, y, z))
    [_mouthface(s, x, y, z, 180 + i) for i, (x, y, z) in enumerate(sorted(P, key=lambda p: p[2]))]
    hd = s.ell(cx, cy, 56, 62); s.solid(hd, FOGC, 20, tex=2.4, texs=(14, 8), seed=178, base=.60); s.solid(s.ell(cx, cy + 20, 32, 38), FOGC, 8, base=.46, line=.2); mo = s.ell(cx, cy + 20, 26, 33); s.paint(mo, '101014'); inn = s.ell(cx, cy + 26, 18, 24); s.paint(inn, '050507')
    b0 = s.rgb.copy(); [_mouthface(s, cx + a, cy + b, z, 300 + i) for i, (a, b, z) in enumerate(((-9, 14, 6), (8, 20, 7), (-4, 30, 8), (10, 38, 6), (-13, 26, 5)))]; s.rgb = np.where(mo[..., None], b0 * .45 + s.rgb * .55, b0); [s.paint(s.ell(cx + d * 24, cy - 24, 14, 5), 'c4c4ca', .9) for d in (-1, 1)]; [s.paint(s.curve([(cx + d * 30, cy - 4, .4), (cx + d * 40, cy + 24, 1), (cx + d * 32, cy + 50, .4)], 2.4), 'a4a4ac', .7) for d in (-1, 1)]
    for i in range(26):                                                                                                                                                # 거리에서 빨려 들어가는 이름들
        a = r.uniform(-.5, .5) + (0 if i % 2 else 3.1416); R = r.uniform(120, 260); x, y = cx + np.cos(a) * R, cy + 26 + np.sin(a) * R * .6; w = r.uniform(8, 20); t = r.uniform(.8, 1); s.paint(s.line([(x, y), (x + (cx - x) * .10, y + (cy + 20 - y) * .10)], 1), 'ffffff', .7); [s.paint(s.rect(x + j * 4, y - 1, x + j * 4 + 2.6, y + 1.6), 'fff2c0', t, .6) for j in range(int(w // 4))]
    _vine(s, [(38, 182, 1.2), (28, 140, 1.1), (50, 104, 1), (30, 66, .8), (56, 30, .6), (44, 2, .4)], 12, 310, 8); _vine(s, [(540, 182, 1.2), (556, 134, 1.1), (530, 96, 1), (554, 56, .8), (536, 14, .5)], 12, 311, 8); _vine(s, [(118, 176, 1), (108, 150, 1), (124, 126, .6)], 8, 312, 4); _vine(s, [(470, 176, 1), (480, 152, 1), (464, 130, .6)], 8, 313, 4)
    s.fog('f0f0f2', 112, 168, .92, 110, 10, seed=314, floor=.25); taeha(s, 214, 180, 78, pose='low'); hanryeong(s, 362, 180, 82, flip=True, pose='hand', wind=1.5); [s.halo(x, y, 40, 'ffe8a8', .55) or s.paint(s.rect(x - 2, y - 3, x + 2.6, y + 3), 'fff4d0', 1, 1.0) for x, y in ((230, 142), (322, 119))]; s.motes(60, (90, 10, 486, 150), ('ffffff', 'fff4d0'), 315, (1, 2), .6); return s

@key
def eq_alone_t(): return _alone(321, 't')
@key
def eq_alone_h(): return _alone(331, 'h')

@key
def eq_roll():
    """이름의 벽: 끝이 보이지 않는 분필 글씨, 하얗게 빈 세 줄, 벽 앞에 등을 편 사람"""
    s = Key(341, sun=(.4, -.5), rimdir=(1, -1), rimcol='ffd8a0', rimk=.6); s.rgb[:] = hexc('141316'); wl = s.poly([(0, -30), (KW, 14), (KW, 122), (0, 164)]); s.tones(wl, .16 + .42 * s.noise(34, 12, 4, seed=342) + .12, ramp('1c1b1f', '302e33', '46444a', '5e5b60', '7a767a')); fl = ~wl & (s.Y > 90); s.tones(fl, .2 + .5 * s.noise(26, 3, 3, seed=343), ramp('161416', '2a2628', '423a38', '5e5048')); r = rnd(344)
    col = 0
    for c in range(7):
        x0 = 14 + c * 80 - c * c * 1.2; w = 62 - c * 2.4
        for j in range(9):
            q = x0 / KW; top, bot = -30 + 44 * q, 164 - 42 * q; y = top + (bot - top) * (.20 + j * .083); h = (bot - top) * .030; blank = (c, j) in ((2, 5), (4, 3), (5, 6)); sl = -.0; bed = s.poly([(x0 - 3, y - h * .8), (x0 + w, y - h * .8 + 1), (x0 + w, y + h * 1.5), (x0 - 3, y + h * 1.5)]); s.paint(bed, '1e1c20', .55)
            if blank: s.paint(bed, 'e8e4da', .55); s.paint(bed & (s.noise(5, 3, 2, seed=c * 9 + j) > .5), 'fffaf0', .7, .10); continue
            x = x0; L = x0 + w * r.uniform(.5, .94)
            while x < L: cw = r.uniform(2.6, 4.6); s.paint(s.line([(x, y + r.uniform(-1, 1)), (x + cw * .6, y + h * r.uniform(.2, 1))], 1) | s.line([(x + cw * .3, y - h * .3), (x + cw * .2, y + h)], 1), 'f8f4ea', r.uniform(.75, 1), .12); x += cw + (2.4 if r.random() < .2 else .6)
    s.halo(330, 92, 250, 'ffc070', .42); s.halo(388, 150, 120, 'ffb050', .7); s.mul(.55 + .85 * np.clip(1 - np.hypot((s.X - 320) / 330, (s.Y - 90) / 150), 0, 1))
    s.solid(s.rect(374, 156, 404, 176), ramp('2a1c14', '4a3222', '6e4c34', '94683e'), 3); s.solid(s.poly([(382, 144), (396, 144), (394, 157), (384, 157)]), ramp('c87820', 'ffc050', 'fff0b0'), 2, base=.8); s.paint(s.ell(389, 150, 4, 5), 'fff8e0', 1, 1.2); s.paint(s.poly([(380, 144), (389, 137), (398, 144)]), '4a3a2c')
    m = s.blur(s.ell(262, 84, 30, 66, 4).astype(float), 9, 2) * wl; s.mul(1 - .42 * m); _eze_back(s, 300, 182, 138, True); s.shaft([(210, -10), (262, -10), (180, 130), (90, 130)], 'e8ecff', .10, 10)
    gold = 'a83c38'; person(s, 486, 180, 84, ramp('8a6a3a', 'c8a468', 'f4e4c0'), hair=gold); _mesha_back(s, 446, 178, 2.0); person(s, 526, 178, 74, ramp('3a3c46', '5e626e', '8a8e9a'), hair='9c9aa2'); _erines(s, 556, 178, 78); taeha(s, 92, 182, 96, pose='low'); hanryeong(s, 146, 182, 100, pose='pocket', wind=.5); s.fog('d8d8e0', -20, 30, .0, 120, 8, seed=345); s.motes(70, (180, 10, 470, 150), ('ffe8b8', 'ffffff'), 346, (1, 1), .7); return s

@key
def eq_breath():
    """숨 쉬는 구멍: 지워진 탑의 문에서 쏟아지는 까만 숨을 삼방패 하나가 가른다. 방패 뒤에만 땅이 남았다"""
    s = Key(351, sun=(.0, -.8), rimdir=(0, -1), rimcol='f0f0f8', rimk=.55); s.sky([(0, '6a6a72'), (70, '9a9aa2'), (180, 'b8b8be')]); s.clouds('56565e', 'a0a0a8', 0, 70, 130, 12, .44, 352); cx = 288; tw = s.poly([(cx - 92, 84), (cx - 78, 14), (cx + 78, 14), (cx + 92, 84)]); s.solid(tw, GR[:5], 10, tex=3, texs=(12, 5), seed=353, base=.44); [s.paint(tw & (np.abs(s.Y - y) < .7), '3a3a40', .8) for y in range(20, 84, 9)]
    [s.paint(s.line([(cx + a, 14), (cx + a * .72, -6)], 1), '4e4e56', .8) for a in (-78, -40, 0, 40, 78)]; [s.paint(s.rect(cx + a - 4, y, cx + a + 4, y + 6), '18181c') for a in (-62, 62, -44, 44) for y in range(22, 76, 9)]; gd = s.rect(0, 80, KW, KH); s.tones(gd, .26 + .5 * s.noise(24, 3, 3, seed=354), GR[:5])
    s.solid(s.poly([(cx - 58, 84), (cx - 48, 26), (cx + 48, 26), (cx + 58, 84)]), ramp('1a1a1e', '323238', '4e4e56', '74747c'), 5); s.paint(s.poly([(cx - 47, 86), (cx - 38, 33), (cx + 38, 33), (cx + 47, 86)]), '010102')
    n = s.noise(40, 12, 4, seed=355); n2 = s.noise(18, 7, 3, seed=356); w = 46 + np.clip(s.Y - 78, 0, 120) * 2.6 + (n - .5) * 90; ab = np.abs(s.X - cx); bl = (ab < w) & (s.Y > 78 + (n2 - .5) * 10); s.paint(bl, '020203'); fl = np.sin(ab * .085 - s.Y * .10 + n * 9) * .5 + .5; s.tones(bl & (fl > .80), (fl - .8) * 4 * n2, ramp('0a0a10', '1a1924', '34323f', '5a5868'), a=.95); s.paint(bl & (ab > w - 3), 'c8c6d0', .8, .15); s.paint((ab > w) & (ab < w + 9) & (n2 > .5) & (s.Y > 84), '16161a', .8)                                 # 땅이 있었다는 것까지 없애는 가장자리
    wed = s.poly([(cx, 104), (cx + 92, 190), (cx - 92, 190)]); s.tones(wed, .34 + .5 * s.noise(18, 3, 3, seed=357), GR[1:]); [s.paint(s.line([(cx, 104), (cx + d * 94, 190)], 2), 'f0eef6', 1, .45) for d in (-1, 1)]; r = rnd(358)
    for i in range(60): x, y = r.uniform(0, KW), r.uniform(4, 96); (abs(x - cx) > 60) and s.paint(s.line([(x, y), (x + (cx - x) * .14, y + (58 - y) * .14)], 1), 'eceaf0', r.uniform(.3, .8))
    _vine(s, [(72, 182, 1.2), (60, 146, 1.1), (84, 116, 1), (58, 84, .8), (78, 54, .5)], 13, 360, 9); _vine(s, [(508, 182, 1.2), (522, 148, 1.1), (496, 118, 1), (520, 88, .8), (504, 60, .5)], 13, 361, 9); _vine(s, [(140, 184, 1), (150, 160, 1), (134, 138, .6)], 8, 362, 4); _vine(s, [(436, 184, 1), (428, 160, 1), (444, 140, .6)], 8, 363, 4)
    hp = ramp('4a3420', '7c5a38', 'b08c5a', 'd8b880', 'f8e8c0'); m = s.ell(cx, 108, 33, 36); s.solid(m, hp, 12, base=.56, rim=.8); s.paint(m & ((((s.X + s.Y).astype(int)) % 6 == 0) | (((s.X - s.Y).astype(int)) % 6 == 0)), '5c4228', .55); s.paint(s.line([(cx - 8, 72), (cx + 2, 92), (cx - 6, 112), (cx + 6, 144)], 2), 'fff4d8', 1, .9); [s.paint(s.line([(cx + 26 * np.cos(a), 108 + 30 * np.sin(a)), (cx + 48 * np.cos(a), 108 + 50 * np.sin(a) - 6)], 1), 'ffc070', 1, .8) for a in np.linspace(-2.9, -.2, 13)]; s.halo(cx, 100, 90, 'ffe0b0', .45)
    _eze_back(s, cx, 184, 92, False); taeha(s, cx - 46, 188, 74, pose='low'); hanryeong(s, cx + 46, 188, 77, flip=True, pose='hand', wind=2.0); s.motes(50, (180, 60, 396, 170), ('fff4e0', 'ffd090'), 364, (1, 2), .7); return s


VIOL = ramp('0c0618', '241440', '4a2a78', '8650c0', 'c898ff')
SHW = ramp('4c4664', '8c86a8', 'c8c4dc', 'f0eef8', 'ffffff')
def _sandnight(s, y, seed, rp=None): m = s.Y > y + np.sin(s.X / 70 + seed) * 2; s.tones(m, .18 + .5 * s.noise(30, 3, 4, seed=seed) + (s.Y - y) / 260, rp if rp is not None else ramp('120c1c', '2a2036', '46364e', '6a5268', '94768a')); return m
def _wrapt(s, x, y, w, h, seed=1):
    """천에 감긴 천막"""
    m = s.poly([(x - w / 2, y), (x - w * .42, y - h * .55), (x, y - h), (x + w * .42, y - h * .55), (x + w / 2, y)]); s.solid(m, SHW, 8, tex=1, seed=seed); r = rnd(seed); [s.paint(m & s.line([(x - w * .6, y - h * (.1 + i * .17) + r.uniform(-1, 4)), (x + w * .6, y - h * (.1 + i * .17) - r.uniform(1, 7))], 1), '6a6488', .8) for i in range(6)]
def _guards(s, xs, y, h, d=-1, spear=True):
    for i, x in enumerate(xs):
        person(s, x, y, h, ramp('08070c', '18161f', '2c2a38', '4a4860'), hair='121018', skin='b89078', flip=d < 0); s.paint(s.poly([(x - 2, y - h * .78), (x + 2, y - h * .78), (x, y - h * .5)]), 'f0ecf4')
        if spear: a, b = (x + d * h * .12, y - h * .42), (x + d * h * .75, y - h * .62); s.paint(s.line([a, b], 1), 'c8c0dc'); s.paint(s.disc(b[0], b[1], 1.8), 'ffffff', 1, .7)
def _almaz(s, x, y, h, flip=True): person(s, x, y, h, ramp('08070a', '1c1920', '34303a', '58525e'), hair='a09ca0', skin='b08a68', flip=flip); d = -1 if flip else 1; s.paint(s.line([(x + d * h * .05, y - h * .76), (x + d * h * .10, y - 2)], 2), 'd8a848'); s.solid(s.ell(x + d * h * .05, y - h * .80, h * .06, h * .07), ramp('6e6a70', 'a8a4a8', 'd0ccd0'), 2)

def _mesha2(s, x, y, k, arms=True):
    """메샤의 등: 끝이 하늘빛인 긴 금발이 가닥가닥, 흰 머리띠, 하얀 옷과 모래색 천"""
    gold = ramp('7a5420', 'c08c3c', 'ecc468', 'fff0b0'); wh = ramp('8a8690', 'c8c4c4', 'f0ece4', 'ffffff'); P = lambda *p: s.poly([(x + a * k, y - b * k) for a, b in p])
    s.solid(P((-9, 0), (-7.4, 12), (-5.4, 20), (5.4, 20), (7.4, 12), (9.4, 0)), wh, 5, tex=1.2, texs=(3, 10), seed=33); s.solid(P((-7.6, 26), (-4, 29), (4, 29), (7.6, 26), (6, 17), (-6, 17)), wh, 4, seed=34); s.paint(P((-7, 25), (-3.4, 28), (7, 13), (6.4, 9)), 'd8b070', .9)
    if arms: [s.solid(s.curve([(x + d * 6.4 * k, y - 26 * k, 1), (x + d * 8.6 * k, y - 20 * k, 1), (x + d * 7.4 * k, y - 13 * k, .8)], 3.4 * k), wh, 3) for d in (-1, 1)]
    h = P((-5.4, 36), (5.4, 36), (6.4, 28), (6.8, 20), (6.2, 13.5), (5.0, 16), (4.2, 11), (2.6, 14.4), (1.2, 9.6), (-.6, 14), (-2.2, 10.4), (-3.6, 14.6), (-5.0, 11.6), (-6.4, 15.6), (-6.8, 22), (-6.2, 29)); s.solid(h, gold, 4, tex=1.6, texs=(3, 14), seed=35, base=.54); tip = np.clip((y - 18.5 * k - s.Y) / (-7 * k), 0, 1); s.paint(h, '7cc8e8', tip * .85); [s.paint(h & s.line([(x + a * k, y - 34 * k), (x + a * 1.25 * k, y - 13 * k)], 1), '8a6428', .55) for a in (-3.6, -1.4, 1.2, 3.4)]
    s.solid(s.ell(x, y - 36 * k, 5.8 * k, 6.2 * k), gold, 4, tex=1, texs=(3, 4), base=.6); s.solid(s.curve([(x - 5.8 * k, y - 36.4 * k, 1), (x, y - 38.6 * k, 1), (x + 5.8 * k, y - 36.4 * k, 1)], 1.5 * k), wh, 1, base=.8)

@key
def snk_wall():
    """빛의 벽: 까만 두 팔이 받쳐 든 얇고 하얀 것. 이쪽은 등, 저쪽은 염주"""
    s = Key(401, sun=(.7, -.5), rimdir=(1, -1), rimcol='ffffff', rimk=.8); s.sky([(0, '08040f'), (70, '1e1236'), (130, '46305e')]); s.stars(110, 90, 402); s.clouds('140c26', '4a3468', 10, 100, 130, 14, .5, 403, .7); _sandnight(s, 122, 404); [_wrapt(s, x, 128, 66, 44, 405 + i) for i, x in enumerate((40, 112, 470, 540))]; cx = 262
    d = np.hypot((s.X - cx) / 104, (s.Y - 104) / 112); a = np.clip((s.X - cx + 26) / 90, 0, 1); s.halo(cx + 70, 80, 250, 'e8dcff', .55); s.paint(d < 1, 'ffffff', np.clip(.10 + d * .22, 0, .34) * a); ed = np.abs(d - 1); s.paint(ed < .035, 'ffffff', a, 1.0); s.add(np.exp(-(ed / .12) ** 2) * a, 'f4e8ff', .7); s.paint(np.abs(d - .86) < .008, 'ffffff', .7 * a, .5); s.paint(np.abs(d - .72) < .006, 'ffffff', .4 * a, .3)
    r = rnd(406); [s.paint(s.line([(cx + np.cos(t) * 104 * q, 104 + np.sin(t) * 112 * q), (cx + np.cos(t) * 104, 104 + np.sin(t) * 112)], 1), 'ffffff', .35, .3) for t, q in zip(r.uniform(-1.0, .7, 26), r.uniform(.5, .94, 26))]
    bk = ramp('050308', '140d1c', '2a1e38', '6a5488'); wh = ramp('8a8a88', 'c8c4b8', 'f0ece0', 'ffffff')
    def arm(P, sl): s.solid(s.curve(P, 9), bk, 3, seed=407, rim=.9); s.solid(s.curve([P[0], (P[0][0] * (1 - sl) + P[1][0] * sl, P[0][1] * (1 - sl) + P[1][1] * sl, 1.1)], 15), wh, 4, tex=1, seed=408); x, y, _ = P[-1]; [s.paint(s.line([(x, y - 4 + q * 2.6), (x + 9, y - 8 + q * 5)], 2), '1c1228') for q in range(4)]; [s.paint(s.curve([(u, v, 1), (u + r.uniform(4, 12), v + r.uniform(-12, -5), .4)], 2), '0c0812') for u, v, _ in P[1:3]]; s.halo(x + 9, y, 30, 'ffffff', .9)
    arm([(246, 100, 1.1), (284, 84, 1.0), (318, 68, .8), (344, 52, .6)], .7); _mesha2(s, 232, 186, 2.9, False); arm([(244, 110, 1.1), (288, 112, 1.0), (326, 104, .8), (356, 96, .6)], .6)
    [s.paint(s.line([(434, 84 + i * 9), (404, 80 + i * 7), (cx + 104, 74 + i * 6)], 1), 'f0e8ff', .9, .5) for i in range(4)]; _almaz(s, 452, 184, 104); s.solid(s.curve([(440, 114, 1), (424, 104, .9), (412, 96, .7)], 12), ramp('08070a', '1c1920', '34303a', '58525e'), 3); [s.paint(s.disc(408 + np.cos(t) * 8, 100 + np.sin(t) * 9, 1.7), 'f0a040', 1, .5) for t in np.linspace(0, 6, 13)]; _guards(s, (500, 528, 556), 176, 78)
    taeha(s, 118, 184, 84, pose='ready'); hanryeong(s, 62, 185, 88, pose='pocket', wind=1.4); s.motes(130, (150, 6, 380, 170), ('ffffff', 'e8d8ff'), 408, (1, 2), .8); return s

@key
def snk_bill():
    """정산: 튕긴 손끝에서 풀려 나온 장부의 종이가 밤하늘을 감고, 금띠 두른 사람이 모래에 이마를 댄다"""
    s = Key(411, sun=(.1, -.9), rimdir=(-1, -1), rimcol='e8c8ff', rimk=.75); s.sky([(0, '0a0514'), (70, '241440'), (130, '50306e')]); s.stars(90, 90, 412); s.clouds('160c2a', '5a3a80', 0, 110, 120, 16, .5, 413, .8); _sandnight(s, 126, 414, ramp('140a20', '2c1a40', '4a2e5e', '74508a', 'a880b8')); [_wrapt(s, x, 130, 60, 40, 415 + i) for i, x in enumerate((34, 100, 500, 560))]; cx, r = 268, rnd(416); s.halo(cx + 30, 44, 260, 'b070ff', .55); s.halo(cx + 34, 32, 70, 'ffffff', .6)
    for i in range(120):                                                                               # 하늘을 도는 종이
        t = r.random(); a = -1.2 + t * 6.6; q = 26 + t * 250; x, y = cx + 34 + np.cos(a) * q, 40 + np.sin(a) * q * .36 + r.uniform(-7, 7) - t * 16; w = 3.4 + t * 8; an = a + 1.4 + r.uniform(-.7, .7); c, n = np.cos(an), np.sin(an); P = [(x + (u * c - v * n) * w, y + (u * n * .7 + v * c * .7) * w) for u, v in ((-1, -.66), (1, -.66), (1, .66), (-1, .66))]
        if y > 124: continue
        m = s.poly(P); s.tones(m, .62 + .3 * np.sin(a), ramp('8a70b0', 'c8b4e8', 'f4ecff', 'ffffff'), glow=.22); w > 5 and [s.paint(s.line([(x + (-.7 * c - v * n) * w, y + (-.7 * n * .7 + v * c * .7) * w), (x + ((.6 if v < .3 else .1) * c - v * n) * w, y + ((.6 if v < .3 else .1) * n * .7 + v * c * .7) * w)], 1), '6a4a94', .85) for v in (-.34, 0, .34)]
    wh = ramp('7a7488', 'b8b2c8', 'ece8f4', 'ffffff'); dk = ramp('07060a', '16141c', '2a2734', '4c485a'); y = 186
    [s.solid(s.poly([(cx + a, y), (cx + a + 11, y), (cx + a + 10, 128), (cx + a + 1, 128)]), dk, 4) for a in (-13, 3)]; s.solid(s.poly([(cx - 20, 92), (cx + 20, 90), (cx + 34, 164), (cx + 16, 156), (cx + 8, 134), (cx - 8, 134), (cx - 18, 158), (cx - 34, 168), (cx - 26, 120)]), wh, 8, tex=1.6, texs=(4, 14), seed=417); s.solid(s.poly([(cx - 7, 90), (cx + 7, 90), (cx + 6, 134), (cx - 6, 134)]), dk, 3)
    s.solid(s.curve([(cx + 16, 96, 1.2), (cx + 32, 76, 1), (cx + 34, 50, .8)], 13), wh, 4); s.solid(s.ell(cx + 34, 43, 5, 6), ramp('8a5a54', 'd8a898', 'fce4d8'), 2, base=.7); [s.paint(s.line([(cx + 32 + q * 3, 40), (cx + 33 + q * 4, 33)], 2), 'fce4d8') for q in (0, 1)]; s.solid(s.curve([(cx - 17, 96, 1.2), (cx - 30, 116, 1), (cx - 22, 134, .8)], 12), wh, 4); s.solid(s.poly([(cx - 36, 126), (cx - 10, 122), (cx - 8, 138), (cx - 35, 143)]), dk, 2); s.paint(s.poly([(cx - 34, 124), (cx - 11, 120), (cx - 10, 124), (cx - 34, 128)]), 'fbf6ff')
    s.solid(s.ell(cx, 72, 13, 15), ramp('c89a90', 'f0cfc0', 'fbe6da', 'fff4ee'), 5, base=.8); s.solid(s.poly([(cx - 15, 80), (cx - 16, 66), (cx - 9, 55), (cx + 4, 53), (cx + 14, 60), (cx + 17, 80), (cx + 11, 72), (cx + 4, 67), (cx - 6, 68), (cx - 11, 74)]), ramp('9890a8', 'd0cadc', 'f8f6ff', 'ffffff'), 4, tex=1, texs=(3, 8), seed=418); [(s.paint(s.rect(cx + a - 2.6, 75, cx + a + 2.6, 76), '4a3a54'), s.paint(s.rect(cx + a + d * 2.6 - .6, 74, cx + a + d * 2.6 + .6, 75), '4a3a54', .8)) for a, d in ((-5, -1), (6, 1))]; s.paint(s.rect(cx - 1.5, 81.4, cx + 2.6, 82.4), 'd08080', .9); s.paint(s.rect(cx + 2.6, 80.4, cx + 3.6, 81.4), 'd08080', .7)
    s.halo(cx + 37, 32, 26, 'ffffff', 1.0); [s.paint(s.line([(cx + 37 + np.cos(t) * 6, 32 + np.sin(t) * 6), (cx + 37 + np.cos(t) * (15 + (j % 2) * 8), 32 + np.sin(t) * (15 + (j % 2) * 8))], 1), 'ffffff', 1, .9) for j, t in enumerate(np.linspace(0, 5.7, 12))]
    X, Y = 424, 184; cl = ramp('060508', '16131a', '2c2730', '4e4652'); s.solid(s.poly([(X - 24, Y), (X - 26, Y - 26), (X - 6, Y - 46), (X + 24, Y - 44), (X + 46, Y - 20), (X + 52, Y)]), cl, 10, tex=2, texs=(5, 10), seed=419); s.paint(s.curve([(X - 12, Y - 40, 1), (X - 2, Y - 20, 1), (X - 4, Y, 1)], 2.4), 'd8a848'); s.solid(s.curve([(X - 14, Y - 26, 1.1), (X - 34, Y - 12, 1), (X - 44, Y - 3, .8)], 12), cl, 4); s.solid(s.ell(X - 26, Y - 34, 12, 11), ramp('5e5a60', '9a969c', 'c8c4c8', 'e8e4e8'), 4, tex=1, texs=(4, 3), seed=420); s.solid(s.ell(X - 33, Y - 27, 7, 8), ramp('6a4a34', 'a07858', 'c8a07c'), 3); s.solid(s.poly([(X - 40, Y - 26), (X - 27, Y - 22), (X - 34, Y - 10)]), ramp('5e5a60', '9a969c', 'c8c4c8'), 3); s.solid(s.ell(X - 48, Y - 3, 6, 4), ramp('6a4a34', 'a07858', 'c8a07c'), 2)
    [s.solid(s.disc(X - 62 - i * 8 - (i % 2) * 3, Y - 3 - (i % 3) * 3, 2.8), ramp('a85a10', 'e89a30', 'ffd070', 'fff4c0'), 2, base=.7) for i in range(9)]; [s.paint(s.curve([(cx + 38, 34, .4), (X - 80 + i * 10, 40 + i * 16, 1), (X - 22 + i * 7, Y - 40 + i * 4, .3)], 2.6), 'd8a8ff', .8, .7) for i in range(3)]
    for i, x in enumerate((490, 520, 548)): s.solid(s.ell(x, 176 - (i % 2) * 5, 15, 7), ramp('08070c', '18161f', '2c2a38'), 4); s.solid(s.disc(x - 14, 173 - (i % 2) * 5, 5), ramp('6a4a3c', 'b08a74', 'd8b49c'), 2)
    _mesha2(s, 186, 186, 2.1); taeha(s, 126, 185, 80, pose='low'); hanryeong(s, 72, 186, 84, pose='pocket', wind=1.8); s.motes(90, (120, 4, 500, 150), ('e8c8ff', 'ffffff'), 421, (1, 2), .7); return s

@key
def snk_bloat():
    """과잉 회복: 살아 본 적 없는 천이 살아나 하늘까지 부푼다. 솔기마다 빛이 새고, 그 앞에서 노래하는 한 사람"""
    s = Key(431, sun=(-.2, .5), rimdir=(0, 1), rimcol='fff0e0', rimk=.7); s.sky([(0, '0a0f22'), (70, '28305a'), (130, '6a6a94')]); s.stars(80, 70, 432); s.clouds('141a34', '6a6e9a', 0, 110, 120, 16, .5, 433, .7); _sandnight(s, 132, 434); cx, cy = 300, 72; s.halo(cx, cy, 300, 'f4ecff', .62)
    fl = ramp('5a4c70', '9a8cb0', 'd4ccdf', 'f6f2fa', 'ffffff'); r = rnd(435)
    for P, w in (([(214, 84, 1.2), (160, 60, 1), (112, 84, .8), (60, 52, .6), (22, 74, .3)], 26), ([(386, 84, 1.2), (440, 54, 1), (490, 82, .8), (536, 46, .6), (572, 60, .3)], 26), ([(230, 120, 1.2), (176, 128, 1), (130, 116, .7), (86, 130, .35)], 20), ([(372, 120, 1.2), (424, 130, 1), (474, 116, .7), (520, 128, .35)], 20)): m = s.curve(P, w); s.solid(m, fl, 7, tex=1.4, texs=(9, 4), seed=int(P[1][0])); [s.paint(m & s.line([(a[0] - 10, a[1] - 18), (a[0] + 6, a[1] + 18)], 1), '8078a0', .7) for a in P for _ in (0,)]
    n = s.noise(30, 14, 3, seed=436); d = np.hypot((s.X - cx) / (122 * (1 + (n - .5) * .2)), (s.Y - cy) / (86 * (1 + (n - .5) * .2))); m = d < 1; s.solid(m, fl, 26, tex=2.4, texs=(30, 5), seed=437, base=.52); s.paint(m & (s.noise(26, 12, 3, seed=438) > .58), 'f0a0b4', .55)
    ho = np.hypot((s.X - cx) / (78 + (n - .5) * 60), (s.Y - cy + 4) / (44 + (n - .5) * 34)); h = ho < 1; s.paint(h, '0c0616'); s.tones(h, .1 + .7 * s.noise(20, 8, 4, seed=439) - ho * .2, ramp('08040e', '1c0f30', '3c2264', '7040a8')); s.paint((np.abs(ho - 1) < .07), 'ffb8c8', .9, .25)
    for i in range(5): x, y = cx - 50 + i * 24, cy + 4 + np.sin(i * 1.9) * 16; s.paint(s.curve([(x - 13, y, .2), (x, y - 5, 1), (x + 12, y + 2, .3)], 8), '05030a', .9); s.paint(s.disc(x + 9, y - 1, 1.2), 'd0a8ff', 1, .9)                                       # 안에서 헤엄치는 것
    for i in range(9):                                                                                 # 솔기
        x = cx - 72 + i * 18; b = 1 - abs(i - 4) / 6.2; P = [(x, cy - 52 * b, .5), (x + 4, cy - 20, 1), (x - 3, cy + 10, 1), (x + 3, cy + 46 * b, .5)]
        if i in (3, 6): s.solid(s.curve(P[:2] + [(x + 14, cy - 6, .3)], 5), fl, 2); s.solid(s.curve([(x - 12, cy + 16, .3), P[3]], 5), fl, 2); s.halo(x, cy, 40, 'fff0c8', .8); continue
        s.solid(s.curve(P, 6), fl, 2, base=.6)
    for i in range(10): t = i / 9; a = -2.6 + t * 5.2; x, y = cx + np.cos(a - 1.57) * 104, cy + np.sin(a - 1.57) * 72; [s.paint(s.line([(x - 6, y - 3 + q * 4), (x + 6, y - 5 + q * 4)], 1), '4a4066', .9) for q in range(3)]
    for x, y, q in ((214, 44, 5), (384, 50, 6), (252, 126, 5), (352, 128, 6), (300, 6, 5)): s.paint(s.disc(x, y, q * .5), 'fffbe8', 1, 1.2); s.halo(x, y, q * 7, 'fff0c8', .9)
    for i in range(54): a, q = r.uniform(0, 6.28), r.uniform(1.0, 2.1); x, y = cx + np.cos(a) * 122 * q, cy + np.sin(a) * 80 * q; s.paint(s.curve([(x, y, .4), (x + r.uniform(-5, 5), y + 4, 1), (x + r.uniform(-6, 6), y + 9, .4)], 1.0), 'ffffff', .85, .2)
    s.halo(cx, 150, 90, 'ffffff', .9); s.shaft([(cx - 8, 150), (cx + 8, 150), (cx + 70, 60), (cx - 70, 60)], 'fffaf0', .5, 7); _mesha2(s, cx, 187, 2.5); person(s, 372, 187, 76, ramp('8a8a92', 'c8c6cc', 'f0eef0', 'ffffff'), hair='e8e8f0', flip=True, long=True, arm=(24, 96)); taeha(s, 214, 187, 82, pose='ready'); hanryeong(s, 154, 187, 86, pose='hand', wind=1.6); s.motes(120, (120, 10, 480, 170), ('ffffff', 'fff0c8', 'ffc8d8'), 440, (1, 2), .7); return s

@key
def snk_circles():
    """천사백예순한 개의 동그라미: 새벽빛에 내걸린 네 해의 달력, 색연필을 넘기며 선 온 마을"""
    s = Key(451, sun=(.8, -.4), rimdir=(1, -1), rimcol='ffe0b0', rimk=.85); s.sky([(0, '24386a'), (44, '7a6a9a'), (84, 'f09a80'), (118, 'ffd8a0')]); s.clouds('5a5a8a', 'ffc0a0', 4, 90, 130, 9, .52, 452, .85); s.stars(24, 30, 453); s.halo(500, 104, 260, 'ffe0a0', .75); red = ramp('3a120e', '6e2a1c', 'a84a2e', 'd87a4a', 'f8b078')
    gd = s.Y > 116 + np.sin(s.X / 80) * 3; s.tones(gd, .30 + .42 * s.noise(34, 3, 4, seed=454) + .16 * np.clip((s.X - 200) / 380, 0, 1), red); wood = ramp('3a2216', '6a4026', '9a683e', 'd09a60'); r = rnd(455)
    [s.solid(s.rect(x, 2, x + 6, 134), wood, 2) for x in (96, 474)]; s.solid(s.rect(92, 1, 484, 8), wood, 2)
    for i in range(4):
        x, w = 108 + i * 92, 84; m = s.rect(x, 10, x + w, 116); s.tones(m, .60 + .2 * (s.X - x) / w + .12 * np.sin(s.Y / 13 + i), ramp('c0a898', 'e8d4c0', 'fbf0e0', 'fffaf0')); s.solid(s.rect(x, 10, x + w, 20), ramp('5a1614', '96302a', 'c84c3c'), 2); [s.paint(s.rect(x + 26 + q * 9, 13, x + 32 + q * 9, 17), 'fff4e4') for q in range(4)]
        for a in range(7):
            for b in range(8):
                u, v = x + 7 + a * 11.6, 27 + b * 11.4; q = np.hypot(s.X - u, s.Y - v)
                if i == 3 and a == 6 and b == 7: s.paint(q < 5, 'fffef8', 1, .7); continue
                n = (a * 5 + b * 3 + i) % 13; c = 'd82818' if n else 'ff5a3c'; s.paint(np.abs(q - 3.5 - .3 * np.sin(np.arctan2(s.Y - v, s.X - u) * 2 + n)) < 1.0, c, r.uniform(.85, 1)) if n != 5 else s.paint((np.abs(np.abs(s.X - u) - 1.7) + (s.Y - v) * .8 < 2.6) & (s.Y > v - 2.6) & (np.hypot(np.abs(s.X - u) - 1.8, s.Y - v + 1) < 3.4), c)
    def vil(x, y, h, c, arm=None, hair='1a1214', skin='7a4c34', flip=False): person(s, x, y, h, ramp(*[_mix('100808', c, t) if t < .8 else _mix(c, 'ffe8c0', (t - .8) * 2) for t in (.3, .6, .95, 1.1)]), hair=hair, skin=skin, arm=arm, flip=flip)
    cols = ('8a4a3a', 'c89048', '4a5a8a', 'c8c0b0', '6a5a7a', 'b05a4a', '3a5a68', 'e8b848')
    vil(452, 150, 60, '8a4a6a', arm=(-20, 104), hair='d8d4d0', flip=True); s.paint(s.line([(440, 88), (436, 80)], 2), 'ff4028', 1, .3); [vil(420 - i * 27, 156 + (i % 3) * 4, (56, 34, 60, 52, 30, 58, 54, 36)[i % 8], cols[i % 8]) for i in range(8)]
    vil(520, 176, 82, '585668', hair='c4c0bc', skin='6e4630', flip=True); [s.paint(s.disc(519, 122 + i * 6, 1.2), 'ffe8a0', 1, .5) for i in range(4)]; s.solid(s.poly([(494, 134), (508, 130), (511, 146), (497, 150)]), ramp('c0a898', 'f0e4d0', 'fffaf0'), 1)
    _eze_back(s, 186, 184, 84, False); taeha(s, 136, 186, 84, pose='low'); hanryeong(s, 80, 186, 88, pose='pocket', wind=.7); person(s, 34, 184, 76, ramp('3a3c46', '5e626e', '8a8e9a'), hair='9c9aa2'); vil(556, 184, 40, 'e8b848', arm=(10, 110)); s.motes(60, (60, 90, 560, 176), ('ffe8b8', 'ffd090'), 456, (1, 2), .5); return s


PAP = ramp('8a98b4', 'b8c4da', 'dfe7f3', 'f8fafd', 'ffffff')
STO = ramp('0a0f1a', '182338', '2c3c58', '4c6082', '7c94b8')
def _skyhole(s, cx, cy, a, b, seed=1, tower=(.46, .84), sky=('2f86e0', '6cc0f8', 'c8ecff')):
    """땅속에서 올려다본 하늘: 부서진 흙의 테두리, 매달린 풀, 하얀 탑의 옆구리"""
    n = s.noise(26, 12, 4, seed=seed); d = np.hypot((s.X - cx) / a, (s.Y - cy) / b) * (1 + (n - .5) * .16); m = d < 1; keep = s.rgb.copy(); s.paint(m, sky[0], 1, .25); q = np.clip((s.Y - cy + b) / (2 * b), 0, 1); s.paint(m, sky[1], np.clip(q * 1.8, 0, 1)); s.paint(m, sky[2], np.clip(q * 2 - .9, 0, 1), .15); c = s.noise(70, 9, 4, seed=seed + 1); s.paint(m & (c > .56), 'ffffff', np.clip((c - .56) * 9, 0, .95), .2)
    x0, x1 = cx + a * tower[0], cx + a * tower[1]; t = m & (s.X > x0) & (s.X < x1); s.tones(t, .92 - .5 * (s.X - x0) / (x1 - x0), PAP, glow=.12); [s.paint(t & (np.abs(s.Y - y - (s.X - x0) * .10) < .7), '9caac4', .8) for y in np.arange(-30, cy + b, 8)]
    e = (d >= 1) & (d < 1.11); s.tones(e, .2 + .6 * s.noise(12, 5, 3, seed=seed + 2) + .2 * (d - 1) * 8, ramp('4a2018', '7c3c28', 'b0603c', 'd89060')); r = rnd(seed + 3)
    for g in r.uniform(.1, 3.04, 70): x, y = cx + np.cos(g) * a * 1.03, cy + np.sin(g) * b * 1.03; s.paint(s.line([(x, y), (x + r.uniform(-3, 3), y - r.uniform(4, 11))], 1), ('3f8a3c', '62b85a', '9ade7a')[int(r.integers(3))], 1)
    for g in r.uniform(.3, 2.84, 16): x, y = cx + np.cos(g) * a * 1.08, cy + np.sin(g) * b * 1.08; s.paint(s.line([(x, y), (x + r.uniform(-2, 2), y + r.uniform(5, 14))], 1), '8a5a40', .8)
    return m
def _paper(s, x, y, w, an, sq=.6, lines=True):
    c, n = np.cos(an), np.sin(an); P = [(x + (u * c - v * n) * w, y + (u * n * sq + v * c * sq) * w) for u, v in ((-1, -.68), (1, -.68), (1, .68), (-1, .68))]; m = s.poly(P); s.tones(m, .74 + .22 * np.sin(an), PAP, glow=.14)
    if lines and w > 4: [s.paint(s.line([(x + (-.7 * c - v * n) * w, y + (-.7 * n * sq + v * c * sq) * w), (x + (.6 * c - v * n) * w, y + (.6 * n * sq + v * c * sq) * w)], 1), '8494b4', .8) for v in (-.34, 0, .34)]
def _gown(s, cx, w, top, base, seed, rp, n=15, fold='6c7896'):
    """구멍이 걸친 옷 한 겹"""
    t = np.clip((s.Y - top) / (base - top), 0, 1); hw = w * (.14 + .60 * np.sqrt(t) + .26 * t) + (s.noise(40, 20, 3, seed=seed) - .5) * 30 * t; m = (np.abs(s.X - cx) < hw) & (s.Y > top); s.solid(m, rp, 18, tex=1.6, texs=(5, 26), seed=seed, base=.6)
    for i, a in enumerate(np.linspace(-.93, .93, n)): u = cx + a * hw + np.sin(s.Y / 13 + i * 1.7) * 3 * t; s.paint(m & (np.abs(s.X - u) < 1.2), fold, .75); s.paint(m & (np.abs(s.X - u + 2.6) < .9), 'ffffff', .6)
    return m

@key
def zp_overload():
    """세 겹을 껴입은 구멍: 얼굴 자리에는 아무것도 없고, 벗겨진 겹은 종이가 되어 돈다. 앞의 두 사람 사이에 실 한 가닥"""
    s = Key(501, sun=(.1, -.6), rimdir=(0, -1), rimcol='e8f2ff', rimk=.8); s.sky([(0, '05080f'), (80, '111a2c'), (140, '202c44')]); s.tones(s.Y < 140, .10 + .46 * s.noise(50, 22, 5, seed=502), STO); cx, r = 300, rnd(503); s.halo(cx, 66, 290, 'cfe0ff', .62); s.halo(cx, 40, 110, 'ffffff', .4)
    [s.paint(np.abs(np.hypot((s.X - cx) / q, (s.Y - 70) / (q * .42)) - 1) < .010, 'cfe2ff', .7, .35) for q in (150, 204, 262)]; gd = s.Y > 138 + (s.noise(60, 6, 3, seed=504) - .5) * 6; s.tones(gd, .16 + .5 * s.noise(28, 4, 4, seed=505), STO)
    _gown(s, cx, 210, 26, 176, 506, ramp('3a445c', '6a7694', '9aa6c0', 'c0cade'), 17, '4a5674'); _gown(s, cx, 158, 14, 172, 507, ramp('5c6884', '94a0bc', 'c6cfe2', 'e8edf7'), 15); _gown(s, cx, 108, 3, 170, 508, ramp('7886a4', 'b4c0d8', 'e4eaf5', 'ffffff', 'ffffff'), 11, '8c9ab8')
    v = np.clip((s.Y - 62) / 108, 0, 1); hw = 2 + 34 * v ** 1.5 + np.sin(s.Y / 9) * 1.6; q = (s.Y > 62) & (s.Y < 172); s.paint(q & (np.abs(s.X - cx) < hw + 3), 'ffffff', 1, .5); s.paint(q & (np.abs(s.X - cx) < hw), '14161d')
    d = np.hypot((s.X - cx) / 27, (s.Y - 36) / 25); s.paint(d < 1.16, 'ffffff', 1, .7); s.paint(d < 1, '14161d'); [s.paint(np.abs(d - q) < .03, 'cfe2ff', .75 - q * .4, .2) for q in (.3, .56, .8)]
    for x, d_, y in ((cx - 176, 1, 58), (cx + 178, -1, 52)): m = s.curve([(cx - d_ * 70, 66, 1), (cx - d_ * 116, 48, 1), (x, y, .8), (x - d_ * 34, y + 28, .3)], 28); s.solid(m, ramp('5c6884', '94a0bc', 'c6cfe2', 'f4f7fc'), 8, tex=1.4, texs=(10, 4), seed=509); s.paint(m & (s.noise(14, 6, 3, seed=510) > .60), 'ffffff', .9, .2)
    er = s.noise(44, 22, 4, seed=511); far = np.clip((np.abs(s.X - cx) - 120) / 160, 0, 1); s.paint((er + far * .16 > .66) & (s.Y < 138), 'f6f8fc', .96, .12)
    for i in range(74): t = r.random(); a = -1.0 + t * 7.2; q = 60 + t * 230; x, y = cx + np.cos(a) * q, 66 + np.sin(a) * q * .40 + r.uniform(-9, 9); y < 146 and _paper(s, x, y, 3 + t * 9, a + r.uniform(-.8, .8))
    for i in range(46): x, y, w = r.uniform(0, KW), r.uniform(0, 136), r.uniform(1.6, 6); s.solid(s.poly([(x - w, y), (x - w * .2, y - w * .9), (x + w, y - w * .1), (x + w * .3, y + w * .8)]), STO, 2, base=.55); s.paint(s.line([(x, y - w - 2), (x, y - w - 9)], 1), 'a8bcd8', .4)
    s.halo(150, 150, 90, '6cb4ff', .5); taeha(s, 84, 186, 90, pose='low'); hanryeong(s, 184, 187, 96, pose='hand', wind=2.4); P = [(98, 134, .6), (118, 122, 1), (138, 134, 1), (158, 124, 1), (176, 132, .5)]; s.paint(s.curve(P, 2.4), 'a8d8ff', 1, 1.0); s.paint(s.curve([(98, 138, .6), (120, 144, 1), (142, 132, 1), (160, 142, 1), (176, 136, .5)], 1.6), '4ca0ff', 1, .8)
    _eze_back(s, 500, 186, 92, True); s.motes(130, (60, 6, 540, 166), ('ffffff', 'cfe2ff'), 512, (1, 2), .8); return s

@key
def zp_zero():
    """제로 페이지: 굴도 짐승도 연필선만 남고 지워졌다. 우물 바닥에서 보는 것 같은 하늘, 그 아래의 한 사람"""
    s = Key(521, sun=(.1, -1), rimdir=(0, -1), rimcol='ffffff', rimk=.9); s.sky([(0, 'c8d4e6'), (90, 'eef2f9'), (180, 'fbfcfe')]); r = rnd(522); cx = 288
    for i in range(150): x, y, L = r.uniform(-20, KW), r.uniform(20, 128), r.uniform(8, 46); a = abs(x - cx) / 288; s.paint(s.line([(x, y), (x + L, y + r.uniform(-7, 7))], 1) & (s.noise(4, 2, 1, seed=523) > .42), '8a9ab6', .15 + .55 * a)
    def ghost(x, y, k, d, legs):                                                                       # 지워진 짐승의 윤곽
        m = s.ell(x, y, 15 * k, 7 * k) | s.disc(x + d * 17 * k, y - 6 * k, 6 * k); [m.__ior__(s.line([(x + a * k, y + 4 * k), (x + (a + 2) * k, y + 17 * k)], max(2, int(3 * k)))) for a in (-11, -5, 5, 11)[:legs]]; e = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); s.paint(e & (s.noise(5, 3, 2, seed=int(x)) > .44), '6c7e9e', .9); s.paint(m, 'ffffff', .5)
    [ghost(*q) for q in ((60, 58, 1.3, 1, 4), (118, 92, 1.0, 1, 3), (24, 104, 1.1, 1, 4), (520, 54, 1.4, -1, 4), (456, 94, 1.0, -1, 2), (556, 102, 1.1, -1, 4))]
    _skyhole(s, cx, 14, 184, 68, 524); s.halo(cx, 60, 250, 'ffffff', .30); s.shaft([(cx - 130, 60), (cx + 130, 60), (cx + 210, 180), (cx - 210, 180)], 'ffffff', .26, 14); fl = s.Y > 140; s.tones(fl, .62 + .3 * s.noise(60, 4, 4, seed=525), PAP[1:]); s.paint(np.abs(s.Y - 140) < .8, 'a8b6ce', .7)
    [s.paint(np.abs(np.hypot((s.X - cx) / q, (s.Y - 172) / (q * .12)) - 1) < .016, '8fb4e4', .85 - q * .0022) for q in (54, 108, 176, 250)]
    for i in range(34): t = r.random(); a = r.uniform(0, 6.28); q = 60 + t * 220; x, y = cx + np.cos(a) * q, 96 + np.sin(a) * q * .30; 76 < y < 150 and abs(x - cx) > 40 and _paper(s, x, y, 2.6 + t * 6, a, lines=False)
    s.paint(s.ell(cx, 176, 44, 4), '8a9ab6', .7); hanryeong(s, cx, 177, 104, pose='hand', wind=2.0); s.halo(cx + 34, 104, 34, 'ffffff', .9); [s.paint(s.line([(cx + 34 + np.cos(t) * 7, 104 + np.sin(t) * 7), (cx + 34 + np.cos(t) * (14 + (j % 2) * 7), 104 + np.sin(t) * (14 + (j % 2) * 7))], 1), '5c9cf0', 1, .4) for j, t in enumerate(np.linspace(0, 5.7, 12))]
    taeha(s, 128, 184, 74, pose='low'); _eze_back(s, 78, 182, 72, False); s.solid(s.ell(420, 168, 28, 7), ramp('0a0910', '1e1b26', '3a3644'), 5); s.solid(s.disc(390, 166, 8), ramp('b8b8c4', 'e4e4ec', 'ffffff'), 3); s.solid(s.ell(384, 169, 4, 5), ramp('6a4a34', 'a07858', 'c8a07c'), 2); s.paint(s.poly([(446, 164), (470, 165), (470, 172), (446, 173)]), '16131c'); s.solid(s.ell(474, 169, 5, 3), ramp('6a4a34', 'a07858', 'c8a07c'), 2); return s

@key
def zp_bind():
    """여백의 연결: 멎은 돌들 아래, 손목을 잡은 두 사람을 푸른 실과 은빛 실이 함께 감는다"""
    s = Key(541, sun=(0, -1), rimdir=(0, -1), rimcol='ffffff', rimk=1.0); s.sky([(0, '7ea2d6'), (70, 'b4cdee'), (140, 'e4eefa')]); r = rnd(542); cx, cy = 288, 104
    [s.paint(s.line([(x, y), (x + L, y + q)], 1) & (s.noise(4, 2, 1, seed=543) > .46), 'f4f8fe', .7) for x, y, L, q in zip(r.uniform(-20, KW, 90), r.uniform(50, 136, 90), r.uniform(8, 40, 90), r.uniform(-6, 6, 90))]; _skyhole(s, cx, -8, 210, 52, 544, (.60, .92)); s.halo(cx, cy, 230, 'ffffff', .55); fl = s.Y > 146; s.tones(fl, .56 + .34 * s.noise(60, 4, 4, seed=545), PAP)
    back, front = [], []
    for j, (c, g, ph) in enumerate((('2a86f0', '9ad4ff', 0), ('eef4fc', 'ffffff', 3.14))):
        for i in range(420):
            t = i / 419; a = ph + t * 21; q = 18 + 180 * t ** .8; x, y = cx + np.cos(a) * q, cy + 34 * (1 - t) - 26 * t + np.sin(a) * q * .24; (front if np.sin(a) > 0 else back).append((x, y, 2.1 - t * 1.0, c, g, 1 - t * .55))
    def thr(L): [(s.paint(s.disc(x, y, w + 1.2), '4a6ea8' if c != '2a86f0' else '1450a8', a * .30), s.paint(s.disc(x, y, w), c, a, .35 if c == '2a86f0' else .25)) for x, y, w, c, g, a in L]
    thr(back)
    for i in range(26):                                                                                # 멎은 돌
        a = r.uniform(3.4, 6.0); q = r.uniform(70, 170); x, y, w = cx + np.cos(a) * q * 1.1, 92 + np.sin(a) * q * .5, r.uniform(4, 13); k = [(x + np.cos(b) * w * r.uniform(.75, 1.15), y + np.sin(b) * w * r.uniform(.6, .95)) for b in np.linspace(0, 5.5, 7)]; s.solid(s.poly(k), ramp('3a201c', '6e4030', 'a86c4c', 'dca880') if i % 3 else ramp('4a5468', '8490a8', 'bcc6da', 'eef2f8'), 5, tex=1.4, seed=546 + i); s.paint(s.line([(x - w, y + w + 3), (x + w, y + w + 3)], 1), 'ffffff', .7, .3)
    taeha(s, cx - 34, 180, 104, pose='low'); hanryeong(s, cx + 34, 181, 108, flip=True, pose='pocket', wind=1.2); sk = ramp('a87868', 'f0c8b4', 'fff0e4'); s.solid(s.curve([(cx - 22, 126, 1), (cx - 10, 122, 1), (cx + 2, 122, .9)], 9), ramp('101a30', '22345a', '3c5688'), 3); s.solid(s.curve([(cx + 26, 124, 1), (cx + 14, 121, 1), (cx + 5, 122, .9)], 9), ramp('08080c', '16161e', '30303c'), 3); s.solid(s.ell(cx + 3, 122, 7, 5.4), sk, 3); s.halo(cx + 2, 121, 64, 'ffffff', .75); [s.paint(s.line([(cx - 2 + i * 3, 118), (cx - 1 + i * 3, 126)], 1), 'c88a78', .8) for i in range(4)]
    thr(front); s.paint(s.line([(196, 180), (240, 168), (286, 172), (336, 166), (388, 180)], 1), '6c80a4', .9); [s.paint(s.line([(cx + a, 172), (cx + a * 1.8, 172 - b)], 2), c) for a, b, c in ((-6, 9, '3f8a3c'), (-2, 15, '62b85a'), (3, 14, '3f8a3c'), (7, 8, '9ade7a'))]; s.motes(110, (90, 20, 490, 170), ('ffffff', '9ad4ff'), 547, (1, 2), .7); return s

@key
def zp_bells():
    """0.8초: 일곱 탑이 한꺼번에 운다. 여섯 도시의 하늘과, 커튼 친 방의 점들"""
    s = Key(561, sun=(.3, -.8), rimdir=(1, -1), rimcol='fff4e0', rimk=.6); w = KW / 7
    P = [(('3f86c0', '9cc8e0', 'f4d8a8'), ('24384c', '3f5a74', '6a8aa4')), (('a8684c', 'e09a70', 'fce0b0'), ('3a2830', '5e4048', '906468')), (('24306a', '8a4a80', 'f49a74'), ('1a1c3a', '30335c', '585a8a')), (('050a1e', '14224c', '3a5088'), ('080c1c', '141c36', '2a3860')), (('5aa8b0', 'a8d0b8', 'f8e0a4'), ('7a5434', 'a87c50', 'd8b07c')), (('0e1018', '1a1c26', '242734'), ('0e1018', '1a1c26', '242734')), (('5c6070', '7e8292', 'a4a8b4'), ('6a6c74', '94969e', 'c0c2c8'))]
    for i, (sk, ct) in enumerate(P):
        x0 = i * w; m = (s.X >= x0) & (s.X < x0 + w); c = x0 + w / 2; q = np.clip(s.Y / 130, 0, 1); s.paint(m, sk[0]); s.paint(m, sk[1], np.clip(q * 2, 0, 1)); s.paint(m, sk[2], np.clip(q * 2 - 1, 0, 1)); r = rnd(562 + i)
        if i == 5: continue
        [s.paint(m & s.rect(a, b, a + 1, b + 1), 'ffffff', .9) for a, b in zip(r.uniform(x0, x0 + w, 40), r.uniform(0, 70, 40))] if i == 3 else s.paint(m & (s.noise(50, 8, 4, seed=563 + i) > .60), sk[2], .55)
        i != 6 and s.add(m * np.clip(1 - np.hypot(s.X - c, s.Y - 54) / 90, 0, 1) ** 2, 'ffffff', .4); [s.paint(m & (np.abs(np.hypot(s.X - c, s.Y - 54) - g) < 1.0), 'ffffff', .75 - g * .009, .4) for g in (20, 32, 45, 59)]
        hw = 8 + (6 if i == 6 else 0) + s.Y * .03; t = m & (np.abs(s.X - c) < hw) & (s.Y < 128); s.tones(t, .90 - .55 * (s.X - c + hw) / (2 * hw) - (.18 if i in (2, 3) else 0), PAP if i != 6 else ramp('5a5e6c', '8a8e9c', 'b8bcc8', 'd8dbe2'), glow=0); [s.paint(t & (np.abs(s.Y - y - (s.X - c) * .12) < .7), '7484a4', .7) for y in range(4, 128, 8)]
        if i != 6:
            for g in range(9): a0 = x0 + g * w / 9; h = r.uniform(12, 40); b = m & s.rect(a0, 128 - h, a0 + w / 9 + 1, 134) & (np.abs(s.X - c) > hw + 1); s.tones(b, .3 + .5 * r.random() + .1 * ((s.Y - 128 + h) < 2), ramp(*ct)); [s.paint(b & s.rect(a0 + 2 + k * 3, 128 - h + 4 + l * 6, a0 + 3 + k * 3, 128 - h + 6 + l * 6), 'ffd880' if i in (2, 3) else 'fff4d8', .8, .4 if i in (2, 3) else 0) for k in range(2) for l in range(5) if r.random() > .5]
        s.tones(m & (s.Y > 130), .35 + .4 * s.noise(20, 4, 3, seed=564 + i), (ramp('20406a', '3a6a98', '7cb0d0'), ramp('4a3434', '7a5a50', 'a8886c'), ramp('1c3a64', '3a6a9a', 'f4b090'), ramp('10162c', '222c4c', '3c4a74'), ramp('1c6a70', '3a9a98', 'c8ecd8'), ramp('0c0e16', '14161e', '1c1e28'), ramp('84868e', 'a8aab2', 'd0d2d8'))[i])
    x0 = 5 * w; m = (s.X >= x0) & (s.X < x0 + w); r = rnd(570); [s.tones(m & (s.X < x0 + 20), .5 + .45 * np.sin((s.X - x0) * 1.1 + s.Y / 40), ramp('140a12', '2c1420', '4a2232', '6e3448'))]; wall = m & (s.X >= x0 + 20); s.halo(x0 + 52, 60, 60, 'c8a878', .25)
    [s.paint(wall & s.rect(a, b, a + 1.2, b + 1.2), 'd8dce8', f) for a, b, f in zip(r.uniform(x0 + 22, x0 + w - 1, 520), r.uniform(3, 176, 520), r.uniform(.25, .95, 520))]; s.paint(wall & s.disc(x0 + 44, 72, 3.2), 'ffffff', 1, .8); s.solid(m & s.poly([(x0 + 46, 74), (x0 + 49, 72), (x0 + 66, 96), (x0 + 62, 99)]), ramp('8a5a20', 'd8a848', 'ffe090'), 1); s.solid(m & s.curve([(x0 + 60, 95, 1), (x0 + 74, 108, 1.2), (x0 + 92, 122, 1.4)], 13), ramp('6a5a58', 'c0a8a0', 'f0dcd4'), 4); s.solid(m & s.poly([(x0 + 70, 98), (x0 + 90, 104), (x0 + 90, 140), (x0 + 68, 118)]), ramp('08080c', '16161e', '30303c'), 5)
    def who(i, dx, h, col, hair, skin, **k): person(s, i * w + w / 2 + dx, 178, h, ramp(*[_mix('08080c', col, t) if t <= 1 else _mix(col, 'ffffff', t - 1) for t in (.35, .7, 1, 1.25)]), hair=hair, skin=skin, **k)
    who(0, -20, 78, 'e0a838', '7a4c30', 'f0c8a4'); s.solid(s.rect(.5 * w - 9, 146, .5 * w + 5, 155), ramp('c8c0a8', 'f4f0e0', 'ffffff'), 2); who(1, 22, 74, 'b83a3a', '16141a', 'f0ccac', flip=True); [s.solid(s.disc(w * 1.5 - 28 + j * 10, 152 + (j % 2) * 9, 4.4), ramp('b8a880', 'f0e8d0', 'ffffff'), 1) for j in range(4)]; who(2, -20, 76, '5a9a58', '6a4428', 'd8a47c'); who(3, 22, 74, '44588a', 'e0c890', 'f4d4bc', flip=True); who(4, -20, 78, '6a7444', '16141a', 'c08a5c'); s.solid(s.rect(4.5 * w - 30, 116, 4.5 * w - 12, 123), ramp('6a1c1c', 'b83030', 'e86a50'), 2)
    x = 6.5 * w; s.halo(x, 78, 44, 'ffb040', .55); s.paint(s.rect(x - 6, 72, x + 5, 84), '7a3c10'); s.paint(s.rect(x - 5, 73, x + 4, 83), 'ffb030', 1, .5); s.paint(s.rect(x - 1, 73, x, 83), '9a5010'); person(s, x - 18, 178, 60, ramp('16151c', '34323e', '585668', '7c7a8c'), hair='c4c0bc', skin='6e4630'); [s.paint(s.line([(x + a, 178), (x + a + 3, 152)], 2), 'c83a30') for a in (6, 20, 33)]
    [s.paint(s.rect(i * w - 1.4, 0, i * w + 1.4, KH), '080a12') for i in range(1, 7)]; s.paint(s.rect(0, 53, KW, 54.4), 'ffffff', .9, .8); s.add(np.exp(-((s.Y - 53.6) / 9) ** 2), 'ffffff', .28); return s

# ================================================================ 17챕터
def _hs17(s, x, y, h, arms='up', dimk=1.0):
    """맹해성: 갈색 머리, 남색 점퍼, 목의 수건. 앞을 등지고 선 뒷모습. arms: up(천장을 받친다) / out(두 팔을 벌린다)"""
    k = h / 100; P = lambda *p: s.poly([(x + a * k, y - b * k) for a, b in p]); N = ramp('0c1428', '1e2c50', '34487a', '5a72a8', 'a8b8d8')
    s.solid(P((-12, 0), (-2, 0), (0, 46), (-12, 46)) | P((2, 0), (13, 0), (12, 46), (0, 46)), ramp('0a0c14', '1a1e2a', '2e3444'), 3); s.solid(P((-15, 0), (-2, 0), (-3, 6), (-13, 7)) | P((2, 0), (16, 0), (13, 7), (3, 6)), ramp('08080c', '16161e', '2a2a34'), 2)
    if arms == 'up': [(s.solid(s.curve([(x + d * 11 * k, y - 76 * k, 1), (x + d * 24 * k, y - 92 * k, .95), (x + d * 27 * k, y - 112 * k, .8)], 9 * k), N, 3), s.solid(s.ell(x + d * 27 * k, y - 117 * k, 4.6 * k, 5.4 * k), ramp('a87862', 'f0ccb0', 'ffe8d4'), 2)) for d in (-1, 1)]
    else: [(s.solid(s.curve([(x + d * 11 * k, y - 76 * k, 1), (x + d * 28 * k, y - 74 * k, .95), (x + d * 46 * k, y - 80 * k, .8)], 9 * k), N, 3), s.solid(s.ell(x + d * 50 * k, y - 81 * k, 5 * k, 4.4 * k), ramp('a87862', 'f0ccb0', 'ffe8d4'), 2)) for d in (-1, 1)]
    s.solid(P((-15, 40), (15, 40), (17, 60), (17, 76), (9, 83), (-9, 83), (-17, 76), (-17, 60)), N, 5, tex=1.2, seed=3); s.paint(P((-15, 40), (15, 40), (15, 43), (-15, 43)), '0a0e1a', .8); s.solid(P((-9, 78), (9, 78), (10, 85), (-10, 85)) | P((4, 80), (10, 80), (11, 62), (6, 62)), ramp('a8a494', 'e4dfcc', 'fffdf0'), 2)
    s.solid(s.ell(x, y - 93 * k, 9.8 * k, 10.4 * k) | P((-9, 89), (-7, 82), (-3, 86), (1, 81), (4, 86), (8, 82), (9, 89)) | P((-4, 102), (1, 107), (5, 101)), ramp('2c1810', '5a3520', '8a5a38', 'b88454', 'e0b484'), 4, tex=1.6, texs=(3, 5), seed=8, base=.52)
def _dome17(s, x, y, a, b, k=1.0):
    """노란 막"""
    d = np.hypot((s.X - x) / a, (s.Y - y) / b); m = (d < 1) & (s.Y < y); s.add(m * np.clip(1.15 - d, 0, 1), 'ffc040', .34 * k); s.add(m * (np.clip(1 - np.abs(d - .94) / .12, 0, 1) ** 2), 'ffd870', .75 * k); s.paint(m & (d > .985), 'fff4c8', .95 * k, .55 * k); [s.paint(m & (np.abs(d - q) < .004), 'ffe8a0', .5 * k, .2) for q in (.42, .60, .78)]
    for i in range(9): t = np.pi * (i + .5) / 9; s.paint(m & s.line([(x + np.cos(t) * a * .42, y - np.sin(t) * b * .42), (x + np.cos(t) * a, y - np.sin(t) * b)], 1), 'ffe8a0', .32 * k)
def _wetroad(s, y, seed, red=1.0):
    fl = s.Y > y; s.tones(fl, .16 + .42 * s.noise(70, 4, 4, seed=seed) + .12 * (s.noise(9, 2, 2, seed=seed + 1) - .5), ramp('0a0b12', '161822', '262a36', '3c4250')); n = s.noise(24, 1.6, 2, seed=seed + 2); s.paint(fl & (n > .64), 'd83a30', .42 * red); s.paint(fl & (n < .30), '8a9ab8', .28)
def _palace(s, x, base, k, c0='14121a', c1='2a2430'):
    P = lambda *p: s.poly([(x + a * k, base - b * k) for a, b in p]); s.solid(P((-46, 0), (-42, 18), (42, 18), (46, 0)), ramp(c0, c1, '4a4450'), 3); [s.paint(s.rect(x + (a - 4.6) * k, base - 8 * k, x + (a + 4.6) * k, base) | s.ell(x + a * k, base - 8 * k, 4.6 * k, 4.6 * k), '06060a') for a in (-21, 0, 21)]
    for w, b in ((40, 18), (27, 34)): s.paint(P((-w * .8, b), (w * .8, b), (w * .8, b + 7), (-w * .8, b + 7)), '4a2624'); s.solid(P((-w * 1.16, b + 6), (-w * .95, b + 9), (-w * .56, b + 16), (w * .56, b + 16), (w * .95, b + 9), (w * 1.16, b + 6), (w * .9, b + 7), (-w * .9, b + 7)), ramp(c0, c1, '4a4854'), 3)

@key
def red_lampman():
    """불이 다 나간 도시에 노란 불 하나: 계단 꼭대기에서 두 팔로 지붕을 받친 사람"""
    s = Key(601, sun=(0, -.8), rimdir=(0, -1), rimcol='ffe8a0', rimk=.7); s.sky([(0, '07080f'), (70, '1c1420'), (128, '6a2226')]); s.clouds('0a0a12', '4a1e26', 0, 90, 110, 16, .46, 602, .8); r = rnd(603)
    for i, x in enumerate(range(-10, KW, 34)): h = r.uniform(34, 96) * (1.0 if x < 150 or x > 400 else .5); s.solid(s.rect(x, 132 - h, x + r.uniform(26, 36), 134), ramp('0c0c14', '1a1720', '2a222c'), 3, tex=1, seed=604 + i)
    _palace(s, 430, 134, 1.25); _wetroad(s, 132, 605); s.rain(260, 606, 'c0c8dc', (6, 14), .22, .34); x, y = 230, 146
    s.solid(s.poly([(96, 180), (120, 150), (150, 142), (312, 142), (344, 152), (372, 180)]), ramp('1c1c26', '34343f', '565664', '8a8478'), 6, tex=2.4, seed=607); s.paint(s.poly([(182, 180), (192, 150), (268, 150), (280, 180)]), '07070c'); [s.paint(s.line([(183 + i * 1.6, 176 - i * 6), (279 - i * 1.6, 176 - i * 6)], 2), '5a5666', .9) for i in range(5)]
    for i in range(16): a, b, q = r.uniform(92, 376), r.uniform(150, 178), r.uniform(6, 15); (abs(a - 231) > 56) and s.solid(s.poly([(a - q, b), (a - q * .6, b - q * .8), (a + q * .5, b - q * .9), (a + q, b - q * .1), (a + q * .3, b + q * .4)]), ramp('20202a', '40404c', '6a6872', '9a9484'), 3, tex=1.2, seed=608 + i)
    s.halo(x, 80, 260, 'ffb030', .34); _dome17(s, x, 150, 158, 136, 1.0); _hs17(s, x, y, 104, 'up'); [s.halo(x + d * 28, 26, 40, 'fff0b0', .9) for d in (-1, 1)]
    PE = [(212, 178, 46, '8a94a0'), (250, 180, 44, 'b87a4a'), (330, 176, 48, '6a7aa8'), (352, 178, 46, 'a09880'), (374, 175, 47, '8a5a6a'), (396, 178, 48, '7a9a88')]
    for a, b, h, c in PE: person(s, a, b, h, ramp(_mix(c, '000000', .6), _mix(c, '000000', .25), c, _mix(c, 'ffe8a0', .45)), long=True)
    taeha(s, 84, 176, 78, pose='low'); hanryeong(s, 44, 178, 82, pose='pocket', wind=.8)
    c = '0a0b12'; [s.paint(s.curve(L, w), c, a) for L, w, a in (([(520, 96), (490, 60), (462, 98), (456, 150)], 5, 1), ([(536, 96), (560, 56), (584, 92), (590, 150)], 5, 1), ([(524, 100), (506, 78), (490, 116), (486, 160)], 6, 1), ([(534, 100), (552, 78), (566, 116), (568, 160)], 6, 1), ([(528, 94), (516, 44), (540, 40), (548, 140)], 2, .5))]; s.solid(s.ell(528, 98, 26, 12), ramp('07070c', '14161f', '30364a'), 5); s.motes(120, (90, 10, 390, 150), ('ffe8a0', 'fff8d8'), 609, (1, 2), .8); return s

@key
def red_count():
    """세종대로 한복판, 전조등 빛 속으로 들어오는 것. 진짜 다리 여섯, 셀 때마다 하나 더 있는 다리들"""
    s = Key(621, sun=(-.2, -.8), rimdir=(-1, -1), rimcol='b8c8ec', rimk=.65); s.sky([(0, '07080f'), (70, '1c1420'), (126, '7a2426')]); s.clouds('0a0a12', '4a1e26', 0, 90, 110, 16, .46, 622, .8); r = rnd(623)
    for i, x in enumerate(range(-10, KW, 34)): h = r.uniform(40, 112) * (1.0 if x < 120 or x > 430 else .42); s.solid(s.rect(x, 126 - h, x + r.uniform(26, 36), 128), ramp('0c0c14', '1a1720', '2a222c'), 3, tex=1, seed=624 + i)
    _palace(s, 288, 126, 1.2); s.paint(s.rect(262, 34, 314, 126), '04050a'); [s.paint(s.rect(*q), 'ff8a70', 1, .7) for q in ((260, 32, 262, 126), (314, 32, 316, 126), (260, 32, 316, 34))]; s.halo(288, 70, 110, 'ff5040', .4); _wetroad(s, 126, 625); [s.paint(s.poly([(288 + a * 14, 128), (290 + a * 14, 128), (290 + a * 110 + 6, 180), (290 + a * 110 - 4, 180)]) & ((np.clip(s.Y - 126, 0, None) ** .72).astype(int) % 2 == 0), 'd8d4c8', .5) for a in (-1.5, -.5, .5, 1.5)]
    for L in ([(230, 56), (178, -6), (120, 60), (140, 150)], [(350, 56), (404, -10), (456, 58), (436, 152)], [(300, 46), (340, -14), (384, 30), (396, 146)]): [s.paint(s.curve([(a + o, b, w) for (a, b), w in zip(L, (1, .8, .7, .4))], 6), 'a8b8e0', .22) for o in (-5, 0, 5)]
    BLK = ramp('05060a', '0e1018', '1c202e', '3a425c', '8a98c0')
    for L in ([(236, 62), (140, 8), (52, 70), (34, 164)], [(342, 62), (438, 6), (526, 70), (546, 164)], [(248, 70), (184, 28), (128, 96), (146, 176)], [(330, 70), (394, 28), (450, 96), (430, 176)], [(264, 78), (232, 54), (206, 118), (226, 180)], [(314, 78), (346, 54), (372, 118), (352, 180)]): s.solid(s.curve([(a, b, w) for (a, b), w in zip(L, (1.3, 1.0, .85, .35))], 11), BLK, 4, tex=1, seed=626); [s.solid(s.disc(a, b, 7), BLK, 3) for a, b in L[1:3]]
    s.solid(s.ell(288, 66, 86, 30), BLK, 14, tex=3, texs=(9, 5), seed=627); s.solid(s.ell(288, 88, 34, 15), ramp('020204', '08090e', '14161f'), 6); [s.solid(s.poly([(258 + i * 6.6, 82), (263 + i * 6.6, 82), (260 + i * 6.8, 98 + (i % 3) * 5)]), ramp('6a7694', 'b8c4e0', 'ffffff'), 1) for i in range(10)]; [s.paint(s.line([(a, 40 + abs(a - 288) * .10), (a + q, 34 + abs(a - 288) * .10)], 1), 'eaf2ff', .9) for a, q in zip(r.uniform(216, 360, 40), r.uniform(-5, 5, 40))]
    CAR = lambda x, y, k, c: (s.solid(s.poly([(x - 34 * k, y), (x - 34 * k, y - 13 * k), (x - 22 * k, y - 15 * k), (x - 14 * k, y - 26 * k), (x + 13 * k, y - 26 * k), (x + 22 * k, y - 15 * k), (x + 34 * k, y - 12 * k), (x + 34 * k, y)]), ramp(_mix(c, '000000', .75), _mix(c, '000000', .4), c), 4), s.paint(s.poly([(x - 19 * k, y - 15 * k), (x - 12.4 * k, y - 24 * k), (x + 11.6 * k, y - 24 * k), (x + 18.6 * k, y - 15 * k)]), '1a2430'))
    CAR(22, 178, 1.0, '6a2a2a'); CAR(556, 178, 1.0, '3a4a6a'); [s.shaft([(x0, 162), (x0, 170), (x1, 182), (x1, 134)], 'fff0c8', .30, 5) for x0, x1 in ((58, 300), (520, 280))]; [s.halo(x, 166, 26, 'fff4d0', 1.0) for x in (56, 522)]
    s.rain(420, 628, 'c8d2e8', (7, 18), .22, .42); [s.paint(np.abs(np.hypot((s.X - a) / 16, (s.Y - b) / 3.4) - 1) < .14, 'c8d4ec', .7) for a, b in ((146, 176), (430, 176), (226, 179), (352, 179))]; taeha(s, 262, 180, 62, pose='ready'); hanryeong(s, 314, 181, 66, pose='hand', wind=1.6); s.halo(20, 180, 110, 'ffb030', .35); return s

@key
def red_knock():
    """대답: 벽에 그려진 문이 열리고, 하얀 데서 금이 하나 날아온다. 두 사람 앞의 노란 불"""
    s = Key(641, sun=(.8, -.2), rimdir=(1, 0), rimcol='ffffff', rimk=.75); s.rgb[:] = hexc('1c1d26'); r = rnd(642); br = ((s.Y.astype(int) % 26) == 0) | ((s.X + (s.Y // 26) * 37).astype(int) % 74 == 0); s.tones(np.ones((KH, KW), bool), .24 + .5 * s.noise(26, 18, 4, seed=643) + .1 * np.clip((s.X - 200) / 300, 0, 1), ramp('12131a', '1e202a', '30333f', '484c5a')); s.paint(br, '0a0b10', .8); s.paint(np.roll(br, 1, 0), '5a5f6e', .35)
    dry = s.rect(396, 0, 500, 150); s.tones(dry, .55 + .3 * s.noise(30, 20, 3, seed=644), ramp('3c404c', '5a5e6c', '787c8a')); _wetroad(s, 148, 645, .4); s.paint(s.rect(410, 6, 482, 152), '05060a'); s.paint(s.rect(414, 10, 478, 152), 'f6f8fd', 1, .35); s.halo(446, 80, 240, 'e8f0ff', .42); s.shaft([(414, 20), (478, 20), (470, 180), (250, 180)], 'ffffff', .30, 12)
    s.solid(s.poly([(482, 6), (524, -4), (524, 172), (482, 152)]), ramp('05060a', '10121a', '20232e'), 3); s.paint(s.line([(486, 14), (518, 6), (518, 160), (486, 144)], 1) | s.line([(490, 80), (516, 78)], 1), '9aa4bc', .8); s.solid(s.disc(514, 92, 4), ramp('7a5420', 'd8a848', 'ffe8a0'), 2)
    c = '14161f'; X, Y = 446, 152; P = lambda *p: s.poly([(X + a, Y - b) for a, b in p]); s.paint(P((-15, 0), (-18, 50), (-12, 82), (12, 82), (18, 50), (15, 0)), c); s.paint(s.ell(X, Y - 100, 14, 17), c); s.paint(P((-6, 88), (6, 88), (7, 76), (-7, 76)), c); s.paint(s.curve([(X - 10, Y - 74, 1), (X - 34, Y - 80, .85), (X - 62, Y - 86, .6)], 10), c); s.paint(s.curve([(X - 60, Y - 86, 1), (X - 78, Y - 89, .6)], 4), c)
    cx, cy = 230, 172; _dome17(s, cx, 174, 104, 150, .85); s.halo(cx, 96, 170, 'ffb030', .42); _hs17(s, cx, cy, 116, 'out')
    s.paint(s.line([(366, 63), (cx, 78), (20, 92)], 2), 'ffffff', 1, 1.0); s.add(np.exp(-((s.Y - (63 + (366 - s.X) * .084)) / 5) ** 2) * (s.X < 366), 'ffffff', .30); s.halo(cx + 4, 78, 46, 'ffffff', .9)
    for i in range(52): a = r.uniform(0, 6.28); q = r.uniform(20, 128); u, v, w = cx + np.cos(a) * q, 84 + np.sin(a) * q * .66, r.uniform(2, 7); an = r.uniform(0, 6.28); m = s.poly([(u + np.cos(an) * w, v + np.sin(an) * w), (u + np.cos(an + 2.2) * w * .7, v + np.sin(an + 2.2) * w * .7), (u + np.cos(an + 4) * w * .9, v + np.sin(an + 4) * w * .9)]); s.paint(m, 'ffd45a', .95, .55); s.paint(m & (s.Y < v), 'fff4c8', .8, .3)
    taeha(s, 96, 180, 92, pose='low'); hanryeong(s, 40, 181, 97, pose='pocket', wind=.7); return s

@key
def red_screen():
    """새벽 5시 36분: 도시의 모든 화면에서 같은 사람이 잔을 든다. 광장의 빈 동그라미"""
    s = Key(661, sun=(-.3, -.8), rimdir=(-1, -1), rimcol='f4ecdc', rimk=.5); s.sky([(0, '3c526a'), (70, '7e94a6'), (128, 'd4d4c8')]); s.clouds('5a7086', 'b8c4ca', 0, 70, 130, 14, .5, 662, .7); r = rnd(663); s.stars(24, 40, 664)
    for i, x in enumerate((-8, 30, 408, 446, 486, 524, 556)): h = r.uniform(58, 118); m = s.rect(x, 130 - h, x + 36, 132); s.solid(m, ramp('4a5c6a', '6a7c8a', '8e9ea8'), 4, tex=1, seed=665 + i); s.paint(m & (s.Y.astype(int) % 8 == 0), '3e4e5c', .5)
    t = s.rect(462, 0, 482, 128); s.tones(t, .9 - .5 * (s.X - 462) / 20, ramp('8a98a8', 'b4c0cc', 'dce4ea', 'f8fafc')); [s.paint(t & (np.abs(s.Y - y) < .7), '8a9aac', .7) for y in range(6, 128, 9)]
    s.solid(s.rect(74, 0, 402, 134), ramp('2a3642', '42525f', '5c6e7c'), 4); x0, y0, x1, y1 = 88, 8, 388, 118; s.paint(s.rect(x0 - 4, y0 - 4, x1 + 4, y1 + 4), '10151b'); m = s.rect(x0, y0, x1, y1); L = lambda q, c, a=1.0: s.paint(q & m, c, a); L(m, 'b4a994'); L(m & (s.Y > 78), '8c806e'); [L(s.rect(x, y0, x + 1.4, 78), '9c917e') for x in range(96, 388, 22)]; [L(s.ell(x, 30, 8, 13) & ~s.ell(x, 30, 6, 11), 'd8b878') for x in (118, 162, 316, 360)]
    cx = 238; L(s.poly([(cx - 40, 8), (cx + 40, 8), (cx + 22, 21), (cx - 22, 21)]), 'b8924c'); [L(s.disc(cx + a, 23 - abs(a) * .12, 3), 'fff0b8') for a in range(-36, 37, 9)]; L(s.ell(cx, 98, 116, 20), 'e0d8c8'); L(s.ell(cx, 102, 116, 20) & ~s.ell(cx, 98, 116, 20), '6e6456')
    for a, c, h in ((-112, '2c2c3a', '8a8a94'), (-70, '5a4030', '4a3a30'), (74, '2a3a4c', 'c8a878'), (116, '40303c', '3a2a2a')): L(s.poly([(cx + a - 13, 100), (cx + a - 11, 72), (cx + a - 5, 64), (cx + a + 5, 64), (cx + a + 11, 72), (cx + a + 13, 100)]), c); L(s.ell(cx + a, 55, 7, 8.4), 'd8b8a0'); L(s.ell(cx + a, 51, 8, 6.4), h); L(s.rect(cx + a - 12, 42, cx + a + 12, 64), 'b4a994', .55)
    L(s.poly([(cx - 24, 106), (cx - 21, 72), (cx - 11, 63), (cx + 11, 63), (cx + 21, 72), (cx + 24, 106)]), '14141b'); L(s.poly([(cx - 6, 63), (cx, 76), (cx + 6, 63)]), 'f4f0ec'); L(s.rect(cx - 5, 56, cx + 5, 66), 'f0d8cc'); L(s.ell(cx, 37, 17, 13.4) & (s.Y < 42) | s.poly([(cx - 16, 32), (cx - 9, 36), (cx - 10, 54), (cx - 16, 60), (cx - 18.4, 46)]) | s.poly([(cx + 16, 32), (cx + 9, 36), (cx + 10, 54), (cx + 16, 59), (cx + 18.4, 46)]), '7c7f98'); L(s.ell(cx, 46, 12.4, 15), 'f4d8ca'); HR = 'ffffff'; L(s.ell(cx, 36, 15.4, 12) & (s.Y < 41), HR); L(s.poly([(cx - 15, 34), (cx - 9, 38), (cx - 11, 52), (cx - 15.6, 58), (cx - 17, 46)]) | s.poly([(cx + 15, 34), (cx + 9, 38), (cx + 11, 52), (cx + 15.6, 57), (cx + 17, 46)]), HR); [L(s.poly([(cx + a, 34), (cx + a + 6, 34), (cx + a + 2, 43)]), HR) for a in (-12, -6, 0, 6)]; [L(s.line([(cx + a, 40), (cx + a + 3, 30)], 1), 'b4b8cc') for a in (-9, -3, 3, 9)]
    [L(s.ell(cx + d * 5.2, 47, 2.6, 1.9), '08080e') or L(s.rect(cx + d * 5.2 - 1, 46, cx + d * 5.2, 47), 'ffffff') or L(s.line([(cx + d * 2.6, 45), (cx + d * 5.4, 44), (cx + d * 8.2, 45.4)], 1), '3a3038') for d in (-1, 1)]; L(s.line([(cx - 4.4, 54), (cx, 56), (cx + 5, 53)], 1), 'b0564e'); L(s.curve([(cx + 18, 78, 1), (cx + 36, 72, .95), (cx + 41, 58, .8)], 9), '14141b'); L(s.ell(cx + 41, 54, 4, 5), 'f4d8ca'); L(s.poly([(cx + 34, 40), (cx + 53, 40), (cx + 50, 51), (cx + 37, 51)]), 'ffffff'); L(s.rect(cx + 34, 40, cx + 53, 41.4), 'c8903c'); L(s.line([(cx + 53, 43), (cx + 57, 45), (cx + 51, 49)], 1), 'd8d0c4'); [L(s.line([(cx + 44 + np.cos(t) * 13, 42 + np.sin(t) * 11), (cx + 44 + np.cos(t) * 18, 42 + np.sin(t) * 15)], 1), 'e0a83c') for t in (-2.4, -1.6, -.8, 0)]
    L(s.rect(x0, 101, x1, 116), 'd01e1c'); [L(s.rect(x0 + 12 + i * 13.6 + (i > 11) * 6, 105, x0 + 22 + i * 13.6 + (i > 11) * 6, 112), 'ffffff') for i in range(20)]; s.halo(cx, 66, 250, 'f4eee0', .05)
    fl = s.Y > 130; s.tones(fl, .42 + .34 * s.noise(70, 4, 4, seed=670), ramp('4a5862', '6a7a84', '92a0a6', 'c0c8c8')); s.paint(fl & (s.noise(24, 1.6, 2, seed=671) > .62), 'ece8e0', .55); s.paint(s.ell(cx + 16, 170, 108, 13), 'c0c8c8', .35)
    CO = ('8a94a0', 'b87a4a', '6a7aa8', 'a09880', '8a5a6a', '7a9a88')
    for i, (a, b, h) in enumerate([(14, 172, 52), (44, 179, 56), (74, 168, 48), (104, 180, 56), (128, 166, 46), (352, 166, 46), (378, 180, 56), (406, 169, 49), (436, 179, 56), (466, 170, 50), (498, 180, 56), (528, 170, 50), (560, 178, 55)]): c = CO[i % 6]; person(s, a, b, h, ramp(_mix(c, '000000', .5), _mix(c, '000000', .2), c, _mix(c, 'ffffff', .35)), hair=('1c1a20', '3a2a22', '26262e')[i % 3], long=True)
    taeha(s, 196, 177, 76, pose='low'); hanryeong(s, 272, 178, 82, pose='pocket', wind=.6); return s


# ================================================================ 18챕터
def _bolt18(s, pts, w=2.0, a=1.0): s.paint(s.curve(pts, w + 5), '7aa8ff', .22 * a); s.paint(s.curve(pts, w), 'ffffff', a, .9 * a)
def _zig18(r, x0, y0, x1, y1, n=8, q=9): return [(x0 + (x1 - x0) * i / n + (0 if i in (0, n) else r.uniform(-q, q)), y0 + (y1 - y0) * i / n, 1) for i in range(n + 1)]
def _hanj18(s, x, y, h):
    person(s, x, y, h, ramp('0c1226', '1c2a50', '2c4074', '4a62a0'), hair='a8a8b0', skin='e6c6ac'); k = h / 100; s.paint(s.poly([(x - 3 * k, y - 82 * k), (x + 3 * k, y - 82 * k), (x + 4 * k, y - 56 * k), (x, y - 50 * k), (x - 4 * k, y - 56 * k)]), '8a3a3c')

@key
def hunt_thunder():
    """주인을 놓친 번개가 구름에서 상체를 내민다. 그 밑의 나룻배 한 척, 물가의 주인"""
    s = Key(701, sun=(0, -.2), rimdir=(0, -1), rimcol='dce8ff', rimk=.8); s.sky([(0, '050914'), (70, '14213c'), (128, '2e4568')]); s.clouds('0c1428', '3c5684', 0, 86, 120, 18, .40, 702, .95); r = rnd(703); X, Y = 300, 66
    for i, x in enumerate(range(-10, KW, 30)): h = r.uniform(12, 34); s.solid(s.rect(x, 128 - h, x + 28, 130), ramp('0a1222', '14203a', '223252'), 3, seed=704 + i); [s.paint(s.rect(a, b, a + 1.6, b + 2), 'ffd890', .8, .4) for a, b in zip(r.uniform(x + 2, x + 25, 4), r.uniform(130 - h, 126, 4))]
    s.halo(X, Y, 260, '8ab4ff', .55); W5 = ramp('5a86d8', '9cc0ff', 'd4e4ff', 'ffffff', 'ffffff'); n = s.noise(8, 8, 3, seed=705)
    s.tones((s.ell(X + 130, 26, 170, 32, -4) | s.ell(X - 110, 24, 120, 26, 6)) & (n > .36), .35 + .6 * n, W5, glow=.3)
    for a in np.linspace(0, 6.2, 40): q = r.uniform(84, 132); s.paint(s.poly([(X + np.cos(a - .09) * 58, Y + np.sin(a - .09) * 40), (X + np.cos(a) * q, Y + np.sin(a) * q * .62), (X + np.cos(a + .09) * 58, Y + np.sin(a + .09) * 40)]), ('b8d0ff', 'eaf2ff')[int(a * 10) % 2], .95, .3)
    for d in (-1, 1):
        L = [(X + d * 62, 74, 1.1), (X + d * 120, 72, 1.0), (X + d * 150, 104, .9), (X + d * 138, 138, .8)]; s.solid(s.curve(L, 30), W5, 8, tex=2, texs=(5, 7), seed=706); s.solid(s.ell(X + d * 138, 142, 25, 11), W5, 6, tex=1.4, seed=707); [s.solid(s.poly([(X + d * 138 + a - 4, 144), (X + d * 138 + a + 4, 144), (X + d * 138 + a * 1.4, 160)]), ramp('9cc0ff', 'ffffff'), 1) for a in (-17, -6, 6, 17)]
        [_bolt18(s, _zig18(r, X + d * 138 + a, 156, X + d * 138 + a * 3.4, 178, 5, 3), 1.6) for a in (-14, 0, 14)]; s.paint(s.ell(X + d * 138, 158, 62, 6), 'dce8ff', .5, .3)
        s.solid(s.poly([(X + d * 48, Y - 22), (X + d * 66, Y - 70), (X + d * 18, Y - 42)]), W5, 5); s.paint(s.poly([(X + d * 46, Y - 30), (X + d * 58, Y - 58), (X + d * 28, Y - 42)]), '5a86d8')
    s.solid(s.ell(X, Y, 60, 43), W5, 18, tex=2, texs=(5, 5), seed=708, base=.6); s.solid(s.ell(X, Y + 20, 36, 23), W5, 9, base=.66)
    for d in (-1, 1): s.paint(s.poly([(X + d * 8, Y + 2), (X + d * 45, Y - 19), (X + d * 41, Y + 5), (X + d * 20, Y + 10)]), '081028'); s.paint(s.poly([(X + d * 13, Y + 2), (X + d * 40, Y - 12), (X + d * 36, Y + 3), (X + d * 21, Y + 7)]), '3a7aff', 1, .9); s.paint(s.rect(X + d * 26 - 1.4, Y - 7, X + d * 26 + 1.4, Y + 5), 'ffffff', 1, 1); s.halo(X + d * 26, Y, 30, '5a9aff', .4); s.paint(s.line([(X + d * 6, Y - 6), (X + d * 48, Y - 27)], 3), '9cc0ff')
    s.paint(s.poly([(X - 6, Y + 13), (X + 6, Y + 13), (X, Y + 19)]), '1c3a7a'); s.paint(s.poly([(X - 33, Y + 21), (X, Y + 25), (X + 33, Y + 21), (X + 23, Y + 40), (X, Y + 47), (X - 23, Y + 40)]), '050a1c'); [s.paint(s.poly([(X + a - 3, Y + 23), (X + a + 3, Y + 23), (X + a, Y + 23 + q)]), 'ffffff') for a, q in ((-27, 13), (-18, 7), (-9, 6), (0, 6), (9, 6), (18, 7), (27, 13))]; [s.paint(s.poly([(X + a - 3, Y + 43 - abs(a) * .2), (X + a + 3, Y + 43 - abs(a) * .2), (X + a, Y + 34)]), 'ffffff') for a in (-14, -5, 5, 14)]
    [_bolt18(s, _zig18(r, x0, 6, x1, 136, 9, 10), 2.0) for x0, x1 in ((96, 60), (494, 540), (170, 148))]; s.water(134, '060c1c', '1c2e50', 'cfe0ff', mirror=.4, wob=6); x, y = X, 158
    s.solid(s.poly([(x - 58, y - 5), (x + 58, y - 7), (x + 46, y + 10), (x - 46, y + 11)]), ramp('3a2014', '6e4026', 'a86c40', 'dca870'), 5, tex=1.2, texs=(20, 2), seed=709); s.paint(s.line([(x - 58, y - 5), (x + 58, y - 7)], 2), 'e8c08a'); CO = ('8a4a4a', '4a5a8a', 'b8904a', '5a7a5a', '8a6a8a')
    [person(s, x - 46 + i * 10, y - 3, 23, ramp(_mix(CO[i % 5], '000000', .5), CO[i % 5], _mix(CO[i % 5], 'ffffff', .4)), hair=('1c1a20', '3a2a22', '5a4030')[i % 3]) for i in range(10)]; [s.paint(s.rect(a, y - 17, a + 1.4, y - 5), 'dfe8f4') for a in range(x - 54, x + 56, 12)]; s.paint(s.line([(x - 54, y - 16), (x + 56, y - 18)], 1), 'ffffff')
    s.solid(s.poly([(0, 180), (0, 158), (90, 156), (190, 170), (204, 180)]), ramp('141a28', '2a3448', '48566e', '7a8aa4'), 5, tex=3, texs=(5, 3), seed=710); person(s, 104, 168, 78, ramp('0c0d14', '1e2028', '343844', '5a6274'), hair='1c1c22', skin='e6c6ac', long=True); [_bolt18(s, _zig18(r, 104 + a, 112, 104 + b, 150, 5, 4), 1.2, .9) for a, b in ((-18, -30), (18, 34), (10, 16))]
    taeha(s, 52, 174, 74, pose='ready'); hanryeong(s, 492, 160, 72, flip=True, pose='hand', wind=2.0); s.paint(s.ell(492, 162, 26, 3), 'dce8ff', .8, .4); s.rain(120, 711, 'c8d8f4', (6, 14), .2, .3); return s

@key
def hunt_twin():
    """같은 얼굴이 둘. 하얀 의자의 종이는 웃고, 두 걸음 옆의 사람은 웃지 않는다"""
    s = Key(721, sun=(-.1, -.9), rimdir=(0, -1), rimcol='f4faf6', rimk=.6); s.rgb[:] = hexc('141c1b'); r = rnd(722); n = s.noise(18, 16, 3, seed=723)
    for x0, x1 in ((0, 78), (84, 156), (420, 492), (498, 576)):
        s.paint(s.rect(x0, 10, x1, 150), '0a1010'); s.solid(s.rect(x0, 6, x1, 11) | s.rect(x0, 10, x0 + 3, 152) | s.rect(x1 - 3, 10, x1, 152), ramp('1c2625', '34423f', '566662'), 2)
        for y in range(38, 152, 28):
            s.paint(s.rect(x0, y, x1, y + 3), '4a5a56'); x = x0 + 5
            while x < x1 - 9: w, h = r.uniform(5, 11), r.uniform(9, 21); c = ('8a744e', '6a503a', '46545f', '9a9480', '5e3a36', '3a5246', 'a8909a')[int(r.integers(7))]; s.solid(s.rect(x, y - h, x + w, y), ramp(_mix(c, '000000', .65), _mix(c, '000000', .4), _mix(c, '000000', .12)), 2, rim=.2); s.paint(s.rect(x + w * .4, y + 1, x + w * .4 + 3, y + 7), 'f0ead8', .85); x += w + r.uniform(1, 4)
    fl = s.Y > 150; s.tones(fl, .22 + .4 * s.noise(50, 4, 3, seed=724), ramp('101716', '1e2928', '34423f', '566662')); X = 262; d = np.hypot((s.X - X) / 180, (s.Y - 80) / 96); s.tones((n + .95 - d * .7 > .88) & (np.abs(s.X - X) > 54), .5 + .5 * n, ramp('b8c0c0', 'dfe4e2', 'f8faf8', 'ffffff')); s.shaft([(X - 40, 0), (X + 40, 0), (X + 150, 180), (X - 150, 180)], 'f0faf4', .22, 9)
    WD = ramp('5e564a', '948a78', 'c8beaa', 'ece6d8'); s.solid(s.poly([(X - 62, 176), (X - 60, 70), (X - 44, 28), (X, 6), (X + 44, 28), (X + 60, 70), (X + 62, 176)]), WD, 8, tex=1, texs=(4, 20), seed=725); s.paint(np.abs(s.X - X) < 0, 'ffffff'); [s.paint(s.line([(X - 40 + i * 13.4, 150), (X - 34 + i * 11.4, 34)], 1), '8a806e', .7) for i in range(7)]; s.paint(s.line([(X - 60, 70), (X - 44, 28), (X, 6), (X + 44, 28), (X + 60, 70)], 2), 'd8b050', 1, .2)
    PP = ramp('9aa4b0', 'c8ced4', 'eceff0', 'ffffff', 'ffffff'); s.solid(s.poly([(X - 40, 178), (X - 42, 104), (X - 24, 90), (X + 24, 90), (X + 42, 104), (X + 44, 178)]), PP, 7, base=.62); s.solid(s.poly([(X - 38, 142), (X + 74, 138), (X + 92, 150), (X + 88, 178), (X + 66, 178), (X + 62, 160), (X - 36, 168)]), PP, 5, base=.58); LN = '7a8496'
    [s.paint(s.line(L, 1), LN, .85) for L in ([(X - 24, 90), (X, 132), (X + 24, 90)], [(X, 132), (X - 2, 176)], [(X - 42, 104), (X - 10, 150)], [(X + 42, 104), (X + 12, 150)], [(X - 34, 146), (X + 78, 142)])]
    for q, L in ((-1, [(X - 38, 108, 1), (X - 66, 130, 1), (X - 88, 98, .8)]), (1, [(X + 38, 108, 1), (X + 56, 132, 1), (X + 34, 146, .8)])): s.solid(s.curve(L, 17), PP, 4, base=.6)
    s.solid(s.ell(X - 90, 90, 7, 6), PP, 2, base=.7); s.solid(s.poly([(X - 108, 72), (X - 80, 72), (X - 84, 88), (X - 104, 88)]), PP, 3, base=.75); s.paint(s.rect(X - 108, 71, X - 80, 73), 'd8b050'); s.paint(s.line([(X - 102, 78), (X - 88, 78)], 1), LN); s.solid(s.ell(X + 32, 147, 8, 5), PP, 2, base=.7)
    s.solid(s.rect(X - 8, 78, X + 8, 94), ramp('c8b8ac', 'f0e4d8', 'ffffff'), 2); s.solid(s.ell(X, 58, 22, 27), ramp('d8c4b4', 'f8ece0', 'fffaf4'), 7, base=.62); s.solid(s.ell(X, 40, 27, 21) & (s.Y < 48), PP, 7, base=.72); [s.solid(s.poly([(X + a, b) for a, b in L]), PP, 2, base=.68, line=.25) for L in ([(-26, 38), (-14, 44), (-19, 66), (-27, 82), (-31, 56)], [(26, 38), (14, 44), (19, 66), (27, 80), (31, 56)], [(-20, 36), (-7, 34), (-15, 58)], [(-8, 34), (8, 34), (0, 56)], [(6, 34), (20, 36), (15, 57)])]
    [s.paint(s.ell(X + q * 9, 62, 4.4, 3), '0a0a12') or s.paint(s.line([(X + q * 4, 58), (X + q * 14, 58)], 1), '3a3440') for q in (-1, 1)]; s.paint(s.curve([(X - 13, 71, .7), (X - 5, 76, 1), (X + 5, 76, 1), (X + 13, 71, .7)], 2), 'b8484a'); [s.paint(s.line(L, 1), LN, .55) for L in ([(X, 20), (X, 88)], [(X - 23, 66), (X + 23, 64)])]
    H = hexc('ffffff')
    for a, b in ((160, 132), (196, 26), (376, 30), (352, 164), (146, 58), (404, 118)): s.solid(s.ell(a, b, 8, 6), PP, 2, base=.8); [s.solid(s.curve([(a + q, b - 3, 1), (a + q * 1.8, b - 15, .8)], 3.4), PP, 1, base=.8, line=.15) for q in (-5.4, -1.8, 1.8, 5.4)]
    for i in range(56): a, b, q, t = r.uniform(90, 480), r.uniform(4, 176), r.uniform(3, 9), r.uniform(0, 6); abs(a - X) > 70 and s.paint(s.poly([(a + np.cos(t) * q, b + np.sin(t) * q), (a + np.cos(t + 1.6) * q, b + np.sin(t + 1.6) * q * .6), (a + np.cos(t + 3.1) * q, b + np.sin(t + 3.1) * q)]), ('ffffff', 'dfe6ea')[i % 2], .95, .1)
    hanryeong(s, 426, 180, 128, flip=True, pose='pocket', wind=.7); taeha(s, 98, 181, 104, pose='low'); _hanj18(s, 34, 181, 92); s.solid(s.curve([(44, 132, 1), (62, 140, 1), (78, 128, .9)], 8), ramp('4a1210', '8a2a22', 'c84a3c', 'f0806a'), 3); s.solid(s.poly([(78, 124), (92, 120), (93, 130), (80, 134)]), ramp('6a4a14', 'c89a38', 'ffe090'), 2); s.paint(s.poly([(93, 121), (170, 96), (178, 122), (94, 130)]) & (s.noise(12, 3, 2, seed=726) > .34), 'dff4f8', .7, .15); return s

@key
def hunt_reel():
    """41초째. 영사기의 빛 속에서 하얀 방이 열리고, 천장으로 올라가는 손 하나"""
    s = Key(741, sun=(-.9, -.3), rimdir=(-1, 0), rimcol='fff4d8', rimk=.9); s.rgb[:] = hexc('0c1110'); r = rnd(742); s.tones(s.Y < 150, .1 + .3 * s.noise(40, 20, 3, seed=743), ramp('0a0f0e', '121a18', '1c2624')); s.tones(s.Y >= 150, .15 + .4 * s.noise(60, 4, 3, seed=744), ramp('080c0b', '121917', '222c29')); x0, y0, x1, y1 = 26, 8, 300, 142; m = s.rect(x0, y0, x1, y1); s.halo(163, 74, 230, 'fff0d0', .30)
    L = lambda q, c, a=1.0, g=0: s.paint(q & m, c, a, g); s.tones(m, .86 - .24 * np.hypot((s.X - 163) / 170, (s.Y - 74) / 90) + .06 * s.noise(3, 3, 1, seed=745), ramp('a89c84', 'ccc0a6', 'e8dec6', 'faf4e2'), glow=.18); L(s.poly([(26, 8), (300, 8), (258, 40), (68, 40)]), 'b8ac92', .75); [L(s.line([(x, 40), (x, 104)], 1), 'a89c84', .8) for x in range(70, 260, 13)]; L(s.poly([(26, 142), (300, 142), (258, 104), (68, 104)]), 'c0b498', .7); [L(s.line([(163 + (a - 163) * .45, 8 + 0), (163 + (a - 163) * .3 , 40)], 1), 'a89c84', .8) for a in (26, 90, 236, 300)]
    L(s.ell(163, 116, 92, 17), 'fffcf0'); L(s.ell(163, 121, 92, 17) & ~s.ell(163, 116, 92, 17), '9a8e76'); INK = ramp('2a2620', '484238', '6e6656', '9a907c')
    for a, k in ((78, 1), (110, .8), (216, .8), (250, 1)): s.solid(m & s.poly([(a - 13 * k, 122), (a - 12 * k, 88), (a, 78), (a + 12 * k, 88), (a + 13 * k, 122)]), ramp('6a6252', '8a806c', 'a89c86'), 4, rim=0); s.solid(m & s.ell(a, 70, 8 * k, 9 * k), ramp('6a6252', '8a806c', 'a89c86'), 3, rim=0)
    cx = 163; s.solid(m & s.poly([(cx - 21, 122), (cx - 19, 82), (cx - 9, 72), (cx + 9, 72), (cx + 19, 82), (cx + 21, 122)]), INK, 5, rim=0); L(s.poly([(cx - 6, 72), (cx + 6, 72), (cx, 90)]), 'f4ecd8'); s.solid(m & s.curve([(cx + 16, 84, 1), (cx + 34, 66, .9), (cx + 40, 34, .75)], 11), INK, 4, rim=0); L(s.ell(cx, 56, 13, 16), 'f8eedc'); L((s.ell(cx, 47, 16, 13) & (s.Y < 52)) | s.poly([(cx - 16, 46), (cx - 10, 50), (cx - 12, 68), (cx - 17, 72)]) | s.poly([(cx + 16, 46), (cx + 10, 50), (cx + 12, 68), (cx + 17, 72)]), 'ffffff'); [L(s.line([(cx + a, 38), (cx + a + 2, 51)], 1), 'b0a892') for a in (-10, -4, 2, 8)]; [L(s.ell(cx + q * 5, 58, 2.4, 1.6), '1c1812') for q in (-1, 1)]; L(s.line([(cx - 4, 66), (cx + 4, 66)], 1), '8a6a58')
    L(s.ell(cx + 41, 29, 5, 5.6), 'f8eedc'); [L(s.line([(cx + 38 + i * 2.2, 25), (cx + 36 + i * 3, 15)], 1), 'f8eedc') for i in range(4)]; L(s.rect(cx + 14, 8, cx + 74, 14), '3a342a'); [L(s.ell(cx + 26 + i * 30, 13, 6, 5), '1c1812') or L(s.ell(cx + 26 + i * 30, 15, 4, 3), 'd8c8b0') for i in range(2)]; [L(s.line([(cx + 40 + a * .2, 16), (cx + 34 + a, 9)], 1), 'ffffff', .9, .5) for a in (-8, 0, 8, 16)]
    [L(s.rect(x, y0, x + 1, y1), c, a) for x, c, a in ((60, '6a6252', .5), (141, 'ffffff', .6), (232, '6a6252', .4), (288, 'ffffff', .5))]; [L(s.rect(a, b, a + 2, b + 2), '3a342a', .7) for a, b in zip(r.uniform(x0, x1, 24), r.uniform(y0, y1, 24))]; L(s.poly([(262, 142), (300, 116), (300, 142)]) & (s.noise(10, 8, 3, seed=746) > .4), 'ffffff', .95, .4); s.paint((s.rect(x0 - 2, y0 - 2, x1 + 2, y1 + 2) & ~m), 'fffaf0', .5, .3)
    s.shaft([(452, 74), (452, 82), (302, 142), (302, 8)], 'fff4d8', .34, 4); s.motes(170, (306, 16, 446, 134), ('fffaf0', 'ffe8b0'), 747, (1, 2), .6); M = ramp('0c1012', '1e262a', '3a464c', '66757c', 'a4b2b8')
    s.solid(s.rect(462, 62, 520, 116), M, 6); s.solid(s.poly([(446, 70), (464, 68), (464, 90), (446, 86)]), M, 3); s.halo(448, 78, 40, 'fffaf0', 1.0); [(s.solid(s.disc(x, y, 25), M, 4), s.paint(s.disc(x, y, 21), '0c1012'), [s.solid(s.disc(x + 13 * np.cos(a), y + 13 * np.sin(a), 5), M, 2) for a in (.4, 2.5, 4.6)], s.solid(s.disc(x, y, 5), M, 2)) for x, y in ((468, 36), (520, 46))]; s.solid(s.poly([(440, 116), (548, 116), (548, 124), (440, 124)]), ramp('2a2014', '5a4630', '8a7050'), 3); [s.solid(s.rect(x, 124, x + 6, 180), ramp('1c150c', '40301e', '6a5236'), 2) for x in (450, 534)]
    _hanj18(s, 554, 182, 116); s.solid(s.curve([(546, 104, 1), (532, 112, 1), (522, 98, .8)], 10), ramp('0c1226', '1c2a50', '2c4074', '4a62a0'), 3); s.solid(s.rect(519, 86, 524, 100), ramp('6a4a14', 'c89a38', 'ffe090'), 1); taeha(s, 344, 184, 104, pose='low'); hanryeong(s, 398, 184, 109, pose='pocket', wind=.3); return s

@key
def hunt_clap():
    """아침 8시 40분의 로비: 사람들이 손을 비우고 박수를 친다. 문 앞에 멈춰 선 한 사람"""
    s = Key(761, sun=(0, -.9), rimdir=(0, -1), rimcol='fff4d4', rimk=.8); s.rgb[:] = hexc('b8ac96'); r = rnd(762); s.tones(s.Y < 112, .55 + .2 * s.noise(60, 30, 3, seed=763), ramp('8a8270', 'b4aa94', 'd4cab4', 'ece4d0')); g = s.rect(130, 0, 446, 104); s.tones(g, s.Y / 120, ramp('8ab4d0', 'b0ccd8', 'd8e0d8', 'f8ecd0'), glow=.12)
    for i, x in enumerate(range(132, 446, 27)): h = r.uniform(14, 40); s.paint(g & s.rect(x, 98 - h, x + 24, 104), ('9aa8ae', 'aab4b4')[i % 2])
    t = g & s.rect(372, 0, 392, 98); s.tones(t, .95 - .4 * (s.X - 372) / 20, ramp('b4c0cc', 'dce4ea', 'ffffff')); [s.paint(g & s.rect(x, 0, x + 3, 104), '5a6a76') for x in range(130, 450, 45)]; s.paint(g & s.rect(130, 50, 446, 53), '5a6a76'); s.solid(s.rect(128, 100, 448, 106), ramp('4a5660', '7a8890', 'a8b4b8'), 2); s.halo(288, 60, 260, 'fff4d8', .42); s.solid(s.rect(222, 4, 354, 24), ramp('1c2f52', '2f4a7a', '4a6aa4'), 3); [s.paint(s.rect(236 + i * 13, 10, 245 + i * 13, 18), 'f4ecd8') for i in range(8)]
    [s.solid(s.rect(x, 0, x + 26, 150), ramp('8a8270', 'b8ae98', 'dcd4c0', 'f4eedc'), 9) for x in (78, 470)]; fl = s.Y > 106; dd = np.maximum(s.Y - 100, 1); s.tones(fl, .46 + .22 * ((np.floor((s.X - 288) / dd * 2.2) + np.floor(260 / dd)) % 2) + .1 * s.noise(40, 4, 3, seed=764), ramp('7a705e', '9c917c', 'c0b59c', 'dcd2b8', 'f0e8d0')); s.shaft([(170, 104), (406, 104), (520, 180), (56, 180)], 'fff8e0', .30, 8); s.paint(s.ell(288, 176, 34, 5), '5a5244', .6)
    CO = ('34466c', '5a6a7a', 'c8c4bc', '6a5a50', '8a4a44', '4a5a50', 'b89858', '5a4a6a'); HR = ('1c1a20', '3a2a22', '26262e', '5a4030', '8a8a8e')
    def clap(x, y, h, i, d):
        c = CO[i % 8]; k = h / 100; rp = ramp(_mix(c, '000000', .5), _mix(c, '000000', .2), c, _mix(c, 'ffffff', .35)); person(s, x, y, h, rp, hair=HR[i % 5], skin=('e6c6ac', 'f0d4bc', 'd8b090')[i % 3]); sk = ramp('b08870', 'ecc8ac', 'ffe8d4'); s.solid(s.ell(x, y - 88 * k, 7.2 * k, 7.6 * k), ramp('c09878', ('e6c6ac', 'f0d4bc', 'd8b090')[i % 3], 'ffecd8'), 2, line=.15); [s.paint(s.rect(x + q * 3 * k - .8, y - 89.5 * k, x + q * 3 * k + .8, y - 87 * k), '2a2026') for q in (-1, 1)]; s.paint(s.rect(x - 1.8 * k, y - 84 * k, x + 1.8 * k, y - 83 * k), 'a8605a')
        [s.solid(s.curve([(x + q * 14 * k, y - 74 * k, 1), (x + q * 17 * k, y - 60 * k, 1), (x + (q * 3 + d * 3) * k, y - 66 * k, .8)], 8 * k), rp, 2) for q in (-1, 1)]; s.solid(s.ell(x + d * 3 * k, y - 69 * k, 4.6 * k, 6 * k), sk, 2); [s.paint(s.line([(x + d * 3 * k + a * k, y - 73 * k), (x + d * 3 * k + a * 1.7 * k, y - 78 * k)], 1), 'fffaf0', .95, .4) for a in (-7, 7)]
    for i, x in enumerate(range(150, 440, 21)): abs(x - 288) > 16 and clap(x, 126 + (i % 2) * 2, 42, i, 1 if x < 288 else -1)
    for i, x in enumerate((120, 152, 186, 218, 358, 392, 424, 458)): clap(x, 146 + (i % 2) * 3, 62, i + 3, 1 if x < 288 else -1)
    for i, x in enumerate((28, 78, 132, 184, 392, 446, 500, 550)): clap(x, 184, 92, i + 6, 1 if x < 288 else -1)
    taeha(s, 288, 183, 122, pose='low'); s.solid(s.poly([(222, 176), (238, 174), (239, 184), (223, 186)]), ramp('5a3a24', '8a5c3a', 'b88454'), 2); return s

def _birch19(s, x, w, y1, seed, hz=0.0):
    r = rnd(seed); s.solid(s.poly([(x - w / 2, y1), (x - w * .4, -4), (x + w * .4, -4), (x + w / 2, y1)]), ramp(*[_mix(c, '3a5878', hz) for c in ('5a6a7a', '98a8b4', 'd4dee4', 'f8fbfc')]), max(2, int(w * .4)), base=.55); [s.paint(s.rect(x - w / 2, y, x - w / 2 + w * r.uniform(.3, .9), y + r.uniform(1, 3)), _mix('1a202c', '3a5878', hz), .9) for y in r.uniform(0, y1, int(y1 / 11))]
def _cap19(s, x, y, h):
    """베러티의 귀 덮는 털모자"""
    k = h / 100; F = ramp('4a3a2e', '7a6450', 'a48a70', 'd0b898'); s.solid(s.ell(x, y - 96 * k, 11 * k, 8.4 * k) & (s.Y < y - 92 * k), F, 3, tex=2, texs=(3, 3), seed=3); [s.solid(s.ell(x + q * 9.4 * k, y - 87 * k, 3.6 * k, 8 * k), F, 2, tex=2, texs=(3, 3), seed=4) for q in (-1, 1)]; s.solid(s.rect(x - 11 * k, y - 95 * k, x + 11 * k, y - 91 * k), ramp('8a7860', 'c4b090', 'ece0c4'), 2)
def _ver19(s, x, y, h, **kw): person(s, x, y, h, ramp('22252c', '474c56', '6c727e', 'a0a8b4'), hair='9c9aa2', skin='f0dccc', **kw); k = h / 100; s.solid(s.ell(x, y - 88 * k, 9 * k, 9.6 * k), ramp('54525a', '8a8890', 'b4b2ba', 'd8d6dc'), 3); _cap19(s, x, y, h)

@key
def sib_curtain():
    """걷힌 녹색 커튼 뒤에는 창이 없다. 벽 가득한 연필 점, 난로의 빛, 돌아보지 못하는 세 사람"""
    s = Key(801, sun=(-.8, .2), rimdir=(-1, 0), rimcol='ffc080', rimk=.8); s.rgb[:] = hexc('2a1e18'); r = rnd(802); s.tones(s.Y < 146, .42 + .3 * s.noise(70, 40, 3, seed=803) - (s.X - 40) / 1500, ramp('4a3a28', '7a6446', 'a88e66', 'd0b688', 'ecd8ae')); s.halo(70, 110, 300, 'ff9a48', .55)
    m = s.rect(168, 8, 452, 134); s.tones(m, .66 - (s.X - 168) / 900 + .16 * s.noise(24, 16, 3, seed=804), ramp('8a744e', 'b89c70', 'dcc494', 'f4e2b8'))
    for g in range(12):
        gx, gy = 194 + g % 4 * 62, 18 + g // 4 * 38
        for i in range(32):
            if g == 11 and i > 19: break
            x, y = gx + i % 8 * 6 + r.uniform(-.7, .7), gy + i // 8 * 7 + r.uniform(-.7, .7); s.paint(s.disc(x, y, 1.5), '2e2c38', .92); s.paint(s.disc(x - .6, y - .6, .7), '6a6878', .5)
    G = ramp('0a1c16', '143428', '23543e', '3a7c5a', '66ac82')
    for e, q, n in ((168, -1, 5), (452, 1, 5)):
        for j in range(n): x = e + q * (j * 13 - 16); s.solid(s.poly([(x - 8, 0), (x + 8, 0), (x + 10 + q * j, 150), (x - 8 + q * j, 150)]), G, 6, tex=1, texs=(3, 30), seed=810 + j)
        s.solid(s.curve([(e - q * 14, 88, 1), (e + q * 20, 96, 1), (e + q * 52, 88, .8)], 5), ramp('5a4410', 'b08828', 'f0d060'), 2)
    s.solid(s.rect(112, 1, 510, 6), ramp('5a4410', 'a88028', 'f0d060'), 2); [s.solid(s.disc(x, 5, 4), ramp('5a4410', 'b08828', 'f0d060'), 1) for x in range(124, 510, 16) if x < 200 or x > 424]; planks(s, 144, ('1a0f0a', '3a2418', '5e3c26', '8a5c3a', 'b8845a'), vx=310, seed=805); s.shaft([(60, 110), (60, 150), (420, 180), (420, 120)], 'ff9a48', .20, 9)
    IR = ramp('0c0e12', '1e2228', '363c46', '5a626e', '8a94a0'); s.solid(s.rect(46, 0, 58, 66), IR, 4); s.solid(s.rect(16, 66, 88, 160), IR, 8, tex=1, seed=6); s.solid(s.rect(12, 60, 92, 69), IR, 3); s.paint(s.rect(28, 90, 76, 130), 'ff8a30', 1, 1); s.paint(s.poly([(32, 130), (42, 98), (50, 116), (58, 94), (72, 130)]), 'ffe490', 1, 1); [s.solid(s.rect(x, 88, x + 3, 132), IR, 1) for x in (36, 46, 56, 66)]; [s.solid(s.rect(x, 160, x + 8, 172), IR, 2) for x in (20, 76)]
    s.solid(s.poly([(470, 128), (576, 124), (576, 140), (470, 146)]), ramp('22301c', '3e5236', '5e7850', '8aa674'), 4); s.solid(s.ell(552, 122, 20, 8), ramp('8a8478', 'd0c8b8', 'fbf6ea'), 4); [s.solid(s.rect(x, 144, x + 5, 172), ramp('2a1a10', '5a3c26', '8a6040'), 2) for x in (474, 566)]
    s.solid(s.poly([(368, 144), (462, 144), (470, 152), (362, 152)]), ramp('4a2e1a', '8a5c36', 'c08c58'), 2); s.solid(s.ell(414, 140, 8, 5), ramp('a8a498', 'e8e4d8', 'ffffff'), 2); [s.paint(s.curve([(414 + i * 4 - 4, 134, .4), (418 + i * 4 - 4, 122, 1), (412 + i * 4 - 4, 108, .2)], 2), 'ffffff', .4) for i in range(3)]
    _ver19(s, 236, 182, 104, arm=(26, 93)); taeha(s, 312, 184, 118, pose='low'); hanryeong(s, 128, 184, 124, pose='pocket', wind=.2); s.motes(60, (90, 20, 480, 160), ('ffd8a0', 'fff4d8'), 806, (1, 2), .4); return s

@key
def sib_icerail():
    """선로 밑에서 솟는 얼음의 레일. 까만 기관차가 나란히 달려오고 창에서 하얀 팔이 뻗는다"""
    s = Key(821, sun=(.3, -.9), rimdir=(0, -1), rimcol='c8ecff', rimk=.8); r = rnd(822); s.sky([(0, '040a1a'), (60, '12284a'), (112, '3a6890'), (130, '8ab8d0')]); s.stars(70, 60, 823); n = s.noise(30, 70, 3, seed=824); t = 84 - 26 * n; m = (s.Y > t) & (s.Y < 124); s.tones(m, .3 + .5 * s.noise(7, 6, 3, seed=825), ramp('14283e', '2a4a66', '5a86a0', 'b4d4e4')); [_birch19(s, x, w, 128, 826 + x, h) for x, w, h in ((30, 9, .5), (470, 10, .45), (548, 13, .25), (512, 7, .55))]
    s.tones(s.Y > 120, .5 + .4 * s.noise(50, 5, 4, seed=827) - (s.Y - 120) / 200, ramp('3a5a7c', '7a9ebc', 'b8d4e4', 'eef8fc'))
    IR = ramp('05070c', '10141d', '1f2734', '3a4658', '6a7a90', 'a8b8cc'); X = 190
    for i in range(7): s.solid(s.ell(X + 96 + i * 46, 22 - i * 3, 34 + i * 6, 15 + i * 2), ramp('2a3444', '465468', '6e7e94', '9aaabc'), 7, tex=4, texs=(9, 6), seed=830 + i, rim=.2, line=0)
    s.solid(s.rect(X - 60, 58, X + 172, 122), IR, 16, tex=1.4, texs=(40, 3), seed=831); s.solid(s.rect(X + 160, 26, X + 284, 126), IR, 9, tex=1, seed=832); s.solid(s.poly([(X + 150, 20), (X + 294, 20), (X + 290, 32), (X + 154, 32)]), IR, 4); s.solid(s.rect(X + 2, 22, X + 34, 60), IR, 8); s.solid(s.rect(X - 6, 14, X + 42, 24), IR, 3); s.solid(s.ell(X + 100, 58, 24, 13) & (s.Y < 60), IR, 6); [s.solid(s.rect(x, 56, x + 5, 124), ramp('5a4410', 'a88028', 'e8c858'), 2) for x in (X - 20, X + 60, X + 130)]
    s.solid(s.poly([(X - 60, 62), (X - 128, 134), (X - 120, 148), (X - 48, 140)]), ramp('3a4a5e', '6a8098', 'a4bccc', 'e4f2f8'), 7, base=.6); s.paint(s.poly([(X - 62, 62), (X - 128, 134), (X - 122, 136), (X - 56, 70)]), 'ffffff', .8, .2); s.solid(s.disc(X - 56, 74, 10), ramp('8a7440', 'e8d080', 'ffffff'), 3); s.paint(s.disc(X - 57, 74, 7), 'fff8dc', 1, 1); s.halo(X - 60, 74, 120, 'ffeab0', .6)
    star = lambda x, y, q: s.poly([(x + np.sin(i * np.pi / 5) * (q if i % 2 == 0 else q * .42), y - np.cos(i * np.pi / 5) * (q if i % 2 == 0 else q * .42)) for i in range(10)]); s.solid(star(X + 96, 90, 21), ramp('4a0a0c', '8a1c1c', 'c83830', 'f47a60'), 4); s.paint(s.rect(X + 176, 40, X + 262, 88), 'ffc060', 1, .5); s.paint(s.rect(X + 176, 40, X + 262, 88) & (s.Y > 74), 'ffe4a0', .6, .3); s.halo(X + 220, 62, 110, 'ffb050', .4)
    [(s.solid(s.disc(x, 134, 19), IR, 5), s.paint(np.abs(np.hypot(s.X - x, s.Y - 134) - 14) < 1.6, '8a9ab0'), [s.paint(s.line([(x, 134), (x + 13 * np.cos(a), 134 + 13 * np.sin(a))], 2), '4a586c') for a in np.linspace(.2, 5.4, 6)]) for x in (X - 22, X + 30, X + 82, X + 134, X + 186, X + 238)]; s.solid(s.rect(X - 26, 132, X + 240, 137), ramp('4a5668', '8a9ab0', 'd0dce8'), 2)
    # 얼음 레일
    s.solid(s.poly([(0, 154), (576, 148), (576, 157), (0, 164)]), ramp('5aa4cc', '9ad8f0', 'dcf6ff', 'ffffff'), 3, base=.6); s.paint(s.poly([(0, 154), (576, 148), (576, 150), (0, 156)]), 'ffffff', 1, .7); s.halo(288, 156, 300, 'a8e4ff', .35, sq=5)
    for x in range(-6, 580, 13): h = r.uniform(5, 24); y = 157 - x * .011; s.solid(s.poly([(x, y), (x + 9, y), (x + 4 + r.uniform(-4, 4), y - h)]), ramp('4a94c0', '8accec', 'd0f2ff', 'ffffff'), 2, base=.6, line=.2)
    # 뻗은 팔
    WH = ramp('6aa4c8', 'a8d8f0', 'e0f6ff', 'ffffff', 'ffffff'); s.solid(s.disc(X + 214, 58, 13), ramp('a87c64', 'e0b898', 'f8dcc4'), 5); s.solid((s.ell(X + 214, 51, 14.6, 11) & (s.Y < 54)), ramp('6a6250', 'a89c80', 'd8ccac'), 4); [s.paint(s.rect(X + 214 - q, 57, X + 214 - q + 2, 60), '24405c') for q in (9, 2)]; s.solid(s.poly([(X + 192, 90), (X + 196, 72), (X + 238, 72), (X + 246, 90)]), ramp('06070b', '14161d', '262a34', '444a58'), 4); s.solid(s.curve([(X + 200, 80, 1.1), (X + 160, 96, 1), (X + 112, 116, .8)], 15), WH, 5, base=.6)
    for i, a in enumerate((-10, -4, 3, 9)): s.solid(s.curve([(X + 112, 116, 1), (X + 98 + abs(a) * .3, 118 + a, .8), (X + 88 + abs(a) * .5, 119 + a * 1.5, .5)], 5), WH, 2, base=.7, line=.2)
    [s.solid(s.poly([(X + b, 118 - (b - 112) * .32), (X + b + 7, 116 - (b - 112) * .32), (X + b + 3, 134 - (b - 112) * .2)]), WH, 1, base=.7, line=.15) for b in range(118, 190, 10)]; s.halo(X + 120, 112, 70, 'b8ecff', .5)
    # 이쪽 기차의 승강구
    WD = ramp('120b08', '2c1c12', '4c3220', '7a5434'); s.solid(s.poly([(0, 168), (576, 166), (576, 180), (0, 180)]), WD, 3, tex=1, seed=840); s.paint(s.rect(0, 166, 576, 168), 'd8b050', .9, .1); [s.solid(s.rect(x, 0, x + 13, 172), WD, 4, tex=1, texs=(3, 20), seed=x) for x in (118, 440)]; [s.solid(s.curve([(x + 6, 40, 1), (x + 22, 60, 1), (x + 22, 130, 1), (x + 6, 150, 1)], 4), ramp('5a4410', 'b08828', 'f0d060'), 2) for x in (126,)]
    taeha(s, 176, 180, 94, pose='ready'); hanryeong(s, 236, 180, 98, pose='hand', wind=2.4); _ver19(s, 480, 180, 88); [s.paint(s.line([(a, b), (a + q, b + 1)], 1), 'ffffff', .7, .1) for a, b, q in zip(r.uniform(0, 576, 90), r.uniform(0, 160, 90), r.uniform(10, 44, 90))]; return s

@key
def sib_hang():
    """얼어붙은 철교. 고리 하나에 매달린 쇠 칸이 돌고, 수백 가닥의 실이 허공에서 그것을 붙든다"""
    s = Key(851, sun=(.6, -.7), rimdir=(1, -1), rimcol='ffe0c0', rimk=.8); r = rnd(852); s.sky([(0, '1a2a52'), (50, '4a6490'), (96, 'b0a8b4'), (128, 'f4c8a4')]); s.stars(34, 40, 853); s.halo(500, 120, 190, 'ffc090', .5)
    for y, c, sd in ((112, ('3a5070', '5a7490', '8aa4b4', 'd4dce0'), 854), (128, ('2a405e', '46627e', '7a98ae', 'e0ecf2'), 855)): t = y - 34 * s.noise(90, 80, 4, seed=sd); s.tones((s.Y > t) & (s.Y < 140), .3 + .6 * s.noise(10, 6, 3, seed=sd + 5), ramp(*c))
    s.water(136, '2a4a6a', '9cc0d4', 'fff4e4', mirror=.35, wob=3, clear=.6); s.tones(s.Y > 138, .5 + .5 * s.noise(60, 5, 4, seed=856), ramp('5a84a4', '9ac0d6', 'd0e6f0', 'ffffff')); ST = ramp('0c1018', '1c2430', '343f50', '56657a', '8a9ab0')
    [s.solid(s.poly([(x, 30), (x + 17, 30), (x + 20, 152), (x - 3, 152)]), ST, 4, tex=1, seed=x) for x in (54, 470)]; [[s.solid(s.line([(x, y), (x + 17, y + 17)], 3) | s.line([(x + 17, y), (x, y + 17)], 3), ST, 1, line=.2) for y in range(34, 146, 19)] for x in (54, 470)]; s.solid(s.rect(0, 22, 208, 34) | s.rect(290, 22, 576, 34), ST, 4); s.solid(s.poly([(208, 22), (232, 30), (228, 40), (208, 34)]) | s.poly([(290, 22), (268, 34), (276, 40), (290, 34)]), ST, 3); [s.solid(s.line([(x, 22), (x + 22, 4), (x + 44, 22)], 3), ST, 1, line=.2) for x in list(range(-20, 190, 44)) + list(range(300, 576, 44))]; s.paint(s.rect(0, 20, 208, 22) | s.rect(290, 20, 576, 22), 'f4fafe', .9)
    # 난간 위에 남은 객차
    C = ramp('1c0a0c', '3e161a', '682a2e', '9a4844', 'd08070'); s.solid(s.rect(310, -10, 470, 16), C, 5); [s.paint(s.rect(x, -4, x + 14, 9), 'ffd888', 1, .7) for x in range(318, 466, 22)]; s.halo(390, 4, 100, 'ffc070', .4)
    # 매달린 금고칸
    an = np.deg2rad(20); cx, cy = 246, 98; R = lambda L: [(cx + a * np.cos(an) - b * np.sin(an), cy + a * np.sin(an) + b * np.cos(an)) for a, b in L]; P = lambda L: s.poly(R(L)); s.solid(P([(-31, -58), (31, -58), (31, 56), (-31, 56)]), ST, 8, tex=1.4, texs=(20, 4), seed=860); s.solid(P([(-31, -58), (31, -58), (36, -66), (-36, -66)]), ramp('5a6a7c', 'a4b8c8', 'eaf4fa'), 3); [s.paint(P([(-31, b), (31, b), (31, b + 2), (-31, b + 2)]), '8a9ab0', .8) for b in (-44, -12, 20, 48)]
    s.paint(P([(-20, -38), (12, -38), (12, 40), (-20, 40)]), '08060a'); D = ramp('2e1c0e', '6a4424', 'a4723e', 'd8a468')
    for j in range(5):
        for i in range(3): i == 1 and j == 3 or s.solid(P([(-19 + i * 10.4, -36 + j * 15), (-10 + i * 10.4, -36 + j * 15), (-10 + i * 10.4, -23 + j * 15), (-19 + i * 10.4, -23 + j * 15)]), D, 1, line=.3); s.paint(P([(-16 + i * 10.4, -31 + j * 15), (-13 + i * 10.4, -31 + j * 15), (-13 + i * 10.4, -29 + j * 15), (-16 + i * 10.4, -29 + j * 15)]), 'ffe090', .9, .3)
    hk = R([(0, -66)])[0]; s.solid(s.curve([(276, 34, 1), (hk[0] + 4, hk[1] - 6, 1)], 7), ST, 2); s.solid(s.ell(hk[0] + 2, hk[1] - 2, 9, 7), ST, 2); s.paint(s.ell(hk[0] + 2, hk[1] - 2, 4, 3), 'ff8a3c', 1, 1); s.halo(hk[0], hk[1], 34, 'ff9a50', .8)
    for i in range(16): a, b = R([(r.uniform(-20, 30), r.uniform(30, 56))])[0]; s.solid(s.poly([(a, b), (a + r.uniform(5, 9), b + r.uniform(-3, 3)), (a + 5, b + 7), (a - 2, b + 5)]), ramp('b0a488', 'e8dcc0', 'fffaf0'), 1, line=.1) if i % 2 else s.paint(s.rect(a, b + 24 + i * 2, a + 6, b + 28 + i * 2), 'fffaf0', .95)
    # 실
    H = (452, 96); [s.paint(s.line([(R([(r.uniform(-28, 31), r.uniform(-56, 54))])[0]), (H[0] + r.uniform(-4, 4), H[1] + r.uniform(-4, 4))], 1), 'ffffff', r.uniform(.35, .85), .35) for _ in range(74)]; s.halo(H[0], H[1], 50, 'ffffff', .5); hanryeong(s, 488, 168, 116, flip=True, pose='hand', wind=1.8); s.paint(s.ell(488, 170, 40, 4), 'ffffff', .8, .3)
    tx, ty = R([(-34, 24)])[0]; taeha(s, tx - 8, ty + 14, 66, pose='up'); s.solid(s.curve([(tx - 4, ty - 32, 1), (tx + 12, ty - 40, .9)], 6), ramp('0c1428', '1e2f52', '34507e', '5a7cb0'), 2)
    # 코를 박은 기관차
    s.solid(s.poly([(28, 150), (70, 112), (124, 126), (146, 160), (60, 168)]), ramp('3a5a78', '7aa0bc', 'bcd8e8', 'ffffff'), 8, tex=2, seed=870); s.solid(s.poly([(96, 118), (106, 92), (120, 96), (114, 122)]), ST, 3); s.paint(s.ell(96, 164, 70, 9), '0c2440', .9); [s.paint(s.line([(96, 164), (96 + np.cos(a) * r.uniform(76, 116), 164 + np.sin(a) * r.uniform(9, 15))], 1), '12304e', .9) for a in np.linspace(0, 6.2, 17)]; s.paint(s.ell(110, 164, 26, 3.6), 'c03028', .8); s.motes(90, (0, 0, 576, 170), ('ffffff', 'ffe8d0'), 871, (1, 2), .3); return s

@key
def sib_frost():
    """창의 성에가 화면이 된다. 물이 찬 붉은 복도, 무언가를 안고 뛰는 하얀 머리의 아이. 유리 앞의 두 사람"""
    s = Key(881, sun=(0, -.2), rimdir=(0, 0), rimcol='d8f0ff', rimk=.8); s.rgb[:] = hexc('140f10'); r = rnd(882); s.tones(np.ones_like(s.X, bool), .18 + .3 * s.noise(50, 30, 3, seed=883), ramp('0e0a0a', '1c1514', '2e2320', '443630')); x0, y0, x1, y1 = 112, 6, 464, 146; s.solid(s.rect(x0 - 12, y0 - 8, x1 + 12, y1 + 12), ramp('5a4a3a', '94806a', 'c8b496', 'ece0c8'), 5); m = s.rect(x0, y0, x1, y1); s.halo(288, 76, 300, 'c8e4f4', .4)
    L = lambda q, c, a=1.0, g=0: s.paint(q & m, c, a, g); T = lambda q, v, rp, g=0: s.tones(q & m, v, rp, glow=g); BL = ramp('24323e', '3e5262', '64808e', '9cbac4', 'd8ecf0'); T(m, .34 + .2 * s.noise(3, 3, 1, seed=884), BL)
    T(s.poly([(x0, y0), (238, 44), (238, 94), (x0, y1)]), .40 + .18 * np.sin(s.X / 5) * 0 + .2 * s.noise(9, 9, 3, seed=885), BL); T(s.poly([(x1, y0), (338, 44), (338, 94), (x1, y1)]), .30 + .2 * s.noise(9, 9, 3, seed=886), BL); T(s.poly([(x0, y0), (x1, y0), (338, 44), (238, 44)]), .2 + .1 * s.noise(9, 9, 2, seed=887), BL); [L(s.line([(x0, a), (238, b)], 2) | s.line([(x1, a), (338, b)], 2), '1c2a34', .8) for a, b in ((44, 57), (92, 75))]; [L(s.line([(a, y0), (238 + (a - x0) / 352 * 100, 44)], 1), '1c2a34', .7) for a in range(150, 460, 44)]
    L(s.rect(256, 52, 320, 94), '18242e'); L(s.rect(260, 56, 316, 94), '34444e'); L(s.rect(286, 56, 288, 94), '18242e'); L(s.disc(288, 48, 7), 'ff4a38', 1, 1); s.halo(288, 48, 60, 'ff4a38', .5); L(s.poly([(288, 48), (112, 20), (112, 74)]), 'ff4a38', .34, .1); L(s.poly([(288, 48), (464, 52), (464, 104)]), 'ff4a38', .34, .1)
    T(s.poly([(x0, y1), (238, 94), (338, 94), (x1, y1)]) | (s.Y > 118), .5 + .5 * s.noise(28, 3, 3, seed=888), ramp('2c4a5a', '4e7a8a', '8ab4be', 'd8f0f0')); [L(s.ell(a, b, c, 1.4), 'ff8a78', .6) for a, b, c in ((288, 104, 20), (250, 122, 26), (330, 130, 30))]
    KP = s.rect(376, 44, 412, 92); L(s.rect(373, 41, 415, 95), '18242e'); L(KP, 'c8dce2'); [L(s.rect(380 + i % 3 * 11, 58 + i // 3 * 11, 388 + i % 3 * 11, 66 + i // 3 * 11), '24343e') for i in range(9)]; [L(s.rect(380 + i * 8, 48, 385 + i * 8, 53), 'ffe070', 1, .8) for i in range(4)]
    s.solid(m & s.curve([(462, 118, 1.3), (434, 100, 1.1), (412, 84, .8)], 17), ramp('9aa8ac', 'd4dcdc', 'f8f4ec'), 5, rim=0); L(s.curve([(414, 85, 1), (398, 74, .8)], 6), 'f8f4ec'); [L(s.line([(424 + i * 5, 89 + i * 5), (429 + i * 5, 86 + i * 5)], 1), '3a5a9a', .9) for i in range(3)]
    # 뛰는 아이
    x, y = 206, 130; CL = ramp('4a5a66', '7a8e9a', 'b0c2ca', 'e4eef0'); s.solid(m & s.curve([(x - 6, y - 36, 1), (x - 20, y - 20, 1), (x - 34, y - 14, .8)], 11), ramp('26323c', '46565f', '6c7e88'), 3, rim=0); s.solid(m & s.curve([(x + 4, y - 36, 1), (x + 18, y - 24, 1), (x + 14, y - 4, .8)], 11), ramp('26323c', '46565f', '6c7e88'), 3, rim=0); s.solid(m & s.poly([(x - 15, y - 34), (x - 8, y - 70), (x + 14, y - 72), (x + 13, y - 34)]), CL, 5, rim=0)
    s.solid(m & s.poly([(x + 4, y - 62), (x + 42, y - 54), (x + 40, y - 38), (x + 2, y - 42)]), ramp('141c26', '2a3644', '48586a'), 4, rim=0); s.solid(m & s.disc(x + 46, y - 54, 8), ramp('141a20', '2c363e', '4a5860'), 3, rim=0); s.solid(m & s.curve([(x - 2, y - 62, 1), (x + 12, y - 44, 1), (x + 34, y - 40, .8)], 8), CL, 3, rim=0); L(s.ell(x + 6, y - 84, 11, 12), 'f4e8dc'); L((s.ell(x + 4, y - 90, 14, 11) & (s.Y < y - 86)) | s.poly([(x - 9, y - 92), (x - 2, y - 86), (x - 8, y - 70), (x - 20, y - 74)]), 'ffffff', 1, .3); L(s.rect(x + 11, y - 86, x + 12.6, y - 84), '2a2e38'); [L(s.ell(x + a, y - 2 + b, 7, 2), 'ffffff', .8) for a, b in ((-36, -6), (14, 4), (26, 0), (-22, 6))]
    # 성에
    g = s.noise(3, 3, 1, seed=889); L(g > .82, 'ffffff', .30); e = np.minimum(np.minimum(s.X - x0, x1 - s.X), np.minimum(s.Y - y0, y1 - s.Y)); fr = m & (e + s.noise(9, 9, 4, seed=890) * 26 < 17); s.tones(fr, .7 + .3 * s.noise(4, 4, 2, seed=891), ramp('8ab4c8', 'c4dfea', 'eef8fc', 'ffffff'), glow=.1)
    for a, b, q in ((112, 146, 0), (464, 146, 1), (112, 6, 2), (464, 6, 3)):
        for t in np.linspace(.15, 1.42, 6): d = r.uniform(26, 52); dx, dy = (np.cos(t) * (1 if q % 2 == 0 else -1), np.sin(t) * (-1 if q < 2 else 1)); L(s.line([(a, b), (a + dx * d, b + dy * d)], 1), 'ffffff', .9); [L(s.line([(a + dx * d * k, b + dy * d * k), (a + dx * d * k + (dx * .7 - dy * w) * 9, b + dy * d * k + (dy * .7 + dx * w) * 9)], 1), 'ffffff', .8) for k in (.4, .6, .8) for w in (-.8, .8)]
    s.shaft([(112, 146), (464, 146), (540, 180), (40, 180)], 'c8e4f4', .22, 6); taeha(s, 78, 190, 128, pose='low'); hanryeong(s, 500, 190, 134, flip=True, pose='pocket', wind=.2); return s


# ---------------------------------------------------------------- 20챕터
def _moon20(s, x, y, r, k=1.0): s.halo(x, y, r * 6, 'ffe0a0', .55 * k); s.paint(s.ell(x, y, r, r), 'fff6d4', 1, .55 * k); [s.paint(s.ell(x + a * r, y + b * r, c * r, d * r) & s.ell(x, y, r, r), 'ecd49a', .7) for a, b, c, d in ((-.3, -.2, .32, .24), (.32, .12, .24, .2), (-.1, .48, .34, .16), (.36, -.46, .16, .12))]
def _yuan20(s, x, y, h, white=False, flip=False, spear=False):
    """차유안: 잿빛 양갈래, 붉은 리본. white = 잔칫날의 하얀 재킷"""
    k = h / 100; person(s, x, y, h, ramp('a8a49c', 'd4d0c8', 'f4f2ea', 'ffffff') if white else ramp('10222e', '224458', '3a6a88', '6a9cb8'), hair='84847f', skin='f0d4c0', flip=flip); G = ramp('4a4a46', '7a7a74', 'a4a49c', 'c8c8c0')
    for d in (-1, 1): s.solid(s.curve([(x + d * 9 * k, y - 99 * k, .8), (x + d * 19 * k, y - 96 * k, 1), (x + d * 21 * k, y - 78 * k, 1), (x + d * 16 * k, y - 60 * k, .3)], 9 * k), G, 3, tex=1.4, texs=(2, 7), seed=31 + d); bx, by = x + d * 10 * k, y - 100 * k; s.solid(s.poly([(bx, by), (bx - 9 * k, by - 7 * k), (bx - 9 * k, by + 4 * k)]) | s.poly([(bx, by), (bx + 9 * k, by - 7 * k), (bx + 9 * k, by + 4 * k)]) | s.poly([(bx - 1.5 * k, by), (bx + 2 * k, by), (bx + d * 5 * k, by + 15 * k), (bx + d * 1 * k, by + 15 * k)]), ramp('8a1a18', 'd83028', 'ff6a58'), 1, line=.3)
    if spear: s.paint(s.line([(x + 20 * k, y), (x + 20 * k, y - 126 * k)], max(2, int(2.4 * k))), 'c8b8a0'); s.solid(s.poly([(x + 16 * k, y - 126 * k), (x + 24 * k, y - 126 * k), (x + 20 * k, y - 146 * k)]), ramp('7a8a9a', 'c8d4e0', 'ffffff'), 2); s.solid(s.poly([(x + 20 * k, y - 124 * k), (x + 36 * k, y - 118 * k), (x + 30 * k, y - 104 * k), (x + 20 * k, y - 112 * k)]), ramp('6a1414', 'c83028', 'f06050'), 2)
def _fact20(s, seed, x0, x1, y0, dh, amb=1.0):
    """지하 공장의 긴 방. 누런 등, 줄지은 재봉틀, 끝의 쇠문. dh = 문 아랫단"""
    m = lambda c: '%02x%02x%02x' % tuple(int(int(c[i:i + 2], 16) * amb) for i in (0, 2, 4)); s.rgb[:] = hexc(m('1c170e')); fl = 142; WL = ramp(m('1a150c'), m('3a301c'), m('62522e'), m('8a7646'), m('b8a064')); s.solid(s.poly([(0, 0), (x0, y0), (x0, fl), (0, KH)]), WL, 3, tex=2, texs=(20, 6), seed=seed, rim=0); s.solid(s.poly([(KW, 0), (x1, y0), (x1, fl), (KW, KH)]), WL, 3, tex=2, texs=(20, 6), seed=seed + 1, rim=0); s.solid(s.rect(x0, y0, x1, fl), WL, 2, tex=1.6, texs=(24, 5), seed=seed + 2, rim=0); s.tones(s.poly([(0, 0), (KW, 0), (x1, y0), (x0, y0)]), .2 + .3 * s.noise(40, 4, 3, seed=seed + 3), ramp(m('0c0a06'), m('1e180e'), m('3a3018'))); g = s.poly([(0, KH), (x0, fl), (x1, fl), (KW, KH)]); s.tones(g, .2 + .5 * s.noise(50, 4, 4, seed=seed + 4), ramp(m('14100a'), m('2c2414'), m('4e4024'), m('786236')))
    for d, e in ((0, x0), (KW, x1)):
        for q in (.10, .42, .72): a = d + (e - d) * q; b = d + (e - d) * (q + .18); y = 8 + (y0 - 8) * q; s.paint(s.poly([(a, y - 2), (b, y + 3), (b, y + 6), (a, y + 2)]), 'fff2b8', 1, .7 * amb); s.halo((a + b) / 2, y + 4, 90, 'ffe090', .28 * amb); s.shaft([(a, y + 2), (b, y + 5), (b + (e - d) * .12, 150), (a - (e - d) * .1, 170)], 'ffe8a0', .07 * amb, 8)
def _shutter20(s, x0, x1, y0, dh, fl, inner='060505'):
    s.paint(s.rect(x0, y0, x1, fl), inner); s.solid(s.rect(x0 - 10, y0 - 10, x1 + 10, y0) | s.rect(x0 - 10, y0, x0, fl) | s.rect(x1, y0, x1 + 10, fl), ramp('14110c', '2e281c', '4e4632', '7a6e50'), 3); ST = ramp('2a2c2c', '5a5e5e', '8a908e', 'b8beb8', 'e4e8dc'); s.solid(s.rect(x0, y0, x1, dh), ST, 2, tex=1, texs=(40, 2), seed=9, rim=0); [s.paint(s.rect(x0, y, x1, y + 2), '3c4040', .85) or s.paint(s.rect(x0, y + 2, x1, y + 3), 'd8dcd0', .6) for y in range(int(y0) + 4, int(dh) - 3, 8)]; b = s.rect(x0, dh, x1, dh + 6); s.paint(b, '1c1810'); s.paint(b & (((s.X + s.Y).astype(int) // 9) % 2 == 0), 'f0b830', 1, .1)
def _sew20(s, x, y, k, d=1):
    P = lambda *p: s.poly([(x + a * k * d, y - b * k) for a, b in p]); D = ramp('08090c', '16191f', '2c3038', '565c68'); s.solid(P((-22, 20), (22, 20), (22, 24), (-22, 24)), ramp('4a2e18', '8a5c30', 'c8945a'), 1); [s.paint(s.line([(x + a * k * d, y - 20 * k), (x + b * k * d, y)], max(1, int(2 * k))), '14161a') for a, b in ((-18, -20), (18, 20), (-18, 14), (18, -14))]; s.solid(P((-14, 24), (14, 24), (14, 44), (10, 48), (-14, 48), (-17, 42), (-14, 33), (-10, 33), (-10, 40), (6, 40), (6, 28), (-14, 28)), D, 2, rim=.5); s.solid(s.ell(x + 18 * k * d, y - 38 * k, 5 * k, 6 * k), D, 1); s.paint(P((9, 45), (-12, 45), (-12, 46.4), (9, 46.4)), 'd8b050', .9)
def _faceless20(s, x, y, h, seed=1, bend=0.0):
    k = h / 100; r = rnd(seed); C = ramp(*(('2a2418', '5a4e36', '8a7a54', 'b8a474'), ('2c2620', '5e5244', '8c7e68', 'b4a48a'), ('26241c', '504c3a', '7c765a', 'a8a07c'))[seed % 3]); P = lambda *p: s.poly([(x + (a + bend * max(0, b - 40) * .5) * k, y - (b - abs(bend) * max(0, b - 40) * .25) * k) for a, b in p]); s.solid(P((-9, 0), (-1, 0), (0, 44), (-10, 44)) | P((1, 0), (9, 0), (10, 44), (0, 44)), ramp('14110c', '2a241a', '463c2a'), 2); s.solid(P((-14, 38), (14, 38), (15, 72), (9, 82), (-9, 82), (-15, 72)), C, 4, tex=1, seed=seed); hx = x + bend * 26 * k; hy = y - (91 - abs(bend) * 12) * k; s.solid(s.ell(hx, hy, 9 * k, 10.4 * k), C, 4, tex=1.2, texs=(3, 3), seed=seed + 1)

@key
def owe_door():
    """끝이 없는 지하 공장. 내려오는 쇠문을 등으로 받친 스무 살, 그 앞을 허리 숙여 지나는 얼굴 없는 사람들"""
    s = Key(1001, sun=(-.3, -.8), rimdir=(1, -.6), rimcol='ffe8a0', rimk=.6); _fact20(s, 1002, 150, 426, 34, 78); _shutter20(s, 196, 380, 46, 84, 142); s.halo(400, 30, 150, 'ff3020', .5); s.paint(s.ell(400, 30, 7, 7), 'ff5038', 1, 1); s.shaft([(400, 26), (400, 34), (576, 92), (576, 28)], 'ff4030', .30, 6); s.shaft([(400, 26), (400, 34), (196, 74), (196, 30)], 'ff4030', .16, 6); [_sew20(s, a, b, c, d) for a, b, c, d in ((160, 146, .55, 1), (122, 154, .8, 1), (418, 146, .55, -1), (456, 154, .8, -1))]
    [_faceless20(s, a, b, c, i, e) for i, (a, b, c, e) in enumerate(((226, 143, 50, -.5), (246, 146, 54, -.7), (350, 143, 50, .5), (330, 146, 54, .7)))]; X, Y, h = 288, 146, 66; s.halo(X, Y - 40, 84, 'ffd050', .6); _hs17(s, X, Y, h, 'up'); s.paint(s.ell(X, Y - 42, 4, 4), 'fff0a0', 1, 1); r = rnd(1003); [s.paint(s.line([(X + r.uniform(-6, 6), Y - 34), (X + 14 + i * 8, Y - 10 + i * 2), (X + 34 + i * 26, Y + 8 + i * 4)], 1), 'ffe8b0', .9, .25) for i in range(6)]
    [_faceless20(s, a, b, c, i + 7, e) for i, (a, b, c, e) in enumerate(((186, 158, 72, -.8), (392, 158, 72, .8)))]; [s.paint(s.ell(a, b, 1.8, 1.2), ('d84a3a', '6a9ac8', 'f4ecd8', 'e8b830')[int(r.integers(4))], .95) for a, b in zip(r.uniform(60, 520, 80), r.uniform(150, 178, 80))]; [_sew20(s, a, b, c, d) for a, b, c, d in ((46, 180, 1.35, 1), (532, 180, 1.35, -1))]; taeha(s, 118, 186, 118, pose='ready'); hanryeong(s, 456, 188, 124, flip=True, pose='hand'); return s

@key
def owe_hall():
    """열린 유리 지붕의 보름달. 고개를 든 이백 명 너머, 하얀 재킷에 붉은 리본을 맨 사람이 단상에 서 있다"""
    s = Key(1011, sun=(0, -1), rimdir=(.1, -1), rimcol='fff0c0', rimk=1.0); s.sky([(0, '060a1a'), (60, '16224a'), (120, '2c3460')]); s.stars(90, 80, 1012); X = 288; _moon20(s, X + 6, 34, 24, .55); s.clouds('1a2448', '6a6a86', 50, 78, 120, 8, .56, 1013, .7)
    [s.paint(s.line([(X + a * 40, -4), (X + a * 104, 96)], 3), '1c2438') or s.paint(s.line([(X + a * 40 + 1, -4), (X + a * 104 + 1, 96)], 1), '8a9ac0', .8, .1) for a in np.arange(-5, 5.1, 1)]; [s.paint(s.line([(0, y + 8), (X, y), (KW, y + 8)], 3), '1c2438') or s.paint(s.line([(0, y + 7), (X, y - 1), (KW, y + 7)], 1), '8a9ac0', .8, .1) for y in (14, 54)]; s.solid(s.rect(0, 92, KW, 102), ramp('14121e', '2a2438', '4a4060'), 2); s.tones(s.Y > 101, .3 + .3 * s.noise(30, 8, 3, seed=1014), ramp('14101e', '241c30', '3a3048')); s.shaft([(X - 30, 0), (X + 42, 0), (X + 130, 150), (X - 118, 150)], 'fff0c0', .22, 10)
    [(s.paint(s.ell(x, 112, 3, 4), 'ffe8a0', 1, .9), s.halo(x, 112, 28, 'ffd080', .45)) for x in (24, 92, 160, 420, 488, 556)]; s.solid(s.poly([(172, 128), (408, 128), (430, 156), (150, 156)]), ramp('2a1a1a', '5a3630', '8a5a4a'), 4); s.paint(s.rect(172, 127, 408, 130), 'f0c860', .95, .2)
    CH = ramp('2a080e', '6a1c26', 'a83a40', 'd87068'); s.solid(s.poly([(322, 128), (326, 60), (334, 48), (356, 48), (364, 60), (368, 128)]), CH, 5, tex=1, seed=1015); s.paint(s.curve([(324, 62, 1), (334, 48, 1), (356, 48, 1), (366, 62, 1)], 3.4), 'f0c860', 1, .2); s.solid(s.rect(316, 98, 374, 108), CH, 3); [s.solid(s.rect(a, 92, a + 6, 130), ramp('6a4a1c', 'c89a3c', 'ffe088'), 2) for a in (312, 372)]
    s.solid(s.rect(384, 104, 408, 108), ramp('8a7a5a', 'e0d0a8', 'fff8e0'), 1); s.solid(s.rect(394, 108, 398, 128), ramp('4a3420', '8a6438', 'c89a5c'), 1); s.solid(s.poly([(388, 94), (404, 94), (402, 104), (390, 104)]), ramp('a8a49c', 'e8e4dc', 'ffffff'), 2); s.halo(396, 74, 70, 'ffd040', .8); [s.paint(s.curve([(396 + o, 94, .7), (396 + o + 7, 82, 1), (396 + o - 6, 68, 1), (396 + o + 6, 54, .8), (396 + o - 2, 40, .4), (396 + o + 5, 28, .1)], 4), c, a, .5) for o, c, a in ((-4, 'e8b030', .55), (4, 'e8b030', .5), (0, 'ffe890', .95))]
    _yuan20(s, 262, 131, 78, True); person(s, 206, 131, 78, ramp('0c1226', '1c2648', '2c3c6c', '4a5c96'), hair='16161c', skin='e8c8b0'); s.paint(s.poly([(203, 67), (209, 67), (208, 84), (204, 84)]), 'e8ecf0'); s.paint(s.ell(213, 78, 1.8, 1.8), 'ffffff', 1, .3); s.paint(s.line([(240, 131), (240, 84)], 2), '9aa0a8'); s.solid(s.ell(241, 81, 3, 4), ramp('1a1a22', '3a3a46'), 1)
    r = rnd(1016); COL = (('14162a', '2a2e4c', '444a70'), ('2a1420', '4e2838', '7a4458'), ('12201e', '263c38', '40605a'), ('22182a', '40304a', '62506c'), ('2a2018', '4e3c2a', '7a6244'))
    for y, h, st in ((158, 44, 17), (172, 60, 23), (194, 84, 33)):
        for x in np.arange(-6, KW + 10, st):
            x2 = x + r.uniform(-4, 4)
            if y == 194 and (96 < x2 < 176 or 400 < x2 < 482): continue
            k = h / 100; c = ramp(*COL[int(r.integers(5))]); s.solid(s.poly([(x2 - 17 * k, y), (x2 - 18 * k, y - 66 * k), (x2 - 9 * k, y - 80 * k), (x2 + 9 * k, y - 80 * k), (x2 + 18 * k, y - 66 * k), (x2 + 17 * k, y)]), c, 4, seed=int(x2) % 90); s.solid(s.ell(x2, y - 92 * k, 9.6 * k, 10.6 * k), ramp(*(('0c0a10', '241e26', '463c44'), ('1c100a', '3e281c', '6a4a36'), ('4a4a50', '8a8890', 'c4c2c8'))[int(r.integers(3))]), 3, tex=1, texs=(2, 4), seed=int(x2) % 70)
    taeha(s, 136, 200, 104); _hanj18(s, 442, 200, 102); s.motes(40, (150, 10, 420, 110), ('fff0c0', 'ffffff'), 1017, (1, 1), .6); return s

@key
def owe_ledgerman():
    """장부가 일어선다. 종이로 된 장삼과 청동 저울 머리, 붓을 쥔 여섯 소매. 세 가닥의 먹줄이 한 사람에게 모인다"""
    s = Key(1021, sun=(0, -.9), rimdir=(.4, -1), rimcol='ffe8a0', rimk=.6); r = rnd(1022); _fact20(s, 1023, 170, 406, 22, 50, .55); s.paint(s.rect(188, 28, 388, 142), '040306'); s.halo(288, 40, 260, 'e8c070', .45); X = 288; PP = ramp('4a4232', '8a7e62', 'c4b894', 'ece2c4', 'fffaea'); IN = ramp('04040a', '0e0e18', '1c1c2e', '3c3c5a')
    # 소매(뒤)
    SL = ((-1, 196, 40), (-1, 246, 92), (-1, 190, 140), (1, 196, 44), (1, 246, 96), (1, 190, 142))
    for i, (d, ex, ey) in enumerate(SL): y0 = 72 + (i % 3) * 20; mx, my = X + d * ex * .58, ey - 16 + (i % 3) * 5; x1, y1 = X + d * ex, ey; m = s.poly([(X + d * 28, y0 - 14), (mx, my - 13), (x1 - d * 6, y1 - 9), (x1 - d * 2, y1 + 12), (mx + d * 4, my + 30), (mx - d * 26, my + 36), (X + d * 34, y0 + 20)]); s.solid(m, PP, 7, tex=1.6, texs=(24, 4), seed=1024 + i, base=.44); [s.paint(m & s.line([(X + d * (34 + g * 10), y0 - 10 + g * 5), (mx, my - 8 + g * 7), (x1 - d * 6, y1 - 6 + g * 3)], 1), '6a5e48', .7) for g in range(6)]; [s.paint(m & s.line([(mx + d * g * 9 - d * 20, my + g % 3 * 4 - 6), (mx + d * g * 9 - d * 21, my + 8 + g % 3 * 4)], 2), '2e2a38', .8) for g in range(9)]
    body = s.poly([(X - 30, 58), (X + 30, 58), (X + 60, 100), (X + 116, 176), (X - 116, 176), (X - 60, 100)]); s.solid(body, PP, 10, tex=2, texs=(5, 16), seed=1031, base=.40)
    for j in range(10):
        w = 28 + j * 9.4; y = 60 + j * 11.4
        for a in np.arange(-w, w + 1, 17): m = s.poly([(X + a - 9, y), (X + a + 9, y), (X + a * 1.12 + 11, y + 20 + r.uniform(0, 5)), (X + a * 1.12 - 9, y + 21 + r.uniform(0, 5))]); s.solid(m & body, PP, 2, seed=int(j * 20 + a) % 97, base=.62 - .3 * abs(a / w) + r.uniform(-.08, .08), line=.7); [s.paint(m & s.rect(X + a * 1.05 - 6 + g * 3.6, y + 4, X + a * 1.05 - 4.6 + g * 3.6, y + r.uniform(10, 18)), '26222e', .85) for g in range(4)]
    s.solid(s.poly([(X - 7, 62), (X + 7, 62), (X + 15, 178), (X - 15, 178)]), IN, 3); [s.paint(s.rect(X - 10, y, X + 10, y + 2.4), 'e0b040', .95, .15) for y in range(76, 176, 17)]; s.solid(s.poly([(X - 46, 66), (X - 16, 48), (X + 16, 48), (X + 46, 66), (X + 26, 76), (X - 26, 76)]), ramp('8a8064', 'd4caa8', 'fffaea', 'ffffff'), 4)
    # 머리: 저울
    BZ = ramp('0e1e16', '224436', '3e7458', '74b48c', 'c4ecc8'); s.solid(s.curve([(X - 78, 6, .7), (X, 14, 1), (X + 78, 22, .7)], 6), BZ, 2); s.solid(s.rect(X - 5, 6, X + 5, 52), BZ, 3); s.solid(s.ell(X, 32, 19, 18), BZ, 6, tex=1.4, texs=(5, 4), seed=1041); s.paint(s.ell(X, 32, 12.6, 12), '040806'); s.paint(s.ell(X, 32, 4, 8), 'ffe070', 1, 1); s.paint(s.rect(X - 1, 25, X + 1, 39), '040806'); s.halo(X, 32, 60, 'ffd860', .55)
    for d, yy in ((-1, 6), (1, 22)): [s.paint(s.line([(X + d * 78, yy), (X + d * 78 + a, yy + 26)], 1), 'd8b868', .9) for a in (-19, 0, 19)]; s.solid(s.ell(X + d * 78, yy + 28, 24, 6), BZ, 3)
    s.paint(s.ell(X - 78, 29, 5, 5), 'fff0a0', 1, 1); s.halo(X - 78, 29, 46, 'ffd050', .8); s.solid(s.poly([(X + 68, 42), (X + 88, 42), (X + 92, 50), (X + 64, 50)]) | s.rect(X + 74, 36, X + 82, 43), ramp('08100c', '1c3428', '3c6450'), 2)
    # 손과 붓
    for i, (d, ex, ey) in enumerate(SL): x1, y1 = X + d * ex, ey; a0 = (x1 - d * 14, y1 - 28); a1 = (x1 + d * 13, y1 + 18); s.solid(s.curve([(*a0, .9), (*a1, 1)], 5), ramp('3a1e10', '7a4a28', 'b87c48'), 2); s.paint(s.curve([(*a0, 1), (a0[0] + d * 4, a0[1] + 7, 1)], 5.4), 'e0b850', 1, .1); s.solid(s.ell(x1, y1, 10, 8), ramp('7a5844', 'd0a488', 'f4d4bc'), 3); [s.paint(s.line([(x1 - 6 + g * 4, y1 - 4), (x1 - 7 + g * 4, y1 + 6)], 1), '7a4c3a', .85) for g in range(4)]; s.solid(s.poly([(a1[0] - 6, a1[1] - 3), (a1[0] + 6, a1[1] - 5), (a1[0] + 8, a1[1] + 7), (a1[0] + d * 5, a1[1] + 20), (a1[0] - 7, a1[1] + 7)]), IN, 3, rim=.6); [s.paint(s.ell(a1[0] + d * 5, a1[1] + 26 + g * 9, 2.4 - g * .6, 3 - g * .7), '06060c') for g in range(2)]
    # 해성과 먹줄
    _hs17(s, X, 178, 52, 'out'); s.halo(X, 146, 70, 'ffd050', .9); s.paint(s.ell(X, 145, 4, 4), 'fff4b0', 1, 1)
    for L in ([(120, 126, 1), (190, 160, 1.2), (250, 158, 1), (X - 6, 147, .7)], [(462, 124, 1), (390, 162, 1.2), (330, 158, 1), (X + 6, 147, .7)]): s.paint(s.curve(L, 7), '06060c', .4); s.solid(s.curve(L, 4), IN, 1, rim=.7)
    fl = s.Y > 168 + 7 * (s.noise(40, 6, 3, seed=1051) - .5); s.paint(fl & (np.abs(s.X - X) > 34), '07070e', .92); s.paint(fl & (s.noise(24, 2, 2, seed=1052) > .66), '4a4a70', .7); taeha(s, 96, 190, 116, pose='ready'); hanryeong(s, 484, 192, 122, flip=True, pose='hand', wind=1.6); s.halo(96, 130, 60, 'ffe8b0', .15)
    for i in range(34): a, b, w = r.uniform(4, 572), r.uniform(2, 150), r.uniform(7, 15); abs(a - X) > 60 and s.solid(s.poly([(a, b), (a + w, b + r.uniform(-5, 5)), (a + w + 2, b + w * .7), (a + 2, b + w * .8)]), PP, 1, base=.7, line=.2); return s

@key
def owe_back():
    """뒤를 돌아본 사람 앞에 서 있던 모두. 복도 끝의 빛, 담요와 귤과 새 리본, 그리고 비어 있던 스물한 번째 자리"""
    s = Key(1061, sun=(0, -.5), rimdir=(0, -1), rimcol='fff8d8', rimk=1.0); s.sky([(0, 'c89848'), (50, 'f8dc98'), (92, 'fff8dc'), (130, 'e8c880')]); s.halo(288, 74, 330, 'fffbe8', .7); r = rnd(1062); g = s.Y > 134; s.tones(g, .5 + .35 * s.noise(60, 4, 4, seed=1063), ramp('6a4c28', 'a47c44', 'd4ac68', 'f8dca0')); [s.shaft([(288 + a * 14, 60), (288 + a * 22, 60), (288 + a * 90, 180), (288 + a * 60, 180)], 'fffbe0', .16, 6) for a in (-5, -3, -1, 1, 3, 5)]
    HR = ('1c1a20', '3a2a22', '5a4030', '8a8890', 'c8c4c0', '6a3a24'); CO = (('4a1c18', '9a4438', 'd87a64'), ('1c3048', '3e6488', '7a9cbc'), ('4a3414', '9a7434', 'd8b060'), ('2c4030', '5a7c5c', '94b48c'), ('3a2444', '70507e', 'a884b4'), ('5a2c10', 'c86a2c', 'f8a45c'), ('3a3a42', '74747e', 'b0b0b8'))
    for y, h, st in ((138, 40, 15), (146, 52, 20)): [person(s, x + r.uniform(-3, 3), y + r.uniform(-1, 1), h * r.uniform(.9, 1.08), ramp(*CO[int(r.integers(7))]), hair=HR[int(r.integers(6))]) for x in np.arange(8, KW, st) if not 262 < x < 314]
    person(s, 81, 162, 70, ramp('3a1a1a', '7a3230', 'b85a4c', 'e09a80'), hair='4a4a50'); bl = s.poly([(70, 136), (66, 116), (74, 106), (88, 106), (96, 116), (92, 136), (81, 140)]); s.solid(bl, ramp('4a2018', '98483a', 'd08464', 'f4c49c'), 4, tex=1, seed=1064); [s.paint(bl & s.rect(a, 100, a + 2, 142), 'f4e0c0', .7) for a in (72, 80, 88)]; [s.paint(bl & s.rect(60, b, 100, b + 2), 'f4e0c0', .7) for b in (114, 124, 133)]; KD = ramp('14304e', '2e5c8e', '5a8cc0', '9cc0e4')
    [person(s, x, 160 + (i % 2) * 3, 72 + (i % 3) * 3, KD, hair=('26262e', '5a3a2a', '1c1a20', '3a2a22', '2a2a34', '6a4a34')[i]) for i, x in enumerate((136, 164, 192, 384, 412, 440))]; _yuan20(s, 482, 166, 86, spear=True); [person(s, x, 163, h, ramp(*CO[c]), hair=q) for x, h, c, q in ((32, 74, 5, '3a2a22'), (536, 78, 6, 'a8a8b0'), (560, 70, 4, 'd0ccc8'))]; s.solid(s.rect(20, 132, 44, 144), ramp('6a4420', 'b88048', 'e8b87c'), 2); [s.solid(s.ell(24 + i * 6, 131, 4, 4), ramp('a84a10', 'f0862c', 'ffc070'), 2) for i in range(4)]
    taeha(s, 222, 178, 112, pose='ready'); hanryeong(s, 356, 180, 118, flip=True, pose='hand'); s.halo(288, 124, 110, 'ffe070', .4); _hs17(s, 288, 186, 108, 'out'); s.motes(120, (0, 0, 576, 160), ('fffbe0', 'ffe8a0', 'ffffff'), 1065, (1, 2), .6); return s

def _scr21(s, x0, y0, x1, y1):
    """관제실의 켜진 화면: 물빛, 가로줄"""
    s.solid(s.rect(x0 - 9, y0 - 8, x1 + 9, y1 + 9), ramp('0a1012', '242e32', '465458', '7a8a8e'), 4); m = s.rect(x0, y0, x1, y1); s.tones(m, .45 + .4 * np.clip(1 - np.hypot((s.X - (x0 + x1) / 2) / (x1 - x0), (s.Y - (y0 + y1) / 2) / (y1 - y0)), 0, 1) + .1 * s.noise(30, 6, 3, seed=1101), ramp('24464e', '4a7c84', '86b4b8', 'c4e4e4')); s.emis[m] = .10; return m
def _tags21(s, x, y, k, who=0):
    """이름표 목걸이"""
    c = ('e4ecea', 'f4eedc')[who]; s.solid(s.poly([(x - 7 * k, y), (x + 7 * k, y), (x + 7 * k, y + 19 * k), (x - 7 * k, y + 19 * k)]), ramp('8a9a9a', c, 'ffffff'), 2); s.paint(s.rect(x - 4 * k, y + 3 * k, x + 4 * k, y + 11 * k), '9ab0b4'); s.paint(s.ell(x, y + 6.4 * k, 2 * k, 2.2 * k), 'd8b49a'); s.paint(s.ell(x, y + 5 * k, 2.3 * k, 1.7 * k), ('2a2624', '4a3226')[who]); s.paint(s.rect(x - 3 * k, y + 9 * k, x + 3 * k, y + 11 * k), 'f0f4f0'); s.paint(s.rect(x - 5 * k, y + 13.4 * k, x + 5 * k, y + 14.8 * k), '3a4a50'); s.paint(s.rect(x - 5 * k, y + 16 * k, x + 2 * k, y + 17 * k), '7a8a8e')

@key
def riv_film():
    """빨간 불이 켜진 화면 속에 두 사람이 의자 하나에 반씩 걸터앉아 이쪽을 본다. 화면 앞의 두 뒷모습"""
    s = Key(1101, sun=(0, -.8), rimdir=(0, -1), rimcol='c8ecf0', rimk=1.1); s.tones(s.Y > -1, .3 + .25 * s.noise(50, 20, 3, seed=1102), ramp('060a0c', '121c20', '24343a')); X = 288; m = _scr21(s, 150, 14, 426, 140); s.halo(X, 80, 330, '9ad0d8', .20)
    for a, b in ((8, 118), (458, 568)): s.solid(s.rect(a, 26, b, 104), ramp('0a1012', '242e32', '465458'), 4); s.paint(s.rect(a + 7, 33, b - 7, 97), '05080a')
    # 화면 속: 물 새는 벽과 두 사람
    s.paint(m & s.rect(150, 112, 426, 140), '3a686e', .5); [s.paint(m & s.rect(a, 14, a + 2, 112), '4a7c84', .6) for a in (186, 240, 348, 398)]; s.solid(m & s.rect(222, 108, 356, 118), ramp('1c343a', '3a5c62', '6a9296'), 3)
    def sit21(x, y, hair, coat, d, glasses):
        s.solid(m & s.poly([(x - 27, 140), (x - 29, y + 40), (x - 18, y + 27), (x + 18, y + 27), (x + 29, y + 40), (x + 27, 140)]), ramp('5a8086', coat, 'e4f4f2', 'ffffff'), 7); s.solid(m & s.poly([(x - 7, y + 24), (x + 7, y + 24), (x, y + 44)]), ramp('4a6a70', '86a8aa', 'b8d4d2'), 2); s.solid(s.rect(x - 5, y + 14, x + 5, y + 28), ramp('8aa09a', 'c0d0c4', 'e8f0e4'), 2)
        if not glasses: s.solid(s.ell(x, y + 6, 19, 20) | s.poly([(x - 19, y + 4), (x + 19, y + 4), (x + 21, y + 30), (x + 12, y + 33), (x - 12, y + 33), (x - 21, y + 30)]), ramp('16262a', hair, '4a6266'), 5, tex=1, seed=1103)
        s.solid(s.ell(x, y, 14.5, 17), ramp('8aa09a', 'ccdcd0', 'f0f8ec', 'ffffff'), 5); s.solid((s.ell(x, y - 7, 17, 14) & ~s.ell(x + d * 3, y + 6, 14, 13)) | s.poly([(x - 15, y - 8), (x + 15, y - 8), (x + 9, y - 2), (x + 2, y - 5), (x - 5, y - 1), (x - 13, y - 1)]), ramp('16262a', hair, '4a6266'), 4, tex=1.2, seed=1104)
        for q in (-1, 1): s.paint(s.curve([(x + q * 6 - 2.6, y + 2, 1), (x + q * 6, y + (.4 if not glasses else 2.4), 1), (x + q * 6 + 2.6, y + 2, 1)], 1.8), '1c3034')
        s.paint(s.curve([(x - 5, y + 8.6, 1), (x, y + (12.4 if not glasses else 10.4), 1), (x + 5, y + 8.6, 1)], 2), '3a4c4e')
        if glasses: [s.paint((np.abs(np.hypot(s.X - x - q * 6.2, s.Y - y - 1.6) - 5) < 1), '24383c') for q in (-1, 1)]; s.paint(s.rect(x - 1.4, y + 1, x + 1.4, y + 2.2), '24383c'); s.paint(s.line([(x - 11, y + 1), (x - 16, y - 1)], 2), '24383c'); s.paint(s.ell(x - 14.4, y - .4, 2.6, 2), 'e8c070', 1, .3)
    sit21(262, 58, '2a4046', 'b4ccca', 1, True); sit21(316, 62, '3a4c4c', 'c8d8d0', -1, False); s.solid(s.curve([(334, 104, 1), (348, 92, 1), (344, 78, .8)], 8), ramp('5a8086', 'c8d8d0', 'ffffff'), 2); s.solid(s.ell(344, 74, 5, 6), ramp('8aa09a', 'ccdcd0', 'f0f8ec'), 2); s.paint(s.line([(342, 73), (346, 76)], 1), '3a62a0')
    [s.paint(m & (s.Y.astype(int) == y), '1c343a', .30) for y in range(14, 141, 3)]; s.paint(m & s.rect(150, 96, 426, 98), 'e8ffff', .16)
    s.paint(s.ell(446, 20, 5, 5), 'ff4434', 1, 1); s.halo(446, 20, 70, 'ff4030', .9); s.solid(s.rect(0, 146, KW, 158), ramp('1c1612', '4a3c2e', '7a6650'), 3); s.solid(s.rect(398, 128, 474, 147), ramp('141c1e', '36444a', '5c6e74'), 3); [s.paint(s.ell(410 + a * 10, 136, 2.4, 2.4), c, 1, .8) for a, c in enumerate(('ff4434', 'ffd070', '8af0a0'))]; s.paint(s.rect(440, 132, 468, 140), 'f4ecc8'); [s.paint(s.rect(a, 134, a + 5, 138), '4a4a58') for a in (443, 450, 459)]; s.paint(s.rect(0, 124, 148, 126), 'b8342c', .7); s.paint(s.rect(476, 124, KW, 126), 'b8342c', .7)
    taeha(s, 116, 206, 128, pose='low'); hanryeong(s, 462, 208, 134, flip=True, pose='pocket', wind=.1); s.motes(50, (150, 10, 430, 150), ('d8f4f4', 'ffffff'), 1105, (1, 1), .5); return s

@key
def riv_tenth():
    """붉은 물이 무릎까지 찬 복도. 하얀 머리의 아이가 손목에서 뽑은 실로 다른 아이의 가슴을 꿰맨다"""
    s = Key(1111, sun=(.2, -.8), rimdir=(.2, -1), rimcol='ff9a80', rimk=.9); X = 288; r = rnd(1112); s.tones(s.Y > -1, .3 + .25 * s.noise(40, 16, 3, seed=1113), ramp('080a0c', '182226', '34464a'))
    s.solid(s.poly([(0, 0), (204, 34), (204, 112), (0, 164)]), ramp('0c1416', '24343a', '4a6066'), 6, tex=1, texs=(18, 8), seed=1114); s.solid(s.poly([(KW, 0), (372, 34), (372, 112), (KW, 164)]), ramp('0c1416', '24343a', '4a6066'), 6, tex=1, texs=(18, 8), seed=1115); s.paint(s.rect(204, 34, 372, 112), '04070a'); s.tones(s.poly([(0, 0), (KW, 0), (372, 34), (204, 34)]), .3 * (s.Y > -1), ramp('05080a', '141c20'))
    for a, b, q in ((120, 22, 7), (470, 24, 7), (222, 37, 3.4)): s.paint(s.ell(a, b, q, q), 'ff5038', 1, 1); s.halo(a, b, q * 24, 'ff3020', .75)
    s.shaft([(120, 18), (120, 26), (KW, 128), (KW, 46)], 'ff4030', .24, 7); s.shaft([(470, 20), (470, 28), (0, 134), (0, 60)], 'ff4030', .18, 7)
    w = s.Y > 116; s.tones(w, .28 + .5 * s.noise(60, 3, 4, seed=1116) * np.clip(1 - np.abs(s.X - X) / 330, .2, 1), ramp('140608', '3a1012', '7a2420', 'c8523c')); [s.paint(s.rect(x, y, x + a, y + 1), 'ff9a80', .6, .1) for x, y, a in zip(r.uniform(0, KW, 90), r.uniform(118, 180, 90), r.uniform(8, 44, 90))]; [s.paint(s.ell(x, y, 1.6, 1), 'b8b4ac', .8) for x, y in zip(r.uniform(0, KW, 90), r.uniform(6, 178, 90))]
    s.halo(X - 14, 84, 190, 'ffffff', .42)
    # 누운 아이: 잠옷 소매, 품의 책
    s.solid(s.poly([(X + 2, 106), (X + 96, 116), (X + 104, 128), (X + 90, 138), (X + 4, 132)]), ramp('1c2a3c', '3c5474', '6a88ac', 'a4c0d8'), 6); [s.paint(s.line([(X + a, 108 + a * .1), (X + a - 3, 134)], 1), 'a4c0d8', .5) for a in (24, 40, 56, 72)]; s.solid(s.poly([(X + 22, 100), (X + 60, 104), (X + 58, 126), (X + 20, 121)]), ramp('3a2414', '7a4e2c', 'b88050'), 3); s.paint(s.line([(X + 27, 107), (X + 52, 110)], 2), 'e8c888', .9)
    s.solid(s.ell(X + 112, 114, 15, 14), ramp('8a6a5a', 'd8bca8', 'f8e8d8'), 5); s.solid((s.ell(X + 116, 109, 18, 14) & ~s.ell(X + 104, 118, 13, 12)), ramp('0c2218', '1c4630', '3a7a54', '6ab084'), 4, tex=1.2, seed=1117); s.solid(s.curve([(X + 88, 124, 1), (X + 104, 138, 1), (X + 92, 150, .8)], 8), ramp('1c2a3c', '3c5474', '6a88ac'), 2)
    # 하얀 머리의 아이
    WH = ramp('8a8a98', 'd4d6e0', 'ffffff', 'ffffff'); s.solid(s.poly([(X - 56, 138), (X - 52, 104), (X - 36, 86), (X - 12, 88), (X - 2, 106), (X + 2, 138)]), ramp('1a1a24', '3a3c4c', '686c80', 'a4a8bc'), 6); s.solid(s.ell(X - 22, 66, 20, 21), ramp('a88878', 'ecd4c4', 'fff4ec'), 5); s.solid((s.ell(X - 27, 60, 25, 23) & ~s.ell(X - 10, 72, 15, 15)) | s.poly([(X - 50, 58), (X - 38, 60), (X - 36, 92), (X - 52, 88)]), WH, 5, tex=1.6, texs=(3, 7), seed=1118); s.paint(s.curve([(X - 13, 66, 1), (X - 8, 68, 1), (X - 4, 66, 1)], 2), '1a1a20'); s.paint(s.line([(X - 9, 77), (X - 3, 77)], 1), '8a5a50')
    s.solid(s.curve([(X - 10, 96, 1), (X + 14, 82, 1), (X + 34, 88, .9)], 11), ramp('1a1a24', '3a3c4c', '686c80'), 3); s.solid(s.ell(X + 38, 90, 6, 5.4), ramp('a88878', 'ecd4c4', 'fff4ec'), 2); s.solid(s.curve([(X - 30, 98, 1), (X - 18, 118, 1), (X + 8, 118, .9)], 11), ramp('1a1a24', '3a3c4c', '686c80'), 3); s.solid(s.ell(X + 12, 117, 6, 5), ramp('a88878', 'ecd4c4', 'fff4ec'), 2)
    # 실: 손목에서 가슴으로 왼쪽 세 번
    for L in ([(X + 32, 86), (X + 44, 60), (X + 74, 76), (X + 70, 108)], [(X + 34, 90), (X + 58, 78), (X + 78, 96), (X + 66, 112)], [(X + 12, 114), (X + 40, 98), (X + 62, 104), (X + 68, 114)]): C = [(a, b, 1) for a, b in L]; s.paint(s.curve(C, 5), 'ffffff', .25, .4); s.paint(s.curve(C, 1.6), 'ffffff', 1, 1)
    [s.paint(s.line([(X + 62 + i * 6, 110 + i), (X + 68 + i * 6, 118 + i)], 2), 'ffffff', 1, 1) for i in range(3)]; s.halo(X + 68, 112, 54, 'ffffff', .8); lo = s.poly([(X - 70, 134), (X + 130, 134), (X + 150, 160), (X - 84, 160)]); s.tones(lo, .35 + .5 * s.noise(40, 3, 3, seed=1119), ramp('1c0a0c', '5a1c1a', 'a84034')); s.paint(s.rect(X - 72, 134, X + 126, 135), 'ffc0b0', .8, .2)
    [s.paint(s.Y.astype(int) == y, '000000', .16) for y in range(0, KH, 3)]; [s.paint(s.rect(20 + i * 8 + (i // 2) * 5, 160, 26 + i * 8 + (i // 2) * 5, 162), 'f4f8f4', .8) for i in range(6)]; return s

@key
def riv_tied():
    """벽도 없이 서 있는 문. 이어 묶은 이름표 목걸이 둘이 손잡이를 잡고 있고, 그 앞에 신발 두 켤레가 가지런하다"""
    s = Key(1121, sun=(0, -.4), rimdir=(0, -.6), rimcol='d8f4f8', rimk=1.1); X = 288; r = rnd(1122); s.tones(s.Y > -1, .25 + .3 * s.noise(80, 30, 3, seed=1123), ramp('060c10', '12222a', '2a424c')); s.halo(X, 78, 300, '9ad8e8', .55); w = s.Y > 134; s.tones(w, .3 + .5 * s.noise(70, 3, 4, seed=1124) * np.clip(1.2 - np.abs(s.X - X) / 260, .25, 1), ramp('0a161c', '1e3a44', '4a7c88', 'b4e4ec'))
    [s.shaft([(X + a * 30, 140), (X + a * 36, 140), (X + a * 130, 184), (X + a * 100, 184)], 'd8f8ff', .22, 6) for a in (-3, -2, -1, 1, 2, 3)]; s.paint(s.rect(X - 47, 6, X + 47, 142), 'e8fcff', 1, 1); s.solid(s.poly([(X - 54, 0), (X + 54, 0), (X + 54, 142), (X + 45, 142), (X + 45, 9), (X - 45, 9), (X - 45, 142), (X - 54, 142)]), ramp('3a2c1a', '7a6240', 'b89c6a', 'e4cc98'), 3)
    s.solid(s.rect(X - 43, 11, X + 43, 138), ramp('2a1c10', '5a4028', '8a6a44', 'b89464'), 6, tex=1.4, texs=(3, 22), seed=1125); [s.solid(s.rect(X + a, b, X + a + 34, b + 48), ramp('24180c', '4a3420', '74583a'), 4) for a in (-38, 4) for b in (18, 78)]
    s.solid(s.ell(X + 31, 74, 7, 7), ramp('6a4a18', 'c89a40', 'ffe08a', 'fffbe0'), 3); LN = ramp('1c4460', '3c7cac', '7ab8e0')
    for i in range(3): s.solid(np.abs(np.hypot((s.X - X - 31) / 1.5, s.Y - 70 - i * 4.4) - 8.4) < 1.5, LN, 1)
    s.solid(s.curve([(X + 28, 82, 1), (X + 16, 92, 1), (X + 15, 104, 1)], 3), LN, 1); s.solid(s.curve([(X + 34, 82, 1), (X + 44, 94, 1), (X + 42, 108, 1)], 3), LN, 1); _tags21(s, X + 14, 100, 1.05, 0); _tags21(s, X + 40, 104, 1.05, 1); s.halo(X + 28, 98, 80, 'fff4dc', .65)
    for x, c, k in ((X - 40, ('140f0e', '3a2c28', '6a544c'), 1.25), (X - 4, ('4a2418', '8a4a34', 'c87c5c'), 1.05)):
        for d in (0, 13): s.solid(s.ell(x + d * k, 156, 5 * k, 7 * k), ramp(*c), 3); s.paint(s.ell(x + d * k, 152.6, 3 * k, 2.8 * k), '08080a')
    s.paint(s.ell(X - 10, 164, 58, 3), '0a161c', .5); [s.paint(s.rect(x, y, x + a, y + 1), 'c8f0f8', .5, .1) for x, y, a in zip(r.uniform(0, KW, 60), r.uniform(138, 178, 60), r.uniform(8, 40, 60))]
    taeha(s, 178, 194, 132, pose='low'); hanryeong(s, 412, 196, 138, flip=True, pose='hand', wind=.4); s.motes(70, (120, 4, 460, 150), ('e8fcff', 'ffffff'), 1126, (1, 1), .7); return s

@key
def riv_table():
    """받침 위에서 김이 오르는 냄비와 밥 네 그릇. 마주 앉은 두 사람, 건너편 빈 자리에 이름표 목걸이 둘이 놓여 있다"""
    s = Key(1131, sun=(0, -.9), rimdir=(0, -1), rimcol='ffe4a8', rimk=1.1); X = 288; r = rnd(1132); s.tones(s.Y > -1, .5 + .2 * s.noise(60, 30, 3, seed=1133), ramp('3a261a', '7a5638', 'b8885a', 'e4bc88')); s.halo(X, 40, 330, 'ffdc98', .75)
    s.paint(s.rect(206, 10, 370, 78), '0c1628'); [s.paint(s.rect(x, y, x + 2, y + 2), 'ffd488', .95, .7) for x, y in zip(r.uniform(210, 366, 34), r.uniform(40, 76, 34))]; [s.paint(s.poly([(a, 78), (a, b), (a + 20, b), (a + 20, 78)]), '141f34', .8) for a, b in ((208, 56), (232, 48), (262, 58), (300, 44), (330, 54))]; [s.solid(m, ramp('6a4a30', 'c8a878', 'f4dcb0'), 2) for m in (s.rect(200, 5, 376, 11), s.rect(200, 77, 376, 85), s.rect(200, 5, 207, 85), s.rect(369, 5, 376, 85), s.rect(285, 10, 291, 78))]
    s.solid(s.rect(470, 6, 560, 150), ramp('8a8478', 'ccc8ba', 'f4f0e2'), 6); s.paint(s.rect(470, 60, 560, 62), '6a6458'); s.paint(s.rect(476, 30, 480, 52), '6a6458'); s.paint(s.rect(476, 72, 480, 98), '6a6458'); [s.solid(s.rect(a, b, a + 15, b + 13), ramp(*c), 1) for a, b, c in ((494, 18, ('b89a30', 'f0d060', 'fff0a8')), (520, 26, ('a8604a', 'e8a088', 'ffd4c4')), (502, 40, ('4a7a94', '94c4dc', 'd4ecf8')))]
    # 빈 의자 둘
    for x in (222, 354): s.solid(s.rect(x - 22, 82, x + 22, 98), ramp('3a2414', '7a5230', 'b08050'), 3); [s.solid(s.rect(x + a, 82, x + a + 4, 130), ramp('3a2414', '7a5230', 'b08050'), 2) for a in (-22, 18)]
    s.solid(s.poly([(140, 112), (436, 112), (500, 158), (76, 158)]), ramp('5a3418', 'a87040', 'e0a868', 'ffd8a0'), 5, tex=1, texs=(40, 3), seed=1134); s.solid(s.rect(76, 158, 500, 166), ramp('3a2010', '6a4224', '9a6a40'), 2)
    s.solid(s.ell(X, 140, 56, 11), ramp('1c2628', '46565c', '8a9ca4'), 3); [s.paint(s.ell(X + 50 * np.cos(q), 140 + 9.4 * np.sin(q), 4, 2.4), 'b8c8d0', 1, .1) for q in np.arange(0, 6.2, .785)]
    PB_ = ramp('16305a', '2e5ca0', '5a90d8', 'a8d0f8'); s.solid(s.poly([(X - 46, 104), (X + 46, 104), (X + 43, 136), (X + 30, 141), (X - 30, 141), (X - 43, 136)]), PB_, 7); s.solid(s.ell(X, 104, 47, 9), PB_, 2); s.solid(s.ell(X, 104, 42, 7), ramp('5a2c0c', '9a5418', 'd88a34', 'ffc878'), 3, tex=1.4, texs=(6, 2), seed=1135); [s.solid(s.ell(X + a, 103 + b, 5, 2.4), ramp(*c), 1) for a, b, c in ((-22, 0, ('b86a18', 'f0a838', 'ffe08a')), (-4, 2, ('c89a48', 'f0d088', 'fff4c8')), (14, -1, ('b84a18', 'f08038', 'ffc088')), (28, 1, ('c89a48', 'f0d088', 'fff4c8')))]; [s.solid(s.rect(X + a, 112, X + a + 11, 119), PB_, 2) for a in (-58, 47)]
    for i in range(5): x = X - 26 + i * 13; s.paint(s.curve([(x, 98, .8), (x + 6, 82, 1), (x - 5, 64, 1), (x + 5, 46, .7), (x, 30, .3)], 5), 'fff8e8', .22, .15)
    for x, y in ((196, 124), (380, 124), (150, 146), (426, 146)): s.solid(s.ell(x, y, 17, 9), ramp('9a8c78', 'e8e0d0', 'ffffff'), 3); s.solid(s.ell(x, y - 6, 14, 7), ramp('d8d4c8', 'fbfaf2', 'ffffff'), 3, tex=.8, texs=(2, 2), seed=int(x)); s.paint(s.curve([(x, y - 12, .7), (x + 3, y - 22, 1), (x - 2, y - 32, .4)], 3), 'fff8e8', .25, .1)
    for x, q in ((228, 0), (348, 1)): s.solid(s.curve([(x - 12, 128, 1), (x - 4, 118, 1), (x + 8, 119, 1), (x + 10, 128, 1)], 2.4), ramp('1c4460', '3c7cac', '7ab8e0'), 1); _tags21(s, x, 124, .95, q)
    s.paint(s.line([(X, 0), (X, 8)], 2), '241a14'); s.solid(s.poly([(X - 18, 18), (X - 8, 6), (X + 8, 6), (X + 18, 18)]), ramp('6a4020', 'b87840', 'f0b878'), 3); s.paint(s.ell(X, 20, 7, 4), 'fffbe0', 1, 1); s.halo(X, 22, 150, 'ffe4a0', .7); seated(s, 104, 200, 118, 'taeha'); seated(s, 470, 202, 124, 'hanryeong'); s.motes(50, (120, 20, 460, 110), ('fff4d0', 'ffffff'), 1136, (1, 1), .6); return s

# ---------------------------------------------------------------- 22챕터
def _ktxt(t, quad, sc=4):
    """한글 글자 가면. quad = 왼위, 오른위, 오른아래, 왼아래 (원근)"""
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/opentype/unifont/unifont.otf', 16); w = int(f.getlength(t)) + 2; im = Image.new('L', (w, 18), 0); ImageDraw.Draw(im).text((0, 0), t, fill=255, font=f); im = im.resize((w * sc, 18 * sc), Image.NEAREST); S = [(0, 0), (w * sc, 0), (w * sc, 18 * sc), (0, 18 * sc)]; A, B = [], []
    for (x, y), (u, v) in zip(quad, S): A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
    c = np.linalg.solve(np.array(A, float), np.array(B, float)); return np.asarray(im.transform((KW, KH), Image.PERSPECTIVE, tuple(c), Image.BILINEAR)) > 118
def _star22(s, x, y, r, w=4, glow=1.0):
    for i in range(5): t = -np.pi / 2 + i * 2 * np.pi / 5; m = s.curve([(x, y, 1), (x + np.cos(t) * r, y + np.sin(t) * r, .8)], w); s.paint(m, 'ffffff', 1, glow)
    s.halo(x, y, r * 4, 'e8f0ff', .7 * glow)
def _ink22(s, n, seed, box=(0, 0, 576, 180), k=1.0, away=None):
    """까만 눈: 부스러진 글자의 획. 가로획, 세로획, 꺾인 획, 점"""
    r = rnd(seed)
    for _ in range(n):
        x, y, q, t = r.uniform(box[0], box[2]), r.uniform(box[1], box[3]), r.uniform(1.6, 6.5) * k, r.uniform(-.6, .6); g = int(r.integers(4))
        if away and abs(x - away[0]) < away[2] and abs(y - away[1]) < away[3]: continue
        P = ([(x - q, y), (x + q, y + t * 2)], [(x, y - q), (x + t * 2, y + q)], [(x - q, y - q * .6), (x + q * .7, y - q * .6), (x + q * .5, y + q)], [(x, y), (x + 1, y + 1)])[g]; s.paint(s.line(P, 1 if q < 3.4 * k else 2), '08090e', r.uniform(.7, 1))
def _heap22(s, x, y, w, h, seed): m = s.ell(x, y, w, h) & (s.Y < y + 1); s.solid(m, ramp('06070a', '16181f', '30343f', '5a606e'), 4, tex=1.6, texs=(4, 2), seed=seed)

@key
def snw_rain():
    """비긴 줄이 용이 되어 하늘로 올라간다. 양쪽 마을에 비가 오고, 물이 든 개울을 사이에 두고 두 사람이 서 있다"""
    s = Key(1201, sun=(.1, -.9), rimdir=(0, -1), rimcol='fff4c8', rimk=1.0); r = rnd(1202); s.sky([(0, '1c2c38'), (50, '3e5a66'), (96, '7c9c98'), (124, 'b8c4a0')]); s.halo(300, 34, 330, 'fff0b8', .55); s.tones(s.Y < 60, .45 + .5 * (s.noise(70, 14, 4, seed=1203) - .5), ramp('1a2832', '34505c', '587a80', '9cb8b0')); [s.shaft([(300 + a * 26, 20), (300 + a * 32, 20), (300 + a * 110, 150), (300 + a * 80, 150)], 'fff4c8', .13, 7) for a in (-3, -1.6, .6, 2.2)]
    for a, y, c in (([(0, 112), (90, 92), (170, 108), (250, 96), (340, 108), (430, 90), (520, 106), (KW, 96)], 134, ('26382c', '4a6448', '7c946c')), ([(0, 124), (120, 112), (230, 122), (350, 116), (470, 124), (KW, 114)], 140, ('2a2c1c', '565430', '8c8650'))): s.solid(s.poly(a + [(KW, y), (0, y)]), ramp(*c), 6, tex=1, texs=(12, 4), seed=1204)
    for x, y, k in ((34, 132, 1.1), (92, 128, .9), (150, 130, .8), (430, 130, .8), (486, 128, .9), (546, 132, 1.1)): s.solid(s.rect(x - 15 * k, y - 13 * k, x + 15 * k, y), ramp('3a2a1a', '7a5c3c', 'b08c5c'), 3); s.paint(s.rect(x - 4 * k, y - 11 * k, x + 4 * k, y), '1c120a'); s.solid(s.poly([(x - 22 * k, y - 11 * k), (x - 12 * k, y - 25 * k), (x + 12 * k, y - 25 * k), (x + 22 * k, y - 11 * k)]), ramp('4a3c1c', '8c7638', 'c8b05c'), 4, tex=1.4, texs=(2, 8), seed=int(x))
    g = s.Y > 130; s.tones(g, .45 + .4 * s.noise(40, 5, 4, seed=1205), ramp('241c10', '4a3c20', '7a6838', 'a89858')); wq = s.poly([(268, 130), (312, 130), (372, KH), (204, KH)]); s.tones(wq, .35 + .5 * s.noise(20, 3, 4, seed=1206), ramp('1a3038', '3c6470', '7cacb0', 'd8f0e4')); [s.paint(s.rect(x, y, x + a, y + 1), 'e8f8f0', .5, .1) for x, y, a in zip(r.uniform(0, KW, 70), r.uniform(136, 178, 70), r.uniform(5, 26, 70))]
    # 사람들: 진 데 없이 다 주저앉아 하늘을 본다
    CO = (('4a3a24', '8a744c', 'c8b080'), ('3a4434', '6a785c', 'a0ac88'), ('4a2a20', '8a5440', 'c08870'), ('2c3a44', '58707c', '90a8b0'))
    for x in [*np.arange(14, 210, 17), *np.arange(370, 570, 17)]: y = 148 + r.uniform(-3, 5); d = 1 if x < 288 else -1; s.solid(s.ell(x, y, 7, 8), ramp(*CO[int(r.integers(4))]), 3); s.solid(s.ell(x + d * 1.4, y - 11, 4, 4.4), ramp('8a5c44', 'd0a07c', 'f0ccac'), 2); s.paint(s.ell(x - d * .4, y - 13, 4.2, 3.2), ('1c1814', '4a4440', 'c8c4bc')[int(r.integers(3))]); r.random() < .5 and (s.solid(s.curve([(x + d * 5, y - 3, 1), (x + d * 11, y - 14, .8)], 3), ramp(*CO[int(r.integers(4))]), 1), s.paint(s.ell(x + d * 11.6, y - 16, 1.8, 1.8), 'e4bc98'))
    # 짚의 용
    ST = ramp('5a3c10', '9c7228', 'd8ac4c', 'f8dc8c', 'fffbdc'); T = np.linspace(0, 1, 90); P = [(4 + 470 * t, 74 - 46 * t + 30 * np.sin(t * 10.4 + .6) * (1 - .35 * t), .62 + .5 * np.sin(np.pi * min(1, t * 1.15))) for t in T]; s.solid(s.curve(P, 27), ST, 10, tex=1.8, texs=(3, 3), seed=1207, rim=1.2)
    for i in range(3, 87, 3): (x, y, q), (x2, y2, _) = P[i], P[i + 1]; n = np.hypot(x2 - x, y2 - y); nx, ny = -(y2 - y) / n, (x2 - x) / n; w = 13.5 * q; s.paint(s.line([(x + nx * w - (x2 - x), y + ny * w - (y2 - y)), (x - nx * w + (x2 - x) * 1.4, y - ny * w + (y2 - y) * 1.4)], 2), '7a5418', .8); s.solid(s.poly([(x - nx * w - 3, y - ny * w), (x - nx * w + 4, y - ny * w), (x - nx * (w + 11) - (x2 - x) * 1.6, y - ny * (w + 11) - (y2 - y))]), ST, 1); i % 6 == 0 and s.paint(s.line([(x + nx * w * .6, y + ny * w * .6), (x + nx * (w + 12) - 3, y + ny * (w + 12) + 4)], 1), 'e8c468')
    hx, hy = 488, 34; s.solid(s.poly([(hx - 38, hy - 16), (hx - 8, hy - 22), (hx + 22, hy - 13), (hx + 56, hy - 6), (hx + 60, hy + 3), (hx + 30, hy + 8), (hx - 6, hy + 14), (hx - 36, hy + 14)]), ST, 9, tex=1.4, texs=(8, 2), seed=1208); s.solid(s.poly([(hx - 26, hy + 13), (hx + 8, hy + 13), (hx + 44, hy + 16), (hx + 40, hy + 24), (hx + 4, hy + 25), (hx - 24, hy + 22)]), ST, 5, base=.35); s.paint(s.poly([(hx + 2, hy + 12), (hx + 50, hy + 6), (hx + 42, hy + 17), (hx + 4, hy + 15)]), '4a1c10'); [s.paint(s.poly([(hx + 14 + i * 9, hy + 9.6 - i), (hx + 19 + i * 9, hy + 9 - i), (hx + 17 + i * 9, hy + 15)]), 'fff4d8') for i in range(4)]
    s.paint(s.ell(hx + 4, hy - 7, 6, 4.4), '3a2008'); s.paint(s.ell(hx + 5, hy - 7, 3.4, 3.6), 'fffbe0', 1, 1); s.halo(hx + 5, hy - 7, 40, 'fff0b0', .8); [s.solid(s.curve([(hx - 12 - i * 8, hy - 18, 1), (hx - 26 - i * 9, hy - 30 - i * 2, .8), (hx - 44 - i * 9, hy - 28 - i * 4, .3)], 6), ST, 2) for i in (0, 1)]; [s.solid(s.curve([(hx + 48, hy + q * 6, .7), (hx + 70, hy + q * 14 - 4, .5), (hx + 84, hy + q * 6 - 14, .2)], 3.4), ST, 1) for q in (-1, 1)]; [s.solid(s.curve([(hx - 34 + i * 3, hy + a, 1), (hx - 52 - i * 4, hy + a * 1.8 + 3, .7), (hx - 66 - i * 3, hy + a * 2.2, .2)], 6), ST, 1) for i, a in enumerate((-12, 2, 12))]
    s.solid(s.rect(281, 116, 295, 172), ramp('3a2010', '7a4c2a', 'b88050'), 4, tex=1.4, texs=(2, 14), seed=1209); s.solid(s.ell(288, 116, 8, 3), ramp('6a4020', 'b88050', 'e8b888'), 2); taeha(s, 182, 184, 92, pose='low'); hanryeong(s, 398, 186, 97, flip=True, pose='hand', wind=.3)
    for x, y, l in zip(r.uniform(0, KW + 40, 330), r.uniform(-10, 176, 330), r.uniform(7, 19, 330)): s.paint(s.line([(x, y), (x - l * .22, y + l)], 1), 'eafcff', .34, .05)
    return s

@key
def snw_sky():
    """잿빛 하늘을 끝에서 끝까지 채운 하얀 글씨. 부스러진 획이 까만 눈으로 내리는 서울, 다리 위에서 올려다보는 두 사람"""
    s = Key(1211, sun=(0, -.9), rimdir=(0, -1), rimcol='f4f8ff', rimk=1.2); r = rnd(1212); s.sky([(0, '2a303c'), (56, '4c5462'), (100, '7e8794'), (128, 'b4bac2')]); s.tones(s.Y < 112, .42 + .6 * (s.noise(90, 12, 4, seed=1213) - .5) + .1 * s.Y / 110, ramp('242a34', '3e4653', '626b79', '929aa6')); s.halo(288, 10, 420, 'e4ecff', .08)
    for t, q in (('가장 먼저 100층의 마지막 장을', [(4, 1), (536, 1), (502, 31), (40, 31)]), ('닫는 탑이 세계의 표지가 된다', [(52, 33), (494, 33), (466, 57), (82, 57)]), ('나머지 여섯 권의 원고는', [(116, 59), (430, 59), (414, 77), (134, 77)]), ('여백으로 소거된다', [(170, 78), (376, 78), (368, 93), (180, 93)])): m = _ktxt(t, q); s.paint(np.roll(m, (1, 1), (0, 1)), '1a202a', .8); s.paint(m, 'ffffff', 1, .16)
    _star22(s, 396, 85, 5.4, 2, .3)
    # 도시
    for y0, c, sd, n, w0 in ((126, ('4a525e', '6a727e', '8c949e'), 1214, 46, 11), (134, ('2c323c', '444c58', '666e7a'), 1215, 30, 17)):
        q = rnd(sd)
        for x in np.linspace(-10, KW, n): h, w = q.uniform(10, 34) * (1 if abs(x - 552) > 30 else .4), q.uniform(w0 * .7, w0 * 1.4); s.solid(s.rect(x, y0 - h, x + w, y0 + 8), ramp(*c), 2); s.paint(s.rect(x, y0 - h - 1, x + w, y0 - h + 1), '0c0e13'); y0 == 134 and [s.paint(s.rect(x + 3 + a * 5, y0 - h + 5 + b * 6, x + 5 + a * 5, y0 - h + 7 + b * 6), 'f0d8a0' if q.random() < .2 else '1e242c', .9) for a in range(int(w // 6)) for b in range(int(h // 7))]
    s.solid(s.poly([(543, 128), (545, -4), (561, -4), (563, 128)]), ramp('98a0b0', 'd4dae4', 'fbfcff', 'ffffff'), 4); s.halo(553, 90, 90, 'ffffff', .2); [s.paint(s.rect(544, y, 562, y + 1), 'a8b0c0', .8) for y in range(4, 128, 7)]; w = (s.Y > 136) & (s.Y < 158); s.tones(w, .4 + .5 * s.noise(50, 3, 4, seed=1216), ramp('1c242e', '3a4654', '66727e', 'b0bac4')); s.paint(s.rect(536, 137, 570, 157), 'f4f8ff', .35); _ink22(s, 90, 1217, (0, 0, 576, 92), .8); _ink22(s, 260, 1220, (0, 92, 576, 160), .9)
    # 다리 난간과 멈춘 사람들
    s.solid(s.rect(0, 156, KW, KH), ramp('14171d', '2c313a', '4a515d'), 4); s.solid(s.rect(0, 146, KW, 151), ramp('1a1d24', '3e4550', '6e7683'), 2); [s.solid(s.rect(x, 150, x + 3, 164), ramp('1a1d24', '3e4550', '6e7683'), 1) for x in range(4, KW, 22)]; [_heap22(s, x, 147, w, 5, 1218 + i) for i, (x, w) in enumerate(((60, 40), (330, 30), (520, 44)))]
    CO = (('2a1c1c', '6a4240', 'a07470'), ('1c2838', '40566e', '7890a8'), ('2c2a20', '6a6448', 'a09c78'), ('1e2c24', '46604e', '7c9884')); [person(s, x, 184, h, ramp(*CO[i % 4]), hair=('1c1a20', '3a2a22', '8a8890')[i % 3]) for i, (x, h) in enumerate(((26, 60), (66, 56), (104, 62), (150, 58), (418, 60), (456, 57), (500, 62), (546, 58)))]
    taeha(s, 238, 194, 104, pose='low'); hanryeong(s, 336, 196, 110, flip=True, pose='pocket', wind=.8); _ink22(s, 60, 1219, (0, 96, 576, 180), k=1.5, away=(288, 130, 84, 70)); return s

@key
def snw_tea():
    """거리의 화면이라는 화면에 같은 신사가 있다. 찻잔에서 김이 오르고, 그 앞으로 까만 눈이 내린다"""
    s = Key(1221, sun=(0, -.6), rimdir=(0, -1), rimcol='ffffff', rimk=1.2); r = rnd(1222); s.tones(s.Y > -1, .34 + .3 * s.noise(60, 30, 3, seed=1223), ramp('0a0c12', '1c212b', '363d4a')); X = 288; SK = ramp('9a7464', 'e0c0ac', 'fbeadc'); GR = ramp('5a5e68', '9ca0aa', 'd4d8e0'); BK = ramp('08090e', '1c1e28', '3a3e4c', '5c6274')
    def gent(x, y, k, m, full=False):
        s.solid(m & s.poly([(x - 44 * k, y + 64 * k), (x - 39 * k, y + 32 * k), (x - 14 * k, y + 21 * k), (x + 14 * k, y + 21 * k), (x + 39 * k, y + 32 * k), (x + 44 * k, y + 64 * k)]), BK, max(2, int(7 * k))); s.paint(m & s.poly([(x - 10 * k, y + 20 * k), (x + 10 * k, y + 20 * k), (x, y + 52 * k)]), 'f4f4f0'); s.paint(m & s.poly([(x - 3.4 * k, y + 24 * k), (x + 3.4 * k, y + 24 * k), (x + 4.4 * k, y + 50 * k), (x, y + 56 * k), (x - 4.4 * k, y + 50 * k)]), '5c2430'); s.paint(m & s.rect(x - 6 * k, y + 12 * k, x + 6 * k, y + 22 * k), 'c8a490')
        s.solid(m & s.ell(x, y, 15 * k, 18.6 * k), SK, max(2, int(5 * k))); s.solid(m & ((s.ell(x, y - 7 * k, 17 * k, 14.6 * k) & ~s.ell(x + 1.6 * k, y + 4.6 * k, 13.6 * k, 14.6 * k)) | s.ell(x - 14.6 * k, y - 2 * k, 2.8 * k, 7 * k) | s.ell(x + 14.6 * k, y - 2 * k, 2.8 * k, 7 * k)), GR, max(2, int(4 * k)), tex=1 if k > .6 else 0, texs=(2, 6), seed=1224)
        if k > .6: [s.paint(m & s.line([(x + q * 10 * k, y - 3.4 * k), (x + q * 3.6 * k, y - 2.6 * k)], 2), '6c6e76') for q in (-1, 1)]; [s.paint(m & s.rect(x + q * 6.4 * k - 2.6 * k, y + .6 * k, x + q * 6.4 * k + 2.6 * k, y + 2.4 * k), '2c3440') for q in (-1, 1)]; s.paint(m & s.line([(x, y + 1 * k), (x + 1.6 * k, y + 7 * k), (x - 1 * k, y + 7.6 * k)], 1), 'b08c78'); s.paint(m & s.line([(x - 4.4 * k, y + 11.6 * k), (x + 4.4 * k, y + 11.4 * k)], 1), '8a5448'); [s.paint(m & s.line([(x + q * 9 * k, y + 5 * k), (x + q * 6.6 * k, y + 11 * k)], 1), 'c4a08c', .8) for q in (-1, 1)]
        else: s.paint(m & s.rect(x - 8 * k, y, x + 8 * k, y + 2.6 * k), '5a5450', .7)
    def cup(x, y, k, m):
        W_ = ramp('8a8e9a', 'd8dce4', 'ffffff', 'ffffff'); s.solid(m & s.ell(x, y + 15 * k, 27 * k, 4.6 * k), W_, 2); s.solid(m & (np.abs(np.hypot(s.X - x - 17 * k, (s.Y - y - 3 * k)) - 6 * k) < 1.5 * k), W_, 1); s.solid(m & s.poly([(x - 18 * k, y - 6 * k), (x + 18 * k, y - 6 * k), (x + 12 * k, y + 11 * k), (x + 6 * k, y + 14 * k), (x - 6 * k, y + 14 * k), (x - 12 * k, y + 11 * k)]), W_, max(2, int(4 * k))); s.paint(m & s.ell(x, y - 6 * k, 18 * k, 4 * k), 'ffffff'); s.paint(m & s.ell(x, y - 5.6 * k, 15.6 * k, 3 * k), 'a8602c'); s.paint(m & s.ell(x - 4 * k, y - 6 * k, 6 * k, 1.2 * k), 'e8a868'); s.paint(m & s.rect(x - 17 * k, y - 1 * k, x + 17 * k, y + .4 * k), 'c8a050', .8)
    for x0, y0, x1, y1, k in ((8, 6, 78, 52, .46), (90, 26, 142, 62, .36), (14, 66, 66, 104, .36), (84, 74, 144, 116, .42), (434, 26, 486, 62, .36), (498, 6, 568, 52, .46), (432, 74, 492, 116, .42), (510, 66, 562, 104, .36)):
        s.solid(s.rect(x0 - 3, y0 - 3, x1 + 3, y1 + 3), ramp('08090c', '20242c', '404752'), 1); m = s.rect(x0, y0, x1, y1); s.paint(m, 'eceff0', 1, .28); gent((x0 + x1) / 2 - 5, y0 + 17 * k / .4, k, m); cup(x1 - 13 * k / .4, y1 - 9 * k / .4, k * .55, m); s.halo((x0 + x1) / 2, (y0 + y1) / 2, 60, 'f4f6fa', .22)
    s.solid(s.rect(154, 2, 422, 128), ramp('08090c', '20242c', '404752'), 4); m = s.rect(162, 9, 414, 121); s.paint(m, 'f2f4f2', 1, .22); s.tones(m, .62 + .3 * np.clip(1 - np.hypot((s.X - X) / 150, (s.Y - 50) / 80), 0, 1), ramp('b8bcc0', 'dcdfe0', 'f4f5f3', 'ffffff')); gent(X - 26, 46, 1.36, m); s.solid(m & s.rect(162, 112, 414, 121), ramp('5a3c28', '9a7450', 'd0a87c'), 2); cup(X + 66, 92, 1.36, m)
    s.solid(m & s.curve([(X + 30, 122, 1), (X + 40, 106, 1), (X + 78, 99, .9)], 13), BK, 3); s.solid(m & s.ell(X + 88, 97, 7, 6), SK, 3); [s.paint(m & s.curve([(X + 58 + i * 9, 80, .7), (X + 63 + i * 9, 64, 1), (X + 54 + i * 9, 46, 1), (X + 62 + i * 9, 28, .4)], 4), 'b8c0c8', .5) for i in range(3)]; [s.paint(m & (s.Y.astype(int) == y), 'a8b0b8', .22) for y in range(9, 122, 3)]; s.halo(X, 64, 260, 'f4f8ff', .3)
    # 길과 우산과 사람들
    g = s.Y > 134; s.tones(g, .3 + .5 * s.noise(60, 3, 4, seed=1225) * np.clip(1.3 - np.abs(s.X - X) / 260, .3, 1), ramp('10131a', '2a303b', '58616e', 'a8b2bc')); CO = (('2a1c1c', '6a4240', 'a07470'), ('1c2838', '40566e', '7890a8'), ('2c2a20', '6a6448', 'a09c78'), ('1e2c24', '46604e', '7c9884'))
    for i, x in enumerate(range(12, KW, 31)): 200 < x < 376 or person(s, x, 172 + (i % 2) * 6, 54 + (i % 3) * 4, ramp(*CO[i % 4]), hair=('1c1a20', '3a2a22', '8a8890')[i % 3])
    for x, y, c in ((74, 122, ('4a1814', 'a83c30', 'e87c68')), (452, 124, ('18304a', '34608c', '78a4cc')), (530, 120, ('4a3c14', 'a8882c', 'ecd070'))): s.solid(s.ell(x, y, 28, 14) & (s.Y < y), ramp(*c), 5); _heap22(s, x, y - 9, 13, 3, int(x))
    taeha(s, 234, 198, 104, pose='low'); hanryeong(s, 344, 200, 110, flip=True, pose='pocket', wind=.3); _ink22(s, 230, 1226, k=1.2, away=(X, 60, 92, 48)); _ink22(s, 46, 1227, k=2); return s

@key
def snw_foot():
    """별표의 끝에서 풀려 나온 실을 두 손이 같이 잡는다. 까만 서울 위로 작은 글씨 한 줄이 켜진다"""
    s = Key(1231, sun=(.2, -.9), rimdir=(.3, -1), rimcol='ffffff', rimk=1.4); r = rnd(1232); s.sky([(0, '05070d'), (70, '101722'), (130, '263142'), (160, '3a4656')]); s.stars(50, 70, 1233); s.tones((s.Y < 120) & (s.noise(100, 14, 4, seed=1234) > .56), .35 + .4 * s.noise(60, 8, 3, seed=1235), ramp('0c1119', '1c2532', '323e4e')); SX, SY = 372, 44
    m = _ktxt('소거된다', [(6, 2), (300, 6), (296, 70), (6, 76)]); s.paint(np.roll(m, (2, 2), (0, 1)), '0a0e16', .9); s.paint(m, 'ffffff', 1, .22); s.halo(150, 40, 260, 'dce8ff', .12); [s.paint(s.curve([(SX, SY, 1), (SX + np.cos(-np.pi / 2 + i * 1.2566) * 29, SY + np.sin(-np.pi / 2 + i * 1.2566) * 29, .8)], 8), 'ffffff', 1, .3) for i in range(5)]; s.halo(SX, SY, 120, 'f4f8ff', .32); m = _ktxt('같이 당기면', [(424, 40), (570, 36), (570, 58), (424, 62)]) | _ktxt('둘 다 열린다', [(424, 64), (570, 60), (570, 82), (424, 86)]); s.paint(np.roll(m, (1, 1), (0, 1)), '0a0e16', .9); s.paint(m, 'fff0b8', 1, .25)
    q = rnd(1236)
    for x in np.linspace(-10, KW, 52): h = q.uniform(5, 24); w = q.uniform(9, 17); s.paint(s.rect(x, 160 - h, x + w, KH), '0c1119'); [s.paint(s.rect(x + 2 + a * 4, 164 - h + b * 5, x + 4 + a * 4, 166 - h + b * 5), 'ffd890', .95, .7) for a in range(int(w // 5)) for b in range(int((h + 14) // 6)) if q.random() < .42]
    # 실: 별의 한 끝에서 두 손으로
    HX, HY = 266, 104; t = -np.pi / 2 + 3 * 2 * np.pi / 5; ex, ey = SX + np.cos(t) * 27, SY + np.sin(t) * 27; TH = [(ex, ey, .8), (330, 84, 1), (300, 92, 1), (HX, HY, 1)]; s.paint(s.curve(TH, 8), 'fff8e0', .3, .4); s.paint(s.curve(TH, 2.4), 'ffffff', 1, 1); [s.paint(s.curve([(HX, HY, 1), (HX - 40 - i * 14, HY + 30 + i * 6, 1), (HX - 20 + i * 24, HY + 66, .8)], 1.8), 'fffbe8', .95, .8) for i in range(2)]
    s.halo(HX, HY, 90, 'fff8dc', .4)
    # 두 팔: 왼쪽 검은 소매의 하얀 손, 오른쪽 아래 남색 소매의 손
    s.solid(s.curve([(-8, 176, 1.25), (110, 146, 1.1), (214, 116, .92)], 46), ramp('06070b', '16181f', '30343f', '5a606e'), 12, tex=1, texs=(16, 3), seed=1237); s.solid(s.curve([(212, 117, 1), (226, 113, 1)], 38), ramp('8a8e9c', 'dfe2ea', 'ffffff'), 3); HN = ramp('a88474', 'ecd0c0', 'fff4ec', 'ffffff'); s.solid(s.ell(244, 108, 17, 13), HN, 5); [s.solid(s.curve([(248, 100 + i * 5.4, 1), (266, 97 + i * 5, 1), (274 - i, 104 + i * 3.4, .8)], 7), HN, 2) for i in range(4)]; s.solid(s.curve([(238, 98, 1), (256, 92, 1), (270, 100, .8)], 7.6), HN, 2)
    s.solid(s.curve([(596, 196, 1.3), (440, 168, 1.1), (330, 132, .9)], 46), ramp('0a1226', '1c2e54', '34508a', '6484bc'), 12, tex=1, texs=(16, 3), seed=1238); s.solid(s.curve([(334, 134, 1), (322, 129, 1)], 37), ramp('1a2a4a', '3c5a94', '7a9ad0'), 3); s.paint(s.curve([(340, 118, 1), (328, 148, 1)], 2), 'c8d8f4', .7); HT = ramp('8a5c44', 'd4a484', 'f4d0b4', 'fff0dc'); s.solid(s.ell(304, 122, 16, 13), HT, 5); [s.solid(s.curve([(300, 116 + i * 5.4, 1), (283, 110 + i * 5.2, 1), (275 + i, 116 + i * 3.6, .8)], 7), HT, 2) for i in range(4)]; s.solid(s.curve([(308, 112, 1), (292, 104, 1), (279, 108, .8)], 7.6), HT, 2)
    s.paint(s.ell(HX + 6, HY + 3, 3, 3), 'ffffff', 1, 1); s.motes(80, (170, 10, 470, 150), ('ffffff', 'fff4d0'), 1239, (1, 2), .8); _ink22(s, 90, 1240, away=(HX + 20, HY, 90, 40)); return s

# ================================================================ 23챕터
def _pwatch23(s, x, y, q, hands=(4, 12), glow=.35):
    """회중시계: 금테, 4시 12분"""
    G = ramp('5a3a10', 'a8782c', 'e8bc5c', 'fff0b8'); s.solid(np.abs(np.hypot(s.X - x, s.Y - (y - q * 1.32)) - q * .24) < q * .09, G, 1); s.solid(s.rect(x - q * .12, y - q * 1.18, x + q * .12, y - q * .94), G, 1); s.solid(s.ell(x, y, q, q), G, 4); s.solid(s.ell(x, y, q * .82, q * .82), ramp('c8c0a8', 'f0ead8', 'ffffff'), 3, line=.2, rim=0)
    for i in range(12): t = i * np.pi / 6; w = .12 if i % 3 == 0 else .07; s.paint(s.line([(x + np.sin(t) * q * (.74 - w), y - np.cos(t) * q * (.74 - w)), (x + np.sin(t) * q * .74, y - np.cos(t) * q * .74)], 2 if i % 3 == 0 else 1), '3a3020')
    m = hands[1] / 60 * 2 * np.pi; h = (hands[0] + hands[1] / 60) / 12 * 2 * np.pi; s.paint(s.line([(x, y), (x + np.sin(h) * q * .42, y - np.cos(h) * q * .42)], max(2, int(q * .11))), '1c1a24'); s.paint(s.line([(x, y), (x + np.sin(m) * q * .62, y - np.cos(m) * q * .62)], max(1, int(q * .07))), '1c1a24'); s.paint(s.ell(x, y, q * .08, q * .08), 'c83a2c'); s.paint(s.poly([(x - q * .5, y - q * .52), (x - q * .2, y - q * .7), (x + q * .06, y - q * .62), (x - q * .56, y - q * .1)]), 'ffffff', .55, .2); s.halo(x, y, q * 4, 'fff0b0', glow)

@key
def voy_hang():
    """허공에 뜬 하얀 여객선을 밑에서 올려다본다. 난간 밖으로 몸을 내민 할머니의 빈손과, 갑판에서 시계를 들어 올린 손"""
    s = Key(1301, sun=(.1, -.9), rimdir=(0, -1), rimcol='ffffff', rimk=1.1); r = rnd(1302); s.sky([(0, 'a8bcc4'), (80, 'd8e4e6'), (150, 'eef4f2')]); s.tones(s.Y > -1, .55 + .8 * (s.noise(70, 18, 4, seed=1303) - .5), ramp('90a8b2', 'b8ccd2', 'dce8ea', 'f8fcfb'))
    WH = ramp('6c8290', 'a4b8c2', 'd8e2e6', 'f8fcfc', 'ffffff'); hull = s.poly([(-10, 58), (KW + 10, 26), (KW + 10, 84), (500, 104), (300, 122), (96, 128), (-10, 124)]); s.solid(hull, WH, 16, tex=1, texs=(40, 3), seed=1304); blue = hull & (s.Y > 104 - s.X * .052); s.solid(blue, ramp('0e1c38', '24406c', '4a74a8', '8cb4dc'), 9); keel = hull & (s.Y > 119 - s.X * .058); s.solid(keel, ramp('3a1412', '7a2c26', 'b8584a'), 4); [s.solid(s.ell(24 + i * 44, 84 - i * 2.0, 6, 6), ramp('0e1822', '2c4454', '6c8c9c'), 2) for i in range(13)]
    m = _ktxt('화이트 클리프', [(440, 47), (562, 40), (562, 57), (440, 65)]); s.paint(m, '24406c')
    for y0, y1, h in ((36, 8, 18), (8, -18, 24)): up = s.poly([(-10, y0 + 22), (KW + 10, y1 + 18), (KW + 10, y1 - h), (-10, y0 - h + 4)]); s.solid(up, WH, 8); [s.paint(s.poly([(x, y0 + 4 - x * .05), (x + 16, y0 + 3.2 - x * .05), (x + 16, y0 + 12 - x * .05), (x, y0 + 13 - x * .05)]), '3c5a6c') for x in range(6, KW, 30)]
    CO = (('4a1c18', '9a4438', 'd87a64'), ('1c3048', '3e6488', '7a9cbc'), ('4a3414', '9a7434', 'd8b060'), ('2c4030', '5a7c5c', '94b48c'), ('3a2444', '70507e', 'a884b4'), ('5a2c10', 'c86a2c', 'f8a45c'))
    for i, x in enumerate(np.arange(16, 570, 25)):
        if 236 < x < 344: continue
        y = 62 - x * .055 + (i % 3); person(s, x, y, 40 + (i % 4) * 3, ramp(*CO[i % 6]), hair=('1c1a20', '3a2a22', '8a6a4a', 'c8c0b8')[i % 4])
    rl = lambda q: [(-10, 60 - q), (KW + 10, 28 - q)]; [s.solid(s.line(rl(q), 3), ramp('8a9aa2', 'd0dce0', 'ffffff'), 1) for q in (17, 8)]; [s.solid(s.rect(x, 42 - x * .055, x + 3, 62 - x * .055), ramp('8a9aa2', 'd0dce0', 'ffffff'), 1) for x in range(4, KW, 26)]
    # 할머니: 난간 밖으로 반쯤. 붙든 사람은 구명조끼
    PU = ramp('2c2040', '5c4680', '9478b8', 'c8b0e0'); person(s, 316, 58, 62, ramp('5a2408', 'c85a1c', 'f89448', 'ffc888'), hair='4a3426'); s.solid(s.curve([(296, 26, 1.1), (278, 38, 1.1), (262, 50, .9)], 30), PU, 8, tex=1, seed=1305); s.solid(s.curve([(300, 30, 1), (312, 26, 1)], 8), ramp('5a2408', 'c85a1c', 'f89448'), 2); s.solid(s.curve([(262, 48, 1), (250, 66, .9), (246, 80, .8)], 11), PU, 4); s.solid(s.ell(245, 86, 5.4, 6), ramp('a87862', 'e8bca0', 'fff0e0'), 3); [s.solid(s.curve([(243 + i * 2.6, 88, 1), (240 + i * 3.4, 97 + (i % 2), .8)], 3), ramp('a87862', 'e8bca0', 'fff0e0'), 1) for i in range(4)]
    s.solid(s.ell(252, 38, 12, 12.6), ramp('a87862', 'e8bca0', 'fff0e0'), 5); s.solid((s.ell(255, 33, 14.4, 12) & ~s.ell(247, 43, 10.6, 10)) | s.ell(268, 27, 6.4, 6.4), ramp('8a8a98', 'd0d0dc', 'ffffff'), 4, tex=1, texs=(2, 5), seed=1306); s.paint(s.ell(246, 39, 1.5, 1.9), '2a2024'); s.paint(s.curve([(243, 46, 1), (247, 48, 1), (251, 46, 1)], 1.4), '9a4a40'); RD = ramp('5a0c10', 'b42020', 'f04838', 'ff9478'); s.solid(s.curve([(262, 50, 1), (300, 44, 1.2), (344, 58, 1.1), (386, 44, 1), (424, 58, .5)], 12), RD, 4, tex=1, seed=1307); s.solid(s.curve([(262, 50, 1), (296, 56, 1), (332, 74, 1), (366, 66, .5)], 9), RD, 3); s.solid(s.ell(262, 49, 10, 7), RD, 3)
    # 아래 갑판의 한 사람
    s.fog('f4fafa', 112, 150, .7, 90, 12, 1308); s.solid(s.poly([(0, 162), (KW, 162), (KW, KH), (0, KH)]), ramp('2a1614', '5c342a', '94604a'), 4, tex=1, texs=(50, 3), seed=1309); [s.paint(s.line([(288 + a * 40, 162), (288 + a * 60, KH)], 1), '2a1614', .8) for a in range(-8, 9)]
    person(s, 176, 196, 100, ramp('2c2c34', '585862', '8c8c98', 'c0c0cc'), hair='9c9aa2', arm=None); s.solid(s.curve([(188, 122, 1), (204, 112, 1), (212, 96, .85)], 13), ramp('2c2c34', '585862', '8c8c98', 'c0c0cc'), 4); s.solid(s.ell(213, 92, 6, 6), ramp('a87862', 'e8bca0', 'fff0e0'), 3); _pwatch23(s, 214, 80, 9.6, glow=.55); taeha(s, 86, 200, 96, pose='low'); hanryeong(s, 442, 202, 102, flip=True, pose='pocket', wind=.2)
    for x, y, l in zip(r.uniform(0, KW, 210), r.uniform(84, 170, 210), r.uniform(2, 6, 210)): s.paint(s.rect(x, y, x + 1, y + l), 'ffffff', .8, .15)
    return s

@key
def voy_charge():
    """멎었던 바다가 한꺼번에 소리를 낸다. 물의 말들이 부서지며 달려들고, 두 사람이 줄 끝의 노인을 등진다"""
    s = Key(1311, sun=(.7, -.6), rimdir=(1, -1), rimcol='fff0b8', rimk=1.2); r = rnd(1312); s.sky([(0, '3c8cc8'), (60, '8cc8e0'), (110, 'fff0c8')]); s.clouds('a8cce0', 'ffffff', 4, 60, 100, 14, .58, 1313, .9); s.halo(560, 30, 420, 'fff0b0', .5); sea = s.Y > 86; s.tones(sea, .4 + .5 * s.noise(50, 3, 4, seed=1314), ramp('1c6480', '3c94a8', '84c8cc', 'e0f8f0')); g = s.Y > 126 + 3 * np.sin(s.X / 30); s.tones(g, .5 + .45 * s.noise(7, 4, 3, seed=1315), ramp('8a7a60', 'b8a684', 'e0d0ac', 'fff4d8'))
    cl = s.poly([(440, 100), (456, 60), (500, 44), (KW, 34), (KW, 132), (440, 128)]); s.solid(cl, ramp('b0a488', 'dcd2b8', 'fbf6e6', 'ffffff'), 6, tex=1.4, texs=(4, 20), seed=1316); s.solid(s.poly([(454, 62), (500, 42), (KW, 31), (KW, 40), (500, 50)]), ramp('4a6a30', '80a84c', 'bcd87c'), 2)
    AQ = ramp('123c50', '246a84', '4c9cb0', '9cdce0', 'f0ffff'); IR = ramp('2c3634', '5c6c66', '98a89c', 'd4dcd0', 'ffffff'); wd = ramp('5a3c1c', 'a87c48', 'e8c088')
    def horse(x, y, k, seed):
        P = lambda *p: s.poly([(x + a * k, y - b * k) for a, b in p]); s.solid(s.curve([(x - 60 * k, y - 24 * k, 1.4), (x - 20 * k, y - 30 * k, 1.5), (x + 14 * k, y - 34 * k, 1.2)], 40 * k), AQ, 9, tex=2, texs=(14, 5), seed=seed); s.solid(s.curve([(x + 2 * k, y - 34 * k, 1.3), (x + 20 * k, y - 62 * k, 1), (x + 34 * k, y - 82 * k, .9)], 27 * k), AQ, 7, tex=2, texs=(5, 12), seed=seed + 1)
        s.solid(P((24, 94), (40, 96), (56, 84), (72, 64), (66, 54), (50, 60), (32, 70)), AQ, 6, tex=1.4, seed=seed + 2); s.solid(P((28, 92), (26, 108), (36, 95)), AQ, 2); s.paint(s.ell(x + 45 * k, y - 80 * k, 3.4 * k, 2.8 * k), 'f0ffff', 1, 1); s.paint(s.line([(x + 56 * k, y - 60 * k), (x + 68 * k, y - 62 * k)], max(1, int(2 * k))), '0c2c3a'); s.paint(s.ell(x + 66 * k, y - 68 * k, 1.8 * k, 1.6 * k), '0c2c3a')
        for i in range(7): s.solid(s.curve([(x + (30 - i * 5) * k, y - (94 - i * 9) * k, 1), (x + (6 - i * 6) * k, y - (106 - i * 10) * k, 1), (x - (18 + i * 6) * k, y - (94 - i * 11) * k, .4)], 9 * k), ramp('5cb0bc', 'c0ecec', 'ffffff'), 2)
        for pts in ([(8, 20), (34, 24), (52, 6)], [(0, 14), (22, 4), (44, -8)], [(-40, 16), (-58, 4), (-80, 0)]): s.solid(s.curve([(x + a * k, y - b * k, 1 - i * .2) for i, (a, b) in enumerate(pts)], 13 * k), AQ, 4); a, b = pts[-1]; s.solid(s.ell(x + a * k, y - b * k, 11 * k, 6 * k), ramp('9cdce0', 'e8ffff', 'ffffff'), 2, tex=1.4, texs=(3, 3), seed=seed)
        # 빈 갑옷
        s.solid(P((-26, 44), (-28, 86), (4, 88), (8, 46)), IR, 6, tex=1.4, texs=(5, 5), seed=seed + 3); [s.solid(s.ell(x + a * k, y - 84 * k, 12 * k, 9 * k), IR, 4, tex=1, seed=seed + 4) for a in (-28, 6)]; s.solid(s.ell(x - 10 * k, y - 106 * k, 15 * k, 16 * k), IR, 5, tex=1, seed=seed + 5); s.paint(P((-12, 112), (6, 112), (5, 105), (-12, 105)), '04141a'); [s.paint(s.ell(x + a * k, y - 108.4 * k, 2.6 * k, 1.8 * k), 'a0ffff', 1, 1) for a in (-6, 2)]; s.halo(x - 3 * k, y - 108 * k, 34 * k, 'a0ffff', .4); [s.paint(s.ell(x + a * k, y - b * k, 2.4 * k, 2.4 * k), 'f4ecd8') for a, b in ((-18, 116), (-12, 120), (-32, 88), (-2, 90), (4, 82))]
        s.solid(s.line([(x - 34 * k, y - 62 * k), (x + 128 * k, y - 44 * k)], max(2, int(4.4 * k))), wd, 1); s.solid(P((126, 49), (152, 41), (126, 38)), STEEL, 2); s.solid(s.ell(x + 10 * k, y - 57 * k, 6 * k, 6 * k), IR, 2)
    for x, y, k, sd in ((26, 116, .5, 1320), (92, 112, .46, 1330), (170, 114, .48, 1340)): horse(x, y, k, sd)
    for i in range(9): xx = -10 + i * 30; s.solid(s.ell(xx, 128, 24, 9), ramp('7cc4cc', 'd8f4f4', 'ffffff'), 3, tex=1.6, texs=(5, 4), seed=1350 + i)
    horse(20, 166, .86, 1360); horse(150, 172, 1.06, 1370); fl = s.poly([(100, 6), (176, 12), (166, 32), (174, 56), (96, 50)]); s.solid(s.line([(118, 104), (99, 0)], 4), wd, 1); s.solid(fl, ramp('a89468', 'e0d0a0', 'fff8e0'), 3, tex=1, seed=1380); s.paint(_ktxt('물때표', [(106, 10), (166, 14), (165, 32), (106, 29)]), '1c4a68'); [s.paint(s.line([(106, 35 + i * 6), (106 + w, 36.6 + i * 6)], 2), '3a7894') for i, w in enumerate((48, 38))]
    [s.paint(s.rect(x, y, x + z, y + z), 'ffffff', .95, .1) for x, y, z in zip(r.uniform(0, 380, 330), r.uniform(20, 178, 330), r.choice([1, 1, 2, 3], 330))]
    # 줄 끝의 사람들
    CO = (('4a1c18', '9a4438', 'd87a64'), ('1c3048', '3e6488', '7a9cbc'), ('4a3414', '9a7434', 'd8b060'), ('2c4030', '5a7c5c', '94b48c'), ('3a2444', '70507e', 'a884b4'), ('5a2c10', 'c86a2c', 'f8a45c')); [person(s, x, 146 + (i % 2) * 4, 50 + (i % 3) * 3, ramp(*CO[i % 6]), hair=('1c1a20', '3a2a22', '8a6a4a', 'c8c0b8')[i % 4]) for i, x in enumerate(range(478, 576, 15))]; person(s, 512, 184, 84, ramp('4a3c24', '8a7450', 'c0a87c', 'e8d8b0'), hair='e0dcd4'); s.solid(s.line([(528, 130), (536, 182)], 4), ramp('3a2010', '7a4c2a', 'b88050'), 1); person(s, 546, 182, 50, ramp('5a4408', 'c89c1c', 'ffd84c', 'fff0a0'), hair='6a4a2a')
    s.halo(372, 120, 130, 'ffe89c', .35); taeha(s, 370, 194, 116, flip=True, pose='ready'); hanryeong(s, 444, 196, 122, flip=True, pose='hand', wind=-1.1); return s

@key
def voy_seven():
    """난간을 사이에 둔 두 손과 회중시계 하나. 뒤에서 물결이 동그랗게 퍼진다"""
    s = Key(1391, sun=(.6, -.7), rimdir=(1, -1), rimcol='fff4c8', rimk=1.2); r = rnd(1392); s.sky([(0, '4c9cd0'), (50, '9cd0e4'), (84, 'fff4d0')]); s.halo(470, 20, 380, 'fff0b8', .55); [s.solid(s.ell(x, y, w, h), ramp('c8dce8', 'f4fafc', 'ffffff'), 5, line=0, rim=0) for x, y, w, h in ((90, 26, 44, 9), (120, 20, 30, 10), (330, 14, 40, 8), (356, 10, 24, 8))]; s.tones(s.Y > 84, .42 + .45 * s.noise(60, 3, 4, seed=1393) + (s.X / KW) * .16, ramp('2c7c98', '5cb0b8', 'a8e0dc', 'f8fff0'))
    [s.paint(np.abs(((s.X - 288) / (90 + i * 58)) ** 2 + ((s.Y - 126) / (12 + i * 9)) ** 2 - 1) < .05, 'f4fffa', .75 - i * .1, .1) for i in range(5)]
    cl = s.poly([(0, 84), (0, 44), (60, 40), (130, 46), (150, 62), (156, 86)]); s.solid(cl, ramp('b8ac90', 'e4dac0', 'fbf6e6', 'ffffff'), 5, tex=1.2, texs=(3, 16), seed=1394); s.solid(s.poly([(0, 46), (0, 38), (60, 34), (130, 40), (148, 54), (130, 48), (60, 43)]), ramp('4a6a30', '80a84c', 'bcd87c'), 2); s.solid(s.rect(56, 25, 78, 37), ramp('c8bca4', 'f4ecd8', 'ffffff'), 2); s.solid(s.poly([(52, 27), (58, 17), (76, 17), (82, 27)]), ramp('4a3c24', '7a6a44', 'a09860'), 2); s.paint(s.rect(70, 29, 74, 33), 'ffd850', 1, .8)
    # 난간
    RW = ramp('8a8878', 'd0ccb8', 'f8f4e4', 'ffffff'); s.solid(s.rect(0, 146, KW, 158), RW, 5); s.solid(s.rect(0, 168, KW, 174), RW, 3); [s.solid(s.rect(x, 156, x + 8, KH), RW, 3) for x in range(26, KW, 74)]
    # 할머니의 팔: 보랏빛 소매, 주름진 손, 붉은 목도리의 끝
    PU = ramp('2c2040', '54407a', '8c70b0', 'c4a8dc'); OS = ramp('8a5c48', 'c8987c', 'f0ccb0', 'fff0e0'); s.solid(s.curve([(-20, 60, 1.3), (70, 88, 1.15), (164, 112, 1)], 54), PU, 14, tex=1.4, texs=(10, 5), seed=1395); s.solid(s.curve([(160, 111, 1), (178, 115, 1)], 50), ramp('6a5a4a', 'c8b89c', 'f8f0dc'), 4, tex=1.6, texs=(2, 4), seed=1396); s.solid(s.curve([(176, 114, 1), (214, 122, 1.1), (238, 126, 1)], 32), OS, 8); [s.solid(s.curve([(230, 112 + i * 9, 1), (258, 116 + i * 8.6, 1), (274, 122 + i * 6.6, .8)], 10.5), OS, 3) for i in range(4)]; s.solid(s.curve([(214, 112, 1), (238, 98, 1), (258, 92, .8)], 12), OS, 3); [s.paint(s.curve([(196 + i * 9, 112 + i, .6), (204 + i * 9, 118 + i, 1), (202 + i * 9, 126, .5)], 1.6), 'b07c62', .8) for i in range(4)]; [s.paint(s.line([(250 + i * 2, 113 + i * 8.6), (252 + i * 2, 117 + i * 8.6)], 1), 'b07c62', .8) for i in range(4)]
    RD = ramp('5a0c10', 'b42020', 'f04838', 'ff9478'); s.solid(s.curve([(-10, 20, 1), (40, 30, 1.2), (74, 58, 1.1), (62, 96, 1), (84, 132, .8)], 28), RD, 7, tex=1.4, texs=(4, 8), seed=1397); [s.solid(s.line([(74 + i * 5, 136), (72 + i * 6, 150)], 2), RD, 1) for i in range(5)]
    # 안경 쓴 어른의 팔: 회색 양복
    GY = ramp('26262e', '4c4c58', '7e7e8c', 'b4b4c4'); YS = ramp('9a6a54', 'dca888', 'fbdcc4', 'fff4e8'); s.solid(s.curve([(598, 70, 1.3), (500, 94, 1.1), (414, 116, 1)], 52), GY, 14, tex=1, texs=(14, 4), seed=1398); s.solid(s.curve([(418, 115, 1), (402, 118, 1)], 44), ramp('b8bcc8', 'eef0f6', 'ffffff'), 3); [s.paint(s.ell(436 + i * 12, 128 - i * 3, 2.6, 2.6), '1c1c24') for i in range(3)]; s.solid(s.curve([(400, 118, 1), (366, 126, 1.1), (342, 130, 1)], 31), YS, 8); [s.solid(s.curve([(350, 118 + i * 9, 1), (322, 122 + i * 8.4, 1), (308 + i, 128 + i * 6, .8)], 10.5), YS, 3) for i in range(4)]; s.solid(s.curve([(368, 114, 1), (344, 100, 1), (322, 94, .8)], 12), YS, 3)
    _pwatch23(s, 290, 100, 31, (4, 18), .3); [s.solid(s.curve([(258 - i, 121 + i * 8.4, 1), (270, 124 + i * 7, .9), (278 + i, 127 + i * 5.4, .7)], 9.5), OS, 2) for i in range(3)]; [s.solid(s.curve([(324, 124 + i * 8.4, 1), (312, 127 + i * 7, .9), (303 - i, 130 + i * 5.4, .7)], 9.5), YS, 2) for i in range(3)]
    s.solid(s.curve([(290, 60, .8), (306, 52, 1), (330, 66, 1), (352, 92, 1), (372, 108, .8)], 3), ramp('8a6420', 'e0b850', 'fff4c0'), 1); s.motes(90, (120, 10, 560, 160), ('fffbe0', 'ffe8a0', 'ffffff'), 1399, (1, 2), .7); [s.paint(s.curve([(x - 9, y - 4, .7), (x - 3, y + 1, 1), (x, y - 1, 1), (x + 3, y + 1, 1), (x + 9, y - 4, .7)], 2), 'ffffff') for x, y in ((210, 30), (244, 44), (430, 26), (396, 40))]; return s

@key
def voy_frame():
    """문틀에 기대선 하얀 머리 위로 연필 하나가 떠서 새 줄을 긋는다. 밑에는 20년 전의 줄 다섯"""
    s = Key(1401, sun=(-.7, -.6), rimdir=(-1, -1), rimcol='fff0b8', rimk=1.2); r = rnd(1402); s.tones(s.Y > -1, .56 + .3 * (s.noise(50, 30, 3, seed=1403) - .5) - s.X / KW * .14, ramp('6a4e34', 'a08058', 'ccac7c', 'ecd4a8')); s.halo(120, 70, 280, 'fff0b0', .34)
    # 창과 바깥: 볕, 빨랫줄, 바다
    s.paint(s.rect(18, 8, 206, 116), 'a8dcf0'); s.tones(s.rect(18, 66, 206, 116), .5 + .4 * s.noise(6, 4, 3, seed=1404), ramp('5c8838', '8cb850', 'c0dc80')); s.paint(s.rect(18, 58, 206, 67), '5cb0c0'); s.halo(60, 24, 200, 'fffbe0', .5); [s.solid(s.ell(x, y, w, h), ramp('d0e4ec', 'ffffff', 'ffffff'), 3, line=0, rim=0) for x, y, w, h in ((70, 26, 26, 6), (88, 21, 16, 6), (160, 34, 20, 4))]; s.paint(s.curve([(18, 44, 1), (110, 50, 1), (206, 42, 1)], 1.6), '6a5a44'); [s.solid(s.poly([(x, 47), (x + w, 48), (x + w + 4, 48 + h), (x + 4, 47 + h)]), ramp(*c), 3) for x, w, h, c in ((34, 30, 34, ('b8c4cc', 'f0f4f6', 'ffffff')), (72, 14, 16, ('5c90b0', 'a0d0ea', 'dcf2ff')), (94, 32, 36, ('b8c4cc', 'f0f4f6', 'ffffff')), (136, 9, 14, ('c8bc98', 'f8f0d8', 'ffffff')), (156, 28, 30, ('b8c4cc', 'f0f4f6', 'ffffff')))]
    WD = ramp('5a3a1c', 'a87444', 'e0b078', 'ffe0ac'); [s.solid(m, WD, 4) for m in (s.rect(10, 0, 214, 9), s.rect(10, 0, 20, 122), s.rect(204, 0, 214, 122), s.rect(108, 8, 115, 116), s.rect(4, 115, 220, 125))]; [s.shaft([(30 + a * 60, 10), (80 + a * 60, 10), (220 + a * 90, 180), (150 + a * 90, 180)], 'fff4c0', .16, 8) for a in range(3)]
    # 문틀
    FR = ramp('a89c80', 'dcd2b8', 'f8f2e0', 'ffffff'); s.solid(s.rect(430, -6, 486, 186), FR, 9, tex=1.2, texs=(3, 40), seed=1405); s.paint(s.rect(441, 0, 443, KH), 'c0b496', .8); s.paint(s.rect(474, 0, 476, KH), 'c0b496', .8); s.tones(s.rect(486, 0, KW, KH), .3 + .3 * s.noise(20, 30, 3, seed=1406), ramp('4a3420', '7a5a38', 'a88050')); LT = s.poly([(448, 14), (456, 4), (464, 14)]) | s.rect(450, 14, 462, 32); s.solid(LT, ramp('8a7c60', 'c0b294', 'e8dcc0'), 2)
    # 옛 줄 다섯과 그림
    for y, t in ((172, '3'), (160, '4'), (149, '5'), (138, '6'), (127, '7')): s.paint(s.line([(432, y), (452, y - 1)], 2), '4a4652'); s.paint(_ktxt(t, [(456, y - 8), (464, y - 8), (464, y + 4), (456, y + 4)], 2), '6a6472')
    [s.paint(m, c) for m, c in ((s.ell(471, 168, 3, 2), 'e0b83c'), (s.rect(469, 156, 473, 161), 'f0c83c'), (np.abs(np.hypot(s.X - 471, s.Y - 151) - 4) < 1.2, 'd8604a'), (s.ell(471, 138, 3, 1.6), 'c84a5a'), (s.rect(469.6, 122, 472.4, 128), 'd8604a'))]
    # 신한령: 문틀에 등을 대고. 옆얼굴 없이 뒤통수와 어깨
    hanryeong(s, 392, 252, 236, flip=False, pose='pocket', wind=.12)
    # 연필과 새 줄
    s.paint(s.line([(402, 15), (453, 14)], 3), '2c2834'); PN = ramp('8a5a10', 'e0a024', 'ffd860', 'fff4b0'); s.solid(s.poly([(398, 11), (330, -1), (328, 7), (396, 18)]), PN, 2); s.solid(s.poly([(397, 10.6), (409, 15.6), (395, 18.4)]), ramp('a87c50', 'e8c498', 'fff0d8'), 1); s.paint(s.poly([(404, 13.4), (410, 15.8), (403, 16.8)]), '1c1a22'); s.solid(s.poly([(330, -1), (322, -2), (320, 6), (328, 7)]), ramp('a84a44', 'f09080', 'ffc8b8'), 1); s.halo(440, 15, 60, 'fff4c0', .3); m = _ktxt('27', [(456, 36), (478, 36), (478, 54), (456, 54)]); s.paint(m, '3a3646')
    taeha(s, 262, 226, 150, pose='low'); s.motes(110, (20, 0, 470, 176), ('fffbe0', 'ffe8a0', 'ffffff'), 1407, (1, 2), .6); return s

# ================================================================ 24챕터: 더블린, 규칙, 회수인, 이름
BK24 = (('4a1c18', '8a3a34', 'c86a58'), ('16304a', '2f5a7a', '6a9ac0'), ('26381f', '4a6a44', '86a878'), ('6a4a1c', 'c89a4a', 'f0d08c'), ('2c1c38', '5a3a6a', '9474a8'), ('5a3018', 'a8623a', 'd89868'), ('1c4440', '3a7a74', '7cbcb0'), ('8a7c5c', 'd8c8a4', 'fff4d8'))
def _shelves24(s, cx=288, cy=60, rx=330, y0=-6, y1=128, rows=5, seed=1, dim=1.0, n=150):
    """둥근 방을 두른 서가: 가운데가 멀고 양쪽이 가깝다"""
    r = rnd(seed); s.paint(s.rect(0, 0, KW, 150), '1a1210')
    for j in range(rows):
        for i in range(n):
            a0, a1 = -1.25 + 2.5 * i / n, -1.25 + 2.5 * (i + 1) / n; x0, x1 = cx + rx * np.sin(a0), cx + rx * np.sin(a1); z0 = 1 + .62 * (1 - np.cos(a0)); z1 = 1 + .62 * (1 - np.cos(a1)); Y = lambda v, z: cy + (v - cy) * z; v0, v1 = y0 + (y1 - y0) * j / rows, y0 + (y1 - y0) * (j + 1) / rows; h = r.uniform(.62, .9); r.random() > .06 and s.tones(s.poly([(x0, Y(v1 - 2 - (v1 - v0) * h, z0)), (x1 - .6, Y(v1 - 2 - (v1 - v0) * h, z1)), (x1 - .6, Y(v1 - 2, z1)), (x0, Y(v1 - 2, z0))]), np.full_like(s.X, (.2 + .5 * r.random()) * dim), ramp(*BK24[int(r.integers(8))]))
        a = np.linspace(-1.25, 1.25, 40); Z = 1 + .62 * (1 - np.cos(a)); s.solid(s.curve(list(zip(cx + rx * np.sin(a), cy + (y0 + (y1 - y0) * (j + 1) / rows - 1 - cy) * Z, .8 + .3 * (Z - 1))), 3.4), ramp('2c1a10', '6a4428', 'a87848'), 1, line=0)
    for a in np.linspace(-1.15, 1.15, 11): z = 1 + .62 * (1 - np.cos(a)); x = cx + rx * np.sin(a); s.solid(s.rect(x - 2.4 * z, cy + (y0 - cy) * z, x + 2.4 * z, cy + (y1 - cy) * z), ramp('2c1a10', '6a4428', 'a87848'), 2)
def _floor24(s, y=126, cx=288): m = s.Y > y + 26 * (((s.X - cx) / 330) ** 2); s.tones(m, .42 + .3 * s.noise(50, 4, 3, seed=9) - .1 * (s.Y - y) / 50, ramp('1c120c', '4a3220', '7c5636', 'a87c50')); [s.paint(m & (np.abs(np.hypot((s.X - cx) / 3.2, s.Y - y + 14) - q) < .6), '2a1a10', .7) for q in (22, 34, 48, 62)]
def _reader24(s, x, y, h, c, d=1, seed=0):
    """맥고모자를 쓰고 파란 책을 든 사람: 입을 벌린 채 멎었다"""
    k = h / 100; person(s, x, y, h, ramp(*c), hair=('4a3020', '8a6038', '2a2220')[seed % 3], flip=d < 0, long=seed % 2 == 0); HT = ramp('a07c34', 'e0c070', 'fff0b8'); s.solid(s.ell(x, y - 98 * k, 15 * k, 3 * k), HT, 1); s.solid(s.rect(x - 8.4 * k, y - 110 * k, x + 8.4 * k, y - 98 * k), HT, 2); s.paint(s.rect(x - 8.4 * k, y - 102.4 * k, x + 8.4 * k, y - 99 * k), 'c8342c'); s.paint(s.ell(x + d * 4 * k, y - 86 * k, 1.8 * k, 2.4 * k), '5a2024'); s.solid(s.poly([(x + d * 4 * k, y - 66 * k), (x + d * 20 * k, y - 70 * k), (x + d * 21 * k, y - 50 * k), (x + d * 5 * k, y - 46 * k)]), ramp('16386a', '2f6ac0', '78a8ec'), 2); s.paint(s.line([(x + d * 5 * k, y - 65 * k), (x + d * 19 * k, y - 69 * k)], 1), 'fff8e4')
@key
def stl_dublin():
    """온 도시가 책을 펴 들고 멎은 길. 두 사람이 지나가는 둘레에서만 한 문장이 소리가 된다"""
    s = Key(1501, sun=(.6, -.6), rimdir=(1, -1), rimcol='fff4c0', rimk=1.0); r = rnd(1502); s.sky([(0, '3c94d0'), (60, '94d0ec'), (110, 'fff0cc')]); s.halo(470, 14, 360, 'fff0b0', .4); [s.solid(s.ell(x, y, w, h), ramp('c8e0ec', 'ffffff', 'ffffff'), 5, line=0, rim=0) for x, y, w, h in ((230, 24, 40, 8), (256, 18, 28, 10), (370, 36, 30, 6))]
    WL = (('7a3c28', 'b86848', 'e0987c'), ('a89470', 'dccaa4', 'fff4dc'), ('8a4a30', 'c87c58', 'f0ac8c'), ('b8a888', 'ece0c4', 'ffffff')); DR = (('6a1418', 'd83a3a', 'ff8a78'), ('143c6a', '2f7ac0', '80b8ec'), ('14502c', '3a9a5a', '8cd8a0'), ('8a6414', 'e8b030', 'ffe48c'), ('401c54', '8a4aa0', 'c890dc'), ('8a3c10', 'e8703a', 'ffb088'))
    # 길 끝의 도서관
    s.solid(s.rect(246, 66, 330, 122), ramp('a89c80', 'e0d4b8', 'fff8e8'), 4); s.solid(s.poly([(240, 67), (288, 46), (336, 67)]), ramp('8a7c60', 'd0c4a4', 'fff4dc'), 3); [s.solid(s.rect(252 + i * 13, 70, 258 + i * 13, 118), ramp('b8ac90', 'f0e8d0', 'ffffff'), 2) for i in range(6)]; s.paint(s.rect(281, 88, 295, 120), '3a2a1c'); s.solid(s.rect(262, 72, 314, 82), ramp('8a1c20', 'd84038', 'ff8c78'), 2); s.paint(_ktxt('도서관', [(268, 72), (308, 72), (308, 82), (268, 82)]), 'fff8e0')
    # 양쪽의 집
    for d in (-1, 1):
        X = lambda t: 288 + d * (52 + 260 * t ** 1.7); Y = lambda v, t: 112 + (v - 112) * (.62 + 1.25 * t ** 1.5); T = np.linspace(0, 1, 8)
        for i in range(6, -1, -1):
            a, b = T[i], T[i + 1]; top = -2 + (i % 3) * 7; P = lambda u, v: (X(a + (b - a) * u), Y(v, a + (b - a) * u)); s.solid(s.poly([P(0, top), P(1, top), P(1, 124), P(0, 124)]), ramp(*WL[(i + (d > 0)) % 4]), 3, rim=.3); s.solid(s.poly([P(0, top), P(1, top), P(1, top + 4), P(0, top + 4)]), ramp('a89c80', 'f0e8d0', 'ffffff'), 1)
            for v in (14, 38, 62):
                for u in (.12, .42, .72): v > top + 6 and (s.paint(s.poly([P(u, v), P(u + .18, v), P(u + .18, v + 15), P(u, v + 15)]), 'fbf6e8'), s.paint(s.poly([P(u + .025, v + 1.4), P(u + .155, v + 1.4), P(u + .155, v + 13.6), P(u + .025, v + 13.6)]), ('5c88a0', '7ca8bc')[(i + int(u * 10)) % 2]))
            u = .3 if i % 2 else .56; s.solid(s.poly([P(u - .05, 84), P(u + .27, 84), P(u + .27, 124), P(u - .05, 124)]), ramp('b8b09c', 'f4f0e4', 'ffffff'), 2); s.solid(s.poly([P(u, 90), P(u + .22, 90), P(u + .22, 124), P(u, 124)]), ramp(*DR[(i * 2 + (d > 0)) % 6]), 3); s.paint(s.ell(*P(u + .17, 108), 1.4 + a * 2, 1.4 + a * 2), 'fff0a0', 1, .2)
    # 만국기
    for k_, (x0, y0, x1, y1, sag) in enumerate(((60, 2, 520, 6, 40), (150, 30, 430, 30, 22), (212, 52, 366, 52, 11))):
        t = np.linspace(0, 1, 40); L = [(x0 + (x1 - x0) * q, y0 + (y1 - y0) * q + sag * 4 * q * (1 - q)) for q in t]; s.paint(s.curve(L[::4] + [L[-1]], 1.2), 'f8f4e4'); w = (13, 8, 4.6)[k_]
        for i, q in enumerate(np.linspace(.02, .96, 19)): x, y = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q + sag * 4 * q * (1 - q); s.solid(s.poly([(x, y), (x + w, y + 1), (x + w * .5, y + w * 1.25)]), ramp(*DR[(i + k_) % 6]), 1, line=.2)
    # 길과 두 사람 둘레의 볕
    g = s.Y > 120; s.tones(g, .56 + .3 * (s.noise(14, 3, 3, seed=1503) - .5) + .1 * (s.Y - 120) / 60, ramp('6a5c48', 'a89878', 'd8c8a4', 'f4e8c8')); s.halo(288, 158, 190, 'fff0a8', .42, 1.4, 2.6); s.paint(np.abs(np.hypot((s.X - 288) / 3.0, s.Y - 156) - 38) < .8, 'fffbe0', .8, .2)
    CC = (('8a8068', 'd8ccb0', 'fff8e4'), ('5c7088', 'a8c0d8', 'e0ecf8'), ('8a5c54', 'd8a8a0', 'fcdcd4'), ('8a7834', 'e0cc80', 'fff4c0'), ('5c4c74', 'b0a0c8', 'e4d8f4'), ('4c6a4c', '9cc09c', 'd8f0d4'))
    for i, (x, y, h, d) in enumerate(((214, 128, 42, 1), (236, 124, 34, 1), (362, 128, 42, -1), (340, 124, 34, -1), (182, 138, 58, 1), (394, 138, 58, -1), (140, 152, 82, 1), (436, 152, 82, -1), (84, 170, 112, 1), (494, 170, 112, -1), (22, 188, 142, 1), (554, 188, 142, -1))): _reader24(s, x, y, h, CC[i % 6], d, i)
    taeha(s, 262, 182, 92, pose='low'); hanryeong(s, 312, 183, 99, flip=True, pose='pocket', wind=.3); s.motes(120, (150, 40, 430, 176), ('fffbe0', 'ffe8a0', 'ffffff'), 1504, (1, 2), .5); return s
@key
def stl_rule():
    """장부에서 금빛 글줄이 솟아 둥근 방을 돈다. 그 사이로 둘레가 대신 잃어버린 것들이 떠다닌다"""
    s = Key(1511, sun=(-.5, -.5), rimdir=(-1, -1), rimcol='ffe4a0', rimk=1.1); r = rnd(1512); _shelves24(s, seed=1513, dim=.86); _floor24(s); s.paint(s.Y > -1, '0c1012', .30)
    # 창구와 장부
    s.halo(206, 110, 300, 'ffc870', .34); s.shaft([(150, 112), (262, 112), (330, -10), (90, -10)], 'ffe0a0', .30, 12); s.solid(s.rect(112, 126, 300, 186), ramp('2c180c', '6a4024', 'a46c3c', 'd89c60'), 8, tex=1, texs=(20, 4), seed=1514); s.solid(s.rect(104, 118, 308, 129), ramp('3c2414', '8a5a30', 'd09858', 'fff0c0'), 4); [s.solid(s.rect(122 + i * 44, 136, 158 + i * 44, 176), ramp('3c2010', '7c4c2a', 'b88050'), 4) for i in range(4)]
    PG = ramp('a88c60', 'ecd8a8', 'fff6d8', 'ffffff')
    for d in (-1, 1): s.solid(s.poly([(206, 118), (206 + d * 14, 98), (206 + d * 52, 95), (206 + d * 84, 103), (206 + d * 88, 119)]), PG, 5); [s.paint(s.line([(206 + d * 20, 101 + i * 4), (206 + d * 76, 104 + i * 3.4)], 1), '8a7048', .8) for i in range(4)]
    s.paint(s.line([(206, 118), (206, 101)], 2), 'a88c60')
    # 도는 글줄
    for t, pts, sc in (('빌린 책이', ((64, 26), (174, 12), (176, 40), (66, 54)), 1), ('상하지 않게', ((190, 10), (330, 6), (332, 34), (192, 38)), 1), ('도서관이', ((88, 62), (184, 50), (186, 78), (90, 90)), 1), ('돕는다', ((200, 48), (276, 46), (278, 74), (202, 76)), 1)): m = _ktxt(t, list(pts)); s.paint(s.blur(m.astype(float), 5, 2) > .10, '1c1008', .62); s.paint(m, 'ffeaa4', 1, .26)
    for k_, (y, a) in enumerate(((70, .5), (40, .34), (104, .4))): L = [(288 + 300 * np.cos(q), y + 34 * np.sin(q) - 14 * np.cos(q * .5), .4 + .5 * abs(np.sin(q))) for q in np.linspace(-.4, 3.5, 14)]; s.paint(s.curve(L, 2), 'ffdc8c', a, .15)
    # 둘레가 대신 낸 것들: 커피, 우산, 빵, 양말, 버스, 토스트기
    WH = ramp('9a9488', 'e8e4dc', 'ffffff'); BR = ramp('3a1c0c', '7a4420', 'b87848'); RD = ramp('6a1014', 'd0302c', 'ff8c74')
    x, y = 60, 104; s.solid(s.poly([(x - 14, y - 6), (x + 10, y - 14), (x + 14, y + 4), (x - 4, y + 12)]), WH, 4); s.solid(s.ell(x + 15, y - 9, 5, 6, 20), WH, 2); s.solid(s.curve([(x - 12, y - 2, 1), (x - 26, y + 6, .9), (x - 30, y + 20, .6), (x - 38, y + 26, .4)], 9), BR, 3); [s.solid(s.ell(x - 40 + i * 6, y + 34 + (i % 2) * 5, 2.4, 2.6), BR, 1) for i in range(4)]
    x, y = 366, 138; s.solid(s.poly([(x - 30, y - 8), (x - 20, y - 26), (x, y - 33), (x + 22, y - 25), (x + 31, y - 6), (x + 20, y - 12), (x + 10, y - 6), (x, y - 13), (x - 10, y - 6), (x - 20, y - 13)]), RD, 5); s.paint(s.curve([(x, y - 14, 1), (x + 3, y + 10, 1), (x + 9, y + 14, 1), (x + 13, y + 8, 1)], 2.4), '4a3020')
    x, y = 26, 66; s.solid(s.poly([(x - 12, y - 14), (x + 1, y - 16), (x + 2, y + 2), (x + 15, y + 8), (x + 12, y + 17), (x - 9, y + 12)]), ramp('2c4a7a', '5a8ac8', 'a8d0f4'), 4); s.paint(s.rect(x - 12, y - 14, x + 1, y - 10), 'f4f8ff')
    x, y = 388, 34; s.solid(s.rect(x - 24, y - 12, x + 22, y + 12), RD, 4); [s.paint(s.rect(x - 20 + i * 10, y - 8, x - 13 + i * 10, y - 1), 'e8f8fc') for i in range(4)]; s.paint(s.rect(x - 24, y + 2, x + 22, y + 4), 'fff0c0'); [s.solid(s.ell(x + a, y + 13, 5, 5), ramp('14141a', '34343e', '7c7c8a'), 2) for a in (-14, 12)]
    x, y = 352, 82; s.solid(s.ell(x, y, 16, 9, -14), ramp('6a3c10', 'c8803a', 'f4c078'), 5, tex=.8, texs=(3, 3), seed=1515); [s.paint(s.curve([(x - 8 + i * 7, y - 5, 1), (x - 4 + i * 7, y + 3, 1)], 2), 'fff0c8') for i in range(3)]
    x, y = 404, 84; s.solid(s.ell(x, y, 9, 9), WH, 4); s.paint(s.line([(x, y), (x, y - 6)], 2), '3a3440'); s.paint(s.line([(x, y), (x + 5, y + 2)], 2), '3a3440'); [s.solid(s.ell(x + a, y - 9, 3.4, 3), RD, 1) for a in (-6, 6)]
    hanryeong(s, 486, 262, 222, flip=False, pose='pocket', wind=.5); s.motes(180, (60, 0, 560, 170), ('fff0b8', 'ffd880', 'ffffff'), 1516, (1, 2), .7); return s
@key
def stl_collector():
    """날짜 도장을 머리에 얹은 회수인이 계단을 내려선다. 책을 놓을 자리에 사람을 놓으라는 손. 그 앞을 막아선 등"""
    s = Key(1521, sun=(.2, -.9), rimdir=(1, -1), rimcol='ffe89c', rimk=1.0); r = rnd(1522); _shelves24(s, seed=1523, dim=.6); _floor24(s); s.paint(s.Y > -1, '0a1214', .42); s.halo(206, 60, 250, 'ffd070', .4)
    # 계단
    for i in range(7): s.solid(s.poly([(-10, 18 + i * 17), (40 + i * 20, 18 + i * 17), (44 + i * 20, 24 + i * 17), (-10, 24 + i * 17)]), ramp('2c1a10', '6a4428', 'a87848'), 2)
    X = 206; YL = ramp('8a641c', 'd8a430', 'fcd458', 'fff2a8'); body = s.poly([(X - 40, 74), (X + 40, 74), (X + 62, 110), (X + 84, 184), (X - 84, 184), (X - 62, 110)]); s.solid(body, ramp('5a3e10', '9a7020', 'd8a838'), 14)
    arms = s.curve([(X - 40, 88, 1.1), (X - 84, 106, 1), (X - 112, 96, .9)], 36) | s.curve([(X + 40, 88, 1.1), (X + 86, 104, 1), (X + 120, 104, .9)], 36); s.solid(arms, ramp('5a3e10', '9a7020', 'd8a838'), 10); al = body | arms
    for j in range(13):
        for i in range(34): x, y = X - 150 + i * 9.2 + (j % 2) * 4.4 + r.uniform(-1.4, 1.4), 70 + j * 9 + r.uniform(-1.4, 1.4); a = r.uniform(-1, 1); p = s.poly([(x, y), (x + 10, y + a), (x + 10.4, y + 11), (x + .6, y + 11 - a)]) & al; p.any() and (s.solid(p, YL, 2, line=.28, rim=.25, base=.34 + r.random() * .22), s.paint(s.rect(x + 2, y + 3, x + 8, y + 4.4) & p, 'b8302c', .95), s.paint(s.rect(x + 2, y + 6.4, x + 6, y + 7.4) & p, '8a6a3a', .8))
    s.solid(s.poly([(X - 36, 78), (X - 10, 68), (X, 82), (X + 10, 68), (X + 36, 78), (X + 20, 92), (X, 88), (X - 20, 92)]), YL, 3)
    # 장갑
    GL = ramp('8a8c98', 'd8dae2', 'ffffff', 'ffffff')
    for d, hx, hy in ((-1, X - 122, 92), (1, X + 134, 104)): s.solid(s.ell(hx, hy, 14, 9), GL, 4); [s.solid(s.curve([(hx + d * 4, hy - 4 + i * 4, 1), (hx + d * 16, hy - 7 + i * 4.4, 1), (hx + d * (26 - abs(i - 1.4) * 3), hy - 9 + i * 5, .8)], 5.4), GL, 2) for i in range(4)]; s.solid(s.curve([(hx - d * 2, hy - 5, 1), (hx + d * 4, hy - 14, 1), (hx + d * 10, hy - 18, .8)], 5.4), GL, 2)
    # 도장
    ST = ramp('1c1a24', '3c3a4a', '6a687c', 'a8a6bc'); s.solid(s.rect(X - 12, 60, X + 12, 76), ST, 3); s.solid(s.rect(X - 58, 16, X + 58, 64), ST, 6); s.solid(s.rect(X - 50, 23, X + 50, 57), ramp('b8a070', 'f0e0b0', 'fff8e0'), 5); [s.paint(s.rect(X + a - 1, 23, X + a + 1, 57), '5a5060') for a in (-16, 16)]
    for t, x0, x1 in (('27', X - 47, X - 19), ('12', X - 14, X + 14), ('7', X + 25, X + 40)): m = _ktxt(t, [(x0, 22), (x1, 22), (x1, 58), (x0, 58)]); s.paint(m, 'c8241c', 1, .12)
    s.solid(s.rect(X - 16, 4, X + 16, 18), ramp('5a1414', 'a03428', 'd87860'), 4); s.solid(s.ell(X, 2, 26, 9), ramp('6a1414', 'c03c2c', 'f09078'), 5)
    for x, y, z, a in zip(r.uniform(6, 570, 36), r.uniform(4, 170, 36), r.uniform(.6, 1.5, 36), r.uniform(-.5, .5, 36)):
        if abs(x - X) < 66 and y < 70: continue
        p = lambda u, v: (x + (u * np.cos(a) - v * np.sin(a)) * z, y + (u * np.sin(a) + v * np.cos(a)) * z); s.solid(s.poly([p(0, 0), p(11, 0), p(11, 11), p(0, 11)]), YL, 1); s.paint(s.line([p(2, 4), p(8.6, 4)], 1 if z < 1 else 2), 'c02c28')
    taeha(s, 420, 262, 196, flip=True, pose='low'); hanryeong(s, 530, 214, 168, flip=True, pose='pocket', wind=.4); s.motes(90, (20, 0, 560, 170), ('fff0b8', 'ffd880'), 1524, (1, 2), .5); return s
@key
def stl_name():
    """등 하나. 카드에 적힌 세 글자의 획에서 빛이 올라, 마주 앉은 종이의 손이 살빛으로 돌아온다"""
    s = Key(1531, sun=(.0, -.9), rimdir=(0, -1), rimcol='fff0c0', rimk=1.1); r = rnd(1532); _shelves24(s, seed=1533, dim=.42); s.paint(s.Y > -1, '0a0e12', .5); s.halo(288, 70, 330, 'ffc878', .42)
    s.solid(s.rect(-4, 104, KW + 4, 186), ramp('2c180c', '6a4024', 'a8703e', 'e0a868'), 10, tex=1.2, texs=(60, 3), seed=1534); s.paint(s.rect(0, 104, KW, 107), 'ffe4a8', .8)
    # 등
    BR = ramp('5a3c10', 'b88830', 'ffe08c'); s.solid(s.rect(284, 58, 292, 106), BR, 2); s.solid(s.ell(288, 106, 24, 5), BR, 2); GR = ramp('0c3c28', '1f7a54', '4cc08c', 'c0ffe0'); s.solid(s.poly([(244, 58), (258, 30), (318, 30), (332, 58)]), GR, 8); s.paint(s.rect(246, 56, 330, 60), 'fff4c0', 1, .6); s.halo(288, 66, 120, 'fff0b8', .4)
    # 카드
    s.solid(s.poly([(204, 122), (372, 122), (396, 176), (180, 176)]), ramp('b8a070', 'f0e0b8', 'fffaea', 'ffffff'), 4); s.paint(_ktxt('사서', [(212, 127), (250, 127), (247, 144), (207, 144)]), '8a7058'); s.paint(s.line([(200, 146), (380, 146)], 1), 'c8a878'); m = _ktxt('신재이', [(228, 143), (346, 143), (354, 174), (220, 174)]); s.paint(np.roll(m, (1, 1), (0, 1)), 'e8c890'); s.paint(m, '2c2838'); s.halo(288, 156, 90, 'fff0b8', .24)
    # 오른쪽: 연필을 쥔 손 (하얀 소매, 검은 재킷)
    SK = ramp('9a6a54', 'dca888', 'fbdcc4', 'fff4e8'); s.solid(s.curve([(600, 116, 1.3), (520, 128, 1.1), (452, 140, 1)], 54), ramp('07070c', '14141e', '2a2a38', '4a4a60'), 14); s.solid(s.curve([(456, 139, 1), (436, 142, 1)], 44), ramp('b8bcc8', 'eef0f6', 'ffffff'), 3); s.solid(s.curve([(434, 142, 1), (404, 144, 1.1), (386, 146, 1)], 32), SK, 8)
    PN = ramp('8a5a10', 'e0a024', 'ffd860', 'fff4b0'); s.solid(s.poly([(352, 158), (420, 92), (427, 98), (360, 164)]), PN, 2); s.solid(s.poly([(352, 158), (360, 164), (344, 171)]), ramp('a87c50', 'e8c498', 'fff0d8'), 1); s.paint(s.poly([(348, 165), (351, 167.6), (344, 171)]), '1c1a22'); s.solid(s.poly([(420, 92), (427, 98), (433, 92), (426, 86)]), ramp('a84a44', 'f09080', 'ffc8b8'), 1)
    s.solid(s.curve([(394, 132, 1), (376, 132, 1), (368, 146, .9)], 11), SK, 3); [s.solid(s.curve([(392, 142 + i * 8, 1), (374, 146 + i * 7, 1), (364 + i * 5, 154 + i * 5, .8)], 10.5), SK, 3) for i in range(3)]
    # 왼쪽: 종이에서 살로 돌아오는 팔 (파란 소매, 앞치마 끈)
    s.solid(s.curve([(-24, 116, 1.3), (56, 128, 1.1), (124, 140, 1)], 52), ramp('24404c', '4a7484', '86b0bc', 'd0e8ec'), 14, tex=.8, texs=(14, 5), seed=1535); s.solid(s.curve([(120, 139, 1), (138, 142, 1)], 44), ramp('8aa0a8', 'd4e4e8', 'ffffff'), 3); hand = s.curve([(138, 142, 1), (170, 144, 1.1), (190, 146, 1)], 32); fs = [s.curve([(182, 134 + i * 8, 1), (208, 138 + i * 7.6, 1), (222 - i * 2, 142 + i * 7, .8)], 10.5) for i in range(4)]; th = s.curve([(168, 132, 1), (188, 120, 1), (206, 118, .8)], 12)
    [s.solid(x, SK, 3 if i else 8) for i, x in enumerate([hand, th, *fs])]; al = hand | th | fs[0] | fs[1] | fs[2] | fs[3]; pp = al & (s.noise(9, 7, 2, seed=1536) > .40 + (s.X - 130) / 190); s.tones(pp, .5 + .4 * s.noise(4, 1.6, 2, seed=1537), ramp('b8a888', 'e8dcc0', 'fffaf0')); [s.paint(s.line([(138 + i * 3, 128 + i * 4.4), (170 - i * 2, 129 + i * 4.4)], 1) & pp, '6a6070', .8) for i in range(7)]
    for x, y, z, a in zip(r.uniform(20, 230, 54), r.uniform(6, 128, 54), r.uniform(1.2, 5, 54), r.uniform(0, 3, 54)): s.solid(s.poly([(x + z * np.cos(a + q), y + z * .7 * np.sin(a + q)) for q in (0, 1.4, 3.0, 4.5)]), ramp('c8b48c', 'fff4d8', 'ffffff'), 1, line=.1)
    s.motes(150, (120, 10, 460, 150), ('fff4c0', 'ffd880', 'ffffff'), 1538, (1, 2), .7); return s

# ---------------------------------------------------------------- 25챕터
def _sheet25(s, x, y, w, h, a=0.0, dim=1.0, lines=4, glow=0.0):
    """글씨가 적힌 하얀 낱장"""
    p = lambda u, v: (x + (u * np.cos(a) - v * np.sin(a)), y + (u * np.sin(a) + v * np.cos(a))); R = ramp('5c84a0', 'b8d8e8', 'f4fcff', 'ffffff') if dim < 1 else ramp('8aa8bc', 'dcecf4', 'ffffff', 'ffffff'); s.solid(s.poly([p(-w, -h), p(w, -h), p(w, h), p(-w, h)]), R, 2, line=.3, base=.62 * dim)
    [s.paint(s.line([p(-w * .7, -h * .7 + i * h * 1.4 / max(1, lines)), p(w * (.7 if i % 2 else .4), -h * .7 + i * h * 1.4 / max(1, lines))], 1), '6a8098', .75 * dim) for i in range(lines)]
def _ice25(s, cx, cy, seed, n=(34, 28, 22, 16), dim=1.0):
    """심장을 겹겹이 감싼 얼음과 낱장"""
    r = rnd(seed); s.sky([(0, '1c4666'), (90, '4c8cac'), (180, '9cd0e0')]); d = np.hypot((s.X - cx) / 1.6, s.Y - cy); s.tones(d < 400, np.clip(1.0 - d / 210 + .22 * (s.noise(40, 60, 3, seed=seed) - .5), 0, 1), ramp('123450', '2c6484', '5c9cba', '9cd0e2', 'd8f4fa'))
    for q, m, sz in zip((176, 134, 98, 68), n, (17, 14, 11, 8.6)):
        for i in range(m): a = 2 * np.pi * (i + .37 * (q % 5)) / m + r.uniform(-.04, .04); x, y = cx + 1.6 * q * np.cos(a), cy + q * np.sin(a); -20 < y < 200 and -20 < x < 596 and _sheet25(s, x, y, sz * .72, sz, a + np.pi / 2 + r.uniform(-.2, .2), dim * (1.06 - q / 420), 3)
    for i in range(26): a = r.uniform(0, 6.28); q0, q1 = r.uniform(30, 60), r.uniform(120, 330); s.paint(s.line([(cx + 1.6 * q0 * np.cos(a), cy + q0 * np.sin(a)), (cx + 1.6 * q1 * np.cos(a + r.uniform(-.06, .06)), cy + q1 * np.sin(a + r.uniform(-.06, .06)))], 1), 'eaffff', .45)
def _heart25(s, x, y, k=1.0):
    """주먹만 한 심장: 결이 진 호박색 돌"""
    IC = ramp('6ab0cc', 'b8e4f0', 'f0fcff', 'ffffff'); [s.solid(s.poly([(x + a * k, y - 34 * k), (x + (a + b) * k, y - 8 * k), (x + (a + b * .5) * k, y + 30 * k), (x + (a - b * .6) * k, y + 26 * k), (x + (a - b * .8) * k, y - 12 * k)]), IC, 5, line=.2) for a, b in ((-24, 15), (25, 16), (0, 22))]; s.halo(x, y, 74 * k, 'ffcf80', .30)
    P = lambda *q: s.poly([(x + a * k, y + b * k) for a, b in q]); s.paint(P((-1, -17), (12, -8), (11, 7), (2, 17), (-11, 8), (-11, -8)), 'c86a1c', 1, .05); s.paint(P((-1, -17), (12, -8), (2, -2), (-11, -8)), 'ffd878', 1, .1); s.paint(P((2, -2), (12, -8), (11, 7), (2, 17)), 'f09a34', 1, .06); s.paint(P((-11, -8), (2, -2), (-1, 7), (-10, 4)), 'fff4c8', 1, .12)
@key
def vow_core():
    """섬의 심장 앞: 겹겹이 선 낱장 한가운데서 아주 느리게 뛰는 빛. 얼음에 나란히 손을 올린 두 사람"""
    s = Key(1601, sun=(0, -.7), rimdir=(0, -1), rimcol='eafcff', rimk=1.2); r = rnd(1602); _ice25(s, 288, 74, 1603); _heart25(s, 288, 74, 1.15)
    m = s.Y > 158 + 5 * np.sin(s.X / 60); s.tones(m, .55 + .5 * (s.noise(50, 4, 3, seed=1604) - .5), ramp('4a86a4', '94c8dc', 'd8f0f8', 'ffffff'))
    taeha(s, 176, 214, 142, pose='low'); hanryeong(s, 404, 214, 152, flip=True, pose='hand', wind=.3); [s.paint(s.ell(x + i * 6 * d, y - i * 3, 5 + i * 2, 3 + i), 'ffffff', .30 - i * .07) for x, y, d in ((206, 92, 1), (370, 84, -1)) for i in range(4)]
    s.motes(170, (60, 0, 520, 170), ('ffffff', 'd8f4ff', 'ffe8b0'), 1605, (1, 2), .5); return s
@key
def vow_oath():
    """기한 지난 협약서 위의 두 손: 연필 두 자루가 한 장의 종이에 나란히 줄을 고쳐 쓴다"""
    s = Key(1611, sun=(0, -.9), rimdir=(0, -1), rimcol='f0fcff', rimk=1.1); r = rnd(1612); s.sky([(0, '2c6484'), (100, '8cc4d8'), (180, 'd8eef4')]); s.tones(s.Y > -1, .5 + .5 * (s.noise(60, 9, 3, seed=1613) - .5) + .2 * (s.Y / 180) - .0, ramp('3a7492', '7cb4cc', 'b8dcea', 'eefafc')); _heart25(s, 288, 4, .9); s.halo(288, 20, 240, 'fff0c8', .26)
    # 얼음 속에서 비치는 낱장들
    [_sheet25(s, x, y, 11, 14, a, .74, 3) for x, y, a in ((60, 26, .2), (120, 12, -.3), (186, 30, .15), (392, 26, -.2), (456, 10, .3), (520, 30, -.12), (28, 70, -.2), (550, 74, .24))]
    # 종이
    PP = ramp('b8b8b0', 'f0ecdc', 'fffdf4', 'ffffff'); s.paint(s.poly([(150, 60), (434, 60), (488, 184), (96, 184)]), '2c5c78', .28); s.solid(s.poly([(156, 52), (422, 52), (472, 182), (106, 182)]), PP, 4); m = _ktxt('협약서', [(222, 56), (356, 56), (362, 84), (216, 84)]); s.paint(m, '2c3c5c')
    for i, y in enumerate((94, 108, 122, 136, 150, 164)): x0, x1 = 156 - i * 5.4, 420 + i * 5.6; s.paint(s.line([(x0, y), (x1 - (i % 3) * 34, y)], 2), '8a94a8', .55); i in (1, 3) and s.paint(s.line([(x0 + 10, y - 1), (x1 - 90, y - 2)], 2), 'd0382c', .9)
    s.paint(s.poly([(398, 56), (420, 56), (424, 74), (400, 75)]), 'ffe27a'); s.paint(s.line([(403, 62), (417, 62)], 1), 'b8302c'); s.paint(s.line([(404, 67), (416, 67)], 1), 'b8302c'); [s.solid(s.ell(x, 172, 9, 7), ramp('8a1c18', 'c83a30', 'f08070'), 1, line=0) for x in (398, 420)]
    SK = ramp('9a6a54', 'dca888', 'fbdcc4', 'fff4e8')
    def arm(x0, y0, x1, y1, sl, cuff, d, seed):
        s.solid(s.curve([(x0, y0, 1.3), ((x0 + x1) / 2, (y0 + y1) / 2 - 6, 1.1), (x1, y1, 1)], 56), sl, 14, tex=.7, texs=(12, 5), seed=seed); s.solid(s.curve([(x1 - d * 2, y1, 1), (x1 + d * 15, y1 + 1, 1)], 45), cuff, 3); hx, hy = x1 + d * 40, y1 + 3; s.solid(s.curve([(x1 + d * 13, y1 + 1, 1), (hx, hy, 1.1), (hx + d * 16, hy + 2, .9)], 32), SK, 8)
        tx, ty = hx + d * 40, hy + 26; PN = ramp('8a5a10', 'e0a024', 'ffd860', 'fff4b0'); ux, uy = hx - d * 22, hy - 48; n = np.array([-(uy - ty), ux - tx]) / np.hypot(ux - tx, uy - ty) * 4; bx, by = tx + (ux - tx) * .14, ty + (uy - ty) * .14; s.solid(s.poly([(bx + n[0], by + n[1]), (ux + n[0], uy + n[1]), (ux - n[0], uy - n[1]), (bx - n[0], by - n[1])]), PN, 2); s.solid(s.poly([(bx + n[0], by + n[1]), (bx - n[0], by - n[1]), (tx, ty)]), ramp('a87c50', 'e8c498', 'fff0d8'), 1); s.paint(s.ell(tx - d * 1, ty - 1.4, 2, 2), '1c1a22')
        s.solid(s.curve([(hx + d * 4, hy - 13, 1), (hx + d * 22, hy - 8, 1), (hx + d * 30, hy + 8, .9)], 11), SK, 3); [s.solid(s.curve([(hx + d * 6, hy - 2 + i * 7, 1), (hx + d * (24 - i), hy + 3 + i * 6, 1), (hx + d * (30 - i * 5), hy + 12 + i * 4, .8)], 10.4), SK, 3) for i in range(3)]
    arm(-26, 92, 88, 104, ramp('101a30', '22355c', '3c5688', '6c88bc'), ramp('8a929c', 'e0e4ea', 'ffffff'), 1, 1614); arm(604, 84, 494, 100, ramp('07070c', '14141e', '2a2a38', '4a4a60'), ramp('b8bcc8', 'eef0f6', 'ffffff'), -1, 1615)
    s.paint(s.curve([(86, 112, 1), (92, 120, 1), (104, 126, 1), (108, 118, 1)], 3), 'e03838', 1, .08); s.motes(120, (80, 0, 500, 120), ('ffffff', 'd8f4ff', 'ffe8b0'), 1616, (1, 2), .5); return s
@key
def vow_uniforms():
    """둥근 지붕 밑의 스물네 사람: 저마다 가슴에 하얀 낱장을 한 장씩 안고 있다. 낱장이 저희끼리 떠오르기 시작한다"""
    s = Key(1621, sun=(0, -.9), rimdir=(0, -1), rimcol='fffbe4', rimk=1.0); r = rnd(1622); s.sky([(0, 'cfe4dc'), (70, 'f4ecd0'), (180, 'c8a070')])
    for i in range(18): a, b = -1.5 + 3 * i / 18, -1.5 + 3 * (i + 1) / 18; s.solid(s.poly([(288 + 60 * np.sin(a), -6), (288 + 60 * np.sin(b), -6), (288 + 420 * np.sin(b), 66), (288 + 420 * np.sin(a), 66)]), ramp('6aa094', 'a8d0c4', 'e4f6ec') if i % 2 else ramp('8cb8ac', 'cce8dc', 'ffffff'), 2, line=.2, rim=0)
    s.solid(s.rect(0, 60, KW, 68), ramp('8a6a40', 'e0c08c', 'fff0c8'), 2)
    for j in range(3):
        x = 0
        while x < KW: w = r.uniform(4, 8); h = r.uniform(9, 14); s.tones(s.rect(x, 86 + j * 18 - h, x + w - .8, 86 + j * 18), np.full(s.X.shape, .4), ramp(*(('4a1c18', '8a3a34', 'c86a60'), ('1c3a4c', '2f5a7a', '6a98b8'), ('2c402a', '4a6a44', '8aac80'), ('6a4c20', 'c89a4a', 'f0d08c'))[int(r.integers(4))])); x += w
        s.solid(s.rect(0, 86 + j * 18, KW, 89 + j * 18), ramp('4a2c18', '9a6c44', 'd8a878'), 1, line=0)
    m = s.Y > 122; s.tones(m, .5 + .4 * (s.noise(40, 4, 3, seed=1623) - .5), ramp('4a2e1c', '8a5c3c', 'bc8a5c', 'e4b888')); s.shaft([(220, 0), (356, 0), (470, 180), (106, 180)], 'fff8dc', .34, 20); HR = ('4a3a34', '8a6a4a', 'c8c4bc', '6a4434', '2c2830', 'a87c50', 'e0dcd4', '5a4a5a'); UN = ramp('8a9cac', 'd0dce4', 'f8fcff', 'ffffff')
    def uni(x, y, h, i, d=1):
        k = h / 100; person(s, x, y, h, UN, hair=HR[i % 8], flip=d < 0, long=i % 3 == 0); s.solid(s.ell(x, y - 88 * k, 6.8 * k, 7.2 * k), ramp('9a6a54', 'e4b898', 'fbdcc4'), 3, line=0, rim=0); [s.paint(s.ell(x + a * k, y - 88.6 * k, .95 * k, 1.3 * k), '2a2230') for a in (-3, 3)]; s.paint(s.line([(x - 1.8 * k, y - 84 * k), (x + 1.8 * k, y - 84 * k)], max(1, int(k))), '8a5040', .8); [s.paint(s.ell(x + a * k, y - (62 - b * 8) * k, 1.3 * k, 1.3 * k), 'c8a040') for a in (-4, 4) for b in range(4)]; _sheet25(s, x + d * 1 * k, y - 52 * k, 9 * k, 12 * k, d * .08, 1.0, 3)
    for y, h, xs in ((140, 62, (92, 142, 192, 242, 334, 384, 434, 484)), (160, 84, (58, 120, 182, 394, 456, 518)), (190, 118, (24, 108, 468, 552))): [uni(x, y, h, i * 3 + int(h) % 7, 1 if x < 288 else -1) for i, x in enumerate(xs)]
    # 앞장선 사람: 소매를 두 번 접었다
    uni(288, 236, 186, 2); k = 1.86; [s.solid(s.rect(288 + d * 23 * k - 6 * k, 236 - 40 * k, 288 + d * 23 * k + 5 * k, 236 - 34 * k), ramp('8a9cac', 'c8d8e0', 'f0f8fc'), 2) for d in (-1, 1) if False]
    [_sheet25(s, x, y, 7 * z, 9 * z, a, 1.0, 3) for x, y, z, a in zip(r.uniform(20, 556, 26), r.uniform(6, 78, 26), r.uniform(.5, 1.3, 26), r.uniform(-.8, .8, 26))]; s.motes(120, (60, 0, 520, 170), ('ffffff', 'fff4d0'), 1624, (1, 2), .5); return s
@key
def vow_bridge():
    """하얀 다리 위의 10분: 떨어지던 파란 책을 받아 든 손과 올려다보는 아이. 그 뒤로 선 하얀 머리와 긴 줄"""
    s = Key(1631, sun=(.6, -.6), rimdir=(1, -1), rimcol='fff4c0', rimk=1.1); r = rnd(1632); s.sky([(0, '3c94d0'), (60, '98d4ec'), (104, 'fff0cc')]); s.halo(500, 10, 330, 'fff0b0', .4); [s.solid(s.ell(x, y, w, h), ramp('c8e0ec', 'ffffff', 'ffffff'), 5, line=0, rim=0) for x, y, w, h in ((90, 20, 46, 8), (120, 13, 30, 10), (330, 26, 40, 7))]
    WL = (('7a3c28', 'b86848', 'e0987c'), ('a89470', 'dccaa4', 'fff4dc'), ('8a4a30', 'c87c58', 'f0ac8c'), ('b8a888', 'ece0c4', 'ffffff')); DR = ('d83a3a', '2f7ac0', '3a9a5a', 'e8b030', '8a4aa0')
    for i, x in enumerate(range(-6, KW, 37)): t = 34 + (i * 7 % 5) * 6; s.solid(s.rect(x, t, x + 37, 100), ramp(*WL[i % 4]), 3, rim=.3); [s.paint(s.rect(x + 5 + a * 11, t + 6 + b * 15, x + 11 + a * 11, t + 16 + b * 15), 'f4faf8' if (a + b) % 2 else '6a98ac') for a in range(3) for b in range(2)]; s.paint(s.rect(x + 14, 84, x + 23, 100), DR[i % 5])
    m = s.Y > 98; s.tones(m, .5 + .5 * (s.noise(44, 3, 3, seed=1633) - .5) + .1, ramp('1c5c68', '3c8c94', '7cc4c0', 'd8f8ec'))
    yy = lambda x: 158 - 26 * (1 - ((x - 288) / 330) ** 2); W2 = ramp('8a98a0', 'd8e4e8', 'ffffff', 'ffffff'); X = np.arange(-20, KW + 30, 12); dk = s.poly([(x, yy(x)) for x in X] + [(KW + 20, 190), (-20, 190)]); s.solid(dk, ramp('8a7a5c', 'd0c09c', 'f4e8cc', 'fffaf0'), 5, tex=.7, texs=(20, 3), seed=1634)
    [s.paint(s.line([(x, yy(x) + 2), (x, yy(x) - 38)], 2), 'f4fafc') for x in range(-8, KW + 12, 13)]; s.solid(s.curve([(x, yy(x) - 38, 1) for x in X], 5), W2, 2); s.solid(s.curve([(x, yy(x) + 1, 1) for x in X], 4), W2, 2)
    for x in (92, 486): s.solid(s.curve([(x - 26, yy(x) - 38, 1), (x - 10, yy(x) - 74, 1), (x, yy(x) - 100, 1), (x + 10, yy(x) - 74, 1), (x + 26, yy(x) - 38, 1)], 4), W2, 2); s.solid(s.rect(x - 7, yy(x) - 120, x + 7, yy(x) - 100), ramp('5a4020', 'b88838', 'ffe08c'), 2); s.paint(s.rect(x - 4, yy(x) - 117, x + 4, yy(x) - 103), 'ffe8a0', 1, .3)
    s.halo(288, 150, 200, 'fff0a8', .34, 1.4, 3.0); s.paint((np.abs(np.hypot((s.X - 300) / 3.0, s.Y - 176) - 46) < .8) & dk, 'fffbe0', .8, .2); UN = ramp('8a9cac', 'd0dce4', 'f8fcff', 'ffffff'); HR = ('4a3a34', 'c8c4bc', '6a4434', '2c2830', 'a87c50', 'e0dcd4')
    [person(s, x, 176 + i * 2, 84 + i * 3, UN, hair=HR[i % 6], flip=True, long=i % 2 == 0) for i, x in enumerate((430, 458, 488, 520, 552))]; [_reader24(s, x, 170, 76, c, d, i) for i, (x, c, d) in enumerate(((40, ('8a8068', 'd8ccb0', 'fff8e4'), 1), (86, ('5c7088', 'a8c0d8', 'e0ecf8'), 1)))]
    hanryeong(s, 336, 196, 132, flip=True, pose='pocket', wind=.4)
    # 아이와 무릎을 굽힌 사람
    person(s, 236, 188, 74, ramp('a87818', 'e8c040', 'fff0a0'), hair='a8703c', flip=True); person(s, 176, 214, 122, UN, hair='8a7a70'); s.solid(s.curve([(188, 152, 1), (204, 158, 1), (216, 156, .9)], 11), UN, 3); SK = ramp('9a6a54', 'dca888', 'fbdcc4', 'fff4e8'); BK = ramp('143c6a', '2f7ac0', '80b8ec'); s.solid(s.poly([(204, 148), (222, 143), (224, 160), (206, 165)]), BK, 2); s.solid(s.poly([(222, 143), (238, 147), (239, 164), (224, 160)]), BK, 2); s.paint(s.poly([(206, 147), (222, 142.4), (237, 146), (222, 145)]), 'ffffff'); s.solid(s.ell(214, 163, 6, 4), SK, 2)
    s.motes(110, (110, 30, 460, 176), ('fffbe0', 'ffe8a0', 'ffffff'), 1635, (1, 2), .5); return s

# ---------------------------------------------------------------- 26챕터
def _gear26(s, x, y, r, n, rp, a=0.0, k=1.0):
    d = np.hypot(s.X - x, s.Y - y); t = np.arctan2(s.Y - y, s.X - x) + a; m = d < r + 5 * (np.cos(t * n) > 0); s.solid(m, rp, 4, tex=.4, texs=(9, 5), seed=n); w = (d < r * .74) & (d > r * .28) & (np.abs(np.sin(t * 2.5)) > .30); s.paint(w, '14100e', .86); s.paint(np.abs(d - r * .88) < 1, '2a1c10', .6); s.solid(d < r * .20, rp, 2)
def _top26(s, seed, y1=112, sun=288):
    """꼭대기의 창들과 그 아래의 런던"""
    r = rnd(seed); s.sky([(0, 'f4ecd8'), (180, 'd8c8a4')])
    for i in range(8):
        a, b = -1.16 + 2.32 * i / 8, -1.16 + 2.32 * (i + 1) / 8; x0, x1 = 288 + 330 * np.sin(a) + 5, 288 + 330 * np.sin(b) - 5; c = 1 - np.cos((a + b) / 2); t, u = 12 + c * 10, y1 - c * 4; s.solid(s.rect(x0 - 5, t - 6, x1 + 5, u + 6), ramp('b8a888', 'ece4d0', 'ffffff'), 2, line=.25); m = s.rect(x0, t, x1, u); s.paint(m, '7cc4e8'); s.tones(m, np.clip((s.Y - t) / (u - t), 0, 1), ramp('4ca4dc', '8cd0ee', 'd4f0f0', 'fff4d4')); q = x0
        while q < x1: w = r.uniform(7, 15); h = r.uniform(6, 20); s.paint(s.rect(q, u - h, q + w - 1, u) & m, ('c8b89c', 'b86a54', 'd8ccb0', 'a89a88', '8a9a94')[int(r.integers(5))]); q += w
        s.paint(s.rect((x0 + x1) / 2 - 1, t, (x0 + x1) / 2 + 1, u), 'ffffff')
    fl = y1 + 12 + 14 * (1 - np.sqrt(np.clip(1 - ((s.X - 288) / 460) ** 2, 0, 1))); m = s.Y > fl; s.tones(m, .5 + .5 * (s.noise(44, 4, 3, seed=seed + 1) - .5), ramp('8a6c44', 'c4a474', 'e8d0a0', 'fff0cc')); s.solid(s.rect(0, 0, KW, 7), ramp('8a6a30', 'd0a850', 'fff0b0'), 2); s.halo(sun, 0, 190, 'fffbe0', .5)
SK26 = ramp('9a6a54', 'dca888', 'fbdcc4', 'fff4e8')
@key
def ldn_kalix():
    """하얀 것이 벗겨지는 얼굴: 주근깨, 한쪽만 올라간 입꼬리, 이마의 안전모 자국. 손바닥을 위로 한 두 손"""
    s = Key(1701, sun=(-.5, -.7), rimdir=(-1, -.6), rimcol='ffe8b0', rimk=1.1); r = rnd(1702); s.sky([(0, '2a221c'), (180, '6a5236')]); G = ramp('3a2810', '7a5a24', 'c09040', 'f4cc78')
    [_gear26(s, *g, G if i % 2 else ramp('2c2014', '5c4422', '94702e', 'c89c4c'), a) for i, (g, a) in enumerate((((96, 40, 60, 26), .1), ((196, 120, 40, 18), .3), ((452, 52, 74, 30), .2), ((544, 142, 44, 20), 0), ((22, 150, 40, 18), .2)))]; s.shaft([(120, 0), (330, 0), (470, 180), (170, 180)], 'fff0c0', .34, 18); OR = ramp('8a3c08', 'e07820', 'ffa848', 'ffdc9c')
    # 몸
    s.solid(s.poly([(176, 190), (188, 142), (226, 122), (264, 112), (312, 112), (350, 122), (388, 142), (400, 190)]), OR, 16, tex=.5, texs=(12, 6), seed=1703); s.solid(s.poly([(258, 112), (288, 134), (318, 112), (312, 104), (264, 104)]), ramp('b8a488', 'f0e4cc', 'ffffff'), 3); s.paint(s.rect(287, 132, 290, 180), 'fff0c8'); s.solid(s.rect(222, 140, 256, 154), ramp('c8c0b0', 'ffffff', 'ffffff'), 1); [s.paint(s.rect(226, 144 + i * 4, 250 - i * 7, 146 + i * 4), '5a6a8a') for i in range(2)]
    s.solid(s.rect(272, 88, 304, 118), SK26, 5); s.solid(s.ell(288, 62, 35, 42), SK26, 12); s.solid(s.ell(252, 66, 6, 10), SK26, 3); s.solid(s.ell(324, 66, 6, 10), SK26, 3)
    # 머리카락
    HR = ramp('3a1e10', '6e4024', 'a4683c', 'd89c64'); s.solid(s.poly([(250, 62), (248, 34), (262, 12), (290, 4), (316, 12), (330, 36), (326, 62), (320, 42), (304, 32), (282, 34), (262, 38), (256, 48)]), HR, 7, tex=.7, texs=(3, 7), seed=1704); [s.solid(s.poly([(x, 18), (x + 6 + i * 2, 5 - (i * 3) % 4), (x + 18, 18)]), HR, 3) for i, x in enumerate((256, 270, 284, 300))]; s.paint(s.curve([(258, 42, 1), (288, 36, 1), (318, 42, 1)], 3), 'c07858', .55)
    # 얼굴
    for d in (-1, 1): x = 288 + d * 14; s.paint(s.ell(x, 63, 6.6, 4.8), 'ffffff'); s.paint(s.ell(x + 1, 63.4, 3.6, 4.4), '6a3c1c'); s.paint(s.ell(x + 1, 63.4, 1.7, 2.4), '1a100c'); s.paint(s.ell(x + 2.4, 61.6, 1.1, 1.1), 'ffffff'); s.paint(s.curve([(x - 8, 58.6, 1), (x, 56.4, 1), (x + 8, 58.6, 1)], 2), '4a2818'); s.paint(s.curve([(x - 8, 50 - d * 1.5, 1), (x + 8, 49 + d * 1.5, 1)], 3), '6e4024')
    s.paint(s.curve([(290, 64, 1), (293, 75, 1), (287, 77, 1)], 2), 'b87c60'); s.paint(s.curve([(276, 88, 1), (288, 90, 1), (302, 84, 1)], 2.4), '9a4c3c'); [s.paint(s.ell(288 + a, 72 + b, 1.1, 1.1), 'b8703c', .85) for a, b in ((-20, 0), (-15, 3), (-11, -1), (-23, 5), (12, 0), (17, 3), (21, -1), (24, 4), (-4, -3), (5, -3))]
    # 아직 하얀 쪽: 오른쪽 귀퉁이부터 벗겨져 날아간다
    wm = s.poly([(330, 28), (318, 34), (322, 46), (310, 50), (314, 62), (302, 72), (311, 84), (300, 96), (296, 106), (322, 98), (334, 66)]) & (s.ell(288, 62, 37, 44) | s.ell(324, 66, 7, 11)); s.tones(wm, .72 + .4 * (s.noise(8, 2.4, 2, seed=1705) - .5), ramp('a8a49c', 'e4e2da', 'ffffff', 'ffffff')); [s.solid(s.poly([(x, y), (x + 9 * z, y - 4 * z), (x + 12 * z, y + 5 * z), (x + 3 * z, y + 9 * z)]), ramp('b8b4ac', 'f0eee6', 'ffffff'), 1, line=.3) for x, y, z in zip(r.uniform(330, 470, 22), r.uniform(6, 120, 22), r.uniform(.35, 1.1, 22))]
    # 두 손
    for d in (-1, 1):
        x = 288 + d * 66; s.solid(s.curve([(288 + d * 104, 150, 1), (x + d * 24, 170, 1)], 34), OR, 9); s.solid(s.ell(x, 166, 25, 13), SK26, 7); [s.solid(s.curve([(x - d * (6 + i * 1), 160 + i * 5, 1), (x - d * (28 - abs(i - 1.4) * 4), 152 + i * 7, .8)], 7), SK26, 2) for i in range(4)]; s.paint(s.ell(x + d * 4, 165, 13, 6), 'd8443a', .38)
    s.paint(s.curve([(260 - 12, 172, 1), (260 - 14, 181, 1)], 3), 'ff8ab8', 1, .1); s.halo(276, 60, 90, 'fff0c8', .22); s.motes(160, (120, 0, 480, 170), ('ffffff', 'fff0c0', 'e8e4dc'), 1706, (1, 2), .5); return s
@key
def ldn_glass():
    """젖빛 유리 한 장: 거꾸로 선 숫자, 유리 너머에서 맞잡는 두 손의 그림자, 줄이 그어지는 글씨"""
    s = Key(1711, sun=(.6, -.4), rimdir=(1, -.2), rimcol='fffdf0', rimk=1.4); r = rnd(1712); s.sky([(0, 'e8e4d4'), (180, 'c8c4b8')]); m = s.X > 150; s.tones(m, np.clip(.86 - np.hypot((s.X - 420) / 300, (s.Y - 70) / 170) * .55 + .22 * (s.noise(50, 26, 3, seed=1713) - .5), 0, 1), ramp('94a8b8', 'c4d2d8', 'eef2ec', 'fffef4')); s.halo(424, 50, 220, 'fff8dc', .5)
    # 유리 너머의 두 사람
    def shade(pts, a=.62): s.paint(pts, '8296a8', a)
    for z, a in ((4, .16), (2, .22), (0, .52)): shade(s.poly([(322 - z, 184), (330 - z, 92 - z), (352, 78 - z), (388 + z, 90 - z), (396 + z, 184)]), a); shade(s.ell(358, 56, 20 + z, 24 + z), a); shade(s.poly([(470 - z, 184), (476 - z, 100 - z), (500, 86 - z), (532 + z, 98 - z), (540 + z, 184)]), a); shade(s.ell(504, 66, 18 + z, 21 + z), a); shade(s.curve([(384, 100, 1), (412, 118, 1), (436, 116, .8)], 17 + z), a); shade(s.curve([(482, 106, 1), (460, 120, 1), (436, 116, .8)], 16 + z), a)
    s.halo(436, 114, 46, 'fffbe0', .55); [s.paint(s.ell(436 + 4 * np.sin(i), 84 - i * 11, 6 + i * 1.6, 5), 'ffffff', .4 - i * .06) for i in range(5)]
    # 시계판의 테두리와 거꾸로 선 숫자
    for q, w in ((238, 2), (196, 1.2)): s.paint(np.abs(np.hypot(s.X - 300, s.Y + 96) - q) < w, '5c7898', .75)
    for a, bars in ((-.50, (0, 1)), (.06, (0, 1, 2)), (.62, (0,))):
        cx, cy = 300 + 216 * np.sin(a), -96 + 216 * np.cos(a); u, v = np.array([np.cos(a), -np.sin(a)]), np.array([np.sin(a), np.cos(a)]); P = lambda x, y: tuple(np.array([cx, cy]) + u * x + v * y); [s.paint(s.line([P(-14 + i * 6, -14), P(-14 + i * 6, 14)], 3), '46648a', .85) for i in bars]; s.paint(s.line([P(8, 14), P(14, -14)], 3), '46648a', .85); s.paint(s.line([P(20, 14), P(14, -14)], 3), '46648a', .85)
    [s.solid(s.rect(x, 0, x + 6, 180), ramp('6a5020', 'c89c40', 'ffe8a0'), 2) for x in (148, 286, 560)]
    m = _ktxt('각주 1', [(172, 110), (268, 108), (270, 142), (172, 144)]); s.paint(m, '26283c', .95); s.paint(s.line([(160, 128), (282, 124)], 3), 'c8281c', 1, .1); [s.paint(s.line([(174, 154 + i * 8), (262 - i * 26, 153 + i * 8)], 2), '6a6c80', .6) for i in range(2)]
    taeha(s, 80, 238, 226, pose='low'); s.shaft([(150, 0), (330, 0), (150, 180), (40, 180)], 'fffbe8', .18, 20); s.motes(90, (20, 0, 540, 170), ('ffffff', 'fff4d0'), 1714, (1, 2), .4); return s
@key
def ldn_fall():
    """창에서 내려다본 4초: 놓은 손, 등을 아래로 하고 떨어지는 사람, 까마득한 마당에 펼친 색색의 이불보"""
    s = Key(1721, sun=(-.3, -.8), rimdir=(0, -1), rimcol='fff8dc', rimk=1.0); r = rnd(1722); s.sky([(0, 'c0b494'), (180, 'd4c8a8')]); s.tones(s.Y > -1, .55 + .5 * (s.noise(30, 18, 3, seed=1723) - .5), ramp('8c8468', 'b8ac8c', 'd8ccac', 'f0e6c8'))
    # 멀리 아래: 지붕, 강, 길
    for i in range(70):
        x, y = r.uniform(-10, KW), r.uniform(-10, 180); w, h = r.uniform(16, 34), r.uniform(12, 24)
        if 200 < x < 420 and 36 < y < 190: continue
        c = (('6a3424', 'a85c40', 'd08868'), ('4a5054', '848c8c', 'b4bcb8'), ('8a7a5c', 'c4b490', 'ece0c0'))[i % 3]; s.solid(s.rect(x, y, x + w, y + h), ramp(*c), 3, rim=.2, line=.4); s.paint(s.rect(x, y + h * .5, x + w, y + h * .5 + 1), c[2], .6)
    s.tones(s.poly([(430, -6), (520, -6), (600, 184), (468, 184)]), .55 + .5 * (s.noise(8, 26, 3, seed=1724) - .5), ramp('2c7484', '58a8b0', '9cd4d0', 'e8fcf0')); [s.solid(s.rect(446 + i * 16, 88, 452 + i * 16, 94), ramp('8a1c18', 'd8342c', 'ff8070'), 1) for i in (0, 3)]; s.paint(s.rect(420, 86, 590, 97), 'e0d4b4', .55)
    s.tones(s.poly([(214, 34), (410, 34), (438, 190), (190, 190)]), .6 + .3 * (s.noise(24, 8, 3, seed=1725) - .5), ramp('9c9474', 'c8bc98', 'e8dcb8', 'fff4d8'))
    # 이불보와 여덟 사람
    cx, cy, R = 352, 140, 31; cs = ('fffdf8', 'f4a090', 'ffe8a0', '94cef0', 'ffffff', 'e8c0ec', 'bce4a8', 'ffc870'); d = np.hypot(s.X - cx, (s.Y - cy) * 1.12); m = d < R; s.paint(s.ell(cx + 5, cy + 6, R + 3, R), '4a4430', .34)
    for i in range(6):
        for j in range(6): s.paint(m & s.rect(cx - R + i * R / 3, cy - R + j * R / 3, cx - R + (i + 1) * R / 3, cy - R + (j + 1) * R / 3), cs[(i * 3 + j * 5) % 8])
    [s.paint(m & (np.abs(((s.X - cx + R) % (R / 3))) < 1), 'b87c4c', .7) for _ in (0,)]; s.paint(m & (np.abs(((s.Y - cy + R) % (R / 3))) < 1), 'b87c4c', .7); s.paint(np.abs(d - R) < 1.4, 'a86c3c')
    for i, (h, c) in enumerate((('c03a30', 'ffc040'), ('6a4a34', '3a5a9a'), ('9a9a94', '3a6480'), ('2a2a30', '7a4a34'), ('f8f8fc', 'f0f0ea'), ('f0d870', '5ab0c0'), ('3a2820', '948a7c'), ('a0a0a4', '70707a'))): a = i * np.pi / 4 + .2; x, y = cx + (R + 5) * np.cos(a), cy + (R + 5) * .9 * np.sin(a); s.solid(s.ell(x, y, 6, 5), ramp('26222a', c, c), 1); s.solid(s.ell(x, y - 1, 3.6, 3.6), ramp('26222a', h, h), 1); s.paint(s.line([(x, y), (cx + (R - 2) * np.cos(a), cy + (R - 2) * .9 * np.sin(a))], 2), 'e6c6ac')
    # 탑의 벽: 아래로 좁아진다
    s.solid(s.poly([(-10, -10), (300, -10), (206, 30), (176, 190), (-10, 190)]), ramp('8a7850', 'c8b080', 'ecd8a8', 'fff4d4'), 6, tex=.4, texs=(14, 8), seed=1726); [s.paint(s.line([(x, -4), (120 + x * .30, 60), (110 + x * .24, 184)], 2), '9a8658', .55) for x in range(-60, 280, 34)]
    # 떨어지는 사람: 얼굴이 이쪽을 본다
    JK, LG = ramp('0e1830', '24385e', '3e5a8c', '6c8cc0'), ramp('0a0a10', '1a1c26', '30343f'); x, y = 290, 66
    s.paint(s.ell(376, 112, 0.1, 0.1), '4a4430', .18); [s.solid(s.curve(p, w), LG, 4) for p, w in (([(x - 10, y + 16, 1.1), (x - 26, y + 34, 1), (x - 20, y + 52, .8)], 15), ([(x + 8, y + 17, 1.1), (x + 28, y + 30, 1), (x + 42, y + 44, .8)], 15))]; [s.solid(s.ell(a, b, 7, 6), ramp('14141c', '3a3a48', '6a6a7c'), 2) for a, b in ((x - 19, y + 56), (x + 46, y + 47))]
    s.solid(s.curve([(x - 15, y - 12, 1), (x - 38, y - 24, 1), (x - 52, y - 42, .8)], 12), JK, 4); s.solid(s.curve([(x + 15, y - 11, 1), (x + 40, y - 18, 1), (x + 58, y - 34, .8)], 12), JK, 4); [s.solid(s.ell(a, b, 6, 5.4), SK26, 2) for a, b in ((x - 54, y - 47), (x + 61, y - 38))]; s.solid(s.poly([(x - 19, y - 18), (x + 19, y - 18), (x + 17, y + 20), (x - 17, y + 20)]), JK, 9, tex=.4, texs=(6, 4), seed=1727); s.paint(s.line([(x, y - 16), (x, y + 19)], 1), '9ab0d8', .7)
    s.solid(s.ell(x, y - 30, 15, 15), SK26, 5); s.solid(s.poly([(x - 17, y - 26), (x - 20, y - 42), (x - 9, y - 52), (x + 6, y - 53), (x + 18, y - 44), (x + 18, y - 28), (x + 12, y - 37), (x + 2, y - 35), (x - 8, y - 39)]), ramp('12402c', '2e7a50', '58b07c', 'a4e4b8'), 4, tex=.6, texs=(3, 4), seed=1728); [s.paint(s.ell(x + a, y - 28, 1.6, 2.2), '2a6ab8') for a in (-6, 6)]; s.paint(s.line([(x - 2.4, y - 20), (x + 2.4, y - 20)], 1), '8a5040'); s.paint(s.ell(x + 5, y - 19, .8, .8), '3a2420')
    [s.paint(s.line([(a, b), (a + (a - 290) * .26, b + (b - 78) * .26)], 1), 'ffffff', .6) for a, b in ((232, 40), (226, 84), (250, 16), (352, 24), (366, 66), (340, 104), (246, 134), (330, 12))]
    # 놓은 손
    s.solid(s.curve([(604, 20, 1.2), (536, 30, 1.05), (478, 44, .9)], 52), ramp('07070c', '14141e', '2a2a38', '4a4a60'), 13, tex=.5, texs=(12, 5), seed=1729); s.solid(s.curve([(484, 43, 1), (468, 46, 1)], 42), ramp('b8bcc8', 'eef0f6', 'ffffff'), 3); s.solid(s.ell(450, 50, 20, 17), SK26, 7); [s.solid(s.curve([(442, 40 + i * 7, 1), (424 - (i % 2) * 3, 38 + i * 9, 1), (408 + abs(i - 1.5) * 4, 40 + i * 11, .8)], 8.4), SK26, 3) for i in range(4)]; s.solid(s.curve([(452, 38, 1), (438, 22, 1), (430, 14, .8)], 9), SK26, 3)
    s.motes(70, (200, 0, 470, 170), ('ffffff', 'fff4d0'), 1730, (1, 2), .5); return s
@key
def ldn_tea():
    """꼭대기의 둥근 방: 여덟 창 가득한 런던, 하얀 식탁보, 네 번째 의자의 방석, 찻주전자를 든 신사"""
    s = Key(1731, sun=(0, -.9), rimdir=(0, -1), rimcol='fffbe4', rimk=1.0); _top26(s, 1732); W2 = ramp('a8987c', 'e4dcc8', 'fffdf6', 'ffffff')
    def chair(x, y, k, cu=None):
        s.solid(s.rect(x - 17 * k, y - 62 * k, x + 17 * k, y - 26 * k), W2, 4); s.paint(s.rect(x - 11 * k, y - 55 * k, x + 11 * k, y - 34 * k), 'd8ccb0', .7); [s.solid(s.rect(x + a * k, y - 24 * k, x + (a + 4) * k, y), W2, 1) for a in (-17, 13)]; s.solid(s.ell(x, y - 24 * k, 20 * k, 6 * k), W2, 2); cu and s.solid(s.ell(x, y - 27 * k, 17 * k, 5.4 * k), ramp(*cu), 2)
    [chair(x, y, k) for x, y, k in ((216, 158, .92), (286, 152, .84), (356, 158, .92))]; s.solid(s.poly([(186, 136), (398, 136), (386, 184), (198, 184)]), W2, 6, tex=.5, texs=(5, 30), seed=1733); s.solid(s.ell(292, 134, 110, 11), ramp('c8bca4', 'f4eee0', 'ffffff', 'ffffff'), 3)
    for i, x in enumerate((226, 268, 310)): s.solid(s.ell(x, 133, 14, 4), W2, 1); s.solid(s.poly([(x - 9, 120), (x + 9, 120), (x + 6, 132), (x - 6, 132)]), W2, 3); s.paint(s.ell(x, 120, 8, 2), 'a85c28'); [s.paint(s.ell(x + 2 * np.sin(j * 1.4 + i), 112 - j * 8, 3 + j * .9, 3), 'ffffff', .5 - j * .1) for j in range(4)]
    s.solid(s.ell(352, 131, 17, 4), W2, 1); [s.solid(s.ell(344 + j * 8, 128 - (j % 2) * 2, 5, 2.6), ramp('6a3818', 'b87038', 'e8a868'), 1) for j in range(3)]; chair(424, 180, 1.08, ('144a5c', '2f8aa4', '7cc8dc'))
    person(s, 486, 214, 172, ramp('08080e', '1a1a24', '32323f', '565668'), hair='a4a8b2', flip=True); k = 1.72; s.solid(s.ell(486, 214 - 88 * k, 6.8 * k, 7.4 * k), ramp('9a7058', 'e0b89c', 'f8dcc8'), 4, line=0, rim=0); [s.paint(s.ell(486 + a * k, 214 - 88.4 * k, .9 * k, 1.2 * k), '3a4454') for a in (-3, 3)]; s.paint(s.curve([(481, 214 - 83.6 * k, 1), (486, 214 - 82.8 * k, 1), (491, 214 - 83.8 * k, 1)], 1), 'a86c5c', .8); s.solid(s.poly([(478, 214 - 97 * k), (494, 214 - 97 * k), (499, 214 - 89 * k), (492, 214 - 93 * k), (480, 214 - 93 * k), (474, 214 - 88 * k)]), ramp('5a5e68', '9a9ea8', 'd4d8e0'), 3)
    s.solid(s.poly([(478, 214 - 77 * k), (494, 214 - 77 * k), (486, 214 - 56 * k)]), ramp('c8c8c8', 'ffffff', 'ffffff'), 1); s.paint(s.poly([(484, 214 - 76 * k), (488, 214 - 76 * k), (489, 214 - 58 * k), (486, 214 - 55 * k), (483, 214 - 58 * k)]), '2c3a5c'); s.solid(s.curve([(470, 104, 1), (452, 122, 1), (438, 112, .8)], 13), ramp('08080e', '1a1a24', '32323f'), 3); s.solid(s.ell(434, 110, 6, 5), SK26, 2); s.solid(s.ell(420, 108, 14, 11), W2, 4); s.solid(s.curve([(410, 110, 1), (398, 102, .7), (392, 94, .5)], 6), W2, 2); s.solid(s.ell(420, 97, 6, 3), ramp('8a6a30', 'd0a850', 'fff0b0'), 1)
    taeha(s, 74, 216, 158, pose='low'); hanryeong(s, 136, 214, 166, pose='pocket', wind=.2); s.motes(90, (60, 0, 520, 150), ('ffffff', 'fff4d0'), 1734, (1, 2), .5); return s
# ---------------------------------------------------------------- 27챕터
QK = ('d83c34', 'e8b040', '3c5c98', '6cb498', 'fbf6ea', 'e88c78', 'a8c4dc')
def _qr27(c): h = hexc(c); f = lambda k: '%02x%02x%02x' % tuple(int(v) for v in np.clip(h * k * 255, 0, 255)); return ramp(f(.52), f(.82), f(1.04), f(1.3))
def _quilt27(s, P, nx, ny, seed, tex=.35, a=1.0):
    """조각 이불: P(u, v) 가 화면의 점"""
    r = np.random.default_rng(seed); last = None
    for j in range(ny):
        for i in range(nx):
            c = QK[int(r.integers(7))]
            while c == last: c = QK[int(r.integers(7))]
            last = c; m = s.poly([P(i / nx, j / ny), P((i + .5) / nx, j / ny), P((i + 1) / nx, j / ny), P((i + 1) / nx, (j + 1) / ny), P((i + .5) / nx, (j + 1) / ny), P(i / nx, (j + 1) / ny)]); s.solid(m, _qr27(c), 3, tex=tex, texs=(5, 5), seed=seed + i + j * nx, rim=.12, line=.12); t = int(r.integers(4))
            if t == 0: [s.paint(m & s.ell(*P((i + a) / nx, (j + b) / ny), 1.5, 1.5), 'ffffff', .7) for a in (.25, .5, .75) for b in (.3, .7)]
            elif t == 1: s.paint(m & ((s.X + s.Y * .3).astype(int) % 6 < 1), 'ffffff', .4)
    for j in range(ny + 1): s.paint(s.line([P(i / (nx * 2), j / ny) for i in range(nx * 2 + 1)], 1), 'fff8e8', .75)
    for i in range(nx + 1): s.paint(s.line([P(i / nx, j / (ny * 2)) for j in range(ny * 2 + 1)], 1), 'fff8e8', .75)
def _fea27(s, x, y, L, a, rp=None, line=.35):
    dx, dy = np.cos(a), np.sin(a); f = lambda p, q: (x + (dx * p - dy * q) * L, y + (dy * p + dx * q) * L); s.solid(s.poly([f(0, 0), f(.22, .15), f(.55, .20), f(1, 0), f(.6, -.17), f(.2, -.13)]), rp if rp is not None else ramp('8c9cc4', 'd0dcf2', 'f8fbff', 'ffffff'), 2, line=line); s.paint(s.line([f(-.18, 0), f(.92, 0)], 1), 'a4b2d4', .9)
def _snow27(s, n, seed, a=.95): r = np.random.default_rng(seed); [s.paint(s.ell(x, y, q, q), 'ffffff', a) for x, y, q in zip(r.uniform(0, KW, n), r.uniform(0, KH, n), r.choice([.7, 1.1, 1.8], n, p=[.5, .35, .15]))]
def _town27(s, y, seed, h=(20, 70), c=('0c1430', '1a2650', '2c3c70'), win=.4, x0=-10, x1=590, gap=None):
    r = np.random.default_rng(seed); x = x0
    while x < x1:
        w, q = r.uniform(26, 54), r.uniform(*h)
        if not (gap and gap[0] < x + w / 2 < gap[1]):
            s.solid(s.rect(x, y - q, x + w, y + 60), ramp(*c), 3, rim=.1); s.paint(s.rect(x - 1, y - q - 2, x + w + 1, y - q + 1), 'c4d2f0'); [s.paint(s.rect(x + 5 + a * 8, y - q + 8 + b * 9, x + 9 + a * 8, y - q + 12 + b * 9), 'ffd890' if r.random() < win else '1c2850', 1, .5 if r.random() < win else 0) for a in range(int((w - 8) / 8)) for b in range(int(q / 9))]
        x += w + r.uniform(0, 5)
@key
def yr_quilt():
    """위에서 내려다본 바닥: 이불 한 채, 둘레의 손들, 가운데 놓인 가위와 귀퉁이의 고양이"""
    s = Key(1801, sun=(-.2, -.9), rimdir=(0, -1), rimcol='ffd8a0', rimk=.9); s.sky([(0, '4a3020'), (180, '6a4830')]); [s.solid(s.rect(-4, y, KW + 4, y + 22), ramp('2c1a10', '583a24', '7e583a', 'a47c54'), 3, tex=.7, texs=(40, 2), seed=1802 + y) for y in range(0, 180, 22)]
    P = lambda u, v: (112 + 352 * u + 7 * np.sin(v * 7) + 4 * np.sin(u * 19 + v * 5), 26 + 128 * v + 5 * np.sin(u * 9)); s.paint(s.poly([(106, 30), (474, 30), (478, 164), (104, 164)]), '1a0e08', .45); _quilt27(s, P, 11, 4, 1803)
    s.paint(s.line([P(4 / 11, .0), P(4 / 11, .5)], 2), '20140c', .9)
    # 가위
    MT = ramp('3a4250', '8a94a4', 'd4dce6', 'ffffff'); a = P(4 / 11, .56); s.solid(s.poly([(a[0] - 3, a[1] + 4), (a[0] - 10, a[1] - 40), (a[0] + 2, a[1])]), MT, 2); s.solid(s.poly([(a[0] + 3, a[1] + 4), (a[0] + 10, a[1] - 40), (a[0] - 2, a[1])]), MT, 2); [s.solid(s.ell(a[0] + d * 11, a[1] + 20, 10, 13) & ~s.ell(a[0] + d * 11, a[1] + 20, 5.6, 8.4), ramp('5a1410', 'b8302a', 'f07060'), 2) for d in (-1, 1)]; [s.solid(s.line([(a[0], a[1]), (a[0] + d * 8, a[1] + 11)], 5), ramp('5a1410', 'b8302a', 'f07060'), 1) for d in (-1, 1)]; s.paint(s.ell(a[0], a[1] + 1, 2, 2), 'fff0c0')
    # 둘레의 손과 소매
    H = [(146, 'top', '20283c', 'e6c6ac'), (206, 'top', 'e8b040', 'e0ac8c'), (268, 'top', 'f4f0e4', 'f4d4b8'), (330, 'top', '6a6a76', 'ecccb0'), (392, 'top', '8a7a6a', '6a4632'), (446, 'top', 'fbfbf6', '1c1c24'), (170, 'bot', '3c5c8c', 'f0ccb0'), (240, 'bot', '2c3f66', 'e6c6ac'), (318, 'bot', '1a1a24', 'f8e4d8'), (384, 'bot', '3a6480', 'f0d0b8'), (446, 'bot', '8a4a34', 'c89470')]
    for i, (x, w, c, k) in enumerate(H):
        d = 1 if w == 'top' else -1; y0, y1 = (-14, 34) if d > 0 else (194, 148); CR, KR = _qr27(c), _qr27(k)
        for e in (-1, 1): xx = x + e * 13; s.solid(s.curve([(xx + e * 5, y0, 1.1), (xx, (y0 + y1) / 2 - d * 2, 1)], 17), CR, 5, tex=.4, seed=1804 + i); s.solid(s.curve([(xx, (y0 + y1) / 2, 1), (xx - e, y1 - d * 5, .9)], 9), KR, 3); s.solid(s.ell(xx - e, y1, 6.6, 7), KR, 3); [s.solid(s.curve([(xx - e + f * 3.2, y1 + d * 2, 1), (xx - e + f * 4, y1 + d * 10, .8)], 3.4), KR, 1) for f in (-1, 0, 1)]
    # 고양이
    CT = ramp('0c0c12', '26262e', '484854', '74747e'); s.solid(s.ell(506, 128, 24, 15), CT, 7, tex=.6); s.solid(s.ell(482, 118, 11, 10), CT, 4); [s.solid(s.poly([(482 + d * 9, 114), (482 + d * 8, 103), (482 + d * 2, 109)]), CT, 1) for d in (-1, 1)]; s.solid(s.curve([(526, 136, 1), (546, 130, 1), (548, 112, .7)], 6), CT, 2); [s.paint(s.ell(482 + d * 4, 118, 1.8, 1.4), 'f4d860') for d in (-1, 1)]; s.halo(288, 70, 260, 'ffb060', .30); s.motes(50, (60, 0, 520, 170), ('ffe8c0', 'ffffff'), 1805, (1, 1), .4); return s
@key
def yr_zero():
    """0시: 역 입구를 가득 메우고 올라오는 하얀 것. 사람 키보다 큰 노란 두 눈"""
    s = Key(1811, sun=(.2, -.7), rimdir=(0, -1), rimcol='f0f4ff', rimk=1.1); r = np.random.default_rng(1812); s.sky([(0, '0c1434'), (120, '2c3c6c'), (180, '3c4c7c')]); [s.paint(s.rect(0, y, KW, y + 1), 'c8d0f0', .28) for y in (10, 34, 44, 68)]; [s.paint(s.rect(x, y0, x + 1, y0 + 24), 'c8d0f0', .28) for x in range(6, KW, 24) for y0 in (10, 44)]; _town27(s, 118, 1813, (40, 96), win=.32, gap=(180, 560)); s.solid(s.Y > 140, ramp('4c5c8c', '8494c0', 'c0ccea', 'eef3ff'), 5, tex=.6, texs=(40, 4), seed=1814)
    X = 372; WH = ramp('7084b4', 'b4c4e6', 'eaf0fc', 'ffffff')
    for z in range(4):
        n = 30 - z * 3
        for i in range(n): a = np.pi + (i + .5 + (z % 2) * .5) * np.pi / n; R = 1.0 - z * .11; x, y = X + 172 * R * np.cos(a), 158 + 142 * R * np.sin(a); _fea27(s, x - 10 * np.cos(a), y - 10 * np.sin(a), r.uniform(26, 40), a + r.uniform(-.16, .16), ramp('5c70a4', 'a4b4dc', 'dfe8fa', 'ffffff'), .3)
    m = (((s.X - X) / 138) ** 2 + ((s.Y - 158) / 112) ** 2 < 1); s.tones(m, .66 + .5 * (s.noise(9, 5, 3, seed=1815) - .5) - .22 * (s.Y - 60) / 120, WH)
    for d in (-1, 1):
        x, y = X + d * 58, 98; s.tones(s.ell(x, y, 50, 48), .72 + .25 * np.sin(np.arctan2(s.Y - y, s.X - x) * 26) * (np.hypot(s.X - x, s.Y - y) > 32) - .0, WH); s.solid(s.ell(x, y, 33, 33), ramp('8a5a10', 'e8a820', 'ffe060', 'fff8c0'), 14); s.paint(s.ell(x, y, 19, 19), '080a16'); s.paint(s.ell(x - 7, y - 8, 5.6, 5), 'ffffff'); s.paint(s.ell(x + 7, y + 8, 2.4, 2), 'ffffff', .7); s.halo(x, y, 96, 'ffd860', .34)
    s.solid(s.poly([(X - 13, 116), (X + 13, 116), (X + 5, 142), (X, 150), (X - 5, 142)]), ramp('14182c', '3a4262', '6c7698'), 5)
    # 역 입구
    s.solid(s.poly([(214, 150), (540, 150), (552, 184), (202, 184)]), ramp('0a0e20', '161e3c', '2a3660'), 4); s.solid(s.rect(198, 144, 552, 153), ramp('5c6c98', '98a8d0', 'dce6fa'), 3); s.solid(s.rect(148, 104, 206, 126), ramp('0c2c26', '1c5448', '3c8c78'), 3); s.solid(s.rect(174, 126, 179, 172), ramp('4a5478', '8490b4', 'c4cce4'), 2); s.paint(_ktxt('종각역', [(154, 106), (201, 106), (201, 124), (154, 124)]), 'ffffff', 1, .4)
    taeha(s, 84, 178, 104, pose='low'); s.solid(s.line([(106, 176), (122, 60)], 3), ramp('5e4630', '9a7a54', 'd0b080'), 1); s.solid(s.poly([(122, 60), (146, 64), (166, 58), (163, 84), (142, 90), (118, 85)]), _qr27('e84038'), 4); [_fea27(s, x, y, r.uniform(9, 17), r.uniform(0, 6.2)) for x, y in zip(r.uniform(0, 240, 20), r.uniform(4, 140, 20))]; _snow27(s, 70, 1816); return s
@key
def yr_roof():
    """종루의 지붕: 하얀 머리가 눈을 딛고 서서 빨강과 노랑을 든다. 옥상에서 옥상으로 같은 깃발이 이어진다"""
    s = Key(1821, sun=(.5, -.5), rimdir=(1, -.3), rimcol='dfe8ff', rimk=1.0); s.sky([(0, '0c1434'), (110, '2c3c6c'), (180, '4c5c8c')]); [s.paint(s.rect(0, y, KW, y + 1), 'c8d0f0', .26) for y in (10, 34, 44, 68)]; [s.paint(s.rect(x, y0, x + 1, y0 + 24), 'c8d0f0', .26) for x in range(6, KW, 24) for y0 in (10, 44)]; _town27(s, 128, 1822, (10, 44), ('141e44', '24325e', '3c4c80'), .3); _town27(s, 158, 1823, (18, 48), win=.42, gap=(200, 440))
    for x, y, h in ((62, 104, 14), (118, 96, 12), (170, 92, 10), (478, 92, 11), (528, 100, 14)): person(s, x, y + 6, h * 1.7, ramp('0c1024', '1c2444', '38446c')); s.solid(s.line([(x + 3, y), (x + 6, y - h * 1.6)], 1), ramp('6a543c', 'b0906c', 'e0c8a0'), 0); s.solid(s.poly([(x + 6, y - h * 1.6), (x + 6 + h, y - h * 1.5), (x + 6 + h, y - h), (x + 5, y - h * 1.05)]), _qr27('e84038'), 1); s.halo(x + 10, y - h, 20, 'ff6040', .25)
    TL = ramp('141a28', '2c3648', '4c586c', '78849c'); s.solid(s.poly([(120, 190), (212, 142), (424, 142), (520, 190)]), TL, 8); [s.paint(s.line([(222 + i * 12, 144), (140 + i * 22, 184)], 2), '1a2232') for i in range(18)]; s.solid(s.poly([(112, 190), (206, 138), (430, 138), (528, 190), (480, 172), (420, 160), (360, 167), (300, 158), (240, 168), (170, 172)]), ramp('8c9cc8', 'c4d2f0', 'f0f5ff', 'ffffff'), 7, tex=.4, texs=(20, 4), seed=1824); s.solid(s.rect(200, 130, 436, 142), ramp('9cacd4', 'd8e4fa', 'ffffff'), 4)
    for x, d, c in ((352, 5, '3c74d8'), (384, 9, 'fbfbff')): s.solid(s.line([(x, 138), (x + d, 64)], 3), ramp('5e4630', '9a7a54', 'd0b080'), 1); s.solid(s.poly([(x + d, 64), (x + d + 22, 69), (x + d + 42, 62), (x + d + 39, 88), (x + d + 20, 95), (x + d - 1, 89)]), _qr27(c), 4)
    hanryeong(s, 300, 140, 116, pose='pocket', wind=1.4); CO = ramp('07070c', '14141e', '2a2a38', '4a4a60'); s.solid(s.curve([(284, 58, 1), (262, 50, 1), (246, 30, .8)], 13), CO, 4); s.solid(s.ell(244, 26, 6, 6), ramp('c89c88', 'f0d8cc', 'fff4ee'), 2); s.solid(s.line([(236, 52), (252, -4)], 3), ramp('5e4630', '9a7a54', 'd0b080'), 1); s.solid(s.poly([(251, 2), (228, 8), (204, 0), (200, 30), (226, 38), (243, 32)]), _qr27('e84038'), 5); s.halo(224, 18, 60, 'ff7050', .22)
    _snow27(s, 150, 1825); return s
@key
def yr_street():
    """33번: 통나무가 종을 치는 순간. 둥글게 퍼지는 소리와 흩어지는 하얀 깃털"""
    s = Key(1831, sun=(0, -.4), rimdir=(-1, -.2), rimcol='fff0b8', rimk=1.2); r = np.random.default_rng(1832); s.sky([(0, '2c2c58'), (180, '6c5c80')]); cx, cy = 330, 84; d = np.hypot(s.X - cx, (s.Y - cy) * 1.05); s.add(np.clip(1 - d / 320, 0, 1) ** 1.4, 'ffc860', .75)
    [s.add(np.clip(1 - np.abs(d - q) / 5, 0, 1), 'fff0c0', .5 - i * .07) for i, q in enumerate((92, 126, 164, 206, 252, 302))]
    for x in (120, 500): s.solid(s.rect(x, -6, x + 26, 190), ramp('4a100c', '9c2c22', 'd85444', 'ff9c80'), 8); s.solid(s.rect(x - 4, 0, x + 30, 14), ramp('123c30', '2c7460', '64b498'), 3); [s.paint(s.rect(x - 2 + i * 8, 4, x + 2 + i * 8, 10), ('f0c040', 'fbf6ea', '3c74d8', 'e84038')[i]) for i in range(4)]
    s.solid(s.rect(-6, -8, KW + 6, 8), ramp('123c30', '2c7460', '64b498'), 5); [s.paint(s.rect(x, -4, x + 12, 5), ('d83c34', 'e8b040')[i % 2]) for i, x in enumerate(range(4, KW, 26))]
    BZ = ramp('2c2210', '6a5426', 'b0924c', 'f0d88c'); s.solid(s.poly([(266, 158), (270, 128), (278, 60), (292, 34), (330, 24), (368, 34), (382, 60), (390, 128), (394, 158)]), BZ, 26, tex=.5, texs=(10, 6), seed=1833); s.solid(s.rect(262, 150, 398, 162), BZ, 5); s.solid(s.rect(276, 56, 384, 63), BZ, 2); s.solid(s.rect(270, 122, 390, 128), BZ, 2); s.solid(s.curve([(312, 28, 1), (316, 8, 1), (344, 8, 1), (348, 28, 1)], 7), BZ, 3)
    [s.solid(s.ell(296 + i * 22, 74 + j * 14, 4, 3.6), BZ, 2) for i in range(4) for j in range(2)]; s.solid(s.ell(272, 106, 13, 15), ramp('6a5426', 'c8a85c', 'fff0b0'), 4); s.halo(258, 106, 90, 'fffbe0', .9)
    s.solid(s.poly([(-10, 92), (252, 94), (258, 106), (252, 118), (-10, 122)]), ramp('4a2e18', '8e6038', 'c8955c', 'f4cc98'), 10, tex=.8, texs=(40, 3), seed=1834); [s.solid(s.rect(x, 90, x + 9, 123), ramp('24242c', '54545f', '9a9aa8'), 2) for x in (70, 228)]; [s.paint(s.line([(74, 90), (60, -4)], 2), 'e0c890'), s.paint(s.line([(232, 90), (222, -4)], 2), 'e0c890')]
    hs = [(24, 'e8dcc8'), (64, '3c5c8c'), (102, '2c3f66'), (146, '8a4a34'), (184, '3a6480')]
    for i, (x, c) in enumerate(hs): h = 92 + (i * 7) % 12; person(s, x, 200, h, _qr27(c), hair=('c8c4c0', '6a4030', '2e7a50', '2a2226', '84847f')[i]); s.solid(s.curve([(x + 6, 200 - h * .62, 1), (x + 20, 136, 1), (x + 26, 112, .8)], 8), _qr27(c), 3); s.solid(s.ell(x + 27, 108, 4.6, 4.6), ramp('a87c60', 'e6c6ac', 'fff0e0'), 1)
    for i in range(46): a = r.uniform(0, 6.28); q = r.uniform(96, 300); _fea27(s, cx + q * np.cos(a), cy + q * .7 * np.sin(a), r.uniform(9, 22), a + r.uniform(-.4, .4), ramp('b0a088', 'f4e8d0', 'ffffff', 'ffffff'))
    s.motes(110, (150, 0, 570, 176), ('ffffff', 'fff0b0'), 1835, (1, 2), .8); return s
@key
def yr_seven():
    """지구를 한 바퀴 돌아 걸린 이불: 둥근 땅 위의 일곱 탑, 탑마다 한 장씩, 천에서 천으로 건너가는 하얀 실"""
    s = Key(1841, sun=(0, -.9), rimdir=(0, -1), rimcol='fffbe8', rimk=1.0); s.sky([(0, 'f8e8c4'), (180, 'ffcf90')]); [s.paint(s.rect(0, y, KW, y + 1), 'e08868', .5) for y in (6, 30, 40, 64, 74, 98, 108, 132)]; [s.paint(s.rect(x, y0, x + 1, y0 + 24), 'e08868', .5) for x in range(6, KW, 24) for y0 in (6, 40, 74, 108)]; s.halo(288, 200, 330, 'fff8dc', .5)
    cx, cy, R = 288, 420, 300; m = np.hypot(s.X - cx, s.Y - cy) < R; s.tones(m, .62 + .5 * (s.noise(26, 10, 3, seed=1842) - .5), ramp('2c5c84', '4c8cb0', '8cc4d4', 'd8f0ec')); s.tones(m & (s.noise(46, 16, 3, seed=1843) > .54), .6 + .4 * (s.noise(9, 5, 2, seed=1844) - .5), ramp('6a8a5c', '9cb87c', 'd4dca8', 'f8f8e8')); s.paint(np.abs(np.hypot(s.X - cx, s.Y - cy) - R) < 1.6, 'ffffff', .9)
    TC = ('3cb8a8', 'e8ecf8', '4a9ce8', 'b8c8e4', 'e8d4a4', 'e4e8e0', 'f0b828'); pts = []
    for i in range(7):
        a = -np.pi / 2 + (i - 3) * .214; u = np.array([np.cos(a), np.sin(a)]); v = np.array([-u[1], u[0]]); P = lambda q, h: tuple(np.array([cx, cy]) + u * (R + h) + v * q); L = 112 - abs(i - 3) * 3; s.solid(s.poly([P(-9, -4), P(-6.4, L), P(6.4, L), P(9, -4)]), _qr27(TC[i]), 5); [s.paint(s.line([P(-8, h), P(8, h)], 1), 'ffffff', .4) for h in range(8, int(L), 9)]
        Q = lambda x, y, P=P: P(8 + 40 * x, 80 - 27 * y - 3.4 * np.sin(x * 6)); _quilt27(s, Q, 5, 3, 1845 + i * 4, .2); s.solid(s.line([P(8, 84), P(8, 40)], 2), ramp('5e4630', '9a7a54', 'd0b080'), 1); pts.append((Q(0, 0), Q(1, 0)))
    for i in range(6): a, b = pts[i][1], pts[i + 1][0]; s.paint(s.line([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 5), b], 2), 'ffffff', 1, .7)
    s.paint(s.line([(-4, 60), pts[0][0]], 2), 'ffffff', 1, .7); s.paint(s.line([pts[6][1], (KW + 4, 70)], 2), 'ffffff', 1, .7); s.motes(90, (0, 0, KW, 150), ('ffffff', 'fff4d0'), 1849, (1, 2), .5); return s

# ---------------------------------------------------------------- 28챕터: 어긋난 잉크
CY8, MG8, YL8, KK8 = '38b8e0', 'e84c94', 'ffd83c', '20203a'
def _dots28(s, m, c, step=8, k=1.0, top=0, bot=120, up=True, a=.7):
    row = np.floor(s.Y / step); dx = (s.X + (row % 2) * step / 2) % step - step / 2; dy = s.Y % step - step / 2; t = np.clip((s.Y - top) / max(bot - top, 1), 0, 1); t = 1 - t if up else t; s.paint(m & (np.hypot(dx, dy) < step * .62 * t * k), c, a)
def _boat28(s, x, y, k, d, hull, seed=1, lamp=True):
    P = lambda pts: s.poly([(x + a * k * d, y + b * k) for a, b in pts]); WD = ramp('5a5248', 'c8c0b0', 'f4f0e4', 'ffffff')
    s.solid(P([(-44, -16), (26, -17), (54, -32), (42, 4), (-38, 4)]), _qr27(hull), 6, tex=.3, seed=seed); s.solid(P([(-44, -16), (26, -17), (54, -32), (51, -25), (26, -12), (-43, -11)]), WD, 1); s.solid(P([(-35, -40), (-8, -40), (-8, -16), (-35, -16)]), WD, 4); s.solid(P([(-38, -44), (-5, -44), (-5, -39), (-38, -39)]), ramp('3a4a54', '6c8490', 'a8c0c8'), 1); s.paint(P([(-31, -35), (-13, -35), (-13, -26), (-31, -26)]), 'ffe098', 1, .6); s.paint(s.line([(x - 20 * k * d, y - 44 * k), (x - 20 * k * d, y - 66 * k)], 2), '4a3c38'); s.paint(s.line([(x + 18 * k * d, y - 16 * k), (x + 18 * k * d, y - 56 * k)], 2), '4a3c38'); s.paint(s.line([(x - 20 * k * d, y - 64 * k), (x + 18 * k * d, y - 55 * k), (x + 52 * k * d, y - 31 * k)], 1), '4a3c38')
    if lamp:
        for i in range(5): a, b = x + (-14 + i * 7) * k * d, y - (60 - i * 1.6) * k; s.paint(s.ell(a, b, 2.2 * k + .6, 2.2 * k + .6), 'fff0b8', 1, .9); s.halo(a, b, 16 * k + 6, 'ffc870', .3)
def _pot28(s, x, y, k=1.0): BK = ramp('0c0c10', '2a2a32', '50505c', '8c8c9a'); s.halo(x, y + 14 * k, 60 * k, 'ff9040', .6); s.solid(s.ell(x, y, 30 * k, 19 * k), BK, 9); s.solid(s.ell(x, y - 13 * k, 30 * k, 7 * k), BK, 2); s.paint(s.ell(x, y - 13 * k, 25 * k, 4.8 * k), 'e8a850'); [s.paint(s.ell(x + a * k, y - (13 - b) * k, 4.4 * k, 1.8 * k), c) for a, b, c in ((-12, 1, 'ffffff'), (2, -1, 'fff0c8'), (13, 1, 'ffffff'), (-3, 2, '7cb85c'))]; [s.paint(s.ell(x + 6 * np.sin(i * 1.5), y - (26 + i * 11) * k, (6 + i * 2.6) * k, (5 + i) * k), 'fff4e8', .34 - i * .05) for i in range(6)]; [s.paint(s.poly([(x + a * k - 5 * k, y + 22 * k), (x + a * k + 5 * k, y + 22 * k), (x + a * k, y + (12 - abs(a) * .2) * k)]), 'ffb040', 1, .7) for a in (-12, 0, 12)]
def _yuan28(s, x, y, h):
    """차유안의 뒷모습: 잿빛 양갈래, 붉은 리본의 창"""
    k = h / 100; s.solid(s.line([(x + 23 * k, y - 4), (x + 27 * k, y - 122 * k)], 3), ramp('5a4430', '9c7c58', 'd4b48c'), 1); s.solid(s.poly([(x + 23 * k, y - 120 * k), (x + 31 * k, y - 120 * k), (x + 27.6 * k, y - 142 * k)]), ramp('6c7480', 'c4ccd8', 'ffffff'), 1); s.solid(s.curve([(x + 27 * k, y - 116 * k, 1), (x + 38 * k, y - 108 * k, 1), (x + 34 * k, y - 96 * k, .5)], 5 * k), ramp('7c1410', 'd8342c', 'ff7c6c'), 1)
    person(s, x, y, h, _qr27('3a6480'), hair='84847f', flip=True); [s.solid(s.curve([(x + d * 11 * k, y - 92 * k, 1), (x + d * 18 * k, y - 78 * k, 1.1), (x + d * 15 * k, y - 58 * k, .5)], 9 * k), ramp('4c4c54', '84847f', 'b8b8b8', 'dcdcdc'), 2, tex=.4) for d in (-1, 1)]
@key
def sv_bridge():
    """배다리의 저녁: 17척의 등불이 강 끝까지 이어지고, 널빤지 위로 솥의 김과 어깨들"""
    s = Key(1901, sun=(0, -.5), rimdir=(0, -1), rimcol='ffd8a8', rimk=1.2); r = rnd(1902); s.sky([(0, '4c3080'), (46, 'c04c94'), (84, 'fca080'), (180, 'ffd070')]); _dots28(s, s.Y < 84, KK8, 9, .7, 0, 60, True, .35); _dots28(s, s.Y < 90, YL8, 9, .7, 30, 90, False, .5); [s.paint(s.rect(0, y, KW, y + 1), 'ffe0c0', .3) for y in (8, 34, 44, 70)]; [s.paint(s.rect(x, y0, x + 1, y0 + 26), 'ffe0c0', .3) for x in range(6, KW, 26) for y0 in (8, 44)]
    for q, c, a in ((-9, CY8, .6), (9, MG8, .6)): s.paint(s.poly([(268 + q, 92), (274 + q, 16), (302 + q, 16), (308 + q, 92)]), c, a)
    s.solid(s.poly([(268, 92), (274, 16), (302, 16), (308, 92)]), ramp('c8c0e0', 'f4f0ff', 'ffffff', 'ffffff'), 6); [s.paint(s.rect(270, y, 306, y + 1), 'c0b8e0', .7) for y in range(22, 92, 8)]; s.solid(s.poly([(176, 12), (210, 2), (376, 0), (402, 10), (300, 22)]), ramp('b8b4dc', 'fbfaff', 'ffffff', 'ffffff'), 5); s.halo(288, 24, 170, 'fff0f8', .4); _town27(s, 92, 1903, (8, 30), ('2c1c50', '5c3c7c', '8c5c94'), .5, gap=(250, 326))
    s.tones(s.Y > 90, .55 + .6 * (s.noise(40, 4, 3, seed=1904) - .5), ramp('3c2c70', '8c4c8c', 'e88890', 'ffd8a0')); [s.paint(s.rect(288 - 14 - i * 2 + q, 94 + i * 5, 288 + 14 + i * 2 + q, 96 + i * 5), c, a) for i in range(7) for q, c, a in ((-10, CY8, .5), (10, MG8, .5), (0, 'fffaf0', .8))]
    HL = ('2f6a9a', 'c84a3c', '3c7a68', '8a4a6a', 'e0a040'); [_boat28(s, x, y, k, d, HL[i % 5], 1905 + i) for i, (x, y, k, d) in enumerate(((196, 100, .36, 1), (384, 100, .36, -1), (150, 106, .46, 1), (430, 106, .46, -1), (96, 114, .62, 1), (488, 114, .62, -1), (30, 126, .84, 1), (556, 126, .84, -1)))]
    s.solid(s.poly([(214, 108), (362, 108), (640, 184), (-64, 184)]), ramp('4a2c20', '9a6844', 'd09c68', 'f8d098'), 8, tex=.8, texs=(40, 3), seed=1914); [s.paint(s.line([(214 - i * 40, 108 + i * 11), (362 + i * 40, 108 + i * 11)], 1), '5a3828', .8) for i in range(1, 7)]
    [(s.paint(s.line([(a, b), ((a + c) / 2, (b + e) / 2 + 9), (c, e)], 1), '3a2440')) for a, b, c, e in ((-4, 40, 110, 62), (110, 62, 214, 84), (580, 40, 466, 62), (466, 62, 362, 84))]; [(s.solid(s.ell(x, y, q, q * 1.2), _qr27(c), 2), s.paint(s.ell(x, y, q * .6, q * .8), 'fff4c8', 1, .9), s.halo(x, y, q * 7, c, .4)) for x, y, q, c in ((26, 54, 9, 'ffb860'), (66, 64, 8, 'ff8ab0'), (110, 70, 7, 'ffe080'), (150, 82, 5.4, 'ffb860'), (184, 88, 4.6, '80d8f0'), (550, 54, 9, 'ff8ab0'), (510, 64, 8, 'ffe080'), (466, 70, 7, 'ffb860'), (426, 82, 5.4, '80d8f0'), (392, 88, 4.6, 'ff8ab0'))]
    [person(s, x, 172, h, _qr27(c), hair=q, flip=f) for x, h, c, q, f in ((44, 92, '8a7a5c', 'c8c4c0', False), (84, 86, '3a4256', '20202a', False), (124, 78, '3a6480', '84847f', False), (452, 78, '4a4038', '1c1a20', True), (494, 88, '2c2c36', '20202a', True), (534, 92, '2c3f66', '7a4a30', True))]; _pot28(s, 180, 148, .82); _pot28(s, 396, 148, .82); taeha(s, 256, 196, 120, pose='low'); hanryeong(s, 322, 196, 126, pose='pocket', wind=.3); s.motes(110, (0, 0, KW, 170), ('ffe8b0', 'ffffff'), 1915, (1, 2), .5); return s
@key
def sv_door():
    """72층의 끝: 하얀 문 앞을 막은 네 겹의 사람. 파랑·빨강·노랑·검정이 어긋난 자리마다 얼굴이 하나씩"""
    s = Key(1921, sun=(0, -.8), rimdir=(0, -1), rimcol='ffffff', rimk=1.0); r = rnd(1922); s.sky([(0, '2c2660'), (180, '5c4c94')]); _dots28(s, s.X < 288, CY8, 11, .95, 0, 180, True, .55); _dots28(s, s.X >= 288, MG8, 11, .95, 0, 180, True, .55); W8 = ramp('b8a8c8', 'f0ecf8', 'ffffff', 'ffffff')
    for i in range(6): y = 122 + i * 10; w = 170 + i * 34; [s.paint(s.rect(288 + d * w - 5, y, 288 + d * w + 5, y + 10), c) for d, c in ((-1, CY8), (1, MG8))]; s.solid(s.rect(288 - w, y, 288 + w, y + 11), W8, 3)
    s.paint(s.rect(188, 0, 200, 122), CY8, .8); s.paint(s.rect(376, 0, 388, 122), MG8, .8); s.solid(s.rect(194, -8, 382, 124), ramp('d8ccb8', 'fbf6ea', 'ffffff', 'ffffff'), 6, tex=.4, texs=(20, 12), seed=1923); s.paint(s.line([(288, 0), (288, 124)], 2), 'c8b898'); [s.paint(s.rect(a, b, a + w, b + 1.4), 'c0b4b0', .8) for a, b, w in zip(r.uniform(200, 350, 40), r.uniform(4, 118, 40), r.uniform(8, 24, 40))]; s.halo(288, 50, 200, 'fff8e8', .3)
    def bd(dx, dy, k):
        P = lambda pts: s.poly([(288 + dx + a * k, 132 + dy + b * k) for a, b in pts]); return P([(-34, 6), (-40, -50), (-66, -20), (-92, -8), (-98, -18), (-72, -42), (-46, -76), (-20, -84), (20, -84), (46, -76), (74, -46), (104, -60), (110, -50), (80, -24), (62, -18), (40, -50), (34, 6)]) | s.ell(288 + dx, 132 + dy - 100 * k, 20 * k, 22 * k)
    M = [(bd(-13, 1, 1.0), CY8), (bd(12, 4, .98), MG8), (bd(2, -6, .97), YL8)]; tot = M[0][0] | M[1][0] | M[2][0]
    acc = np.ones(s.X.shape + (3,)); [acc.__imul__(np.where(m[..., None], hexc(c) * .92 + .08, 1.0)) for m, c in M]
    for a, col in ((M[0][0] & ~M[1][0] & ~M[2][0], CY8), (M[1][0] & ~M[0][0] & ~M[2][0], MG8), (M[2][0] & ~M[0][0] & ~M[1][0], YL8), (M[0][0] & M[1][0] & ~M[2][0], '34408c'), (M[0][0] & M[2][0] & ~M[1][0], '3ca04c'), (M[1][0] & M[2][0] & ~M[0][0], 'ec4c30'), (M[0][0] & M[1][0] & M[2][0], '24203c')): s.paint(a, col, .96)
    F = [(288, 30, 13)] + [(288 + a, b, 7.4) for a, b in ((-34, 62), (-17, 58), (0, 60), (17, 58), (34, 62), (-28, 78), (-10, 75), (9, 76), (27, 78), (-26, 94), (-9, 91), (9, 92), (26, 94), (-24, 110), (-8, 108), (8, 108), (24, 110))] + [(288 + a, b, 5.8) for a, b in ((-54, 84), (-66, 98), (-80, 112), (-90, 118), (56, 80), (70, 92), (84, 84), (98, 78), (60, 104))]
    for i, (x, y, q) in enumerate(F): s.paint(s.ell(x - 2.4, y, q * .86, q), CY8); s.paint(s.ell(x + 2.4, y, q * .86, q), MG8); s.paint(s.ell(x, y, q * .84, q), ('fffaf0', 'fff0d0', 'f4ecf8')[i % 3], 1, .15); [s.paint(s.ell(x + d * q * .34, y - q * .12, q * .13 + .4, q * .17 + .4), KK8) for d in (-1, 1)]; s.paint(s.ell(x, y + q * .48, q * (.16 + .1 * (i % 3)), q * (.12 + .10 * (i % 4))), KK8)
    FL = lambda u, v: (306 + 62 * u, 8 + 34 * v + 4 * np.sin(u * 5)); s.paint(s.poly([FL(0, 0), FL(.5, 0), FL(1, 0), FL(1, 1), FL(.5, 1), FL(0, 1)]), '2c3c8c'); [s.paint(s.ell(*FL(a, b), 2.4, 2.4), 'ffe070', 1, .3) for a in (.14, .38, .62, .86) for b in (.24, .72)]
    person(s, 106, 196, 104, _qr27('2c3f66'), hair='7a4a30'); _yuan28(s, 474, 196, 104); taeha(s, 172, 204, 134, pose='low'); hanryeong(s, 408, 204, 140, pose='hand', wind=.3, flip=True); s.motes(80, (0, 0, KW, 170), (CY8, MG8, YL8, 'ffffff'), 1924, (1, 2), .7); return s
@key
def sv_open():
    """일곱 문이 한꺼번에 들린다: 문마다 어깨를 대고 민 사람들, 틈에서 나온 일곱 색이 가운데서 하얘진다"""
    s = Key(1931, sun=(0, .5), rimdir=(0, 1), rimcol='fffbe8', rimk=1.3); r = rnd(1932); s.sky([(0, '1c1648'), (110, '34286c'), (180, '6c4c94')]); _dots28(s, s.Y > -1, MG8, 11, .8, 40, 180, False, .4); _dots28(s, s.Y < 70, CY8, 11, .6, 0, 70, True, .3); TC = ('3cc8b4', 'f4f8ff', '4a9cf0', 'b8c8ec', 'f8cc40', 'f0e8d4', 'ff9c3c'); C = []
    for i in range(7): x = 42 + i * 82; y = 78 - 26 * np.sin(np.pi * (i + .5) / 7); C.append((x, y)); s.paint(s.poly([(x - 22, y), (x + 22, y), (288 + 46, 176), (288 - 46, 176)]), TC[i], .55, .25)
    s.halo(288, 176, 210, 'ffffff', 1.1); s.halo(288, 176, 90, 'fffbe8', 1.0)
    for i, (x, y) in enumerate(C):
        c = TC[i]; [s.paint(s.rect(x - 26 + q, y - 62, x + 26 + q, y), k, .8) for q, k in ((-5, CY8), (5, MG8))]; s.solid(s.rect(x - 27, y - 64, x + 27, y + 2), _qr27(c), 4); s.paint(s.rect(x - 21, y - 58, x + 21, y + 2), 'fffaf0', 1, .3); s.paint(s.poly([(x - 21, y - 18), (x + 21, y - 26), (x + 21, y + 2), (x - 21, y + 2)]), c, 1, .5); s.halo(x, y - 8, 44, c, .55)
        for j, d in enumerate((-10, 2, 13)): h = 25 + (j * 5 + i) % 5; s.paint(s.ell(x + d, y - h + 5, 4, 4.4), '241c30'); s.paint(s.poly([(x + d - 5, y - h + 10), (x + d + 5, y - h + 10), (x + d + 4, y + 2), (x + d - 4, y + 2)]), ('24284c', '3c2440', '1c3444')[(i + j) % 3]); s.paint(s.line([(x + d + 2, y - h + 13), (x + d + 6, y - h - 2)], 2), 'e8c0a4')
    person(s, 196, 204, 100, _qr27('2c3f66'), hair='7a4a30'); _yuan28(s, 384, 204, 100); taeha(s, 250, 208, 122, pose='low'); hanryeong(s, 328, 208, 128, pose='pocket', wind=.4, flip=True); s.motes(140, (0, 10, KW, 170), ('ffffff', 'fff0b8', CY8, 'ffb0d0'), 1933, (1, 2), .8); return s
@key
def sv_two():
    """문 안쪽: 하얀 종이 길이 둘로 갈라지지 않고 하나로 간다. 왼쪽 골목의 부엌 불, 오른쪽 돌집의 부엌 불, 굴뚝 둘"""
    s = Key(1941, sun=(0, -.6), rimdir=(0, -1), rimcol='fff4dc', rimk=.9); r = rnd(1942); s.sky([(0, '8c88c0'), (70, 'd8b4cc'), (104, 'f8e4dc'), (180, 'ffffff')]); _dots28(s, (s.X < 288) & (s.Y < 100), CY8, 10, .85, 0, 104, True, .5); _dots28(s, (s.X >= 288) & (s.Y < 100), MG8, 10, .85, 0, 104, True, .5); [s.paint(s.rect(0, y, KW, y + 1), 'ffffff', .4) for y in (10, 36, 46, 72)]; [s.paint(s.rect(x, y0, x + 1, y0 + 26), 'ffffff', .4) for x in range(6, KW, 26) for y0 in (10, 46)]
    s.solid(s.Y > 104, ramp('c8c4d8', 'f0ecf0', 'ffffff', 'ffffff'), 5, tex=.5, texs=(50, 4), seed=1943); s.halo(288, 104, 110, 'ffffff', .35); s.paint(s.poly([(280, 104), (296, 104), (430, 184), (146, 184)]), 'ffffff', 1, .1); [s.paint(s.line([(280 - i * 14.6, 104 + i * 9), (296 + i * 14.6, 104 + i * 9)], 1), 'c8c0cc', .9) for i in range(1, 9)]; [s.paint(s.line([(288 + d * 8, 104), (288 + d * 142, 184)], 2), 'a8a0b8', .9) for d in (-1, 1)]
    BR, RF = ramp('5c3428', 'a8705c', 'd8a488', 'f8d0b0'), ramp('3a2420', '6c443c', '9c6c5c'); ST, SL = ramp('3c5460', '7c98a4', 'b4ccd4', 'e8f4f4'), ramp('1c2c38', '3c5464', '6c8898')
    for x, y, w, h in ((206, 114, 48, 34), (138, 126, 76, 56), (44, 148, 120, 90)):
        s.solid(s.rect(x - w / 2, y - h, x + w / 2, y), BR, 5, tex=.5, texs=(8, 3), seed=int(1944 + x)); s.solid(s.poly([(x - w * .6, y - h + 4), (x - w * .08, y - h - w * .3), (x + w * .6, y - h + 4)]), RF, 3, tex=.6, texs=(5, 3), seed=int(1950 + x)); s.paint(s.rect(x - w * .26, y - h * .68, x + w * .22, y - h * .26), 'ffd878', 1, .8); s.paint(s.line([(x - w * .02, y - h * .68), (x - w * .02, y - h * .26)], 2), '6c443c'); s.halo(x, y - h * .45, w * .9, 'ffc860', .5); s.solid(s.ell(x + w * .34, y - 3, w * .10, w * .10), ramp('5a2c1c', 'a85c3c', 'e0987c'), 2); [s.paint(s.ell(x + w * .12 + 4 * np.sin(i), y - h - w * (.22 + i * .11), w * (.05 + i * .016), w * .05), 'ffffff', .5 - i * .08) for i in range(5)]
    for x, y, w, h in ((370, 114, 48, 32), (438, 126, 76, 52), (534, 148, 120, 84)):
        s.solid(s.rect(x - w / 2, y - h, x + w / 2, y), ST, 5, tex=.9, texs=(7, 4), seed=int(1960 + x)); s.solid(s.rect(x + w * .24, y - h - w * .40, x + w * .40, y - h), ST, 2, tex=.8, texs=(4, 3), seed=5); s.solid(s.poly([(x - w * .58, y - h + 4), (x - w * .36, y - h - w * .24), (x + w * .36, y - h - w * .24), (x + w * .58, y - h + 4)]), SL, 3, tex=.6, texs=(6, 3), seed=int(1970 + x)); s.paint(s.rect(x - w * .28, y - h * .74, x + w * .20, y - h * .28), 'ffc070', 1, .8); s.paint(s.rect(x - w * .05, y - h * .74, x - w * .01, y - h * .28), '2c4454'); s.paint(s.rect(x - w * .28, y - h * .52, x + w * .20, y - h * .49), '2c4454'); s.halo(x, y - h * .5, w * .9, 'ffa860', .5); [s.paint(s.ell(x + w * .32 + 4 * np.sin(i + 1), y - h - w * (.48 + i * .10), w * (.05 + i * .016), w * .05), 'ffffff', .5 - i * .08) for i in range(5)]
    person(s, 206, 178, 82, _qr27('2c3f66'), hair='7a4a30'); _yuan28(s, 368, 178, 82); taeha(s, 254, 196, 112, pose='low'); hanryeong(s, 322, 196, 118, pose='pocket', wind=.2, flip=True); s.motes(90, (0, 0, KW, 150), ('ffffff', 'fff4d0'), 1980, (1, 2), .6); return s

# ================================================================ 29챕터: 늘 오후 4시인 골목
BK9, PL9, ST9, GR9 = ramp('5c2418', 'a84c34', 'd8785c', 'ffb490'), ramp('b8a888', 'e8dcc4', 'fdf8ec', 'ffffff'), ramp('5c584c', '9c9684', 'c8c0a8', 'f0e8d0'), ramp('3c5c28', '6c9440', 'a4c468', 'd8e89c')
def _grid29(s, y1, c='e88868', a=.5): [s.paint(s.rect(0, y, KW, y + 1), c, a) for y in (8, 32, 42, 66, 76, 100) if y < y1]; [s.paint(s.rect(x, y0, x + 1, min(y0 + 24, y1)), c, a) for x in range(4, KW, 25) for y0 in (8, 42, 76) if y0 < y1]
def _brick29(s, q, seed=1, on=False):
    """원근이 있는 벽돌집 벽: q = 왼위, 오른위, 오른아래, 왼아래"""
    m = s.poly(q); s.solid(m, BK9, 6, tex=.5, texs=(9, 3), seed=seed); (x0, a0), (x1, a1), (_, b1), (_, b0) = q; t = np.clip((s.X - x0) / (x1 - x0), 0, 1); v = (s.Y - (a0 + (a1 - a0) * t)) / np.maximum((b0 + (b1 - b0) * t) - (a0 + (a1 - a0) * t), 1); n = 16; row = np.floor(v * n); u = (t ** 1.0) * 14 + (row % 2) * .5; s.paint(m & (((v * n) % 1) < .12), '6c2c1c', .55); s.paint(m & (((u) % 1) < .06) & (((v * n) % 1) >= .12), '6c2c1c', .45); return lambda u, w: (x0 + (x1 - x0) * u, (a0 + (a1 - a0) * u) + ((b0 + (b1 - b0) * u) - (a0 + (a1 - a0) * u)) * w)
def _win29(s, f, u0, v0, u1, v1, on=True, c='ffd878'):
    q = [f(u0, v0), f(u1, v0), f(u1, v1), f(u0, v1)]; s.solid(s.poly([(f(u0 - .012, v0 - .02)), f(u1 + .012, v0 - .02), f(u1 + .012, v1 + .02), f(u0 - .012, v1 + .02)]), ramp('4c2c20', '8c5c44', 'c89c80'), 2); s.paint(s.poly(q), c if on else '9cbcc4', 1, .8 if on else 0); s.paint(s.line([f((u0 + u1) / 2, v0), f((u0 + u1) / 2, v1)], 2), '6c4434'); s.paint(s.line([f(u0, (v0 + v1) / 2), f(u1, (v0 + v1) / 2)], 1), '6c4434'); on and s.halo(*f((u0 + u1) / 2, (v0 + v1) / 2), 60, 'ffc860', .28)
def _cot29(s, x, y, k, on=True):
    P = lambda *p: s.poly([(x + a * k, y + b * k) for a, b in p]); s.solid(P((-60, 0), (-60, -46), (60, -46), (60, 0)), PL9, 6, tex=.6, texs=(12, 8), seed=int(x)); s.solid(P((-68, -44), (-50, -80), (50, -80), (68, -44)), ramp('4c4428', '8c8048', 'b8b068', 'e0dc98'), 5, tex=1.0, texs=(7, 3), seed=int(x) + 1); s.solid(P((26, -100), (40, -100), (40, -74), (26, -74)), ramp('5c2c20', 'a85c44', 'd88c6c'), 3); s.solid(P((-10, 0), (-10, -34), (10, -34), (10, 0)), ramp('1c3c54', '3c7498', '78acc8'), 2); s.paint(P((-10, -18), (10, -18), (10, -16), (-10, -16)), '1c3c54')
    for a in (-38, 36): s.solid(P((a - 13, -36), (a + 13, -36), (a + 13, -13), (a - 13, -13)), ramp('6c5434', 'b89c6c', 'e8d0a0'), 1); s.paint(P((a - 11, -34), (a + 11, -34), (a + 11, -15), (a - 11, -15)), 'ffdc80' if on else 'a8c4c8', 1, .7 if on else 0); s.paint(P((a - 1, -34), (a + 1, -34), (a + 1, -15), (a - 1, -15)), '8c744c'); on and s.halo(x + a * k, y - 24 * k, 50 * k, 'ffc860', .3)
def _wall29(s, q, seed=1):
    m = s.poly(q); s.solid(m, ST9, 4, tex=1.6, texs=(9, 5), seed=seed); r = np.random.default_rng(seed); xs = [p[0] for p in q]; ys = [p[1] for p in q]
    for _ in range(int((max(xs) - min(xs)) * (max(ys) - min(ys)) / 90)): x, y = r.uniform(min(xs), max(xs)), r.uniform(min(ys), max(ys)); e = s.ell(x, y, r.uniform(5, 9), r.uniform(3, 4.6)) & m; s.solid(e, ST9, 3, rim=.15, line=.5)
def _tags29(s, n, box, seed, k=(10, 20), dark=.35):
    r = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y, w, a = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(*k), r.uniform(-.7, .7); c, z = np.cos(a), np.sin(a); h = w * .58; q = [(x + (u * c - v * z), y + (u * z + v * c)) for u, v in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]; d = r.random() < dark; s.solid(s.poly(q), ramp('1c1a24', '34323e', '54525e') if d else ramp('c8bcb0', 'fffdf6', 'ffffff'), 1, line=.3); s.paint(s.line([(x + (-w * .3) * c, y + (-w * .3) * z), (x + (w * .3) * c, y + (w * .3) * z)], 2), 'fffdf6' if d else 'dccfc4', .95); d or s.paint(s.ell(x + h * .34 * z, y - h * .34 * c, 1.4, 1.4), 'c8504c')
def _folk29(s, spots, seed=1, flip=False):
    C9 = ('d8a04c', '6c9cac', 'c86c5c', '7c9c6c', 'e8dcc4', '8c6c9c'); H9 = ('5a4438', 'c8c0b8', '2c2a30', 'a4603c', 'e0d0a0', '4c3428'); [person(s, x, y, h, _qr27(C9[(i + seed) % 6]), hair=H9[(i * 5 + seed) % 6], flip=flip) for i, (x, y, h) in enumerate(spots)]
@key
def fou_alley():
    """오후 4시의 골목: 왼쪽 벽은 붉은 벽돌, 오른쪽 담은 돌. 원고지 하늘에 걸린 해, 두 부엌의 창이 마주 본다"""
    s = Key(2001, sun=(.45, -.6), rimdir=(1, -.4), rimcol='fff0c0', rimk=1.0); r = rnd(2002); s.sky([(0, 'ffe8c0'), (70, 'fff6e0'), (120, 'ffe0a8'), (180, 'ffe0a8')]); s.clouds('ffd8b0', 'fffaf0', 0, 80, cut=.56, seed=2003, a=.6); _grid29(s, 104); s.halo(352, 44, 150, 'ffd878', .5); s.paint(s.ell(352, 44, 16, 16), 'ffcc58', 1, .9); s.paint(s.ell(348, 40, 9, 9), 'fff0b0', 1, .6)
    s.paint(s.rect(300, 96, KW, 124), '58a8ac'); s.paint(s.rect(300, 96, KW, 124) & (s.noise(14, 1.6, 2, seed=2004) > .6), 'dcf4ec', .9); s.solid(s.poly([(330, 112), (420, 98), (KW, 92), (KW, 150), (300, 150)]), GR9, 6, tex=.8, seed=2005); s.solid(s.Y > 122, ramp('b88c58', 'e4c48c', 'f8e4b8', 'fff8e0'), 5, tex=.5, texs=(40, 4), seed=2006); s.paint(s.poly([(268, 118), (312, 118), (440, 184), (110, 184)]), 'fff0cc', .8)
    f3 = _brick29(s, [(196, 62), (262, 86), (262, 122), (196, 130)], 2007); _win29(s, f3, .25, .25, .6, .55); f2 = _brick29(s, [(104, 30), (200, 64), (200, 131), (104, 146)], 2008); _win29(s, f2, .14, .2, .42, .46); _win29(s, f2, .58, .2, .84, .46, False); f1 = _brick29(s, [(-10, -30), (110, 26), (110, 147), (-10, 176)], 2009); _win29(s, f1, .20, .34, .72, .60); s.solid(s.poly([f1(.30, .70), f1(.62, .69), f1(.62, 1), f1(.30, 1)]), ramp('1c3c30', '3c7058', '74a88c'), 3)
    [s.solid(s.poly([(x0, y0), (x1, y1), (x1, y1 - 4), (x0, y0 - 5)]), ramp('8c7c64', 'd8c4a0', 'fff0d0'), 1) for x0, y0, x1, y1 in ((-10, -28, 112, 28), (102, 32, 202, 66), (194, 64, 264, 88))]; _cot29(s, 470, 128, 1.05); _wall29(s, [(330, 118), (408, 124), (412, 140), (326, 128)], 2010); _wall29(s, [(520, 132), (KW + 4, 134), (KW + 4, 170), (540, 158)], 2011)
    s.solid(s.line([(282, 124), (282, 10)], 4), ramp('5c5450', '8c847c', 'c8c0b4'), 1); [s.paint(s.line([(270, y), (294, y)], 2), '6c645c') for y in (18, 27)]; [s.paint(s.curve([(a, b), ((a + 282) / 2, (b + 18) / 2 + 10), (282, 18)], 1.2), '6c5c54', .9) for a, b in ((96, 20), (470, 24), (200, 58))]; s.solid(s.ell(292, 46, 8, 8), ramp('4c4440', '8c847c'), 1); s.paint(s.ell(292, 46, 6.4, 6.4), 'fffaf0', 1, .3); s.paint(s.line([(292, 46), (295, 49)], 2), '2c2420'); s.paint(s.line([(292, 46), (292, 41)], 1), '2c2420')
    s.paint(s.curve([(112, 50), (160, 62), (206, 70)], 1.2), '8c7860'); [s.solid(s.poly([(x, y), (x + w, y + 3), (x + w - 1, y + h + 2), (x - 1, y + h)]), _qr27(c), 2) for x, y, w, h, c in ((120, 53, 18, 24, 'ffffff'), (142, 58, 13, 17, '8cc0d8'), (159, 62, 17, 21, 'fff4e4'), (180, 66, 11, 14, 'f4b8a0'))]; [s.paint(s.ell(118 + 3 * np.sin(i), 60 - i * 9, 4 + i, 4), 'ffffff', .4 - i * .06) for i in range(0)]
    person(s, 236, 168, 74, _qr27('34466c'), hair='7a5030'); _yuan28(s, 360, 168, 74); taeha(s, 274, 184, 96, pose='low'); hanryeong(s, 322, 184, 101, pose='pocket', wind=.2, flip=True); [s.paint(s.line([(x, y), (x + 3, y + d), (x + 6, y)], 1), c, .95) for x, y, d, c in zip(r.uniform(0, KW, 70), r.uniform(0, 170, 70), r.choice([-2, 2], 70), r.choice(['8c8074', 'ffffff', 'b8a898'], 70))]; return s
@key
def fou_bagman2():
    """해가 한 뼘 내려앉는다: 하얀 이름표를 얼굴에 건 사람이 망태기를 벌린다. 이름들이 거꾸로 내리는 눈처럼 솟는다"""
    s = Key(2021, sun=(0, -.4), rimdir=(-1, -.4), rimcol='ffe0a0', rimk=1.1); s.sky([(0, 'a85c94'), (60, 'f08c80'), (110, 'ffcc78'), (180, 'ffe0a0')]); s.clouds('b8689c', 'ffc8a0', 0, 90, cut=.54, seed=2022, a=.6); _grid29(s, 104, 'ffe0c8', .4); s.halo(414, 96, 170, 'ffb850', .7); s.paint(s.ell(414, 96, 24, 24), 'ffc858', 1, .9); s.paint(s.ell(408, 90, 13, 13), 'fff0b8', 1, .6)
    s.solid(s.Y > 128, ramp('5c3448', '94606c', 'd09c8c', 'ffd8b0'), 5, tex=.5, texs=(40, 4), seed=2023); f1 = _brick29(s, [(-10, -10), (120, 44), (120, 138), (-10, 166)], 2024); _win29(s, f1, .2, .3, .7, .55, False); f2 = _brick29(s, [(114, 50), (186, 82), (186, 129), (114, 138)], 2025); _win29(s, f2, .2, .22, .62, .52, False); _cot29(s, 520, 134, .8, False); _wall29(s, [(400, 126), (468, 128), (468, 144), (396, 138)], 2026)
    s.shaft([(226, 40), (286, 40), (340, -20), (150, -20)], 'ffffff', .7, 9); BA, OV = ramp('5c3c18', 'a87830', 'e0b058', 'fff0b0'), ramp('241c1c', '4c3e3a', '74645c', 'a89484'); b = s.ell(252, 84, 44, 46); s.solid(b, BA, 12, tex=.5, texs=(5, 5), seed=2027); s.paint(b & (((s.X + s.Y * 1.1) % 11) < 2), '5c3c18', .75); s.paint(b & (((s.X - s.Y * 1.1) % 11) < 2), 'fff0b0', .5); s.solid(s.ell(252, 44, 38, 10), BA, 2); s.paint(s.ell(252, 44, 33, 7), 'fffef6', 1, 1.0); s.halo(252, 40, 90, 'ffffff', .5)
    P = lambda *p: s.poly([(300 + a, 172 + c) for a, c in p]); s.solid(P((-22, 0), (-24, -70), (-20, -98), (20, -98), (25, -70), (28, 0)), OV, 8, tex=.8, texs=(5, 14), seed=2028); s.solid(P((18, -96), (28, -90), (62, -64), (58, -56), (22, -72)), OV, 4); s.solid(s.ell(362, 112, 5, 5), SKIN, 2); [s.solid(s.line([(362, 112), (404 + q * 5, 78 + q * 9)], 3), ramp('4c545c', '9ca8b4', 'f0f8ff'), 1) for q in (0, 1)]; s.solid(P((-14, -98), (14, -98), (10, -106), (-10, -106)), SKIN, 2); s.solid(s.ell(300, 48, 17, 19), ramp('1c1614', '4c3e36', '7c6a5c'), 4, tex=1.0, seed=2029); s.solid(s.poly([(287, 40), (314, 39), (315, 60), (288, 62)]), ramp('d8ccc4', 'fffef8', 'ffffff'), 1, line=.2); s.halo(300, 50, 30, 'ffffff', .3); s.paint(s.ell(300, 41, 1.6, 1.6), 'c8504c'); s.paint(s.line([(278, 76), (322, 126)], 5), 'd8a850'); s.paint(s.line([(278, 78), (320, 127)], 1), '7c5424')
    _tags29(s, 1, (418, 72, 420, 74), 2030, (24, 25), 0); _tags29(s, 34, (150, 0, 420, 60), 2031, (9, 19)); _tags29(s, 16, (20, 10, 560, 130), 2032, (12, 24)); taeha(s, 152, 194, 112, pose='ready'); hanryeong(s, 452, 194, 118, pose='hand', wind=.8, flip=True); s.motes(80, (0, 0, KW, 170), ('ffffff', 'fff0c0', 'e8d8c8'), 2033, (1, 2), .5); return s
@key
def fou_supper():
    """저녁: 해가 진 골목에 창마다 불. 평상 위의 냄비 둘과 빵 하나, 다 나와서 같이 먹는다"""
    s = Key(2041, sun=(0, .2), rimdir=(0, -1), rimcol='ffd890', rimk=1.0); r = rnd(2042); s.sky([(0, '241c54'), (60, '50387c'), (106, 'b06488'), (130, 'f8a878'), (180, 'f8a878')]); _grid29(s, 100, 'c890b8', .4); s.stars(50, 70, 2043); s.solid(s.poly([(300, 118), (430, 96), (KW, 90), (KW, 150), (290, 150)]), ramp('1c2838', '34485c', '587084'), 5, tex=.6, seed=2044)
    for x, y in zip(r.uniform(330, KW, 44), r.uniform(94, 122, 44)): s.paint(s.rect(x, y, x + 4, y + 5), 'ffd878', 1, 1.0)
    s.solid(s.Y > 124, ramp('34203c', '6c4460', 'a87480', 'e8a890'), 5, tex=.5, texs=(40, 4), seed=2045); f3 = _brick29(s, [(188, 66), (250, 88), (250, 124), (188, 132)], 2046); _win29(s, f3, .2, .2, .7, .55); f2 = _brick29(s, [(100, 36), (192, 68), (192, 133), (100, 146)], 2047); _win29(s, f2, .10, .18, .42, .48); _win29(s, f2, .56, .18, .88, .48); f1 = _brick29(s, [(-10, -20), (106, 32), (106, 147), (-10, 172)], 2048); _win29(s, f1, .18, .24, .76, .52); _cot29(s, 482, 130, 1.0)
    s.solid(s.line([(300, 126), (300, 16)], 4), ramp('2c2834', '5c5464', '9c94a4'), 1); s.paint(s.ell(300, 14, 10, 6), 'fff4c8', 1, 1.2); s.halo(300, 18, 190, 'ffd890', .55); _folk29(s, [(30, 160, 62), (62, 156, 58), (96, 152, 54), (134, 150, 50), (396, 148, 50), (432, 152, 54), (474, 156, 58), (516, 160, 62), (552, 164, 66)], 3)
    WD = ramp('4c2c1c', '94603c', 'd89c64', 'ffd8a0'); s.solid(s.poly([(176, 140), (410, 140), (436, 160), (150, 160)]), WD, 3, tex=.5, texs=(40, 3), seed=2049); s.solid(s.rect(150, 160, 436, 166), WD, 1); [s.paint(s.line([(196 + i * 28, 140), (174 + i * 34, 160)], 1), '5c3420', .8) for i in range(8)]
    for x, c in ((236, 'c8a060'), (352, '5c5468')): s.solid(s.ell(x, 140, 26, 13), _qr27(c), 6); s.solid(s.ell(x, 131, 26, 6.4), _qr27(c), 1); s.paint(s.ell(x, 131, 22, 4.6), 'f0a048', 1, .4); [s.paint(s.ell(x + a, 131 + b, 4, 1.8), q, 1, .2) for a, b, q in ((-10, 1, 'fffdf0'), (3, -1, 'fff4d0'), (12, 1, 'fffdf0'), (-2, 2, '8cc060'))]; [s.paint(s.ell(x + 6 * np.sin(i * 1.4), 120 - i * 10, 5 + i * 1.6, 5), 'fff4e4', .42 - i * .06) for i in range(7)]; s.halo(x, 128, 56, 'ffb860', .4)
    s.solid(s.ell(294, 146, 20, 9), ramp('6c3c18', 'b8743c', 'e8b068', 'ffe0a8'), 6, tex=1.0, seed=2050); s.paint(s.line([(278, 144), (310, 149)], 2), '7c4420'); s.paint(s.line([(300, 138), (288, 154)], 2), '7c4420'); [s.solid(s.ell(x, 154, 8, 3.4), ramp('b8a8a0', 'f8f0e4', 'ffffff'), 2) for x in (190, 262, 324, 398)]
    person(s, 132, 178, 82, _qr27('34466c'), hair='7a5030'); _yuan28(s, 456, 178, 80); seated(s, 214, 188, 84, 'taeha'); seated(s, 374, 188, 88, 'hanryeong'); person(s, 60, 182, 84, _qr27('f0e8d8'), hair='4a4644'); person(s, 520, 182, 82, _qr27('e8b8a4'), hair='b88c6c'); person(s, 294, 134, 56, _qr27('8c7864'), hair='4c4038'); s.motes(60, (0, 0, KW, 130), ('ffe8b0', 'fff8e0'), 2051, (1, 2), .8); return s
@key
def fou_frame():
    """골목 끝의 하얀 문틀: 두 사람이 서로의 이름표를 들고 선다. 뒤에서는 불 켜진 창과 확성기"""
    s = Key(2061, sun=(0, -.2), rimdir=(0, -1), rimcol='ffffff', rimk=1.2); s.sky([(0, '1c1848'), (90, '48346c'), (180, '7c4c74')]); _grid29(s, 120, 'a880b8', .35); s.solid(s.Y > 136, ramp('2c1c38', '54385c', '8c6480', 'c89c9c'), 5, tex=.5, texs=(40, 4), seed=2062); f1 = _brick29(s, [(-10, -20), (130, 34), (130, 148), (-10, 176)], 2063); _win29(s, f1, .12, .24, .46, .50); _win29(s, f1, .60, .26, .88, .50); _cot29(s, 492, 142, 1.1)
    s.solid(s.rect(198, -6, 378, 150), ramp('b8b0c0', 'e8e4ec', 'ffffff'), 5); s.paint(s.rect(210, 6, 366, 150), 'c8bcd8', 1, 0); s.paint(s.rect(210, 6, 366, 60), 'dcd4e8', 1, 0); s.halo(288, 20, 90, 'ffffff', .28); [s.paint(s.rect(210, y, 366, y + 1), 'a88cb0', .6) for y in (32, 56, 80)]; [s.paint(s.rect(x, 6, x + 1, 150), 'a88cb0', .4) for x in range(228, 366, 24)]; [s.solid(s.poly([(222 + i * 9, 150 - i * 14), (354 - i * 9, 150 - i * 14), (350 - i * 9, 138 - i * 14), (226 + i * 9, 138 - i * 14)]), ramp('8c84a4', 'c0b8d0', 'f0ecf8'), 2) for i in range(6)]; s.paint(_ktxt('100층', [(254, 9), (322, 9), (322, 28), (254, 28)]), '4c4468', 1)
    s.shaft([(210, 150), (366, 150), (470, 190), (110, 190)], 'fff0f8', .22, 8); _folk29(s, [(24, 170, 66), (56, 164, 60), (540, 168, 64), (508, 164, 58)], 2); person(s, 172, 172, 84, _qr27('f0e8d8'), hair='4a4644', arm=(26, 70)); person(s, 116, 178, 84, _qr27('34466c'), hair='7a5030'); _yuan28(s, 436, 178, 82); s.solid(s.poly([(422, 98), (402, 88), (402, 112)]), ramp('b8b8b4', 'f4f4f0', 'ffffff'), 2); taeha(s, 256, 194, 114, pose='low'); hanryeong(s, 322, 194, 120, pose='pocket', wind=.2, flip=True)
    for x, y, c in ((283, 134, '3c9c5c'), (296, 128, 'c8504c')): s.solid(s.poly([(x - 9, y - 5), (x + 9, y - 6), (x + 10, y + 5), (x - 8, y + 6)]), ramp('d8ccc4', 'fffef8', 'ffffff'), 1, line=.35); s.paint(s.line([(x - 5, y), (x + 6, y)], 3), '2c2a34', .9); s.paint(s.ell(x, y - 6, 1.6, 1.6), c)
    s.motes(110, (150, 0, 430, 170), ('ffffff', 'fff4f8'), 2064, (1, 2), .8); return s

# ---------------------------------------------------------------- 30챕터: 상아빛 종이, 밤색 책장, 등잔의 금빛, 교정 잉크의 주홍
WD30, PP30 = ramp('2c1810', '6c4226', 'a87040', 'e0a868'), ramp('b89c78', 'ecdcbc', 'fdf6e4', 'ffffff')
BK30 = ('c8503c', '2f6c80', 'dca040', '5a8458', '8c5484', 'ece0c8', '2c4458', 'b87c3c', '4c94a0', 'a83c48')
CT30 = (('1c2c54', '4c6ca4', '6cc4d8'), ('24204c', '6c4c8c', 'ffffff'), ('181c44', '3c5c9c', '5c94e0'), ('2c2c50', '8c5c7c', 'e06848'), ('e8904c', 'ffd894', 'e0b060'), ('f4b868', 'ffeab8', 'ffffff'), ('78b8e0', 'd8f0f4', 'f0c850'))
def _shelf30(s, q, seed=1, rows=9, n=26):
    """원근이 있는 책장: q = 왼위, 오른위, 오른아래, 왼아래"""
    (x0, a0), (x1, a1), (_, b1), (_, b0) = q; m = s.poly(q); s.solid(m, WD30, 5, tex=.5, texs=(3, 20), seed=seed); r = np.random.default_rng(seed); f = lambda u, v: (x0 + (x1 - x0) * u, (a0 + (a1 - a0) * u) * (1 - v) + (b0 + (b1 - b0) * u) * v)
    for j in range(rows):
        v0, v1 = (j + .10) / rows, (j + .86) / rows; s.paint(s.poly([f(.02, v0), f(.98, v0), f(.98, v1), f(.02, v1)]), '1c100c'); u = .03
        while u < .95:
            w = r.uniform(.5, 1.5) / n; h = r.uniform(.62, .96); c = str(r.choice(BK30)); q2 = [f(u, v1 - (v1 - v0) * h), f(min(.97, u + w * .9), v1 - (v1 - v0) * h), f(min(.97, u + w * .9), v1), f(u, v1)]; s.paint(s.poly(q2), c, 1, .04); s.paint(s.line([q2[0], q2[3]], 1), 'fff0d0', .35); r.random() < .5 and s.paint(s.line([f(u, v1 - (v1 - v0) * h * .72), f(min(.97, u + w * .9), v1 - (v1 - v0) * h * .72)], 1), 'f8e0a0', .8); u += w
        s.paint(s.line([f(0, v1 + .012), f(1, v1 + .012)], 1), 'c88c50', .9)
def _ladder30(s, a, b, w0, w1, n): [s.solid(s.line([(a[0] + d * w0, a[1]), (b[0] + d * w1, b[1])], 2), ramp('5c3c1c', 'b08048', 'f0c890'), 1) for d in (0, 1)]; [s.paint(s.line([(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), (a[0] + (b[0] - a[0]) * t + w0 + (w1 - w0) * t, a[1] + (b[1] - a[1]) * t)], 2), 'e0b070') for t in np.linspace(.06, .96, n)]
def _lamp30(s, x, y, k=1.0, r=70, top=0): s.paint(s.line([(x, top), (x, y - 8 * k)], 1), '6c4c28'); s.solid(s.ell(x, y, 6 * k, 8 * k), ramp('8c5c20', 'f0b850', 'fff0b0'), 2); s.paint(s.ell(x, y + 1, 3.6 * k, 5 * k), 'fff4c8', 1, 1.3); s.halo(x, y, r * k, 'ffc868', .55)
def _nib30(s, x, y, k=1.0, white=0.0, ink=True):
    P = lambda *p: s.poly([(x + a * k, y + b * k) for a, b in p]); s.solid(P((-3, -54), (6, -55), (26, -128), (14, -128)), ramp('1c1018', '4c2c34', '7c5058', 'b88c88'), 4); s.solid(P((-6, -42), (6, -43), (7, -57), (-4, -56)), ramp('6c4418', 'c8903c', 'ffe090'), 2); s.solid(P((0, 0), (-10, -22), (-8, -43), (8, -44), (11, -23)), ramp('3c4450', '8c98a8', 'd0dae4', 'ffffff'), 5); s.paint(s.line([(x, y), (x + .5 * k, y - 26 * k)], 1), '1c1c28'); s.paint(s.ell(x + .5 * k, y - 27 * k, 2.4 * k, 2.4 * k), '1c1c28')
    ink and s.paint(P((0, 2), (-4, -9), (4, -10)), 'd83c28', 1, .2)
    if white: s.paint(P((-9, -40 + 34 * white), (12, -42 + 34 * white), (28, -130), (12, -130)), 'ffffff', .9, .3)
def _stack30(s, x, y, w, h, seed=1):
    r = np.random.default_rng(seed); yy = y
    while yy > y - h: d, t = r.uniform(-3, 3), r.uniform(1.8, 3.4); s.solid(s.rect(x - w / 2 + d, yy - t, x + w / 2 + d, yy), PP30, 1, line=.22); yy -= t
    s.paint(s.poly([(x - w / 2, yy + 1), (x + w / 2, yy + 1), (x + w / 2 - 7, yy - 6), (x - w / 2 + 7, yy - 6)]), 'fffef8', 1, .15); return yy
def _grid30(s, m, c='e8a48c', a=.45, st=22): s.paint(m & ((s.X.astype(int) % st == 0) | (s.Y.astype(int) % st == 0)), c, a)
def _city30(s, x0, y0, x1, y1, i, lit=False):
    """창 하나에 도시 하나"""
    a, b, tc = CT30[i % 7]; s.solid(s.rect(x0 - 4, y0 - 4, x1 + 4, y1 + 5), WD30, 2); m = s.rect(x0, y0, x1, y1); t = np.clip((s.Y - y0) / (y1 - y0), 0, 1)
    for j in range(8): s.paint(m & (t >= j / 8), _mix(a, b, (j + .5) / 8), 1, 0)
    r = np.random.default_rng(70 + i); q = x0
    while q < x1: w, h = r.uniform(5, 11), r.uniform(.14, .40) * (y1 - y0); s.paint(s.rect(q, y1 - h, min(x1, q + w - 1), y1), _mix(a, '000000', .45 if i < 4 else .18)); i < 4 and [s.paint(s.rect(q + 2, y1 - h + 3 + z * 5, min(x1, q + 4), y1 - h + 5 + z * 5), 'ffe090', 1, .5) for z in range(int(h / 5) - 1)]; q += w
    tx, H0 = (x0 + x1) / 2, y1 - y0; s.paint(s.poly([(tx - 5, y1), (tx + 5, y1), (tx + 3, y0 + H0 * .24), (tx - 3, y0 + H0 * .24)]), tc, 1, .1); s.paint(s.poly([(tx + 1, y1), (tx + 5, y1), (tx + 3, y0 + H0 * .24), (tx + 1, y0 + H0 * .24)]), _mix(tc, '20203c', .35)); s.paint(s.line([(tx, y0 + H0 * .24), (tx, y0 + 3)], 1), 'fff8e8'); s.paint(s.poly([(tx, y0 + 3), (tx + 13, y0 + 5), (tx + 12, y0 + 11), (tx, y0 + 10)]), ('f0b0a0', '8cc0d8', 'ffd890', 'cfe8c0', 'e8c0e0', 'ffffff', 'f8c8a0')[i % 7], 1, .15)
    if lit: s.paint(s.ell(tx, y0 + H0 * .2, 4, 4), 'fffbe0', 1, 1.0); s.halo(tx, y0 + H0 * .2, 34, 'fff0b0', .42)
def _room30(s, seed, lit=(), dark=False, white=1.0):
    s.sky([(0, 'fffdf6'), (50, 'f8e8cc'), (180, 'e0c090')] if not dark else [(0, 'fffdf8'), (50, 'e4d0b8'), (180, '9c7454')]); _grid30(s, s.Y < 50); s.solid(s.Y > 44, ramp('7c5230', 'b88450', 'e0b47c', 'ffdca8') if not dark else ramp('3c2418', '6c4830', 'a07448', 'd8a870'), 4, tex=.4, texs=(30, 5), seed=seed)
    for i in range(7): x0 = -22 + i * 90; _city30(s, x0, 56 + abs(i - 3) * 1.5, x0 + 70, 112 + abs(i - 3) * 1.2, i, i in lit)
    s.solid(s.rect(0, 40, KW, 46), WD30, 2); s.solid(s.Y > 124 + 10 * (1 - np.sqrt(np.clip(1 - ((s.X - KW / 2) / 460) ** 2, 0, 1))), ramp('8c6034', 'cc9c60', 'f0cc94', 'fff0c8') if not dark else ramp('4c3020', '8c603c', 'c89868', 'f4d09c'), 5, tex=.5, texs=(40, 4), seed=seed + 1); [s.paint((np.abs(np.hypot((s.X - KW / 2) / 3.0, s.Y - 60) - q) < .5) & (s.Y > 126), '6c4424', .35) for q in (86, 100, 116)]
    n = s.noise(40, 8, 3, seed=seed + 2); s.paint(((s.X - KW / 2) / 240) ** 2 + (s.Y / (30 * white * (1 + .5 * (n - .5)))) ** 2 < 1, 'ffffff', 1, .35); s.halo(KW / 2, 0, 170, 'ffffff', .5 * white)
@key
def fin_shelves():
    """하늘까지 솟은 서가: 양쪽 책장이 한 점으로 모이고, 끝에 나무 문. 위에서 하얀 것이 내려온다"""
    s = Key(3001, sun=(0, -.5), rimdir=(0, -1), rimcol='fff4d8', rimk=1.0); r = rnd(3002); s.sky([(0, 'ffffff'), (60, 'fdf0d8'), (110, 'f4d8a8'), (180, 'e0b878')]); _grid30(s, s.Y < 112, st=18); s.paint(((s.X - 288) / 150) ** 2 + (s.Y / 40) ** 2 < 1, 'ffffff', 1, .5); s.halo(288, 0, 200, 'ffffff', .6)
    s.solid(s.rect(240, 66, 336, 122), WD30, 5); _shelf30(s, [(212, 50), (250, 58), (250, 121), (212, 124)], 3003, 6, 10); _shelf30(s, [(326, 58), (364, 50), (364, 124), (326, 121)], 3004, 6, 10); s.solid(s.poly([(268, 121), (268, 86), (288, 74), (308, 86), (308, 121)]), ramp('4c2c18', '94603a', 'd09860'), 2); s.paint(s.rect(280, 96, 296, 106), 'fffdf4', 1, .2); s.paint(s.rect(268, 119, 308, 122), 'fff0b0', 1, 1.6); s.halo(288, 118, 60, 'ffd890', .6)
    s.solid(s.Y > 121, ramp('a87c48', 'd8b07c', 'f4dcb0', 'fff8e0'), 5, tex=.4, texs=(40, 4), seed=3005); [s.paint(s.line([(288 + d * 6, 121), (288 + d * 46, 180)], 1), '9c7444', .5) for d in range(-9, 10)]; _shelf30(s, [(112, 6), (214, 44), (214, 126), (112, 146)], 3006, 8, 20); _shelf30(s, [(362, 44), (464, 6), (464, 146), (362, 126)], 3007, 8, 20); _shelf30(s, [(-70, -80), (122, -6), (122, 150), (-70, 196)], 3008, 9, 22); _shelf30(s, [(454, -6), (646, -80), (646, 196), (454, 150)], 3009, 9, 22)
    _ladder30(s, (138, 160), (96, -20), 15, 11, 15); _ladder30(s, (420, 152), (470, -20), 14, 10, 15); [_lamp30(s, x, y, k, 80) for x, y, k in ((236, 62, .8), (340, 62, .8), (180, 50, 1.1), (396, 50, 1.1))]
    for x, y, a in zip(r.uniform(150, 430, 34), r.uniform(8, 150, 34), r.uniform(-.8, .8, 34)): w = r.uniform(4, 9); c, z = np.cos(a) * w, np.sin(a) * w; s.paint(s.poly([(x, y), (x + c, y + z), (x + c - z * .6, y + z + c * .6), (x - z * .6, y + c * .6)]), 'fffef6', .95, .1)
    taeha(s, 262, 178, 88, pose='low'); hanryeong(s, 312, 178, 93, pose='pocket', wind=.2, flip=True); s.motes(70, (120, 0, 460, 160), ('ffffff', 'fff0c0'), 3010, (1, 2), .7); return s
@key
def fin_chair():
    """첫째 의자에 앉은 사람: 80억 장의 원고가 이쪽을 향하고, 하늘의 펜촉이 뚝 멈춘다"""
    s = Key(3021, sun=(0, -.6), rimdir=(0, -1), rimcol='ffffff', rimk=1.1); r = rnd(3022); _room30(s, 3023, dark=True); [_stack30(s, x, y, w, h, 3024 + i) for i, (x, y, w, h) in enumerate(((44, 158, 50, 70), (104, 150, 42, 44), (150, 144, 36, 26), (426, 144, 36, 30), (474, 150, 42, 52), (534, 158, 50, 84)))]
    s.solid(s.rect(258, 62, 318, 140), WD30, 4); [s.solid(s.rect(x, 54, x + 7, 160), WD30, 2) for x in (252, 317)]; s.solid(s.rect(254, 58, 322, 68), ramp('8c5c28', 'd8a050', 'ffe0a0'), 2); [s.paint(s.rect(x, 72, x + 5, 138), 'c88c50', .7) for x in (266, 278, 294, 306)]
    P = lambda *p: s.poly([(288 + a, 150 - b) for a, b in p]); s.solid(P((-26, 0), (-24, 40), (-15, 52), (15, 52), (24, 40), (26, 0)), ramp('060609', '14141c', '24242f', '3c3c4a'), 6, tex=.6, seed=3025, rim=.3); s.paint(P((-6, 52), (6, 52), (3, 16), (-3, 16)), 'f8f6f0', 1, .1); s.solid(P((-6, 48), (6, 48), (5, 58), (-5, 58)), ramp('b89080', 'ecd0c0', 'fff0e4'), 1); s.solid(s.ell(288, 82, 11.4, 13), ramp('c89c8c', 'f4e0d2', 'ffffff'), 3)
    s.solid((s.ell(288, 76, 12.8, 11.6) & (s.Y < 77)) | s.poly([(275, 74), (279, 73), (278, 90), (274, 85)]) | s.poly([(301, 74), (297, 73), (298, 90), (302, 85)]) | s.poly([(277, 71), (299, 71), (297, 80), (293, 75), (290, 82), (286, 75), (282, 81), (279, 78)]) | s.poly([(282, 66), (276, 62), (287, 63), (293, 59), (294, 64), (301, 65), (298, 70)]), ramp('98a0b8', 'e8ecf6', 'ffffff'), 4, tex=1.4, texs=(2, 6), seed=3026); [(s.paint(s.ell(288 + d * 5, 85.4, 2.4, 1.6), '0c0a12'), s.paint(s.line([(288 + d * 2, 82.4), (288 + d * 8, 82)], 1), '8c90a0')) for d in (-1, 1)]; s.paint(s.line([(288, 86), (287, 89)], 1), 'd0a898'); s.paint(s.line([(285, 91.6), (290, 91.6)], 1), 'a87068')
    s.solid(P((-15, 52), (-8, 54), (-4, 20), (-12, 26)), ramp('08080e', '14141c', '2c2c38'), 2); s.solid(P((15, 52), (8, 54), (4, 20), (12, 26)), ramp('08080e', '14141c', '2c2c38'), 2)
    s.solid(s.poly([(150, 150), (426, 150), (452, 172), (124, 172)]), ramp('4c2c18', '8c5a34', 'c89058', 'f8d098'), 3, tex=.5, texs=(40, 3), seed=3027); s.solid(s.rect(124, 172, 452, 181), WD30, 1); s.paint(s.poly([(240, 153), (336, 153), (350, 169), (226, 169)]), 'fffef8', 1, .2); [s.paint(s.line([(246 - i * 4, 157 + i * 4), (330 + i * 4, 157 + i * 4)], 1), 'e8a48c', .7) for i in range(1, 3)]; s.paint(s.line([(246, 156.4), (330, 156.4)], 2), 'ffffff', 1, 1.0); s.halo(288, 156, 90, 'ffffff', .4)
    _nib30(s, 356, 122, .92); [s.paint(np.abs(np.hypot(s.X - 356, s.Y - 122) - q) < .6, 'd83c28', .45) for q in (14, 22)]; person(s, 196, 184, 92, ramp('08080e', '24242c', '4c4c58'), hair='a4a8b0'); taeha(s, 420, 192, 108, pose='low', flip=True); s.motes(60, (150, 10, 430, 150), ('ffffff', 'fff4d8'), 3028, (1, 2), .7); return s
@key
def fin_write():
    """0시: 비어 있던 첫 줄에 하늘의 펜이 내려앉는다. 쓰는 동안 꽁무니부터 하얗게 지워진다"""
    s = Key(3041, sun=(.2, -.6), rimdir=(0, -1), rimcol='ffffff', rimk=1.2); r = rnd(3042); _room30(s, 3043, lit=(0, 1, 2, 3, 4, 5, 6), dark=True, white=1.35); q = [(120, 186), (470, 186), (420, 104), (166, 104)]; s.solid(s.poly(q), PP30, 2, line=.4); s.paint(s.poly([(126, 184), (464, 184), (416, 107), (170, 107)]), 'fffef8', 1, .12)
    for t in np.linspace(.08, 1, 7): y = 104 + 82 * t; s.paint(s.line([(166 - 46 * t, y), (420 + 50 * t, y)], 1), 'e8a48c', .75)
    [s.paint(s.line([(166 + 254 * u, 104), (120 + 350 * u, 186)], 1), 'e8a48c', .55) for u in np.linspace(.07, .93, 13)]; [_ktxt(s, c, [(180 + i * 36, 121), (208 + i * 36, 121), (208 + i * 38, 151), (176 + i * 38, 151)], '2c2430') for i, c in enumerate('하나만남는') if False]
    x = 184
    for i, g in enumerate((((0, 6, 12, 6), (3, 0, 9, 0), (2, 12, 10, 12), (2, 12, 2, 20), (10, 12, 10, 20), (2, 20, 10, 20), (17, 0, 17, 26), (17, 12, 22, 12)), ((2, 2, 2, 18), (2, 18, 12, 18), (17, 0, 17, 26), (17, 12, 22, 12)), ((1, 1, 11, 1), (1, 1, 1, 12), (11, 1, 11, 12), (1, 12, 11, 12), (17, 0, 17, 15), (17, 7, 22, 7), (3, 17, 3, 26), (3, 26, 18, 26)))): [s.paint(s.line([(x + i * 33 + a - (b * .12), 118 + b), (x + i * 33 + c - (d * .12), 118 + d)], 3), '241c2c') for a, b, c, d in g]
    _nib30(s, 300, 146, 1.25, .62, False); s.halo(326, 40, 120, 'ffffff', .8); s.paint(s.ell(300, 146, 4, 2), '241c2c'); [s.paint(s.ell(x, y, k, k), 'ffffff', .95, .6) for x, y, k in zip(r.uniform(300, 372, 40), r.uniform(0, 96, 40), r.uniform(1.2, 4.6, 40))]
    taeha(s, 76, 190, 108, pose='low'); hanryeong(s, 512, 190, 114, pose='pocket', wind=.6, flip=True); s.motes(110, (60, 0, 520, 170), ('ffffff', 'fffbe8'), 3044, (1, 2), .9); return s
@key
def fin_touch():
    """막던 것이 없어진 하늘: 하얀 것이 책장 꼭대기부터 지운다. 일곱 창 가운데 둘에 불이 켜진다"""
    s = Key(3061, sun=(0, -.8), rimdir=(0, -1), rimcol='ffffff', rimk=1.3); r = rnd(3062); _room30(s, 3063, lit=(1, 4), dark=True, white=1.7); _shelf30(s, [(-60, -10), (76, 26), (76, 150), (-60, 190)], 3064, 8, 16); _shelf30(s, [(500, 26), (636, -10), (636, 190), (500, 150)], 3065, 8, 16)
    n = s.noise(26, 14, 3, seed=3066); e = 58 - 16 * np.cos((s.X - 288) / 105) + 26 * (n - .5); s.paint((s.Y < e + 9) & ((s.X < 80) | (s.X > 496)), 'fff8ec', .55); s.paint((s.Y < e) & ((s.X < 80) | (s.X > 496)), 'ffffff', 1, .4); s.paint(s.Y < 22 + 16 * (n - .4), 'ffffff', 1, .4)
    [s.paint(s.ell(x, y, k, k * .8), 'ffffff', .95, .3) for x, y, k in zip(np.r_[r.uniform(0, 90, 24), r.uniform(486, 576, 24)], r.uniform(40, 112, 48), r.uniform(1, 4, 48))]; s.solid(s.poly([(196, 140), (380, 140), (396, 154), (180, 154)]), ramp('4c2c18', '8c5a34', 'c89058', 'f8d098'), 3); [s.solid(s.rect(x, 154, x + 9, 178), WD30, 2) for x in (190, 377)]; _stack30(s, 322, 143, 66, 52, 3067)
    [s.solid(s.rect(x, 96, x + 5, 142), ramp('5c3818', 'a87438', 'f0c078'), 2) for x in (222, 266)]; s.solid(s.rect(216, 92, 278, 99), ramp('5c3818', 'c08a44', 'ffd890'), 2); s.paint(s.line([(246, 99), (246, 116)], 2), 'ffffff', 1, 1.2); s.halo(246, 108, 26, 'ffffff', .5)
    for x, y, a in zip(r.uniform(110, 470, 40), r.uniform(26, 166, 40), r.uniform(-1, 1, 40)): w = r.uniform(5, 12); c, z = np.cos(a) * w, np.sin(a) * w; s.solid(s.poly([(x, y), (x + c, y + z), (x + c - z * .62, y + z + c * .62), (x - z * .62, y + c * .62)]), PP30, 1, line=.3)
    taeha(s, 236, 192, 104, pose='ready'); hanryeong(s, 336, 192, 110, pose='hand', wind=1.3); person(s, 420, 186, 88, ramp('08080e', '24242c', '4c4c58'), hair='a4a8b0'); s.motes(110, (0, 0, KW, 150), ('ffffff', 'fffbe8'), 3068, (1, 2), .8); return s

# ---------------------------------------------------------------- 31챕터: 남색 새벽, 하얀 가루, 일곱 색 실
TH31 = ('eebc3c', 'f4822e', '4c84e0', 'a070d8', 'e64c3c', '54b06c', 'f490b0')
NV31, WT31 = ramp('0c1230', '1c2c64', '3c5498', '7c98d4'), ramp('8c9cc8', 'd4def4', 'f8faff', 'ffffff')
def _yarn31(s, pts, c, w=3.0): m = s.curve(pts, w + 1.6); s.paint(m, _mix(c, '000010', .55)); m = s.curve(pts, w); s.solid(m, _qr27(c), 1, line=0); s.paint(s.curve([(x - .5, y - .8, *q) for x, y, *q in pts], max(1, w * .34)), _mix(c, 'ffffff', .55), .9, .3)
def _tower31(s, x, y, h, c, flag): w = h * .085; s.solid(s.poly([(x - w, y), (x + w, y), (x + w * .6, y - h), (x - w * .6, y - h)]), _qr27(c), 3, line=.3); [s.paint(s.rect(x - w, y - h * q, x + w, y - h * q + 1), 'fff4d0', .6, .5) for q in (.2, .4, .6, .8)]; s.paint(s.line([(x, y - h), (x, y - h - 15)], 1), 'fff4e0'); s.solid(s.poly([(x + 1, y - h - 16), (x + 8, y - h - 18), (x + 17, y - h - 15), (x + 16, y - h - 6), (x + 8, y - h - 9), (x + 1, y - h - 7)]), _qr27(flag), 1, line=.3)
def _slip31(s, x, y, w, h, a, seed=1, ink='4c4c74', rows=2):
    c, z = np.cos(a), np.sin(a); P = lambda u, v: (x + u * c - v * z, y + u * z + v * c); m = s.poly([P(-w / 2, -h / 2), P(w / 2, -h / 2), P(w / 2, h / 2), P(-w / 2, h / 2)]); s.solid(m, WT31, 1, line=.4); r = np.random.default_rng(seed)
    for i in range(rows): v = -h / 2 + h * (i + 1) / (rows + 1); s.paint(s.line([P(-w * .36, v), P(w * r.uniform(.05, .38), v)], 1), ink, .85)
@key
def bnd_world():
    """온 세상이 한 줄씩: 하얀 하늘 아래 강가를 메운 사람들이 손전등을 들고, 적은 쪽지가 위로 날아오른다"""
    s = Key(3101, sun=(0, -.6), rimdir=(0, -1), rimcol='dce8ff', rimk=1.3); r = rnd(3102); s.sky([(0, '4c64b0'), (50, '2c3c84'), (112, '3c4c94'), (180, '10183c')]); n = s.noise(60, 14, 4, seed=3103); s.solid(s.Y < 16 + 13 * n + 4 * np.sin(s.X / 46), WT31, 9, tex=.4, texs=(30, 6), seed=3104, line=0); s.halo(288, 0, 300, 'dce8ff', .35)
    [s.paint(s.line([(0, y + 3 * np.sin(y)), (KW, y - 3 * np.sin(y))], 1), '6c84cc', .35) for y in (40, 52, 63, 77)]
    for i, (x, h, c, f) in enumerate(((40, 58, '3ca8a0', 0), (128, 72, 'e8ecf4', 1), (214, 60, '4c8ce0', 2), (300, 82, 'd4dce8', 3), (384, 62, 'e8b060', 4), (462, 76, 'f4f4ec', 5), (538, 66, 'e0a838', 6))): _tower31(s, x, 118, h, c, TH31[f])
    x = -4
    while x < KW: w, h = r.uniform(9, 22), r.uniform(8, 30); s.paint(s.rect(x, 118 - h, x + w - 1, 122), '141c48'); [s.paint(s.rect(x + 2 + a * 5, 118 - h + 3 + b * 5, x + 4 + a * 5, 118 - h + 5 + b * 5), 'ffdc90', 1, .5) for a in range(int(w / 5)) for b in range(int(h / 5)) if r.random() > .45]; x += w
    s.solid(s.Y > 118, ramp('0c1434', '1c2c64', '3450a0', '7ca4e8'), 2, tex=.5, texs=(40, 2), seed=3105)
    cs = ('5c3a34', '3c6a58', '8c3c40', '4a4a7c', '7c6040', '34586c', 'a06840', '6c4c74', 'c8b89c'); hs = ('241c20', '3c2a20', '1a1820', '5c4a3c', '8c8c94', '2c2420')
    for row, (y, k, st) in enumerate(((133, 30, 17), (152, 48, 27), (182, 80, 45))):
        for i, x in enumerate(np.arange(-10 + row * 7, KW + 20, st)):
            if row == 2 and 200 < x < 380: continue
            X = x + r.uniform(-4, 4); h = k * r.uniform(.88, 1.1); person(s, X, y + h * .42, h, _qr27(str(r.choice(cs))), hair=str(r.choice(hs)), flip=bool(i % 2))
            if (i + row) % 2 == 0: a, b = X + r.uniform(-6, 6), y - h * .16; s.paint(s.ell(a, b, 1.8 + row * 1.3, 1.8 + row * 1.3), 'fffbe0', 1, 1.0); s.halo(a, b, 14 + row * 12, 'ffd888', .42)
    taeha(s, 262, 182, 82, pose='back'); hanryeong(s, 318, 182, 87, pose='pocket', wind=.3, flip=True)
    for i in range(52):
        t = r.random(); x = 288 + (r.uniform(-1, 1)) * (60 + 230 * t); y = 128 - 112 * t ** .8 + r.uniform(-8, 8); q = 1.5 - .8 * t
        if not (222 < x < 358 and y > 74): _slip31(s, x, y, 17 * q, 11 * q, r.uniform(-.7, .7), 3110 + i, TH31[i % 7] if i % 3 else '3c4470')
    s.motes(170, (0, 10, KW, 170), ('ffffff', 'e8f0ff'), 3106, (1, 2), .7); return s
@key
def bnd_whitebook():
    """아무것도 안 적힌 책이 하늘을 덮으며 엎어진다. 그 아래 작은 책에서 일곱 색 실이 올라간다"""
    s = Key(3111, sun=(0, .5), rimdir=(0, -1), rimcol='ffffff', rimk=1.3); r = rnd(3112); s.sky([(0, '5468b8'), (90, '4458a8'), (140, '7c94dc'), (180, '1c2858')]); C = (288, 96)
    for d in (-1, 1):
        P = lambda u, v: (288 + d * u * 320, 98 - v * 104 - u * 34 - 26 * np.sin(u * np.pi) * (1 - v)); U = np.linspace(0, 1, 30)
        for i in range(16): L = [P(u, i * .018) for u in U]; s.paint(s.line(L, 3), ('ffffff', 'b4c4ec')[i % 2])
        m = s.poly([P(u, .26) for u in U] + [(288 + d * 330, -20), (288, -20)]); s.solid(m, WT31, 14, line=.2, base=.6 if d < 0 else .45); [s.paint(s.line([P(u, .30 + j * .1) for u in np.linspace(.03, 1, 30)], 1), '9cb0e4', .55 - j * .05) for j in range(8)]
        for j in range(5): u0 = .18 + j * .17; Q = [P(u0, .16), P(u0 + .13, .18), P(u0 + .14, -.06 - .03 * (j % 3)), P(u0 + .02, -.03 - .04 * ((j + 1) % 3))]; s.solid(s.poly(Q), WT31, 4, line=.45)
    s.solid(s.poly([(266, -4), (310, -4), (304, 84), (288, 112), (272, 84)]), ramp('7c8cc4', 'c0ccf0', 'f4f8ff', 'ffffff'), 9, line=.4); [s.paint(s.line([(268 + i * .5, 6 + i * 12), (308 - i * .5, 6 + i * 12)], 2), '94a4dc', .75) for i in range(7)]; s.halo(288, 112, 100, 'ffffff', .45)
    x = 0
    while x < KW: w = r.uniform(9, 20); h = r.uniform(8, 20) + 16 * abs(x - 288) / 288; s.paint(s.rect(x, 160 - h, x + w - 1, 164), '141c48'); [s.paint(s.rect(x + 3 + a * 5, 160 - h + 3 + b * 6, x + 5 + a * 5, 160 - h + 5 + b * 6), 'ffdc90', 1, .5) for a in range(int(w / 6)) for b in range(int(h / 7)) if r.random() > .4]; x += w
    s.solid(s.Y > 160, ramp('4c4450', '8c8070', 'd0bc98', 'fff0cc'), 3, tex=.5, texs=(40, 3), seed=3113)
    for i in range(9): s.solid(s.rect(230 - i * .8, 172 - i * 2.6, 346 + i * .8, 174.6 - i * 2.6), PP30, 1, line=.25)
    for i in range(7): x0 = 262 + i * 8.6; _yarn31(s, [(x0, 176, 1), (x0, 150, 1), (288 + (i - 3) * 13, 134 - abs(i - 3), 1), (288 + (i - 3) * 6, 116, .8)], TH31[i], 3.4)
    s.halo(288, 148, 90, 'ffe8a8', .55); taeha(s, 196, 180, 92, pose='sword'); hanryeong(s, 384, 180, 97, pose='hand', wind=.6, flip=True); s.motes(150, (0, 60, KW, 176), ('ffffff', 'f0f4ff'), 3114, (1, 2), .8); return s
@key
def bnd_toss():
    """손을 떠난 하얀 주사위: 일곱 색 실 위에서 모서리로 서고, 뒤로 일곱 창이 켜져 있다"""
    s = Key(3121, sun=(-.4, -.8), rimdir=(.7, .3), rimcol='ffe0a0', rimk=1.0); r = rnd(3122); s.sky([(0, '1c2658'), (100, '2c3870'), (180, '141a40')])
    for i in range(7): x0 = -14 + i * 88; _city30(s, x0, 8, x0 + 70, 62, i, True)
    s.solid(s.Y > 78, ramp('2c2438', '6c5868', 'b89c88', 'f4dcb0'), 5, tex=.5, texs=(50, 4), seed=3123); s.solid(s.rect(0, 74, KW, 80), WD30, 2); s.paint(((s.X - 288) / 190) ** 2 + ((s.Y - 150) / 40) ** 2 < 1, 'ffe8b0', .35, .5); s.halo(288, 120, 170, 'ffd890', .5)
    for i in range(7): x0 = 21 + i * 88; d = (i - 3); _yarn31(s, [(x0, 34, .6), (x0 - d * 6, 82, .8), (288 + d * 46, 122, 1.1), (288 + d * 62, 190, 1.5)], TH31[i], 4.6)
    for k, (x, y, q) in enumerate(((132, 116, 12), (174, 134, 16), (222, 112, 21))): a = np.linspace(0, 2 * np.pi, 40); [s.paint(s.line([(x + np.cos(t) * q, y + np.sin(t) * q * .9) for t in a[j:j + 4]], 1), 'fff4d8', .3 + .15 * k, .3) for j in range(0, 36, 6)]; s.paint(((s.X - x) / q) ** 2 + ((s.Y - 160) / 3.4) ** 2 < 1, '241c30', .3)
    cx, cy, R = 300, 112, 52; s.paint(((s.X - cx - 6) / 50) ** 2 + ((s.Y - 168) / 7) ** 2 < 1, '1c1428', .55); th = -.22; H = [(cx + R * np.cos(th + j * np.pi / 3 - np.pi / 2), cy + R * np.sin(th + j * np.pi / 3 - np.pi / 2)) for j in range(6)]; T = [(cx + R * .56 * np.cos(th + j * 2 * np.pi / 3 - np.pi / 2), cy + R * .56 * np.sin(th + j * 2 * np.pi / 3 - np.pi / 2)) for j in range(3)]
    s.paint(s.poly([(cx + (x - cx) * 1.05, cy + (y - cy) * 1.05) for x, y in H]), '24305c')
    F = [((T[0], T[1], T[2]), 'ffffff')] + [((T[0], T[1], H[1]), 'e4ecfc'), ((T[1], T[2], H[3]), 'c4d0f0'), ((T[2], T[0], H[5]), 'f4f8ff'), ((T[0], H[0], H[1]), 'f0f4ff'), ((T[0], H[0], H[5]), 'ffffff'), ((T[1], H[1], H[2]), 'b8c8ec'), ((T[1], H[2], H[3]), 'a0b0e0'), ((T[2], H[3], H[4]), 'a8b8e4'), ((T[2], H[4], H[5]), 'd4def8')]
    for q, c in F: m = s.poly(list(q)); s.solid(m, ramp(_mix(c, '5c6cb0', .35), c, _mix(c, 'ffffff', .5), 'ffffff'), 5, line=.1)
    for q, c in F: s.paint(s.line(list(q) + [q[0]], 1), '5c70b4', .9)
    s.solid(s.curve([(cx + 6, cy - 17, .5), (cx - 4, cy - 5, .9), (cx + 6, cy - 2, .9), (cx - 3, cy + 14, .4)], 6), ramp('8c1c14', 'e8402c', 'ff9478'), 1); [s.paint(s.line([(cx + a * 60, cy + b * 60), (cx + a * 74, cy + b * 74)], 2), 'fff8dc', .9, 1.0) for a, b in ((-.7, -.72), (0, -1), (.7, -.72), (1, 0), (-1, 0))]
    BL = ramp('0a0a12', '20202c', '3c3c4c', '6c6c84'); s.solid(s.poly([(576, 60), (478, 82), (466, 98), (472, 110), (576, 122)]), BL, 10); s.solid(s.poly([(474, 82), (462, 84), (458, 108), (470, 111)]), WT31, 3); s.solid(s.poly([(464, 86), (430, 84), (420, 92), (428, 106), (460, 108)]), ramp('a87c68', 'e8c4ac', 'ffe8d8', 'ffffff'), 7)
    for i, (y0, x1, y1) in enumerate(((86, 384, 78), (92, 378, 90), (98, 382, 102), (104, 392, 112))): s.solid(s.curve([(430, y0, 1), (408, (y0 + y1) / 2 - 2, 1), (x1, y1, .7)], 8), ramp('a87c68', 'e8c4ac', 'ffe8d8', 'ffffff'), 3)
    s.motes(90, (120, 70, 480, 175), ('ffffff', 'fff0c0'), 3124, (1, 2), .8); return s
@key
def bnd_dawn():
    """새벽 창: 묶인 책 한 권이 탁자에, 창밖으로 해가 뜨고, 두 사람이 창가에 나란히"""
    s = Key(3131, sun=(0, -.4), rimdir=(0, -1), rimcol='ffe8b0', rimk=1.5); r = rnd(3132); s.sky([(0, '6c84c8'), (40, 'b0a0d0'), (76, 'fcb894'), (104, 'ffe0a0'), (180, 'fff0c8')])
    [s.paint(s.curve([(x, y, .4), (x + 40, y - 3, 1), (x + 90, y + 1, .4)], 5), c, .8, .2) for x, y, c in ((60, 26, 'ffd8d0'), (190, 40, 'ffe4c0'), (330, 22, 'e8d0e8'), (420, 46, 'fff0d0'), (120, 60, 'fff0c8'))]; s.paint(s.ell(288, 98, 24, 24), 'fffbe4', 1, 1.0); s.halo(288, 98, 160, 'ffe8a0', .5)
    x = 0
    while x < KW: w = r.uniform(12, 26); h = r.uniform(7, 24) + 8 * abs(x - 288) / 288; s.paint(s.rect(x, 112 - h, x + w - 1, 116), 'a87ca0' if r.random() > .4 else 'c090a0'); x += w
    for i, x in enumerate((60, 138, 214, 362, 438, 512)): _tower31(s, x, 114, 36 + 8 * (i % 3), ('8cd0c8', 'fff4ec', '8cb0ec', 'fff0d8', 'f8f4e8', 'f0cc80')[i], TH31[(i + (i > 2)) % 7])
    s.solid(s.Y > 114, ramp('8c6498', 'd090a0', 'ffcca0', 'fff4d0'), 2, tex=.5, texs=(50, 2), seed=3133); s.paint((abs(s.X - 288) < 26 + 5 * np.sin(s.Y)) & (s.Y > 114) & (s.Y < 128), 'fffbe0', .8, .6)
    FR = ramp('3c2018', '7c4a2c', 'b87c48', 'f0bc78'); [s.solid(s.rect(x - 5, 0, x + 5, 130), FR, 3) for x in (96, 192, 384, 480)]; s.solid(s.rect(0, 0, KW, 8), FR, 3); s.solid(s.rect(0, 124, KW, 134), FR, 3)
    s.solid(s.rect(0, 0, 30, 134), ramp('4c2c28', '8c5840', 'c08c60'), 5); s.solid(s.rect(546, 0, KW, 134), ramp('4c2c28', '8c5840', 'c08c60'), 5); s.solid(s.Y > 133, ramp('5c3420', '9c6840', 'dca468', 'ffdca0'), 4, tex=.5, texs=(50, 4), seed=3134)
    [s.paint(s.poly([(x, 134), (x + 78, 134), (x + 78 + (x - 249) * .7, 180), (x + (x - 249) * .7, 180)]), 'fff0c0', .4) for x in (6, 104, 200, 392, 488)]
    taeha(s, 238, 172, 96, pose='back'); hanryeong(s, 338, 172, 102, pose='pocket', wind=.05, flip=True)
    for i in range(12): s.solid(s.rect(214 - i * .5, 176 - i * 2.4, 362 + i * .5, 178.6 - i * 2.4), PP30, 1, line=.25)
    s.solid(s.poly([(208, 149), (368, 149), (356, 143), (220, 143)]), ramp('b0a088', 'ece0c8', 'fffcf0', 'ffffff'), 2); s.solid(s.rect(208, 176, 368, 180), ramp('7c94b8', 'c4d4ec', 'ffffff'), 1)
    for i in range(7): x0 = 246 + i * 14; _yarn31(s, [(x0, 180, 1), (x0, 160, 1), (x0 + (288 - x0) * .06, 145, .8)], TH31[i], 4)
    s.motes(60, (40, 20, 540, 170), ('ffffff', 'fff0c0'), 3135, (1, 2), .6); return s


# ================================================================ 32챕터: 다음 1초
YL32, BR32, ST32 = ramp('a87c10', 'f0c020', 'ffe468', 'fff8c8'), ramp('4c1c14', '94402c', 'cc6c4c', 'f8a880'), ramp('4c463c', '8c8474', 'c4bcaa', 'f4eedc')
def _tape32(s, P, w=8, n=40):
    """노란 선: 까만 빗금"""
    Q = np.array(P, float); t = np.linspace(0, 1, n + 1); L = [tuple((1 - u) ** 2 * Q[0] + 2 * u * (1 - u) * Q[1] + u * u * Q[2]) for u in t]
    s.solid(s.curve([(x, y, 1) for x, y in L], w), YL32, 2, line=.2)
    for (a, b), (c, d) in list(zip(L[:-1], L[1:]))[::2]: s.paint(s.poly([(a + 2, b - w * .5), (c + 2, d - w * .5), (c - 2, d + w * .5), (a - 2, b + w * .5)]), '1c1a20', .95)
def _street32(s, base=112, dim=1.0):
    WL = (('7a3c28', 'b86848', 'e0987c'), ('a89470', 'dccaa4', 'fff4dc'), ('8a4a30', 'c87c58', 'f0ac8c'), ('b8a888', 'ece0c4', 'ffffff')); DR = ('d83a3a', '2f7ac0', '3a9a5a', 'e8b030', '8a4aa0', 'e8703a'); T = np.linspace(0, 1, 7); q = lambda c: _mix(c, '1c2040', 1 - dim)
    for d in (-1, 1):
        X = lambda t: 288 + d * (70 + 250 * t ** 1.6); Y = lambda v, t: base + (v - 112) * (.62 + 1.25 * t ** 1.5)
        for i in range(5, -1, -1):
            a, b = T[i], T[i + 1]; top = 8 + (i % 3) * 8; P = lambda u, v: (X(a + (b - a) * u), Y(v, a + (b - a) * u)); s.solid(s.poly([P(0, top), P(1, top), P(1, 124), P(0, 124)]), ramp(*[q(c) for c in WL[(i + (d > 0)) % 4]]), 3, rim=.3); s.solid(s.poly([P(0, top), P(1, top), P(1, top + 4), P(0, top + 4)]), ramp(q('a89c80'), q('f0e8d0'), q('ffffff')), 1)
            for v in (22, 44, 66):
                for u in (.12, .42, .72): v > top + 6 and (s.paint(s.poly([P(u, v), P(u + .18, v), P(u + .18, v + 15), P(u, v + 15)]), q('fbf6e8')), s.paint(s.poly([P(u + .025, v + 1.4), P(u + .155, v + 1.4), P(u + .155, v + 13.6), P(u + .025, v + 13.6)]), q(('5c88a0', '7ca8bc')[(i + int(u * 10)) % 2])))
            s.paint(s.poly([P(.4, 88), P(.62, 88), P(.62, 124), P(.4, 124)]), q(DR[(i * 2 + (d > 0)) % 6]))
def _crab32(s, x, y, k, m=12, tilt=.10, seed=1):
    """시계탑을 등에 진 돌집게. y는 발끝이 닿는 땅"""
    T = lambda u, v: (x + (u + v * tilt) * k, y - (34 + v) * k); r = rnd(seed)
    for d in (-1, 1):
        for i in (2, 1, 0): a, b, h = 30 + i * 20, 46 + i * 28, 52 - i * 7; s.solid(s.curve([(x + d * 12 * k, y - 34 * k, 1), (x + d * a * k, y - h * k, 1.2), (x + d * b * k, y + (4 - i * 5) * k, .5)], 11 * k), ST32, 4, tex=1.2, texs=(5, 4), seed=seed + i); s.solid(s.ell(x + d * a * k, y - (h - 2) * k, 6.6 * k, 6 * k), ST32, 3, tex=.8, seed=seed + 9 + i)
    s.solid(s.ell(x, y - 30 * k, 27 * k, 14 * k), ramp('4c3c34', '94786c', 'ccac9c', 'f4dccc'), 6, tex=1, texs=(6, 4), seed=seed + 20); [(s.solid(s.curve([(x + d * 8 * k, y - 28 * k, 1), (x + d * 11 * k, y - 17 * k, .8)], 3 * k), ramp('4c3c34', '94786c', 'ccac9c'), 1), s.paint(s.ell(x + d * 11 * k, y - 15 * k, 3.6 * k, 3.6 * k), '14121a'), s.paint(s.ell(x + d * 10 * k, y - 16.4 * k, 1.2 * k, 1.2 * k), 'ffffff')) for d in (-1, 1)]
    s.solid(s.poly([T(-22, -2), T(22, -2), T(19, 92), T(-19, 92)]), BR32, 8, tex=.6, texs=(7, 3), seed=seed + 30); tw = s.poly([T(-22, -2), T(22, -2), T(19, 92), T(-19, 92)]); [s.paint(tw & (np.abs(s.Y - (y - (34 + v) * k)) < .7), '5c2418', .6) for v in range(2, 92, 6)]; [s.paint(s.line([T(u + (v // 6 % 2) * 5, v), T(u + (v // 6 % 2) * 5, v + 6)], 1), '5c2418', .5) for v in range(2, 90, 6) for u in range(-18, 16, 10)]
    [s.solid(s.poly([T(-w, v), T(w, v), T(w, v + 5), T(-w, v + 5)]), ramp('8c7c5c', 'dccca4', 'fff4d8'), 2) for w, v in ((25, 0), (23, 46), (23, 90))]; s.solid(s.poly([T(-24, 95), T(24, 95), T(0, 128)]), ramp('1c2830', '3c5464', '6c8c9c', 'b0ccd4'), 5); s.paint(s.line([T(0, 128), T(0, 138)], 2), 'f0c050', 1, .3)
    [(s.solid(s.poly([T(u, 14), T(u + 9, 14), T(u + 9, 32), T(u + 4.5, 38), T(u, 32)]), ramp('140c14', '2c1c24', '4c343c'), 2)) for u in (-14, 5)]; cx, cy = T(0, 70); R = 16 * k; s.solid(s.ell(cx, cy, R * 1.18, R * 1.18), ramp('6c4c1c', 'b88c3c', 'f0d088'), 3); s.solid(s.ell(cx, cy, R, R), ramp('c8b88c', 'f4ecd4', 'fffdf4', 'ffffff'), 3, line=.1)
    [s.paint(s.line([(cx + R * .78 * np.sin(a), cy - R * .78 * np.cos(a)), (cx + R * .92 * np.sin(a), cy - R * .92 * np.cos(a))], 2), '3c3034') for a in np.arange(12) * np.pi / 6]; ah, am = (4 + m / 60) / 12 * 2 * np.pi, m / 60 * 2 * np.pi; s.paint(s.line([(cx, cy), (cx + R * .48 * np.sin(ah), cy - R * .48 * np.cos(ah))], max(2, int(3.4 * k))), '1c1820'); s.paint(s.line([(cx, cy), (cx + R * .74 * np.sin(am), cy - R * .74 * np.cos(am))], max(2, int(2.4 * k))), '1c1820'); s.paint(s.line([(cx, cy), (cx + R * .84 * np.sin(.12), cy - R * .84 * np.cos(.12))], 1), 'e02c28', 1, .3)
    for d in (-1, 1):
        ex, ey, hx, hy = x + d * 56 * k, y - 66 * k, x + d * 72 * k, y - 104 * k; s.solid(s.curve([(x + d * 18 * k, y - 34 * k, 1), (x + d * 40 * k, y - 48 * k, 1.1), (ex, ey, 1), (hx, hy, .9)], 13 * k), ST32, 5, tex=1.2, texs=(5, 4), seed=seed + 40); s.solid(s.ell(ex, ey, 8 * k, 7.6 * k), ST32, 3, tex=.8, seed=seed + 41)
        C = lambda *q: s.poly([(hx + d * a * k, hy - b * k) for a, b in q]); s.solid(C((-13, -8), (9, -10), (15, 8), (6, 40), (-5, 54), (-3, 30), (-15, 12)), ST32, 6, tex=1.2, texs=(6, 5), seed=seed + 42); s.solid(C((8, -8), (18, 2), (26, 22), (18, 42), (15, 24), (6, 10)), ST32, 4, tex=1.2, texs=(5, 5), seed=seed + 43); [s.paint(C((-2 + i * 1.0, 16 + i * 7), (4 + i, 18 + i * 7), (-1 + i, 21 + i * 7)), 'f8f4e4', .8) for i in range(3)]
def _bricks32(s, n, box, seed=1): r = rnd(seed); [s.solid(s.poly([(x + a * q * np.cos(t) - b * q * np.sin(t), y + a * q * np.sin(t) + b * q * np.cos(t)) for a, b in ((-1, -.5), (1, -.5), (1, .5), (-1, .5))]), BR32, 1) for x, y, q, t in zip(r.uniform(box[0], box[2], n), r.uniform(box[1], box[3], n), r.uniform(2.4, 6, n), r.uniform(0, 3, n))]
def _sky32(s): s.sky([(0, '3c90cc'), (56, '9cd4e8'), (108, 'fff0c4')]); s.halo(300, 40, 300, 'fff0b0', .3); [s.solid(s.ell(x, y, w, h), ramp('c8e0ec', 'ffffff', 'ffffff'), 5, line=0, rim=0) for x, y, w, h in ((150, 20, 40, 7), (176, 14, 26, 9), (428, 26, 34, 6))]
@key
def end_break():
    """16시 12분 1초: 거리 끝에서 시계탑이 다리를 편다. 노란 선 앞의 두 사람"""
    s = Key(3201, sun=(.5, -.7), rimdir=(1, -1), rimcol='fff4c0', rimk=1.0); r = rnd(3202); _sky32(s); _street32(s, 116); m = s.Y > 122; s.tones(m, .5 + .5 * (s.noise(40, 3, 3, seed=3203) - .5) + (s.Y - 122) / 260, ramp('6c5c40', 'b09c70', 'e0d0a0', 'fff4d0'))
    _crab32(s, 292, 134, .92, 12, .12, 3204); _bricks32(s, 26, (170, 14, 420, 118), 3205); s.fog('e8d8b0', 112, 140, .5, 90, 8, 3206, .1); UN = (('8a7a50', 'e0d09c', 'fff8dc'), ('5c7088', 'a8c0d8', 'e0ecf8'), ('8a5450', 'e0a89c', 'ffdcd4'), ('8a7420', 'e8cc60', 'fff4b0'), ('4c7c58', '98cca4', 'd8f4dc'))
    [person(s, x, y, h, ramp(*UN[i % 5]), hair=('6a4434', '2c2830', 'a87c50', 'c8c4bc')[i % 4], flip=i % 2 == 0, arm=(22, 72)) for i, (x, y, h) in enumerate(((112, 150, 40), (138, 146, 36), (166, 142, 32), (420, 142, 32), (446, 147, 37), (474, 151, 41), (84, 156, 46), (502, 157, 47)))]
    _tape32(s, [(-10, 160), (288, 172), (586, 158)], 7, 64); taeha(s, 222, 206, 104, pose='ready', flip=True); hanryeong(s, 356, 206, 112, pose='hand', wind=1.0); s.motes(120, (100, 10, 480, 170), ('fffbe0', 'ffe8a0', 'ffffff'), 3207, (1, 2), .5); return s
@key
def clock32():
    """시계탑을 등에 진 집게. 올려다본 모습. 발치에 우체통과 찻주전자를 진 것들"""
    s = Key(3211, sun=(.5, -.7), rimdir=(1, -1), rimcol='fff4c0', rimk=1.0); r = rnd(3212); _sky32(s); _street32(s, 128, .92); m = s.Y > 140; s.tones(m, .5 + .5 * (s.noise(40, 3, 3, seed=3213) - .5) + (s.Y - 140) / 260, ramp('6c5c40', 'b09c70', 'e0d0a0', 'fff4d0')); s.halo(288, 90, 190, 'fff0b0', .3)
    _crab32(s, 286, 160, 1.12, 13, .10, 3214); _bricks32(s, 30, (120, 40, 470, 160), 3215); CR = ramp('5c3c30', 'b08470', 'e8c0a8', 'fff0e0')
    for x, y, k, kind, d in ((88, 172, 1.0, 'post', 1), (150, 178, .8, 'pot', 1), (438, 178, .8, 'umb', -1), (506, 172, 1.0, 'phone', -1)):
        [s.solid(s.curve([(x + (i * 7 - 7) * k, y - 8 * k, 1), (x + (i * 11 - 13) * k, y - 13 * k, 1), (x + (i * 14 - 16) * k, y, .5)], 3.4 * k), CR, 1) for i in range(3)]; s.solid(s.ell(x + 5 * d * k, y - 8 * k, 15 * k, 7 * k), CR, 3); s.solid(s.poly([(x + d * a * k, y - b * k) for a, b in ((16, 8), (26, 12), (34, 26), (27, 20), (20, 24), (22, 14))]), CR, 2); s.paint(s.ell(x + 15 * d * k, y - 15 * k, 1.8, 1.8), '14121a')
        if kind == 'post': s.solid(s.rect(x - 14 * k, y - 50 * k, x + 8 * k, y - 10 * k), ramp('123c20', '2c7c48', '6cbc80', 'c0ecc8'), 5); s.solid(s.ell(x - 3 * k, y - 50 * k, 14 * k, 6 * k), ramp('123c20', '2c7c48', '6cbc80'), 3); s.paint(s.rect(x - 9 * k, y - 40 * k, x + 3 * k, y - 37 * k), '08140c')
        elif kind == 'pot': s.solid(s.ell(x - 3 * k, y - 22 * k, 17 * k, 14 * k), ramp('98a8c0', 'e8eef8', 'ffffff', 'ffffff'), 5); s.solid(s.ell(x - 3 * k, y - 37 * k, 8 * k, 3 * k), ramp('98a8c0', 'e8eef8', 'ffffff'), 2); s.paint(s.ell(x - 3 * k, y - 41 * k, 2.4 * k, 2.4 * k), '3c78c0'); s.solid(s.curve([(x + 12 * k, y - 22 * k, 1), (x + 22 * k, y - 34 * k, .7)], 5 * k), ramp('98a8c0', 'e8eef8', 'ffffff'), 2); [s.paint(s.ell(x + (i * 7 - 10) * k, y - 22 * k, 2 * k, 2 * k), '3c78c0') for i in range(3)]
        elif kind == 'umb': [s.solid(s.ell(x, y - 14 * k, w * k, 26 * k) & (s.Y < y - 12 * k), ramp(*c), 4) for w, c in ((25, ('6c1410', 'd8402c', 'ff9478')), (15, ('b8a888', 'fff4dc', 'ffffff')), (6, ('6c1410', 'd8402c', 'ff9478')))]
        else: s.solid(s.rect(x - 13 * k, y - 62 * k, x + 13 * k, y - 10 * k), ramp('6c1410', 'd0302c', 'ff7c68', 'ffd0c0'), 4); [s.paint(s.rect(x + (a * 11 - 10) * k, y - (54 - b * 14) * k, x + (a * 11 - 1) * k, y - (43 - b * 14) * k), 'fff4d4', .95, .2) for a in (0, 1) for b in range(3)]; s.solid(s.rect(x - 15 * k, y - 67 * k, x + 15 * k, y - 60 * k), ramp('6c1410', 'd0302c', 'ff7c68'), 2)
    s.fog('e8d8b0', 146, 178, .35, 90, 8, 3216, .1); s.motes(120, (60, 10, 520, 176), ('fffbe0', 'ffe8a0', 'ffffff'), 3217, (1, 2), .5); return s
def _spring32(s, y=96, tx=430, seed=1):
    r = rnd(seed); s.sky([(0, '5cacec'), (56, 'b8e0f8'), (y, 'fff8e8')]); [s.solid(s.ell(x, a, w, h), ramp('d0e4f4', 'ffffff', 'ffffff'), 5, line=0, rim=0) for x, a, w, h in ((90, 22, 46, 8), (124, 15, 30, 10), (300, 30, 40, 6), (520, 18, 34, 7))]; x = -6
    while x < KW: w, h = r.uniform(12, 34), r.uniform(8, 32); s.paint(s.rect(x, y - h, x + w - 1, y), _mix('a8bcd0', 'e8eef4', r.uniform(0, .5))); x += w
    s.solid(s.rect(tx - 17, -6, tx + 17, y + 16), ramp('b8c8dc', 'f0f4fa', 'ffffff', 'ffffff'), 8, rim=.4); [s.paint(s.rect(tx - 17, a, tx + 17, a + 1), 'b8c8dc') for a in range(8, y + 12, 14)]; m = (s.Y > y) & ~s.rect(tx - 17, 0, tx + 17, y + 16); s.tones(m, .56 + .6 * (s.noise(44, 2, 3, seed=seed + 1) - .5), ramp('2c78a8', '5cacd0', 'a8dcec', 'ffffff')); s.solid(s.ell(tx, y + 17, 42, 5), ramp('a89c80', 'e4dcc4', 'ffffff'), 2)
@key
def end_bridge2():
    """1년 뒤의 노란 선. 이쪽의 남색 점퍼와, 넘기 전에 멈춘 하얀 머리. 손에는 리본 묶은 상자"""
    s = Key(3221, sun=(-.4, -.8), rimdir=(-.8, -.4), rimcol='ffffff', rimk=.8); _spring32(s, 84, 92, 3222); s.solid(s.Y > 104, ramp('6c727c', 'a0a6b0', 'ccd0d8', 'ecf0f4'), 5, tex=.5, texs=(40, 3), seed=3223); s.solid(s.rect(0, 100, KW, 108), ramp('a8a498', 'dcd8cc', 'ffffff'), 2); [s.paint(s.rect(x, 78, x + 2, 102), 'a8bccc') for x in range(4, KW, 14)]; s.solid(s.rect(0, 75, KW, 80), ramp('8ca0b0', 'c8d8e4', 'ffffff'), 2); [s.paint(s.poly([(x, 128), (x + 40, 128), (x + 34, 133), (x - 8, 133)]), 'f8f8f0', .9) for x in range(-20, KW, 92)]
    s.halo(222, 72, 100, '5ce0e0', .5); g = ((s.X - 222) / 32) ** 2 + ((s.Y - 66) / 46) ** 2; s.solid(g < 1 + .3 * (s.noise(9, 9, 3, seed=3224) - .5), ramp('040c14', '0c2430', '1c4450', '5cc8d0'), 10, tex=1.4, texs=(8, 12), seed=3225); s.paint(np.abs(g - 1.02) < .09, '8cf4f0', 1, 1.0); [s.paint(s.rect(x, 108, x + 1, 108 + (x * 7) % 18), '9cecec', .8, .4) for x in range(198, 248, 4)]; s.paint(((s.X - 222) / 60) ** 2 + ((s.Y - 118) / 7) ** 2 < 1, '7ca8b8', .7)
    for x0, c in ((452, ('1c4470', '3c78b8', '8cbce8')), (548, ('1c5430', '48a05c', 'a0dcac'))): s.solid(s.rect(x0, 68, x0 + 88, 122), ramp(*c), 4); s.paint(s.rect(x0 + 5, 74, x0 + 83, 96), 'd8ecf4'); [(s.paint(s.ell(x0 + 13 + i * 15, 90, 4, 5), ('5a4030', '2a2a34', '8a6a4a')[i % 3]), s.paint(s.rect(x0 + 16 + i * 15, 84, x0 + 19 + i * 15, 90), '1c1c24')) for i in range(5)]; [s.solid(s.ell(x0 + a, 122, 9, 9), ramp('0c0c10', '24242c', '5c5c68'), 2) for a in (18, 68)]
    person(s, 300, 150, 66, ramp('7c9c10', 'c8e838', 'f0ff9c'), hair='2a2622'); person(s, 152, 152, 68, ramp('24386c', '3c5c9c', '7c9cd4'), hair='6a4a34', flip=True)
    hanryeong(s, 372, 148, 100, pose='pocket', wind=.7); BX = ramp('b0708c', 'f4bcd0', 'ffe8f0', 'ffffff'); s.solid(s.rect(392, 100, 414, 118), BX, 3); s.paint(s.rect(401.6, 100, 404.4, 118), 'd83c50'); s.paint(s.rect(392, 107.6, 414, 110), 'd83c50'); [s.solid(s.ell(403 + d * 4, 98, 4, 2.6), ramp('8c1c2c', 'd83c50', 'ff94a0'), 1) for d in (-1, 1)]
    _tape32(s, [(-10, 146), (288, 158), (586, 142)], 8, 64); [(s.solid(s.rect(x - 3, 134, x + 3, 172), ramp('9c3c10', 'f07830', 'ffb888'), 2), s.solid(s.rect(x - 11, 170, x + 11, 176), ramp('7c2c08', 'd05c20', 'ff9c68'), 2), s.paint(s.rect(x - 3, 150, x + 3, 156), 'ffffff')) for x in (120, 490)]; taeha(s, 262, 214, 122, pose='low'); s.motes(70, (0, 0, KW, 150), ('ffffff', 'fff0b0'), 3226, (1, 2), .5); return s
@key
def end_van():
    """승합차 뒷문에 나란히 걸터앉은 두 사람. 볕에 널어놓은 신발 4짝, 가운데의 과자 상자"""
    s = Key(3231, sun=(.3, -.9), rimdir=(.4, -1), rimcol='fffbe8', rimk=1.3); _spring32(s, 82, 214, 3232); r = rnd(3233); m = s.Y > 116; s.tones(m, .55 + .5 * (s.noise(40, 3, 3, seed=3234) - .5), ramp('8c8878', 'c8c4b4', 'ece8dc', 'ffffff')); s.solid(s.rect(0, 108, KW, 118), ramp('6c9440', 'a4cc60', 'd8f09c'), 3, tex=1, seed=3235)
    for x, w, h in ((96, 40, 17), (152, 30, 12), (300, 26, 10), (430, 34, 13), (486, 40, 18)): s.solid(((s.X - x) / w) ** 2 + ((s.Y - 112) / h) ** 2 < 1 + .7 * (s.noise(5, 4, 3, seed=int(3240 + x)) - .5), ramp('8c6c10', 'd8a818', 'fcdc38', 'fff4a0'), 4, tex=2.4, texs=(3, 3), seed=int(3250 + x)); s.paint((((s.X - x) / w) ** 2 + ((s.Y - 108) / h) ** 2 < .9) & (s.noise(7, 3, 2, seed=int(3260 + x)) > .62) & (s.Y < 106), 'ffffff', .95)
    for x, n in (): [s.paint(s.ell(a, b, 2.2, 1.8), ('f4c820', 'ffe450', 'e8b018', 'ffffff')[int(r.integers(4))]) for a, b in zip(r.normal(x, 24, n * 2), 110 - np.abs(r.normal(0, 12, n * 2)))]
    s.halo(300, 40, 330, 'fff8dc', .3); [s.solid(s.poly([(x + a * d, 130 + b) for a, b in ((-7, -3), (0, -3), (3, 2), (9, 5), (9, 9), (-8, 9))]), ramp(*c), 2) for x, d, c in ((252, 1, ('24304c', '4c5c84', '9cacd0')), (272, 1, ('24304c', '4c5c84', '9cacd0')), (299, 1, ('08080c', '24242c', '6c6c7c')), (320, 1, ('08080c', '24242c', '6c6c7c')))]; s.paint(s.poly([(230, 142), (370, 142), (376, 145), (226, 145)]), '8c8878', .4)
    DK = ramp('0c1018', '1c2430', '34404c', '6c7c8c'); s.solid(s.poly([(0, 0), (KW, 0), (KW, 180), (516, 180), (506, 20), (498, 12), (78, 12), (70, 20), (60, 180), (0, 180)]) & ~s.poly([(78, 13), (498, 13), (506, 20), (514, 160), (62, 160), (70, 20)]), DK, 7); s.solid(s.poly([(56, 158), (520, 158), (548, 180), (28, 180)]), ramp('1c222c', '38424e', '5c6874', '98a8b4'), 4, tex=.4, texs=(30, 2), seed=3236); [s.paint(s.line([(56 + i * 42, 159), (30 + i * 47, 180)], 1), '1c222c', .7) for i in range(12)]
    for x, c in ((26, 'e8743a'), (548, 'f0c020')): s.solid(s.rect(x - 14, 60, x + 14, 86), ramp(_mix(c, '000000', .5), _mix(c, '000000', .15), c), 3); s.paint(s.rect(x - 14, 71, x + 14, 74), 'f4f4f0', .7)
    for x, who, h, body, hair, q in ((214, 'taeha', 112, NAVY, GREEN, 1.0), (362, 'hanryeong', 122, COAT, WHITE, 1.04)):
        k = h / 100; P = lambda *p: s.poly([(x + a * k, 176 - b * k) for a, b in p]); s.solid(P((-22, 0), (22, 0), (24, 14), (20, 60), (12, 72), (-12, 72), (-20, 60), (-24, 14)), body, 9, tex=1.2, seed=3 if who == 'taeha' else 5); who == 'taeha' and s.paint(P((-18, 50), (18, 50), (18, 54), (-18, 54)), 'dce6f4', .85); [s.solid(P((d * 19, 58), (d * 24, 40), (d * 25, 12), (d * 17, 12), (d * 16, 44)), body, 4) for d in (-1, 1)]; s.solid(P((-6, 70), (6, 70), (6, 79), (-6, 79)), SKIN if who == 'taeha' else body, 2, rim=0)
        s.solid(s.ell(x, 176 - 87 * k, 12.4 * k, 13.4 * k) | P((-11, 82), (-10, 72), (-4, 77), (0, 71), (4, 77), (10, 72), (11, 82)) | (P((-3, 99), (1, 104), (6, 99)) if who == 'taeha' else P((10, 86), (16, 80), (9, 77))), hair, 5, tex=1.8, texs=(3, 6), seed=8, base=.6)
    BX = ramp('b0708c', 'f4bcd0', 'ffe8f0', 'ffffff'); s.solid(s.poly([(264, 156), (312, 156), (318, 174), (258, 174)]), BX, 3); s.solid(s.poly([(266, 150), (310, 150), (313, 164), (263, 164)]), ramp('b88c50', 'f0d49c', 'fff4d8', 'ffffff'), 3, tex=.8, texs=(14, 1.6), seed=3237); [s.solid(s.ell(276 + i * 12, 148, 4.4, 4), ramp('8c1c20', 'e03c40', 'ff9c94'), 2) for i in range(3)]; s.solid(s.curve([(300, 172, 1), (322, 176, .8), (330, 170, .5)], 3), ramp('8c1c2c', 'd83c50', 'ff94a0'), 1)
    [(s.solid(s.ell(x, 168, 9, 4), ramp('6c7c8c', 'c8d4e0', 'ffffff'), 2), s.paint(s.ell(x, 167, 7, 2.4), 'e8d4a0'), [s.paint(s.ell(x + 2 * np.sin(i), 160 - i * 6, 2.4 + i * .8, 2), 'ffffff', .4 - i * .09) for i in range(4)]) for x in (150, 432)]; s.motes(90, (70, 14, 506, 156), ('ffffff', 'fff0b0', 'ffe470'), 3238, (1, 2), .5); return s

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[2:] or list(K): K[n]().finish(os.path.join(out, n + '.png')); print('ok', n)
if __name__ == '__main__': main()
