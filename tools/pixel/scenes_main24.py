# 본 게임 24챕터 장소 그림. 사용: python3 tools/pixel/scenes_main24.py <폴더> [이름 …]
# 색으로 묶는다: 6월의 볕과 하얀 집(바깥) / 색색의 더블린 / 호박색 등과 초록 갓의 지하 도서관(아래로 갈수록 청록)
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main23 import *
import scenes_main23 as V
import kit
S24 = {}
def scene(f): S24[f.__name__] = f; return f
CRM, INKB, AMB, GRN = 'f8f0dc', '2a2430', 'ffcf7a', '2f7a5c'
kit.TH.update({
 # 지하 도서관: 호박색 등, 밤색 나무
 'xl': dict(sky=[(0, '3a2a24'), (90, '6a4a34')], glow=(205, 20, 'ffd890', .2), moon=None, stars=0, cloud=('3a2a24', '6a4a34'), haze='7a5a40', amb=.70, ambc=(1.08, .98, .86), lamp='ffd080', win='ffe0a0', sea=('20403c', '3c7466', 'e0f4dc'),
            b1='8a6a4c', b2='6a4c36', b3='463024', ground='6a4c36', wall='8a6448', wall2='6a4a34', floor='7a5438', ceil='3a2820', trim='c8a060', leaf='5a8a5c'),
 # 아래로 자란 탑: 청록 그늘과 층마다 하나씩 켜진 불
 'xw': dict(sky=[(0, '1c3a3c'), (90, '0a181e')], glow=(205, 60, 'ffc870', .1), moon=None, stars=0, cloud=('16282c', '2c4a4a'), haze='2c5450', amb=.56, ambc=(.96, 1.02, .98), lamp='ffc870', win='ffd488', sea=('0c2024', '2c5c58', 'd4f0e4'),
            b1='4a6a60', b2='2f4a46', b3='182a2c', ground='3a4a42', wall='4c6458', wall2='34483f', floor='54442f', ceil='122024', trim='b89858', leaf='4a7a5a'),
})
for _k in ('xl', 'xw'): kit.TH[_k] = {**kit.TH['vi'], **kit.TH[_k]}
# ---------------------------------------------------------------- 도구
_hx = hexc
def hexc(h): return _hx(h) if isinstance(h, str) else np.clip(np.array(h, float), 0, 1)
def bar_(s, x0, y0, x1, y1, c, a=1.0, lit=True): s.fill(s.rect(x0, y0, x1, y1), hexc(c), a, lit=lit)
def line_(s, pts, w, c, a=1.0, lit=True): s.fill(s.line(pts, max(1, int(w))), hexc(c), a, lit=lit)
def poly_(s, pts, c, a=1.0, lit=True): m = s.poly(pts); s.fill(m, hexc(c), a, lit=lit); return m
BK = ('8a3a34', '2f5a7a', '4a6a44', 'c89a4a', '5a3a6a', 'a8623a', '3a7a74', 'd8c8a4', '7a2c44')
def shelf(s, x0, x1, y0, y1, rows=4, seed=1, wood='6a4630', dark=1.0, gap=.08, cols=BK):
    """책이 빼곡한 서가"""
    r = rnd(seed); bar_(s, x0, y0, x1, y1, tuple(hexc(wood) * .55 * dark)); rh = (y1 - y0) / rows
    for j in range(rows):
        b = y0 + (j + 1) * rh - 1.6; x = x0 + 2
        while x < x1 - 2.5:
            w = float(r.uniform(1.8, 3.8)); h = float(r.uniform(.62, .9)) * (rh - 2.4)
            if r.uniform() > gap: c = hexc(cols[int(r.integers(len(cols)))]) * dark; bar_(s, x, b - h, min(x + w - .5, x1 - 2), b, tuple(c)); (w > 2.6 and h > 6) and bar_(s, x, b - h * .72, min(x + w - .5, x1 - 2), b - h * .58, 'f0dca4', .55)
            x += w
        bar_(s, x0, b, x1, b + 1.8, tuple(hexc(wood) * dark))
    bar_(s, x0, y0, x0 + 2, y1, tuple(hexc(wood) * 1.1 * dark)); bar_(s, x1 - 2, y0, x1, y1, tuple(hexc(wood) * .9 * dark)); bar_(s, x0 - 1, y0 - 2, x1 + 1, y0 + 1, tuple(hexc(wood) * 1.25 * dark))
def glamp(s, x, y, k=1.0, r=64, a=.9):
    """초록 갓을 쓴 책상 등"""
    bar_(s, x - .8 * k, y - 9 * k, x + .8 * k, y, 'c89a48'); s.fill(ell(s, x, y, 4 * k, 1.2 * k), hexc('c89a48')); s.glowfill(s.poly([(x - 6 * k, y - 9 * k), (x + 6 * k, y - 9 * k), (x + 4 * k, y - 13.6 * k), (x - 4 * k, y - 13.6 * k)]), hexc('3aa070'), .5)
    s.glowfill(s.rect(x - 5 * k, y - 9 * k, x + 5 * k, y - 8 * k), hexc('fff0b0'), .9); s.lamps.append((x, y - 6 * k, r, hexc('ffd080'), a))
def table(s, x0, x1, y, h=20, c='a06a40', legs=2):
    """긴 책상"""
    bar_(s, x0, y, x1, y + 3.4, c); bar_(s, x0, y + 3.4, x1, y + 5, tuple(hexc(c) * .62)); [bar_(s, x, y + 5, x + 3.4, y + h, tuple(hexc(c) * .7)) for x in np.linspace(x0 + 5, x1 - 8, legs)]
def chair(s, x, y, k=1.0, c='7a4c30', cushion=None, d=1):
    bar_(s, x - 5 * k, y - 9 * k, x + 5 * k, y - 7.4 * k, c); [bar_(s, x + a * k, y - 7.6 * k, x + a * k + 1.6 * k, y, tuple(hexc(c) * .75)) for a in (-5, 3.6)]; q = x - d * 4.6 * k; bar_(s, q - .9 * k, y - 22 * k, q + .9 * k, y - 8 * k, c); bar_(s, x - 5 * k, y - 21 * k, x + 5 * k, y - 18.6 * k, c); bar_(s, x - 5 * k, y - 16 * k, x + 5 * k, y - 14.4 * k, c); bar_(s, x + d * 4.6 * k - .9 * k, y - 21 * k, x + d * 4.6 * k + .9 * k, y - 8 * k, c)
    if cushion: s.fill(ell(s, x, y - 9.6 * k, 5.4 * k, 1.8 * k), hexc(cushion))
def apron(s, x, y, k, face=False, d=1, arm=None, dress='6a8a9a', wear=True, a=1.0):
    """앞치마의 사람: 종이로 쓴 사람. 얼굴이 번져 있고, 이름이 돌아오면 또렷해진다"""
    fig(s, x, y, k, hair='3a302c' if face else 'b8ab94', coat=dress if face else 'dfe6ea', legs='8a7a68' if face else 'e8dcc4', skin='f0d4bc' if face else 'f4ead8', arm=arm)
    if wear: poly_(s, [(x - 1.5 * k, y - 6.2 * k), (x + 1.5 * k, y - 6.2 * k), (x + 2.0 * k, y - 2.2 * k), (x - 2.0 * k, y - 2.2 * k)], 'ffffff', a); bar_(s, x - .8 * k, y - 4.2 * k, x + .8 * k, y - 3.4 * k, 'dfe4e6')
    s.fill(ell(s, x - d * 1.5 * k, y - 7.6 * k, .8 * k, 1.1 * k), hexc('3a302c' if face else 'b8ab94'))
    if not face: s.fill(s.disc(x, y - 8 * k, 1.15 * k) & (s.noise(3, 2, 2, seed=int(x)) > .42), hexc('cfc4ae'), .8); [line_(s, [(x - 1.1 * k, y - (8.5 - i * .5) * k), (x + 1.1 * k, y - (8.4 - i * .5) * k)], 1, 'a89c86', .55) for i in range(3)]
def pcard(s, x, y, k=1.0, t=0.0, back=False, c='fffdf6', mark=None):
    """트럼프 한 장"""
    p = lambda u, v: (x + (u * np.cos(t) - v * np.sin(t)) * k, y + (u * np.sin(t) + v * np.cos(t)) * k); poly_(s, [p(-2.6, -3.6), p(2.6, -3.6), p(2.6, 3.6), p(-2.6, 3.6)], c); line_(s, [p(-2.6, 3.6), p(2.6, 3.6)], 1, 'b8a890')
    if back: poly_(s, [p(-1.7, -2.7), p(1.7, -2.7), p(1.7, 2.7), p(-1.7, 2.7)], 'b84a4a')
    if mark: s.fill(s.disc(*p(0, 0), max(.9, 1.1 * k)), hexc(mark))
def pencil(s, x, y, t=-.9, L=11, w=2):
    x2, y2 = x + L * np.cos(t), y + L * np.sin(t); line_(s, [(x, y), (x2, y2)], w, 'f0b840'); line_(s, [(x, y), (x + 2 * np.cos(t), y + 2 * np.sin(t))], w, '3a302c'); line_(s, [(x2 - 1.6 * np.cos(t), y2 - 1.6 * np.sin(t)), (x2, y2)], w, 'e07a6a')
def bigben(s, x, y, h=74, k=1.0, lit_=True, hz=0.0):
    """강가의 시계탑: 허리 위로는 새로 바른 듯 하얗고, 꼭대기에 불이 켜져 있다"""
    w = 7.4 * k; C = lambda c: tuple(hexc(c) * (1 - hz) + s.C('haze') * hz); bar_(s, x - w, y - h * .72, x + w, y, C('d8c08c')); s.fill(s.rect(x - w, y - h * .72, x + w, y) & (s.X.astype(int) % 4 == 0), np.array(C('b09a68')), .7); [bar_(s, x - w, y - h * v, x + w, y - h * v + 1.2, C('a88c5a')) for v in (.14, .28)]
    bar_(s, x - w, y - h * .72, x + w, y - h * .36, 'fdfdfa'); s.fill(s.rect(x - w, y - h * .72, x + w, y - h * .36) & (s.X.astype(int) % 4 == 0), hexc('dfe6ea'), .8); bar_(s, x - w * 1.16, y - h * .78, x + w * 1.16, y - h * .53, 'ffffff'); s.fill(s.disc(x, y - h * .655, w * .84), hexc('fffef6')); s.fill(np.abs(np.hypot(s.X - x, s.Y - (y - h * .655)) - w * .84) < .9, hexc('8a98a4')); cy = y - h * .655
    line_(s, [(x, cy), (x + w * .5, cy + w * .3)], 1.6, INKB, 1, False); line_(s, [(x, cy), (x + w * .72, cy + w * .16)], 1, INKB, 1, False); poly_(s, [(x - w * 1.1, y - h * .78), (x, y - h * 1.06), (x + w * 1.1, y - h * .78)], 'f4f8fa')
    if lit_: s.glowfill(s.disc(x, y - h * .86, 2.2 * k), hexc('fffbe0'), 1.0); s.lamps.append((x, y - h * .86, 46 * k, hexc('fff8d8'), .8)); line_(s, [(x, y - h * 1.06), (x, y - h * 1.16)], 1, 'e8eef2')
