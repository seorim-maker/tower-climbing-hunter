# 본 게임 25챕터 장소 그림. 사용: python3 tools/pixel/scenes_main25.py <폴더> [이름 …]
# 색으로 묶는다: 위 = 6월의 늦은 볕과 색색의 더블린 / 창구 = 호박색 등 / 맨 밑의 밑 = 얼음 푸른빛과 하얀 종이
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main24 import *
import kit
S25 = {}
def scene(f): S25[f.__name__] = f; return f
kit.TH['xi'] = {**kit.TH['vi'], **dict(sky=[(0, '8cc4e0'), (90, 'dff2f6')], glow=(205, 46, 'fff4d8', .2), moon=None, stars=0, cloud=('a8d4e8', 'e8f6fa'), haze='c8e6f0', amb=.80, ambc=(.94, 1.0, 1.06), lamp='fff0c8', win='ffe8b8', sea=('6aa8c4', 'a8dcea', 'f4ffff'),
    b1='a8d0e0', b2='7cb0c8', b3='5088a8', ground='cfe6ee', wall='b8dcea', wall2='90c0d6', floor='dcecf0', ceil='5c94b4', trim='f4fbfc', leaf='8ab8a8')}
# ---------------------------------------------------------------- 도구
def slab(s, x, y0, y1, w, seed=1, page=True, dark=1.0, lines=3):
    """얼음 기둥 속에 선 하얀 낱장"""
    r = rnd(seed); poly_(s, [(x - w / 2, y1), (x - w / 2 + 1, y0 + 4), (x - w * .1, y0), (x + w / 2 - 1, y0 + 3), (x + w / 2, y1)], tuple(hexc('86bfd8') * dark), .9); poly_(s, [(x - w / 2, y1), (x - w / 2 + 1, y0 + 4), (x - w * .1, y0), (x - w * .16, y1)], tuple(hexc('b4e0ee') * dark), .7)
    if page:
        h = min((y1 - y0) * .6, w * 1.2); cy = (y0 + y1) / 2 + r.uniform(-3, 3); a = w * .3; t = r.uniform(-1.2, 1.2); s.fill(s.poly([(x - a, cy - h / 2 + t), (x + a, cy - h / 2 - t), (x + a, cy + h / 2 - t), (x - a, cy + h / 2 + t)]), hexc('fffef8') * min(1, dark * 1.05), lit=True)
        [line_(s, [(x - a + 2, cy - h / 2 + 3 + i * 3.2), (x + a - 2 - (i % 2) * 2, cy - h / 2 + 3 + i * 3.2)], 1, '8a98ac', .8) for i in range(lines)]
    line_(s, [(x + w / 2 - 1, y0 + 3), (x + w / 2, y1)], 1, 'f4ffff', .8 * dark)
def iceroom(seed, by=72, amb=.84, n=12, pages=True, floor=True):
    """맨 밑의 밑: 얼음 속에 선 낱장이 벽이 된 둥근 방"""
    s = Scene('xi', seed); s.t = dict(s.t, amb=amb); s.fill(ONE(), s.vgrad([(0, hexc('5a94b8')), (by, hexc('a8d8e8'))])); s.fill(s.rect(0, 0, W, by) & (s.noise(11, 30, 2, seed=seed) > .58), hexc('78b0cc'), .7); X = lambda a: 205 + 232 * np.sin(a); A = np.linspace(-1.1, 1.1, n + 1)
    for i, (a, b) in enumerate(zip(A[:-1], A[1:])):
        c = np.cos((a + b) / 2); x0, x1 = X(a), X(b)
        for j, (u, v) in enumerate(((0, .5), (.5, 1))): slab(s, (x0 + x1) / 2, 2 + (1 - c) * 6 + u * (by - 6), (1 - c) * 8 + v * (by - 2), (x1 - x0) * .92, seed + i * 3 + j, pages, .74 + .3 * c, 3)
    if floor:
        m = s.Y > by + 5 * (1 - np.sqrt(np.clip(1 - ((s.X - 205) / 330) ** 2, 0, 1))); s.fill(m, s.vgrad([(by, hexc('a8d0de')), (H, hexc('e8f4f6'))])); s.fill(m & (s.noise(30, 2, 2, seed=seed + 5) > .62), hexc('ffffff'), .7); [s.fill(m & (np.abs(np.hypot((s.X - 205) / 2.8, s.Y - by + 4) - q) < .6), hexc('8cb8cc'), .7) for q in (14, 24, 36, 50)]
    return s
def breath(s, x, y, d=1, k=1.0): [s.fill(ell(s, x + d * (i * 4) * k, y - i * 1.6 * k, (2 + i) * k, (1.4 + i * .5) * k), hexc('ffffff'), .75 - i * .18, lit=False) for i in range(3)]
def ember(s, x, y, k=1.0, r=44, a=.8):
    """불씨 등"""
    bar_(s, x - 3 * k, y - 8 * k, x + 3 * k, y, '4a3a30'); bar_(s, x - 2.1 * k, y - 7 * k, x + 2.1 * k, y - 1.2 * k, 'ffc050', 1, False); s.fill(s.disc(x, y - 3.4 * k, max(1, 1.2 * k)), hexc('fff4c0'), lit=False); line_(s, [(x, y - 8 * k), (x, y - 11 * k)], 1, '4a3a30'); s.lamps.append((x, y - 4 * k, r, hexc('ffc070'), a))
def wuni(s, x, y, k, hair='6a5a50', d=1, sheet=True, open_=False, arm=None, under='a86a5a', coat='eef3f4'):
    """하얀 제복: 이름표가 없고, 가슴에 하얀 낱장을 품는다"""
    fig(s, x, y, k, hair=hair, coat=coat, legs='d4dee2', arm=arm); line_(s, [(x, y - 6 * k), (x, y - 2.4 * k)], 1, 'b0c0ca', .9)
    if open_: poly_(s, [(x - 1.0 * k, y - 6.3 * k), (x + 1.0 * k, y - 6.3 * k), (x + .5 * k, y - 3.4 * k), (x - .5 * k, y - 3.4 * k)], under); bar_(s, x + .9 * k, y - 5.2 * k, x + 2.0 * k, y - 4.5 * k, 'fff4c8')
    elif sheet: poly_(s, [(x - 1.0 * k + d * .3 * k, y - 5.6 * k), (x + 1.1 * k + d * .3 * k, y - 5.8 * k), (x + 1.0 * k + d * .3 * k, y - 3.4 * k), (x - 1.1 * k + d * .3 * k, y - 3.2 * k)], 'ffffff', 1, False); line_(s, [(x - 1.0 * k + d * .3 * k, y - 5.6 * k), (x - 1.1 * k + d * .3 * k, y - 3.2 * k), (x + 1.0 * k + d * .3 * k, y - 3.4 * k)], 1, '8ec4dc', .9)
def libfront(seed, seated=False):
    """시립 도서관 정문: 둥근 지붕, 기둥, 계단, 천"""
    s = june16(seed, 44, ((40, 10, 26), (360, 12, 28)), ()); s.fill(ell(s, 205, 22, 62, 26) & (s.Y < 22), hexc('8cbcae')); [line_(s, [(205 + a * 62, 22), (205 + a * 22, 0)], 1, '6a9a90') for a in (-.7, -.35, 0, .35, .7)]; bar_(s, 60, 20, 350, 28, 'f0e4cc'); bar_(s, 60, 27, 350, 29, 'c4b498'); bar_(s, 66, 29, 344, 72, 'd8c8aa'); r = rnd(seed)
    [(bar_(s, x - 5, 29, x + 5, 72, 'f8f0de'), bar_(s, x + 2, 29, x + 5, 72, 'd0c0a2'), bar_(s, x - 7, 28, x + 7, 31, 'fffaee'), bar_(s, x - 7, 69, x + 7, 72, 'fffaee')) for x in (80, 118, 156, 254, 292, 330)]; bar_(s, 180, 34, 230, 72, '6a4632'); bar_(s, 184, 38, 204, 72, '3a2a24'); bar_(s, 206, 38, 226, 72, '3a2a24'); s.glowfill(s.rect(186, 40, 224, 71), hexc('ffd890'), .34); s.lamps.append((205, 58, 60, hexc('ffd890'), .5))
    [[bar_(s, x, y, x + 12, y + 14, '6a8a98') for y in (36, 54)] for x in (93, 131, 267, 305)]; poly_(s, [(112, 26), (298, 26), (298, 41), (205, 44), (112, 41)], '2f7ac0'); ktext(s, '오늘은 조용히 안 해도 됨', 120, 27, .92, 'ffffff')
    [bar_(s, 60 - i * 8, 72 + i * 5, 350 + i * 8, 77 + i * 5, tuple(hexc('f4ead4') * (1 - .03 * i))) or bar_(s, 60 - i * 8, 75.6 + i * 5, 350 + i * 8, 77 + i * 5, 'b8a888') for i in range(6)]; [bar_(s, x0, 26 + h, x1, 72, c) for x0, x1, h, c in ((0, 30, 6, 'c47a58'), (30, 60, 14, 'e0d4bc'), (350, 382, 10, 'b86a4a'), (382, W, 4, 'd8c8a8'))]
    [bar_(s, x, y, x + 6, y + 9, '6a8a98') for x in (6, 18, 38, 50, 358, 370, 388, 400) for y in (44, 58)]; return s
