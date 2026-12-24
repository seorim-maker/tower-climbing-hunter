# 본 게임 10챕터 장소 그림. 사용: python3 tools/pixel/scenes_main10.py <폴더> [이름 …]
# 한 가지 색으로 묶는다: 바다 파랑 + 주황 깃발. 지하는 재 회색 + 붉은 잔향. 새벽은 귤색. 서울은 초여름 초록
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main3 import HANJ, BAEK
from scenes_main4 import ver, hs, SOM
from scenes_main6 import water, streak, boat, rail, sit, steam_, mixc
from scenes_main7 import num
from scenes_main8 import palm, gull, sand, planks
from scenes_main9 import bar_, ell, noa, bra, ste, minj, fchair, stars_, cat, tv
import kit
S10 = {}
def scene(f): S10[f.__name__] = f; return f

kit.TH.update({
 'lad': dict(sky=[(0, '3a8cd0'), (34, '78bce8'), (62, 'bce2f0'), (90, 'fbf0d8')], glow=(300, 10, 'fff4d0', .34), moon=None, stars=0,
             cloud=('c4dcec', 'ffffff'), haze='c0dce8', amb=1.0, ambc=(1.03, 1.0, .96), lamp='ffe0a0', win='e4f2fa', sea=('1f6f9c', '4aa8c4', 'eafaf8'),
             b1='d8c8b0', b2='98a8b4', b3='62788a', ground='e0c898', wall='f4ecdc', wall2='dccfb8', floor='c8b088', ceil='f8f4ea', trim='f0802c'),
 'lae': dict(sky=[(0, '34467c'), (26, '7c6a9c'), (48, 'f08a70'), (66, 'ffb068'), (90, 'ffe09a')], glow=(205, 56, 'ffc060', .5), moon=None, stars=6,
             cloud=('6a5c88', 'ffa880'), haze='d08c80', amb=.86, ambc=(1.06, .93, .86), lamp='ffcc70', win='ffd890', sea=('2c4470', 'a0708a', 'ffd890'),
             b1='7a6470', b2='58506e', b3='34344e', ground='b08e70', wall='dcb898', wall2='b08c7c', floor='8a6a54', ceil='4a4056', trim='f0802c'),
 'lan': dict(sky=[(0, '080f28'), (36, '122248'), (64, '233a68'), (90, '3c4c78')], glow=(205, 60, 'ff9850', .14), moon=(56, 15, 6), stars=46,
             cloud=('16244a', '3a4a74'), haze='28386a', amb=.62, ambc=(.95, .96, 1.06), lamp='ffc870', win='ffd888', sea=('0a1834', '1e3a62', 'ffcc80'),
             b1='323c62', b2='202a4c', b3='141b36', ground='5a5660', wall='7c6c66', wall2='5a5052', floor='4e4444', ceil='1a1e34', trim='f0802c'),
 'law': dict(sky=[(0, '36457a'), (26, '7a7298'), (46, 'f0987c'), (62, 'ffb86c'), (90, 'ffe8b0')], glow=(96, 58, 'ffd080', .5), moon=None, stars=12,
             cloud=('6a6890', 'ffb890'), haze='d8a090', amb=.82, ambc=(1.06, .95, .88), lamp='ffd080', win='ffe0a0', sea=('34507c', 'c08c88', 'ffe4a8'),
             b1='7c6c78', b2='585474', b3='363850', ground='a88c78', wall='d8b8a0', wall2='a88c80', floor='8a7060', ceil='4a4458', trim='f0802c'),
 'lau': dict(sky=[(0, '3a1418'), (30, '7a2420'), (56, 'c8442c'), (74, 'f0804a'), (90, 'f8b070')], glow=(205, 62, 'ff7040', .34), moon=None, stars=0,
             cloud=('4a1a1c', 'd8583c'), haze='a04434', amb=.74, ambc=(1.1, .88, .82), lamp='ff8a5a', win='ffb070', sea=('3a1418', '8a2c24', 'ffb070'),
             b1='5a3430', b2='44282a', b3='2a1a1e', ground='7a706c', wall='6a5a58', wall2='4a3e40', floor='766c68', ceil='241a1c', trim='c83c2c'),
 'lag': dict(sky=[(0, '14161c'), (90, '2a2c34')], glow=(205, 30, 'ffe0b0', .06), moon=None, stars=0,
             cloud=('1c1e26', '34363e'), haze='3a3a40', amb=.6, ambc=(1.02, .99, .94), lamp='ffd898', win='ffd888', sea=('12181e', '26343c', 'c8b890'),
             b1='4a4a50', b2='34343a', b3='202026', ground='5a5856', wall='8a8680', wall2='6a6662', floor='5e5a56', ceil='34343a', trim='c8a048'),
 # 서울, 유월
 'jnd': dict(sky=[(0, '4a9cd8'), (36, '8cc8e8'), (64, 'cce8ea'), (90, 'f4f4dc')], glow=(90, 12, 'fff8d8', .34), moon=None, stars=0,
             cloud=('c4dce8', 'ffffff'), haze='c4e0dc', amb=1.0, ambc=(1.0, 1.02, .96), lamp='ffe0a0', win='e8f4fa', sea=('3a7c8c', '78b8b0', 'f0faf0'),
             b1='c0bca8', b2='8ca8a8', b3='5c7c80', ground='b4b8a0', wall='ecead4', wall2='ccd0b4', floor='a8a080', ceil='f4f4e4', trim='4a9a5c'),
 'jne': dict(sky=[(0, '3a508a'), (28, '7c78a8'), (50, 'e49a88'), (68, 'fcc484'), (90, 'fcecb0')], glow=(96, 58, 'ffd070', .44), moon=None, stars=5,
             cloud=('66689a', 'ffbc98'), haze='b8a098', amb=.85, ambc=(1.03, .96, .89), lamp='ffcc70', win='ffd890', sea=('304a6a', '8a8890', 'ffdca8'),
             b1='7c7c78', b2='58667c', b3='34445c', ground='848474', wall='ccc0a4', wall2='a09a88', floor='84785e', ceil='444a5c', trim='4a9a5c'),
 'jnn': dict(sky=[(0, '0a1430'), (36, '142a50'), (64, '28446c'), (90, '405e7c')], glow=(96, 60, 'ffb880', .12), moon=(330, 16, 6), stars=40,
             cloud=('182c4c', '40587a'), haze='284464', amb=.62, ambc=(.95, .98, 1.05), lamp='ffcc70', win='ffd888', sea=('0c1a34', '224058', 'ffcc80'),
             b1='304864', b2='203450', b3='14223a', ground='384854', wall='6c7268', wall2='505a56', floor='4a4a42', ceil='182234', trim='4a9a5c'),
})
OR, BR1, RED = 'f0802c', 'b8c0c8', 'ff5a3c'
ROS = dict(hair='6a5c58', coat='7a5a8c', legs='3a3444', skin='c8906a')     # 로사: 보라 카디건, 목에 줄자
DEW = dict(hair='e4e0d8', coat='34486c', legs='22304a', skin='e8bc9c')     # 파커: 경비 제복
def ros(s, x, y, k, **kw): fig(s, x, y, k, **ROS, **kw); s.fill(s.rect(x - .9 * k, y - 6.9 * k, x - .4 * k, y - 4 * k) | s.rect(x + .5 * k, y - 6.9 * k, x + 1 * k, y - 4.6 * k), hexc('f0d040'))
def dew(s, x, y, k, **kw): fig(s, x, y, k, **DEW, **kw); s.fill(s.rect(x - 1.5 * k, y - 9.6 * k, x + 1.5 * k, y - 8.6 * k), hexc('22304a')); s.fill(s.disc(x + .8 * k, y - 5.6 * k, .5 * k), hexc('ffe070'))
def bk(s, x, y, k, **kw): fig(s, x, y, k, **BAEK, **kw)
def tae(s, x, y, k, **kw): fig(s, x, y, k, **TAE, sword=True, **kw)
def han(s, x, y, k, **kw): fig(s, x, y, k, **HAN, **kw)
def echo(s, fn, a=.62, col=RED, em=.3):
    """잔향: 그린 것을 붉게 비치는 것으로 바꾼다"""
    b, e, l = s.rgb.copy(), s.emis.copy(), s.lit.copy(); fn(); m = np.abs(s.rgb - b).sum(-1) > .004; lum = s.rgb.mean(-1)[..., None]
    s.rgb = np.where(m[..., None], b * (1 - a) + (hexc(col) * .55 + hexc('ffd0a0') * lum * .8) * a, b); s.emis = np.where(m[..., None], hexc(col) * em, e); s.lit = l
def statue(s, x, base, k=1.0, hz=0.0):
    """동상: 주먹을 바다(왼쪽)로 뻗은 사람, 받침대"""
    c = mixc('c8b07c', 'c0dce8', hz) if s.t['amb'] > .9 else mixc('8a7860', '3a4a70', hz) if s.t['amb'] < .7 else mixc('b08c68', 'd08c80', hz); d = c * .74; l = np.clip(c * 1.2, 0, 1)
    bar_(s, x - 11 * k, base - 12 * k, x + 11 * k, base, 'e8e0d0'); s.fill(s.rect(x + 4 * k, base - 12 * k, x + 11 * k, base), hexc('c4bcac')); bar_(s, x - 12.5 * k, base - 13.5 * k, x + 12.5 * k, base - 11.5 * k, 'f8f2e6')
    b = base - 13 * k; s.fill(s.poly([(x - 6 * k, b), (x - 2 * k, b), (x, b - 15 * k), (x - 5 * k, b - 15 * k)]) | s.poly([(x + 7 * k, b), (x + 3 * k, b), (x - 1 * k, b - 15 * k), (x + 4 * k, b - 15 * k)]), d)
    s.fill(s.poly([(x - 6 * k, b - 14 * k), (x + 5 * k, b - 14 * k), (x + 7 * k, b - 30 * k), (x - 6 * k, b - 31 * k)]), c); s.fill(s.poly([(x + 5 * k, b - 28 * k), (x + 13 * k, b - 8 * k), (x + 4 * k, b - 13 * k)]), d); s.fill(s.rect(x - 1 * k, b - 30 * k, x + .4 * k, b - 14 * k), d)
    s.fill(s.poly([(x - 5 * k, b - 31 * k), (x - 5 * k, b - 25.5 * k), (x - 18 * k, b - 31 * k), (x - 18 * k, b - 35 * k)]), l); s.fill(s.disc(x - 19.5 * k, b - 33.4 * k, 3.2 * k), l); s.fill(s.disc(x, b - 35 * k, 4.2 * k), c); s.fill(s.poly([(x - 3 * k, b - 38 * k), (x + 1 * k, b - 41 * k), (x + 5 * k, b - 38 * k), (x + 4.4 * k, b - 33 * k), (x + 2 * k, b - 36 * k)]), d)
def ohall(s, x0, x1, y0, base, seed=1):
    """승리 기념관: 엎드린 하얀 건물, 비스듬한 지붕"""
    n = s.t['amb'] < .7; w = 'f8f4ea' if s.t['amb'] > .9 else '8088a0' if n else 'e8c8b0'; m = s.poly([(x0, base), (x0 + 8, y0 + 9), (x0 + (x1 - x0) * .35, y0), (x1, y0 + 4), (x1, base)]); s.fill(m, hexc(w)); s.fill(m & (s.Y < y0 + 9) & (s.Y > y0 + 6), hexc(w) * .8)
    for i, x in enumerate(np.arange(x0 + 16, x1 - 8, 13)): r_ = s.rect(x, y0 + 13, x + 8, base - 2); s.fill(r_, hexc('6aa8c8' if not n else '2a3858')); s.fill(r_ & (s.X < x + 2), hexc('b8e0f0' if not n else '4a5c84')); n and i % 3 == 0 and s.glowfill(s.rect(x + 1, y0 + 15, x + 7, y0 + 21), hexc('ffd088'), .5)
