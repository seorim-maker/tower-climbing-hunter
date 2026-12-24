# 본 게임 8챕터 전투 그림. 사용: python3 tools/pixel/bosses_main8.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main8 import veins
B = {}
def boss(f): B[f.__name__] = f; return f

def seabed(s, seed, y=82):
    s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('020c16')), (60, hexc('0a2838')), (H, hexc('082030'))])); veins(s, s.Y < y, seed, 12, .55); s.fill(s.rect(0, y, W, H), hexc('1c4252')); s.fill(s.rect(0, y, W, H) & (s.noise(12, 2.4, 3, seed=seed + 1) > .56), hexc('2a5a6a'), .8); s.fill(s.rect(0, y, W, y + 1), hexc('4a7888'), .8)

@boss
def syd_angler():
    """등불지기: 이마에 창문 셋을 매단, 버스 두 대만 한 물고기. 이빨이 웃는다"""
    s = Scene('aby', 1901); seabed(s, 1902); r = rnd(1903)
    # 몸통: 오른쪽으로 길게
    body = (((s.X - 236) / 112) ** 2 + ((s.Y - 54) / 34) ** 2 < 1); s.fill(body, s.vgrad([(18, hexc('2c5668')), (60, hexc('163444')), (88, hexc('0c202c'))])); s.fill(body & (s.noise(7, 4, 2, seed=1904) > .62), hexc('3a6c7e'), .55); s.fill(body & (s.Y > 66) & (s.noise(20, 2, 2, seed=1905) > .5), hexc('48707c'), .4)
    s.fill(s.poly([(334, 56), (394, 20), (384, 54), (398, 86), (336, 62)]), hexc('1e4456')); [s.fill(s.line([(338, 58), (390, y)], 1), hexc('4a8092')) for y in (28, 42, 58, 72, 82)]
    s.fill(s.poly([(214, 22), (238, 2), (262, 12), (280, 4), (300, 30)]), hexc('1e4456')); [s.fill(s.line([(x, 24), (x + 6, y)], 1), hexc('4a8092')) for x, y in ((226, 12), (244, 10), (262, 14), (280, 14))]; s.fill(s.poly([(270, 66), (306, 82), (296, 92), (262, 76)]), hexc('24505f')); [s.fill(s.line([(272, 69), (300, y)], 1), hexc('4a8092')) for y in (82, 88)]
    for x, y in zip(r.uniform(230, 326, 16), r.uniform(34, 72, 16)): s.glowfill(s.rect(x, y, x + 1.4, y + 1.4), hexc('5ae0ff'), .8)
    # 입
    m = s.poly([(122, 52), (150, 44), (186, 46), (212, 56), (206, 74), (182, 87), (150, 88), (124, 76)]); s.fill(m, hexc('01050a'), lit=False); s.fill(s.poly([(150, 80), (182, 78), (196, 72), (182, 87), (150, 88)]), hexc('5a2a38')); s.fill(s.line([(122, 52), (150, 44), (186, 46), (212, 56)], 3), hexc('4a8092')); s.fill(s.line([(212, 56), (206, 74), (182, 87), (150, 88), (124, 76), (122, 52)], 3), hexc('2c5a6a')); s.fill(s.line([(212, 56), (220, 50), (222, 44)], 2), hexc('4a8092'))
    for i, x in enumerate(range(126, 210, 9)): t = (x - 122) / 90; y0 = 50 - 6 * np.sin(t * np.pi) + t * 6; L = 13 - abs(i - 4) * 1.0 + (i % 2) * 5; s.fill(s.poly([(x, y0), (x + 6, y0), (x + 2.4, y0 + L)]), hexc('f4f8e8')); s.fill(s.poly([(x + 3, y0), (x + 6, y0), (x + 2.4, y0 + L)]), hexc('a8c4c0'))
    for i, x in enumerate(range(130, 204, 9)): t = (x - 124) / 82; y0 = 78 + 10 * np.sin(t * np.pi) - t * 4; L = 11 + (i % 2) * 5; s.fill(s.poly([(x, y0), (x + 6, y0), (x + 3.6, y0 - L)]), hexc('e4ece0')); s.fill(s.poly([(x + 3, y0), (x + 6, y0), (x + 3.6, y0 - L)]), hexc('90b0b0'))
    # 눈
    for x, y, q in ((206, 38, 6.4), (166, 37, 4.6)): s.fill(s.disc(x, y, q + 1.4), hexc('0c202c')); s.glowfill(s.disc(x, y, q), hexc('d8f4a8'), .7); s.fill(s.disc(x - 1, y, q * .4), hexc('06141c'), lit=False)
    # 이마의 등불 셋: 집 창문 같다
    for i, (px, py, k) in enumerate(((58, 30, 1.0), (100, 14, .95), (30, 64, .9))):
        s.fill(s.line([(184, 28), (150, 12 + i * 3), (px + 24, py - 12), (px, py - 8 * k)], 2), hexc('3a6c7e')); s.fill(s.rect(px - 9 * k, py - 9 * k, px + 9 * k, py + 10 * k), hexc('5a3a22')); w_ = s.rect(px - 7 * k, py - 7 * k, px + 7 * k, py + 8 * k); s.glowfill(w_, hexc('ffd070'), 1.2); s.fill(s.rect(px - .8, py - 7 * k, px + .8, py + 8 * k) | s.rect(px - 7 * k, py - .4, px + 7 * k, py + 1.2), hexc('5a3a22'), lit=False); s.fill(s.poly([(px - 7 * k, py - 7 * k), (px - 2 * k, py - 7 * k), (px - 6 * k, py + 1 * k), (px - 7 * k, py + 2 * k)]) | s.poly([(px + 7 * k, py - 7 * k), (px + 2 * k, py - 7 * k), (px + 6 * k, py + 1 * k), (px + 7 * k, py + 2 * k)]), hexc('fff4d8'), .7, lit=False); s.fill(s.rect(px - 11 * k, py + 9 * k, px + 11 * k, py + 12 * k), hexc('7a5230')); s.lamps.append((px, py, 58, hexc('ffc868'), 1.0)); s.rgb += (np.clip(1 - np.hypot(s.X - px, s.Y - py) / 40, 0, 1) ** 2)[..., None] * hexc('ffb850') * .3
    s.indoor = True; return s

