# 본 게임 25챕터 전투 그림. 사용: python3 tools/pixel/bosses_main25.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main25 import *
from bosses_main24 import outline
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def vow_lock():
    """두 손 자물쇠: 얼굴이 자물쇠인 얼음 문지기. 벌린 두 팔이 양쪽 끝의 열쇠 구멍을 가린다"""
    s = iceroom(6401, 74, .62, 12); bar_(s, 24, -2, 386, 84, '2c5474'); bar_(s, 30, 3, 380, 84, '4a7c9c'); s.fill(s.rect(30, 3, 380, 84) & (s.noise(18, 26, 2, seed=6402) > .56), hexc('5c94b4'), .8); line_(s, [(205, 3), (205, 84)], 2, '24486a'); [bar_(s, x, y, x + 5, y + 4, 'd0b070') for x in (33, 372) for y in (8, 40, 72)]
    for x in (52, 358): s.fill(ell(s, x, 40, 15, 19), hexc('c89a48')); s.fill(ell(s, x, 40, 12, 16), hexc('8a6430')); s.fill(s.disc(x, 35, 5.4), hexc('10202c')); poly_(s, [(x - 3, 37), (x + 3, 37), (x + 5, 51), (x - 5, 51)], '10202c'); s.lamps.append((x, 40, 46, hexc('ffd890'), .8))
    X = 205; r = rnd(6403); IC = ('7cb8d4', 'a4d8ea', 'd8f4fa', '4c88ac')
    def go():
        poly_(s, [(X - 56, 104), (X - 62, 74), (X - 46, 50), (X - 20, 40), (X + 20, 40), (X + 46, 50), (X + 62, 74), (X + 56, 104)], IC[0])
        for d in (-1, 1):
            poly_(s, [(X + d * 34, 44), (X + d * 78, 26), (X + d * 122, 38), (X + d * 126, 56), (X + d * 82, 50), (X + d * 46, 74)], IC[0]); poly_(s, [(X + d * 34, 44), (X + d * 78, 26), (X + d * 122, 38), (X + d * 80, 36)], IC[2]); poly_(s, [(X + d * 82, 50), (X + d * 46, 74), (X + d * 48, 62), (X + d * 80, 42)], IC[3])
            bar_(s, X + d * 100 - 5, 32, X + d * 100 + 5, 55, '6a5a48'); bar_(s, X + d * 100 - 5, 32, X + d * 100 + 5, 35, 'c89a48')
            hx = X + d * 134; s.fill(ell(s, hx, 47, 12, 13), hexc(IC[1])); [line_(s, [(hx + d * 4, 38 + i * 6), (hx + d * 20, 36 + i * 7)], 5, IC[1] if i % 2 else IC[2]) for i in range(4)]
            [poly_(s, [(X + d * (52 + i * 12), 34 - i * 2.4), (X + d * (57 + i * 12), 20 - (i * 5) % 9), (X + d * (62 + i * 12), 32 - i * 1.6)], IC[2]) for i in range(4)]
        poly_(s, [(X - 46, 50), (X - 20, 40), (X - 6, 58), (X - 30, 84), (X - 62, 74)], IC[1]); poly_(s, [(X + 46, 50), (X + 20, 40), (X + 6, 58), (X + 30, 84), (X + 62, 74)], IC[3]); poly_(s, [(X - 30, 84), (X - 6, 58), (X + 6, 58), (X + 30, 84), (X, 104)], IC[2])
        for y in (64, 92): bar_(s, X - 58, y, X + 58, y + 5, '6a5a48'); bar_(s, X - 58, y, X + 58, y + 1.4, 'c89a48'); [s.fill(s.disc(X + a, y + 2.6, 1.6), hexc('ffe0a0')) for a in range(-50, 56, 20)]
        s.fill((np.abs(np.hypot((s.X - X) / 18, (s.Y - 18) / 19) - 1) < .17) & (s.Y < 22), hexc('b8c4cc')); bar_(s, X - 32, 16, X + 32, 56, 'a87a30'); bar_(s, X - 29, 18.6, X + 29, 53, 'e0b050'); bar_(s, X - 29, 18.6, X + 29, 22, 'ffe09a'); bar_(s, X - 32, 52, X + 32, 56, '7a5420')
        [s.fill(s.disc(X + a, b, 2), hexc('7a5420')) for a in (-26, 26) for b in (25, 48)]; s.fill(s.disc(X, 41, 5), hexc('1c1410')); poly_(s, [(X - 2.6, 43), (X + 2.6, 43), (X + 4.4, 52), (X - 4.4, 52)], '1c1410')
    outline(s, go, '122838'); ktext(s, '노크는', X - 21, 22, .66, '4a2c10') if False else None; ktext(s, '노크는 둘이서', X - 41, 65.5, .001, '4a2c10') if False else None
    ktext(s, '노크는', X - 24, 24, .74, '3a2008'); s.glowfill(s.disc(X, 41, 1.8), hexc('ffd070'), .8); bar_(s, X - 47, 76, X + 47, 91, 'e0b050', 1); bar_(s, X - 47, 76, X + 47, 78, 'ffe09a'); ktext(s, '둘이서', X - 23, 78, .78, '3a2008')
    s.lamps += [(X, 30, 130, hexc('e8f8ff'), .55), (X, 41, 26, hexc('ffd070'), .6)]; [poly_(s, [(x, y), (x + 3 * z, y - 2 * z), (x + 4 * z, y + 2 * z), (x + z, y + 3 * z)], 'f4ffff', .9) for x, y, z in zip(r.uniform(4, 406, 44), r.uniform(2, 98, 44), r.uniform(.4, 1.2, 44))]; return s

