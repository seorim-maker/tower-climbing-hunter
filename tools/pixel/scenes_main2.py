# 본 게임 2챕터 장소 그림. 사용: python3 tools/pixel/scenes_main2.py <폴더> [이름 …]
# 낮의 백화점은 1막 색(sp)에 흑금, 밤의 경매장은 검붉은 벨벳 + 금 + 유리 천장의 별 하나로 묶는다.
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
S2 = {}
def scene(f): S2[f.__name__] = f; return f

WHITE = dict(hair='1a1a1e', coat='17181f', legs='121318', skin='f6f6fa')      # 흰 가면, 검은 정장
KEUM = dict(hair='241a1e', coat='1c1820', legs='17141a')                       # 황금주
HANJ = dict(hair='a8a8b0', coat='27345c', legs='1e2030')                       # 한기수
JO = dict(hair='6a4232', coat='f0e4c8', legs='3a3040')                         # 세라피나 조

def night_hall(seed=211, amb=.5):
    """경매장 실내 공통 색"""
    s = Scene('spn', seed); s.t = dict(s.t, wall='4a2230', wall2='351822', floor='5a1c28', ceil='1a0e14', trim='c8a050', amb=amb); return s

def glass_roof(s, y1=30, n=12, broken=(), stars=70, seed=3, frame='c8a050', x0=0, x1=W):
    """유리 천장: 밤하늘과 별, 금빛 창살. broken에 든 칸은 뚫려 있다"""
    m = s.rect(x0, 0, x1, y1); s.fill(m, s.vgrad([(0, hexc('0a1130')), (y1, hexc('24305e'))]), lit=False); r = rnd(seed)
    for _ in range(stars): x, y = r.uniform(x0, x1), r.uniform(0, y1 - 1); s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('eef2ff'), r.uniform(.3, 1.0))
    step = (x1 - x0) / n
    for i in range(n + 1):
        xt, xb = VX + (x0 + i * step - VX) * .72, x0 + i * step
        s.fill(s.line([(xt, 0), (xb, y1)]), hexc(frame) * .8)
    s.fill(s.rect(x0, y1 - 2, x1, y1), hexc(frame)); s.fill(s.rect(x0, int(y1 * .46), x1, int(y1 * .46) + 1), hexc(frame) * .7)
    for i in range(n):
        if i in broken: continue
        xb = x0 + i * step; s.fill(s.poly([(xb + 3, y1 - 3), (xb + 9, y1 - 3), (xb + 15, 1), (xb + 11, 1)]) & m, hexc('8a9ad8'), .16, lit=False)
    return m

def hole(s, x0, x1, y1, seed=1, col=('0a1130', '222e5c')):
    """뚫린 유리: 창살이 사라지고 가장자리에 뾰족한 조각만 남는다"""
    r = rnd(seed); m = s.rect(x0, 0, x1, y1); s.fill(m, s.vgrad([(0, hexc(col[0])), (y1, hexc(col[1]))]), lit=False)
    for _ in range(int((x1 - x0) * .32)): x, y = r.uniform(x0 + 2, x1 - 2), r.uniform(0, y1 - 6); s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('ffffff'), r.uniform(.6, 1.2))
    x = x0
    while x < x1:  # 아래 가장자리의 유리 이빨
        w = r.uniform(3, 7); h = r.uniform(3, 11); s.fill(s.poly([(x, y1), (x + w, y1), (x + w * r.uniform(.2, .8), y1 - h)]) & (s.X < x1), hexc('b8ccf4'), .9, lit=False); x += w
    for sg, e in ((1, x0), (-1, x1)):
        y = 1
        while y < y1 - 3: h = r.uniform(4, 8); s.fill(s.poly([(e, y), (e, y + h), (e + sg * r.uniform(4, 11), y + h * .6)]) & (s.Y < y1), hexc('8fa6dc'), .9, lit=False); y += h

def shards(s, n, box, seed=1, fall=True):
    r = rnd(seed); x0, y0, x1, y1 = box
    for i in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1); L = r.uniform(2, 6) if fall else r.uniform(1, 3)
        s.fill(s.poly([(x, y), (x + r.uniform(1, 2.4), y + L * .5), (x + .4, y + L)]) if fall else s.poly([(x, y), (x + L, y - .8), (x + L * .6, y + 1)]), hexc(['dff0ff', 'a8c8f0', 'ffffff'][i % 3]), .95, lit=False)

def box3(s, xs, y, k=1.0):
    """똑같은 나무 상자 셋"""
    for x in xs:
        w, h = 9 * k, 9 * k
        s.fill(s.rect(x - w, y - h, x + w, y), hexc('9a6a3c')); s.fill(s.rect(x - w, y - h, x + w, y - h + 2 * k), hexc('c08a52')); s.fill(s.rect(x - w, y - h * .52, x + w, y - h * .42), hexc('6a4424'))
        s.fill(s.rect(x - w, y - h, x - w + 1.4 * k, y) | s.rect(x + w - 1.4 * k, y - h, x + w, y), hexc('6a4424')); s.fill(s.rect(x - 1.3 * k, y - h * .6, x + 1.3 * k, y - h * .32), hexc('e8c060'))
        s.fill(s.rect(x - 2.6 * k, y + 1, x + 2.6 * k, y + 4), hexc('f4efe2'))

def seats(s, y0, rows=3, col='8a2438', heads=True, seed=5, x0=20, x1=390, step=22):
    r = rnd(seed)
    for j in range(rows):
        y = y0 + j * 10; k = 1 + j * .16
        for x in np.arange(x0 - j * 8, x1 + j * 8, step * k):
            s.fill(s.rect(x - 6 * k, y, x + 6 * k, y + 9 * k), hexc(col) * (1 - j * .1)); s.fill(s.rect(x - 6 * k, y, x + 6 * k, y + 1.4), hexc('c8a050') * .9)
            if heads and r.random() < .82:
                s.fill(s.disc(x, y - 1.6 * k, 3 * k), hexc(['1c1a20', '3a2a22', '5a4030', '8a8a90', '26262e'][int(r.integers(5))])); s.fill(s.rect(x - 4 * k, y + .4 * k, x + 4 * k, y + 2.4 * k), hexc(['1e1e2a', '4a2a4a', '2a3a5a', '3a3a34'][int(r.integers(4))]))

