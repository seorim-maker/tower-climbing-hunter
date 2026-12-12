import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Scene, W, H, VX, VY
from pxlib import hexc
OUT = sys.argv[1]; ONLY = sys.argv[2:] 
S = {}
def scene(f): S[f.__name__] = f; return f

# ===== 70층 하란 (밤) =====
@scene
def haran_street():
    s = Scene('haran', 3); s.street(wins=.6, signs=['ffb860', '8ab0ff', 'ff9a70'])
    for x, y in [(60, 60), (350, 60), (130, 66), (280, 66)]: s.lamp(x, y, 34, 1.0, scale=1.3 if x in (60, 350) else .9)
    s.people([(100, 100, 1.4), (118, 96, 1.2), (300, 98, 1.3), (190, 86, .9), (226, 84, .8)], col='141a2e')
    return s
@scene
def haran_gate():
    s = Scene('haran', 5); s.sky(); s.skyline(74, 50, 11, .5, wins=40); s.ground(80)
    for r_, k in [(34, .25), (28, .5), (22, .8)]:
        m = (((s.X - VX) / r_) ** 2 + ((s.Y - 50) / (r_ * 1.25)) ** 2 <= 1) & (s.Y < 80)
        s.glowfill(m, hexc('6a8aff') * (.4 + k * .6), .5 * k)
    s.fill(((((s.X - VX) / 37) ** 2 + ((s.Y - 50) / 46) ** 2) <= 1) & ((((s.X - VX) / 34) ** 2 + ((s.Y - 50) / 42.5) ** 2) > 1) & (s.Y < 81), s.C('b2'))
    spiral = (np.sin(np.arctan2(s.Y - 50, s.X - VX) * 3 + np.hypot(s.X - VX, s.Y - 50) * .35) > .6) & ((((s.X - VX) / 30) ** 2 + ((s.Y - 50) / 38) ** 2) <= 1) & (s.Y < 80)
    s.glowfill(spiral, hexc('d0e0ff'), .7)
    s.lamps.append((VX, 50, 90, hexc('7a9aff'), .9))
    for x in (120, 290): s.lamp(x, 64, 28, .8)
    s.fill(s.rect(0, 80, W, 82), s.C('b3'))
    s.people([(150, 100, 1.5), (166, 98, 1.3), (250, 99, 1.4), (264, 101, 1.5), (196, 90, 1.0)], col='0e1428')
    return s
@scene
def haran_bell():
    s = Scene('haran', 7); s.sky(); s.skyline(80, 58, 13, .45, wins=50); s.ground(86)
    tw = s.poly([(188, 86), (190, 26), (205, 6), (220, 26), (222, 86)]); s.fill(tw, s.C('b1')); s.fill(tw & (s.X > 207), s.C('b2'))
    s.fill(s.rect(194, 30, 216, 46), s.C('b3'))
    bell = s.poly([(199, 32), (211, 32), (213, 44), (197, 44)]) | s.disc(205, 33, 4.5)
    s.fill(bell, hexc('8a7a5a')); s.fill(bell & (s.X < 203), hexc('c8b080'))
    s.rim(tw, 0, 1, hexc('6a7ab0'), .5)
    for i, x in enumerate(range(60, 360, 16)):
        if abs(x - 205) < 30: continue
        y = 92 + (i % 2) * 3
        s.fill(s.rect(x, y - 6, x + 1, y), hexc('d8d0c0')); s.glowfill(s.rect(x, y - 8, x + 1, y - 6), hexc('ffd890'), 1.1); s.lamps.append((x, y - 7, 12, hexc('ffb860'), .5))
    s.lamp(205, 52, 40, 1.0, post=False)
    s.people([(150, 101, 1.3), (262, 100, 1.2)], col='101628')
    return s
@scene
def haran_office():
    s = Scene('haran', 9); s.room(windows=2, win_kind='rect', win_y=(18, 54))
    s.desk_row(1, 66, 70, 10, color='4a3a34'); s.shelves(-1, '3a3040'); s.pendant(150, 8); s.pendant(260, 8)
    s.fill(s.rect(120, 60, 132, 76) | s.rect(278, 60, 290, 76), hexc('2a3020'))  # plants pots
    s.fill(s.disc(126, 56, 6) | s.disc(284, 56, 6), hexc('3a5a40'))
    s.lamps.append((205, 66, 40, s.C('lamp'), .6)); s.glowfill(s.rect(214, 62, 218, 66), s.C('lamp'), 1.0)
    return s
@scene
def haran_archive():
    s = Scene('haran', 11); s.room(windows=1, win_kind='arch', win_y=(16, 56), floor_kind='planks')
    s.shelves(-1, '4a3a30'); s.shelves(1, '4a3a30')
    for x in (120, 140, 270, 290): s.fill(s.rect(x - 8, 20, x + 8, 72), hexc('3a2e28')); s.fill(s.rect(x - 7, 22, x + 7, 70) & (s.Y.astype(int) % 7 > 1) & (s.noise(1, 20, 1, seed=x) > .3), hexc('7a5a4a'))
    s.desk_row(1, 76, 60, 8, color='5a4232'); s.glowfill(s.rect(200, 72, 204, 76), s.C('lamp'), 1.0); s.lamps.append((202, 74, 44, s.C('lamp'), .9))
    s.pendant(205, 6, r=50, k=.6)
    return s
@scene
def haran_arena():
    s = Scene('haran', 13); s.sky(clouds=False)
    for k, (y0, col) in enumerate([(28, 'b2'), (40, 'b1'), (52, 'b2')]):
        m = s.poly([(0, y0 + 20), (60, y0), (350, y0), (W, y0 + 20), (W, y0 + 26), (0, y0 + 26)]) if False else (s.Y > y0 + ((s.X - VX) / 205) ** 2 * 24) & (s.Y < y0 + 12 + ((s.X - VX) / 205) ** 2 * 24)
        s.fill(m, s.C(col)); s.fill(m & (s.X.astype(int) % 9 == 0), s.C('b3'))
        s.fill(m & (s.noise(2, 2, 1, seed=k) > .7), hexc('4a4a6a'))
    F = s.Y > 64 + ((s.X - VX) / 205) ** 2 * 24; s.fill(F, hexc('6a5a4a')); s.fill(F & (s.noise(4, 2, 2, seed=3) > .6), hexc('7a6a5a'))
    s.fill(F & (np.abs(np.hypot((s.X - VX) / 2.6, (s.Y - 84) * 1.0) - 14) < .6), hexc('a89878'), .6)
    for x in (40, 120, 290, 370): s.lamp(x, 30, 50, 1.0, post=False, scale=1.4)
    return s

