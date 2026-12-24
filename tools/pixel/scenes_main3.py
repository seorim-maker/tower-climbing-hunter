# 본 게임 3챕터 장소 그림. 사용: python3 tools/pixel/scenes_main3.py <폴더> [이름 …]
# 서울의 낮·저녁·밤은 1막 색(sp·spd·spn) 그대로. 게이트 안은 'tide' 하나로 묶는다: 머리 위의 강(깊은 옥빛) + 누운 갈대(마른 금빛) + 짠 안개(흰빛)
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes import bare_tree, steam, door, railing
import kit
S3 = {}
def scene(f): S3[f.__name__] = f; return f

kit.TH['tide'] = dict(sky=[(0, '0e3c4a'), (24, '1f6470'), (46, '6faea4'), (70, 'dfe8d0')], glow=(205, 40, 'f0ffe8', .22), moon=None, stars=0,
                      cloud=('8ab8b0', 'e8f4ec'), haze='c4d8c8', amb=.94, ambc=(.96, 1.02, .98), lamp='f4ffd8', win='f0ffe0', sea=('123e48', '3a7c80', 'e4fff0'),
                      b1='8a8a70', b2='6a725e', b3='3e4a44', ground='b09a62', wall='a8a488', wall2='7e8272', floor='6e6a52', ceil='1f5a64', trim='d8b868')

LIN = dict(hair='15151b', coat='24507a', legs='16181f')                       # 린샤오: 청색·먹색 제복 코트
SU = dict(hair='1b1720', coat='6a2450', legs='2a1a28')                        # 쑤메이: 자주색 차이나칼라
YUAN = dict(hair='2a2022', coat='e8ecf2', legs='2a2a36')
HANJ = dict(hair='a8a8b0', coat='27345c', legs='1e2030')
BAEK = dict(hair='1c1c22', coat='2a2c36', legs='17181f')
JEO = dict(hair='20202a', coat='4a6a5a', legs='22262a')                       # 저우란
TANG = dict(hair='1c1a1e', coat='8a3040', legs='22222a')                      # 탕쥔: 붉은 머리띠
RYU = dict(hair='2a2428', coat='7a8a9a', legs='2a2e3a')                       # 류민
MIN = dict(hair='2e2428', coat='5a6070', legs='2a2c36')                       # 민서경

def pony(s, x, y, k, col='15151b', lean=1.0, ribbon=None):
    """높이 묶은 머리: fig 위에 덧그린다"""
    hx, hy = x - .8 * k * np.sign(lean), y - 9.3 * k
    s.fill(s.poly([(hx - .5 * k, hy), (hx + .6 * k, hy), (hx - 1.6 * k * lean, hy + 4.6 * k), (hx - 2.6 * k * lean, hy + 4.2 * k)]), hexc(col))
    if ribbon: s.fill(s.rect(hx - .6 * k, hy - .1 * k, hx + .7 * k, hy + .7 * k), hexc(ribbon), lit=False)

def lin(s, x, y, k, lean=1.0, **kw): fig(s, x, y, k, **LIN, **kw); pony(s, x, y, k, lean=lean); s.fill(s.line([(x + .4 * k, y - 6.6 * k), (x + 1.2 * k, y - 4.6 * k), (x + .5 * k, y - 3.4 * k)], 1), hexc('5ac0e0'), lit=False)
def yuan(s, x, y, k, lean=1.0, spear=True, **kw):
    fig(s, x, y, k, **YUAN, **kw); pony(s, x, y, k, '2a2022', lean, 'e83a3a')
    if spear: s.fill(s.line([(x + 2.6 * k, y), (x + 2.6 * k, y - 11.5 * k)], 1), hexc('c8b8a0')); s.fill(s.poly([(x + 2.1 * k, y - 11.5 * k), (x + 3.2 * k, y - 11.5 * k), (x + 2.7 * k, y - 13.4 * k)]), hexc('f4f8ff')); s.fill(s.rect(x + 2.7 * k, y - 11.2 * k, x + 4.2 * k, y - 10.2 * k), hexc('e83a3a'))
def tang(s, x, y, k, **kw): fig(s, x, y, k, **TANG, **kw); s.fill(s.rect(x - 1.4 * k, y - 8.7 * k, x + 1.4 * k, y - 8.2 * k), hexc('ff4a4a'), lit=False)
def jeo(s, x, y, k, shield=True):
    fig(s, x, y, k, **JEO)
    if shield: s.fill(s.poly([(x + 1.4 * k, y - 6.8 * k), (x + 4.6 * k, y - 6.8 * k), (x + 4.4 * k, y - 1.2 * k), (x + 3 * k, y - .1 * k), (x + 1.6 * k, y - 1.2 * k)]), hexc('7a98a0')); s.fill(s.rect(x + 2.7 * k, y - 6.2 * k, x + 3.3 * k, y - 1 * k), hexc('d8b868'))
def ryu(s, x, y, k): fig(s, x, y, k, **RYU); s.fill(s.rect(x - 2.2 * k, y - 6 * k, x + 2.2 * k, y - 2.6 * k), hexc('3a3e48')); s.glowfill(s.rect(x - 1.7 * k, y - 5.5 * k, x + 1.7 * k, y - 3.6 * k), hexc('8affc8'), .5)

def flag(s, x, y0, y1, kind, w=20, h=12):
    s.fill(s.rect(x, y0, x + 1.2, y1), hexc('e8e8ec')); X = s.X - x; wave = np.sin(X / 3.2) * 1.1
    m = (s.X > x + 1) & (s.X < x + 1 + w) & (s.Y > y0 + 1 + wave) & (s.Y < y0 + 1 + h + wave)
    if kind == 'kr':
        s.fill(m, hexc('fbfbfb'), lit=False); cx, cy = x + 1 + w / 2, y0 + 1 + h / 2
        c = np.hypot(s.X - cx, s.Y - cy - wave) < h * .27; s.fill(m & c & (s.Y - wave < cy), hexc('d83a44'), lit=False); s.fill(m & c & (s.Y - wave >= cy), hexc('2f5aa8'), lit=False)
        for dx, dy in ((-.33, -.3), (.33, -.3), (-.33, .3), (.33, .3)): s.fill(s.rect(cx + dx * w - 1, cy + dy * h - .8, cx + dx * w + 1.4, cy + dy * h + 1), hexc('24242a'), lit=False)
    else:
        s.fill(m, hexc('d8302c'), lit=False); s.fill(s.disc(x + 5, y0 + 5, 1.8), hexc('ffd84a'), lit=False); [s.fill(s.rect(x + 8 + i % 2, y0 + 2 + i * 2, x + 9 + i % 2, y0 + 3 + i * 2), hexc('ffd84a'), lit=False) for i in range(4)]

def sky_river(s, y1=34, seed=1, k=1.0):
    """머리 위를 거꾸로 흐르는 강. 물결은 밑면에서 반짝이고 배 그림자가 매달린다"""
    m = s.rect(0, 0, W, y1); edge = y1 + 2.4 * np.sin(s.X / 17 + seed) + 1.6 * np.sin(s.X / 6.1); m = s.Y < edge
    s.fill(m, s.vgrad([(0, hexc('0b3442')), (y1 * .55, hexc('1f6672')), (y1 + 3, hexc('7cc4b8'))]), lit=False)
    n = s.noise(40, 2, 3, seed=seed); s.fill(m & (n > .60), hexc('4a9c9c'), .55 * k, lit=False); s.fill(m & (n > .70) & (s.Y.astype(int) % 2 == 0), hexc('d8fff0'), .75 * k, lit=False)
    s.fill((np.abs(s.Y - edge) < 1.1), hexc('eefff4'), .9 * k, lit=False)
    r = rnd(seed + 5)
    for _ in range(int(16 * k)): x = r.uniform(4, W - 4); L = r.uniform(3, 11); s.fill(s.rect(x, y1 + 1, x + 1, y1 + L), hexc('d8f4ea'), .55, lit=False)
    for _ in range(5): x = r.uniform(20, W - 20); s.rgb += (np.exp(-((s.X - x - (s.Y - y1) * .3) / 13) ** 2) * (s.Y > y1) * np.clip(1 - (s.Y - y1) / 70, 0, 1))[..., None] * hexc('d8ffe8') * .16 * k

def reeds(s, y0, y1, n, seed=1, lean=7, cols=('c8a858', 'a88a44', 'e0c880', '8a7a48')):
    r = rnd(seed); xs = np.sort(r.uniform(-6, W + 6, n))
    for i, x in enumerate(xs):
        yb = r.uniform(y0, y1); h = r.uniform(8, 15) * (.6 + .7 * (yb - 60) / 42 if yb > 60 else .6); c = cols[i % 4]
        s.fill(s.line([(x, yb), (x + lean * .4, yb - h * .6), (x + lean, yb - h)], 1), hexc(c)); s.fill(s.rect(x + lean - 1, yb - h - 1, x + lean + 3, yb - h + 1), hexc('f0dcae'))

