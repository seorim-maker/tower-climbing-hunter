# 본 게임 6챕터 전투 그림. 사용: python3 tools/pixel/bosses_main6.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
import scenes_main6 as M6
from scenes_main6 import fog, water, boat, rib, ironship, tentacle, bow_stage, hs, yuan, lin, baek, shade
B = {}
def boss(f): B[f.__name__] = f; return f

def spline(pts, step=1.4):
    P = [np.array(p, float) for p in pts]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; out = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1:i + 3]; n = max(4, int(np.hypot(*(c - b)) / step))
        for t in np.linspace(0, 1, n, endpoint=False): out.append(.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3))
    return out + [P[-2]]

def neck(s, pts, r0, r1, cols=('16343c', '2a5c64', '4a8a8e', '8cc8be'), belly='c4d4b4', side=1, shells=True, seed=1, dim=1.0):
    """해룡의 목: 굵기가 변하는 관. 등은 어둡고 배는 밝은 마디, 비늘 줄, 달라붙은 조개"""
    path = spline(pts); n = len(path); r = rnd(seed); T_ = np.full((H, W), -1.0); U = np.zeros((H, W)); m = np.zeros((H, W), bool)
    for i, p in enumerate(path):
        q = r0 + (r1 - r0) * i / n; a = path[min(i + 1, n - 1)] - path[max(i - 1, 0)]; a = a / (np.hypot(*a) + 1e-6); nx, ny = -a[1], a[0]
        dx, dy = s.X - p[0], s.Y - p[1]; d = dx * dx + dy * dy < q * q; u = (dx * nx + dy * ny) / q; along = dx * a[0] + dy * a[1]; near = d & (np.abs(along) < 1.6)
        m |= d; T_ = np.where(near, i * 1.4 + along, T_); U = np.where(near, u, U)
    U = U * side; C = lambda h: hexc(h) * dim
    s.fill(m, C(cols[1])); s.fill(m & (U < -.55), C(cols[0])); s.fill(m & (U > -.1) & (U < .34), C(cols[2]))
    row = np.floor(T_ / 4.2); off = (T_ % 4.2); s.fill(m & (np.abs(off - 1.2 - np.abs(((U * 3.2 + row * .5) % 1) - .5) * 3.2) < .62) & (U < .36), C(cols[0]), .72)   # 비늘
    s.fill(m & (np.abs(off - 2.6 - np.abs(((U * 3.2 + row * .5) % 1) - .5) * 3.2) < .5) & (U > -.35) & (U < .36), C(cols[3]), .55)
    s.fill(m & (U >= .36), C(belly)); s.fill(m & (U >= .36) & (T_ % 5.2 < 1.3), C('7e9484')); s.fill(m & (U > .82), C('8aa090'))
    if shells:
        for k in range(int(n * 1.4 / 11)):
            i = int(r.uniform(.02, .97) * n); p = path[i]; q = r0 + (r1 - r0) * i / n; a = path[min(i + 1, n - 1)] - path[max(i - 1, 0)]; a = a / (np.hypot(*a) + 1e-6); u = r.uniform(-.85, .15) * side; shell(s, p[0] - a[1] * q * u, p[1] + a[0] * q * u, r.uniform(1.6, 2.9), ['f2e6d2', 'eab08c', 'd8c4dc', 'f6d8b0'][k % 4], dim)
    return m

def shell(s, x, y, q, col, dim=1.0):
    m = ((s.X - x) ** 2 + ((s.Y - y) * 1.15) ** 2 < q * q); s.fill(m, hexc(col) * dim); s.fill(m & (((s.X - x) * 1.3).astype(int) % 2 == 0) & (s.Y < y + q * .5), hexc(col) * .72 * dim); s.fill(m & (s.Y > y + q * .45), hexc(col) * .55 * dim)