# ===== 오벨리스크 프라자 =====
def board(s, x0, y0, x1, y1, lines=True):
    s.fill(s.rect(x0 - 2, y0 - 2, x1 + 2, y1 + 2), hexc('b8924a')); s.fill(s.rect(x0, y0, x1, y1), hexc('12141c'), lit=False); mid = (x0 + x1) / 2
    s.fill(s.rect(mid - .5, y0 + 1, mid + .5, y1 - 1), hexc('5a4a2a'), lit=False)
    if lines:
        r = rnd(9)
        for i, y in enumerate(range(int(y0) + 3, int(y1) - 1, 3)):
            s.fill(s.rect(x0 + 3, y, x0 + 3 + r.integers(18, 34), y + 1.2), hexc('ffd880'), lit=False); s.fill(s.rect(mid + 4, y, mid + 4 + r.integers(20, 38), y + 1.2), hexc('ff7a5a' if i % 2 else 'ffb060'), lit=False)
    s.lamps.append((mid, (y0 + y1) / 2, 50, hexc('ffd8a0'), .35))

@scene
def weapon_hall():
    """7층 무기관: 흑금 진열장, 벽의 무기들, 12층까지 뚫린 가운데와 전광판"""
    s = Scene('sp', 201); s.t = dict(s.t, wall='efe9df', wall2='d8d0c2', floor='cfc7ba', ceil='f8f5ef', trim='b8924a'); s.room(bx0=96, bx1=314, by0=6, by1=58, windows=0, floor_kind='tiles')
    s.fill(s.rect(140, 0, 270, 20), hexc('dfe9f0')); [s.fill(s.rect(140, y, 270, y + 1.4), hexc('b8924a')) for y in (5, 12, 19)]; [s.fill(s.rect(x, y - 3, x + .8, y), hexc('b8924a')) for x in range(142, 270, 6) for y in (5, 12, 19)]  # 뚫린 위층 난간
    board(s, 162, 23, 248, 41)
    for x in range(104, 152, 9): s.fill(s.rect(x, 24, x + 1.4, 50), hexc('c4ccd6')); s.fill(s.poly([(x - 1.4, 25), (x + 2.8, 25), (x + .7, 17)]), hexc('e8eef4')); s.fill(s.rect(x - 1, 42, x + 2.6, 44), hexc('8a5a34'))  # 창
    for i, x in enumerate(range(262, 308, 12)): s.fill(s.disc(x + 2, 36, 6.4), hexc(['5a6a8a', '8a4a4a', '5a7a5a', '6a5a8a'][i])); s.fill(np.abs(np.hypot(s.X - x - 2, s.Y - 36) - 6) < .9, hexc('d8b060')); s.fill(s.disc(x + 2, 36, 1.8), hexc('d8b060'))  # 방패
    for x0, c in ((10, '2f4a7a'), (330, '23242e')):  # 앞쪽 진열장
        s.fill(s.rect(x0, 70, x0 + 72, 90), hexc('3a3a44')); s.fill(s.rect(x0, 52, x0 + 72, 71), hexc('cfe4ee'), .55, lit=False); s.fill(s.rect(x0, 51, x0 + 72, 53) | s.rect(x0, 70, x0 + 72, 72) | s.rect(x0, 51, x0 + 1.6, 72) | s.rect(x0 + 70.4, 51, x0 + 72, 72), hexc('b8924a')); s.lamps.append((x0 + 36, 60, 34, hexc('fff2d0'), .4))
    s.fill(s.poly([(20, 56), (36, 56), (38, 69), (18, 69)]), hexc('2f4a7a')); s.fill(s.rect(26, 58, 30, 61), hexc('d8b060')); s.fill(s.line([(48, 65.5), (63, 54.5)], 2), hexc('eef4fa')); s.fill(s.line([(49, 65.8), (63.6, 55.2)], 1), hexc('8a98a8')); s.fill(s.line([(42, 69.6), (47.4, 65.8)], 2), hexc('7a5a3a')); s.fill(s.line([(45.6, 63), (50.4, 68.4)], 2), hexc('2a2a34')); s.fill(s.rect(64, 64, 76, 69), hexc('c8b080'))  # 관급 조끼, 장검, 영양바
    for i in range(5): s.fill(s.rect(338 + i * 12, 63, 346 + i * 12, 69), hexc(['8a98a4', '6a7684', 'a4907a', '7a8a84', '9aa4b0'][i])); s.fill(s.rect(338 + i * 12, 63, 346 + i * 12, 64.4), hexc('dfe6ec'))  # 숫돌
    s.fill(s.rect(262, 62, 318, 76), hexc('b8924a')); s.fill(s.rect(264, 64, 316, 76), hexc('3a3a44')); s.fill(s.rect(262, 60, 318, 63), hexc('f4efe6')); s.fill(s.rect(296, 52, 308, 60), hexc('23262e')); s.fill(s.rect(272, 55, 288, 60), hexc('1c1f28')); s.fill(s.rect(274, 53.6, 286, 55.4), hexc('4a5468'))  # 창구 위 검은 상자
    for x in (236, 248): s.fill(s.rect(x, 66, x + 1, 80), hexc('b8924a'))
    crowd(s, [(128, 70, 1.7), (150, 66, 1.5), (212, 74, 1.8), (224, 72, 1.7), (178, 63, 1.3), (190, 64, 1.3)], seed=201); fig(s, 290, 61, 1.5, hair='2a2020', coat='f0e4c8'); return s

