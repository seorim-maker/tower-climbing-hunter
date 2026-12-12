import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Scene, W, H, VX, VY
from pxlib import hexc
OUT = sys.argv[1]; ONLY = sys.argv[2:]
S = {}
def scene(f): S[f.__name__] = f; return f

# 시간대 원칙 (유림): 장마다 색을 통일한다
#  첫 만남·망원시장·사흘·그 후: 3월 초 서울 (낮 march / 밤 marchnight / 마지막 옥상만 저녁 marchdusk)
#  61층 소금 정원: 해 없는 흰 낮 salt61
#  74층 끝없는 집: 꺼져 가는 전등과 보랏빛 눈꺼풀 dream74

def bare_tree(s, x, base, h, seed=0, col='5a4a44'):
    r = np.random.default_rng(seed)
    s.fill(s.rect(x - 1, base - h, x + 1, base), hexc(col))
    for k in range(7):
        y = base - h * (.35 + .6 * r.random()); dx = r.choice([-1, 1]) * r.integers(5, 14)
        s.fill(s.line([(x, y), (x + dx, y - r.integers(4, 10))]), hexc(col), .9)

def counter(s, x0, x1, y, h=12, col='8a6448', top='e8d8c0'):
    s.fill(s.rect(x0, y, x1, y + h), hexc(col)); s.fill(s.rect(x0, y - 2, x1, y + 1), hexc(top))

def steam(s, x, y, n=5, k=.35):
    for i in range(n): s.fill(s.disc(x + (i % 2) * 2 - 1, y - i * 3, 2 + i * .5), hexc('ffffff'), k, lit=False)

def screens(s, xs, y0, y1, col='4d63ac'):
    for x0, x1 in xs:
        s.fill(s.rect(x0 - 1, y0 - 1, x1 + 1, y1 + 1), hexc('1a1e2a'))
        s.glowfill(s.rect(x0, y0, x1, y1), hexc(col) * .9, .6)
        for k in range(3): s.fill(s.rect(x0 + 2, y0 + 2 + k * 3, x0 + 2 + (x1 - x0 - 4) * (.4 + .2 * k), y0 + 3 + k * 3), hexc('d8e4ff'), .7, lit=False)

def chairs(s, n, y, x0, x1, col='3a3a4a'):
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n
        s.fill(s.rect(x - 3, y, x + 3, y + 3), hexc(col)); s.fill(s.rect(x - 3, y - 5, x - 1, y), hexc(col))

def salt_statue(s, x, base, sc=1.0, col='f4f2f8', shade='c8c4dc'):
    b = s.poly([(x - 3 * sc, base), (x - 2.4 * sc, base - 8 * sc), (x - 1.2 * sc, base - 10 * sc), (x, base - 12 * sc), (x + 1.2 * sc, base - 10 * sc), (x + 2.4 * sc, base - 8 * sc), (x + 3 * sc, base)])
    s.fill(b | s.disc(x, base - 13 * sc, 1.8 * sc), hexc(col)); s.fill((b | s.disc(x, base - 13 * sc, 1.8 * sc)) & (s.X > x), hexc(shade))

def door(s, x, y0, y1, w, col='4a3a2a', knob=True, glow=None):
    s.fill(s.rect(x - w / 2 - 1, y0 - 1, x + w / 2 + 1, y1), hexc('2a2018'))
    s.fill(s.rect(x - w / 2, y0, x + w / 2, y1), hexc(col))
    if glow: s.glowfill(s.rect(x - w / 2, y1 - 1, x + w / 2, y1), hexc(glow), .8)
    if knob: s.fill(s.rect(x + w / 2 - 3, (y0 + y1) / 2, x + w / 2 - 2, (y0 + y1) / 2 + 1), hexc('d8b860'))

def eyelid(s, cx, cy, rx, ry, open_=0.0):
    m = ((s.X - cx) / rx) ** 2 + ((s.Y - cy) / ry) ** 2 <= 1
    s.fill(m, hexc('3a1a3c'), lit=False)
    s.fill(m & (s.Y > cy - ry * .1), hexc('2a1030'), lit=False)
    lid = np.abs(s.Y - (cy + 1.5 * np.sqrt(np.clip(1 - ((s.X - cx) / rx) ** 2, 0, 1)))) < 1.2
    s.fill(lid & (np.abs(s.X - cx) < rx * .95), hexc('120616'), lit=False)
    for k in range(-9, 10):  # lashes
        x = cx + k * rx / 10; y = cy + 1.5 * np.sqrt(max(0, 1 - (k / 10) ** 2))
        s.fill(s.line([(x, y), (x + k * .4, y + 5)]), hexc('120616'), .9, lit=False)
    if open_ > 0:
        sl = (np.abs(s.Y - cy - 1) < open_) & (np.abs(s.X - cx) < rx * .5)
        s.glowfill(sl, hexc('f0e0ff'), .8)

