# 본 게임 27챕터 장소 그림. 사용: python3 tools/pixel/scenes_main27.py <폴더> [이름 …]
# 색으로 묶는다: 눈의 푸른 하양 + 이불 조각의 다섯 색(빨강·겨자·쪽빛·옥색·하양) / 새해 뒤의 하늘은 상아빛 원고지에 옅은 주홍 칸
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main26 import *
from scenes_main19 import snowf
from scenes_main18 import goc, hanj, sack, tube
from scenes_main21 import YUNS
from scenes_main22 import ktext, star5, heap, mast, skyl, L1, L2
from scenes_main20 import brazier, kettle
from scenes_main5 import seo
from scenes_main6 import baek, PENG, steam_
from scenes_main7 import jin
from scenes_main3 import yuan, lin
from scenes_main11 import lamp_
from scenes_main9 import boxm
from scenes_main17 import siren
import kit
S27 = {}
def scene(f): S27[f.__name__] = f; return f
QC = ('d83c34', 'e8b040', '3c5c98', '6cb498', 'fbf6ea', 'e88c78', 'a8c4dc')   # 이불 조각의 색
SNOW, VER_, GRID = 'eaf2f8', 'e86a50', 'd87860'
for _k, _v in {
 # 세밑의 낮: 눈 온 뒤의 푸른 하양
 'yd': dict(sky=[(0, '8cb0cc'), (40, 'b4d0e0'), (70, 'dce8ec'), (90, 'f0f4f0')], glow=(205, 26, 'fffaf0', .24), cloud=('a4c0d4', 'e4eef4'), haze='c4d6e0', amb=.94, ambc=(.99, 1.0, 1.02), lamp='ffe0a8', win='fff0c8', sea=('5c84a0', '98bccc', 'ffffff'), b1='a8b8c8', b2='8496ac', b3='54687f', ground='dfe8ee'),
 # 저녁
 'ye': dict(sky=[(0, '34406c'), (40, '7c6c94'), (68, 'd89484'), (90, 'fcc48c')], glow=(205, 30, 'fff0e0', .24), cloud=('4c4c78', 'c88c94'), haze='a08c9c', amb=.80, ambc=(1.02, .97, .98), lamp='ffd090', win='ffdc98', sea=('34406a', '94789c', 'ffd8b8'), b1='7c7c9c', b2='585e84', b3='343a5a', ground='9ca4c0'),
 # 밤: 짙은 쪽빛과 창불
 'yn': dict(sky=[(0, '0e1634'), (44, '1c2a54'), (74, '34456f'), (90, '4c5c84')], glow=(205, 24, 'e8ecff', .26), cloud=('16204a', '3c4c78'), haze='34446c', amb=.70, ambc=(.95, .98, 1.06), lamp='ffd490', win='ffdc98', sea=('0c1430', '24345c', 'e8ecff'), b1='3c4a70', b2='28345a', b3='161e3c', ground='8c9cc0'),
 # 새해 아침: 원고지 하늘
 'ym': dict(sky=[(0, 'f4e8cc'), (44, 'fcecc4'), (72, 'ffd898'), (90, 'ffc078')], glow=(205, 60, 'fff4d0', .30), cloud=('f4e4c4', 'fff8e8'), haze='f0dcb8', amb=.94, ambc=(1.04, 1.0, .95), lamp='ffe0a0', win='fff4d0', sea=('6c8c9c', 'd8c8a8', 'fff8e0'), b1='c8b8a0', b2='a49484', b3='6c6468', ground='f0e8dc'),
}.items(): kit.TH[_k] = {**kit.TH['wd'], **_v}
kit.TH['ymn'] = {**kit.TH['yn'], **dict(sky=[(0, '3c4468'), (44, '5a5f80'), (74, '84809a'), (90, 'a89cac')], cloud=('48507a', '7c7c9a'), haze='6c6c8c', amb=.76)}
# ---------------------------------------------------------------- 도구
def qpatch(s, m, x, y, w, h, seed=1, nx=5, ny=3, a=1.0):
    """조각을 이어 붙인 천: m 안쪽만 칠한다"""
    r = rnd(seed); last = None
    for j in range(ny):
        for i in range(nx):
            c = QC[int(r.integers(7))]
            while c == last: c = QC[int(r.integers(7))]
            last = c; s.fill(m & s.rect(x + w * i / nx, y + h * j / ny, x + w * (i + 1) / nx, y + h * (j + 1) / ny), hexc(c), a)
def qflag(s, x, y, w=40, h=24, d=1, seed=1, wave=3, pole=None, nx=5, ny=3, thread=False):
    """이불에서 끊은 깃발. (x, y)=깃대 쪽 위 귀"""
    t = np.clip((s.X - x) * d / w, 0, 1); yy = s.Y - y - np.sin(t * 5.0) * wave * t; m = ((s.X - x) * d >= 0) & ((s.X - x) * d < w) & (yy >= 0) & (yy < h); r = rnd(seed); last = None
    for j in range(ny):
        for i in range(nx):
            c = QC[int(r.integers(7))]
            while c == last: c = QC[int(r.integers(7))]
            last = c; s.fill(m & (t >= i / nx) & (t < (i + 1) / nx) & (yy >= h * j / ny) & (yy < h * (j + 1) / ny), hexc(c) * (1 - .10 * (np.cos((i + .5) / nx * 5) < -.3)))
    s.fill(m & ((yy < 1) | (yy > h - 1.2) | (t > 1 - 1.4 / w)), hexc('ffffff'), .9)
    pole and line_(s, [(x, y - 3), (x, y + pole)], 2, '8a6a48')
def quilt(s, x, y, w, h, seed=1, nx=9, ny=3, skew=16):
    """바닥에 펼친 이불(사다리꼴)"""
    r = rnd(seed); last = None
    for j in range(ny):
        for i in range(nx):
            c = QC[int(r.integers(7))]
            while c == last: c = QC[int(r.integers(7))]
            last = c; f = lambda u, v: (x + skew * (1 - v) + (w - 2 * skew * (1 - v)) * u, y + h * v); poly_(s, [f(i / nx, j / ny), f((i + 1) / nx, j / ny), f((i + 1) / nx, (j + 1) / ny), f(i / nx, (j + 1) / ny)], c)
    line_(s, [(x + skew, y), (x + w - skew, y), (x + w, y + h), (x, y + h), (x + skew, y)], 1, 'ffffff', .8)
def grid(s, y1=62, step=17, a=.55, c=GRID, seed=0, lit=False):
    """하늘의 원고지 칸"""
    m = np.zeros_like(s.X, bool); q = 9
    y = 2
    while y < y1: m |= (np.abs(s.Y - y) < .6) | (np.abs(s.Y - y - step) < .6) & (y + step < y1); y += step + 4
    yy = (s.Y - 2) % (step + 4); m |= (s.X.astype(int) % step == 3) & (yy < step) ; s.fill(m & (s.Y < y1), hexc(c), a, lit=lit)
def fallsnow(s, n=130, seed=1, a=.95, y1=H, big=1.0):
    r = rnd(seed)
    for _ in range(n): x, y, q = r.uniform(0, W), r.uniform(0, y1), r.choice([.6, .8, 1.2], p=[.5, .35, .15]) * big; s.fill(s.rect(x, y, x + q * 1.6, y + q * 1.6), hexc('ffffff'), a * r.uniform(.6, 1), lit=False)
def sroof(s, x0, x1, y, seed=1, h=3): m = (s.X >= x0) & (s.X < x1) & (s.Y > y - h - s.noise(9, 40, 2, seed=seed) * 1.6) & (s.Y < y + .6); s.fill(m, hexc(SNOW))
def winter(theme, seed, hz=60, wins=20, tx=205, tw=15, text=False, riv=True, sk=40):
    """세밑의 서울: 흰 탑, 강, 눈 쌓인 지붕 줄"""
    s = Scene(theme, seed); s.sky(horizon=hz, cloud_y=(8, 40))
    if text: ktext(s, L1, 6, 2, .84, 'ffffff', .42 if theme != 'yn' else .5, .8); fade = np.clip((s.noise(26, 9, 2, seed=seed + 9) - .42) * 5, 0, 1)[..., None] * (s.Y < 18)[..., None]; bg = s.vgrad([(y * hz / 90, hexc(c)) for y, c in s.t['sky']]); s.rgb[:] = s.rgb * (1 - fade) + bg * fade; s.emis = s.emis * (1 - fade)
    s.skyline(hz + 3, sk, seed + 1, .55, 'b1', .05, wins=wins); tx and tower(s, tx, tw, -4, hz + 2); s.skyline(hz + 7, sk + 10, seed + 2, .28, 'b2', .02, wins=wins); riv and river(s, hz + 7, hz + 17, .6); return s
def forge27(seed, amb=.72, x=205, fire=True, win=True):
    """흑철방 안: 그을린 벽, 망치 줄, 화로"""
    s = Scene('yn', seed); s.t = dict(s.t, amb=amb, ambc=(1.09, .98, .86)); s.fill(ONE(), hexc('6a4c38')); [bar_(s, a, 0, a + 1, 76, '553c2c') for a in range(0, W, 15)]; bar_(s, 0, 0, W, 6, '3a2a20'); s.fill(s.rect(0, 74, W, H), hexc('7a604a')); s.fill(s.rect(0, 74, W, H) & (s.noise(20, 3, 2, seed=seed) > .58), hexc('8a6e54'))
    bar_(s, 18, 14, 104, 16, '2a201a'); [(bar_(s, a, 16, a + 1.6, 16 + b, 'a87c50'), bar_(s, a - 3 - b * .12, 16 + b, a + 4 + b * .12, 21 + b, '9098a0')) for a, b in ((26, 8), (40, 11), (56, 13), (73, 16), (92, 19))]
    if win: bar_(s, 318, 12, 384, 44, '3a2a20'); s.fill(s.rect(321, 15, 381, 41), hexc('24386c'), lit=False); r = rnd(seed + 3); [s.fill(s.rect(a, b, a + 1.6, b + 1.6), hexc('ffffff'), .9, lit=False) for a, b in zip(r.uniform(322, 379, 22), r.uniform(16, 39, 22))]; bar_(s, 350, 12, 352, 44, '3a2a20'); s.fill(s.rect(321, 38, 381, 41), hexc(SNOW), lit=False)
    if fire: brazier(s, x, 84, 1.0); s.lamps.append((x, 70, 170, hexc('ffa860'), .75))
    return s
def som(s, x, y, k, **kw): fig(s, x, y, k, hair='3a2a24', coat='e8c878', legs='4a5068', skin='f0ccb0', **kw); s.fill(s.rect(x - 1.7 * k, y - 8.2 * k, x - 1.0 * k, y - 6.6 * k) | s.rect(x + 1.0 * k, y - 8.2 * k, x + 1.7 * k, y - 6.6 * k), hexc('3a2a24'))
def hgs(s, x, y, k, **kw): fig(s, x, y, k, hair='c8c4c0', coat='8a6a4c', legs='3a3a44', skin='e8c8ac', **kw); s.fill(s.rect(x - .5 * k, y - 6.8 * k, x + .5 * k, y - 3.4 * k), hexc('f0e8d8'))
def feather(s, x, y, L=12, a=.4, c='ffffff'):
    dx, dy = np.cos(a) * L, np.sin(a) * L; line_(s, [(x, y), (x + dx, y + dy)], 1, 'd4dce8'); px, py = -np.sin(a) * L * .22, np.cos(a) * L * .22; poly_(s, [(x + dx * .15, y + dy * .15), (x + dx * .4 + px, y + dy * .4 + py), (x + dx, y + dy), (x + dx * .4 - px, y + dy * .4 - py)], c, .96)
