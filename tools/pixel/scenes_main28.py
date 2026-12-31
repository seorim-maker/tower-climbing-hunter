# 본 게임 28챕터 장소 그림. 사용: python3 tools/pixel/scenes_main28.py <폴더> [이름 …]
# 색으로 묶는다: 네 가지 잉크(청록·자홍·노랑·먹)가 어긋나게 찍힌 인쇄물. 하늘은 크림색 종이에 망점, 탑 둘레에는 청록과 자홍의 헛그림자
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main27 import *
from scenes_main19 import ivan, ste19, snowf
from scenes_main9 import ste, BRA, STE
from scenes_main14 import goat
from scenes_main23 import gull, vest
from scenes_main12 import cairo, dove, plamp
from scenes_main6 import boat as fboat, baek, steam_
from scenes_main21 import YUNS
from scenes_main18 import goc, hanj, sack, tube
from scenes_main7 import jin
import kit
S28 = {}
def scene(f): S28[f.__name__] = f; return f
CY, MG, YL, KK, PAPER = '38b8e0', 'e84c94', 'ffd83c', '20203a', 'fbf4e2'
NOR = dict(hair='a8acb4', coat='34384c', legs='24283a', skin='ecd0b8')
for _k, _v in {
 # 낮: 크림색 종이에 청록 잉크
 'cd': dict(sky=[(0, '6cc4e4'), (36, 'a8dcea'), (66, 'f0f0dc'), (90, 'fbf0d0')], glow=(205, 26, 'fffaf0', .22), cloud=('8cd0e8', 'fbf8ec'), haze='c8e0e0', amb=.95, ambc=(1.0, 1.0, 1.0), lamp='ffe0a0', win='fff4cc', sea=('2c90b8', '8cd4e4', 'ffffff'), b1='b0c8d4', b2='88a4bc', b3='4c6484', ground='e8ece8'),
 # 저녁: 자홍에서 노랑으로
 'ce': dict(sky=[(0, '5c3c84'), (34, 'c04c94'), (62, 'f48c84'), (90, 'ffd468')], glow=(205, 34, 'fff0d8', .22), cloud=('8c4490', 'f49c98'), haze='d08094', amb=.86, ambc=(1.03, .97, .99), lamp='ffd890', win='ffe49c', sea=('4c3c80', 'd86c90', 'ffe0a0'), b1='a46c98', b2='74508c', b3='402c60', ground='a898b8'),
 # 밤: 먹에 자홍과 청록이 비친다
 'cn': dict(sky=[(0, '14123a'), (44, '2c2464'), (74, '5c3480'), (90, '8c4488')], glow=(205, 24, 'f0e8ff', .24), cloud=('1c1a4c', '503078'), haze='443070', amb=.74, ambc=(.98, .97, 1.05), lamp='ffd490', win='ffe098', sea=('121036', '342c70', 'e0ecff'), b1='443c78', b2='2e2a5c', b3='18163a', ground='8c88b8'),
 # 새벽·새해 볕: 종이색
 'cm': dict(sky=[(0, 'a4d8e4'), (40, 'f0ecd4'), (70, 'ffdca0'), (90, 'ffb484')], glow=(205, 56, 'fff4d0', .28), cloud=('c4dcd8', 'fff4dc'), haze='f0d8b8', amb=.94, ambc=(1.03, 1.0, .97), lamp='ffe0a0', win='fff0c0', sea=('4c94b0', 'e0c8a8', 'fff8e0'), b1='c4b4ac', b2='9c8c94', b3='5c546c', ground='f0ece0'),
}.items(): kit.TH[_k] = {**kit.TH['wd'], **_v}
# ---------------------------------------------------------------- 도구
def dots(s, m, c, step=5, k=1.0, top=0, bot=60, up=True, a=.8, lit=False):
    """망점: 한쪽 끝으로 갈수록 점이 굵어진다"""
    row = np.floor(s.Y / step); dx = (s.X + (row % 2) * step / 2) % step - step / 2; dy = s.Y % step - step / 2; t = np.clip((s.Y - top) / max(bot - top, 1), 0, 1); t = 1 - t if up else t
    s.fill(m & (np.hypot(dx, dy) < step * .62 * t * k), hexc(c), a, lit=lit)
def ink(s, m, c, a=.45): s.rgb[:] = np.where(m[..., None], s.rgb * (1 - a) + s.rgb * hexc(c) * a, s.rgb)
def ptower(s, x, w=15, top=-4, base=62, d=7, a=.55, c1=CY, c2=MG, main=True):
    """겹쳐 찍힌 탑: 청록과 자홍의 헛그림자"""
    for q, c in ((-d, c1), (d, c2), (-d * .5, YL)): m = s.poly([(x + q - w * .5, base), (x + q - w * .36, top), (x + q + w * .36, top), (x + q + w * .5, base)]); s.fill(m, hexc(c), a * (1 if c != YL else .6), lit=False); s.fill(m & (s.Y.astype(int) % 7 == 0), hexc(c) * .8, a, lit=False)
    main and tower(s, x, w, top, base)
def reg(s, x, y, r=4, c=KK, a=.8):
    """인쇄용 맞춤 표시"""
    s.fill((np.abs(np.hypot(s.X - x, s.Y - y) - r) < .7) | (np.abs(s.X - x) < .6) & (np.abs(s.Y - y) < r + 3) | (np.abs(s.Y - y) < .6) & (np.abs(s.X - x) < r + 3), hexc(c), a, lit=False)
def bars28(s, x, y, w=5, a=.9): [s.fill(s.rect(x + i * w, y, x + i * w + w, y + w), hexc(c), a, lit=False) for i, c in enumerate((CY, MG, YL, KK))]
def pskyline(s, y, h, seed, col='b1', wins=0, hz=.4, d=2):
    """청록·자홍이 어긋나 찍힌 건물 줄"""
    k0 = s.rgb.copy(), s.emis.copy(), s.lit.copy(); s.skyline(y, h, seed, hz, col, .04, wins=0); m = np.abs(s.rgb - k0[0]).sum(-1) > .02; s.rgb[:], s.emis[:], s.lit[:] = k0
    for q, c in ((-d, CY), (d, MG)): mm = np.roll(m, q, 1); s.fill(mm, hexc(c), .55, lit=False)
    s.skyline(y, h, seed, hz, col, .04, wins=wins)
def slab28(s, x, y=5, w=150, h=8, a=1.0):
    """하늘에서 내려오는 하얀 것: 밑에서 올려다본 종이 한 장. 가장자리에 잉크가 비친다"""
    for q, c, b in ((-4, CY, .6), (4, MG, .6), (0, 'ffffff', a)): poly_(s, [(x - w * .5 + q, y + h * .35), (x - w * .36 + q, y - 2), (x + w * .40 + q, y - 3), (x + w * .5 + q, y + h * .3), (x + w * .1 + q, y + h)], c, b, False)
    poly_(s, [(x - w * .5, y + h * .35), (x + w * .1, y + h), (x + w * .5, y + h * .3), (x + w * .5, y + h * .3 + 1.6), (x + w * .1, y + h + 1.8), (x - w * .5, y + h * .35 + 1.6)], 'b8c4dc', 1, False); s.lamps.append((x, y + 4, w * .8, hexc('fbfaff'), .35))
def seoul28(theme, seed, hz=58, wins=0, text=True, tx=205, tw=16, slab=5):
    s = Scene(theme, seed); s.sky(horizon=hz, cloud_y=(8, 40)); night = s.t['amb'] < .8
    dots(s, s.Y < 34, MG if theme != 'ce' else KK, 5, .8, 0, 34, True, .30 if not night else .35); dots(s, (s.Y > 26) & (s.Y < hz), YL, 6, .7, 26, hz, False, .5 if not night else .22)
    grid(s, hz, 17, .5 if not night else .3, 'ffffff' if night else ('e87898' if theme != 'ce' else 'ffe0b0'))
    pskyline(s, hz + 3, 38, seed + 1, 'b1', wins, .5); ptower(s, tx, tw, slab + 9, hz + 2); slab28(s, tx, slab, tw * 8); s.skyline(hz + 6, 46, seed + 2, .26, 'b2', .02, wins=wins); return s
