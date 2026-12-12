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

# ===== 77층 흑종성 (노을) =====
@scene
def k77_street():
    s = Scene('k77', 21); s.street(wins=.35, banners='0e0a16')
    for x, y in [(60, 60), (350, 60), (130, 66), (280, 66)]: s.lamp(x, y, 34, 1.0, scale=1.3 if x in (60, 350) else .9)
    s.people([(170, 92, 1.0), (180, 90, .9), (230, 91, 1.0), (240, 93, 1.1), (200, 84, .7), (212, 84, .7)], col='0c0912')
    return s
@scene
def k77_nave():
    s = Scene('k77', 23)
    s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('120e22')), (50, hexc('231a38')), (64, hexc('2c2040')), (H, hexc('140f20'))]), lit=False)
    for dx in (-14, 0, 14):
        m = s.poly([(VX + dx - 3, 54), (VX + dx - 3, 26), (VX + dx, 21), (VX + dx + 3, 26), (VX + dx + 3, 54)])
        s.glowfill(m, hexc('c83c44') if dx else hexc('ff8a50'), .55)
    fy = lambda x: VY + 10 + abs(x - VX) / 205 * 46
    cols = [10, 62, 104, 136, 160, 177]
    for sgn in (-1, 1):
        for i, d in enumerate(cols):
            x = VX + sgn * (205 - d); w = max(2, int(18 - i * 3.2)); f = fy(x)
            col = hexc('2e2742') * (1 - (.35 + i * .12) * .5) + hexc('4a2c48') * (.35 + i * .12) * .5
            s.fill(s.rect(x - w / 2, 0, x + w / 2, f), col)
            if i < len(cols) - 1:
                x2 = VX + sgn * (205 - cols[i + 1]); xm = (x + x2) / 2; ww = max(1.5, (8 - i * 1.3) / 2); top = 8 + i * 4; bot = 30 + i * 3
                win = s.poly([(xm - ww, bot), (xm - ww, top + ww), (xm, top), (xm + ww, top + ww), (xm + ww, bot)])
                s.glowfill(win, hexc('ff6a48') if i % 2 == 0 else hexc('d8405a'), .8 - i * .1)
                if sgn < 0 and i < 4:
                    sh = s.poly([(xm - ww, bot), (xm + ww, top + 4), (xm + 40, H), (xm + 10, H)]); s.rgb += (sh * .09)[..., None] * hexc('ff7050')
    fl = s.Y > np.vectorize(fy)(s.X); s.fill(fl, hexc('1e1830'))
    u = (s.X - VX) / np.maximum(s.Y - VY, 1) * 10; v = 120 / np.maximum(s.Y - VY, 1)
    s.fill(fl & ((np.floor(u) + np.floor(v * 2)) % 2 == 0), hexc('3a3052'), .9)
    s.fill(fl & (np.abs(s.X - VX) < (s.Y - VY) * .5), hexc('5a1a2a'), .8)  # red carpet
    for k in range(4):  # pews
        y = 70 + k * 8; w = 40 + k * 22
        for sgn in (-1, 1):
            s.fill(s.rect(VX + sgn * (14 + k * 6) - (w if sgn < 0 else 0), y, VX + sgn * (14 + k * 6) + (0 if sgn < 0 else w), y + 3 + k), hexc('1a1222'))
    s.fill(s.poly([(190, 62), (220, 62), (224, 68), (186, 68)]), hexc('0e0a14'))  # coffin
    for x in (150, 260): s.lamp(x, 60, 40, .9, scale=1.2)
    return s
@scene
def k77_room():
    s = Scene('k77', 25); s.room(windows=1, win_kind='arch', win_y=(14, 58), floor_kind='planks')
    s.desk_row(1, 70, 64, 9, color='3a2620'); s.shelves(-1, '3a2a28')
    s.fill(s.poly([(300, 30), (306, 30), (306, 66), (303, 62), (300, 66)]), hexc('0e0a16'))
    s.fill(s.rect(296, 16, 310, 70) & ~s.rect(297, 17, 309, 69), hexc('2a1c20'))
    s.glowfill(s.rect(190, 64, 192, 70), hexc('ffd890'), 1.1); s.lamps.append((191, 66, 40, s.C('lamp'), 1.0))
    s.fill(s.rect(212, 66, 226, 70), hexc('e8dcc0')); s.fill(s.rect(214, 67, 224, 68), hexc('8a7a6a'))
    return s
@scene
def k77_tower():
    s = Scene('k77', 27); s.sky(cloud_y=(30, 50)); s.skyline(80, 52, 29, .45, color='b2', spires=.3, wins=30)
    s.fill(s.disc(205, 52, 40) | s.rect(165, 52, 246, H), np.zeros(3), 0)
    m = ~(s.rect(165, 52, 246, 90) | s.disc(205.5, 52, 40.5))
    s.fill(m, s.C('wall2')); s.fill(m & (s.noise(5, 3, 2, seed=5) > .6), s.C('wall'), .7)
    s.fill(m & (s.Y.astype(int) % 6 == 0), s.C('b3'), .4)
    s.fill(s.rect(165, 88, 246, 92), s.C('b3'))
    s.fill(s.rect(204, 12, 206, 90) | s.rect(165, 50, 246, 52), s.C('b3'))
    s.fill(s.rect(60, 80, 140, 100), hexc('2a1a22')); s.fill(s.rect(62, 76, 138, 82), hexc('d8ccc0'))  # bed
    s.fill(s.rect(300, 60, 360, 100), hexc('2a1c1c')); s.lamp(330, 56, 40, .8, post=False)
    s.lamps.append((205, 70, 120, hexc('ff8a60'), .5))
    return s