# ===== 서울 3월 낮 =====
@scene
def sikdang():
    s = Scene('march', 3); s.t = dict(s.t, wall='f0e4cc', wall2='d8c4a4', floor='a88464', trim='8a4a3a')
    s.room(bx0=110, bx1=300, windows=0, floor_kind='tiles')
    counter(s, 130, 280, 58, 14, '8a5a3a', 'e8d8b8')
    for i, t in enumerate(['국밥', '백반', '제육', '김치찌개']):
        x = 140 + i * 34; s.fill(s.rect(x, 18, x + 28, 28), hexc('fff8e8')); s.fill(s.rect(x + 3, 21, x + 25, 25) & (s.X.astype(int) % 4 < 3), hexc('3a2a2a'), .8)
    for x in (150, 205, 260): s.pendant(x, 10, r=40, k=.7)
    s.fill(s.rect(176, 48, 194, 58), hexc('3a3a40')); s.fill(s.rect(178, 46, 192, 48), hexc('5a5a60')); steam(s, 185, 42, 6, .4)  # 솥
    s.fill(s.rect(214, 52, 222, 58), hexc('f8f4ec')); s.fill(s.rect(226, 52, 234, 58), hexc('f8f4ec'))  # 그릇
    for x in (30, 380):  # 테이블
        s.fill(s.rect(x - 24, 78, x + 24, 82), hexc('b08458')); s.fill(s.rect(x - 22, 82, x - 20, 96) | s.rect(x + 20, 82, x + 22, 96), hexc('6a4a30'))
        chairs(s, 2, 88, x - 30, x + 30, '8a3a2a')
    s.fill(s.rect(40, 20, 80, 50), hexc('e8f0f8'), lit=False); s.fill(s.rect(40, 34, 80, 35) | s.rect(59, 20, 61, 50), hexc('8a6a50'))  # 창
    s.fill(s.rect(40, 50, 80, 52), hexc('8a6a50'))
    s.lamps.append((60, 34, 50, hexc('fff4e0'), .4))
    return s

@scene
def bridge():
    s = Scene('march', 5); s.sky(horizon=60); s.skyline(60, 36, 21, .6, 'b1', .1, wins=0, roofs=False)
    s.fill(s.rect(0, 60, W, H), s.vgrad([(60, hexc('7a94b0')), (H, hexc('4a6684'))]), lit=False)
    s.fill(s.rect(0, 60, W, H) & (s.noise(14, 1.2, 2, seed=3) > .62) & (s.Y.astype(int) % 2 == 0), hexc('c8d8e8'), .5, lit=False)
    deck = s.rect(0, 50, W, 55); s.fill(deck, hexc('8a8e9a'))
    for k in range(5):  # 아치
        cx = 40 + k * 82
        arch = (np.abs(np.hypot((s.X - cx) / 1.6, (s.Y - 72) * 1.0) - 26) < 1.4) & (s.Y < 66) & (s.Y > 48)
        s.fill(arch, hexc('6a7a9a'))
        s.fill(s.rect(cx + 40, 55, cx + 44, 80), hexc('7a7e8a'))
    s.fill(s.rect(0, 47, W, 48), hexc('c8ccd4')); s.fill(s.rect(0, 47, W, 50) & (s.X.astype(int) % 6 == 0), hexc('9a9ea8'))
    for x in (110, 150, 300):  # 차
        s.fill(s.rect(x, 44, x + 12, 49), hexc(['e8e8e8', '3a3a4a', '4d63ac'][x % 3])); s.fill(s.rect(x + 2, 42, x + 9, 45), hexc('9ab0c8'))
    s.fill(s.rect(214, 43, 228, 49), hexc('1a1e2a')); s.fill(s.rect(216, 41, 226, 44), hexc('5a6a88'))  # 관용차
    s.glowfill(s.rect(214, 45, 216, 46), hexc('ff4a4a'), .6); s.glowfill(s.rect(226, 45, 228, 46), hexc('4a7aff'), .6)
    return s

@scene
def bureau_front():
    s = Scene('march', 7); s.sky(); s.skyline(70, 44, 9, .6, 'b1', .05, roofs=False)
    b = s.rect(110, 8, 300, 82); s.fill(b, hexc('d8dce4'))
    s.fill(b & (s.X.astype(int) % 8 < 6) & (s.Y.astype(int) % 7 < 5), hexc('8aa4c8'))
    s.fill(b & (s.X.astype(int) % 8 < 6) & (s.Y.astype(int) % 7 < 5) & (s.noise(3, 2, 1, seed=2) > .6), hexc('c8dcf0'), .8)
    s.fill(s.rect(170, 62, 240, 82), hexc('3a4a6a')); s.fill(s.rect(172, 64, 238, 82), hexc('9ab4d4'), lit=False)
    s.fill(s.rect(150, 56, 260, 60), hexc('4d63ac')); s.fill(s.rect(176, 57, 234, 59), hexc('ffffff'), lit=False)
    for x in (130, 280):  # 깃대
        s.fill(s.rect(x, 20, x + 1, 82), hexc('c8c8d0')); s.fill(s.rect(x + 1, 20, x + 14, 28), hexc('f4f4f8')); s.fill(s.disc(x + 7, 24, 2), hexc('c83a3a'))
    s.ground(82); s.fill(s.rect(0, 82, W, 84), hexc('c8c4c0'))
    bare_tree(s, 50, 90, 30, 1); bare_tree(s, 360, 90, 34, 2)
    s.people([(200, 98, 1.2), (214, 99, 1.3), (80, 96, 1.0), (330, 97, 1.1)], col='2a2e3e')
    for x in (60, 90, 320, 350): s.fill(s.rect(x, 88, x + 6, 94), hexc('2a2e3a')); s.fill(s.rect(x + 2, 86, x + 4, 88), hexc('5a6070'))  # 카메라
    return s