def belfry(s, x, y, k=1.0, snowy=True, bell_=True, flags=False):
    """보신각: 단청 누각. y=바닥"""
    bar_(s, x - 66 * k, y - 7 * k, x + 66 * k, y, 'a8a49c'); [bar_(s, x - 66 * k + i * 12 * k, y - 7 * k, x - 65.2 * k + i * 12 * k, y, '8a867e') for i in range(1, 11)]; bar_(s, x - 54 * k, y - 38 * k, x + 54 * k, y - 34 * k, '3c7a68'); bar_(s, x - 54 * k, y - 34 * k, x + 54 * k, y - 32.6 * k, 'e8b040')
    bell_ and bell(s, x, y - 7 * k, .78 * k)
    [bar_(s, x + a * k - 2.4 * k, y - 34 * k, x + a * k + 2.4 * k, y - 7 * k, 'a8382c') for a in (-50, -26, 26, 50)]; [bar_(s, x + a * k, y - 36.8 * k, x + (a + 3) * k, y - 35.4 * k, 'd84c3c') for a in range(-52, 52, 8)]
    poly_(s, [(x - 78 * k, y - 38 * k), (x - 70 * k, y - 43 * k), (x - 44 * k, y - 56 * k), (x + 44 * k, y - 56 * k), (x + 70 * k, y - 43 * k), (x + 78 * k, y - 38 * k)], '3c4654'); [line_(s, [(x + a * k, y - 56 * k), (x + a * 1.6 * k, y - 38 * k)], 1, '2c3440', .8) for a in range(-42, 44, 7)]
    snowy and (poly_(s, [(x - 70 * k, y - 43 * k), (x - 44 * k, y - 57.6 * k), (x + 44 * k, y - 57.6 * k), (x + 70 * k, y - 43 * k), (x + 50 * k, y - 47 * k), (x + 20 * k, y - 45 * k), (x - 14 * k, y - 48 * k), (x - 46 * k, y - 46 * k)], SNOW), bar_(s, x - 46 * k, y - 59 * k, x + 46 * k, y - 55.6 * k, 'f8fbff'))
def log(s, x0, x1, y, k=1.0): bar_(s, x0, y - 2.4 * k, x1, y + 2.4 * k, 'b08050'); bar_(s, x0, y - 2.4 * k, x1, y - 1.2 * k, 'd0a470'); [bar_(s, a, y - 2.8 * k, a + 2, y + 2.8 * k, '4a4a52') for a in (x0 + 5, x1 - 8)]; [line_(s, [(a + 1, y - 3 * k), (a + 1, y - 26 * k)], 1, 'c8b48c') for a in (x0 + 5, x1 - 8)]
def jongno(theme, seed, y=70, text=True, wins=30):
    """종로: 양쪽 건물과 눈 덮인 찻길"""
    s = Scene(theme, seed); s.sky(horizon=58, cloud_y=(4, 30)); s.skyline(62, 40, seed + 1, .5, 'b1', .04, wins=wins); r = rnd(seed + 2); night = s.t['amb'] < .85
    for x0, x1, top, c in ((-4, 44, 6, 'b2'), (44, 84, 20, 'b1'), (326, 368, 18, 'b1'), (368, 414, 4, 'b2')):
        bar_(s, x0, top, x1, y + 2, s.C(c)); sroof(s, x0, x1, top, seed + int(x0))
        for a in np.arange(x0 + 4, x1 - 5, 7):
            for b in np.arange(top + 5, y - 14, 7): (s.glowfill if night and r.random() < .5 else s.fill)(s.rect(a, b, a + 4, b + 4), s.C('win') if night and r.random() < .8 else hexc('5c7088' if not night else '1c2644'), .55)
    snowf(s, y, seed + 4, c='dce6f0' if not night else 'b8c6e0', wavy=1.2); return s
# ================================================================ 앞: 도버에서 서울로
@scene
def yr_cargo():
    """수송기의 짐칸: 저울 위에 오른 강태하, 탑승 명단을 든 카타리나, ‘취급 주의’ 꼬리표"""
    s = Scene('yd', 8011); s.t = dict(s.t, amb=.84); s.fill(ONE(), hexc('8a98a0')); [bar_(s, x, 0, x + 4, 78, '74828c') for x in range(0, W, 40)]; [bar_(s, 0, y, W, y + 1.4, '9aa8b0') for y in (18, 44)]; poly_(s, [(138, 8), (272, 8), (290, 74), (120, 74)], 'dcecf4', 1, False); s.fill(s.poly([(138, 8), (272, 8), (290, 74), (120, 74)]) & (s.Y > 50), hexc('a4c878'), lit=False); s.fill(s.poly([(138, 8), (272, 8), (290, 74), (120, 74)]) & (s.Y > 50) & (np.abs(s.X - 205) < (s.Y - 44) * .55), hexc('b8bcc0'), lit=False)
    cottage(s, 176, 52, .5, False); s.lamps.append((205, 40, 150, hexc('f4fbff'), .28)); s.fill(s.rect(0, 76, W, H), hexc('5e6a74')); [bar_(s, x, 76, x + 1, H, '4c5862') for x in range(8, W, 22)]; poly_(s, [(120, 74), (290, 74), (306, 82), (104, 82)], '74808a')
    [boxm(s, x, y, w, h, c) for x, y, w, h, c in ((8, 92, 34, 24, 'b08a5c'), (20, 68, 26, 18, 'c89c68'), (48, 94, 26, 18, '8a9a6a'), (336, 92, 36, 26, 'b08a5c'), (376, 92, 32, 34, '9a7a54'))]; line_(s, [(6, 60), (76, 90)], 1, 'e8b040'); line_(s, [(334, 66), (410, 62)], 1, 'e8b040')
    bar_(s, 178, 92, 220, 97, 'c8ccd0'); bar_(s, 214, 52, 217, 92, 'a0a8b0'); s.fill(s.disc(216, 48, 9), hexc('fffdf4')); s.fill(np.abs(np.hypot(s.X - 216, s.Y - 48) - 9) < 1, hexc('4a5058')); line_(s, [(216, 48), (221, 43)], 1, 'd83c34'); tae(s, 194, 92, 7.2)
    line_(s, [(188, 45), (178, 54)], 1, 'c8a878'); bar_(s, 168, 54, 184, 64, 'f4d890'); bar_(s, 170, 57, 182, 58, 'd83c34'); bar_(s, 170, 60, 179, 61, '4a4a50'); kata(s, 270, 100, 7.4); poly_(s, [(280, 60), (294, 58), (297, 74), (283, 76)], 'fffdf4'); [line_(s, [(283, 63 + i * 3), (293, 61.4 + i * 3)], 1, '5a6a80') for i in range(4)]; han(s, 130, 101, 7.6); return s
@scene
def yr_cliff():
    """절벽 위의 하얀 집: 현관의 주황 작업복, 빨랫줄에 널린 이불, 바다 저쪽의 안개"""
    s = Scene('yd', 8021); s.sky(horizon=54, cloud_y=(6, 34)); s.sea(54); s.fill(s.rect(0, 40, 130, 60), hexc('f4f8f8'), .75, lit=False); s.fill((s.X < 170) & (s.Y > 34) & (s.Y < 60) & (s.noise(40, 8, 2, seed=8022) > .46), hexc('ffffff'), .8, lit=False)
    cliffs(s, [(66, 78), (104, 70), (240, 65), (330, 62), (W, 60), (W, H), (50, H)], 8023, 'fbf6e8', '9cb878'); snowf(s, 96, 8024); s.fill((s.X > 90) & (s.noise(16, 3, 2, seed=8025) > .64) & (s.Y > 68) & (s.Y < 78), hexc('f4f8fa'), .9); cottage(s, 316, 75, 1.45)
    kalsit(s, 262, 76, 5.6); washline(s, 140, 40, 248, 38, [(86, 30, QC[4])], 1.2, 3); x0, y0, w, h = 146, 41, 86, 30; r = rnd(8026)
    for j in range(3):
        for i in range(8): c = QC[int(r.integers(7))]; a, b = x0 + w * i / 8, y0 + h * j / 3; t = (i + .5) / 8; dy = 2.6 * (1 - abs(2 * t - 1)); poly_(s, [(a + j, b + dy), (a + w / 8 + j, b + dy), (a + w / 8 + j + 1, b + h / 3 + dy), (a + j + 1, b + h / 3 + dy)], c)
    tae(s, 116, 100, 6.8); han(s, 84, 101, 7.1); cat(s, 222, 95, 1.5, '3a3a42', -1); gull(s, 60, 22, 1.2); gull(s, 92, 32, .9); sidesun(s, .5); return s