def pdoor(s, x, y, w, h, open_=0, seed=1, stars=True, glow=.4):
    """하얀 종이 문. (x, y)=밑변 가운데"""
    x0, x1 = x - w / 2, x + w / 2; bar_(s, x0 - 4, y - h - 4, x1 + 4, y, 'c8bca4'); [s.fill(s.rect(x0 + q, y - h + q * .3, x1 + q, y + q * .3), hexc(c), .6, lit=False) for q, c in ((-3, CY), (3, MG))]
    m = s.rect(x0, y - h, x1, y); s.fill(m, s.vgrad([(y - h, hexc('ffffff')), (y, hexc('f0ead8'))]), lit=False); s.fill(m & (s.noise(12, 20, 2, seed=seed) > .62), hexc('e4dccb'), .6, lit=False); s.fill(s.line([(x, y - h), (x, y)], 1), hexc('b8ac98'), lit=False); r = rnd(seed)
    [s.fill(s.rect(a, b, a + l, b + .9), hexc('b8b0a8'), .55, lit=False) for a, b, l in zip(r.uniform(x0 + 3, x1 - 12, 24), r.uniform(y - h + 4, y - 4, 24), r.uniform(4, 9, 24))]; [s.fill(s.disc(x + q, y - h * .46, 1.6), hexc('d8b050')) for q in (-4, 4)]; s.lamps.append((x, y - h * .5, h * 1.6, hexc('fff4dc'), glow)); return m
def hammer(s, x, y, k=1.0, a=-.6, broken=False):
    c, z = np.cos(a), np.sin(a); L = 16 * k; line_(s, [(x, y), (x + c * L * (.45 if broken else 1), y + z * L * (.45 if broken else 1))], max(2, int(2.2 * k)), 'a87c50'); hx, hy = x + c * L, y + z * L; broken or poly_(s, [(hx - z * 5 * k - c * 3 * k, hy + c * 5 * k - z * 3 * k), (hx + z * 5 * k - c * 3 * k, hy - c * 5 * k - z * 3 * k), (hx + z * 5 * k + c * 3 * k, hy - c * 5 * k + z * 3 * k), (hx - z * 5 * k + c * 3 * k, hy + c * 5 * k + z * 3 * k)], '9098a4')
def wedge28(s, x, y, k=1.0, c='6c7480', d=1): poly_(s, [(x, y), (x + 14 * k * d, y - 1), (x + 14 * k * d, y - 6 * k), (x, y - 1)], c); poly_(s, [(x, y - 1), (x + 14 * k * d, y - 6 * k), (x + 14 * k * d, y - 7.4 * k)], 'b8c0cc')
def anvil(s, x, y, k=1.0): bar_(s, x - 8 * k, y - 7 * k, x + 8 * k, y, '6a4a34'); poly_(s, [(x - 16 * k, y - 17 * k), (x + 11 * k, y - 17 * k), (x + 11 * k, y - 13 * k), (x + 5 * k, y - 11 * k), (x + 7 * k, y - 7 * k), (x - 7 * k, y - 7 * k), (x - 5 * k, y - 11 * k), (x - 9 * k, y - 13 * k)], '4a4e58'); bar_(s, x - 14 * k, y - 17 * k, x + 11 * k, y - 15.6 * k, '9aa0ac')
def bang(s, x, y, r=7, c='fff4c0'): [line_(s, [(x + np.cos(a) * r * .5, y + np.sin(a) * r * .5), (x + np.cos(a) * r, y + np.sin(a) * r)], 1, c, 1, False) for a in np.linspace(0, 6.28, 9)[:-1]]
def phone28(s, x, y, k=1.0, c='d83c34'): bar_(s, x - 9 * k, y - 8 * k, x + 9 * k, y, c); line_(s, [(x - 10 * k, y - 10 * k), (x + 10 * k, y - 10 * k)], max(2, int(3 * k)), tuple(hexc(c) * .8)); [bar_(s, x + a * k, y - 11.5 * k, x + (a + 4) * k, y - 6.5 * k, tuple(hexc(c) * .8)) for a in (-11, 7)]; s.fill(s.disc(x, y - 4 * k, 3 * k), hexc('fff4dc'))
def ghosts(s, spots, k=6.0):
    """겹쳐 찍힌 사람: 잉크 색으로만 찍힌 몸"""
    for i, (x, y) in enumerate(spots): c = (CY, MG, YL)[i % 3]; m = s.disc(x, y - 7.9 * k, 1.6 * k) | s.poly([(x - 2 * k, y - 6.6 * k), (x + 2 * k, y - 6.6 * k), (x + 1.6 * k, y), (x - 1.6 * k, y)]); s.fill(m, hexc(c), .55, lit=False)
def lantern28(s, x, y, k=1.0, c='ffb860', p=.4): s.glowfill(ell(s, x, y, 2.6 * k, 3.4 * k), hexc(c), .9); bar_(s, x - 1.6 * k, y - 4.4 * k, x + 1.6 * k, y - 3 * k, '4a3024'); s.lamps.append((x, y, 34 * k, hexc(c), p))
def note28(s, x, y, w=10, h=7, c='fffdf4', n=2, a=0): m = poly_(s, [(x, y), (x + w, y + a), (x + w - a, y + h + a), (x - a, y + h)], c, 1, False); [line_(s, [(x + 1.5, y + 2 + i * 2.2), (x + w - 2.5, y + 2 + i * 2.2 + a * .8)], 1, '8a94a8', .9, False) for i in range(n)]
def flag28(s, x, y, w, h, base, fn, pole=40, wave=2):
    line_(s, [(x, y - 3), (x, y + pole)], 2, '8a6a48'); t = np.clip((s.X - x) / w, 0, 1); yy = s.Y - y - np.sin(t * 5) * wave * t; m = (s.X >= x) & (s.X < x + w) & (yy >= 0) & (yy < h); s.fill(m, hexc(base), lit=False); fn and fn(m, t, yy / h)
# ================================================================ 서울: 아침부터 밤까지
@scene
def sv_forge():
    """흑철방의 아침: 불을 뒤적이는 등, 모루 위의 쇠 쐐기, 문밖의 볕과 어긋난 하늘"""
    s = forge27(9011, .80, 92, True, False); bar_(s, 268, 6, 394, 78, '3a2a20'); m = s.rect(273, 10, 389, 78); s.fill(m, s.vgrad([(10, hexc('6cc4e4')), (52, hexc('f8ecd0')), (78, hexc('ffd49c'))]), lit=False); dots(s, m, MG, 5, .8, 10, 40, True, .3); r = rnd(9012); [s.fill(s.rect(x + q, 64 - h, x + 11 + q, 72) & m, hexc(c), a, lit=False) for x, h in zip(range(273, 389, 11), r.uniform(4, 16, 12)) for q, c, a in ((-2, CY, .6), (2, MG, .6), (0, '7c8cac', 1))]
    for q, c, a in ((-5, CY, .6), (5, MG, .6), (0, 'fdfdff', 1)): poly_(s, [(326 + q, 10), (336 + q, 10), (339 + q, 66), (323 + q, 66)], c, a, False)
    s.fill(s.rect(273, 69, 389, 78), hexc('f4f6f8'), lit=False); s.lamps.append((330, 40, 150, hexc('fff0d0'), .45)); goc(s, 60, 101, 8.0); anvil(s, 170, 98, 1.25); wedge28(s, 160, 76, 1.3); hammer(s, 214, 99, 1.3, -1.2); tae(s, 244, 102, 7.6); hs(s, 300, 101, 7.0); steam_(s, 160, 68, 4, .3); [bar_(s, x, 88, x + 26, 92, 'a87c50') for x in (120,)]; note28(s, 124, 82, 14, 7); return s
@scene
def sv_day():
    """벽이 물러난 낮: 한강과 흰 탑, 잉크가 어긋난 하늘, 강가의 솥과 사람들"""
    s = seoul28('cd', 9021, 56); river(s, 60, 82, .7); [s.fill(s.rect(x + q, 62 + i * 3.4, x + 14 + q, 63 + i * 3.4), hexc(c), .55, lit=False) for i, x in enumerate((196, 200, 190, 203, 195)) for q, c in ((-6, CY), (6, MG), (0, 'ffffff'))]; fboat(s, 92, 76, .9, 1, seed=1, lamps=False); fboat(s, 308, 72, .7, -1, seed=2, hull='c84a3c', lamps=False)
    poly_(s, [(0, 82), (W, 80), (W, H), (0, H)], 'dcd8cc'); s.fill((s.Y > 80) & (s.noise(26, 4, 2, seed=9022) > .56), hexc('eef0ea')); [bar_(s, x, 72, x + 1.6, 86, '8a94a0') for x in range(8, W, 28)]; bar_(s, 0, 76, W, 77, 'a8b0b8'); crowd(s, [(40, 98, 5.6), (56, 99, 5.6), (352, 98, 5.6), (370, 99, 5.6), (386, 97, 5.6)], seed=9023); s.fill(ell(s, 150, 92, 13, 8), hexc('3a3a40')); s.fill(ell(s, 150, 86, 13, 3), hexc('e8c890')); steam_(s, 150, 80, 6, .6); hgs(s, 172, 100, 6.4); [gull(s, x, y, 1.1) for x, y in ((120, 30), (140, 38), (286, 26))]; reg(s, 398, 12); bars28(s, 6, 94); return s
