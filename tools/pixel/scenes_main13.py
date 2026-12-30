# 본 게임 13챕터 장소 그림. 사용: python3 tools/pixel/scenes_main13.py <폴더> [이름 …]
# 색으로 묶는다: 밤의 캠프 = 남색 + 금 / 탑 안 = 내려가는 금빛 모래, 올라가는 자흑 모래 / 서울 = 비 회색에 켜진 창만 노랗다
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main2 import HANJ
from scenes_main3 import yuan
from scenes_main4 import ver, hs, SOM
from scenes_main5 import seo, SEO
from scenes_main6 import fog, water, streak, steam_
from scenes_main8 import asl as asl8
from scenes_main9 import bar_, ell, boxm, floor_
from scenes_main10 import tae, han, tree, leaves
from scenes_main11 import lamp_, wet, umb, rainwin, books, tcup, brick
from scenes_main12 import mesha, naser, tariq, nadia, cat, dove, ctower, cairo, stent, tents, fogwall, dunes, arch, lantern, truck
import kit
S13 = {}
def scene(f): S13[f.__name__] = f; return f

kit.TH.update({
 'cmp': dict(sky=[(0, '0c1436'), (28, '1c2a58'), (50, '4a4a70'), (64, 'c08a5c'), (90, 'f0c070')], glow=(205, 62, 'ffc070', .26), moon=(352, 14, 5), stars=70,
             cloud=('1a2448', '6a6480'), haze='4a4a68', amb=.62, ambc=(.98, .98, 1.06), lamp='ffc870', win='ffd080', sea=('0c1838', '2c3c64', 'ffd080'),
             b1='54587a', b2='343a5c', b3='1c2240', ground='6a6068', wall='7a7088', wall2='5a5470', floor='5a5264', ceil='181c38', trim='e8b850'),
 'hgg': dict(sky=[(0, 'f8e0a0'), (90, 'e0b060')], glow=(205, 40, 'ffe8a0', .3), moon=None, stars=0, cloud=('e8c880', 'fff0c0'), haze='f0d090', amb=.94, ambc=(1.04, 1.0, .90),
             lamp='ffe098', win='ffe8b0', sea=('a07830', 'd0a850', 'fff0c0'), b1='d8ac60', b2='b88a44', b3='8a6430', ground='d8b068', wall='d8b068', wall2='b89048', floor='c49c54', ceil='8a6834', trim='f0d080'),
 'hgr': dict(sky=[(0, '1c060c'), (90, '4a1218')], glow=(205, 40, 'd04038', .14), moon=None, stars=0, cloud=('2a0a10', '5a1a20'), haze='4a1a1e', amb=.62, ambc=(1.06, .92, .94),
             lamp='ff9a70', win='ffc090', sea=('200a10', '5a1c22', 'ff9a80'), b1='6a2a30', b2='4a1a20', b3='2a0e14', ground='5a2428', wall='5a262c', wall2='40181e', floor='4c2026', ceil='1c0a0e', trim='c8705c'),
 'rnd': dict(sky=[(0, '7c8a98'), (40, '9aa6b0'), (90, 'c0c8cc')], glow=(205, 40, 'e0e8ec', .1), moon=None, stars=0, cloud=('6a7886', 'a8b4bc'), haze='a4b0b8', amb=.90, ambc=(.96, 1.0, 1.05),
             lamp='ffd890', win='ffe0a0', sea=('5c6c70', '8a989a', 'e0e8e8'), b1='8a96a2', b2='6c7886', b3='4c5866', ground='7a868e', wall='b0b4b4', wall2='8c9296', floor='7c8086', ceil='9aa0a4', trim='4a6a7a'),
 'rne': dict(sky=[(0, '3a4658'), (40, '5c6878'), (90, '98948e')], glow=(110, 62, 'ffc890', .2), moon=None, stars=0, cloud=('34404e', '6c7682'), haze='68727e', amb=.76, ambc=(.96, .99, 1.05),
             lamp='ffd080', win='ffd890', sea=('3a4850', '687880', 'ffd8a0'), b1='5e6a7a', b2='444f60', b3='2e3846', ground='525e6a', wall='7c7c80', wall2='5c6068', floor='54585e', ceil='4a5058', trim='4a6a7a'),
 'rnn': dict(sky=[(0, '10161f'), (40, '1c2632'), (90, '3a4654')], glow=(205, 66, 'ffc080', .12), moon=None, stars=0, cloud=('0e141c', '2c3642'), haze='2c3844', amb=.60, ambc=(.96, .99, 1.06),
             lamp='ffd080', win='ffd890', sea=('10181e', '2c3a42', 'ffd090'), b1='38444f', b2='26303c', b3='161e28', ground='36404a', wall='4e5258', wall2='383e46', floor='3a3e46', ceil='1c2028', trim='4a6a7a'),
})
GO, RE = 'f0c860', '9a2c34'
ERI = dict(hair='f4f2f6', coat='f4f1ec', legs='23232b', skin='f0dccc', vivid=True)     # 에리네스: 하얀 머리, 흰 가운, 검은 셔츠와 검은 장갑
GOC = dict(hair='1c1a1e', coat='7a4a2c', legs='34302e', skin='d8a880')                   # 고철웅: 검은 두건, 앞치마
RAV = dict(hair='2a1c1a', coat='f0e6d0', legs='6a5a48', skin='a8703c')                   # 라비: 짙은 곱슬머리, 크림색 셔츠
SOL = dict(hair='1c1a20', coat='a89468', legs='6a5c44', skin='b08058')                   # 전선의 병사

def para(s, x, y, r, closed=False):
    """레이스 달린 하얀 양산"""
    if closed: s.fill(s.poly([(x - 1.4, y - r * 1.2), (x + 1.4, y - r * 1.2), (x + .8, y), (x - .8, y)]), hexc('f8f6f0')); s.fill(s.rect(x - .5, y, x + .5, y + r * .5), hexc('8a7a6a')); return
    m = ell(s, x, y, r, r * .62) & (s.Y < y); s.fill(m, hexc('faf8f2')); s.fill(m & (s.X > x + r * .3), hexc('dcd8d4')); [s.fill(ell(s, x, y, r * q, r * .62) & (s.Y < y) & ~ell(s, x, y, r * q - 1, r * .62), hexc('c8c4c4')) for q in (.36, .72)]
    n = max(4, int(r / 2.2)); [s.fill(s.disc(x - r + (i + .5) * 2 * r / n, y, r / n * .9), hexc('ffffff' if i % 2 else 'eae6e4')) for i in range(n)]; s.fill(s.rect(x - .5, y, x + .5, y + r * .95), hexc('8a7a6a')); s.fill(s.rect(x - .5, y - r * .74, x + .5, y - r * .58), hexc('8a7a6a'))
def eri(s, x, y, k, p='open', side=1, **kw):
    if p == 'open': para(s, x + side * 1.6 * k, y - 8.6 * k, 5.4 * k)
    fig(s, x, y, k, **ERI, **kw); s.fill(s.rect(x - .6 * k, y - 6.9 * k, x + .6 * k, y - 4.4 * k), hexc('1c1c24')); [s.fill(s.disc(x + a * 1.9 * k, y - 3.5 * k, .75 * k), hexc('16161c')) for a in (-1, 1)]; s.fill(s.rect(x - .8 * k, y - 8 * k, x + 1 * k, y - 7.7 * k), hexc('4a3a40'), lit=False)
    if p == 'closed': para(s, x + side * 2.3 * k, y - .4 * k, 4.2 * k, True)
def asl(s, x, y, k, rib=False, **kw):
    asl8(s, x, y, k, True, **kw)
    if rib: s.fill(s.rect(x + 1.3 * k, y - 5.2 * k, x + 2.5 * k, y - 4.4 * k), hexc('ff5a9c'), lit=False); [s.fill(s.poly([(x + 1.9 * k, y - 4.8 * k), (x + (1.9 + d * 1.7) * k, y - 5.9 * k), (x + (1.9 + d * 1.7) * k, y - 4 * k)]), hexc('ff7ab4'), lit=False) for d in (-1, 1)]
def shield(s, x, y, r, glow=1.0):
    """가운데에 마석이 박힌 둥근 방패"""
    s.fill(s.disc(x, y, r), hexc('d8a840')); s.fill(s.disc(x, y, r * .84), hexc('f4e8d0')); s.fill(s.disc(x, y, r * .6), hexc('c8584a')); s.fill(s.disc(x, y, r * .4), hexc('d8a840')); s.glowfill(s.disc(x, y, r * .28), hexc('fff0a0'), glow); glow and s.lamps.append((x, y, r * 5, hexc('ffd880'), .7 * glow))
def hourg(s, x, y, w, h, c=GO, up=False, fill=.5, tilt=0.0, frame='c89a50', a=1.0):
    """모래시계. up이면 모래가 위로 올라간다. y는 바닥"""
    co, si = np.cos(tilt), np.sin(tilt); cy = y - h / 2; X = (s.X - x) * co + (s.Y - cy) * si; Y = -(s.X - x) * si + (s.Y - cy) * co; hw = w / 2; hh = h / 2; q = np.abs(Y) / (hh * .86); g = (np.abs(X) < hw * .8 * np.clip(q, .10, 1) ** .8) & (q < 1); s.fill(g, hexc('dce8e4'), .42 * a)
    lv = 1 - fill; top = g & (Y < 0) & (q < (1 - lv * .9)); bot = g & (Y > 0) & (q > lv * .9 + .1); col = hexc(c); s.glowfill(top if not up else top | (g & (Y < 0) & (q > .55)), col, .30); s.glowfill(bot, col, .30); s.glowfill(g & (np.abs(X) < max(.6, w * .03)), col, .6)
    e = (np.abs(X) < hw) & (np.abs(Y) < hh) & (np.abs(Y) > hh * .86); s.fill(e, hexc(frame)); s.fill(e & (Y < -hh * .93) | e & (Y > 0) & (Y < hh * .91), hexc(frame) * 1.25); s.fill((np.abs(np.abs(X) - hw * .88) < max(.6, w * .035)) & (np.abs(Y) < hh * .9), hexc(frame) * .85)
GL = {'man': ('.11..', '.11..', '1111.', '.11.1', '.11..', '1..1.'), 'bird': ('.1...', '111..', '.111.', '.1111', '..1..', '.11..'), 'eye': ('.....', '.111.', '11.11', '.111.', '.1...', '..1..'), 'sun': ('.....', '.111.', '1.1.1', '11111', '.111.', '.....'),
      'wheat': ('1.1.1', '.111.', '1.1.1', '.111.', '..1..', '..1..'), 'wave': ('.....', '1.1.1', '.1.1.', '.....', '1.1.1', '.1.1.'), 'ankh': ('.11..', '1..1.', '.11..', '1111.', '.11..', '.11..'), 'jar': ('.11..', '.11..', '1111.', '1111.', '.11..', '.11..'), 'fire': ('..1..', '.11..', '.111.', '11.11', '1.1.1', '.111.'), 'foot': ('1....', '1....', '1....', '1....', '1111.', '11111')}
def glyph(s, n, x, y, k, col, a=.9, m=None, lit=True):
    for j, row in enumerate(GL[n]):
        for i, c in enumerate(row):
            if c == '1': q = s.rect(x + i * k, y + j * k, x + (i + 1) * k, y + (j + 1) * k); s.fill(q if m is None else q & m, hexc(col), a, lit=lit)
def mural(s, x0, y0, x1, y1, seed, c, k=1.0, a=.75, cols=None):
    """벽화: 두 줄 사이에 그림 글자가 이어진다"""
    r = rnd(seed); names = list(GL); y = y0 + 2
    while y + 6 * k < y1:
        s.fill(s.rect(x0, y - 1.6, x1, y - .8), hexc(c), a * .7); x = x0 + r.uniform(0, 3)
        while x + 5 * k < x1: glyph(s, names[int(r.integers(len(names)))], x, y, k, (cols or (c,))[int(r.integers(len(cols or (c,))))], a); x += (6 + r.uniform(0, 1.4)) * k
        y += 9 * k
def hall(s, bx0=108, by0=12, bx1=302, by1=62, tile=True, grain=.12, seed=1):
    """탑 안의 돌방: 뒷벽, 두 옆벽, 바닥, 천장"""
    s.fill(np.ones((H, W), bool), s.C('ceil')); s.fill(s.rect(bx0, by0, bx1, by1), s.C('wall')); s.fill(s.poly([(0, -8), (bx0, by0), (bx0, by1), (0, H - 6)]), s.C('wall2')); s.fill(s.poly([(W, -8), (bx1, by0), (bx1, by1), (W, H - 6)]), s.C('wall2') * .92); fl = s.poly([(bx0, by1), (bx1, by1), (W, H - 6), (W, H), (0, H), (0, H - 6)]); s.fill(fl, s.C('floor'))
    st = s.noise(18, 6, 3, seed=seed); s.rgb *= (1 - grain * .5 + grain * st)[..., None]
    if tile: cx = (bx0 + bx1) / 2; [s.fill(s.line([(cx + i * (bx1 - bx0) / 10, by1), (cx + i * W / 6.4, H)], 1) & fl, s.C('floor') * .78) for i in range(-9, 10)]; [s.fill(s.rect(0, y, W, y + 1) & fl, s.C('floor') * .78) for y in (by1 + 3, by1 + 8, by1 + 16, by1 + 27)]
    [s.fill(s.line([(0, -8 + (H + 2) * q), (bx0, by0 + (by1 - by0) * q)], 1) | s.line([(W, -8 + (H + 2) * q), (bx1, by0 + (by1 - by0) * q)], 1), s.C('wall2') * .8) for q in (.2, .4, .6, .8)]; s.fill(s.rect(bx0, by1 - 1.4, bx1, by1), s.C('wall2') * .7); s.fill(s.rect(bx0, by0, bx1, by0 + 1.2), s.C('trim')); return fl
def thread(s, x, y0, y1, c, w=1.2, k=.7, up=False, seed=1):
    """실처럼 흐르는 모래"""
    n = s.noise(3, 9, 2, seed=seed); m = s.rect(x - w / 2, y0, x + w / 2, y1); s.glowfill(m & (n > .34), hexc(c), k); s.fill(m & (n > .62), hexc('fff4d0' if c == GO else 'e0685c'), .8, lit=False); e = y0 if up else y1; s.fill(ell(s, x, e, w * 3.4, w * 1.1), hexc(c), .9)