def boat(s, x, y, k=1.0, sail=True, col='6a4a34'):
    s.fill(s.poly([(x - 17 * k, y - 5 * k), (x + 17 * k, y - 5 * k), (x + 12 * k, y + 2 * k), (x - 12 * k, y + 2 * k)]), hexc(col)); s.fill(s.poly([(x - 17 * k, y - 5 * k), (x + 17 * k, y - 5 * k), (x + 16 * k, y - 3.4 * k), (x - 16 * k, y - 3.4 * k)]), hexc('a07a54'))
    if sail:
        s.fill(s.rect(x - .7 * k, y - 26 * k, x + .7 * k, y - 5 * k), hexc('5a4030')); s.fill(s.poly([(x + 1 * k, y - 25 * k), (x + 12 * k, y - 21 * k), (x + 13 * k, y - 9 * k), (x + 1 * k, y - 7 * k)]), hexc('d8ccae'))
        [s.fill(s.rect(x + 1 * k, y - (22 - i * 5) * k, x + 12.4 * k, y - (22 - i * 5) * k + .8), hexc('9a8a6a')) for i in range(3)]

def crablet(s, x, y, k=1.0, col='7a5a3a'):
    s.fill(((s.X - x) / (4.2 * k)) ** 2 + ((s.Y - y) / (2.4 * k)) ** 2 < 1, hexc(col)); s.fill(((s.X - x) / (3 * k)) ** 2 + ((s.Y - y + .7 * k) / (1.1 * k)) ** 2 < 1, hexc('a8845a'))
    for a in (-1, 1):
        s.fill(s.line([(x + a * 3.4 * k, y - .6 * k), (x + a * 5.6 * k, y - 2.8 * k)], 1), hexc(col)); s.fill(s.disc(x + a * 5.8 * k, y - 3.4 * k, 1.5 * k), hexc('c8784a')); [s.fill(s.line([(x + a * 3 * k, y + i * k), (x + a * 5.8 * k, y + (1.6 + i) * k)], 1), hexc(col)) for i in (0, 1)]
        s.fill(s.rect(x + a * 1.2 * k - .5, y - 2.8 * k, x + a * 1.2 * k + .6, y - 1.8 * k), hexc('17181f'), lit=False)

def waves4(s, cx, cy, w, col='7af4e0', k=1.0, knot=True, pw=1.0):
    """상하이 탑의 무늬: 물결 네 겹에 매듭 하나"""
    for j in range(4):
        yy = cy + (j - 1.5) * 3.0 * k; m = (np.abs(s.Y - yy - 1.1 * k * np.sin((s.X - cx) / (2.1 * k) + j * .8)) < .7 * max(1, k * .7)) & (np.abs(s.X - cx) < w)
        s.glowfill(m, hexc(col), .9 * pw)
    if knot: s.glowfill(np.abs(np.hypot(s.X - cx - w - 3.6 * k, s.Y - cy) - 2.6 * k) < .8 * k, hexc(col), pw); s.glowfill(s.disc(cx + w + 3.6 * k, cy, 1.0 * k), hexc('ffffff'), pw)

def fog(s, y0, y1, k=.7, seed=1, col='eef4ee'):
    n = s.noise(70, 9, 3, seed=seed); band = np.clip(1 - np.abs((s.Y - (y0 + y1) / 2) / ((y1 - y0) / 2)), 0, 1) ** .7
    a = np.clip(band * (n * 1.5 - .15), 0, 1) * k; s.rgb = s.rgb * (1 - a[..., None]) + hexc(col) * a[..., None]

def post(s, x, y0, y1, w=9, glow=0):
    s.fill(s.rect(x - w / 2, y0, x + w / 2, y1), hexc('9a988a')); s.fill(s.rect(x + w * .2, y0, x + w / 2, y1), hexc('74766c')); s.fill(s.rect(x - w / 2 - 1, y0 - 2, x + w / 2 + 1, y0 + 1), hexc('b4b2a2'))
    for y in np.arange(y0 + 5, y1 - 8, 13):
        for j in range(4): m = (np.abs(s.Y - (y + j * 1.9) - .7 * np.sin(s.X * 1.3 + j)) < .55) & (np.abs(s.X - x) < w * .34); (s.glowfill(m, hexc('8af4e4'), glow) if glow else s.fill(m, hexc('4e5450')))
        k = s.disc(x, y + 9.4, 1.3); s.glowfill(k, hexc('c8fff4'), glow) if glow else s.fill(k, hexc('4e5450'))

# ===== 서울 =====
@scene
def airbase():
    """활주로: 사십일 미터 융단, 먹색 전용기, 같은 높이의 두 나라 국기, 취재진"""
    s = Scene('sp', 301); s.sky(horizon=62, cloud_y=(12, 34)); s.skyline(62, 9, 301, .62, 'b2', .1); s.fill(s.rect(0, 62, W, H), s.vgrad([(62, hexc('b8bcbc')), (H, hexc('8c9294'))]))
    for i in range(-6, 7): s.fill(s.line([(VX + i * 26, 62), (VX + i * 96, H)]), hexc('a4a9aa'))
    s.fill(s.rect(8, 40, 92, 62), hexc('dfe6ea')); [s.fill(s.rect(x, 44, x + 9, 56), hexc('8ab0cc')) for x in range(12, 88, 12)]; s.fill(s.rect(6, 38, 94, 41), hexc('b4bcc4')); crowd(s, [(x, 57, .9) for x in (20, 32, 56)], seed=301)  # 유리 라운지
    # 먹색 전용기
    s.fill(((s.X - 300) / 104) ** 2 + ((s.Y - 40) / 13) ** 2 < 1, hexc('2c3444')); s.fill((((s.X - 300) / 104) ** 2 + ((s.Y - 40) / 13) ** 2 < 1) & (s.Y > 44), hexc('1e2430')); s.fill(s.poly([(372, 34), (404, 6), (410, 6), (410, 40)]), hexc('2c3444')); s.fill(s.poly([(386, 22), (401, 9), (408, 9), (404, 22)]), hexc('3a9ac0'), .8)
    s.fill(s.poly([(290, 46), (344, 46), (396, 64), (376, 66)]), hexc('3a4458')); s.fill((np.abs(s.Y - 42 - 1.2 * np.sin(s.X / 9)) < .9) & (s.X > 214) & (s.X < 384), hexc('5ac0e0')); [s.fill(s.rect(x, 34, x + 4, 38), hexc('a8d4ec')) for x in range(246, 370, 10)]; s.fill(s.poly([(204, 34), (214, 32), (216, 38), (202, 40)]), hexc('8ab8d4'))
    s.fill(s.rect(222, 31, 236, 50), hexc('12161e')); s.fill(s.poly([(221, 50), (237, 50), (228, 74), (206, 74)]), hexc('c4ccd4')); [s.fill(s.poly([(221 - i * 2.5, 50 + i * 4), (237 - i * 1.5, 50 + i * 4), (237 - i * 1.5, 51.4 + i * 4), (221 - i * 2.5, 51.4 + i * 4)]), hexc('8a94a0')) for i in range(6)]
    for x in (312, 330): s.fill(s.rect(x, 52, x + 2, 66), hexc('6a7280')); s.fill(s.disc(x + 1, 67, 3), hexc('17181f'))
    s.fill(s.poly([(204, 74), (230, 74), (152, H), (70, H)]), hexc('b02c3a')); s.fill(s.poly([(204, 74), (207, 74), (80, H), (70, H)]) | s.poly([(227, 74), (230, 74), (152, H), (143, H)]), hexc('d8b060'))
    flag(s, 142, 26, 78, 'kr', 24, 14); flag(s, 178, 26, 78, 'cn', 24, 14)
    lin(s, 200, 86, 2.5, lean=-1.2); fig(s, 178, 88, 2.8, **BAEK); s.fill(s.line([(183, 73), (194, 72)], 2), hexc('e6c6ac')); fig(s, 142, 95, 2.6, **HANJ); fig(s, 100, 92, 2.4, **MIN); s.fill(s.line([(100, 78), (104, 84)], 1), hexc('eef2f6'))
    crowd(s, [(x, 94 + (x * 5) % 6, 2.1) for x in (292, 306, 320, 336, 350, 366, 382, 398)], seed=302); [s.fill(s.rect(x - 1, 76, x + 5, 80), hexc('22242c')) for x in (296, 324, 354, 386)]; s.glowfill(s.disc(328, 77, 1.6), hexc('ffffff'), 1.4); s.glowfill(s.disc(390, 78, 1.4), hexc('ffffff'), 1.4)
    fig(s, 28, 96, 2.8, **TAE); fig(s, 56, 97, 2.9, **HAN); return s