@scene
def k77_barracks():
    s = Scene('k77', 29); s.room(windows=3, win_kind='rect', win_y=(18, 40), floor_kind='planks')
    for x in (40, 110, 300, 370):
        s.fill(s.rect(x - 18, 70, x + 18, 84), hexc('2a2026')); s.fill(s.rect(x - 18, 68, x + 18, 72), hexc('8a8070'))
    for x in (150, 180, 230, 260):
        s.fill(s.rect(x - 3, 40, x + 3, 66), hexc('3a3a48')); s.fill(s.disc(x, 38, 3), hexc('4a4a58')); s.fill(s.rect(x - 1, 44, x + 1, 60), hexc('8a8aa0'))
    s.fill(s.poly([(196, 14), (214, 14), (214, 60), (205, 54), (196, 60)]), hexc('0e0a16')); s.fill(s.rect(203, 24, 207, 28), hexc('c8c0b0'))
    s.pendant(120, 10); s.pendant(290, 10)
    return s

# ===== 지상 서울 낮 =====
@scene
def seoul_river():
    s = Scene('seoul', 31); s.sky(); s.skyline(62, 40, 33, .55, 'b1', .05, x0=0, x1=W, roofs=False)
    tw = s.poly([(196, 64), (199, -2), (211, -2), (214, 64)]); s.fill(tw, hexc('f8f8fc'), lit=False); s.fill(tw & (s.X > 207), hexc('d8dcec'), lit=False)
    s.fill(s.rect(0, 64, W, 76), hexc('6aa0c8'), lit=False); s.fill(s.rect(0, 64, W, 76) & (s.noise(10, 1, 2, seed=2) > .6) & (s.Y % 2 == 0), hexc('d8f0ff'), .7, lit=False)
    s.fill(s.rect(0, 62, W, 64), hexc('8a8890'))
    for x in range(0, W, 22): s.fill(s.rect(x, 62, x + 2, 70), hexc('7a7880'))
    g = s.ground(76, 'ground'); s.fill(s.rect(0, 76, W, H) & (s.noise(4, 2, 2, seed=1) > .5), hexc('8ab870'), .9)
    s.fill(s.rect(0, 86, W, 94), hexc('c8c0b0'))
    for x in (40, 130, 280, 370): s.fill(s.disc(x, 72, 10) | s.disc(x + 6, 76, 8), hexc('f4c8d8')); s.fill(s.rect(x, 76, x + 2, 88), hexc('6a5040'))
    s.people([(170, 92, 1.2), (180, 93, 1.1), (300, 96, 1.3), (90, 98, 1.4)], col='4a4a5a')
    return s
@scene
def seoul_street():
    s = Scene('seoul', 33); s.street(wins=.0, signs=['e84a4a', '4a7ae8', 'f0c040', '3ab070'], awnings=['d84a4a', '3a7ac8', '3a9a6a'])
    s.people([(100, 100, 1.4), (118, 96, 1.2), (300, 98, 1.3), (190, 86, .9), (226, 84, .8), (250, 88, 1.0)], col='5a5a6a')
    return s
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
def seoul_shop():
    s = Scene('seoul', 37); s.room(windows=2, win_kind='rect', win_y=(20, 48), floor_kind='tiles')
    s.fill(s.rect(118, 52, 292, 72), hexc('a87050'))  # counter
    s.fill(s.rect(118, 50, 292, 53), hexc('d8b890'))
    for x in (150, 180, 230, 260): s.fill(s.disc(x, 48, 4), hexc('f0f0f0')); s.fill(s.rect(x - 4, 47, x + 5, 49), hexc('c8c8c8'))
    for x in (60, 350):
        s.fill(s.rect(x - 26, 78, x + 26, 82), hexc('9a6a48')); s.fill(s.rect(x - 24, 82, x - 22, 96) | s.rect(x + 22, 82, x + 24, 96), hexc('6a4a34'))
        s.fill(s.disc(x - 8, 77, 4) | s.disc(x + 8, 77, 4), hexc('f4f4f0'))
    s.fill(s.rect(180, 18, 230, 26), hexc('f0e8d8')); s.fill(s.rect(184, 20, 226, 24) & (s.X.astype(int) % 4 < 2), hexc('4a3a30'))
    s.pendant(150, 10, k=.5); s.pendant(260, 10, k=.5)
    return s
@scene
def seoul_room():
    s = Scene('seoul', 39); s.room(windows=1, win_kind='rect', win_y=(18, 52), floor_kind='planks')
    s.fill(s.rect(20, 70, 120, 92), hexc('6a7aa8')); s.fill(s.rect(20, 66, 120, 72), hexc('f0f0f4'))  # bed
    s.fill(s.rect(290, 50, 360, 74), hexc('8a6a50')); s.fill(s.rect(296, 40, 320, 50), hexc('f0ece0')); s.fill(s.rect(298, 42, 318, 48), hexc('a8b8d0'))
    s.fill(s.rect(140, 26, 156, 44), hexc('f8f4ec')); s.fill(s.rect(142, 28, 154, 40), hexc('7a9ad8')); s.fill(s.disc(148, 33, 3), hexc('2a2230'))
    s.shelves(-1, '8a6a50')
    return s

