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


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, f in S.items():
        if ONLY and name not in ONLY: continue
        f().finish(f'{OUT}/{name}.png')
        print('ok', name)

if __name__ == '__main__':
    main()