@scene
def motorcade():
    """방탄차 안: 마주 보는 뒷자리, 열리지 않는 창문 너머로 지나가는 강과 흰 탑"""
    s = Scene('sp', 303); s.t = dict(s.t, amb=.9); s.fill(np.ones((H, W), bool), hexc('2a2c34'))
    glass_wall(s, 104, 12, 306, 52, n=2, tower_x=172, seed=303, frame='1c1e26', horizon=40)
    s.fill(s.rect(104, 44, 306, 52), hexc('8a9296')); [s.fill(s.rect(x, 47, x + 10, 48.4), hexc('f0f0e8')) for x in range(108, 300, 20)]; s.fill(s.rect(212, 36, 258, 46), hexc('1c1e26')); s.fill(s.poly([(220, 36), (226, 30), (246, 30), (252, 36)]), hexc('1c1e26')); s.fill(s.poly([(224, 36), (228, 31.6), (244, 31.6), (248, 36)]), hexc('6a8aa4')); [s.fill(s.disc(x, 46, 3), hexc('0e0f14')) for x in (222, 248)]  # 옆 차선의 경호차
    for a, x0 in ((1, 0), (-1, W)):  # 앞뒤 창
        s.fill(s.poly([(x0, 8), (x0 + a * 88, 13), (x0 + a * 88, 50), (x0, 56)]), hexc('16181f')); s.fill(s.poly([(x0, 11), (x0 + a * 84, 16), (x0 + a * 84, 47), (x0, 53)]), hexc('a8c8dc')); s.fill(s.poly([(x0, 38), (x0 + a * 84, 38), (x0 + a * 84, 47), (x0, 53)]), hexc('6f9cb4')); s.fill(s.poly([(x0 + a * 20, 12), (x0 + a * 30, 13), (x0 + a * 8, 52), (x0, 52)]), hexc('ffffff'), .22, lit=False)
    s.fill(s.rect(0, 0, W, 10), hexc('3a3c46')); s.glowfill(s.rect(180, 4, 230, 6), hexc('ffeccc'), .9); s.lamps.append((205, 8, 90, hexc('ffeacc'), .3))
    s.fill(s.rect(0, 88, W, H), hexc('22242c'))
    for a, x0 in ((1, 0), (-1, W)):  # 마주 보는 좌석
        s.fill(s.poly([(x0, 48), (x0 + a * 96, 50), (x0 + a * 116, 88), (x0 + a * 128, 98), (x0, 98)]), hexc('6a4a3a')); s.fill(s.poly([(x0, 48), (x0 + a * 96, 50), (x0 + a * 97, 54), (x0, 52)]), hexc('8e6a54')); s.fill(s.poly([(x0 + a * 60, 80), (x0 + a * 124, 80), (x0 + a * 130, 92), (x0 + a * 60, 92)]), hexc('80604c')); [s.fill(s.line([(x0 + a * (24 + i * 24), 51), (x0 + a * (28 + i * 26), 80)]), hexc('523628')) for i in range(4)]
    s.fill(s.rect(186, 78, 226, 81), hexc('b8924a')); s.fill(s.rect(202, 81, 210, 92), hexc('4a3a30')); s.fill(s.rect(194, 74, 197, 78), hexc('f4f0ea')); s.fill(s.rect(212, 74, 215, 78), hexc('f4f0ea'))
    fig(s, 52, 92, 3.5, **TAE); fig(s, 100, 92, 3.5, **HAN); lin(s, 318, 92, 3.5, lean=-1); fig(s, 366, 92, 3.4, **SU); s.fill(s.disc(332, 70, 1.8), hexc('6ad0a0')); return s

@scene
def tea_room():
    """11층 접견실: 창밖 정면에 탑, 비단 바둑판, 김 오르는 찻주전자"""
    s = Scene('sp', 305); s.t = dict(s.t, wall='e8dfd0', wall2='cdbfa8', floor='9a7452', ceil='f2ece0', trim='6a4a34'); s.room(bx0=84, bx1=326, by0=6, by1=60, windows=0, floor_kind='planks')
    glass_wall(s, 122, 12, 290, 50, n=4, tower_x=206, seed=305, frame='6a4a34', horizon=40); s.fill(s.rect(118, 50, 294, 54), hexc('8a6444'))
    s.fill(s.rect(94, 14, 112, 50), hexc('f6f0e2')); s.fill(s.line([(98, 44), (103, 30), (101, 22), (107, 17)], 1), hexc('4a4a44')); [s.fill(s.disc(x, y, 1.2), hexc('e87a8a')) for x, y in ((103, 29), (100, 24), (107, 18), (105, 33))]; s.fill(s.rect(300, 18, 318, 46), hexc('8a6444')); [s.fill(s.rect(302, y, 316, y + 7), hexc(c)) for y, c in ((20, 'd8e4e0'), (29, 'b8c8d8'), (38, 'e8d8c0'))]
    s.fill(s.poly([(134, 72), (278, 72), (296, 88), (116, 88)]), hexc('7a5238')); s.fill(s.poly([(134, 72), (278, 72), (279, 74), (133, 74)]), hexc('b07c50')); s.fill(s.rect(120, 88, 128, 98) | s.rect(284, 88, 292, 98), hexc('5a3a28'))
    s.fill(s.poly([(176, 72), (240, 72), (248, 86), (168, 86)]), hexc('ecd8a4')); [s.fill(s.line([(178 + i * 7.6, 72.6), (170.5 + i * 9.4, 85.6)]), hexc('8a6a3a')) for i in range(9)]; [s.fill(s.rect(174 - i * 1.6, 74 + i * 3, 242 + i * 1.6, 74.8 + i * 3), hexc('8a6a3a')) for i in range(4)]
    r = rnd(305)
    for i in range(20): s.fill(s.disc(180 + r.integers(0, 8) * 7.8, 75 + r.integers(0, 4) * 3, 1.7), hexc('22342c' if i % 2 else 'f2f6ee'), lit=False)
    s.fill(s.disc(146, 80, 5), hexc('3e6a5a')); s.fill(s.disc(268, 80, 5), hexc('3e6a5a')); s.fill(s.disc(146, 79, 3.4), hexc('17201c')); s.fill(s.disc(268, 79, 3.4), hexc('f2f6ee'))
    s.fill(s.disc(256, 73, 4), hexc('8a4a34')); s.fill(s.rect(259, 71, 264, 72.4), hexc('8a4a34')); steam(s, 256, 66, 3); wisp(s, 256, 66, 14)
    fig(s, 104, 92, 3.2, **HAN); lin(s, 308, 92, 3.2, lean=-1); s.fill(s.disc(298, 70, 1.8), hexc('6ad0a0'), lit=False); return s

@scene
def banquet():
    """91층 만찬장: 둥근 탁자들, 얼음으로 깎은 똑같은 높이의 탑 두 개, 창밖의 밤과 진짜 탑"""
    s = Scene('spn', 307); s.t = dict(s.t, wall='5a4634', wall2='453628', floor='6a2c34', ceil='2a2024', trim='d8b060', amb=.74, ambc=(1.02, .96, .92)); s.fill(np.ones((H, W), bool), hexc('453628'))
    glass_wall(s, 30, 8, 380, 50, n=7, tower_x=206, seed=307, frame='b8924a', horizon=40, night=True); s.fill(s.rect(0, 50, W, 56), hexc('8a6a3c')); s.fill(s.rect(0, 56, W, H), hexc('6a2c34')); s.fill(s.rect(0, 56, W, H) & (((s.X * .4 + s.Y * 1.7).astype(int) % 19) == 0), hexc('8a4048')); s.fill(s.rect(0, 0, W, 8), hexc('2a2024'))
    for x in (70, 205, 340): [s.glowfill(s.disc(x + dx, 9 + abs(dx) * -.12 + 4, 1.4), hexc('ffe8b0'), 1.2) for dx in range(-18, 19, 6)]; s.fill(s.rect(x - 20, 10, x + 20, 11), hexc('d8b060')); s.lamps.append((x, 14, 86, hexc('ffe0a8'), .7))
    for x in (186, 226):  # 얼음 탑 둘
        s.fill(s.rect(x - 9, 62, x + 9, 72), hexc('f4f0e8')); s.fill(s.poly([(x - 4.6, 62), (x - 3.2, 26), (x + 3.2, 26), (x + 4.6, 62)]), hexc('bfe4f8'), lit=False); s.fill(s.poly([(x + 1, 62), (x + .8, 26), (x + 3.2, 26), (x + 4.6, 62)]), hexc('8ac0e4'), lit=False); [s.fill(s.rect(x - 3, y, x + 2, y + .8), hexc('ffffff'), lit=False) for y in range(30, 60, 6)]
    for x, y, k in ((54, 72, 1.0), (118, 68, .85), (296, 68, .85), (358, 72, 1.0), (96, 90, 1.35), (314, 90, 1.35)):
        s.fill(((s.X - x) / (24 * k)) ** 2 + ((s.Y - y) / (4.4 * k)) ** 2 < 1, hexc('f6f2ea')); s.fill((np.abs(s.X - x) < 23 * k) & (s.Y > y) & (s.Y < y + 7 * k) & (((s.X - x) / (24 * k)) ** 2 < 1), hexc('d8d0c4')); [s.fill(s.disc(x + dx * k, y - .5, 1.6 * k), hexc('c8d4e0')) for dx in (-14, 0, 14)]; s.glowfill(s.disc(x, y - 4 * k, 1.2 * k), hexc('ffe4a0'), .9)
        crowd(s, [(x + dx * k, y + 1, 1.5 * k) for dx in (-28, 28)], cols=('23242e', '2a3448', '5a2430', '3a3a44', '6a5a7a'), seed=int(x))
    lin(s, 254, 88, 2.6); fig(s, 268, 88, 2.5, hair='8a8a90', coat='23242e'); fig(s, 388, 84, 2.4, **SU); fig(s, 160, 90, 2.7, **TAE); fig(s, 182, 92, 2.8, **HAN); s.fill(s.rect(2, 20, 16, 88), hexc('b8a078')); s.fill(s.rect(12, 20, 16, 88), hexc('8a7450')); fig(s, 24, 86, 2.3, hair='c8c8cc', coat='6a5a44', skin='7a5440'); return s

