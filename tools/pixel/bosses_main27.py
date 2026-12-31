# 본 게임 27챕터 전투 그림. 사용: python3 tools/pixel/bosses_main27.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main27 import *
from bosses_main24 import outline
B = {}
def boss(f): B[f.__name__] = f; return f
@boss
def downowl():
    """소리를 먹는 새: 4차선을 덮은 날개, 켜켜이 쌓인 솜깃, 노란 두 눈. 둘레의 전광판이 입을 다문다"""
    s = jongno('yn', 8401, 82, wins=0); s.t = dict(s.t, amb=.72); grid(s, 62, 17, .3, 'c8d0ec'); X = 205; r = rnd(8402)
    for x, y, w, h, c in ((8, 22, 30, 18, 'd83c34'), (52, 34, 26, 14, 'e8b040'), (332, 32, 28, 15, '6cb498'), (374, 18, 30, 20, '3c74d8')): bar_(s, x - 2, y - 2, x + w + 2, y + h + 2, '10141f'); s.glowfill(s.rect(x, y, x + w, y + h), hexc(c), .32); [bar_(s, x + 3, y + 4 + i * 5, x + w - 4 - i * 6, y + 5.4 + i * 5, 'ffffff', .35, False) for i in range(2)]
    def go():
        for d in (-1, 1):
            for j in range(5):
                for i in range(13):
                    a = .02 + i * .078 + j * .07; L = 178 - j * 27 - i * 5.0; xx, yy = X + d * (26 + i * 1.6), 34 + j * 4 + i * 1.2; ex, ey = xx + d * np.cos(a) * L, yy - 24 + np.sin(a) * L * .60; line_(s, [(xx, yy), ((xx + ex) / 2, (yy + ey) / 2 - 11), (ex, ey)], 8 - j * .8, ('aebcdc', 'c4d0ea', 'd6e0f4', 'e6eefa', 'f8fbff')[j])
                    s.fill(ell(s, ex, ey, 4.6 - j * .4, 3.4), hexc(('aebcdc', 'c4d0ea', 'd6e0f4', 'e6eefa', 'f8fbff')[j]))
        m = ((s.X - X) / 47) ** 2 + ((s.Y - 78) / 50) ** 2 < 1; s.fill(m, hexc('f2f6fd'))
        for j in range(8):
            for i in range(-6, 7): x, y = X + (i + (j % 2) * .5) * 8.2, 48 + j * 7.4; q = m & (((s.X - x) / 4.4) ** 2 + ((s.Y - y) / 5.6) ** 2 < 1) & (s.Y > y); s.fill(q, hexc('dbe5f6' if (i + j) % 3 else 'c6d4ec')); s.fill(q & (((s.X - x) / 3.4) ** 2 + ((s.Y - y) / 4.2) ** 2 < 1), hexc('fbfdff'))
        h = ((s.X - X) / 41) ** 2 + ((s.Y - 29) / 25) ** 2 < 1; s.fill(h, hexc('fbfdff')); [s.fill(ell(s, X + d * 19, 30, 17, 17), hexc('dfe8f7')) for d in (-1, 1)]; [line_(s, [(X + d * 19 + 9 * np.cos(a), 30 + 9 * np.sin(a)), (X + d * 19 + 17 * np.cos(a), 30 + 17 * np.sin(a))], 1, 'b8c6e2', .9) for d in (-1, 1) for a in np.linspace(0, 6.28, 20)]
        [poly_(s, [(X + d * 26, 9), (X + d * 40, -2), (X + d * 38, 16)], 'e6eefa') for d in (-1, 1)]
    outline(s, go, '2a3660'); [(s.glowfill(s.disc(X + d * 19, 30, 10.4), hexc('ffc838'), 1.0), s.fill(s.disc(X + d * 19, 30, 6.2), hexc('0a0c18'), lit=False), s.fill(s.disc(X + d * 19 - 2, 27.6, 1.8), hexc('ffffff'), lit=False), s.lamps.append((X + d * 19, 30, 56, hexc('ffd878'), .5))) for d in (-1, 1)]
    poly_(s, [(X - 5, 38), (X + 5, 38), (X + 2, 50), (X, 52), (X - 2, 50)], '4a5270'); s.fill((s.Y > 91) & (s.noise(9, 4, 2, seed=8403) > .34), hexc('eef3fc')); [feather(s, a, b, r.uniform(6, 13), r.uniform(0, 3.1)) for a, b in zip(r.uniform(0, W, 26), r.uniform(4, 98, 26)) if abs(a - X) > 60]; return s
@boss
def whitepost():
    """받는 사람 없는 우편: 철탑에 앉은 봉투 떼. 봉투마다 뚜껑이 입처럼 벌어지고 안은 비었다"""
    s = Scene('ym', 8411); s.t = dict(s.t, amb=.9, sky=[(0, 'c4d8e4'), (44, 'e4e4dc'), (72, 'f8e4c0'), (90, 'fcdcb0')]); s.sky(horizon=70, cloud_y=(8, 30)); grid(s, 70, 17, .5); s.skyline(76, 26, 8412, .6, 'b1', .03); poly_(s, [(0, 92), (205, 80), (W, 92), (W, H), (0, H)], 'e8ecf0'); X = 205; mast(s, X, 104, -10, 74, False, 8413); r = rnd(8414)
    def env(x, y, w, a=0.0, op=.0, big=False):
        h = w * .62; u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)]); P = lambda p, q: tuple(np.array([x, y]) + u * p * w + v * q * h); poly_(s, [P(-.5, -.5), P(.5, -.5), P(.5, .5), P(-.5, .5)], '8a96b0'); poly_(s, [P(-.47, -.46), P(.47, -.46), P(.47, .46), P(-.47, .46)], 'fbfaf4')
        if op: poly_(s, [P(-.47, -.46), P(0, .16), P(.47, -.46)], '2c3654'); poly_(s, [P(-.5, -.5), P(0, -.5 - op), P(.5, -.5)], '8a96b0'); poly_(s, [P(-.44, -.5), P(0, -.44 - op), P(.44, -.5)], 'e4e8f0')
        else: line_(s, [P(-.47, -.46), P(0, .1), P(.47, -.46)], 1, 'a8b2c8')
        line_(s, [P(-.47, .46), P(-.08, .04)], 1, 'c8d0de'); line_(s, [P(.47, .46), P(.08, .04)], 1, 'c8d0de')
    L = []
    for i in range(210): t = r.uniform(0, 6.28); y = r.uniform(-2, 90); R = (30 + 58 * np.exp(-((y - 34) / 26) ** 2)) * r.uniform(.45, 1.35); L.append((np.sin(t), X + np.cos(t) * R, y, r.uniform(8, 13), r.uniform(-.7, .7), r.uniform(.4, .7) if r.random() < .3 else 0))
    for z, x, y, w, a, o in sorted(L): env(x, y, w, a, o)
    for i in range(34): env(r.choice([r.uniform(4, 96), r.uniform(312, 406)]), r.uniform(4, 88), r.uniform(8, 14), r.uniform(-.9, .9), r.uniform(.4, .7) if r.random() < .4 else 0)
    [env(x, y, w, a, .6) for x, y, w, a in ((150, 26, 38, -.24), (262, 24, 36, .26), (205, 58, 66, .03))]; ktext(s, '전원', 189, 60, 1.0, '5a6480'); [s.glowfill(s.disc(x, y, 1.6), hexc('ff7a5c'), .9) for x, y in ((198, 44), (212, 44), (146, 22), (155, 20), (258, 19), (267, 21))]; return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); B[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
