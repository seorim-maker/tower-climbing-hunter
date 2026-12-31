# 본 게임 22챕터 장소 그림. 사용: python3 tools/pixel/scenes_main22.py <폴더> [이름 …]
# 색으로 묶는다: 하늘의 하얀 글씨, 까만 눈, 잿빛 서울. 탑 속의 마을은 마른 황토와 짚, 그리고 비
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
from main_kit import *
from scenes_main3 import yuan, lin
from scenes_main4 import hs
from scenes_main5 import seo, chair
from scenes_main6 import fog, water, steam_, sit, streak, baek
from scenes_main7 import num, jin
from scenes_main9 import bar_, ell, boxm, tv
from scenes_main10 import tae, han
from scenes_main11 import lamp_, wet, tcup, books
from scenes_main12 import cat
from scenes_main13 import asl, motes
from scenes_main15 import ONE
from scenes_main17 import folks, cars, siren, avenue
from scenes_main18 import bulb, tube, sack, goc, poster, paperman, KR
from scenes_main20 import towerc, kettle, brazier
from scenes_main21 import YUNS, wfold, slip, redlamp
import kit
S22 = {}
def scene(f): S22[f.__name__] = f; return f
INK, WHT, RED, YEL = '12141a', 'fdfdff', 'ff4434', 'ffc860'
kit.TH.update({
 # 시월 낮: 잿빛, 까만 눈
 'wd': dict(sky=[(0, '6c7480'), (40, '8c94a0'), (70, 'b0b6be'), (90, 'c8ccd0')], glow=(205, 30, 'f4f6ff', .22), moon=None, stars=0, cloud=('7c8490', 'a8aeb8'), haze='a4aab4', amb=.92, ambc=(.98, 1.0, 1.03),
            lamp='ffe0a8', win='ffe4b0', sea=('4a5664', '7c8894', 'f4f6ff'), b1='949aa4', b2='747b88', b3='4c5360', ground='80858e', wall='c0c0c0', wall2='a4a6aa', floor='7a706a', ceil='d0d0d0', trim='5a606a'),
 # 시월 저녁
 'we': dict(sky=[(0, '2c3444'), (40, '585c6c'), (68, '94827e'), (90, 'c8a68c')], glow=(205, 30, 'f0f2ff', .26), moon=None, stars=0, cloud=('3c4454', '8a7e80'), haze='7c7a80', amb=.76, ambc=(1.0, .97, .97),
            lamp='ffd090', win='ffd898', sea=('2c3646', '5c606c', 'ffd8b0'), b1='686c78', b2='4c525e', b3='2c323e', ground='565a62', wall='a49a90', wall2='847c78', floor='5e524c', ceil='3a3c44', trim='4a4e58'),
 # 시월 밤: 글씨가 달 대신 밝다
 'wn': dict(sky=[(0, '0c1018'), (44, '1a2230'), (74, '2c3442'), (90, '3a4250')], glow=(205, 24, 'e8ecff', .30), moon=None, stars=8, cloud=('141a26', '343c4c'), haze='28303c', amb=.60, ambc=(.94, .98, 1.05),
            lamp='ffd490', win='ffdc98', sea=('0a0e16', '1e2632', 'e8ecff'), b1='38404c', b2='262d38', b3='141922', ground='2c323c', wall='5c6068', wall2='464a54', floor='423c3a', ceil='181c24', trim='3a404c'),
 # 비긴 날의 낮: 비 갠 하늘
 'wj': dict(sky=[(0, '4c94cc'), (36, '88c0e0'), (68, 'd0e8ec'), (90, 'fcf4dc')], glow=(300, 16, 'fff6d8', .34), moon=None, stars=0, cloud=('c8dce8', 'ffffff'), haze='c8dce4', amb=1.04, ambc=(1.02, 1.0, .97),
            lamp='ffe8b8', win='f0f8fa', sea=('4a8ca8', '88c0cc', 'fffcec'), b1='c0c8cc', b2='98a4ac', b3='687680', ground='a8b0ac', wall='e8e0cc', wall2='c8c0ac', floor='a08260', ceil='f4ecdc', trim='6a7a84'),
 # 마른 마을: 황토와 하얀 햇빛
 'wv': dict(sky=[(0, 'd8b878'), (40, 'ecd29a'), (72, 'f8e8c0'), (90, 'fdf4dc')], glow=(205, 8, 'fffbe8', .50), moon=None, stars=0, cloud=('e4c890', 'fbeac0'), haze='f0d8a4', amb=1.02, ambc=(1.05, 1.0, .90),
            lamp='fff0c0', win='6a4a30', sea=('b89058', 'd8b478', 'fff4d0'), b1='d8b478', b2='b88c54', b3='8a6438', ground='cc9e60', wall='c89c64', wall2='a87c48', floor='a87848', ceil='e8c890', trim='7a5430'),
 # 비 오는 마을
 'wr': dict(sky=[(0, '4a5e70'), (40, '6c8490'), (72, '94a8a4'), (90, 'b0bca8')], glow=(205, 20, 'e8f4ec', .22), moon=None, stars=0, cloud=('5a6e7c', '9cb0b0'), haze='90a4a0', amb=.86, ambc=(.96, 1.02, 1.0),
            lamp='ffe8b0', win='ffd890', sea=('3c5a64', '6c8c8c', 'e8f8f0'), b1='8c9680', b2='6c765c', b3='46503c', ground='7a6a44', wall='a08860', wall2='7c6844', floor='6a5434', ceil='a8b4a4', trim='5a4428'),
})
# ---------------------------------------------------------------- 도구
_F = {}
def ktext(s, t, x, y, k=1.0, col=WHT, glow=0.0, a=1.0, sq=1.0, vert=False, skew=0.0, sp=0):
    """한글 글씨 (16칸 점 글씨). k 배로 키운다. sq 세로 비율"""
    f = _F.setdefault(16, ImageFont.truetype('/usr/share/fonts/opentype/unifont/unifont.otf', 16)); parts = list(t) if vert or sp else [t]
    cw = [(f.getlength(c)) for c in parts]; w = int(max(cw)) + 2 if vert else int(sum(cw) + sp * len(parts)) + 2; h = (17 + sp) * len(parts) if vert else 18
    im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im); q = 0
    for c, l in zip(parts, cw): d.text((0, q) if vert else (q, 0), c, fill=255, font=f); q += 17 + sp if vert else l + sp
    im = im.resize((max(1, int(w * k)), max(1, int(h * k * sq))), Image.LANCZOS if k < 1 else Image.NEAREST); A = np.asarray(im) / 255.0; M = np.zeros((H, W)); hh, ww = A.shape
    for j in range(hh):
        yy = int(y) + j; xx = int(x + skew * j)
        if 0 <= yy < H: a0, a1 = max(0, -xx), min(ww, W - xx); a1 > a0 and M[yy].__setitem__(slice(xx + a0, xx + a1), np.maximum(M[yy, xx + a0:xx + a1], A[j, a0:a1]))
    m = M > (.36 if k < 1 else .5); s.glowfill(m, hexc(col), glow) if glow else s.fill(m, hexc(col), a, lit=False); return int(w * k)
def btower(s, x, w, top, base):
    """상하이의 푸른 탑"""
    m = s.poly([(x - w * .5, base), (x - w * .42, top), (x + w * .42, top), (x + w * .5, base)]); s.fill(m, hexc('5ab4f0'), lit=False); s.fill(m & (s.X > x + w * .16), hexc('2c7cc0'), lit=False); [s.fill(m & (s.Y.astype(int) == y), hexc('2468a8'), .6, lit=False) for y in range(int(max(top, 0)) + 3, int(base), 6)]; s.lamps.append((x, (top + base) / 2, w * 4.5, hexc('5ab4f0'), .8))
def star5(s, x, y, r, col=WHT, glow=1.0):
    """다리가 다섯인 별표: 글자와 같은 획"""
    for i in range(5): t = -np.pi / 2 + i * 2 * np.pi / 5; s.glowfill(s.line([(x, y), (x + np.cos(t) * r, y + np.sin(t) * r)], max(1, int(r * .28))), hexc(col), glow)
L1, L2 = '가장 먼저 100층의 마지막 장을 닫는 탑이 세계의 표지가 된다', '나머지 여섯 권의 원고는 여백으로 소거된다'
def skyl(s, y=3, k=.86, g=.75, x=4, two_=True, st=(394, 0)):
    """하늘의 두 문장. 글씨 뒤는 어둡게 눌러 읽히게 한다"""
    q = (1 - .52 * np.clip(1.5 - np.abs(s.Y - y - (17 if two_ else 8) * k) / ((22 if two_ else 13) * k), 0, 1))[..., None]; s.rgb *= q; s.emis = s.emis * q
    ktext(s, L1, x, y, k, WHT, g); two_ and ktext(s, L2, x + 40, y + 17 * k, k, WHT, g); st and star5(s, st[0], y + 17 * k + 8 * k + st[1], 5.5 * k, WHT, g)
def bsnow(s, n=150, seed=1, big=1.0, y1=H):
    """까만 눈: 부스러진 획"""
    r = rnd(seed)
    for _ in range(n):
        x, y, q = r.uniform(0, W), r.uniform(0, y1), r.uniform(.8, 2.6) * big; t = r.uniform(0, 3.14); s.fill(s.line([(x, y), (x + np.cos(t) * q, y + np.sin(t) * q)], 1 if q < 2.2 else 2), hexc(INK), r.uniform(.55, .95), lit=False)
def heap(s, x, y, w, h, seed=1):
    m = ell(s, x, y, w, h) & (s.Y < y + 1); s.fill(m, hexc('1c1e26')); s.fill(m & (s.noise(3, 2, 2, seed=seed) > .58), hexc('343844')); s.fill(m & (s.noise(4, 2, 2, seed=seed + 1) > .70), hexc('6a6e7a'), .7)
def rope(s, pts, w=8, c='d8b060'):
    """굵은 짚줄"""
    s.fill(s.line(pts, int(w + 2)), hexc('7a5a28')); s.fill(s.line(pts, int(w)), hexc(c)); s.fill(s.line(pts, int(w)) & ((s.X.astype(int) + s.Y.astype(int) * 2) % 7 < 2), hexc('a88040')); s.fill(s.line([(a, b - w * .3) for a, b in pts], max(1, int(w * .25))), hexc('f4dc94'), .8)
def pull(s, xs, y, k, d=1, seed=1, cols=('e8dcc0', 'c8b48c', '8a7a5a', 'b06a4a', '6a7a5a')):
    """줄을 잡은 사람들. d: 뒤로 눕는 쪽"""
    r = rnd(seed)
    for x in xs: q = k * r.uniform(.92, 1.08); c = cols[int(r.integers(len(cols)))]; s.fill(s.line([(x - d * 1.2 * q, y - 1 * q), (x + d * .4 * q, y - 4 * q)], max(1, int(1.8 * q))), hexc('5a4630')); s.fill(s.line([(x + d * .2 * q, y - 3.6 * q), (x + d * 1.6 * q, y - 7 * q)], max(2, int(2.6 * q))), hexc(c)); s.fill(s.disc(x + d * 2.1 * q, y - 8.4 * q, 1.35 * q), hexc('d8a884')); s.fill(s.disc(x + d * 2.3 * q, y - 8.9 * q, 1.4 * q) & (s.Y < y - 8.4 * q), hexc(('2a2018', '8a8078', 'e8e4dc')[int(r.integers(3))])); s.fill(s.line([(x + d * 1.4 * q, y - 6.4 * q), (x - d * 1.4 * q, y - 5.2 * q)], max(1, int(q))), hexc('d8a884'))
