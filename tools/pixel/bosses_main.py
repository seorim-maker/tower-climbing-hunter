# 본 게임 전투 그림. 사용: python3 tools/pixel/bosses_main.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
import scenes_main1 as M1
import scenes_main3 as M3
import scenes_main4 as M4
import scenes_main5 as M5
from scenes import tear, bare_tree
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def car_serpent():
    """물에 잠긴 폐역의 객차뱀: 객차 여러 칸이 이어진 몸, 앞유리가 통째로 벌어지는 입"""
    s = Scene('sunk', 501); M1.platform(s, 84); s.fill(np.ones((H, W), bool), hexc('06100f'), .45); r = rnd(501)
    path = [(398, 30), (356, 22), (312, 30), (276, 50), (300, 74), (346, 82), (388, 74)]
    for i, (x, y) in enumerate(path[::-1]):  # 꼬리 쪽 객차
        k = .8 + i * .05; a = [(-20, -9), (20, -9), (22, 9), (-22, 9)]; s.fill(s.poly([(x + px * k, y + py * k) for px, py in a]), hexc('8a9a94')); s.fill(s.poly([(x + px * k, y + py * k) for px, py in ((-20, -9), (20, -9), (20, -6), (-20, -6))]), hexc('b4c4bc')); s.fill(s.rect(x - 20 * k, y + 4 * k, x + 20 * k, y + 7 * k), hexc('3aa06a'))
        for j in range(3): s.glowfill(s.rect(x - 16 * k + j * 11 * k, y - 4 * k, x - 9 * k + j * 11 * k, y + 2 * k), hexc('ffe8a0'), .8)
        s.lamps.append((x, y, 34, hexc('ffe0a0'), .4))
    hx, hy = 190, 46  # 머리: 벌어진 앞칸
    s.fill(s.poly([(hx + 92, 30), (hx + 40, 12), (hx - 20, 8), (hx - 58, 20), (hx - 62, 32), (hx + 20, 40), (hx + 92, 58)]), hexc('a4b4ae')); s.fill(s.poly([(hx + 92, 58), (hx + 20, 52), (hx - 50, 74), (hx - 46, 86), (hx + 10, 90), (hx + 70, 78)]), hexc('8c9c96'))
    s.fill(s.poly([(hx + 40, 12), (hx - 20, 8), (hx - 58, 20), (hx - 56, 23), (hx - 18, 13), (hx + 42, 16)]), hexc('dce8e2')); s.fill(s.poly([(hx + 92, 40), (hx + 18, 34), (hx - 60, 30), (hx - 48, 76), (hx + 20, 56), (hx + 92, 52)]), hexc('0a1414'))
    for i in range(12):  # 이빨이 된 좌석
        x = hx - 52 + i * 9; s.fill(s.poly([(x, 30 + i * .3), (x + 7, 30 + i * .3), (x + 5, 39 - i * .3), (x + 2, 39 - i * .3)]), hexc('5ab88a')); s.fill(s.poly([(x + 6, 74 - i * 2), (x + 13, 72 - i * 2), (x + 11, 63 - i * 1.4), (x + 8, 63 - i * 1.4)]), hexc('4aa07a'))
    for i in range(3): s.glowfill(s.rect(hx - 20 + i * 26, 44, hx - 4 + i * 26, 46), hexc('eafff4'), 1.4)
    s.lamps.append((hx + 10, 46, 80, hexc('d8ffee'), 1.0))
    for x in (hx - 44, hx - 8): s.glowfill(s.poly([(x, 17), (x + 14, 14), (x + 14, 20), (x + 2, 23)]), hexc('ff4a30'), 1.4); s.lamps.append((x + 7, 18, 40, hexc('ff5a3a'), .9))
    s.fill(s.rect(hx + 24, 20, hx + 70, 26), hexc('1a2a28')); s.fill(s.rect(hx + 28, 22, hx + 66, 24) & (s.X.astype(int) % 7 < 5), hexc('ffb040'), lit=False)
    s.glowfill(s.rect(hx + 84, 42, hx + 92, 50), hexc('ffffff'), 1.6)  # 목 안의 흰 종이
    for i in range(24): x = hx - 60 + r.uniform(0, 150); s.fill(s.line([(x, 88), (x + r.uniform(-3, 3), 88 - r.uniform(3, 11))]), hexc('8ae8d0'), .8, lit=False)
    scraps(s, 90, (0, 84, W, H), seed=5); fig(s, 58, 83, 2.2, **TAE); fig(s, 92, 81, 2.3, **HAN); s.indoor = True; return s

@boss
def gate_hermit():
    """난지 캠핑장 게이트: 텐트를 등에 진 소라게"""
    s = Scene('spd', 503); s.sky(horizon=58, cloud_y=(10, 28)); s.skyline(58, 40, 503, .5, 'b2', .06); river(s, 56, 66); s.fill(s.rect(0, 66, W, H), hexc('6a6248')); s.fill(s.rect(0, 66, W, H) & (s.noise(5, 2, 2, seed=5) > .58), hexc('7e7654'), .8)
    for x, c in ((40, 'c85a3a'), (352, '3a7a9a'), (92, 'd8a840')): s.fill(s.poly([(x - 18, 76), (x + 18, 76), (x, 56)]), hexc(c)); s.fill(s.poly([(x - 5, 76), (x + 5, 76), (x, 62)]), hexc('2a1e28'))
    cx = 214; s.fill(s.poly([(cx - 52, 66), (cx + 60, 66), (cx + 12, 6), (cx - 6, 6)]), hexc('e87a3a')); s.fill(s.poly([(cx + 60, 66), (cx + 12, 6), (cx + 4, 66)]), hexc('b85424')); s.fill(s.poly([(cx - 24, 66), (cx + 6, 66), (cx - 2, 22)]), hexc('2a1420')); s.glowfill(s.poly([(cx - 14, 64), (cx - 2, 64), (cx - 5, 44)]), hexc('ffc860'), 1.0)
    for x0, y0, x1, y1 in ((cx + 12, 6, cx + 96, 74), (cx - 6, 6, cx - 86, 76)): s.fill(s.line([(x0, y0), (x1, y1)]), hexc('f4ead0')); s.fill(s.rect(x1 - 2, y1 - 3, x1 + 2, y1 + 4), hexc('c8ccd4'))
    s.fill(((s.X - cx + 6) / 42) ** 2 + ((s.Y - 72) / 13) ** 2 < 1, hexc('b84a3a')); s.fill((((s.X - cx + 6) / 42) ** 2 + ((s.Y - 72) / 13) ** 2 < 1) & (s.Y < 68), hexc('d86a50'))
    for sg in (-1, 1):
        for k in range(3): s.fill(s.line([(cx - 6 + sg * (24 + k * 8), 76), (cx - 6 + sg * (42 + k * 12), 72 - k * 2), (cx - 6 + sg * (50 + k * 14), 92)], 3), hexc('a83e30'))
        s.fill(s.line([(cx - 6 + sg * 14, 64), (cx - 6 + sg * 18, 52)], 2), hexc('d86a50')); s.glowfill(s.disc(cx - 6 + sg * 18, 50, 3.4), hexc('ffffff'), .5); s.fill(s.disc(cx - 6 + sg * 18, 50, 1.6), hexc('1a1a22'), lit=False)
    s.fill(s.disc(cx - 74, 66, 13), hexc('c85440')); s.fill(s.poly([(cx - 90, 62), (cx - 70, 66), (cx - 90, 70)]), hexc('6a6248')); s.fill(s.disc(cx + 62, 72, 8), hexc('c85440')); s.fill(s.poly([(cx + 74, 69), (cx + 60, 72), (cx + 74, 75)]), hexc('6a6248'))
    for x in (cx - 40, cx + 30): s.glowfill(s.disc(x, 30, 3), hexc('ffd880'), 1.3); s.lamps.append((x, 30, 50, hexc('ffd880'), .8))
    return s

