# 본 게임 29챕터 전투 그림. 사용: python3 tools/pixel/bosses_main29.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main29 import *
from bosses_main24 import outline
B = {}
def boss(f): B[f.__name__] = f; return f
def curl(s, x, y, l, d, c, w=2): s.fill(s.line([(x, y), (x + l * .3, y + d * 2), (x + l * .7, y - d), (x + l, y + d)], w), hexc(c), 1)
@boss
def crumbs():
    """지우개 가루 덩어리: 손가락 없는 커다란 손, 속에 말려 있는 글씨, 하얗게 지워지는 골목"""
    s = alley29('va', 9801, held=False); r = rnd(9802); X = 214; s.fill((s.X > 268) & (s.noise(34, 20, 3, seed=9803) + (s.X - 268) / 300 > .72) & (s.Y > 30), hexc('fffdf8'), .96, lit=False)
    def go():
        for x, y, a, b in ((X, 62, 60, 40), (X - 30, 86, 74, 18), (X + 34, 88, 66, 16), (X + 10, 24, 34, 20), (X - 42, 44, 28, 22)): s.fill(ell(s, x, y, a, b), hexc('6c6058'))
        s.fill(s.line([(X + 40, 48), (X + 84, 34), (X + 118, 40)], 22), hexc('6c6058')); s.fill(ell(s, X + 132, 44, 24, 20), hexc('6c6058')); s.fill(ell(s, X + 146, 60, 10, 9), hexc('6c6058')); s.fill(s.line([(X - 52, 46), (X - 92, 62), (X - 112, 82)], 18), hexc('6c6058')); s.fill(ell(s, X - 116, 88, 20, 13), hexc('6c6058'))
    a0 = s.rgb.copy(); outline(s, go, '3a302c'); m = np.abs(s.rgb - a0).sum(-1) > .02
    s.fill(m & (s.noise(16, 12, 2, seed=9804) > .5), hexc('7c7068')); s.fill(m & (s.Y < 40 + 14 * s.noise(20, 12, 2, seed=9805)), hexc('8c8076'))
    ys, xs = np.nonzero(m); pick = r.choice(len(ys), 230, replace=False)
    for i in pick: curl(s, xs[i] - 4, ys[i], r.uniform(6, 13), r.choice([-1.4, 1.4]), str(r.choice(['4a403a', 'c8bcac', '968a7e', 'f0e8dc', '5c5048'])), int(r.choice([1, 2])))
    for x, y, a, b in ((X + 8, 24, 17, 12), (X + 4, 66, 13, 10)): s.fill(ell(s, x, y, a + 2.4, b + 2), hexc('2c2422')); h = ell(s, x, y, a, b); s.fill(h, hexc('fff4dc'), lit=False); s.fill(h & ((s.X.astype(int) % 7 == 0) | (s.Y.astype(int) % 7 == 0)), hexc(RL), .9, lit=False)
    for t, x, y, k in (('ㅎ', X - 30, 50, 1.3), ('ㄹ', X + 26, 46, 1.4), ('ㅁ', X + 34, 70, 1.2), ('ㅣ', X - 8, 78, 1.2), ('ㅇ', X - 56, 76, 1.0), ('ㅈ', X + 124, 34, 1.3)): ktext(s, t, x + 1, y + 1, k, '2c2422', a=.8); ktext(s, t, x, y, k, 'fff8e8')
    [curl(s, x, y, r.uniform(5, 10), r.choice([-1.2, 1.2]), str(c), 1) for x, y, c in zip(r.uniform(0, W, 120), r.uniform(0, 100, 120), r.choice(['8c8074', 'fffdf8', '5c5048'], 120))]; s.fill((s.Y > 92) & (s.noise(12, 4, 2, seed=9807) > .5), hexc('f8f2e8'), .95, lit=False); return s
