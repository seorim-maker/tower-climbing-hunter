# 본 게임 14챕터 장소 그림. 사용: python3 tools/pixel/scenes_main14.py <폴더> [이름 …]
# 색으로 묶는다: 선 이쪽 = 붉은 흙과 하얀 천막 / 선 저쪽 = 색이 빠진 회색 + 붉은 결정뿐. 초록은 콩싹의 것이라 아껴 쓴다
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main2 import HANJ
from scenes_main3 import yuan
from scenes_main4 import ver, hs, SOM
from scenes_main6 import fog, water, streak, steam_, sit
from scenes_main9 import bar_, ell, boxm, floor_
from scenes_main10 import tae, han, tree, leaves
from scenes_main11 import lamp_, wet, umb, books, tcup, brick
from scenes_main12 import mesha, cat, dove, stent, tents, lantern, truck, reeds, felucca
from scenes_main13 import eri, asl, para, hall, plane, shield, motes, soldier
import kit
S14 = {}
def scene(f): S14[f.__name__] = f; return f

kit.TH.update({
 'eqd': dict(sky=[(0, '7fb2c4'), (30, 'b4d0cc'), (54, 'f0dcc0'), (90, 'f4d0a4')], glow=(320, 14, 'fff0cc', .24), moon=None, stars=0, cloud=('e0d4c4', 'fffaf0'), haze='ecd4bc', amb=1.0, ambc=(1.05, .99, .93),
             lamp='ffd890', win='6a5a50', sea=('8a6448', 'b48a68', 'f4dcb8'), b1='d8b090', b2='c08a68', b3='8a5440', ground='bc6440', wall='f0e2d0', wall2='d8c0a8', floor='b8684a', ceil='f4e8d8', trim='a82c28'),
 'eqm': dict(sky=[(0, '1c2a50'), (26, '4a5078'), (48, 'b0708c'), (62, 'ec9a78'), (90, 'fcd098')], glow=(300, 58, 'ffc888', .40), moon=None, stars=40, cloud=('4a4a6a', 'f0a488'), haze='b0809a', amb=.84, ambc=(1.02, .95, .96),
             lamp='ffb868', win='ffd890', sea=('5a4450', 'a07870', 'ffd0a0'), b1='a8848c', b2='7a5468', b3='46344c', ground='a04e3c', wall='d8c0b8', wall2='a88c8c', floor='8a4c40', ceil='4a4460', trim='a82c28'),
 'eqe': dict(sky=[(0, '3a3560'), (24, '7a4a70'), (46, 'd8685c'), (62, 'f09a58'), (90, 'fcc878')], glow=(120, 58, 'ffa060', .44), moon=None, stars=16, cloud=('5a4060', 'f08a68'), haze='c07868', amb=.82, ambc=(1.07, .92, .86),
             lamp='ffb860', win='ffd080', sea=('6a4048', 'b87860', 'ffc890'), b1='a8685c', b2='7a4450', b3='4a2c40', ground='a8503a', wall='e0b8a0', wall2='a87c74', floor='90503c', ceil='4c3c50', trim='a82c28'),
 'eqn': dict(sky=[(0, '060a1c'), (34, '101a38'), (60, '2a2c4c'), (90, '4a3a50')], glow=(205, 66, 'c07850', .10), moon=(330, 16, 5), stars=170, cloud=('0e1530', '2a3154'), haze='262a48', amb=.58, ambc=(.95, .96, 1.06),
             lamp='ffb058', win='ffc870', sea=('0c1226', '2a3050', 'ffc080'), b1='4a4860', b2='30304c', b3='181a30', ground='5a3434', wall='6c5c60', wall2='4a4050', floor='56383a', ceil='14162a', trim='a83830'),
 # 선 저쪽: 색이 없다
 'zon': dict(sky=[(0, '8e8f92'), (40, 'b0b0b1'), (90, 'd4d3d1')], glow=(205, 30, 'ffffff', .08), moon=None, stars=0, cloud=('808184', 'c4c4c4'), haze='c0bfbe', amb=.96, ambc=(1.0, 1.0, 1.01),
             lamp='fff4e0', win='6a6a6e', sea=('707174', '9a9a9c', 'e0e0e0'), b1='a6a5a5', b2='88878a', b3='5c5c62', ground='969491', wall='b8b7b5', wall2='949394', floor='8c8a89', ceil='6a6a6e', trim='7c7c80'),
 'zond': dict(sky=[(0, '5c5d62'), (40, '7e7e82'), (90, 'a4a3a3')], glow=(205, 40, 'e8e8ec', .06), moon=None, stars=0, cloud=('505156', '909094'), haze='8a8a8e', amb=.86, ambc=(1.0, .99, 1.02),
              lamp='ffb868', win='4a4a50', sea=('505156', '7c7c80', 'c0c0c4'), b1='7e7d80', b2='626166', b3='404046', ground='716f6f', wall='8a898a', wall2='6a696c', floor='686768', ceil='4a4a50', trim='5c5c62'),
 'zonn': dict(sky=[(0, '101114'), (40, '222327'), (90, '3c3d43')], glow=(205, 60, 'ff9a50', .10), moon=None, stars=0, cloud=('16171b', '34353b'), haze='303138', amb=.56, ambc=(1.0, .98, 1.02),
              lamp='ff9a48', win='c0b8a8', sea=('141518', '303138', 'ffb870'), b1='4c4c52', b2='34343a', b3='1c1c22', ground='464548', wall='58575a', wall2='3e3d42', floor='424144', ceil='1c1c20', trim='5c5c62'),
 'zons': dict(sky=[(0, '0a0f20'), (40, '1c2338'), (90, '4a4a52')], glow=(205, 50, 'b0c0e8', .10), moon=None, stars=150, cloud=('16171b', '34353b'), haze='34363e', amb=.60, ambc=(.98, .99, 1.05),
              lamp='ff9a48', win='c0b8a8', sea=('141518', '303138', 'ffb870'), b1='4c4c52', b2='34343a', b3='1c1c22', ground='464548', wall='58575a', wall2='3e3d42', floor='424144', ceil='1c1c20', trim='5c5c62'),
 # 관리국 식당
 'can': dict(sky=[(0, '6ab0d8'), (50, 'b8dce8'), (90, 'e8f0e0')], glow=(320, 14, 'fff4d0', .2), moon=None, stars=0, cloud=('dce8ec', 'ffffff'), haze='d0e0e4', amb=1.0, ambc=(1.03, 1.0, .96), lamp='fff0c8', win='8ab0c0', sea=('4a7a9a', '7aa8c0', 'ffffff'),
             b1='b0bcc4', b2='8c9aa6', b3='66727e', ground='c8c0b0', wall='f0ead8', wall2='dcd4bc', floor='c8b898', ceil='f8f4ea', trim='4a8a8a'),
})
RED, PST = 'd0283c', 'b8302a'
JOE = dict(hair='c4c0bc', coat='585668', legs='46445a', skin='6e4630')                    # 조제프: 희끗한 머리, 낡은 정장, 반짝이는 단추
EZE = dict(hair='2a2022', coat='8e8c8a', legs='6e4a34', skin='7c5034')                     # 에제키엘: 땋은 머리, 잿빛 망토, 맨발
VIL = ('8a4a3a', 'c89048', '4a5a8a', 'd8d0c0', '6a5a7a', 'b05a4a', '3a5a68')

def gray(s, k=.9, keep=None):
    """색을 뺀다"""
    g = (s.rgb * np.array([.3, .59, .11])).sum(-1, keepdims=True); m = np.full((H, W, 1), k) if keep is None else np.where(keep[..., None], 0, k); s.rgb = s.rgb * (1 - m) + g * np.array([1.0, .995, .985]) * m
def redland(s, y, seed=1, c=None, amp=2.0, fur=False):
    n = np.sin(s.X / 60 + seed) * amp + np.sin(s.X / 23 + seed * 1.7) * amp * .4; m = s.Y > y + n; col = s.C(c or 'ground'); s.fill(m, col); d = np.clip((s.Y - y) / (H - y), 0, 1); s.rgb = np.where(m[..., None], s.rgb * (1.10 - .26 * d)[..., None], s.rgb); s.fill(m & (s.Y < y + n + 1.2), col * 1.2)
    s.fill(m & (s.noise(16, 2, 3, seed=seed + 2) > .60), col * 1.14, .7); s.fill(m & (s.noise(9, 1.4, 2, seed=seed + 3) > .70), col * .8, .7)
    if fur: [s.fill(s.line([(205 + i * 14, y + 2), (205 + i * 46, H)], 1) & m, col * .78, .6) for i in range(-12, 13)]
    return m
def ashland(s, y, seed=1, c=None): return redland(s, y, seed, c or 'ground', 1.6)
def stk(s, x, y, k=1.0, lean=0.0, tag=True, c=PST, tip='f4ece0'):
    m = s.poly([(x - 1.3 * k, y), (x - 1.3 * k + lean * 14 * k, y - 15 * k), (x + 1.3 * k + lean * 14 * k, y - 15 * k), (x + 1.3 * k, y)]); s.fill(m, hexc(c)); s.fill(m & (s.X > x + lean * (y - s.Y)), hexc(c) * .76); s.fill(m & (s.Y < y - 12.4 * k), hexc(tip)); tag and k > .5 and s.fill(s.rect(x - 1.1 * k + lean * 8 * k, y - 10 * k, x + 1.1 * k + lean * 8 * k, y - 8 * k), hexc('d8c8a8'))
def rope(s, x0, y0, x1, y1, sag=3, c='c8a878', w=1): xm = (x0 + x1) / 2; ym = (y0 + y1) / 2 + sag; s.fill(s.line([(x0, y0), ((x0 + xm) / 2, (y0 + ym) / 2 + sag * .3), (xm, ym), ((x1 + xm) / 2, (y1 + ym) / 2 + sag * .3), (x1, y1)], w), hexc(c))
def stakes(s, pts, k=1.0, rp=True, seed=1, **kw):
    r = rnd(seed); [rope(s, a[0], a[1] - 9 * k * (a[2] if len(a) > 2 else 1), b[0], b[1] - 9 * k * (b[2] if len(b) > 2 else 1), 2.4 * k) for a, b in zip(pts, pts[1:])] if rp else None
    for p in pts: stk(s, p[0], p[1], k * (p[2] if len(p) > 2 else 1), r.uniform(-.06, .06), **kw)
def goat(s, x, y, k=1.0, d=1, c='e4d8c4', down=False):
    s.fill(ell(s, x, y - 5.4 * k, 5.2 * k, 2.8 * k), hexc(c)); s.fill(ell(s, x - d * k, y - 4.4 * k, 4 * k, 1.6 * k), hexc(c) * .86); [s.fill(s.rect(x + a * k - .5 * k, y - 3.4 * k, x + a * k + .5 * k, y), hexc(c) * .74) for a in (-3.6, -2, 2, 3.6)]
    hx, hy = x + d * 6.4 * k, y - (4 if down else 9) * k; s.fill(s.line([(x + d * 4 * k, y - 6 * k), (hx - d * .6 * k, hy + 1 * k)], max(1, int(2.6 * k))), hexc(c)); s.fill(ell(s, hx + d * .8 * k, hy, 2.3 * k, 1.5 * k), hexc(c)); s.fill(s.line([(hx - d * .4 * k, hy - 1.2 * k), (hx - d * 2.6 * k, hy - 4.2 * k)], max(1, int(k * .8))), hexc('6a5a48')); s.fill(s.rect(hx + d * 1.4 * k - .5, hy + 1.2 * k, hx + d * 1.4 * k + .6, hy + 3 * k), hexc(c) * .9); s.fill(s.rect(hx + d * .9 * k - .4, hy - .6 * k, hx + d * .9 * k + .5, hy), hexc('2a2220'), lit=False)
