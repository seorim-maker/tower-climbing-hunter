import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Scene, W, H, VX, VY
from pxlib import hexc
OUT = sys.argv[1]; ONLY = sys.argv[2:]
S = {}
def scene(f): S[f.__name__] = f; return f

# 시간대 원칙 (유림): 장마다 색을 통일한다
#  「목요일의 손님」 서울: 4월 초 벚꽃 낮 april / 밤 marchnight / 옥상 저녁 marchdusk
#  이십 년 전 개탑일 밤(망원유수지 게이트): 정전과 별 night20
#  68층 비 내리는 우체국: 회청색 비 rain68
#  74층 극장·노들섬 게이트 객석: 진홍 벨벳과 금박 theatre

def bare_tree(s, x, base, h, seed=0, col='5a4a44', blossom=True):
    # 4월 초 서울: 가지마다 벚꽃 (blossom=False면 맨가지)
    r = np.random.default_rng(seed); tips = []
    s.fill(s.rect(x - 1, base - h, x + 1, base), hexc(col))
    for k in range(7):
        y = base - h * (.35 + .6 * r.random()); dx = r.choice([-1, 1]) * r.integers(5, 14); ty = y - r.integers(4, 10)
        s.fill(s.line([(x, y), (x + dx, ty)]), hexc(col), .9); tips.append((x + dx, ty))
    if blossom:
        tips.append((x, base - h))
        for tx, ty in tips:
            for j in range(4):
                bx, by = tx + r.normal(0, 3), ty + r.normal(0, 2)
                s.fill(s.disc(bx, by, 2.6 + r.random() * 1.6), hexc(['f8d4e0', 'f4c0d4', 'fce8ee'][j % 3]), .92)
        for _ in range(10):  # 떨어지는 꽃잎
            px, py = x + r.normal(0, 16), base - r.random() * h
            s.fill(s.rect(px, py, px + 1, py + 1), hexc('fce0ea'), .8, lit=False)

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

def door(s, x, y0, y1, w, col='4a3a2a', knob=True, glow=None):
    s.fill(s.rect(x - w / 2 - 1, y0 - 1, x + w / 2 + 1, y1), hexc('2a2018'))
    s.fill(s.rect(x - w / 2, y0, x + w / 2, y1), hexc(col))
    if glow: s.glowfill(s.rect(x - w / 2, y1 - 1, x + w / 2, y1), hexc(glow), .8)
    if knob: s.fill(s.rect(x + w / 2 - 3, (y0 + y1) / 2, x + w / 2 - 2, (y0 + y1) / 2 + 1), hexc('d8b860'))

# ===== 서울 4월 낮 =====
@scene
def sikdang():
    s = Scene('april', 3); s.t = dict(s.t, wall='f0e4cc', wall2='d8c4a4', floor='a88464', trim='8a4a3a')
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
    s = Scene('april', 5); s.sky(horizon=60); s.skyline(60, 36, 21, .6, 'b1', .1, wins=0, roofs=False)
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
    s = Scene('april', 7); s.sky(); s.skyline(70, 44, 9, .6, 'b1', .05, roofs=False)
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
    s = Scene('april', 9); s.room(windows=3, win_kind='rect', win_y=(16, 50), floor_kind='tiles'); s.t = dict(s.t, floor='9a9eac')
    s.fill(s.rect(150, 62, 260, 70), hexc('e8e8ee')); s.fill(s.rect(150, 60, 260, 62), hexc('ffffff'))
    chairs(s, 4, 72, 150, 260, '2a3a6a')
    screens(s, [(12, 60)], 20, 46)
    s.fill(s.rect(330, 54, 352, 80), hexc('4a6a4a')); s.fill(s.disc(341, 50, 8), hexc('5a8a5a'))
    s.fill(s.rect(176, 12, 234, 15), hexc('f8f8ff'), lit=False)
    return s

@scene
def bureau_lobby():
    s = Scene('april', 11); s.room(bx0=90, by0=6, bx1=320, by1=74, windows=5, win_kind='rect', win_y=(10, 66), floor_kind='tiles'); s.t = dict(s.t, floor='c8c8d0')
    s.fill(s.rect(170, 60, 240, 74), hexc('4d63ac')); s.fill(s.rect(170, 58, 240, 60), hexc('e8ecf8'))
    s.fill(s.rect(190, 30, 220, 40), hexc('4d63ac')); s.fill(s.rect(193, 33, 217, 37) & (s.X.astype(int) % 3 < 2), hexc('ffffff'), lit=False)
    s.people([(140, 96, 1.6), (156, 94, 1.4), (270, 95, 1.5), (190, 82, .9), (228, 82, .9)], col='3a3e50')
    return s

@scene
def market_day():
    s = Scene('april', 13); s.street(wins=.3, signs=['c83a3a', '4d63ac', 'e8a040', '3a8a5a'], awnings=['c83a3a', '4d63ac', 'e8a040', '3a8a5a'])
    s.fill(s.rect(150, 30, 260, 34), hexc('6a6a7a'))  # 아케이드 지붕
    s.fill(s.poly([(150, 30), (260, 30), (300, 0), (110, 0)]) & (s.X.astype(int) % 10 < 1), hexc('8a8a9a'), .6)
    for x, c in [(60, 'e8a040'), (90, 'c83a3a'), (330, '3a8a5a'), (360, 'e8d040')]:  # 좌판
        s.fill(s.rect(x - 14, 86, x + 14, 90), hexc('8a6a4a')); s.fill(s.rect(x - 12, 82, x + 12, 86) & (s.noise(1, 1, 1, seed=x) > .4), hexc(c))
    s.people([(120, 100, 1.4), (138, 98, 1.2), (280, 99, 1.3), (190, 84, .8), (220, 86, .9), (250, 92, 1.1)], col='3a3440')
    return s

@scene
def market_rift():
    s = Scene('april', 15); s.t = dict(s.t, amb=.8); s.street(wins=.1, signs=['c83a3a', '4d63ac', 'e8a040'], awnings=['c83a3a', '4d63ac', 'e8a040'])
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
    s = Scene('april', 23); s.t = dict(s.t, wall='c8ccd8', wall2='a8acbc', floor='8a8e9c', ceil='e8ecf4', amb=.86)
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

# ===== 서울: 관리국·의료원·일상 =====
@scene
def press_hall():
    s = Scene('april', 41); s.t = dict(s.t, wall='3a4a7a', wall2='2e3c66', floor='4a4e5e', ceil='2a3050', amb=.8)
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
    s = Scene('april', 43); s.t = dict(s.t, wall='e4e0d6', wall2='ccc6b8', floor='a8a49c'); s.room(windows=1, win_kind='rect', win_y=(14, 40), floor_kind='tiles')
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
    s = Scene('april', 45); s.t = dict(s.t, wall='e8dcc8', wall2='cfbea4', floor='8a6a50', trim='4a3a2e'); s.room(windows=2, win_kind='rect', win_y=(14, 52), floor_kind='planks')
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
    s = Scene('april', 51); s.room(windows=2, win_kind='rect', win_y=(16, 52), floor_kind='tiles'); s.t = dict(s.t, floor='c8d0d8')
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

# ===== 목요일의 손님: 새 장소 =====
def white_tower(s, x, w=14, top=-4, base=70, glow=.35):
    # 한강 한가운데 흰 탑: 꼭대기가 보이지 않는 흰 기둥과 아주 옅은 결
    m = s.poly([(x - w / 2, base), (x - w / 2 + 1, top), (x + w / 2 - 1, top), (x + w / 2, base)])
    s.fill(m, hexc('f4f4f8')); s.fill(m & (s.X > x + w * .15), hexc('d8dce8'))
    s.fill(m & (s.Y.astype(int) % 6 == 0) & (s.noise(1, 1, 1, seed=x) > .5), hexc('c8ccdc'), .5)
    s.glowfill(m & (s.X < x - w * .2), hexc('ffffff'), glow)
    return m

def tear(s, cx, cy, rx, ry, inside='0a1028', edge='ff9a50', seed=3):
    # 타들어 가는 종이 같은 게이트 틈: 안쪽은 다른 시간
    n = s.noise(3, 3, 2, seed=seed)
    d = ((s.X - cx) / rx) ** 2 + ((s.Y - cy) / ry) ** 2 + (n - .5) * .9
    hole = d < 1; rim = (d >= 1) & (d < 1.25)
    s.fill(hole, hexc(inside), lit=False)
    r = np.random.default_rng(seed)
    for _ in range(26):
        x, y = cx + r.normal(0, rx * .45), cy + r.normal(0, ry * .45)
        if 0 <= int(y) < H and 0 <= int(x) < W and hole[int(y), int(x)]: s.rgb[int(y), int(x)] = hexc('e8ecff')
    s.glowfill(rim, hexc(edge), 1.0); s.lamps.append((cx, cy, rx * 3, hexc(edge), .7))
    return hole

def antenna(s, x, base, h, lean=6, col='8a90a8', thread=True):
    s.fill(s.line([(x, base), (x + lean * .3, base - h)]), hexc(col))
    for k in range(4):
        y = base - h * (.5 + k * .14); w = 7 - k
        s.fill(s.line([(x - w + lean * .2, y), (x + w + lean * .5, y - lean * .2)]), hexc(col))
    if thread: s.fill(s.line([(x + lean * .3, base - h), (x + lean * 2.5, base - h - 3)]), hexc('f4f4f8'), .7, lit=False)

def seat_rows(s, y0, y1, rows, col='8a1a26', back='6a1018', x0=0, x1=W, dense=1.0):
    # 원근이 있는 극장 의자 줄
    for i in range(rows):
        t = i / max(1, rows - 1); y = y0 + (y1 - y0) * t ** 1.4; sz = 1.2 + 4.5 * t ** 1.4
        step = sz * 2.4 / dense
        xs = np.arange(x0 + (i % 2) * step / 2, x1, step)
        for x in xs:
            s.fill(s.rect(x, y - sz * 1.3, x + sz * 1.8, y), hexc(back)); s.fill(s.rect(x, y - sz * .4, x + sz * 1.8, y + sz * .3), hexc(col))

def curtain(s, x0, x1, y0, y1, col='9a1426', hem=0, folds=9):
    m = s.rect(x0, y0, x1, y1 - hem)
    s.fill(m, hexc(col))
    ph = np.sin((s.X - x0) / (x1 - x0) * np.pi * 2 * folds)
    s.fill(m & (ph > .45), hexc(col) * 1.28); s.fill(m & (ph < -.55), hexc(col) * .62)
    s.fill(s.rect(x0, y1 - hem - 3, x1, y1 - hem) & m, hexc('d8a848'), .8)
    return m

@scene
def clinic():
    s = Scene('april', 71); s.t = dict(s.t, wall='e8ecf0', wall2='d0d6de', floor='c8d0d8', trim='5a7aa8'); s.room(windows=1, win_kind='rect', win_y=(14, 54), floor_kind='tiles')
    white_tower(s, 205, 6, 15, 53, .2)
    for x0 in (36, 330):  # 뇌혈관 영상 모니터 둘
        s.fill(s.rect(x0 - 2, 22, x0 + 46, 56), hexc('1a1e2a')); s.fill(s.rect(x0, 24, x0 + 44, 54), hexc('06080e'), lit=False)
        r = np.random.default_rng(x0)
        for k in range(9):
            a = r.uniform(0, 2 * np.pi); l = r.uniform(6, 16); cx, cy = x0 + 22, 39
            s.fill(s.line([(cx, cy), (cx + np.cos(a) * l, cy + np.sin(a) * l * .7), (cx + np.cos(a + .4) * l * 1.3, cy + np.sin(a + .4) * l)]), hexc('c8d4f0'), .55, lit=False)
        for k in range(11 if x0 < 100 else 6): s.glowfill(s.disc(x0 + 8 + r.integers(0, 28), 28 + r.integers(0, 22), .8), hexc('ffffff'), 1.2)
        s.lamps.append((x0 + 22, 40, 40, hexc('a8c0ff'), .5))
    s.fill(s.rect(150, 66, 260, 72), hexc('e0e4ea')); s.fill(s.rect(150, 64, 260, 66), hexc('f8f8fc'))  # 책상
    s.fill(s.rect(176, 60, 186, 64), hexc('3a3e4a')); s.fill(s.rect(178, 61, 184, 63), hexc('a8c4a0'), lit=False)  # 계산기
    s.fill(s.rect(226, 56, 236, 64), hexc('f4f0e8')); s.fill(s.rect(227, 57, 235, 58), hexc('f080a0'), .8)  # 사탕 서랍
    chairs(s, 2, 76, 170, 240, '5a6a8a')
    return s

@scene
def cordon():
    s = Scene('april', 73); s.sky(horizon=58); s.skyline(62, 30, 73, .45, 'b1', .08, wins=0, roofs=False)
    s.ground(62); s.fill(s.rect(0, 62, W, H), s.vgrad([(62, hexc('5a9a5a')), (H, hexc('3a7a40'))]))
    for k in range(-6, 7): s.fill(s.line([(VX + k * 30, 62), (VX + k * 90, H)]) & (s.Y > 62), hexc('7ab47a'), .6)  # 잔디 줄
    s.fill(s.rect(0, 62, W, 63), hexc('e8ecf0'), .8)
    tear(s, 205, 36, 46, 20, inside='0a1028', edge='ff9a50', seed=5)
    for x in (24, 64, 344, 384):  # 지휘 차량
        s.fill(s.rect(x - 16, 70, x + 16, 84), hexc('e8e8ec')); s.fill(s.rect(x - 16, 76, x + 16, 78), hexc('f08a30'))
        s.fill(s.rect(x - 4, 66, x + 4, 70), hexc('3a3e4a')); s.glowfill(s.rect(x - 3, 66, x, 67), hexc('ff4a4a'), .8); s.glowfill(s.rect(x, 66, x + 3, 67), hexc('4a7aff'), .8)
        s.fill(s.disc(x - 9, 85, 3) | s.disc(x + 9, 85, 3), hexc('1a1a22'))
    s.fill(s.rect(90, 80, 320, 81), hexc('f4d040')); s.fill(s.rect(90, 80, 320, 81) & (s.X.astype(int) % 8 < 4), hexc('1a1a1a'), .8)  # 통제선
    for x in (90, 150, 260, 320): s.fill(s.rect(x, 78, x + 1, 90), hexc('d8d8dc'))
    bare_tree(s, 120, 66, 22, 7); bare_tree(s, 300, 66, 24, 8)
    s.people([(110, 96, 1.4), (124, 97, 1.5), (290, 96, 1.4), (302, 98, 1.5)], col='e87a2a')
    return s

@scene
def night20():
    s = Scene('night20', 75); s.sky(horizon=60, clouds=False); s.skyline(60, 34, 75, .25, 'b2', .12, wins=0, roofs=False)
    s.fill(s.rect(0, 60, W, H), s.vgrad([(60, hexc('101a3a')), (H, hexc('060a1c'))]), lit=False)
    s.fill(s.rect(0, 60, W, H) & (s.noise(16, 1.2, 2, seed=9) > .64) & (s.Y.astype(int) % 2 == 0), hexc('8a9ad0'), .35, lit=False)
    white_tower(s, 250, 16, 10, 64, .5)  # 솟아오르는 중: 꼭대기가 별에 닿지 않았다
    s.glowfill(s.rect(240, 6, 260, 10) & (s.noise(2, 2, 1, seed=3) > .4), hexc('ffffff'), .6)
    s.lamps.append((250, 30, 160, hexc('dce4ff'), .7))
    s.fill(s.rect(0, 54, 210, 58), hexc('2a3048')); s.fill(s.rect(0, 52, 210, 53), hexc('3a405a'))  # 다리
    for k in range(4): s.fill(s.rect(20 + k * 56, 58, 24 + k * 56, 74), hexc('20263a'))
    for x in range(8, 205, 7): s.people([(x, 52, .6 + (x % 3) * .05)], col='0a0c18')  # 멈춘 사람들
    for x in (60, 120, 168): s.fill(s.rect(x, 48, x + 9, 52), hexc('2a2e40'))  # 멈춘 차
    s.ground(86, 'ground'); s.people([(330, 100, 1.6), (350, 99, 1.5), (372, 100, 1.6)], col='0a0c18')
    for x in (330, 350, 372): s.glowfill(s.rect(x - 1, 85, x + 1, 86), hexc('9aa4c8'), .6)  # 잡음 눈
    return s

@scene
def antenna_roof():
    s = Scene('night20', 77); s.sky(horizon=62, clouds=False); s.skyline(64, 44, 77, .3, 'b2', .05, wins=0, roofs=False)
    white_tower(s, 40, 10, 14, 64, .45); s.lamps.append((40, 30, 120, hexc('dce4ff'), .5))
    s.fill(s.rect(0, 74, W, H), hexc('2a2e3e')); s.fill(s.rect(0, 72, W, 75), hexc('3e4458'))
    for x in range(10, W, 10): s.fill(s.rect(x, 64, x + 1, 74), hexc('3e4458'))
    s.fill(s.rect(0, 64, W, 65), hexc('3e4458'))
    r = np.random.default_rng(77)
    for i in range(26):
        x = 80 + i * 12 + r.integers(-4, 4); base = 86 + r.integers(-4, 8); h = 30 + r.integers(0, 26)
        antenna(s, x, base, h, lean=-8 - r.integers(0, 6))
    s.people([(372, 72, 1.5)], col='0c0e1a')  # 운동화를 쥔 노인
    s.fill(s.rect(366, 64, 369, 66), hexc('e8e8f0'), .9, lit=False)
    return s

@scene
def lab():
    s = Scene('april', 79); s.t = dict(s.t, wall='dce2e8', wall2='c4ccd6', floor='b8c0cc', ceil='eef2f6', trim='4a6aa0', amb=.82); s.room(bx0=100, bx1=310, windows=0, floor_kind='tiles')
    cyl = s.rect(184, 14, 226, 80); s.fill(cyl, hexc('c8dcec'), .35, lit=False)
    s.fill(s.rect(184, 14, 186, 80) | s.rect(224, 14, 226, 80), hexc('e8f4ff'), .7, lit=False)
    s.fill(s.rect(180, 10, 230, 15) | s.rect(180, 79, 230, 84), hexc('6a7488'))
    t = tear(s, 205, 46, 5, 9, inside='2a0a3a', edge='c070ff', seed=11)
    s.fill(s.rect(203, 47, 207, 51), hexc('8a1a26'), lit=False)  # 틈 너머 벨벳 의자
    for x0 in (120, 260):  # 장비
        s.fill(s.rect(x0, 50, x0 + 30, 78), hexc('8a92a4')); screens(s, [(x0 + 4, x0 + 26)], 54, 64, '5a3a8a')
    s.people([(150, 98, 1.6), (272, 99, 1.5)], col='f4f4f8')
    s.people([(236, 92, 1.3)], col='6a6a72')  # 지팡이 대신 태블릿을 든 노인
    return s

@scene
def rain_town():
    s = Scene('rain68', 81); s.sky(horizon=60); s.sea_ = None
    s.fill(s.rect(0, 58, W, 70), s.vgrad([(58, hexc('4a5862')), (70, hexc('34404a'))]), lit=False)  # 바다
    hill = s.poly([(120, 70), (170, 40), (240, 38), (300, 70)]); s.fill(hill, hexc('3a4040'))
    s.fill(s.rect(186, 26, 224, 42), hexc('8a5a44')); s.fill(s.poly([(182, 26), (228, 26), (205, 16)]), hexc('4a3a34'))  # 우체국
    s.fill(s.rect(200, 2, 210, 18), hexc('6a4a3a')); s.fill(s.poly([(198, 4), (212, 4), (205, -4)]), hexc('3a2e2a'))  # 종탑
    for x in (192, 204, 216): s.glowfill(s.rect(x, 32, x + 4, 37), hexc('ffd890'), .7); s.lamps.append((x + 2, 34, 24, hexc('ffd890'), .5))
    r = np.random.default_rng(81)
    for _ in range(40):  # 위로 날아가는 편지
        x, y = 205 + r.normal(0, 30), r.uniform(-4, 22)
        s.fill(s.rect(x, y, x + 2, y + 1), hexc('f4f0e4'), .85, lit=False)
    for i in range(14):  # 낮은 지붕들
        x = i * 30 - 6 + r.integers(-4, 4); y = 70 + (i % 3) * 3
        s.fill(s.rect(x, y, x + 26, H), hexc(['6a5c4e', '5a4e44', '7a6a58'][i % 3]))
        s.fill(s.poly([(x - 2, y), (x + 28, y), (x + 13, y - 8)]), hexc(['4a3a34', '3a3230', '5a4038'][i % 3]))
        s.glowfill(s.rect(x + 8, y + 6, x + 12, y + 10), hexc('ffd890'), .5)
    for x in (60, 140, 270, 350):  # 우산과 봉투 얼굴
        s.people([(x, 100, 1.5)], col='2a2e36'); s.fill(s.poly([(x - 8, 86), (x + 8, 86), (x, 81)]), hexc('1a1e24'))
        s.fill(s.rect(x - 1.5, 87, x + 1.5, 89), hexc('f4f0e4'), lit=False)
    return s

@scene
def post_office():
    s = Scene('rain68', 83); s.t = dict(s.t, wall='9a7a5e', wall2='7a5e48', floor='5a4434', ceil='3a2c22', amb=.68); s.room(windows=3, win_kind='arch', win_y=(14, 46), floor_kind='planks')
    counter(s, 128, 282, 56, 16, '6a4a34', 'c8b088')
    for x in (150, 205, 260):  # 창구 세 개, 가운데만 불
        s.fill(s.rect(x - 16, 40, x + 16, 56), hexc('3a2a20')); s.fill(s.rect(x - 14, 42, x + 14, 56), hexc('2a1e18'))
        if x == 205: s.glowfill(s.rect(x - 14, 42, x + 14, 56), hexc('ffd890'), .5); s.pendant(x, 30, r=50, k=.9)
    s.people([(205, 58, 1.1)], col='3a4a6a'); s.fill(s.rect(203, 47, 207, 48), hexc('b83a32'))  # 비옷 모자 소년
    s.fill(s.rect(20, 70, 60, 92), hexc('b83a32')); s.fill(s.disc(40, 70, 20) & (s.Y < 70), hexc('b83a32')); s.fill(s.rect(30, 72, 50, 74), hexc('1a1010'))  # 빨간 우체통
    s.fill(s.rect(340, 30, 400, 34), hexc('6a4a34')); s.fill(s.rect(344, 34, 396, 70) & (s.X.astype(int) % 8 < 6) & (s.Y.astype(int) % 7 < 5), hexc('7a5a44'))  # 사서함
    return s

@scene
def sorting_room():
    s = Scene('rain68', 85); s.t = dict(s.t, wall='4e4a44', wall2='3a3630', floor='2a3036', ceil='1e1a18', amb=.55); s.room(windows=0, floor_kind='tiles')
    s.indoor = True
    bx0, by0, bx1, by1 = s.box[:4]
    s.fill(s.rect(bx0, by0, bx1, by1) & (s.X.astype(int) % 7 < 5) & (s.Y.astype(int) % 6 < 4), hexc('2a2622'))  # 빈 칸들
    for y in (18, 24): s.fill(s.rect(0, y, W, y + 2), hexc('a8884a')); s.fill(s.rect(0, y, W, y + 1), hexc('e8c870'), .6)  # 활송관
    pile = (((s.X - 205) / 120) ** 2 + ((s.Y - 98) / 40) ** 2 < 1)
    n = s.noise(18, 10, 2, seed=8)
    s.fill(pile, hexc('c8c0ac')); s.fill(pile & (n > .5), hexc('e8e0cc')); s.fill(pile & (n < .3), hexc('8a8270'))
    r = np.random.default_rng(85)
    for _ in range(220):  # 젖은 편지들
        x, y = 205 + r.normal(0, 60), 98 - abs(r.normal(0, 18))
        if pile[min(int(y), H - 1), min(max(int(x), 0), W - 1)]:
            s.fill(s.rect(x, y, x + 4, y + 2), hexc(['f4ecd8', 'e0d8c4', 'd8e0e8'][_ % 3]), .9); s.fill(s.rect(x + 1, y + 1, x + 3, y + 1.5), hexc('3a4a7a'), .5)
    for k in range(8): s.fill(s.line([(140 + k * 18, 74), (150 + k * 16, 98)]) & pile, hexc('3a4a7a'), .5)  # 번진 잉크
    s.fill(s.rect(0, 90, W, H) & ~pile, hexc('4a5a68'), .5, lit=False)  # 발목까지 찬 물
    s.pendant(205, 20, r=80, k=.7)
    return s

@scene
def bell_tower():
    s = Scene('rain68', 87); s.sky(horizon=70)
    for i in range(16):  # 아래로 보이는 지붕들
        x = i * 27 - 8; y = 78 + (i % 4) * 4
        s.fill(s.poly([(x, H), (x, y), (x + 13, y - 6), (x + 26, y), (x + 26, H)]), hexc(['5a4038', '4a3a34', '6a5040'][i % 3]))
    s.fill(s.rect(0, 0, 40, H) | s.rect(370, 0, W, H), hexc('5a4436')); s.fill(s.rect(36, 0, 40, H) | s.rect(370, 0, 374, H), hexc('3a2c24'))  # 종탑 기둥
    s.fill(s.rect(40, 66, 370, 70), hexc('6a5040'))  # 난간
    for x in range(46, 370, 9): s.fill(s.rect(x, 70, x + 2, 82), hexc('5a4436'))
    bell = s.poly([(178, 52), (232, 52), (226, 30), (215, 18), (195, 18), (184, 30)]); s.fill(bell, hexc('b8904a')); s.fill(bell & (s.X > 210), hexc('8a6a34'))
    s.fill(s.rect(178, 50, 232, 53), hexc('d8b060')); s.fill(s.disc(205, 54, 3), hexc('6a4a24'))
    s.fill(s.line([(205, 18), (206, -2)]), hexc('f4f4f8'), .9, lit=False)  # 위로 뻗은 흰 실
    r = np.random.default_rng(87)
    for _ in range(30):
        x, y = 205 + r.normal(0, 70), r.uniform(0, 30)
        s.fill(s.rect(x, y, x + 2, y + 1), hexc('f4f0e4'), .8, lit=False)
    return s

@scene
def nodeul():
    s = Scene('april', 89); s.t = dict(s.t, amb=.96); s.sky(horizon=56); s.skyline(56, 38, 89, .55, 'b1', .06, wins=0, roofs=False)
    s.fill(s.rect(0, 52, W, 62), s.vgrad([(52, hexc('8ab0d0')), (62, hexc('6a90b4'))]), lit=False)  # 한강
    white_tower(s, 330, 22, -4, 60, .4)
    s.ground(60); s.fill(s.rect(0, 60, W, H), s.vgrad([(60, hexc('7ab070')), (H, hexc('5a9050'))]))
    s.fill(s.rect(120, 48, 290, 62), hexc('e8e8ec')); s.fill(s.rect(120, 46, 290, 48), hexc('4d63ac'))  # 단상
    for i in range(7):  # 깃발 일곱, 하나는 깃대만
        x = 134 + i * 24; s.fill(s.rect(x, 26, x + 1, 48), hexc('c8c8d0'))
        if i != 6: s.fill(s.rect(x + 1, 26, x + 12, 33), hexc(['f4f4f8', '3a5aa8', 'c83a3a', 'e8c040', '2a4a8a', '3a8a5a'][i]))
        else: s.fill(s.disc(x, 47, 4), hexc('ffffff'))
    seat_rows(s, 66, 98, 7, col='e8e8ec', back='c8c8d0', x0=20, x1=390)
    bare_tree(s, 30, 70, 30, 31); bare_tree(s, 392, 72, 30, 32)
    return s

@scene
def endless_seats():
    s = Scene('theatre', 91); s.sky(horizon=40, clouds=False)
    curtain(s, 60, 350, -2, 14, '7a1020', folds=14)  # 하늘 꼭대기의 막
    s.lamps.append((205, 6, 160, hexc('ff8a70'), .35))
    s.fill(s.rect(0, 34, W, H), hexc('1a060c'))
    seat_rows(s, 36, 100, 14, x0=0, x1=W)
    for x in (70, 130, 280, 340):  # 흰 기둥
        h0 = 20 if x in (70, 340) else 26
        s.fill(s.rect(x - 4, h0, x + 4, 100), hexc('e8e4ec')); s.fill(s.rect(x + 1, h0, x + 4, 100), hexc('c8c0d0'))
        for y in range(h0 + 4, 100, 7): s.fill(s.line([(x - 4, y), (x + 4, y + 3)]), hexc('ffffff'), .7, lit=False)
    s.fill(s.poly([(190, 100), (220, 100), (212, 36), (198, 36)]), hexc('5a0a14'))  # 통로
    return s

@scene
def theatre_lobby():
    s = Scene('theatre', 93); s.t = dict(s.t, amb=.66); s.room(bx0=110, by0=8, bx1=300, by1=70, windows=0, floor_kind='carpet')
    for sg in (-1, 1):  # 금박 난간 계단
        for k in range(8):
            x0 = 205 + sg * (40 + k * 9); y = 70 - k * 7
            s.fill(s.rect(min(x0, x0 + sg * 30), y - 2, max(x0, x0 + sg * 30), y), hexc('5a1420'))
            s.fill(s.rect(min(x0, x0 + sg * 30), y - 3, max(x0, x0 + sg * 30), y - 2), hexc('d8a848'), .8)
    for x in (150, 260): s.fill(s.line([(x, 0), (x, 10)]), hexc('8a6a30')); s.glowfill(s.disc(x, 14, 6) & (s.Y.astype(int) % 2 == 0), hexc('ffe8a0'), 1.0); s.lamps.append((x, 14, 90, hexc('ffd890'), 1.0))
    for x in (124, 268):  # 포스터 액자
        s.fill(s.rect(x - 1, 24, x + 19, 52), hexc('d8a848')); s.fill(s.rect(x + 1, 26, x + 17, 50), hexc('2a0a12'))
        s.fill(s.rect(x + 3, 30, x + 15, 32), hexc('f4e8d0'), .8, lit=False)
        for k in range(7): s.fill(s.rect(x + 4, 36 + k * 2, x + 4 + 6 + (k * 3) % 6, 37 + k * 2), hexc('e8d8b8' if k < 5 else 'ffffff'), .6 if k < 5 else .9, lit=False)
    s.fill(s.rect(30, 60, 80, 80), hexc('3a0e14')); s.glowfill(s.rect(36, 64, 74, 72), hexc('ffd890'), .5)  # 매표소
    s.fill(s.rect(50, 72, 58, 74), hexc('f4e8d0'), lit=False)
    return s

@scene
def stage():
    s = Scene('theatre', 95); s.t = dict(s.t, amb=.6)
    s.fill(np.ones((H, W), bool), hexc('12060a'), lit=False)
    s.fill(s.rect(0, 0, W, 8), hexc('2a0a12'))
    curtain(s, 0, W, 4, 80, '9a1426', hem=8, folds=12)  # 무대 앞쪽의 막. 아랫단이 들려 있다
    s.glowfill(s.rect(0, 72, W, 76), hexc('ffd890'), .9)  # 막 아래로 새어 나가는 조명
    for x in range(14, W, 26):  # 막 아래 보이는 의자 다리와 발
        s.fill(s.rect(x, 73, x + 1, 76), hexc('1a060a'), lit=False)
    for x in (110, 140, 170, 200, 230): s.fill(s.rect(x, 74, x + 4, 76), hexc('2a2a2a'), lit=False)
    s.fill(s.rect(0, 76, W, H), hexc('5a3a26')); s.fill(s.rect(0, 76, W, H) & (s.X.astype(int) % 16 == 0), hexc('3a2418'))  # 무대 바닥
    s.fill(s.poly([(186, 76), (224, 76), (230, 84), (180, 84)]), hexc('2a1a10')); s.glowfill(s.rect(190, 78, 220, 80), hexc('ffe0a0'), .5)  # 프롬프터 박스
    for x in (120, 290):  # 핀 조명 두 개
        s.lamps.append((x, 90, 60, hexc('ffe8b0'), .8))
        cone = s.poly([(x - 3, 0), (x + 3, 0), (x + 22, 100), (x - 22, 100)])
        s.rgb += (cone * .10)[..., None] * hexc('ffe8b0')
        s.fill((((s.X - x) / 22) ** 2 + ((s.Y - 94) / 4) ** 2 < 1), hexc('c89a6a'), .7)
    return s

@scene
def dressing_room():
    s = Scene('theatre', 97); s.t = dict(s.t, wall='4a2a2a', wall2='3a1e20', floor='3a2420', amb=.55); s.room(windows=0, floor_kind='planks')
    for i in range(7):  # 전구 두른 거울 일곱, 마지막은 덮개
        x = 40 + i * 52; y0, y1 = 18, 52
        s.fill(s.rect(x - 2, y0 - 2, x + 30, y1 + 2), hexc('2a1810'))
        if i == 6: s.fill(s.rect(x, y0, x + 28, y1), hexc('e8e4dc')); s.fill(s.rect(x, y0, x + 28, y1) & (s.X.astype(int) % 5 == 0), hexc('c8c0b4'))
        else: s.fill(s.rect(x, y0, x + 28, y1), hexc('6a7484'), lit=False); s.fill(s.line([(x + 4, y1 - 4), (x + 14, y0 + 4)]), hexc('c8d4e4'), .5, lit=False)
        for k in range(5): s.glowfill(s.disc(x + k * 7, y0 - 2, 1.2), hexc('ffe8b0'), 1.1)
        s.lamps.append((x + 14, y0, 30, hexc('ffe0a0'), .5))
        s.fill(s.rect(x - 4, 56, x + 32, 60), hexc('5a3a2a'))
    s.fill(s.line([(320, 40), (324, 52)]), hexc('8a6a40'), lit=False)  # 방패 끈
    s.fill(s.rect(200, 57, 214, 59), hexc('f4f0e4'), lit=False)  # 대본 한 쪽
    return s

# ===== 편도 (13차) =====
def price_tag(s, x, y, txt_w=6, col='f4e8c8'):
    s.fill(s.line([(x, y - 4), (x, y)]), hexc('8a7a5a'), .8, lit=False)
    s.fill(s.rect(x - 2, y, x + txt_w, y + 4), hexc(col), lit=False); s.fill(s.rect(x, y + 1, x + txt_w - 2, y + 2), hexc('8a2a2a'), .8, lit=False)

def brass_scale(s, cx, base, arm=70, tilt=0, col='b8904a', pans=True):
    s.fill(s.rect(cx - 3, base - 46, cx + 3, base), hexc(col)); s.fill(s.rect(cx + 1, base - 46, cx + 3, base), hexc(col) * .7)
    s.fill(s.rect(cx - 14, base - 4, cx + 14, base), hexc(col) * .8)
    s.fill(s.disc(cx, base - 48, 4), hexc(col) * 1.15)
    ya, yb = base - 48 - tilt, base - 48 + tilt
    s.fill(s.line([(cx - arm, ya), (cx + arm, yb)], 2), hexc(col))
    if pans:
        for x, y in ((cx - arm, ya), (cx + arm, yb)):
            for k in (-1, 1): s.fill(s.line([(x, y), (x + k * 16, y + 22)]), hexc(col) * .8, .8)
            s.fill(s.poly([(x - 18, y + 22), (x + 18, y + 22), (x + 13, y + 27), (x - 13, y + 27)]), hexc(col) * .9)
    s.fill(s.poly([(cx - 2, base - 52), (cx + 2, base - 52), (cx, base - 64)]), hexc('e8d090'))  # 바늘

def board(s, x0, y0, x1, y1, rows=3, txt='75'):
    s.fill(s.rect(x0 - 1, y0 - 1, x1 + 1, y1 + 1), hexc('0a0e0c'))
    s.fill(s.rect(x0, y0, x1, y1), hexc('101614'), lit=False)
    h = (y1 - y0) / rows
    for k in range(rows):
        y = y0 + 2 + k * h
        s.glowfill(s.rect(x0 + 2, y, x0 + 2 + (x1 - x0) * .45, y + 2), hexc('f0b040'), .7)
        s.glowfill(s.rect(x1 - 9, y, x1 - 7, y + 3) | s.rect(x1 - 5, y, x1 - 3, y + 3), hexc('f0b040'), .9)

@scene
def night_market():
    s = Scene('marchnight', 101); s.t = dict(s.t, amb=.5, lamp='ffb860')
    s.street(wins=.15, signs=['c8803a', '8a3a2a'], awnings=['5a2a2a', '3a3a5a'])
    for k in range(16):  # 아케이드 위 놋쇠 등과 값표
        x = 40 + k * 22 + (k % 3) * 3; y = 30 + (k % 4) * 6
        s.glowfill(s.disc(x, y, 2.2), hexc('ffc070'), 1.0); s.lamps.append((x, y, 34, hexc('ffb860'), .8))
        price_tag(s, x + 3, y + 4)
    s.fill(s.rect(0, 0, W, 4), hexc('2a2018')); s.fill(s.rect(0, 4, W, 6) & (s.X.astype(int) % 12 < 2), hexc('8a6a3a'))
    s.people([(110, 100, 1.4), (300, 99, 1.4), (180, 86, .9), (236, 88, 1.0)], col='1a1210')
    for x in (110, 300): s.fill(s.rect(x - 3, 86, x + 3, 89), hexc('b8904a'), .9)  # 저울 머리
    return s

@scene
def dept_store():
    s = Scene('april', 103); s.t = dict(s.t, wall='f4f0ea', wall2='e0d8cc', floor='e8e2d8', ceil='fbf8f4', trim='c8a868', amb=1.0)
    s.room(bx0=100, by0=6, bx1=310, by1=74, windows=0, floor_kind='tiles')
    for k in range(4):  # 층층이 보이는 매장 난간
        y = 14 + k * 14; s.fill(s.rect(100, y, 310, y + 2), hexc('c8a868')); s.glowfill(s.rect(104, y + 3, 306, y + 4), hexc('fff4d8'), .4)
    s.fill(s.poly([(150, 74), (176, 74), (230, 18), (214, 18)]), hexc('a8acb8')); s.fill(s.poly([(154, 72), (172, 72), (226, 20), (218, 20)]), hexc('d8dce4'))  # 에스컬레이터
    s.fill(s.rect(178, 60, 232, 64), hexc('e8e0ec')); s.fill(s.rect(178, 58, 232, 60), hexc('c83a5a'))  # 테이프 커팅 단상과 리본
    for x in (60, 350):
        s.fill(s.rect(x - 14, 50, x + 14, 80), hexc('f8f4f0')); s.glowfill(s.rect(x - 12, 52, x + 12, 66), hexc('fff0d8'), .6)
    for x in (140, 270): s.pendant(x, 4, r=60, k=.5)
    s.people([(170, 98, 1.4), (190, 96, 1.3), (240, 98, 1.4), (120, 92, 1.1), (290, 93, 1.1), (205, 80, .8)], col='3a3440')
    return s

@scene
def harvest_field():
    s = Scene('field73', 105); s.sky(horizon=58, cloud_y=(20, 40))
    s.skyline(60, 50, 7, haze=.7, color='b1', roofs=False, spires=0)
    F = s.ground(58)
    for k in range(-14, 15):  # 그루터기 줄
        s.fill(s.line([(VX + k * 6, 58), (VX + k * 40, H)]) & F & (s.noise(1, 1, 1, seed=k + 30) > .25), hexc('8a6a3a'), .7)
    for x, y, sc in ((70, 72, 1.0), (330, 76, 1.2), (250, 64, .6)):  # 짚단
        s.fill(s.disc(x, y, 8 * sc) & (s.Y < y + 3 * sc), hexc('e8c070')); s.fill(s.disc(x, y, 8 * sc) & (s.X > x + 3 * sc) & (s.Y < y + 3 * sc), hexc('b88a40'))
    for x, y, sc in ((140, 82, 1.4), (300, 64, .7), (40, 64, .6)):  # 허수아비
        s.fill(s.rect(x - .5 * sc, y - 22 * sc, x + .8 * sc, y), hexc('6a4a2a'))
        s.fill(s.rect(x - 9 * sc, y - 16 * sc, x + 9 * sc, y - 14.5 * sc), hexc('6a4a2a'))
        s.fill(s.poly([(x - 5 * sc, y - 15 * sc), (x + 5 * sc, y - 15 * sc), (x + 4 * sc, y - 6 * sc), (x - 4 * sc, y - 6 * sc)]), hexc('8a3a2a'))
        s.fill(s.disc(x, y - 19 * sc, 3 * sc), hexc('e8d098')); s.fill(s.poly([(x - 5 * sc, y - 20 * sc), (x + 5 * sc, y - 20 * sc), (x, y - 26 * sc)]), hexc('a87a3a'))
    s.fill(s.rect(360, 46, 384, 60), hexc('8a4a2a')); s.fill(s.poly([(356, 46), (388, 46), (372, 36)]), hexc('5a2a1a'))  # 먼 헛간
    for i in range(30):  # 날아오르는 놋쇠 메뚜기 몇 마리
        r = np.random.default_rng(i + 200); x, y = 205 + r.normal(0, 60), 40 + r.normal(0, 8)
        if i < 10: s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('ffd080'), .6)
    return s

@scene
def barn():
    s = Scene('field73', 107); s.t = dict(s.t, amb=.66); s.room(bx0=120, by0=16, bx1=290, by1=72, windows=1, win_kind='rect', win_y=(24, 44), floor_kind='planks')
    for x in (110, 300): s.fill(s.rect(x - 4, 0, x + 4, 90), hexc('5a3a22'))
    s.fill(s.poly([(0, 70), (100, 60), (110, 90), (0, H)]), hexc('d8b060')); s.fill(s.poly([(0, 70), (100, 60), (110, 90), (0, H)]) & (s.noise(1, 2, 1, seed=3) > .55), hexc('b88a40'))  # 건초
    s.fill(s.rect(170, 66, 240, 70), hexc('6a4a2a')); s.fill(s.rect(174, 70, 178, 80) | s.rect(232, 70, 236, 80), hexc('4a3018'))  # 낮은 상
    s.fill(s.rect(196, 62, 204, 66), hexc('d8c8a8')); s.fill(s.rect(210, 63, 216, 66), hexc('f4f0e8'))  # 냄비와 사진
    for k in range(6): s.fill(s.rect(150 + k * 14, 78, 160 + k * 14, 82), hexc('3a4a6a' if k % 2 else '6a3a3a'))  # 침낭 여섯
    s.lamp(205, 40, r=70, post=False); s.fill(s.line([(205, 16), (205, 37)]), hexc('3a2a1a'))
    return s

@scene
def station_hall():
    s = Scene('station74', 109); s.room(bx0=60, by0=4, bx1=350, by1=70, windows=0, floor_kind='tiles')
    for x0 in (80, 160, 250): board(s, x0, 10, x0 + 70, 26)
    brass_scale(s, VX, 86, arm=80, tilt=6)
    for x in (VX - 80,): pass
    s.people([(VX + 76, 62, .8), (VX + 82, 62, .8), (VX + 88, 62, .8), (VX + 70, 62, .8), (VX + 94, 62, .8)], col='8a8e88')  # 반대쪽 접시의 석상 다섯
    for k in range(6): s.fill(s.rect(20 + k * 6, 76, 24 + k * 6, 92), hexc('8a8e88'), .8)  # 개찰구
    for k in range(6): s.fill(s.rect(360 + k * 6, 76, 364 + k * 6, 92), hexc('8a8e88'), .8)
    for x in (110, 300): s.fill(s.rect(x - 20, 2, x + 20, 4), hexc('f0fff4'), lit=False); s.lamps.append((x, 4, 110, hexc('e0f8e8'), .9))
    return s

@scene
def station_track():
    s = Scene('station74', 111); s.t = dict(s.t, amb=.45)
    s.fill(np.ones((H, W), bool), hexc('0c1210'), lit=False)
    for r_, c in ((120, '1a2420'), (90, '141c1a'), (60, '0e1412'), (34, '080c0a')):  # 터널 아치
        m = (((s.X - VX) / r_) ** 2 + ((s.Y - 70) / (r_ * .75)) ** 2 < 1); s.fill(m, hexc(c), lit=False)
    for sg in (-1, 1):
        s.fill(s.line([(VX + sg * 6, 70), (VX + sg * 70, H)], 1), hexc('b8b0a0'))
    for k in range(10):
        y = 70 + k * k * .35 + k; w = 8 + k * 9
        s.fill(s.rect(VX - w, y, VX + w, y + 1 + k * .2), hexc('3a2a1e'))
    for k, x in enumerate((60, 120, 290, 350)):  # 벽 신호등
        s.glowfill(s.disc(x, 40 + k % 2 * 6, 2), hexc('f04a3a' if k % 2 else '4af08a'), 1.0); s.lamps.append((x, 40 + k % 2 * 6, 40, hexc('f04a3a' if k % 2 else '4af08a'), .7))
    s.fill(s.rect(240, 78, 262, 84), hexc('8a6a3a')); s.fill(s.rect(244, 74, 258, 78), hexc('c8a060'))  # 놓인 가방
    return s

@scene
def station_office():
    s = Scene('station74', 113); s.t = dict(s.t, wall='6a7a6a', wall2='4a5a4c', floor='4a4438'); s.room(windows=1, win_kind='rect', win_y=(22, 46), floor_kind='planks')
    s.fill(s.rect(150, 62, 260, 68), hexc('6a4a2a')); s.fill(s.rect(156, 68, 160, 84) | s.rect(250, 68, 254, 84), hexc('4a3018'))
    s.fill(s.rect(170, 56, 200, 62), hexc('e8dcc0')); s.fill(s.rect(184, 56, 186, 62), hexc('8a6a3a'))  # 펼친 장부
    s.fill(s.rect(220, 58, 236, 62), hexc('3a4a3a'))
    s.fill(s.disc(250, 26, 9), hexc('e8e0c8')); s.fill(s.disc(250, 26, 9) & ~s.disc(250, 26, 8), hexc('b8904a'))  # 벽시계
    s.fill(s.line([(250, 26), (250, 20)]) | s.line([(250, 26), (254, 28)]), hexc('1a1a1a'), lit=False)
    s.shelves(-1, '4a3a2a'); s.lamp(205, 44, r=60, post=False)
    for k in range(5): s.fill(s.rect(300 + k * 8, 30, 306 + k * 8, 38), hexc('2a2a2a')); s.fill(s.rect(301 + k * 8, 38, 305 + k * 8, 40), hexc('c8b080'))  # 걸린 모자 다섯
    return s

@scene
def station_platform():
    s = Scene('station74', 115); s.t = dict(s.t, amb=.66); s.room(bx0=40, by0=6, bx1=370, by1=60, windows=0, floor_kind='tiles')
    s.fill(s.rect(0, 30, W, 64), hexc('2a4a3a')); s.fill(s.rect(0, 34, W, 46) & (s.X.astype(int) % 30 < 22), hexc('e8f0d0'), lit=False)  # 열차 창
    s.glowfill(s.rect(0, 34, W, 46) & (s.X.astype(int) % 30 < 22), hexc('fff4c8'), .4)
    s.fill(s.rect(0, 30, W, 32), hexc('b8904a'))
    s.fill(s.rect(0, 64, W, 67), hexc('f0d040'), .8)  # 안전선
    board(s, 170, 10, 240, 22, rows=2)
    s.people([(150, 98, 1.5), (174, 96, 1.4), (240, 97, 1.4), (264, 99, 1.5)], col='1a2220')
    for x in (100, 310): s.lamps.append((x, 8, 120, hexc('e0f8e8'), .8))
    return s

@scene
def airport():
    s = Scene('april', 117); s.t = dict(s.t, wall='e8ecf0', wall2='c8d0d8', floor='d8dce0', ceil='f4f6f8', trim='4d63ac')
    s.room(bx0=60, by0=8, bx1=350, by1=70, windows=0, floor_kind='tiles')
    win = s.rect(60, 8, 351, 50); s.fill(win, s.vgrad([(8, hexc('8cb8e4')), (50, hexc('e0ecf4'))]), lit=False)
    for x in range(60, 351, 24): s.fill(s.rect(x, 8, x + 1, 50), hexc('8a96a8'))
    s.fill(s.poly([(200, 34), (300, 30), (310, 34), (210, 38)]), hexc('f4f6fa')); s.fill(s.poly([(240, 34), (262, 22), (268, 22), (256, 34)]), hexc('dce2ea'))  # 비행기
    s.fill(s.poly([(296, 30), (306, 22), (310, 22), (304, 31)]), hexc('4d63ac'))
    s.fill(s.rect(60, 50, 351, 70), hexc('d8dee6'))
    board(s, 150, 52, 260, 66, rows=3)
    for x in (30, 380): s.fill(s.rect(x - 14, 60, x + 14, 64), hexc('4d63ac'))
    s.people([(120, 98, 1.5), (134, 96, 1.4), (290, 97, 1.4), (200, 84, .9), (230, 86, 1.0)], col='2a2e40')
    s.fill(s.rect(124, 92, 130, 100), hexc('3a3e52'))  # 캐리어
    return s


# ===== 판결이 나지 않는 도시 (14차) =====
# 시간대 원칙: 11월 서울 낮 nov / 저녁 novdusk / 밤 novnight
#  청운동 게이트(3년 전 상가를 베낀 곳): 잿빛 ash
#  74층 판결이 나지 않는 도시: 은빛 하늘·석회암 city74 / 밤의 검은 물결 city74n
def ginkgo(s, x, base, h, seed=0, k=1.0, fallen=True):
    # 11월 은행나무: 짙은 줄기, 노란 잎 덩어리, 바닥에 떨어진 잎
    r = np.random.default_rng(seed)
    s.fill(s.rect(x - 1.2 * k, base - h, x + 1.2 * k, base), hexc('4a3a30'))
    for j in range(16):
        bx = x + r.normal(0, 6 * k); by = base - h + r.normal(4, 5) * k
        s.fill(s.disc(bx, by, (3.2 + r.random() * 2.4) * k), hexc(['f0c43a', 'e8b02a', 'f8d860', 'd89a22'][j % 4]), .95)
    if fallen:
        for j in range(26):
            px, py = x + r.normal(0, 14 * k), base + r.uniform(-1, 4) * k
            s.fill(s.rect(px, py, px + 1 + (j % 3 == 0), py + 1), hexc(['f0c43a', 'e8b02a', 'f8d860'][j % 3]), .9)

def leaves(s, mask, n=220, seed=1, cols=('f0c43a', 'e8b02a', 'c8862a', 'f8d860')):
    r = np.random.default_rng(seed); ys, xs = np.nonzero(mask)
    if not len(xs): return
    for j in range(n):
        i = r.integers(0, len(xs)); x, y = xs[i], ys[i]
        s.fill(s.rect(x, y, x + 1 + (j % 4 == 0), y + 1), hexc(cols[j % len(cols)]), .85)

def fence(s, x0, x1, y0, y1, col='d8d8d4', post='8a8a88'):
    s.fill(s.rect(x0, y0, x1, y1), hexc(col))
    for x in np.arange(x0, x1, 18): s.fill(s.rect(x, y0, x + 1, y1), hexc(post))
    s.fill(s.rect(x0, y0, x1, y0 + 1), hexc(post)); s.fill(s.rect(x0, y1 - 2, x1, y1), hexc(col) * .8)
    s.fill(s.rect(x0, y0, x1, y1) & (s.noise(2, 4, 2, seed=int(x0)) > .66), hexc(col) * .86, .8)

def tape(s, x0, y0, x1, y1):
    m = s.line([(x0, y0), (x1, y1)], 2)
    s.fill(m, hexc('f0d020')); s.fill(m & ((s.X.astype(int) // 4) % 2 == 0), hexc('1a1a1a'), .9)

def masked(s, spots, body='8a8478', mask='f4f2ec'):
    # 74층 시민: 회색 옷, 흰 가면
    for x, y, sc in spots:
        s.people([(x, y, sc)], col=body)
        s.fill(s.disc(x, y - 8.5 * sc, 1.25 * sc), hexc(mask), lit=False)

def clockface(s, cx, cy, r, a=0.0, rim='3a3a3a', face='e8e8e4', hand='1a1a1a'):
    s.fill(s.disc(cx, cy, r), hexc(rim)); s.fill(s.disc(cx, cy, r - 1), hexc(face))
    s.fill(s.line([(cx, cy), (cx + np.sin(a) * (r - 2), cy - np.cos(a) * (r - 2))]), hexc(hand), lit=False)
    s.fill(s.line([(cx, cy), (cx + np.sin(a * 7) * (r - 3) * .6, cy - np.cos(a * 7) * (r - 3) * .6)]), hexc(hand), lit=False)

def tubes(s, xs, y=3, w=24, k=.8):
    for x in xs:
        s.glowfill(s.rect(x - w / 2, y, x + w / 2, y + 1), hexc('f4f8ff'), 1.0); s.lamps.append((x, y + 2, 70, hexc('eef4ff'), k))

def debris(s, n, cx, cy, sx, sy, seed=0, col='4a4a4a'):
    r = np.random.default_rng(seed)
    for _ in range(n):
        x, y = cx + r.normal(0, sx), cy + r.normal(0, sy); w = r.integers(1, 4); h = r.integers(1, 3)
        s.fill(s.rect(x, y, x + w, y + h), hexc(col) * r.uniform(.8, 1.2))

@scene
def guro_market():
    s = Scene('nov', 201); s.street(wins=.25, signs=['c83a3a', 'e8a040', 'd83a2a', '3a8a5a'], awnings=['c83a3a', '3a6aa8', 'e8a040', '3a8a5a'])
    for x, w in [(48, 26), (96, 20), (318, 22), (362, 28)]:  # 배추 더미
        m = s.poly([(x - w, 92), (x - w * .6, 82), (x, 78), (x + w * .6, 82), (x + w, 92)])
        s.fill(m, hexc('9ac060')); s.fill(m & (s.noise(1, 1, 2, seed=x) > .52), hexc('e8eccc')); s.fill(m & (s.Y > 89), hexc('6a8a3a'))
    for x in (150, 262): ginkgo(s, x, 76, 26, x, .8)
    s.fill(s.rect(186, 80, 198, 88), hexc('6a5040')); steam(s, 192, 76, 4, .4)  # 붕어빵 노점
    s.fill(s.rect(184, 76, 200, 80), hexc('c83a3a'))
    s.people([(120, 100, 1.4), (136, 98, 1.2), (280, 99, 1.3), (210, 86, .9), (232, 88, 1.0), (250, 93, 1.1)], col='3a3440')
    leaves(s, s.rect(140, 74, 270, 100), 90, 3)
    return s

@scene
def gamsik():
    s = Scene('nov', 203); s.t = dict(s.t, wall='c8ccd0', wall2='aab0b6', floor='8a9096', ceil='d8dce0', trim='4a5a7a', amb=.86)
    s.room(bx0=120, by0=14, bx1=290, by1=70, windows=0, floor_kind='tiles')
    for side in (-1, 1):  # 유품 보관함 칸
        for k in range(5):
            x0 = 8 + k * 20 if side < 0 else W - 26 - k * 20
            for j in range(5):
                y = 14 + j * 13 + k * 1.4
                s.fill(s.rect(x0, y, x0 + 17, y + 11), hexc('9aa2aa')); s.fill(s.rect(x0 + 1, y + 1, x0 + 16, y + 10), hexc('b8c0c8'))
                s.fill(s.rect(x0 + 6, y + 4, x0 + 11, y + 6), hexc('f4f0e0'), lit=False)
    s.fill(s.rect(150, 58, 260, 64), hexc('c8ccd4')); s.fill(s.rect(150, 57, 260, 58), hexc('e8ecf0'))  # 스테인리스 감식대
    s.fill(s.rect(154, 64, 157, 82) | s.rect(253, 64, 256, 82), hexc('6a7078'))
    s.fill(s.rect(168, 54, 196, 58), hexc('e8e4d8'), lit=False)  # 흰 천
    clockface(s, 182, 55, 3, 1.2, rim='8a7a5a', face='f0ecd8')  # 손목시계
    s.fill(s.rect(178, 55, 179, 58) | s.rect(185, 55, 186, 58), hexc('3a2a1a'))
    s.fill(s.rect(222, 53, 236, 58), hexc('f4f4f4')); s.fill(s.rect(224, 52, 234, 53), hexc('3a6ac8'))  # 장갑 상자
    tubes(s, [160, 250], 15, 30, .3)
    s.fill(s.rect(190, 20, 220, 30), hexc('3a3e48')); s.fill(s.rect(192, 22, 218, 28), hexc('d8dce4'), lit=False)  # 표지판
    return s

@scene
def oneroom():
    s = Scene('nov', 205); s.t = dict(s.t, wall='e8e0d0', wall2='cfc4b0', floor='c89a6a', ceil='f2ece2', trim='8a6a50')
    s.room(bx0=130, by0=12, bx1=300, by1=70, windows=0, floor_kind='planks')
    wm = s.rect(170, 20, 250, 54); s.fill(wm, s.vgrad([(20, hexc('93b8e0')), (54, hexc('e8e4dc'))]), lit=False)  # 창: 골목 끝 펜스
    s.fill(s.rect(170, 38, 250, 54), hexc('b0a898'), lit=False); s.fill(s.rect(176, 30, 196, 54) | s.rect(226, 28, 250, 54), hexc('a49a8a'), lit=False)
    s.fill(s.rect(198, 44, 226, 54), hexc('d8d8d4'), lit=False); s.fill(s.rect(198, 44, 226, 45), hexc('8a8a88'), lit=False)
    s.fill(s.disc(244, 34, 5), hexc('f0c43a'), lit=False)
    s.fill(s.rect(209, 20, 211, 54) | s.rect(170, 36, 250, 37), hexc('8a6a50')); s.fill(s.rect(168, 54, 252, 56), hexc('8a6a50'))
    s.rgb += (s.poly([(170, 70), (250, 70), (290, 92), (150, 92)]) * .1)[..., None] * hexc('fff0c8')
    s.fill(s.rect(20, 78, 120, 92), hexc('6a7a96')); s.fill(s.rect(20, 74, 50, 80), hexc('f0ece4'))  # 이불
    s.fill(s.rect(170, 72, 240, 76), hexc('d8d0c0')); s.fill(s.rect(174, 76, 176, 86) | s.rect(234, 76, 236, 86), hexc('8a8a8a'))  # 접이식 탁자
    s.fill(s.rect(196, 68, 204, 72), hexc('f8f4ec')); s.fill(s.rect(212, 70, 226, 72), hexc('3a3a4a'))
    s.fill(s.rect(318, 20, 330, 60), hexc('1a1a20')); s.fill(s.rect(322, 16, 326, 20), hexc('6a6a6a'))  # 걸린 검은 코트
    s.fill(s.rect(350, 70, 390, 82), hexc('e8e4dc')); s.fill(s.rect(354, 66, 386, 70), hexc('c8c0b0'))  # 신발장과 안내 책자
    s.fill(s.rect(360, 62, 376, 66), hexc('3a6ac8')); s.fill(s.rect(361, 62, 375, 63), hexc('f4f4f8'), .7)
    s.lamps.append((210, 36, 90, hexc('fff4dc'), .6))
    return s

@scene
def cheongun_cordon():
    s = Scene('nov', 207); s.street(wins=.05, signs=['8a8a8a', 'a87a5a'], awnings=['8a7a6a', '6a6a7a'])
    fence(s, 168, 242, 52, 72)
    tape(s, 120, 82, 290, 80); tape(s, 150, 76, 262, 75)
    for x in (130, 160, 250, 280): s.fill(s.poly([(x - 3, 90), (x + 3, 90), (x, 82)]), hexc('f07a2a')); s.fill(s.rect(x - 2, 86, x + 2, 87), hexc('ffffff'))
    s.fill(s.rect(300, 70, 350, 90), hexc('e8ecf0')); s.fill(s.rect(304, 72, 322, 80), hexc('8aa4c8'))  # 지휘 차량
    s.fill(s.rect(300, 80, 350, 82), hexc('3a5aa8')); s.glowfill(s.rect(318, 68, 324, 70), hexc('ff4a4a'), .8); s.glowfill(s.rect(326, 68, 332, 70), hexc('4a7aff'), .8)
    s.fill(s.disc(310, 91, 3) | s.disc(340, 91, 3), hexc('1a1a1a'))
    for x in (60, 366): ginkgo(s, x, 84, 40, x, 1.1)
    s.people([(286, 98, 1.4), (110, 99, 1.3), (200, 74, .7)], col='2a2e3e')
    leaves(s, s.rect(0, 84, W, H), 160, 7)
    return s

@scene
def empty_lot():
    s = Scene('nov', 209); s.t = dict(s.t, amb=.94); s.sky(cloud_y=(18, 36))
    s.skyline(60, 30, 41, .35, 'b1', 0, wins=0, roofs=False, x0=0, x1=140)
    s.skyline(60, 26, 43, .35, 'b2', 0, wins=0, roofs=False, x0=270, x1=W)
    s.skyline(62, 48, 45, .6, 'b1', 0, wins=0, roofs=False, x0=140, x1=270)
    s.ground(66)
    fence(s, 20, 390, 48, 78)
    s.fill(s.rect(20, 44, 390, 48) & (s.noise(1, 3, 2, seed=5) > .55), hexc('9a9068'), .9)  # 펜스 위로 보이는 마른 풀
    s.fill(s.rect(150, 54, 260, 64), hexc('f4f4f0')); s.fill(s.rect(150, 54, 260, 56), hexc('3a5aa8'))  # 안내판
    s.fill(s.rect(160, 58, 250, 59) | s.rect(170, 61, 240, 62), hexc('6a6a70'), .8, lit=False)
    s.fill(s.rect(386, 60, 398, 70), hexc('3a6a3a')); s.fill(s.disc(392, 58, 4) & (s.noise(1, 1, 1, seed=9) > .3), hexc('f4f0e4'))  # 국화 다발
    s.fill(s.rect(390, 62, 394, 64), hexc('f0f0f8'))
    ginkgo(s, 40, 82, 46, 4, 1.1)
    s.fill(s.rect(0, 78, W, 82), hexc('8a8680')); s.people([(300, 96, 1.3)], col='3a3440')
    leaves(s, s.rect(0, 78, W, H), 140, 11)
    return s

@scene
def ruin_mall():
    s = Scene('ash', 211); s.room(bx0=170, by0=30, bx1=240, by1=60, windows=0, floor_kind='tiles')
    bx0, by0, bx1, by1 = 170, 30, 240, 60
    for side in (-1, 1):  # 양쪽 가게 셔터
        for k in range(5):
            t0, t1 = k / 5, (k + .82) / 5
            xa = t0 * bx0 if side < 0 else W - t0 * (W - bx1); xb = t1 * bx0 if side < 0 else W - t1 * (W - bx1)
            ya = lambda t: (by0 + 14) * t + 30 * (1 - t); yb = lambda t: by1 * t + H * (1 - t)
            m = s.poly([(xa, ya(t0)), (xb, ya(t1)), (xb, yb(t1)), (xa, yb(t0))])
            s.fill(m, hexc('7a7a78')); s.fill(m & (s.Y.astype(int) % 3 == 0), hexc('5a5a58'), .8)
            sg = s.poly([(xa, ya(t0) - 8 * (1 - t0) - 2), (xb, ya(t1) - 8 * (1 - t1) - 2), (xb, ya(t1)), (xa, ya(t0))])
            s.fill(sg, hexc(['9a9a96', 'b0b0ac', '8a8a88'][k % 3]))
    s.fill(s.poly([(176, 32), (234, 32), (232, 38), (178, 38)]), hexc('c8c8c4'))  # 현수막 ‘개업 30주년’
    s.fill(s.rect(186, 34, 224, 35), hexc('6a6a68'), lit=False)
    tubes(s, [205], 30, 22, .7)
    debris(s, 60, 205, 48, 40, 14, 3, '3a3a3a')
    s.fill(s.rect(140, 0, 270, 3), hexc('2a2a2c'))
    return s

@scene
def clock_shop():
    s = Scene('ash', 213); s.room(bx0=110, by0=10, bx1=300, by1=66, windows=0, floor_kind='planks')
    r = np.random.default_rng(4)
    for j in range(4):  # 벽 가득 멈춘 시계
        for i in range(9):
            x = 122 + i * 21 + (j % 2) * 6; y = 18 + j * 12
            if x > 292: continue
            clockface(s, x, y, 4 + (i + j) % 3, r.uniform(0, 6.28), rim='4a4a48', face='bcbcb8')
    for side in (-1, 1):
        for k in range(3):
            x = 30 + k * 28 if side < 0 else W - 30 - k * 28
            s.fill(s.rect(x - 6, 20 + k * 4, x + 6, 70), hexc('5a5a58')); clockface(s, x, 30 + k * 4, 5, k * 1.3, rim='4a4a48', face='c8c8c4')
            s.fill(s.disc(x, 52 + k * 2, 2.5), hexc('8a8a88'))  # 괘종 추
    s.fill(s.rect(140, 66, 270, 82), hexc('6a6a68')); s.fill(s.rect(142, 66, 268, 72), hexc('b8c0c4'), .6, lit=False)  # 유리 진열장
    for x in (160, 186, 212, 238): clockface(s, x, 70, 2.5, x * .1, rim='3a3a3a', face='d8d8d4')
    clockface(s, 205, 24, 7, 2.8, rim='2a2a2a', face='e8e8e0')  # 가운데 하나만 또렷하다
    s.glowfill(s.disc(205, 24, 6), hexc('ffffff'), .25)
    s.pendant(205, 4, r=70, k=.6)
    return s

@scene
def mgmt_office():
    s = Scene('ash', 215); s.room(bx0=120, by0=14, bx1=290, by1=68, windows=1, win_kind='rect', win_y=(20, 44), floor_kind='tiles')
    screens(s, [(20, 56), (62, 98)], 22, 42, '6a6a6a'); screens(s, [(20, 56), (62, 98)], 46, 64, '5a5a5a')
    for x0 in (20, 62):
        for y0 in (22, 46):
            s.fill(s.rect(x0, y0, x0 + 36, y0 + 18) & (s.noise(1, 1, 1, seed=x0 + y0) > .5), hexc('a8a8a8'), .5, lit=False)
    s.fill(s.rect(150, 60, 260, 66), hexc('6a6a66')); s.fill(s.rect(154, 66, 158, 82) | s.rect(252, 66, 256, 82), hexc('4a4a48'))
    s.fill(s.rect(214, 52, 230, 60), hexc('2a2a2a')); s.fill(s.rect(226, 44, 227, 52), hexc('2a2a2a'))  # 무전기
    s.glowfill(s.rect(216, 54, 220, 56), hexc('e0e0e0'), .7)
    s.fill(s.rect(310, 18, 380, 56), hexc('c8c8c0')); s.fill(s.rect(312, 20, 378, 54) & (s.noise(1, 2, 1, seed=3) > .5), hexc('9a9a94'), .8)  # 상가 배치도
    s.fill(s.rect(340, 34, 346, 40), hexc('5a5a58'))
    s.fill(s.rect(180, 14, 200, 18), hexc('3a3a3a')); clockface(s, 190, 30, 6, 4.8, rim='3a3a3a', face='c8c8c4')
    tubes(s, [205], 15, 26, .6)
    return s

@scene
def academy_hall():
    s = Scene('ash', 217); s.room(bx0=176, by0=30, bx1=234, by1=62, windows=0, floor_kind='tiles')
    bx0, by0, bx1, by1 = 176, 30, 234, 62
    for side in (-1, 1):  # 교실 문과 아이들 그림
        for k in range(4):
            t0, t1 = (k + .15) / 4.6, (k + .55) / 4.6
            xa = t0 * bx0 if side < 0 else W - t0 * (W - bx1); xb = t1 * bx0 if side < 0 else W - t1 * (W - bx1)
            ya = lambda t: (by0 + 6) * t + 10 * (1 - t); yb = lambda t: by1 * t + H * (1 - t)
            s.fill(s.poly([(xa, ya(t0)), (xb, ya(t1)), (xb, yb(t1)), (xa, yb(t0))]), hexc('6a6a66'))
            s.fill(s.poly([(xa, ya(t0) + 3), (xb, ya(t1) + 2), (xb, ya(t1) + 8 * (1 - t1) + 2), (xa, ya(t0) + 8 * (1 - t0) + 3)]), hexc('b8b8b0'), lit=False)
            t2, t3 = (k + .62) / 4.6, (k + .92) / 4.6
            xc = t2 * bx0 if side < 0 else W - t2 * (W - bx1); xd = t3 * bx0 if side < 0 else W - t3 * (W - bx1)
            for j in range(2):
                yy = lambda t: ya(t) + (12 + j * 10) * (1 - t) + 4
                s.fill(s.poly([(xc, yy(t2)), (xd, yy(t3)), (xd, yy(t3) + 6 * (1 - t3)), (xc, yy(t2) + 6 * (1 - t2))]), hexc(['d0d0c8', 'a8a8a0'][j]))
    s.fill(s.rect(196, 40, 214, 46), hexc('d8d8d0'), lit=False)  # 비상구 표시
    tubes(s, [205], 31, 20, .7); tubes(s, [110, 300], 3, 30, .5)
    s.fill(s.rect(196, 82, 214, 86), hexc('8a8a86')); s.fill(s.rect(200, 76, 210, 82), hexc('9a9a96'))  # 떨어진 실내화 가방
    return s

@scene
def atrium():
    s = Scene('ash', 219); s.t = dict(s.t, amb=.74); s.room(bx0=90, by0=6, bx1=320, by1=74, windows=0, floor_kind='tiles')
    s.fill(s.rect(90, 34, 320, 37), hexc('8a8a86')); s.fill(s.rect(90, 30, 320, 31), hexc('aaaaa6'))  # 2층 난간
    for x in range(92, 320, 6): s.fill(s.rect(x, 31, x + 1, 34), hexc('9a9a96'))
    st = s.poly([(120, 74), (150, 74), (230, 36), (214, 36)]); s.fill(st, hexc('7a7a76'))  # 중앙 계단
    for k in range(14):
        t = k / 14; y = 74 - t * 38; xl = 120 + t * 94; xr = 150 + t * 80
        s.fill(s.rect(xl, y, xr, y + 1), hexc('9a9a96'))
    s.fill(s.poly([(250, 6), (300, 6), (296, 22), (262, 26)]), hexc('2a2a2c'))  # 무너진 천장 구멍
    debris(s, 140, 230, 46, 46, 18, 9, '5a5a58')  # 공중에 멈춘 잔해
    debris(s, 30, 280, 18, 14, 6, 11, '3a3a3a')
    for i in range(6): s.fill(s.line([(260 + i * 8, 8), (240 + i * 10, 74)]), hexc('e8e8e4'), .12, lit=False)  # 먼지 빛줄기
    s.lamps.append((280, 12, 140, hexc('f0f0ea'), .7))
    s.people([(170, 96, 1.4)], col='3a3a3c')
    return s

@scene
def police_office():
    s = Scene('nov', 221); s.t = dict(s.t, wall='d8d4c8', wall2='bcb6a8', floor='8a8a80', ceil='e4e2dc', trim='4a5a7a', amb=.9)
    s.room(windows=3, win_kind='rect', win_y=(16, 46), floor_kind='tiles')
    for x0, y0, x1, y1 in s.wins:  # 블라인드
        s.fill(s.rect(x0, y0, x1, y1) & (s.Y.astype(int) % 2 == 0), hexc('e8e4d8'), .7, lit=False)
    for row, (y, n, w) in enumerate([(64, 4, 22), (80, 3, 34)]):
        s.desk_row(n, y, w, 6, '6a6a62', 'b8b4a8', gap=.5)
        for i in range(n):
            x = VX + (i - (n - 1) / 2) * w * 1.5
            s.fill(s.rect(x - 5, y - 8, x + 5, y - 1), hexc('2a2e36')); s.glowfill(s.rect(x - 4, y - 7, x + 4, y - 2), hexc('8ab0d8'), .4)
            s.fill(s.rect(x + 6, y - 6, x + 11, y), hexc('d8c8a0'))  # 서류 더미
    s.fill(s.rect(14, 22, 70, 52), hexc('f4f4f0')); s.fill(s.rect(18, 26, 60, 27) | s.rect(18, 32, 52, 33) | s.rect(18, 40, 64, 41), hexc('3a4a8a'), .6, lit=False)  # 화이트보드
    s.fill(s.rect(350, 40, 372, 80), hexc('8a8a8a')); s.glowfill(s.rect(354, 44, 368, 54), hexc('e8d8a0'), .4)  # 자판기
    tubes(s, [150, 260], 6, 34, .6)
    return s

@scene
def officetel():
    s = Scene('nov', 223); s.t = dict(s.t, wall='f0eee8', wall2='d8d4cc', floor='b8a890', ceil='f6f4f0', trim='6a6a72')
    s.room(bx0=110, by0=10, bx1=300, by1=72, windows=0, floor_kind='planks')
    wm = s.rect(116, 14, 294, 66); s.fill(wm, s.vgrad([(14, hexc('7aa4d8')), (52, hexc('cfdcea')), (66, hexc('e8e4dc'))]), lit=False)
    r = np.random.default_rng(61); x = 116
    while x < 294:  # 강 건너 건물들
        w = r.integers(5, 14); h = r.integers(30, 42); s.fill(s.rect(x, h, min(x + w, 294), 44), s.haze(.6)('b2'), lit=False); x += w
    s.fill(s.rect(116, 44, 294, 54), hexc('8aa8c4'), lit=False); s.fill(s.rect(116, 44, 294, 45), hexc('c8d8e8'), lit=False)  # 한강
    s.fill(s.rect(116, 54, 294, 66), hexc('7a7c84'), lit=False); s.fill(s.rect(116, 54, 294, 56), hexc('c8a84a'), lit=False)  # 강변 둔치와 은행잎
    s.fill(s.rect(116, 60, 294, 61) & (s.X.astype(int) % 9 < 5), hexc('e8e8ec'), .7, lit=False)  # 강변북로
    white_tower(s, 222, w=10, top=14, base=46, glow=.3)
    for x in (174, 236): s.fill(s.rect(x, 14, x + 1, 66), hexc('6a6a72'))
    s.fill(s.rect(30, 66, 90, 72), hexc('c8c4bc')); s.fill(s.rect(34, 72, 36, 90) | s.rect(84, 72, 86, 90), hexc('8a8a8a'))  # 책상
    s.fill(s.rect(52, 62, 58, 66), hexc('f4f0e8')); s.fill(s.rect(64, 64, 80, 66), hexc('3a3a4a'))  # 머그, 수첩
    s.fill(s.rect(330, 30, 380, 34), hexc('c8c4bc'))  # 장갑 선반
    for i, c in enumerate(['f4f4f0', '3a6ac8', '6a4a3a']): s.fill(s.rect(334 + i * 15, 26, 344 + i * 15, 30), hexc(c))
    s.fill(s.rect(310, 80, 400, 92), hexc('e8e6e0')); s.fill(s.rect(310, 76, 330, 80), hexc('f8f8f4'))  # 침대
    return s

@scene
def records_room():
    s = Scene('nov', 225); s.t = dict(s.t, wall='e4e0d4', wall2='ccc6b6', floor='9a8e7a', ceil='ece8e0', trim='5a6a8a')
    s.room(bx0=130, by0=12, bx1=280, by1=70, windows=1, win_kind='rect', win_y=(18, 48), floor_kind='tiles')
    s.shelves(-1, '7a7e86'); s.shelves(1, '7a7e86')
    s.fill(s.rect(160, 62, 250, 66), hexc('b8a888')); s.fill(s.rect(164, 66, 166, 80) | s.rect(244, 66, 246, 80), hexc('6a5a4a'))
    for k in range(4): s.fill(s.rect(170 + k * 8, 56 - k * 0, 178 + k * 8, 62), hexc(['d8c8a0', 'c8b890', 'e0d4b4', 'b8a880'][k]))  # 각 맞춘 서류철
    s.fill(s.rect(220, 58, 236, 62), hexc('f8f4ec')); s.fill(s.rect(222, 59, 234, 60), hexc('3a3a5a'), .6, lit=False)  # 편지지
    tubes(s, [205], 13, 40, .5)
    return s

@scene
def memorial_park():
    s = Scene('nov', 227); s.sky(cloud_y=(14, 30)); s.skyline(50, 34, 51, .7, 'b3', 0, wins=0, roofs=False)
    hill = s.poly([(0, 52), (120, 46), (260, 44), (W, 50), (W, H), (0, H)]); s.fill(hill, hexc('8a8a5a'))
    s.fill(hill & (s.noise(3, 2, 2, seed=2) > .55), hexc('c8a84a'), .8)
    for row in range(4):  # 돌판 줄
        y = 54 + row * 10; n = 12 + row * 2
        for i in range(n):
            x = 20 + i * (370 / n) + (row % 2) * 8; sc = .7 + row * .25
            s.fill(s.rect(x, y - 5 * sc, x + 6 * sc, y), hexc('b8b8b4')); s.fill(s.rect(x, y - 5 * sc, x + 6 * sc, y - 4.4 * sc), hexc('e0e0dc'))
            if (i + row) % 5 == 0: s.fill(s.disc(x + 3 * sc, y + .5, 1.2 * sc), hexc('f4f0e4'))
    path = s.poly([(190, 52), (220, 52), (260, H), (150, H)]); s.fill(path, hexc('c8c0b0')); leaves(s, path, 120, 5)
    for x, b, h, k in [(40, 70, 40, 1.2), (110, 60, 30, .9), (300, 62, 32, .9), (370, 74, 44, 1.3), (160, 56, 22, .7), (250, 56, 22, .7)]:
        ginkgo(s, x, b, h, x, k)
    leaves(s, s.rect(0, 70, W, H), 260, 9)
    s.people([(214, 92, 1.3), (232, 88, 1.1)], col='1a1a20')
    return s

# ----- 74층 판결이 나지 않는 도시 -----
@scene
def city_gate():
    s = Scene('city74', 231); s.sky(cloud_y=(16, 34))
    wall = s.rect(0, 22, W, 84); s.fill(wall, hexc('c8c0b0'))
    s.fill(wall & ((s.X.astype(int) + (s.Y.astype(int) // 6) * 7) % 14 == 0), hexc('a8a090'), .8); s.fill(wall & (s.Y.astype(int) % 6 == 0), hexc('aaa292'), .7)
    for x in range(0, W, 14): s.fill(s.rect(x, 16, x + 8, 22), hexc('c8c0b0'))  # 성가퀴
    arch = s.rect(170, 38, 240, 84) | s.disc(205, 40, 35) & (s.Y < 42)
    s.fill(arch, hexc('3a3834')); s.fill(s.rect(176, 44, 234, 84), s.vgrad([(44, hexc('6a6660')), (84, hexc('4a4640'))]), lit=False)
    s.fill(s.rect(164, 30, 246, 34), hexc('a89a86'))
    r = np.random.default_rng(3)
    for i in range(9):  # 왼쪽 성벽 낙서 (지난 공략대가 남긴 한국어)
        x, y = 30 + (i % 3) * 36 + r.integers(-4, 4), 40 + (i // 3) * 12
        s.fill(s.rect(x, y, x + r.integers(14, 26), y + 1), hexc(['2a2a3a', '3a5a8a', '8a2a2a'][i % 3]), .85, lit=False)
        s.fill(s.rect(x + 2, y + 3, x + r.integers(8, 18), y + 4), hexc(['2a2a3a', '3a5a8a', '8a2a2a'][i % 3]), .7, lit=False)
    for x in (150, 260, 320, 380): s.lamp(x, 44, 36, .8, post=False, scale=1.4)
    s.ground(84); s.fill(s.rect(0, 84, W, 86), hexc('9a9282'))
    masked(s, [(162, 98, 1.5), (248, 98, 1.5)], body='6a6458')
    masked(s, [(196, 80, .8), (214, 81, .8)])
    return s

@scene
def courtroom():
    s = Scene('city74', 233); s.t = dict(s.t, amb=.74, wall='c8c0b0', wall2='aaa292', floor='8a8272', ceil='5a5448')
    s.room(bx0=100, by0=4, bx1=310, by1=66, windows=0, floor_kind='tiles')
    s.fill(s.rect(140, 40, 270, 66), hexc('6a5a48')); s.fill(s.rect(136, 38, 274, 42), hexc('8a7a62'))  # 높은 판관석
    body = s.poly([(176, 40), (184, 12), (226, 12), (234, 40)]); s.fill(body, hexc('2a2622'))  # 판관 (사 미터)
    s.fill(s.disc(205, 9, 8), hexc('2a2622')); s.fill(s.disc(205, 9, 5) & (s.Y < 12), hexc('f4f2ec'), lit=False)
    for i in range(22):  # 스무 개 넘는 팔. 팔마다 펜
        side = -1 if i % 2 else 1; j = i // 2
        x0, y0 = 205 + side * 10, 16 + j * 2
        ex, ey = 205 + side * (30 + j * 5), 22 + j * 1.2
        x1, y1 = 205 + side * (26 + j * 4.2), 38
        s.fill(s.line([(x0, y0), (ex, ey)]) | s.line([(ex, ey), (x1, y1)]), hexc('2a2622'))
        s.fill(s.rect(x1 - .5, y1 - 1, x1 + .5, y1 + 2), hexc('e8dcb8'), lit=False)
    s.fill(s.rect(150, 39, 260, 40), hexc('f0e8d4'), lit=False)  # 판결문
    for row in range(3):  # 시민 방청석
        y = 78 + row * 9
        s.fill(s.rect(10, y, 180, y + 3), hexc('6a5a48')); s.fill(s.rect(230, y, 400, y + 3), hexc('6a5a48'))
        masked(s, [(20 + i * 22 + row * 6, y - 1, .9 + row * .15) for i in range(7)] + [(240 + i * 22 + row * 6, y - 1, .9 + row * .15) for i in range(7)])
    for x in (110, 300): s.lamp(x, 30, 60, .9, post=False, scale=1.4)
    return s

@scene
def evidence_vault():
    s = Scene('city74', 235); s.t = dict(s.t, amb=.5, wall='8a8070', wall2='6a6254', floor='5a5244', ceil='3a342c')
    s.room(bx0=120, by0=22, bx1=290, by1=70, windows=0, floor_kind='planks')
    s.shelves(-1, '5a4a3a', books=False); s.shelves(1, '5a4a3a', books=False)
    r = np.random.default_rng(2)
    for side in (-1, 1):
        for i in range(30):  # 선반 위 상자들
            x = r.uniform(6, 110) if side < 0 else W - r.uniform(6, 110); y = r.uniform(14, 86)
            s.fill(s.rect(x, y, x + 5, y + 4), hexc(['8a6a48', '7a5a3a', 'a8865e'][i % 3]))
    s.fill(s.rect(170, 62, 240, 66), hexc('6a4a30')); s.fill(s.rect(174, 66, 177, 80) | s.rect(233, 66, 236, 80), hexc('4a3020'))
    s.fill(s.rect(190, 52, 220, 62), hexc('a87a48')); s.fill(s.rect(190, 52, 220, 54), hexc('c8985a')); s.fill(s.rect(203, 56, 207, 59), hexc('d8b860'))  # 제비 상자
    for x in (176, 232):
        s.fill(s.rect(x, 56, x + 2, 62), hexc('f4f0e0')); s.glowfill(s.rect(x, 54, x + 2, 56), hexc('ffc468'), 1.2); s.lamps.append((x + 1, 55, 60, hexc('ffb050'), .9))
    masked(s, [(262, 92, 1.4)], body='5a4a3a')  # 보로
    return s

@scene
def well_square():
    s = Scene('city74', 237); s.sky(cloud_y=(14, 30))
    s.skyline(62, 30, 61, .35, 'b1', .15, wins=20, roofs=True)
    s.ground(62); s.fill(s.rect(0, 62, W, H) & ((s.X.astype(int) // 8 + s.Y.astype(int) // 4) % 2 == 0), hexc('aaa294'), .6)
    s.fill(s.disc(205, 78, 18) & (s.Y > 70), hexc('9a9282')); s.fill(s.rect(187, 70, 223, 80), hexc('b8b0a2'))  # 우물
    s.fill(s.rect(189, 70, 221, 72), hexc('3a3834')); s.fill(s.rect(190, 52, 192, 70) | s.rect(218, 52, 220, 70), hexc('6a5a48')); s.fill(s.rect(188, 50, 222, 53), hexc('6a5a48'))
    for x in (60, 120, 290, 350): s.lamp(x, 58, 40, .8, scale=1.2)
    masked(s, [(80, 96, 1.4), (100, 94, 1.3), (150, 86, 1.0), (260, 88, 1.1), (300, 97, 1.5), (330, 92, 1.2), (236, 76, .8), (172, 76, .8)])
    return s

@scene
def wall_stairs():
    s = Scene('city74', 239); s.t = dict(s.t, amb=.82); s.sky(cloud_y=(12, 26))
    s.skyline(70, 50, 71, .6, 'b2', 0, wins=0, roofs=False)
    wall = s.poly([(0, 10), (W, 30), (W, H), (0, H)]); s.fill(wall, hexc('c8c0b0'))
    s.fill(wall & (s.Y.astype(int) % 7 == 0), hexc('aaa292'), .7)
    for k in range(18):  # 성벽 안쪽 계단
        x = 20 + k * 21; y = 96 - k * 3.6
        s.fill(s.rect(x, y, x + 22, y + 4), hexc('a89e8e')); s.fill(s.rect(x, y, x + 22, y + 1), hexc('d8d0c0'))
    for k in range(0, 18, 3):
        x = 30 + k * 21; y = 80 - k * 3.6
        s.fill(s.rect(x, y - 10, x + 1, y + 6), hexc('4a4238')); s.glowfill(s.rect(x - 1, y - 13, x + 2, y - 10), hexc('ffc468'), 1.1); s.lamps.append((x, y - 11, 40, hexc('ffb050'), .9))
    masked(s, [(250, 51, 1.2)], body='7a6a58')  # 기름 단지를 든 등지기
    s.fill(s.rect(253, 44, 257, 48), hexc('6a4a30'))
    return s

@scene
def witness_house():
    s = Scene('city74', 241); s.t = dict(s.t, amb=.66, wall='bab2a2', wall2='9a9282', floor='7a6e5e', ceil='4a4438')
    s.room(bx0=140, by0=16, bx1=270, by1=68, windows=1, win_kind='arch', win_y=(24, 50), floor_kind='planks')
    for x0 in (20, 300):  # 침상 둘
        s.fill(s.rect(x0, 74, x0 + 90, 86), hexc('6a5a48')); s.fill(s.rect(x0, 70, x0 + 90, 76), hexc('d8d0c0')); s.fill(s.rect(x0 + 4, 68, x0 + 22, 72), hexc('e8e0d0'))
    s.fill(s.rect(190, 64, 220, 68), hexc('6a4a30')); s.fill(s.rect(194, 68, 196, 80) | s.rect(214, 68, 216, 80), hexc('4a3020'))
    s.fill(s.rect(203, 58, 207, 64), hexc('f4f0e0')); s.glowfill(s.rect(203, 56, 207, 58), hexc('ffc468'), 1.2); s.lamps.append((205, 57, 80, hexc('ffb050'), 1.0))
    s.fill(s.rect(110, 20, 124, 60), hexc('7a7a76')); s.fill(s.rect(114, 16, 120, 20), hexc('5a4a3a'))  # 문에 걸린 회색 천
    s.fill(s.rect(150, 70, 160, 74) | s.rect(250, 70, 260, 74), hexc('f4f2ec'), lit=False)  # 일곱 개의 인장 대신 흰 표식 둘
    return s

@scene
def night_square():
    s = Scene('city74n', 243); s.t = dict(s.t, amb=.7); s.sky(clouds=False)
    s.skyline(60, 28, 61, .2, 'b1', .15, wins=6, roofs=True)
    s.ground(60); s.fill(s.rect(0, 60, W, H) & ((s.X.astype(int) // 8 + s.Y.astype(int) // 4) % 2 == 0), hexc('34302c'), .6)
    for x, on in ((60, True), (130, False), (205, True), (280, False), (350, True)):
        if on: s.lamp(x, 56, 80, 1.3, scale=1.2)
        else: s.fill(s.rect(x - .6, 56, x + .6, 78), hexc('2a2824')); s.fill(s.rect(x - 2, 52, x + 2, 56), hexc('1a1816'))
    tide = np.zeros((H, W), bool)
    for x0 in (130, 280):  # 꺼진 등 아래로 넘어오는 검은 물결
        n = s.noise(4, 2, 3, seed=x0)
        tide |= (np.hypot((s.X - x0) / 2.0, (s.Y - 92) * 1.6) < 22 + n * 18) & (s.Y > 60)
    s.fill(tide, hexc('020204'), .95, lit=False)
    s.fill(tide & (s.noise(2, 1, 2, seed=8) > .7), hexc('1a1a2a'), .6, lit=False)
    s.people([(282, 76, 2.0)], col='000000')  # 집행인
    s.fill(s.rect(279, 58, 285, 60), hexc('f4f2ec'), lit=False)
    return s

@scene
def lamp_tower():
    s = Scene('city74', 245); s.t = dict(s.t, amb=.8); s.sky(cloud_y=(30, 46))
    s.skyline(76, 56, 81, .45, 'b1', .1, wins=10, roofs=True)
    tw = s.poly([(192, 90), (196, 14), (214, 14), (218, 90)]); s.fill(tw, hexc('d0c8b8')); s.fill(tw & (s.X > 208), hexc('b0a898'))
    s.fill(tw & (s.Y.astype(int) % 8 == 0), hexc('a89e8e'), .7)
    s.fill(s.rect(190, 10, 220, 15), hexc('8a7e6a'))
    fl = s.poly([(198, 10), (200, 2), (203, 5), (205, -2), (207, 4), (210, 1), (212, 10)])
    s.glowfill(s.disc(205, 6, 9), hexc('ffb050'), .35); s.glowfill(fl, hexc('ffc468'), 1.2); s.glowfill(fl & (s.Y > 6), hexc('fff0c0'), .8)
    s.lamps.append((205, 4, 160, hexc('ffb050'), 1.0))
    s.fill(s.rect(200, 74, 210, 90), hexc('4a3a2a')); s.fill(s.rect(207, 82, 209, 84), hexc('c8a050'))  # 안에서 잠긴 문
    s.ground(90); s.fill(s.rect(0, 88, W, 90), hexc('9a9282'))
    masked(s, [(160, 100, 1.4), (252, 100, 1.4)])
    return s

@scene
def judge_house():
    s = Scene('city74', 247); s.t = dict(s.t, amb=.62, wall='a8a090', wall2='8a8272', floor='6a5e4e', ceil='3a342c')
    s.room(bx0=130, by0=14, bx1=280, by1=68, windows=1, win_kind='arch', win_y=(22, 48), floor_kind='planks')
    r = np.random.default_rng(5)
    for i in range(26):  # 300년 치 판결문 더미
        x = r.uniform(10, 400); base = r.uniform(70, 100); h = r.uniform(8, 30)
        if 120 < x < 290 and base < 80: continue
        m = s.rect(x, base - h, x + r.uniform(10, 18), base); s.fill(m, hexc('e8dcbc')); s.fill(m & (s.Y.astype(int) % 2 == 0), hexc('c8bc98'), .8)
    s.fill(s.rect(170, 62, 240, 66), hexc('4a3020')); s.fill(s.rect(176, 56, 196, 62), hexc('f0e8d0')); s.fill(s.rect(204, 58, 205, 62), hexc('1a1a1a'))  # 책상과 펜
    for x in (184, 228): s.fill(s.rect(x, 54, x + 2, 62), hexc('f4f0e0')); s.glowfill(s.rect(x, 52, x + 2, 54), hexc('ffc468'), 1.2); s.lamps.append((x + 1, 53, 60, hexc('ffb050'), .9))
    return s

@scene
def court_steps():
    s = Scene('city74', 249); s.t = dict(s.t, glow=(205, 70, 'ffd8a0', .5), sky=[(0, '8a94a8'), (40, 'b8b8c0'), (75, 'e8d8c8'), (90, 'f4e4cc')]); s.sky(cloud_y=(14, 30))
    for x in range(110, 310, 24):  # 법정 기둥
        s.fill(s.rect(x, 10, x + 10, 56), hexc('d8d0c0')); s.fill(s.rect(x + 7, 10, x + 10, 56), hexc('b8b0a0'))
    s.fill(s.rect(100, 4, 312, 10), hexc('c8c0b0')); s.fill(s.poly([(96, 4), (316, 4), (206, -20)]), hexc('bab2a2'))
    for k in range(10):  # 넓은 계단
        y = 56 + k * 4.6; w = 110 + k * 22
        s.fill(s.rect(205 - w, y, 205 + w, y + 4.6), hexc('c8c0b0')); s.fill(s.rect(205 - w, y, 205 + w, y + 1), hexc('ece4d4'))
    s.rgb += (np.clip(1 - np.hypot(s.X - 205, s.Y - 70) / 200, 0, 1) ** 2)[..., None] * hexc('ffe0b0') * .2
    s.people([(190, 90, 1.4), (222, 92, 1.4)], col='3a3440')
    for x, y in ((120, 96), (300, 94), (260, 80)): s.fill(s.disc(x, y, 1.6), hexc('f4f2ec'), lit=False)  # 떨어져 깨진 가면 조각
    return s

# ===== 16차 「탑의 만찬」 서울 11월: 낮 nov / 저녁 novdusk / 밤 novnight =====
def alley_walls(s, seed, signs=True, hansuk=False):
    r = np.random.default_rng(seed)
    for side in (-1, 1):  # 골목 양쪽 낮은 상가 건물 (원근)
        x_out, x_in = (0, 150) if side < 0 else (W, 260)
        s.fill(s.poly([(x_out, -4), (x_in, 14), (x_in, 66), (x_out, H)]), s.C('wall2') * (1 if side < 0 else .85))
        for k in range(6):  # 창
            t = k / 6; xa = x_out + (x_in - x_out) * t; xb = x_out + (x_in - x_out) * (t + .09)
            ya = -4 + 18 * t + 8; s.fill(s.rect(min(xa, xb), ya, max(xa, xb), ya + 10 - 6 * t), s.C('win') if r.random() < .5 else s.C('b3'), .9)
    s.fill(s.rect(150, 14, 260, 66), s.C('b2'))  # 막다른 쪽 건물
    for x in range(156, 256, 12):
        if r.random() < .55: s.glowfill(s.rect(x, 22, x + 5, 28), s.C('win'), .5)
    s.fill(s.poly([(0, H), (150, 66), (260, 66), (W, H)]), s.C('ground'))
    s.fill(s.poly([(150, 66), (260, 66), (W, H), (0, H)]) & (s.noise(8, 1, 2, seed=seed) > .64), s.C('ground') * 1.3, .7)
    for x0, x1, y in ((60, 150, 30), (260, 350, 30)):  # 전깃줄
        s.fill(s.line([(x0 - 60, y - 12), (x1 + 60, y + 6)]), hexc('0a0a12'), .7)
    if signs:
        for x, y, c in ((40, 40, 'e85a5a'), (360, 44, '5ad0e8'), (120, 30, 'f0c060')):
            s.glowfill(s.rect(x, y, x + 14, y + 6), hexc(c), .9); s.lamps.append((x + 7, y + 3, 30, hexc(c), .5))
    if hansuk:  # 「한 숟가락」 노란 등 간판과 문
        s.fill(s.rect(176, 40, 234, 66), hexc('4a3428')); s.glowfill(s.rect(186, 46, 224, 66), hexc('ffcf80'), .7)
        s.fill(s.rect(204, 46, 206, 66), hexc('3a2418'))
        s.fill(s.rect(180, 34, 230, 40), hexc('f0e0b0')); s.fill(s.rect(186, 36, 224, 38) & (s.X.astype(int) % 5 < 3), hexc('6a2a1a'), .9)
        s.glowfill(s.rect(180, 34, 230, 40), hexc('ffe0a0'), .5); s.lamps.append((205, 50, 80, hexc('ffc070'), 1.0))
        s.fill(s.disc(172, 52, 3) | s.disc(238, 52, 3), hexc('d84a2a')); s.glowfill(s.disc(172, 52, 2) | s.disc(238, 52, 2), hexc('ff8a5a'), .8)  # 홍등
        s.lamps += [(172, 52, 26, hexc('ff7a4a'), .6), (238, 52, 26, hexc('ff7a4a'), .6)]
    s.lamp(110, 44, 50, .8); s.lamp(310, 46, 50, .8)

@scene
def yeonnam_alley():
    s = Scene('novnight', 301); s.t = dict(s.t, rain=True); s.sky(clouds=True, cloud_y=(4, 12))
    alley_walls(s, 301, hansuk=True)
    m = s.poly([(150, 66), (260, 66), (W, H), (0, H)])  # 젖은 바닥에 비친 불빛
    s.fill(m & (np.abs(s.X - 205) < (s.Y - 50) * .9) & (s.Y.astype(int) % 2 == 0), hexc('ffcf80'), .18, lit=False)
    s.people([(300, 98, 1.5)], col='12121c')
    s.fill(s.poly([(292, 82), (308, 82), (300, 78)]), hexc('2a2a3a'))  # 우산
    return s

@scene
def night_alley():
    s = Scene('novnight', 303); s.sky(clouds=True, cloud_y=(4, 12))
    alley_walls(s, 303, hansuk=False)
    s.fill(s.rect(176, 44, 234, 66), hexc('5a5a62')); s.fill(s.rect(176, 44, 234, 66) & (s.Y.astype(int) % 3 == 0), hexc('3a3a42'))  # 내린 셔터
    leaves(s, s.poly([(150, 66), (260, 66), (W, H), (0, H)]), 60, 13)
    return s

@scene
def hansukgarak():
    s = Scene('novnight', 305); s.t = dict(s.t, wall='c8a47a', wall2='a8845a', floor='6a4a32', ceil='3a2a20', trim='5a3020', amb=.62)
    s.room(bx0=112, by0=12, bx1=298, by1=70, windows=0, floor_kind='planks')
    counter(s, 120, 290, 56, 16, '6a4028', 'd8c098')  # 바 자리
    for x in range(132, 290, 26):  # 둥근 의자
        s.fill(s.rect(x - 4, 72, x + 4, 75), hexc('8a3a2a')); s.fill(s.rect(x - 1, 75, x + 1, 86), hexc('3a2a20'))
    for i, t in enumerate(range(5)):  # 손글씨 메뉴판
        x = 132 + i * 32; s.fill(s.rect(x, 18, x + 24, 34), hexc('f4ead0')); s.fill(s.rect(x + 3, 21, x + 21, 31) & (s.Y.astype(int) % 3 == 0) & (s.X.astype(int) % 4 < 3), hexc('3a2a1a'), .8)
    s.fill(s.rect(150, 44, 172, 56), hexc('2a2a30')); s.fill(s.rect(152, 42, 170, 44), hexc('4a4a50')); steam(s, 161, 38, 6, .45)  # 육수 솥
    s.fill(s.rect(240, 46, 262, 56), hexc('3a3a40')); s.glowfill(s.rect(242, 54, 260, 56), hexc('5a8aff'), .8)  # 화구
    for x in (198, 214): s.fill(s.rect(x, 50, x + 10, 56), hexc('f4f0e6'))  # 그릇
    for x in (160, 205, 250): s.pendant(x, 6, len_=6, r=46, k=.95)
    s.fill(s.rect(16, 16, 70, 56), hexc('141a32'), lit=False)  # 비 오는 창
    s.fill(s.rect(16, 16, 70, 56) & (s.noise(2, 6, 1, seed=8) > .62), hexc('5a6a9a'), .5, lit=False)
    s.fill(s.rect(16, 35, 70, 36) | s.rect(42, 16, 44, 56), hexc('4a3020'))
    s.fill(s.rect(330, 70, 396, 74), hexc('8a5a38')); s.fill(s.rect(336, 74, 338, 92) | s.rect(388, 74, 390, 92), hexc('4a3020'))  # 2인 탁자
    s.fill(s.rect(350, 66, 360, 70) | s.rect(368, 66, 378, 70), hexc('f4f0e6'))
    return s

@scene
def ark_lounge():
    s = Scene('nov', 307); s.t = dict(s.t, wall='e8e0d0', wall2='cfc2aa', floor='d8d0c4', ceil='f4f0e8', trim='b8904a', amb=.98)
    s.room(bx0=104, by0=10, bx1=306, by1=70, windows=0, floor_kind='tiles')
    wm = s.rect(112, 14, 298, 62)  # 통유리 너머 낮 강남
    s.fill(wm, s.vgrad([(14, hexc('6e9ad0')), (50, hexc('c8d8e8')), (62, hexc('e4e0d8'))]), lit=False)
    r = np.random.default_rng(71); x = 112
    while x < 298:
        w = r.integers(6, 16); h = r.integers(22, 46); s.fill(s.rect(x, h, min(x + w, 298), 62), s.haze(.45)('b2'), lit=False)
        s.fill(s.rect(x, h, min(x + w, 298), 62) & (s.X.astype(int) % 3 == 0) & (s.Y.astype(int) % 3 == 0), hexc('dce8f4'), .5, lit=False); x += w
    for x in range(112, 300, 31): s.fill(s.rect(x, 14, x + 1, 62), hexc('b8904a'))
    s.fill(s.rect(112, 62, 298, 64), hexc('b8904a'))
    for x0 in (20, 330):  # 가죽 소파
        s.fill(s.rect(x0, 70, x0 + 60, 84), hexc('6a3a2a')); s.fill(s.rect(x0, 62, x0 + 60, 70), hexc('5a2e20')); s.fill(s.rect(x0 + 2, 71, x0 + 58, 73), hexc('8a5040'), .8)
    s.fill(s.poly([(160, 80), (250, 80), (262, 88), (148, 88)]), hexc('2a2a30')); s.fill(s.rect(150, 88, 260, 90), hexc('b8904a'))  # 대리석 탁자
    s.fill(s.rect(190, 74, 196, 80) | s.rect(212, 74, 218, 80), hexc('f4f0e8')); s.fill(s.rect(200, 72, 204, 80), hexc('c8e0f0'), .8)
    for k in range(7): s.glowfill(s.disc(178 + k * 9, 6 + (k % 2) * 2, 1.3), hexc('fff4d0'), .8)
    s.lamps.append((205, 8, 120, hexc('fff0d0'), .4))
    return s

@scene
def seongbuk_lot():
    s = Scene('novdusk', 309); s.sky(cloud_y=(14, 30))
    s.skyline(58, 14, 81, .25, 'b1', 0, wins=14, roofs=False, x0=0, x1=120)  # 정릉 아파트
    s.skyline(58, 18, 83, .25, 'b2', 0, wins=12, roofs=False, x0=300, x1=W)
    s.ground(64)
    cx, cy = 205, 46  # 게이트 균열: 보랏빛 타원
    d = np.hypot((s.X - cx) / 26, (s.Y - cy) / 20)
    s.rgb += (np.clip(1 - d / 3.2, 0, 1) ** 2)[..., None] * hexc('a060ff') * .45
    s.fill(d < 1, hexc('1a0a30'), lit=False); s.glowfill((d < 1.12) & (d > .9), hexc('c890ff'), 1.0)
    s.fill((d < .8) & (s.noise(3, 3, 2, seed=5) > .58), hexc('6a2aa8'), .7, lit=False)
    s.lamps.append((cx, cy, 120, hexc('b070ff'), .9))
    fog = (s.Y > 56) & (s.noise(30, 3, 3, seed=11) > .45)  # 땅을 기는 보라 안개
    s.fill(fog, hexc('8a6ab8'), .35, lit=False)
    tape(s, 70, 80, 180, 74); tape(s, 232, 74, 350, 80)
    for x in (120, 290): s.fill(s.poly([(x - 3, 86), (x + 3, 86), (x, 78)]), hexc('f07a2a'))
    ginkgo(s, 34, 90, 40, 5, 1.0); ginkgo(s, 380, 88, 38, 6, .95)
    s.fill(s.rect(330, 66, 372, 84), hexc('e8ecf0')); s.glowfill(s.rect(344, 63, 350, 66), hexc('ff4a4a'), .8); s.glowfill(s.rect(352, 63, 358, 66), hexc('4a7aff'), .8)
    s.fill(s.disc(338, 85, 3) | s.disc(364, 85, 3), hexc('1a1a1a'))
    leaves(s, s.rect(0, 84, W, H), 90, 17)
    return s

@scene
def forge():
    s = Scene('nov', 311); s.t = dict(s.t, wall='5a4a42', wall2='4a3c36', floor='3a3230', ceil='2a2220', trim='8a4a2a', amb=.56)
    s.room(bx0=118, by0=14, bx1=292, by1=70, windows=0, floor_kind='tiles')
    s.fill(s.rect(176, 28, 234, 66), hexc('6a5a52')); s.fill(s.rect(184, 44, 226, 62), hexc('1a0e0a'))  # 화덕
    s.glowfill(s.rect(188, 50, 222, 62), hexc('ff7a2a'), 1.3); s.glowfill(s.rect(194, 54, 216, 60), hexc('ffd060'), 1.2)
    s.fill(s.rect(196, 8, 214, 28), hexc('4a3e38'))  # 연통
    s.lamps.append((205, 56, 140, hexc('ff8a3a'), 1.3))
    s.fill(s.rect(150, 72, 180, 78), hexc('3a3a40')); s.fill(s.rect(146, 70, 184, 72), hexc('5a5a62')); s.fill(s.rect(158, 78, 172, 90), hexc('2a2a30'))  # 모루
    s.fill(s.rect(144, 69, 150, 70), hexc('8a8a92'))
    for side in (-1, 1):  # 벽에 걸린 무기와 연장
        for k in range(5):
            x = 30 + k * 16 if side < 0 else W - 34 - k * 16; y = 22 + k * 2
            s.fill(s.rect(x, y, x + 2, y + 28 - k * 2), hexc('a8acb4')); s.fill(s.rect(x - 2, y + 20 - k * 2, x + 4, y + 22 - k * 2), hexc('6a4a2a'))
    for x in (250, 266): s.fill(s.rect(x, 60, x + 12, 70), hexc('4a3020')); s.fill(s.rect(x + 2, 58, x + 10, 60), hexc('2a4a5a'))  # 담금질 통
    for _ in range(40):  # 불티
        x, y = s.rng.integers(170, 240), s.rng.integers(20, 50); s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('ffb040'), .9)
    return s

@scene
def ice_tunnel():
    s = Scene('nov', 313); s.t = dict(s.t, wall='8ab0c8', wall2='6a90ac', floor='a8c8dc', ceil='4a6a88', trim='c8e4f4', amb=.7)
    s.fill(np.ones((H, W), bool), hexc('0e1a2a'), lit=False)
    for k in range(9, -1, -1):  # 원형 배수 터널 고리 (원근)
        r = 12 + k * 22; t = k / 9
        ring = (np.abs(np.hypot((s.X - 205) / 1.6, s.Y - 48) - r) < 2 + k * .6)
        s.fill(np.hypot((s.X - 205) / 1.6, s.Y - 48) < r, s.mix('ceil', 'wall', t), lit=False)
        s.fill(ring, s.mix('wall2', 'trim', t * .7), lit=False)
    s.fill(np.hypot((s.X - 205) / 1.6, s.Y - 48) < 10, hexc('c8f0ff'), lit=False); s.glowfill(np.hypot((s.X - 205) / 1.6, s.Y - 48) < 6, hexc('e8fcff'), .9)
    s.fill(s.poly([(150, H), (196, 56), (214, 56), (260, H)]), hexc('b8dcec'), lit=False)  # 얼어붙은 물길
    s.fill(s.poly([(150, H), (196, 56), (214, 56), (260, H)]) & (s.noise(4, 1, 2, seed=3) > .6), hexc('f0fcff'), .7, lit=False)
    for k in range(26):  # 고드름
        x = s.rng.integers(10, 400); y0 = 48 - np.sqrt(max(0, 200 ** 2 - ((x - 205) * 1.0) ** 2)) / 1.6 * .5
        y0 = max(0, int(abs(x - 205) * .12)); l = s.rng.integers(4, 14)
        s.fill(s.poly([(x - 2, y0), (x + 2, y0), (x, y0 + l)]), hexc('dcf4ff'), .9, lit=False)
    for x, y in ((80, 74), (330, 70), (120, 88)):  # 얼음 결정
        s.glowfill(s.poly([(x, y - 9), (x + 4, y), (x, y + 3), (x - 4, y)]), hexc('a8e8ff'), .8)
    s.lamps += [(205, 48, 160, hexc('c8f0ff'), .8), (80, 72, 40, hexc('a8e0ff'), .5), (330, 68, 40, hexc('a8e0ff'), .5)]
    s.indoor = True
    return s

@scene
def banpo_duel():
    s = Scene('novdusk', 315); s.sky(horizon=50, cloud_y=(16, 30))
    s.skyline(50, 34, 91, .55, 'b1', .05, wins=20, roofs=False)  # 강 건너
    white_tower(s, 330, w=12, top=-4, base=52, glow=.25)
    s.fill(s.rect(0, 50, W, 66), s.vgrad([(50, hexc('c87a6a')), (66, hexc('4a3c5a'))]), lit=False)  # 노을 비친 한강
    s.fill(s.rect(0, 50, W, 66) & (s.noise(14, 1, 2, seed=9) > .62) & (s.Y.astype(int) % 2 == 0), hexc('f8c890'), .5, lit=False)
    s.ground(66, 'ground')
    s.fill(s.poly([(70, 96), (340, 96), (300, 72), (110, 72)]), hexc('6a6060'))  # 임시 결투장 바닥
    s.fill(s.line([(110, 72), (300, 72)]) | s.line([(70, 96), (340, 96)]) | s.line([(110, 72), (70, 96)]) | s.line([(300, 72), (340, 96)]), hexc('f0f0f0'), .8)
    s.fill(s.line([(205, 72), (205, 96)]), hexc('f0f0f0'), .5)
    for x in (60, 350):  # 방송 조명탑
        s.fill(s.rect(x, 30, x + 2, 90), hexc('2a2a34')); s.fill(s.rect(x - 6, 26, x + 8, 32), hexc('3a3a44'))
        s.glowfill(s.rect(x - 4, 28, x + 6, 30), hexc('fff4e0'), 1.2); s.lamps.append((x + 1, 30, 90, hexc('fff0d8'), .8))
    s.people([(30, 98, 1.3), (44, 99, 1.2), (380, 98, 1.3), (394, 99, 1.2), (16, 97, 1.1)], col='1e1a2a')
    for x, y in ((150, 84), (260, 80)): s.fill(s.rect(x - 2, y - 2, x + 2, y + 2) & (s.noise(1, 1, 1, seed=x) > .3), hexc('dcf0ff'), .9)  # 서리 자국
    return s

@scene
def auction_hall():
    s = Scene('theatre', 317); s.t = dict(s.t, wall='2a1a24', wall2='1e121a', floor='1a1014', ceil='0e080c', trim='c8a048', amb=.55)
    s.room(bx0=116, by0=12, bx1=294, by1=66, windows=0, floor_kind='carpet')
    s.fill(s.rect(150, 40, 260, 66), hexc('3a0e18')); s.fill(s.rect(150, 40, 260, 42), hexc('c8a048'))  # 단상
    s.fill(s.rect(196, 46, 214, 62), hexc('1a1014')); s.fill(s.rect(194, 44, 216, 46), hexc('c8a048'))  # 경매대
    s.fill(s.rect(230, 50, 246, 62), hexc('e8e0d0')); s.glowfill(s.rect(234, 46, 242, 50), hexc('a8d8ff'), 1.0)  # 진열 케이스
    s.lamps.append((238, 48, 40, hexc('a8d8ff'), .7))
    for k in range(3):  # 샹들리에 셋
        cx = 140 + k * 65
        for j in range(7): s.glowfill(s.disc(cx - 12 + j * 4, 6 + abs(j - 3) * 1.2, 1.2), hexc('fff0c0'), 1.0)
        s.fill(s.rect(cx - 1, 0, cx + 1, 4), hexc('c8a048')); s.lamps.append((cx, 8, 70, hexc('ffd890'), .6))
    cone = s.poly([(205, 0), (182, 44), (228, 44)]); s.rgb += cone[..., None] * hexc('fff0d0') * .08  # 단상 핀 조명
    s.lamps.append((205, 40, 50, hexc('fff0d0'), .6))
    seat_rows(s, 70, 100, 4, col='1a1014', back='0e080c', dense=1.2)
    s.people([(60, 92, 1.4), (90, 94, 1.4), (320, 92, 1.4), (350, 95, 1.4), (130, 84, 1.1), (280, 84, 1.1)], col='0a0608')
    for x, y in ((62, 82), (322, 82), (131, 75)): s.fill(s.rect(x - 2, y, x + 2, y + 2), hexc('f4f0e8'), lit=False)  # 가면
    return s


# ===== 탑의 만찬 Part 2 (17차): 카이로 12월 · 망각의 모래미궁 =====
# 시간대 원칙: 카이로 낮 cairo / 저녁 cairodusk / 미궁 안 sand (지하, 호박색)

def palm(s, x, base, h, lean=2, col='3a5a2a'):
    for k in range(int(h)):  # 줄기 마디
        t = k / h; s.fill(s.rect(x + lean * t - 1, base - k - 1, x + lean * t + 2, base - k), hexc('7a5a3a') * (1.1 if k % 3 == 0 else .9))
    tx, ty = x + lean, base - h
    for ang in (-2.6, -2.0, -1.3, -.4, .4, 1.0, 1.7, 2.4):
        ex, ey = tx + np.cos(ang - np.pi / 2) * 14, ty + np.sin(ang - np.pi / 2) * 6 + 7
        s.fill(s.line([(tx, ty), ((tx + ex) / 2, ty - 3 + abs(ang) * 1.2), (ex, ey)], 2), hexc(col))
    s.fill(s.disc(tx, ty + 1, 2), hexc('5a3a20'))

def minaret(s, x, base, h, col='c8a878'):
    s.fill(s.rect(x - 2, base - h, x + 2, base), hexc(col)); s.fill(s.rect(x - 3, base - h * .6, x + 3, base - h * .6 + 2), hexc(col) * .85)
    s.fill(s.poly([(x - 2, base - h), (x, base - h - 6), (x + 2, base - h)]), hexc(col) * .9)

def dome(s, x, base, r, col='c8a878'):
    s.fill(s.rect(x - r, base - r * .5, x + r, base), hexc(col) * .92)
    s.fill((((s.X - x) / r) ** 2 + ((s.Y - (base - r * .5)) / (r * .8)) ** 2 < 1) & (s.Y < base - r * .5), hexc(col))

def nile(s, y0, y1, dusk=False):
    top, bot = ('e8a878', '5a4a5a') if dusk else ('a8c8c8', '4a8a8a')
    s.fill(s.rect(0, y0, W, y1), s.vgrad([(y0, hexc(top)), (y1, hexc(bot))]), lit=False)
    s.fill(s.rect(0, y0, W, y1) & (s.noise(14, 1, 2, seed=11) > .62) & (s.Y.astype(int) % 2 == 0), hexc('fff0d0'), .45, lit=False)

def felucca(s, x, y, sc=1.0, sail='f4ecdc'):
    s.fill(s.poly([(x - 10 * sc, y), (x + 10 * sc, y), (x + 7 * sc, y + 3 * sc), (x - 7 * sc, y + 3 * sc)]), hexc('5a3a24'))
    s.fill(s.line([(x - 2 * sc, y), (x + 4 * sc, y - 24 * sc)]), hexc('3a2818'))
    s.fill(s.poly([(x - 1 * sc, y - 2 * sc), (x + 4 * sc, y - 24 * sc), (x + 12 * sc, y - 3 * sc)]), hexc(sail))

def pyramid(s, x, base, w, col='d8b880'):
    s.fill(s.poly([(x - w, base), (x, base - w * .64), (x + w, base)]), hexc(col))
    s.fill(s.poly([(x, base - w * .64), (x + w, base), (x + w * .2, base)]), hexc(col) * .8)

def dunes(s, y, seed, col='d8bc88', amp=6):
    r = np.random.default_rng(seed); pts = [(0, H)]
    for x in range(0, W + 20, 20): pts.append((x, y + r.uniform(-amp, amp) + 3 * np.sin(x / 37)))
    pts.append((W, H)); m = s.poly(pts); s.fill(m, hexc(col))
    s.fill(m & (s.noise(30, 2, 2, seed=seed) > .64), hexc(col) * 1.1, .7)
    return m

def jar(s, x, base, h=10, col='8a4a2a', lid=True):
    w = h * .45
    s.fill(((s.X - x) / w) ** 2 + ((s.Y - (base - h * .45)) / (h * .5)) ** 2 < 1, hexc(col))
    s.fill(((s.X - x + w * .3) / (w * .3)) ** 2 + ((s.Y - (base - h * .6)) / (h * .25)) ** 2 < 1, hexc(col) * 1.25, .7)
    s.fill(s.rect(x - w * .5, base - h - 1, x + w * .5, base - h + 1), hexc(col) * .8)
    if lid: s.fill(s.rect(x - w * .6, base - h - 2, x + w * .6, base - h - 1), hexc('6a5a4a'))

def glyphs(s, x0, y0, x1, y1, col='3a2a14', seed=5, k=.6):
    r = np.random.default_rng(seed)
    for y in range(int(y0), int(y1), 6):
        for x in range(int(x0), int(x1), 5):
            if r.random() < .55:
                g = r.integers(0, 4)
                m = [s.rect(x, y, x + 2, y + 4), s.disc(x + 1.5, y + 2, 1.5), s.rect(x, y + 1, x + 4, y + 2) | s.rect(x + 1, y, x + 2, y + 4), s.poly([(x, y + 4), (x + 2, y), (x + 4, y + 4)])][g]
                s.fill(m, hexc(col), k)

@scene
def cairo_hotel():
    s = Scene('cairo', 401); s.t = dict(s.t, wall='ecdcc0', wall2='d4bc96', floor='8a5a3a', ceil='f4e8d4', trim='2a7a8a')
    s.room(bx0=110, by0=10, bx1=300, by1=70, windows=0, floor_kind='planks')
    win = s.rect(140, 16, 271, 60); s.fill(win, s.vgrad([(16, hexc('9ab8cc')), (60, hexc('f0e0c0'))]), lit=False)
    s.emis = np.where(win[..., None], hexc('f0e0c0') * .25, s.emis)
    s.fill(win & (s.Y > 44), hexc('9ac0c0'), lit=False); s.fill(win & (s.Y > 44) & (s.noise(10, 1, 2, seed=2) > .6) & (s.Y.astype(int) % 2 == 0), hexc('fff4d8'), .5, lit=False)
    s.fill(win & (s.Y > 40) & (s.Y < 45), hexc('c8b088'), lit=False)
    m = s.poly([(196, 45), (197, 16), (203, 16), (204, 45)]) & win; s.fill(m, hexc('fbf8f0'), lit=False); s.glowfill(m, hexc('ffffff'), .3)  # 강 가운데 흰 탑
    for x in range(150, 270, 9): s.fill(s.rect(x, 36 - (x * 7 % 5), x + 6, 41) & win, hexc('c8ac84') * .9, lit=False)
    for x in (140, 205, 271): s.fill(s.rect(x - 1, 16, x + 1, 60), hexc('5a3a24'))
    s.fill(s.rect(138, 14, 273, 16), hexc('5a3a24'))
    for x0 in (124, 274): s.fill(s.rect(x0, 12, x0 + 14, 64), hexc('2a7a8a')); s.fill(s.rect(x0, 12, x0 + 14, 64) & (s.X.astype(int) % 4 == 0), hexc('1a5a6a'))  # 청록 커튼
    s.fill(s.poly([(30, 100), (150, 100), (160, 80), (50, 80)]), hexc('f4ece0')); s.fill(s.rect(44, 74, 60, 82), hexc('d8c8a8'))  # 침대
    s.fill(s.poly([(36, 80), (160, 80), (156, 84), (40, 84)]), hexc('c8a060'), .8)
    s.fill(s.rect(290, 74, 340, 78), hexc('6a4028')); s.fill(s.rect(294, 78, 298, 98) | s.rect(332, 78, 336, 98), hexc('4a2a18'))  # 탁자
    s.fill(s.rect(306, 66, 316, 74), hexc('e8e0d0')); steam(s, 311, 64, 3)
    s.lamps += [(205, 40, 130, hexc('fff0d0'), .9)]
    for x in (90, 330): s.pendant(x, 6, 4, 40, .6)
    return s

@scene
def nile_corniche():
    s = Scene('cairodusk', 403); s.sky(horizon=52, cloud_y=(18, 30))
    s.skyline(52, 36, 41, .6, 'b1', .04, wins=14, roofs=False)
    white_tower(s, 300, w=11, top=-4, base=54, glow=.3)
    nile(s, 52, 74, dusk=True)
    felucca(s, 110, 62, 1.1); felucca(s, 190, 66, .8, 'ecd8c0'); felucca(s, 360, 60, .7)
    s.fill(s.rect(0, 74, W, 78), hexc('8a6a4a')); s.fill(s.rect(0, 78, W, H), hexc('b08a62'))  # 강둑과 산책로
    for x in range(0, W, 16): s.fill(s.rect(x, 70, x + 2, 78), hexc('3a2a20'))
    s.fill(s.rect(0, 70, W, 71), hexc('3a2a20'))
    for x in (40, 150, 260, 380): palm(s, x, 80, 30, 2)
    for x in (90, 210, 330): s.lamp(x, 58, r=26, k=.8, scale=1.2)
    s.fill(s.rect(232, 82, 250, 90), hexc('6a3a24')); s.glowfill(s.rect(234, 80, 248, 82), hexc('ff9040'), .9); s.lamps.append((241, 80, 20, hexc('ff9040'), .7))  # 옥수수 굽는 노점
    s.people([(60, 98, 1.3), (72, 99, 1.2), (240, 99, 1.2), (310, 97, 1.1)], col='2a1a1e')
    return s

@scene
def khan_market():
    s = Scene('cairodusk', 405); s.t = dict(s.t, b1='8a6040', b2='6a4a34', win='ffb860')
    s.street(side_h=(70, 14), wins=.6, signs=['ffc060', 'ff9040', '40c0b0'], awnings=['b03a2a', '2a7a8a', 'd8a040'])
    minaret(s, 205, 66, 34, 'a8805a'); dome(s, 220, 66, 8, 'a8805a')
    r = np.random.default_rng(5)
    for k in range(18):  # 구리 등불 줄
        x = 150 + k * 6.4; y = 30 + abs(k - 9) * .8
        s.glowfill(s.disc(x, y, 1.6), hexc(['ffb040', 'ff7040', '40d0b0', 'ffd060'][k % 4]), 1.0); s.lamps.append((x, y, 14, hexc('ffb060'), .35))
    s.fill(s.line([(150, 28), (205, 37), (262, 28)]), hexc('3a2418'), .7)
    for x, c in ((80, 'c84a20'), (100, 'e8b030'), (120, '6a8a2a'), (300, 'a83a1a'), (320, 'd8a040')):  # 향신료 산
        s.fill(s.poly([(x - 8, 96), (x, 84 - (x % 7)), (x + 8, 96)]), hexc(c)); s.fill(s.rect(x - 10, 96, x + 10, 100), hexc('6a4028'))
    s.people([(150, 98, 1.3), (176, 92, 1.0), (240, 94, 1.1), (262, 99, 1.3), (200, 86, .8)], col='1e1416')
    return s

@scene
def cairo_tower():
    s = Scene('cairo', 407); s.sky(horizon=60, cloud_y=(14, 30))
    s.skyline(60, 44, 43, .55, 'b1', .1, wins=0, roofs=False)
    for x in (60, 340): minaret(s, x, 60, 26, 'b89a70')
    nile(s, 60, 70)
    m = white_tower(s, 205, w=34, top=-6, base=78, glow=.4)
    arch = s.rect(193, 58, 218, 78) | s.disc(205, 58, 12.5); s.fill(arch & (s.Y > 46), hexc('3a3a44'))
    s.fill(arch & (s.Y > 52) & (s.noise(3, 3, 2, seed=7) > .45), hexc('c89a4a'), .8)  # 벽화 '공양도'
    s.fill(s.rect(199, 66, 211, 70), hexc('e8c060'), .9)  # 솥 그림
    s.fill(s.rect(0, 70, W, H), hexc('e4d0a8')); s.fill(s.rect(0, 70, W, H) & ((s.X.astype(int) // 12 + s.Y.astype(int) // 6) % 2 == 0), hexc('d4bc90'))
    for x in (120, 290): s.fill(s.rect(x - 8, 66, x + 8, 76), hexc('c8b088')); s.fill(s.rect(x - 1, 50, x + 1, 66), hexc('3a3a3a')); s.fill(s.poly([(x + 1, 50), (x + 12, 53), (x + 1, 56)]), hexc('c8202a'))  # 깃발
    for x in (60, 350): palm(s, x, 88, 34, -2 if x > 200 else 2)
    s.people([(150, 96, 1.3), (164, 97, 1.2), (256, 94, 1.1), (320, 99, 1.4), (90, 92, 1.0)], col='3a2a24')
    return s

@scene
def citadel_view():
    s = Scene('cairo', 409); s.sky(horizon=58, cloud_y=(14, 26))
    s.skyline(60, 40, 47, .5, 'b2', .12, wins=0, roofs=False)
    for x, h in ((70, 30), (140, 24), (260, 28), (330, 22)): minaret(s, x, 60, h, 'b89a70')
    for x, r_ in ((120, 9), (300, 7)): dome(s, x, 60, r_, 'b89a70')
    white_tower(s, 205, w=10, top=-4, base=60, glow=.3)
    s.fill(s.rect(0, 60, W, 66), hexc('c8b490'), lit=False)
    s.fill(s.rect(0, 74, W, H), hexc('c8a878'))  # 성채 난간
    for x in range(0, W, 14): s.fill(s.rect(x, 66, x + 8, 76), hexc('b8986a')); s.fill(s.rect(x, 66, x + 8, 67), hexc('e0c898'))
    minaret(s, 370, 100, 70, 'd8c4a0'); minaret(s, 392, 100, 70, 'd8c4a0'); dome(s, 381, 74, 14, 'd8c4a0')
    s.people([(120, 98, 1.3), (134, 99, 1.2), (250, 97, 1.1)], col='3a2a24')
    return s

@scene
def desert_camp():
    s = Scene('cairo', 411); s.sky(horizon=56, cloud_y=(12, 22))
    dunes(s, 56, 3, 'e0c494', 4)
    pyramid(s, 340, 58, 22, 'd4b47c'); pyramid(s, 380, 58, 14, 'ccac74')
    for k, x in enumerate((40, 104, 168, 250, 314)):  # 군용 천막
        w = 26 - (k % 2) * 4; y = 80 + (k % 2) * 4
        s.fill(s.poly([(x - w, y), (x - w + 6, y - 16), (x + w - 6, y - 16), (x + w, y)]), hexc('a89a6a'))
        s.fill(s.poly([(x - 4, y), (x - 3, y - 10), (x + 3, y - 10), (x + 4, y)]), hexc('3a3424'))
        s.fill(s.rect(x - w + 6, y - 16, x + w - 6, y - 15), hexc('c8b88a'))
    s.fill(s.rect(204, 40, 206, 84), hexc('4a4a4a')); s.fill(s.rect(196, 38, 214, 42), hexc('3a3a3a'))  # 안테나·조명탑
    s.glowfill(s.rect(198, 39, 212, 41), hexc('fff8e0'), .7)
    for x, c in ((210, '1a3a8a'), (226, 'c8202a'), (242, 'e8e8e8')): s.fill(s.rect(x, 46, x + 1, 62), hexc('3a3a3a')); s.fill(s.rect(x + 1, 46, x + 9, 51), hexc(c))
    s.fill(s.rect(0, 90, W, H), hexc('d8bc88')); s.fill(s.rect(140, 88, 180, 96), hexc('6a6a4a')); s.fill(s.disc(148, 97, 3) | s.disc(172, 97, 3), hexc('2a2a2a'))  # 군용차
    steam(s, 104, 60, 4, .3)
    s.people([(70, 98, 1.3), (82, 99, 1.3), (230, 96, 1.2), (290, 98, 1.3)], col='4a4030')
    return s

@scene
def desert_ring():
    s = Scene('cairodusk', 413); s.sky(horizon=58, cloud_y=(16, 28))
    dunes(s, 60, 7, 'c8925e', 5)
    cx, cy = 230, 74
    d = np.hypot((s.X - cx) / 3.2, s.Y - cy)
    s.fill(d < 9, hexc('0a0806'), lit=False); s.fill((d < 11) & (d >= 9), hexc('3a2414'), lit=False)  # 모래 위 검은 고리
    s.fill((d < 8) & (s.noise(4, 1, 2, seed=2) > .6), hexc('2a1a0a'), .8, lit=False)
    s.rgb += (np.clip(1 - d / 22, 0, 1) ** 2)[..., None] * hexc('ffb060') * .12
    for k in range(40):
        x, y = s.rng.integers(cx - 50, cx + 50), s.rng.integers(cy - 14, cy - 2)
        s.fill(s.rect(x, y, x + 1, y + 1), hexc('ffd890'), .6, lit=False)  # 떠오르는 모래알
    for x in range(0, 140, 10): s.fill(s.rect(x, 78, x + 1, 92), hexc('3a2a20'))  # 철조망
    s.fill(s.line([(0, 80), (140, 80)]) | s.line([(0, 86), (140, 86)]), hexc('5a4a3a'), .8)
    s.fill(s.rect(40, 30, 44, 90) | s.rect(70, 30, 74, 90), hexc('4a3a2a')); s.fill(s.rect(34, 22, 80, 32), hexc('5a4a34')); s.fill(s.rect(38, 24, 76, 28), hexc('2a1e14'))  # 관측소 망루
    s.glowfill(s.rect(46, 25, 66, 27), hexc('ffc070'), .7); s.lamps.append((56, 26, 40, hexc('ffc070'), .6))
    for x in (100, 120): s.lamp(x, 70, r=20, k=.6)
    s.people([(60, 22, .8), (130, 96, 1.2)], col='2a1a16')
    return s

@scene
def giza_house():
    s = Scene('cairodusk', 415); s.t = dict(s.t, wall='c89a6a', wall2='a87a52', floor='6a3a24', ceil='4a3022', trim='2a7a8a', amb=.7)
    s.room(bx0=120, by0=14, bx1=290, by1=68, windows=0, floor_kind='carpet')
    win = s.rect(176, 22, 236, 54); s.fill(win, s.vgrad([(22, hexc('8a5a6a')), (54, hexc('ffc070'))]), lit=False)
    s.emis = np.where(win[..., None], hexc('ffb060') * .3, s.emis)
    s.fill(win & s.poly([(184, 54), (204, 36), (224, 54)]), hexc('a86a40'), lit=False); s.fill(win & s.poly([(218, 54), (228, 45), (238, 54)]), hexc('9a603a'), lit=False)
    s.fill(s.rect(204, 22, 207, 54), hexc('4a3022')); s.fill(s.rect(176, 37, 236, 39), hexc('4a3022'))
    s.fill(s.rect(60, 84, 350, 90), hexc('8a2a2a')); s.fill(s.rect(60, 84, 350, 90) & (s.X.astype(int) % 6 < 3), hexc('d8a040'), .5)  # 낮은 방석 자리
    s.fill(s.rect(160, 76, 250, 80), hexc('5a3a24')); s.fill(s.rect(168, 80, 172, 88) | s.rect(238, 80, 242, 88), hexc('3a2418'))
    for x in (180, 205, 230): s.fill(s.disc(x, 74, 4), hexc('e8d8b8')); steam(s, x, 70, 2, .3)
    for x in (140, 270): s.fill(s.rect(x - 6, 30, x + 6, 46), hexc('e8d8b8')); s.fill(s.rect(x - 5, 31, x + 5, 45), hexc('6a5a4a'), .7)  # 액자
    s.pendant(205, 8, 4, 70, .8)
    return s

@scene
def plane_cabin():
    s = Scene('nov', 417); s.t = dict(s.t, wall='e4e4e8', wall2='c8c8d0', floor='4a4a5a', ceil='f0f0f4', trim='4d63ac', amb=.66)
    s.room(bx0=170, by0=24, bx1=240, by1=66, windows=0, floor_kind='carpet')
    for side in (-1, 1):
        for k in range(5):
            t = k / 5; x = 205 + side * (60 + 150 * (1 - t) ** 1.4); y = 66 + 34 * (1 - t) ** 1.2; sc = 1 - t * .7
            s.fill(s.rect(x - 14 * sc, y - 26 * sc, x + 14 * sc, y), hexc('2a3a6a')); s.fill(s.rect(x - 14 * sc, y - 26 * sc, x + 14 * sc, y - 22 * sc), hexc('e8e8f0'))
    for side in (-1, 1):
        for k in range(4):
            t = k / 4; x = 205 + side * (110 + 90 * (1 - t)); y = 30 + 8 * (1 - t)
            w_ = 6 * (1 - t * .6) + 2; s.fill(((s.X - x) / w_) ** 2 + ((s.Y - y) / (w_ * 1.3)) ** 2 < 1, hexc('1a2040'), lit=False)
            s.glowfill(((s.X - x) / (w_ * .4)) ** 2 + ((s.Y - y + 1) / (w_ * .4)) ** 2 < 1, hexc('ffc890'), .4)
    for k in range(8): s.glowfill(s.rect(176 + k * 8, 26, 180 + k * 8, 27), hexc('fff0d0'), .6)
    s.lamps += [(205, 30, 120, hexc('fff0d8'), .6)]
    return s

def sand_hall(seed, theme_extra=None):
    s = Scene('sand', seed)
    if theme_extra: s.t = dict(s.t, **theme_extra)
    s.room(bx0=150, by0=20, bx1=260, by1=64, windows=0, floor_kind='tiles')
    return s

@scene
def sand_corridor():
    s = sand_hall(421)
    for side in (-1, 1):  # 기둥 줄
        for k in range(5):
            t = k / 5; x = 205 + side * (55 + 150 * (1 - t) ** 1.3); top = 20 * t + 0 * (1 - t); bot = 64 * t + H * (1 - t); w_ = 4 + 12 * (1 - t)
            s.fill(s.rect(x - w_, top, x + w_, bot), hexc('b8945a') * (.8 + .2 * t)); s.fill(s.rect(x - w_, top, x + w_, top + 3 + 3 * (1 - t)), hexc('d8b070'))
            glyphs(s, x - w_ + 2, top + 8, x + w_ - 2, bot - 6, seed=k * 2 + (side > 0), k=.4)
    glyphs(s, 155, 26, 255, 58, seed=9, k=.5)
    s.fill(s.rect(0, 80, W, H) & (s.noise(20, 2, 2, seed=4) > .55), hexc('e8c88a'), .5)  # 흘러내린 모래
    for x in (110, 300): s.glowfill(s.rect(x - 1, 40, x + 2, 44), hexc('ffb050'), 1.1); s.lamps.append((x, 42, 50, hexc('ffb050'), .8))
    s.glowfill(s.rect(196, 30, 214, 64), hexc('ffd890'), .3)
    return s

@scene
def mirror_corridor():
    s = sand_hall(423, dict(wall='5a4a34', wall2='3a3022', floor='4a3820'))
    for side in (-1, 1):  # 금테 거울
        for k in range(4):
            t = (k + .5) / 4.5; x0 = (1 - t) * 0 + t * 150 if side < 0 else W - ((1 - t) * 0 + t * (W - 260))
            w_ = 26 * (1 - t) + 6; y0 = 4 * (1 - t) + 22 * t; y1 = H * (1 - t) * .85 + 62 * t
            xa, xb = (x0, x0 + w_) if side < 0 else (x0 - w_, x0)
            m = s.rect(xa, y0, xb, y1); s.fill(m, hexc('d8b060')); inner = s.rect(xa + 2, y0 + 2, xb - 2, y1 - 2)
            s.fill(inner, s.vgrad([(y0, hexc('8a7a6a')), (y1, hexc('3a3028'))]), lit=False)
            s.fill(inner & (np.abs(s.X - (xa + xb) / 2) < 2) & (s.Y > (y0 + y1) / 2 - 6), hexc('1a140c'), .7, lit=False)  # 비친 그림자
            s.glowfill(inner & (s.X < xa + 4), hexc('fff0d0'), .25)
    m = s.rect(185, 24, 225, 64); s.fill(m, hexc('d8b060')); s.fill(s.rect(188, 27, 222, 61), hexc('6a5a4a'), lit=False)
    s.fill(s.rect(201, 38, 209, 61), hexc('1a140c'), .8, lit=False); s.fill(s.disc(205, 35, 4), hexc('1a140c'), .8, lit=False)
    s.lamps += [(205, 30, 90, hexc('ffd890'), .7)]
    return s

@scene
def scribe_library():
    s = sand_hall(425, dict(wall='6a5030', wall2='4a3820', floor='5a4028'))
    s.shelves(-1, '4a3420', books=False); s.shelves(1, '4a3420', books=False)
    bx0, by0, bx1, by1 = s.box[:4]
    for y in range(0, H, 5):  # 두루마리 칸
        for x in list(range(0, int(bx0), 7)) + list(range(int(bx1) + 2, W, 7)):
            if s.rng.random() < .7: s.fill(s.disc(x + 3, y + 2.5, 1.8), hexc(['e8d8b0', 'd8c498', 'c8b080'][x % 3]), .9)
    s.fill(s.rect(170, 44, 240, 64), hexc('3a2818')); s.fill(s.rect(166, 42, 244, 44), hexc('8a6a3a'))  # 서기관의 책상
    s.fill(s.rect(180, 36, 230, 42), hexc('f0e0b8')); glyphs(s, 182, 37, 228, 41, col='2a1a0a', seed=3, k=.8)
    s.fill(s.line([(232, 30), (222, 40)]), hexc('e8e0d0'))  # 깃펜
    for k in range(30):  # 떠다니는 글자 조각
        x, y = s.rng.integers(130, 280), s.rng.integers(10, 40)
        s.glowfill(s.rect(x, y, x + 2, y + 1), hexc('ffd890'), .6)
    s.lamps += [(205, 40, 100, hexc('ffd080'), .8)]
    return s

@scene
def ripening_room():
    s = sand_hall(427, dict(wall='6a4a30', wall2='4a3420', floor='4a3424', ceil='1e140a'))
    for row in range(4):  # 옹기 마흔여덟
        t = row / 4; y = 64 + (H - 64) * (1 - t) ** 1.1; h = 6 + 16 * (1 - t); n = 6 + row * 2
        span = 150 + 250 * (1 - t)
        for i in range(n):
            x = 205 + (i - (n - 1) / 2) * span / n
            if abs(x - 205) < 12 + 20 * (1 - t): continue
            jar(s, x, y, h, ['6a3a20', '7a4428', '5a3018'][(i + row) % 3])
    for x in (60, 350):  # 천장에서 내려온 관
        s.fill(s.rect(x - 2, 0, x + 2, 50), hexc('8a6a40')); s.fill(s.rect(x - 4, 50, x + 4, 54), hexc('6a5030'))
    s.fill(s.line([(60, 20), (150, 30), (260, 30), (350, 20)], 2), hexc('8a6a40'))
    s.glowfill(s.rect(196, 34, 214, 64), hexc('ffb050'), .25)
    s.lamps += [(205, 50, 120, hexc('ffb060'), .8), (80, 70, 40, hexc('ff9040'), .5), (330, 70, 40, hexc('ff9040'), .5)]
    return s

@scene
def tablet_room():
    s = sand_hall(429, dict(wall='7a5a34', wall2='5a4026', floor='5a4026'))
    bx0, by0, bx1, by1 = s.box[:4]
    m = s.rect(160, 22, 250, 62); s.fill(m, hexc('a8885a')); s.fill(s.rect(158, 20, 252, 22), hexc('d8b060'))  # 큰 석판
    glyphs(s, 164, 26, 246, 58, col='3a2410', seed=13, k=.75)
    s.fill(s.rect(194, 40, 216, 48), hexc('d8b060'), .9); s.fill(s.rect(190, 38, 220, 40), hexc('d8b060'), .9)  # 솥과 뚜껑 그림
    s.glowfill(s.rect(194, 40, 216, 48), hexc('ffd890'), .4)
    for side in (-1, 1):
        for k in range(3):
            x = 205 + side * (90 + k * 55); h = 30 - k * 4
            s.fill(s.rect(x - 12, 92 - h - k * 6, x + 12, 92 - k * 6), hexc('8a6a44')); glyphs(s, x - 10, 94 - h - k * 6, x + 10, 88 - k * 6, seed=k + 20 + side, k=.5)
    s.lamps += [(205, 40, 100, hexc('ffd890'), .9)]
    return s

@scene
def tasting_room():
    s = sand_hall(431, dict(wall='3a2a1a', wall2='2a1e12', floor='3a2816', ceil='120a04', amb=.5))
    s.fill(s.poly([(70, 100), (340, 100), (300, 76), (110, 76)]), hexc('5a2a1a'))  # 긴 식탁
    s.fill(s.poly([(70, 100), (340, 100), (300, 76), (110, 76)]) & (np.abs(s.X - 205) < (s.Y - 60) * 1.6), hexc('e8d8b8'), .85)
    for k in range(7):
        t = k / 7; y = 78 + 20 * t; half = 90 + 110 * t
        for sg in (-1, 1): s.fill(s.disc(205 + sg * half * .55, y, 2 + 2 * t), hexc('d8c8a8')); s.fill(s.disc(205 + sg * half * .55, y, 1 + t), hexc('6a2a1a'))
    cx, cy = 205, 40
    s.fill(((s.X - cx) / 26) ** 2 + ((s.Y - cy) / 22) ** 2 < 1, hexc('6a1a1a'))  # 벽에 박힌 숙성된 심장
    s.fill((((s.X - cx) / 26) ** 2 + ((s.Y - cy) / 22) ** 2 < 1) & (s.noise(5, 5, 2, seed=9) > .55), hexc('a83a2a'), .8)
    s.glowfill(((s.X - cx) / 10) ** 2 + ((s.Y - cy) / 8) ** 2 < 1, hexc('ffb040'), .6)
    for a in np.linspace(0, 2 * np.pi, 9)[:-1]:
        s.fill(s.line([(cx + np.cos(a) * 24, cy + np.sin(a) * 20), (cx + np.cos(a) * 90, cy + np.sin(a) * 50)], 2), hexc('5a2a14'), .9)  # 뻗은 관
    for x in (80, 330): s.glowfill(s.rect(x - 1, 50, x + 2, 54), hexc('ffb050'), 1.0); s.lamps.append((x, 52, 40, hexc('ffb050'), .6))
    s.lamps += [(205, 40, 90, hexc('ff9040'), .8)]
    return s


# ===== 18차 Part 3: 서울 12월 · 첫눈 (dec / decdusk / decnight / snownight) =====
def bungeo_cart(s, x, base, lit=False):
    # 붕어빵 노점: 빨간 천막, 김
    s.fill(s.rect(x - 12, base - 14, x + 12, base), hexc('8a8a90')); s.fill(s.rect(x - 12, base - 14, x + 12, base - 11), hexc('5a5a62'))
    s.fill(s.poly([(x - 15, base - 15), (x + 15, base - 15), (x + 12, base - 22), (x - 12, base - 22)]), hexc('c83a32'))
    s.fill(s.poly([(x - 15, base - 15), (x + 15, base - 15), (x + 12, base - 22), (x - 12, base - 22)]) & (s.X.astype(int) % 6 < 3), hexc('f0e8dc'), .9)
    for k in range(4): s.fill(s.disc(x - 7 + k * 4.5, base - 12, 1.6), hexc('c8843a'))
    steam(s, x - 2, base - 24, 4, .4)
    if lit: s.glowfill(s.rect(x - 10, base - 11, x + 10, base - 9), hexc('ffd080'), .7); s.lamps.append((x, base - 12, 34, hexc('ffc070'), .8))

def low_cloud(s, y0, y1, k=.8, seed=5):
    n = s.noise(40, 4, 3, seed=seed)
    band = np.exp(-((s.Y - (y0 + y1) / 2) / ((y1 - y0) / 2 + .1)) ** 2)
    s.fill((n * band) > .3, s.C(s.t['cloud'][1]) * .9 + s.C(s.t['cloud'][0]) * .1, np.clip(band * k, 0, .95), lit=False)

@scene
def dec_street():
    s = Scene('dec', 401); s.street(wins=.25, signs=['c83a3a', '4d63ac', 'e8a040', '3a8a5a'], awnings=['5a5a6a', '8a3a3a', '4a5a7a', '6a6a5a'])
    low_cloud(s, 0, 14, .9, 41)
    for x, h in ((30, 40), (380, 44), (70, 30), (340, 30)): bare_tree(s, x, 98, h, seed=x, col='4a4440', blossom=False)
    bungeo_cart(s, 120, 96)
    s.people([(160, 98, 1.5), (176, 97, 1.4), (250, 96, 1.3), (200, 84, .9), (222, 86, 1.0), (290, 99, 1.6)], col='2a2a36')
    for x, y in ((160, 84), (176, 84), (290, 84)): s.fill(s.rect(x - 2, y, x + 2, y + 2), hexc('c84a3a'), .9)  # 목도리
    return s

@scene
def dec_dusk():
    s = Scene('decdusk', 403); s.sky(horizon=54, cloud_y=(14, 28))
    s.skyline(54, 34, 403, .5, 'b1', .1, wins=30, roofs=False)
    white_tower(s, 205, w=14, top=-4, base=56, glow=.2)
    low_cloud(s, 0, 16, 1.0, 43)  # 74층 높이를 덮은 구름
    s.fill((((s.X - 205) / 60) ** 2 + ((s.Y - 8) / 9) ** 2 < 1) & (s.noise(8, 3, 2, seed=44) > .35), hexc('8a7a86'), .95, lit=False)
    s.fill((((s.X - 205) / 44) ** 2 + ((s.Y - 12) / 5) ** 2 < 1) & (s.noise(8, 3, 2, seed=45) > .4), hexc('b89a92'), .7, lit=False)
    s.fill(s.rect(0, 54, W, 70), s.vgrad([(54, hexc('9a7a7a')), (70, hexc('3a3a4c'))]), lit=False)
    s.fill(s.rect(0, 54, W, 70) & (s.noise(14, 1, 2, seed=8) > .64) & (s.Y.astype(int) % 2 == 0), hexc('e8b090'), .45, lit=False)
    s.fill(s.rect(0, 50, W, 52), hexc('3a3848')); s.fill(s.rect(0, 50, W, 52) & (s.X.astype(int) % 11 == 0), hexc('ffd090'), .9, lit=False)  # 다리
    s.ground(70, 'ground')
    for x in (60, 150, 260, 350): s.lamp(x, 66, 40, .8)
    s.people([(110, 96, 1.4), (124, 97, 1.3), (300, 98, 1.5)], col='1e1c28')
    return s

@scene
def dec_night():
    s = Scene('decnight', 405); s.sky(clouds=True, cloud_y=(4, 14))
    alley_walls(s, 405, hansuk=True)
    bungeo_cart(s, 92, 92, lit=True)
    s.people([(300, 98, 1.5), (316, 97, 1.4)], col='12121c')
    return s

@scene
def jaemin_office():
    s = Scene('dec', 407); s.t = dict(s.t, wall='d6d2ca', wall2='bab4aa', floor='6a5a4a', trim='3a4a6a'); s.indoor = True
    s.room(windows=3, win_kind='rect', win_y=(16, 50), floor_kind='carpet')
    white_tower(s, 205, w=6, top=16, base=50, glow=.15)  # 창 너머 흰 탑 (윗부분은 구름)
    s.fill(s.rect(120, 16, 290, 24), hexc('c8ccd2'), .85, lit=False)
    s.fill(s.rect(140, 62, 270, 72), hexc('4a3426')); s.fill(s.rect(140, 60, 270, 62), hexc('6a4a36'))  # 책상
    s.fill(s.rect(176, 56, 206, 60), hexc('d8c890')); s.fill(s.rect(178, 57, 204, 58), hexc('b8a870'))  # 누런 서류철
    for x in (226, 238): s.fill(s.rect(x, 55, x + 6, 60), hexc('f4f0e8')); s.fill(s.rect(x + 1, 55, x + 5, 56), hexc('4a3020'))  # 커피 두 잔
    s.fill(s.rect(214, 57, 222, 58), hexc('1a1a22'))  # 만년필
    shelves = s.rect(20, 20, 100, 80); s.fill(shelves, hexc('5a4030'))
    for y in range(24, 78, 9): s.fill(s.rect(22, y, 98, y + 6) & (s.noise(3, 1, 1, seed=y) > .3), hexc(['8a3a2a', '3a4a6a', 'd8c8a0', '4a6a4a'][y % 4]), .9)
    s.fill(s.rect(330, 30, 332, 80), hexc('8a8a8a')); s.fill(s.rect(332, 30, 350, 42), hexc('2a3a6a')); s.fill(s.poly([(337, 33), (345, 33), (345, 37), (341, 40), (337, 37)]), hexc('d8b050'))  # 관리국 깃발 (남색 바탕 금 방패)
    return s

@scene
def conf_room():
    s = Scene('dec', 409); s.t = dict(s.t, wall='c8ccd4', wall2='aab0bc', floor='5a6070', ceil='e8eaee', trim='3a4a6a'); s.indoor = True
    s.room(windows=0, floor_kind='carpet')
    s.fill(s.rect(150, 16, 260, 46), hexc('1a1e2a')); s.glowfill(s.rect(152, 18, 258, 44), hexc('2a3a5a'), .5)  # 화면
    for cx, k in ((192, 1), (214, .7)): s.fill(((s.X - cx) / 9) ** 2 + ((s.Y - 30) / 8) ** 2 < 1, hexc('c84a4a') * k)  # 심장 둘
    s.fill((((s.X - 214) / 12) ** 2 + ((s.Y - 30) / 11) ** 2 < 1) & (((s.X - 214) / 10) ** 2 + ((s.Y - 30) / 9) ** 2 >= 1), hexc('f4f4f8'), .8, lit=False)
    tab = s.poly([(160, 60), (250, 60), (330, H), (80, H)]); s.fill(tab, hexc('6a4a36')); s.fill(tab & (s.Y < 62), hexc('8a6a4a'))
    for k in range(5):
        t = k / 5; y = 64 + 34 * t; hx = 45 + 80 * t
        for sg in (-1, 1):
            x = 205 + sg * hx * .95
            s.fill(s.rect(x - 2 - 3 * t, y - 4 - 4 * t, x + 2 + 3 * t, y), hexc('1e222e'))  # 의자
            s.fill(s.rect(x - sg * (12 + 10 * t) - 3, y - 2, x - sg * (12 + 10 * t) + 3, y), hexc('f4f4f0'))  # 이름표
    s.pendant(150, 4, r=60, k=.7); s.pendant(260, 4, r=60, k=.7)
    return s

@scene
def white_room():
    s = Scene('dec', 411); s.indoor = True; s.t = dict(s.t, amb=1.0)
    s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('f2f2f4')), (60, hexc('e6e6ea')), (H, hexc('d8d8de'))]), lit=False)
    back = s.rect(130, 14, 280, 70); s.fill(back, hexc('f8f8fa'), lit=False)
    for x0, x1 in ((130, 0), (280, W)):  # 둥근 모서리 그림자
        s.fill(s.line([(x0, 14), (x1, -10)], 2) | s.line([(x0, 70), (x1, H + 10)], 2), hexc('d0d0d8'), .5, lit=False)
    s.fill(s.rect(130, 13, 280, 15) | s.rect(130, 69, 280, 71), hexc('dcdce2'), .6, lit=False)
    veins = (s.noise(12, 4, 3, seed=11) > .62) & (s.noise(40, 40, 1, seed=3) > .5)
    s.fill(veins & (s.Y < 90), hexc('3a3a44'), .09, lit=False)  # 흰 도료 아래 검은 결
    s.fill(s.rect(230, 54, 276, 62), hexc('ffffff'), lit=False); s.fill(s.rect(230, 62, 276, 66), hexc('c8c8d0'), lit=False)  # 침대
    s.fill(s.rect(40, 20, 80, 88), hexc('e0e0e6'), lit=False); s.fill(s.rect(42, 22, 78, 86), hexc('ececf0'), lit=False)  # 문
    s.fill(s.rect(72, 52, 75, 56), hexc('a8a8b0'), lit=False)
    s.glowfill(s.rect(170, 12, 240, 14), hexc('ffffff'), .6)
    return s

@scene
def tower_lobby():
    s = Scene('dec', 413); s.t = dict(s.t, wall='d8d6d2', wall2='bcb8b2', floor='9a968e', ceil='e8e6e2', trim='4a5a7e'); s.indoor = True
    s.room(bx0=70, by0=4, bx1=340, by1=70, windows=0, floor_kind='tiles')
    sky = s.rect(110, 4, 300, 20); s.fill(sky, hexc('a8aeb8'), lit=False)  # 유리 천장
    s.fill(sky & (s.X.astype(int) % 16 == 0), hexc('5a5e6a'), lit=False)
    s.fill(s.rect(90, 24, 170, 46), hexc('14161e')); s.glowfill(s.rect(92, 26, 168, 44), hexc('1e2230'), .3)  # 세계 랭킹 전광판
    for k, (w, c) in enumerate(((58, 'ffa040'), (54, 'ffa040'), (40, 'e8e8f0'), (34, 'e8e8f0'))):
        s.glowfill(s.rect(96, 28 + k * 4, 96 + w, 30 + k * 4) & (s.X.astype(int) % 3 < 2), hexc(c), .8)
    s.glowfill(s.rect(150, 32, 166, 34), hexc('ff4040'), .9)  # 74F 경계
    gate = s.poly([(250, 70), (250, 34), (262, 24), (296, 24), (308, 34), (308, 70)]); s.fill(gate, hexc('3a3e52'))  # 74층 진입 게이트
    s.glowfill(s.poly([(256, 70), (256, 36), (265, 29), (293, 29), (302, 36), (302, 70)]), hexc('f0f0ff'), .6); s.lamps.append((279, 50, 70, hexc('e8ecff'), .7))
    s.glowfill(s.rect(270, 20, 288, 22), hexc('ffd040'), 1.0)
    cx, by = 205, 92  # 청동 솥과 유리 난간
    s.fill(((s.X - cx) / 34) ** 2 + ((s.Y - (by - 12)) / 14) ** 2 < 1, hexc('3e5a48'))
    s.fill(s.rect(cx - 34, by - 26, cx + 34, by - 12), hexc('3e5a48')); s.fill(((s.X - cx) / 34) ** 2 + ((s.Y - (by - 26)) / 4) ** 2 < 1, hexc('2a3a30'))
    s.fill(((s.X - cx) / 32) ** 2 + ((s.Y - (by - 26)) / 3) ** 2 < 1, hexc('5a4a2a'))
    for k in range(14): s.glowfill(s.disc(cx - 26 + k * 4, by - 26 + (k % 3 - 1) * .6, .6), hexc('ffe090'), .9)  # 동전
    s.fill(s.rect(cx - 34, by - 20, cx + 34, by - 18) & (s.noise(4, 1, 1, seed=2) > .5), hexc('7a9a80'), .8)
    s.fill(s.rect(cx - 44, by - 30, cx + 44, by - 29) | s.rect(cx - 44, by - 30, cx - 43, by) | s.rect(cx + 43, by - 30, cx + 44, by), hexc('c8d8e8'), .7, lit=False)
    s.fill(s.rect(cx - 44, by - 30, cx + 44, by), hexc('d8e8f4'), .12, lit=False)
    s.fill(s.rect(cx + 50, by - 16, cx + 64, by - 6), hexc('3a3a44')); s.fill(s.rect(cx + 52, by - 14, cx + 62, by - 8), hexc('e8e4d8'))  # 안내판
    s.pendant(150, 2, len_=4, r=60, k=.6); s.pendant(260, 2, len_=4, r=60, k=.6)
    return s

@scene
def warehouse():
    s = Scene('decnight', 415); s.indoor = True; s.t = dict(s.t, wall='3a3c46', wall2='2c2e38', floor='3a3a40', ceil='14141c', amb=.35)
    s.room(bx0=100, by0=10, bx1=310, by1=72, windows=0, floor_kind='tiles')
    s.fill(s.rect(0, 0, W, 72) & (s.X.astype(int) % 6 == 0), hexc('24262e'), .6)  # 골함석 벽
    for x0, y0 in ((20, 56), (36, 64), (330, 60), (350, 52)):  # 상자
        s.fill(s.rect(x0, y0, x0 + 26, y0 + 20), hexc('5a4a34')); s.fill(s.rect(x0, y0, x0 + 26, y0 + 2) | s.rect(x0 + 12, y0, x0 + 14, y0 + 20), hexc('3a3022'))
    jar(s, 205, 92, 54, '3a2418', lid=False)  # 49번 옹기 (사람 키보다 큰)
    s.fill(s.disc(205, 66, 4), hexc('b02a22')); s.fill(s.rect(194, 50, 216, 52), hexc('e8e0d0'), .3, lit=False)
    s.fill(s.rect(196, 46, 214, 48) & (s.X.astype(int) % 4 < 2), hexc('f0f0f0'), .7, lit=False)  # 분필 숫자
    for k in range(9): s.fill(s.disc(170 + k * 8, 96 + (k % 2), 1.6), hexc('6a6a74'))  # 풀린 쇠사슬
    for x in (140, 268, 290): s.fill(((s.X - x) / 9) ** 2 + ((s.Y - 92) / 5) ** 2 < 1, hexc('7a6a4a'))  # 빈 마대
    s.fill((s.noise(20, 2, 2, seed=5) > .66) & (s.Y > 88), hexc('0a0a0e'), .8)  # 검은 가루
    s.fill(s.rect(60, 80, 100, 86), hexc('5a5e66')); s.fill(s.rect(62, 86, 64, 98) | s.rect(96, 86, 98, 98), hexc('3a3e46'))  # 사무 책상
    s.fill(s.rect(190, 8, 220, 10), hexc('e8f0f0')); s.glowfill(s.rect(192, 9, 218, 10), hexc('f0fff8'), 1.2)
    s.lamps.append((205, 12, 90, hexc('e0f4f0'), 1.0))
    return s

@scene
def festival():
    s = Scene('decnight', 417); s.sky(horizon=50, cloud_y=(4, 12))
    s.skyline(50, 34, 417, .55, 'b1', .1, wins=40, roofs=False)
    white_tower(s, 330, w=10, top=-4, base=52, glow=.2)
    cloth = s.poly([(60, -2), (360, -2), (352, 40), (68, 40)])  # 강 위에 드리운 흰 식탁보
    s.fill(cloth, s.vgrad([(0, hexc('8a8aa0')), (40, hexc('d8d8e4'))]), .85, lit=False); s.fill(cloth & (s.X.astype(int) % 22 < 3), hexc('6a6a84'), .5, lit=False)
    for x in range(68, 352, 6): s.fill(s.disc(x + 3, 40, 2.4) & (s.Y > 40), hexc('ecebf2'), .9, lit=False)  # 레이스 끝
    s.glowfill(cloth & (s.Y > 30), hexc('ffffff'), .12); s.lamps.append((205, 30, 120, hexc('f0f0ff'), .3))
    s.fill(s.rect(0, 50, W, 62), s.vgrad([(50, hexc('3a3a54')), (62, hexc('14162a'))]), lit=False)
    s.ground(62, 'ground')
    for i, x in enumerate(range(20, W, 56)):  # 흰 천막 줄
        s.fill(s.poly([(x - 20, 80), (x + 20, 80), (x, 64)]), hexc('e8e8ee')); s.fill(s.rect(x - 18, 80, x + 18, 92), hexc('d4d4dc'))
        s.glowfill(s.rect(x - 14, 82, x + 14, 90), hexc('ffd890'), .5); s.lamps.append((x, 86, 30, hexc('ffc878'), .6))
    s.fill(s.line([(0, 62), (W, 60)]), hexc('2a2a34'), .8)
    for x in range(0, W, 9): s.glowfill(s.disc(x, 61 - x / W * 2 + (x % 18) / 9, .8), hexc(['ffd060', 'ff8a6a', 'a8d0ff'][x % 3]), 1.0)  # 줄 전구
    s.people([(x, 100 - (x % 7) * .4, 1.2 + (x % 5) * .08) for x in range(8, W, 13)], col='14141e')
    return s

@scene
def false_table_river():
    s = Scene('snownight', 419); s.sky(horizon=46, cloud_y=(4, 14))
    s.skyline(46, 30, 419, .6, 'b1', .1, wins=50, roofs=False)
    white_tower(s, 350, w=10, top=-4, base=48, glow=.3)
    for k in range(10): s.fill(s.rect(345 - k * 3, 2 + k * 4, 352 - k * 3, 4 + k * 4), hexc('f4f4ff'), .8, lit=False)  # 눈 계단
    s.fill(s.rect(0, 46, W, H), s.vgrad([(46, hexc('2a2a40')), (H, hexc('0c0c18'))]), lit=False)  # 한강
    s.fill(s.rect(0, 42, W, 44), hexc('3a3850')); s.fill(s.rect(0, 42, W, 44) & (s.X.astype(int) % 10 == 0), hexc('ffd090'), .8, lit=False)  # 마포대교
    top = s.poly([(150, 56), (260, 56), (390, 86), (20, 86)])  # 강폭만 한 식탁
    s.fill(top, hexc('e8e4ec')); s.fill(top & (s.noise(10, 3, 2, seed=4) > .6), hexc('d8c890'), .6)
    s.fill(s.poly([(20, 86), (390, 86), (390, 89), (20, 89)]), hexc('b8b4c4'))
    for x0, x1 in ((40, 50), (360, 370), (150, 156), (254, 260)):  # 다리 넷
        s.fill(s.rect(x0, 89 if x0 < 100 or x0 > 300 else 58, x1, H), hexc('101018'))
    for k in range(9):  # 식기와 의자
        t = k / 9; x = 150 - 120 * t + 4; x2 = 260 + 120 * t - 4; y = 58 + 26 * t
        for xx in (x + 10 * t + 6, x2 - 10 * t - 6): s.fill(s.disc(xx, y, 1 + 2 * t), hexc('f4f0f8')); s.fill(s.disc(xx, y, .5 + t), hexc('c8c0d0'))
    s.fill(s.rect(196, 44, 214, 58), hexc('e8e4ec')); s.fill(s.rect(194, 42, 216, 44), hexc('f4f0f8'))  # 상석
    gold = (s.noise(60, 60, 1, seed=8) > .78) & (s.Y < 90)
    s.glowfill(gold & top, hexc('ffd060'), .6); s.lamps.append((205, 70, 150, hexc('ffd070'), .6))
    return s


# ===== 19차 Part 4 (10~13장) =====
def sea_of_clouds(s, y, k=1.0, seed=9):
    # 발아래 구름 바다
    n = s.noise(40, 6, 3, seed=seed)
    m = (s.Y > y + (n - .5) * 8)
    s.fill(m, s.vgrad([(y, s.C(s.t['cloud'][1])), (H, s.C(s.t['cloud'][0]))]), k, lit=False)
    s.fill(m & (n > .6), hexc('ffffff'), .3 * k, lit=False)
    return m

def tower_wall(s, x0, x1, seed=3):
    # 한강의 흰 탑 외벽 (가까이서 본 결)
    m = s.rect(x0, 0, x1, H); s.fill(m, hexc('cdd2de'))
    s.fill(m & (s.X > x0 + (x1 - x0) * .55), hexc('b4bacb'))
    s.fill(m & (s.Y.astype(int) % 9 == 0), hexc('a8aec0'), .7)
    s.fill(m & (s.noise(3, 8, 2, seed=seed) > .64), hexc('eef0f6'), .5)
    s.fill(s.rect(x0, 0, x0 + 2, H), hexc('f8f8ff'), .7, lit=False)
    return m

def crowned(s, x, base, sc=1.0, crack=True, col='6a6a5a'):
    # 앉은 사람 + 금 간 금관
    s.fill(s.poly([(x - 3 * sc, base), (x - 2.6 * sc, base - 7 * sc), (x, base - 8.5 * sc), (x + 2.6 * sc, base - 7 * sc), (x + 3 * sc, base)]), hexc(col))
    s.fill(s.disc(x, base - 10 * sc, 1.8 * sc), hexc('c8a88a'))
    s.fill(s.rect(x - 2 * sc, base - 13.2 * sc, x + 2 * sc, base - 11.6 * sc), hexc('d8b040'))
    for d in (-1.6, 0, 1.6): s.fill(s.disc(x + d * sc, base - 13.6 * sc, .7 * sc), hexc('ffd860'))
    if crack: s.glowfill(s.rect(x - .2 * sc, base - 14 * sc, x + .5 * sc, base - 11.6 * sc), hexc('ffffff'), 1.1)

@scene
def heart_table():
    s = Scene('heart', 431); s.indoor = True
    s.room(bx0=110, by0=14, bx1=300, by1=70, windows=3, win_y=(22, 50), win_kind='square')
    for x0, y0, x1, y1 in s.wins: s.glowfill(s.rect(x0, y0, x1, y1), hexc('ffffff'), 1.1)  # 창밖이 하얀 막
    counter(s, 300, 360, 60, h=14, col='6a4a36', top='c8b498')  # 가스레인지
    s.fill(s.rect(318, 46, 346, 58), hexc('7a7a80')); s.fill(s.rect(314, 44, 350, 46), hexc('9a9aa0'))  # 큰 솥과 뚜껑
    s.fill(s.rect(330, 30, 334, 44), hexc('f0ece4')); s.fill(s.disc(332, 28, 2.4), hexc('8a5a3a'))  # 흰 조리복의 등 (머리 갈색)
    s.fill(s.poly([(326, 44), (338, 44), (336, 32), (328, 32)]), hexc('f4f0e8'))
    s.fill(s.line([(328, 36), (322, 44)]) | s.line([(336, 36), (342, 44)]), hexc('f4f0e8'))  # 두 손으로 뚜껑을 누른다
    s.fill((s.noise(6, 4, 2, seed=2) > .6) & s.rect(318, 40, 346, 46), hexc('101014'), .8)  # 틈으로 새는 검은 것
    top = s.poly([(150, 72), (260, 72), (276, 84), (134, 84)]); s.fill(top, hexc('a87a52')); s.fill(s.rect(134, 84, 276, 86), hexc('6a4a30'))
    s.fill(s.rect(140, 86, 143, 100) | s.rect(267, 86, 270, 100), hexc('5a3a26'))
    for k, x in enumerate((160, 182, 205, 228, 250, 196)):
        y = 76 if k < 5 else 81; s.fill(s.disc(x, y, 3.2), hexc('f4f0e8')); s.fill(s.disc(x, y, 2.2), hexc('e8c890')); steam(s, x, y - 3, n=4, k=.3)
    for x, sc in ((150, 1.6), (172, 1.5), (238, 1.5), (262, 1.6)):  # 넷 (낡은 헌터 조끼)
        s.fill(s.poly([(x - 3 * sc, 86), (x - 2.6 * sc, 72), (x, 70), (x + 2.6 * sc, 72), (x + 3 * sc, 86)]), hexc('3a4a3a'))
        s.fill(s.disc(x, 67, 2 * sc), hexc('4a3224'))
    s.pendant(205, 8, len_=6, r=70, k=1.0)
    return s

@scene
def snow_stairs():
    s = Scene('stairsky', 433); s.sky(horizon=70, cloud_y=(40, 60))
    s.skyline(80, 64, 433, .7, 'b1', .1, wins=30, roofs=False)
    tower_wall(s, 300, 352)
    for k in range(26):  # 탑 외벽을 감고 오르는 흰 나선
        y = 96 - k * 4; x = 270 + (k % 6) * 6 if (k // 6) % 2 == 0 else 300 - (k % 6) * 6
        s.fill(s.rect(x, y, x + 16, y + 2), hexc('ffffff')); s.fill(s.rect(x, y + 2, x + 16, y + 3), hexc('7a84a4'))
    s.glowfill(s.rect(270, 0, 320, 100) & (s.noise(4, 4, 1, seed=1) > .8), hexc('ffffff'), .2)
    s.fill(s.rect(0, 88, 300, H), hexc('6a6a7a')); s.fill(s.rect(0, 86, 300, 88), hexc('e8e8f0'))  # 대합실 지붕
    s.fill(s.rect(0, 88, 300, H) & (s.X.astype(int) % 18 == 0), hexc('a8aec0'), .8)
    s.people([(120, 98, 1.3), (138, 98, 1.25), (150, 98, 1.3), (196, 98, 1.35), (210, 98, 1.3)], col='1a1a24')
    return s

@scene
def stair_landing():
    s = Scene('stairsky', 435); s.sky(horizon=50, cloud_y=(10, 24))
    sea_of_clouds(s, 58)
    tower_wall(s, 330, W)
    flat = s.poly([(60, 78), (330, 72), (330, H), (30, H)]); s.fill(flat, hexc('f2f2f8')); s.fill(flat & (s.noise(8, 2, 2, seed=3) > .6), hexc('d8dcec'), .7)
    s.fill(s.line([(30, H), (60, 78)]) | s.line([(60, 78), (330, 72)]), hexc('b8bcd4'))
    for k in range(6): s.fill(s.rect(300 - k * 2, 70 - k * 6, 330, 72 - k * 6), hexc('ffffff')); s.fill(s.rect(300 - k * 2, 72 - k * 6, 330, 73 - k * 6), hexc('7a84a4'))  # 위로 이어지는 계단
    s.fill(s.rect(160, 82, 230, 86), hexc('8a6a4a')); s.fill(s.rect(164, 86, 167, 94) | s.rect(223, 86, 226, 94), hexc('6a4a32'))  # 낮은 탁자
    s.fill(s.rect(160, 80, 230, 82), hexc('f8f8ff'), .8)
    for x in (172, 186, 200, 214): s.fill(s.rect(x, 77, x + 4, 80), hexc('e8e0d4')); s.fill(s.rect(x + 1, 77, x + 3, 78), hexc('3a2418'))
    s.fill(s.disc(194, 76, 3), hexc('6a3a24'))  # 흙 주전자
    for x in (156, 176, 210, 232): s.fill(s.rect(x, 90, x + 8, 92), hexc('7a5a3a')); s.fill(s.rect(x + 1, 92, x + 2, 98) | s.rect(x + 6, 92, x + 7, 98), hexc('5a3a28'))
    return s

@scene
def stair_marble():
    s = Scene('stairsky', 437); s.t = dict(s.t, glow=(300, 40, 'ffe8c0', .35)); s.sky(horizon=50, cloud_y=(8, 20))
    sea_of_clouds(s, 62)
    tower_wall(s, 340, W)
    flat = s.poly([(40, 74), (340, 70), (340, H), (10, H)]); s.fill(flat, hexc('ece8e4'))
    s.fill(flat & (s.noise(30, 4, 3, seed=6) > .64), hexc('c8c0b8'), .6)  # 대리석 결
    s.fill(flat & ((s.X.astype(int) + s.Y.astype(int) * 3) % 40 == 0), hexc('d8d0c8'), .5)
    s.fill(s.poly([(196, 92), (214, 92), (210, 70), (200, 70)]), hexc('3a2a22'))  # 독서대
    s.fill(s.poly([(190, 70), (220, 70), (222, 64), (188, 64)]), hexc('6a2a22')); s.fill(s.rect(192, 64, 218, 65), hexc('f0e8d8'))
    x = 236; s.fill(s.poly([(x - 5, 96), (x - 4, 64), (x, 60), (x + 4, 64), (x + 5, 96)]), hexc('121216'))  # 흰 장갑의 급사장
    s.fill(s.disc(x, 56, 3.2), hexc('f4f4f8')); s.fill(s.rect(x - 3, 56, x + 3, 60), hexc('f4f4f8'))  # 냅킨 얼굴
    s.fill(s.rect(x + 4, 72, x + 7, 75), hexc('f8f8ff')); s.glowfill(s.rect(x + 2, 70, x + 18, 72), hexc('e0e4f0'), .8)  # 은 쟁반
    s.lamps.append((236, 70, 60, hexc('f0f0ff'), .4))
    return s

@scene
def stair_top():
    s = Scene('stairdusk', 439); s.sky(horizon=56, cloud_y=(30, 44))
    sea_of_clouds(s, 70, k=.9)
    door = s.rect(150, 4, 262, 80); s.fill(s.rect(140, 0, 272, 82), hexc('e8e4ec')); s.fill(door, hexc('9aa0b4'))  # 흰 대리석 문틀, 은빛 문
    s.fill(door & (s.X.astype(int) % 28 == 10), hexc('7a8094'), .8); s.fill(s.rect(205, 4, 207, 80), hexc('6a7084'))
    s.fill(s.disc(206, 40, 18), hexc('c8ccd8')); s.fill(s.disc(206, 40, 15), hexc('b0b4c4')); s.glowfill(s.disc(206, 40, 2), hexc('ffffff'), 1.0)  # 뚜껑 모양 장식
    for k in range(3): s.fill(s.rect(196, 34 + k * 5, 216, 35 + k * 5), hexc('8a90a4'))
    flat = s.poly([(80, 82), (330, 82), (360, H), (50, H)]); s.fill(flat, hexc('dcdcec'))
    s.fill(s.rect(180, 86, 232, 89), hexc('e8e4ec')); s.fill(s.rect(184, 89, 186, 96) | s.rect(226, 89, 228, 96), hexc('b8b4c4'))  # 상석 자리 표 탁자
    s.fill(s.rect(150, 74, 158, 77), hexc('8a8a92')); s.glowfill(s.rect(151, 75, 157, 76), hexc('e8e8f0'), .4)  # 표찰
    for x, c in ((120, '3a4a6a'), (290, '4a3a4a')): s.fill(s.rect(x, 92, x + 20, 96), hexc(c)); s.fill(s.disc(x, 94, 2), hexc(c))  # 침낭 둘
    s.fill(s.rect(260, 90, 266, 94), hexc('3a3a40')); s.glowfill(s.rect(261, 88, 265, 90), hexc('6aa0ff'), .9)  # 버너
    s.lamps.append((263, 89, 40, hexc('ffc080'), .5))
    return s

def marble_tables(s, n=7, y0=48, y1=96, gold=True):
    for k in range(n):  # 끝없는 흰 대리석 식탁 (소실점으로)
        t = k / (n - 1); y = y0 + (y1 - y0) * t ** 1.4
        for side in (-1, 1):
            xa = VX + side * (14 + 150 * t); xb = VX + side * (40 + 260 * t)
            top = s.poly([(xa, y), (xb, y), (xb, y + 2 + 4 * t), (xa, y + 2 + 4 * t)])
            s.fill(top, hexc('ece8e4')); s.fill(s.poly([(xa, y + 2 + 4 * t), (xb, y + 2 + 4 * t), (xb, y + 3 + 6 * t), (xa, y + 3 + 6 * t)]), hexc('a8a098'))
            if gold:
                for j in range(3):
                    cx = xa + (xb - xa) * (j + .5) / 3; s.fill(s.rect(cx - .5, y - 3 - 4 * t, cx + .5, y), hexc('c8a050')); s.glowfill(s.disc(cx, y - 4 - 4 * t, .6 + t * .8), hexc('ffe090'), 1.0)
                    s.lamps.append((cx, y - 4 - 4 * t, 8 + 14 * t, hexc('ffd070'), .35))

def snow_chandeliers(s, n=9, seed=2):
    r = np.random.default_rng(seed)
    for _ in range(n):
        x, y = r.integers(10, W - 10), r.integers(4, 22)
        s.fill(s.line([(x, 0), (x, y)]), hexc('2a2228'), .6)
        for j in range(14): s.fill(s.disc(x + r.normal(0, 4), y + abs(r.normal(0, 3)), .6), hexc('f4f4ff'), .9, lit=False)
        s.glowfill(s.disc(x, y + 2, 1.2), hexc('ffffff'), .5)

@scene
def banquet_hall():
    s = Scene('feast74', 441); s.indoor = True
    s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('0c0a10')), (46, hexc('2a2228')), (60, hexc('5a4a40'))]), lit=False)
    s.fill(s.rect(0, 46, W, H), s.vgrad([(46, hexc('b8b0a8')), (H, hexc('e8e4e0'))]))
    s.fill(s.rect(0, 46, W, H) & (s.noise(30, 4, 3, seed=4) > .66), hexc('c8c0b4'), .5)
    snow_chandeliers(s, 14)
    marble_tables(s)
    s.fill(s.rect(176, 36, 234, 40), hexc('ece8e4')); s.fill(s.rect(170, 40, 240, 46), hexc('c8c0b8'))  # 상석 (계단 위)
    for k in range(3): s.fill(s.rect(172 + k * 2, 40 + k * 2, 238 - k * 2, 42 + k * 2), hexc('d8d0c8'))
    for k in range(7): crowned(s, 184 + k * 7, 36, sc=.5)
    rt = ((s.X - 205) / 40) ** 2 + ((s.Y - 70) / 8) ** 2 < 1; s.fill(rt, hexc('f4f0ec')); s.fill(rt & (s.Y > 74), hexc('c8c0b8'))  # 둥근 식탁
    for k in range(16):
        a = k / 16 * 2 * np.pi; x = 205 + 46 * np.cos(a); y = 70 + 10 * np.sin(a)
        s.fill(s.rect(x - 1.5, y - 5, x + 1.5, y + 2), hexc('e0d8d0')); s.fill(s.disc(205 + 34 * np.cos(a), 70 + 6 * np.sin(a), .8), hexc('a8202a'), .9)  # 의자와 붉은 잔
    s.lamps.append((205, 64, 90, hexc('ffd890'), .6))
    return s

@scene
def false_kings():
    s = Scene('feast74', 443); s.indoor = True
    s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('0c0a10')), (60, hexc('2a2228'))]), lit=False)
    snow_chandeliers(s, 10, seed=5)
    s.fill(s.rect(60, 64, 350, 70), hexc('ece8e4')); s.fill(s.rect(56, 70, 354, H), hexc('d8d0c8'))  # 높은 식탁
    s.fill(s.rect(56, 70, 354, H) & (s.X.astype(int) % 42 < 2), hexc('b8b0a8'))
    for k in range(7):
        x = 86 + k * 40
        s.fill(s.rect(x - 9, 30, x + 9, 64), hexc('8a7a5a')); s.fill(s.rect(x - 7, 32, x + 7, 62), hexc('a89060'))  # 높은 등받이
        crowned(s, x, 66, sc=2.6, col='4a5a5a')
        s.fill(s.disc(x, 66, 4), hexc('f4f0ec')); s.fill(s.rect(x + 6, 63, x + 7, 67), hexc('d8d8e0'))  # 빈 접시, 숟가락
        s.lamps.append((x, 32, 22, hexc('ffffff'), .35))
    s.lamps.append((205, 50, 140, hexc('ffd890'), .4))
    return s

@scene
def banquet_kitchen():
    s = Scene('feast74', 445); s.t = dict(s.t, wall='e8e4e0', wall2='c8c4c0', floor='8a8480', ceil='1a1618', trim='a8a098', amb=.7); s.indoor = True
    s.room(bx0=90, by0=10, bx1=320, by1=66, windows=0, floor_kind='tiles')
    s.fill(s.rect(90, 10, 320, 66) & ((s.X.astype(int) % 6 == 0) | (s.Y.astype(int) % 6 == 0)), hexc('c8c4c0'), .6)  # 흰 타일
    for row, y in enumerate((50, 58)):
        for x in range(100 + row * 6, 310, 18):
            s.fill(s.rect(x, y, x + 12, y + 2), hexc('3a3a40')); s.fill(s.rect(x + 1, y - 5, x + 11, y), hexc('9a9aa4')); s.fill(s.rect(x, y - 6, x + 12, y - 5), hexc('b8b8c0'))
    cx, cy = 205, 88  # 98센티 둥근 그을음 자국
    s.fill(((s.X - cx) / 30) ** 2 + ((s.Y - cy) / 7) ** 2 < 1, hexc('3a3634')); s.fill(((s.X - cx) / 26) ** 2 + ((s.Y - cy) / 5.6) ** 2 < 1, hexc('1a1616'))
    for d in (-28, 28): s.fill(s.rect(cx + d - 2, cy - 2, cx + d + 2, cy + 2), hexc('5a4a3a'))
    s.fill(s.rect(30, 70, 70, 84), hexc('5a5a60')); s.fill(s.rect(36, 62, 52, 70), hexc('7a7a84'))  # 구석 작은 화구와 편수 냄비
    s.glowfill(s.rect(40, 70, 48, 72), hexc('6aa0ff'), 1.0); steam(s, 44, 60, n=5, k=.4); s.lamps.append((44, 70, 40, hexc('ffb070'), .6))
    for y in range(22, 52, 4):  # 칼끝 글씨
        for x in range(10, 80, 3):
            if (x * 7 + y * 3) % 5 < 3: s.fill(s.rect(x, y, x + 1, y + 1), hexc('5a5450'), .6)
    s.fill(s.rect(330, 26, 402, 28), hexc('9a9aa4'))  # 숟가락 걸이 (49 + 빈자리)
    for k in range(18): s.fill(s.rect(332 + k * 4, 28, 333 + k * 4, 38), hexc('e8e8f0')); s.fill(s.disc(332.5 + k * 4, 39, 1.2), hexc('e8e8f0'))
    s.glowfill(s.rect(403, 30, 405, 32), hexc('ffd860'), .6)
    s.pendant(150, 6, r=50, k=.7); s.pendant(260, 6, r=50, k=.7)
    return s

@scene
def under_table():
    s = Scene('feast74', 447); s.t = dict(s.t, amb=.4); s.indoor = True
    s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('1a1418')), (H, hexc('2a2224'))]), lit=False)
    s.fill(s.rect(0, 0, W, 10), hexc('d8d0c8')); s.fill(s.rect(0, 8, W, 10), hexc('a8a098'))  # 식탁 상판 밑면
    for x0 in (0, 380):  # 바닥까지 드리운 식탁보
        s.fill(s.rect(x0, 0, x0 + 30, H), hexc('ece8e4')); s.fill(s.rect(x0, 0, x0 + 30, H) & (s.X.astype(int) % 7 == 0), hexc('c8c0b8'))
    s.glowfill(s.rect(28, 0, 32, H), hexc('fff4d8'), .7); s.lamps.append((30, 50, 60, hexc('ffe8b0'), .5))
    s.fill(s.rect(30, 88, 380, H), hexc('5a4c48'))
    for x in (70, 120, 290, 340): s.fill(s.rect(x, 10, x + 3, 88), hexc('6a5a4e'), .5)  # 식탁 다리
    cx = 205  # 흰 조리복의 잔영
    body = s.poly([(cx - 10, 94), (cx - 8, 72), (cx, 68), (cx + 8, 72), (cx + 10, 94)]) | s.disc(cx, 62, 5)
    s.fill(body, hexc('f4f0e8'), .55, lit=False); s.fill(s.disc(cx, 59, 5) & (s.Y < 60), hexc('8a5a3a'), .6, lit=False)
    s.glowfill(body, hexc('fff8e8'), .5); s.lamps.append((cx, 75, 70, hexc('fff0d0'), .7))
    s.fill(s.disc(cx - 6, 86, 2.4) | s.disc(cx + 6, 86, 2.4), hexc('f8e0d0'), .5, lit=False)
    return s

@scene
def ending_dawn():
    s = Scene('dec', 449); s.t = dict(s.t, sky=[(0, '5a6a94'), (36, 'a8a4bc'), (64, 'f0c8b0'), (90, 'ffe4c8')], glow=(80, 60, 'ffd8a0', .5), ground='e8e8f0')
    s.sky(horizon=60, cloud_y=(16, 30))
    s.skyline(60, 30, 449, .5, 'b1', .1, wins=10, roofs=True)
    white_tower(s, 360, w=8, top=-4, base=60, glow=.4)
    s.ground(80, 'ground')
    s.fill(s.rect(240, 40, 330, 82), hexc('5a4a40')); s.fill(s.rect(244, 44, 326, 70), hexc('3a2e28'))  # 「한 숟가락」
    s.glowfill(s.rect(256, 52, 314, 68), hexc('ffd890'), .7); s.lamps.append((285, 60, 60, hexc('ffc878'), .8))
    s.fill(s.rect(252, 32, 318, 40), hexc('2a2220')); s.glowfill(s.rect(256, 34, 314, 38), hexc('ffb860'), 1.0)  # 간판 불
    s.fill(s.rect(278, 66, 292, 82), hexc('6a5040')); s.glowfill(s.rect(279, 67, 291, 81), hexc('ffe0a0'), .6)  # 열린 문
    steam(s, 300, 30, n=6, k=.4)
    s.people([(x, 92 - (x % 5) * .3, 1.35 + (x % 3) * .06) for x in range(20, 270, 11)], col='24202a')
    s.snow(140, .5)
    return s


# ===== 20차 새 데모 「탑을 등반하는 헌터」 Part 1 =====
#  서울 4월 낮 april / 강변 밤 aprilnight · 서해 안개 seafog / 거울 세계 mirror / 귀항 seadusk
#  콩고 경계선 congo / 침식 게이트 redrift · 브르타뉴 brittany / 아일랜드 폐허 ruin / 등대 밤 lighthouse
def vortex(s, cx, cy, rx, ry, col='6ab8e0', edge='e8f8ff', seed=1):
    d = ((s.X - cx) / rx) ** 2 + ((s.Y - cy) / ry) ** 2
    a = np.arctan2((s.Y - cy) / ry, (s.X - cx) / rx)
    sw = (np.sin(a * 3 + np.sqrt(np.maximum(d, 0)) * 9) > .2)
    s.fill((d < 1), hexc(col), .55, lit=False); s.fill((d < 1) & sw, hexc(edge), .35, lit=False)
    s.glowfill((d < .12), hexc('e8f8ff'), .5); s.lamps.append((cx, cy, rx * 2.5, hexc(col), .45))

def floating(s, x, y, kind, seed=0, col='5a5a5a', tilt=0):
    if kind == 'spire':
        s.fill(s.poly([(x - 6, y + 14), (x, y - 14), (x + 6, y + 14)]), hexc(col)); s.fill(s.rect(x - 8, y + 14, x + 8, y + 20), hexc(col))
        s.fill(s.rect(x - 1, y + 4, x + 1, y + 9), hexc('e8c060'), .9)
    elif kind == 'bus':
        s.fill(s.poly([(x - 14, y - 6 + tilt), (x + 14, y - 6 - tilt), (x + 14, y + 6 - tilt), (x - 14, y + 6 + tilt)]), hexc('a83a32'))
        for k in range(5): s.fill(s.rect(x - 12 + k * 5, y - 4, x - 9 + k * 5, y - 1), hexc('2a2e34'))
    else:  # 다리 상판·건물 조각
        s.fill(s.poly([(x - 18, y), (x + 18, y - tilt), (x + 16, y + 6 - tilt), (x - 16, y + 7)]), hexc(col))
    r = np.random.default_rng(seed)
    for _ in range(4):  # 덩굴
        dx = r.integers(-14, 14); s.fill(s.line([(x + dx, y + 6), (x + dx + r.integers(-4, 4), y + 18 + r.integers(0, 8))]), hexc('3a8a5a'), .85)
        s.glowfill(s.disc(x + dx, y + 12, 1), hexc('8affb0'), .6)

def railing(s, y, col='8a909a', x0=0, x1=W, gap=10):
    s.fill(s.rect(x0, y, x1, y + 2), hexc(col))
    for x in range(x0, x1, gap): s.fill(s.rect(x, y, x + 1, y + 12), hexc(col))
    s.fill(s.rect(x0, y + 7, x1, y + 8), hexc(col), .8)

@scene
def seoul_april():
    s = Scene('april', 2001); s.sky(horizon=62); s.skyline(62, 26, 2001, .5, 'b2', .1, wins=30)
    white_tower(s, 300, 12, -4, 62, .35)
    s.skyline(70, 40, 2002, .2, 'b1', .05, wins=60)
    s.ground(70); s.fill(s.rect(0, 78, W, H), hexc('8a8a90')); s.fill(s.rect(0, 77, W, 78), hexc('d8d8dc'))
    for x in range(10, W, 40): s.fill(s.rect(x, 89, x + 18, 90), hexc('f0f0f0'), .8)
    for i, x in enumerate((30, 120, 214, 330, 392)): bare_tree(s, x, 78, 26, 2010 + i)
    s.people([(x, 76 - (x % 4) * .2, 1.2 + (x % 3) * .05) for x in (50, 64, 150, 176, 250, 270, 360)], col='3a3a4a')
    return s

@scene
def parking_b3():
    s = Scene('april', 2011); s.t = dict(s.t, wall='6a6e74', wall2='565a60', floor='44484e', ceil='34383e', trim='e8c040', amb=.6)
    s.room(bx0=100, by0=20, bx1=310, by1=70, windows=0, floor_kind='tiles')
    tear(s, 205, 44, 40, 20, inside='0a0e1a', edge='c8d0ff', seed=21)
    for x in (60, 140, 270, 350):  # 기둥
        s.fill(s.rect(x - 7, 14, x + 7, 94), hexc('8a8e94')); s.fill(s.rect(x - 7, 60, x + 7, 66), hexc('e8c040')); s.fill(s.rect(x - 7, 63, x + 7, 64), hexc('1a1a1a'))
    for x0, x1 in ((80, 120), (180, 230), (290, 330)): s.glowfill(s.rect(x0, 8, x1, 10), hexc('e8f4ff'), 1.0); s.lamps.append(((x0 + x1) / 2, 12, 60, hexc('e8f4ff'), .5))
    for k in range(-5, 6): s.fill(s.line([(VX + k * 26, 70), (VX + k * 80, H)]) & (s.Y > 70), hexc('e8e0a0'), .5)
    for x in (24, 380):  # 물류 트럭
        s.fill(s.rect(x - 20, 66, x + 20, 90), hexc('d8d8dc')); s.fill(s.rect(x - 20, 66, x + 20, 70), hexc('3a6aa8')); s.fill(s.disc(x - 12, 91, 3) | s.disc(x + 12, 91, 3), hexc('1a1a22'))
    s.fill(s.rect(170, 74, 240, 78), hexc('2a2e34'))  # 쓰러진 진열 카트
    s.glowfill(s.rect(26, 24, 40, 30), hexc('3aff7a'), .9)  # 비상구 표시
    return s

@scene
def emergency_stairs():
    s = Scene('april', 2021); s.t = dict(s.t, wall='9a9a92', wall2='7a7a74', floor='6a6a66', ceil='5a5a56', trim='3a8a4a', amb=.62)
    s.fill(s.rect(0, 0, W, H), hexc('5a5a56'))
    for i in range(12):  # 올라가는 계단
        x0 = 40 + i * 22; y0 = 92 - i * 7
        s.fill(s.rect(x0, y0, x0 + 24, H), hexc('8a8a84')); s.fill(s.rect(x0, y0, x0 + 24, y0 + 2), hexc('c8c8c0'))
        s.fill(s.rect(x0, y0, x0 + 24, y0 + 1), hexc('e8c040'), .6)
    s.fill(s.line([(40, 70), (304, -14)], 2), hexc('3a8a4a'))  # 난간
    for i in range(0, 12, 2): x = 50 + i * 22; s.fill(s.rect(x, 74 - i * 7, x + 1, 90 - i * 7), hexc('3a8a4a'))
    s.fill(s.rect(330, 30, 390, 96), hexc('4a6a5a')); s.fill(s.rect(334, 34, 386, 96), hexc('5a7a6a')); s.fill(s.rect(376, 62, 382, 66), hexc('c8c8c0'))  # 방화문
    s.fill(s.rect(338, 18, 382, 28), hexc('1a2a1a')); s.glowfill(s.rect(340, 20, 380, 26), hexc('3aff7a'), 1.1); s.lamps.append((360, 23, 60, hexc('3aff7a'), .6))
    s.fill(s.rect(8, 20, 30, 50), hexc('c83a32')); s.fill(s.rect(12, 26, 26, 44), hexc('e8e8e0'))  # 소화전
    s.glowfill(s.rect(150, 4, 200, 6), hexc('f4f8ff'), .9); s.lamps.append((175, 8, 80, hexc('f4f8ff'), .6))
    s.fill(s.rect(20, 88, 36, 94), hexc('3a3a3a'))
    return s

@scene
def hangang_rail():
    s = Scene('aprilnight', 2031); s.sky(horizon=56, cloud_y=(10, 24)); s.skyline(56, 30, 2031, .4, 'b2', .1, wins=80)
    white_tower(s, 250, 14, -4, 56, .55)
    s.fill(s.rect(0, 56, W, 80), s.vgrad([(56, hexc('1e2a50')), (80, hexc('0e1430'))]), lit=False)
    for x in range(0, W, 3):  # 강물에 비친 불빛
        if s.rng.random() < .35: s.glowfill(s.rect(x, 58 + s.rng.integers(0, 18), x + 2, 59 + s.rng.integers(0, 18)), hexc('ffd890'), .4)
    s.glowfill(s.rect(246, 58, 254, 78) & (s.Y % 2 == 0), hexc('e8ecff'), .5)
    s.fill(s.rect(0, 80, W, H), hexc('2a2c3c'))
    railing(s, 74, '6a7088')
    for x in (60, 180, 330): s.lamp(x, 64, 34, .9)
    bare_tree(s, 380, 90, 36, 2033); bare_tree(s, 24, 90, 30, 2034)
    return s

@scene
def ship_deck():
    s = Scene('seafog', 2041); s.sky(horizon=52, cloud_y=(12, 30)); s.sea(52)
    vortex(s, 130, 46, 26, 9, col='3a8ac8', edge='a8e0ff', seed=1); vortex(s, 290, 46, 26, 9, col='3a8ac8', edge='a8e0ff', seed=2)
    for x in (70, 350):  # 멀리 함정 실루엣
        s.fill(s.poly([(x - 30, 52), (x + 30, 52), (x + 24, 58), (x - 24, 58)]), hexc('5a646c')); s.fill(s.rect(x - 8, 40, x + 6, 52), hexc('5a646c')); s.fill(s.rect(x - 2, 32, x, 40), hexc('5a646c'))
    s.fill(s.rect(0, 40, W, 56), hexc('c8d0d4'), .35, lit=False)  # 안개 띠
    s.fill(s.poly([(0, 74), (W, 70), (W, H), (0, H)]), hexc('6a747a')); s.fill(s.poly([(0, 74), (W, 70), (W, 72), (0, 76)]), hexc('c83a3a'))
    railing(s, 62, '9aa2a8', 0, W, 14)
    s.fill(s.rect(0, 20, 60, 74), hexc('d8dcdc')); s.fill(s.rect(6, 28, 54, 36), hexc('2a3a48')); s.fill(s.rect(20, 8, 30, 20), hexc('a8aeb4'))  # 함교
    s.fill(s.rect(340, 64, 372, 76), hexc('e88a30')); s.fill(s.rect(344, 60, 368, 64), hexc('e88a30'))  # 구명보트
    s.people([(150, 84, 1.5), (166, 85, 1.45), (240, 84, 1.5)], col='2a3038')
    return s

@scene
def mirror_sea():
    s = Scene('mirror', 2051); s.sky(horizon=50, cloud_y=(10, 26))
    up = s.rgb[0:50].copy(); s.rgb[50:100] = up[::-1][:50] * .9 + hexc('a4bcd0') * .1
    r = np.random.default_rng(2051)
    for x, h, w in ((60, 18, 34), (150, 26, 20), (250, 14, 40), (340, 22, 26)):  # 침몰 선단 (위아래 대칭)
        hull = s.poly([(x - w, 50), (x + w, 50), (x + w - 6, 50 - h * .4), (x - w + 6, 50 - h * .4)])
        s.fill(hull, hexc('5a6a7a')); s.fill(s.rect(x - 1, 50 - h, x + 1, 50), hexc('5a6a7a'))
        s.fill(s.poly([(x - w, 50), (x + w, 50), (x + w - 6, 50 + h * .4), (x - w + 6, 50 + h * .4)]), hexc('6a7a8a'), .7)
        s.fill(s.rect(x - 1, 50, x + 1, 50 + h), hexc('6a7a8a'), .7)
    s.fill(s.rect(0, 49, W, 51), hexc('f4faff'), .7, lit=False)
    for y in (36, 62, 80):  # 안개 띠
        s.fill(s.rect(0, y, W, y + 6) & (s.noise(6, 1, 2, seed=y) > .4), hexc('e8f0f8'), .45, lit=False)
    for x in range(0, W, 7): s.fill(s.rect(x, 50 + r.integers(2, 48), x + 3, 50 + r.integers(2, 48) + 1), hexc('ffffff'), .3, lit=False)
    return s

@scene
def mirror_city():
    s = Scene('mirror', 2061); s.sky(horizon=54, cloud_y=(8, 22))
    s.skyline(54, 26, 2061, .5, 'b2', .3, wins=40)
    top = s.rgb[0:54].copy(); s.rgb[54:102] = top[::-1][:48] * .85 + hexc('9ab4c8') * .15
    tw = s.poly([(194, 54), (198, 6), (212, 6), (216, 54)]); s.fill(tw, hexc('c8dcec')); s.fill(tw & (s.X > 208), hexc('9ab4cc'))
    s.glowfill(s.disc(205, 4, 6), hexc('8ae0ff'), 1.3); s.lamps.append((205, 4, 60, hexc('8ae0ff'), .9))
    s.fill(s.poly([(194, 54), (198, 100), (212, 100), (216, 54)]), hexc('b4c8d8'), .6)
    for x in (110, 300):  # 거꾸로 흐르는 분수
        s.fill(s.rect(x - 14, 70, x + 14, 76), hexc('d8e4ec'))
        for k in range(-2, 3): s.fill(s.line([(x + k * 4, 70), (x + k * 6, 40 - abs(k) * 4)]), hexc('e8f8ff'), .7, lit=False)
    s.fill(s.rect(0, 53, W, 55), hexc('ffffff'), .6, lit=False)
    return s

@scene
def congo_border():
    s = Scene('congo', 2071); s.sky(horizon=60, cloud_y=(10, 26))
    s.fill(s.rect(0, 48, W, 62), s.vgrad([(48, hexc('e0a080')), (62, hexc('b84a3a'))]), .6, lit=False)  # 남쪽 붉은 안개
    s.ground(60); s.fill(s.rect(0, 60, W, H), s.vgrad([(60, hexc('c89a68')), (H, hexc('a87a4a'))]))
    for x in range(0, W, 12):  # 모래주머니 방벽
        y = 64 + (x // 12) % 2
        s.fill(s.rect(x, y, x + 11, y + 6), hexc('b89a6a')); s.fill(s.rect(x, y, x + 11, y + 1), hexc('d8c098'))
    s.fill(s.rect(0, 58, W, 59) & (s.X.astype(int) % 5 < 3), hexc('5a5a5a'), .9)  # 철조망
    s.fill(s.rect(0, 63, W, 64), hexc('f0d070'), .35, lit=False)  # 인장 방벽 빛
    s.fill(s.rect(36, 20, 40, 64) | s.rect(56, 20, 60, 64), hexc('6a5a4a')); s.fill(s.rect(30, 14, 66, 24), hexc('7a6a54'))  # 망루
    s.fill(s.rect(60, 4, 61, 14), hexc('6a5a4a')); s.fill(s.rect(61, 4, 72, 9), hexc('2a7a3a'))
    for x, w in ((300, 26), (334, 20)): s.fill(s.rect(x, 74, x + w, 86), hexc('c8b088')); s.fill(s.rect(x, 79, x + w, 80), hexc('8a2a2a'))  # 보급 상자
    s.people([(140, 74, 1.4), (156, 75, 1.45), (210, 73, 1.4), (230, 75, 1.5)], col='4a3a2a')
    return s

@scene
def red_rift():
    s = Scene('redrift', 2081); s.sky(horizon=58, cloud_y=(10, 30))
    s.ground(58); s.fill(s.rect(0, 58, W, H), s.vgrad([(58, hexc('c8582e')), (H, hexc('8a2a18'))]))
    cx = 205
    glass = s.poly([(cx - 30, 6), (cx + 30, 6), (cx + 3, 40), (cx + 30, 74), (cx - 30, 74), (cx - 3, 40)])
    s.fill(glass, hexc('f8d8b0'), .25, lit=False)
    s.fill(s.poly([(cx - 10, 26), (cx + 10, 26), (cx + 2, 38), (cx - 2, 38)]), hexc('e04a22'))
    s.fill(s.poly([(cx - 26, 72), (cx + 26, 72), (cx + 12, 58), (cx - 12, 58)]), hexc('e04a22'))
    s.fill(s.rect(cx, 38, cx + 1, 60), hexc('ff8a4a'), .9)
    s.fill(s.rect(cx - 34, 2, cx + 34, 6) | s.rect(cx - 34, 74, cx + 34, 78), hexc('4a1a10'))
    s.glowfill(glass & (s.X < cx - 18), hexc('ffd0a0'), .4); s.lamps.append((cx, 40, 120, hexc('ff8a40'), .9))
    for _ in range(140):  # 위로 떨어지는 모래알
        x, y = s.rng.integers(0, W), s.rng.integers(0, H); s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('ffb070'), .5)
    s.people([(140, 82, 1.5), (270, 83, 1.5)], col='2a0a06')
    return s

@scene
def brittany_post():
    s = Scene('brittany', 2091); s.sky(horizon=50, cloud_y=(8, 28)); s.sea(50)
    s.fill(s.rect(290, 40, W, 50), hexc('5a6460'))  # 바다 건너 회색 땅
    for x, y, k in ((320, 26, 'spire'), (360, 32, 'slab'), (392, 22, 'bus')): floating(s, x, y, k, seed=x, col='6a6e6a', tilt=3)
    s.fill(((s.X - 350) ** 2 / 3600 + (s.Y - 34) ** 2 / 120 < 1) & (s.noise(4, 1, 2, seed=9) > .45), hexc('8affb0'), .18, lit=False)
    s.fill(s.poly([(0, 60), (180, 56), (240, 66), (240, H), (0, H)]), hexc('6a7a58')); s.fill(s.poly([(0, 66), (180, 62), (240, 72), (240, H), (0, H)]), hexc('5a5a4e'))
    s.fill(s.rect(40, 42, 130, 62), hexc('8a8a84')); s.fill(s.rect(48, 48, 80, 54), hexc('1a1e22')); s.fill(s.rect(36, 40, 134, 44), hexc('6a6a66'))  # 벙커
    s.fill(s.rect(150, 44, 152, 60), hexc('3a3a3a')); s.fill(s.rect(140, 40, 164, 44), hexc('4a4a4a'))  # 망원경
    s.fill(s.rect(100, 10, 101, 40), hexc('9a9a9a')); s.fill(s.poly([(101, 10), (124, 13), (101, 18)]), hexc('3a5aa8')); s.fill(s.poly([(101, 13), (124, 14), (101, 16)]), hexc('e8e8e8'))
    s.people([(172, 62, 1.5)], col='e8e8f0')
    return s

@scene
def ruins_floating():
    s = Scene('ruin', 2101); s.sky(horizon=62, cloud_y=(8, 22)); s.skyline(62, 30, 2101, .5, 'b1', .25, wins=0)
    for x, y, k, t in ((70, 18, 'spire', 0), (160, 30, 'bus', 4), (250, 14, 'slab', 5), (330, 26, 'slab', -4), (380, 12, 'spire', 0)):
        floating(s, x, y, k, seed=x, col='5e625a', tilt=t)
    s.ground(62); s.fill(s.rect(0, 70, W, H), hexc('5a5448')); s.fill(s.rect(0, 69, W, 70), hexc('8a8270'))
    for x in (40, 130, 280, 370): s.fill(s.rect(x, 40, x + 1, 70), hexc('4a4e48')); s.fill(s.rect(x - 4, 40, x + 5, 42), hexc('4a4e48'))  # 꺼진 가로등
    for x, c in ((90, 'a8a8a0'), (200, '3a5a8a'), (320, '8a3a3a')):  # 문 열린 채 선 차
        s.fill(s.rect(x - 16, 76, x + 16, 86), hexc(c)); s.fill(s.rect(x - 10, 70, x + 10, 76), hexc(c)); s.fill(s.rect(x - 8, 71, x + 8, 75), hexc('1a2228'))
        s.fill(s.rect(x + 16, 72, x + 18, 84), hexc(c), .8); s.fill(s.disc(x - 10, 87, 3) | s.disc(x + 10, 87, 3), hexc('1a1a1a'))
    for _ in range(18):
        x = s.rng.integers(0, W); s.fill(s.line([(x, 70), (x + s.rng.integers(-6, 6), 46 + s.rng.integers(0, 20))]), hexc('3a8a5a'), .8)
        s.glowfill(s.disc(x, 60, 1.2), hexc('8affb0'), .7)
    return s

@scene
def lighthouse_top():
    s = Scene('lighthouse', 2111); s.sky(horizon=58, cloud_y=(8, 20)); s.sea(58)
    s.fill(((s.Y - 22 - 6 * np.sin(s.X / 40)) ** 2 < 30) & (s.noise(8, 1, 2, seed=5) > .4), hexc('4aff9a'), .14, lit=False)  # 북쪽 초록빛
    for x, y, k in ((60, 26, 'spire'), (340, 30, 'slab')): floating(s, x, y, k, seed=x, col='2a3038', tilt=3)
    for x in range(0, W, 46):  # 깨진 등롱 창살
        s.fill(s.rect(x, 0, x + 3, 70), hexc('2a2a30'))
    s.fill(s.rect(0, 0, W, 4) | s.rect(0, 68, W, 72), hexc('3a3a42'))
    s.fill(s.poly([(90, 20), (120, 40), (100, 50)]), hexc('0e1a2a'), .6, lit=False)  # 깨진 유리
    lens = s.disc(205, 34, 20); s.fill(lens, hexc('c8a050')); s.fill(s.disc(205, 34, 16), hexc('fff0b0'))
    for k in range(4): s.fill(s.disc(205, 34, 16 - k * 4) ^ s.disc(205, 34, 15 - k * 4), hexc('c8a050'), .8)
    s.glowfill(s.disc(205, 34, 10), hexc('ffffff'), 1.4); s.lamps.append((205, 34, 160, hexc('ffd870'), 1.2))
    s.fill(s.poly([(205, 34), (W, 10), (W, 50)]), hexc('fff0b0'), .18, lit=False)  # 빛줄기
    s.fill(s.rect(0, 72, W, H), hexc('3a3634'))
    s.fill(s.rect(150, 78, 260, 84), hexc('f4f0e8')); s.fill(s.rect(156, 84, 160, 96) | s.rect(250, 84, 254, 96), hexc('2a2420'))  # 흰 식탁보 원탁
    for x in (170, 192, 214, 236): s.fill(s.rect(x, 75, x + 6, 78), hexc('ffffff')); s.fill(s.rect(x + 6, 76, x + 7, 77), hexc('ffffff'))  # 찻잔 넷
    steam(s, 204, 72, n=4, k=.3)
    s.people([(120, 92, 1.6)], col='1a1c24')
    return s

# ===== 20차 Part 2 · 7장: 6월 장마 서울 (낮 june · 비 오는 밤 junenight · 저녁 junedusk), 브레스트 새벽 brestdawn =====
def leafy_tree(s, x, base, h, seed=0, col='4a3a30', leaf=('3a6a3a', '4a7a44', '5a8a4e')):
    r = np.random.default_rng(seed)
    s.fill(s.rect(x - 1, base - h * .6, x + 1, base), hexc(col))
    for j in range(16):
        bx, by = x + r.normal(0, h * .28), base - h * (.55 + r.random() * .45)
        s.fill(s.disc(bx, by, 3 + r.random() * 3), hexc(leaf[j % 3]), .95)

def puddles(s, y0, y1, col='ffd890', n=8, seed=1):
    r = np.random.default_rng(seed)
    for _ in range(n):
        x = r.integers(0, W); y = r.integers(y0, y1); w = r.integers(8, 26)
        s.fill(s.rect(x, y, x + w, y + 1), hexc(col), .35, lit=False)

def jet(s, x, y, sc=1.0, col='f0f0f4', stripe='3a5aa8'):
    body = s.poly([(x - 60 * sc, y), (x + 54 * sc, y), (x + 66 * sc, y + 4 * sc), (x + 54 * sc, y + 9 * sc), (x - 56 * sc, y + 9 * sc), (x - 64 * sc, y + 5 * sc)])
    s.fill(body, hexc(col)); s.fill(s.rect(x - 58 * sc, y + 5 * sc, x + 58 * sc, y + 6 * sc), hexc(stripe))
    s.fill(s.poly([(x - 52 * sc, y), (x - 64 * sc, y - 18 * sc), (x - 56 * sc, y - 18 * sc), (x - 40 * sc, y)]), hexc(col))  # 꼬리 날개
    s.fill(s.poly([(x - 10 * sc, y + 6 * sc), (x + 14 * sc, y + 6 * sc), (x - 4 * sc, y + 14 * sc), (x - 24 * sc, y + 14 * sc)]), hexc('d8d8e0'))  # 날개
    for k in range(9): s.fill(s.rect(x - 34 * sc + k * 9 * sc, y + 2 * sc, x - 31 * sc + k * 9 * sc, y + 4 * sc), hexc('2a3448'))
    s.fill(s.rect(x - 2 * sc, y + 9 * sc, x + 1 * sc, y + 14 * sc) | s.rect(x + 46 * sc, y + 9 * sc, x + 48 * sc, y + 14 * sc), hexc('3a3a40'))
    return body

@scene
def brest_airfield():
    s = Scene('brestdawn', 2301); s.sky(horizon=58, cloud_y=(10, 26))
    s.skyline(58, 44, 2301, .6, 'b2', .05, wins=4, roofs=False)
    for x in (40, 110): s.fill(s.poly([(x - 30, 58), (x - 30, 46), (x, 38), (x + 30, 46), (x + 30, 58)]), hexc('4a5260'))  # 격납고
    s.ground(58); s.fill(s.rect(0, 62, W, H), hexc('3a3e46')); s.fill(s.rect(0, 74, W, 75) & (s.X.astype(int) % 20 < 10), hexc('e8e8e0'), .7)
    for x in range(6, W, 24): s.glowfill(s.rect(x, 66, x + 2, 67), hexc('ffd890'), .9); s.lamps.append((x + 1, 66, 14, hexc('ffd890'), .3))
    jet(s, 250, 50, 1.0)
    for k in range(8): s.fill(s.rect(170 + k * 3, 64 - k * 2, 174 + k * 3, 65 - k * 2), hexc('9aa0a8'))  # 트랩
    s.fill(s.line([(170, 64), (194, 50)]), hexc('6a7078'))
    s.glowfill(s.rect(218, 52, 224, 55), hexc('ffe8b0'), 1.0); s.lamps.append((221, 53, 40, hexc('ffe8b0'), .5))  # 조종석 불
    s.people([(162, 66, 1.4)], col='2a2e38'); s.people([(150, 67, 1.35)], col='c8ccd4')  # 경호관과 은빛 기사
    puddles(s, 64, 100, 'ffd8a0', 10, 2301)
    return s

@scene
def runway_dome():
    s = Scene('june', 2311); s.sky(horizon=56, cloud_y=(8, 24))
    s.fill(s.rect(0, 48, W, 56), hexc('5a7a8a'), .5, lit=False)  # 바다
    s.ground(56); s.fill(s.rect(0, 60, W, H), hexc('6a6c70')); s.fill(s.rect(0, 78, W, 79) & (s.X.astype(int) % 24 < 12), hexc('f0f0e8'), .8)
    s.fill(s.rect(340, 10, 352, 60), hexc('c8ccd0')); s.fill(s.poly([(330, 10), (362, 10), (366, 2), (326, 2)]), hexc('3a4a5a'))  # 관제탑
    s.fill(s.rect(330, 4, 362, 9), hexc('8ab0c8'), .8); s.glowfill(s.disc(346, 1, 1.5), hexc('ffffff'), 1.4); s.lamps.append((346, 1, 40, hexc('ffffff'), .6))
    jet(s, 170, 62, .9)
    dome = ((s.X - 170) / 110) ** 2 + ((s.Y - 82) / 60) ** 2
    s.fill((dome < 1) & (dome > .9), hexc('6ab0ff'), .55, lit=False); s.fill(dome < 1, hexc('8ac8ff'), .12, lit=False)
    s.fill((dome < 1) & (np.abs(np.sin(s.X / 7 + s.Y / 5)) < .06), hexc('c8e8ff'), .4, lit=False)
    for x in (24, 46, 292, 314, 386): s.fill(s.rect(x - 9, 74, x + 9, 82), hexc('1a1c22')); s.fill(s.rect(x - 6, 70, x + 6, 74), hexc('1a1c22')); s.fill(s.disc(x - 6, 83, 2) | s.disc(x + 6, 83, 2), hexc('0a0a0c'))
    s.people([(60 + k * 5, 90, 1.3) for k in range(6)] + [(262 + k * 5, 90, 1.3) for k in range(5)], col='2a2e3a')
    s.people([(170, 92, 1.8)], col='2a4a7a')  # 활주로 위 거한
    return s

@scene
def cargo_tunnel():
    s = Scene('june', 2321); s.t = dict(s.t, wall='8a8e90', wall2='6a6e72', floor='5a5c5e', ceil='3a3e42', trim='e8c040', amb=.62)
    s.room(bx0=130, by0=24, bx1=280, by1=70, windows=0, floor_kind='tiles')
    for y in (8, 18):  # 천장 컨베이어
        s.fill(s.rect(0, y, W, y + 3), hexc('4a4e52')); s.fill(s.rect(0, y + 3, W, y + 4), hexc('2a2c2e'))
        for x in range(4 + y, W, 34): s.fill(s.rect(x, y - 7, x + 14, y), hexc(['c8a070', 'a8b0b8', '6a8aa8'][(x // 34) % 3]))
    for x0, x1 in ((40, 90), (170, 240), (320, 370)): s.glowfill(s.rect(x0, 28, x1, 30), hexc('f0f8ff'), .9); s.lamps.append(((x0 + x1) / 2, 31, 70, hexc('f0f8ff'), .5))
    for k in range(-4, 5): s.fill(s.line([(VX + k * 18, 70), (VX + k * 60, H)]) & (s.Y > 70), hexc('e8c040'), .5)
    s.fill(s.rect(176, 36, 234, 70), hexc('7a7e82')); s.fill(s.rect(176, 36, 234, 70) & (s.Y.astype(int) % 4 == 0), hexc('5a5e62'))  # 셔터
    s.fill(s.rect(196, 40, 214, 46), hexc('1a1e22')); s.glowfill(s.rect(198, 41, 212, 45), hexc('ff8a3a'), .9)  # E-7 표시
    s.fill(s.rect(20, 74, 60, 90), hexc('d8a020')); s.fill(s.rect(28, 66, 52, 74), hexc('d8a020')); s.fill(s.disc(26, 91, 3) | s.disc(54, 91, 3), hexc('1a1a1a'))  # 지게차
    s.people([(300, 86, 1.6)], col='2a2e3a'); s.fill(s.rect(304, 74, 312, 88), hexc('3a3e4a'))  # 방패 든 막내
    return s

@scene
def harbor_alley():
    s = Scene('june', 2331); s.sky(horizon=40, cloud_y=(6, 18))
    s.fill(s.rect(0, 34, W, 42), hexc('6a8a96'), .7, lit=False)
    for x in range(30, W, 70): s.fill(s.line([(x, 20), (x + 4, 18), (x + 8, 20)]), hexc('e8e8e8'), .9, lit=False)  # 갈매기
    for i, x0 in enumerate(range(0, W, 82)):  # 닫힌 횟집들
        s.fill(s.rect(x0, 30, x0 + 80, 82), hexc(['d8d4c8', 'c8ccd0', 'e0d8c8'][i % 3]))
        s.fill(s.rect(x0 + 4, 32, x0 + 76, 42), hexc(['c83a3a', '3a6aa8', '3a8a5a'][i % 3])); s.fill(s.rect(x0 + 10, 35, x0 + 70, 39), hexc('f4f0e8'), .8)
        s.fill(s.rect(x0 + 6, 46, x0 + 50, 80), hexc('9a9ea2')); s.fill(s.rect(x0 + 6, 46, x0 + 50, 80) & (s.Y.astype(int) % 3 == 0), hexc('7a7e82'))
        tank = s.rect(x0 + 54, 56, x0 + 76, 80); s.fill(tank, hexc('2a6a8a')); s.glowfill(tank & (s.Y < 60), hexc('8ae0ff'), .5); s.lamps.append((x0 + 65, 66, 26, hexc('8ae0ff'), .35))
        s.fill(s.rect(x0 + 60, 66, x0 + 68, 68), hexc('c8c0a0'))  # 광어
    s.fill(s.rect(0, 82, W, H), hexc('6a6a6a')); puddles(s, 84, 100, 'c8d8e0', 8, 2331)
    s.fill(s.rect(200, 70, 208, 82), hexc('3a3a3a')); s.fill(s.rect(196, 66, 212, 70), hexc('4a4a4a'))  # 산소 펌프 통
    s.people([(250, 96, 1.8)], col='1a1a22')
    return s

@scene
def guild_cellar():
    s = Scene('junenight', 2341); s.t = dict(s.t, wall='5a5048', wall2='483e38', floor='3a3430', ceil='2a2420', trim='8a6a4a', amb=.55)
    s.room(bx0=110, by0=18, bx1=300, by1=74, windows=0, floor_kind='tiles')
    s.fill(s.rect(150, 26, 240, 62), hexc('e8e0c8')); s.fill(s.rect(150, 26, 240, 62) & (s.noise(6, 6, 2, seed=3) > .6), hexc('a8c0a0'), .6)  # 서울 지도
    s.fill(s.line([(160, 50), (190, 34), (226, 44)]), hexc('c83a3a'), .9)
    for x, y in ((160, 50), (190, 34), (226, 44)): s.fill(s.disc(x, y, 2), hexc('e83a3a'))
    for i in range(4):  # 소주 상자
        for j in range(3): s.fill(s.rect(14 + i * 20, 92 - j * 10, 32 + i * 20, 100 - j * 10), hexc('3a8a4a')); s.fill(s.rect(16 + i * 20, 93 - j * 10, 30 + i * 20, 95 - j * 10), hexc('a8e0b0'), .6)
    for x in (300, 350):  # 야전 침대
        s.fill(s.rect(x - 22, 84, x + 22, 88), hexc('4a6a3a')); s.fill(s.rect(x - 22, 88, x - 20, 96) | s.rect(x + 20, 88, x + 22, 96), hexc('3a3a3a'))
    s.fill(s.rect(250, 70, 266, 74), hexc('5a5a5a')); s.glowfill(s.rect(254, 68, 262, 70), hexc('6ab0ff'), 1.0); s.fill(s.rect(250, 62, 266, 68), hexc('8a8a8a'))  # 버너와 냄비
    steam(s, 258, 58, n=4, k=.35)
    s.fill(s.rect(205, 0, 206, 12), hexc('2a2a2a')); s.glowfill(s.disc(205, 14, 2.5), hexc('ffd890'), 1.4); s.lamps.append((205, 14, 120, hexc('ffd890'), 1.0))  # 전구
    for k in range(6): s.fill(s.rect(380 - k * 6, 20 + k * 9, 410, 22 + k * 9), hexc('6a5a4a'))  # 계단
    return s

@scene
def lab_freezer():
    s = Scene('junenight', 2351); s.t = dict(s.t, wall='c8d0d4', wall2='a8b0b6', floor='7a8288', ceil='5a6268', trim='3a8ac8', amb=.5)
    s.room(bx0=150, by0=26, bx1=262, by1=66, windows=0, floor_kind='tiles')
    yrs = ['2007', '2008', '2015', '2022', '2025']
    for i in range(5):  # 양쪽 벽 냉동고 문
        for side in (0, 1):
            x0 = 10 + i * 26 if side == 0 else W - 36 - i * 26
            sh = 1 - i * .12
            m = s.rect(x0, 24 + i * 5, x0 + 22 * sh, 90 - i * 5); s.fill(m, hexc('dce2e6')); s.fill(s.rect(x0 + 2, 26 + i * 5, x0 + 20 * sh, 30 + i * 5), hexc('4a5a6a'))
            s.fill(s.rect(x0 + 16 * sh, 50, x0 + 18 * sh, 62), hexc('8a9298'))
            if side == 0 and i == 4: s.glowfill(s.rect(x0 + 3, 27 + i * 5, x0 + 18 * sh, 29 + i * 5), hexc('8ae0ff'), .6)
    for x0, on in ((60, False), (150, True), (240, False), (330, True)):
        s.fill(s.rect(x0, 4, x0 + 30, 7), hexc('8a9298'))
        if on: s.glowfill(s.rect(x0, 5, x0 + 30, 7), hexc('e8f4ff'), .8); s.lamps.append((x0 + 15, 8, 60, hexc('e8f4ff'), .45))
    s.glowfill(s.rect(200, 31, 212, 35), hexc('3aff7a'), .7); s.lamps.append((206, 33, 22, hexc('3aff7a'), .2))  # 비상구
    s.fill((s.Y > 80) & (s.noise(10, 2, 2, seed=7) > .5), hexc('e8f4ff'), .25, lit=False)  # 바닥 냉기
    return s

@scene
def van_night():
    s = Scene('junenight', 2361); s.sky(horizon=60, clouds=True, cloud_y=(6, 20))
    s.fill(s.poly([(0, 60), (80, 30), (160, 46), (260, 24), (360, 40), (W, 34), (W, 70), (0, 70)]), hexc('141c24'))  # 관악산
    s.ground(66, 'ground'); s.fill(s.rect(0, 66, W, H), hexc('1e2228'))
    s.fill(s.disc(80, 72, 16) & (s.Y < 72), hexc('3a3e44')); s.fill(s.disc(80, 72, 12) & (s.Y < 72), hexc('080a0e'))  # 배수로 출구
    s.fill(s.rect(60, 72, 100, 76), hexc('2a3a4a'), .8)
    v = s.rect(200, 52, 300, 84); s.fill(v, hexc('8a8a80')); s.fill(s.poly([(290, 52), (310, 62), (310, 84), (300, 84)]), hexc('7a7a70'))  # 낡은 승합차
    s.fill(s.rect(206, 56, 290, 66), hexc('1a1e24')); s.glowfill(s.rect(210, 57, 286, 65), hexc('ffd890'), .35); s.lamps.append((248, 60, 60, hexc('ffd890'), .6))
    s.fill(s.disc(220, 86, 5) | s.disc(286, 86, 5), hexc('101012'))
    s.people([(230, 64, 1.0), (256, 64, 1.0)], col='2a2420')
    puddles(s, 80, 100, 'ffd890', 8, 2361)
    return s

@scene
def mapo_rain():
    s = Scene('junenight', 2371); s.sky(horizon=30, cloud_y=(4, 14))
    for i, x0 in enumerate((0, 140, 280)):  # 빌라
        s.fill(s.rect(x0, 10, x0 + 130, 84), hexc(['4a4a5a', '3e4250', '484656'][i]))
        for fy in (18, 38, 58):
            for fx in range(x0 + 10, x0 + 120, 28):
                lit = (fx * 7 + fy) % 5 < 2 and not (i == 1 and fy == 18 and fx == x0 + 66)
                s.fill(s.rect(fx, fy, fx + 14, fy + 10), hexc('1a1e2a'))
                if lit: s.glowfill(s.rect(fx + 1, fy + 1, fx + 13, fy + 9), hexc('ffd890'), .6)
    s.fill(s.rect(206, 17, 222, 29), hexc('0a0c14')); s.rim(s.rect(206, 17, 222, 29), 0, 0, hexc('8a90a8'), .5)  # 불 꺼진 3층 창
    s.fill(s.rect(0, 84, W, H), hexc('1c2030')); puddles(s, 86, 100, 'ffd890', 12, 2371)
    s.fill(s.rect(40, 76, 100, 90), hexc('e8e8f0')); s.fill(s.rect(52, 70, 90, 76), hexc('e8e8f0')); s.fill(s.rect(56, 71, 86, 75), hexc('1a2030'))  # 경찰차
    s.fill(s.rect(60, 68, 82, 70), hexc('3a3a4a')); s.fill(s.rect(40, 82, 100, 83), hexc('3a5aa8')); s.fill(s.disc(50, 91, 3) | s.disc(90, 91, 3), hexc('0a0a0c'))
    s.fill(s.rect(310, 70, 380, 90), hexc('5a5e6a')); s.fill(s.rect(316, 72, 340, 80), hexc('1a1e28')); s.fill(s.disc(320, 91, 3) | s.disc(370, 91, 3), hexc('0a0a0c'))  # 방송사 승합차
    s.glowfill(s.disc(330, 77, 1), hexc('ff6a3a'), 1.4)
    for x in (130, 270): s.lamp(x, 58, 40, .9)
    return s

@scene
def mapo_kitchen():
    s = Scene('junenight', 2381); s.t = dict(s.t, wall='4a4c5a', wall2='3a3c4a', floor='3e3a3c', ceil='22242e', trim='6a74a8', amb=.42)
    s.room(bx0=120, by0=16, bx1=290, by1=70, windows=1, win_y=(22, 48), win_kind='rect')
    s.fill(s.rect(130, 56, 280, 70), hexc('5a5a62')); s.fill(s.rect(130, 54, 280, 57), hexc('8a8a92'))  # 싱크대
    s.fill(s.rect(150, 50, 176, 54), hexc('2a2a2e')); s.glowfill(s.rect(156, 49, 170, 51), hexc('5a9aff'), 1.4); s.lamps.append((163, 50, 120, hexc('6aa0ff'), 1.0))  # 가스 불꽃
    s.fill(s.rect(152, 40, 174, 49), hexc('9a9ea6')); steam(s, 163, 36, n=5, k=.4)
    for x in (232, 244, 256): s.fill(s.rect(x, 24, x + 2, 42), hexc('8a8a92'))  # 걸린 냄비·칼
    s.fill(s.poly([(262, 24), (266, 24), (266, 40), (262, 44)]), hexc('c8ccd8'))
    s.fill(s.rect(150, 78, 260, 84), hexc('7a5a40')); s.fill(s.rect(156, 84, 160, 98) | s.rect(250, 84, 254, 98), hexc('5a4030'))  # 작은 식탁
    for x in (184, 224): s.fill(s.disc(x, 77, 6) & (s.Y > 75), hexc('e8e4dc')); steam(s, x, 70, n=3, k=.3)
    for x in (120, 290): s.fill(s.rect(x - 10, 74, x + 10, 78), hexc('6a4a34')); s.fill(s.rect(x - 10, 60, x - 8, 74) if x < 200 else s.rect(x + 8, 60, x + 10, 74), hexc('6a4a34'))  # 의자 둘
    return s

@scene
def loading_dock():
    s = Scene('junenight', 2391); s.t = dict(s.t, wall='5a5a58', wall2='484846', floor='3a3a3a', ceil='2a2a2a', trim='e8c040', amb=.5)
    s.room(bx0=100, by0=20, bx1=310, by1=74, windows=0, floor_kind='tiles')
    sh = s.rect(140, 26, 270, 74); s.fill(sh, hexc('6a6e72')); s.fill(sh & (s.Y.astype(int) % 4 == 0), hexc('4a4e52'))
    s.fill(s.rect(140, 62, 270, 74), hexc('0c1018')); s.fill(s.rect(140, 70, 270, 74), hexc('ffd890'), .15, lit=False)  # 반쯤 올린 셔터 밑 바깥
    s.fill(s.rect(20, 30, 70, 84), hexc('7a7a74')); s.fill(s.rect(24, 34, 66, 84), hexc('9a9a92')); s.fill(s.rect(44, 34, 46, 84), hexc('6a6a64'))  # 화물 엘리베이터
    s.fill(s.rect(330, 80, 380, 90), hexc('8a6a40')); s.fill(s.rect(334, 70, 376, 80), hexc('a8a090'))  # 팔레트
    s.glowfill(s.rect(196, 8, 214, 10), hexc('ffb860'), 1.0); s.lamps.append((205, 11, 110, hexc('ffb860'), .8))
    s.people([(205, 90, 1.7)], col='3a3e4a')
    return s

@scene
def server_room():
    s = Scene('junenight', 2401); s.t = dict(s.t, wall='3a4048', wall2='2c3238', floor='2a2e34', ceil='1a1e24', trim='3a8ac8', amb=.4)
    s.room(bx0=150, by0=22, bx1=262, by1=68, windows=0, floor_kind='tiles')
    for i in range(5):
        for side in (0, 1):
            x0 = 8 + i * 28 if side == 0 else W - 34 - i * 28
            m = s.rect(x0, 16 + i * 5, x0 + 24 - i * 2, 92 - i * 5); s.fill(m, hexc('1e2228')); s.fill(m & (s.Y.astype(int) % 5 == 0), hexc('2a3038'))
            if side == 1 and i == 2:  # 하나만 숨을 쉰다
                for y in range(28, 82, 5): s.glowfill(s.rect(x0 + 3, y, x0 + 5, y + 1), hexc(['3aff7a', 'ffb040'][(y // 5) % 2]), 1.1)
                s.lamps.append((x0 + 10, 55, 60, hexc('3aff7a'), .5))
    s.fill(s.rect(176, 76, 236, 82), hexc('3a3a44')); s.fill(s.rect(180, 82, 184, 92) | s.rect(228, 82, 232, 92), hexc('2a2a32'))  # 붙인 의자 둘
    s.glowfill(s.rect(198, 70, 214, 76), hexc('a8d0ff'), .9); s.lamps.append((206, 73, 70, hexc('a8d0ff'), .7))  # 태블릿 불빛
    s.fill((s.noise(20, 20, 2, seed=5) > .78), hexc('8a8a8a'), .08, lit=False)  # 먼지
    return s

@scene
def overpass_rain():
    s = Scene('junenight', 2411); s.sky(horizon=50, cloud_y=(6, 18)); s.skyline(50, 26, 2411, .55, 'b2', .1, wins=60)
    white_tower(s, 330, 12, -4, 50, .3)
    s.fill(s.poly([(0, 58), (W, 52), (W, 76), (0, 82)]), hexc('2a2e3a'))  # 고가 상판
    s.fill(s.poly([(0, 66), (W, 62), (W, 63), (0, 67)]) & (s.X.astype(int) % 18 < 9), hexc('e8e0a0'), .6)
    s.fill(s.poly([(0, 82), (W, 76), (W, 80), (0, 86)]), hexc('4a4e5a'))  # 난간
    for x in (30, 220, 370): s.fill(s.rect(x, 86, x + 10, H), hexc('3a3e4a'))  # 교각
    for x in (60, 160, 260): s.lamp(x, 40, 40, .9)
    s.fill(s.rect(0, 92, W, H), hexc('141824'))
    for x in (110, 300): s.glowfill(s.rect(x, 94, x + 6, 96), hexc(['ff3a3a', '3a6aff'][x % 2]), 1.0); s.lamps.append((x + 3, 95, 30, hexc('ff5a5a'), .4))  # 아래 통제선 경광등
    s.glowfill(s.disc(200, 62, 3), hexc('ffffff'), 1.6); s.lamps.append((200, 62, 120, hexc('f0f4ff'), 1.1))  # 흰 제복의 빛
    s.people([(200, 70, 1.5)], col='e8ecf4'); s.people([(120, 76, 1.5), (134, 76, 1.45)], col='0c0e14')
    for k in range(5): s.fill(s.line([(200, 58), (200 - 40 + k * 20, 40)]), hexc('f4f8ff'), .5, lit=False)  # 빛 화살
    return s

@scene
def plaza_stage():
    s = Scene('june', 2421); s.sky(horizon=60, cloud_y=(6, 20)); s.skyline(60, 40, 2421, .5, 'b2', .1, wins=10)
    white_tower(s, 205, 16, -4, 60, .4)
    scr = s.rect(150, 18, 260, 52); s.fill(s.rect(146, 14, 264, 56), hexc('2a2e38')); s.fill(scr, hexc('1a2a4a')); s.glowfill(scr & (s.noise(8, 4, 2, seed=2) > .55), hexc('8ab0ff'), .5)
    s.fill(s.rect(120, 56, 290, 66), hexc('4a4e5a')); s.fill(s.rect(120, 56, 290, 58), hexc('e8e8f0'))  # 무대
    for x, c in ((110, '2a4a8a'), (300, 'f0f0f4')):  # 길드 깃발
        s.fill(s.rect(x, 20, x + 1, 66), hexc('8a8a8a')); s.fill(s.rect(x + 1, 20, x + 14, 44), hexc(c))
    s.people([(160 + k * 8, 56, 1.1) for k in range(3)] + [(232 + k * 8, 56, 1.1) for k in range(3)], col='2a4a7a')
    s.people([(205, 56, 1.15)], col='8a8a8a')
    s.ground(66); s.fill(s.rect(0, 66, W, H), hexc('9a9890'))
    r = np.random.default_rng(2421)
    s.people([(int(x), 92 + r.integers(-3, 4), 1.4 + r.random() * .2) for x in r.integers(0, W, 46)], col='3a3a46')
    s.fill(s.rect(370, 66, 404, 84), hexc('e8e8f0')); s.fill(s.rect(376, 58, 396, 66), hexc('c8ccd8')); s.fill(s.disc(386, 56, 3), hexc('d8d8e0'))  # 송출 차량
    return s

@scene
def seoul_june():
    s = Scene('june', 2431); s.sky(horizon=62); s.skyline(62, 26, 2431, .5, 'b2', .1, wins=20)
    white_tower(s, 300, 12, -4, 62, .3)
    s.skyline(70, 40, 2432, .2, 'b1', .05, wins=40)
    s.ground(70); s.fill(s.rect(0, 78, W, H), hexc('6a6c72')); s.fill(s.rect(0, 77, W, 78), hexc('c8c8cc'))
    for x in range(10, W, 40): s.fill(s.rect(x, 89, x + 18, 90), hexc('e8e8e8'), .8)
    puddles(s, 80, 100, 'd8e0e8', 10, 2431)
    for i, x in enumerate((30, 120, 214, 330, 392)): leafy_tree(s, x, 78, 28, 2440 + i)
    s.people([(x, 76, 1.2) for x in (50, 64, 150, 176, 250, 270, 360)], col='3a3a4a')
    for x, c in ((64, '3a5aa8'), (176, 'c83a3a'), (270, '2a2a2a')): s.fill(s.disc(x, 64, 4) & (s.Y < 64), hexc(c))  # 우산
    return s

@scene
def june_dusk():
    s = Scene('junedusk', 2441); s.sky(); s.skyline(74, 44, 2441, .45, 'b1', .1, wins=40, roofs=True)
    s.fill(s.rect(0, 80, W, H), hexc('6a6a72')); s.fill(s.rect(0, 78, W, 81), hexc('a8a0a0'))
    for x in range(0, W, 12): s.fill(s.rect(x, 68, x + 1, 80), hexc('3a3a4a'))
    s.fill(s.rect(0, 68, W, 69), hexc('3a3a4a'))
    for i, x in enumerate((40, 60, 80, 330, 352)): s.fill(s.rect(x - 6, 86, x + 6, 96), hexc('8a4a3a')); s.fill(s.disc(x, 82, 6), hexc(['3a6a3a', '4a7a44'][i % 2]))  # 무성한 화분
    s.fill(s.rect(176, 84, 236, 88), hexc('5a4a40')); s.fill(s.rect(178, 88, 180, 96) | s.rect(232, 88, 234, 96), hexc('3a3030'))  # 평상
    s.fill(s.rect(200, 70, 202, 84), hexc('3a3a3a')); s.fill(s.poly([(186, 70), (216, 70), (201, 62)]), hexc('3a5aa8'))  # 접힌 우산
    puddles(s, 82, 100, 'ffc090', 8, 2441)
    s.lamp(380, 62, 36, .8)
    return s

@scene
def hangang_june():
    s = Scene('junenight', 2451); s.sky(horizon=56, cloud_y=(8, 20)); s.skyline(56, 30, 2451, .45, 'b2', .1, wins=70)
    white_tower(s, 250, 14, -4, 56, .45)
    s.fill(s.rect(0, 56, W, 80), s.vgrad([(56, hexc('1a2236')), (80, hexc('0c1020'))]), lit=False)
    for x in range(0, W, 3):
        if s.rng.random() < .3: s.glowfill(s.rect(x, 58 + s.rng.integers(0, 18), x + 2, 59 + s.rng.integers(0, 18)), hexc('ffd890'), .35)
    s.fill(s.rect(0, 80, W, H), hexc('22263a'))
    railing(s, 74, '5a6078')
    for x in (60, 180, 330): s.lamp(x, 64, 34, .9)
    leafy_tree(s, 380, 90, 34, 2453, leaf=('1e3a2a', '2a4a34', '24402e')); leafy_tree(s, 24, 90, 30, 2454, leaf=('1e3a2a', '2a4a34', '24402e'))
    return s

# ---------------------------------------------------------------- 22차 Part 2 · 8장 (74층 백지의 정원)
# 색 원칙: 바깥은 6월(junedawn·sky73·crack*), 74층 안은 종이 흰색과 연필 회색(paper74), 연극은 흑백(stage74), 클리어 뒤에만 색(garden74)
def paper_tree(s, x, base, h, seed=0, lean=0.0, col='ece8e0', ink='9a968e'):
    r = np.random.default_rng(seed)
    top = base - h
    trunk = s.poly([(x - 2, base), (x - 1 + lean * h * .5, top + h * .4), (x + 1 + lean * h * .5, top + h * .4), (x + 2, base)])
    s.fill(trunk, hexc('d8d4cc')); s.fill(trunk & (s.Y.astype(int) % 4 == 0), hexc(ink), .5)
    for j in range(22):
        bx = x + lean * h * .6 + r.normal(0, h * .26); by = top + r.random() * h * .55
        w = 2 + r.integers(0, 3); m = s.poly([(bx - w, by), (bx, by - w), (bx + w, by), (bx, by + w * .6)])
        s.fill(m, hexc(col)); s.fill(m & (s.X.astype(int) == int(bx)), hexc(ink), .45)
        if r.random() < .35: s.fill(s.rect(bx - w + 1, by - .5, bx + w - 1, by + .5), hexc('6a6660'), .35)

def page_sky(s, y1=60, seed=1, k=.18):
    # 하늘 = 아주 큰 종이의 뒷면: 거꾸로 비치는 글줄
    r = np.random.default_rng(seed)
    for y in range(4, y1, 5):
        x = r.integers(0, 30)
        while x < W:
            w = r.integers(3, 14)
            s.fill(s.rect(x, y, x + w, y + 1), hexc('8a867e'), k * (1 - y / (y1 * 1.4)), lit=False)
            x += w + r.integers(2, 6)

def shelf_hedge(s, x0, x1, y0, y1, seed=1, mono=False):
    r = np.random.default_rng(seed)
    s.fill(s.rect(x0, y0, x1, y1), hexc('b8b2a6' if not mono else '3a3a3a'))
    for yy in range(int(y0) + 2, int(y1) - 2, 9):
        s.fill(s.rect(x0, yy + 7, x1, yy + 8), hexc('8a847a' if not mono else '1a1a1a'))
        x = x0 + 1
        while x < x1 - 2:
            w = r.integers(2, 4); hh = r.integers(5, 7)
            c = ['e8e4dc', 'd8d2c6', 'f2eee6', 'c8c2b6'][r.integers(0, 4)] if not mono else ['8a8a8a', 'b0b0b0', '6a6a6a'][r.integers(0, 3)]
            s.fill(s.rect(x, yy + 7 - hh, x + w, yy + 7), hexc(c))
            x += w + (r.random() < .15)

def clock_face(s, cx, cy, r, minute=47, hour=23.78, col='f0ece4', ink='2a2a2a'):
    s.fill(s.disc(cx, cy, r + 1), hexc('6a6660')); s.fill(s.disc(cx, cy, r), hexc(col))
    for k in range(12):
        a = k / 12 * 2 * np.pi; s.fill(s.disc(cx + np.sin(a) * (r - 1.5), cy - np.cos(a) * (r - 1.5), .6), hexc(ink))
    am = minute / 60 * 2 * np.pi; ah = (hour % 12) / 12 * 2 * np.pi
    s.fill(s.line([(cx, cy), (cx + np.sin(am) * (r - 2), cy - np.cos(am) * (r - 2))]), hexc(ink))
    s.fill(s.line([(cx, cy), (cx + np.sin(ah) * (r * .55), cy - np.cos(ah) * (r * .55))], 2), hexc(ink))

def ceiling_page(s, y0, y1, sag=10, tears=((150, 6), (290, 8)), seed=1):
    # 처져 내려온 하늘 종이 한 장 (천장). 찢긴 틈 너머는 빛깔 없음
    m = (s.Y > y0) & (s.Y < y1 + sag * np.exp(-((s.X - 205) / 140) ** 2))
    s.fill(m, hexc('e6e2da'), lit=False); s.fill(m & (s.Y.astype(int) % 5 == 0), hexc('a8a49c'), .25, lit=False)
    edge = (s.Y > y1 + sag * np.exp(-((s.X - 205) / 140) ** 2) - 1.5) & m
    s.fill(edge, hexc('8a867e'), .8, lit=False)
    for tx, tw in tears:
        t = ((s.X - tx) / tw) ** 2 + ((s.Y - (y1 - 2)) / 5) ** 2 < 1
        s.fill(t, hexc('fbfbfb'), lit=False)
        s.fill(t & (s.noise(3, 3, 1, seed=tx) > .5), hexc('f4f4f4'), lit=False)

@scene
def basecamp_dawn():
    s = Scene('junedawn', 2501); s.sky(horizon=60, cloud_y=(14, 30)); s.skyline(60, 34, 2501, .55, 'b2', .1, wins=14)
    white_tower(s, 290, 16, -4, 60, .45)
    s.fill(s.rect(282, 18, 298, 26), hexc('c8c4d0'), .55, lit=False)  # 흐린 74층 높이
    s.fill(s.rect(0, 60, W, 70), s.vgrad([(60, hexc('8a8ea0')), (70, hexc('6a6e80'))]), lit=False)  # 강
    s.ground(70); s.fill(s.rect(0, 74, W, H), hexc('6a6a6e'))
    for x, c in ((70, 'e8e8ec'), (130, '2a4a8a'), (190, 'e8e8ec')):  # 천막들
        s.fill(s.poly([(x - 22, 86), (x - 22, 74), (x, 64), (x + 22, 74), (x + 22, 86)]), hexc(c))
        s.fill(s.rect(x - 4, 76, x + 4, 86), hexc('2a2e3a'))
    s.lamp(100, 58, 30, .7); s.lamp(230, 60, 30, .7)
    s.people([(150, 92, 1.5), (164, 92, 1.45)], col='1a1e2a')  # 진입대 둘
    s.people([(210, 90, 1.4), (224, 90, 1.7), (240, 90, 1.35), (256, 90, 1.35)], col='3a3e4e')
    s.fill(s.rect(330, 62, 331, 86), hexc('7a7a7a')); s.fill(s.rect(331, 62, 346, 72), hexc('2a4a8a'))  # 청룡 깃발
    return s

@scene
def obs73():
    s = Scene('sky73', 2511); s.sky(horizon=70, cloud_y=(60, 72))
    s.fill(s.rect(0, 64, W, H), s.vgrad([(64, hexc('eef2f6')), (H, hexc('c8d4e0'))]), lit=False)  # 구름 바다
    s.fill((s.Y > 62) & (s.noise(30, 6, 3, seed=7) > .55), hexc('ffffff'), .7, lit=False)
    plat = s.poly([(0, 74), (140, 66), (300, 66), (W, 72), (W, H), (0, H)]); s.fill(plat, hexc('8a8a8c'))
    s.fill(plat & (s.noise(6, 2, 2, seed=4) > .6), hexc('9a9a9e'), .8)
    s.fill(s.rect(60, 46, 150, 70), hexc('e8e8ec')); s.fill(s.rect(60, 44, 150, 47), hexc('5a5e6a'))  # 조립식 관측소
    for x in (70, 92, 114): s.fill(s.rect(x, 52, x + 14, 60), hexc('8ab0d0')); s.glowfill(s.rect(x + 1, 53, x + 13, 59), hexc('d8f0ff'), .3)
    for x in (80, 104, 130): s.fill(s.line([(x, 44), (x + 10, 26)]), hexc('6a6e7a')); s.fill(s.disc(x + 10, 26, 2), hexc('c8ccd4'))
    for k in range(10): s.fill(s.rect(250 + k * 8, 66 - k * 4, 262 + k * 8, 70 - k * 4), hexc('a0a0a4'))  # 돌계단
    door = s.rect(334, 6, 380, 32); s.fill(door, hexc('f4f2ec'))
    for y in range(7, 32, 2): s.fill(s.rect(334, y, 380, y + 1), hexc('c8c4bc'), .5)
    s.glowfill(door, hexc('fffcf0'), .25); s.fill(s.rect(354, 18, 358, 23), hexc('6a4a3a'), .6)  # 손자국
    s.people([(170, 70, 1.5), (184, 70, 1.5)], col='1a1e2a'); s.people([(240, 68, 1.4)], col='e8ecf4')
    return s

@scene
def paper_garden():
    s = Scene('paper74', 2521); s.sky(horizon=60, clouds=False); page_sky(s, 56, 2521)
    s.fill(s.rect(0, 58, W, H), s.vgrad([(58, hexc('e6e2da')), (H, hexc('d4d0c6'))]))
    for k in range(40): s.fill(s.line([(s.rng.integers(0, W), 64 + k), (s.rng.integers(0, W), 64 + k)]), hexc('b8b4ac'), .12, lit=False)  # 접힌 결
    s.fill(s.rect(201, 34, 209, 60), hexc('a8a49c')); s.fill(s.poly([(199, 34), (211, 34), (205, 28)]), hexc('8a8680')); clock_face(s, 205, 40, 3)  # 먼 시계탑
    for i, x in enumerate(range(10, W, 34)):
        shelf_hedge(s, x, x + 18, 50, 62, 2530 + i)
    for i, (x, h) in enumerate(((30, 46), (80, 38), (140, 50), (270, 48), (330, 40), (390, 52))):
        paper_tree(s, x, 92 if i % 2 else 88, h, 2540 + i, lean=(.12 if x < 205 else -.12))
    return s

@scene
def paper_shelves():
    s = Scene('paper74', 2551); s.sky(horizon=40, clouds=False); page_sky(s, 30, 2551)
    s.fill(s.rect(0, 30, W, H), hexc('dedad2'))
    for i in range(5):  # 한 점 투시 서가 복도
        a = 8 + i * 30; b = 8 + i * 30
        shelf_hedge(s, a - 8, a + 22 - i * 3, 14 + i * 6, 96 - i * 6, 2560 + i)
        shelf_hedge(s, W - a - 22 + i * 3, W - a + 8, 14 + i * 6, 96 - i * 6, 2570 + i)
    s.fill(s.poly([(150, H), (180, 66), (230, 66), (260, H)]), hexc('e8e4dc'))
    s.fill(s.rect(200, 42, 210, 66), hexc('a8a49c')); clock_face(s, 205, 48, 3)
    s.fill(s.rect(188, 80, 196, 86), hexc('f4f0e8')); s.fill(s.rect(191, 80, 192, 86), hexc('6a6660'), .6)  # 펼친 책
    s.people([(205, 98, 1.7)], col='1a1e2a')
    return s

@scene
def paper_forest():
    s = Scene('paper74', 2581); s.sky(horizon=40, clouds=False); page_sky(s, 34, 2581, .12)
    s.fill(s.rect(0, 40, W, H), hexc('e0dcd4'))
    r = np.random.default_rng(2581)
    for i in range(26):
        x = int(r.integers(0, W)); h = int(r.integers(40, 80)); paper_tree(s, x, 70 + (i % 5) * 6, h, 2590 + i, lean=r.normal(0, .05))
    for k in range(14): x = 120 + k * 12; s.fill(s.disc(x, 96 - k, .9), hexc('6a2a22'), .85)  # 핏방울
    s.fill(s.rect(0, 96, W, H), hexc('d4d0c6'))
    s.people([(110, 98, 1.6)], col='1a1a22')
    return s

@scene
def white_stairs():
    s = Scene('paper74', 2601); s.sky(horizon=50, clouds=False); page_sky(s, 46, 2601)
    s.fill(s.rect(0, 70, W, H), hexc('dedad2'))
    for k in range(18):  # 흰 계단 (오른쪽 위로)
        y = 96 - k * 5; x0 = 130 + k * 9
        s.fill(s.rect(x0, y - 5, x0 + 70, y), hexc('f4f2ec')); s.fill(s.rect(x0, y - 1, x0 + 70, y), hexc('b8b4ac'))
    door = s.rect(292, 0, 336, 12); s.fill(door, hexc('f8f6f0')); s.fill(s.rect(306, 2, 322, 10), hexc('1a1a1e'))  # 75층 문과 검은 쇠틀
    s.fill(s.disc(314, 6, 1.5), hexc('f4f4f4'))
    for i, k in enumerate((2, 4, 6, 8, 10, 12, 14)):  # 종이 조각상 일곱, 모두 위를 본다
        y = 96 - k * 5 - 5; x = 160 + k * 9
        s.people([(x, y, 1.25)], col='e8e4dc'); s.fill(s.disc(x + 1, y - 11, 1.1), hexc('d0ccc4'))
    s.fill(s.rect(203, 70, 211, 71), hexc('7a7a80'))  # 넷째 발치의 칼
    s.fill(s.disc(206, 72, 3), hexc('8a6a60'), .3)
    for i, x in enumerate((20, 70)): paper_tree(s, x, 96, 60, 2610 + i, lean=.15)
    s.people([(100, 98, 1.6)], col='1a1a22')
    return s

@scene
def clock_tower():
    s = Scene('paper74', 2621); s.sky(horizon=60, clouds=False); page_sky(s, 20, 2621)
    ceiling_page(s, -2, 22, 10, ((130, 7), (300, 9)), 2621)
    t = s.rect(186, 30, 224, 96); s.fill(t, hexc('a8a49c')); s.fill(t & (s.Y.astype(int) % 6 == 0), hexc('8a867e'), .6)
    clock_face(s, 205, 46, 11)
    s.fill(s.rect(0, 92, W, H), hexc('dcd8d0'))
    gray = np.hypot(s.X - 150, (s.Y - 84) * 1.4) < 26
    s.fill(gray, hexc('8a8a8a'), .35, lit=False)  # 회색 판결의 둘레
    s.people([(150, 96, 1.9)], col='5a5a5e')
    s.fill(s.line([(146, 80), (140, 34)]) | s.line([(154, 80), (160, 34)]), hexc('5a5a5e'))  # 천장을 받친 두 팔
    for i, x in enumerate((30, 360)): shelf_hedge(s, x - 20, x + 20, 62, 92, 2630 + i)
    paper_tree(s, 290, 94, 50, 2640, lean=-.1); paper_tree(s, 90, 94, 44, 2641, lean=.1)
    return s

@scene
def theatre_stage():
    s = Scene('stage74', 2651); s.sky(horizon=50, clouds=False)
    s.fill(s.rect(0, 0, 40, H) | s.rect(W - 40, 0, W, H), hexc('101010'))  # 막
    for x in range(0, 40, 6): s.fill(s.rect(x, 0, x + 2, H), hexc('1e1e1e')); s.fill(s.rect(W - 40 + x, 0, W - 38 + x, H), hexc('1e1e1e'))
    stage = s.poly([(20, 80), (390, 80), (W, H), (0, H)]); s.fill(stage, hexc('5a5a5a')); s.fill(s.rect(20, 78, 390, 80), hexc('c8c8c8'))
    clock_face(s, 205, 22, 10, minute=58, hour=23.97, col='e0e0e0', ink='101010')
    s.glowfill(s.disc(205, -10, 6), hexc('ffffff'), 1.2); s.lamps.append((205, 0, 160, hexc('ffffff'), 1.2))
    for k in range(4): s.fill(s.poly([(205, 0), (140 + k * 4, 80), (270 - k * 4, 80)]), hexc('ffffff'), .03, lit=False)
    s.people([(90 + k * 10, 80, 1.3) for k in range(5)] + [(260 + k * 10, 80, 1.3) for k in range(5)], col='d8d8d8')  # 종이 배우들
    s.people([(170, 80, 1.6)], col='e8e8e8')  # 종이 통제 7번
    beast = s.poly([(220, 80), (222, 64), (232, 58), (246, 60), (252, 70), (250, 80)]); s.fill(beast, hexc('0a0a0a'))
    s.fill(s.disc(236, 63, 1.2) | s.disc(242, 63, 1.2), hexc('3a3a3a'))  # 검은 구멍 같은 눈
    s.people([(360, 80, 1.5)], col='8a8a8a'); s.fill(s.disc(359, 66, 1.4) | s.disc(362, 66, 1.4), hexc('d0d0d0'))  # 안경만 쓴 얼굴 없는 배우
    s.people([(176, 98, 1.6), (232, 98, 1.6)], col='050505')  # 무대에 선 두 사람 (뒷모습)
    return s

@scene
def garden_clear():
    s = Scene('garden74', 2661); s.sky(horizon=60, cloud_y=(10, 24)); 
    s.fill(s.rect(0, 58, W, H), s.vgrad([(58, hexc('c8d8b0')), (H, hexc('a8bc90'))]))
    s.fill(s.rect(196, 26, 214, 76), hexc('a8a49c')); s.fill(s.poly([(194, 26), (216, 26), (205, 16)]), hexc('8a6a50')); clock_face(s, 205, 38, 6, minute=1, hour=0.02)
    r = np.random.default_rng(2661)
    for i, x in enumerate((24, 70, 120, 290, 340, 392)): leafy_tree(s, x, 86 + (i % 2) * 4, 40, 2670 + i, col='6a5040')
    for _ in range(170):  # 찢긴 종이 우박, 색이 돈다
        x, y = r.integers(0, W), r.integers(0, H - 10)
        c = ['f4f2ec', 'f4f2ec', 'c8e0b0', 'a8c8e8', 'e8d8a8'][r.integers(0, 5)]
        s.fill(s.poly([(x, y), (x + 2, y - 1), (x + 3, y + 1), (x + 1, y + 2)]), hexc(c), .9, lit=False)
    for i, x in enumerate((150, 250)): shelf_hedge(s, x - 14, x + 14, 66, 88, 2680 + i)
    s.people([(186, 92, 1.6), (224, 92, 1.6)], col='1a1e2a'); s.people([(205, 94, 1.75)], col='6a6a70')
    return s

@scene
def backup_core():
    s = Scene('paper74', 2691); s.sky(horizon=50, clouds=False); s.t = dict(s.t, amb=.8)
    s.fill(s.rect(0, 0, W, 40), s.vgrad([(0, hexc('8ab0d8')), (40, hexc('d8e4ec'))]), lit=False)  # 돌아온 하늘
    s.fill(s.rect(0, 40, W, H), hexc('d8d4cc'))
    pit = ((s.X - 205) / 70) ** 2 + ((s.Y - 82) / 16) ** 2 < 1; s.fill(pit, hexc('4a4640'))
    s.fill(pit & (((s.X - 205) / 66) ** 2 + ((s.Y - 82) / 14) ** 2 > .8), hexc('8a847a'))
    s.glowfill(s.disc(205, 80, 6), hexc('ffffff'), 1.6); s.lamps.append((205, 80, 110, hexc('f0f4ff'), 1.2))  # 백업 코어
    s.fill(s.line([(214, 58), (207, 78)]), hexc('c8ccd8')); s.fill(s.disc(214, 58, 1.2), hexc('1a1a1a'))  # 동기화 침
    s.people([(222, 60, 1.6)], col='8a8a8e')  # 회색 스웨터
    for k in range(60): x, y = s.rng.integers(0, W), s.rng.integers(42, 70); s.fill(s.rect(x, y, x + 2, y + 1), hexc(['f4f2ec', 'c8e0b0'][k % 2]), .8, lit=False)
    s.people([(120, 96, 1.6), (300, 96, 1.6)], col='1a1e2a')
    return s

def sky_crack_lines(s, cx, cy, n=7, length=200, seed=1, col='fbfbfb', glow=.6):
    r = np.random.default_rng(seed); m = np.zeros_like(s.X, bool)
    for k in range(n):
        a = r.uniform(0, 2 * np.pi); x, y = cx, cy; pts = [(x, y)]
        for _ in range(8):
            a += r.normal(0, .5); step = length / 8 * r.uniform(.6, 1.2)
            x += np.cos(a) * step; y += np.sin(a) * step * .45; pts.append((x, y))
        m |= s.line(pts)
    s.glowfill(m, hexc(col), glow)
    return m

@scene
def sky_crack():
    s = Scene('june', 2701); s.sky(horizon=62, cloud_y=(30, 44)); s.skyline(62, 40, 2701, .5, 'b2', .1, wins=10)
    white_tower(s, 330, 12, -4, 62, .3)
    sky_crack_lines(s, 205, 22, 9, 260, 2701, glow=.9)
    s.fill(s.rect(0, 62, W, 74), s.vgrad([(62, hexc('8aa0b0')), (74, hexc('6a8090'))]), lit=False)  # 한강
    s.fill(s.rect(0, 74, W, H), hexc('7a7c80'))
    s.people([(205, 20, .9)], col='6a6a70')  # 떠오르는 회색 스웨터
    for k in range(5): s.fill(s.rect(203 - k, 23 + k * 2, 207 + k, 24 + k * 2), hexc('d0d0d0'), .15, lit=False)
    return s

@scene
def war_room():
    s = Scene('junenight', 2711); s.indoor = True; s.t = dict(s.t, wall='2a2e3a', wall2='20242e', floor='22252e', ceil='14161e', amb=.42)
    s.room(bx0=40, by0=8, bx1=370, by1=70, windows=0, floor_kind='tiles')
    scr = s.rect(60, 12, 350, 60); s.fill(scr, hexc('0c1830'))
    s.fill(scr & (s.noise(10, 6, 2, seed=11) > .58), hexc('1e3a5a'), .8, lit=False)  # 서울 지도
    s.fill(s.rect(60, 34, 350, 37) & (s.noise(2, 2, 1, seed=3) > .3), hexc('2a5a8a'), .9, lit=False)  # 한강
    s.glowfill(s.line([(120, 34), (205, 33), (290, 36)]), hexc('ff3a3a'), 1.2)  # 빨간 금
    for x, y in ((120, 30), (250, 46), (195, 40), (205, 34)): s.glowfill(s.disc(x, y, 2.5), hexc('ff5a3a'), 1.1)
    s.lamps.append((205, 36, 200, hexc('a8c8ff'), .8))
    s.desk_row(3, 80, 70, 8, '2a2e38', '3a4050')
    for x in (110, 200, 290): s.glowfill(s.rect(x - 8, 72, x + 8, 78), hexc('a8d0ff'), .7)
    s.people([(170, 96, 1.6), (240, 96, 1.6), (205, 98, 1.7)], col='0c0e14')
    return s

def crack_city(s, seed, crack_glow, wins):
    s.sky(horizon=62, cloud_y=(10, 26)); s.skyline(62, 30, seed, .5, 'b2', .1, wins=wins)
    white_tower(s, 300, 12, -4, 62, .3)
    sky_crack_lines(s, 230, 18, 8, 280, seed, glow=crack_glow)
    s.skyline(72, 44, seed + 1, .2, 'b1', .05, wins=wins * 2)
    s.ground(72); s.fill(s.rect(0, 80, W, H), hexc('6a6c72' if crack_glow < 1 else '24283a'))

@scene
def crack_day():
    s = Scene('crackday', 2721); crack_city(s, 2721, .7, 10)
    s.fill(s.rect(0, 79, W, 80), hexc('c8c8cc'))
    for i, x in enumerate((40, 140, 360)): leafy_tree(s, x, 80, 26, 2730 + i)
    s.people([(x, 78, 1.2) for x in (70, 90, 180, 200, 260, 300)], col='3a3a4a')
    for x in (90, 200, 300): s.fill(s.line([(x, 70), (x + 2, 66)]), hexc('3a3a4a'))  # 하늘을 가리키는 손
    s.fill(s.rect(240, 74, 262, 84), hexc('3a5aa8')); s.fill(s.rect(244, 70, 258, 74), hexc('e8e8ec'))  # 지하철 입구
    return s

@scene
def crack_dusk():
    s = Scene('crackdusk', 2741); crack_city(s, 2741, .8, 30)
    s.fill(s.rect(0, 79, W, 80), hexc('a8a0a0'))
    for x in range(0, W, 12): s.fill(s.rect(x, 70, x + 1, 80), hexc('3a3a4a'))
    s.fill(s.rect(0, 70, W, 71), hexc('3a3a4a'))
    s.lamp(80, 60, 34, .8); s.lamp(330, 60, 34, .8)
    s.people([(190, 90, 1.5), (204, 90, 1.5)], col='1a1a26')
    return s

@scene
def crack_night():
    s = Scene('cracknight', 2751); crack_city(s, 2751, 1.3, 60)
    s.lamps.append((230, 18, 220, hexc('e8f0ff'), .5))
    for x in (60, 180, 330): s.lamp(x, 68, 30, .8)
    s.fill(s.rect(0, 84, W, 85), hexc('3a3e52'))
    for x in (120, 280): s.glowfill(s.rect(x, 86, x + 5, 88), hexc(['ff3a3a', '3a6aff'][x % 2]), 1.0)
    return s

# ---------------------------------------------------------------- 22차 Part 2 · 9장 (서울 하늘이 갈라지다)
# 색 원칙: 밤의 서울(cracknight·gatenight) 위로 빛깔 없는 하양. 허백은 tidewhite. 9장 뒤 일상은 하늘에 흰 고리(crack* 테마 재사용)
def gate_tear(s, cx, cy, w, h, seed=1, k=1.0, falls=True):
    r = np.random.default_rng(seed)
    ang = np.arctan2((s.Y - cy) / max(h, 1), (s.X - cx) / max(w, 1)); rad = np.hypot((s.X - cx) / w, (s.Y - cy) / h)
    edge = 1 + .18 * np.sin(ang * 7 + seed) + .1 * np.sin(ang * 13 + seed * 2)
    m = rad < edge
    s.fill(m, hexc('fbfbfa'), lit=False); s.glowfill(m & (rad < edge * .7), hexc('ffffff'), 1.2 * k)
    s.fill(m & (rad > edge * .86), hexc('d8dce8'), .8, lit=False)
    s.lamps.append((cx, cy, int(w * 1.6), hexc('eef2ff'), .7 * k))
    if falls:
        for _ in range(26):  # 거꾸로 쏟아지는 탑의 것들
            x = cx + r.normal(0, w * .45); y0 = cy + h * .6
            pts = [(x, y0)]
            for j in range(4): x += r.normal(0, 4); y0 += r.uniform(6, 14); pts.append((x, y0))
            s.fill(s.line(pts), hexc(['f4f4f0', 'd8e0c0', 'e8d8b8', 'c8d0e0'][r.integers(0, 4)]), .35, lit=False)
    return m

def white_ring(s, cx, cy, rx, ry, k=1.0, width=1.4):
    d = np.abs(np.hypot((s.X - cx) / rx, (s.Y - cy) / ry) - 1) * min(rx, ry)
    s.glowfill(d < width, hexc('ffffff'), 1.1 * k); s.fill((d < width * 3) & ~(d < width), hexc('e8f0ff'), .18 * k, lit=False)

def spiral_stairs(s, x, base, top, w0=16, w1=6, seed=1, col='f4f4f2', shade='b8bcc8'):
    n = int((base - top) / 4)
    for i in range(n):
        t = i / max(n - 1, 1); y = base - i * 4; w = w0 + (w1 - w0) * t
        ph = np.sin(i * .9 + seed)
        x0 = x + ph * w * .6 - w * .5
        s.fill(s.rect(x0, y - 2, x0 + w, y), hexc(col)); s.fill(s.rect(x0, y - .6, x0 + w, y), hexc(shade))
    s.glowfill(s.rect(x - 2, top, x + 2, base) & (s.noise(1, 6, 1, seed=seed) > .7), hexc('ffffff'), .4)

def frozen_tear(s, cx, cy, w, h, seed=1, k=.6):
    m = gate_tear(s, cx, cy, w, h, seed, k * .6, falls=False)
    r = np.random.default_rng(seed)
    for _ in range(9):  # 하얗게 굳은 조류의 끝
        x = cx + r.normal(0, w * .5); y = cy + h * .5
        s.fill(s.poly([(x - 3, y), (x + 3, y), (x + r.normal(0, 3), y + r.uniform(8, 18))]), hexc('f4f6fa'), .75, lit=False)
    return m

@scene
def gate_open():
    s = Scene('gatenight', 2801); s.sky(horizon=60, cloud_y=(30, 46)); s.skyline(60, 34, 2801, .5, 'b2', .1, wins=60)
    white_tower(s, 330, 12, -4, 60, .35)
    gate_tear(s, 205, 20, 120, 16, 2801)
    s.skyline(72, 46, 2802, .2, 'b1', .05, wins=90)
    for x, y in ((90, 66), (160, 70), (270, 64), (360, 68)):  # 침식 자리
        s.fill(np.hypot((s.X - x) / 10, (s.Y - y) / 4) < 1, hexc('f4f4f2'), .85, lit=False)
    s.ground(78); s.fill(s.rect(0, 84, W, H), hexc('1a1e2c'))
    for x in (40, 150, 260, 370): s.lamp(x, 70, 26, .7)
    s.people([(x, 92, 1.3) for x in (120, 134, 300, 314, 328)], col='0a0c14')
    for x in (126, 306, 320): s.fill(s.line([(x, 80), (x + 2, 76)]), hexc('0a0c14'))
    return s

@scene
def bridge_night():
    s = Scene('cracknight', 2811); s.sky(horizon=50, cloud_y=(20, 34))
    gate_tear(s, 230, 12, 110, 12, 2811, .8)
    s.skyline(50, 34, 2811, .55, 'b2', .1, wins=40)
    s.fill(s.rect(0, 50, W, 62), s.vgrad([(50, hexc('1a2840')), (62, hexc('0e1626'))]), lit=False)  # 강
    s.fill(s.rect(0, 52, W, 62) & (s.noise(20, 2, 2, seed=5) > .6), hexc('e8f0ff'), .15, lit=False)
    deck = s.poly([(0, H), (150, 60), (260, 60), (W, H)]); s.fill(deck, hexc('2a2c34'))
    for k in (-1, 0, 1):
        s.fill(s.line([(205 + k * 18, 60), (205 + k * 150, H)]) & (s.Y.astype(int) % 6 < 3), hexc('c8c4a8'), .6)
    s.fill(s.line([(150, 60), (0, H)], 2) | s.line([(260, 60), (W, H)], 2), hexc('5a5e6a'))  # 난간
    fold = s.poly([(170, 74), (205, 58), (240, 74)]); s.fill(fold, hexc('3a3c44')); s.fill(s.line([(170, 74), (205, 58), (240, 74)]), hexc('8a8c94'))  # 접힌 아스팔트
    s.fill(fold & (s.Y > 70), hexc('f4f4f2'), .5, lit=False)
    r = np.random.default_rng(2811)
    for i, (x, y, sc) in enumerate(((90, 84, 1.0), (130, 72, .7), (300, 80, .9), (340, 94, 1.2), (270, 70, .6), (60, 98, 1.3))):
        c = ['8a2a2a', '2a4a8a', 'c8c8c8', '3a3a3a', 'e8d870', '2a6a4a'][i]
        car = s.rect(x - 10 * sc, y - 5 * sc, x + 10 * sc, y); s.fill(car, hexc(c)); s.fill(s.rect(x - 6 * sc, y - 8 * sc, x + 6 * sc, y - 5 * sc), hexc(c))
        s.fill(s.rect(x - 5 * sc, y - 7.5 * sc, x + 5 * sc, y - 5.5 * sc), hexc('8ab0d0'), .6)
        s.glowfill(s.disc(x - 8 * sc, y - 2 * sc, 1) | s.disc(x + 8 * sc, y - 2 * sc, 1), hexc('ffe8a0'), .8)
        if i % 2 == 0: s.fill(s.poly([(x + 10 * sc, y - 5 * sc), (x + 16 * sc, y - 7 * sc), (x + 16 * sc, y - 1 * sc), (x + 10 * sc, y)]), hexc(c), .8)  # 열린 문
    for x in (180, 196, 222, 236): s.fill(s.poly([(x, 74), (x + 3, 66), (x + 6, 74)]), hexc(['8a6a3a', 'a8a8b0', '8a2a1a', 'e8e8f0'][(x // 8) % 4]), .9)  # 기어오르는 것들
    s.lamp(150, 52, 24, .7, post=False); s.lamp(260, 52, 24, .7, post=False)
    return s

@scene
def spire_base():
    s = Scene('cracknight', 2821); s.sky(horizon=62, cloud_y=(30, 44))
    gate_tear(s, 205, 10, 130, 12, 2821, .9, falls=False)
    s.skyline(62, 40, 2821, .5, 'b2', .1, wins=50)
    white_tower(s, 340, 18, -4, 72, .4)
    s.fill(s.rect(0, 72, W, H), hexc('2a2c36'))
    for y in range(74, H, 5): s.fill(s.rect(0, y, W, y + 1), hexc('3a3c46'), .6)
    for x in range(0, W, 14): s.fill(s.poly([(x, 72), (x + 1, 72), (x - 20 + x * .1, H), (x - 21 + x * .1, H)]), hexc('3a3c46'), .3)
    spiral_stairs(s, 205, 84, 14, 22, 6, 2821)
    s.people([(205, 14, .7)], col='6a6a70'); s.glowfill(s.disc(206, 8, .8), hexc('ffffff'), 1.0)  # 꼭대기 안경알
    s.people([(178, 88, 1.3)], col='6a6a6e')  # 첫 계단에 앉은 회색 코트
    s.glowfill(s.line([(180, 84), (188, 82)]), hexc('b8b8c0'), .6)
    for x in (60, 360): s.lamp(x, 66, 28, .8)
    s.people([(222, 98, 1.6), (238, 98, 1.6)], col='0a0c14')
    return s

@scene
def spire_stairs():
    s = Scene('cracknight', 2831); s.sky(horizon=96, clouds=False)
    gate_tear(s, 205, -6, 170, 18, 2831, 1.0, falls=False)
    s.fill(s.rect(0, 80, W, H), hexc('0a0e1a'), lit=False)
    r = np.random.default_rng(2831)
    for _ in range(260):  # 아득히 아래 서울의 불빛
        x, y = r.integers(0, W), r.integers(82, H)
        s.glowfill(s.rect(x, y, x + 1, y + 1), hexc(['ffe0a0', 'ffd890', 'e8f0ff'][r.integers(0, 3)]), .5)
    s.fill(s.line([(0, 90), (120, 88), (205, 92), (300, 87), (W, 90)], 2), hexc('1a2a44'), lit=False)  # 한강
    for x, y in ((80, 86), (300, 94)): s.fill(np.hypot((s.X - x) / 8, (s.Y - y) / 2) < 1, hexc('f4f4f2'), .8, lit=False)
    for k in range(7):  # 앞쪽 계단 조각들 (나선)
        y = 96 - k * 11; x = 205 + np.sin(k * 1.1) * 90
        s.fill(s.rect(x - 34, y - 4, x + 34, y), hexc('f4f4f2')); s.fill(s.rect(x - 34, y - 1, x + 34, y), hexc('b8bcc8'))
    s.people([(205 + np.sin(1.1) * 90, 85, 1.2), (205 + np.sin(1.1) * 90 + 14, 85, 1.2)], col='0a0c14')
    return s

@scene
def spire_top():
    s = Scene('gatenight', 2841); s.sky(horizon=96, clouds=False)
    gate_tear(s, 205, 8, 190, 30, 2841, 1.1, falls=False)
    plat = ((s.X - 205) / 150) ** 2 + ((s.Y - 96) / 14) ** 2 < 1; s.fill(plat, hexc('e8e8e6')); s.fill(plat & (s.Y < 86), hexc('f8f8f6'))
    s.fill(plat & (np.abs(np.hypot((s.X - 205) / 150, (s.Y - 96) / 14) - .92) < .02), hexc('a8acb8'))
    door = s.rect(192, 40, 218, 86); s.fill(door, hexc('fbfbfa')); s.glowfill(s.rect(195, 43, 215, 86), hexc('ffffff'), 1.0)
    s.fill(s.rect(190, 38, 220, 40) | s.rect(190, 38, 192, 86) | s.rect(218, 38, 220, 64), hexc('1a1a1e'))  # 반쯤 부서진 쇠틀
    s.fill(s.poly([(218, 64), (222, 70), (220, 74)]), hexc('1a1a1e'))
    for k in range(3): s.fill(s.rect(150 + k * 50, 92, 162 + k * 50, 93), hexc('c8ccd8'), .5)
    s.fill(s.rect(0, 0, W, H) & ~plat & (s.Y > 88), hexc('0a0e1a'), .7, lit=False)
    return s

@scene
def void_tide():
    s = Scene('tidewhite', 2851); s.sky(horizon=80, cloud_y=(30, 50))
    r = np.random.default_rng(2851)
    for _ in range(8):  # 반쯤 지워진 구름
        x, y = r.integers(20, W - 20), r.integers(26, 54)
        c = np.hypot((s.X - x) / 22, (s.Y - y) / 5) < 1; s.fill(c & (s.X < x + r.integers(-10, 10)), hexc('9aa4b8'), .55, lit=False)
    s.skyline(86, 62, 2851, .3, 'b2', .1, wins=0)
    s.fill(s.rect(312, 30, 316, 86), hexc('5a5e6a')); s.fill(s.rect(310, 30, 318, 31), hexc('f4f4f2'))  # 끝이 지워진 송신탑
    for k in range(6): s.fill(s.rect(305 + k * 2, 38 + k * 8, 323 - k * 2, 39 + k * 8), hexc('5a5e6a'))
    s.fill(s.rect(300, 18, 330, 30), hexc('fbfbfa'), lit=False)
    plat = ((s.X - 205) / 160) ** 2 + ((s.Y - 104) / 16) ** 2 < 1; s.fill(plat, hexc('c8cad0'))
    s.fill(plat & (s.X > 330), hexc('fbfbfa'), lit=False)  # 지워진 단 가장자리
    door = s.rect(194, 46, 216, 92); s.fill(door, hexc('ffffff'), lit=False)
    for k in range(9):  # 위로 흐르는 그림자
        s.fill(s.poly([(150 + k, 96 - k * 7), (156 + k, 96 - k * 7), (154 + k * 2, 88 - k * 7)]), hexc('1a1a24'), .7 - k * .05, lit=False)
    s.people([(158, 52, 1.4)], col='1a1a24')  # 떠오르는 사람
    s.people([(110, 98, 1.6)], col='2a2c36')
    return s

@scene
def ex_ring():
    s = Scene('cracknight', 2861); s.sky(horizon=70, cloud_y=(40, 52))
    white_ring(s, 205, 30, 220, 30, 1.2, 1.6)
    white_ring(s, 205, 30, 200, 26, .5, .8)
    frozen_tear(s, 205, 22, 120, 14, 2861, .8)
    s.skyline(70, 46, 2861, .5, 'b2', .1, wins=80)
    s.lamps.append((205, 30, 260, hexc('f4f8ff'), .7))
    s.skyline(84, 60, 2862, .2, 'b1', .05, wins=120)
    plat = ((s.X - 205) / 90) ** 2 + ((s.Y - 106) / 10) ** 2 < 1; s.fill(plat, hexc('e8e8e6'))
    s.people([(196, 100, 1.5), (214, 100, 1.5)], col='0a0c14')
    s.glowfill(np.abs(np.hypot((s.X - 196) / 14, (s.Y - 88) / 14) - 1) < .08, hexc('ffffff'), 1.2)  # 등 뒤의 고리
    return s

@scene
def ex_dawn():
    s = Scene('junedawn', 2871); s.sky(horizon=62, cloud_y=(20, 36))
    white_ring(s, 205, 28, 230, 30, .55, 1.2)
    frozen_tear(s, 205, 22, 110, 12, 2871, .5)
    s.skyline(62, 36, 2871, .55, 'b2', .1, wins=10)
    white_tower(s, 330, 16, -4, 62, .35)
    s.fill(s.rect(0, 62, W, 72), s.vgrad([(62, hexc('a8a0a8')), (72, hexc('8a8494'))]), lit=False)
    s.ground(72); s.fill(s.rect(0, 76, W, H), hexc('6a6a72'))
    r = np.random.default_rng(2871)
    for _ in range(40): x, y = r.integers(150, 260), r.integers(80, 96); s.fill(s.rect(x, y, x + r.integers(3, 8), y + 2), hexc('e8e8e6'), .8)  # 무너진 첨탑 잔해
    s.people([(120, 92, 1.4), (300, 94, 1.4)], col='2a2a36'); s.people([(80, 96, 1.0)], col='5a5a62')
    s.fill(s.rect(60, 94, 100, 96), hexc('6a5040'))  # 벤치에서 자는 사람
    s.people([(190, 98, 1.6), (206, 98, 1.6)], col='1a1a26')
    return s

def ring_city(s, seed, k, wins, ground_col):
    s.sky(horizon=62, cloud_y=(14, 30))
    white_ring(s, 205, 26, 240, 30, .5 * k, 1.2)
    frozen_tear(s, 220, 20, 100, 10, seed, .45 * k)
    s.skyline(62, 30, seed, .5, 'b2', .1, wins=wins)
    white_tower(s, 300, 12, -4, 62, .3)
    s.skyline(72, 44, seed + 1, .2, 'b1', .05, wins=wins * 2)
    s.ground(72); s.fill(s.rect(0, 80, W, H), hexc(ground_col))

@scene
def ring_day():
    s = Scene('crackday', 2881); ring_city(s, 2881, 1.0, 10, '6a6c72')
    s.fill(s.rect(0, 79, W, 80), hexc('c8c8cc'))
    for i, x in enumerate((40, 150, 360)): leafy_tree(s, x, 80, 26, 2890 + i)
    s.people([(x, 78, 1.2) for x in (70, 92, 190, 230, 270, 320)], col='3a3a4a')
    s.fill(s.rect(240, 70, 300, 80), hexc('e8c860'), .35)  # 공사 펜스
    return s

@scene
def ring_dusk():
    s = Scene('crackdusk', 2901); ring_city(s, 2901, 1.2, 30, 'a8a0a0')
    for x in range(0, W, 12): s.fill(s.rect(x, 70, x + 1, 80), hexc('3a3a4a'))
    s.fill(s.rect(0, 70, W, 71), hexc('3a3a4a'))
    s.lamp(80, 60, 34, .8); s.lamp(330, 60, 34, .8)
    s.fill(s.rect(140, 82, 200, 86), hexc('8a4a3a'), .7); s.fill(s.rect(220, 84, 270, 88), hexc('3a6a8a'), .7)  # 돗자리
    s.people([(160, 84, 1.1), (176, 84, 1.0), (236, 86, 1.1)], col='1a1a26')
    return s

@scene
def ring_night():
    s = Scene('cracknight', 2911); ring_city(s, 2911, 1.8, 60, '24283a')
    s.lamps.append((205, 28, 240, hexc('e8f0ff'), .45))
    for x in (60, 180, 330): s.lamp(x, 68, 30, .8)
    return s

# ---------------------------------------------------------------- 22차 Part 2 · 10장 (일곱 기둥의 정상회담, 뉴욕 탑 78층)
# 색 원칙: 서울은 맑은 파랑과 흰 대리석(summitday), 78층은 붉은 폐허(ny78red), 돌아온 아침은 구리빛(nymorning)
@scene
def summit_gate():
    s = Scene('summitday', 3001); s.sky(horizon=60, cloud_y=(20, 40))
    white_ring(s, 205, 22, 250, 26, .7, 1.2)
    s.skyline(62, 40, 3001, .55, 'b2', .1, wins=6); white_tower(s, 346, 12, -4, 62, .3)
    s.fill(s.rect(0, 62, W, 72), s.vgrad([(62, hexc('88b0cc')), (72, hexc('6c98b8'))]), lit=False)  # 한강
    s.fill(s.rect(0, 72, W, H), hexc('d0d4dc')); s.fill(s.rect(0, 72, W, 73), hexc('f4f6fa'))
    dome = (((s.X - 180) / 92) ** 2 + ((s.Y - 70) / 48) ** 2 < 1) & (s.Y < 70)
    s.fill(dome, s.vgrad([(20, hexc('d8ecf8')), (70, hexc('90b8d4'))]))
    for k in range(-4, 5): s.fill(dome & (np.abs(s.X - 180 - k * 20 * np.sqrt(np.clip(1 - ((s.Y - 70) / 48) ** 2, 0, 1))) < .7), hexc('f8fafc'))
    for y in (34, 46, 58): s.fill(dome & (np.abs(s.Y - y) < .6), hexc('f8fafc'))
    s.fill(s.rect(80, 68, 280, 74), hexc('eef0f4')); s.fill(s.rect(162, 52, 198, 74), hexc('26344e')); s.glowfill(s.rect(165, 55, 195, 74), hexc('ffe8b8'), .5)
    s.fill(s.poly([(168, 74), (192, 74), (232, H), (128, H)]), hexc('b03038')); s.fill(s.line([(168, 74), (128, H)]) | s.line([(192, 74), (232, H)]), hexc('e0b050'))  # 붉은 융단
    for i, x in enumerate((60, 84, 108, 252, 276, 300, 324)):  # 깃대 (나라 이름 없는 색 깃발)
        s.fill(s.rect(x, 40, x + 1, 80), hexc('8a92a2')); s.fill(s.poly([(x + 1, 41), (x + 13, 43), (x + 1, 49)]), hexc(['c04a4a', '3a6ab0', 'e0b040', '3a9a6a', 'f0f0f0', '8a5ab0', 'e08040'][i]))
    s.people([(x, 88, 1.4) for x in (132, 118, 104, 230, 244, 258)], col='26304a')  # 의장대
    s.people([(x, 97, 1.5) for x in (30, 48, 66, 318, 338, 360, 384)], col='2a2a34')  # 기자들
    for x in (48, 338, 384): s.glowfill(s.disc(x + 4, 84, 1.3), hexc('ffffff'), 1.0)
    return s

def dome_glass(s, x0, x1, y1, tower_x=205):
    m = s.rect(x0, 0, x1, y1)
    s.fill(m, s.vgrad([(0, hexc('5a94cc')), (y1, hexc('cfe4f0'))]), lit=False)
    keep = s.rgb.copy()
    white_ring(s, 205, 16, 210, 20, .8, 1.2); white_tower(s, tower_x, 12, -4, y1, .3)
    s.rgb[~m] = keep[~m]
    for k in range(int((x1 - x0) / 30) + 1): s.fill(s.rect(x0 + k * 30, 0, x0 + k * 30 + 1, y1), hexc('f0f4f8'))

def holo(s, x, y, k=1.0):
    h = 15 * k
    m = s.poly([(x - 4 * k, y), (x - 3 * k, y - h * .7), (x + 3 * k, y - h * .7), (x + 4 * k, y)]) | s.disc(x, y - h * .85, 2.4 * k)
    s.glowfill(m & (s.Y.astype(int) % 3 > 0), hexc('6ac0ff'), .8)

@scene
def summit_hall():
    s = Scene('summitday', 3011); s.indoor = True; s.fill(np.ones((H, W), bool), hexc('d8dce6'))
    dome_glass(s, 40, 371, 48)
    s.fill(s.rect(0, 46, W, 60), hexc('e8ebf2')); s.fill(s.rect(0, 46, W, 48), hexc('b0b8cc'))
    s.fill(s.rect(0, 0, 40, 60) | s.rect(371, 0, W, 60), hexc('c0c6d6'))
    s.people([(x, 60, 1.05) for x in range(16, 400, 17)], col='3a4258')  # 벽을 두른 헌터들
    for x in (50, 84, 322, 356, 152, 258): holo(s, x, 62, 1.1)
    s.fill(s.rect(0, 60, W, H), hexc('b8bece')); s.fill(s.rect(0, 60, W, H) & (((s.X + s.Y * 2).astype(int) % 40) < 1), hexc('a4acc0'))
    tab = ((s.X - 205) / 170) ** 2 + ((s.Y - 82) / 17) ** 2; s.fill((tab < 1) & (s.Y < H), hexc('4a3a34'))
    s.fill((((s.X - 205) / 170) ** 2 + ((s.Y - 80) / 17) ** 2) < 1, hexc('7a5a48'))
    inner = ((s.X - 205) / 128) ** 2 + ((s.Y - 80) / 11) ** 2 < 1; s.fill(inner, hexc('b8bece')); s.glowfill(inner & (((s.X - 205) / 70) ** 2 + ((s.Y - 80) / 6) ** 2 < 1), hexc('5a90d0'), .5)
    for i, a in enumerate(np.linspace(np.pi * 1.05, np.pi * 1.95, 9)):  # 원탁 뒤쪽 자리
        x, y = 205 + np.cos(a) * 168, 80 + np.sin(a) * 17
        if i != 4: s.people([(x, y + 2, 1.3)], col=['2a3044', '5a2a2a', '2a4a3a', '4a4a54'][i % 4])
    for i in range(8): s.fill(s.disc(160 + i * 13, 80 + (i % 2) * 3 - 1, 1.6), hexc('e03028' if i != 3 else 'ffffff'), lit=False)  # 여덟 점
    s.people([(188, 99, 1.8), (222, 99, 1.8)], col='141824')  # 정북쪽 자리의 두 사람 (뒷모습)
    return s

@scene
def summit_lounge():
    s = Scene('summitday', 3021); s.indoor = True; s.fill(np.ones((H, W), bool), hexc('e4e8f0'))
    dome_glass(s, 24, 387, 62, tower_x=290)
    s.fill(s.rect(0, 60, W, 66), hexc('f4f6fa')); s.fill(s.rect(0, 65, W, 67), hexc('a8b0c4'))  # 창턱
    s.fill(s.rect(0, 67, W, H), hexc('b4bacb')); s.fill(s.rect(0, 84, W, 92), hexc('8a3a40')); s.fill(s.rect(0, 84, W, 85) | s.rect(0, 91, W, 92), hexc('d8b060'))
    s.people([(x, 66, 1.3) for x in (48, 66, 84, 102, 134, 152, 170)], col='3a4258')
    for x in (54, 72, 90, 140, 158): s.fill(s.rect(x, 60, x + 6, 63), hexc('2a2420')); s.fill(s.rect(x + 1, 60, x + 5, 61), hexc('e8c860'))  # 도시락
    s.people([(352, 78, 1.7)], col='4a3a50')  # 창가에 혼자 선 사람
    s.fill(s.rect(330, 58, 340, 61), hexc('2a2420'))
    s.people([(214, 98, 1.7), (234, 98, 1.7)], col='1a2030')
    return s

@scene
def warp_root():
    s = Scene('gatenight', 3031); s.indoor = True; s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('12141f')), (70, hexc('262c3e')), (H, hexc('1a1e2c'))]))
    s.fill(s.noise(22, 8, 3, seed=31) > .56, hexc('3a4256'), .5)
    r = np.random.default_rng(3031)
    for k in range(12):  # 탑의 흰 뿌리
        x = r.integers(0, W); pts = [(x, 0)]
        for j in range(5): x += r.normal(0, 9); pts.append((x, (j + 1) * 15))
        s.fill(s.line(pts, 2), hexc('c8ccd6'), .55)
    for rr, k in ((40, .25), (33, .5), (25, .9)):
        m = (((s.X - 205) / rr) ** 2 + ((s.Y - 44) / (rr * .95)) ** 2 < 1) & (s.Y < 80); s.glowfill(m, hexc('dce8ff') * (.4 + k * .6), .5 * k)
    s.glowfill((((s.X - 205) / 15) ** 2 + ((s.Y - 46) / 20) ** 2 < 1), hexc('ff8a5a'), .8)  # 저쪽 끝의 붉은 하늘
    ring = (np.abs(np.hypot((s.X - 205) / 42, (s.Y - 44) / 40) - 1) < .05) & (s.Y < 81); s.fill(ring, hexc('e8ecf4'))
    s.fill(s.rect(0, 80, W, H), hexc('2a3042')); s.fill(s.rect(150, 80, 260, 82), hexc('d8dce8'))
    s.lamps.append((205, 46, 190, hexc('dce8ff'), 1.0))
    s.people([(x, 84, 1.5) for x in (30, 52, 74, 96, 118, 140, 270, 292, 314, 336, 358, 380)], col='10131e')  # 문턱에 손을 얹은 사람들
    s.fill(s.line([(142, 74), (164, 62)]) | s.line([(268, 74), (246, 62)]), hexc('10131e'))
    s.people([(194, 99, 1.8), (216, 99, 1.8)], col='080a12')
    return s

def tilted(s, x, w, top, base, lean, col, seed):
    m = s.poly([(x, base), (x + lean, top), (x + lean + w, top + 5), (x + w, base)])
    s.fill(m, s.C(col)); s.fill(m & (s.noise(3, 3, 1, seed=seed) > .72) & (s.Y.astype(int) % 5 < 2), hexc('ffb060'), .25)
    s.fill(m & (s.X > x + lean * .5 + w * .7), s.C('b3'), .5)
    return m

def ny78_city(s, seed, torn=True):
    s.sky(horizon=70, cloud_y=(16, 34))
    if torn:
        gate_tear(s, 215, 12, 86, 11, seed, .9, falls=False)
        r = np.random.default_rng(seed)
        for _ in range(230):  # 쏟아지는 떼
            t = r.random(); x = 215 + r.normal(0, 40 + 60 * t); y = 14 + t * 46
            s.fill(s.line([(x - 2, y - 1), (x, y), (x + 2, y - 1)]), hexc('140a10'), .85, lit=False)
    else:
        s.glowfill(s.line([(20, 16), (110, 11), (205, 14), (300, 9), (396, 15)]), hexc('ffffff'), 1.0)  # 꿰맨 자국
        for x in range(24, 396, 9): s.fill(s.rect(x, 9, x + 1, 19), hexc('fbfbfa'), .8, lit=False)
    s.skyline(72, 34, seed, .5, 'b2', .3, wins=8)
    for i, (x, w, top, lean) in enumerate(((8, 26, 14, 12), (52, 20, 30, -8), (92, 22, 24, 9), (284, 24, 20, -12), (326, 20, 34, 8), (364, 30, 12, -10))): tilted(s, x, w, top, 76, lean, 'b1', seed + i)
    s.ground(74); s.fill(s.rect(0, 74, W, H) & (s.noise(8, 3, 2, seed=seed) > .6), hexc('1c1016'), .5)
    for i in range(5): s.fill(s.rect(150 - i * 5, 76 + i * 3, 262 + i * 5, 79 + i * 3), hexc(['8a6a62', '7a5c56'][i % 2]))  # 도서관 계단
    for x in range(160, 256, 14): s.fill(s.rect(x, 50, x + 5, 76), hexc('8a6a62')); s.fill(s.rect(x + 3, 50, x + 5, 76), hexc('5a4040'))
    s.fill(s.poly([(150, 50), (262, 50), (240, 41), (190, 44)]), hexc('7a5c56'))
    for x, sg in ((132, 1), (280, -1)):  # 돌사자
        s.fill(s.rect(x - 9, 84, x + 9, 91), hexc('5a4644')); s.fill(s.poly([(x - 8, 84), (x - 7 , 77), (x + 6, 77), (x + 8, 84)]), hexc('a08a80')); s.fill(s.disc(x + sg * 6, 74, 4), hexc('a08a80')); s.fill(s.disc(x + sg * 7, 74, 1), hexc('4a3634'))

@scene
def ny78_ruin():
    s = Scene('ny78red', 3041); ny78_city(s, 3041)
    s.people([(184, 90, 1.2), (196, 91, 1.2), (222, 91, 1.2), (234, 90, 1.2)], col='1a1014')
    s.people([(208, 95, 1.7)], col='2a1a18'); s.fill(s.line([(203, 82), (190, 77)]) | s.line([(213, 82), (226, 77)]), hexc('2a1a18'))  # 앞을 막은 팔
    s.glowfill(s.disc(190, 75, 2), hexc('ffe8a0'), 1.8); s.lamps.append((190, 75, 60, hexc('ffd070'), 1.0))  # 촛불만 한 태양
    return s

@scene
def ny78_sewn():
    s = Scene('ny78red', 3051); s.t = dict(s.t, amb=.82); ny78_city(s, 3051, torn=False)
    s.people([(182, 88, 1.2), (194, 89, 1.2), (224, 89, 1.2), (236, 88, 1.2)], col='1a1014')
    s.people([(262, 92, 1.3)], col='2a1a18')  # 돌사자에 기댄 사람
    s.people([(196, 99, 1.8), (218, 99, 1.8)], col='0e0a10')
    return s

@scene
def ny78_rift():
    s = Scene('ny78red', 3061); s.t = dict(s.t, amb=.6); ny78_city(s, 3051, torn=False)
    for k in range(5): s.fill(s.poly([(203 + k, 12), (207 - k * .4, 12), (226 - k * 3, 92), (184 + k * 3, 92)]), hexc('ffe8e0'), .09, lit=False)  # 한 줄 내려온 하얀 빛
    s.glowfill(s.disc(205, 13, 3), hexc('ffffff'), 1.8); s.lamps.append((205, 20, 70, hexc('f0f4ff'), .8))
    b = s.poly([(196, 82), (199, 58), (196, 52), (214, 52), (211, 58), (214, 82)]); s.fill(b, hexc('5a6070'), lit=False); s.fill(b & (s.X > 205), hexc('3e4454'), lit=False); s.fill(s.line([(205, 54), (205, 82)]), hexc('2a2e3a'), lit=False)  # 빛 속의 그림자
    s.fill(s.disc(205, 46, 5), hexc('c8a890'), lit=False); s.fill(s.disc(205, 46, 5) & (s.X < 205), hexc('fbfbfa'), lit=False); s.fill(s.disc(205, 43, 5) & (s.Y < 43), hexc('26262c'), lit=False)
    s.glowfill(s.rect(207, 46, 208, 47), hexc('6ae08a'), 1.0)
    s.people([(170, 99, 1.8), (240, 99, 1.8)], col='0e0a10')
    return s

@scene
def ny_morning():
    s = Scene('nymorning', 3071); s.indoor = True; s.sky(horizon=70, cloud_y=(18, 34))
    s.glowfill(s.disc(300, 42, 6), hexc('fff4d0'), 1.6)
    s.skyline(74, 42, 3071, .55, 'b2', .35, wins=30); s.fill(s.rect(0, 74, W, 80), s.vgrad([(74, hexc('e0a870')), (80, hexc('b88460'))]), lit=False)  # 구리색 강
    s.skyline(84, 62, 3072, .25, 'b1', .3, wins=60)
    r = np.random.default_rng(3071)
    for _ in range(70): x, y = r.integers(0, W), r.integers(80, 88); s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('ffffff'), .9)  # 손전등
    s.fill(s.rect(0, 88, W, H), hexc('4a423e')); s.fill(s.rect(0, 87, W, 88), hexc('8a7a70')); s.fill(s.rect(0, 0, W, 4), hexc('4a423e'))
    for x in (0, 100, 202, 304, 406): s.fill(s.rect(x, 0, x + 4, 88), hexc('4a423e'))
    s.fill(s.rect(12, 50, 36, 92), hexc('b03a3a')); s.fill(s.rect(15, 54, 33, 74), hexc('ffe8c0')); s.fill(s.rect(15, 54, 33, 74) & (s.X.astype(int) % 5 < 3) & (s.Y.astype(int) % 7 < 5), hexc('5a90c0'), .8)  # 자판기
    s.fill(s.rect(150, 90, 262, 94), hexc('8a6a50')); s.fill(s.rect(156, 94, 160, H) | s.rect(252, 94, 256, H), hexc('2a2422'))
    s.people([(190, 94, 1.7), (222, 94, 1.7)], col='1c1820')
    return s

@scene
def war_world():
    s = war_room(); scr = s.rect(60, 12, 350, 60); s.fill(scr, hexc('0c1830'), lit=False)
    land = s.noise(16, 9, 2, seed=77) > .55; s.fill(scr & land, hexc('1e3a5a'), .9, lit=False)  # 세계 지도
    for i, (x, y) in enumerate(((110, 30), (268, 32), (284, 28), (210, 24), (300, 50), (196, 36), (190, 46), (164, 24))):
        s.fill(s.disc(x, y, 2.4), hexc('ffffff' if i == 2 else 'ff4a30'), lit=False)
        for k in range(3): s.fill(s.rect(x + 5, y - 3 + k * 2, x + 15, y - 2 + k * 2), hexc('a8c8f0'), .8, lit=False)  # 이름표
    return s

# ===== 11장 · 거짓 100층 회랑 =====
def stitch(s, pts, col='ffffff', n=4, w=5):
    """꿰맨 자국: 솔기 한 줄과 가로땀"""
    s.fill(s.line(pts), hexc('8a8680'), .8, lit=False)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = max(1, int(np.hypot(x1 - x0, y1 - y0) / n)); nx, ny = -(y1 - y0), (x1 - x0); d = np.hypot(nx, ny) or 1
        for k in range(L):
            t = (k + .5) / L; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; j = w * .5 * (1 + .4 * np.sin(k * 2.3))
            s.fill(s.line([(x - nx / d * j, y - ny / d * j), (x + nx / d * j, y + ny / d * j)]), hexc(col), lit=False)

def white_lid(s, y=14, seed=1):
    """천장이 있어야 할 자리: 그냥 하얗다"""
    edge = y + (s.noise(18, 3, 2, seed=seed) - .5) * 12
    s.fill(s.Y < edge, hexc('fbfaf8'), lit=False); s.fill((s.Y >= edge) & (s.Y < edge + 2), hexc('ffffff'), .6, lit=False)

@scene
def mapo_dawn():
    s = Scene('greydawn', 3111); s.room(bx0=96, bx1=316, by0=8, by1=70, windows=0)
    s.window(120, 18, 166, 48, 'rect')
    s.fill(s.rect(190, 40, 312, 70), hexc('b8b0a4')); s.fill(s.rect(188, 38, 314, 42), hexc('e4ded4'))  # 조리대
    for x in (194, 224, 254, 284): s.fill(s.rect(x, 45, x + 26, 68), hexc('cfc6b8')); s.fill(s.rect(x + 11, 48, x + 15, 49), hexc('7a7064'))
    s.fill(s.rect(190, 12, 280, 26), hexc('cfc6b8')); s.fill(s.rect(234, 12, 235, 26), hexc('9a9084'))
    s.fill(s.rect(286, 10, 314, 70), hexc('e8eaec')); s.fill(s.rect(286, 30, 314, 31), hexc('a8acb2')); s.glowfill(s.rect(289, 33, 311, 67), hexc('ffe8b0'), .7); s.lamps.append((300, 50, 60, hexc('ffe0a0'), .9))  # 열린 냉장고
    for y in (42, 54): s.fill(s.rect(289, y, 311, y + 1), hexc('c8b890'), lit=False)
    for x, c in ((292, '6a9a4a'), (299, 'f4f0e4'), (305, 'e8b060')): s.fill(s.rect(x, 37, x + 5, 42), hexc(c), lit=False)
    s.glowfill(s.rect(212, 37, 226, 38), hexc('5a9aff'), .9); s.fill(s.rect(210, 29, 228, 37), hexc('6a6e76')); steam(s, 219, 25, 5, .5)  # 냄비
    s.fill(s.poly([(20, 98), (26, 74), (92, 74), (104, 98)]), hexc('22242a')); s.fill(s.poly([(24, 76), (28, 58), (90, 58), (94, 76)]), hexc('2c2f36'))  # 3인용 검은 소파
    for x in (48, 70): s.fill(s.rect(x, 60, x + 1, 90), hexc('14161a'))
    s.fill(s.rect(140, 78, 212, 82), hexc('a8845e')); s.fill(s.rect(146, 82, 150, 98) | s.rect(202, 82, 206, 98), hexc('7a5c40')); s.fill(s.rect(160, 74, 172, 78), hexc('3a4256')); s.fill(s.rect(182, 76, 194, 78), hexc('f4f2ea'))  # 식탁 위 가방과 종이
    s.people([(238, 78, 2.0)], col='2a3040')
    return s

@scene
def dorm_dawn():
    s = Scene('greydawn', 3121); s.room(bx0=112, bx1=300, by0=10, by1=70, windows=0)
    s.window(136, 18, 182, 50, 'rect')
    ring = np.abs(np.hypot((s.X - 160) / 14, (s.Y - 28) / 5) - 1) < .16; s.fill(ring, hexc('ffffff'), .9, lit=False)  # 창밖의 흰 고리
    s.fill(s.rect(216, 20, 280, 50), hexc('14161c')); s.glowfill(s.rect(218, 22, 278, 48), hexc('6a8ab0'), .6)
    for i, x in enumerate((224, 252)): s.fill(s.rect(x, 27, x + 18, 43), hexc('dfe4ea'), lit=False); s.fill(s.disc(x + 9, 33, 3.4), hexc('c8a88e'), lit=False); s.fill(s.disc(x + 9, 31, 3.4) & (s.Y < 31), hexc(['1a1a1e', '6a4630'][i]), lit=False); s.fill(s.rect(x + 4, 37, x + 14, 43), hexc(['4a5a7a', '1a1a20'][i]), lit=False)
    s.lamps.append((248, 40, 70, hexc('9ab8e0'), .7))
    s.fill(s.poly([(60, 98), (92, 80), (200, 80), (190, 98)]), hexc('e4e6ea')); s.fill(s.poly([(60, 98), (190, 98), (190, H), (60, H)]), hexc('b4b8c0')); s.fill(s.poly([(92, 80), (118, 80), (104, 88), (80, 88)]), hexc('ffffff'))  # 매트리스
    s.people([(158, 76, 2.0)], col='16161c')
    return s

@scene
def fold_plaza():
    s = Scene('greydawn', 3131); s.sky(horizon=66, cloud_y=(14, 34))
    s.skyline(68, 44, 3131, .55, 'b2', .15, wins=26)
    ring = np.abs(np.hypot((s.X - 205) / 96, (s.Y - 13) / 8) - 1) < .07; s.glowfill(ring, hexc('ffffff'), .9)
    white_tower(s, 205, 30, -4, 78, .6)
    s.fill(s.rect(0, 74, W, H), hexc('8e949c')); s.fill(s.rect(0, 74, W, H) & (((s.X + s.Y * 3).astype(int) % 26) < 1), hexc('7c828c'))
    for k, c in enumerate(('dfe6f2', 'c4d0e6', 'a8b8da', 'fdfdff')):  # 접힌 문
        s.fill(s.poly([(190 + k * 4, 78), (194 + k * 4, 44 + k * 3), (220 - k * 4, 40 + k * 3), (222 - k * 4, 78)]), hexc(c), lit=False)
    s.glowfill(s.poly([(203, 78), (205, 54), (208, 54), (210, 78)]), hexc('ffffff'), 1.2); s.lamps.append((206, 60, 60, hexc('eaf0ff'), .8))
    s.people([(x, 75 + (i % 3), .95) for i, x in enumerate(list(range(12, 150, 8)) + list(range(262, 404, 8)))], col='3e4654')
    s.fill(s.rect(20, 84, 390, 85), hexc('f4f4f4'))  # 분필 선
    s.people([(158, 84, 1.45), (180, 83, 1.45), (240, 84, 1.7)], col='2c3444')
    s.fill(s.line([(158, 74), (170, 68)]), hexc('1a1e28'))  # 총신
    s.people([(198, 98, 1.9), (222, 98, 1.9)], col='141822')
    return s

@scene
def corr_seam():
    s = Scene('corrwhite', 3141); s.sky(horizon=60, clouds=False)
    a = s.X + (s.noise(14, 8, 2, seed=3141) - .5) * 26
    paper, red, brick = a < 150, (a >= 150) & (a < 262), a >= 262
    s.fill((s.Y > 58) & paper, hexc('ece8e0')); s.fill((s.Y > 58) & red, hexc('a85034')); s.fill((s.Y > 58) & brick, hexc('6a706c'))
    s.fill((s.Y > 58) & red & (s.noise(5, 2, 2, seed=5) > .6), hexc('8a3c26'), .8)
    s.fill((s.Y > 58) & brick & (((s.Y.astype(int) % 5) == 0) | (((s.X.astype(int) + (s.Y.astype(int) // 5) * 7) % 14) == 0)), hexc('4e5450'), .8)  # 젖은 돌바닥
    for i, x in enumerate((26, 66, 112)): paper_tree(s, x, 72 + i * 3, 46 - i * 4, 3140 + i)
    s.fill(red & (s.Y > 40) & (s.Y <= 58), hexc('d88a68'), .75); s.fill(s.poly([(176, 58), (196, 47), (222, 50), (246, 58)]) & red, hexc('b8603e'))
    w = s.poly([(292, 78), (300, 18), (W, 6), (W, 92)]); s.fill(w, hexc('6e5648')); s.fill(w & (((s.Y.astype(int) % 6) == 0) | (((s.X.astype(int) + (s.Y.astype(int) // 6) * 9) % 18) == 0)), hexc('4a3a32'), .8)  # 젖은 벽돌
    s.fill(w & (s.noise(6, 5, 2, seed=8) > .66), hexc('5a7a4a'), .6); s.fill(s.rect(340, 34, 364, 60), hexc('ffd890')); s.glowfill(s.rect(342, 36, 362, 58), hexc('ffd078'), .6); s.fill(s.rect(351, 34, 353, 60) | s.rect(340, 46, 364, 48), hexc('3a2e28'))
    white_lid(s, 14, 3141)
    stitch(s, [(152, 58), (146, 72), (156, 86), (148, H)]); stitch(s, [(262, 58), (268, 72), (258, 86), (266, H)]); stitch(s, [(296, 20), (293, 48), (290, 78)])
    s.people([(192, 98, 1.9), (218, 98, 1.9)], col='16181f')
    return s

@scene
def corr_congo():
    s = Scene('corrred', 3151); s.sky(horizon=62, cloud_y=(26, 46))
    s.fill(s.poly([(0, 64), (60, 52), (150, 58), (250, 50), (340, 57), (W, 50), (W, 66), (0, 66)]), hexc('8a4028'))
    s.ground(62)
    n = 0
    for row, (y, k, cnt) in enumerate(((66, .8, 14), (72, 1.0, 13), (79, 1.25, 13), (88, 1.6, 12))):  # 돌무더기 쉰둘
        for i in range(cnt):
            x = 205 + (i - (cnt - 1) / 2) * (24 + row * 4.4); n += 1
            for j, (ww, hh) in enumerate(((4.2, 2.2), (3.2, 2.0), (2.0, 1.7))): s.fill((((s.X - x) / (ww * k)) ** 2 + ((s.Y - (y - j * 2.4 * k)) / (hh * k)) ** 2) < 1, hexc(['7a5c50', '94766a', 'b89c8c'][j]))
            s.fill(s.poly([(x + 3 * k, y + 1), (x + 12 * k, y + 2.4 * k), (x + 3 * k, y + 2.6 * k)]), hexc('5a2616'), .7)
    t = s.poly([(18, 74), (18, 58), (56, 56), (60, 74)]); s.fill(t, hexc('5e4a3e')); s.fill(s.poly([(60, 74), (58, 62), (74, 62), (80, 74)]), hexc('6e5648')); s.fill(t & (s.noise(4, 3, 2, seed=9) > .55), hexc('9a5030'), .8)  # 누운 트럭
    for x in (26, 50, 70): s.fill(s.disc(x, 56, 4), hexc('2e2420')); s.fill(s.disc(x, 56, 1.6), hexc('7a6a60'))
    s.people([(286, 57, 1.35)], col='3a1a12'); s.glowfill(s.disc(286.5, 45.8, .7), hexc('ffd040'), .9)  # 언덕 위의 사람
    white_lid(s, 12, 3151)
    s.people([(180, 99, 1.9), (206, 99, 1.9)], col='1c0e0c')
    return s

@scene
def corr_landing():
    s = Scene('corrwhite', 3161); s.sky(horizon=90, clouds=False)
    for k in range(9): y = 40 - k * 5; s.fill(s.rect(250 + k * 12, y, W, y + 5), hexc('f2f0ea')); s.fill(s.rect(250 + k * 12, y + 4, W, y + 5), hexc('b8b5ae'))  # 위로 가는 계단
    s.fill(s.rect(238, 44, W, 60), hexc('e2dfd8'))
    s.fill(s.rect(0, 60, W, H), hexc('e8e5de')); s.fill(s.rect(0, 60, W, 61), hexc('b4b1aa'))
    for y in (68, 77, 88): s.fill(s.rect(0, y, W, y + 1), hexc('cfccc4'))
    s.fill(s.rect(0, 40, 238, 43), hexc('d4d1ca')); s.fill(s.rect(0, 43, 238, 44), hexc('9c9992'))  # 난간
    for x in range(6, 238, 13): s.fill(s.rect(x, 44, x + 3, 60), hexc('c8c5be')); s.fill(s.rect(x + 2, 44, x + 3, 60), hexc('a4a19a'))
    r = np.random.default_rng(3161)
    for k in range(27):  # 빈 실패 스물일곱
        x = 300 + (k % 9) * 9 + r.integers(-1, 2); y = 70 + (k // 9) * 5
        s.fill(s.rect(x, y - 4, x + 4, y), hexc('c09868')); s.fill(s.rect(x - 1, y - 5, x + 5, y - 4) | s.rect(x - 1, y - 1, x + 5, y), hexc('8a6440'))
    s.fill(s.rect(282, 66, 289, 70), hexc('5a7a9a')); s.fill(s.rect(289, 67, 291, 69), hexc('5a7a9a'))  # 찻잔
    s.fill(s.line([(150, H), (120, 84), (60, 72), (0, 66)]), hexc('a8b4c8')); s.glowfill(s.line([(150, H), (120, 84), (60, 72), (0, 66)]), hexc('dce6f8'), .5)  # 은색 실
    s.people([(158, 88, 2.0), (190, 88, 2.0)], col='1a1c24'); s.fill(s.rect(170, 84, 176, 88), hexc('5a6a5a')); steam(s, 173, 80, 4, .5)
    return s

@scene
def corr_dublin():
    s = Scene('corrdublin', 3171); s.sky(horizon=58, cloud_y=(22, 40))
    s.skyline(60, 40, 3171, .45, 'b2', .3, wins=16)
    doors = ('b03a34', '2f5f8a', '3a7a56', 'd8a83c')
    for i, x in enumerate((0, 50, 100)):  # 왼쪽 가게들
        s.fill(s.rect(x, 18 + i * 4, x + 49, 76 - i * 2), hexc(['8a5a48', 'a89a84', '7a4e42'][i])); s.fill(s.rect(x, 16 + i * 4, x + 49, 18 + i * 4), hexc('3e3834'))
        for wx in (x + 7, x + 28): s.fill(s.rect(wx, 25 + i * 3, wx + 11, 38 + i * 2), hexc('ffd890')); s.glowfill(s.rect(wx + 1, 26 + i * 3, wx + 10, 37 + i * 2), hexc('ffd078'), .5); s.fill(s.rect(wx + 5, 25 + i * 3, wx + 6, 38 + i * 2), hexc('3a2e28'))
        s.fill(s.rect(x + 30, 50 - i, x + 41, 76 - i * 2), hexc(doors[i])); s.fill(s.rect(x + 4, 50 - i, x + 26, 68 - i * 2), hexc('ffe8b8')); s.glowfill(s.rect(x + 5, 51 - i, x + 25, 67 - i * 2), hexc('ffd890'), .5)
        s.fill(s.rect(x + 2, 45 - i, x + 44, 49 - i), hexc(doors[(i + 1) % 4]))
    for k in range(4): s.fill(s.disc(9 + k * 5, 64, 2), hexc('b87a40'))  # 빵
    s.fill(s.rect(290, 14, W, 74), hexc('b4aea0')); s.fill(s.poly([(286, 14), (W, 14), (W, 4), (350, 0)]), hexc('8e897c'))  # 시청
    for x in range(298, W, 18): s.fill(s.rect(x, 18, x + 6, 74), hexc('d0cabc')); s.fill(s.rect(x + 4, 18, x + 6, 74), hexc('8e897c'))
    s.fill(s.rect(0, 74, W, H), hexc('5e6462')); s.fill(s.rect(0, 74, W, H) & (((s.Y.astype(int) % 5) == 0) | (((s.X.astype(int) + (s.Y.astype(int) // 5) * 8) % 16) == 0)), hexc('4a504e'), .7)
    for y in (80, 86): s.fill(s.rect(0, y, W, y + 1), hexc('a8b0b0'), .8)  # 전차 선로
    s.fill(s.rect(196, 34, 274, 37), hexc('2e4a40')); s.fill(s.rect(200, 37, 203, 76) | s.rect(268, 37, 271, 76), hexc('2e4a40')); s.fill(s.rect(203, 38, 268, 70), hexc('b8ccc8'), .35)  # 정류장
    s.fill(s.rect(216, 39, 256, 48), hexc('101418'), lit=False)
    for k in range(9): s.glowfill(s.rect(219 + k * 4, 42, 221 + k * 4, 45), hexc('ff9a30'), 1.1)  # 2007년에 없던 전광판
    s.lamps.append((236, 44, 34, hexc('ffa040'), .8))
    for x, y, c in ((172, 84, 'a83a34'), (240, 78, '2f5f8a'), (300, 82, '3a3a40'), (328, 88, 'd8a83c')):  # 우산
        s.people([(x, y, 1.4)], col='2a2e30'); s.fill(s.poly([(x - 8, y - 12), (x, y - 18), (x + 8, y - 12)]), hexc(c))
    s.people([(140, 90, 1.0)], col='4a4a50'); s.fill(s.rect(138, 87, 143, 90), hexc('f0c830')); s.fill((((s.X - 141) / 9) ** 2 + ((s.Y - 91) / 2) ** 2) < 1, hexc('a8b8b8'), .7)  # 노란 장화
    white_lid(s, 7, 3171)
    s.people([(192, 100, 1.9), (218, 100, 1.9)], col='14181a')
    return s

@scene
def corr_shelter():
    s = Scene('corrdublin', 3181); s.t = dict(s.t, amb=.66); s.room(bx0=104, bx1=308, by0=6, by1=64, windows=0, floor_kind='tiles')
    for x in (150, 205, 262): s.fill(s.rect(x, 0, x + 1, 14), hexc('2a2622')); s.fill(s.rect(x - 3, 14, x + 4, 20), hexc('6a5a40')); s.glowfill(s.rect(x - 2, 15, x + 3, 19), hexc('ffc860'), 1.3); s.lamps.append((x, 18, 70, hexc('ffb860'), .9))
    r = np.random.default_rng(3181)
    for row, (y, k) in enumerate(((66, 1.1), (73, 1.35), (82, 1.6))):  # 담요를 두른 사람들
        for i in range(17 - row * 2):
            x = 40 + i * (22 + row * 2.6) + r.integers(-4, 5)
            if abs(x - 205) < 26 + row * 12: continue
            c = ['5a4a42', '4a5650', '6a5a4a', '3e4448', '7a6450'][r.integers(0, 5)]
            s.fill(s.poly([(x - 5 * k, y + 4), (x - 3.4 * k, y - 4 * k), (x + 3.4 * k, y - 4 * k), (x + 5 * k, y + 4)]), hexc(c)); s.fill(s.disc(x, y - 5.6 * k, 1.9 * k), hexc('c8a488')); s.fill(s.disc(x, y - 6.4 * k, 1.9 * k) & (s.Y < y - 6 * k), hexc(['3a2a20', '6a4630', '8a7a6a'][r.integers(0, 3)]))
    s.fill(s.rect(196, 26, 208, 41), hexc('f8f6f0')); s.fill(s.rect(198, 29, 206, 30) | s.rect(198, 32, 206, 33) | s.rect(198, 35, 204, 36), hexc('8a8680'))  # 대피 안내문
    x = 202; s.fill(s.poly([(x - 8, 72), (x - 5, 54), (x + 5, 54), (x + 8, 72)]), hexc('4a5a4e')); s.fill(s.disc(x, 50, 3.4), hexc('d8b498')); s.fill(s.disc(x, 48.4, 3.6) & (s.Y < 49), hexc('26262c')); s.fill(s.rect(x - 2, 50, x - 1, 51) | s.rect(x + 1, 50, x + 2, 51), hexc('3a8a5a'), lit=False)  # 젊은 남자
    s.fill(s.poly([(x - 9, 72), (x - 7, 67), (x + 8, 67), (x + 10, 72)]), hexc('a8644a')); s.fill(s.disc(x - 8, 67, 2.4), hexc('d8b498')); s.fill(s.disc(x - 8, 66, 2.5) & (s.Y < 66), hexc('8a5030')); s.fill(s.rect(x + 9, 68, x + 14, 72), hexc('f0c830'))  # 잠든 아이, 노란 장화
    s.fill(s.poly([(x + 13, 72), (x + 15, 56), (x + 23, 56), (x + 26, 72)]), hexc('6a4a5a')); s.fill(s.disc(x + 18, 52, 3), hexc('d8b498')); s.fill(s.disc(x + 18, 51, 3.4) & ((s.Y < 51) | (s.X > x + 19)), hexc('7a3a26')); s.fill(s.line([(x + 14, 61), (x + 7, 60)]), hexc('f0f0f0'), .9)  # 바늘과 실
    s.fill(s.rect(150, 74, 176, 77), hexc('7a5c40')); s.fill(s.rect(153, 77, 155, 90) | s.rect(171, 77, 173, 90), hexc('5a4430')); s.fill(s.rect(157, 69, 169, 74), hexc('18181c')); s.fill(s.rect(155, 67, 171, 69), hexc('18181c'))  # 울리는 전화기
    for k in (6, 10): s.fill((np.abs(np.hypot(s.X - 163, s.Y - 68) - k) < .6) & (s.Y < 66), hexc('ffffff'), .8, lit=False)
    s.people([(190, 100, 1.8), (240, 100, 1.8)], col='0c0e10')
    return s

@scene
def corr_office():
    s = Scene('greydawn', 3191); s.t = dict(s.t, sky=[(0, 'f0b070'), (40, 'f8c888'), (70, 'ffdca8'), (90, 'ffe8c4')], wall='f0dcc0', wall2='dcc0a0', floor='b08a68', ceil='f6e8d4', trim='9a7452', amb=.96, ambc=(1.04, .98, .9))
    s.room(bx0=90, bx1=322, by0=8, by1=62, windows=4, win_y=(14, 46), win_kind='rect')
    s.fill(s.poly([(110, 62), (300, 62), (360, H), (40, H)]), hexc('ffd890'), .28, lit=False)  # 긴 저녁 해
    s.fill(s.disc(206, 15, 6.5), hexc('ffffff')); s.fill(np.abs(np.hypot(s.X - 206, s.Y - 15) - 6.5) < .8, hexc('5a4a3a')); s.fill(s.rect(206, 10, 207, 20), hexc('2a2420'))  # 여섯 시 정각
    for x, y, k in ((60, 78, 1.5), (300, 78, 1.5), (180, 82, 1.9)):
        s.fill(s.rect(x, y, x + 34 * k, y + 3), hexc('c8a078')); s.fill(s.rect(x, y + 3, x + 34 * k, y + 12), hexc('9a7450'))
        s.fill(s.rect(x + 6 * k, y - 9 * k, x + 18 * k, y - 1), hexc('4a4a50')); s.fill(s.rect(x + 7 * k, y - 8 * k, x + 17 * k, y - 2), hexc('e8eef4'))
        s.fill(s.rect(x + 25 * k, y - 3, x + 29 * k, y), hexc('b86a4a')); s.fill(s.disc(x + 27 * k, y - 6, 3 * k * .8), hexc('5a9a5a'))
    s.fill(s.rect(212, 74, 226, 82), hexc('3a4256')); s.fill(s.line([(215, 74), (217, 70), (221, 70), (223, 74)]), hexc('2a3042'))  # 싸 놓은 가방
    s.people([(368, 90, 1.9)], col='7a5a44'); s.fill(s.line([(368, 78), (377, 68)]), hexc('7a5a44'))  # 손 흔드는 사람
    s.people([(160, 100, 2.0)], col='2a2a34')
    for y in (20, 30, 40): s.fill(s.rect(4, y, 60, y + 6), hexc('1d2540'), .85, lit=False); s.fill(s.rect(4, y, 6, y + 6), hexc('e2574c'), lit=False); s.fill(s.rect(9, y + 2, 50, y + 4), hexc('e8ecf8'), .9, lit=False)  # 떠 있는 알림
    return s

@scene
def corr_quiet():
    s = Scene('corrwhite', 3201); s.t = dict(s.t, wall='f4e8dc', wall2='e0d2c4', floor='c8a888', ceil='fbf6ee', trim='c0a088', sky=[(0, 'bfe0f4'), (40, 'd8ecf8'), (70, 'f0f8f4'), (90, 'fff8e8')])
    s.room(bx0=104, bx1=308, by0=8, by1=68, windows=0)
    s.window(180, 16, 232, 48, 'rect', city=False)
    for sg, x in ((-1, 176), (1, 236)): s.fill(s.poly([(x, 13), (x - sg * 14, 13), (x - sg * 8, 52), (x + sg * 3, 52)]), hexc('f4c0b0'), .92)  # 커튼
    for x, y, c in ((122, 20, 'e05a4a'), (138, 24, '4a90d0'), (126, 38, 'f0c040'), (268, 22, '5ab06a'), (284, 30, 'e08ab0')): s.fill(s.rect(x, y, x + 12, y + 10), hexc('ffffff')); s.fill(s.disc(x + 6, y + 5, 3), hexc(c)); s.fill(s.rect(x + 2, y + 8, x + 10, y + 9), hexc('6ab05a'))  # 크레파스 그림
    s.fill(s.rect(116, 58, 180, 76), hexc('f0f4f8')); s.fill(s.rect(116, 64, 180, 78), hexc('8ab4d8')); s.fill(s.rect(114, 48, 118, 82), hexc('b8906a')); s.fill(s.rect(120, 55, 134, 61), hexc('ffffff'))  # 낮은 침대
    s.fill(s.rect(250, 62, 296, 65), hexc('b8906a')); s.fill(s.rect(253, 65, 256, 84) | s.rect(290, 65, 293, 84), hexc('9a7450')); s.fill((((s.X - 270) / 7) ** 2 + ((s.Y - 60.5) / 1.8) ** 2) < 1, hexc('8a5a48')); s.fill(s.rect(277, 60, 285, 61), hexc('8a5a48'))  # 엎어진 손거울
    r = np.random.default_rng(3201)
    for _ in range(16): x, y = r.integers(60, 350), r.integers(1, 7); s.glowfill(s.rect(x, y, x + 2, y + 1), hexc('fff0a0'), .8)  # 별 스티커
    s.people([(214, 100, 2.0)], col='16161c')
    for y in (18, 28, 38): s.fill(s.rect(348, y, 404, y + 6), hexc('1d2540'), .85, lit=False); s.fill(s.rect(348, y, 350, y + 6), hexc('e2574c'), lit=False); s.fill(s.rect(353, y + 2, 394, y + 4), hexc('e8ecf8'), .9, lit=False)
    return s

def stairs_up(s, cx=205, y0=H, y1=44, w0=170, w1=54, n=13):
    for k in range(n):
        t0, t1 = k / n, (k + 1) / n; yb = y0 - (y0 - y1) * (1 - (1 - t0) ** 1.35); yt = y0 - (y0 - y1) * (1 - (1 - t1) ** 1.35); w = w0 + (w1 - w0) * t0
        s.fill(s.rect(cx - w, yt, cx + w, yb), hexc('f0eee8')); s.fill(s.rect(cx - w, yt, cx + w, yt + max(1, (yb - yt) * .35)), hexc('fbfaf6')); s.fill(s.rect(cx - w, yb - 1, cx + w, yb), hexc('b0ada6'))

@scene
def corr_stairs():
    s = Scene('corrwhite', 3211); s.sky(horizon=90, clouds=False); page_sky(s, 40, 3211, .12)
    s.fill(s.rect(0, 62, W, H), hexc('dcd9d2')); stairs_up(s, y1=26)
    s.fill(s.poly([(196, 71), (201, 63), (212, 62), (217, 70), (209, 74)]), hexc('ffffff'), lit=False); s.fill(s.line([(196, 71), (201, 63), (212, 62), (217, 70), (209, 74), (196, 71)]), hexc('8a8680'), lit=False); s.glowfill(s.poly([(199, 70), (203, 65), (211, 64), (214, 69), (208, 72)]), hexc('ffffff'), 1.0)  # 찢긴 칸
    for i, x in enumerate((22, 58, 352, 390, 96, 316)): paper_tree(s, x, 98 - i * 5, 62 - i * 6, 3212 + i)
    s.people([(168, 96, 1.8), (246, 95, 1.8)], col='1a1c24')
    return s

@scene
def corr_summit():
    s = Scene('corrwhite', 3221); s.sky(horizon=90, clouds=False)
    for k in range(9):  # 숨 쉬는 하얀 벽
        m = np.abs(np.hypot((s.X - 205) / (30 + k * 21), (s.Y - 34) / (11 + k * 6.4)) - 1) < .018 + .004 * k; s.fill(m, hexc('b8b8c0'), .55 - k * .05, lit=False)
    s.glowfill(np.hypot((s.X - 205) / 46, (s.Y - 34) / 18) < 1, hexc('ffffff'), .5)
    s.fill(s.rect(0, 70, W, H), hexc('dcd9d2')); s.fill(s.poly([(96, 74), (314, 74), (350, 90), (60, 90)]), hexc('f4f2ec')); s.fill(s.rect(60, 90, 350, 93), hexc('b0ada6')); s.fill(s.rect(40, 93, 370, H), hexc('e8e6e0'))
    s.fill(s.rect(230, 58, 232, 84) | s.rect(230, 72, 246, 74) | s.rect(244, 72, 246, 84) | s.rect(230, 60, 233, 63), hexc('7a5638')); s.fill(s.rect(230, 58, 246, 60), hexc('7a5638'), .0)  # 나무 의자
    s.fill(s.poly([(230, 58), (233, 58), (233, 74), (230, 74)]), hexc('8a6444'))
    x = 212; s.fill(s.poly([(x - 9, 84), (x - 6, 60), (x - 8, 54), (x + 8, 54), (x + 6, 60), (x + 9, 84)]), hexc('3e4a44')); s.fill(s.poly([(x, 54), (x + 8, 54), (x + 6, 60), (x + 9, 84), (x, 84)]), hexc('2e3834'))  # 외투
    s.fill(s.disc(x, 48.5, 4.6), hexc('d0ac90')); s.fill(s.disc(x, 48.5, 4.6) & (s.X < x), hexc('f4f0ec')); s.fill(s.disc(x, 46.5, 5) & (s.Y < 46), hexc('26262c')); s.fill(s.rect(x - 3, 48, x - 1, 49), hexc('3a9a5a'), lit=False); s.fill(s.rect(x + 1, 48, x + 3, 49), hexc('3a9a5a'), lit=False); s.fill(s.rect(x - 2, 49, x - 1, 53), hexc('7ab8e0'), lit=False)
    s.fill((((s.X - 190) / 6) ** 2 + ((s.Y - 86) / 2) ** 2) < 1, hexc('ffffff')); s.fill((((s.X - 190) / 6) ** 2 + ((s.Y - 86) / 2) ** 2 < 1) & (s.Y > 86), hexc('a8a59e')); s.fill(s.rect(188, 85, 190, 86), hexc('3a3a3e'))  # 바닥의 종이 가면
    for i, xx in enumerate((26, 372, 66, 338)): paper_tree(s, xx, 98 - i * 5, 60 - i * 6, 3222 + i)
    s.people([(168, 100, 1.9), (250, 100, 1.9)], col='1a1c24')
    return s

@scene
def corr_erased():
    s = Scene('corrwhite', 3231); s.t = dict(s.t, amb=.9); s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('c8ccd6')), (50, hexc('dcdfe6')), (H, hexc('eceef2'))]))
    ang = np.arctan2((s.Y - 34) * 2.6, s.X - 205); rad = np.hypot(s.X - 205, (s.Y - 34) * 2.6)
    sw = np.sin(ang * 3 + rad * .085); s.fill(sw > .25, hexc('f8f9fc'), .9, lit=False); s.fill(sw < -.72, hexc('a4aabc'), .75, lit=False)  # 하늘을 덮은 소용돌이
    s.fill(rad < 60, hexc('ffffff'), .75, lit=False); s.fill(rad < 34, hexc('f4f6fb'), lit=False)
    s.fill(s.rect(196, 25, 215, 43), hexc('c89a28'), lit=False); s.fill(s.rect(198, 27, 213, 41), hexc('fff8e0'), lit=False); s.fill(s.rect(201, 30, 210, 31) | s.rect(201, 34, 210, 35) | s.rect(205, 29, 206, 39) | s.rect(201, 37, 210, 38), hexc('a87818'), lit=False)  # 네모난 빛: 인장
    r = np.random.default_rng(3231)
    st = s.rect(60, 74, 350, H) & (s.noise(16, 4, 2, seed=31) > .42); s.fill(st, hexc('d4d2cc')); s.fill(st & (s.Y.astype(int) % 7 == 0), hexc('9a9892'))  # 지워지다 만 계단
    s.fill(s.rect(170, 66, 240, 71), hexc('fbfaf6')); s.fill(s.rect(170, 71, 240, 73), hexc('8e8b84'))  # 백 번째 칸
    for i, x in enumerate((40, 372)): paper_tree(s, x, 98, 50, 3232 + i); s.fill((np.abs(s.X - x) < 34) & (s.Y < 98) & (s.noise(8, 6, 2, seed=40 + i) > .5), hexc('eef0f4'), lit=False)
    s.people([(190, 99, 2.0), (220, 99, 2.0)], col='14161e')
    return s

# ---------- 12장: 새벽의 여백 / 일곱 기둥의 교차점
def vortex(s, cx=205, cy=20, k=.085, light='f8f9fe', dark='a8b0d0', core=30, squash=2.6, reach=999, arms=3):
    """이름 없는 것의 소용돌이"""
    ang = np.arctan2((s.Y - cy) * squash, s.X - cx); rad = np.hypot(s.X - cx, (s.Y - cy) * squash); sw = np.sin(ang * arms + rad * k)
    m = rad < reach + (s.noise(12, 5, 2, seed=12) - .5) * 40
    s.fill(m, hexc('dfe3f2'), lit=False); s.fill(m & (sw > .2), hexc(light), .95, lit=False); s.fill(m & (sw < -.7), hexc(dark), .8, lit=False)
    s.fill(rad < core * 1.7, hexc('ffffff'), .8, lit=False); s.fill(rad < core, hexc('ffffff'), lit=False)

def seal(s, x=205, y=30, k=1.0):
    """원초의 인장: 손잡이가 둘인 네모난 빛"""
    s.fill(s.rect(x - 9 * k, y - 8 * k, x + 10 * k, y + 9 * k), hexc('c89a28'), lit=False); s.fill(s.rect(x - 7 * k, y - 6 * k, x + 8 * k, y + 7 * k), hexc('fff8e0'), lit=False)
    for yy in (-3, 1, 4): s.fill(s.rect(x - 4 * k, y + yy * k, x + 5 * k, y + (yy + 1) * k), hexc('a87818'), lit=False)
    s.fill(s.rect(x, y - 4 * k, x + k, y + 5 * k), hexc('a87818'), lit=False)

def earth(s, y=78, night=True):
    """발밑의 지구: 휘어진 가장자리와 도시의 불"""
    cx, cy, R = 205, y + 330, 330; d = np.hypot(s.X - cx, s.Y - cy); m = d < R
    s.fill((d < R + 5) & ~m, hexc('8ab8f4'), .55, lit=False); s.fill((d < R + 2) & ~m, hexc('d8ecff'), .8, lit=False)
    s.fill(m, hexc('2a58a4'), lit=False); land = m & (s.noise(34, 7, 3, seed=77) > .54); s.fill(land, hexc('4a7a5a'), lit=False)
    s.fill(m & (s.noise(26, 4, 2, seed=78) > .64), hexc('e8f0fa'), .75, lit=False)
    if night:
        dark = m & (s.X > 215 + (s.noise(9, 9, 1, seed=3) - .5) * 26); s.fill(dark, hexc('0e1a40'), .72, lit=False)
        r = np.random.default_rng(79)
        for _ in range(150):
            x, yy = int(r.integers(216, W)), int(r.integers(int(y), H))
            if land[min(yy, H - 1), min(x, W - 1)]: s.glowfill(s.rect(x, yy, x + 1, yy + 1), hexc('ffd890'), .8)

def pillars(s, base=88, lit=True, dim=0.0, meet=(205, 26), seed=0):
    """지구에서 솟아 한 점으로 모이는 기둥 일곱과, 기둥이 없는 자리의 촛불 하나"""
    col = ['ffb060', '6ac8f0', '9ad8ff', 'e8f4ff', 'ffe08a', 'ff8a6a', '8ab0ff']
    for i, x in enumerate((26, 84, 142, 205, 268, 326, 384)):
        y0 = base + abs(x - 205) ** 2 * .0004; tx, ty = meet[0] + (x - 205) * .16, meet[1]
        m = s.poly([(x - 5, y0), (tx - 1.2, ty), (tx + 1.2, ty), (x + 5, y0)]); s.fill(m, hexc('eef0fa'), 1 - dim * .5, lit=False)
        s.fill(m & (s.X > x + (tx - x) * np.clip((y0 - s.Y) / (y0 - ty), 0, 1) + .8), hexc('b8c0de'), lit=False)
        if lit: s.glowfill(s.disc(x, y0 - 2, 2.4), hexc(col[i]), 1.1); s.lamps.append((x, y0 - 3, 26, hexc(col[i]), .6))

def duo(s, y=99, k=2.0, x=205, gap=30, col='12162a'):
    s.people([(x - gap / 2, y, k), (x + gap / 2, y, k)], col=col)

def small_tide(s, x, y, r=5):
    """테두리가 생긴 작은 하양"""
    s.lamps.append((x, y, 40, hexc('eaf0ff'), .9)); s.fill(s.disc(x, y, r + 1.2), hexc('14182c'), lit=False); s.fill(s.disc(x, y, r), hexc('ffffff'), lit=False); s.fill(s.disc(x + r * .3, y + r * .3, r * .45), hexc('dfe5f6'), lit=False)

@scene
def margin_step():
    s = Scene('margin', 3301); s.sky(horizon=60, clouds=False); vortex(s, 300, 16, reach=130, core=12, k=.12)
    s.fill(s.poly([(60, 84), (120, 74), (290, 74), (350, 84)]), hexc('ffffff')); s.fill(s.rect(60, 84, 350, 88), hexc('9aa0c0'))  # 백 번째 칸
    for i in range(5): s.fill(s.poly([(50 - i * 12, 92 + i * 3), (360 + i * 12, 92 + i * 3), (364 + i * 12, 94 + i * 3), (46 - i * 12, 94 + i * 3)]) & (s.noise(16, 4, 2, seed=33) > .4), hexc('b8bcd4'), .8)
    for i, x in enumerate((236, 252, 268, 284)): s.fill(s.rect(x, 79 - i % 2 * 2, x + 6, 81 - i % 2 * 2), hexc('7a80a8'), .8 - i * .2, lit=False)  # 지워지는 발자국
    s.fill(s.line([(198, 72), (110, 92), (40, H)]), hexc('8a94b8'), lit=False)  # 귀환 실
    duo(s, 82, 2.0, 205, 26)
    return s

@scene
def margin_plain():
    s = Scene('margin', 3311); s.sky(horizon=58, clouds=False); vortex(s, 205, 8, reach=120, core=10, k=.1)
    s.fill(s.Y > 58, hexc('f2f3fa'))
    r = np.random.default_rng(3311)
    for _ in range(46):  # 하얀 들판 위의 남은 줄들
        x, y = int(r.integers(6, W - 40)), int(r.integers(62, H - 2)); k = .5 + (y - 58) / 50; w = r.integers(8, 26) * k
        s.fill(s.rect(x, y, x + w, y + 1), hexc('8a90b4'), r.uniform(.3, .8), lit=False)
    ink = s.line([(150, 82), (190, 76), (240, 84), (286, 74)]) | s.line([(150, 83), (190, 77), (240, 85), (286, 75)]); s.fill(ink, hexc('0e1020'), lit=False)  # 지워지지 않는 검은 선
    s.fill(s.poly([(240, 86), (286, 77), (280, 84), (246, 91)]), hexc('d8a0b0'), .5, lit=False)
    rg = np.abs(np.hypot((s.X - 178) / 24, (s.Y - 88) / 6) - 1) < .1; s.glowfill(rg, hexc('9ad0ff'), .8)
    duo(s, 92, 2.0, 190, 34)
    return s

@scene
def margin_desk():
    s = Scene('margin', 3321); s.sky(horizon=62, clouds=False)
    s.fill(s.Y > 62, hexc('eff0f8'))
    s.fill(s.poly([(120, 76), (280, 76), (300, 84), (100, 84)]), hexc('9aa2ac')); s.fill(s.rect(100, 84, 300, 87), hexc('6a727e')); s.fill(s.rect(106, 87, 112, 104) | s.rect(288, 87, 294, 104) | s.rect(236, 87, 290, 100), hexc('7e8692')); s.fill(s.rect(256, 91, 270, 92), hexc('3a4048'))
    s.fill(s.poly([(164, 80), (200, 77), (236, 80), (240, 83), (200, 81), (160, 83)]), hexc('fffdf4')); s.fill(s.rect(199, 77, 201, 82), hexc('b8b4a8'))  # 펼친 책
    for i in range(3): s.fill(s.rect(170, 79 + i, 194 - i * 4, 79.6 + i), hexc('5a5e78'), .8, lit=False)
    s.fill(s.line([(214, 82), (226, 77)]), hexc('2a50b0'), lit=False)  # 볼펜
    s.fill(s.disc(140, 80, 3) & (s.Y > 78), hexc('b86a4a')); s.fill(s.disc(128, 81, 2.4) & ~s.disc(128, 81, 1.6), hexc('b09a80'), .8, lit=False)  # 컵과 커피 자국
    s.fill((s.X > 256 + (s.noise(6, 6, 2, seed=8) - .5) * 40) & (s.Y > 70) & (s.Y < 90), hexc('f6f7fc'), .75, lit=False)  # 먹어 들어오는 하양
    s.fill(s.disc(205, 30, 15), hexc('ffffff')); s.fill(np.abs(np.hypot(s.X - 205, s.Y - 30) - 15) < 1, hexc('5e628a')); s.fill(s.rect(205, 20, 206, 30) | s.rect(205, 30, 206, 40), hexc('2a2c44'), lit=False)  # 18시
    s.people([(84, 101, 2.2)], col='12162a')
    return s

@scene
def margin_edge():
    s = Scene('margin', 3331); s.sky(horizon=60, clouds=False); vortex(s, 330, 46, reach=250, core=26, squash=1.6, k=.075, arms=4)
    s.fill(s.poly([(322, 40), (336, 38), (342, 47), (334, 55), (320, 52)]), hexc('c4cae6'), lit=False); s.fill(s.poly([(325, 42), (334, 41), (338, 47), (332, 52), (323, 50)]), hexc('8a92c0'), lit=False)  # 조각만큼의 빈자리
    s.people([(120, 98, 2.4)], col='12162a'); s.lamps.append((120, 86, 20, hexc('4a50a0'), .4))
    for i in range(5): s.fill(s.line([(124, 84 - i), (200 + i * 10, 70 - i * 5), (316, 50 - i)]), hexc('ffffff'), .8, lit=False)
    s.fill(s.disc(120, 85, 2.2), hexc('05060e'), lit=False)
    s.fill(s.line([(168, 100), (176, 60), (170, 30)]), hexc('0e1020'), .85, lit=False)  # 그어 둔 검은 줄
    return s

@scene
def cross_seven():
    s = Scene('cross', 3341); s.sky(horizon=70, clouds=False); vortex(s, 205, 6, reach=230, core=16, k=.09); earth(s, 80); pillars(s, 90, meet=(205, 22)); seal(s, 205, 12, .8)
    s.glowfill(s.disc(112, 84, 1.4), hexc('ffe8b0'), 1.2); s.lamps.append((112, 84, 14, hexc('ffd890'), .7))  # 기둥이 없는 자리의 촛불
    s.fill(s.poly([(150, 76), (260, 76), (276, 82), (134, 82)]), hexc('e8eaf6')); s.fill(s.rect(134, 82, 276, 84), hexc('8a92b8'))
    duo(s, 80, 1.9)
    return s

@scene
def cross_rest():
    s = Scene('cross', 3351); s.sky(horizon=70, clouds=False); vortex(s, 330, 2, reach=170, core=12, k=.1); earth(s, 72); pillars(s, 82, meet=(330, 14))
    s.fill(s.poly([(110, 88), (140, 80), (280, 80), (310, 88), (300, H), (120, H)]), hexc('d8dcec')); s.fill(s.poly([(110, 88), (310, 88), (300, H), (120, H)]), hexc('a4aace'))  # 넓적한 돌
    for x in (182, 226): s.fill(s.poly([(x - 9, 84), (x + 9, 84), (x + 7, 78), (x + 5, 68), (x - 5, 68), (x - 7, 78)]) | s.disc(x, 64, 4), hexc('12162a'))  # 앉은 두 사람
    s.fill(s.rect(202, 76, 207, 84), hexc('5a7ab0')); s.fill(s.rect(202, 74, 207, 76), hexc('d8dce8')); steam(s, 205, 70, 5, .5); s.lamps.append((205, 78, 34, hexc('ffe0a8'), .8))  # 보온병
    return s

@scene
def cross_under():
    s = Scene('cross', 3361); s.sky(horizon=70, clouds=False); vortex(s, 205, 26, reach=999, core=20, k=.075, squash=2.2, arms=4)
    s.fill(s.Y > 78 + (s.noise(20, 4, 2, seed=5) - .5) * 14, hexc('1a2150'), .9); s.fill(s.poly([(120, 88), (290, 88), (310, 95), (100, 95)]), hexc('dfe3f2')); s.fill(s.rect(100, 95, 310, 97), hexc('8a92b8'))
    duo(s, 93, 2.1); return s

@scene
def heart_open():
    s = Scene('cross', 3371); s.sky(horizon=70, clouds=False); vortex(s, 205, 34, reach=999, core=8, k=.07, squash=1.8, arms=5)
    gap = ((s.X - 205) / 74) ** 2 + ((s.Y - 34) / 30) ** 2 < 1 + (s.noise(8, 6, 2, seed=6) - .5) * .5; s.fill(gap, hexc('b4bce0'), lit=False); s.fill(((s.X - 205) / 56) ** 2 + ((s.Y - 34) / 23) ** 2 < 1, hexc('d4daf0'), lit=False)
    s.lamps.append((205, 34, 90, hexc('ffffff'), .8)); s.fill(s.disc(205, 34, 17), hexc('ffffff'), lit=False)
    for a in range(5): s.fill(s.line([(205 - 13 + a * 6, 24), (200 + a * 3, 34), (205 - 12 + a * 6, 45)]), hexc('ccd3ec'), lit=False)
    earth(s, 88, night=False); s.fill(s.Y > 84, hexc('eef1fa'), .72, lit=False)  # 하얘진 지구
    duo(s, 92, 2.1); return s

@scene
def heart_close():
    s = Scene('cross', 3381); s.fill(np.ones((H, W), bool), hexc('dfe3f2'), lit=False); vortex(s, 280, 46, reach=999, core=8, k=.05, squash=1.3, arms=5)
    s.fill(s.disc(280, 46, 40), hexc('ffffff'), lit=False); s.lamps.append((280, 46, 120, hexc('ffffff'), .7))
    for a in range(7): s.fill(s.line([(250 + a * 10, 18), (262 + a * 6, 46), (250 + a * 10, 76)]), hexc('ccd3ec'), lit=False)
    s.fill(s.disc(256, 48, 8), hexc('1c2250'), .85, lit=False); s.fill(s.disc(256, 48, 5.6), hexc('05060e'), lit=False)  # 조각이 빠진 구멍
    for i in range(4): s.fill(s.line([(249, 47 + i), (190, 60 + i * 2), (124, 76 + i)]), hexc('f4f6ff' if i % 2 else '1a1e40'), .9, lit=False)
    s.people([(120, 101, 2.8)], col='0c0f20'); s.glowfill(s.disc(120, 84, 2), hexc('5a60c0'), .8)
    return s

@scene
def heart_lights():
    s = Scene('cross', 3391); s.sky(horizon=70, clouds=False); vortex(s, 205, 12, reach=120, core=16, k=.1); earth(s, 82)
    col = ['ffb060', '6ac8f0', '9ad8ff', 'e8f4ff', 'ffe08a', 'ff8a6a', '8ab0ff']
    r = np.random.default_rng(3391)
    for i in range(26):  # 스물여섯 가닥
        x = 14 + i * 15.3; c = hexc(col[i % 7]); s.glowfill(s.line([(x, 92 + abs(x - 205) * .02), (205 + (x - 205) * .55, 66 + r.integers(-3, 3)), (205 + (x - 205) * .05, 74)]), c, 1.0)
    rg = np.abs(np.hypot((s.X - 205) / 40, (s.Y - 78) / 9) - 1) < .08; s.glowfill(rg, hexc('ffffff'), 1.0); s.lamps.append((205, 76, 70, hexc('fff0d0'), .9))
    s.fill(s.disc(205, 12, 13), hexc('ffffff'), lit=False); duo(s, 93, 2.1); return s

@scene
def strike_world():
    s = Scene('cross', 3401); s.sky(horizon=70, clouds=False); s.fill(((s.X - 205) / 150) ** 2 + ((s.Y - 36) / 40) ** 2 < 1 + (s.noise(9, 7, 2, seed=3) - .5) * .4, hexc('eef0fa'), lit=False)
    r = np.random.default_rng(3401); col = ['ffb060', '6ac8f0', '9ad8ff', 'ffffff', 'ffe08a', 'ff8a6a', '8ab0ff', 'c89aff']
    for i in range(15):  # 금이 가는 하늘, 금마다 별과 색
        a = i / 15 * 6.283 + r.uniform(-.1, .1); pts = [(205, 36)]
        for k in range(1, 6): pts.append((205 + np.cos(a) * k * 40 + r.integers(-7, 8), 36 + np.sin(a) * k * 17 + r.integers(-4, 5)))
        m = s.line(pts); s.fill(m | np.roll(m, 1, 0), hexc('141a40'), lit=False); s.glowfill(m, hexc(col[i % 8]), 1.1)
    s.fill(s.poly([(150, 102), (201, 34), (209, 34), (170, 102)]), hexc('05060e'), lit=False); s.fill(s.line([(148, 102), (200, 34)]), hexc('6a5ac0'), lit=False)  # 어둠의 단면
    for k in (1, .72, .46): d = np.hypot((s.X - 205) / (70 * k), (s.Y - 36) / (28 * k)); s.fill(np.abs(d - 1) < .1 / k, hexc('3a6ac8'), lit=False); s.glowfill(np.abs(d - 1) < .045 / k, hexc('aee4ff'), 1.1)  # 조율의 고리
    s.glowfill(s.disc(205, 36, 7), hexc('ffffff'), 1.5); s.lamps.append((205, 36, 150, hexc('fff4d8'), 1.0))
    duo(s, 102, 2.2, 205, 40, '0a0c18'); return s

@scene
def star_quiet():
    s = Scene('cross', 3411); s.t = dict(s.t, stars=240); s.sky(horizon=70, clouds=False); s.fill((np.abs(s.Y - 22 - (s.X - 205) * .07) < 9) & (s.noise(12, 4, 3, seed=4) > .56), hexc('6a78b8'), .4, lit=False)
    earth(s, 80); pillars(s, 92, meet=(205, 58)); s.fill(s.poly([(130, 80), (280, 80), (300, 87), (110, 87)]), hexc('dfe3f2')); s.fill(s.rect(110, 87, 300, 89), hexc('8a92b8'))
    small_tide(s, 205, 56, 5); seal(s, 238, 50, .7); s.fill(s.poly([(164, 44), (180, 42), (182, 60), (166, 62)]), hexc('fffdf2'), lit=False)
    for i in range(3): s.fill(s.rect(168, 47 + i * 4, 178 - i * 3, 48 + i * 4), hexc('4a4e6a'), lit=False)
    duo(s, 86, 1.9, 205, 60); return s

@scene
def seal_page():
    s = Scene('cross', 3421); s.t = dict(s.t, stars=180); s.sky(horizon=70, clouds=False); earth(s, 88)
    pg = s.poly([(120, 12), (252, 8), (256, 74), (250, 78), (240, 74), (228, 79), (214, 75), (200, 80), (124, 78)]); s.fill(pg, hexc('fffdf2'), lit=False); s.fill(pg & (s.noise(4, 3, 2, seed=5) > .66), hexc('f2ecd8'), lit=False)
    x = 134
    for gl in ('111101110', '110101111', '111001110', None, '111010101', None, '101111010', '111101011', '010111101'):  # 그리고 두 사람은
        if gl:
            for j, b in enumerate(gl):
                if b == '1': s.fill(s.rect(x + (j % 3) * 3, 18 + (j // 3) * 4, x + (j % 3) * 3 + 2.4, 18 + (j // 3) * 4 + 1.4) | s.rect(x + (j % 3) * 3, 18 + (j // 3) * 4, x + (j % 3) * 3 + 1.2, 18 + (j // 3) * 4 + 3), hexc('1c2038'), lit=False)
        x += 12 if gl else 6
    s.fill(s.line([(134, 40), (236, 38)]) | s.line([(134, 54), (236, 52)]) | s.line([(134, 68), (220, 66)]), hexc('d8d0b8'), lit=False)
    seal(s, 304, 40, 1.9); s.fill(s.rect(278, 34, 286, 48) | s.rect(324, 34, 332, 48), hexc('e8c060'), lit=False); s.fill(s.rect(278, 34, 286, 48), hexc('a88030'), .5, lit=False); s.lamps.append((304, 40, 80, hexc('ffe8b0'), .9))
    small_tide(s, 74, 58, 6); s.people([(180, 103, 2.6), (262, 103, 2.6)], col='0a0c18'); return s

@scene
def door_close():
    s = Scene('cross', 3431); s.t = dict(s.t, stars=200); s.sky(horizon=70, clouds=False)
    s.fill(s.rect(176, -2, 236, 60), hexc('dfe3f2')); s.fill(s.rect(180, 2, 232, 60), hexc('b4bada')); s.fill(s.rect(203, 2, 209, 60), hexc('ffffff'), lit=False); s.glowfill(s.rect(204, 2, 208, 60), hexc('ffffff'), 1.2); s.lamps.append((206, 34, 70, hexc('ffffff'), 1.0)); s.fill(s.rect(198, 32, 200, 36) | s.rect(212, 32, 214, 36), hexc('6a72a0'))  # 닫히는 문
    for i in range(9): w = 34 + i * 17; s.fill(s.rect(206 - w, 60 + i * 5, 206 + w, 63 + i * 5), hexc('e6e9f5')); s.fill(s.rect(206 - w, 63 + i * 5, 206 + w, 65 + i * 5), hexc('8a92b8'))
    duo(s, 92, 2.1, 206, 34); return s

@scene
def rain_twin():
    s = Scene('homecoming', 3441); s.sky(horizon=62, cloud_y=(18, 40)); L = s.X < 205 + (s.noise(10, 8, 2, seed=2) - .5) * 14
    s.fill(L, s.vgrad([(0, hexc('8ea4b8')), (56, hexc('c4d4dc')), (H, hexc('c4d4dc'))]), lit=False); s.fill(~L, s.vgrad([(0, hexc('a8b4b0')), (56, hexc('ecdcb8')), (H, hexc('ecdcb8'))]), lit=False)
    for i, (x, c) in enumerate(((16, '9a5a4a'), (48, 'b88a6a'), (80, '6a7a8a'), (112, 'a86a50'), (144, '8a7a6a'))):  # 더블린
        s.fill(s.rect(x, 30 + i % 2 * 4, x + 30, 66) & L, hexc(c)); s.fill(s.rect(x + 10, 52, x + 18, 66) & L, hexc(['c83a3a', '3a6ab0', '3a8a5a', 'e0b040', 'c83a3a'][i]))
        for xx in (x + 5, x + 20): s.fill(s.rect(xx, 38, xx + 6, 46) & L, hexc('f0e8c8'))
    s.fill((s.Y > 66) & L, hexc('6a8a5a')); s.fill((s.Y > 60) & ~L, hexc('6e4a36')); s.fill((s.Y > 58) & (s.Y < 66) & ~L, hexc('a88a5a')); s.fill((s.Y > 58) & (s.Y < 66) & ~L & (s.noise(12, 1, 2, seed=6) > .55), hexc('d8c49a'))  # 콩고강
    r = np.random.default_rng(3441)
    for _ in range(70):  # 싹
        x, y = int(r.integers(6, W - 6)), int(r.integers(72, H - 1)); s.fill(s.rect(x, y - 2, x + 1, y + 1), hexc('5aa84a'), lit=False); s.fill(s.rect(x - 1, y - 3, x, y - 2) | s.rect(x + 1, y - 3, x + 2, y - 2), hexc('9ae06a'), lit=False)
    s.people([(70, 92, 2.0)], col='3a4256'); s.fill(s.line([(76, 92), (76, 78)]), hexc('e8ecf4')); s.people([(330, 94, 2.0)], col='4a2a1e')
    s.fill(s.poly([(150, 88), (156, 88), (156, 95), (161, 95), (161, 98), (150, 98)]), hexc('f0c830'))  # 노란 장화
    for i in range(7): x = 250 + i * 20; s.fill(((s.X - x) / 5) ** 2 + ((s.Y - 80) / 2.6) ** 2 < 1, hexc('9a887c'))
    s.rain(.6); return s

# ---------- 12장 뒤: 귀임 · 늦가을 · 흑백
def beacon_tower(s, x, w=30, base=72, on=True, night=False):
    """조용해진 탑: 꼭대기가 보이고, 켜져 있으면 은은한 불이 하나"""
    m = s.poly([(x - w / 2, base), (x - w * .32, 10), (x, 3), (x + w * .32, 10), (x + w / 2, base)])
    s.fill(m, hexc('f2f4fa' if on else 'c4c8d2')); s.fill(m & (s.X > x + w * .1), hexc('c8d0e4' if on else '9ea4b2')); s.fill(m & (s.Y.astype(int) % 7 == 0), hexc('b4bcd4' if on else '8e94a4'), .5)
    if on:
        s.glowfill(s.disc(x, 5, 2.6), hexc('fff0c0'), 1.5); s.lamps.append((x, 6, 70 if night else 30, hexc('ffe8b0'), 1.0)); r = np.random.default_rng(int(x))
        for _ in range(22 if night else 9): yy = int(r.integers(14, base - 3)); xx = x + r.integers(-w // 4, w // 4); s.glowfill(s.rect(xx, yy, xx + 1, yy + 2) & m, hexc('ffe0a0'), .9)

def ginkgo(s, x, base, h, seed=0, col=('f0c030', 'd89a20', 'ffe070'), bare=.0):
    r = np.random.default_rng(seed); s.fill(s.poly([(x - 1.6, base), (x - 1, base - h * .6), (x + 1, base - h * .6), (x + 1.8, base)]), hexc('5a4234'))
    for _ in range(26):
        if r.random() < bare: continue
        a, d = r.uniform(0, 6.28), r.uniform(0, 1) ** .6; s.fill(s.disc(x + np.cos(a) * d * h * .34, base - h * .68 + np.sin(a) * d * h * .3, r.uniform(2, 4)), hexc(col[int(r.integers(3))]))
    for _ in range(9): xx = x + r.integers(-16, 17); s.fill(s.rect(xx, base + r.integers(-1, 4), xx + 2, base + 1 + r.integers(0, 4)), hexc(col[int(r.integers(3))]), lit=False)

def river_view(s, y=62, seed=3520, night=False):
    s.skyline(y + 1, y - 20, seed, .5, 'b2', .1, wins=60 if night else 0); s.fill(s.rect(0, y, W, y + 16), hexc('26345c' if night else '7aa4bc')); s.fill(s.rect(0, y, W, y + 16) & (s.noise(14, 1, 2, seed=9) > .56), hexc('6a7ab0' if night else 'c4dce6'), .8)

@scene
def plaza_return():
    s = Scene('homecoming', 3501); s.sky(horizon=62, cloud_y=(12, 32)); s.skyline(68, 42, 3131, .5, 'b2', .15, wins=22); white_tower(s, 205, 30, -4, 78, .5)
    s.fill(s.rect(0, 74, W, H), hexc('b8a898')); s.fill(s.rect(0, 74, W, H) & (((s.X + s.Y * 3).astype(int) % 26) < 1), hexc('a09080'))
    r = np.random.default_rng(3501); cols = ['8a4a4a', '4a5a8a', '5a7a5a', 'c8a050', '6a4a6a', 'd8d0c4', '3a4a5a']
    for row, y, k in ((0, 74, .85), (1, 77, 1.0), (2, 81, 1.2)):  # 수만 명
        for x in range(2, W, 5 + row):
            if 160 < x < 250: continue
            xx = x + r.integers(-1, 2); s.people([(xx, y, k)], col=cols[int(r.integers(7))])
            if r.random() < .3: s.fill(s.line([(xx, y - 7 * k), (xx + 2, y - 12 * k)]), hexc('e0b898'))
    s.people([(150, 88, 1.7), (264, 88, 1.7), (282, 89, 1.6), (134, 90, 1.6)], col='2c3444'); s.fill(s.rect(20, 92, 390, 93), hexc('ffffff'))  # 분필 선
    s.people([(190, 100, 2.1), (222, 100, 2.1)], col='141822'); s.fill(s.poly([(190, 100), (150, H), (170, H), (194, 100)]) | s.poly([(222, 100), (182, H), (202, H), (226, 100)]), hexc('7a6a62'), .6)
    s.fill(s.disc(76, 24, 9), hexc('f4f0e4')); s.fill(np.abs(np.hypot(s.X - 76, s.Y - 24) - 9) < 1, hexc('4a4450')); s.fill(s.rect(76, 17, 77, 24) | s.rect(76, 24, 77, 31), hexc('1a1822'), lit=False); s.fill(s.rect(75, 33, 78, 74), hexc('5a5460'))  # 여섯 시의 광장 시계
    return s

@scene
def hall_empty():
    s = Scene('autumn', 3511); s.t = dict(s.t, wall='dcd8d0', wall2='c0bcb4', floor='9a8468'); s.room(bx0=80, bx1=330, by0=8, by1=62, windows=0)
    s.fill(s.rect(100, 12, 310, 24), hexc('3a5a9a')); s.fill(s.rect(110, 16, 300, 20) & ((s.X.astype(int) % 9) < 6), hexc('f4f6fa'), lit=False)  # 현수막
    s.fill(s.rect(120, 54, 290, 66), hexc('8a6a4a')); s.fill(s.rect(118, 52, 292, 55), hexc('b08a62'))
    for i in range(22): x = 128 + i * 7.2; s.fill(s.rect(x, 44, x + 1, 52), hexc('3a3a42')); s.fill(s.disc(x + .5, 43, 1.7), hexc(['2a2a32', 'c83a3a', '3a6ab0', '3a8a5a'][i % 4]))  # 마이크 스물둘
    s.fill(s.rect(198, 34, 213, 52), hexc('4a3a34')); s.fill(s.rect(200, 36, 211, 50), hexc('6a4a40'))  # 빈 의자
    r = np.random.default_rng(3511)
    for row, y, k in ((0, 80, 1.3), (1, 90, 1.7), (2, 102, 2.2)):
        for x in range(8 + row * 6, W, 20 + row * 5): s.people([(x + r.integers(-2, 3), y, k)], col=['3a3440', '4a4250', '2e2a38'][row])
    for x, y in ((84, 66), (170, 74), (300, 70), (352, 80)): s.glowfill(s.disc(x, y, 2), hexc('ffffff'), 1.4); s.lamps.append((x, y, 26, hexc('ffffff'), .8))
    return s

@scene
def autumn_day():
    s = Scene('autumn', 3521); s.sky(horizon=62, cloud_y=(20, 40)); river_view(s, 60, 3521); beacon_tower(s, 236, 26, 64)
    s.fill(s.rect(0, 76, W, H), hexc('b8a888')); s.fill(s.rect(0, 76, W, 79), hexc('8a7a62')); s.fill(s.rect(0, 74, W, 76) | (s.rect(0, 66, W, 76) & (s.X.astype(int) % 14 < 2)), hexc('6a6a72'))
    for i, x in enumerate((28, 92, 160, 316, 380)): ginkgo(s, x, 84 + i % 2 * 3, 46 + i % 3 * 6, 3521 + i, bare=.25)
    s.fill(s.rect(262, 74, 304, 94), hexc('e07a3a')); s.fill(s.poly([(258, 74), (308, 74), (302, 66), (264, 66)]) & (((s.X / 6).astype(int) % 2) == 0), hexc('fff4e0')); s.fill(s.poly([(258, 74), (308, 74), (302, 66), (264, 66)]) & (((s.X / 6).astype(int) % 2) == 1), hexc('d84a3a')); s.fill(s.rect(266, 78, 300, 85), hexc('ffe8b0')); steam(s, 284, 64, 5, .5)  # 붕어빵 천막
    s.people([(250, 97, 1.8), (238, 98, 1.8), (128, 95, 1.6), (200, 92, 1.5)], col='4a3a44'); return s

@scene
def autumn_market():
    s = Scene('autumneve', 3531); s.t = dict(s.t, amb=.74); s.street(wins=.4, signs=['c83a3a', '4d63ac', 'e8a040', '3a8a5a'], awnings=['c83a3a', '4d63ac', 'e8a040', '3a8a5a'])
    for i in range(9): x = 20 + i * 46; s.glowfill(s.disc(x, 24 + (i % 2) * 4, 2.4), hexc('fff0c0'), 1.2); s.lamps.append((x, 26, 46, hexc('ffd890'), .8))
    s.fill(s.line([(0, 18), (100, 24), (205, 20), (310, 24), (W, 18)]), hexc('2a2430'))
    for x, cs in ((46, ('f4f0e4', 'e8e0d0')), (104, ('5aa84a', 'eef0e4')), (300, ('e08a7a', 'c85a4a')), (362, ('8a8a9a', 'c4b8a8'))):  # 두부 · 대파 · 정육 · 조개
        s.fill(s.rect(x - 24, 82, x + 24, 96), hexc('7a5a40')); s.fill(s.rect(x - 24, 80, x + 24, 83), hexc('a87e58'))
        for j in range(6): s.fill(s.rect(x - 21 + j * 7, 75 + j % 2, x - 16 + j * 7, 81), hexc(cs[j % 2]))
        s.people([(x, 80, 1.7)], col='5a4048')
    s.fill(s.rect(330, 40, 392, 54), hexc('c83a3a')); s.fill(s.rect(336, 44, 386, 46) | s.rect(340, 49, 380, 51), hexc('ffffff'), lit=False)  # 타임세일
    s.people([(180, 92, 1.5), (232, 94, 1.6), (246, 90, 1.4)], col='3a3040'); s.people([(205, 102, 2.2)], col='16161e'); s.fill(s.rect(211, 94, 219, 102), hexc('f0f0f4')); s.fill(s.line([(214, 94), (219, 84)]), hexc('6ac05a')); return s

def small_room(s, dishes=True):
    s.room(bx0=96, bx1=316, by0=8, by1=70, windows=0); s.window(116, 14, 168, 50, 'rect')
    s.fill(s.rect(196, 40, 312, 70), hexc('b89a78')); s.fill(s.rect(194, 38, 314, 42), hexc('e4d4bc'))
    for x in (200, 230, 260): s.fill(s.rect(x, 45, x + 26, 68), hexc('cbae8a')); s.fill(s.rect(x + 11, 48, x + 15, 49), hexc('6a4a34'))
    s.fill(s.rect(196, 12, 280, 26), hexc('cbae8a')); s.fill(s.rect(238, 12, 239, 26), hexc('8a6a4a')); s.fill(s.rect(288, 10, 314, 70), hexc('dfe0e0')); s.fill(s.rect(288, 30, 314, 31), hexc('9a9ca0'))
    s.glowfill(s.rect(216, 37, 230, 38), hexc('5a9aff'), 1.0); s.fill(s.poly([(12, 100), (18, 74), (96, 74), (108, 100)]), hexc('22242a')); s.fill(s.poly([(16, 76), (20, 56), (94, 56), (98, 76)]), hexc('2e3138'))  # 검은 소파
    for x in (44, 70): s.fill(s.rect(x, 58, x + 1, 92), hexc('14161a'))
    s.fill(s.poly([(76, 54), (100, 54), (102, 76), (78, 78)]), hexc('c86a4a')); s.fill(s.poly([(76, 54), (100, 54), (102, 76), (78, 78)]) & (((s.X.astype(int) // 5) + (s.Y.astype(int) // 5)) % 2 == 0), hexc('e8a070'))  # 담요
    s.fill(s.poly([(150, 80), (262, 80), (270, 86), (142, 86)]), hexc('b0805a')); s.fill(s.rect(142, 86, 270, 89), hexc('7a5438')); s.fill(s.rect(150, 89, 154, 100) | s.rect(258, 89, 262, 100), hexc('6a4630'))
    if dishes:
        s.fill(s.rect(194, 74, 218, 82), hexc('3a2e2a')); s.fill(s.rect(192, 74, 220, 76), hexc('5a4a42')); s.fill(s.rect(196, 74, 216, 75), hexc('c88a4a'), lit=False); steam(s, 206, 68, 7, .55)  # 된장찌개
        for x in (170, 242): s.fill(s.disc(x, 80, 6) & (s.Y > 78), hexc('f4efe4')); s.fill(s.disc(x, 78, 5) & (s.Y < 79), hexc('ffffff')); steam(s, x, 74, 3, .35)
    s.pendant(206, 0, 10, 110, 1.1)

@scene
def autumn_room():
    s = Scene('autumneve', 3541); small_room(s); s.fill(s.rect(140, 18, 146, 48), hexc('e8ecf6'), lit=False); s.glowfill(s.disc(143, 19, 1.8), hexc('fff0c0'), 1.2)  # 창밖의 탑
    s.fill(s.rect(118, 50, 124, 54), hexc('a85a3a')); s.fill(s.disc(121, 47, 4), hexc('4a8a4a')); s.fill(s.disc(131, 51, 2.6), hexc('14182c'), lit=False); s.fill(s.disc(131, 51, 1.8), hexc('ffffff'), lit=False)
    s.people([(128, 101, 2.3), (286, 101, 2.3)], col='1c1820'); return s

@scene
def autumn_room_one():
    s = Scene('autumneve', 3541); small_room(s); s.fill(s.rect(140, 18, 146, 48), hexc('e8ecf6'), lit=False); s.glowfill(s.disc(143, 19, 1.8), hexc('fff0c0'), 1.2)  # 창밖의 탑
    s.fill(s.rect(118, 50, 124, 54), hexc('a85a3a')); s.fill(s.disc(121, 47, 4), hexc('4a8a4a')); s.fill(s.disc(131, 51, 2.6), hexc('14182c'), lit=False); s.fill(s.disc(131, 51, 1.8), hexc('ffffff'), lit=False)
    s.people([(286, 101, 2.3)], col='1c1820'); return s

@scene
def autumn_room2():
    """같은 투룸, 창밖의 탑은 불이 꺼져 있고 창턱에는 화분만"""
    s = Scene('autumneve', 3541); small_room(s); s.fill(s.rect(140, 18, 146, 48), hexc('5c5e72'), lit=False); s.fill(s.rect(144, 18, 146, 48), hexc('484a5e'), lit=False)
    s.fill(s.rect(118, 50, 124, 54), hexc('a85a3a')); s.fill(s.disc(121, 47, 4), hexc('4a8a4a')); s.people([(128, 101, 2.3), (286, 101, 2.3)], col='1c1820'); return s

@scene
def autumn_room2_one():
    """같은 투룸, 창밖의 탑은 불이 꺼져 있고 창턱에는 화분만"""
    s = Scene('autumneve', 3541); small_room(s); s.fill(s.rect(140, 18, 146, 48), hexc('5c5e72'), lit=False); s.fill(s.rect(144, 18, 146, 48), hexc('484a5e'), lit=False)
    s.fill(s.rect(118, 50, 124, 54), hexc('a85a3a')); s.fill(s.disc(121, 47, 4), hexc('4a8a4a')); s.people([(128, 101, 2.3)], col='1c1820'); return s

@scene
def autumn_alley():
    s = Scene('autumneve', 3551); s.sky(horizon=64, clouds=True); alley_walls(s, 3551); s.fill(s.rect(0, 66, W, H), hexc('4a4450')); s.fill(s.poly([(150, 66), (260, 66), (330, H), (80, H)]), hexc('5e5662'))
    s.fill(s.rect(166, 14, 246, 68), hexc('8a6a5a')); s.fill(s.rect(166, 40, 246, 42), hexc('5a4438')); s.glowfill(s.rect(178, 20, 204, 34), hexc('ffd890'), 1.0); s.fill(s.rect(190, 20, 192, 34), hexc('6a4a34'), lit=False); s.lamps.append((191, 28, 90, hexc('ffd890'), 1.0)); s.fill(s.rect(216, 20, 236, 34), hexc('2a2a3a'))  # 2층의 불 켜진 창
    s.fill(s.rect(212, 48, 226, 68), hexc('4a5a6a')); steam(s, 212, 18, 4, .4); s.lamp(112, 34, 60, 1.1); s.lamp(300, 34, 60, 1.0); s.people([(205, 96, 2.2)], col='141420')
    s.fill(s.line([(212, 96), (213, 80)]), hexc('dfe6f0')); s.fill(s.poly([(209, 92), (213, 80), (217, 92)]), hexc('dfe6f0'), .7); return s

@scene
def autumn_night():
    s = Scene('autumneve', 3561); s.t = dict(s.t, stars=200); s.sky(horizon=62, clouds=False); river_view(s, 62, 3561, True); beacon_tower(s, 205, 34, 66, True, True)
    for i in range(9): yy = 64 + i * 1.6; s.fill(s.rect(203 - i * .8, yy, 208 + i * .8, yy + .9), hexc('fff0c8'), .6, lit=False)  # 물 위의 불빛
    s.fill(s.rect(0, 78, W, H), hexc('221e30')); r = np.random.default_rng(3561)
    for i in range(12):  # 마포의 지붕들
        x = i * 36 - 8; h = int(r.integers(6, 18)); s.fill(s.rect(x, 90 - h, x + 34, H), hexc(['2e2840', '262036', '342c46'][i % 3]))
        for k in range(2): xx = x + 6 + k * 14; s.fill(s.rect(xx, 94 - h, xx + 6, 99 - h), hexc('4a4258'))
    s.glowfill(s.rect(118, 84, 128, 92), hexc('ffd890'), 1.4); s.fill(s.rect(122.5, 84, 123.5, 92), hexc('6a4a34'), lit=False); s.lamps.append((123, 88, 60, hexc('ffd890'), 1.2))  # 불 켜진 창문 하나
    return s

@scene
def autumn_dim():
    s = Scene('autumn', 3571); s.t = dict(s.t, sky=[(0, '8a98a8'), (40, 'b0bac4'), (72, 'd0d4d4'), (90, 'dcd8cc')], amb=.88); s.sky(horizon=62, cloud_y=(20, 40)); river_view(s, 60, 3521); beacon_tower(s, 236, 26, 64, False)
    s.fill(s.rect(0, 76, W, H), hexc('a89c86')); s.fill(s.rect(0, 74, W, 76) | (s.rect(0, 66, W, 76) & (s.X.astype(int) % 14 < 2)), hexc('62626a'))
    for i, x in enumerate((28, 92, 160, 316, 380)): ginkgo(s, x, 84 + i % 2 * 3, 46 + i % 3 * 6, 3571 + i, col=('d0a840', 'b08030', 'e0c060'), bare=.5)
    for x in (226, 233, 240): s.fill(s.line([(x, 3 + abs(x - 236) * 2), (x + 3, 1 + abs(x - 236) * 2)]), hexc('4a4a54'))  # 비둘기
    s.people([(128, 95, 1.6), (252, 96, 1.7), (268, 97, 1.7)], col='4a4248'); return s

@scene
def dim_night():
    s = Scene('autumneve', 3581); s.t = dict(s.t, stars=120); s.sky(horizon=62, clouds=True, cloud_y=(14, 36)); river_view(s, 62, 3561, True); beacon_tower(s, 205, 34, 72, False, True)
    r = np.random.default_rng(3581)
    for i in range(16): x, y = 194 + r.integers(0, 22), 56 + r.integers(0, 14); s.fill(s.line([(x, y), (x + r.integers(-3, 4), y + r.integers(-3, 4))]), hexc(['f0f0e0', 'f0a0b0', 'a0d0f0', 'f0e090'][i % 4]), .9, lit=False)  # 분필 낙서
    s.fill(s.rect(0, 78, W, H), hexc('221e30'))
    for i in range(12):
        x = i * 36 - 8; h = int(r.integers(6, 18)); s.fill(s.rect(x, 90 - h, x + 34, H), hexc(['2e2840', '262036', '342c46'][i % 3]))
    s.glowfill(s.rect(118, 84, 128, 92), hexc('ffd890'), 1.4); s.fill(s.rect(122.5, 84, 123.5, 92), hexc('6a4a34'), lit=False); s.lamps.append((123, 88, 60, hexc('ffd890'), 1.2)); return s

@scene
def mono_dawn():
    s = Scene('mono', 3591); s.sky(horizon=70, clouds=False); cx, cy = 205, 400; m = np.hypot(s.X - cx, s.Y - cy) < 322; s.fill(m, hexc('3a3a3e'), lit=False); s.fill(m & (s.noise(34, 7, 3, seed=77) > .54), hexc('9a9a9e'), lit=False)
    for x in (20, 82, 144, 266, 328, 390): s.fill(s.poly([(x - 6, 96), (x + (205 - x) * .2 - 3, 40), (x + (205 - x) * .62, 22), (x + (205 - x) * .62 + 2, 26), (x + (205 - x) * .2 + 3, 44), (x + 6, 96)]), hexc('f4f4f6'), lit=False)  # 고개 숙인 기둥들
    s.fill(s.disc(205, 34, 22), hexc('ffffff'), lit=False); s.fill(s.disc(205, 34, 19), hexc('0a0a0c'), lit=False); s.glowfill(np.abs(np.hypot(s.X - 205, s.Y - 34) - 21) < 1.2, hexc('ffffff'), 1.0)
    s.fill(s.poly([(150, 84), (260, 84), (280, 92), (130, 92)]), hexc('e4e4e8')); s.people([(188, 90, 2.3)], col='0a0a0c'); s.people([(222, 90, 2.3)], col='fafafa'); s.fill(s.disc(205, 88, 3.4) | s.disc(208.5, 85.5, 2.2), hexc('ffffff'), lit=False); return s

@scene
def mono_line():
    s = Scene('mono', 3601); s.sky(horizon=66, cloud_y=(16, 36)); s.skyline(70, 40, 3601, .4, 'b2', .1); s.fill(s.rect(0, 74, W, H), hexc('8e8e92')); s.fill(s.rect(0, 78, W, 80), hexc('c8c8cc'))
    s.fill(s.rect(262, 14, 352, 78), hexc('d0d0d4')); s.fill(s.rect(258, 11, 356, 15), hexc('f4f4f6'))
    for y in range(18, 66, 12):
        for x in range(268, 346, 14): s.fill(s.rect(x, y, x + 9, y + 8), hexc('3a3a3e' if y > 20 else 'ffffff'))
    s.fill(s.rect(300, 64, 314, 78), hexc('1a1a1c'))
    for i in range(8):  # 늘어선 검은 차
        x = -14 + i * 34; s.fill(s.poly([(x, 92), (x + 2, 86), (x + 8, 85), (x + 12, 80), (x + 23, 80), (x + 27, 86), (x + 31, 87), (x + 31, 92)]), hexc('0e0e10')); s.fill(s.poly([(x + 10, 85), (x + 13, 81.5), (x + 22, 81.5), (x + 24, 85)]), hexc('9a9aa0')); s.fill(s.disc(x + 7, 92, 2.6) | s.disc(x + 25, 92, 2.6), hexc('2a2a2c'))
    s.people([(286 + i * 9, 88, 1.4) for i in range(12)], col='1e1e20'); return s

@scene
def mono_office():
    s = Scene('mono', 3611); s.room(bx0=96, bx1=314, by0=6, by1=66, windows=3, win_y=(12, 50), win_kind='rect')
    r = np.random.default_rng(3611)
    for x, h in ((10, 76), (32, 60), (54, 44), (330, 50), (352, 68), (376, 82)):  # 천장까지 쌓인 서류
        for y in range(int(98 - h), 98, 3): dx = r.integers(-2, 3); s.fill(s.rect(x + dx, y, x + 20 + dx, y + 2.4), hexc(['f4f4f6', 'dcdce0', 'c4c4c8'][y % 3]))
    for x, c in ((130, '1a1a1c'), (222, 'f0f0f2')): s.fill(s.rect(x, 78, x + 62, 82), hexc(c)); s.fill(s.rect(x + 3, 82, x + 59, 96), hexc('2e2e30' if c == '1a1a1c' else 'd0d0d4')); s.fill(s.rect(x + 22, 74, x + 40, 78), hexc('ffffff'))
    s.people([(160, 77, 1.9)], col='0a0a0c'); s.people([(252, 77, 1.9)], col='58585c'); s.fill(s.disc(206, 98, 5) | s.disc(211, 94, 3.2), hexc('ffffff'), lit=False)
    s.fill(s.disc(205, 7, 5), hexc('ffffff')); s.fill(s.rect(205, 3, 206, 7) | s.rect(205, 7, 206, 11), hexc('101012'), lit=False); return s

@scene
def mono_roof():
    s = Scene('mono', 3621); s.t = dict(s.t, sky=[(0, '08080a'), (40, '1a1a1e'), (70, '34343a'), (90, '4a4a50')], stars=40, amb=.8); s.sky(horizon=66, clouds=False)
    for y in range(52, 84, 5):  # 바둑판 같은 불빛
        k = (y - 46) / 22
        for x in np.arange(205 - 40 * 11 * k, 205 + 40 * 11 * k, 11 * k): s.glowfill(s.rect(x, y, x + 1.4, y + 1.2), hexc('ffffff'), .8)
    s.fill(s.poly([(150, 60), (188, 4), (196, 2), (200, 8), (178, 60)]), hexc('f4f4f6')); s.fill(s.poly([(166, 60), (194, 8), (200, 8), (178, 60)]), hexc('b0b0b4'))  # 이쪽으로 기운 탑
    s.fill(s.rect(0, 84, W, H), hexc('3a3a3e')); s.fill(s.rect(0, 82, W, 84) | (s.rect(0, 72, W, 84) & (s.X.astype(int) % 20 < 2)), hexc('8a8a8e')); s.people([(228, 100, 2.2)], col='050506'); s.people([(266, 100, 2.2)], col='d8d8dc')
    for x in (240, 252): s.fill(s.rect(x - 4, 98, x + 4, 101), hexc('f4f4f6'))
    s.fill(s.disc(296, 98, 4) | s.disc(300, 95, 2.6), hexc('ffffff'), lit=False); return s

def main():
    os.makedirs(OUT, exist_ok=True)
    for name, f in S.items():
        if ONLY and name not in ONLY: continue
        f().finish(f'{OUT}/{name}.png')
        print('ok', name)

if __name__ == '__main__':
    main()
