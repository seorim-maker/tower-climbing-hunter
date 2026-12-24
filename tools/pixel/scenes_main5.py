# 본 게임 5챕터 장소 그림. 사용: python3 tools/pixel/scenes_main5.py <폴더> [이름 …]
# 한 가지 색으로 묶는다: 남색 밤 + 지워진 종이의 흰색 + 불판·전등의 호박색 한 점. 마지막 아침만 탑이 붉다
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes import bare_tree
from scenes_main3 import HANJ
from scenes_main4 import SOM, VER, ver, hs
import kit
S5 = {}
def scene(f): S5[f.__name__] = f; return f

kit.TH.update({
 'redm': dict(sky=[(0, '2a1430'), (30, '6a2440'), (56, 'c84a48'), (76, 'f08a60'), (90, 'ffc890')], glow=(150, 60, 'ffb080', .5), moon=None, stars=6,
              cloud=('5a2444', 'ff9a7a'), haze='a84a50', amb=.78, ambc=(1.06, .86, .86), lamp='ffc890', win='ffd0a0', sea=('3a1c3c', '8a3c4c', 'ffb48a'),
              b1='5a3048', b2='47263e', b3='2a1628', ground='54404c', wall='8a5a60', wall2='6a444c', floor='54383e', ceil='2e1a24', trim='c84a48'),
})
KANG = dict(hair='3a2c26', coat='f0f0ec', legs='3a4252')                         # 강인섭: 부스스한 머리, 흰 가운
SEO = dict(hair='16161e', coat='2c2e3a', legs='20222c', skin='ecdcd0')           # 탁이진: 무늬 없는 먹색 제복
YUNJ = dict(hair='1c1a20', coat='e07a34', legs='2a2e3a', skin='c89a78')           # 윤성구: 형광 띠 점퍼
RED = 'ff4a3c'

FONT = {'6': ('111', '100', '111', '101', '111'), '5': ('111', '100', '111', '001', '111')}
def digits(s, x, y, text='65', q=2, col='ffffff', k=1.1):
    """탑 옆구리의 층수"""
    for i, ch in enumerate(text):
        for r, row in enumerate(FONT[ch]):
            for c, b in enumerate(row):
                if b != '1': continue
                m = s.rect(x + (i * 4 + c) * q, y + r * q, x + (i * 4 + c + 1) * q, y + (r + 1) * q)
                if k: s.glowfill(m, hexc(col), k)
                else: s.fill(m, hexc(col), lit=False); s.emis = np.where(m[..., None], 0, s.emis)  # 흰 탑 위의 어두운 숫자

def kang(s, x, y, k, shirt=True, **kw):
    """가운 사이로 체크무늬 셔츠, 얇은 안경, 삐친 머리"""
    fig(s, x, y, k, **KANG, **kw)
    if shirt:
        m = s.rect(x - .6 * k, y - 6.8 * k, x + .5 * k, y - 3.6 * k); s.fill(m, hexc('b84a42')); s.fill(m & ((s.X.astype(int) % 2 == 0) ^ (s.Y.astype(int) % 2 == 0)), hexc('e8c8a0'))
    s.fill(s.rect(x - .9 * k, y - 8.3 * k, x + 1.1 * k, y - 7.9 * k), hexc('c8ccd8'), .9, lit=False)
    for dx, dy in ((-1.5, -9.6), (-.3, -10.2), (1.0, -9.7)): s.fill(s.rect(x + dx * k, y + dy * k, x + (dx + .6) * k, y + (dy + .9) * k), hexc(KANG['hair']))

def seo(s, x, y, k, **kw):
    fig(s, x, y, k, **SEO, **kw); s.fill(s.rect(x - 1.7 * k, y - 8.2 * k, x - .9 * k, y - 3.4 * k), hexc('16161e'))  # 낮게 묶은 긴 머리

def yunj(s, x, y, k): fig(s, x, y, k, **YUNJ); s.fill(s.rect(x - 1.8 * k, y - 5.4 * k, x + 1.8 * k, y - 4.8 * k), hexc('e8ff6a'), lit=False)

def chair(s, x, y, k=1.0, col='5a8ab0', folded=False):
    if folded: s.fill(s.poly([(x - 9 * k, y - 2), (x + 9 * k, y - 5), (x + 9 * k, y - 3), (x - 9 * k, y)]), hexc(col)); s.fill(s.line([(x - 8 * k, y - 4), (x + 8 * k, y)], 1), hexc('9aa4b0')); return
    s.fill(s.line([(x - 5 * k, y), (x + 4 * k, y - 9 * k)], 1) | s.line([(x + 5 * k, y), (x - 4 * k, y - 9 * k)], 1), hexc('9aa4b0')); s.fill(s.rect(x - 6 * k, y - 9 * k, x + 6 * k, y - 7 * k), hexc(col)); s.fill(s.rect(x - 6 * k, y - 17 * k, x - 4.4 * k, y - 8 * k), hexc('9aa4b0')); s.fill(s.rect(x - 6.4 * k, y - 18 * k, x - 4 * k, y - 11 * k), hexc(col) * .9)

def grill(s, x, y, fire='ff8a3c', meat=6, smoke=True, k=.9):
    """가스 불판: 상자 다리, 둥근 판, 고기"""
    s.fill(s.rect(x - 11, y - 12, x + 11, y - 9), hexc('6a7280')); s.fill(s.rect(x - 9, y - 9, x - 7, y) | s.rect(x + 7, y - 9, x + 9, y), hexc('4a5260'))
    if fire: s.glowfill(s.rect(x - 7, y - 14, x + 7, y - 12), hexc(fire), 1.2 * k); s.lamps.append((x, y - 14, 46, hexc(fire), .8 * k))
    s.fill(((s.X - x) / 13) ** 2 + ((s.Y - (y - 15)) / 2.6) ** 2 < 1, hexc('2a2c34'))
    for i in range(meat): s.fill(s.rect(x - 9 + i * 3.2, y - 16.4 + (i % 2), x - 7 + i * 3.2, y - 14.8 + (i % 2)), hexc('c8664a' if fire else '1a1414'))
    if smoke: wisp(s, x - 3, y - 18, 22, .5); wisp(s, x + 4, y - 18, 16, .4)

