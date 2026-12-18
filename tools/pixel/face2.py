# 64x64 portraits v2: spec dict -> layered cel-shaded bust with coloured outline.
import numpy as np
from face import P, hx, X, Y, N, zig
rect = lambda x0, y0, x1, y1: (X >= x0) & (X < x1) & (Y >= y0) & (Y < y1)
SKIN = {'fair': ('f8e0d0', 'efc8b0', 'd8a48e'), 'warm': ('f4d2b8', 'e4b496', 'c48e74'), 'tan': ('e2b690', 'c8946e', 'a06c52'),
        'pale': ('fcece4', 'f0d2c4', 'd8aca2'), 'old': ('eecaae', 'd8a88c', 'b4826a'), 'grey': ('c8ccd0', 'a8aeb4', '8a9098'),
        'deep': ('b8845e', '9a6a48', '7a5034'), 'straw': ('e8c880', 'c8a060', 'a07a40'), 'void': ('2a3432', '1e2826', '121a18')}
def sh(c, k): return np.clip(hx(c) * k, 0, 255)
def lerp(a, b, t): return hx(a) * (1 - t) + hx(b) * t

def eye(p, cx, y, side, iris, kind='soft'):
    d, b, l = iris; L = '2a1a22'
    def at(u, r, col):
        p.px(cx + side * u, y + r, col)
    if kind == 'closed':
        for u in range(-3, 4): at(u, 2 + (abs(u) < 2), L)
        at(4, 1, L); return
    big = kind in ('child', 'round'); small = kind in ('old', 'narrow')
    rows = 6 if big else (3 if small else 5)
    top = [(-2, 2) if kind != 'sharp' else (-1, 3), (-3, 3)]
    for u in range(top[0][0], top[0][1] + 1): at(u, -1, L)
    for u in range(-3, 4): at(u, 0, L)
    at(4, 1, L); at(4, 0, L) if kind != 'sharp' else at(4, -1, L)
    if kind == 'sharp': at(-3, 1, L)
    for r in range(1, rows + 1):
        for u in range(-2, 2):
            col = d if r == 1 else (b if r < rows else l)
            if r == rows - 1 and big: col = lerp(b, l, .5)
            at(u, r, col)
    if not small:
        at(-1, 2, d); at(0, 2, d); at(-1, 3, d); at(0, 3, d)
    at(1, 1, 'ffffff'); at(1, 2, 'ffffff') if big else None
    at(-2, rows, 'ffffff') if not small else None
    for r in range(2, min(rows, 4) + 1): at(-3, r, 'f2eeee'); at(2, r, 'fbf8f8')
    at(3, rows, 'a8786a'); at(2, rows + 1, 'c09080') if not small else at(3, rows + 1, 'b08070')
    if kind == 'tired': at(-1, rows + 2, 'b89080'); at(0, rows + 2, 'b89080'); at(1, rows + 2, 'b89080')
    if kind == 'old': at(4, rows + 2, 'c09078'); at(3, rows + 3, 'c09078')

def brow(p, cx, y, side, style, col):
    shapes = {'soft': [(-3, 0), (-1, -1), (1, -1), (3, 0)], 'straight': [(-3, 0), (3, 0)], 'angry': [(-3, 1), (0, 0), (3, -1)],
              'worried': [(-3, -1), (0, 0), (3, 1)], 'raised': [(-3, 0), (0, -2), (3, -1)], 'thick': [(-3, 0), (3, -1)]}
    pts = [(cx + side * u, y + v) for u, v in shapes[style]]
    p.fill(p.line(pts, 1), col)
    if style == 'thick': p.fill(p.line([(x, yy + 1) for x, yy in pts], 1), col)

def hairmass(p, m, base, k=1.0, cx=32, cy=13, ring=11, strands=8):
    dark, light = sh(base, .68), np.clip(sh(base, 1.35) + 18, 0, 255)
    p.fill(m, base)
    ang = np.arctan2(Y - cy, X - cx); r = np.hypot(X - cx, Y - cy)
    p.fill(m & (np.sin(ang * strands * 2 + r * .15) > .72) & (r > 9), dark, False)
    below = m & ~np.roll(m, -1, 0)
    p.fill(m & (np.roll(~m, -1, 0) | np.roll(~m, -2, 0)) & (Y > cy + 8), dark, False)
    p.fill(m & (np.abs(r - ring) < 1.0) & (np.sin(ang * strands * 2 + 1) > -.2) & (Y < cy + 6), light, False)
    p.fill(m & (np.abs(r - ring + 1.2) < .5) & (np.sin(ang * strands * 2 + 1) > .5) & (Y < cy + 5), np.clip(light + 25, 0, 255), False)