@scene
def bureau_room():
    s = Scene('march', 9); s.room(windows=3, win_kind='rect', win_y=(16, 50), floor_kind='tiles'); s.t = dict(s.t, floor='9a9eac')
    s.fill(s.rect(150, 62, 260, 70), hexc('e8e8ee')); s.fill(s.rect(150, 60, 260, 62), hexc('ffffff'))
    chairs(s, 4, 72, 150, 260, '2a3a6a')
    screens(s, [(12, 60)], 20, 46)
    s.fill(s.rect(330, 54, 352, 80), hexc('4a6a4a')); s.fill(s.disc(341, 50, 8), hexc('5a8a5a'))
    s.fill(s.rect(176, 12, 234, 15), hexc('f8f8ff'), lit=False)
    return s

@scene
def bureau_lobby():
    s = Scene('march', 11); s.room(bx0=90, by0=6, bx1=320, by1=74, windows=5, win_kind='rect', win_y=(10, 66), floor_kind='tiles'); s.t = dict(s.t, floor='c8c8d0')
    s.fill(s.rect(170, 60, 240, 74), hexc('4d63ac')); s.fill(s.rect(170, 58, 240, 60), hexc('e8ecf8'))
    s.fill(s.rect(190, 30, 220, 40), hexc('4d63ac')); s.fill(s.rect(193, 33, 217, 37) & (s.X.astype(int) % 3 < 2), hexc('ffffff'), lit=False)
    s.people([(140, 96, 1.6), (156, 94, 1.4), (270, 95, 1.5), (190, 82, .9), (228, 82, .9)], col='3a3e50')
    return s

@scene
def market_day():
    s = Scene('march', 13); s.street(wins=.3, signs=['c83a3a', '4d63ac', 'e8a040', '3a8a5a'], awnings=['c83a3a', '4d63ac', 'e8a040', '3a8a5a'])
    s.fill(s.rect(150, 30, 260, 34), hexc('6a6a7a'))  # 아케이드 지붕
    s.fill(s.poly([(150, 30), (260, 30), (300, 0), (110, 0)]) & (s.X.astype(int) % 10 < 1), hexc('8a8a9a'), .6)
    for x, c in [(60, 'e8a040'), (90, 'c83a3a'), (330, '3a8a5a'), (360, 'e8d040')]:  # 좌판
        s.fill(s.rect(x - 14, 86, x + 14, 90), hexc('8a6a4a')); s.fill(s.rect(x - 12, 82, x + 12, 86) & (s.noise(1, 1, 1, seed=x) > .4), hexc(c))
    s.people([(120, 100, 1.4), (138, 98, 1.2), (280, 99, 1.3), (190, 84, .8), (220, 86, .9), (250, 92, 1.1)], col='3a3440')
    return s

@scene
def market_rift():
    s = Scene('march', 15); s.t = dict(s.t, amb=.8); s.street(wins=.1, signs=['c83a3a', '4d63ac', 'e8a040'], awnings=['c83a3a', '4d63ac', 'e8a040'])
    crack = s.poly([(205, 30), (212, 44), (208, 52), (216, 66), (204, 82), (196, 66), (202, 52), (198, 42)])
    s.fill(crack, hexc('0a0410'), lit=False)
    s.fill(crack & (s.noise(1, 3, 2, seed=5) > .55), hexc('3a0a20'), lit=False)
    s.lamps.append((205, 56, 120, hexc('ff3a3a'), .9))
    edge = crack & ~(np.roll(crack, 1, 1) & np.roll(crack, -1, 1))
    s.glowfill(edge, hexc('ff5a5a'), 1.0)
    for i in range(18):  # 떠다니는 잔해
        r = np.random.default_rng(i); x = 205 + r.normal(0, 40); y = 56 + r.normal(0, 20)
        s.fill(s.rect(x, y, x + 2, y + 1), hexc('2a1a20'))
    s.people([(100, 100, 1.4), (320, 99, 1.3)], col='1a1418')
    return s

