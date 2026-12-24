# 본 게임 7챕터 전투 그림. 사용: python3 tools/pixel/bosses_main7.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main6 import streak, water
from scenes_main7 import vaultroom, stampm, lantern, pig, rabbit, lin, drone, pudong, city, BRZ, BRZ2, PAT, TEAL
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def sh_keeper():
    """청동 문지기: 도장 얼굴, 서랍 가슴, 어깨 위로 치켜든 커다란 도장. 바닥에 찍힐 자리가 네모난 그림자로 뜬다"""
    s = Scene('shmk', 1301); vaultroom(s, 1301, .1); r = rnd(1302); s.rgb *= .8
    s.lamps += [(205, 40, 150, hexc('ffd890'), .9), (60, 30, 80, hexc('ffb860'), .5), (350, 30, 80, hexc('ffb860'), .5)]; lantern(s, 40, 16, 3.4, 'ff9a3a', 1, 50); lantern(s, 372, 16, 3.4, 'ff9a3a', 1, 50)
    # 도장이 떨어질 자리
    for x0, x1 in ((92, 134), (286, 330)): m = s.poly([(x0, 82), (x1, 82), (x1 + (6 if x0 > 200 else -4), 97), (x0 + (4 if x0 > 200 else -6), 97)]); s.fill(m, hexc('7a1c1c'), .75); s.glowfill(m & (np.abs(((s.X + s.Y) % 6) - 3) < .6), hexc('ff5a3a'), .5)
    x, y = 206, 98; b = lambda m, k=1.0: s.fill(m, hexc(BRZ) * k)
    P = lambda pts: s.poly([(x + a, y - c) for a, c in pts])
    # 다리와 몸
    b(P([(-24, 0), (-22, 24), (-5, 24), (-5, 0)]), .86); b(P([(24, 0), (22, 24), (5, 24), (5, 0)]), .66); s.fill(P([(-27, 0), (-27, 5), (-3, 5), (-3, 0)]) | P([(27, 0), (27, 5), (3, 5), (3, 0)]), hexc(BRZ2))
    b(P([(-28, 22), (-33, 62), (33, 62), (28, 22)])); b(P([(10, 22), (13, 62), (33, 62), (28, 22)]), .74); s.fill(P([(-33, 60), (-33, 64), (33, 64), (33, 60)]), hexc('e0aa60')); s.fill(P([(-29, 20), (-29, 24), (29, 24), (29, 20)]), hexc('d8a050'))
    for i in range(4):
        for j in range(4): x0 = x - 23 + j * 12; y0 = y - 57 + i * 8.4; op = (i, j) in ((1, 2), (3, 0)); s.fill(s.rect(x0, y0, x0 + 10, y0 + 7), hexc('4a3018')); s.fill(s.rect(x0 + .8, y0 + .8 + (2 if op else 0), x0 + 9.2, y0 + 6.2 + (2 if op else 0)), hexc('8a5e30' if not op else 'c08a48')); s.fill(s.rect(x0 + 3.6, y0 + 2.6 + (2 if op else 0), x0 + 6.4, y0 + 4.2 + (2 if op else 0)), hexc('f0d890')); s.fill(s.rect(x0 + 2, y0 - .6, x0 + 8, y0 + 1.6), hexc('f8f0d8')) if op else None
    # 팔: 왼쪽은 저울, 오른쪽은 치켜든 도장
    b(P([(-33, 62), (-42, 56), (-58, 38), (-52, 32), (-38, 46), (-30, 52)]), .92); s.fill(s.disc(x - 55, y - 35, 5), hexc('c88e48')); s.fill(s.line([(x - 78, y - 33), (x - 40, y - 38)], 2), hexc('e8c070'))
    for a, c in ((-77, 33), (-41, 38)): s.fill(s.line([(x + a, y - c), (x + a - 6, y - c + 13)], 1) | s.line([(x + a, y - c), (x + a + 6, y - c + 13)], 1), hexc('e8d0a0')); s.fill((((s.X - x - a) / 8) ** 2 + ((s.Y - y + c - 13) / 3) ** 2 < 1) & (s.Y > y - c + 12.4), hexc('d8a050'))
    b(P([(33, 62), (44, 66), (62, 82), (56, 88), (40, 76), (29, 66)]), .8); s.fill(s.disc(x + 59, y - 84, 5.4), hexc('c88e48'))
    s.fill(s.rect(x + 55, y - 96, x + 63, y - 74), hexc('8a5e30')); s.fill(s.rect(x + 44, y - 76, x + 76, y - 60), hexc('c08a48')); s.fill(s.rect(x + 68, y - 76, x + 76, y - 60), hexc('8a5e30')); s.fill(s.rect(x + 42, y - 62, x + 78, y - 56), hexc('d83a2a')); s.glowfill(s.rect(x + 42, y - 57.4, x + 78, y - 56), hexc('ff6a4a'), .9); [s.fill(s.rect(a, y - 56, a + 1.6, y - 56 + h), hexc('d83a2a')) for a, h in ((x + 48, 7), (x + 60, 4), (x + 71, 9))]
    # 도장 얼굴
    b(s.rect(x - 13, y - 90, x + 13, y - 64), 1.12); b(s.rect(x + 8, y - 90, x + 13, y - 64), .8); s.fill(s.rect(x - 14, y - 92, x + 14, y - 89), hexc('e0aa60')); stampm(s, x, y - 77, 10, 'ffe08a'); s.glowfill(s.rect(x - 6, y - 80, x + 6, y - 79) | s.rect(x - 6, y - 76.6, x + 6, y - 75.6) | s.rect(x - 6, y - 73.4, x + 6, y - 72.4), hexc('ffb040'), 1.0)
    for _ in range(46): s.fill(s.disc(x + r.uniform(-32, 32), y - r.uniform(4, 88), r.uniform(.7, 2.4)) & (np.abs(s.rgb - hexc(BRZ)).sum(-1) < .7), hexc(PAT), .8)
    pig(s, 66, 99, 2.9); rabbit(s, 360, 99, 3.0); return s

