# 본 게임 13챕터 전투 그림. 사용: python3 tools/pixel/bosses_main13.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main4 import hs
from scenes_main9 import bar_, ell
from scenes_main11 import wet
from scenes_main13 import altar_bg, stonesun, hourg, thread, motes, GO
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def hg_priest():
    """거꾸로 선 사제: 천장에 발을 붙이고 선 하얀 옷, 얼굴 자리의 모래시계, 두 손에서 갈라지는 금빛과 검붉은 모래"""
    s, L = altar_bg(5501); stonesun(s, 205, 104, 26, .6); s.fill(s.rect(128, -2, 282, 5), hexc('c89a50')); s.fill(s.rect(205, -2, 282, 5), hexc('6a3034'), .5); [s.fill(s.rect(128 + i * 11, 5, 134 + i * 11, 7), hexc('8a6430')) for i in range(14)]
    x = 205
    for d, c in ((-1, GO), (1, 'd83a46')):                                                                       # 손에서 흘러 나가는 모래
        for i in range(5): pts = [(x + d * (52 + 26 * t + i * 9 * t), 47 + (52 if d < 0 else -40) * t ** 1.5 + 5 * np.sin(t * 7 + i)) for t in np.linspace(0, 1, 14)]; s.glowfill(s.line(pts, 3 if i % 2 else 2), hexc(c), .55 - i * .06)
    rb = s.poly([(x - 9, 4), (x + 9, 4), (x + 24, 32), (x + 40, 62), (x + 24, 56), (x + 17, 68), (x + 7, 58), (x, 70), (x - 8, 58), (x - 17, 69), (x - 25, 56), (x - 41, 63), (x - 24, 32)]); s.fill(rb, hexc('f6f2e8')); s.fill(rb & (s.X > x + 5), hexc('d4ccc4')); s.fill(rb & (np.abs(np.sin((s.X - x) * .34 * (1 + (s.Y - 4) * -.004))) < .16) & (s.Y > 14), hexc('b8aea8')); s.fill(rb & (s.Y > 8) & (s.Y < 11), hexc('d8a840'))
    s.fill(s.rect(x - 9, -2, x - 3, 6) | s.rect(x + 3, -2, x + 9, 6), hexc('c8a078')); s.fill(s.poly([(x - 21, 34), (x + 21, 34), (x + 19, 41), (x - 19, 41)]), hexc('d8a840')); [s.fill(s.disc(x + a, 37.6, 1.6), hexc('2a8a88')) for a in (-14, -7, 0, 7, 14)]
    for d in (-1, 1): s.fill(s.poly([(x + d * 14, 40), (x + d * 24, 36), (x + d * 56, 44), (x + d * 58, 50), (x + d * 28, 52)]), hexc('f6f2e8' if d < 0 else 'd4ccc4')); s.fill(s.disc(x + d * 58, 47, 4), hexc('c8a078')); [s.fill(s.line([(x + d * 59, 47), (x + d * (64 + i), 42 + i * 4)], 1), hexc('c8a078')) for i in range(3)]; s.fill(s.poly([(x + d * 34, 43), (x + d * 38, 43), (x + d * 39, 51), (x + d * 35, 51)]), hexc('d8a840'))
    hourg(s, x, 95, 30, 36, 'e8485a', True, .5, frame='f0c868'); hourg(s, x - 5.6, 95, 1, 1, GO); s.lamps += [(x, 76, 90, hexc('ffd8b8'), 1.0), (x, 30, 80, hexc('fff0d8'), .5)]; [s.fill(s.line([(x + d * 3, 24), (x + d * 1, 34), (x + d * 4, 46)], 1), hexc('5a3a30'), lit=False) for d in (1,)]
    [thread(s, q, 6, 66, GO, 1.6, .7, seed=5510 + q) for q in (46, 94)]; [thread(s, q, 6, 66, 'd8404a', 1.6, .7, True, 5510 + q) for q in (316, 364)]; motes(s, 90, (0, 4, 205, 90), 'fff0c0', 5520, 1.0); motes(s, 90, (212, 4, W, 90), 'ff7a78', 5521, 1.0); return s

