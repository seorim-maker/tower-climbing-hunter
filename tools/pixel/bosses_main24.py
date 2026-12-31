# 본 게임 24챕터 전투 그림. 사용: python3 tools/pixel/bosses_main24.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main24 import *
B = {}
def boss(f): B[f.__name__] = f; return f
D = '14100f'
def outline(s, draw, c=D, top=2):
    """먼저 그리고, 생긴 모양의 둘레에 먹선을 두른다"""
    pre = s.rgb.copy(); draw(); m = np.abs(s.rgb - pre).max(-1) > .002; g = m.copy()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1), (2, 0), (-2, 0), (0, 2), (0, -2)): g |= np.roll(m, (dy, dx), (0, 1))
    s.fill(g & ~m & (s.Y > top), hexc(c), lit=False); return m

@boss
def stl_lice():
    """책벌레 떼: 낱말을 등에 진 책벌레 셋. 가운데 놈의 등에는 문장이 통째로 있다"""
    s = libroom(6101, 60, '5a6a5c', '4a3a2c', 'xw', .74); [shelf(s, x, x + 80, -6, 60, 5, 6102 + i, '6a4c34', .74, .34) for i, x in enumerate(range(2, 400, 82))]; r = rnd(6103); [s.fill(ell(s, x, y, z * 1.3, z), hexc('0e0c0b')) for x, y, z in zip(r.uniform(0, W, 34), r.uniform(4, 56, 34), r.uniform(1.4, 4.2, 34))]
    s.lamps += [(205, 6, 170, hexc('ffd890'), .9), (60, 60, 80, hexc('ffd890'), .5), (350, 60, 80, hexc('ffd890'), .5)]; m = s.Y > 74 + 6 * np.sin(s.X / 31) + 3 * np.sin(s.X / 9); s.fill(m, hexc('d8c8a0')); s.fill(m & (s.noise(4, 2, 2, seed=6104) > .55), hexc('b09a70'), .9); s.fill(m & (s.noise(3, 2, 2, seed=6105) > .66), hexc('4a3830'), .85)
    def bug(x, y, k, d, word, lines=None):
        def go():
            for a, b in ((-15, -20), (-8, -10), (0, 1), (8, 12), (15, 20)): line_(s, [(x + a * k, y - 9 * k), (x + (a + b) * .62 * k, y - 11 * k), (x + b * k, y)], 3 * k, '4a3024'); line_(s, [(x + a * k, y - 10 * k), (x + (a + b) * .62 * k, y - 12 * k)], 1, '9a7050')
            s.fill(ell(s, x, y - 14 * k, 24 * k, 13 * k), hexc('8a6c44')); s.fill(ell(s, x, y - 15.4 * k, 22.6 * k, 11.6 * k), hexc('e4d2a2')); s.fill(ell(s, x - d * 4 * k, y - 19 * k, 15 * k, 6 * k), hexc('f6eac8')); q = rnd(int(x)); body = ell(s, x, y - 15 * k, 23 * k, 12 * k)
            for u, v, t in zip(q.uniform(-21, 17, 26), q.uniform(5, 26, 26), q.uniform(-.4, .4, 26)): c = s.poly([(x + u * k, y - v * k), (x + (u + 5) * k, y - (v + 1 + t) * k), (x + (u + 5.4) * k, y - (v - 3) * k), (x + (u + .6) * k, y - (v - 3.6) * k)]); s.fill(c & body, hexc(('fbf4dc', 'd4c090', 'eee0b8')[int(q.integers(3))])); s.fill(s.rect(x + (u + 1) * k, y - (v - 1) * k, x + (u + 4) * k, y - (v - 1.9) * k) & body, hexc('9a8460'), .8)
            hx, hy = x + d * 25 * k, y - 11 * k; s.fill(ell(s, hx, hy, 8.4 * k, 8 * k), hexc('6a4432')); s.fill(ell(s, hx - d * 1.4 * k, hy - 2.6 * k, 6 * k, 4 * k), hexc('8f6248')); [line_(s, [(hx + d * 3 * k, hy - 6 * k), (hx + d * (9 + i * 7) * k, hy - (17 - i * 5) * k), (hx + d * (15 + i * 9) * k, hy - (18 - i * 7) * k)], 1.6 * k, 'a87c58') for i in range(2)]
            [poly_(s, [(hx + d * 6 * k, hy + a * k), (hx + d * 13 * k, hy + (a + 1.6) * k), (hx + d * 7 * k, hy + (a + 3) * k)], '2a1c18') for a in (1, 4)]
        outline(s, go); hx, hy = x + d * 25 * k, y - 11 * k; s.glowfill(s.disc(hx + d * 3.6 * k, hy - 1.6 * k, 2.3 * k), hexc('ffd860'), .8); s.fill(s.disc(hx + d * 4.2 * k, hy - 1.6 * k, max(1, 1.0 * k)), hexc('1a1010'), lit=False)
        for i, t in enumerate(lines or [word]): z = (.62 if lines else .5 * k); w = sum(5 if c == ' ' else 14.4 for c in t) * z; ktext(s, t, x - w / 2 - d * 2 * k, y - (24 - i * 7.4) * k if lines else y - 21 * k, z, '3a1c1c')
    bug(84, 92, 1.25, 1, '갑자기'); bug(332, 91, 1.25, -1, '화요일'); bug(205, 100, 2.5, -1, '', ['그리고 아무도', '돌아오지 않았다'])
    [poly_(s, [(x, y), (x + 5 * z, y - 1.6 * z), (x + 6 * z, y + 2.4 * z), (x + 1 * z, y + 4 * z)], 'fbf4e0', .96) for x, y, z in zip(r.uniform(0, W, 40), r.uniform(0, 96, 40), r.uniform(.4, 1.1, 40))]; return s