@boss
def gate_glassdeer():
    """선유도 게이트: 유리 온실의 유리 사슴 (진짜 하나, 비친 것 여럿)"""
    s = Scene('sp', 505); s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('8ab8c8')), (60, hexc('d8ece4')), (H, hexc('a8c8a8'))]), lit=False)
    for k in range(9): x = k * 52 - 4; s.fill(s.rect(x, 0, x + 2, 74), hexc('e8f4f0')); s.fill(s.line([(x, 0), (x + 26, 20), (x + 52, 0)]), hexc('e8f4f0'))
    s.fill(s.rect(0, 36, W, 38), hexc('e8f4f0')); s.fill(s.rect(0, 74, W, H), hexc('7aa07a')); r = rnd(505)
    for i in range(60): x = r.uniform(0, W); y = 74 + r.uniform(0, 26); s.fill(s.line([(x, y), (x + r.uniform(-5, 5), y - r.uniform(5, 16))]), hexc(['4a8a5a', '6ab06a', '3a7a5a'][i % 3]))
    def deer(cx, by, k, a, glow):
        c1, c2 = hexc('d8f4ff'), hexc('8ac4e4'); m = s.poly([(cx - 22 * k, by - 32 * k), (cx + 14 * k, by - 34 * k), (cx + 20 * k, by - 26 * k), (cx + 14 * k, by - 18 * k), (cx - 20 * k, by - 18 * k)])
        for lx in (-18, -12, 8, 14): m |= s.poly([(cx + lx * k, by - 20 * k), (cx + (lx + 4) * k, by - 20 * k), (cx + (lx + 2.6) * k, by), (cx + (lx + 1) * k, by)])
        m |= s.poly([(cx + 10 * k, by - 32 * k), (cx + 20 * k, by - 28 * k), (cx + 28 * k, by - 50 * k), (cx + 20 * k, by - 52 * k)]) | s.poly([(cx + 19 * k, by - 54 * k), (cx + 29 * k, by - 55 * k), (cx + 39 * k, by - 48 * k), (cx + 27 * k, by - 45 * k)])
        s.fill(m, c1, a, lit=False); s.fill(m & (((s.X + s.Y * 2).astype(int) // max(2, int(6 * k))) % 3 == 0), c2, a, lit=False); s.fill(m & (((s.X * 2 - s.Y).astype(int) // max(2, int(5 * k))) % 5 == 0), hexc('ffffff'), a, lit=False)
        ant = np.zeros((H, W), bool)
        for sg in (-1, 1):
            bx = cx + 23 * k; ant |= s.line([(bx, by - 54 * k), (bx + sg * 9 * k, by - 66 * k), (bx + sg * 7 * k, by - 80 * k)], max(1, int(2 * k))) | s.line([(bx + sg * 9 * k, by - 66 * k), (bx + sg * 18 * k, by - 72 * k)], max(1, int(1.6 * k))) | s.line([(bx + sg * 8 * k, by - 73 * k), (bx + sg * 15 * k, by - 82 * k)])
        s.fill(ant, hexc('f4fcff'), a, lit=False); s.fill(s.disc(cx + 29 * k, by - 51 * k, 1.4 * k), hexc('2a5a8a' if not glow else 'e85a7a'), a, lit=False)
        if glow: s.emis = np.where((m | ant)[..., None], hexc('d8f4ff') * .35, s.emis); s.lamps.append((cx, by - 36, 80, hexc('d8f4ff'), .6))
    deer(66, 84, .62, .45, False); deer(338, 86, .7, .5, False); deer(286, 80, .48, .3, False); deer(196, 97, 1.12, .95, True); return s

@boss
def gate_waterhorse():
    """잠수교 게이트: 강물로 된 말. 불어난 물과 밸브"""
    s = Scene('spd', 507); s.sky(horizon=44, cloud_y=(8, 20)); s.skyline(46, 24, 507, .5, 'b2', .08, wins=20); s.fill(s.rect(0, 30, W, 40), hexc('6a5a72')); s.fill(s.rect(0, 30, W, 32), hexc('9a86a0'))
    for x in range(12, W, 62): s.fill(s.rect(x, 40, x + 12, 80), hexc('54465e'))
    river(s, 62, H, .8); cx = 208; r = rnd(507)
    b = s.poly([(cx - 70, H), (cx - 64, 62), (cx - 34, 44), (cx + 16, 44), (cx + 34, 26), (cx + 54, 12), (cx + 72, 18), (cx + 86, 32), (cx + 82, 40), (cx + 62, 38), (cx + 52, 60), (cx + 58, H)])
    s.fill(b, s.vgrad([(10, hexc('9ae0f0')), (50, hexc('4a9ac4')), (H, hexc('24507e'))]), lit=False); s.fill(b & (s.noise(16, 3, 2, seed=5) > .56), hexc('d8f8ff'), .8, lit=False); s.fill(b & (s.noise(10, 4, 2, seed=8) < .34), hexc('2a6a9a'), .7, lit=False)
    for i in range(12): x = cx + 44 - i * 8; y = 14 + i * 3.4; s.fill(s.poly([(x, y), (x + 9, y + 3), (x - 12 - r.uniform(0, 9), y + 8 - r.uniform(0, 14))]), hexc('f0fcff'), .9, lit=False)  # 물보라 갈기
    s.glowfill(s.disc(cx + 68, 24, 2.2), hexc('fff4a0'), 1.6); s.lamps.append((cx + 60, 30, 90, hexc('a8e8ff'), .7)); s.fill(s.poly([(cx + 50, 13), (cx + 56, 3), (cx + 60, 14)]) | s.poly([(cx + 60, 14), (cx + 67, 5), (cx + 68, 16)]), hexc('b8ecf8'), lit=False)
    for lx, up in ((-54, 0), (28, 16)): s.fill(s.poly([(cx + lx, 70), (cx + lx + 12, 70), (cx + lx + (30 if up else 6), 92 - up), (cx + lx + (24 if up else 0), 96 - up)]), hexc('6ac0e0'), lit=False)
    for _ in range(70): x, y = cx + r.normal(0, 70), r.uniform(20, 98); s.fill(s.rect(x, y, x + 1, y + 1), hexc('e8fcff'), lit=False)
    for x in (52, 356): s.fill(s.rect(x - 3, 66, x + 3, 88), hexc('8a4a3a')); s.fill(np.abs(np.hypot(s.X - x, s.Y - 64) - 9) < 1.8, hexc('e85a3a')); s.fill(s.rect(x - 9, 63, x + 9, 65) | s.rect(x - 1, 55, x + 1, 73), hexc('e85a3a'))  # 배수 밸브
    return s

@boss
def gate_blossom():
    """윤중로 게이트: 졸음을 뿌리는 벚나무"""
    s = Scene('spn', 509); s.sky(horizon=60, cloud_y=(10, 24)); s.skyline(62, 40, 509, .5, 'b2', .06, wins=40); s.fill(s.rect(0, 64, W, H), hexc('2e2c44')); s.fill(s.rect(0, 64, W, H) & (s.noise(5, 2, 2, seed=5) > .5), hexc('c890b0'), .7); cx = 206; r = rnd(509)
    s.fill(s.poly([(cx - 26, 98), (cx - 12, 62), (cx - 9, 34), (cx + 9, 34), (cx + 13, 62), (cx + 30, 98)]), hexc('4a3040')); s.fill(s.poly([(cx + 2, 34), (cx + 9, 34), (cx + 13, 62), (cx + 30, 98), (cx + 10, 98)]), hexc('352232'))
    for a, l in ((-2.8, 96), (-2.4, 74), (-1.9, 44), (-1.2, 46), (-.75, 76), (-.35, 98)): s.fill(s.line([(cx, 46), (cx + np.cos(a) * l * .55, 40 + np.sin(a) * l * .34), (cx + np.cos(a) * l, 42 + np.sin(a) * l * .40)], 4), hexc('4a3040'))
    for i in range(150): a, d = r.uniform(0, 6.28), r.uniform(0, 1) ** .55; x, y = cx + np.cos(a) * d * 116, 26 + np.sin(a) * d * 25; s.fill(s.disc(x, y, r.uniform(3, 6.4)), hexc(['f8c0d8', 'f0a0c4', 'ffdcea', 'e088b0'][i % 4]), .95)
    s.emis += (np.clip(1 - np.hypot((s.X - cx) / 120, (s.Y - 26) / 30), 0, 1))[..., None] * hexc('f0a0c4') * .22; s.lamps.append((cx, 40, 150, hexc('ffb0d4'), .9))
    for sg in (-1, 1): s.fill(s.line([(cx + sg * 8 - 4, 56), (cx + sg * 8, 58), (cx + sg * 8 + 4, 56)]), hexc('ffe0a0'), lit=False); s.glowfill(s.line([(cx + sg * 8 - 4, 56), (cx + sg * 8, 58), (cx + sg * 8 + 4, 56)]), hexc('ffe0a0'), 1.0)  # 감은 눈
    s.fill(((s.X - cx) / 4) ** 2 + ((s.Y - 69) / 3.4) ** 2 < 1, hexc('1a0e18')); [s.fill(s.rect(cx + 34 + i * 9, 50 - i * 7, cx + 39 + i * 9 + i, 51 - i * 7) | s.line([(cx + 38 + i * 9 + i, 51 - i * 7), (cx + 34 + i * 9, 55 - i * 6)]) | s.rect(cx + 34 + i * 9, 55 - i * 6, cx + 39 + i * 9 + i, 56 - i * 6), hexc('fff4fa'), .9, lit=False) for i in range(3)]
    for _ in range(170): x, y = r.uniform(0, W), r.uniform(10, H); s.fill(s.rect(x, y, x + 1 + (r.random() < .4), y + 1), hexc('ffd8e8'), .9, lit=False)
    for x in (54, 78, 340, 364): fig(s, x, 97, 1.6, coat=['5a6a8a', '8a6a5a'][x % 2]) if False else s.fill(s.rect(x - 9, 93, x + 9, 97), hexc('4a5470'))  # 잠든 사람들
    for x in (54, 78, 340, 364): s.fill(s.disc(x - 10, 94, 2.6), hexc('e6c6ac'))
    return s

# ----- 2챕터: 흰 가면 -----
def mask_man(s, x, y, k, lean=0.0, free=(0, 0), glow=.35):
    """검은 정장, 흰 장갑, 눈 자리에 검은 줄 하나만 그어진 흰 가면. y는 발끝, k=1이면 키 80쯤"""
    P = lambda pts: s.poly([(x + (px + lean * (-py) / 60) * k, y + py * k) for px, py in pts])
    s.fill(P([(-11, 0), (-9, -32), (-1, -32), (-2, 0)]) | P([(2, 0), (1, -32), (9, -32), (12, 0)]), hexc('15161e')); s.fill(P([(-13, 0), (-13, -4), (-1, -4), (-1, 0)]) | P([(1, 0), (1, -4), (14, -4), (14, 0)]), hexc('0b0b11'))
    s.fill(P([(-13, -24), (-16, -58), (-9, -63), (9, -63), (16, -58), (13, -24)]), hexc('1c1d27')); s.fill(P([(4, -24), (6, -62), (9, -63), (16, -58), (13, -24)]), hexc('12131b'))
    s.fill(P([(-5, -62), (5, -62), (0, -42)]), hexc('e8ecf4')); s.fill(P([(-1.6, -61), (1.6, -61), (2.2, -48), (0, -43), (-2.2, -48)]), hexc('0d0d14')); s.fill(P([(-9, -63), (-5, -62), (0, -42), (-4, -46)]) | P([(9, -63), (5, -62), (0, -42), (4, -46)]), hexc('2c2e3c'))
    hx, hy = x + lean * 72 / 60 * k, y - 72 * k
    s.fill(((s.X - hx) / (9.4 * k)) ** 2 + ((s.Y - hy) / (11.6 * k)) ** 2 < 1, hexc('0e0e16')); m = ((s.X - hx) / (7.6 * k)) ** 2 + ((s.Y - hy - 1 * k) / (10 * k)) ** 2 < 1
    s.fill(m, hexc('f4f6fc'), lit=False); s.fill(m & (s.X > hx + 3 * k), hexc('c4cce0'), lit=False); s.fill(m & (np.abs(s.Y - hy + .6 * k) < 1.15 * k), hexc('0a0a12'), lit=False); s.emis = np.where(m[..., None], hexc('dfe6ff') * glow, s.emis)
    return hx, hy

def arm(s, pts, w, glove=True):
    s.fill(s.line(pts, w), hexc('1c1d27')); gx, gy = pts[-1]
    if glove: s.fill(s.disc(gx, gy, w * .62), hexc('f4f6fc'), lit=False)

def big_blade(s, pts, edge, seed=1):
    """문짝만 한 종이 재단기 날. edge: 날이 선 변 (희게 빛난다), 나머지는 푸른 쇳빛"""
    m = s.poly(pts); s.fill(m, hexc('8a98b4'), lit=False); n = s.noise(40, 2, 2, seed=seed); s.fill(m & (n > .55), hexc('a4b2cc'), .9, lit=False)
    (ax, ay), (bx, by) = edge; L = np.hypot(bx - ax, by - ay); d = np.abs((by - ay) * (s.X - ax) - (bx - ax) * (s.Y - ay)) / L  # 날 선 변까지의 거리
    s.fill(m & (d < 11), hexc('d4def0'), lit=False); s.fill(m & (d < 4), hexc('ffffff'), lit=False); s.fill(m & (np.abs(d - 11.5) < .8), hexc('5c6884'), lit=False)
    far = d[m].max(); cx, cy = np.mean([p[0] for p in pts]), np.mean([p[1] for p in pts]); ux, uy = (bx - ax) / L, (by - ay) / L
    for t in (-.3, 0, .3):  # 나사 구멍
        q = (np.abs(d - far * .72) < 2.2) & (np.abs((s.X - cx) * ux + (s.Y - cy) * uy - t * L) < 2.2) & m; s.fill(q, hexc('2a3044'), lit=False)
    s.emis = np.where((m & (d < 4))[..., None], hexc('dfe8ff') * .5, s.emis); return m

@boss
def mask_exec():
    """불 꺼진 경매장 무대: 재단기 날을 든 흰 가면과 가위를 든 재단사 셋"""
    import scenes_main2 as M2
    s = M2.night_hall(521, .5); s.fill(np.ones((H, W), bool), hexc('1c1220')); M2.glass_roof(s, 30, stars=110, seed=521, frame='7a644a')
    for x0, x1 in ((102, 170), (240, 342)): M2.hole(s, x0, x1, 30, seed=x0); s.fill(s.poly([(x0, 30), (x1, 30), (x1 + 34, 92), (x0 - 34, 92)]), hexc('b0c0ff'), .10, lit=False)
    for i, x in enumerate(range(0, W, 13)): s.fill(s.rect(x, 30, x + 13, 78), hexc('5a1628') * (1 - .24 * (i % 2)), .92)
    s.fill(s.rect(0, 78, W, H), hexc('4c2e22')); [s.fill(s.line([(VX + k * 14, 78), (VX + k * 34, H)]), hexc('341e16')) for k in range(-14, 15)]; s.fill(s.rect(0, 78, W, 79.4), hexc('8a5a3a'))
    for x in (14, 396): s.glowfill(s.rect(x - 5, 40, x + 5, 43), hexc('ff4a3a'), 1.2); s.lamps.append((x, 43, 80, hexc('ff5a4a'), .7))
    for x, y, k in ((338, 90, .62), (372, 94, .68), (306, 87, .56)):  # 재단사
        hx, hy = mask_man(s, x, y, k, glow=.25); arm(s, [(x - 12 * k, y - 56 * k), (x - 22 * k, y - 40 * k), (x - 28 * k, y - 50 * k)], 4)
        gx, gy = x - 28 * k, y - 50 * k; s.fill(s.line([(gx, gy), (gx - 12, gy - 9)], 2) | s.line([(gx, gy), (gx - 14, gy - 3)], 2), hexc('e8eef8'), lit=False)
    big_blade(s, [(150, 6), (196, 2), (214, 66), (168, 74)], [(150, 6), (168, 74)], 521); s.fill(s.line([(196, 2), (214, 66)], 4), hexc('2a2c38'))
    mask_man(s, 244, 99, 1.12, lean=-4); arm(s, [(228, 36), (216, 46), (207, 38)], 7); arm(s, [(262, 38), (238, 60), (212, 60)], 7)
    s.fill(s.poly([(140, 84), (166, 76), (206, 84), (180, 92)]), hexc('f4f0ea'), .35, lit=False); scraps(s, 170, (90, 10, 330, 98), seed=521, size=2)
    M2.box3(s, (40,), 92, 1.1); fig(s, 66, 97, 2.5, **TAE); fig(s, 92, 96, 2.6, **HAN); fx = 122; fig(s, fx, 95, 2.4, **M2.YUAN); M2.twin(s, fx, 95, 2.4); s.fill(s.line([(fx + 6, 88), (fx + 28, 52)], 2), hexc('c8b8a0')); s.glowfill(s.poly([(fx + 26, 54), (fx + 30, 55), (fx + 34, 42)]), hexc('ffffff'), 1.8); s.fill(s.poly([(fx + 24, 57), (fx + 14, 54), (fx + 22, 62)]), hexc('e83a3a')); s.lamps.append((fx + 30, 48, 70, hexc('f4f6ff'), 1.1)); s.indoor = True; return s

@boss
def mask_run():
    """지하 하역장: 상자를 끼고 트럭으로 달리는 흰 가면"""
    import scenes_main2 as M2
    s = M2.auction_dock(); s.fill(np.ones((H, W), bool), hexc('0a0a14'), .25); s.lamps.append((230, 60, 110, hexc('ffeccc'), .8))
    big_blade(s, [(112, 60), (160, 44), (176, 84), (124, 97)], [(112, 60), (124, 97)], 523); s.fill(s.line([(160, 44), (176, 84)], 4), hexc('2a2c38'))
    for i in range(5): s.fill(s.rect(60 + i * 9, 58 + i * 8, 108 + i * 3, 59 + i * 8), hexc('dfe6f4'), .5, lit=False)
    mask_man(s, 204, 98, 1.02, lean=12); arm(s, [(200, 42), (186, 58), (172, 64)], 7); arm(s, [(226, 42), (240, 56), (230, 66)], 7); M2.box3(s, (238,), 72, 1.15)
    scraps(s, 120, (60, 50, 260, 100), seed=523, size=2); s.lamps.append((214, 26, 50, hexc('f4f6ff'), .6))
    fig(s, 40, 97, 2.6, **TAE); fig(s, 70, 95, 2.7, **HAN); s.indoor = True; return s

@boss
def tide_crab():
    """두 강의 참게: 하늘의 강 아래 치켜든 두 집게, 등딱지에 켜진 물결 네 겹과 매듭, 발밑의 새끼 게 떼"""
    s = Scene('tide', 531); s.t = dict(s.t, amb=.74); s.sky(horizon=56, clouds=False); M3.sky_river(s, 20, 531, 1.1); s.fill(s.rect(0, 60, W, H), s.vgrad([(60, hexc('5a9490')), (H, hexc('163e46'))]), lit=False); s.fill(s.rect(0, 60, W, H) & (s.noise(20, 1, 2, seed=532) > .6), hexc('dff8ec'), .6, lit=False); M3.fog(s, 26, 66, .5, 533)
    cx = 224
    for a in (-1, 1):
        for i in range(4): s.fill(s.line([(cx + a * 78, 56 + i * 4), (cx + a * (118 + i * 12), 40 + i * 9), (cx + a * (138 + i * 15), 84 + i * 3)], 6), hexc('5e4228')); s.fill(s.line([(cx + a * 78, 55 + i * 4), (cx + a * (118 + i * 12), 38 + i * 9), (cx + a * (136 + i * 15), 80 + i * 3)], 1), hexc('a8804e'))
    s.fill(s.line([(cx - 72, 60), (cx - 112, 62), (cx - 126, 40)], 13), hexc('7a5836')); s.fill(s.line([(cx - 72, 56), (cx - 112, 57), (cx - 124, 40)], 2), hexc('b88e5a'))
    s.fill(s.poly([(cx - 148, 48), (cx - 160, 16), (cx - 142, -8), (cx - 130, 20), (cx - 118, -2), (cx - 104, 24), (cx - 112, 50)]), hexc('b8703e')); s.fill(s.poly([(cx - 144, 42), (cx - 154, 17), (cx - 142, 0), (cx - 134, 28)]), hexc('e09c62'))
    for i in range(5): s.fill(s.poly([(cx - 133 + i * 1.2, 20 - i * 4), (cx - 127 + i * 1.4, 18 - i * 4), (cx - 130 + i * 1.4, 23 - i * 4)]), hexc('f4ead0'))
    s.fill(s.line([(cx + 74, 60), (cx + 104, 58), (cx + 112, 44)], 10), hexc('7a5836')); s.fill(s.poly([(cx + 98, 50), (cx + 92, 26), (cx + 106, 14), (cx + 112, 32), (cx + 122, 18), (cx + 130, 38), (cx + 120, 54)]), hexc('b8703e')); s.fill(s.poly([(cx + 101, 44), (cx + 97, 27), (cx + 106, 19), (cx + 109, 38)]), hexc('e09c62'))
    for x, y in ((cx - 110, 60), (cx + 104, 58)): s.glowfill(np.abs(np.hypot(s.X - x, s.Y - y) - 4) < 1.1, hexc('7af4e0'), 1.0); s.glowfill(s.disc(x, y, 1.4), hexc('ffffff'), 1.0)
    sh = ((s.X - cx) / 88) ** 2 + ((s.Y - 54) / 33) ** 2 < 1; s.fill(sh, hexc('664c2e')); s.fill(((s.X - cx + 2) / 82) ** 2 + ((s.Y - 49) / 27) ** 2 < 1, hexc('886842')); s.fill(((s.X - cx + 6) / 62) ** 2 + ((s.Y - 38) / 13) ** 2 < 1, hexc('a88656')); s.fill(sh & (s.noise(6, 4, 2, seed=534) > .67), hexc('56663a'), .75)
    for i in range(9): a = np.pi * (.08 + .105 * i); x, y = cx + 88 * np.cos(a), 54 - 33 * np.sin(a); s.fill(s.poly([(x - 4, y + 3), (x + 4, y + 3), (x + 5 * np.cos(a), y - 6)]), hexc('8a6a40'))
    M3.waves4(s, cx - 6, 46, 44, k=2.1, pw=1.15)
    for i in range(7): x = cx - 46 + i * 15; (s.glowfill(s.disc(x, 66, 1.8), hexc('ffd890'), .55) if i % 2 == 0 else s.glowfill(s.line([(x - 3, 69), (x + 3, 63)], 2), hexc('ffd890'), .55))  # 밑에 비치는 서울 탑의 점과 빗금
    s.lamps.append((cx, 46, 130, hexc('8affe8'), .8))
    for a in (-1, 1): s.fill(s.rect(cx + a * 16 - 2, 74, cx + a * 16 + 2, 84), hexc('4e3822')); s.fill(s.disc(cx + a * 16, 74, 4.4), hexc('14151b'), lit=False); s.glowfill(s.disc(cx + a * 16 - 1.2, 72.8, 1.5), hexc('fff4d0'), 1.2)
    s.fill(s.poly([(cx - 14, 84), (cx + 14, 84), (cx + 9, 91), (cx - 9, 91)]), hexc('3a2a1c')); r = rnd(535)
    for _ in range(40): x = r.uniform(cx - 104, cx + 104); y = r.uniform(70, 82); s.fill(s.rect(x, y, x + 1.4, y + r.uniform(6, 20)), hexc('e8fff6'), .7, lit=False)
    for x, y, k in ((128, 94, 1.5), (156, 98, 1.7), (292, 96, 1.6), (322, 92, 1.3), (346, 98, 1.7), (384, 95, 1.4)): M3.crablet(s, x, y, k)
    fig(s, 28, 97, 2.6, **TAE); fig(s, 52, 96, 2.7, **HAN); M3.yuan(s, 78, 97, 2.4); M3.lin(s, 100, 98, 2.5); return s

@boss
def wood_guard():
    """나무 병정 대장: 천장에 닿는 검은 모자, 목에 건 큰 북, 등에서 도는 태엽 열쇠, 총검을 겨눈 병정들"""
    s = Scene('taleq', 541); s.t = dict(s.t, amb=.62); s.room(bx0=120, bx1=300, by0=4, by1=60, windows=0, floor_kind='tiles'); s.glowfill(s.rect(180, 18, 236, 60), hexc('ffd890'), .35); s.lamps.append((208, 34, 130, hexc('ffd890'), .9)); cx = 214
    for i, k in enumerate((1.8, 2.5, 3.3)): d = 58 + i * 36; [M4.soldier(s, cx + a * d, 64 + i * 13, k) for a in (-1, 1)]
    key = s.disc(cx + 52, 30, 13) | s.disc(cx + 52, 52, 13); s.fill(s.rect(cx + 26, 38, cx + 50, 44), hexc('c8963a')); s.fill(key, hexc('f0c04a')); s.fill(key & (s.X > cx + 56), hexc('c8963a')); s.fill(s.disc(cx + 53, 30, 6) | s.disc(cx + 53, 52, 6), hexc('5a3a2a'))  # 등의 태엽 열쇠
    for q in (19, 23): s.fill((np.abs(np.hypot(s.X - cx - 52, s.Y - 41) - q - 6) < .7) & (s.X > cx + 56) & (np.abs(s.Y - 41) < 14), hexc('fff0c0'), .6, lit=False)
    s.fill(s.rect(cx - 22, 82, cx - 4, H) | s.rect(cx + 4, 82, cx + 22, H), hexc('f0ece0')); s.fill(s.rect(cx - 30, 38, cx + 30, 84), hexc('c8343c')); s.fill(s.rect(cx + 14, 38, cx + 30, 84), hexc('a02830'))
    [s.fill(s.rect(cx - 24 + j * 5, 44 + j, cx + 24 - j * 5, 45.6 + j), hexc('f4d88a')) for j in (0, 6, 12)]; [s.fill(s.poly([(cx + a * 30 - 7, 40), (cx + a * 30 + 7, 40), (cx + a * 30 + 9, 46), (cx + a * 30 - 9, 46)]), hexc('ffd85a')) for a in (-1, 1)]; [s.fill(s.rect(cx + a * 30 + j * 4 - 8, 46, cx + a * 30 + j * 4 - 6, 50), hexc('e8b84a')) for a in (-1, 1) for j in range(5)]
    s.fill(s.poly([(cx - 34, 48), (cx - 28, 48), (cx - 34, 62), (cx - 50, 56), (cx - 47, 50), (cx - 37, 55)]), hexc('b82c36')); s.fill(s.line([(cx - 50, 53), (cx - 22, 66)], 2), hexc('e8d8b8')); s.fill(s.disc(cx - 21, 67, 3), hexc('f4ecd8')); s.fill(s.poly([(cx + 30, 48), (cx + 37, 50), (cx + 46, 30), (cx + 40, 28)]), hexc('b82c36')); s.fill(s.line([(cx + 43, 28), (cx + 22, 12)], 2), hexc('e8d8b8')); s.fill(s.disc(cx + 21, 11, 3), hexc('f4ecd8'))
    s.fill(s.rect(cx - 25, 66, cx + 25, 92), hexc('3a5a9a')); s.fill(((s.X - cx) / 25) ** 2 + ((s.Y - 67) / 5) ** 2 < 1, hexc('fbf4e4')); s.fill(s.rect(cx - 26, 68, cx + 26, 71) | s.rect(cx - 26, 89, cx + 26, 92), hexc('ffd85a')); [s.fill(s.line([(cx - 24 + i * 12, 72), (cx - 18 + i * 12, 88)], 1) | s.line([(cx - 18 + i * 12, 88), (cx - 12 + i * 12, 72)], 1), hexc('f4ecd8')) for i in range(4)]
    s.fill(s.rect(cx - 15, 20, cx + 15, 40), hexc('f0d0a8')); s.fill(s.rect(cx + 8, 20, cx + 15, 40), hexc('d8b088')); [s.fill(s.disc(cx + a * 6, 26, 2.4), hexc('1c1a26'), lit=False) for a in (-1, 1)]; [s.glowfill(s.disc(cx + a * 6 - .8, 25.2, .9), hexc('ffffff'), .6) for a in (-1, 1)]; [s.fill(s.disc(cx + a * 10.5, 31, 2.8), hexc('e85a5a'), lit=False) for a in (-1, 1)]; s.fill(s.rect(cx - 8, 33, cx + 8, 40), hexc('fbf4e4')); [s.fill(s.rect(cx - 8, y, cx + 8, y + .9) | s.rect(cx - 8 + (y - 33) * 1.4, 33, cx - 7.2 + (y - 33) * 1.4, 40), hexc('4a3028')) for y in (33, 36, 39)]; s.fill(s.rect(cx - 9.6, 32, cx - 8, 40) | s.rect(cx + 8, 32, cx + 9.6, 40), hexc('4a3028'))
    s.fill(s.poly([(cx - 17, 20), (cx - 19, -6), (cx + 21, -6), (cx + 17, 20)]), hexc('1c1a26')); s.fill(s.rect(cx - 18, 16, cx + 18, 20), hexc('ffd85a')); s.fill(s.disc(cx, 8, 5), hexc('ffd85a')); s.fill(s.line([(cx - 14, 0), (cx - 13, 14)], 1), hexc('4a4a5e'))
    M4.party(s, 30, 97, 2.6, gap=21, order='thvs'); return s

@boss
def fake_master():
    """가짜 극단장: 무대 한가운데의 붉은 연미복, 하얀 대본에서 쏟아지는 문장, 옷걸이째 선 빈 연미복 두 벌"""
    s = Scene('taleq', 543); s.t = dict(s.t, amb=.74); M4.stage(s, 543, 66, back='1e1838'); r = rnd(543); cx = 214
    for i in range(5): x = 104 + i * 52; s.fill(s.poly([(x - 14, 66), (x, 22), (x + 14, 66)]), hexc('3a5a4a')); s.fill(s.rect(x - 1, 60, x + 1, 68), hexc('6a4a34'))  # 판자 숲
    for x in (134, 300):  # 빈 연미복
        s.fill(s.rect(x - .5, 0, x + .7, 32), hexc('fff0c8'), .7, lit=False); s.fill(s.line([(x - 14, 40), (x, 33), (x + 14, 40)], 2), hexc('c89a60')); s.fill(s.poly([(x - 15, 39), (x + 15, 39), (x + 11, 66), (x + 16, 88), (x + 4, 76), (x - 4, 76), (x - 16, 88), (x - 11, 66)]), hexc('b02834')); s.fill(s.poly([(x - 5, 39), (x + 5, 39), (x, 62)]), hexc('1a1424')); [s.fill(s.poly([(x + a * 15, 40), (x + a * 25, 56), (x + a * 19, 60), (x + a * 11, 48)]), hexc('98202c')) for a in (-1, 1)]; [s.fill(s.poly([(x + a * 21, 57), (x + a * 25, 57), (x + a * 25, 76)]), hexc('f4f8ff'), lit=False) for a in (-1, 1)]
    M4.spot(s, cx, 90, 44, k=.36)
    for a in (-1, 1):
        for j in range(5):  # 대본에서 풀려 나오는 하얀 문장
            pts = [(cx + a * (20 + t * 130), 42 - j * 7 + 9 * np.sin(t * 5 + j * 1.3) - t * 10) for t in np.linspace(0, 1, 14)]
            for i, (x, y) in enumerate(pts): (i + j) % 4 and s.glowfill(s.rect(x, y, x + 6, y + 2.2), hexc('f4f8ff'), .7 * (1 - i / 22))
    s.fill(s.poly([(cx - 14, 60), (cx + 14, 60), (cx + 25, 93), (cx + 8, 82), (cx - 8, 82), (cx - 25, 93)]), hexc('8a1e2a')); s.fill(s.rect(cx - 9, 72, cx - 1, 95) | s.rect(cx + 2, 72, cx + 10, 95), hexc('17181f')); s.fill(s.poly([(cx - 17, 40), (cx + 17, 40), (cx + 13, 73), (cx - 13, 73)]), hexc('d0303c')); s.fill(s.poly([(cx + 5, 40), (cx + 17, 40), (cx + 13, 73), (cx + 6, 73)]), hexc('a82430')); s.fill(s.poly([(cx - 6, 40), (cx + 6, 40), (cx, 60)]), hexc('fbf4e8')); s.fill(s.poly([(cx - 5, 41), (cx + 5, 41), (cx, 45)]), hexc('17181f')); [s.fill(s.disc(cx + a * 6, y, 1.2), hexc('ffd85a'), lit=False) for a in (-1, 1) for y in (60, 66)]
    s.fill(s.poly([(cx - 17, 41), (cx - 11, 43), (cx - 20, 60), (cx - 32, 55), (cx - 30, 50), (cx - 22, 53)]), hexc('b82834')); s.fill(s.poly([(cx + 17, 41), (cx + 12, 46), (cx + 34, 32), (cx + 31, 27)]), hexc('b82834')); s.fill(s.disc(cx + 34, 28, 3.4), hexc('fbfbfb')); s.fill(s.line([(cx + 35, 27), (cx + 58, 6)], 2), hexc('fff4dc'), lit=False); s.glowfill(s.disc(cx + 58, 6, 1.8), hexc('ffffff'), 1.2)
    s.glowfill(s.poly([(cx - 52, 44), (cx - 32, 49), (cx - 32, 63), (cx - 54, 58)]), hexc('f8faff'), .55); s.glowfill(s.poly([(cx - 32, 49), (cx - 14, 43), (cx - 12, 57), (cx - 32, 63)]), hexc('dfe6f8'), .45); [s.fill(s.line([(cx - 50, 48 + j * 3), (cx - 35, 51.6 + j * 3)]), hexc('6a7290'), lit=False) for j in range(3)]; s.lamps.append((cx - 32, 52, 50, hexc('e8f0ff'), .8))
    s.fill(s.disc(cx, 30, 10), hexc('fbeee2')); s.fill((s.disc(cx, 30, 10)) & (s.X > cx + 4), hexc('dcc4b8')); [s.glowfill(s.rect(cx + a * 4 - 1.6, 27, cx + a * 4 + 1.8, 30), hexc('f8faff'), 1.0) for a in (-1, 1)]; s.fill(s.line([(cx - 14, 30), (cx - 8, 35), (cx, 33.6), (cx + 8, 35), (cx + 14, 30)], 2), hexc('17181f'), lit=False)
    s.fill(s.rect(cx - 17, 19, cx + 17, 23), hexc('17181f'), lit=False); s.fill(s.poly([(cx - 11, 20), (cx - 13, -6), (cx + 13, -6), (cx + 11, 20)]), hexc('22222c')); s.fill(s.rect(cx - 11.4, 14, cx + 11.4, 18), hexc('e8b84a')); s.fill(s.line([(cx - 9, -2), (cx - 8, 13)], 1), hexc('5a5a6e'))
    for _ in range(44): x, y = r.uniform(120, 312), r.uniform(26, 92); s.fill(s.poly([(x, y), (x + 4, y - 1), (x + 5, y + 2), (x + 1, y + 3)]), hexc('fbfcff'), .9, lit=False)
    M4.party(s, 24, 86, 2.7, gap=21, order='thvs'); M4.heads(s, 97, 1, 543); return s

@boss
def door_hand():
    """교각에 그려진 하얀 문에서 뻗어 나온 거대한 손: 잉크 낀 손톱, 펜촉 같은 칼, 지운 자리마다 하얘지는 공기"""
    s = Scene('spn', 545); s.t = dict(s.t, amb=.36); s.sky(horizon=54, clouds=False); s.skyline(54, 18, 545, .3, 'b2', .1, wins=200); river(s, 54, 76, .5); s.fill(s.rect(0, 76, W, H), hexc('343c48')); s.fill(s.rect(0, 76, W, 78), hexc('5a6478')); s.fill(s.rect(0, 0, W, 8), hexc('1e2432')); s.fill(s.rect(0, 7, W, 9), hexc('4a5268'))
    s.fill(s.rect(262, 8, 402, 96), hexc('6a7488')); s.fill(s.rect(380, 8, 402, 96), hexc('4a5266')); s.fill(s.rect(262, 8, 402, 96) & (s.noise(11, 6, 2, seed=545) > .62), hexc('5a6478')); [s.fill(s.rect(262, y, 402, y + 1), hexc('4a5266')) for y in (32, 62)]
    s.glowfill(s.rect(290, 12, 368, 92) & ~s.rect(293, 15, 365, 92), hexc('ffffff'), 1.5); s.fill(s.rect(293, 15, 365, 92), hexc('080a12'), lit=False)
    s.fill(s.poly([(365, 15), (384, 9), (384, 99), (365, 92)]), hexc('e4e8f0'), lit=False); [s.fill(s.poly([(368, y), (381, y - 3), (381, y + 21), (368, y + 20)]), hexc('ccd2de'), lit=False) for y in (24, 56)]; [s.glowfill(s.rect(362, y, 369, y + 5), hexc('ffffff'), 1.2) for y in (26, 74)]; s.fill(np.abs(np.hypot(s.X - 371, s.Y - 52) - 2.6) < 1, hexc('4a5266'), lit=False); s.lamps.append((328, 50, 150, hexc('eef2ff'), 1.1))
    for i, (x0, y0, x1, y1, w) in enumerate(((66, 22, 176, 12, 7), (40, 46, 150, 40, 5), (90, 66, 196, 74, 6))):  # 지운 자리
        t = np.clip((s.X - x0) / (x1 - x0), 0, 1); yc = y0 + (y1 - y0) * t + 2 * np.sin(s.X / 9 + i); m = (np.abs(s.Y - yc) < w * (.35 + .65 * t)) & (s.X > x0) & (s.X < x1); s.glowfill(m, hexc('f4f7ff'), .55); s.fill(m & (s.noise(10, 1, 2, seed=546 + i) > .6), hexc('c8d2ea'), .8, lit=False)
    sk, sh = hexc('f0dccb'), hexc('c8a898'); s.fill(s.poly([(340, 34), (292, 30), (262, 36), (262, 60), (292, 66), (340, 70)]), hexc('1c1e2a'), lit=False); s.fill(s.poly([(340, 34), (292, 30), (262, 36), (262, 41), (292, 36), (340, 40)]), hexc('3a3e54'), lit=False); s.fill(s.rect(256, 35, 264, 61), hexc('f4f6fc'), lit=False); [s.fill(s.rect(294 + i * 6, 15, 365, 92), hexc('080a12'), .22, lit=False) for i in range(8)]
    s.fill(s.poly([(258, 38), (232, 32), (208, 36), (202, 52), (212, 64), (236, 64), (258, 58)]), sk, lit=False); s.fill(s.poly([(258, 52), (234, 58), (212, 58), (212, 64), (236, 64), (258, 58)]), sh, lit=False)
    F = ([(214, 38), (190, 30), (172, 36)], [(208, 44), (180, 40), (162, 48)], [(206, 51), (182, 52), (166, 59)], [(212, 59), (192, 64), (180, 70)])
    for i, pts in enumerate(F):
        s.fill(s.line(pts, 9 if i < 3 else 7), sk, lit=False); s.fill(s.line([(x, y + 3) for x, y in pts], 3), sh, lit=False); x, y = pts[1]; s.fill(s.rect(x - 2, y - 3, x + 3, y - 2), sh, lit=False); x, y = pts[-1]; s.fill(s.disc(x - 1, y, 4), sk, lit=False); s.fill(s.poly([(x - 6, y - 3), (x - 1, y - 4), (x - 1, y + 1), (x - 6, y + 2)]), hexc('0a0a14'), lit=False)
    s.fill(s.line([(236, 38), (214, 26), (196, 24)], 8), sk, lit=False); s.fill(s.poly([(191, 21), (196, 20), (197, 26), (191, 26)]), hexc('0a0a14'), lit=False)
    s.fill(s.poly([(222, 20), (226, 25), (150, 60), (146, 54)]), hexc('17181f'), lit=False); s.fill(s.line([(223, 21), (148, 55)], 1), hexc('6a7088'), lit=False); s.fill(s.poly([(150, 52), (154, 61), (112, 82)]), hexc('e8eef8'), lit=False); s.fill(s.line([(148, 58), (116, 80)], 1), hexc('4a5266'), lit=False); s.fill(s.disc(143, 62, 1.6), hexc('17181f'), lit=False); s.glowfill(s.disc(113, 81, 1.8), hexc('ffffff'), 1.4)  # 펜촉 칼
    r = rnd(545); [s.fill(s.disc(r.uniform(100, 250), r.uniform(60, 96), r.uniform(.8, 2.2)), hexc('06070d'), lit=False) for _ in range(26)]; scraps(s, 90, (60, 14, 330, 98), 545, size=2)
    fig(s, 34, 97, 2.9, **TAE); fig(s, 64, 96, 3.0, **HAN); M5.seo(s, 94, 97, 2.7); s.lamps.append((66, 80, 60, hexc('dfe8ff'), 1.0)); return s

def main():
    os.makedirs(sys.argv[1], exist_ok=True)
    for name, f in B.items():
        if sys.argv[2:] and name not in sys.argv[2:]: continue
        f().finish(f'{sys.argv[1]}/{name}.png'); print('ok', name)

if __name__ == '__main__': main()
