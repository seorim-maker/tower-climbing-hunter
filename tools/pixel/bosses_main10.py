# 본 게임 10챕터 전투 그림. 사용: python3 tools/pixel/bosses_main10.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main6 import water
from scenes_main9 import bar_, ell, fchair
from scenes_main10 import beach, redwater, ohall, ashroom, dots3, wclock
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def la_redtide():
    """붉은 밀물: 모래와 조개껍데기를 뒤집어쓰고 일어선 붉은 물, 속에 비치는 달리는 사람들"""
    s = beach('lad', 3601, 40, 54); ohall(s, 330, W, 22, 58, 3602); redwater(s, 76, H, 3603); n = s.noise(9, 8, 3, seed=3604); g = s.noise(5, 3, 2, seed=3605); cx = 205; y = s.Y
    w = np.interp(y, [2, 12, 26, 44, 66, 84, 102], [10, 30, 44, 62, 56, 74, 128]) + (n - .5) * 26; b = (np.abs(s.X - cx - 4 * np.sin(y / 9)) < w) & (y > 3 + (n - .5) * 8)
    for d in (-1, 1):
        L = [(cx + d * 48, 38), (cx + d * 96, 22 + (d > 0) * 8), (cx + d * 124, 44), (cx + d * 118, 78)]
        for (a, c), (e, f), q in zip(L, L[1:], (13, 11, 9)): b |= (np.hypot(s.X - a - np.clip(((s.X - a) * (e - a) + (y - c) * (f - c)) / ((e - a) ** 2 + (f - c) ** 2), 0, 1) * (e - a), y - c - np.clip(((s.X - a) * (e - a) + (y - c) * (f - c)) / ((e - a) ** 2 + (f - c) ** 2), 0, 1) * (f - c)) < q + (n - .5) * 9)
    s.fill(b, hexc('a82a26')); s.fill(b & (n > .56), hexc('d8463a')); s.fill(b & (n > .68), hexc('ff7a5c')); s.fill(b & (n < .38), hexc('6a161e')); e = b & ~np.roll(b, 2, 1); s.fill(e, hexc('ffa080')); e = b & ~np.roll(b, 2, 0); s.fill(e, hexc('ffb898')); e = b & ~np.roll(b, -3, 1); s.fill(e, hexc('4a0e18')); s.fill(b & (g > .74) & (y > 30), hexc('e8c890')); s.fill(b & (g > .8) & (y > 60), hexc('fff0cc'))
    for x, yy, k in ((166, 74, 1.7), (238, 70, 1.6), (186, 92, 2.0), (228, 93, 2.0), (262, 90, 1.7), (142, 92, 1.7)):   # 속에 비치는 달리는 사람들
        m = s.disc(x, yy - 8 * k, 1.4 * k) | s.poly([(x - 1.6 * k, yy - 6.6 * k), (x + 1.6 * k, yy - 6.6 * k), (x + 1 * k, yy - 3 * k), (x - 1 * k, yy - 3 * k)]) | s.line([(x, yy - 3 * k), (x - 2.6 * k, yy)], 2) | s.line([(x, yy - 3 * k), (x + 2.4 * k, yy - .6 * k)], 2) | s.line([(x - 3 * k, yy - 4 * k), (x + 3 * k, yy - 6 * k)], 1); s.fill(m & b, hexc('3a0a14'), .62)
    for d in (-1, 1): s.fill(ell(s, cx + d * 17, 27, 10, 6), hexc('2a060e')); s.glowfill(ell(s, cx + d * 16, 27.6, 5, 2.8), hexc('fff0a8'), 1.0); s.fill(s.rect(cx + d * 16 - 1, 25, cx + d * 16 + 1, 30), hexc('6a1a10'), lit=False)
    mo = s.poly([(178, 40), (190, 37), (205, 40), (220, 37), (232, 40), (226, 54), (205, 59), (184, 54)]); s.fill(mo, hexc('22040c')); [s.fill(s.poly([(x, 39), (x + 6, 39), (x + 3, 46 + (i % 2) * 2)]), hexc('fff0d8')) for i, x in enumerate(range(182, 228, 8))]; [s.fill(s.poly([(x, 56), (x + 5, 56), (x + 2.5, 50)]), hexc('f0d8b8')) for x in range(188, 220, 9)]
    for d in (-1, 1): X = cx + d * 118; [s.fill(s.poly([(X + a - 3, 82), (X + a + 3, 82), (X + a * 1.7, 95)]), hexc('fff0d8')) for a in (-8, 0, 8)]
    [fchair(s, x, yy, .9, c, d) for x, yy, c, d in ((34, 92, '4a7ab0', -1), (376, 94, 'e0a040', -1), (64, 74, 'f4ecd8', 1))]; r = rnd(3606); [s.fill(s.rect(x, yy, x + 2, yy + 2), hexc('ff9070'), .9) for x, yy in zip(r.uniform(60, 350, 30), r.uniform(4, 70, 30))]; s.lamps += [(205, 30, 90, hexc('ffb898'), .3)]; return s