def libroom(seed, by=70, wall='9a6c4a', panel='7a5236', theme='xl', amb=None):
    """지하 방: 나무 판벽, 낮은 천장"""
    s = Scene(theme, seed); amb and setattr(s, 't', dict(s.t, amb=amb)); s.fill(ONE(), hexc(panel)); s.fill(s.rect(0, 0, W, by), s.vgrad([(0, hexc(wall) * .72), (by, hexc(wall) * 1.04)])); [bar_(s, x, 8, x + 1.2, by, tuple(hexc(panel) * .8), .6) for x in range(12, W, 34)]; bar_(s, 0, 0, W, 5, tuple(hexc(panel) * .6)); bar_(s, 0, by - 5, W, by, tuple(hexc(panel) * .85)); bar_(s, 0, by - 5, W, by - 4, 'c89a64', .7)
    m = s.rect(0, by, W, H); s.fill(m, s.vgrad([(by, hexc('6a4630')), (H, hexc('8a5c3c'))])); [s.fill(s.line([(205 + k * 26, by), (205 + k * 58, H)], 1) & m, hexc('4a3020'), .6) for k in range(-12, 13)]; return s
def roundroom(seed, amb=.62, n=9):
    """맨 아래의 둥근 방: 휘어진 서가, 층마다 불, 놋쇠 창살의 창구"""
    s = Scene('xw', seed); s.t = dict(s.t, amb=amb, ambc=(1.02, 1.0, .94)); s.fill(ONE(), hexc('2c3a36')); X = lambda a: 205 + 236 * np.sin(a)
    A = np.linspace(-1.12, 1.12, n + 1); [shelf(s, X(a) + .5, X(b) - .5, 5 + 9 * (1 - np.cos((a + b) / 2 * .9)), 62 + 8 * (1 - np.cos((a + b) / 2 * .9)), 5, seed + i, '6a4c34', .62 + .34 * np.cos((a + b) / 2)) for i, (a, b) in enumerate(zip(A[:-1], A[1:]))]
    fl_ = 62 + 9 * (1 - np.sqrt(np.clip(1 - ((s.X - 205) / 300) ** 2, 0, 1))) * 2.4; m = s.Y > fl_; s.fill(m, s.vgrad([(62, hexc('5a4834')), (H, hexc('8a6c48'))])); [s.fill(m & (np.abs(np.hypot((s.X - 205) / 2.6, s.Y - 60) - q) < .5), hexc('4a3826'), .7) for q in (14, 24, 34, 44)]; return s
def counter(s, x, y, w=92, h=26, grille=True, lit_=True):
    """대출 창구"""
    bar_(s, x - w / 2, y - h, x + w / 2, y, '7a4a30'); [bar_(s, x - w / 2 + 4 + i * (w - 8) / 4, y - h + 6, x - w / 2 + 1 + (i + 1) * (w - 8) / 4, y - 4, '935c3a') for i in range(4)]; bar_(s, x - w / 2 - 3, y - h - 3, x + w / 2 + 3, y - h + 1, 'b87c4c')
    if grille:
        [bar_(s, x + a * w / 2, y - h - 36, x + a * w / 2 + 2 * (1 if a < 0 else -1), y - h - 3, 'c89a48') for a in (-1, 1)]; bar_(s, x - w / 2 - 2, y - h - 39, x + w / 2 + 2, y - h - 35, 'c89a48')
        if lit_: s.fill(s.rect(x - w / 2 + 2, y - h - 35, x + w / 2 - 2, y - h - 3), hexc('5a4430'))
        [bar_(s, q, y - h - 35, q + .9, y - h - (14 if abs(q - x) < 13 else 3), 'b88c40') for q in np.arange(x - w / 2 + 6, x + w / 2 - 3, 5)]; bar_(s, x - 38, y - h - 54, x + 38, y - h - 35, 'c89a48'); bar_(s, x - 37, y - h - 53, x + 37, y - h - 36, '2a1c18'); ktext(s, '대출', x - 33, y - h - 53, 1.0, 'f8e2a8', .2); ktext(s, '반납', x + 4, y - h - 53, 1.0, 'f8e2a8', .2)
def wclock(s, x, y, r=7, h=4, m=21):
    s.fill(s.disc(x, y, r), hexc('fbf6e4')); s.fill(np.abs(np.hypot(s.X - x, s.Y - y) - r) < 1, hexc('8a5a34')); a, b = np.pi * 2 * ((h + m / 60) / 12) - np.pi / 2, np.pi * 2 * (m / 60) - np.pi / 2; line_(s, [(x, y), (x + r * .5 * np.cos(a), y + r * .5 * np.sin(a))], 1.6, INK, 1, False); line_(s, [(x, y), (x + r * .8 * np.cos(b), y + r * .8 * np.sin(b))], 1, INK, 1, False)
def bigbook(s, x, y, w=60, h=9, seed=1, tilt=0, red=None, c='fffaec'):
    """펼쳐진 큰 장부: x 가운데, y 아랫선"""
    poly_(s, [(x - w / 2 - 2, y), (x + w / 2 + 2, y), (x + w / 2 + 1, y - 2.4), (x - w / 2 - 1, y - 2.4)], '6a3a2c'); [poly_(s, [(x, y - 1.8), (x + d * w * .1, y - h * 1.05), (x + d * w / 2, y - h * .78), (x + d * w / 2, y - 1.8)], c) for d in (-1, 1)]; line_(s, [(x, y - 2), (x, y - h * .84)], 1, 'b89c7c')
    for d in (-1, 1): [line_(s, [(x + d * w * .1, y - h * (.9 - i * .17)), (x + d * w * .45, y - h * (.7 - i * .14))], 1, ('d83a34' if red == (d, i) else '5a5058'), .95 if red == (d, i) else .6, False) for i in range(4)]
def ribbon(s, pts, w=2, c='d8343c'): line_(s, pts, w, c); line_(s, [(a, b - .8) for a, b in pts], 1, 'ff7a70', .8)
def collector(s, x, y, k=1.0, sit_=False, tilt=0.0, seed=3):
    """회수인: 노란 쪽지를 이어 붙인 긴 외투, 머리에 얹힌 날짜 도장, 하얀 장갑"""
    h = 62 * k if not sit_ else 40 * k; r = rnd(seed); body = s.poly([(x - 8 * k, y - h * .80), (x + 8 * k, y - h * .80), (x + 12 * k, y - h * .4), (x + 17 * k, y), (x - 17 * k, y), (x - 12 * k, y - h * .4)]); s.fill(body, hexc('c8a23c'))
    for i in range(int(150)):
        a, b = r.uniform(-17, 17) * k, r.uniform(0, .8) * h; c = ('ffe27a', 'f8d050', 'fff0a8', 'eec048')[i % 4]; m = s.rect(x + a, y - b - 3.4 * k, x + a + 4.6 * k, y - b) & body; s.fill(m, hexc(c)); s.fill(s.rect(x + a + .7 * k, y - b - 2 * k, x + a + 3.4 * k, y - b - 1.3 * k) & body, hexc('b83a34'), .9)
    [s.fill(ell(s, x + d * 14 * k, y - h * .46, 3.2 * k, 3.4 * k), hexc('fbfbf8')) for d in (-1, 1)]; [line_(s, [(x + d * 8 * k, y - h * .76), (x + d * 14 * k, y - h * .5)], 5.6 * k, 'e0b844') for d in (-1, 1)]
    ty = y - h * .80; q = lambda u, v: (x + (u * np.cos(tilt) - v * np.sin(tilt)) * k, ty + (u * np.sin(tilt) + v * np.cos(tilt)) * k); poly_(s, [q(-4, 0), q(4, 0), q(4, -4), q(-4, -4)], '3a3038'); poly_(s, [q(-16, -3), q(16, -3), q(16, -18), q(-16, -18)], '3c3644'); poly_(s, [q(-14.4, -4.6), q(14.4, -4.6), q(14.4, -16.4), q(-14.4, -16.4)], 'fff4d8')
    [line_(s, [q(a, -4.6), q(a, -16.4)], 1, '8a7a6a') for a in (-5, 5)]; tx, tyy = q(-13.4, -15.2); ktext(s, '27', tx, tyy, .46 * k, 'c02c28'); tx, tyy = q(-4, -15.2); ktext(s, '12', tx, tyy, .46 * k, 'c02c28'); tx, tyy = q(7.6, -15.2); ktext(s, '7', tx, tyy, .46 * k, 'c02c28'); poly_(s, [q(-4, -18), q(4, -18), q(5, -23), q(-5, -23)], '8a3a34'); s.fill(s.disc(*q(0, -25), 5 * k), hexc('b04a3c'))
def bookbug(s, x, y, k=1.0, d=1, t=''):
    """책벌레: 종이 부스러기로 덮인 둥근 등, 낱말"""
    [line_(s, [(x + a * k, y - 4 * k), (x + (a + d * 1.4) * k, y)], 1.6 * k, '3a2c28') for a in (-9, -5, -1, 3, 7)]; s.fill(ell(s, x, y - 7.6 * k, 13 * k, 7.6 * k), hexc('9a7c50')); s.fill(ell(s, x, y - 8.6 * k, 12 * k, 6.4 * k), hexc('e0cc9c')); [line_(s, [(x + a * k, y - (14 - abs(a) * .34) * k), (x + a * 1.12 * k, y - 3 * k)], 1, 'b0925c', .9) for a in (-8, 8)]
    s.fill(ell(s, x + d * 13 * k, y - 6 * k, 4.4 * k, 4 * k), hexc('6a4432')); s.fill(s.disc(x + d * 14.8 * k, y - 7 * k, max(1, 1.2 * k)), hexc('ffe070'), lit=False); [line_(s, [(x + d * 14 * k, y - 9 * k), (x + d * (18 + i * 3) * k, y - (15 - i * 2) * k)], 1, '8a6448') for i in range(2)]
    if t: ktext(s, t, x - len(t) * 7.2 * .36 * k, y - 12 * k, .36 * k, '3a2020')
