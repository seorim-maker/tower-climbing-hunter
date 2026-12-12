import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Scene, W, H, VX, VY
from pxlib import hexc
import scenes as SC   # reuse helpers (smiley)
OUT = sys.argv[1]

def thirteenth():
    s = Scene('school', 101); s.t = dict(s.t, amb=.6)
    s.room(bx0=100, by0=10, bx1=310, by1=60, windows=4, win_kind='arch', win_y=(14, 42), floor_kind='planks')
    s.fill(s.rect(140, 40, 270, 60), hexc('4a3a30')); s.fill(s.rect(140, 38, 270, 41), hexc('7a5a40'))
    s.fill(s.poly([(140, 10), (152, 10), (152, 38), (140, 40)]) | s.poly([(258, 10), (270, 10), (270, 40), (258, 38)]), hexc('5a2020'))
    s.fill(s.poly([(200, 30), (210, 26), (210, 36), (200, 33)]), hexc('c8c8c0')); s.fill(s.rect(204, 33, 206, 40), hexc('3a3a3a'))  # megaphone
    s.lamps.append((205, 20, 60, hexc('e8e8c0'), .7))
    rows = [(66, .95, 15), (80, 1.25, 12), (98, 1.6, 9)]
    for r_i, (y, sc, n) in enumerate(rows):
        for i in range(n):
            x = VX + (i - (n - 1) / 2) * (26 if r_i == 2 else 22 if r_i == 1 else 18) + (r_i % 2) * 4
            if x < 8 or x > W - 8: continue
            body = s.poly([(x - 5 * sc, y), (x - 4.5 * sc, y - 10 * sc), (x - 3 * sc, y - 12 * sc), (x + 3 * sc, y - 12 * sc), (x + 4.5 * sc, y - 10 * sc), (x + 5 * sc, y)])
            s.fill(body, hexc('1e2430')); s.fill(s.poly([(x - 1.5 * sc, y - 12 * sc), (x + 1.5 * sc, y - 12 * sc), (x, y - 8 * sc)]), hexc('d8dcd8'))
            s.fill(s.rect(x - .5 * sc, y - 11 * sc, x + .5 * sc + 1, y - 7 * sc), hexc('6a2a2a'))
            head = s.disc(x, y - 15.5 * sc, 3.4 * sc); s.fill(head, hexc('9aa4a0'))
            s.fill(head & (s.Y < y - 16.5 * sc) , hexc('1a1e24'))   # hair
            special = (r_i == 1 and i == n // 2 + 1)
            if special:
                s.fill(s.line([(x - 1.5 * sc, y - 14.5 * sc), (x, y - 13.8 * sc), (x + 1.5 * sc, y - 14.5 * sc)]), hexc('2a1a1a'))
                s.glowfill(head & (s.X > x + 1.4 * sc), hexc('d8ecf0'), .5)
    s.rim(np.zeros((H, W), bool), 0, 1, hexc('000000'))
    return s

def doyun():
    s = Scene('haran', 103); s.sky(clouds=False)
    for k, (y0, col) in enumerate([(24, 'b2'), (36, 'b1'), (48, 'b2')]):
        m = (s.Y > y0 + ((s.X - VX) / 205) ** 2 * 24) & (s.Y < y0 + 12 + ((s.X - VX) / 205) ** 2 * 24)
        s.fill(m, s.C(col)); s.fill(m & (s.noise(2, 2, 1, seed=k) > .66), hexc('5a5a80'))
    F = s.Y > 60 + ((s.X - VX) / 205) ** 2 * 24; s.fill(F, hexc('5a4a40')); s.fill(F & (s.noise(4, 2, 2, seed=3) > .6), hexc('6a5a4a'))
    dome = ((((s.X - VX) / 190) ** 2 + ((s.Y - 98) / 96) ** 2) <= 1); edge = dome & ~((((s.X - VX) / 187) ** 2 + ((s.Y - 98) / 93) ** 2) <= 1)
    s.rgb += (dome * .07)[..., None] * hexc('7a9aff'); s.glowfill(edge, hexc('9ab0ff'), .5)
    s.fill(dome & (np.abs(((s.X - VX) * .2 + (s.Y) * .3) % 14 - 7) < .5), hexc('9ab0ff'), .25, lit=False)
    K = 205
    body = s.poly([(K - 30, H), (K - 28, 62), (K - 22, 44), (K - 12, 38), (K + 12, 38), (K + 22, 44), (K + 28, 62), (K + 30, H)])
    s.fill(body, hexc('161a22'))
    sc = body & (np.abs(((s.X - K) % 6) - 3) + np.abs(((s.Y + (np.floor((s.X - K) / 6) % 2) * 2) % 4) - 2) < 1.2)
    s.fill(sc, hexc('2a3a3a'))
    s.fill(s.poly([(K - 8, 38), (K, 46), (K + 8, 38)]), hexc('0c0e12'))
    for sx in (-1, 1):
        arm = s.poly([(K + sx * 22, 46), (K + sx * 30, 64), (K + sx * 24, 80), (K + sx * 18, 78), (K + sx * 22, 64), (K + sx * 16, 52)])
        s.fill(arm, hexc('1c2028'))
        s.fill(s.disc(K + sx * 21, 80, 5), hexc('c89a7a')); s.fill(s.disc(K + sx * 21, 80, 5) & (s.Y > 81), hexc('9a6a5a'))
        s.glowfill(s.disc(K + sx * 21, 80, 7) & ~s.disc(K + sx * 21, 80, 5.5), hexc('ff9a5a'), .5)
    s.fill(s.rect(K - 5, 30, K + 5, 39), hexc('b88a6a'))
    head = s.disc(K, 24, 9) | s.poly([(K - 9, 24), (K + 9, 24), (K + 7, 32), (K, 35), (K - 7, 32)])
    s.fill(head, hexc('d0a080')); s.fill(head & (s.X > K + 3), hexc('a87a60'))
    s.fill(s.disc(K, 20, 9.5) & (s.Y < 19 + np.abs(s.X - K) * .2), hexc('121418'))
    s.fill(s.line([(K - 6, 22), (K - 2, 24)]) | s.line([(K + 6, 22), (K + 2, 24)]), hexc('121418'))
    s.px = None
    s.fill(s.rect(K - 5, 25, K - 3, 26) | s.rect(K + 3, 25, K + 5, 26), hexc('fff0d0'), lit=False)
    s.fill(s.line([(K - 3, 31), (K + 3, 31)]), hexc('6a3a30'))
    s.fill(s.line([(K + 4, 28), (K + 7, 30)]), hexc('e8c0a0'))  # scar
    s.rim(body | head, -1, 0, hexc('ffb870'), .6); s.rim(body | head, 1, 0, hexc('8aa0ff'), .5)
    for x in (30, 120, 290, 380): s.lamp(x, 22, 60, 1.0, post=False, scale=1.4)
    return s

def smile():
    s = Scene('raon', 105); s.t = dict(s.t, amb=.85)
    s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('fff0f4')), (60, hexc('f4d0dc')), (H, hexc('c8a0b0'))]), lit=False)
    cx, cy = VX, 18
    face = (((s.X - cx) / 190) ** 2 + ((s.Y - cy) / 70) ** 2) <= 1
    s.fill(face, hexc('ffe8a0')); s.fill(face & (s.Y > 50), hexc('f0c880'))
    for ex in (-70, 70):
        e = (((s.X - cx - ex) / 26) ** 2 + ((s.Y - 24) / 10) ** 2 <= 1) & ~((((s.X - cx - ex) / 26) ** 2 + ((s.Y - 30) / 10) ** 2) <= 1)
        s.fill(e, hexc('3a2030'))
        s.fill((((s.X - cx - ex) / 20) ** 2 + ((s.Y - 40) / 4) ** 2) <= 1, hexc('ff9ab0'), .6)
    mouth = (((s.X - cx) / 110) ** 2 + ((s.Y - 44) / 34) ** 2 <= 1) & (s.Y > 50)
    s.fill(mouth, hexc('3a1020'))
    teeth = mouth & (s.Y < 58) & (np.abs((s.X - cx) % 14 - 7) < 6)
    s.fill(teeth, hexc('fff8f0'))
    s.fill(mouth & (s.Y > 70), hexc('c04060'))
    for i, x in enumerate((60, 140, 270, 350)):
        t = s.rect(x - 10, 50, x + 10, 98); s.fill(t, hexc('d8f0f8'), .5, lit=False)
        liq = s.rect(x - 9, 62 - i * 2, x + 9, 97); s.fill(liq, hexc('3a6ab0'), .85, lit=False)
        s.fill(liq & (np.sin(s.X * .8 + s.Y * .4) > .6), hexc('8ab8f0'), .8, lit=False)
        s.emis = np.where(liq[..., None], hexc('4a8ae0') * .35, s.emis)
        s.fill(s.rect(x - 12, 46, x + 12, 50) | s.rect(x - 12, 97, x + 12, 101), hexc('8a8a9a'))
        s.fill(s.rect(x - 8, 52, x - 6, 94), hexc('ffffff'), .6, lit=False)
    return s