@scene
def balcony_lounge():
    """12층 발코니 라운지: 빈 공간을 두른 금빛 난간, 둥근 탁자, 접시 셋"""
    s = Scene('sp', 203); s.t = dict(s.t, wall='f4f0ea', floor='e6e0d6', ceil='fbf9f5', trim='b8924a'); s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('fbf9f5')), (30, hexc('f0ebe2')), (62, hexc('d8d2c8'))]))
    for j, y in enumerate((8, 22, 36)):  # 건너편 층들
        s.fill(s.rect(0, y, W, y + 9), hexc(['e8e2d8', 'ddd6ca', 'd0c8ba'][j])); s.fill(s.rect(0, y + 9, W, y + 11), hexc('b8924a')); r = rnd(30 + j)
        for x in range(6, W, 26): s.fill(s.rect(x, y + 1, x + 16, y + 8), hexc(['cfe0ea', 'f4e4c0', 'e4d4dc'][int(r.integers(3))])); s.fill(s.rect(x + 3, y + 4, x + 5, y + 8) | s.rect(x + 9, y + 3, x + 11, y + 8), hexc(['5a6a8a', '8a5a5a', '6a7a5a'][int(r.integers(3))]))
    s.fill(s.rect(0, 48, W, 66), s.vgrad([(48, hexc('b8b0a2')), (66, hexc('8f887c'))])); crowd(s, [(x, 60 + (x * 7) % 5, .7) for x in range(24, 400, 13)], seed=33)  # 아래 7층의 바둑돌 같은 사람들
    s.fill(s.rect(0, 66, W, H), hexc('e6e0d6')); s.fill(s.rect(0, 66, W, H) & (((s.X * .5 + s.Y * 2).astype(int) % 23) == 0), hexc('cfc8bc'))
    s.fill(s.rect(0, 52, W, 54) | s.rect(0, 66, W, 68), hexc('d8b060')); [s.fill(s.rect(x, 53, x + 1.2, 67), hexc('b8924a')) for x in range(3, W, 9)]
    for x in (92, 206, 320):
        s.fill(((s.X - x) / 24) ** 2 + ((s.Y - 78) / 3.2) ** 2 < 1, hexc('ffffff')); s.fill(((s.X - x) / 24) ** 2 + ((s.Y - 79.6) / 3.2) ** 2 < 1, hexc('d8d2c8'), .5); s.fill(s.rect(x - 1.4, 81, x + 1.4, 96), hexc('b8924a')); s.fill(s.rect(x - 8, 95, x + 8, 97), hexc('b8924a'))
        for dx in (-34, 34): s.fill(s.rect(x + dx - 7, 82, x + dx + 7, 88), hexc('2a3a4a')); s.fill(s.rect(x + dx + (4 if dx > 0 else -8), 68, x + dx + (8 if dx > 0 else -4), 84), hexc('3a5068')); s.fill(s.rect(x + dx - 6, 88, x + dx - 5, 98) | s.rect(x + dx + 5, 88, x + dx + 6, 98), hexc('b8924a'))
    for dx, c, t in ((-12, 'ffffff', '2a1c30'), (0, 'e8dcc0', '4a4a44'), (12, 'a8c888', 'f4b8c8')): x = 206 + dx; s.fill(((s.X - x) / 5) ** 2 + ((s.Y - 77) / 1.4) ** 2 < 1, hexc('dfe4ea')); s.fill(s.rect(x - 3, 71.6, x + 3, 76.4), hexc(c)); s.fill(s.rect(x - 3, 73.6, x + 3, 74.8), hexc(t))
    for x in (30, 266, 384): s.fill(s.rect(x - 5, 84, x + 5, 96), hexc('f4f0ea')); [s.fill(s.line([(x, 84), (x + dx, 84 - 14 + abs(dx))], 2), hexc('5a9a5a')) for dx in (-9, -5, 0, 5, 9)]
    fig(s, 158, 96, 2.5, **JO); s.fill(s.rect(163, 78, 176, 79.6), hexc('dfe4ea'))
    for x in (60, 206, 350): s.lamps.append((x, 4, 90, hexc('fff2d8'), .35))
    return s

# ===== 관리국 =====
@scene
def brief_room():
    """늦은 오후의 작은 회의실: 블라인드 줄무늬 빛, 화면 속 나무 상자 셋, 창가에 선 국장"""
    s = Scene('spd', 205); s.t = dict(s.t, wall='c8b09e', wall2='a48c7e', floor='7a655a', ceil='5a4a52', amb=.88); s.room(bx0=88, bx1=322, by0=8, by1=62, windows=0, floor_kind='planks')
    wx0, wx1 = 108, 190; glass_wall(s, wx0, 14, wx1, 50, n=3, tower_x=172, seed=205, frame='5a4a4a', horizon=40, night=False)
    for y in range(15, 40, 3): s.fill(s.rect(wx0, y, wx1, y + 1.2), hexc('f4dcc0'), .85)  # 블라인드
    for i in range(6): s.fill(s.poly([(110 + i * 15, 66), (117 + i * 15, 66), (70 + i * 24, H), (56 + i * 24, H)]), hexc('ffc890'), .34, lit=False)
    s.fill(s.rect(226, 14, 300, 50), hexc('1c1f28')); s.glowfill(s.rect(229, 17, 297, 47), hexc('3a5a8a'), .5); box3(s, (243, 263, 283), 40, .7); s.fill(s.rect(256, 20, 270, 23), hexc('e4f0ff'), lit=False)
    s.fill(s.poly([(96, 74), (320, 74), (352, 92), (64, 92)]), hexc('8a6a4c')); s.fill(s.poly([(96, 74), (320, 74), (321, 76), (95, 76)]), hexc('c89a6a')); s.fill(s.poly([(64, 92), (352, 92), (350, 98), (66, 98)]), hexc('5a4232'))
    for x, y in ((130, 80), (236, 84), (286, 79)): s.fill(s.poly([(x, y), (x + 16, y - 1), (x + 18, y + 4), (x + 1, y + 5)]), hexc('f6f0e2'))
    s.fill(s.poly([(186, 82), (204, 81), (206, 87), (187, 88)]), hexc('e8c050')); s.fill(s.rect(262, 76, 266, 81), hexc('f4ece0')); s.fill(s.rect(262, 76, 266, 77.4), hexc('6a4a34'))  # 노란 봉투, 종이컵
    for x in (110, 180, 250, 310): s.fill(s.rect(x - 7, 60, x + 7, 74), hexc('3a4256')); s.fill(s.rect(x - 7, 60, x + 7, 62), hexc('5a647c'))
    fig(s, 206, 71, 2.4, **HANJ); fig(s, 334, 86, 2.4, hair='2a2224', coat='5a6a92', legs='2a2e40'); s.fill(s.rect(338, 66, 345, 74), hexc('f0e8d4')); return s