@boss
def vow_uniform():
    """빈 제복: 하얀 낱장으로 접힌 거대한 제복 한 벌. 목 위가 비었고 소매 끝이 비었다. 단추 스물네 개"""
    s = Scene('xl', 6411); s.t = dict(s.t, amb=.70, ambc=(1.0, .98, .94)); s.fill(ONE(), hexc('a88c68')); [poly_(s, [(205 + a * 70, -2), (205 + (a + .5) * 70, -2), (205 + (a + .5) * 190, 44), (205 + a * 190, 44)], '6a948c' if i % 2 else '88b4aa') for i, a in enumerate(np.arange(-1.5, 1.5, .5))]
    [shelf(s, 2 + i * 34, 34 + i * 34, 42, 78, 3, 6412 + i, '8a5e3c', .82) for i in range(12)]; bar_(s, 0, 39, W, 43, 'd0b080'); s.fill(s.Y > 78, s.vgrad([(78, hexc('6a4a32')), (H, hexc('94683f'))])); X = 205; r = rnd(6413); s.fill(s.poly([(X - 40, 0), (X + 40, 0), (X + 150, H), (X - 150, H)]), hexc('fff8dc'), .22, lit=False)
    A, C2, D2, E = 'fdfefe', 'e2ecf0', 'bccdd6', '8ea4b2'
    def go():
        poly_(s, [(X - 58, 24), (X - 22, 14), (X + 22, 14), (X + 58, 24), (X + 50, 64), (X + 66, 106), (X - 66, 106), (X - 50, 64)], C2); poly_(s, [(X + 8, 16), (X + 22, 14), (X + 58, 24), (X + 50, 64), (X + 66, 106), (X + 20, 106), (X + 26, 60)], D2); poly_(s, [(X - 58, 24), (X - 24, 15), (X - 10, 40), (X - 30, 72), (X - 52, 64)], A)
        for d in (-1, 1):
            poly_(s, [(X + d * 50, 20), (X + d * 66, 25), (X + d * 100, 46), (X + d * 128, 40), (X + d * 140, 58), (X + d * 104, 74), (X + d * 54, 52)], A if d < 0 else C2); poly_(s, [(X + d * 54, 52), (X + d * 104, 74), (X + d * 140, 58), (X + d * 136, 52), (X + d * 102, 64), (X + d * 56, 42)], D2)
            hx, hy = X + d * 134, 48; s.fill(ell(s, hx, hy, 7, 11.4), hexc('d0b060')); s.fill(ell(s, hx + d * 1.6, hy, 5, 9), hexc('16202a')); [line_(s, [(X + d * 126 + a * d, 40 - a * .1), (X + d * 131 + a * d, 60 - a * .5)], 2, 'd0b060') for a in (-9,)]
            poly_(s, [(X + d * 28, 14), (X + d * 64, 22), (X + d * 68, 28), (X + d * 30, 21)], 'd0b060'); [line_(s, [(X + d * (34 + i * 5), 22 + i * 1), (X + d * (35 + i * 5), 28 + i * 1.1)], 1, 'f4dc90') for i in range(7)]
        poly_(s, [(X - 22, 15), (X - 17, 1), (X + 17, 1), (X + 22, 15), (X, 26)], A); s.fill(ell(s, X, 5, 14.6, 4.6), hexc('16202a')); s.fill(ell(s, X, 5, 14.6, 4.6) & (s.Y > 7), hexc('3a4a58')); line_(s, [(X - 17, 2), (X - 20, 15), (X, 25), (X + 20, 15), (X + 17, 2)], 1, 'd0b060')
        line_(s, [(X, 25), (X, 105)], 1, E); poly_(s, [(X - 48, 62), (X + 48, 62), (X + 50, 68), (X - 50, 68)], 'd0b060'); bar_(s, X - 6, 60, X + 6, 70, 'f4dc90')
        [poly_(s, [(X + d * 18, 78), (X + d * 46, 77), (X + d * 48, 83), (X + d * 18, 84)], D2 if d < 0 else E) for d in (-1, 1)]; [line_(s, p, 1, E) for p in ([(X - 40, 28), (X - 32, 58)], [(X + 40, 30), (X + 34, 58)], [(X - 46, 74), (X - 56, 104)], [(X + 46, 74), (X + 56, 104)], [(X - 14, 72), (X - 18, 104)], [(X + 14, 72), (X + 18, 104)])]
    m = outline(s, go, '1a2630'); [(s.fill(s.disc(X + d * 10, 29 + i * 6.4, 1.9), hexc('b8903c')), s.fill(s.disc(X + d * 10 - .5, 28.5 + i * 6.4, .9), hexc('fff0b0'))) for i in range(12) for d in (-1, 1)]
    for i in range(46):  # 제복을 이룬 낱장: 글씨가 희미하게 비친다
        x, y = X + r.uniform(-120, 120), r.uniform(20, 100); [bar_(s, x, y + j * 2.6, x + r.uniform(5, 10), y + j * 2.6 + 1, '9ab0be', .0) for j in range(2)]; p = s.poly([(x, y), (x + 13, y - 2), (x + 14, y + 13), (x + 1, y + 15)]) & m; e = p & ~np.roll(p, (1, 1), (0, 1)); s.fill(e, hexc('a4b8c4'), .55)
    for x, y, z, a in zip(np.concatenate([r.uniform(2, 66, 12), r.uniform(344, 400, 12)]), r.uniform(4, 88, 24), r.uniform(.7, 1.4, 24), r.uniform(-.6, .6, 24)): q = lambda u, v: (x + (u * np.cos(a) - v * np.sin(a)) * z, y + (u * np.sin(a) + v * np.cos(a)) * z); poly_(s, [q(0, 0), q(7, 0), q(7, 9), q(0, 9)], 'ffffff'); [line_(s, [q(1.4, 2.4 + i * 2.2), q(5.4, 2.4 + i * 2.2)], 1, '9ab0be') for i in range(3)]
    s.lamps += [(X, 30, 150, hexc('f4fbff'), .35)]; [wuni(s, x, 104, 3.6, WH[i % 8], 1, False, coat='e8eef0') for i, x in enumerate((30, 50, 356, 376))]; ember(s, 40, 101, 1.0, 30, .6); ember(s, 366, 101, 1.0, 30, .6); return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); B[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
