# 본 게임 18챕터 전투 그림. 사용: python3 tools/pixel/bosses_main18.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main6 import streak, baek
from scenes_main9 import bar_, ell
from scenes_main13 import motes
from scenes_main15 import ONE
from scenes_main18 import bolt, zig, evid, armchair
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def hunt_thunder():
    """구름에서 상체를 내민 번개 짐승: 하얀 갈기, 파란 눈, 앞발이 강을 짚는다. 그 밑의 작은 나룻배"""
    s = Scene('hn', 2301); s.fill(ONE(), s.vgrad([(0, hexc('050914')), (54, hexc('16233e')), (102, hexc('2a3c5c'))]), lit=False); n = s.noise(54, 12, 5, seed=2302); s.fill((n > .46) & (s.Y < 60), hexc('1c2a46'), .9); s.fill((n > .60) & (s.Y < 60), hexc('34486c'), .9); river(s, 72, H, .8); X, Y = 205, 34; s.rgb += (np.exp(-(((s.X - X) / 130) ** 2 + ((s.Y - Y) / 40) ** 2)) * .55)[..., None] * hexc('8ab4ff')
    J = s.noise(5, 5, 2, seed=2303); c = 'eaf2ff'; body = ell(s, 268, 14, 110, 22) | ell(s, 150, 16, 90, 18); s.fill(body & (J > .34), hexc('b8d0ff'), .9, lit=False); mane = np.hypot((s.X - X) / 58, (s.Y - Y) / 36) + (J - .5) * .7; s.fill(mane < 1, hexc('c8dcff'), .95, lit=False); r = rnd(2304)
    for a in np.linspace(0, 6.1, 26): q = r.uniform(60, 92); s.fill(s.poly([(X + np.cos(a - .1) * 48, Y + np.sin(a - .1) * 30), (X + np.cos(a) * q, Y + np.sin(a) * q * .56), (X + np.cos(a + .1) * 48, Y + np.sin(a + .1) * 30)]), hexc(c), .9, lit=False)
    s.fill(ell(s, X, Y, 42, 27), hexc('ffffff'), lit=False); s.fill(ell(s, X, Y + 13, 25, 15), hexc('dce8ff'), lit=False); [s.fill(s.poly([(X + d * 36, Y - 14), (X + d * 46, Y - 44), (X + d * 16, Y - 25)]), hexc('ffffff'), lit=False) or s.fill(s.poly([(X + d * 34, Y - 18), (X + d * 41, Y - 36), (X + d * 22, Y - 25)]), hexc('8ab0ff'), lit=False) for d in (-1, 1)]
    [s.fill(s.poly([(X + d * 6, Y + 1), (X + d * 31, Y - 11), (X + d * 28, Y + 3), (X + d * 14, Y + 6)]), hexc('0a1430'), lit=False) or s.glowfill(s.poly([(X + d * 10, Y + 1), (X + d * 27, Y - 7), (X + d * 24, Y + 2)]), hexc('3a7aff'), 1.2) or s.fill(s.rect(X + d * 18 - 1, Y - 4, X + d * 18 + 1, Y + 2), hexc('ffffff'), lit=False) for d in (-1, 1)]; s.fill(s.poly([(X - 4, Y + 8), (X + 4, Y + 8), (X, Y + 12)]), hexc('2a4a8a'), lit=False)
    s.fill(s.poly([(X - 22, Y + 14), (X, Y + 17), (X + 22, Y + 14), (X + 15, Y + 27), (X, Y + 31), (X - 15, Y + 27)]), hexc('081028'), lit=False); [s.fill(s.poly([(X + a - 2, Y + 15), (X + a + 2.4, Y + 15), (X + a, Y + 15 + q)]), hexc('ffffff'), lit=False) for a, q in ((-18, 8), (-12, 4), (-6, 4), (0, 4), (6, 4), (12, 4), (18, 8))]; [s.fill(s.poly([(X + a - 2, Y + 28), (X + a + 2, Y + 28), (X + a, Y + 23)]), hexc('ffffff'), lit=False) for a in (-9, -3, 3, 9)]
    for d in (-1, 1): L = [(X + d * 56, 34), (X + d * 104, 44), (X + d * 96, 66), (X + d * 112, 80)]; s.fill(s.line(L, 13), hexc('b8d0ff'), .9, lit=False); s.fill(s.line(L, 8), hexc('ffffff'), lit=False); [bolt(s, zig(X + d * (112 + a), 80, X + d * (112 + a * 3), 96, 2305 + a, 4, 2), 1.4) for a in (-8, -2, 4, 10)]; s.fill(ell(s, X + d * 114, 86, 26, 3), hexc('e8f2ff'), .6, lit=False)
    [bolt(s, zig(x0, 6, x1, 74, i + 2310, 8, 8), 1.6, .9) for i, (x0, x1) in enumerate(((44, 24), (366, 392), (92, 60)))]; s.lamps += [(X, 30, 260, hexc('c8dcff'), .9)]; x, y = 205, 92; s.fill(s.poly([(x - 40, y - 3), (x + 40, y - 5), (x + 32, y + 6), (x - 32, y + 7)]), hexc('8a5a3c')); s.fill(s.poly([(x - 40, y - 3), (x + 40, y - 5), (x + 39, y - 2), (x - 39, y)]), hexc('d8a870')); [bar_(s, a, y - 11, a + 1, y - 3, 'e8f0fa') for a in range(x - 36, x + 38, 9)]; r = rnd(2320); [fig(s, x - 32 + i * 8, y - 3, 1.4, hair=('1c1a20', '3a2a22', '5a4030')[i % 3], coat=('8a4a4a', '4a5a8a', 'b8904a', '5a7a5a')[i % 4]) for i in range(9)]; return s