@scene
def sv_eve():
    """벽 없는 저녁: 강에 겹쳐 비치는 세 가지 노을, 켜지는 랜턴"""
    s = seoul28('ce', 9031, 56, 50); river(s, 60, 84, .8); [s.fill(s.rect(x + q, 62 + i * 3.4, x + 14 + q, 63.2 + i * 3.4), hexc(c), .6, lit=False) for i, x in enumerate((196, 200, 190, 203, 195, 199)) for q, c in ((-6, CY), (6, MG), (0, 'fff4dc'))]; [fboat(s, x, y, k, d, seed=int(x), hull=h) for x, y, k, d, h in ((70, 78, 1.0, 1, '2f6a9a'), (128, 71, .7, 1, 'c84a3c'), (292, 73, .8, -1, '3c7a68'), (356, 80, 1.05, -1, '8a4a6a'))]
    poly_(s, [(0, 86), (W, 84), (W, H), (0, H)], '7c688c'); s.fill((s.Y > 85) & (s.noise(26, 4, 2, seed=9032) > .56), hexc('9484a4')); line_(s, [(0, 82), (100, 85), (205, 82), (310, 85), (W, 82)], 1, '3a2c4c'); [lantern28(s, x, 87 - abs((x % 100) - 50) * .04, .8, p=.3) for x in range(14, W, 38)]; crowd(s, [(30, 100, 5.4), (46, 101, 5.4), (368, 100, 5.4), (386, 101, 5.4)], seed=9033); reg(s, 398, 12, c='fff4dc', a=.6); return s
@scene
def sv_night():
    """벽 없는 밤: 창불, 물 위의 집어등, 별 대신 망점"""
    s = seoul28('cn', 9041, 56, 110); r = rnd(9042); [s.fill(s.disc(x, y, q), hexc(c), .8, lit=False) for x, y, q, c in zip(r.uniform(0, W, 60), r.uniform(0, 40, 60), r.choice([.7, 1.1], 60), r.choice([CY, MG, YL, 'ffffff'], 60))]; river(s, 60, 84, 1.0); [s.fill(s.rect(x + q, 62 + i * 3.4, x + 14 + q, 63.2 + i * 3.4), hexc(c), .55, lit=False) for i, x in enumerate((196, 200, 190, 203, 195, 199)) for q, c in ((-6, CY), (6, MG), (0, 'ffffff'))]
    [fboat(s, x, y, k, d, seed=int(x), hull=h) for x, y, k, d, h in ((62, 79, 1.05, 1, '2f6a9a'), (134, 72, .75, 1, 'c84a3c'), (286, 73, .8, -1, '3c7a68'), (352, 80, 1.1, -1, '8a4a6a'))]; poly_(s, [(0, 87), (W, 85), (W, H), (0, H)], '3a3260'); s.fill((s.Y > 86) & (s.noise(26, 4, 2, seed=9043) > .56), hexc('544a80')); s.fill(ell(s, 205, 98, 11, 3), hexc('4a3a3a')); s.glowfill(ell(s, 205, 95, 7, 5), hexc('ff9a48'), .8); s.lamps.append((205, 92, 90, hexc('ffa860'), .5)); crowd(s, [(168, 101, 5.4), (184, 100, 5.2), (228, 100, 5.2), (244, 101, 5.4)], seed=9044); return s
@scene
def sv_nowall():
    """벽이 물러난 한강: 처음으로 안 가려진 흰 탑, 텅 빈 물가에 홀로 선 먹색 제복"""
    s = seoul28('cd', 9051, 52, tx=250, tw=22); river(s, 56, 80, .8); [s.fill(s.rect(x + q, 58 + i * 3.4, x + 20 + q, 59 + i * 3.4), hexc(c), .6, lit=False) for i, x in enumerate((238, 243, 232, 246, 238, 242)) for q, c in ((-8, CY), (8, MG), (0, 'ffffff'))]
    poly_(s, [(0, 78), (W, 74), (W, H), (0, H)], 'd4d0c8'); s.fill((s.Y > 75) & (s.noise(30, 4, 2, seed=9052) > .55), hexc('eceeea')); m = s.poly([(0, 86), (W, 81), (W, 87), (0, 93)]); s.fill(m, hexc('a8a8ac')); s.fill(m & (s.X.astype(int) % 24 < 2), hexc('7c7c84')); s.fill(m & (s.noise(14, 3, 2, seed=9053) > .6), hexc('c8c8cc'))
    [poly_(s, [(x, 90), (x + 9, 88), (x + 11, 91), (x + 2, 94)], c) for x, c in ((60, 'b8c4d4'), (142, '8c9cb4'), (214, 'b8c4d4'), (330, '8c9cb4'))]; seo(s, 120, 101, 8.2); tae(s, 316, 102, 7.4); han(s, 350, 102, 7.7); [gull(s, x, y, 1.2) for x, y in ((180, 26), (200, 34), (330, 30), (350, 22))]; reg(s, 398, 12); return s
@scene
def sv_desk5():
    """상황실 벽의 화면 다섯: 항구, 푸른 강, 눈 광장, 하얀 해, 말뚝 들판. 모두 웃는 얼굴이다"""
    s = Scene('cn', 9061); s.t = dict(s.t, amb=.80, ambc=(1.0, 1.0, 1.03)); s.fill(ONE(), hexc('565a84')); bar_(s, 0, 0, W, 5, '2c2c50'); s.lamps.append((205, 30, 230, hexc('fff0dc'), .3))
    SC = (('시드니', '4cc8b8', '1c5c78'), ('상하이', '4a9ce8', '1c3868'), ('모스크바', 'c8d4e8', '3c4868'), ('카이로', 'f0c84c', '9c6838'), ('콩고', 'f4f0e4', '3c6c4c'))
    for i, (n, c, d) in enumerate(SC):
        x = 9 + i * 80; bar_(s, x, 3, x + 73, 52, '1a1a34'); m = s.rect(x + 3, 14, x + 70, 49); s.fill(m, s.vgrad([(14, hexc(d)), (46, hexc(c) * .8)]), lit=False); [s.fill(s.poly([(x + 50 + q, 46), (x + 52 + q, 14), (x + 57 + q, 14), (x + 59 + q, 46)]) & m, hexc(k), a, lit=False) for q, k, a in ((-3, CY, .5), (3, MG, .5), (0, c, 1))]; s.fill(m & (s.Y > 40), hexc(d) * .7, lit=False)
        who = ({'hair': 'c84a3c', 'coat': 'f4f0e4'}, {'hair': '6a6a70', 'coat': '20222c'}, {'hair': 'b8ac94', 'coat': '1e2028'}, {'hair': 'e8c860', 'coat': 'f4f0e4'}, {'hair': '2a2024', 'coat': '8a8a90'})[i]; fig(s, x + 24, 63, 4.4, legs='24283a', skin='e8c4a4', **who); bar_(s, x, 49, x + 73, 52, '1a1a34'); bar_(s, x + 8, 52, x + 40, 70, '565a84'); ktext(s, n, x + 4, 3.6, .66, 'fff4dc', .5); s.fill(s.disc(x + 66, 8.6, 2), hexc('ff5a4a' if i in (0, 3) else '6cd48c'), lit=False); s.lamps.append((x + 36, 30, 44, hexc(c), .35))
    s.fill(s.rect(0, 80, W, H), hexc('3a3c64')); bar_(s, 60, 78, 350, 84, 'a8906c'); bar_(s, 66, 84, 344, 99, '6a563c'); [phone28(s, x, 78, .8, c) for x, c in ((104, 'd83c34'), (146, 'e8b040'), (266, '3c5c98'), (308, '6cb498'))]; note28(s, 176, 73, 16, 6); note28(s, 214, 74, 14, 5); fig(s, 20, 101, 5.4, **YUNS); tae(s, 192, 102, 5.0); han(s, 220, 102, 5.2); hs(s, 386, 101, 5.2); return s