@boss
def long_neck():
    """목이 긴 해룡: 고리 한가운데가 불룩 솟고, 끝없는 목이 안개 위로 사라졌다가 내려와 밧줄을 문다"""
    s = Scene('fogn', 801); s.t = dict(s.t, amb=max(.62, s.t['amb'])); s.sky(horizon=38, cloud_y=(6, 20)); water(s, 42, H, 801, .5); fog(s, 36, 7, .6, 802); fog(s, 44, 4, .55, 803)
    for i, (x, y, h_) in enumerate(((228, 56, 'b8443a'), (268, 54, '2f6a9a'), (352, 55, '3a7a5a'), (394, 58, 'b8443a'))): boat(s, x, y, .82, 1 if i % 2 else -1, h_, people=2, seed=30 + i, hz=.22)
    fog(s, 56, 4, .4, 804)
    # 솟는 목: 물에서 안개 위로
    c = (318, 84); s.fill(((s.X - c[0]) / 62) ** 2 + ((s.Y - c[1] - 4) / 15) ** 2 < 1, hexc('24525c')); s.fill((((s.X - c[0]) / 62) ** 2 + ((s.Y - c[1] - 4) / 15) ** 2 < 1) & (s.noise(12, 2, 3, seed=805) > .52), hexc('3f7c84'))
    neck(s, [(316, 92), (330, 66), (322, 40), (300, 20), (296, -12)], 11, 8.4, side=-1, seed=806, dim=.86)
    for i in range(5): s.fill(np.abs(((s.X - c[0]) / (18 + i * 11)) ** 2 + ((s.Y - c[1] - 5) / (4.4 + i * 2.8)) ** 2 - 1) < .16 - i * .018, hexc('dff4ec'), .95 - i * .15, lit=False)
    r = rnd(807)
    for _ in range(80): x = c[0] + r.normal(0, 15); s.fill(s.disc(x, 87 - abs(r.normal(0, 7)), r.uniform(.6, 1.8)), hexc('eafaf4'), .8, lit=False)
    for _ in range(26): x = 314 + r.normal(6, 9); y = r.uniform(24, 80); s.fill(s.rect(x, y, x + 1, y + r.uniform(3, 9)), hexc('c4ece4'), .6, lit=False)
    fog(s, 10, 9, .85, 808); fog(s, 3, 6, .9, 809)
    # 내려오는 목과 머리
    neck(s, [(252, -14), (258, 6), (246, 24), (222, 31), (196, 34)], 9.5, 13.5, side=-1, seed=810)
    cx, cy = 184, 36; f, d = np.array((-.93, .36)), np.array((.36, .93)); P = lambda pts, k=1.12: s.poly([(cx + (a * f[0] + b * d[0]) * k, cy + (a * f[1] + b * d[1]) * k) for a, b in pts]); Q = lambda a, b, k=1.12: (cx + (a * f[0] + b * d[0]) * k, cy + (a * f[1] + b * d[1]) * k)
    # 산호 뿔과 지느러미 갈기
    for i, (a, b) in enumerate(((-16, -2), (-14, 4), (-13, 10), (-10, 15), (-5, 19))): tip = Q(a - 17 + i * 3.4, b - 7 + i * 5.4); p0, p1 = Q(a + 3, b - 5), Q(a + 5, b + 3); s.fill(s.poly([p0, tip, p1]), hexc(['2a5c64', '3a7278'][i % 2])); s.fill(s.line([Q(a + 4, b - 1), tip], 1), hexc('8cc8be'), .9)
    for sg, col in ((1, '8a4030'), (0, 'e8824a')):
        o = Q(-4 + sg * 7, -13 - sg); 
        for br in ([(0, 0), (-12, -7), (-26, -8), (-40, -15)], [(-12, -7), (-17, -17), (-26, -23)], [(-26, -8), (-34, -5), (-42, -5)], [(-5, -3), (-6, -13), (-11, -19)]): s.fill(s.line([(o[0] - a * f[0] * -1.0, o[1] + b * .72 - a * .05) for a, b in br], 3 if br[0] == (0, 0) else 2), hexc(col))
    s.fill(P([(-14, 8), (4, 9), (26, 18), (44, 22), (50, 18), (46, 25), (24, 25), (2, 19), (-12, 16)]), hexc('2a5c64')); s.fill(P([(4, 9), (26, 18), (44, 22), (50, 18), (48, 15.6), (28, 11), (8, 5)]), hexc('3a1420')); s.fill(P([(2, 19), (24, 25), (46, 25), (44, 28), (22, 28.6), (0, 22)]), hexc('c4d4b4'))   # 아래턱
    s.fill(P([(6, 7), (30, 13), (44, 18), (40, 20), (24, 16), (6, 11)]), hexc('b84a52'))   # 혀
    s.fill(P([(-18, -9), (-10, -14), (2, -17), (13, -14), (24, -9), (38, -9), (48, -12), (56, -7), (58, 0), (54, 5), (40, 7), (24, 7), (8, 8), (-6, 12), (-18, 12)]), hexc('2a5c64'))   # 위턱
    s.fill(P([(-16, -8), (-8, -13), (2, -16), (13, -13), (24, -8), (38, -8), (48, -11), (55, -7), (40, -4), (22, -3), (6, -8), (-8, -4), (-16, -2)]), hexc('4a8a8e')); s.fill(P([(-6, -13), (2, -16), (13, -13), (24, -8.4), (38, -8.4), (48, -11), (52, -9), (38, -6), (22, -6), (8, -11)]), hexc('8cc8be')); s.fill(P([(54, 5), (40, 7), (24, 7), (8, 8), (8, 5.4), (26, 4), (42, 3.6), (57, 1)]), hexc('16343c'))
    s.fill(P([(0, -6), (8, -11), (20, -6), (16, -1), (6, 0)]), hexc('0e2028')); e = Q(10, -5); s.glowfill(P([(4, -4.6), (9, -8.4), (16.4, -5), (12, -2), (7, -2)]), hexc('ffd86a'), 1.3); s.fill(s.line([Q(10.6, -7.6), Q(9.8, -2.4)], 2), hexc('1a1008'), lit=False); s.lamps.append((e[0], e[1], 46, hexc('ffcf60'), .8)); s.fill(P([(-2, -8), (8, -14.4), (22, -8.4), (20, -6.4), (8, -11.4), (0, -6)]), hexc('16343c'))   # 눈두덩
    s.fill(s.disc(*Q(50, -7.6), 1.8), hexc('0e2028'))
    for i in range(9):   # 이빨
        a = 14 + i * 4.8; s.fill(P([(a, 5.6), (a + 3.2, 5.4), (a + 1.4, 11.6 - abs(i - 7) * .3)]), hexc('f4ecd4'))
        if i < 8: s.fill(P([(a + 3, 15.4 + i * .8), (a + 6, 16.2 + i * .8), (a + 4.8, 10.6 + i * .8)]), hexc('e0d8bc'))
    for a, b, q, c_ in ((-9, -8, 3.4, 'f2e6d2'), (-3, -13, 2.8, 'eab08c'), (-12, 0, 3.6, 'd8c4dc'), (-6, 5, 3.0, 'f6d8b0'), (26, -6, 2.2, 'f2e6d2'), (31, -3, 1.8, 'eab08c'), (2, 4, 2.4, 'f2e6d2'), (-14, 6, 2.6, 'eab08c')): shell(s, *Q(a, b), q, c_)
    for pts in ([(52, -4), (66, -12), (72, 4), (84, 6)], [(48, 3), (58, 16), (52, 30), (60, 40)]): s.fill(s.line([tuple(p) for p in spline([Q(a, b) for a, b in pts], 2)], 1), hexc('bfe6dc'), lit=False)   # 수염
    # 팽팽한 밧줄: 구조정 – 이빨 – 매달린 배들
    bt = Q(40, 11); rope = [(66, 78), (96, 71), bt]; s.fill(s.line(rope, 2), hexc('e8d4a8'), lit=False); s.fill(s.line([bt, (176, 74), (222, 79), (262, 80)], 2) , hexc('e8d4a8'), lit=False); s.fill(s.line([(rope[0][0], rope[0][1] + 1.6), (96, 72.6), (bt[0], bt[1] + 1.6)], 1), hexc('9a7a50'), lit=False)
    for _ in range(18): s.fill(s.disc(bt[0] + r.normal(0, 7), bt[1] + r.normal(2, 5), .8), hexc('fff0c8'), lit=False)
    for _ in range(40): x = r.uniform(110, 200); s.fill(s.rect(x, 62 + r.uniform(0, 26), x + 1, 66 + r.uniform(0, 26)), hexc('c4ece4'), .5, lit=False)
    for i, (x, y, h_, dd) in enumerate(((236, 86, '2f6a9a', -1), (384, 90, 'b8443a', -1))): boat(s, x, y, 1.3, dd, h_, people=3, seed=40 + i)
    s.fill(s.line([(254, 80), (300, 92), (362, 83)], 1), hexc('e8d4a8'), lit=False)
    fog(s, 72, 3, .28, 811); fog(s, 4, 8, .75, 812); fog(s, 0, 5, .9, 813)
    rib(s, 52, 86, 1.55, 1, crew=(lambda x, y: hs(s, x, y, 2.0, arm='out'), lambda x, y: yuan(s, x, y, 2.0)), n=0); rib(s, 116, 99, 1.5, 1, crew=(lambda x, y: fig(s, x, y, 2.0, **HAN), lambda x, y: fig(s, x, y, 2.0, **TAE, sword=True, arm='out')), n=0)
    return s

