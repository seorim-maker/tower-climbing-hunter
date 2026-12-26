# 본 게임 9챕터 장소 그림. 사용: python3 tools/pixel/scenes_main9.py <폴더> [이름 …]
# 한 가지 색으로 묶는다: 크림빛 돌기둥 + 놋쇠 + 푸른 유리. 밤은 짙은 남색 도시에 호박색 등. 서울은 붉은 담장 장미
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main2 import YUAN, JO  # noqa: F401
from scenes_main3 import HANJ, LIN, BAEK, MIN
from scenes_main4 import ver, hs, SOM, clock
from scenes_main5 import chair, grill
from scenes_main6 import fog, water, streak, steam_, boat, rail, sit, LIAM
from scenes_main7 import num, drawers
import kit
S9 = {}
def scene(f): S9[f.__name__] = f; return f

kit.TH.update({
 'nyd': dict(sky=[(0, '4a8cc8'), (34, '8abce0'), (62, 'c8e2ec'), (90, 'f8f0dc')], glow=(300, 12, 'fff4d0', .34), moon=None, stars=0,
             cloud=('c0d4e4', 'ffffff'), haze='c4d6e0', amb=1.0, ambc=(1.02, 1.0, .97), lamp='ffe0a0', win='e4f2fa', sea=('2a5c80', '5a90ac', 'e4f4f8'),
             b1='c8b8a4', b2='8a9cb0', b3='5a6e88', ground='c8bca8', wall='f0e6d4', wall2='dccdb4', floor='b89a74', ceil='f8f2e6', trim='c89a48'),
 'nye': dict(sky=[(0, '2c3f74'), (28, '6a6494'), (50, 'd88a80'), (68, 'f8b478'), (90, 'ffe0a0')], glow=(110, 58, 'ffc070', .44), moon=None, stars=8,
             cloud=('5a5a84', 'ffb090'), haze='b88c90', amb=.84, ambc=(1.04, .93, .88), lamp='ffcc70', win='ffd890', sea=('26385c', '7a6a88', 'ffd090'),
             b1='7a6878', b2='54557a', b3='30365a', ground='8a7a74', wall='d0b89c', wall2='a89080', floor='8a6e58', ceil='4a4456', trim='c89a48'),
 'nyn': dict(sky=[(0, '080e24'), (36, '111c40'), (64, '24305c'), (90, '3a4270')], glow=(205, 60, 'ffb860', .14), moon=None, stars=26,
             cloud=('161f42', '3c4672'), haze='28325c', amb=.6, ambc=(.94, .95, 1.06), lamp='ffcc70', win='ffd888', sea=('0a1228', '1c2a50', 'ffcc80'),
             b1='2e3660', b2='1e274c', b3='121a36', ground='34344a', wall='7a6c64', wall2='584e50', floor='4e4240', ceil='1a1c30', trim='c89a48'),
 'nyi': dict(sky=[(0, '0a1024'), (90, '26305a')], glow=(205, 40, 'ffc870', .1), moon=None, stars=0,
             cloud=('161f42', '3c4672'), haze='3a3a50', amb=.7, ambc=(1.06, .98, .9), lamp='ffd080', win='ffd888', sea=('0a1228', '1c2a50', 'ffcc80'),
             b1='4a4250', b2='30324c', b3='1a1e34', ground='5a4a44', wall='b8a48c', wall2='94806c', floor='7a5c48', ceil='4c4040', trim='c89a48'),
 # 서울, 장미
 'rsd': dict(sky=[(0, '5aa0d8'), (36, '98c8e4'), (64, 'd4e8ea'), (90, 'fdf2dc')], glow=(90, 14, 'fff4d0', .34), moon=None, stars=0,
             cloud=('c8dce8', 'ffffff'), haze='ccdce0', amb=1.0, ambc=(1.03, 1.0, .96), lamp='ffe0a0', win='e8f4fa', sea=('3a6c8c', '78a8b8', 'f0faf8'),
             b1='c8b4a4', b2='98a8b0', b3='66788a', ground='c0b4a4', wall='f0e4d4', wall2='d8c4b0', floor='b09880', ceil='f8f0e6', trim='c83c4c'),
 'rse': dict(sky=[(0, '3c4c84'), (28, '8a70a0'), (50, 'ec9088'), (68, 'fcbc80'), (90, 'ffe4a8')], glow=(96, 58, 'ffc870', .46), moon=None, stars=6,
             cloud=('6a6490', 'ffb494'), haze='c8949a', amb=.84, ambc=(1.05, .93, .88), lamp='ffcc70', win='ffd890', sea=('30406a', '8a7090', 'ffd8a0'),
             b1='8a7078', b2='645c80', b3='3a3c62', ground='94807a', wall='d8b8a4', wall2='b09088', floor='94786a', ceil='4a4460', trim='c83c4c'),
 'rsn': dict(sky=[(0, '0c1230'), (36, '182450'), (64, '30386a'), (90, '4a487a')], glow=(96, 60, 'ff9880', .12), moon=(330, 16, 6), stars=40,
             cloud=('1c264c', '484c7a'), haze='303864', amb=.62, ambc=(.96, .95, 1.06), lamp='ffcc70', win='ffd888', sea=('0c1430', '222e58', 'ffcc80'),
             b1='343a64', b2='222a50', b3='151c3a', ground='3a384e', wall='7a6864', wall2='584c54', floor='504442', ceil='1c1e34', trim='c83c4c'),
})
NAS = dict(hair='1c1a1c', coat='c8ac78', legs='7a6a4c', skin='a8703c')     # 나세르: 모래색 제복, 갈색 목도리
STE = dict(hair='b8ac94', coat='1e2028', legs='16171d', skin='ecccb4')     # 스테판: 검은 군용 외투
NOA = dict(hair='42342c', coat='7a4a2c', legs='34405a', skin='e8c4a4')     # 노아: 가죽 재킷
JAD = dict(hair='d89a48', coat='1e242a', legs='1c2028', skin='d8a070')     # 제이든: 형광 줄 운동복
NAO = dict(hair='1c1c26', coat='2c3850', legs='1e2434', skin='8a5a3c')     # 나오미: 남색 조끼, 완장
BRA = dict(hair='f0c050', coat='f4f4f0', legs='2c3c6c', skin='ecc8a0')     # 브래디: 흰 외투
NRM = dict(hair='9a9ca2', coat='5c5e68', legs='3a3c46', skin='ead0b8')     # 노먼: 회색 정장, 은테 안경
JINW = dict(hair='4a4a4e', coat='20222c', legs='15161c', skin='e0bc9c')
CLA = dict(hair='e8d8a8', coat='f0ece4', legs='d8d0c4', skin='f0d4c0')     # 클라라: 넘겨 묶은 머리, 흰 옷
HAZ = dict(hair='d0ccc4', coat='6a4a5a', legs='4a3a44', skin='e0b898')     # 자료실 사서
CO1, GD, BL, BRK, RO = 'f0e6d4', 'e0b04c', '3a6cb0', 'b0604c', 'd8344c'
def bar_(s, x0, y0, x1, y1, c, a=1.0, lit=True): s.fill(s.rect(x0, y0, x1, y1), hexc(c), a, lit=lit)
def ell(s, x, y, a, b): return ((s.X - x) / a) ** 2 + ((s.Y - y) / b) ** 2 < 1
def nas(s, x, y, k, **kw): fig(s, x, y, k, **NAS, **kw); s.fill(s.rect(x - 1.5 * k, y - 7 * k, x + 1.5 * k, y - 6.2 * k), hexc('8a6238')); s.fill(s.rect(x - 1 * k, y - 7.6 * k, x + 1 * k, y - 6.9 * k), hexc('241c1c'))
def ste(s, x, y, k, **kw): fig(s, x, y, k, **STE, **kw); s.fill(ell(s, x, y - 6.8 * k, 2 * k, .7 * k), hexc('34363e'))
def noa(s, x, y, k, **kw): fig(s, x, y, k, **NOA, **kw); s.fill(s.rect(x - .4 * k, y - 6.8 * k, x + .3 * k, y - 4 * k), hexc('24262c'))
def jad(s, x, y, k, **kw): fig(s, x, y, k, **JAD, **kw); s.fill(s.rect(x - 1.7 * k, y - 6 * k, x + 1.7 * k, y - 5.6 * k) | s.rect(x - 1.2 * k, y - .6 * k, x - .1 * k, y) | s.rect(x + .2 * k, y - .6 * k, x + 1.3 * k, y), hexc('b8f040'), lit=False)
def nao(s, x, y, k, **kw): fig(s, x, y, k, **NAO, **kw); s.fill(s.rect(x - 1.8 * k, y - 5.8 * k, x - 1 * k, y - 4.9 * k), hexc('f0a030'))
def bra(s, x, y, k, **kw): fig(s, x, y, k * 1.08, **BRA, **kw); s.fill(s.rect(x - .3 * k, y - 7.2 * k, x + .3 * k, y - 3.6 * k), hexc('3a5cb0')); s.fill(s.rect(x - 1.7 * k, y - 7.4 * k, x - .8 * k, y - 6.9 * k) | s.rect(x + .9 * k, y - 7.4 * k, x + 1.7 * k, y - 6.9 * k), hexc(GD))
def nrm(s, x, y, k, **kw): fig(s, x, y, k, **NRM, **kw); s.fill(s.rect(x - .3 * k, y - 6.8 * k, x + .3 * k, y - 5 * k), hexc('f8f8f4')); s.fill(s.rect(x - 1 * k, y - 8.2 * k, x + 1.1 * k, y - 7.9 * k), hexc('d8dce4'), lit=False)
def cla(s, x, y, k, **kw): fig(s, x, y, k, **CLA, **kw); s.fill(s.disc(x + 1.2 * k, y - 8.8 * k, .8 * k), hexc('e8d8a8'))
def minj(s, x, y, k, **kw): fig(s, x, y, k, **MIN, **kw); s.fill(s.rect(x - 1.2 * k, y - 8.4 * k, x + 1.2 * k, y - 7.9 * k), hexc('d8dce4'), lit=False)

def nytower(s, x, w=15, top=-4, base=56, ring=True):
    """강에서 솟은 크림빛 돌 탑: 금빛 등이 층마다 한 줄"""
    night = s.t['amb'] < .9; m = s.poly([(x - w * .5, base), (x - w * .5, base * .62), (x - w * .4, base * .6), (x - w * .4, base * .26), (x - w * .3, base * .24), (x - w * .3, top), (x + w * .3, top), (x + w * .3, base * .24), (x + w * .4, base * .26), (x + w * .4, base * .6), (x + w * .5, base * .62), (x + w * .5, base)])
    s.rgb += (np.clip(1 - np.abs(s.X - x) / (w * 3), 0, 1) ** 2 * (s.Y < base))[..., None] * hexc('ffe8b0') * (.10 if not night else .22)
    s.fill(m, hexc('f8f0dc') if not night else hexc('d8c8b0'), lit=False); s.fill(m & (s.X > x + w * .1), hexc('d8ccb4') if not night else hexc('a08c80'), .9, lit=False); s.fill(m & ((s.X - x).astype(int) % 3 == 0), hexc('e4d8c0') if not night else hexc('b8a490'), .5, lit=False)
    for y in np.arange(base - 4, top, -5.0): s.fill(m & (np.abs(s.Y - y) < .5), hexc('e0b04c') if not night else hexc('ffd070'), .9, lit=False)
    if night: s.emis = np.where(m[..., None], hexc('c8a868') * .32, s.emis)
    if ring: [s.fill(np.abs(np.hypot((s.X - x) / (w * q), (s.Y - base) / 2.2) - 1) < .16, hexc('fff4d8'), a, lit=False) for q, a in ((.9, .9), (1.5, .5))]

def sky_ny(s, base, seed=1, hz=.4, big=1.0, wins=60, x0=0, x1=W, gap=None, col='b2'):
    """층계 모양 고층 건물이 줄지어 선 도시. gap: 비워 둘 구간"""
    r = rnd(seed); x = x0; night = s.t['amb'] < .9; tot = np.zeros((H, W), bool)
    while x < x1:
        w = r.integers(9, 21); h = r.uniform(.35, 1) ** 1.3 * base * .8 * big
        if gap and gap[0] < x + w / 2 < gap[1]: h *= .3
        c = s.haze(hz + r.uniform(-.1, .1))(col if r.random() < .7 else 'b1'); m = s.rect(x, base - h, x + w, base)
        if h > base * .34: m |= s.rect(x + w * .2, base - h * 1.12, x + w * .8, base - h) | s.rect(x + w * .36, base - h * 1.2, x + w * .64, base - h); (r.random() < .35) and s.fill(s.rect(x + w * .49, base - h * 1.38, x + w * .55, base - h * 1.18), c, lit=False)
        s.fill(m, c, lit=False); s.fill(m & (s.X > x + w * .62), c * .84, lit=False); s.fill(m & ((s.X - x).astype(int) % 3 == 1) & (s.Y.astype(int) % 3 == 0), (s.C('win') if night else c * 1.18), .16 if night else .5, lit=False); tot |= m; x += w - r.integers(0, 3)
    if night: lit_windows(s, tot, wins, seed + 3, .55)
    return tot

def pillars(s, x0, x1, n, y0, y1, w=7, col=CO1, shade=.78):
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1); bar_(s, x - w / 2, y0, x + w / 2, y1, col); s.fill(s.rect(x + w * .12, y0, x + w / 2, y1), hexc(col) * shade); [s.fill(s.rect(x - w / 2 + a * w / 4, y0, x - w / 2 + a * w / 4 + .7, y1), hexc(col) * .86, .7) for a in (1, 2, 3)]
        s.fill(s.rect(x - w * .7, y0 - 2, x + w * .7, y0 + 1) | s.rect(x - w * .72, y1 - 2, x + w * .72, y1 + 1), hexc(col) * 1.05); bar_(s, x - w * .7, y0 + .4, x + w * .7, y0 + 1, GD)

def flags(s, x0, x1, y, n, seed=1, h=9, k=1.0):
    r = rnd(seed); C = ['c83c3c', '3a6cb0', '4a9a5c', 'f0c040', 'f4f4f0', '2c3c6c', 'e08038']
    for i in range(n): x = x0 + (x1 - x0) * i / max(1, n - 1); a, b, c = r.permutation(7)[:3]; bar_(s, x, y, x + .8, y + h * 2, 'c8b080'); [s.fill(s.rect(x + 1, y + j * h * .28 * k, x + 1 + 7 * k, y + (j + 1) * h * .28 * k), hexc(C[int(q)])) for j, q in enumerate((a, b, c))]

def hq_wall(s, y0, y1, col=CO1, seed=1, lines=9):
    s.fill(s.rect(0, y0, W, y1), hexc(col)); [s.fill(s.rect(0, y, W, y + .8), hexc(col) * .88, .7) for y in range(int(y0) + 4, int(y1), lines)]; [s.fill(s.rect(x + (j % 2) * 15, y, x + (j % 2) * 15 + .8, y + lines), hexc(col) * .9, .6) for j, y in enumerate(range(int(y0) + 4, int(y1), lines)) for x in range(4, W, 30)]
def carpet(s, y, col='8a3040', w0=60, w1=150, cx=205): m = s.poly([(cx - w0, y), (cx + w0, y), (cx + w1, H), (cx - w1, H)]); s.fill(m, hexc(col)); s.fill((np.abs(np.abs(s.X - cx) - (w0 + (w1 - w0) * (s.Y - y) / (H - y)) + 4) < 1) & (s.Y > y), hexc(GD)); return m
def floor_(s, y, c='b89a74', kind='tile'):
    m = s.rect(0, y, W, H); s.fill(m, s.vgrad([(y, hexc(c) * 1.08), (H, hexc(c) * .88)]))
    if kind == 'tile': u = (s.X - 205) / np.maximum(s.Y - y + 14, 1) * 6; v = 90 / np.maximum(s.Y - y + 14, 1); s.fill(m & ((np.floor(u) + np.floor(v * 2)) % 2 == 0), hexc(c) * 1.16, .8)
    else: [s.fill(s.line([(205 + i * 22, y), (205 + i * 46, H)], 1) & m, hexc(c) * .74, .7) for i in range(-10, 11)]
    s.fill(s.rect(0, y, W, y + 1), hexc(c) * .6)
def fchair(s, x, y, k=1.0, col='4a7ab0', d=1): chair(s, x, y, k, col) if d > 0 else (s.fill(s.line([(x - 5 * k, y), (x + 4 * k, y - 9 * k)], 1) | s.line([(x + 5 * k, y), (x - 4 * k, y - 9 * k)], 1), hexc('9aa4b0')), bar_(s, x - 6 * k, y - 9 * k, x + 6 * k, y - 7 * k, col), bar_(s, x + 4.4 * k, y - 17 * k, x + 6 * k, y - 8 * k, '9aa4b0'), bar_(s, x + 4 * k, y - 18 * k, x + 6.4 * k, y - 11 * k, col))
def stars_(s, y0, y1, n, seed): r = rnd(seed); [s.fill(s.rect(x, y, x + 1, y + 1), hexc('ffe8b0'), .8, lit=False) for x, y in zip(r.uniform(0, W, n), r.uniform(y0, y1, n))]
def boxm(s, x, y, w, h, c='c89a64', tag=True): bar_(s, x, y - h, x + w, y, c); s.fill(s.rect(x, y - h, x + w, y - h + 1.2), hexc(c) * 1.2); s.fill(s.rect(x + w * .44, y - h, x + w * .56, y), hexc(c) * .82); tag and bar_(s, x + w * .1, y - h * .62, x + w * .36, y - h * .3, 'fbf6e8')

# ================================================================ 이야기
@scene
def ny_arrival_morning():
    """기둥이 많은 건물 앞 선착장: 강 한복판의 탑, 깃발, 계단 아래 접이의자 둘"""
    s = Scene('nyd', 2001); s.sky(horizon=56, cloud_y=(12, 32)); sky_ny(s, 54, 2002, .5, .8, gap=(80, 130), x1=230); water(s, 53, H, 2003); nytower(s, 104, 18, -4, 58); [streak(s, 104, 62, 8, 8, 'fff0d0', .6)]
    # 본부: 오른쪽
    s.fill(s.poly([(214, 30), (312, 6), (W, 6), (W, 76), (214, 76)]), hexc('e4d8c0')); s.fill(s.poly([(208, 31), (312, 4), (W, 4), (W, 12), (314, 12), (210, 37)]), hexc('f8f0dc')); s.fill(s.poly([(214, 37), (314, 13), (W, 13), (W, 16), (314, 16), (214, 39)]), hexc(GD))
    for i in range(9): x = 224 + i * 23; y0 = 36 - i * 3.2 if i < 5 else 17; y0 = max(17, y0); bar_(s, x + 8, y0, x + 18, 74, '7a8aa0'); s.fill(s.rect(x + 9, y0 + 8, x + 17, 60), hexc('b8dcf0'), lit=False); bar_(s, x, y0, x + 8, 76, 'fbf4e4'); bar_(s, x + 5, y0, x + 8, 76, 'cdc0a6'); bar_(s, x - 1, y0, x + 9, y0 + 2, 'ffffff')
    [s.fill(s.poly([(196 - i * 7, 76 + i * 3), (W, 76 + i * 3), (W, 80 + i * 3), (196 - i * 7, 80 + i * 3)]), hexc('f4ead4') * (1 - (i % 2) * .1)) for i in range(6)]; flags(s, 206, 214, 44, 2, 2004); s.fill(s.poly([(0, 88), (170, 88), (150, H), (0, H)]), hexc('a08868')); [bar_(s, 0, y, 166, y + .8, '806a4c') for y in (91, 95, 99)]; bar_(s, 0, 87, 172, 89, 'd0b890')
    s.fill(s.rect(154, 92, W, H), hexc('d0c4ac')); s.fill(s.rect(154, 92, W, H) & (((s.X + s.Y * 1.4).astype(int) % 26) == 0), hexc('b0a488'), .7)
    boat(s, 44, 84, .9, 1, '3a6cb0', lamps=False); fchair(s, 306, 95, .95, '4a7ab0'); fchair(s, 334, 95, .95, '4a7ab0', -1); noa(s, 306, 95, 2.0); bar_(s, 299, 84, 313, 91, 'fffdf4'); [bar_(s, 301, y, 311, y + .8, '5a5a6a') for y in (86, 88)]
    ver(s, 262, 99, 3.0); minj(s, 238, 100, 2.9); bar_(s, 243, 85, 249, 90, 'fffdf4'); fig(s, 206, 100, 3.0, **TAE, sword=True); fig(s, 180, 101, 3.05, **HAN); bar_(s, 189, 91, 197, 100, '4a4a58'); return s