@scene
def infirmary():
    """의무실: 흰 커튼과 침대, 저녁빛, 자물쇠가 하나 더 달린 창문"""
    s = Scene('spd', 207); s.t = dict(s.t, wall='dfd6cf', wall2='c4bab6', floor='a89c98', ceil='8a8088', trim='7ab0a8', amb=.92); s.room(bx0=92, bx1=318, by0=8, by1=62, windows=0, floor_kind='tiles')
    glass_wall(s, 126, 14, 184, 46, n=2, seed=207, frame='f0e8e0', horizon=38, night=False); s.fill(s.rect(150, 30, 160, 35), hexc('c8ccd4')); s.fill(np.abs(np.hypot(s.X - 155, s.Y - 29) - 3) < .8, hexc('c8ccd4')); s.fill(s.rect(150, 38, 160, 43), hexc('e8c050')); s.fill(np.abs(np.hypot(s.X - 155, s.Y - 37) - 3) < .8, hexc('b89030'))
    for x0, x1 in ((206, 236), (300, 318)): [s.fill(s.rect(x, 12, x + 5, 66), hexc('eef4f2') * (1 - .1 * (i % 2))) for i, x in enumerate(range(x0, x1, 5))]
    s.fill(s.rect(200, 10, 322, 12), hexc('9aa4a8'))
    s.fill(s.rect(214, 70, 312, 82), hexc('f4f6f6')); s.fill(s.rect(214, 78, 312, 84), hexc('9ac4bc')); s.fill(s.rect(210, 56, 215, 92) | s.rect(311, 62, 315, 92), hexc('b4bcc4')); s.fill(s.rect(216, 64, 236, 71), hexc('ffffff'))
    fig(s, 258, 82, 2.6, hair='a87a48', coat='f4f4f4', legs='6a7a9a'); s.fill(s.rect(262, 64, 266, 72), hexc('fdfaf2')); s.fill(s.rect(262, 66, 266, 67) | s.rect(262, 69, 266, 70), hexc('d8c8b8'))  # 붕대
    s.fill(s.rect(276, 66, 300, 72), hexc('1c1f28')); [s.fill(s.poly([(278 + i * 6, 67), (283 + i * 6, 67), (280.5 + i * 6, 71)]), hexc('4a5468')) for i in range(4)]  # 검은 비늘 방호복
    s.fill(s.rect(330, 40, 331.4, 92), hexc('c8d0d8')); s.fill(s.rect(326, 40, 338, 41.4), hexc('c8d0d8')); s.fill(s.rect(333, 43, 339, 53), hexc('bfe4f0')); s.fill(s.line([(336, 53), (330, 66), (312, 72)]), hexc('dff0f6'))
    s.fill(s.rect(104, 66, 138, 88), hexc('e8ecec')); s.fill(s.rect(104, 66, 138, 68), hexc('ffffff')); [s.fill(s.rect(106, y, 136, y + 5) , hexc('d4dcdc')) for y in (70, 77)]; s.fill(s.rect(110, 58, 114, 66), hexc('8ac4b8')); s.fill(s.rect(118, 60, 122, 66), hexc('e8a898')); s.fill(s.rect(126, 61, 134, 66), hexc('f4efe2'))
    fig(s, 188, 88, 2.6, **TAE); return s

@scene
def seal_room():
    """지하 3층 봉인실: 천장까지 닿는 빈 선반, 하나 걸러 켜진 등, 안쪽의 바랜 봉투"""
    s = Scene('labc', 209); s.t = dict(s.t, amb=.5, ambc=(.86, .92, 1.05), wall='6a7684', wall2='4e5866', floor='4a525e', ceil='2e343e', trim='3a4450'); s.room(bx0=138, bx1=272, by0=14, by1=60, windows=0, floor_kind='tiles')
    for sg in (-1, 1):  # 양쪽 선반
        for j in range(5):
            y = 6 + j * 18; xa, xb = (0, 138) if sg < 0 else (410, 272); yb = 17 + j * 9.6
            s.fill(s.poly([(xa, y), (xb, yb), (xb, yb + 1.2), (xa, y + 2.6)]), hexc('8a96a4'))
        for i in range(5): x = 30 + i * 26 if sg < 0 else 380 - i * 26; s.fill(s.rect(x, 4 + i * 2, x + 1.6, 98 - i * 8), hexc('5a6674'))
    for j in range(4): s.fill(s.rect(150, 22 + j * 10, 260, 23.4 + j * 10), hexc('8a96a4'))
    s.fill(s.rect(150, 14, 151.4, 60) | s.rect(204, 14, 205.4, 60) | s.rect(259, 14, 260.4, 60), hexc('5a6674'))
    s.glowfill(s.rect(224, 45, 236, 52), hexc('d8b060'), .28); s.fill(s.rect(224, 45, 236, 52), hexc('c8a45a')); s.fill(s.poly([(224, 45), (236, 45), (230, 49)]), hexc('a8843e')); s.fill(s.rect(231, 50, 235, 51.2), hexc('5a4422'), lit=False)  # 2014 봉투
    for x in (166, 180): s.fill(s.rect(x, 35, x + 11, 42), hexc('e8c050')); s.fill(s.poly([(x, 35), (x + 11, 35), (x + 5.5, 38.6)]), hexc('c89c30'))  # 이번 봉투 둘
    s.glowfill(s.rect(190, 2, 220, 4), hexc('eaf4ff'), 1.1); s.lamps.append((205, 6, 100, hexc('dcecff'), .9)); s.fill(s.rect(60, 1, 96, 3) | s.rect(314, 1, 350, 3), hexc('3a424e'))
    fig(s, 178, 86, 2.7, **HANJ); s.fill(s.rect(172, 84, 177, 87) | s.rect(179, 84, 184, 87), hexc('b87a5a')); fig(s, 236, 88, 2.7, **TAE); return s