@scene
def sv_fold():
    """종로 사거리: 길 한복판에 분필로 그린 네모, 그 안의 다른 하늘, 하품하는 사람"""
    s = jongno('cd', 9071, 66); dots(s, s.Y < 40, MG, 5, .7, 0, 40, True, .3); grid(s, 58, 17, .45, 'e87898'); ptower(s, 205, 10, 14, 62, 4); slab28(s, 205, 5, 84, 7); bar_(s, 0, 70, W, 71, 'b8bcc4'); [bar_(s, x, 76, x + 22, 78, 'f4e8a8') for x in range(6, W, 46)]; m = s.poly([(150, 74), (262, 74), (290, 97), (122, 97)]); s.fill(m, s.vgrad([(74, hexc('1c5c88')), (97, hexc('4cc8b8'))]), lit=False); s.fill(m & (s.noise(20, 3, 2, seed=9072) > .55), hexc('a8f0e4'), .7, lit=False); line_(s, [(150, 74), (262, 74), (290, 97), (122, 97), (150, 74)], 2, 'ffffff', 1, False)
    for a, b in (((206, 74), (206, 97)),): s.fill(s.line([a, b], 1), hexc('ffffff'), .35, lit=False)
    s.lamps.append((206, 86, 90, hexc('70e0d0'), .4)); poly_(s, [(214, 84), (222, 80), (224, 92), (216, 94)], 'd8a060', 1, False); lin(s, 102, 101, 7.8); tae(s, 306, 102, 7.4); han(s, 340, 102, 7.7); [s.fill(ell(s, x, y, 2.2, 1), hexc(c)) for x, y, c in ((112, 98, 'ffffff'), (118, 99, CY), (124, 99, MG))]; crowd(s, [(20, 84, 4.6), (34, 85, 4.6), (384, 84, 4.6), (398, 86, 4.6)], seed=9073); return s
@scene
def sv_phone():
    """흑철방 벽의 전화기: 수화기 하나에 머리 둘, 모루 위의 붉은 쐐기"""
    s = forge27(9081, .76, 330, True, False); bar_(s, 184, 20, 220, 64, '2a2422'); bar_(s, 187, 23, 217, 61, '3c3230'); s.fill(s.disc(202, 46, 10), hexc('d8c8a0')); s.fill(s.disc(202, 46, 3.4), hexc('3c3230')); [s.fill(s.disc(202 + 7 * np.cos(a), 46 + 7 * np.sin(a), 1.3), hexc('3c3230')) for a in np.linspace(.6, 5.6, 9)]; [s.glowfill(s.disc(x, 27, 2.6), hexc('e8b040'), .3) for x in (195, 209)]; line_(s, [(202, 64), (200, 74), (178, 78), (164, 62)], 1, 'e8e0d0'); s.lamps.append((202, 40, 100, hexc('ffe0a8'), .6))
    tae(s, 146, 102, 8.2); han(s, 240, 102, 8.5); line_(s, [(158, 44), (166, 32)], 4, '1a1614'); line_(s, [(214, 36), (226, 46)], 4, '20222c'); anvil(s, 66, 99, 1.4); poly_(s, [(56, 75), (80, 74), (80, 64), (56, 73)], 'ff7a3a', 1, False); s.lamps.append((70, 70, 70, hexc('ff8a48'), .6)); goc(s, 28, 101, 7.4); [note28(s, x, y, 13, 9, 'f4ecd4', 2, q) for x, y, q in ((262, 18, 1), (280, 26, -1), (264, 34, 0))]; hs(s, 382, 101, 7.0); return s
@scene
def sv_yacht():
    """뉴욕 탑의 바깥 계단: 눈 위에 혼자 앉은 은테 안경, 금빛 벽, 발밑의 배 한 척"""
    s = Scene('cn', 9091); s.sky(horizon=70, cloud_y=(4, 40)); dots(s, s.Y < 30, MG, 5, .7, 0, 30, True, .3); s.skyline(72, 44, 9092, .45, 'b1', .05, wins=140); s.fill(s.rect(0, 72, 180, 88), hexc('1c1c50')); [s.fill(s.rect(x, 74 + (x * 7) % 12, x + 12, 75 + (x * 7) % 12), hexc('6c74c0'), .6) for x in range(4, 170, 17)]
    poly_(s, [(38, 80), (92, 80), (86, 87), (46, 87)], 'fbfbff'); poly_(s, [(50, 80), (82, 80), (78, 74), (54, 74)], 'd8dcf0'); line_(s, [(66, 74), (66, 52)], 1, 'fbfbff'); poly_(s, [(67, 53), (84, 73), (67, 73)], 'f4f4ff', .9); [s.glowfill(s.rect(x, 82, x + 3, 84), hexc('ffd890'), .7) for x in (52, 60, 68, 76)]
    m = s.poly([(214, -4), (W, -4), (W, H), (196, H)]); s.fill(m, hexc('e0a838')); s.fill(m & (s.X.astype(int) % 26 < 2), hexc('b88028')); s.fill(m & (s.Y.astype(int) % 15 == 0), hexc('f4cc68')); s.fill(m & (s.noise(16, 12, 2, seed=9093) > .62), hexc('f0bc50'), .7); [s.fill(s.poly([(214 + q, -4), (217 + q, -4), (199 + q, H), (196 + q, H)]), hexc(c), .7, lit=False) for q, c in ((-4, CY), (3, MG))]; s.lamps.append((300, 30, 190, hexc('ffd880'), .5))
    for i in range(7): x = 186 + i * 32; y = 96 - i * 11; bar_(s, x, y, W, y + 6, '8a6a3a'); bar_(s, x - 2, y - 2, x + 40, y + .6, 'f8fbff'); bar_(s, x, y + 5, W, y + 11, 'b88830')
    line_(s, [(180, 74), (376, 6)], 2, '4a3a28'); [line_(s, [(186 + i * 32, 94 - i * 11), (186 + i * 32, 71 - i * 11)], 1, '4a3a28') for i in range(6)]; fig(s, 268, 72, 7.0, **NOR); bar_(s, 260, 13, 276, 15, 'f0f4f8'); [s.glowfill(s.disc(268, y, 1.1), hexc('d8f0ff'), .8) for y in (32, 38, 44)]; line_(s, [(276, 26), (280, 16)], 3, '34384c'); bar_(s, 278, 6, 284, 17, '14161f'); fallsnow(s, 110, 9094); return s
@scene
def sv_nydoor():
    """뉴욕의 꼭대기: 하얀 종이 문 앞에 무릎을 댄 사람, 뒤에서 서류를 든 사람과 하얀 외투"""
    s = Scene('cn', 9101); s.t = dict(s.t, amb=.80, ambc=(1.03, 1.0, .97)); s.fill(ONE(), hexc('a87c34')); s.fill(ONE() & (s.X.astype(int) % 30 < 2), hexc('80581f')); s.fill(ONE() & (s.noise(24, 14, 2, seed=9102) > .6), hexc('b88a40'), .8); [bar_(s, x, 0, x + 14, 80, 'd8a848') or bar_(s, x + 10, 0, x + 14, 80, 'a87c2c') for x in (20, 92, 304, 376)]; s.fill(s.rect(0, 80, W, H), hexc('7c5c34')); s.fill(s.rect(0, 80, W, H) & ((s.X.astype(int) + s.Y.astype(int) * 2) % 34 < 2), hexc('9a7844')); pdoor(s, 205, 82, 78, 74, seed=9103, glow=.5); [s.fill(s.poly([(166, 82), (244, 82), (264, H), (146, H)]), hexc('fff4dc'), .2, lit=False)]
    qflag(s, 176, 18, 26, 16, 1, 9104, .5, None, 4, 3); fig(s, 186, 100, 6.6, **NOR); s.fill(s.rect(172, 88, 200, H), hexc('8a6838')); line_(s, [(178, 90), (196, 92)], 6, '24283a'); bar_(s, 178, 42, 194, 44, 'f0f4f8'); line_(s, [(196, 60), (206, 56)], 3, '34384c'); ver(s, 286, 101, 7.4); note28(s, 292, 54, 14, 18, n=6); fig(s, 344, 101, 7.8, **BRA); fig(s, 60, 101, 7.2, hair='6a4a34', coat='4a6a8c', legs='2a3044', skin='ecc8a8'); [star5(s, x, y, 2.4, 'fff0c0', .6) for x, y in ((150, 12), (262, 14), (270, 30))]; return s
