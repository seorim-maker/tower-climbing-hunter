# 본 게임 4챕터 장소 그림. 사용: python3 tools/pixel/scenes_main4.py <폴더> [이름 …]
# 65층은 동화책 삽화 하나로 묶는다: 풀칠한 종이 하늘 + 나무판 집 + 도자기 인형. 저녁은 분홍·주황(tale), 밤은 남보라 종이에 노란 별(talen), 실내는 크림·나무빛(taleq)
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main3 import HANJ
from scenes_main2 import WHITE  # noqa: F401  (다른 막과 같은 흰빛)
import kit
S4 = {}
def scene(f): S4[f.__name__] = f; return f

kit.TH.update({
 'tale': dict(sky=[(0, 'e87a8c'), (28, 'f49a86'), (56, 'fbc48c'), (90, 'ffe8b8')], glow=(300, 40, 'fff0b0', .3), moon=None, stars=0,
              cloud=('f0a090', 'fff0d8'), haze='f8c8a0', amb=.98, ambc=(1.02, .99, .95), lamp='ffe09a', win='fff0a8', sea=('4a7ab0', '7aa8d0', 'e8f4ff'),
              b1='c8745a', b2='a85a58', b3='6a3a4a', ground='d8a870', wall='f0dcb4', wall2='d4b88a', floor='a8744a', ceil='c89a68', trim='b84a4a'),
 'talen': dict(sky=[(0, '231c4c'), (34, '3a2c6a'), (64, '5e4486'), (90, '8a6094')], glow=(205, 40, 'ffe8b0', .12), moon=None, stars=0,
               cloud=('32285e', '6a549a'), haze='5a4684', amb=.66, ambc=(.98, .9, 1.06), lamp='ffd890', win='ffe49a', sea=('241c4c', '4a3c7c', 'ffe0a0'),
               b1='5a3c5e', b2='46304e', b3='2a1c36', ground='4a3850', wall='7a6484', wall2='5c4a6a', floor='5a4250', ceil='2e2444', trim='d8a850'),
 'taleq': dict(sky=[(0, '231c4c'), (90, '8a6094')], glow=(205, 40, 'ffe8b0', .1), moon=None, stars=0, cloud=('32285e', '6a549a'), haze='8a6a5a', amb=.74, ambc=(1.03, .96, .88),
               lamp='ffd890', win='ffe49a', sea=('241c4c', '4a3c7c', 'ffe0a0'), b1='7a5648', b2='5c4038', b3='3a2828', ground='7a5a44', wall='caa67c', wall2='a47f5c', floor='7a5238', ceil='4a3230', trim='b84a4a'),
})
HSU = dict(hair='7a5030', coat='34466c', legs='22262e')                         # 맹해성
VER = dict(hair='9c9aa2', coat='6a6e78', legs='4a4e58', skin='f0dccc')           # 베러티: 회색 머리, 회색 정장
SOM = dict(hair='2e2226', coat='d8d4cc', legs='3a3e4c')                          # 박소미
INK = '3a2430'

def ver(s, x, y, k, **kw): fig(s, x, y, k, **VER, **kw); s.fill(s.rect(x - 1.1 * k, y - 8.4 * k, x + 1.2 * k, y - 7.9 * k), hexc('17181f'), lit=False)
def hs(s, x, y, k, **kw): fig(s, x, y, k, **HSU, **kw); s.fill(s.rect(x - 1.2 * k, y - 7 * k, x + 1.2 * k, y - 6.4 * k), hexc('f4f4ee'), lit=False)
def party(s, x, y, k, gap=22, order='thvs'):
    for i, c in enumerate(order):
        xx = x + i * gap; yy = y + (i % 2) * 1.5
        {'t': lambda: fig(s, xx, yy, k, **TAE), 'h': lambda: fig(s, xx, yy, k * 1.03, **HAN), 'v': lambda: ver(s, xx, yy, k), 's': lambda: hs(s, xx, yy, k)}[c]()

def paper_sky(s, base=66, seed=1, sun=None, stars=0, moon=None):
    """붓자국 난 종이 띠를 겹쳐 붙인 하늘. 풀 자국과 이음매, 줄에 매달린 해·별"""
    st = s.t['sky']; s.fill(s.rect(0, 0, W, base + 4), s.vgrad([(y * base / 90, hexc(c)) for y, c in st]), lit=False); r = rnd(seed)
    n = s.noise(60, 2, 3, seed=seed); s.fill((s.Y < base) & (n > .6), hexc('ffffff'), .10, lit=False); s.fill((s.Y < base) & (n < .38), hexc(st[0][1]), .16, lit=False)
    for i, y in enumerate((base * .30, base * .58, base * .82)):   # 찢어 붙인 띠
        e = y + 3.2 * np.sin(s.X / 23 + i * 2 + seed) + 1.4 * np.sin(s.X / 7 + i); s.fill((np.abs(s.Y - e) < .8), hexc('fff6e4'), .5, lit=False); s.fill((s.Y > e) & (s.Y < e + 2.4), hexc(INK), .13, lit=False)
    for x in r.uniform(10, W - 10, 3): s.fill((np.abs(s.X - x) < .6) & (s.Y < base), hexc(INK), .14, lit=False)
    if stars:
        for _ in range(stars):
            x, y = r.uniform(6, W - 6), r.uniform(6, base * .72); s.fill(s.rect(x, 0, x + .8, y), hexc('fff0c8'), .16, lit=False); star(s, x, y, r.uniform(1.6, 3.0))
    if sun: x, y, q = sun; s.fill(s.rect(x - .5, 0, x + .8, y), hexc(INK), .8, lit=False); s.fill(s.disc(x, y, q + 1.6), hexc('d8703a'), lit=False); s.glowfill(s.disc(x, y, q), hexc('ffd85a'), .35); s.fill(s.disc(x - q * .3, y - q * .3, q * .45), hexc('fff2a8'), lit=False)
    if moon: x, y, q = moon; s.fill(s.rect(x - .5, 0, x + .8, y - q), hexc('fff0c8'), .5, lit=False); m = s.disc(x, y, q) & ~s.disc(x + q * .55, y - q * .2, q * .86); s.glowfill(m, hexc('fff2b8'), .7)

def star(s, x, y, q=2.4, col='ffe27a', k=.8):
    a = np.arctan2(s.Y - y, s.X - x); d = np.hypot(s.X - x, s.Y - y); s.glowfill(d < q * (.62 + .38 * np.cos(5 * a + np.pi / 2)), hexc(col), k)