@boss
def stl_collect():
    """회수인: 노란 쪽지를 이어 붙인 외투, 얼굴 대신 얹힌 날짜 도장, 책을 받는 모양으로 펼친 하얀 장갑"""
    s = roundroom(6111, .60); s.fill(s.rect(0, 0, W, H), hexc('0c1414'), .3, lit=False); X = 205; r = rnd(6112); s.lamps += [(X, 26, 150, hexc('ffe4a0'), .9), (70, 40, 60, hexc('ff9a70'), .4), (340, 40, 60, hexc('ff9a70'), .4)]
    def go():
        coat = s.poly([(X - 34, 40), (X + 34, 40), (X + 62, 62), (X + 92, 104), (X - 92, 104), (X - 62, 62)]); s.fill(coat, hexc('b88a2c'))
        sl = s.poly([(X - 34, 42), (X - 62, 56), (X - 104, 58), (X - 108, 74), (X - 58, 80)]) | s.poly([(X + 34, 42), (X + 62, 56), (X + 104, 58), (X + 108, 74), (X + 58, 80)]); s.fill(sl, hexc('c8982f')); al = coat | sl
        for j in range(9):
            for i in range(34): x, y = X - 110 + i * 6.7 + (j % 2) * 3.2 + r.uniform(-1, 1), 40 + j * 7.4 + r.uniform(-1, 1); c = ('ffe27a', 'f6cc48', 'fff0a4', 'eec04a', 'ffd860')[int(r.integers(5))]; p = s.poly([(x, y), (x + 7.4, y + r.uniform(-.8, .8)), (x + 7.4 + r.uniform(-.6, .6), y + 8), (x + r.uniform(-.6, .6), y + 8)]) & al; s.fill(p, hexc(c)); s.fill(p & (s.Y > y + 7), hexc('9a7424'), .8); s.fill(s.rect(x + 1.2, y + 2, x + 6, y + 3) & p, hexc('c03a34'), .95); s.fill(s.rect(x + 1.2, y + 4.4, x + 4.4, y + 5.2) & p, hexc('8a6a3a'), .8)
        line_(s, [(X, 44), (X, 103)], 1, '7a5a1c'); [s.fill(s.disc(X + 4, 54 + i * 12, 1.8), hexc('5a3a20')) for i in range(4)]
        for d in (-1, 1):  # 장갑: 손바닥을 위로
            hx = X + d * 114; s.fill(ell(s, hx, 66, 11, 6.4), hexc('fbfbf8')); [line_(s, [(hx + d * (2 + i * .6), 62 + i * 2.6), (hx + d * (17 - abs(i - 1.4) * 2), 60 + i * 3.4)], 3.4, 'ffffff') for i in range(4)]; line_(s, [(hx - d * 2, 61), (hx + d * 5, 53)], 3.6, 'fbfbf8'); bar_(s, hx - d * 9 - 2, 58, hx - d * 9 + 2, 74, 'e0dccf'); s.fill(ell(s, hx + d * 2, 70, 8, 1.6), hexc('c8c8c4'))
        poly_(s, [(X - 30, 44), (X - 6, 38), (X, 50), (X + 6, 38), (X + 30, 44), (X + 16, 54), (X, 52), (X - 16, 54)], 'fff0a8'); bar_(s, X - 10, 32, X + 10, 42, '3a3238')
        bar_(s, X - 46, 4, X + 46, 35, '463e4c'); bar_(s, X - 46, 4, X + 46, 8, '6c6274'); bar_(s, X - 41, 10, X + 41, 31, 'fff6da'); [bar_(s, X + a - .8, 10, X + a + .8, 31, '8a7a68') for a in (-13, 13)]; [bar_(s, X + a, 28.6, X + a + 24, 31, 'e0cc9c') for a in (-40, -12, 15)]
        bar_(s, X - 12, -6, X + 12, 4, '8a3a34'); s.fill(ell(s, X, -5, 17, 7), hexc('b04a3c'))
    outline(s, go); [ktext(s, t, x, 12.4, 1.06, 'c4281f', .1) for t, x in (('27', X - 37), ('12', X - 10), ('7', X + 22))]
    [(poly_(s, [(x, y), (x + 8 * z, y - 2 * z), (x + 9 * z, y + 6 * z), (x + 1 * z, y + 8 * z)], c), line_(s, [(x + 2 * z, y + 2.4 * z), (x + 7 * z, y + 1.6 * z)], 1, 'c03a34')) for x, y, z, c in zip(np.concatenate([r.uniform(4, 82, 13), r.uniform(326, 400, 13)]), r.uniform(2, 92, 26), r.uniform(.6, 1.2, 26), ['ffe27a', 'fff0a4', 'f6cc48'] * 9)]
    ktext(s, '연체', 28, 38, .92, 'e8483c', .06); ktext(s, '연체', 344, 30, .92, 'e8483c', .06); return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); B[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