@scene
def hq_roof():
    """밤 아홉 시 반의 옥상: 매트, 창끝의 하얀 불 한 점, 구명줄 상자, 강 건너 탑"""
    s = Scene('spn', 309); s.sky(horizon=60, cloud_y=(10, 26)); s.skyline(60, 20, 309, .35, 'b2', .15, wins=110); tower(s, 296, 15, base=60); cloud_cap(s, 296, 20); river(s, 60, 66); s.fill(s.rect(0, 66, W, H), hexc('3c4052')); s.fill(s.rect(0, 66, W, H) & ((s.Y.astype(int) % 9) == 0), hexc('343848'))
    s.fill(s.rect(0, 62, W, 64), hexc('8a92b0')); [s.fill(s.rect(x, 62, x + 1.4, 74), hexc('6a7290')) for x in range(6, W, 20)]; s.fill(s.rect(0, 72, W, 74), hexc('5a6078'))
    s.fill(s.poly([(142, 80), (262, 80), (278, 95), (126, 95)]), hexc('3a6a8a')); s.fill(s.poly([(142, 80), (262, 80), (263, 82), (140, 82)]), hexc('5a8aaa')); s.fill(s.line([(202, 80), (202, 95)]), hexc('2c5270'))
    s.fill(s.rect(326, 48, 372, 88), hexc('5a6078')); s.fill(s.rect(338, 56, 358, 88), hexc('2a2e40')); s.glowfill(s.rect(344, 50, 352, 53), hexc('ffe0a0'), 1.2); s.lamps.append((348, 56, 60, hexc('ffd890'), .8))
    s.fill(s.rect(286, 80, 322, 82), hexc('c8ccd4')); s.fill(s.rect(289, 82, 291, 96) | s.rect(317, 82, 319, 96), hexc('8a92a0')); s.fill(s.poly([(292, 77), (306, 76), (308, 80), (293, 80)]), hexc('f4f0e0')); s.fill(s.rect(36, 82, 66, 96), hexc('e87a3a')); s.fill(s.rect(36, 82, 66, 85), hexc('ffa868')); [s.fill(np.abs(np.hypot(s.X - x, s.Y - 81) - 4) < 1, hexc('f4f0e0')) for x in (44, 52, 60)]  # 물때표, 구명줄 상자
    yuan(s, 212, 92, 2.9); tx, ty = 212 + 2.7 * 2.9, 92 - 14.2 * 2.9; s.glowfill(s.disc(tx, ty, 2.4), hexc('ffffff'), 1.8); s.lamps.append((tx, ty, 66, hexc('f4f8ff'), 1.0)); s.fill(s.rect(202, 74, 208, 81), hexc('fdfaf2'))
    fig(s, 306, 94, 2.7, hair='2a2428', coat='c8a83a', legs='2a2e3a'); s.fill(s.rect(301, 76, 311, 78), hexc('e8ff6a'), lit=False); fig(s, 150, 95, 2.9, **TAE); return s

@scene
def hotel_garden():
    """호텔 뒷정원의 밤: 돌등과 연못, 가방을 건네는 두 사람, 소나무 가지 위의 흰 머리"""
    s = Scene('spn', 311); s.sky(horizon=54, cloud_y=(8, 22)); s.skyline(54, 22, 311, .3, 'b2', .1, wins=60); s.fill(s.rect(232, 6, 330, 58), hexc('3a4058')); [s.glowfill(s.rect(x, y, x + 5, y + 5), hexc('ffd890'), .45) for x in range(238, 326, 11) for y in range(10, 52, 9) if (x * 7 + y * 3) % 5 < 2]
    s.fill(s.rect(0, 54, W, H), hexc('26332e')); s.fill(s.rect(0, 52, W, 60) & (s.noise(12, 6, 2, seed=311) > .4), hexc('1c2a26'))
    s.fill(((s.X - 212) / 122) ** 2 + ((s.Y - 86) / 14) ** 2 < 1, hexc('8a8c84')); pm = ((s.X - 212) / 116) ** 2 + ((s.Y - 86) / 12) ** 2 < 1; s.fill(pm, s.vgrad([(74, hexc('2a3a60')), (98, hexc('101a34'))]), lit=False); s.fill(pm & (s.noise(16, 1, 2, seed=312) > .64), hexc('6a7ab0'), .5, lit=False)
    for x, y, c in ((176, 88, 'f07a4a'), (206, 92, 'ffffff'), (234, 86, 'f0a04a')): s.fill(((s.X - x) / 5) ** 2 + ((s.Y - y) / 1.7) ** 2 < 1, hexc(c), lit=False); s.fill(s.poly([(x - 5, y), (x - 9, y - 2), (x - 9, y + 2)]), hexc(c), lit=False)
    for x, y in ((128, 74), (308, 76)): s.fill(s.rect(x - 2, y - 8, x + 2, y + 4), hexc('9a9c94')); s.fill(s.rect(x - 6, y - 17, x + 6, y - 8), hexc('8a8c84')); s.glowfill(s.rect(x - 3, y - 15, x + 3, y - 10), hexc('ffcf7a'), 1.4); s.fill(s.poly([(x - 9, y - 17), (x, y - 23), (x + 9, y - 17)]), hexc('6a6c66')); s.lamps.append((x, y - 12, 52, hexc('ffca78'), 1.0)); s.glowfill(pm & (np.abs(s.X - x * .8 - 43) < 2) & (s.Y.astype(int) % 2 == 0), hexc('ffcf7a'), .5)
    for bx in (56,):  # 소나무
        s.fill(s.poly([(bx - 6, H), (bx + 5, H), (bx + 3, 66), (bx + 12, 40), (bx + 6, 14), (bx, 14), (bx + 3, 40), (bx - 5, 66)]), hexc('4a3428')); s.fill(s.poly([(bx + 6, 46), (bx + 96, 34), (bx + 96, 37), (bx + 8, 52)]), hexc('4a3428'))
        for x, y, w in ((bx - 26, 22, 30), (bx + 18, 12, 40), (bx + 60, 18, 30), (bx - 30, 44, 24), (bx + 104, 31, 20)): s.fill(((s.X - x) / w) ** 2 + ((s.Y - y) / 7) ** 2 < 1, hexc('1e3c30')); s.fill(((s.X - x) / (w * .8)) ** 2 + ((s.Y - y + 2.4) / 3.6) ** 2 < 1, hexc('325a44'))
    fig(s, 120, 48, 2.3, **HAN); s.fill(s.rect(117, 44, 119, 51) | s.rect(121, 44, 123, 51), hexc('17181f'))
    fig(s, 250, 74, 2.2, hair='3a3a40', coat='8a8a76', legs='3a3a44'); fig(s, 270, 74, 2.3, hair='30303a', coat='5a72a4', legs='2e3246'); s.lamps.append((260, 58, 44, hexc('ffdca0'), .9)); s.fill(s.rect(255, 64, 263, 70), hexc('5a4030')); s.fill(s.rect(258, 66, 260, 68), hexc('c89a4a'), lit=False); return s