# ===== 지상 서울 낮 =====
@scene
def seoul_office():
    s = Scene('seoul', 35); s.room(windows=3, win_kind='rect', win_y=(18, 50), floor_kind='tiles')
    s.t = dict(s.t, floor='9a9aa8')
    s.desk_row(3, 70, 50, 6, color='e8e8ec', top='ffffff')
    s.fill(s.rect(170, 14, 240, 17), hexc('f8f8ff'), lit=False)
    for x in (140, 270): s.fill(s.rect(x - 1, 0, x + 1, 6), hexc('c8c8d0')); s.glowfill(s.rect(x - 14, 6, x + 14, 8), hexc('f8fbff'), .5)
    s.fill(s.rect(10, 20, 60, 50), hexc('2a3a5a')); s.fill(s.rect(12, 22, 58, 48), hexc('4d63ac'), lit=False)
    return s
@scene
def seoul_room():
    s = Scene('seoul', 39); s.room(windows=1, win_kind='rect', win_y=(18, 52), floor_kind='planks')
    s.fill(s.rect(20, 70, 120, 92), hexc('6a7aa8')); s.fill(s.rect(20, 66, 120, 72), hexc('f0f0f4'))  # bed
    s.fill(s.rect(290, 50, 360, 74), hexc('8a6a50')); s.fill(s.rect(296, 40, 320, 50), hexc('f0ece0')); s.fill(s.rect(298, 42, 318, 48), hexc('a8b8d0'))
    s.fill(s.rect(140, 26, 156, 44), hexc('f8f4ec')); s.fill(s.rect(142, 28, 154, 40), hexc('7a9ad8')); s.fill(s.disc(148, 33, 3), hexc('2a2230'))
    s.shelves(-1, '8a6a50')
    return s
@scene
def haran_room():
    s = Scene('haran', 15); s.t = dict(s.t, amb=.8); s.room(windows=1, win_kind='rect', win_y=(16, 56), floor_kind='planks')
    s.fill(s.rect(18, 70, 118, 92), hexc('2a3050')); s.fill(s.rect(18, 66, 118, 72), hexc('b8bcd0'))  # bed
    s.desk_row(1, 66, 54, 8, color='3a3034'); s.glowfill(s.rect(222, 60, 226, 66), s.C('lamp'), 1.0); s.lamps.append((224, 62, 40, s.C('lamp'), .8))
    s.fill(s.rect(196, 62, 200, 66), hexc('a8c8f0'), .7)  # floating cup
    s.fill(s.rect(300, 72, 330, 96), hexc('2a2a3a')); s.fill(s.rect(302, 70, 328, 74), hexc('4a4a5e'))  # bag
    return s

# ===== 77층 북행 제7열차 (눈 내리는 밤) =====
def carriage(s, seed, wall='wall', windows=4, floor_kind='planks', lamps=True):
    s.room(bx0=60, by0=16, bx1=350, by1=70, wall=wall, windows=0, floor_kind=floor_kind)
    s.t = dict(s.t, sky=[(0, '0c1636'), (50, '1c2a58'), (90, '2c3c6c')], amb=.86)
    bx0, by0, bx1, by1 = s.box[:4]
    # curved ceiling band and brass rails
    s.fill(s.rect(bx0, by0, bx1, by0 + 5), s.C('ceil') * 1.3)
    s.fill(s.rect(bx0, by0 + 5, bx1, by0 + 6), s.C('trim'))
    for i in range(windows):
        cx = bx0 + (bx1 - bx0) * (i + .5) / windows
        m = s.window(cx - 18, by0 + 12, cx + 18, by0 + 34, 'rect', city=False)
        edge = np.minimum(np.minimum(s.X - (cx - 18), (cx + 18) - s.X), np.minimum(s.Y - (by0 + 12), (by0 + 34) - s.Y))
        fr = m & ((s.noise(2, 2, 2, seed=seed + i) > .5) & (edge < 5) | (edge < 2))
        s.fill(fr, hexc('c8d4f0'), .45, lit=False)  # frost on the edges
        r = np.random.default_rng(seed + i)
        for _ in range(14):
            x, y = r.integers(int(cx - 17), int(cx + 17)), r.integers(by0 + 13, by0 + 33)
            s.fill(s.rect(x, y, x + 1, y + 1), hexc('ffffff'), .8, lit=False)
        if lamps:
            s.glowfill(s.rect(cx - 1, by0 + 7, cx + 2, by0 + 10), s.C('lamp'), 1.1); s.lamps.append((cx, by0 + 9, 46, s.C('lamp'), .7))
    s.fill(s.rect(bx0, by1 - 9, bx1, by1 - 8), s.C('trim'), .8)
    return s

@scene
def t77_platform():
    s = Scene('snow77', 51); s.sky(cloud_y=(20, 40)); s.ground(78, 'ground')
    s.fill(s.rect(0, 74, W, 80), hexc('5a4a40')); s.fill(s.rect(0, 74, W, 75), hexc('e8eef8'))  # wooden platform edge w/ snow
    for x in range(0, W, 10): s.fill(s.rect(x, 75, x + 1, 80), hexc('3a2e28'))
    s.fill(s.rect(0, 84, W, 86) | s.rect(0, 92, W, 94), hexc('6a6e80'))  # rails
    # train coming from the right, headlamp
    t = s.poly([(250, 72), (250, 40), (262, 34), (410, 34), (410, 72)]); s.fill(t, hexc('16182a'))
    s.fill(s.rect(262, 30, 276, 36), hexc('10121e'))
    for x in range(300, 410, 26): s.glowfill(s.rect(x, 44, x + 14, 54), s.C('win'), .7); s.lamps.append((x + 7, 50, 30, s.C('win'), .5))
    s.glowfill(s.disc(256, 56, 4), hexc('fff4c8'), 1.4); s.lamps.append((256, 56, 110, hexc('fff0c0'), 1.2))
    beam = s.poly([(256, 54), (0, 40), (0, 76), (256, 58)]); s.rgb += (beam * .12)[..., None] * hexc('fff0c0')
    # sign and lamp post
    s.fill(s.rect(118, 44, 121, 74), hexc('2a2420')); s.fill(s.rect(100, 36, 140, 46), hexc('e8e0c8')); s.fill(s.rect(104, 39, 136, 43) & (s.X.astype(int) % 5 < 3), hexc('3a2a20'))
    s.fill(s.rect(100, 35, 140, 37), hexc('ffffff'))
    s.lamp(40, 50, 34, .9, scale=1.2)
    s.people([(160, 76, 1.0), (172, 76, 1.0)], col='0a0c18')
    return s

