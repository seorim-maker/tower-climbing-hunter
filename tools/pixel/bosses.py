import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Scene, W, H, VX, VY
from pxlib import hexc
import scenes as SC   # reuse helpers (carriage, moon, curtain, chandelier)
OUT = sys.argv[1]

def frost():
    """77층 화물칸의 서리 먹는 것: 다리가 많은 얼음 짐승"""
    s = Scene('snow77', 201); SC.carriage(s, 201, wall='2a2c3a', windows=2, lamps=False); s.t = dict(s.t, floor='2a2a36', amb=.7)
    for i, x in enumerate([60, 90, 330, 360]):
        b = s.poly([(x - 5, 92), (x - 4, 74), (x, 68), (x + 4, 74), (x + 5, 92)]) | s.disc(x, 66, 3.4)
        s.fill(b, hexc('9ab8e0')); s.fill(b & (s.X > x), hexc('7a98c8'))
    cx, cy = 205, 66
    for k in range(8):  # legs
        a = np.pi * (k / 7) ; sx = cx + np.cos(a) * 26; sy = cy - np.sin(a) * 8
        knee = (cx + np.cos(a) * 52, cy - 20 - np.sin(a) * 6); foot = (cx + np.cos(a) * 64, 94)
        s.fill(s.line([(sx, sy), knee, foot], 2), hexc('c8dcf4')); s.fill(s.line([(sx, sy), knee], 1), hexc('ffffff'), .6, lit=False)
    body = s.disc(cx, cy, 24) | s.disc(cx, cy + 8, 20)
    s.fill(body, hexc('b8d0f0')); s.fill(body & (s.noise(3, 3, 2, seed=3) > .55), hexc('e8f4ff')); s.fill(body & (s.X > cx + 8), hexc('8aa8d8'))
    mouth = s.poly([(cx - 14, cy + 4), (cx + 14, cy + 4), (cx + 8, cy + 14), (cx - 8, cy + 14)]); s.fill(mouth, hexc('1a2440'))
    for x in range(cx - 12, cx + 13, 4): s.fill(s.poly([(x, cy + 4), (x + 2, cy + 4), (x + 1, cy + 9)]), hexc('ffffff'))
    s.lamps.append((cx, cy, 120, hexc('a8c8ff'), 1.0))
    s.fill((s.noise(10, 3, 3, seed=5) > .6) & (s.Y > 80), hexc('e8f0ff'), .3, lit=False)
    return s

def white():
    """77층 열세 번째 표지의 흰 것: 얼굴 없는 눈보라 거인, 숨은 눈 셋"""
    s = Scene('snow77', 203); s.t = dict(s.t, sky=[(0, '4a5a80'), (40, '7a8ab0'), (80, 'b8c4e0'), (90, 'd8e0f4')], haze='c8d4ec')
    s.sky(clouds=False); s.ground(80, 'ground')
    s.fill(s.rect(0, 86, W, 88) | s.rect(0, 94, W, 96), hexc('6a7088'))
    n = s.noise(18, 10, 4, seed=7)
    giant = (((s.X - 205) / 70) ** 2 + ((s.Y - 60) / 58) ** 2 < 1) | (((np.abs(s.X - 205) - 62) / 40) ** 2 + ((s.Y - 82) / 30) ** 2 < 1) | (((s.X - 205) / 140) ** 2 + ((s.Y - 96) / 14) ** 2 < 1)
    giant &= (n + (s.Y < 20) * -.2 > .25)
    s.fill(giant & (n > .35), hexc('f4f8ff'), .85, lit=False); s.fill(giant & (n > .55), hexc('ffffff'), .95, lit=False)
    s.fill(giant & (n < .4), hexc('c8d4ec'), .6, lit=False)
    for x, y in [(150, 52), (260, 52), (205, 78)]:
        s.glowfill(s.disc(x, y, 4), hexc('6a8aff'), .9); s.fill(s.disc(x, y, 1.6), hexc('101830'), lit=False); s.lamps.append((x, y, 30, hexc('7a9aff'), .8))
    lev = s.line([(320, 90), (334, 60)], 2); s.fill(lev, hexc('3a3a48'))
    s.snow(n=1100, k=.95); s.nosnow = True
    return s

def firedog():
    """78층 불개: 검은 불꽃의 거대한 개, 기우는 달"""
    s = Scene('dusk78', 205); s.sky(cloud_y=(18, 34))
    SC.moon(s, 320, 26, 22)
    water = s.rect(0, 76, W, 88); s.fill(water, s.vgrad([(76, hexc('c4513f')), (88, hexc('3a2350'))]), lit=False)
    s.fill(s.rect(0, 88, W, H), hexc('2a1c24'))
    cx = 170
    body = s.ell(cx, 62, 54, 16) if hasattr(s, 'ell') else (((s.X - cx) / 54) ** 2 + ((s.Y - 62) / 16) ** 2 < 1)
    head = (((s.X - (cx - 54)) / 16) ** 2 + ((s.Y - 46) / 13) ** 2 < 1) | s.poly([(cx - 82, 50), (cx - 60, 42), (cx - 58, 56), (cx - 80, 56)])
    ears = s.poly([(cx - 62, 36), (cx - 58, 22), (cx - 52, 36)]) | s.poly([(cx - 52, 36), (cx - 44, 24), (cx - 42, 38)])
    legs = s.poly([(cx - 40, 66), (cx - 32, 66), (cx - 36, 92), (cx - 46, 92)]) | s.poly([(cx - 20, 70), (cx - 10, 70), (cx - 8, 92), (cx - 18, 92)]) | s.poly([(cx + 24, 70), (cx + 34, 70), (cx + 36, 92), (cx + 26, 92)]) | s.poly([(cx + 40, 66), (cx + 48, 66), (cx + 56, 92), (cx + 46, 92)])
    tail = s.line([(cx + 52, 58), (cx + 70, 44), (cx + 84, 30)], 4)
    dog = body | head | ears | legs | tail
    s.fill(dog, hexc('140a10'))
    n = s.noise(6, 4, 3, seed=11)
    flame = dog & ~np.roll(np.roll(dog, 2, 0), 0, 1) | (np.roll(dog, 3, 0) & ~dog & (n > .45))
    s.glowfill(flame, hexc('ff6a2a'), 1.0); s.glowfill(flame & (n > .6), hexc('ffd070'), 1.0)
    s.glowfill(s.disc(cx - 62, 44, 2.2), hexc('fff0a0'), 1.6)
    s.glowfill(s.poly([(cx - 82, 52), (cx - 120, 46), (cx - 126, 60), (cx - 84, 56)]) & (n > .4), hexc('ff8a3a'), .8)  # breath
    s.lamps.append((cx, 60, 160, hexc('ff6a30'), 1.3))
    return s

