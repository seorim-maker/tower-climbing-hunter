# 본 게임 1막 앞부분 장소 그림. 사용: python3 tools/pixel/scenes_main1.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes import bare_tree, steam, railing, tear, chairs, door
S1 = {}
def scene(f): S1[f.__name__] = f; return f

# ===== 관리국 =====
@scene
def hq_office():
    s = Scene('sp', 101); s.room(bx0=92, bx1=318, by0=10, by1=66, windows=0, floor_kind='tiles')
    glass_wall(s, 104, 14, 306, 50, n=6, tower_x=232, seed=101)
    s.fill(s.rect(104, 52, 306, 56), hexc('d8d2c6'))
    for x in (30, 366): s.fill(s.rect(x - 16, 22, x + 16, 48), hexc('f6f4ee')); s.fill(s.rect(x - 16, 22, x + 16, 25), hexc('2f4a7a')); s.fill(s.rect(x - 12, 30, x + 10, 31) | s.rect(x - 12, 34, x + 6, 35) | s.rect(x - 12, 38, x + 11, 39), hexc('8a94a8'))  # 게시판
    desk(s, 118, 176, 68, 8, mon=(134, 160), seed=3); desk(s, 236, 296, 68, 8, mon=(252, 280), seed=4)
    fig(s, 206, 74, 1.7, hair='8a5a34', coat='2c3f66'); s.fill(s.rect(203.4, 62, 205, 67), hexc('f4f2ec'))  # 붕대 감은 동기
    fig(s, 312, 80, 1.9, hair='3a2a2a', coat='c8a890'); s.fill(s.rect(315, 68, 318, 71) | s.rect(306, 68, 309, 71), hexc('ffffff'))  # 커피 두 잔
    desk(s, 20, 124, 88, 14, mon=(46,), seed=5); desk(s, 262, 400, 90, 12, mon=(374,), seed=6)
    for i in range(5): s.fill(s.rect(84, 83 - i * 1.6, 100, 85 - i * 1.6), hexc('f4f0e6' if i % 2 else 'e2dccd'))
    s.fill(s.poly([(87, 76), (97, 76), (92, 68)]), hexc('fdfdfb')); s.fill(s.rect(90, 72, 94, 76), hexc('26302a'))  # 서류 위의 삼각김밥
    s.fill(s.rect(300, 80, 312, 88), hexc('6a7a94')); s.fill(s.disc(328, 86, 3), hexc('4a7a4a'))
    s.lamps.append((205, 20, 190, hexc('fffaf0'), .15)); return s

@scene
def hq_garage():
    s = Scene('labc', 103); s.t = dict(s.t, wall='6c727a', wall2='565c64', floor='4a4e56', ceil='33373e', trim='e0b840', amb=.58); s.room(bx0=112, bx1=300, by0=18, by1=62, windows=0, floor_kind='tiles')
    s.fill(s.rect(150, 24, 262, 62), hexc('454a52'))
    for y in range(26, 62, 4): s.fill(s.rect(150, y, 262, y + 1), hexc('5c626c'))  # 셔터
    s.fill(s.rect(150, 58, 262, 62), hexc('bcd8e8'), .8, lit=False)
    for x0, x1 in ((150, 190), (222, 262)): s.glowfill(s.rect(x0, 9, x1, 11), hexc('eaf4ff'), .9); s.lamps.append(((x0 + x1) / 2, 12, 70, hexc('eaf4ff'), .5))
    for x in (36, 206, 374): s.glowfill(s.disc(x, 9, 3.4), hexc('ff3a30'), 1.5); s.lamps.append((x, 12, 88, hexc('ff4038'), 1.1)); s.rgb += s.poly([(x, 9), (x - 46, 60), (x - 12, 66)])[..., None] * hexc('ff3a30') * .10
    s.fill(s.poly([(24, 52), (40, 38), (128, 38), (140, 52), (146, 54), (146, 86), (20, 86), (20, 54)]), hexc('20242e')); s.fill(s.poly([(44, 41), (78, 41), (78, 53), (32, 53)]) | s.poly([(82, 41), (124, 41), (132, 53), (82, 53)]), hexc('5a7488'))  # 검은 승합차
    s.fill(s.rect(30, 62, 128, 68), hexc('e8ecf2')); s.fill(s.rect(34, 64, 124, 66) & (s.X.astype(int) % 6 < 4), hexc('2f4a7a')); s.glowfill(s.rect(141, 60, 146, 66), hexc('fff0c0'), 1.0); s.lamps.append((150, 64, 60, hexc('fff0c0'), .7))
    for x in (46, 118): s.fill(s.disc(x, 87, 8), hexc('0e1016')); s.fill(s.disc(x, 87, 3.4), hexc('7a808a'))
    s.fill(s.rect(306, 34, 398, 92), hexc('3a4048'))  # 장비 선반
    for i, y in enumerate((36, 54, 73)):
        s.fill(s.rect(308, y + 14, 396, y + 16), hexc('8a929c'))
        for j in range(6): c = ['c83a32', '3a6aa8', 'e0b840', '6a7a6a', 'c8ccd2', '4a4e8a'][(i * 2 + j) % 6]; h = 6 + (i * 3 + j * 5) % 7; s.fill(s.rect(311 + j * 14, y + 14 - h, 321 + j * 14, y + 14), hexc(c))
    fig(s, 196, 88, 2.1, **TAE); fig(s, 226, 84, 1.9, hair='3a2a2a', coat='c8a890', arm='out'); return s