@scene
def sv_desk():
    """접이식 탁자 위의 증거: 봉투, 유리 단추, 계약서 두 장, 손전등 불빛"""
    s = Scene('cn', 9111); s.t = dict(s.t, amb=.72); s.fill(ONE(), hexc('4c4470')); s.fill(ONE() & (s.X.astype(int) % 40 < 2), hexc('3c3660')); bar_(s, 0, 0, W, 4, '2c2850'); glass_wall(s, 14, 8, 120, 58, 3, None, 46, 9112, '6a6a94', True); s.fill(s.rect(0, 74, W, H), hexc('3a3460'))
    poly_(s, [(96, 62), (330, 62), (372, 92), (54, 92)], 'd8ccb0'); bar_(s, 54, 92, 372, 96, 'a08c68'); [bar_(s, x, 96, x + 4, H, '7c7c88') for x in (80, 340)]; s.lamps.append((212, 50, 170, hexc('ffecc0'), .75)); line_(s, [(212, 0), (212, 18)], 1, '1c1a34'); poly_(s, [(196, 28), (228, 28), (219, 17), (205, 17)], '3c5c98'); s.glowfill(ell(s, 212, 29, 14, 2), hexc('fff4c8'), 1.0)
    [(poly_(s, [(x, y), (x + 46, y), (x + 50, y + 19), (x - 5, y + 19)], 'fffdf4', 1, False), [line_(s, [(x + 5 - i * .6, y + 4 + i * 3), (x + 38 + (i * 7) % 6, y + 4 + i * 3)], 1, '6a7490', .9, False) for i in range(4)], line_(s, [(x + 26, y + 16), (x + 42, y + 15)], 1, MG, 1, False)) for x, y in ((120, 67), (252, 67))]; poly_(s, [(184, 68), (222, 66), (226, 82), (186, 84)], 'f4f0ff', 1, False); line_(s, [(184, 68), (205, 77), (222, 66)], 1, 'b8b0d0', 1, False); s.glowfill(s.disc(238, 82, 3.4), hexc('a8ecff'), .8); s.fill(s.disc(238, 82, 1.2), hexc('3c6c98'), lit=False); [s.fill(s.disc(x, y, 1.8), hexc('e8c050')) for x, y in ((316, 72), (321, 75))]; bar_(s, 98, 84, 112, 88, '2c2c3c'); poly_(s, [(112, 82), (150, 76), (150, 92), (112, 89)], 'fff0b0', .25, False); ver(s, 34, 101, 8.0); han(s, 390, 101, 8.2); return s
@scene
def sv_413():
    """규정집 413쪽: 빈칸 하나와 뚜껑 열린 만년필, 마르지 않은 도장 세 개"""
    s = Scene('cn', 9121); s.t = dict(s.t, amb=.86, ambc=(1.03, 1.0, .96)); s.fill(ONE(), hexc('6a4c3c')); s.fill(ONE() & (s.noise(60, 3, 2, seed=9122) > .55), hexc('7c5a46')); s.fill(ell(s, 205, 58, 190, 46), hexc('00000a'), .25)
    poly_(s, [(40, 8), (203, 12), (203, 98), (26, 96)], 'e8dcc0', 1, False); poly_(s, [(207, 12), (370, 8), (384, 96), (207, 98)], 'fbf4e2', 1, False); s.fill(s.poly([(190, 12), (205, 14), (205, 98), (188, 98)]), hexc('b8a888'), .6, lit=False); s.fill(s.poly([(205, 14), (222, 12), (224, 98), (205, 98)]), hexc('d8ccb0'), .7, lit=False)
    [line_(s, [(52 - i * 1.4, 22 + i * 7), (180 + (i * 11) % 9, 24 + i * 7)], 1, '7a7488', .8, False) for i in range(10)]; ktext(s, '413', 300, 10, 1.0, '2c2850'); line_(s, [(226, 26), (366, 24)], 1, '2c2850', 1, False); [line_(s, [(230, 34 + i * 6), (350 - (i * 23) % 40, 33 + i * 6)], 1, '7a7488', .8, False) for i in range(3)]; bar_(s, 232, 54, 366, 72, 'ffffff', 1, False); line_(s, [(232, 54), (366, 54), (366, 72), (232, 72), (232, 54)], 1, MG, 1, False); [(s.fill(np.abs(np.hypot(s.X - x, s.Y - 84) - 7) < 1.2, hexc('d83c34'), .9, lit=False), bar_(s, x - 3, 82, x + 3, 86, 'd83c34', .8, False)) for x in (262, 286, 310)]
    line_(s, [(300, 70), (344, 44)], 5, '20203a'); line_(s, [(290, 76), (302, 69)], 3, 'e8c050'); line_(s, [(286, 78), (291, 75)], 1, '20203a'); line_(s, [(322, 57), (326, 55)], 5, 'e8c050'); [s.fill(s.poly([(368, 20 + i * 12), (392, 18 + i * 12), (392, 27 + i * 12), (369, 28 + i * 12)]), hexc(c), lit=False) for i, c in enumerate((CY, MG, YL))]; s.lamps.append((290, 50, 190, hexc('fff0cc'), .4)); return s
# ================================================================ 배로 이은 다리
@scene
def sv_boats():
    """밤섬 모래톱 두 개 사이로 뱃머리를 나란히 한 어선 17척, 갈매기와 헛그림자"""
    s = seoul28('cd', 9201, 46, tx=332, tw=15); s.fill(s.rect(0, 48, W, H), s.vgrad([(48, hexc('5cb0cc')), (102, hexc('2c7ca4'))]), lit=False); r = rnd(9202); [s.fill(s.rect(x, y, x + l, y + 1), hexc('d8f4f8'), .55, lit=False) for x, y, l in zip(r.uniform(0, W, 80), r.uniform(52, 100, 80), r.uniform(4, 14, 80))]
    [(s.fill(ell(s, x, y, a, b), hexc('d8c49c')), s.fill(ell(s, x - 6, y - 2, a * .8, b * .6), hexc('ecdcb8')), [line_(s, [(x + q, y - 2), (x + q + 2, y - 12 - (q * 7) % 5)], 1, '8a9a5c') for q in range(-int(a * .6), int(a * .6), 7)]) for x, y, a, b in ((20, 64, 56, 7), (382, 72, 48, 7))]
    for i in range(11): x = 82 + i * 25; y = 66 + np.sin(i * .9) * 1.5; fboat(s, x, y, .74, 1 if i % 2 else -1, hull=('2f6a9a', 'c84a3c', '3c7a68', '8a4a6a', 'e0a040')[i % 5], lamps=False, seed=i, people=1 if i % 3 == 0 else 0)
    for i in range(6): x = 46 + i * 62; y = 90 + np.sin(i * 1.3) * 2; fboat(s, x, y, 1.35, 1, hull=('c84a3c', '2f6a9a', 'e0a040', '3c7a68', '8a4a6a', '2f6a9a')[i], lamps=False, seed=20 + i, people=2 if i in (1, 4) else 1, name=False)
    [gull(s, x, y, 1.2) for x, y in ((120, 22), (142, 30), (220, 20), (60, 34))]; reg(s, 12, 12); return s
