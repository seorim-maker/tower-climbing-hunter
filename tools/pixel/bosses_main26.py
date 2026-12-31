# 본 게임 26챕터 전투 그림. 사용: python3 tools/pixel/bosses_main26.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main26 import *
from scenes_main26 import shaft26
from bosses_main24 import outline
B = {}
def boss(f): B[f.__name__] = f; return f
def chalk(s, m, c, seed, a=.95, g=.46):
    """분필로 문질러 칠한 면"""
    s.fill(m, hexc(c), a * .55, lit=False); s.fill(m & (s.noise(5, 1.6, 2, seed=seed) > g), hexc(c), a, lit=False); s.fill(m & (((s.X + s.Y * 1.4) % 6) < 1.6), hexc(c), a * .8, lit=False)
@boss
def chalk_guard():
    """분필 근위병: 털모자가 몸의 반인 납작한 병정. 무릎이 거꾸로 붙었고 총이 저보다 길다"""
    s = shaft26(7301, .62); poly_(s, [(0, 88), (W, 88), (W, H), (0, H)], 'b8a47c'); bar_(s, 0, 88, W, 90, 'dcc8a0'); X = 205; s.fill(s.poly([(X - 30, 0), (X + 50, 0), (X + 130, H), (X - 120, H)]), hexc('fff0c8'), .12, lit=False)
    [cdoor(s, x, 86, 46, 72, f, d, .75) for x, f, d in ((42, False, 1), (100, True, -1), (322, False, -1), (378, True, 1))]
    hat = ell(s, X, 20, 33, 27) & (s.Y < 32); chalk(s, hat, 'f6f6f0', 7302, .98, .40); r = rnd(7303); [line_(s, [(X + a * 33, 20 - 26 * np.sqrt(max(0, 1 - a * a))), (X + a * 38, 16 - 30 * np.sqrt(max(0, 1 - a * a)))], 1, CHK, .8, False) for a in np.linspace(-.98, .98, 26)]
    face = s.rect(X - 21, 30, X + 21, 50); s.fill(face, hexc('8c7a5e')); chalk(s, face, 'f0dcc8', 7304, .5, .6); L = lambda pts, w=2, c=CHK, a=.98: line_(s, pts, w, c, a, False); L([(X - 21, 31), (X - 20, 50), (X + 20, 50), (X + 21, 31)]); [s.fill(s.disc(X + d * 9, 36, 2.6), hexc(CHK), lit=False) for d in (-1, 1)]; L([(X - 8, 44), (X - 3, 42), (X + 3, 42), (X + 8, 44)]); L([(X - 21, 33), (X - 14, 47), (X, 50)], 1, 'e8c050')
    coat = s.poly([(X - 30, 51), (X + 30, 51), (X + 27, 84), (X - 27, 84)]); chalk(s, coat, 'e0503c', 7305, .92, .42); L([(X - 30, 51), (X - 27, 84), (X + 27, 84), (X + 30, 51), (X - 30, 51)]); [s.fill(s.disc(X, 56 + i * 7, 2), hexc('ffe070'), lit=False) for i in range(4)]; L([(X - 27, 73), (X + 27, 73)], 3)
    L([(X - 30, 54), (X - 52, 66), (X - 40, 80)], 3); s.fill(s.disc(X - 39, 81, 4), hexc(CHK), lit=False); L([(X + 30, 54), (X + 54, 60), (X + 62, 48)], 3); s.fill(s.disc(X + 62, 46, 4.4), hexc(CHK), lit=False); L([(X + 62, 92), (X + 62, 2)], 4); L([(X + 62, 2), (X + 62, -4)], 2, 'fffbe0'); L([(X + 56, 60), (X + 68, 76)], 3)
    [(L([(X + d * 12, 84), (X + d * 24, 91), (X + d * 10, 101)], 4), L([(X + d * 10, 101), (X + d * 22, 101)], 4)) for d in (-1, 1)]; ktext(s, '교대', 139, 3, .84, CHK, 0, .9); ktext(s, '언제', 274, 3, .84, CHK, 0, .9); motes(s, 60, (90, 20, 330, 100), 'ffffff', 7306, .85); s.lamps += [(X, 40, 110, hexc('fff4d8'), .5)]; return s
