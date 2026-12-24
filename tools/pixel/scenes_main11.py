# 본 게임 11챕터 장소 그림. 사용: python3 tools/pixel/scenes_main11.py <폴더> [이름 …]
# 한 가지 색으로 묶는다: 비 청회색 + 홍차 호박색 + 하얀 방. 마지막 한 장만 붉은 하늘
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main4 import ver
from scenes_main6 import streak, steam_, mixc
from scenes_main7 import num
from scenes_main9 import bar_, ell, sky_ny, nytower, pillars, floor_, stars_, nrm, boxm
from scenes_main10 import tae
import kit
S11 = {}
def scene(f): S11[f.__name__] = f; return f

kit.TH.update({
 # 비 오는 뉴욕: 오후 / 밤 / 실내의 밤
 'ted': dict(sky=[(0, '5a6878'), (40, '7c8a98'), (70, '9aa6ae'), (90, 'aab4b8')], glow=(205, 30, 'dce4e8', .1), moon=None, stars=0,
             cloud=('566272', '8c98a4'), haze='8a96a2', amb=.84, ambc=(.94, .98, 1.04), lamp='ffd890', win='ffe0a0', sea=('4a5a6a', '7a8a98', 'd8e4ec'),
             b1='8a8e94', b2='66727e', b3='48545f', ground='5e666e', wall='d8ccb8', wall2='b4a894', floor='8a7460', ceil='cfc8ba', trim='c89040', rain=1),
 'ten': dict(sky=[(0, '161c2c'), (36, '26304a'), (64, '3e4660'), (90, '5a5668')], glow=(205, 66, 'ffa050', .2), moon=None, stars=0,
             cloud=('1c2438', '4a4c62'), haze='343c56', amb=.62, ambc=(.94, .97, 1.06), lamp='ffcc78', win='ffd890', sea=('141c2c', '2a3850', 'ffcc80'),
             b1='3a4460', b2='28324a', b3='182033', ground='303a4c', wall='7a7068', wall2='585452', floor='4a4442', ceil='1c2232', trim='c89040', rain=1),
 'tei': dict(sky=[(0, '161c2c'), (90, '4a4a5c')], glow=(205, 40, 'ffc070', .1), moon=None, stars=0,
             cloud=('1c2438', '4a4c62'), haze='3a4054', amb=.72, ambc=(1.04, .98, .93), lamp='ffcc78', win='ffd890', sea=('141c2c', '2a3850', 'ffcc80'),
             b1='4a4a58', b2='30364a', b3='1c2234', ground='4e4a4a', wall='a89a86', wall2='84786a', floor='6a5646', ceil='464044', trim='c89040'),
 # 하얀 찻방
 'tew': dict(sky=[(0, 'e8e6e2'), (90, 'f8f6f0')], glow=(205, 20, 'ffe8b8', .2), moon=None, stars=0,
             cloud=('dcdcd8', 'ffffff'), haze='d8d8d8', amb=.9, ambc=(1.03, 1.0, .95), lamp='ffd890', win='fff0c8', sea=('8a98a8', 'c0c8d0', 'ffffff'),
             b1='c8c8c8', b2='a0a4ac', b3='70767f', ground='e4e0d8', wall='f4f2ec', wall2='d8d6d2', floor='dcd8ce', ceil='faf8f4', trim='c89040'),
 # 관과 천장 속: 석고와 어둠
 'teu': dict(sky=[(0, '10141c'), (90, '222834')], glow=(205, 60, 'ffd090', .06), moon=None, stars=0,
             cloud=('181c26', '2c323e'), haze='303642', amb=.58, ambc=(.96, .98, 1.04), lamp='ffd090', win='ffd890', sea=('10161e', '26303c', 'c8b890'),
             b1='4a505c', b2='323844', b3='1e232d', ground='545862', wall='7c828c', wall2='5c626c', floor='4e535d', ceil='282d38', trim='c89040'),
 # 자정 뒤: 붉게 물드는 구름
 'ter': dict(sky=[(0, '24182a'), (34, '4e2434'), (60, '8a3834'), (78, 'c0583c'), (90, 'e08850')], glow=(205, 72, 'ff7840', .34), moon=None, stars=0,
             cloud=('30202e', '8a3c38'), haze='6a3438', amb=.66, ambc=(1.08, .92, .9), lamp='ff9860', win='ffc080', sea=('2a1820', '6a2c2c', 'ffb070'),
             b1='503844', b2='38283a', b3='22182a', ground='4a4048', wall='6a585a', wall2='4a3e44', floor='4e4448', ceil='201826', trim='c8503c', rain=1),
})
AM, WT, INK, GD = 'd88a34', 'f6f4ee', '20232c', 'd8a848'
HANW = dict(hair='f8f8fc', coat='eef0f6', legs='d4d8e2', skin='f0dccb')      # 하얀 정장의 신한령
GLV = dict(hair='2c2e38', coat='3a3e4c', legs='22252f', skin='dcc0a8')       # 하얀 장갑의 직원
def hanw(s, x, y, k, **kw): fig(s, x, y, k, **HANW, **kw); s.fill(s.rect(x - .3 * k, y - 6.8 * k, x + .4 * k, y - 4.2 * k), hexc('a8b0c4'))
def glv(s, x, y, k, **kw): fig(s, x, y, k, **GLV, **kw); [s.fill(s.disc(x + a * k, y - 3.6 * k, .7 * k), hexc('ffffff')) for a in (-1.9, 1.9)]; s.fill(s.rect(x - .4 * k, y - 6.8 * k, x + .4 * k, y - 4.6 * k), hexc('ffffff'))
def nrm_(s, x, y, k, **kw): nrm(s, x, y, k, **kw)
def wet(s, y, seed=1, k=.6, cols=('ffc070', 'e86a5a', '6ab0c8', 'f0e0a0')):
    """젖은 길: 불빛이 세로로 번진다"""
    r = rnd(seed); m = s.Y > y
    for i in range(26):
        x = r.uniform(0, W); w = r.uniform(1.5, 5); c = hexc(cols[int(r.integers(len(cols)))]); a = np.exp(-((s.X - x) / w) ** 2) * np.clip((s.Y - y) / 6, 0, 1) * np.clip(1 - (s.Y - y) / (H - y + 6), 0, 1) * (.4 + .6 * (np.sin(s.Y * 1.7 + x) > -.2)); s.rgb = np.where(m[..., None], s.rgb + (a * k * r.uniform(.3, .8))[..., None] * c * .6, s.rgb)
    for x, yy in zip(r.uniform(0, W, 16), r.uniform(y + 4, H, 16)): s.fill(np.abs(np.hypot((s.X - x) / 5, (s.Y - yy) / 1.6) - 1) < .2, hexc('b8c4d0'), .5)
def lamp_(s, x, y, r=60, k=.8, c='ffd090', body=True): body and s.glowfill(s.disc(x, y, 2), hexc(c), 1.0); s.lamps.append((x, y, r, hexc(c), k))
def candle(s, x, y, h=6, lean=0, r=20, k=.3): bar_(s, x - 1, y - h, x + 1, y, 'f8f0dc'); s.glowfill(s.poly([(x - 1.2, y - h), (x + 1.2, y - h), (x + lean, y - h - 5)]), hexc('ffc860'), 1.0); s.lamps.append((x, y - h - 3, r, hexc('ffc878'), k))
def rainwin(s, x0, y0, x1, y1, seed=1, wins=30, city=True, fr='e8dcc4'):
    """빗물이 흐르는 창"""
    k = s.rgb.copy(), s.emis.copy(), s.lit.copy(); m = s.rect(x0, y0, x1, y1); t = s.t; s.t = dict(kit.TH['ten'], amb=t['amb'], ambc=t['ambc']); s.sky(horizon=y1, cloud_y=(y0, y1)); city and sky_ny(s, y1, seed, .35, .9, wins); s.t = t
    for a, b in zip((s.rgb, s.emis, s.lit), k): a[~m] = b[~m]
    r = rnd(seed + 9)
    for x, y, l in zip(r.uniform(x0, x1, 22), r.uniform(y0, y1, 22), r.uniform(3, 14, 22)): s.fill(m & s.rect(x, y, x + 1, y + l), hexc('b8c8d8'), .5, lit=False)
    bar_(s, x0 - 2, y0 - 2, x1 + 2, y0, fr); bar_(s, x0 - 2, y1, x1 + 3, y1 + 3, fr); bar_(s, x0 - 2, y0, x0, y1, fr); bar_(s, x1, y0, x1 + 2, y1, fr); bar_(s, (x0 + x1) / 2 - .6, y0, (x0 + x1) / 2 + .6, y1, fr); bar_(s, x0, (y0 + y1) / 2, x1, (y0 + y1) / 2 + 1, fr)
def books(s, x0, x1, y, h=9, cols=('3a4a6a', '7a3a3a', '4a5a4a', 'b89a5a', '2c2e3a'), seed=1):
    r = rnd(seed); x = x0
    while x < x1 - 2: w = r.uniform(2, 4.4); hh = h * r.uniform(.75, 1); bar_(s, x, y - hh, min(x + w - .5, x1), y, cols[int(r.integers(len(cols)))]); x += w
def tchair(s, x, y, k, kind, back=True):
    """의자 일곱: high 높은 등받이, sand 모래, rust 푸른 녹, gold 금칠, soft 푹신, veil 천, tilt 기울어진"""
    c = dict(high='4a4e5a', sand='b89868', rust='4a8a7a', gold='e8b840', soft='c87a7a', veil='f8f8f4', tilt='2a2c36')[kind]; h = dict(high=26, veil=22, gold=20).get(kind, 17) * k; dx = 3.4 * k if kind == 'tilt' else 0
    s.fill(s.poly([(x - 6 * k + dx, y - h), (x + 6 * k + dx, y - h), (x + 6 * k, y - 6 * k), (x - 6 * k, y - 6 * k)]), hexc(c)); s.fill(s.poly([(x - 4.4 * k + dx, y - h + 2 * k), (x + 4.4 * k + dx, y - h + 2 * k), (x + 4.4 * k, y - 8 * k), (x - 4.4 * k, y - 8 * k)]), hexc(c) * (.8 if kind != 'veil' else .93)); bar_(s, x - 7 * k, y - 7 * k, x + 7 * k, y - 4.4 * k, c)
    if kind == 'veil': s.fill(s.poly([(x - 7 * k, y - 7 * k), (x + 7 * k, y - 7 * k), (x + 8.4 * k, y), (x - 8.4 * k, y)]), hexc('eceae4')); [s.fill(s.line([(x + a * k, y - 14 * k), (x + a * 1.4 * k, y)], 1), hexc('d0d0cc')) for a in (-3, 1, 4)]; return
    [s.fill(s.rect(x + a * k - .6 * k, y - 4.6 * k, x + a * k + .7 * k, y - (1.6 * k if kind == 'tilt' and a > 0 else 0)), hexc(c) * .7) for a in (-5.6, 5.6)]
    if kind == 'soft': s.fill(ell(s, x, y - 7.4 * k, 6.4 * k, 2 * k), hexc('e8a0a0'))
    if kind == 'sand': [s.fill(s.rect(x + a * k, y - 8 * k, x + a * k + 1, y - 8 * k + 1), hexc('f0d8a0')) for a in (-4, -1, 2, 4)]
    if kind == 'rust': s.fill(s.poly([(x - 6 * k, y - h), (x + 6 * k, y - h), (x + 6 * k, y - 6 * k), (x - 6 * k, y - 6 * k)]) & (s.noise(4, 4, 2, seed=5) > .6), hexc('8ac8b0'))