@scene
def sv_bridge():
    """배다리의 저녁: 널빤지 길, 솥 셋, 랜턴 줄, 어깨를 붙이고 앉은 사람들"""
    s = seoul28('ce', 9211, 46, 50, tx=205, tw=17); river(s, 48, 74, .8); [fboat(s, x, 64, .8, 1 if i % 2 else -1, hull=('2f6a9a', 'c84a3c', '3c7a68', '8a4a6a')[i % 4], seed=i) for i, x in enumerate((28, 74, 120, 290, 336, 382))]
    poly_(s, [(0, 74), (W, 74), (W, H), (0, H)], 'a87850'); [bar_(s, 0, y, W, y + 1, '80583c') for y in (80, 87, 95)]; s.fill((s.Y > 74) & ((s.X + np.floor(s.Y / 7) * 23).astype(int) % 60 < 1.5), hexc('80583c')); bar_(s, 0, 74, W, 75.4, 'd0a070')
    line_(s, [(0, 30), (70, 40), (140, 33), (205, 41), (270, 33), (340, 40), (W, 30)], 1, '3a2440'); [lantern28(s, x, y, .95, ('ffb860', 'ff8ab0', 'ffe080')[i % 3], .3) for i, (x, y) in enumerate(((34, 40), (70, 45), (106, 42), (140, 38), (172, 42), (238, 42), (270, 38), (304, 42), (340, 45), (374, 41)))]
    for x in (118, 205, 292): s.fill(ell(s, x, 90, 15, 8), hexc('3a3a40')); s.fill(ell(s, x, 84, 15, 3.2), hexc('5a5a62')); s.fill(ell(s, x, 84, 12, 2.2), hexc('e8b870')); s.glowfill(ell(s, x, 98, 10, 2), hexc('ff8a3a'), .8); steam_(s, x, 78, 6, .5)
    hgs(s, 146, 100, 6.8, arm='up'); tae(s, 236, 101, 7.0); han(s, 262, 101, 7.3); hs(s, 324, 100, 6.4); yuan(s, 350, 100, 6.4, spear=False); goc(s, 90, 100, 6.6); baek(s, 56, 101, 6.6); crowd(s, [(12, 99, 5.8), (28, 100, 5.8), (380, 99, 5.8), (398, 100, 5.8)], seed=9212); return s
# ================================================================ 문 앞
@scene
def sv_door():
    """72층 계단의 끝: 하얀 종이 문, 문틈의 별무늬 깃발, 세 가지 색으로 겹쳐 찍힌 사람들"""
    s = Scene('cn', 9221); s.t = dict(s.t, amb=.82); s.fill(ONE(), s.vgrad([(0, hexc('4c4488')), (H, hexc('2c2654'))]), lit=True); dots(s, ONE(), MG, 6, .8, 0, H, True, .4); dots(s, ONE(), CY, 6, .7, 0, H, False, .35)
    for i in range(6): y = 72 + i * 6; w = 96 + i * 22; bar_(s, 205 - w, y, 205 + w, y + 6.5, ('d8d4e8', 'c0bcd8', 'a8a4c8', '948fb8', '807ca8', '6c6898')[i]); bar_(s, 205 - w, y, 205 + w, y + 1.4, 'f8f6ff'); [s.fill(s.rect(205 + q * w - 2, y, 205 + q * w + 2, y + 6.5), hexc(c), .7, lit=False) for q, c in ((-1, CY), (1, MG))]
    m = pdoor(s, 205, 73, 104, 70, seed=9222, glow=.6); s.fill(s.rect(203.6, 3, 206.4, 73), hexc('fff8d8'), lit=False); r = rnd(9223)
    def st(m, t, v): s.fill(m & (np.hypot((t * 34) % 11 - 5.5, (v * 22) % 11 - 5.5) < 2), hexc('ffe070'), lit=False)
    flag28(s, 207, 14, 30, 20, '2c3c8c', st, 0, 1.4); ghosts(s, ((66, 88), (92, 80), (318, 80), (346, 88), (44, 98), (372, 98)), 6.4); ghosts(s, ((72, 88), (324, 80), (50, 98)), 6.4); tae(s, 168, 102, 7.4); han(s, 242, 102, 7.7); hs(s, 132, 102, 6.6); yuan(s, 280, 102, 6.6); s.mis = (s.X < 120) | (s.X > 292); return s
# ================================================================ 다섯 도시
@scene
def sv_syd():
    """시드니 꼭대기: 청록 문에 등을 댄 붉은 갈기, 발밑까지 올라온 파도, 규칙집을 우산으로 쓴 사람"""
    s = Scene('cn', 9231); s.t = dict(s.t, amb=.84); s.sky(horizon=60, cloud_y=(4, 34)); dots(s, s.Y < 40, CY, 5, .8, 0, 40, True, .4); s.sea(56); bar_(s, 0, 80, W, H, '3c8c88'); s.fill((s.Y > 80) & ((s.X.astype(int) % 36 < 1.5) | (s.Y.astype(int) % 11 == 0)), hexc('2c6c70')); pdoor(s, 168, 84, 82, 78, seed=9232, glow=.08); [s.fill(s.rect(a, 2, a + 4, 84), hexc('4cc8b8'), lit=False) for a in (120, 212)]
    for q, c, a in ((-3, CY, .7), (3, MG, .5), (0, 'f0fbff', 1)): poly_(s, [(262 + q, 84), (286 + q, 60), (312 + q, 30), (344 + q, 14), (378 + q, 18), (396 + q, 34), (380 + q, 30), (366 + q, 38), (372 + q, 58), (W + 4, 72), (W + 4, 92)], c, a, False)
    poly_(s, [(276, 84), (296, 62), (318, 38), (344, 22), (366, 26), (356, 40), (364, 62), (W, 78), (W, 92)], '2c90b0', 1, False); [line_(s, [(292 + i * 12, 82), (312 + i * 11, 56), (330 + i * 7, 34)], 1, '8ce0ec', .9, False) for i in range(4)]; s.fill((s.Y > 82) & (s.X > 230) & (s.noise(14, 3, 2, seed=9233) > .5), hexc('e0f8fc'), .8, lit=False); r = rnd(9234); [s.fill(s.disc(x, y, q), hexc('f0fbff'), lit=False) for x, y, q in zip(r.uniform(230, W, 40), r.uniform(8, 80, 40), r.choice([.8, 1.3], 40))]
    asl(s, 168, 100, 7.4); oliv(s, 72, 101, 7.4); poly_(s, [(56, 22), (90, 18), (92, 26), (58, 30)], '2c5c50', 1, False); poly_(s, [(57, 28), (91, 24), (92, 26), (58, 30)], 'fbf4e2', 1, False); line_(s, [(78, 44), (76, 30)], 3, '24504a'); [bar_(s, x, 88, x + 22, 91, 'd86a3a') for x in (18,)]; s.lamps.append((300, 60, 130, hexc('a8f0f4'), .25)); return s
@scene
def sv_sha():
    """상하이 꼭대기: 푸른 문에 감긴 사슬, 소매를 걷은 진무극과 등을 민 제복들"""
    s = Scene('cn', 9241); s.t = dict(s.t, amb=.82); s.fill(ONE(), s.vgrad([(0, hexc('1c4c9c')), (H, hexc('143468'))])); dots(s, ONE(), CY, 6, .8, 0, H, True, .3); [bar_(s, x, 0, x + 12, 82, '2c6cc0') or bar_(s, x + 8, 0, x + 12, 82, '1c4c94') for x in (14, 74, 320, 382)]; [s.fill(s.rect(x - 3, 20 + i * 18, x + 15, 22 + i * 18), hexc('d8a840')) for x in (14, 74, 320, 382) for i in range(3)]; s.fill(s.rect(0, 82, W, H), hexc('24508c')); s.fill(s.rect(0, 82, W, H) & (s.X.astype(int) % 44 < 1.5), hexc('1c3c70')); bar_(s, 0, 82, W, 83.4, '5c9ce0')
    pdoor(s, 205, 84, 96, 80, seed=9242); [s.fill(s.rect(a, 2, a + 5, 84), hexc('4a9ce8'), lit=False) for a in (150, 255)]
    for (x0, y0, x1, y1) in ((96, 14, 314, 66), (96, 62, 314, 18)):
        n = 30
        for i in range(n): t = i / (n - 1); x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + np.sin(t * np.pi) * 7; (s.fill(ell(s, x, y, 4.2, 2.6) & ~ell(s, x, y, 2.2, 1.1), hexc('4c5468')) if i % 2 else bar_(s, x - 3, y - .9, x + 3, y + .9, '8c94a8'))
    jin(s, 142, 101, 8.4); line_(s, [(152, 48), (166, 40)], 4, 'e6c6ac'); [fig(s, x, y, 7.0, hair='1c1a20', coat='283c64', legs='1a2440', skin='e8c4a4') for x, y in ((262, 100), (292, 101), (322, 101))]; [bar_(s, x - 6, y - 46, x + 6, y - 44, 'd8a840') for x, y in ((262, 100), (292, 101), (322, 101))]; note28(s, 96, 92, 16, 6, n=1); s.lamps.append((205, 40, 170, hexc('d0e8ff'), .35)); return s