GL = ['01110 10001 11111 10001 11111', '11111 10101 11111 00100 11111', '11111 00100 11111 10001 11111', '10101 11111 10101 11111 00100', '11111 10001 10101 10001 11111', '00100 11111 01010 11111 10001']
def glyph(s, x, y, i, k=1.6, col='bff4e6', p=.7):
    m = np.zeros((H, W), bool)
    for gy, row in enumerate(GL[i % 6].split()):
        for gx, c in enumerate(row):
            if c == '1': m |= s.rect(x + gx * k, y + gy * k, x + gx * k + k, y + gy * k + k)
    s.glowfill(m, hexc(col), p)

@boss
def fog_general():
    """안개의 장군: 선을 긋고 돌아선 해군 외투, 여덟 다리가 돛대와 굴뚝을 붙든다. 한쪽 다리에는 톱니, 한쪽에는 글씨"""
    s = Scene('inner', 821); s.t = dict(s.t, sky=[(0, '4f6c70'), (22, '86a4a2'), (46, 'd8e2d2'), (70, 'a8bcb6'), (102, '5a7476')], glow=(206, 40, 'f4f0d8', .5), amb=.86); s.sky(horizon=58, clouds=False)
    for i, (y, h, k) in enumerate(((8, 8, .6), (24, 7, .5), (42, 6, .55))): fog(s, y, h, k, 822 + i)
    # 배의 뒤쪽: 굴뚝 둘, 돛대 둘, 포탑 (안개에 옅게)
    far = lambda m, c, k=1.0: s.fill(m, hexc(c), k)
    for x in (120, 292): far(s.poly([(x - 13, 70), (x - 11, 8), (x + 11, 8), (x + 13, 70)]), '4c6468'); far(s.poly([(x + 3, 70), (x + 3, 8), (x + 11, 8), (x + 13, 70)]), '3c5257'); far(s.rect(x - 13, 5, x + 13, 13), '22343a'); far(s.rect(x - 12, 24, x + 12, 26), '6c8486')
    for x in (62, 350): far(s.rect(x - 2, 0, x + 2, 76), '3a4c50'); far(s.rect(x - 26, 20, x + 26, 22), '3a4c50'); far(s.line([(x, 2), (x - 44, 74)], 1) | s.line([(x, 2), (x + 44, 74)], 1), '5a6e70')
    fog(s, 62, 6, .5, 826)
    # 기운 갑판
    s.fill(s.poly([(0, 66), (W, 76), (W, H), (0, H)]), hexc('6c7c7a')); s.fill(s.poly([(0, 66), (W, 76), (W, 78), (0, 68)]), hexc('a8b8b2')); [s.fill(s.line([(206 + (i - 8) * 16, 70 + (i - 8) * .4), (206 + (i - 8) * 44, H)]), hexc('53625f'), .8) for i in range(17)]
    for x in range(8, 410, 24): s.fill(s.rect(x, 56 + x * .0244, x + 1, 68 + x * .0244), hexc('43565a'))
    s.fill(s.line([(0, 57), (W, 67)], 1) | s.line([(0, 62), (W, 72)], 1), hexc('43565a')); s.fill((s.Y > 72) & (s.noise(14, 2, 3, seed=827) > .6), hexc('9cb4b0'), .5)
    # 뒤쪽 다리 넷: 굴뚝과 돛대를 감는다
    tc = ('3c6c74', '487c82')
    for i, p_ in enumerate(([(190, 78), (158, 62), (134, 44), (104, 40), (108, 28), (134, 26), (138, 16), (116, 8)], [(222, 78), (252, 62), (276, 46), (308, 42), (304, 30), (278, 27), (276, 16), (298, 8)], [(184, 80), (140, 70), (92, 62), (56, 56), (52, 44), (70, 38), (66, 26), (50, 16)], [(228, 80), (276, 70), (324, 64), (358, 58), (362, 46), (342, 40), (346, 28), (366, 18)])): tentacle(s, p_, 6.6, 1.4, tc[i % 2])
    # 장군
    x, y = 206, 88; q = 5.6; coat, dk, lt = '22323e', '16222c', '3a5060'
    s.fill(s.poly([(x - 21, y), (x - 17, 50), (x - 24, 47), (x - 17, 40), (x + 17, 40), (x + 24, 47), (x + 17, 50), (x + 21, y)]), hexc(coat)); s.fill(s.poly([(x + 3, y), (x + 3, 42), (x + 17, 40), (x + 24, 47), (x + 17, 50), (x + 21, y)]), hexc(dk)); s.fill(s.poly([(x - 17, 40), (x - 24, 47), (x - 20, 48), (x - 13, 42)]), hexc(lt))
    s.fill(s.poly([(x - 8, 40), (x, 54), (x + 8, 40)]), hexc('dfe6dc')); s.fill(s.poly([(x - 2, 42), (x + 2, 42), (x + 1.4, 53), (x, 56), (x - 1.4, 53)]), hexc('10181e')); s.fill(s.poly([(x - 9, 39), (x, 56), (x - 4, 58), (x - 14, 41)]) | s.poly([(x + 9, 39), (x, 56), (x + 4, 58), (x + 14, 41)]), hexc(lt)); s.fill(s.line([(x, 57), (x, y)], 1), hexc('0e161c'))
    for sg in (-1, 1):  # 견장과 술
        s.fill(s.poly([(x + sg * 11, 39), (x + sg * 25, 43), (x + sg * 25, 47), (x + sg * 11, 43)]), hexc('d8b050')); s.fill(s.poly([(x + sg * 11, 39), (x + sg * 25, 43), (x + sg * 25, 44.4), (x + sg * 11, 40.4)]), hexc('f8e09a')); [s.fill(s.rect(x + sg * (17 + j * 2.4) - .5, 46, x + sg * (17 + j * 2.4) + .8, 51 - j % 2), hexc('b88a34')) for j in range(4)]
    for j in range(4): s.fill(s.disc(x - 7, 61 + j * 6, 1.4) | s.disc(x + 7, 61 + j * 6, 1.4), hexc('e8c468'))
    s.fill(s.rect(x - 19, 76, x + 20, 80), hexc('6a4a2a')); s.fill(s.rect(x - 4, 75, x + 4, 81), hexc('d8b050')); s.fill(s.rect(x - 2, 76.6, x + 2, 79.4), hexc('6a4a2a'))
    # 얼굴: 모자챙 그늘 밑의 사람의 눈, 흰 수염
    s.fill(s.rect(x - 9, 22, x + 9, 34) | s.poly([(x - 9, 34), (x + 9, 34), (x + 5, 40), (x - 5, 40)]), hexc('b8c4b6')); s.fill(s.rect(x + 3, 22, x + 9, 34), hexc('94a498')); s.fill(s.rect(x - 9, 22, x + 9, 27), hexc('43565a')); s.fill(s.rect(x - 11, 24, x - 8, 34) | s.rect(x + 8, 24, x + 11, 34), hexc('dfe8e0'))
    for sg in (-1, 1): s.fill(s.rect(x + sg * 4.4 - 2.6, 26, x + sg * 4.4 + 2.6, 29.4), hexc('f8fff6'), lit=False); s.fill(s.rect(x + sg * 4.4 - .9 - .3, 26, x + sg * 4.4 + 1.1, 29.4), hexc('2a6a70'), lit=False); s.fill(s.poly([(x + sg * 1.6, 25.6), (x + sg * 8, 23.6), (x + sg * 8, 25.4), (x + sg * 1.6, 27)]), hexc('eef4ea')); s.lamps.append((x + sg * 4.4, 27, 16, hexc('c8fff0'), .5))
    s.fill(s.rect(x - 1, 29, x + 1.6, 32), hexc('94a498')); s.fill(s.poly([(x - 7, 34), (x, 31.6), (x + 7, 34), (x + 9, 39), (x + 4, 46), (x, 49), (x - 4, 46), (x - 9, 39)]), hexc('eef4ea')); s.fill(s.poly([(x + 1, 33), (x + 7, 34), (x + 9, 39), (x + 4, 46), (x + 1, 48)]), hexc('c4d2c8')); s.fill(s.rect(x - 3, 35.6, x + 3, 36.8), hexc('5a6a66')); [s.fill(s.line([(x + a, 38), (x + a * .6, 45)]), hexc('a4b4aa')) for a in (-5, -2, 3, 6)]
    # 모자
    s.fill(s.poly([(x - 14, 19), (x - 16, 8), (x - 8, 4), (x + 8, 4), (x + 16, 8), (x + 14, 19)]), hexc('eef2ea')); s.fill(s.poly([(x + 3, 19), (x + 4, 4), (x + 8, 4), (x + 16, 8), (x + 14, 19)]), hexc('c2ccc4')); s.fill(s.rect(x - 13, 15, x + 13, 20), hexc('16222c')); s.fill(s.rect(x - 13, 18.4, x + 13, 19.8), hexc('d8b050')); s.fill(s.poly([(x - 15, 20), (x + 15, 20), (x + 12, 24), (x - 12, 24)]), hexc('0e161c')); s.fill(s.poly([(x - 15, 20), (x + 15, 20), (x + 14.6, 21), (x - 14.6, 21)]), hexc('5a7078'))
    s.fill(s.disc(x, 13, 4), hexc('d8b050')); s.fill(s.disc(x, 13, 2.2), hexc('9a2a2a')); s.fill(s.rect(x - 7, 12.4, x - 3, 13.8) | s.rect(x + 3, 12.4, x + 7, 13.8), hexc('d8b050'))
    # 칼 든 팔 (왼쪽 앞으로), 갑판에 그은 선
    s.fill(s.poly([(x - 21, 46), (x - 14, 52), (x - 40, 66), (x - 45, 60)]), hexc(lt)); s.fill(s.poly([(x - 14, 52), (x - 40, 66), (x - 43, 63), (x - 18, 49)]), hexc(coat)); s.fill(s.poly([(x - 40, 58), (x - 37, 66), (x - 41, 68), (x - 45, 60)]), hexc('d8b050')); s.fill(s.disc(x - 46, 65, 4), hexc('eef2ea'))
    s.fill(s.line([(x - 52, 58), (x - 40, 73)], 3), hexc('d8b050')); s.fill(s.poly([(x - 48, 63), (x - 45, 67), (x - 118, 96), (x - 126, 98)]), hexc('f8fff8'), lit=False); s.fill(s.poly([(x - 46, 66), (x - 45, 67.4), (x - 118, 97), (x - 126, 98)]), hexc('8ab4b4'), lit=False); s.lamps.append((x - 90, 84, 40, hexc('e8fff4'), .5))
    s.fill(s.poly([(76, 97), (330, 92), (330, 94.6), (76, 101)]), hexc('ffffff'), lit=False); s.fill((np.abs(s.Y - 98 + (s.X - 76) * .02) < 4) & (s.X > 70) & (s.X < 336) & (s.noise(3, 2, 1, seed=828) > .66), hexc('ffffff'), .8, lit=False)
    s.fill(s.poly([(x + 16, 46), (x + 24, 48), (x + 29, 70), (x + 21, 72)]), hexc(dk)); s.fill(s.rect(x + 21, 68, x + 29, 72), hexc('d8b050')); s.fill(s.disc(x + 26, 75, 3.8), hexc('dfe6dc'))
    # 앞쪽 다리 넷: 왼쪽에는 톱니와 구리 고리, 오른쪽에는 글씨
    A = [(196, 86), (160, 82), (132, 90), (100, 84), (74, 88), (50, 78), (30, 84)]; A2 = [(192, 88), (150, 92), (112, 80), (84, 70), (92, 58), (110, 62)]; E = [(216, 86), (252, 82), (284, 90), (318, 82), (350, 88), (380, 78), (402, 84)]; E2 = [(220, 88), (262, 92), (302, 78), (330, 70), (324, 56), (306, 60)]
    for p_, c_ in ((A2, tc[0]), (E2, tc[1]), (A, tc[1]), (E, tc[0])): tentacle(s, p_, 8.4, 1.6, c_)
    for pth in (A, A2):
        P_ = spline(pth); 
        for j in range(18, len(P_) - 24, 15): px, py = P_[j]; k = 4.4 * (1 - j / len(P_)) + 1.2; s.fill(np.abs(np.hypot(s.X - px, s.Y - py) - k) < .7, hexc('d8a050'), lit=False); [s.fill(s.rect(px + np.cos(a) * (k + 1) - .5, py + np.sin(a) * (k + 1) - .5, px + np.cos(a) * (k + 1) + .7, py + np.sin(a) * (k + 1) + .7), hexc('d8a050'), lit=False) for a in np.linspace(0, 2 * np.pi, 6, endpoint=False)]
    for pth in (E, E2):
        P_ = spline(pth)
        for j in range(16, len(P_) - 26, 16): px, py = P_[j]; glyph(s, px - 3, py - 3, j // 16, 1.25, 'c8fff0', .5)
    for i, (gx, gy, k) in enumerate(((244, 22, 2.0), (262, 40, 1.6), (322, 16, 1.8), (382, 30, 2.0), (336, 46, 1.4), (392, 56, 1.5), (246, 54, 1.3))): glyph(s, gx, gy, i, k, 'e8fff4', .5)
    fog(s, 92, 4, .22, 829); fig(s, 24, 100, 2.6, **TAE, sword=True, arm='out'); fig(s, 54, 101, 2.7, **HAN)
    baek(s, 354, 101, 2.6); yuan(s, 382, 100, 2.4, -1.0); return s

@boss
def gate_frost():
    """북악 순환로 게이트: 벚꽃길에 눈을 뿌리는 내복 바람의 도깨비, 목도리 일곱 개"""
    s = Scene('inner', 841); s.t = dict(s.t, sky=[(0, '5a7ab4'), (24, '90b0d8'), (50, 'd4e4f2'), (70, 'eef4f8'), (102, 'c4d6e8')], glow=(206, 34, 'fff0f4', .5), amb=.96); s.sky(horizon=60, clouds=False); r = rnd(842); cx = 206
    s.fill(s.poly([(0, 62), (0, 40), (48, 26), (104, 44), (150, 30), (206, 42), (262, 24), (318, 42), (368, 28), (W, 44), (W, 62)]), hexc('8ea6c8')); s.fill(s.poly([(48, 26), (62, 32), (50, 34), (36, 31)]) | s.poly([(262, 24), (278, 30), (264, 33), (248, 29)]) | s.poly([(368, 28), (382, 34), (368, 36), (356, 32)]), hexc('f4f8fc'))
    s.fill(s.poly([(0, 58), (W, 56), (W, H), (0, H)]), hexc('dce8f4')); s.fill(s.poly([(150, 57), (262, 57), (372, H), (40, H)]), hexc('eef4fa')); s.fill((s.Y > 60) & (s.noise(16, 3, 3, seed=843) > .6), hexc('b8cce2'), .6)
    for x in range(4, 412, 34): s.fill(s.rect(x, 52, x + 3, 61), hexc('6a7484')); s.fill(s.rect(x - 1, 50, x + 4, 52), hexc('f8fbff'))
    s.fill(s.rect(0, 55, 150, 57) | s.rect(262, 55, W, 57), hexc('8892a2'))
    def tree(x, y, k, seed):
        q = rnd(seed); s.fill(s.poly([(x - 4 * k, y), (x - 2 * k, y - 22 * k), (x + 2 * k, y - 22 * k), (x + 4.6 * k, y)]), hexc('5a4048')); s.fill(s.poly([(x + .5 * k, y), (x + .5 * k, y - 22 * k), (x + 2 * k, y - 22 * k), (x + 4.6 * k, y)]), hexc('40303a'))
        for a, l in ((-2.7, 24), (-2.1, 22), (-1.2, 21), (-.5, 25)): s.fill(s.line([(x, y - 18 * k), (x + np.cos(a) * l * k, y - 18 * k + np.sin(a) * l * .8 * k)], max(2, int(2 * k))), hexc('5a4048'))
        for i in range(46): a, d = q.uniform(0, 6.28), q.uniform(0, 1) ** .55; px, py = x + np.cos(a) * d * 27 * k, y - 29 * k + np.sin(a) * d * 14 * k; s.fill(s.disc(px, py, q.uniform(2.2, 4.4) * k), hexc(['f4a8c8', 'f8c4da', 'e48cb4'][i % 3]))
        for i in range(17): a, d = q.uniform(3.3, 6.1), q.uniform(.4, 1); px, py = x + np.cos(a) * d * 26 * k, y - 32 * k + np.sin(a) * d * 13 * k; s.fill((((s.X - px) / (6 * k)) ** 2 + ((s.Y - py) / (2 * k)) ** 2) < 1, hexc('fafdff'))
    for a in ((22, 74, 1.0, 1), (92, 68, .8, 2), (322, 68, .8, 3), (392, 74, 1.05, 4)): tree(*a)
    # 얼어붙은 붕어빵 수레 (왼쪽), 눈에 묻힌 가로등 난로 (오른쪽)
    x, y = 70, 92; s.fill(s.rect(x - 19, y - 17, x + 19, y - 4), hexc('c85a3a')); s.fill(s.rect(x - 19, y - 17, x + 19, y - 14), hexc('e8d8b8')); s.fill(s.rect(x - 17, y - 33, x - 15, y - 17) | s.rect(x + 15, y - 33, x + 17, y - 17), hexc('7a5a40'))
    for i in range(6): s.fill(s.rect(x - 22 + i * 7.4, y - 38, x - 14.6 + i * 7.4, y - 31), hexc(['f2f2ea', 'd84a3a'][i % 2]))
    s.fill(s.poly([(x - 24, y - 37), (x - 18, y - 42), (x + 18, y - 42), (x + 24, y - 37)]), hexc('fafdff')); [s.fill(s.poly([(x - 20 + i * 6, y - 31), (x - 16 + i * 6, y - 31), (x - 18 + i * 6, y - 25 - i % 3 * 2)]), hexc('c4e8fc')) for i in range(7)]
    s.fill(s.disc(x - 11, y - 2, 5) | s.disc(x + 11, y - 2, 5), hexc('3a3440')); s.fill(s.disc(x - 11, y - 2, 2) | s.disc(x + 11, y - 2, 2), hexc('a8b4c4'))
    for i in range(3): bx, by = x - 11 + i * 10, y - 20; s.fill((((s.X - bx) / 4) ** 2 + ((s.Y - by) / 2.4) ** 2) < 1, hexc('d89a4a')); s.fill(s.poly([(bx + 3, by), (bx + 6.4, by - 2.4), (bx + 6.4, by + 2.4)]), hexc('b87a34'))
    s.fill(s.poly([(x - 23, y - 3), (x - 25, y - 22), (x - 14, y - 27), (x + 2, y - 23), (x + 14, y - 28), (x + 24, y - 20), (x + 23, y - 3)]), hexc('a8dcf8'), .38); s.fill(s.line([(x - 18, y - 21), (x - 10, y - 8)], 1) | s.line([(x + 5, y - 21), (x + 14, y - 7)], 1), hexc('ffffff'), .9)
    s.fill((((s.X - x) / 32) ** 2 + ((s.Y - y - 3) / 5) ** 2) < 1, hexc('f8fbff'))
    x, y = 346, 92; s.fill(s.rect(x - 1.6, y - 46, x + 1.6, y - 4), hexc('4a5464')); s.fill(s.poly([(x - 7, y - 45), (x - 5, y - 54), (x + 5, y - 54), (x + 7, y - 45)]), hexc('c8d8e4')); s.fill(s.poly([(x - 9, y - 54), (x, y - 61), (x + 9, y - 54)]), hexc('fafdff')); s.fill(s.rect(x + 7, y - 21, x + 23, y - 3), hexc('54606e')); s.fill(s.rect(x + 9, y - 17, x + 21, y - 8), hexc('2e3642')); [s.fill(s.rect(x + 9, y - 16 + i * 3, x + 21, y - 15 + i * 3), hexc('8a96a6')) for i in range(3)]
    s.fill(s.poly([(x + 4, y - 3), (x + 5, y - 22), (x + 14, y - 27), (x + 26, y - 21), (x + 26, y - 3)]), hexc('a8dcf8'), .4); s.fill(s.line([(x + 8, y - 20), (x + 14, y - 7)], 1), hexc('ffffff'), .9); s.fill((((s.X - x - 8) / 26) ** 2 + ((s.Y - y - 3) / 5) ** 2) < 1, hexc('f8fbff'))
    # 숨: 입에서 나오는 눈보라 (왼쪽 아래로)
    for i in range(150): t_ = r.uniform(0, 1); px = cx - 16 - t_ * 78; py = 36 + t_ * 34 + r.normal(0, 1) * (1.5 + t_ * 9); s.fill(s.rect(px, py, px + 1 + (r.random() < .5), py + 1 + (r.random() < .3)), hexc('ffffff'), .95, lit=False)
    s.fill(s.poly([(cx - 13, 34), (cx - 98, 58), (cx - 88, 84), (cx - 12, 39)]), hexc('e8f6ff'), .34, lit=False)
    # 도깨비: 푸른 살, 빨간 내복, 뿔 하나, 맨발
    red, rd, sk, sd = 'd8382e', 'a4262a', '6a9ccc', '4a78ac'; y = 95
    s.fill(s.poly([(cx - 20, y - 2), (cx - 21, y - 26), (cx - 1, y - 28), (cx - 5, y - 2)]) | s.poly([(cx + 6, y - 2), (cx + 1, y - 28), (cx + 21, y - 26), (cx + 21, y - 2)]), hexc(red)); s.fill(s.poly([(cx + 14, y - 2), (cx + 13, y - 27), (cx + 21, y - 26), (cx + 21, y - 2)]) | s.poly([(cx - 9, y - 2), (cx - 5, y - 26), (cx - 1, y - 28), (cx - 5, y - 2)]), hexc(rd))
    s.fill(s.rect(cx - 21, y - 5, cx - 4, y - 2) | s.rect(cx + 5, y - 5, cx + 22, y - 2), hexc('f4e8dc')); s.fill((((s.X - cx + 14) / 11) ** 2 + ((s.Y - y) / 4) ** 2 < 1) | (((s.X - cx - 15) / 11) ** 2 + ((s.Y - y) / 4) ** 2 < 1), hexc(sk)); [s.fill(s.disc(cx + b + i * 3.4, y + 1, 1.5), hexc('9cc4e4')) for b in (-23, 14) for i in range(4)]
    s.fill(s.poly([(cx - 24, y - 24), (cx - 31, y - 44), (cx - 24, y - 56), (cx + 24, y - 56), (cx + 31, y - 44), (cx + 24, y - 24)]), hexc(red)); s.fill(s.poly([(cx + 10, y - 24), (cx + 15, y - 56), (cx + 24, y - 56), (cx + 31, y - 44), (cx + 24, y - 24)]), hexc(rd)); s.fill((((s.X - cx) / 20) ** 2 + ((s.Y - y + 33) / 11) ** 2) < 1, hexc('e44c3c'))
    s.fill(s.line([(cx, y - 54), (cx, y - 24)], 1), hexc('7a1c22')); [s.fill(s.disc(cx + 3, y - 46 + i * 7, 1.3), hexc('f8f0e0')) for i in range(4)]; s.fill(s.rect(cx - 22, y - 26, cx + 22, y - 24), hexc('7a1c22'))
    # 팔: 왼팔은 허리에, 오른팔은 당근을 들고
    s.fill(s.poly([(cx - 28, y - 53), (cx - 44, y - 38), (cx - 38, y - 33), (cx - 23, y - 44)]) | s.poly([(cx - 44, y - 39), (cx - 24, y - 26), (cx - 27, y - 22), (cx - 45, y - 33)]), hexc(red)); s.fill(s.disc(cx - 23, y - 25, 4), hexc(sk))
    # 머리
    hy = y - 68; s.fill(s.disc(cx - 18, hy + 1, 5) | s.disc(cx + 18, hy + 1, 5), hexc(sd)); s.fill((((s.X - cx) / 18) ** 2 + ((s.Y - hy) / 15) ** 2) < 1, hexc(sk)); s.fill(((((s.X - cx) / 18) ** 2 + ((s.Y - hy) / 15) ** 2) < 1) & (s.X > cx + 9), hexc(sd))
    [s.fill(s.poly([(cx + a - 5, hy - 8), (cx + a + 5, hy - 8), (cx + a + (a > 0) * 5 - 2, hy - 19 + abs(a) * .3)]), hexc('f4f8fc')) for a in (-14, -8, 8, 14)]; s.fill(s.poly([(cx - 5, hy - 11), (cx + 5, hy - 11), (cx + 2, hy - 25)]), hexc('f0d890')); s.fill(s.poly([(cx + 1, hy - 11), (cx + 5, hy - 11), (cx + 2, hy - 25)]), hexc('c8a050')); s.fill(s.line([(cx - 4, hy - 15), (cx + 4, hy - 16)], 1), hexc('a47c38'))
    for sg in (-1, 1): ex = cx + sg * 7; s.fill(s.disc(ex, hy - 1, 3.8), hexc('ffffff'), lit=False); s.fill(s.disc(ex - 1.2, hy, 1.7), hexc('20242e'), lit=False); s.fill(s.line([(ex - sg * 4, hy - 4), (ex + sg * 4, hy - 7)], 2), hexc('f4f8fc'))
    s.fill(s.disc(cx, hy + 4, 2.6), hexc('e88a8a')); s.fill((((s.X - cx + 7) / 5) ** 2 + ((s.Y - hy - 9) / 3.2) ** 2) < 1, hexc('2a2030')); s.fill(s.rect(cx - 4, hy + 6, cx - 2, hy + 7) | s.rect(cx + 1, hy + 6, cx + 2.4, hy + 10), hexc('d4f0ff'), lit=False); s.fill(s.disc(cx - 13, hy + 4, 2.4) | s.disc(cx + 12, hy + 4, 2.4), hexc('d8a0b4'), .7)
    # 목도리 일곱 개: 층층이, 끝은 바람에
    for i, c in enumerate(('e8b83a', '3a9a6a', 'f4f0e4', '7a4ab0', 'e87a34', '2e78c8', 'e85a8a')):
        yy = y - 57 + i * 2.1; w = 17 + i * 1.3; s.fill(s.rect(cx - w, yy, cx + w, yy + 2.6), hexc(c)); s.fill(s.rect(cx + w * .4, yy, cx + w, yy + 2.6), hexc(c) * .78)
        a = [(cx + w - 2, yy + 1), (cx + w + 14, yy - 4 + i * 2.6), (cx + w + 30, yy + 1 + i * 3.6), (cx + w + 45, yy - 3 + i * 4.2)]; P_ = spline(a); s.fill(s.line([tuple(p) for p in P_[::4]], 3), hexc(c)); ex, ey = P_[-1]; [s.fill(s.rect(ex, ey - 2 + j * 2, ex + 4, ey - 1.2 + j * 2), hexc(c) * .85) for j in range(3)]
    s.fill(s.poly([(cx + 24, y - 46), (cx + 45, y - 60), (cx + 51, y - 54), (cx + 29, y - 36)]), hexc(red)); s.fill(s.poly([(cx + 43, y - 59), (cx + 49, y - 60), (cx + 51, y - 53), (cx + 45, y - 52)]), hexc('f4e8dc')); s.fill(s.disc(cx + 53, y - 58, 4.6), hexc(sk)); s.fill(s.poly([(cx + 50, y - 62), (cx + 57, y - 62), (cx + 56, y - 82)]), hexc('f08a30')); s.fill(s.poly([(cx + 54, y - 62), (cx + 57, y - 62), (cx + 56, y - 82)]), hexc('c8661e')); [s.fill(s.line([(cx + 53, y - 53), (cx + 50 + i * 3, y - 46)], 1), hexc('4a9a4a')) for i in range(3)]
    # 눈사람 하나, 흩날리는 눈과 꽃잎
    x, y = 292, 97; s.fill(s.disc(x, y - 6, 8) | s.disc(x, y - 18, 5.6), hexc('fafdff')); s.fill((s.disc(x, y - 6, 8) | s.disc(x, y - 18, 5.6)) & (s.X > x + 3), hexc('c4d6ea')); s.fill(s.poly([(x - 1, y - 18.6), (x - 1, y - 16.6), (x - 9, y - 17)]), hexc('f08a30')); s.fill(s.rect(x - 3, y - 21, x - 1.6, y - 19.6) | s.rect(x + 1, y - 21, x + 2.4, y - 19.6), hexc('20242e'))
    for i in range(210): px, py = r.uniform(0, W), r.uniform(0, H); s.fill(s.rect(px, py, px + 1 + (r.random() < .35), py + 1 + (r.random() < .2)), hexc('ffffff' if i % 4 else 'f49cc0'), .95, lit=False)
    fig(s, 122, 100, 2.6, **TAE, sword=True); fig(s, 146, 101, 2.7, **HAN); return s

def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: B[n]().finish(os.path.join(out, n + '.png')); print('ok', n)
if __name__ == '__main__': main()