@scene
def sandbar():
    """한강 하류 모래섬: 세로로 선 물웅덩이, 떠 있는 드론, 강둑의 돗자리와 노란 선"""
    s = Scene('sp', 313); s.sky(horizon=54, cloud_y=(8, 28)); s.skyline(54, 6, 313, .7, 'b2', 0); river(s, 54, 72, .7)
    s.fill(s.rect(0, 68, W, H) & (s.Y > 74 - 5 * np.sin((s.X - 60) / 74)), hexc('d8c49a')); s.fill(s.rect(0, 80, W, H) & (s.noise(20, 2, 2, seed=313) > .62), hexc('c0a878'))
    reeds(s, 72, 84, 60, 313, lean=5); s.fill(s.poly([(0, 64), (112, 70), (120, 80), (0, 92)]), hexc('8aa86a'))
    crowd(s, [(6 + i * 9, 72 + (i * 5) % 9, 1.0) for i in range(12)], seed=314); [s.fill(s.rect(x, y, x + 9, y + 2), hexc(c)) for x, y, c in ((10, 80, 'e87a6a'), (32, 78, '6a9ad0'), (56, 82, 'f0d060'), (80, 79, 'e8e8f0'))]; s.fill(s.line([(0, 95), (124, 83)], 2), hexc('ffd84a'), lit=False)
    cx, cy = 236, 56; m = ((s.X - cx) / 17) ** 2 + ((s.Y - cy) / 27) ** 2 < 1; s.fill(((s.X - cx) / 20) ** 2 + ((s.Y - cy) / 30) ** 2 < 1, hexc('eafff4'), .75, lit=False); s.fill(m, s.vgrad([(28, hexc('0e4452')), (84, hexc('4a9c98'))]), lit=False); s.fill(m & (s.noise(3, 16, 2, seed=315) > .58), hexc('c8fff0'), .7, lit=False); s.glowfill(np.abs(np.sqrt(((s.X - cx) / 17) ** 2 + ((s.Y - cy) / 27) ** 2) - 1) < .06, hexc('d8fff0'), .8); s.fill(((s.X - cx) / 24) ** 2 + ((s.Y - 85) / 3) ** 2 < 1, hexc('6fa8a0'), .8)
    r = rnd(316)
    for _ in range(22): x, y = r.uniform(130, 400), r.uniform(6, 40); s.fill(s.rect(x - 3, y, x + 3, y + 1), hexc('4a5260')); s.fill(s.rect(x - 1, y, x + 1.4, y + 2.4), hexc('2a2e38')); s.glowfill(s.rect(x, y + 1.4, x + 1, y + 2.4), hexc('ff4a4a'), .9)
    s.fill(s.rect(338, 24, 400, 58), hexc('22262e')); s.glowfill(s.rect(341, 27, 397, 55), hexc('6aa8c8'), .4); s.fill(s.rect(368.4, 27, 369.4, 55), hexc('ffffff')); s.fill(s.rect(345, 30, 364, 37), hexc('f4f4f4'), lit=False); s.fill(s.rect(374, 30, 393, 37), hexc('d8302c'), lit=False); [s.fill(s.rect(x, 41 + j * 4, x + 14, 42.6 + j * 4), hexc('ffffff'), lit=False) for x in (346, 375) for j in range(3)]; s.fill(s.rect(346, 58, 349, 86) | s.rect(389, 58, 392, 86), hexc('5a6270'))
    fig(s, 160, 94, 2.6, **TAE); fig(s, 178, 95, 2.7, **HAN); yuan(s, 196, 94, 2.5); lin(s, 274, 94, 2.7, lean=-1); jeo(s, 292, 94, 2.6); tang(s, 316, 94, 2.5); ryu(s, 334, 94, 2.3); return s

# ===== 게이트 안: 머리 위의 강 =====
@scene
def tide_reeds():
    """거꾸로 흐르는 나루: 하늘의 강, 한쪽으로 누운 갈대밭, 사공 없는 나룻배, 참게 떼"""
    s = Scene('tide', 317); s.sky(horizon=60, clouds=False); sky_river(s, 30, 317); s.fill(s.rect(0, 56, W, 66), s.vgrad([(56, hexc('9ac8bc')), (66, hexc('5a9a98'))]), lit=False); s.fill(s.rect(0, 56, W, 66) & (s.noise(16, 1, 2, seed=318) > .6), hexc('eafff0'), .7, lit=False)
    for x, y, k in ((60, 60, .62), (132, 59, .5), (262, 60, .66), (340, 59, .52)): boat(s, x, y, k)
    s.fill(s.rect(0, 65, W, H), s.vgrad([(65, hexc('c0a868')), (H, hexc('7e7040'))])); chan = np.abs(s.X - 205 - (s.Y - 65) * .2) < 14 + (s.Y - 65) * 1.0; s.fill(chan & (s.Y > 65), s.vgrad([(65, hexc('6aa8a0')), (H, hexc('2e6a6c'))]), lit=False); s.fill(chan & (s.Y > 65) & (s.noise(14, 1, 2, seed=319) > .62), hexc('dffff0'), .6, lit=False)
    reeds(s, 68, 84, 150, 317, lean=8)
    for x, y, k in ((150, 74, .9), (166, 80, 1.1), (130, 82, 1.1), (112, 76, .9), (258, 76, .9), (276, 82, 1.1), (300, 77, .9), (324, 84, 1.2), (142, 90, 1.4), (290, 92, 1.4)): crablet(s, x, y, k)
    reeds(s, 94, 104, 46, 320, lean=9)
    fig(s, 40, 94, 2.7, **TAE); fig(s, 62, 95, 2.8, **HAN); yuan(s, 88, 93, 2.6); lin(s, 372, 94, 2.7, lean=-1); tang(s, 346, 93, 2.5, arm='up'); jeo(s, 392, 95, 2.4, shield=False)
    r = rnd(321); [s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('ff5a5a'), 1.0) for x, y in zip(r.uniform(90, 330, 14), r.uniform(34, 52, 14))]; return s

@scene
def tide_ferry():
    """안개 속의 나룻배: 방패를 짚은 방패술사, 뱃머리의 기록기, 물속에서 올라온 집게"""
    s = Scene('tide', 323); s.sky(horizon=60, clouds=False); sky_river(s, 20, 323, .7); s.fill(s.rect(0, 58, W, H), s.vgrad([(58, hexc('a4c8c0')), (H, hexc('2a5e64'))]), lit=False); s.fill(s.rect(0, 62, W, H) & (s.noise(22, 1, 2, seed=324) > .6), hexc('dff8ec'), .55, lit=False)
    fog(s, 14, 82, 1.1, 325); boat(s, 330, 52, .5, col='8a8a7a'); fog(s, 30, 74, .7, 326)
    s.fill(s.poly([(84, 78), (330, 76), (354, 66), (346, 84), (312, 96), (112, 97), (74, 82)]), hexc('5e4230')); s.fill(s.poly([(84, 78), (330, 76), (354, 66), (351, 71), (330, 80), (86, 82)]), hexc('a07a54')); [s.fill(s.line([(96, 84 + i * 4), (328, 82 + i * 4)]), hexc('4a3224')) for i in range(3)]
    s.fill(s.rect(196, 14, 199, 78), hexc('5a4030')); s.fill(s.poly([(200, 16), (238, 24), (240, 56), (200, 64)]), hexc('d8ccae'), .92); [s.fill(s.rect(200, y, 239, y + 1), hexc('9a8a6a')) for y in (27, 38, 49)]
    for x, a in ((66, 1), (92, 1)): s.fill(s.line([(x, 100), (x + 6 * a, 82)], 4), hexc('7a5a3a')); s.fill(s.poly([(x + 2 * a, 84), (x + 2 * a, 68), (x + 8 * a, 62), (x + 8 * a, 74), (x + 12 * a, 66), (x + 14 * a, 74), (x + 10 * a, 86)]), hexc('b8784a')); s.fill(s.poly([(x + 3 * a, 80), (x + 3 * a, 70), (x + 6 * a, 66), (x + 6 * a, 78)]), hexc('d89a64'))
    jeo(s, 128, 82, 2.8); fig(s, 262, 81, 2.8, **TAE); ryu(s, 306, 81, 2.4); s.fill(s.line([(262, 64), (306, 64)], 1), hexc('ff9a4a')); s.fill(s.rect(300, 60, 312, 66), hexc('7a90a8'), .9)
    for x in (62, 232, 362): s.fill(np.abs(np.hypot((s.X - x) / 16, (s.Y - 98) / 2.2) - 1) < .16, hexc('f0fff4'), .7, lit=False)
    return s