WH = ('4a3a34', '8a6a4a', 'c8c4bc', '6a4434', '2c2830', 'a87c50', 'e0dcd4', '5a4a5a')
# ================================================================ 창구
@scene
def vow_queue():
    """대출 창구 앞의 줄: 번호표를 든 여덟 사람과 고양이. 도장이 비뚤어진 회수인"""
    s = roundroom(6201, .66); s.fill(s.rect(276, 2, 384, 74), hexc('1c1814'), .5, lit=False); [bar_(s, 330 + a * 60, 6, 332 + a * 60, 74, 'c89a48') for a in (-1, 1)]; bar_(s, 268, 3, 394, 8, 'c89a48'); collector(s, 330, 98, .98, tilt=-.2); counter(s, 330, 101, 118, 27, False); bar_(s, 296, 80, 366, 95, '2c2420'); ktext(s, '대출 반납', 302, 81, .84, 'ffd070'); wclock(s, 246, 20, 8, 4, 12); glamp(s, 380, 70, 1.0, 60, .7); s.lamps += [(330, 40, 80, hexc('ffe4b0'), .9), (120, 34, 130, hexc('ffd890'), .7)]; cat(s, 292, 71, 1.3, '3a3a42', 1, True)
    for f, x, k in ((hs, 250, 6.9), (goc, 190, 6.6), (mesha, 160, 6.3), (ver, 132, 6.7), (asl, 102, 7.0), (eze, 72, 6.9)): f(s, x, 101, k)
    yuan(s, 219, 101, 6.4, spear=False); eri(s, 30, 101, 7.0, 'open', 1); [(poly_(s, [(x - 4, y), (x + 4, y - 1), (x + 5, y + 9), (x - 3, y + 10)], 'fffdf4'), ktext(s, str(i + 1), x - 1.8, y + 1.6, .44, 'c0342c')) for i, (x, y) in enumerate(((262, 62), (230, 66), (202, 66), (171, 68), (144, 66), (115, 62), (84, 62)))]; return s
@scene
def vow_marker():
    """목요일의 방의 독서대: 저 혼자 넘어가는 책장, 붉은 책갈피의 끝을 쥔 손"""
    s = libroom(6211, amb=.66); shelf(s, 4, 118, 8, 66, 5, 6212); shelf(s, 292, 406, 8, 66, 5, 6213); s.fill(s.poly([(160, 0), (250, 0), (284, H), (126, H)]), hexc('ffe8b0'), .12, lit=False); chair(s, 164, 97, 1.7, '94623c', '3a9ab0', -1)
    poly_(s, [(208, 98), (226, 98), (221, 62), (213, 62)], '7a4a2c'); bar_(s, 194, 95, 240, 100, '8a5634'); poly_(s, [(166, 64), (268, 64), (260, 44), (174, 44)], '8a5634'); [poly_(s, [(217, 61), (217 + d * 5, 33), (217 + d * 46, 36), (217 + d * 48, 61)], 'fffdf2') for d in (-1, 1)]; line_(s, [(217, 61), (217, 34)], 1, 'c0a888')
    [line_(s, [(217 + d * 9, 38 + i * 4), (217 + d * 40, 39.6 + i * 4)], 1, '6a5a5c', .75) for i in range(5) for d in (-1, 1)]; poly_(s, [(217, 60), (222, 22), (236, 12), (240, 20), (226, 58)], 'ffffff'); line_(s, [(224, 26), (234, 18)], 1, 'c8c0b0')
    ribbon(s, [(219, 34), (226, 50), (222, 66), (238, 80), (264, 82), (288, 74), (301, 62)], 3); s.glowfill(s.disc(301, 62, 2.2), hexc('ff8a78'), .7); s.lamps += [(217, 40, 100, hexc('fff0c0'), 1.1), (300, 62, 34, hexc('ff7a6a'), .8)]; tae(s, 314, 101, 7.8, arm='out'); glamp(s, 60, 78, 1.1, 60, .7); table(s, 20, 100, 78, 22, 'a86c40'); tcup(s, 84, 77, 1.1, 'ffffff'); motes(s, 26, (170, 8, 280, 60), 'fff0c0', 6214, .7); return s
@scene
def vow_smear():
    """걷는 집의 부엌, 저녁 없는 저녁: 등불에 비춘 대출증, 개수대의 접시 세 장"""
    s = kroom(6221); s.t = dict(s.t, amb=.84); bar_(s, 150, 10, 262, 52, 'a87c4c'); s.fill(s.rect(154, 14, 258, 48), s.vgrad([(14, hexc('9cd4ec')), (36, hexc('f4ecc8'))]), lit=False); s.fill(s.rect(154, 36, 258, 48), hexc('c08a68')); [bar_(s, 158 + i * 13, 26 + (i * 5) % 7, 169 + i * 13, 48, ('c47a58', 'e0d4bc', 'b86a4a', 'd8c8a8')[i % 4]) for i in range(8)]; s.fill(ell(s, 208, 27, 13, 8) & (s.Y < 28), hexc('8cbcae')); [bar_(s, x, 10, x + 2.4, 52, 'a87c4c') for x in (185, 224)]
    bar_(s, 0, 66, 262, 70, 'f4ead8'); bar_(s, 0, 70, 262, H, 'b8875a'); [bar_(s, 6 + i * 44, 75, 44 + i * 44, 99, 'cc9c6c') for i in range(6)]; [s.fill(s.disc(39 + i * 44, 86, 1.4), hexc('7a5434')) for i in range(6)]; bar_(s, 160, 63, 236, 68, 'e8f0f2'); bar_(s, 166, 65, 230, 68, '8aa4ac'); line_(s, [(198, 63), (198, 52), (206, 50), (208, 56)], 2, 'b8c4c8')
    [s.fill(ell(s, 180 + i * 16, 62 - i * 1.4, 9, 4), hexc(c)) for i, c in enumerate(('ffffff', 'dfeaf0', 'ffffff'))]; [s.fill(s.disc(172 + i * 9, 60 - (i * 5) % 6, 2 + i % 2), hexc('ffffff'), .8, lit=False) for i in range(7)]
    bar_(s, 300, 74, 404, 78, 'c08a54'); [bar_(s, x, 78, x + 4, H, '8a5e38') for x in (306, 394)]; poly_(s, [(346, 73), (352, 73), (351, 62), (347, 62)], 'f8f0e8'); pcard(s, 334, 68, 1.3, -.1, False, 'fffdf6', '2a2430'); ember(s, 376, 74, 1.7, 70, .42); han(s, 276, 101, 7.9, arm='out'); poly_(s, [(296, 40), (326, 37), (328, 56), (298, 59)], 'f0e2bc'); poly_(s, [(296, 40), (326, 37), (326.6, 42), (296.6, 45)], '3a8a9a')
    [line_(s, [(300, y), (322, y - 2)], 1, '8a7a6a', .8) for y in (49,)]; s.fill(ell(s, 312, 53, 9, 2.4), hexc('a89a90'), .85); shelf(s, 12, 134, 12, 56, 2, 6222, 'a87c4c', 1.0, .5, ('f4ead8', '8ab4c0', 'd8a060', 'e8e0d0', 'b86a4a')); return s