# ===== 에이펙스 옥션 =====
@scene
def auction_hall():
    """경매장: 무대 위 경매사, 가면을 쓴 객석, 유리 천장의 별, 전화 입찰석"""
    s = night_hall(211); s.fill(np.ones((H, W), bool), hexc('4a2230')); glass_roof(s, 24, seed=211)
    s.fill(s.rect(0, 24, W, 74), s.vgrad([(24, hexc('5a2838')), (74, hexc('381620'))]))
    for x in range(8, W, 44): s.fill(s.rect(x, 24, x + 3, 74), hexc('c8a050') * .8)
    s.fill(s.rect(112, 26, 298, 66), hexc('2a0f18')); [s.fill(s.rect(x, 26, x + 7, 64), hexc('9a2438') * (1 - .16 * (i % 2))) for i, x in enumerate(list(range(112, 146, 7)) + list(range(264, 298, 7)))]; s.fill(s.rect(110, 25, 300, 28), hexc('c8a050'))
    s.fill(s.rect(104, 62, 306, 72), hexc('7a4a2e')); s.fill(s.rect(104, 62, 306, 64), hexc('b87a4a')); s.fill(s.poly([(186, 28), (224, 28), (250, 62), (160, 62)]), hexc('ffe8b0'), .16, lit=False); s.lamps.append((205, 40, 80, hexc('ffe4a8'), .95))
    s.fill(s.rect(194, 48, 216, 62), hexc('5a3420')); s.fill(s.rect(192, 46, 218, 49), hexc('c8a050')); fig(s, 205, 58, 2.0, arm='up', **KEUM); s.fill(s.rect(210, 38, 215, 41), hexc('8a5a34')); s.fill(s.rect(240, 52, 256, 62), hexc('f4efe2')); s.fill(s.disc(248, 49, 4) | s.rect(250, 48, 256, 50), hexc('9aa8c0')); s.fill(s.rect(254, 49, 255.6, 54), hexc('9aa8c0'))  # 코끼리 저금통
    for i, x in enumerate(range(326, 402, 19)): s.fill(s.rect(x, 58, x + 15, 70), hexc('3a2430')); s.fill(s.rect(x, 57, x + 15, 59), hexc('c8a050')); fig(s, x + 7, 60, 1.4, hair='241c20', coat='2a3048'); s.fill(s.rect(x + 10, 47, x + 12, 51), hexc('f0f0f0'))
    for x in (54, 78): fig(s, x, 73, 1.8, hair='2a2020', coat='f4f4f4', legs='1a1a20'); s.fill(s.rect(x + 2, 60, x + 11, 61.4), hexc('e4ecf4'))
    s.glowfill(s.disc(87, 60, 1.2), hexc('ffffff'), 1.6); s.fill(s.line([(88, 59), (120, 10)]), hexc('ffffff'), .28, lit=False)
    seats(s, 76, 3, seed=211); s.lamps.append((60, 30, 60, hexc('ffd890'), .35)); s.lamps.append((350, 40, 60, hexc('ffd890'), .35)); return s

@scene
def auction_stage():
    """무대 위 상자 셋 앞의 두 사람"""
    s = night_hall(213, .46); s.fill(np.ones((H, W), bool), hexc('240c14'))
    for i, x in enumerate(range(0, W, 13)): s.fill(s.rect(x, 0, x + 13, 66), hexc('8a2034') * (1 - .22 * (i % 2)))
    s.fill(s.rect(0, 0, W, 6), hexc('5a1424')); [s.fill(((s.X - x) / 24) ** 2 + ((s.Y - 6) / 9) ** 2 < 1, hexc('a82a40')) for x in range(20, W, 46)]; [s.fill((np.abs(((s.X - x) / 24) ** 2 + ((s.Y - 6) / 9) ** 2 - 1) < .14) & (s.Y > 6), hexc('d8b060')) for x in range(20, W, 46)]
    s.fill(s.rect(0, 66, W, H), hexc('7a4a2e')); [s.fill(s.line([(VX + k * 14, 66), (VX + k * 34, H)]), hexc('5a3420')) for k in range(-14, 15)]; s.fill(s.rect(0, 66, W, 67.4), hexc('b87a4a'))
    s.fill(s.poly([(180, 0), (230, 0), (330, 88), (80, 88)]), hexc('ffeab8'), .2, lit=False); s.fill(((s.X - 205) / 128) ** 2 + ((s.Y - 86) / 11) ** 2 < 1, hexc('ffe4a8'), .22, lit=False); s.lamps.append((205, 44, 130, hexc('ffe6b0'), 1.0))
    s.fill(s.rect(120, 58, 290, 78), hexc('efe6d4')); s.fill(s.rect(120, 58, 290, 60), hexc('ffffff')); [s.fill(s.poly([(x, 60), (x + 7, 60), (x + 4, 78)]), hexc('d4c8b2'), .7) for x in range(124, 288, 14)]
    box3(s, (150, 205, 260), 58, 1.25); fig(s, 176, 97, 3.0, **TAE); fig(s, 234, 97, 3.1, **HAN); fig(s, 338, 84, 2.5, **KEUM); return s

@scene
def auction_dark():
    """정전: 유리가 비처럼 쏟아지고, 별 사이에서 검은 줄을 타고 흰 가면들이 내려온다"""
    s = night_hall(215, .42); s.fill(np.ones((H, W), bool), hexc('1a1626')); glass_roof(s, 34, broken=(4, 5, 7, 8), stars=110, seed=215, frame='6a5a4a'); s.fill(s.rect(0, 34, W, H), s.vgrad([(34, hexc('241c30')), (H, hexc('120e1a'))]))
    r = rnd(215)
    for x0, x1 in ((137, 205), (239, 307)): hole(s, x0, x1, 34, seed=x0); s.fill(s.poly([(x0 + 4, 34), (x1 - 4, 34), (x1 + 30, 90), (x0 - 30, 90)]), hexc('a8b8ff'), .10, lit=False)
    s.fill(s.rect(110, 60, 300, 70), hexc('3a2630')); s.fill(s.rect(110, 60, 300, 61.4), hexc('6a4a4a')); seats(s, 78, 3, col='3a1a2a', heads=False, seed=215); shards(s, 150, (100, 20, 330, 90), seed=215); shards(s, 60, (40, 72, 380, 100), seed=216, fall=False)
    for i, (x, y, k) in enumerate(((150, 40, 1.6), (176, 58, 2.0), (205, 48, 1.8), (246, 62, 2.1), (270, 44, 1.6), (296, 54, 1.8))):
        s.fill(s.rect(x - .4, 0, x + .7, y - 9 * k), hexc('07070c'), lit=False); fig(s, x, y, k, arm='up', **WHITE); s.glowfill(s.disc(x, y - 8.2 * k, 1.35 * k), hexc('f4f6ff'), .6); s.fill(s.rect(x - 1.1 * k, y - 8.6 * k, x + 1.1 * k, y - 8.1 * k), hexc('0a0a12'), lit=False)
    fx, fy = 78, 66; s.glowfill(s.poly([(fx, fy - 26), (fx + 3, fy - 15), (fx - 3, fy - 15)]), hexc('ffffff'), 1.8); s.fill(s.line([(fx, fy - 16), (fx, fy + 12)], 2), hexc('c8b8a0')); s.fill(s.poly([(fx, fy - 13), (fx + 12, fy - 9), (fx + 9, fy - 6), (fx, fy - 10)]), hexc('e83a3a')); fig(s, fx + 7, fy + 14, 2.4, **YUAN); twin(s, fx + 7, fy + 14, 2.4); s.lamps.append((fx, fy - 18, 90, hexc('f4f6ff'), 1.2))
    crowd(s, [(30, 92, 2.0), (52, 95, 2.1), (108, 94, 2.0), (330, 92, 2.0), (354, 95, 2.1), (380, 92, 2.0)], cols=('2a2436', '1e2436', '30242e'), seed=215); return s