def outfit(p, kind, c1, c2='ffffff', c3=None):
    torso = p.poly([(4, 64), (8, 56), (19, 51), (28, 49), (36, 49), (45, 51), (56, 56), (60, 64)])
    p.fill(torso, c1); p.fill(torso & (X > 42), sh(c1, .78), False); p.fill(torso & (X < 14), sh(c1, 1.12), False)
    if kind == 'coat':      # high collar coat
        p.fill(p.poly([(21, 50), (28, 44), (29, 57), (24, 61)]) | p.poly([(43, 50), (36, 44), (35, 57), (40, 61)]), sh(c1, 1.25))
        p.fill(p.poly([(28, 46), (29, 57), (27.5, 58)]) | p.poly([(36, 46), (35, 57), (36.5, 58)]), c2, False)
        p.fill(p.poly([(29, 50), (35, 50), (32, 62)]), c3 or '0e0e16')
    elif kind == 'uniform':  # jacket + shirt + tie
        p.fill(p.poly([(26, 49), (32, 58), (38, 49), (40, 53), (32, 64), (24, 53)]), c2)
        p.fill(p.poly([(31, 54), (33, 54), (33.5, 64), (30.5, 64)]), c3 or '2a3050')
        p.fill(p.line([(24, 53), (30, 64)]) | p.line([(40, 53), (34, 64)]), sh(c1, .7), False)
    elif kind == 'jumper':   # zip jumper
        p.fill(p.poly([(24, 48), (40, 48), (42, 53), (22, 53)]), sh(c1, 1.3)); p.fill(rect(31.5, 53, 32.5, 64), c2, False)
    elif kind == 'robe':     # priest robe + stole
        p.fill(p.poly([(26, 49), (38, 49), (36, 64), (28, 64)]), c2); p.fill(p.poly([(22, 51), (27, 50), (29, 64), (24, 64)]) | p.poly([(42, 51), (37, 50), (35, 64), (40, 64)]), c3 or c2)
    elif kind == 'armor':
        for cxp in (14, 50):
            p.fill(p.ell(cxp, 56, 12, 6) & (Y < 60), sh(c1, 1.2)); p.fill(p.ell(cxp, 58, 11, 4) & (Y < 61), c1)
        p.fill(p.poly([(24, 50), (40, 50), (38, 64), (26, 64)]), sh(c1, .9)); p.fill(rect(31, 52, 33, 64), sh(c1, 1.4), False)
        if c2: p.fill(p.poly([(25, 52), (31, 52), (31, 58), (25, 60)]), c2, False)
    elif kind == 'apron':
        p.fill(p.poly([(22, 52), (42, 52), (44, 64), (20, 64)]), c2); p.fill(p.line([(24, 52), (28, 47)]) | p.line([(40, 52), (36, 47)]), c2)
    elif kind == 'school':
        p.fill(p.poly([(26, 49), (32, 57), (38, 49), (39, 53), (32, 62), (25, 53)]), 'f4f4f8'); p.fill(p.poly([(30, 55), (34, 55), (32, 60)]), c2)
    elif kind == 'felt':     # steppe deel with trim
        p.fill(p.poly([(22, 50), (34, 50), (44, 64), (34, 64)]), sh(c1, 1.15)); p.fill(p.line([(23, 50), (36, 64)], 2), c2)
        p.fill(p.poly([(26, 46), (38, 46), (40, 50), (24, 50)]), c2)
    elif kind == 'shirt':
        p.fill(p.poly([(27, 49), (32, 55), (37, 49), (39, 52), (32, 58), (25, 52)]), c2)
    elif kind == 'dress':
        p.fill(rect(28, 46, 36, 52), c1); p.fill(rect(28, 46, 36, 47) & ((X % 2) == 0), c2)
        p.fill(p.poly([(30, 54), (34, 54), (33, 60), (32, 58), (31, 60)]), c2)
    return torso