@scene
def t77_corridor():
    s = Scene('snow77', 53); carriage(s, 53, windows=3)
    s.fill(s.rect(190, 30, 220, 70), hexc('2a1a16')); s.fill(s.rect(193, 33, 217, 52), hexc('1c2a58')); s.fill(s.rect(193, 33, 217, 52) & (s.noise(3, 3, 2, seed=2) > .55), hexc('c8d4f0'), .5, lit=False)
    s.fill(s.rect(214, 52, 216, 56), s.C('trim'))  # door handle
    s.fill(s.rect(240, 30, 270, 46), hexc('e8dcc0')); s.fill(s.rect(243, 33, 267, 43) & (s.X.astype(int) % 6 < 4) & (s.Y.astype(int) % 3 == 0), hexc('4a3a2a'))  # route chart
    return s

@scene
def t77_first():
    s = Scene('snow77', 55); carriage(s, 55, wall='7a2a2a', windows=4)
    s.t = dict(s.t, floor='4a1a1e')
    for k in range(3):
        y = 64 + k * 10; w = 30 + k * 14
        for sgn in (-1, 1):
            x0 = VX + sgn * (22 + k * 22)
            seat = s.rect(min(x0, x0 + sgn * w), y, max(x0, x0 + sgn * w), y + 6 + k * 2)
            s.fill(seat, hexc('8a1c24')); s.fill(seat & (s.Y < y + 2), hexc('b83038'))
            s.fill(s.rect(min(x0, x0 + sgn * w), y - 8 - k * 2, max(x0, x0 + sgn * w), y), hexc('6a1218'))
    s.fill(s.rect(VX - 8, 76, VX + 8, H), hexc('5a1a1e'))
    s.fill(s.rect(330, 50, 344, 70), hexc('10101a')); s.fill(s.disc(337, 46, 4), hexc('d8d0c8'))  # old lady silhouette
    return s

@scene
def t77_dining():
    s = Scene('snow77', 57); carriage(s, 57, windows=4)
    for k in range(3):
        y = 66 + k * 9; w = 60 + k * 30
        for sgn in (-1, 1):
            x0 = VX + sgn * 16; x1 = x0 + sgn * w
            s.fill(s.rect(min(x0, x1), y, max(x0, x1), y + 3), hexc('f0ece0')); s.fill(s.rect(min(x0, x1), y + 3, max(x0, x1), y + 5 + k), hexc('5a3a2a'))
            for j in range(3): s.fill(s.disc(x0 + sgn * (14 + j * w / 3.5), y, 1.6 + k * .3), hexc('d8c8a0'))
    s.fill(s.rect(80, 26, 120, 44), hexc('1e2a22')); s.fill(s.rect(84, 30, 116, 40) & (s.X.astype(int) % 4 < 2) & (s.Y.astype(int) % 4 == 0), hexc('e8e8e0'))  # chalkboard
    s.fill(s.rect(300, 40, 340, 70), hexc('3a2a24')); s.fill(s.disc(320, 40, 10) & (s.Y < 40), hexc('6a6a70'))  # stove pot
    s.glowfill(s.rect(306, 64, 334, 68), hexc('ff9040'), .9); s.lamps.append((320, 66, 40, hexc('ff9040'), .8))
    for i in range(6): s.fill(s.disc(318 + (i % 2) * 4, 30 - i * 3, 2.5 + i * .4), hexc('e8ecf8'), .25, lit=False)  # steam
    return s

@scene
def t77_third():
    s = Scene('snow77', 59); carriage(s, 59, wall='5a4030', windows=4)
    for k in range(3):
        y = 66 + k * 10; w = 46 + k * 20
        for sgn in (-1, 1):
            x0 = VX + sgn * (20 + k * 16); x1 = x0 + sgn * w
            s.fill(s.rect(min(x0, x1), y, max(x0, x1), y + 3 + k), hexc('6a4a30')); s.fill(s.rect(min(x0, x1), y - 9 - k * 2, max(x0, x1), y - 7 - k * 2), hexc('6a4a30'))
    r = np.random.default_rng(3)
    for _ in range(24):  # luggage piled
        x = r.integers(64, 346); y = r.integers(22, 34); w = r.integers(6, 14); h = r.integers(3, 6)
        s.fill(s.rect(x, y, x + w, y + h), hexc(r.choice(['5a4a3a', '6a5a40', '3a3a4a', '7a5a3a'])))
    s.fill(s.rect(196, 50, 214, 70), hexc('2a2220')); s.glowfill(s.rect(200, 60, 210, 66), hexc('ff8a30'), 1.0); s.lamps.append((205, 63, 60, hexc('ff8a30'), 1.0))
    s.people([(170, 82, 1.0), (180, 84, .8), (232, 82, 1.1), (100, 92, 1.3), (316, 92, 1.3), (328, 94, .9)], col='0c0a10')
    s.fill(s.rect(260, 52, 268, 60), hexc('c8b080')); s.fill(s.disc(264, 55, 2), hexc('ffffff'))  # birdcage
    return s

@scene
def t77_cargo():
    s = Scene('snow77', 61); carriage(s, 61, wall='2a2c3a', windows=2, lamps=False)
    s.t = dict(s.t, floor='2a2a36')
    r = np.random.default_rng(5)
    for _ in range(14):
        x = r.integers(62, 340); y = r.integers(48, 66); w = r.integers(12, 26); h = r.integers(8, 16)
        s.fill(s.rect(x, y, x + w, y + h), hexc('3a3430')); s.fill(s.rect(x, y, x + w, y + 1), hexc('8a9ab8'))
    for i, x in enumerate([120, 150, 178, 232, 262, 292, 320]):  # frozen hunters
        y = 82 + (i % 2) * 4; sc = 1.3 + (i % 3) * .1
        b = s.poly([(x - 4 * sc, y), (x - 3 * sc, y - 12 * sc), (x, y - 16 * sc), (x + 3 * sc, y - 12 * sc), (x + 4 * sc, y)]) | s.disc(x, y - 17 * sc, 2.6 * sc)
        s.fill(b, hexc('9ab8e0')); s.fill(b & (s.X > x), hexc('7a98c8'))
        s.fill(b & (s.noise(1, 1, 1, seed=i) > .6), hexc('e0ecff'), .6, lit=False)
        s.lamps.append((x, y - 10, 16, hexc('a0c0ff'), .3))
    s.lamps.append((205, 90, 70, hexc('e8f0ff'), .7)); s.glowfill(s.rect(204, 92, 207, 96), hexc('ffffff'), 1.2)  # phone light
    return s

