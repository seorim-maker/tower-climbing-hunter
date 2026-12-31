# 본 게임 23챕터 전투 그림. 사용: python3 tools/pixel/bosses_main23.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main9 import bar_, ell
from scenes_main15 import ONE
from scenes_main22 import ktext
from scenes_main23 import june16, cliffs, pebble, line_, poly_, gull, water
B = {}
def boss(f): B[f.__name__] = f; return f
D = '1a2024'

@boss
def voy_conch():
    """등대고둥: 집채만 한 고둥이 등대를 껍데기로 졌다. 유리 속에서 20년 졸인 불빛이 이쪽을 본다"""
    s = june16(5801, 50, ((40, 14, 26), (356, 12, 28)), ((90, 20, 1.2), (316, 26, 1.1), (376, 34, 1.0))); s.t = dict(s.t, amb=.92); water(s, 50, 66, 5802, .5); cliffs(s, [(296, 58), (310, 30), (350, 18), (W, 12)], 5803); pebble(s, 64, 5804); X = 205; S0, S1, S2 = '7a3c30', 'c06a50', 'eca482'
    # 다리와 집게
    for d in (-1, 1):
        for a, b, h, w in ((40, 86, 30, 9), (52, 118, 40, 9), (58, 150, 34, 8)):
            P = [(X + d * a, 74), (X + d * (a + b) / 2, 74 - h), (X + d * b, 98)]; line_(s, P, w + 3, D, 1, False); line_(s, P, w, S1); line_(s, [(x, y - w * .28) for x, y in P], 2, S2); s.fill(s.disc(P[1][0], P[1][1], w * .62), hexc(S2)); poly_(s, [(P[2][0] - 5, 92), (P[2][0] + 5, 92), (P[2][0] + d * 3, 102)], S0)
        x, y = X + d * 64, 84; line_(s, [(X + d * 30, 86), (x, y - 4)], 15, D, 1, False); line_(s, [(X + d * 30, 86), (x, y - 4)], 12, S1); s.fill(ell(s, x + d * 12, y, 21, 13), hexc(D), lit=False); m = ell(s, x + d * 12, y, 19, 11.4); s.fill(m, hexc(S1)); s.fill(m & (s.Y < y - 4), hexc(S2)); s.fill(m & (s.noise(4, 4, 2, seed=5805 + d) > .62), hexc('f4e8cc')); poly_(s, [(x + d * 16, y + 1), (x + d * 34, y - 3), (x + d * 34, y + 4)], 'd8ccb0'); [poly_(s, [(x + d * (20 + i * 4), y - 1 - i * .5), (x + d * (22 + i * 4), y + 1.6), (x + d * (24 + i * 4), y - 1.6 - i * .5)], 'fff8e8') for i in range(3)]
    # 등대 껍데기: 돌돌 말린 아래층과 줄무늬 탑
    for i, (w, y, h) in enumerate(((56, 78, 15), (49, 66, 13), (42, 55, 11))): s.fill(ell(s, X, y, w + 2, h + 2), hexc(D), lit=False); m = ell(s, X, y, w, h); s.fill(m, hexc('f4ecd8' if i % 2 else 'd84a38')); s.fill(m & (s.X > X + w * .35), hexc('000000'), .2); s.fill(m & (np.abs(np.sin((s.X - X) * .17 + i)) > .985), hexc('8a5a4a'), .6); s.fill(m & (s.Y < y - h * .55), hexc('ffffff'), .35)
    T = [(X - 34, 50), (X - 21, 8), (X + 21, 8), (X + 34, 50)]; poly_(s, [(X - 37, 52), (X - 23, 6), (X + 23, 6), (X + 37, 52)], D, 1, False); t = poly_(s, T, 'fbf6ea'); s.fill(t & (((s.Y - s.X * .12 + 25).astype(int) // 9) % 2 == 0), hexc('d84a38')); s.fill(t & (s.X > X + 8), hexc('000000'), .16); s.fill(t & (s.X < X - 14), hexc('ffffff'), .22); r = rnd(5806); [s.fill(s.disc(x, y, z), hexc(('e8e0cc', 'a8a090')[i % 2])) for i, (x, y, z) in enumerate(zip(r.uniform(X - 44, X + 44, 26), r.uniform(40, 84, 26), r.uniform(1.2, 2.8, 26)))]
    bar_(s, X - 27, 4, X + 27, 8, D, 1, False); [bar_(s, X - 25 + i * 7, -1, X - 24 + i * 7, 5, D, 1, False) for i in range(8)]
    # 유리: 외눈. 화면 위 끝을 넘는다
    s.glowfill(s.rect(X - 16, -4, X + 16, 4), hexc('fff2a0'), 1.2)
    # 눈자루와 불빛
    for d in (-1, 1): P = [(X + d * 14, 84), (X + d * 22, 70), (X + d * 20, 58)]; line_(s, P, 6, D, 1, False); line_(s, P, 4, S2); s.fill(s.disc(X + d * 20, 56, 7), hexc(D), lit=False); s.glowfill(s.disc(X + d * 20, 56, 5.6), hexc('ffe880'), .9); s.fill(ell(s, X + d * 20, 56, 1.8, 4.2), hexc('16100c'), lit=False); s.lamps.append((X + d * 20, 56, 40, hexc('fff0a0'), .7))
    m = ell(s, X, 92, 30, 9); s.fill(m, hexc(S0)); s.fill(ell(s, X, 95, 20, 5), hexc('2a1010'), lit=False); [line_(s, [(X - 18 + i * 6, 92), (X - 20 + i * 6.6, 101)], 2, S2) for i in range(7)]
    poly_(s, [(X - 16, -4), (X - 16, 4), (-10, 44), (-10, 8)], 'fff6c0', .32, False); s.lamps += [(X, 0, 150, hexc('fff0b0'), .6)]; r = rnd(5807); [s.fill(s.rect(x, y, x + 2, y + 2), hexc('ffffff'), .9, lit=False) for x, y in zip(r.uniform(0, 150, 26), r.uniform(20, 60, 26))]; return s

@boss
def voy_knight():
    """물때 기사단: 물결로 된 말에 올라탄 빈 갑옷. 깃발 대신 물때표. 뒤에 서른 개의 창"""
    s = june16(5811, 44, ((40, 10, 26), (350, 8, 30)), ((120, 10, 1.3), (300, 16, 1.2), (24, 26, 1.0), (386, 24, 1.1))); s.t = dict(s.t, amb=.90); water(s, 44, 64, 5812, .9); X = 205; r = rnd(5813); BL, CY, FO = '2c7c94', '84d0d8', 'f4ffff'
    for i in range(15): x = 8 + i * 28 + r.uniform(-5, 5); y = 58 + (i % 3) * 3; abs(x - X) > 62 and (line_(s, [(x + 5, y - 4), (x - 5, y - 46)], 2, 'c8b088'), poly_(s, [(x - 7, y - 44), (x - 5.4, y - 54), (x - 3, y - 45)], 'e8f0f0'), s.fill(s.disc(x, y - 20, 5.4), hexc('7c8884')), bar_(s, x - 4, y - 21, x + 4, y - 18.6, '0c1c24'), s.glowfill(s.rect(x - 2.6, y - 20.6, x + 2.6, y - 19.4), hexc('7cf0f0'), .7), poly_(s, [(x - 8, y + 4), (x - 7, y - 14), (x + 7, y - 14), (x + 8, y + 4)], '6a7874'))
    # 물마루
    t = 60 - 7 * np.abs(np.sin(s.X / 23 + 1)) - 4 * np.abs(np.sin(s.X / 9)); m = s.Y > t; s.fill(m, s.vgrad([(50, hexc('6cc4cc')), (H, hexc('1c6078'))])); s.fill(m & (np.abs(s.Y - t) < 2.6), hexc(FO), .95, lit=False); s.fill(m & (s.noise(20, 5, 3, seed=5814) > .58), hexc('b8ecec'), .7, lit=False)
    # 달려드는 말과 기사: 옆모습. 먼저 그려서 생긴 모양의 둘레에 먹선을 두른다
    def ride():
        q = lambda v: X - v * K; K, Y = 2.1, 97; body = ell(s, X + 4, Y - 26, 32, 14) | s.poly([(q(4), Y - 34), (q(12), Y - 56), (q(20), Y - 62), (q(27), Y - 54), (q(31), Y - 44), (q(28), Y - 38), (q(21), Y - 43), (q(17), Y - 36), (q(12), Y - 16), (q(2), Y - 14)]); s.fill(body, s.vgrad([(Y - 62, hexc('58b0c0')), (Y - 12, hexc('246c84'))])); s.fill(body & (np.sin(s.Y * .62 + np.sin(s.X * .09) * 2.4) > .62), hexc(CY), .85, lit=False)
        for P in ([(q(-10), Y - 22), (q(-17), Y - 14), (q(-24), Y - 6)], [(q(-13), Y - 24), (q(-11), Y - 12), (q(-17), Y)], [(q(10), Y - 24), (q(20), Y - 22), (q(23), Y - 8)], [(q(7), Y - 20), (q(14), Y - 10), (q(10), Y + 2)]): line_(s, P, 9, '2c7c94'); line_(s, [(x - 2, y) for x, y in P], 2, CY, .9, False); s.fill(ell(s, P[2][0], P[2][1], 7, 3.6), hexc(FO), lit=False)
        for i in range(7): x0, y0 = q(17 - i * 2.1), Y - 60 + i * 4.6; line_(s, [(x0, y0), (x0 + 13, y0 - 9 + i), (x0 + 25 + i, y0 - 3 + i * 1.6)], 4, FO if i % 2 else 'b8f0f0', .96, False)
        [line_(s, [(q(-14), Y - 32), (q(-22 - i), Y - 42 + i * 7), (q(-29 + i), Y - 30 + i * 8)], 4, FO if i % 2 else CY, .95, False) for i in range(4)]; poly_(s, [(q(17), Y - 58), (q(18), Y - 71), (q(21), Y - 60)], '58b0c0'); s.glowfill(ell(s, q(23), Y - 51, 2.8, 2.2), hexc('eaffff'), 1.0); s.fill(s.disc(q(29.4), Y - 42, 1.3), hexc('0c2830'), lit=False); line_(s, [(q(30), Y - 39), (q(25), Y - 40)], 1, '0c2830', 1, False)
        ax = X + 5; poly_(s, [(ax - 14, Y - 32), (ax - 13, Y - 60), (ax + 12, Y - 60), (ax + 15, Y - 32)], '7c8a86'); c = s.poly([(ax - 14, Y - 32), (ax - 13, Y - 60), (ax + 12, Y - 60), (ax + 15, Y - 32)]); s.fill(c & (s.noise(4, 5, 2, seed=5817) > .58), hexc('4c8874')); s.fill(c & (s.X < ax - 6), hexc('c0ccc4'), .7); [line_(s, [(ax + z, Y - 40), (ax + z + 1, Y - 26 + abs(z) % 5)], 2, CY, .9, False) for z in (-9, -2, 6)]
        for z, w in ((-13, 11), (13, 10)): m = ell(s, ax + z, Y - 58, w, 8); s.fill(m, hexc('98a49c')); s.fill(m & (s.Y < Y - 61), hexc('d0d8cc')); s.fill(m & (s.noise(3, 3, 2, seed=5830 + int(z)) > .6), hexc('4c8874')); [s.fill(s.disc(ax + z + u, Y - 60 + v, t), hexc('f4ecd8')) for u, v, t in ((-5, -2, 2), (1, 2, 1.6), (5, -3, 2.2))]
        m = ell(s, ax - 2, Y - 77, 13, 13.4); s.fill(m, hexc('98a49c')); s.fill(m & (s.X < ax - 6), hexc('d8e0d4'), .8); s.fill(m & (s.noise(3, 3, 2, seed=5818) > .62), hexc('5a947e')); bar_(s, ax - 15, Y - 81, ax + 3, Y - 75, '06141a', 1, False); [s.glowfill(s.rect(ax + z, Y - 79.6, ax + z + 5, Y - 76.8), hexc('8cffff'), 1.1) for z in (-12, -4)]; [bar_(s, ax - 11 + z * 4, Y - 73, ax - 9.6 + z * 4, Y - 66, '06141a', 1, False) for z in range(4)]; [s.fill(s.disc(ax + u, Y - v, t), hexc('f4ecd8')) for u, v, t in ((-6, 89, 2.4), (0, 90, 1.8), (7, 85, 2.6), (10, 76, 2))]; [line_(s, [(ax + 6, Y - 88), (ax + 18 + i * 3, Y - 92 + i * 5), (ax + 30 + i, Y - 84 + i * 6)], 3, FO, .95, False) for i in range(3)]
        line_(s, [(X + 46, Y - 34), (62, Y - 52)], 5, 'c8a878'); line_(s, [(X + 46, Y - 35), (62, Y - 53.4)], 1, 'f4e0b8'); poly_(s, [(66, Y - 56), (34, Y - 55), (66, Y - 47)], 'f4fafa'); s.fill(s.disc(ax - 22, Y - 44, 5.6), hexc('98a49c')); line_(s, [(ax - 13, Y - 56), (ax - 22, Y - 45)], 6, '7c8a86')
        line_(s, [(ax + 20, Y - 36), (ax + 28, -8)], 3, 'c8a878'); f = poly_(s, [(ax + 28, 0), (ax + 96, 3), (ax + 90, 22), (ax + 97, 44), (ax + 25, 41)], 'f8f0d8'); s.fill(f & (s.noise(8, 6, 2, seed=5819) > .66), hexc('d8c8a0'), .8); ktext(s, '물때표', ax + 33, 3, .82, '1c4a68'); [bar_(s, ax + 33, 20 + i * 5, ax + 33 + w, 21.4 + i * 5, '3a7894') for i, w in enumerate((46, 34, 50, 28))]; s.fill(s.disc(ax + 21, Y - 42, 5.4), hexc('98a49c'))
    pre = s.rgb.copy(); ride(); m = np.abs(s.rgb - pre).max(-1) > .002; g = m.copy()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1), (2, 0), (-2, 0), (0, 2), (0, -2)): g |= np.roll(m, (dy, dx), (0, 1))
    s.fill(g & ~m & (s.Y > 3), hexc(D), lit=False); t2 = 92 - 5 * np.abs(np.sin(s.X / 17)); w = s.Y > t2; s.fill(w, hexc('5cb8c4'), .85); s.fill(w & (np.abs(s.Y - t2) < 2.2), hexc(FO), .95, lit=False)
    q = rnd(5820); [s.fill(s.rect(x, y, x + z, y + z), hexc('ffffff'), .95, lit=False) for x, y, z in zip(q.uniform(0, W, 150), q.uniform(28, 100, 150), q.choice([1, 1, 2, 2.6], 150))]; return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); B[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