def party24(s, y=100, k=6.2, skip=(), x0=0): pass
# ================================================================ 바깥: 걷는 집
def ktable(seed, lamp=True, x0=92, x1=322):
    """부엌의 식탁"""
    s = kroom(seed); bar_(s, 34, 14, 110, 52, 'a87c4c'); s.fill(s.rect(38, 18, 106, 48), s.vgrad([(18, hexc('8cd0ec')), (38, hexc('e4f4dc'))]), lit=False); s.fill(s.rect(38, 36, 106, 48) & (s.Y > 41 - 4 * np.sin(s.X / 17)), hexc('8cb858'), lit=False); bar_(s, 71, 14, 73, 52, 'a87c4c')
    bar_(s, 350, 34, 404, 74, '4a4244'); bar_(s, 346, 31, 408, 36, '2c282a'); s.glowfill(s.rect(362, 48, 392, 62), hexc('ff8a40'), .8); s.lamps.append((377, 54, 70, hexc('ffa050'), .8)); kettle(s, 376, 32, .9); bar_(s, 368, 0, 384, 18, '3a3436')
    return s
@scene
def stl_cards():
    """도둑잡기: 등불과 카드, 식탁에 둘러앉은 사람들"""
    s = ktable(5801); T = 74
    asl(s, 122, 92, 6.6); goc(s, 156, 91, 6.4); mesha(s, 188, 90, 6.0); hs(s, 220, 91, 6.4); yuan(s, 252, 91, 6.2, spear=False); eze(s, 284, 92, 6.4)
    s.fill(ell(s, 206, T + 6, 128, 11), hexc('b87c4c')); s.fill(ell(s, 206, T + 4, 126, 9), hexc('d8a068')); s.fill(ell(s, 206, T + 4, 126, 9) & (s.noise(30, 2, 2, seed=5802) > .6), hexc('c08a54'), .7); [bar_(s, x, T + 14, x + 5, H, '8a5a34') for x in (112, 296)]
    s.glowfill(s.rect(202, T - 13, 210, T - 1), hexc('ffd070'), 1.0); bar_(s, 200, T - 1, 212, T + 2, '6a4a30'); bar_(s, 201, T - 15, 211, T - 12, '6a4a30'); s.lamps.append((206, T - 6, 110, hexc('ffcf80'), .45)); r = rnd(5803)
    for x, y, t in ((130, 79, .2), (150, 82, -.2), (170, 78, .5), (232, 83, .1), (250, 79, -.4), (268, 81, .3), (186, 84, -.1), (286, 77, .1), (216, 85, .6)): pcard(s, x, y, .8, t, bool(int(x) % 3))
    han(s, 338, 101, 7.7); [pcard(s, 324 - i * 4.0, 66 + abs(i - 1.5) * .8, 1.0, -.5 + i * .3, True) for i in range(4)]; eri(s, 70, 101, 6.9, 'open', 1); cat(s, 30, 97, 1.7, '3a3a42', 1); sidesun(s, .3); return s
@scene
def stl_london():
    """지붕에서 본 멎은 런던: 버스가 선 다리, 떠 있는 연과 비둘기, 허리 위가 하얀 시계탑"""
    s = june16(5811, 46, ((60, 10, 26), (196, 14, 30), (386, 10, 20)), ()); r = rnd(5812); x = 0
    for y, c, hh, sd in ((50, 'c8c0b0', (8, 20), 1), (56, 'a89a88', (6, 15), 2)):
        x = -6; rr = rnd(5813 + sd)
        while x < W: w = rr.uniform(10, 22); h = rr.uniform(*hh); bar_(s, x, y - h, x + w, y + 8, tuple(hexc(c) * rr.uniform(.9, 1.1))); [bar_(s, x + 2 + i * 4, y - h + 3 + j * 4, x + 3.4 + i * 4, y - h + 5 + j * 4, '6a7480', .7) for i in range(int(w / 4) - 1) for j in range(int(h / 4))]; (rr.uniform() > .6) and poly_(s, [(x, y - h), (x + w / 2, y - h - 6), (x + w, y - h)], '7a8a8a'); x += w + rr.uniform(0, 4)
    s.fill(ell(s, 92, 40, 15, 11) & (s.Y < 42), hexc('d8dcd8')); bar_(s, 76, 40, 108, 50, 'e4dcc8'); bar_(s, 90, 24, 94, 32, 'c8a850')
    s.fill(s.rect(0, 58, W, 84), s.vgrad([(58, hexc('8cc8cc')), (84, hexc('4c94a4'))])); [bar_(s, a, b, a + 9, b + 1, 'e8faf4', .7, False) for a, b in zip(r.uniform(0, W, 40), r.uniform(60, 80, 40))]
    bar_(s, 0, 60, 232, 64, 'b8a88c'); [s.fill(ell(s, x, 72, 17, 9) & (s.Y < 72) & (s.Y > 64), hexc('4c94a4')) for x in range(20, 232, 42)]; [bar_(s, x - 24, 64, x - 18, 76, 'a8977a') for x in range(20, 262, 42)]
    for bx in (60, 158): bar_(s, bx, 47, bx + 26, 60, 'd83a30'); [bar_(s, bx + 2, y, bx + 24, y + 3.4, 'ffeec0') for y in (49, 54.4)]; [s.fill(s.disc(bx + a, 60.4, 1.8), hexc('26242a')) for a in (5, 21)]
    bigben(s, 288, 74, 70, 1.15); [bar_(s, 302, 48 + (i % 2) * 3, 302 + 90, 74, 'd8c08c', 1 if i == 0 else 0) for i in range(1)]; [bar_(s, 305 + i * 6, 52, 307 + i * 6, 70, '8a7448', .7) for i in range(14)]; [poly_(s, [(302 + i * 22, 48), (307 + i * 22, 38), (312 + i * 22, 48)], 'c8ac74') for i in range(5)]
    poly_(s, [(136, 20), (142, 12), (148, 20), (142, 30)], 'e8483c'); line_(s, [(142, 30), (136, 44), (128, 58)], 1, 'f4f0e4', .9); [s.fill(s.rect(a, b, a + 1.6, b + 1.2), hexc('5a6470'), 1, lit=False) for a, b in zip(r.normal(216, 13, 34), r.normal(34, 6, 34))]
    roof = poly_(s, [(0, H), (0, 88), (60, 82), (350, 82), (W, 90), (W, H)], '8f9a6c'); s.fill(roof & (s.noise(5, 4, 2, seed=5815) > .56), hexc('b0bc80'), .8); s.fill(roof & (s.noise(9, 3, 2, seed=5816) > .64), hexc('66724a'), .8)
    bar_(s, 92, 58, 112, 88, 'b87a5c'); bar_(s, 90, 55, 114, 60, '8a5a44'); [s.fill(ell(s, 102 + i * 5, 50 - i * 6, 4 + i * 1.4, 3 + i), hexc('ffffff'), .9 - i * .15, lit=False) for i in range(5)]; goc(s, 128, 92, 6.4); tae(s, 190, 95, 7.0); sidesun(s, .5); return s
@scene
def stl_kitchen():
    """다들 잠든 부엌: 하얘진 카드와 마주 앉은 두 사람. 커튼 틈의 볕"""
    s = ktable(5821); s.t = dict(s.t, amb=.8); [poly_(s, [(x0, 12), (x1, 12), (x1 + d * 2, 56), (x0, 56)], 'd87a5a') for x0, x1, d in ((32, 64, 1), (80, 112, -1))]; bar_(s, 28, 9, 116, 12, '8a5a34'); s.fill(s.poly([(64, 18), (80, 18), (150, 100), (104, 100)]), hexc('fff0b8'), .22, lit=False)
    apron(s, 172, 95, 7.0); han(s, 268, 96, 7.6); table(s, 132, 308, 74, 28, 'b8824e'); [pcard(s, x, y, .85, t, bool(b)) for x, y, t, b in ((160, 73, .3, 0), (178, 74, -.2, 0), (196, 73, .1, 0), (214, 74, .5, 0), (236, 73, -.3, 1), (250, 74, .2, 1))]
    pencil(s, 202, 70, -1.0, 13); s.lamps.append((206, 70, 60, hexc('fff0c0'), .45)); tcup(s, 288, 73, 1.1, 'ffffff'); cat(s, 338, 98, 1.6, '3a3a42', -1, True); return s
@scene
def stl_walk():
    """멎은 들판을 걷는 하얀 집: 네모난 발자국이 동쪽으로 이어진다"""
    s = june16(5831, 50, ((70, 12, 26), (230, 9, 30), (360, 18, 24)), ((150, 26, 1.0), (300, 24, .9))); 
    for y, c, a in ((46, '8fb0a0', 9), (52, '9cc078', 7)): t = y - a * np.abs(np.sin(s.X / (52 - a) + a)); s.fill((s.Y > t) & (s.Y < 70), hexc(c))
    s.fill(s.rect(0, 56, W, H), s.vgrad([(56, hexc('b4cf80')), (H, hexc('7ca850'))])); s.fill(s.rect(0, 56, W, H) & (s.noise(26, 2, 2, seed=5832) > .6), hexc('9cc068'), .7); [line_(s, [(x, 58), (x * 1.3 - 60, H)], 1, '8a9a5c', .5) for x in (60, 330)]
    for i in range(7): q = 1 - i * .11; poly_(s, [(250 + i * 25 - 9 * q, 92 - i * 5.0), (250 + i * 25 + 9 * q, 91.6 - i * 5.0), (250 + i * 25 + 10 * q, 96 - i * 5.0), (250 + i * 25 - 10 * q, 96 - i * 5.0)], '5c7c3c')
    s.fill(ell(s, 150, 94, 58, 4), hexc('5c7c3c'), .7); [poly_(s, [(x - 6, 72), (x + 6, 72), (x + 9 + d, 92), (x - 9 + d, 92)], '8a7a5c') for x, d in ((112, -6), (190, 4))]; [s.fill(ell(s, x, 93, 13, 3.4), hexc('6a5c44')) for x in (106, 194)]; cottage(s, 150, 76, 1.42); [s.fill(ell(s, 168 + i * 9, 6 + i * 1.6 - i * i * .1, 6 + i * 1.6, 3.4 + i * .8), hexc('ffffff'), .92 - i * .1, lit=False) for i in range(5)]
    [(s.fill(ell(s, x, y, 4.4 * k, 2.8 * k), hexc('fdfaf0')), s.fill(ell(s, x - 4 * k, y - 1.4 * k, 1.5 * k, 1.3 * k), hexc('4a4440')), bar_(s, x - 2 * k, y + 2 * k, x - 1.2 * k, y + 4.4 * k, '4a4440'), bar_(s, x + 1.8 * k, y + 2 * k, x + 2.6 * k, y + 4.4 * k, '4a4440')) for x, y, k in ((26, 66, .9), (46, 74, 1.2), (320, 60, .7), (346, 63, .8), (30, 88, 1.6), (366, 90, 1.7), (388, 80, 1.3))]; tae(s, 60, 98, 6.0); sidesun(s, .5); return s