def hut(s, x, y, k=1.0, c='c8a060'):
    """초가"""
    bar_(s, x - 13 * k, y - 11 * k, x + 13 * k, y, 'b88c5c'); bar_(s, x - 3 * k, y - 9 * k, x + 3 * k, y, '4a3220'); s.fill(s.poly([(x - 18 * k, y - 9 * k), (x - 10 * k, y - 19 * k), (x + 10 * k, y - 19 * k), (x + 18 * k, y - 9 * k)]), hexc(c)); s.fill(s.poly([(x - 18 * k, y - 9 * k), (x - 10 * k, y - 19 * k), (x + 10 * k, y - 19 * k), (x + 18 * k, y - 9 * k)]) & (s.X.astype(int) % 4 == 0), hexc(c) * .8); s.fill(s.rect(x - 18 * k, y - 10 * k, x + 18 * k, y - 8.6 * k), hexc(c) * .7)
def cracked(s, y, seed, c='b8874c', d='7a5430'):
    s.fill(s.rect(0, y, W, H), hexc(c)); n = s.noise(26, 7, 2, seed=seed); s.fill(s.rect(0, y, W, H) & (np.abs(n - .5) < .018), hexc(d)); n2 = s.noise(40, 9, 2, seed=seed + 1); s.fill(s.rect(0, y, W, H) & (np.abs(n2 - .5) < .012), hexc(d)); s.fill(s.rect(0, y, W, H) & (n > .62), hexc(c) * 1.1)
def village(theme, seed, side=1, dry=True):
    """마른 마을: 초가 몇 채, 금 간 논, 죽은 나무"""
    s = Scene(theme, seed); s.sky(horizon=58, cloud_y=(4, 30)); s.fill(s.poly([(0, 58), (60, 40), (130, 54), (210, 36), (300, 52), (360, 42), (W, 56), (W, 64), (0, 64)]), s.C('b1')); s.fill(s.poly([(0, 62), (90, 52), (190, 60), (290, 50), (W, 62), (W, 70), (0, 70)]), s.C('b2')); cracked(s, 66, seed + 1, *(() if dry else ('6a5a38', '3c3420'))); return s
def mast(s, x, base, top=2, w=26, white=True, seed=1, k=1.0):
    """송신 철탑"""
    A = lambda t: w * (1 - t) * .5 + 2
    for d in (-1, 1): s.fill(s.line([(x + d * A(0), base), (x + d * A(1), top)], 2), hexc('e8eaf0' if white else 'c84a3c'))
    n = 9
    for i in range(n): a, b = i / n, (i + 1) / n; ya, yb = base + (top - base) * a, base + (top - base) * b; s.fill(s.line([(x - A(a), ya), (x + A(b), yb)], 1), hexc('d0d4dc' if white else ('c84a3c', 'f0ece4')[i % 2])); s.fill(s.line([(x + A(a), ya), (x - A(b), yb)], 1), hexc('d0d4dc' if white else ('c84a3c', 'f0ece4')[i % 2])); s.fill(s.line([(x - A(a), ya), (x + A(a), ya)], 1), hexc('b8bcc8' if white else '8a3a34'))
    if white:
        r = rnd(seed)
        for _ in range(int(130 * k)): t = r.random(); yy = base + (top - base) * t; xx = x + r.uniform(-1, 1) * (A(t) + 1.5); s.fill(s.poly([(xx, yy), (xx + r.uniform(2, 5), yy + r.uniform(-1, 1)), (xx + r.uniform(2, 4), yy + r.uniform(2, 4)), (xx - 1, yy + 3)]), hexc(('fbfbff', 'e4e8f0', 'd4d8e4')[int(r.integers(3))]))
def seoul22(theme, seed, wins, text=True):
    """글씨 밑의 서울: 흰 탑과 강, 까만 눈이 얹힌 지붕들"""
    s = Scene(theme, seed); s.sky(horizon=60, cloud_y=(8, 40)); s.skyline(64, 40, seed + 1, .55, 'b1', .06, wins=wins); tower(s, 205, 15, -4, 62); s.skyline(68, 50, seed + 2, .28, 'b2', .02, wins=wins); river(s, 68, 80, .6); s.fill(s.rect(0, 80, W, H), s.C('ground')); text and skyl(s); r = rnd(seed + 5)
    for i, (x, w, h) in enumerate(((-4, 58, 26), (52, 44, 20), (96, 50, 28), (264, 52, 22), (318, 46, 29), (364, 50, 21))): bar_(s, x, H - h, x + w, H, ('6a6e78', '7c746c', '5e6672')[i % 3]); heap(s, x + w / 2, H - h, w / 2 + 1, 3.4, seed + i); [((s.glowfill if wins > 60 and r.random() < .6 else s.fill)(s.rect(a, H - h + 7, a + 6, H - h + 12), s.C('win') if wins > 60 else hexc('4a525e'), *([.6] if wins > 60 else []))) for a in np.arange(x + 6, x + w - 8, 12)]
    return s