@scene
def ops_room():
    s = Scene('marchnight', 17); s.room(windows=0, floor_kind='tiles'); s.t = dict(s.t, floor='2a2e3e')
    screens(s, [(126, 176), (182, 232), (238, 288)], 16, 44, '2a4a8a')
    s.glowfill(s.rect(200, 22, 214, 36) & (np.hypot(s.X - 207, s.Y - 29) < 6), hexc('ff5a5a'), .6)
    s.fill(s.rect(150, 62, 260, 70), hexc('3a3e52')); s.glowfill(s.rect(156, 62, 254, 63), hexc('6a8ad8'), .4)
    chairs(s, 4, 74, 150, 260, '1a1e2a')
    s.lamps.append((205, 30, 120, hexc('6a8ad8'), .8)); s.pendant(205, 50, r=60, k=.6)
    return s

@scene
def home_night():
    s = Scene('marchnight', 19); s.t = dict(s.t, wall='6a5a50', wall2='5a4a42', floor='6a4a36'); s.room(windows=1, win_kind='rect', win_y=(18, 50), floor_kind='planks')
    s.fill(s.rect(20, 76, 120, 94), hexc('c8a888')); s.fill(s.rect(20, 72, 120, 78), hexc('e8dcc8'))  # 이불
    s.fill(s.rect(150, 66, 220, 72), hexc('8a6a50')); s.fill(s.rect(154, 72, 158, 80) | s.rect(212, 72, 216, 80), hexc('6a4a30'))  # 밥상
    s.fill(s.rect(176, 62, 184, 66), hexc('f8f4ec')); steam(s, 180, 58, 3, .3)
    s.fill(s.rect(300, 30, 340, 70), hexc('8a6a50')); s.fill(s.rect(304, 34, 336, 66) & (s.Y.astype(int) % 8 < 6), hexc('a88a6a'))  # 서랍장
    s.fill(s.rect(310, 22, 330, 30), hexc('1a1418')); s.fill(s.rect(312, 24, 328, 28), hexc('d8c8a8'))  # 액자 (아빠)
    s.glowfill(s.rect(262, 54, 266, 58), s.C('lamp'), 1.0); s.lamps.append((264, 56, 70, s.C('lamp'), 1.0))
    return s

@scene
def dorm_night():
    s = Scene('marchnight', 21); s.t = dict(s.t, wall='4a4e62', wall2='3a3e52', floor='4a4a58'); s.room(windows=2, win_kind='rect', win_y=(14, 56), floor_kind='tiles')
    s.fill(s.rect(300, 74, 400, 92), hexc('3a3e52')); s.fill(s.rect(300, 70, 400, 76), hexc('d8dce8'))  # 침대
    s.fill(s.rect(30, 66, 90, 72), hexc('5a5e70')); s.fill(s.rect(52, 58, 66, 66), hexc('f8f4ec'))  # 책상과 공책
    s.fill(s.rect(54, 60, 64, 61) | s.rect(54, 62, 62, 63), hexc('3a3a4a'))
    s.glowfill(s.rect(80, 58, 82, 66), hexc('ffe0a0'), 1.0); s.lamps.append((81, 60, 50, hexc('ffe0a0'), .9))
    return s

@scene
def warp_hall():
    s = Scene('march', 23); s.t = dict(s.t, wall='c8ccd8', wall2='a8acbc', floor='8a8e9c', ceil='e8ecf4', amb=.86)
    s.room(bx0=80, by0=4, bx1=330, by1=76, windows=0, floor_kind='tiles')
    for r_, k in [(36, .25), (30, .5), (24, .8)]:
        m = ((((s.X - VX) / r_) ** 2 + ((s.Y - 44) / (r_ * 1.15)) ** 2) <= 1) & (s.Y < 76)
        s.glowfill(m, hexc('6a8aff') * (.4 + k * .6), .5 * k)
    ring = ((((s.X - VX) / 38) ** 2 + ((s.Y - 44) / 44) ** 2) <= 1) & ((((s.X - VX) / 34) ** 2 + ((s.Y - 44) / 40) ** 2) > 1) & (s.Y < 77)
    s.fill(ring, hexc('3a3e52'))
    sp = (np.sin(np.arctan2(s.Y - 44, s.X - VX) * 3 + np.hypot(s.X - VX, s.Y - 44) * .35) > .6) & ((((s.X - VX) / 32) ** 2 + ((s.Y - 44) / 38) ** 2) <= 1) & (s.Y < 76)
    s.glowfill(sp, hexc('d0e0ff'), .7); s.lamps.append((VX, 44, 120, hexc('7a9aff'), .9))
    s.fill(s.rect(130, 76, 280, 78), hexc('f4d040'), .8)  # 안전선
    s.people([(150, 98, 1.5), (166, 96, 1.3), (256, 97, 1.4), (190, 86, 1.0)], col='2a2e40')
    return s

# ===== 61층 소금 정원 (해 없는 흰 낮) =====
@scene
def salt_plain():
    s = Scene('salt61', 31); s.sky(cloud_y=(20, 40)); s.ground(58, 'ground')
    s.fill(s.rect(0, 58, W, H) & (s.noise(10, 1.5, 3, seed=2) > .56), hexc('d8d6e6'), .8)
    s.fill(s.rect(0, 58, W, H) & (np.abs(((s.X - VX) / np.maximum(s.Y - 50, 1)) % 3 - 1.5) < .05), hexc('c8c4dc'), .5)
    r = np.random.default_rng(4)
    for _ in range(26):
        x = r.integers(0, W); base = r.integers(60, 100); sc = .4 + (base - 58) / 30
        salt_statue(s, x, base, sc)
    s.fill(s.rect(0, 57, W, 58), hexc('b8b4d0'))
    return s

