# 본 게임 21챕터 전투 그림. 사용: python3 tools/pixel/bosses_main21.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main9 import bar_, ell
from scenes_main15 import ONE
from scenes_main21 import kilnroom, corridor, flood_, redlamp, shoes_, RED, PAP
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def riv_kiln():
    """폐기 3호기: 배에 화로가 있고 팔이 넷인 쇳덩이. 머리 자리의 틈에 누런 종이 한 장"""
    s = kilnroom(2501, .42, False); s.fill(s.rect(150, 34, 262, 78), hexc('0a0e10'), lit=False); X = 205; ST, DK, LT = hexc('6e7e82'), hexc('3a484c'), hexc('a4b4b6')
    s.lamps += [(X, 66, 210, hexc('ff8a44'), .95), (60, 10, 120, hexc(RED), .5), (350, 10, 120, hexc(RED), .5)]
    def arm(P, w, d):
        s.fill(s.line(P, w + 3), hexc('161e20'), lit=False); s.fill(s.line(P, w), ST); s.fill(s.line([(a, b - w * .3) for a, b in P], max(1, w // 4)), LT); [(s.fill(s.disc(a, b, w * .9), DK), s.fill(s.disc(a, b, w * .4), LT)) for a, b in P[:-1]]
        x, y = P[-1]
        for q in (-1, 1): s.fill(s.poly([(x, y + q * 2), (x + d * 13, y + q * 12), (x + d * 24, y + q * 7), (x + d * 13, y + q * 5), (x + d * 5, y + q * 1)]), LT)
    arm([(X - 40, 34), (X - 92, 14), (X - 134, 30)], 8, -1); arm([(X + 40, 34), (X + 92, 14), (X + 134, 30)], 8, 1)
    body = s.poly([(X - 50, 26), (X + 50, 26), (X + 68, 50), (X + 62, 96), (X - 62, 96), (X - 68, 50)]); s.fill(s.poly([(X - 53, 23), (X + 53, 23), (X + 72, 50), (X + 65, 99), (X - 65, 99), (X - 72, 50)]), hexc('12181a'), lit=False); s.fill(body, ST); s.fill(body & (s.X > X + 26), DK * 1.2); s.fill(body & (s.noise(12, 6, 2, seed=2502) > .62), hexc('7a5a48'), .6); s.fill(body & (s.Y < 29), LT)
    [s.fill(s.disc(X + a, b, 1.6), DK) for a, b in [(q * 13, 32) for q in range(-3, 4)] + [(-60, 54), (60, 54), (-58, 72), (58, 72), (-55, 88), (55, 88)]]
    s.fill(ell(s, X, 66, 41, 25), hexc('141a1c'), lit=False); s.fill(np.abs(np.sqrt(((s.X - X) / 41) ** 2 + ((s.Y - 66) / 25) ** 2) - 1) < .09, LT); f = ell(s, X, 66, 37, 21.5); s.glowfill(f, hexc('c83a14'), .9); n = s.noise(9, 12, 3, seed=2503); s.glowfill(f & (n * 40 + s.Y > 78), hexc('ff8a30'), 1.0); s.glowfill(f & (n * 40 + s.Y > 90), hexc('ffe890'), 1.0); [s.fill(s.rect(X + a, 46, X + a + 3, 87) & f, hexc('20282a'), lit=False) for a in (-24, -9, 6, 21)]
    bar_(s, X - 22, 4, X + 22, 24, '4a585c'); bar_(s, X - 22, 4, X + 22, 6, 'a4b4b6'); s.fill(s.rect(X - 18, 13, X + 18, 17), hexc('06080a'), lit=False); s.fill(s.poly([(X - 13, 15), (X + 13, 15), (X + 15, 36), (X - 11, 37)]), hexc('dcc890')); [s.fill(s.rect(X - 9, y, X + w, y + 1.2), hexc('5a4a34')) for y, w in ((20, 7), (24, 9), (28, 4))]; s.fill(np.abs(np.hypot(s.X - X - 7, s.Y - 31) - 3.4) < 1, hexc('c0382c'))
    s.glowfill(s.disc(X - 13, 9.4, 2.4), hexc(RED), 1.3); s.glowfill(s.disc(X + 13, 9.4, 1.4), hexc('5a2018'), .5); s.fill(s.poly([(X - 13, 9), (30, 74), (34, 78)]), hexc('ff4a34'), .35, lit=False); s.glowfill(s.disc(32, 76, 2), hexc(RED), 1.2)
    arm([(X - 58, 58), (X - 100, 50), (X - 140, 80)], 11, -1); arm([(X + 58, 58), (X + 100, 50), (X + 140, 80)], 11, 1); [redlamp(s, x, 8, .9, 60, .3) for x in (60, 350)]
    r = rnd(2504); [s.glowfill(s.rect(x, y, x + 1.4, y + 1.4), hexc('ffb050'), .9) for x, y in zip(r.uniform(110, 300, 40), r.uniform(20, 100, 40))]; return s

@boss
def riv_eel():
    """그날 밤의 물: 옆구리를 따라 등불 같은 눈이 켜진, 복도를 가득 채운 긴 것"""
    s = corridor(2511, .34, x0=150, x1=262, y0=16, y1=78, lamps=False); s.fill(ONE(), hexc('0a1214'), .35, lit=False); s.fill(s.rect(150, 16, 262, 78), hexc('04080a'), lit=False); D, M, L = hexc('0f1a1a'), hexc('23403c'), hexc('5a8a80')
    s.lamps += [(150, 50, 210, hexc('ff6048'), .8), (330, 40, 130, hexc('ff6048'), .5)]
    def body(P, w0, w1, eye, st=3, sd=1):
        n = len(P); W_ = [w0 + (w1 - w0) * i / n for i in range(n)]
        for (x, y), w in zip(P, W_): s.fill(ell(s, x, y, w * .56 + 1.5, w * .56 + 1.5), D, lit=False)
        for (x, y), w in zip(P, W_): s.fill(ell(s, x, y, w * .54, w * .50), M)
        for (x, y), w in zip(P, W_): s.fill(ell(s, x, y - w * .30, w * .40, w * .12), L)
        for (x, y), w in zip(P, W_): s.fill(ell(s, x, y + w * .34, w * .42, w * .13), hexc('8a9a88'), .7)
        for i in range(2, n - 2, st): (x, y), w = P[i], W_[i]; s.glowfill(ell(s, x, y + w * .04, eye * (1 - .5 * i / n) * 1.5, eye * (1 - .5 * i / n)), hexc(RED), 1.2); s.glowfill(ell(s, x, y + w * .04, eye * .6 * (1 - .5 * i / n), eye * .6 * (1 - .5 * i / n)), hexc('ffe4b0'), 1.0)
    T = np.linspace(0, 1, 70); body([(120 + 330 * t, 26 + 16 * np.sin(t * 7 + 2.2)) for t in T], 22, 14, 2.6, 5); body([(170 + 260 * t, 58 + 24 * np.sin(t * 6.6 - .4)) for t in T], 40, 20, 4.2, 6)
    hx, hy = 132, 50; s.fill(ell(s, hx + 6, hy, 52, 33), D, lit=False); s.fill(ell(s, hx + 6, hy, 50, 31), M); s.fill(ell(s, hx + 12, hy - 20, 36, 7), L); s.fill(s.noise(10, 5, 2, seed=2512) > 2, L)
    J = s.poly([(hx - 52, hy - 12), (hx + 14, hy + 4), (hx + 6, hy + 16), (hx - 40, hy + 34), (hx - 58, hy + 16)]); s.fill(J, hexc('3a0c0c'), lit=False); s.glowfill(J & ell(s, hx - 16, hy + 10, 34, 13), hexc('a02018'), .55); s.glowfill(ell(s, hx - 6, hy + 9, 10, 5), hexc('ff7a50'), .7)
    s.fill(s.poly([(hx - 40, hy + 34), (hx + 8, hy + 15), (hx + 20, hy + 26), (hx - 26, hy + 44), (hx - 52, hy + 36)]), M); s.fill(s.poly([(hx - 40, hy + 34), (hx + 8, hy + 15), (hx + 10, hy + 18), (hx - 40, hy + 38)]), hexc('8a9a88'))
    for i in range(9): x = hx - 50 + i * 7; y = hy - 11.6 + i * 1.75; q = 11 - i * .6; s.fill(s.poly([(x - 2.6, y - 1), (x + 3, y), (x - 1, y + q)]), hexc('ece4cc'), lit=False)
    for i in range(7): x = hx - 38 + i * 7; y = hy + 34 - i * 2.8; s.fill(s.poly([(x - 2.6, y), (x + 3, y - 1), (x - .6, y - 10 + i * .6)]), hexc('d8d0b4'), lit=False)
    ex, ey = hx - 6, hy - 12; s.fill(ell(s, ex, ey, 9, 7), D, lit=False); s.glowfill(ell(s, ex, ey, 7, 5.4), hexc(RED), 1.2); s.glowfill(ell(s, ex, ey, 2, 5), hexc('fff0c0'), 1.2); [s.glowfill(ell(s, ex + 15 + i * 11, ey + 5 + i * 1.4, 3.6 - i * .3, 2.8 - i * .2), hexc(RED), 1.1) for i in range(3)]
    s.fill(s.poly([(hx + 6, hy - 28), (hx + 30, hy - 48), (hx + 62, hy - 40), (hx + 46, hy - 24)]), hexc('35564e')); [s.fill(s.line([(hx + 10 + i * 10, hy - 28 + i), (hx + 28 + i * 10, hy - 45 + i * 1.6)], 1), D, lit=False) for i in range(4)]
    flood_(s, 86, 2513); r = rnd(2514); [s.fill(np.abs(np.hypot((s.X - x) / 3.4, s.Y - y) - q) < .5, hexc('8aa8a8'), .6) for x, y, q in ((90, 92, 8), (250, 93, 9), (340, 91, 6))]; shoes_(s, 30, 95, 1.6); shoes_(s, 372, 98, 1.4, '6a3a2a'); [s.fill(s.rect(x, y, x + 1.6, y + 1.2), hexc('9aa4a2'), .7, lit=False) for x, y in zip(r.uniform(0, W, 50), r.uniform(4, 84, 50))]; return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); B[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