DOORS = ('d83a3a', '2f7ac0', '3a9a5a', 'e8b030', '8a4aa0', 'e8703a', '2a9a9a', 'c83a70')
@scene
def stl_dublin():
    """강가의 더블린: 색색의 문, 파란 책을 펴 들고 입을 벌린 채 멎은 맥고모자의 사람들, 하얀 다리"""
    s = june16(5841, 50, ((60, 9, 24), (300, 12, 28)), ((196, 12, 1.0), (222, 20, .9))); x = 0; r = rnd(5842)
    for i in range(12):
        w = 34; h = 40 + (i * 7 % 5) * 2; c = ('b86a4a', 'd8c8a8', 'c47a58', 'e0d4bc', 'a85c44', 'd09a78')[i % 6]; bar_(s, x, 68 - h, x + w, 70, c); s.fill(s.rect(x, 68 - h, x + w, 70) & (s.Y.astype(int) % 3 == 0), hexc(c) * .9, .5); bar_(s, x, 68 - h, x + w, 70 - h, 'f0e8d8'); [bar_(s, x + 4 + a * 10, 72 - h + b * 11, x + 10 + a * 10, 80 - h + b * 11, 'f8f4e8') or bar_(s, x + 5 + a * 10, 73 - h + b * 11, x + 9 + a * 10, 79 - h + b * 11, '5a7a8a') for a in range(3) for b in range(2)]
        dx = x + 6 + (i % 3) * 9; bar_(s, dx - 1.4, 50, dx + 9.4, 70, 'fbf8ee'); s.fill(ell(s, dx + 4, 51, 5.4, 4) & (s.Y < 51.4), hexc('fbf8ee')); s.fill(ell(s, dx + 4, 51, 4, 2.8) & (s.Y < 51.4), hexc('a8d0dc')); bar_(s, dx, 52, dx + 8, 70, DOORS[i % 8]); s.fill(s.disc(dx + 6.4, 62, .8), hexc('ffe070')); [bar_(s, x + a, 62 - h, x + a + 4, 68 - h, 'a8684a') for a in (4, 26)]; x += w
    [[poly_(s, [(x0 + i * 9, 20 + 7 * np.sin(np.pi * i / 12) + y0), (x0 + 7 + i * 9, 20 + 7 * np.sin(np.pi * (i + .7) / 12) + y0), (x0 + 3.4 + i * 9, 27 + 7 * np.sin(np.pi * i / 12) + y0)], DOORS[(i + int(x0)) % 8]) for i in range(12)] for x0, y0 in ((8, 0), (120, -4), (292, 0))]
    s.fill(s.rect(0, 70, W, H), s.vgrad([(70, hexc('d4c8b0')), (H, hexc('b8a88c'))])); s.fill(s.rect(0, 70, W, H) & (s.noise(7, 2, 2, seed=5843) > .6), hexc('a89878'), .6); rv = s.poly([(132, 70), (300, 70), (338, H), (96, H)]); s.fill(rv, s.vgrad([(70, hexc('7cbcc4')), (H, hexc('3c8094'))])); s.fill(rv & (s.noise(30, 1.6, 2, seed=5844) > .62), hexc('d4f0ec'), .6)
    arc = lambda q, h: q - h * (1 - ((s.X - 216) / 128) ** 2); br = (np.abs(s.X - 216) < 128) & (s.Y > arc(100, 18)) & (s.Y < arc(108, 18)); s.fill(br, hexc('d8c8a8')); [s.fill((np.abs(s.X - 216) < 128) & (np.abs(s.Y - arc(q, 18)) < .8), hexc('ffffff')) for q in (86, 92, 100)]; s.fill((np.abs(s.X - 216) < 128) & (s.Y > arc(86, 18)) & (s.Y < arc(100, 18)) & (s.X.astype(int) % 7 == 0), hexc('ffffff'))
    cols = ('f4ead0', 'c8d8e8', 'e8c8c0', 'f0e0a8', 'd0c0dc')
    for i, x in enumerate((18, 48, 78, 106, 330, 352, 376, 398)): y = 86 + (i % 2) * 4; fig(s, x, y, 5.0, hair='6a4a34', coat=cols[i % 5], legs='8a7a6a'); bar_(s, x - 7, y - 45, x + 7, y - 43.6, 'f0dc9a'); bar_(s, x - 4.4, y - 49.6, x + 4.4, y - 45, 'f0dc9a'); bar_(s, x - 4.4, y - 46.4, x + 4.4, y - 45, 'c83a3a'); s.fill(s.disc(x + 1.6, y - 37.4, 1.1), hexc('6a2c30')); poly_(s, [(x - 1, y - 26), (x + 8, y - 28), (x + 9, y - 20), (x, y - 18)], '2f6ac0'); bar_(s, x + 3.6, y - 27, x + 4.2, y - 19, 'f8f4e8')
    [s.fill(s.disc(210, 93, q) & ~s.disc(210, 93, q - 1.4), hexc('fffbe0'), .0) for q in (30,)]; han(s, 224, 92, 7.4); tae(s, 188, 93, 7.0); eze(s, 292, 98, 6.6); mesha(s, 150, 97, 6.3); sidesun(s, .45); return s
# ================================================================ 지하: 목요일의 방
def clubroom(seed, amb=.74):
    """목요일의 방: 긴 책상, 의자 여덟, 벽의 사진, 초록 갓 등"""
    s = libroom(seed, amb=amb); shelf(s, 6, 92, 10, 66, 5, seed + 1); shelf(s, 322, 404, 10, 66, 5, seed + 2); bar_(s, 150, 12, 214, 44, 'c89a48'); bar_(s, 153, 15, 211, 41, 'd8c8a4'); r = rnd(seed); [fig(s, 160 + i * 6.4, 41, 2.7 - abs(i - 3.5) * .06, hair=('3a302c', '6a4a34', '2a2a2c', '8a6a4a')[i % 4], coat=('4a4450', '7a6a58', '3a4a5a', '6a4a4a')[(i * 3) % 4]) for i in range(8)]; s.fill(s.rect(153, 15, 211, 41), hexc('c8a878'), .28); bar_(s, 153, 37, 211, 41, 'b89c74', .7); return s
@scene
def stl_club():
    """목요일 독서회: 빛바랜 단체 사진, 공책이 펼쳐진 긴 책상, 과자 부스러기"""
    s = clubroom(5851); bar_(s, 234, 12, 302, 34, 'fbf4e0'); ktext(s, '목요일 7시', 239, 15, .66, '4a3a34'); bar_(s, 240, 28, 288, 29, 'a8987c'); bar_(s, 240, 31, 270, 32, 'a8987c'); glamp(s, 206, 74, 1.2, 100, 1.1); [chair(s, x, 78, .82, '6a4028') for x in (110, 142, 262, 294)]
    ver(s, 170, 93, 7.0); table(s, 84, 328, 76, 24, 'a86c40', 3); bigbook(s, 176, 77, 38, 8, 5852); [s.fill(s.rect(x, y, x + 1.6, y + 1), hexc('ffe0a0')) for x, y in zip(rnd(5853).uniform(220, 310, 18), rnd(5854).uniform(74, 76, 18))]; s.fill(ell(s, 268, 75, 9, 2), hexc('ffffff')); [s.fill(s.disc(263 + i * 5, 73, 2), hexc('d8964a')) for i in range(3)]; glamp(s, 206, 77, 1.2, 60, .5); tae(s, 60, 101, 7.4); yuan(s, 354, 101, 6.7); hs(s, 388, 101, 6.8); return s
@scene
def stl_seat():
    """넷째 의자: 헝겊 물고기 방석. 의자 등에 손을 얹은 사람"""
    s = clubroom(5861, .86)
    for i, x in enumerate((22, 82, 140, 206, 270, 314, 358, 398)): k = 2.0 if i == 3 else 1.5; chair(s, x, 98, k, 'c08a54' if i == 3 else '94623c'); ktext(s, str(i + 1), x - 2.6, 98 - 21.4 * k, .5 if i != 3 else .62, 'fff0c8')
    fx, fy = 205, 74; s.fill(ell(s, fx - 1, fy, 13, 5.4), hexc('3a9ab0')); poly_(s, [(fx + 9, fy), (fx + 20, fy - 6), (fx + 17, fy), (fx + 20, fy + 6)], 'f0b840'); poly_(s, [(fx - 4, fy - 4.6), (fx + 2, fy - 5.2), (fx + 3, fy + 5), (fx - 3, fy + 5)], 'f4e4c0'); poly_(s, [(fx + 3, fy - 5), (fx + 8, fy - 4), (fx + 8, fy + 4), (fx + 3, fy + 5)], 'd84a5a'); [line_(s, [(fx + q, fy - 4), (fx + q, fy + 4)], 1, 'ffffff', .8) for q in (-4, 3)]; s.fill(s.disc(fx - 8.6, fy - 1, 2.4), hexc('fbf8ee')); s.fill(s.disc(fx - 8.6, fy - 1, 1), hexc('2a2430')); s.lamps.append((206, 60, 80, hexc('ffd890'), .5))
    apron(s, 248, 101, 7.1, wear=False, d=-1); [pcard(s, x, y, .8, t) for x, y, t in ((286, 60, .2), (340, 58, -.3), (112, 60, .1))]; han(s, 160, 101, 7.8); return s