def roof(theme, seed, tower_k=1.0, amb=None, city=60, glint=.7):
    """게이트연구원 옥상: 바로 옆에서 구름까지 올라가는 탑"""
    s = Scene(theme, seed)
    if amb: s.t = dict(s.t, amb=amb)
    s.sky(horizon=56, cloud_y=(12, 30)); s.skyline(56, 18, seed, .45, 'b2', .12, wins=city, x0=0, x1=W); river(s, 56, 72, glint)
    tower(s, 262, 40, -4, 64, .5 * tower_k); cloud_cap(s, 262, 40, 4, .95, seed); digits(s, 249, 26, '65', 3, 'e8705e' if theme == 'spd' else '2c3c8c', 0)
    s.fill(s.rect(0, 72, W, H), hexc('6a6a74')); s.fill(s.rect(0, 72, W, H) & (s.noise(8, 2, 2, seed=seed) > .6), hexc('5e5e6a')); s.fill(s.rect(0, 70, W, 74), hexc('a8a8b4')); s.fill(s.rect(0, 74, W, 75), hexc('4a4a58'))
    for x in range(8, W, 24): s.fill(s.rect(x, 60, x + 1.4, 70), hexc('7a7a8c'))
    s.fill(s.rect(0, 59, W, 60.4), hexc('8a8a9c'))
    s.fill(s.rect(14, 36, 62, 88), hexc('8a8690')); s.fill(s.rect(54, 36, 62, 88), hexc('6e6a78')); s.fill(s.rect(12, 34, 64, 37), hexc('a8a4ac')); s.fill(s.rect(26, 50, 44, 88), hexc('4a5a6a')); s.fill(s.rect(41, 68, 43, 70), hexc('d8c890'))  # 계단실
    s.fill(s.rect(362, 60, 398, 88), hexc('78808c')); [s.fill(s.rect(364, y, 396, y + 1.4), hexc('4a525e')) for y in range(64, 86, 4)]  # 환풍기
    return s

@scene
def lab_roof_dusk():
    """토요일 저녁 여섯 시의 옥상: 불판, 짝이 안 맞는 의자 셋, 분홍빛 탑"""
    s = roof('spd', 501); [s.lamp(x, 44, 26, .5, post=False) for x in (38,)]
    chair(s, 134, 94, 1.1, 'd88a4a'); chair(s, 206, 95, 1.1, '5a8ab0'); chair(s, 238, 94, 1.0, 'd8d8d4')
    s.fill(s.rect(146, 84, 176, 86), hexc('c8a078')); s.fill(s.rect(149, 86, 151, 96) | s.rect(171, 86, 173, 96), hexc('8a6a4a')); s.fill(s.rect(150, 75, 158, 84), hexc('cfe4ea'), .85); s.fill(s.disc(154, 75, 4.4) | s.disc(151, 73, 2.4) | s.disc(157, 73, 2.4), hexc('6ab04a')); s.fill(s.rect(163, 79, 173, 84), hexc('fbf4ec')); s.fill(s.rect(163, 79, 173, 81), hexc('e87a8a'))  # 비커의 상추, 케이크
    grill(s, 188, 96); kang(s, 226, 93, 2.7, arm='out'); fig(s, 122, 95, 2.8, **TAE); fig(s, 268, 95, 2.9, **HAN); return s

@scene
def lab_roof_night():
    """여덟 시 이십 분: 접힌 의자 옆 바닥에 앉은 사람"""
    s = roof('spn', 503); s.glowfill(s.rect(30, 44, 40, 47), hexc('ffe0a0'), 1.2); s.lamps.append((36, 50, 60, hexc('ffd890'), .8))
    chair(s, 134, 94, 1.1, 'd88a4a'); chair(s, 262, 95, 1.1, '5a8ab0'); grill(s, 188, 96, meat=3)
    chair(s, 234, 98, 1.0, 'd8d8d4', folded=True); kang(s, 222, 100, 2.7); s.fill(s.rect(212, 91, 234, 101), hexc('f0f0ec')); s.fill(s.poly([(222, 92), (238, 95), (238, 99), (220, 99)]), hexc('3a4252'))
    fig(s, 122, 95, 2.8, **TAE); fig(s, 278, 95, 2.9, **HAN); return s

@scene
def lab_blackout():
    """여의도의 불이 전부 꺼진 순간: 파란 가스 불꽃, 상추 한 장이 펴진 접시, 강 건너만 환하다"""
    s = Scene('spn', 505); s.t = dict(s.t, amb=.34); s.sky(horizon=56, clouds=False); s.skyline(56, 18, 505, .3, 'b2', .12, wins=260, x0=150, x1=W); river(s, 56, 72, .5)
    r = rnd(505)
    x = 0
    while x < 168: w = int(r.integers(14, 26)); h = int(r.integers(26, 54)); s.fill(s.rect(x, 70 - h, x + w, 72), hexc('0c0e18'), lit=False); s.fill(s.rect(x, 70 - h, x + w, 71 - h), hexc('1e2234'), lit=False); x += w + 1
    tower(s, 262, 40, -4, 64, .35); cloud_cap(s, 262, 40, 4, .95, 505); digits(s, 249, 26, '65', 3, '2c3c8c', 0)
    s.fill(s.rect(0, 72, W, H), hexc('3a3c4c')); s.fill(s.rect(0, 70, W, 73), hexc('5a5e74')); s.fill(s.rect(0, 59, W, 60), hexc('30344a')); [s.fill(s.rect(x, 60, x + 1.4, 70), hexc('30344a')) for x in range(176, W, 24)]
    chair(s, 134, 94, 1.1, 'd88a4a'); chair(s, 262, 95, 1.1, '5a8ab0'); chair(s, 234, 98, 1.0, 'd8d8d4', folded=True); grill(s, 188, 96, fire='4a9aff', meat=3, smoke=False, k=1.3)
    s.fill(((s.X - 210) / 8) ** 2 + ((s.Y - 92) / 2.4) ** 2 < 1, hexc('f4f4f0'), lit=False); s.fill(((s.X - 210) / 5.4) ** 2 + ((s.Y - 91.6) / 1.5) ** 2 < 1, hexc('4a9a3a'), lit=False)
    fig(s, 122, 95, 2.8, **TAE); fig(s, 286, 95, 2.9, **HAN); s.lamps.append((188, 88, 120, hexc('4a8aff'), .5)); return s

@scene
def lab_roof_empty():
    """자정의 옥상: 까맣게 마른 고기 석 점, 시든 상추, 의자 셋 가운데 하나는 접혀 있다"""
    s = roof('spn', 507, amb=.52, city=50); s.glowfill(s.rect(30, 44, 40, 47), hexc('ffe0a0'), .8); s.lamps.append((36, 50, 80, hexc('ffd890'), .7))
    chair(s, 126, 94, 1.1, 'd88a4a'); chair(s, 262, 95, 1.1, '5a8ab0'); chair(s, 234, 98, 1.0, 'd8d8d4', folded=True); grill(s, 188, 96, fire=None, meat=3, smoke=False)
    s.fill(((s.X - 212) / 8) ** 2 + ((s.Y - 92) / 2.4) ** 2 < 1, hexc('e4e4e0')); s.fill(((s.X - 212) / 4.6) ** 2 + ((s.Y - 91.6) / 1.3) ** 2 < 1, hexc('7a7a3a')); s.fill(s.rect(296, 86, 304, 95), hexc('cfe4ea'), .7); s.fill(s.rect(297, 89, 303, 92), hexc('f0e8b0'))
    fig(s, 154, 95, 2.9, **TAE); s.fill(s.poly([(146, 94), (162, 94), (110, H), (86, H)]), hexc('0a0c18'), .3, lit=False); return s