def steelroom(seed, hole=False):
    s = Scene('nyi', seed); s.t = dict(s.t, amb=.84, ambc=(.98, 1.0, 1.04)); s.fill(np.ones((H, W), bool), hexc('8a96a2')); [bar_(s, x, 0, x + 1.4, 72, '66727e') for x in range(20, W, 46)]; [bar_(s, 0, y, W, y + 1, '7a8692') for y in (22, 46)]; [s.fill(s.disc(x + a, y + b, .8), hexc('b8c4cc')) for x in range(20, W, 46) for y in (22, 46) for a, b in ((-4, -3), (5, -3), (-4, 4), (5, 4))]
    s.fill(s.rect(0, 0, W, 5), hexc('4a5662')); [s.glowfill(s.rect(x, 3, x + 40, 5), hexc('f0f8ff'), .9) for x in (40, 180, 320)]; s.lamps += [(x, 6, 90, hexc('e8f4ff'), .5) for x in (60, 200, 340)]; floor_(s, 72, '6a7682', 'tile'); bar_(s, 0, 70, W, 73, 'e0b04c'); [s.fill(s.poly([(x, 70), (x + 5, 70), (x + 2, 73), (x - 3, 73)]), hexc('2a2c34')) for x in range(0, W, 11)]; s.indoor = True; return s
def board_(s, x, y, w, h, zero='0', c='ff9a40'): bar_(s, x - 2, y - 2, x + w + 2, y + h + 2, '2a2e38'); bar_(s, x, y, x + w, y + h, '10141c'); num(s, '2', x + 8, y + 4, 2, c, .9); num(s, zero, x + w - 20, y + 4, 2, c, .9); [s.fill(s.rect(x + 18 + i * 4, y + 6, x + 20 + i * 4, y + 12), hexc(c), .6, lit=False) for i in range(int((w - 44) / 4))]
def target(s, x, y, k=1.0, tilt=0):
    """표준 위협: 네모난 몸, 둥근 과녁 얼굴, 명찰"""
    bar_(s, x - 12 * k, y - 12 * k, x - 4 * k, y, '3a424e'); bar_(s, x + 4 * k, y - 12 * k, x + 12 * k, y, '3a424e'); bar_(s, x - 17 * k, y - 42 * k, x + 17 * k, y - 11 * k, 'd8d0bc'); s.fill(s.rect(x + 7 * k, y - 42 * k, x + 17 * k, y - 11 * k), hexc('b0a890')); bar_(s, x - 26 * k, y - 40 * k, x - 18 * k, y - 18 * k, '6a7480'); bar_(s, x + 18 * k, y - 40 * k, x + 26 * k, y - 18 * k, '56606c'); [s.fill(s.disc(x + a * k, y - 16 * k, 5 * k), hexc('3a424e')) for a in (-22, 22)]
    for q, c in ((15, 'c83c3c'), (11.4, 'fbf6e8'), (7.8, 'c83c3c'), (4.2, 'fbf6e8'), (1.8, 'c83c3c')): s.fill(s.disc(x + tilt, y - 54 * k, q * k), hexc(c))
    bar_(s, x - 11 * k, y - 34 * k, x + 11 * k, y - 25 * k, 'ffffff'); bar_(s, x - 11 * k, y - 34 * k, x + 11 * k, y - 32 * k, '3a6cb0'); [bar_(s, x - 8 * k, y - (30.4 - i * 2.4) * k, x + (8 - i * 4) * k, y - (29.4 - i * 2.4) * k, '4a4a58') for i in range(2)]

@scene
def ny_examroom():
    """지하 4층 시험장: 강철 상자 같은 방, 전광판, 과녁 얼굴의 ‘표준 위협’"""
    s = steelroom(2011); board_(s, 150, 8, 116, 18); target(s, 208, 80, .92); [s.fill(s.poly([(a, 80), (a + 5, 80), (a + 1, 88), (a - 5, 88)]), hexc('2c343e')) for a in range(170, 250, 12)]; [bar_(s, 330 + i * 0, 30 + i * 6, 392, 34 + i * 6, 'e8e0cc') for i in range(5)]; [bar_(s, 334, 31.4 + i * 6, 334 + 40 - i * 5, 32.4 + i * 6, '6a7480') for i in range(5)]
    ver(s, 306, 97, 3.0); bar_(s, 311, 80, 319, 87, 'a04040'); jad(s, 352, 98, 3.2, arm='up'); nao(s, 384, 97, 3.1); fig(s, 122, 99, 3.2, **TAE, sword=True); fig(s, 88, 100, 3.25, **HAN); [desk(s, x, x + 26, 88, 9, papers=True, seed=i) for i, x in enumerate((20, 50))]; return s

@scene
def ny_exam_hole():
    """벽에 난 구멍 너머로 보이는 지하 구내식당: 국자를 든 요리사들, 김이 오르는 솥"""
    s = steelroom(2021); board_(s, 20, 8, 104, 18, '1', 'ffe070'); cx, cy = 226, 44; a = np.arctan2(s.Y - cy, s.X - cx); q = np.hypot((s.X - cx) / 1.5, s.Y - cy); hole = q < 31 + 4 * np.sin(a * 7) + 3 * np.sin(a * 13 + 1); rim_ = q < 35 + 4 * np.sin(a * 7) + 3 * np.sin(a * 13 + 1); m = rim_ & (s.Y < 80); s.fill(m, hexc('4a5662')); s.fill(m & (s.noise(4, 3, 2, seed=2022) > .55), hexc('b0bcc4'))
    keep = s.rgb.copy(), s.emis.copy(), s.lit.copy(); s.fill(hole, hexc('c8a870')); s.fill(hole & (s.Y > 50), hexc('a87c4c')); s.fill(hole & (s.Y < 22), hexc('b88850')); [s.fill(s.rect(x, 14, x + .8, 26), hexc('5a4a3a')) or s.glowfill(s.rect(x - 4, 25, x + 5, 28), hexc('ffd890'), .5) for x in (200, 252)]
    bar_(s, 180, 56, 280, 60, 'f0f0ec'); bar_(s, 180, 60, 280, 78, 'a8b4bc'); [s.fill(ell(s, x, 55, 11, 5), hexc('8a96a2')) or s.fill(ell(s, x, 52, 10, 2), hexc(c)) or steam_(s, x, 48, 5, .55) for x, c in ((204, 'a0522a'), (230, 'e0a040'), (256, '7a9a4a'))]; [fig(s, x, 58 + 3, 2.6, hair='f8f8f4', coat='f8f8f4', legs='f8f8f4', skin=c, arm='up') or bar_(s, x - 4, 32, x + 4, 38, 'ffffff') for x, c in ((216, 'c8906a'), (244, 'ecc8a8'))]; bar_(s, 180, 60, 280, 62, 'd0d8dc')
    for q_, z in zip((s.rgb, s.emis, s.lit), keep): q_[~hole] = z[~hole]
    s.lamps.append((cx, cy, 80, hexc('ffdc98'), .3)); r = rnd(2023); [s.fill(s.poly([(x, y), (x + w, y - w * .7), (x + w * 1.7, y)]), hexc(['8a96a2', '5a6672', 'b0bcc4'][i % 3])) for i, (x, y, w) in enumerate(zip(r.uniform(160, 290, 20), r.uniform(78, 88, 20), r.uniform(2, 6, 20)))]; [s.fill(s.disc(x, y, 10 + i * 2), hexc('e8e0d0'), .22, lit=False) for i, (x, y) in enumerate(((160, 74), (292, 72), (176, 82)))]
    s.fill(s.disc(148, 88, 9), hexc('c83c3c')); s.fill(s.disc(148, 88, 6), hexc('fbf6e8')); s.fill(s.disc(148, 88, 3), hexc('c83c3c')); ver(s, 304, 97, 3.0); jad(s, 344, 98, 3.2, arm='out'); nao(s, 380, 97, 3.1); fig(s, 104, 99, 3.2, **TAE, sword=True); fig(s, 70, 100, 3.25, **HAN); return s

@scene
def ny_archive_night():
    """지하 3층 자료실: 벽을 다 차지한 서랍장, 초록 갓 스탠드, 사서와 봉투 하나"""
    s = Scene('nyi', 2031); s.t = dict(s.t, amb=.44); s.fill(np.ones((H, W), bool), hexc('4a3c34')); drawers(s, 8, 6, 402, 74, 11, 7.4, 2032, .012, '8a6440'); [bar_(s, x, 0, x + 4, 76, '3a2a20') for x in (4, 104, 204, 304, 402)]; bar_(s, 0, 0, W, 6, '3a2a20'); bar_(s, 0, 5, W, 6.6, GD); floor_(s, 76, '5a4436', 'plank')
    s.fill(s.line([(336, 4), (322, 84)], 2) | s.line([(350, 4), (340, 84)], 2), hexc('a87c4c')); [bar_(s, 334 - i * 1.3, 10 + i * 8, 350 - i * 1.2, 11.4 + i * 8, 'a87c4c') for i in range(9)]
    o_ = s.rect(147, 40, 170, 47); s.fill(o_, hexc('d8a468')); bar_(s, 147, 46, 170, 50, '2a1c14'); bar_(s, 150, 34, 167, 41, 'e8d0a0'); bar_(s, 161, 35.4, 165, 38.6, 'c83c3c'); s.lamps.append((158, 40, 40, hexc('fff0c0'), .9))
    bar_(s, 236, 80, 318, 84, '9a6a40'); bar_(s, 240, 84, 314, 98, '6a4428'); bar_(s, 262, 70, 263.4, 80, GD); s.glowfill(s.poly([(252, 70), (256, 64), (270, 64), (274, 70)]), hexc('4ac080'), .6); s.lamps.append((263, 74, 90, hexc('ffd890'), 1.4)); s.fill(s.poly([(286, 80), (296, 72), (306, 72), (300, 80)]), hexc('f4ecd8')); fig(s, 292, 82, 2.7, **HAZ); s.fill(s.disc(292, 57, 2.2), hexc('d0ccc4')); bar_(s, 278, 76, 300, 80, 'f4ecd8'); [bar_(s, 240, 80 - i * 2, 250, 81.4 - i * 2, c) for i, c in enumerate(('a04040', '3a6cb0', 'c8b080', '4a7a5c'))]
    fig(s, 186, 98, 3.4, **TAE, sword=True, arm='out'); s.indoor = True; return s

@scene
def ny_hotel_night():
    """영빈관의 밤: 창 너머 도시와 탑, 켜진 스탠드, 책상 위의 원고와 찻잔"""
    s = Scene('nyn', 2041); s.t = dict(s.t, amb=.62); s.fill(np.ones((H, W), bool), hexc('6a5450')); keep = None; w_ = s.rect(98, 6, 282, 66); k0 = s.rgb.copy(), s.emis.copy(), s.lit.copy(); s.sky(horizon=60, cloud_y=(16, 30)); sky_ny(s, 62, 2042, .3, .95, 150, gap=(150, 178)); nytower(s, 164, 15, -4, 66, False)
    for a, b in zip((s.rgb, s.emis, s.lit), k0): a[~w_] = b[~w_]
    [bar_(s, x, 4, x + 3, 68, 'd8c4a4') for x in (96, 188, 280)]; bar_(s, 94, 3, 286, 6, 'd8c4a4'); bar_(s, 94, 66, 286, 70, 'e8d8b8'); [s.fill(s.poly([(x, 2), (x + 26 * d, 2), (x + 15 * d, 40), (x + 22 * d, 80), (x, 80)]), hexc('8a3c48')) or [s.fill(s.line([(x + a * d, 2), (x + a * d * .7, 80)], 1), hexc('6a2834')) for a in (6, 13, 20)] for x, d in ((74, 1), (308, -1))]
    [bar_(s, x, 6, x + .8, 74, '7e6660') for x in range(6, 74, 12)]; [bar_(s, x, 6, x + .8, 74, '7e6660') for x in range(312, W, 12)]; bar_(s, 0, 74, W, 76, '3c2c2c'); floor_(s, 78, '6a4a40', 'plank'); s.fill(s.poly([(70, 86), (330, 86), (360, H), (40, H)]), hexc('3c4a70')); s.fill(s.poly([(80, 88), (320, 88), (336, 99), (64, 99)]), hexc('4c5c86'))
    bar_(s, 128, 78, 262, 82, 'a8744a'); [bar_(s, x, 82, x + 5, 100, '7a5032') for x in (132, 252)]; bar_(s, 132, 82, 257, 86, '8a5c3a'); bar_(s, 234, 60, 236, 78, GD); s.glowfill(s.poly([(222, 62), (228, 50), (242, 50), (248, 62)]), hexc('ffdc90'), 1.1); s.lamps.append((235, 66, 120, hexc('ffcc80'), 1.4)); s.fill(s.poly([(164, 78), (170, 72), (204, 72), (208, 78)]), hexc('fbf4e0')); [s.fill(s.line([(172 - i, 73.4 + i * 1.4), (202, 73.4 + i * 1.4)], 1), hexc('8a7a6a')) for i in range(3)]; s.fill(s.poly([(144, 78), (146, 74.6), (160, 74.6), (161, 78)]), hexc('f0e4c8')); bar_(s, 214, 73, 220, 78, 'f4f0e8'); steam_(s, 217, 71, 4, .4)
    bar_(s, 330, 58, W, 62, 'c8a468'); bar_(s, 336, 72, W, 92, 'f4ecdc'); bar_(s, 336, 80, W, 94, '3c5488'); s.fill(ell(s, 360, 71, 16, 5), hexc('ffffff')); s.fill(ell(s, 396, 71, 16, 5), hexc('ffffff')); bar_(s, 356, 77, 360, 79, '6a3a2a'); bar_(s, 20, 62, 52, 92, '7a5032'); bar_(s, 23, 66, 49, 76, '8f6440'); bar_(s, 23, 79, 49, 89, '8f6440'); [s.fill(s.disc(36, y, 1.2), hexc(GD)) for y in (71, 84)]; bar_(s, 30, 54, 42, 62, 'fbf6e8'); bar_(s, 30, 54, 42, 56, 'c83c3c'); s.indoor = True; return s

@scene
def ny_bar_night():
    """영빈관 1층 바: 낮은 천장, 피아노, 창가 자리의 흰 장미와 떨어진 꽃잎"""
    s = Scene('nyi', 2051); s.t = dict(s.t, amb=.5); s.fill(np.ones((H, W), bool), hexc('5a3830')); [bar_(s, x, 0, x + 1, 74, '6e483c') for x in range(4, W, 16)]; bar_(s, 0, 0, W, 8, '3a2420'); bar_(s, 0, 8, W, 9.4, GD); glass_wall(s, 236, 14, 386, 62, 3, None, 44, 2052, 'c8a468', True); floor_(s, 78, '5a3c30', 'plank')
    bar_(s, 0, 16, 104, 60, '3a2420'); r = rnd(2053); [bar_(s, 5 + i * 6.1, y - h, 9 + i * 6.1, y, c) for y in (30, 44, 58) for i, (h, c) in enumerate(zip(r.uniform(7, 12, 16), r.choice(['c88a3c', '4a8a6a', 'b84a3c', 'e8dcc0', '6a8ab8', '8a5a2c'], 16)))]; [bar_(s, 0, y, 104, y + 1.6, 'b88448') for y in (30, 44, 58)]; bar_(s, 0, 66, 122, 70, 'c88c50'); bar_(s, 0, 70, 118, 92, '7a4a34'); [bar_(s, x, 73, x + 16, 89, '8a5840') for x in (6, 30, 54, 78, 98)]; [s.fill(ell(s, x, 82, 7, 2), hexc('a83c40')) or bar_(s, x - 1, 84, x + 1, 98, 'c8b080') for x in (40, 76)]; s.lamps += [(50, 30, 70, hexc('ffc070'), 1.0)]
    s.fill(s.poly([(136, 78), (136, 52), (164, 46), (206, 50), (214, 60), (214, 78)]), hexc('1c1a24')); s.fill(s.poly([(140, 52), (166, 30), (204, 40), (204, 51), (166, 47)]), hexc('2c2a38')); bar_(s, 132, 66, 160, 69, 'f8f4e8'); [bar_(s, x, 66, x + 1, 67.6, '1c1a24') for x in range(134, 160, 3)]; [bar_(s, x, 78, x + 2, 90, '1c1a24') for x in (140, 208)]; bar_(s, 128, 80, 146, 83, '8a3040')
    [s.fill(s.rect(x, 9, x + .8, 24), hexc('2a1c18')) or s.glowfill(s.poly([(x - 6, 29), (x - 3, 24), (x + 4, 24), (x + 7, 29)]), hexc('ffc870'), .9) or s.lamps.append((x, 32, 80, hexc('ffc070'), 1.0)) for x in (122, 222, 312)]
    s.fill(ell(s, 312, 82, 30, 5), hexc('e8dcc8')); bar_(s, 310, 86, 314, 98, 'b08850'); s.fill(ell(s, 312, 99, 12, 2), hexc('8a6438')); bar_(s, 310, 70, 314, 80, 'c8dce8'); s.fill(s.line([(312, 72), (312, 64)], 1), hexc('4a8a5c')); s.fill(s.disc(312, 61, 4), hexc('ffffff')); s.fill(s.disc(311, 60, 1.6), hexc('e0e0e8')); [s.fill(ell(s, x, y, 2, 1), hexc('ffffff'), lit=False) for x, y in ((302, 82), (322, 83), (328, 80))]; [s.fill(s.poly([(x - 2.4, 74), (x + 2.4, 74), (x, 78)]), hexc('d8ecf4')) or bar_(s, x - .4, 78, x + .4, 81, 'd8ecf4') for x in (296, 332)]
    cla(s, 350, 98, 3.3); bar_(s, 342, 78, 360, 84, '7a3038', .0); fig(s, 268, 99, 3.35, **HAN); s.indoor = True; return s

def plenary(theme, seed):
    s = Scene(theme, seed); night = theme != 'nyd'; k = .5 if night else 1.0; s.fill(np.ones((H, W), bool), hexc('e4d6bc') * (1 if not night else .9)); [s.fill(s.poly([(205 + a * 26, 0), (205 + a * 26 + 12, 0), (205 + a * 20 + 9, 34), (205 + a * 20, 34)]), hexc('f8f0dc')) for a in range(-9, 9)]
    s.fill(s.poly([(120, 0), (290, 0), (276, 12), (134, 12)]), hexc('bcdcf0') if not night else hexc('26305c'), lit=False); [bar_(s, x, 0, x + 1, 12, GD) for x in range(136, 280, 18)]
    s.fill(ell(s, 205, 28, 24, 19), hexc('3a6cb0')); s.fill(np.abs(np.hypot((s.X - 205) / 24, (s.Y - 28) / 19) - 1) < .07, hexc(GD)); [s.fill(np.abs(np.hypot((s.X - 205) / q, (s.Y - 28) / 15) - 1) < .06, hexc('d8e8f4'), .8) for q in (6, 13, 19)]; s.fill(ell(s, 205, 28, 19, 15) & (np.abs(s.Y - 28) < .6), hexc('d8e8f4')); bar_(s, 203.6, 11, 206.6, 46, 'fff4d8')
    pillars(s, 16, 146, 5, 8, 52, 8); pillars(s, 264, 394, 5, 8, 52, 8); bar_(s, 0, 50, W, 53, 'c8b48c'); return s, night