@scene
def stl_mark():
    """독서대의 커다란 책과 바닥까지 늘어진 붉은 책갈피. 끈 끝을 쥔 손"""
    s = libroom(5871, amb=.62); shelf(s, 4, 128, 8, 66, 5, 5872); shelf(s, 288, 406, 8, 66, 5, 5873); s.fill(s.poly([(150, 0), (260, 0), (300, H), (110, H)]), hexc('ffe8b0'), .10, lit=False)
    poly_(s, [(196, 98), (214, 98), (209, 58), (201, 58)], '7a4a2c'); bar_(s, 182, 95, 228, 100, '8a5634'); poly_(s, [(148, 60), (262, 60), (254, 38), (156, 38)], '8a5634'); [poly_(s, [(205, 57), (205 + d * 6, 28), (205 + d * 52, 33), (205 + d * 55, 57)], 'fffaee') for d in (-1, 1)]; line_(s, [(205, 57), (205, 29)], 1, 'c0a888'); [line_(s, [(160, 37 + i * 4), (196, 34.6 + i * 4.4)], 1, '8a7a74', .8) for i in range(4)]; ktext(s, '모두를', 158, 33, .001, '5a4a44') if False else None
    ribbon(s, [(208, 27), (212, 44), (209, 60), (222, 74), (246, 80), (270, 74), (286, 62)], 3); ribbon(s, [(222, 74), (236, 88), (262, 95), (290, 96)], 2); s.lamps += [(206, 34, 90, hexc('fff0c0'), 1.2), (284, 62, 36, hexc('ff7a6a'), .7)]; tae(s, 302, 101, 7.5, arm='out'); s.glowfill(s.disc(300, 60, 2.4), hexc('ff8a78'), .7); motes(s, 26, (120, 6, 290, 60), 'ffe8b0', 5874, .5); return s
@scene
def stl_cards2():
    """과자 놓는 자리: 하얀 카드를 사이에 두고 마주 앉은 두 사람, 똑같이 연필을 쥔 손"""
    s = libroom(5881, amb=.72); shelf(s, 4, 116, 8, 66, 5, 5882); shelf(s, 300, 406, 8, 66, 5, 5883); bar_(s, 170, 12, 242, 36, 'c8a878'); ktext(s, '과자 있음', 178, 16, .8, '5a3a2c'); glamp(s, 206, 75, 1.25, 90, 1.1)
    apron(s, 142, 95, 7.2, wear=False); han(s, 272, 96, 7.7); table(s, 104, 312, 75, 27, 'a86c40'); glamp(s, 206, 76, 1.25, 50, .4); [pcard(s, x, y, .9, t) for x, y, t in ((166, 74, .3), (182, 75, -.1), (228, 74, .1), (244, 75, -.4), (296, 74, .2))]; pencil(s, 162, 70, -2.0, 13); pencil(s, 250, 70, -1.1, 13); s.fill(ell(s, 122, 74, 9, 2), hexc('ffffff')); [s.fill(s.disc(117 + i * 5, 72, 2), hexc('d8964a')) for i in range(3)]; return s
@scene
def stl_four():
    """옮겨 말하기: 붉은 끈을 쥔 사람, 카드를 든 사람. 빛나는 책갈피와 번진 얼굴이 한 책상에"""
    s = clubroom(5891, .68); chair(s, 128, 78, .82); glamp(s, 172, 75, 1.0, 60, .8); glamp(s, 244, 75, 1.0, 60, .8); apron(s, 288, 94, 7.0, wear=False, d=-1); poly_(s, [(112, 74), (156, 74), (152, 62), (116, 62)], 'fffaee'); line_(s, [(134, 74), (134, 62)], 1, 'c0a888'); s.lamps.append((134, 66, 50, hexc('ff9a88'), .8))
    table(s, 84, 328, 75, 26, 'a86c40', 3); ribbon(s, [(134, 62), (120, 68), (104, 78), (88, 70), (72, 62)], 3); s.glowfill(s.disc(72, 62, 2), hexc('ff8a78'), .8); tae(s, 60, 101, 7.5, arm='out'); han(s, 352, 101, 7.8); [pcard(s, 336 - i * 4, 62 + i, .9, -.4 + i * .3) for i in range(4)]; [pcard(s, x, 74, .8, t) for x, t in ((262, .3), (306, -.2), (224, .1))]; [bar_(s, x, 72, x + 1.6, 73.4, 'ffe0a0') for x in (190, 199, 212, 218)]; return s
@scene
def stl_well():
    """아래로 자란 탑: 땅속으로 층층이 좁아지며 내려가는 서가, 층마다 켜진 등, 까마득한 바닥의 불"""
    s = Scene('xw', 5901); s.fill(ONE(), hexc('2a2220')); s.fill((s.noise(14, 5, 3, seed=5902) > .56), hexc('382c26')); s.fill((s.noise(5, 4, 2, seed=5903) > .68), hexc('4a3c32'), .8); r = rnd(5904); [line_(s, [(x, 0), (x + d, 12), (x + d * 2.4, 24)], 1, '5a4634', .8) for x, d in zip(r.uniform(0, W, 16), r.uniform(-7, 7, 16))]
    n = 8; hs_ = [17, 15, 13.4, 12, 10.8, 9.8, 9, 8]; y = 2; cx = 205
    for i in range(n):
        w = 196 * .765 ** i + 10; h = hs_[i]; f = 1.0 - i * .055; s.fill(s.rect(cx - w, y, cx + w, y + h), hexc('140f10')); shelf(s, cx - w + 1, cx - 8 - (n - i) * 1.2, y + 1.6, y + h - 1.4, 1, 5905 + i, '6a4c34', f, .05); shelf(s, cx + 8 + (n - i) * 1.2, cx + w - 1, y + 1.6, y + h - 1.4, 1, 5925 + i, '6a4c34', f, .05)
        g = 8 + (n - i) * 1.2; s.fill(s.rect(cx - g, y, cx + g, y + h), hexc('1c2a2a')); [bar_(s, cx + d * g - .8, y, cx + d * g + .8, y + h, tuple(hexc('b8894a') * f)) for d in (-1, 1)]; bar_(s, cx - w - 2, y + h - 1.6, cx - g, y + h, tuple(hexc('b8894a') * f)); bar_(s, cx + g, y + h - 1.6, cx + w + 2, y + h, tuple(hexc('b8894a') * f))
        [bar_(s, cx + d * (g + 2 + q * 2.2) - 1.2, y + h - (q + 1) * h / 7, cx + d * (g + 2 + q * 2.2) + 1.2, y + h - (q + 1) * h / 7 + 1, 'e0b46a') for q in range(6) for d in ((1,) if i % 2 else (-1,))]; [(s.glowfill(s.disc(cx + d * w * .58, y + 4, 1.4), hexc('ffe8a0'), 1.0), s.lamps.append((cx + d * w * .58, y + 5, 36 * .86 ** i + 10, hexc('ffc870'), .75))) for d in (-1, 1)]; y += h
    s.glowfill(ell(s, cx, 98, 13, 3), hexc('ffe8b0'), .9); s.lamps.append((cx, 96, 40, hexc('ffd890'), 1.1)); [s.fill(s.line([(x, q), (x, q + 4)], 1), hexc('bff0ec'), .8, lit=False) for x, q in ((198, 22), (208, 40), (203, 58), (210, 72), (201, 82))]
    for who, x, k in ((tae, 176, 1.62), (han, 184, 1.7), (asl, 160, 1.5), (ver, 150, 1.46), (goc, 140, 1.44), (mesha, 131, 1.4)): who(s, x, 17.6, k)
    return s
@scene
def stl_licescene():
    """사각거리는 서가: 낱말을 등에 진 책벌레들, 흩날리는 종이"""
    s = libroom(5911, 66, '5a6a5c', '4a3a2c', 'xw', .62); [shelf(s, x, x + 66, 4, 66, 5, 5912 + i, '6a4c34', .9, .3) for i, x in enumerate(range(2, 400, 68))]; r = rnd(5913); [s.fill(s.disc(x, y, z), hexc('1a1614')) for x, y, z in zip(r.uniform(0, W, 40), r.uniform(8, 62, 40), r.uniform(1, 3, 40))]; [line_(s, [(x, y), (x + 4, y - 4)], 1, '8a6448') for x, y in zip(r.uniform(0, W, 24), r.uniform(12, 60, 24))]
    s.lamps += [(206, 20, 130, hexc('ffd890'), 1.0), (60, 60, 60, hexc('ffd890'), .5)]; [bookbug(s, *q) for q in ((236, 72, .9, -1), (292, 60, .8, 1), (384, 70, 1.2, -1), (206, 98, 1.15, -1))]; bookbug(s, 322, 101, 3.0, -1, '그러나'); [poly_(s, [(x, y), (x + 4 * z, y - 1.4 * z), (x + 5 * z, y + 2 * z), (x + 1 * z, y + 3.2 * z)], 'f8f0dc', .95) for x, y, z in zip(r.uniform(90, 400, 44), r.uniform(4, 96, 44), r.uniform(.5, 1.3, 44))]
    tae(s, 74, 101, 7.5); han(s, 120, 101, 7.8); eze(s, 26, 101, 6.9); return s
# ================================================================ 지하: 대출 창구
@scene
def stl_desk():
    """둥근 방의 대출 창구: 놋쇠 창살, 혼자 가는 시계, 책상만 한 장부"""
    s = roundroom(5921); counter(s, 206, 78, 104, 24); wclock(s, 128, 24, 8); [lamp_(s, x, y, 60, .9) for x, y in ((60, 30), (352, 30))]; [bar_(s, x - 2, 32, x + 2, 36, 'c89a48') for x in (60, 352)]; s.lamps.append((206, 44, 90, hexc('ffd890'), 1.0)); s.fill(s.disc(182, 51, 3) & (s.Y < 52), hexc('ffd860')); bar_(s, 178, 51, 186, 52.6, 'a87c3c'); pencil(s, 222, 52, -1.2, 11)
    poly_(s, [(140, 92), (272, 92), (264, 78), (148, 78)], '8a5634'); bigbook(s, 206, 90, 104, 17, 5922); tae(s, 116, 101, 7.5); han(s, 298, 101, 7.8); ver(s, 62, 101, 6.7); eri(s, 360, 101, 6.8, 'closed', -1); return s
@scene
def stl_rule():
    """이용 규칙: 장부에서 솟은 금빛 글줄이 둥근 방을 돈다. 허리를 꺾고 웃는 하얀 머리"""
    s = roundroom(5931, .5); counter(s, 206, 82, 96, 22, False); bigbook(s, 206, 58, 78, 15, 5932, c='fffdf2'); s.fill(s.poly([(170, 50), (242, 50), (290, 0), (122, 0)]), hexc('fff0b8'), .26, lit=False); s.lamps += [(206, 44, 150, hexc('ffe8a8'), .9)]
    bar_(s, 0, 0, W, 24, '0e1616', .62, False)
    for t, x, y, k in (('빌린 책이', 16, 9, .82), ('상하지 않게', 88, 4, .82), ('제3조', 184, 2, 1.0), ('도서관이', 250, 4, .82), ('돕는다', 318, 9, .82)): ktext(s, t, x, y, k, 'ffe9a8', .16)
    motes(s, 60, (100, 2, 312, 60), 'ffe8b0', 5933, .7); x, y, k = 206, 101, 7.8  # 웃느라 허리를 꺾은 사람
    fig(s, 252, 101, 7.8, hair='f4f4f4', coat='1c1c26', legs='1a1a22'); tae(s, 160, 101, 7.4); hs(s, 100, 101, 6.7); mesha(s, 66, 101, 6.3); goc(s, 318, 101, 6.5); asl(s, 384, 101, 6.9); return s
