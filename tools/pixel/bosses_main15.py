# 본 게임 15챕터 전투 그림. 사용: python3 tools/pixel/bosses_main15.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main9 import bar_, ell
from scenes_main12 import mesha
from scenes_main13 import eri, para, motes
from scenes_main15 import field15, shoe, ribbon, shroud, bloat, wtank, SHR, SHD, VIO, ONE
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def snk_guard():
    """때릴수록 낫는 부대: 한 점으로 모인 창 열둘, 감긴 눈 대신 뜬 채 멎은 눈, 뒤의 양산과 까만 장부"""
    s = field15('snv', 7301, 9, True, False, 50); s.lamps += [(205, 34, 190, hexc('c090ff'), 1.0), (205, 96, 150, hexc('ffb878'), .7)]; para(s, 205, 26, 34); s.fill(s.rect(204, 26, 206, 60), hexc('2a2630')); eri(s, 205, 66, 4.6, p=None); s.fill(s.rect(195, 46, 215, 52), hexc('08060a')); s.fill(s.rect(196, 45, 214, 47), hexc('fbf6ff')); [s.glowfill(s.rect(188 + i * 9, 40 - (i % 2) * 4, 194 + i * 9, 43 - (i % 2) * 4), hexc('d0a0ff'), .9) for i in range(5)]
    P = [(28 + i * 32.2, 84 + 12 * np.sin((i + .5) / 12 * 3.14), 5.4 + 1.5 * np.sin((i + .5) / 12 * 3.14)) for i in range(12)]
    for x, y, k in P:
        shoe(s, x, y, k, 1, False); [s.glowfill(s.rect(x + a * k - .5, y - 8.3 * k, x + a * k + .9, y - 7.9 * k), hexc('f4f0ff'), .8) for a in (-.6, .6)]; ribbon(s, [(x - 2 * k, y - 2.6 * k), (x, y - 2.2 * k), (x + 2 * k, y - 3.0 * k)], max(2, .7 * k), SHR, .1, .1); ribbon(s, [(x - 1.6 * k, y - 4.8 * k), (x, y - 4.4 * k), (x + 1.6 * k, y - 5.1 * k)], max(1, .5 * k), SHR, .1, .1)
        t = (205, 101); u = (x + (t[0] - x) * .74, y - 3.6 * k + (t[1] - y + 3.6 * k) * .74); s.fill(s.line([(x, y - 3.8 * k), u], 1), hexc('d8d4e4')); s.glowfill(s.disc(u[0], u[1], 1.7), hexc('ffffff'), .8)
    r = rnd(7302); [ribbon(s, [(a, 104), (a + r.uniform(-8, 8), 96), (a + r.uniform(-16, 16), 90), (a + r.uniform(-14, 14), 84)], 4) for a in (44, 108, 302, 366)]; return s

@boss
def snk_bloat():
    """과잉 회복: 살아 본 적 없는 천이 살아나 부푼다. 솔기마다 새살과 빛, 안쪽에서 헤엄치는 까만 밤"""
    s = field15('snn', 7311, 0, False, False, 60); s.fill(ONE(), hexc('efe8ff'), np.clip(1.15 - np.hypot((s.X - 205) / 210, (s.Y - 44) / 84), 0, 1) * .5, lit=False); s.lamps += [(205, 44, 260, hexc('fff4fa'), 1.0)]; r = rnd(7312)
    for a, b in ((-1, 0), (1, 0), (-1, 1), (1, 1), (-1, 2), (1, 2)): x = 205 + a * (74 - b * 8); ribbon(s, [(x, 60 + b * 12), (x + a * 30, 66 + b * 10 - 14 * (b == 0)), (x + a * 54, 58 + b * 14 - 20 * (b == 0)), (x + a * 82, 70 + b * 10 - 34 * (b == 0)), (x + a * 108, 62 + b * 14 - 24 * (b == 0))], 10 - b * 2, taper=.7)
    m = bloat(s, 205, 52, 92, 54, 7313); dk = np.hypot((s.X - 205) / 50, (s.Y - 48) / 26) < 1 + (s.noise(20, 8, 3, seed=7314) - .5) * .6; s.fill(m & dk, hexc('1c1028'), .92, lit=False); s.fill(m & dk & (s.noise(14, 5, 3, seed=7315) > .58), hexc('4a2a70'), .8, lit=False)
    for i in range(7): x = 165 + i * 13; s.fill(s.line([(x, 14 + abs(i - 3) * 5), (x + 2, 32), (x - 2, 52), (x + 3, 70), (x, 86 - abs(i - 3) * 3)], 3), hexc(SHR)); s.fill(s.line([(x + 2, 14 + abs(i - 3) * 5), (x + 4, 32), (x, 52), (x + 5, 70), (x + 2, 86 - abs(i - 3) * 3)], 1), hexc(SHD) * .8)     # 안쪽을 가둔 솔기
    [s.glowfill(s.disc(x, y, q), hexc('fff0c0'), 1.0) or s.lamps.append((x, y, 34, hexc('ffe8c0'), .7)) for x, y, q in ((182, 40, 2.6), (228, 36, 3.0), (206, 62, 3.4), (170, 64, 2.2), (244, 60, 2.4))]; [s.fill(ell(s, a, b, 5, 3.4), hexc('f490a8'), .9, lit=False) for a, b in ((140, 34), (268, 30), (134, 64), (276, 66), (252, 88), (156, 88))]
    motes(s, 70, (60, 0, 350, 96), 'ffffff', 7316, .9); [s.fill(s.line([(a, b), (a + 4, b - 3), (a + 7, b + 1)], 1), hexc('ffffff'), .9, lit=False) for a, b in zip(r.uniform(20, 390, 26), r.uniform(4, 60, 26))]; mesha(s, 205, 102, 3.8); s.glowfill(s.disc(205, 78, 2.4), hexc('ffffff'), 1.0); return s

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[2:] or list(B): SWAP.clear(); B[n]().finish(os.path.join(out, n + '.png'), ncolors=200); print('ok', n)
if __name__ == '__main__': main()