@scene
def t77_conductor():
    s = Scene('snow77', 63); s.room(bx0=110, by0=14, bx1=300, by1=72, windows=1, win_kind='rect', win_y=(20, 56), floor_kind='planks')
    s.fill(s.rect(24, 18, 100, 62), hexc('e8dcc0'))  # route map on left wall
    s.fill((np.abs(np.hypot((s.X - 62) / 1.4, s.Y - 40) - 15) < 1) & s.rect(24, 18, 100, 62), hexc('3a2a20'))
    s.fill(s.line([(73, 30), (94, 22)]), hexc('8a7a6a'), .7)
    s.fill(s.disc(73, 30, 1.5), hexc('c83a3a'))
    s.desk_row(1, 68, 50, 8, color='4a3024'); s.fill(s.rect(196, 64, 204, 68), hexc('e8e4dc'))
    s.fill(s.rect(320, 46, 350, 76), hexc('2a2422')); s.glowfill(s.rect(326, 60, 344, 70), hexc('ff8a30'), 1.0); s.lamps.append((335, 66, 50, hexc('ff8a30'), .9))
    s.fill(s.rect(330, 38, 340, 46), hexc('6a6a70'))
    s.pendant(205, 6, r=40, k=.7)
    return s

@scene
def t77_engine():
    s = Scene('snow77', 65)
    s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('140e10')), (60, hexc('2a1814')), (H, hexc('1a1010'))]), lit=False)
    s.indoor = True
    f = s.rect(150, 26, 260, 86); s.fill(f, hexc('3a3a40')); s.fill(f & (s.Y.astype(int) % 8 == 0), hexc('2a2a30'))
    for x in (156, 254): s.fill(s.disc(x, 32, 1.5) | s.disc(x, 80, 1.5), hexc('6a6a70'))
    mouth = s.rect(176, 44, 234, 76) & ~((s.Y < 50) & ((s.X < 182) | (s.X > 228)))
    s.fill(mouth, hexc('100806')); s.glowfill(s.disc(205, 62, 11), hexc('ff4a2a'), 1.2); s.glowfill(s.disc(205, 62, 6), hexc('ffd0a0'), 1.3)
    s.lamps.append((205, 62, 150, hexc('ff5a30'), 1.6))
    for i, x in enumerate((60, 84, 108, 302, 326, 350)):  # gauges
        s.fill(s.disc(x, 36 + (i % 2) * 8, 8), hexc('2a2420')); s.fill(s.disc(x, 36 + (i % 2) * 8, 6.5), hexc('d8d0b8'))
        s.fill(s.line([(x, 36 + (i % 2) * 8), (x + 4, 32 + (i % 2) * 8)]), hexc('c83a3a'))
    s.fill(s.rect(0, 86, W, H), hexc('241816'))
    s.fill(s.rect(80, 70, 110, 86), hexc('4a2a20')); s.fill(s.rect(86, 66, 104, 70), hexc('1a1a22'))  # driver seat with cap
    s.fill(s.rect(300, 76, 330, 86), hexc('6a5a4a')); s.fill(s.disc(304, 74, 3) | s.disc(312, 74, 3) | s.disc(320, 74, 3), hexc('c8c0b0'))  # bowls
    return s

@scene
def t77_marker():
    s = Scene('snow77', 67); s.t = dict(s.t, sky=[(0, '5a6a90'), (40, '8a9ac0'), (80, 'c8d4ec'), (90, 'e0e8f8')], haze='c8d4ec')
    s.sky(clouds=False); s.ground(72, 'ground')
    s.fill(s.rect(0, 80, W, 82) | s.rect(0, 90, W, 92), hexc('6a7088'))
    n = s.noise(20, 6, 4, seed=9); s.fill(n > .5, hexc('f0f4ff'), .5, lit=False)
    sp = s.rect(150, 40, 154, 80); s.fill(sp, hexc('2a2a3a')); s.fill(s.rect(138, 30, 166, 42), hexc('e8e4d8')); s.fill(s.rect(146, 33, 150, 39) | s.rect(153, 33, 158, 39), hexc('2a2a3a'))
    lev = s.line([(230, 84), (246, 48)], 2); s.fill(lev, hexc('3a3a48')); s.fill(s.disc(246, 48, 3), hexc('3a3a48'))
    ice = s.poly([(222, 86), (226, 56), (238, 44), (254, 46), (258, 70), (252, 86)]); s.fill(ice, hexc('a8c4ec'), .55, lit=False)
    s.fill(s.disc(238, 56, 2.2) | s.rect(236, 58, 240, 72), hexc('2a3448'), .6)  # frozen figure
    s.rgb += (np.clip(1 - np.abs(s.X - 330) / 120, 0, 1) * np.clip(1 - s.Y / 100, 0, 1))[..., None] * hexc('ffffff') * .25
    s.snow(n=900, k=.9); s.nosnow = True
    s.lamps.append((246, 60, 60, hexc('ffe0a0'), .5))
    return s

@scene
def t77_dawn():
    s = Scene('snow77', 69); s.t = dict(s.t, sky=[(0, '060c22'), (40, '14204a'), (66, '3a4a7a'), (80, '8a8ab0'), (90, 'e8c8b0')], glow=(205, 96, 'ffd0a0', .6), stars=40)
    s.sky(cloud_y=(30, 54))
    for k, (amp, base, col) in enumerate([(10, 66, '2a3460'), (8, 74, '1c2448')]):
        ridge = base - amp * (np.sin(s.X / 37 + k) * .6 + np.sin(s.X / 13 + k * 3) * .4) ** 2
        m = s.Y > ridge; s.fill(m, hexc(col)); s.fill(m & (s.Y < ridge + 2), hexc('c8d0ec'), .7)
    s.ground(84, 'ground')
    st = s.rect(170, 62, 260, 84); s.fill(st, hexc('3a2a30')); s.fill(s.poly([(164, 63), (215, 48), (266, 63)]), hexc('e8eef8'))
    for x in (182, 202, 222, 242): s.glowfill(s.rect(x, 68, x + 8, 76), s.C('win'), .8); s.lamps.append((x + 4, 72, 30, s.C('win'), .6))
    s.fill(s.rect(110, 84, 330, 86), hexc('6a5a50')); s.fill(s.rect(130, 64, 133, 84), hexc('2a2420')); s.fill(s.rect(118, 58, 146, 66), hexc('e8e0c8'))
    s.fill(s.rect(122, 60, 142, 64) & (s.X.astype(int) % 5 < 3), hexc('3a2a20'))
    s.fill(s.rect(0, 88, W, 90) | s.rect(0, 96, W, 98), hexc('6a6e80'))
    t = s.rect(0, 64, 120, 88); s.fill(t, hexc('16182a'))
    for x in range(8, 110, 24): s.glowfill(s.rect(x, 70, x + 12, 78), s.C('win'), .6)
    s.people([(170, 88, .9), (180, 88, .8), (290, 88, .9), (300, 89, 1.0)], col='0a0c18')
    return s