def flagp(s, x, base, h=34, col=OR, seed=1, w=11):
    bar_(s, x, base - h, x + 1.2, base, 'd8d4c8'); u = (s.X - x) / w; m = (s.X > x + 1) & (s.X < x + w) & (np.abs(s.Y - (base - h + 8 + 1.6 * np.sin(u * 5 + seed))) < 7 - u * 1.4); s.fill(m, hexc(col)); s.fill(m & (np.sin(u * 5 + seed) > .4), hexc(col) * .82); s.fill(m & (np.abs(s.Y - (base - h + 8 + 1.6 * np.sin(u * 5 + seed))) < 1.2) & (u > .25) & (u < .8), hexc('fff4e0'))
def nwall(s, x0, x1, y0, y1, seed=1, blank=True):
    """이름의 벽: 검은 돌, 가는 글씨 줄, 끝에 흰 자리 하나"""
    r = rnd(seed); bar_(s, x0, y0, x1, y1, '22242c'); s.fill(s.rect(x0, y0, x1, y0 + 1.4), hexc('565a66')); g = s.noise(20, 8, 2, seed=seed) > .62; s.fill(s.rect(x0, y0, x1, y1) & g, hexc('2c2f38'))
    for i, a in enumerate(np.arange(x0 + 4, x1 - 6, 17)):
        for j, y in enumerate(np.arange(y0 + 5, y1 - 3, 3.2)):
            q = r.uniform(7, 13); (a + q < x1 - (26 if blank else 3)) and s.fill(s.rect(a, y, a + q, y + 1) & ((s.X * 7 + s.Y * 3).astype(int) % 5 != 0), hexc('a8a498'), .85)
    [bar_(s, a, y0, a + .8, y1, '14161c') for a in np.arange(x0 + 52, x1 - 10, 51)]; blank and bar_(s, x1 - 21, y0 + (y1 - y0) * .42, x1 - 6, y0 + (y1 - y0) * .42 + 4, 'f4efe4')
def cart(s, x, y, k=1.0, lit=True):
    """핫도그 수레: 줄무늬 양산, 쇠 판, 바퀴"""
    [s.fill((np.abs(np.hypot(s.X - x - a * k, s.Y - y + 4 * k) - 4 * k) < 1), hexc('2a2c34')) for a in (-11, 11)]; bar_(s, x - 18 * k, y - 19 * k, x + 18 * k, y - 5 * k, 'd8483c'); bar_(s, x - 18 * k, y - 15 * k, x + 18 * k, y - 12 * k, 'f8e8c8'); bar_(s, x - 20 * k, y - 21 * k, x + 20 * k, y - 19 * k, 'c8d0d8'); bar_(s, x - 1 * k, y - 46 * k, x + .4 * k, y - 21 * k, 'e0e0e0')
    for i in range(6): a = x - 24 * k + i * 8 * k; s.fill(s.poly([(x, y - 54 * k), (a, y - 42 * k), (a + 8 * k, y - 42 * k)]), hexc('f8f0e0' if i % 2 else 'f0802c')); s.fill(ell(s, a + 4 * k, y - 42 * k, 4 * k, 1.8 * k), hexc('f8f0e0' if i % 2 else 'f0802c') * .9)
    [s.fill(ell(s, x + a * k, y - 22 * k, 3.4 * k, 1.3 * k), hexc('c86a3c')) or s.fill(s.rect(x + (a - 2.4) * k, y - 22.8 * k, x + (a + 2.4) * k, y - 22 * k), hexc('ffd040')) for a in (-13, -5, 3)]; bar_(s, x + 10 * k, y - 27 * k, x + 12.4 * k, y - 21 * k, 'ffd040'); bar_(s, x + 14 * k, y - 27 * k, x + 16.4 * k, y - 21 * k, 'd83c30')
    if lit: s.glowfill(s.disc(x - 9 * k, y - 38 * k, 1.8 * k), hexc('ffe8a8'), 1.0); s.lamps.append((x, y - 32 * k, 70 * k, hexc('ffd088'), .8))
def wheel(s, x, y, r, hz=.2, lit=False):
    """관람차"""
    c = hexc('f4f0e8') * (1 - hz) + s.C('haze') * hz; q = np.hypot(s.X - x, s.Y - y); s.fill(s.line([(x, y), (x - r * .6, y + r * 1.2)], 1) | s.line([(x, y), (x + r * .6, y + r * 1.2)], 1), c * .8); s.fill(np.abs(q - r) < .8, c); s.fill(np.abs(q - r * .82) < .5, c * .9)
    for i in range(12): a = i * np.pi / 6 + .13; ax, ay = x + np.cos(a) * r, y + np.sin(a) * r; s.fill(s.line([(x, y), (ax, ay)], 1), c * .9, .7); cc = ['f0802c', '3a8cc8', 'f8d050'][i % 3]; (s.glowfill(s.disc(ax, ay + 1, 2), hexc(cc), .9) if lit else s.fill(s.disc(ax, ay + 1, 2), hexc(cc)))
def pierb(s, x0, x1, y, h=12, col='a87c54'):
    bar_(s, x0, y, x1, y + 3, col); s.fill(s.rect(x0, y + 3, x1, y + 4), hexc(col) * .6); [bar_(s, x, y + 3, x + 2, y + h, '6a4c38') for x in np.arange(x0 + 4, x1, 13)]
def beach(theme, seed, hy=50, sy=64, wins=0):
    s = Scene(theme, seed); s.sky(horizon=hy, cloud_y=(10, 28)); water(s, hy, sy + 3, seed + 1); sand(s, sy, 'ecd4a0' if s.t['amb'] > .9 else 'c89c78' if s.t['amb'] > .7 else '6a6068', seed + 2); f = s.noise(22, 2, 2, seed=seed + 3); s.fill((np.abs(s.Y - sy - (f - .5) * 5) < 1.1), hexc('ffffff'), .8, lit=True); return s
def redwater(s, y0, y1, seed=1, k=.85): m = (s.Y > y0 + 4 * (s.noise(26, 2, 2, seed=seed) - .5) * 2) & (s.Y < y1); s.fill(m, hexc('b83028'), k); s.fill(m & (s.noise(18, 1.3, 2, seed=seed + 1) > .64), hexc('ff7a58'), .9); s.fill(m & (s.noise(18, 1.3, 2, seed=seed + 2) < .34), hexc('701820'), .7)
def ashroom(seed, sky=True, theme='lau'):
    """기념관 지하의 넓은 방: 들보 밑의 붉은 하늘, 재로 덮인 바닥"""
    s = Scene(theme, seed)
    if sky: s.sky(horizon=66, cloud_y=(16, 40)); f = s.noise(34, 7, 3, seed=seed + 1); s.fill((f > .6) & (s.Y < 62), hexc('8a2c24'), .45, lit=False); r = rnd(seed + 5); [s.fill(s.poly([(x, 66), (x + 3, 66 - h * .6), (x + 6, 66 - h), (x + 9, 66 - h * .4), (x + 15, 66)]), hexc('4a2024'), .9, lit=False) for x, h in zip(r.uniform(0, W, 22), r.uniform(4, 15, 22))]
    else: s.fill(np.ones((H, W), bool), hexc('6e6a66')); [bar_(s, 0, y, W, y + .8, '5e5a56') for y in range(14, 66, 12)]; m = s.noise(9, 16, 2, seed=seed + 1) > .66; s.fill(m & (s.Y < 60), hexc('5c5854'), .7)
    [s.fill(s.poly([(x, 0), (x + 7, 0), (205 + (x - 205) * .82 + 5, 11), (205 + (x - 205) * .82, 11)]), hexc('2a2022' if sky else '4a4644')) for x in range(6, W, 50)]; bar_(s, 0, 0, W, 3.4, '1c1618' if sky else '3c3836'); bar_(s, 0, 9, W, 11.4, '342628' if sky else '524e4a')
    s.fill(s.rect(0, 66, W, H), s.vgrad([(66, hexc('9a8a84')), (H, hexc('6a605e'))]) if sky else s.vgrad([(66, hexc('8a8480')), (H, hexc('6a6562'))])); f = s.noise(16, 1.8, 2, seed=seed + 2); s.fill((s.Y > 66) & (f > .62), hexc('b4a49c' if sky else 'a09a94'), .7); s.fill((s.Y > 66) & (f < .32), hexc('544a4a'), .6)
    if sky: r = rnd(seed + 3); [s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('ff9a50'), .8) for x, y in zip(r.uniform(0, W, 34), r.uniform(14, 98, 34))]
    return s
def wclock(s, x, y, t='04:00', c='ff6a4a'): bar_(s, x - 17, y - 5, x + 17, y + 5, '181214'); a, b = t.split(':'); num(s, a, x - 14, y - 3, 1, c, 1.0); s.glowfill(s.rect(x - 1, y - 2, x, y - 1) | s.rect(x - 1, y + 1, x, y + 2), hexc(c), 1.0); num(s, b, x + 4, y - 3, 1, c, 1.0)
def rcore(s, x, y, r, sq=True, a=1.0):
    q = np.hypot(s.X - x, s.Y - y); n = s.noise(5, 5, 2, seed=77); s.rgb += (np.clip(1 - q / (r * 3.4), 0, 1) ** 2)[..., None] * hexc('ff5a38') * .5 * a; s.fill(q < r, hexc('8a1c20'), a, lit=False); s.fill((q < r) & (n > .5), hexc('e8402c'), a, lit=False); s.fill((q < r * .92) & (n > .66), hexc('ffb060'), a, lit=False); s.fill((q < r) & (s.X + s.Y < x + y - r * .7), hexc('ff7a50'), a * .8, lit=False); s.emis = np.where((q < r)[..., None], hexc('ff4a30') * .4 * a, s.emis); s.lamps.append((x, y, r * 6, hexc('ff7048'), .8 * a))
    sq and s.fill(s.rect(x - 3.4, y + r * .45, x + 3.4, y + r * .45 + 6), hexc('fffaf0'), lit=False)
def dog(s, x, y, k=1.0, n=10, sit_=False, a=1.0, d=-1):
    """늙은 개: 열 겹으로 번진 몸, 가슴에 박힌 둥근 시계"""
    for i in range(n - 1, -1, -1):
        o = i * 3.4 * k * (-d); c = hexc('d8c8bc') * (.52 + .4 * (1 - i / 10)) if i else hexc('3a2e30'); t = (.24 + .4 * (1 - i / 10)) * a if i else a; X0 = x + o; y0 = y - i * .5
        if sit_: m = s.poly([(X0 + 10 * k * -d, y0), (X0 - 8 * k * -d, y0), (X0 - 7 * k * -d, y0 - 16 * k), (X0 - 1 * k * -d, y0 - 21 * k), (X0 + 9 * k * -d, y0 - 8 * k)]); hx, hy = X0 - 5 * k * -d, y0 - 23 * k
        else: m = ell(s, X0 + 3 * k * -d, y0 - 14 * k, 15 * k, 6.4 * k); [m := m | s.poly([(X0 + a_ * k * -d - 1.6 * k, y0), (X0 + a_ * k * -d + 1.2 * k, y0), (X0 + (a_ + .6) * k * -d + 2 * k, y0 - 12 * k), (X0 + (a_ + .6) * k * -d - 1.6 * k, y0 - 12 * k)]) for a_ in (-9, -5, 1, 9, 13)]; hx, hy = X0 - 14 * k * -d, y0 - 20 * k; m |= s.poly([(X0 - 6 * k * -d, y0 - 18 * k), (hx, hy - 3 * k), (hx + 2 * k * -d, hy + 5 * k), (X0 - 6 * k * -d, y0 - 9 * k)]) | s.line([(X0 + 16 * k * -d, y0 - 16 * k), (X0 + 24 * k * -d, y0 - 23 * k)], max(1, round(2 * k)))
        m |= ell(s, hx, hy, 5 * k, 4 * k) | s.poly([(hx, hy - 2 * k), (hx - 10 * k * -d, hy), (hx - 9 * k * -d, hy + 3.4 * k), (hx, hy + 3.6 * k)]) | s.poly([(hx + 1 * k * -d, hy - 2 * k), (hx + 3 * k * -d, hy - 8 * k), (hx + 5 * k * -d, hy)]); s.fill(m, c, t)
    s.glowfill(s.disc(hx - 2.4 * k * -d, hy - .6 * k, max(.8, .9 * k)), hexc('ffd080'), 1.1); cx, cy = (x - 2 * k * -d, y - 11 * k) if sit_ else (x - 7 * k * -d, y - 13 * k); s.fill(s.disc(cx, cy, 5 * k), hexc('c89848')); s.fill(s.disc(cx, cy, 4 * k), hexc('fff4dc'), lit=False); s.fill(s.line([(cx, cy), (cx - 2.6 * k, cy - 1.4 * k)], 1) | s.line([(cx, cy), (cx, cy - 2.8 * k)], 1), hexc('3a2020'), lit=False); s.lamps.append((cx, cy, 34 * k, hexc('ffe0a8'), .5))