def motes(s, n, box, c, seed=1, k=.8, sz=1): r = rnd(seed); [s.glowfill(s.rect(x, y, x + sz, y + sz), hexc(c), k * f) for x, y, f in zip(r.uniform(box[0], box[2], n), r.uniform(box[1], box[3], n), r.uniform(.4, 1, n))]
def soldier(s, x, y, k, c='a89468', **kw): fig(s, x, y, k, **dict(SOL, coat=c), **kw); s.fill(s.rect(x - 1.4 * k, y - 9 * k, x + 1.4 * k, y - 8.3 * k), hexc('c8b480'))
def plane(s, x, y, k, d=1):
    """배가 집채만 한 수송기, 꼬리에 사자"""
    P = lambda pts: s.poly([(x + a * d * k, y + b * k) for a, b in pts]); q = s.t['amb'] < .8; g, gd = hexc('8a90a4' if q else 'c4ccd0'), hexc('5c627c' if q else '98a2a8'); m = ell(s, x, y - 13 * k, 60 * k, 10 * k); s.fill(m, g); s.fill(m & (s.Y > y - 11 * k), gd); s.fill(m & (s.Y < y - 20 * k), g * 1.18)
    s.fill(P([(-56, -14), (-68, -40), (-52, -40), (-36, -18)]), gd); s.fill(P([(-72, -39), (-46, -39), (-48, -36), (-70, -36)]), g); s.fill(s.disc(x - 57 * d * k, y - 29 * k, 4.2 * k), hexc('e8b040')); s.fill(s.disc(x - 57 * d * k, y - 29 * k, 2.4 * k), hexc('f8e4b0')); s.fill(P([(-14, -19), (26, -20), (34, -23), (34, -21), (24, -15), (-12, -14)]), gd)
    [s.fill(ell(s, x + a * d * k, y - 12 * k, 6 * k, 2.6 * k), hexc('3c4258')) for a in (6, 24)]; [s.glowfill(ell(s, x + (46 + i * 4) * d * k, y - 16 * k, 1.4 * k, 1.2 * k), hexc('ffe0a0'), .5) for i in range(3)]; [s.fill(s.rect(x + a * d * k - 2 * k, y - 4 * k, x + a * d * k + 2 * k, y), hexc('1c1e28')) for a in (-10, 4, 40)]
def camel(s, x, y, k, d=1, c='b8905c'):
    s.fill(ell(s, x, y - 9 * k, 8 * k, 4 * k), hexc(c)); s.fill(ell(s, x - d * 1 * k, y - 12.6 * k, 3.6 * k, 3.4 * k), hexc(c) * 1.06); [s.fill(s.rect(x + a * k, y - 7 * k, x + (a + 1.4) * k, y), hexc(c) * .86) for a in (-6, -4, 3, 5)]; s.fill(s.line([(x + d * 7 * k, y - 9 * k), (x + d * 10 * k, y - 9.6 * k), (x + d * 11 * k, y - 16 * k)], max(1, int(2.2 * k))), hexc(c)); s.fill(ell(s, x + d * 12.6 * k, y - 16.6 * k, 2.8 * k, 1.6 * k), hexc(c) * 1.05); s.fill(ell(s, x - d * 1 * k, y - 13 * k, 4.6 * k, 2.2 * k), hexc('a83038'))
def strings(s, y0, xs, seed=1, c='ffd070'):
    for a, b in zip(xs[:-1], xs[1:]): pts = [(a + (b - a) * t, y0 + 9 * np.sin(t * 3.1416)) for t in np.linspace(0, 1, 13)]; s.fill(s.line(pts, 1), hexc('2a2a3c')); [s.glowfill(s.disc(x, y + 1.4, 1.1), hexc(c), 1.0) for x, y in pts[1:-1:2]]; s.lamps.append(((a + b) / 2, y0 + 12, 56, hexc(c), .42))

# ================================================================ 113~114일. 전선과 매표소와 캠프
@scene
def hg_ravi():
    """분석 천막: 겹쳐 놓은 종이 마흔 장, 화면 속의 책 무더기와 스카프 두른 사람"""
    s = Scene('red', 5001); s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('c8b080')), (H, hexc('a88c5c'))])); [s.fill(s.line([(205, -30), (x, 80)], 1), hexc('9a8054'), .8) for x in range(-60, W + 80, 38)]; o = s.poly([(330, 12), (396, 4), (408, 76), (336, 72)]); k = s.rgb.copy(), s.emis.copy(), s.lit.copy(); base_ = Scene('red', 5002); s.fill(o, s.vgrad([(4, hexc('d8a060')), (30, hexc('c85a40')), (54, hexc('7a1c28'))]), lit=False); s.fill(o & (s.noise(16, 7, 3, seed=5003) > .56) & (s.Y > 20), hexc('d86a50'), .7, lit=False); s.fill(o & (s.Y > 56), hexc('d8b078')); [s.fill(s.poly([(x - 7, 60), (x, 51), (x + 7, 60)]) & o, hexc('efe4c8')) for x in (346, 362, 379, 394)]; s.fill(s.poly([(322, 10), (334, 10), (340, 76), (328, 78)]), hexc('d8c494'))
    bar_(s, 0, 74, W, H, 'b8945c'); s.fill(s.rect(0, 74, W, H) & (s.noise(8, 2, 2, seed=5004) > .6), hexc('a4804c')); bar_(s, 40, 0, 43, 80, '7a6040'); bar_(s, 316, 0, 319, 80, '7a6040')
    bar_(s, 100, 8, 216, 60, '20242a'); scr = s.rect(103, 11, 213, 57); s.fill(scr, s.vgrad([(11, hexc('5a3c28')), (57, hexc('3a261c'))]), lit=False); r = rnd(5005)       # 화면 속의 방
    for x in range(104, 212, 9):
        h = r.uniform(14, 36) * (1.1 if x < 134 or x > 176 else .5); y = 57
        while y > 57 - h: t = r.uniform(2, 4); w = r.uniform(7, 11); o_ = r.uniform(-1.4, 1.4); s.fill(s.rect(x + o_, y - t, x + o_ + w, y - .5) & scr, hexc(('c8603c', '3a6a9a', 'd8b060', '5a8a6a', 'e8dcc0', '8a4a6a')[int(r.integers(6))]), lit=False); y -= t
    for n in (0,): x, y, k_ = 158, 72, 4.6; fig(s, x, y, k_, **RAV); s.fill(s.disc(x - .2, y - 8.6 * k_, 1.75 * k_) & (s.Y < y - 8.3 * k_), hexc('2a1c1a')); s.fill(s.poly([(x - 2 * k_, y - 6.8 * k_), (x + 2 * k_, y - 6.8 * k_), (x + 1.4 * k_, y - 5.2 * k_), (x - 1.6 * k_, y - 4.8 * k_)]), hexc('2f6ab8')); [s.fill(s.rect(x + a * k_, y - 6.7 * k_, x + (a + .5) * k_, y - 5.3 * k_), hexc('f08a3c')) for a in (-1.5, -.3, .9)]; s.fill(s.poly([(x - 1.6 * k_, y - 5 * k_), (x + 1.8 * k_, y - 5.3 * k_), (x + 1.8 * k_, y - 2.6 * k_), (x - 1.6 * k_, y - 2.4 * k_)]), hexc('8a5a34'))
    bar_(s, 100, 57, 216, 60, '20242a'); s.fill(s.rect(140, 60, 176, 74), hexc('5a4a38')); s.glowfill(s.rect(206, 58, 209, 59.4), hexc('5ae08a'), 1.0); s.emis += (scr[..., None] * s.rgb * .55); s.lamps.append((158, 40, 120, hexc('ffd8a0'), .5))
    bar_(s, 72, 72, 292, 76, 'c89c60'); bar_(s, 78, 76, 82, 98, '7a5a38'); bar_(s, 282, 76, 286, 98, '7a5a38')                                                          # 긴 탁자, 겹친 종이
    for i in range(9): x = 84 + i * 2.4; s.fill(s.poly([(x, 72 - i * .7), (x + 34, 71 - i * .7), (x + 36, 73 - i * .7), (x + 1, 74 - i * .7)]), hexc('f4ecd4' if i % 2 else 'e4d8b8'))
    s.fill(s.line([(108 + i * 2.2, 66.6 + 1.6 * np.sin(i * 1.1)) for i in range(16)], 1), hexc('b43438'), lit=False); [s.fill(s.poly([(x, 71), (x + 14, 70.4), (x + 15, 72.6), (x + 1, 73)]), hexc('f4ecd4')) for x in (222, 240, 258)]
    naser(s, 62, 95, 3.4); ver(s, 238, 93, 3.0); mesha(s, 206, 96, 3.5, arm='up'); tae(s, 276, 99, 3.6); han(s, 306, 100, 3.6); fig(s, 24, 92, 2.8, **SOL); s.fill(s.poly([(30, 70), (40, 66), (41, 76), (32, 77)]), hexc('e8d8a8')); s.lamps.append((364, 40, 120, hexc('ffb080'), .5)); return s

@scene
def hg_queue():
    """탑 밑동의 매표소: 셔터 내린 창구에 사는 비둘기, 하얀 양산과 삼단 도시락"""
    s = Scene('cai', 5011); s.sky(horizon=62, cloud_y=(6, 24)); cairo(s, 63, 5012, .34, .8, 0); s.fill(s.rect(0, 62, W, H), s.vgrad([(62, hexc('ecd09c')), (H, hexc('d0a868'))])); [s.fill(s.poly([(205, 50), (205 + i * 80 - 3, H), (205 + i * 80 + 3, H)]) & (s.Y > 63), hexc('b88c50'), .5) for i in range(-4, 5)]; [s.fill(s.rect(0, y, W, y + 1), hexc('b88c50'), .5) for y in (68, 77, 89)]
    b = s.poly([(78, 74), (92, -6), (250, -6), (264, 74)]); s.fill(b, s.vgrad([(0, hexc('f8e4b8')), (74, hexc('e4c088'))])); s.fill(b & (s.X > 214), hexc('c89c60')); [s.fill(s.line([(96 + i * 17, -4), (86 + i * 19, 74)], 1), hexc('c8a468')) for i in range(10)]; [s.fill(b & (np.abs(s.Y - y) < 1.2), hexc('2a9a94')) for y in (14, 38)]; mural(s, 100, 16, 212, 36, 5013, 'b08848', 1.4, .6)
    d = arch(s, 176, 212, 36, 74, None); s.fill(d, hexc('4a3424')); s.fill(arch(s, 180, 208, 41, 74, None), hexc('2a1c18')); s.fill(s.rect(193.4, 42, 194.6, 74), hexc('6a4c34')); [s.fill(s.disc(x, 58, 1.4), hexc('e8b850')) for x in (190, 198)]
    bar_(s, 98, 44, 164, 76, '2a7a78'); [s.fill(s.poly([(94 + i * 11, 40), (105 + i * 11, 40), (105 + i * 11, 48), (99.5 + i * 11, 51), (94 + i * 11, 48)]), hexc('fbf4e0' if i % 2 else 'c8584a')) for i in range(7)]; bar_(s, 103, 54, 129, 68, '9ab0a8'); [bar_(s, 103, y, 129, y + .8, '6a8480') for y in range(56, 68, 2)]; bar_(s, 136, 54, 160, 68, '3a2a24'); s.glowfill(s.rect(137, 55, 159, 67), hexc('e8b870'), .25); fig(s, 148, 77, 2.2, hair='1c1a20', coat='4a6a8a', skin='b08058'); bar_(s, 100, 68, 162, 71, 'e8d4a0'); bar_(s, 100, 71, 162, 77, '236866')
    dove(s, 112, 68, 1.2, 1); dove(s, 122, 68, 1.0, -1); s.fill(ell(s, 116, 67.6, 5, 1.6), hexc('a8824c')); s.glowfill(s.rect(104, 31, 158, 40), hexc('10241f'), 0); bar_(s, 104, 31, 158, 40, '1c2c2a'); [s.glowfill(s.rect(x, 33, x + w, 38), hexc('ffc860'), .7) for x, w in ((108, 3), (113, 3), (120, 2), (124, 8), (134, 3), (139, 8), (150, 4))]
    naser(s, 292, 92, 3.3); mesha(s, 158, 96, 3.5); s.fill(s.poly([(163, 80), (172, 79), (173, 86), (164, 87)]), hexc('fffaf0')); ver(s, 184, 97, 3.2); s.fill(s.rect(188, 84, 195, 89), hexc('6a4a34')); tae(s, 214, 99, 3.5); han(s, 262, 100, 3.6)
    eri(s, 348, 99, 3.9, side=-1); [bar_(s, 355, 80 + i * 4.4, 367, 83.8 + i * 4.4, c) for i, c in enumerate(('b03a48', 'c84a54', 'b03a48'))]; s.fill(s.line([(357, 80), (361, 75), (365, 80)], 1), hexc('e8c060')); s.fill(ell(s, 344, 100, 20, 2.6), hexc('8a6a40'), .5); [dove(s, x, y, 1.1, q) for x, y, q in ((60, 90, 1), (72, 94, -1), (44, 97, 1))]; return s

def campbg(theme, seed, dark=0):
    s = Scene(theme, seed); s.sky(horizon=60, cloud_y=(12, 30)); ctower(s, 205, 38, -20, 62, True); cairo(s, 61, seed + 1, .4, .7, .3 if not dark else .12, -4, 168); cairo(s, 61, seed + 2, .4, .7, .3 if not dark else .12, 244, W); g = s.rect(0, 61, W, H); s.fill(g, s.vgrad([(61, hexc('8a7868')), (H, hexc('6c5c58'))])); s.fill(g & (s.noise(8, 2, 2, seed=seed + 3) > .6), hexc('5c4e4c'), .7); return s