@scene
def tide_fog():
    """물 위에 뜬 갈대 섬: 삿갓 밑에 얼굴이 없는 물의 사공들, 접혀서 갇힌 자리"""
    s = Scene('tide', 327); s.sky(horizon=60, clouds=False); sky_river(s, 18, 327, .7); s.fill(s.rect(0, 58, W, H), s.vgrad([(58, hexc('a8ccc2')), (H, hexc('2a5e64'))]), lit=False); s.fill(s.rect(0, 62, W, H) & (s.noise(22, 1, 2, seed=328) > .6), hexc('dff8ec'), .55, lit=False); fog(s, 12, 84, 1.05, 329)
    def boatman(x, y, k, boxed=False):
        s.fill(s.poly([(x - 5 * k, y), (x - 3.4 * k, y - 14 * k), (x + 3.4 * k, y - 14 * k), (x + 5 * k, y)]), s.vgrad([(y - 14 * k, hexc('8ad0cc')), (y, hexc('2e7c84'))]), .92, lit=False); s.fill(s.poly([(x - 1 * k, y), (x - .6 * k, y - 13 * k), (x + 1.4 * k, y - 13 * k), (x + 2 * k, y)]), hexc('dffff4'), .5, lit=False)
        s.fill(s.disc(x, y - 16 * k, 2.6 * k), hexc('123c46'), lit=False); s.fill(s.poly([(x - 7 * k, y - 16.4 * k), (x, y - 22 * k), (x + 7 * k, y - 16.4 * k)]), hexc('b89a58')); s.fill(s.poly([(x, y - 22 * k), (x + 7 * k, y - 16.4 * k), (x + 2 * k, y - 16.4 * k)]), hexc('8a7240')); s.fill(s.line([(x + 5 * k, y - 1), (x - 9 * k, y - 20 * k)], 1), hexc('6a4a34'))
        if boxed:
            for a in (0, 1): d = a * 5 * k; s.fill(s.rect(x - 9 * k + d, y - 25 * k - d * .5, x + 7 * k + d, y - 24.2 * k - d * .5) | s.rect(x - 9 * k + d, y + 1 - d * .5, x + 7 * k + d, y + 2 - d * .5) | s.rect(x - 9 * k + d, y - 25 * k - d * .5, x - 8.2 * k + d, y + 2 - d * .5) | s.rect(x + 6.2 * k + d, y - 25 * k - d * .5, x + 7 * k + d, y + 2 - d * .5), hexc('5ac8f0'), .95, lit=False)
    boatman(40, 74, 1.5, True); boatman(94, 68, 1.25, True); boatman(320, 68, 1.25, True); boatman(376, 74, 1.5, True); boatman(262, 70, 1.6)
    s.fill(((s.X - 200) / 104) ** 2 + ((s.Y - 94) / 11) ** 2 < 1, hexc('8a7848')); s.fill(((s.X - 200) / 100) ** 2 + ((s.Y - 92) / 8.6) ** 2 < 1, hexc('b89e60')); reeds(s, 88, 101, 34, 331, lean=8)
    lin(s, 214, 93, 2.9, arm='out'); fig(s, 172, 95, 2.9, **HAN); yuan(s, 140, 93, 2.6); tang(s, 246, 95, 2.6); return s

@scene
def tide_dock():
    """물에 잠긴 나루터: 돌계단, 배를 매던 기둥 여섯, 기둥마다 물결 네 겹에 매듭 하나"""
    s = Scene('tide', 333); s.sky(horizon=58, clouds=False); sky_river(s, 22, 333, .9); s.fill(s.rect(0, 56, W, H), s.vgrad([(56, hexc('8abcb0')), (H, hexc('255a60'))]), lit=False); s.fill(s.rect(0, 60, W, H) & (s.noise(20, 1, 2, seed=334) > .6), hexc('dff8ec'), .55, lit=False); fog(s, 26, 72, .7, 335)
    s.glowfill(((s.X - 205) / 26) ** 2 + ((s.Y - 70) / 4) ** 2 < 1, hexc('f4ffc0'), .7); s.lamps.append((205, 68, 60, hexc('f0ffc8'), .6))
    for x in (24, 86, 142): post(s, x, 18 + (142 - x) * -.06 + 6, 84, 11 - (x > 100) * 2)
    for x in (268, 324, 386): post(s, x, 18 + (x - 268) * -.06 + 6, 84, 9 + (x > 300) * 2)
    for i in range(5): y = 78 + i * 5; w = 74 + i * 26; s.fill(s.rect(205 - w, y, 205 + w, y + 5), hexc(['a8a694', '98968a', 'a8a694', '98968a', 'b0ae9c'][i])); s.fill(s.rect(205 - w, y, 205 + w, y + 1.2), hexc('d0cebc')); s.fill(s.rect(205 - w, y + 1, 205 + w, y + 5) & (s.noise(7, 3, 2, seed=340 + i) > .66), hexc('6a7a5a'), .7)
    lin(s, 252, 90, 2.7, lean=-1); fig(s, 178, 92, 2.8, **HAN); tang(s, 300, 92, 2.4); yuan(s, 128, 92, 2.5); return s

@scene
def tide_shell():
    """집 세 채만 한 참게가 일어선다: 등딱지에 켜진 물결 네 겹과 매듭, 쏟아지는 물"""
    s = Scene('tide', 341); s.t = dict(s.t, amb=.8); s.sky(horizon=58, clouds=False); sky_river(s, 16, 341, 1.0); s.fill(s.rect(0, 62, W, H), s.vgrad([(62, hexc('6fa89e')), (H, hexc('204e56'))]), lit=False); s.fill(s.rect(0, 62, W, H) & (s.noise(20, 1, 2, seed=342) > .6), hexc('dff8ec'), .6, lit=False); fog(s, 30, 70, .5, 343)
    for a in (-1, 1):
        for i, (dx, dy) in enumerate(((112, 78), (128, 70), (138, 60))): s.fill(s.line([(205 + a * 66, 50 + i * 3), (205 + a * (dx - 12), 42 + i * 6), (205 + a * dx, dy + 8)], 5), hexc('6a4c30')); s.fill(s.line([(205 + a * 66, 49 + i * 3), (205 + a * (dx - 12), 41 + i * 6)], 1), hexc('9a7448'))
    s.fill(s.line([(148, 46), (106, 40), (92, 24)], 9), hexc('7a5836')); s.fill(s.poly([(78, 30), (70, 8), (84, -6), (92, 12), (100, -4), (108, 14), (102, 32)]), hexc('b8784a')); s.fill(s.poly([(80, 26), (74, 9), (84, 0), (88, 18)]), hexc('dc9c66'))  # 큰 집게
    s.fill(s.line([(262, 46), (296, 44), (306, 34)], 7), hexc('7a5836')); s.fill(s.poly([(296, 38), (292, 22), (302, 14), (306, 26), (313, 17), (318, 30), (312, 40)]), hexc('b8784a')); s.fill(s.poly([(298, 34), (296, 23), (302, 18), (304, 30)]), hexc('dc9c66'))
    sh = ((s.X - 205) / 74) ** 2 + ((s.Y - 46) / 27) ** 2 < 1; s.fill(sh, hexc('6e5434')); s.fill(((s.X - 203) / 68) ** 2 + ((s.Y - 42) / 22) ** 2 < 1, hexc('8e6e44')); s.fill(((s.X - 200) / 52) ** 2 + ((s.Y - 34) / 11) ** 2 < 1, hexc('a88656')); s.fill(sh & (s.noise(5, 4, 2, seed=344) > .68), hexc('5a6a3e'), .7)
    waves4(s, 196, 42, 34, k=1.7, pw=1.0); s.lamps.append((205, 42, 110, hexc('8affe8'), .7)); [s.fill(s.rect(205 + a * 12 - 1.4, 62, 205 + a * 12 + 1.6, 70), hexc('5a4028')) for a in (-1, 1)]; [s.fill(s.disc(205 + a * 12, 62, 2.8), hexc('17181f'), lit=False) for a in (-1, 1)]; [s.glowfill(s.disc(205 + a * 12 - .7, 61.4, .9), hexc('ffffff'), 1.0) for a in (-1, 1)]
    r = rnd(345)
    for _ in range(26): x = r.uniform(120, 292); y = r.uniform(58, 70); s.fill(s.rect(x, y, x + 1.4, y + r.uniform(8, 22)), hexc('e8fff6'), .7, lit=False)
    for x, y in ((40, 88), (64, 78), (330, 82), (352, 92), (376, 80)): s.fill(s.poly([(x - 10, y), (x + 9, y - 2), (x + 12, y + 6), (x - 9, y + 7)]), hexc('a8a694')); s.fill(s.poly([(x - 10, y), (x + 9, y - 2), (x + 9, y), (x - 10, y + 2)]), hexc('d0cebc'))
    fig(s, 150, 97, 2.3, **TAE); fig(s, 170, 98, 2.4, **HAN); yuan(s, 128, 97, 2.2); lin(s, 238, 97, 2.3); jeo(s, 262, 97, 2.2); tang(s, 286, 97, 2.1); return s

