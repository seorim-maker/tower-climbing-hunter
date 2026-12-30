# 본 게임 20챕터 전투 그림. 사용: python3 tools/pixel/bosses_main20.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main9 import bar_, ell
from scenes_main15 import ONE
from scenes_main20 import factory, silk, YEL, RED, PAP, INK
B = {}
def boss(f): B[f.__name__] = f; return f
def hand(s, x, y, k, an=0.0, c='ecccb4', open_=True):
    """손바닥을 위로 편 손. an = 기울기(라디안)"""
    R = lambda a, b: (x + (a * np.cos(an) - b * np.sin(an)) * k, y + (a * np.sin(an) + b * np.cos(an)) * k)
    s.fill(s.line([R(0, 9), R(0, 3)], max(2, int(3.2 * k))), hexc(c) * .82, lit=False); s.fill(s.poly([R(-3.6, 3), R(3.6, 3), R(4, -2.4), R(-4, -2.4)]), hexc(c), lit=False); [s.fill(s.line([R(a, -2), R(a * 1.35, -2 - L)], max(1, int(1.5 * k))), hexc(c), lit=False) for a, L in ((-3.1, 5.4), (-1.1, 7), (1.1, 7), (3.1, 5.6))]; s.fill(s.line([R(3.6, 1.6), R(7, -1.6)], max(1, int(1.7 * k))), hexc(c), lit=False); s.fill(s.poly([R(-2.4, 1.6), R(2.4, 1.6), R(2.2, -1.2), R(-2.2, -1.2)]), hexc(c) * .86, lit=False); s.fill(s.line([R(-2.4, .2), R(2, -.6)], 1), hexc('a86a54'), .8, lit=False)
def slip(s, pts, w, seed=1, k=1.0):
    """영수증 한 줄: 이어 붙인 자국과 까만 글자"""
    n = len(pts)
    for i in range(n - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]; dx, dy = x1 - x0, y1 - y0; L = max(1e-3, np.hypot(dx, dy)); nx, ny = -dy / L * w(i / n), dx / L * w(i / n); m = s.poly([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)]); s.fill(m, hexc(PAP) * (1.0 if i % 2 else .84) * k, lit=False); s.fill(s.line([(x0 + nx, y0 + ny), (x0 - nx, y0 - ny)], 1), hexc('a89c80') * k, lit=False)
        for q in (-.5, 0, .5): s.fill(s.line([(x0 + dx * .25 + nx * q, y0 + dy * .25 + ny * q), (x0 + dx * (.55 + .3 * ((i * 7 + int(q * 2)) % 3) / 2) + nx * q, y0 + dy * (.55 + .3 * ((i * 7 + int(q * 2)) % 3) / 2) + ny * q)], 1), hexc('5a5464') * k, .9, lit=False)