def portrait(spec):
    p = P(); g = spec.get
    skin = SKIN[g('skin', 'warm')]; hair = g('hair', '2a2a3a'); age = g('age', 'adult')
    chin = 44 if age == 'child' else 45; wide = {'child': 12, 'young': 12.5, 'adult': 12.5, 'old': 13, 'big': 14}[age]
    hs = g('style', 'short')
    head_cy = 28 if age == 'child' else 27
    # ---- back hair
    back = None
    if hs in ('long', 'hime', 'long_straight'): back = p.ell(32, 25, 16.5, 15.5) | p.poly([(16, 25), (48, 25), (52, 64), (12, 64)])
    elif hs == 'bob': back = p.ell(32, 25, 17, 16) | p.poly([(15, 25), (49, 25), (51, 47), (46, 50), (18, 50), (13, 47)])
    elif hs == 'ponytail': back = p.ell(32, 24, 15.5, 14) | p.poly([(40, 20), (50, 22), (54, 44), (48, 50), (46, 36)])
    elif hs == 'bun': back = p.ell(32, 24, 15, 14) | p.ell(32, 9, 6, 6)
    elif hs in ('short', 'messy', 'swept', 'buzz', 'slick'): back = p.ell(32, 23, 15.5 if hs != 'buzz' else 14, 14 if hs != 'buzz' else 13) & (Y < 36)
    if g('veil'):
        v = p.poly([(10, 17), (54, 17), (61, 64), (3, 64)]); p.fill(v, g('veil')); p.fill(v & ((((X + Y) % 4) == 0) & ((X % 2) == 0)) & (Y > 40), sh(g('veil'), 1.8), False)
    if back is not None and hs != 'bald': hairmass(p, back, hair, ring=12)
    # ---- body + neck
    outfit(p, g('outfit', 'shirt'), *g('colors', ('3a3a4a', 'f0f0f0')))
    p.fill(rect(28, 40, 36, 50) if age != 'big' else rect(26, 40, 38, 50), skin[1]); p.fill(rect(28, 42, 36, 46) if age != 'big' else rect(26, 42, 38, 46), skin[2], False)
    if g('outfit') in ('coat', 'dress'): p.fill(p.poly([(22, 50), (28, 44), (29, 57), (24, 61)]) | p.poly([(42, 50), (36, 44), (35, 57), (40, 61)]), sh(g('colors')[0], 1.25)) if g('outfit') == 'coat' else None
    # ---- head
    head = p.ell(32, head_cy, wide, 15) | p.poly([(32 - wide, 27), (32 + wide, 27), (32 + wide - 2, 37), (37, chin - 2), (32, chin), (27, chin - 2), (32 - wide + 2, 37)])
    if age == 'big': head |= p.poly([(18, 30), (46, 30), (44, 40), (36, 46), (28, 46), (20, 40)])
    ears = p.ell(32 - wide - .5, 33, 2.2, 3.2) | p.ell(32 + wide + .5, 33, 2.2, 3.2)
    p.fill(ears, skin[1]); p.px(32 - wide, 33, skin[2]); p.px(32 + wide, 33, skin[2])
    p.fill(head, skin[1])
    p.fill(head & (X > 32 + wide - 4) & (Y > 29), skin[2], False)
    p.fill(head & (X < 28) & (Y > 30) & (Y < 36) & (X > 32 - wide + 2), skin[0], False)
    if g('paint'): p.fill(head & (Y > 26), g('paint'), False); p.fill(head & (Y > 26) & (X > 40), sh(g('paint'), .88), False)
    if g('masktop'):  # 가면이 벗겨진 자국: 이마부터 콧등까지 하얗다
        mt = head & (Y < 36) & (Y > 16) & ~((Y > 33) & (np.abs(X - 32) > 6))
        p.fill(mt, 'fbfbf8', False); p.fill(mt & (X > 32 + wide - 4), 'e4e2dc', False)
        p.fill(mt & ~np.roll(mt, -1, 0) & (Y > 30), lerp(skin[1], 'd8d4cc', .5), False)
    # ---- features
    ey = 29 if age != 'child' else 30
    iris = g('iris', ('2a2030', '5a4a60', '9a8aa0')); ek = g('eyes', 'soft')
    eye(p, 26, ey, -1, iris, ek); eye(p, 38, ey, 1, iris, ek)
    bc = g('brow_col', sh(hair, .7) if hs != 'bald' else sh(skin[2], .7))
    brow(p, 26, ey - 4, -1, g('brows', 'soft'), bc); brow(p, 38, ey - 4, 1, g('brows', 'soft'), bc)
    p.px(33, 35, skin[2]); p.px(33, 36, sh(skin[2], .9))
    if age in ('old',) or g('wrinkles'):
        for x0, sgn in ((23, -1), (41, 1)): p.fill(p.line([(x0, 37), (x0 + sgn, 40)]), skin[2], False)
        p.fill(p.line([(27, 22), (37, 22)]), skin[2], False) if hs in ('bald', 'slick', 'buzz') else None
    m = g('mouth', 'neutral'); mc = g('lip', 'b06a64')
    if m == 'neutral': p.fill(p.line([(30, 41), (34, 41)]), mc)
    elif m == 'smile': [p.px(x, y, mc) for x, y in [(29, 40), (30, 41), (31, 41), (32, 41), (33, 41), (34, 40)]]
    elif m == 'grin':
        p.fill(p.poly([(26, 39), (38, 39), (36, 43), (28, 43)]), '6a2030'); p.fill(rect(27, 39, 37, 41), 'fffaf4')
    elif m == 'frown': [p.px(x, y, mc) for x, y in [(30, 42), (31, 41), (32, 41), (33, 41), (34, 42)]]
    elif m == 'open': p.fill(p.ell(32, 41.5, 2, 1.5), '7a3038')
    elif m == 'smirk': [p.px(x, y, mc) for x, y in [(30, 41), (31, 41), (32, 41), (33, 41), (34, 40)]]
    elif m == 'small': p.fill(rect(31, 41, 33, 42), mc)
    if g('blush'): [p.px(x, 38, 'f2a8a0') for x in (23, 24, 39, 40)]
    if g('dimple'): p.px(24, 40, skin[2])
    if g('scar'): p.fill(p.line(g('scar')), sh(skin[0], 1.02), False)
    if g('tear'): p.px(22, ey + 6, 'c8e8ff'); p.px(22, ey + 7, 'a8d8ff')
    if g('stubble'): p.fill(head & (Y > 38) & ((X + 2 * Y) % 4 == 0) & (np.abs(X - 32) < 10) & ~((Y > 39) & (Y < 43) & (np.abs(X - 32) < 4)), lerp(skin[2], hair, .35), False)
    beard = g('beard')
    if beard:
        bm = p.poly([(21, 36), (43, 36), (42, 46), (36, 54 if beard == 'long' else 49), (28, 54 if beard == 'long' else 49), (22, 46)]) & ~p.ell(32, 40.5, 4, 1.6)
        p.fill(bm, g('beard_col', 'e8e8e8')); p.fill(bm & (X > 37), sh(g('beard_col', 'e8e8e8'), .82), False)
        p.fill(p.line([(28, 39), (36, 39)], 1), g('beard_col', 'e8e8e8'))
        p.fill(rect(30, 41, 34, 42), mc)
    if g('glasses'):
        gc = g('glasses')
        for x0 in (21, 33):
            fr = rect(x0, ey - 2, x0 + 10, ey + 7) & ~rect(x0 + 1, ey - 1, x0 + 9, ey + 6) if g('glass_shape', 'rect') == 'rect' else (p.ell(x0 + 5, ey + 2.5, 5, 4.5) & ~p.ell(x0 + 5, ey + 2.5, 4, 3.5))
            p.fill(fr, gc, False); p.px(x0 + 2, ey, 'ffffff'); p.px(x0 + 3, ey - 1 if g('glass_shape', 'rect') == 'rect' else ey, 'ffffff')
        p.fill(rect(31, ey, 33, ey + 1), gc, False)
    if g('mask'):  # 74층 시민의 흰 가면: 얼굴 전체, 눈구멍 둘, 다문 입 자국
        mc_ = g('mask'); mm = head & (Y > 17)
        p.fill(mm, mc_, False); p.fill(mm & (X > 32 + wide - 4), sh(mc_, .86), False); p.fill(mm & (X < 32 - wide + 3), sh(mc_, .93), False)
        for x0 in (23, 35): p.fill(rect(x0, ey + 1, x0 + 6, ey + 4), '1a1618', False)
        p.fill(rect(30, 41, 34, 42), sh(mc_, .7), False)
        if g('mask_crack'): p.fill(p.line(g('mask_crack')), sh(mc_, .6), False)
    # ---- front hair
    fr = None
    if hs == 'short': fr = p.ell(32, 22, 16, 13.5) & (Y < zig([(15, 33), (18, 24), (21, 29), (24, 23), (27, 28), (30, 22), (33, 27), (36, 22), (39, 28), (42, 23), (45, 30), (49, 31)]))
    elif hs == 'messy': fr = p.ell(32, 22, 16.5, 13.5) & (Y < zig([(15, 34), (17, 25), (20, 31), (23, 23), (26, 29), (28, 22), (31, 30), (34, 22), (36, 28), (39, 23), (42, 31), (44, 24), (47, 34), (49, 30)]))
    elif hs == 'swept': fr = p.ell(32, 22, 16, 13.5) & (Y < zig([(15, 30), (18, 22), (24, 25), (30, 21), (38, 22), (44, 27), (47, 32), (49, 31)]))
    elif hs == 'slick': fr = p.ell(32, 21, 15.5, 12) & (Y < zig([(15, 28), (20, 19), (30, 17), (40, 18), (46, 22), (49, 28)]))
    elif hs == 'buzz': fr = p.ell(32, 22, 14, 12) & (Y < 19 + np.abs(X - 32) * .25)
    elif hs in ('bob',): fr = (p.ell(32, 23, 17, 14.5) & (Y < zig([(14, 38), (16, 26), (19, 30), (22, 25), (26, 29), (30, 23), (34, 27), (38, 23), (42, 28), (45, 24), (48, 30), (50, 38)]))) | p.poly([(14, 26), (20, 26), (21, 42), (18, 47), (13, 42)]) | p.poly([(50, 26), (44, 26), (43, 42), (46, 47), (51, 42)])
    elif hs in ('long', 'ponytail', 'bun'): fr = (p.ell(32, 23, 16.5, 14) & (Y < zig([(15, 34), (17, 26), (21, 29), (25, 24), (29, 28), (33, 23), (37, 27), (41, 24), (45, 29), (48, 34)]))) | (p.poly([(15, 26), (20, 26), (21, 44), (18, 50), (14, 44)]) if hs == 'long' else np.zeros((N, N), bool))
    elif hs == 'long_straight': fr = (p.ell(32, 23, 16.5, 14) & (Y < zig([(15, 30), (18, 26), (24, 22), (32, 21), (40, 22), (46, 26), (49, 30)]))) | p.poly([(15, 26), (20, 24), (21, 46), (17, 50), (14, 44)]) | p.poly([(49, 26), (44, 24), (43, 46), (47, 50), (50, 44)])
    elif hs == 'hime': fr = (p.ell(32, 23, 16, 14) & (Y < zig([(16, 30), (18, 28), (22, 29), (26, 28), (30, 29), (34, 28), (38, 29), (42, 28), (46, 29), (48, 30)]))) | rect(17, 26, 21, 47) | rect(43, 26, 47, 47)
    if fr is not None:
        p.fill(head & ~fr & (np.roll(fr, 1, 0) | np.roll(fr, 2, 0)), skin[2], False)
        hairmass(p, fr, hair, ring=11 if hs != 'slick' else 9)
    if g('headband'): p.fill(rect(16, g('headband_y', 18), 48, g('headband_y', 18) + 2) & (fr | head | (back if back is not None else head)), g('headband'), False)
    if g('pin'): p.fill(p.line([(43, 22), (46, 21)], 2), g('pin'), False)
    if g('veil'):
        cap = p.ell(32, 23, 18, 15) & (Y < 21 - np.abs(X - 32) * .15); p.fill(cap, g('veil')); p.fill(cap & (Y >= 19.5 - np.abs(X - 32) * .15) & ((X % 2) == 0), sh(g('veil'), 2.2), False)
    if g('hat') == 'shaman':
        h = p.poly([(16, 20), (48, 20), (44, 10), (32, 4), (20, 10)]); p.fill(h, '5a3a5a'); p.fill(h & (Y > 17), 'd8b060')
        for x in (20, 26, 32, 38, 44): p.fill(p.line([(x, 20), (x, 30)]), 'd8b060', False)
    if g('hat') == 'fur':
        h = p.ell(32, 16, 18, 9) & (Y < 21); p.fill(h, '8a6a4a'); p.fill(h & ((X + Y) % 3 == 0), 'a88a62', False); p.fill(p.poly([(26, 8), (32, 2), (38, 8)]), 'b03a3a')
    if g('bandage'): p.fill(rect(50, 58, 58, 62), 'f0ece4'); p.fill(rect(50, 59, 58, 60), 'c8c0b4', False)
    p.outline(k=.38)
    return p