@scene
def salt_garden():
    s = Scene('salt61', 33); s.sky(cloud_y=(18, 36)); s.ground(66)
    for x in range(0, W, 5):  # 소금 장미 울타리
        if 180 < x < 230: continue
        h = 8 + (x * 7 % 5)
        s.fill(s.rect(x, 66 - h, x + 4, 68), hexc('f4f2f8')); s.fill(s.disc(x + 2, 66 - h, 2.2), hexc('ffffff')); s.fill(s.disc(x + 2.5, 66 - h + .5, 1), hexc('c8c4dc'))
    hut = s.poly([(290, 60), (290, 40), (310, 28), (330, 40), (330, 60)]); s.fill(hut, hexc('b8a890')); s.fill(s.poly([(286, 41), (310, 24), (334, 41)]), hexc('8a7a64'))
    s.fill(s.rect(306, 48, 314, 60), hexc('5a4a3a')); s.fill(s.rect(320, 22, 324, 32), hexc('8a7a64')); steam(s, 322, 18, 5, .45)
    s.fill(s.poly([(195, 66), (215, 66), (250, H), (160, H)]), hexc('d8d4e4'))
    w = s.rect(194, 56, 216, 66); s.fill(w, hexc('a8a4bc')); s.fill(w & (s.Y.astype(int) % 3 == 0), hexc('8a86a4'))
    for i in range(10): s.fill(s.disc(205 + np.sin(i) * 2, 52 - i * 5, 3 + i * .6), hexc('ffffff'), .5, lit=False)  # 하늘로 오르는 김
    salt_statue(s, 80, 92, 2.2); salt_statue(s, 120, 84, 1.5); salt_statue(s, 360, 94, 2.4)
    return s

@scene
def salt_hut():
    s = Scene('salt61', 35); s.room(windows=1, win_kind='rect', win_y=(20, 44), floor_kind='planks'); s.t = dict(s.t, amb=.8)
    s.fill(s.rect(170, 44, 240, 72), hexc('6a5a4a')); s.fill(s.rect(180, 54, 230, 72), hexc('1a1410'))  # 화덕
    s.glowfill(s.rect(186, 64, 224, 72) & (s.noise(2, 1, 2, seed=1) > .4), hexc('ffb060'), 1.0); s.lamps.append((205, 66, 90, hexc('ffa050'), 1.2))
    s.fill(s.rect(194, 56, 216, 62), hexc('3a3a3a')); steam(s, 205, 52, 6, .5)
    s.fill(s.rect(80, 60, 100, 80), hexc('7a5a40')); s.fill(s.rect(80, 50, 84, 60), hexc('7a5a40'))  # 의자
    s.people([(92, 70, 1.6)], col='4a3a30'); s.fill(s.disc(92, 55, 2.2), hexc('f4f2f8'))  # 노인과 흰 수염
    for x in (300, 320, 340): s.fill(s.rect(x, 40, x + 10, 52), hexc('e8e6f0')); s.fill(s.rect(x + 2, 38, x + 8, 40), hexc('8a7a64'))  # 소금 단지
    return s

@scene
def salt_well():
    s = Scene('salt61', 37); s.sky(cloud_y=(14, 30)); s.ground(70)
    s.fill(s.rect(0, 70, W, H) & (s.noise(8, 2, 2, seed=9) > .58), hexc('d8d6e6'))
    rim = ((((s.X - VX) / 46) ** 2 + ((s.Y - 78) / 12) ** 2) <= 1); s.fill(rim, hexc('8a86a4'))
    s.fill(rim & (s.noise(2, 1, 1, seed=3) > .5), hexc('a8a4bc'))
    hole = ((((s.X - VX) / 38) ** 2 + ((s.Y - 77) / 8) ** 2) <= 1); s.fill(hole, hexc('0e0a1a'), lit=False)
    s.fill(s.rect(VX - 44, 78, VX + 44, 92) & ~(((((s.X - VX) / 46) ** 2 + ((s.Y - 92) / 8) ** 2) > 1) & (s.Y > 88)), hexc('9a96b0'))
    for i in range(16): s.fill(s.disc(VX + np.sin(i * .7) * 4, 70 - i * 4.4, 5 + i * .9), hexc('ffffff'), .38, lit=False)
    s.fill(s.rect(VX - 1, 2, VX + 1, 70), hexc('ffffff'), .25, lit=False)
    salt_statue(s, 70, 98, 2.6); salt_statue(s, 340, 100, 2.8); salt_statue(s, 110, 88, 1.6)
    s.fill(s.line([(VX + 30, 74), (VX + 60, 96)], 1), hexc('c8a060'), .9)  # 밧줄
    return s

