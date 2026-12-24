# 본 게임 11챕터 전투 그림. 사용: python3 tools/pixel/bosses_main11.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main9 import bar_, ell
from scenes_main11 import gallery, frame_
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def tea_unknown():
    """작자 미상의 기사: 끌로 지워진 명패를 단 대리석, 뒤에서 눈을 부릅뜬 초상화들"""
    s = gallery(3701, .66, 9); [frame_(s, x, 44, 34, 24, i + 2, ear=i % 2 == 0) for i, x in enumerate((8, 52, 318, 364))]; c, dk, l, vd = hexc('dcdce2'), hexc('9ca2b2'), hexc('ffffff'), hexc('6a7084'); x = 205
    fl = s.rect(0, 84, W, H) & (s.noise(26, 5, 2, seed=3702) > .56); s.fill(fl, hexc('f8f8f8'), .9, lit=False)      # 지워지는 바닥
    n = s.noise(9, 9, 3, seed=3703)
    def st(m, base=c): s.fill(m, base); s.fill(m & (n > .62), base * .93); s.fill(m & ~np.roll(m, 2, 0), l); s.fill(m & ~np.roll(m, -3, 1), dk)
    for d in (-1, 1): st(s.poly([(x + d * 8, 101), (x + d * 34, 101), (x + d * 30, 78), (x + d * 6, 78)])); st(s.poly([(x + d * 6, 80), (x + d * 31, 80), (x + d * 26, 60), (x + d * 3, 60)]))
    t = s.poly([(x - 30, 64), (x + 30, 64), (x + 38, 30), (x - 38, 30)]); st(t); s.fill(t & (s.X > x + 12), dk, .7); [s.fill(s.line([(x - 26 + a, 62), (x - 30 + a, 50)], 1), dk) for a in (8, 20, 34, 48)]
    s.fill(s.line([(x + 18, 30), (x + 10, 42), (x + 17, 50), (x + 9, 62)], 1), vd); s.fill(s.line([(x + 10, 42), (x + 2, 46)], 1), vd)
    for d in (-1, 1): st(ell(s, x + d * 41, 33, 15, 12)); s.fill(np.abs(np.hypot((s.X - x - d * 41) / 15, (s.Y - 33) / 12) - .66) < .06, dk)
    st(s.poly([(x - 50, 38), (x - 38, 42), (x - 60, 66), (x - 72, 58)])); st(s.poly([(x - 72, 56), (x - 60, 66), (x - 74, 74), (x - 84, 64)])); st(s.poly([(x + 40, 42), (x + 52, 38), (x + 62, 62), (x + 50, 68)])); st(s.poly([(x + 50, 64), (x + 63, 60), (x + 44, 74), (x + 30, 70)]))
    st(ell(s, x, 17, 16, 17)); st(s.poly([(x - 16, 18), (x + 16, 18), (x + 12, 32), (x - 12, 32)])); s.fill(s.rect(x - 13, 13, x + 13, 18.4), hexc('0c0e16'), lit=False); [s.glowfill(s.rect(x + d * 6 - 1.6, 14.6, x + d * 6 + 1.6, 17), hexc('ffd890'), .8) for d in (-1, 1)]; [s.fill(s.rect(x + a, 21, x + a + 1.4, 28), hexc('3a3e4c')) for a in (-7, -2.4, 2, 6.6)]
    st(s.poly([(x - 2, 1), (x + 5, 0), (x + 30, 4), (x + 38, 14), (x + 24, 10), (x + 6, 8)]), hexc('e8e8f0'))
    sw = s.poly([(x - 82, 62), (x - 74, 66), (x - 118, 2), (x - 128, -4), (x - 126, 6)]); st(sw); s.fill(s.line([(x - 78, 62), (x - 122, 2)], 1), dk); s.fill(s.line([(x - 90, 70), (x - 66, 54)], 4), vd); s.fill(s.line([(x - 77, 64), (x - 70, 76)], 4), hexc('8a6a4c'))
    bar_(s, x - 20, 40, x + 20, 55, '7a5a24'); bar_(s, x - 18.6, 41.4, x + 18.6, 53.6, 'd8a848'); s.fill(s.rect(x - 18.6, 41.4, x + 18.6, 43), hexc('ffe090')); r = rnd(3704); [s.fill(s.line([(a, b), (a + 7, b + r.uniform(-4, 4))], 1), hexc('8a6428')) for a, b in zip(r.uniform(x - 17, x + 10, 14), r.uniform(44, 52, 14))]; [s.fill(s.disc(x + a, b, 1), hexc('6a4a1c')) for a in (-17, 17) for b in (43, 52)]
    [s.fill(s.poly([(a, b), (a + w, b - w * .5), (a + w * 1.3, b + 3)]), hexc('e4e4ea')) for a, b, w in zip(r.uniform(110, 310, 22), r.uniform(86, 100, 22), r.uniform(3, 9, 22))]; s.lamps += [(205, 6, 150, hexc('ffe0b0'), .55), (100, 30, 60, hexc('d8e4ff'), .3)]; return s

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[2:] or list(B): SWAP.clear(); B[n]().finish(os.path.join(out, n + '.png'), ncolors=128); print('ok', n)
if __name__ == '__main__': main()