# ===== 지상 서울 봄 낮 (막간, 에필로그) =====
def blossom(s, x, y, r, seed=0):
    m = s.disc(x, y, r) | s.disc(x - r * .7, y + r * .3, r * .7) | s.disc(x + r * .7, y + r * .3, r * .75)
    s.fill(s.rect(x - 1, y, x + 2, y + r * 2.4), hexc('6a5040'))
    s.fill(m, hexc('f4c8d8')); s.fill(m & (s.noise(1.5, 1.5, 2, seed=seed) > .55), hexc('fce4ec')); s.fill(m & (s.Y > y + r * .4), hexc('e0a8bc'), .6)

@scene
def seoul_clinic():
    s = Scene('seoul', 71); s.room(windows=2, win_kind='rect', win_y=(18, 50), floor_kind='tiles'); s.t = dict(s.t, floor='c8d0d8')
    for x in (40, 360):
        s.fill(s.rect(x - 34, 72, x + 34, 84), hexc('e8ecf4')); s.fill(s.rect(x - 34, 84, x + 34, 88), hexc('9aa4b8'))
        s.fill(s.rect(x - 36, 20, x + 36, 70) & (s.X.astype(int) % 5 < 4), hexc('dce8f0'), .8)  # curtain
    s.fill(s.rect(190, 56, 222, 72), hexc('f4f4f8')); s.fill(s.rect(194, 46, 218, 56), hexc('2a3448')); s.fill(s.rect(196, 48, 216, 54), hexc('6aa0d8'), lit=False)
    s.fill(s.line([(198, 52), (202, 50), (205, 53), (209, 49), (214, 51)]), hexc('e8f4ff'), lit=False)
    s.fill(s.rect(140, 30, 150, 40), hexc('e84a4a')); s.fill(s.rect(144, 31, 146, 39) | s.rect(141, 34, 149, 36), hexc('ffffff'))
    return s