@scene
def stl_redline():
    """검은 장부에 한 줄만 붉다. 그 줄을 짚는 손"""
    s = roundroom(5941, .5); s.fill(s.rect(0, 0, W, H), hexc('101818'), .42, lit=False); page = poly_(s, [(70, 102), (92, 10), (340, 6), (372, 102)], 'fbf4e0'); [line_(s, [(98 + i * -2.6, 16 + i * 8.4), (336 + i * 3.0, 13 + i * 8.4)], 1, 'c8b894', .8) for i in range(11)]; r = rnd(5942)
    for i in range(10):
        if i == 5: continue
        x = 104 - i * 2.4; y = 19 + i * 8.4
        while x < 318: w = r.uniform(5, 18); bar_(s, x, y - (x - 100) * .012, x + w, y + 3 - (x - 100) * .012, '3a3440', .86); x += w + 4
    y = 58; [ktext(s, '그래도 감', 96 + i * 60, y - 1 - i * .6, .78, 'd8302c') for i in range(3)]; ktext(s, '본인', 284, y - 2.6, .78, 'd8302c'); s.lamps += [(210, 62, 120, hexc('ffd0a0'), .5), (210, 30, 160, hexc('ffe8b0'), .4)]
    tae(s, 352, 101, 7.5, arm='out'); eri(s, 34, 101, 7.0, 'closed', 1); glamp(s, 392, 44, 1.2, 70, .8); return s