def dots3(s, y=88, k=1.0, xs=(180, 208, 238), sew=False):
    for x in xs: s.fill(ell(s, x, y, 7 * k, 2.6 * k), hexc('08060a'), lit=False); s.fill(np.abs(np.hypot((s.X - x) / (7 * k), (s.Y - y) / (2.6 * k)) - 1.06) < .14, hexc('d8d0c8'), .7); sew and [s.fill(s.line([(x + a * k, y - 3 * k), (x + (a + 1.6) * k, y + 3 * k)], 1), hexc('d8e0e8')) for a in (-5, -1, 3)]
def corr(seed, amb=.6):
    """콘크리트 복도: 네 개에 하나씩 켜진 등"""
    s = Scene('lag', seed); s.t = dict(s.t, amb=amb); s.fill(np.ones((H, W), bool), hexc('7a7670')); [bar_(s, x, 6, x + 1, 74, '6a6660') for x in range(18, W, 44)]; m = s.noise(12, 9, 2, seed=seed) > .66; s.fill(m, hexc('6c6862'), .7); bar_(s, 0, 0, W, 6, '3a3836'); bar_(s, 0, 8, W, 11, '8a6a4c'); bar_(s, 0, 13, W, 14.4, '5a7078'); s.fill(s.rect(0, 74, W, H), s.vgrad([(74, hexc('6a6662')), (H, hexc('4e4a48'))])); bar_(s, 0, 73, W, 75, '46423e')
    for i, x in enumerate(range(26, W, 44)): on = i % 4 == 1; bar_(s, x - 7, 5, x + 7, 7, '8a8a86'); on and (s.glowfill(s.rect(x - 6, 6, x + 6, 8), hexc('fff0c8'), 1.0), s.lamps.append((x, 16, 80, hexc('ffe4b0'), .9)))
    return s
def sdoor(s, x, y0=16, y1=78, w=30, opened=False):
    bar_(s, x - w - 4, y0 - 4, x + w + 4, y1, '3a3c42'); bar_(s, x - w, y0, x + w, y1, '8a949c' if not opened else 'c84a34'); [bar_(s, x - w, y, x + w, y + 1.2, '6a747c') for y in (y0 + 4, y1 - 6)]; [s.fill(s.disc(a, b, 1.1), hexc('c4ccd4')) for a in (x - w + 4, x + w - 4) for b in np.arange(y0 + 8, y1 - 6, 8)]; bar_(s, x - 1, y0, x + 1, y1, '5a646c'); bar_(s, x - 20, y0 + 9, x + 20, y0 + 21, 'e0b04c'); [bar_(s, x - a, y, x + a, y + 1.4, '6a4a1c') for a, y in ((15, y0 + 12), (11, y0 + 16))]; bar_(s, x - 5, y0 + 25, x + 5, y0 + 38, 'f8f2e4'); [bar_(s, x - 3.6, y0 + 27 + i * 2, x + 3.4, y0 + 27.8 + i * 2, '5a5a68') for i in range(5)]; s.fill(s.disc(x + 15, y0 + 34, 3), hexc('c4ccd4')); s.fill(s.disc(x + 15, y0 + 34, 1.4), hexc('3a3c42'))
def motel(theme, seed, h_win=True):
    s = Scene(theme, seed); n = s.t['amb'] < .9; s.fill(np.ones((H, W), bool), hexc('e8c8a0' if not n else '6a5a5c')); [bar_(s, x, 0, x + 1, 70, 'dcb890' if not n else '5e5054') for x in range(6, W, 14)]; return s

# ================================================================ 이야기
@scene
def la_beach_day():
    """바닷가 한복판의 동상과 하얀 기념관, 등을 맞댄 무대 둘, 주황 깃발과 야자수"""
    s = beach('lad', 3001); ohall(s, 214, W, 30, 66, 3002); statue(s, 192, 68, 1.22); [palm(s, x, 70, 46, i + 5, 1 if i % 2 else -1) for i, x in enumerate((14, 74, 134, 262, 330, 392))]; [flagp(s, x, 72, 34, OR, i) for i, x in enumerate((40, 100, 236, 296, 360))]
    bar_(s, 60, 76, 152, 82, 'b08050'); bar_(s, 62, 71, 150, 76, 'f0802c'); r = rnd(3003); [bar_(s, 66 + i * 7, 84 + j * 5, 70 + i * 7, 87 + j * 5, 'e8483c') for i in range(12) for j in range(2)]; bar_(s, 152, 60, 155, 84, '8a5c3c'); bar_(s, 156, 76, 236, 82, '9a7048'); [bar_(s, 160, 70, 161.4, 76, '3a3a44'), s.fill(s.disc(160.6, 69, 1.6), hexc('2a2a34'))]; [fchair(s, 176 + i * 15, 92 + (i % 2) * 3, .6, c) for i, c in enumerate(('4a7ab0', 'c84a3c', '5a9a5c', 'e0a040'))]
    bk(s, 262, 98, 3.3); minj(s, 286, 98, 2.9); tae(s, 318, 99, 3.2); han(s, 344, 100, 3.25); [gull(s, x, y, .7, True) for x, y in ((120, 18), (138, 24), (158, 15))]; return s
@scene
def la_bookshop_day():
    """해변 서점: 두 번 돌아간 줄, 책 더미와 서명하는 사람, 피켓과 아이스커피"""
    s = Scene('lad', 3011); s.sky(horizon=50, cloud_y=(8, 22)); water(s, 48, 62, 3012); [palm(s, x, 66, 44, x, 1) for x in (18, 52)]; bar_(s, 0, 62, W, H, 'd8ccb8'); [s.fill(s.line([(205 + i * 24, 62), (205 + i * 50, H)], 1), hexc('c0b49c')) for i in range(-9, 10)]
    bar_(s, 96, 6, W, 76, '3a7a9c'); [bar_(s, x, 6, x + 1, 76, '326c8c') for x in range(104, W, 12)]; bar_(s, 96, 6, W, 16, 'f8f0e0'); [bar_(s, x, 9, x + w_, 13, 'f0802c') for x, w_ in ((180, 14), (200, 22), (228, 10), (244, 18))]; [s.fill(s.poly([(x, 18), (x + 14, 18), (x + 16, 28), (x - 2, 28)]), hexc('f0802c' if i % 2 else 'fff4e0')) for i, x in enumerate(range(100, W, 14))]
    bar_(s, 116, 32, 236, 74, 'c89464'); s.fill(s.rect(119, 35, 233, 71), hexc('f8e4b8'), lit=False); r = rnd(3013); [bar_(s, 122 + i * 5.2, y - h, 126 + i * 5.2, y, c) for y in (47, 59, 70) for i, (h, c) in enumerate(zip(r.uniform(6, 10, 21), r.choice(['c83c3c', '3a6cb0', 'f0c040', 'f4f0e4', '4a9a5c', 'f0802c'], 21)))]
    bar_(s, 262, 74, 340, 78, 'f0e0c0'); bar_(s, 264, 78, 338, 96, 'c85a30'); bra(s, 300, 82, 3.1); bar_(s, 262, 74, 340, 78, 'f0e0c0'); bar_(s, 264, 78, 338, 96, 'c85a30'); [bar_(s, 268, 72 - i * 3, 284, 74.4 - i * 3, 'f0802c' if i % 2 else 'fbf4e4') for i in range(7)]; bar_(s, 318, 71, 332, 74, 'fbf6e8')
    [fig(s, x, 94 + (i % 2) * 3, 2.7, hair=h, coat=c) for i, (x, h, c) in enumerate(((246, '5a4030', 'e8c050'), (224, '1c1a20', '4a9a8c'), (202, 'c8a868', 'c85a6a'), (180, '3a2a24', '6a8ac8'), (158, '8a8a90', 'e8e0d0')))]; ros(s, 366, 97, 2.9); bar_(s, 377, 58, 379, 96, 'b08850'); bar_(s, 364, 48, 394, 62, 'fbf6e8'); [bar_(s, 368 + i * 5, 53, 371 + i * 5, 58, '3a3a44') for i in range(4)]
    tae(s, 118, 98, 3.1); han(s, 92, 99, 3.15); return s
@scene
def la_wall_night():
    """밤의 이름 벽: 벽 쪽에 붙여 놓은 종이컵 셋, 사람 쪽의 하나, 앉은 정복"""
    s = Scene('lan', 3021); s.sky(horizon=40, cloud_y=(8, 20)); water(s, 40, 80, 3022); streak(s, 340, 42, 14, 8, 'dfe8ff', .6); nwall(s, 30, 320, 22, 78, 3023); bar_(s, 0, 78, W, H, '6a6468'); s.fill((s.Y > 78) & (s.noise(16, 2, 2, seed=3024) > .62), hexc('767074')); [bar_(s, 128, y, 128 + w_, y + 1.4, 'fff0c8') for y, w_ in ((38, 22), (52, 18), (64, 26))]
    [bar_(s, x, 82, x + 4, 87, 'fffaf0') for x in (126, 136, 146)]; bar_(s, 160, 90, 164, 95, 'fffaf0'); bar_(s, 170, 85, 174, 95, '5a9a6c'); s.lamps += [(136, 60, 60, hexc('ffd8a0'), .6), (200, 80, 80, hexc('dfe4ff'), .7)]; fig(s, 190, 99, 3.2, **BAEK); s.fill(s.rect(178, 94, 202, 100), hexc('2c3450')); [s.fill(s.poly([(x, y), (x + 7, y - 2), (x + 8, y + 2), (x + 1, y + 4)]), hexc('f4f0e4')) for x, y in ((250, 90), (276, 86), (296, 94))]; tae(s, 230, 98, 3.2); palm(s, 372, 82, 62, 9, -1); statue(s, 356, 80, .8, .2); return s