@scene
def seoul_memorial():
    s = Scene('seoul', 73); s.sky(); s.skyline(64, 44, 75, .6, 'b1', .05, x0=0, x1=W, roofs=False)
    s.ground(70); s.fill(s.rect(0, 70, W, H) & (s.noise(4, 2, 2, seed=1) > .45), hexc('8ab870'), .9)
    s.fill(s.poly([(150, H), (180, 74), (230, 74), (260, H)]), hexc('d8ccb8'))
    for x, y, r in [(40, 46, 16), (110, 40, 18), (300, 42, 18), (372, 46, 16)]: blossom(s, x, y, r, seed=x)
    st = s.poly([(186, 82), (188, 50), (222, 50), (224, 82)]); s.fill(st, hexc('1e2028')); s.fill(st & (s.X < 192), hexc('3a3c48'))
    for k in range(12): s.fill(s.rect(194 + (k % 4) * 7, 56 + (k // 4) * 7, 199 + (k % 4) * 7, 57 + (k // 4) * 7), hexc('9a9cb0'))
    s.fill(s.rect(196, 82, 214, 86), hexc('8a8a90'))
    s.fill(s.disc(200, 80, 3), hexc('f4f0d8')); s.fill(s.disc(209, 80, 2.5), hexc('f8e890'))  # flowers
    s.fill(s.rect(290, 82, 340, 85), hexc('8a6a50')); s.fill(s.rect(292, 85, 294, 92) | s.rect(336, 85, 338, 92), hexc('5a4a40'))  # bench
    r = np.random.default_rng(2)
    for _ in range(70):
        x, y = r.integers(0, W), r.integers(0, H)
        s.fill(s.rect(x, y, x + 1, y + 1), hexc('fcd8e4'), .9, lit=False)
    return s

@scene
def seoul_laundry():
    s = Scene('seoul', 75); s.room(windows=1, win_kind='rect', win_y=(20, 50), floor_kind='tiles'); s.t = dict(s.t, floor='b8b0a0')
    for i in range(16):  # hanging clothes in plastic
        x = 66 + i * 9 + (i > 7) * 130
        if 140 < x < 270: continue
        s.fill(s.rect(x, 22, x + 7, 52), hexc(['3a4a6a', 'e8e8e8', '6a6a7a', 'b8a890'][i % 4]))
        s.fill(s.rect(x - 1, 20, x + 8, 56), hexc('f4f8ff'), .35, lit=False)
    s.fill(s.rect(60, 19, 350, 20), hexc('9a9aa0'))
    s.fill(s.rect(150, 60, 262, 74), hexc('a87a58')); s.fill(s.rect(150, 58, 262, 61), hexc('e8d8c0'))  # counter
    s.fill(s.rect(180, 54, 196, 58), hexc('d8dce8')); s.fill(s.poly([(180, 54), (196, 54), (198, 52), (184, 52)]), hexc('6a6a78'))  # iron
    for i in range(5): s.fill(s.disc(188 + i, 48 - i * 3, 2 + i * .4), hexc('ffffff'), .35, lit=False)
    s.fill(s.rect(230, 52, 244, 58), hexc('3a3a3a')); s.fill(s.rect(232, 53, 242, 56), hexc('c84a3a'))  # radio
    s.fill(s.rect(176, 24, 236, 34), hexc('f4f0e4')); s.fill(s.rect(180, 26, 232, 32) & (s.X.astype(int) % 5 < 3), hexc('3a5a9a'))  # sign
    return s

@scene
def seoul_roofday():
    s = Scene('seoul', 77); s.sky(); s.skyline(78, 40, 79, .5, 'b1', .08, wins=0, roofs=False)
    tw = s.poly([(300, 70), (303, -2), (311, -2), (314, 70)]); s.fill(tw, hexc('f8f8fc'), lit=False); s.fill(tw & (s.X > 308), hexc('d8dcec'), lit=False)
    s.fill(s.rect(0, 82, W, H), hexc('9a9aa4')); s.fill(s.rect(0, 80, W, 83), hexc('c8c8d0'))
    for x in range(0, W, 14): s.fill(s.rect(x, 70, x + 1, 82), hexc('6a6a78'))
    s.fill(s.rect(0, 70, W, 71), hexc('6a6a78'))
    blossom(s, 40, 60, 14, seed=4)
    s.fill(s.rect(330, 86, 352, 98), hexc('6a5040')); s.fill(s.rect(332, 84, 350, 86), hexc('4a3a30'))  # bin
    r = np.random.default_rng(7)
    for _ in range(90):
        x, y = r.integers(0, W), r.integers(0, H)
        s.fill(s.rect(x, y, x + 1, y + 1), hexc('fcd8e4'), .9, lit=False)
    return s

# ===== 78층 노을골 (끝나지 않는 노을) =====
def moon(s, x, y, r, chains=True, cracks=True):
    m = s.disc(x, y, r); s.fill(m, hexc('f2ecdc'), lit=False)
    s.fill(m & (s.noise(5, 5, 3, seed=11) > .58), hexc('d8ccb8'), lit=False)
    s.fill(m & (s.X - x + (s.Y - y) * .6 > r * .55), hexc('e0b8a0'), .6, lit=False)
    s.glowfill(m, hexc('fff4e0'), .25)
    if cracks:
        rr = np.random.default_rng(int(r * 7))
        for a in (.5, 2.2, 3.6, 5.3):
            px, py = x + np.cos(a) * r, y + np.sin(a) * r; pts = [(px, py)]
            ang = a + np.pi
            for k in range(4):
                ang += rr.uniform(-.7, .7); step = r * rr.uniform(.08, .14)
                px, py = px + np.cos(ang) * step, py + np.sin(ang) * step; pts.append((px, py))
                if k == 1: s.fill(s.line([(px, py), (px + np.cos(ang + 1) * step, py + np.sin(ang + 1) * step)]) & m, hexc('8a6a6a'), .8, lit=False)
            s.fill(s.line(pts) & m, hexc('6a4a4a'), .9, lit=False)
    return m

def bell_tower(s, x, base, top, w=12):
    t = s.poly([(x - w, base), (x - w + 2, top + 10), (x, top), (x + w - 2, top + 10), (x + w, base)])
    s.fill(t, s.C('b1')); s.fill(t & (s.X > x), s.C('b2'))
    s.fill(s.rect(x - 5, top + 12, x + 5, top + 20), s.C('b3')); s.fill(s.poly([(x - 3, top + 13), (x + 3, top + 13), (x + 4, top + 19), (x - 4, top + 19)]), hexc('a88a5a'))
    return t

def chains(s, x0, y0, pts):
    for (x1, y1) in pts:
        s.fill(s.line([(x0, y0), ((x0 + x1) / 2, max(y0, y1) + 4), (x1, y1)], 1), hexc('3a2a2a'))
        s.fill(s.line([(x0, y0), ((x0 + x1) / 2, max(y0, y1) + 4), (x1, y1)], 1) & (s.X.astype(int) % 3 == 0), hexc('c86a3a'), .8, lit=False)

def hanok_row(s, base, n, seed, scale=1.0, col='b2'):
    r = np.random.default_rng(seed)
    for i in range(n):
        x = r.integers(0, W); w = r.integers(18, 30) * scale; h = r.integers(8, 12) * scale
        s.fill(s.rect(x - w / 2, base - h, x + w / 2, base), s.C('wall') * .7)
        roof = s.poly([(x - w / 2 - 4 * scale, base - h + 1), (x - w / 2, base - h - 5 * scale), (x + w / 2, base - h - 5 * scale), (x + w / 2 + 4 * scale, base - h + 1)])
        s.fill(roof, s.C(col)); s.fill(roof & (s.Y > base - h - 1), s.C('b3'))
        if r.random() < .6: s.glowfill(s.rect(x - 2 * scale, base - h + 3 * scale, x + 2 * scale, base - h + 6 * scale), s.C('win'), .5)

@scene
def m78_hill():
    s = Scene('dusk78', 81); s.sky(cloud_y=(20, 44))
    s.glowfill(s.disc(320, 74, 14) & (s.Y < 74), hexc('ffd890'), .9)  # half-sunk sun
    moon(s, 180, 30, 26)
    chains(s, 180, 52, [(170, 66), (190, 66)])
    hanok_row(s, 82, 16, 3, .8)
    bell_tower(s, 180, 82, 58, 9)
    s.fill(s.poly([(0, H), (0, 84), (120, 88), (230, 92), (W, 86), (W, H)]), hexc('3a2838'))
    s.fill(s.poly([(0, H), (0, 88), (90, 92), (180, H)]), hexc('2a1c2a'))
    s.people([(60, 98, 1.3), (72, 99, 1.2), (330, 96, 1.2), (344, 97, 1.1)], col='120c16')
    return s

@scene
def m78_house():
    s = Scene('dusk78', 83); s.room(windows=0, floor_kind='planks')
    bx0, by0, bx1, by1 = s.box[:4]
    door = s.rect(bx0 + 20, by0 + 6, bx1 - 20, by1)
    s.fill(door, hexc('f4d8b0'), lit=False); s.glowfill(door, hexc('ffb880'), .4)
    s.fill(door & ((s.X.astype(int) % 10 == 0) | (s.Y.astype(int) % 9 == 0)), hexc('6a4030'))
    s.fill(door & ~s.rect(bx0 + 20, by0 + 6, (bx0 + bx1) / 2 - 10, by1) & ~s.rect((bx0 + bx1) / 2 + 10, by0 + 6, bx1 - 20, by1), hexc('ffb880'), .0)
    gap = s.rect((bx0 + bx1) / 2 - 10, by0 + 6, (bx0 + bx1) / 2 + 10, by1)
    s.fill(gap, s.vgrad([(by0, hexc('7a2f4e')), (by1, hexc('f0a05a'))]), lit=False)
    s.fill(s.disc((bx0 + bx1) / 2, by0 + 20, 8) & gap, hexc('f2ecdc'), lit=False)
    s.fill(s.rect(170, 76, 240, 80), hexc('5a3a28')); s.fill(s.rect(176, 80, 180, 88) | s.rect(230, 80, 234, 88), hexc('3a2418'))  # low table
    s.fill(s.disc(196, 74, 3) | s.disc(214, 74, 3), hexc('e8e0d0'))
    s.lamps.append((205, 40, 140, hexc('ffa060'), .8))
    return s

@scene
def m78_plaza():
    s = Scene('dusk78', 85); s.sky(cloud_y=(18, 36))
    moon(s, 205, 18, 34)
    chains(s, 205, 46, [(180, 54), (230, 54), (205, 52)])
    hanok_row(s, 74, 12, 5, 1.1)
    bell_tower(s, 205, 80, 46, 14)
    s.ground(80, 'ground')
    for x in range(30, W, 34):  # lantern strings
        s.fill(s.line([(x, 54), (x + 34, 54)]), hexc('2a1a1a'), .6); s.glowfill(s.disc(x + 17, 57, 2), hexc('ff8a50'), 1.0); s.lamps.append((x + 17, 57, 18, hexc('ff8a50'), .5))
    s.fill(s.rect(60, 86, 150, 90) | s.rect(260, 86, 350, 90), hexc('b8a070'))  # mats
    s.people([(90, 94, 1.1), (110, 96, 1.2), (290, 95, 1.2), (320, 94, 1.1), (180, 88, .9)], col='140c16')
    return s

@scene
def m78_belltop():
    s = Scene('dusk78', 87); s.sky(clouds=False)
    moon(s, 205, -40, 110)
    chains(s, 205, 70, [(120, 30), (290, 30), (205, 40)])
    s.fill(s.rect(0, 74, W, H), hexc('4a3442')); s.fill(s.rect(0, 72, W, 75), hexc('6a4a52'))
    for x in (40, 370): s.fill(s.rect(x - 6, 20, x + 6, 74), s.C('b1'))
    b = s.poly([(178, 74), (186, 44), (205, 38), (224, 44), (232, 74)]); s.fill(b, hexc('8a6a3a')); s.fill(b & (s.X < 196), hexc('c8a060')); s.fill(b & (s.X > 218), hexc('5a4022'))
    s.fill(s.rect(176, 72, 234, 75), hexc('6a5030'))
    s.fill(s.rect(260, 80, 300, 90), hexc('3a2a2a')); s.people([(280, 82, 1.4)], col='140c16')
    s.lamps.append((205, 20, 160, hexc('fff0e0'), .6))
    return s

@scene
def m78_forge():
    s = Scene('dusk78', 89); s.room(windows=1, win_kind='rect', win_y=(18, 40), floor_kind='planks'); s.t = dict(s.t, floor='3a2a2a', amb=.6)
    s.fill(s.rect(280, 40, 340, 74), hexc('4a3a34')); s.glowfill(s.rect(292, 52, 328, 66), hexc('ff7a30'), 1.2); s.lamps.append((310, 60, 110, hexc('ff7030'), 1.4))
    s.fill(s.poly([(276, 40), (344, 40), (330, 20), (290, 20)]), hexc('3a2a2a'))
    s.fill(s.poly([(150, 70), (180, 70), (176, 64), (194, 62), (190, 66), (178, 76), (152, 76)]), hexc('3a3a44'))  # anvil
    for i in range(7):  # chains on left wall
        y0 = 24 + i * 6
        for j in range(5): s.fill(np.abs(np.hypot((s.X - (30 + j * 14)) / 1.6, s.Y - y0) - 2.5) < .8, hexc('6a5a5a'))
    s.fill(s.rect(212, 70, 232, 84), hexc('4a6a8a')); s.fill(s.rect(214, 70, 230, 72), hexc('8ac0e8'), lit=False)  # water tub
    return s

@scene
def m78_starhill():
    s = Scene('dusk78', 91); s.sky(cloud_y=(22, 40))
    s.glowfill(s.disc(60, 76, 14) & (s.Y < 76), hexc('ffd890'), .9)
    moon(s, 330, 24, 16, cracks=True)
    s.fill(s.poly([(0, H), (0, 78), (120, 70), (260, 72), (W, 80), (W, H)]), hexc('4a3442'))
    s.fill(s.poly([(0, H), (0, 78), (120, 70), (260, 72), (W, 80), (W, H)]) & (s.noise(4, 2, 2, seed=3) > .55), hexc('5a4050'))
    d = s.poly([(160, 64), (250, 64), (260, 70), (150, 70)]); s.fill(d, hexc('8a6a4a')); s.fill(d & (s.noise(.6, 2, 1, seed=1) > .7), hexc('2a1a1a'))
    s.fill(s.rect(198, 70, 212, 84), hexc('5a4030'))
    s.people([(206, 64, .8)], col='140c16')
    return s

@scene
def m78_pond():
    s = Scene('dusk78', 93); s.sky(cloud_y=(20, 40))
    s.glowfill(s.disc(205, 66, 14) & (s.Y < 66), hexc('ffd890'), .9)
    moon(s, 130, 20, 22)
    water = s.rect(0, 66, W, 86); s.fill(water, s.vgrad([(66, hexc('c4513f')), (86, hexc('3a2350'))]), lit=False)
    s.fill(water & (s.noise(12, 1, 2, seed=2) > .6) & (s.Y % 2 == 0), hexc('ffd08a'), .5, lit=False)
    s.fill(s.disc(130, 76, 10) & water, hexc('f2ecdc'), .35, lit=False)
    s.fill(s.rect(0, 86, W, H), hexc('3a2a32')); s.fill(s.rect(0, 85, W, 87), hexc('6a4a4a'))
    for x in (40, 90, 330, 380): s.fill(s.line([(x, 86), (x + 2, 74)]) | s.line([(x + 3, 86), (x + 6, 76)]), hexc('2a1a22'))  # reeds
    return s

@scene
def m78_starnight():
    s = Scene('night78', 95); s.sky(cloud_y=(30, 44))
    for _ in range(40):
        x, y = s.rng.integers(0, W), s.rng.integers(0, 50)
        s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('ffffff'), .9)
    s.fill((np.abs((s.X - 205) * .3 + (s.Y - 30)) < 8) & (s.noise(6, 3, 3, seed=5) > .5), hexc('8a8ac8'), .1, lit=False)  # milky way
    moon(s, 330, 58, 12)
    s.fill(s.poly([(0, H), (0, 78), (120, 70), (260, 72), (W, 80), (W, H)]), hexc('1a1e2e'))
    d = s.poly([(160, 64), (250, 64), (260, 70), (150, 70)]); s.fill(d, hexc('4a3a3a'))
    s.fill(s.rect(198, 70, 212, 84), hexc('2a2024'))
    s.people([(206, 64, .8), (90, 80, 1.0), (120, 78, .9), (300, 84, 1.1)], col='06060e')
    s.lamps.append((330, 58, 90, hexc('e8e8ff'), .6))
    return s

# ===== 79층 앙코르 극장 (진홍과 금) =====
def chandelier(s, x, y, r=10):
    s.fill(s.line([(x, 0), (x, y - 4)]), hexc('8a6a30'))
    m = s.poly([(x - r, y), (x + r, y), (x + r * .5, y + 5), (x - r * .5, y + 5)]); s.fill(m, hexc('c89a40'))
    for k in range(-2, 3): s.glowfill(s.rect(x + k * r * .4, y - 3, x + k * r * .4 + 1, y), hexc('fff0c0'), 1.3)
    s.lamps.append((x, y, 70, hexc('ffd890'), .9))

def curtain(s, x0, x1, y0, y1, col='9a1a2a', drape=0):
    m = s.rect(x0, y0, x1, y1)
    if drape: m &= s.Y < y0 + drape + np.abs(np.sin((s.X - x0) / max(1, x1 - x0) * np.pi * 3)) * 6
    s.fill(m, hexc(col)); s.fill(m & (np.sin(s.X * .7) > .4), hexc(col) * .75); s.fill(m & (np.sin(s.X * .7) < -.7), hexc(col) * 1.25)
    return m

@scene
def s79_lobby():
    s = Scene('theatre', 101); s.room(windows=0, floor_kind='carpet')
    bx0, by0, bx1, by1 = s.box[:4]
    for i, x in enumerate((140, 180, 230, 270)):
        f = s.rect(x - 12, 26, x + 12, 50); s.fill(f, hexc('d8a848')); s.fill(s.rect(x - 10, 28, x + 10, 48), hexc('3a2a2a'))
        s.fill(s.rect(x - 8, 40, x + 8, 44), hexc('6a6a80')); s.fill(s.disc(x - 3, 40, 2), hexc('c8c0d0'))
    s.fill(s.rect(190, 52, 220, 72), hexc('2a0a10')); s.fill(s.rect(190, 52, 220, 54), hexc('d8a848'))  # door
    for x in (100, 205, 310): chandelier(s, x, 12, 12)
    s.people([(205, 92, .6)], col='2a1a10')  # prompter
    return s

@scene
def s79_stage():
    s = Scene('theatre', 103)
    s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('12060a')), (H, hexc('1e0a10'))]), lit=False)
    stage = s.rect(40, 18, 370, 76); s.fill(stage, hexc('2a1418'))
    s.fill(s.rect(150, 30, 160, 76) | s.rect(250, 30, 260, 76), hexc('6a6060'))  # stone pillars of set
    s.fill(s.poly([(120, 76), (170, 50), (220, 60), (290, 76)]), hexc('5a5050'))  # rubble
    curtain(s, 40, 370, 18, 40, drape=10)
    curtain(s, 20, 60, 10, 80); curtain(s, 350, 390, 10, 80)
    s.fill(s.rect(0, 0, W, 12), hexc('6a1a26')); s.fill(s.rect(0, 10, W, 13), hexc('d8a848'))
    s.fill(s.rect(30, 76, 380, 80), hexc('3a2010')); s.fill(s.rect(30, 76, 380, 77), hexc('d8a848'))
    for x in range(60, 360, 24): s.glowfill(s.rect(x, 74, x + 4, 76), hexc('fff0c0'), 1.0); s.lamps.append((x + 2, 74, 26, hexc('ffe0a0'), .5))
    s.fill(s.poly([(195, 80), (215, 80), (212, 74), (198, 74)]), hexc('1a0a0a')); s.glowfill(s.rect(204, 76, 206, 78), hexc('ffd080'), 1.2)  # prompter box
    for k in range(4):
        for x in range(0, W, 12): s.fill(s.disc(x + (k % 2) * 6, 86 + k * 5, 4), hexc('0a0406'))  # audience heads
    s.lamps.append((205, 46, 80, hexc('fff4d8'), 1.2))
    s.indoor = True
    return s

