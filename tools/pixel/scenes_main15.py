# 본 게임 15챕터 장소 그림. 사용: python3 tools/pixel/scenes_main15.py <폴더> [이름 …]
# 색으로 묶는다: 아침 = 붉은 흙과 하늘빛(보라를 쓰지 않는다) / 밤 = 모래 남회색 → 독의 보라 → 정화의 흰빛 / 다음 날 = 다시 붉은 흙, 빨간 동그라미
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main4 import ver
from scenes_main6 import fog, water, steam_, sit
from scenes_main9 import bar_, ell, boxm
from scenes_main10 import tae, han
from scenes_main12 import mesha, almaz, stent, tents, lantern, truck
from scenes_main13 import eri, asl, para, motes
from scenes_main14 import base, redland, ashland, stk, stakes, rope, goat, joe, eze, hemp, ole, vill, whit, gray, troom, VIL, crys, PST
import kit
S15 = {}
def scene(f): S15[f.__name__] = f; return f

kit.TH.update({
 # 포위의 밤: 모래 남회색
 'snn': dict(sky=[(0, '080c1c'), (34, '141a34'), (60, '2a2c48'), (90, '40384c')], glow=(205, 70, '8068b0', .10), moon=(352, 14, 4), stars=150, cloud=('101630', '2a3050'), haze='2a2c46', amb=.58, ambc=(.95, .96, 1.07),
             lamp='ffc070', win='ffc870', sea=('0c1226', '2a3050', 'ffc080'), b1='4a4a60', b2='30324a', b3='191c30', ground='4c3c48', wall='6a6070', wall2='4a4456', floor='463a48', ceil='14162a', trim='7a5ab0'),
 # 독의 보라
 'snv': dict(sky=[(0, '0c0818'), (34, '201638'), (60, '3c2858'), (90, '583a68')], glow=(205, 50, 'a070e0', .18), moon=None, stars=90, cloud=('1a1230', '3a2a58'), haze='38284e', amb=.60, ambc=(1.0, .94, 1.1),
             lamp='d0a0ff', win='e0b8ff', sea=('140e24', '3a2a58', 'd0a0ff'), b1='544464', b2='382c4c', b3='1e1630', ground='4a3450', wall='6e5c7c', wall2='4c3e5a', floor='463452', ceil='1a1228', trim='9060d0'),
 # 정화의 흰빛
 'snw': dict(sky=[(0, '18203c'), (34, '46507a'), (60, '9aa0c4'), (90, 'dcdcec')], glow=(205, 56, 'ffffff', .40), moon=None, stars=80, cloud=('39426a', 'a8aed0'), haze='a8accc', amb=.86, ambc=(.99, 1.0, 1.05),
             lamp='ffffff', win='ffffff', sea=('4a5478', '9aa4c8', 'ffffff'), b1='9a98b4', b2='74748e', b3='4a4a64', ground='8a7480', wall='d8d4e0', wall2='a8a4b8', floor='80707e', ceil='4a4a64', trim='c8b0f0'),
})
SHR, SHD, VIO, INK = 'f2f0f6', 'b4b0c8', 'a060e8', '16101e'
ONE = lambda: np.ones((H, W), bool)

def wtank(s, x, y, w=44, h=54, c='6a6878'):
    """물탱크"""
    m = s.rect(x, y - h, x + w, y); s.fill(m, hexc(c)); s.fill(m & (s.X > x + w * .66), hexc(c) * .76); s.fill(m & (s.X < x + w * .14), hexc(c) * 1.24); s.fill(ell(s, x + w / 2, y - h, w / 2, 4.6), hexc(c) * 1.3); [s.fill(s.rect(x, y - q, x + w, y - q + 1.2), hexc(c) * .62) for q in (h * .22, h * .5, h * .78)]
def shoe(s, x, y, k, d=1, spear=True, up=False, **kw):
    """구두: 검은 옷의 경호원, 눈을 안 깜박인다"""
    fig(s, x, y, k, hair='1c1a20', coat='2a2834', legs='201e28', skin='c8a07c', **kw); s.fill(s.rect(x - .3 * k, y - 6.8 * k, x + .3 * k, y - 4.6 * k), hexc('f0eee8')); s.fill(s.rect(x - 1.3 * k, y - .7 * k, x + 1.3 * k, y), hexc('0c0a10'))
    if spear: a = (x + d * 2.1 * k, y - 1 * k); b = (x + d * (1.8 if up else 6.6) * k, y - (12.4 if up else 7.6) * k); s.fill(s.line([a, b], max(1, int(.45 * k))), hexc('c8c4d4')); s.glowfill(s.disc(b[0], b[1], .7 * k), hexc('ffffff'), .5)
def boots(s, x, y, k, **kw): fig(s, x, y, k, hair='4a5a3a', coat='6a7048', legs='4a4c34', skin='a87c54', **kw); s.fill(s.rect(x - 1.5 * k, y - 9.2 * k, x + 1.5 * k, y - 8.2 * k), hexc('56603a')); s.fill(s.rect(x - 1.4 * k, y - 1 * k, x + 1.4 * k, y), hexc('5a3a24'))
def ribbon(s, pts, w=4, c=SHR, glow=.10, taper=.5):
    """하얀 천 한 가닥 (점을 부드럽게 잇는다)"""
    P = np.array(pts, float); t = np.linspace(0, len(P) - 1, len(P) * 7); X = np.interp(t, range(len(P)), P[:, 0]); Y = np.interp(t, range(len(P)), P[:, 1]); k = np.ones(5) / 5; X[2:-2] = np.convolve(X, k, 'valid'); Y[2:-2] = np.convolve(Y, k, 'valid'); n = len(X)
    for i in range(n - 1): q = max(1, int(round(w * (1 - taper * i / n)))); m = s.line([(X[i], Y[i]), (X[i + 1], Y[i + 1])], q); s.fill(s.line([(X[i], Y[i] + q * .5), (X[i + 1], Y[i + 1] + q * .5)], q), hexc(SHD) * .8, .9); s.glowfill(m, hexc(c), glow)
def shroud(s, x, y, w, h, seed=1, knot=True, c=SHR):
    """천에 감긴 천막"""
    r = rnd(seed); m = s.poly([(x - w / 2, y), (x - w * .44, y - h * .5), (x - w * .1, y - h), (x + w * .1, y - h), (x + w * .44, y - h * .5), (x + w / 2, y)]); s.fill(m, hexc(c) * .92); s.fill(m & (s.X > x + w * .1), hexc(SHD))
    for i in range(6): a = y - h * (.08 + i * .16); s.fill(m & s.line([(x - w * .6, a + r.uniform(-1, 3)), (x + w * .6, a - r.uniform(2, 5))], 1), hexc('8e8aa8'))
    if knot: s.fill(s.disc(x, y - h * .5, max(1.4, w * .05)), hexc('ffffff'))
def coil(s, x, y, k, n=5, c=SHR):
    """사람의 다리와 허리에 감긴 천"""
    for i in range(n): b = y - (1.2 + i * 1.25) * k; s.fill(s.line([(x - 1.9 * k, b + .5 * k), (x + 1.9 * k, b - .5 * k)], max(1, int(.7 * k))), hexc(c)); s.fill(s.line([(x - 1.9 * k, b + 1.0 * k), (x + 1.9 * k, b)], 1), hexc(SHD) * .8)