@boss
def kalix26():
    """벽을 내린 손: 톱니 앞에 도사린 그림자. 얼굴이 하얗게 문질러졌고, 손이 문을 그리고 지운다"""
    s = mech(7311, .56); lever(s, 20, 74); X = 210; s.fill(s.poly([(X - 40, 0), (X + 40, 0), (X + 150, H), (X - 150, H)]), hexc('fff0c0'), .10, lit=False)
    [cdoor(s, x, 80, 34, 60, f, d, a) for x, f, d, a in ((330, False, -1, .95), (376, True, 1, .7), (122, True, 1, .6))]; K, K2, K3 = '15131b', '26222e', '3a3444'
    def go():
        poly_(s, [(X - 40, 106), (X - 48, 70), (X - 34, 48), (X - 12, 42), (X + 12, 42), (X + 34, 48), (X + 48, 70), (X + 42, 106)], K); poly_(s, [(X - 34, 48), (X - 12, 42), (X - 4, 60), (X - 24, 84), (X - 46, 72)], K2); s.fill(ell(s, X, 24, 20, 22), hexc(K)); [poly_(s, [(X + a, 6), (X + a + 5, -5 - (a % 3) * 2), (X + a + 9, 8)], K) for a in (-18, -9, 0, 9)]
        for d, pts in ((-1, [(X - 36, 52), (X - 72, 44), (X - 104, 56)]), (1, [(X + 36, 52), (X + 74, 60), (X + 104, 42)])):
            line_(s, pts, 13, K); line_(s, [(a, b - 4) for a, b in pts], 2, K3); hx, hy = pts[-1]; s.fill(ell(s, hx + d * 6, hy, 12, 11), hexc(K)); [line_(s, [(hx + d * 10, hy - 6 + i * 5), (hx + d * 30, hy - 14 + i * 9)], 5, K) for i in range(4)]; line_(s, [(hx + d * 4, hy + 6), (hx - d * 2, hy + 20)], 5, K)
    outline(s, go, '6a5a4c'); f = ell(s, X, 25, 14.5, 16); s.fill(f, hexc('eceae4'), .95, lit=False); s.fill(f & (s.noise(9, 2.2, 2, seed=7312) > .60), hexc('c8c4bc'), .9, lit=False); [line_(s, [(X - 12, 16 + i * 5), (X + 12, 13 + i * 5)], 1, 'ffffff', .9, False) for i in range(5)]
    poly_(s, [(X - 18, 60), (X + 18, 60), (X + 21, 104), (X - 21, 104)], KORG, .30); line_(s, [(X, 60), (X, 104)], 1, 'ffc080', .5); bar_(s, X - 14, 66, X - 3, 71, 'ffffff', .6); s.fill(ell(s, X + 128, 24, 3, 2.4), hexc(LRED), .0)
    line_(s, [(338, 27), (346, 20)], 4, 'ffffff', 1, False); s.fill(s.disc(X - 116, 60, 14) & (s.noise(4, 2, 2, seed=7313) > .5), hexc('f4f4ee'), .7, lit=False); [s.fill(ell(s, x, y, w, 3), hexc('f0eee6'), .5, lit=False) for x, y, w in ((86, 52, 16), (98, 72, 20), (70, 66, 12))]
    line_(s, [(X + 126, 57), (X + 129, 57)], 2, 'ff9ac0', 1, False); motes(s, 70, (40, 6, 390, 98), 'ffffff', 7314, .8); s.lamps += [(X, 26, 60, hexc('fff8e8'), .5), (X, 60, 150, hexc('ffe0a8'), .30)]; ktext(s, '똑', 156, 2, .9, CHK, 0, .85); ktext(s, '똑', 250, 6, .8, CHK, 0, .75); ktext(s, '똑', 268, 0, .8, CHK, 0, .75); return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); B[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