@boss
def owe_crawl():
    """영수증 몇백 장이 이어진 지네: 줄마다 손바닥을 위로 한 손, 맨 앞에서 달랑거리는 청동 추"""
    s = factory(3601, 30, 150, 262, .46, near=False, lit_=False); X = 205; s.lamps += [(X, 44, 200, hexc('ffe8b0'), .7), (330, 10, 120, hexc('ff5038'), .5)]; s.fill(s.rect(150, 33, 262, 78), hexc('050406'), lit=False)
    t = np.linspace(0, 1, 40); back = [(X + 30 + np.sin(q * 7.4) * (70 + 90 * q), 30 + q * 62 - np.cos(q * 7.4) * 8) for q in t]; slip(s, back, lambda q: 4 + q * 8, 3602, .62)
    [hand(s, back[i][0] + (-1) ** i * 9, back[i][1] - 10, .55 + t[i] * .5, (-1) ** i * .4, 'c8a88c') for i in range(5, 39, 4)]
    q = np.linspace(0, 1, 34); L = [(X - 172 + 172 * np.sin(a * np.pi * .5) + 34 * np.sin(a * 9), 96 - 74 * a + 13 * np.sin(a * 8)) for a in q]; R = [(X + 178 - 176 * np.sin(a * np.pi * .5) - 30 * np.sin(a * 8 + 1), 98 - 74 * a + 12 * np.sin(a * 7 + 2)) for a in q]
    for P, sg in ((L, 1), (R, -1)): slip(s, P, lambda a: 11 - 4 * a, 3603); [hand(s, P[i][0] - 2 * sg, P[i][1] - 15 + i * .12, 1.15 - i * .013, sg * (-.5 + .3 * (i % 3))) for i in range(2, 31, 4)]
    # 고개를 든 목과 청동 추
    neck = [(X - 26, 84), (X - 40, 62), (X - 24, 40), (X - 2, 24), (X, 14)]; nk = [(np.interp(a, np.linspace(0, 1, 5), [p[0] for p in neck]), np.interp(a, np.linspace(0, 1, 5), [p[1] for p in neck])) for a in np.linspace(0, 1, 13)]; slip(s, nk, lambda a: 14 - 4 * a, 3604)
    s.fill(np.abs(np.hypot(s.X - X, (s.Y - 17)) - 8) < 2.4, hexc('3c5a48'), lit=False); W1 = [(X - 15, 24), (X + 15, 24), (X + 28, 66), (X + 22, 72), (X - 22, 72), (X - 28, 66)]; s.fill(s.poly(W1), hexc('4e7a60'), lit=False); s.fill(s.poly([(X - 15, 24), (X - 6, 24), (X - 14, 72), (X - 22, 72), (X - 28, 66)]), hexc('8cbc98'), lit=False); s.fill(s.poly([(X + 9, 24), (X + 15, 24), (X + 28, 66), (X + 22, 72), (X + 15, 72)]), hexc('2c4a3a'), lit=False); s.fill(s.poly(W1) & (s.noise(7, 5, 3, seed=3605) > .62), hexc('6ab08c'), .8, lit=False); bar_(s, X - 24, 60, X + 25, 62, '2c4a3a', lit=False); bar_(s, X - 17, 28, X + 17, 30, 'b8d8b8', lit=False)
    s.fill(ell(s, X, 46, 13.5, 13), hexc('1c3024'), lit=False); s.fill(ell(s, X + .6, 47, 12, 11.6), hexc('050a08'), lit=False); s.glowfill(ell(s, X, 45, 9.6, 10.4) & ~ell(s, X, 42.6, 10.6, 10.6), hexc('ffd860'), .8); [s.fill(s.line([(X + a, 33), (X + b, 24)], 1), hexc('1c3024'), lit=False) for a, b in ((-6, -9), (7, 5))]; s.lamps.append((X, 46, 90, hexc('a8f0b8'), .5))
    [hand(s, X + a, b, 1.7, an) for a, b, an in ((-74, 84, -.5), (72, 86, .5), (-34, 92, -.16), (36, 92, .2))]; r = rnd(3606); [s.fill(s.poly([(a, b), (a + 6, b - 1), (a + 7, b + 3), (a + 1, b + 4)]), hexc(PAP) * .9, lit=False) for a, b in zip(r.uniform(6, W - 10, 32), r.uniform(6, 98, 32)) if abs(a - X) > 42]; return s