def corridor(seed, amb=.42):
    s = Scene('labc', seed); s.t = dict(s.t, amb=amb, ambc=(.84, .92, 1.1), wall='7a8694', wall2='5a6674', floor='4c5664', ceil='2a323e', trim='3f6a8a'); s.room(bx0=150, bx1=260, by0=14, by1=60, windows=0, floor_kind='tiles')
    for a in (-1, 1):  # 양쪽 연구실 문
        for j, (d, h) in enumerate(((76, 44), (128, 66))):
            x = 205 + a * d; w = 7 + j * 6; y1 = 66 + j * 15; s.fill(s.poly([(x - w, y1 - h + a * j * 2), (x + w, y1 - h - a * j * 2), (x + w, y1 + a * (2 + j * 3)), (x - w, y1 - a * (2 + j * 3))]), hexc('46566a')); s.fill(s.rect(x - w * .4, y1 - h + 8, x + w * .4, y1 - h + 16), hexc('121a26'))
    return s

@scene
def lab_corridor():
    """불 꺼진 4층 복도 끝의 나무 문: 문 밑으로 새는 가는 빛과 하얀 종이 귀퉁이"""
    s = corridor(509, .30); s.fill(s.rect(184, 20, 226, 61), hexc('5a3a28')); s.fill(s.rect(187, 23, 223, 61), hexc('8a5c3c')); [s.fill(s.rect(x, 25, x + 13, 40) | s.rect(x, 44, x + 13, 58), hexc('74492e')) for x in (190, 207)]
    s.fill(s.rect(196, 28, 214, 32), hexc('d8c890')); s.fill(s.rect(200, 34, 208, 41), hexc('ffe86a')); s.fill(s.rect(218, 42, 221, 45), hexc('e0c060'))
    s.glowfill(s.rect(187, 60, 223, 61.6), hexc('fff4d8'), 1.8); s.fill(s.poly([(187, 62), (223, 62), (252, 84), (158, 84)]), hexc('fff0c8'), .24, lit=False); s.lamps.append((205, 62, 66, hexc('ffeec0'), 1.0)); s.glowfill(s.poly([(200, 61), (209, 61), (207, 66)]), hexc('ffffff'), .9)
    for x in (120, 290): s.glowfill(s.rect(x - 4, 8, x + 4, 10), hexc('5affa0'), .9); s.lamps.append((x, 10, 40, hexc('5affa0'), .35))  # 비상등
    fig(s, 172, 95, 3.1, **TAE); fig(s, 246, 95, 3.2, **HAN); return s

@scene
def lab_corridor_tape():
    """노란 줄 세 겹, 정수기 앞에서 넘치는 종이컵, 결재판을 든 사람과 회중시계를 보는 사람"""
    s = corridor(511, .72); s.fill(s.rect(184, 20, 226, 61), hexc('5a3a28')); s.glowfill(s.rect(188, 24, 222, 61), hexc('e8f0f8'), .5); s.lamps.append((205, 40, 90, hexc('eef6ff'), .8)); s.fill(s.poly([(196, 61), (199, 54), (208, 52), (216, 56), (219, 61)]), hexc('ffffff'), lit=False)
    for y in (30, 40, 50): s.fill(s.rect(176, y, 234, y + 3), hexc('ffd83a'), lit=False); [s.fill(s.poly([(x, y), (x + 3, y), (x + 1, y + 3), (x - 2, y + 3)]), hexc('22222a'), lit=False) for x in range(180, 234, 8)]
    s.glowfill(s.rect(140, 5, 178, 8) | s.rect(232, 5, 270, 8), hexc('f4faff'), 1.0)
    s.fill(s.rect(52, 58, 68, 94), hexc('e4e8ee')); s.fill(s.rect(54, 42, 66, 58), hexc('8ac0e0'), .9); s.fill(s.rect(56, 66, 64, 72), hexc('3a4a5a')); fig(s, 80, 95, 2.7, **SOM); s.fill(s.rect(69, 76, 73, 80), hexc('ffffff')); s.fill(s.rect(70, 80, 71.4, 95), hexc('a8dcf4'), .9); s.fill(((s.X - 72) / 9) ** 2 + ((s.Y - 96) / 1.8) ** 2 < 1, hexc('a8dcf4'), .7)
    fig(s, 196, 95, 3.1, **HANJ); s.fill(s.rect(200, 78, 208, 88), hexc('5a3a2a')); s.fill(s.rect(201, 79, 207, 87), hexc('f4f0e4')); ver(s, 290, 95, 2.9); s.fill(s.disc(296, 77, 2), hexc('e8c860'), lit=False); yunj(s, 256, 90, 2.6)
    fig(s, 132, 96, 3.0, **TAE); fig(s, 336, 97, 3.1, **HAN); return s

def labroom(seed, amb=.8):
    """수석 연구실: 전부 하얘진 종이, 가운데만 비운 화이트보드, 오래된 냉장고, 하얀 선만 남은 벽"""
    s = Scene('labc', seed); s.t = dict(s.t, amb=amb, ambc=(.92, .97, 1.06), wall='b4c0c8', wall2='8e9aa6', floor='7a8690', ceil='b8c2ca'); s.room(bx0=86, bx1=324, by0=8, by1=64, windows=0, floor_kind='tiles')
    s.fill(s.rect(112, 14, 196, 48), hexc('8a949c')); s.fill(s.rect(114, 16, 194, 46), hexc('f8fafa')); r = rnd(seed)
    for _ in range(46):  # 네모난 빈칸 둘레의 수식
        x, y = r.uniform(116, 186), r.uniform(18, 43)
        if 140 < x + 3 < 172 and 23 < y < 39: continue
        s.fill(s.rect(x, y, x + r.uniform(3, 8), y + 1), hexc(['3a5a9a', 'b84a4a', '2a2a34'][int(r.integers(3))]), .85)
    m = s.rect(143, 24, 167, 38); s.fill(m & ~s.rect(144, 25, 166, 37), hexc('8a949c'))
    s.fill(s.rect(262, 22, 292, 64) & ~s.rect(264, 24, 290, 64), hexc('ffffff'), .9, lit=False); s.fill(s.rect(264, 24, 290, 64), hexc('a8a89c'), .5)  # 문이 있었던 벽
    s.fill(s.rect(210, 26, 240, 70), hexc('dfe0d4')); s.fill(s.rect(234, 26, 240, 70), hexc('bcbdb0')); s.fill(s.rect(210, 40, 240, 41.4), hexc('8a8a80')); s.fill(s.rect(213, 32, 215, 38) | s.rect(213, 45, 215, 54), hexc('8a8a80')); [s.fill(s.rect(x, y, x + 3, y + 3), hexc(c)) for x, y, c in ((220, 30, 'e85a4a'), (226, 33, 'f0c04a'), (222, 46, '4aa0c0'))]  # 냉장고
    desk(s, 104, 190, 64, 16, 'c8b094', '8a7258', mon=(124,), papers=False, seed=seed); [s.fill(s.rect(x, 68 + i * 4, x + 16, 71 + i * 4), hexc('e8dcc8')) for i, x in enumerate((168, 172, 170))]; s.fill(s.rect(142, 55, 150, 62), hexc('cfe0e8'), .9); s.fill(s.rect(142, 58, 150, 62), hexc('4a2a1a'))
    for _ in range(120):  # 하얀 종이 412장
        x, y = r.uniform(60, 350), 72 + r.random() ** .8 * 28; k = .6 + (y - 72) / 30; s.fill(s.poly([(x, y), (x + 7 * k, y - 1 * k), (x + 8 * k, y + 2 * k), (x + 1 * k, y + 3 * k)]), hexc('fbfcff' if r.random() < .7 else 'dde4ec'))
    s.glowfill(s.rect(150, 2, 190, 4) | s.rect(226, 2, 266, 4), hexc('ffffff'), .9); return s