@boss
def sh_net():
    """하늘의 눈: 드론 삼백 대가 그린 커다란 눈동자가 강변도로를 내려다본다. 서치라이트와 그물"""
    s = Scene('shyn', 1311); s.sky(horizon=66, cloud_y=(4, 14)); city(s, 66, 48, 1311, 160, .4); pudong(s, 26, 66, .7, .3, 1312); pudong(s, 364, 66, .55, .3, 1313); s.fill(s.rect(0, 66, W, H), hexc('3a4058')); s.fill(s.rect(0, 65, W, 67.4), hexc('6a7290')); [s.fill(s.rect(x, 88, x + 24, 89.8), hexc('e8d890')) for x in range(10, W, 48)]
    cx, cy = 206, 33; r = rnd(1314); pts = []
    for q, n in ((1.0, 108), (.93, 90)):
        for i in range(n): t = i / n * 2 * np.pi; pts.append((cx + 150 * q * np.cos(t), cy + 29 * q * np.sin(t) * (1 - .32 * np.cos(t) ** 2), 0))
    for q, n in ((25, 58), (19, 44), (13, 30)):
        for i in range(n): t = i / n * 2 * np.pi; pts.append((cx + q * np.cos(t), cy + q * .94 * np.sin(t), 0 if q > 13 else 1))
    for i in range(34): a, d = r.uniform(0, 6.28), 7.5 * r.uniform(0, 1) ** .5; pts.append((cx + d * np.cos(a), cy + d * np.sin(a), 2))
    s.rgb += (np.clip(1 - np.hypot((s.X - cx) / 160, (s.Y - cy) / 40), 0, 1) * .28)[..., None] * hexc(TEAL); s.fill(s.disc(cx, cy, 10), hexc('050a18'), .8, lit=False)
    for x, y, k in pts: s.fill(s.rect(x - 1.7, y - .9, x + 1.9, y), hexc('5a6c90'), .95, lit=False); s.glowfill(s.rect(x - .7, y, x + .8, y + 1.4), hexc([TEAL, 'a8fff4', 'ff5a4a'][k]), 1.0)
    s.glowfill(s.disc(cx - 7, cy - 8, 2.4), hexc('ffffff'), 1.0)
    for x0, xa, xb in ((190, 96, 142), (222, 268, 318)): s.rgb += (s.poly([(x0 - 2, 52), (x0 + 3, 52), (xb, H), (xa, H)]) * .24)[..., None] * hexc('e0fff8'); s.fill((((s.X - (xa + xb) / 2) / ((xb - xa) * .6)) ** 2 + ((s.Y - 95) / 5) ** 2) < 1, hexc('d8f8f4'), .4, lit=False)
    # 그물
    m = s.poly([(282, 52), (350, 48), (366, 78), (274, 82)]); s.fill(m & ((np.abs((s.X + s.Y) % 7 - 3.5) < .6) | (np.abs((s.X - s.Y) % 7 - 3.5) < .6)), hexc('c8e8f0'), .85, lit=False); s.fill(s.line([(282, 52), (350, 48), (366, 78), (274, 82), (282, 52)], 1), hexc('e8f8ff'), lit=False)
    for x, y, k, d in ((282, 48, 1.3, 1), (350, 44, 1.3, -1), (56, 40, 1.5, 1), (120, 60, 1.2, 1), (384, 66, 1.4, -1), (28, 72, 1.1, 1)): drone(s, x, y, k, d)
    for x, y, col in ((206, 98, TAE), (244, 97, HAN)): fig(s, x, y, 3.0, **col, **({'sword': True} if col is TAE else {})); s.fill(s.line([(x - 2, y - 3), (x + 7, y + 1)], 2), hexc('17181f'))
    lin(s, 168, 98, 3.0, -1.0); [s.fill(s.disc(x, y, 2), hexc('f08a3a')) for x, y in ((190, 70), (212, 62), (236, 64), (256, 74))]; s.fill(s.poly([(150, 98), (160, 90), (166, 98), (156, 104)]), hexc('8ad8e0'), .5); return s

def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: B[n]().finish(os.path.join(out, n + '.png'), ncolors=128); print('ok', n)
if __name__ == '__main__': main()