@scene
def s79_backstage():
    s = Scene('theatre', 105); s.t = dict(s.t, amb=.55); s.room(windows=0, floor_kind='planks', wall='2a0e14')
    for i, x in enumerate(range(70, 350, 22)):
        s.fill(s.line([(x, 0), (x + (i % 3 - 1) * 3, 70)]), hexc('8a7a5a'), .8)
        if i % 3 == 0: s.fill(s.rect(x - 4, 44 + (i % 2) * 10, x + 5, 54 + (i % 2) * 10), hexc('3a3a44'))  # counterweights
    s.fill(s.disc(205, 10, 10), hexc('5a4a3a')); s.fill(s.disc(205, 10, 3), hexc('2a2020'))  # pulley
    for x in (130, 280):
        s.fill(s.rect(x - 7, 10, x + 7, 90), hexc('3a2026'))
        s.glowfill(s.rect(x - 4, 60, x + 4, 66), hexc('6ab0ff'), .9); s.lamps.append((x, 63, 30, hexc('6ab0ff'), .7))  # mana bombs
    s.people([(240, 92, 1.3), (260, 94, 1.2)], col='0e0608')
    s.lamp(40, 40, 40, .7, post=False)
    return s

@scene
def s79_box():
    s = Scene('theatre', 107)
    s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('0e0408')), (H, hexc('1a080c'))]), lit=False); s.indoor = True
    curtain(s, 0, 70, 0, H, col='c8a040'); curtain(s, 340, W, 0, H, col='c8a040')
    for k in range(5):
        for x in range(70, 340, 10): s.fill(s.disc(x + (k % 2) * 5, 60 + k * 9, 3), hexc('2a0a10'), .9)
    s.fill(s.rect(70, 70, 340, 76), hexc('6a1a26')); s.fill(s.rect(70, 68, 340, 71), hexc('d8a848'))  # balcony rail
    s.fill(s.rect(150, 78, 260, H), hexc('3a2418')); s.fill(s.rect(150, 78, 260, 80), hexc('5a3a28'))  # desk
    r = np.random.default_rng(9)
    for _ in range(26):
        x, y = r.integers(110, 300), r.integers(80, 100)
        s.fill(s.rect(x, y, x + 5, y + 3), hexc('e8e0c8'))
    s.glowfill(s.rect(240, 72, 242, 78), hexc('ffd080'), 1.3); s.lamps.append((241, 74, 70, hexc('ffc070'), 1.1))
    s.fill(s.rect(180, 50, 200, 78), hexc('c8c8d8'), .35, lit=False); s.fill(s.disc(190, 46, 6), hexc('e8e8f0'), .4, lit=False)  # ghost
    return s