def blackknight():
    """79층 2막: 흑기사 기태윤 (손목에 실)"""
    s = Scene('theatre', 207); SC.s79_stage.__wrapped__ if False else None
    s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('12060a')), (H, hexc('1e0a10'))]), lit=False); s.indoor = True
    stage = s.rect(40, 18, 370, 80); s.fill(stage, hexc('2a3a2a'))
    s.fill(stage & (s.Y > 60) & (s.noise(3, 1, 2, seed=2) > .45), hexc('4a6a3a'))  # paper grass
    s.fill(stage & (s.Y < 56), s.vgrad([(18, hexc('2a3a6a')), (56, hexc('8a6a8a'))]), lit=False)
    s.fill(s.poly([(60, 56), (90, 30), (120, 56)]) | s.poly([(290, 56), (320, 34), (350, 56)]), hexc('3a2a3a'))
    SC.curtain(s, 40, 370, 18, 32, drape=8); SC.curtain(s, 20, 60, 10, 84); SC.curtain(s, 350, 390, 10, 84)
    s.fill(s.rect(0, 0, W, 12), hexc('6a1a26')); s.fill(s.rect(0, 10, W, 13), hexc('d8a848'))
    K = 205
    knight = s.poly([(K - 14, 80), (K - 12, 50), (K - 8, 40), (K + 8, 40), (K + 12, 50), (K + 14, 80)]) | s.disc(K, 34, 7)
    s.fill(knight, hexc('16141c')); s.fill(knight & (s.X < K - 6), hexc('3a3848'))
    s.fill(s.rect(K - 5, 32, K + 5, 34), hexc('c8c8d8'), lit=False)  # visor slit
    s.fill(s.line([(K - 12, 52), (K - 36, 30)], 2) | s.line([(K + 12, 52), (K + 38, 34)], 2), hexc('d8dce8'))
    s.fill(s.line([(K - 13, 56), (K - 20, 0)]) | s.line([(K + 13, 56), (K + 22, 0)]), hexc('f0e8d0'), .7, lit=False)  # strings
    s.fill(s.rect(30, 80, 380, 84), hexc('3a2010')); s.fill(s.rect(30, 80, 380, 81), hexc('d8a848'))
    for x in range(60, 360, 24): s.glowfill(s.rect(x, 78, x + 4, 80), hexc('fff0c0'), 1.0); s.lamps.append((x + 2, 78, 26, hexc('ffe0a0'), .5))
    for k in range(3):
        for x in range(0, W, 12): s.fill(s.disc(x + (k % 2) * 6, 90 + k * 5, 4), hexc('0a0406'))
    s.lamps.append((K, 40, 90, hexc('fff4d8'), 1.2))
    return s

def curtain():
    """79층 막: 객석의 눈이 뜬 살아 있는 진홍 막"""
    s = Scene('theatre', 209)
    s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('0e0408')), (H, hexc('1a080c'))]), lit=False); s.indoor = True
    m = SC.curtain(s, 20, 390, 0, 84, col='a81a2a', drape=60)
    r = np.random.default_rng(3)
    for _ in range(46):
        x, y = r.integers(30, 380), r.integers(8, 64)
        if not m[y, x]: continue
        e = (((s.X - x) / 3.2) ** 2 + ((s.Y - y) / 1.6) ** 2 < 1)
        s.fill(e, hexc('f4ecdc'), lit=False); s.fill(s.disc(x, y, 1), hexc('1a0a0a'), lit=False)
    for x in range(30, 390, 18): s.glowfill(s.line([(x, 60), (x + 2, 74)]), hexc('e8b848'), .8)  # tassels
    s.fill(s.rect(0, 0, W, 6), hexc('d8a848'))
    for x in (30, 380):
        s.fill(s.rect(x - 4, 60, x + 4, 76), hexc('3a3a44')); s.fill(s.line([(x, 0), (x, 60)]), hexc('8a7a5a'))  # counterweights
    s.fill(s.rect(0, 84, W, 88), hexc('3a2010')); s.fill(s.rect(0, 84, W, 85), hexc('d8a848'))
    for k in range(3):
        for x in range(0, W, 12): s.fill(s.disc(x + (k % 2) * 6, 92 + k * 5, 4), hexc('0a0406'))
    s.lamps.append((205, 30, 160, hexc('ffd8a0'), 1.0))
    return s

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for f in (frost, white, firedog, blackknight, curtain):
        f().finish(f'{OUT}/{f.__name__}.png')
    print('ok')
