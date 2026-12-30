# 본 게임 17챕터 전투 그림. 사용: python3 tools/pixel/bosses_main17.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main9 import bar_, ell
from scenes_main13 import motes, rainlines
from scenes_main15 import ONE
from scenes_main17 import avenue, redwet, cars, dome, door
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def red_sky():
    """구름 한 장이 몸을 뒤집는다: 하얀 배, 까만 등, 채찍 꼬리. 그 밑의 작은 비행기"""
    s = Scene('stm', 9201); n = s.noise(60, 14, 5, seed=9202); s.fill(ONE(), s.vgrad([(0, hexc('0e131f')), (60, hexc('26324a')), (102, hexc('4a5a74'))]), lit=False); s.fill(n > .52, hexc('34425a')); s.fill(n > .62, hexc('4a5a74')); s.lamps += [(205, 40, 260, hexc('c8dcf8'), .6)]
    Y = lambda x: 34 - 26 * np.abs((x - 205) / 200) ** 1.4 + 6 * np.sin((x - 205) / 34); T = 30 * np.clip(1 - np.abs((s.X - 205) / 206), 0, 1) ** .62; c = Y(s.X); m = (s.Y > c - T * .42) & (s.Y < c + T); up = s.Y < c + T * .10; s.fill(m, hexc('e4ecf4')); s.fill(m & (s.Y > c + T * .62), hexc('b4c2d4')); s.fill(m & up, hexc('0a0d16')); s.fill(m & up & (s.Y < c - T * .28), hexc('3a4660'))
    [s.fill(m & ~up & (np.abs(s.X - 205 - a * 13 - (s.Y - c) * a * .12) < 1.0), hexc('8a9ab0')) for a in range(-12, 13)]; [s.fill(ell(s, 205 + d * 58, 42, 3.2, 2.2), hexc('0a0d16')) or s.fill(s.rect(205 + d * 58 - .6, 41, 205 + d * 58 + 1, 42.4), hexc('f4fbff'), lit=False) for d in (-1, 1)]; s.fill(ell(s, 205, 50, 21, 7), hexc('0a0d16')); s.fill(ell(s, 205, 48.6, 15, 3.4), hexc('2a3448')); [s.fill(s.line([(205 + d * (30 + i * 6), 43), (205 + d * (33 + i * 6), 56 - i)], 2), hexc('3a4660')) for d in (-1, 1) for i in range(4)]
    pts = [(330, 26), (366, 40), (386, 58), (376, 76), (350, 84)]; s.fill(s.line(pts, 4), hexc('0a0d16')); s.fill(s.line([(a - 1, b - 1) for a, b in pts], 1), hexc('8a9ab0')); r = rnd(9203)
    for x, y in zip(r.uniform(60, 350, 24), r.uniform(56, 94, 24)): q = r.uniform(1.4, 3.6); s.fill(s.poly([(x - 2.6 * q, y - q), (x, y), (x + 2.6 * q, y - q * 1.2), (x + q * .4, y + q)]), hexc('04050a'), lit=False)
    [s.fill(s.line([(x, y), (x + r.uniform(-3, 3), y + r.uniform(12, 30))], 1), hexc('dfe9f6'), .55, lit=False) for x, y in zip(r.uniform(40, 370, 90), r.uniform(40, 90, 90))]
    x, y = 205, 86; P = lambda q: s.poly([(x + a, y + b) for a, b in q]); s.fill(ell(s, x, y, 26, 4), hexc('f0f2f6')); s.fill(ell(s, x, y + 1.4, 25, 2.8), hexc('a8b0c0')); s.fill(P([(-24, -1), (-32, -11), (-26, -11), (-16, -3)]), hexc('d4d8e2')); s.fill(P([(-5, 1), (9, 1), (-8, 13), (-14, 13)]), hexc('8a94a8')); s.fill(P([(1, -2), (8, -2), (-5, -8), (-8, -8)]), hexc('c0c6d2')); [s.glowfill(s.rect(x - 9 + i * 5, y - 2, x - 7 + i * 5, y), hexc('ffe0a0'), .8) for i in range(6)]; s.glowfill(s.disc(x - 11, y + 13, 1.2), hexc('ff5040'), 1.0); return s

@boss
def red_count():
    """세종대로를 건너오는 것: 버스만 한 젖은 몸, 여섯 다리와 셀 때마다 하나 더 있는 다리들"""
    s = avenue('red', 9211, 54, 10, True, False, 62); redwet(s, 64, 9212, .8); s.fill(ONE(), hexc('05060a'), .22, lit=False); door(s, 205, 62, 40, 56, False, 'ff8a70'); s.lamps += [(205, 34, 120, hexc('ff7050'), .8), (205, 60, 260, hexc('b0c0e0'), .5)]
    def leg(L, w, c, a=1.0): s.fill(s.line(L, w), hexc(c), a); s.fill(s.line([(p[0] - 1, p[1] - 1.4) for p in L], 1), hexc('7a86a8'), a * .8, lit=False)
    G = [[(150, 36), (112, 2), (76, 34), (92, 88)], [(262, 36), (300, 0), (336, 36), (318, 90)], [(205, 30), (232, -4), (262, 12), (270, 84)]]
    for L in G: [s.fill(s.line([(x + o, y) for x, y in L], 2), hexc('aab8dc'), .30, lit=False) for o in (-2, 0, 2)]
    [leg(L, 5, '0c0d16') for L in ([(160, 40), (98, 12), (44, 48), (30, 94)], [(250, 40), (312, 10), (366, 48), (382, 94)], [(170, 44), (132, 20), (102, 62), (110, 100)], [(240, 44), (278, 20), (308, 62), (300, 100)], [(182, 48), (160, 34), (142, 72), (152, 101)], [(228, 48), (250, 34), (268, 72), (258, 101)])]
    s.fill(ell(s, 205, 42, 62, 19), hexc('0b0c14')); s.fill(ell(s, 199, 36, 48, 9), hexc('1e2130')); s.fill(ell(s, 190, 32, 26, 3.4), hexc('4a5470')); s.fill(ell(s, 205, 42, 62, 19) & (s.noise(7, 12, 3, seed=9213) > .62), hexc('2a2e42')); m = ell(s, 205, 56, 24, 9); s.fill(m, hexc('05060a')); [s.fill(s.line([(188 + i * 5, 53), (187 + i * 5.2, 60 + (i % 2) * 3)], 1), hexc('8a96b8')) for i in range(8)]
    r = rnd(9214); rainlines(s, 210, 9215, 'd0d8e8', .5); [s.fill(s.line([(a, b), (a - 3, b - 5)], 1) | s.line([(a, b), (a + 3, b - 5)], 1), hexc('eaf2ff'), .8, lit=False) for a, b in ((160, 28), (178, 24), (200, 22), (222, 24), (244, 29), (112, 14), (298, 14))]; [s.fill(ell(s, x, y, 9, 2.4), hexc('b8c4dc'), .4, lit=False) for x, y in ((30, 95), (382, 95), (110, 100), (300, 100), (152, 101), (258, 101))]
    cars(s, (62, 344), 88, 9216, 1.0, False); dome(s, -10, 104, 66, 58, .9, False); s.lamps.append((10, 86, 80, hexc('ffc850'), .9)); return s

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[2:] or list(B): SWAP.clear(); B[n]().finish(os.path.join(out, n + '.png'), ncolors=200); print('ok', n)
if __name__ == '__main__': main()