@scene
def s79_dressing():
    s = Scene('theatre', 109); s.room(windows=0, floor_kind='planks', wall='4a1a22')
    for x in (130, 205, 280):
        m = s.rect(x - 20, 30, x + 20, 58); s.fill(m, hexc('8a8aa0')); s.fill(m & (s.X < x - 10), hexc('a8a8c0'))
        for k in range(10):
            a = k / 10 * 2 * np.pi; px, py = x + np.cos(a) * 22, 44 + np.sin(a) * 16
            on = k % 3 != 0
            s.glowfill(s.disc(px, py, 1.2), hexc('fff0c0') if on else hexc('4a4040'), 1.0 if on else .3)
            if on: s.lamps.append((px, py, 14, hexc('ffe0a0'), .25))
        s.fill(s.rect(x - 24, 60, x + 24, 64), hexc('5a3a28'))
    for i, x in enumerate((40, 70, 340, 370)):  # hanging puppets
        s.fill(s.line([(x, 0), (x, 20)]) | s.line([(x - 6, 0), (x - 4, 30)]) | s.line([(x + 6, 0), (x + 4, 30)]), hexc('c8c0b0'), .6)
        b = s.poly([(x - 5, 52), (x - 4, 26), (x, 22), (x + 4, 26), (x + 5, 52)]) | s.disc(x, 19, 3.5)
        s.fill(b, hexc(['e8e0d0', '6a2a3a', '3a3a5a', 'c8a040'][i]))
    s.fill(s.rect(200, 64, 212, 80), hexc('f4f0ec')); s.fill(s.disc(206, 60, 3.5), hexc('c8a888'))  # Lumi at mirror
    return s

#NEW
if __name__ == "__main__":
  for name, f in S.items():
    if ONLY and name not in ONLY: continue
    sc = f(); sc.finish(f'{OUT}/{name}.png')
print('ok', len(S))

