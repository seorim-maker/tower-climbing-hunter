# 본 게임 31챕터 전투 그림. 사용: python3 tools/pixel/bosses_main31.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main31 import *
from bosses_main24 import outline
B = {}
def boss(f): B[f.__name__] = f; return f
def lastone(s, x, y, k, face=0, hold=True, seed=1):
    """끝까지 남은 이: 색이 다 빠진 사람. 눈이 무겁다. 손목에 붙들렸던 자국"""
    c = [tuple(hexc(h)) for h in ('ffffff', 'e4eaf8', 'b8c4e0', '8c9cc8')]; X = lambda a: x + a * k; Y = lambda b: y + b * k
    poly_(s, [(X(-15), Y(46)), (X(-14), Y(20)), (X(-7), Y(14)), (X(7), Y(14)), (X(14), Y(20)), (X(15), Y(46))], c[1], 1, False); poly_(s, [(X(3), Y(14)), (X(7), Y(14)), (X(14), Y(20)), (X(15), Y(46)), (X(5), Y(46))], c[2], .7, False); poly_(s, [(X(-4), Y(14)), (X(4), Y(14)), (X(0), Y(24))], c[0], 1, False)
    bar_(s, X(-3), Y(9), X(3), Y(15), c[2], 1, False); s.fill(ell(s, X(0), Y(1), 9 * k, 10.4 * k), hexc('f8faff'), lit=False); s.fill(ell(s, X(3), Y(3), 6 * k, 8 * k) & (s.X > X(4)), c[1], .8, lit=False)
    h = [[(-10, 3), (-11, -6), (-6, -12), (3, -13), (10, -7), (10, 2), (7, -4), (0, -7), (-6, -4)], [(-10, 12), (-12, -4), (-6, -12), (4, -12.6), (11, -5), (11, 13), (8, 8), (7, -3), (-5, -5), (-7, 9)], [(-9, -1), (-10, -8), (-2, -13), (8, -10), (10, -1), (6, -6), (-3, -5)]][face % 3]; poly_(s, [(X(a), Y(b)) for a, b in h], c[0], 1, False); s.fill(s.line([(X(a), Y(b)) for a, b in h[:6]], 1), c[2], .9, lit=False)
    for d in (-1, 1): s.fill(s.line([(X(d * 2.2), Y(2.2)), (X(d * 4), Y(3.2)), (X(d * 6), Y(2.4))], 1 if k < 1.6 else 2), hexc('5c6ca0'), lit=False); s.fill(s.line([(X(d * 2.6), Y(5)), (X(d * 5.4), Y(5.2))], 1), c[2], .9, lit=False)
    s.fill(s.line([(X(-1.6), Y(7.6)), (X(1.6), Y(7.8))], 1), hexc('8c9cc8'), lit=False)
    if hold:
        for d in (-1, 1): poly_(s, [(X(d * 13), Y(20)), (X(d * 17), Y(28)), (X(d * 11), Y(35)), (X(d * 7), Y(31)), (X(d * 10), Y(27))], c[1] if d < 0 else c[2], 1, False); s.fill(ell(s, X(d * 8), Y(32), 3.2 * k, 2.8 * k), hexc('fbfcff'), lit=False); s.fill(s.line([(X(d * 11.6), Y(29.4)), (X(d * 9.6), Y(34.6))], max(1, int(1.4 * k))), hexc('8c9cd0'), lit=False)
        for i in range(4): paper(s, X((i % 2) * 2 - 1), Y(30 - i * 1.6), 17 * k, 9 * k, (i - 1.5) * .12, 'fffdf4', seed + i, 2 if i == 3 else 0, .8)
@boss
def last12():
    """마지막 하나들: 세계마다 하나씩 남은 하얀 사람 12명. 남의 장을 짐처럼 던진다"""
    s = Scene('nb', 31201); nwall(s, 84, 31202, 14); s.fill(ONE(), hexc('0c1430'), .35); white31(s, 8, 31203, 1, 160); nfloor(s, 84, 31204, 'a89880', '5c5464'); s.lamps += [(205, 60, 190, hexc('e8f0ff'), .5), (205, 100, 150, hexc('ffd488'), .35)]
    for i in range(6): x = 22 + i * 73; ladder30(s, x - 4, 92, x + 5, -4, 9, 12)
    draw = lambda L: [outline(s, lambda q=q: lastone(s, *q), '24305c', 1) for q in L]
    draw([(30, 34, .95, 0, False, 1), (92, 30, .9, 1, False, 2), (322, 30, .9, 2, False, 3), (384, 34, .95, 1, False, 4), (148, 27, .85, 2, False, 5), (264, 27, .85, 0, False, 6)]); draw([(60, 50, 1.25, 2, True, 7), (352, 50, 1.25, 0, True, 8), (118, 46, 1.2, 1, True, 9), (296, 46, 1.2, 2, True, 10)]); draw([(236, 46, 1.7, 1, True, 12), (180, 41, 1.9, 0, True, 11)])
    r = rnd(31205); [paper(s, x, y, 15 * q, 9 * q, a, 'fffdf4', i, 2, .85) for i, (x, y, a, q) in enumerate(((24, 82, .5, 1.2), (96, 90, -.4, 1.1), (270, 92, .3, 1.3), (330, 88, -.6, 1.1), (392, 80, .7, 1.2), (142, 18, .8, .9), (222, 12, -.5, .9), (282, 20, .4, .8), (70, 16, -.7, .8), (356, 14, .2, .9)))]; return s
