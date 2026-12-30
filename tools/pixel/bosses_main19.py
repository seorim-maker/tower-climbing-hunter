# 본 게임 19챕터 전투 그림. 사용: python3 tools/pixel/bosses_main19.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main9 import bar_, ell
from scenes_main15 import ONE
from scenes_main19 import birches, treeline, snowf, icicles, iwolf, coach, track
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def sib_wolf():
    """우물에서 솟은 겨울: 부서진 돌 위로 숙인 얼음의 머리, 등의 고드름, 눈보라를 뿜는 턱"""
    s = Scene('sn', 2401); s.t = dict(s.t, amb=.62); s.fill(ONE(), s.vgrad([(0, hexc('050a18')), (50, hexc('142846')), (102, hexc('2c4a6c'))]), lit=False); treeline(s, 58, 2402, .35, 26, .4); birches(s, 60, 26, 2403, .35, (34, 58), leaf=False); snowf(s, 66, 2404, '8caeca'); X = 205; n = s.noise(26, 12, 3, seed=2405); d = np.hypot((s.X - X) / 170, (s.Y - 34) / 50); s.fill((n + .55 - d * .55 > .72), hexc('b8d4e8'), .55, lit=False); s.lamps += [(X, 30, 260, hexc('a8d8f8'), .7)]
    body = s.poly([(X - 150, 84), (X - 128, 48), (X - 82, 26), (X - 30, 18), (X + 30, 18), (X + 82, 26), (X + 128, 48), (X + 150, 84), (X + 90, 98), (X - 90, 98)]); s.fill(body, hexc('88aac4'), lit=False); m2 = s.noise(9, 7, 3, seed=2406); s.fill(body & (m2 > .5), hexc('a8c8de'), lit=False); s.fill(body & (m2 > .64), hexc('d4e8f4'), lit=False)
    r = rnd(2407)
    for a in np.linspace(-138, 138, 27): h = 16 + (1 - abs(a) / 150) * 20 + r.uniform(-4, 6); y = 50 - (1 - (a / 150) ** 2) * 32 + 6; s.fill(s.poly([(X + a - 5, y + 6), (X + a + 5, y + 6), (X + a * 1.12 + r.uniform(-3, 3), y - h)]), hexc(('eef8fe', 'c4dcec', 'ffffff')[int(r.integers(3))]), lit=False)
    # 머리: 앞으로 숙인 쐐기꼴
    H = lambda L: s.poly([(X + a, b) for a, b in L]); s.fill(H([(-52, 24), (-60, 2), (-40, 14), (-18, 10), (18, 10), (40, 14), (60, 2), (52, 24), (44, 50), (24, 72), (-24, 72), (-44, 50)]), hexc('dcecf6'), lit=False); s.fill(H([(-52, 24), (-60, 2), (-40, 14), (-30, 30), (-40, 52)]) | H([(52, 24), (60, 2), (40, 14), (30, 30), (40, 52)]), hexc('a4c4da'), lit=False); s.fill(H([(-14, 12), (14, 12), (10, 48), (15, 62), (-15, 62), (-10, 48)]), hexc('ffffff'), lit=False); s.fill(H([(-9, 56), (9, 56), (5, 63), (-5, 63)]), hexc('14263e'), lit=False)
    for q in (-1, 1): s.fill(s.poly([(X + q * 9, 36), (X + q * 40, 22), (X + q * 37, 35), (X + q * 18, 42)]), hexc('0a1830'), lit=False); s.glowfill(s.poly([(X + q * 14, 36.4), (X + q * 36, 26), (X + q * 32, 34), (X + q * 19, 39)]), hexc('2ca4f4'), 1.0); s.fill(s.rect(X + q * 25 - 1, 29, X + q * 25 + 1, 37), hexc('ffffff'), lit=False); s.fill(s.line([(X + q * 8, 33), (X + q * 42, 18)], 2), hexc('6a90ac'), lit=False)
    s.fill(H([(-32, 64), (0, 68), (32, 64), (28, 88), (12, 98), (-12, 98), (-28, 88)]), hexc('081226'), lit=False); [s.fill(H([(a - 3, 64 + (32 - abs(a)) * .1), (a + 3, 64 + (32 - abs(a)) * .1), (a, 64 + q)]), hexc('ffffff'), lit=False) for a, q in ((-28, 14), (-21, 20), (-14, 12), (-7, 10), (0, 9), (7, 10), (14, 12), (21, 20), (28, 14))]; [s.fill(H([(a - 3, 97 - abs(a) * .3), (a + 3, 97 - abs(a) * .3), (a, 85)]), hexc('e4f2fa'), lit=False) for a in (-20, -12, -4, 4, 12, 20)]; s.fill(H([(-24, 86), (24, 86), (13, 101), (-13, 101)]) & (s.Y > 95), hexc('a4c4da'), lit=False)
    n = s.noise(12, 6, 3, seed=2408); [s.fill((np.abs(s.Y - (82 + np.abs(s.X - X) * .06)) < 3 + np.abs(s.X - X) * .09) & ((s.X - X) * q > 22) & ((s.X - X) * q < 170) & (n > .46), hexc('ffffff'), .75, lit=False) for q in (-1, 1)]
    for q in (-1, 1): L = [(X + q * 96, 66), (X + q * 124, 74), (X + q * 116, 92)]; s.fill(s.line(L, 17), hexc('a4c4da'), lit=False); s.fill(s.line(L, 9), hexc('dcecf6'), lit=False); [s.fill(s.poly([(X + q * (106 + a) - 3, 90), (X + q * (106 + a) + 3, 90), (X + q * (104 + a), 101)]), hexc('ffffff'), lit=False) for a in (-2, 6, 14, 22)]
    [s.fill(s.poly([(a, b), (a + c, b - c * .7), (a + c * 1.7, b + 1), (a + c, b + 4)]), hexc('6a7480')) for a, b, c in ((20, 98, 10), (52, 101, 8), (340, 100, 11), (372, 97, 8), (150, 101, 7), (246, 101, 8))]; iwolf(s, 34, 84, 1.2, 1); iwolf(s, 376, 84, 1.2, -1); r = rnd(2409); [s.fill(s.rect(a, b, a + 1.6, b + 1.4), hexc('ffffff'), .9, lit=False) for a, b in zip(r.uniform(0, W, 140), r.uniform(0, 100, 140))]; return s