def joe(s, x, y, k, **kw):
    fig(s, x, y, k, **JOE, **kw); s.fill(s.poly([(x - .5 * k, y - 6.9 * k), (x + .5 * k, y - 6.9 * k), (x, y - 5.2 * k)]), hexc('f0ece0')); [s.glowfill(s.rect(x - .25 * k, y - (5.4 - i * .7) * k, x + max(.3 * k, .7), y - (5.1 - i * .7) * k), hexc('ffe08a'), .5) for i in range(4)]
def hemp(s, x, y, a, b, crack=0, k=1.0):
    """삼으로 엮은 방패"""
    m = ell(s, x, y, a, b); s.fill(m, hexc('b49468')); s.fill(m & (((s.X + s.Y).astype(int) % 4 == 0) | ((s.X - s.Y).astype(int) % 4 == 0)), hexc('8a6c48')); s.fill(m & ~ell(s, x, y, a * .86, b * .88), hexc('d0b484')); [s.fill(ell(s, x, y, a * q, b * q) & ~ell(s, x, y, a * q - 1, b * q - 1), hexc('74583a')) for q in (.6, .3)]
    if crack: s.glowfill(m & s.line([(x - a * .2, y - b), (x + a * .1, y - b * .3), (x - a * .15, y + b * .2), (x + a * .12, y + b)], 1), hexc('fff0d0'), crack)
def eze(s, x, y, k, p=None, sh=True, d=1, **kw):
    """에제키엘: 뒤로 멘 삼방패, 목까지 오는 땋은 머리, 목의 밧줄과 쇠붙이"""
    if sh: hemp(s, x - d * 1.6 * k, y - 5.2 * k, 2.7 * k, 3.6 * k)
    fig(s, x, y, k, **EZE, **kw); s.fill(s.poly([(x - 1.7 * k, y - 6.9 * k), (x + 1.7 * k, y - 6.9 * k), (x + 2.5 * k, y - 1.9 * k), (x - 2.5 * k, y - 1.7 * k)]), hexc('8e8c8a')); s.fill(s.poly([(x + .5 * k, y - 6.9 * k), (x + 1.7 * k, y - 6.9 * k), (x + 2.5 * k, y - 1.9 * k), (x + .9 * k, y - 1.8 * k)]), hexc('6e6c6c'))
    s.fill(s.rect(x - 1.4 * k, y - 9 * k, x + 1.4 * k, y - 8.2 * k), hexc('2a2022')); [s.fill(s.line([(x + a * k, y - 8.8 * k), (x + a * 1.12 * k, y - 6.5 * k)], max(1, int(.5 * k))), hexc('2a2022' if i % 2 else '3a2c2c')) for i, a in enumerate((-1.5, -1.0, 1.0, 1.5))]
    s.fill(s.line([(x - 1 * k, y - 6.7 * k), (x, y - 5.3 * k), (x + 1 * k, y - 6.7 * k)], max(1, int(.3 * k))), hexc('d8c090')); [s.fill(s.rect(x + a * k - .5, y - (5.7 + abs(a) * .9) * k, x + a * k + .6, y - (4.9 + abs(a) * .9) * k), hexc('e8ecf0')) for a in (-.7, -.25, .25, .7)]
    if p == 'stone': s.fill(s.line([(x + d * 1.4 * k, y - 6.2 * k), (x + d * 2.6 * k, y - 9 * k)], max(1, int(.7 * k))), hexc('7c5034')); s.fill(ell(s, x + d * 2.8 * k, y - 10.4 * k, 1.9 * k, 1.5 * k), hexc('8a8886')); s.fill(ell(s, x + d * 2.4 * k, y - 10.9 * k, .9 * k, .6 * k), hexc('b0aeac'))
