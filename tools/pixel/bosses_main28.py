# 본 게임 28챕터 전투 그림. 사용: python3 tools/pixel/bosses_main28.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main28 import *
from bosses_main24 import outline
B = {}
def boss(f): B[f.__name__] = f; return f
@boss
def sandbar():
    """섬인 척하던 것: 축구장만 한 넙치, 한쪽에 몰린 두 눈, 등에 진 모래와 갈대, 쏟아지는 강물"""
    s = seoul28('cd', 9401, 46, tx=352, tw=13); s.fill(s.rect(0, 48, W, H), s.vgrad([(48, hexc('5cb0cc')), (102, hexc('1c6890'))]), lit=False); r = rnd(9402); [s.fill(s.rect(x, y, x + l, y + 1), hexc('d8f4f8'), .5, lit=False) for x, y, l in zip(r.uniform(0, W, 60), r.uniform(46, 100, 60), r.uniform(4, 14, 60))]
    [fboat(s, x, y, .62, d, hull=h, lamps=False, seed=int(x)) for x, y, d, h in ((22, 54, 1, 'c84a3c'), (56, 52, 1, '2f6a9a'), (388, 58, -1, '3c7a68'))]; X, Yc = 214, 54
    body = [(56, 66), (84, 44), (124, 26), (176, 14), (232, 10), (288, 18), (326, 34), (344, 50), (350, 66), (330, 82), (284, 94), (224, 98), (164, 94), (104, 84)]
    def go():
        poly_(s, [(62, 62), (30, 34), (14, 28), (22, 50), (16, 62), (24, 78), (18, 92), (34, 84), (62, 70)], 'a8895c'); [line_(s, [(60, 65), (20 + abs(i) * 2, 60 + i * 8)], 1, '7c6240') for i in range(-3, 4)]
        t = np.linspace(0, 1, 40); [poly_(s, [(84 + i * 9.6, 45 - np.sin((i + .5) / 26 * np.pi) * 36 + 2), (88 + i * 9.6, 34 - np.sin((i + .5) / 26 * np.pi) * 40 - (i % 2) * 3), (94 + i * 9.6, 45 - np.sin((i + 1) / 26 * np.pi) * 36 + 2)], 'c8a870') for i in range(26)]; [poly_(s, [(104 + i * 9.0, 84 + np.sin((i + .5) / 25 * np.pi) * 12), (106 + i * 9.0, 94 + np.sin((i + .5) / 25 * np.pi) * 13), (113 + i * 9.0, 84 + np.sin((i + 1) / 25 * np.pi) * 12)], 'c8a870') for i in range(25)]
        m = poly_(s, body, 'b89868'); s.fill(m & (s.noise(26, 12, 3, seed=9403) > .54), hexc('d4b888')); s.fill(m & (s.noise(12, 8, 2, seed=9404) > .66), hexc('8c7048')); row = np.floor(s.Y / 6); q = np.hypot((s.X + (row % 2) * 4) % 8 - 4, s.Y % 6 - 1); s.fill(m & (np.abs(q - 4) < .7), hexc('8c7048'), .45); s.fill(m & (s.Y > 74 - (s.X - 205) * .02) & (s.noise(20, 6, 2, seed=9405) > .5), hexc('8c7048'), .6)
        line_(s, [(84, 62), (140, 52), (200, 50), (262, 46), (300, 40)], 2, 'e8d0a0'); [s.fill(ell(s, x, y, a, b), hexc('e4c890')) for x, y, a, b in ((150, 36, 9, 5), (190, 74, 11, 6), (236, 30, 8, 5), (120, 62, 7, 4), (246, 78, 9, 5), (176, 24, 6, 3))]; [s.fill(ell(s, x, y, a * .5, b * .5), hexc('8c5c40')) for x, y, a, b in ((150, 36, 9, 5), (190, 74, 11, 6), (236, 30, 8, 5), (120, 62, 7, 4), (246, 78, 9, 5), (176, 24, 6, 3))]
        poly_(s, [(284, 58), (274, 72), (258, 78), (268, 60)], 'a07c4c'); line_(s, [(292, 26), (280, 44), (280, 64), (290, 84)], 2, '6c5438'); poly_(s, [(350, 62), (326, 66), (310, 74), (326, 76), (346, 72)], '4c2c34'); [poly_(s, [(x, 67 + (344 - x) * .12), (x + 5, 66 + (344 - x) * .12), (x + 2, 72 + (344 - x) * .05)], 'fbf4e2') for x in range(316, 346, 6)]
    outline(s, go, '3c2c30')
    for ex, ey, rr in ((302, 34, 10), (326, 48, 9)): s.fill(s.disc(ex, ey, rr + 1.6), hexc('3c2c30')); s.fill(s.disc(ex, ey, rr), hexc('c8a870')); s.glowfill(s.disc(ex, ey, rr - 1.8), hexc('ffd040'), .8); s.fill(ell(s, ex + 1, ey, rr * .62, rr * .34), hexc('14101c'), lit=False); s.fill(s.disc(ex - 2, ey - 2.6, 1.6), hexc('ffffff'), lit=False); s.lamps.append((ex, ey, 34, hexc('ffd860'), .45))
    top = lambda x: np.interp(x, [84, 124, 176, 232, 288], [44, 26, 14, 10, 18]); [(s.fill(ell(s, x, top(x) + 2, 15, 4), hexc('ecdcb8')), [line_(s, [(x + a, top(x) + 1), (x + a + 2 + a * .15, top(x) - 14 - (a * 5) % 6)], 1, ('7c9850', '9cb060')[a % 2]) for a in range(-12, 13, 3)]) for x in (124, 170, 226)]
    s.fill((s.Y > 84) & (s.noise(16, 4, 2, seed=9406) > .42), hexc('e8f8fc'), .9, lit=False); s.fill((s.Y > 92), hexc('3c90b4'), .55, lit=False); s.fill((s.Y > 90) & (s.noise(13, 3, 2, seed=9407) > .54), hexc('ffffff'), .9, lit=False); [line_(s, [(x, y), (x + r.uniform(-2, 2), y + l)], 1, 'e8f8fc', .9, False) for x, y, l in zip(r.uniform(90, 340, 46), r.uniform(20, 78, 46), r.uniform(5, 14, 46))]; [line_(s, [(x, y), (100 + i * 46, 60 + (i % 2) * 10)], 1, 'f0e4c8', .9) for i, (x, y) in enumerate(((22, 50), (56, 48)))]; s.mis = (s.Y < 40) & (s.X > 330); return s