# ===== 서울의 밤과 막간 =====
@scene
def vending_night():
    """관리국 5층의 늦은 밤: 반만 켜진 복도, 낮게 우는 자판기, 그 앞의 먹색 제복"""
    s = Scene('labc', 347); s.t = dict(s.t, amb=.42, ambc=(.84, .9, 1.08), wall='5a6272', wall2='464e5e', floor='3e4452', ceil='262a36', trim='2c3444'); s.room(bx0=132, bx1=278, by0=14, by1=58, windows=0, floor_kind='tiles')
    s.fill(s.rect(176, 20, 234, 50), hexc('141c38')); s.fill(s.rect(204, 20, 206, 50), hexc('5a6272')); s.fill(s.rect(214, 20, 220, 50), hexc('c8d4ff'), .75, lit=False)
    for i, (x, on) in enumerate(((90, 1), (150, 0), (262, 0), (322, 1))): (s.glowfill(s.rect(x - 14, 5, x + 14, 7), hexc('eaf4ff'), 1.0) if on else s.fill(s.rect(x - 14, 5, x + 14, 7), hexc('3a4252')))
    s.lamps.append((90, 10, 70, hexc('dcecff'), .5)); [s.fill(s.rect(x, 26, x + 22, 82), hexc('39414f')) for x in (24, 62)]; [s.fill(s.rect(x + 16, 54, x + 19, 57), hexc('c8b060')) for x in (24, 62)]
    s.fill(s.rect(286, 18, 344, 92), hexc('b83a42')); s.fill(s.rect(336, 18, 344, 92), hexc('8a2830')); s.glowfill(s.rect(291, 23, 328, 62), hexc('dff0ff'), .75)
    for j in range(4):
        s.fill(s.rect(291, 31 + j * 9.6, 328, 32.4 + j * 9.6), hexc('8aa0b8'), lit=False)
        for i in range(5): s.fill(s.rect(293 + i * 7, 24.6 + j * 9.6, 297.4 + i * 7, 31 + j * 9.6), hexc(['4a2c20', 'e8c86a', '3a7a4a', 'd84a4a', 'f0e8d8', '4a6ab0'][(i + j * 2) % 6]), lit=False)
    s.fill(s.rect(294, 70, 326, 80), hexc('17181f')); s.fill(s.rect(330, 40, 334, 52), hexc('23262e')); s.glowfill(s.rect(330.6, 42, 333.4, 44), hexc('6affa0'), 1.0); s.lamps.append((300, 52, 86, hexc('dcecff'), 1.15)); s.fill(s.poly([(276, 92), (346, 92), (330, H), (236, H)]), hexc('a8c0dc'), .22, lit=False)
    fig(s, 262, 94, 3.3, hair='17171d', coat='2a2c36', legs='1a1b22', skin='ecd8c8'); s.fill(s.poly([(258, 68), (260, 68), (257, 82), (254, 82)]), hexc('17171d')); s.fill(s.rect(267, 76, 271, 83), hexc('f0e8d8'), lit=False); fig(s, 186, 95, 3.3, **HAN); return s

@scene
def forge_spear():
    """낮의 흑철방: 반만 올린 셔터, 모루 위에서 우는 창, 크기순으로 걸린 망치"""
    s = Scene('spd', 349); s.t = dict(s.t, amb=.66, ambc=(1.06, .94, .84), wall='6a5a52', wall2='52443e', floor='4a3e3a', ceil='2a2226', trim='3a2e2a'); s.room(bx0=88, bx1=322, by0=8, by1=60, windows=0, floor_kind='planks')
    s.fill(s.rect(238, 14, 312, 60), hexc('dfe8ee')); s.fill(s.rect(238, 40, 312, 60), hexc('b8c4c4')); s.fill(s.rect(238, 14, 312, 38), hexc('7a7e88')); [s.fill(s.rect(238, y, 312, y + 1), hexc('585c66')) for y in range(16, 38, 3)]; s.fill(s.poly([(240, 60), (310, 60), (346, 96), (226, 96)]), hexc('fff0d0'), .20, lit=False)
    s.fill(s.rect(272, 50, 282, 52), hexc('8a5a3a')); fig(s, 277, 58, 1.5, hair='3a2a22', coat='5a7a6a')  # 골목 입구의 막내
    for i, x in enumerate(range(104, 176, 12)): h = 8 + i * 2; s.fill(s.rect(x, 20, x + 1.6, 20 + h + 4), hexc('9a6a44')); s.fill(s.rect(x - 3 - i * .4, 18, x + 4.6 + i * .4, 22 + i * .7), hexc('8a929e')); s.fill(s.rect(x, 16, x + 1.4, 18), hexc('d8b060'))
    s.fill(s.rect(180, 14, 226, 60), hexc('3a2c28')); s.fill(s.poly([(186, 60), (186, 38), (203, 26), (220, 38), (220, 60)]), hexc('1c1210')); s.glowfill(s.poly([(190, 60), (194, 48), (199, 53), (203, 42), (208, 53), (212, 48), (216, 60)]), hexc('ff9a3a'), 1.2); s.glowfill(s.poly([(197, 60), (203, 50), (209, 60)]), hexc('fff0a8'), 1.2); s.lamps.append((203, 52, 90, hexc('ffa04a'), 1.0))
    s.fill(s.poly([(150, 74), (262, 74), (250, 81), (232, 82), (234, 92), (180, 92), (182, 82), (162, 81)]), hexc('4a4e5a')); s.fill(s.rect(150, 72, 262, 75), hexc('9aa2b0')); s.fill(s.rect(172, 91, 242, 98), hexc('5a3e2c'))
    s.fill(s.rect(116, 68.6, 238, 70.8), hexc('c8b090')); s.fill(s.poly([(238, 66), (290, 69.6), (238, 73)]), hexc('f0f6ff')); s.glowfill((np.abs(s.Y - 69.6 - 1.3 * np.sin((s.X - 240) / 2.6)) < .7) & (s.X > 242) & (s.X < 276), hexc('5af0dc'), 1.4); s.lamps.append((262, 69, 46, hexc('7af4e4'), .9)); [s.fill(np.abs(np.hypot((s.X - 262) / 1.5, s.Y - 69) - r_) < .55, hexc('c8fff4'), .4, lit=False) for r_ in (12, 17)]
    s.fill(s.poly([(122, 92), (134, 88), (138, 92), (128, 96)]), hexc('e83a3a')); fig(s, 206, 97, 3.0, hair='1c1a1e', coat='3a3230', legs='26222a', skin='c89a78'); s.fill(s.rect(202, 70, 210, 72), hexc('d8a040')); yuan(s, 314, 95, 2.8, lean=-1, spear=False); fig(s, 66, 96, 3.0, **TAE); fig(s, 96, 97, 3.0, **HAN); return s

def _hanok(s, seed):
    s.t = dict(s.t, wall='d8c4a4', wall2='b8a284', floor='a87c50', ceil='5a4434', trim='6a4a34', amb=.8, ambc=(1.06, .98, .88)); s.room(bx0=90, bx1=320, by0=8, by1=60, windows=0, floor_kind='planks')
    for x in (90, 200, 316): s.fill(s.rect(x, 8, x + 4, 62), hexc('6a4a34'))

@scene
def han_house():
    """부암동 마루: 상 하나에 숟가락 둘, 문설주의 연필 금, 마당의 감나무"""
    s = Scene('spd', 351); _hanok(s, 351)
    s.fill(s.rect(210, 14, 306, 58), s.vgrad([(14, hexc('6a5a94')), (40, hexc('e0967c')), (58, hexc('ffd49a'))]), lit=False); s.fill(s.rect(210, 46, 306, 58), hexc('8a7a5a')); s.fill(s.line([(268, 56), (268, 38), (260, 24)], 3) | s.line([(268, 40), (282, 26)], 2) | s.line([(262, 30), (250, 24)], 1) | s.line([(276, 32), (290, 30)], 1), hexc('3e2c24')); s.fill(s.rect(210, 42, 252, 47), hexc('5a5048'))
    for x in (210, 257, 304): s.fill(s.rect(x, 14, x + 2, 58), hexc('8a6444'))
    for i, y in enumerate((44, 40, 37, 33, 29)): s.fill(s.rect(199, y, 206, y + 1), hexc('3a2a20'), lit=False)  # 연필 금
    s.fill(s.rect(104, 16, 186, 46), hexc('8a6444')); [s.fill(s.rect(106, y, 184, y + 12), hexc('4a3428')) for y in (18, 32)]; r = rnd(351)
    for y in (18, 32):
        x = 108
        while x < 180: w = int(r.integers(3, 6)); s.fill(s.rect(x, y + int(r.integers(1, 4)), x + w, y + 12), hexc(['8a3a3a', '3a5a7a', '5a7a5a', 'c8a868', 'd8d0c0'][int(r.integers(5))])); x += w + 1
    s.fill(s.rect(118, 52, 150, 60), hexc('6a4a34')); s.fill(s.rect(124, 45, 144, 52), hexc('b84a3a')); s.fill(s.disc(130, 48.5, 2.4), hexc('2a2024')); s.fill(s.rect(136, 47, 142, 50), hexc('f0e0c0'))  # 라디오
    s.fill(s.poly([(154, 78), (258, 78), (270, 90), (142, 90)]), hexc('8a5a38')); s.fill(s.poly([(154, 78), (258, 78), (259, 80), (153, 80)]), hexc('c08a58')); s.fill(s.rect(148, 90, 153, 97) | s.rect(259, 90, 264, 97), hexc('5e3c26'))
    for x, y, c in ((178, 84, 'f6f2ea'), (236, 84, 'f6f2ea'), (207, 83, '3a3230'), (194, 86, 'd84a3a'), (222, 86, 'f0d060')): s.fill(((s.X - x) / 7) ** 2 + ((s.Y - y) / 2.4) ** 2 < 1, hexc('f6f2ea')); s.fill(((s.X - x) / 5) ** 2 + ((s.Y - y + .3) / 1.5) ** 2 < 1, hexc(c))
    wisp(s, 207, 80, 14); s.glowfill(s.disc(205, 12, 4), hexc('ffeab8'), 1.1); s.lamps.append((205, 16, 110, hexc('ffdca0'), .9))
    fig(s, 124, 92, 3.0, **TAE); fig(s, 290, 92, 3.0, hair='a29c92', coat='6a7a9a', legs='4a4a54', vivid=True); s.fill(s.poly([(286, 74), (294, 74), (296, 86), (284, 86)]), hexc('f0b85a')); s.fill(s.rect(288, 78, 290, 80) | s.rect(291, 78, 293, 80), hexc('6a4a34')); return s