@boss
def bagman():
    """망태기를 멘 사람: 얼굴 자리에 하얀 이름표, 집게 끝에 매달린 이름, 벌어진 망태기에서 쏟아지는 이름표"""
    s = Scene('vd', 9811); sky29(s, 70, 9811, .5); s.fill(s.rect(0, 0, 120, 96), hexc('a05048')); brick29(s, 0, 22, 84, 96, 'a04c40', 9812); bar_(s, 0, 18, 87, 23, 'd8b498'); [win29(s, x, 36, 22, 20, False) for x in (10, 48)]; cottage(s, 366, 84, .9, False); swall(s, 270, W, 90, 14, 9813, 'a89098'); poly_(s, [(0, 90), (W, 88), (W, H), (0, H)], 'b08478'); X = 214
    s.fill(s.disc(334, 58, 24), hexc('ffb84c'), lit=False); s.fill(s.disc(334, 58, 30), hexc('ffd890'), .35, lit=False); s.lamps.append((334, 58, 200, hexc('ffc878'), .4)); r = rnd(9814)
    def basket():
        m = ell(s, 146, 60, 52, 44); s.fill(m, hexc('b88840')); s.fill(m & (((s.X + s.Y * 1.2) % 12) < 3), hexc('7c5424')); s.fill(m & (((s.X - s.Y * 1.2) % 12) < 3), hexc('e4b868')); s.fill(m & (s.noise(9, 7, 2, seed=9815) > .66), hexc('8c6428'), .6)
    outline(s, basket, '3c2820'); outline(s, lambda: s.fill(ell(s, 146, 22, 46, 12), hexc('e4b868')), '3c2820'); s.fill(ell(s, 146, 22, 41, 9), hexc('fffef8'), lit=False); s.lamps.append((146, 14, 90, hexc('ffffff'), .5)); s.shaft([(112, 22), (180, 22), (220, -4), (72, -4)], hexc('ffffff'), .4) if hasattr(s, 'shaft') else s.fill(s.poly([(112, 22), (180, 22), (214, -4), (78, -4)]), hexc('ffffff'), .35, lit=False)
    for x, y, w, a, d in zip(np.r_[r.uniform(70, 226, 22), r.uniform(4, 100, 12)], np.r_[r.uniform(0, 26, 22), r.uniform(26, 90, 12)], r.uniform(10, 17, 34), r.uniform(-3, 3, 34), r.random(34) < .3): tag29(s, x, y, w, w * .58, a, d)
    def body():
        poly_(s, [(X - 50, H), (X - 40, 62), (X - 22, 50), (X + 22, 50), (X + 42, 64), (X + 54, H)], '64544a'); poly_(s, [(X + 34, 58), (X + 78, 76), (X + 108, 66), (X + 112, 76), (X + 78, 92), (X + 30, 82)], '64544a'); poly_(s, [(X + 104, 64), (X + 118, 62), (X + 120, 74), (X + 108, 78)], 'e0b898')
        s.fill(s.disc(X, 28, 19), hexc('4a3c34')); poly_(s, [(X - 20, 30), (X - 22, 14), (X - 8, 4), (X + 12, 5), (X + 22, 16), (X + 20, 32)], '4a3c34'); bar_(s, X - 7, 42, X + 7, 54, 'd8b094')
    outline(s, body, '2c201c'); s.fill(s.poly([(X + 4, 52), (X + 22, 50), (X + 42, 64), (X + 54, H), (X + 8, H)]), hexc('4c3e38'), .8); poly_(s, [(X - 24, 52), (X - 6, 50), (X, 64), (X - 14, 70)], '7c6a5c'); poly_(s, [(X + 24, 52), (X + 6, 50), (X, 64), (X + 14, 70)], '6c5a4e'); [s.fill(s.disc(X + 2, y, 1.8), hexc('b8a088')) for y in (76, 88, 99)]
    line_(s, [(X - 32, 54), (X + 34, 100)], 6, 'd8a850'); line_(s, [(X - 32, 54), (X + 34, 100)], 1, '8c6428'); [line_(s, [(X - 20 + i * 9, 62 + i * 6.3), (X - 16 + i * 9, 58 + i * 6.3)], 1, '8c6428') for i in range(6)]
    poly_(s, [(X - 16, 18), (X + 15, 16), (X + 17, 38), (X - 14, 41)], 'fffef8', 1, False); poly_(s, [(X - 14, 41), (X + 17, 38), (X + 17, 40), (X - 14, 43)], 'c8bcb4', 1, False); s.fill(s.disc(X, 19.6, 1.8), hexc('c8504c'), lit=False); [line_(s, [(X + d * 14, 18), (X + d * 20, 14)], 1, '2c201c') for d in (-1, 1)]; [line_(s, [(X - 9, 27 + i * 5), (X + 11, 26 + i * 5)], 1, 'ece4dc', 1, False) for i in range(2)]; s.lamps.append((X, 28, 60, hexc('ffffff'), .35))
    line_(s, [(X + 112, 70), (X + 150, 40)], 3, '9ca4ac'); line_(s, [(X + 114, 74), (X + 154, 46)], 3, '7c848c'); line_(s, [(X + 150, 40), (X + 162, 34)], 2, 'c8d0d8'); line_(s, [(X + 154, 46), (X + 163, 37)], 2, 'a8b0b8'); s.fill(s.disc(X + 132, 57, 2.4), hexc('4c5058')); poly_(s, [(X + 154, 32), (X + 184, 30), (X + 186, 48), (X + 156, 50)], 'fffef8', 1, False); [line_(s, [(X + 160 + i * 8, 36), (X + 165 + i * 8, 36), (X + 165 + i * 8, 43), (X + 160 + i * 8, 43), (X + 160 + i * 8, 36)], 1, '3a3034', 1, False) for i in range(3)]; s.lamps.append((X + 170, 40, 44, hexc('ffffff'), .5))
    dust29(s, 50, 9816); return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); finish28(B[n](), os.path.join(out, n + ".png")); print("ok", n)