def house(s, x, base, w, h, col, roof, seed=1, lit=.0, door=True, chimney=True):
    """두 뼘 두께의 나무판 집: 옆면이 보이고 뒤가 비어 있다"""
    s.fill(s.rect(x + w, base - h + 2, x + w + 2.6, base), hexc(INK), .75); s.fill(s.rect(x, base - h, x + w, base), hexc(col)); s.fill(s.rect(x, base - h, x + w, base) & (s.noise(3, 12, 2, seed=seed) > .62), hexc(col) * .88)
    ap = base - h - w * .42; s.fill(s.poly([(x - 3, base - h + 1), (x + w / 2, ap), (x + w + 3, base - h + 1)]), hexc(roof)); s.fill(s.poly([(x + w / 2, ap), (x + w + 3, base - h + 1), (x + w * .72, base - h + 1)]), hexc(roof) * .82)
    s.fill(s.rect(x - 3, base - h, x + w + 3, base - h + 1.4), hexc('fff0d4'), .8)
    if chimney: s.fill(s.rect(x + w * .74, ap + 2, x + w * .74 + 4, base - h - 3), hexc(col) * .8); [s.fill(s.disc(x + w * .76 + 3 + i * 3, ap - 1 - i * 4, 2.4 + i * .5), hexc('fff8ee'), .92) for i in range(3)]
    r = rnd(seed); n = max(1, int(w // 13))
    for i in range(n):
        wx = x + (i + .5) * w / n - 2.5; wy = base - h + 4; m = s.rect(wx, wy, wx + 6, wy + 7)
        s.glowfill(m, s.C('win'), .3 + .5 * lit) if r.random() < .5 + lit else s.fill(m, hexc('6a8aa8') * .8)
        s.fill(s.rect(wx - 1, wy - 1, wx + 7, wy) | s.rect(wx - 1, wy + 7, wx + 7, wy + 8.2) | s.rect(wx + 2.6, wy, wx + 3.4, wy + 7), hexc('fff4e0'))
    if door: dx = x + w * .5 - 3; s.fill(s.rect(dx, base - 10, dx + 7, base), hexc(roof) * .7); s.fill(s.disc(dx + 5.4, base - 5, .8), hexc('ffd85a'))

def row(s, base, xs, seed=1, lit=.0, k=1.0):
    P = (('f2c890', 'b84a4a'), ('a8c8b8', '4a7a8a'), ('f0a898', '7a4a78'), ('f6e0a8', 'c87a3a'), ('b8b0d8', '5a5a98'), ('e8b8c0', 'a04a5a')); r = rnd(seed)
    for i, x in enumerate(xs): c, f = P[int(r.integers(6))]; d = 1.0 if s.t['amb'] > .8 else .92; house(s, x, base, r.uniform(26, 36) * k, r.uniform(17, 26) * k, '%02x%02x%02x' % tuple(int(v * 255 * d) for v in hexc(c)), f, seed + i, lit)

def castle(s, x, base, k=1.0, lit=True, col='d8c0d0', roof='6a4a88'):
    for dx, w, h in ((-30, 14, 34), (16, 14, 34), (-16, 32, 26), (-7, 14, 52)):
        s.fill(s.rect(x + dx * k, base - h * k, x + (dx + w) * k, base), hexc(col)); s.fill(s.rect(x + (dx + w * .72) * k, base - h * k, x + (dx + w) * k, base), hexc(col) * .84)
        if w == 14: s.fill(s.poly([(x + (dx - 2) * k, base - h * k), (x + (dx + w / 2) * k, base - (h + 17) * k), (x + (dx + w + 2) * k, base - h * k)]), hexc(roof)); s.fill(s.rect(x + (dx + w / 2) * k, base - (h + 22) * k, x + (dx + w / 2) * k + 1, base - (h + 16) * k), hexc('ffd85a')); s.fill(s.poly([(x + (dx + w / 2) * k + 1, base - (h + 22) * k), (x + (dx + w / 2 + 6) * k, base - (h + 20) * k), (x + (dx + w / 2) * k + 1, base - (h + 18) * k)]), hexc('e85a5a'))
        else: [s.fill(s.rect(x + (dx + i * 7) * k, base - (h + 4) * k, x + (dx + i * 7 + 4) * k, base - h * k), hexc(col)) for i in range(5)]
    s.fill((s.rect(x - 5 * k, base - 12 * k, x + 5 * k, base)) | s.disc(x, base - 12 * k, 5 * k), hexc('5a3428'))
    if lit: s.glowfill(s.rect(x - 2.6 * k, base - 46 * k, x + 2.8 * k, base - 39 * k), hexc('ffe49a'), 1.0); s.lamps.append((x, base - 42 * k, 26 * k, hexc('ffe0a0'), .5))

def clock(s, x, y, r0, hour=11.98, face='fff6dc'):
    s.fill(s.disc(x, y, r0 + 1.6), hexc('b8863a')); s.glowfill(s.disc(x, y, r0), hexc(face), .25)
    for i in range(12): a = i * np.pi / 6; s.fill(s.disc(x + r0 * .82 * np.sin(a), y - r0 * .82 * np.cos(a), max(.6, r0 * .07)), hexc(INK), lit=False)
    for a, L in ((hour * np.pi / 6, .5), ((hour % 1) * 2 * np.pi, .74)): s.fill(s.line([(x, y), (x + r0 * L * np.sin(a), y - r0 * L * np.cos(a))], 2 if L == .5 else 1), hexc(INK), lit=False)

def clocktower(s, x, base, k=1.0, hour=6):
    s.fill(s.rect(x - 9 * k, base - 50 * k, x + 9 * k, base), hexc('c89a6a')); s.fill(s.rect(x + 4 * k, base - 50 * k, x + 9 * k, base), hexc('a87a50')); s.fill(s.poly([(x - 12 * k, base - 50 * k), (x, base - 70 * k), (x + 12 * k, base - 50 * k)]), hexc('4a7a8a')); clock(s, x, base - 39 * k, 7 * k, hour); s.fill(s.rect(x - 3 * k, base - 9 * k, x + 3 * k, base), hexc('5a3428'))

def doll(s, x, y, k, coat='c85a5a', hair='6a3a2a', arm=None, candle=False):
    """도자기 인형: 하얀 얼굴에 붉은 볼, 손목의 이음새"""
    fig(s, x, y, k, hair=hair, coat=coat, legs='4a3a4a', skin='fbeee2', arm=arm); [s.fill(s.disc(x + a * .62 * k, y - 7.7 * k, .42 * k), hexc('f08a8a'), lit=False) for a in (-1, 1)]
    if candle: s.fill(s.rect(x + 2.0 * k, y - 6.4 * k, x + 2.6 * k, y - 4.6 * k), hexc('fff4e0')); s.glowfill(s.disc(x + 2.3 * k, y - 7.0 * k, .7 * k), hexc('ffc45a'), 1.2); s.lamps.append((x + 2.3 * k, y - 7 * k, 9 * k, hexc('ffb860'), .35))
DC = ('c85a5a', '5a8aa8', 'd8a04a', '6a9a6a', '9a6aa0', 'e8a0a8', '4a5a8a', 'd87a4a'); DH = ('6a3a2a', 'd8a850', '3a2a2a', 'a85a3a', 'c8c0c0')
def dolls(s, spots, seed=1, candle=False):
    r = rnd(seed)
    for x, y, k in spots: doll(s, x, y, k, DC[int(r.integers(8))], DH[int(r.integers(5))], candle=candle)

def master(s, x, y, k, arm='up', face=True, hang=False):
    """극단장: 붉은 연미복, 높은 실크해트, 말린 콧수염, 지휘봉"""
    s.fill(s.poly([(x - 2.4 * k, y - 1.4 * k), (x - 1.4 * k, y - 5 * k), (x + 1.4 * k, y - 5 * k), (x + 2.4 * k, y - 1.4 * k)]), hexc('9a2430')); fig(s, x, y, k, hair='1c1a20', coat='d0303c', legs='17181f', skin='fbeee2' if face else '3a2a34', arm=arm)
    s.fill(s.rect(x - .5 * k, y - 6.6 * k, x + .5 * k, y - 4 * k), hexc('fbf4e8')); s.fill(s.rect(x - 1.9 * k, y - 9.3 * k, x + 1.9 * k, y - 8.8 * k), hexc('17181f'), lit=False); s.fill(s.rect(x - 1.25 * k, y - 12.2 * k, x + 1.25 * k, y - 9.1 * k), hexc('22222c')); s.fill(s.rect(x - 1.25 * k, y - 9.9 * k, x + 1.25 * k, y - 9.3 * k), hexc('e8b84a'))
    if face: s.fill(s.line([(x - 1.3 * k, y - 7.9 * k), (x - .5 * k, y - 7.4 * k), (x + .5 * k, y - 7.4 * k), (x + 1.3 * k, y - 7.9 * k)], 1), hexc('17181f'), lit=False)
    if arm == 'up': s.fill(s.line([(x + 2.6 * k, y - 9.4 * k), (x + 4.6 * k, y - 12 * k)], 1), hexc('fff4dc'), lit=False)
    if hang: s.fill(s.rect(x - .4, 0, x + .6, y - 12 * k), hexc('fff0c8'), .5, lit=False)

def king(s, x, y, k, crown='dark', chain=True, sit=True):
    """왕: 커다란 몸, 너덜너덜한 망토. 왕관은 거꾸로 쓴 검은 것(dark) 또는 금관(gold)"""
    s.fill(s.poly([(x - 5.2 * k, y), (x - 3 * k, y - 7.4 * k), (x + 3 * k, y - 7.4 * k), (x + 5.2 * k, y)]), hexc('221c2c')); [s.fill(s.poly([(x + a * k, y - 2 * k), (x + (a + .8) * k, y - 2 * k), (x + (a + .4) * k, y + .8 * k)]), hexc('221c2c')) for a in (-4.8, -3.2, 2.6, 4.0)]
    s.fill(s.poly([(x - 2.4 * k, y), (x - 1.8 * k, y - 7 * k), (x + 1.8 * k, y - 7 * k), (x + 2.4 * k, y)]), hexc('4a3a5a')); s.fill(s.disc(x, y - 8.8 * k, 1.9 * k), hexc('f4e4d8')); [s.fill(s.rect(x + a * .8 * k - .5 * k, y - 9.3 * k, x + a * .8 * k + .5 * k, y - 8.7 * k), hexc('b83a4a'), lit=False) for a in (-1, 1)]
    c = hexc('17141f') if crown == 'dark' else hexc('f0c04a'); s.fill(s.rect(x - 2 * k, y - 11.0 * k, x + 2 * k, y - 10.1 * k), c, lit=crown == 'dark')
    if crown == 'dark': [s.fill(s.poly([(x + a * 1.2 * k, y - 10.8 * k), (x + a * 2.2 * k, y - 10.8 * k), (x + a * 3.2 * k, y - 13.6 * k)]), c) for a in (-1, 1)]
    else: [s.fill(s.poly([(x + (i * 1.3 - 2) * k, y - 10.8 * k), (x + (i * 1.3 - .7) * k, y - 10.8 * k), (x + (i * 1.3 - 1.35) * k, y - 12.8 * k)]), c, lit=False) for i in range(3)]
    if chain: [s.fill(np.abs(np.hypot(s.X - (x + 4 * k + i * 3), s.Y - (y - .4 * k + (i % 2))) - 1.5) < .7, hexc('b8bcc8')) for i in range(7)]

def clown(s, x, y, k, pose='stand'):
    if pose == 'hand':  # 물구나무
        s.fill(s.poly([(x - 1.6 * k, y - 3.4 * k), (x + 1.6 * k, y - 3.4 * k), (x + 1.3 * k, y - 7 * k), (x - 1.3 * k, y - 7 * k)]), hexc('4a9ab0')); s.fill(s.line([(x - 1.2 * k, y), (x - 1.3 * k, y - 3.6 * k)], int(k * .8)) | s.line([(x + 1.2 * k, y), (x + 1.3 * k, y - 3.6 * k)], int(k * .8)), hexc('d85a7a')); s.fill(s.line([(x - .6 * k, y - 7 * k), (x - 2.6 * k, y - 10.6 * k)], int(k)) | s.line([(x + .6 * k, y - 7 * k), (x + 2.4 * k, y - 10.2 * k)], int(k)), hexc('d85a7a')); hy = y - 2.1 * k
    else: fig(s, x, y, k, hair='d85a7a', coat='4a9ab0', legs='d85a7a', skin='fbeee2', arm='up' if pose == 'bow' else None); hy = y - 8.0 * k
    s.fill(s.disc(x, hy, 1.4 * k) & (s.X < x), hexc('fff4ee'), lit=False); s.fill(s.disc(x, hy, 1.4 * k) & (s.X >= x), hexc('8ab0d8'), lit=False); d = 1 if pose == 'hand' else -1
    for a, c in ((-1, 'd85a7a'), (1, '5a5aa8')): s.fill(s.poly([(x + a * .2 * k, hy + d * 1.2 * k), (x + a * 1.5 * k, hy + d * .8 * k), (x + a * 3.4 * k, hy + d * 1.9 * k)]), hexc(c)); s.glowfill(s.disc(x + a * 3.4 * k, hy + d * 2 * k, .6 * k), hexc('ffd85a'), .5)

def flames(s, y0, n, seed=1, hmax=34, x0=0, x1=W, k=1.0):
    """종이를 오려 만든 불꽃 여러 겹"""
    r = rnd(seed)
    for col, sc, gl in (('c8342c', 1.0, .5), ('f07a2c', .72, .7), ('ffd05a', .42, 1.0)):
        for i in range(n):
            x = x0 + (i + r.uniform(.1, .9)) * (x1 - x0) / n; h = r.uniform(.5, 1) * hmax * sc; w = r.uniform(6, 11) * (sc + .25); s.glowfill(s.poly([(x - w, y0), (x - w * .5, y0 - h * .5), (x + r.uniform(-3, 3), y0 - h), (x + w * .4, y0 - h * .46), (x + w, y0)]), hexc(col), gl * k)

def boards(s, y, col=None):
    s.fill(s.rect(0, y, W, H), s.C(col or 'floor')); [s.fill(s.line([(VX + i * 18, y), (VX + i * 46, H)]), s.C(col or 'floor') * .78) for i in range(-12, 13)]; s.fill(s.rect(0, y, W, y + 1.2), s.C(col or 'floor') * 1.18)

def curtains(s, w=64, col='a82838', gold=True, top=14):
    for a, x0 in ((1, 0), (-1, W)):
        m = s.poly([(x0, 0), (x0 + a * w, 0), (x0 + a * (w * .72), 50), (x0 + a * (w * .40), 88), (x0, 92)]); s.fill(m, hexc(col)); s.fill(m & (np.sin((s.X - x0) * a / 2.6 + s.Y / 40) > .45), hexc(col) * .68); s.fill(m & (np.sin((s.X - x0) * a / 2.6 + s.Y / 40) < -.8), hexc(col) * 1.25)
        if gold: s.fill(s.line([(x0 + a * w * .72, 50), (x0, 58)], 2), hexc('e8b84a'))
    e = top + 4 * np.abs(np.sin(s.X / 15)); s.fill(s.Y < e, hexc(col) * .9); s.fill((s.Y < e) & (np.sin(s.X / 2.6) > .5), hexc(col) * .66); s.fill(np.abs(s.Y - e) < 1.2, hexc('e8b84a')) if gold else None

def heads(s, y, n=2, seed=1, box=True):
    """객석의 뒷머리"""
    r = rnd(seed)
    for j in range(n):
        yy = y + j * 7
        for x in np.arange(4 + (j % 2) * 7, W, 14): s.fill(s.disc(x + r.uniform(-1, 1), yy, 4.2), hexc(DH[int(r.integers(5))]) * .8); s.fill(s.rect(x - 6, yy + 3, x + 6, yy + 9), hexc(DC[int(r.integers(8))]) * .72)

def spot(s, x, y, r0=26, col='fff4d0', k=.32, x0=None):
    x0 = x if x0 is None else x0; s.rgb += (s.poly([(x0 - 4, 0), (x0 + 4, 0), (x + r0, y), (x - r0, y)]))[..., None] * hexc(col) * k * .6; s.fill(((s.X - x) / r0) ** 2 + ((s.Y - y) / 5) ** 2 < 1, hexc(col), k + .15, lit=False)

# ===== 바깥 =====
@scene
def hq_gear_night():
    """새벽의 지하 장비실: 긴 탁자에 네 줄로 놓인 장비, 반만 켜진 형광등"""
    s = Scene('labc', 401); s.t = dict(s.t, amb=.66, ambc=(.94, .98, 1.08), wall='8a94a4', wall2='6a7484', floor='4e5662', ceil='3a4250', trim='2f4a7a'); s.room(bx0=96, bx1=314, by0=10, by1=58, windows=0, floor_kind='tiles')
    for i in range(11): x = 102 + i * 19; s.fill(s.rect(x, 20, x + 17, 58), hexc('4a5a78' if i % 3 else '3a4a68')); s.fill(s.rect(x + 13, 36, x + 14.6, 42), hexc('c8d0dc')); s.fill(s.rect(x + 3, 24, x + 14, 25), hexc('2a3650')); s.fill(s.rect(x + 3, 27, x + 14, 28), hexc('2a3650'))
    for x, on in ((130, 1), (200, 0), (270, 1)): s.fill(s.rect(x - 20, 9, x + 20, 12), hexc('2a303c')); (s.glowfill(s.rect(x - 18, 12, x + 18, 14), hexc('f0f8ff'), 1.0), s.lamps.append((x, 14, 90, hexc('e4f0ff'), .6))) if on else s.fill(s.rect(x - 18, 12, x + 18, 14), hexc('6a7280'))
    s.fill(s.poly([(92, 70), (318, 70), (350, 88), (60, 88)]), hexc('b0b8c4')); s.fill(s.rect(60, 88, 350, 92), hexc('5a6472'))
    for i in range(4):
        x = 112 + i * 56; q = (x - 205) * .12
        s.fill(np.abs(np.hypot((s.X - x) / 1.5, s.Y - 76) - 4) < 1.2, hexc(('e0a040', 'e05a4a', '4a9ad0', 'f0f0f0')[i])); s.fill(s.rect(x + 9, 71, x + 13, 79), hexc('7ac4e8')); s.fill(s.rect(x + 15, 73, x + 17, 80), hexc('e84a3a')); s.fill(s.rect(x + 19 + q * .2, 73, x + 29 + q * .2, 81), hexc('f4f4f4')); s.fill(s.rect(x + 23 + q * .2, 74.5, x + 25 + q * .2, 79.5) | s.rect(x + 21 + q * .2, 76, x + 27 + q * .2, 78), hexc('d83a3a')); s.fill(s.rect(x - 2, 83, x + 8, 86), hexc('6a4030'))
    fig(s, 44, 96, 3.1, **TAE); hs(s, 372, 96, 3.1); s.fill(s.rect(376, 74, 390, 90), hexc('f07a3a')); s.fill(s.rect(378, 78, 388, 82), hexc('fff0d8')); fig(s, 340, 72, 2.2, **SOM); s.fill(s.rect(343, 60, 348, 66), hexc('fbfbf4')); return s

def tents(s, xs, y, seed=1):
    F = (('b83a44', 'f4f4f4', '3a4a8a'), ('f4f4f4', '3a5aa8', 'c83a3a'), ('f4f4f4', 'd83a44', 'f4f4f4'), ('c83a3a', 'f4f4f4', '2a2a2a'), ('3a4a8a', 'f4f4f4', 'c83a3a'), ('4a8a5a', 'f4e4a0', 'd83a3a'))
    for i, (x, k) in enumerate(xs):
        s.fill(s.rect(x - 13 * k, y - 9 * k, x + 13 * k, y), hexc('d8dce4')); s.fill(s.rect(x - 4 * k, y - 8 * k, x + 4 * k, y), hexc('5a6478')); s.fill(s.poly([(x - 16 * k, y - 9 * k), (x, y - 19 * k), (x + 16 * k, y - 9 * k)]), hexc('f4f6fa')); s.fill(s.poly([(x, y - 19 * k), (x + 16 * k, y - 9 * k), (x + 6 * k, y - 9 * k)]), hexc('ccd2de'))
        s.fill(s.rect(x - .5, y - 29 * k, x + .7, y - 18 * k), hexc('e8e8ec')); f = F[(i + seed) % 6]; [s.fill(s.rect(x + 1, y - (29 - j * 2.2) * k, x + 11 * k, y - (26.8 - j * 2.2) * k), hexc(c)) for j, c in enumerate(f)]

@scene
def plaza_dawn():
    """동트기 전의 탑 앞 광장: 하얀 탑, 열두 나라의 지원 천막, 혼자 온 사람"""
    s = Scene('spd', 403); s.t = dict(s.t, amb=.72, sky=[(0, '1c2450'), (34, '44487c'), (64, 'a87a90'), (90, 'f4b898')]); s.sky(horizon=66, cloud_y=(10, 30)); s.skyline(66, 14, 403, .4, 'b2', .2, wins=60)
    tower(s, 250, 62, -6, 74, .22, ring=False); s.fill(s.rect(218, 0, 282, 74), hexc('8088b4'), .42, lit=False); s.emis[:] = np.where(s.rect(200, 0, 300, 74)[..., None], s.emis * .35, s.emis); cloud_cap(s, 250, 60, 1, .8, 404); s.fill(s.rect(0, 70, W, H), s.vgrad([(70, hexc('6a627a')), (H, hexc('3e3a52'))])); [s.fill(s.line([(VX + i * 26, 70), (VX + i * 90, H)]), hexc('5a5470')) for i in range(-8, 9)]
    s.fill(s.rect(238, 54, 262, 76), hexc('8a92b4')); s.glowfill(s.rect(241, 57, 259, 76), hexc('f4f0ff'), .45)
    tents(s, [(26, .8), (62, .8), (98, .8), (134, .8), (170, .8), (326, .8), (362, .8), (396, .8)], 78); tents(s, [(30, 1.15), (384, 1.15)], 92, 3)
    for x in (44, 116, 344): s.lamp(x, 66, 26, .8)
    crowd(s, [(150, 84, 1.7), (332, 86, 1.8)], seed=403); s.glowfill(s.rect(94, 70, 104, 76), hexc('8ac4ff'), .7); fig(s, 206, 96, 3.3, **HAN); s.fill(s.rect(212, 80, 215, 84), hexc('fbf6ec')); wisp(s, 213, 79, 9); return s

def plaza_base(s, base=70, door=True):
    s.sky(horizon=62, cloud_y=(12, 34)); s.skyline(62, 12, 405, .5, 'b2', .2); tower(s, 205, 78, -6, 72, .5, ring=False); cloud_cap(s, 205, 72, 2, .9, 406)
    s.fill(s.rect(0, base, W, H), s.vgrad([(base, hexc('c4c2c0')), (H, hexc('9a9a9e'))])); [s.fill(s.line([(VX + i * 26, base), (VX + i * 90, H)]), hexc('b0aeb0')) for i in range(-9, 10)]
    if door: s.fill(s.rect(188, 40, 222, 74), hexc('b8c0d0')); s.glowfill(s.rect(192, 44, 218, 74), hexc('ffffff'), .5)

@scene
def plaza_tower():
    """탑의 문 앞: 회색 정장의 감사관과 규정집 세 상자, 노란 리본을 든 사람들"""
    s = Scene('sp', 405); plaza_base(s); tents(s, [(24, .8), (386, .8)], 74)
    for y, k, n in ((78, 1.5, 15), (86, 2.0, 11)): crowd(s, [(6 + i * (108 / n) * 1.0, y + (i * 5) % 3, k) for i in range(n)] + [(300 + i * (108 / n), y + (i * 7) % 3, k) for i in range(n)], seed=int(y))
    r = rnd(406); [s.fill(s.rect(x, y, x + 2, y + 3.4), hexc('ffd83a'), lit=False) for x, y in [(r.uniform(4, 112) if i % 2 else r.uniform(300, 406), r.uniform(58, 74)) for i in range(46)]]
    s.fill(s.rect(0, 90, 118, 91.6) | s.rect(296, 90, W, 91.6), hexc('f0c83a'))
    party(s, 150, 95, 3.0, gap=24, order='ths'); ver(s, 246, 94, 3.0); [s.fill(s.rect(262 + (i % 2) * 14, 84 - (i // 2) * 9 + (0 if i < 2 else 0), 274 + (i % 2) * 14, 93 - (i // 2) * 9), hexc(c)) for i, c in enumerate(('8a6244', '9a7050', '7a5438'))]; [s.fill(s.rect(265 + (i % 2) * 14, 87 - (i // 2) * 9, 271 + (i % 2) * 14, 89 - (i // 2) * 9), hexc('f4ecd8')) for i in range(3)]; return s

@scene
def white_stairs():
    """하얀 벽과 하얀 계단 열세 칸, 그 끝의 나무 문. 문틈으로 주황색 빛"""
    s = Scene('sp', 407); s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('eef0f6')), (H, hexc('d4d8e4'))]))
    for a, x0 in ((1, 0), (-1, W)): s.fill(s.poly([(x0, 0), (x0 + a * 142, 0), (x0 + a * 160, 56), (x0 + a * 60, H), (x0, H)]), hexc('dde1ec')); [s.fill(s.line([(x0 + a * i * 30, 0), (x0 + a * (i * 22 + 40), H)]), hexc('c8cedc')) for i in range(5)]
    for i in range(13): t = i / 13; y0 = 50 + (t ** 1.35) * 52; y1 = 50 + (((i + 1) / 13) ** 1.35) * 52; w = 34 + t * 118; s.fill(s.rect(205 - w, y0, 205 + w, y1), hexc('fbfcff') * (1 - .02 * i)); s.fill(s.rect(205 - w, y1 - max(1, (y1 - y0) * .34), 205 + w, y1), hexc('bcc4d6'))
    s.fill(s.rect(180, 8, 230, 50), hexc('8a5a3a')); s.fill(s.rect(184, 12, 226, 50), hexc('a8744a')); [s.fill(s.rect(x, 12, x + 1, 50), hexc('7a4c30')) for x in (194, 204, 215)]; s.fill(s.disc(220, 32, 1.8), hexc('ffd85a')); s.glowfill(s.rect(225.4, 11, 227.6, 50) | s.rect(184, 49, 228, 51), hexc('ffa04a'), 1.3); s.lamps.append((222, 40, 80, hexc('ffa860'), .7)); s.fill(s.poly([(226, 50), (240, 50), (292, 100), (222, 100)]), hexc('ffb070'), .30, lit=False)
    scraps(s, 26, (170, 51, 238, 58), 408, 'fff8e8'); hs(s, 196, 72, 2.0); ver(s, 222, 80, 2.4); fig(s, 168, 86, 2.7, **TAE); fig(s, 262, 95, 3.1, **HAN); return s

# ===== 자정의 도시 =====
def city(s, seed, sun=None, stars=0, lit=.0, hour=6, moon=None, base=66):
    paper_sky(s, base, seed, sun, stars, moon); castle(s, 205, base - 3, 1.0); clocktower(s, 300, base, .95, hour); row(s, base + 2, (-8, 32, 70, 108), seed, lit); row(s, base + 2, (242, 326, 364, 398), seed + 9, lit)
    boards(s, base + 2, 'ground')

@scene
def paper_city_dusk():
    """종이 하늘에 줄로 매단 해, 나무판 집, 인사하는 붉은 연미복"""
    s = Scene('tale', 411); city(s, 411, sun=(118, 26, 9)); dolls(s, [(20, 82, 1.7), (44, 80, 1.6), (70, 84, 1.8), (340, 82, 1.7), (364, 80, 1.6), (392, 84, 1.8), (252, 78, 1.4), (150, 78, 1.4)], 411)
    master(s, 205, 92, 2.9); s.fill(s.rect(262, 72, 292, 84), hexc('e87a5a')); [s.fill(s.rect(262 + i * 10, 72, 267 + i * 10, 84), hexc('fff0d8')) for i in range(3)]; s.fill(s.poly([(258, 73), (277, 62), (296, 73)]), hexc('5a8aa8')); s.fill(s.disc(277, 58, 5), hexc('ffb0c8')); s.fill(s.disc(272, 60, 3.6), hexc('ffc8d8'))
    party(s, 84, 98, 2.8, gap=20, order='tsvh'); return s

def strings(s, y, x0=0, x1=W, seed=1, n=15):
    e = lambda x: y + 7 * np.sin((x - x0) / (x1 - x0) * np.pi * 3) ** 2; s.fill((np.abs(s.Y - e(s.X)) < .6) & (s.X > x0) & (s.X < x1), hexc(INK), .8, lit=False)
    for i in range(n): x = x0 + (i + .5) * (x1 - x0) / n; c = ('ffd05a', 'ff8a6a', '8ae0d0', 'ffb0d0')[i % 4]; s.glowfill(((s.X - x) / 2.4) ** 2 + ((s.Y - e(x) - 3) / 3) ** 2 < 1, hexc(c), .9); s.lamps.append((x, e(x) + 3, 16, hexc(c), .35))

@scene
def paper_market_night():
    """등을 건 밤의 시장: 종이별 하늘, 파란 색종이 분수, 노점"""
    s = Scene('talen', 413); city(s, 413, stars=22, lit=.5, hour=9); strings(s, 34, 0, W, 413, 19)
    s.fill(((s.X - 205) / 40) ** 2 + ((s.Y - 82) / 8) ** 2 < 1, hexc('b8a0b0')); s.fill(((s.X - 205) / 35) ** 2 + ((s.Y - 81) / 6) ** 2 < 1, hexc('4a8ad0')); s.fill(s.rect(202, 62, 208, 82), hexc('c8b0c0')); r = rnd(414); [s.fill(s.poly([(205 + d, 60 + abs(d) * .3), (207 + d, 60 + abs(d) * .3), (206 + d * 1.6, 80), (204 + d * 1.6, 80)]), hexc('7ab8f0' if i % 2 else 'c8e8ff'), .9) for i, d in enumerate((-13, -8, -3, 3, 8, 13))]
    for x, c in ((60, 'c85a5a'), (352, '4a7a8a')): s.fill(s.rect(x - 26, 74, x + 26, 90), hexc('8a5a3a')); s.fill(s.rect(x - 28, 72, x + 28, 75), hexc('c89060')); [s.fill(s.poly([(x - 30 + i * 10, 54), (x - 20 + i * 10, 54), (x - 20 + i * 10, 62), (x - 25 + i * 10, 65), (x - 30 + i * 10, 62)]), hexc(c if i % 2 else 'fff0d8')) for i in range(6)]; s.lamps.append((x, 66, 46, hexc('ffd890'), .8)); [s.fill(s.disc(x - 18 + i * 7, 70, 2.8), hexc('d89a4a')) for i in range(6)]
    dolls(s, [(120, 84, 1.8), (140, 88, 2.0), (274, 84, 1.8), (296, 90, 2.1), (396, 92, 2.1)], 413); doll(s, 164, 95, 1.7, 'd8a04a', 'd8a850'); star(s, 170, 86, 2.4); party(s, 210, 98, 2.7, gap=22, order='thvs'); return s

def throne(s, seed=415):
    s.room(bx0=110, bx1=300, by0=4, by1=60, windows=0, floor_kind='planks'); [s.fill(s.rect(x, 6, x + 9, 60), hexc('8a6a58')) for x in (124, 154, 248, 278)]; [s.fill(s.rect(x - 1.5, 5, x + 10.5, 8), hexc('d8b070')) for x in (124, 154, 248, 278)]
    m = s.disc(205, 20, 12) | s.rect(193, 20, 217, 46); s.fill(m, hexc('2a1e4c')); [star(s, x, y, 1.8) for x, y in ((199, 18), (209, 24), (203, 32))]
    for i in range(4): s.fill(s.rect(160 - i * 9, 56 + i * 4, 250 + i * 9, 60 + i * 4), hexc('a83a44') * (1 - .05 * i)); s.fill(s.rect(160 - i * 9, 59 + i * 4, 250 + i * 9, 60.4 + i * 4), hexc('6a2430'))
    s.fill(s.poly([(186, 58), (188, 22), (205, 14), (222, 22), (224, 58)]), hexc('5a3a30')); s.fill(s.poly([(191, 56), (192, 26), (205, 20), (218, 26), (219, 56)]), hexc('8a2a3a')); s.fill(s.disc(205, 14, 3), hexc('ffd85a'))

@scene
def throne_fire():
    """불타는 알현실: 왕좌의 검은 왕관, 웃으며 손뼉 치는 인형들"""
    s = Scene('taleq', 415); s.t = dict(s.t, ambc=(1.12, .84, .72)); throne(s); king(s, 205, 58, 3.0); flames(s, 60, 9, 415, 30, 0, 130); flames(s, 60, 9, 416, 30, 280, W); s.lamps += [(60, 50, 110, hexc('ff8a3a'), .9), (350, 50, 110, hexc('ff8a3a'), .9)]
    dolls(s, [(18, 92, 2.3), (44, 95, 2.4), (72, 92, 2.3), (100, 96, 2.4), (318, 95, 2.4), (344, 92, 2.3), (372, 96, 2.4), (396, 92, 2.3)], 415); party(s, 160, 97, 2.9, gap=28, order='htsv'); s.fill(s.line([(192, 74), (200, 62)], 2), hexc('e8e4d8')); scraps(s, 60, (0, 4, W, 70), 417, 'ffb04a'); return s

@scene
def castle_gate_paper():
    """성문: 열쇠를 주렁주렁 단 늙은 병사와 커다란 장부"""
    s = Scene('tale', 419); paper_sky(s, 76, 419, sun=(66, 34, 9)); row(s, 76, (-6, 30, 330, 368), 419); s.fill(s.rect(112, 6, 298, 74), hexc('d8c0c8')); s.fill(s.rect(112, 6, 298, 74) & ((s.Y.astype(int) % 9 == 0) | ((s.X.astype(int) + (s.Y.astype(int) // 9 % 2) * 9) % 18 == 0)), hexc('b89aa8')); [s.fill(s.rect(112 + i * 21, 0, 124 + i * 21, 8), hexc('d8c0c8')) for i in range(9)]
    for x in (98, 296): s.fill(s.rect(x, -4, x + 26, 76), hexc('c8aebc')); s.fill(s.rect(x + 18, -4, x + 26, 76), hexc('a88c9e')); s.glowfill(s.rect(x + 9, 22, x + 15, 34), hexc('ffe49a'), .8)
    a = s.rect(174, 34, 236, 76) | (((s.X - 205) / 31) ** 2 + ((s.Y - 34) / 20) ** 2 < 1); s.fill(a, hexc('7a4a30')); [s.fill(a & s.rect(x, 0, x + 1.2, 76), hexc('5a3424')) for x in range(180, 236, 9)]; s.fill(a & (s.rect(174, 38, 236, 41) | s.rect(174, 60, 236, 63)), hexc('4a4a58')); s.fill(s.rect(204.4, 15, 205.8, 76), hexc('3a2018'))
    boards(s, 76, 'ground'); s.fill(s.rect(258, 74, 288, 92), hexc('8a5a3a')); s.fill(s.poly([(254, 74), (292, 70), (292, 75), (254, 79)]), hexc('fbf2dc')); s.fill(s.line([(273, 72), (273, 77)]), hexc('b8a080'))
    fig(s, 244, 95, 3.2, hair='c8c4c0', coat='aab4c0', legs='7a8490', skin='fbeee2'); s.fill(s.rect(237, 65, 252, 69), hexc('c8d0d8')); s.fill(s.poly([(238, 71), (244, 69), (251, 71), (252, 74), (244, 72), (237, 74)]), hexc('e8e4de'), lit=False); [s.fill(s.rect(238 + i * 2.6, 83 + (i % 2) * 2, 239.6 + i * 2.6, 88 + (i % 2) * 2), hexc('ffd85a')) for i in range(6)]
    fig(s, 150, 96, 3.1, **TAE); hs(s, 122, 95, 3.0); dolls(s, [(40, 84, 1.8), (62, 88, 1.9), (364, 86, 1.9)], 420); return s

@scene
def ledger_room():
    """문지기의 초소: 관만 한 장부, 등잔, 벽 가득한 열쇠"""
    s = Scene('taleq', 421); s.room(bx0=104, bx1=306, by0=8, by1=58, windows=0, floor_kind='planks'); r = rnd(421)
    for j in range(3):
        s.fill(s.rect(112, 14 + j * 14, 298, 15.4 + j * 14), hexc('6a4030'))
        for i in range(12): x = 118 + i * 15; y = 16 + j * 14; (s.fill(s.disc(x, y + 2, 2), hexc('f0c04a')), s.fill(s.rect(x - .7, y + 3, x + .8, y + 9), hexc('d8a83a')), s.fill(s.rect(x, y + 7, x + 2.6, y + 8.4), hexc('d8a83a'))) if not (j == 0 and i == 6) else s.fill(s.disc(x, y + 1, 1), hexc('3a2018'))
    s.fill(s.poly([(96, 74), (314, 74), (340, 90), (70, 90)]), hexc('8a5a3a')); s.fill(s.rect(70, 90, 340, 94), hexc('5a3626'))
    s.fill(s.poly([(124, 70), (204, 73), (204, 88), (108, 87)]), hexc('f6ead0')); s.fill(s.poly([(206, 73), (286, 70), (302, 87), (206, 88)]), hexc('fbf2dc')); s.fill(s.poly([(108, 87), (204, 88), (204, 91), (108, 90)]) | s.poly([(206, 88), (302, 87), (302, 90), (206, 91)]), hexc('d8c4a0'))
    for i in range(5): s.fill(s.line([(126 - i * 2.4, 74 + i * 2.8), (196, 76 + i * 2.6)]), hexc('8a6a4a')); 
    s.fill(s.line([(214, 78), (268, 76)]), hexc('2a2430')); [s.fill(s.rect(226 + i * 9, 80 + i % 2, 232 + i * 9, 81 + i % 2), hexc('e8dcc0')) for i in range(6)]
    s.fill(s.rect(312, 60, 320, 74), hexc('6a4a3a')); s.glowfill(s.disc(316, 56, 4), hexc('ffc45a'), 1.3); s.lamps.append((316, 56, 120, hexc('ffcf80'), 1.1)); fig(s, 92, 97, 3.4, **TAE); hs(s, 348, 97, 3.3); return s

@scene
def clock_room():
    """시계탑 밑의 작은 방: 벽 가득 시계와 톱니, 확대경 낀 깡마른 할머니"""
    s = Scene('taleq', 423); s.room(bx0=96, bx1=314, by0=6, by1=60, windows=0, floor_kind='planks'); r = rnd(423)
    for x, y, q, h in ((120, 20, 8, 3.2), (146, 34, 6, 9.6), (172, 16, 7, 5.1), (200, 30, 11, 11.98), (232, 15, 6, 1.4), (254, 33, 8, 7.7), (284, 19, 9, 10.2), (128, 46, 5, 6.3), (296, 46, 6, 2.5), (178, 48, 5, 4.4)): clock(s, x, y, q, h)
    def gear(x, y, q, c):
        a = np.arctan2(s.Y - y, s.X - x); d = np.hypot(s.X - x, s.Y - y); s.fill((d < q * (1 + .14 * np.sign(np.sin(a * 9)))) & (d > q * .3), hexc(c))
    for x, y, q, c in ((44, 30, 20, 'b8863a'), (76, 52, 12, 'c8a05a'), (22, 60, 14, '8a6a4a'), (368, 28, 22, 'a87a44'), (336, 54, 12, 'c8a05a'), (396, 58, 14, '8a6a4a')): gear(x, y, q, c)
    s.fill(s.rect(178, 76, 290, 80), hexc('c08a5a')); s.fill(s.rect(182, 80, 188, 94) | s.rect(280, 80, 286, 94), hexc('6a4230')); [gear(x, 73, q, c) for x, q, c in ((192, 4, 'f0c04a'), (204, 3, 'c8c8d0'), (270, 4, 'd8a83a'), (258, 3, 'c8c8d0'))]
    s.fill(s.rect(276, 60, 278, 76), hexc('6a4a3a')); s.glowfill(s.poly([(268, 62), (286, 62), (281, 56), (273, 56)]), hexc('ffd880'), 1.0); s.lamps.append((277, 64, 90, hexc('ffd890'), 1.0))
    fig(s, 234, 92, 2.9, hair='e0dcd8', coat='6a7a5a', legs='4a4038', skin='fbeee2'); s.fill(np.abs(np.hypot(s.X - 236, s.Y - 68.6) - 2) < .9, hexc('f0c04a'), lit=False); [s.fill(s.disc(229 + i * 2.6, 77 + (i % 2), 1.2), hexc('ffd85a'), lit=False) for i in range(5)]
    fig(s, 140, 96, 3.3, **HAN); ver(s, 98, 95, 3.1); return s

@scene
def clock_top():
    """시계탑 꼭대기: 커다란 종과 망치 열둘, 리본이 묶인 마지막 하나, 부채꼴 도시"""
    s = Scene('talen', 425); s.t = dict(s.t, amb=.74); paper_sky(s, 60, 425, stars=16); castle(s, 330, 60, .8)
    s.fill(s.rect(0, 58, W, 82), hexc('4a3a64')); r = rnd(425)
    for j in range(4):
        for i in range(-9, 10): x = 330 + i * (12 + j * 8); y = 62 + j * 5; s.fill(s.poly([(x - 4 - j, y), (x, y - 4 - j), (x + 4 + j, y)]), hexc(('b84a4a', '4a7a8a', '7a4a78', 'c87a3a')[(i + j) % 4]) * .7); s.glowfill(s.rect(x - 1, y, x + 1, y + 2), hexc('ffe49a'), .7)
    s.fill(s.rect(0, 80, W, H), hexc('8a5e44')); [s.fill(s.rect(x, 80, x + 1, H), hexc('6a4432')) for x in range(0, W, 16)]; [s.fill(s.rect(x, 0, x + 10, 82), hexc('7a5040')) for x in (8, 214)]; s.fill(s.rect(0, 0, 230, 7), hexc('6a4234'))
    s.fill(s.rect(100, 6, 104, 14), hexc('4a3a3a')); bell = s.poly([(84, 44), (90, 20), (102, 13), (114, 20), (120, 44)]); s.fill(bell, hexc('c8963a')); s.fill(bell & (s.X < 98), hexc('f0c860')); s.fill(s.rect(80, 44, 124, 48), hexc('a87a2a')); s.fill(s.disc(102, 51, 3.4), hexc('6a4a2a'))
    for i in range(12):
        x = 26 + i * 15; new = i == 11; s.fill(s.rect(x + 1.6, 58, x + 3.2, 80), hexc('b07a50')); s.fill(s.rect(x - 1.4, 53, x + 6.4, 60), hexc('e8ecf4' if new else '7a7484')); s.fill(s.rect(x - 1.4, 53, x + 6.4, 54.4), hexc('ffffff' if new else 'a8a2b0'))
        if new: s.fill(s.poly([(x + 2.4, 56), (x - 4, 51), (x - 4, 60)]) | s.poly([(x + 2.4, 56), (x + 9, 51), (x + 9, 60)]), hexc('ff5a6a'), lit=False); s.lamps.append((x + 2, 56, 22, hexc('ffd8d8'), .6))
    fig(s, 248, 97, 3.3, **HAN); ver(s, 280, 97, 3.1); s.fill(s.disc(286, 80, 1.8), hexc('ffd85a'), lit=False); return s

@scene
def theatre_alley():
    """극장 뒷골목: 쓰레기통 위에서 물구나무 선 광대, 겹겹이 붙은 포스터"""
    s = Scene('talen', 427); paper_sky(s, 40, 427, stars=8); s.fill(s.rect(0, 10, 150, 78), hexc('7a4a50')); s.fill(s.rect(262, 6, W, 78), hexc('6a5a78')); s.fill((s.rect(0, 10, 150, 78) | s.rect(262, 6, W, 78)) & (s.Y.astype(int) % 6 == 0), hexc(INK), .35)
    s.fill(s.rect(150, 30, 262, 78), hexc('3a2c5a')); castle(s, 240, 78, .62); r = rnd(428)
    for i in range(7): x = 8 + i * 20; s.fill(s.rect(x, 26 + (i % 2) * 5, x + 16, 50 + (i % 2) * 5), hexc(('f4e0b0', 'e8c8a0', 'f0d8c0')[i % 3])); s.fill(s.disc(x + 8, 34 + (i % 2) * 5, 3.4), hexc('d0303c')); s.fill(s.rect(x + 5.4, 28 + (i % 2) * 5, x + 10.6, 32 + (i % 2) * 5), hexc('22222c')); [s.fill(s.rect(x + 3, 42 + j * 2.6 + (i % 2) * 5, x + 13, 43 + j * 2.6 + (i % 2) * 5), hexc('6a4a4a')) for j in range(3)]
    s.fill(s.rect(300, 34, 332, 78), hexc('4a3040')); s.glowfill(s.rect(304, 24, 328, 30), hexc('ffd05a'), .9); s.lamps.append((316, 32, 70, hexc('ffd890'), .9)); [s.fill(s.rect(350 + i * 18, 60 - i * 7, 366 + i * 18, 78), hexc('8a6248')) for i in range(3)]
    boards(s, 78, 'ground'); s.fill(s.rect(181, 66, 211, 90), hexc('8a94a4')); [s.fill(s.rect(181, y, 211, y + 1), hexc('5a6474')) for y in (71, 77, 83)]; s.fill(s.rect(178, 63, 214, 67), hexc('aab4c4')); clown(s, 196, 63, 4.0, 'hand'); s.lamps.append((196, 40, 54, hexc('ffe8b8'), .8))
    s.fill(s.poly([(234, 91), (240, 87), (246, 91), (243, 92), (240, 90), (237, 92)]), hexc('ffd83a'), lit=False); party(s, 76, 97, 2.9, gap=24, order='svth'); return s

@scene
def castle_wall_paper():
    """밤의 성벽: 나무 병정들이 스무 걸음마다 하나씩"""
    s = Scene('talen', 429); paper_sky(s, 60, 429, stars=18, moon=None); castle(s, 206, 44, 1.0); s.fill(s.rect(0, 40, W, 80), hexc('8a7090')); s.fill(s.rect(0, 40, W, 80) & ((s.Y.astype(int) % 8 == 0) | ((s.X.astype(int) + (s.Y.astype(int) // 8 % 2) * 10) % 20 == 0)), hexc('6a5474')); [s.fill(s.rect(i * 21, 34, i * 21 + 12, 41), hexc('8a7090')) for i in range(20)]
    for x in range(20, W, 42): soldier(s, x, 41, 1.7); s.lamps.append((x, 30, 18, hexc('ffd890'), .35))
    a = s.disc(206, 62, 13) | s.rect(193, 62, 219, 80); s.fill(a, hexc('4a2c24')); s.glowfill(s.rect(205, 52, 207, 80), hexc('ffd05a'), .8); s.fill(s.rect(318, 66, 330, 80), hexc('4a2c24')); s.fill(s.disc(328, 73, .8), hexc('ffd85a')); boards(s, 80, 'ground'); clown(s, 96, 95, 2.6); party(s, 130, 98, 2.7, gap=22, order='htsv'); return s

def soldier(s, x, y, k, gun=True):
    """나무 병정: 높은 검은 모자, 붉은 상의, 붉은 볼"""
    s.fill(s.rect(x - 1.3 * k, y - 4 * k, x - .1 * k, y) | s.rect(x + .1 * k, y - 4 * k, x + 1.3 * k, y), hexc('f0ece0')); s.fill(s.rect(x - 1.9 * k, y - 7.4 * k, x + 1.9 * k, y - 3.6 * k), hexc('c8343c')); s.fill(s.rect(x - .3 * k, y - 7.4 * k, x + .3 * k, y - 3.6 * k) | s.rect(x - 1.9 * k, y - 4.4 * k, x + 1.9 * k, y - 3.8 * k), hexc('f4e8c8')); s.fill(s.rect(x - 1.3 * k, y - 9.8 * k, x + 1.3 * k, y - 7.4 * k), hexc('f0d0a8')); [s.fill(s.disc(x + a * .8 * k, y - 8.0 * k, .45 * k), hexc('e85a5a'), lit=False) for a in (-1, 1)]
    s.fill(s.rect(x - 1.5 * k, y - 13.4 * k, x + 1.5 * k, y - 9.6 * k), hexc('1c1a26')); s.fill(s.rect(x - 1.5 * k, y - 10.4 * k, x + 1.5 * k, y - 9.8 * k), hexc('ffd85a'))
    if gun: s.fill(s.rect(x + 2.2 * k, y - 11 * k, x + 2.8 * k, y - 2 * k), hexc('8a5a3a')); s.fill(s.poly([(x + 2.2 * k, y - 11 * k), (x + 2.8 * k, y - 11 * k), (x + 2.5 * k, y - 13.6 * k)]), hexc('e8ecf4'))

@scene
def toy_hall():
    """성의 복도: 두 줄로 걸어오는 나무 병정과 북"""
    s = Scene('taleq', 431); s.room(bx0=150, bx1=260, by0=10, by1=54, windows=0, floor_kind='tiles'); s.glowfill(s.rect(192, 22, 218, 54), hexc('ffe0a0'), .5)
    for i, k in enumerate((1.5, 2.1, 2.9, 3.9)):
        d = 30 + i * 34; y = 58 + i * 11; [soldier(s, 205 + a * d, y, k) for a in (-1, 1)]
    soldier(s, 205, 78, 4.6, gun=False); s.fill(s.rect(195, 62, 215, 74), hexc('f4ecd8')); s.fill(s.rect(195, 61, 215, 63.4) | s.rect(195, 73, 215, 75.4), hexc('3a5a9a')); [s.fill(s.line([(196 + i * 5, 64), (199 + i * 5, 73)]), hexc('ffd85a')) for i in range(4)]
    s.lamps += [(205, 40, 100, hexc('ffd890'), .8)]; party(s, 154, 99, 2.5, gap=34, order='shtv'); return s

@scene
def prop_room():
    """소품 창고: 나무 말, 종이 나무, 부러진 금색 왕관 더미, 이마에 딱지 붙은 네 사람"""
    s = Scene('taleq', 433); s.room(bx0=90, bx1=320, by0=8, by1=62, windows=0, floor_kind='planks'); [s.fill(s.rect(96, y, 314, y + 1.6), hexc('6a4030')) for y in (30, 50)]; r = rnd(433)
    for i in range(13): x = 100 + i * 16.4; q = i % 4; y = 30; (s.fill(s.rect(x, y - 9, x + 8, y), hexc('c8a070')) if q == 0 else s.fill(s.disc(x + 4, y - 5, 4.6), hexc('d85a5a')) if q == 1 else s.fill(s.poly([(x, y), (x + 4, y - 13), (x + 9, y)]), hexc('6a9a6a')) if q == 2 else s.fill(s.poly([(x, y), (x, y - 7), (x + 2, y - 4), (x + 4, y - 9), (x + 6, y - 4), (x + 8, y - 7), (x + 8, y)]), hexc('f0c04a')))
    for i in range(26): x = 110 + r.uniform(0, 186); y = 50 - r.uniform(0, 7); s.fill(s.poly([(x, y), (x, y - 6), (x + 2, y - 3), (x + 4, y - 7), (x + 6, y - 3), (x + 8, y - 6), (x + 8, y)]), hexc('f0c04a') * r.uniform(.8, 1.05))
    s.fill(((s.X - 52) / 24) ** 2 + ((s.Y - 62) / 10) ** 2 < 1, hexc('b87a4a')); s.fill(s.poly([(66, 58), (76, 36), (90, 40), (84, 50), (78, 64)]), hexc('b87a4a')); [s.fill(s.rect(x, 68, x + 4, 90), hexc('9a6038')) for x in (36, 64)]; s.fill(s.poly([(20, 92), (30, 96), (76, 96), (88, 90), (88, 93), (76, 99), (30, 99), (20, 95)]), hexc('6a4030')); s.fill(s.disc(82, 43, 1.2), hexc('17181f'))
    s.fill(s.poly([(340, 90), (372, 20), (404, 90)]), hexc('5a8a5a')); s.fill(s.poly([(372, 20), (404, 90), (380, 90)]), hexc('467046')); s.fill(s.rect(368, 88, 376, 98), hexc('6a4030'))
    for i, c in enumerate('thsv'):
        x = 140 + i * 42
        {'t': lambda: fig(s, x, 94, 2.9, **TAE), 'h': lambda: fig(s, x, 94, 3.0, **HAN), 's': lambda: hs(s, x, 94, 2.9), 'v': lambda: ver(s, x, 94, 2.9)}[c](); s.fill(s.rect(x - 3, 67, x + 4, 71), hexc('fffbe8'), lit=False); s.fill(s.rect(x - 2, 68.6, x + 3, 69.4), hexc('c83a3a'), lit=False)
    s.lamps.append((205, 20, 130, hexc('ffdc9a'), .7)); return s

@scene
def king_room():
    """왕의 방: 이백 개의 찻잔, 침대 밑에서 넘친 종이별, 창가의 커다란 사람과 쇠사슬"""
    s = Scene('taleq', 435); s.t = dict(s.t, amb=.66); s.room(bx0=100, bx1=310, by0=6, by1=60, windows=0, floor_kind='planks')
    m = s.rect(176, 12, 236, 52); s.fill(m, hexc('2e2458')); s.fill(m & (s.Y > 40), hexc('4a3a6a')); [star(s, x, y, 1.8) for x, y in ((184, 18), (198, 24), (212, 16), (226, 26), (190, 32))]; [s.glowfill(s.rect(178 + i * 6, 44 + (i * 3) % 5, 180 + i * 6, 46 + (i * 3) % 5), hexc('ffd05a'), 1.0) for i in range(9)]; s.fill(s.rect(174, 10, 238, 12.6) | s.rect(174, 51, 238, 54) | s.rect(205, 12, 207, 52) | s.rect(174, 10, 176.6, 54) | s.rect(235.6, 10, 238, 54), hexc('8a5a3a'))
    s.fill(s.rect(18, 58, 112, 80), hexc('6a4a7a')); s.fill(s.rect(18, 54, 112, 64), hexc('d8c8d8')); s.fill(s.rect(20, 48, 44, 58), hexc('fbf4ec')); s.fill(s.rect(12, 34, 19, 92) | s.rect(110, 50, 116, 92), hexc('8a5a3a')); r = rnd(435); [star(s, r.uniform(18, 124), r.uniform(82, 95), r.uniform(1.6, 2.8), ('ffe27a', 'ffb0c0', 'a8d8f0')[i % 3], .35) for i in range(60)]
    [(s.fill(s.rect(262 + (i % 9) * 15, 88 - (i // 9) * 9, 270 + (i % 9) * 15, 94 - (i // 9) * 9), hexc('f4ece0')), s.fill(s.rect(262 + (i % 9) * 15, 88 - (i // 9) * 9, 270 + (i % 9) * 15, 89.4 - (i // 9) * 9), hexc(('8ab0d0', 'd88a9a', 'a8c08a')[i % 3]))) for i in range(30)]
    king(s, 214, 80, 3.6); s.lamps.append((160, 40, 90, hexc('ffd890'), .7)); fig(s, 148, 97, 3.0, **TAE); fig(s, 176, 98, 3.1, **HAN); return s

@scene
def city_fire():
    """성의 창에서 내려다본 불타는 종이 도시"""
    s = Scene('talen', 437); s.t = dict(s.t, sky=[(0, '3a1c3c'), (34, '8a2c38'), (64, 'e8602c'), (90, 'ffc05a')], amb=.8, ambc=(1.14, .82, .7)); paper_sky(s, 66, 437); r = rnd(437)
    clocktower(s, 300, 70, .95, 11.99); row(s, 70, (10, 48, 86, 124, 162, 212, 252, 322, 360), 437, .9); s.fill(s.rect(0, 68, W, 80), hexc('6a2424')); flames(s, 72, 24, 437, 40); flames(s, 80, 20, 439, 16); s.lamps += [(100, 60, 120, hexc('ff8a3a'), .8), (300, 60, 120, hexc('ff8a3a'), .8)]
    for _ in range(9): x, y = r.uniform(0, W), r.uniform(0, 26); s.fill(s.poly([(x, y), (x + r.uniform(8, 22), y + r.uniform(-3, 3)), (x + r.uniform(4, 14), y + r.uniform(6, 13))]), hexc('2a1420'), .9, lit=False)
    scraps(s, 90, (0, 0, W, 70), 438, 'ffd07a'); s.fill(s.rect(0, 80, W, H), hexc('4a2c2c')); s.fill(s.rect(0, 78, W, 81), hexc('8a5a3a')); s.fill(s.rect(0, 0, 12, H) | s.rect(398, 0, W, H) | s.rect(0, 0, W, 4), hexc('5a3426')); king(s, 330, 97, 3.2); party(s, 110, 98, 3.0, gap=30, order='htsv'); return s

@scene
def dressing_room():
    """분장실: 전구 두른 거울 열 개, 앉은 채 잠든 사람과 안경을 벗은 감사관"""
    s = Scene('taleq', 439); s.room(bx0=70, bx1=340, by0=6, by1=62, windows=0, floor_kind='planks')
    for i in range(7):
        x = 78 + i * 37; s.fill(s.rect(x, 14, x + 30, 48), hexc('8a5a3a')); s.fill(s.rect(x + 3, 17, x + 27, 45), hexc('8aa0b8')); s.fill(s.poly([(x + 4, 44), (x + 14, 18), (x + 19, 18), (x + 9, 44)]), hexc('c8d8e8'), .5); [s.glowfill(s.disc(x + 1.6, 17 + j * 7, 1.4) | s.disc(x + 28.6, 17 + j * 7, 1.4), hexc('fff0c0'), 1.0) for j in range(5)]
    s.lamps += [(x, 32, 60, hexc('ffe8b8'), .45) for x in (100, 170, 240, 310)]; s.fill(s.rect(74, 58, 338, 62), hexc('b87a50')); r = rnd(439); [s.fill(s.rect(82 + i * 13, 53 + i % 3, 86 + i * 13, 58), hexc(('d85a5a', 'f4ece0', '5a8aa8', 'e8b84a')[i % 4])) for i in range(19)]
    [s.fill(s.line([(108 + i * 6, 40 - (i % 3)), (112 + i * 6, 40 - (i % 3))]), hexc('fffff4'), lit=False) for i in range(3)]
    for x in (120, 250, 300): s.fill(s.rect(x - 9, 80, x + 9, 83) | s.rect(x + 7, 64, x + 10, 83) | s.rect(x - 8, 83, x - 6, 95) | s.rect(x + 7, 83, x + 9, 95), hexc('8a3a44'))
    hs(s, 120, 92, 3.0); s.fill(s.rect(127, 76, 136, 88), hexc('f07a3a')); ver(s, 250, 92, 3.0); fig(s, 180, 97, 3.2, **TAE); fig(s, 330, 97, 3.3, **HAN); return s

def stage(s, seed, y=70, col='a82838', back='2a2248'):
    s.fill(s.rect(0, 0, W, y), hexc(back)); s.fill(s.rect(0, 0, W, y) & (s.noise(30, 20, 2, seed=seed) > .6), hexc(back) * 1.25); boards(s, y, '8a5a40'); curtains(s, 78, col)

@scene
def grand_stage():
    """큰 극장의 무대: 사슬에 묶인 왕, 지휘봉을 든 극단장, 상자를 안은 객석"""
    s = Scene('taleq', 441); stage(s, 441, 62); castle(s, 205, 62, .75, col='8a7898'); spot(s, 150, 80, 30, x0=120); spot(s, 262, 78, 26, x0=290); king(s, 205, 72, 2.6); master(s, 262, 80, 3.0); party(s, 118, 84, 2.6, gap=18, order='th'); hs(s, 82, 86, 2.6); ver(s, 336, 86, 2.6); s.fill(s.rect(344, 10, 345.4, 84), hexc('d8b070')); heads(s, 92, 2, 441); return s

@scene
def margin_lines():
    """허공에 뜬 하얀 문장과, 그 밑에서 줄이 그어진 옛 글씨. 뻗은 손"""
    s = Scene('taleq', 443); s.t = dict(s.t, amb=.42); stage(s, 443, 70); r = rnd(443)
    for j in range(7):   # 반듯한 하얀 문장
        y = 12 + j * 8; x = 84
        while x < 330: w = r.uniform(5, 15); s.glowfill(s.rect(x, y, min(x + w, 334), y + 2.2), hexc('f4f8ff'), .5); x += w + 4
    for i in range(18): x = 92 + i * 13.4; s.fill((np.abs(s.X - x - 2 * np.sin(s.Y / 9 + i)) < .5) & (s.Y > 62) & (s.Y < 92), hexc('f4f8ff'), .8, lit=False)
    s.fill(((s.X - 216) / 66) ** 2 + ((s.Y - 40) / 21) ** 2 < 1, hexc('1a1626'), .82, lit=False)
    for i, x in enumerate(range(166, 262, 13)): e = 40 + 2.4 * np.sin(i * 1.9); s.glowfill(s.line([(x, e + 3), (x + 4, e - 5), (x + 7, e + 3)], 1) | s.line([(x + 1, e + 6), (x + 8, e + 5)], 1), hexc('ffcf7a'), .9)
    s.glowfill(s.rect(158, 40, 252, 42), hexc('ff5a5a'), 1.0); m = np.abs(np.maximum(np.abs(s.X - 268), np.abs(s.Y - 41)) - 6) < .8; s.glowfill(m, hexc('ffe8b0'), 1.0); s.lamps.append((216, 40, 90, hexc('ffd890'), .7))
    fig(s, 292, 97, 4.4, **TAE); s.fill(s.line([(286, 69), (274, 47)], 3), hexc('2c3f66')); s.fill(s.disc(273, 45, 2.6), hexc('e6c6ac'), lit=False); heads(s, 98, 1, 443); return s

@scene
def forty_masters():
    """막 뒤에 늘어선 마흔 벌의 붉은 연미복, 그 앞의 흰 머리"""
    s = Scene('taleq', 445); s.t = dict(s.t, amb=.6); stage(s, 445, 66, '7a2030', '1c1834')
    for k, y, n, off in ((1.5, 60, 13, 0), (2.0, 72, 10, 12), (2.7, 86, 7, 0)):
        for i in range(n): x = 16 + off + i * (W - 32) / (n - 1 + (off > 0)); (abs(x - 205) > 26 or k < 2.5) and master(s, x, y, k, arm=None, face=(k > 2.5 and i == 5), hang=not (k > 2.5 and i == 5))
    spot(s, 205, 96, 26); fig(s, 205, 98, 3.9, **HAN, arm='up'); return s

@scene
def curtain_call():
    """커튼콜: 넘어진 광대, 금관을 쓰고 웃는 왕, 일어선 객석"""
    s = Scene('taleq', 447); s.t = dict(s.t, amb=.92); stage(s, 447, 62, back='4a4a88'); [star(s, x, y, 2.6) for x, y in ((104, 30), (134, 22), (166, 34), (250, 24), (282, 36), (308, 26))]; clocktower(s, 340, 62, .8, 12); castle(s, 80, 62, .6)
    s.lamps += [(205, 40, 150, hexc('ffe8b0'), .6)]; king(s, 236, 74, 3.0, 'gold', chain=False); s.fill(s.line([(232, 49), (236, 51), (240, 49)], 1), hexc('8a2a3a'), lit=False)
    s.fill(s.poly([(158, 80), (190, 78), (190, 84), (158, 86)]), hexc('4a9ab0')); s.fill(s.line([(190, 80), (204, 70)], 3) | s.line([(190, 82), (206, 80)], 3), hexc('d85a7a')); s.fill(s.disc(153, 82, 5), hexc('fff4ee')); s.fill(s.disc(153, 82, 5) & (s.X < 153), hexc('8ab0d8')); [s.fill(s.poly([(150, 78), (156, 78), (150 + a * 8, 70)]), hexc('d85a7a' if a < 0 else '5a5aa8')) for a in (-1, 1)]; s.fill(s.line([(160, 80), (164, 66)], 2), hexc('4a9ab0')); s.fill(s.poly([(210, 84), (215, 80), (220, 84)]), hexc('ffd83a'), lit=False); s.glowfill(s.disc(222, 78, 1.8), hexc('ffd85a'), .7)
    master(s, 288, 80, 2.8); fig(s, 312, 82, 2.5, hair='c8c4c0', coat='aab4c0', legs='7a8490', skin='fbeee2'); fig(s, 110, 82, 2.5, hair='e0dcd8', coat='6a7a5a', legs='4a4038', skin='fbeee2'); r = rnd(448)
    for _ in range(90): x, y = r.uniform(70, 340), r.uniform(8, 82); s.fill(s.rect(x, y, x + 2, y + 1.4), hexc(('ff8a8a', 'ffe27a', '8ad0f0', 'fff4f0')[int(r.integers(4))]), lit=False)
    heads(s, 94, 1, 447); [s.fill(s.line([(x, 92), (x + 3 * (-1) ** (x // 26), 82)], 2), hexc('fbeee2')) for x in range(20, W, 26)]; return s

@scene
def crown_steps():
    """막 뒤의 계단: 왕관을 뒤집어 든 왕과 마주 앉은 사람"""
    s = Scene('taleq', 449); s.t = dict(s.t, amb=.6); stage(s, 449, 58, back='241c3c'); [s.fill(s.rect(140 - i * 14, 58 + i * 8, 270 + i * 14, 66 + i * 8), hexc('9a6a4a') * (1 + .06 * i)) for i in range(5)]; [s.fill(s.rect(140 - i * 14, 64.6 + i * 8, 270 + i * 14, 66 + i * 8), hexc('5a3626')) for i in range(5)]
    king(s, 232, 82, 3.6, 'dark', chain=False); s.fill(s.disc(232, 50, 6.8) & (s.Y < 46), hexc('6a5a64')); s.fill(s.rect(221, 30, 243, 45), hexc('241c3c')); s.fill(s.disc(232, 49.6, 7.2) & (s.Y < 46.5), hexc('4a3c4c'), lit=False)
    s.fill(s.poly([(196, 66), (196, 56), (201, 61), (206, 53), (211, 61), (216, 56), (216, 66)]), hexc('f0c04a'), lit=False); s.fill(s.rect(196, 63, 216, 67), hexc('2a2430')); s.fill(s.poly([(209, 56), (216, 56), (216, 61), (211, 61)]), hexc('2a2430')); s.lamps.append((206, 60, 60, hexc('ffdc80'), .9)); s.fill(s.line([(222, 66), (214, 65)], 3), hexc('f4e4d8'))
    fig(s, 168, 93, 3.7, **TAE); s.lamps.append((205, 30, 100, hexc('ffd890'), .5)); return s

@scene
def prompt_box():
    """무대 밑: 작은 구멍과 의자, 하얗게 바래 가는 사람. 마룻장 틈의 빛"""
    s = Scene('taleq', 451); s.t = dict(s.t, amb=.4); s.fill(np.ones((H, W), bool), hexc('4a342c')); [s.fill(s.rect(0, y, W, y + 1), hexc('33231e')) for y in range(10, 84, 12)]; s.fill(s.rect(0, 0, W, 9), hexc('7a5238')); s.fill(s.rect(0, 82, W, H), hexc('3a2822'))
    for x in range(14, W, 27): s.glowfill(s.rect(x, 0, x + 1.6, 9), hexc('ffe0a0'), 1.0); s.rgb += (s.poly([(x, 9), (x + 2, 9), (x + 14, 90), (x + 2, 90)]))[..., None] * hexc('ffe0a0') * .10
    [s.fill(s.rect(x, 9, x + 7, 84), hexc('6a4836')) for x in (60, 150, 330)]; s.fill(s.rect(222, 22, 280, 84), hexc('1c1416')); s.fill(np.abs(np.maximum(np.abs(s.X - 251) - 29, np.abs(s.Y - 53) - 31)) < 1.6, hexc('8a6248')); s.glowfill(s.rect(238, 24, 264, 28), hexc('ffeab8'), 1.0); s.lamps.append((251, 30, 60, hexc('ffe8b8'), 1.0)); s.fill(s.rect(242, 66, 260, 69) | s.rect(258, 48, 261, 69) | s.rect(243, 69, 245, 83) | s.rect(258, 69, 260, 83), hexc('9a6a4a'))
    fig(s, 206, 92, 3.3, hair='dcd8d4', coat='e0585e', legs='4a4448', skin='f8f6f2'); s.fill(s.disc(206, 65, 4.6), hexc('e4e0da'), lit=False); s.fill(s.disc(206, 63, 4.6) & (s.Y < 64), hexc('b0a8a4'), lit=False); s.fill(s.poly([(200, 81), (201, 69), (211, 69), (212, 81)]), hexc('a8323c'), lit=False); s.fill(s.poly([(200, 81), (201, 69), (205, 69), (206, 81)]), hexc('dcd6d0'), lit=False); s.fill(s.poly([(200, 79), (201, 69), (205, 69), (204, 79)]), hexc('f6f4f0'), .85); s.fill(s.line([(201, 76), (212, 82)], 3), hexc('b8b4b0')); scraps(s, 34, (186, 60, 230, 96), 452); s.fill(s.rect(214, 89, 222, 94), hexc('5a3a2a')); fig(s, 150, 97, 3.8, **HAN); return s

@scene
def white_door_city():
    """잠든 종이 도시와 처음 뜬 달, 광장에 선 하얀 문과 떨리는 글자"""
    s = Scene('talen', 453); city(s, 453, stars=20, lit=-.3, hour=12, moon=(92, 22, 9)); s.fill(s.rect(186, 40, 224, 84), hexc('c8d0ec')); s.glowfill(s.rect(190, 44, 220, 84), hexc('eef2ff'), .3); s.lamps.append((205, 60, 100, hexc('dce4ff'), .5)); r = rnd(454)
    for j in range(2):
        x = 128
        while x < 282: w = r.uniform(4, 10); d = 3 if (j == 1 and 180 < x < 250) else 0; s.glowfill(s.rect(x + d, 20 + j * 8, x + w + d, 24 + j * 8), hexc('eaf4ff'), .8); x += w + 3
    s.fill(s.rect(120, 25, 290, 26), hexc('231c4c'), lit=False); dolls(s, [(60, 86, 1.7), (346, 86, 1.7)], 453); party(s, 138, 98, 3.0, gap=26, order='th'); ver(s, 244, 97, 2.9); hs(s, 272, 98, 2.9); return s

@scene
def plaza_cheer():
    """탑을 나온 네 사람과 함성: 65로 바뀐 전광판, 꽃잎처럼 날리는 노란 리본"""
    s = Scene('sp', 455); plaza_base(s); tents(s, [(20, .8), (392, .8)], 74); s.fill(s.rect(262, 10, 326, 44), hexc('1e2430')); s.glowfill(s.rect(265, 13, 323, 41), hexc('16305a'), .3)
    for x0, seg in ((272, 'abcdfg'), (298, 'acdfg')):
        P = dict(a=(0, 0, 14, 3), b=(0, 0, 0, 0), c=(11, 11, 14, 22), d=(0, 19, 14, 22), e=(0, 11, 3, 22), f=(0, 0, 3, 11), g=(0, 9.5, 14, 12.5))
        for q in (seg + 'e' if x0 == 272 else seg): a = P[q]; s.glowfill(s.rect(x0 + a[0], 16 + a[1], x0 + a[2], 16 + a[3]), hexc('ffe27a'), 1.0)
    for y, k, n in ((78, 1.5, 16), (87, 2.1, 11)):
        pts = [(4 + i * (122 / n), y + (i * 5) % 3, k) for i in range(n)] + [(286 + i * (122 / n), y + (i * 7) % 3, k) for i in range(n)]; crowd(s, pts, seed=int(y)); [s.fill(s.line([(x + 1.4 * k, yy - 6.4 * k), (x + 2.4 * k, yy - 10 * k)], 1), hexc('e6c6ac')) for i, (x, yy, _) in enumerate(pts) if i % 2 == 0]
    r = rnd(456); [s.fill(s.poly([(x, y), (x + 4, y - 1.4), (x + 7, y + 1.4), (x + 3, y + 1)]), hexc('ffd83a' if i % 3 else 'ffb8c8'), lit=False) for i, (x, y) in enumerate(zip(r.uniform(0, W, 60), r.uniform(4, 78, 60)))]
    party(s, 160, 96, 3.1, gap=26, order='thsv'); fig(s, 268, 92, 2.8, **HANJ, arm='out'); return s

@scene
def bunsik_night():
    """시장 분식집의 저녁: 떡볶이 철판, 김, 구석의 작은 텔레비전"""
    s = Scene('spn', 457); s.t = dict(s.t, amb=.86, ambc=(1.05, .96, .84), wall='f0dcb0', wall2='d4b888', floor='8a6a52', ceil='c8a878', trim='d84a3a'); s.room(bx0=100, bx1=310, by0=8, by1=60, windows=0, floor_kind='tiles')
    [s.fill(s.rect(112 + i * 26, 16, 132 + i * 26, 28), hexc('fff8e8')) for i in range(4)]; [s.fill(s.rect(115 + i * 26, 19 + j * 3, 129 + i * 26 - j * 3, 20.4 + j * 3), hexc('c83a2c')) for i in range(4) for j in range(3)]; s.fill(s.rect(256, 14, 292, 36), hexc('22242c')); s.glowfill(s.rect(259, 17, 289, 33), hexc('a8c8e8'), .5); s.fill(s.rect(272, 20, 276, 33), hexc('ffffff'), lit=False); s.fill(s.rect(259, 30, 289, 33), hexc('2a4a8a'), lit=False)
    fig(s, 190, 66, 2.6, hair='3a2e30', coat='d84a5a', legs='2a2a34'); s.fill(s.rect(116, 56, 250, 72), hexc('c0c4ca')); s.fill(s.rect(114, 53, 252, 57), hexc('e4e8ec')); s.glowfill(((s.X - 160) / 30) ** 2 + ((s.Y - 54) / 4.4) ** 2 < 1, hexc('e0402a'), .25); r = rnd(457); [s.fill(s.rect(136 + i * 5, 52 + (i * 3) % 4, 141 + i * 5, 54 + (i * 3) % 4), hexc('ffe8d8'), lit=False) for i in range(10)]; [s.fill(s.rect(206 + i * 7, 40, 207 + i * 7, 54), hexc('d8b080')) for i in range(6)]; [s.fill(s.disc(206.5 + i * 7, 48, 2.2), hexc('e8c890')) for i in range(6)]; [wisp(s, x, 48, 16) for x in (144, 162, 178, 216, 236)]
    s.fill(s.poly([(140, 80), (276, 80), (290, 92), (126, 92)]), hexc('d8a070')); s.fill(s.rect(126, 92, 290, 95), hexc('9a6a48')); s.fill(((s.X - 200) / 24) ** 2 + ((s.Y - 85) / 4.4) ** 2 < 1, hexc('f4f0ea')); s.fill(((s.X - 200) / 20) ** 2 + ((s.Y - 85) / 3.2) ** 2 < 1, hexc('e0482c')); [s.fill(s.rect(186 + i * 5, 83 + i % 3, 190 + i * 5, 85 + i % 3), hexc('ffd8c0'), lit=False) for i in range(6)]; [s.fill(s.rect(x, 80, x + 4, 86), hexc('8ad0a8')) for x in (164, 240)]; s.pendant(205, 0, 12, 60, .8)
    fig(s, 124, 96, 3.3, **TAE); hs(s, 300, 96, 3.3); s.fill(s.line([(306, 78), (312, 84)], 3), hexc('fbfbfb'), lit=False); return s

def main():
    import main_kit
    os.makedirs(sys.argv[1], exist_ok=True); only = sys.argv[2:]
    for name, f in S4.items():
        if only and name not in only: continue
        main_kit.SWAP.clear(); f().finish(f'{sys.argv[1]}/{name}.png'); print('ok', name)

if __name__ == '__main__': main()