# ===== 지상 서울 밤 (막간3 불꽃놀이) =====
def fireworks(s, spots):
    for x, y, r, c in spots:
        a = np.arctan2(s.Y - y, s.X - x); d = np.hypot(s.X - x, s.Y - y)
        m = (d < r) & (d > r * .25) & (np.abs(((a / (2 * np.pi) * 18) % 1) - .5) < .14)
        s.glowfill(m, hexc(c), .9); s.glowfill(s.disc(x, y, 1.2), hexc('ffffff'), 1.0)
@scene
def seoul_fireworks():
    s = Scene('seoulnight', 41); s.sky(clouds=False)
    fireworks(s, [(90, 22, 14, 'ff8ab0'), (150, 14, 10, 'ffd070'), (300, 18, 16, '8ad0ff'), (360, 30, 9, 'b090ff')])
    s.skyline(62, 40, 43, .45, 'b1', .05, wins=80, roofs=False)
    tw = s.poly([(196, 64), (199, -2), (211, -2), (214, 64)]); s.fill(tw, hexc('c8ccec'), lit=False); s.fill(tw & (s.X > 207), hexc('9aa0c8'), lit=False)
    s.fill(s.rect(0, 64, W, 80), hexc('141c3a'), lit=False)
    refl = s.rect(0, 64, W, 80) & (s.noise(10, 1, 2, seed=2) > .58) & (s.Y % 2 == 0)
    s.fill(refl, hexc('ff9ac0'), .35, lit=False)
    s.ground(80, 'ground')
    for x in range(20, W, 36): s.lamp(x, 70, 22, .6, scale=.8)
    s.people([(100, 100, 1.4), (112, 99, 1.3), (300, 98, 1.3), (316, 100, 1.4), (190, 92, 1.0), (240, 94, 1.1)], col='0a0c18')
    return s
@scene
def seoul_tent():
    s = Scene('seoulnight', 43); s.sky(clouds=False); fireworks(s, [(330, 18, 14, 'ffd070'), (60, 12, 10, '8ad0ff')])
    s.skyline(66, 48, 45, .5, 'b1', .05, wins=50, roofs=False); s.ground(74)
    t = s.poly([(120, 92), (150, 40), (260, 40), (290, 92)]); s.fill(t, hexc('3a4a8a')); s.fill(t & (s.X > 230), hexc('2a3670'))
    s.fill(s.poly([(150, 40), (205, 26), (260, 40)]), hexc('4d63ac'))
    s.glowfill(s.poly([(180, 92), (186, 56), (224, 56), (230, 92)]), hexc('ffd090'), .6); s.lamps.append((205, 74, 60, hexc('ffc070'), 1.0))
    s.fill(s.rect(196, 44, 214, 50), hexc('e8ecff'))
    for x in (60, 350): s.lamp(x, 66, 30, .8)
    s.people([(196, 88, 1.0), (214, 88, 1.0), (80, 98, 1.3)], col='0a0c18')
    return s
@scene
def seoul_rooftop():
    s = Scene('seoulnight', 47); s.sky(clouds=False); fireworks(s, [(120, 26, 18, 'ff8ab0'), (280, 16, 12, 'b090ff')])
    s.skyline(80, 34, 49, .4, 'b1', .1, wins=120, roofs=False)
    s.fill(s.rect(0, 82, W, H), hexc('3a3c50')); s.fill(s.rect(0, 80, W, 83), hexc('5a5c70'))
    for x in range(0, W, 8): s.fill(s.rect(x, 70, x + 1, 82), hexc('6a6c80'))
    s.fill(s.rect(0, 70, W, 71), hexc('6a6c80'))
    s.people([(180, 100, 1.5), (230, 100, 1.5)], col='0a0c18')
    return s

# ===== 78층 해송 기숙학교 (비 오는 흐린 저녁) =====
@scene
def s78_gate():
    s = Scene('school', 51); s.sky(cloud_y=(14, 30)); s.skyline(60, 46, 53, .5, 'b1', 0, roofs=False)
    b = s.rect(90, 26, 320, 78); s.fill(b, s.C('wall')); s.fill(b & (s.X > 300), s.C('wall2'))
    s.fill(s.poly([(84, 28), (205, 12), (326, 28)]), s.C('b3'))
    for x in range(100, 310, 14):
        for y in (34, 50):
            lit = (x * 7 + y) % 5 == 0
            if lit: s.glowfill(s.rect(x, y, x + 8, y + 9), s.C('win'), .5)
            else: s.fill(s.rect(x, y, x + 8, y + 9), hexc('2a3434'))
    s.fill(s.rect(196, 4, 214, 16), s.C('wall')); s.fill(s.disc(205, 10, 4), hexc('e8e8d8')); s.fill(s.line([(205, 10), (205, 7)]) | s.line([(205, 10), (207, 11)]), hexc('2a2a2a'))
    s.ground(78, 'ground'); s.fill(s.rect(0, 78, W, H) & (s.Y.astype(int) % 3 == 0) & (s.noise(6, 1, 1, seed=3) > .55), hexc('8a9a98'), .5)
    for x in (40, 370): s.fill(s.rect(x - 8, 40, x + 8, 90), hexc('3a3a3a')); s.fill(s.rect(x - 10, 38, x + 10, 42), hexc('2a2a2a'))
    s.fill(s.rect(48, 56, 362, 58) | s.rect(48, 70, 362, 72), hexc('2a2a2a'))
    for x in range(52, 360, 6): s.fill(s.rect(x, 50, x + 1, 90), hexc('2a2a2a'))
    s.fill(s.rect(30, 50, 50, 54), hexc('c8c0a0')); s.lamp(110, 64, 30, .7); s.lamp(300, 64, 30, .7)
    return s