# ================================================================ 심사까지 사흘
@scene
def vow_dublin():
    """도서관 앞에 다리를 접고 앉은 하얀 집. 계단까지 이어진 빨래, 책을 펴 들고 멎은 사람들"""
    s = june16(6231, 46, ((60, 10, 26), (200, 13, 30), (360, 9, 22)), ((176, 14, 1.0),)); r = rnd(6232)
    for i, x in enumerate(range(0, W, 34)): h = 24 + (i * 7 % 5) * 3; c = ('b86a4a', 'd8c8a8', 'c47a58', 'e0d4bc', 'a85c44', 'd09a78')[i % 6]; bar_(s, x, 66 - h, x + 34, 68, c); [bar_(s, x + 4 + a * 10, 70 - h + b * 11, x + 9 + a * 10, 77 - h + b * 11, 'f4f8f4') for a in range(3) for b in range(2)]; bar_(s, x + 12, 54, x + 20, 68, DOORS[i % 8])
    s.fill(ell(s, 318, 18, 46, 20) & (s.Y < 18), hexc('8cbcae')); bar_(s, 246, 16, 390, 23, 'f4e8d2'); bar_(s, 250, 23, 386, 66, 'dccdb0'); [(bar_(s, x - 4, 23, x + 4, 66, 'fbf4e4'), bar_(s, x + 1.6, 23, x + 4, 66, 'd0c0a2')) for x in (262, 284, 306, 330, 352, 374)]; bar_(s, 311, 34, 325, 66, '4a3228'); s.glowfill(s.rect(312, 36, 324, 66), hexc('ffd890'), .5); poly_(s, [(258, 21), (378, 21), (378, 34), (258, 34)], '2f7ac0'); ktext(s, '조용히 안 해도 됨', 266, 22, .82, 'ffffff')
    [bar_(s, 246 - i * 5, 66 + i * 3.4, 390 + i * 5, 70 + i * 3.4, ('f4ead4', 'e4d8be')[i % 2]) for i in range(4)]; s.fill(s.Y > 78, s.vgrad([(78, hexc('d8ccb4')), (H, hexc('bcac90'))])); s.fill((s.Y > 78) & (s.noise(7, 2, 2, seed=6233) > .6), hexc('ac9c7e'), .6)
    s.fill(ell(s, 96, 92, 74, 5), hexc('8a7a60'), .6); [(poly_(s, [(x - 9, 80), (x + 9, 80), (x + 15 * d, 92), (x + 5 * d, 92)], '8a7a5c'), s.fill(ell(s, x + 8 * d, 92, 12, 3.4), hexc('6a5c44'))) for x, d in ((52, -1), (142, 1))]; cottage(s, 96, 84, 1.12)
    washline(s, 150, 48, 262, 58, ((13, 17, 'ffffff'), (9, 12, 'e8483c'), (10, 14, '2c3f66'), (12, 15, 'f0c850'), (13, 18, 'ffffff'), (9, 13, '3a9ab0'), (10, 12, 'f0b0a0')), 1.0, 1); cols = ('f4ead0', 'c8d8e8', 'e8c8c0', 'f0e0a8')
    for i, x in enumerate((206, 232, 300, 344, 392)): y = 92 + (i % 2) * 5; fig(s, x, y, 5.2, hair='6a4a34', coat=cols[i % 4], legs='8a7a6a'); bar_(s, x - 6.6, y - 46.6, x + 6.6, y - 45.2, 'f0dc9a'); bar_(s, x - 4, y - 50, x + 4, y - 46, 'f0dc9a'); bar_(s, x - 4, y - 47.4, x + 4, y - 46.4, 'c8302a'); poly_(s, [(x - 6, y - 26), (x, y - 25), (x + 6, y - 26), (x + 6, y - 32), (x, y - 31), (x - 6, y - 32)], '2f6ac0')
    hs(s, 264, 100, 6.4); ember(s, 276, 78, 1.0, 44, .6); mesha(s, 180, 101, 6.2); sidesun(s, .45); return s
# ================================================================ 맨 밑의 밑
@scene
def vow_stairs():
    """얼음 속의 낱장 사이로 내려가는 나선 계단. 하얀 입김, 저 아래의 문지기"""
    s = Scene('xi', 6241); s.t = dict(s.t, amb=.72); s.fill(ONE(), s.vgrad([(0, hexc('6aa0c0')), (H, hexc('2c5c80'))])); r = rnd(6242)
    for j, (y0, y1, k) in enumerate(((-4, 34, 1.0), (30, 68, .9), (64, 102, .78))): [slab(s, 14 + i * 27.4 + (j % 2) * 13, y0 + r.uniform(-3, 3), y1 + r.uniform(-3, 3), 25, 6243 + j * 20 + i, True, k, 3 - j) for i in range(15)]
    s.fill(s.poly([(262, H), (W, H), (W, 16), (330, 40)]), hexc('1c4464'), .62); 
    for i in range(15): x = -14 + i * 21; y = 56 + i * 3.2; bar_(s, x, y, x + 34, y + 4, 'f4fbfc'); bar_(s, x, y + 4, x + 34, y + 9, '8ab8d0'); bar_(s, x + 21, y + 4, x + 23, y + 9, '5a8aa8')
    line_(s, [(-4, 38), (292, 83)], 2, 'd8b060'); [line_(s, [(8 + i * 42, 40 + i * 6.4), (8 + i * 42, 59 + i * 6.4)], 1, 'c89a48') for i in range(7)]
    s.fill(ell(s, 366, 97, 42, 6), hexc('dff2f6')); bar_(s, 330, 40, 402, 96, '3a6484'); bar_(s, 336, 45, 396, 96, 'c8dce6'); [(s.fill(s.disc(x, 72, 3), hexc('24384a')), bar_(s, x - 1.2, 73, x + 1.2, 80, '24384a')) for x in (343, 389)]; poly_(s, [(350, 96), (382, 96), (386, 70), (376, 56), (356, 56), (346, 70)], '6a9ab8'); bar_(s, 358, 44, 374, 59, 'd8b060'); s.fill(s.disc(366, 50, 2.2), hexc('3a2c20')); bar_(s, 365, 51, 367, 56, '3a2c20'); s.lamps += [(366, 60, 60, hexc('dff4ff'), .9)]
    tae(s, 132, 80, 6.7); ember(s, 149, 60, 1.2, 66, .7); han(s, 78, 72, 6.8); breath(s, 142, 26, 1, 1.0); breath(s, 88, 17, 1, .9); s.lamps += [(140, 46, 110, hexc('ffe0a8'), .35)]; collector(s, 236, 95, .62, tilt=-.14); motes(s, 40, (20, 4, 390, 96), 'ffffff', 6244, .7); return s
@scene
def vow_exam():
    """보증인 심사: 칸막이를 사이에 둔 두 의자, 종을 든 회수인"""
    s = iceroom(6251, 70, .86); collector(s, 205, 80, .74, tilt=-.12); s.fill(s.disc(234, 52, 3) & (s.Y < 54), hexc('e8b848')); line_(s, [(234, 48), (234, 45)], 1, '8a6030'); chair(s, 130, 100, 1.55, 'c08a54', None, 1); chair(s, 280, 100, 1.55, 'c08a54', None, -1); tae(s, 134, 98, 7.3); han(s, 276, 98, 7.5)
    table(s, 116, 294, 74, 26, 'c89a64'); bar_(s, 202, 42, 208, 75, 'b08458'); bar_(s, 203.4, 42, 206, 75, 'e0b888'); [(poly_(s, [(x - 13, 73.6), (x + 13, 73.6), (x + 10, 69.6), (x - 10, 69.6)], 'ffffff'), [line_(s, [(x - 7, 70.8 + i * 1.3), (x + 6, 70.8 + i * 1.3)], 1, '8a98ac', .9) for i in range(2)]) for x in (162, 246)]; pencil(s, 178, 71, -1.0, 11); pencil(s, 230, 71, -2.1, 11)
    bar_(s, 26, 6, 108, 22, 'fffaf0'); bar_(s, 314, 6, 384, 22, 'fffaf0'); ktext(s, '보증인 심사', 31, 8, .92, '2c4a6a'); ktext(s, '커닝 금지', 319, 8, .92, 'c0342c'); s.lamps += [(205, 40, 130, hexc('fff4d8'), .5)]; return s
