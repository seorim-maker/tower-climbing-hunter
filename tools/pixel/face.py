# 64x64 anime-style pixel portraits from a few parameters: cel shading, coloured outline, transparent background.
import numpy as np
from PIL import Image, ImageDraw
def hx(h):
    if not isinstance(h, str): return np.asarray(h, float)
    h = h.lstrip('#'); return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], float)
N = 64
Y, X = np.mgrid[0:N, 0:N].astype(float)
class P:
    def __init__(s): s.c = np.zeros((N, N, 3)); s.a = np.zeros((N, N), bool); s.glow = []
    def poly(s, pts):
        m = Image.new('L', (N, N), 0); ImageDraw.Draw(m).polygon([tuple(map(float, p)) for p in pts], fill=255); return np.array(m) > 127
    def ell(s, cx, cy, rx, ry): return ((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2 <= 1
    def line(s, pts, w=1):
        m = Image.new('L', (N, N), 0); ImageDraw.Draw(m).line([tuple(map(float, p)) for p in pts], fill=255, width=w); return np.array(m) > 127
    def fill(s, m, col, mark=True):
        s.c[m] = hx(col) if isinstance(col, str) else col
        if mark: s.a |= m
    def px(s, x, y, col):
        if 0 <= x < N and 0 <= y < N: s.c[int(y), int(x)] = hx(col); s.a[int(y), int(x)] = True
    def outline(s, col=None, k=0.45):
        a = s.a; edge = np.zeros_like(a); nb = np.zeros_like(s.c)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            sh = np.roll(np.roll(a, dy, 0), dx, 1)
            if dy == 1: sh[0] = False
            if dy == -1: sh[-1] = False
            if dx == 1: sh[:, 0] = False
            if dx == -1: sh[:, -1] = False
            e = ~a & sh & ~edge
            nb[e] = np.roll(np.roll(s.c, dy, 0), dx, 1)[e]; edge |= e
        s.c[edge] = nb[edge] * k if col is None else hx(col); s.a |= edge
    def save(s, path):
        img = np.dstack([np.clip(s.c, 0, 255), s.a * 255]).astype(np.uint8)
        Image.fromarray(img, 'RGBA').save(path); return Image.fromarray(img, 'RGBA')

def zig(pts):  # piecewise-linear y(x)
    xs, ys = zip(*pts); return np.interp(X, xs, ys)

def hair_shade(p, m, base, dark, light, cx=32, cy=14, strands=9, ring=11):
    p.fill(m, base)
    ang = np.arctan2(Y - cy, X - cx); r = np.hypot(X - cx, Y - cy)
    p.fill(m & (np.sin(ang * strands * 2 + r * 0.12) > 0.7) & (r > 9), dark, False)
    p.fill(m & (np.roll(~m, -1, 0) | np.roll(~m, -2, 0)) & (Y > cy + 6), dark, False)
    hl = m & (np.abs(r - ring) < 1.1) & (np.sin(ang * strands * 2) > -0.3) & (Y < cy + 8)
    p.fill(hl, light, False)

def eye(p, cx, y, flip, iris, lash='2a1820', closed=False, tear=False, sharp=False):
    f = (lambda dx: cx - dx - 1) if flip else (lambda dx: cx + dx)
    for dx in range(-3, 3): p.px(f(dx), y, lash)            # upper lash
    p.px(f(-4), y + 1, lash); p.px(f(-3), y + 1, lash)      # outer wing
    if sharp: p.px(f(2), y - 1 + 1, lash)
    p.px(f(-1), y - 1, lash); p.px(f(0), y - 1, lash) if not sharp else None
    d, b, l = iris
    for dy in range(1, 5):
        for dx in range(-2, 2):
            p.px(f(dx), y + dy, d if dy == 1 else (b if dy < 4 else l))
    p.px(f(-1), y + 2, d); p.px(f(0), y + 2, d)              # pupil
    p.px(f(-2), y + 1, 'ffffff')                             # highlight
    p.px(f(1), y + 4, 'f4f0f0')
    for dy in (2, 3): p.px(f(2), y + dy, 'f8f4f4'); p.px(f(-3), y + dy, 'f0e8e8')
    p.px(f(-2), y + 5, 'b08070'); p.px(f(-1), y + 5, 'c89888')  # lower lash
    if tear: p.px(f(-3), y + 5, 'd8f0ff'); p.px(f(-3), y + 6, 'b8e0ff')

def face(p, skin, sh, chin=45, wide=13):
    head = p.ell(32, 27, wide, 15) | p.poly([(32 - wide, 27), (32 + wide, 27), (32 + wide - 2, 37), (37, chin - 2), (32, chin), (27, chin - 2), (32 - wide + 2, 37)])
    p.fill(p.ell(18.5, 33, 2.2, 3.2) | p.ell(45.5, 33, 2.2, 3.2), skin); p.px(19, 33, sh); p.px(45, 33, sh)  # ears
    p.fill(head, skin)
    p.fill(head & (X > 40) & (Y > 30), sh, False)              # shadow side of the jaw
    return head

def body(p, cloth, cloth_d, collar=None, neckskin=None, sh=None):
    p.fill(p.rect(28.5, 40, 35.5, 52) if hasattr(p, 'rect') else ((X >= 28.5) & (X < 35.5) & (Y >= 40) & (Y < 52)), neckskin)
    p.fill((X >= 28.5) & (X < 35.5) & (Y >= 44) & (Y < 47), sh, False)
    torso = p.poly([(6, 64), (10, 56), (20, 51), (28, 49), (36, 49), (44, 51), (54, 56), (58, 64)])
    p.fill(torso, cloth); p.fill(torso & (X > 40), cloth_d, False)
    return torso

def bang_shadow(p, head, bang, sh):
    p.fill(head & ~bang & (np.roll(bang, 1, 0) | np.roll(bang, 2, 0)), sh, False)
