# 본 게임 전투 그림. 사용: python3 tools/pixel/bosses_main.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
import scenes_main1 as M1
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

def main():
    os.makedirs(sys.argv[1], exist_ok=True)
    for name, f in B.items():
        if sys.argv[2:] and name not in sys.argv[2:]: continue
        f().finish(f'{sys.argv[1]}/{name}.png'); print('ok', name)

if __name__ == '__main__': main()