KINDS = ('high', 'sand', 'rust', 'gold', 'soft', 'veil', 'tilt')
def rosette(s, x, y, r, lit=True, hole=False, flat=.32):
    """천장의 꽃 모양 유리"""
    for i in range(12): a = i * np.pi / 6; s.fill(ell(s, x + np.cos(a) * r * 1.1, y + np.sin(a) * r * 1.1 * flat, r * .5, r * .5 * flat + .6), hexc('ffffff' if i % 2 else 'e4e2dc'))
    m = ell(s, x, y, r * .8, r * .8 * flat); s.fill(m, hexc('14161e' if hole else 'c0ccd8'), lit=False); hole or [s.fill(m & (np.abs(np.sin(np.arctan2((s.Y - y) / flat, s.X - x) * 3)) < .22), hexc('8896a8'), lit=False)]
    if hole: s.fill(s.poly([(x - r * .8, y), (x + r * .4, y - 2), (x + r * 1.3, y + r * .5), (x + r * .3, y + 3)]), hexc('14161e'), lit=False); s.fill(s.line([(x - r * 1.6, y + r * .44), (x + r * 2.4, y - r * .6)], 1), hexc('ffffff'), lit=False)
def tearoom(seed, hole=False):
    """지하 4층의 둥근 하얀 방"""
    s = Scene('tew', seed); s.indoor = True; s.fill(np.ones((H, W), bool), hexc('ecebe6')); u = (s.X - 205) / 205; s.fill((s.Y < 14 - 10 * u ** 2 + 8), hexc('f8f7f4')); s.fill(np.abs(s.Y - (22 - 10 * u ** 2)) < 1, hexc('c8c4b8')); s.fill(np.abs(s.Y - (25 - 10 * u ** 2)) < .6, hexc(GD))
    for i in range(-7, 8): x = 205 + 205 * np.sin(i * .2 * 1.02); w = 5 * np.cos(i * .2) + 1; s.fill(s.rect(x - w / 2, 22 - 10 * ((x - 205) / 205) ** 2, x + w / 2, 66), hexc('ffffff')); s.fill(s.rect(x + w * .2, 22, x + w / 2, 66), hexc('d4d6da')); bar_(s, x - w * .7, 64, x + w * .7, 67, 'dcd8ce')
    s.fill(s.rect(0, 67, W, H), s.vgrad([(67, hexc('d4d0c6')), (H, hexc('e8e4da'))])); [s.fill(np.abs(np.hypot((s.X - 205) / 1.0, (s.Y - 84) * 4.4) - r_) < 1.6, hexc('c0bcb2'), .8) for r_ in (90, 130, 176)]
    rosette(s, 205, 9, 22, hole=hole); return s
def chandel(s, x, y, k=1.0, red=False):
    s.fill(s.rect(x - .5, 0, x + .5, y), hexc(GD)); s.fill(ell(s, x, y, 15 * k, 2 * k), hexc(GD)); [candle(s, x + a * k, y, 4 * k, 0, 34, .28) for a in (-13, -7, 0, 7, 13)]; [s.fill(s.poly([(x + a * k, y + 2), (x + (a + 1.6) * k, y + 5), (x + a * k, y + 8), (x + (a - 1.6) * k, y + 5)]), hexc('e8f0f8')) for a in (-10, -4, 4, 10)]
    red and (s.glowfill(s.disc(x, y - 9, 1.4), hexc('ff3a3a'), 1.3), s.lamps.append((x, y - 9, 22, hexc('ff4a4a'), .5)))
def rtable(s, x, y, w=62, h=13, cloth=True):
    s.fill(s.poly([(x - w, y), (x + w, y), (x + w * .9, y + h), (x - w * .9, y + h)]), hexc('e4e0d6')); [s.fill(s.line([(x + a * w, y + 2), (x + a * w * .92, y + h)], 1), hexc('ccc8be')) for a in np.linspace(-.9, .9, 9)]; s.fill(ell(s, x, y, w, 5.4), hexc('ffffff')); s.fill(ell(s, x, y, w, 5.4) & ~ell(s, x, y - .8, w - 1.4, 4.8), hexc('d8d4ca'))
def pot(s, x, y, k=1.0, c='c8ced8'): s.fill(ell(s, x, y - 4 * k, 5 * k, 4 * k), hexc(c)); s.fill(s.poly([(x + 4 * k, y - 4 * k), (x + 9 * k, y - 8 * k), (x + 9.4 * k, y - 6.6 * k), (x + 4.6 * k, y - 1.6 * k)]), hexc(c)); s.fill(np.abs(np.hypot(s.X - x + 6 * k, s.Y - y + 4.4 * k) - 2.4 * k) < .7, hexc(c) * .8); s.fill(s.disc(x, y - 8.6 * k, 1 * k), hexc(GD)); s.fill(s.rect(x - 3 * k, y - 6.6 * k, x - 1 * k, y - 5.6 * k), hexc('ffffff'))
def tcup(s, x, y, k=1.0, c='ffffff', tea=True, over=False):
    s.fill(ell(s, x, y, 4.4 * k, 1.3 * k), hexc('e8e4da'))
    if over: s.fill(s.poly([(x - 1.6 * k, y - 4 * k), (x + 1.6 * k, y - 4 * k), (x + 2.8 * k, y), (x - 2.8 * k, y)]), hexc(c)); return
    s.fill(s.poly([(x - 3 * k, y - 4.4 * k), (x + 3 * k, y - 4.4 * k), (x + 1.6 * k, y - .2), (x - 1.6 * k, y - .2)]), hexc(c)); s.fill(np.abs(np.hypot(s.X - x - 3.4 * k, s.Y - y + 2.6 * k) - 1.3 * k) < .6, hexc(c) * .86); tea and s.fill(ell(s, x, y - 4.2 * k, 2.4 * k, .8 * k), hexc(AM))
def card(s, x, y, k=1.0): s.fill(s.poly([(x - 4 * k, y), (x + 4 * k, y), (x + 3.4 * k, y - 6 * k), (x - 3.4 * k, y - 6 * k)]), hexc('ffffff'), lit=False); [s.fill(s.rect(x - 2.4 * k, y - (4.6 - i * 1.4) * k, x + (2.2 - i * .6) * k, y - (4.6 - i * 1.4) * k + .7), hexc('6a6e7c'), lit=False) for i in range(3)]
def seat(s, x, y, k, kind, who=None):
    tchair(s, x, y, k, kind)
    if who: who()
def holo(s, x, y, k, col='ffb860', hair='c8a880'):
    """빛으로 된 손님: 뒤가 비친다"""
    b, e, l = s.rgb.copy(), s.emis.copy(), s.lit.copy(); fig(s, x, y, k, hair=hair, coat='c89858', legs='a87840', skin='e0b080'); m = np.abs(s.rgb - b).sum(-1) > .004; lum = s.rgb.mean(-1)[..., None]; s.rgb = np.where(m[..., None], b * .4 + (hexc(col) * lum * 1.1 + hexc('6a3a14') * .3) * .6, b); s.fill(m & (s.Y.astype(int) % 3 == 0), hexc('fff0d0'), .3, lit=False); s.emis = np.where(m[..., None], hexc(col) * .12, e); s.lit = l
def shade_(s, x, y, k, arm=None, a=.92):
    """그림자 손님: 얼굴이 없다"""
    m = s.disc(x, y - 9 * k, 1.9 * k) | s.poly([(x - 2.2 * k, y - 7 * k), (x + 2.2 * k, y - 7 * k), (x + 2.8 * k, y), (x - 2.8 * k, y)]); s.fill(m, hexc('0c0d14'), a, lit=False); f = s.noise(3, 3, 2, seed=int(x)); s.fill(ell(s, x, y - 5 * k, 4.6 * k, 7 * k) & (f > .62), hexc('0c0d14'), .5, lit=False)
    if arm: s.fill(s.line([(x + 1.8 * k, y - 6.4 * k), arm], max(2, round(1.2 * k))), hexc('0c0d14'), a, lit=False)
def crack(s, pts, w=1): s.fill(s.line(pts, w + 2), hexc('ffffff'), .35, lit=False); s.glowfill(s.line(pts, w), hexc('ffffff'), 1.0)
def frame_(s, x, y, w, h, i=0, eyes=True, back=False, ear=False):
    """초상화: 금 액자, 사람, 뜬 눈"""
    bar_(s, x, y, x + w, y + h, 'b08838'); bar_(s, x + 1.4, y + 1.4, x + w - 1.4, y + h - 1.4, '8a6a4a' if back else ('3a3040', '2c3a3a', '40302c', '30344a')[i % 4])
    if back: s.fill(s.line([(x + 2, y + 2), (x + w - 2, y + h - 2)], 1) | s.line([(x + w - 2, y + 2), (x + 2, y + h - 2)], 1), hexc('6a4e34')); return
    cx, cy = x + w / 2, y + h * .42; col = ('c8a0a0', '8a9ac0', 'c8b070', '7ab08a', 'b08ac0')[i % 5]; k = (s.X > x + 1.4) & (s.X < x + w - 1.4) & (s.Y < y + h - 1.4); s.fill(k & ell(s, cx, y + h * 1.02, w * .4, h * .42), hexc(col)); s.fill(ell(s, cx, cy, w * .2, h * .19), hexc('e0c0a0')); s.fill(k & ell(s, cx, cy - h * .13, w * .24, h * .12), hexc(('f0ece4', '3a2a24', '8a5a34', 'c8c0b8')[i % 4]))
    eyes and [s.fill(ell(s, cx + a * w * .09, cy, max(1.0, w * .055), max(1.1, h * .05)), hexc('ffffff'), lit=False) or s.fill(s.rect(cx + a * w * .09 - .4, cy - .4, cx + a * w * .09 + .6, cy + .7), hexc('14141c'), lit=False) for a in (-1, 1)]
    ear and s.fill(ell(s, x + w + 1.4, cy, 1.8, 2.6), hexc('e0c0a0'))