def ole(s, x, y, k, **kw):
    fig(s, x, y, k, hair='e4c47c', coat='ece6d4', legs='6a6450', skin='f0c0a0', **kw); F = ('3a5aa8', 'd04038', '3a8a5a', 'e8b838', 'f4f4f4', '7a4a9a'); [s.fill(s.rect(x + (-1.5 + (i % 3) * 1.05) * k, y - (6.5 - (i // 3) * .95) * k, x + (-.7 + (i % 3) * 1.05) * k, y - (5.9 - (i // 3) * .95) * k), hexc(F[(i * 5 + 1) % 6])) for i in range(9)]; s.fill(s.rect(x - .2 * k, y - 8 * k, x + .7 * k, y - 7.5 * k), hexc('d86a50'))
def vill(s, spots, seed=1, skin='7a4e36'):
    r = rnd(seed)
    for i, p in enumerate(spots): fig(s, p[0], p[1], p[2], hair='201a1c', coat=VIL[int(r.integers(len(VIL)))], legs='4a3a34', skin=skin, arm=p[3] if len(p) > 3 else None)
def crys(s, pts, w=3.0, glow=.32, seed=1, spikes=True):
    """유리처럼 맑은 붉은 결정 넝쿨"""
    r = rnd(seed); n = len(pts)
    for i in range(n - 1):
        q = 1 - .6 * i / n; m = s.line([pts[i], pts[i + 1]], max(1, int(w * q))); s.glowfill(m, hexc(RED), glow); s.fill(s.line([(pts[i][0] - .8, pts[i][1] - .8), (pts[i + 1][0] - .8, pts[i + 1][1] - .8)], 1), hexc('ff9aa0'), .8, lit=False)
        if spikes and r.random() < .8: x, y = pts[i + 1]; a = r.uniform(-2.6, -.5); L = w * q * r.uniform(1.6, 3.4); s.glowfill(s.poly([(x - w * q * .5, y), (x + np.cos(a) * L, y + np.sin(a) * L), (x + w * q * .5, y)]), hexc('e04858'), glow * 1.2)
def shard(s, x, y, h, w=4, lean=0.0, glow=.35): m = s.poly([(x - w / 2, y), (x - w * .4 + lean * h * .6, y - h * .7), (x + lean * h, y - h), (x + w * .5 + lean * h * .6, y - h * .64), (x + w / 2, y)]); s.glowfill(m, hexc(RED), glow); s.fill(m & (s.X < x + lean * (y - s.Y) - w * .08), hexc('ff8a90'), .55, lit=False)
def faces(s, seed, box, n, sz=(3, 7), k=.9, mouth=True, a=.55):
    """눈코 없이 입만 있는 하얀 얼굴들"""
    r = rnd(seed); P = sorted(((r.uniform(box[0], box[2]), r.uniform(box[1], box[3]), r.uniform(*sz)) for _ in range(n)), key=lambda p: p[2])
    for x, y, q in P:
        m = ell(s, x, y, q * .8, q); s.fill(m, hexc('f4f3f2') * k, a, lit=False); s.fill(m & (s.Y > y + q * .4), hexc('c8c7c8') * k, a * .6, lit=False)
        if mouth: s.fill(ell(s, x, y + q * .25, q * .3, q * r.uniform(.25, .5)), hexc('3a3a40'), .8, lit=False)
def whit(s, y, k=.8, h=14, seed=1): fog(s, y, h, k, seed, 'f2f1f0', 90, 5, .26)
def ruin(s, x, base, w, h, c='b1', seed=1, hz=.0, holes=True):
    r = rnd(seed); q = lambda a, m=1: s.C(a) * m * (1 - hz) + s.C('haze') * hz; t = base - h; e = t + (s.noise(9, 4, 2, seed=seed) - .5) * 5; m = s.rect(x, 0, x + w, base) & (s.Y > e); s.fill(m, q(c)); s.fill(m & (s.X > x + w * .74), q(c, .82)); s.fill(m & (s.Y < e + 1.4), q(c, 1.16)); nx = max(1, int(w / 8)); ny = max(1, int(h / 9))
    if holes: [s.fill(s.rect(x + (i + .5) * w / nx - 1.7, t + 4 + j * 9, x + (i + .5) * w / nx + 1.7, t + 8.6 + j * 9) & m, q('b3', .9 if r.random() < .7 else 1.5)) for i in range(nx) for j in range(ny)]
def bus(s, x, y, k=1.0, c='c0b48c', d=1):
    P = lambda a, b, u, v: s.rect(x + min(a * d, u * d) * k, y + b * k, x + max(a * d, u * d) * k, y + v * k); s.fill(P(-30, -21, 22, -3), hexc(c)); s.fill(P(22, -13, 31, -3), hexc(c) * .94); s.fill(P(-30, -21, 22, -19.4), hexc(c) * 1.16); s.fill(P(-30, -8.4, 31, -7.2), hexc('55534f')); [s.fill(P(-28 + i * 7, -17.6, -22.6 + i * 7, -11), hexc('5c5c60')) for i in range(7)]; [s.fill(P(-28 + i * 7, -17.6, -26.8 + i * 7, -11), hexc('8a8a8c')) for i in range(7)]; s.fill(P(15.4, -17.6, 20.6, -4), hexc('4a4a4e'))
    [s.fill(s.disc(x + a * d * k, y - 2.6 * k, 3.4 * k), hexc('2e2e32')) or s.fill(s.disc(x + a * d * k, y - 2.6 * k, 1.5 * k), hexc('8a8a8a')) for a in (-20, 20)]; s.fill(P(29.6, -9, 31, -6.6), hexc('dcdcd8'))
def blackb(s, x, y, w, h, tilt=0): s.fill(s.rect(x, y - h, x + w, y), hexc('2e4038')); s.fill(s.rect(x, y - h, x + w, y - h + 1.6), hexc('a87c50')); s.fill(s.rect(x, y - 1.4, x + w, y), hexc('a87c50')); [s.fill(s.rect(x + 3 + (i % 3) * w * .3, y - h + 4 + (i // 3) * 4, x + 3 + (i % 3) * w * .3 + w * .2, y - h + 5 + (i // 3) * 4), hexc('e8ece4'), .8) for i in range(int(h // 4 - 1) * 3 - 2)]
def base(theme, seed, hz=58, far=True, cl=(12, 34)):
    """경계 기지의 바탕: 하늘, 먼 언덕, 붉은 흙"""
    s = Scene(theme, seed); s.sky(horizon=hz, cloud_y=cl)
    if far: n = np.sin(s.X / 70 + seed) * 4 + np.sin(s.X / 27 + seed) * 1.6; s.fill(s.Y > hz - 6 + n, s.mix('b2', 'haze', .5)); s.fill((s.Y > hz - 6 + n) & (s.noise(8, 3, 2, seed=seed) > .55), s.mix('b3', 'haze', .5), .6)
    redland(s, hz, seed); return s
def zone(theme, seed, hz=58, cl=(10, 30)): s = Scene(theme, seed); s.sky(horizon=hz, cloud_y=cl); return s

# ================================================================ 이야기
@scene
def eq_canteen():
    """초복의 구내식당: 뚝배기마다 김, 창밖의 여름, 벽의 텔레비전"""
    s = Scene('can', 6001); s.sky(horizon=40, cloud_y=(6, 20)); s.skyline(44, 22, 6002, .45, 'b1', .04); tower(s, 260, 16, -4, 44)
    s.fill(~s.rect(120, 6, 396, 44) & (s.Y < 58), s.C('wall')); [bar_(s, x, 6, x + 3, 44, 'd8d0bc') for x in (120, 188, 257, 326, 393)]; bar_(s, 116, 44, 400, 47, 'e8e0cc'); s.fill(s.rect(0, 50, W, 58), s.C('trim') * 1.1); floor_(s, 58, 'c8b898')
    bar_(s, 18, 8, 82, 40, '24282e'); s.glowfill(s.rect(20, 10, 80, 38), hexc('3a6a8a'), .3); s.fill(s.rect(24, 30, 76, 35), hexc('f4f4f4'), lit=False); s.fill(ell(s, 50, 20, 13, 8), hexc('d8b070'), lit=False); s.fill(s.poly([(46, 14), (56, 15), (58, 21), (52, 27), (47, 21)]), hexc('8a5a34'), lit=False)
    r = rnd(6003); [fig(s, x, 66, 1.9, hair='2a2428', coat=('5a7aa8', 'd8d4cc', '6a8a7a', 'a86a5a', '8a86a0')[i % 5], legs='3a3a46') for i, x in enumerate(np.linspace(300, 402, 11))]
    for y, xs, w in ((74, (110, 214, 330), 60), (98, (56, 188, 330), 96)):
        k = 1 if y < 80 else 1.7
        for x in xs: s.fill(ell(s, x, y - 3 * k, w * .5, 4.4 * k), hexc('eadfc8')); s.fill(ell(s, x, y - 1.4 * k, w * .5, 4.4 * k) & (s.Y > y - 2.4 * k), hexc('b8a888')); bar_(s, x - 1.5 * k, y, x + 1.5 * k, y + 8 * k, '8a8478'); [s.fill(ell(s, x + a * w * .3, y - 4 * k, 4.4 * k, 2.6 * k), hexc('3a2c2a')) or s.fill(ell(s, x + a * w * .3, y - 5.2 * k, 3.8 * k, 1.7 * k), hexc('f4ecd4')) or s.fill(ell(s, x + a * w * .3 + .6 * k, y - 5.7 * k, 1.8 * k, 1.2 * k), hexc('e8c898')) or steam_(s, x + a * w * .3, y - 8 * k, 5, .5) for a in (-1, 0, 1)]
    hs(s, 140, 98, 4.0, arm='out'); fig(s, 238, 97, 3.9, **SOM); tae(s, 22, 104, 4.2); han(s, 290, 104, 4.2); s.lamps += [(258, 20, 170, hexc('fff4d8'), .5)]; return s
@scene
def eq_base():
    """붉은 흙의 새벽: 콩밭에 내린 비행기, 깃발 없는 깃대, 정장을 입은 사람"""
    s = base('eqm', 6011, 58); tents(s, 62, 9, .62, 6012, 196, 400, .25, cols=('f4e8e0', 'e8d0c8', 'f0dcd0')); [bar_(s, x, 46, x + 13, 60, 'b0a4a4') or s.fill(ell(s, x + 6.5, 46, 6.5, 2), hexc('d0c4c0')) for x in (372, 390)]
    plane(s, 78, 76, .74, 1); [s.fill(s.line([(x, 78), (x - 26 + i * 2, H)], 2), s.C('ground') * .7) for i, x in enumerate((74, 104))]; [s.fill(s.line([(120 + i * 11, 70), (110 + i * 12, 74)], 1), hexc('c8a870')) for i in range(9)]
    bar_(s, 251, 8, 252.6, 84, 'c8c0c0'); s.fill(s.line([(252, 10), (255, 40), (252, 74)], 1), hexc('e8e0d8')); s.fill(s.disc(252, 8, 1.6), hexc('ffe0a0')); joe(s, 262, 88, 4.4); [goat(s, x, y, k, d) for x, y, k, d in ((318, 82, 1.0, -1), (338, 80, .9, 1), (352, 84, 1.1, -1))]
    tae(s, 190, 96, 4.4); han(s, 212, 97, 4.4); asl(s, 162, 92, 3.8); mesha(s, 234, 92, 3.6); lantern(s, 288, 74, 1.2, r=40, cord=0); s.fill(s.rect(287.6, 74, 288.6, 88), hexc('5a4038')); return s
def stake_row(theme, seed, crew=True):
    s = Scene(theme, seed); s.sky(horizon=46, cloud_y=(8, 24)); f = s.rect(0, 0, W, H); n = np.sin(s.X / 66) * 2; s.fill(s.Y > 42 + n, s.C('haze') * .96); day = s.t['amb'] > .7; q = 1 if day else .6
    ash = s.Y > 47 + n; s.fill(ash, hexc('a8a5a2') * q); s.fill(ash & (s.noise(14, 2, 3, seed=seed + 1) > .6), hexc('bab7b4') * q, .8); [s.fill(ell(s, 14 + i * 17 + (j % 2) * 8, 52 + j * 4.2, 1.6 + j * .16, .8 + j * .06), hexc('5e5c5e') * q) for j in range(5) for i in range(25)]; whit(s, 45, .8 if day else .4, 7, seed + 2)
    e = 74 + np.sin(s.X / 50 + 1) * 1.4; m = s.Y > e; s.fill(m, s.C('ground')); s.fill(m & (s.Y < e + 1.2), s.C('ground') * 1.2); s.fill(m & (s.noise(14, 2, 3, seed=seed + 3) > .6), s.C('ground') * 1.14, .8); s.fill(m & (s.noise(8, 1.4, 2, seed=seed + 5) > .7), s.C('ground') * .8, .8)
    P = [(8 + i * 26.4, 81 + (i % 2) * .8) for i in range(16)]; stakes(s, P, 1.15, seed=seed + 4); return s
@scene
def eq_stakes():
    """말뚝의 줄: 이쪽은 붉은 흙, 저쪽은 재. 어제의 구멍들"""
    s = stake_row('eqd', 6021); vill(s, ((36, 92, 2.5, 'up'), (66, 90, 2.3), (170, 91, 2.4, 'out'), (300, 91, 2.5, 'up'), (382, 92, 2.4)), 6022); fig(s, 352, 93, 1.7, hair='201a1c', coat='d8a840', legs='4a3a34', skin='7a4e36'); stk(s, 42, 82, 1.2, .3); ole(s, 336, 98, 3.4, arm='up'); joe(s, 208, 97, 3.4); tae(s, 108, 100, 3.8); han(s, 134, 101, 3.8); mesha(s, 246, 98, 3.4); stk(s, 258, 98, 1.5, .5); goat(s, 398, 98, 1.3, -1); goat(s, 276, 99, 1.1, 1, down=True); return s
@scene
def eq_tea():
    """염소 우리 옆의 검은 다과회: 검은 탁자보, 검은 잔 넷, 붉은 차, 천장에 매달린 양산"""
    s = Scene('eqn', 6031); s.fill(np.ones((H, W), bool), hexc('3c2e34')); s.fill(s.poly([(0, 0), (W, 0), (W, 30), (205, -6), (0, 30)]), hexc('54424a')); [s.fill(s.line([(205, -8), (x, H)], 1), hexc('2c2026'), .8) for x in range(-160, 600, 44)]; s.fill(s.rect(0, 74, W, H), hexc('5a3434')); s.fill(s.rect(0, 74, W, H) & (s.noise(16, 2, 2, seed=6032) > .6), hexc('6c4040'))
    s.fill(s.poly([(322, 20), (366, 20), (376, 76), (312, 76)]), hexc('0c1228')); [s.fill(s.rect(x, y, x + 1, y + 1), hexc('e0e4ff'), .9, lit=False) for x, y in ((330, 28), (342, 36), (356, 26), (350, 46), (334, 50))]; goat(s, 344, 78, 1.8, -1); bar_(s, 312, 66, 376, 67.4, '6a4a38'); bar_(s, 312, 72, 376, 73.4, '6a4a38')
    para(s, 205, 22, 24); s.glowfill(s.disc(205, 25, 4), hexc('ffc870'), .8); s.lamps += [(205, 30, 150, hexc('ffc888'), 1.25), (92, 70, 60, hexc('ffb868'), .7), (322, 70, 60, hexc('ffb868'), .7)]
    m = s.poly([(120, 70), (290, 70), (304, 88), (106, 88)]); s.fill(m, hexc('17161c')); s.fill(s.poly([(106, 88), (304, 88), (300, 101), (110, 101)]), hexc('0e0d12')); s.fill(m & (s.Y < 71.4), hexc('34323c'))
    for x, y in ((146, 80), (182, 75), (232, 75), (268, 80)): s.fill(ell(s, x, y + 1, 7, 2), hexc('2c2a34')); s.fill(s.rect(x - 4, y - 5, x + 4, y), hexc('24222c')); s.fill(ell(s, x, y - 5, 4, 1.4), hexc('c8383a')); steam_(s, x, y - 8, 4, .4)
    [s.glowfill(s.rect(x - 1, 62, x + 1, 70), hexc('f0e8d8'), .2) or s.glowfill(s.disc(x, 60, 1.6), hexc('ffd060'), 1) or s.lamps.append((x, 60, 40, hexc('ffb860'), .6)) for x in (205, 214)]
    eri(s, 206, 71, 3.6, p=None); tae(s, 92, 104, 5.2); han(s, 322, 105, 5.2); return s
@scene
def eq_ink():
    """천막 밖의 촛불: 종이 한 장, 붓 한 자루. 남쪽 하늘에만 별이 없다"""
    s = base('eqn', 6041, 60); a = np.clip((s.X - 236) / 120, 0, 1) * (s.Y < 62); s.fill(np.ones((H, W), bool), hexc('4a4a52'), a * .9, lit=False); tents(s, 66, 6, .8, 6042, 10, 170, .2, cols=('b0a09c', '988c90', 'a89890')); stakes(s, [(250 + i * 17, 66, .7) for i in range(10)], .8, seed=6043)
    boxm(s, 176, 92, 58, 14, '8a6040', False); s.fill(s.poly([(186, 76), (222, 76), (226, 81), (182, 81)]), hexc('f8f0dc')); s.fill(s.line([(212, 80), (224, 70)], 2), hexc('6a4030')); s.fill(s.line([(209, 81), (212, 80)], 2), hexc('1c1a1e')); s.fill(s.rect(192, 78, 200, 79), hexc('3a3440')); s.glowfill(s.rect(203, 62, 205.4, 69), hexc('fff4e0'), .4); s.glowfill(ell(s, 204, 59, 1.6, 2.8), hexc('ffd868'), 1.2); s.lamps += [(204, 60, 120, hexc('ffb860'), 1.1)]
    tae(s, 154, 98, 5.0); han(s, 258, 99, 5.0, arm='out'); joe(s, 304, 94, 4.0); lantern(s, 316, 80, 1.3, r=54); return s
@scene
def eq_line():
    """색이 빠지는 발밑: 왼쪽은 붉은 흙과 말뚝, 오른쪽으로 갈수록 회색"""
    s = Scene('eqd', 6051); s.sky(horizon=54, cloud_y=(10, 28)); redland(s, 56, 6052); r = rnd(6053); [s.fill(s.line([(x, y), (x + 3, y - 5)], 1), hexc('7a8a4a') * r.uniform(.7, 1.1)) for x, y in zip(r.uniform(0, W, 170), r.uniform(64, 100, 170))]; tree(s, 60, 62, 30, 6054)
    P = [(150 + (i % 2) * 1.0 + i * 3.4, 60 + i * 7, .7 + i * .16) for i in range(6)]; stakes(s, P, 1.2, seed=6055); K = np.clip((s.X - 168 - (s.Y - 60) * .5) / 46, 0, 1); g = (s.rgb * np.array([.3, .59, .11])).sum(-1, keepdims=True); s.rgb = s.rgb * (1 - K[..., None]) + (g * .96 + .03) * K[..., None]; n = np.clip((s.X - 190) / 60, 0, 1); s.fill(np.ones((H, W), bool), hexc('cfcecd'), n * np.clip(1 - np.abs(s.Y - 50) / 16, 0, 1) * .85, lit=False)
    [ruin(s, x, 56, w, h, 'b1', 6056 + i, .72) for i, (x, w, h) in enumerate(((320, 26, 20), (352, 18, 28), (376, 30, 16)))]; gray(s, .95, s.X < 260)
    tae(s, 226, 88, 3.5); han(s, 244, 89, 3.5); ver(s, 276, 86, 3.1); eri(s, 296, 87, 3.1); asl(s, 260, 92, 3.4); mesha(s, 200, 93, 3.4); g = (s.rgb * np.array([.3, .59, .11])).sum(-1, keepdims=True); K = np.clip((s.X - 214) / 110, 0, .72)[..., None]; s.rgb = s.rgb * (1 - K) + g * K; joe(s, 96, 90, 3.4, arm='up'); return s
def city(seed, theme='zon', vines=True, bus_=True, hz=62):
    s = zone(theme, seed, hz); [ruin(s, x, hz, w, h, 'b1', seed + i, .55) for i, (x, w, h) in enumerate(((4, 26, 34), (44, 20, 46), (90, 30, 26), (140, 18, 38), (196, 26, 30), (250, 20, 44), (300, 30, 28), (350, 24, 40), (384, 30, 30)))]; whit(s, 52, .6, 9, seed + 20)
    [ruin(s, x, hz + 8, w, h, 'b2', seed + 30 + i, .16) for i, (x, w, h) in enumerate(((-6, 52, 60), (56, 36, 40), (306, 40, 46), (356, 60, 66)))]; ashland(s, hz + 6, seed + 40); s.fill(s.poly([(150, hz + 6), (252, hz + 6), (330, H), (80, H)]), s.C('floor') * .9); [s.fill(s.rect(199 - i, hz + 9 + i * 8, 205 + i, hz + 12 + i * 8.6), s.C('floor') * 1.24) for i in range(4)]
    if vines: crys(s, [(26, 72), (20, 56), (30, 44), (22, 30), (36, 18), (30, 6)], 5, seed=seed + 50); crys(s, [(74, 72), (68, 58), (80, 46), (74, 36), (86, 28)], 4, seed=seed + 51); crys(s, [(330, 72), (338, 58), (326, 44), (336, 32), (324, 22)], 4, seed=seed + 52); crys(s, [(384, 74), (374, 56), (390, 40), (378, 24), (392, 8)], 5.4, seed=seed + 53); [shard(s, x, y, h, w, l) for x, y, h, w, l in ((52, 80, 13, 5, .2), (60, 82, 9, 4, -.3), (350, 82, 15, 5, -.2), (362, 84, 10, 4, .3))]
    return s
@scene
def eq_city():
    """가라앉은 도시: 창문으로 들어가 옥상으로 나온 붉은 결정, 길 한가운데의 버스"""
    s = city(6061); bus(s, 246, 86, 1.25); s.fill(s.rect(226, 64, 233, 72), hexc('f4f0e4')); [s.fill(s.rect(227, 65.4 + i * 1.8, 232, 66 + i * 1.8), hexc('6a6a6c')) for i in range(3)]; crys(s, [(292, 86), (286, 76), (294, 66)], 3, seed=6063)
    tae(s, 128, 96, 4.2); han(s, 152, 98, 4.2); asl(s, 188, 98, 4.0); mesha(s, 106, 92, 3.6); ver(s, 322, 94, 3.4); eri(s, 346, 95, 3.4); K = .34; g = (s.rgb * np.array([.3, .59, .11])).sum(-1, keepdims=True); m = s.emis.sum(-1, keepdims=True) > .02; s.rgb = np.where(m, s.rgb, s.rgb * (1 - K) + g * K); whit(s, 98, .75, 8, 6064); return s
def alone(seed, me):
    """안개 속: 옆자리에 하얀 윤곽만 남았다. 손끝의 쇠붙이만 빛난다"""
    s = zone('zon', seed, 60); s.fill(np.ones((H, W), bool), hexc('e2e1e0'), .8, lit=False); [s.fill(np.ones((H, W), bool), hexc('fbfaf9'), np.clip((s.noise(80, 9, 4, seed=seed + i) - .46) * 2.4, 0, 1) * .6, lit=False) for i in range(3)]; s.fill(s.Y > 84, hexc('b8b6b4'), np.clip((s.Y - 84) / 22, 0, .8), lit=False)
    faces(s, seed + 5, (10, 12, 400, 60), 16, (4, 9), .96, True, .22); x0, x1 = (150, 250) if me == 't' else (250, 150)
    b, e, l = s.rgb.copy(), s.emis.copy(), s.lit.copy(); (han if me == 't' else tae)(s, x1, 97, 7.4); s.__dict__['keep'] = []; m = np.abs(s.rgb - b).sum(-1) > .004; s.rgb, s.emis, s.lit = b, e, l; o = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); s.fill(m, hexc('f6f5f4'), .8, lit=False); s.fill(o, hexc('8e8d90'), lit=False); s.fill(o & (s.noise(5, 4, 2, seed=seed + 7) > .58), hexc('f0efee'), lit=False)
    (tae if me == 't' else han)(s, x0, 98, 7.4); d = 1 if me == 't' else -1; s.fill(s.line([(x0, 47), (x0 + d * 9, 58), (x0 + d * 13, 62)], 1), hexc('8a8a90')); s.glowfill(s.rect(x0 + d * 13 - 3.4, 60, x0 + d * 13 + 3.4, 69), hexc('e8f0f4'), 1.1); s.fill(s.rect(x0 + d * 13 - 2, 62.4, x0 + d * 13 + 2, 63.4), hexc('4a5a6a'), lit=False); s.fill(s.rect(x0 + d * 13 - 2, 65, x0 + d * 13 + 1, 66), hexc('4a5a6a'), lit=False); s.lamps.append((x0 + d * 13, 64, 46, hexc('fff0c8'), .8)); whit(s, 100, .9, 9, seed + 8); return s
@scene
def eq_alone_t():
    """태하의 안개: 하얀 머리가 있던 자리"""
    return alone(6071, 't')
@scene
def eq_alone_h():
    """한령의 안개: 서식에 적는 사람이 있던 자리"""
    return alone(6081, 'h')
@scene
def eq_fogfield():
    """일어선 안개: 얼굴마다 입뿐이다"""
    s = city(6091, 'zond', True, False); c = 205; nn = s.noise(34, 14, 3, seed=6097) - .5; m = np.clip(1.5 - np.hypot((s.X - c) / (82 + nn * 90 + np.abs(s.Y - 46) * .3), (s.Y - 46) / 74) * 1.5, 0, 1); s.fill(np.ones((H, W), bool), hexc('ecebea'), np.clip(m * 1.7, 0, .92) * (.7 + .5 * s.noise(26, 12, 3, seed=6092)), lit=False)
    faces(s, 6093, (140, 4, 270, 74), 58, (4, 10), 1.0, True, .8); faces(s, 6094, (174, 8, 236, 50), 9, (9, 15), 1.0, True, .85); whit(s, 86, .9, 10, 6095); whit(s, 60, .5, 8, 6096)
    tae(s, 86, 100, 4.6); han(s, 118, 101, 4.6); mesha(s, 312, 98, 4.0, arm='up'); eri(s, 336, 96, 3.6); ver(s, 356, 97, 3.6); asl(s, 384, 99, 4.2); return s
@scene
def eq_mist():
    """하얗게 앉아 있는 둘, 물통의 이름표를 읽는 맨발"""
    s = zone('zon', 6101, 60); s.fill(np.ones((H, W), bool), hexc('e6e5e4'), .72, lit=False); [s.fill(np.ones((H, W), bool), hexc('fbfaf9'), np.clip((s.noise(70, 8, 4, seed=6102 + i) - .46) * 2.4, 0, 1) * .6, lit=False) for i in range(3)]; s.fill(s.Y > 80, hexc('b4b2b0'), np.clip((s.Y - 80) / 18, 0, .85), lit=False); faces(s, 6106, (30, 10, 390, 50), 22, (5, 10), .97, True, .3)
    eze(s, 262, 98, 6.0); s.fill(s.rect(273, 60, 283, 76), hexc('6a90a4')); s.fill(s.rect(275, 57, 281, 60), hexc('48606c')); s.fill(s.rect(274, 65, 282, 71), hexc('fbf6e4')); s.fill(s.rect(275.4, 67, 280.6, 68), hexc('3a3a44')); [s.fill(s.rect(292 + i * 12, 92 - (i % 2) * 2, 300 + i * 12, 101), hexc('6a90a4')) or s.fill(s.rect(293 + i * 12, 95, 299 + i * 12, 98), hexc('fbf6e4')) for i in range(5)]
    from scenes_main6 import blanket
    blanket(s, 120, 100, 4.6, '4a9e68', col='2c3f66'); blanket(s, 160, 101, 4.6, 'f2f2f6', col='23242e'); whit(s, 98, .55, 7, 6107); return s
@scene
def eq_ghost():
    """무너진 우체국 계단의 맨발: 삼방패, 목의 밧줄, 손에 든 돌"""
    s = city(6111, 'zond', True, False); ruin(s, 128, 70, 156, 52, 'b1', 6112, .08, False); [s.fill(s.rect(x, 26, x + 8, 66), s.C('b1') * 1.22) or s.fill(s.rect(x + 5, 26, x + 8, 66), s.C('b1') * .9) for x in (142, 166, 190, 214, 238, 262)]; [s.fill(s.rect(x + 10, 34, x + 22, 66), s.C('b3')) for x in (144, 192, 240)]; s.fill(s.poly([(124, 26), (206, 6), (288, 26)]), s.C('b1') * 1.1); s.fill(ell(s, 206, 18, 8, 5), s.C('b2')); s.fill(s.poly([(200, 15), (212, 15), (206, 20)]), s.C('b1') * 1.3)
    [s.fill(s.rect(136 - i * 5, 66 + i * 4, 276 + i * 5, 70 + i * 4), s.C('floor') * (1.3 - i * .08)) or s.fill(s.rect(136 - i * 5, 69 + i * 4, 276 + i * 5, 70 + i * 4), s.C('floor') * .8) for i in range(5)]; crys(s, [(286, 80), (278, 62), (290, 44), (282, 28), (292, 14)], 4.4, seed=6113)
    eze(s, 206, 82, 5.6, p='stone', d=1); asl(s, 74, 100, 4.6); tae(s, 104, 101, 4.4); han(s, 126, 102, 4.4); ver(s, 48, 98, 3.8); mesha(s, 318, 100, 3.9); eri(s, 342, 99, 3.8); whit(s, 100, .5, 6, 6114); return s
def post(s, x, y, w=120, h=40, lampon=True):
    """옛 국경 초소: 지붕이 반만 있다"""
    s.fill(s.rect(x, y - h, x + w, y), s.C('wall')); s.fill(s.rect(x, y - h, x + w, y) & (s.noise(10, 4, 2, seed=int(x)) > .62), s.C('wall') * .86); s.fill(s.rect(x + w * .74, y - h, x + w, y), s.C('wall') * .8); s.fill(s.poly([(x - 6, y - h), (x + 4, y - h - 11), (x + w * .5, y - h - 11), (x + w * .56, y - h - 5), (x + w * .52, y - h)]), s.C('b3')); [s.fill(s.rect(x + w * (.58 + i * .11), y - h - 6 + (i % 2) * 3, x + w * (.58 + i * .11) + 1.6, y - h + 2), s.C('b3')) for i in range(4)]
    s.fill(s.rect(x + w * .4, y - h * .72, x + w * .56, y), hexc('1c1a1c')); lampon and (s.glowfill(s.rect(x + w * .12, y - h * .66, x + w * .28, y - h * .34), hexc('ffb060'), .6)); s.fill(s.rect(x + w * .195, y - h * .66, x + w * .205, y - h * .34), s.C('b3'))
def field(s, x0, x1, y0, y1, rows=6, wet_=True):
    m = s.poly([(x0 + 14, y0), (x1 - 14, y0), (x1, y1), (x0, y1)]); s.fill(m, s.C('floor') * .86)
    for i in range(rows): q = (i + .5) / rows; y = y0 + (y1 - y0) * q; a = 14 * (1 - q); s.fill(s.rect(x0 + a + 3, y - 1.1, x1 - a - 3, y + .5), s.C('floor') * 1.22); wet_ and s.fill(s.rect(x0 + a + 3, y + .5, x1 - a - 3, y + 1.5), s.C('floor') * .54)
def fire(s, x, y, k=1.0): [s.fill(s.line([(x - 8 * k, y + a), (x + 8 * k, y - a - 1)], 2), hexc('4a4648')) for a in (-1, 1.6)]; s.glowfill(ell(s, x, y - 5 * k, 4.6 * k, 6.4 * k), hexc('ff8a38'), 1.0); s.glowfill(ell(s, x + .6, y - 3.6 * k, 2.6 * k, 4 * k), hexc('ffe078'), 1.3); s.lamps.append((x, y - 6 * k, 150 * k, hexc('ff9a48'), 1.25)); motes(s, 14, (x - 14 * k, y - 40 * k, x + 14 * k, y - 10 * k), 'ffb060', int(x), .8)
@scene
def eq_fire():
    """모닥불: 이 땅에서 불만 제 색이다. 싹이 안 나는 콩밭"""
    s = zone('zonn', 6121, 56, (8, 24)); [ruin(s, x, 58, w, h, 'b2', 6122 + i, .4) for i, (x, w, h) in enumerate(((0, 30, 24), (40, 22, 34), (330, 28, 26), (372, 40, 36)))]; ashland(s, 58, 6123); post(s, 214, 70, 118, 36); field(s, 24, 150, 68, 92); s.fill(s.rect(30, 62, 31, 70), hexc('8a8480')); fire(s, 205, 92, 1.1)
    eze(s, 176, 92, 4.6, sh=False); hemp(s, 160, 88, 8, 11); asl(s, 238, 94, 4.2); ver(s, 262, 93, 3.8); eri(s, 284, 94, 3.8, p='closed'); mesha(s, 222, 84, 3.2); s.fill(ell(s, 205, 84, 7, 3.4), hexc('3a383a')); steam_(s, 205, 78, 5, .3); tae(s, 140, 101, 4.8); han(s, 306, 102, 4.8); return s
@scene
def eq_roll():
    """이름의 벽: 매일 지우고 다시 써서 파인 분필 글씨"""
    s = Scene('zonn', 6131); s.fill(np.ones((H, W), bool), hexc('4a494c')); hall(s, 40, 4, 370, 72, False, .3, 6132); s.fill(s.rect(40, 4, 370, 72), hexc('5e5d60')); s.fill(s.rect(40, 4, 370, 72) & (s.noise(26, 9, 3, seed=6133) > .56), hexc('6a696c')); r = rnd(6134); i = 0
    for col in range(5):
        for row in range(8):
            if i >= 37: break
            x, y = 56 + col * 62, 9 + row * 7.6; w = r.uniform(26, 44); s.fill(s.rect(x - 2, y - 1, x + 48, y + 4), hexc('4c4b4e'))
            if i in (12, 23, 34): s.fill(s.rect(x, y, x + 46, y + 3), hexc('c4c2be'), .7); s.fill(s.rect(x, y, x + 46, y + 3) & (s.noise(5, 2, 2, seed=i) > .5), hexc('9a9896'), .7)
            else: q = 0; [s.fill(s.rect(x + a, y + r.uniform(0, 1), x + a + r.uniform(1.4, 3), y + 2.6), hexc('f6f4ee'), .95) for a in np.arange(0, w, 3.8)]
            i += 1
    s.fill(s.poly([(372, 0), (W, 0), (W, 40), (372, 60)]), hexc('2a2a2e')); [s.fill(s.rect(376 + j * 6, 60 - j * 11, W, 64 - j * 11), hexc('78777a')) for j in range(6)]; whit(s, 0, .5, 9, 6135)
    lantern(s, 300, 74, 1.7, r=120); s.lamps += [(205, 40, 200, hexc('ffd8a0'), .7)]; bar_(s, 288, 80, 312, 92, '6a5a48'); eze(s, 204, 92, 5.4); mesha(s, 246, 96, 3.9); asl(s, 270, 98, 4.2); ver(s, 150, 96, 3.9); eri(s, 128, 97, 3.9, p='closed'); tae(s, 70, 102, 5.0); han(s, 94, 103, 5.0); return s
@scene
def eq_objects():
    """나무 상자 하나 치의 사람 셋: 물건과 녹음기"""
    s = Scene('zonn', 6141); s.fill(np.ones((H, W), bool), hexc('3e3d40')); s.fill(s.rect(0, 0, W, 44), hexc('56555a')); [s.fill(s.rect(20 + (i % 9) * 44, 8 + (i // 9) * 9, 50 + (i % 9) * 44 - (i * 7 % 12), 10.4 + (i // 9) * 9), hexc('d8d6d0'), .55) for i in range(36)]; m = s.poly([(30, 50), (380, 50), (W, H), (0, H)]); s.fill(m, hexc('7a6650')); s.fill(m & ((s.Y.astype(int) % 11) == 0), hexc('5a4a3a')); s.fill(m & (s.noise(40, 1.5, 2, seed=6142) > .6), hexc('8a745a'))
    boxm(s, 24, 74, 58, 26, '8a6c4c', False); s.fill(s.poly([(24, 48), (82, 48), (76, 43), (30, 43)]), hexc('3a2e26'))
    s.fill(s.poly([(110, 62), (134, 60), (136, 74), (112, 76)]), hexc('c8583c')); s.fill(s.rect(115, 64, 130, 66), hexc('f0e0c0')); s.fill(s.poly([(150, 70), (158, 58), (168, 60), (166, 72), (156, 76)]), hexc('d8b070')); s.fill(s.disc(160, 66, 2), hexc('6a4a30')); s.fill(s.line([(178, 74), (206, 62)], 3), hexc('e8e4d8')); s.fill(s.line([(202, 64), (206, 62)], 3), hexc('4a7ab8')); s.fill(ell(s, 130, 88, 13, 6), hexc('9aa0a8')); s.fill(ell(s, 130, 86, 10, 4), hexc('4a5058')); [s.fill(s.disc(170 + i * 9, 88 + (i % 2) * 3, 3.4), hexc(c)) for i, c in enumerate(('c83a3a', '3a6ab0', 'e8c040', 'e8e4dc'))]
    bar_(s, 254, 56, 334, 84, '3a3c44'); bar_(s, 257, 59, 331, 73, '5a5e68'); [s.fill(s.disc(x, 66, 6), hexc('22242a')) or s.fill(s.disc(x, 66, 2), hexc('d8d8d4')) or s.fill(s.line([(x - 4, 66), (x + 4, 66)], 1), hexc('8a8a90')) for x in (274, 314)]; s.glowfill(s.rect(288, 76, 300, 81), hexc('ffb060'), .8); s.fill(s.line([(294, 80), (297, 77)], 1), hexc('c03030')); [bar_(s, 262 + i * 6, 76, 266 + i * 6, 81, 'c8c4bc') for i in range(4)]; s.glowfill(s.disc(326, 78, 1.6), hexc('ff4a3a'), 1)
    for w, a in ((14, .5), (20, .35), (26, .2)): s.fill((np.abs(np.hypot(s.X - 344, s.Y - 66) - w) < .8) & (s.X > 350), hexc('ffd8a0'), a, lit=False)
    lantern(s, 220, 44, 1.8, r=150, cord=60); return s
@scene
def eq_box():
    """식빵만 한 쇠 상자와 여섯 장의 종이"""
    s = Scene('zond', 6151); s.fill(np.ones((H, W), bool), hexc('5c5b5f')); s.fill(s.rect(0, 0, W, 46), hexc('6e6d72')); s.fill(s.rect(0, 0, W, 46) & (s.noise(30, 9, 3, seed=6152) > .58), hexc('78777c')); s.fill(s.poly([(300, 0), (352, 0), (300, 60), (180, 70)]), hexc('fff4e0'), .22, lit=False)
    m = s.poly([(70, 52), (340, 52), (376, 96), (34, 96)]); s.fill(m, hexc('86705a')); s.fill(m & (s.noise(50, 1.5, 2, seed=6153) > .58), hexc('96806a')); s.fill(s.rect(34, 96, 376, 100), hexc('5a4838')); bar_(s, 176, 40, 236, 62, '2a2c32'); s.fill(s.rect(176, 40, 236, 42), hexc('50545c')); s.fill(s.poly([(176, 40), (236, 40), (242, 26), (182, 26)]), hexc('3a3e46')); s.fill(s.rect(200, 48, 212, 56), hexc('c83a34')); s.fill(s.disc(206, 52, 2.4), hexc('f0d8a0'))
    for i, (x, y) in enumerate(((70, 72), (116, 66), (150, 78), (232, 76), (276, 68), (318, 76))):
        s.fill(s.poly([(x + 4, y - 8), (x + 34, y - 9), (x + 36, y + 9), (x, y + 10)]), hexc('f0e8d4')); [s.fill(s.rect(x + 5, y - 5 + j * 2.8, x + (28 if (j + i) % 3 else 18), y - 4 + j * 2.8), hexc('8a6a3a' if i == 3 else '6a6664')) for j in range(4 if i != 1 else 1)]
        if i == 1: [s.fill(s.rect(x + 5 + a * 7, y - 2 + b * 4, x + 10 + a * 7, y + b * 4), hexc('b0a898')) for a in range(4) for b in range(3)]
        if i == 5: s.fill(s.disc(x + 26, y + 3, 4), hexc('a82c34')); s.fill(s.rect(x + 8, y - 1, x + 13, y + 1), hexc('b0a090'))
    ver(s, 206, 102, 4.6); eze(s, 36, 104, 5.0, sh=False); tae(s, 142, 105, 4.6); han(s, 270, 106, 4.6); asl(s, 378, 105, 4.8); s.lamps += [(206, 40, 190, hexc('fff0d8'), .5)]; return s
@scene
def eq_newrule():
    """계단에 앉은 감사관과 빈 장"""
    s = Scene('zond', 6161); s.fill(np.ones((H, W), bool), hexc('58575b')); s.fill(s.rect(0, 0, W, H) & (s.noise(30, 9, 3, seed=6162) > .58), hexc('646367')); [s.fill(s.rect(150 + i * 26, 96 - i * 13, W, 109 - i * 13), hexc('87868a') * (.9 + i * .03)) or s.fill(s.rect(150 + i * 26, 96 - i * 13, W, 98 - i * 13), hexc('a8a7aa')) for i in range(9)]; s.fill(s.poly([(330, -2), (W, -2), (W, 30), (230, 96), (170, 96)]), hexc('fff4e0'), .20, lit=False)
    ver(s, 256, 78, 5.0); s.fill(s.rect(246, 52, 268, 60), hexc('6a6a74'), 0); s.fill(s.poly([(240, 62), (256, 64), (256, 72), (239, 70)]), hexc('fffaf0')); s.fill(s.poly([(256, 64), (273, 62), (274, 70), (256, 72)]), hexc('fffdf6')); s.fill(s.rect(239, 70, 274, 72.6), hexc('3a4a6a')); s.fill(s.rect(258, 66, 268, 67), hexc('3a4a8a')); s.glowfill(s.poly([(256, 64), (273, 62), (274, 70), (256, 72)]), hexc('fff8e8'), .35); s.lamps += [(262, 66, 70, hexc('fff0d0'), .8)]; s.fill(s.line([(268, 66), (273, 58)], 1), hexc('2a2a34')); tae(s, 110, 102, 5.2); return s
@scene
def eq_roof():
    """반쪽 지붕 위의 하얀 머리, 다섯 걸음 뒤의 맨발"""
    s = zone('zond', 6171, 74, (14, 40)); [ruin(s, x, 78, w, h, 'b1', 6172 + i, .55) for i, (x, w, h) in enumerate(((6, 30, 26), (52, 22, 38), (96, 30, 20), (290, 24, 34), (330, 34, 24), (376, 30, 40)))]; whit(s, 74, .8, 8, 6173); crys(s, [(64, 78), (58, 60), (70, 46)], 3, seed=6174); crys(s, [(388, 78), (394, 58), (384, 42)], 3, seed=6175)
    s.fill(s.poly([(40, 102), (90, 72), (282, 72), (296, 102)]), hexc('54535a')); s.fill(s.poly([(90, 72), (282, 72), (283, 74.4), (88, 74.4)]), hexc('8a898e')); [s.fill(s.line([(100 + i * 22, 74), (60 + i * 28, 102)], 1), hexc('3e3d44')) for i in range(9)]; [s.fill(s.line([(288 + i * 18, 78 + i * 3), (300 + i * 18, 100)], 2), hexc('3e3d44')) for i in range(4)]
    from scenes_main6 import sit
    sit(s, 164, 72, 5.4, HAN); eze(s, 252, 76, 5.4, d=-1); return s
@scene
def eq_field():
    """콩밭 옆의 저녁: 물 세 컵, 손바닥의 콩, 옆으로 쓰러져 잠든 사람"""
    s = zone('zond', 6181, 56, (10, 28)); [ruin(s, x, 58, w, h, 'b2', 6182 + i, .5) for i, (x, w, h) in enumerate(((0, 30, 24), (330, 28, 26), (372, 40, 36)))]; ashland(s, 58, 6183); post(s, 268, 68, 100, 32, False); field(s, 76, 306, 66, 96, 7); r = rnd(6184); [s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('e8f4ff'), .3) for x, y in zip(r.uniform(96, 290, 26), r.uniform(68, 94, 26))]
    eze(s, 206, 88, 5.2, sh=False); s.fill(s.rect(216, 62, 222, 69), hexc('b8b0a4')); [s.fill(s.rect(219 + i * 1.6, 70 + i * 4, 220 + i * 1.6, 73 + i * 4), hexc('d8ecf8')) for i in range(4)]; tae(s, 140, 100, 4.8); han(s, 264, 101, 4.8)
    y = 97; s.fill(ell(s, 338, y - 4, 15, 4.4), hexc('f8f4ea')); s.fill(s.disc(322, y - 4, 4.6), hexc('f6dcc6')); s.fill(ell(s, 320, y - 5.6, 6, 4.4) & (s.Y < y - 3), hexc('f0cc68')); s.fill(ell(s, 312, y - 2, 6, 2), hexc('7cc4dc')); s.fill(s.rect(350, y - 3, 360, y), hexc('eee4cc')); asl(s, 384, 98, 3.8); hemp(s, 60, 90, 9, 12); return s
def gtower(s, x, base_, w=34, top=6):
    """지워진 탑: 열두 층까지 돌, 그 위는 연필선"""
    ty = base_ - 50; m = s.poly([(x - w * .6, base_), (x - w * .5, ty), (x + w * .5, ty), (x + w * .6, base_)]); s.fill(m, s.C('b2')); s.fill(m & (s.X > x + w * .16), s.C('b2') * .8); s.fill(m & (s.noise(8, 3, 2, seed=int(x)) > .62), s.C('b2') * 1.14)
    for i in range(12): y = base_ - 3 - i * 4; s.fill(m & (np.abs(s.Y - y) < .5), s.C('b3')); [s.fill(s.rect(x + a * w * .22 - 1.2, y - 3, x + a * w * .22 + 1.2, y - .8), hexc('1c1c20')) or s.fill(s.rect(x + a * w * .22 - 1.6, y - 4, x + a * w * .22 + 1.6, y - 3), hexc('34343a'), .8) for a in (-1.4, 0, 1.4)]
    c = hexc('6a6a70'); [s.fill(s.line([(x + a * w * .5, ty), (x + a * w * .34, -6)], 1), c, .7, lit=False) for a in (-1, -.4, .3, 1)]; r = rnd(int(x) + 1); [s.fill(s.line([(x - w * .46, ty - 5 - i * 5), (x + w * r.uniform(.2, .5), ty - 5.6 - i * 5)], 1), c, .6 - i * .05, lit=False) for i in range(6)]
@scene
def eq_tower():
    """지워진 탑과 아래로 난 문"""
    s = zone('zon', 6191, 62); whit(s, 56, .6, 9, 6192); ashland(s, 62, 6193); gtower(s, 206, 74, 64); s.fill(ell(s, 206, 76, 58, 6), s.C('floor') * 1.1); s.fill(s.poly([(186, 62), (226, 62), (232, 80), (180, 80)]), hexc('3e3e44')); s.fill(s.poly([(190, 65), (222, 65), (227, 80), (185, 80)]), hexc('050507'), lit=False); s.fill(s.poly([(226, 60), (238, 62), (246, 82), (232, 80)]), hexc('84838a')); [s.fill(s.line([(196 + i * 9, 80), (160 + i * 46, 100)], 1), s.C('ground') * .7) for i in range(3)]; r = rnd(6194); [s.fill(s.line([(x, y), (x + (206 - x) * .06, y - 1.6)], 1), s.C('b3'), .8) for x, y in zip(r.uniform(20, 390, 130), r.uniform(70, 100, 130))]
    crys(s, [(140, 82), (150, 66), (142, 50), (156, 40)], 4, seed=6195); crys(s, [(276, 84), (264, 68), (274, 54), (262, 42)], 4, seed=6196); eze(s, 118, 94, 4.8); tae(s, 80, 100, 4.6); han(s, 100, 101, 4.6); ver(s, 306, 96, 3.9); eri(s, 328, 97, 3.9, p='closed'); mesha(s, 352, 98, 3.9); asl(s, 372, 99, 4.3); return s
@scene
def eq_breathing():
    """쏟아지는 까만 숨: 닿은 데는 바닥이 없어진다"""
    s = zone('zond', 6201, 60); ashland(s, 60, 6202); gtower(s, 60, 72, 52); n = s.noise(30, 9, 4, seed=6203); e = 148 + (n - .5) * 80 + np.sin(s.Y / 7) * 8 + (s.Y - 60) * .9; m = (s.X < e) & (s.Y > 48 + (n - .5) * 20 - np.clip(60 - s.X, 0, 60) * .0); s.fill(m, hexc('060608'), lit=False); s.fill((np.abs(s.X - e) < 3) & (s.Y > 50 + (n - .5) * 20), hexc('6a6870'), .8, lit=False); s.fill((np.abs(s.X - e + 7) < 2) & (s.Y > 54) & (n > .5), hexc('34323a'), .9, lit=False)
    crys(s, [(206, 100), (214, 82), (204, 68), (220, 58)], 5, seed=6204); crys(s, [(330, 100), (322, 84), (334, 70), (324, 62)], 5, seed=6205); eze(s, 236, 90, 5.2, d=1); hemp(s, 220, 74, 9, 13, .5); asl(s, 262, 92, 4.4); tae(s, 290, 98, 4.6); han(s, 312, 99, 4.6); mesha(s, 352, 92, 3.8); ver(s, 372, 91, 3.6); eri(s, 392, 92, 3.6, p='closed'); stakes(s, [(340 + i * 14, 62, .5) for i in range(6)], .8, seed=6206, tag=False); return s
@scene
def eq_run():
    """두 사람을 옆구리에 끼고 뛰는 맨발, 길에 남은 방패"""
    s = zone('zond', 6211, 60); ashland(s, 60, 6212); n = s.noise(30, 9, 4, seed=6213); e = 96 + (n - .5) * 70 + (s.Y - 60) * .7; m = (s.X < e) & (s.Y > 40 + (n - .5) * 24); s.fill(m, hexc('060608'), lit=False); s.fill((np.abs(s.X - e) < 3) & (s.Y > 42), hexc('6a6870'), .8, lit=False); hemp(s, 126, 84, 12, 17, .9); [s.glowfill(s.line([(124 + i * 2, 70 + i * 6), (112 - i * 3, 66 + i * 6)], 1), hexc('ffb060'), .8) for i in range(5)]; s.lamps += [(124, 80, 60, hexc('ffb060'), .8)]
    x, y, k = 262, 96, 7.0; tae(s, x - 13, y - 9, 4.4); han(s, x + 16, y - 9, 4.4); eze(s, x, y, k, sh=False); s.fill(s.rect(x - 20, y - 34, x - 4, y - 29), hexc('7c5034')); s.fill(s.rect(x + 6, y - 34, x + 24, y - 29), hexc('7c5034')); s.fill(s.rect(334, 30, 340, 92), hexc('6a5c54')); leaves(s, 338, 26, 44, 20, 6214, 40, ('7a7a78', '8e8e8c', 'a4a4a0')); r = rnd(6215); [s.fill(s.line([(x0, y0), (x0 - 16, y0)], 1), hexc('e8e8e8'), .4, lit=False) for x0, y0 in zip(r.uniform(150, 250, 14), r.uniform(56, 96, 14))]; return s
@scene
def eq_line_shake():
    """말뚝 위의 악수: 한쪽은 붉은 흙, 한쪽은 재"""
    s = Scene('eqd', 6221); s.sky(horizon=56, cloud_y=(10, 28)); redland(s, 58, 6222); tents(s, 64, 6, .7, 6223, 250, 400, .2, cols=('f6ede2', 'ecd8cc', 'f0dcd0')); K = np.clip((196 - s.X) / 14, 0, 1)[..., None]; g = (s.rgb * np.array([.3, .59, .11])).sum(-1, keepdims=True); s.rgb = s.rgb * (1 - K) + g * K * .96; [ruin(s, x, 58, w, h, 'b1', 6224 + i, .7) for i, (x, w, h) in enumerate(((8, 22, 20), (44, 18, 28), (78, 26, 16)))]; gray(s, .95, s.X > 196)
    P = [(205 + (i % 2), 62 + i * 9, .7 + i * .2) for i in range(5)]; stakes(s, P[:3], 1.2, seed=6225); eze(s, 172, 94, 6.0, sh=False); hemp(s, 146, 88, 10, 13, .5); joe(s, 240, 94, 6.0); s.fill(s.line([(181, 60), (206, 63)], 4), hexc('7c5034')); s.fill(s.line([(231, 60), (207, 63)], 4), hexc('585668')); s.fill(s.disc(206, 63, 3), hexc('6e4630')); stakes(s, P[3:], 1.2, seed=6226, rp=False); s.fill(s.rect(250, 66, 266, 76), hexc('e8dcc0')); s.fill(s.rect(250, 66, 266, 76) & (((s.X.astype(int) // 3) + (s.Y.astype(int) // 3)) % 2 == 0), hexc('6a4a38'))
    goat(s, 290, 96, 1.7, -1); tae(s, 104, 99, 4.4); han(s, 78, 100, 4.4); asl(s, 320, 97, 4.0); mesha(s, 344, 96, 3.6); ole(s, 370, 98, 3.6, arm='up'); vill(s, ((300, 82, 2.0, 'up'), (388, 82, 2.0, 'up'), (398, 84, 2.1)), 6227); return s
@scene
def eq_night():
    """물탱크 옆의 상자 둘, 가운데의 등불"""
    s = base('eqn', 6231, 62); tents(s, 70, 5, 1.0, 6232, 220, 392, .1, cols=('a89c9c', '988c94', 'b0a098')); m = s.poly([(330, 70), (339, 60), (350, 52), (361, 60), (370, 70)]); s.glowfill(m, hexc('ffc070'), .5); s.lamps += [(350, 64, 60, hexc('ffb860'), .7)]; mesha(s, 350, 71, 1.5)
    [bar_(s, x, 26, x + 42, 78, '6a6474') or s.fill(ell(s, x + 21, 26, 21, 5), hexc('8a8494')) or [bar_(s, x, y, x + 42, y + 1.4, '4a4658') for y in (40, 56, 70)] for x in (18, 66)]; boxm(s, 140, 98, 26, 16, '8a6040', False); boxm(s, 212, 98, 26, 16, '8a6040', False); lantern(s, 189, 90, 2.0, r=110); s.fill(ell(s, 189, 96, 7, 2), hexc('3a2a28')); tae(s, 152, 96, 5.0); han(s, 226, 96, 5.0); return s
@scene
def eq_end():
    """강가에서 걸어오는 사람, 언덕 위로 물러난 안개"""
    s = base('eqn', 6241, 52, True, (10, 30)); whit(s, 40, .5, 7, 6242); d = np.clip(1 - ((s.X - 250) / 60) ** 2, 0, 1) * (np.abs(s.Y - 40) < 14); s.fill(np.ones((H, W), bool), s.C('sky2') if 'sky2' in s.t else hexc('1c2340'), d * .9, lit=False); water(s, 56, 76, 6243, .5); redland(s, 76, 6244); reeds(s, 300, 400, 80, 6245, 16, '3a4a40'); mesha(s, 254, 88, 4.4, arm='up'); [s.fill(ell(s, 254 + (i % 2) * 3, 80 - i * 1.4, 1.4, .6), hexc('2c1a1c')) for i in range(3)]
    joe(s, 126, 98, 4.8); s.fill(s.rect(134, 66, 146, 74), hexc('f8f0dc')); [s.fill(s.rect(135.4, 68 + i * 2, 144, 68.8 + i * 2), hexc('5a5660')) for i in range(3)]; lantern(s, 112, 82, 1.5, r=80); tae(s, 60, 101, 4.8); han(s, 84, 102, 4.8); bar_(s, 12, 40, 44, 88, '54606a'); s.fill(s.line([(28, 40), (28, 6)], 1), hexc('8a9098')); [s.fill(s.line([(20, 14 + i * 6), (36, 12 + i * 6)], 1), hexc('8a9098')) for i in range(3)]; s.glowfill(s.rect(18, 50, 30, 60), hexc('ffc870'), .8); s.lamps += [(24, 56, 60, hexc('ffb860'), .8)]; return s

# ================================================================ 허브와 지도의 자리
def hub(theme, seed):
    s = base(theme, seed, 56); q = s.t['amb']; night = q < .7; water(s, 50, 57, seed + 1, .5); redland(s, 57, seed); stent(s, 62, 80, 58, 34, 'f4eadc' if not night else 'b0a29c'); stent(s, 128, 78, 50, 30, 'ecd8c8' if not night else 'a4968e'); tents(s, 66, 8, .7, seed + 2, 170, 400, .18, cols=('f4e8dc', 'e8d0c0', 'f0dcd0') if not night else ('a89c98', '988c90', 'a89890'))
    bar_(s, 205, 6, 206.6, 78, 'c8b8a8'); s.fill(s.line([(206, 8), (209, 36), (206, 66)], 1), hexc('e8dcd0')); [bar_(s, x, 44, x + 20, 70, '9a8a88' if not night else '5a566a') or s.fill(ell(s, x + 10, 44, 10, 3), hexc('c0b0a8' if not night else '7a7488')) for x in (344, 372)]; s.fill(s.line([(148, 58), (200, 54)], 1), hexc('e0c8a8')); [s.fill(s.rect(152 + i * 8, 57 - i * .6, 157 + i * 8, 64 - i * .6), hexc(c) * (1 if not night else .6)) for i, c in enumerate(('f0f0ea', 'c86a5a', '6a8ab0', 'e8c878', 'f0f0ea'))]
    vill(s, ((176, 86, 2.5), (188, 88, 2.3), (268, 86, 2.5, 'up'), (300, 90, 2.6), (326, 85, 2.3)), seed + 3); [fig(s, x, y, 1.6, hair='201a1c', coat=c, legs='4a3a34', skin='7a4e36') for x, y, c in ((230, 90, 'e8b848'), (238, 91, '5a8ab0'), (247, 89, 'd05a4a'))]; [goat(s, x, y, k, d) for x, y, k, d in ((150, 92, 1.4, 1), (360, 92, 1.4, -1), (384, 95, 1.6, -1))]
    bar_(s, 84, 84, 108, 86, '9a7050'); [bar_(s, x, 86, x + 2, 94, '7a5438') for x in (86, 104)]; s.fill(ell(s, 96, 82, 5, 2.4), hexc('4a4442')); steam_(s, 96, 78, 4, .4); joe(s, 216, 92, 3.0)
    if q < .9: [lantern(s, x, y, 1.2, r=48) for x, y in ((62, 58), (128, 58), (290, 70), (212, 60))]
    return s
@scene
def eq_hub_day():
    """경계 기지의 낮: 흰 천막, 깃발 없는 깃대, 염소"""
    return hub('eqd', 6301)
@scene
def eq_hub_eve():
    """경계 기지의 저녁"""
    return hub('eqe', 6301)
@scene
def eq_hub_night():
    """경계 기지의 밤"""
    return hub('eqn', 6301)
def troom(seed, white):
    s = Scene('eqd', seed); c = 'f6f0e8' if white else 'e8d6c4'; s.fill(np.ones((H, W), bool), hexc(c)); s.fill(s.poly([(0, 0), (W, 0), (W, 26), (205, -4), (0, 26)]), hexc(c) * 1.05); [s.fill(s.line([(205, -6), (x, 78)], 1), hexc(c) * .86) for x in range(-150, 600, 50)]; s.fill((s.noise(40, 10, 3, seed=seed) > .62) & (s.Y > 40), hexc('e8a890' if white else 'c89a80'), .35); redland(s, 78, seed, 'floor', .6)
    s.fill(s.poly([(300, 22), (352, 22), (366, 80), (292, 80)]), hexc('f8e4c4')); s.fill(s.poly([(300, 22), (352, 22), (354, 44), (298, 44)]), hexc('b4d4d4')); s.fill(s.poly([(293, 72), (364, 70), (366, 80), (292, 80)]), hexc('bc6440')); s.fill(s.poly([(288, 80), (302, 22), (296, 18), (276, 80)]), hexc(c) * .9); return s
@scene
def eq_room_t():
    """왼쪽 천막: 접이침대와 벽돌 반 장, 못에 걸린 등"""
    s = troom(6311, False); s.fill(s.poly([(60, 70), (190, 66), (196, 72), (62, 77)]), hexc('6a7a5c')); s.fill(s.poly([(64, 62), (92, 61), (94, 69), (66, 70)]), hexc('f4eee0')); s.fill(s.poly([(96, 63), (190, 60), (194, 69), (96, 71)]), hexc('4a6a8a')); [s.fill(s.line([(x, 74), (x + 10, 90)], 2) | s.line([(x + 10, 74), (x, 90)], 2), hexc('8a7a68')) for x in (72, 172)]; bar_(s, 180, 88, 190, 92, 'b85a40'); s.fill(s.line([(212, 34), (226, 86)], 2), hexc('2a2a34')); s.fill(s.line([(209, 26), (212, 36)], 3), hexc('b8865a')); lantern(s, 236, 34, 1.6, r=70, cord=26); stk(s, 34, 92, 1.3); goat(s, 330, 78, 1.5, -1); boxm(s, 236, 92, 30, 18, 'a87c50'); s.fill(s.rect(244, 66, 252, 74), hexc('8ab0c0')); return s
@scene
def eq_room_h():
    """오른쪽 천막: 분홍이 되어 가는 하얀 천"""
    s = troom(6321, True); s.fill(s.poly([(70, 70), (200, 66), (206, 72), (72, 77)]), hexc('8a8a90')); s.fill(s.poly([(74, 62), (102, 61), (104, 69), (76, 70)]), hexc('ffffff')); s.fill(s.poly([(106, 63), (200, 60), (204, 69), (106, 71)]), hexc('f0ecec')); [s.fill(s.line([(x, 74), (x + 10, 90)], 2) | s.line([(x + 10, 74), (x, 90)], 2), hexc('8a7a68')) for x in (82, 182)]; [s.fill(ell(s, 150 + i * 14, 16 + (i % 2) * 3, 2.4, 1.6), hexc('d08a74'), .7) for i in range(2)]; s.fill(s.poly([(228, 40), (246, 40), (252, 78), (222, 78)]), hexc('23242e')); s.fill(s.rect(230, 36, 244, 38), hexc('8a7a68')); boxm(s, 250, 92, 28, 16, 'a87c50', False); s.fill(s.rect(258, 68, 268, 76), hexc('f8f4ea')); s.fill(s.disc(274, 75, 2), hexc('d8a840')); goat(s, 128, 92, 1.4, 1, c='f0e6d8'); s.fill(s.rect(324, 40, 326, 70), hexc('b8302a')); return s
@scene
def eq_office():
    """구호 사무소: 달력 열아홉 권, 책상 하나, 의자 하나"""
    s = troom(6331, False); [bar_(s, 22 + (i % 10) * 24, 10 + (i // 10) * 22, 40 + (i % 10) * 24, 28 + (i // 10) * 22, 'fbf6ea') or bar_(s, 22 + (i % 10) * 24, 10 + (i // 10) * 22, 40 + (i % 10) * 24, 14 + (i // 10) * 22, 'b84038' if i == 18 else '8a8a94') or [s.fill(s.rect(24 + (i % 10) * 24 + a * 5, 16.6 + (i // 10) * 22 + b * 3.6, 26.4 + (i % 10) * 24 + a * 5, 18 + (i // 10) * 22 + b * 3.6), hexc('b0a898')) for a in range(3) for b in range(3)] for i in range(19)]; [s.fill(np.abs(np.hypot(s.X - (244 + a * 5), s.Y - 47.4) - 1.8) < .7, hexc('d03030'), lit=False) for a in range(0)]; [s.fill(np.abs(np.hypot(s.X - (217.4 + a * 5), s.Y - 39.4) - 2.2) < .7, hexc('d03030'), lit=False) for a in range(2)]
    bar_(s, 120, 66, 216, 70, '8a5a3c'); [bar_(s, x, 70, x + 4, 92, '6a4430') for x in (124, 208)]; s.fill(s.rect(134, 58, 152, 66), hexc('e8dcc0')); s.fill(s.rect(134, 58, 152, 66) & (((s.X.astype(int) // 3) + (s.Y.astype(int) // 2)) % 2 == 0), hexc('6a4a38')); boxm(s, 176, 66, 24, 12, '5a4030', False); s.fill(s.rect(158, 60, 166, 66), hexc('d8c098')); joe(s, 232, 94, 4.4); bar_(s, 88, 74, 108, 77, '9a7050'); bar_(s, 88, 54, 91, 92, '9a7050'); bar_(s, 105, 77, 108, 92, '9a7050'); return s
@scene
def eq_school():
    """천막 학교: 바퀴 달린 칠판, 키 재는 기둥"""
    s = troom(6341, False); blackb(s, 60, 66, 92, 44); [s.fill(s.disc(x, 78, 4), hexc('3a3434')) or s.fill(s.disc(x, 78, 1.6), hexc('b8a898')) for x in (68, 144)]; [bar_(s, x, 66, x + 2, 76, '8a5a3c') for x in (67, 143)]; bar_(s, 200, 0, 207, 84, '9a7050'); [s.fill(s.rect(200, 14 + i * 4.4, 200 + (5 if i % 3 else 7), 15 + i * 4.4), hexc('2a2220')) for i in range(15)]; [s.fill(s.rect(209, 18 + i * 8.8, 216 + (i % 3) * 3, 19 + i * 8.8), hexc('5a4a40'), .8) for i in range(6)]
    [bar_(s, x, 88, x + 40, 90, 'a87c50') for x in (40, 96, 152, 236)]; r = rnd(6342); [fig(s, 46 + i * 14.6, 98 + (i % 2) * 2, 2.3, hair='201a1c', coat=VIL[int(r.integers(7))], legs='4a3a34', skin='7a4e36', arm='up' if i % 4 == 1 else None) for i in range(17)]; fig(s, 172, 84, 4.0, hair='201a1c', coat='d8a848', legs='4a3a5a', skin='7a4e36', arm='out'); return s
@scene
def eq_mess():
    """식당 천막: 콩 솥, 긴 의자, 메뉴 칠판"""
    s = troom(6351, False); [s.fill(ell(s, x, 58, 24, 7), hexc('3a3634')) or s.fill(s.rect(x - 24, 58, x + 24, 74), hexc('2e2a2a')) or s.fill(ell(s, x, 57, 20, 5), hexc('b88458')) or s.fill(ell(s, x, 57, 20, 5) & (s.noise(3, 2, 2, seed=x) > .56), hexc('6a4030')) or steam_(s, x - 6, 48, 7, .5) or steam_(s, x + 8, 50, 6, .4) or s.glowfill(s.rect(x - 18, 76, x + 18, 80), hexc('ff8a40'), .8) for x in (62, 128)]; s.lamps += [(95, 76, 90, hexc('ff9a50'), .6)]; blackb(s, 172, 46, 54, 34); fig(s, 96, 80, 5.0, hair='201a1c', coat='f4eee0', legs='4a3a34', skin='7a4e36', arm='out')
    [bar_(s, 170 + j * 8, 78 + j * 10, 300 + j * 40, 81 + j * 10, 'a87c50') for j in range(2)]; [s.fill(s.disc(186 + i * 9, 77 - (i % 2), 1.8), hexc(c)) for i, c in enumerate(('d03a30', 'e8b838', '3a7ab0', 'd0d0d0', '3a8a5a', 'd03a30', 'e8b838'))]; [s.fill(ell(s, 210 + i * 32, 86, 6, 2), hexc('f0e8d8')) or s.fill(ell(s, 210 + i * 32, 85.4, 4, 1.2), hexc('9a6040')) for i in range(4)]; goat(s, 372, 96, 1.7, -1); return s
@scene
def eq_clinic():
    """검은 진료소: 달걀 바구니, 양산, 옆은 염소 우리"""
    s = base('eqd', 6361, 54); stent(s, 128, 86, 150, 74, '34323a', False); s.fill(s.poly([(104, 86), (128, 34), (152, 86)]), hexc('1a181e')); s.fill(s.poly([(104, 86), (118, 50), (94, 84)]), hexc('4a4852')); bar_(s, 176, 40, 236, 58, 'f4ecdc'); s.fill(ell(s, 188, 49, 4.4, 5.6), hexc('e8c8a0')); [s.fill(s.rect(198, 44 + i * 5, 230 - i * 8, 46 + i * 5), hexc('3a3440')) for i in range(2)]; bar_(s, 204, 58, 207, 88, '8a5a3c'); eri(s, 128, 90, 5.0); s.fill(ell(s, 166, 90, 13, 5), hexc('b48a54')); [s.fill(ell(s, 157 + (i % 5) * 4.6, 86 - (i // 5) * 3, 2.6, 3.2), hexc('f8ecd8')) for i in range(8)]
    [bar_(s, 262 + i * 24, 62, 265 + i * 24, 92, '9a7050') for i in range(7)]; [bar_(s, 260, y, W, y + 2, 'a87c50') for y in (68, 78)]; [goat(s, x, y, k, d) for x, y, k, d in ((290, 90, 1.9, -1), (336, 91, 1.8, 1), (380, 90, 1.9, -1))]; vill(s, ((222, 96, 3.0), (242, 97, 3.0), (30, 94, 2.8), (12, 95, 2.8)), 6362); return s
@scene
def eq_radio():
    """무전실: 고무줄로 묶은 안테나, 헤드폰, 모래시계"""
    s = Scene('eqn', 6371); s.fill(np.ones((H, W), bool), hexc('5a6470')); [s.fill(s.rect(x, 0, x + 2, 74), hexc('48525e')) for x in range(6, W, 14)]; s.fill(s.rect(0, 74, W, H), hexc('4a3c3c')); bar_(s, 270, 14, 344, 50, '0c1430'); [s.fill(s.rect(x, y, x + 1, y + 1), hexc('e8ecff'), lit=False) for x, y in ((280, 20), (296, 30), (310, 18), (330, 26), (322, 40), (286, 42))]; s.fill(s.line([(306, 50), (306, 16)], 2), hexc('8a9098')); [s.fill(s.line([(296, 22 + i * 6), (316, 20 + i * 6)], 1), hexc('8a9098')) for i in range(3)]; s.fill(s.rect(304, 32, 309, 35), hexc('d05a4a'))
    bar_(s, 60, 62, 250, 66, '8a5a3c'); [bar_(s, x, 66, x + 5, 96, '6a4430') for x in (66, 240)]; bar_(s, 84, 30, 164, 62, '2e3c34'); [s.fill(s.disc(x, 50, 5), hexc('c8c4b4')) or s.fill(s.line([(x, 50), (x + 2, 46)], 1), hexc('2a2a2a')) for x in (98, 114, 130)]; s.glowfill(s.rect(92, 35, 136, 43), hexc('ffc870'), .8); s.fill(s.line([(118, 43), (122, 35)], 1), hexc('c03030')); [s.glowfill(s.disc(146 + i * 6, 38, 1.5), hexc(c), .9) for i, c in enumerate(('ff5a40', '6af08a', 'ffd060'))]; bar_(s, 142, 45, 160, 58, '1c2420'); s.fill(np.abs(np.hypot((s.X - 188) / 1.0, (s.Y - 56) / .9) - 8) < 1.4, hexc('2a2a34')); [s.fill(ell(s, x, 60, 3, 4), hexc('3a3a46')) for x in (180, 196)]
    from scenes_main13 import hourg
    hourg(s, 222, 62, 12, 20); lantern(s, 210, 20, 1.6, r=130, cord=30); s.lamps += [(120, 40, 80, hexc('ffc070'), .7)]; bar_(s, 140, 76, 168, 80, '9a7050'); [bar_(s, x, 80, x + 3, 98, '7a5438') for x in (142, 163)]; [bar_(s, 20, 20 + i * 14, 54, 22 + i * 14, '8a7a68') or [bar_(s, 22 + j * 8, 12 + i * 14, 28 + j * 8, 20 + i * 14, ('d8c8a0', 'a85a48', '5a7a90', 'c8b080')[(i + j) % 4]) for j in range(4)] for i in range(4)]; return s
@scene
def eq_hangar():
    """회색 창고: 여러 나라의 상자 벽, 맨 밑의 물통"""
    s = Scene('eqd', 6381); s.fill(np.ones((H, W), bool), hexc('b4a89c')); [s.fill(s.line([(205, -30), (x, 74)], 1), hexc('988c82')) for x in range(-300, 720, 36)]; redland(s, 74, 6382, 'floor', .4); s.fill(s.rect(0, 8, 118, 74), hexc('f4dcc0')); s.fill(s.rect(0, 8, 118, 34), hexc('a8ccd0')); s.fill(s.rect(0, 60, 118, 74), hexc('bc6440')); plane(s, 40, 78, .56, 1); bar_(s, 116, 4, 122, 78, '8a7c72'); r = rnd(6383); F = (('3a5aa8', 'f4f4f4'), ('d04038', 'f0d060'), ('f4f4f4', 'd04038'), ('3a8a5a', 'f4f4f4'), ('2a3a6a', 'd04038'), ('d8d8d8', '3a6ab0'))
    for j in range(4):
        for i in range(8 - j % 2): x, y = 214 + i * 24 + (j % 2) * 10 + r.uniform(-1, 1), 92 - j * 17; boxm(s, x, y, 22, 16, ('c89a64', 'b88a5c', 'd0a878', 'a8a094')[int(r.integers(4))], False); a, b = F[int(r.integers(6))]; bar_(s, x + 4, y - 12, x + 18, y - 5, a); bar_(s, x + 4, y - 9.6, x + 18, y - 7.4, b)
    [s.fill(s.rect(204 + i * 26, 92, 224 + i * 26, 101), hexc('6aa0c0')) or s.fill(s.rect(204 + i * 26, 92, 224 + i * 26, 93.4), hexc('a8d4e4')) for i in range(8)]; asl(s, 166, 96, 5.2); [goat(s, x, y, k, d) for x, y, k, d in ((130, 92, 1.7, 1), (104, 97, 1.9, 1), (196, 98, 1.6, -1))]; return s
@scene
def eq_river():
    """우방기강 빨래터: 흙빛 강, 납작한 돌, 널린 빨래"""
    s = base('eqd', 6391, 40, True, (8, 22)); water(s, 42, 78, 6392, .6); redland(s, 78, 6393); n = np.sin(s.X / 40) * 1.6; s.fill((s.Y > 38 + n) & (s.Y < 43 + n), hexc('8a9a5c')); [tree(s, x, 42, h, 6394 + i) for i, (x, h) in enumerate(((30, 20), (90, 16), (250, 18), (330, 22)))]; felucca(s, 268, 58, .5, 1, .2, False); vill(s, ((120, 44, 1.2, 'up'), (130, 44, 1.2)), 6395); tree(s, 372, 92, 74, 6396)
    [s.fill(ell(s, x, y, a, b), hexc('a89888')) or s.fill(ell(s, x, y - 1.4, a * .8, b * .6), hexc('c8b8a4')) for x, y, a, b in ((70, 82, 18, 5), (126, 80, 15, 4.4), (180, 84, 19, 5))]; [s.fill(s.poly([(x - 8, y), (x + 8, y - 1), (x + 9, y + 3), (x - 7, y + 4)]), hexc(c)) for x, y, c in ((70, 77, 'f0b8a8'), (126, 75, 'e8e4dc'), (180, 79, '8ab0c8'))]; vill(s, ((54, 92, 3.0, 'out'), (110, 90, 2.9, 'out'), (200, 95, 3.1)), 6397); rope(s, 230, 46, 340, 44, 4, 'e8dcc8'); bar_(s, 229, 44, 231, 92, '8a5a3c'); [s.fill(s.rect(238 + i * 15, 48 + (2 - abs(i - 3)) * .8, 249 + i * 15, 64 + (i % 2) * 4), hexc(c)) for i, c in enumerate(('f8f4ec', 'f0c0b0', '5a7ab0', 'e8c060', 'f8f4ec', 'c86050', 'f4e0d8'))]; mesha(s, 352, 98, 3.4); return s
@scene
def eq_market():
    """국경 시장: 돈을 안 받는 좌판들, 분홍 소금"""
    s = base('eqd', 6401, 52); tents(s, 58, 7, .6, 6402, 10, 400, .3, cols=('f0d0b0', 'e0b8a0', 'f4e4d0'))
    for i, (x, c) in enumerate(((56, 'd05a48'), (152, 'e8b048'), (254, '4a8a9a'), (352, 'c87a9a'))): bar_(s, x - 38, 38, x - 36, 88, '8a5a3c'); bar_(s, x + 36, 38, x + 38, 88, '8a5a3c'); m = s.poly([(x - 44, 42), (x - 34, 28), (x + 34, 28), (x + 44, 42)]); s.fill(m, hexc(c)); s.fill(m & (((s.X - x + 200).astype(int) // 8) % 2 == 0), hexc('f8f0e0')); bar_(s, x - 38, 70, x + 38, 76, 'b07c50'); bar_(s, x - 36, 76, x + 36, 90, '8a5a3c')
    s.fill(s.poly([(20, 70), (34, 56), (50, 70)]), hexc('f4b8b0')); s.fill(s.poly([(54, 70), (66, 60), (80, 70)]), hexc('f8d0c8')); [s.fill(ell(s, 122 + (i % 6) * 11, 67 - (i // 6) * 4, 5, 3.4), hexc('e8c040')) for i in range(10)]; [s.fill(s.rect(224 + i * 10, 62, 232 + i * 10, 70), hexc(('f8f8f0', 'c8e0d0', 'f0d8e0')[i % 3])) for i in range(6)]; [s.fill(s.disc(322 + i * 8, 68, 2.4), hexc(('d04038', 'f0d060', '3a6ab0', 'f4f4f4')[i % 4])) for i in range(8)]
    fig(s, 40, 69, 3.4, hair='d8d4d0', coat='8a4a6a', legs='4a3a34', skin='6a4430'); vill(s, ((96, 97, 3.3), (118, 99, 3.4, 'out'), (204, 97, 3.3), (300, 98, 3.4, 'out'), (322, 96, 3.2), (396, 98, 3.3), (150, 69, 3.0), (256, 69, 3.0), (350, 69, 3.0)), 6403); [fig(s, x, 100, 2.1, hair='201a1c', coat=c, legs='4a3a34', skin='7a4e36') for x, c in ((180, 'e8b848'), (232, '5a8ab0'))]; goat(s, 272, 99, 1.5, 1, down=True); return s

def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(S14); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S14[n]().finish(os.path.join(out, n + '.png'), ncolors=232); print('ok', n)
if __name__ == '__main__': main()