@scene
def stl_letters():
    """반송 서랍: 스무 통의 봉투와 얇은 장부. 되돌아온 둥근 글씨"""
    s = roundroom(5951, .56); bar_(s, 84, 44, 326, 100, '7a4a30'); bar_(s, 80, 40, 330, 46, 'b87c4c'); bar_(s, 96, 52, 314, 60, '935c3a'); s.fill(s.disc(205, 56, 2.4), hexc('d8ac58')); poly_(s, [(92, 62), (318, 62), (340, 96), (70, 96)], '5a3622'); poly_(s, [(98, 64), (312, 64), (330, 90), (80, 90)], '3a2418'); bar_(s, 68, 92, 342, 101, '935c3a'); s.fill(s.disc(205, 97, 2.6), hexc('d8ac58')); ktext(s, '반송', 190, 48, .001, WHT) if False else None
    r = rnd(5952)
    for i in range(20): x, y, t = 96 + (i % 10) * 21 + r.uniform(-3, 3), 70 + (i // 10) * 9 + r.uniform(-2, 2), r.uniform(-.25, .25); p = lambda u, v: (x + u * np.cos(t) - v * np.sin(t), y + u * np.sin(t) + v * np.cos(t)); poly_(s, [p(0, 0), p(24, 0), p(24, 14), p(0, 14)], 'fbf6e6'); line_(s, [p(0, 0), p(12, 7), p(24, 0)], 1, 'c8b894'); s.fill(s.disc(*p(20, 11), 1.4), hexc('d83a34')); line_(s, [p(4, 11), p(13, 11)], 1, '8a7a74', .7)
    poly_(s, [(214, 22), (262, 18), (266, 42), (218, 46)], 'fffdf4'); [line_(s, [(220, 26 + i * 4), (256 - (i % 2) * 8, 23 + i * 4)], 1, '6a5a5c', .8) for i in range(4)]; ktext(s, '10살', 224, 30, .001, INK) if False else None; glamp(s, 116, 41, 1.4, 90, 1.0); han(s, 356, 101, 7.8); s.lamps.append((240, 36, 50, hexc('fff4d0'), .8)); return s
@scene
def stl_collector():
    """닫을 시각: 노란 쪽지로 된 외투와 날짜 도장 머리. 창구 앞을 막아선 사람"""
    s = roundroom(5961, .52); counter(s, 330, 76, 84, 22); wclock(s, 262, 20, 8, 4, 30); [poly_(s, [(0 + i * 14, 14 + i * 9), (56 + i * 14, 14 + i * 9), (56 + i * 14, 17 + i * 9), (0 + i * 14, 17 + i * 9)], '8a6040') for i in range(6)]; [bar_(s, 4 + i * 14, 0 + i * 9, 5.4 + i * 14, 15 + i * 9, 'c89a48') for i in range(6)]
    s.lamps += [(330, 44, 80, hexc('ffd890'), 1.0), (132, 44, 90, hexc('fff0a8'), 1.4)]; collector(s, 132, 101, 1.2); r = rnd(5962); [poly_(s, [(x, y), (x + 5, y - 1.6), (x + 6, y + 2.4), (x + 1, y + 4)], 'ffe27a') for x, y in zip(r.uniform(40, 260, 26), r.uniform(10, 98, 26))]
    tae(s, 236, 101, 7.6); han(s, 290, 101, 7.8); hs(s, 368, 101, 6.7); ver(s, 394, 101, 6.6); return s
@scene
def stl_name():
    """불이 하나 남은 자리: 세 글자를 적는 손, 또렷해지는 얼굴"""
    s = roundroom(5971, .46); s.fill(s.rect(0, 0, W, H), hexc('0c1416'), .34, lit=False); counter(s, 206, 100, 236, 26, False); glamp(s, 206, 71, 1.7, 130, 1.5); apron(s, 146, 98, 7.6, True, 1); han(s, 272, 98, 7.9); counter(s, 206, 101, 236, 26, False); glamp(s, 206, 72, 1.7, 60, .6)
    poly_(s, [(214, 74), (254, 74), (250, 66), (218, 66)], 'fffdf4'); ktext(s, '신재이', 221, 66.4, .62, '3a3440'); pencil(s, 258, 68, -1.0, 13); s.lamps.append((150, 40, 40, hexc('ffe8c8'), .7)); pcard(s, 176, 72, .9, .2); pcard(s, 188, 73, .9, -.3); motes(s, 34, (110, 20, 200, 66), 'ffe8c0', 5972, .6); return s
@scene
def stl_cup3():
    """목요일의 방의 셋째 잔: 책을 읽는 사람, 책장 위의 붉은 책갈피, 김 나는 찻잔 셋"""
    s = clubroom(5981, .82); apron(s, 158, 95, 7.2, True, 1); poly_(s, [(94, 100), (318, 100), (310, 76), (102, 76)], 'fdf6ea'); [bar_(s, x, 82 + (x % 2) * 2, x + 6, 100, 'e8c0b0', .7) for x in range(98, 312, 16)]; bar_(s, 100, 75, 312, 78, 'ffffff')
    [poly_(s, [(196, 75), (196 + d * 4, 58), (196 + d * 26, 61), (196 + d * 28, 75)], 'fffaee') for d in (-1, 1)]; line_(s, [(196, 75), (196, 59)], 1, 'c0a888'); ribbon(s, [(198, 58), (206, 66), (204, 76), (214, 88)], 2); [(tcup(s, x, 77, 1.5, 'ffffff'), steam_(s, x, 66, 4, .5)) for x in (120, 244, 288)]; s.fill(ell(s, 266, 77, 10, 2), hexc('ffffff')); [s.fill(s.disc(260 + i * 5, 74.6, 2.3), hexc('d8964a')) for i in range(3)]
    s.lamps += [(196, 56, 110, hexc('ffe8b8'), .4), (60, 40, 60, hexc('ffd890'), .5)]; tae(s, 54, 101, 7.5); han(s, 346, 101, 7.9); mesha(s, 384, 101, 6.4); eze(s, 20, 101, 6.8); return s
@scene
def stl_dishes():
    """도서관 앞에 쉬는 집의 부엌: 스페이드 여왕 한 장, 쌓인 접시 열 장, 만세를 부르는 사람들"""
    s = ktable(5991); bar_(s, 38, 18, 106, 48, 'b86a4a'); [bar_(s, 42 + i * 13, 22, 50 + i * 13, 34, 'f8f4e8') or bar_(s, 43 + i * 13, 23, 49 + i * 13, 33, '5a7a8a') for i in range(5)]; bar_(s, 62, 36, 72, 48, '2f7ac0'); bar_(s, 86, 36, 96, 48, 'e8b030'); bar_(s, 71, 14, 73, 52, 'a87c4c')
    hs(s, 142, 93, 6.8, arm='up'); asl(s, 176, 93, 7.0, arm='up'); yuan(s, 116, 93, 6.4, spear=False); tae(s, 216, 95, 7.2); table(s, 96, 326, 75, 27, 'b8824e'); [(bar_(s, 268, 73.4 - i * 2.8, 298, 75 - i * 2.8, 'e8eeee'), bar_(s, 272, 74.6 - i * 2.8, 294, 75.6 - i * 2.8, '6a8496')) for i in range(10)]
    [pcard(s, x, y, .8, t, b) for x, y, t, b in ((130, 74, .2, 1), (150, 75, -.3, 1), (172, 74, .1, 1), (196, 75, .4, 0), (236, 74, -.1, 0))]; han(s, 338, 101, 7.8); pcard(s, 318, 58, 1.9, -.12); s.fill(s.disc(317, 57, 2.2) | s.disc(320.6, 57.4, 2.2) | s.poly([(315, 56.4), (319, 50.6), (322.6, 57)]) | s.poly([(319, 57), (317, 62.6), (321, 62.8)]), hexc('1c1a24'), lit=False); mesha(s, 384, 101, 6.4); cat(s, 60, 97, 1.7, '3a3a42', 1); sidesun(s, .3); return s
# ================================================================ 일상 지도의 자리
def attic(seed, left=True):
    """다락: 낮은 서까래, 볕"""
    s = kroom(seed); s.fill(ONE(), hexc('e8d8b8')); s.fill(s.rect(0, 74, W, H), s.vgrad([(74, hexc('b0834e')), (H, hexc('c89a62'))])); [s.fill(s.line([(205 + k * 26, 74), (205 + k * 56, H)], 1), hexc('8a6238'), .6) for k in range(-10, 11)]
    [poly_(s, p, 'd4bc90') for p in ([(0, 0), (150, 0), (0, 62)], [(W, 0), (260, 0), (W, 62)])]; [line_(s, [(a, 0), (b, 74 - 30)], 4, '9a7044') for a, b in ((60, 0), (120, 28), (350, W), (290, 382))]; bar_(s, 0, 0, W, 4, '9a7044'); bar_(s, 170, 14, 240, 50, 'a87c4c'); s.fill(s.rect(174, 18, 236, 46), s.vgrad([(18, hexc('8cd0ec')), (40, hexc('e8f8e4'))]), lit=False); bar_(s, 204, 14, 206, 50, 'a87c4c'); bar_(s, 164, 50, 246, 54, 'c89a64'); s.fill(s.poly([(174, 54), (236, 54), (300, H), (150, H)]), hexc('fff4c8'), .3, lit=False); return s
@scene
def stl_attic():
    """다락 왼쪽: 창턱의 조개 다섯, 이불 네 채"""
    s = attic(6001); [s.fill(ell(s, 176 + i * 14, 49.4, 2.4 + i * .7, 1.8 + i * .5), hexc(c)) for i, c in enumerate(('f4d8c0', 'e8a88c', 'fbf4e4', 'd8b088', 'f8e4d0'))]
    for x, c in ((20, 'c85a4a'), (108, '4a7ab0'), (262, 'e0a840'), (344, '5a9a6a')): bar_(s, x, 84, x + 58, 92, 'f8f4ea'); poly_(s, [(x + 14, 82), (x + 60, 83), (x + 62, 93), (x + 14, 93)], c); s.fill(ell(s, x + 7, 84, 7, 3), hexc('ffffff'))
    asl(s, 372, 78, 0.01) if False else None; hs(s, 262, 80, 0.01) if False else None; tae(s, 206, 101, 7.2); return s
@scene
def stl_atticr():
    """다락 오른쪽: 일곱 살의 침대에 이어 붙인 의자 둘, 천장의 분필 별"""
    s = attic(6011); r = rnd(6012); 
    for x, y, z in ((30, 12, 3), (58, 22, 2), (86, 8, 2.4), (112, 16, 1.8), (20, 32, 2), (300, 10, 2.4), (330, 20, 3), (362, 9, 2), (386, 26, 2.4), (346, 34, 1.8), (142, 8, 2)): [line_(s, [(x - z * np.cos(a), y - z * np.sin(a)), (x + z * np.cos(a), y + z * np.sin(a))], 1, 'ffffff', 1, False) for a in (0, 1.05, 2.1)]
    [line_(s, p, 1, 'ffffff', .7, False) for p in ([(30, 12), (58, 22)], [(58, 22), (86, 8)], [(330, 20), (362, 9)], [(362, 9), (386, 26)])]; bar_(s, 36, 80, 112, 90, 'a87c4c'); bar_(s, 34, 66, 38, 98, '8a5a34'); bar_(s, 38, 74, 110, 82, 'f8f4ea'); bar_(s, 58, 73, 112, 84, 'a8c8e0'); [s.fill(s.disc(64 + i * 10, 78 + (i % 2) * 3, 1.4), hexc('fff0a0')) for i in range(5)]; [chair(s, x, 98, 1.1, '9a6a40', d=-1) for x in (124, 144)]
    shelf(s, 268, 330, 56, 92, 2, 6013, 'a87c4c', 1.1); cat(s, 86, 72, 1.5, '3a3a42', 1, True); han(s, 232, 101, 7.7); return s
@scene
def stl_yard():
    """뒷마당의 빨랫줄: 돛처럼 부푼 이불보 여섯 장"""
    s = june16(6021, 58, ((60, 12, 26), (330, 10, 28)), ((196, 14, 1.0), (380, 24, .9))); hill = 60 - 4 * np.sin(s.X / 64); s.fill(s.Y > hill, s.vgrad([(56, hexc('a8c870')), (H, hexc('6c9a48'))])); s.fill((s.Y > hill) & (s.noise(5, 3, 2, seed=6022) > .62), hexc('8cb858'), .8); cottage(s, 368, 84, 1.3); line_(s, [(20, 22), (170, 28), (316, 22)], 1, '8a7a64'); [bar_(s, x - 1.6, 16, x + 1.6, 98, '8a6a48') for x in (20, 316)]
    for i, (x, c) in enumerate(((30, 'ffffff'), (76, 'f0b0a0'), (122, 'ffffff'), (168, 'a8d4ec'), (214, 'fff0c0'), (260, 'ffffff'))): y = 25 + 2.4 * np.sin(np.pi * (x - 20) / 296); m = s.poly([(x, y), (x + 40, y), (x + 46, y + 18), (x + 42, y + 40), (x + 6, y + 38), (x + 8, y + 18)]); s.fill(m, hexc(c)); s.fill(m & (np.sin((s.X - x) / 4.2 - s.Y / 15) > .74), hexc(c) * .9, .8); [bar_(s, x + a, y - 2, x + a + 1.6, y + 3, 'd8a058') for a in (6, 32)]
    [bar_(s, 34 + i * 14, 84, 41 + i * 14, 88, 'f8f4ea') for i in range(0)]; bar_(s, 128, 88, 158, 99, 'c89a5c'); s.fill(ell(s, 143, 87, 15, 4), hexc('ffffff')); hs(s, 108, 101, 7.0, arm='up'); tae(s, 206, 101, 7.3); sidesun(s, .5); return s
@scene
def stl_clock():
    """시계방: 벽 가득한 4시 12분, 초 여섯 개에 불이 켜진 케이크, 볼을 부풀린 주인"""
    s = libroom(6031, 72, 'b08a5c', '7a5236', 'xl', .8); r = rnd(6032); 
    for i in range(12):
        for j in range(3): x = 18 + i * 34 + (j % 2) * 12; (150 < x < 262 and j == 2) or wclock(s, x, 14 + j * 20, 5.4 + (i * j) % 3, 4, 12)
    table(s, 136, 276, 76, 24, '9a6238'); fig(s, 252, 94, 6.8, hair='d8d4cc', coat='5a6a5a', legs='4a4440'); s.fill(ell(s, 253, 40, 3.4, 2.4), hexc('f0a890')); table(s, 136, 276, 76, 24, '9a6238'); s.fill(ell(s, 206, 74, 19, 4), hexc('ffffff')); bar_(s, 191, 62, 221, 73, 'fbe8d0'); s.fill(ell(s, 206, 62, 15, 3), hexc('ffffff')); bar_(s, 191, 67, 221, 69, 'd84a5a'); [bar_(s, 194 + i * 4.6, 54, 195.6 + i * 4.6, 62, ('4a8ac0', 'e8a030', 'd84a5a')[i % 3]) for i in range(6)]; [s.glowfill(ell(s, 194.8 + i * 4.6, 51.6, 1.2, 2.2), hexc('ffe070'), 1.0) for i in range(6)]; s.lamps.append((206, 52, 100, hexc('ffd880'), 1.2)); tae(s, 90, 101, 7.3); mesha(s, 122, 101, 6.4); asl(s, 326, 101, 7.0); return s
@scene
def stl_bus():
    """다리 위에 선 빨간 이층 버스: 창마다 멎은 승객, 뒤에서 미는 사람"""
    s = june16(6041, 48, ((60, 12, 26), (360, 10, 24)), ((30, 20, 1.0), (386, 26, .9))); x = -4; r = rnd(6042)
    while x < W: w = r.uniform(12, 24); h = r.uniform(8, 20); bar_(s, x, 52 - h, x + w, 60, tuple(hexc('b8b0a4') * r.uniform(.9, 1.1))); x += w + 1
    s.fill(s.rect(0, 58, W, 74), hexc('6cb0bc')); bar_(s, 0, 70, W, H, 'a89c8c'); bar_(s, 0, 70, W, 73, 'd8ccb4'); [bar_(s, x, 62, x + 3, 72, 'd8ccb4') for x in range(4, W, 16)]; bar_(s, 0, 60, W, 63, 'e4dac4')
    bar_(s, 128, 10, 306, 90, 'd8342c'); bar_(s, 128, 10, 306, 14, 'f04a3c'); bar_(s, 128, 46, 306, 50, 'f8e8c0'); [(bar_(s, 134 + i * 24, y, 154 + i * 24, y + 20, 'cfe8ec'), fig(s, 144 + i * 24, y + 24, 3.0, hair=('3a302c', '8a6a4a', 'c8a060')[(i + j) % 3], coat=('4a7ab0', 'e0b850', '7a9a6a', 'c890a0')[(i * 2 + j) % 4]), bar_(s, 133 + i * 24, y + 20, 155 + i * 24, y + 23, 'd8342c')) for j, y in enumerate((20, 54)) for i in range(7) if not (j and i == 6)]
    bar_(s, 280, 53, 302, 88, '8a201c'); bar_(s, 128, 77, 280, 90, 'c02c26'); [(s.fill(s.disc(x, 90, 9), hexc('26242a')), s.fill(s.disc(x, 90, 4), hexc('c8c8c8'))) for x in (158, 262)]; asl(s, 106, 101, 7.2, arm='out'); goc(s, 226, 101, 6.0); tae(s, 334, 101, 7.3); bar_(s, 372, 40, 374, 98, '6a6a70'); s.fill(s.disc(373, 40, 7), hexc('d8342c')); s.fill(s.disc(373, 40, 4.4), hexc('ffffff')); bar_(s, 364, 38.6, 382, 41.4, '2c4a8a'); sidesun(s, .4); return s
@scene
def stl_phone():
    """빨간 전화 부스: 매달린 수화기, 한 발을 내디딘 청년"""
    s = june16(6051, 46, ((60, 10, 24), (330, 14, 28)), ()); [ (bar_(s, x, 14 + (i % 3) * 5, x + 40, 72, ('c8b498', 'b89c80', 'd8c8b0')[i % 3]), [bar_(s, x + 5 + a * 11, 22 + b * 13, x + 11 + a * 11, 31 + b * 13, '6a7a84') for a in range(3) for b in range(3)]) for i, x in enumerate(range(0, W, 42))]; s.fill(s.rect(0, 72, W, H), hexc('a89c8c')); s.fill(s.rect(0, 72, W, H) & (s.noise(8, 2, 2, seed=6052) > .6), hexc('8c8274'), .7)
    bar_(s, 176, 6, 236, 100, 'c8302a'); bar_(s, 172, 2, 240, 9, 'e04438'); bar_(s, 180, 11, 232, 18, 'fff4d8'); ktext(s, '전화', 197, 11, .62, '2a2430'); s.glowfill(s.rect(182, 22, 230, 92), hexc('ffeec0'), .24); s.fill(s.rect(182, 22, 230, 92), hexc('e8e4cc'), .5); [bar_(s, 182, y, 230, y + 1.6, 'c8302a') for y in range(33, 92, 12)]; [bar_(s, x, 22, x + 1.6, 92, 'c8302a') for x in (193, 218)]; bar_(s, 198, 36, 214, 58, '2a2a32'); s.fill(s.disc(206, 44, 4), hexc('d8dce0')); line_(s, [(200, 56), (196, 66), (200, 74)], 1, '3a3a44'); line_(s, [(197, 74), (203, 80)], 3, '1c1c24'); s.lamps.append((206, 50, 70, hexc('ffe8b0'), .9))
    fig(s, 262, 101, 6.9, hair='a8703c', coat='3a8a6a', legs='4a5a80', bag='d89a3a'); han(s, 142, 101, 7.8); tae(s, 104, 101, 7.4); bar_(s, 153, 87, 164, 100, '4a3a2c'); bar_(s, 154.6, 89, 162.4, 98.4, 'ffc850', 1, False); s.lamps.append((158, 94, 60, hexc('ffb860'), .8)); sidesun(s, .3); return s
def sheep(s, x, y, k, d=1):
    s.fill(ell(s, x, y - 7 * k, 8 * k, 5.4 * k), hexc('fdfaf0')); [s.fill(s.disc(x + a * k, y - b * k, 2.6 * k), hexc(c)) for a, b, c in ((-6, 9, 'ffffff'), (-2, 11, 'ffffff'), (3, 11, 'fdfaf0'), (6, 8.6, 'ece4d0'), (-6, 5, 'ece4d0'), (2, 3.6, 'e0d8c4'))]; [bar_(s, x + a * k, y - 3 * k, x + a * k + 1.6 * k, y, '3a3434') for a in (-5, -2, 2.4, 5)]; s.fill(ell(s, x + d * 9 * k, y - 9 * k, 3 * k, 3.4 * k), hexc('4a4240')); s.fill(ell(s, x + d * 6.6 * k, y - 11 * k, 2 * k, 1 * k), hexc('4a4240')); s.fill(s.disc(x + d * 10 * k, y - 9.8 * k, max(.7, .6 * k)), hexc('ffe8a0'), lit=False)
@scene
def stl_sheep():
    """웨일스의 언덕: 멎은 양 떼와 돌담. 등불을 든 맨발의 사람"""
    s = june16(6061, 50, ((90, 9, 26), (240, 16, 28), (370, 10, 22)), ()); 
    for y, c, a, w in ((44, '7c9c98', 18, 46), (54, '92b070', 12, 60)): t = y - a * np.abs(np.sin(s.X / w + a)); s.fill((s.Y > t) & (s.Y < 80), hexc(c))
    s.fill(s.Y > 60 + 5 * np.sin(s.X / 80), s.vgrad([(56, hexc('b0d07c')), (H, hexc('78a64c'))])); s.fill((s.Y > 60 + 5 * np.sin(s.X / 80)) & (s.noise(6, 3, 2, seed=6062) > .62), hexc('98c264'), .8); r = rnd(6063); [s.fill(ell(s, x, 66 + 4 * np.sin(x / 70) + r.uniform(-1, 1), 4.4, 2.6), hexc(('a8a494', 'c0bcac', '8c887c')[i % 3])) for i, x in enumerate(np.arange(0, W, 7.4))]; [sheep(s, x, y, k, d) for x, y, k, d in ((36, 60, .5, 1), (70, 57, .45, -1), (330, 62, .5, -1), (376, 58, .5, 1), (300, 58, .42, 1), (60, 86, 1.2, 1), (112, 98, 1.7, -1), (330, 92, 1.5, -1), (382, 84, 1.1, -1), (276, 82, 1.0, 1))]
    eze(s, 176, 101, 7.4, arm='out'); bar_(s, 192, 56, 201, 68, '4a3a2c'); bar_(s, 193.4, 58, 199.6, 66.4, 'ffd060', 1, False); line_(s, [(196, 56), (196, 52)], 1, '4a3a2c'); s.lamps.append((196, 62, 80, hexc('ffc070'), .8)); han(s, 226, 101, 7.7); sidesun(s, .5); return s
@scene
def stl_station():
    """이름이 긴 역: 승강장보다 긴 이름표, 끝까지 읽는 안경 쓴 사람"""
    s = june16(6071, 46, ((60, 8, 22), (350, 8, 26)), ()); t = 50 - 10 * np.abs(np.sin(s.X / 60)); s.fill((s.Y > t) & (s.Y < 72), hexc('8cb068')); bar_(s, 20, 8, 150, 58, 'd8b888'); poly_(s, [(12, 10), (158, 10), (146, 0), (24, 0)], '6a5a4c'); [(bar_(s, x, 20, x + 18, 42, 'fbf4e0'), bar_(s, x + 2, 22, x + 16, 40, 'ffe08c')) for x in (32, 62, 112)]; bar_(s, 88, 22, 104, 58, '3a7a6a')
    bar_(s, 0, 58, W, 74, 'c8bca4'); bar_(s, 0, 56, W, 59, 'e8dcc4'); bar_(s, 164, 18, W, 38, 'fdfaf0'); bar_(s, 164, 18, W, 19.6, '2c4a8a'); bar_(s, 164, 36.4, W, 38, '2c4a8a'); [bar_(s, x, 38, x + 2.6, 57, '8a8a8c') for x in (176, 262, 348, 402)]; r = rnd(6072); x = 170
    while x < W: w = r.uniform(2.2, 4.2); h = r.choice([7, 7, 10]); bar_(s, x, 31 - h, x + 1.4, 31, '24243a'); bar_(s, x, 24 + (int(x) % 3) * 2.4, x + w, 25.4 + (int(x) % 3) * 2.4, '24243a'); (int(x) % 2) and bar_(s, x + w - 1, 25, x + w, 31, '24243a'); x += w + 1.8
    bar_(s, 0, 74, W, H, '8a8074'); [bar_(s, x, 82, x + 9, 98, '6a4c38') for x in range(-4, W, 18)]; [bar_(s, 0, y, W, y + 2, 'c0c4c8') for y in (82, 95)]; ver(s, 214, 73, 5.0); tae(s, 180, 73, 5.2); fig(s, 330, 73, 4.9, hair='8a6a4a', coat='2c3a5a', legs='2a2a34', arm='up'); poly_(s, [(341, 26), (352, 28), (351, 36), (341, 34)], '3a9a5a'); line_(s, [(341, 24), (339, 44)], 1, '8a6a48'); sidesun(s, .5); return s
@scene
def stl_quay():
    """홀리헤드 선창: 불 켜진 매표소, 하품하다 만 직원, 유리 같은 바다"""
    s = june16(6081, 48, ((90, 10, 26), (270, 14, 26)), ((40, 20, 1.1), (190, 12, 1.0), (360, 18, 1.0))); s.fill(s.rect(0, 48, W, 74), s.vgrad([(48, hexc('a4d8d4')), (74, hexc('4c9cac'))])); s.fill(s.rect(0, 48, W, 74) & (s.noise(46, 1.6, 2, seed=6082) > .64), hexc('e4faf4'), .6); s.fill(s.poly([(0, 48), (60, 44), (120, 48)]), hexc('8cb068'))
    liner(s, 120, 64, 104); wdeck(s, 74, 6083, 'a87c50'); [bar_(s, x, 64, x + 5, 80, '7a5434') for x in (8, 60, 200)]; bar_(s, 262, 14, 372, 86, 'f4ead0'); poly_(s, [(252, 16), (382, 16), (366, 2), (268, 2)], 'b8503c'); bar_(s, 280, 30, 336, 62, '6a4c34'); s.glowfill(s.rect(283, 33, 333, 60), hexc('ffd880'), .6); bar_(s, 276, 62, 340, 66, 'a87850'); fig(s, 308, 76, 4.6, hair='c86a3a', coat='3a5a8a'); bar_(s, 276, 65, 340, 80, 'f0e4c8'); bar_(s, 276, 62, 340, 65, 'a87850'); ktext(s, '더블린 16:30', 268, 18, .7, '2c4a78'); bar_(s, 348, 36, 366, 86, '4a7a8a')
    asl(s, 232, 101, 7.3); hs(s, 190, 101, 6.9); han(s, 392, 101, 7.8); s.lamps.append((308, 48, 60, hexc('ffd890'), .8)); sidesun(s, .4); return s
@scene
def stl_sea():
    """멎은 바다를 걷는 집: 물에 남은 네모난 자국, 유리 속의 고등어 떼, 뒷문턱의 두 사람"""
    s = june16(6091, 40, ((70, 9, 26), (300, 10, 30)), ((30, 20, 1.0), (240, 12, 1.0), (384, 22, 1.0))); s.fill(s.rect(0, 40, W, H), s.vgrad([(40, hexc('a8dcd8')), (64, hexc('5cb0bc')), (H, hexc('2c7c94'))])); s.fill(s.rect(0, 40, W, 70) & (s.noise(50, 1.6, 2, seed=6092) > .64), hexc('ecfcf6'), .6)
    r = rnd(6093); [(line_(s, [(x, y), (x + 4, y - 2.2), (x + 9, y - 1.4)], 2, 'dcecf0', .9, False), line_(s, [(x + 1, y + .8), (x + 8, y - .4)], 1, '4a7a90', .8, False)) for x, y in zip(np.concatenate([r.normal(80, 34, 22), r.normal(330, 26, 16)]), np.concatenate([r.normal(88, 6, 22), r.normal(90, 5, 16)]))]
    [poly_(s, [(262 + i * 24, 72 - i * 3.6), (280 + i * 23, 71.6 - i * 3.6), (282 + i * 23, 76 - i * 3.9), (260 + i * 24, 76.4 - i * 3.9)], 'e4f8f4', .85, False) for i in range(6)]; [poly_(s, [(x - 6, 62), (x + 6, 62), (x + 8, 80), (x - 8, 80)], '8a7a5c') for x in (164, 236)]; [s.fill(ell(s, x, 81, 15, 3), hexc('f4fffc'), .9) for x in (164, 236)]; cottage(s, 200, 66, 1.3); bar_(s, 178, 64, 224, 68, '9a7044')
    fig(s, 190, 84, 4.6, hair='4a9e68', coat='2c3f66', legs='e6c6ac', vivid=True); fig(s, 210, 84, 4.8, hair='f4f4f4', coat='1c1c26', legs='e6c6ac'); [s.fill(ell(s, x, 85, 9, 1.8), hexc('f4fffc'), .8) for x in (190, 210)]; sidesun(s, .5); return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(S24); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S24[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