@boss
def la_ten():
    """되감는 파수꾼: 열 겹으로 번진 늙은 개, 가슴에 박힌 시계, 검은 점 셋으로 빨려 드는 재"""
    s = ashroom(3611); wclock(s, 344, 18, '16:50'); dots3(s, 91, 1.7, (96, 205, 330)); [s.fill(np.abs(np.hypot((s.X - x) / 1.0, (s.Y - 91) * 2.7) - q) < .8, hexc('d8ccc4'), .4) for x in (96, 205, 330) for q in (18, 25)]
    for i in range(9, -1, -1):
        o = i * 9; f = 1 - i / 10; c = hexc('ecdccc') * (.46 + .42 * f) if i else hexc('332a2e'); t = .16 + .42 * f if i else 1.0; x = 196 + o; y = 88 - i * .7
        m = ell(s, x + 14, y - 38, 46, 17) | ell(s, x - 14, y - 40, 24, 20)
        for a, w in ((-26, 5), (-13, 5), (18, 5), (36, 5), (48, 5)): m |= s.poly([(x + a - w, y), (x + a - w - 5, y + 2), (x + a + w - 1, y + 2), (x + a + w, y - 16), (x + a + w + 4, y - 32), (x + a - w - 1, y - 32)])
        m |= s.poly([(x - 34, y - 46), (x - 12, y - 58), (x - 30, y - 74), (x - 50, y - 70), (x - 52, y - 56)]) | ell(s, x - 46, y - 66, 15, 11) | s.poly([(x - 48, y - 74), (x - 82, y - 66), (x - 84, y - 58), (x - 50, y - 56)]) | s.poly([(x - 44, y - 74), (x - 38, y - 94), (x - 30, y - 70)]) | s.poly([(x - 54, y - 74), (x - 52, y - 92), (x - 43, y - 74)]) | s.line([(x + 56, y - 44), (x + 76, y - 56), (x + 84, y - 72)], 5); s.fill(m, c, t)
        if i == 0:
            n = s.noise(5, 4, 2, seed=3612); s.fill(m & (n > .6), hexc('4a3e42')); s.fill(m & ~np.roll(m, 2, 0), hexc('8a7470')); s.fill(m & (n > .7) & (s.Y > 40), hexc('b4a49c')); s.fill(s.poly([(x - 82, y - 60), (x - 54, y - 59), (x - 58, y - 51), (x - 78, y - 53)]), hexc('140a0e')); [s.fill(s.poly([(x - 80 + j * 4, y - 60), (x - 77 + j * 4, y - 60), (x - 78.6 + j * 4, y - 55)]), hexc('fff0dc')) for j in range(7)]; [s.fill(s.poly([(x - 76 + j * 5, y - 51.4), (x - 73 + j * 5, y - 51.4), (x - 74.6 + j * 5, y - 55)]), hexc('e0ccb8')) for j in range(4)]; s.fill(s.rect(x - 85, y - 66, x - 81, y - 62), hexc('140a0e')); s.glowfill(ell(s, x - 53, y - 67, 3.4, 2.4), hexc('ffd070'), 1.2)
    cx, cy = 178, 50; s.fill(s.disc(cx, cy, 17), hexc('8a5a28')); s.fill(s.disc(cx, cy, 15.6), hexc('e0a848')); s.fill(s.disc(cx, cy, 13), hexc('fff4dc'), lit=False); [s.fill(s.disc(cx + np.cos(a) * 10.6, cy + np.sin(a) * 10.6, .9), hexc('5a3a28'), lit=False) for a in np.arange(0, 6.28, np.pi / 6)]; s.fill(s.line([(cx, cy), (cx - 8.6, cy - 5)], 2), hexc('d83c2c'), lit=False); s.fill(s.line([(cx, cy), (cx + 3, cy - 7)], 2), hexc('2a1a1c'), lit=False); s.fill(s.disc(cx, cy, 1.6), hexc('2a1a1c'), lit=False); s.fill(s.line([(cx + 5, cy - 12), (cx + 1, cy - 4), (cx + 7, cy + 3)], 1), hexc('b0a08c'), lit=False)
    s.lamps += [(cx, cy, 80, hexc('ffe0a8'), .7), (143, 22, 40, hexc('ffd890'), .5)]; r = rnd(3613); [s.fill(s.poly([(x, y), (x + w, y - 2), (x + w + 2, y + 4), (x + 1, y + 6)]), hexc('f8f0e0')) for x, y, w in zip(r.uniform(6, 400, 24), r.uniform(60, 98, 24), r.uniform(4, 10, 24)) if not 130 < x < 270]; return s

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[2:] or list(B): SWAP.clear(); B[n]().finish(os.path.join(out, n + '.png'), ncolors=128); print('ok', n)
if __name__ == '__main__': main()