@boss
def hunt_twin():
    """종이로 된 신한령: 하얀 의자, 그린 웃음, 가슴의 접은 자국, 두 손 끝에서 번지는 하양"""
    s = evid(2331, amb=.5); s.fill(ONE(), hexc('0c1212'), .35); r = rnd(2332); X, Y = 205, 0; n = s.noise(14, 12, 3, seed=2333); d = np.hypot((s.X - X) / 150, (s.Y - 56) / 62); s.fill((n + .9 - d * .62 > .88) & (np.abs(s.X - X) > 36), hexc('f2f4f2'), .92, lit=False); s.lamps += [(X, 20, 200, hexc('f0f6f4'), .55)]
    s.fill(s.poly([(150, 102), (146, 36), (166, 10), (205, -6), (244, 10), (264, 36), (260, 102)]), hexc('b8b0a0'), lit=False); s.fill(s.poly([(158, 102), (154, 38), (172, 16), (205, 2), (238, 16), (256, 38), (252, 102)]), hexc('d4cebf'), lit=False); [s.fill(s.line([(158 + i * 13, 100), (162 + i * 12, 22)], 1), hexc('b8b0a0'), .7, lit=False) for i in range(8)]; s.fill(s.line([(146, 36), (166, 10), (205, -6), (244, 10), (264, 36)], 2), hexc('c8a048'), lit=False)
    P = 'fbfaf4'; s.fill(s.poly([(164, 102), (166, 66), (184, 56), (226, 56), (244, 66), (246, 102)]), hexc(P), lit=False); s.fill(s.poly([(226, 56), (244, 66), (246, 102), (222, 102)]), hexc('dcdcd6'), lit=False); [s.fill(s.line(L, 1), hexc('9aa2b0'), .9, lit=False) for L in ([(184, 56), (205, 86), (226, 56)], [(205, 86), (205, 102)], [(166, 66), (196, 102)], [(244, 66), (216, 102)], [(172, 60), (170, 102)])]; s.fill(s.rect(197, 46, 213, 60), hexc('f0e4d8'), lit=False)
    s.fill(ell(s, X, 34, 17, 20), hexc('fdf0e6'), lit=False); s.fill(ell(s, X, 22, 21, 16) & (s.Y < 28), hexc('ffffff'), lit=False); [s.fill(s.poly(L), hexc('ffffff'), lit=False) for L in ([(184, 20), (194, 24), (190, 44), (184, 52), (181, 36)], [(226, 20), (216, 24), (220, 44), (226, 50), (229, 36)], [(190, 20), (200, 18), (194, 34)], [(200, 18), (212, 18), (205, 33)], [(210, 18), (221, 20), (217, 34)])]; [s.fill(s.line([(a, 10), (a + 2, 26)], 1), hexc('b8bcc8'), .9, lit=False) for a in (188, 196, 205, 214, 220)]
    [s.fill(ell(s, X + q * 7, 36, 3.2, 2.2), hexc('0a0a10'), lit=False) or s.fill(s.line([(X + q * 3, 33), (X + q * 11, 33.4)], 1), hexc('4a4450'), lit=False) for q in (-1, 1)]; s.fill(s.line([(195, 43), (199, 46), (205, 47), (211, 46), (215, 43)], 1), hexc('a8484a'), lit=False); s.fill(s.line([(205, 14), (205, 54)], 1), hexc('b8bcc8'), .55, lit=False); s.fill(s.line([(188, 40), (222, 38)], 1), hexc('b8bcc8'), .45, lit=False)
    for q in (-1, 1):
        L = [(X + q * 38, 70), (X + q * 66, 84), (X + q * 84, 62)]; s.fill(s.line(L, 12), hexc(P if q < 0 else 'e4e4de'), lit=False); s.fill(s.line([(X + q * 40, 68), (X + q * 66, 80)], 1), hexc('9aa2b0'), lit=False); hx, hy = X + q * 86, 56; s.fill(ell(s, hx, hy, 6, 5.4), hexc('ffffff'), lit=False)
        if q > 0: [s.fill(s.line([(hx + a, hy - 3), (hx + a * 2.2, hy - 15 + abs(a))], 2), hexc('ffffff'), lit=False) for a in (-4, -1.4, 1.4, 4)]
        else: s.fill(s.poly([(hx - 12, hy - 14), (hx + 6, hy - 14), (hx + 3, hy - 3), (hx - 9, hy - 3)]), hexc('ffffff'), lit=False); s.fill(s.rect(hx - 12, hy - 14, hx + 6, hy - 13), hexc('c8a048'), lit=False); s.fill(s.line([(hx - 9, hy - 10), (hx + 2, hy - 10)], 1), hexc('b8bcc8'), lit=False)
    for i in range(46): a, b, q, t = r.uniform(20, 390), r.uniform(4, 98), r.uniform(2, 6), r.uniform(0, 6); abs(a - X) > 48 and s.fill(s.poly([(a + np.cos(t) * q, b + np.sin(t) * q), (a + np.cos(t + 1.6) * q, b + np.sin(t + 1.6) * q * .7), (a + np.cos(t + 3.1) * q, b + np.sin(t + 3.1) * q)]), hexc(('ffffff', 'dfe4e8')[i % 2]), lit=False)
    [s.fill(ell(s, a, b, 6, 4), hexc('ffffff'), lit=False) or [s.fill(s.line([(a + q, b - 2), (a + q * 1.7, b - 10)], 2), hexc('ffffff'), lit=False) for q in (-4, -1.4, 1.4, 4)] for a, b in ((60, 84), (98, 36), (330, 88), (356, 34))]; s.fill(s.rect(228, 92, 240, 93), hexc('5a6070'), lit=False); return s

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[2:] or list(B): SWAP.clear(); B[n]().finish(os.path.join(out, n + '.png'), ncolors=200); print('ok', n)
if __name__ == '__main__': main()