def veins(s, pts, w=2.0, seed=1, br=True, c='0c0812'):
    """까만 줄기와 가지"""
    r = rnd(seed)
    for a, b in zip(pts, pts[1:]):
        s.fill(s.line([a, b], max(1, int(w))), hexc(c), lit=False)
        if br:
            for _ in range(2): q = r.uniform(0, 1); x, y = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q; an = r.uniform(0, 6.28); L = r.uniform(3, 8); s.fill(s.line([(x, y), (x + np.cos(an) * L, y + np.sin(an) * L * .7)], 1), hexc(c), .9, lit=False)
def mass(s, x, y, a, b, seed=1, rim=VIO, k=1.0):
    """공중에 뜬 까만 밤"""
    n = s.noise(22, 9, 4, seed=seed); d = np.hypot((s.X - x) / (a * (1 + (n - .5) * .7)), (s.Y - y) / (b * (1 + (n - .5) * .7))); s.fill(ONE(), hexc(rim), np.clip(1.35 - d, 0, .5) * .8 * k, lit=False); m = d < 1; s.fill(m, hexc('08050e'), lit=False); s.fill(m & (s.noise(16, 5, 3, seed=seed + 1) > .58), hexc('241634'), lit=False); s.glowfill((np.abs(d - 1) < .05), hexc(rim), .5 * k); return m
def calendar(s, x, y, w, h, full=1.0, seed=1, cols=7, rows=5, last=False):
    """빨간 동그라미가 찬 달력"""
    s.fill(s.rect(x, y, x + w, y + h), hexc('fbf6ea')); s.fill(s.rect(x, y, x + w, y + h * .16), hexc('b03a34')); r = rnd(seed); cw, ch = w / cols, h * .82 / rows
    for j in range(rows):
        for i in range(cols):
            if (j * cols + i) / (cols * rows) < full and not (last and j == rows - 1 and i == cols - 1): u, v = x + (i + .5) * cw, y + h * .18 + (j + .5) * ch; q = min(cw, ch) * .4; d = np.hypot((s.X - u) / q, (s.Y - v) / q); s.fill((d < 1.05) & (d > .45 if q > 2 else True), hexc('e03828') * r.uniform(.9, 1.08))

# ================================================================ 142일 낮
@scene
def snk_morning():
    """12미터만 물러난 말뚝: 남은 땅을 뛰는 아이들"""
    s = base('eqm', 7001, 52, True, (8, 26)); m = s.Y < 60 + np.sin(s.X / 50) * 1.2; a = (s.Y > 48) & m; s.fill(a, hexc('b4aeb0')); s.fill(a & (s.noise(14, 2, 3, seed=7002) > .6), hexc('c8c2c2'), .8); whit(s, 50, .6, 7, 7003)
    stakes(s, [(8 + i * 33, 66 + (i % 2)) for i in range(13)], .8, seed=7004); [s.fill(ell(s, 24 + i * 33, 90 + (i % 2) * 2, 2.6, 1.1), hexc('5a2c24')) for i in range(12)]; s.fill(s.line([(0, 88), (W, 90)], 1), hexc('d8785c'), .6)
    for x, y, c in ((74, 80, 'e8b848'), (92, 78, '4a8a9a'), (128, 82, 'c87a9a'), (270, 79, '6a9a5a'), (292, 81, 'e8b848')): fig(s, x, y, 2.0, hair='201a1c', coat=c, legs='4a3a34', skin='7a4e36', arm='up')
    goat(s, 232, 84, 1.8, 1); joe(s, 196, 98, 4.4); s.fill(s.line([(203, 80), (222, 96)], 1), hexc('f0d878')); ole(s, 176, 97, 4.0); tae(s, 128, 104, 4.6); han(s, 104, 104, 4.6); mesha(s, 330, 98, 4.0, arm='up'); asl(s, 356, 99, 4.2); return s
@scene
def snk_plan():
    """저녁까지 남은 낮: 상자 위의 지도, 돌멩이로 눌러 놓은 네 귀퉁이"""
    s = troom(7011, False); m = s.poly([(120, 62), (292, 62), (318, 92), (94, 92)]); boxm(s, 110, 104, 190, 18, 'a87c50', False); s.fill(m, hexc('f0e4c4')); s.fill(m & (s.noise(26, 7, 3, seed=7012) > .58), hexc('e4d4ac')); s.fill(s.line([(106, 80), (190, 74), (240, 80), (308, 76)], 2), hexc('4a8aa8')); s.fill(s.line([(110, 88), (180, 82), (260, 86), (314, 84)], 1), hexc(PST)); [stk(s, x, y, .5) for x, y in ((140, 86), (180, 84), (220, 86), (262, 86), (296, 86))]
    [s.fill(ell(s, x, y, 3.4, 2), hexc('8a7a70')) for x, y in ((126, 65), (286, 65), (102, 89), (310, 89))]; [s.fill(s.poly([(x - 5, y), (x, y - 5), (x + 5, y)]), hexc(c)) for x, y, c in ((200, 72, 'ffffff'), (214, 70, 'e8e0d0'), (228, 73, 'ffffff'))]; s.fill(s.disc(156, 72, 3), hexc('2a5a7a')); s.fill(s.line([(156, 72), (170, 66), (196, 66)], 1), hexc('d04a30'))
    tae(s, 84, 96, 5.0); han(s, 330, 96, 5.0); joe(s, 350, 90, 4.2); asl(s, 62, 92, 4.4); ver(s, 268, 62, 3.4); eze(s, 34, 96, 4.4, sh=False); return s
@scene
def snk_convoy():
    """북쪽에서 오는 하얀 트럭의 줄: 맨 앞의 까만 차, 저녁 해"""
    s = base('eqe', 7021, 54, True, (8, 26)); m = s.poly([(150, 56), (170, 56), (330, H), (70, H)]); s.fill(m, s.C('ground') * 1.14); s.fill(m & (s.noise(20, 2, 3, seed=7022) > .6), s.C('ground') * 1.3, .7)
    for i, (x, y, k) in enumerate(((166, 60, .34), (172, 64, .44), (184, 69, .58), (204, 77, .8))): truck(s, x, y, k, 1, 'f0e8e4', 0, 'fbf6f0', True)
    r = rnd(7023); [s.fill(ell(s, x, y, a, a * .5), hexc('e8a880'), .3, lit=False) for x, y, a in zip(r.uniform(130, 220, 22), r.uniform(56, 82, 22), r.uniform(5, 13, 22))]; x, y = 250, 96; s.fill(s.poly([(x - 34, y - 4), (x - 32, y - 13), (x - 16, y - 14), (x - 8, y - 22), (x + 18, y - 22), (x + 26, y - 13), (x + 36, y - 11), (x + 37, y - 4)]), hexc('1c1a24')); s.fill(s.poly([(x - 6, y - 14), (x - 2, y - 20), (x + 16, y - 20), (x + 22, y - 14)]), hexc('6a5a70')); [s.fill(s.disc(x + a, y - 3, 5), hexc('0c0a10')) or s.fill(s.disc(x + a, y - 3, 2), hexc('c8b080')) for a in (-20, 22)]; s.glowfill(s.disc(x + 35, y - 9, 1.6), hexc('fff0c0'), 1.0); s.lamps.append((x + 50, y - 8, 40, hexc('ffe0a0'), .7))
    stakes(s, [(24, 72), (54, 73), (86, 73)], .7, seed=7024); joe(s, 332, 98, 4.6); goat(s, 356, 97, 1.7, -1); tae(s, 78, 101, 4.6); han(s, 54, 102, 4.6); vill(s, ((372, 94, 2.8), (388, 97, 3.0), (400, 93, 2.7)), 7025); return s