@scene
def yr_vacant():
    """망원동 2층: 문에 붙은 ‘빈방 있음’, 문 앞에 내놓은 상자, 눈 쌓인 난간과 골목"""
    s = Scene('yd', 8031); s.sky(horizon=50, cloud_y=(6, 30)); s.skyline(56, 34, 8032, .45, 'b1', .02); tower(s, 60, 9, -4, 56)
    for x, w, y, c in ((0, 50, 60, 'b8705a'), (54, 44, 54, 'c8a888'), (100, 36, 62, '9a6a5a')): bar_(s, x, y, x + w, 90, c); sroof(s, x - 1, x + w + 1, y, 8033 + x, 3); [bar_(s, x + 6 + i * 13, y + 9, x + 14 + i * 13, y + 17, '6a8098') for i in range(3)]
    bar_(s, 134, 0, W, 88, 'c8907a'); m = s.rect(134, 0, W, 88); s.fill(m & (s.Y.astype(int) % 6 == 0), hexc('a87462'), .7); s.fill(m & ((s.X.astype(int) + (s.Y.astype(int) // 6) * 7) % 14 == 0), hexc('a87462'), .7); bar_(s, 0, 86, W, H, 'a8a8ac'); snowf(s, 92, 8035, wavy=2)
    bar_(s, 206, 16, 256, 88, '6a4a3a'); bar_(s, 210, 20, 252, 88, '3c6a68'); bar_(s, 214, 25, 248, 50, '34605e'); s.fill(s.disc(247, 58, 1.8), hexc('e8c060')); bar_(s, 213, 27, 249, 54, 'fffdf0'); ktext(s, '빈방', 219.4, 27.6, .76, 'd83c34'); ktext(s, '있음', 219.4, 40, .76, '24303a'); [bar_(s, a, 26, a + 4, 28, 'e8d878') for a in (212, 246)]
    bar_(s, 276, 30, 316, 58, 'f0e4d0'); bar_(s, 279, 33, 313, 55, '5c7890'); bar_(s, 295, 33, 297, 55, 'f0e4d0'); sroof(s, 274, 318, 60, 8036, 2); [boxm(s, x, 97, w, h, 'c89a64') for x, w, h in ((268, 26, 18), (296, 22, 13), (272, 20, 13))]; boxm(s, 272, 79, 20, 12, 'd8ac74'); bar_(s, 304, 70, 312, 84, 'e8e8e8'); s.fill(s.disc(308, 74, 2), hexc('4a90c8'))
    [bar_(s, x, 62, x + 2, 88, '4a5a68') for x in range(136, 200, 9)]; bar_(s, 134, 60, 200, 63, '4a5a68'); sroof(s, 134, 200, 61, 8037, 2); tae(s, 182, 101, 7.4); fig(s, 356, 100, 6.6, hair='b8b0b0', coat='c86a8a', legs='6a5a78', arm='out'); line_(s, [(376, 58), (368, 98)], 1, 'b08a58'); poly_(s, [(364, 94), (376, 94), (378, 101), (360, 101)], 'd8b868'); return s
@scene
def yr_lobby():
    """48층 아파트의 로비: 밀린 전단 더미, 경비 책상, 접은 이불을 안은 하얀 머리"""
    s = Scene('yd', 8041); s.t = dict(s.t, amb=.84, ambc=(1.03, 1.0, .96)); s.fill(ONE(), hexc('d8d0c4')); [bar_(s, x, 0, x + 1, 74, 'bcb2a4') for x in range(0, W, 52)]; glass_wall(s, 14, 8, 118, 72, 3, 52, 52, 8042, 'a8a08c'); [s.fill(s.rect(16, 66, 117, 72), hexc(SNOW), lit=False)]
    s.fill(s.rect(0, 74, W, H), hexc('b0a898')); s.fill(s.rect(0, 74, W, H) & (s.X.astype(int) % 46 == 0), hexc('9a9282')); s.fill(ell(s, 300, 88, 90, 6), hexc('c8c0b0'), .7); s.fill(s.rect(0, 0, W, 5), hexc('8a8274')); tube(s, 150, 250, 6, .5); tube(s, 290, 390, 6, .5)
    bar_(s, 318, 14, 364, 74, '8a8e94'); bar_(s, 321, 17, 340, 74, 'b4b8be'); bar_(s, 342, 17, 361, 74, 'b4b8be'); bar_(s, 368, 40, 372, 48, '3a4048'); s.glowfill(s.rect(334, 8, 348, 13), hexc('ff8a50'), .9); ktext(s, '48', 336, 7, .42, 'fff0d0')
    bar_(s, 142, 20, 208, 60, '9a9ca0'); [[bar_(s, 144 + i * 11, 22 + j * 9.4, 153 + i * 11, 30 + j * 9.4, 'c4c8cc') for i in range(6)] for j in range(4)]; r = rnd(8043); [poly_(s, [(a, b), (a + 7, b - 1), (a + 8, b + 4), (a + 1, b + 5)], ('ffffff', 'f8e070', 'f0a0a0', 'a8d4f0')[i % 4]) for i, (a, b) in enumerate(((166, 41), (168, 43), (167, 46), (155, 28), (189, 50)))]
    [poly_(s, [(x, y), (x + 9, y - 1), (x + 10, y + 3), (x + 1, y + 4)], ('ffffff', 'f8e070', 'f0a0a0', 'a8d4f0')[int(r.integers(4))]) for x, y in zip(r.uniform(150, 196, 26), 92 - r.uniform(0, 16, 26))]; han(s, 252, 101, 8.0); [bar_(s, 236, 56 + j * 6, 268, 62 + j * 6, QC[c]) for j, c in enumerate((0, 1, 4, 2, 3))]; [bar_(s, 236 + i * 8, 56, 237 + i * 8, 86, 'ffffff', .5) for i in range(1, 4)]
    bar_(s, 376, 66, W, 92, '7a6450'); bar_(s, 372, 63, W, 68, 'a08868'); fig(s, 396, 82, 6.4, hair='6a6a6c', coat='3a5a7c'); bar_(s, 388, 58, 400, 64, 'fffdf4'); return s
@scene
def yr_day():
    """세밑의 낮: 반쯤 닳은 하늘의 글씨, 눈 쌓인 지붕, 흰 탑"""
    s = winter('yd', 8051, 58, 0, 205, 17, True); s.fill(s.rect(0, 75, W, H), hexc('cfdbe6')); r = rnd(8052)
    for i, (x, w, h) in enumerate(((-4, 52, 24), (50, 40, 18), (92, 46, 27), (140, 34, 15), (238, 38, 16), (278, 48, 26), (328, 40, 19), (370, 46, 28))): bar_(s, x, H - h, x + w, H, ('c0786a', 'c8a888', '8a9cb4', 'b8b0a8')[i % 4]); sroof(s, x - 1, x + w + 1, H - h, 8053 + i, 4); [bar_(s, a, H - h + 8, a + 6, H - h + 14, '5c7088') for a in range(int(x) + 6, int(x + w) - 7, 11)]
    boxm(s, 196, 100, 16, 9, 'e87858', False); steam_(s, 204, 88, 5, .5); fallsnow(s, 60, 8054); return s
@scene
def yr_eve():
    """세밑의 저녁: 켜지는 창, 노을에 얹힌 눈"""
    s = winter('ye', 8061, 58, 60, 205, 17, True); s.fill(s.rect(0, 75, W, H), hexc('8c88ac')); r = rnd(8062)
    for i, (x, w, h) in enumerate(((-4, 52, 24), (50, 40, 18), (92, 46, 27), (140, 34, 15), (238, 38, 16), (278, 48, 26), (328, 40, 19), (370, 46, 28))): bar_(s, x, H - h, x + w, H, ('7c5470', '8c6c7c', '5c6490', '746c88')[i % 4]); s.fill((s.X >= x - 1) & (s.X < x + w + 1) & (s.Y > H - h - 4) & (s.Y < H - h + .6), hexc('e4c8d4')); [(s.glowfill if r.random() < .62 else s.fill)(s.rect(a, H - h + 8, a + 6, H - h + 14), hexc('ffd890') if r.random() < .8 else hexc('3c4468'), .9) for a in range(int(x) + 6, int(x + w) - 7, 11)]
    fallsnow(s, 60, 8063); return s
@scene
def yr_night():
    """세밑의 밤: 창불과 눈, 희끗한 글씨"""
    s = winter('yn', 8071, 58, 90, 205, 17, True); s.fill(s.rect(0, 75, W, H), hexc('4c5c8c')); r = rnd(8072)
    for i, (x, w, h) in enumerate(((-4, 52, 24), (50, 40, 18), (92, 46, 27), (140, 34, 15), (238, 38, 16), (278, 48, 26), (328, 40, 19), (370, 46, 28))): bar_(s, x, H - h, x + w, H, ('343c68', '404468', '2c3860', '3c3c60')[i % 4]); s.fill((s.X >= x - 1) & (s.X < x + w + 1) & (s.Y > H - h - 4) & (s.Y < H - h + .6), hexc('b4c4e4')); [(s.glowfill if r.random() < .6 else s.fill)(s.rect(a, H - h + 8, a + 6, H - h + 14), hexc('ffd890') if r.random() < .8 else hexc('1c2448'), .9) for a in range(int(x) + 6, int(x + w) - 7, 11)]
    [lamp_(s, x, 84, 26, .5) for x in (148, 226, 330)]; fallsnow(s, 90, 8073); return s
@scene
def yr_quilt():
    """흑철방의 바닥: 이불 한 채를 가운데 놓고 둘러앉은 11명, 만두 쟁반"""
    s = forge27(8081, .80, 205, False); brazier(s, 205, 66, .85); s.lamps.append((205, 52, 190, hexc('ffa860'), .7)); kettle(s, 205, 58, .8)
    P = ((34, 82, 5.6, lambda *a: eze(*a)), (108, 76, 5.4, lambda *a: ver(*a)), (140, 75, 5.3, lambda *a: mesha(*a)), (174, 74, 5.3, lambda *a: asl(*a)), (240, 74, 5.3, lambda *a: hs(*a)), (272, 75, 5.3, lambda x_, x, y, k: yuan(x_, x, y, k, spear=False)), (304, 76, 5.4, lambda *a: goc(*a)), (380, 82, 5.6, lambda *a: eri(*a, 'none')))
    [f(s, x, y, k) for x, y, k, f in P]; quilt(s, 96, 74, 218, 18, 8083, 11, 3, 20); tae(s, 72, 102, 6.6); han(s, 342, 102, 6.9); cat(s, 206, 86, 1.5, '3a3a42', 1)
    for x, y in ((26, 96), (384, 96)): s.fill(ell(s, x, y, 24, 5), hexc('d8dce0')); s.fill(ell(s, x, y - .8, 21, 3.8), hexc('a8b0b8')); [s.fill(ell(s, x - 14 + (i % 6) * 5.6, y - 2.4 + (i // 6) * 2, 2.6, 1.7), hexc('fbf4e4')) for i in range(12)]
    return s
@scene
def yr_sew():
    """작업대: 깃발의 단을 접는 하얀 실, 받아 적은 종이, 졸고 있는 메샤"""
    s = forge27(8091, .74, 62); bar_(s, 118, 70, 380, 77, 'a87c50'); bar_(s, 124, 77, 374, 98, '6a4a34'); [qflag(s, 146 + i * 3, 56 + i * 2, 60, 14, 1, 8092 + i, .6, None, 7, 2) for i in range(3)]; bar_(s, 144, 70, 214, 72, 'e8dcc8')
    qflag(s, 236, 44, 74, 25, 1, 8096, 1.2, None, 7, 3); s.lamps.append((230, 40, 130, hexc('ffe0b0'), .6)); tae(s, 128, 102, 7.4); han(s, 334, 101, 7.8); [s.glowfill(s.line(p, 1), hexc('ffffff'), .9) for p in ([(322, 60), (310, 48), (308, 66)], [(322, 60), (290, 74), (238, 70)], [(322, 58), (280, 40), (236, 45)])]
    fig(s, 398, 101, 6.4, hair='e8c860', coat='f4f0e4', legs='58a8c0', skin='f4d4b8'); goc(s, 24, 101, 7.0); [bar_(s, 220 + i * 8, 65, 226 + i * 8, 69, 'fffdf4') for i in range(2)]; return s
@scene
def yr_gate():
    """인천공항 3층: 2달 반 만에 켜진 안내판, 유리문 이쪽의 짐과 강태하, 보관함에서 나온 린샤오"""
    s = Scene('yn', 8101); s.t = dict(s.t, amb=.86, ambc=(.99, 1.0, 1.03)); s.fill(ONE(), hexc('a8b4c0')); glass_wall(s, 0, 8, 128, 74, 4, None, 58, 8102, '6a7884', True); poly_(s, [(12, 62), (96, 56), (112, 50), (116, 56), (108, 66), (16, 68)], 'e8eef4', 1, False); bar_(s, 24, 60, 88, 61.4, 'd83c34', 1, False); fallsnow(s, 0, 1); r = rnd(8103); [s.fill(s.rect(a, b, a + 1.5, b + 1.5), hexc('ffffff'), .9, lit=False) for a, b in zip(r.uniform(2, 126, 50), r.uniform(9, 72, 50))]
    s.fill(s.rect(0, 74, W, H), hexc('8a96a4')); s.fill(s.rect(0, 74, W, H) & (s.X.astype(int) % 38 == 0), hexc('7a8694')); bar_(s, 0, 0, W, 5, '6a7682'); tube(s, 20, 110, 5, .5); bar_(s, 142, 8, 288, 46, '14181f'); [ktext(s, t, 148 + (i % 2) * 72, 9.6 + (i // 2) * 11.6, .66, 'ffc850', .85) for i, t in enumerate(('시드니', '23:40', '카이로', '23:55', '상하이', '00:10'))]; s.lamps.append((214, 28, 90, hexc('ffc860'), .22))
    bar_(s, 304, 16, W, 76, '7c8a98'); [[bar_(s, 307 + i * 21, 19 + j * 19, 326 + i * 21, 36 + j * 19, 'c0ccd6') for i in range(5)] for j in range(3)]; bar_(s, 328, 38, 347, 74, '10141c'); poly_(s, [(328, 38), (320, 36), (320, 78), (328, 74)], 'dce4ec'); [s.fill(ell(s, x, 97, 4, 1.6), hexc('24242c')) for x in (324, 333)]
    lin(s, 352, 101, 7.2); tae(s, 270, 102, 7.4); [boxm(s, x, 99, w, h, c, False) for x, w, h, c in ((170, 24, 22, '3c5c98'), (196, 18, 15, 'd83c34'), (216, 22, 19, 'e8b040'), (236, 16, 13, '6cb498'))]; [bar_(s, x, y, x + 8, y + 2, '2a2a34') for x, y in ((178, 74), (223, 77))]; bar_(s, 140, 48, 143, 78, '6a7682'); return s
@scene
def yr_corner():
    """유리문 안쪽: 깃발 귀퉁이에 한 자씩 적는 다섯 사람과 하얀 머리"""
    s = Scene('yn', 8111); s.t = dict(s.t, amb=.86, ambc=(1.0, 1.0, 1.02)); s.fill(ONE(), hexc('b4bec8')); glass_wall(s, 20, 6, 390, 58, 7, None, 46, 8112, '6a7884', True); r = rnd(8113); [s.fill(s.rect(a, b, a + 1.5, b + 1.5), hexc('ffffff'), .9, lit=False) for a, b in zip(r.uniform(22, 388, 110), r.uniform(7, 56, 110))]
    for x, y, w in ((60, 50, 70), (290, 52, 80)): poly_(s, [(x, y), (x + w, y - 3), (x + w + 10, y - 12), (x + w + 13, y - 3), (x + w - 2, y + 4), (x + 4, y + 5)], 'dce4f0', 1, False); [bar_(s, x + 8 + i * 6, y - .4, x + 10 + i * 6, y + 1, 'ffd890', 1, False) for i in range(int(w / 7))]
    s.fill(s.rect(0, 74, W, H), hexc('8a96a4')); s.fill(s.rect(0, 74, W, H) & (s.X.astype(int) % 38 == 0), hexc('7a8694')); eze(s, 88, 96, 6.8); mesha(s, 132, 95, 6.4); asl(s, 280, 96, 7.2); ver(s, 324, 95, 6.6); eri(s, 366, 96, 6.6, 'closed')
    bar_(s, 142, 76, 262, 82, 'c8ccd0'); [bar_(s, x, 82, x + 4, 99, '8a9298') for x in (150, 250)]; qflag(s, 158, 62, 88, 15, 1, 8114, .8, None, 9, 2); han(s, 204, 102, 7.4); [line_(s, [(x, 70), (x + 5, 58)], 1, '24242c') for x in (160, 240)]; [bar_(s, 66 + i * 9, 88, 73 + i * 9, 98, QC[i]) for i in range(2)]; tube(s, 60, 180, 4, .5); tube(s, 230, 350, 4, .5); return s
# ================================================================ 세밑 밤
@scene
def yr_buam():
    """부암동의 낮은 집: 툇마루의 남자, 식은 차와 단팥빵 2개, 산 밑으로 보이는 도시"""
    s = Scene('yn', 8121); s.sky(horizon=58, cloud_y=(6, 34)); s.skyline(62, 40, 8122, .55, 'b1', .04, wins=120); tower(s, 94, 9, -4, 62, .4); s.fill(s.poly([(0, 66), (60, 60), (150, 66), (220, 62), (220, H), (0, H)]), hexc('26305a')); snowf(s, 78, 8123, 'b4c4e4'); [(bar_(s, x - 1.5, y - 34, x + 1.5, y, '3a2c2a'), [line_(s, [(x, y - 20 - i * 5), (x + d * (12 - i * 3), y - 28 - i * 5)], 1, '3a2c2a') for i in range(3) for d in (-1, 1)], [s.fill(s.disc(x + d * (12 - i * 3), y - 29 - i * 5, 1.6), hexc(c)) for i, c in enumerate(('e8702c', 'eaf2f8', 'e8702c')) for d in (-1, 1)]) for x, y in ((34, 82),)]
    [bar_(s, x, 70, x + 40, 82, '6a6874') for x in (60, 104)]; [s.fill(ell(s, 64 + i * 10, 72 + (i % 2) * 5, 5, 3), hexc('84828e')) for i in range(8)]; s.fill(s.rect(58, 67, 146, 70), hexc('c8d6ee'))
    poly_(s, [(160, 26), (196, 10), (W, 10), (W, 30), (160, 30)], '3c4454'); [line_(s, [(x + 6, 10), (x, 30)], 1, '2a3040') for x in range(196, W, 8)]; poly_(s, [(166, 24), (196, 8), (W, 8), (W, 15), (260, 17), (200, 16)], 'c4d2ec'); bar_(s, 184, 30, W, 74, 'e8d8b8'); [bar_(s, x, 30, x + 4, 76, '6a4830') for x in (184, 250, 316, 382)]
    s.glowfill(s.rect(256, 36, 314, 72), hexc('ffe4a8'), .75); [bar_(s, x, 36, x + 1, 72, '8a6040') for x in range(262, 314, 9)]; [bar_(s, 256, y, 314, y + 1, '8a6040') for y in range(42, 72, 9)]; s.lamps.append((285, 54, 130, hexc('ffd890'), .65)); bar_(s, 170, 74, W, 82, '9a7048'); bar_(s, 170, 82, W, 85, '5a3e2c'); [bar_(s, x, 85, x + 5, 96, '5a3e2c') for x in (184, 290, 390)]
    hanj(s, 336, 87, 7.0); s.fill(s.rect(328.6, 40, 343.4, 64), hexc('8a6a4c')); bar_(s, 355, 72, 377, 75, 'd8dce0'); [s.fill(ell(s, x, 71, 5, 3), hexc('b8743c')) for x in (361, 371)]; bar_(s, 382, 68, 389, 75, 'f4f0e4'); tae(s, 222, 101, 7.6); fallsnow(s, 60, 8124, .9, 100); return s
@scene
def yr_phone48():
    """48층의 밤: 벽의 낡은 전화기, 줄은 잘려 있고 수화기만 들려 있다"""
    s = Scene('yn', 8131); s.t = dict(s.t, amb=.62); s.fill(ONE(), hexc('5c6480')); glass_wall(s, 150, 6, 404, 74, 5, 300, 58, 8132, '8a94ac', True); r = rnd(8133); [s.fill(s.rect(a, b, a + 1.6, b + 1.6), hexc('ffffff'), .9, lit=False) for a, b in zip(r.uniform(152, 402, 90), r.uniform(7, 72, 90))]; s.fill(s.rect(0, 74, W, H), hexc('3c4260')); s.fill(s.rect(0, 74, W, H) & (s.noise(30, 2, 2, seed=8134) > .6), hexc('4a5274'))
    bar_(s, 86, 22, 116, 60, '2a2422'); bar_(s, 88, 24, 114, 58, '3c3230'); s.fill(s.disc(101, 44, 8.6), hexc('d8c8a0')); s.fill(s.disc(101, 44, 3), hexc('3c3230')); [s.fill(s.disc(101 + 6 * np.cos(a), 44 + 6 * np.sin(a), 1.1), hexc('3c3230')) for a in np.linspace(.6, 5.6, 9)]; [bar_(s, a, 20, a + 3, 26, 'd8a840') for a in (92, 107)]
    line_(s, [(101, 60), (100, 70), (106, 76), (112, 74)], 1, 'e8e0d0'); [line_(s, [(112, 74), (115, 72 + i * 2)], 1, 'e8b040') for i in range(3)]; line_(s, [(114, 40), (124, 52), (134, 50), (146, 44)], 1, 'c8b898'); han(s, 152, 101, 8.2); line_(s, [(163, 50), (168, 36)], 5, '20222c'); line_(s, [(165, 28), (166, 40)], 3, '1a1614'); s.lamps.append((101, 40, 90, hexc('ffdc98'), .8))
    bar_(s, 262, 78, 356, 84, 'dce4f0'); bar_(s, 268, 84, 272, 99, '8a94ac'); bar_(s, 346, 84, 350, 99, '8a94ac'); [s.fill(ell(s, 292 + i * 11, 77, 3.6, 2), hexc('d8a060')) for i in range(4)]; bar_(s, 338, 70, 346, 78, 'fffdf4'); return s
def dial27(s, x, y, r, t, c, name, dead=False):
    s.fill(s.disc(x, y, r), hexc('fdfaf0' if not dead else 'c8ccd4'), lit=False); s.fill(np.abs(np.hypot(s.X - x, s.Y - y) - r) < 1.3, hexc(c), lit=False); a, b = t; [line_(s, [(x, y), (x + np.sin(q) * r * l, y - np.cos(q) * r * l)], w, '1c2434', 1, False) for q, l, w in ((2 * np.pi * a / 12, .5, 2), (2 * np.pi * b / 60, .78, 1))]; ktext(s, name, x - len(name) * 3.9, y + r + 2, .5, 'fdfdff', .7)
@scene
def yr_clocks():
    """상황실: 벽의 시계 일곱 개, 가운데 화면에는 새해가 먼저 온 항구"""
    s = Scene('yn', 8141); s.t = dict(s.t, amb=.78, ambc=(1.0, 1.0, 1.03)); s.fill(ONE(), hexc('56648a')); bar_(s, 0, 0, W, 5, '2c3654'); tube(s, 40, 130, 5, .5); tube(s, 280, 370, 5, .5)
    for i, (n, h, c) in enumerate((('시드니', (12, 0), '4cc8b8'), ('서울', (10, 0), 'fbf6ea'), ('상하이', (9, 0), '4a9ce8'), ('모스크바', (4, 0), 'c8d4e8'), ('카이로', (3, 0), 'e8b040'), ('콩고', (2, 0), 'f0ece0'), ('뉴욕', (8, 0), 'f0c040'))): bar_(s, 11 + i * 57, 5, 57 + i * 57, 35, '2c3654'); dial27(s, 34 + i * 57, 14.6, 7.6, h, c, n, i == 0)
    bar_(s, 134, 38, 276, 77, '10141f'); m = s.rect(137, 41, 273, 74); s.fill(m, s.vgrad([(41, hexc('0c1838')), (62, hexc('2c4c7c')), (74, hexc('16305c'))]), lit=False); poly_(s, [(199, 41), (211, 41), (214, 64), (196, 64)], '4cc8b8', 1, False); s.lamps.append((205, 54, 100, hexc('70e0d0'), .5)); r = rnd(8142); [poly_(s, [(a, 64), (a + h * .3, 64 - h), (a + h, 64)], 'f4f4ec', 1, False) for a, h in ((152, 8), (163, 13), (178, 15))]
    [poly_(s, [(a, b), (a + 4, b - 1), (a + 3, b + 3)], 'f4f8ff', .9, False) for a, b in zip(r.uniform(139, 269, 34), r.uniform(42, 71, 34))]; bar_(s, 222, 46, 270, 61, '10141f', .85, False); ktext(s, '00:00', 226, 45.6, .98, 'ff7a5c', 1.0); s.fill(s.rect(0, 80, W, H), hexc('3a4668')); bar_(s, 84, 80, 330, 85, 'a8906c'); bar_(s, 90, 85, 324, 100, '6a563c'); [bar_(s, x, 72, x + 22, 80, '20283c') or s.glowfill(s.rect(x + 1, 73, x + 21, 79), hexc('6cb498'), .5) for x in (150, 238)]
    fig(s, 30, 101, 6.0, **YUNS); tae(s, 106, 102, 6.4); han(s, 306, 102, 6.7); hs(s, 346, 101, 6.0); baek(s, 384, 101, 6.2); return s
@scene
def yr_harbour():
    """시드니 항구: 오페라하우스 앞의 깃대와 신호 깃발 셋, 규칙집을 든 손"""
    s = Scene('yn', 8151); s.sky(horizon=60, cloud_y=(8, 36)); s.lamps.append((290, 30, 220, hexc('70e0d0'), .4)); r = rnd(8152); s.skyline(62, 40, 8153, .5, 'b1', .04, wins=60, x0=250); s.sea(62); poly_(s, [(320, -2), (346, -2), (350, 62), (316, 62)], '4cc8b8', 1, False); [bar_(s, 318, y, 349, y + 1, '2c9c94', .7, False) for y in range(4, 60, 7)]
    line_(s, [(0, 46), (30, 30), (70, 22), (110, 30), (140, 46)], 3, '3c4a78'); line_(s, [(0, 48), (140, 48)], 2, '3c4a78'); [line_(s, [(x, 48), (x, 24 + abs(x - 70) * .22)], 1, '3c4a78') for x in range(10, 134, 12)]; [poly_(s, [(x, 66), (x + h * .32, 66 - h), (x + h * 1.0, 66)], 'f0f2f4') for x, h in ((168, 16), (184, 24), (204, 32), (236, 20), (254, 13))]; bar_(s, 160, 65, 274, 69, 'b8a898')
    s.fill(s.rect(0, 78, W, H), hexc('6c7494')); s.fill(s.rect(0, 78, W, H) & (s.X.astype(int) % 30 == 0), hexc('565e80')); bar_(s, 106, 4, 109, 92, 'f0ece0'); line_(s, [(108, 6), (170, 70)], 1, 'd8ccb0')
    y = 6; m = s.rect(110, y, 150, y + 22); s.fill(m, hexc('f0c03c'), lit=False); s.fill(s.rect(110, y, 130, y + 11) | s.rect(130, y + 11, 150, y + 22), hexc('2c4c9c'), lit=False)
    y = 31; s.fill(s.rect(110, y, 150, y + 22), hexc('2c4c9c'), lit=False); s.fill(s.poly([(130 + np.sin(i * np.pi / 5) * (9 if i % 2 == 0 else 3.8), y + 11 - np.cos(i * np.pi / 5) * (9 if i % 2 == 0 else 3.8)) for i in range(10)]), hexc('ffffff'), lit=False)
    y = 56; poly_(s, [(110, y), (150, y), (140, y + 11), (150, y + 22), (110, y + 22)], 'd83c34', 1, False); oliv(s, 60, 101, 7.6); bar_(s, 72, 66, 86, 78, '2c5c50'); asl(s, 220, 101, 7.4); [poly_(s, [(a, b), (a + 5, b - 1), (a + 4, b + 4)], 'f4f8ff', .9, False) for a, b in zip(r.uniform(0, W, 60), r.uniform(0, 84, 60)) if not (40 < a < 84 or 190 < a < 250 or 104 < a < 152)]; return s
@scene
def yr_jongno():
    """빈 종로: 반쯤 내려온 새해맞이 현수막, 군밤 수레, 풍선, 눈 덮인 종각"""
    s = jongno('yn', 8161, 72, wins=70); belfry(s, 205, 76, .82); bar_(s, 292, 60, 372, 74, '3a4468'); bar_(s, 288, 57, 376, 61, '9aa8cc'); line_(s, [(294, 60), (294, 22)], 2, '8a94b0'); line_(s, [(370, 60), (370, 22)], 2, '8a94b0'); poly_(s, [(294, 24), (370, 34), (368, 52), (295, 40)], 'c83c38'); ktext(s, '새해맞이', 304, 27, .84, 'fff4dc', .3, 1, 1, False, 0.0); ktext(s, '타종', 340, 41, .6, 'ffe08a', .3) if False else None
    bar_(s, 60, 80, 96, 92, 'a8703c'); poly_(s, [(54, 70), (102, 70), (96, 62), (60, 62)], 'd83c34'); [bar_(s, x, 70, x + 1.4, 82, '6a5a48') for x in (58, 97)]; [s.fill(s.disc(x, 94, 4), hexc('2a2a34')) for x in (67, 89)]; s.glowfill(ell(s, 78, 79, 13, 2), hexc('ff9a48'), .8); s.lamps.append((78, 76, 60, hexc('ffa860'), .7)); steam_(s, 82, 72, 5, .4)
    r = rnd(8162); [poly_(s, [(x, y), (x + 10, y - 1), (x + 12, y + 2), (x + 1, y + 3)], 'd8dce4', .9) for x, y in zip(r.uniform(6, 400, 26), r.uniform(80, 99, 26))]; [balloon(s, x, y, c, 16) for x, y, c in ((112, 80, 'd83c34'), (206, 86, 'e8b040'), (356, 82, '6cb498'))]; tae(s, 140, 102, 7.0); han(s, 268, 102, 7.3); lamp_(s, 24, 46, 60, .5); lamp_(s, 390, 46, 60, .5); fallsnow(s, 130, 8163); return s
@scene
def yr_bell2():
    """종루 밑의 계단: 명단을 무릎에 둔 해성, 리본을 고쳐 매는 유안, 통나무의 쇠고리를 조이는 고철웅"""
    s = Scene('yn', 8171); s.t = dict(s.t, amb=.76); s.sky(horizon=58, cloud_y=(4, 30)); s.skyline(62, 44, 8172, .5, 'b1', .04, wins=60); snowf(s, 70, 8173, 'b8c6e0'); X = 205
    bar_(s, 70, 0, 340, 9, '3c7a68'); bar_(s, 70, 9, 340, 11, 'e8b040'); [bar_(s, x, 0, x + 10, 6, 'd84c3c') for x in range(74, 336, 22)]; [bar_(s, x, 10, x + 12, 64, 'a8382c') for x in (74, 142, 256, 324)]; [bar_(s, x + 8, 10, x + 12, 64, '80281f') for x in (74, 142, 256, 324)]; bell(s, X, 54, 1.25); log(s, 246, 330, 42, 1.2)
    for i in range(4): bar_(s, 60 - i * 9, 62 + i * 8, 350 + i * 9, 71 + i * 8, ('b4b0a8', 'a4a098', 'a4a098', '949088')[i]); s.fill(s.rect(60 - i * 9, 62 + i * 8, 350 + i * 9, 63.4 + i * 8) & (s.noise(12, 4, 2, seed=8174 + i) > .36), hexc('e4ecf8'))
    hs(s, 176, 93, 6.4); s.fill(s.rect(163, 82, 190, 99), hexc('949088'), .0); poly_(s, [(166, 62), (186, 61), (188, 71), (168, 72)], 'fffdf4'); [line_(s, [(169, 64.4 + i * 2.2), (185, 63.6 + i * 2.2)], 1, '6a7a94') for i in range(3)]; yuan(s, 106, 101, 7.0); goc(s, 296, 70, 5.6); tae(s, 226, 101, 7.0); [lamp_(s, x, 18, 60, .5) for x in (112, 300)]; fallsnow(s, 80, 8175, .9); return s
@scene
def yr_roof():
    """종루 지붕 위: 눈밭에 앉은 하얀 머리, 거꾸로 세운 네 깃발, 멀리 옥상마다 엎드린 등불"""
    s = Scene('yn', 8181); s.sky(horizon=64, cloud_y=(4, 34)); s.skyline(68, 46, 8182, .5, 'b1', .06, wins=120); tower(s, 330, 14, -4, 66, .4); r = rnd(8183)
    for x, y, w in ((0, 60, 48), (62, 66, 40), (268, 68, 44), (362, 60, 50)): bar_(s, x, y, x + w, 100, '2c3860'); bar_(s, x - 1, y - 2, x + w + 1, y + 1, 'b4c4e4'); [bar_(s, x + 6 + i * 10, y + 7, x + 11 + i * 10, y + 13, '1c2448' if r.random() < .6 else 'ffd890') for i in range(int(w / 11))]; s.glowfill(s.disc(x + w / 2, y - 5, 1.6), hexc(QC[int(r.integers(2))]), 1.0)
    poly_(s, [(96, H), (140, 84), (276, 84), (318, H)], '3c4654'); [line_(s, [(150 + i * 9, 84), (128 + i * 12, H)], 1, '2c3440') for i in range(14)]; poly_(s, [(92, H), (138, 80), (280, 80), (322, H), (290, 92), (240, 88), (180, 91), (130, 90)], 'dce6f8'); bar_(s, 136, 76, 282, 82, 'f0f6ff')
    [line_(s, [(x, 82), (x + d, 26)], 2, '8a6a48') or poly_(s, [(x + d, 26), (x + d + 28, 29), (x + d + 25, 44), (x + d + .5, 41)], c, 1, False) for x, d, c in ((158, -5, 'e84038'), (178, -2, '3c74d8'), (232, 2, 'f8c83c'), (252, 5, 'fbfbff'))]; han(s, 206, 86, 7.8); fallsnow(s, 120, 8184); return s
# ================================================================ 0시
@scene
def yr_zero():
    """0시: 종각역 입구에서 소리 없이 솟는 하얀 깃털과 두 개의 눈"""
    s = jongno('yn', 8191, 74, wins=20); s.t = dict(s.t, amb=.66); grid(s, 58, 17, .28, 'c8d0ec'); belfry(s, 74, 80, .62); X = 262
    d = np.hypot((s.X - X) / 1.25, s.Y - 78); s.fill((d < 62) & (s.Y < 84), hexc('c8d4ec')); m = (d < 58 + s.noise(7, 7, 2, seed=8192) * 9) & (s.Y < 86); s.fill(m, hexc('eef2fc')); s.fill(m & (s.noise(9, 4, 2, seed=8193) > .6), hexc('ccd8ee')); s.fill(m & (s.noise(5, 3, 2, seed=8194) > .74), hexc('ffffff')); r = rnd(8195)
    for a in np.linspace(3.3, 6.1, 22): L = r.uniform(12, 24); feather(s, X + 62 * 1.25 * np.cos(a), 78 + 60 * np.sin(a), L, a + r.uniform(-.3, .3))
    for x in (X - 26, X + 26): s.fill(s.disc(x, 48, 15), hexc('dce4f4')); s.glowfill(s.disc(x, 48, 10), hexc('ffd048'), 1.0); s.fill(s.disc(x, 48, 5.6), hexc('0a0c18'), lit=False); s.fill(s.disc(x - 2, 46, 1.5), hexc('ffffff'), lit=False); s.lamps.append((x, 48, 60, hexc('ffd878'), .5))
    poly_(s, [(X - 5, 58), (X + 5, 58), (X, 70)], '5a6078'); bar_(s, 176, 84, 350, 90, '7c88a8'); bar_(s, 180, 88, 346, 102, '1a2040'); [bar_(s, x, 74, x + 3, 88, '8a94b0') for x in (178, 346)]; bar_(s, 126, 60, 164, 72, '2c5c50'); ktext(s, '종각역', 128, 60.4, .74, 'ffffff', .4); bar_(s, 143, 72, 146, 96, '8a94b0'); [feather(s, a, b, r.uniform(5, 10), r.uniform(0, 3.1)) for a, b in zip(r.uniform(0, W, 34), r.uniform(4, 98, 34))]; tae(s, 100, 102, 5.4); return s
def owl27(s, x, y, k=1.0, seed=1, spread=True, eyes=True):
    """소리를 먹는 새: 켜켜이 쌓인 하얀 솜깃"""
    r = rnd(seed)
    if spread:
        for d in (-1, 1):
            for j in range(4):
                for i in range(9): a = (.10 + i * .085 + j * .10); L = (92 - j * 17 - i * 2.0) * k; xx, yy = x + d * (22 + i * 1.5) * k, y - (46 - j * 5) * k; ex, ey = xx + d * np.cos(a) * L, yy - 12 * k + np.sin(a) * L * .72; line_(s, [(xx, yy), ((xx + ex) / 2, (yy + ey) / 2 - 7 * k), (ex, ey)], max(2, 6 * k), ('c4d0ea', 'd4def2', 'e6ecf8', 'f8faff')[j])
    m = ((s.X - x) / (30 * k)) ** 2 + ((s.Y - y + 34 * k) / (36 * k)) ** 2 < 1; s.fill(m, hexc('f0f4fc')); s.fill(m & (((s.Y - y) + np.abs(np.sin((s.X - x) / (4.2 * k))) * 4 * k) % (7 * k) < 1.5 * k), hexc('c4d0e8')); h = ((s.X - x) / (25 * k)) ** 2 + ((s.Y - y + 72 * k) / (18 * k)) ** 2 < 1; s.fill(h, hexc('fafcff'))
    if eyes:
        for d in (-1, 1): s.fill(s.disc(x + d * 10 * k, y - 72 * k, 9 * k), hexc('dce4f4')); s.glowfill(s.disc(x + d * 10 * k, y - 72 * k, 5.8 * k), hexc('ffd048'), 1.0); s.fill(s.disc(x + d * 10 * k, y - 72 * k, 3.2 * k), hexc('0a0c18'), lit=False)
    poly_(s, [(x - 2.6 * k, y - 67 * k), (x + 2.6 * k, y - 67 * k), (x, y - 60 * k)], '5a6078')
@scene
def yr_mute():
    """묵음의 종로: 4차선을 덮는 하얀 새, 지붕의 깃발 넷, 종 줄을 잡은 사람들"""
    s = jongno('yn', 8201, 76, wins=10); s.t = dict(s.t, amb=.68); grid(s, 58, 17, .24, 'c8d0ec'); owl27(s, 278, 92, 1.02, 8202); belfry(s, 74, 86, .92)
    [line_(s, [(x, 34), (x + d, 6)], 1, 'a88860') or poly_(s, [(x + d, 6), (x + d + 13, 7.4), (x + d + 12, 15), (x + d, 13.6)], c, 1, False) for x, d, c in ((44, -2, 'e84038'), (58, -1, '3c74d8'), (84, 1, 'f8c83c'), (98, 2, 'fbfbff'))]; han(s, 72, 36, 2.9); log(s, 96, 136, 66, .9); crowd(s, [(104 + i * 8.5, 88 + (i % 2) * 3, 3.0) for i in range(8)], seed=8203); tae(s, 176, 101, 5.6); r = rnd(8204); [feather(s, a, b, r.uniform(5, 9), r.uniform(0, 3.1)) for a, b in zip(r.uniform(0, W, 30), r.uniform(20, 98, 30))]; return s
@scene
def yr_street():
    """소리가 돌아온 종로: 무릎까지 덮은 깃털, 모자를 던지는 사람들, 원고지가 된 하늘"""
    s = jongno('ymn', 8211, 72, wins=80); grid(s, 60, 17, .55, 'f4c8b8'); belfry(s, 205, 78, .92); bar_(s, 0, 80, W, H, 'e8eef8'); s.fill((s.Y > 76) & (s.noise(9, 4, 2, seed=8212) > .5), hexc('ffffff')); s.fill((s.Y > 80) & (s.noise(12, 3, 2, seed=8213) > .62), hexc('c8d4ea')); qflag(s, 210, 6, 34, 18, 1, 8214, 2, 14)
    r = rnd(8216); [feather(s, a, b, r.uniform(5, 10), r.uniform(0, 3.1)) for a, b in zip(r.uniform(0, W, 48), r.uniform(4, 74, 48))]; [poly_(s, [(x, y), (x + 8, y - 1), (x + 7, y + 3), (x + 1, y + 4)], c) for x, y, c in ((60, 40, 'd83c34'), (112, 30, '3c5c98'), (318, 36, 'e8b040'), (360, 28, '6cb498'))];
    crowd(s, [(x, 92 + (i % 3) * 3, 5.0) for i, x in enumerate((12, 38, 62, 88, 300, 326, 350, 376, 400))], seed=8215); hs(s, 126, 100, 6.4, arm='up'); yuan(s, 268, 100, 6.4); han(s, 224, 102, 7.4); tae(s, 180, 102, 7.2); s.fill((s.Y > 93 + s.noise(7, 9, 2, seed=8217) * 6), hexc('f4f8ff')); return s
@scene
def yr_desk():
    """상황실의 전화: 네 줄로 울리는 수화기, 일곱 도시의 지도, 새벽 창밖의 원고지"""
    s = Scene('ymn', 8221); s.t = dict(s.t, amb=.76, ambc=(1.03, 1.0, .98)); s.fill(ONE(), hexc('5c688c')); bar_(s, 0, 0, W, 5, '2c3654'); bar_(s, 290, 10, 398, 62, '2c3654'); s.fill(s.rect(294, 14, 394, 58), s.vgrad([(14, hexc('6c70a0')), (58, hexc('f0a890'))]), lit=False); q = s.rect(294, 14, 394, 58); s.fill(q & (((s.X.astype(int) - 294) % 12 == 0) | ((s.Y.astype(int) - 14) % 12 == 0)), hexc('ffe8d8'), .7, lit=False); poly_(s, [(338, 14), (347, 14), (348, 58), (337, 58)], 'fdfdff', 1, False); bar_(s, 343, 10, 345, 62, '2c3654')
    bar_(s, 22, 9, 268, 64, '1c2744'); m = s.rect(25, 12, 265, 61); s.fill(m, hexc('28406c'), lit=False)
    for pts in ([(38, 20), (76, 16), (92, 24), (78, 36), (64, 34), (46, 28)], [(74, 38), (90, 40), (92, 50), (82, 58), (76, 48)], [(118, 22), (142, 18), (148, 28), (130, 30)], [(120, 32), (146, 32), (152, 44), (140, 56), (128, 46)], [(148, 18), (212, 15), (222, 26), (204, 36), (180, 42), (156, 30)], [(206, 46), (228, 45), (230, 55), (210, 56)]): poly_(s, pts, '5a88a8', 1, False)
    P = [(226, 53, 'e8b040'), (210, 28, 'fbfbff'), (200, 33, '3c8cd8'), (150, 21, 'd83c34'), (143, 35, 'e8b040'), (138, 45, 'fbf6ea'), (78, 28, 'f0c83c')]; [line_(s, [P[i][:2], P[i + 1][:2]], 1, 'ffffff', .8, False) for i in range(6)]; [(s.glowfill(s.disc(x, y, 2.6), hexc(c), 1.0), poly_(s, [(x, y - 3), (x, y - 11), (x + 9, y - 9), (x, y - 6)], c, 1, False)) for x, y, c in P]
    s.fill(s.rect(0, 80, W, H), hexc('3a4668')); bar_(s, 70, 72, 346, 78, 'a8906c'); bar_(s, 76, 78, 340, 95, '6a563c')
    for x, c in ((102, 'd83c34'), (138, 'e8b040'), (174, '3c5c98'), (210, '6cb498')): bar_(s, x - 10, 65, x + 10, 72, c); line_(s, [(x - 11, 63), (x + 11, 63)], 3, tuple(hexc(c) * .8)); [bar_(s, x + a, 61, x + a + 4, 66, tuple(hexc(c) * .8)) for a in (-12, 8)]; [line_(s, [(x + a, 57), (x + a * 1.5, 52)], 1, 'fff0c0', .9, False) for a in (-7, 0, 7)]
    tae(s, 250, 102, 7.4); han(s, 290, 102, 7.7); fig(s, 40, 101, 6.8, **YUNS); som(s, 376, 101, 6.6); return s
# ================================================================ 새해
@scene
def yr_dawn():
    """방벽의 새해 아침: 원고지 하늘에 뜨는 해, 강물의 격자, 솥 둘과 국자"""
    s = Scene('ym', 8231); s.sky(horizon=56, cloud_y=(8, 30)); s.glowfill(s.disc(118, 50, 11), hexc('fff0b8'), 1.0); s.lamps.append((118, 48, 240, hexc('ffd890'), .5)); grid(s, 56, 17, .62); s.skyline(58, 40, 8232, .55, 'b1', .04); tower(s, 262, 14, -4, 58, .3); river(s, 58, 74, .7); [line_(s, [(x, 58), (205 + (x - 205) * 1.6, 74)], 1, 'e89878', .7) for x in range(20, W, 24)]; [bar_(s, 0, y, W, y + .9, 'e89878', .6) for y in (62, 68)]
    bar_(s, 0, 72, W, 80, 'b8b4b0'); bar_(s, 0, 72, W, 74, 'f8f4ec'); s.fill(s.rect(0, 80, W, H), hexc('d8d4d4')); snowf(s, 88, 8233, 'f4f0ea'); [[sack(s, x + (j % 2) * 9, 84 - j * 7, 24, 9, ('c8b48c', 'b8a47c')[(i + j) % 2], 8234 + i) for i, x in enumerate(range(20 + j * 4, 110 - j * 4, 19))] for j in range(2)]
    for x in (178, 222): s.fill(ell(s, x, 86, 17, 9), hexc('3a3a40')); s.fill(ell(s, x, 79, 17, 3.6), hexc('5a5a62')); s.fill(ell(s, x, 79, 14, 2.6), hexc('fbf6ea')); [s.fill(ell(s, x - 6 + i * 6, 79, 2, 1), hexc(('ffe070', 'ffffff', '6cb06c')[i])) for i in range(3)]; s.glowfill(ell(s, x, 95, 11, 2.2), hexc('ff8a3a'), .8); steam_(s, x, 74, 6, .5)
    s.lamps.append((200, 90, 80, hexc('ffa860'), .5)); hgs(s, 264, 99, 7.0, arm='up'); tae(s, 142, 102, 7.4); hs(s, 306, 99, 6.4); yuan(s, 334, 100, 6.4, spear=False); baek(s, 366, 101, 7.0); crowd(s, [(392, 98, 5.4), (408, 99, 5.4)], seed=8236); return s
@scene
def yr_mast():
    """남산 송신소의 한낮: 하얀 봉투 떼가 철탑을 감고 돈다, 파란 깃대 하나"""
    s = Scene('ym', 8241); s.t = dict(s.t, sky=[(0, 'dce8ec'), (44, 'ece8d8'), (72, 'f8e8c8'), (90, 'fbe4bc')]); s.sky(horizon=62, cloud_y=(8, 30)); grid(s, 62, 17, .5); s.skyline(66, 30, 8242, .5, 'b1', .04); poly_(s, [(0, 88), (90, 76), (205, 70), (320, 76), (W, 86), (W, H), (0, H)], 'e8ecf0'); s.fill((s.Y > 72) & (s.noise(9, 6, 2, seed=8243) > .62), hexc('a8b4b8'), .7); [(bar_(s, x - 1, y - 12, x + 1, y, '4a3c34'), poly_(s, [(x - 9, y - 8), (x + 9, y - 8), (x, y - 27)], '4a7a68'), poly_(s, [(x - 7, y - 13), (x + 6, y - 14), (x, y - 27)], 'f0f6f8')) for x, y in ((24, 92), (54, 86), (352, 86), (386, 92))]
    X = 214; mast(s, X, 92, -6, 40, False, 8244); r = rnd(8245)
    for i in range(170): t = r.uniform(0, 6.28); y = r.uniform(-4, 66); R = (22 + abs(np.sin(y / 11.0)) * 34) * r.uniform(.7, 1.15); x = X + np.cos(t) * R; w = r.uniform(5, 9); q = r.uniform(-1.6, 1.6); m = poly_(s, [(x, y), (x + w, y + q), (x + w - .6, y + q + w * .62), (x - .6, y + w * .62)], ('ffffff', 'f0f2f8', 'fbf8f0')[i % 3]); w > 6.5 and line_(s, [(x, y), (x + w * .5, y + w * .36 + q * .5), (x + w, y + q)], 1, 'b8c0d0')
    for y in (18, 36): bar_(s, X - 32, y, X + 32, y + 2, 'e0e4e8')
    tae(s, 140, 102, 7.4); han(s, 292, 102, 7.7); line_(s, [(150, 60), (170, 32)], 2, 'a88860'); poly_(s, [(170, 32), (190, 28), (188, 42), (166, 44)], '3c74d8', 1, False); return s
@scene
def yr_hall():
    """뉴욕 총회장: 의자 600개, 연단의 은테 안경과 유리 단추, 화면 귀퉁이의 두 사람"""
    s = Scene('yn', 8251); s.t = dict(s.t, amb=.76, ambc=(1.04, 1.0, .95)); s.fill(ONE(), hexc('4c4a68')); [bar_(s, x, 0, x + 12, 70, '56547a') for x in range(6, W, 34)]; bar_(s, 0, 0, W, 6, '2c2a44'); bar_(s, 96, 8, 314, 54, '10121e'); s.fill(s.rect(100, 12, 310, 50), s.vgrad([(12, hexc('1c3054')), (50, hexc('3c5c8c'))]), lit=False)
    s.fill(np.abs(np.hypot((s.X - 190), s.Y - 31) - 13) < 1.2, hexc('a8d0f0'), lit=False); [s.fill((np.abs(np.hypot((s.X - 190) / q, s.Y - 31) - 13) < 1.0 / max(q, .4)) & s.rect(176, 17, 204, 45), hexc('a8d0f0'), .8, lit=False) for q in (.5,)]; bar_(s, 177, 30.4, 203, 31.4, 'a8d0f0', 1, False); [star5(s, 190 + 21 * np.cos(a), 31 + 16 * np.sin(a), 2.2, 'e8b040', .8) for a in np.linspace(0, 6.28, 7, endpoint=False)]
    bar_(s, 262, 24, 308, 48, 'f4e4c4', 1, False); q = s.rect(262, 24, 308, 48); s.fill(q & ((s.X.astype(int) % 9 == 0) | (s.Y.astype(int) % 9 == 0)), hexc('e8a088'), .8, lit=False); fig(s, 276, 50, 2.4, **TAE); fig(s, 292, 50, 2.5, **HAN); bar_(s, 262, 48, 308, 50, '10121e', 1, False); s.lamps.append((205, 30, 170, hexc('a8c8f0'), .4))
    bar_(s, 120, 66, 290, 74, '8a6c4c'); bar_(s, 116, 63, 294, 67, 'b89468'); fig(s, 160, 74, 5.8, hair='a8acb4', coat='34384c', legs='24283a', skin='ecd0b8'); bar_(s, 154, 25, 166, 26.4, 'f0f4f8'); [s.glowfill(s.disc(160, y, 1.0), hexc('d8f0ff'), .8) for y in (41, 45.6, 50)]; bar_(s, 142, 52, 178, 74, '6a4c34'); bar_(s, 139, 50, 181, 53, '9a7450'); [bar_(s, x, 14, x + 2.6, 62, c) for x, c in ((70, 'd8b050'), (338, 'd8b050'))]; [poly_(s, [(x, 16), (x + 22, 19), (x + 20, 34), (x, 32)], c) for x, c in ((72, '3c5c98'), (340, 'd83c34'))]
    r = rnd(8252)
    for j, y in enumerate((78, 86, 95)):
        for x in np.arange(6 + (j % 2) * 7, W, 14 + j): bar_(s, x - 4.4, y, x + 4.4, y + 9, '7c2c3c' if j < 3 else '6a2430'); s.fill(s.disc(x, y - 2, 2.6 + j * .3), hexc(('2a2424', '6a5040', 'b8a088', '3a3030', '8a4a30', 'c8c4c0')[int(r.integers(6))]))
    ver(s, 386, 100, 7.0); fig(s, 26, 100, 7.2, hair='c89a4a', coat='3a5c8c', legs='2a3044', skin='ecc8a8'); return s
@scene
def yr_seven():
    """지구를 한 바퀴 돈 이불: 일곱 도시의 깃발 일곱 장이 하얀 실로 이어진다"""
    s = Scene('ym', 8261); s.sky(horizon=84, clouds=False); s.fill(ONE(), s.vgrad([(0, hexc('fbf0d4')), (102, hexc('fcd8a0'))]), lit=False); grid(s, 92, 17, .55); r = rnd(8262); TC = ('4cc8b8', 'f8faff', '4a9ce8', 'c8d4e8', 'f0e4c4', 'f0f0ec', 'f0c040'); NM = ('시드니', '서울', '상하이', '모스크바', '카이로', '콩고', '뉴욕'); pts = []
    s.fill(s.Y > 96 - 14 * np.sin(np.pi * s.X / W), hexc('f4f6f8')); s.fill((s.Y > 96 - 14 * np.sin(np.pi * s.X / W)) & (s.noise(18, 4, 2, seed=8263) > .6), hexc('d8e4ec'))
    for i in range(7):
        x = 30 + i * 58; y = 96 - 14 * np.sin(np.pi * x / W); m = poly_(s, [(x - 7, y + 1), (x - 5.4, -2), (x + 5.4, -2), (x + 7, y + 1)], TC[i], 1, False); s.fill(m & (s.X > x + 2), hexc(TC[i]) * .82, lit=False); s.fill(m & (s.Y.astype(int) % 8 == 0), hexc(TC[i]) * .7, .6, lit=False); fy = 30 + (i % 2) * 5; qflag(s, x + 6, fy, 34, 23, 1, 8264 + i * 3, 2.4, None, 5, 3); pts.append((x + 6, fy)); bar_(s, x + 4, fy - 4, x + 6.4, fy + 26, '8a6a48')
        n = NM[i]; z = len(n) * 6.0; bar_(s, x + 1 - z, y - 15, x + 1 + z, y - 2, '2c3654', .9); ktext(s, n, x + 1.6 - len(n) * 5.8, y - 14.4, .74, 'ffffff')
    for i in range(6): a, b = pts[i], pts[i + 1]; line_(s, [(a[0] + 33, a[1] + 1), ((a[0] + b[0]) / 2 + 17, max(a[1], b[1]) - 9), (b[0], b[1])], 1, 'ffffff', 1, False)
    line_(s, [(0, 24), (pts[0][0], pts[0][1])], 1, 'ffffff', 1, False); line_(s, [(pts[6][0] + 33, pts[6][1]), (W, 24)], 1, 'ffffff', 1, False); return s
@scene
def yr_door():
    """흑철방의 저녁: 비어 있는 작업대, 의자에 세워 둔 화면 넷, 열린 문밖으로 내려오는 하얀 종이"""
    s = forge27(8271, .74, 96, True, False); bar_(s, 262, 4, 392, 78, '3a2a20'); m = s.rect(267, 8, 387, 78); s.fill(m, s.vgrad([(8, hexc('6c6c98')), (60, hexc('e8a898')), (78, hexc('f0c8a8'))]), lit=False); s.fill(m & (((s.X.astype(int) - 267) % 15 == 0) | ((s.Y.astype(int) - 8) % 15 == 0)) & (s.Y < 62), hexc('ffe0d0'), .7, lit=False); poly_(s, [(334, 24), (346, 24), (348, 68), (332, 68)], 'fafcff', 1, False); r = rnd(8272); [s.fill(s.rect(x, 68 - h, x + 9, 72) & m, hexc('4c4c74'), lit=False) for x, h in zip(range(267, 387, 9), r.uniform(3, 11, 14))]; s.fill(s.rect(267, 70, 387, 78), hexc('dce4f4'), lit=False)
    poly_(s, [(292, 14), (372, 10), (384, 19), (300, 24)], 'ffffff', 1, False); poly_(s, [(292, 14), (300, 24), (384, 19), (383, 21), (300, 26)], 'c8d0e4', 1, False); s.lamps.append((330, 26, 130, hexc('f8f0ff'), .5)); bar_(s, 128, 66, 246, 72, 'a87c50'); bar_(s, 134, 72, 138, 96, '6a4a34'); bar_(s, 236, 72, 240, 96, '6a4a34'); bar_(s, 150, 64.6, 222, 66, 'c8a070')
    for i, (x, c) in enumerate(((20, 'f0b040'), (52, '8a94a0'), (140, 'f4d890'), (182, '6cb498'))): stool27(s, x, 100, c, tilt=(6 if i == 0 else 0))
    hs(s, 222, 101, 7.0); yuan(s, 262, 101, 6.8, spear=False); tae(s, 306, 102, 7.4); han(s, 346, 102, 7.7); cat(s, 396, 99, 1.5, '3a3a42', -1); return s
def stool27(s, x, y, c, tilt=0): bar_(s, x - 8, y - 14, x + 8, y - 11, '8a6240'); [bar_(s, x + a, y - 11, x + a + 2, y, '5a3e2a') for a in (-7, 5)]; poly_(s, [(x - 9 + tilt, y - 28), (x + 9 + tilt, y - 28 + tilt * .4), (x + 9, y - 14), (x - 9, y - 14)], '14161f'); s.glowfill(s.poly([(x - 7.6 + tilt, y - 26.6), (x + 7.6 + tilt, y - 26.6 + tilt * .4), (x + 7.6, y - 15.4), (x - 7.6, y - 15.4)]), hexc(c), .8); s.fill(s.disc(x + tilt * .5, y - 20, 2.6), hexc('5a4038'), lit=False); s.lamps.append((x, y - 20, 26, hexc(c), .3))
# ================================================================ 세밑의 일상
@scene
def yr_mill():
    """망원시장 방앗간: 김을 내며 밀려 나오는 가래떡, 시장 밖까지 선 줄"""
    s = Scene('yd', 8281); s.t = dict(s.t, amb=.88, ambc=(1.04, 1.0, .95)); s.fill(ONE(), hexc('d8c8b0')); [bar_(s, 0, y, W, y + 1, 'c4b298') for y in range(6, 74, 11)]; [bar_(s, x, 0, x + 1, 74, 'c4b298') for x in range(0, W, 15)]; s.fill(s.rect(0, 76, W, H), hexc('a09c98')); s.fill(s.rect(0, 76, W, H) & (s.noise(26, 3, 2, seed=8282) > .55), hexc('b4b4b4')); bar_(s, 20, 5, 170, 19, 'd83c34'); ktext(s, '떡 방앗간', 63, 4.6, .9, 'fff8e8', .3)
    bar_(s, 44, 40, 96, 92, '4a8a70'); bar_(s, 48, 44, 92, 62, '6cb498'); poly_(s, [(46, 26), (94, 26), (84, 40), (56, 40)], 'c4ccd0'); s.fill(ell(s, 70, 26, 24, 4), hexc('fbf8f0')); s.fill(s.disc(70, 70, 8), hexc('c4ccd0')); s.fill(s.disc(70, 70, 4), hexc('6a7278')); bar_(s, 96, 62, 112, 72, 'c4ccd0'); [line_(s, [(110, 64 + i * 3.4), (150, 66 + i * 3.4), (188, 80 + i * 3)], 3, 'fffdf6') for i in range(3)]; s.fill(ell(s, 186, 88, 30, 9), hexc('c86a4a')); s.fill(ell(s, 186, 85, 27, 6), hexc('dce8f0')); [line_(s, [(166 + i * 4, 83 + (i % 3) * 2), (196 + i * 2, 86 - (i % 2) * 2)], 2, 'fffdf6') for i in range(5)]; [steam_(s, x, 56, 7, .5) for x in (128, 176)]
    tae(s, 136, 102, 7.2); bar_(s, 129, 64, 143, 88, 'fbf6ea'); fig(s, 24, 100, 6.4, hair='c8c4c0', coat='c86a8a', legs='6a5a78'); bar_(s, 246, 0, 252, 78, '8a7a68'); s.fill(s.rect(252, 0, W, 72), hexc('dcebf2'), lit=False); [bar_(s, x, 30, x + 32, 72, c) for x, c in ((254, 'c8a888'), (292, '9ab0c4'), (330, 'c8847a'), (368, 'b8b0a0'))]; [poly_(s, [(x, 30), (x + 32, 30), (x + 34, 40), (x - 2, 40)], c) for x, c in ((254, '6cb498'), (292, 'd83c34'), (330, '3c5c98'), (368, 'e8b040'))]; snowf(s, 72, 8283, 'eaf2f8', 1, 252)
    crowd(s, [(268 + i * 17, 96 + (i % 2) * 2, 5.4) for i in range(9)], seed=8284); [s.fill(s.rect(a, b, a + 1.6, b + 1.6), hexc('ffffff'), .95, lit=False) for a, b in zip(rnd(8285).uniform(254, W, 60), rnd(8286).uniform(0, 90, 60))]; return s
@scene
def yr_bellday():
    """낮의 보신각: 새 밧줄을 거는 사람, 안전 띠, 종각역 입구"""
    s = jongno('yd', 8291, 72, wins=0); belfry(s, 205, 80, 1.0); log(s, 224, 300, 58, 1.0); [line_(s, [(a, 32), (a, 58)], 1, 'e8c878') for a in (238, 262, 286)]; bar_(s, 322, 72, 384, 77, '7c88a8'); bar_(s, 326, 77, 380, 92, '2a3454'); [bar_(s, 326, 79 + i * 4, 380, 80 + i * 4, '6a7898') for i in range(3)]; bar_(s, 338, 52, 376, 63, '2c5c50'); ktext(s, '종각역', 341, 52.4, .72, 'ffffff', .3); bar_(s, 356, 63, 358, 73, '8a94b0')
    [bar_(s, x, 82, x + 2.4, 97, 'e87830') for x in range(20, 140, 28)]; line_(s, [(20, 85), (134, 85)], 2, 'f8d848'); baek(s, 172, 101, 7.2); tae(s, 246, 102, 7.2); fig(s, 296, 100, 6.4, hair='6a6460', coat='c8e04a', legs='3a4050'); fallsnow(s, 50, 8292); return s
@scene
def yr_wall():
    """한강 방벽 11번 구역: 허물어진 데를 막는 푸른 벽과 모래주머니 줄, 눈 맞는 흰 탑"""
    s = Scene('yd', 8301); s.sky(horizon=54, cloud_y=(6, 32)); s.skyline(57, 36, 8302, .5, 'b1', .04); tower(s, 278, 20, -4, 60, .3); river(s, 57, 70, .6); m = s.poly([(0, 62), (120, 62), (134, 72), (150, 68), (164, 84), (206, 84), (220, 66), (W, 62), (W, H), (0, H)]); s.fill(m, hexc('a8acb0')); s.fill(m & (s.X.astype(int) % 36 == 0), hexc('888e94')); s.fill(m & (s.Y < 65), hexc('f0f6fa')); s.fill(s.rect(0, 90, W, H), hexc('c8d2da')); snowf(s, 92, 8303)
    s.fill(s.poly([(130, 50), (222, 50), (222, 90), (130, 90)]), hexc('8ac4e8'), .55, lit=False); [line_(s, [(130 + i * 23, 50), (130 + i * 23, 90)], 1, 'e4f6ff', .9, False) for i in range(5)]; line_(s, [(130, 50), (222, 50)], 2, 'f4fcff', 1, False); s.lamps.append((176, 66, 70, hexc('b0e0ff'), .4)); [[sack(s, 144 + i * 17 + (j % 2) * 8, 96 - j * 7, 22, 9, ('d8c8a0', 'c4b48c')[(i + j) % 2], 8304 + i + j) for i in range(4 - j)] for j in range(3)]
    seo(s, 96, 100, 7.2, arm='out'); tae(s, 250, 102, 7.2); [sack(s, x, y, 17, 8, 'd8c8a0', 8310) for x, y in ((264, 66),)]; crowd(s, [(290 + i * 22, 99, 6.0) for i in range(5)], seed=8305); [sack(s, 300 + i * 22, 74, 13, 7, 'c4b48c', 8306 + i) for i in range(4)]; s.fill(ell(s, 44, 90, 15, 8), hexc('3a3a40')); s.fill(ell(s, 44, 84, 15, 3), hexc('e8c890')); steam_(s, 44, 79, 6, .5); fallsnow(s, 60, 8307); return s
@scene
def yr_hqdesk():
    """관리국 민원실: 번호표 기계, 창구의 박소미, 연말의 긴 의자"""
    s = Scene('yd', 8311); s.t = dict(s.t, amb=.88, ambc=(1.02, 1.0, .98)); s.fill(ONE(), hexc('dcdcd4')); bar_(s, 0, 0, W, 6, '9aa4ac'); tube(s, 40, 140, 6, .5); tube(s, 250, 350, 6, .5); s.fill(s.rect(0, 76, W, H), hexc('b4b8b8')); s.fill(s.rect(0, 76, W, H) & ((s.X.astype(int) + s.Y.astype(int) * 2) % 48 < 1), hexc('9ca2a4'))
    for i, x in enumerate((150, 226, 302)): bar_(s, x, 14, x + 66, 72, 'c4d4dc'); s.fill(s.rect(x + 3, 26, x + 63, 58), hexc('a4bcc8')); bar_(s, x + 22, 14, x + 44, 25, '14181f'); ktext(s, ('87', '88', '89')[i], x + 26, 13.6, .74, 'ff6a4a', .9)
    som(s, 258, 74, 5.0); fig(s, 184, 74, 4.9, hair='2a2626', coat='5a6a7c'); [bar_(s, x + 16, 50, x + 34, 62, '2a3240') for x in (302,)]; bar_(s, 142, 60, 376, 66, 'f0ece0'); bar_(s, 146, 66, 372, 86, '7a98a8'); [bar_(s, x, 53, x + 14, 60, 'fffdf4') for x in (206, 278)]; bar_(s, 240, 54, 246, 60, 'd83c34'); bar_(s, 98, 40, 116, 92, 'e8b040'); bar_(s, 101, 44, 113, 54, '24303a'); bar_(s, 104, 58, 110, 68, 'fffdf4'); ktext(s, '번호표', 96, 29, .58, '3a4a5a')
    [bar_(s, 10 + i * 27, 74, 33 + i * 27, 80, '3c5c98') or bar_(s, 10 + i * 27, 60, 33 + i * 27, 73, '4a6cac') for i in range(3)]; bar_(s, 12, 10, 82, 44, 'fffdf4'); [bar_(s, 18 + (i % 2) * 32, 17 + (i // 2) * 9, 42 + (i % 2) * 32, 19 + (i // 2) * 9, c) for i, c in enumerate(('d83c34', '5a6a80', '5a6a80', 'e8b040', '5a6a80', '6cb498'))]; crowd(s, [(22, 94, 4.8), (76, 94, 4.8)], seed=8312); tae(s, 214, 102, 7.2); han(s, 340, 102, 7.5); bar_(s, 392, 40, W, 92, '6a8a5a'); return s
@scene
def yr_sauna():
    """이촌동 찜질방: 양머리 수건, 달걀 바구니와 식혜, 바닥에 큰대자로 누운 붉은 갈기"""
    s = Scene('yn', 8321); s.t = dict(s.t, amb=.86, ambc=(1.08, 1.0, .88)); s.fill(ONE(), hexc('d8a870')); [bar_(s, 0, y, W, y + 1, 'c08c58') for y in range(5, 74, 9)]; s.fill(s.rect(0, 74, W, H), hexc('e0bc88')); [line_(s, [(205 + k * 24, 74), (205 + k * 48, H)], 1, 'c89c68') for k in range(-12, 13)]
    for x, n, c, f in ((24, '소금방', 'f0a890', 'ffd8c8'), (156, '얼음방', '4a90c8', 'c8ecff'), (288, '숯가마', '8a3a2a', 'ff9a50')): s.fill(s.poly([(x, 74), (x, 34), (x + 14, 20), (x + 60, 20), (x + 74, 34), (x + 74, 74)]), hexc('a87850')); s.fill(s.poly([(x + 14, 74), (x + 14, 42), (x + 24, 34), (x + 50, 34), (x + 60, 42), (x + 60, 74)]), hexc('2a1c18')); s.glowfill(s.poly([(x + 18, 74), (x + 18, 45), (x + 27, 38), (x + 47, 38), (x + 56, 45), (x + 56, 74)]), hexc(f), .16); bar_(s, x + 12, 20.6, x + 62, 32, c); ktext(s, n, x + 17, 20.2, .78, 'fffaf0', .3); s.lamps.append((x + 37, 58, 44, hexc(f), .16))
    def sheep_(x, y, k): [s.fill(s.disc(x + d * 1.7 * k, y - 8.6 * k, 1.05 * k), hexc('fffaf0')) or s.fill(s.disc(x + d * 1.7 * k, y - 8.6 * k, .5 * k), hexc('e8d0b8')) for d in (-1, 1)]; bar_(s, x - 1.4 * k, y - 9.4 * k, x + 1.4 * k, y - 8.5 * k, 'fffaf0')
    wear = dict(coat='e87858', legs='e87858'); fig(s, 122, 100, 7.4, hair='4a9e68', vivid=True, **wear); sheep_(122, 100, 7.4); fig(s, 266, 100, 7.6, hair='f2f2f6', skin='f0dccb', coat='6c9cc8', legs='6c9cc8'); sheep_(266, 100, 7.6)
    s.fill(ell(s, 366, 91, 11, 9), hexc('b8382c')); s.fill(s.disc(364, 92, 6), hexc('e8b890')); [bar_(s, 362 + a, 90, 364.4 + a, 91, '5a3020') for a in (-2, 3)]; bar_(s, 312, 87, 358, 97, 'e8b040'); line_(s, [(314, 94), (290, 98)], 5, 'e8b040'); line_(s, [(314, 88), (290, 88)], 5, 'e8b040'); line_(s, [(350, 88), (352, 78)], 4, 'e8b890'); s.fill(ell(s, 194, 92, 14, 5), hexc('8a5c34')); [s.fill(ell(s, x, y, 3.6, 2.8), hexc(c)) for x, y, c in ((186, 87, 'c89060'), (194, 86, 'b87c50'), (202, 87, 'c89060'))]; [bar_(s, x, 80, x + 7, 94, 'f0d8a0') or bar_(s, x + 3, 74, x + 4, 80, 'ffffff') for x in (214, 226)]; return s
@scene
def yr_cloth():
    """동대문 포목점: 천이 벽을 이룬 골목, 붉은 리본 40가지, 등을 보이고 선 유안"""
    s = Scene('yd', 8331); s.t = dict(s.t, amb=.88, ambc=(1.04, 1.0, .96)); s.fill(ONE(), hexc('4a3c3a')); r = rnd(8332); C = ('d83c34', 'e8b040', '3c5c98', '6cb498', 'fbf6ea', 'e88c78', 'a8c4dc', '8a5a94', 'c8d068', '4a8a70', 'e0a0b8', 'b87c50')
    for j in range(5):
        for i in range(24): x = i * 17.2 - 2; y = 4 + j * 14; c = C[int(r.integers(12))]; bar_(s, x, y, x + 16, y + 12.6, c); s.fill(ell(s, x + 8, y + 6.3, 4.4, 4.4), hexc(c) * .82); s.fill(ell(s, x + 8, y + 6.3, 1.7, 1.7), hexc('f0e4d0')); r.random() < .2 and bar_(s, x + 3, y + 8, x + 13, y + 24, c)
    s.fill(s.rect(0, 74, W, H), hexc('8a7468')); bar_(s, 120, 24, 286, 74, '3a2c2a')
    for j in range(4):
        bar_(s, 122, 34 + j * 11, 284, 35.4 + j * 11, '8a6a4c')
        for i in range(10): x = 130 + i * 16; q = .62 + .38 * ((i * 7 + j * 3) % 10) / 9; c = tuple(np.clip(hexc('f03c38') * q + np.array([0, .10, .12]) * (i % 3), 0, 1)); s.fill(s.disc(x, 30 + j * 11, 4.2), hexc('a02824')); s.fill(s.disc(x, 30 + j * 11, 3.7), c); s.fill(s.disc(x, 30 + j * 11, 1.3), hexc('f0e4d0')); (i + j) % 3 == 0 and line_(s, [(x + 3, 31 + j * 11), (x + 4, 38 + j * 11), (x + 2, 42 + j * 11)], 1, c)
    s.lamps.append((205, 20, 150, hexc('ffe8c0'), .5)); yuan(s, 188, 101, 7.4); fig(s, 330, 98, 6.6, hair='5a4a48', coat='8a5a94', legs='3a3a4a'); line_(s, [(322, 66), (300, 74), (330, 80)], 2, 'f0c848'); [bar_(s, 24 + i * 5, 78 - (i % 3) * 3, 28 + i * 5, 98, C[(i * 5) % 12]) for i in range(16)]; tae(s, 238, 102, 7.2); return s
@scene
def yr_rink():
    """시청 앞 스케이트장: 분홍 헬멧의 해성, 얼음 위의 자국과 엉덩방아"""
    s = Scene('ye', 8341); s.t = dict(s.t, amb=.88); s.sky(horizon=54, cloud_y=(4, 28)); s.skyline(58, 40, 8342, .5, 'b1', .04, wins=70); bar_(s, 128, 22, 288, 58, 'b8a898'); [bar_(s, x, 26, x + 6, 56, 'ffe0a0') for x in range(136, 282, 13)]; bar_(s, 192, 8, 224, 58, 'c8b8a8'); s.fill(s.disc(208, 20, 7), hexc('fffaf0'), lit=False); line_(s, [(208, 20), (208, 15)], 1, '2a2a34'); line_(s, [(208, 20), (212, 21)], 1, '2a2a34'); sroof(s, 126, 290, 22, 8343); sroof(s, 190, 226, 8, 8344)
    s.fill(s.rect(0, 58, W, H), hexc('cfe4f4')); s.fill(s.rect(0, 58, W, H) & (s.noise(40, 4, 2, seed=8345) > .58), hexc('e8f4fc')); [line_(s, [(20 + i * 44, 98 - (i * 13) % 34), (52 + i * 44, 90 - (i * 13) % 26), (92 + i * 44, 94 - (i * 11) % 30)], 1, 'ffffff') for i in range(9)]; bar_(s, 0, 57, W, 63, '3c5c98'); [bar_(s, x, 58, x + 16, 62, 'd83c34') for x in range(6, W, 34)]; [s.glowfill(s.disc(x, 6 + 6 * np.sin(np.pi * ((x % 100) / 100)), 1.6), hexc(('ffe08a', 'ff9a70')[x // 10 % 2]), 1.0) for x in range(4, W, 10)]
    crowd(s, [(x, y, 4.4) for x, y in ((28, 74), (66, 78), (98, 72), (310, 74), (344, 79), (384, 73))], seed=8346); hs(s, 168, 98, 7.2, arm='out'); s.fill((s.disc(168, 38, 10.6)) & (s.Y < 39.5), hexc('f08cb4')); bar_(s, 157, 38, 179, 40.6, 'd86a98'); tae(s, 222, 99, 7.2); x, y = 292, 98; line_(s, [(x, y - 2), (x + 18, y)], 5, '2a3044'); bar_(s, x - 7, y - 16, x + 5, y - 1, 'c86a4a'); s.fill(s.disc(x - 2, y - 21, 6), hexc('e8c4a4')); s.fill(s.disc(x - 2, y - 23, 6.4) & (s.Y < y - 22), hexc('3c74d8')); [line_(s, [(x - 14 + i * 4, y - 26 - i), (x - 18 + i * 3, y - 31)], 1, 'ffffff') for i in range(2)]; return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(S27); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S27[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