@scene
def sv_mos():
    """모스크바 꼭대기: 안에서 잠근 문, 빗장 80개의 자리, 난로와 빵, 가죽 외투와 잿빛 셔츠"""
    s = Scene('cn', 9251); s.t = dict(s.t, amb=.82, ambc=(1.0, 1.0, 1.02)); s.fill(ONE(), hexc('6c7488')); [bar_(s, x, 0, x + 1.6, 82, '565e74') for x in range(0, W, 34)]; [bar_(s, 0, y, W, y + 1.4, '565e74') for y in (20, 46, 70)]; [s.fill(s.disc(x + 5, y + 5, 1), hexc('8c94a8')) for x in range(0, W, 34) for y in (0, 22, 48)]; s.fill(s.rect(0, 82, W, H), hexc('4c5468')); s.fill(s.rect(0, 82, W, H) & (s.noise(26, 3, 2, seed=9252) > .58), hexc('5c647a'))
    pdoor(s, 235, 84, 84, 78, seed=9253); [(bar_(s, 184, y, 286, y + 4.4, '8a6240'), bar_(s, 184, y, 286, y + 1.2, 'b08858'), bar_(s, 186, y - 2, 191, y + 7, '3a3e4c'), bar_(s, 279, y - 2, 284, y + 7, '3a3e4c')) for y in (16, 34, 52, 68)]
    bar_(s, 46, 52, 92, 90, '3a3a44'); bar_(s, 46, 50, 92, 53, '5a5a66'); s.glowfill(s.rect(56, 64, 82, 80), hexc('ff9a48'), 1.0); [bar_(s, x, 62, x + 1.6, 82, '2a2a34') for x in (62, 69, 76)]; bar_(s, 64, 0, 74, 50, '2e2e38'); [s.fill(ell(s, x, 48, 6, 3), hexc('b8743c')) for x in (56, 70, 83)]; s.lamps.append((70, 70, 150, hexc('ffa860'), .75)); steam_(s, 70, 44, 5, .4)
    ste(s, 316, 101, 8.2); ivan(s, 178, 101, 7.6); fig(s, 24, 101, 7.0, hair='6a5a4c', coat='f4f0e8', legs='4a4a5c', skin='e8c4a4'); [line_(s, [(352 + (i % 10) * 4, 22 + (i // 10) * 11), (352 + (i % 10) * 4, 29 + (i // 10) * 11)], 1, 'e8ecf8', .9, False) for i in range(40)]; [line_(s, [(350 + i * 20, 30 + j * 11), (370 + i * 20, 21 + j * 11)], 1, 'e8ecf8', .7, False) for i in range(2) for j in range(4)]; return s
@scene
def sv_cai():
    """카이로: 하얀 해 밑의 광장, 물동이를 이고 줄 선 300명, 양산 둘과 하얀 외투"""
    s = Scene('cm', 9261); s.t = dict(s.t, amb=.98, sky=[(0, 'f8c860'), (36, 'fce0a0'), (66, 'fff4d8'), (90, 'fff8e8')], b1='e0b880', b2='c89860'); s.sky(horizon=56, cloud_y=(6, 20)); dots(s, s.Y < 40, MG, 5, .8, 0, 40, True, .4); [s.glowfill(s.disc(108 + q, 22, 13), hexc(c), .8) for q, c in ((-3, CY), (3, MG))]; s.glowfill(s.disc(108, 22, 12.4), hexc('ffffff'), 1.0); cairo(s, 60, 9262, .4, .8, 0, col='b1'); ptower(s, 300, 15, 14, 62, 6); slab28(s, 300, 5, 110, 8)
    bar_(s, 0, 60, W, H, 'ecd0a0'); s.fill((s.Y > 60) & (s.noise(34, 4, 2, seed=9263) > .56), hexc('f8e4c0')); r = rnd(9264)
    for j, (y, k) in enumerate(((68, 2.4), (75, 3.0), (84, 3.8))):
        for x in np.arange(6 + j * 5, W, 11 + j * 3):
            if j == 2 and 120 < x < 330: continue
            c = ('f4f0e4', '4a8a98', 'c86a4a', 'e0a83c', '6a5a7c', '5c8c5c')[int(r.integers(6))]; fig(s, x, y, k, hair=('2a2024', 'f4f0e4', '5a3a2c')[int(r.integers(3))], coat=c, legs=c, skin='b88058'); s.fill(ell(s, x, y - 11.2 * k, 1.7 * k, 1.3 * k), hexc('b86a3c'))
    mesha(s, 206, 101, 7.8, bottle=True); eri(s, 268, 101, 7.8, 'open'); s.fill(ell(s, 160, 94, 12, 8), hexc('b86a3c')); bar_(s, 154, 82, 166, 88, 'b86a3c'); s.fill(ell(s, 160, 82, 7, 2), hexc('5cb8d8'), lit=False); s.fill(ell(s, 140, 98, 9, 6), hexc('c87c48')); s.fill(ell(s, 140, 92, 5, 1.6), hexc('5cb8d8'), lit=False); [dove(s, x, y, 1.0) for x, y in ((180, 18), (196, 26))] if False else None; return s
@scene
def sv_con():
    """콩고 들판의 끝: 말뚝 206개의 줄, 하나 빈 자리에 등을 댄 사람들, 등받이가 된 염소"""
    s = Scene('cd', 9271); s.t = dict(s.t, sky=[(0, '58b8c8'), (36, 'a8dcc8'), (66, 'e8ecc0'), (90, 'f8f0c8')], b1='78a888', b2='4c8460', b3='2c5840'); s.sky(horizon=54, cloud_y=(6, 30)); dots(s, s.Y < 36, YL, 5, .9, 0, 36, True, .5); [s.fill(ell(s, x, 56, w, h) & (s.Y < 58), s.C('b1')) for x, w, h in ((30, 60, 12), (120, 70, 9), (300, 80, 11), (390, 50, 14))]; ptower(s, 118, 15, 14, 58, 6); slab28(s, 118, 5, 110, 8); r = rnd(9272); [s.fill(s.disc(x, 58 - q * .4, q), s.C('b2')) for x, q in zip(range(-4, W + 6, 13), r.uniform(5, 11, 40))]
    bar_(s, 0, 60, W, H, 'c89a5c'); s.fill((s.Y > 60) & (s.noise(30, 4, 2, seed=9273) > .54), hexc('dcb478')); s.fill((s.Y > 60) & (s.noise(8, 6, 2, seed=9274) > .70), hexc('7a9c54'))
    for i in range(34):
        t = i / 33; x = 6 + t * 398; y = 72 - np.sin(t * np.pi) * 5; h = 20
        if 16 <= i <= 19: continue
        bar_(s, x - 1.8, y - h, x + 1.8, y, 'f4f0e4'); s.fill(s.rect(x + .5, y - h, x + 1.8, y), hexc('c8bca4')); poly_(s, [(x - 1.8, y - h), (x, y - h - 4), (x + 1.8, y - h)], 'f4f0e4')
    [line_(s, [(6, 60 + j), (106, 56 + j), (200, 54 + j)], 1, 'b88850', .9) or line_(s, [(236, 54 + j), (330, 57 + j), (404, 60 + j)], 1, 'b88850', .9) for j in (0, 8)]
    eze(s, 224, 100, 8.2); baek(s, 176, 101, 7.6); fig(s, 270, 101, 7.4, hair='c8c4c0', coat='8a7a5c', legs='4a4438', skin='7a5038'); fig(s, 312, 100, 6.8, hair='1c1a20', coat='d86a3a', legs='3a3a44', skin='8a5a40'); fig(s, 132, 100, 6.8, hair='1c1a20', coat='3c7a98', legs='3a3a44', skin='7a5038'); goat(s, 356, 100, 2.4, -1); goat(s, 92, 98, 1.8, 1, 'c89a70'); goat(s, 60, 100, 1.6, 1); return s
# ================================================================ 문이 들리는 때
@scene
def sv_nyhold():
    """벽에 분필로 그린 네모: 그 안에 문을 누르는 손과 은테 안경, 눈이 이쪽 바닥으로 떨어진다"""
    s = Scene('cn', 9281); s.t = dict(s.t, amb=.76); s.fill(ONE(), hexc('5c5490')); s.fill(ONE() & (((s.Y.astype(int) % 16) == 0) | ((s.X + np.floor(s.Y / 16) * 15).astype(int) % 30 < 1.4)), hexc('48407a')); dots(s, ONE(), MG, 6, .7, 0, H, True, .25); s.fill(s.rect(0, 84, W, H), hexc('443c70')); m = s.poly([(122, 10), (288, 7), (292, 78), (118, 80)]); s.fill(m, hexc('d8a040'), lit=False); s.fill(m & (s.X.astype(int) % 24 < 2), hexc('b07c2c'), lit=False); s.fill(m & (s.X > 214), hexc('fbf6ea'), lit=False); s.fill(m & (np.abs(s.X - 214) < 1.4), hexc('c8b890'), lit=False)
    k0 = s.rgb.copy(); lk = list(s.lamps); fig(s, 176, 106, 8.6, **NOR); bar_(s, 166, 33, 186, 35.6, 'f8fbff', 1, False); [s.glowfill(s.disc(176, y, 1.3), hexc('d8f0ff'), .9) for y in (54, 62, 70)]; line_(s, [(190, 54), (216, 44)], 6, '34384c'); s.fill(s.disc(218, 43, 3.6), hexc('ecd0b8')); line_(s, [(190, 62), (216, 62)], 6, '34384c'); s.fill(s.disc(218, 62, 3.6), hexc('ecd0b8')); s.rgb[:] = np.where(m[..., None], s.rgb, k0); s.emis[:] = np.where(m[..., None] if s.emis.ndim == 3 else m, s.emis, 0)
    line_(s, [(122, 10), (288, 7), (292, 78), (118, 80), (122, 10)], 2, 'ffffff', 1, False); r = rnd(9282); [s.fill(s.rect(x, y, x + 1.6, y + 1.6), hexc('ffffff'), .95, lit=False) for x, y in zip(r.uniform(124, 286, 60), r.uniform(12, 78, 60))]; [s.fill(s.rect(x, y, x + 1.8, y + 1.8), hexc('ffffff'), .95, lit=False) for x, y in zip(r.uniform(108, 300, 50), r.uniform(78, 98, 50))]; s.fill(ell(s, 205, 92, 70, 5), hexc('e8ecff'), .7); s.lamps.append((205, 44, 170, hexc('ffe0a0'), .6)); lin(s, 60, 101, 7.8); tae(s, 334, 102, 7.6); han(s, 370, 102, 7.9); return s
@scene
def sv_open():
    """일곱 문이 한꺼번에 들린다: 일곱 색의 틈에서 나온 빛이 하나로 겹쳐 하얘진다"""
    s = Scene('cn', 9291); s.t = dict(s.t, amb=.9); s.fill(ONE(), hexc('241c50')); dots(s, ONE(), MG, 6, .9, 0, H, False, .35); TC = ('4cc8b8', 'f8faff', '4a9ce8', 'c8d4e8', 'f0c84c', 'f4f0e4', 'f0a838'); cx, cy = 205, 118
    for i in range(7): x = 32 + i * 57.6; y = 60 - 20 * np.sin(np.pi * (i + .5) / 7); m = s.poly([(x - 12, y), (x + 12, y), (cx + 16, 92), (cx - 16, 92)]); s.rgb[:] = np.where(m[..., None], s.rgb * .35 + hexc(TC[i]) * .65, s.rgb); s.lit[m] = False
    d = np.hypot((s.X - cx) / 1.5, s.Y - 84); s.rgb += np.clip(1 - d / 48, 0, 1)[..., None] * hexc('fff8e8') * 1.0
    for i in range(7): x = 32 + i * 57.6; y = 60 - 20 * np.sin(np.pi * (i + .5) / 7); c = TC[i]; [poly_(s, [(x - 13 + q, y), (x - 13 + q, y - 32), (x + 13 + q, y - 32), (x + 13 + q, y)], k, .7, False) for q, k in ((-3, CY), (3, MG))]; bar_(s, x - 14, y - 34, x + 14, y + 1, c, 1, False); bar_(s, x - 11.6, y - 31, x + 11.6, y + 1, 'fffdf4', 1, False); poly_(s, [(x - 11.6, y - 7), (x + 11.6, y - 12), (x + 11.6, y + 1), (x - 11.6, y + 1)], c, 1, False); s.lamps.append((x, y - 8, 40, hexc(c), .5))
    [f(s, x, 102, k) for f, x, k in ((lambda *a: hs(*a), 150, 6.6), (lambda *a: tae(*a), 184, 7.2), (lambda *a: han(*a), 224, 7.5), (lambda *a: yuan(*a), 262, 6.6))]; return s
@scene
def sv_two():
    """문 안: 하얀 종이 길을 걷는 네 사람, 길 양옆으로 갈라지는 두 가지 불빛의 창"""
    s = Scene('cm', 9301); s.t = dict(s.t, amb=.96, sky=[(0, 'f4f0e0'), (50, 'fbf4e2'), (90, 'ffffff')]); s.fill(ONE(), s.vgrad([(0, hexc('b8b4d4')), (54, hexc('e4ccd0')), (56, hexc('f4f0ea')), (H, hexc('ffffff'))]), lit=False); dots(s, (s.X < 205) & (s.Y < 55), CY, 6, .8, 0, 60, True, .5); dots(s, (s.X >= 205) & (s.Y < 55), MG, 6, .8, 0, 60, True, .45); grid(s, 56, 17, .3, 'd8b0a8')
    m = s.poly([(196, 50), (214, 50), (300, H), (110, H)]); s.fill(m, hexc('ffffff'), lit=False); [line_(s, [(196 - i * 14.3, 50 + i * 8.6), (214 + i * 14.3, 50 + i * 8.6)], 1, 'd8d0c4', 1, False) for i in range(1, 6)]; line_(s, [(196, 50), (110, H)], 1, 'c8c0b4', 1, False); line_(s, [(214, 50), (300, H)], 1, 'c8c0b4', 1, False)
    for x, y, w, h, c, l in ((30, 82, 60, 36, 'c8a084', 'ffd070'), (96, 70, 44, 26, 'd8b498', 'ffd070'), (146, 60, 26, 16, 'e4ccb4', 'ffe0a0')): bar_(s, x - w / 2, y - h, x + w / 2, y, c); poly_(s, [(x - w * .58, y - h), (x, y - h - w * .30), (x + w * .58, y - h)], '7c5c50'); s.glowfill(s.rect(x - w * .22, y - h * .68, x + w * .16, y - h * .28), hexc(l), .7); s.lamps.append((x, y - h * .5, w * 1.2, hexc('ffd890'), .35)); steam_(s, x + w * .3, y - h - 6, 4, .4)
    for x, y, w, h, c in ((382, 82, 60, 36, '6c8c98'), (314, 70, 44, 26, '8ca8b0'), (264, 60, 26, 16, 'b0c4c8')): bar_(s, x - w / 2, y - h, x + w / 2, y, c); poly_(s, [(x - w * .58, y - h), (x - w * .3, y - h - w * .24), (x + w * .3, y - h - w * .24), (x + w * .58, y - h)], '3c5460'); s.glowfill(s.rect(x - w * .3, y - h * .74, x + w * .3, y - h * .3), hexc('ffb870'), .7); bar_(s, x + w * .28, y - h - w * .4, x + w * .4, y - h - w * .1, '5c6c74'); steam_(s, x + w * .34, y - h - w * .42, 4, .4); s.lamps.append((x, y - h * .5, w * 1.2, hexc('ffc080'), .35))
    hs(s, 142, 98, 5.8); person28(s, 184, 100, 6.4, TAE); person28(s, 224, 100, 6.7, HAN); yuan(s, 266, 98, 5.8); return s
def person28(s, x, y, k, w): fig(s, x, y, k, **w); s.fill(s.rect(x - 1.55 * k, y - 8.8 * k, x + 1.55 * k, y - 6.8 * k), hexc(w['hair']))

def finish28(s, path, ncolors=232):
    """불빛과 번짐을 다 입힌 뒤, 잉크 세 판을 조금씩 밀어 찍는다"""
    s.light(s.lamps, ambient=s.t['amb'], ambient_col=s.t['ambc']); s.bloom(7, .5, 2, .5); mis = getattr(s, 'mis', None)
    if mis is not None: a = s.rgb.copy(); s.rgb[..., 0] = np.where(mis, np.roll(a[..., 0], 2, 1), a[..., 0]); s.rgb[..., 2] = np.where(mis, np.roll(a[..., 2], -2, 1), a[..., 2])
    s.save(path, ncolors=ncolors)
if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(S28); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); finish28(S28[n](), os.path.join(out, n + ".png")); print("ok", n)