@scene
def snk_table():
    """이사장과 마주 앉은 상자: 하얀 옷 한 벌, 염주, 줄지어 선 구두와 군화"""
    s = troom(7031, False); s.lamps.append((205, 30, 190, hexc('ffb870'), .6)); s.rgb *= np.array([.86, .78, .78]); [shoe(s, 128 + i * 13, 66, 2.4, 1, True, True) for i in range(6)]; [boots(s, 226 + i * 13, 66, 2.4) for i in range(6)]
    m = s.poly([(118, 72), (296, 72), (314, 94), (100, 94)]); s.fill(m, hexc('8a5a3c')); s.fill(m & (s.noise(40, 1.5, 2, seed=7032) > .58), hexc('9c6a48')); s.fill(s.rect(100, 94, 314, 99), hexc('5a3826')); s.fill(s.poly([(160, 75), (222, 75), (228, 90), (154, 90)]), hexc('fbf8f2')); s.fill(s.poly([(182, 75), (200, 75), (196, 82), (186, 82)]), hexc('e0d8d0')); [s.fill(s.line([(170 + i * 14, 78), (168 + i * 15, 89)], 1), hexc('ddd4cc')) for i in range(4)]; [s.fill(ell(s, 250 + np.cos(a) * 11, 82 + np.sin(a) * 4, 1.5, 1.3), hexc('e08a2c')) for a in np.linspace(0, 6.1, 17)]; s.fill(s.rect(120, 79, 142, 89), hexc('f0e4c8')); s.fill(s.disc(137, 86, 2), hexc('a82c34'))
    almaz(s, 318, 100, 5.8); mesha(s, 92, 100, 5.0); tae(s, 66, 103, 5.2); han(s, 40, 104, 5.2); joe(s, 358, 100, 4.8); return s
@scene
def snk_clinic():
    """밤의 무료 진료 줄: 검은 양산 아래의 책상, 까만 장부, 하얀 장갑"""
    s = base('snn', 7041, 58, True, (8, 26)); tents(s, 64, 6, .8, 7042, 10, 400, .24, cols=('a89ca8', '948a9c', 'b0a4ac')); [shoe(s, 40 + i * 19, 86, 3.2, 1, False) for i in range(6)]; [boots(s, 306 + i * 18, 86, 3.2) for i in range(6)]
    para(s, 214, 30, 30); s.fill(s.rect(213, 30, 215, 80), hexc('2a2630')); m = s.poly([(166, 78), (262, 78), (270, 90), (158, 90)]); s.fill(m, hexc('1c1a22')); s.fill(s.rect(158, 90, 270, 100), hexc('121016')); s.fill(s.poly([(196, 80), (214, 81), (214, 88), (192, 87)]), hexc('f4eee0')); s.fill(s.poly([(214, 81), (232, 80), (236, 87), (214, 88)]), hexc('fffaf0')); [s.fill(s.rect(197, 82 + i * 1.8, 211, 82.8 + i * 1.8), hexc('6a5a80')) for i in range(3)]; s.fill(s.poly([(192, 87), (214, 88), (236, 87), (236, 88.4), (214, 89.4), (192, 88.4)]), hexc('0a080c'))
    lantern(s, 250, 78, 1.6, r=130); s.lamps += [(214, 60, 90, hexc('c8a0ff'), .5)]; eri(s, 214, 79, 4.2, p=None); shoe(s, 160, 100, 4.4, 1, False, arm='out'); tae(s, 116, 104, 4.8); han(s, 290, 104, 4.8); ver(s, 92, 102, 4.2); return s