@boss
def syd_drake():
    """세 겹 바다의 용: 파란 바다, 검은 바다, 소리 없는 바다를 차례로 두른, 잠을 설친 눈"""
    s = Scene('aby', 1911); seabed(s, 1912, 86); cx, cy = 212, 50; ang = np.arctan2((s.Y - cy) * 1.9, s.X - cx); rad = np.hypot(s.X - cx, (s.Y - cy) * 1.9)
    for r1, c, c2, e in ((146, '2f8cb0', '9ae8f4', .6), (112, '0c3450', '3a84a4', .35), (80, '030e18', '16405a', .2)):
        edge = r1 + 7 * np.sin(ang * 3 + r1 * .1); m = (rad < edge) & (s.Y < 92); s.fill(m, hexc(c), lit=False); s.fill(m & (np.sin(rad * .3 + ang * 3) > .5) & (rad > r1 - 32), hexc(c2), .75, lit=False); s.glowfill(m & (rad > edge - 2.4), hexc('d8fbff'), e)
    r = rnd(1913); [s.fill(s.disc(cx + np.cos(a) * q, cy + np.sin(a) * q / 1.9, z), hexc('d8fbff'), .7, lit=False) for a, q, z in zip(r.uniform(0, 6.28, 40), r.uniform(84, 142, 40), r.uniform(.6, 1.8, 40))]
    # 몸
    pts = [(cx + 58, 88), (cx + 70, 66), (cx + 58, 42), (cx + 30, 32), (cx + 8, 44), (cx + 14, 64), (cx - 8, 78), (cx - 40, 74), (cx - 50, 56), (cx - 36, 40)]; P = [np.interp(np.linspace(0, len(pts) - 1, 80), range(len(pts)), [p[j] for p in pts]) for j in (0, 1)]
    for t, (x, y) in enumerate(zip(*P)): q = 5 + 7 * np.sin(t / 79 * np.pi) ** .7; s.fill(s.disc(x, y, q), hexc('3c7484'))
    for t, (x, y) in enumerate(zip(*P)): q = 5 + 7 * np.sin(t / 79 * np.pi) ** .7; s.fill(s.disc(x - 1, y - q * .35, q * .55), hexc('7ab8c0')); (t % 5 == 0) and s.fill(s.poly([(x - 3, y - q + 1), (x + 3, y - q + 1), (x + 1, y - q - 5)]), hexc('c8e8e4'))
    [s.fill(s.line([(x - 4, y + 3), (x + 4, y + 5)], 1), hexc('24505f')) for t, (x, y) in enumerate(zip(*P)) if t % 4 == 0]
    s.glowfill(((s.X - cx - 40) / 12) ** 2 + ((s.Y - 32) / 3) ** 2 < 1, hexc('e8ffff'), .7)      # 등의 하얀 자국
    # 머리
    hx, hy = cx - 44, 30; s.fill(s.poly([(hx + 18, hy - 12), (hx + 24, hy + 6), (hx + 10, hy + 16), (hx - 14, hy + 15), (hx - 40, hy + 10), (hx - 42, hy + 2), (hx - 22, hy - 4), (hx - 6, hy - 13)]), hexc('5a98a6')); s.fill(s.poly([(hx + 10, hy + 16), (hx - 14, hy + 15), (hx - 40, hy + 10), (hx - 38, hy + 7), (hx - 10, hy + 9), (hx + 14, hy + 8)]), hexc('2c5a6a')); s.fill(s.poly([(hx - 6, hy - 13), (hx + 18, hy - 12), (hx + 14, hy - 7), (hx - 8, hy - 7)]), hexc('a8dcdc')); [s.fill(s.poly([(hx - 36 + i * 7, hy + 7), (hx - 32 + i * 7, hy + 7), (hx - 34 + i * 7, hy + 11.6)]), hexc('f4f8ec')) for i in range(6)]; s.fill(s.disc(hx - 36, hy + 2.4, 1.2), hexc('0c202c'), lit=False)
    for a, b in ((4, -11), (14, -10)): s.fill(s.line([(hx + a, hy + b), (hx + a + 14, hy + b - 10), (hx + a + 30, hy + b - 11)], 3), hexc('d8ead8')); s.fill(s.line([(hx + a + 14, hy + b - 10), (hx + a + 20, hy + b - 17)], 2), hexc('d8ead8'))
    s.fill(((s.X - hx + 5) / 6) ** 2 + ((s.Y - hy + 1) / 3.6) ** 2 < 1, hexc('0c202c')); s.glowfill((((s.X - hx + 5) / 5) ** 2 + ((s.Y - hy + .6) / 2.6) ** 2 < 1) & (s.Y > hy - 1.6), hexc('ffe08a'), 1.1); s.fill(s.rect(hx - 5.8, hy - 1.6, hx - 4.4, hy + 2), hexc('0c202c'), lit=False); s.fill(s.line([(hx - 11, hy + 4), (hx - 5, hy + 5.4), (hx + 1, hy + 4)], 1), hexc('24505f')); s.fill(s.line([(hx - 10, hy + 6), (hx - 5, hy + 7), (hx, hy + 6)], 1), hexc('24505f'))
    for d in (0, 7): s.fill(s.line([(hx - 38, hy + 4 + d * .4), (hx - 54, hy + 10 + d), (hx - 60, hy + 20 + d), (hx - 72, hy + 22 + d)], 1), hexc('c8e8e4'))
    s.lamps += [(cx, cy, 170, hexc('58d8f0'), .9), (hx, hy, 60, hexc('d8ffff'), .6)]; s.indoor = True; return s

def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); B[n]().finish(os.path.join(out, n + '.png'), ncolors=128); print('ok', n)
if __name__ == '__main__': main()