@scene
def auction_ruin():
    """정전 뒤의 경매장: 뚫린 천장으로 보이는 별, 붉은 비상등, 유리 조각, 탁자 위 상자 하나"""
    s = night_hall(217, .52); s.fill(np.ones((H, W), bool), hexc('2a1a26')); glass_roof(s, 32, broken=(3, 4, 5, 7, 8), stars=130, seed=217, frame='8a744a'); s.fill(s.rect(0, 32, W, 66), s.vgrad([(32, hexc('4a2230')), (66, hexc('2e141e'))]))
    for x0, x1 in ((103, 205), (239, 307)): hole(s, x0, x1, 32, seed=x0); s.fill(s.poly([(x0 + 4, 32), (x1 - 4, 32), (x1 + 26, 92), (x0 - 26, 92)]), hexc('b8c4ff'), .12, lit=False)
    s.fill(s.rect(0, 66, W, H), hexc('5a3626')); [s.fill(s.line([(VX + k * 14, 66), (VX + k * 34, H)]), hexc('422418')) for k in range(-14, 15)]; s.fill(s.rect(0, 66, W, 67.4), hexc('8a5a3a'))
    for x in (22, 388): s.fill(s.rect(x - 6, 38, x + 6, 43), hexc('2a1418')); s.glowfill(s.rect(x - 5, 39, x + 5, 42), hexc('ff4a3a'), 1.2); s.lamps.append((x, 42, 70, hexc('ff5a4a'), .7))
    for x, a in ((66, 1), (112, -1), (308, 1), (350, -1)): s.fill(s.poly([(x, 84), (x + 18 * a, 80), (x + 20 * a, 88), (x + 2 * a, 92)]), hexc('8a2438')); s.fill(s.line([(x + 18 * a, 80), (x + 27 * a, 74)]) | s.line([(x + 20 * a, 88), (x + 30 * a, 86)]), hexc('c8a050'))
    s.fill(s.poly([(268, 92), (292, 70), (298, 76), (276, 96)]), hexc('e8ecf4')); s.fill(s.line([(284, 82), (291, 88)], 1), hexc('2a1a26'))  # 두 동강 난 재단기 날
    s.fill(s.rect(172, 74, 236, 77), hexc('c8a878')); s.fill(s.rect(172, 74, 236, 75), hexc('f0dcb4')); s.fill(s.rect(177, 77, 181, 94) | s.rect(227, 77, 231, 94), hexc('6a4028')); box3(s, (190,), 74, 1.3); s.lamps.append((204, 62, 46, hexc('fff0d0'), .9))
    for dx, a in ((-3.4, -1), (3.4, 1)): m = (((s.X - 219 - dx) / 6) ** 2 + ((s.Y - 66.5) / 7) ** 2 < 1) & ((s.X - 219 - dx) * a > -1.2); s.fill(m, hexc('f8faff'), lit=False); s.fill(m & (np.abs(s.Y - 65) < 1), hexc('14141c'), lit=False)  # 갈라진 가면
    shards(s, 170, (10, 70, 400, 101), seed=217, fall=False); s.lamps.append((205, 60, 90, hexc('c8d4ff'), .7)); fig(s, 150, 95, 2.6, **TAE); fig(s, 252, 95, 2.7, **HAN); fig(s, 108, 88, 2.3, **YUAN); twin(s, 108, 88, 2.3); s.fill(s.line([(117, 88), (117, 58)], 1), hexc('c8b8a0')); s.fill(s.poly([(118, 61), (126, 64), (118, 66)]), hexc('e83a3a')); return s

@scene
def auction_vault():
    """무대 뒤 보관실: 계기판 벽, 흰 천 위의 똑같은 상자 셋"""
    s = Scene('labc', 219); s.t = dict(s.t, amb=.66, ambc=(.94, .97, 1.04), wall='8a8c94', wall2='6a6c76', floor='5e6068', ceil='3e4048', trim='4a4c56'); s.room(bx0=84, bx1=326, by0=8, by1=62, windows=0, floor_kind='tiles')
    for i, x in enumerate((108, 134, 160, 250, 276, 302)): s.fill(s.disc(x, 24, 8), hexc('3a3c46')); s.fill(s.disc(x, 24, 6.6), hexc('f4f2ea')); a = -2.4 + i * .5; s.fill(s.line([(x, 24), (x + 5 * np.cos(a), 24 + 5 * np.sin(a))]), hexc('c83a3a')); s.fill(s.rect(x - 6, 36, x + 6, 40), hexc('1c1f28')); s.fill(s.rect(x - 4, 37.4, x + 3, 38.6), hexc('6af0b0'), lit=False)
    s.fill(s.rect(186, 14, 224, 62), hexc('5a5e6a')); s.fill(s.rect(189, 17, 221, 62), hexc('767b88')); s.fill(s.disc(205, 38, 7), hexc('4a4e5a')); s.fill(np.abs(np.hypot(s.X - 205, s.Y - 38) - 6) < 1, hexc('c8ccd4')); [s.fill(s.line([(205, 38), (205 + 9 * np.cos(a), 38 + 9 * np.sin(a))]), hexc('c8ccd4')) for a in (0.4, 2.5, 4.6)]
    s.fill(s.rect(110, 68, 300, 86), hexc('d8d4ca')); s.fill(s.rect(110, 68, 300, 70), hexc('fbf8f0')); [s.fill(s.poly([(x, 70), (x + 7, 70), (x + 4, 86)]), hexc('b8b2a4'), .7) for x in range(114, 298, 14)]; box3(s, (142, 205, 268), 68, 1.35)
    for x in (142, 205, 268): s.fill(s.poly([(x - 8, 0), (x + 8, 0), (x + 22, 68), (x - 22, 68)]), hexc('ffffff'), .12, lit=False); s.lamps.append((x, 40, 44, hexc('f4f8ff'), .5))
    fig(s, 78, 96, 2.8, **TAE); fig(s, 352, 92, 2.6, **KEUM); return s