@scene
def s78_corridor():
    s = Scene('school', 53); s.room(bx0=180, by0=30, bx1=230, by1=62, windows=1, win_kind='rect', win_y=(36, 54))
    bx0, by0, bx1, by1 = s.box[:4]
    for k in range(4):
        t0 = .12 + k * .2
        for sgn in (-1, 1):
            xa = (1 - t0) * (0 if sgn < 0 else W) + t0 * (bx0 if sgn < 0 else bx1); xb = (1 - t0 - .07) * (0 if sgn < 0 else W) + (t0 + .07) * (bx0 if sgn < 0 else bx1)
            ya0 = (1 - t0) * 10 + t0 * (by0 + 4); ya1 = (1 - t0) * H + t0 * by1
            yb0 = (1 - t0 - .07) * 10 + (t0 + .07) * (by0 + 4); yb1 = (1 - t0 - .07) * H + (t0 + .07) * by1
            d = s.poly([(xa, ya0), (xb, yb0), (xb, yb1), (xa, ya1)]); s.fill(d, hexc('5a4a3a'))
            s.fill(s.rect(min(xa, xb) - 1, ya0 - 5, max(xa, xb) + 1, ya0 - 2), hexc('e8e4d0'))
    for i, y in enumerate([4, 14, 22]):
        w = 60 - i * 18; s.glowfill(s.rect(VX - w / 2, y, VX + w / 2, y + 2), hexc('e0e8d0') if i != 1 else hexc('9aa090'), .45 if i != 1 else .1)
        s.lamps.append((VX, y + 3, 50 - i * 12, hexc('e0e8c8'), .5 if i != 1 else .1))
    return s
@scene
def s78_dorm():
    s = Scene('school', 55); s.room(windows=1, win_kind='rect', win_y=(16, 50), floor_kind='planks')
    for x in (60, 350):
        s.fill(s.rect(x - 40, 30, x + 40, 34) | s.rect(x - 40, 66, x + 40, 72), hexc('4a4038'))
        s.fill(s.rect(x - 40, 26, x + 40, 30) | s.rect(x - 40, 62, x + 40, 66), hexc('d8d4c4'))
        s.fill(s.rect(x - 42, 20, x - 39, 92) | s.rect(x + 39, 20, x + 42, 92), hexc('3a3430'))
    s.desk_row(1, 66, 50, 8, color='5a4a3a'); s.glowfill(s.rect(214, 60, 218, 66), hexc('f0f0c0'), .8); s.lamps.append((216, 63, 40, hexc('f0f0c0'), .7))
    s.fill(s.rect(240, 30, 252, 46), hexc('c8d0d0')); s.fill(s.rect(241, 31, 251, 45), hexc('7a8a8a'), lit=False)  # mirror
    return s
@scene
def s78_classroom():
    s = Scene('school', 57); s.room(windows=3, win_kind='rect', win_y=(16, 50), floor_kind='planks')
    s.fill(s.rect(150, 22, 260, 50), hexc('2e4a3a')); s.fill(s.rect(148, 20, 262, 22) | s.rect(148, 50, 262, 52), hexc('8a7a5a'))
    s.fill(s.rect(160, 30, 200, 31) | s.rect(160, 36, 190, 37) | s.rect(214, 30, 250, 31), hexc('d8e0d0'), .8)
    for k in range(3):
        y = 72 + k * 9; w = 14 + k * 4
        for i in range(-3, 4):
            if i == 0: continue
            x = VX + i * (w + 8 + k * 6)
            s.fill(s.rect(x - w / 2, y, x + w / 2, y + 2), hexc('a8865a')); s.fill(s.rect(x - w / 2 + 1, y + 2, x - w / 2 + 2, y + 5 + k) | s.rect(x + w / 2 - 2, y + 2, x + w / 2 - 1, y + 5 + k), hexc('5a4a3a'))
    s.pendant(150, 8, k=.4); s.pendant(260, 8, k=.4)
    return s
@scene
def s78_hall():
    s = Scene('school', 59); s.room(bx0=100, by0=10, bx1=310, by1=64, windows=4, win_kind='arch', win_y=(14, 44), floor_kind='planks')
    s.fill(s.rect(150, 44, 260, 64), hexc('5a4a3a')); s.fill(s.rect(150, 42, 260, 45), hexc('8a6a4a'))
    s.fill(s.poly([(150, 12), (160, 12), (160, 42), (150, 44)]) | s.poly([(250, 12), (260, 12), (260, 44), (250, 42)]), hexc('6a2a2a'))
    s.fill(s.rect(190, 20, 220, 36), hexc('c8ccc4')); s.fill(s.rect(191, 21, 219, 35), hexc('7a8a8a'), lit=False)
    for k in range(4):
        y = 70 + k * 8
        for x in range(10, W, 14 + k * 2):
            if abs(x - VX) < 14: continue
            s.fill(s.rect(x, y, x + 8 + k, y + 3 + k * .5), hexc('4a3e34'))
    s.pendant(130, 6); s.pendant(280, 6)
    return s