@scene
def snk_pack():
    """상자 하나의 짐: 줄지어 놓인 돌멩이, 등불, 소매를 내린 사람"""
    s = troom(7051, True); s.rgb *= np.array([.52, .48, .58]); s.lamps.append((236, 56, 120, hexc('ffc888'), 1.2)); boxm(s, 172, 94, 78, 26, 'a87c50', False); s.fill(s.poly([(172, 68), (250, 68), (242, 62), (180, 62)]), hexc('3a2a26')); [s.fill(ell(s, 183 + i * 8, 65 - (i % 2), 3.4, 2), hexc(c)) for i, c in enumerate(('f0ece4', 'c8a070', '8a9ab0', 'd8c8b0', 'b06a5a', '6a8a7a', 'e8d8b0', 'a0a0a8'))]
    [s.fill(ell(s, 120 + (i % 12) * 14, 99 + (i // 12) * 3.4, 2.4, 1.4), hexc(('d8c8b0', 'b89a7a', '9aa0a8', 'c07a60')[i % 4])) for i in range(24)]; lantern(s, 262, 68, 1.8, r=120); s.fill(s.rect(256, 69, 270, 94), hexc('7a5438')); s.fill(s.rect(272, 82, 284, 92), hexc('f4efe4')); s.fill(ell(s, 278, 82, 6, 1.8), hexc('d8b060')); s.fill(ell(s, 278, 80.6, 7, 1.8), hexc('fffaf0'))
    mesha(s, 146, 96, 6.4); s.fill(s.line([(136, 66), (132, 78)], 2), hexc('fdf8f0')); tae(s, 316, 100, 6.2); return s
@scene
def snk_coffee():
    """재단의 천막 안의 카이로: 양탄자, 구리 주전자, 잔 둘, 각설탕 하나"""
    s = Scene('snn', 7061); s.fill(ONE(), hexc('5a3a40')); s.fill(s.poly([(0, 0), (W, 0), (W, 24), (205, -8), (0, 24)]), hexc('74484a')); [s.fill(s.line([(205, -10), (x, 74)], 1), hexc('44282e'), .8) for x in range(-150, 600, 42)]; [s.fill(s.poly([(x, 0), (x + 16, 0), (x + 10, 52), (x + 4, 52)]), hexc('8a5a44')) for x in (18, 376)]
    m = s.poly([(62, 72), (348, 72), (400, H), (10, H)]); s.fill(m, hexc('8a2c34')); s.fill(s.poly([(76, 76), (334, 76), (376, H), (34, H)]), hexc('a83c3c')); [s.fill(ell(s, 205 + (i - 4) * (28 + j * 5), 81 + j * 9, 5 + j, 1.8 + j * .4), hexc(('e0b060', '2c4a6a')[(i + j) % 2])) for i in range(9) for j in range(3)]
    m = s.poly([(150, 70), (260, 70), (272, 82), (138, 82)]); s.fill(m, hexc('7a4a30')); s.fill(s.rect(138, 82, 272, 86), hexc('4a2a20')); [bar_(s, x, 86, x + 3, 96, '4a2a20') for x in (146, 261)]
    x, y = 204, 76; s.fill(ell(s, x, y - 6, 8, 7), hexc('c87848')); s.fill(ell(s, x - 2, y - 8, 4, 3.6), hexc('f0b080')); s.fill(s.rect(x - 3, y - 17, x + 3, y - 11), hexc('b86a3e')); s.fill(s.poly([(x + 6, y - 8), (x + 15, y - 14), (x + 15, y - 11), (x + 7, y - 3)]), hexc('c87848')); steam_(s, x + 15, y - 16, 5, .5)
    for a in (168, 240): s.fill(ell(s, a, 78, 7, 2.2), hexc('e8e0d0')); s.fill(s.rect(a - 3.4, 72, a + 3.4, 77.6), hexc('fbf6ec')); s.fill(ell(s, a, 72, 3.4, 1.2), hexc('1c0e0a'))
    s.glowfill(s.rect(219, 77, 223, 80.6), hexc('ffffff'), .4); lantern(s, 205, 30, 2.0, r=180, cord=30); almaz(s, 292, 100, 6.2); han(s, 116, 101, 6.2); [s.glowfill(s.disc(284 + i * 1.6, 72 + (i % 2), 1.0), hexc('f0a040'), .4) for i in range(3)]; return s
def field15(theme, seed, tents_=8, wrap=False, tank=True, hz=58):
    """물탱크 앞의 빈터"""
    s = base(theme, seed, hz, True, (8, 26)); r = rnd(seed + 5)
    if tank: wtank(s, 18, 78, 40, 52); wtank(s, 62, 76, 36, 46)
    for i in range(tents_): x = 120 + i * (280 / max(1, tents_)); y = 66 + (i % 2) * 5; (shroud(s, x, y, 28, 18, seed + i) if wrap else stent(s, x, y, 28, 17, ('a89ca8', '948a9c', 'b0a4ac')[i % 3], False))
    return s
@scene
def snk_siege():
    """조명탄 아래의 기지: 모래에서 기어 나와 천막을 감는 하얀 천"""
    s = field15('snn', 7071, 8, True); s.glowfill(s.disc(214, 14, 3.4), hexc('fff4e0'), 1.0); s.lamps += [(214, 14, 260, hexc('f4e8ff'), 1.1)]; [s.fill(s.line([(214, 17), (214 + a, 30)], 1), hexc('fff0d8'), .5, lit=False) for a in (-6, 0, 6)]; s.fill(s.line([(214, 0), (212, 12)], 1), hexc('d8d0e0'), .6, lit=False)
    r = rnd(7072)
    for i in range(9): x = 128 + i * 32; ribbon(s, [(x + r.uniform(-8, 8), 104), (x + r.uniform(-14, 14), 92), (x + r.uniform(-10, 10), 82), (x + r.uniform(-6, 6), 72)], 4, taper=.55)
    [shoe(s, 180 + i * 17, 88, 3.4, -1) for i in range(6)]; joe(s, 316, 96, 4.4); coil(s, 316, 96, 4.4, 5); fig(s, 344, 97, 3.0, hair='201a1c', coat='e8b848', legs='4a3a34', skin='7a4e36'); coil(s, 344, 97, 3.0, 5); almaz(s, 390, 100, 5.2); tae(s, 104, 102, 5.0); han(s, 80, 103, 5.0); mesha(s, 128, 101, 4.4); asl(s, 50, 101, 4.8); return s
@scene
def snk_needle():
    """양산이 저쪽에서 펴졌다: 바늘을 든 하얀 가운, 웃는 눈"""
    s = field15('snv', 7081, 7, True, False); s.lamps += [(290, 40, 160, hexc('c090ff'), .9), (110, 90, 110, hexc('ffb070'), .5)]; [shoe(s, 318 + i * 15, 90, 3.4, -1) for i in range(6)]; almaz(s, 300, 92, 4.8)
    para(s, 262, 40, 27); s.fill(s.rect(261, 40, 263, 90), hexc('2a2630')); eri(s, 246, 98, 6.2, p=None); [s.glowfill(s.line([(236 - i * 13, 66 + (i % 3) * 5), (226 - i * 13, 65 + (i % 3) * 5)], 1), hexc('f0e0ff'), .9) for i in range(6)]; s.glowfill(s.line([(234, 72), (220, 70)], 1), hexc('ffffff'), 1.0)
    tae(s, 126, 102, 5.6); han(s, 98, 103, 5.6); ver(s, 66, 101, 5.0, arm='up'); asl(s, 38, 101, 5.0); mesha(s, 154, 101, 4.6); return s
@scene
def snk_guardfield():
    """때릴수록 낫는 부대: 반원의 창 열둘, 뒤의 양산과 장부"""
    s = field15('snv', 7091, 8, True); s.lamps += [(236, 50, 150, hexc('c090ff'), .8), (60, 96, 100, hexc('ffb870'), .7)]; para(s, 236, 30, 17); eri(s, 236, 74, 3.4, p=None); s.fill(s.rect(229, 60, 243, 64), hexc('0a080c')); [s.glowfill(s.rect(231 + i * 4, 56 - i * 5, 236 + i * 4, 58 - i * 5), hexc('c090ff'), .8) for i in range(4)]
    P = [(136 + i * 18.4, 88 + 8 * np.sin((i + .5) / 12 * 3.14), 3.6 + .9 * np.sin((i + .5) / 12 * 3.14)) for i in range(12)]; [shoe(s, x, y, k, -1 if x > 236 else 1) for x, y, k in P]; r = rnd(7092); [ribbon(s, [(x, 104), (x + r.uniform(-8, 8), 95), (x + r.uniform(-12, 12), 86)], 3) for x in (120, 164, 300, 352)]
    tae(s, 84, 102, 5.2, arm='out'); han(s, 56, 103, 5.2); asl(s, 384, 102, 5.0); mesha(s, 30, 101, 4.4); return s
@scene
def snk_wall():
    """빛의 벽: 까만 두 팔이 받친 얇고 하얀 것"""
    s = field15('snv', 7101, 6, True, False); x = 214; b = ell(s, x, 60, 54, 62) & (s.X > x + 6); d = np.hypot((s.X - x) / 54, (s.Y - 60) / 62); m = (np.abs(d - 1) < .09) & (s.X > x - 6); s.fill(ONE(), hexc('ffffff'), np.clip(1.0 - d, 0, 1) * .34 * (s.X > x - 40), lit=False); s.glowfill(m, hexc('ffffff'), 1.0); s.glowfill((np.abs(d - .9) < .02) & (s.X > x), hexc('fff0d0'), .6); s.lamps += [(x + 24, 60, 170, hexc('ffffff'), 1.3)]
    mesha(s, 206, 98, 8.0); [s.fill(s.line([(206 + a, 56), (232 + a * .3, 44 + b_), (250, 40 + b_)], 5), hexc('17101c'), lit=False) for a, b_ in ((2, 0), (6, 14))]; veins(s, [(212, 56), (224, 50), (236, 44)], 2, 7102); [s.fill(ell(s, 251, 40 + b_, 3.4, 3), hexc('17101c'), lit=False) for b_ in (0, 14)]
    motes(s, 40, (150, 10, 262, 92), 'ffffff', 7103, .8); almaz(s, 342, 98, 6.0); [shoe(s, 366 + i * 12, 86, 3.0, -1) for i in range(4)]; [s.glowfill(s.line([(330, 72), (300, 66 + i * 3), (268, 58 + i * 5)], 1), hexc('f4f0ff'), .5) for i in range(2)]; tae(s, 150, 101, 5.4); han(s, 122, 102, 5.4); ver(s, 88, 99, 4.4); asl(s, 60, 100, 4.8); eri(s, 300, 92, 4.4, p=None); return s
@scene
def snk_knot():
    """까만 팔의 매듭 셋과 두 사람의 손"""
    s = Scene('snw', 7111); s.fill(ONE(), hexc('5a5478')); s.fill(ONE(), hexc('d8d4ee'), np.clip(1.1 - np.hypot((s.X - 205) / 220, (s.Y - 40) / 70), 0, 1) * .7, lit=False); m = s.poly([(0, 40), (130, 34), (300, 40), (330, 44), (330, 62), (300, 66), (130, 74), (0, 72)]); s.fill(m, hexc('f2d0b4')); s.fill(m & (s.Y > 60), hexc('d8a890')); s.fill(s.poly([(0, 34), (52, 32), (60, 78), (0, 80)]), hexc('fbf6ee')); s.fill(s.poly([(48, 32), (52, 32), (60, 78), (55, 78)]), hexc('d8ccd0'))
    [s.fill(s.poly([(326, 44 + i * 5), (352 - abs(i - 1) * 4, 43 + i * 6), (353 - abs(i - 1) * 4, 47 + i * 6), (326, 48 + i * 5)]), hexc('f2d0b4')) for i in range(4)]; veins(s, [(56, 52), (92, 48), (130, 54), (170, 50), (212, 55), (254, 50), (296, 54)], 4, 7112); veins(s, [(56, 60), (104, 62), (150, 58), (206, 63)], 3, 7113); veins(s, [(70, 44), (118, 42), (172, 44), (232, 43)], 2, 7114)
    for x, y, q in ((78, 52, 5.4), (176, 51, 5.0), (284, 53, 4.4)): d = np.hypot((s.X - x) / q, (s.Y - y) / q); s.glowfill((np.abs(d - 1) < .32), hexc(VIO), .8); s.fill(d < .5, hexc('120a18'), lit=False); [s.glowfill(ell(s, x + np.cos(a) * q * 1.9, y + np.sin(a) * q * 1.6, 1.3, 1.0), hexc('b080f0'), .5) for a in np.linspace(0, 5.6, 9)]
    s.fill(s.poly([(236, 0), (262, 0), (292, 38), (286, 46), (278, 44)]), hexc('2c3f66')); s.fill(s.poly([(270, 30), (284, 26), (293, 46), (286, 51), (278, 46)]), hexc('f4d4bc')); s.glowfill(ell(s, 287, 50, 3.4, 3), hexc('ffffff'), 1.0); s.lamps.append((287, 50, 70, hexc('ffffff'), 1.2)); s.fill(s.poly([(150, H), (196, H), (190, 78), (166, 78)]), hexc('1a1a22')); s.fill(s.poly([(166, 80), (190, 80), (190, 70), (184, 64), (170, 64), (164, 70)]), hexc('fbe8dc')); [s.fill(s.line([(168 + i * 6, 68), (166 + i * 7, 58)], 2), hexc('fbe8dc')) for i in range(4)]; [s.glowfill(s.line([(166 + i * 7, 58), (160 + i * 8, 40)], 1), hexc('ffffff'), .7) for i in range(4)]; return s
@scene
def snk_free():
    """놓는 손: 까만 줄기가 뿌리째 들려 나온다"""
    s = Scene('snw', 7121); s.fill(ONE(), hexc('7a76a0')); d = np.hypot((s.X - 205) / 190, (s.Y - 60) / 74); s.fill(ONE(), hexc('ffffff'), np.clip(1.2 - d, 0, 1) * .85, lit=False); redland(s, 84, 7122, 'ground', .8); x, y = 205, 100; k = 8.4; mesha(s, x, y, k); s.lamps.append((x, 56, 190, hexc('ffffff'), 1.0))
    r = rnd(7123); [veins(s, [(x + a * 12, 54), (x + a * 30, 40 - i * 3), (x + a * (54 + i * 14), 24 - i * 4), (x + a * (84 + i * 22), 16 + i * 6)], 3.4 - i * .6, 7124 + i + (a > 0) * 9) for a in (-1, 1) for i in range(3)]; [s.glowfill(ell(s, x + 124 + r.uniform(-24, 20), 20 + r.uniform(-12, 20), 2.4, 1.6), hexc('b080f0'), .6) for _ in range(9)]; motes(s, 60, (90, 4, 320, 90), 'ffffff', 7125, .9)
    [s.glowfill(s.rect(x + a, 40, x + a + 1.2, 45), hexc('9ad8ff'), .9) for a in (-6, 5)]; tae(s, 128, 101, 6.4); han(s, 284, 102, 6.4); return s
@scene
def snk_mass():
    """떼어 낸 4년 치의 밤: 집채만 한 까만 것, 이름이 불려 깨어난 사람들"""
    s = field15('snv', 7131, 0, False, True); mass(s, 214, 34, 64, 28, 7132); s.lamps += [(214, 60, 160, hexc('c090ff'), .8)]; r = rnd(7133); [s.fill(s.rect(a, b, a + 1, b + 1), hexc('d8c0ff'), .9, lit=False) for a, b in zip(r.uniform(170, 258, 24), r.uniform(18, 50, 24))]; veins(s, [(206, 62), (210, 72), (206, 82)], 2, 7134, True)
    vill(s, [(262 + i * 13.4, 88 + (i % 3) * 5, 2.8 + (i % 3) * .25, 'up' if i % 3 == 0 else None) for i in range(11)], 7135); joe(s, 248, 100, 5.0, arm='up'); ole(s, 280, 101, 4.4); goat(s, 306, 101, 1.8, -1); mesha(s, 206, 100, 4.8); han(s, 170, 102, 5.4, arm='up'); tae(s, 144, 102, 5.4); eri(s, 108, 100, 4.6, p='closed'); lantern(s, 262, 84, 1.3, r=70); return s
@scene
def snk_bill():
    """정산: 튕긴 손가락, 하늘로 풀려 나간 장부의 종이, 무릎 꿇은 금띠"""
    s = field15('snv', 7141, 6, True, False); x = 205; s.lamps += [(x, 50, 200, hexc('d0a0ff'), 1.2)]; r = rnd(7142)
    for i in range(26): t = i / 25; a = -1.9 + t * 5.4; q = 20 + t * 96; u, v = x + np.cos(a) * q * 1.6, 44 + np.sin(a) * q * .46 - t * 12 + np.sin(i * 1.7) * 3; w = 4.0 + t * 3.0; an = a + 1.2 + np.sin(i * 2.3) * .7; P = [(u + np.cos(an + b) * w, v + np.sin(an + b) * w * .62) for b in (.5, 2.6, 3.64, 5.8)]; m = s.poly(P); s.glowfill(m, hexc('fbf4ff'), .18); s.fill(m & (s.Y.astype(int) % 2 == 0) & (s.noise(5, 1, 1, seed=7143) > .4), hexc('7a50a8'), .8, lit=False)
    para(s, 246, 100, 10, True); eri(s, x, 101, 7.6, p=None, arm='up'); s.glowfill(s.disc(224, 34, 2.4), hexc('ffffff'), 1.0); [s.glowfill(s.line([(224 + np.cos(a) * 4, 34 + np.sin(a) * 4), (224 + np.cos(a) * 10, 34 + np.sin(a) * 10)], 1), hexc('f0d8ff'), .9) for a in np.linspace(0, 5.5, 8)]
    k = 5.6; X, Y = 318, 101; s.fill(s.poly([(X - 12, Y), (X - 11, Y - 16), (X - 2, Y - 24), (X + 9, Y - 20), (X + 17, Y)]), hexc('1a1720')); s.fill(s.line([(X - 6, Y - 20), (X - 4, Y)], 1), hexc('d8a848')); s.fill(s.disc(X - 9, Y - 24, 6), hexc('a8a4a8')); s.fill(s.disc(X - 11, Y - 22, 4), hexc('b88a68')); s.fill(ell(s, X - 13, Y - 18, 4, 4), hexc('9a969a')); s.fill(s.line([(X - 8, Y - 12), (X - 18, Y - 2)], 3), hexc('1a1720')); [s.glowfill(s.disc(X - 26 - i * 3.4, Y - 1 - (i % 2), 1.4), hexc('f0a040'), .5) for i in range(7)]
    [s.fill(ell(s, 344 + i * 11, 98 - (i % 2) * 3, 7, 3), hexc('24222e')) or s.fill(s.disc(338 + i * 11, 95 - (i % 2) * 3, 2.4), hexc('c8a07c')) for i in range(6)]; [s.glowfill(s.line([(x + 26, 40), (X - 20, 60 + i * 9)], 1), hexc('c890ff'), .6) for i in range(3)]
    mesha(s, 138, 100, 4.6); tae(s, 108, 101, 5.2); han(s, 82, 102, 5.2); ver(s, 54, 99, 4.4); asl(s, 28, 100, 4.8); return s
def bloat(s, x, y, a, b, seed=1):
    """부풀어 오른 수의"""
    n = s.noise(26, 10, 3, seed=seed); d = np.hypot((s.X - x) / (a * (1 + (n - .5) * .24)), (s.Y - y) / (b * (1 + (n - .5) * .24))); m = d < 1; s.fill(m, hexc(SHR) * .96); s.fill(m & (d > .82), hexc(SHD)); s.fill(m & (s.Y > y + b * .4), hexc(SHD) * .92); s.fill(m & (np.hypot((s.X - x + a * .3) / (a * .4), (s.Y - y + b * .4) / (b * .3)) < 1), hexc('ffffff'))
    pk = np.clip((s.noise(20, 9, 3, seed=seed + 1) - .52) * 4, 0, 1); s.fill(m, hexc('f4a8b8'), pk * .7, lit=False); dk = m & (s.noise(24, 8, 3, seed=seed + 2) > .64) & (d < .8); s.fill(dk, hexc('4a3060'), .75, lit=False); r = rnd(seed + 3)
    for i in range(9): q = -.8 + i * .2; yy = y + q * b; hw = a * np.sqrt(max(0, 1 - q * q)); s.fill(m & s.line([(x - hw, yy + r.uniform(-4, 4)), (x, yy + r.uniform(1, 6)), (x + hw, yy + r.uniform(-4, 4))], 1), hexc('9a94b4'), .9)
    [s.fill(s.line([(x - a * .1 + i * 4, y - b * .2 + i * 3), (x - a * .1 + i * 4 + 3, y - b * .2 + i * 3 - 4)], 1), hexc('3a3048'), lit=False) for i in range(7)]; return m
@scene
def snk_swell():
    """부풀어 오르는 하얀 덩어리: 물탱크만 하게, 물탱크보다 크게"""
    s = field15('snn', 7151, 0, False, True); s.fill(ONE(), hexc('e8e0ff'), np.clip(1.1 - np.hypot((s.X - 226) / 150, (s.Y - 50) / 70), 0, 1) * .34, lit=False); s.lamps += [(226, 46, 200, hexc('f4ecff'), .9)]; bloat(s, 226, 56, 62, 48, 7152); r = rnd(7153); [ribbon(s, P, 6, taper=.6) for P in ([(172, 78), (150, 90), (136, 84), (122, 94)], [(280, 76), (300, 90), (318, 82), (332, 92)], [(196, 96), (182, 100), (166, 97), (150, 102)], [(262, 96), (280, 101), (296, 97), (310, 102)])]
    mesha(s, 146, 100, 5.0, arm='out'); s.glowfill(s.disc(160, 72, 3), hexc('ffffff'), 1.0); s.lamps.append((160, 72, 60, hexc('ffffff'), 1.0)); tae(s, 112, 102, 5.4); han(s, 84, 103, 5.4); eri(s, 56, 100, 4.6, p=None); almaz(s, 360, 92, 3.6); vill(s, [(376 + i * 9, 88 + (i % 2) * 3, 2.3, 'up') for i in range(4)], 7154); return s
@scene
def snk_snow():
    """7월에 내리는 눈: 풀어진 하얀 실, 혀를 내민 아이들"""
    s = field15('snn', 7161, 7, False, True); r = rnd(7162); [s.fill(s.rect(a, b, a + q, b + 1), hexc('ffffff'), .95, lit=False) for a, b, q in zip(r.uniform(0, W, 260), r.uniform(0, H, 260), r.integers(1, 4, 260))]; [[s.fill(s.rect(a + np.sin(t * .7) * 3 * q, b + t, a + np.sin(t * .7) * 3 * q + 1, b + t + 1), hexc('f0ecff'), .8, lit=False) for t in range(9)] for a, b, q in zip(r.uniform(0, W, 22), r.uniform(0, 80, 22), r.uniform(.5, 1.2, 22))]
    s.lamps += [(205, 60, 220, hexc('f0ecff'), .6)]; s.fill((s.Y > 84) & (s.noise(20, 2, 3, seed=7163) > .52), hexc('e8e4f4'), .7); [fig(s, x, 92, 3.0, hair='201a1c', coat=c, legs='4a3a34', skin='7a4e36', arm='up') for x, c in ((250, 'e8b848'), (276, '4a8a9a'), (300, 'c87a9a'), (326, '6a9a5a'))]
    mesha(s, 196, 98, 5.0, arm='up'); eri(s, 366, 97, 4.6, p='open')
    for x, col, hr in ((92, '2c3f66', '4a9e68'), (140, '1a1a22', 'f2f2f6')): s.fill(ell(s, x, 97, 15, 4), hexc(col)); s.fill(s.disc(x - 17, 96, 4.6), hexc(hr)); s.fill(ell(s, x - 14, 96, 2.8, 3), hexc('f4d4bc')); s.fill(s.rect(x + 12, 96, x + 24, 99.6), hexc('2a2a34'))
    return s
@scene
def snk_chase():
    """모래의 구멍과 끊어진 금띠, 등 뒤의 들것들"""
    s = field15('snn', 7171, 6, False, False); x = 140; s.fill(ell(s, x, 92, 44, 10), s.C('ground') * 1.4); s.fill(ell(s, x, 92, 34, 7.4), hexc('07060c'), lit=False); s.fill(ell(s, x, 94, 30, 5) & (s.Y > 95), hexc('2a2030')); ribbon(s, [(x + 30, 90), (x + 40, 94), (x + 48, 90), (x + 58, 95)], 2, 'e8b048', .3, .2); [s.glowfill(s.disc(x - 40 - i * 5, 98 + (i % 2) * 2, 1.4), hexc('f0a040'), .4) for i in range(5)]
    asl(s, 92, 90, 5.6); s.fill(s.line([(104, 92), (112, 44)], 1), hexc('d8d0e0')); tae(s, 190, 99, 5.8); han(s, 218, 100, 5.8); [s.fill(s.rect(266 + i * 46, 90 + (i % 2) * 6, 304 + i * 46, 92.4 + (i % 2) * 6), hexc('8a6a4a')) or s.fill(ell(s, 288 + i * 46, 87.6 + (i % 2) * 6, 13, 3.4), hexc('d8d0d8')) or s.fill(s.disc(272 + i * 46, 87 + (i % 2) * 6, 2.8), hexc('7a4e36')) for i in range(3)]
    ver(s, 256, 92, 4.4); lantern(s, 320, 74, 1.8, r=130); s.fill(s.rect(319, 74, 321, 92), hexc('4a3834')); joe(s, 342, 84, 3.8); lantern(s, 176, 88, 1.3, r=70); return s
@scene
def snk_glove():
    """발전기 뒤: 접힌 양산, 벗어 놓은 까만 장갑, 떨리는 하얀 손"""
    s = Scene('snn', 7181); s.sky(horizon=54, cloud_y=(8, 24)); redland(s, 60, 7182); bar_(s, 228, 28, 372, 90, '5a5a6c'); s.fill(s.rect(228, 28, 372, 33), hexc('7a7a8e')); [s.fill(s.rect(240, 42 + i * 6, 300, 44.6 + i * 6), hexc('34344a')) for i in range(6)]; s.glowfill(s.disc(340, 48, 2.4), hexc('60e890'), .8); bar_(s, 322, 58, 360, 80, '444456'); [s.fill(s.disc(x, 90, 5), hexc('20202c')) for x in (246, 356)]; s.lamps += [(340, 48, 46, hexc('60e890'), .4), (150, 60, 130, hexc('ffd0a0'), .9)]
    s.fill(s.line([(214, 96), (228, 44)], 3), hexc('d8d4e4')); s.fill(s.line([(212, 101), (216, 90)], 1), hexc('2a2630'))
    x, y, k = 186, 98, 7.4; s.fill(s.poly([(x - 15, y), (x - 13, y - 26), (x - 6, y - 33), (x + 8, y - 33), (x + 15, y - 24), (x + 17, y)]), hexc('ece8f4')); s.fill(s.poly([(x - 4, y - 32), (x + 6, y - 32), (x + 5, y - 12), (x - 3, y - 12)]), hexc('1c1a24')); s.fill(s.rect(x - 14, y - 10, x + 16, y), hexc('201e28')); s.fill(s.disc(x + 1, y - 41, 9.4), hexc('f4f2fa')); s.fill(ell(s, x + 1, y - 38, 6.6, 6), hexc('f6dcd0')); s.fill(s.rect(x - 6, y - 46, x + 8, y - 41), hexc('f4f2fa')); [s.fill(s.line([(x + a - 2, y - 38), (x + a, y - 37), (x + a + 2, y - 38)], 1), hexc('2a2430')) for a in (-2, 5)]
    [s.fill(ell(s, x + a, y - 11, 4, 2.6), hexc('fbeade')) or [s.fill(s.line([(x + a - 5 + q * 10, y - 16), (x + a - 6 + q * 12, y - 12)], 1), hexc('ffffff'), .6, lit=False) for q in (0, 1)] for a in (-7, 9)]; s.fill(s.poly([(146, 96), (164, 95), (165, 101), (145, 102)]), hexc('fbf4e4')); [s.fill(s.rect(149, 96.6 + i * 1.5, 161, 97.3 + i * 1.5), hexc('6a6080')) for i in range(3)]; [s.fill(s.poly([(a, 101), (a + 8, 98), (a + 13, 100), (a + 6, 103)]), hexc('0a080e')) for a in (112, 126)]
    ver(s, 60, 98, 5.6); s.fill(s.rect(68, 70, 77, 80), hexc('fffaf0')); tae(s, 92, 101, 5.6); han(s, 28, 102, 5.6); return s
@scene
def snk_report():
    """무선 천막의 전화: 더운물 그릇, 하얘진 손끝, 9시 42분의 서울"""
    s = Scene('snn', 7191); s.fill(ONE(), hexc('5c5470')); s.fill(s.poly([(0, 0), (W, 0), (W, 22), (205, -8), (0, 22)]), hexc('746a88')); [s.fill(s.line([(205, -10), (x, 74)], 1), hexc('443e58'), .8) for x in range(-150, 600, 42)]; redland(s, 80, 7192, 'floor', .5); m = s.poly([(250, 10), (396, 10), (396, 62), (250, 62)]); s.fill(m, hexc('9ad0ec')); s.fill(m & (s.Y > 40), hexc('d8ecf0')); [s.fill(s.rect(256 + i * 15, 30 + (i * 7) % 13, 268 + i * 15, 62), hexc(('8aa0b4', 'a8b8c4', '748ca4')[i % 3])) for i in range(9)]; s.fill(m & ~s.poly([(253, 13), (393, 13), (393, 59), (253, 59)]), hexc('d8d0e0')); s.fill(ONE() & m, hexc('ffffff'), .16, lit=False)
    fig(s, 342, 74, 5.4, hair='8a8684', coat='4a5468', legs='3a3e4c', skin='ecc8a8'); s.fill(s.rect(300, 56, 384, 62), hexc('7a5a44')); s.fill(ell(s, 332, 42, 2.2, 4), hexc('2a2a34')); s.fill(s.line([(332, 46), (318, 58)], 1), hexc('2a2a34'), .8)
    bar_(s, 60, 74, 220, 78, '8a5a3c'); [bar_(s, x, 78, x + 5, 100, '5a3a28') for x in (66, 208)]; bar_(s, 72, 46, 124, 74, '2e3c38'); [s.fill(s.disc(x, 62, 4.4), hexc('c8c4b4')) for x in (84, 100)]; s.glowfill(s.rect(80, 50, 116, 55), hexc('ffc870'), .8); s.lamps += [(98, 54, 90, hexc('ffb860'), .9)]; s.fill(ell(s, 190, 71, 16, 4.6), hexc('d8dce8')); s.fill(ell(s, 190, 69.6, 13.4, 3), hexc('7ab8d0')); steam_(s, 190, 64, 6, .6)
    tae(s, 160, 101, 7.4); s.fill(s.line([(170, 62), (184, 68)], 4), hexc('2c3f66')); s.fill(ell(s, 186, 68, 3.4, 2.4), hexc('f4d4bc')); [s.glowfill(s.rect(187 + i * 2, 68.6, 188.4 + i * 2, 70.4), hexc('ffffff'), 1.0) for i in range(3)]; s.fill(s.line([(118, 60), (140, 76), (152, 44)], 1), hexc('1c1a24')); s.fill(ell(s, 152, 42, 2.4, 5), hexc('1c1a24')); return s
@scene
def snk_bead():
    """호박 구슬 하나와 하얀 카드"""
    s = Scene('snn', 7201); s.fill(ONE(), hexc('4a3a4a')); s.fill(s.noise(40, 6, 4, seed=7202) > .56, hexc('58465a')); s.fill(s.noise(10, 2, 3, seed=7203) > .66, hexc('6a5668'), .7); r = rnd(7204); [s.fill(s.rect(a, b, a + 1, b + 1), hexc('c8b0c0'), .5) for a, b in zip(r.uniform(0, W, 160), r.uniform(0, H, 160))]
    m = s.poly([(214, 14), (344, 26), (332, 88), (200, 76)]); s.fill(s.poly([(218, 20), (350, 32), (338, 93), (204, 81)]), hexc('2a1e2c')); s.fill(m, hexc('f8f6fc')); s.fill(m & (s.Y > 60), hexc('e8e4f2')); [s.fill(s.line([(230, 38 + i * 9), (230 + w, 38 + i * 9 + w * .09)], 1), hexc('4a4460')) for i, w in ((0, 88), (1, 52))]; s.fill(s.disc(322, 78, 3.4), hexc('d8d4e8'))
    x, y = 130, 56; s.fill(ell(s, x + 8, y + 22, 26, 6), hexc('241826'), .8); b = s.disc(x, y, 23); s.fill(b, hexc('d8781c')); s.fill(b & s.disc(x - 3, y - 3, 19), hexc('f0a030')); s.fill(b & s.disc(x - 5, y - 6, 12), hexc('ffd070')); s.glowfill(s.disc(x - 9, y - 11, 3.4), hexc('fffbe8'), .9); t = np.linspace(0, 9, 34); P = [(x + np.cos(a) * (3 + a * 1.2), y + 2 + np.sin(a) * (2 + a * .9)) for a in t]; [s.fill(s.line([p, q], 1), hexc('ffffff'), .95, lit=False) for p, q in zip(P, P[1:])]; s.fill(s.rect(x - 1.6, y - 24, x + 1.6, y - 21), hexc('7a3c10')); s.lamps += [(x, y, 120, hexc('ffb050'), .9)]
    ribbon(s, [(40, 20), (62, 28), (56, 44), (78, 50), (72, 68), (92, 80)], 2, 'e8b048', .3, .2); s.fill(s.poly([(360, H), (410, H), (410, 60), (392, 64), (372, 80)]), hexc('1a1a22')); s.fill(s.poly([(372, 80), (392, 64), (380, 56), (352, 62), (350, 68), (362, 70), (352, 76), (356, 82)]), hexc('fbe8dc')); return s
@scene
def snk_circles():
    """천사백예순한 개의 동그라미: 달력 네 권 앞에 선 긴 줄, 새벽"""
    s = base('eqm', 7211, 48, True, (6, 20)); [calendar(s, 118 + i * 45, 6, 41, 54, (1, 1, 1, 1)[i], 7212 + i, 8, 8, i == 3) for i in range(4)]; s.fill(s.rect(112, 60, 304, 63), hexc('8a5a3c')); [bar_(s, x, 60, x + 4, 88, '6a4430') for x in (116, 296)]; [bar_(s, x, 2, x + 3, 62, '8a5a3c') for x in (113, 300)]; bar_(s, 113, 1, 303, 4, 'a87c50'); s.lamps += [(205, 34, 150, hexc('ffd8a8'), .6)]
    joe(s, 330, 92, 5.4); s.fill(s.line([(320, 64), (312, 58)], 2), hexc('e03828')); fig(s, 268, 86, 4.2, hair='d8d4d0', coat='8a4a6a', legs='4a3a34', skin='6a4430', arm='up'); s.fill(s.line([(276, 58), (279, 52)], 1), hexc('ff5040'))
    vill(s, [(244 - i * 15.5, 90 + (i % 3) * 3, 3.4 - (i % 2) * .8) for i in range(9)], 7213); eze(s, 100, 95, 4.4, sh=False); tae(s, 78, 100, 5.0); ver(s, 56, 98, 4.4); asl(s, 32, 99, 4.8); han(s, 364, 100, 5.2); goat(s, 390, 99, 1.9, -1); ole(s, 8, 98, 4.2); stent(s, 398, 74, 34, 22, 'e8d0c8', False); return s
@scene
def snk_cup():
    """할머니들의 부엌: 네 그릇째, 끝까지 마신 컵"""
    s = base('eqd', 7221, 50, True, (8, 24)); tents(s, 56, 6, .7, 7222, 200, 400, .25, cols=('f6ede2', 'ecd8cc', 'f0dcd0')); s.fill(s.poly([(20, 24), (330, 18), (352, 36), (4, 42)]), hexc('f0dcc4')); s.fill(s.poly([(4, 42), (352, 36), (352, 39), (4, 45)]), hexc('c8a888')); [bar_(s, x, 40, x + 3, 88, '8a5a3c') for x in (16, 336)]
    mesha(s, 200, 100, 7.4); s.fill(s.line([(212, 62), (209, 50)], 3), hexc('f6dcc6')); s.fill(s.rect(203, 40, 213, 51), hexc('cfe6f0')); s.fill(s.rect(203, 40, 213, 42), hexc('ffffff')); s.fill(s.rect(210, 42, 213, 51), hexc('9cc0d0'))
    m = s.poly([(120, 76), (292, 76), (304, 84), (108, 84)]); s.fill(m, hexc('b07c50')); s.fill(s.rect(108, 84, 304, 87), hexc('7a5038')); [bar_(s, x, 87, x + 4, 101, '6a4430') for x in (114, 294)]; [s.fill(ell(s, 146, 77 - i * 3, 9, 2.6), hexc('fbf4e6')) or s.fill(ell(s, 146, 78 - i * 3, 9, 2.6) & (s.Y > 78 - i * 3), hexc('c8bca8')) for i in range(4)]; s.fill(ell(s, 246, 77, 14, 3.4), hexc('5a4038')); s.fill(ell(s, 246, 76, 11.6, 2.4), hexc('e8b850')); steam_(s, 246, 70, 6, .5); [s.fill(ell(s, 270 + i * 7, 78 - i % 2, 5, 2), hexc('e8c040')) for i in range(3)]
    s.fill(ell(s, 70, 70, 20, 7), hexc('3a3634')); s.fill(s.rect(50, 70, 90, 84), hexc('2e2a2a')); s.fill(ell(s, 70, 69, 17, 5), hexc('f0d890')); steam_(s, 70, 60, 8, .6); s.glowfill(ell(s, 70, 88, 12, 4), hexc('ff8a38'), .8); fig(s, 40, 92, 4.6, hair='d8d4d0', coat='c87a4a', legs='4a3a34', skin='6a4430'); fig(s, 102, 90, 4.4, hair='c8c4c0', coat='6a5a8a', legs='4a3a34', skin='7a4e36', arm='up'); joe(s, 326, 98, 4.8); asl(s, 354, 98, 5.0); tae(s, 384, 101, 5.0); han(s, 12, 102, 5.0); vill(s, ((302, 74, 2.4, 'up'), (316, 73, 2.3, 'up'), (366, 72, 2.4)), 7223); return s
@scene
def snk_crack():
    """거꾸로 흐르는 강: 물 위에 멎은 돌, 남쪽 땅속의 붉은 금"""
    s = base('eqe', 7231, 44, True, (6, 20)); s.rgb *= .82; x = 236; P = [(x - 90, 47), (x - 52, 44), (x - 22, 48), (x + 6, 43), (x + 34, 48), (x + 70, 44), (x + 110, 47)]; s.glowfill(s.line(P, 2), hexc('ff5040'), 1.0); s.lamps += [(x, 45, 120, hexc('ff5a48'), .9)]; s.fill(ONE(), hexc('ff6a50'), np.clip(1 - np.abs(s.X - x) / 24, 0, 1) * np.clip((48 - s.Y) / 48, 0, 1) * .34 * (s.Y < 46), lit=False)
    water(s, 58, 82, 7232, .5); [s.fill(s.line([(a, b), (a - 14, b - 2)], 1), hexc('ffd0a8'), .7, lit=False) for a, b in zip(np.linspace(20, 400, 22), 60 + (np.arange(22) * 7) % 20)]; [s.fill((np.abs(np.hypot((s.X - 176) / q, (s.Y - 70) / (q * .3)) - 1) < .09), hexc('fff0dc'), .7, lit=False) for q in (9, 16, 24)]; s.fill(ell(s, 176, 68, 4.4, 2), hexc('4a4048')); redland(s, 82, 7233)
    [fig(s, a, 95, 3.0, hair='201a1c', coat=c, legs='4a3a34', skin='7a4e36') for a, c in ((206, 'e8b848'), (222, '4a8a9a'), (240, 'c87a9a'))]; goat(s, 268, 96, 2.0, -1); joe(s, 96, 99, 5.0); s.fill(s.rect(103, 66, 119, 82), hexc('fbf6ea')); [s.fill((np.abs(np.hypot(s.X - (106 + (i % 4) * 3.6), s.Y - (71 + (i // 4) * 5)) - 1.4) < .7), hexc('e03828')) for i in range(8)]; tae(s, 62, 101, 5.2); han(s, 36, 102, 5.2); mesha(s, 312, 98, 4.8); asl(s, 340, 99, 5.2); ole(s, 370, 99, 4.6); return s
def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(S15); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S15[n]().finish(os.path.join(out, n + '.png'), ncolors=232); print('ok', n)
if __name__ == '__main__': main()
