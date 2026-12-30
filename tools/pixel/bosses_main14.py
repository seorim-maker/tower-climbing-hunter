# 본 게임 14챕터 전투 그림. 사용: python3 tools/pixel/bosses_main14.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main9 import bar_, ell
from scenes_main13 import asl, motes
from scenes_main14 import city, faces, whit, crys, eze, hemp, zone, ashland, gtower, shard, stakes, RED
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def eq_fog():
    """이름을 먹는 안개: 거리를 채우고 일어선 하얀 덩어리, 겹겹의 얼굴에 입만 있다"""
    s = city(6501, 'zond', True, False); n = s.noise(34, 14, 4, seed=6502); d = np.hypot((s.X - 205) / (120 + (n - .5) * 120 + np.clip(s.Y - 50, 0, 60) * 1.1), (s.Y - 44) / 66); a = np.clip(1.6 - d * 1.5, 0, 1); s.fill(np.ones((H, W), bool), hexc('e6e5e4'), np.clip(a * 1.7, 0, .97), lit=False); s.fill(np.ones((H, W), bool), hexc('ffffff'), np.clip((s.noise(22, 9, 3, seed=6503) - .5) * 3, 0, 1) * a, lit=False); s.fill(np.ones((H, W), bool), hexc('a8a7aa'), np.clip((s.noise(26, 8, 3, seed=6504) - .56) * 3, 0, 1) * a * .8, lit=False)
    faces(s, 6505, (104, 6, 306, 84), 120, (3.4, 8), 1.0, True, .85); faces(s, 6506, (140, 10, 270, 70), 22, (8, 13), 1.0, True, .9)
    x, y = 205, 42; s.fill(ell(s, x, y, 34, 36), hexc('f8f7f6'), lit=False); s.fill(ell(s, x + 5, y + 3, 30, 32) & ~ell(s, x - 3, y - 2, 30, 32), hexc('bcbabd'), .8, lit=False); mo = ell(s, x, y + 12, 16, 19); s.fill(ell(s, x, y + 12, 19, 22), hexc('d0ced0'), lit=False); s.fill(mo, hexc('17171c'), lit=False); s.fill(ell(s, x, y + 14, 10, 13), hexc('050507'), lit=False)
    faces(s, 6507, (x - 7, y + 6, x + 7, y + 22), 5, (2.4, 3.6), .9, True, .8); [s.fill(ell(s, x + b, y - 12, 8, 3), hexc('dddcdc'), lit=False) for b in (-14, 14)]                 # 입 속의 입, 눈이 있을 자리의 자국
    r = rnd(6508); [s.fill(s.line([(u, v), (u + (x - u) * .22, v + (y + 12 - v) * .22)], 1), hexc('fffff4'), .8, lit=False) for u, v in zip(np.r_[r.uniform(30, 120, 16), r.uniform(290, 380, 16)], r.uniform(20, 92, 32))]; [s.glowfill(s.rect(u, v, u + 5, v + 1.2), hexc('fff0c0'), .5) for u, v in ((92, 58), (116, 70), (288, 62), (308, 48), (76, 74), (332, 76))]; whit(s, 92, .95, 10, 6509); return s

@boss
def eq_breath():
    """숨 쉬는 구멍: 지워진 탑의 아래로 난 문에서 쏟아지는 까만 것, 맨 앞에서 방패로 가르는 한 사람"""
    s = zone('zond', 6521, 50); ashland(s, 50, 6522); gtower(s, 205, 52, 78); n = s.noise(26, 9, 4, seed=6523); n2 = s.noise(14, 6, 3, seed=6524); s.fill(s.poly([(172, 26), (238, 26), (248, 56), (162, 56)]), hexc('34343a')); hole = s.poly([(178, 30), (232, 30), (241, 58), (169, 58)]); s.fill(hole, hexc('020203'), lit=False)
    w = 34 + np.clip(s.Y - 50, 0, 60) * 3.4 + (n - .5) * 60; bl = (np.abs(s.X - 205) < w) & (s.Y > 50 + (n2 - .5) * 6); s.fill(bl, hexc('050507'), lit=False); ed = (np.abs(np.abs(s.X - 205) - w) < 3) & (s.Y > 52); s.fill(ed, hexc('77757e'), .85, lit=False); s.fill((np.abs(np.abs(s.X - 205) - w + 9) < 1.6) & (s.Y > 54) & (n2 > .5), hexc('3c3a44'), .9, lit=False); s.fill(bl & (np.abs(np.sin(s.Y * .5 + np.abs(s.X - 205) * .06 + n * 6)) < .12), hexc('24232c'), .9, lit=False)
    v = s.poly([(178, 104), (205, 66), (232, 104)]); s.fill(v, s.C('ground')); s.fill(v & (s.noise(9, 2, 2, seed=6525) > .6), s.C('ground') * 1.16); [s.fill(s.line([(205, 66), (e, 104)], 1), hexc('dcdae0'), lit=False) for e in (178, 232)]                # 방패 뒤에만 남은 땅
    r = rnd(6526); [s.fill(s.line([(a, b), (a + (205 - a) * .16, b + (44 - b) * .16)], 1), hexc('d8d8dc'), .6, lit=False) for a, b in zip(r.uniform(6, 404, 46), r.uniform(6, 60, 46)) if abs(a - 205) > 40]
    crys(s, [(66, 102), (74, 84), (60, 68), (78, 54), (70, 42)], 6, seed=6527); crys(s, [(346, 102), (336, 86), (352, 70), (338, 56), (350, 40)], 6, seed=6528); [shard(s, a, 100, h, 6, l) for a, h, l in ((46, 18, -.2), (92, 14, .3), (322, 15, -.3), (368, 20, .2))]; hemp(s, 205, 66, 19, 20, .8); eze(s, 205, 101, 4.4, sh=False); s.fill(ell(s, 205, 65, 6, 6.6), hexc('2a2022')); [s.fill(s.line([(205 + b, 66), (205 + b * 1.1, 74)], 2), hexc('3a2c2c' if b % 2 else '2a2022')) for b in (-5, -2, 1, 4)]; s.fill(s.poly([(197, 73), (213, 73), (216, 92), (194, 92)]), hexc('8e8c8a')); s.lamps += [(205, 66, 50, hexc('ffe8c8'), .6)]; return s

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[2:] or list(B): SWAP.clear(); B[n]().finish(os.path.join(out, n + '.png'), ncolors=200); print('ok', n)
if __name__ == '__main__': main()