@scene
def lab_murder():
    """냉장고에 등을 기대고 앉은 사람. 셔츠의 무늬가 하얘지고 있다"""
    s = labroom(513, .84); x, y = 225, 88
    s.fill(s.poly([(x - 8, y), (x - 6, y - 16), (x + 6, y - 16), (x + 9, y)]), hexc('f6f6f4')); s.fill(s.poly([(x - 1, y - 4), (x + 22, y + 1), (x + 22, y + 6), (x - 4, y + 4)]), hexc('3a4252')); s.fill(s.rect(x + 20, y, x + 25, y + 6), hexc('22242c'))
    m = s.rect(x - 2, y - 16, x + 4, y - 2); s.fill(m & (s.X < x + 1), hexc('ffffff')); s.fill(m & (s.X >= x + 1) & (s.Y.astype(int) % 2 == 0), hexc('b84a42')); s.fill(s.line([(x - 3, y - 11), (x + 3, y - 8)], 1), hexc('e02a2a'), lit=False)
    s.fill(s.disc(x, y - 20, 4.4), hexc('eee6dc')); s.fill((s.disc(x, y - 22, 4.8)) & (s.Y < y - 20), hexc('3a2c26')); s.fill(s.rect(x - 3, y - 20, x + 4, y - 18.6), hexc('dfe8f4'), lit=False); s.fill(s.line([(x + 6, y - 13), (x + 9, y - 7), (x + 3, y - 6)], 2), hexc('f6f6f4'))
    fig(s, 178, 97, 3.2, **TAE); fig(s, 292, 98, 3.2, **HAN); return s

@scene
def lab_scene():
    """감식: 비닐 장갑의 감식반 둘, 세워 둔 조명, 번호판. 냉장고 앞은 비어 있다"""
    s = labroom(515, .7); s.fill(s.rect(196, 74, 256, 77), hexc('ffd83a'), lit=False); [s.fill(s.poly([(x, 74), (x + 3, 74), (x + 1, 77), (x - 2, 77)]), hexc('22222a'), lit=False) for x in range(200, 256, 8)]
    for i, (x, y) in enumerate(((132, 92), (214, 90), (246, 84), (304, 90))): s.fill(s.poly([(x - 4, y), (x, y - 7), (x + 4, y)]), hexc('ffd83a'), lit=False); s.fill(s.rect(x - .6, y - 4, x + .8, y - 1), hexc('22222a'), lit=False)
    for x, sg in ((90, 1), (344, -1)): s.fill(s.line([(x, 62), (x - 6, 96)]) | s.line([(x, 62), (x + 6, 96)]), hexc('3a424e')); s.glowfill(s.rect(x - 5, 54, x + 5, 62), hexc('f4faff'), 1.5); s.lamps.append((x + sg * 14, 60, 100, hexc('eaf4ff'), .8))
    for x, y, a in ((160, 96, 'out'), (280, 94, None)): fig(s, x, y, 2.8, hair='e8eef2', coat='e8eef2', legs='dfe6ea', arm=a); s.fill(s.rect(x - 2.8, y - 24, x + 3, y - 21), hexc('8ab8d0'))
    return s

@scene
def lab_lobby_night():
    """반만 켜진 로비: 긴 의자 끝에 앉은 사람, 식은 종이컵 둘, 하나 더 있는 우산꽂이"""
    s = Scene('labc', 517); s.t = dict(s.t, sky=kit.TH['spn']['sky'], cloud=kit.TH['spn']['cloud'], sea=kit.TH['spn']['sea'], win='ffe2a8', haze='38447a', b2='20263e', amb=.42, ambc=(.88, .93, 1.08), wall='6a7686', wall2='505c6c', floor='444e5c', ceil='262e3a', trim='3f6a8a'); s.room(bx0=96, bx1=314, by0=8, by1=62, windows=0, floor_kind='tiles')
    glass_wall(s, 214, 14, 306, 58, n=4, tower_x=276, seed=517, frame='2a3444', night=True); s.fill(s.rect(110, 26, 156, 62), hexc('46546a')); s.fill(s.rect(113, 30, 153, 46), hexc('0e1622')); s.glowfill(s.rect(116, 40, 124, 44), hexc('5affa0'), .5); s.fill(s.rect(108, 60, 158, 64), hexc('8a98aa'))  # 경비실
    s.glowfill(s.rect(150, 3, 196, 5), hexc('fff0d0'), 1.3); s.lamps.append((172, 30, 120, hexc('ffe8c0'), .95)); s.fill(s.rect(232, 3, 278, 5), hexc('3a4452'))
    for x, cols in ((168, ('2a2a34', '3a5a8a')), (188, ('b84a4a', 'e8b84a', '4a8a6a', '2a2a34', '8a5aa0'))):  # 우산꽂이 둘
        s.fill(s.rect(x - 7, 54, x + 7, 70), hexc('8a9aa8')); [s.fill(s.line([(x - 5 + i * 2.6, 58), (x - 7 + i * 3.4, 40 + (i % 2) * 2)], 2), hexc(c)) for i, c in enumerate(cols)]
    s.fill(s.rect(181, 58, 195, 66), hexc('fbf6e4'), lit=False); s.fill(s.rect(183, 60, 193, 61) | s.rect(183, 63, 190, 64), hexc('4a4a5a'), lit=False)
    fig(s, 226, 93, 3.0, **HANJ); s.fill(s.line([(225, 73), (227, 79)], 1), hexc('8a2a3a'), lit=False); s.fill(s.rect(150, 82, 262, 86), hexc('5a7a90')); s.fill(s.rect(150, 86, 262, 88), hexc('3a5264')); s.fill(s.rect(156, 88, 159, 98) | s.rect(252, 88, 255, 98), hexc('8a9aa8')); s.fill(s.rect(221, 86, 225, 97) | s.rect(227, 86, 231, 97), hexc(HANJ['legs']))
    [(s.fill(s.rect(x, 75, x + 6, 82), hexc('f4f0e8')), s.fill(s.rect(x, 76, x + 6, 77.4), hexc('8a5a3a'))) for x in (196, 210)]
    fig(s, 122, 97, 3.1, **TAE); return s