def desks(s, seats=True, seed=1, cups='down'):
    r = rnd(seed); C = ['8a5a3c', '7a4e34', '94643f']
    for j, (y, rad, n) in enumerate(((62, 118, 13), (74, 158, 15), (87, 204, 15))):
        for i in range(n):
            t = (i / (n - 1) - .5) * 2; x = 205 + t * rad; yy = y + (1 - t * t) * 6; w = 7.4 + j * 1.5
            if abs(t) < .06 and j == 0: pass
            bar_(s, x - w, yy - 2, x + w, yy + .2, 'c89464'); bar_(s, x - w, yy, x + w, yy + 5 + j * 2, C[(i + j) % 3]); bar_(s, x - 3, yy - 4, x + 3, yy - 2, 'fbf6e8')
            if seats: fig(s, x + r.uniform(-1, 1), yy - 1, 1.15 + j * .22, hair=['1c1a20', '5a4030', '8a8a90', 'c8a868', '2a2a34'][int(r.integers(5))], coat=['2c3450', '4a4a58', '3a5848', '6a3a40', '7a6a54', 'e8e0d0'][int(r.integers(6))], skin=['e8c4a4', '8a5a3c', 'c89068', 'f0d4bc'][int(r.integers(4))]); bar_(s, x - w, yy - 2, x + w, yy + .2, 'c89464'); bar_(s, x - w, yy, x + w, yy + 5 + j * 2, C[(i + j) % 3]); bar_(s, x - 3, yy - 3.6, x + 3, yy - 1.6, 'fbf6e8')

@scene
def ny_plenary_day():
    """대회의장: 반원으로 놓인 일흔 개의 책상, 단 위의 모래색 제복, 3:00에서 줄어드는 시계"""
    s, _ = plenary('nyd', 2061); floor_(s, 54, 'a83c44', 'none_'); s.fill(s.rect(0, 54, W, H), hexc('a04450')); bar_(s, 160, 48, 250, 60, '8a5a3c'); bar_(s, 156, 45, 254, 49, 'c89464'); bar_(s, 194, 38, 216, 52, '9a6844'); bar_(s, 192, 36, 218, 39, 'd8a468'); nas(s, 205, 47, 2.6); bar_(s, 194, 38.6, 216, 52, '9a6844'); s.fill(ell(s, 205, 45, 5, 4), hexc(GD)); [fig(s, x, 46, 1.9, hair=h_, coat=c) for x, h_, c in ((170, 'e8dcc0', '3a4a6a'), (240, '9a9ca2', '5c5e68'))]; bar_(s, 156, 44, 192, 49, 'c89464'); bar_(s, 218, 44, 254, 49, 'c89464')
    bar_(s, 266, 20, 308, 34, '1c2230'); num(s, '3', 272, 22, 2, 'ff8a50', 1.0); s.glowfill(s.rect(281, 25, 283, 27) | s.rect(281, 29, 283, 31), hexc('ff8a50'), 1.0); num(s, '00', 286, 22, 2, 'ff8a50', 1.0); desks(s, True, 2062); bar_(s, 0, 40, 30, 43, 0 and 'fff' or 'e8dcc0'); s.fill(s.poly([(258, 8), (262, 5), (266, 8), (262, 9)]), hexc('8a92a0')); s.fill(ell(s, 262, 8, 3.4, 2), hexc('a0a8b4')); s.rgb += (s.poly([(150, 12), (260, 12), (300, H), (90, H)]) * .07)[..., None] * hexc('fff0c0'); return s

@scene
def ny_hall_empty_night():
    """불 꺼진 대회의장: 똑바로 놓인 물컵 하나, 화분, 발언대 위의 종이, 3:00에 멈춘 시계"""
    s, _ = plenary('nyn', 2071); s.fill(s.rect(0, 54, W, H), hexc('6a3448')); bar_(s, 160, 48, 250, 60, '6a4a40'); bar_(s, 156, 45, 254, 49, 'a07a5c'); bar_(s, 192, 34, 218, 37, 'c89464'); bar_(s, 194, 37, 216, 52, '7a5444'); s.fill(s.poly([(197, 34), (200, 30), (212, 30), (214, 34)]), hexc('fffdf0'), lit=False); s.lamps.append((205, 30, 46, hexc('ffe8b0'), 1.2)); bar_(s, 266, 20, 308, 34, '1c2230'); num(s, '3', 272, 22, 2, 'ff8a50', 1.0); s.glowfill(s.rect(281, 25, 283, 27) | s.rect(281, 29, 283, 31), hexc('ff8a50'), 1.0); num(s, '00', 286, 22, 2, 'ff8a50', 1.0)
    desks(s, False, 2072); r = rnd(2073); [s.fill(ell(s, 205 + (i / 14 - .5) * 2 * 204 + r.uniform(-4, 4), 84 + (1 - ((i / 14 - .5) * 2) ** 2) * 6, 3, 1.3), hexc('b8ccd8'), .9) for i in range(15) if i != 4]; bar_(s, 86, 80, 91, 88, 'c8e4f0'); bar_(s, 86, 84, 91, 88, '8ac0e0'); s.lamps.append((94, 80, 34, hexc('ffe0a0'), 1.0)); bar_(s, 97, 83, 104, 88, 'b0604c'); [s.fill(ell(s, x, y, 3, 1.6), hexc('5aa860')) for x, y in ((98, 80), (103, 79), (100, 76))]
    fig(s, 176, 99, 3.0, **TAE, sword=True); fig(s, 236, 99, 3.05, **HAN); s.rgb += (s.poly([(180, 12), (230, 12), (262, 90), (148, 90)]) * .06)[..., None] * hexc('a8c0ff'); return s

@scene
def ny_corridor_day():
    """본부 3층 복도 끝: 정수기 앞, 엎어 놓은 종이컵 네 개와 단추, 다섯 사람"""
    s = Scene('nyd', 2081); hq_wall(s, 0, 72, 'f0e6d4'); bar_(s, 0, 0, W, 6, 'fff8ea'); bar_(s, 0, 6, W, 7.6, GD); [s.fill(s.rect(x, 14, x + 34, 58), s.vgrad([(14, hexc('8abce0')), (58, hexc('f4eedc'))]), lit=False) or bar_(s, x + 16, 14, x + 18, 58, 'fffaf0') or bar_(s, x, 34, x + 34, 35.4, 'fffaf0') or bar_(s, x - 2, 58, x + 36, 61, 'fffaf0') for x in (20, 74, 330)]; bar_(s, 0, 66, W, 73, 'c8b48c'); floor_(s, 73, 'c8b090', 'tile'); carpet(s, 76, '3a5890', 180, 260)
    bar_(s, 196, 38, 218, 84, 'e8ecf0'); bar_(s, 210, 38, 218, 84, 'c4ccd4'); s.fill(s.rect(197, 18, 217, 38) | ell(s, 207, 18, 10, 4), hexc('8ac8ec'), .9); s.fill(s.rect(199, 20, 202, 36), hexc('e4f6ff')); bar_(s, 200, 48, 214, 58, '8a96a4'); bar_(s, 203, 46, 205, 49, '3a6cb0'); bar_(s, 209, 46, 211, 49, 'c83c3c')
    bar_(s, 128, 74, 188, 77, 'c89464'); [bar_(s, x, 77, x + 3, 96, '8a5a3c') for x in (131, 182)]; C = [('3a6cb0', 2), ('c83c3c', 3), ('8a92a0', 1), ('c8ac78', 2)]
    for i, (c, n) in enumerate(C): x = 138 + i * 13; s.fill(s.poly([(x - 4, 74), (x - 2.8, 66), (x + 2.8, 66), (x + 4, 74)]), hexc('ffffff')); bar_(s, x - 3.6, 70, x + 3.6, 71.6, c); [s.fill(ell(s, x, 65 - j * 1.8, 2, .9), hexc('2a2c36')) for j in range(n)]
    noa(s, 112, 98, 3.0); minj(s, 158, 99, 2.9, arm='out'); ver(s, 238, 98, 3.0); nas(s, 276, 98, 3.0); fig(s, 86, 99, 3.0, **TAE, sword=True); fig(s, 60, 100, 3.05, **HAN); s.indoor = True; return s