@boss
def sib_engine():
    """겨울을 나르는 기관차: 턱처럼 벌어진 언 앞머리, 갈비뼈 같은 관 속의 하얀 심장, 눈을 뿜는 굴뚝"""
    s = Scene('sn', 2421); s.t = dict(s.t, amb=.62); s.fill(ONE(), s.vgrad([(0, hexc('050a18')), (56, hexc('122440')), (102, hexc('24405e'))]), lit=False); treeline(s, 62, 2422, .4, 24, .75); snowf(s, 66, 2423, '86a8c4'); n = s.noise(30, 11, 3, seed=2424); m = (s.Y < 26 + n * 10) & (np.abs(s.X - 205) < 30 + (40 - s.Y) * 8) & (n > .34); s.fill(m, hexc('c4dcec'), .85, lit=False); s.fill(m & (n > .56), hexc('f6fcff'), .95, lit=False); X = 205
    [s.fill(s.line([(X + q * 14, 74), (X + q * 74, H)], 3), hexc('dff2fc'), lit=False) for q in (-1, 1)]; [s.fill(s.line([(X - 20 - j * 9, 78 + j * 7), (X + 20 + j * 9, 78 + j * 7)], 2), hexc('3a3430')) for j in range(4)]
    s.fill(ell(s, X, 42, 66, 46) & (s.Y < 84), hexc('1a2230'), lit=False); s.fill(ell(s, X, 42, 62, 43) & (s.Y < 82), hexc('5a7490'), lit=False); f = s.noise(8, 8, 3, seed=2425); s.fill(ell(s, X, 42, 62, 43) & (s.Y < 82) & (f > .48), hexc('8cacc4'), lit=False); s.fill(ell(s, X, 42, 62, 43) & (s.Y < 40) & (f > .56), hexc('d4e8f4'), lit=False); s.fill(ell(s, X, 42, 50, 34) & (s.Y < 80), hexc('0c1626'), lit=False)
    s.glowfill(ell(s, X, 34, 15, 13), hexc('8ce0ff'), .85); s.fill(ell(s, X, 34, 8, 7), hexc('ffffff'), lit=False); s.lamps += [(X, 34, 170, hexc('90d8ff'), .8)]; [s.fill(s.line([(X + a * .3, 9), (X + a, 26), (X + a * 1.05, 44), (X + a * .6, 54)], 3), hexc('b8d0e0'), lit=False) for a in (-42, -29, -15, 15, 29, 42)]; s.fill(s.line([(X - 47, 30), (X + 47, 30)], 1), hexc('b8d0e0'), .7, lit=False)
    [s.fill(s.poly([(X + q * 14, 23), (X + q * 60, 8), (X + q * 56, 21), (X + q * 28, 30)]), hexc('081020'), lit=False) or s.glowfill(s.poly([(X + q * 21, 23.6), (X + q * 53, 12.6), (X + q * 48, 20), (X + q * 29, 26.6)]), hexc('ff9a3c'), 1.05) or s.fill(s.rect(X + q * 38 - 1, 15, X + q * 38 + 1, 23), hexc('fff4d0'), lit=False) for q in (-1, 1)]
    s.fill(s.poly([(X - 58, 52), (X - 30, 58), (X, 60), (X + 30, 58), (X + 58, 52), (X + 50, 78), (X + 24, 92), (X - 24, 92), (X - 50, 78)]), hexc('050a14'), lit=False); [s.fill(s.poly([(X + a - 4, 53 + (56 - abs(a)) * .12), (X + a + 4, 53 + (56 - abs(a)) * .12), (X + a, 53 + (56 - abs(a)) * .12 + q)]), hexc('eef8fe'), lit=False) for a, q in ((-50, 15), (-39, 20), (-28, 14), (-17, 12), (-6, 11), (6, 11), (17, 12), (28, 14), (39, 20), (50, 15))]
    s.fill(s.poly([(X - 74, 70), (X - 52, 78), (X - 24, 90), (X + 24, 90), (X + 52, 78), (X + 74, 70), (X + 60, 98), (X, 104), (X - 60, 98)]), hexc('8cacc4'), lit=False); s.fill(s.poly([(X - 74, 70), (X - 52, 78), (X - 24, 90), (X + 24, 90), (X + 52, 78), (X + 74, 70), (X + 70, 75), (X + 25, 94), (X - 25, 94), (X - 70, 75)]), hexc('f0f8fc'), lit=False); [s.fill(s.poly([(X + a - 4, 90 - abs(a) * .24), (X + a + 4, 90 - abs(a) * .24), (X + a, 75 - abs(a) * .12)]), hexc('ffffff'), lit=False) for a in (-44, -33, -22, -11, 0, 11, 22, 33, 44)]
    bar_(s, X - 12, -4, X + 12, 6, '3a4a60'); s.fill(s.poly([(X - 18, -4), (X + 18, -4), (X + 15, 3), (X - 15, 3)]), hexc('8cacc4'), lit=False)
    for q in (-1, 1): L = [(X + q * 58, 30), (X + q * 92, 38), (X + q * 104, 62)]; s.fill(s.line(L, 9), hexc('3a4a60'), lit=False); s.fill(s.line(L, 4), hexc('8cacc4'), lit=False); s.fill(s.disc(X + q * 104, 74, 15), hexc('141c2a'), lit=False); s.fill(s.disc(X + q * 104, 74, 12), hexc('5a7490'), lit=False); [s.fill(s.line([(X + q * 104, 74), (X + q * 104 + np.cos(t) * 12, 74 + np.sin(t) * 12)], 1), hexc('141c2a'), lit=False) for t in np.linspace(0, 5.5, 8)]; [icicles(s, min(X + q * 62, X + q * 98), max(X + q * 62, X + q * 98), 42, 2426 + q, (6, 16), 'eef8fe', 5)]
    [s.fill(s.line([(X + q * 66, 26 - j * 5), (X + q * (150 + j * 30), 18 - j * 9)], 1), hexc('dff2fc'), .5, lit=False) for q in (-1, 1) for j in range(3)]
    for q in (-1, 1): n2 = s.noise(14, 7, 3, seed=2430 + q); s.fill(((s.X - X) * q > 60) & (np.abs(s.Y - (88 + np.abs(s.X - X) * .02)) < 4 + np.abs(s.X - X) * .06) & (n2 > .44), hexc('f4fafe'), .85, lit=False)
    [birch_(s, a, b) for a, b in ((22, 96), (388, 98))]; r = rnd(2431); [s.fill(s.line([(a, b), (a + (a - X) * .05, b + (b - 40) * .05)], 1), hexc('ffffff'), .9, lit=False) for a, b in zip(r.uniform(0, W, 120), r.uniform(0, 100, 120))]; return s
def birch_(s, x, y): s.fill(s.poly([(x - 6, y + 8), (x - 5, -4), (x + 5, -4), (x + 6, y + 8)]), hexc('c4d4e0'), lit=False); [s.fill(s.rect(x - 5, b, x - 5 + c, b + 2), hexc('1c2432'), lit=False) for b, c in ((6, 6), (17, 4), (31, 8), (44, 5), (58, 7), (71, 4), (84, 8))]; s.fill(s.rect(x + 1, 0, x + 5, y + 8), hexc('8ca4b8'), .8, lit=False)

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[2:] or list(B): SWAP.clear(); B[n]().finish(os.path.join(out, n + '.png'), ncolors=200); print('ok', n)
if __name__ == '__main__': main()