@scene
def auction_dock():
    """지하 하역장: 구름 도장이 찍힌 궤짝 더미, 시동 걸린 냉동 트럭, 반쯤 올라간 셔터"""
    s = Scene('spn', 221); s.t = dict(s.t, wall='4a4c58', wall2='383a46', floor='3c3e48', ceil='22242e', trim='c8a040', amb=.5); s.room(bx0=86, bx1=324, by0=8, by1=62, windows=0, floor_kind='tiles')
    s.fill(s.rect(214, 14, 316, 62), hexc('0c1024')); s.fill(s.rect(214, 14, 316, 38), hexc('6a7080')); [s.fill(s.rect(214, y, 316, y + 1), hexc('4a5060')) for y in range(16, 38, 3)]; s.fill(s.rect(214, 38, 316, 40), hexc('c8a040')); s.fill(s.rect(210, 12, 214, 62) | s.rect(316, 12, 320, 62), hexc('c8a040')); s.fill((s.rect(210, 12, 214, 62) | s.rect(316, 12, 320, 62)) & (((s.X + s.Y).astype(int) // 4) % 2 == 0), hexc('1c1c22'))
    for x in (236, 288): s.glowfill(s.disc(x, 58, 1.4), hexc('ffd890'), .9)
    tx = 300; s.fill(s.rect(tx - 34, 46, tx + 52, 84), hexc('dfe4ea')); s.fill(s.rect(tx - 34, 46, tx + 52, 49), hexc('ffffff')); s.fill(s.rect(tx - 34, 66, tx + 52, 70), hexc('5a90c0')); s.fill(s.poly([(tx - 58, 84), (tx - 58, 66), (tx - 48, 56), (tx - 34, 56), (tx - 34, 84)]), hexc('c4ccd6')); s.fill(s.poly([(tx - 55, 66), (tx - 47, 58), (tx - 38, 58), (tx - 38, 66)]), hexc('1c2434')); s.glowfill(s.rect(tx - 60, 74, tx - 56, 78), hexc('fff0c0'), 1.4); s.lamps.append((tx - 70, 78, 70, hexc('fff0c8'), .9)); s.fill(s.poly([(tx - 60, 74), (tx - 60, 78), (tx - 130, 92), (tx - 130, 74)]), hexc('fff0c8'), .13, lit=False)
    for x in (tx - 46, tx + 12, tx + 38): s.fill(s.disc(x, 86, 6), hexc('17181e')); s.fill(s.disc(x, 86, 2.6), hexc('8a90a0'))
    def crate(x, y, w=30, h=20):
        s.fill(s.rect(x, y, x + w, y + h), hexc('9a7448')); s.fill(s.rect(x, y, x + w, y + 2) | s.rect(x, y + h - 2, x + w, y + h), hexc('b88e5c')); s.fill(s.rect(x, y, x + 2, y + h) | s.rect(x + w - 2, y, x + w, y + h), hexc('7a5a36'))
        cx, cy = x + w / 2, y + h / 2; s.fill(s.disc(cx - 4, cy + 1, 3) | s.disc(cx, cy - 1, 4) | s.disc(cx + 4, cy + 1, 3), hexc('f0ece0'), .9); s.fill(np.maximum(np.abs(s.X - cx - 4), np.abs(s.Y - cy - 3)) < 3.2, hexc('3a8a78'), .9)
    for x, y in ((8, 76), (42, 78), (12, 55), (74, 80), (46, 57), (18, 34)): crate(x, y)
    s.glowfill(s.rect(140, 9, 176, 11), hexc('e8f0ff'), .8); s.lamps.append((158, 12, 80, hexc('dfe8ff'), .7)); s.glowfill(s.rect(112, 22, 130, 28), hexc('3ad08a'), .7); s.fill(s.rect(116, 24, 126, 26), hexc('e8fff4'), lit=False)
    fig(s, 126, 92, 2.6, **YUAN); twin(s, 126, 92, 2.6); s.fill(s.line([(119, 92), (119, 60)], 1), hexc('c8b8a0')); s.glowfill(s.poly([(117.4, 60), (121, 60), (119, 53)]), hexc('ffffff'), .8); s.fill(s.poly([(120, 63), (128, 66), (120, 68)]), hexc('e83a3a')); return s

@scene
def auction_box():
    """2층 박스석: 벨벳 의자 하나, 사탕 접시, 난간 너머 아래로 보이는 무대"""
    s = night_hall(223, .5); s.fill(np.ones((H, W), bool), hexc('3a1a26')); glass_roof(s, 14, stars=60, seed=223)
    s.fill(s.rect(0, 14, W, 70), s.vgrad([(14, hexc('4a2230')), (70, hexc('2a101a'))])); s.fill(s.rect(150, 22, 330, 50), hexc('240c14')); [s.fill(s.rect(x, 22, x + 5, 48), hexc('8a2034') * (1 - .18 * (i % 2))) for i, x in enumerate(list(range(150, 175, 5)) + list(range(305, 330, 5)))]
    s.fill(s.rect(144, 48, 336, 54), hexc('8a5636')); s.lamps.append((240, 34, 80, hexc('ffe4a8'), .9)); s.fill(s.poly([(228, 22), (252, 22), (272, 48), (208, 48)]), hexc('ffe8b0'), .2, lit=False); s.fill(s.rect(236, 40, 246, 48), hexc('5a3420')); s.fill(s.rect(235, 39, 247, 41), hexc('c8a050')); fig(s, 241, 46, 1.2, **KEUM)
    r = rnd(223)
    for j in range(3):
        for x in range(140 + j * 3, 344, 9): s.fill(s.disc(x + r.uniform(-1, 1), 58 + j * 4.4, 1.7), hexc(['1c1a20', '3a2a22', '8a8a90', '26262e'][int(r.integers(4))]))
    s.fill(s.rect(0, 72, W, 82), hexc('6a1e30')); s.fill(s.rect(0, 70, W, 73) | s.rect(0, 81, W, 83), hexc('c8a050')); [s.fill(s.disc(x, 77, 2), hexc('c8a050')) for x in range(14, W, 26)]; s.fill(s.rect(0, 83, W, H), hexc('4a1622'))
    for x0, a in ((0, 1), (W, -1)): [s.fill(s.poly([(x0 + a * (i * 11), 0), (x0 + a * (i * 11 + 11), 0), (x0 + a * (i * 5 + 10), 72), (x0 + a * i * 6, 72)]), hexc('9a2438') * (1 - .2 * (i % 2))) for i in range(6)]; s.fill(s.rect(min(x0, x0 + a * 40), 50, max(x0, x0 + a * 40), 53), hexc('d8b060'))
    s.fill(s.rect(80, 62, 122, 96), hexc('a82a40')); s.fill(s.rect(78, 60, 124, 63) | s.rect(78, 60, 81, 97) | s.rect(121, 60, 124, 97), hexc('d8b060')); fig(s, 101, 97, 3.2, **HAN)
    s.fill(s.rect(136, 84, 162, 86), hexc('d8b060')); s.fill(s.rect(148, 86, 150, 100), hexc('b8924a')); s.fill(((s.X - 149) / 9) ** 2 + ((s.Y - 82) / 2) ** 2 < 1, hexc('eef2f6')); [s.fill(s.disc(143 + i * 3, 80, 1.6), hexc(['e84a5a', 'f4d060', '8ad0a0', 'c88af0', 'f49ab8'][i])) for i in range(5)]; return s

@scene
def cheongdam_night():
    """깊은 밤 청담 북쪽 골목: 천장이 깨진 유리 건물, 구급차 두 대, 담요를 두른 손님들"""
    s = Scene('spn', 225); s.sky(horizon=60, cloud_y=(8, 24)); s.skyline(60, 26, 225, .4, 'b2', .1, wins=70); s.fill(s.rect(0, 60, W, H), hexc('30344a'))
    s.fill(s.rect(136, 14, 300, 66), hexc('2a3454')); [s.fill(s.rect(x, 18, x + 14, 64), hexc('3a4a78')) for x in range(140, 298, 18)]; [s.fill(s.rect(136, y, 300, y + 1), hexc('8a96b8')) for y in (17, 32, 48)]; r = rnd(225)
    for _ in range(34): x, y = 140 + int(r.integers(0, 9)) * 18, 20 + int(r.integers(0, 3)) * 15; s.glowfill(s.rect(x + 1, y, x + 13, y + 11), hexc('ffdca0'), .07)
    s.fill(s.poly([(132, 15), (218, 2), (304, 15)]), hexc('5a6a98')); s.fill(s.poly([(188, 14), (194, 0), (244, 0), (250, 14)]), hexc('141c42'), lit=False); [s.fill(s.poly([(188 + i * 7, 15), (194 + i * 7, 15), (190 + i * 7 + (i % 3), 15 - (4, 9, 6)[i % 3])]), hexc('a8bce8'), lit=False) for i in range(9)]; [s.fill(s.line([(x, 14), (x + 3, 3)]), hexc('8a96b8'), lit=False) for x in (206, 230)]; s.fill(s.rect(206, 52, 232, 66), hexc('10142c')); s.glowfill(s.rect(208, 46, 230, 50), hexc('ffd890'), .7)
    s.fill(s.rect(0, 66, W, 68), hexc('5a6080')); s.fill(s.rect(0, 84, W, H) & ((s.X.astype(int) % 46) < 24) & (s.Y > 90) & (s.Y < 92), hexc('c8ccd8'))
    for x0 in (22, 322):
        s.fill(s.rect(x0, 54, x0 + 62, 80), hexc('eef0f4')); s.fill(s.rect(x0, 66, x0 + 62, 69), hexc('e84a3a')); s.fill(s.rect(x0 + 6, 57, x0 + 20, 64), hexc('2a3a5a')); s.fill(s.rect(x0 + 34, 58, x0 + 44, 62) | s.rect(x0 + 37, 55, x0 + 41, 65), hexc('e84a3a')); s.glowfill(s.rect(x0 + 24, 51, x0 + 34, 54), hexc('ff4a4a'), 1.6); s.lamps.append((x0 + 29, 50, 60, hexc('ff5a5a'), .8)); [s.fill(s.disc(x, 80, 5), hexc('15161e')) for x in (x0 + 13, x0 + 49)]
    for i, x in enumerate((112, 130, 262, 280, 298)): fig(s, x, 84, 2.0, hair=['8a8a90', '241c20', '3a2a22', '1c1a20', '5a4030'][i], coat=['c88a5a', 'c88a5a', '7a9ac8', '7a9ac8', 'c8b47a'][i], legs='1e1e2a')
    s.fill(s.rect(176, 26, 177.6, 86), hexc('5a6080')); s.glowfill(s.disc(177, 25, 3), hexc('ffe0a0'), 1.4); s.lamps.append((177, 27, 80, hexc('ffd890'), 1.0)); fig(s, 186, 90, 2.3, **YUAN); twin(s, 186, 90, 2.3); s.fill(s.line([(194, 90), (194, 60)], 2), hexc('5a4a5a')); s.fill(s.poly([(195, 63), (203, 66), (195, 69)]), hexc('e83a3a'))
    fig(s, 236, 90, 2.4, **KEUM); shards(s, 60, (140, 68, 300, 90), seed=225, fall=False); return s

VARIANTS = {}

def main():
    import main_kit
    os.makedirs(sys.argv[1], exist_ok=True); only = sys.argv[2:]
    for name, f in S2.items():
        if only and name not in only: continue
        main_kit.SWAP.clear(); f().finish(f'{sys.argv[1]}/{name}.png'); print('ok', name)

if __name__ == '__main__': main()