@scene
def vow_interview():
    """작은 면접실: 저 혼자 당겨진 의자, 식어도 김이 나는 찻잔, 허공에 묶인 앞치마 끈"""
    s = libroom(6261, 70, 'e4dcc8', 'c8b898', 'xl', .84); shelf(s, 6, 84, 12, 68, 4, 6263, 'a87c4c', 1.1); bar_(s, 300, 8, 386, 48, 'a87c4c'); s.fill(s.rect(304, 12, 382, 44), hexc('f8f2e2')); [bar_(s, 310 + (i % 3) * 24, 16 + (i // 3) * 14, 328 + (i % 3) * 24, 26 + (i // 3) * 14, ('ffe27a', 'c8e4ec', 'f4c8c0', 'dcecc0', 'fff0a8', 'e0d0ec')[i]) for i in range(6)]; ktext(s, '면접', 186, 10, 1.0, '4a6a8a'); chair(s, 262, 99, 1.9, 'c08a54', 'e8a080', -1)
    apron(s, 262, 95, 7.1, wear=True, d=-1, a=1.0); s.fill(s.rect(238, 20, 290, 74), hexc('ece2cc'), .62); [line_(s, p, 2, 'ffffff', .95, False) for p in ([(255, 58), (262, 62), (255, 66), (255, 58)], [(269, 58), (262, 62), (269, 66), (269, 58)], [(262, 62), (258, 73)], [(262, 62), (267, 74)])]
    tae(s, 136, 98, 7.6); table(s, 104, 296, 75, 26, 'b8824e'); [(tcup(s, x, 74, 1.4, 'ffffff'), [s.fill(ell(s, x + 1.5 * (i % 2), 62 - i * 5, 2.4 + i * .5, 2), hexc('ffffff'), .8 - i * .18, lit=False) for i in range(4)]) for x in (172, 232)]; poly_(s, [(190, 74), (216, 74), (214, 69), (192, 69)], 'ffffff'); [line_(s, [(195, 70.4 + i * 1.5), (211, 70.4 + i * 1.5)], 1, '8a98ac', .8) for i in range(2)]; line_(s, [(214, 71), (225, 60)], 2, 'd8342c'); glamp(s, 118, 75, 1.0, 60, .7); s.lamps.append((200, 40, 130, hexc('fff0d0'), .5)); return s
@scene
def vow_workshop():
    """책 고치는 작업실: 책 누르는 나사, 풀 냄비, 유난히 높게 짠 책장 한 칸, 작업대의 붉은 끈"""
    s = libroom(6271, 70, 'a87c58', '7a5236', 'xl', .74); bar_(s, 296, 2, 402, 70, '6a4630'); [bar_(s, 300, y0, 398, y1, '3a261c') for y0, y1 in ((5, 34), (37, 51), (54, 68))]; [bar_(s, 302 + i * 6.8, y1 - h, 307 + i * 6.8, y1, BK[(i * 5 + int(y1)) % 9]) for y1, n in ((51, 14), (68, 14)) for i, h in enumerate([9 + (j * 3) % 4 for j in range(n)])]; bar_(s, 304, 8, 312, 34, 'e8c890', .0)
    line_(s, [(348, 5), (348, 34)], 1, 'fff0c8', .5); [line_(s, [(345, y), (351, y)], 1, 'fff0c8', .8) for y in (6, 13, 20, 27, 33)]; ktext(s, '182', 356, 12, 1.0, 'fff0c8'); [(line_(s, [(14 + i * 15, 6), (14 + i * 15, 12)], 1, 'c89a48'), bar_(s, 12 + i * 15, 12, 16 + i * 15, 26 - (i % 3) * 3, ('8a8a92', 'c08a54', 'b8b8c0')[i % 3])) for i in range(6)]
    bar_(s, 18, 40, 94, 45, '5a3a28'); bar_(s, 24, 45, 30, 78, '5a3a28'); bar_(s, 82, 45, 88, 78, '5a3a28'); bar_(s, 53, 30, 59, 58, 'b8b8c0'); [line_(s, [(53, y), (59, y + 2)], 1, '7a7a86') for y in range(32, 57, 3)]; bar_(s, 40, 27, 72, 31, '7a4a30'); bar_(s, 30, 57, 82, 61, '7a4a30'); [bar_(s, 34 + i, 62 + i * 4, 80 - i, 65.6 + i * 4, c) for i, c in enumerate(('8a3a34', '2f5a7a', 'c89a4a', '4a6a44'))]
    han(s, 254, 100, 7.7, arm='out'); table(s, 8, 292, 78, 24, 'a86c40', 3); s.fill(ell(s, 122, 74, 11, 4), hexc('4a4a52')); bar_(s, 111, 68, 133, 75, '6a6a74'); s.fill(ell(s, 122, 68, 11, 2.6), hexc('f4ecd8')); line_(s, [(126, 68), (134, 56)], 2, 'c89a5c'); poly_(s, [(142, 77), (166, 77), (163, 70), (145, 70)], 'c89a6c'); [line_(s, [(147 + i * 3.4, 71), (148 + i * 3.4, 63)], 1, 'e8eef2') for i in range(5)]
    ribbon(s, [(200, 0), (196, 20), (204, 40), (190, 58), (184, 72), (204, 76), (222, 70), (212, 64), (198, 70), (210, 77), (232, 72), (238, 60)], 3); s.glowfill(s.disc(238, 60, 2.2), hexc('ff8a78'), .8); s.lamps += [(236, 58, 40, hexc('ff8070'), .9), (150, 40, 130, hexc('ffe0a8'), .6)]; glamp(s, 176, 77, 1.1, 80, .9); bar_(s, 262, 74, 284, 77, 'f8f0dc'); return s
def corebg(seed, cx=205, cy=44, amb=.80):
    """섬의 심장: 낱장이 겹겹이 감싼 얼음 속의 불빛"""
    s = Scene('xi', seed); s.t = dict(s.t, amb=amb); s.fill(ONE(), s.vgrad([(0, hexc('3a7094')), (H, hexc('6aa4c0'))])); r = rnd(seed); d = np.hypot((s.X - cx) / 1.7, s.Y - cy); s.fill(d < 92, hexc('5a98b8')); s.fill(d < 62, hexc('84c0d8')); s.fill(d < 40, hexc('b4e2ee')); s.fill(d < 22, hexc('e4f8fa'))
    for q, n, sz in ((84, 26, 9), (64, 22, 8.4), (47, 17, 7.4), (32, 12, 6)):
        for i in range(n):
            a = 2 * np.pi * (i + (q % 3) / 3) / n + r.uniform(-.05, .05); x, y = cx + 1.7 * q * np.cos(a), cy + q * np.sin(a); t = a + np.pi / 2 + r.uniform(-.25, .25); u, v = np.cos(t), np.sin(t); w, h = sz * .62, sz * .8; f = 1.08 - q / 200
            poly_(s, [(x + (p * w) * u * 1.3 - (o * h) * v * 1.3, y + (p * w) * v + (o * h) * u) for p, o in ((-1, -1), (1, -1), (1, 1), (-1, 1))], tuple(np.clip(hexc('f8fcfa') * f, 0, 1)), .92); [line_(s, [(x - w * .8 * u - o * v, y - w * .8 * v + o * u), (x + w * .7 * u - o * v, y + w * .7 * v + o * u)], 1, '7a94b0', .8) for o in (-2, 1)]
    [line_(s, [(cx + 14 * np.cos(a), cy + 8 * np.sin(a)), (cx + 190 * np.cos(a + .04), cy + 110 * np.sin(a + .04))], 1, 'f4ffff', .4, False) for a in r.uniform(0, 6.28, 22)]; [s.fill(s.poly([(cx + a, cy - 20), (cx + a + 9, cy - 9), (cx + a + 5, cy + 14), (cx + a - 7, cy + 17), (cx + a - 9, cy - 6)]), hexc(c), .55) for a, c in ((-13, '9ad4e6'), (12, 'c8ecf4'), (0, 'dff6fa'))]; poly_(s, [(cx - 1, cy - 12), (cx + 8, cy - 5), (cx + 7, cy + 5), (cx + 1, cy + 12), (cx - 8, cy + 5), (cx - 7, cy - 6)], 'e88a2c', 1, False); poly_(s, [(cx - 1, cy - 12), (cx + 8, cy - 5), (cx + 1, cy - 1), (cx - 7, cy - 6)], 'ffd070', 1, False); poly_(s, [(cx + 1, cy - 1), (cx + 8, cy - 5), (cx + 7, cy + 5), (cx + 1, cy + 12)], 'ffb040', 1, False); poly_(s, [(cx - 7, cy - 6), (cx + 1, cy - 1), (cx - 1, cy + 5), (cx - 6, cy + 3)], 'fff4c8', 1, False); s.lamps += [(cx, cy, 150, hexc('ffe8c0'), .42), (cx, cy, 34, hexc('ffd890'), .45)]; return s
@scene
def vow_core():
    """서른 번째 생일의 심장: 얼음에 기댄 신청서와 나란히 선 두 사람"""
    s = corebg(6281); m = s.Y > 86 + 3 * np.sin(s.X / 40); s.fill(m, hexc('cfe6ee')); s.fill(m & (s.noise(20, 2, 2, seed=6282) > .6), hexc('ffffff'), .8); tae(s, 138, 101, 7.6); han(s, 272, 101, 7.9); poly_(s, [(188, 98), (222, 97), (219, 76), (190, 77)], 'fffaf0'); bar_(s, 188, 76, 222, 78, 'c0342c', .0); [bar_(s, 193, 81 + i * 6, 216 - (i % 2) * 5, 82.4 + i * 6, ('c0342c', '3a4a6a', '3a4a6a')[i]) for i in range(3)]; breath(s, 148, 42, 1, 1.0); breath(s, 262, 40, -1, 1.0); collector(s, 372, 101, .72, tilt=-.12); return s
@scene
def vow_oath():
    """기한 지난 협약서: 얼음 앞 바닥에 마주 앉아 한 장짜리 종이를 고쳐 쓴다"""
    s = corebg(6291, 205, 30, .74); m = s.Y > 70 + 3 * np.sin(s.X / 44); s.fill(m, s.vgrad([(70, hexc('b8d8e4')), (H, hexc('eef8fa'))])); s.fill(m & (s.noise(24, 2, 2, seed=6292) > .6), hexc('ffffff'), .8)
    [poly_(s, [(x - 17, 100 - i * .8), (x + 17, 100 - i * .8), (x + 15, 95 - i * .8), (x - 15, 95 - i * .8)], ('fff8e4', 'f0e4c8')[i % 2]) for x in (118, 294) for i in range(4)]
    for f, x, d, k in ((tae, 118, 1, 7.8), (han, 294, -1, 8.0)):
        f(s, x, 111, k); s.fill(s.rect(x - 26, 93, x + 26, H), hexc('dcecf2')); s.fill(ell(s, x + d * 5, 95, 17, 5.4), hexc('2c3444' if f is tae else '1a1a22')); s.fill(ell(s, x + d * 20, 97, 6, 3), hexc('4a3a30' if f is tae else '14141a'))
    vest(s, 118, 66, 1.5) if False else None; poly_(s, [(160, 98), (252, 98), (238, 80), (174, 80)], 'fffdf4', 1); ktext(s, '협약서', 190, 81, .6, '3a4a6a'); [line_(s, [(176 - i * 3, 89 + i * 3), (232 + i * 3 - (i % 2) * 14, 89 + i * 3)], 1, '6a7a94' if i != 1 else 'c0342c', .9) for i in range(3)]; pencil(s, 156, 92, -.5, 13); pencil(s, 256, 91, -2.6, 13); s.lamps += [(206, 88, 50, hexc('fff4d8'), .25)]
    s.fill(ell(s, 354, 97, 24, 3), hexc('8ab4c8'), .5); collector(s, 362, 100, .62, tilt=0); ember(s, 60, 99, 1.6, 60, .5); return s
# ================================================================ 하얀 제복
@scene
def vow_uniforms():
    """큰 열람실: 둥근 지붕 밑의 방사형 책상, 낱장을 품고 두 줄로 들어온 하얀 제복들"""
    s = Scene('xl', 6301); s.t = dict(s.t, amb=.98, ambc=(1.0, 1.0, .97)); s.fill(ONE(), hexc('c8b088')); s.fill(s.Y < 34, hexc('dcc8a0')); [poly_(s, [(205 + a * 60, -2), (205 + (a + .5) * 60, -2), (205 + (a + .5) * 180, 34), (205 + a * 180, 34)], '9cc4bc' if i % 2 else 'b8dcd4') for i, a in enumerate(np.arange(-1.5, 1.5, .5))]; s.fill(ell(s, 205, 0, 34, 7), hexc('fff8e0'), lit=False); s.fill(s.poly([(178, 0), (232, 0), (300, H), (110, H)]), hexc('fff4cc'), .2, lit=False)
    [shelf(s, 2 + i * 34, 34 + i * 34, 34, 66, 3, 6302 + i, '9a6c44', 1.05) for i in range(12)]; bar_(s, 0, 31, W, 35, 'e8c890'); s.fill(s.Y > 66, s.vgrad([(66, hexc('8a6242')), (H, hexc('b88a5c'))])); [s.fill(s.line([(205 + k * 24, 66), (205 + k * 66, H)], 1) & (s.Y > 66), hexc('6a4a30'), .6) for k in range(-10, 11)]
    bar_(s, 186, 36, 224, 67, '5a3a28'); s.glowfill(s.rect(189, 39, 221, 67), hexc('e8f4f8'), .8); r = rnd(6303)
    for j, (y, k, sp, x0, n) in enumerate(((78, 4.3, 32, 93, 8), (88, 5.2, 37, 76, 8), (99, 6.2, 41, 62, 8))): [wuni(s, x0 + i * sp, y, k, WH[(i * 3 + j) % 8], 1, coat=('b4c4ce', 'd6e0e4', 'f2f6f7')[j]) for i in range(n) if not (j == 2 and i == 7)]
    wuni(s, 206, 101, 7.3, '8a7a70', 1, coat='fbfdfd'); asl(s, 20, 101, 7.2); hs(s, 366, 101, 6.9); ver(s, 394, 101, 6.6); s.lamps += [(205, 10, 150, hexc('fff4d0'), .3)]; return s
@scene
def vow_steps():
    """도서관 계단의 아침: 깃을 푼 스물네 사람, 불씨 등, 과자 접시"""
    s = libfront(6311); r = rnd(6312); und = ('a86a5a', '3a7a5a', '3a5a9a', 'c89a4a', '8a5a8a', '4a8a9a')
    for j, (y, k, xs) in enumerate(((82, 4.6, (104, 126, 150, 262, 286, 312)), (92, 5.3, (66, 92, 120, 148, 268, 296, 326, 352)))):
        for i, x in enumerate(xs): wuni(s, x, y, k, WH[(i * 5 + j * 3) % 8], 1, False, True, None, und[(i + j) % 6]); bar_(s, x - 3 * k * .5, y - 1.8 * k, x + 3 * k * .5, y + 1, 'e8dcc4', 1); s.fill(ell(s, x, y - 1.4 * k, 2.1 * k, .9 * k), hexc('dfe8ec'))
    [ember(s, x, y, .9, 34, .5) for x, y in ((82, 98), (134, 98), (176, 97), (240, 97), (282, 98), (338, 98))]; s.fill(ell(s, 205, 96, 24, 4), hexc('ffffff')); [s.fill(s.disc(188 + i * 5, 94 - (i % 2) * 2.4, 2.6), hexc('b8783c')) for i in range(8)]; mesha(s, 228, 98, 5.3); hs(s, 184, 98, 5.6); tae(s, 34, 101, 7.4); han(s, 384, 101, 7.7); sidesun(s, .45); return s
@scene
def vow_bridge():
    """하얀 다리 위의 10분: 한가운데에 선 하얀 머리, 아이 앞에 무릎을 굽힌 사람, 남쪽 끝의 긴 줄"""
    s = june16(6321, 44, ((60, 9, 24), (240, 10, 30), (360, 13, 22)), ((90, 16, 1.0), (300, 20, 1.0))); r = rnd(6322)
    for i, x in enumerate(range(0, W, 26)): h = 22 + (i * 7 % 5) * 3; c = ('b86a4a', 'd8c8a8', 'c47a58', 'e0d4bc', 'a85c44', 'd09a78')[i % 6]; bar_(s, x, 58 - h, x + 26, 62, c); [bar_(s, x + 4 + a * 8, 62 - h + b * 9, x + 8 + a * 8, 68 - h + b * 9, 'f4f8f4') for a in range(3) for b in range(2)]; bar_(s, x + 9, 50, x + 15, 60, DOORS[i % 8])
    bar_(s, 0, 60, W, 64, 'b0a088'); s.fill(s.Y > 64, s.vgrad([(64, hexc('5c9a94')), (H, hexc('2c6a74'))])); [bar_(s, a, b, a + 12, b + 1, 'd8f4ea', .7, False) for a, b in zip(r.uniform(0, W, 40), r.uniform(66, 100, 40))]
    arc = lambda q, h: q - h * (1 - ((s.X - 205) / 235) ** 2); br = (s.Y > arc(106, 16)) & (s.Y < arc(118, 16)); s.fill(br, hexc('e8dcc4')); s.fill((np.abs(s.Y - arc(104, 16)) < 3.4), hexc('c8b490')); yy = lambda x: 102 - 16 * (1 - ((x - 205) / 235) ** 2)
    [line_(s, [(x, yy(x)), (x, yy(x) - 24)], 1, 'ffffff', .95) for x in range(-4, W + 8, 7) if not 0]; [line_(s, [(x, yy(x) - 24) for x in range(-6, W + 12, 12)], 2, 'ffffff')]; [([line_(s, [(x, yy(x) - 24), (x, yy(x) - 62)], 2, 'ffffff')], [line_(s, [(x - 14, yy(x) - 24), (x - 7, yy(x) - 50), (x, yy(x) - 62), (x + 7, yy(x) - 50), (x + 14, yy(x) - 24)], 1, 'ffffff')], ember(s, x, yy(x) - 60, 1.0, 30, .5)) for x in (96, 314)]
    s.fill((np.abs(s.X - 205) < 74) & (np.abs(s.Y - yy(s.X) + 1) < 2), hexc('fff4c0'), .9, lit=False); han(s, 205, yy(205) + 4, 7.7)
    wuni(s, 158, yy(158) + 11, 6.6, '8a7a70', 1, False, True, 'out', '4a8a9a'); fig(s, 178, yy(178) + 3, 4.3, hair='a8703c', coat='e8c850', legs='4a5a80'); poly_(s, [(167, yy(170) - 16), (175, yy(170) - 14), (175, yy(170) - 21), (167, yy(170) - 23)], '2f6ac0'); cols = ('f4ead0', 'c8d8e8', 'e8c8c0')
    for i, x in enumerate((236, 262)): fig(s, x, yy(x) + 3, 5.4, hair='6a4a34', coat=cols[i], legs='8a7a6a'); q = yy(x) + 3; bar_(s, x - 7, q - 48.6, x + 7, q - 47, 'f0dc9a'); bar_(s, x - 4.4, q - 52, x + 4.4, q - 48, 'f0dc9a')
    wuni(s, 249, yy(249) + 4, 6.0, 'c8c4bc', -1, False, True); [wuni(s, x, yy(x) + 5, 5.6, WH[i % 8], -1) for i, x in enumerate((336, 352, 368, 384, 400))]; tae(s, 112, yy(112) + 5, 7.2); eze(s, 66, yy(66) + 5, 6.8); asl(s, 32, yy(32) + 5, 6.9); sidesun(s, .5); return s
@scene
def vow_invite():
    """걷는 집의 현관: 문틀 옆에 붙은 협약서, 하얀 봉투 두 통, 창밖 동쪽 끝의 하얀 불"""
    s = kroom(6331); s.t = dict(s.t, amb=.80); bar_(s, 8, 6, 98, 56, 'a87c4c'); s.fill(s.rect(12, 10, 94, 52), s.vgrad([(10, hexc('7ab4d4')), (44, hexc('f4e4c0'))]), lit=False); s.fill(s.rect(12, 40, 94, 52), hexc('8cae78')); s.fill(s.rect(12, 38, 94, 42) & (s.Y > 41 - 3 * np.sin(s.X / 11)), hexc('9cb8b0')); [bar_(s, x, 6, x + 2.4, 56, 'a87c4c') for x in (52,)]; bar_(s, 78, 28, 80, 39, 'f4fafa', 1, False); s.fill(s.disc(79, 27, 1.8), hexc('ffffff'), lit=False); s.lamps.append((79, 27, 30, hexc('f4fcff'), 1.0))
    bar_(s, 150, 2, 156, 88, 'f8f0dc'); bar_(s, 222, 2, 228, 88, 'f8f0dc'); bar_(s, 146, 0, 232, 5, 'f8f0dc'); bar_(s, 156, 5, 222, 88, '3a8a7a'); [bar_(s, 162 + a * 30, 12 + b * 38, 186 + a * 30, 42 + b * 38, '2f7466') for a in (0, 1) for b in (0, 1)]; s.fill(s.disc(214, 52, 2), hexc('e8c060')); bar_(s, 176, 50, 204, 54, 'd8b060'); [line_(s, [(222.6, 74 - i * 5), (227, 74 - i * 5)], 1, 'b0483c' if i % 2 else '4a6a9a') for i in range(9)]
    poly_(s, [(238, 16), (268, 14), (270, 52), (240, 54)], 'fffdf4'); ktext(s, '협약서', 242, 18, .56, '3a4a6a'); [line_(s, [(244, 30 + i * 4), (264 - (i % 3) * 3, 29 + i * 4)], 1, '6a7a94', .9) for i in range(5)]; s.fill(s.disc(262, 47, 3), hexc('c0342c'), .8); s.fill(s.disc(256, 48, 3), hexc('c0342c'), .8); [bar_(s, x, 14, x + 1.2, 18, '9aa4ac') for x in (242, 265)]
    table(s, 288, 404, 74, 28, 'b8824e'); [(poly_(s, [(x, 72 + i), (x + 46, 68 + i), (x + 42, 50 + i), (x - 3, 54 + i)], 'ffffff'), line_(s, [(x - 3, 54 + i), (x + 21, 64 + i), (x + 42, 50 + i)], 1, 'b0bcc4'), s.fill(s.disc(x + 21, 63 + i, 3.4), hexc('e4ecf0')), line_(s, [(x + 10, 68 + i), (x + 34, 66 + i)], 1, '3a3a4a', .8)) for x, i in ((298, 0), (348, 2))]
    [s.fill(ell(s, 320 + i * 3 - (i % 2) * 5, 44 - i * 6, 3 + i, 2.4), hexc('fff4e0'), .6 - i * .1, lit=False) for i in range(5)]; tae(s, 122, 101, 7.5); han(s, 280, 101, 7.8); ver(s, 32, 101, 6.7); mesha(s, 64, 101, 6.2); return s
# ================================================================ 일상 지도의 자리
def street25(seed, wall='d8c8a8', y=74): s = june16(seed, 44, ((60, 10, 24), (340, 12, 26)), ()); bar_(s, 0, y, W, H, 'cabca0'); s.fill((s.Y > y) & (s.noise(7, 2, 2, seed=seed) > .6), hexc('ac9c7e'), .6); return s
@scene
def vow_post():
    """중앙 우체국: 기둥 여섯, 초록 우체통, 쏟아지다 멎은 우편 자루"""
    s = street25(6341); bar_(s, 0, 4, W, 14, 'ece2ce'); poly_(s, [(96, 14), (314, 14), (205, -14)], 'f4ead8'); bar_(s, 0, 14, W, 74, 'cbbd9f'); [[bar_(s, x, y0, x + 14, y0 + 20, '6a8490') for y0 in (20, 48)] for x in (10, 38, 66, 330, 358, 386)]; bar_(s, 96, 14, 314, 74, 'a89878'); [bar_(s, x, 26, x + 22, 74, '4a3a30') for x in (150, 194, 238)]; [(bar_(s, x - 7, 14, x + 7, 74, 'fbf4e4'), bar_(s, x + 3, 14, x + 7, 74, 'd0c2a4'), [line_(s, [(x + a, 17), (x + a, 72)], 1, 'e4d8be') for a in (-4, 0)], bar_(s, x - 9, 12, x + 9, 17, 'ffffff')) for x in (102, 142, 184, 226, 268, 308)]
    ktext(s, '중앙 우체국', 164, 3, .64, '4a4234'); poly_(s, [(60, 88), (180, 88), (188, 100), (52, 100)], '8a5e38'); bar_(s, 60, 82, 180, 89, 'b8824e'); s.fill(ell(s, 76, 62, 17, 13), hexc('c8b088')); poly_(s, [(80, 50), (96, 56), (92, 74), (80, 74)], 'd8c49c'); ktext(s, '우편', 66, 56, .6, '5a4a34'); r = rnd(6342)
    [poly_(s, [(x, y), (x + 9, y - 2), (x + 10, y + 4), (x + 1, y + 6)], ('ffffff', 'fff0d0', 'e0ecf4')[i % 3]) for i, (x, y) in enumerate(zip(np.linspace(92, 160, 22), 60 + 22 * np.linspace(0, 1, 22) ** 2 + r.uniform(-7, 3, 22)))]; bar_(s, 336, 56, 360, 99, '2a8a4a'); s.fill(ell(s, 348, 56, 14, 6), hexc('36a45a')); bar_(s, 341, 64, 355, 67, '123a20'); bar_(s, 332, 97, 364, 101, '1c5a30')
    fig(s, 206, 101, 6.5, hair='a8703c', coat='3a7a4a', legs='2c3a4a'); ver(s, 252, 101, 6.8); tae(s, 290, 101, 7.4); sidesun(s, .4); return s
@scene
def vow_harp():
    """악기점: 진열창의 하프, 떨리다 멎은 줄 하나"""
    s = libroom(6351, 74, 'c8986a', '8a5a3c', 'xl', .84); bar_(s, 14, 6, 176, 72, '5a3a28'); s.fill(s.rect(20, 11, 170, 68), s.vgrad([(11, hexc('a8dcec')), (50, hexc('f8ecc8'))]), lit=False); [bar_(s, 24 + i * 25, 34 + (i * 5) % 7, 47 + i * 25, 68, ('c47a58', 'e0d4bc', 'b86a4a', 'd8c8a8', 'a85c44', 'd09a78')[i % 6]) for i in range(6)]; ktext(s, '악기', 78, 14, .9, '8a3a34'); [bar_(s, x, 6, x + 2, 72, '5a3a28') for x in (94,)]
    [(s.fill(ell(s, 232 + i * 34, 40, 9, 12), hexc(c)), s.fill(ell(s, 232 + i * 34, 27, 6.4, 8), hexc(c)), s.fill(s.disc(232 + i * 34, 37, 2.6), hexc('3a2418')), bar_(s, 230.6 + i * 34, 4, 233.4 + i * 34, 24, '4a3020'), [line_(s, [(231 + a + i * 34, 6), (231 + a + i * 34, 46)], 1, 'f4e8c8', .7) for a in (0, 2)]) for i, c in enumerate(('c8803c', 'a85a2c', 'd89a50', '8a4a2c', 'c8803c'))]
    pts = [(120, 96), (112, 40), (118, 16), (132, 10), (146, 22), (164, 26), (184, 18), (190, 26)]; line_(s, pts, 5, 'd8a040'); line_(s, [(120, 96), (190, 26)], 7, 'c08a30'); line_(s, [(121, 92), (186, 27)], 2, 'f4cc70'); s.fill(s.disc(114, 34, 4), hexc('f4cc70'))
    [line_(s, [(126 + i * 6, 14 + i * 1.1 + 4 * np.sin(i / 2)), (126 + i * 6, 90 - i * 6.6)], 1, 'fffbe8' if i != 5 else 'ff6a5a') for i in range(10)]; [line_(s, [(156 + d, 28), (156 + d * 2.4, 42), (156 + d, 56)], 1, 'ff9a8a', .8, False) for d in (-2, 2)]; bar_(s, 106, 95, 168, 100, '7a4a2c')
    fig(s, 78, 101, 6.7, hair='d8d4cc', coat='7a3a4a', legs='3a3038', arm='out'); han(s, 226, 101, 7.8); mesha(s, 268, 101, 6.3); cat(s, 300, 99, 1.6, '3a3a42', -1, True); s.lamps += [(150, 50, 90, hexc('fff0c8'), .5)]; sidesun(s, .3); return s
@scene
def vow_brew():
    """맥아 공장: 구리 솥 둘, 커다란 통, 갈퀴를 쥔 사람"""
    s = libroom(6361, 72, 'b06a4a', '7a4634', 'xl', .82); s.fill(s.rect(0, 0, W, 72) & ((s.Y.astype(int) % 5 == 0) | ((s.X.astype(int) + (s.Y.astype(int) // 5) * 6) % 12 == 0)), hexc('8a4e38'), .7); [bar_(s, x, 0, x + 5, 72, '5a4a44') for x in (4, 200, 400)]; bar_(s, 0, 8, W, 11, '6a5a54')
    for x, k in ((66, 1.0), (152, 1.0)): s.fill(ell(s, x, 60, 36 * k, 20 * k), hexc('c8703c')); s.fill(ell(s, x, 44, 34 * k, 20 * k) & (s.Y < 46), hexc('e08a4c')); s.fill(ell(s, x - 10, 40, 12, 7), hexc('ffc08a'), .8); poly_(s, [(x - 6, 26), (x + 6, 26), (x + 3, 0), (x - 3, 0)], 'd87c44'); bar_(s, x - 37, 45, x + 37, 49, 'a85a30'); [s.fill(s.disc(x + a, 47, 1.1), hexc('ffd8a0')) for a in range(-32, 36, 8)]; bar_(s, x - 26, 74, x + 26, 86, '4a3a38'); s.glowfill(s.rect(x - 10, 77, x + 10, 84), hexc('ff8a3c'), .8); s.lamps.append((x, 80, 50, hexc('ff9a50'), .7))
    for j in range(3): [(s.fill(ell(s, 262 + i * 34 + (j % 2) * 17, 82 - j * 23, 16, 12.4), hexc('8a5a34')), s.fill(ell(s, 262 + i * 34 + (j % 2) * 17, 82 - j * 23, 13, 9.8), hexc('b88050')), s.fill(np.abs(np.hypot((s.X - 262 - i * 34 - (j % 2) * 17) / 16, (s.Y - 82 + j * 23) / 12.4) - .97) < .05, hexc('4a3a34')), line_(s, [(254 + i * 34 + (j % 2) * 17, 82 - j * 23), (270 + i * 34 + (j % 2) * 17, 82 - j * 23)], 1, '8a5a34')) for i in range(5 - j)]
    poly_(s, [(0, H), (0, 90), (120, 86), (236, 92), (240, H)], 'd8a050'); s.fill(s.poly([(0, H), (0, 90), (120, 86), (236, 92), (240, H)]) & (s.noise(3, 2, 2, seed=6362) > .55), hexc('b07c34')); fig(s, 114, 99, 6.6, hair='c8623c', coat='4a6a8a', legs='5a5048', arm='out'); line_(s, [(126, 52), (142, 99)], 2, '8a6038'); goc(s, 212, 100, 6.6); asl(s, 246, 101, 6.9); [s.fill(ell(s, 88 + i * 8, 24 - i * 5, 6 + i * 2, 4), hexc('fff8ec'), .6 - i * .1, lit=False) for i in range(4)]; return s
@scene
def vow_bakery():
    """소라 빵집: 막 열린 오븐, 날리다 멎은 앞머리, 소라 모양의 빵"""
    s = libroom(6371, 74, 'f0dcb8', 'c8a070', 'xl', .86); [bar_(s, x, 6 + j * 8, x + 9, 13 + j * 8, 'ffffff' if (i + j) % 2 else 'dceef0') for j in range(5) for i, x in enumerate(range(230, 406, 10))]; bar_(s, 20, 8, 196, 12, 'a87c4c'); bar_(s, 20, 34, 196, 38, 'a87c4c'); 
    def conch(x, y, k=1.0): s.fill(ell(s, x, y, 7.4 * k, 4.6 * k), hexc('d8964c')); s.fill(ell(s, x - 2.4 * k, y - .6 * k, 4.6 * k, 3.4 * k), hexc('eab46c')); s.fill(ell(s, x + 5 * k, y + .6 * k, 2.6 * k, 2.2 * k), hexc('b8743a')); [line_(s, [(x + a * k, y - 4 * k), (x + (a + 1.6) * k, y + 3.6 * k)], 1, 'a86430', .9) for a in (-3, 0, 3)]
    [conch(34 + i * 18, 30) for i in range(9)]; [conch(34 + i * 18, 56) for i in range(9) if i != 4]; bar_(s, 20, 60, 196, 64, 'a87c4c'); bar_(s, 252, 26, 348, 98, 'b05a40'); s.fill(s.rect(252, 26, 348, 98) & (s.Y.astype(int) % 7 == 0), hexc('8a4030')); s.fill(ell(s, 300, 58, 33, 26) & (s.Y < 74), hexc('3a1a14')); s.glowfill(ell(s, 300, 62, 28, 19) & (s.Y < 74), hexc('ff9a3c'), 1.0); [conch(284 + i * 16, 70, .9) for i in range(3)]; bar_(s, 264, 74, 336, 78, '4a3a38'); poly_(s, [(264, 78), (336, 78), (346, 90), (254, 90)], '5a4a48'); s.lamps += [(300, 62, 110, hexc('ffa050'), 1.0)]
    fig(s, 372, 101, 6.9, hair='8a4a2c', coat='f4f0e8', legs='4a5a6a'); [line_(s, [(372 - i * 2, 46 - i), (384 + i * 3, 39 - i * 3)], 1.6, '8a4a2c') for i in range(3)]; [line_(s, [(340, 48 + i * 8), (356, 45 + i * 8), (366, 47 + i * 8)], 1, 'fff0d0', .8, False) for i in range(4)]
    table(s, 12, 216, 80, 22, 'c89a64', 3); [conch(56 + i * 22, 76, 1.2) for i in range(4)]; tae(s, 236, 101, 7.4); mesha(s, 176, 101, 6.3); ktext(s, '소라 빵', 84, 14, .74, '8a4a2c'); return s
@scene
def vow_park():
    """백조 연못: 멎은 물결, 백조 두 마리, 떨어지다 멎은 아이스크림"""
    s = june16(6381, 46, ((60, 10, 26), (220, 13, 30), (360, 9, 24)), ()); r = rnd(6382); [bar_(s, 0 + i * 28, 34 - (i * 5) % 6, 28 + i * 28, 56, ('d8c8a8', 'c47a58', 'e0d4bc')[i % 3], .8) for i in range(15)]; [(s.fill(ell(s, x, 40 - (x % 3) * 2, 24, 18), hexc('6a9a50')), s.fill(ell(s, x - 5, 34, 14, 9), hexc('9cc868')), bar_(s, x - 1.4, 50, x + 1.4, 64, '6a4a34')) for x in (12, 60, 132, 296, 352, 402)]
    s.fill(s.Y > 58, hexc('a4cc70')); w = ell(s, 206, 78, 190, 19); s.fill(ell(s, 206, 78, 194, 21), hexc('d8c8a0')); s.fill(w, s.vgrad([(58, hexc('a8dce0')), (97, hexc('4c98a8'))])); [s.fill(w & (np.abs(np.hypot((s.X - cx) / 3, s.Y - cy) - q) < .5), hexc('f0fffc'), .8) for cx, cy, q in ((150, 80, 7), (150, 80, 11), (252, 74, 6), (252, 74, 10), (330, 86, 5))]
    for x, y, d in ((150, 80, 1), (252, 74, -1)): s.fill(ell(s, x, y - 3, 14, 6.4), hexc('ffffff')); poly_(s, [(x - d * 16, y - 9), (x - d * 6, y - 8), (x - d * 6, y - 2)], 'ffffff'); line_(s, [(x + d * 10, y - 4), (x + d * 16, y - 12), (x + d * 12, y - 20), (x + d * 17, y - 24)], 3.4, 'ffffff'); poly_(s, [(x + d * 18, y - 26), (x + d * 24, y - 23), (x + d * 18, y - 22)], 'f08a3c'); s.fill(ell(s, x - d * 2, y - 4, 8, 3), hexc('dfe8ee'))
    [(poly_(s, [(x - 14, 90), (x + 14, 90), (x + 11, 96), (x - 11, 96)], c), bar_(s, x - 14, 89, x + 14, 91, 'fff4e0')) for x, c in ((70, 'd8483c'), (104, '3a8ac0'), (206, 'e8b840'), (296, '3a9a6a'))]
    fig(s, 366, 101, 5.0, hair='c8a060', coat='f0a0a8', legs='4a5a80', arm='out'); poly_(s, [(384, 72), (390, 72), (387, 81)], 'd8a060'); s.fill(s.disc(388, 88, 3.4), hexc('ffd0dc')); s.fill(s.disc(385, 90, 2.4), hexc('fff4e0')); han(s, 334, 101, 7.7); eze(s, 30, 101, 6.9); sidesun(s, .5); return s
@scene
def vow_shore():
    """바닷가의 둥근 탑: 검은 바위, 유리 같은 파도, 난간의 사람"""
    s = june16(6391, 46, ((60, 10, 26), (180, 13, 30), (300, 9, 24)), ((70, 18, 1.1), (214, 14, 1.0), (240, 24, .9))); s.fill(s.rect(0, 46, W, H), s.vgrad([(46, hexc('a8dcd8')), (72, hexc('58acb8')), (H, hexc('2c7c94'))])); s.fill(s.rect(0, 46, W, 80) & (s.noise(50, 1.6, 2, seed=6392) > .62), hexc('f0fffa'), .7); r = rnd(6393)
    [stopwave(s, x, y, w, h, d, '4c98a8') for x, y, w, h, d in ((40, 92, 60, 18, 1), (118, 84, 46, 13, 1))]; m = s.poly([(150, H), (172, 88), (206, 84), (230, 76), (270, 72), (W, 70), (W, H)]); s.fill(m, hexc('5a5660')); s.fill(m & (s.noise(9, 4, 2, seed=6394) > .55), hexc('7a7680')); s.fill(m & (s.noise(5, 3, 2, seed=6395) > .66), hexc('3a3840')); s.fill(m & (s.Y < 78) & (s.noise(6, 2, 2, seed=6396) > .5), hexc('8cb060'))
    poly_(s, [(276, 76), (384, 76), (374, 22), (286, 22)], 'd8c8a4'); poly_(s, [(352, 76), (384, 76), (374, 22), (350, 22)], 'b4a27c'); bar_(s, 280, 16, 380, 24, 'ece0c0'); [bar_(s, 281 + i * 12, 10, 289 + i * 12, 17, 'ece0c0') for i in range(9)]; [s.fill(s.poly([(276, 76), (384, 76), (374, 22), (286, 22)]) & (np.abs(s.Y - y) < .6), hexc('a8966e'), .8) for y in range(30, 76, 7)]; bar_(s, 322, 50, 334, 76, '4a3a30'); bar_(s, 304, 34, 309, 42, '3a3430')
    asl(s, 330, 13, 0.01) if False else None; asl(s, 234, 98, 7.3); ember(s, 252, 97, 1.5, 50, .6); hs(s, 296, 100, 6.8); tae(s, 200, 101, 7.4); sidesun(s, .5); return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(S25); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S25[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