@scene
def ny_parlor_night():
    """만찬장 옆 작은 응접실: 붕대를 감은 태블릿의 화면, 그 너머 천막의 등불, 냅킨에 싼 빵"""
    s = Scene('nyi', 2091); s.t = dict(s.t, amb=.56); s.fill(np.ones((H, W), bool), hexc('3c5078')); [s.fill(np.abs((s.X + (s.Y.astype(int) // 14 % 2) * 9) % 18 - 9) + np.abs(s.Y % 14 - 7) < 2.4, hexc('4c6490')) for _ in (0,)]; bar_(s, 0, 60, W, 78, 'd8c4a4'); bar_(s, 0, 59, W, 61, GD); floor_(s, 78, '6a4a3c', 'plank')
    bar_(s, 318, 10, 392, 78, '2a2018'); s.fill(s.rect(322, 14, 388, 78), hexc('ffdc98'), lit=False); [fig(s, x, 78, k_, hair=h_, coat=c) for x, k_, h_, c in ((336, 3.4, '1c1a20', '2c3450'), (356, 3.2, 'c8a868', '8a3048'), (376, 3.5, '8a8a90', '2a2a34'))]; s.lamps.append((354, 40, 80, hexc('ffd890'), .9)); bar_(s, 354, 14, 356, 78, '8a6438')
    # 화면
    bar_(s, 130, 14, 256, 74, '1c1e28'); s.fill(s.rect(130, 14, 146, 24) | s.rect(240, 64, 256, 74), hexc('f4ecdc')); [s.fill(s.line([(130, 18 + i * 3), (146, 14 + i * 3)], 1), hexc('d0c4ac')) for i in range(3)]; v = s.rect(137, 19, 249, 69); s.fill(v, s.vgrad([(19, hexc('8a6a44')), (69, hexc('c89a5c'))]), lit=False); [s.fill(v & s.poly([(193 + a * 60, 19), (193 + a * 62, 19), (193 + a * 26, 40), (193 + a * 25, 40)]), hexc('6a5030'), lit=False) for a in (-1.4, -.7, .7, 1.4)]; s.glowfill(s.disc(228, 30, 4), hexc('ffd880'), 1.2); bar_(s, 227.6, 19, 228.4, 27, '4a3820', lit=False)
    s.fill(v & s.poly([(160, 69), (168, 54), (206, 54), (216, 69)]), hexc('fbf8f0'), lit=False); s.fill(v & s.disc(187, 42, 12), hexc('fbe6d8'), lit=False); s.fill(v & ((s.disc(187, 38, 14) & (s.Y < 38 + np.abs(s.X - 187) * .1)) | s.rect(172, 36, 177, 60) | s.rect(197, 36, 202, 60)), hexc('ecca90'), lit=False); s.fill(v & (np.abs(np.hypot(s.X - 187, s.Y - 38) - 11.4) < 1.3) & (s.Y < 32), hexc('e8e6f2'), lit=False); s.fill(v & (s.rect(172, 57, 177, 64) | s.rect(197, 57, 202, 64)), hexc('a8c8cc'), lit=False); s.fill(s.rect(180, 42, 184, 45) | s.rect(190, 42, 194, 45), hexc('4a9c94'), lit=False); s.fill(s.rect(181.4, 42, 183, 45) | s.rect(191.4, 42, 193, 45), hexc('1c4444'), lit=False); s.fill((s.rect(178, 40, 186, 47) & ~s.rect(179, 41, 185, 46)) | (s.rect(188, 40, 196, 47) & ~s.rect(189, 41, 195, 46)) | s.rect(186, 42, 188, 43), hexc('2c2e3a'), lit=False); s.fill(s.line([(183, 49), (187, 51), (191, 49)], 1), hexc('8a3c34'), lit=False); s.fill(s.rect(177, 46, 180, 47.4) | s.rect(194, 46, 197, 47.4), hexc('e87c6c'), .8, lit=False)
    s.lamps.append((192, 46, 120, hexc('ffd898'), 1.1)); bar_(s, 60, 76, 300, 80, 'a8744a'); bar_(s, 66, 80, 294, 84, '7a5032'); [bar_(s, x, 84, x + 5, H, '6a4428') for x in (72, 284)]; [s.fill(ell(s, 84 + i * 11, 73 - (i % 2), 5, 3), hexc('fbf6e8')) or s.fill(ell(s, 84 + i * 11, 71.4 - (i % 2), 3, 1.6), hexc('d8a058')) for i in range(4)]; nas(s, 40, 98, 3.4, arm='out'); s.indoor = True; return s

@scene
def ny_council_morning():
    """소회의장: 의자 일곱의 둥근 탁자, 빈자리 하나, 정오까지 두 시간 남은 큰 시계"""
    s = Scene('nyd', 2101); hq_wall(s, 0, 66, 'e8dcc4'); [s.fill(s.rect(x, 8, x + 46, 56), s.vgrad([(8, hexc('8abce0')), (56, hexc('f4eedc'))]), lit=False) or [bar_(s, x + a, 8, x + a + 2, 56, 'fffaf0') for a in (0, 22, 44)] or bar_(s, x, 30, x + 46, 31.6, 'fffaf0') for x in (30, 334)]; bar_(s, 0, 62, W, 68, 'a87c4c'); floor_(s, 68, 'b08c64', 'plank')
    s.fill(s.disc(205, 27, 25), hexc('8a6438')); s.fill(s.disc(205, 27, 23), hexc(GD)); s.fill(s.disc(205, 27, 20), hexc('fffaf0')); [bar_(s, 205 + np.cos(a) * 17 - .8, 27 + np.sin(a) * 17 - .8, 205 + np.cos(a) * 17 + .8, 27 + np.sin(a) * 17 + .8, '3a3a48') for a in np.arange(12) * np.pi / 6]; s.fill(s.line([(205, 27), (205 - 9 * .87, 27 - 9 * .5)], 2) | s.line([(205, 27), (205, 12)], 1), hexc('2a2c38')); bar_(s, 204, 51, 206, 62, '8a6438'); s.fill(s.disc(205, 62, 4), hexc(GD))
    who = [(98, 78, lambda x, y: bra(s, x, y, 2.6)), (140, 74, lambda x, y: fig(s, x, y, 2.5, **JINW)), (176, 72, lambda x, y: fig(s, x, y, 2.3, **LIN)), (236, 72, lambda x, y: ste(s, x, y, 2.5)), (276, 74, lambda x, y: nas(s, x, y, 2.5)), (314, 78, lambda x, y: fig(s, x, y, 2.5, **LIAM))]
    [bar_(s, x - 7, y - 20, x + 7, y, '7a3038') or f(x, y) for x, y, f in who]; bar_(s, 198, 52, 212, 72, '7a3038'); bar_(s, 200, 54, 210, 66, '94404a'); bar_(s, 200, 66, 210, 69, 'fbf6e8')
    s.fill(ell(s, 206, 86, 132, 14), hexc('8a5a3c')); s.fill(ell(s, 206, 83, 132, 13), hexc('c89464')); s.fill(ell(s, 206, 83, 118, 10.5), hexc('b07c50')); r = rnd(2102); [s.fill(s.poly([(x, y), (x + 9, y - .6), (x + 10, y + 2.6), (x + 1, y + 3)]), hexc('fffaf0')) for x, y in ((112, 78), (146, 75), (232, 74), (268, 76), (300, 80), (180, 90), (222, 91))]; [bar_(s, 168, 76 - i * 1.3, 180, 77.2 - i * 1.3, 'fffaf0' if i % 2 else 'e0d8c4') for i in range(9)]
    nrm(s, 360, 97, 3.0, arm='out'); [bar_(s, 364, 76 - i * 1.4, 374, 77.2 - i * 1.4, 'fffaf0' if i % 2 else 'e0d8c4') for i in range(5)]; ver(s, 392, 98, 2.9); bar_(s, 24, 82, 38, 100, '7a3038'); bar_(s, 48, 82, 62, 100, '7a3038'); fig(s, 55, 101, 2.7, **TAE); fig(s, 31, 101, 2.75, **HAN); s.indoor = True; return s

def banquet(seed, x0=20, x1=390, lit=.7):
    s = Scene('nyn', seed); s.t = dict(s.t, amb=lit); s.sky(horizon=58, cloud_y=(14, 28)); sky_ny(s, 62, seed + 1, .3, .9, 190, gap=(286, 320)); nytower(s, 304, 17, -4, 64); s.fill(s.rect(0, 60, W, 72), hexc('1c2a50')); [streak(s, x, 62, 2, 4, 'ffcc80', .6) for x in range(20, W, 34)]
    [bar_(s, x, 6, x + 2.4, 72, 'c8a468') for x in range(4, W, 57)]; bar_(s, 0, 0, W, 8, '3a2c34'); bar_(s, 0, 7.4, W, 9, GD); [s.glowfill(s.disc(x + a, 12 + b, 1.2), hexc('fff0c0'), 1.0) for x in (74, 205, 336) for a, b in ((-12, 2), (-8, 5), (-4, 7), (0, 8), (4, 7), (8, 5), (12, 2), (0, 3), (-6, 1), (6, 1))]; s.lamps += [(x, 18, 110, hexc('ffdca0'), 1.0) for x in (74, 205, 336)]; bar_(s, 0, 70, W, 73, 'e8d8b8'); floor_(s, 73, '6a4448', 'tile'); s.indoor = True; return s
def champ(s, x, y, rows=9, q=4.2):
    for j in range(rows):
        n = rows - j; w = q * 1.5
        for i in range(n): a = x + (i - (n - 1) / 2) * w; b = y - j * q * 1.35; s.fill(s.poly([(a - w * .42, b - q * 1.2), (a + w * .42, b - q * 1.2), (a, b - q * .35)]), hexc('ffe49a'), lit=False); s.fill(s.rect(a - .4, b - q * .4, a + .5, b), hexc('f4f0e0'), lit=False); s.fill(s.rect(a - w * .42, b - q * 1.25, a + w * .42, b - q * 1.1), hexc('ffffff'), lit=False)
    s.lamps.append((x, y - rows * q * .6, 60, hexc('ffe4a0'), 1.1))
def guests(s, y, xs, seed=1, k=2.3):
    r = rnd(seed); [fig(s, x, y + r.uniform(-1.4, 1.4), k * r.uniform(.94, 1.06), hair=['1c1a20', '5a4030', '8a8a90', 'c8a868', '2a2a34'][int(r.integers(5))], coat=['1c2238', '8a3048', '2a2a34', '3a6048', 'd8c8a8', '4a3a6a', '2c3c6c'][int(r.integers(7))], legs='1c1a24', skin=['e8c4a4', '8a5a3c', 'c89068', 'f0d4bc'][int(r.integers(4))]) or s.fill(s.rect(x + 1.8 * k, y - 6.4 * k, x + 2.4 * k, y - 5 * k), hexc('ffe49a'), lit=False) for x in xs]
def gargoyle(s, x, y, k=1.0, d=1, lit_eye=False, hammer=False, col='7a8290'):
    """난간에 웅크린 돌 이무기"""
    c = hexc(col); s.fill(s.poly([(x - 7 * k, y), (x - 6 * k, y - 8 * k), (x - 1 * k, y - 13 * k), (x + 4 * k, y - 11 * k), (x + 7 * k, y)]), c); s.fill(s.poly([(x - d * 3 * k, y - 11 * k), (x - d * 13 * k, y - 19 * k), (x - d * 11 * k, y - 9 * k), (x - d * 6 * k, y - 4 * k)]), c * .78); s.fill(ell(s, x + d * 5 * k, y - 14 * k, 4.6 * k, 3.6 * k), c * 1.12); s.fill(s.poly([(x + d * 7 * k, y - 15 * k), (x + d * 12 * k, y - 12.6 * k), (x + d * 7 * k, y - 11 * k)]), c * 1.05); [s.fill(s.poly([(x + d * a * k, y - 16.6 * k), (x + d * (a - 2.4) * k, y - 22 * k), (x + d * (a + 1.6) * k, y - 17 * k)]), c * 1.2) for a in (3, 6)]
    s.fill(s.poly([(x + d * 4 * k, y - 7 * k), (x + d * 9 * k, y - 1 * k), (x + d * 6 * k, y)]), c * .9); s.fill(s.rect(x - 8 * k, y - 1 * k, x + 8 * k, y + 1.6 * k), c * .7); s.glowfill(s.disc(x + d * 6 * k, y - 14.8 * k, 1.1 * k), hexc('9ae0ff'), 1.0) if lit_eye else s.fill(s.disc(x + d * 6 * k, y - 14.8 * k, .9 * k), c * .4)
    if hammer: s.fill(s.line([(x + d * 8 * k, y - 4 * k), (x + d * 15 * k, y - 20 * k)], max(1, int(1.6 * k))), hexc('6a5a4a')); s.fill(s.poly([(x + d * 10 * k, y - 25 * k), (x + d * 21 * k, y - 21 * k), (x + d * 19 * k, y - 15 * k), (x + d * 8 * k, y - 19 * k)]), c * 1.15)

@scene
def ny_banquet_night():
    """12층 만찬장: 유리벽 가득한 도시와 탑, 예순여섯 층 샴페인 탑, 잔을 든 손님들"""
    s = banquet(2201); guests(s, 84, (150, 164, 252, 268, 350, 364, 380, 16), 2203, 2.2); [s.fill(ell(s, x, 84, 24, 4), hexc('fbf6e8')) or s.fill(s.poly([(x - 24, 84), (x + 24, 84), (x + 20, 97), (x - 20, 97)]), hexc('e0d4c0')) or [s.fill(ell(s, x + a, 82.6, 4, 1.4), hexc(c)) for a, c in ((-14, 'a8482c'), (-3, 'e0b04c'), (9, '7a9a4a'))] for x in (62, 318)]
    s.fill(ell(s, 205, 91, 40, 6), hexc('fbf6e8')); s.fill(s.poly([(165, 91), (245, 91), (238, H), (172, H)]), hexc('e0d4c0')); champ(s, 205, 89, 13, 3.9); nas(s, 92, 98, 3.0); s.fill(ell(s, 100, 82, 3.4, 2.4), hexc('fbf6e8')); jad(s, 118, 97, 3.0, arm='up'); nrm(s, 262, 98, 3.0, arm='out'); bra(s, 292, 98, 3.0); fig(s, 38, 99, 3.0, **TAE); fig(s, 14, 100, 3.05, **HAN); return s

@scene
def ny_toast_night():
    """샴페인 탑 앞의 건배: 둘러선 손님들, 숙여 인사하는 사무차장, 우유가 든 잔"""
    s = banquet(2211, lit=.62); guests(s, 82, (20, 36, 52, 68, 84, 326, 342, 358, 374, 392), 2213, 2.4); guests(s, 90, (8, 30, 58, 352, 380, 402), 2214, 2.7); s.fill(ell(s, 206, 88, 34, 5), hexc('fbf6e8')); s.fill(s.poly([(172, 88), (240, 88), (234, H), (178, H)]), hexc('e0d4c0')); champ(s, 206, 86, 14, 3.9)
    s.rgb += (s.poly([(180, 8), (232, 8), (330, H), (80, H)]) * .08)[..., None] * hexc('ffe4a8'); nrm(s, 280, 99, 3.7); s.fill(s.poly([(269, 72), (274, 72), (271.6, 77)]), hexc('ffe49a'), lit=False); bar_(s, 271, 77, 272, 80, 'f4f0e0'); fig(s, 132, 100, 3.8, **HAN, arm='out'); s.fill(s.rect(146, 71, 151, 78), hexc('ffffff'), lit=False); [s.fill(ell(s, x, y, 5, 1), hexc('ffffff'), .16, lit=False) for x, y in ((206, 94), (280, 99), (132, 100))]; return s

@scene
def ny_icebar_night():
    """만찬장 제일 구석: 얼음 탁자와 얼음 의자, 솟아오른 잔 두 개, 멀리서 웃는 사람들"""
    s = banquet(2221, lit=.6); guests(s, 81, (14, 28, 42, 60, 74, 90), 2223, 2.1); champ(s, 116, 82, 8, 3.2); s.rgb = s.rgb * (1 - .25 * (s.X > 160)[..., None]); m = s.noise(20, 8, 3, seed=2224) > .5; s.fill(ell(s, 284, 92, 104, 12), hexc('b8d8ec'), .75); s.fill(ell(s, 284, 92, 84, 8) & m, hexc('e4f6ff'), .9); [s.fill(s.poly([(x, 9), (x + 3, 9), (x + 1.5, 9 + h)]), hexc('c8ecff')) for x, h in zip(range(190, 400, 9), rnd(2225).uniform(4, 14, 24))]
    s.fill(ell(s, 284, 74, 40, 5), hexc('d8f2ff')); s.fill(ell(s, 284, 73, 36, 3.6), hexc('f4fcff')); s.fill(s.poly([(276, 78), (292, 78), (300, 97), (268, 97)]), hexc('8ac4e4')); s.fill(s.poly([(276, 78), (282, 78), (276, 97), (268, 97)]), hexc('d8f2ff'))
    for x, d in ((222, -1), (346, 1)): s.fill(s.poly([(x - 10, 80), (x + 10, 80), (x + 9, 97), (x - 9, 97)]), hexc('9ad0ec')); s.fill(s.rect(x + d * 8 - 2, 52, x + d * 8 + 3, 82), hexc('c8ecff')); s.fill(s.rect(x - 10, 78, x + 10, 81), hexc('eafaff'))
    ste(s, 340, 95, 3.5); fig(s, 228, 95, 3.4, **HAN); [s.fill(s.poly([(x - 3, 62), (x + 3, 62), (x + 2.2, 72), (x - 2.2, 72)]), hexc('eafaff')) or s.fill(s.rect(x - 2, 66, x + 2, 71), hexc('a8dcf8')) for x in (268, 300)]; s.lamps += [(284, 64, 90, hexc('b8e8ff'), 1.0)]; [s.fill(s.rect(x, y, x + 1, y + 1), hexc('ffffff'), .9, lit=False) for x, y in zip(rnd(2226).uniform(190, 400, 46), rnd(2227).uniform(14, 92, 46))]; return s

@scene
def ny_terrace_night():
    """12층 테라스: 난간 너머의 도시, 빵으로 가득 찬 가방, 유리문 안의 건배"""
    s = Scene('nyn', 2231); s.t = dict(s.t, amb=.66); s.sky(horizon=66, cloud_y=(16, 32)); sky_ny(s, 82, 2232, .3, .75, 240, gap=(64, 100)); nytower(s, 80, 19, -4, 86, False); s.fill(s.rect(0, 80, W, H), hexc('8a7c74')); s.fill(s.rect(0, 80, W, H) & (((s.X + s.Y).astype(int) % 24) == 0), hexc('6e625c')); bar_(s, 0, 62, 296, 65, 'd8c8a8'); [s.fill(ell(s, x, 73, 2.6, 6), hexc('c8b898')) or bar_(s, x - 1, 65, x + 1, 80, 'c8b898') for x in range(6, 296, 11)]; bar_(s, 0, 79, 296, 82, 'd8c8a8')
    bar_(s, 296, 0, W, 86, 'b8a488'); s.fill(s.rect(306, 10, 402, 84), hexc('ffdc98'), lit=False); guests(s, 84, (318, 334, 350, 368, 384, 398), 2233, 2.9); [bar_(s, x, 10, x + 2, 84, '8a6438') for x in (304, 353, 402)]; bar_(s, 304, 8, 404, 11, '8a6438'); s.lamps += [(354, 50, 120, hexc('ffd890'), 1.2)]; s.rgb += (s.poly([(306, 84), (402, 84), (330, H), (180, H)]) * .1)[..., None] * hexc('ffd890')
    bar_(s, 186, 84, 214, 97, '8a6c44'); s.fill(np.abs(np.hypot((s.X - 200) / 8, (s.Y - 84) / 5) - 1) < .16, hexc('6a5030')); [s.fill(ell(s, x, y, 4.6, 3), hexc('fbf6e8')) for x, y in ((190, 83), (198, 81), (206, 82), (212, 84), (202, 79))]; [bar_(s, x, 88, x + 5, 98, '3a2c24') or bar_(s, x - 2, 95, x + 5, 98, '3a2c24') for x in (222, 230)]; [s.fill(ell(s, x, 97, 2, .8), hexc('b0603c')) for x in (228, 236, 241)]
    nas(s, 166, 98, 3.4); s.fill(s.poly([(172, 82), (182, 80), (183, 84), (173, 86)]), hexc('fffaf0')); fig(s, 126, 99, 3.4, **TAE, sword=True); [s.fill(s.line([(x, y), (x + 14, y - 1)], 1), hexc('d8e0f8'), .35, lit=False) for x, y in ((20, 40), (110, 30), (210, 46), (250, 26))]; return s

@scene
def ny_balcony_night():
    """12층 외벽 난간: 세로로 갈라진 틈의 빛, 고개를 든 돌 이무기 열둘, 유리 안쪽의 잔 든 사람들"""
    s = Scene('nyn', 2241); s.t = dict(s.t, amb=.6); s.sky(horizon=66, cloud_y=(14, 30)); sky_ny(s, 96, 2242, .35, .62, 200, x1=230)
    cr = s.poly([(128, 0), (120, 16), (130, 30), (116, 48), (126, 66), (112, 84), (134, 70), (138, 50), (146, 34), (138, 18), (146, 0)]); s.fill(s.disc(130, 40, 44), hexc('5a8ad8'), .14, lit=False); s.glowfill(cr, hexc('d8f0ff'), 1.3); s.lamps.append((130, 40, 150, hexc('a8d8ff'), 1.1)); r = rnd(2243); [s.fill(s.rect(x, y, x + 1.6, y + 1.2), hexc('c8e8ff'), .8, lit=False) for x, y in zip(r.normal(130, 26, 30), r.uniform(4, 80, 30))]
    s.fill(s.poly([(238, 0), (W, 0), (W, 90), (238, 82)]), hexc('a89478')); g = s.poly([(248, 6), (W, 4), (W, 82), (248, 76)]); s.fill(g, hexc('ffd890'), lit=False); s.fill(g & (s.Y < 14), hexc('d8a860'), lit=False); guests(s, 78, (262, 280, 298, 330, 350, 370, 390, 404), 2244, 3.0); champ(s, 316, 78, 9, 3.4); [bar_(s, x, 3, x + 2.4, 84, 'c8a468') for x in (246, 286, 326, 366, 406)]; [s.fill(s.line(p, 1), hexc('ffffff'), .8, lit=False) for p in ([(252, 20), (264, 30), (260, 44)], [(264, 30), (280, 26)], [(334, 60), (346, 50), (352, 36)])]; s.lamps += [(330, 40, 130, hexc('ffd890'), .8)]
    s.fill(s.poly([(0, 88), (238, 82), (W, 88), (W, H), (0, H)]), hexc('9a8c84')); s.fill(s.poly([(0, 88), (238, 82), (W, 88), (W, 90), (238, 84), (0, 90)]), hexc('d0c4b0'))
    [gargoyle(s, x, y, k, 1, True, h_, 'a4acbc') for x, y, k, h_ in ((16, 92, .8, 0), (40, 91, .82, 0), (64, 91, .84, 0), (164, 90, .84, 0), (188, 90, .84, 0), (212, 90, .84, 0))]; gargoyle(s, 108, 98, 2.1, 1, True, True, 'b8c0d0'); s.lamps += [(150, 92, 90, hexc('a8d0ff'), .8), (108, 70, 60, hexc('c8e0ff'), .8)]
    nao(s, 330, 99, 3.0); nas(s, 304, 99, 3.0); fig(s, 262, 100, 3.1, **TAE, sword=True); fig(s, 232, 101, 3.15, **HAN); return s

@scene
def ny_hotdog_night():
    """본부 앞 계단의 밤: 불을 끄려던 핫도그 수레, 접이의자 둘, 겨자 봉지"""
    s = Scene('nyn', 2251); s.t = dict(s.t, amb=.62); s.sky(horizon=66, cloud_y=(14, 28)); sky_ny(s, 70, 2252, .35, .7, 160, x1=200); s.fill(s.rect(190, 0, W, 74), hexc('6e645c')); [bar_(s, x, 0, x + 13, 74, 'b8a890') or bar_(s, x + 8, 0, x + 13, 74, '8a7c6c') or s.glowfill(s.rect(x + 18, 60, x + 22, 63), hexc('ffd890'), .8) for x in range(196, W, 34)]; [s.lamps.append((x, 58, 44, hexc('ffc878'), .7)) for x in range(216, W, 68)]
    [s.fill(s.poly([(186 - i * 9, 72 + i * 4), (W, 72 + i * 4), (W, 77 + i * 4), (186 - i * 9, 77 + i * 4)]), hexc('a89a88') * (1 - (i % 2) * .14)) for i in range(5)]; s.fill(s.rect(0, 74, 186, H) | s.rect(0, 92, W, H), hexc('4c4a58')); s.fill((s.rect(0, 74, 186, H) | s.rect(0, 92, W, H)) & (s.noise(8, 2, 2, seed=2253) > .62), hexc('5c5a6a'))
    # 수레
    bar_(s, 62, 66, 122, 90, 'd8dce0'); bar_(s, 62, 66, 122, 69, 'ffffff'); bar_(s, 66, 73, 118, 86, 'c83c3c'); [s.fill(s.rect(72 + i * 13, 77, 80 + i * 13, 81), hexc('e8b878')) or bar_(s, 71 + i * 13, 78, 81 + i * 13, 80, 'a8482c') for i in range(4)]; [s.fill(s.disc(x, 93, 5), hexc('24242e')) or s.fill(s.disc(x, 93, 2), hexc('8a8a94')) for x in (74, 110)]; bar_(s, 91, 38, 92.6, 66, 'a8acb4'); [s.fill(s.poly([(92, 34), (56 + i * 12, 46), (68 + i * 12, 46)]), hexc(['f0c040', 'fbf6e8'][i % 2])) for i in range(6)]; s.glowfill(s.rect(86, 46, 98, 48), hexc('fff0c0'), 1.0); s.lamps.append((92, 52, 100, hexc('ffd890'), 1.4)); steam_(s, 104, 62, 7, .5); fig(s, 46, 95, 3.1, hair='f0f0ea', coat='f0f0ea', legs='3a4254', skin='b87c54')
    fchair(s, 206, 96, 1.1); fchair(s, 244, 96, 1.1, '4a7ab0', -1); noa(s, 172, 98, 3.4, arm='out'); s.fill(s.rect(182, 75, 190, 78), hexc('e8b878')); bar_(s, 181, 76, 191, 77, 'f0c030'); fig(s, 290, 99, 3.2, **TAE, sword=True); fig(s, 320, 100, 3.25, **HAN); s.fill(s.poly([(224, 95), (236, 95), (236, 87), (224, 87)]), hexc('fffaf0')); [bar_(s, 226, y, 234, y + .8, '5a5a6a') for y in (89, 91, 93)]; [s.fill(s.rect(x, y, x + 3, y + 2), hexc('f0c030')) for x, y in ((252, 97), (258, 98))]; return s

@scene
def ny_laundry_night():
    """새벽 여섯 시의 빨래방: 한꺼번에 도는 세탁기 스무 대, 건조기 위의 종이, 네 사람"""
    s = Scene('nyi', 2261); s.t = dict(s.t, amb=.86, ambc=(.96, 1.0, 1.04)); s.fill(np.ones((H, W), bool), hexc('c8dcd8')); [bar_(s, 0, y, W, y + .8, 'a8c0bc') for y in range(4, 72, 9)]; [bar_(s, x, 0, x + .8, 72, 'a8c0bc') for x in range(4, W, 13)]; bar_(s, 0, 0, W, 4, 'f4f8f4'); [s.glowfill(s.rect(x, 2, x + 60, 4), hexc('f4ffff'), 1.0) for x in (30, 170, 310)]; s.lamps += [(x, 6, 100, hexc('e8ffff'), .5) for x in (60, 200, 340)]; floor_(s, 78, 'd8d0b8', 'tile'); r = rnd(2262)
    for j, (y, q) in enumerate(((36, 15), (72, 17))):
        for i in range(10):
            x = 16 + i * 27; bar_(s, x, y - 30 + j * 0, x + 25, y + 3 + j * 4, 'f8f8f4'); s.fill(s.rect(x + 21, y - 30, x + 25, y + 3 + j * 4), hexc('d0d8d8')); bar_(s, x + 3, y - 28, x + 14, y - 25, '3a6cb0'); s.fill(s.disc(x + 20, y - 26.4, 1.6), hexc('e0b04c')); s.fill(s.disc(x + 12, y - 11, 10), hexc('8a98a4')); w_ = s.disc(x + 12, y - 11, 8); s.fill(w_, hexc('2c4a68')); a = np.arctan2(s.Y - y + 11, s.X - x - 12) + np.hypot(s.X - x - 12, s.Y - y + 11) * .35 + r.uniform(0, 6); c = ['e87858', 'f0c050', '5ab8b0', 'e8e0d0', '8a6ab0'][int(r.integers(5))]; s.fill(w_ & (np.sin(a * 2) > .1), hexc(c)); s.fill(w_ & (np.sin(a * 2) > .75), hexc('f4fcff')); s.fill(s.disc(x + 9, y - 14, 1.6), hexc('ffffff'), .8)
    s.fill(s.rect(298, 12, 402, 62), hexc('1c2a50'), lit=False); w2 = s.rect(298, 12, 402, 62); s.fill(w2 & (s.Y > 40), hexc('5a5a88'), lit=False); [bar_(s, x, 62 - h, x + 11, 62, '283458', lit=False) for x, h in ((300, 26), (313, 36), (326, 20), (340, 40), (354, 28), (368, 34), (384, 24))]; lit_windows(s, s.rect(300, 26, 400, 60), 30, 2263); [bar_(s, x, 10, x + 2, 64, 'f4f8f4') for x in (296, 348, 402)]; bar_(s, 296, 62, 404, 65, 'f4f8f4'); neon(s, 312, 16, 388, 18, 'ff6a8a', .9, 40)
    bar_(s, 204, 76, 300, 96, 'f0f0ec'); bar_(s, 204, 76, 300, 78, 'ffffff'); [s.fill(s.disc(x, 87, 7), hexc('8a98a4')) or s.fill(s.disc(x, 87, 5.4), hexc('e8a860')) for x in (222, 252, 282)]; s.fill(s.poly([(228, 76), (234, 72), (272, 72), (276, 76)]), hexc('fffaf0')); [bar_(s, 238 + i * 5, 73.4, 241 + i * 5, 74.8, c) for i, c in enumerate(('3a6cb0', 'c83c3c', '8a92a0', 'c8ac78', '4a9a5c', 'e08038'))]
    noa(s, 190, 98, 3.2, arm='out'); minj(s, 318, 98, 3.0); ver(s, 344, 99, 3.2); fig(s, 156, 99, 3.2, **TAE, sword=True); fig(s, 124, 100, 3.25, **HAN); bar_(s, 60, 86, 90, 97, '5a90c0'); [s.fill(s.disc(x, 85, 4), hexc(c)) for x, c in ((66, 'fbf6e8'), (74, 'e87858'), (83, 'f0c050'))]; s.indoor = True; return s

@scene
def ny_breakfast_morning():
    """영빈관을 옆에서 자른 그림: 11층의 팬케이크, 10층의 두유와 장기판, 8층의 창문 연 죽, 로비의 짐"""
    s = Scene('nyd', 2271); s.sky(horizon=70, cloud_y=(10, 26)); sky_ny(s, 100, 2272, .5, .8); bar_(s, 50, 0, 362, H, 'c88a6c'); [s.fill(s.rect(50, y, 362, y + .7), hexc('a86c52'), .6) for y in range(2, H, 4)]; bar_(s, 46, 0, 50, H, 'f0e4cc'); bar_(s, 362, 0, 366, H, 'f0e4cc')
    F = [(2, 24, 'f8e4c0', '11'), (27, 49, 'f4d8c8', '10'), (52, 74, 'c8e0ec', '8'), (77, 99, 'ecd8b0', '1')]
    for y0, y1, c, n in F: bar_(s, 58, y0, 330, y1, c); s.fill(s.rect(58, y0, 330, y0 + 2), hexc(c) * .82); bar_(s, 56, y1, 332, y1 + 3, 'f0e4cc'); num(s, n, 62, y0 + 4, 1.6, 'a87c4c'); bar_(s, 336, y0, 356, y1, '4a4650'); bar_(s, 345.4, y0, 346.6, y1, '2a2832')
    bar_(s, 338, 53, 354, 73, 'e8dcc0'); fig(s, 346, 73, 1.9, **MIN); 
    bar_(s, 120, 16, 210, 18, 'fbf6e8'); bar_(s, 124, 18, 126, 24, 'a87c4c'); bar_(s, 204, 18, 206, 24, 'a87c4c'); [[bar_(s, x - 5, 14.8 - i * 1.5, x + 5, 16 - i * 1.5, 'e0a050' if i % 2 else 'c87c38') for i in range(5)] or bar_(s, x - 1.6, 7.4, x + 1.6, 8.8, 'fff0a0') for x in (140, 164, 188)]; bra(s, 228, 24, 1.9, arm='up'); [fig(s, x, 24, 1.8, hair=h_, coat=c) or bar_(s, x - 8, 9, x - 3, 13, '2a2a34') for x, h_, c in ((262, '5a4030', '3a4a6a'), (286, 'c8a868', '4a4a58'))]
    bar_(s, 130, 41, 176, 43, 'a8482c'); bar_(s, 134, 43, 136, 49, '7a3020'); bar_(s, 170, 43, 172, 49, '7a3020'); [bar_(s, 140 + i * 4.6, 39.4, 143 + i * 4.6, 41, ['c83c3c', '2a2a34'][i % 2]) for i in range(6)]; fig(s, 122, 49, 2.0, **JINW); fig(s, 186, 49, 1.9, **LIN); bar_(s, 214, 38, 246, 40, 'a8482c'); bar_(s, 216, 40, 218, 49, '7a3020'); bar_(s, 242, 40, 244, 49, '7a3020'); [bar_(s, x, 34, x + 4, 38, 'fbf6e8') for x in (220, 229, 238)]; steam_(s, 224, 32, 2, .5)
    s.fill(s.rect(284, 55, 312, 70), hexc('8ac8ec'), lit=False); bar_(s, 297, 55, 298.6, 70, 'ffffff'); [s.fill(s.rect(x, y, x + 1.3, y + 1.3), hexc('ffffff'), lit=False) for x, y in zip(rnd(2273).uniform(100, 328, 60), rnd(2274).uniform(53, 74, 60))]; s.fill(s.poly([(230, 74), (280, 71), (330, 70), (330, 74)]), hexc('ffffff')); bar_(s, 128, 65, 200, 67, 'd8ecf4'); [bar_(s, x, 67, x + 2, 74, 'a8c8dc') for x in (132, 194)]; [s.fill(ell(s, x, 64, 4, 2), hexc('8a5a3c')) or steam_(s, x, 61, 3, .6) for x in (146, 164, 182)]; ste(s, 214, 74, 2.0); [fig(s, x, 74, 1.9, hair=h_, coat='4a5a6a') for x, h_ in ((118, 'c8a868'), (236, '5a4030'))]
    [boxm(s, x, 99, w, h, c) for x, w, h, c in ((120, 18, 10, 'c89a64'), (140, 14, 14, 'b0844e'), (156, 20, 8, 'c89a64'), (124, 12, 18, 'd8ac74'))]; nas(s, 190, 99, 2.1, arm='out'); [bar_(s, x, 84, x + 3, 99, 'c89464') for x in (262, 300)]; bar_(s, 256, 82, 310, 85, 'd8a468'); fig(s, 282, 99, 2.0, hair='5a4030', coat='8a3048'); bar_(s, 256, 85, 310, 99, 'b07c50'); fig(s, 224, 99, 2.1, **TAE); fig(s, 240, 99, 2.1, **HAN); return s

@scene
def ny_fourdoors_morning():
    """본부 3층 복도: 나란한 문 네 개와 작은 깃발, 문마다 새어 나오는 다른 빛"""
    s = Scene('nyd', 2281); hq_wall(s, 0, 74, 'f0e6d4'); bar_(s, 0, 0, W, 7, 'fff8ea'); bar_(s, 0, 7, W, 8.6, GD); bar_(s, 0, 62, W, 75, 'c8b48c'); bar_(s, 0, 61, W, 62.6, GD); floor_(s, 75, 'c8b090', 'tile'); carpet(s, 78, '8a3040', 200, 300)
    for i, (x, c, a, b) in enumerate(((44, 'f8e0a8', ('c83c3c', 'f4f4f0', '3a5cb0'), 'us'), (142, 'f8b090', ('d8343c', 'f0c040', 'd8343c'), 'cn'), (240, 'b8e0f8', ('f4f4f0', '3a5cb0', 'c83c3c'), 'ru'), (338, 'f0d08a', ('c83c3c', 'f4f4f0', '2a2a34'), 'eg'))):
        bar_(s, x - 20, 12, x + 20, 77, 'fffaf0'); bar_(s, x - 16, 16, x + 16, 77, '6a4028'); [bar_(s, x - 13 + a_ * 14, y, x - 1 + a_ * 14, y + h, '7e5034') for a_ in (0, 1) for y, h in ((20, 22), (47, 24))]; s.fill(s.disc(x + 12, 47, 1.6), hexc(GD)); s.glowfill(s.rect(x - 16, 75.6, x + 16, 77.4), hexc(c), 1.0); s.lamps.append((x, 80, 34, hexc(c), .8)); bar_(s, x - 7, 26, x - 6.2, 42, 'c8b080'); [bar_(s, x - 6, 26 + j * 3, x + 8, 29 + j * 3, q) for j, q in enumerate(a)]; s.glowfill(s.poly([(x - 5, 12), (x - 3, 7), (x + 3, 7), (x + 5, 12)]), hexc('fff0c0'), .5)
    minj(s, 192, 99, 3.2, arm='up'); fig(s, 108, 99, 3.2, **TAE, sword=True); fig(s, 288, 99, 3.25, **HAN); s.indoor = True; return s

@scene
def ny_scale_noon():
    """탁자 한가운데의 놋쇠 천칭: 접시에 올라간 추, 정오 직전의 시계, 숨을 멈춘 손들"""
    s = Scene('nyd', 2291); hq_wall(s, 0, 60, 'dccfb4'); s.fill(s.rect(0, 58, W, H), hexc('b07c50')); s.fill(s.rect(0, 58, W, 60), hexc('d8a468')); s.fill(s.rect(0, 60, W, H) & (s.noise(40, 1.4, 2, seed=2292) > .55), hexc('9a6a42'), .6)
    s.fill(s.disc(205, 8, 30), hexc('8a6438')); s.fill(s.disc(205, 8, 27), hexc('fffaf0')); s.fill(s.line([(205, 8), (204, -14)], 2) | s.line([(205, 8), (191, -4)], 1), hexc('2a2c38')); [bar_(s, 205 + np.cos(a) * 23 - 1, 8 + np.sin(a) * 23 - 1, 205 + np.cos(a) * 23 + 1, 8 + np.sin(a) * 23 + 1, '3a3a48') for a in np.arange(12) * np.pi / 6]
    ppl = [(26, BRA), (76, JINW), (122, LIN), (292, STE), (338, NAS), (386, LIAM)]; [fig(s, x, 82, 5.0, **w) for x, w in ppl]; s.fill(s.rect(0, 62, W, H), hexc('b07c50')); s.fill(s.rect(0, 62, W, 65), hexc('dcaa70')); s.fill(s.rect(0, 65, W, H) & (s.noise(44, 1.4, 2, seed=2293) > .56), hexc('9a6a42'), .6)
    s.fill(ell(s, 205, 94, 34, 6), hexc('8a6428')); s.fill(ell(s, 205, 91, 30, 5), hexc('e8bc58')); s.fill(s.poly([(200, 91), (203, 38), (207, 38), (210, 91)]), hexc('e8bc58')); s.fill(s.poly([(206, 91), (206, 38), (207, 38), (210, 91)]), hexc('b08430')); s.fill(s.disc(205, 35, 5), hexc('f8d880')); s.fill(s.line([(118, 34), (205, 39), (292, 44)], 4), hexc('e8bc58')); s.fill(s.line([(118, 33), (205, 37.6), (292, 43)], 1), hexc('fff0b8'))
    for x, y, n in ((118, 34, 2), (292, 44, 3)): s.fill(s.line([(x, y), (x - 26, y + 34)], 1) | s.line([(x, y), (x + 26, y + 34)], 1) | s.line([(x, y), (x, y + 34)], 1), hexc('8a6428')); s.fill((ell(s, x, y + 34, 32, 9)) & (s.Y > y + 34), hexc('b08430')); s.fill(ell(s, x, y + 34, 32, 3.4), hexc('f8d880')); [bar_(s, x - 16 + i * 13, y + 23, x - 8 + i * 13, y + 34, c) or bar_(s, x - 14 + i * 13, y + 20, x - 10 + i * 13, y + 23, c) or s.fill(s.rect(x - 16 + i * 13, y + 23, x - 14 + i * 13, y + 34), hexc('ffffff'), .5) for i, c in zip(range(n), ('9aa4b4', 'c88a4c', '8ab0a0'))]
    s.fill(s.poly([(180, 98), (184, 88), (206, 88), (208, 98)]), hexc('6a4028'), 0); s.lamps.append((205, 50, 200, hexc('fff0c8'), .4)); s.indoor = True; return s

@scene
def ny_permit_day():
    """정오의 본부 계단: 짧아진 기둥 그림자, 봉투를 든 감사관, 나란한 접이의자 둘, 바람에 넘어간 종이"""
    s = Scene('nyd', 2301); hq_wall(s, 0, 52, 'dccfb4'); [bar_(s, x + 6, 6, x + 22, 52, '8a98ac') or s.fill(s.rect(x + 8, 10, x + 20, 46), hexc('b8dcf0'), lit=False) for x in range(8, W, 42)]; pillars(s, 2, 408, 11, 4, 54, 11); bar_(s, 0, 0, W, 5, 'fff8ea'); bar_(s, 0, 5, W, 6.6, GD); s.t['trim'] = 'c89a48'; bar_(s, 180, 12, 232, 54, '4a3428'); bar_(s, 183, 15, 205, 54, '8a5a38'); s.fill(s.rect(207, 15, 229, 54), hexc('ffdc98'), lit=False)
    [s.fill(s.rect(0, 54 + i * 6, W, 60 + i * 6), hexc('f4ead4') * (1 - .12 * (i % 2))) or bar_(s, 0, 54 + i * 6, W, 55.2 + i * 6, 'fffdf4') for i in range(5)]; s.fill(s.rect(0, 84, W, H), hexc('d0c4ac')); s.fill(s.rect(0, 84, W, H) & (((s.X * .7 + s.Y * 2).astype(int) % 30) == 0), hexc('b0a488')); [s.fill(s.poly([(x - 5, 54), (x + 6, 54), (x + 2, 62), (x - 9, 62)]), hexc('a89c8c'), .5) for x in np.linspace(2, 408, 11)]
    ver(s, 214, 79, 3.0, arm='out'); s.fill(s.rect(222, 58, 231, 64), hexc('fff4d8')); s.fill(s.line([(222, 58), (226.6, 61), (231, 58)], 1), hexc('c8a468')); fchair(s, 116, 97, 1.2); fchair(s, 152, 97, 1.2, '4a7ab0', -1); noa(s, 84, 98, 3.4); s.fill(s.poly([(170, 92), (188, 86), (194, 92), (177, 98)]), hexc('fffdf4')); [s.fill(s.line([(175 + i * 1.6, 92.6 + i * 1.4), (186 + i * 1.6, 88.8 + i * 1.4)], 1), hexc('5a5a6a')) for i in range(3)]; minj(s, 340, 97, 3.1, arm='up'); fig(s, 268, 98, 3.3, **TAE, sword=True); fig(s, 300, 99, 3.35, **HAN)
    [s.fill(s.line([(x, y), (x + 18, y - 1.4)], 1), hexc('ffffff'), .5, lit=False) for x, y in ((30, 76), (196, 90), (360, 70))]; s.fill(s.disc(388, 92, 3), hexc('8a92a0')); s.fill(s.disc(391, 89, 1.8), hexc('6a7484')); return s

@scene
def ny_pier_evening():
    """강가의 활주로: 꼬리 문을 연 수송기, 이름표 달린 상자들, 사람보다 큰 은색 냉동고"""
    s = Scene('nye', 2311); s.sky(horizon=54, cloud_y=(12, 34)); sky_ny(s, 56, 2312, .5, .75, 90, gap=(36, 66)); nytower(s, 50, 16, -4, 60); water(s, 55, 68, 2313); s.fill(s.rect(0, 66, W, H), hexc('6e6470')); s.fill(s.rect(0, 66, W, H) & (s.noise(10, 1.6, 2, seed=2314) > .6), hexc('7e7480')); [s.fill(s.poly([(30 + i * 60, 74), (52 + i * 60, 74), (48 + i * 60, 76), (26 + i * 60, 76)]), hexc('f0d890'), .8) for i in range(4)]
    # 수송기 꼬리
    s.fill(s.poly([(252, 86), (250, 44), (268, 26), (330, 18), (W, 16), (W, 90)]), hexc('8a8c80')); s.fill(s.poly([(252, 86), (250, 74), (W, 76), (W, 90)]), hexc('686a62')); s.fill(s.poly([(300, 20), (316, -4), (350, -4), (348, 18)]), hexc('7a7c72')); s.fill(s.poly([(262, 80), (260, 46), (274, 34), (326, 32), (326, 82)]), hexc('2c2820')); s.fill(s.poly([(266, 78), (265, 48), (277, 38), (320, 36), (320, 80)]), hexc('e8c078'), lit=False); [bar_(s, 278 + i * 12, 38, 279 + i * 12, 78, 'b08c50') for i in range(4)]; s.fill(s.poly([(262, 80), (326, 82), (310, 95), (220, 93)]), hexc('9a9c90')); [s.fill(s.line([(262 + i * 16 - 2, 81), (222 + i * 22, 94)], 1), hexc('6a6c62')) for i in range(5)]; s.lamps.append((294, 58, 100, hexc('ffd890'), 1.1)); num(s, '20', 356, 36, 2.4, 'f0e8d0')
    [boxm(s, x, y, w, h, c) for x, y, w, h, c in ((280, 78, 14, 12, 'c89a64'), (296, 79, 16, 16, 'b0844e'), (284, 66, 12, 8, 'd8ac74'), (166, 96, 18, 13, 'c89a64'), (186, 97, 14, 9, 'd8ac74'), (170, 83, 12, 8, 'b0844e'))]
    bar_(s, 88, 52, 132, 96, 'd8e0e4'); bar_(s, 120, 52, 132, 96, 'a8b4bc'); bar_(s, 88, 52, 132, 55, 'ffffff'); bar_(s, 109, 55, 110.4, 94, '7a8690'); [bar_(s, x, 68, x + 2, 80, '6a7680') for x in (105, 113)]; [s.fill(s.line([(92, y), (104, y - 1)], 1), hexc('ffffff'), .8) for y in (60, 64)]; s.fill(s.rect(95, 84, 104, 90), hexc('c8ecff')); wisp(s, 108, 52, 12, .4)
    ste(s, 68, 98, 3.3); nas(s, 216, 98, 3.3); s.fill(s.rect(221, 82, 229, 90), hexc('8a6c44')); ver(s, 340, 98, 3.0); fig(s, 146, 99, 3.2, **TAE, sword=True); fig(s, 32, 99, 3.25, **HAN); return s

def nycity(theme, seed, wins, moon=False):
    """강 건너에서 본 도시: 강 한복판의 크림빛 탑, 다리, 부두의 초록 불"""
    s = Scene(theme, seed); s.sky(horizon=58, cloud_y=(12, 34)); sky_ny(s, 60, seed + 1, .62, .95, wins // 2, gap=(180, 230)); sky_ny(s, 62, seed + 2, .3, .72, wins, gap=(170, 240)); water(s, 60, H, seed + 3); nytower(s, 205, 24, -4, 66); day = s.t['amb'] > .9; [streak(s, 205, 72, 13, 12, 'ffe8b0', .7)]
    if not day: [streak(s, x, 63, 2.4, 6, 'ffcc80', .6) for x in list(range(14, 170, 22)) + list(range(246, W, 21))]
    # 다리
    c = s.haze(.2)('b3'); y = 62; [s.fill(s.rect(x - 2, 34, x + 2, 72), c) or s.fill(s.rect(x - 3.6, 33, x + 3.6, 35), c) for x in (36, 108)]; t = (s.X - 36) / 72; s.fill((t > 0) & (t < 1) & (np.abs(s.Y - (36 + 88 * t * (1 - t))) < .8), c); [s.fill(s.line([(36, 36), (0, 52)], 1) | s.line([(108, 36), (150, 60)], 1), c)]; s.fill(s.rect(0, 61, 152, 63.4), c); [s.fill((s.X.astype(int) == x) & (s.Y > 36 + 88 * ((x - 36) / 72) * (1 - (x - 36) / 72)) & (s.Y < 62), c, .7) for x in range(42, 108, 6)]
    if not day: [s.glowfill(s.disc(x, 60, .9), hexc('ffd890'), 1.0) for x in range(4, 150, 9)]
    boat(s, 296, 80, .9, -1, 'c83c3c', lamps=not day); boat(s, 118, 90, .7, 1, 'f0c040', lamps=not day); s.fill(s.poly([(318, 92), (W, 86), (W, H), (300, H)]), hexc('a08868' if day else '5a4c48')); [s.fill(s.line([(318 + i * 14, 92 - i * .9), (304 + i * 20, H)], 1), hexc('806a4c' if day else '463a3a')) for i in range(7)]; [bar_(s, x, 82, x + 3, 98, 'c8b090' if day else '7a6a60') for x in (322, 352, 382)]; bar_(s, 351, 74, 354, 82, '4a5a50'); s.glowfill(s.disc(352.6, 72, 2.4), hexc('5af08a'), .7 if day else 1.4); s.lamps.append((352, 72, 40, hexc('5af08a'), .2 if day else .9)); not day and streak(s, 344, 84, 2, 4, '5af08a', .6); return s
@scene
def ny_day():
    """강 건너에서 본 도시의 낮"""
    return nycity('nyd', 2321, 0)
@scene
def ny_evening():
    """강 건너에서 본 도시의 저녁"""
    return nycity('nye', 2331, 120)
@scene
def ny_night():
    """강 건너에서 본 도시의 밤"""
    return nycity('nyn', 2341, 320)

@scene
def ny_stairs_dusk():
    """영빈관 9층 비상계단: 쇠 난간, 문의 숫자, 계단참의 창과 가방"""
    s = Scene('nye', 2351); s.fill(np.ones((H, W), bool), hexc('b8a89c')); [s.fill(s.rect(0, y, W, y + .8), hexc('a09084'), .8) for y in range(6, H, 7)]; [s.fill(s.rect(x + (j % 2) * 9, y, x + (j % 2) * 9 + .8, y + 7), hexc('a09084'), .7) for j, y in enumerate(range(-1, H, 7)) for x in range(0, W, 18)]; w_ = s.rect(168, 8, 230, 54); k0 = s.rgb.copy(), s.emis.copy(), s.lit.copy(); s.sky(horizon=46, cloud_y=(14, 30)); sky_ny(s, 58, 2352, .4, .7, 70)
    for a, b in zip((s.rgb, s.emis, s.lit), k0): a[~w_] = b[~w_]
    bar_(s, 165, 5, 233, 8, 'e8dcc8'); bar_(s, 165, 54, 233, 58, 'e8dcc8'); [bar_(s, x, 6, x + 3, 56, 'e8dcc8') for x in (165, 197, 230)]; s.rgb += (s.poly([(168, 58), (230, 58), (300, H), (150, H)]) * .16)[..., None] * hexc('ffb070')
    for i in range(9): s.fill(s.rect(238 + i * 20, 82 - i * 9, 262 + i * 20, H), hexc('8a7c78') * (1 - i * .025)); bar_(s, 236 + i * 20, 81 - i * 9, 260 + i * 20, 83.4 - i * 9, 'd0c0b0')
    for i in range(6): s.fill(s.rect(-4, 86 - i * 9 + 30, 0, 90), hexc('8a7c78')); s.fill(s.poly([(140 - i * 24, 88 - 0 + i * 0 - (i * 0)), (164 - i * 24, 88), (164 - i * 24, H), (140 - i * 24, H)]), hexc('8a7c78'))
    s.fill(s.rect(0, 86, 238, H), hexc('9a8c86')); bar_(s, 0, 85, 238, 87, 'd8c8b8'); s.fill(s.line([(238, 58), (W, -20)], 2), hexc('3a4a5a')); [s.fill(s.rect(246 + i * 20, 54 - i * 9, 247.6 + i * 20, 81 - i * 9), hexc('3a4a5a')) for i in range(9)]
    bar_(s, 30, 14, 78, 86, 'e8dcc8'); bar_(s, 34, 18, 74, 86, '7a3c44'); bar_(s, 58, 48, 70, 51, 'd0d4d8'); num(s, '9', 48, 24, 3, 'fff4e0'); neon(s, 40, 6, 68, 11, '5af08a', .8, 40); s.fill(s.rect(110, 70, 134, 86), hexc('4a5a7a')); bar_(s, 110, 70, 134, 73, '6a7a9a'); bar_(s, 117, 66, 127, 70, '3a4a6a', .9); sit(s, 262, 73, 3.2, TAE); s.fill(s.rect(266, 64, 269, 70), hexc('2a2a34')); s.indoor = True; return s

@scene
def ny_sill_day():
    """9층 창틀: 도시가 든 유리구슬, 눈발 속의 구불구불한 글씨, 정리한 가방"""
    s = Scene('nyd', 2361); s.sky(horizon=60, cloud_y=(12, 30)); sky_ny(s, 78, 2362, .55, .75, gap=(280, 320)); nytower(s, 300, 20, -4, 80, False); bar_(s, 0, 74, W, 79, 'fffaf0'); bar_(s, 0, 79, W, H, 'd8c4a4'); bar_(s, 0, 78, W, 80, 'c8b08c'); [bar_(s, x, 0, x + 6, 76, 'fffaf0') for x in (60, 352)]; bar_(s, 60, 0, 358, 5, 'fffaf0'); [s.fill(s.poly([(x, 0), (x + 56 * d, 0), (x + 34 * d, 50), (x + 46 * d, 88), (x, 88)]), hexc('8a3c48')) or [s.fill(s.line([(x + a * d, 0), (x + a * d * .8, 88)], 1), hexc('6a2834')) for a in (12, 24, 36)] for x, d in ((0, 1), (W, -1))]
    cx, cy, R = 196, 44, 29; s.fill(s.poly([(172, 78), (178, 66), (214, 66), (220, 78)]), hexc('8a5a34')); bar_(s, 170, 75, 222, 80, 'b07c4c'); bar_(s, 186, 69, 206, 74, GD); g = s.disc(cx, cy, R); s.fill(g, s.vgrad([(14, hexc('a8d0ec')), (74, hexc('e8f4fa'))]), lit=False); r = rnd(2363)
    [s.fill(g & s.rect(x, 64 - h, x + w, 66), hexc(c), lit=False) for x, w, h, c in ((172, 7, 14, '8a9cb8'), (180, 6, 22, '7a8cac'), (187, 6, 16, '94a6c0'), (203, 7, 20, '7a8cac'), (211, 7, 13, '94a6c0'))]; s.fill(g & s.rect(194, 26, 200, 66), hexc('f8f0dc'), lit=False); s.fill(g & (s.Y > 62 + 1.5 * np.sin(s.X / 5)), hexc('ffffff'), lit=False); [s.fill(g & s.disc(x, y, z), hexc('ffffff'), lit=False) for x, y, z in zip(r.uniform(168, 226, 60), r.uniform(16, 62, 60), r.uniform(.5, 1.3, 60))]; t = np.linspace(0, 1, 60); [s.fill(g & s.line([(175 + 42 * a, yy + 2.4 * np.sin(a * 26 + p) * (1 - .3 * a)) for a in t], 1), hexc('7a3c9a'), .85, lit=False) for yy, p in ((34, 0), (42, 1.4))]
    s.fill(np.abs(np.hypot(s.X - cx, s.Y - cy) - R) < 1, hexc('ffffff'), .9, lit=False); s.fill(ell(s, cx - 13, cy - 14, 6, 4), hexc('ffffff'), .75, lit=False); bar_(s, 262, 62, 340, 90, '3a3c48'); bar_(s, 262, 62, 340, 66, '4c4e5c'); bar_(s, 292, 56, 310, 58, '2a2c36'); bar_(s, 292, 56, 294, 62, '2a2c36'); bar_(s, 308, 56, 310, 62, '2a2c36'); s.fill(s.poly([(268, 62), (272, 56), (288, 57), (290, 62)]), hexc('f0c040')); s.fill(s.rect(92, 74, 122, 77), hexc('fff4d8')); s.fill(s.rect(94, 74, 100, 76), hexc('c83c3c')); [s.fill(s.poly([(x, 76), (x + 4, 73), (x + 8, 76), (x + 4, 78)]), hexc(c)) for x, c in ((128, 'e87858'), (138, '5ab8b0'), (147, 'f0c050'))]; s.indoor = True; return s

# ================================================================ 지도의 장소 (혼자 가는 곳: 두 사람을 그리지 않는다)
@scene
def ny_room_t():
    """제일 싼 방: 좁은 침대, 엘리베이터 옆 벽, 벽돌담이 보이는 창, 안내문과 초콜릿"""
    s = Scene('nyd', 2401); s.fill(np.ones((H, W), bool), hexc('e0d4b8')); [bar_(s, x, 0, x + 1, 74, 'd0c2a2') for x in range(6, W, 12)]; bar_(s, 0, 72, W, 76, 'a87c4c'); floor_(s, 76, 'a07850', 'plank'); bar_(s, 0, 0, W, 5, 'f8f0dc')
    s.fill(s.rect(176, 12, 238, 58), hexc('b8705c'), lit=False); [bar_(s, 176, y, 238, y + 1, '94543f', lit=False) for y in range(17, 58, 6)]; [bar_(s, x + (j % 2) * 6, y, x + (j % 2) * 6 + 1, y + 6, '94543f', lit=False) for j, y in enumerate(range(12, 56, 6)) for x in range(178, 232, 12)]; s.fill(s.rect(176, 12, 190, 58), hexc('8abce0'), lit=False); [bar_(s, x, 10, x + 3, 60, 'fffaf0') for x in (173, 205, 237)]; bar_(s, 171, 9, 242, 12, 'fffaf0'); bar_(s, 169, 58, 244, 62, 'fffaf0'); s.fill(s.poly([(166, 8), (182, 8), (176, 40), (180, 72), (166, 72)]), hexc('6a8ab8'))
    bar_(s, 20, 44, 26, 96, '8a5a34'); bar_(s, 26, 66, 132, 74, 'fbf8ee'); bar_(s, 26, 73, 134, 90, '4a6a9c'); bar_(s, 26, 73, 134, 76, '7a9ac4'); s.fill(ell(s, 44, 64, 15, 5), hexc('ffffff')); bar_(s, 126, 90, 132, 98, '8a5a34'); bar_(s, 30, 90, 36, 98, '8a5a34'); bar_(s, 142, 72, 164, 97, 'a87048'); bar_(s, 144, 75, 162, 83, 'c08858'); bar_(s, 144, 86, 162, 94, 'c08858'); bar_(s, 151, 56, 155, 72, GD); s.fill(s.poly([(144, 58), (148, 48), (158, 48), (162, 58)]), hexc('fbf0c8')); bar_(s, 145, 69, 150, 72, '5a3020')
    bar_(s, 266, 8, 312, 76, 'c8ccd4'); bar_(s, 288, 10, 290, 76, '8a929c'); bar_(s, 270, 12, 288, 76, 'a8b0bc'); bar_(s, 290, 12, 308, 76, 'a8b0bc'); s.glowfill(s.rect(282, 2, 296, 7), hexc('ff9a50'), .9); [s.fill(np.abs(np.hypot(s.X - 316, s.Y - 20) - q) < .6, hexc('c88a40'), .7) for q in (5, 9, 13)]
    bar_(s, 326, 34, 384, 38, 'c08858'); bar_(s, 330, 38, 334, 98, 'a87048'); bar_(s, 376, 38, 380, 98, 'a87048'); bar_(s, 340, 66, 372, 70, 'c08858'); bar_(s, 344, 24, 358, 34, 'fffdf4'); [bar_(s, 346, y, 356, y + .8, '8a7a6a') for y in (26, 28.4, 30.8)]; bar_(s, 364, 27, 365, 34, 'c8b080'); [bar_(s, 365, 27 + j * 2, 373, 29 + j * 2, c) for j, c in enumerate(('ffffff', 'c83c3c', '2c4c9c'))]; bar_(s, 336, 78, 374, 98, '3a5080'); bar_(s, 352, 74, 360, 78, '2c3c60'); s.lamps.append((206, 40, 130, hexc('fff4d8'), .5)); s.indoor = True; return s

@scene
def ny_room_h():
    """의전 규정에 따른 방: 침대보다 큰 욕조, 도시를 다 담은 유리벽, 두 번 채운 초콜릿"""
    s = Scene('nyd', 2411); s.sky(horizon=58, cloud_y=(12, 30)); sky_ny(s, 74, 2412, .5, .8, gap=(120, 170)); nytower(s, 146, 22, -4, 78, False); [bar_(s, x, 0, x + 3, 76, 'fffaf0') for x in (0, 92, 196, 300)]; bar_(s, 0, 0, 304, 5, 'fffaf0'); bar_(s, 0, 5, 304, 6.4, GD); bar_(s, 300, 0, W, 78, 'e8dcc4'); [bar_(s, x, 6, x + .8, 74, 'd4c4a4') for x in range(312, W, 14)]; bar_(s, 0, 73, W, 77, 'fffaf0'); floor_(s, 77, 'e4d8c0', 'tile')
    m = s.poly([(24, 68), (184, 68), (176, 92), (32, 92)]); s.fill(m, hexc('ffffff')); s.fill(s.poly([(24, 68), (184, 68), (183, 72), (25, 72)]), hexc('f4ecdc')); s.fill(ell(s, 104, 69, 74, 4), hexc('8ad0e8')); [s.fill(s.disc(x, 67 - (i % 3), 4 + i % 2), hexc('ffffff'), .95) for i, x in enumerate(range(46, 168, 9))]; [bar_(s, x, 91, x + 8, 96, GD) for x in (44, 156)]; bar_(s, 176, 52, 179, 68, GD); bar_(s, 168, 52, 179, 54.4, GD); s.fill(ell(s, 60, 64, 4, 2.6), hexc('f0c040')) if False else None
    bar_(s, 214, 70, 292, 80, 'fffdf6'); bar_(s, 214, 78, 294, 92, 'a8b8d8'); s.fill(ell(s, 228, 69, 11, 4), hexc('ffffff')); bar_(s, 208, 54, 213, 94, GD); bar_(s, 318, 44, 356, 96, '5a4a50'); bar_(s, 321, 47, 353, 93, '2c2a38'); s.glowfill(s.rect(322, 48, 352, 49.4), hexc('e4f4ff'), .9); [bar_(s, 322, y, 352, y + 1, '8a929c') for y in (60, 71, 82)]; [bar_(s, 324 + i * 5, y - 5 - (i % 2) * 2, 327 + i * 5, y, c) for y in (60, 71) for i, c in enumerate(('c83c3c', 'f0c050', '5ab8b0', 'e8dcc0', '8a5a3c'))]; [bar_(s, 324 + i * 7, 78, 329 + i * 7, 82, '5a3020') or bar_(s, 324 + i * 7, 79, 329 + i * 7, 80, GD) for i in range(4)]; s.lamps.append((337, 66, 50, hexc('e4f4ff'), .5))
    bar_(s, 368, 60, 402, 63, 'c89464'); [bar_(s, x, 63, x + 2, 96, 'a87048') for x in (370, 398)]; bar_(s, 376, 52, 388, 60, 'fffdf4'); s.fill(s.disc(394, 57, 3), hexc('ffffff')); s.fill(s.line([(394, 60), (394, 54)], 1), hexc('5aa060')); s.indoor = True; return s

@scene
def ny_lobby():
    """연맹 본부 로비: 나라마다 선 기둥과 깃발, 같은 시각을 가리키는 시계 일곱 개"""
    s = Scene('nyd', 2421); hq_wall(s, 0, 70, 'f4ead6'); s.fill(s.poly([(96, 0), (314, 0), (290, 12), (120, 12)]), hexc('a8d4ec'), lit=False); [bar_(s, x, 0, x + 1, 12, GD) for x in range(110, 306, 18)]; floor_(s, 70, 'dcd0b8', 'tile'); pillars(s, 16, 118, 4, 8, 72, 11); pillars(s, 292, 394, 4, 8, 72, 11); [[bar_(s, x - 6, 22 + j * 7, x + 6, 29 + j * 7, c) for j, c in enumerate(cs)] for x, cs in ((33, ('c83c3c', 'f4f4f0', '2a2a34')), (67, ('3a6cb0', 'f0c040', 'c83c3c')), (101, ('4a9a5c', 'f4f4f0', 'e08038')), (309, ('f4f4f0', 'c83c3c', 'f4f4f0')), (343, ('2c3c6c', 'f4f4f0', 'c83c3c')), (377, ('4a9a5c', 'f0c040', '3a6cb0')))]
    for i in range(7): x = 145 + i * 20; s.fill(s.disc(x, 27, 7.6), hexc('8a6438')); s.fill(s.disc(x, 27, 6.2), hexc('fffaf0')); s.fill(s.line([(x, 27), (x + 3, 25)], 1) | s.line([(x, 27), (x, 22.4)], 1), hexc('2a2c38')); bar_(s, x - 6, 37, x + 6, 40, GD)
    s.fill(s.poly([(146, 62), (264, 62), (276, 84), (134, 84)]), hexc('a87048')); bar_(s, 140, 59, 270, 63, 'fffaf0'); s.fill(ell(s, 205, 72, 12, 8), hexc('3a6cb0')); s.fill(np.abs(np.hypot((s.X - 205) / 12, (s.Y - 72) / 8) - 1) < .1, hexc(GD)); s.fill(ell(s, 205, 72, 8, 5.6) & ((s.X.astype(int) % 4 == 0) | (np.abs(s.Y - 72) < .6)), hexc('d8e8f4')); [fig(s, x, 60, 2.3, hair=h_, coat='2c4c8c') for x, h_ in ((176, '5a4030'), (232, '1c1a20'))]; bar_(s, 140, 58, 270, 62, 'fffaf0'); carpet(s, 86, '8a3040', 72, 96); crowd(s, ((52, 92, 2.4), (76, 96, 2.6), (330, 91, 2.4), (362, 97, 2.6), (386, 92, 2.4)), seed=2422); [bar_(s, x, 88, x + 7, 96, '4a4a58') for x in (84, 370)]; s.indoor = True; return s

@scene
def ny_pingpong():
    """신속대응군 대기실: 탁구대 세 개, 벽의 숫자 34, 언제든 뛰어나갈 문"""
    s = Scene('nyi', 2431); s.t = dict(s.t, amb=.92, ambc=(1.0, 1.0, .98)); s.fill(np.ones((H, W), bool), hexc('b8c4cc')); bar_(s, 0, 44, W, 72, '3a5078'); bar_(s, 0, 43, W, 45, 'f0a030'); bar_(s, 0, 0, W, 5, 'e8f0f4'); [s.glowfill(s.rect(x, 2, x + 50, 4.4), hexc('f4fcff'), .9) for x in (40, 180, 320)]; floor_(s, 72, '8a9a88', 'tile'); bar_(s, 24, 12, 92, 38, '1c2230'); num(s, '34', 36, 16, 3.4, 'ff8a50', 1.0); [bar_(s, 66, y, 86, y + 1.6, 'ff8a50', lit=False) for y in (20, 25, 30)]
    bar_(s, 326, 8, 396, 74, 'c83c3c'); bar_(s, 330, 12, 392, 74, 'e85c50'); bar_(s, 360, 12, 362, 74, '8a2c2c'); s.glowfill(s.rect(340, 3, 382, 7), hexc('5af08a'), .8); [bar_(s, x, 40, x + 6, 43, 'f4f4f0') for x in (350, 366)]
    for i, c in enumerate(('2c3850',) * 6): x = 118 + i * 32; bar_(s, x, 14, x + 26, 42, '8a98a8'); bar_(s, x + 1, 15, x + 25, 41, '9aa8b8'); bar_(s, x + 6, 18, x + 20, 38, c); bar_(s, x + 5, 24, x + 8, 28, 'f0a030')
    for x, y, k in ((86, 82, .9), (205, 88, 1.15), (328, 82, .9)): s.fill(s.poly([(x - 36 * k, y - 10 * k), (x + 36 * k, y - 10 * k), (x + 42 * k, y), (x - 42 * k, y)]), hexc('2a7a5c')); s.fill(s.poly([(x - 42 * k, y), (x + 42 * k, y), (x + 42 * k, y + 2), (x - 42 * k, y + 2)]), hexc('f4f4f0')); bar_(s, x - 36 * k, y - 5.4 * k, x + 36 * k, y - 4.6 * k, 'f4f4f0'); bar_(s, x - .8, y - 16 * k, x + .8, y + 1, 'f4f4f0'); [bar_(s, x + a * k, y + 2, x + a * k + 2, y + 11 * k, '4a5a6a') for a in (-36, 34)]
    [fig(s, x, y, k, **NAO, arm='out' if d else None) or s.fill(s.rect(x - 1.8 * k, y - 5.8 * k, x - 1 * k, y - 4.9 * k), hexc('f0a030')) for x, y, k, d in ((36, 90, 2.7, 1), (138, 90, 2.7, 0), (144, 98, 3.0, 1), (268, 98, 3.0, 0))]; s.fill(s.disc(216, 66, 1.4), hexc('ffffff'), lit=False); s.fill(s.disc(98, 70, 1.2), hexc('ffffff'), lit=False); [s.fill(s.disc(x, y, 1.2), hexc('ffffff')) for x, y in ((60, 97), (300, 96), (380, 92), (240, 98))]; s.indoor = True; return s

@scene
def ny_ferry():
    """허드슨강 선착장: 탑을 도는 유람선, 요트 정박지, 순금색 깃발 하나"""
    s = Scene('nyd', 2441); s.sky(horizon=54, cloud_y=(10, 28)); sky_ny(s, 54, 2442, .55, .7, x0=250); water(s, 52, H, 2443); nytower(s, 92, 24, -4, 58); streak(s, 92, 64, 12, 10, 'fff0d0', .6); s.fill(s.poly([(0, 52), (40, 48), (52, 54), (0, 56)]), hexc('8ab088'))
    s.fill(s.poly([(140, 62), (270, 62), (258, 78), (152, 78)]), hexc('fbf6e8')); s.fill(s.poly([(143, 68), (267, 68), (264, 72), (146, 72)]), hexc('3a6cb0')); bar_(s, 158, 50, 250, 62, 'ffffff'); [s.fill(s.rect(x, 53, x + 7, 59), hexc('6ab0d8')) for x in range(162, 246, 10)]; bar_(s, 166, 42, 240, 50, 'f4ecd8'); [bar_(s, x, 36, x + 1, 42, 'c8b080') for x in range(168, 240, 8)]; bar_(s, 166, 35, 240, 37, 'c83c3c'); bar_(s, 216, 26, 226, 36, 'c83c3c'); bar_(s, 216, 28, 226, 30, 'fbf6e8'); [fig(s, x, 43, 1.1, coat=c) for x, c in ((174, 'e87858'), (186, 'f0c050'), (198, '5ab8b0'), (232, '8a5a9a'))]; fog(s, 79, 1.6, .8, 2444, 'ffffff', 14, 2, .4)
    for i, (x, h, c) in enumerate(((296, 40, 'f4f4f0'), (318, 46, 'f4f4f0'), (342, 54, 'f8e8b0'), (372, 44, 'f4f4f0'), (394, 38, 'f4f4f0'))): s.fill(s.poly([(x - 10, 74), (x + 10, 74), (x + 7, 80), (x - 7, 80)]), hexc(c)); bar_(s, x - .6, 74 - h, x + .8, 74, 'c8c0b0'); s.fill(s.poly([(x + 1, 74 - h + 6), (x + 9, 72), (x + 1, 72)]), hexc('ffffff'), .9)
    s.fill(s.poly([(343, 20), (358, 22), (356, 28), (343, 29)]), hexc('ffd040'), lit=False); s.fill(s.disc(349, 24.6, 2), hexc('b8842c')); s.fill(s.poly([(110, 88), (W, 84), (W, H), (96, H)]), hexc('b08c60')); s.fill(s.poly([(110, 88), (W, 84), (W, 86), (109, 90)]), hexc('e0c090')); [s.fill(s.line([(140 + i * 24, 87), (130 + i * 28, H)], 1), hexc('8a6844'), .8) for i in range(11)]
    bar_(s, 124, 58, 146, 74, '3a6cb0'); bar_(s, 126, 60, 144, 72, 'fffdf4'); bar_(s, 133, 74, 137, 92, '8a6844'); [bar_(s, 128, y, 142, y + 1, '4a5a7a') for y in (63, 66, 69)]; [bar_(s, x, 82, x + 5, 98, '7a5a3c') for x in (112, 200, 300, 400)]; [s.fill(s.line([(x + 5, 86), (x + 50, 90), (x + 95, 86)], 1), hexc('d8c8a8')) for x in (112, 205, 305)]; return s

@scene
def ny_bagel():
    """새벽 다섯 시의 베이글 가게: 네 마디 안에 주문하는 줄, 김 서린 유리, 구멍 난 간판"""
    s = Scene('nye', 2451); s.sky(horizon=70, cloud_y=(8, 20)); sky_ny(s, 80, 2452, .4, .85, 40, x0=0, x1=80); bar_(s, 76, 0, W, 84, 'a8584a'); [bar_(s, 76, y, W, y + .8, '8c4638') for y in range(3, 84, 5)]; [s.fill(s.rect(x + (j % 2) * 6, y, x + (j % 2) * 6 + .8, y + 5), hexc('8c4638')) for j, y in enumerate(range(-2, 34, 5)) for x in range(78, W, 12)]; [bar_(s, x, 0, x + 26, 18, 'e8dcc4') or s.fill(s.rect(x + 3, 0, x + 23, 15), hexc('4c5c86')) for x in (100, 170, 240, 310, 374)]
    s.fill(s.rect(0, 84, W, H), hexc('7a7078')); bar_(s, 0, 83, W, 85.4, 'b0a4a4'); [s.fill(s.line([(x, 85), (x - 14, H)], 1), hexc('665c66')) for x in range(20, W + 20, 40)]
    bar_(s, 130, 34, 330, 84, '2c4438'); s.fill(s.rect(136, 40, 254, 78), hexc('ffd890'), lit=False); s.fill(s.rect(264, 40, 296, 84), hexc('ffe4a8'), lit=False); s.fill(s.rect(304, 40, 324, 78), hexc('ffd890'), lit=False); bar_(s, 262, 38, 265, 84, '1c3028'); bar_(s, 295, 38, 298, 84, '1c3028'); s.lamps += [(196, 60, 120, hexc('ffcc80'), 1.0), (280, 66, 80, hexc('ffd890'), .8)]
    [s.fill(s.poly([(126 + i * 13, 34), (139 + i * 13, 34), (137 + i * 13.4, 44), (123 + i * 13.4, 44)]), hexc(['f4ecd8', '3a7a5a'][i % 2])) for i in range(16)]
    def bg(x, y, q, c='d8944a'): d = np.hypot(s.X - x, (s.Y - y) * 1.15); s.fill((d < q) & (d > q * .38), hexc(c)); s.fill((d < q * .85) & (d > q * .5) & (s.Y < y), hexc(c) * 1.2); [s.fill(s.rect(x + np.cos(a) * q * .7, y + np.sin(a) * q * .6, x + np.cos(a) * q * .7 + 1, y + np.sin(a) * q * .6 + 1), hexc('fff4d8')) for a in np.arange(7) * .9]
    bg(196, 24, 11); [bg(146 + (i % 9) * 13, 50 + (i // 9) * 10, 4.6, ['d8944a', 'b87434', 'e8b060'][i % 3]) for i in range(18)]; [bar_(s, 138, y, 252, y + 1.4, 'a87048') for y in (55.6, 65.6)]; fig(s, 226, 78, 2.4, hair='f8f8f4', coat='f8f8f4', skin='c89068'); bar_(s, 136, 70, 254, 78, 'c89464'); s.fill(s.rect(136, 40, 254, 50) & (s.noise(16, 5, 2, seed=2453) > .5), hexc('ffffff'), .35, lit=False)
    crowd(s, ((296, 98, 3.0), (318, 98, 2.9), (338, 99, 3.1), (359, 98, 2.9), (380, 99, 3.0), (401, 98, 3.0)), cols=('4a4a58', '3a4a6a', '6a6e78', '8a5a3c', 'c8b48c'), seed=2454); bar_(s, 96, 66, 98, 98, '4a4a52'); s.fill(s.rect(88, 60, 106, 70), hexc('f0c040')); bar_(s, 89, 64, 105, 65.6, '2a2a34'); steam_(s, 50, 92, 8, .5); return s

@scene
def ny_park():
    """센트럴 파크의 돌 체스 탁자: 열세 번째 자리의 하품하는 젊은이, 나무 너머 빌딩들"""
    s = Scene('nyd', 2461); s.sky(horizon=50, cloud_y=(8, 22)); sky_ny(s, 56, 2462, .5, .95); r = rnd(2463); n = s.noise(9, 6, 3, seed=2464); m = (s.Y > 34 + n * 22 + 6 * np.sin(s.X / 31)) & (s.Y < 66); s.fill(m, hexc('6a9c58')); s.fill(m & (s.noise(5, 3, 2, seed=2465) > .55), hexc('8abc68')); s.fill(m & (s.noise(5, 3, 2, seed=2466) > .62), hexc('4a7c48'))
    s.fill(s.rect(0, 62, W, H), hexc('9cc474')); s.fill(s.rect(0, 62, W, H) & (s.noise(12, 2, 2, seed=2467) > .58), hexc('8ab464')); s.fill(s.poly([(0, 86), (W, 78), (W, H), (0, H)]), hexc('d8cbb0')); s.fill(s.poly([(0, 86), (W, 78), (W, 80), (0, 88)]), hexc('b8a888'))
    for x, h in ((22, 74), (392, 78)): bar_(s, x - 4, 90 - h * .5, x + 4, 90, '6a5040'); [s.fill(s.disc(x + a, 90 - h * .62 + b, q), hexc(c)) for a, b, q, c in ((0, -6, 22, '5a8c4c'), (-16, 4, 15, '5a8c4c'), (17, 3, 16, '5a8c4c'), (-6, -14, 14, '7aac5c'), (10, -10, 12, '7aac5c'), (-14, 0, 8, '8abc68'))]
    OLD = [dict(hair='f0f0ea', coat=c, legs='4a4a54', skin=k) for c, k in (('8a5a3c', 'e8c4a4'), ('3a5878', '8a5a3c'), ('a84a3c', 'f0d4bc'), ('5a7a5a', 'c89068'), ('6a5a7a', 'e8c4a4'))]
    def tb(x, y, k, a, b):
        fig(s, x - 17 * k, y + 1, 2.5 * k, **a); fig(s, x + 17 * k, y + 1, 2.5 * k, **b); s.fill(ell(s, x, y - 11 * k, 12 * k, 3.4 * k), hexc('c8c4b8')); b_ = ell(s, x, y - 11.6 * k, 9 * k, 2.4 * k); s.fill(b_ & (((s.X - x + 200) / (2.2 * k)).astype(int) + (s.Y / (1.3 * k)).astype(int) & 1 == 0), hexc('4a4a54')); bar_(s, x - 3 * k, y - 8 * k, x + 3 * k, y, 'a8a498'); [bar_(s, x + a_ * k, y - 14.6 * k, x + (a_ + 1.2) * k, y - 12 * k, c) for a_, c in ((-6, 'ffffff'), (-2, '2a2a34'), (2, 'ffffff'), (5, '2a2a34'))]
    tb(92, 86, .9, OLD[0], OLD[1]); tb(168, 90, 1.0, OLD[2], OLD[3]); tb(318, 88, .95, OLD[4], OLD[0]); tb(246, 97, 1.2, dict(hair='c8a868', coat='f4f0e8', legs='3a4a6a', skin='f0d4bc'), OLD[1]); [s.fill(s.disc(x, y, 1.6), hexc('8a92a0')) for x, y in ((60, 96), (66, 97), (204, 97))]; return s

@scene
def ny_record():
    """지하의 중고 레코드 가게: 손글씨 상자들, 벽의 앨범, 도는 판 하나"""
    s = Scene('nyi', 2471); s.t = dict(s.t, amb=.66); s.fill(np.ones((H, W), bool), hexc('6a4a44')); [bar_(s, 0, y, W, y + .8, '5a3c38') for y in range(3, 74, 6)]; [s.fill(s.rect(x + (j % 2) * 8, y, x + (j % 2) * 8 + .8, y + 6), hexc('5a3c38')) for j, y in enumerate(range(-3, 74, 6)) for x in range(0, W, 16)]; floor_(s, 76, '5a4438', 'plank'); r = rnd(2472); C = ['e87858', '5ab8b0', 'f0c050', '8a6ab0', 'e8dcc0', '3a6cb0', 'c83c3c', '4a9a5c']
    for j in range(3):
        for i in range(13): x, y = 66 + i * 22, 5 + j * 20; c = C[int(r.integers(8))]; bar_(s, x, y, x + 17, y + 16, c); [lambda: s.fill(s.disc(x + 8.5, y + 8, 5), hexc(C[int(r.integers(8))])), lambda: bar_(s, x + 2, y + 9, x + 15, y + 14, C[int(r.integers(8))]), lambda: s.fill(s.poly([(x, y + 16), (x + 17, y), (x + 17, y + 16)]), hexc(C[int(r.integers(8))])), lambda: [bar_(s, x + 3 + q * 4, y + 3, x + 5 + q * 4, y + 13, C[int(r.integers(8))]) for q in range(3)]][int(r.integers(4))]()
    [s.fill(s.poly([(0, 84 - i * 14), (56 - i * 7, 84 - i * 14), (56 - i * 7, 90 - i * 14 + 8), (0, 90 - i * 14 + 8)]), hexc('8a7468') * (1 - i * .06)) or bar_(s, 0, 83 - i * 14, 56 - i * 7, 85 - i * 14, 'b8a090') for i in range(6)]; s.fill(s.poly([(0, 0), (30, 0), (16, 14), (0, 14)]), hexc('a8d4ec'), lit=False)
    for x, w in ((74, 78), (162, 78), (250, 70)): bar_(s, x, 76, x + w, 97, 'a87048'); bar_(s, x, 76, x + w, 78, 'd8a468'); [s.fill(s.rect(x + 3 + i * 3.4, 69 + (i * 7 % 3), x + 5.6 + i * 3.4, 77), hexc(C[(i * 5 + x) % 8])) for i in range(int(w / 3.6))]; bar_(s, x + w / 2 - 16, 82, x + w / 2 + 16, 91, 'fbf4e0'); [bar_(s, x + w / 2 - 12, 85 + q * 3, x + w / 2 + 12 - q * 9, 86 + q * 3, '4a3a34') for q in (0, 1)]
    bar_(s, 336, 66, 402, 70, 'd8a468'); bar_(s, 340, 70, 398, 98, '8a5a3c'); bar_(s, 344, 60, 380, 66, '3a2c28'); s.fill(ell(s, 360, 60, 14, 3.4), hexc('16161c')); s.fill(ell(s, 360, 60, 4, 1), hexc('e87858')); s.fill(np.abs(np.hypot((s.X - 360) / 9, (s.Y - 60) / 2.2) - 1) < .1, hexc('4a4a58')); s.fill(s.line([(378, 52), (376, 58), (366, 60)], 1), hexc('d8dce4')); fig(s, 392, 68, 2.7, hair='8a8a90', coat='3a5848', skin='8a5a3c'); bar_(s, 336, 66, 402, 70, 'd8a468'); [s.fill(s.line([(x, 0), (x, 8)], 1), hexc('2a1c18')) or s.glowfill(s.disc(x, 10, 2.6), hexc('ffd890'), 1.0) or s.lamps.append((x, 12, 110, hexc('ffc878'), 1.1)) for x in (120, 230, 350)]; s.indoor = True; return s

@scene
def ny_theater():
    """브로드웨이: 낮에도 켜진 전구 만 개, 붉은 바다가 그려진 제일 큰 간판, 노란 택시"""
    s = Scene('nye', 2481); s.sky(horizon=70, cloud_y=(8, 24)); sky_ny(s, 88, 2482, .3, 1.0, 120); 
    bar_(s, 0, 8, 118, 86, '4a3a5c'); bar_(s, 296, 4, W, 86, '3c3458'); bar_(s, 110, 16, 304, 86, '5a3a48'); s.fill(s.rect(0, 86, W, H), hexc('5a5464')); bar_(s, 0, 84, W, 87, 'a89ca4'); [s.fill(s.poly([(40 + i * 60, 93), (62 + i * 60, 93), (58 + i * 60, 95), (36 + i * 60, 95)]), hexc('f0d890'), .8) for i in range(7)]
    b = s.rect(124, 10, 290, 56); bar_(s, 119, 5, 295, 61, 'c89a48'); s.fill(b, s.vgrad([(10, hexc('ff9a60')), (32, hexc('ffd890')), (33, hexc('c83040')), (56, hexc('7a1830'))]), lit=False); s.fill(b & (s.disc(206, 32, 12)) & (s.Y < 33), hexc('fff4d0'), lit=False); s.fill(b & (s.Y > 33) & (np.sin(s.X / 5 + s.Y) > .5) & (s.Y.astype(int) % 3 == 0), hexc('ff7a70'), lit=False); fig(s, 180, 46, 2.6, hair='f0c050', coat='f4f4f0', arm='up'); [fig(s, x, 48, 2.0, coat='1c1a28') for x in (160, 226, 246)]
    [s.glowfill(s.disc(x, y, 1.2), hexc('fff0b0' if (x // 6) % 2 else 'ffb060'), 1.1) for x in range(120, 296, 6) for y in (7, 59)]; [s.glowfill(s.disc(x, y, 1.2), hexc('fff0b0' if (y // 6) % 2 else 'ffb060'), 1.1) for x in (121, 293) for y in range(12, 58, 6)]; s.fill(s.poly([(116, 64), (298, 64), (310, 72), (104, 72)]), hexc('fbf0d0'), lit=False); [bar_(s, 128 + i * 11, 66.4, 135 + i * 11, 69.6, 'c83040', lit=False) for i in range(15)]; s.lamps += [(206, 40, 180, hexc('ffb070'), .9), (206, 72, 120, hexc('ffe0a0'), .9)]; s.fill(s.rect(130, 72, 282, 85), hexc('ffd890'), lit=False); [bar_(s, x, 72, x + 2, 86, '8a4438') for x in range(130, 284, 19)]
    neon(s, 14, 18, 30, 74, 'ff6a9a', 1.0, 60); [bar_(s, 17, y, 27, y + 5, 'fff0f8', lit=False) for y in range(22, 72, 9)]; neon(s, 44, 26, 104, 46, '5ad8f0', .9, 60); [bar_(s, 50 + i * 9, 31, 56 + i * 9, 41, '183848', lit=False) for i in range(6)]; neon(s, 316, 14, 396, 36, 'f0d040', .9, 70); [bar_(s, 323 + i * 12, 19, 331 + i * 12, 31, '4a3010', lit=False) for i in range(6)]; neon(s, 330, 46, 384, 60, '8af070', .9, 50)
    for x, d in ((66, 1), (352, 1)): s.fill(s.poly([(x - 26, 96), (x - 26, 88), (x - 14, 86), (x - 8, 80), (x + 10, 80), (x + 16, 86), (x + 27, 89), (x + 27, 96)]), hexc('f8c830')); s.fill(s.poly([(x - 11, 86), (x - 6, 81.6), (x + 1, 81.6), (x + 1, 86)]) | s.poly([(x + 3, 86), (x + 3, 81.6), (x + 9, 81.6), (x + 13, 86)]), hexc('2c3a58')); [s.fill(s.disc(x + a, 96, 4), hexc('1c1c26')) for a in (-15, 16)]; bar_(s, x - 4, 77, x + 5, 80, 'fff4c0')
    crowd(s, ((132, 92, 2.3), (150, 94, 2.4), (170, 93, 2.3), (196, 95, 2.5), (218, 93, 2.3), (244, 94, 2.4), (268, 93, 2.3), (286, 95, 2.4)), seed=2483); return s

@scene
def ny_library():
    """시립 도서관 계단: 졸고 있는 돌사자 두 마리, 아치 세 개, 계단에서 책 읽는 사람들"""
    s = Scene('nyd', 2491); s.sky(horizon=60, cloud_y=(8, 22)); sky_ny(s, 74, 2492, .5, .95); bar_(s, 58, 12, 352, 74, 'ece0c8'); s.fill(s.poly([(130, 12), (205, -4), (280, 12)]), hexc('f8f0dc')); bar_(s, 54, 10, 356, 15, 'f8f0dc'); [bar_(s, 58, y, 352, y + .8, 'd4c6aa') for y in (22, 34, 46, 58)]
    for x in (118, 205, 292): bar_(s, x - 20, 20, x + 20, 74, 'd8caae'); s.fill(s.rect(x - 14, 36, x + 14, 74) | (ell(s, x, 36, 14, 12)), hexc('6a7a94')); s.fill(s.rect(x - 9, 48, x + 9, 74), hexc('4a3a34')); s.fill(s.rect(x - 7, 50, x + 7, 74), hexc('8a6a44'))
    pillars(s, 74, 94, 2, 16, 74, 7); pillars(s, 156, 168, 2, 16, 74, 7); pillars(s, 243, 255, 2, 16, 74, 7); pillars(s, 316, 336, 2, 16, 74, 7)
    for i in range(6): s.fill(s.rect(40 - i * 8, 73 + i * 4.4, 370 + i * 8, 78 + i * 4.4), hexc('f0e6d0') * (1 - .09 * (i % 2))); bar_(s, 40 - i * 8, 73 + i * 4.4, 370 + i * 8, 74 + i * 4.4, 'fffdf4')
    s.fill(s.rect(0, 97, W, H), hexc('c8bca4'))
    for x, d in ((66, 1), (344, -1)):
        bar_(s, x - 32, 76, x + 32, 99, 'd8ccb4'); bar_(s, x - 34, 74, x + 34, 78, 'f4ecd8'); c = hexc('e0dcd0'); s.fill(ell(s, x - d * 6, 66, 22, 8.6), c); s.fill(ell(s, x - d * 20, 65, 9, 9), c * .95); s.fill(s.rect(min(x, x + d * 28), 70, max(x, x + d * 28), 75), c * .93); s.fill(s.disc(x + d * 16, 57, 11), c * .84); [s.fill(s.disc(x + d * 16 + 10 * np.cos(a), 57 + 10 * np.sin(a), 3), c * .8) for a in np.arange(10) * .63]; s.fill(s.disc(x + d * 18, 58, 7), c * 1.05); s.fill(ell(s, x + d * 22, 61, 4, 3), c * 1.1); [s.fill(s.line([(x + d * a - 1.6, 56.4), (x + d * a, 57.4), (x + d * a + 1.6, 56.4)], 1), hexc('6a6458')) for a in (15, 21)]; s.fill(s.disc(x + d * 24, 59.4, 1.2), hexc('6a6458')); s.fill(s.line([(x - d * 28, 66), (x - d * 32, 72), (x - d * 26, 75)], 2), c * .85)
    [fig(s, x, y, 2.2, hair=h_, coat=c, legs='4a4a5a') or bar_(s, x - 4, y - 11, x + 4, y - 8, 'fffdf4') for x, y, h_, c in ((136, 90, '5a4030', 'e87858'), (186, 95, '1c1a20', '5ab8b0'), (238, 88, 'c8a868', '8a5a9a'), (268, 96, '8a8a90', '4a6a8a'))]; [s.fill(s.disc(x, y, 1.8), hexc('8a92a0')) for x, y in ((210, 97), (218, 98), (66, 46), (112, 98))]; return s

@scene
def ny_gukbap():
    """32번가 국밥집: 김 오르는 뚝배기, 벽을 덮은 명함, 새벽의 네온"""
    s = Scene('nyi', 2501); s.t = dict(s.t, amb=.72); s.fill(np.ones((H, W), bool), hexc('d8b88c')); [bar_(s, x, 0, x + 1, 74, 'c4a274') for x in range(5, W, 11)]; bar_(s, 0, 50, W, 74, '8a5434'); bar_(s, 0, 49, W, 51, 'b87848'); floor_(s, 74, '6a4c3c', 'tile'); r = rnd(2502); [s.fill(s.poly([(x, y), (x + 8, y + t), (x + 7.6, y + 5 + t), (x - .4, y + 5)]), hexc(['fffdf4', 'f4ecd8', 'e8f0f4', 'fff4c8'][int(r.integers(4))])) or bar_(s, x + 1.4, y + 1.8, x + 5.6, y + 2.6, '6a6a78') for j in range(6) for i in range(15) for x, y, t in ((14 + i * 9.6 + r.uniform(-1, 1), 6 + j * 7 + r.uniform(-1, 1), r.uniform(-1, 1)),)]
    s.fill(s.rect(300, 8, 394, 60), hexc('141c38'), lit=False); [bar_(s, x, 60 - h, x + 12, 60, '222e58', lit=False) for x, h in ((302, 30), (316, 40), (330, 24), (346, 44), (362, 32), (378, 38))]; lit_windows(s, s.rect(302, 22, 392, 58), 40, 2503); [bar_(s, x, 6, x + 3, 62, 'b87848') for x in (297, 346, 393)]; bar_(s, 297, 5, 396, 8, 'b87848'); bar_(s, 297, 60, 396, 64, 'b87848'); neon(s, 310, 14, 336, 26, 'ff5a5a', 1.0, 50); neon(s, 358, 14, 384, 20, '5ae0a0', .9, 40)
    bar_(s, 172, 6, 286, 46, 'a87048'); bar_(s, 175, 9, 283, 43, '3a2c28'); [bar_(s, 180, 13 + i * 8, 238 - (i % 2) * 8, 16 + i * 8, 'fbf4e0') or bar_(s, 256, 13 + i * 8, 276, 16 + i * 8, 'f0c050') for i in range(4)]
    bar_(s, 0, 72, 268, 77, 'd8a468'); bar_(s, 0, 77, 264, 98, 'a87048'); [bar_(s, x, 80, x + 30, 95, 'b88050') for x in range(6, 260, 36)]; 
    for x in (46, 118, 196): s.fill(ell(s, x, 72, 13, 3), hexc('2c2420')); s.fill(s.poly([(x - 13, 66), (x + 13, 66), (x + 10, 73), (x - 10, 73)]), hexc('2c2420')); s.fill(ell(s, x, 66, 13, 3), hexc('3c302a')); s.fill(ell(s, x, 66, 11, 2.2), hexc('f0dcb4')); [s.fill(s.disc(x + a, 65.8, 1.3), hexc(c)) for a, c in ((-5, '5aa050'), (0, 'c8866a'), (5, '5aa050'), (3, 'd8483c'))]; steam_(s, x - 3, 60, 8, .6); steam_(s, x + 5, 58, 6, .45)
    [s.fill(ell(s, x, 71, 6, 1.8), hexc('fbf6e8')) or s.fill(ell(s, x, 70.4, 4, 1), hexc(c)) for x, c in ((72, 'd8483c'), (86, 'f0c050'), (146, 'd8483c'), (226, '7aa050'))]; [bar_(s, x, 64, x + 5, 72, 'd8dce0') for x in (164, 240)]
    fig(s, 82, 72 + 0, 2.9, hair='3a2a28', coat='c8484a', skin='ecc8a8') if False else None; [s.fill(ell(s, x, 86, 9, 2.4), hexc('c83c3c')) or bar_(s, x - 1, 88, x + 1, 99, 'a8b0bc') for x in (290, 320, 350)]; fig(s, 334, 97, 3.2, hair='2a2a34', coat='4a4a58'); bar_(s, 326, 84, 332, 94, '3a2c28'); s.lamps += [(120, 40, 140, hexc('ffd890'), 1.1), (230, 40, 90, hexc('ffd890'), .7)]; s.indoor = True; return s

@scene
def ny_harlem():
    """간판 없는 작은 식당과 벽돌 계단: 창문의 누런 종이, 노란 불빛, 튀긴 바나나 냄새"""
    s = Scene('nye', 2511); s.sky(horizon=70, cloud_y=(8, 22)); [bar_(s, x, y0, x + w, 86, c) or [bar_(s, x, y, x + w, y + .7, '7a4238', .7) for y in range(y0 + 3, 86, 5)] or bar_(s, x - 1, y0 - 3, x + w + 1, y0 + 2, 'd0b8a0') for x, w, y0, c in ((0, 88, 4, 'a05848'), (88, 96, -2, 'b46a50'), (184, 130, 2, '94504a'), (314, 96, -2, 'a8604c'))]
    for x, y in ((14, 10), (52, 10), (102, 8), (142, 8), (198, 10), (236, 10), (276, 10), (328, 8), (368, 8), (14, 42), (52, 42), (328, 40), (368, 40)): bar_(s, x - 1, y - 2, x + 23, y + 25, 'd8c4a8'); L = (x * 7 + y) % 3; (s.glowfill(s.rect(x + 2, y, x + 20, y + 22), hexc('ffd080'), .5) if L == 0 else s.fill(s.rect(x + 2, y, x + 20, y + 22), hexc('4a4a70'))); bar_(s, x + 10.4, y, x + 11.6, y + 22, 'd8c4a8'); bar_(s, x + 2, y + 10, x + 20, y + 11.2, 'd8c4a8')
    s.fill(s.rect(0, 86, W, H), hexc('6e6470')); bar_(s, 0, 84, W, 87, 'b0a0a0'); bar_(s, 190, 42, 308, 86, '2c5a50'); s.fill(s.rect(196, 48, 262, 78), hexc('ffd890'), lit=False); s.fill(s.rect(272, 48, 300, 86), hexc('ffc870'), lit=False); bar_(s, 270, 46, 273, 86, '1c4038'); bar_(s, 299, 46, 302, 86, '1c4038'); bar_(s, 284, 48, 285.4, 86, '1c4038'); s.lamps += [(230, 64, 110, hexc('ffcc80'), 1.2), (286, 70, 80, hexc('ffc870'), 1.0)]
    [s.fill(s.poly([(186 + i * 14, 42), (200 + i * 14, 42), (198 + i * 14.3, 50), (183 + i * 14.3, 50)]), hexc(['f0b040', 'c84a3a'][i % 2])) for i in range(9)]; s.fill(s.poly([(204, 54), (226, 53), (227, 70), (205, 71)]), hexc('f0dca0')); [bar_(s, 207, y, 224 - (y % 3) * 3, y + 1.2, '5a4030') for y in (57, 60, 63, 66)]; [fig(s, x, 78, 2.2, hair='1c1a20', coat=c, skin='7a4a30') for x, c in ((238, '4a9a5c'), (252, 'f0c040'))]; bar_(s, 196, 72, 262, 78, 'a87048'); [s.fill(s.line([(x, 70), (x + 5, 68.4), (x + 8, 70)], 2), hexc('f0b840')) for x in (230, 242)]
    for i in range(5): bar_(s, 100 - i * 4, 62 + i * 5, 168 + i * 4, 68 + i * 5, 'b89c88'); bar_(s, 100 - i * 4, 62 + i * 5, 168 + i * 4, 63.4 + i * 5, 'd8c0a8')
    bar_(s, 116, 30, 152, 62, '3a5c88'); bar_(s, 118, 33, 133, 62, '4a6c98'); bar_(s, 135, 33, 150, 62, '4a6c98'); [s.fill(s.line([(x, 46), (x + d * 20, 84)], 2), hexc('2a2a34')) for x, d in ((104, -1), (164, 1))]; fig(s, 124, 84, 2.4, hair='1c1a20', coat='e87858', skin='8a5a3c'); fig(s, 146, 79, 2.3, hair='c8c8c0', coat='5a4a7a', skin='7a4a30'); steam_(s, 300, 40, 7, .5)
    crowd(s, ((332, 96, 2.8), (356, 97, 2.7)), seed=2512); bar_(s, 34, 78, 40, 90, 'c83c3c'); s.fill(s.disc(37, 77, 3.4), hexc('c83c3c')); bar_(s, 31, 82, 43, 84, 'c83c3c'); s.fill(s.poly([(386, 88), (392, 60), (398, 60), (404, 88)]), hexc('5a4a44'), 0); return s

# ================================================================ 서울: 오월의 담장
def rosewall(s, x0, x1, y0, y1, seed=1, n=120, dense=.5, fall=True):
    """담장을 넘어 흘러내린 붉은 장미 덩굴"""
    r = rnd(seed); day = s.t['amb'] > .9; edge = y0 + (y1 - y0) * (.45 + .32 * np.sin(s.X / 23 + seed) + .16 * np.sin(s.X / 9 + 2 * seed)); m = (s.X >= x0) & (s.X <= x1) & (s.Y > y0 - 6 - 4 * np.sin(s.X / 13 + seed) - 3 * s.noise(6, 4, 2, seed=seed)) & (s.Y < edge + 8 * s.noise(5, 3, 2, seed=seed + 1))
    g = ('3f7a44', '5a9c50', '2c5c38') if day else ('2c5440', '3c6c4c', '1c3a30'); s.fill(m, hexc(g[0])); s.fill(m & (s.noise(3, 2, 2, seed=seed + 2) > .55), hexc(g[1])); s.fill(m & (s.noise(4, 3, 2, seed=seed + 3) > .62), hexc(g[2])); ys, xs = np.where(m); idx = r.integers(0, len(xs), n)
    for i, k in enumerate(idx): x, y, q = xs[k], ys[k], r.uniform(1.5, 3.2); s.fill(s.disc(x, y, q), hexc(['d8344c', 'c02840', 'f05a6a'][i % 3])); s.fill(s.disc(x - q * .3, y - q * .3, q * .45), hexc('ff8a94' if day else 'f07a88')); (q > 2.4) and s.fill(s.rect(x, y, x + 1, y + 1), hexc('8a1830'))
def seoul(theme, seed, wins):
    s = Scene(theme, seed); s.sky(horizon=60, cloud_y=(10, 32)); s.skyline(66, 40, seed + 1, .55, 'b1', .05, wins=wins); tower(s, 96, 16, -4, 62); s.skyline(74, 54, seed + 2, .3, 'b2', .02, wins=wins); day = s.t['amb'] > .9
    s.fill(s.rect(0, 74, W, H), hexc('b8aca0' if day else '6a5e64')); s.fill(s.rect(0, 74, W, H) & (s.noise(14, 2, 2, seed=seed + 3) > .6), hexc('c8bcb0' if day else '786a70')); c = 'c87a5c' if day else '8a5450'
    s.fill(s.poly([(150, 44), (W, 30), (W, 90), (150, 80)]), hexc(c)); [s.fill(s.line([(150, 48 + i * 6), (W, 35 + i * 9)], 1), hexc(c) * .82) for i in range(6)]; [s.fill(s.line([(x, 44 - (x - 150) * .054), (x, 80 + (x - 150) * .038)], 1), hexc(c) * .86) for x in range(162, W, 15)]; s.fill(s.poly([(147, 42), (W, 27), (W, 32), (147, 46)]), hexc('e8dcc8' if day else 'a09088'))
    s.fill(s.poly([(214, 41), (252, 38.6), (252, 84), (214, 82)]), hexc('e8dcc8' if day else 'a09088')); s.fill(s.poly([(218, 45), (248, 43), (248, 84), (218, 82)]), hexc('3a6a5a' if day else '2c4c48')); s.fill(s.disc(243, 64, 1.4), hexc(GD)); s.fill(s.rect(255, 52, 263, 58), hexc('fbf6e8'))
    rosewall(s, 150, 213, 38, 74, seed + 4, 70); rosewall(s, 266, 409, 30, 78, seed + 5, 190); r = rnd(seed + 6); [s.fill(ell(s, x, y, 1.6, .9), hexc('d8344c')) for x, y in zip(r.uniform(150, 404, 40), r.uniform(84, 100, 40))]; bar_(s, 280, 88, 304, 97, 'c89a5c'); [s.fill(s.line([(280 + i * 6, 88), (283 + i * 6, 97)], 1), hexc('a07840')) for i in range(4)]; [s.fill(s.disc(x, 86.6, 2.6), hexc(k_)) for x, k_ in ((284, 'd8344c'), (290, 'f05a6a'), (296, 'c02840'), (301, 'd8344c'))]
    [s.fill(s.poly([(x - 3, 90), (x + 3, 90), (x + 2, 70), (x - 2, 70)]), hexc('6a625c')) for x in ()]; bar_(s, 34, 16, 37, 96, '8a8a94' if day else '4a4a5c'); s.fill(s.line([(36, 18), (54, 16)], 1), hexc('8a8a94' if day else '4a4a5c')); s.fill(s.line([(0, 22), (36, 20), (150, 28), (W, 10)], 1), hexc('3a3a44'), .8); (not day) and (s.glowfill(s.rect(50, 16, 58, 18.4), hexc('ffe0a0'), 1.2), s.lamps.append((54, 26, 80, hexc('ffd890'), 1.2)), s.lamps.append((250, 40, 90, hexc('ffd0a0'), .7))); return s
def cat(s, x, y, k=1.0, c='e8a050'): s.fill(ell(s, x, y - 3 * k, 6 * k, 3 * k), hexc(c)); s.fill(s.disc(x + 6 * k, y - 6 * k, 2.8 * k), hexc(c)); s.fill(s.poly([(x + 4 * k, y - 8 * k), (x + 4.6 * k, y - 11 * k), (x + 6 * k, y - 8.4 * k)]) | s.poly([(x + 6.4 * k, y - 8.4 * k), (x + 8 * k, y - 11 * k), (x + 8.4 * k, y - 7.6 * k)]), hexc(c)); s.fill(s.line([(x - 5 * k, y - 4 * k), (x - 10 * k, y - 8 * k), (x - 9 * k, y - 12 * k)], max(1, round(k))), hexc(c)); s.fill(s.rect(x - 4 * k, y - 1.4 * k, x - 2.4 * k, y) | s.rect(x + 2 * k, y - 1.4 * k, x + 3.6 * k, y), hexc(c) * .9)
@scene
def rose_day():
    """오월의 골목: 담장을 넘은 붉은 장미, 떨어진 것을 담은 바구니, 고양이 한 마리"""
    s = seoul('rsd', 2521, 0); cat(s, 128, 94, 1.1); s.fill(s.disc(137, 86.6, 1.8), hexc('d8344c')); return s
@scene
def rose_evening():
    """저녁의 장미 골목"""
    s = seoul('rse', 2531, 60); cat(s, 128, 94, 1.1); return s
@scene
def rose_night():
    """밤의 장미 골목: 가로등 아래 의자 셋과 수박"""
    s = seoul('rsn', 2541, 150); [fchair(s, x, 96, .9, '5a8ab0') for x in (74, 98, 122)]; s.fill(ell(s, 146, 93, 7, 5), hexc('3c7a4c')); [s.fill(s.line([(146 + a, 88.6), (146 + a * 1.3, 97)], 1), hexc('1c4a30')) for a in (-4, 0, 4)]; cat(s, 186, 97, .8); return s
def rroof(theme, seed, wins):
    s = Scene(theme, seed); s.sky(horizon=60, cloud_y=(12, 34)); s.skyline(66, 40, seed + 1, .5, 'b1', .06, wins=wins); tower(s, 300, 20, -4, 64); s.skyline(76, 54, seed + 2, .28, 'b2', .03, wins=int(wins * 1.4)); s.fill(s.rect(0, 74, W, H), hexc('8a8088')); s.fill(s.rect(0, 74, W, H) & (s.noise(16, 2, 2, seed=seed + 3) > .6), hexc('968c92')); bar_(s, 0, 66, W, 75, 'a89c9c'); bar_(s, 0, 65, W, 67.4, 'd0c0b8')
    for i, x in enumerate((14, 40, 66, 350, 376, 400)): bar_(s, x - 8, 66, x + 8, 78, 'a8584a'); bar_(s, x - 9, 65, x + 9, 68, 'c87060'); rosewall(s, x - 10, x + 10, 54, 72, seed + 10 + i, 14)
    return s
def tv(s, x, y, k=1.0):
    bar_(s, x - 22 * k, y - 4, x + 22 * k, y, 'a87048'); [bar_(s, x + a * k, y, x + a * k + 2, y + 10, '8a5a3c') for a in (-20, 18)]; bar_(s, x - 20 * k, y - 32 * k, x + 20 * k, y - 4, '1c1c26'); return s.rect(x - 17.6 * k, y - 29.6 * k, x + 17.6 * k, y - 6.4)
@scene
def rose_roof_dusk():
    """관리국 옥상의 저녁: 장미 화분, 끌어다 놓은 텔레비전, 불판, 모인 사람들"""
    s = rroof('rse', 2551, 50); v = tv(s, 110, 84, 1.15); s.fill(v, hexc('d8a878'), lit=False); s.fill(v & (s.Y > 70), hexc('b87850'), lit=False); fig(s, 108, 78, 2.6, hair='c8c4bc', coat='3a3a48', skin='6a4028'); s.fill(v & s.rect(118, 62, 121, 78), hexc('2a2a34'), lit=False); s.lamps.append((110, 70, 50, hexc('ffd0a0'), .7)); grill(s, 236, 96); hs(s, 262, 97, 3.1, arm='out'); fig(s, 156, 97, 3.1, **HANJ); fig(s, 74, 98, 2.9, **SOM); fig(s, 296, 97, 3.2, **BAEK); minj(s, 322, 98, 2.9); fig(s, 184, 99, 3.2, **TAE, sword=True); fig(s, 208, 100, 3.25, **HAN); [s.fill(s.line([(x, 20 + 6 * np.sin(x / 40)), (x + 26, 20 + 6 * np.sin((x + 26) / 40))], 1), hexc('3a3a48')) or s.glowfill(s.disc(x, 22 + 6 * np.sin(x / 40), 1.5), hexc('ffe0a0'), 1.0) for x in range(4, W, 26)]; return s
@scene
def rose_roof_night():
    """밤의 옥상: 멈춘 화면 속의 붉은 노을, 같은 모양의 물결과 갈매기, 그것을 세는 사람들"""
    s = rroof('rsn', 2561, 120); v = tv(s, 206, 84, 1.9); s.fill(v, s.vgrad([(28, hexc('7a2840')), (48, hexc('f07a50')), (56, hexc('ffd080')), (57, hexc('a83850')), (78, hexc('4a1c38'))]), lit=False); [s.fill(v & (np.abs(s.Y - (62 + j * 5) - 1.4 * np.sin((s.X - 172) / 6.6 * 2 * np.pi / 2)) < .7), hexc('ffb080'), lit=False) for j in range(3)]; [s.fill(v & s.line([(x - 3, 38), (x - 1, 36.6), (x, 38), (x + 1, 36.6), (x + 3, 38)], 1), hexc('2a1420'), lit=False) for x in range(182, 236, 10)]; s.fill(v & s.disc(206, 54, 5), hexc('fff4d0'), lit=False); s.emis = np.where(v[..., None], hexc('ff8a60') * .3, s.emis); s.lamps.append((206, 62, 120, hexc('ff9a70'), 1.2))
    [bar_(s, 200 + i * 5, 73, 203 + i * 5, 77, 'fff4e0', lit=False) for i in (0, 1)]; fig(s, 152, 98, 3.0, **SOM, arm='out'); fig(s, 118, 98, 3.1, **HANJ); fig(s, 272, 98, 3.3, **BAEK); hs(s, 304, 98, 3.1); fig(s, 246, 100, 3.1, **HAN); fig(s, 86, 99, 3.2, **TAE, sword=True); return s

def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(S9); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S9[n]().finish(os.path.join(out, n + '.png'), ncolors=128); print('ok', n)
if __name__ == '__main__': main()