@boss
def mu31():
    """아무것도 안 적힌 책: 도시 하나만 한 하얀 책이 엎어져 내려온다. 등이 이쪽 책의 등을 찾는다"""
    s = Scene('nw', 31211); s.fill(ONE(), s.vgrad([(0, hexc('2c3c84')), (60, hexc('5468b0')), (H, hexc('8c9cd0'))])); s.skyline(100, 84, 31212, .1, 'b2', .1, 0); r = rnd(31213); m0 = s.Y > 80
    x = 0
    while x < W: w = r.uniform(5, 13); h = r.uniform(4, 17) + 8 * abs(x - 205) / 205; s.fill(s.rect(x, H - h, x + w - .5, H), hexc('1c2654'), lit=False); [s.fill(s.rect(x + 2 + a * 3, H - h + 2 + b * 3, x + 3 + a * 3, H - h + 3 + b * 3), hexc('ffd890'), lit=False) for a in range(int(w / 4)) for b in range(int(h / 4)) if r.random() > .4]; x += w
    for q, (d, c0, c1) in enumerate(((-1, 'ffffff', 'dce6fa'), (1, 'eef2fc', 'c0cdee'))):
        P = lambda u, v: (205 + d * u * 215, 84 - v * 70 - u * 20 + 26 * np.sin(u * np.pi) * (1 - .7 * v) * -.5)
        for i in range(9): L = [P(u, -.02 + i * .028) for u in np.linspace(0, 1.02, 22)]; s.fill(s.line(L, 2), hexc(c1 if i % 2 else 'ffffff'), lit=False)
        L = [P(u, .22) for u in np.linspace(0, 1.02, 22)]; s.fill(s.poly(L + [(205 + d * 220, -4), (205, -4)]), s.vgrad([(0, hexc(c0)), (70, hexc(c1))]), lit=False)
        [s.fill(s.line([P(u, .22 + j * .13) for u in np.linspace(.04, .98, 22)], 1), hexc('b4c2e8'), .5 - j * .06, lit=False) for j in range(6)]
    for i, (x, y, a) in enumerate(((52, 40, .5), (96, 58, .25), (316, 58, -.25), (360, 40, -.5))): ca, sa = np.cos(a), np.sin(a); C = [(x + u * ca - v * sa, y + u * sa + v * ca) for u, v in ((-34, -20), (28, -23), (31, 16), (-30, 19))]; s.fill(s.poly([(p + 2, q + 3) for p, q in C]), hexc('8c9ccc'), .55, lit=False); s.fill(s.poly(C), hexc('ffffff'), lit=False); s.fill(s.line(C + C[:1], 1), hexc('a8b8e0'), lit=False); s.fill(s.poly([C[2], (C[2][0] - 9, C[2][1] - 1), (C[2][0] - 1, C[2][1] - 9)]), hexc('c8d4f0'), lit=False)
    s.fill(s.poly([(192, 60), (218, 60), (212, 88), (205, 94), (198, 88)]), hexc('a4b4e0'), lit=False); s.fill(s.poly([(194, 58), (205, 60), (205, 92), (199, 87)]), hexc('f4f7ff'), lit=False); [s.fill(s.line([(195 + i * .5, 64 + i * 5), (215 - i * .5, 64 + i * 5)], 1), hexc('8c9ccc'), .8, lit=False) for i in range(5)]
    [bar_(s, 181 - i, 101 - i * 1.6, 229 + i, 102.6 - i * 1.6, ('fff4d8', 'd8c49c')[i % 2], 1, False) for i in range(4)]; [yarn(s, [(8 + i * 66, 101), (120 + i * 28, 100 - abs(i - 3)), (193 + i * 4, 95)], T31[i], 1, .5) for i in range(7)]; s.lamps += [(205, 92, 70, hexc('fff0c0'), .9), (205, 30, 200, hexc('ffffff'), .25)]
    for i in range(70): x, y = r.uniform(0, W), r.uniform(56, 100); s.fill(s.rect(x, y, x + 1 + (i % 3 == 0), y + 1), hexc('ffffff'), r.uniform(.5, 1), lit=False)
    fig(s, 170, 101, 2.0, **TAE); fig(s, 240, 101, 2.1, **HAN); return s
if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); finish28(B[n](), os.path.join(out, n + ".png")); print("ok", n)