@scene
def hg_camp():
    """탑 밑의 캠프: 뺨에 얼음을 댄 병사들, 하얀 연기, 낙타 주차장, 꼬리에 사자가 있는 수송기"""
    s = campbg('cmp', 5021); plane(s, 78, 66, .92, 1); plane(s, 346, 65, .8, -1); strings(s, 28, (20, 96, 172, 246, 322, 398)); [bar_(s, x - .8, 28, x + .8, 72, '3a3648') for x in (20, 96, 322, 398)]
    for x, w in ((132, 56), (282, 58)): stent(s, x, 74, w, 25, 'e8eef4'); s.glowfill(s.poly([(x - 7, 74), (x, 60), (x + 6, 74)]), hexc('a8e0f8'), .5); s.lamps.append((x, 70, 34, hexc('a8e0ff'), .6))
    bar_(s, 176, 70, 236, 74, 'c8ccd4'); [bar_(s, x, 74, x + 2, 84, '7a7e88') for x in (179, 231)]; [s.glowfill(s.rect(x, 71, x + 7, 73.4), hexc('ff7030'), .9) for x in range(180, 232, 10)]; [s.fill(ell(s, x, 69.4, 4, 1.4), hexc('a04a34')) for x in (184, 196, 208, 220, 230)]; [wisp(s, x, 67, 20, .4) for x in (186, 204, 222)]; s.lamps.append((206, 70, 60, hexc('ff9050'), .7)); glx = 214
    fig(s, 207, 71, 2.3, hair='f0f0f0', coat='f8f8f8', legs='2a2a34'); s.fill(s.rect(204.4, 48, 209.6, 51), hexc('ffffff')); bar_(s, 176, 70, 236, 71.4, 'e4e8ee')
    r = rnd(5023)
    for i, (x, y) in enumerate(((36, 84), (52, 80), (66, 87), (84, 82), (100, 89), (118, 83), (146, 90), (156, 82), (258, 83), (268, 91), (290, 84), (306, 90), (322, 82))): soldier(s, x, y, 2.3 + (y - 80) * .05, ('a89468', '948464', 'b8a070')[i % 3]); q = (1 if i % 2 else -1); s.glowfill(s.rect(x + q * 2.4 - 1.5, y - 18.6 - (y - 80) * .4, x + q * 2.4 + 1.6, y - 15.4 - (y - 80) * .4), hexc('d8f4ff'), .7)
    camel(s, 366, 93, 1.5, -1); camel(s, 392, 88, 1.2, -1, 'c8a070'); bar_(s, 340, 74, 342, 95, 'e8e4d8'); bar_(s, 332, 68, 350, 78, '2a6ac0'); glyph(s, 'foot', 338, 70, 1.1, 'ffffff')
    asl(s, 194, 98, 3.7, arm='up'); s.fill(s.poly([(199, 63), (211, 58), (211, 70), (199, 67)]), hexc('f0f0f0')); naser(s, 226, 98, 3.4); s.fill(ell(s, 233, 85, 3, 2), hexc('fff0d8')); s.fill(s.disc(233, 83, 2), hexc('f8b0c0')); tae(s, 24, 101, 3.6); han(s, 48, 101, 3.6); return s

def genset(s, x, y, k, on=True):
    """바퀴 달린 발전기"""
    bar_(s, x - 17 * k, y - 18 * k, x + 17 * k, y - 3 * k, 'c8a040' if on else '7a6c50'); bar_(s, x - 17 * k, y - 18 * k, x + 17 * k, y - 16 * k, 'e8c460' if on else '8c7e60'); [bar_(s, x - 13 * k, y - (14 - i * 2) * k, x - 2 * k, y - (13 - i * 2) * k, '4a4030') for i in range(4)]; bar_(s, x + 2 * k, y - 14 * k, x + 13 * k, y - 6 * k, '2a2c34'); (s.glowfill if on else lambda m, c, q: s.fill(m, c * .4))(s.rect(x + 4 * k, y - 12 * k, x + 6 * k, y - 10 * k), hexc('5af08a' if on else 'c83a34'), 1.2); [s.fill(s.disc(x + a * k, y - 2 * k, 3 * k), hexc('1c1c22')) for a in (-11, 11)]; bar_(s, x + 8 * k, y - 25 * k, x + 10 * k, y - 18 * k, '5a5a62')
@scene
def hg_generator():
    """밤의 공터: 멎은 발전기와 도는 발전기, 방패에 박힌 마석이 제일 밝다"""
    s = campbg('cmp', 5031, 1); s.rgb *= .92; [stent(s, x, 74, 50, 23, 'a8b0c0') for x in (40, 92, 316, 368)]; s.fill(s.rect(262, 62, 274, 66), hexc('e8e8ec')); r = rnd(5032)
    for x, y in ((34, 80), (58, 82), (82, 80), (106, 83), (312, 82), (336, 80), (360, 83), (386, 80)): s.fill(ell(s, x, y, 10, 2.4), hexc('8a8478')); s.fill(s.disc(x - 9, y - 1.4, 2.2), hexc('b08058')); s.fill(s.disc(x - 9.6, y - 2.2, 2) & (s.Y < y - 1.6), hexc('1c1a20'))
    genset(s, 136, 94, 1.45, False); genset(s, 276, 94, 1.45, True); [s.fill(s.disc(148 + i * 2.6 + 3 * np.sin(i), 56 - i * 6, 3 + i * 1.1), hexc('1c1c26'), .78 - i * .10, lit=False) for i in range(7)]; s.fill(s.line([(160, 92), (190, 97), (230, 96), (254, 92)], 2), hexc('1c1a22')); s.lamps.append((276, 74, 70, hexc('ffd890'), .7))
    asl(s, 206, 95, 3.7); shield(s, 206, 84, 8.6, 1.1); nadia(s, 178, 97, 3.4); ver(s, 238, 98, 3.3); s.fill(s.rect(242, 84, 249, 91), hexc('f4ecd4')); tae(s, 68, 100, 3.6); han(s, 96, 101, 3.6); return s

@scene
def hg_queue_night():
    """모래에 꽂힌 하얀 양산: 금박에 싼 초콜릿 열두 알, 마주 앉은 두 사람"""
    s = campbg('cmp', 5041, 1); s.rgb *= .84; [stent(s, x, 72, 40, 18, '9aa0b4') for x in (24, 66, 356, 398)]; dunes(s, 76, 3, '7c6a64', 2); para(s, 206, 50, 62); bar_(s, 204.8, 50, 207.4, 97, '8a7a6a'); s.lamps += [(206, 78, 110, hexc('ffd8a0'), .95), (206, 40, 90, hexc('f0e8ff'), .35)]
    bar_(s, 178, 88, 236, 91, 'c8a070'); bar_(s, 182, 91, 186, 98, '7a5a40'); bar_(s, 228, 91, 232, 98, '7a5a40'); s.fill(s.poly([(186, 88), (189, 81), (225, 81), (228, 88)]), hexc('3a1c20')); s.fill(s.poly([(189, 81), (225, 81), (223, 71), (191, 71)]), hexc('5a2a30')); [s.glowfill(s.disc(192 + c * 6 + ro * .2, 83 + ro * 3.0, 1.9), hexc('f8d060'), .55) for ro in range(2) for c in range(6)]
    eri(s, 150, 99, 4.4, None); han(s, 262, 100, 4.4); lantern(s, 244, 85, 1.2, r=60); [bar_(s, x, 94, x + 16, 97, '5a4a48') for x in (142, 254)]; return s

# ================================================================ 115일. 카이로 탑 53층
@scene
def hg_gate():
    """53층의 입구: 사람 키만 한 모래시계 둘, 금빛은 내려가고 검붉은 것은 올라간다. 문 위의 닳은 글씨"""
    s = Scene('hgg', 5051); s.t = dict(s.t, wall='b08c58', wall2='8a6c44', floor='8e7048', ceil='4a3826', amb=.70, trim='d8b878'); hall(s, 96, 14, 314, 62, seed=5052); mural(s, 100, 18, 160, 60, 5053, '7a5632', 1.2, .8, ('7a5632', '2a7a78', '9a3a30')); mural(s, 252, 18, 312, 60, 5054, '7a5632', 1.2, .8, ('7a5632', '2a7a78', '9a3a30'))
    s.fill(s.poly([(168, 62), (172, 24), (240, 24), (244, 62)]), hexc('c8a870')); s.fill(s.rect(178, 32, 234, 62), hexc('1c1210')); s.fill(s.rect(205, 32, 206, 62), hexc('4a3826')); a = s.rect(178, 32, 206, 62); s.rgb += (a * np.clip((s.Y - 30) / 32, 0, 1))[..., None] * hexc('f0b040') * .30; b = s.rect(206, 32, 234, 62); s.rgb += (b * np.clip((s.Y - 30) / 32, 0, 1))[..., None] * hexc('a82030') * .55
    bar_(s, 164, 16, 248, 25, 'd8b880'); [bar_(s, x, 18.4, x + w, 19.6, '7a5c38', max(.2, 1 - (x - 170) / 70)) for x, w in ((170, 6), (178, 9), (190, 5), (198, 8), (209, 6), (218, 10), (231, 7))]; [bar_(s, x, 21.4, x + w, 22.6, '7a5c38', max(.15, 1 - (x - 170) / 60)) for x, w in ((172, 9), (184, 5), (192, 9), (204, 6))]; s.fill(ell(s, 236, 21, 4, 2.8), hexc('fff0cc'), .9)       # 손 짚은 자리만 깨끗하다
    hourg(s, 128, 92, 34, 58, GO, False, .55); hourg(s, 282, 92, 34, 58, 'c83440', True, .5); [s.fill(ell(s, x, 93, 24, 3), hexc(c), .55) for x, c in ((128, 'e0b050'), (282, '8a2430'))]; s.lamps += [(128, 70, 90, hexc('ffd070'), .95), (282, 70, 90, hexc('ff5a50'), .75), (205, 40, 90, hexc('ffe0b0'), .4)]; motes(s, 26, (110, 14, 150, 40), 'ffe090', 5055); motes(s, 26, (264, 10, 302, 40), 'ff6a60', 5056)
    for f, x, y, k in ((asl, 166, 92, 3.3), (mesha, 188, 95, 3.2), (ver, 210, 93, 3.1)): f(s, x, y, k)
    s.glowfill(s.disc(214, 81, 2), hexc('ffe8a0'), .7); eri(s, 246, 95, 3.4, 'closed'); tae(s, 72, 99, 3.6, arm='up'); han(s, 44, 100, 3.6); return s

@scene
def hg_room_gold():
    """첫째 방: 실처럼 떨어지는 금빛 모래, 그림이 새겨진 디딤돌, 턱에 눈금자를 댄 사람"""
    s = Scene('hgg', 5061); hall(s, 84, 10, 326, 60, tile=False, seed=5062); [mural(s, x0, y0, x1, y1, sd, '9a6c34', 1.5, .85, ('9a6c34', 'b04830', '2a7a70', '7a5a34')) for x0, y0, x1, y1, sd in ((88, 13, 178, 58, 5063), (232, 13, 324, 58, 5064))]
    d = arch(s, 188, 222, 22, 60, None); s.fill(d, hexc('8a6430')); s.fill(arch(s, 192, 218, 27, 60, None), hexc('3a2616')); s.fill(s.poly([(0, 2), (84, 14), (84, 24), (0, 16)]) | s.poly([(W, 2), (326, 14), (326, 24), (W, 16)]), hexc('e0b868'))
    for ro, (y, n, w) in enumerate(((64, 9, 17), (70, 9, 23), (78, 9, 31), (89, 9, 42))):                                                                                                     # 디딤돌: 그림이 하나씩
        for i in range(n):
            x = 205 + (i - (n - 1) / 2) * w * 1.12; hh = w * .30; m = s.poly([(x - w * .46 - (x - 205) * .02, y), (x + w * .46 - (x - 205) * .02, y), (x + w * .5 + (x - 205) * .03, y + hh * .72), (x - w * .5 + (x - 205) * .03, y + hh * .72)]); on = (i + ro * 2) % 5 == 2; s.fill(m, hexc('f0d48c' if on else 'd4ac64')); s.fill(m & (s.Y > y + hh * .6), hexc('a07c40')); glyph(s, ('wheat', 'jar', 'foot', 'fire', 'sun', 'wave')[(i * 2 + ro) % 6], x - w * .13, y + 1, w * .055, '8a5c2c', .8)
    r = rnd(5065); [thread(s, x, 0, y, GO, 1.0 + (i % 3) * .5, .75, seed=5066 + i) for i, (x, y) in enumerate(((30, 88), (70, 74), (108, 66), (150, 80), (238, 64), (262, 94), (300, 72), (344, 84), (384, 92)))]; motes(s, 90, (0, 0, W, 60), 'fff0b0', 5080, .8); s.lamps += [(205, 20, 230, hexc('ffe090'), .5)]
    asl(s, 176, 92, 3.6); ver(s, 152, 93, 3.3, arm='up'); bar_(s, 160, 65, 172, 67, 'fffaf0'); [bar_(s, 161 + i * 2, 65, 161.8 + i * 2, 66, '4a3a2a') for i in range(6)]; mesha(s, 240, 94, 3.4); s.fill(ell(s, 247, 82, 3.4, 2), hexc('a87840')); eri(s, 290, 96, 3.5, 'closed'); tae(s, 72, 100, 3.6); han(s, 338, 100, 3.6); return s

@scene
def hg_room_dusk():
    """둘째 방: 얇은 벽으로 나뉜 검붉은 칸들, 천장으로 올라가는 모래, 아직 걷지 않은 발자국"""
    s = Scene('hgr', 5071); s.t = dict(s.t, amb=.80, wall2='54222a', floor='5c2a2e'); hall(s, 70, 10, 340, 62, tile=False, seed=5072); s.fill(s.rect(70, 10, 340, 62), hexc('5e262e')); mural(s, 74, 50, 336, 62, 5079, 'a8545a', 1.1, .5)
    for i, (g, x) in enumerate((('wave', 146), ('jar', 178), ('fire', 212), ('man', 244))): bar_(s, x - 2, 22, x + 20, 48, '7a3a3c'); bar_(s, x - 2, 22, x + 20, 23.4, 'c87060'); (glyph(s, g, x + 1.6, 26, 3.0, 'f0b890', .95) if g not in ('jar', 'man') else None)
    s.fill(s.poly([(183, 27), (191, 27), (194, 40), (180, 40)]), hexc('f0b890')); s.fill(s.disc(187, 42, 2), hexc('f0b890')); bar_(s, 248, 26, 260, 44, 'f0b890'); bar_(s, 250, 28.4, 258, 44, '7a3a3c'); s.fill(s.disc(256, 37, 1), hexc('f0b890'))       # 물 · 종 · 불 · 문
    for x0, x1 in ((205, 205), (92, 22), (318, 388)): m = s.poly([(x0 - 2, 8), (x0 + 2, 8), (x1 + 6, H + 2), (x1 - 6, H + 2)]) if x0 != x1 else s.poly([(201, 6), (209, 6), (213, H + 2), (197, H + 2)]); s.fill(m, hexc('a4505a' if x0 == 205 else '7a343c')); s.fill(m & (s.X > (x0 + (x1 - x0) * (s.Y - 8) / 94)), hexc('6a2a32'))
    bar_(s, 200, 0, 210, 8, '7a343c')
    r = rnd(5073); [thread(s, x, y0, 96 - (i % 3) * 6, 'd0404a', 1.0 + (i % 3) * .5, .7, True, 5074 + i) for i, (x, y0) in enumerate(((36, 0), (64, 4), (128, 6), (172, 8), (238, 8), (282, 6), (350, 3), (384, 0)))]; motes(s, 120, (0, 0, W, 96), 'ff7a70', 5090, .75)
    for d_ in (-1, 1):
        for i in range(9): t = i / 8; x, y = 205 + d_ * (84 - 60 * t) , 97 - 32 * t + (0 if i % 2 else 1.6); k_ = 1 - t * .5; s.glowfill(ell(s, x, y + (2.6 if i % 2 else -2.6) * k_, 4.6 * k_, 1.7 * k_), hexc('ffb88e'), .75); s.glowfill(ell(s, x + d_ * 4.6 * k_, y + (2.6 if i % 2 else -2.6) * k_, 1.6 * k_, 1.3 * k_), hexc('ffb88e'), .75)     # 아직 걷지 않은 발자국
    lamp_(s, 116, 34, 60, .8, 'ffb070'); lamp_(s, 300, 34, 60, .8, 'ffb070'); [bar_(s, x - 3, 36, x + 3, 38, 'c89a50') for x in (116, 300)]; s.lamps += [(120, 78, 100, hexc('ffa888'), .7), (290, 78, 100, hexc('ffa888'), .7)]; tae(s, 100, 96, 4.2); han(s, 312, 97, 4.2); return s