def gallery(seed, lit=.5, n=12, back=()):
    """지하 3층 전시실: 어두운 청회색 벽, 액자 두 줄, 대리석 바닥"""
    s = Scene('teu', seed); s.indoor = True; s.t = dict(s.t, amb=lit); s.fill(np.ones((H, W), bool), hexc('4e5868')); [bar_(s, x, 6, x + 1, 68, '465060') for x in range(20, W, 40)]; bar_(s, 0, 0, W, 5, '2a303c'); bar_(s, 0, 5, W, 6.4, 'a88844'); bar_(s, 0, 66, W, 70, '363e4a')
    r = rnd(seed)
    for i in range(n): x = 8 + i * (W - 16) / n; w = (W - 16) / n - 7; h = r.uniform(24, 32); frame_(s, x, 12 + (32 - h) * .4, w, h, i + seed, back=i in back, ear=i % 3 == 1)
    s.fill(s.rect(0, 70, W, H), s.vgrad([(70, hexc('6a7280')), (H, hexc('8a92a0'))])); u = (s.X - 205) / np.maximum(s.Y - 60, 1) * 4; v = 80 / np.maximum(s.Y - 60, 1); s.fill((s.Y > 70) & ((np.floor(u) + np.floor(v * 2)) % 2 == 0), hexc('5a6270'), .8); return s
def knight(s, x, y, k=1.0, sword=True, d=-1):
    """대리석 기사: 어른 키의 두 배, 지워진 명패"""
    c, dk, l = hexc('dcdce0'), hexc('a4a8b4'), hexc('fbfbfc'); [s.fill(s.poly([(x + a * k, y), (x + (a + 4.6) * k, y), (x + (a * .7 + 4) * k, y - 16 * k), (x + a * .7 * k, y - 16 * k)]), q) for a, q in ((-6.4, c), (1.6, dk))]; s.fill(s.poly([(x - 8 * k, y - 15 * k), (x + 8 * k, y - 15 * k), (x + 9.4 * k, y - 32 * k), (x - 9.4 * k, y - 32 * k)]), c); s.fill(s.poly([(x + 2.6 * k, y - 15 * k), (x + 8 * k, y - 15 * k), (x + 9.4 * k, y - 32 * k), (x + 3 * k, y - 32 * k)]), dk)
    s.fill(s.disc(x - 9 * k, y - 30 * k, 4 * k) | s.disc(x + 9 * k, y - 30 * k, 4 * k), l); s.fill(ell(s, x, y - 37 * k, 5 * k, 6 * k), c); s.fill(s.rect(x - 4 * k, y - 38.4 * k, x + 4 * k, y - 36.6 * k), hexc('10121a'), lit=False); s.fill(s.poly([(x - 1 * k, y - 42 * k), (x + 1.4 * k, y - 42 * k), (x + 6 * k * -d, y - 49 * k), (x + 1 * k * -d, y - 48 * k)]), l); bar_(s, x - 4 * k, y - 27 * k, x + 4 * k, y - 22 * k, 'c89a48'); [s.fill(s.line([(x + a * k, y - 26.6 * k), (x + (a + 2) * k, y - 22.6 * k)], 1), hexc('7a5a24')) for a in (-3.4, -1, 1.2)]
    s.fill(s.line([(x + 9 * k * d, y - 29 * k), (x + 15 * k * d, y - 20 * k)], max(2, round(3.4 * k))), c)
    if sword: s.fill(s.poly([(x + 14 * k * d, y - 20 * k), (x + 16.4 * k * d, y - 21 * k), (x + 25 * k * d, y - 47 * k), (x + 22 * k * d, y - 47 * k)]), l); s.fill(s.line([(x + 11 * k * d, y - 23 * k), (x + 19.4 * k * d, y - 20 * k)], 2), hexc('8a8e9a'))