# ===== 79층 라온 (파스텔 낮) =====
def smiley(s, x, y, r, col='ffe070'):
    s.fill(s.disc(x, y, r), hexc(col)); s.fill(s.disc(x - r * .35, y - r * .2, max(.8, r * .12)) | s.disc(x + r * .35, y - r * .2, max(.8, r * .12)), hexc('3a2a3a'))
    a = np.arctan2(s.Y - y, s.X - x); d = np.hypot(s.X - x, s.Y - y)
    s.fill((np.abs(d - r * .55) < max(.6, r * .08)) & (a > .3) & (a < 2.8), hexc('3a2a3a'))
@scene
def r79_plaza():
    s = Scene('raon', 61); s.sky(); s.skyline(66, 30, 63, .3, 'b1', .3, x0=0, x1=W)
    s.skyline(74, 46, 64, .1, 'b2', .1, x0=0, x1=W)
    for x, y, r in [(205, 26, 16), (80, 44, 7), (330, 40, 8), (140, 50, 4), (270, 52, 4)]: smiley(s, x, y, r)
    s.fill(s.rect(203, 42, 207, 80), hexc('e0a0b8'))
    s.ground(78, 'ground'); s.fill(s.rect(0, 78, W, H) & ((np.floor(s.X / 8) + np.floor(s.Y / 4)) % 2 == 0), hexc('f8e8e8'), .7)
    for x in range(10, W, 40): s.fill(s.line([(x, 0), (x + 40, 8)]), hexc('f080a8'))
    for x in range(10, W, 8): s.fill(s.poly([(x, 1 + (x - 10) % 40 * .2), (x + 4, 1 + (x - 10) % 40 * .2), (x + 2, 6 + (x - 10) % 40 * .2)]), hexc(['ff8ab0', 'ffe070', '8ad0c0'][(x // 8) % 3]))
    s.people([(100, 100, 1.4), (118, 99, 1.3), (300, 98, 1.3), (180, 90, 1.0), (240, 92, 1.1), (270, 88, .9)], col='e8b8c8')
    return s
@scene
def r79_street():
    s = Scene('raon', 63); s.street(wins=.0, signs=['ff8ab0', 'ffe070', '8ad0c0'], awnings=['ff8ab0', '8ad0c0', 'ffd070'])
    for x in (60, 350): smiley(s, x, 30, 8)
    s.fill(s.poly([(186, 70), (224, 70), (260, H), (150, H)]), hexc('8ad0e0'), lit=False)
    s.fill(s.poly([(186, 70), (224, 70), (260, H), (150, H)]) & (s.noise(8, 1, 2, seed=3) > .6) & (s.Y % 2 == 0), hexc('ffffff'), .6, lit=False)
    s.people([(100, 100, 1.4), (300, 98, 1.3), (130, 90, 1.0)], col='e8b8c8')
    return s
@scene
def r79_hotel():
    s = Scene('raon', 65); s.room(windows=3, win_kind='round', win_y=(14, 46), floor_kind='carpet')
    for x in (100, 205, 310):
        s.fill(s.disc(x, 6, 10) & (s.Y < 8), hexc('ffe8a0')); s.glowfill(s.disc(x, 9, 3), hexc('fff8d0'), .9); s.lamps.append((x, 10, 50, hexc('fff0c0'), .4))
    for x in (90, 205, 320):
        s.fill(((((s.X - x) / 26) ** 2 + ((s.Y - 78) / 6) ** 2) <= 1), hexc('ffffff')); s.fill(s.rect(x - 24, 78, x + 24, 86) & (s.X.astype(int) % 6 < 3), hexc('f8e0e8'))
        smiley(s, x, 74, 3)
    smiley(s, 205, 30, 9)
    s.people([(60, 100, 1.4), (150, 98, 1.2), (260, 98, 1.2), (350, 100, 1.4)], col='d0a0b8')
    return s
@scene
def r79_center():
    s = Scene('raon', 67); s.t = dict(s.t, wall='f8f8fa', wall2='e8eaf0', floor='e0e4ea', ceil='ffffff', trim='f080a8')
    s.room(windows=0, floor_kind='tiles')
    for i in range(6):
        x = 128 + i * 28
        s.fill(s.rect(x, 22, x + 22, 38), hexc('2a2a3a')); s.glowfill(s.rect(x + 1, 23, x + 21, 37), hexc('ffb8d8'), .35)
        smiley(s, x + 11, 30, 5)
    s.desk_row(3, 62, 40, 6, color='f0f0f4', top='ffffff')
    s.fill(s.rect(150, 44, 260, 50), hexc('ff8ab0')); s.fill(s.rect(156, 46, 254, 48) & (s.X.astype(int) % 5 < 3), hexc('ffffff'))
    return s
@scene
def r79_park():
    s = Scene('raon', 69); s.sky(); s.t = dict(s.t, haze='f4e8ec')
    s.skyline(70, 54, 71, .4, 'b2', 0, roofs=False)
    cx, cy, r = 120, 40, 30
    d = np.hypot(s.X - cx, s.Y - cy); a = np.arctan2(s.Y - cy, s.X - cx)
    s.fill((np.abs(d - r) < 1) | ((d < r) & (np.abs(((a / (2 * np.pi) * 16) % 1) - .5) > .46)), hexc('c8a0b0'))
    for k in range(12):
        an = k / 12 * 2 * np.pi; s.fill(s.rect(cx + np.cos(an) * r - 2, cy + np.sin(an) * r, cx + np.cos(an) * r + 3, cy + np.sin(an) * r + 4), hexc(['e8a0b8', 'a8d8c8', 'f0d890'][k % 3]))
    s.fill(s.poly([(cx - 2, cy), (cx + 2, cy), (cx + 14, 80), (cx - 14, 80)]) & ~s.poly([(cx - 1, cy + 6), (cx + 1, cy + 6), (cx + 10, 80), (cx - 10, 80)]), hexc('b08898'))
    for k in range(5):
        x = 250 + k * 22; s.fill(s.poly([(x - 9, 64), (x, 50), (x + 9, 64)]), hexc(['e8a0b8', 'a8d8c8'][k % 2])); s.fill(s.rect(x - 8, 64, x + 8, 80), hexc('f0e0d0'))
        s.fill(s.rect(x - 1, 46, x, 50), hexc('8a6a6a'))
    s.ground(80, 'ground'); s.fill(s.rect(0, 80, W, H) & (s.noise(3, 2, 2, seed=5) > .58), hexc('b8c8a0'), .9)
    smiley(s, 330, 30, 7, 'e8d8a0')
    return s

# ===== 80층 낮섬 / 밤섬 =====
def lighthouse(s, x, base, h, beam=None):
    t = s.poly([(x - 7, base), (x - 4.5, base - h), (x + 4.5, base - h), (x + 7, base)])
    s.fill(t, hexc('f4f0e8')); s.fill(t & ((s.Y.astype(int) // 7) % 2 == 0), hexc('c84a3a'))
    s.fill(t & (s.X > x + 1.5), hexc('000000'), .2)
    s.fill(s.rect(x - 6, base - h - 2, x + 6, base - h), hexc('3a3a3a')); s.fill(s.poly([(x - 5, base - h - 10), (x, base - h - 15), (x + 5, base - h - 10)]), hexc('3a3a3a'))
    s.glowfill(s.rect(x - 4, base - h - 10, x + 4, base - h - 2), hexc('fff0b0'), 1.0 if beam else .5)
    if beam:
        b = s.poly([(x, base - h - 6), (x + beam, base - h - 20), (x + beam, base - h + 6)]); s.rgb += (b * .16)[..., None] * hexc('fff0c0')
@scene
def l80_daycoast():
    s = Scene('day80', 71); s.sky(cloud_y=(20, 40)); s.sea(56)
    s.fill(s.poly([(300, 58), (330, 50), (380, 52), (410, 58)]), s.haze(.4)('b3')); lighthouse(s, 350, 52, 26)
    s.fill(s.poly([(0, 80), (120, 72), (260, 78), (W, 74), (W, H), (0, H)]), s.C('ground')); s.fill(s.poly([(0, 80), (120, 72), (260, 78), (W, 74), (W, 77), (0, 83)]), hexc('ffffff'), .7)
    s.fill(s.rect(0, 74, W, H) & (s.noise(3, 2, 2, seed=5) > .65) & (s.Y > 80), hexc('d8c088'), .8)
    for x in (40, 70): s.fill(s.rect(x, 50, x + 2, 82), hexc('8a6a4a')); s.fill(s.poly([(x - 12, 54), (x + 1, 46), (x + 14, 54), (x + 1, 50)]), hexc('3a8a5a'))
    s.people([(160, 92, 1.3), (176, 94, 1.3)], col='5a4a4a')
    return s
@scene
def l80_daytower():
    s = Scene('day80', 73); s.sky(cloud_y=(18, 36)); s.sea(70)
    s.fill(s.poly([(0, 74), (140, 64), (260, 64), (W, 74), (W, H), (0, H)]), hexc('8a9a6a')); s.fill(s.rect(0, 64, W, H) & (s.noise(3, 2, 2, seed=2) > .6) & (s.Y > 64), hexc('a8b880'), .9)
    lighthouse(s, 205, 70, 58)
    s.fill(s.rect(250, 52, 300, 72), hexc('f4ecdc')); s.fill(s.poly([(246, 52), (275, 38), (304, 52)]), hexc('3a6a8a')); s.fill(s.rect(270, 60, 278, 72), hexc('6a4a3a')); s.fill(s.rect(256, 58, 264, 64) | s.rect(284, 58, 292, 64), hexc('a8d0e0'))
    for k in range(6): s.fill(s.rect(190 - k * 6, 72 + k * 5, 220 + k * 6, 74 + k * 5), hexc('c8b898'))
    return s
@scene
def l80_nightcoast():
    s = Scene('night80', 75); s.sky(cloud_y=(30, 46)); s.sea(56)
    s.fill(s.rect(110, 56, 130, 76) & (s.noise(1.5, 1, 1, seed=9) > .4) & (s.Y % 2 == 0), hexc('e8f0ff'), .6, lit=False)
    s.fill(s.poly([(20, 58), (60, 50), (100, 56)]), s.haze(.4)('b2')); lighthouse(s, 60, 50, 22, beam=90)
    s.fill(s.poly([(0, 82), (160, 76), (280, 80), (W, 76), (W, H), (0, H)]), s.C('ground'))
    s.fill(s.poly([(0, 82), (160, 76), (280, 80), (W, 76), (W, 79), (0, 85)]), hexc('8aa8e0'), .5)
    for x in (330, 360): s.fill(s.rect(x, 52, x + 2, 82), hexc('141a2e')); s.fill(s.poly([(x - 12, 56), (x + 1, 48), (x + 14, 56), (x + 1, 52)]), hexc('141a2e'))
    s.lamp(250, 70, 30, .8, scale=1.1)
    return s
@scene
def l80_nighttower():
    s = Scene('night80', 77); s.sky(cloud_y=(30, 46)); s.sea(70)
    s.fill(s.poly([(0, 74), (140, 64), (260, 64), (W, 74), (W, H), (0, H)]), hexc('1e2a3e'))
    lighthouse(s, 205, 70, 58, beam=-200)
    s.fill(s.rect(110, 52, 160, 72), hexc('3a4058')); s.fill(s.poly([(106, 52), (135, 38), (164, 52)]), hexc('1a2034'))
    s.glowfill(s.rect(118, 58, 126, 64) | s.rect(144, 58, 152, 64), s.C('win'), .6); s.lamps.append((135, 62, 36, s.C('lamp'), .8))
    for k in range(6): s.fill(s.rect(190 - k * 6, 72 + k * 5, 220 + k * 6, 74 + k * 5), hexc('3a4058'))
    return s
@scene
def l80_house_day():
    s = Scene('day80', 79); s.room(windows=2, win_kind='rect', win_y=(18, 50), floor_kind='planks')
    s.desk_row(1, 66, 70, 9, color='8a6a4a')
    for k in range(6): s.fill(s.rect(150 + k * 3, 54 - k * 2, 166 + k * 3, 56 - k * 2), hexc(['c8b090', 'a89070'][k % 2]))
    s.shelves(1, '8a6a4a'); s.fill(s.rect(30, 30, 70, 60), hexc('2a5a7a')); s.fill(s.rect(32, 32, 68, 58) & (s.noise(4, 4, 2, seed=1) > .5), hexc('e8d8b0'))
    return s
@scene
def l80_house_night():
    s = Scene('night80', 81); s.room(windows=2, win_kind='rect', win_y=(18, 50), floor_kind='planks')
    s.desk_row(1, 66, 70, 9, color='4a3a34'); s.shelves(-1, '3a3034')
    s.glowfill(s.rect(214, 60, 218, 66), s.C('lamp'), 1.1); s.lamps.append((216, 63, 60, s.C('lamp'), 1.1))
    s.fill(s.rect(300, 60, 350, 84), hexc('3a2e2e')); s.fill(s.rect(300, 56, 350, 62), hexc('8a8090'))
    return s
@scene
def l80_top():
    s = Scene('day80', 83); s.sky(cloud_y=(22, 40)); s.sea(64)
    s.fill(s.rect(0, 0, W, 8) | s.rect(0, 80, W, H), hexc('3a3a3a'))
    for x in range(0, W, 52): s.fill(s.rect(x, 0, x + 4, H), hexc('3a3a3a'))
    s.fill(s.rect(0, 76, W, 80), hexc('5a5a5a'))
    lens = ((((s.X - VX) / 34) ** 2 + ((s.Y - 50) / 30) ** 2) <= 1)
    s.fill(lens, hexc('d0e8f0'), .85, lit=False)
    s.fill(lens & (np.abs(np.hypot((s.X - VX) / 1.13, s.Y - 50) % 6 - 3) < .7), hexc('ffffff'), .8, lit=False)
    s.glowfill(s.disc(VX, 50, 5), hexc('fff8d0'), .8)
    return s
@scene
def l80_top_night():
    s = Scene('night80', 85); s.sky(cloud_y=(22, 40)); s.sea(64)
    s.fill(s.rect(0, 0, W, 8) | s.rect(0, 80, W, H), hexc('1a1e2a'))
    for x in range(0, W, 52): s.fill(s.rect(x, 0, x + 4, H), hexc('1a1e2a'))
    s.fill(s.rect(0, 76, W, 80), hexc('2a2e3a'))
    lens = ((((s.X - VX) / 34) ** 2 + ((s.Y - 50) / 30) ** 2) <= 1)
    s.fill(lens, hexc('6a80b0'), .7, lit=False)
    s.fill(lens & (np.abs(np.hypot((s.X - VX) / 1.13, s.Y - 50) % 6 - 3) < .7), hexc('c8d8ff'), .6, lit=False)
    s.glowfill(s.disc(VX, 50, 6), hexc('fff0c0'), 1.2); s.lamps.append((VX, 50, 120, hexc('ffe0a0'), .8))
    return s
@scene
def l80_sandpath():
    s = Scene('day80', 87); s.sky(clouds=False)
    n = Scene('night80', 87); n.sky(clouds=False)
    t = np.clip((s.X - 150) / 110, 0, 1)[..., None]
    s.rgb = s.rgb * (1 - t) + n.rgb * t; s.emis = s.emis * (1 - t) + n.emis * t
    s.fill(s.rect(0, 58, W, 70), s.vgrad([(58, hexc('5ac0d8')), (70, hexc('2a8ab0'))]) * (1 - t) + n.vgrad([(58, hexc('16306a')), (70, hexc('061430'))]) * t, lit=False)
    path = s.poly([(196, 58), (214, 58), (300, H), (110, H)]); s.fill(path, hexc('e0c890') * (1 - t * .6))
    s.fill(s.rect(0, 70, W, H) & ~path, s.vgrad([(70, hexc('2a8ab0')), (H, hexc('1a6a90'))]) * (1 - t) + n.vgrad([(70, hexc('0a1838')), (H, hexc('040a20'))]) * t, lit=False)
    s.fill(path & (s.noise(3, 2, 2, seed=3) > .6), hexc('c8a870') * (1 - t * .6), .8)
    s.glowfill(s.disc(206, 84, 2.5), hexc('ff7a4a'), .9); s.lamps.append((206, 84, 20, hexc('ff9a60'), .6))
    return s

# ===== 81층 대사냥제 (백야의 초원) =====
@scene
def s81_camp():
    s = Scene('steppe', 91); s.sky(cloud_y=(22, 40))
    s.fill(s.poly([(0, 64), (90, 52), (180, 60), (280, 50), (W, 62), (W, H), (0, H)]), s.haze(.6)('b1'))
    s.ground(70); s.fill(s.rect(0, 70, W, H) & (s.noise(2, 1, 2, seed=4) > .55), hexc('b8b070'), .8)
    for x, y, r in [(70, 86, 26), (190, 74, 16), (300, 80, 22), (380, 72, 12), (130, 72, 10)]:
        m = (((s.X - x) / r) ** 2 + ((s.Y - y) / (r * .7)) ** 2 <= 1) & (s.Y < y)
        m |= s.rect(x - r, y, x + r, y + r * .5)
        s.fill(m, s.C('wall')); s.fill(m & (s.X > x + r * .3), s.C('wall2'))
        s.fill(m & (np.abs(s.Y - (y - r * .15)) < max(1, r * .08)), s.C('trim'))
        s.fill(s.rect(x - r * .18, y + r * .1, x + r * .18, y + r * .5), hexc('5a3020'))
    s.fill(s.disc(240, 92, 4), hexc('3a2a20')); s.glowfill(s.poly([(236, 92), (240, 80), (244, 92)]), hexc('ffb050'), 1.1); s.lamps.append((240, 88, 50, hexc('ffb060'), 1.0))
    s.people([(226, 96, 1.3), (256, 97, 1.3), (160, 92, 1.1)], col='3a2a2a')
    return s
@scene
def s81_hill():
    s = Scene('steppe', 93); s.sky(cloud_y=(18, 36))
    s.fill(s.poly([(0, 60), (100, 50), (200, 58), (300, 46), (W, 56), (W, H), (0, H)]), s.haze(.7)('b1'))
    s.fill(s.poly([(0, 70), (120, 64), (240, 70), (W, 62), (W, H), (0, H)]), s.haze(.35)('b2'))
    hill = s.poly([(0, H), (80, 80), (180, 66), (260, 72), (W, 86), (W, H)]); s.fill(hill, s.C('ground'))
    s.fill(hill & (s.noise(2, 1, 2, seed=8) > .52), hexc('b8b878'), .8)
    for i, x in enumerate(range(150, 230, 7)):
        y = 66 + abs(x - 180) * .08; s.fill(s.line([(x, y), (x + 1, y - 18)]), hexc('4a3a2a')); s.fill(s.poly([(x, y - 18), (x + 2, y - 22), (x + 2, y - 18)]), hexc('d8d8e0'))
        if i % 3 == 0: s.fill(s.poly([(x + 1, y - 17), (x + 6, y - 15), (x + 1, y - 13)]), s.C('trim'))
    s.people([(120, 96, 1.4), (300, 98, 1.4)], col='3a2a2a')
    return s
@scene
def s81_tent():
    s = Scene('steppe', 95)
    s.fill(np.ones((H, W), bool), s.C('wall'))
    a = np.arctan2(s.Y + 40, s.X - VX); s.fill((np.abs(((a / np.pi * 28) % 1) - .5) < .08), s.C('wall2'))
    s.fill(s.rect(0, 74, W, H), hexc('8a3a3a')); s.fill(s.rect(0, 74, W, H) & ((np.floor(s.X / 10) + np.floor(s.Y / 5)) % 2 == 0), hexc('b05040'), .8)
    s.fill(s.rect(0, 74, W, 76), hexc('d8b060'))
    s.glowfill(s.disc(VX, 4, 14) & (s.Y < 10), hexc('fff0d0'), .5)
    s.fill(s.disc(VX, 88, 8) & (s.Y < 92), hexc('3a2a20')); s.glowfill(s.poly([(VX - 5, 90), (VX, 72), (VX + 5, 90)]), hexc('ffb050'), 1.1); s.lamps.append((VX, 84, 90, hexc('ffa850'), 1.2))
    for x in (90, 320): s.fill(s.rect(x - 2, 10, x + 2, 74), hexc('6a4a30'))
    for x in (130, 160, 250, 280): s.fill(s.poly([(x - 6, 30), (x + 6, 30), (x + 4, 50), (x - 4, 50)]), hexc('d8c8b0')); s.fill(s.rect(x - 1, 22, x + 1, 30), hexc('6a4a30'))
    return s

if __name__ == "__main__":
  for name, f in S.items():
    if ONLY and name not in ONLY: continue
    sc = f(); sc.finish(f'{OUT}/{name}.png')
print('ok', len(S))