def beast():
    s = Scene('steppe', 107); s.sky(cloud_y=(14, 30))
    s.fill(s.poly([(0, 66), (100, 56), (200, 62), (300, 52), (W, 60), (W, H), (0, H)]), s.haze(.6)('b1'))
    hill = s.poly([(0, H), (60, 86), (160, 74), (260, 78), (W, 90), (W, H)]); s.fill(hill, s.C('ground'))
    s.fill(hill & (s.noise(2, 1, 2, seed=8) > .52), hexc('b8b878'), .8)
    for i, x in enumerate(range(20, 400, 9)):
        y = 76 + abs(x - 170) * .06 + (i % 3) * 2
        lean = ((i * 7) % 5 - 2) * .8
        s.fill(s.line([(x, y + 6), (x + lean, y - 14)]), hexc('4a3a2a')); s.fill(s.poly([(x + lean - 1, y - 14), (x + lean, y - 18), (x + lean + 1, y - 14)]), hexc('c8c8d0'))
    B = s.poly([(120, 86), (124, 60), (140, 44), (170, 36), (230, 34), (262, 40), (282, 30), (300, 22), (312, 26), (316, 40), (306, 56), (296, 70), (300, 88),
               (288, 88), (284, 70), (262, 64), (240, 66), (236, 88), (224, 88), (222, 66), (180, 66), (168, 88), (156, 88), (156, 66), (134, 70), (132, 88)])
    s.fill(B, hexc('141634'))
    stars = B & (s.rng.random((H, W)) > .965); s.glowfill(stars, hexc('e8f0ff'), .7)
    neb = B & (s.noise(12, 6, 3, seed=2) > .6); s.fill(neb, hexc('3a3a7a'), .7, lit=False)
    s.fill(s.poly([(296, 24), (290, 6), (300, 18)]) | s.poly([(306, 24), (312, 4), (312, 20)]), hexc('141634'))
    s.glowfill(s.disc(304, 34, 2.2), hexc('ffffff'), 1.6); s.lamps.append((304, 34, 40, hexc('d8e0ff'), .8))
    s.fill(s.poly([(124, 60), (104, 50), (96, 40), (110, 48), (128, 52)]), hexc('141634'))
    s.rim(B, 0, 1, hexc('fff0d0'), .6); s.rim(B, 1, 0, hexc('c8c0ff'), .4)
    s.people([(70, 96, 1.5), (90, 98, 1.4), (360, 99, 1.5)], col='3a2a2a')
    return s

os.makedirs(OUT, exist_ok=True)
for name, f in [('thirteenth', thirteenth), ('doyun_duel', doyun), ('smile', smile), ('beast', beast)]:
    f().finish(f'{OUT}/{name}.png')
print('ok')