@boss
def owe_full():
    """장부의 쪽으로 된 장삼, 청동 저울 머리, 붓을 쥔 손 여섯. 발밑으로 흐르는 먹"""
    s = factory(3611, 14, 130, 282, .40, near=False, lit_=False); X = 206; s.fill(s.rect(130, 17, 282, 78), hexc('06050a'), lit=False); s.lamps += [(X, 26, 230, hexc('ffe8b0'), .55)]; r = rnd(3612); d0 = np.hypot((s.X - X) / 1.5, s.Y - 24); s.rgb += (np.clip(1 - d0 / 90, 0, 1) ** 2)[..., None] * hexc('d8b060') * .35
    s.fill(s.poly([(X - 30, 34), (X + 30, 34), (X + 112, H), (X - 112, H)]), hexc('8a8068'), lit=False)
    for j in range(9):                                                                       # 겹겹의 쪽
        y = 34 + j * 7.6; w = 26 + j * 10
        for a in np.arange(-w, w + 1, 12): t = a / w; q = r.uniform(.70, 1.0) * (1 - .22 * abs(t)); L = [(X + a - 7, y), (X + a + 7, y), (X + a * 1.1 + 8, y + 14 + r.uniform(0, 5)), (X + a * 1.1 - 7, y + 15 + r.uniform(0, 5))]; s.fill(s.poly(L), hexc(PAP) * q, lit=False); s.fill(s.line([L[1], L[2]], 1), hexc('6a6050'), .8, lit=False); [s.fill(s.line([(X + a - 4 + g * 3, y + 3), (X + a * 1.06 - 4 + g * 3, y + r.uniform(8, 13))], 1), hexc('3a3644'), .85, lit=False) for g in range(4)]
    s.fill(s.poly([(X - 4, 34), (X + 4, 34), (X + 9, H), (X - 9, H)]), hexc('2a2430'), lit=False); [s.fill(s.rect(X - 6, y, X + 6, y + 1.6), hexc('c8a040'), lit=False) for y in range(42, 100, 11)]; s.fill(s.poly([(X - 34, 38), (X - 12, 26), (X + 12, 26), (X + 34, 38), (X + 20, 44), (X - 20, 44)]), hexc('e8e0c8'), lit=False); s.fill(s.poly([(X - 34, 38), (X - 12, 26), (X, 26), (X, 44), (X - 20, 44)]), hexc('fffaec'), lit=False)
    # 저울 머리
    BR, BL, BD = '5c8a6c', '9cd0a8', '2c4a3a'; bar_(s, X - 3, 2, X + 3, 30, BR, lit=False); bar_(s, X - 3, 2, X - 1, 30, BL, lit=False); s.fill(ell(s, X, 16, 11, 10), hexc(BR), lit=False); s.fill(ell(s, X - 3, 13, 6, 6), hexc(BL), lit=False); s.fill(ell(s, X, 16, 7.4, 6.6), hexc('0a120e'), lit=False); s.glowfill(ell(s, X, 16, 3.4, 4.4), hexc(YEL), 1.1); s.fill(s.rect(X - .8, 12, X + .8, 20), hexc('0a120e'), lit=False); s.fill(s.line([(X - 46, 1), (X, 5), (X + 46, 9)], 3), hexc(BR), lit=False); s.fill(s.line([(X - 46, 0), (X, 4), (X + 46, 8)], 1), hexc(BL), lit=False)
    for d, yy in ((-1, 1), (1, 9)): [s.fill(s.line([(X + d * 46, yy), (X + d * 46 + a, yy + 20)], 1), hexc('c8b070'), lit=False) for a in (-12, 0, 12)]; s.fill(ell(s, X + d * 46, yy + 20, 15, 3), hexc(BL), lit=False); s.fill(ell(s, X + d * 46, yy + 22, 13, 4) & (s.Y > yy + 21), hexc(BR), lit=False)
    s.glowfill(s.disc(X - 46, 18, 3), hexc(YEL), 1.0); bar_(s, X + 40, 23, X + 52, 28, BD, lit=False); bar_(s, X + 41, 21, X + 51, 23, BR, lit=False)
    # 소매와 붓
    for i, (d, ex, ey, bx, by) in enumerate(((-1, 112, 24, 22, 30), (-1, 146, 50, 20, 24), (-1, 128, 78, 26, 18), (1, 112, 28, 22, 30), (1, 146, 54, 20, 24), (1, 128, 80, 26, 18))):
        y0 = 44 + (i % 3) * 13; mx, my = X + d * ex * .62, ey - 7 + (i % 3) * 2; x1, y1 = X + d * ex, ey; s.fill(s.poly([(X + d * 24, y0 - 8), (mx, my - 8), (x1 - d * 4, y1 - 5), (x1 - d * 2, y1 + 7), (mx, my + 15), (X + d * 28, y0 + 11)]), hexc('d8ceb0') * (1.0 - .09 * (i % 3)), lit=False); [s.fill(s.line([(X + d * (30 + g * 14), y0 - 4 + (my - y0) * g * .22), (x1 - d * (8 + g * 5), y1 - 3 + g * 2)], 1), hexc('5a5464'), .7, lit=False) for g in range(4)]; s.fill(s.line([(mx, my + 14), (x1 - d * 2, y1 + 6)], 1), hexc('6a6050'), lit=False)
        s.fill(s.line([(x1 - d * 5, y1 - 15), (x1 + d * bx * .5, y1 + by * .55)], 3), hexc('7a4a2c'), lit=False); s.fill(s.line([(x1 - d * 5, y1 - 15), (x1 - d * 3, y1 - 11)], 3), hexc('d8b050'), lit=False); s.fill(ell(s, x1, y1, 6, 5), hexc('e0bca0'), lit=False); [s.fill(s.rect(x1 - 5 + g * 2.8, y1 - 2, x1 - 4 + g * 2.8, y1 + 4), hexc('a87860'), lit=False) for g in range(4)]; tx, ty = x1 + d * bx * .5, y1 + by * .55; s.fill(s.poly([(tx - 4, ty - 2), (tx + 4, ty - 2), (tx + 4.6, ty + 5), (tx + d * 2, ty + 13), (tx - 4.6, ty + 5)]), hexc('0a0a12'), lit=False); s.fill(s.line([(tx - 2, ty), (tx - 2, ty + 5)], 1), hexc('4a4a66'), lit=False); [s.fill(s.disc(tx + d * 2, ty + 16 + g * 7, 1.6 - g * .4), hexc('0a0a12'), lit=False) for g in range(2)]
    # 허공에 그은 까만 줄
    for L in ([(22, 60), (60, 86), (120, 96), (196, 99)], [(388, 62), (350, 88), (292, 97), (216, 99)]): s.fill(s.line(L, 5), hexc('0a0a12'), .5, lit=False); s.fill(s.line(L, 3), hexc('0a0a12'), lit=False)
    n = s.noise(26, 5, 3, seed=3613); s.fill((s.Y > 95 + (n - .5) * 8), hexc('0a0a12'), .94, lit=False); s.fill((s.Y > 96 + (n - .5) * 8) & (s.noise(20, 2, 2, seed=3614) > .64), hexc('3a3a54'), lit=False); [s.fill(s.poly([(a, b), (a + 8, b - 2), (a + 9, b + 4), (a + 1, b + 6)]), hexc(PAP) * .95, lit=False) for a, b in zip(rnd(3615).uniform(4, W - 12, 18), rnd(3616).uniform(4, 90, 18)) if abs(a - X) > 70]; return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); B[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