# ===== 사흘 (3월 7일~9일) =====
@scene
def press_hall():
    s = Scene('march', 41); s.t = dict(s.t, wall='3a4a7a', wall2='2e3c66', floor='4a4e5e', ceil='2a3050', amb=.8)
    s.room(windows=0, floor_kind='carpet')
    s.fill(s.rect(150, 52, 260, 70), hexc('e8ecf8')); s.fill(s.rect(150, 52, 260, 54), hexc('4d63ac'))
    s.fill(s.rect(140, 18, 270, 44), hexc('4d63ac')); s.fill(s.rect(150, 26, 260, 34) & (s.X.astype(int) % 4 < 3), hexc('ffffff'), lit=False)
    chairs(s, 2, 46, 180, 230, '1a1e2a')
    for i in range(14): s.fill(s.rect(20 + i * 28, 84, 26 + i * 28, 92), hexc('1a1a22')); s.fill(s.rect(22 + i * 28, 82, 24 + i * 28, 84), hexc('3a3a44'))
    for x, y in [(60, 70), (330, 64), (110, 76), (280, 74), (380, 80)]: s.glowfill(s.disc(x, y, 1.5), hexc('ffffff'), 1.4)
    s.pendant(150, 6, r=60, k=.9); s.pendant(260, 6, r=60, k=.9)
    s.people([(40, 100, 1.4), (80, 102, 1.5), (340, 101, 1.4), (380, 100, 1.5)], col='12141e')
    return s

@scene
def memorial():
    s = Scene('march', 43); s.t = dict(s.t, wall='e4e0d6', wall2='ccc6b8', floor='a8a49c'); s.room(windows=1, win_kind='rect', win_y=(14, 40), floor_kind='tiles')
    for side in (-1, 1):
        for k in range(6):
            x0 = 10 + k * 17 if side < 0 else W - 26 - k * 17
            for j in range(5):
                y = 18 + j * 12 + k * 1.2
                s.fill(s.rect(x0, y, x0 + 14, y + 10), hexc('b8c4d0'), .9)
                s.fill(s.rect(x0 + 2, y + 2, x0 + 12, y + 8), hexc('e8eef4'), lit=False)
                if (j + k) % 3 == 0: s.fill(s.disc(x0 + 7, y + 6, 1.5), hexc(['f4e070', 'f4a0b0', 'ffffff'][j % 3]))
    s.fill(s.rect(180, 58, 230, 64), hexc('8a7a6a')); s.fill(s.rect(192, 52, 218, 58), hexc('f4f0e4')); s.fill(s.disc(205, 55, 2), hexc('f4e070'))
    return s

@scene
def cafe():
    s = Scene('march', 45); s.t = dict(s.t, wall='e8dcc8', wall2='cfbea4', floor='8a6a50', trim='4a3a2e'); s.room(windows=2, win_kind='rect', win_y=(14, 52), floor_kind='planks')
    counter(s, 300, 400, 64, 22, '4a3a2e', 'c8b498')
    s.fill(s.rect(330, 52, 346, 64), hexc('3a3a3a')); steam(s, 338, 48, 4, .4)
    for x in (60, 160, 250):
        s.fill(s.disc(x, 78, 12) & (np.abs(s.Y - 78) < 2), hexc('f0e8dc')); s.fill(s.rect(x - 1, 79, x + 1, 94), hexc('3a3a3a'))
        s.fill(s.rect(x - 4, 74, x - 1, 78), hexc('f8f4ec')); s.fill(s.rect(x + 2, 74, x + 5, 78), hexc('f8f4ec'))
    s.pendant(120, 8, r=40); s.pendant(290, 8, r=40)
    return s

@scene
def vip_dining():
    s = Scene('marchnight', 47); s.t = dict(s.t, wall='5a3a3a', wall2='4a2e2e', floor='3a2a2a', trim='c8a048', amb=.7)
    s.room(windows=3, win_kind='rect', win_y=(14, 50), floor_kind='carpet')
    s.fill(s.poly([(110, 74), (300, 74), (330, 90), (80, 90)]), hexc('f4f0e8')); s.fill(s.rect(80, 90, 330, 94), hexc('c8c0b0'))
    for i in range(6):
        x = 120 + i * 34; s.fill(s.disc(x, 80, 3.5), hexc('ffffff')); s.fill(s.disc(x, 80, 2), hexc('c84a3a') if i % 2 else hexc('e8c060'))
        s.fill(s.rect(x + 6, 74, x + 7, 79), hexc('d8e8f0'))
    for x in (160, 250):
        s.fill(s.rect(x, 66, x + 2, 74), hexc('f4f0e0')); s.glowfill(s.rect(x, 64, x + 2, 66), hexc('ffd080'), 1.2); s.lamps.append((x + 1, 65, 40, hexc('ffc070'), .8))
    for k in range(9): s.glowfill(s.disc(170 + k * 9, 10 + (k % 2) * 2, 1.4), hexc('fff0c0'), 1.0)  # 샹들리에
    s.lamps.append((205, 12, 100, hexc('ffe0a0'), .7))
    return s