@scene
def han_album():
    """마루에 펼친 사진첩: 여름 강가의 네 사람, 둘은 얼굴이 햇빛에 날아갔다"""
    s = Scene('spd', 353); s.t = dict(s.t, amb=.8, ambc=(1.05, .97, .88)); s.fill(np.ones((H, W), bool), hexc('9a6e46')); [s.fill(s.rect(0, y, W, y + 1), hexc('7a5434')) for y in range(8, H, 17)]; s.fill(s.noise(60, 2, 3, seed=353) > .62, hexc('a87a50'), .6)
    s.fill(s.poly([(66, 8), (204, 4), (206, 98), (60, 100)]), hexc('3a2c28')); s.fill(s.poly([(206, 4), (344, 8), (350, 100), (206, 98)]), hexc('3a2c28')); s.fill(s.poly([(70, 11), (203, 8), (204, 94), (65, 96)]), hexc('d8c8a4')); s.fill(s.poly([(208, 8), (340, 11), (345, 96), (208, 94)]), hexc('e4d6b4')); s.fill(s.rect(203, 6, 208, 96), hexc('a8946c'))
    for x, y, c in ((84, 18, '8ab0d0'), (142, 16, 'c8a8a0'), (84, 56, 'a8c090'), (142, 54, 'b8b0c8')):  # 왼쪽 장: 졸업식, 체육복, 넥타이
        s.fill(s.rect(x, y, x + 48, y + 32), hexc('fbf6ea')); s.fill(s.rect(x + 2, y + 2, x + 46, y + 28), hexc(c)); fig(s, x + 17, y + 28, 1.9, **TAE); fig(s, x + 31, y + 28, 2.1, **HANJ)
    s.fill(s.disc(101, 40, 4), hexc('f0a0b0')); s.fill(s.disc(186, 78, 9) & s.rect(144, 56, 188, 82), hexc('e0b898'))  # 꽃다발, 렌즈를 가린 손가락
    p = s.poly([(222, 20), (326, 14), (332, 78), (228, 84)]); s.fill(s.poly([(224, 24), (330, 18), (336, 82), (232, 88)]), hexc('8a744c'), .5); s.fill(p, hexc('fffaf0')); q = s.poly([(227, 24), (322, 18.5), (327, 71), (232, 77)])
    s.fill(q, s.vgrad([(18, hexc('bfe4f4')), (46, hexc('e8f4e4')), (50, hexc('8ac4c8')), (62, hexc('6aa8a4')), (66, hexc('e0cc98')), (78, hexc('d0b880'))]), lit=False); s.fill(q & (s.noise(12, 1, 2, seed=354) > .62) & (s.Y > 50) & (s.Y < 64), hexc('ffffff'), .7, lit=False)
    fig(s, 246, 74, 2.8, hair='2a2428', coat='4a6a9a', legs='3a3a44'); fig(s, 264, 74, 2.7, hair='4a3628', coat='e8e4d8', legs='4a4a4a'); fig(s, 288, 73, 2.7, hair='5a4a3a', coat='d8a070', legs='4a4a5a'); fig(s, 304, 73, 2.6, hair='5a4a3a', coat='8ab890', legs='5a4a4a', arm='up')
    s.fill(s.line([(296, 66), (296, 38)], 1), hexc('6a5a4a')); s.fill((((s.X - 296) / 20) ** 2 + ((s.Y - 40) / 9) ** 2 < 1) & (s.Y < 40), hexc('e8d060')); s.glowfill(s.disc(288, 51, 6), hexc('fffef0'), 1.1); s.glowfill(s.disc(304, 51.6, 6), hexc('fffef0'), 1.1); s.glowfill(s.poly([(322, 19), (300, 20), (280, 52), (292, 58)]) & q, hexc('fffbe0'), .30)
    s.fill(s.disc(28, 74, 9), hexc('f0a03a')); s.fill(s.disc(26, 71, 4), hexc('ffc468')); s.fill(s.rect(27, 64, 29, 66), hexc('5a8a4a')); s.fill(s.poly([(36, 92), (46, 86), (52, 92), (44, 97)]), hexc('f0a03a')); s.lamps.append((290, 30, 120, hexc('ffe4b0'), .5)); return s

@scene
def reading_room():
    """문 닫은 도서관 지하의 열람실: 초록 갓등, 제목 없는 책 수천 권, 회색 조끼의 남자"""
    s = Scene('labc', 355); s.t = dict(s.t, amb=.46, ambc=(1.0, .98, .92), wall='4e4a48', wall2='3c3836', floor='38302c', ceil='221e20', trim='5a4634'); s.room(bx0=120, bx1=290, by0=14, by1=58, windows=0, floor_kind='planks')
    r = rnd(355)
    def books(x0, x1, y, h):
        x = x0
        while x < x1: w = r.uniform(2.4, 5); s.fill(s.rect(x, y + r.uniform(0, 2.4), min(x + w, x1), y + h), hexc(['cfc8ba', 'b8b0a2', 'ded8cc', 'a49c90', 'c4bcae'][int(r.integers(5))])); x += w + .7
    for j in range(4): y = 15 + j * 11; s.fill(s.rect(124, y, 286, y + 11), hexc('2a2220')); books(126, 284, y + 1, 9); s.fill(s.rect(122, y + 10, 288, y + 11.6), hexc('6a4e38'))
    for a, x0 in ((1, 0), (-1, W)):
        s.fill(s.poly([(x0, 0), (x0 + a * 112, 13), (x0 + a * 112, 64), (x0, 92)]), hexc('2a2220'))
        for j in range(5):
            for i in range(9):
                t0, t1 = i / 9, (i + .82) / 9; xa, xb = x0 + a * 112 * (1 - (1 - t0) ** 1.4), x0 + a * 112 * (1 - (1 - t1) ** 1.4); f = lambda x, v: (0 + 13 * abs(x - x0) / 112) * (1 - v) + (92 - 28 * abs(x - x0) / 112) * v
                s.fill(s.poly([(xa, f(xa, (j + .2) / 5)), (xb, f(xb, (j + .2) / 5)), (xb, f(xb, (j + .9) / 5)), (xa, f(xa, (j + .9) / 5))]), hexc(['cfc8ba', 'b8b0a2', 'ded8cc', 'a49c90'][int(r.integers(4))]) * .82)
    for x, y, k in ((160, 70, .8), (250, 70, .8), (205, 82, 1.35)):
        s.fill(s.rect(x - 30 * k, y, x + 30 * k, y + 3 * k), hexc('8a6444')); s.fill(s.rect(x - 28 * k, y + 3 * k, x - 25 * k, y + 13 * k) | s.rect(x + 25 * k, y + 3 * k, x + 28 * k, y + 13 * k), hexc('5a4030')); lx = x - 14 * k if k > 1 else x; s.fill(s.rect(lx - .8, y - 7 * k, lx + .8, y), hexc('d8b060')); s.glowfill(s.poly([(lx - 7 * k, y - 7 * k), (lx + 7 * k, y - 7 * k), (lx + 4 * k, y - 11 * k), (lx - 4 * k, y - 11 * k)]), hexc('3ab070'), .65); s.glowfill(s.rect(lx - 6 * k, y - 7 * k, lx + 6 * k, y - 6 * k), hexc('fff4c8'), 1.2); s.lamps.append((lx, y - 4, 52 * k, hexc('ffeeb8'), .95))
    s.fill(s.poly([(206, 79), (226, 79), (228, 82), (205, 82)]), hexc('fbf8f0')); s.fill(s.rect(216, 79, 217, 82), hexc('b8b0a0')); fig(s, 262, 95, 3.0, hair='5a5652', coat='8a8a88', legs='4a4a4c', skin='e8dccc'); s.fill(s.rect(259, 74, 265, 84), hexc('c8c8c4')); fig(s, 146, 97, 3.2, **HAN); return s

def main():
    import main_kit
    os.makedirs(sys.argv[1], exist_ok=True); only = sys.argv[2:]
    for name, f in S3.items():
        if only and name not in only: continue
        main_kit.SWAP.clear(); f().finish(f'{sys.argv[1]}/{name}.png'); print('ok', name)

if __name__ == '__main__': main()