@scene
def la_motel_night():
    """모텔 끝방의 밤: 창턱에 선 유리 엽서, 그 속에서 치는 붉은 파도, 주먹이 수놓인 수건"""
    s = motel('lan', 3031); w_ = s.rect(130, 8, 290, 58); k = s.rgb.copy(), s.emis.copy(), s.lit.copy(); s.sky(horizon=42, cloud_y=(14, 24)); water(s, 42, 58, 3032); wheel(s, 250, 28, 15, .3, True); streak(s, 250, 44, 14, 6, 'ffb070', .6)
    for a, b in zip((s.rgb, s.emis, s.lit), k): a[~w_] = b[~w_]
    [bar_(s, x, 6, x + 3, 60, 'c8a88c') for x in (128, 208, 288)]; bar_(s, 126, 5, 293, 8, 'c8a88c'); bar_(s, 122, 58, 297, 63, 'd8b898'); [s.fill(s.poly([(x, 4), (x + 22 * d, 4), (x + 14 * d, 40), (x + 18 * d, 70), (x, 70)]), hexc('c86a3c')) for x, d in ((100, 1), (320, -1))]
    p = s.rect(196, 40, 222, 58); s.fill(p, hexc('f4f4fa'), lit=False); q = s.rect(198, 42, 220, 56); s.fill(q, s.vgrad([(42, hexc('5a1c28')), (49, hexc('d8483c')), (50, hexc('8a2028')), (56, hexc('4a1018'))]), lit=False); [s.fill(q & (np.abs(s.Y - (51 + j * 2) - np.sin(s.X * .9 + j)) < .5), hexc('ffa070'), lit=False) for j in range(2)]; s.lamps.append((209, 50, 60, hexc('ff7a58'), .8)); s.emis = np.where(q[..., None], hexc('ff4a38') * .25, s.emis)
    bar_(s, 0, 70, W, H, '4e4048'); bar_(s, 0, 74, 92, 90, 'e8e0d4'); bar_(s, 0, 80, 92, 96, 'c86a3c'); s.fill(ell(s, 18, 74, 16, 5), hexc('ffffff')); bar_(s, 330, 30, 376, 32, 'c8a88c'); bar_(s, 338, 32, 366, 60, 'fff4e4'); s.fill(s.disc(352, 45, 5), hexc('f0a040')); s.fill(s.rect(345, 48, 359, 52), hexc('f0a040')); bar_(s, 384, 40, 386, 72, 'c89a48'); s.glowfill(s.poly([(376, 42), (380, 32), (390, 32), (394, 42)]), hexc('ffd890'), .7); s.lamps.append((385, 44, 90, hexc('ffd890'), .8)); han(s, 250, 99, 3.5); s.indoor = True; return s
@scene
def la_chairs_day():
    """아침의 이름 벽: 저마다 다른 접이의자, 벽 끝의 흰 자리 앞에 펼친 의자 하나"""
    s = Scene('lad', 3041); s.sky(horizon=30, cloud_y=(6, 16)); water(s, 30, 72, 3042); nwall(s, 20, 300, 16, 70, 3043); bar_(s, 0, 70, W, H, 'e4d0a8'); s.fill((s.Y > 70) & (s.noise(16, 2, 2, seed=3044) > .62), hexc('d8c094')); r = rnd(3045); cs = ['4a7ab0', 'c84a3c', '5a9a5c', 'e0a040', '8a5aa0', 'f4ecd8']; [fchair(s, x, 84 + j * 8, .72 + j * .1, cs[int(r.integers(6))], 1 if r.random() < .8 else -1) for j in range(2) for x in np.arange(30 + j * 9, 230, 23)]
    fchair(s, 288, 85, .9, 'fff4e0'); fchair(s, 316, 88, .95, '8a5aa0'); bar_(s, 311, 80, 321, 84, 'c89464'); s.fill(s.line([(312, 80), (308, 88), (314, 92)], 1), hexc('f0d040')); ros(s, 304, 98, 3.0); noa(s, 338, 98, 3.0); ver(s, 362, 98, 3.0); bk(s, 388, 98, 3.2); tae(s, 256, 99, 3.1); han(s, 232, 100, 3.15); [gull(s, x, 12, .6, True) for x in (326, 344, 366)]; return s
@scene
def la_redtide_day():
    """푸른 바다 앞에서 솟는 붉은 물: 모래를 뒤집어쓰고 일어선 것, 흩어지는 의자"""
    s = beach('lad', 3051, 44, 56); ohall(s, 300, W, 26, 60, 3052); statue(s, 288, 62, .9, .2); redwater(s, 70, H, 3053); n = s.noise(7, 7, 2, seed=3054); b = ((s.X - 150) / (34 + 12 * n)) ** 2 + ((s.Y - 74) / (62 + 10 * n)) ** 2 < 1; b &= s.Y < 86; s.fill(b, hexc('a02a26')); s.fill(b & (n > .55), hexc('d84a38')); s.fill(b & (n < .36), hexc('5a141c')); s.fill(b & (s.noise(5, 3, 2, seed=3055) > .7), hexc('e8c890')); s.fill(b & (s.X < 138) & (n > .5), hexc('ff7a58'), .7)
    [s.fill(s.poly([(150 + d * 26, 40), (150 + d * 58, 30 + j), (150 + d * 70, 52 + j), (150 + d * 60, 54 + j), (150 + d * 50, 42 + j), (150 + d * 28, 56)]), hexc('a02a26')) for d, j in ((-1, 0), (1, 8))]; [s.glowfill(ell(s, x, 34, 4, 2), hexc('fff0b0'), .8) for x in (138, 160)]; s.fill(ell(s, 149, 48, 14, 5), hexc('2a080e')); [s.fill(s.poly([(x, 44), (x + 4, 44), (x + 2, 48)]), hexc('ffe4c8')) for x in (138, 145, 152, 158)]
    r = rnd(3056); [fchair(s, x, y, .7, c, 1 if i % 2 else -1) for i, (x, y, c) in enumerate(((52, 74, '4a7ab0'), (76, 88, 'c84a3c'), (232, 78, 'e0a040'), (30, 92, '5a9a5c')))]; bk(s, 254, 96, 3.2, arm='out'); bra(s, 288, 96, 3.0, arm='out'); s.lamps += [(240, 78, 40, hexc('a8c8ff'), .5), (274, 78, 40, hexc('fff0b0'), .5)]; noa(s, 322, 97, 3.0, arm='up'); tae(s, 210, 99, 3.2, arm='out'); han(s, 356, 99, 3.2); return s
@scene
def la_redtide_after():
    """물이 빠진 모래밭: 등을 맞대고 선 두 사람, 귀퉁이가 깨진 벽, 넘어진 의자"""
    s = beach('lad', 3061); nwall(s, 246, 400, 26, 74, 3062, False); s.fill(s.poly([(400, 26), (376, 26), (384, 36), (392, 34), (400, 46)]), hexc('bce2f0'), lit=False); [s.fill(s.poly([(x, y), (x + 6, y - 4), (x + 10, y + 1)]), hexc('2c2f38')) for x, y in ((372, 84), (386, 90), (394, 80))]; m = (s.Y > 68) & (s.noise(26, 3, 2, seed=3063) > .6) & (s.Y < 92); s.fill(m, hexc('c0584a'), .45)
    bk(s, 186, 94, 3.3); bra(s, 203, 94, 3.1); [fchair(s, x, y, .8, c, -1) for x, y, c in ((120, 88, '4a7ab0'), (146, 80, 'c84a3c'), (236, 90, 'e0a040'))]; ros(s, 356, 97, 3.0, arm='out'); tae(s, 72, 98, 3.1); han(s, 46, 99, 3.15); [gull(s, x, y, .7, True, d) for x, y, d in ((60, 16, 1), (118, 26, -1), (168, 12, 1), (222, 22, -1))]; return s