@boss
def overprint():
    """겹쳐 찍힌 문지기: 한 사람이 네 번 찍혔고 네 번 다 비뚤다. 몸에 얼굴 27개"""
    s = Scene('cn', 9411); s.t = dict(s.t, amb=.95); s.fill(ONE(), s.vgrad([(0, hexc('f4ecd8')), (H, hexc('e0d8cc'))])); X = 205; dots(s, s.X < X, CY, 7, .85, 0, H, True, .5); dots(s, s.X >= X, MG, 7, .85, 0, H, True, .45); dots(s, ONE(), YL, 7, .8, 30, H, False, .6); r = rnd(9412)
    [(bar_(s, X - 200 + i * 6, 78 + i * 6, X + 200 - i * 6, 85 + i * 6, 'c0b8c8'), bar_(s, X - 200 + i * 6, 78 + i * 6, X + 200 - i * 6, 79.4 + i * 6, 'fbf8f0')) for i in (3, 2, 1, 0)]
    def bodym(dx, dy, sc):
        P = lambda pts: s.poly([(X + dx + a * sc, 100 + dy + b * sc) for a, b in pts])
        m = P([(-34, 6), (-40, -34), (-58, -8), (-74, 2), (-80, -6), (-62, -26), (-46, -58), (-22, -66), (22, -66), (46, -58), (66, -30), (92, -44), (98, -36), (72, -14), (58, -8), (40, -34), (34, 6)]); return m | s.disc(X + dx, 100 + dy - 78 * sc, 17 * sc) | P([(-8, -70), (8, -70), (8, -60), (-8, -60)])
    M = [(bodym(-13, -3, 1.04), CY), (bodym(12, 2, 1.0), MG), (bodym(2, -7, .97), YL)]; acc = np.ones_like(s.rgb)
    for m, c in M: acc = np.where(m[..., None], acc * (hexc(c) * .92 + .08), acc)
    anym = M[0][0] | M[1][0] | M[2][0]; s.rgb[:] = np.where(anym[..., None], np.clip(acc, .06, 1), s.rgb); s.lit[anym] = False
    k = bodym(0, 0, .94); core = M[0][0] & M[1][0] & M[2][0] & k; s.fill(core, hexc('20203a'), .62, lit=False); dots(s, core, '0c0c20', 5, 1.0, 10, 100, False, .7)
    F = [(X, 20, 11)] + [(X + a, b, 6.4) for a, b in ((-30, 44), (-15, 41), (0, 42), (15, 41), (30, 44))] + [(X + a, b, 5.8) for a, b in ((-27, 57), (-13, 55), (0, 56), (13, 55), (27, 57))] + [(X + a, b, 5.6) for a, b in ((-25, 70), (-12, 68), (0, 69), (12, 68), (25, 70))] + [(X + a, b, 5.2) for a, b in ((-23, 82), (-8, 81), (8, 81), (23, 82))] + [(X + a, b, 4.6) for a, b in ((-46, 62), (-54, 76), (-66, 88), (50, 62), (64, 72), (78, 64), (90, 56))]
    for i, (x, y, q) in enumerate(F):
        for d, c in ((-1.8, CY), (1.8, MG)): s.fill(ell(s, x + d, y, q * .86, q), hexc(c), .8, lit=False)
        s.fill(ell(s, x, y, q * .84, q), hexc(('fbf4e2', 'fff0c8', 'f4ecf4')[i % 3]), lit=False); e = q * .34; [s.fill(s.rect(x + d * e - q * .13, y - q * .28, x + d * e + q * .15, y + q * .06), hexc('20203a'), lit=False) for d in (-1, 1)]; s.fill(ell(s, x, y + q * .48, q * (.18 + .12 * (i % 3)), q * (.14 + .10 * (i % 4))), hexc('20203a'), lit=False)
    for i in range(26): x, y = (r.uniform(6, 116), r.uniform(312, 400))[i % 2], r.uniform(6, 74); w = r.uniform(12, 30); line_(s, [(x, y), (x + w, y + r.uniform(-1, 1))], 1, (CY, MG, KK)[i % 3], .8, False)
    [reg(s, x, y, 6) for x, y in ((22, 18), (388, 18))]; bars28(s, 8, 90, 7); poly_(s, [(146, 96), (264, 94), (274, 102), (138, 102)], 'ffffff', 1, False); poly_(s, [(264, 94), (274, 102), (252, 102)], 'c8c0d0', 1, False); return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); finish28(B[n](), os.path.join(out, n + ".png")); print("ok", n)