# ================================================================ 금요일까지
@scene
def snw_clocks():
    """상황실: 멎은 시계 두 개, 나란히 놓인 사진 두 장, 화이트보드의 이름들"""
    s = Scene('we', 5011); s.t = dict(s.t, amb=.72, ambc=(1.0, .99, 1.0)); s.fill(ONE(), hexc('6a7480')); s.fill(s.rect(0, 0, W, 5), hexc('3a424c')); tube(s, 60, 150, 5, .8); tube(s, 260, 350, 5, .8); bar_(s, 20, 14, 124, 56, 'e8ecec'); bar_(s, 20, 54, 124, 58, '8a9298'); r = rnd(5012); [s.fill(s.rect(28 + (i % 3) * 32, 20 + (i // 3) * 4.2, 28 + (i % 3) * 32 + r.uniform(14, 24), 21.4 + (i // 3) * 4.2), hexc(('2a3a5a', '3a3a44', '8a3a3a')[int(r.integers(3))]), .85) for i in range(24)]
    for x, c, t in ((178, 'e8ecf4', '서울'), (246, '4a90c8', '상하이')): bar_(s, x - 25, 12, x + 25, 48, '20262e'); s.fill(s.disc(x, 30, 14), hexc('f4f2ea'), lit=False); s.fill((np.abs(np.hypot(s.X - x, s.Y - 30) - 14) < 1.6), hexc(c), lit=False); s.fill(s.line([(x, 30), (x + 8, 25)], 2), hexc('1c2028'), lit=False); s.fill(s.line([(x, 30), (x - 1, 19)], 1), hexc('1c2028'), lit=False); ktext(s, t, x - (len(t) * 5.2), 49, .66, 'f4f2ea')
    s.lamps += [(178, 30, 60, hexc('f4f2ea'), .4), (246, 30, 60, hexc('b8dcf4'), .4)]; bar_(s, 296, 14, 392, 60, '161c24'); s.glowfill(s.rect(300, 18, 388, 56), hexc('2c3c50'), .9); s.glowfill(s.rect(318, 30, 338, 54), hexc('f0f2fa'), .8); s.glowfill(s.rect(350, 31, 370, 54), hexc('4aa0e0'), .8)
    s.fill(s.rect(0, 74, W, H), hexc('545a62')); bar_(s, 80, 70, 330, 76, '8a7a66'); bar_(s, 86, 76, 324, 92, '5e5246')
    for x, c in ((150, 'c8b08c'), (206, '9aacb8')): s.fill(s.poly([(x, 62), (x + 48, 61), (x + 52, 71), (x - 2, 72)]), hexc('f8f6ee')); s.fill(s.poly([(x + 3, 63.6), (x + 46, 63), (x + 49, 69.6), (x + 1, 70.4)]), hexc(c)); s.fill(s.line([(x + 24, 63), (x + 28, 66), (x + 23, 70)], 1), hexc('3a2c20'))
    baek(s, 118, 100, 6.8); tae(s, 288, 102, 7.4); fig(s, 366, 100, 6.8, **YUNS); return s
@scene
def snw_pot():
    """다락 옆 화로: 라면 냄비 하나를 사이에 둔 하얀 머리와 하나로 묶은 머리"""
    s = Scene('wn', 5021); s.t = dict(s.t, amb=.52, ambc=(1.06, .98, .90)); s.fill(ONE(), hexc('5a4434')); [bar_(s, x, 0, x + 1, 84, '48362a') for x in range(0, W, 13)]; s.fill(s.poly([(0, 0), (W, 0), (W, 12), (205, 4), (0, 12)]), hexc('2c211a')); bar_(s, 168, 12, 242, 46, '3a2a20'); s.fill(s.rect(172, 16, 238, 42), hexc('141c2a'), lit=False); [s.fill(s.disc(x, y, .8), hexc('dce4f4'), lit=False) for x, y in ((180, 22), (196, 19), (224, 25), (232, 20))]; s.fill(s.rect(204, 16, 206, 42), hexc('3a2a20')); s.fill(s.rect(0, 84, W, H), hexc('6a4c34')); [bar_(s, 0, y, W, y + 1, '573d29') for y in (89, 96)]
    s.fill(s.poly([(186, 82), (224, 82), (218, 95), (192, 95)]), hexc('8a4a34')); s.glowfill(ell(s, 205, 81, 19, 3), hexc('ff8a3a'), .95); s.lamps.append((205, 76, 150, hexc('ff9a50'), 1.2)); bar_(s, 188, 70, 222, 78, 'd8b858'); s.fill(ell(s, 205, 70, 17, 4), hexc('e8d088')); s.fill(ell(s, 205, 70, 15, 3), hexc('d86a34')); [s.fill(s.line([(194 + i * 5, 70 + (i % 2)), (197 + i * 5, 69)], 1), hexc('f8dc8c')) for i in range(5)]; steam_(s, 205, 66, 6, .6)
    fig(s, 148, 98, 7.4, hair='f4f6fc', coat='26272e', legs='1a1b22', skin='f8e6dc'); lin(s, 262, 98, 7.4, lean=-1.0); cat(s, 300, 96, 1.6, '3a3a42', -1); s.fill(s.line([(156, 66), (190, 68)], 1), hexc('d8b078')); s.fill(s.line([(254, 66), (220, 68)], 1), hexc('d8b078')); [bar_(s, 40 + i * 20, 40, 54 + i * 20, 43, '8a8c92') for i in range(3)]; bar_(s, 34, 43, 104, 46, '4a3828'); return s
@scene
def snw_wall68():
    """68층의 벽: 벽돌 하나가 벽 위에 놓여 있고, 양쪽에서 손이 온다"""
    s = Scene('we', 5031); s.sky(horizon=50, cloud_y=(4, 34)); s.fill(s.rect(0, 72, W, H), hexc('6c6258')); jin(s, 262, 76, 7.4); m = s.poly([(0, 40), (W, 40), (W, 90), (0, 90)]); s.fill(m, hexc('a4684a')); q = (s.Y.astype(int) - 40) // 7; s.fill(m & (((s.Y.astype(int) - 40) % 7 == 0) | ((s.X.astype(int) + q * 9) % 18 == 0)), hexc('d8c0a4')); s.fill(m & (s.noise(16, 6, 2, seed=5032) > .60), hexc('8c553c'), .5); [bar_(s, x, 33, x + 17, 40, 'b0714f') for x in range(0, W, 36) if not 150 < x < 250]
    s.fill(s.line([(206, 40), (201, 52), (210, 63), (204, 76), (208, 90)], 1), hexc('3a2418')); s.fill(s.line([(207, 40), (202, 52), (211, 63), (205, 76)], 1), hexc('ffe8c8'), .4, lit=False)
    s.fill(s.rect(192, 33, 220, 40.6), hexc('c87e58')); s.fill(s.rect(192, 33, 220, 34.4), hexc('e8a880')); s.lamps.append((206, 30, 70, hexc('ffe4c0'), .8))
    s.fill(s.line([(250, 38), (236, 26), (224, 31)], 7), hexc('20222c')); s.fill(s.disc(221, 33, 4.4), hexc('3a3a44')); s.fill(s.line([(168, 74), (186, 44)], 8), hexc('343743')); s.fill(s.disc(189, 38, 4.2), hexc('e0bc9c')); baek(s, 150, 100, 7.6); seo(s, 116, 101, 7.0); [boxm(s, x, 100, 17, 7, 'b0714f', False) for x in (40, 58, 49)]; boxm(s, 49, 93, 17, 7, 'c07e5a', False); bsn = rnd(5033); [bar_(s, x, 26, x + 1, 33, '6a7484') for x in (290, 330, 370)]; return s
@scene
def snw_camp():
    """탑 앞의 막사: 줄지은 천막의 불빛, 상자에 앉아 구두를 닦는 사람"""
    s = Scene('wn', 5041); s.sky(horizon=58, cloud_y=(4, 30)); s.skyline(60, 40, 5042, .5, 'b1', .06, wins=70); tower(s, 300, 26, -6, 66, .5); river(s, 62, 72, .7); s.fill(s.rect(0, 70, W, H), hexc('3c4248')); s.fill(s.rect(0, 70, W, H) & (s.noise(20, 3, 2, seed=5043) > .58), hexc('485058'))
    for i, (x, y, k) in enumerate(((40, 76, .8), (92, 77, .85), (146, 78, .9), (356, 78, .9), (400, 77, .85))): s.fill(s.poly([(x - 24 * k, y), (x - 18 * k, y - 18 * k), (x, y - 27 * k), (x + 18 * k, y - 18 * k), (x + 24 * k, y)]), hexc('6a7a6a')); s.fill(s.poly([(x - 7 * k, y), (x, y - 20 * k), (x + 7 * k, y)]), hexc('1c2226')); i % 2 == 0 and (s.glowfill(s.poly([(x - 5 * k, y), (x, y - 16 * k), (x + 5 * k, y)]), hexc('ffc870'), .8), s.lamps.append((x, y - 6, 50, hexc('ffc870'), .7)))
    boxm(s, 176, 98, 26, 13, '9a7a54', False); boxm(s, 226, 98, 24, 13, '8a6c4a', False); baek(s, 190, 101, 7.0); s.fill(ell(s, 206, 74, 5, 2), hexc('0e0f14')); s.fill(ell(s, 205, 73, 2, .8), hexc('dce4f4')); tae(s, 262, 102, 7.4); lamp_(s, 214, 80, 90, .9); bar_(s, 212, 80, 216, 85, '8a7a5a'); bar_(s, 208, 96, 216, 99, 'c8a050'); return s
@scene
def snw_bund():
    """총국 꼭대기 방: 화면 백 개 가운데 하나만 바다, 창밖의 푸른 탑, 열린 창으로 드는 바람"""
    s = Scene('wn', 5051); s.t = dict(s.t, amb=.56, ambc=(.95, 1.0, 1.06)); s.fill(ONE(), hexc('2a3038')); r = rnd(5052)
    for j in range(5):
        for i in range(13):
            x, y = 10 + i * 15, 8 + j * 12
            if (i, j) == (6, 2): continue
            bar_(s, x, y, x + 13, y + 10, '10141a'); s.glowfill(s.rect(x + 1, y + 1, x + 12, y + 9), hexc(('5a7080', '6a6a7c', '4a6a68', '7a7466')[int(r.integers(4))]), r.uniform(.25, .5)); s.fill(s.rect(x + 2, y + 6, x + 11, y + 8), hexc('1c242c'), .6, lit=False)
    x, y = 10 + 6 * 15, 8 + 24; s.glowfill(s.rect(x, y, x + 13, y + 10), hexc('4aa8d8'), 1.0); s.fill(s.rect(x, y + 6, x + 13, y + 10), hexc('1c5a80'), lit=False); [s.fill(s.rect(x + 1 + i * 2, y + 5, x + 2 + i * 2, y + 6), hexc('fffbe8'), lit=False) for i in range(6)]; s.lamps.append((x + 6, y + 5, 50, hexc('80d0f4'), .9))
    s.fill(s.rect(222, 6, 402, 76), hexc('10182a'), lit=False); w = Scene('wn', 5053); s.skyline(76, 48, 5054, .4, 'b1', .1, wins=90, x0=222, x1=402); btower(s, 356, 22, 7, 72); bar_(s, 220, 3, 404, 7, '4a525e'); bar_(s, 220, 74, 404, 79, '4a525e'); [bar_(s, a, 4, a + 3, 78, '4a525e') for a in (219, 279, 341, 402)]; s.fill(s.poly([(282, 7), (302, 12), (302, 78), (282, 74)]), hexc('8ac0e0'), .22); s.fill(s.rect(0, 79, W, H), hexc('3a3436')); bar_(s, 96, 80, 200, 85, '7a5438'); bar_(s, 102, 85, 194, 97, '5a3c28'); tcup(s, 130, 80, 1.2); [s.fill(s.poly([(150 + i * 26, 70 - i * 7), (161 + i * 26, 66 - i * 7), (164 + i * 26, 71 - i * 7), (153 + i * 26, 75 - i * 7)]), hexc('f0ece0')) for i in range(4)]
    jin(s, 246, 102, 8.0); han(s, 178, 104, 8.0); return s
def rows(s, y, k, d, seed, x0, x1, gap): pull(s, np.arange(x0, x1, gap), y, k, d, seed)
@scene
def snw_east():
    """동편 마을: 초가와 마른 우물, 마당에 산처럼 쌓인 짚, 줄을 꼬는 사람들"""
    s = village('wv', 5061); [hut(s, x, y, k) for x, y, k in ((60, 66, 1.0), (112, 63, .8), (330, 66, 1.05), (382, 63, .8))]; s.fill(s.line([(24, 68), (22, 34), (12, 20)], 3), hexc('6a4c30')); s.fill(s.line([(22, 42), (34, 26)], 2), hexc('6a4c30')); s.fill(s.line([(22, 36), (8, 32)], 1), hexc('6a4c30'))
    m = ell(s, 205, 82, 66, 24) & (s.Y < 82); s.fill(m, hexc('e0bc68')); s.fill(m & (s.noise(3, 8, 2, seed=5062) > .55), hexc('b88e40')); s.fill(m & (s.noise(2, 6, 2, seed=5063) > .66), hexc('f8e09c')); rope(s, [(30, 96), (90, 92), (150, 95), (205, 91), (260, 95), (330, 92), (W, 97)], 7)
    folks(s, ((90, 88, 5.6), (124, 90, 5.6), (290, 88, 5.6), (320, 90, 5.8)), 5064, False); fig(s, 166, 98, 6.4, hair='e8e4dc', coat='8a5a4a', legs='c8b89a'); baek(s, 246, 99, 6.4); tae(s, 212, 101, 7.2); bar_(s, 356, 80, 384, 92, '8a8278'); s.fill(ell(s, 370, 80, 14, 3), hexc('a8a094')); s.fill(ell(s, 370, 80, 11, 2), hexc('241c16')); return s
@scene
def snw_west():
    """서편 마을: 똑같은 초가, 거꾸로 선 그림자, 줄 끝을 느슨하게 꼬는 노인과 검은 제복"""
    s = village('wv', 5071); [hut(s, x, y, k, 'c0985c') for x, y, k in ((348, 66, 1.0), (296, 63, .8), (78, 66, 1.05), (26, 63, .8))]; s.fill(s.line([(388, 68), (390, 34), (400, 20)], 3), hexc('6a4c30')); s.fill(s.line([(390, 42), (378, 26)], 2), hexc('6a4c30'))
    m = ell(s, 188, 82, 58, 22) & (s.Y < 82); s.fill(m, hexc('d8b460')); s.fill(m & (s.noise(3, 8, 2, seed=5072) > .55), hexc('b0863c')); s.fill(m & (s.noise(2, 6, 2, seed=5073) > .66), hexc('f4dc98')); rope(s, [(0, 97), (80, 93), (150, 95), (220, 92), (300, 96), (W, 92)], 7, 'd0a858'); [s.fill(s.line([(218 + i * 5, 92), (224 + i * 5, 84 - i)], 1), hexc('e8c878')) for i in range(4)]
    folks(s, ((66, 90, 5.6), (104, 88, 5.6), (318, 90, 5.6)), 5074, False); fig(s, 236, 98, 6.4, hair='d8d4cc', coat='5a6a5a', legs='c8b89a'); jin(s, 150, 100, 6.8); lin(s, 284, 100, 6.6); han(s, 196, 102, 7.4); return s
@scene
def snw_gae():
    """마른 개울 바닥: 두 줄머리를 꿴 비녀목, 양쪽에 늘어선 사람들, 삿갓 쓴 이의 저울"""
    s = village('wv', 5081); hut(s, 40, 62, .7); hut(s, 372, 62, .7); s.fill(s.poly([(0, 74), (W, 74), (W, 98), (0, 98)]), hexc('a87a44')); cracked(s, 74, 5082, 'ac7e48', '6a4828'); rope(s, [(0, 88), (100, 87), (196, 87)], 10); rope(s, [(214, 87), (310, 87), (W, 88)], 10, 'd0a858'); s.fill(np.abs(np.hypot((s.X - 196) / 1.3, s.Y - 87) - 9) < 3.4, hexc('c89c50')); s.fill(np.abs(np.hypot((s.X - 214) / 1.3, s.Y - 87) - 9) < 3.4, hexc('b88c44')); s.fill(s.rect(202, 68, 208, 102), hexc('8a5a34')); s.fill(s.rect(202, 68, 204, 102), hexc('b07a4c'))
    rows(s, 98, 4.6, -1, 5083, 16, 176, 17); rows(s, 98, 4.6, 1, 5084, 240, 400, 17)
    s.fill(s.poly([(190, 66), (205, 44), (220, 66)]), hexc('3c3a34')); s.fill(s.rect(199, 46, 211, 66), hexc('4a463c')); s.fill(s.poly([(186, 44), (205, 33), (224, 44)]), hexc('d8bc84')); s.fill(s.poly([(186, 44), (205, 33), (224, 44)]) & (s.X.astype(int) % 5 == 0), hexc('b09458')); s.fill(s.rect(196, 44, 214, 47), hexc('1c1814')); s.fill(s.line([(168, 53), (242, 50)], 2), hexc('c8a040')); [s.fill(s.line([(x, y), (x, y + 8)], 1), hexc('6a4c30')) or s.fill(ell(s, x, y + 9, 4, 2.6), hexc('c8a040')) for x, y in ((170, 53), (240, 50))]; return s
@scene
def snw_rain():
    """비가 온다: 빗속에 앉은 사람들, 하늘로 올라간 짚의 용, 싹이 난 소매"""
    s = village('wr', 5091, dry=False); [hut(s, x, y, k, '8a7a4c') for x, y, k in ((48, 64, .8), (366, 64, .8))]; pts = [(x, 17 + 8 * np.cos(x * .047) - x * .012) for x in range(14, 393, 6)]; rope(s, pts, 9, 'e8c870'); s.fill(ell(s, 394, 18, 13, 8), hexc('e8c870')); s.fill(ell(s, 394, 20, 13, 5), hexc('b88e40'), .6); s.fill(s.poly([(400, 20), (410, 18), (410, 24), (402, 25)]), hexc('8a5a28')); s.glowfill(s.disc(397, 14, 2), hexc('fff8d0'), 1.0); [s.fill(s.line([(388 + i * 5, 11), (384 + i * 6, 3)], 1), hexc('f4dc94')) for i in range(3)]; [s.fill(s.line([(x, y), (x + 3, y + 7)], 1), hexc('d8b060')) for x, y in pts[4::5]]; s.lamps.append((205, 14, 220, hexc('fff0c0'), .5)); s.fill(s.rect(186, 14, 190, 30), hexc('8a5a34'))
    [s.fill(ell(s, x, y, a, b), hexc('a8c4c0'), .6) for x, y, a, b in ((90, 84, 30, 3), (220, 92, 44, 4), (340, 82, 28, 3), (150, 99, 30, 2.4))]; folks(s, ((60, 90, 5.4), (84, 92, 5.4), (114, 90, 5.4), (300, 90, 5.4), (330, 92, 5.4), (356, 90, 5.4)), 5092, False)
    s.fill(s.poly([(192, 92), (205, 72), (218, 92)]), hexc('3c3a34')); s.fill(s.poly([(188, 74), (205, 64), (222, 74)]), hexc('b8a06c')); s.fill(s.line([(216, 84), (222, 79)], 1), hexc('8ac84a')); s.fill(ell(s, 224, 78, 2.4, 1.4), hexc('a8e05a')); baek(s, 148, 98, 6.4); jin(s, 262, 98, 6.4); tae(s, 176, 101, 7.0); han(s, 240, 101, 7.2); s.rain(.75); return s
@scene
def snw_tie():
    """2시 41분: 비 갠 광장, 큰 화면에 같은 시각의 시계 둘, 마주 흔드는 손들"""
    s = Scene('wj', 5101); s.sky(horizon=56, cloud_y=(4, 30)); s.skyline(58, 36, 5102, .6, 'b1', .06); tower(s, 92, 26, -6, 64); river(s, 58, 68, .9); s.fill(s.rect(0, 66, W, H), hexc('b0b4ac')); s.fill(s.rect(0, 66, W, H) & (s.noise(24, 3, 2, seed=5103) > .56), hexc('c4c8c0'))
    bar_(s, 160, 8, 372, 64, '2a323c'); [bar_(s, x, 64, x + 5, 74, '4a525c') for x in (184, 344)]; s.fill(s.rect(164, 12, 266, 60), hexc('f0f4f4'), lit=False); s.fill(s.rect(268, 12, 368, 60), hexc('8cc8ec'), lit=False); num(s, '2', 180, 18, 2, '2a3a4a'); num(s, '41', 198, 18, 2, '2a3a4a'); num(s, '2', 284, 18, 2, '123a5a'); num(s, '41', 302, 18, 2, '123a5a'); [s.fill(s.rect(a, b, a + 2, b + 2), hexc(c), lit=False) for a, c in ((192, '2a3a4a'), (296, '123a5a')) for b in (20, 25)]; r = rnd(5104)
    for i in range(20): x = 170 + i * 4.8; h = r.uniform(5, 9); s.fill(s.disc(x, 53, 1.8) | s.rect(x - 2, 54, x + 2, 60), hexc(('3a4a5a', '7a4a3a', '4a6a4a')[i % 3]), lit=False); i % 2 == 0 and s.fill(s.line([(x + 1, 55), (x + 3, 55 - h)], 1), hexc('d8a884'), lit=False); x2 = 273 + i * 4.8; s.fill(s.disc(x2, 53, 1.8) | s.rect(x2 - 2, 54, x2 + 2, 60), hexc(('2a4a7a', '5a3a4a', '3a5a5a')[i % 3]), lit=False); i % 2 and s.fill(s.line([(x2 + 1, 55), (x2 - 1, 55 - h)], 1), hexc('d8a884'), lit=False)
    crowd(s, [(x + r.uniform(-3, 3), 80 + (i % 3) * 5, 3.6 + (i % 3) * .7) for i, x in enumerate(range(6, W, 13))], seed=5105); [s.fill(s.line([(x, 72 + (i % 3) * 5), (x + 3, 63 + (i % 3) * 5)], 2), hexc('e0b494')) for i, x in enumerate(range(12, W, 26))]
    baek(s, 60, 101, 6.8); seo(s, 88, 101, 6.4); tae(s, 126, 103, 7.4); han(s, 300, 103, 7.4); fig(s, 340, 101, 6.6, **YUNS); return s
@scene
def snw_sky():
    """하늘의 글씨: 구름 위에 뜬 두 줄과 별표, 흰 탑, 까만 눈이 오기 시작하는 광장"""
    s = Scene('wd', 5111); s.sky(horizon=60, cloud_y=(22, 46)); s.skyline(62, 48, 5112, .55, 'b1', .06); tower(s, 205, 20, -6, 66); river(s, 62, 70, .5); s.fill(s.rect(0, 70, W, H), s.C('ground')); skyl(s, 3, .88, .95, 0); r = rnd(5113); crowd(s, [(x + r.uniform(-3, 3), 84 + (i % 3) * 5, 3.6 + (i % 3) * .7) for i, x in enumerate(range(6, W, 12))], seed=5114); tae(s, 176, 103, 7.0); han(s, 236, 103, 7.4); bsnow(s, 170, 5115, 1.1); return s
@scene
def snw_wall():
    """상황실의 긴 벽: 일곱 화면 가운데 둘은 꺼지고 다섯이 켜져 있다"""
    s = Scene('wn', 5121); s.t = dict(s.t, amb=.56); s.fill(ONE(), hexc('343c48')); 
    for i, (n, on, c) in enumerate((('시드니', 0, 0), ('상하이', 0, 0), ('뉴욕', 1, '6a88b0'), ('모스크바', 1, 'a0c0d8'), ('카이로', 1, 'd8b07a'), ('콩고', 1, '6a8a6a'), ('인도', 1, 'b89a7a'))):
        x = 8 + i * 57; bar_(s, x, 16, x + 52, 54, '10141a'); m = s.rect(x + 2, 18, x + 50, 52)
        if on: s.glowfill(m, hexc(c), .55); s.fill(s.disc(x + 26, 35, 6), hexc('d8b094'), lit=False); s.fill(s.disc(x + 26, 32.5, 6.4) & (s.Y < 33), hexc(('2a2622', 'c8b89a', '1c1a1a', '4a4038', '3a3230')[i % 5]), lit=False); s.fill(ell(s, x + 26, 52, 13, 11) & m, hexc(('2a3a5a', '3a4a54', '7a4a34', '3a5a3a', '6a5a48')[i % 5]), lit=False); s.lamps.append((x + 26, 36, 44, hexc(c), .35))
        else: s.fill(m, hexc('06080c'), lit=False); s.fill(s.line([(x + 20, 31), (x + 32, 31)], 1), hexc('9aa4b0'), .7, lit=False)
        ktext(s, n, x + 26 - len(n) * 6, 2, .75, 'f0f0ea' if on else '6a727c')
    s.fill(s.rect(0, 76, W, H), hexc('3a4048')); bar_(s, 60, 74, 350, 79, '7a6c5c'); bar_(s, 66, 79, 344, 92, '524840'); r = rnd(5122); [s.fill(s.poly([(x, 71), (x + 10, 70), (x + 11, 74), (x - 1, 74.6)]), hexc('f0ece0')) for x in range(80, 330, 31)]
    fig(s, 92, 102, 6.0, **YUNS); tae(s, 177, 104, 6.8); fig(s, 320, 102, 6.0, hair='2a2622', coat='4a4a58'); s.fill(s.rect(319, 62, 321, 71), hexc('b84a3c')); return s
def road22(seed, amb=.86): s = avenue('wd', seed, 58, 0, True, False, 66); s.t = dict(s.t, amb=amb); return s
@scene
def snw_street():
    """까만 눈이 오는 세종대로: 엉킨 차들, 반쯤 내린 셔터, 고개를 든 사람들"""
    s = road22(5131); skyl(s); cars(s, (70, 128, 250, 312), 84, 5132, 1.0, True); [heap(s, x, 100, w, 5, 5133 + i) for i, (x, w) in enumerate(((40, 34), (180, 26), (360, 44)))]; folks(s, ((24, 92, 6.0), (100, 96, 6.4), (160, 90, 5.6), (340, 94, 6.2), (384, 92, 6.0)), 5134, False)
    for x, c in ((162, 'c84a3c'), (342, '3a5a8a')): s.fill(ell(s, x, 58 + (x > 300) * 2, 15, 8) & (s.Y < 58 + (x > 300) * 2), hexc(c)); bar_(s, x - .6, 58, x + .6, 76, '2a2a30')
    han(s, 216, 103, 7.8); bsnow(s, 240, 5135, 1.1); return s
@scene
def snw_tea():
    """모든 화면에 뜬 신사: 찻잔, 넘긴 회색 머리, 정류장 지붕 밑에서 올려다보는 두 사람"""
    s = road22(5141, .66); s.fill(s.rect(0, 0, 268, 70), hexc('4a525e')); [s.fill(s.rect(x, 0, x + 1, 70), hexc('3c444e')) for x in range(0, 268, 11)]; bar_(s, 34, 4, 236, 62, '14181e'); m = s.rect(38, 7, 232, 59); s.fill(m, hexc('f6f6f2'), lit=False); s.lamps.append((135, 34, 190, hexc('f8f8f4'), .7))
    s.fill(s.poly([(100, 59), (106, 42), (126, 37), (146, 37), (166, 42), (172, 59)]) & m, hexc('1c1e26'), lit=False); s.fill(s.poly([(130, 37), (142, 37), (138, 52), (134, 52)]), hexc('f4f4f0'), lit=False); s.fill(s.poly([(134, 39), (138, 39), (139.4, 53), (136, 56), (132.6, 53)]), hexc('5a2a34'), lit=False); s.fill(ell(s, 136, 26, 9, 11), hexc('e8cdb8'), lit=False); s.fill((ell(s, 136, 21.6, 10, 9) & (s.Y < 20.4)) | s.rect(126.4, 18, 128.6, 27) | s.rect(143.4, 18, 145.6, 27), hexc('a4a6ac'), lit=False); s.fill(s.rect(130, 25, 133.4, 26.6) | s.rect(138.6, 25, 142, 26.6), hexc('3a4048'), lit=False); s.fill(s.rect(133, 32, 139, 32.9), hexc('9a6a5a'), lit=False)
    s.fill(s.poly([(178, 45), (194, 45), (191, 55), (181, 55)]), hexc('ffffff'), lit=False); s.fill(s.rect(178, 45, 194, 46.4), hexc('b07a3c'), lit=False); s.fill(ell(s, 186, 56.4, 13, 2), hexc('dcdcd8'), lit=False); s.fill(np.abs(np.hypot(s.X - 196, s.Y - 49) - 3) < .9, hexc('dcdcd8'), lit=False)
    bar_(s, 284, 48, 396, 52, '5a6470'); s.fill(s.rect(284, 52, 396, 53), hexc('3a424c')); [bar_(s, x, 52, x + 2, 94, '5a6470') for x in (288, 390)]; s.fill(s.rect(290, 53, 390, 86), hexc('a8c0cc'), .16); bar_(s, 300, 84, 380, 87, '7a6450'); heap(s, 340, 48, 54, 4, 5142); tae(s, 322, 101, 7.2); han(s, 358, 101, 7.6); r = rnd(5143); crowd(s, [(x, 97 + (i % 2) * 5, 3.5) for i, x in enumerate(range(8, 268, 14))], seed=5144); bsnow(s, 200, 5145, 1.1); return s
@scene
def snw_forge():
    """밤의 대장간: 화로, 작업대 위의 전화와 밀려 나온 팩스, 벽 틈으로 보이는 별표"""
    s = Scene('wn', 5151); s.t = dict(s.t, amb=.50, ambc=(1.06, .97, .88)); s.fill(ONE(), hexc('4c3a30')); s.fill(s.noise(26, 5, 2, seed=5152) > .58, hexc('58443a'), .6); bar_(s, 0, 0, W, 6, '241a16'); bar_(s, 262, 10, 346, 48, '2c221c'); s.fill(s.rect(266, 14, 342, 44), hexc('18202e'), lit=False); ktext(s, '소거된다', 266, 17, .9, WHT, .7); star5(s, 333, 36, 5, WHT, 1.0); bar_(s, 303, 14, 305, 44, '2c221c'); s.lamps.append((304, 30, 80, hexc('dce4ff'), .55))
    s.fill(s.rect(0, 78, W, H), hexc('4a3c34')); s.fill(s.poly([(20, 80), (26, 34), (86, 34), (92, 80)]), hexc('5a4a42')); bar_(s, 34, 48, 78, 74, '1c1210'); s.glowfill(ell(s, 56, 72, 20, 10) & (s.Y < 74), hexc('ff7a2c'), 1.0); s.glowfill(ell(s, 56, 73, 12, 6), hexc('ffd070'), .9); s.lamps.append((56, 66, 170, hexc('ff9448'), 1.3))
    [s.fill(s.line([(118 + i * 13, 12), (118 + i * 13, 26 + (i * 7) % 12)], 2), hexc(('8a8e98', 'b87a4a', '6a7078')[i % 3])) for i in range(9)]; bar_(s, 110, 10, 238, 12, '3a2a22'); s.fill(s.disc(222, 40, 5), hexc('9aa0aa')); bar_(s, 221, 12, 223, 36, '9aa0aa')
    bar_(s, 140, 72, 330, 78, '7a5a40'); bar_(s, 150, 78, 158, 96, '4a3426'); bar_(s, 312, 78, 320, 96, '4a3426'); bar_(s, 162, 62, 184, 72, '1c1e24'); s.fill(s.line([(158, 61), (188, 59)], 4), hexc('2c2e36')); s.fill(s.line([(176, 70), (200, 70)], 1), hexc('1c1e24')); bar_(s, 226, 60, 262, 72, 'c8c4b4'); s.fill(s.poly([(232, 60), (256, 60), (260, 40), (236, 41)]), hexc('fbf9f0')); [s.fill(s.rect(238, 44 + i * 3, 238 + 14 - (i % 3) * 3, 45 + i * 3), hexc('5a5a64')) for i in range(5)]
    goc(s, 120, 100, 7.0); tae(s, 206, 103, 7.4); han(s, 284, 103, 7.8); cat(s, 356, 97, 1.7, '3a3a42', -1); return s
# ================================================================ 글씨 밑의 사흘
@scene
def snw_day(): s = seoul22('wd', 5161, 0); bsnow(s, 200, 5162); return s
@scene
def snw_eve(): s = seoul22('we', 5171, 60); bsnow(s, 170, 5172); return s
@scene
def snw_night():
    """통제령의 밤: 글씨만 환하고 창은 거의 꺼졌다"""
    s = seoul22('wn', 5181, 12); han(s, 338, 74, 3.6); bsnow(s, 130, 5182); return s
@scene
def snw_post():
    """우체국 지하: 천장까지 쌓인 우편 자루, 창구의 유리, 모서리를 테이프로 감은 봉투"""
    s = Scene('wd', 5191); s.t = dict(s.t, amb=.72, ambc=(1.02, 1.0, .94)); s.fill(ONE(), hexc('8a8478')); tube(s, 60, 130, 5, .7); tube(s, 190, 262, 5, .7); s.fill(s.rect(0, 80, W, H), hexc('6a645c')); r = rnd(5192)
    for j in range(6):
        for i in range(9 - j): sack(s, 14 + i * 27 + j * 13, 92 - j * 14, 30, 16, ('b8a888', '98a090', 'c8b48c', 'a89478')[int(r.integers(4))], 5193 + i + j * 9)
    [s.fill(s.poly([(x, y), (x + 12, y - 1), (x + 12, y + 6), (x, y + 7)]), hexc(c)) for x, y, c in ((60, 92, 'f4f0e4'), (92, 95, 'e8dcc0'), (142, 93, 'dce4ec'), (188, 96, 'f4f0e4'))]
    bar_(s, 288, 10, 404, 78, '5e6a72'); s.fill(s.rect(294, 16, 398, 62), hexc('a8c4c8'), .55); bar_(s, 288, 60, 404, 66, 'a08a68'); bar_(s, 300, 0, 392, 14, '3a5a7a'); ktext(s, '국제우편', 320, 0, .8, 'f4f0e4'); fig(s, 352, 78, 6.2, hair='2a2622', coat='4a6a8a'); bar_(s, 288, 62, 404, 78, '8a7454'); s.fill(s.rect(294, 16, 398, 40), hexc('dcecf0'), .28); tae(s, 256, 102, 7.6); s.fill(s.poly([(262, 70), (278, 69), (278, 80), (262, 81)]), hexc('fbf8ec')); [s.fill(s.rect(a, b, a + 3, b + 3), hexc('b88a5c')) for a, b in ((262, 70), (275, 69), (262, 78), (275, 77))]; return s
@scene
def snw_air():
    """공항 바닥의 마을: 담요 칸, 전부 멈춘 시각표, 두 팔 벌려 노래하는 붉은 갈기"""
    s = Scene('wd', 5201); s.t = dict(s.t, amb=.86); s.fill(ONE(), hexc('b8c0c4')); glass_wall(s, 0, 22, W, 66, 9, None, 58, 5202, '7a868e'); bar_(s, 0, 0, W, 6, '8a949a'); bar_(s, 96, 2, 314, 32, '161a20'); r = rnd(5203); [ktext(s, '지연', 280, 1.6 + j * 13.6, .86, 'ffb040', .8) for j in range(2)]; [s.glowfill(s.rect(104 + i * 6, 6 + j * 13.6 + q * 4.4, 104 + i * 6 + 4, 8.6 + j * 13.6 + q * 4.4), hexc('f0f0e0'), .5) for j in range(2) for q in range(2) for i in range(int(r.integers(14, 27)))]
    s.fill(s.rect(0, 66, W, H), hexc('a0a4a0')); s.fill(s.rect(0, 66, W, 68), hexc('7a8286')); s.fill(s.poly([(100, 6), (104, 6), (104, 2), (100, 2)]), hexc('8a949a'))
    for i, (x, y, c) in enumerate(((20, 76, 'c86a4a'), (74, 74, '4a7a9a'), (128, 77, 'c8a050'), (290, 76, '6a9a6a'), (342, 74, '9a6a9a'), (386, 78, 'c88a5a'), (50, 90, '7a8ab0'), (112, 93, 'b05a5a'), (312, 92, 'c8b08a'), (370, 94, '5a8a8a'))): s.fill(s.poly([(x - 22, y), (x + 20, y - 2), (x + 24, y + 8), (x - 20, y + 10)]), hexc(c)); s.fill(s.poly([(x - 22, y), (x + 20, y - 2), (x + 24, y + 8), (x - 20, y + 10)]) & ((s.X.astype(int) + s.Y.astype(int)) % 8 < 2), hexc(c) * .8); fig(s, x, y + 4, 4.6, hair=KR[i % 3], coat=('e8dcc8', '5a6a7a', '8a5a4a')[i % 3])
    asl(s, 210, 99, 8.0); [s.fill(ell(s, x, y, 3, 2), hexc('ffb43c')) for x, y in ((184, 96), (190, 98), (232, 97), (238, 95), (196, 95))]; tae(s, 256, 102, 7.4); return s
@scene
def snw_giwon():
    """종로 기원: 비긴 바둑판, 빈 의자 위의 전화기, 창가에 엎드려 자는 사람"""
    s = Scene('wd', 5211); s.t = dict(s.t, amb=.76, ambc=(1.04, 1.0, .92)); s.fill(ONE(), hexc('a89880')); s.fill(s.rect(0, 48, W, 80), hexc('8a6e50')); bar_(s, 0, 47, W, 49, '6a5038'); s.fill(s.rect(0, 80, W, H), hexc('7a5e44')); bar_(s, 270, 8, 394, 44, 'e0d8c4'); s.fill(s.rect(274, 12, 390, 40), hexc('9aa2ac'), lit=False); ktext(s, '여백으로', 280, 14, .95, WHT, .6); bar_(s, 331, 10, 333, 42, 'e0d8c4'); s.lamps.append((332, 30, 130, hexc('e8ecf4'), .6)); bar_(s, 40, 10, 84, 38, '6a5038'); bar_(s, 43, 13, 81, 35, '8ab0c8'); s.fill(s.rect(43, 26, 81, 35), hexc('b05a3c')); ktext(s, '기원', 116, 12, 1.4, '3a2a1c')
    B = s.poly([(150, 60), (258, 60), (276, 84), (132, 84)]); s.fill(B, hexc('e0b064')); bar_(s, 132, 84, 276, 92, 'a87a40')
    for i in range(12): t = i / 11; s.fill(s.line([(154 + t * 100, 61.4), (138 + t * 132, 83)], 1), hexc('6a4a24'), .8); y = 61.4 + t ** 1.15 * 21; s.fill(s.line([(153 - t * 16, y), (255 + t * 16, y)], 1), hexc('6a4a24'), .8)
    r = rnd(5212)
    for _ in range(58): t, u = r.integers(0, 12) / 11, r.integers(0, 12) / 11; y = 61.4 + u ** 1.15 * 21; x = 154 - u * 16 + t * (100 + u * 32); c = r.random() < .5; s.fill(ell(s, x, y - .6, 3 + u, 1.8 + u * .5), hexc('16161c' if c else 'f8f6f0')); s.fill(ell(s, x - .8, y - 1.2, 1.1, .6), hexc('5a5a66' if c else 'ffffff'))
    chair(s, 300, 92, 1.2) if False else bar_(s, 288, 74, 314, 78, '6a4a30'); [bar_(s, x, 78, x + 3, 96, '5a3e28') for x in (290, 309)]; bar_(s, 294, 68, 308, 74, '2c3a34'); s.fill(s.line([(291, 67), (311, 66)], 3), hexc('1c2622')); fig(s, 106, 98, 7.0, hair='d8d4cc', coat='6a5a4a'); lin(s, 356, 92, 6.4); bar_(s, 336, 74, 388, 92, '8a6a48'); s.fill(s.rect(334, 72, 390, 75), hexc('b08a5c')); [s.fill(ell(s, x, 71, 2.4, 1.6), hexc('ff9a3c')) for x in (374, 380, 385)]; han(s, 228, 104, 7.4); return s
@scene
def snw_ward():
    """병원 로비: 숟가락을 든 사람들, 그림 카드, 3분을 기다리는 의자들"""
    s = Scene('wd', 5221); s.t = dict(s.t, amb=.90); s.fill(ONE(), hexc('d0d8d6')); s.fill(s.rect(0, 52, W, 78), hexc('a8c4be')); s.fill(s.rect(0, 78, W, H), hexc('b8b8b0')); bar_(s, 24, 10, 132, 50, 'f8f8f2'); [(bar_(s, 30 + i * 25, 15 + j * 17, 51 + i * 25, 29 + j * 17, 'ffffff'), s.fill(s.rect(30 + i * 25, 15 + j * 17, 51 + i * 25, 16 + j * 17), hexc(('d85a4a', '4a8ab8', '5aa06a', 'e0a83c')[(i + j) % 4]))) for i in range(4) for j in range(2)]
    s.fill(ell(s, 36, 23, 3, 2), hexc('5a5a64')); s.fill(s.line([(39, 23), (46, 23)], 1), hexc('5a5a64')); s.fill(ell(s, 65, 23, 6, 4) & (s.Y < 23), hexc('4a6ab0')); s.fill(s.rect(64.6, 23, 65.6, 28), hexc('4a6ab0')); bar_(s, 87, 19, 94, 28, 'a8784a'); s.fill(s.disc(115, 24, 3.4), hexc('3a3a42')); s.fill(s.poly([(112, 22), (112.4, 18), (115, 21)]), hexc('3a3a42')); s.fill(s.poly([(118, 22), (117.6, 18), (115, 21)]), hexc('3a3a42')); [cat(s, 38 + i * 25, 44, .6, ('c89a5c', '3a3a42', 'f0ece4', 'b8683c')[i]) for i in range(4)]
    bar_(s, 250, 8, 396, 58, '8a9ca4'); s.fill(s.rect(254, 12, 392, 54), hexc('a4acb6'), lit=False); ktext(s, '표지', 270, 12, 1.6, WHT, .6); [bar_(s, x, 12, x + 2, 54, '8a9ca4') for x in (300, 346)]; s.lamps.append((322, 34, 160, hexc('eef0f8'), .5)); heap(s, 322, 55, 70, 4, 5222)
    for i, x in enumerate(range(150, 380, 38)): bar_(s, x - 9, 78, x + 9, 82, '6a94a4'); bar_(s, x - 9, 66, x + 9, 78, '7aa8b8'); [bar_(s, x + d, 82, x + d + 1.6, 92, '5a6a70') for d in (-7, 6)]; fig(s, x, 92, 5.6, hair=('d8d4cc', '3a2a22', '8a8488', '1c1a20')[i % 4], coat=('8a5a5a', '5a6a8a', 'b09a6a', '6a8a6a')[i % 4]); i % 2 == 0 and s.fill(s.line([(x + 6, 66), (x + 6, 60)], 1), hexc('8a8e98')) is None and s.fill(ell(s, x + 6, 58, 1.8, 2.6), hexc('b0b4be'))
    fig(s, 134, 100, 6.8, hair='3a2a22', coat='7ac0b0', legs='4a6a78'); han(s, 78, 103, 7.6); return s
@scene
def snw_radio():
    """전파상: 천장까지 쌓인 라디오의 불빛, 켜진 마이크 하나"""
    s = Scene('wn', 5231); s.t = dict(s.t, amb=.52, ambc=(1.05, .98, .92)); s.fill(ONE(), hexc('3c322c')); r = rnd(5232); y = 74
    for w, top in ((0, 4), (258, 4)):
        for j in range(5):
            x = w + 6
            while x < w + (150 if w == 0 else 144): q = r.uniform(18, 34); h = 11.5; yy = 74 - j * 14; c = ('8a5a38', '3a4450', 'b8a88a', '6a3a34', '4a5a4a', '2c2c34')[int(r.integers(6))]; bar_(s, x, yy - h, x + q, yy, c); s.fill(s.rect(x + 2, yy - h + 2, x + q * .55, yy - 2) & (s.X.astype(int) % 2 == 0), hexc(c) * .55); s.glowfill(s.rect(x + q * .62, yy - h + 2, x + q - 2, yy - h + 5), hexc(('ffc860', 'a0e8a0', 'ffa050')[int(r.integers(3))]), .9); s.fill(s.disc(x + q * .8, yy - 3.4, 1.7), hexc('d8d0c0')); r.random() < .5 and s.fill(s.line([(x + q * .3, yy - h), (x + q * .3 + 5, yy - h - 9)], 1), hexc('b8bcc4')); r.random() < .3 and s.lamps.append((x + q * .8, yy - h + 3, 24, hexc('ffc860'), .5)); x += q + 2
            bar_(s, w, 74 - j * 14, w + 152, 74 - j * 14 + 2, '5a4434')
    bar_(s, 156, 0, 254, 76, '2a2420'); bar_(s, 164, 8, 246, 60, '141a24'); s.fill(s.rect(164, 8, 246, 60), hexc('1c2432'), lit=False); ktext(s, '다', 214, 6, 1.6, WHT, .75); star5(s, 236, 50, 6, WHT, 1.0); s.skyline(60, 42, 5233, .4, 'b1', 0, wins=10, x0=164, x1=246); s.lamps.append((205, 30, 90, hexc('dce4ff'), .5)); s.fill(s.rect(0, 76, W, H), hexc('3a302a')); bar_(s, 130, 78, 280, 83, '8a6a48'); bar_(s, 138, 83, 272, 98, '5a4430'); s.fill(s.line([(204, 78), (204, 66)], 2), hexc('8a8e98')); s.fill(ell(s, 204, 62, 4.6, 5.6), hexc('b8bcc8')); s.glowfill(s.disc(214, 75, 1.8), hexc(RED), 1.0); s.lamps.append((214, 74, 60, hexc(RED), .7)); fig(s, 252, 98, 6.8, hair='8a8488', coat='6a5a3a'); han(s, 162, 103, 7.8); return s
@scene
def snw_hq():
    """관리국 정문: 달걀이 흐르는 유리, 양동이 옆에 앉은 사람, 까만 눈 더미"""
    s = Scene('wd', 5241); s.sky(horizon=30, cloud_y=(2, 20)); s.fill(s.rect(0, 0, W, 78), hexc('9a9ea4')); [bar_(s, x, 0, x + 6, 78, '848a92') for x in range(0, W, 46)]; bar_(s, 92, 0, 318, 14, '5e6670'); ktext(s, '대한헌터관리국', 158, 0, .82, 'f0f0ea'); bar_(s, 110, 14, 300, 80, '4a525c')
    for x in (114, 162, 210, 256): s.fill(s.rect(x, 18, x + 42, 78), hexc('8ea8b4')); s.fill(s.poly([(x, 18), (x + 16, 18), (x, 50)]), hexc('c8dce4'), .5); s.fill(s.rect(x + 36, 44, x + 39, 56), hexc('c8ccd0'))
    for x, y in ((134, 34), (182, 28), (232, 40), (276, 32)): s.fill(s.disc(x, y, 5) | s.rect(x - 1.4, y, x + 1, y + 17) | s.rect(x + 2, y, x + 3.6, y + 10), hexc('fff4d8')); s.fill(s.disc(x, y, 2.6) | s.rect(x - .6, y + 2, x + .6, y + 12), hexc('ffb82c'))
    s.fill(s.disc(206, 50, 4) | s.rect(205, 50, 207, 62), hexc('c83a2c')); s.fill(s.rect(0, 78, W, H), hexc('8a8e92')); [bar_(s, 96 - i * 8, 80 + i * 6, 314 + i * 8, 86 + i * 6, ('a8acb0', '989ca2')[i % 2]) for i in range(3)]; heap(s, 46, 100, 40, 9, 5242); heap(s, 372, 100, 38, 8, 5243); s.fill(s.poly([(134, 84), (148, 84), (146, 96), (136, 96)]), hexc('4a8ac0')); fig(s, 118, 96, 6.0, hair='8a8488', coat='5a8a6a'); tae(s, 212, 101, 7.4); fig(s, 288, 100, 6.4, hair='1c1a20', coat='2a3a5a'); bar_(s, 294, 78, 306, 82, 'd8ccb0'); bsnow(s, 130, 5244); return s
@scene
def snw_mastday():
    """남산의 낮: 붉은 철탑과 숙직실, 도토리를 문 다람쥐들, 꼭대기의 하얀 한 장"""
    s = Scene('wd', 5251); s.sky(horizon=56, cloud_y=(6, 36)); s.skyline(62, 46, 5252, .6, 'b1', .04); skyl(s, 1, .8, .7, 14, False, None); s.fill(s.poly([(0, 78), (90, 62), (205, 56), (320, 62), (W, 76), (W, H), (0, H)]), hexc('6a6a4c')); s.fill(s.poly([(0, 78), (90, 62), (205, 56), (320, 62), (W, 76), (W, H), (0, H)]) & (s.noise(10, 5, 2, seed=5253) > .56), hexc('b07a3c')); mast(s, 214, 70, 14, 34, False); s.fill(s.poly([(212, 14), (220, 12), (221, 19), (213, 20)]), hexc('ffffff'))
    bar_(s, 268, 56, 344, 88, 'c8c0ac'); s.fill(s.poly([(262, 58), (274, 46), (338, 46), (350, 58)]), hexc('6a4a3c')); s.glowfill(s.rect(280, 64, 304, 78), hexc('ffdc98'), .6); bar_(s, 316, 64, 332, 88, '5a4030'); heap(s, 306, 47, 34, 3, 5254)
    for x, y, d in ((46, 90, 1), (74, 95, 1), (104, 90, 1), (134, 96, 1), (246, 97, 1)): s.fill(ell(s, x, y - 3, 5.6, 4.4), hexc('3a2a1c'), .8); s.fill(ell(s, x, y - 3, 4.4, 2.8), hexc('5e3a22')); s.fill(s.disc(x + 4.4, y - 5.4, 2.2), hexc('5e3a22')); s.fill(ell(s, x - 5, y - 6.4, 2.4, 5), hexc('7a4c2c')); s.fill(s.disc(x + 6.4, y - 4, 1.1), hexc('d8a860'))
    fig(s, 292, 99, 6.4, hair='c8c4bc', coat='4a5a6a'); tae(s, 168, 102, 7.2); bsnow(s, 110, 5255); return s
@scene
def snw_soup():
    """급식소: 김 오르는 솥 셋, 골목을 접은 줄, 국자 하나"""
    s = Scene('wd', 5261); s.t = dict(s.t, amb=.84, ambc=(1.03, 1.0, .95)); s.fill(ONE(), hexc('9a948c')); [s.fill(s.rect(0, y, W, y + 1), hexc('8a847c')) for y in range(4, 60, 9)]; s.fill(s.poly([(20, 14), (390, 14), (404, 26), (6, 26)]), hexc('4a7a6a')); [s.fill(s.poly([(20 + i * 37, 14), (38 + i * 37, 14), (39 + i * 38, 26), (19 + i * 38, 26)]), hexc('e8e4d4')) for i in range(10)]; heap(s, 205, 15, 180, 4, 5262); s.fill(s.rect(0, 74, W, H), hexc('7c7a78')); bulb(s, 120, 34, 100, .7, cord=False); bulb(s, 290, 34, 100, .7, cord=False)
    r = rnd(5263); crowd(s, [(x, 73 + (i % 2) * 2, 4.4) for i, x in enumerate(range(8, W, 15))], seed=5264); bar_(s, 64, 74, 346, 80, 'b89468'); bar_(s, 70, 80, 340, 96, '8a6c4a')
    for x in (116, 205, 294): bar_(s, x - 22, 58, x + 22, 76, '8a9098'); s.fill(ell(s, x, 58, 22, 4.6), hexc('b8bec6')); s.fill(ell(s, x, 58, 19, 3.4), hexc('e8dcb8')); [s.fill(ell(s, x + a, 58 + b, 2.4, 1), hexc('fbf8ec')) for a, b in ((-9, .4), (2, -1), (9, .8))]; steam_(s, x, 53, 6, .55)
    s.fill(s.line([(205, 58), (218, 42)], 2), hexc('c8ccd4')); fig(s, 250, 101, 6.8, hair='8a8488', coat='b0705a'); s.fill(s.rect(243, 60, 257, 92), hexc('f0ece0'), .85); tae(s, 160, 103, 7.4); return s
# ================================================================ 월요일 밤의 산
def nam(theme, seed, hill=66):
    s = Scene(theme, seed); s.sky(horizon=58, cloud_y=(6, 36)); s.skyline(64, 46, seed + 1, .5, 'b1', .04, wins=40); s.fill(s.poly([(0, 86), (90, hill + 6), (205, hill), (320, hill + 6), (W, 84), (W, H), (0, H)]), hexc('2c322c')); s.fill(s.poly([(0, 86), (90, hill + 6), (205, hill), (320, hill + 6), (W, 84), (W, H), (0, H)]) & (s.noise(8, 5, 2, seed=seed + 2) > .56), hexc('3c4438')); return s
@scene
def snw_mast():
    """남산의 밤: 종이 비늘로 덮인 하얀 철탑, 입이 백 개인 얼굴, 중계차의 붉은 등"""
    s = nam('wn', 5271); skyl(s, 0, .8, .55, 14, False, None); X = 214; mast(s, X, 92, -6, 46, True, 5272, .6); r = rnd(5273)
    for y, w in ((20, 30), (38, 42), (56, 32)):
        s.fill(s.rect(X - w, y, X + w, y + 2), hexc('dce0e8')); [s.fill(s.line([(X + d * w, y), (X + d * 8, y - 9)], 1), hexc('b8bcc8')) for d in (-1, 1)]
        for x in np.arange(X - w, X + w, 5): h = r.uniform(7, 17); s.fill(s.poly([(x, y + 1), (x + 4.4, y + 1), (x + 4 + r.uniform(-1, 1), y + h), (x + .6 + r.uniform(-1, 1), y + h + r.uniform(-2, 2))]), hexc(('fbfbff', 'e0e4ee', 'cdd2de')[int(r.integers(3))])); r.random() < .55 and (s.fill(ell(s, x + 2.2, y + h * .6, 1.9, 1.3), hexc('14141c'), lit=False), s.fill(ell(s, x + 2.2, y + h * .6 + .5, 1.1, .6), hexc('7a2830'), lit=False))
    s.fill(ell(s, X, 8, 11, 9), hexc('f4f6fc')); s.fill(ell(s, X, 11, 7, 3.4), hexc('14141c'), lit=False); s.fill(ell(s, X, 12.4, 4.6, 1.4), hexc('8a2a34'), lit=False); s.lamps.append((X, 34, 120, hexc('f0f4ff'), .7))
    bar_(s, 316, 74, 376, 94, 'e4e8ec'); s.fill(s.poly([(376, 80), (386, 80), (394, 88), (394, 94), (376, 94)]), hexc('e4e8ec')); bar_(s, 322, 78, 340, 86, '3a4a5a'); [s.fill(s.disc(x, 95, 4.4), hexc('14161a')) for x in (330, 380)]; s.fill(s.line([(348, 74), (348, 60)], 1), hexc('c8ccd4')); s.fill(ell(s, 348, 58, 8, 3.6), hexc('d0d4dc')); siren(s, 362, 73, RED, 44); fig(s, 296, 99, 6.4, **YUNS); tae(s, 132, 102, 7.4); han(s, 96, 102, 7.8); [s.fill(s.poly([(x, y), (x + 4, y - 1), (x + 5, y + 3), (x + 1, y + 4)]), hexc('f4f6ff'), .9, lit=False) for x, y in zip(r.uniform(60, 360, 22), r.uniform(18, 84, 22))]; bsnow(s, 90, 5274); return s
@scene
def snw_van():
    """중계차 안: 접이의자, 마이크와 붉은 등, 선반의 확성기, 작은 화면 속 반쯤 빈 회의장"""
    s = Scene('wn', 5281); s.t = dict(s.t, amb=.50, ambc=(1.02, .98, .98)); s.fill(ONE(), hexc('3c444e')); s.fill(s.poly([(0, 0), (W, 0), (376, 12), (34, 12)]), hexc('262c34')); s.fill(s.poly([(0, H), (W, H), (376, 84), (34, 84)]), hexc('2c3038')); [bar_(s, 40 + i * 48, 16, 84 + i * 48, 30, '1c222a') for i in range(3)]; r = rnd(5282); [s.glowfill(s.disc(x, y, 1.1), hexc(('ff5a4a', '6ae08a', 'ffc860')[int(r.integers(3))]), .9) for x, y in zip(r.uniform(44, 180, 28), r.uniform(18, 28, 28))]
    bar_(s, 40, 34, 178, 70, '12161c'); s.glowfill(s.rect(44, 37, 174, 67), hexc('6a7c94'), .55); [s.fill(ell(s, 109, 86, 64 - j * 12, 40 - j * 9) & ~ell(s, 109, 86, 60 - j * 12, 37 - j * 9) & s.rect(44, 37, 174, 67), hexc('2c3a4c'), lit=False) for j in range(4)]; [s.fill(s.rect(a, b, a + 2.4, b + 3), hexc(c), lit=False) for a, b, c in zip(r.uniform(54, 166, 26), r.uniform(50, 64, 26), ['20242c', 'c8b094'] * 13)]; bar_(s, 100, 42, 118, 48, 'e8ecf4', 1, False); s.lamps.append((109, 52, 90, hexc('a8c0e0'), .6))
    bar_(s, 214, 22, 340, 25, '6a7480'); s.fill(s.poly([(236, 13), (258, 5), (258, 23), (236, 18)]), hexc('e0dcd0')); s.fill(ell(s, 259, 14, 2.4, 9), hexc('c83a30')); bar_(s, 228, 13, 238, 18, 'b83c30'); s.fill(s.line([(240, 18), (241, 23)], 2), hexc('b83c30')); boxm(s, 290, 22, 24, 10, '8a7a5a', False)
    bar_(s, 200, 70, 350, 74, '6a5c4c'); bar_(s, 206, 74, 344, 86, '463c32'); s.fill(s.line([(262, 70), (258, 56), (264, 48)], 2), hexc('8a929c')); s.fill(ell(s, 267, 45, 5, 6), hexc('2c3038')); s.fill(ell(s, 266, 43, 3, 3), hexc('6a7480')); s.glowfill(s.disc(296, 66, 3.4), hexc(RED), 1.1); s.lamps.append((296, 64, 110, hexc(RED), .8)); s.fill(s.poly([(214, 68), (238, 66), (242, 71), (216, 73)]), hexc('f4f0e4')); [s.fill(s.line([(218, 69 + i), (234 - i * 2, 67.8 + i)], 1), hexc('4a4a54'), .8) for i in range(3)]
    wfold(s, 232, 100, 2.0, '8a929c'); tae(s, 232, 103, 7.4); fig(s, 322, 101, 6.8, **YUNS); s.fill(s.rect(372, 10, W, 92), hexc('0c1018'), lit=False); bsnow(s, 0, 1); [s.fill(s.rect(x, y, x + 1.6, y + 1.4), hexc('3a404c'), lit=False) for x, y in zip(r.uniform(376, 408, 18), r.uniform(12, 90, 18))]; bar_(s, 369, 6, 373, 94, '5a636e'); return s
@scene
def snw_card():
    """철탑 꼭대기: 까만 서울과 하얀 글씨 사이에 앉은 사람, 허공에 뜬 카드 한 장"""
    s = Scene('wn', 5291); s.sky(horizon=92, cloud_y=(30, 70)); s.skyline(H, 84, 5292, .3, 'b2', .1, wins=60); skyl(s, 2, 1.1, .8, -120, True, (330, 2)); [s.fill(s.line([(x, H), (205 + (x - 205) * .28, 66)], 2), hexc('e8eaf0')) for x in (150, 260)]; [s.fill(s.line([(205 - 52 * t, 66 + 38 * t), (205 + 52 * t, 66 + 38 * t)], 1), hexc('c0c4d0')) for t in (.3, .6, .9)]; bar_(s, 178, 64, 234, 67, 'd0d4dc'); sit(s, 200, 65, 7.0, dict(hair='f4f6fc', coat='1c1d24', legs='14151b', skin='f8e6dc')); s.fill(s.line([(188, 46), (180, 54)], 2), hexc('a8acb8')); s.fill(ell(s, 179, 56, 3.6, 3), hexc('c8ccd6'))
    s.fill(s.poly([(236, 38), (264, 33), (269, 52), (241, 57)]), hexc('ffffff'), lit=False); [s.fill(s.line([(241, 41 + i * 3.6), (262 - i * 3, 37.4 + i * 3.6)], 1), hexc('6a6e7c'), .9, lit=False) for i in range(3)]; s.fill(s.poly([(245, 52), (261, 49.4), (261.6, 52.6), (245.6, 55)]) & ~s.poly([(246, 52.8), (260.4, 50.4), (260.8, 52), (246.4, 54.2)]), hexc('2c3040'), lit=False); s.lamps.append((252, 45, 90, hexc('f0f4ff'), .9)); bsnow(s, 80, 5293); return s
@scene
def snw_mics():
    """두 개의 마이크: 왼쪽의 중계차와 붉은 등, 오른쪽의 철탑과 국자, 가운데의 일곱 불빛"""
    s = nam('wn', 5301, 74); skyl(s, 0, .72, .6, 4, True, (300, 0)); bar_(s, 20, 58, 110, 92, 'c8ccd2'); bar_(s, 26, 62, 84, 86, '1c222a'); s.glowfill(s.rect(28, 64, 82, 84), hexc('ffd8a0'), .35); s.lamps.append((56, 74, 80, hexc('ffd090'), .8)); [s.fill(s.disc(x, 93, 5), hexc('101216')) for x in (38, 94)]; siren(s, 98, 56, RED, 70); tae(s, 52, 92, 5.4); s.fill(s.line([(66, 86), (66, 72)], 1), hexc('9aa2ac')); s.fill(ell(s, 66, 70, 2.6, 3.4), hexc('d8dce4')); fig(s, 128, 98, 6.4, **YUNS)
    mast(s, 366, 96, 40, 44, False); bar_(s, 350, 52, 382, 55, 'c8ccd6'); han(s, 362, 52, 4.4); s.fill(s.line([(356, 34), (348, 28)], 1), hexc('c8ccd6')); s.fill(ell(s, 346, 27, 3, 2.2), hexc('e8ecf4')); s.lamps.append((346, 27, 50, hexc('ffd8a0'), .8)); [s.fill((np.abs(np.hypot(s.X - 346, s.Y - 27) - q) < .7) & (s.X < 340) & (s.Y > 27), hexc('ffe0a8'), .5, lit=False) for q in (12, 20, 28)]; [s.fill((np.abs(np.hypot(s.X - 146, s.Y - 62) - q) < .7) & (s.X > 148) & (s.Y < 62), hexc('ff9a80'), .5, lit=False) for q in (8, 14, 20)]
    for i in range(7): x = 168 + i * 19; y = 58 - abs(i - 3) ** 1.5 * -1.6; s.glowfill(s.disc(x, y, 2.6), hexc('ffd880' if i % 2 == 0 or i == 3 else 'a89878'), 1.0 if i % 2 == 0 or i == 3 else .35); s.lamps.append((x, y, 26, hexc('ffd080'), .5))
    bsnow(s, 110, 5302); return s
@scene
def snw_foot():
    """별표 밑의 한 줄: 하늘의 귀퉁이를 당긴 실, 발판에 선 두 사람"""
    s = Scene('wn', 5311); s.sky(horizon=96, cloud_y=(30, 74)); s.skyline(H, 86, 5312, .3, 'b2', .06, wins=110); ktext(s, '소거된다', 8, -8, 3.2, WHT, .8); star5(s, 262, 24, 15, WHT, 1.2); s.lamps.append((262, 26, 150, hexc('eef2ff'), .9)); [ktext(s, t, 286, 20 + i * 14, .86, 'fffbe8', 1.0) for i, t in enumerate(('같이 당기면', '둘 다 열린다'))]; bar_(s, 150, 88, 300, 91, 'd8dce4'); [s.fill(s.line([(x, 91), (205 + (x - 205) * 1.4, H)], 2), hexc('c0c4d0')) for x in (160, 290)]
    [s.glowfill(s.line([(186, 64), (220, 42), (256, 30 + i * 2)], 1), hexc('fff4d8'), .8) for i in range(2)]; han(s, 178, 88, 7.4); tae(s, 236, 88, 7.2); s.fill(s.line([(242, 58), (256, 46)], 2), hexc('e6c6ac')); s.glowfill(s.disc(257, 45, 1.6), hexc('fffbe8'), 1.0); bsnow(s, 60, 5313); return s
@scene
def snw_fog():
    """해협: 물 위를 걸어오는 안개의 벽, 절벽 끝의 쌍안경, 안개 속의 빈 빨랫줄"""
    s = Scene('wd', 5321); s.t = dict(s.t, amb=.74, ambc=(.94, 1.0, 1.04)); s.fill(ONE(), hexc('6a7884')); s.rgb = s.rgb * (1 - .3 * np.clip(s.Y / H, 0, 1))[..., None]; s.fill(s.rect(0, 62, W, H), hexc('3c4e5c')); [s.fill(s.rect(x, y, x + a, y + 1), hexc('6a8090'), .7) for x, y, a in zip(rnd(5322).uniform(0, W, 60), rnd(5323).uniform(64, 98, 60), rnd(5324).uniform(6, 30, 60))]
    r = rnd(5325); m = np.zeros((H, W), bool)
    for x in range(-10, 250, 13): m |= ell(s, x, 60 - r.uniform(0, 10), r.uniform(18, 30), r.uniform(26, 46)) & (s.Y < 80)
    m |= (s.X < 256 + (s.Y - 80) * .3) & (s.Y > 40) & (s.Y < 80 + 2 * np.sin(s.X * .13)); s.fill((s.X < 262) & (s.Y >= 79) & (s.Y < 92) & (s.noise(20, 2, 2, seed=5329) > .48), hexc('c4d0d6'), .5, lit=False); s.fill(m, hexc('d4dce0'), .94, lit=False); s.fill(m & (s.noise(30, 9, 3, seed=5326) > .54), hexc('b0bcc4'), .7, lit=False); s.fill(m & (s.noise(24, 7, 3, seed=5327) > .62), hexc('f4f8f8'), .8, lit=False); [s.fill(s.line([(x, 34), (x, 58)], 1), hexc('6a7680'), .55, lit=False) for x in (84, 158)]; s.fill(s.line([(84, 37), (120, 42), (158, 37)], 1), hexc('5a666e'), .6, lit=False); [s.fill(s.rect(x, 39 + d, x + 1.4, 42 + d), hexc('5a666e'), .7, lit=False) for x, d in ((100, 0), (120, 2.6), (140, 0))]
    s.fill(s.poly([(292, H), (300, 66), (318, 54), (W, 48), (W, H)]), hexc('dcdcd0')); s.fill(s.poly([(292, H), (300, 66), (318, 54), (W, 48), (W, H)]) & (s.noise(5, 14, 2, seed=5328) > .58), hexc('b4b4a8')); s.fill(s.poly([(314, 57), (318, 53), (W, 47), (W, 52)]), hexc('6a7a54')); [bar_(s, x, 26, x + 9, 51, '4a5662') for x in (372, 384, 396)]; fig(s, 344, 58, 5.2, hair='8a7a6c', coat='1e2a44', legs='1a2030'); s.fill(s.rect(332, 13, 340, 17), hexc('12141a')); return s
@scene
def snw_dock():
    """새벽 선착장: 드럼통 불과 고구마, 낮은 물안개, 이름이 녹슨 배의 사진 한 장"""
    s = Scene('we', 5331); s.t = dict(s.t, sky=[(0, '28344c'), (40, '566480'), (70, 'a0909c'), (90, 'dcb8a0')], amb=.70, ambc=(.98, .98, 1.02)); s.sky(horizon=54, cloud_y=(4, 30)); skyl(s, 0, .7, .4, 0, False, None); s.skyline(56, 40, 5332, .55, 'b1', .05, wins=24); tower(s, 96, 15, -4, 56); river(s, 56, 80, .7); fog(s, 62, 9, .7, 5333, 'dce0e8'); fog(s, 72, 7, .6, 5334, 'e8e4e8')
    s.fill(s.poly([(120, 82), (W, 74), (W, H), (90, H)]), hexc('6a5644')); [s.fill(s.line([(120 + i * 30, 81 - i * .8), (96 + i * 34, H)], 1), hexc('4a3a2e')) for i in range(11)]; [bar_(s, x, 66, x + 5, 86, '4a3a2e') for x in (124, 396)]; bar_(s, 230, 68, 258, 96, '8a4a34'); s.fill(ell(s, 244, 68, 14, 3.6), hexc('5a2c20')); s.glowfill(ell(s, 244, 67, 11, 2.6), hexc('ffa040'), 1.0); [s.glowfill(s.poly([(238 + i * 5, 67), (240 + i * 5, 54 - (i % 2) * 5), (244 + i * 5, 67)]), hexc(('ff8a30', 'ffc050')[i % 2]), .8) for i in range(3)]; s.lamps.append((244, 62, 170, hexc('ff9a50'), 1.2)); [s.fill(ell(s, 236 + i * 5, 68.6, 3, 1.4), hexc('8a3a4a')) for i in range(4)]
    s.fill(s.poly([(14, 78), (20, 66), (92, 66), (104, 60), (108, 78)]), hexc('4a3c40')); s.fill(s.poly([(14, 78), (20, 66), (92, 66), (104, 60), (108, 78)]) & (s.noise(8, 5, 2, seed=5335) > .56), hexc('8a4a34')); bar_(s, 26, 52, 50, 66, '7a7468'); bar_(s, 32, 40, 38, 52, '8a4a34')
    goc(s, 288, 99, 7.0); tae(s, 200, 101, 7.4); han(s, 166, 101, 7.8); cat(s, 316, 98, 1.5, '3a3a42', -1); return s
@scene
def snw_end():
    """눈이 그친 밤: 옥상마다 걸린 천의 별표, 까만 무더기로 글자를 맞추는 아이들"""
    s = Scene('wn', 5341); s.t = dict(s.t, amb=.66, ambc=(1.0, .99, 1.02)); s.sky(horizon=58, cloud_y=(26, 40)); s.skyline(66, 44, 5342, .45, 'b1', .04, wins=120); tower(s, 60, 13, -4, 62); skyl(s, 0, .76, .55, 4, True, (300, 0)); ktext(s, '같이 당기면 둘 다 열린다', 246, 27, .8, 'fffbe8', 1.0)
    for x, w, h, c in ((92, 60, 34, '4c5260'), (160, 54, 26, '5a5250'), (296, 62, 26, '4a5660')): bar_(s, x, 72 - h, x + w, 74, c); r = rnd(int(x)); [s.glowfill(s.rect(a, b, a + 4, b + 5), hexc('ffd898'), .7) for a in np.arange(x + 6, x + w - 6, 11) for b in np.arange(76 - h, 66, 10) if r.random() < .6]
    for x, y, w, t in ((94, 34, 58, '나도 봄'), (166, 42, 34, '봄'), (304, 43, 46, '여기도')): s.fill(s.poly([(x, y), (x + w, y - 1), (x + w + 1, y + 13), (x + 1, y + 14)]), hexc('f4f2ea')); [s.fill(s.line([(x + 6, y + 6.6), (x + 6 + np.cos(-np.pi / 2 + i * 1.2566) * 3.8, y + 6.6 + np.sin(-np.pi / 2 + i * 1.2566) * 3.8)], 1), hexc('2a3a6a')) for i in range(5)]; ktext(s, t, x + 12, y + .4, .72, '2a3a6a')
    s.fill(s.rect(0, 74, W, H), hexc('3c4048')); s.lamps += [(240, 60, 130, hexc('ffd090'), 1.0)]; s.fill(s.rect(238, 40, 241, 84), hexc('2a2e36')); s.glowfill(s.rect(234, 36, 245, 41), hexc('ffe0a0'), 1.0); heap(s, 120, 98, 44, 11, 5343); heap(s, 372, 96, 32, 9, 5344)
    ktext(s, '하람', 196, 84, 1.0, '0c0e14', 0, .95, .8); [fig(s, x, y, k, hair=h, coat=c) for x, y, k, h, c in ((178, 98, 4.2, '2a2622', 'd86a4a'), (246, 97, 4.0, '4a3226', '4a8ac0'), (262, 99, 4.4, '1c1a20', 'e0b03c'))]; goc(s, 300, 101, 4.6); tae(s, 326, 102, 4.9); han(s, 352, 102, 5.2); cat(s, 152, 96, 1.3, '3a3a42', 1); return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(S22); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S22[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