@boss
def hg_underpass():
    """일방통행 메기: 물이 찬 끝없는 지하차도, 등에 표지판을 진 버스만 한 메기, 노란 등불 하나"""
    s = Scene('rnn', 5531); s.t = dict(s.t, amb=.62); s.fill(np.ones((H, W), bool), hexc('1a2228')); vx, vy = 205, 34; q = np.maximum(np.abs(s.X - vx) / 205, np.abs(s.Y - vy) / 70); s.rgb = np.clip(q, .06, 1)[..., None] * hexc('6a7a80'); n = s.noise(18, 7, 3, seed=5532); s.rgb *= (.8 + .3 * n)[..., None]
    for k in (.16, .28, .44, .66, .92): s.fill(np.abs(q - k) < .012, hexc('3a464c')); [s.glowfill(s.rect(vx + d * 90 * k - 13 * k, vy - 62 * k, vx + d * 90 * k + 13 * k, vy - 58 * k), hexc('ffd890'), .9) or s.lamps.append((vx + d * 90 * k, vy - 56 * k, 60 * k + 12, hexc('ffd890'), .6)) for d in (-1, 1)]
    wy = lambda xx: 52 + np.abs(s.X - vx) * .010; m = s.Y > wy(0); s.fill(m, s.vgrad([(52, hexc('3a565c')), (H, hexc('16262c'))])); s.fill(m & (s.noise(26, 1.8, 3, seed=5533) > .58), hexc('5a7e84'), .8); s.fill(m & (s.noise(20, 1.6, 3, seed=5534) > .68), hexc('a8c8c4'), .5)
    for i in range(5): y = 58 + i * 9; w = 3 + i * 3; [s.fill(s.poly([(vx + d * (26 + i * 26), y), (vx + d * (26 + i * 26) + w * 2, y), (vx + d * (26 + i * 26) + w, y + w * .7)]), hexc('e8c040'), .35, lit=False) for d in (-1, 1)]
    x, y = 214, 56; body = ell(s, x + 10, y + 6, 104, 31) & (s.Y < y + 28 + 2 * np.sin(s.X / 7)); s.fill(body, hexc('4a5a58')); s.fill(body & (s.Y < y - 9), hexc('6e827c')); s.fill(body & (s.Y > y + 14), hexc('324040')); s.fill(body & (s.noise(9, 6, 3, seed=5535) > .60), hexc('3a4a4a'), .8); s.fill(ell(s, x + 6, y - 15, 60, 5), hexc('9ab4ac'), .45)
    s.fill(s.poly([(x + 104, y), (x + 150, y - 24), (x + 142, y + 2), (x + 156, y + 24), (x + 106, y + 16)]), hexc('3e4c4c')); hd = ell(s, x - 84, y + 10, 40, 25) & (s.Y < y + 29 + 2 * np.sin(s.X / 7)); s.fill(hd, hexc('4e605c')); s.fill(hd & (s.Y < y - 3), hexc('728a82')); mo = ell(s, x - 100, y + 19, 27, 8.6) & (s.Y < y + 28); s.fill(mo, hexc('c0ccb8')); s.fill(ell(s, x - 100, y + 19, 23, 5), hexc('1a1418'), lit=False); [s.fill(s.rect(x - 118 + i * 5, y + 15.6, x - 116.6 + i * 5, y + 18), hexc('e8ecd8')) for i in range(8)]
    [s.fill(s.disc(a, b, 4.6), hexc('e8c040'), lit=False) or s.fill(s.disc(a - .8, b, 2.4), hexc('14100c'), lit=False) or s.fill(s.rect(a - 2, b - 2.4, a - .6, b - 1), hexc('ffffff'), lit=False) for a, b in ((x - 104, y - 1), (x - 76, y - 6))]
    for pts in ([(x - 118, y + 12), (x - 146, y - 4), (x - 178, y - 8), (x - 196, y + 8)], [(x - 116, y + 18), (x - 144, y + 14), (x - 168, y + 28), (x - 190, y + 26)], [(x - 66, y + 10), (x - 40, y - 22), (x - 34, y - 42)]): s.fill(s.line(pts, 2), hexc('8aa098'))
    px = x + 22; bar_(s, px - 1.6, y - 44, px + 1.6, y - 16, 'a8b0b4'); s.fill(s.poly([(px - 34, y - 53), (px + 32, y - 58), (px + 34, y - 34), (px - 32, y - 29)]), hexc('f0f4f8'), lit=False); s.fill(s.poly([(px - 32, y - 51), (px + 30, y - 56), (px + 32, y - 35.6), (px - 30, y - 30.6)]), hexc('2a62b8'), lit=False); s.fill(s.poly([(px - 24, y - 41), (px - 10, y - 50), (px - 10, y - 45), (px + 24, y - 47.6), (px + 24, y - 41), (px - 10, y - 38), (px - 10, y - 33)]), hexc('ffffff'), lit=False); s.fill(s.poly([(px + 18, y - 56), (px + 26, y - 57), (px + 21, y - 50)]), hexc('8a5a3c')); s.glowfill(ell(s, px, y - 13, 11, 3), hexc('5ac8ff'), .9); s.lamps.append((px, y - 14, 50, hexc('6ad0ff'), .7))
    for a, b, w in ((x - 90, y + 30, 56), (x + 40, y + 32, 90)): [s.fill(np.abs(np.hypot((s.X - a) / (w * k), (s.Y - b) / (6 * k)) - 1) < .05, hexc('c8e4e0'), .55) for k in (.7, 1.0)]
    hs(s, 366, 104, 5.2); s.fill(s.rect(354, 86, 380, 104), hexc('2a4248')); s.fill(s.rect(352, 85, 382, 86.4), hexc('a8c8c4')); s.fill(s.line([(357, 78), (350, 70)], 3), hexc('34466c')); bar_(s, 346, 63, 353, 72, '8a6a3c'); s.glowfill(s.rect(347, 64.6, 352, 71), hexc('ffe080'), 1.2); s.lamps.append((350, 68, 120, hexc('ffd470'), 1.1)); return s

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[2:] or list(B): SWAP.clear(); B[n]().finish(os.path.join(out, n + '.png'), ncolors=200); print('ok', n)
if __name__ == '__main__': main()
