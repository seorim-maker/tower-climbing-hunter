import sys, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
from pxlib import Canvas, hexc
W, H = 410, 102
c = Canvas(W, H, seed=5); R = c.rng
VX, VY = 205, 52
ALL = np.ones((H, W), bool)
c.fill(ALL, c.vgrad([(0, hexc('120e22')), (50, hexc('231a38')), (64, hexc('2c2040')), (H, hexc('140f20'))]), lit=False)

# ---- far apse: tall red windows at the vanishing point
for dx in (-14, 0, 14):
    m = c.poly([(VX + dx - 3, 50), (VX + dx - 3, 26), (VX + dx, 21), (VX + dx + 3, 26), (VX + dx + 3, 50)])
    c.glowfill(m, hexc('c83c44') if dx else hexc('ff8a50'), 0.55)
    c.fill(c.rect(VX + dx - 3, 36, VX + dx + 4, 37) & m, hexc('3a1828'), lit=False)
# ---- columns receding in perspective + high lancet windows
floorY = lambda x: VY + 6 + abs(x - VX) / 205 * 50
cols = [10, 62, 104, 136, 160, 177]
for sgn in (-1, 1):
    for i, d in enumerate(cols):
        x = VX + sgn * (205 - d)
        w = max(2, int(18 - i * 3.2))
        fy = floorY(x)
        tone = 0.35 + i * 0.12
        col = hexc('2e2742') * (1 - tone * .5) + hexc('4a2c48') * tone * .5
        c.fill(c.rect(x - w / 2, 0, x + w / 2, fy), col)
        c.fill(c.rect(x - w / 2, 0, x - w / 2 + max(1, w // 4), fy), hexc('5a3a52') if sgn < 0 else hexc('1a1428'), 0.7)
        c.fill(c.rect(x - w / 2 - 1, fy - 3 - (5 - i) * .6, x + w / 2 + 1, fy), hexc('1c1628'))
        # lancet window between this column and the next one inward
        if i < len(cols) - 1:
            x2 = VX + sgn * (205 - cols[i + 1]); xm = (x + x2) / 2; ww = max(1.5, (8 - i * 1.3) / 2)
            top = 8 + i * 4; bot = 30 + i * 3
            win = c.poly([(xm - ww, bot), (xm - ww, top + ww), (xm, top), (xm + ww, top + ww), (xm + ww, bot)])
            c.glowfill(win, hexc('ff6a48') if i % 2 == 0 else hexc('d8405a'), 0.8 - i * .1)
            c.fill(c.rect(xm - 0.5, top, xm + 0.5, bot) & win, hexc('401828'), lit=False)
            # light shaft falling toward the centre
            if sgn < 0 and i < 4:
                sh = c.poly([(xm - ww, bot), (xm + ww, top + 4), (xm + 40, H), (xm + 10, H)])
                c.rgb += (sh * 0.09)[..., None] * hexc('ff7050')
# ---- floor tiles in perspective
fl = c.Y > np.vectorize(floorY)(c.X)
c.fill(fl, hexc('1e1830'))
u = (c.X - VX) / np.maximum(c.Y - VY, 1) * 10
v = 120 / np.maximum(c.Y - VY, 1)
chk = ((np.floor(u) + np.floor(v * 2)) % 2 == 0)
c.fill(fl & chk, hexc('3a3052'), 0.9)
c.fill(fl & (np.abs(c.X - VX) < 12) & (c.Y > 60), hexc('6a3048'), 0.35)
# ---- coffin behind the king, lid pushed aside, candles
c.fill(c.poly([(180, 86), (186, 76), (224, 76), (230, 86)]), hexc('0e0a14'))
c.fill(c.poly([(180, 86), (230, 86), (228, 92), (182, 92)]), hexc('1a1222'))
c.fill(c.poly([(232, 92), (250, 80), (256, 82), (238, 95)]), hexc('1a1222'))
c.fill(c.rect(180, 86, 230, 87), hexc('8a6a3a'), lit=False)
lamps = []
for x, h in [(170, 8), (174, 5), (166, 4), (240, 7), (245, 4), (236, 4), (178, 3), (231, 3)]:
    c.fill(c.rect(x, 94 - h, x + 1.6, 94), hexc('e8dcc8'), lit=False)
    c.glowfill(c.rect(x, 92 - h, x + 1, 94 - h), hexc('ffd890'), 1.2)
    lamps.append((x, 92 - h, 16, hexc('ffb060'), 0.7))

# ---- the king
K = 205
cloak = c.poly([(K - 11, 26), (K + 11, 26), (K + 30, 90), (K + 26, 97), (K + 20, 93), (K + 13, 99), (K + 5, 95), (K - 4, 99), (K - 12, 94), (K - 20, 99), (K - 26, 94), (K - 31, 92)])
c.fill(cloak, hexc('161220'))
fold = cloak & (np.sin((c.X - K) * 0.55 + (c.Y - 26) * 0.08) > 0.55)
c.fill(fold, hexc('231c32'), 0.9)
# hemp mourning veil over helm and shoulders (sangbok)
HEMP = hexc('e8dcc0')
veil = c.poly([(K - 6, 9), (K + 6, 9), (K + 15, 30), (K + 12, 44), (K + 9, 34), (K - 9, 34), (K - 12, 44), (K - 15, 30)])
c.fill(veil, HEMP, lit=False)
c.fill(veil & (((c.X.astype(int) + c.Y.astype(int)) % 3 == 0)), hexc('a89a7c'), 0.8, lit=False)
c.fill(veil & (c.X > K + 3), hexc('5a4e5c'), 0.6, lit=False)
# pauldrons (layered plates)
for sx in (-1, 1):
    for k, (ry, col) in enumerate([(6, '34304c'), (4.5, '545074'), (3, '2c2844')]):
        e = ((c.X - (K + sx * 11)) / 9) ** 2 + ((c.Y - (31 + k * 2.4)) / ry) ** 2 <= 1
        c.fill(e & (c.Y >= 28 + k * 2.4), hexc(col))
# breastplate + seams leaking white light
chest = c.poly([(K - 8, 30), (K + 8, 30), (K + 7, 52), (K, 56), (K - 7, 52)])
c.fill(chest, hexc('34304c'))
c.fill(chest & (c.X < K), hexc('504a6e'), 0.8)
for pts in [[(K, 31), (K, 55)], [(K - 7, 41), (K + 7, 41)], [(K - 6, 47), (K + 6, 47)]]:
    c.glowfill(c.line(pts) & chest, hexc('ffffff'), 1.8)
# waist cord (yojil): twisted straw rope
rope = c.rect(K - 9, 55, K + 10, 57)
c.fill(rope, hexc('c8b080')); c.fill(rope & (((c.X.astype(int) + c.Y.astype(int)) % 2) == 0), hexc('8a6e40'))
c.fill(c.line([(K + 6, 57), (K + 9, 70)]) | c.line([(K + 8, 57), (K + 12, 68)]), hexc('a88c58'))
# helm under the veil, crown with suji (straw band)
helm = c.poly([(K - 5, 26), (K - 5, 16), (K - 3, 12), (K + 3, 12), (K + 5, 16), (K + 5, 26), (K, 28)])
c.fill(helm, hexc('22203a')); c.fill(helm & (c.X < K - 1), hexc('34304e'))
c.glowfill(c.rect(K - 4, 18, K + 5, 19), hexc('ffffff'), 1.6)
c.glowfill(c.rect(K - 1, 19, K + 1, 23), hexc('dcdcff'), 0.8)
crown = c.poly([(K - 6, 12), (K - 6, 7), (K - 4.5, 9), (K - 3, 4), (K - 1.5, 8), (K, 2), (K + 1.5, 8), (K + 3, 4), (K + 4.5, 9), (K + 6, 7), (K + 6, 12)])
c.fill(crown, hexc('9a8a5a')); c.fill(crown & (c.X > K + 1), hexc('6a5a3a'))
c.fill(c.rect(K - 6, 11, K + 7, 13), hexc('c8b080')); c.fill(c.rect(K - 6, 11, K + 7, 13) & ((c.X.astype(int) % 2) == 0), hexc('7a6238'))
# greatsword planted point-down, gauntlets on the pommel
blade = c.poly([(K - 2, 45), (K + 2, 45), (K + 2, 90), (K, 95), (K - 2, 90)])
c.fill(blade, hexc('8a88a0')); c.fill(blade & (c.X >= K), hexc('5a5870'))
c.glowfill(c.rect(K, 47, K + 1, 88), hexc('e8e8ff'), 0.6)
c.fill(c.rect(K - 10, 43, K + 11, 45), hexc('3a3450')); c.fill(c.rect(K - 10, 43, K + 11, 44), hexc('7a7090'))
c.fill(c.rect(K - 1, 35, K + 2, 43), hexc('1a1626')); c.fill(c.disc(K + .5, 34, 2), hexc('9a8a5a'))
for gx in (K - 4, K + 5):
    g = c.disc(gx, 38.5, 3.2); c.fill(g, hexc('2a2640')); c.fill(g & (c.Y < 37.5), hexc('4a4466'))
c.glowfill(c.rect(K - 5, 39, K - 2, 40) | c.rect(K + 4, 39, K + 7, 40), hexc('e0e0ff'), 0.7)
# sabatons under the cloak
for fx in (K - 8, K + 5):
    c.fill(c.poly([(fx, 99), (fx + 4, 99), (fx + 5, 101), (fx - 1, 101)]), hexc('2a2640'))
kingm = cloak | veil | helm | crown | chest
c.rim(kingm, 1, 0, hexc('ff6a50'), 0.7)   # red window light from the left
c.rim(kingm, 0, 1, hexc('a06070'), 0.4)

# ---- jangmyeong-deung at the two front corners
def lantern(x, y, s):
    sh = lambda pts: c.poly([(x + px * s, y + py * s) for px, py in pts])
    c.fill(sh([(-3, 0), (3, 0), (3, -2), (-3, -2)]), hexc('2a2434'))
    c.fill(sh([(-1, -2), (1, -2), (1, -10), (-1, -10)]), hexc('34304a'))
    c.fill(sh([(-3, -10), (3, -10), (3, -11), (-3, -11)]), hexc('3a3450'))
    c.fill(sh([(-2.5, -11), (2.5, -11), (2.5, -15), (-2.5, -15)]), hexc('34304a'))
    c.glowfill(sh([(-1.2, -11.5), (1.2, -11.5), (1.2, -14.5), (-1.2, -14.5)]), hexc('e8f0ff'), 1.4)  # cold white flame
    c.fill(sh([(-4.5, -15), (4.5, -15), (2, -17.5), (-2, -17.5)]), hexc('201a2c'))
    lamps.append((x, y - 13 * s, 62 * s, hexc('b0c0ff'), 0.55))
lantern(70, 101, 2.6); lantern(340, 101, 2.6)

c.light(lamps + [(K, 40, 26, hexc('d0d8ff'), 0.7), (K, 20, 30, hexc('c0c0ff'), 0.6), (60, 10, 160, hexc('ff5040'), 0.35)], ambient=0.75, ambient_col=(0.8, 0.75, 1.0))
c.bloom(6, 0.6, 2, 0.6)
for _ in range(35):
    x, y = R.uniform(0, W), R.uniform(0, H)
    c.fill(c.rect(int(x), int(y), int(x) + 1, int(y) + 1), hexc('e0d8f0'), R.uniform(.2, .5), lit=False)
c.save('out/king.png', ncolors=96, scale=3)
print('done')