@scene
def hq_plaza():
    s = Scene('sp', 105); s.sky(horizon=60, cloud_y=(14, 34)); s.skyline(62, 34, 105, .55, 'b2', .1); tower(s, 86, 16, -4, 62); river(s, 60, 68)
    s.fill(s.rect(196, 0, 356, 78), hexc('dfe4ea')); s.fill(s.rect(330, 0, 356, 78), hexc('b4bcc8'))
    for y in range(4, 62, 7):
        for x in range(202, 328, 10): s.fill(s.rect(x, y, x + 7, y + 4), hexc('86aac8')); s.fill(s.rect(x, y, x + 3, y + 1), hexc('d4e8f4'))
    s.fill(s.rect(236, 56, 292, 78), hexc('2f4a7a')); s.fill(s.rect(242, 62, 286, 78), hexc('9cc0d8')); s.fill(s.rect(263, 62, 265, 78), hexc('2f4a7a')); s.fill(s.rect(244, 58, 284, 60) & (s.X.astype(int) % 5 < 3), hexc('ffffff'))
    s.ground(78); s.fill(s.rect(0, 78, W, 80), hexc('d8d4cc'))
    for x in range(-60, W + 60, 24): s.fill(s.line([(205 + (x - 205) * .8, 80), (205 + (x - 205) * 1.8, H)]), hexc('948f88'), .6)
    for i, x in enumerate((24, 140, 384)): bare_tree(s, x, 82, 30, 1050 + i, blossom=False)
    for x in (160, 170, 180): s.fill(s.rect(x, 30, x + 1, 80), hexc('8a909a')); s.fill(s.rect(x + 1, 31, x + 11, 38), hexc(['ffffff', '2f4a7a', 'e0b840'][(x - 160) // 10]))
    s.fill(s.rect(178, 88, 236, 92), hexc('b0a898')); s.fill(s.rect(182, 92, 186, 98) | s.rect(228, 92, 232, 98), hexc('7a7468'))
    crowd(s, [(110, 90, 1.7), (124, 91, 1.7), (300, 88, 1.6), (344, 92, 1.8), (60, 95, 1.9)], seed=105); return s

@scene
def command_room():
    s = Scene('spn', 107); s.t = dict(s.t, wall='1e2a40', wall2='182236', floor='1a2232', ceil='0e1422', trim='3f8aa0', amb=.5); s.room(bx0=72, bx1=338, by0=8, by1=62, windows=0, floor_kind='tiles')
    s.fill(s.rect(94, 11, 316, 56), hexc('0a1222')); s.glowfill(s.rect(96, 13, 314, 54), hexc('123050'), .4)
    land = s.noise(26, 12, 3, seed=8) > .47; s.fill(s.rect(96, 13, 314, 54) & land, hexc('2a5a7a'), lit=False)
    rv = np.abs(s.Y - (34 + 5 * np.sin((s.X - 96) / 26))) < 2.4; s.fill(s.rect(96, 13, 314, 54) & rv, hexc('58b8e0'), lit=False)  # 한강
    s.glowfill(s.rect(203, 18, 206, 40), hexc('ffffff'), 1.2)
    for x in (128, 164, 242, 276, 188, 300): y = 34 + 5 * np.sin((x - 96) / 26); s.glowfill(s.disc(x, y, 2), hexc('ff5a40'), 1.5); s.fill(np.abs(np.hypot(s.X - x, s.Y - y) - 4) < .7, hexc('ff8a60'), .8, lit=False)  # 강을 따라 늘어난 균열
    s.lamps.append((205, 34, 190, hexc('5ab0e0'), .8))
    for i, (y, h) in enumerate(((68, 8), (84, 12))):
        for j in range(5 - i):
            x0 = 40 + i * 20 + j * (74 + i * 8); desk(s, x0, x0 + 54 + i * 8, y, h, '4a5a74', '2a3448', mon=(x0 + 16, x0 + 38), papers=False); fig(s, x0 + 27, y + h + 3, 1.2 + i * .4, coat='2c3f66')
    return s

@scene
def director_office():
    s = Scene('spn', 109); s.t = dict(s.t, wall='6a5044', wall2='543e36', floor='4a342c', ceil='2a1e1c', trim='8a6a48', amb=.58); s.room(bx0=100, bx1=310, by0=10, by1=66, windows=0)
    glass_wall(s, 130, 13, 280, 50, n=5, tower_x=236, seed=109, frame='3a2a24')
    for x0, x1 in ((102, 126), (284, 308)):  # 책장
        s.fill(s.rect(x0, 14, x1, 64), hexc('3a2822'))
        for y in (16, 28, 40, 52):
            for j in range(6): s.fill(s.rect(x0 + 2 + j * 3.6, y + (j % 3), x0 + 4.6 + j * 3.6, y + 10), hexc(['8a3a32', '2f4a7a', 'c8a860', '4a6a5a', '6a5a7a'][(j + int(y)) % 5]))
    s.fill(s.rect(150, 62, 262, 82), hexc('5c3c2c')); s.fill(s.rect(146, 59, 266, 63), hexc('8a5e42')); s.fill(s.rect(150, 70, 262, 71), hexc('44291e'))
    fig(s, 206, 72, 2.2, hair='c4c4c8', coat='46506a'); s.fill(s.rect(150, 62, 262, 82) & (s.Y > 62), hexc('5c3c2c')); s.fill(s.rect(146, 59, 266, 63), hexc('8a5e42'))
    s.fill(s.poly([(164, 48), (178, 48), (181, 55), (161, 55)]), hexc('3a7a5a')); s.glowfill(s.rect(163, 55, 179, 56), hexc('fff0c0'), 1.3); s.fill(s.rect(170, 55, 172, 60), hexc('c8a860')); s.lamps.append((186, 56, 120, hexc('ffd898'), 1.3))  # 초록 등
    s.fill(s.rect(192, 57, 204, 60), hexc('fdfbf4'), lit=False); s.fill(s.rect(222, 55, 227, 60) | s.rect(236, 55, 241, 60), hexc('dfe6ea')); wisp(s, 224, 53); wisp(s, 238, 53)
    s.fill(s.rect(332, 50, 366, 86), hexc('4a5058')); s.fill(s.rect(335, 53, 363, 83), hexc('6a727c')); s.fill(s.disc(349, 68, 5), hexc('c8ccd2')); s.fill(s.disc(349, 68, 2), hexc('3a4048'))  # 금고
    for x in (62, 118): s.fill(s.poly([(x - 20, 98), (x - 17, 78), (x + 17, 78), (x + 20, 98)]), hexc('3a2620')); s.fill(s.rect(x - 16, 84, x + 16, 90), hexc('6a4034'))
    s.pendant(205, 0, 6, 80, .4); return s

@scene
def hq_lobby_night():
    s = Scene('spn', 111); s.t = dict(s.t, wall='2c3450', wall2='222a44', floor='141a2c', ceil='0e1220', trim='6a78ac', amb=.46); s.room(bx0=90, bx1=320, by0=6, by1=64, windows=0, floor_kind='tiles')
    glass_wall(s, 128, 24, 284, 60, n=6, tower_x=170, seed=111, frame='1a2236')
    s.fill(s.rect(90, 18, 320, 22), hexc('46507a')); s.fill(s.rect(90, 12, 320, 13), hexc('6a78ac'), .8)
    for x in range(94, 320, 9): s.fill(s.rect(x, 12, x + 1, 18), hexc('5a689a'), .8)  # 2층 난간
    for x in (52, 358): s.fill(s.rect(x - 9, 0, x + 9, 96), hexc('38426a')); s.fill(s.rect(x + 4, 0, x + 9, 96), hexc('28304e'))
    for i in range(5): x = 150 + i * 28; s.fill(s.rect(x - 5, 58, x + 5, 74), hexc('2a3250')); s.glowfill(s.rect(x - 4, 60, x + 4, 61), hexc('5affb0'), 1.2); s.lamps.append((x, 62, 26, hexc('5affb0'), .7))  # 보안 게이트
    s.fill(s.rect(0, 76, W, H) & (s.noise(20, 1, 2, seed=5) > .58), hexc('3a4a80'), .4)  # 강물 같은 바닥
    s.fill(s.poly([(196, 76), (214, 76), (224, H), (186, H)]), hexc('8a98d0'), .16)
    s.glowfill(s.rect(204, 7, 205, 8), hexc('ffffff'), .9)  # 바늘구멍만 한 시선
    fig(s, 205, 96, 2.3, **HAN); s.fill(s.rect(200, 97, 211, H), hexc('dfe6ff'), .1); return s

@scene
def archive_hall():
    s = Scene('spn', 113); s.t = dict(s.t, wall='4a4238', wall2='3a332c', floor='2e2822', ceil='1a1612', trim='a88a58', amb=.5); s.room(bx0=150, bx1=260, by0=22, by1=60, windows=0, floor_kind='planks')
    for side in (-1, 1):
        for k in range(6):  # 양옆으로 끝없이 늘어선 서가
            x = 205 + side * (58 + k * 27 + k * k * 2.2); w = 9 + k * 4; y0 = 20 - k * 4.4; y1 = 62 + k * 7.4
            s.fill(s.rect(x - w / 2, y0, x + w / 2, y1), hexc('4a3828')); s.fill(s.rect(x - w / 2, y0, x + w / 2, y0 + 2), hexc('6a5038'))
            rows = 6
            for j in range(rows):
                yy = y0 + 3 + (y1 - y0 - 4) * j / rows; hh = (y1 - y0 - 4) / rows - 2
                for c in range(int(w // 2.4)): cx = x - w / 2 + 1 + c * 2.4; s.fill(s.rect(cx, yy + (c * 7 + j) % 2, cx + 1.8, yy + hh), hexc(['c8b890', '8a7a5a', 'a86a4a', '5a6a7a', 'd8ccb0'][(c + j * 2 + k) % 5]))
    s.fill(s.rect(176, 26, 234, 60), hexc('3a3026')); s.fill(s.rect(180, 30, 230, 60), hexc('241e18')); s.glowfill(s.rect(202, 38, 208, 44), hexc('ffd890'), .8); s.lamps.append((205, 41, 60, hexc('ffd890'), .8))
    s.fill(s.rect(168, 78, 242, 82), hexc('8a6a48')); s.fill(s.rect(172, 82, 176, 96) | s.rect(234, 82, 238, 96), hexc('5a4230'))
    s.fill(s.poly([(188, 72), (204, 74), (204, 78), (186, 78)]) | s.poly([(206, 74), (222, 72), (224, 78), (206, 78)]), hexc('f0e8d4')); s.pendant(205, 56, 6, 100, 1.1)
    s.fill(s.line([(302, 100), (316, 24)], 2) | s.line([(314, 100), (328, 24)], 2), hexc('8a6a48'))
    for y in range(32, 98, 9): s.fill(s.rect(303 + (98 - y) * .18, y, 316 + (98 - y) * .18, y + 1), hexc('8a6a48'))
    return s

@scene
def lab_room():
    s = Scene('labc', 115); s.room(bx0=96, bx1=314, by0=9, by1=66, windows=0, floor_kind='tiles'); s.window(110, 14, 150, 44, 'rect')
    for x0, y0, x1, y1, c in ((158, 12, 206, 34, '1a3a50'), (210, 12, 262, 34, '143448'), (266, 12, 306, 34, '1a3a50'), (158, 37, 200, 52, '143448'), (204, 37, 262, 52, '1a3a50')):
        s.fill(s.rect(x0, y0, x1, y1), hexc('8a949c')); s.glowfill(s.rect(x0 + 1, y0 + 1, x1 - 1, y1 - 1), hexc(c), .3)
        yy = (y0 + y1) / 2 + (y1 - y0) * .26 * np.sin((s.X - x0) / (2.2 + (x0 % 5))) * np.exp(-((s.X - (x0 + x1) / 2) / 14) ** 2); s.fill(s.rect(x0 + 2, y0 + 1, x1 - 2, y1 - 1) & (np.abs(s.Y - yy) < .8), hexc('7affd8'), lit=False)
    s.fill(s.rect(128, 66, 292, 84), hexc('c4ccd2')); s.fill(s.rect(124, 62, 296, 67), hexc('f2f5f7')); s.fill(s.rect(160, 72, 162, 84) | s.rect(210, 72, 212, 84) | s.rect(258, 72, 260, 84), hexc('9aa4ac'))
    s.glowfill(s.disc(178, 56, 5), hexc('7a5ad8'), .9); s.fill(s.disc(176, 54, 1.8), hexc('d8c8ff'), lit=False); s.fill(s.rect(170, 61, 186, 63), hexc('5a6672')); s.lamps.append((178, 56, 34, hexc('9a7aff'), .7))  # 부어오른 코어
    s.fill(s.rect(196, 60, 208, 62), hexc('ffffff'), lit=False)
    s.fill(s.poly([(240, 50), (252, 50), (248, 56), (244, 56)]), hexc('5a3a2a')); s.fill(s.poly([(241, 56), (251, 56), (253, 62), (239, 62)]), hexc('cfe0e8'), .9); s.fill(s.rect(241, 59, 251, 62), hexc('4a2a1a')); wisp(s, 246, 48, 16, .7)  # 핸드드립
    fig(s, 270, 82, 2.2, hair='3a322e', coat='f6f8fa', legs='4a5260', arm='out'); s.fill(s.rect(266, 69, 269, 73), hexc('e8dcb8'))  # 까치집 머리의 연구원, 영수증 주머니
    s.fill(s.rect(20, 40, 72, 94), hexc('aab4bc'))
    for y in (44, 58, 72): s.fill(s.rect(23, y, 69, y + 11), hexc('7a8690')); [s.fill(s.rect(26 + j * 7, y + 2, 31 + j * 7, y + 11), hexc(['e8e4d8', '3f8aa0', 'd8ccb0', 'c8ccd2'][(j + y) % 4])) for j in range(6)]
    s.lamps.append((205, 10, 180, hexc('ffffff'), .2)); return s

@scene
def clinic_hall():
    s = Scene('labc', 117); s.t = dict(s.t, wall='e6eae8', wall2='c6d0cc', floor='a8b4b0', trim='4aa08a'); s.room(bx0=112, bx1=298, by0=12, by1=64, windows=0, floor_kind='tiles')
    s.fill(s.rect(150, 20, 260, 64), hexc('d2dcd8')); s.window(164, 22, 246, 48, 'rect'); s.fill(s.rect(150, 14, 260, 20), hexc('4aa08a')); s.fill(s.rect(158, 16, 250, 18) & (s.X.astype(int) % 6 < 4), hexc('ffffff'), lit=False)
    s.fill(s.rect(136, 58, 274, 72), hexc('f6f8f6')); s.fill(s.rect(134, 56, 276, 59), hexc('4aa08a')); fig(s, 184, 70, 1.7, hair='3a2a2a', coat='ffffff'); fig(s, 228, 70, 1.7, hair='6a4a34', coat='a8dcd0'); s.fill(s.rect(136, 60, 274, 72), hexc('f6f8f6'))
    s.fill(s.rect(200, 62, 210, 69) & ((np.abs(s.X - 204.5) < 1.5) | (np.abs(s.Y - 65.5) < 1.5)), hexc('d84a4a'), lit=False)
    for x0 in (24, 324): s.fill(s.rect(x0, 78, x0 + 62, 82), hexc('5ab09a')); s.fill(s.rect(x0, 66, x0 + 62, 76), hexc('6ac0aa')); s.fill(s.rect(x0 + 4, 82, x0 + 7, 94) | s.rect(x0 + 55, 82, x0 + 58, 94), hexc('8a949a'))
    fig(s, 46, 94, 1.9, hair='c8c8c8', coat='8a6a7a'); fig(s, 348, 94, 1.9, hair='1c1a20', coat='4a5a8a'); s.fill(s.rect(362, 82, 372, 85), hexc('ffffff'))
    for x in (60, 350): s.fill(s.rect(x - 14, 28, x + 14, 56), hexc('8ac0b0')); s.fill(s.rect(x - 11, 31, x + 11, 56), hexc('b4d8cc')); s.fill(s.rect(x - 1, 31, x, 56), hexc('8ac0b0'))
    s.fill(s.disc(296, 78, 5) | s.disc(292, 74, 4) | s.disc(300, 73, 4), hexc('5a9a5a')); s.fill(s.rect(292, 82, 301, 90), hexc('e8e4da'))
    for x in (160, 250): s.glowfill(s.rect(x - 14, 7, x + 14, 9), hexc('ffffff'), .7)
    return s

@scene
def arena():
    s = Scene('spn', 119); s.t = dict(s.t, wall='4a5264', wall2='3a4050', floor='6a6458', ceil='161a26', trim='c8a04a', amb=.62); s.room(bx0=70, bx1=340, by0=14, by1=56, windows=0, floor_kind='tiles')
    for i in range(4):  # 관람석
        y = 22 + i * 8; s.fill(s.rect(70 - i * 8, y, 340 + i * 8, y + 8), hexc(['323a4c', '3a4256', '424a60', '4a526a'][i])); crowd(s, [(74 - i * 8 + j * 13, y + 9, .85) for j in range(21 + i)], seed=119 + i)
    s.fill(s.rect(0, 54, W, 58), hexc('8a92a4')); s.fill(s.rect(0, 58, W, H), hexc('7a7264')); s.fill(s.rect(0, 58, W, H) & (s.noise(8, 2, 2, seed=2) > .6), hexc('8e8674'), .8)
    for rx, w in ((118, 1.0), (100, .6)): s.fill(np.abs(np.hypot((s.X - 205) / rx, (s.Y - 79) / (rx * .16)) - 1) < .03, hexc('f4f2ea'), w)
    s.fill(np.abs(np.hypot((s.X - 205) / 126, (s.Y - 79) / 21) - 1) < .02, hexc('7ad0ff'), .8, lit=False)  # 결계
    for x in (70, 340): s.glowfill(s.rect(x - 12, 6, x + 12, 10), hexc('fff6e0'), 1.3); s.lamps.append((x, 10, 150, hexc('fff0d0'), .7)); s.rgb += s.poly([(x - 10, 10), (x + 10, 10), (205 + 60, 90), (205 - 60, 90)])[..., None] * hexc('fff0d0') * .035
    fig(s, 158, 88, 2.1, **TAE, arm='out'); fig(s, 252, 88, 2.1, hair='3a2a22', coat='8a4a4a'); return s

@scene
def arena_yard():
    s = Scene('sp', 121); s.sky(horizon=56, cloud_y=(12, 30)); s.skyline(58, 34, 121, .55, 'b2', .1); tower(s, 330, 13, -4, 58, ring=False)
    s.fill(s.rect(0, 48, 150, 74), hexc('b8b4ac')); s.fill(s.rect(0, 46, 150, 49), hexc('2f4a7a'))
    for x in range(8, 146, 20): s.fill(s.rect(x, 54, x + 13, 66), hexc('7a9ab4')); s.fill(s.rect(x, 54, x + 13, 56), hexc('d4e4ee'))
    s.fill(s.rect(0, 72, W, H), hexc('b4a284')); s.fill(s.rect(0, 72, W, H) & (s.noise(7, 2, 2, seed=3) > .6), hexc('c4b494'), .8)
    for i, x in enumerate((180, 218, 256)): s.fill(s.rect(x, 62, x + 3, 88), hexc('7a5a3a')); s.fill(s.rect(x - 7, 66, x + 10, 69), hexc('7a5a3a')); s.fill(s.poly([(x - 5, 68), (x + 8, 68), (x + 7, 82), (x - 4, 82)]), hexc('c8a870')); s.fill(s.disc(x + 1.5, 60, 4), hexc('c8a870')); s.fill(s.rect(x - 4, 73, x + 7, 75), hexc('c84a3a'))  # 연습용 허수아비
    s.fill(s.rect(318, 66, 372, 70) | s.rect(320, 70, 322, 92) | s.rect(368, 70, 370, 92), hexc('6a5240'))
    for i in range(7): s.fill(s.rect(324 + i * 6.6, 54, 325.6 + i * 6.6, 88), hexc(['a8acb4', '7a5a3a'][i % 2]))
    fig(s, 128, 94, 2.1, **TAE, arm='out'); bare_tree(s, 392, 80, 34, 1210, blossom=False); s.fill(s.rect(60, 88, 92, 91), hexc('8a6a48')); s.fill(s.rect(63, 91, 66, 97) | s.rect(86, 91, 89, 97), hexc('6a5038')); return s

# ===== 다리와 강 =====
def mapo_bridge(s, y=62, cars=()):
    s.fill(s.rect(0, y - 6, W, y), hexc('c8ccd0')); s.fill(s.rect(0, y - 6, W, y - 4), hexc('eceef0'))
    for x in range(0, W, 6): s.fill(s.rect(x, y - 13, x + 1, y - 6), hexc('8aa0b0'))
    s.fill(s.rect(0, y - 14, W, y - 12), hexc('a8bcc8'))

@scene
def bridge_line():
    s = Scene('sp', 131); s.sky(horizon=52, cloud_y=(10, 26)); s.skyline(54, 32, 131, .55, 'b2', .1); tower(s, 64, 15, -4, 56); river(s, 52, 62)
    s.fill(s.rect(0, 62, W, H), hexc('8e9096')); s.fill(s.rect(0, 62, W, 70), hexc('bcb8b0')); s.fill(s.rect(0, 69, W, 71), hexc('e4e2dc'))
    for x in range(0, W, 7): s.fill(s.rect(x, 52, x + 1, 62), hexc('8aa0b0'))
    s.fill(s.rect(0, 51, W, 53), hexc('a8bcc8')); s.fill(s.rect(0, 72, W, H) & (s.rect(0, 84, W, 86)) & (s.X.astype(int) % 36 < 20), hexc('f0ece0'), .9)
    tear(s, 214, 40, 15, 25, inside='0c2a34', edge='5ad8d0', seed=131)
    for i in range(16): x = 202 + i * 1.7; s.fill(s.rect(x, 58, x + 1, 64 + (i * 7) % 7), hexc('9ae8e8'), .7, lit=False)  # 흘러내리는 물
    s.fill(s.poly([(186, 65), (244, 65), (262, 73), (170, 73)]), hexc('5a7a86'), .7); s.lamps.append((214, 42, 70, hexc('5ae0d8'), .5))
    for x0 in (4, 92): s.fill(s.rect(x0, 56, x0 + 74, 82), hexc('3a78c0' if x0 < 50 else '4aa05a')); s.fill(s.rect(x0 + 3, 59, x0 + 71, 69), hexc('cfe2ec')); [s.fill(s.rect(x0 + 8 + j * 11, 63, x0 + 13 + j * 11, 69), hexc(['5a4a44', '2a2a34', '7a5a4a'][j % 3])) for j in range(6)]; s.fill(s.disc(x0 + 14, 83, 5) | s.disc(x0 + 60, 83, 5), hexc('22242c'))  # 멈춘 버스들
    s.fill(s.line([(168, 80), (300, 80)], 2), hexc('f8d030')); [s.fill(s.rect(172 + j * 10, 79, 176 + j * 10, 82), hexc('1e1e22')) for j in range(13)]
    for x in (168, 300): s.fill(s.rect(x - 1, 74, x + 2, 90), hexc('e8743a')); s.fill(s.rect(x - 4, 89, x + 5, 91), hexc('c85a2a'))
    s.fill(s.rect(318, 60, 400, 88), hexc('f4f4f2')); s.fill(s.rect(318, 74, 400, 78), hexc('e8743a')); s.fill(s.rect(322, 63, 344, 72), hexc('8ab0c8')); s.glowfill(s.rect(350, 57, 368, 60), hexc('ff4a3a'), 1.0); s.fill(s.disc(334, 89, 5) | s.disc(386, 89, 5), hexc('22242c'))
    fig(s, 268, 94, 2.0, hair='2a2a30', coat='e8743a'); s.fill(s.rect(265, 83, 271, 84), hexc('f8f0a0')); fig(s, 236, 96, 2.1, **TAE); return s

@scene
def bridge_day():
    s = Scene('sp', 133); s.t = dict(s.t, glow=(214, 14, 'fff6d0', .5)); s.sky(horizon=52, cloud_y=(8, 24)); s.skyline(54, 32, 131, .55, 'b2', .1); tower(s, 64, 15, -4, 56); river(s, 52, 62, .9)
    s.fill(s.rect(0, 62, W, H), hexc('9a9a9c')); s.fill(s.rect(0, 62, W, 70), hexc('d0c8ba')); s.fill(s.rect(0, 69, W, 71), hexc('f0ece2'))
    for x in range(0, W, 7): s.fill(s.rect(x, 52, x + 1, 62), hexc('9ab0be'))
    s.fill(s.rect(0, 51, W, 53), hexc('c4d4dc')); s.rgb += s.poly([(190, 0), (240, 0), (330, H), (120, H)])[..., None] * hexc('fff4d0') * .10
    s.fill(s.poly([(150, 66), (280, 66), (300, 76), (130, 76)]), hexc('b8d4de'), .7)  # 젖은 보도에 쏟아진 햇살
    s.fill(s.rect(6, 56, 80, 82), hexc('3a78c0')); s.fill(s.rect(9, 59, 77, 69), hexc('d8e8f0')); [s.fill(s.rect(14 + j * 11, 63, 19 + j * 11, 69), hexc(['5a4a44', '2a2a34', '7a5a4a'][j % 3])) for j in range(6)]; s.fill(s.disc(20, 83, 5) | s.disc(66, 83, 5), hexc('22242c'))
    s.fill(s.rect(330, 58, 406, 86), hexc('f6f6f4')); s.fill(s.rect(330, 72, 406, 76), hexc('d84a3a')); s.fill(s.rect(334, 61, 354, 70), hexc('8ab0c8')); s.fill(s.rect(372, 61, 378, 71) | s.rect(369, 64, 381, 68), hexc('d84a3a')); s.fill(s.disc(346, 87, 5) | s.disc(394, 87, 5), hexc('22242c'))
    for i, x in enumerate((176, 188, 200)): fig(s, x, 88, 1.5, hair='1c1a20', coat='6a7a9a', legs='3a3a48'); s.fill(s.poly([(x - 4, 82), (x + 4, 82), (x + 3, 77), (x - 3, 77)]), hexc(['e8a0a0', 'f0d890', 'a8c8e8'][i]))
    fig(s, 160, 91, 1.9, hair='3a2a22', coat='b89a7a', arm='out'); fig(s, 236, 96, 2.1, **TAE); fig(s, 272, 95, 2.2, **HAN, bag='f4c8d4'); fig(s, 306, 92, 1.8, hair='8a5a34', coat='2c3f66')
    crowd(s, [(96 + i * 11, 80 + i % 2, 1.2) for i in range(5)], seed=133); return s

@scene
def riverside_day():
    s = Scene('sp', 135); s.sky(horizon=58, cloud_y=(20, 36)); s.skyline(58, 36, 135, .55, 'b2', .1); tower(s, 300, 15, 14, 60); river(s, 58, 74)
    s.fill(s.rect(0, 0, W, 16), hexc('9aa0a8')); s.fill(s.rect(0, 14, W, 18), hexc('7a808a')); s.fill(s.rect(0, 0, W, 3), hexc('c8ccd0'))
    for x in (54, 356): s.fill(s.poly([(x - 14, 16), (x + 14, 16), (x + 10, 78), (x - 10, 78)]), hexc('a8aeb4')); s.fill(s.poly([(x + 2, 16), (x + 14, 16), (x + 10, 78), (x + 2, 78)]), hexc('868c94'))
    for i in range(18): x = 180 + (i * 37) % 60; y = 18 + (i * 23) % 40; s.fill(s.rect(x, y, x + 1, y + 4), hexc('a8ecec'), .9, lit=False)  # 비도 안 오는데 떨어지는 물
    s.fill(s.rect(0, 74, W, H), hexc('9ab070')); s.fill(s.rect(0, 74, W, H) & (s.noise(5, 2, 2, seed=5) > .6), hexc('b0c484'), .8); s.fill(s.rect(0, 74, W, 77), hexc('c8c0b0'))
    r = rnd(135)
    for x in list(range(4, 44, 3)) + list(range(372, 410, 3)): s.fill(s.disc(x, 78 + r.integers(-3, 4), 2), hexc(['f4d030', 'f8e060'][x % 2]))  # 개나리
    s.fill(s.rect(108, 82, 296, 84), hexc('4a90c8')); s.fill(s.rect(100, 84, 304, 98), hexc('5aa0d4'))
    for row in range(2):
        for i in range(12): x = 116 + i * 15 + row * 5; y = 88 + row * 9; s.fill(s.rect(x - 3, y - 6, x + 3, y), hexc('4a5470')); s.fill(s.disc(x, y - 8, 2), hexc('e6c6ac')); s.fill(s.disc(x, y - 9, 2.1) & (s.Y < y - 8), hexc('1c1a20')); s.fill(s.rect(x - 2, y - 2, x + 3, y), hexc('fbf8ec'))
    fig(s, 328, 94, 2.0, hair='3a2a22', coat='b89a7a', arm='out'); return s

@scene
def alley_day():
    s = Scene('sp', 137); s.sky(horizon=50, cloud_y=(8, 22)); s.skyline(56, 34, 137, .4, 'b2', .05, x0=150, x1=262); tower(s, 214, 9, -4, 54, ring=False)
    s.fill(s.rect(0, 60, W, H), hexc('b0aaa2')); s.fill(s.poly([(182, 58), (232, 58), (330, H), (80, H)]), hexc('9c9892')); s.fill(s.poly([(204, 58), (210, 58), (216, H), (196, H)]), hexc('c4beb4'), .6)
    for x0, x1, y0, c in ((0, 84, 0, 'c08868'), (84, 142, 10, 'dcd2c0'), (142, 178, 22, 'b89c88')):
        s.fill(s.poly([(x0, y0), (x1, y0 + (x1 - x0) * .1), (x1, 62 + (178 - x1) * .1), (x0, 62 + (178 - x0) * .2)]), hexc(c))
    for x0, x1, y0, c in ((326, 410, 0, 'a8b4b8'), (270, 326, 10, 'd8b898'), (236, 270, 22, 'c4c0b4')):
        s.fill(s.poly([(x0, y0 + (x1 - x0) * .1), (x1, y0), (x1, 62 + (x1 - 236) * .2), (x0, 62 + (x0 - 236) * .1)]), hexc(c))
    for x, y, w, h in ((12, 10, 14, 14), (36, 12, 14, 14), (60, 14, 12, 13), (94, 20, 12, 11), (116, 22, 10, 10), (340, 10, 14, 14), (366, 10, 14, 14), (284, 20, 11, 11), (304, 18, 11, 11)): s.fill(s.rect(x, y, x + w, y + h), hexc('7a9ab0')); s.fill(s.rect(x, y, x + w, y + 2), hexc('eef4f6')); s.fill(s.rect(x + w / 2, y, x + w / 2 + 1, y + h), hexc('eef4f6'))
    s.fill(s.rect(10, 42, 76, 80), hexc('4a90c8')); s.fill(s.rect(10, 38, 76, 45), hexc('f4f4f0')); s.fill(s.rect(14, 40, 72, 43) & (s.X.astype(int) % 7 < 5), hexc('3a78c0')); s.fill(s.rect(14, 46, 72, 60), hexc('b8bec4')); [s.fill(s.rect(14, y, 72, y + 1), hexc('8a9098')) for y in range(48, 60, 3)]; s.fill(s.rect(14, 60, 72, 80), hexc('dfeef4'))  # 반만 내린 셔터
    s.fill(s.poly([(300, 54), (352, 54), (358, 62), (294, 62)]) & ((s.X // 6).astype(int) % 2 == 0), hexc('f0843a')); s.fill(s.poly([(300, 54), (352, 54), (358, 62), (294, 62)]) & ((s.X // 6).astype(int) % 2 == 1), hexc('fdf4e4')); s.fill(s.rect(300, 72, 352, 90), hexc('d8d4cc')); s.fill(s.rect(306, 68, 346, 73), hexc('3a3a42')); s.glowfill(s.rect(312, 73, 340, 74), hexc('ffa040'), .7); s.fill(s.rect(298, 62, 300, 90) | s.rect(352, 62, 354, 90), hexc('8a8a90')); wisp(s, 320, 66, 14, .7); wisp(s, 332, 66, 12, .6)  # 붕어빵 천막
    fig(s, 366, 92, 1.9, hair='c8c8c8', coat='8a6a7a')
    s.fill(s.line([(70, 6), (205, 26), (340, 4)]), hexc('4a4a52')); crowd(s, [(156, 72, 1.2), (172, 70, 1.1), (246, 72, 1.2), (190, 76, 1.4), (132, 84, 1.7)], seed=137)
    for x, y in ((158, 63), (192, 66), (248, 63), (135, 72)): s.glowfill(s.rect(x, y, x + 2, y + 2), hexc('ff6a4a'), 1.0)  # 울리는 휴대폰
    fig(s, 222, 97, 2.3, **HAN, bag='f4c8d4'); return s

@scene
def bakery():
    s = Scene('sp', 139); s.t = dict(s.t, wall='f4e4d8', wall2='e0ccbc', floor='c8a482', trim='c87a7a'); s.room(bx0=84, bx1=326, by0=10, by1=62, windows=0, floor_kind='tiles')
    s.fill(s.rect(84, 10, 326, 18), hexc('c87a7a')); s.fill(s.rect(170, 12, 240, 16) & (s.X.astype(int) % 9 < 6), hexc('fff4f0'), lit=False)
    for y in (24, 36):
        s.fill(s.rect(104, y + 8, 200, y + 10), hexc('a87a5a'))
        for i in range(9): x = 108 + i * 10; s.fill(s.disc(x + 3, y + 6, 3.4) & (s.Y < y + 8), hexc(['d89a5a', 'e8b878', 'b87a42'][i % 3]))
    s.fill(s.rect(216, 22, 308, 46), hexc('6a4a44')); s.fill(s.rect(222, 27, 280, 28) | s.rect(222, 32, 268, 33) | s.rect(222, 37, 288, 38), hexc('fdf4e8'), .9, lit=False)
    s.fill(s.rect(118, 56, 296, 82), hexc('a87a5a')); s.fill(s.rect(122, 58, 292, 72), hexc('dff0f4')); s.fill(s.rect(116, 53, 298, 57), hexc('e8d4bc'))  # 진열장
    for i in range(10): x = 128 + i * 16; s.fill(s.rect(x, 65, x + 10, 71), hexc('f8e8c8')); s.fill(s.rect(x, 67, x + 10, 68), hexc('e85a6a')); s.fill(s.disc(x + 5, 63, 2), hexc('e8303e'))  # 딸기 밀푀유
    fig(s, 205, 66, 1.9, hair='5a4030', coat='fdfaf4'); s.fill(s.rect(118, 56, 296, 58) | s.rect(116, 53, 298, 57), hexc('e8d4bc'))
    s.fill(s.rect(260, 47, 274, 53), hexc('f4c8d4')); s.fill(s.rect(266, 47, 268, 53) | s.rect(260, 49, 274, 50), hexc('d84a5a'))
    for x in (150, 205, 260): s.pendant(x, 0, 10, 46, .5)
    fig(s, 330, 98, 2.4, **HAN); fig(s, 366, 98, 1.6, hair='2a2024', coat='f0b0b8', legs='4a5a8a'); crowd(s, [(18, 98, 2.2), (46, 97, 2.1), (74, 98, 2.2)], seed=139); return s

# ===== 게이트 안: 물에 잠긴 폐역 =====
@scene
def sunken_gate():
    s = Scene('sunk', 141); s.room(bx0=104, bx1=306, by0=12, by1=62, windows=0, floor_kind='tiles')
    s.fill(s.rect(104, 12, 306, 62) & ((s.X.astype(int) % 8 == 0) | (s.Y.astype(int) % 6 == 0)), hexc('446058'), .7)
    s.fill(s.rect(150, 18, 260, 28), hexc('20403c')); s.fill(s.rect(184, 21, 230, 25) & (s.X.astype(int) % 11 < 8), hexc('c8e8dc'), lit=False); s.fill(s.rect(156, 21, 180, 25), hexc('32524c'))  # 앞 두 글자가 지워진 역 이름
    s.fill(s.rect(24, 22, 58, 62), hexc('8a9a8a')); s.fill(s.rect(27, 25, 55, 50), hexc('5a86a0')); s.fill(s.rect(38, 28, 43, 50), hexc('e8ecf0')); s.fill(s.rect(29, 53, 53, 55) | s.rect(29, 57, 47, 58), hexc('d8d0b0'))  # 2007년 봄의 영화 포스터
    for i in range(6): x = 122 + i * 30; s.fill(s.rect(x, 48, x + 12, 72), hexc('7a8a86')); s.fill(s.rect(x, 48, x + 12, 51), hexc('a8b8b2')); s.fill(s.rect(x + 12, 54, x + 24, 56), hexc('5a6a66')); s.glowfill(s.rect(x + 4, 52, x + 8, 54), hexc('ff5a4a' if i % 3 else '5affa0'), .9)  # 개찰구
    for x0, x1 in ((70, 110), (180, 230), (300, 340)): s.glowfill(s.rect(x0, 6, x1, 8), hexc('d8fff0'), 1.1); s.lamps.append(((x0 + x1) / 2, 10, 80, hexc('c8ffe8'), .7))
    wt = s.rect(0, 66, W, H); s.fill(wt, s.vgrad([(66, hexc('12322f')), (H, hexc('050f10'))]), .93, lit=False); s.fill(wt & (s.noise(16, 1, 2, seed=3) > .62), hexc('6ac8b0'), .4, lit=False)
    for x in (92, 246, 352): s.glowfill(s.rect(x - 22, 82, x + 22, 84), hexc('a8ffe0'), .8); s.rgb += (np.clip(1 - np.hypot((s.X - x) / 46, (s.Y - 83) / 12), 0, 1) ** 2)[..., None] * hexc('6ae8c8') * .5  # 물속에서 켜진 형광등
    for x, y in ((36, 40), (84, 34), (140, 42), (272, 38), (318, 32), (350, 46), (386, 36), (60, 70), (300, 66), (376, 72)):  # 표지판 해파리
        s.glowfill(s.rect(x - 6, y - 3, x + 6, y + 3), hexc('3aff8a'), 1.0); s.fill(s.rect(x - 4, y - 1, x + 2, y + 1), hexc('eafff2'), lit=False); s.lamps.append((x, y, 26, hexc('4aff9a'), .6))
        for j in range(3): s.fill(s.line([(x - 4 + j * 4, y + 3), (x - 5 + j * 4 + (j % 2) * 2, y + 9)]), hexc('8affc0'), .7, lit=False)
    fig(s, 196, 84, 2.1, **TAE); fig(s, 222, 78, 1.8, hair='8a5a34', coat='2c3f66'); s.fill(s.rect(186, 76, 232, 86), hexc('0e2826'), .7, lit=False); return s

def platform(s, water=78, hole=False):
    s.fill(np.ones((H, W), bool), s.C('ceil'))
    s.fill(s.rect(0, 14, W, 62), s.C('wall')); s.fill(s.rect(0, 14, W, 62) & ((s.X.astype(int) % 9 == 0) | (s.Y.astype(int) % 7 == 0)), hexc('446058'), .7); s.fill(s.rect(0, 20, W, 24), hexc('c8a04a'), .8)
    for x in range(10, W, 74): s.fill(s.rect(x, 8, x + 40, 10), hexc('2a3a38')); (s.glowfill(s.rect(x, 8, x + 40, 10), hexc('d8fff0'), 1.0), s.lamps.append((x + 20, 12, 66, hexc('c8ffe8'), .6))) if (x // 74) % 2 == 0 else None
    s.fill(s.rect(24, 30, 330, 66), hexc('b8c4c0')); s.fill(s.rect(24, 30, 330, 34), hexc('8a9692')); s.fill(s.rect(24, 58, 330, 62), hexc('3aa06a'))  # 불 켜진 빈 열차
    for i in range(7):
        x = 32 + i * 43
        s.glowfill(s.rect(x, 37, x + 26, 54), hexc('ffe8a8'), .55); s.fill(s.rect(x, 48, x + 26, 54), hexc('5a7a6a'), .9, lit=False); s.fill(s.rect(x + 30, 36, x + 40, 64), hexc('98a4a0')); s.glowfill(s.rect(x + 32, 38, x + 38, 52), hexc('ffe8a8'), .4)
    s.lamps.append((180, 46, 170, hexc('ffe0a0'), .5))
    s.fill(s.poly([(330, 30), (352, 34), (362, 48), (362, 66), (330, 66)]), hexc('a4b0ac')); s.glowfill(s.poly([(336, 37), (350, 39), (356, 50), (336, 50)]), hexc('d8fff0'), .5)
    s.fill(s.rect(0, 64, W, water), hexc('4a5a56')); s.fill(s.rect(0, 64, W, 66), hexc('e0c040')); s.fill(s.rect(0, water - 3, W, water), hexc('2e3c3a'))
    wt = s.rect(0, water, W, H); s.fill(wt, s.vgrad([(water, hexc('15403c')), (H, hexc('050f10'))]), lit=False); s.fill(wt & (s.noise(18, 1, 2, seed=6) > .6), hexc('6ac8b0'), .45, lit=False)
    for x in (70, 210, 330): s.rgb += (np.clip(1 - np.hypot((s.X - x) / 60, (s.Y - 92) / 9), 0, 1) ** 2)[..., None] * hexc('6ae8c8') * .4
    scraps(s, 120, (0, water, W, H), seed=8); scraps(s, 24, (0, 66, W, water), seed=9)

@scene
def sunken_platform():
    s = Scene('sunk', 143); platform(s)
    for x in (16, 386): s.fill(s.rect(x - 9, 0, x + 9, 78), hexc('5a7a72')); s.fill(s.rect(x + 3, 0, x + 9, 78), hexc('42605a')); s.fill(s.rect(x - 9, 40, x + 9, 44), hexc('c8a04a'))
    fig(s, 200, 77, 1.9, **TAE); s.indoor = True; return s

@scene
def sunken_torn():
    """천장이 종이처럼 갈라진 승강장"""
    s = Scene('sunk', 145); platform(s); r = rnd(145)
    top = [(120, 0)] + [(120 + i * 12 + r.integers(-4, 5), 10 + r.integers(0, 12) + (12 if 4 < i < 10 else 0)) for i in range(15)] + [(300, 0)]
    s.fill(s.poly(top), s.vgrad([(0, hexc('1a3a5a')), (30, hexc('3a7a8a'))]), lit=False); s.rim(s.poly(top), 0, -1, hexc('f4fffa'), .9)
    for x, l in ((132, 16), (286, 18), (164, 9), (258, 10)): s.fill(s.poly([(x - 9, 8), (x + 9, 10), (x + (12 if x < 200 else -12), 14 + l)]), hexc('8aa49c')); s.fill(s.line([(x - 9, 8), (x + (12 if x < 200 else -12), 14 + l)]), hexc('e8f4ee'), .8)
    s.rgb += s.poly([(160, 0), (262, 0), (320, H), (110, H)])[..., None] * hexc('a8e8f0') * .10; s.lamps.append((208, 6, 130, hexc('b8f0ff'), .8))
    fig(s, 214, 40, 2.3, **HAN); fig(s, 150, 77, 1.8, **TAE); fig(s, 126, 77, 1.7, hair='8a5a34', coat='2c3f66'); s.indoor = True; return s

# ===== 집과 거리 =====
def penthouse(s, night=False):
    s.fill(np.ones((H, W), bool), s.C('ceil')); glass_wall(s, 40, 8, 372, 66, n=7, tower_x=128, seed=151, frame='2a2c34' if night else '7a828c', horizon=50)
    s.fill(s.rect(0, 0, 40, 72), s.C('wall')); s.fill(s.rect(372, 0, W, 72), s.C('wall') * .92); s.fill(s.rect(0, 0, W, 8), s.C('ceil')); s.fill(s.rect(0, 66, W, H), s.C('floor'))
    for k in range(-14, 15): s.fill(s.line([(205 + k * 16, 66), (205 + k * 34, H)]) & (s.Y > 66), s.C('floor') * .84, .8)
    for i in range(7): x0 = 44 + i * 47.4; s.rgb += s.poly([(x0, 67), (x0 + 42, 67), (x0 + 30 + (x0 - 205) * .12, 90), (x0 - 14 + (x0 - 205) * .12, 90)])[..., None] * hexc('fff0d8') * (.10 if not night else .06)
    s.fill(s.poly([(150, 72), (300, 72), (308, 80), (142, 80)]), hexc('e4e2de' if not night else '6a6474')); s.fill(s.rect(142, 80, 308, 90), hexc('c8c4be' if not night else '524c5e')); s.fill(s.rect(146, 62, 304, 74), hexc('f2f0ec' if not night else '7c7488'))  # 긴 소파
    for i in range(6):  # 부채꼴로 펼친 태블릿 여섯 대
        x = 180 + i * 17; y = 78 - abs(i - 2.5) * .8; s.fill(s.rect(x - 6, y - 5, x + 6, y + 3), hexc('1a1c24'))
        if i < 5: s.glowfill(s.rect(x - 5, y - 4, x + 5, y + 2), hexc(['5a9ae0', '4ac88a', 'e8b85a', '6a8ad8', '5ac8c8'][i]), .7)
    s.fill(s.rect(330, 74, 364, 78), hexc('d8c8b0')); s.fill(s.rect(334, 78, 337, 92) | s.rect(357, 78, 360, 92), hexc('8a7a68')); s.fill(s.rect(338, 69, 350, 74), hexc('f4c8d4')); s.fill(s.rect(338, 71, 350, 72), hexc('d86a7a'))  # 마카롱 상자
    s.fill(s.rect(6, 46, 34, 50), hexc('e8e4dc')); s.fill(s.rect(6, 50, 34, 92), hexc('c4beb4')); s.fill(s.rect(12, 34, 26, 46), hexc('3a3e48')); s.glowfill(s.rect(14, 36, 17, 38), hexc('ff7a4a'), .9); s.fill(s.rect(20, 42, 24, 46), hexc('ffffff'))  # 커피 기계
    s.indoor = True

@scene
def penthouse_day():
    s = Scene('sp', 151); s.t = dict(s.t, wall='eceae6', floor='c8bcae', ceil='f6f5f2'); penthouse(s); fig(s, 104, 92, 2.5, **HAN); return s

@scene
def penthouse_night():
    s = Scene('spn', 151); s.t = dict(s.t, wall='4a4a62', floor='3e3a4c', ceil='26263a'); penthouse(s, True); fig(s, 104, 92, 2.5, **HAN); s.lamps.append((240, 60, 190, hexc('ffd8a0'), .8)); return s

@scene
def penthouse_dusk():
    s = Scene('spd', 151); s.t = dict(s.t, wall='7a6a78', floor='6a5a62', ceil='564a5c'); penthouse(s, True); s.fill(s.rect(214, 91, 226, 95), hexc('f8f4ea'), lit=False); fig(s, 104, 92, 2.5, **HAN); s.lamps.append((205, 40, 220, hexc('ffb080'), .5)); return s

@scene
def home_taeha():
    s = Scene('sp', 153); s.t = dict(s.t, wall='ece4d4', wall2='cfc4b0', floor='b48e68', trim='8a7a5a'); s.room(bx0=100, bx1=312, by0=9, by1=66, windows=0); s.window(122, 14, 176, 44, 'rect')
    s.fill(s.rect(118, 44, 180, 47), hexc('a88a62')); [s.fill(s.rect(x, 39, x + 6, 44), hexc('c87a52')) or s.fill(s.disc(x + 3, 37, 3), hexc('5a9a5a')) for x in (126, 162)]  # 창턱의 대파와 상추
    s.fill(s.rect(204, 40, 308, 66), hexc('d8ccb4')); s.fill(s.rect(202, 37, 310, 41), hexc('f2ece0')); [s.fill(s.rect(x, 44, x + 22, 64), hexc('e6dcc6')) for x in (206, 230, 254)]; s.fill(s.rect(280, 12, 308, 66), hexc('e4e8ea')); s.fill(s.rect(280, 30, 308, 31), hexc('a8b0b4')); [s.fill(s.rect(x, y, x + 6, y + 5), hexc(c)) for x, y, c in ((284, 16, 'f8e060'), (293, 18, 'a8d8e8'), (285, 36, 'f4a8b0'), (295, 40, 'c8e8a8'))]
    s.fill(s.rect(204, 13, 272, 26), hexc('e6dcc6')); s.fill(s.rect(238, 13, 239, 26), hexc('b0a488')); s.fill(s.rect(214, 29, 232, 37), hexc('c8a048')); s.fill(s.rect(212, 28, 234, 30), hexc('e0ba60')); s.glowfill(s.rect(215, 36, 231, 37), hexc('5a9aff'), .8); wisp(s, 220, 26, 12, .8); wisp(s, 227, 26, 10, .7)  # 양은 냄비
    s.fill(s.rect(14, 82, 104, 94), hexc('5a7a9c')); s.fill(s.rect(14, 78, 104, 84), hexc('eef0f2')); s.fill(s.rect(16, 74, 40, 81), hexc('ffffff'))  # 이불 갠 요
    s.fill(s.poly([(156, 82), (256, 82), (262, 88), (150, 88)]), hexc('b8895c')); s.fill(s.rect(150, 88, 262, 91), hexc('8a6442')); s.fill(s.rect(156, 91, 160, 99) | s.rect(252, 91, 256, 99), hexc('6a4c34'))
    s.fill(s.poly([(181, 78), (195, 78), (192, 84), (184, 84)]), hexc('f4f0e6')); s.fill(s.rect(181, 77, 195, 79), hexc('ffffff')); s.fill(s.rect(183, 77, 193, 78), hexc('e8a050')); wisp(s, 188, 76, 10, .7); s.fill(s.rect(204, 80, 216, 84), hexc('6a4a3a')); s.fill(s.rect(224, 81, 232, 84), hexc('d85a3a')); s.fill(s.rect(238, 78, 246, 84), hexc('2a3a5a'))
    s.fill(s.rect(340, 30, 372, 78), hexc('8a6e50')); s.fill(s.rect(343, 33, 369, 76), hexc('a8875e')); s.fill(s.rect(350, 38, 364, 58), hexc('2c3f66')); s.fill(s.rect(354, 36, 360, 39), hexc('6a7a94'))  # 걸어 둔 점퍼
    if dim(s): s.pendant(206, 0, 8, 170, .85); s.glowfill(s.rect(200, 8, 212, 10), hexc('fff0c8'), .7)
    fig(s, 290, 98, 2.4, hair='3f8a5a', coat='8a9aa8', legs='4a5060'); return s

@scene
def yeonnam_alley():
    s = Scene('sp', 155); s.sky(horizon=54, cloud_y=(10, 26)); day = not dim(s) 
    s.skyline(56, 38, 155, .5, 'b2', .05); s.fill(s.rect(0, 60, W, H), hexc('b0a8a0' if day else '5c5060')); s.fill(s.poly([(176, 58), (238, 58), (320, H), (90, H)]), hexc('c2bab0' if day else '6e6070'))
    for x0, x1, y0, c in ((0, 92, 6, '8a5a50'), (92, 150, 20, '7a6a74'), (150, 180, 32, '6a5466')): s.fill(s.poly([(x0, y0), (x1, y0 + (x1 - x0) * .12), (x1, 60 + (180 - x1) * .12), (x0, 60 + (180 - x0) * .2)]), hexc(c) * (1.45 if day else 1))
    for x0, x1, y0, c in ((318, 410, 6, '7a7484'), (262, 318, 20, '94685a'), (234, 262, 32, '6a5a70')): s.fill(s.poly([(x0, y0 + (x1 - x0) * .12), (x1, y0), (x1, 60 + (x1 - 234) * .2), (x0, 60 + (x0 - 234) * .12)]), hexc(c) * (1.45 if day else 1))
    for x0, y0, x1, y1 in ((12, 46, 44, 74), (54, 46, 84, 70), (100, 44, 122, 62), (128, 44, 144, 60), (330, 46, 362, 74), (370, 44, 402, 76), (272, 44, 294, 62)): s.fill(s.rect(x0 - 1, y0 - 1, x1 + 1, y1), hexc('3a2c38')); (s.fill(s.rect(x0, y0, x1, y1), hexc('cfe2e8')) if day else s.glowfill(s.rect(x0, y0, x1, y1), hexc('ffd494'), .7)); s.fill(s.rect((x0 + x1) / 2, y0, (x0 + x1) / 2 + 1, y1), hexc('5a4038'), lit=False); None if day else s.lamps.append(((x0 + x1) / 2, y1, 44, hexc('ffd494'), .5))
    for x, y, c in ((16, 38, 'ff8a6a'), (62, 38, '6ad8c8'), (334, 38, 'ffb84a'), (276, 36, 'c88aff')): neon(s, x, y, x + 22, y + 5, c, .5 if day else 1.0)
    for x in range(20, 400, 26): y = 30 + 6 * np.sin(x / 40); s.glowfill(s.rect(x, y, x + 2, y + 2), hexc('ffe8b0'), 1.1)
    s.fill(np.abs(s.Y - (28 + 6 * np.sin(s.X / 40))) < .5, hexc('3a2c38'), .8)
    crowd(s, [(140, 78, 1.5), (152, 78, 1.5), (256, 76, 1.4), (292, 88, 1.8), (110, 92, 1.9), (206, 70, 1.1)], seed=155); s.fill(s.rect(26, 74, 36, 84), hexc('e8e0d4')); s.fill(s.rect(28, 76, 34, 77) | s.rect(28, 79, 33, 80), hexc('4a3a3a')); s.fill(s.disc(388, 88, 5) | s.disc(382, 91, 4), hexc('4a7a5a')); return s

@scene
def mangwon_market():
    s = Scene('sp', 157); s.t = dict(s.t, amb=.94); s.fill(np.ones((H, W), bool), hexc('dfe8ec'))
    for k in range(9): r = 30 + k * 26; s.fill(np.abs(np.hypot((s.X - 205) / 1.5, s.Y - 62) - r) < 1.4 + k * .3, hexc('9ab0bc'))
    s.fill((np.hypot((s.X - 205) / 1.5, s.Y - 62) > 36) & (s.Y < 60) & (((s.X + s.Y * 2).astype(int) // 12) % 2 == 0), hexc('c4e0e8'), .5); s.fill(s.rect(0, 62, W, H), hexc('b4aa9c')); s.fill(s.poly([(186, 60), (224, 60), (320, H), (90, H)]), hexc('c8beb0'))
    signs = ['d84a3a', '2f7a5a', 'e8a030', '2f4a7a', 'c85a8a', '5a7a3a']
    for side in (-1, 1):
        for k in range(5):
            xa = 205 + side * (24 + k * 26 + k * k * 4); xb = 205 + side * (24 + (k + 1) * 26 + (k + 1) ** 2 * 4 - 2); x0, x1 = min(xa, xb), max(xa, xb); t = 26 - k * 5; b = 64 + k * 8
            s.fill(s.rect(x0, t + 8, x1, b), hexc('8a7462')); s.fill(s.rect(x0, t, x1, t + 9 + k), hexc(signs[(k * 2 + (side > 0)) % 6])); s.fill(s.rect(x0 + 3, t + 3, x1 - 3, t + 5 + k // 2) & (s.X.astype(int) % (5 + k) < 3 + k // 2), hexc('ffffff'), lit=False)
            s.glowfill(s.rect((x0 + x1) / 2 - 2, t + 12 + k, (x0 + x1) / 2 + 2, t + 14 + k), hexc('fff0c0'), .9)
            cols = [('e84a3a', 'f8a030'), ('5aa04a', 'e8e8d8'), ('d8a060', 'f0d0a0'), ('88b8d0', 'c8d8e0'), ('c8483a', '8ab04a')][(k + (side > 0) * 2) % 5]
            s.fill(s.rect(x0, b - 10 - k, x1, b), hexc('a88460')); [s.fill(s.rect(x0 + 1 + j * (3 + k * .6), b - 14 - k - (j % 2), x0 + 3.4 + j * (3 + k * .6) + k * .4, b - 9 - k), hexc(cols[j % 2])) for j in range(int((x1 - x0) / (3 + k * .6)))]
    crowd(s, [(190, 68, 1.0), (214, 70, 1.1), (172, 76, 1.4), (240, 78, 1.5), (156, 88, 1.8), (258, 92, 1.9), (204, 80, 1.5)], seed=157); fig(s, 220, 99, 2.3, **TAE); s.fill(s.rect(226, 88, 234, 97), hexc('f8f8f8')); s.fill(s.line([(230, 88), (235, 78)]), hexc('5ab04a')); wisp(s, 60, 60, 16, .8); wisp(s, 350, 58, 16, .8); return s

@scene
def pub_seven():
    s = Scene('spn', 159); s.t = dict(s.t, wall='4a3028', wall2='3a2622', floor='32221e', ceil='1c1412', trim='c8803a', amb=.7); s.room(bx0=80, bx1=330, by0=10, by1=62, windows=0)
    s.fill(s.rect(100, 16, 310, 48), hexc('2a1a16'))
    for y in (26, 36, 46):
        s.fill(s.rect(102, y, 308, y + 2), hexc('8a5a3a'))
        for i in range(26): x = 105 + i * 7.8; h = 5 + (i * 5 + y) % 4; c = ['5ab08a', 'c87a3a', 'a83a4a', 'd8c890', '5a8ab8'][(i + y) % 5]; s.fill(s.rect(x, y - h, x + 3.4, y), hexc(c)); s.fill(s.rect(x + 1, y - h - 2, x + 2.4, y - h), hexc(c) * .8)
    neon(s, 186, 11, 224, 15, 'ffb03a', 1.2, 60); s.fill(s.rect(90, 58, 320, 78), hexc('5a3626')); s.fill(s.rect(86, 55, 324, 59), hexc('a86a40')); [s.fill(s.rect(x, 62, x + 24, 75), hexc('482a1e')) for x in range(96, 310, 30)]
    fig(s, 206, 66, 2.0, hair='2a2024', coat='e8e0d4'); s.fill(s.rect(90, 58, 320, 78), hexc('5a3626')); s.fill(s.rect(86, 55, 324, 59), hexc('a86a40'))
    for x in (130, 168, 250, 288): s.fill(s.rect(x, 48, x + 6, 55), hexc('f0b840')); s.fill(s.rect(x, 46, x + 6, 49), hexc('fffaf0')); s.fill(s.rect(x + 6, 50, x + 8, 53), hexc('d8dce0'))
    for i, x in enumerate((120, 160, 244, 290)): s.fill(s.rect(x - 5, 82, x + 5, 85), hexc('8a4a3a')); s.fill(s.rect(x - 1, 85, x + 1, 97), hexc('3a3a42'))
    crowd(s, [(120, 90, 1.8), (290, 90, 1.8), (30, 96, 2.1), (52, 97, 2.1), (372, 96, 2.1)], seed=159); s.fill(s.rect(14, 80, 74, 84), hexc('8a5a3a')); s.fill(s.rect(20, 73, 26, 80) | s.rect(58, 73, 64, 80), hexc('f0b840')); s.fill(s.rect(36, 76, 50, 80), hexc('d8c8a8'))
    for x in (110, 205, 300): s.pendant(x, 0, 6, 80, .9)
    for x in (40, 370): s.fill(s.rect(x - 14, 24, x + 14, 50), hexc('6a4030')); s.fill(s.rect(x - 11, 27, x + 11, 47), hexc('c8b088')); s.fill(s.rect(x - 8, 30, x + 8, 32) | s.rect(x - 8, 35, x + 5, 36) | s.rect(x - 8, 39, x + 7, 40), hexc('6a4a3a'))
    return s

@scene
def forge():
    s = Scene('spd', 161); s.t = dict(s.t, wall='4a3c38', wall2='382e2c', floor='2c2626', ceil='1a1516', trim='6a4a3a', amb=.5); s.room(bx0=96, bx1=316, by0=10, by1=64, windows=0, floor_kind='tiles')
    s.fill(s.rect(0, 14, 88, 90), hexc('544642')); s.fill(s.poly([(10, 14), (78, 14), (66, 0), (22, 0)]), hexc('463a38')); s.fill(s.rect(14, 38, 76, 78), hexc('1a0e0c')); s.glowfill(s.rect(18, 54, 72, 78), hexc('ff6a24'), 1.4); s.glowfill(s.rect(26, 62, 64, 76), hexc('ffd060'), 1.3); s.glowfill(s.rect(36, 66, 54, 74), hexc('c8a0ff'), 1.0); s.lamps.append((46, 64, 210, hexc('ff8038'), 1.5))  # 마석 화로
    for i in range(9): x = 112 + i * 22; l = 14 + (i * 7) % 15; s.fill(s.rect(x, 14, x + 1, 18), hexc('8a8078')); s.fill(s.rect(x - 1, 18, x + 2.4, 18 + l), hexc(['b4b8c0', '9a9ea8', 'c8ccd4'][i % 3])); s.fill(s.rect(x - 3, 18 + l, x + 4.4, 20 + l), hexc('5a4030')); s.fill(s.rect(x, 20 + l, x + 1.6, 25 + l), hexc('7a5438'))
    s.fill(s.rect(104, 13, 312, 15), hexc('6a5a50')); s.fill(s.rect(196, 72, 236, 78), hexc('6a707c')); s.fill(s.poly([(188, 72), (240, 72), (244, 68), (176, 68)]), hexc('8a909c')); s.fill(s.rect(206, 78, 226, 86), hexc('4a4e58')); s.fill(s.rect(198, 86, 234, 94), hexc('5a4030')); s.glowfill(s.poly([(186, 67), (192, 65), (231, 65), (231, 68), (192, 68)]), hexc('ff9a40'), 1.2); s.glowfill(s.rect(194, 66, 230, 67), hexc('ffe0a0'), 1.2); s.fill(s.rect(231, 62, 233.4, 70), hexc('2a2a34')); s.fill(s.rect(233.4, 65, 246, 68), hexc('8a5a3a')); [s.fill(s.rect(x, 65, x + 1, 68), hexc('4a3020')) for x in (236, 239, 242)]; s.lamps.append((212, 66, 60, hexc('ff9a40'), .8))  # 모루 위의 장검
    fig(s, 160, 94, 2.9, hair='5a5450', coat='6a4a3a', legs='3a302e', arm='up'); s.fill(s.rect(166, 62, 176, 67), hexc('8a909c')); fig(s, 270, 95, 2.4, **TAE)
    s.fill(s.rect(330, 60, 388, 64), hexc('7a5a42')); s.fill(s.rect(334, 64, 338, 88) | s.rect(380, 64, 384, 88), hexc('5a4030')); [s.fill(s.rect(338 + i * 9, 56 - i % 2 * 2, 344 + i * 9, 60), hexc(['8a8e98', '6a5a9a', 'b08a4a'][i % 3])) for i in range(5)]; s.fill(s.rect(344, 72, 366, 90), hexc('4a3626')); s.fill(s.rect(346, 70, 364, 73), hexc('3a6a7a'))
    r = rnd(161)
    for _ in range(46): x, y = r.uniform(30, 250), r.uniform(18, 66); s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('ffb040'), .9)
    return s

# ===== 오벨리스크 프라자 =====
@scene
def dessert_lounge():
    s = Scene('sp', 171); s.t = dict(s.t, wall='f4f0ea', floor='e8e4de', ceil='fbf9f5', trim='b8924a'); s.fill(np.ones((H, W), bool), s.C('ceil')); glass_wall(s, 60, 6, 410, 62, n=6, tower_x=330, seed=171, frame='b8924a', horizon=52)
    s.fill(s.rect(0, 0, 60, 70), hexc('f0ebe2')); s.fill(s.rect(56, 0, 60, 70), hexc('b8924a')); s.fill(s.rect(0, 62, W, H), hexc('ece8e2')); s.fill(s.rect(0, 62, W, H) & (((s.X * .5 + s.Y * 2).astype(int) % 23) == 0), hexc('cfc8c0')); s.fill(s.rect(0, 62, W, 64), hexc('b8924a'))
    for i, x in enumerate((110, 176, 242, 308)):
        s.fill(s.disc(x, 76, 13) & (np.abs(s.Y - 76) < 2.4), hexc('ffffff')); s.fill(s.rect(x - 1, 78, x + 1, 89), hexc('b8924a')); s.fill(s.rect(x - 6, 88, x + 6, 90), hexc('b8924a'))
        for dx in (-20, 20): s.fill(s.rect(x + dx - 6, 78, x + dx + 6, 84), hexc('2a3a4a')); s.fill(s.rect(x + dx - 6 + (8 if dx > 0 else 0), 66, x + dx - 2 + (8 if dx > 0 else 0), 80), hexc('34485c')); s.fill(s.rect(x + dx - 5, 84, x + dx - 4, 92) | s.rect(x + dx + 4, 84, x + dx + 5, 92), hexc('b8924a'))
    s.fill(s.rect(354, 70, 398, 74), hexc('ffffff')); s.fill(s.rect(374, 74, 378, 92), hexc('b8924a'))
    for j, (y, w) in enumerate(((69, 17), (61, 12), (53, 7))): s.fill(s.rect(376 - w, y, 376 + w, y + 1.4), hexc('d8b060')); [s.fill(s.rect(376 - w + 2 + i * 5, y - 3, 379 - w + i * 5, y), hexc(['f4a8b8', 'f8e0a0', 'a8d8b0', '8a5a4a'][(i + j) % 4])) for i in range(int(w * 2 / 5))]  # 3단 트레이
    s.fill(s.rect(375.4, 50, 376.8, 70), hexc('d8b060')); fig(s, 346, 92, 2.4, **HAN); fig(s, 40, 96, 2.5, hair='2a1c1c', coat='1e1e26', legs='1e1e26'); s.fill(s.rect(44, 76, 58, 78), hexc('dfe4ea')); [s.fill(s.rect(46 + i * 4, 73, 48 + i * 4, 76), hexc(['f4c8d4', 'f8e8a0', '4a4a4a'][i])) for i in range(3)]
    s.fill(s.rect(8, 14, 50, 50), hexc('d8c8a8')); s.fill(s.rect(11, 17, 47, 47), hexc('2a3444')); s.fill(s.poly([(29, 20), (34, 44), (24, 44)]), hexc('d8b060')); return s

@scene
def obelisk_hall():
    s = Scene('sp', 173); s.t = dict(s.t, wall='2a2c36', wall2='1f212a', floor='d8d2c8', ceil='1a1c24', trim='c8a050', amb=.8); s.room(bx0=86, bx1=324, by0=8, by1=58, windows=0, floor_kind='tiles')
    for i in range(3): y = 14 + i * 15; s.fill(s.rect(86, y + 9, 324, y + 12), hexc('c8a050')); s.fill(s.rect(86, y, 324, y + 9), hexc('3a3e4c')); [s.glowfill(s.rect(94 + j * 26, y + 2, 112 + j * 26, y + 8), hexc(['ffe0a0', 'c8e4ff', 'ffd0e0'][(i + j) % 3]), .45) for j in range(9)]
    s.fill(s.poly([(205, 0), (222, 60), (188, 60)]), hexc('f0e8d8')); s.fill(s.poly([(205, 0), (222, 60), (207, 60)]), hexc('c4b898')); s.glowfill(s.rect(203, 4, 207, 8), hexc('ffe8a8'), 1.2); s.lamps.append((205, 10, 150, hexc('ffe8b8'), .7))  # 홀 한가운데의 오벨리스크
    s.fill(s.rect(172, 58, 238, 64), hexc('c8a050')); s.fill(s.rect(168, 63, 242, 67), hexc('8a6a34'))
    for side in (-1, 1):  # 에스컬레이터
        x = 205 + side * 92; s.fill(s.poly([(x - 9, 92), (x + 9, 92), (x + side * 44 + 9, 40), (x + side * 44 - 9, 40)]), hexc('6a707c')); [s.fill(s.line([(x - 8 + side * 4.4 * j, 90 - j * 5.2), (x + 8 + side * 4.4 * j, 90 - j * 5.2)]), hexc('a8b0bc')) for j in range(10)]; s.fill(s.line([(x - 9, 86), (x + side * 44 - 9, 34)], 2), hexc('c8a050'))
    for x0 in (14, 352): s.fill(s.rect(x0, 70, x0 + 44, 90), hexc('2a2c36')); s.fill(s.rect(x0 + 2, 60, x0 + 42, 74), hexc('d4ecf4'), .9); s.glowfill(s.rect(x0 + 4, 61, x0 + 40, 62), hexc('fff4d8'), 1.0); s.lamps.append((x0 + 22, 64, 50, hexc('fff0d0'), .6)); [s.fill(s.rect(x0 + 8 + i * 12, 64, x0 + 10 + i * 12, 73), hexc(['b8bcc8', 'c8a050', '8a6ad8'][i])) for i in range(3)]
    crowd(s, [(150, 78, 1.5), (164, 79, 1.5), (250, 80, 1.6), (274, 88, 1.8), (120, 92, 1.9), (206, 96, 2.0)], seed=173, cols=('8a4a5a', '3a4a6a', 'c8b8a0', '5a4a6a', '2a2a34', 'b08a5a')); s.fill(s.rect(212, 84, 220, 92), hexc('1a1c24')); s.fill(s.rect(214, 82, 218, 84), hexc('c8a050')); return s

@scene
def auction_lobby():
    s = Scene('spn', 175); s.t = dict(s.t, wall='3a2028', wall2='2c181e', floor='5a1a26', ceil='140c10', trim='c8a050', amb=.52); s.room(bx0=100, bx1=310, by0=10, by1=62, windows=0, floor_kind='carpet')
    s.fill(s.rect(158, 14, 252, 62), hexc('5a3a2a')); s.fill(s.rect(162, 18, 248, 62), hexc('2a1410')); s.fill(s.rect(204, 18, 206, 62), hexc('c8a050')); [s.fill(s.rect(x, 24, x + 30, 40) | s.rect(x, 44, x + 30, 60), hexc('6a4030')) for x in (168, 212)]; s.fill(s.disc(200, 42, 1.6) | s.disc(210, 42, 1.6), hexc('ffd880'))
    s.fill(s.rect(172, 10, 238, 15), hexc('c8a050')); s.fill(s.rect(180, 11.5, 230, 13.5) & (s.X.astype(int) % 8 < 5), hexc('2a1410'), lit=False)
    for x in (128, 284): s.fill(s.rect(x - 16, 18, x + 16, 48), hexc('c8a050')); s.fill(s.rect(x - 14, 20, x + 14, 46), hexc('1c2434')); s.fill(s.poly([(x - 12, 46), (x - 2, 26), (x + 4, 38), (x + 8, 32), (x + 14, 46)]), hexc('5a7aa8'))  # 그림
    for cx in (130, 205, 280):
        for j in range(9): s.glowfill(s.disc(cx - 14 + j * 3.5, 6 + abs(j - 4) * -.6 + 2, 1.1), hexc('fff0c8'), 1.1)
        s.lamps.append((cx, 8, 90, hexc('ffd890'), .7))
    for x in (150, 260): fig(s, x, 80, 2.1, hair='1a1a1e', coat='16161c', legs='16161c'); s.fill(s.rect(x - .6, 67, x + .8, 70), hexc('ffffff'))  # 경비
    for x0 in (22, 330): s.fill(s.rect(x0, 78, x0 + 58, 86), hexc('8a2a3a')); s.fill(s.rect(x0, 68, x0 + 58, 79), hexc('a83a4a')); s.fill(s.rect(x0, 67, x0 + 58, 69), hexc('c8a050')); s.fill(s.rect(x0 + 4, 86, x0 + 7, 92) | s.rect(x0 + 51, 86, x0 + 54, 92), hexc('c8a050'))
    crowd(s, [(44, 86, 1.9), (66, 86, 1.9), (352, 86, 1.9)], seed=175, cols=('1e1e2a', '6a2a4a', '2a3a5a')); [s.fill(s.rect(x, 70, x + 1, 92), hexc('c8a050')) for x in (172, 238)]; s.fill(s.line([(172, 74), (164, 82), (150, 84)]) | s.line([(238, 74), (248, 82), (260, 84)]), hexc('a83a4a')); return s

# ===== 지하철 2호선 =====
@scene
def subway_car():
    s = Scene('sp', 181); s.t = dict(s.t, wall='dfe4e6', wall2='c4ccd0', floor='8a9298', ceil='eef2f2', trim='3aa06a', amb=.94); s.fill(np.ones((H, W), bool), hexc('e4e9ea')); s.fill(s.rect(0, 0, W, 10), hexc('f6f8f8'))
    for x in range(-10, W, 70): s.glowfill(s.rect(x, 4, x + 46, 6), hexc('ffffff'), .5)
    for i in range(4):
        x0 = 14 + i * 100; m = s.rect(x0, 22, x0 + 74, 52); s.fill(m, s.vgrad([(22, hexc('9ac4e4')), (40, hexc('d8e8ee'))]), lit=False); s.fill(m & (s.Y > 41), hexc('86b4c8'), lit=False); s.fill(m & (s.Y > 41) & (s.noise(12, 1, 2, seed=4) > .6), hexc('e0eef2'), lit=False)
        r = rnd(181 + i); x = x0
        while x < x0 + 74: w, h = int(r.integers(5, 12)), int(r.integers(3, 11)); s.fill(m & s.rect(x, 41 - h, x + w, 41), hexc('b0bcc8'), lit=False); x += w
        if i == 2: s.fill(m & s.rect(x0 + 28, 22, x0 + 38, 43), hexc('ffffff'), lit=False); s.fill(m & s.rect(x0 + 34, 22, x0 + 38, 43), hexc('d0d8e4'), lit=False)
        s.fill(s.rect(x0 - 2, 20, x0 + 76, 22) | s.rect(x0 - 2, 52, x0 + 76, 54) | s.rect(x0 - 2, 20, x0, 54) | s.rect(x0 + 74, 20, x0 + 76, 54), hexc('9aa4aa')); s.fill(s.rect(x0 + 2, 12, x0 + 72, 18), hexc('fbfbf8')); s.fill(s.rect(x0 + 5, 14, x0 + 40, 16), hexc(['e85a4a', '3a78c0', 'e8a030', '3aa06a'][i]))
    s.fill(s.rect(0, 60, W, 80), hexc('3aa06a')); s.fill(s.rect(0, 58, W, 61), hexc('4ab87a')); s.fill(s.rect(0, 80, W, H), hexc('8a9298')); s.fill(s.rect(0, 79, W, 81), hexc('5a6268'))
    crowd(s, [(10 + i * 21 + (i * 5) % 7, 96 + (i * 3) % 6, 2.5) for i in range(20)], seed=181, cols=('3a4256', '6a4a4a', '4a5a6a', '8a7a6a', '2a3444', 'a89a8a', '5a4a6a')); s.fill(s.rect(0, 9, W, 11), hexc('b8c0c4'))
    for i in range(26):  # 손잡이. 몇 개가 거꾸로 흔들린다
        x = 8 + i * 15.6; odd = i in (6, 7, 15, 21); dx = (3 if odd else -3); s.fill(s.line([(x, 11), (x + dx, 24)]), hexc('6a7278')); s.fill(np.abs(np.hypot(s.X - (x + dx), s.Y - 28) - 4) < 1.1, hexc('f8d030' if not odd else 'e8a020'))
        if odd: s.glowfill(s.rect(x + dx - 2, 27, x + dx - 1, 28) | s.rect(x + dx + 1, 27, x + dx + 2, 28), hexc('ff3a3a'), 1.0)
    return s

@scene
def subway_bridge():
    s = Scene('sp', 183); s.sky(horizon=52, cloud_y=(10, 26)); s.skyline(54, 32, 183, .55, 'b2', .12); tower(s, 330, 16, -4, 60); river(s, 54, W); s.fill(s.rect(0, 40, W, 43), hexc('6aa088'))
    for x in range(-20, W, 40): s.fill(s.line([(x, 41), (x + 20, 64)], 2) | s.line([(x + 40, 41), (x + 20, 64)], 2) | s.rect(x, 41, x + 2, 64), hexc('5a9078'))  # 당산철교 트러스
    s.fill(s.rect(0, 62, W, 69), hexc('8a949a')); s.fill(s.rect(0, 62, W, 64), hexc('c8d0d4')); [s.fill(s.poly([(x, 69), (x + 22, 69), (x + 18, 96), (x + 4, 96)]), hexc('a4acb2')) or s.fill(s.rect(x - 6, 94, x + 28, 98), hexc('dfeaee')) for x in (40, 160, 280, 394)]
    s.fill(s.rect(-1, 42, 250, 62), hexc('e8ecee')); s.fill(s.poly([(250, 42), (264, 46), (270, 62), (250, 62)]), hexc('d0d6da')); s.fill(s.rect(0, 55, 266, 58), hexc('3aa06a')); s.fill(s.poly([(254, 46), (262, 48), (266, 54), (254, 54)]), hexc('3a4a5a'))
    for i in range(12): x = 4 + i * 21; s.fill(s.rect(x, 45, x + 14, 53), hexc('2a3a48')); s.glowfill(s.rect(x, 45, x + 14, 53), hexc('ff7a5a'), .25); s.fill(s.disc(x + 4, 51, 1.6) | s.disc(x + 10, 51, 1.6), hexc('1a1a22'), lit=False)  # 비상등만 켜진 칸
    crack = [(282, 62), (292, 60), (300, 63), (312, 59), (322, 62), (336, 58)]; s.glowfill(s.line(crack, 2), hexc('c87aff'), 1.5); s.lamps.append((308, 60, 50, hexc('c87aff'), .9)); s.glowfill(s.poly([(296, 61), (312, 50), (322, 61), (309, 66)]), hexc('5a2a8a'), .8); s.rim(s.poly([(296, 61), (312, 50), (322, 61), (309, 66)]), 0, 1, hexc('e8b8ff'), 1)
    r = rnd(183)
    for i in range(16): x, y = 280 + r.normal(0, 40), 24 + r.uniform(-14, 22); s.fill(s.line([(x - 5, y - 2), (x, y + 1), (x + 5, y - 2)], 1), hexc('2a2430')); s.fill(np.abs(np.hypot(s.X - x, s.Y - y - 3) - 2) < .8, hexc('f8d030'))  # 손잡이 박쥐
    return s

@scene
def subway_station():
    s = Scene('sp', 185); s.sky(horizon=50, cloud_y=(8, 20)); s.skyline(54, 30, 185, .5, 'b2', .08); s.fill(s.rect(0, 0, W, 12), hexc('8a969c')); s.fill(s.rect(0, 11, W, 14), hexc('5a666c')); [s.fill(s.rect(x, 12, x + 5, 74), hexc('b4bec4')) for x in (56, 196, 336)]
    s.fill(s.rect(0, 30, W, 66), hexc('e8ecee')); s.fill(s.rect(0, 54, W, 58), hexc('3aa06a')); s.fill(s.rect(0, 30, W, 33), hexc('c4ccd0'))
    for i in range(6): x = 6 + i * 70; s.fill(s.rect(x, 36, x + 36, 51), hexc('34444f')); s.fill(s.rect(x + 2, 38, x + 34, 40), hexc('a8d0e4')); s.fill(s.rect(x + 42, 34, x + 62, 66), hexc('fff4d8'), lit=False); crowd(s, [(x + 48, 66, 1.6), (x + 57, 66, 1.6)], seed=185 + i)  # 열린 문
    s.fill(s.rect(0, 66, W, H), hexc('b4b8b8')); s.fill(s.rect(0, 66, W, 69), hexc('f0d040')); s.fill(s.rect(0, 74, W, 75), hexc('9aa0a0')); s.fill(s.rect(140, 15, 262, 27), hexc('2a3a4a')); s.fill(s.rect(140, 15, 262, 18), hexc('3aa06a')); s.fill(s.rect(176, 20, 226, 25) & (s.X.astype(int) % 13 < 10), hexc('ffffff'), lit=False)
    crowd(s, [(30, 84, 1.8), (52, 88, 1.9), (92, 82, 1.7), (118, 90, 2.0), (290, 84, 1.8), (318, 90, 2.0), (356, 84, 1.8), (384, 92, 2.0)], seed=186); [s.fill(s.rect(x, y, x + 3, y + 4), hexc('ffffff')) for x, y in ((36, 72), (98, 70), (124, 76), (324, 76), (362, 72))]
    fig(s, 196, 97, 2.3, **TAE); fig(s, 222, 97, 2.4, **HAN, bag='e8c890'); return s

# ===== 일상 화면의 서울 하늘 =====
def seoul_view(s, night=False, blossom=False, seed=191):
    s.sky(horizon=62, cloud_y=(14, 34)); s.skyline(60, 26, seed, .6, 'b2', .15, wins=60 if night else 0); tower(s, 205, 22, -4, 64, .5); cloud_cap(s, 205, 24, 3, .92, seed=7); river(s, 62, 78); s.fill(s.rect(0, 64, W, 67), hexc('c8ccd0' if not night else '4a5478')); [s.fill(s.rect(x, 66, x + 4, 76), hexc('a4aab0' if not night else '3a4468')) for x in range(8, W, 34) if not 170 < x < 240]
    s.skyline(98, 74, seed + 1, .12, 'b1', .04, wins=90 if night else 0); r = rnd(seed + 2)
    for i in range(16):  # 앞쪽 지붕들
        x = i * 27 - 8 + r.integers(-3, 4); h = int(r.integers(5, 17)); c = (['b88a72', '9aa4ae', 'c8bca8', '7a8a94'] if not night else ['4a3e52', '363e5c', '423a50', '2e3652'])[i % 4]; s.fill(s.rect(x, 97 - h, x + 25, H), hexc(c)); s.fill(s.rect(x - 1, 96 - h, x + 26, 98 - h), hexc(c) * 1.15)
        if i % 3 == 0: s.fill(s.rect(x + 5, 90 - h, x + 12, 96 - h), hexc('3a9ad0' if not night else '2a4a70')); s.fill(s.rect(x + 6, 88 - h, x + 11, 90 - h), hexc('3a9ad0' if not night else '2a4a70'))  # 옥상 물탱크
        if night and r.random() < .6: s.glowfill(s.rect(x + 14, 100 - h, x + 18, 104 - h), hexc('ffe0a0'), 1.0)
    if blossom:
        for i, x in enumerate((24, 96, 160, 268, 330, 396)): bare_tree(s, x, 101, 26, seed + 10 + i)

@scene
def seoul_spring(): s = Scene('sp', 191); seoul_view(s); return s
@scene
def seoul_spring_dusk(): s = Scene('spd', 191); seoul_view(s, True); return s
@scene
def seoul_spring_night(): s = Scene('spn', 191); seoul_view(s, True); return s
@scene
def seoul_bloom(): s = Scene('sp', 191); s.t = dict(s.t, sky=[(0, '7aa4d4'), (38, 'b0c8e4'), (72, 'ecdfe6'), (90, 'fbeef0')]); seoul_view(s, blossom=True); return s
@scene
def seoul_bloom_dusk(): s = Scene('spd', 191); seoul_view(s, True, True); return s
@scene
def seoul_bloom_night(): s = Scene('spn', 191); seoul_view(s, True, True); return s

@scene
def hangang_park():
    s = Scene('sp', 195); s.sky(horizon=54, cloud_y=(12, 30)); s.skyline(56, 32, 195, .55, 'b2', .12, wins=50 if dim(s) else 0); tower(s, 306, 18, -4, 60); cloud_cap(s, 306, 18, 3, .9, 5); river(s, 56, 76)
    s.fill(s.rect(0, 46, 250, 49), s.C('b1')); [s.fill(s.rect(x, 48, x + 4, 62), s.C('b2')) for x in range(10, 250, 40)]; s.fill(s.rect(0, 76, W, H), hexc('9ab070')); s.fill(s.rect(0, 76, W, H) & (s.noise(5, 2, 2, seed=5) > .6), hexc('b0c484'), .8); s.fill(s.poly([(0, 84), (W, 80), (W, 90), (0, 95)]), hexc('c8a89a')); s.fill(s.line([(0, 89), (W, 85)]), hexc('f4ece4'))
    for x, c in ((70, 'f0a040'), (246, '5a9ad0')): s.fill(s.poly([(x - 16, 82), (x + 16, 82), (x + 11, 68), (x - 11, 68)]), hexc(c)); s.fill(s.poly([(x - 5, 82), (x + 5, 82), (x, 71)]), hexc('3a3040'))
    for x in (150, 330):  # 자전거
        for dx in (-6, 6): s.fill(np.abs(np.hypot(s.X - x - dx, s.Y - 87) - 4) < .8, hexc('2a2a34'))
        s.fill(s.line([(x - 6, 87), (x - 1, 80), (x + 5, 80), (x + 6, 87)]) | s.line([(x - 1, 80), (x + 2, 87), (x + 5, 80)]), hexc('d84a3a')); fig(s, x, 85, 1.5, coat='4a7a9a')
    for x in (30, 200, 380): s.lamp(x, 58, 40, 1.0 if dim(s) else .2)
    bare_tree(s, 108, 84, 34, 1950, blossom=False); bare_tree(s, 394, 84, 38, 1951, blossom=False); s.fill(s.rect(172, 94, 220, 97), hexc('8a6a4a')); s.fill(s.rect(176, 97, 179, H) | s.rect(213, 97, 216, H), hexc('5a4a3a')); return s

@scene
def title_main():
    """첫 화면: 새벽의 강, 흰 탑, 다리 위의 두 사람"""
    s = Scene('spn', 197); s.t = dict(s.t, sky=[(0, '131b44'), (30, '2f3f7c'), (54, '7a7cae'), (70, 'e8b8a8'), (90, 'ffe2bc')], stars=60, moon=None, amb=.8, glow=(205, 60, 'ffd8b0', .5)); s.sky(horizon=62, cloud_y=(20, 40)); s.skyline(62, 34, 197, .55, 'b2', .15, wins=30); tower(s, 205, 26, -4, 64, .7); cloud_cap(s, 205, 28, 4, .95, 7); river(s, 62, 92, .8)
    for i in range(12): yy = 66 + i * 2; s.fill(s.rect(203 - i * 1.2, yy, 208 + i * 1.2, yy + 1), hexc('fff6e4'), .7, lit=False)
    s.fill(s.rect(0, 88, W, 93), hexc('232a48')); s.fill(s.rect(0, 87, W, 88), hexc('5a689a')); s.fill(s.rect(0, 93, W, H), hexc('161b32')); [s.fill(s.rect(x, 80, x + 1, 88), hexc('3a4570')) for x in range(0, W, 7)]; s.fill(s.rect(0, 79, W, 80), hexc('5a689a')); fig(s, 180, 92, 2.6, **TAE); fig(s, 232, 92, 2.7, **HAN)
    for x in (60, 350): s.lamp(x, 60, 44, 1.0)
    return s

# 같은 장소의 저녁·밤. 이름 뒤에 _dusk / _night 를 붙이면 게임이 시각에 맞춰 고른다
VARIANTS = {'home_taeha': 'dn', 'yeonnam_alley': 'dn', 'mangwon_market': 'dn', 'hangang_park': 'dn', 'hq_office': 'dn', 'hq_plaza': 'dn', 'arena_yard': 'dn'}

def main():
    import main_kit
    os.makedirs(sys.argv[1], exist_ok=True); only = sys.argv[2:]
    def draw(name, f, swap):
        if only and name not in only: return
        main_kit.SWAP.clear(); main_kit.SWAP.update(swap); f().finish(f'{sys.argv[1]}/{name}.png'); print('ok', name)
    for name, f in S1.items():
        draw(name, f, {})
        for k in VARIANTS.get(name, ''): draw(name + {'d': '_dusk', 'n': '_night'}[k], f, {'sp': 'spd' if k == 'd' else 'spn'})

if __name__ == '__main__': main()