@scene
def hg_room_steps():
    """셋째 방: 바닥 없는 방, 꼬여서 오르내리는 두 줄기 모래, 그 사이에 뜬 징검돌, 똑같이 생긴 작은 문 일곱"""
    s = Scene('hgr', 5081); s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('2a1016')), (50, hexc('4a1c20')), (H, hexc('16060a'))])); n = s.noise(50, 24, 4, seed=5082); s.rgb *= (.8 + .4 * n)[..., None]
    for ph, c, up in ((0, GO, False), (np.pi, 'b8323e', True)):
        yc = 50 + 26 * np.sin(s.X / 46 + ph); d = np.abs(s.Y - yc); w = 6 + 4 * np.cos(s.X / 46 + ph) ** 2; m = d < w; nn = s.noise(9, 2.2, 3, seed=5083 + up); s.glowfill(m & (nn > .40), hexc(c), .40); s.fill(m & (nn > .62), hexc('ffe8a8' if not up else 'f07068'), .8, lit=False); s.glowfill((d < w + 3) & (nn > .66), hexc(c), .5)
    r = rnd(5084); P = [(20, 92, 30), (62, 88, 26), (100, 82, 23), (134, 76, 20), (164, 70, 17), (190, 65, 14.5), (213, 60.4, 12.4), (233, 56.4, 10.6), (250, 53, 9), (264, 50, 7.8), (276, 47.6, 6.8), (286, 45.4, 6), (295, 43.6, 5.2), (303, 42, 4.6)]
    for x, y, w in P: s.fill(ell(s, x, y + w * .22, w * .62, w * .22), hexc('5a3a34')); s.fill(ell(s, x, y, w * .64, w * .18), hexc('d8b088')); s.fill(ell(s, x - w * .1, y - w * .03, w * .4, w * .09), hexc('f0d0a8')); s.fill(s.poly([(x - w * .4, y + w * .3), (x + w * .3, y + w * .3), (x - w * .05, y + w * .8)]), hexc('4a2c2a'))
    dr = arch(s, 304, 322, 14, 42, None); s.glowfill(dr, hexc('ffe0b0'), .8); s.lamps.append((313, 28, 80, hexc('ffd8a0'), .8)); s.fill(s.rect(300, 41, 326, 44), hexc('b88a68')); bar_(s, 340, 8, W, 80, '5a262c'); mural(s, 342, 10, W - 2, 30, 5085, 'c8786a', 1.3, .7)
    for i in range(7): x, y = 346 + (i % 4) * 15, 36 + (i // 4) * 20; s.fill(arch(s, x, x + 10, y, y + 15, None), hexc('2a0e14')); s.fill(arch(s, x + 1.4, x + 8.6, y + 2, y + 15, None), hexc('9a5a3c')); s.fill(s.disc(x + 7, y + 9, .8), hexc('f0c860'))
    bar_(s, 396, 56, 406, 71, '3a141a'); bar_(s, 336, 78, W, H, '8a5048'); bar_(s, 336, 78, W, 80, 'c88a78'); ver(s, 96, 81, 3.0); mesha(s, 120, 78, 2.7); asl(s, 60, 87, 3.2); s.fill(s.poly([(100, 70), (110, 69), (111, 75), (101, 76)]), hexc('f8f0dc')); tae(s, 356, 99, 3.7); han(s, 384, 100, 3.7); s.lamps += [(80, 70, 110, hexc('ffd8a0'), .6), (370, 70, 90, hexc('ffb090'), .7)]; motes(s, 70, (0, 0, 330, 98), 'ffd890', 5086, .7); return s

@scene
def hg_pause():
    """넷째 방: 허공에 멎은 모래알, 돌 의자 여섯, 어깨에 기대 잠든 사람과 분홍 리본"""
    s = Scene('hgg', 5091); s.t = dict(s.t, wall='6c6a78', wall2='54525f', floor='66626e', ceil='34323e', trim='a8a4b8', amb=.80, ambc=(.98, .97, 1.06)); hall(s, 92, 12, 318, 62, seed=5092); mural(s, 96, 16, 314, 40, 5093, '8e8a9c', 1.3, .6); s.fill(arch(s, 196, 214, 34, 62, None), hexc('2c2a36')); s.glowfill(s.rect(204.4, 36, 205.8, 62), hexc('ffe8c0'), .8)
    r = rnd(5094)
    for i in range(330): x, y = r.uniform(0, W), r.uniform(2, 92); c = GO if r.random() < .55 else 'd84a54'; q = r.uniform(.5, 1); (s.glowfill(s.rect(x, y, x + (1 if q < .86 else 2), y + (1 if q < .86 else 2)), hexc(c), .85 * q))
    for x, y in ((60, 88), (106, 84), (152, 82), (262, 82), (308, 84), (354, 88)): s.fill(s.poly([(x - 13, y - 9), (x + 13, y - 9), (x + 11, y + 3), (x - 11, y + 3)]), hexc('8a8694')); s.fill(s.rect(x - 14, y - 11, x + 14, y - 8), hexc('b4b0be')); s.fill(s.rect(x + 9, y - 8, x + 13, y + 3), hexc('6a6674'))
    def seat(f, x, y, k, **kw): f(s, x, y + 2, k, **kw); s.fill(s.rect(x - 2.2 * k, y - 2.2 * k, x + 2.2 * k, y - 1.2 * k), hexc('000000'), .10)
    seat(tae, 60, 90, 3.6); seat(ver, 106, 86, 3.3); asl(s, 152, 86, 3.4, True); eri(s, 180, 88, 3.4, None); han(s, 308, 88, 3.6); bar_(s, 296, 74, 299, 78, 'b4b0be')
    x, y, k = 294, 87, 3.4; bd = s.poly([(x - 9, y), (x - 5, y - 19), (x + 5, y - 19), (x + 5, y)]); s.fill(bd, hexc('f8f4ea')); hr = s.poly([(x - 6, y - 24), (x + 6, y - 27), (x + 5, y - 10), (x - 8, y - 9)]); s.fill(hr, hexc('f0cc68')); s.fill(hr & (s.Y > y - 14), hexc('7cc4dc')); s.fill(s.disc(x + 2, y - 23, 4.6), hexc('f6dcc6')); s.fill(s.disc(x + 1, y - 25, 5) & (s.Y < y - 23.4), hexc('f0cc68')); s.fill(s.line([(x - 3, y - 28), (x + 5, y - 28.6)], 1), hexc('ffffff')); s.fill(s.rect(x, y - 23, x + 5, y - 22), hexc('22222a'), lit=False)          # 잠든 메샤
    s.fill(s.poly([(248, 73), (276, 73), (274, 71), (250, 71)]), hexc('b4b0be')); s.lamps += [(205, 50, 150, hexc('ffe8d0'), .42), (300, 74, 60, hexc('ffe0b0'), .4)]; return s

def corridor13(seed, tilt=0):
    """자흑의 복도: 두 벽을 타고 올라가는 모래"""
    s = Scene('hgr', seed); s.fill(np.ones((H, W), bool), hexc('1c0a0e')); vx, vy = 205, 40; q = np.clip(np.abs(s.X - vx) / 205, 0, 1); m = np.abs(s.Y - vy) < 14 + q * 74; n = s.noise(14, 5, 4, seed=seed + 1); wv = .5 + .5 * np.sin(s.Y * .8 + np.abs(s.X - vx) * .06 + n * 6); c = hexc('3c1218') * (1 - q)[..., None] + hexc('7a2830') * q[..., None]; s.rgb = np.where((m & (q > .09))[..., None], c * (.72 + .5 * n)[..., None], s.rgb)
    s.glowfill(m & (q > .10) & (wv > .86) & (n > .44), hexc('c83c46'), .45); s.fill(m & (q > .10) & (n > .70), hexc('b04048'), .6); fl = (s.Y > vy + 14 + q * 26) & (q < 1) & (s.Y > vy + 12); fl = s.poly([(188, 54), (222, 54), (330, H), (80, H)]); s.fill(fl, hexc('5c3034')); [s.fill(s.rect(0, y, W, y + 1) & fl, hexc('3a1a1e')) for y in (57, 61, 67, 75, 86)]; s.fill(s.rect(186, 26, 224, 54), hexc('120608')); s.glowfill(s.rect(200, 34, 210, 54), hexc('c85a48'), .3); r = rnd(seed + 2); [s.glowfill(s.rect(x, y, x + 1, y + h), hexc('ff8a7a'), .7 * a) for x, y, h, a in zip(r.uniform(0, W, 110), r.uniform(0, 96, 110), r.uniform(1, 5, 110), r.uniform(.3, 1, 110)) if abs(x - 205) > 26]; return s
@scene
def hg_corridor():
    """자흑의 복도: 거꾸로 오르는 모래, 소매를 걷은 왼팔에 아무것도 없다"""
    s = corridor13(5101); x, y, k = 246, 116, 7.6; hl = np.clip(1 - np.hypot((s.X - 204) / 40, (s.Y - 34) / 34), 0, 1) ** .7; s.rgb = s.rgb * (1 - hl * .85)[..., None] + (hl * .85)[..., None] * hexc('e8b0a0'); mesha(s, x, y, k); s.fill(s.poly([(x - 15, 74), (x - 8, 66), (x - 24, 52), (x - 31, 57)]), hexc('f8f4ea')); arm = s.poly([(x - 31, 57), (x - 24, 52), (x - 33, 34), (x - 39, 37)]); s.fill(arm, hexc('f6dcc6')); s.fill(s.poly([(x - 39, 37), (x - 33, 34), (x - 32, 26), (x - 36, 24), (x - 41, 28)]), hexc('f6dcc6')); [s.fill(s.line([(x - 40 + i * 2.6, 28), (x - 41 + i * 2.8, 21 + abs(i - 1.4))], 2), hexc('f6dcc6')) for i in range(4)]; s.fill(s.rect(x - 32, 44, x - 31, 45), hexc('7a4a34'), lit=False)
    for i, (a, b) in enumerate((((x - 46, 30), (-14, -10)), ((x - 48, 38), (-18, -2)), ((x - 46, 46), (-16, 8)), ((x - 30, 20), (6, -12)), ((x - 24, 30), (14, -8)))): pts = [(a[0] + b[0] * t + 3 * np.sin(t * 6 + i), a[1] + b[1] * t) for t in np.linspace(0, 1, 6)]; s.fill(s.line(pts, 1), hexc('0c0408'), 1, lit=False); [s.fill(s.disc(q[0], q[1], .9), hexc('0c0408'), lit=False) for q in pts[1::2]]                                                            # 풀려 나가는 검은 실
    s.lamps += [(x - 34, 36, 70, hexc('ffe8d0'), 1.1), (x, 60, 60, hexc('ffd8c0'), .5)]; tae(s, 120, 104, 5.6); s.lamps.append((120, 74, 50, hexc('ffb8a0'), .5)); return s
@scene
def hg_corridor_h():
    """자흑의 복도: 접은 양산과 휘어 있지 않은 눈, 마주 걷던 두 사람"""
    s = corridor13(5111); eri(s, 160, 112, 7.2, 'closed', -1); han(s, 262, 114, 7.2); s.fill(s.rect(156, 54, 159, 56) | s.rect(163, 54, 166, 56), hexc('e8c868'), lit=False); s.lamps += [(160, 64, 80, hexc('ffe0d0'), .75), (262, 66, 80, hexc('ffd0c0'), .6)]; return s
@scene
def hg_corridor_t():
    """복도 끝의 벽감: 손바닥 위의 회중시계만 정직하게 간다"""
    s = corridor13(5121); a = arch(s, 150, 262, 4, 84, None); s.fill(a, hexc('3a1a1c')); s.fill(arch(s, 158, 254, 10, 84, None), hexc('5a2e2c')); s.fill(s.rect(150, 84, 262, 88), hexc('8a5048')); ver(s, 222, 114, 7.2); s.fill(s.poly([(212, 72), (212, 80), (192, 76), (192, 71)]), hexc('6a6e78')); s.fill(ell(s, 188, 72, 6, 2.6), hexc('f0dccc'))
    cx, cy = 187, 60; s.fill(s.disc(cx, cy, 9), hexc('c89a40')); s.fill(s.disc(cx, cy, 7), hexc('fff6e0'), lit=False); [s.fill(s.rect(cx + 5.6 * np.cos(a) - .5, cy + 5.6 * np.sin(a) - .5, cx + 5.6 * np.cos(a) + .5, cy + 5.6 * np.sin(a) + .5), hexc('4a3024'), lit=False) for a in np.linspace(0, 6.283, 9)[:-1]]; s.fill(s.line([(cx, cy), (cx, cy - 4.6)], 1) | s.line([(cx, cy), (cx + 3.4, cy + 1.6)], 1), hexc('2a2024'), lit=False); s.fill(s.rect(cx - 1.4, cy - 11.4, cx + 1.8, cy - 8.6), hexc('e8c868')); s.fill(ell(s, cx - 13, cy - 3, 4, 8.4), hexc('d8ac50')); s.fill(ell(s, cx - 13, cy - 3, 2.6, 6.6), hexc('f0d078')); s.fill(s.line([(cx + 7, cy + 7), (cx + 14, cy + 22), (cx + 26, cy + 20)], 1), hexc('e8c868')); s.lamps += [(cx, cy, 90, hexc('ffe0a0'), .9), (222, 60, 60, hexc('ffd8b8'), .4)]; tae(s, 100, 108, 6.2); return s

@scene
def hg_whisper():
    """제단 앞방: 왼쪽은 빈 벽. 벽화조차 거기만 비었다. 그 벽이 세 번 울린다"""
    s = Scene('hgr', 5131); s.t = dict(s.t, wall='6a4038', wall2='563029', floor='5c3a34', amb=.66); hall(s, 176, 8, 402, 62, seed=5132); mural(s, 180, 12, 258, 58, 5133, 'b0745c', 1.3, .7); mural(s, 340, 12, 400, 58, 5134, 'b0745c', 1.3, .7)
    s.fill(s.poly([(0, -8), (176, 8), (176, 62), (0, H - 6)]), hexc('a08a80')); s.fill(s.poly([(0, -8), (176, 8), (176, 62), (0, H - 6)]) & (s.noise(26, 12, 3, seed=5135) > .56), hexc('94796f')); [s.fill((np.abs(np.hypot((s.X - 96) / 1.0, (s.Y - 44) / .82) - q) < w) & s.poly([(0, -8), (176, 8), (176, 62), (0, H - 6)]), hexc('fff0dc'), a, lit=False) for q, w, a in ((5, 1.6, .95), (14, 1.0, .7), (18, 1.0, .7), (32, .8, .4), (36, .8, .4), (52, .6, .2))]; s.lamps.append((96, 44, 90, hexc('ffe8d0'), .8))
    d = s.rect(266, 14, 332, 62); s.fill(d, hexc('c89a58')); s.fill(s.rect(271, 18, 327, 62), hexc('4a2a24')); [bar_(s, x, 20, x + 26, 62, '7a4a34') for x in (272, 300)]; s.glowfill(s.rect(298, 20, 300, 62), hexc('ffd890'), .9); s.fill(s.disc(299, 36, 9), hexc('e8b850')); s.fill(s.disc(299, 36, 6.4), hexc('a8483c')); [s.fill(s.line([(299 + 9 * np.cos(a), 36 + 9 * np.sin(a)), (299 + 13 * np.cos(a), 36 + 13 * np.sin(a))], 1), hexc('e8b850')) for a in np.linspace(0, 6.28, 13)[:-1]]; s.lamps.append((299, 40, 60, hexc('ffd890'), .6))
    mesha(s, 178, 95, 3.7, arm='up'); ver(s, 206, 97, 3.4); asl(s, 236, 96, 3.7, True); eri(s, 270, 98, 3.7, 'closed'); tae(s, 140, 99, 3.8); han(s, 304, 100, 3.8); return s

def altar_bg(seed):
    """태양 제단: 하늘 같은 천장과 돌로 만든 해, 반은 금빛 반은 검붉은 모래"""
    s = Scene('hgg', seed); s.t = dict(s.t, amb=.86, ambc=(1.03, .98, .92)); L = s.X < 205 + (s.Y - 60) * .3; s.rgb = np.where(L[..., None], s.vgrad([(0, hexc('5a8aa0')), (30, hexc('b8b890')), (60, hexc('f0d090'))]), s.vgrad([(0, hexc('2a1428')), (30, hexc('5a1c2c')), (60, hexc('9a3430'))])); n = s.noise(60, 9, 4, seed=seed + 1); s.fill((s.Y < 58) & (n > .58), hexc('fff0cc'), .30, lit=False); r = rnd(seed + 2); [s.fill(s.rect(x, y, x + 1, y + 1), hexc('ffd8c8'), .8, lit=False) for x, y in zip(r.uniform(214, W, 60), r.uniform(0, 44, 60))]
    [s.fill(s.poly([(x - 7, 64), (x - 5.6, -4), (x + 5.6, -4), (x + 7, 64)]), hexc(c)) or s.fill(s.poly([(x + 1, 64), (x + 1, -4), (x + 5.6, -4), (x + 7, 64)]), hexc(c) * .8) or mural(s, x - 5, 6, x + 5, 58, seed + int(x), '7a5030' if x < 205 else 'c87868', .9, .7) or bar_(s, x - 10, 61, x + 10, 66, c) for x, c in ((22, 'e0c080'), (70, 'd8b878'), (118, 'd0b070'), (292, '6a3034'), (340, '743438'), (388, '7c383c'))]
    m = s.Y > 63 + 1.6 * np.sin(s.X / 17); s.fill(m & L, s.vgrad([(62, hexc('f4d488')), (H, hexc('d8a448'))])); s.fill(m & ~L, s.vgrad([(62, hexc('8a2c34')), (H, hexc('5a1a24'))])); w_ = np.sin((s.Y - 62) * 1.3 + np.sin(s.X / 22) * 2) > .72; s.fill(m & L & w_, hexc('c08c38'), .7); s.fill(m & ~L & w_, hexc('b8444a'), .7); s.fill(m & (np.abs(s.X - 205 - (s.Y - 60) * .3) < 1.2), hexc('fff0d0'), lit=False); return s, L
def stonesun(s, x, y, r, k=1.0):
    [s.fill(s.poly([(x + r * 1.02 * np.cos(a - .12), y + r * 1.02 * np.sin(a - .12)), (x + r * 1.5 * np.cos(a), y + r * 1.5 * np.sin(a)), (x + r * 1.02 * np.cos(a + .12), y + r * 1.02 * np.sin(a + .12))]), hexc('e0b860'), lit=False) for a in np.linspace(0, 6.283, 17)[:-1]]; s.fill(s.disc(x, y, r), hexc('d8b070'), lit=False); s.fill(s.disc(x, y, r * .82), hexc('f8e0a0'), lit=False); s.fill(s.disc(x, y, r * .56), hexc('d8b070'), lit=False); s.glowfill(s.disc(x, y, r * .42), hexc('fff8d0'), .8 * k); s.lamps.append((x, y, r * 9, hexc('ffe8a8'), .55 * k))
@scene
def hg_altar_room():
    """태양 제단의 방: 천장에 거꾸로 선 하얀 사제, 얼굴 자리의 모래시계"""
    s, L = altar_bg(5141); stonesun(s, 205, 9, 12); s.fill(s.poly([(166, 84), (176, 70), (236, 70), (246, 84)]), hexc('c8a068')); s.fill(s.rect(172, 67, 240, 71), hexc('f0d8a0')); s.fill(s.poly([(205, 67), (240, 67), (240, 71), (236, 71), (246, 84), (205, 84)]), hexc('6a3034'), .45); mural(s, 180, 72, 232, 83, 5142, '7a4a30', 1.0, .7)
    x = 128; rb = s.poly([(x - 5, 5), (x + 5, 5), (x + 15, 33), (x + 9, 30), (x + 5, 36), (x, 31), (x - 6, 36), (x - 9, 30), (x - 15, 33)]); s.fill(s.rect(x - 14, -2, x + 14, 3), hexc('c89a50')); s.fill(s.rect(x - 5, 2, x - 1, 8) | s.rect(x + 1, 2, x + 5, 8), hexc('d8c8a8')); s.fill(rb, hexc('f4f0e4')); s.fill(rb & (s.X > x + 3), hexc('cfc8bc')); s.fill(s.line([(x - 13, 20), (x - 22, 30)], 3) | s.line([(x + 13, 20), (x + 22, 30)], 3), hexc('f0ece0')); s.fill(s.rect(x - 8, 24, x + 8, 26), hexc('d8a840')); hourg(s, x, 50, 13, 17, 'e04a50', True, .5, frame='e0b860'); s.lamps.append((x, 40, 70, hexc('ffd8c0'), .8))
    [thread(s, q, 16, 64, GO, 1.4, .7, seed=5143 + q) for q in (48, 94)]; [thread(s, q, 4, 66, 'd8404a', 1.4, .7, True, 5143 + q) for q in (264, 316, 362)]; motes(s, 60, (0, 4, 205, 62), 'fff0c0', 5150); motes(s, 60, (212, 4, W, 62), 'ff7a78', 5151)
    ver(s, 300, 90, 3.1); mesha(s, 366, 90, 3.0); s.fill(ell(s, 366, 92, 11, 2.6), hexc('9a5a54')); eri(s, 334, 94, 3.4, 'closed'); asl(s, 262, 95, 3.6, True); tae(s, 78, 99, 3.8); han(s, 112, 100, 3.8); return s
@scene
def hg_altar():
    """제단에 내려앉은 돌 해: 달아오른 글씨, 가운데에는 갈라진 땅을 붙든 못"""
    s, L = altar_bg(5161); s.fill(s.poly([(96, H), (118, 74), (292, 74), (314, H)]), hexc('b88c58')); s.fill(s.rect(112, 70, 298, 76), hexc('ecd098')); s.fill(s.poly([(205, 70), (298, 70), (298, 76), (292, 76), (314, H), (205, H)]), hexc('5a2a30'), .45); x, y, r = 205, 38, 33; stonesun(s, x, y, r, .5); s.fill(s.disc(x, y, r * .84), hexc('e8c078'), lit=False); s.fill(s.disc(x, y, 14), hexc('4a2c24'), lit=False)
    s.fill(s.poly([(x - 14, y + 1), (x - 3, y + 1), (x - 1, y + 13), (x - 8, y + 12)]) & s.disc(x, y, 14), hexc('d89a58'), lit=False); s.fill(s.poly([(x + 14, y + 1), (x + 3, y + 1), (x + 1, y + 13), (x + 8, y + 12)]) & s.disc(x, y, 14), hexc('d89a58'), lit=False); s.glowfill(s.poly([(x - 3, y - 7), (x + 3, y - 7), (x + .6, y + 12), (x - .6, y + 12)]), hexc('fff0c0'), 1.0); s.glowfill(s.rect(x - 5.6, y - 10, x + 5.6, y - 6.6), hexc('fff0c0'), 1.0); s.fill(s.rect(x - .4, y - 9.6, x + .8, y - 7), hexc('8a2c20'), lit=False)
    rr = rnd(5162)
    for i in range(34):
        a = i / 34 * 6.283 + .09; q = r * (.60 + .16 * (i % 2)); s.glowfill(s.poly([(x + q * np.cos(a) - 1.6, y + q * np.sin(a) - .7), (x + q * np.cos(a) + 1.6, y + q * np.sin(a) - .7), (x + q * np.cos(a) + rr.uniform(-1.6, 1.6), y + q * np.sin(a) + 1)]), hexc('ff6a30'), 1.0)
    s.lamps += [(x, y, 170, hexc('ffd890'), .7)]; s.fill(s.poly([(222, 66), (252, 63), (255, 70), (225, 73)]), hexc('fff8ea')); s.fill(s.poly([(228, 71), (256, 68), (256, 70), (229, 73)]), hexc('26262e')); ver(s, 262, 94, 3.8); tae(s, 116, 99, 4.0); han(s, 296, 100, 4.0); w_ = s.poly([(330, 84), (350, 82), (366, 86), (348, 89)]); s.fill(w_, hexc('f4f0e4')); hourg(s, 338, 85, 7, 9, 'e8c068', False, .05, .9); asl(s, 74, 93, 3.4, True); eri(s, 384, 97, 3.5, 'closed'); mesha(s, 44, 95, 3.3); return s

@scene
def hg_collapse():
    """무너지는 층: 비처럼 쏟아지는 모래시계 수백 개, 업힌 사람, 저 혼자 앞서 굴러가는 삼단 통"""
    s, L = altar_bg(5171); s.rgb *= .8; r = rnd(5172); [s.fill(s.poly([(x, 30 + r.uniform(0, 20)), (x + r.uniform(6, 14), 28), (x + r.uniform(8, 18), 66), (x - 4, 66)]), hexc('5a3a34')) for x in (20, 74, 300, 352)]
    d = arch(s, 366, 396, 24, 72, None); s.glowfill(d, hexc('fff0cc'), 1.0); s.lamps.append((382, 50, 130, hexc('ffeec0'), 1.0))
    for i in range(46): x, y = r.uniform(0, 356), r.uniform(-4, 66); q = r.uniform(5, 15) * (1.2 if y < 40 else .8); up = x > 205; hourg(s, x, y + q, q * .62, q, GO if not up else 'd83c46', up, r.uniform(.3, .7), r.uniform(-.9, .9), a=1.0); s.fill(s.line([(x, y - 2), (x + 1, y - 10 - q * .4)], 1), hexc('fff0d8'), .35, lit=False)
    for x, y, c in ((60, 82, GO), (150, 90, GO), (238, 80, 'd83c46'), (318, 92, 'd83c46')): s.glowfill(ell(s, x, y, 15, 3), hexc(c), .5); [s.fill(s.poly([(x + a, y), (x + a + 2.4, y - 5), (x + a + 3, y)]), hexc('e0ece8'), .8) for a in (-9, -2, 6)]
    cx = np.abs(s.X - (190 + 14 * np.sin(s.Y / 5))) < 2; s.fill(cx & (s.Y > 66), hexc('140a0c'), lit=False)
    x, y, k = 214, 95, 3.6; mesha(s, x, y, k); s.fill(s.poly([(x - 13, y - 25), (x - 3, y - 27), (x - 2, y - 13), (x - 14, y - 12)]), hexc('6a6e78')); s.fill(s.disc(x - 5, y - 30, 4.6), hexc('9c9aa2')); s.fill(s.disc(x - 3.6, y - 29, 3) & (s.X > x - 5), hexc('f0dccc')); s.fill(s.line([(x - 12, y - 13), (x - 4, y - 7)], 3), hexc('4a4e58'))
    asl(s, 166, 92, 3.6, True, arm='up'); eri(s, 264, 94, 3.6, 'open'); s.fill(s.rect(281, 60, 288, 62), hexc('17181f'), lit=False); tae(s, 106, 98, 4.0); han(s, 70, 99, 4.0); [s.fill(s.poly([(x0 - 14, yy), (x0 - 4, yy - .8), (x0 - 4, yy + .6)]), hexc('fff0d8'), .7) for x0, yy in ((106, 84), (70, 82), (166, 78), (210, 84))]
    for i, c in enumerate(('b03a48', 'c84a54', 'b03a48')): a = -.4; xx, yy = 338 + i * 3.4, 84 - i * 1.4; s.fill(s.poly([(xx - 5, yy - 4), (xx + 3, yy - 6), (xx + 5, yy + 1), (xx - 3, yy + 3)]), hexc(c)); s.fill(s.line([(xx - 5, yy - 4), (xx + 3, yy - 6)], 1), hexc('f0c860'))
    [s.fill(np.abs(np.hypot(s.X - 326 + i * 9, s.Y - 86 - i) - 5) < .6, hexc('fff0d8'), .4 - i * .1) for i in range(3)]; return s

# ================================================================ 금요일 밤 ~ 토요일. 카이로
@scene
def hg_fireworks():
    """탑 앞 광장의 금요일 밤: 52에서 53으로 넘어간 숫자판, 불꽃, 만 명의 뒷모습"""
    s = Scene('cmp', 5201); s.sky(horizon=60, clouds=False); r = rnd(5202)
    for x, y, q, c in ((70, 20, 22, 'ffb050'), (128, 34, 14, '5ae0cc'), (300, 16, 24, 'ff6a80'), (350, 36, 15, 'ffe080'), (30, 42, 11, 'c8a0ff'), (264, 38, 10, '8ae0ff')):
        for a in np.linspace(0, 6.283, 19)[:-1]:
            for t in np.linspace(.35, 1, 6): px, py = x + q * t * np.cos(a), y + q * t * np.sin(a) * .9 + t * t * 3; s.glowfill(s.rect(px, py, px + (1.8 if t > .9 else 1), py + (1.8 if t > .9 else 1)), hexc(c), .5 + .6 * t)
        s.lamps.append((x, y, q * 3.4, hexc(c), .5))
    ctower(s, 205, 46, -24, 62, True); cairo(s, 61, 5203, .3, .8, .5, -4, 160); cairo(s, 61, 5204, .3, .8, .5, 250, W); g = s.rect(0, 61, W, H); s.fill(g, s.vgrad([(61, hexc('9a7c5c')), (H, hexc('6a5450'))]))
    bar_(s, 168, 18, 242, 56, '14202a'); bar_(s, 166, 16, 244, 19, 'c8a050'); bar_(s, 166, 55, 244, 58, 'c8a050'); SEG = {'5': ((0, 0, 5, 1), (0, 0, 1, 4), (0, 3, 5, 4), (4, 3, 5, 7), (0, 6, 5, 7)), '3': ((0, 0, 5, 1), (4, 0, 5, 7), (0, 3, 5, 4), (0, 6, 5, 7))}
    for d, x in (('5', 176), ('3', 209)): [s.glowfill(s.rect(x + a * 5, 21 + b * 4.6, x + c * 5, 21 + e * 4.6), hexc('ffc850'), 1.2) for a, b, c, e in SEG[d]]
    s.lamps.append((205, 38, 120, hexc('ffd070'), .9))
    for ro, (y, n, k) in enumerate(((66, 74, .9), (71, 62, 1.15), (77, 48, 1.5), (84, 36, 1.9))):
        for i in range(n): x = (i + r.uniform(-.3, .3)) * (W + 12) / n - 4; c = ('4a4a6a', '6a4a5a', '3a5a6a', '7a6a5a', '5a4a7a')[int(r.integers(5))]; s.fill(s.disc(x, y - 5 * k, 1.5 * k), hexc('2a2230')); s.fill(s.poly([(x - 1.9 * k, y + 2), (x - 1.6 * k, y - 3.6 * k), (x + 1.6 * k, y - 3.6 * k), (x + 1.9 * k, y + 2)]), hexc(c)); r.random() < .22 and s.fill(s.line([(x + 1.4 * k, y - 3 * k), (x + 2 * k, y - 7 * k)], 1), hexc('b08058'))
    b = s.poly([(0, 88), (W, 88), (W, H), (0, H)]); s.fill(b, hexc('4a3c44')); [s.fill(s.rect(0, y, W, y + 1), hexc('7a6458')) for y in (88, 94)]; [f(s, x, y, k) for f, x, y, k in ((tae, 150, 100, 3.4), (han, 174, 101, 3.4), (asl, 204, 99, 3.2), (ver, 234, 100, 3.1), (lambda *a: eri(*a, 'closed'), 262, 101, 3.3), (mesha, 330, 99, 3.2))]; soldier(s, 350, 99, 3.0); s.fill(s.rect(347, 88, 353, 90), hexc('f8f4ea')); s.fill(s.line([(318, 97), (310, 97.6)], 1), hexc('fff0d0'), .7); return s

@scene
def hg_roof_night():
    """새벽 1시의 숙소 옥상: 맞춰 놓은 얇은 종이 두 장, 화약 연기, 남쪽 끝의 붉은 줄"""
    s = Scene('cmp', 5211); s.t = dict(s.t, sky=[(0, '060c24'), (34, '101c40'), (60, '2a3658'), (90, '4a4a68')]); s.sky(horizon=60, cloud_y=(10, 26)); fog(s, 30, 9, .45, 5212, '8a8aa8'); fogwall(s, 60, 50, 5213, .7, .2); s.fill(s.rect(0, 40, 300, 60), hexc('1a2448'), .55, lit=False); cairo(s, 61, 5214, .34, .72, .22); ctower(s, 100, 20, -6, 61, True); cairo(s, 80, 5215, .06, 1.1, .16, -4, W, 'b3', .1, (8, 18))
    f_ = s.rect(0, 78, W, H); s.fill(f_, hexc('6a6274')); s.fill(f_ & (s.noise(9, 3, 2, seed=5216) > .6), hexc('5a5266')); bar_(s, 0, 72, W, 80, '7c7488'); bar_(s, 0, 71, W, 73, 'a098a8'); bar_(s, 166, 82, 252, 85, 'b08a5c'); bar_(s, 172, 85, 176, 98, '6a4e3c'); bar_(s, 242, 85, 246, 98, '6a4e3c')
    s.fill(s.poly([(182, 82), (186, 77), (208, 77), (207.4, 82)]), hexc('fff8e8')); s.fill(s.poly([(209, 82), (209.6, 77), (232, 77), (236, 82)]), hexc('fff8e8')); s.glowfill(s.disc(208.4, 79.4, 2.4), hexc('d8784a'), .3); [s.fill(ell(s, x, y, 1.3, .8), hexc('c83a34'), lit=False) for x, y in ((190, 80.6), (195, 80), (200, 80.8), (214, 80.4), (219, 80), (224, 80.8), (229, 80.2))]; lantern(s, 242, 78, 1.3, r=96)
    ver(s, 150, 97, 3.6); asl(s, 272, 97, 3.7, True); eri(s, 304, 98, 3.7, 'closed'); tae(s, 118, 100, 3.8); han(s, 338, 100, 3.8); s.lamps += [(209, 76, 80, hexc('ffdca0'), .8)]; bar_(s, 30, 60, 52, 80, '5a5470'); s.fill(ell(s, 41, 60, 11, 2), hexc('7a7490')); return s

@scene
def hg_airport():
    """활주로 위의 책상 하나: 나란히 앉은 관리 넷, 펼쳐진 가방, 관용기의 계단"""
    s = Scene('cai', 5221); s.sky(horizon=52, cloud_y=(6, 22)); cairo(s, 53, 5222, .5, .5, 0); ctower(s, 60, 9, -4, 53, False); s.fill(s.rect(0, 52, W, H), s.vgrad([(52, hexc('d8c49c')), (H, hexc('b8a078'))])); [s.fill(s.poly([(60 + i * 70, 54), (63 + i * 70, 54), (40 + i * 96, H), (30 + i * 96, H)]), hexc('f4ead0'), .6) for i in range(5)]; n = s.noise(30, 2, 2, seed=5223); s.fill((s.Y > 52) & (s.Y < 62) & (n > .55), hexc('f8ecc8'), .5)
    b = ell(s, 300, 34, 116, 15); s.fill(b, hexc('f4f4f0')); s.fill(b & (s.Y > 38), hexc('c8ccd0')); s.fill(b & (np.abs(s.Y - 36) < 1.2), hexc('2f5a9a')); s.fill(s.poly([(388, 30), (404, -4), (W + 6, -4), (W, 34)]), hexc('2f5a9a')); [s.fill(ell(s, x, 30, 1.6, 2.2), hexc('3a4a5a')) for x in range(226, 384, 10)]; s.fill(s.poly([(270, 40), (330, 40), (380, 54), (356, 54)]), hexc('b0b6bc')); s.fill(ell(s, 316, 48, 12, 4.6), hexc('8a9298')); [s.fill(s.rect(x, 46, x + 3, 58), hexc('5a6068')) or s.fill(s.disc(x + 1.5, 59, 3), hexc('26262c')) for x in (222, 352)]; s.fill(s.poly([(186, 31), (196, 26), (204, 27), (202, 32)]), hexc('2a3a4a'))
    bar_(s, 212, 24, 224, 46, '4a5058'); s.fill(s.poly([(212, 46), (224, 46), (206, 74), (188, 74)]), hexc('a8aeb4')); [s.fill(s.line([(211 - i * 3.6, 48 + i * 4), (223 - i * 3.0, 48 + i * 4)], 1), hexc('6a7278')) for i in range(7)]; s.fill(s.line([(210, 34), (185, 66)], 1) | s.line([(226, 36), (209, 66)], 1), hexc('6a7278'))
    for i, x in enumerate((78, 104, 130, 156)): fig(s, x, 91, 3.0, hair=('1c1a20', '3a3a3e', '1c1a20', '8a8a8c')[i], coat='4a5448', legs='2c322c', skin='b08058'); s.fill(s.rect(x - 4, 63.6, x + 4, 65.4), hexc('c8b070')); s.fill(s.rect(x + 1, 71, x + 4, 73), hexc('e8c050'))
    bar_(s, 62, 78, 176, 82, 'c89a60'); bar_(s, 64, 82, 174, 97, '9a7044'); bar_(s, 64, 82, 174, 84, '7a5634'); s.fill(s.poly([(66, 78), (69, 71), (90, 71), (92, 78)]), hexc('5a6a8a')); [bar_(s, x, 73, x + w, 78, c) for x, w, c in ((94, 5, '3a4a7a'), (101, 4, '3a4a7a'), (107, 7, 'f4f0e4'), (116, 5, 'e8b8a0'))]; s.fill(s.disc(118.6, 71.6, 2.4), hexc('f0d0b0')); bar_(s, 126, 66, 146, 78, '6a4a34'); bar_(s, 128, 67, 144, 69, 'f4ecd8'); bar_(s, 148, 73, 170, 78, 'f8f4e8'); s.glowfill(s.disc(158, 91, 0), hexc('ffffff'), 0); s.fill(s.disc(172, 73.6, 1.8), hexc('d86a58'))
    ver(s, 196, 95, 3.5); asl(s, 226, 96, 3.7, True); tae(s, 40, 100, 3.8, arm=None); han(s, 16, 101, 3.8); eri(s, 254, 98, 3.6); mesha(s, 330, 95, 3.6, arm='up'); naser(s, 358, 96, 3.6); s.fill(s.poly([(352, 74), (358, 71), (366, 80), (354, 84)]), hexc('f8f4ea')); return s

# ================================================================ 서울. 장마
@scene
def hg_bureau_rain():
    """비 오는 국장실: 라면 냄비 셋, 2014년의 서류철, 펴 놓은 얇은 종이"""
    s = Scene('rnd', 5301); s.fill(np.ones((H, W), bool), hexc('8a7c6c')); bar_(s, 0, 66, W, H, '6a5a4e'); [s.fill(s.line([(205 + i * 20, 66), (205 + i * 46, H)], 1) & (s.Y > 66), hexc('584a40')) for i in range(-9, 10)]; w_ = s.rect(112, 8, 300, 56); k = s.rgb.copy(), s.emis.copy(), s.lit.copy(); s.sky(horizon=52, cloud_y=(8, 30)); s.skyline(48, 30, 5302, .5, 'b1', .06, wins=26); tower(s, 256, 13, -4, 46); s.fill(s.rect(0, 46, W, 60), hexc('9a8468')); s.fill(s.rect(0, 46, W, 60) & (s.noise(18, 1.6, 2, seed=5303) > .55), hexc('b09a7c')); r = rnd(5304)
    [s.fill(s.rect(x, y, x + 1, y + l), hexc('e4ecf4'), .55, lit=False) for x, y, l in zip(r.uniform(112, 300, 70), r.uniform(6, 50, 70), r.uniform(3, 10, 70))]
    for a, b in zip((s.rgb, s.emis, s.lit), k): a[~w_] = b[~w_]
    [bar_(s, x, 6, x + 3, 58, '5a4c42') for x in (110, 173, 236, 299)]; bar_(s, 108, 5, 304, 8, '5a4c42'); bar_(s, 108, 56, 304, 60, '6e5e50'); bar_(s, 8, 12, 98, 68, '5a4438'); [books(s, 11, 96, y, 13, ('4a6a5c', 'b8a078', '7a4a3a', '4a5a6a', 'c8c0a8', '8a3a32'), 5305 + y) for y in (28, 46, 64)]; bar_(s, 326, 16, 376, 50, 'c8bca0'); [bar_(s, 330, 20 + i * 6, 372 - (i % 3) * 8, 21.4 + i * 6, '7a7060') for i in range(5)]; bar_(s, 336, 30, 366, 46, 'e8dcc0'); glyph(s, 'jar', 346, 33, 1.6, 'b88a50')
    fig(s, 210, 84, 4.0, **HANJ); bar_(s, 122, 74, 300, 79, '9a6a48'); bar_(s, 126, 79, 296, H, '74503a'); s.fill(s.poly([(214, 74), (218, 66), (252, 66), (256, 74)]), hexc('e8d8b0')); s.fill(s.poly([(216, 74), (220, 67), (250, 67), (253, 74)]), hexc('d0b888')); s.fill(s.rect(226, 69, 244, 71.4), hexc('8a3a32')); s.fill(s.poly([(254, 66), (258, 67), (256, 69), (259, 71), (256, 72), (258, 74), (254, 74)]), hexc('fffaf0'))       # 찢긴 자국
    s.fill(s.poly([(158, 74), (162, 69), (184, 69), (184, 74)]), hexc('fffaf0')); [s.fill(ell(s, 164 + i * 3, 71.6 + (i % 2), 1.1, .8), hexc('c83a34'), lit=False) for i in range(6)]; [s.fill(ell(s, x, 72, 7, 3), hexc('d8b040')) or s.fill(ell(s, x, 70.6, 6, 1.8), hexc('d86a30')) or wisp(s, x, 68, 14, .5) for x in (138, 278)]; s.fill(ell(s, 292, 70, 4, 4.6), hexc('b8603c')); leaves(s, 292, 62, 6, 5, 5306, 12); s.lamps += [(205, 60, 130, hexc('ffdca8'), .55)]; s.glowfill(s.poly([(192, 0), (218, 0), (222, 5), (188, 5)]), hexc('ffe8c0'), .6)
    tae(s, 92, 100, 4.0); return s

@scene
def hg_tower48_rain():
    """구름이 창보다 낮은 48층: 빗속의 거실, 모래를 부은 선인장, 하얀 카드 한 장"""
    s = Scene('rnd', 5311); s.t = dict(s.t, amb=.84); s.fill(np.ones((H, W), bool), hexc('a8aeb4')); w_ = s.rect(20, 8, 390, 64); k = s.rgb.copy(), s.emis.copy(), s.lit.copy(); s.fill(w_, s.vgrad([(8, hexc('6c7a8a')), (30, hexc('98a4b0')), (64, hexc('ccd4d8'))]), lit=False); s.skyline(58, 40, 5312, .62, 'b1', .3, wins=16); tower(s, 118, 17, -4, 60); n = s.noise(46, 9, 4, seed=5313); s.fill(w_ & (s.Y > 40 + n * 16), hexc('e8eef2'), .92, lit=False); s.fill(w_ & (s.Y > 48 + n * 14), hexc('f8fbfc'), .8, lit=False); r = rnd(5314)
    [s.fill(s.rect(x, y, x + 1, y + l) & w_, hexc('f0f6fc'), .5, lit=False) for x, y, l in zip(r.uniform(20, 390, 90), r.uniform(6, 60, 90), r.uniform(3, 14, 90))]
    for a, b in zip((s.rgb, s.emis, s.lit), k): a[~w_] = b[~w_]
    [bar_(s, x, 6, x + 2, 66, '5a626c') for x in (18, 94, 168, 242, 316, 390)]; bar_(s, 0, 0, W, 8, 'c4c8cc'); bar_(s, 0, 64, W, H, '9c948c'); s.fill(s.rect(0, 64, W, H) & (((s.X * .4 + s.Y * 2).astype(int) % 24) == 0), hexc('8a827a')); bar_(s, 18, 62, 392, 66, '6a727c')
    s.fill(s.poly([(214, 80), (366, 80), (376, 88), (206, 88)]), hexc('ece8e2')); bar_(s, 206, 88, 376, 97, 'c8c2ba'); bar_(s, 212, 68, 370, 82, 'f8f6f2'); bar_(s, 96, 78, 190, 81, 'c8a888'); bar_(s, 102, 81, 106, 97, '8a7258'); bar_(s, 180, 81, 184, 97, '8a7258')
    s.fill(s.poly([(108, 69), (126, 69), (123, 78), (111, 78)]), hexc('c87850')); s.fill(ell(s, 117, 69, 8.6, 2), hexc('e8c480')); s.fill(ell(s, 117, 60, 5.4, 9), hexc('4a8a58')); s.fill(ell(s, 111, 58, 2.6, 4), hexc('4a8a58')); [s.fill(s.line([(x, 53), (x, 67)], 1), hexc('3a7048')) for x in (114, 117, 120)]; s.fill(s.disc(117, 50.4, 1.8), hexc('f07a9a')); [s.fill(s.rect(128 + i * 1.7, 76.4 - (i * 7 % 3) * .5, 129 + i * 1.7, 77.4), hexc('e8c480')) for i in range(9)]
    s.fill(s.poly([(150, 78), (152, 73), (170, 73), (172, 78)]), hexc('ffffff'), lit=False); [bar_(s, 155, 74.4 + i * 1.5, 167 - i * 4, 75 + i * 1.5, '6a6a74') for i in range(2)]; han(s, 290, 98, 4.6); s.fill(s.line([(296, 80), (300, 70), (296, 63)], 3), hexc('23242e')); s.glowfill(s.rect(294, 58, 297, 65), hexc('a8e0ff'), .8); s.lamps.append((296, 62, 40, hexc('c8ecff'), .6)); bar_(s, 336, 76, 354, 84, '5a5a50'); s.fill(s.rect(338, 77, 352, 78), hexc('8a8a78')); return s

@scene
def hg_workbench():
    """비 오는 날의 대장간: 모루 위의 인식표 두 장, 화로의 여름, 제일 시원한 돌 위의 고양이"""
    s = Scene('rnn', 5321); s.t = dict(s.t, amb=.60); s.fill(np.ones((H, W), bool), hexc('4a3a34')); brick(s, 0, 0, W, 70, '4c3a34', 5322); bar_(s, 0, 70, W, H, '3a302c'); d = s.rect(300, 34, 392, 78); k = s.rgb.copy(), s.emis.copy(), s.lit.copy(); s.fill(d, s.vgrad([(34, hexc('8a98a4')), (78, hexc('5c6870'))]), lit=False); s.fill(d & (s.Y > 68), hexc('7a868c'), lit=False); r = rnd(5323); [s.fill(s.rect(x, y, x + 1, y + l) & d, hexc('dce6ee'), .7, lit=False) for x, y, l in zip(r.uniform(300, 392, 46), r.uniform(30, 72, 46), r.uniform(5, 16, 46))]; [s.fill(s.rect(300, 8 + i * 3.4, 392, 10.6 + i * 3.4), hexc('7a8288' if i % 2 else '6a7278')) for i in range(8)]
    bar_(s, 296, 6, 300, 80, '2e2624'); bar_(s, 392, 6, 396, 80, '2e2624'); s.lamps.append((346, 60, 80, hexc('c8dcf0'), .5)); bar_(s, 10, 14, 86, 84, '5a4640'); s.fill(s.poly([(18, 14), (78, 14), (66, -4), (30, -4)]), hexc('4a3a36')); bar_(s, 18, 36, 78, 76, '1a0e0c'); s.glowfill(s.rect(21, 52, 75, 76), hexc('ff6a24'), 1.3); s.glowfill(s.rect(30, 60, 66, 74), hexc('ffc850'), 1.2); s.lamps.append((48, 62, 200, hexc('ff8a40'), 1.3))
    bar_(s, 108, 14, 284, 16, '6a5a50'); [bar_(s, x, 16, x + 1.4, 20 + h, c) for x, h, c in ((118, 20, '9aa0aa'), (134, 14, 'b8bcc4'), (150, 24, '8a9098'), (166, 12, 'a8acb4'), (238, 18, '9aa0aa'), (254, 22, 'b8bcc4'), (270, 13, '8a9098'))]; [s.fill(ell(s, x, 22 + h, 4, 3), hexc('6a4a34')) for x, h in ((118, 20), (134, 14), (150, 24), (166, 12), (238, 18), (254, 22), (270, 13))]
    bar_(s, 100, 78, 292, 84, '9a6e48'); bar_(s, 100, 78, 292, 79.4, 'c08c5c'); bar_(s, 104, 84, 288, H, '5a4030')
    for x, c in ((172, 'c8ccd8'), (206, 'd8dce8')): s.fill(s.poly([(x, 77.6), (x + 3, 64), (x + 23, 64), (x + 26, 77.6)]), hexc(c)); s.fill(s.poly([(x + 1.4, 76.4), (x + 4, 65.2), (x + 22, 65.2), (x + 24.6, 76.4)]), hexc(c) * .82); s.fill(s.poly([(x + .6, 75), (x + 3, 64), (x + 23, 64), (x + 22.6, 65.2), (x + 4, 65.2), (x + 2, 76)]), hexc('ffffff')); [s.fill(s.poly([(x + 6 + i * 5, 68), (x + 9.6 + i * 5, 68), (x + 9.8 + i * 5, 73), (x + 5.8 + i * 5, 73)]) & (((s.X.astype(int) + s.Y.astype(int) * 2 + i) % 3) > 0), hexc('3a3e4c')) for i in range(3)]; s.fill(s.disc(x + 13, 62.4, 1.5), hexc('1a1410')); s.fill(s.line([(x + 13, 61), (x + 9, 54), (x + 17, 48), (x + 30, 52)], 1), hexc('c8ccd8'))
    s.fill(s.poly([(242, 78), (246, 68), (270, 68), (272, 78)]), hexc('f8f0dc')); [bar_(s, 249, 70 + i * 2, 266 - (i * 5) % 9, 70.8 + i * 2, '5a4a44') for i in range(4)]; s.fill(s.line([(236, 77), (246, 74)], 1), hexc('e8b850')); s.lamps.append((205, 70, 70, hexc('ffd8a8'), .85))
    fig(s, 130, 92, 4.4, **GOC); bar_(s, 124, 52, 136, 57, '1c1a20'); s.fill(s.rect(125, 55.4, 135, 57.4), hexc('c8a050')); s.fill(s.poly([(126, 60), (134, 60), (133, 66), (127, 66)]), hexc('a8a8a4')); s.fill(s.rect(125, 66, 135, 80), hexc('8a5a38')); bar_(s, 100, 78, 292, 84, '9a6e48'); bar_(s, 100, 78, 292, 79.4, 'c08c5c'); s.fill(ell(s, 326, 90, 22, 4), hexc('7a8288')); cat(s, 326, 90, 2.0, '6a6a74', 1, True); return s

@scene
def hg_dinner():
    """비 새는 꼭대기 층의 저녁: 냄비와 대야와 국그릇, 부침개 석 장, 문어 인형, 구석의 항아리"""
    s = Scene('rnn', 5331); s.t = dict(s.t, amb=.72, ambc=(1.04, .98, .92)); s.fill(np.ones((H, W), bool), hexc('b89c7c')); s.fill(s.rect(0, 0, W, 66) & (s.noise(30, 20, 3, seed=5332) > .60), hexc('a48a6e')); bar_(s, 0, 66, W, H, '8a6444'); [bar_(s, 0, y, W, y + 1, '74523a') for y in (71, 78, 87, 97)]; bar_(s, 0, 0, W, 6, 'd0bc9c'); rainwin(s, 40, 12, 132, 50, 5333, 40, True, 'e8dcc4')
    for x, y0, y1 in ((60, 52, 74), (206, 6, 84), (354, 6, 82)): [s.fill(s.rect(x, y, x + 1.6, y + 3), hexc('d8ecfa'), lit=False) for y in range(int(y0), int(y1), 9)]; s.fill(ell(s, x, y0 + 1, 7, 2), hexc('8a7458'), .8)
    bar_(s, 48, 74, 72, 84, 'b8bcc4'); bar_(s, 44, 75, 76, 77, 'd8dce0'); s.fill(ell(s, 60, 74, 12, 2), hexc('8ab8d0')); s.fill(s.poly([(186, 84), (226, 84), (220, 95), (192, 95)]), hexc('e87a7a')); s.fill(ell(s, 206, 84, 20, 3), hexc('8ab8d0')); s.fill(s.poly([(346, 82), (362, 82), (359, 89), (349, 89)]), hexc('f4f0e4')); s.fill(ell(s, 354, 82, 8, 1.8), hexc('8ab8d0'))
    bar_(s, 148, 30, 262, 66, 'd8c8a8'); bar_(s, 148, 28, 262, 32, '9a7a58'); [bar_(s, x, 8, x + 34, 25, 'c0a07c') or bar_(s, x + 15, 15, x + 18, 17, '7a5a3c') for x in (150, 188, 226)]; bar_(s, 170, 26, 196, 29, '4a4a54'); s.glowfill(s.rect(174, 27.6, 192, 29), hexc('6ac0ff'), .8); s.fill(ell(s, 183, 25.6, 11, 1.6), hexc('e8b450')); wisp(s, 183, 24, 14, .5); s.fill(ell(s, 278, 62, 9, 8), hexc('6a4230')); s.fill(ell(s, 278, 54, 6.6, 1.8), hexc('8a5c44')); bar_(s, 270, 51, 286, 54, '7a4e3a'); s.fill(ell(s, 275, 60, 2, 3), hexc('9a7058'))
    s.fill(ell(s, 206, 0, 16, 5), hexc('f8e8c8')); s.glowfill(ell(s, 206, 5, 12, 2.4), hexc('fff0c8'), 1.0); s.lamps += [(206, 14, 190, hexc('ffe0a8'), .85)]
    s.fill(ell(s, 122, 88, 42, 7), hexc('b07c4c')); s.fill(ell(s, 122, 86.6, 42, 6.4), hexc('d09c64')); [s.fill(ell(s, x, y, 9, 2.4), hexc('ffffff')) or s.fill(ell(s, x, y - .6, 7.6, 1.8), hexc('e0a848')) for x, y in ((108, 86), (128, 84), (140, 88))]; [s.fill(ell(s, x, y, 2.6, 1.2), hexc('f8f4ea')) for x, y in ((92, 85), (120, 90))]
    hs(s, 250, 92, 4.0); s.fill(s.line([(256, 78), (264, 70)], 1), hexc('8a8a94')); s.fill(s.disc(265, 69, 2), hexc('a8a8b0')); yuan(s, 314, 95, 3.9, spear=False)
    for i, (x, y, c) in enumerate(((318, 80, 'f07a6a'), (307, 78, '7ab0e8'), (326, 76, 'f0b850'), (312, 71, 'b088d8'))): s.fill(ell(s, x, y, 4.6, 4), hexc(c)); [s.fill(s.rect(x + a, y + 2, x + a + 1.4, y + 6), hexc(c) * .9) for a in (-4, -1.4, 1.4)]; [s.fill(s.rect(x + a, y - .6, x + a + 1, y + .6), hexc('1c1c24'), lit=False) for a in (-2, 1)]
    tae(s, 86, 98, 4.1); han(s, 156, 99, 4.1); s.fill(ell(s, 372, 92, 5.4, 5), hexc('f07a6a')); [s.fill(s.rect(372 + a, 95, 373.6 + a, 100), hexc('d86658')) for a in (-5, -2, 1, 4)]; [s.fill(s.rect(372 + a, 91, 373 + a, 92.6), hexc('1c1c24'), lit=False) for a in (-2, 1)]; return s

def rainlines(s, n, seed, c='dce8f4', a=.45, top=0): r = rnd(seed); [s.fill(s.line([(x, y), (x - l * .16, y + l)], 1), hexc(c), a * q, lit=False) for x, y, l, q in zip(r.uniform(0, W + 10, n), r.uniform(top - 6, 96, n), r.uniform(5, 15, n), r.uniform(.4, 1, n))]
@scene
def hg_busstop():
    """밤 9시의 버스 정류장: 한쪽으로 기운 우산 하나, 젖은 왼쪽 어깨"""
    s = Scene('rnn', 5341); s.sky(horizon=56, cloud_y=(4, 24)); s.skyline(60, 30, 5342, .5, 'b1', .04, wins=120); tower(s, 60, 15, -4, 58); s.skyline(70, 44, 5343, .24, 'b2', .02, wins=170); bar_(s, 0, 70, W, H, '30383f'); wet(s, 71, 5344, 1.1, ('ffc070', 'ff8a70', '8ac0e0', 'f8e0a0')); bar_(s, 0, 70, W, 72, '5a626a')
    bar_(s, 238, 18, 386, 22, '4a5660'); bar_(s, 234, 16, 390, 19, '7a8690'); [bar_(s, x, 22, x + 2.4, 86, '4a5660') for x in (242, 380)]; s.fill(s.rect(246, 24, 330, 68), hexc('a8c4d8'), .16, lit=False); g = s.rect(336, 26, 376, 70); s.glowfill(g, hexc('ffe0a0'), .55); s.fill(g, s.vgrad([(26, hexc('fff0c8')), (70, hexc('f0b868'))]), lit=False); s.fill(ell(s, 356, 54, 13, 5), hexc('b04a30'), lit=False); s.fill(ell(s, 356, 51, 11, 3), hexc('f8d890'), lit=False); [bar_(s, 342, 33 + i * 4, 370 - i * 9, 35 + i * 4, '8a4a30', lit=False) for i in range(2)]; s.lamps.append((356, 50, 110, hexc('ffd890'), .95))
    bar_(s, 252, 76, 326, 79, '9a7850'); [bar_(s, x, 79, x + 2, 90, '4a5660') for x in (258, 318)]; bar_(s, 248, 28, 286, 40, '10181c'); [s.glowfill(s.rect(x, 31, x + w, 33), hexc('ffb040'), 1.0) for x, w in ((251, 6), (260, 12), (276, 6))]; [s.glowfill(s.rect(x, 35.6, x + w, 37.6), hexc('5af08a'), 1.0) for x, w in ((251, 4), (258, 9), (270, 10))]
    fig(s, 272, 92, 3.0, hair='c8c4c0', coat='7a5a6a', legs='3a3440'); fig(s, 306, 93, 3.0, hair='1c1c22', coat='4a5a7a', legs='23262f'); s.fill(s.rect(300, 78, 303, 86), hexc('8a4a3a'))
    hs(s, 146, 99, 4.8); s.fill(s.rect(136, 66, 141, 82), hexc('1c2840')); tae(s, 178, 100, 4.8); u = [(136, 52), (142, 38), (160, 28), (180, 26), (198, 32), (208, 46)]; s.fill(s.poly(u), hexc('e8b84a')); s.fill(s.poly([(160, 28), (180, 26), (184, 48), (160, 50)]), hexc('f8d070')); s.fill(s.poly([(180, 26), (198, 32), (208, 46), (184, 48)]), hexc('c89838')); s.fill(s.line([(170, 30), (158, 78)], 1), hexc('4a4a54')); rainlines(s, 240, 5345); [s.fill(s.line([(x, y), (x - 3, y + 8)], 1), hexc('e8f4ff'), .9, lit=False) for x, y in ((134, 54), (130, 62), (136, 68), (128, 74), (133, 80), (212, 50))]
    lamp_(s, 24, 16, 90, .8, 'ffd890'); bar_(s, 23, 18, 25, 88, '3a424a'); s.lamps.append((164, 70, 60, hexc('ffe8c0'), .5)); return s

@scene
def hg_ledge():
    """비 내리는 관리국 옥상: 난간에 앉은 사람의 둘레만 공기가 접혀 비가 비켜 흐른다"""
    s = Scene('rnn', 5351); s.sky(horizon=62, cloud_y=(2, 26)); s.skyline(66, 34, 5352, .5, 'b1', .05, wins=140); tower(s, 330, 18, -4, 64); s.skyline(80, 54, 5353, .24, 'b2', .02, wins=200); m = s.poly([(120, 60), (164, 46), (210, 60)]); s.fill(m, hexc('26323a')); bar_(s, 163, 32, 165, 47, '5a6670'); s.glowfill(s.disc(164, 32, 1.2), hexc('ff5a4a'), 1.0); bar_(s, 0, 86, W, H, '3c444c'); wet(s, 87, 5354, .8, ('ffc070', 'ff8a70', '8ac0e0')); bar_(s, 0, 74, W, 87, '5a646c'); bar_(s, 0, 72, W, 76, '8a949c'); rainlines(s, 260, 5355)
    x, y = 176, 50
    for q, a in ((28, .34), (24, .5)): pts = [(x + q * np.cos(t) * (1 if i % 2 else .90), y + q * np.sin(t) * (1 if i % 2 else .90)) for i, t in enumerate(np.linspace(-3.4, .26, 24))]; s.fill(s.line(pts, 1), hexc('c8ecff'), a, lit=False)
    s.fill(np.hypot(s.X - x, s.Y - y) < 22, hexc('26323e'), .75, lit=False); [s.fill(s.line([(x + d * (4 + i * 5), 21 + i * i * 1.1), (x + d * (11 + i * 5), 26 + i * i * 1.6)], 1), hexc('eaf6ff'), .9, lit=False) for d in (-1, 1) for i in range(5)]
    seo(s, x, 84, 4.6); s.fill(s.rect(x - 9, 73, x + 9, 86), hexc('5a646c')); s.fill(s.rect(x - 9, 72, x + 9, 74), hexc('8a949c')); [s.fill(s.rect(x + a, 71, x + a + 4, 84), hexc('2a2c38')) or s.fill(s.rect(x + a, 83, x + a + 5, 86), hexc('16161e')) for a in (-6, 1)]; s.fill(s.rect(x + 8, 60, x + 12, 67), hexc('e8c890')); s.fill(s.rect(x + 8, 62, x + 12, 64), hexc('c85a4a')); s.lamps.append((x, 54, 70, hexc('d8ecff'), .8))
    han(s, 250, 100, 4.8); umb(s, 252, 52, 22, '3a6aa8'); s.lamps += [(252, 72, 56, hexc('d8e4f0'), .55)]; bar_(s, 0, 40, 36, 74, '3a444c'); bar_(s, 4, 46, 32, 72, '2a333a'); s.glowfill(s.rect(12, 48, 24, 52), hexc('ffd890'), .8); s.lamps.append((18, 52, 60, hexc('ffd890'), .6)); return s

@scene
def hg_order():
    """밤 10시 반의 국장실: 종이 석 장에 도장 열네 개, 울리지 않는 전화기"""
    s = Scene('rnn', 5361); s.t = dict(s.t, amb=.62, ambc=(1.03, .98, .95)); s.fill(np.ones((H, W), bool), hexc('6a5848')); w_ = s.rect(100, 4, 310, 40); k = s.rgb.copy(), s.emis.copy(), s.lit.copy(); s.sky(horizon=40, cloud_y=(4, 20)); s.skyline(42, 22, 5362, .4, 'b1', .05, wins=130); tower(s, 264, 12, -6, 40)
    for a, b in zip((s.rgb, s.emis, s.lit), k): a[~w_] = b[~w_]
    [bar_(s, x, 2, x + 3, 42, '4a3c32') for x in (98, 169, 240, 309)]; bar_(s, 96, 40, 314, 44, '5a4a3e'); [s.fill(s.rect(x, 4, x + 1, 4 + l), hexc('b8d0e4'), .6, lit=False) for x, l in ((120, 20), (151, 30), (199, 14), (222, 26), (290, 22))]
    fig(s, 205, 76, 5.4, **HANJ); fig(s, 268, 78, 5.0, **SOM); bar_(s, 40, 56, 370, 62, 'b07c50'); s.fill(s.rect(40, 62, 370, H), hexc('7a5238')); s.fill(s.rect(40, 56, 370, 57.4), hexc('d8a468')); top = s.poly([(40, 60), (370, 60), (392, 90), (18, 90)]); s.fill(top, s.vgrad([(60, hexc('a87448')), (90, hexc('8a5c3a'))])); s.fill(top & (s.noise(40, 1.6, 2, seed=5363) > .58), hexc('976640'), .7); bar_(s, 18, 90, 392, H, '5c3e2c')
    s.fill(s.poly([(150, 64), (184, 64), (182, 86), (142, 86)]), hexc('f0e2b8')); s.fill(s.poly([(188, 63), (222, 63), (224, 86), (185, 86)]), hexc('fffaea')); s.fill(s.poly([(226, 64), (260, 64), (270, 86), (228, 86)]), hexc('fffaea')); [bar_(s, 192, 66 + i * 2.6, 217 - (i % 3) * 5, 67 + i * 2.6, '4a4450') for i in range(5)]; bar_(s, 192, 69.8, 210, 72, 'a82a24', lit=False); r = rnd(5364)
    st = [(231 + (i % 5) * 6.6 + (i // 5) * .6, 68.4 + (i // 5) * 6.2) for i in range(14)]; [s.fill(np.abs(np.hypot((s.X - x) / 1.0, (s.Y - y) / .8) - 2.4) < .7, hexc('d03a30'), lit=False) or s.fill(s.rect(x - 1, y - .6, x + 1, y + .6), hexc('d03a30'), lit=False) for x, y in st]; bar_(s, 154, 68, 178, 69.2, '8a7a54'); [bar_(s, 153 - i * .4, 72 + i * 3, 175 - (i % 2) * 6, 73 + i * 3, '8a7a54') for i in range(4)]
    s.fill(s.poly([(76, 76), (112, 76), (116, 86), (72, 86)]), hexc('1e1c22')); s.fill(s.poly([(78, 68), (110, 68), (112, 74), (76, 74)]), hexc('2c2a32')); s.fill(s.disc(80, 72, 4), hexc('2c2a32')); s.fill(s.disc(108, 72, 4), hexc('2c2a32')); [s.fill(s.rect(86 + (i % 3) * 5, 78 + (i // 3) * 2.4, 89 + (i % 3) * 5, 79.4 + (i // 3) * 2.4), hexc('c8c4bc')) for i in range(9)]; s.fill(s.line([(74, 82), (62, 88), (50, 84), (40, 90)], 1), hexc('1e1c22'))
    s.fill(s.poly([(306, 58), (334, 58), (338, 64), (302, 64)]), hexc('2a7a5a')); s.glowfill(s.rect(304, 64, 336, 65.6), hexc('fff0c0'), 1.2); bar_(s, 319, 65, 321, 80, 'c8a860'); s.fill(ell(s, 320, 81, 9, 2.4), hexc('c8a860')); s.lamps += [(300, 68, 170, hexc('ffdca0'), 1.0), (212, 70, 70, hexc('fff0d0'), .6)]; tae(s, 24, 104, 5.2); han(s, 384, 105, 5.2); return s

def rainy(theme, seed, wins):
    """장마의 서울: 불어난 강, 지하철 입구에 꽂힌 우산들, 물웅덩이"""
    s = Scene(theme, seed); day = theme == 'rnd'; q = 1 if day else .84 if theme == 'rne' else .66; s.sky(horizon=54, cloud_y=(2, 30)); s.skyline(56, 26, seed + 1, .56, 'b1', .06, wins=wins); tower(s, 96, 17, -4, 54); fog(s, 40, 8, .55, seed + 2); s.skyline(62, 42, seed + 3, .30, 'b2', .02, wins=wins); rv = s.rect(0, 61, W, 72); s.fill(rv, hexc('8a7454') * q); s.fill(rv & (s.noise(26, 1.5, 3, seed=seed + 4) > .52), hexc('a89070') * q); s.fill(rv & (s.noise(20, 1.5, 3, seed=seed + 5) > .64), hexc('6e5a40') * q)
    [s.fill(s.poly([(x, 50), (x + 4, 50), (x + 6, 68), (x - 2, 68)]), hexc('8a929a') * q) for x in range(150, 420, 44)]; s.fill(s.poly([(130, 47), (W, 44), (W, 51), (130, 52)]), hexc('a8b0b6') * q); s.fill(s.poly([(130, 47), (W, 44), (W, 45.4), (130, 48.4)]), hexc('c8d0d4') * q); [s.fill(s.rect(x, 44 - (x - 130) * .011, x + 9, 48 - (x - 130) * .011), hexc(c) * q) or s.fill(s.rect(x + 1, 44.8 - (x - 130) * .011, x + 8, 46 - (x - 130) * .011), hexc('ffe8a8'), lit=False) for x, c in ((186, 'c84a4a'), (232, '4a7ab0'), (318, 'e8b040'))]
    s.fill(s.rect(0, 72, W, H), hexc('7c878e') * q); s.fill(s.rect(0, 72, W, H) & (((s.X + s.Y * 2).astype(int) % 26 == 0) | (s.Y.astype(int) % 9 == 0)), hexc('68737a') * q); bar_(s, 0, 70, W, 73, '98a2a8'); wet(s, 73, seed + 6, .5 if day else 1.0, ('ffd890', '8ab8d0', 'e8a080', 'f0e8c0')); [s.fill(ell(s, x, y, a, b), s.C('haze') * 1.18) or s.fill(np.abs(np.hypot((s.X - x) / (a * .5), (s.Y - y) / (b * .5)) - 1) < .16, hexc('f0f6fa'), .8) for x, y, a, b in ((56, 92, 30, 4), (212, 96, 40, 4), (330, 84, 22, 2.6))]
    bar_(s, 268, 46, 372, 50, '3a6a8a'); bar_(s, 266, 44, 374, 47, '5a94b4'); [bar_(s, x, 50, x + 3, 86, '4a5a66') for x in (270, 367)]; s.fill(s.poly([(276, 84), (364, 84), (356, 66), (284, 66)]), hexc('2a3036')); [s.fill(s.rect(278 + i * 1.2, 82 - i * 3, 362 - i * 1.2, 83 - i * 3), hexc('5a646c')) for i in range(6)]; s.glowfill(s.disc(284, 38, 5), hexc('e8883a'), .6); s.fill(s.disc(284, 38, 3), hexc('ffffff'), lit=False); s.glowfill(s.rect(292, 34, 356, 42), hexc('2a5a7a'), .3); [s.fill(s.rect(x, 36, x + w, 40), hexc('ffffff'), lit=False) for x, w in ((297, 5), (305, 7), (315, 4), (322, 8), (334, 5), (342, 9))]; s.lamps.append((320, 60, 70, hexc('ffe8c0'), .4 if day else .9))
    bar_(s, 226, 70, 258, 88, '6a7a86'); bar_(s, 224, 68, 260, 71, '94a4b0'); U = ('b84a4a', 'e8b84a', '4a8a6a', '2a2a34', '8a5aa0', '4a7ab8', 'e88a9a', 'd8d8d4'); [s.fill(s.line([(229 + i * 3.4, 70), (229 + i * 3.4 + (i - 4) * 1.1, 52 + (i * 5) % 7)], 2), hexc(U[i % 8]) * q) for i in range(9)]; tree(s, 24, 84, 46, seed + 7); tree(s, 394, 86, 50, seed + 8); r = rnd(seed + 9)
    for i, (x, y, k) in enumerate(((76, 90, 2.3), (110, 84, 1.9), (138, 94, 2.6), (182, 86, 2.0), (206, 92, 2.4))): fig(s, x, y, k, hair='2a2428', coat=('5a6a8a', '8a6a5a', '5a7a6a', '7a5a7a', '6a6a74')[i], legs='2a2c36'); umb(s, x + .6, y - 9.4 * k, 6.4 * k, U[(i * 3 + 1) % 8])
    not day and [lamp_(s, x, 24, 80, .8, 'ffdc98') or bar_(s, x - .8, 26, x + .8, 74, '4a545c') for x in (160, 48)]; rainlines(s, 230, seed + 10, a=.42 if day else .5); return s
@scene
def rain_day():
    """장마의 낮: 갈색으로 불어난 강, 지하철역 앞의 우산 화분"""
    return rainy('rnd', 5401, 14)
@scene
def rain_evening():
    """장마의 저녁: 젖은 길에 먼저 켜진 불빛"""
    return rainy('rne', 5411, 110)
@scene
def rain_night():
    """장마의 밤"""
    return rainy('rnn', 5421, 190)

def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(S13); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S13[n]().finish(os.path.join(out, n + '.png'), ncolors=232); print('ok', n)
if __name__ == '__main__': main()