@scene
def hangang_night():
    s = Scene('marchnight', 49); s.sky(horizon=56); s.skyline(54, 30, 31, .4, 'b2', .15, wins=60, roofs=False)
    s.fill(s.rect(0, 54, W, 74), s.vgrad([(54, hexc('1a2448')), (74, hexc('0e1430'))]), lit=False)
    for i in range(60):
        r = np.random.default_rng(i); x = r.integers(0, W); y = r.integers(56, 72)
        s.fill(s.rect(x, y, x + r.integers(2, 6), y + 1), hexc(['ffd090', 'a8c0ff', 'ffffff'][i % 3]), .5, lit=False)
    s.fill(s.rect(0, 50, W, 52), hexc('3a3e5a')); s.fill(s.rect(0, 50, W, 52) & (s.X.astype(int) % 9 == 0), hexc('ffd090'), .9, lit=False)
    s.ground(74, 'ground')
    for i in range(22):  # 흰 옷의 기도회와 촛불
        a = i / 22 * 2 * np.pi; x = VX + np.cos(a) * 80; y = 88 + np.sin(a) * 9
        sc = .9 + (y - 79) / 30
        s.people([(x, y, sc)], col='d8d8e4')
        s.glowfill(s.rect(x + 2 * sc, y - 6 * sc, x + 2 * sc + 1, y - 5 * sc), hexc('ffd080'), 1.3); s.lamps.append((x + 2, y - 6, 14, hexc('ffb060'), .7))
    s.lamps.append((VX, 88, 90, hexc('ffb060'), .4))
    return s

@scene
def hospital():
    s = Scene('march', 51); s.room(windows=2, win_kind='rect', win_y=(16, 52), floor_kind='tiles'); s.t = dict(s.t, floor='c8d0d8')
    s.fill(s.rect(30, 70, 130, 82), hexc('e8ecf4')); s.fill(s.rect(30, 82, 130, 86), hexc('9aa4b8')); s.fill(s.rect(30, 64, 40, 70), hexc('f4f4f8'))
    s.fill(s.rect(28, 20, 132, 64) & (s.X.astype(int) % 5 < 4), hexc('dce8f0'), .5)
    s.fill(s.rect(140, 30, 142, 70), hexc('b8bcc8')); s.fill(s.rect(136, 30, 146, 42), hexc('e8f0f8'), .8)  # 링거
    s.fill(s.rect(290, 60, 350, 66), hexc('d8c8b0')); s.fill(s.rect(300, 54, 312, 60), hexc('f8f4ec')); s.fill(s.rect(318, 52, 330, 60), hexc('f4a0b0'))  # 꽃바구니
    s.fill(s.disc(324, 50, 4), hexc('f8d8e0'))
    return s

@scene
def rooftop_dusk():
    s = Scene('marchdusk', 53); s.sky(); s.skyline(74, 44, 53, .45, 'b1', .1, wins=40, roofs=True)
    s.fill(s.rect(0, 80, W, H), hexc('8a7a7a')); s.fill(s.rect(0, 78, W, 81), hexc('b8a8a0'))
    for x in range(0, W, 12): s.fill(s.rect(x, 68, x + 1, 80), hexc('4a3a4a'))
    s.fill(s.rect(0, 68, W, 69), hexc('4a3a4a'))
    for i, x in enumerate((40, 60, 80, 330, 352)):  # 화분
        s.fill(s.rect(x - 6, 86, x + 6, 96), hexc('a85a3a')); s.fill(s.disc(x, 84, 5), hexc(['5a8a4a', '6a9a5a'][i % 2]))
    s.fill(s.line([(120, 50), (300, 46)]), hexc('3a3a4a'))  # 빨랫줄
    for x, c in [(150, 'f4f0e8'), (176, '4d63ac'), (240, 'f4f0e8'), (262, 'e8c0a0')]:
        y = 50 - (x - 120) / 45; s.fill(s.rect(x, y, x + 12, y + 14), hexc(c))
    s.fill(s.rect(190, 84, 230, 88), hexc('6a5040')); s.fill(s.rect(192, 88, 194, 96) | s.rect(226, 88, 228, 96), hexc('4a3a30'))  # 평상
    s.lamp(380, 62, 36, .8)
    return s

# ===== 74층 끝없는 집 =====
@scene
def house_hall():
    s = Scene('dream74', 61); s.room(bx0=170, by0=30, bx1=240, by1=60, windows=0, floor_kind='planks')
    s.fill(s.box[4] & (s.X.astype(int) % 6 < 1), hexc('8a8460'), .3); s.fill(s.box[5] & (s.X.astype(int) % 6 < 1), hexc('8a8460'), .3)
    for k in range(6):  # 양쪽 문들, 멀어질수록 작게
        t = k / 6; x = 18 + t * 150; y0 = 8 + t * 22; y1 = 98 - t * 38; w = 18 * (1 - t * .8)
        door(s, x, y0, y1, w, glow='e8d890' if k == 2 else None); door(s, W - x, y0, y1, w, glow='a870c8' if k == 4 else None)
    for k in range(5): s.pendant(205, 18 + k * 4, r=30 - k * 4, k=.6 - k * .1)
    s.fill(s.rect(202, 38, 208, 60), hexc('0a0610'), lit=False)  # 끝에 선 그림자
    s.fill(s.disc(205, 36, 3), hexc('0a0610'), lit=False)
    return s