@scene
def raphael_b3():
    """버튼에 없는 층: 하얀 타일, 하얀 천, 은쟁반에 줄 맞춘 유품, 검은 장갑"""
    s = Scene('labc', 519); s.t = dict(s.t, amb=.8, ambc=(.94, 1.0, 1.04), wall='dce6e8', wall2='b4c4ca', floor='9aaab0', ceil='c8d4d8', trim='4aa08a'); s.room(bx0=100, bx1=310, by0=8, by1=62, windows=0, floor_kind='tiles')
    s.fill(s.rect(100, 8, 310, 62) & ((s.X.astype(int) % 10 == 0) | (s.Y.astype(int) % 9 == 0)), hexc('b8c6cc'), .8)
    for i in range(6): x = 116 + (i % 3) * 26; y = 18 + (i // 3) * 20; s.fill(s.rect(x, y, x + 23, y + 17), hexc('98a8b0')); s.fill(s.rect(x + 1, y + 1, x + 22, y + 16), hexc('c4d0d6')); s.fill(s.rect(x + 8, y + 8, x + 16, y + 10), hexc('6a7a84')); s.fill(s.rect(x + 2, y + 2, x + 7, y + 5), hexc('f8faf4'))  # 냉장 서랍
    s.fill(s.rect(264, 16, 296, 62), hexc('8a9aa4')); s.fill(s.rect(266, 18, 279, 62) | s.rect(281, 18, 294, 62), hexc('b0bec6')); s.fill(s.rect(272, 10, 288, 14), hexc('1a2228')); s.glowfill(s.rect(278, 11, 282, 13), hexc('ff5a4a'), 1.0)  # 승강기
    s.glowfill(s.rect(176, 0, 236, 3), hexc('ffffff'), 1.2); s.fill(s.poly([(180, 3), (232, 3), (262, 78), (150, 78)]), hexc('ffffff'), .13, lit=False)
    s.fill(s.rect(150, 74, 262, 78), hexc('8a9aa4')); s.fill(s.rect(158, 78, 161, 95) | s.rect(251, 78, 254, 95), hexc('6a7a84')); s.fill(s.poly([(152, 74), (156, 67), (172, 64), (184, 67), (214, 66), (240, 68), (252, 65), (260, 74)]), hexc('fcfdfd')); s.fill(s.poly([(152, 74), (260, 74), (258, 84), (154, 82)]), hexc('eef2f4')); [s.fill(s.line([(x, 72), (x + 3, 83)]), hexc('ced8de')) for x in range(164, 256, 14)]
    s.fill(s.rect(288, 78, 338, 81), hexc('dfe6ea')); s.fill(s.rect(292, 81, 294, 97) | s.rect(332, 81, 334, 97), hexc('8a9aa4')); s.fill(s.rect(292, 75, 334, 78), hexc('b8c4ca')); [s.fill(s.rect(294 + i * 4, 74, 295.6 + i * 4, 77), hexc('2a4a8a')) for i in range(5)]; s.fill(s.rect(316, 73, 330, 77), hexc('fdfaf0')); s.fill(np.abs(np.hypot(s.X - 318, s.Y - 73) - 2) < .8, hexc('5a6a74'))  # 유품 쟁반
    fig(s, 274, 95, 3.1, hair='5ab0a0', coat='f8fafa', legs='2a2e38', skin='f4e4d8', arm='up'); s.fill(s.line([(280, 76), (283, 66)], 3), hexc('17181f'), lit=False); s.fill(s.disc(283, 65, 2), hexc('17181f'), lit=False); s.glowfill(s.disc(285, 62, 1.6), hexc('ff3a34'), 1.2); s.fill(s.rect(271, 69, 273, 70) | s.rect(275, 69, 277, 70), hexc('2a2a34'), lit=False); s.fill(s.rect(267, 82, 270, 86), hexc('17181f'), lit=False)
    fig(s, 132, 97, 3.3, **HAN); return s

@scene
def umbrella_lobby():
    """맑은 일요일 아침, 빌려 간 우산을 돌려주러 온 사람들. 넘친 우산꽂이와 하얀 국화"""
    s = Scene('labc', 521); s.room(bx0=88, bx1=322, by0=6, by1=62, windows=0, floor_kind='tiles'); glass_wall(s, 104, 12, 246, 60, n=6, tower_x=132, seed=521, frame='8a98a4')
    for x in (160, 196, 232): s.fill(s.rect(x - 14, 52, x + 13, 59), hexc('1c1e26')); s.fill(s.poly([(x - 9, 52), (x - 6, 47), (x + 6, 47), (x + 10, 52)]), hexc('1c1e26')); s.fill(s.poly([(x - 7, 52), (x - 5, 48.4), (x + 5, 48.4), (x + 8, 52)]), hexc('6a8aa4')); [s.fill(s.disc(x + d, 59, 2.6), hexc('0e0f14')) for d in (-8, 8)]
    [s.fill(s.rect(x, 12, x + 1.4, 60), hexc('8a98a4')) for x in (127, 151, 175, 198, 222)]
    s.fill(s.rect(262, 14, 308, 38), hexc('17181f')); s.glowfill(s.rect(264, 16, 306, 36), hexc('3a5a9a'), .5); s.fill(s.rect(280, 21, 290, 32), hexc('2a2a34'), lit=False); s.fill(s.disc(285, 21, 3.4), hexc('e6c6ac'), lit=False); s.fill(s.rect(264, 32, 306, 36), hexc('d83a3a'), lit=False); [s.fill(s.rect(x, 33.4, x + 4, 34.8), hexc('ffffff'), lit=False) for x in range(267, 304, 6)]
    U = ('b84a4a', 'e8b84a', '4a8a6a', '2a2a34', '8a5aa0', '4a7ab8', 'e88a9a', 'd8d8d4'); r = rnd(521)
    for i in range(4):  # 나라마다 하나씩 온 화환
        x = 30 + i * 13; y = 58 - i * 3; q = 12 - i * 1.8; s.fill(s.disc(x, y, q), hexc('5a8a5a')); [s.fill(s.disc(x + q * .74 * np.cos(a), y + q * .74 * np.sin(a), q * .24), hexc('fbfbf4')) for a in np.linspace(0, 6.28, 9)[:-1]]; s.fill(s.line([(x, y + q), (x - 5, y + q + 18)]) | s.line([(x, y + q), (x + 5, y + q + 18)]), hexc('8a6a4a')); s.fill(s.rect(x - 2, y + q * .6, x + 2, y + q + 12), hexc('f4f0e4'))
    s.fill(s.rect(184, 62, 226, 80), hexc('8a9aa8')); s.fill(s.rect(184, 62, 226, 64), hexc('b4c0ca'))
    for i in range(17): x = 186 + i * 2.4; s.fill(s.line([(x, 66), (x + (i - 8) * .8, 42 + (i * 5) % 7)], 2), hexc(U[i % 8]))
    s.fill(s.rect(192, 67, 218, 76), hexc('fbf6e4')); s.fill(s.rect(195, 69, 215, 70) | s.rect(195, 72, 210, 73), hexc('4a4a5a'))
    for i in range(16): x, y = r.uniform(150, 262), r.uniform(84, 97); a = r.uniform(-.25, .25); s.fill(s.line([(x - 12, y - 12 * a), (x + 10, y + 10 * a)], 3), hexc(U[int(r.integers(8))])); s.fill(s.line([(x + 10, y + 10 * a), (x + 15, y + 15 * a)], 1), hexc('6a4a34'))
    for x in (188, 200, 212, 206): s.fill(s.line([(x, 82), (x + 5, 78)], 1), hexc('4a8a4a')); s.fill(s.disc(x + 6, 78, 2.6), hexc('ffffff'), lit=False); s.fill(s.disc(x + 6, 78, .9), hexc('f0d86a'), lit=False)
    for x, y, k, c in ((282, 90, 2.4, 'b8904a'), (300, 94, 2.6, '5a7a5a'), (322, 92, 2.4, '6a4a6a'), (342, 95, 2.7, '4a5a8a'), (366, 93, 2.5, '8a4a4a')): fig(s, x, y, k, hair=('c8c4c0' if x == 300 else '2a2226'), coat=c); s.fill(s.line([(x - 6, y - 2), (x - 5, y - 15)], 2), hexc(U[int(x) % 8]))
    fig(s, 96, 97, 3.0, **TAE); fig(s, 126, 98, 3.1, **HAN); return s

@scene
def doc_archive():
    """걸어가면 앞이 켜지고 뒤가 꺼지는 문서고. 아무도 걸어가지 않은 줄의 전등이 켜져 있다"""
    s = Scene('labc', 523); s.t = dict(s.t, amb=.2, ambc=(.86, .93, 1.1), wall='4a5464', wall2='3a4454', floor='38424e', ceil='12161e'); s.fill(np.ones((H, W), bool), hexc('1a202c')); s.fill(s.rect(0, 78, W, H), hexc('4a545e')); s.fill(s.rect(0, 0, W, 8), hexc('12161e'))
    r = rnd(523)
    for i in range(9):
        x = 8 + i * 46; s.fill(s.rect(x, 10, x + 34, 82), hexc('5a6472')); s.fill(s.rect(x + 30, 10, x + 34, 82), hexc('404a58'))
        for y in range(14, 78, 13):
            s.fill(s.rect(x + 2, y, x + 29, y + 11), hexc('262e3a'))
            for j in range(8): h = r.uniform(7, 10); s.fill(s.rect(x + 3 + j * 3.2, y + 11 - h, x + 5.6 + j * 3.2, y + 11), hexc(['d8c078', 'c8a860', 'a88a54', 'e0d09a'][int(r.integers(4))]))
        s.fill(s.rect(x + 8, 4, x + 24, 9), hexc('e8e4d4')); s.fill(s.rect(x + 12, 6, x + 20, 7), hexc('2a2a34'))
    for x, k, c in ((134, 1.5, 'fff0c8'), (318, 1.2, 'e8f0ff')): s.glowfill(s.rect(x - 11, 88, x + 11, 90), hexc(c), 1.6); [s.lamps.append((x, yy, 54, hexc(c), k * .8)) for yy in (84, 44)]; s.fill(s.poly([(x - 11, 88), (x + 11, 88), (x + 26, 10), (x - 26, 10)]), hexc(c), .10, lit=False)
    s.fill(s.poly([(326, 88), (338, 88), (340, 46), (332, 38), (324, 46)]), hexc('05070c'), .8, lit=False); s.fill(s.disc(332, 36, 5.4), hexc('05070c'), .8, lit=False)  # 발소리 없는 그림자
    fig(s, 140, 97, 3.1, **TAE); s.fill(s.rect(146, 74, 156, 81), hexc('e8d48a')); s.fill(s.rect(153, 78, 156, 80), hexc('d83a34'), lit=False); s.fill(s.rect(148, 76, 153, 77), hexc('4a3a2a')); return s

@scene
def riverside_table():
    """강가의 플라스틱 탁자: 뚜껑에 젓가락을 얹은 컵라면 둘, 물 위의 65, 멀리 불 켜진 4층"""
    s = Scene('spn', 525); s.sky(horizon=52, cloud_y=(10, 24)); s.skyline(52, 22, 525, .35, 'b2', .12, wins=120); tower(s, 246, 24, -4, 58); cloud_cap(s, 246, 26, 3, .95, 525); digits(s, 239, 24, '65', 2, '2c3c8c', 0); river(s, 52, 78, .8); digits(s, 240, 63, '65', 2, 'c8d8ff', .5); s.fill(s.rect(236, 62, 256, 74) & (s.Y.astype(int) % 3 == 0), s.C(s.t['sea'][0]), .8, lit=False)
    s.fill(s.rect(338, 34, 400, 60), hexc('2a3048')); [s.fill(s.rect(x, y, x + 6, y + 4), hexc('141a2c')) for x in range(343, 396, 9) for y in range(37, 58, 6)]; s.glowfill(s.rect(361, 43, 367, 47), hexc('ffe8a8'), 1.5)  # 끄라고 할 사람이 없는 불
    s.fill(s.rect(0, 76, W, H), hexc('46505a')); s.fill(s.rect(0, 76, W, 78), hexc('7a8698')); s.fill(s.rect(0, 78, W, H) & (s.noise(6, 2, 2, seed=525) > .62), hexc('3c464e'))
    s.fill(s.rect(6, 36, 84, 90), hexc('3a4a5a')); s.fill(s.rect(10, 50, 80, 86), hexc('a8c0b4'), lit=False); s.fill(s.rect(6, 38, 84, 47), hexc('2a8a5a')); s.glowfill(s.rect(6, 41, 84, 44), hexc('f4f4e8'), .35); [s.fill(s.rect(12 + i * 9, 56 + j * 9, 18 + i * 9, 62 + j * 9), hexc(['e85a4a', 'f0c04a', '4aa0c0', 'e88aa0'][(i + j) % 4]), lit=False) for i in range(7) for j in range(3)]; s.lamps.append((60, 70, 100, hexc('e8f8e8'), .7))
    s.lamp(150, 50, 52, 1.0); s.lamp(322, 50, 46, .9)
    fig(s, 182, 95, 3.0, **TAE); fig(s, 246, 95, 3.1, **HAN); s.fill(s.rect(170, 79, 176, 97) | s.rect(252, 79, 258, 97), hexc('3a6ab0'))
    s.fill(s.rect(190, 82, 238, 85), hexc('f4f4f0')); s.fill(s.rect(192, 85, 194, 98) | s.rect(234, 85, 236, 98), hexc('c8ccd4'))
    for x in (203, 222): s.fill(s.poly([(x - 4, 74), (x + 5, 74), (x + 4, 82), (x - 3, 82)]), hexc('e84a3a')); s.fill(s.rect(x - 5, 73, x + 6, 74.6), hexc('fbf6ea')); s.fill(s.line([(x - 6, 72), (x + 7, 72)], 1), hexc('d8b078')); wisp(s, x, 71, 12, .5)
    s.lamps.append((214, 74, 50, hexc('ffe0b0'), .6)); return s

@scene
def pier_door():
    """불이 다 꺼진 교각 아래: 콘크리트에 그어진 하얀 문, 한 뼘 열린 틈의 손"""
    s = Scene('spn', 527); s.t = dict(s.t, amb=.36); s.sky(horizon=50, clouds=False); s.skyline(50, 18, 527, .3, 'b2', .1, wins=240); river(s, 50, 74, .6); tower(s, 356, 15, 14, 54, .3)
    s.fill(s.rect(0, 0, W, 16), hexc('2a3040')); s.fill(s.rect(0, 14, W, 18), hexc('4a5268')); [s.fill(s.rect(x, 0, x + 3, 14), hexc('1a2030')) for x in range(6, W, 22)]
    s.fill(s.rect(0, 74, W, H), hexc('343c48')); s.fill(s.rect(0, 74, W, 76), hexc('5a6478'))
    for x0, x1 in ((40, 74), (324, 348)): s.fill(s.rect(x0, 16, x1, 78), hexc('3a4254')); s.fill(s.rect(x1 - 6, 16, x1, 78), hexc('2a3040'))
    s.fill(s.rect(158, 16, 252, 88), hexc('6a7488')); s.fill(s.rect(236, 16, 252, 88), hexc('4a5266')); s.fill(s.rect(158, 16, 252, 88) & (s.noise(9, 5, 2, seed=527) > .62), hexc('5a6478')); [s.fill(s.rect(158, y, 252, y + 1), hexc('4a5266')) for y in (36, 60)]
    m = s.rect(182, 28, 222, 84); s.glowfill(m & ~s.rect(184, 30, 220, 84), hexc('ffffff'), 1.6); s.fill(s.rect(184, 30, 220, 84), hexc('0a0c14'), lit=False); s.fill(s.poly([(184, 30), (208, 34), (208, 82), (184, 84)]), hexc('e4e8f0'), lit=False); s.fill(s.poly([(188, 36), (204, 39), (204, 54), (188, 54)]), hexc('ccd2de'), lit=False); s.fill(np.abs(np.hypot(s.X - 203, s.Y - 60) - 2) < .9, hexc('4a5266'), lit=False); s.lamps.append((202, 56, 120, hexc('eef2ff'), 1.1))
    s.fill(s.poly([(208, 52), (228, 58), (228, 63), (208, 60)]), hexc('17181f'), lit=False); s.fill(s.poly([(227, 57), (236, 59), (237, 64), (228, 64)]), hexc('f0dccb'), lit=False); [s.fill(s.line([(235, 59.5 + i * 1.6), (242, 58 + i * 2.6)], 1), hexc('f0dccb'), lit=False) for i in range(4)]; [s.fill(s.rect(241, 57.6 + i * 2.6, 243, 58.8 + i * 2.6), hexc('0a0a12'), lit=False) for i in range(4)]
    scraps(s, 46, (170, 60, 300, 100), 527); [s.fill(s.rect(x, 48, x + 1.4, 82), hexc('2a3040')) for x in (112, 290)]; [s.fill(s.rect(x - 3, 46, x + 4, 49), hexc('3a4254')) for x in (112, 290)]
    fig(s, 136, 97, 3.0, **TAE); fig(s, 300, 98, 3.1, **HAN); seo(s, 262, 90, 2.7); return s

@scene
def war_room_red():
    """새벽의 상황실: 황해 한가운데로 모인 불빛, 나란히 멎은 두 파형, 한꺼번에 우는 전화"""
    s = Scene('spn', 529); s.t = dict(s.t, wall='3a1c28', wall2='2e161f', floor='2a141c', ceil='1a0c12', trim='c84a48', amb=.52, ambc=(1.1, .8, .82)); s.room(bx0=62, bx1=348, by0=6, by1=60, windows=0, floor_kind='tiles')
    s.fill(s.rect(82, 8, 328, 56), hexc('140a12')); s.glowfill(s.rect(84, 10, 326, 54), hexc('3a1420'), .4); land = (s.noise(16, 9, 3, seed=6) * 22 + np.abs(s.X - 205)) > 78
    s.fill(s.rect(84, 10, 326, 54) & land, hexc('8a3a40'), lit=False)
    for q in (4, 9, 15): s.glowfill((np.abs(np.hypot(s.X - 205, (s.Y - 30) * 1.15) - q) < .9), hexc(RED), 1.4)
    for x in (134, 282): s.glowfill(s.rect(x - 1, 14, x + 2, 34), hexc('ffd0c0'), 1.4); s.fill(s.line([(x, 34), (205, 30)], 1), hexc('ff8a70'), .7, lit=False)  # 두 탑
    for y0, c in ((44, 'ffb0a0'), (49, 'ffe0c0')): yy = y0 + 3.4 * np.sin(s.X / 2.2) * np.exp(-((s.X - 190) / 22) ** 2); s.fill(s.rect(92, 40, 318, 53) & (np.abs(s.Y - yy) < .7), hexc(c), lit=False)
    s.lamps.append((205, 32, 200, hexc(RED), .8)); s.glowfill(s.rect(28, 12, 40, 18) | s.rect(370, 12, 382, 18), hexc('ff3a30'), 1.6)
    for j in range(5):
        x0 = 34 + j * 74; desk(s, x0, x0 + 58, 72, 9, '6a4450', '3a2028', mon=(x0 + 14,), papers=False); s.fill(s.rect(x0 + 34, 66, x0 + 46, 70), hexc('b8a8a8')); s.fill(s.rect(x0 + 33, 63 - (j % 2) * 2, x0 + 47, 65.4 - (j % 2) * 2), hexc('e8dcd8')); s.glowfill(s.rect(x0 + 37, 67, x0 + 39, 69), hexc('ffe06a'), 1.4)
    yunj(s, 132, 96, 2.8); fig(s, 166, 97, 3.0, **HANJ); fig(s, 98, 97, 2.7, **SOM); ver(s, 254, 97, 2.8); hs(s, 288, 98, 2.9); fig(s, 200, 98, 3.0, **TAE); fig(s, 228, 98, 3.1, **HAN); return s

def heli(s, x, y, k=1.0, col='3a4a6a', flip=1, spin=True):
    """구조 헬기"""
    f = lambda dx: x + dx * k * flip
    s.fill(((s.X - x) / (20 * k)) ** 2 + ((s.Y - y) / (8.4 * k)) ** 2 < 1, hexc(col)); s.fill(s.poly([(f(-14), y - 5 * k), (f(-52), y - 5 * k), (f(-52), y - 2 * k), (f(-14), y + 4 * k)]), hexc(col)); s.fill(s.poly([(f(-47), y - 4 * k), (f(-56), y - 14 * k), (f(-51), y - 14 * k), (f(-43), y - 4 * k)]), hexc(col) * .85); s.fill(np.abs(np.hypot(s.X - f(-53), s.Y - (y - 11 * k)) - 4 * k) < .8, hexc('d8d8e0'), .7)
    s.fill((((s.X - f(9)) / (10 * k)) ** 2 + ((s.Y - (y - 2 * k)) / (5 * k)) ** 2 < 1), hexc('ffd8c0'), .85); a, b = sorted((f(-8), f(-1))); s.fill(s.rect(a, y - 5 * k, b, y + 4 * k), hexc('1a1c28')); s.fill(((s.X - x) / (20 * k)) ** 2 + ((s.Y - y) / (8.4 * k)) ** 2 < 1, hexc('f4f4f0'), 0)
    a, b = sorted((f(-40), f(-18))); s.fill(s.rect(a, y - 3.4 * k, b, y - 2 * k), hexc('f4f0e4')); s.fill(s.line([(f(-14), y + 11 * k), (f(16), y + 11 * k)], 1) | s.line([(f(-7), y + 7 * k), (f(-9), y + 11 * k)]) | s.line([(f(8), y + 7 * k), (f(10), y + 11 * k)]), hexc('c8ccd8')); s.fill(s.rect(x - 1, y - 13 * k, x + 1, y - 8 * k), hexc('2a2e3a'))
    s.fill(((s.X - x) / (46 * k)) ** 2 + ((s.Y - (y - 13 * k)) / (1.6 * k)) ** 2 < 1, hexc('ffffff'), .35 if spin else .1, lit=False); s.fill(s.line([(x - 44 * k, y - 13 * k), (x + 44 * k, y - 13 * k)], 1), hexc('2a2e3a'), .7)

@scene
def heli_dawn():
    """새벽 여섯 시의 헬기장: 붉은 탑 뒤로 뜨는 진짜 해, 날아가는 서류, 여섯 벌의 구명조끼"""
    s = Scene('redm', 531); s.sky(horizon=58, cloud_y=(12, 30)); s.glowfill(s.disc(158, 56, 10) & (s.Y < 58), hexc('ffe8b0'), 1.2); s.skyline(58, 20, 531, .4, 'b2', .12, wins=40); river(s, 58, 66)
    x = 128; w = 20; m = s.poly([(x - w * .5, 60), (x - w * .42, -4), (x + w * .42, -4), (x + w * .5, 60)]); s.glowfill(m, hexc('e8342c'), .9); s.fill(m & (s.X > x + 3), hexc('b82028'), .7, lit=False); [s.fill(m & (s.Y.astype(int) == y), hexc('ff8a70'), .5, lit=False) for y in range(3, 60, 6)]; cloud_cap(s, x, 24, 4, .9, 531)
    s.fill(s.rect(0, 66, W, H), hexc('5a4a58')); s.fill(s.rect(0, 66, W, 68), hexc('a87a80')); s.fill(np.abs(np.hypot((s.X - 250) / 3.4, s.Y - 84) - 13) < .8, hexc('f4d060')); s.fill(s.rect(238, 78, 243, 91) | s.rect(258, 78, 263, 91) | s.rect(243, 83, 258, 86), hexc('f4d060'), .8)
    heli(s, 330, 50, .8, '4a4a68'); heli(s, 262, 66, 1.15, '3a4468')
    s.fill(s.rect(6, 34, 56, 92), hexc('6a5260')); s.fill(s.rect(4, 32, 58, 36), hexc('8a6a74')); s.fill(s.rect(20, 48, 44, 92), hexc('2a1a26')); s.glowfill(s.rect(27, 40, 37, 43), hexc('ffd8a0'), 1.2)
    fig(s, 48, 95, 2.9, **HANJ); fig(s, 100, 96, 2.7, **SOM, arm='up'); r = rnd(531)
    for i in range(22): x, y = 108 + i * 8 + r.uniform(-4, 4), 78 - i * 2.6 + r.uniform(-9, 9); s.fill(s.poly([(x, y), (x + 5, y - 1.6), (x + 6, y + 2), (x + 1, y + 3)]), hexc('fffaf0'), lit=False)
    hs(s, 152, 97, 2.9); [s.fill(s.rect(143 + (i % 3) * 6, 74 + (i // 3) * 6, 148 + (i % 3) * 6, 79.4 + (i // 3) * 6), hexc('ff8a2a')) for i in range(6)]; [s.fill(s.rect(143 + (i % 3) * 6, 76 + (i // 3) * 6, 148 + (i % 3) * 6, 77 + (i // 3) * 6), hexc('f4f4e8')) for i in range(6)]
    fig(s, 194, 97, 3.0, **TAE); fig(s, 222, 98, 3.1, **HAN); ver(s, 372, 96, 2.7); return s

@scene
def sea_gate_dawn():
    """황해 상공의 아침: 물이 벽처럼 선 동그란 구멍, 갇힌 어선들, 수평선 너머에서 오는 푸른 점 하나"""
    s = Scene('redm', 533); s.t = dict(s.t, sky=[(0, '3a4a86'), (24, '8a6a9a'), (44, 'f0987a'), (60, 'ffe0a8')], amb=.92, ambc=(1.02, .96, .94), sea=('1e4a6a', '4a8aa0', 'ffe0b0'), glow=(96, 34, 'ffd8a0', .6)); s.sky(horizon=34, cloud_y=(6, 20)); s.glowfill(s.disc(96, 33, 8) & (s.Y < 34), hexc('fff0c0'), 1.4); river(s, 34, H, .5)
    for i in range(26): y = 35 + i * 2.4; w = 4 + i * 1.3; s.fill(s.rect(96 - w, y, 96 + w, y + 1), hexc('fff0c8'), .6, lit=False)
    cx, cy = 236, 62; e = lambda a, b, dy=0: ((s.X - cx) / a) ** 2 + ((s.Y - cy - dy) / b) ** 2
    s.fill(e(126, 30) < 1, hexc('bfe4e8'), .9, lit=False); s.fill(e(120, 27.4) < 1, hexc('2a7a92'), lit=False); d = np.hypot((s.X - cx) / 120, (s.Y - cy) / 27.4); a = np.arctan2((s.Y - cy) / 27.4, (s.X - cx) / 120)
    wall = (d < 1) & (e(92, 18, 6) > 1); s.fill(wall & (np.sin(a * 26 + d * 14) > .3), hexc('5ab4c4'), lit=False); s.fill(wall & (np.sin(a * 26 + d * 14) > .86), hexc('e8fbf8'), lit=False); s.fill(wall & (s.X > cx + 20) & (s.Y < cy + 4), hexc('ffd0a0'), .28, lit=False)
    s.fill(e(92, 18, 6) < 1, hexc('0e2a44'), lit=False); s.fill(e(70, 12.6, 8) < 1, hexc('0a1c34'), lit=False); s.fill((e(92, 18, 6) < 1) & (s.noise(12, 1, 2, seed=533) > .64) & (s.Y.astype(int) % 2 == 0), hexc('3a7a9a'), .7, lit=False)
    r = rnd(533)
    for i in range(17): t = i * 2.4; q = .9 * ((i + .6) / 17) ** .5; x, y = cx + 84 * q * np.cos(t), cy + 7 + 14 * q * np.sin(t); s.fill(s.poly([(x - 4, y - 1), (x + 4, y - 1), (x + 3, y + 1.4), (x - 3, y + 1.4)]), hexc('e8ecf0' if i % 2 else 'd86a4a'), lit=False); s.fill(s.rect(x - 1, y - 3.4, x + 1.6, y - 1), hexc('f8f4e8'), lit=False); s.glowfill(s.rect(x, y - 4, x + 1, y - 3), hexc('ffe08a'), 1.4)
    s.glowfill(s.disc(378, 22, 2.2), hexc('6ad8ff'), 2.0); s.fill(s.line([(381, 22), (408, 17)], 1), hexc('a8ecff'), .8, lit=False); s.lamps.append((378, 22, 26, hexc('6ad8ff'), .8)); heli(s, 62, 72, 1.25, '3a4468'); heli(s, 28, 30, .5, '4a4a68', 1); return s

def main():
    import main_kit
    os.makedirs(sys.argv[1], exist_ok=True); only = sys.argv[2:]
    for name, f in S5.items():
        if only and name not in only: continue
        main_kit.SWAP.clear(); f().finish(f'{sys.argv[1]}/{name}.png'); print('ok', name)

if __name__ == '__main__': main()
