# 본 게임 16챕터 전투 그림. 사용: python3 tools/pixel/bosses_main16.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main9 import bar_, ell
from scenes_main13 import motes
from scenes_main15 import ribbon, SHR, SHD, ONE
from scenes_main16 import cave, void, wbeast, nail, scratch, whiteroom
B = {}
def boss(f): B[f.__name__] = f; return f

def robe(s, x, w, top, base, seed=1, c=SHR):
    """구멍이 걸친 하얀 옷: 어깨와 주름, 얼굴 자리는 비어 있다"""
    n = (s.noise(30, 14, 3, seed=seed) - .5) * 14; t = np.clip((s.Y - top) / (base - top), 0, 1); hw = w * (.16 + .62 * np.sqrt(t) + .22 * t) + n * t; m = (np.abs(s.X - x) < hw) & (s.Y > top) & (s.Y < base); s.fill(m, hexc(c) * .95); s.fill(m & (s.X > x + hw * .3), hexc(SHD)); s.fill(m & (s.X > x + hw * .72), hexc(SHD) * .82); s.fill(m & (s.X < x - hw * .8), hexc('ffffff'))
    for i, a in enumerate(np.linspace(-.92, .92, 13)): s.fill(m & (np.abs(s.X - x - a * hw - np.sin(s.Y / 9 + i) * 2.4) < 1.1), hexc('8a92ac'), .85); s.fill(m & (np.abs(s.X - x - a * hw - 2 - np.sin(s.Y / 9 + i) * 2.4) < .8), hexc('ffffff'), .7)
    return m

def slit(s, x, y0, y1, w0, w1, c='20222b'):
    """앞이 벌어진 옷 안쪽: 몸이 없다"""
    t = np.clip((s.Y - y0) / (y1 - y0), 0, 1); hw = w0 + (w1 - w0) * t ** 1.4 + np.sin(s.Y / 6) * 1.2; q = (s.Y >= y0) & (s.Y < y1); s.fill(q & (np.abs(s.X - x) < hw + 2.4), hexc('f4f8ff')); s.fill(q & (np.abs(s.X - x) < hw), hexc(c), lit=False)

@boss
def zp_beast():
    """옷을 입은 구멍: 천장에 닿는 하얀 어깨, 얼굴 자리의 아무것도 없는 것, 위로 달리는 하얀 짐승들"""
    s = cave(8301, 88, '0c111c', '18223a', '2c3650'); s.fill(ONE(), hexc('dfeaff'), np.clip(1.1 - np.hypot((s.X - 205) / 220, (s.Y - 46) / 90), 0, 1) * .34, lit=False); s.lamps += [(205, 46, 280, hexc('dce8ff'), 1.0)]; r = rnd(8302)
    for a, b in ((-1, 0), (1, 0), (-1, 1), (1, 1)): x = 205 + a * 64; ribbon(s, [(x, 40 + b * 22), (x + a * 34, 30 + b * 26), (x + a * 62, 44 + b * 20), (x + a * 96, 26 + b * 28), (x + a * 124, 34 + b * 26)], 11 - b * 3, SHR, .08, .7)
    robe(s, 205, 118, 2, 104, 8303); void(s, 205, 25, 21, 18, 1.0); slit(s, 205, 46, 104, 2, 30); [s.fill(s.line([(205 + a * 22, 14), (205 + a * 40, 30), (205 + a * 58, 34)], 3), hexc('ffffff')) for a in (-1, 1)]
    for i, (a, b, q, d, l) in enumerate(((40, 52, 2.0, 1, 4), (84, 28, 1.6, 1, 2), (22, 20, 1.3, 1, 4), (330, 26, 1.7, -1, 4), (372, 50, 2.1, -1, 3), (390, 18, 1.2, -1, 2), (112, 66, 1.5, 1, 4), (302, 62, 1.5, -1, 4), (60, 90, 1.7, 1, 3), (352, 90, 1.8, -1, 4))): wbeast(s, a, b, q, d, 8310 + i, l, True)
    [s.fill(s.line([(a, b), (a, b - 13)], 1), hexc('dce8ff'), .6, lit=False) for a, b in zip(r.uniform(6, 404, 70), r.uniform(14, 100, 70))]; [s.fill(s.rect(a, 0, a + q, r.uniform(2, 9)), hexc('eef4fc'), .8, lit=False) for a, q in zip(r.uniform(0, 400, 26), r.uniform(2, 9, 26))]; return s

@boss
def zp_overload():
    """세 겹의 수의를 껴입은 구멍: 벗겨지는 겹마다 하얀 종이가 되고, 가장자리부터 지워진다"""
    s = cave(8321, 90, '090d16', '141c2e', '252e44'); s.fill(ONE(), hexc('e8f0ff'), np.clip(1.2 - np.hypot((s.X - 205) / 200, (s.Y - 50) / 80), 0, 1) * .42, lit=False); s.lamps += [(205, 50, 280, hexc('e8f0ff'), 1.0)]; r = rnd(8322)
    [s.fill((np.abs(np.hypot((s.X - 205) / q, (s.Y - 50) / (q * .46)) - 1) < .016), hexc('cfe2ff'), .7, lit=False) for q in (110, 146, 186)]; robe(s, 205, 150, 14, 104, 8323, 'b8bed4'); robe(s, 205, 112, 7, 104, 8324, 'd4d8e8'); m = robe(s, 205, 76, 1, 104, 8325)
    void(s, 205, 23, 19, 17, 1.0, '14161e'); [s.fill((np.abs(np.hypot((s.X - 205) / (19 * q), (s.Y - 23) / (17 * q)) - 1) < .05), hexc('cfe2ff'), .8 - q * .5, lit=False) for q in (.35, .62, .85)]; slit(s, 205, 42, 104, 2, 22, '14161e')
    e = (s.noise(26, 14, 4, seed=8326) > .60) & (np.abs(s.X - 205) > 74); s.fill(e & (s.Y < 90), hexc('f8fafd'), .95, lit=False); scratch(s, 90, (4, 4, 130, 96), 8327, 'eaf0fa', .9); scratch(s, 90, (270, 4, 400, 96), 8328, 'eaf0fa', .9)
    for i in range(16): a = -1.5 + i * .4; q = 70 + (i * 37) % 96; u, v = 205 + np.cos(a) * q * 1.5, 48 + np.sin(a) * q * .42; an = i * 1.3; P = [(u + np.cos(an + b) * 8, v + np.sin(an + b) * 5) for b in (.5, 2.6, 3.64, 5.8)]; w = s.poly(P); s.fill(w, hexc('fdfdff'), lit=False); s.fill(w & (s.Y.astype(int) % 2 == 0) & (s.noise(5, 1, 1, seed=8329) > .5), hexc('8a98b4'), .8, lit=False)
    [s.fill(s.poly([(a, b), (a + 5, b - 4), (a + 8, b + 2), (a + 3, b + 5)]), hexc('5a657c')) for a, b in zip(r.uniform(10, 395, 20), r.uniform(4, 90, 20))]; [s.glowfill(s.line([(205 + d * 150, 101), (205 + d * 118, 92), (205 + d * 96, 96), (205 + d * 60, 86)], 1), hexc(c), .9) for d, c in ((-1, '6cb4ff'), (1, 'e8f0ff'))]; return s

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[2:] or list(B): SWAP.clear(); B[n]().finish(os.path.join(out, n + '.png'), ncolors=200); print('ok', n)
if __name__ == '__main__': main()