@scene
def house_child():
    s = Scene('dream74', 63); s.t = dict(s.t, wall='8a7a6a', wall2='6a5e52'); s.room(windows=1, win_kind='rect', win_y=(18, 46), floor_kind='planks')
    s.wins and s.fill(s.rect(s.wins[0][0], s.wins[0][1], s.wins[0][2], s.wins[0][3]), hexc('c83a3a'), .6, lit=False)
    s.lamps.append((205, 30, 90, hexc('ff5040'), .8))
    s.fill(s.rect(30, 74, 110, 88), hexc('d8b8c8')); s.fill(s.rect(30, 70, 110, 75), hexc('f4e8ec'))  # 아이 침대
    s.fill(s.rect(300, 70, 314, 82), hexc('c8a060')); s.fill(s.disc(307, 66, 5), hexc('c8a060')); s.fill(s.disc(304, 62, 2) | s.disc(310, 62, 2), hexc('c8a060'))  # 곰인형
    s.fill(s.rect(150, 80, 170, 84), hexc('4d63ac')); s.fill(s.rect(240, 84, 250, 88), hexc('e8c040'))  # 장난감
    return s

@scene
def house_study():
    s = Scene('dream74', 65); s.room(windows=0, floor_kind='planks'); s.shelves(-1, '3a2a20'); s.shelves(1, '3a2a20')
    s.desk_row(1, 64, 70, 10, color='4a3424'); s.fill(s.rect(190, 58, 220, 64), hexc('e8dcc0')); s.fill(s.rect(194, 60, 216, 61) | s.rect(194, 62, 210, 63), hexc('3a2a2a'))
    s.glowfill(s.rect(228, 54, 232, 58), s.C('lamp'), 1.0); s.lamps.append((230, 56, 60, s.C('lamp'), .9))
    s.fill(s.rect(140, 18, 156, 40), hexc('2a1e18')); s.fill(s.disc(148, 26, 4), hexc('d8c8a0'), lit=False)  # 걸린 시계
    s.fill(s.line([(148, 26), (148, 23)]) | s.line([(148, 26), (151, 26)]), hexc('2a1e18'), lit=False)
    return s

@scene
def house_living():
    s = Scene('dream74', 67); s.room(windows=2, win_kind='rect', win_y=(14, 48), floor_kind='planks')
    s.fill(s.rect(140, 62, 270, 80), hexc('5a3a3a')); s.fill(s.rect(140, 58, 270, 64), hexc('6a4646')); s.fill(s.rect(136, 62, 146, 80) | s.rect(264, 62, 274, 80), hexc('4a2e2e'))
    s.fill(s.rect(190, 20, 220, 42), hexc('2a1e18')); s.fill(s.rect(192, 22, 218, 40), hexc('c8b898'))
    for x in (198, 205, 212): s.fill(s.disc(x, 30, 2) | s.rect(x - 2, 32, x + 2, 38), hexc('5a4a3a'))  # 가족사진 셋
    s.fill(s.rect(196, 22, 214, 26), hexc('2a1e18'), .9)  # 얼굴 위로 검은 띠
    s.pendant(205, 8, r=70, k=.7)
    for x, y, w, h in s.wins: eyelid(s, (x + w) / 2, (y + h) / 2, (w - x) * .45, (h - y) * .3)
    return s

@scene
def eyelid_sky():
    s = Scene('dream74', 69); s.sky(clouds=False)
    eyelid(s, VX, 30, 180, 26, open_=.0)
    for k in range(5): s.fill(s.line([(VX - 160 + k * 80, 44), (VX - 150 + k * 80, 56)]), hexc('120616'), .6, lit=False)
    roof = s.poly([(0, H), (0, 82), (120, 70), (290, 70), (W, 82), (W, H)]); s.fill(roof, hexc('2a2030'))
    s.fill(roof & (s.Y.astype(int) % 4 == 0), hexc('3a2e40'), .8)
    for x in (90, 205, 320):  # 종
        s.fill(s.rect(x - 1, 58, x + 1, 72), hexc('4a3a30')); s.fill(s.poly([(x - 5, 66), (x + 5, 66), (x + 3, 58), (x - 3, 58)]), hexc('a88a50'))
        s.lamps.append((x, 62, 30, hexc('e8d890'), .6))
    s.people([(180, 92, 1.5), (230, 93, 1.6)], col='0a0610')
    return s

def main():
    os.makedirs(OUT, exist_ok=True)
    for name, f in S.items():
        if ONLY and name not in ONLY: continue
        f().finish(f'{OUT}/{name}.png')
        print('ok', name)

if __name__ == '__main__':
    main()