@scene
def la_press_day():
    """기념관 로비의 회견장: 종이를 읽는 단상, 기자들의 뒷모습, 기둥 뒤의 두 사람"""
    s = Scene('lad', 3071); s.fill(np.ones((H, W), bool), hexc('f4ecdc')); bar_(s, 0, 0, W, 8, 'fffaf0'); [s.fill(s.rect(x, 10, x + 26, 56), s.vgrad([(10, hexc('78bce8')), (40, hexc('bce2f0')), (41, hexc('4aa8c4')), (56, hexc('ecd4a0'))]), lit=False) for x in (14, 44, 74, 266, 296)]; [bar_(s, x, 8, x + 2, 58, 'c8b898') for x in (12, 42, 72, 102, 264, 294, 324)]; bar_(s, 116, 12, 250, 60, 'f0802c'); bar_(s, 122, 18, 244, 24, 'fff4e0'); [bar_(s, 122 + i * 26, 30, 142 + i * 26, 36, 'ffb878') for i in range(5)]; statue(s, 226, 60, .55)
    bar_(s, 0, 70, W, H, 'c8b088'); s.fill((s.Y > 70) & (((s.X + (s.Y - 70) * 2).astype(int) // 26) % 2 == 0), hexc('d4be98')); bar_(s, 110, 66, 256, 72, 'e8dcc0'); fig(s, 180, 63, 2.9, hair='8a6a44', coat='4a5a78'); bar_(s, 170, 50, 192, 68, '8a5c3c'); bar_(s, 168, 48, 194, 51, 'b8844c'); bar_(s, 176, 44, 186, 48, 'fffdf6')
    r = rnd(3072); [fig(s, x, 96 + r.uniform(-2, 2), 2.7, hair=h, coat=c) for x, h, c in ((96, '1c1a20', '4a4a58'), (122, '8a6a44', '6a4a5a'), (148, '3a2a24', '3a5a6a'), (208, 'c8a868', '5a6a4a'), (236, '1c1a20', '7a5a4a'))]; [bar_(s, x, 72, x + 6, 76, '1c1c26') or s.glowfill(s.disc(x + 3, 71, 1.4), hexc('ffffff'), .9) for x in (134, 222)]
    bar_(s, 342, 8, 364, 80, 'e8dcc8'); s.fill(s.rect(356, 8, 364, 80), hexc('c8b8a0')); bar_(s, 339, 76, 367, 82, 'f8f0e0'); bra(s, 378, 97, 3.0); bk(s, 398, 98, 3.1); ver(s, 306, 98, 3.0); tae(s, 48, 98, 3.1); han(s, 22, 99, 3.15); s.indoor = True; return s
def pierside(seed):
    s = Scene('lan', seed); s.sky(horizon=54, cloud_y=(10, 24)); water(s, 52, 80, seed + 1); pierb(s, 200, W, 56, 20, '7a5c4a'); wheel(s, 330, 30, 26, .15, True); [streak(s, x, 60, 12, 8, c, .6) for x, c in ((316, 'ffa060'), (336, '70b8ff'), (352, 'ffe080'))]; [s.glowfill(s.disc(x, 53, 1.2), hexc('ffd890'), .9) for x in range(206, W, 14)]; bar_(s, 0, 80, W, H, '5a5058'); s.fill((s.Y > 80) & (((s.X * .6 + s.Y).astype(int) // 9) % 2 == 0), hexc('625860')); cart(s, 112, 94, 1.15)
    g = s.rect(166, 90, 194, 98); s.fill(g, hexc('14161c')); [bar_(s, x, 90, x + 1.2, 98, '8a94a0') for x in range(166, 194, 4)]; [wisp(s, x, 88, 14, .4) for x in (174, 184)]; return s
@scene
def la_cart_night():
    """부두 앞의 핫도그 수레: 거꾸로 도는 관람차 불빛, 비어 있는 접이의자, 찬바람이 올라오는 격자"""
    s = pierside(3081); [fchair(s, x, 97, .85, c) for x, c in ((222, 'c84a3c'), (244, '4a7ab0'), (268, '5a9a5c'), (294, 'e0a040'))]; noa(s, 146, 98, 3.1, arm='out'); fig(s, 222, 95, 2.9, **TAE); fig(s, 244, 95, 2.95, **HAN); return s
@scene
def la_cart_tape():
    """격자 위에서 도는 낡은 녹음기: 둘러앉은 사람들, 소리의 물결"""
    s = pierside(3091); bar_(s, 170, 80, 192, 91, '2a2c36'); bar_(s, 172, 82, 190, 88, '4a4e5c'); [s.fill(s.disc(x, 85, 2.4), hexc('d8d4c8')) or s.fill(s.disc(x, 85, .9), hexc('2a2c36')) for x in (176.5, 185.5)]; s.glowfill(s.disc(190, 82, .9), hexc('ff4a3c'), 1.0); s.lamps.append((181, 82, 60, hexc('ffb080'), .7)); [s.fill((np.abs(np.hypot((s.X - 181) / 1.6, s.Y - 84) - q) < .7) & (s.Y < 80), hexc('ffd0a0'), a, lit=False) for q, a in ((12, .7), (18, .5), (24, .32), (31, .2))]
    noa(s, 154, 99, 3.1); fchair(s, 262, 97, .85, 'e0a040'); tae(s, 212, 99, 3.2); han(s, 236, 100, 3.25); return s
@scene
def la_guard_night():
    """직원 출입구의 유리문: 책상 너머에서 웃는 경비반장, 서류 열세 장, 머그잔"""
    s = Scene('lan', 3101); s.t = dict(s.t, amb=.74); s.fill(np.ones((H, W), bool), hexc('6a7080')); bar_(s, 0, 0, W, 6, '3a4252'); w_ = s.rect(20, 12, 150, 82); s.fill(w_, s.vgrad([(12, hexc('14264a')), (56, hexc('2c4470')), (57, hexc('1a2a4c')), (82, hexc('4a4a58'))]), lit=False); r = rnd(3102); [s.fill(w_ & s.rect(x, y, x + 1, y + 1), hexc('ffffff'), .8, lit=False) for x, y in zip(r.uniform(22, 148, 22), r.uniform(14, 48, 22))]; [bar_(s, x, 10, x + 3, 84, 'b8c0c8') for x in (18, 84, 150)]; bar_(s, 18, 9, 153, 12, 'b8c0c8'); bar_(s, 78, 46, 81, 58, 'f0f0ec'); bar_(s, 90, 46, 93, 58, 'f0f0ec')
    bar_(s, 0, 82, W, H, '4c4a52'); s.fill((s.Y > 82) & (((s.X + s.Y).astype(int) // 18) % 2 == 0), hexc('545260')); bar_(s, 176, 20, 228, 52, '2a3040'); [s.fill(s.rect(178 + i * 17, 22 + j * 15, 193 + i * 17, 35 + j * 15), hexc('5a7a8a' if (i + j) % 2 else '4a6474'), lit=False) for i in range(3) for j in range(2)]; dew(s, 286, 83, 3.3); bar_(s, 236, 72, 350, 76, 'c8a070'); bar_(s, 240, 76, 346, 98, '8a6444'); [bar_(s, 250, 70.6 - i * 1.3, 268, 72 - i * 1.3, 'fffaf0' if i % 2 else 'e0d8c8') for i in range(13)]; bar_(s, 316, 63, 325, 72, 'f8f4ea'); bar_(s, 317, 65, 324, 68, 'e05a3c'); s.fill(np.abs(np.hypot(s.X - 326.5, s.Y - 67.5) - 2.4) < .8, hexc('f8f4ea')); bar_(s, 336, 52, 337.4, 72, 'c8a048'); s.glowfill(s.poly([(328, 54), (332, 46), (342, 46), (346, 54)]), hexc('ffe0a0'), .7); s.lamps.append((337, 58, 100, hexc('ffdca0'), .8)); [s.glowfill(s.rect(x, 5, x + 26, 7), hexc('eef4ff'), .8) for x in (60, 210, 320)]; s.lamps += [(220, 10, 120, hexc('dfe8ff'), .5)]
    ver(s, 214, 98, 3.0, arm='out'); noa(s, 180, 98, 3.0); bk(s, 368, 98, 3.1); tae(s, 136, 99, 3.1); han(s, 110, 100, 3.15); s.indoor = True; return s
@scene
def la_lift_night():
    """화물 승강기 안의 다섯 사람: 우기는 숫자판, 이름표가 없는 단추, 문틈의 불빛 한 줄"""
    s = Scene('lag', 3111); s.t = dict(s.t, amb=.66); s.fill(np.ones((H, W), bool), hexc('6a6e72')); bar_(s, 60, 0, 350, 100, '8a9094'); [bar_(s, x, 6, x + 1.4, 84, '767c80') for x in range(74, 350, 20)]; bar_(s, 60, 0, 350, 7, '4a4e54'); s.glowfill(s.rect(120, 5, 290, 7), hexc('fff4d8'), .8); s.lamps.append((205, 10, 150, hexc('fff0d0'), .8)); bar_(s, 176, 10, 236, 26, '14161c'); num(s, '1', 200, 13, 2, 'ffa040', 1.0); s.fill(s.poly([(214, 14), (222, 14), (218, 22)]), hexc('ffa040'), lit=False)
    bar_(s, 204, 28, 206, 84, '34383e'); s.glowfill(s.rect(204, 54, 206, 57), hexc('ffe08a'), 1.3); s.rgb += (np.clip(1 - np.abs(s.Y - 55.5) / 5, 0, 1) * np.clip(1 - np.abs(s.X - 205) / 80, 0, 1))[..., None] * hexc('ffd890') * .35; bar_(s, 324, 34, 342, 66, 'c4c8cc'); [s.fill(s.disc(333, y, 3), hexc(c)) for y, c in ((41, 'f8f4e8'), (50, 'f8f4e8'))]; s.glowfill(s.disc(333, 59, 3), hexc('ff9a5a'), .5); bar_(s, 60, 84, 350, H, '5a5e62'); [bar_(s, x, 84, x + 8, 85.4, 'e0b030') for x in range(64, 350, 16)]; bar_(s, 0, 0, 60, H, '2a2c30'); bar_(s, 350, 0, W, H, '2a2c30'); [bar_(s, x, 0, x + 3, H, '4a4c52') for x in (20, 40, 366, 388)]
    ver(s, 108, 97, 3.1); noa(s, 142, 98, 3.1); bk(s, 250, 98, 3.3); tae(s, 284, 99, 3.2); han(s, 314, 98, 3.2, arm='out'); s.indoor = True; return s
@scene
def la_holden_door():
    """지하 복도 끝의 강철 문: 금색 명패와 점검표, 바닥에 깐 하얀 외투"""
    s = corr(3121); sdoor(s, 214); s.lamps.append((214, 32, 70, hexc('ffe0a0'), .8)); s.fill(s.poly([(158, 91), (186, 88), (196, 95), (166, 98)]), hexc('e8e8e4')); s.fill(s.line([(164, 94), (190, 91)], 1), hexc('4a6cc0')); bra(s, 176, 95, 2.9); bk(s, 146, 96, 3.0); noa(s, 266, 98, 3.0); ver(s, 292, 98, 3.0); tae(s, 326, 99, 3.2); han(s, 352, 100, 3.25); s.indoor = True; return s
@scene
def la_cart_ladder():
    """밀어낸 수레 밑의 구멍: 열린 격자와 사다리, 낚시 바지를 입은 감사관"""
    s = Scene('lan', 3131); s.sky(horizon=54, cloud_y=(10, 24)); water(s, 52, 78, 3132); pierb(s, 230, W, 56, 20, '7a5c4a'); wheel(s, 356, 28, 24, .3); bar_(s, 0, 78, W, H, '5a5058'); s.fill((s.Y > 78) & (((s.X * .6 + s.Y).astype(int) // 9) % 2 == 0), hexc('625860')); cart(s, 70, 92, 1.1); s.fill(ell(s, 190, 91, 24, 7), hexc('0a0c12'), lit=False); s.fill(np.abs(np.hypot((s.X - 190) / 24, (s.Y - 91) / 7) - 1.04) < .07, hexc('8a94a0')); [s.fill(s.line([(x, 80), (x, 97)], 1), hexc('b0b8c0')) for x in (184, 196)]; [bar_(s, 184, y, 196, y + 1, 'b0b8c0') for y in (82, 86, 90, 94)]; bar_(s, 222, 93, 252, 97, '4a525c'); [bar_(s, x, 93, x + 1, 97, '8a94a0') for x in range(224, 252, 4)]; s.lamps.append((190, 86, 60, hexc('9ac8d8'), .5)); [wisp(s, x, 86, 14, .4) for x in (180, 200)]
    noa(s, 146, 97, 3.0); fig(s, 276, 98, 3.0, hair='2a2a34', coat='6a7078', legs='5a7a4a'); s.fill(s.rect(271.6, 79, 280, 90), hexc('5a7a4a')); bar_(s, 281, 82, 286, 86, 'fffaf0'); bar_(s, 272.6, 72.6, 279.6, 74, 'd8dce4', lit=False); bk(s, 312, 98, 3.2); tae(s, 344, 99, 3.2); han(s, 370, 100, 3.25); return s
@scene
def la_drain_stairs():
    """배수로 끝의 쇠 계단: 다섯 개씩 묶은 분필 금, 휘어 나온 손잡이, 아래의 붉은빛"""
    s = Scene('lag', 3141); s.t = dict(s.t, amb=.52); s.fill(np.ones((H, W), bool), hexc('6a6864')); [bar_(s, 0, y, W, y + .8, '5a5854') for y in range(8, H, 11)]; [bar_(s, (x + (j % 2) * 13) % W, y, (x + (j % 2) * 13) % W + .8, y + 11, '5a5854') for j, y in enumerate(range(8, H, 11)) for x in range(0, W, 26)]; s.fill(s.noise(14, 10, 2, seed=3142) > .68, hexc('4a5a50'), .5)
    for j in range(5):
        for i in range(12 - j): x = 14 + i * 15; y = 14 + j * 11; [bar_(s, x + a * 2.2, y, x + a * 2.2 + 1, y + 7, 'e8e4d8') for a in range(4)]; s.fill(s.line([(x - 1.4, y + 6), (x + 9, y + 1)], 1), hexc('e8e4d8'))
    s.fill(s.poly([(196, 100), (196, 52), (W, 100)]) | s.poly([(196, 40), (W, 100), (W, H), (196, H)]), hexc('1a1416')); s.rgb += (np.clip(1 - np.hypot(s.X - 392, s.Y - 106) / 120, 0, 1) ** 2)[..., None] * hexc('ff5038') * .6; [bar_(s, 196 + i * 17, 46 + i * 5.2, 216 + i * 17, 49 + i * 5.2, 'a0a8b0') for i in range(12)]; s.fill(s.line([(196, 26), (W, 88)], 2), hexc('b0623c')); [s.fill(s.line([(200 + i * 26, 28 + i * 7.6), (196 + i * 26, 48 + i * 8)], 1), hexc('8a5238')) for i in range(8)]
    noa(s, 262, 65, 2.7, arm='up'); ver(s, 232, 56, 2.5); s.lamps += [(262, 44, 70, hexc('ffd898'), .9), (110, 40, 110, hexc('ffd898'), .5)]; tae(s, 294, 75, 2.8); han(s, 322, 84, 2.9); bk(s, 352, 93, 3.0); s.indoor = True; return s
@scene
def la_echo_battle():
    """지붕 밑의 붉은 하늘: 다시 벌어지는 오 년 전의 새벽, 얼음 다리와 벼락, 발자국 없는 재"""
    s = ashroom(3151); wclock(s, 205, 17, '04:00'); echo(s, lambda: (s.fill(s.poly([(20, 66), (60, 40), (120, 34), (170, 50), (180, 58), (120, 42), (64, 48), (34, 70)]), hexc('e0f0ff')), ste(s, 92, 38, 2.5, arm='out')), .55); s.fill(s.line([(286, 12), (278, 30), (292, 36), (280, 62)], 2), hexc('fff0d8'), lit=False); s.lamps.append((284, 40, 80, hexc('ffd8c0'), .8))
    echo(s, lambda: [fig(s, x, y, k, hair='3a2a24', coat='6a5a5a', arm=a) for x, y, k, a in ((30, 84, 2.6, None), (58, 80, 2.4, 'out'), (130, 76, 2.2, None), (150, 82, 2.5, 'up'), (240, 74, 2.2, None), (264, 80, 2.4, 'out'), (312, 76, 2.2, 'up'), (334, 84, 2.6, None), (386, 78, 2.4, 'out'))], .5); echo(s, lambda: bk(s, 290, 82, 2.6, arm='up'), .66)
    bra(s, 172, 97, 2.9); noa(s, 198, 98, 3.0); ver(s, 224, 98, 2.9); bk(s, 110, 98, 3.1); tae(s, 356, 99, 3.2); han(s, 382, 100, 3.25); return s
@scene
def la_booth_echo():
    """유리 부스 안의 반쯤 비치는 기록관: 시계 셋, 종이 묶음, 주머니의 하모니카"""
    s = ashroom(3161); s.rgb *= .72; echo(s, lambda: [fig(s, x, y, 2, hair='3a2a24', coat='6a5a5a', arm=a) for x, y, a in ((20, 78, 'up'), (46, 74, None), (66, 80, 'out'), (340, 76, None), (364, 80, 'up'), (390, 74, 'out'))], .5); bar_(s, 122, 8, 292, 14, '4a4e58'); bar_(s, 122, 88, 292, 96, '4a4e58'); g = s.rect(124, 14, 290, 88); s.fill(g, hexc('c8dce8'), .22); [bar_(s, x, 12, x + 3, 90, '7a848e') for x in (122, 289)]; [s.fill(s.line([(a, 88), (a + 30, 14)], 2) & g, hexc('ffffff'), .22) for a in (136, 150, 246)]
    [s.fill(s.disc(x, 26, 6), hexc('3a3c44')) or s.fill(s.disc(x, 26, 4.8), hexc('fff4dc'), lit=False) or s.fill(s.line([(x, 26), (x, 22.6)], 1) | s.line([(x, 26), (x + d, 27.6)], 1), hexc('2a2024'), lit=False) for x, d in ((180, 3), (200, 3), (220, 3))]; bar_(s, 176, 66, 256, 70, 'a87c54'); bar_(s, 180, 70, 183, 88, '7a5a3c'); bar_(s, 249, 70, 252, 88, '7a5a3c'); echo(s, lambda: (fig(s, 206, 86, 4.0, hair='4a3228', coat='f4f0e4', legs='4a5468', skin='d8a078', arm='out'), bar_(s, 208, 60, 213, 62.4, 'e0e8f0')), .42, 'ffb890', .12); bar_(s, 176, 66, 256, 70, 'a87c54'); [bar_(s, 220 + i, 64.6 - i * 1.3, 242 + i, 66 - i * 1.3, 'fffaf0' if i % 2 else 'e8dcc8') for i in range(5)]; s.fill(s.line([(218, 62), (223, 56)], 1), hexc('e0b030')); s.lamps.append((210, 40, 110, hexc('ffe4c0'), .8)); tae(s, 106, 99, 3.4); return s
@scene
def la_core_echo():
    """떠 있는 붉은 코어: 밑면의 하얀 네모, 둘러싼 잔향과 주인 없는 그림자 하나"""
    s = ashroom(3171); rcore(s, 205, 38, 24); [s.fill(ell(s, x, y, 16, 3), hexc('5a1014'), .6) for x, y in ((120, 84), (166, 90), (290, 84), (250, 90))]; s.fill(ell(s, 205, 93, 6, 3) | s.poly([(194, 90.5), (216, 90.5), (213, 82), (197, 82)]) | s.poly([(198, 82), (203.4, 82), (202, 72), (199, 72)]) | s.poly([(206.6, 82), (212, 82), (211, 72), (208, 72)]), hexc('2a060a'), .85)
    echo(s, lambda: (bra(s, 120, 84, 2.7, arm='out'), bk(s, 290, 84, 2.8, arm='up'), noa(s, 252, 90, 2.7, arm='out')), .6); han(s, 160, 99, 3.5); return s
@scene
def la_ash_table():
    """재 위에 마주 앉은 두 사람: 사이에 놓인 회중시계와 종이, 둘레를 달리는 잔향"""
    s = ashroom(3181); wclock(s, 205, 17, '04:09'); echo(s, lambda: [fig(s, x, y, 2.2, hair='3a2a24', coat='6a5a5a', arm=a) for x, y, a in ((24, 76, 'out'), (56, 72, None), (92, 76, 'up'), (300, 74, 'out'), (330, 72, None), (362, 76, 'out'), (394, 72, 'up'))], .46); s.fill(ell(s, 205, 90, 46, 9), hexc('584e4e')); s.fill(ell(s, 205, 90, 42, 7.6), hexc('6a605e')); [s.fill(s.poly([(x, y), (x + 10, y - 1), (x + 11, y + 3), (x + 1, y + 4)]), hexc('fff6e4')) for x, y in ((174, 88), (188, 92), (214, 92), (226, 87))]; s.fill(s.disc(205, 87, 4.4), hexc('d8a848')); s.fill(s.disc(205, 87, 3.3), hexc('fffaf0'), lit=False); s.fill(s.line([(205, 87), (205, 85)], 1) | s.line([(205, 87), (207, 87.6)], 1), hexc('2a2024'), lit=False); s.lamps.append((205, 82, 70, hexc('ffe4b8'), .9))
    tae(s, 152, 98, 3.3, arm='out'); s.fill(s.rect(140, 95, 164, 100), hexc('4a4a58')); fig(s, 258, 98, 3.35, **HAN); s.fill(s.rect(246, 95, 270, 100), hexc('d8d4e0')); noa(s, 118, 86, 2.7); ver(s, 290, 86, 2.7); bra(s, 344, 90, 2.7); bk(s, 68, 90, 2.8); return s
@scene
def la_core_last():
    """마지막 자리: 우는 코어 앞에 겹쳐 선 그날의 셋과 지금의 셋"""
    s = ashroom(3191); wclock(s, 52, 17, '04:16'); rcore(s, 205, 34, 21); [s.fill(s.line([(x, y), (205 + (x - 205) * .16, 38)], 2), hexc(c), .85, lit=False) for x, y, c in ((128, 72, 'fff0b0'), (282, 72, 'b8d0ff'), (244, 78, 'c8d0d8'))]
    for x, y, f, a in ((118, 90, bra, 'out'), (292, 90, bk, 'up'), (252, 94, noa, 'out')): echo(s, lambda: f(s, x - 9, y - 3, 2.9, arm=a), .55); f(s, x, y, 2.95, arm=a)
    ver(s, 336, 97, 2.9); tae(s, 168, 99, 3.2, arm='out'); han(s, 200, 100, 3.25); return s
@scene
def la_ten_seconds():
    """덮여 있던 십 초: 멎은 재, 코어를 짚은 맨손, 말끔한 정장과 벽지처럼 하얀 얼굴"""
    s = ashroom(3201); s.rgb = s.rgb * .7 + s.rgb.mean(-1)[..., None] * .3; rcore(s, 230, 36, 22, False); wclock(s, 60, 17, '16:50', 'ffe0c0'); s.fill(s.rect(222, 56, 233, 66), hexc('fffaf0'), lit=False); s.lamps.append((228, 60, 50, hexc('fff4e0'), .9)); k = 4.6; fig(s, 196, 96, k, hair='2c2a32', coat='2c303c', legs='22242e', skin='f8f4ec', arm='out'); s.fill(s.disc(196, 96 - 8.0 * k, 1.35 * k), hexc('faf6ee'), lit=False); [s.fill(s.poly([(190 + i * 3.4, 54), (192 + i * 3.4, 54), (191 + i * 3.4 + d, 66)]), hexc('ece4d4')) for i, d in ((0, -1), (3, 2))]; bar_(s, 195, 66, 197, 78, 'f4f0e8'); s.fill(s.line([(207, 68), (222, 61)], 3), hexc('e8c0a0')); bar_(s, 208, 65, 212, 70, 'fbf8f0'); s.glowfill(s.disc(211, 71, 1.1), hexc('a8e8ff'), 1.0)
    r = rnd(3202); [s.fill(s.poly([(x, y), (x + w, y - 2), (x + w * 1.2, y + 5), (x + 2, y + 7)]), hexc('f4ecdc'), .9) for x, y, w in zip(r.uniform(6, 400, 13), r.uniform(20, 92, 13), r.uniform(4, 10, 13)) if not 170 < x < 260]; echo(s, lambda: (bra(s, 110, 86, 2.6, arm='out'), bk(s, 314, 86, 2.7, arm='up'), noa(s, 286, 90, 2.6)), .4, 'e88a70', .1); return s
@scene
def la_ten_night():
    """열 겹으로 번진 늙은 개: 가슴의 시계는 오십 초, 바닥의 검은 점 셋"""
    s = ashroom(3211); wclock(s, 205, 17, '16:50'); dots3(s, 90, 1.2, (150, 206, 262)); dog(s, 170, 84, 1.9, 10); r = rnd(3212); [s.fill(s.poly([(x, y), (x + w, y - 2), (x + w + 2, y + 3), (x + 1, y + 5)]), hexc('f4ecdc')) for x, y, w in zip(r.uniform(10, 390, 16), r.uniform(74, 98, 16), r.uniform(4, 9, 16))]; noa(s, 46, 95, 2.9, arm='out'); bra(s, 74, 97, 2.9, arm='out'); bk(s, 20, 97, 3.0); ver(s, 392, 96, 2.8); tae(s, 104, 100, 3.2, arm='out'); han(s, 358, 100, 3.25); return s
@scene
def la_dog_sit():
    """앞에 앉은 개와 감사관: 가슴의 시계에 갖다 댄 회중시계"""
    s = ashroom(3221); wclock(s, 330, 17, '16:51'); dog(s, 226, 92, 2.3, 7, True, d=-1); ver(s, 188, 96, 3.4, arm='out'); s.fill(s.disc(207, 70, 3.2), hexc('e0b04c')); s.fill(s.disc(207, 70, 2.2), hexc('fffaf0'), lit=False); s.lamps.append((210, 70, 60, hexc('ffe8c0'), .8)); noa(s, 146, 96, 3.0); tae(s, 72, 99, 3.2); han(s, 44, 100, 3.25); return s
@scene
def la_void_floor():
    """걷힌 붉은 하늘, 그냥 천장: 재 위에 남은 접시만 한 검은 점 셋"""
    s = ashroom(3231, False, 'lag'); s.t = dict(s.t, amb=.72); wclock(s, 205, 20, '04:36', 'ffd0a0'); dots3(s, 88, 1.5, (170, 208, 246)); [s.glowfill(s.rect(x, 10, x + 24, 12), hexc('fff0d0'), .9) for x in (90, 300)]; s.lamps += [(102, 16, 110, hexc('ffe8c0'), .8), (312, 16, 110, hexc('ffe8c0'), .8)]; r = rnd(3232); [s.fill(s.line([(x, y), (x + 5, y + 1), (x + 8, y - 1)], 1), hexc('d8e0e8')) for x, y in ((180, 80), (222, 80), (204, 96))]; noa(s, 208, 80, 2.9); ver(s, 280, 94, 3.0); bra(s, 318, 95, 2.9); bk(s, 96, 95, 3.0); tae(s, 132, 99, 3.2); han(s, 354, 99, 3.25); s.indoor = True; return s
def dawnwall(seed, mic=True):
    s = Scene('law', seed); s.sky(horizon=48, cloud_y=(8, 26)); water(s, 46, 76, seed + 1); streak(s, 96, 48, 26, 9, 'ffe8b0', .8); nwall(s, 150, 404, 18, 74, seed + 2); s.fill(s.rect(150, 18, 404, 74) & (s.X < 156), hexc('ffc890'), .5); bar_(s, 0, 74, W, H, 'b89478'); s.fill((s.Y > 74) & (s.noise(16, 2, 2, seed=seed + 3) > .62), hexc('c8a488')); cs = ['4a7ab0', 'c84a3c', '5a9a5c', 'e0a040', '8a5aa0', 'f4ecd8']; r = rnd(seed + 4); [fchair(s, x, 86 + j * 7, .66 + j * .08, cs[int(r.integers(6))]) for j in range(2) for x in np.arange(20 + j * 9, 130, 20)]
    if mic: bar_(s, 215, 66, 216.4, 94, '2a2a34'); s.fill(s.disc(215.6, 65, 2.4), hexc('3a3a46')); bar_(s, 209, 93, 222, 95, '2a2a34')
    return s
@scene
def la_names_dawn():
    """귤색 새벽의 벽 앞: 줄을 서서 이름을 읽는 사람들, 재투성이로 올라온 여섯"""
    s = dawnwall(3241); [fig(s, x, 94, 2.7, hair=h, coat=c) for x, h, c in ((204, '8a8a90', '6a5a4a'), (184, '3a2a24', '4a5a78'), (166, 'c8a868', '7a5a6a'), (148, '1c1a20', '5a6a5a'))]; ros(s, 246, 96, 3.0); noa(s, 276, 97, 3.0); ver(s, 302, 97, 2.9); bra(s, 328, 97, 2.8); bk(s, 354, 97, 3.0); tae(s, 380, 99, 3.1); han(s, 400, 100, 3.15); return s
@scene
def la_mic_dawn():
    """마이크 앞의 재봉사: 흰 실로 새긴 이름, 일어선 사람들, 비어 있는 의자"""
    s = dawnwall(3251); ros(s, 226, 98, 3.4, arm='out'); s.fill(s.poly([(238, 72), (262, 70), (264, 88), (240, 90)]), hexc('22242c')); [bar_(s, 242, y, 260 - q, y + 1.4, 'ffffff', lit=False) for y, q in ((76, 0), (80, 4), (84, 9))]; s.glowfill(s.line([(251, 84), (256, 80)], 1), hexc('fff4d0'), .8); s.lamps.append((250, 78, 50, hexc('ffe8b8'), .7)); noa(s, 288, 98, 3.1); tae(s, 334, 99, 3.2); han(s, 360, 100, 3.25); return s
@scene
def la_chair_turned():
    """폭신한 의자 팔백 개 앞의 무대: 바다를 등지고 돌려 놓은 의자 하나, 현수막을 매단 헬기"""
    s = beach('lad', 3261, 46, 58); [flagp(s, x, 68, 34, OR, i) for i, x in enumerate((20, 60, 330, 372))]; bar_(s, 110, 58, 300, 74, 'c88a50'); bar_(s, 108, 55, 302, 59, 'f0a050'); [bar_(s, x, 60, x + 1, 74, 'a87040') for x in range(118, 300, 12)]; s.fill(ell(s, 250, 14, 13, 4.6), hexc('4a5a78')); s.fill(s.poly([(262, 13), (284, 10), (284, 13), (262, 16)]), hexc('4a5a78')); bar_(s, 230, 7, 272, 8, '3a4252'); s.fill(s.line([(250, 18), (190, 24)], 1), hexc('5a5a68')); bar_(s, 120, 20, 190, 31, 'fff4e0'); [bar_(s, 125 + i * 9, 23, 131 + i * 9, 28, OR) for i in range(7)]; [bar_(s, x, 34, x + 2, 56, '8a6a4c') for x in (112, 296)]
    bar_(s, 196, 38, 216, 56, 'c83c34'); bar_(s, 199, 41, 213, 52, 'e05a48'); bar_(s, 196, 52, 199, 58, '8a2c28'); bar_(s, 213, 52, 216, 58, '8a2c28'); bra(s, 236, 57, 2.6); bar_(s, 160, 44, 161.4, 56, '2a2a34'); s.fill(s.disc(160.7, 43, 1.8), hexc('2a2a34')); [bar_(s, x + (j % 2) * 5, 78 + j * 8, x + (j % 2) * 5 + 8, 84 + j * 8, 'd84a3c' if (x // 12 + j) % 5 else 'b83830') for j in range(3) for x in range(0, W, 12)]; bk(s, 156, 97, 3.0); minj(s, 180, 97, 2.7); tae(s, 206, 98, 3.0); han(s, 230, 99, 3.05); noa(s, 330, 92, 2.8); return s
@scene
def la_vending_day():
    """모텔의 자판기 앞: 플라스틱 의자, 무릎 위의 깨끗한 종이와 더러운 종이"""
    s = motel('lad', 3271); bar_(s, 0, 0, W, 9, 'f0802c'); bar_(s, 0, 9, W, 11, 'fff4e0'); [bar_(s, x, 11, x + 4, 78, 'f8f0e0') for x in (30, 366)]; bar_(s, 0, 74, W, H, 'c8b498'); s.fill((s.Y > 74) & (((s.X + s.Y * 1.5).astype(int) // 22) % 2 == 0), hexc('d0bea4')); [bar_(s, x, 24, x + 26, 74, '3a8aa0') or bar_(s, x + 3, 28, x + 23, 44, 'bce2f0') or s.fill(s.disc(x + 22, 52, 1.4), hexc('f0d060')) for x in (52, 318)]; bar_(s, 178, 16, 226, 80, 'd83c34'); bar_(s, 182, 20, 212, 66, 'fff0d8', lit=False); cs = ['3a8cc8', 'f0c040', '5aa85c', 'f0802c', 'e8e4d8']; [bar_(s, 185 + i * 6.4, y - 7, 189 + i * 6.4, y, cs[(i + j * 2) % 5]) for j, y in enumerate((30, 41, 52, 63)) for i in range(4)]; bar_(s, 215, 24, 223, 42, '2a2c36'); s.glowfill(s.rect(217, 26, 221, 29), hexc('a0ffb0'), .8); bar_(s, 184, 70, 210, 76, '2a1a1c'); s.lamps.append((198, 44, 60, hexc('fff0d0'), .4))
    s.fill(s.poly([(252, 72), (268, 72), (270, 90), (250, 90)]), hexc('f4f0e4')); ver(s, 260, 98, 3.4); s.fill(s.poly([(250, 82), (258, 81), (259, 89), (251, 90)]), hexc('ffffff')); s.fill(s.poly([(261, 81), (269, 82), (268, 90), (260, 89)]), hexc('e0c8a0')); s.fill(s.disc(265, 86, 1.8), hexc('a07848')); tae(s, 134, 99, 3.4); palm(s, 398, 80, 70, 4, -1); return s
@scene
def la_invite_day():
    """낮의 끝방: 바다가 사라진 하얀 유리 엽서, 유리 봉투에 든 검은 카드"""
    s = motel('lad', 3281); w_ = s.rect(130, 8, 290, 58); k = s.rgb.copy(), s.emis.copy(), s.lit.copy(); s.sky(horizon=42, cloud_y=(14, 24)); water(s, 42, 58, 3282); wheel(s, 250, 28, 15, .4)
    for a, b in zip((s.rgb, s.emis, s.lit), k): a[~w_] = b[~w_]
    [bar_(s, x, 6, x + 3, 60, 'fff4e4') for x in (128, 208, 288)]; bar_(s, 126, 5, 293, 8, 'fff4e4'); bar_(s, 122, 58, 297, 63, 'fff4e4'); [s.fill(s.poly([(x, 4), (x + 22 * d, 4), (x + 14 * d, 40), (x + 18 * d, 70), (x, 70)]), hexc('f0802c')) for x, d in ((100, 1), (320, -1))]; bar_(s, 194, 38, 222, 58, 'c8d8e0'); bar_(s, 196, 40, 220, 56, 'ffffff', lit=False); [bar_(s, 199, y, 199 + q, y + .9, 'd0d8e4', lit=False) for y, q in ((43, 17), (46, 14), (49, 18), (52, 8))]
    bar_(s, 0, 70, W, H, 'c8a888'); bar_(s, 96, 76, 190, 80, 'a87850'); [bar_(s, x, 80, x + 3, 100, '8a5c3c') for x in (100, 183)]; s.fill(s.poly([(128, 70), (156, 68), (158, 76), (130, 77)]), hexc('d8ecf4'), .9); s.fill(s.poly([(134, 70.6), (150, 69.6), (152, 75), (136, 76)]), hexc('16141c')); bar_(s, 141, 72, 145, 73, 'e0b04c', lit=False); bar_(s, 0, 74, 80, 90, 'ffffff'); bar_(s, 0, 80, 80, 97, 'f0802c'); bar_(s, 338, 30, 366, 60, 'fffaf0'); s.fill(s.disc(352, 45, 5), hexc('f0a040')); s.fill(s.rect(345, 48, 359, 52), hexc('f0a040')); han(s, 236, 99, 3.5); s.indoor = True; return s
@scene
def la_pier_dusk():
    """부두 끝의 저녁: 걸터앉은 큰 사람, 벗어 둔 하얀 외투, 핫도그 두 개, 바다에 닿는 해"""
    s = Scene('lae', 3291); s.sky(horizon=60, cloud_y=(12, 34)); s.fill(s.disc(205, 52, 10), hexc('fff4c0'), lit=False); s.lamps.append((205, 54, 150, hexc('ffb870'), .5)); water(s, 58, H, 3292); streak(s, 205, 61, 30, 16, 'ffe8a0', .9); pierb(s, 214, W, 74, 30, '8a5c44'); wheel(s, 372, 40, 28, .1); [bar_(s, x, 62, x + 1.6, 74, '6a4838') for x in range(300, W, 22)]; bar_(s, 296, 63, W, 64.4, '7a5444'); b2 = dict(hair='f0c050', coat='4a6cb0', legs='2c3c6c', skin='ecc8a0'); sit(s, 236, 74, 3.3, b2, -1); s.fill(s.poly([(286, 74), (290, 68), (306, 69), (312, 74)]), hexc('f4f0e8')); s.fill(s.poly([(294, 70), (302, 70), (304, 74), (293, 74)]), hexc('8a8a90')); [s.fill(ell(s, x, 72.4, 4, 1.5), hexc('d89050')) or bar_(s, x - 3, 71, x + 3, 72, 'f0c030') for x in (252, 262)]; sit(s, 274, 74, 3.0, HAN, -1); [gull(s, x, y, .7, True) for x, y in ((90, 26), (112, 20), (138, 30))]; return s
@scene
def la_plane_night():
    """불 꺼진 관용기: 까만 창과 날개 끝의 불, 통로를 사이에 둔 두 사람과 얇은 봉투"""
    s = Scene('lan', 3301); s.t = dict(s.t, amb=.5); s.fill(np.ones((H, W), bool), hexc('5a5a6c')); s.fill(s.Y < 20, hexc('6a6a7c')); bar_(s, 0, 18, W, 20, '4a4a5c'); bar_(s, 0, 66, W, 68, '4a4a5c'); bar_(s, 0, 88, W, H, '3a3444'); bar_(s, 150, 88, 262, H, '4a3c50')
    for x in range(24, W, 40): w_ = np.hypot((s.X - x) / 9, (s.Y - 38) / 12) ** 4 < 1; s.fill(np.hypot((s.X - x) / 11, (s.Y - 38) / 14) ** 4 < 1, hexc('8a8a9c')); s.fill(w_, hexc('080f28'), lit=False); r = rnd(x); [s.fill(w_ & s.rect(a, b, a + 1, b + 1), hexc('dfe8ff'), .9, lit=False) for a, b in zip(r.uniform(x - 8, x + 8, 3), r.uniform(28, 48, 3))]
    s.fill(s.poly([(292, 46), (316, 40), (316, 43), (292, 49)]) & (np.hypot((s.X - 304) / 9, (s.Y - 38) / 12) ** 4 < 1), hexc('6a7490'), lit=False); s.glowfill(s.disc(308, 41, 1.2), hexc('ff5a4a'), 1.4); s.lamps.append((308, 41, 26, hexc('ff7a60'), .7))
    def st(x, d, c='3a4a78'): bar_(s, x - 13, 54, x + 13, 92, c); bar_(s, x - 11, 50, x + 11, 62, 'e8e4d8'); s.fill(s.rect(x + (13 if d > 0 else -16), 72, x + (16 if d > 0 else -13), 90), hexc(c) * .8)
    st(40, 1); bk(s, 40, 97, 3.2); st(96, 1); minj(s, 96, 97, 2.9); bar_(s, 108, 78, 113, 84, '1c1c26'); s.glowfill(s.rect(109, 79, 112, 82), hexc('ff6a5a'), .8); st(160, 1); tae(s, 160, 98, 3.4); st(256, -1); han(s, 256, 98, 3.45); st(330, -1); st(386, -1); s.fill(s.poly([(150, 82), (172, 81), (173, 90), (151, 91)]), hexc('f4e8cc')); [bar_(s, 154, 79 - i, 170, 80 - i, 'fffaf0') for i in range(3)]; s.glowfill(s.rect(200, 18, 212, 20), hexc('ffe4b0'), .9); s.lamps += [(206, 24, 110, hexc('ffdca8'), .8)]; s.indoor = True; return s

# ================================================================ 서울, 유월
def leaves(s, x, y, a, b, seed=1, n=26, c=('2f7a44', '4aa058', '7cc468')):
    r = rnd(seed); night = s.t['amb'] < .7; [s.fill(ell(s, x + r.normal(0, a * .45), y + r.normal(0, b * .45), r.uniform(3, 6), r.uniform(2, 4)), hexc(c[min(2, i * 3 // n)]) * (.62 if night else 1)) for i in range(n)]
def tree(s, x, base, h, seed): bar_(s, x - 2, base - h * .5, x + 2, base, '6a4a38'); s.fill(s.line([(x, base - h * .4), (x + h * .2, base - h * .7)], 1), hexc('6a4a38')); leaves(s, x, base - h * .72, h * .5, h * .34, seed, 46)
def june(theme, seed, wins):
    """초여름의 골목 어귀: 짙어진 가로수, 평상, 수박 트럭, 처마의 화분"""
    s = Scene(theme, seed); s.sky(horizon=60, cloud_y=(10, 32)); s.skyline(66, 40, seed + 1, .55, 'b1', .05, wins=wins); tower(s, 300, 17, -4, 62); s.skyline(74, 54, seed + 2, .3, 'b2', .02, wins=wins); day = s.t['amb'] > .9; night = s.t['amb'] < .7; q = 1 if day else .82 if not night else .6
    s.fill(s.rect(0, 74, W, H), hexc('b4b4a0') * q); s.fill(s.rect(0, 74, W, H) & (s.noise(16, 2, 2, seed=seed + 3) > .6), hexc('c0c0ac') * q); s.fill(s.poly([(0, 24), (110, 34), (110, 80), (0, 86)]), hexc('e8dcc0') * q); [s.fill(s.line([(0, 34 + i * 8), (110, 41 + i * 6)], 1), hexc('d0c4a4') * q) for i in range(6)]; s.fill(s.poly([(0, 20), (118, 32), (118, 37), (0, 27)]), hexc('4a7a5c') * q); s.fill(s.poly([(22, 40), (60, 42), (60, 82), (22, 84)]), hexc('6a8a9c') * q); s.fill(s.poly([(25, 44), (57, 45.6), (57, 60), (25, 60)]), hexc('ffe0a0') if not day else hexc('c4e4ec'), lit=day); [bar_(s, x, 62, x + 9, 69, 'b8623c') or leaves(s, x + 4.5, 58, 7, 5, seed + x, 10) for x in (68, 84, 98)]
    tree(s, 146, 84, 60, seed + 5); tree(s, 392, 86, 70, seed + 6); tree(s, 236, 78, 40, seed + 7)
    bar_(s, 262, 70, 318, 84, '5a8ab8'); bar_(s, 316, 62, 340, 84, '4a78a8'); bar_(s, 321, 65, 336, 74, 'd0eaf4'); [s.fill(np.hypot(s.X - x, s.Y - 86) < 5, hexc('2a2c34')) or s.fill(np.hypot(s.X - x, s.Y - 86) < 2, hexc('a0a8b0')) for x in (276, 328)]; r = rnd(seed + 8)
    for i in range(8): x, y = 268 + i * 6.4, 68 - (i % 2) * 4; s.fill(ell(s, x, y, 4.6, 4), hexc('3c8a4c') * q); [s.fill(s.rect(x + a, y - 3, x + a + .9, y + 3), hexc('1c5230') * q) for a in (-2, 1)]
    bar_(s, 170, 85, 228, 88, 'c89a64'); [bar_(s, x, 88, x + 3, 96, '9a7044') for x in (173, 222)]; s.fill(s.poly([(192, 85), (204, 85), (198, 78)]), hexc('e8483c')); s.fill(s.poly([(190, 86), (206, 86), (204, 84), (192, 84)]), hexc('4a9a5c'))
    if not day: bar_(s, 126, 20, 128, 90, '4a5058'); s.glowfill(s.rect(120, 19, 130, 21), hexc('ffe4a8'), 1.0); s.lamps += [(125, 30, 90, hexc('ffdc98'), .9), (40, 54, 60, hexc('ffd890'), .6), (290, 60, 60, hexc('ffd090'), .4)]
    return s
@scene
def june_day():
    """유월의 낮: 그늘이 짙은 가로수, 평상 위의 수박 한 쪽, 수박 트럭"""
    s = june('jnd', 3401, 0); cat(s, 212, 99, .8); return s
@scene
def june_evening():
    """유월의 저녁"""
    s = june('jne', 3411, 60); cat(s, 212, 99, .8); return s
@scene
def june_night():
    """유월의 밤: 켜진 가로등, 모기향, 평상"""
    s = june('jnn', 3421, 150); s.glowfill(s.disc(182, 83, 1), hexc('ff7a4a'), 1.0); wisp(s, 182, 82, 16, .5); return s
@scene
def bureau_june_eve():
    """국장실의 저녁: 책상 위의 봉투 둘, 약봉지와 검은 넥타이, 창밖의 초여름"""
    s = Scene('jne', 3431); s.fill(np.ones((H, W), bool), hexc('a89a80')); w_ = s.rect(116, 8, 300, 60); k = s.rgb.copy(), s.emis.copy(), s.lit.copy(); s.sky(horizon=58, cloud_y=(12, 30)); s.skyline(60, 38, 3432, .5, 'b1', .05, wins=50); tower(s, 262, 15, -4, 60); s.skyline(62, 50, 3433, .3, 'b2', .02, wins=40)
    for a, b in zip((s.rgb, s.emis, s.lit), k): a[~w_] = b[~w_]
    [bar_(s, x, 6, x + 3, 62, '6a5a48') for x in (114, 176, 238, 299)]; bar_(s, 112, 5, 304, 8, '6a5a48'); bar_(s, 112, 60, 304, 64, '7a6852'); bar_(s, 8, 14, 100, 70, '6a5240'); r = rnd(3434); [bar_(s, 11 + i * 5.1, y - h, 15 + i * 5.1, y, c) for y in (31, 48, 66) for i, (h, c) in enumerate(zip(r.uniform(9, 14, 17), r.choice(['4a7a5c', 'c8b088', '8a5a44', '5a6a7a', 'd8d0b8'], 17)))]; bar_(s, 0, 70, W, H, '84705a'); bar_(s, 324, 22, 372, 52, 'd8ccb0'); [bar_(s, 328, 26 + i * 6, 366 - (i % 3) * 7, 27.4 + i * 6, '7a7468') for i in range(4)]
    fig(s, 206, 82, 3.4, **HANJ); bar_(s, 132, 74, 288, 79, 'b08058'); bar_(s, 136, 79, 284, 98, '84583c'); [s.fill(s.poly([(x, 72), (x + 18, 71), (x + 20, 75), (x + 1, 76)]), hexc('fffaf0')) or bar_(s, x + 14, 72, x + 17, 74, '4a7ab0') for x in (152, 176)]; s.fill(s.poly([(224, 70), (238, 69), (239, 75), (225, 76)]), hexc('f8f8f4')); bar_(s, 229, 71, 233, 74, 'd84a3c'); s.fill(s.poly([(251, 73), (257, 73), (256, 77), (252, 77)]) | s.poly([(252, 77), (256, 77), (259, 90), (254, 95), (249, 90)]), hexc('16161c')); s.fill(s.rect(251, 77, 257, 77.8), hexc('3a3a46')); bar_(s, 276, 62, 277.4, 74, 'c8a048'); s.glowfill(s.poly([(268, 63), (272, 55), (282, 55), (286, 63)]), hexc('ffe0a0'), .6); s.lamps.append((277, 66, 90, hexc('ffdca0'), .6)); fig(s, 320, 97, 3.0, **SOM); tae(s, 96, 99, 3.2); han(s, 64, 100, 3.25); s.indoor = True; return s
@scene
def june_roof_night():
    """밤의 옥상: 장미 대신 심은 고추 모종, 전화를 든 사람, 멀리 켜진 탑"""
    s = Scene('jnn', 3441); s.sky(horizon=60, cloud_y=(12, 34)); s.skyline(66, 40, 3442, .5, 'b1', .06, wins=120); tower(s, 296, 20, -4, 64); s.skyline(76, 54, 3443, .28, 'b2', .03, wins=160); bar_(s, 0, 74, W, H, '4e5a5c'); s.fill((s.Y > 74) & (s.noise(16, 2, 2, seed=3444) > .6), hexc('586466')); bar_(s, 0, 66, W, 75, '6a7878'); bar_(s, 0, 65, W, 67.4, '8a9896')
    for i, x in enumerate((18, 46, 74, 344, 372, 398)): bar_(s, x - 9, 68, x + 9, 80, 'a8584a'); bar_(s, x - 10, 67, x + 10, 70, 'c87060'); [bar_(s, x + a, 44, x + a + 1, 68, 'c8b080') for a in (-4, 4)]; leaves(s, x, 56, 8, 8, 3445 + i, 18, ('2f7a44', '4aa058', '6cb45c')); r = rnd(3450 + i); [s.fill(s.poly([(a, b), (a + 1.6, b), (a + .6, b + 6)]), hexc(c)) for a, b, c in zip(r.uniform(x - 8, x + 7, 4), r.uniform(50, 62, 4), ('5ab04c', 'd83c30', '5ab04c', '6ac05c'))]
    bar_(s, 110, 20, 112, 76, '5a6468'); s.glowfill(s.rect(104, 19, 118, 21.4), hexc('ffe4a8'), 1.0); s.lamps += [(111, 30, 120, hexc('ffdc98'), 1.0)]; hs(s, 148, 98, 3.3); bar_(s, 160, 90, 170, 97, '8ab8c8'); s.fill(s.line([(168, 91), (175, 87)], 1), hexc('8ab8c8')); tae(s, 206, 99, 3.4, arm='up'); s.glowfill(s.rect(213, 66, 215.4, 70), hexc('a8e0ff'), 1.0); s.lamps.append((214, 68, 40, hexc('b8e4ff'), .6)); han(s, 238, 100, 3.45); return s

def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(S10); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S10[n]().finish(os.path.join(out, n + '.png'), ncolors=128); print('ok', n)
if __name__ == '__main__': main()