def brick(s, x0, y0, x1, y1, c='5a4a4c', seed=1): bar_(s, x0, y0, x1, y1, c); m = s.rect(x0, y0, x1, y1); s.fill(m & (s.Y.astype(int) % 4 == 0), hexc(c) * .78); s.fill(m & ((s.X + (s.Y // 4 % 2) * 5).astype(int) % 10 == 0), hexc(c) * .82); s.fill(m & (s.noise(8, 4, 2, seed=seed) > .66), hexc(c) * 1.14, .5)
def galfront(s, x0, x1, y0, y1, night=False):
    """갤러리 정면: 하얀 석회암, 놋쇠 현판, 커튼 친 창"""
    c = 'e8e4da' if not night else '9a9ca6'; bar_(s, x0, y0, x1, y1, c); [bar_(s, x0, y, x1, y + .8, 'd0ccc0' if not night else '868894') for y in np.arange(y0 + 6, y1, 6)]; bar_(s, x0 - 3, y0 - 2, x1 + 3, y0 + 2, 'f8f4ea' if not night else 'b4b6c0'); n = 5
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n
        for y in (y0 + 7, y0 + 27): (i == 2 and y > y0 + 20) or (bar_(s, x - 7, y, x + 7, y + 14, '6a5a5a' if not night else '4a4048'), [bar_(s, x + a, y, x + a + 1, y + 14, '84706c' if not night else '5a4c54') for a in (-5, -1, 3)], night and s.fill(s.rect(x - 7, y, x + 7, y + 14), hexc('ffb860'), .18, lit=False))
    cx = (x0 + x1) / 2; bar_(s, cx - 9, y1 - 26, cx + 9, y1, '3a2c28'); bar_(s, cx - .6, y1 - 26, cx + .6, y1, GD); bar_(s, cx - 13, y1 - 30, cx + 13, y1 - 26, 'c8c4b8'); bar_(s, cx + 13, y1 - 20, cx + 21, y1 - 13, GD); [bar_(s, x, y1 - 24, x + 2, y1 - 18, GD) for x in (cx - 13, cx + 11)]; [lamp_(s, x, y1 - 23, 40, .6 if night else .2) for x in (cx - 12, cx + 12)]
def umb(s, x, y, r, c): s.fill(ell(s, x, y, r, r * .62) & (s.Y < y), hexc(c)); [s.fill(ell(s, x, y, r * q, r * .62) & (s.Y < y) & ~ell(s, x, y, r * q - 1, r * .62), hexc(c) * .74) for q in (.4, .75)]; s.fill(s.rect(x - .4, y, x + .6, y + r * .9), hexc('3a3a44'))
def tank(s, x, y, k=1.0):
    """나무 물탱크"""
    [s.fill(s.line([(x + a * k, y), (x + a * .8 * k, y - 20 * k)], 2), hexc('2a2c36')) for a in (-15, -5, 5, 15)]; s.fill(s.line([(x - 15 * k, y - 2), (x + 5 * k, y - 18 * k)], 1) | s.line([(x + 15 * k, y - 2), (x - 5 * k, y - 18 * k)], 1), hexc('2a2c36')); bar_(s, x - 17 * k, y - 48 * k, x + 17 * k, y - 20 * k, '6a5040'); [bar_(s, a, y - 48 * k, a + 1, y - 20 * k, '54402f') for a in np.arange(x - 15 * k, x + 17 * k, 4.4)]; s.fill(s.rect(x + 7 * k, y - 48 * k, x + 17 * k, y - 20 * k), hexc('3a2c26'), .45); [bar_(s, x - 17.6 * k, y - q * k, x + 17.6 * k, y - q * k + 1.2, '8a8e98') for q in (45, 36, 26)]; s.fill(s.poly([(x - 19 * k, y - 48 * k), (x + 19 * k, y - 48 * k), (x, y - 60 * k)]), hexc('4a4650'))
def pdoor(s, x, y, w=20, h=36, open_=2, c='7a4a3c'): bar_(s, x - 3, y - h - 3, x + w + 3, y, '5a5660'); bar_(s, x, y - h, x + w, y, c); bar_(s, x + w * .16, y - h * .9, x + w * .84, y - h * .55, '5c382e'); s.fill(s.disc(x + 3, y - h * .42, 1.2), hexc(GD)); s.glowfill(s.rect(x - .2, y - h, x + open_, y), hexc('ffd890'), .9); s.lamps.append((x, y - h * .4, 46, hexc('ffcc78'), .7))

# ================================================================ 이야기
@scene
def tea_flat_night():
    """규정집이 꽂힌 아파트의 밤: 식탁 위의 도면과 탁상시계 둘, 빗물이 흐르는 창"""
    s = Scene('tei', 3301); s.indoor = True; s.fill(np.ones((H, W), bool), hexc('a89a86')); [bar_(s, x, 0, x + 1, 72, '9c8e7a') for x in range(8, W, 16)]; rainwin(s, 168, 10, 246, 52, 3302); [s.fill(s.poly([(x, 6), (x + 14 * d, 6), (x + 10 * d, 34), (x + 13 * d, 58), (x, 58)]), hexc('7a8a9a')) for x, d in ((150, 1), (264, -1))]
    bar_(s, 20, 6, 132, 70, '6a4a38'); [books(s, 23, 129, y, 9, ('2c3e66', '2c3e66', '34487a', '24345a') if y < 60 else ('b89a5a', '8a3a3a', 'b89a5a'), y) or bar_(s, 20, y, 132, y + 1.8, '4e3428') for y in (18, 31, 44, 57, 69)]; bar_(s, 0, 72, W, H, '6a5646'); [s.fill(s.line([(205 + i * 24, 72), (205 + i * 44, H)], 1), hexc('54443a')) for i in range(-9, 10)]
    [s.fill(s.line([(330 + a, 96), (336 + a, 52)], 2), hexc('5a3c2c')) for a in (0, 26)]; [bar_(s, 336, y, 362, y + 2, '6a4a38') for y in (54, 60, 66)]; bar_(s, 326, 76, 366, 79, '7a5a44'); s.fill((np.abs((s.Y - 99) + ((s.X - 347) / 26) ** 2 * 6) < 1.2) & (np.abs(s.X - 347) < 27), hexc('5a3c2c')); bar_(s, 296, 60, 322, 62, 'c8ccd4'); [s.fill(s.line([(300, 62), (318, 90)], 1) | s.line([(318, 62), (300, 90)], 1), hexc('8a8e98'))]
    tae(s, 156, 92, 3.2); ver(s, 208, 88, 3.1); fig(s, 262, 93, 3.25, **HAN); bar_(s, 120, 76, 300, 81, '9a7454'); bar_(s, 120, 81, 300, 84, '6e5038'); [bar_(s, x, 84, x + 4, H, '6e5038') for x in (128, 288)]; s.fill(s.poly([(168, 74), (252, 74), (262, 79), (158, 79)]), hexc('dce8f0'), lit=False); [s.fill(s.line(p, 1), hexc('4a78a8'), lit=False) for p in ([(176, 75.5), (246, 75.5)], [(170, 77.5), (252, 77.5)], [(200, 74), (196, 79)], [(224, 74), (228, 79)])]
    for x in (134, 146): bar_(s, x, 68, x + 9, 76, 'c8a050'); s.fill(s.disc(x + 4.5, 72, 3), hexc('fff8e0'), lit=False); s.fill(s.line([(x + 4.5, 72), (x + 4.5, 70)], 1), hexc('20232c'), lit=False)
    bar_(s, 204.4, 0, 205.6, 12, '3a3638'); s.glowfill(s.poly([(192, 20), (218, 20), (212, 12), (198, 12)]), hexc('ffdc98'), .7); s.lamps.append((205, 30, 150, hexc('ffd090'), .9)); return s
@scene
def tea_sofa():
    """비명을 지르는 소파 침대, 팔걸이의 쪽지와 네모난 수건, 전화기 불빛"""
    s = Scene('tei', 3311); s.indoor = True; s.t = dict(s.t, amb=.56, ambc=(.94, .98, 1.06)); s.fill(np.ones((H, W), bool), hexc('9a8e80')); [bar_(s, x, 0, x + 1, 72, '8e8274') for x in range(8, W, 16)]; rainwin(s, 40, 10, 136, 54, 3312, 46); bar_(s, 0, 72, W, H, '5e4e42'); s.fill(ell(s, 210, 92, 150, 9), hexc('6a5a6a')); bar_(s, 326, 12, 366, 72, '6a4a38'); bar_(s, 330, 16, 362, 70, '84604a'); s.glowfill(s.rect(330, 69.4, 362, 71.4), hexc('ffd890'), 1.0); s.lamps.append((346, 74, 60, hexc('ffcc80'), .7))
    bar_(s, 150, 50, 306, 74, '4a5a78'); [bar_(s, x, 50, x + 1, 72, '3e4c68') for x in (190, 230, 268)]; bar_(s, 142, 58, 156, 88, '56688a'); bar_(s, 300, 58, 314, 88, '56688a'); bar_(s, 152, 72, 304, 86, 'e8e4da'); bar_(s, 152, 80, 304, 88, 'b8c0cc'); s.fill(ell(s, 178, 71, 16, 5), hexc('ffffff')); [s.fill(np.abs(np.hypot(s.X - 170, (s.Y - y) * 2) - 3) < 1, hexc('c8ccd4')) for y in (66, 68.4)]; bar_(s, 301, 62, 311, 72, 'fff8d8'); [bar_(s, 303, y, 309, y + .8, '6a6a74') for y in (64, 66.4, 69)]; bar_(s, 280, 68, 296, 73, '7ab0b8'); bar_(s, 280, 70, 296, 70.8, '5a9098')
    tae(s, 226, 98, 3.5); s.glowfill(s.rect(233, 78, 237, 84), hexc('c8e4ff'), .9); s.lamps.append((234, 80, 50, hexc('c8e0ff'), .8)); s.fill(s.line([(254, 88), (250, 58)], 2), hexc('2a2c34')); bar_(s, 248.6, 54, 252, 60, '8a4a34'); return s
@scene
def tea_letter():
    """책 창고였던 손님방: 각이 진 홑이불, 베개 밑에서 나온 하얀 카드, 첫 빗방울"""
    s = Scene('tei', 3321); s.indoor = True; s.t = dict(s.t, amb=.62); s.fill(np.ones((H, W), bool), hexc('948a80')); bar_(s, 0, 72, W, H, '5e4e42'); rainwin(s, 176, 8, 258, 50, 3322, 34); [(bar_(s, x0, 4, x1, 72, '5c4234'), [books(s, x0 + 3, x1 - 3, y, 9, ('2c3e66', '34487a', '24345a', '6a3a3a'), y + x0) or bar_(s, x0, y, x1, y + 1.6, '46302a') for y in (16, 29, 42, 55, 68)]) for x0, x1 in ((14, 116), (320, 400))]
    bar_(s, 126, 78, 262, 88, 'f4f2ea'); s.fill(s.poly([(126, 88), (262, 88), (262, 94), (126, 94)]), hexc('ccd2dc')); [s.fill(s.line([(x, 94), (x + 12, H)], 1) | s.line([(x + 12, 94), (x, H)], 1), hexc('8a8e98')) for x in (136, 238)]; s.fill(ell(s, 152, 76, 18, 5), hexc('ffffff')); s.fill(s.poly([(168, 78), (182, 78), (184, 72), (171, 71)]), hexc('ffffff'), lit=False); [s.fill(s.rect(172, y, 181 - i, y + .7), hexc('6a6e7c'), lit=False) for i, y in enumerate((73, 74.8, 76.4))]; s.fill(s.disc(150, 71, 1.6), hexc('e8788a'))
    fig(s, 292, 98, 3.5, **HAN); bar_(s, 268, 62, 284, 64, '7a5a44'); bar_(s, 274, 64, 278, 96, '6a4a38'); s.glowfill(s.poly([(269, 58), (283, 58), (279, 49), (273, 49)]), hexc('ffd890'), .8); s.lamps.append((276, 56, 110, hexc('ffcc80'), .95)); return s
@scene
def tea_diner_rain():
    """비 오는 오후의 식당 창가: 길 건너 하얀 갤러리, 창틀의 찻잔과 각설탕"""
    s = Scene('ted', 3331); s.sky(horizon=50, cloud_y=(4, 20)); sky_ny(s, 52, 3332, .5, .9, 30); galfront(s, 128, 292, 10, 62); [bar_(s, x0, 14, x1, 62, c) for x0, x1, c in ((0, 60, '7a6a66'), (62, 124, '8a8078'), (296, 350, '6a7078'), (352, W, '84746c'))]; [bar_(s, x, y, x + 6, y + 8, 'e8d090' if (x * y) % 5 < 2 else '4a525e') for x in list(range(6, 120, 14)) + list(range(302, 404, 14)) for y in (20, 34, 48)]; fig(s, 236, 62, 1.7, hair='2a2c36', coat='4a3040'); bar_(s, 0, 62, W, 76, '5a646e'); wet(s, 62, 3333, .3); s.rain(.4); s.indoor = True
    bar_(s, 0, 0, W, 4, 'c8483c'); bar_(s, 0, 4, W, 6, 'd8dce0'); [bar_(s, x, 0, x + 4, 78, 'd8dce0') for x in (0, 132, 270, W - 4)]; r = rnd(3334); [s.fill(s.rect(x, y, x + 1, y + l), hexc('d8e4ec'), .5) for x, y, l in zip(r.uniform(4, 400, 30), r.uniform(6, 60, 30), r.uniform(3, 12, 30))]
    bar_(s, 0, 76, W, 80, 'e8e4da'); bar_(s, 0, 80, W, H, 'b8483c'); [bar_(s, x, 82, x + 2, H, 'a03c34') for x in range(10, W, 22)]; tae(s, 66, 100, 3.7); ver(s, 206, 100, 3.6); fig(s, 330, 100, 3.8, **HAN); bar_(s, 0, 88, W, 93, 'f0ece2'); bar_(s, 0, 93, W, H, 'c8c0b0'); tcup(s, 102, 90, 1.2, 'e8e4da'); pot(s, 372, 91, 1.2); tcup(s, 352, 91, 1.2); [bar_(s, 296 + i * 4.4, 86.4, 299.4 + i * 4.4, 89.4, 'ffffff') for i in range(4)]; bar_(s, 236, 84, 241, 91, 'dce8f0'); lamp_(s, 205, 8, 120, .3, body=False); return s
@scene
def tea_crosswalk():
    """비 오는 밤의 횡단보도: 바닥에 뒤집혀 켜진 네온, 갈라져 서는 세 사람"""
    s = Scene('ten', 3341); s.sky(horizon=56, cloud_y=(6, 24)); sky_ny(s, 58, 3342, .4, .95, 90, gap=(170, 240)); r = rnd(3343)
    for x0, x1, c in ((0, 74, '3a3444'), (76, 140, '2c3448'), (272, 336, '342e40'), (338, W, '2a3246')): bar_(s, x0, 6, x1, 66, c); [s.glowfill(s.rect(x, y, x + 5, y + 6), hexc('ffd890'), .5) for x in range(x0 + 6, x1 - 6, 12) for y in (12, 24, 36) if r.random() < .5]; bar_(s, x0 + 3, 48, x1 - 3, 66, '1c2234'); s.glowfill(s.rect(x0 + 5, 51, x1 - 5, 64), hexc('ffc878'), .32)
    [neon(s, *b) for b in ((12, 40, 60, 46, 'ff6a5a'), (84, 40, 130, 45, '6ad0e0'), (282, 40, 328, 46, 'ffc060'), (350, 38, 396, 44, 'ff7ab0'))]; s.fill(s.rect(0, 66, W, H), s.vgrad([(66, hexc('2c3444')), (H, hexc('3c4456'))])); [s.fill(s.poly([(205 + i * 20, 70), (205 + i * 20 + 11, 70), (205 + i * 34 + 19, H), (205 + i * 34, H)]), hexc('a8b0bc'), .8) for i in range(-6, 6)]; wet(s, 66, 3344, 1.0, ('ff6a5a', '6ad0e0', 'ffc060', 'ff7ab0'))
    bar_(s, 246, 22, 248, 74, '4a5060'); bar_(s, 240, 20, 254, 38, '20242e'); s.glowfill(s.disc(247, 25, 3), hexc('ff4a3a'), 1.2); num(s, '22', 243, 31, 1, 'ff9a50', 1.0); s.lamps.append((247, 26, 60, hexc('ff5a4a'), .8))
    [(fig(s, x, 84, 2.2, hair='20222c', coat=c), umb(s, x, 64, 9, c)) for x, c in ((60, '3a4458'), (104, '5a3a44'), (330, '34485a'), (372, '4a4a3a'))]; ver(s, 146, 97, 3.1); tae(s, 176, 98, 3.2); umb(s, 162, 64, 20, '3a7a5a'); fig(s, 268, 98, 3.3, **HAN); return s
@scene
def tea_alley():
    """갤러리 뒷골목: 벽에서 나오는 더운 김, 무릎 높이의 점검구와 나사 넷"""
    s = Scene('ten', 3351); brick(s, 0, 0, 168, 78, '54484e', 3352); brick(s, 246, 0, W, 78, '6a6670', 3353); s.fill(s.rect(168, 0, 246, 78), s.vgrad([(0, hexc('26304a')), (50, hexc('4a4a60')), (78, hexc('7a6458'))])); [bar_(s, x, 30, x + 14, 70, c) for x, c in ((176, '20283c'), (196, '2a3248'), (218, '20283c'))]; s.fill(s.poly([(150, 78), (264, 78), (330, H), (90, H)]), hexc('3c4656')); bar_(s, 0, 78, 150, H, '343c4a'); bar_(s, 264, 78, W, H, '343c4a'); wet(s, 78, 3354, .8, ('ffc070', 'ffa060', '8ab0c8'))
    [s.fill(s.line([(40 + i * 14, 4 + i * 0), (40 + i * 14, 40)], 1), hexc('262a36')) for i in range(6)]; [bar_(s, 34, y, 118, y + 1.6, '262a36') for y in (6, 22, 40)]; bar_(s, 120, 48, 140, 58, '8a8e98'); [bar_(s, 122, y, 138, y + 1, '5a5e68') for y in (50, 53, 56)]; [s.fill(ell(s, 146 + i * 7, 52 - i * 2.6, 9 + i, 5 + i * .6), hexc('c8ccd4'), .3) for i in range(6)]
    bar_(s, 288, 44, 336, 78, '4a4e5a'); s.fill(s.rect(292, 48, 332, 76), hexc('0c0e14'), lit=False); q = np.hypot(s.X - 312, s.Y - 62); a = np.arctan2(s.Y - 62, s.X - 312); s.fill((q < 13) & (np.sin(a * 5 + q * .16) > .2), hexc('5a606c'), lit=False); s.fill(s.disc(312, 62, 2.4), hexc('8a909c')); s.fill(s.poly([(344, 80), (386, 80), (380, 52), (350, 50)]), hexc('7a7e8a')); [s.fill(s.disc(x, y, 1.6), hexc('d8dce4')) for x, y in ((352, 54), (377, 55), (349, 76), (381, 76))]
    lamp_(s, 256, 20, 110, .8); bar_(s, 246, 17, 256, 19, '4a4e5a'); ver(s, 236, 97, 3.2); tae(s, 272, 98, 3.3); return s
@scene
def tea_door():
    """촛불 서른 자루의 대리석 현관홀: 하얀 작약, 그림이 걸렸던 자리, 작은 카드"""
    s = Scene('tei', 3361); s.indoor = True; s.fill(np.ones((H, W), bool), hexc('d4ccc0')); [bar_(s, x, 0, x + 1, 70, 'c4bcb0') for x in range(10, W, 32)]; [bar_(s, x, 14, x + 26, 46, 'ece6dc') for x in (62, 104, 280, 322)]; [s.fill(np.abs(np.maximum(np.abs(s.X - x - 13) - 13, np.abs(s.Y - 30) - 16)) < .5, hexc('b0a89c')) for x in (62, 104, 280, 322)]; pillars(s, 40, 370, 2, 4, 70, 12, 'f4f0e8'); pillars(s, 150, 260, 2, 4, 70, 10, 'f4f0e8')
    bar_(s, 172, 12, 238, 70, '4a3830'); bar_(s, 176, 16, 204, 70, '2a3040'); bar_(s, 206, 16, 234, 70, '2a3040'); s.fill(s.rect(176, 16, 234, 70) & (s.noise(1.6, 9, 2, seed=3362) > .66), hexc('8a98b0'), .4); floor_(s, 70, 'b8b0a4'); r = rnd(3363)
    [candle(s, x, y, 6 + (i % 3) * 2, 3.4, 26, .13) for i, (x, y) in enumerate([(x, 74 + (j % 2) * 3) for j, x in enumerate(np.linspace(20, 146, 14))] + [(x, 74 + (j % 2) * 3) for j, x in enumerate(np.linspace(264, 392, 14))])]
    [(bar_(s, x - 6, 58, x + 6, 72, '8a9ab0'), [s.fill(s.disc(x + a, 52 + b, 4.4), hexc('ffffff' if (a + b) % 2 else 'f0e8ee')) for a, b in ((-7, 0), (0, -4), (7, 1), (-3, 3), (4, 4))]) for x in (132, 278)]; bar_(s, 296, 74, 324, 77, '6a4a38'); bar_(s, 308, 77, 312, 94, '6a4a38'); card(s, 310, 74, 1.5); bar_(s, 332, 72, 342, 94, 'a88844'); [s.fill(s.line([(337 + a, 92), (337 + a * 2.4, 62)], 1), hexc('2a2c36')) for a in (-2, 1, 3)]; glv(s, 252, 96, 3.1); hanw(s, 205, 99, 3.6); return s
@scene
def tea_duct():
    """환풍관 바닥의 철망: 아래 복도에서 하얀 장갑들이 의자를 나른다"""
    s = Scene('teu', 3371); s.indoor = True; s.fill(np.ones((H, W), bool), hexc('6a707c')); s.fill(s.poly([(0, 0), (W, 0), (300, 30), (110, 30)]), hexc('565c68')); s.fill(s.poly([(0, 0), (110, 30), (110, 40), (0, H)]), hexc('4c525e')); s.fill(s.poly([(W, 0), (300, 30), (300, 40), (W, H)]), hexc('484e5a')); [s.fill(s.line([(x, 0), (110 + (x) * 190 / W, 30)], 1), hexc('3c424c')) for x in range(20, W, 46)]; [s.fill(s.disc(x, 28, 1), hexc('9aa0ac')) for x in range(118, 300, 12)]
    g = s.poly([(96, 46), (314, 46), (358, 98), (52, 98)]); s.fill(g, hexc('b89868'), lit=False); s.fill(g & (s.Y > 78), hexc('a08458'), lit=False); [s.fill(g & s.rect(x, 46, x + 8, 60), hexc('d8b888'), lit=False) for x in range(96, 330, 26)]
    b = s.rgb.copy(); [(tchair(s, x, 92, .95, k), glv(s, x + 15, 94, 2.3)) for x, k in ((84, 'high'), (136, 'sand'), (188, 'gold'), (238, 'veil'), (292, 'tilt'))]; s.rgb[~g] = b[~g]; [lamp_(s, x, 56, 46, .5) for x in (120, 206, 296)]
    [s.fill(g & (np.abs(s.X - 205 - (x - 205) * (.72 + (s.Y - 46) / 52 * .28)) < .7), hexc('2a2e38'), lit=False) for x in np.linspace(60, 350, 24)]; [s.fill(g & (np.abs(s.Y - y) < .5), hexc('2a2e38'), .8, lit=False) for y in (52, 60, 70, 82, 95)]; s.fill(np.abs(s.Y - 46) + (~s.rect(96, 0, 314, H)) * 9 < 1.4, hexc('8a909c'))
    s.fill(ell(s, 34, 78, 26, 20), hexc('2c3f66')); s.fill(s.disc(62, 62, 10), hexc('4a9e68')); s.fill(ell(s, 70, 66, 6, 6), hexc('e6c6ac')); s.fill(ell(s, 380, 80, 26, 20), hexc('6a6e78')); s.fill(s.disc(352, 64, 9.4), hexc('4a3a30')); s.fill(ell(s, 344, 67, 6, 6), hexc('ead0b8')); s.fill(np.abs(np.hypot(s.X - 342, s.Y - 66) - 2.8) < .7, hexc('20232c')); return s
@scene
def tea_anteroom():
    """지하의 대기실: 소파 둘과 축음기, 따뜻한 물수건을 든 사람"""
    s = Scene('tei', 3381); s.indoor = True; s.fill(np.ones((H, W), bool), hexc('6a7a88')); s.fill((s.Y < 72) & ((s.X.astype(int) % 18 < 1) | (((s.X + s.Y * 1.0).astype(int) % 18) < 1)), hexc('5e6e7c'), .7); bar_(s, 0, 50, W, 72, '54433a'); [bar_(s, x, 53, x + 24, 69, '624f44') for x in range(6, W, 32)]; bar_(s, 0, 49, W, 51, GD); floor_(s, 72, '7a6454', 'wood'); s.fill(ell(s, 205, 88, 130, 11), hexc('8a4a44')); s.fill(ell(s, 205, 88, 120, 9.6), hexc('a05c50'))
    bar_(s, 176, 8, 234, 72, 'a88844'); bar_(s, 180, 12, 204, 72, 'c8ccd4'); bar_(s, 206, 12, 230, 72, 'b8bcc8'); [s.fill(s.disc(240, y, 1.6), hexc('ffe090' if i == 5 else 'c8c0a8')) for i, y in enumerate(range(30, 60, 5))]
    for x in (72, 274): bar_(s, x, 58, x + 68, 80, 'b88a50'); bar_(s, x - 6, 66, x + 4, 88, 'c89a5c'); bar_(s, x + 64, 66, x + 74, 88, 'c89a5c'); bar_(s, x + 2, 76, x + 66, 86, 'd8ac6c'); [s.fill(s.disc(x + a, 66, 1), hexc('8a6434')) for a in (14, 28, 42, 56)]
    bar_(s, 20, 64, 52, 90, '5a3c2c'); s.fill(ell(s, 36, 63, 13, 3), hexc('20222a')); s.fill(ell(s, 36, 63, 3, .9), hexc('d8584a')); s.fill(s.poly([(38, 58), (30, 36), (54, 28), (60, 46)]), hexc('e0b04c')); s.fill(ell(s, 54, 38, 6, 10), hexc('b8862c')); card(s, 47, 64, 1.2); glv(s, 176, 95, 3.2); bar_(s, 184, 78, 194, 80, 'c8ced8'); bar_(s, 186, 75, 192, 78, 'ffffff'); steam_(s, 189, 74, 9); hanw(s, 246, 99, 3.6)
    [lamp_(s, x, 26, 90, .6) for x in (120, 312)]; [bar_(s, x - 3, 28, x + 3, 32, GD) for x in (120, 312)]; [s.fill(s.rect(x, 1, x + 1, 1 + l), hexc('e8e4da'), .7) for x, l in ((262, 7), (266, 4), (258, 9))]; return s
@scene
def tea_table():
    """둥근 하얀 방의 이른 손님: 은주전자와 원탁, 일어나며 웃는 회색 정장"""
    s = tearoom(3391); chandel(s, 205, 26, .9); [tchair(s, x, y, 1.15, k) for x, y, k in ((104, 82, 'rust'), (138, 76, 'high'), (176, 73, 'veil'), (234, 73, 'sand'), (272, 76, 'tilt'))]; nrm_(s, 312, 92, 3.5); tchair(s, 334, 90, 1.25, 'gold'); rtable(s, 205, 78, 82, 16); pot(s, 205, 78, 1.3); [tcup(s, x, y, 1.1) for x, y in ((160, 79), (252, 79))]; bar_(s, 180, 73, 190, 77, 'e8ecf2'); [bar_(s, 181 + i * 2.6, 70.6, 183 + i * 2.6, 73, 'ffffff') for i in range(3)]; tchair(s, 72, 94, 1.3, 'soft'); hanw(s, 98, 99, 3.6); return s
@scene
def tea_frost():
    """석고 꽃잎의 틈으로 내려다본 탁자: 식탁보 위의 손들만 보인다"""
    s = Scene('teu', 3401); s.indoor = True; s.fill(np.ones((H, W), bool), hexc('8a8e96')); f = s.noise(12, 8, 3, seed=3402); s.fill(f > .6, hexc('9ca0a8')); s.fill(f < .34, hexc('767a84'))
    for i in range(9): x = 10 + i * 49; s.fill(ell(s, x, 6, 27, 17), hexc('b4b8c0')); s.fill(ell(s, x + 2, 3, 24, 14), hexc('a0a4ae')); s.fill(ell(s, x + 20, 100, 27, 15), hexc('b4b8c0')); s.fill(ell(s, x + 20, 103, 24, 13), hexc('a0a4ae'))
    g = ell(s, 205, 52, 178, 27) & ~(np.abs(s.Y - 52) + np.abs(np.sin((s.X - 205) * .034)) * 5 > 27); s.fill(g, hexc('e6dcc8'), lit=False); s.fill(g & (((s.X + s.Y * 2).astype(int) % 26) < 1), hexc('d8ccb4'), lit=False); b = s.rgb.copy(); e = s.lit.copy()
    def hand(x, y, k, sleeve, skin='dcac88', d=1, a=1.0): s.fill(s.poly([(x - 26 * k * d, y - 6 * k), (x - 8 * k * d, y - 5 * k), (x - 8 * k * d, y + 5 * k), (x - 26 * k * d, y + 7 * k)]), hexc(sleeve), a, lit=False); s.fill(s.rect(min(x - 9 * k * d, x - 7 * k * d), y - 5 * k, max(x - 9 * k * d, x - 7 * k * d), y + 5 * k), hexc('ffffff'), a, lit=False); s.fill(ell(s, x - 1 * k * d, y, 7 * k, 4.6 * k), hexc(skin), a, lit=False); [s.fill(s.line([(x + 4 * k * d, y + q * k), (x + 11 * k * d, y + q * 1.3 * k)], max(1, round(1.8 * k))), hexc(skin) * (1 - .05 * abs(q)), a, lit=False) for q in (-3, -.6, 1.8)]
    hand(92, 40, 1.0, '5c5e68'); s.fill(s.disc(76, 40, 2.4), hexc('a8d8f0'), lit=False); hand(320, 38, 1.0, 'd8a050', 'e8b878', -1, .6); [s.fill(s.disc(298 - i * 4, 46 + (i % 2) * 1.4 + i * .4, 1.8), hexc('d88a34'), lit=False) for i in range(8)]; tcup(s, 286, 40, 1.4, 'e8e0d0', False, True); s.fill(s.poly([(128, 62), (162, 60), (166, 74), (132, 76)]), hexc('fffef8'), lit=False); [s.fill(s.line([(134, 65 + i * 3.4), (158 - i * 3, 64 + i * 3.4)], 1), hexc('4a8a7a'), lit=False) for i in range(3)]; pot(s, 186, 46, 1.5); s.fill(s.poly([(254, 68), (270, 68), (268, 58), (256, 58)]), hexc('ffffff'), lit=False); [s.fill(s.rect(258, y, 266, y + .8), hexc('6a6e7c'), lit=False) for y in (60.4, 62.8, 65)]
    s.fill(s.poly([(172, 55), (214, 58), (214, 71), (172, 74)]), hexc('a89c88'), .5, lit=False); hand(206, 64, 1.35, 'f6f8ff', 'ecc8ac'); [bar_(s, 224 + (i % 2) * 5, 60 + (i // 2) * 4, 228 + (i % 2) * 5, 63.4 + (i // 2) * 4, 'e4e8f0') for i in range(3)]; bar_(s, 219.6, 58, 223.4, 61.6, 'ffffff')
    s.rgb[~g] = b[~g]; s.lit[~g] = e[~g]; s.fill(np.abs(np.hypot((s.X - 205) / 178, (s.Y - 52) / 27) - 1) < .035, hexc('6a6e78')); s.emis = np.where(g[..., None], np.maximum(s.emis, .02), s.emis); s.lamps.append((205, 52, 150, hexc('ffe0a8'), .5)); return s
@scene
def tea_seats():
    """일곱 의자의 찻상: 염주를 세는 빛, 저절로 번지는 녹, 하얀 카드와 빈 자리"""
    s = tearoom(3411); chandel(s, 205, 26, .9); tchair(s, 120, 80, 1.2, 'sand'); holo(s, 120, 84, 2.9); tchair(s, 166, 75, 1.15, 'rust'); tchair(s, 205, 73, 1.1, 'high'); tchair(s, 244, 75, 1.15, 'veil'); tchair(s, 290, 80, 1.2, 'gold'); nrm_(s, 290, 86, 3.0); tchair(s, 338, 92, 1.3, 'tilt'); rtable(s, 205, 80, 86, 16); s.fill(s.poly([(158, 77), (174, 76), (176, 80), (160, 81)]), hexc('fffef8'), lit=False); [s.fill(s.line([(161, 78 + i * 1.3), (172, 77.4 + i * 1.3)], 1), hexc('4a9a84'), lit=False) for i in range(2)]; card(s, 205, 78.6, 1.3); pot(s, 228, 81, 1.2); tcup(s, 138, 81, 1.0, 'e8dcc4', False, True); tcup(s, 270, 81, 1.0); tchair(s, 74, 96, 1.35, 'soft'); hanw(s, 74, 100, 3.6); tcup(s, 128, 85, 1.0); return s
@scene
def tea_ceiling():
    """천장의 꽃 유리 너머: 접시 같은 하얀 방과 원탁, 하얀 머리 하나"""
    s = Scene('teu', 3421); s.indoor = True; s.fill(np.ones((H, W), bool), hexc('3a404c')); f = s.noise(10, 10, 3, seed=3422); s.fill(f > .6, hexc('464c58')); [s.fill(s.line([(x, 0), (x + 20, H)], 1), hexc('2a2f3a')) for x in range(-10, W, 52)]
    q = np.hypot(s.X - 205, (s.Y - 51) * 1.0); a = np.arctan2(s.Y - 51, s.X - 205); pet = 58 + 5 * np.cos(a * 8); s.fill(q < pet + 7, hexc('a8acb6')); s.fill((q < pet + 7) & (np.cos(a * 16) > .7), hexc('8a8e9a')); g = q < pet - 5; s.fill(g, hexc('d2cdbf'), lit=False); [s.fill(g & (np.abs(q - r_) < .6), hexc('b8b2a2'), lit=False) for r_ in (30, 44, 50)]; s.fill(q < 21, hexc('ffffff'), lit=False); s.fill(np.abs(q - 21) < 1, hexc('ccc8bc'), lit=False)
    cs = dict(gold='e0b040', sand='c8a468', rust='4a9a84', high='5a5e6a', veil='fbfbf8', tilt='22242e', soft='e09a9a')
    for i, kd in enumerate(('gold', 'sand', 'rust', 'high', 'veil', 'tilt', 'soft')):
        t = -2.2 + i * 2 * np.pi / 7; x, y = 205 + np.cos(t) * 34, 51 + np.sin(t) * 34; s.fill(s.disc(x, y, 6), hexc(cs[kd]) * .84, lit=False); s.fill(s.disc(x, y, 4.6), hexc(cs[kd]), lit=False); tx, ty = 205 + np.cos(t) * 15, 51 + np.sin(t) * 15
        if kd == 'gold': s.fill(ell(s, x, y, 7, 5), hexc('5c5e68'), lit=False); s.fill(s.disc(x, y, 3.2), hexc('a8aab2'), lit=False); s.fill(s.disc(tx - 2, ty - 1, 1.2), hexc('a8d8f0'), lit=False)
        if kd == 'sand': s.fill(ell(s, x, y, 6.6, 5), hexc('ffb860'), .5, lit=False); s.fill(s.disc(x, y, 3), hexc('d89850'), .7, lit=False)
        if kd == 'rust': bar_(s, tx - 3, ty - 2, tx + 3, ty + 2, '8ac8b0', lit=False)
        if kd == 'high': bar_(s, tx - 2.6, ty - 1.6, tx + 2.6, ty + 1.6, 'e4e4e8', lit=False); s.fill(s.rect(tx - 1.6, ty - .4, tx + 1.6, ty + .4), hexc('6a6e7c'), lit=False)
        if kd == 'soft': s.fill(ell(s, x, y, 8, 6), hexc('dfe3ee'), lit=False); s.fill(s.disc(x, y, 4.2), hexc('ffffff'), lit=False); s.fill(np.abs(np.hypot(s.X - x, s.Y - y) - 4.4) < .7, hexc('9aa4bc'), lit=False); s.fill(s.disc(tx, ty, 2), hexc('ffffff'), lit=False); s.fill(s.disc(tx, ty, 1.2), hexc(AM), lit=False)
    s.fill(s.disc(207, 50, 3), hexc('b8c0cc'), lit=False); [s.fill(g & (np.abs(np.sin(a * 3)) < .035), hexc('8a96a8'), .7, lit=False)]; s.lamps.append((205, 51, 120, hexc('ffe4b0'), .8)); s.emis = np.where(g[..., None], hexc('fff0d0') * .06, s.emis)
    s.fill(ell(s, 74, 78, 46, 22), hexc('2c3f66')); s.fill(s.disc(118, 60, 14), hexc('4a9e68')); s.fill(ell(s, 129, 63, 8, 9), hexc('e6c6ac')); s.fill(s.rect(131, 60, 134, 62), hexc('20232c')); s.fill(ell(s, 344, 80, 46, 22), hexc('6a6e78')); s.fill(s.disc(300, 64, 12.6), hexc('4a3a30')); s.fill(ell(s, 290, 67, 7.6, 8), hexc('ead0b8')); s.fill(np.abs(np.hypot(s.X - 287, s.Y - 65) - 3.6) < .8, hexc('20232c')); return s
@scene
def tea_shadow():
    """벽지에 저 혼자 그어진 검은 문, 기울어진 의자에 앉은 얼굴 없는 그림자"""
    s = tearoom(3431); chandel(s, 160, 26, .8); d = s.rect(292, 22, 326, 72); s.fill(d, hexc('fdfdfd'), lit=False); s.fill(np.abs(np.maximum(np.abs(s.X - 309) - 17, np.abs(s.Y - 47) - 25)) < 1.1, hexc('14151c'), lit=False); s.fill(s.disc(320, 49, 1.6), hexc('14151c'), lit=False)
    tchair(s, 108, 82, 1.2, 'gold'); nrm_(s, 104, 87, 3.0); tchair(s, 160, 75, 1.1, 'veil'); tchair(s, 200, 75, 1.1, 'high'); tchair(s, 262, 90, 1.5, 'tilt'); shade_(s, 264, 96, 3.7, (232, 76)); rtable(s, 176, 82, 70, 15); card(s, 196, 80.4, 1.1); pot(s, 158, 83, 1.1); [bar_(s, 226 + i * 3, 72 + i * 7, 229 + i * 3, 75 + i * 7, 'ffffff') for i in range(2)]; tcup(s, 124, 85, 1.0); hanw(s, 56, 100, 3.6); s.fill(s.poly([(258, 98), (276, 98), (300, 102), (240, 102)]), hexc('14151c'), .4); return s
@scene
def tea_cut():
    """조명실의 어둠: 유리 꽃을 지나 올라오는 하얀 금"""
    s = Scene('teu', 3441); s.indoor = True; s.fill(np.ones((H, W), bool), hexc('3a404c')); f = s.noise(10, 10, 3, seed=3442); s.fill(f > .6, hexc('464c58')); [bar_(s, x, 0, x + 5, 60, '2a2f3a') for x in (30, 120, 290, 380)]; bar_(s, 0, 10, W, 14, '2a2f3a'); s.fill(s.rect(0, 74, W, H), hexc('6a707c')); s.fill((s.Y > 74) & (s.noise(12, 3, 2, seed=3443) > .6), hexc('7c828e'))
    g = ell(s, 205, 86, 66, 10); s.fill(ell(s, 205, 86, 78, 14), hexc('a8acb6')); s.fill(g, hexc('fff4d8'), lit=False); s.fill(g & (np.abs(np.sin(np.arctan2((s.Y - 86) * 6.6, s.X - 205) * 3)) < .1), hexc('a8a698'), lit=False); m = (np.abs(s.X - 205) < 40 + (86 - s.Y) * .8) & (s.Y < 86); s.rgb += (m * np.clip(1 - (86 - s.Y) / 90, 0, 1) * .22)[..., None] * hexc('ffe0a8'); s.lamps.append((205, 80, 150, hexc('ffdca0'), .9))
    crack(s, [(222, 92), (236, 62), (232, 40), (256, 14), (262, 0)], 1); crack(s, [(236, 62), (250, 54)], 1); r = rnd(3444); [s.fill(s.poly([(x, y), (x + 3, y - 2), (x + 2, y + 2)]), hexc('ffffff'), .9, lit=False) for x, y in zip(r.uniform(214, 280, 16), r.uniform(10, 80, 16))]; tae(s, 146, 96, 3.4); ver(s, 296, 95, 3.2); return s
@scene
def tea_cup():
    """원탁 끝에서 떨어지는 찻잔, 천장으로 자라는 하얀 금"""
    s = tearoom(3451); s.t = dict(s.t, amb=.84); tchair(s, 86, 80, 1.15, 'gold'); nrm_(s, 86, 85, 2.9); shade_(s, 326, 96, 3.9, (300, 44)); crack(s, [(299, 43), (276, 34), (262, 22), (236, 14), (214, 8)], 1); rtable(s, 160, 78, 84, 15); pot(s, 140, 79, 1.2); card(s, 172, 77, 1.1); hanw(s, 216, 100, 3.9)
    x, y = 262, 80; s.fill(s.poly([(x - 9, y - 6), (x + 4, y - 12), (x + 8, y - 1), (x + 1, y + 4)]), hexc('8a96b0'), lit=False); s.fill(s.poly([(x - 8, y - 5), (x + 4, y - 10.6), (x + 7, y - 1), (x + 1, y + 2.6)]), hexc('ffffff'), lit=False); s.fill(np.abs(np.hypot(s.X - x + 8, s.Y - y - 1) - 3) < .9, hexc('8a96b0'), lit=False); s.fill(s.poly([(x + 4, y - 11), (x + 18, y - 16), (x + 22, y - 9), (x + 12, y - 5), (x + 7, y)]), hexc(AM), lit=False); [s.fill(s.disc(x + a, y + b, 1.2), hexc(AM), lit=False) for a, b in ((26, -14), (20, -2), (29, -7), (14, 5))]; s.fill(ell(s, x - 14, y + 12, 8, 2.2), hexc('ffffff'), lit=False); [s.fill(np.abs(np.hypot((s.X - x) / 3, s.Y - 97) - r_) < .6, hexc('b8b4aa'), .8) for r_ in (3, 6)]; return s
@scene
def tea_fall():
    """불 꺼진 전시실 바닥: 기울어 갈라진 천장, 뜬 눈들, 반쪽 안경"""
    s = gallery(3461, .46, 11); h_ = s.poly([(150, 0), (226, 0), (214, 9), (168, 12)]); s.fill(h_, hexc('fff0cc'), lit=False); m = s.poly([(168, 10), (214, 8), (262, H), (128, H)]); s.rgb += (m * np.clip(1 - s.Y / 130, 0, 1) * .26)[..., None] * hexc('ffe4b0'); s.lamps.append((196, 40, 130, hexc('ffe0b0'), .8)); r = rnd(3462)
    [s.fill(s.poly([(x, y), (x + w, y - w * .5), (x + w * 1.4, y + 2), (x + w * .3, y + 3)]), hexc('e8e8ec')) for x, y, w in zip(r.uniform(130, 270, 20), r.uniform(80, 98, 20), r.uniform(3, 9, 20))]; [s.fill(s.rect(x, y, x + 1, y + 1), hexc('ffffff'), .8, lit=False) for x, y in zip(r.uniform(150, 250, 40), r.uniform(12, 80, 40))]; ver(s, 232, 96, 3.2); s.fill(s.rect(232.4, 66, 236, 70), hexc('c8dcec'), .9, lit=False); tae(s, 178, 97, 3.5); return s
@scene
def tea_hole():
    """구멍 난 석고 장미: 원탁에 내린 유리와 가루, 제 손가락을 보는 그림자"""
    s = tearoom(3471, True); r = rnd(3472); m = s.poly([(190, 12), (230, 14), (262, 80), (150, 80)]); s.rgb = np.where(m[..., None], s.rgb * .93, s.rgb); tchair(s, 98, 82, 1.2, 'gold'); nrm_(s, 92, 90, 3.1); tchair(s, 138, 76, 1.1, 'veil'); tchair(s, 280, 76, 1.1, 'high'); tchair(s, 318, 90, 1.4, 'tilt'); shade_(s, 318, 96, 3.7, (300, 58)); s.glowfill(s.disc(300, 57, 1.4), hexc('ffffff'), 1.0); rtable(s, 205, 80, 78, 15); pot(s, 178, 81, 1.2); bar_(s, 238, 75, 248, 80, 'e8ecf2'); s.fill(np.abs(np.hypot(s.X - 256, s.Y - 79) - 2.6) < .8, hexc('8a90a0'), lit=False); s.fill(s.disc(256, 79, 2), hexc('c8e0f0'), lit=False)
    [s.fill(s.poly([(x, y), (x + 3.4, y - 1.6), (x + 2.6, y + 1.6)]), hexc('bcd0e0'), lit=False) for x, y in zip(r.uniform(146, 262, 26), r.uniform(77, 98, 26))]; [s.fill(s.rect(x, y, x + 1, y + 1.4), hexc('c4c4c4'), .9, lit=False) for x, y in zip(r.uniform(180, 250, 50), r.uniform(14, 78, 50))]; hanw(s, 266, 101, 3.7); chandel(s, 128, 26, .7); return s
@scene
def tea_statue_hall():
    """초상화들의 방: 촛불을 앞세워 들어온 하얀 정장, 받침대에서 내려서는 대리석 기사"""
    s = gallery(3481, .58, 13, back=(3,)); bar_(s, 172, 76, 238, 86, 'c4c8d0'); bar_(s, 168, 84, 242, 90, 'dcdee4'); knight(s, 205, 80, 1.42, d=-1); [glv(s, x, 90 + (i % 2) * 3, 2.7) for i, x in enumerate((296, 322, 372, 396))]; [candle(s, x + 6, 78, 4, 0, 60, .5) for x in (296, 372)]; hanw(s, 346, 99, 3.7); tae(s, 70, 99, 3.5); ver(s, 32, 96, 3.1); lamp_(s, 205, 10, 110, .5, body=False); return s
@scene
def tea_escape():
    """문 닫은 꽃집의 처마 밑: 양동이의 하얀 작약, 젖은 수첩을 펼친 사람"""
    s = Scene('ten', 3491); s.sky(horizon=60, cloud_y=(4, 20)); sky_ny(s, 62, 3492, .35, .95, 60, x0=250); brick(s, 0, 0, 270, 76, '5a4c52', 3493); bar_(s, 66, 24, 250, 76, '2c4a44'); bar_(s, 72, 30, 176, 72, '1c2834'); s.fill(s.rect(72, 30, 176, 72), hexc('ffd890'), .12, lit=False); [(s.fill(s.poly([(x - 7, 60), (x + 7, 60), (x + 5, 72), (x - 5, 72)]), hexc('8a98a8')), [s.fill(s.disc(x + a, 54 + b, 4), hexc('f4f0f4' if (a + b) % 2 else 'dcd4e0')) for a, b in ((-6, 0), (0, -5), (6, 1), (-2, 3), (4, 4))]) for x in (90, 112, 134, 156)]; bar_(s, 190, 30, 222, 76, '3a5c54'); bar_(s, 194, 34, 218, 58, '1c2834'); bar_(s, 198, 42, 214, 50, 'e8e0d0'); [bar_(s, 200, y, 212, y + 1, '8a3a3a') for y in (44, 47)]
    [s.fill(s.poly([(60 + i * 20, 14), (80 + i * 20, 14), (84 + i * 20, 28), (62 + i * 20, 28)]), hexc('d8d4c8' if i % 2 else '4a8a74')) for i in range(10)]; r = rnd(3494); [s.fill(s.rect(x, 28, x + 1, 28 + l), hexc('a8c0d4'), .7) for x, l in zip(r.uniform(60, 264, 26), r.uniform(4, 40, 26))]; bar_(s, 0, 76, W, H, '3a4456'); wet(s, 76, 3495, .8); lamp_(s, 330, 22, 100, .9); bar_(s, 329, 24, 331, 80, '2a2e3a'); lamp_(s, 206, 22, 70, .5, body=False); tae(s, 206, 97, 3.4); ver(s, 164, 96, 3.2); bar_(s, 170, 78, 180, 84, 'f4f0e4'); return s
@scene
def tea_empty():
    """치우는 찻방: 천을 씌운 의자들, 쓸어 모은 유리, 샹들리에 꼭대기의 빨간 점"""
    s = tearoom(3501, True); s.t = dict(s.t, amb=.74); chandel(s, 205, 28, 1.1, red=True); [tchair(s, x, y, 1.2, 'veil') for x, y in ((92, 84), (128, 77), (282, 77), (318, 84))]; rtable(s, 205, 80, 60, 14); pot(s, 190, 81, 1.1, 'a8b0bc'); card(s, 222, 79, 1.3); [glv(s, x, y, 2.7) for x, y in ((106, 92), (300, 91))]; r = rnd(3502); [s.fill(s.poly([(x, y), (x + 3, y - 2), (x + 3, y + 1)]), hexc('b8d0e0'), lit=False) for x, y in zip(r.normal(66, 8, 22), r.normal(94, 2, 22))]; s.fill(s.line([(78, 94), (92, 66)], 1), hexc('8a6a4c')); nrm_(s, 350, 97, 3.3); hanw(s, 250, 100, 3.8); return s
@scene
def tea_laundry():
    """한밤의 빨래방: 파란 형광등, 도는 건조기, 수건을 두른 두 사람과 약병 셋"""
    s = Scene('tei', 3511); s.indoor = True; s.t = dict(s.t, amb=.8, ambc=(.92, 1.0, 1.08)); s.fill(np.ones((H, W), bool), hexc('b8c8cc')); [bar_(s, 0, y, W, y + .8, 'a4b6bc') for y in range(8, 72, 8)]; [bar_(s, x, 0, x + .8, 72, 'a4b6bc') for x in range(4, W, 10)]; floor_(s, 74, '8a9aa0')
    for i, x in enumerate(range(16, 250, 39)):
        bar_(s, x, 14, x + 35, 74, 'e4eaec'); s.fill(s.rect(x + 31, 14, x + 35, 74), hexc('c0ccd0')); bar_(s, x + 3, 17, x + 31, 22, '6a8088'); on = i == 3; s.fill(s.disc(x + 17, 44, 13), hexc('8a98a0')); s.fill(s.disc(x + 17, 44, 10.6), hexc('ffd890' if on else '3a4a54'), lit=not on)
        if on: a = np.arctan2(s.Y - 44, s.X - x - 17); q = np.hypot(s.X - x - 17, s.Y - 44); s.fill((q < 10) & (np.sin(a * 2 + q * .5) > 0), hexc('c86a5a'), lit=False); s.fill((q < 10) & (np.sin(a * 2 + q * .5 + 1.6) > .6), hexc('f4e8d0'), lit=False); s.lamps.append((x + 17, 44, 46, hexc('ffd890'), .6))
        else: s.fill(s.disc(x + 13, 40, 3), hexc('6a7c88'))
        s.glowfill(s.disc(x + 28, 19.4, 1.2), hexc('ff9a50' if on else '4a5a60'), 1.0 if on else .1)
    bar_(s, 268, 46, 330, 52, 'f0f4f4'); bar_(s, 274, 52, 324, 74, 'd0dade'); s.fill(ell(s, 296, 48, 14, 2), hexc('8ab8c4')); bar_(s, 291, 32, 293, 46, 'a8b4bc'); [(bar_(s, x, 37, x + 6, 46, c), bar_(s, x + 1.4, 34.6, x + 4.6, 37, 'f4f4f0')) for x, c in ((306, '8a4a2c'), (314, '3a6a5a'), (322, '5a4a7a'))]; rainwin(s, 344, 12, 400, 56, 3512, 24)
    [(bar_(s, x - 9, 84, x + 9, 87, 'e07a4a'), bar_(s, x - 9, 70, x - 6.4, 86, 'e07a4a'), [bar_(s, x + a, 87, x + a + 1.4, 97, '8a949c') for a in (-7, 6)]) for x in (178, 226, 252)]; tae(s, 182, 97, 3.4); ver(s, 230, 97, 3.2); [s.fill(ell(s, x, 73, 8.4, 4.4), hexc(c)) for x, c in ((182, 'f4f4f0'), (230, 'b8d8e0'))]; [(s.glowfill(s.rect(x, 3, x + 60, 5), hexc('e0f4ff'), .8), s.lamps.append((x + 30, 10, 100, hexc('d8ecff'), .4))) for x in (40, 172, 304)]; return s
@scene
def tea_busstop():
    """막차가 끊긴 정류장: 비 흐르는 광고판, 벤치에 그림자만 앉아 다리를 흔든다"""
    s = Scene('ten', 3521); s.sky(horizon=56, cloud_y=(4, 20)); sky_ny(s, 60, 3522, .4, .9, 60); galfront(s, 6, 128, 8, 68, True); s.t = dict(s.t); bar_(s, 0, 68, W, H, '343c4c'); bar_(s, 0, 68, W, 71, '5a6272'); wet(s, 72, 3523, 1.0, ('ffc070', 'ff8aa0', '8ab8d0')); bar_(s, 160, 20, 352, 24, '4a5262'); bar_(s, 158, 18, 354, 21, '6a7282'); [bar_(s, x, 24, x + 2, 84, '4a5262') for x in (162, 292, 348)]; g = s.rect(164, 26, 292, 72); s.fill(g, hexc('a8c0d4'), .14, lit=False); r = rnd(3524); [s.fill(s.rect(x, y, x + 1, y + l) & g, hexc('c8d8e8'), .5, lit=False) for x, y, l in zip(r.uniform(164, 292, 30), r.uniform(26, 62, 30), r.uniform(4, 14, 30))]
    p = s.rect(300, 27, 346, 80); s.glowfill(p, hexc('e8a0b0'), .5); s.fill(p, s.vgrad([(27, hexc('f4c0c8')), (80, hexc('c87088'))]), lit=False); s.fill(ell(s, 323, 46, 9, 11), hexc('f4d4c0'), lit=False); s.fill(ell(s, 323, 37, 11, 7), hexc('4a2c34'), lit=False); [s.fill(s.rect(x, 45, x + 3, 46.4), hexc('3a2028'), lit=False) for x in (317.6, 325.4)]; s.fill(s.rect(320, 52, 326, 53.4), hexc('c83c50'), lit=False); [s.fill(s.rect(x, 47, x + 1, 47 + l), hexc('e8f4ff'), lit=False) for x, l in ((318, 16), (327, 22), (311, 30), (337, 18))]; bar_(s, 312, 66, 334, 76, 'fff4e0', lit=False); s.lamps.append((323, 54, 90, hexc('ffb0c0'), .8))
    bar_(s, 178, 74, 282, 77, '8a6a4c'); bar_(s, 178, 60, 282, 63, '8a6a4c'); [bar_(s, x, 63, x + 2, 90, '4a5262') for x in (186, 272)]; shade_(s, 212, 84, 3.4); [s.fill(s.line([(212 + a, 84), (212 + a * 2.2 + 3, 94)], 3), hexc('0c0d14'), lit=False) for a in (-3, 3)]; s.fill(s.poly([(204, 78), (222, 78), (250, 98), (198, 98)]), hexc('0c0d14'), .4); hanw(s, 256, 98, 3.6); return s
def roof(theme, seed, wins=80):
    s = Scene(theme, seed); s.sky(horizon=66, cloud_y=(4, 34)); sky_ny(s, 70, seed + 1, .3, .8, wins); bar_(s, 0, 68, W, 74, '3a3c48' if theme == 'ten' else '4a3840'); s.fill(s.rect(0, 74, W, H), s.vgrad([(74, hexc('3c4456' if theme == 'ten' else '4e424c')), (H, hexc('2e3546' if theme == 'ten' else '3a3240'))])); bar_(s, 0, 67, W, 69, '5a5e6c' if theme == 'ten' else '6a4c50'); return s
@scene
def tea_roof_rain():
    """자정 무렵의 옥상: 나무 물탱크 밑의 두 사람, 손가락 하나만큼 열린 문"""
    s = roof('ten', 3531); wet(s, 76, 3533, .6, ('ffb060', 'ffc890', '7a98b8')); tank(s, 206, 82, 1.3); bar_(s, 322, 28, W, 82, '5a4c50'); brick(s, 322, 28, W, 82, '5a4c50', 3534); pdoor(s, 342, 84, 22, 42, 2.4); r = rnd(3535); [s.fill(s.rect(x, 58, x + 1, 58 + l), hexc('b8cce0'), .6) for x, l in zip(r.uniform(180, 232, 14), r.uniform(8, 34, 14))]; tae(s, 178, 98, 3.5); fig(s, 236, 98, 3.6, **HANW); s.fill(s.rect(202, 66, 212, 98) & (s.noise(1.4, 8, 2, seed=3536) > .6), hexc('b8cce0'), .4); bar_(s, 40, 60, 62, 82, '4a5060'); [bar_(s, 42, y, 60, y + 1, '343a48') for y in (64, 68, 72, 76)]; return s
@scene
def tea_roof_red():
    """붉어진 구름 아래의 옥상: 무전기를 두 손으로 든 사람, 활짝 열린 문"""
    s = roof('ter', 3541, 60); s.fill((s.Y < 62) & (s.noise(40, 7, 3, seed=3542) > .58), hexc('d8503c'), .3, lit=False); wet(s, 76, 3543, .7, ('ff7048', 'ff9a60', 'c83c3c')); tank(s, 96, 82, 1.2); brick(s, 300, 28, W, 82, '5c4448', 3544); bar_(s, 325, 39, 351, 84, '5a5660'); s.fill(s.rect(328, 42, 348, 84), hexc('ffd890'), lit=False); s.fill(s.poly([(348, 42), (362, 46), (362, 90), (348, 84)]), hexc('7a4a3c')); s.lamps.append((338, 62, 90, hexc('ffcc80'), .9)); tae(s, 192, 98, 3.5); fig(s, 232, 98, 3.6, **HANW); ver(s, 292, 98, 3.4); bar_(s, 288, 80, 297, 88, '20242c'); s.fill(s.line([(289, 80), (281, 58)], 1), hexc('c8ccd4')); s.glowfill(s.disc(293, 83, 1.3), hexc('ff4a3a'), 1.2); s.lamps.append((293, 74, 60, hexc('ffb088'), .9)); [s.fill(np.abs(np.hypot(s.X - 281, s.Y - 57) - r_) < .6, hexc('ffb090'), .5, lit=False) for r_ in (5, 9, 13)]; return s

def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(S11); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S11[n]().finish(os.path.join(out, n + '.png'), ncolors=128); print('ok', n)
if __name__ == '__main__': main()
