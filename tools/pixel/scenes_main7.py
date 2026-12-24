# 본 게임 7챕터 장소 그림. 사용: python3 tools/pixel/scenes_main7.py <폴더> [이름 …]
# 한 가지 색으로 묶는다: 남색 + 네온 청록 + 금. 상하이의 낮은 황사 낀 보리차 색 하늘에 남색 그늘
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main3 import LIN, SU, HANJ, YUAN, lin, yuan, pony  # noqa: F401
from scenes_main4 import HSU, hs  # noqa: F401
from scenes_main6 import fog, water, streak, steam_, digit
import kit
S7 = {}
def scene(f): S7[f.__name__] = f; return f

kit.TH.update({
 # 상하이의 낮: 황사가 엷게 낀 보리차 색 하늘, 남색 그늘
 'shy': dict(sky=[(0, '9aa09c'), (26, 'c2b48e'), (54, 'dfc794'), (90, 'f2e2b8')], glow=(300, 20, 'fff2c8', .34), moon=None, stars=0,
             cloud=('b6aa8c', 'efe2be'), haze='d4c39a', amb=.96, ambc=(1.02, 1.0, .95), lamp='ffd890', win='8fd8d0', sea=('5c6c70', '9c9a84', 'f6e8c0'),
             b1='98948a', b2='66707e', b3='2e3c58', ground='847c6e', wall='c4b89e', wall2='98907e', floor='8a7c68', ceil='46495c', trim='d8a840'),
 # 해 질 녘: 남색에서 금색으로
 'shyd': dict(sky=[(0, '1a2750'), (24, '4a4f78'), (44, 'a8785c'), (60, 'eaa850'), (90, 'ffd888')], glow=(120, 56, 'ffc060', .42), moon=None, stars=4,
              cloud=('3c4268', 'f0a860'), haze='a07c68', amb=.8, ambc=(1.0, .92, .9), lamp='ffc858', win='ffd884', sea=('1c2a4c', '6a5f68', 'ffcc78'),
              b1='56587a', b2='3c4264', b3='1e2746', ground='4c4a5a', wall='8a7c74', wall2='6a6068', floor='5c5260', ceil='262c48', trim='d8a840'),
 # 밤: 남색 + 네온 청록 + 금빛 창
 'shyn': dict(sky=[(0, '060c22'), (34, '0f1e44'), (62, '1a3862'), (90, '2a567a')], glow=(205, 60, '4ae0d0', .15), moon=None, stars=26,
              cloud=('0c1836', '2a4a72'), haze='22426a', amb=.6, ambc=(.88, .96, 1.1), lamp='ffc858', win='ffdc90', sea=('060e24', '12305a', 'ffd070'),
              b1='26385e', b2='1b2a4c', b3='0e1830', ground='1e2a44', wall='3a4a6e', wall2='2a3856', floor='2c3650', ceil='101a34', trim='d8a840'),
 # 지하 클럽: 남색 바닥, 물결무늬 청록 조명
 'club': dict(sky=[(0, '070b1e'), (90, '16245a')], glow=(205, 40, '40e8d8', .12), moon=None, stars=0, cloud=('0c1836', '2a4a72'), haze='1c3866', amb=.62, ambc=(.86, .98, 1.12),
              lamp='ffc858', win='4af0dc', sea=('060e24', '12305a', '4af0dc'), b1='26385e', b2='1b2a4c', b3='0e1830', ground='1a2342', wall='2a3560', wall2='1f2848', floor='1c2648', ceil='0a1024', trim='d8a840'),
 # 찻집: 오래된 나무 + 난로 불빛 + 창밖의 남색
 'teah': dict(sky=[(0, '060c22'), (60, '1a3862'), (90, '2a567a')], glow=(205, 60, '4ae0d0', .1), moon=None, stars=10, cloud=('0c1836', '2a4a72'), haze='22426a', amb=.62, ambc=(1.04, .96, .9),
              lamp='ffc060', win='ffdc90', sea=('060e24', '12305a', 'ffd070'), b1='26385e', b2='1b2a4c', b3='0e1830', ground='3a2c28', wall='6a4c3a', wall2='4e382c', floor='4a342a', ceil='22181a', trim='d8a840'),
})
TEAL, GOLD = '4af0dc', 'f0c050'
JIN = dict(hair='4a4a4e', coat='20222c', legs='15161c', skin='e0bc9c')        # 진무극: 금테 두른 검은 제복, 넓은 어깨
CHEN = dict(hair='d8d8d2', coat='8e9298', legs='5c6068', skin='dcb894')       # 첸 위안량: 회색 장삼
PENG7 = dict(hair='8a3a2a', coat='b83a3a', legs='1c1a20', skin='dca884')      # 펑하오: 새 외투
LU = dict(hair='26262c', coat='8a909c', legs='4a4e5a')                        # 루젠: 회색 정장

def su(s, x, y, k, **kw):
    fig(s, x, y, k, **SU, **kw); s.fill(s.disc(x, y - 10.2 * k, .8 * k), hexc('1b1720')); s.fill(s.line([(x - 1.9 * k, y - 10.1 * k), (x + 1.9 * k, y - 10.3 * k)], 1), hexc('e8c060'), lit=False)
def jin(s, x, y, k, **kw):
    fig(s, x, y, k, **JIN, **kw); s.fill(s.poly([(x - 2.7 * k, y - 5.2 * k), (x - 2.4 * k, y - 7.1 * k), (x + 2.4 * k, y - 7.1 * k), (x + 2.7 * k, y - 5.2 * k), (x + 1.8 * k, y - 3.2 * k), (x - 1.8 * k, y - 3.2 * k)]), hexc('20222c'))
    s.fill(s.rect(x - 2.4 * k, y - 7.1 * k, x - 1.1 * k, y - 6.6 * k) | s.rect(x + 1.1 * k, y - 7.1 * k, x + 2.4 * k, y - 6.6 * k) | s.rect(x - .2 * k, y - 6.8 * k, x + .3 * k, y - 3.4 * k), hexc('d8a840'))
def eye(s, x, y, r=1.8, k=1.0, mount=True):
    """까만 유리알: 지나가는 사람을 반 박자 늦게 따라 본다"""
    if mount: s.fill(s.disc(x, y, r + 1), hexc('38445c'))
    s.fill(s.disc(x, y, r), hexc('05080f'), lit=False); s.glowfill(s.disc(x - r * .2, y + r * .1, max(.7, r * .4)), hexc(TEAL), .8 * k)
def drone(s, x, y, k=1.0, d=1):
    for a in (-1, 1): s.fill(s.line([(x, y), (x + a * 7 * k, y - 2.4 * k)], max(1, int(k))), hexc('2c3a58')); s.fill(s.rect(x + a * 7 * k - 4 * k, y - 3.8 * k, x + a * 7 * k + 4 * k, y - 3 * k), hexc('c8d8e4'), .75, lit=False); s.fill(s.rect(x + a * 7 * k - .7 * k, y - 3.4 * k, x + a * 7 * k + .7 * k, y - 1.2 * k), hexc('1a2440'))
    s.fill(((s.X - x) / (4.2 * k)) ** 2 + ((s.Y - y) / (2.7 * k)) ** 2 < 1, hexc('2c3a58')); s.fill(((s.X - x) / (4.2 * k)) ** 2 + ((s.Y - y + .8 * k) / (2 * k)) ** 2 < .8, hexc('5a6c90')); eye(s, x + d * 1.4 * k, y + 1.1 * k, 1.5 * k, mount=False); s.lamps.append((x + d * 1.4 * k, y + 1.2 * k, 16 * k, hexc(TEAL), .5))
def blue(s, x, y, k, both=True):
    """파란 눈"""
    s.glowfill(s.rect(x + .2 * k, y - 8.3 * k, x + .7 * k, y - 7.8 * k) | (s.rect(x - .7 * k, y - 8.3 * k, x - .2 * k, y - 7.8 * k) if both else s.rect(0, 0, 0, 0)), hexc('58d8ff'), 1.1)

def pudong(s, x, base, k=1.0, hz=.3, seed=1):
    """강 건너의 높은 건물들: 구슬 꿴 탑, 층층 지붕, 병따개, 비틀린 유리"""
    night = s.t['amb'] < .9; c = lambda h, m=1.0: hexc(h) * m * (1 - hz) + s.C('haze') * hz; P = lambda pts, o: s.poly([(x + (o + a) * k, base - b * k) for a, b in pts]); L = lambda m, h, z=.6: s.glowfill(m, hexc(h), z) if night else None
    for a in (-5, 5): s.fill(s.line([(x + a * k, base), (x, base - 15 * k)], max(1, int(k * 1.6))), c('7a7488'))
    s.fill(P([(-1.6, 0), (-1.2, 50), (1.2, 50), (1.6, 0)], 0), c('8a8498')); s.fill(s.line([(x, base - 48 * k), (x, base - 62 * k)], 1), c('8a8498'))
    for b, r in ((15, 6.4), (36, 4.4), (47, 2)): m = s.disc(x, base - b * k, r * k); s.fill(m, c('a8506c')); s.fill(m & (s.Y < base - b * k - r * .2 * k) & (s.X < x), c('d8809a')); L(m & (np.abs(s.Y - base + b * k) < 1), TEAL if b != 36 else GOLD, .8)
    for i, (w_, h_) in enumerate(((7, 26), (6, 36), (5, 43), (3.6, 48), (1.4, 54))): s.fill(P([(-w_, 0), (-w_, h_), (w_, h_), (w_, 0)], 24), c('a89868' if i % 2 else 'c0ae78')); L(P([(-w_, h_ - 1.4), (-w_, h_), (w_, h_), (w_, h_ - 1.4)], 24), GOLD, .7)
    s.fill(P([(-7, 0), (-6, 58), (6, 58), (7, 0)], 42), c('6a88a0')); s.fill(P([(1, 0), (1, 58), (6, 58), (7, 0)], 42), c('4c6880')); s.fill(P([(-3.4, 50), (-4, 56), (4, 56), (3.4, 50)], 42), s.C('haze')); L(P([(-6, 57), (-6, 58), (6, 58), (6, 57)], 42), TEAL, .8)
    tw = P([(-7.6, 0), (-7, 30), (-5, 58), (-3, 72), (3.4, 69), (5.6, 50), (7, 24), (7.6, 0)], 62); s.fill(tw, c('88a8b4')); s.fill(tw & (s.X > x + (62 + 1.6 - (base - s.Y) / k * .05) * k), c('5c7c90')); 
    for i in range(6): s.fill(tw & (np.abs((s.Y - base + (6 + i * 12) * k) + (s.X - x - 62 * k) * .7) < .7), c('c8dce0'), .7)
    if night:
        for o, h_, w_ in ((24, 40, 5), (42, 50, 5.4), (62, 60, 5)): lit_windows(s, P([(-w_, 2), (-w_, h_), (w_, h_), (w_, 2)], o), int(18 * k), seed + o, .55)

def city(s, base, top, seed, wins=0, hz=.45): s.skyline(base, top, seed, hz, 'b2', .14, wins=wins)

@scene
def sh_club():
    """지하 클럽: 천장의 물결 조명, 심장처럼 뛰는 바닥, 파란 눈들. 구석에서 유리 탁자가 떠오른다"""
    s = Scene('club', 901); s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('0a1028')), (60, hexc('1c2858')), (H, hexc('10183a'))]), lit=False)
    for x in range(0, 410, 34): s.fill(s.rect(x, 0, x + 1.4, 66), hexc('0c1330'), .9, lit=False); s.fill(s.rect(x + 1.4, 0, x + 2.4, 66), hexc('2c3c78'), .6, lit=False)
    v = np.sin(s.X / 8.5 + 1.7 * np.sin(s.Y / 5.2)) + np.sin(s.X / 14.0 - s.Y / 4.6 + 1.2); w_ = np.clip(1 - s.Y / 62, 0, 1); s.rgb += ((np.abs(v) < .16) * w_ * .75)[..., None] * hexc(TEAL); s.rgb += ((np.abs(v - .7) < .1) * w_ * .3)[..., None] * hexc('3a8af0')
    s.fill(s.rect(0, 0, W, 5), hexc('050817'), lit=False); [s.fill(s.rect(x - 7, 5, x + 7, 9), hexc('18203e'), lit=False) or s.glowfill(s.disc(x, 10, 2.4), hexc(c), 1.2) for x, c in ((60, TEAL), (134, GOLD), (205, TEAL), (276, GOLD), (344, TEAL))]
    for x, c in ((134, GOLD), (276, GOLD), (60, TEAL), (344, TEAL)): s.rgb += (s.poly([(x - 2, 11), (x + 2, 11), (x + 24, 84), (x - 24, 84)]) * np.clip(1 - s.Y / 90, 0, 1) * .16)[..., None] * hexc(c)
    # 바닥: 원근 타일 + 박동
    s.fill(s.rect(0, 66, W, H), s.vgrad([(66, hexc('18234c')), (H, hexc('0c1432'))]), lit=False)
    for i in range(-9, 10): s.fill(s.line([(205 + i * 24, 66), (205 + i * 52, H)], 1) , hexc('2c4484'), .8, lit=False)
    for y in (66, 71, 77, 85, 95): s.fill(s.rect(0, y, W, y + 1), hexc('2c4484'), .8, lit=False)
    for i in range(5): s.fill((np.abs(np.hypot((s.X - 196) / (26 + i * 26), (s.Y - 84) / (6 + i * 5.4)) - 1) < .055 - i * .006) & (s.Y > 66), hexc(TEAL), .85 - i * .15, lit=False)
    # DJ와 스피커
    s.fill(s.rect(156, 44, 236, 68), hexc('141c3c')); s.fill(s.rect(152, 41, 240, 45), hexc('2c3a6a')); ecg = [(160, 57), (174, 57), (178, 52), (182, 63), (186, 48), (190, 60), (194, 57), (208, 57), (212, 52), (216, 63), (220, 50), (224, 57), (232, 57)]; s.glowfill(s.line(ecg, 1), hexc(GOLD), 1.1)
    fig(s, 196, 58, 2.6, hair='2a2030', coat='3a2c5c', arm='up'); s.fill(s.line([(192, 36), (194, 32), (199, 32), (201, 36)], 1) , hexc('e8ecf4'), lit=False); s.fill(s.rect(190.6, 35, 193, 39) | s.rect(199.4, 35, 201.6, 39), hexc('e8ecf4'), lit=False); s.fill(s.rect(152, 41, 240, 44), hexc('2c3a6a')); s.fill(s.disc(172, 41, 5) & (s.Y < 42), hexc('0a0e20')); s.fill(s.disc(222, 41, 5) & (s.Y < 42), hexc('0a0e20'))
    for x in (126, 266):
        s.fill(s.rect(x - 17, 14, x + 17, 68), hexc('0c1228')); s.fill(s.rect(x - 17, 14, x + 17, 15) | s.rect(x - 17, 14, x - 16, 68), hexc('33447c'))
        for y, r in ((24, 6), (38, 7), (56, 11)): s.fill(s.disc(x, y, r), hexc('d8a840')); s.fill(s.disc(x, y, r - 1.4), hexc('141a30')); s.fill(s.disc(x, y, r * .62), hexc('2a3556')); s.fill(s.disc(x, y, r * .3), hexc('c8a050'))
        for i in range(3): s.fill((np.abs(np.hypot(s.X - x, s.Y - 56) - 15 - i * 5) < .7) & (np.abs(s.Y - 56) < 9) , hexc('ffe8a0'), .6 - i * .16, lit=False)
    # 춤추는 사람들
    r = rnd(902); spots = [(x + r.uniform(-4, 4), y + r.uniform(-1, 1), k) for y, k, xs in ((76, 1.9, range(100, 300, 17)), (84, 2.2, range(112, 296, 21))) for x in xs]
    for i, (x, y, k) in enumerate(spots):
        fig(s, x, y, k, hair=['14121c', '2a2030', '3a2a3a'][i % 3], coat=['3a2c5c', '24407a', '5a2c4c', '1f5a6a', '6a5a3a', '2a2f50'][int(r.integers(6))], arm=['up', 'out', None, 'up'][int(r.integers(4))])
        if i % 2: blue(s, x, y, k)
    # 떠오르는 탁자와 소파의 여섯
    s.fill(s.rect(300, 62, 404, 90), hexc('3c2c5e')); s.fill(s.rect(300, 60, 404, 66), hexc('5a4488')); s.fill(s.rect(298, 66, 306, 92) | s.rect(398, 66, 406, 92), hexc('4a3874'))
    for i, x in enumerate((312, 327, 342, 358, 374, 390)):
        y = 95 + (i % 2) * 3; fig(s, x, y, 2.35, hair=['1c1a20', '4a3428', '26262e', '6a4a34', '1c1a20', '3a2a22'][i], coat='c4ccd8'); [s.fill(s.disc(x + a, y - 11 + b, 1.2), hexc('7a90b8')) for a, b in ((-1.6, 0), (1, -1.6), (1.4, 1.4))]; blue(s, x, y, 2.35)
    tb = s.poly([(312, 48), (330, 40), (392, 46), (376, 55)]); s.fill(tb, hexc('9ae8f0'), .55, lit=False); s.fill(s.line([(312, 48), (330, 40), (392, 46), (376, 55), (312, 48)], 1), hexc('eaffff'), lit=False); s.fill(s.line([(316, 50), (314, 60)], 1) | s.line([(374, 55), (376, 65)], 1) | s.line([(388, 47), (391, 57)], 1), hexc('b8c8dc'), lit=False)
    for x, y, a in ((336, 37, 1), (350, 38, -1), (368, 40, 1)): s.fill(s.poly([(x, y), (x + 3, y + .6), (x + 4 + a, y + 8), (x - 1 + a, y + 7)]), hexc('3aa0c0'), lit=False); s.fill(s.rect(x + .6, y - 3, x + 2.4, y + 1), hexc('e8f4f8'), lit=False)
    for i in range(3): s.fill(np.abs(np.hypot((s.X - 352) / 3.4, s.Y - 60) - 6 - i * 4) < .5, hexc('58d8ff'), .6 - i * .16, lit=False)
    s.lamps += [(352, 56, 60, hexc('58d8ff'), .9), (196, 70, 110, hexc(TEAL), .5), (80, 80, 70, hexc(GOLD), .5)]
    # 의자에 앉힌 손님과 반짝이 셔츠, 두 사람
    s.fill(s.rect(76, 82, 90, 85) | s.rect(76, 85, 78, 97) | s.rect(88, 85, 90, 97) | s.rect(74, 70, 77, 86), hexc('7a5a34')); fig(s, 83, 94, 2.3, coat='5a2c4c', hair='2a2030'); hx, hy = 104, 97; fig(s, hx, hy, 2.9, hair='5a4030', coat='d8a840', arm='out'); m = s.poly([(hx - 5, hy - 9), (hx - 4.6, hy - 20), (hx + 4.6, hy - 20), (hx + 5, hy - 9)]); s.glowfill(m & ((s.X.astype(int) * 3 + s.Y.astype(int) * 5) % 7 == 0), hexc('fff8d0'), .9)
    fig(s, 26, 99, 3.0, **TAE, sword=True); fig(s, 54, 100, 3.05, **HAN)
    for x, y in ((132, 97), (142, 99), (176, 96), (226, 98), (236, 95), (262, 99), (284, 97)): s.fill(s.rect(x, y, x + 3, y + 1.6), hexc('58c8e8'), lit=False); s.fill(s.rect(x + 3, y, x + 4, y + 1.6), hexc('e8f4f8'), lit=False)
    s.indoor = True; return s

@scene
def sh_rooftop():
    """8층 옥상: 건물만 한 향수 광고의 이마에 박힌 창, 리본 밑에 매달린 사람, 팔이 부푼 흰 구두의 남자"""
    s = Scene('shyn', 911); s.sky(horizon=66, cloud_y=(8, 26)); city(s, 66, 40, 911, 150, .5); s.skyline(74, 52, 912, .2, 'b3', .1, wins=110); tower(s, 150, 9, -4, 62, ring=False); cloud_cap(s, 150, 14, 3, .85, 913)
    # 난간 너머 허공: 아득한 아래의 찻길
    s.fill(s.rect(228, 58, W, H), s.vgrad([(58, hexc('0e1830')), (H, hexc('1a2c50'))]), lit=False); s.fill(s.poly([(262, H), (300, 66), (318, 66), (344, H)]), hexc('26365a'), lit=False)
    r = rnd(914)
    for i in range(26): t = r.random(); s.fill(s.disc(302 + (r.random() - .5) * 60 * t + 6, 68 + t * 34, .6 + t * .9), hexc(['ffd070', 'ff6a50', 'f4f4e8'][i % 3]), lit=False)
    for x0 in (232, 346, 378):
        for j in range(9): s.fill(s.rect(x0 + (j % 3) * 9, 70 + (j // 3) * 10, x0 + 4 + (j % 3) * 9, 74 + (j // 3) * 10), hexc('ffd890' if (j * 7 + x0) % 3 else '24365c'), .8, lit=False)
    # 전광판
    s.fill(s.rect(238, 0, 406, 62), hexc('0c1226')); scr = s.rect(241, 2, 403, 59); X, Y = s.X, s.Y; s.fill(scr, s.vgrad([(0, hexc('20466c')), (59, hexc('3aa0a4'))]) * .95, lit=False)
    s.fill(scr & (((X - 358) / 56) ** 2 + ((Y - 22) / 54) ** 2 < 1), hexc('1c1428'), lit=False); face = scr & (((X - 354) / 33) ** 2 + ((Y - 33) / 36) ** 2 < 1); s.fill(face, hexc('f2cdb8'), lit=False); s.fill(face & (X > 370), hexc('dba896'), lit=False)
    s.fill(scr & s.poly([(312, 2), (344, 2), (328, 18), (320, 38), (318, 59), (306, 59)]), hexc('1c1428'), lit=False); s.fill(scr & s.poly([(362, 2), (398, 2), (403, 59), (388, 59), (390, 34), (380, 14)]), hexc('1c1428'), lit=False)
    for ex in (340, 370): s.fill((np.abs(Y - 28 - 3 * np.sqrt(np.clip(1 - ((X - ex) / 8.5) ** 2, 0, 1))) < .9) & (np.abs(X - ex) < 8.5), hexc('2a1a24'), lit=False); [s.fill(s.line([(ex + a * 6, 29.6 + (1 - abs(a)) * 2), (ex + a * 8.6, 33 + (1 - abs(a)) * 2)], 1), hexc('2a1a24'), lit=False) for a in (-1, -.5, 0, .5, 1)]; s.fill((np.abs(Y - 21 + 1.6 * np.sqrt(np.clip(1 - ((X - ex) / 9) ** 2, 0, 1))) < .9) & (np.abs(X - ex) < 9), hexc('5a3a34'), lit=False)
    s.fill(s.line([(356, 34), (358.6, 43), (354, 44)], 1), hexc('c89484'), lit=False); s.fill(s.poly([(345, 51), (351, 48.6), (354, 49.8), (357, 48.6), (364, 51), (357, 55), (351, 55)]), hexc('d0344a'), lit=False); s.fill(s.line([(345, 51.4), (364, 51.4)], 1), hexc('7a1a30'), lit=False)
    s.fill(s.rect(246, 24, 268, 55), hexc('e8b848'), lit=False); s.fill(s.rect(248, 26, 254, 53), hexc('fff0b0'), lit=False); s.fill(s.rect(253, 15, 261, 24), hexc('fff8dc'), lit=False); s.fill(s.rect(251, 36, 264, 44), hexc('1c2c50'), lit=False)
    s.fill(scr & (s.Y.astype(int) % 3 == 0), hexc('0a1430'), .18, lit=False)
    sx, sy = 340, 12; q = rnd(915)
    for i in range(9): a = i * .7 + q.uniform(-.2, .2); L = q.uniform(10, 24); s.fill(s.line([(sx, sy), (sx + np.cos(a) * L * .5 + q.uniform(-2, 2), sy + np.sin(a) * L * .5), (sx + np.cos(a) * L, sy + np.sin(a) * L)], 1) & scr, hexc('f4ffff'), lit=False)
    for x, y, w_, c in ((316, 6, 22, TEAL), (342, 16, 16, '0a1430'), (322, 19, 12, 'ffffff'), (348, 9, 14, TEAL)): s.fill(s.rect(x, y, x + w_, y + 1.6), hexc(c), .85, lit=False)
    s.fill(s.line([(sx, sy), (290, 22)], 2), hexc('f6f8ff'), lit=False); s.fill(s.poly([(306, 18), (311, 17), (306, 32), (300, 31)]) | s.poly([(308, 18), (313, 17), (317, 29), (311, 30)]), hexc('f03a3a'), lit=False)
    yx, yy, yk = 287, 52, 2.9; fig(s, yx, yy, yk, **YUAN); pony(s, yx, yy, yk, '2a2022', -1.0, 'e83a3a'); s.fill(s.line([(yx + 1.4 * yk, yy - 6.4 * yk), (291, 23)], 2), hexc('e8ecf2'), lit=False); s.fill(s.disc(291, 22.6, 1.8), hexc('e6c6ac'), lit=False); blue(s, yx, yy, yk, False)
    for a in (248, 296, 396): s.fill(s.line([(a, 62), (a, 84)], 2), hexc('38486c')); 
    for i in range(3): s.fill(s.line([(248 + i * 50, 62), (298 + i * 50, 80)], 1) | s.line([(298 + i * 50, 62), (248 + i * 50, 80)], 1), hexc('38486c'))
    s.fill(s.rect(238, 60, 406, 63), hexc('46587e')); s.lamps += [(322, 34, 130, hexc('9ae0e0'), .8), (270, 40, 70, hexc('ffe0a0'), .5)]
    # 옥상
    s.fill(s.poly([(0, 74), (232, 72), (242, H), (0, H)]), hexc('3c4a68')); s.fill(s.poly([(0, 74), (232, 72), (242, H), (0, H)]) & (s.noise(7, 2, 2, seed=916) > .6), hexc('485878')); s.fill(s.poly([(0, 66), (230, 64), (232, 73), (0, 75)]), hexc('566788')); s.fill(s.poly([(0, 66), (230, 64), (230, 66), (0, 68)]), hexc('8494b4')); s.fill(s.poly([(228, 64), (234, 64), (246, H), (238, H)]), hexc('6a7a9c'))
    s.fill(s.rect(98, 30, 130, 60), hexc('6a7890')); s.fill(s.rect(98, 30, 106, 60), hexc('8c9ab4')); s.fill(s.rect(120, 30, 130, 60), hexc('4a5670')); s.fill(((X - 114) / 17) ** 2 + ((Y - 30) / 4) ** 2 < 1, hexc('a4b0c8')); [s.fill(s.rect(a, 60, a + 2, 76), hexc('3a4660')) for a in (100, 113, 126)]
    s.fill(s.rect(0, 32, 44, 82), hexc('5c6a88')); s.fill(s.rect(0, 30, 48, 34), hexc('8494b4')); s.fill(s.rect(10, 42, 36, 82), hexc('38445c')); s.fill(s.rect(12, 44, 34, 82), s.vgrad([(44, hexc('8a6a48')), (82, hexc('f0c070'))]), lit=False); [s.fill(s.rect(12, 62 + i * 5, 34, 63.4 + i * 5), hexc('7a5a40'), lit=False) for i in range(4)]; s.fill(s.poly([(12, 44), (34, 44), (12, 62)]), hexc('5a4a48'), lit=False); s.lamps.append((24, 74, 74, hexc('ffd080'), .8)); s.fill(s.poly([(46, 84), (84, 80), (92, 87), (54, 91)]), hexc('8a5a44')); s.fill(s.poly([(46, 84), (84, 80), (85, 81.4), (47, 85.4)]), hexc('c08a68')); s.fill(s.disc(82, 84, 1.4), hexc(GOLD))
    for x in (196, 212): s.fill(s.rect(x, 62, x + 13, 74), hexc('8c98ac')); s.fill(s.disc(x + 6.5, 68, 4.4), hexc('2a3450')); s.fill(s.line([(x + 3, 65), (x + 10, 71)], 1) | s.line([(x + 10, 65), (x + 3, 71)], 1), hexc('8c98ac'))
    # 흰 구두의 남자
    x, y, k = 176, 95, 3.3; fig(s, x, y, k, hair='3a2a3a', coat='e8e4da', legs='22283c'); s.fill(s.rect(x - 5, y - 1.6, x - .4, y + 1) | s.rect(x + .6, y - 1.6, x + 5.6, y + 1), hexc('ffffff'), lit=False)
    El = lambda cx, cy, rx, ry, an: ((((X - cx) * np.cos(an) + (Y - cy) * np.sin(an)) / rx) ** 2 + ((-(X - cx) * np.sin(an) + (Y - cy) * np.cos(an)) / ry) ** 2 < 1); hot = hexc('e2b49a')
    for cx, cy, rx, ry, an in ((x + 9, y - 21, 7, 5.6, .3), (x + 17, y - 17, 10, 8.2, .9), (x + 20, y - 7, 9.4, 7, 1.7), (x + 17, y - 1, 6.6, 5.4, 0)): s.fill(El(cx, cy, rx + .9, ry + .9, an), hexc('6a4a50')); 
    for cx, cy, rx, ry, an in ((x + 9, y - 21, 7, 5.6, .3), (x + 17, y - 17, 10, 8.2, .9), (x + 20, y - 7, 9.4, 7, 1.7), (x + 17, y - 1, 6.6, 5.4, 0)): s.fill(El(cx, cy, rx, ry, an), hot); s.fill(El(cx, cy, rx, ry, an) & ~El(cx - 2, cy - 1.6, rx, ry, an), hot * .7); s.fill(El(cx - 2, cy - 2, rx * .5, ry * .4, an), hexc('f8d8c0'))
    for a_ in (13, 16, 19): s.fill(s.line([(x + a_, y - 2), (x + a_, y + 3)], 1), hexc('8a5c54'))
    s.glowfill(s.line([(x + 5, y - 21), (x + 11, y - 20), (x + 17, y - 14), (x + 21, y - 6), (x + 18, y)], 1) | s.line([(x + 11, y - 20), (x + 18, y - 23)], 1) | s.line([(x + 17, y - 14), (x + 25, y - 13)], 1) | s.line([(x + 17, y - 14), (x + 13, y - 7)], 1), hexc('58d8ff'), 1.2); s.fill(s.rect(x - 1, y - 20, x + 1, y - 12), hexc('d8b49c')); blue(s, x, y, k); s.lamps.append((x + 14, y - 14, 34, hexc('9ae0ff'), .4)); s.fill(s.line([(x - 5, y - 21), (x - 10, y - 26), (x - 5, y - 30)], 2), hexc('e8e4da'))
    for i, (a, b) in enumerate(((148, 97), (155, 99), (163, 98), (188, 99), (197, 97), (206, 99), (212, 96))): s.fill(s.rect(a, b, a + 3, b + 1.6), hexc('58c8e8'), lit=False); s.fill(s.rect(a + 3, b, a + 4, b + 1.6), hexc('f0f8fc'), lit=False)
    fig(s, 112, 97, 2.9, **TAE, sword=True, arm='out'); fig(s, 82, 99, 3.0, **HAN, arm='out'); return s

@scene
def sh_stairs():
    """8층과 7층 사이의 비상계단: 은박 담요를 두른 사람, 불 꺼진 창, 아래로 지나가는 들것"""
    s = Scene('shyn', 921); s.t = dict(s.t, amb=.76, ambc=(.94, .98, 1.04)); s.fill(np.ones((H, W), bool), hexc('4e5c7c')); s.fill(s.noise(30, 9, 3, seed=921) > .58, hexc('576688'), .7); s.fill(s.rect(0, 0, W, 6), hexc('2c3650'))
    for x in (0, 136, 272, 408): s.fill(s.rect(x, 6, x + 1, H), hexc('3a4664'))
    s.fill(s.rect(0, 36, W, 38), hexc(TEAL) * .55, .7); D = lambda ch, x, y, k: digit(s, ch, x, y, k, 'e8eef4') if False else None
    # 층 번호: 큰 페인트 글씨
    def num(rows, x, y, k, col): [s.fill(s.rect(x + i * k, y + j * k, x + i * k + k, y + j * k + k), hexc(col)) for j, row in enumerate(rows) for i, c in enumerate(row) if c == '1']
    num(('111', '101', '111', '101', '111'), 26, 12, 4, '8ce4dc'); num(('111', '001', '010', '010', '010'), 366, 48, 4, '8ce4dc'); num(('1111', '1000', '1110', '1000', '1000'), 42, 20, 2.4, '8ce4dc'); num(('1111', '1000', '1110', '1000', '1000'), 382, 56, 2.4, '8ce4dc')
    # 위에서 내려오는 계단 (왼쪽 위 → 오른쪽 아래)
    s.fill(s.rect(0, 54, 92, 60), hexc('8a98b4')); s.fill(s.rect(0, 58, 92, H), hexc('39455f'))
    for i in range(9):
        x0 = 92 + i * 25; y0 = 54 + (i + 1) * 4.6; s.fill(s.poly([(x0, y0), (x0 + 25, y0), (x0 + 25, H), (x0, H)]), hexc('46536f')); s.fill(s.rect(x0, y0, x0 + 25, y0 + 1.8), hexc('9aa8c4')); s.fill(s.rect(x0, y0 - 4.6, x0 + 1.4, y0), hexc('303c56'))
    s.fill(s.rect(316, 95.4, W, H), hexc('6a7894')); s.fill(s.rect(316, 95.4, W, 97), hexc('9aa8c4'))
    # 난간
    s.fill(s.line([(0, 28), (92, 28), (322, 70), (W, 70)], 2), hexc('2a7a88')); s.fill(s.line([(0, 27), (92, 27), (322, 69), (W, 69)], 1), hexc('7ae4dc'))
    for x in range(8, 410, 21): yb = 54 if x < 92 else min(95, 54 + (x - 92) / 25 * 4.6 + 4); yt = 28 if x < 92 else 28 + (min(x, 322) - 92) * .1826; s.fill(s.rect(x, yt, x + 1, yb), hexc('2a7a88'))
    # 비상등과 유도등
    s.fill(s.rect(118, 8, 150, 20), hexc('1a2440')); s.glowfill(s.rect(119.4, 9.4, 148.6, 18.6), hexc('2ad8a4'), .9); s.fill(s.disc(128, 11.4, 1.2) | s.line([(128, 12.6), (126, 15)], 1) | s.line([(126, 15), (129, 17.4)], 1) | s.line([(126, 15), (123.6, 17)], 1) | s.line([(128, 13), (131, 14.4)], 1) | s.rect(136, 10.4, 143, 17.6), hexc('f4fff8'), lit=False); s.lamps += [(134, 14, 90, hexc('4af0c8'), .8), (232, 6, 120, hexc('ffe8c0'), .8), (372, 6, 80, hexc('ffe8c0'), .5)]
    for x in (232, 372): s.glowfill(s.rect(x - 14, 6, x + 14, 8.6), hexc('fff4dc'), 1.0)
    eye(s, 300, 12, 2.0)
    # 담요 두른 사람: 계단 중간에 앉음
    x, y, k = 214, 90, 3.5; s.fill(s.rect(x - 3, y - 10, x + 14, y - 5), hexc('2a2a36')); s.fill(s.rect(x + 10, y - 8, x + 15, y + 3), hexc('2a2a36')); s.fill(s.rect(x + 9, y + 2, x + 18, y + 5), hexc('f2f4f8')); s.fill(s.rect(x + 10, y + 1, x + 13, y + 2.6), hexc('e83a3a'))
    bl = s.poly([(x - 11, y - 3), (x - 10, y - 18), (x - 4, y - 25), (x + 5, y - 25), (x + 10, y - 17), (x + 12, y - 5)]); s.fill(bl, hexc('b4c0d0')); s.fill(bl, hexc('a8b6ca')); [s.fill(bl & s.poly([(x + a, y + b), (x + a + c, y + b - 5), (x + a + c * .4, y + b - 11)]), hexc(h_)) for a, b, c, h_ in ((-11, -3, 7, '6c7c98'), (-9, -10, 6, 'eef4ff'), (-7, -15, 7, '7e8eaa'), (-3, -4, 6, 'f8fcff'), (-2, -13, -5, 'd0dcec'), (4, -3, 7, '62728e'), (5, -10, 5, 'eef4ff'), (8, -4, 4, 'c0cede'), (2, -18, 6, 'f8fcff'), (-1, -21, -5, '8292ae'), (-6, -5, 5, 'f0d8a0'), (6, -15, -4, 'f0d8a0'))]; s.fill(bl & (np.abs(X_(s) - x - 1 - (y - 14 - s.Y) * .1) < .8), hexc('6a7894'))
    s.fill(s.disc(x, y - 29, 4.4), hexc('e6c6ac')); s.fill((s.disc(x, y - 30.2, 4.9) & (s.Y < y - 28.6)) | s.rect(x - 4.9, y - 31, x - 2.6, y - 25), hexc('2a2022')); pony(s, x, y, k, '2a2022', 1.0, 'e83a3a'); s.glowfill(s.rect(x + 1, y - 29.4, x + 3, y - 27.6), hexc('58d8ff'), 1.3); s.fill(s.rect(x - 2.2, y - 29, x - .8, y - 27.6), hexc('2a2022')); s.glowfill(s.rect(x + 2, y - 15, x + 7, y - 11), hexc('ffb060'), .8); s.fill(s.rect(x, y - 13, x + 3, y - 10) | s.rect(x + 6, y - 13, x + 9, y - 10), hexc('e6c6ac')); s.lamps.append((x + 4, y - 14, 26, hexc('ffb060'), .7))
    s.fill(s.line([(178, 86), (196, 26)], 2), hexc('d8ccb4')); s.fill(s.poly([(194, 27), (198.6, 28), (198, 17)]), hexc('eef4fc')); s.fill(s.poly([(193, 30), (198, 31), (199, 40), (195, 38)]), hexc('e83a3a'))
    # 들것
    mx = 344; fig(s, mx - 26, 99, 2.7, coat='e8f0f4', hair='2a2a34', arm='out'); fig(s, mx + 30, 99, 2.7, coat='e8f0f4', hair='4a3a30'); s.fill(s.rect(mx - 20, 84, mx + 26, 86), hexc('d8a840')); s.fill(s.poly([(mx - 14, 84), (mx - 10, 78), (mx + 14, 78), (mx + 20, 84)]), hexc('8ac0cc')); s.fill(s.disc(mx - 15, 80, 3), hexc('e6c6ac')); s.fill(s.disc(mx - 16, 78.6, 3) & (s.X < mx - 14), hexc('3a2a22')); s.glowfill(s.rect(mx - 15, 79, mx - 13.4, 80.4), hexc('58d8ff'), 1.0); s.fill(s.rect(mx - 2, 79, mx + 4, 81) | s.rect(mx, 77, mx + 2, 83), hexc('f4f8fc'))
    fig(s, 146, 63.4 + 9.2, 2.7, **TAE, sword=True) if False else fig(s, 112, 58.4, 2.6, **TAE, sword=True); fig(s, 64, 54, 2.65, **HAN); s.indoor = True; return s

def X_(s): return s.X


def panes(s, holes, col, y0=0, y1=H, frame='2c3a58', mull=0):
    """바깥 풍경을 먼저 그린 뒤 벽으로 덮고 창만 남긴다"""
    m = (s.Y >= y0) & (s.Y < y1)
    for x0, a, x1, b in holes: m &= ~s.rect(x0, a, x1, b)
    s.fill(m, hexc(col))
    for x0, a, x1, b in holes:
        s.fill(s.rect(x0 - 1.4, a - 1.4, x1 + 1.4, b + 1.4) & ~s.rect(x0, a, x1, b), hexc(frame))
        for i in range(1, mull): x = x0 + (x1 - x0) * i / mull; s.fill(s.rect(x - .6, a, x + .7, b), hexc(frame))

def view(s, base=52, seed=1, tx=236, tw=24, px=None, pk=.5, riv=8, wins=0):
    """강이 굽는 자리의 흰 탑: 둘레의 마천루가 난간처럼 보인다"""
    s.sky(horizon=base, cloud_y=(8, base * .6)); city(s, base, base - 14, seed, wins, .55)
    for x in (px if isinstance(px, (list, tuple)) else [px] if px else []): pudong(s, x, base, pk, .35, seed)
    tower(s, tx, tw, -4, base); cloud_cap(s, tx, tw * .9, 3, .95, seed + 2); river(s, base, base + riv, .7)
    if s.t['amb'] < .9: streak(s, tx, base + 2, tw * .42, max(3, int(riv / 2)), 'dfe6ff', .6)

UNI = dict(hair='1c1a20', coat='24386a', legs='1a2036')   # 총국 직원
def num(s, txt, x, y, k, col, glow=None):
    G = {'0': '75557', '1': '26227', '2': '71747', '3': '71717', '4': '55711', '5': '74717', '6': '74757', '7': '71122', '8': '75757', '9': '75717'}
    m = np.zeros((H, W), bool)
    for i, ch in enumerate(txt):
        for j, d in enumerate(G[ch]):
            for b in range(3):
                if int(d) >> (2 - b) & 1: m |= s.rect(x + (i * 4 + b) * k, y + j * k, x + (i * 4 + b + 1) * k, y + (j + 1) * k)
    s.glowfill(m, hexc(col), glow) if glow else s.fill(m, hexc(col))
def mask_(s, x, y, k, kind):
    """시장의 가면"""
    hx, hy = x, y - 8.2 * k; k_ = max(.72, min(1, s.t['amb'] * 1.3)); F = lambda m, c: (s.fill(m, hexc(c) * k_, lit=False), s.__dict__.setdefault('keep', []).append((m, hexc(c) * k_)) if kind == 'pig' else None); D = lambda a, b, r: s.disc(hx + a * k, hy + b * k, r * k)
    if kind == 'pig': F(D(0, 0, 1.35), 'f4a4b4'); F(D(-1, -1.2, .5) | D(1, -1.2, .5), 'd87a90'); F(D(0, .35, .62), 'fcc8d0'); F(s.rect(hx - .3 * k, hy + .1 * k, hx - .05 * k, hy + .6 * k) | s.rect(hx + .1 * k, hy + .1 * k, hx + .35 * k, hy + .6 * k), '7a3a4a')
    elif kind == 'rabbit': F(s.rect(hx - .95 * k, hy - 3.4 * k, hx - .25 * k, hy - .8 * k) | s.rect(hx + .3 * k, hy - 3.4 * k, hx + 1.0 * k, hy - .8 * k), 'f4f4f8'); F(s.rect(hx - .75 * k, hy - 3 * k, hx - .45 * k, hy - 1 * k) | s.rect(hx + .5 * k, hy - 3 * k, hx + .8 * k, hy - 1 * k), 'f0a8b8'); F(D(0, 0, 1.35), 'f8f8fc'); F(D(0, .4, .3), 'f0889c')
    elif kind == 'fox': F(D(0, 0, 1.3) | s.poly([(hx - 1.5 * k, hy - 2.2 * k), (hx - .3 * k, hy - 1 * k), (hx - 1.3 * k, hy)]) | s.poly([(hx + 1.5 * k, hy - 2.2 * k), (hx + .3 * k, hy - 1 * k), (hx + 1.3 * k, hy)]), 'e88a3a'); F(s.poly([(hx - 1 * k, hy + .2 * k), (hx + 1 * k, hy + .2 * k), (hx, hy + 1.5 * k)]), 'fcf4e8'); F(D(0, 1.1, .3), '2a1a1a')
    elif kind == 'frog': F(D(0, .1, 1.4) | D(-.8, -1.1, .6) | D(.8, -1.1, .6), '5ab06a'); F(D(-.8, -1.1, .34) | D(.8, -1.1, .34), 'f4fce8'); F(s.rect(hx - .9 * k, hy + .5 * k, hx + .9 * k, hy + .8 * k), '2a5a3a')
    elif kind == 'dragon': F(D(0, 0, 1.4), '2aa89a'); F(s.poly([(hx - 1.2 * k, hy - .8 * k), (hx - 1.9 * k, hy - 2.8 * k), (hx - .5 * k, hy - 1.2 * k)]) | s.poly([(hx + 1.2 * k, hy - .8 * k), (hx + 1.9 * k, hy - 2.8 * k), (hx + .5 * k, hy - 1.2 * k)]), 'f0c050'); F(s.rect(hx - .9 * k, hy + .5 * k, hx + .9 * k, hy + .9 * k), 'f8f4e0')
    elif kind == 'baby': F(D(0, 0, 1.45), 'fce4d4'); F(D(-.8, .4, .34) | D(.8, .4, .34), 'f4907a'); F(s.rect(hx - .6 * k, hy + .5 * k, hx + .6 * k, hy + .85 * k), 'c03a3a'); F(s.rect(hx - .2 * k, hy - 1.7 * k, hx + .2 * k, hy - 1.1 * k), '1c1a20')
    elif kind == 'old': F(D(0, 0, 1.35), 'd8c8b0'); F(s.poly([(hx - .9 * k, hy + .4 * k), (hx + .9 * k, hy + .4 * k), (hx, hy + 2.4 * k)]), 'f0f0ea'); F(s.rect(hx - .8 * k, hy, hx - .5 * k, hy + 1 * k) | s.rect(hx + .5 * k, hy, hx + .8 * k, hy + 1 * k), '6ac0e0')
    elif kind == 'monkey': F(D(-1.2, 0, .55) | D(1.2, 0, .55) | D(0, 0, 1.35), '8a5a3a'); F(D(0, .25, .95), 'f0cca4'); F(s.rect(hx - .5 * k, hy + .6 * k, hx + .5 * k, hy + .85 * k), '7a3a2a')
    if kind != 'frog': F(s.rect(hx - .7 * k, hy - .4 * k, hx - .25 * k, hy) | s.rect(hx + .3 * k, hy - .4 * k, hx + .75 * k, hy), '1a1420')
def pig(s, x, y, k, **kw): fig(s, x, y, k, **TAE, sword=True, **kw); mask_(s, x, y, k, 'pig')
def rabbit(s, x, y, k, **kw): fig(s, x, y, k, **HAN, **kw); mask_(s, x, y, k, 'rabbit')

@scene
def sh_arrival():
    """각성자 전용 입국장, 오전: 보리차 색 하늘과 탑, 붉은 융단 창구의 홍채 기계, 번호표 줄과 서류 한 뭉치"""
    s = Scene('shy', 931); view(s, 48, 931, 262, 26, (300,), .42, 10); panes(s, [(104, 9, 404, 50)], 'cfc4aa', 0, 66, '4a5a78', 6)
    s.fill(s.poly([(0, 0), (W, 0), (W, 7), (104, 9), (0, 14)]), hexc('e4dcc4')); [s.fill(s.line([(x, 0), (x + 10, 8)], 1), hexc('9c947e')) for x in range(6, 410, 12)]; s.fill(s.rect(0, 56, W, 58), hexc('4a5a78'))
    s.fill(s.rect(0, 64, W, H), s.vgrad([(64, hexc('b0a68e')), (H, hexc('8c8470'))])); [s.fill(s.line([(205 + i * 22, 64), (205 + i * 52, H)], 1), hexc('9a907a')) for i in range(-9, 10)]; [s.fill(s.rect(0, y, W, y + 1), hexc('9a907a')) for y in (68, 74, 82, 92)]; s.fill(s.rect(240, 64, 288, H) & (s.Y.astype(int) % 3 == 0), hexc('f8f0d8'), .3)
    for x in (100, 204, 306, 404): s.fill(s.rect(x - 4, 0, x + 4, 70), hexc('5a6a8a')); s.fill(s.rect(x - 4, 0, x - 1, 70), hexc('8494b0')); eye(s, x, 30, 2.2)
    # 붉은 융단 창구와 홍채 기계
    s.fill(s.poly([(4, H), (26, 72), (112, 72), (128, H)]), hexc('b03038')); s.fill(s.poly([(12, H), (31, 73), (34, 73), (18, H)]) | s.poly([(104, 73), (107, 73), (120, H), (114, H)]), hexc('e8c060'))
    s.fill(s.rect(10, 50, 78, 72), hexc('34466e')); s.fill(s.rect(8, 48, 80, 51), hexc('d8a840')); s.glowfill(s.rect(20, 30, 68, 42), hexc('182850'), .2); s.fill(s.rect(20, 30, 68, 42), hexc('16244a')); s.glowfill(s.rect(30, 34, 34, 38) | s.rect(38, 34, 42, 38) | s.rect(46, 34, 50, 38) | s.rect(54, 34, 58, 38), hexc(GOLD), .8)
    s.fill(s.rect(88, 58, 92, 92), hexc('4a5a78')); s.fill(s.rect(80, 90, 100, 93), hexc('38445c')); s.fill(s.disc(90, 52, 11), hexc('38445c')); s.fill(s.disc(90, 52, 9.4), hexc('dfe8ec')); s.glowfill(np.abs(np.hypot(s.X - 90, s.Y - 52) - 7) < 1.1, hexc('ff6a50'), .9); s.fill(s.disc(90, 52, 4.4), hexc('101a30')); s.fill(s.line([(87, 49), (93, 55)], 1) | s.line([(93, 49), (87, 55)], 1), hexc('ff8a70'), lit=False)
    fig(s, 108, 84, 2.4, **UNI, arm='up'); fig(s, 122, 86, 2.4, **UNI); fig(s, 76, 82, 2.3, **UNI); s.fill(s.rect(118, 70, 127, 75), hexc('f8f4e4')); fig(s, 56, 99, 3.1, **HAN)
    s.fill(s.rect(16, 84, 34, 86), hexc('7a4a34')); s.fill(s.rect(24, 86, 26, 97), hexc('5a3626')); s.fill(s.rect(22, 80, 28, 84), hexc('f8f8f4')); wisp(s, 25, 79, 12, .7); s.fill(s.rect(29, 82, 33, 84), hexc('e8b860'))
    # 번호표 창구 넷
    for i, x in enumerate((160, 218, 276, 334)):
        s.fill(s.rect(x, 62, x + 52, 80), hexc('6a7c9c')); s.fill(s.rect(x, 60, x + 52, 63), hexc('c8d0dc')); s.fill(s.rect(x + 14, 48, x + 38, 57), hexc('101a36')); num(s, ('92', '91', '90', '89')[i], x + 19, 50, 1.6, TEAL, 1.0); fig(s, x + 34, 63, 1.9, **UNI); s.fill(s.rect(x, 62, x + 52, 80) & (s.Y > 63), hexc('6a7c9c')); s.fill(s.rect(x + 2, 66, x + 50, 67), hexc('d8a840'))
    for j in range(9): s.fill(s.rect(226, 60 - j * 1.5, 240, 61.2 - j * 1.5), hexc('fbf8ec' if j % 2 else 'dcd6c2')); s.fill(s.rect(240, 60 - j * 1.5, 242.4, 61.2 - j * 1.5), hexc(['e8463a', '3a7ad0', 'f0c840'][j % 3]))
    fig(s, 222, 92, 2.9, **TAE, sword=True, arm='out'); r = rnd(932)
    s.fill(s.rect(262, 88, 402, 91), hexc('3a4a70')); [s.fill(s.rect(x, 91, x + 2, 100), hexc('2a3650')) for x in (268, 310, 352, 396)]
    for i, x in enumerate(range(270, 402, 15)): fig(s, x, 98 + r.uniform(-1, 1), 2.3, hair=['1c1a20', '8a8a90', '5a4030', 'e8e4dc'][int(r.integers(4))], coat=['6a5a7a', '8a6a4a', '4a6a6a', 'a85a4a', 'c8b070'][int(r.integers(5))])
    drone(s, 160, 24, 1.25); s.indoor = True; return s

@scene
def sh_alley():
    """숨 쉬는 골목, 한낮: 붉은 벽돌 문틀, 장대의 이불, 일 미터마다 까만 유리알. 등불이 징검다리로 켜진다"""
    s = Scene('shy', 941); s.sky(horizon=56, cloud_y=(8, 24)); tower(s, 214, 13, -4, 58, ring=False); cloud_cap(s, 214, 12, 3, .9, 942); city(s, 58, 44, 943, 0, .6)
    s.fill(s.poly([(0, H), (170, 60), (240, 60), (W, H)]), hexc('9a9080')); u_ = lambda u: 1 - (1 - u) ** 1.7
    def pt(side, u, v): t_ = u_(u); x = t_ * 170 if side < 0 else W - t_ * 170; top = -26 + t_ * 56; bot = 104 - t_ * 44; return (x, top + (bot - top) * v)
    Qd = lambda side, u0, u1, v0, v1: s.poly([pt(side, u0, v0), pt(side, u1, v0), pt(side, u1, v1), pt(side, u0, v1)])
    for i in range(1, 9): y = 60 + 42 * (i / 9) ** 1.6; s.fill(s.rect(0, y, W, y + 1) & s.poly([(0, H), (170, 60), (240, 60), (W, H)]), hexc('7e7466'), .8)
    for i in range(-4, 5): s.fill(s.line([(205 + i * 8, 60), (205 + i * 46, H)], 1), hexc('7e7466'), .7)
    for side in (-1, 1):
        s.fill(Qd(side, 0, 1, 0, 1), hexc('8a8a88' if side < 0 else '74767c')); brick = Qd(side, 0, 1, 0, 1)
        for v in np.arange(.04, 1, .06): s.fill(s.line([pt(side, u, v) for u in np.linspace(0, 1, 12)], 1) & brick, hexc('6c6c70' if side < 0 else '5c5e68'), .55)
        s.fill(Qd(side, 0, 1, .30, .335), hexc('b05a44' if side < 0 else '92483a'))
        for u0, u1 in ((.05, .27), (.36, .52), (.60, .71), (.78, .85)):
            s.fill(Qd(side, u0, u1, .40, 1), hexc('b05a44' if side < 0 else '92483a')); s.fill(Qd(side, u0 + (u1 - u0) * .1, u1 - (u1 - u0) * .1, .37, .43), hexc('e0d0a8')); s.fill(Qd(side, u0 + (u1 - u0) * .2, u1 - (u1 - u0) * .2, .50, 1), hexc('2c2428')); s.fill(Qd(side, u0 + (u1 - u0) * .2, u1 - (u1 - u0) * .2, .43, .50), hexc('d8c498')); m = (u0 + u1) / 2; s.fill(s.line([pt(side, m, .52), pt(side, m, 1)], 1), hexc('4a3a3a')); s.fill(s.disc(*pt(side, m - .02, .76), 1.6 * (1.2 - u0)), hexc('d8a840'))
            s.fill(Qd(side, u0 + .02, u1 - .02, .10, .26), hexc('34405a')); s.fill(Qd(side, u0 + .02, (u0 + u1) / 2, .10, .26), hexc('56688a'))
        for i, u in enumerate((.02, .315, .56, .745, .88)): x, y = pt(side, u, .33); r_ = 3.2 * (1 - u_(u) * .62); eye(s, x + 5 * -side * (1 - u), y + 3, r_)
        for i, u in enumerate((.30, .55, .74, .87)): x, y = pt(side, u, .44); k = 1 - u_(u) * .5; s.fill(s.line([(x, y - 4 * k), (x - side * 6 * k, y - 4 * k)], 1), hexc('2c3a58')); s.glowfill(s.disc(x - side * 6 * k, y - 1 * k, 2.4 * k), hexc('ffd070'), 1.2); s.lamps.append((x - side * 6 * k, y, 26 * k, hexc('ffd070'), .55))
    # 장대와 이불
    for y, xa, xb, k, q in ((25, 122, 288, .62, 5), (17, 86, 324, .82, 6), (6, 40, 370, 1.1, 6)):
        s.fill(s.line([(xa, y), (xb, y + 1)], max(1, int(1.6 * k))), hexc('c8a868')); w_ = (xb - xa) / q; r = rnd(int(y) + 944)
        for i in range(q):
            if (i + int(y)) % 3 == 2: continue
            x0 = xa + i * w_ + 3; x1 = x0 + w_ * .72; hh = 15 * k * r.uniform(.8, 1.15); c_ = ['2c4a86', '2a9a96', 'e8c060', 'f0e8d8', 'b84a4a'][int(r.integers(5))]; q_ = s.poly([(x0, y), (x1, y), (x1 + 1, y + hh), (x0 + 1, y + hh * 1.04)]); s.fill(q_, hexc(c_)); s.fill(q_ & ((s.X.astype(int) + s.Y.astype(int)) % 5 == 0), hexc('ffffff'), .35); s.fill(q_ & (s.Y > y + hh - 2), hexc(c_) * .72)
    # 멀리 아이를 안는 사람, 돌사자, 찜통, 마작
    s.lamps.append((206, 64, 40, hexc('ffe0a0'), .5)); fig(s, 203, 68, 1.35, coat='c86a5a', hair='2a2020'); fig(s, 207, 68, .9, coat='f0c850', hair='1c1a20'); s.fill(s.rect(198.6, 63.6, 201, 66), hexc('b8905a'))
    s.fill(s.rect(300, 82, 326, 92), hexc('a8a498')); s.fill(s.disc(313, 74, 8.4) | s.rect(306, 74, 322, 84), hexc('c4c0b2')); s.fill(s.disc(308, 66, 2.6) | s.disc(318, 66, 2.6), hexc('a8a498')); s.fill(s.rect(308, 71, 310, 73) | s.rect(315, 71, 317, 73), hexc('3a3a40')); s.fill(s.rect(308, 76, 318, 81), hexc('4a3a3a')); eye(s, 313, 78.4, 2.2, mount=False)
    s.fill(s.rect(344, 82, 394, 100), hexc('6a4a38')); s.fill(s.rect(342, 80, 396, 83), hexc('8a6448'))
    for i, x in enumerate((354, 370, 386)):
        for j in range(3 - i % 2): s.fill(s.rect(x - 8, 75 - j * 6, x + 8, 80 - j * 6), hexc('d8b070')); s.fill(s.rect(x - 8, 78 - j * 6, x + 8, 80 - j * 6), hexc('a87c48'))
        steam_(s, x, 62 + (i % 2) * 6, 6, .5)
    s.fill(s.poly([(34, 84), (92, 84), (98, 92), (28, 92)]), hexc('2a7a6e')); s.fill(s.poly([(28, 92), (98, 92), (97, 95), (29, 95)]), hexc('6a4a38')); r = rnd(945); [s.fill(s.rect(x, y, x + 3, y + 2), hexc('fbf8ec')) for x, y in ((r.uniform(36, 88), r.uniform(85, 90)) for _ in range(17))]
    for x, y, c_ in ((38, 86, '8a5a7a'), (64, 83, '4a7a8a'), (90, 86, 'a86a4a')): fig(s, x, y, 2.3, hair='e4e4e2', coat=c_)
    s.fill(s.poly([(34, 86), (92, 86), (98, 92), (28, 92)]), hexc('2a7a6e')); [s.fill(s.rect(x, y, x + 3, y + 1.8), hexc('fbf8ec')) for x, y in ((r.uniform(34, 90), r.uniform(87, 90.4)) for _ in range(15))]
    lin(s, 254, 99, 3.1, -1.0); s.fill(s.rect(258, 74, 278, 84), hexc('f8f2dc')); s.fill(s.rect(261, 77, 275, 78.4) | s.rect(263, 80, 273, 81.4), hexc('2a3450')); s.fill(s.line([(262, 88), (266, 84)], 2), hexc('24507a')); fig(s, 152, 100, 3.05, **TAE, sword=True); fig(s, 184, 101, 3.1, **HAN)
    for x, y in ((240, 97), (243, 99)): s.fill(s.disc(x, y, 1.8), hexc('f08a3a'))
    return s

@scene
def sh_meeting():
    """9층 회의실, 오후 네 시: 팔각형 탁자, 생수병, 벽의 바다 지도에 찍힌 주황 점 하나. 구석의 서기와 청동 잠금쇠 가방"""
    s = Scene('shy', 951); view(s, 40, 951, 92, 18, (330,), .5, 6); panes(s, [(20, 7, 146, 46), (264, 7, 390, 46)], 'bcb096', 0, 64, '3a4a6a', 4)
    s.fill(s.rect(0, 50, W, 66), hexc('34446a')); s.fill(s.rect(0, 49, W, 51), hexc('d8a840')); s.fill(s.rect(0, 66, W, H), hexc('4a5674')); s.fill(s.rect(0, 66, W, H) & (s.noise(5, 2, 2, seed=952) > .58), hexc('526080')); s.fill(s.rect(0, 0, W, 4), hexc('e0d6bc'))
    s.fill(s.rect(156, 5, 254, 47), hexc('2c3a58')); s.fill(s.rect(158, 7, 252, 45), hexc('0e2a4c'), lit=False); n = s.noise(26, 12, 3, seed=953); s.fill(s.rect(158, 7, 252, 45) & ((s.X < 176 + n * 14) | (s.X > 228 + n * 14)), hexc('1f6a78'), lit=False); [s.fill(s.rect(158, y, 252, y + 1), hexc('2a5a7c'), .6, lit=False) for y in range(12, 45, 7)]; [s.fill(s.rect(x, 7, x + 1, 45), hexc('2a5a7c'), .6, lit=False) for x in range(166, 252, 12)]
    for i in range(3): s.glowfill(np.abs(np.hypot(s.X - 208, s.Y - 26) - 4 - i * 4) < .6, hexc(TEAL), .8 - i * .2)
    s.glowfill(s.disc(208, 26, 2.2), hexc('ff9a4a'), 1.3); s.lamps.append((206, 30, 50, hexc(TEAL), .4)); eye(s, 205, 2.6, 1.8)
    for x, c_, h_ in ((132, '5a6a8a', '3a3a40'), (166, '3a4a5a', '26262e'), (244, '6a5a4a', '1c1a20'), (278, '4a5a6a', '8a8a90')): fig(s, x, 78, 2.5, coat=c_, hair=h_)
    fig(s, 205, 77, 3.0, **PENG7); s.fill(s.rect(212, 58, 215, 62), hexc('fbf8ec'))
    top = s.poly([(140, 68), (270, 68), (312, 76), (312, 84), (270, 92), (140, 92), (98, 84), (98, 76)]); s.fill(s.poly([(98, 80), (312, 80), (312, 88), (270, 97), (140, 97), (98, 88)]), hexc('4a2e28')); s.fill(top, hexc('8a5a44')); s.fill(top & (s.Y < 70), hexc('b07a5c')); s.fill(top & (s.noise(30, 2, 2, seed=954) > .58), hexc('9a684e'))
    s.fill(s.poly([(186, 76), (224, 76), (232, 82), (178, 82)]), hexc('f0e8d0')); s.fill(s.poly([(186, 76), (205, 76), (205, 82), (178, 82)]), hexc('e4dabc'))
    for x, y in ((130, 74), (160, 72), (190, 72), (232, 72), (260, 73), (288, 75), (146, 88), (264, 88)): s.fill(s.rect(x, y - 7, x + 3.4, y + 1), hexc('a4dce4')); s.fill(s.rect(x + .6, y - 9, x + 2.8, y - 7), hexc('3a8ad0')); s.fill(s.rect(x, y - 4, x + 3.4, y - 2), hexc('f4f8f8'))
    for x, y in ((118, 78), (156, 84), (250, 84), (282, 80)): s.fill(s.poly([(x, y), (x + 11, y), (x + 13, y + 3), (x - 1, y + 3)]), hexc('fbf6e6'))
    s.fill(s.rect(338, 76, 378, 79), hexc('9a6a4c')); fig(s, 358, 82, 2.4, **LU); s.fill(s.rect(338, 76, 378, 79), hexc('9a6a4c')); s.fill(s.rect(340, 79, 376, 94), hexc('6a4634')); s.fill(s.poly([(348, 73), (362, 73), (364, 76), (346, 76)]), hexc('fbf6e6')); s.fill(s.line([(362, 74), (367, 68)], 1), hexc('1a2440')); s.fill(s.rect(382, 84, 402, 97), hexc('3a2a2a')); s.fill(s.rect(382, 84, 402, 86), hexc('5a4038')); s.fill(s.rect(388, 81, 396, 84) & ~s.rect(389.6, 82.4, 394.4, 84), hexc('3a2a2a')); s.fill(s.rect(389, 87, 395, 92), hexc('c89a50')); s.fill(s.rect(390.4, 88.4, 393.6, 90.6), hexc('4a9a84'))
    fig(s, 170, 102, 3.2, **TAE); fig(s, 236, 102.4, 3.25, **HAN); s.indoor = True; return s

@scene
def sh_office_top():
    """총국 최상층, 저녁 일곱 시: 문 없는 문틀, 강과 탑이 한눈에. 국수 두 그릇, 왼손으로 먹는 사람"""
    s = Scene('shyd', 961); view(s, 50, 961, 268, 30, (108, 330), .62, 12, 90); s.fill(((s.X - 170) / 150) ** 2 + ((s.Y - 60) / 6) ** 2 < 1, hexc('ffcc78'), .22, lit=False); panes(s, [(56, 5, 338, 60)], '5a5264', 0, 68, '2a3150', 5)
    s.fill(s.rect(0, 66, W, H), s.vgrad([(66, hexc('6a5450')), (H, hexc('4a3c42'))])); [s.fill(s.line([(205 + i * 20, 66), (205 + i * 50, H)], 1), hexc('4a3a3c')) for i in range(-9, 10)]; s.fill(s.poly([(70, 68), (330, 68), (360, H), (30, H)]), hexc('24385e')); s.fill(s.poly([(76, 70), (324, 70), (350, H), (42, H)]) & ~s.poly([(80, 71.4), (320, 71.4), (344, H), (48, H)]), hexc('d8a840'))
    s.rgb += (s.poly([(60, 66), (180, 66), (120, H), (0, H)]) * .10)[..., None] * hexc('ffb860')
    s.fill(s.rect(8, 10, 40, 62), hexc('e8dcc0')); s.fill(s.rect(6, 8, 42, 11) | s.rect(6, 61, 42, 64), hexc('6a4634')); s.fill(s.line([(18, 18), (30, 24), (16, 34), (32, 42), (20, 54)], 3), hexc('1c2440')); s.fill(s.rect(27, 52, 32, 57), hexc('c8383a'))
    # 문 없는 문틀과 문지방
    s.fill(s.rect(352, 18, 398, 88), hexc('8a6a50')); s.fill(s.rect(356, 22, 394, 88), s.vgrad([(22, hexc('c89a5c')), (88, hexc('ffd890'))]) * .85, lit=False); s.fill(s.poly([(356, 22), (366, 28), (366, 82), (356, 88)]), hexc('a07848'), lit=False); s.fill(s.poly([(394, 22), (384, 28), (384, 82), (394, 88)]), hexc('8a6440'), lit=False); s.fill(s.rect(350, 86, 400, 91), hexc('d8a840')); s.fill(s.rect(350, 86, 400, 87.4), hexc('fff0b8')); s.lamps.append((374, 70, 70, hexc('ffd890'), .7))
    jin(s, 212, 82, 3.7); s.fill(s.line([(221, 62), (230, 66), (227, 58)], 3), hexc('20222c')); s.fill(s.disc(227, 57, 2), hexc('e0bc9c')); s.fill(s.line([(227, 57), (218, 66)], 1) | s.line([(229, 57), (220, 67)], 1), hexc('c8303a'))
    s.fill(s.rect(128, 70, 292, 74), hexc('b07a50')); s.fill(s.rect(128, 70, 292, 71), hexc('e8b070')); s.fill(s.rect(134, 74, 286, 94), hexc('74483a')); s.fill(s.rect(134, 82, 286, 83), hexc('4a2c28')); s.fill(s.rect(200, 76, 220, 81), hexc('5a3630'))
    for x in (160, 214):
        s.fill(s.poly([(x - 14, 69), (x + 14, 69), (x + 16, 71.4), (x - 16, 71.4)]), hexc('8aa0b8')); s.fill(s.poly([(x - 8, 62), (x + 8, 62), (x + 5, 69), (x - 5, 69)]), hexc('f4f0e4')); s.fill(s.rect(x - 8, 62, x + 8, 63.6), hexc('d8a850')); s.fill(s.rect(x - 7, 65, x + 7, 66), hexc('3a7ab0')); [s.fill(s.disc(x + a, 61.6, 1.3), hexc(c_)) for a, c_ in ((-4, 'f8e8b0'), (0, 'f0d488'), (3, '6ab05a'))]; steam_(s, x, 58, 6, .5)
    s.fill(s.line([(150, 68), (160, 60)], 1), hexc('c8303a')); s.fill(s.rect(240, 66, 268, 70), hexc('fbf6e6')); s.fill(s.rect(244, 67, 262, 68), hexc('c8303a'))
    fig(s, 146, 101, 3.3, **TAE); eye(s, 344, 12, 2.0); s.indoor = True; return s

@scene
def sh_corridor():
    """총국 복도, 밤 아홉 시: 혼자 환한 자판기, 율무차 두 잔, 비녀 꽂은 사람"""
    s = Scene('shyn', 971); view(s, 46, 971, 60, 18, (150,), .62, 8, 110); panes(s, [(12, 9, 72, 52), (86, 9, 146, 52), (160, 9, 220, 52)], '46587e', 0, 70, '1a2644', 2)
    s.fill(s.rect(0, 54, W, 57), hexc('5e7298')); s.fill(s.rect(0, 0, W, 5), hexc('182240')); s.fill(s.rect(0, 70, W, H), s.vgrad([(70, hexc('34446a')), (H, hexc('1e2a48'))])); s.fill(s.rect(0, 69, W, 71), hexc('16203c')); [s.fill(s.line([(300 + i * 22, 71), (300 + i * 46, H)], 1), hexc('283658')) for i in range(-13, 6)]
    for x, on in ((60, 0), (180, 1), (300, 0)): s.fill(s.rect(x - 16, 4, x + 16, 6.4), hexc('8a9ab8')); (s.glowfill(s.rect(x - 15, 4.6, x + 15, 6.4), hexc('fff0d0'), 1.0), s.lamps.append((x, 10, 90, hexc('ffe8c0'), .6))) if on else None
    for x0, b in ((292, 1), (344, 0)):  # 자판기
        s.fill(s.rect(x0, 16, x0 + 46, 90), hexc('24706e' if b else '26365c')); s.fill(s.rect(x0, 16, x0 + 3, 90), hexc('48a8a0' if b else '3a4c78')); s.fill(s.rect(x0 + 5, 20, x0 + 34, 62), hexc('dffaf4' if b else '2c3e66') * (.95 if b else 1), lit=not b); r = rnd(972)
        for j in range(4):
            y = 21 + j * 10; s.fill(s.rect(x0 + 5, y + 8.6, x0 + 34, y + 9.6), hexc('7ab8b0' if b else '1c2a4a'), lit=not b)
            for i in range(5): c_ = ['e8584a', 'f0b840', '3a8ad0', '6ab07a', '8a5a3a'][int(r.integers(5))]; s.fill(s.rect(x0 + 7 + i * 5.6, y + 1.6, x0 + 10.6 + i * 5.6, y + 8.6), hexc(c_) * (1 if b else .5), lit=not b); s.fill(s.rect(x0 + 7 + i * 5.6, y + 3.6, x0 + 10.6 + i * 5.6, y + 5), hexc('ffffff') * (1 if b else .4), lit=not b)
        s.fill(s.rect(x0 + 37, 26, x0 + 43, 44), hexc('10203c')); (s.glowfill(s.rect(x0 + 38, 27, x0 + 42, 31), hexc(GOLD), 1.0)) if b else None; s.fill(s.rect(x0 + 8, 68, x0 + 32, 80), hexc('0e1830')); s.fill(s.rect(x0 + 2, 88, x0 + 44, 92), hexc('101a34'))
    s.fill(s.rect(311, 71, 317, 79), hexc('fbf6e6')); s.fill(s.rect(311, 73, 317, 74.4), hexc('d8a840')); wisp(s, 314, 70, 8, .8); s.lamps += [(306, 46, 110, hexc('b8fff0'), 1.0), (300, 92, 60, hexc('b8fff0'), .5)]; s.rgb += (s.poly([(292, 92), (338, 92), (330, H), (262, H)]) * .16)[..., None] * hexc('b8fff0')
    su(s, 268, 97, 3.4); s.fill(s.rect(271, 77, 277, 84), hexc('fbf6e6')); s.fill(s.rect(271, 79, 277, 80.4), hexc('d8a840')); wisp(s, 274, 76, 10, .8); s.fill(s.rect(269, 80, 272, 83) | s.rect(276, 80, 279, 83), hexc('e6c6ac')); fig(s, 226, 98, 3.3, **TAE, sword=True)
    s.fill(s.rect(92, 78, 142, 82), hexc('5a3a4a')); s.fill(s.rect(92, 76, 142, 79), hexc('7a5064')); s.fill(s.rect(96, 82, 98, 92) | s.rect(136, 82, 138, 92), hexc('16203c')); eye(s, 252, 9, 2.3); s.indoor = True; return s

@scene
def sh_teahouse():
    """값없는 집, 밤: 벽 한 면의 찻잎 통 수천 개, 난로 앞에 쪼그려 부채질하는 노인, 곧게 오르는 김 한 줄"""
    s = Scene('teah', 981); s.fill(np.ones((H, W), bool), hexc('5a4032')); r = rnd(981)
    for j in range(8):
        y = 3 + j * 8; s.fill(s.rect(0, y + 6.8, 318, y + 8), hexc('2c1e1a'))
        for i in range(40):
            x = 1 + i * 8 + (j % 2) * .0; c_ = ['8a5a3c', '7a4c34', '96684a', '6a4430', '3f6a66', '8a7240'][int(r.choice(6, p=[.28, .24, .2, .16, .06, .06]))]; s.fill(s.rect(x, y, x + 6.6, y + 6.6), hexc(c_)); s.fill(s.rect(x, y, x + 6.6, y + 1), hexc(c_) * 1.3); s.fill(s.rect(x + 1.6, y + 2.4, x + 5, y + 4.8), hexc('f0dca8' if r.random() < .9 else TEAL)); s.fill(s.rect(x + 2.4, y + 3.2, x + 4.2, y + 3.9), hexc('5a3a2a'))
    s.fill(s.rect(0, 67, W, H), s.vgrad([(67, hexc('5e4234')), (H, hexc('3c2a24'))])); [s.fill(s.rect(0, y, W, y + 1), hexc('3a2822')) for y in (72, 79, 88)]; s.fill(s.rect(0, 66, 318, 68), hexc('1e1412'))
    s.fill(s.line([(262, 4), (246, 74)], 2) | s.line([(276, 4), (264, 74)], 2), hexc('c89a60')); [s.fill(s.line([(261 - i * 2, 10 + i * 9), (275 - i * 1.6, 10 + i * 9)], 1), hexc('e0b878')) for i in range(7)]
    # 문: 바깥 골목의 밤, 나무패, 인사하고 나가는 학생
    s.fill(s.rect(318, 0, W, 90), hexc('6e4e3a')); s.fill(s.rect(332, 16, 398, 88), hexc('2a1c18')); s.fill(s.rect(336, 20, 394, 88), s.vgrad([(20, hexc('0c1a3c')), (88, hexc('24507a'))]), lit=False); s.fill(s.rect(336, 40, 352, 88) | s.rect(380, 34, 394, 88), hexc('142448'), lit=False); s.glowfill(s.rect(341, 48, 346, 54) | s.rect(385, 44, 389, 50), hexc('ffd890'), .7); s.glowfill(s.disc(366, 30, 2), hexc(TEAL), 1.0)
    s.fill(s.rect(330, 86, 400, 90), hexc('8a6448')); s.fill(s.rect(348, 5, 382, 15), hexc('a87850')); s.fill(s.rect(348, 5, 382, 6.4), hexc('d8a878')); s.fill(s.rect(353, 8.4, 358, 12) | s.rect(362.6, 8.4, 367.6, 12) | s.rect(372, 8.4, 377, 12), hexc('2a1814')); s.fill(s.line([(352, 2), (352, 5)], 1) | s.line([(378, 2), (378, 5)], 1), hexc('d8c8a0'))
    fig(s, 366, 86, 2.3, coat='3a5a9a', hair='1c1a20'); s.fill(s.rect(361, 70, 371, 79), hexc('d85a4a')); s.fill(s.rect(362.6, 72, 369.4, 74), hexc('f0a090'))
    # 난로와 노인
    s.fill(s.poly([(214, 92), (210, 76), (240, 76), (236, 92)]), hexc('a8563c')); s.fill(s.poly([(214, 92), (210, 76), (216, 76), (219, 92)]), hexc('c87a5a')); s.fill(s.rect(208, 74, 242, 77), hexc('8a4630')); s.glowfill(s.rect(218, 82, 232, 89), hexc('ff8a3a'), 1.3); s.glowfill(s.rect(220, 85, 230, 89), hexc('ffd070'), 1.0); s.fill(s.poly([(214, 74), (217, 64), (233, 64), (236, 74)]), hexc('4a4a54')); s.fill(s.rect(218, 62, 232, 64.4), hexc('6a6a76')); s.fill(s.disc(225, 61, 1.6), hexc('c8a050')); s.fill(s.line([(236, 70), (242, 66)], 2), hexc('4a4a54')); s.fill(np.abs(np.hypot((s.X - 225) / 1.5, s.Y - 63) - 9) < .8, hexc('8a8a96')) if False else None; steam_(s, 243, 62, 5, .5); s.lamps += [(225, 84, 90, hexc('ff9a50'), 1.0), (120, 34, 150, hexc('ffc878'), .7), (300, 30, 70, hexc('ffc878'), .45)]
    x, y = 264, 95; s.fill(s.poly([(x - 9, y), (x - 8, y - 9), (x - 4, y - 16), (x + 4, y - 16), (x + 9, y - 8), (x + 10, y)]), hexc('8e9298')); s.fill(s.poly([(x + 2, y), (x + 3, y - 16), (x + 4, y - 16), (x + 9, y - 8), (x + 10, y)]), hexc('6c7078')); s.fill(s.rect(x - 9, y - 1.4, x - 3, y + 1) | s.rect(x + 2, y - 1.4, x + 8, y + 1), hexc('2a2a30')); s.fill(s.disc(x - 2, y - 20.4, 4.6), hexc('dcb894')); s.fill((s.disc(x - 2, y - 21.6, 5) & (s.Y < y - 21)) | s.rect(x + .4, y - 23, x + 3.4, y - 17), hexc('dcdcd6')); s.fill(s.poly([(x - 6, y - 18), (x - 1, y - 18), (x - 4, y - 13)]), hexc('ecece6')); s.fill(s.line([(x - 4, y - 13), (x - 13, y - 12)], 3), hexc('8e9298')); s.fill(s.poly([(x - 13, y - 12), (x - 24, y - 18), (x - 25, y - 10), (x - 21, y - 6)]), hexc('e0c080')); s.fill(s.line([(x - 13, y - 12), (x - 24, y - 12)], 1), hexc('a8803c')); s.fill(s.rect(x - 5, y - 21, x - 3.4, y - 20), hexc('2a2020'))
    # 찻상과 손님
    s.fill(s.rect(96, 80, 190, 84), hexc('9a6844')); s.fill(s.rect(96, 80, 190, 81), hexc('d09a68')); s.fill(s.rect(102, 84, 106, 97) | s.rect(180, 84, 184, 97), hexc('5a3828')); s.fill(s.rect(138, 74, 148, 80), hexc('f4f0e4')); s.fill(s.rect(136, 79, 150, 80.4), hexc('5aa098')); s.fill(s.rect(139, 74, 147, 75.4), hexc('c8803a'))
    for i in range(32): s.fill(s.rect(142.6, 73 - i, 143.8, 74 - i), hexc('ffffff'), .85 * (1 - i / 34), lit=False)
    s.fill(s.poly([(160, 72), (178, 72), (180, 80), (158, 80)]), hexc('3a6a64')); s.fill(s.rect(165, 69, 173, 72), hexc('4a8078')); s.fill(s.line([(180, 74), (185, 71)], 2), hexc('3a6a64')); s.fill(s.poly([(112, 78), (126, 77), (127, 80), (111, 80)]), hexc('f0e4c4')); s.fill(s.line([(124, 78), (130, 70)], 1), hexc('2a1a18'))
    s.fill(s.rect(60, 84, 84, 87), hexc('7a4c34')); s.fill(s.rect(63, 87, 66, 99) | s.rect(78, 87, 81, 99), hexc('4a2e22')); fig(s, 76, 96, 3.4, **HAN); s.indoor = True; return s

def hotel_bund(theme):
    """강가의 오래된 호텔: 초록 지붕, 시계탑, 굽은 강과 탑. 아침이면 노인 백 명이 같은 박자로 팔을 든다"""
    s = Scene('shy', 991); night, dusk = theme == 'shyn', theme == 'shyd'; view(s, 52, 991, 268, 32, (340, 178), .72, 20, 150 if theme != 'shy' else 0); r = rnd(992)
    bx = 214; s.fill(s.poly([(bx, 62), (bx + 46, 62), (bx + 42, 67), (bx + 5, 67)]), hexc('f0ece0')); s.fill(s.rect(bx + 6, 57, bx + 38, 62), hexc('dcd6c8')); s.fill(s.rect(bx + 10, 53, bx + 32, 57), hexc('f0ece0')); (s.glowfill if night or dusk else s.fill)(s.rect(bx + 6, 59, bx + 38, 60.4) & (s.X.astype(int) % 3 < 2), hexc('ffe0a0' if night or dusk else '4a6a80')); s.fill(s.rect(bx + 26, 49, bx + 30, 53), hexc('c8383a')); s.fill(s.rect(bx + 4, 67, bx + 44, 68), hexc('ffffff'), .6, lit=False)
    wn = lambda m, k=.6: (s.glowfill(m, s.C('win'), k) if theme != 'shy' else s.fill(m, hexc('4a5a70')))
    def block(x0, x1, top, col, ny, nx):
        s.fill(s.rect(x0, top, x1, 80), hexc(col)); s.fill(s.rect(x1 - (x1 - x0) * .2, top, x1, 80), hexc(col) * .8); s.fill(s.rect(x0 - 1, top - 2, x1 + 1, top + 1), hexc(col) * 1.12); [s.fill(s.rect(x0, top + 9 + j * 14, x1, top + 10 + j * 14), hexc(col) * .84) for j in range(4)]
        for j in range(ny):
            for i in range(nx): x = x0 + 3 + i * (x1 - x0 - 5) / nx; y = top + 3 + j * 7; wn(s.rect(x, y, x + 2.4, y + 4.4), .7) if y < 72 and (theme == 'shy' or r.random() < .75) else None
    block(110, 140, 34, 'b8a888', 6, 5); block(140, 172, 44, 'a89a82', 5, 6); block(64, 110, 26, 'c4b494', 7, 8); block(0, 52, 30, 'b0a07e', 7, 8)
    s.fill(s.poly([(4, 30), (48, 30), (27, -6)]), hexc('3f8a74')); s.fill(s.poly([(27, 30), (48, 30), (27, -6)]), hexc('2c6a5a')); [s.fill(s.line([(27, -6), (4 + i * 8.8, 30)], 1), hexc('6ab49c'), .7) for i in range(6)]
    s.fill(s.rect(76, 10, 98, 28), hexc('d0c0a0')); s.fill(s.rect(92, 10, 98, 28), hexc('a89a80')); s.fill(s.rect(80, 3, 94, 10), hexc('c0b090')); s.fill(s.poly([(82, 3), (92, 3), (87, -4)]), hexc('8a7a60')); s.fill(s.disc(86, 18, 5.4), hexc('4a3a30')); (s.glowfill if theme != 'shy' else s.fill)(s.disc(86, 18, 4.4), hexc('fff4d0')); s.fill(s.line([(86, 18), (86, 15)], 1) | s.line([(86, 18), (89, 19)] if theme == 'shy' else [(86, 18), (83, 20)], 1), hexc('2a2020'), lit=False)
    for x, y in ((56, 40), (112, 30), (142, 41), (20, 27)): eye(s, x, y, 2.1)
    # 강변 산책길
    s.fill(s.poly([(0, 80), (176, 76), (W, 72), (W, H), (0, H)]), hexc('a89c84')); s.fill(s.poly([(0, 80), (176, 76), (W, 72), (W, 74.4), (176, 78.4), (0, 82.4)]), hexc('d4c8a8')); [s.fill(s.line([(205 + i * 24, 76), (205 + i * 52, H)], 1), hexc('8e836e'), .7) for i in range(-9, 10)]; [s.fill(s.line([(0, y + 2), (W, y - 3)], 1), hexc('8e836e'), .6) for y in (86, 94)]
    for x in range(180, 410, 16): s.fill(s.rect(x, 68 - (x - 180) * .012, x + 1.6, 77 - (x - 180) * .02), hexc('4a5a78'))
    s.fill(s.line([(178, 69), (W, 66)], 1) | s.line([(178, 73), (W, 70)], 1), hexc('4a5a78'))
    for x in (156, 248, 340):
        s.fill(s.rect(x, 50, x + 1.6, 82), hexc('2c3a58')); s.fill(s.line([(x - 5, 52), (x + 7, 52)], 1), hexc('2c3a58')); eye(s, x + .8, 47.6, 1.9)
        for a in (-5, 7): (s.glowfill(s.disc(x + a, 54, 2), hexc('ffe0a0'), 1.2), s.lamps.append((x + a, 56, 44, s.C('lamp'), .6))) if theme != 'shy' else s.fill(s.disc(x + a, 54, 2), hexc('f8f4e4'))
    if theme == 'shy':   # 태극권
        for j, (y, k, n0) in enumerate(((86, 1.7, 15), (92, 2.0, 13), (99, 2.35, 11))):
            for i in range(n0):
                x = 196 + (i + (j % 2) * .5) * 205 / n0; fig(s, x, y - (x - 200) * .008, k, hair='e8e8e4' if (i + j) % 3 else 'b8b8b8', coat=['f4f2ea', 'dfe4ea', 'f0e4cc'][(i + j) % 3], legs='e8e4d8' if i % 2 else '3a4460', arm='out'); s.fill(s.line([(x - 1.4 * k, y - 6.2 * k), (x - 3.2 * k, y - 7.4 * k)], 1), hexc('e4e4e0'))
    else:
        for i in range(17): fig(s, 184 + i * 13.4 + r.uniform(-4, 4), 84 + (i % 4) * 5 + r.uniform(-1, 1), 1.7 + (i % 4) * .2, hair=['1c1a20', '3a2a22', 'c8c8c8'][int(r.integers(3))], coat=['6a5a8a', 'a85a4a', '3a6a8a', 'c8a050', '4a7a6a'][int(r.integers(5))], arm=[None, 'out', 'up'][int(r.integers(3))])
        for x, y, c_ in ((214, 16, TEAL), (318, 24, 'ff8a5a'), (150, 8, GOLD)): s.glowfill(s.poly([(x - 4, y), (x, y - 4), (x + 4, y), (x, y + 5)]), hexc(c_), .9); [s.glowfill(s.disc(x + 2 * np.sin(q), y + 7 + q * 3, .9), hexc(c_), .6) for q in range(4)]
    for x, y, k, c_ in ((40, 96, 2.3, '8a5a4a'), (74, 92, 2.1, '4a6a8a'), (112, 97, 2.4, 'c8b070')): fig(s, x, y, k, coat=c_, hair='1c1a20')
    drone(s, 128, 14, 1.1, 1); return s

@scene
def sh_hotel(): return hotel_bund('shy')
@scene
def sh_hotel_dusk(): SWAP['shy'] = 'shyd'; return hotel_bund('shyd')
@scene
def sh_hotel_night(): SWAP['shy'] = 'shyn'; return hotel_bund('shyn')

kit.TH.update({
 # 강 밑의 시장: 머리 위의 물에서 내려오는 청록빛 + 좌판의 금빛 등
 'shmk': dict(sky=[(0, '061a34'), (90, '0c2a44')], glow=(205, 20, '4ae0d0', .12), moon=None, stars=0, cloud=('0c1836', '2a4a72'), haze='1a4058', amb=.84, ambc=(.96, 1.0, 1.05),
              lamp='ffc858', win='ffdc90', sea=('082038', '16506a', '7af0e0'), b1='26385e', b2='1b2a4c', b3='0e1830', ground='3a3e52', wall='3a4a6e', wall2='2a3856', floor='34384c', ceil='0a2038', trim='d8a840'),
 # 새벽: 남색이 걷히고 복숭아빛
 'shdw': dict(sky=[(0, '34487a'), (26, '7a7ca4'), (46, 'd8a49a'), (62, 'f8cc98'), (90, 'ffe8b8')], glow=(262, 58, 'ffdca0', .45), moon=None, stars=3, cloud=('6a6a94', 'f8c8a0'), haze='c09a94', amb=.88, ambc=(1.03, .96, .94),
              lamp='ffd890', win='ffe4a0', sea=('3a4a72', 'a08c98', 'ffe0b0'), b1='7a7490', b2='565a7e', b3='2e3a5e', ground='807482', wall='b0a090', wall2='8a7e7c', floor='7a6c70', ceil='3a4060', trim='d8a840'),
})
BRZ, BRZ2, PAT = 'a8783c', '6e4c28', '4a9a84'   # 청동, 그늘, 푸른 녹

def lantern(s, x, y, r=3.2, col='ff9a3a', k=1.0, lamp=34):
    s.fill(s.line([(x, y - r * 2.4), (x, y - r)], 1), hexc('2a2430')); s.glowfill(((s.X - x) / (r * 1.15)) ** 2 + ((s.Y - y) / r) ** 2 < 1, hexc(col), .9 * k); s.fill(s.rect(x - r * .5, y - r - .8, x + r * .5, y - r + .4) | s.rect(x - r * .5, y + r - .4, x + r * .5, y + r + .8), hexc('d8a840')); s.fill(s.line([(x, y + r + 1), (x, y + r + 3)], 1), hexc('d84a3a'))
    if lamp: s.lamps.append((x, y + 3, lamp, hexc('ffc070'), .55 * k))
def stampm(s, x, y, q, col):
    """네모 안에 획이 셋"""
    s.fill(s.rect(x - q, y - q, x + q, y + q) & ~s.rect(x - q + 1, y - q + 1, x + q - 1, y + q - 1), hexc(col)); [s.fill(s.rect(x - q + 2, y - q + 2 + j * max(1.6, (2 * q - 4) / 2.6), x + q - 2, y - q + 3 + j * max(1.6, (2 * q - 4) / 2.6)), hexc(col)) for j in range(3)]
def orangebox(s, x, y, k=1.0, n=7, seed=1):
    r = rnd(seed); s.fill(s.rect(x - 9 * k, y - 8 * k, x + 9 * k, y), hexc('a87c48')); [s.fill(s.rect(x - 9 * k, y - j * 3 * k, x + 9 * k, y - j * 3 * k + 1), hexc('7a5630')) for j in (1, 2)]
    for i in range(n): s.fill(s.disc(x - 7 * k + i * 14 * k / (n - 1), y - 9 * k - (i % 2) * 1.4 * k, 2.1 * k), hexc('f08a3a' if r.random() < .7 else 'f8a850'))
def drawers(s, x0, y0, x1, y1, w=8, h=6, seed=1, opened=.05, base='6a4a34'):
    r = rnd(seed); s.fill(s.rect(x0, y0, x1, y1), hexc('1e1614')); n = int((x1 - x0) / w); m = int((y1 - y0) / h)
    for j in range(m):
        for i in range(n):
            x, y = x0 + i * w, y0 + j * h; c = hexc(base) * r.uniform(.78, 1.18); o_ = r.random() < opened
            s.fill(s.rect(x + .4, y + .4, x + w - .8, y + h - .8), c * (1.25 if o_ else 1)); s.fill(s.rect(x + .4, y + .4, x + w - .8, y + 1.2), c * 1.35); s.fill(s.rect(x + w * .3, y + h * .38, x + w * .66, y + h * .72), hexc('e8d8a8') * (1.1 if o_ else .82))
            if o_: s.fill(s.rect(x + .4, y + h - 1.6, x + w - .8, y + h + 1), c * .5); s.fill(s.rect(x + 1.4, y - .8, x + w - 2, y + .8), hexc('f4ecd4'))
def underriver(s, y0=30, seed=1, ship=None):
    """천장으로 흐르는 강: 물결 무늬와 지나가는 배의 밑바닥"""
    s.fill(s.rect(0, 0, W, y0), s.vgrad([(0, hexc('0a2c4a')), (y0, hexc('1c6a7c'))]), lit=False); m = s.rect(0, 0, W, y0)
    s.fill(m & (s.noise(26, 3, 3, seed=seed) > .60), hexc('2f94a0'), .6, lit=False); s.glowfill(m & (np.abs(s.noise(34, 5, 2, seed=seed + 1) - .5) < .028), hexc('7af0e0'), .5)
    if ship: x, L_ = ship; s.fill(s.poly([(x - L_ / 2, -2), (x + L_ / 2, -2), (x + L_ * .42, 9), (x + L_ * .2, 13), (x - L_ * .3, 13), (x - L_ * .46, 7)]), hexc('0a1c34'), lit=False); s.fill(s.rect(x - L_ * .48, 6, x - L_ * .40, 15), hexc('0a1c34'), lit=False)
    s.glowfill(np.abs(s.Y - y0 - 1.2 * np.sin(s.X / 17.0 + seed)) < .9, hexc('a8fff0'), .7)
    for i in range(6): x = 30 + i * 72; s.rgb += (s.poly([(x, y0), (x + 16, y0), (x + 34, H), (x - 6, H)]) * .055)[..., None] * hexc('7af0e0')

@scene
def sh_pier():
    """십육포 부두 끝, 밤 열 시: 귤 상자 사이의 나룻배, 삿갓 쓴 원숭이 가면 사공, 물 위에 길게 누운 탑의 불빛"""
    s = Scene('shyn', 1101); s.sky(horizon=50, cloud_y=(8, 26)); city(s, 50, 34, 1101, 220, .4); pudong(s, 318, 50, .62, .25, 1102); tower(s, 214, 20, -4, 50); cloud_cap(s, 214, 18, 3, .95, 1103); water(s, 50, H, 1104, .5); streak(s, 214, 53, 9, 16, 'dfe6ff', .75); [streak(s, x, 53, 3, 9, c, .5) for x, c in ((318, 'ffb860'), (352, TEAL), (270, 'ffc070'), (132, 'ffc070'), (60, TEAL))]
    s.fill(s.poly([(0, 74), (196, 78), (188, H), (0, H)]), hexc('4a4a5e')); [s.fill(s.line([(0, y), (194, y + 2)], 1), hexc('2e3048'), .8) for y in (80, 86, 93)]; s.fill(s.poly([(0, 74), (196, 78), (196, 80), (0, 76)]), hexc('6e7088')); [s.fill(s.rect(x, 78, x + 5, H), hexc('2a2a3c')) for x in (186, 150)]
    for x, y, k in ((22, 84, 1.25), (44, 85, 1.2), (32, 74, 1.1), (112, 82, 1.0)): orangebox(s, x, y, k, seed=int(x))
    s.fill(s.rect(170, 48, 172, 80), hexc('2a3048')); s.glowfill(s.disc(171, 48, 2.8), hexc('ffd890'), 1.2); s.lamps += [(171, 56, 74, hexc('ffd080'), .8), (270, 86, 60, hexc('ffb060'), .6)]
    fig(s, 82, 97, 3.1, **HAN); fig(s, 136, 97, 3.0, **TAE, sword=True)
    s.fill(s.poly([(204, 84), (222, 92), (312, 92), (338, 80), (326, 99), (216, 99)]), hexc('6a4a38')); s.fill(s.poly([(204, 84), (222, 92), (312, 92), (338, 80), (336, 83), (313, 94), (221, 94), (205, 87)]), hexc('a87a50')); s.fill(s.rect(216, 98, 326, 99.4), hexc('1a2a48'))
    lin(s, 300, 92, 2.9, -1.0); mask_(s, 300, 92, 2.9, 'monkey'); s.fill(s.poly([(289, 70.5), (300, 61), (311, 70.5)]), hexc('d8b070')); s.fill(s.poly([(300, 61), (311, 70.5), (303, 70.5)]), hexc('a8804a')); s.fill(s.line([(292, 82), (272, 100)], 2), hexc('c89a60')); orangebox(s, 246, 92, .9, seed=9); lantern(s, 324, 72, 3.0, 'ffa850', 1, 40); s.fill(s.line([(324, 65), (330, 84)], 1), hexc('8a6448'))
    eye(s, 178, 44, 1.6); return s

def stall(s, x, y, w, kind, col, seed=1):
    """차양을 친 좌판"""
    r = rnd(seed); s.fill(s.rect(x, y - 30, x + 1.6, y) | s.rect(x + w - 1.6, y - 30, x + w, y), hexc('4a3a3a'))
    for i in range(int(w / 6)): s.fill(s.poly([(x - 2 + i * 6, y - 33), (x + 4 + i * 6, y - 33), (x + 4.6 + i * 6, y - 26), (x - 2.6 + i * 6, y - 26)]), hexc(col if i % 2 else 'e8dcc0'))
    s.fill(s.rect(x - 1, y - 12, x + w + 1, y - 9.6), hexc('b8905a')); s.fill(s.rect(x, y - 9.6, x + w, y), hexc('5a4038'))
    for i in range(int(w / 6.4)):
        a = x + 3 + i * 6.2; b = y - 12
        if kind == 'jar': s.fill(s.rect(a - 2, b - 6, a + 2, b), hexc('3a6a8a')); s.glowfill(s.line([(a - 1, b - 5), (a + .6, b - 3.4), (a - .6, b - 2.6), (a + 1, b - .8)], 1), hexc(['ffe890', '9af0ff'][i % 2]), 1.1); s.fill(s.rect(a - 1.2, b - 7.4, a + 1.2, b - 6), hexc('c89a60'))
        elif kind == 'box': s.fill(s.rect(a - 2.4, b - 4, a + 2.4, b), hexc(['c84a4a', 'd8a840', '5a7ab0'][i % 3])); s.fill(s.rect(a - 2.4, b - 4, a + 2.4, b - 3), hexc('fff0d0'))
        elif kind == 'shoe': s.fill(s.poly([(a - 2.6, b), (a - 2.6, b - 4), (a - .6, b - 4), (a + .4, b - 2), (a + 2.8, b - 1.6), (a + 2.8, b)]), hexc(['8a4a3a', '3a4a6a', 'c8b898'][i % 3]))
        elif kind == 'bun': s.fill(s.disc(a, b - 1.2, 2.3) & (s.Y < b), hexc('f8f0dc')); s.fill(s.rect(a - .4, b - 3.4, a + .6, b - 2.4), hexc('d8c8a0'))
        elif kind == 'fig': s.fill(s.rect(a - 1.2, b - 4.6, a + 1.4, b), hexc(['2c3a58', '23242e', '8a3a3a'][i % 3])); s.fill(s.disc(a, b - 6, 1.5), hexc('e8c8ac')); s.fill(s.rect(a - 1.4, b - 7.8, a + 1.5, b - 6.2), hexc(['1c1a20', 'f2f2f6', '1c1a20'][i % 3]), lit=False)
        elif kind == 'stick': s.fill(s.line([(a, b), (a + 1.4, b - 9)], 1), hexc('d8b078')); [s.fill(s.disc(a + .3 + j * .4, b - 3 - j * 2.2, 1.2), hexc('d83a3a')) for j in range(3)]

@scene
def sh_market():
    """강 밑의 시장: 물이 천장인 거리, 금빛 등불, 가면 쓴 천 명, 천둥이 든 유리병 좌판"""
    s = Scene('shmk', 1111); s.fill(np.ones((H, W), bool), s.vgrad([(0, hexc('123a52')), (60, hexc('2a4460')), (H, hexc('3a3e52'))])); underriver(s, 26, 1112, (250, 150))
    for i, (x, w, h) in enumerate(((0, 46, 30), (46, 40, 24), (86, 52, 28), (138, 34, 20), (242, 40, 22), (282, 52, 28), (334, 36, 24), (370, 42, 31))):
        s.fill(s.rect(x, 62 - h, x + w, 66), hexc(['34406a', '2c3860', '3c4a72'][i % 3])); s.fill(s.poly([(x - 2, 62 - h), (x + w + 2, 62 - h), (x + w - 3, 57 - h), (x + 3, 57 - h)]), hexc('1c2848')); [s.glowfill(s.rect(x + 4 + j * 9, 40, x + 9 + j * 9, 47), hexc('ffcf70'), .55) for j in range(int(w / 9) - 0) if (i + j) % 3]
    s.fill(s.poly([(0, 64), (W, 64), (W, H), (0, H)]), hexc('4a4a5e')); [s.fill(s.line([(205 + i * 14, 64), (205 + i * 40, H)], 1), hexc('34364c'), .8) for i in range(-9, 10)]; [s.fill(s.rect(0, y, W, y + 1), hexc('34364c'), .7) for y in (68, 74, 83, 94)]
    r = rnd(1113); KN = ['fox', 'frog', 'baby', 'old', 'dragon', 'rabbit', 'pig', 'monkey']; CC = ['4a5a8a', '8a4a4a', '5a7a6a', '7a5a8a', 'a87a4a', '3a4a5a']
    for i in range(26): x = 128 + i * 6.2 + r.uniform(-2, 2); y = 68 + r.uniform(0, 4); fig(s, x, y, 1.15, coat=CC[i % 6]); mask_(s, x, y, 1.15, KN[int(r.integers(8))])
    for i in range(13): x = 118 + i * 14.6 + r.uniform(-3, 3); y = 77 + r.uniform(0, 3); fig(s, x, y, 1.7, coat=CC[(i * 5) % 6]); mask_(s, x, y, 1.7, KN[(i * 3 + 1) % 8])
    stall(s, 8, 92, 62, 'jar', 'c84a4a', 1); stall(s, 80, 86, 44, 'box', '2a9a96', 2); stall(s, 292, 86, 46, 'shoe', 'd8a840', 3); stall(s, 344, 92, 60, 'bun', '3a6ab0', 4)
    for x, y, r_ in ((36, 40, 3.6), (76, 36, 3), (118, 40, 2.8), (158, 38, 2.4), (206, 36, 2.4), (252, 38, 2.4), (292, 40, 2.8), (338, 36, 3), (380, 41, 3.6)): lantern(s, x, y, r_, ['ff9a3a', 'ffb850'][int(x) % 2], 1, 44)
    fig(s, 40, 96, 2.4, coat='7a5a4a'); mask_(s, 40, 96, 2.4, 'old'); s.fill(s.rect(28, 88, 52, 97), hexc('5a4038')); steam_(s, 372, 76, 6, .5)
    fig(s, 262, 99, 2.6, coat='4a7a5a'); mask_(s, 262, 99, 2.6, 'frog'); pig(s, 176, 100, 3.0); rabbit(s, 214, 100, 3.05); return s

@scene
def sh_market_stairs():
    """계단참: 귤 좌판 하나, 원숭이 가면, 아래층으로 내려가는 쇠 계단과 여우 도장이 찍힌 문"""
    s = Scene('shmk', 1121); s.fill(np.ones((H, W), bool), hexc('34446a')); underriver(s, 12, 1122)
    for y in range(16, 74, 8): s.fill(s.rect(0, y, W, y + 1), hexc('26345a')); [s.fill(s.rect(x + (y // 8 % 2) * 12, y, x + 1 + (y // 8 % 2) * 12, y + 8), hexc('26345a')) for x in range(0, W, 24)]
    s.fill(s.rect(0, 74, W, H), hexc('4e4e62')); s.fill(s.rect(0, 73, W, 75), hexc('6e7088')); [s.fill(s.rect(0, y, W, y + 1), hexc('3a3c52')) for y in (81, 90)]
    # 아래로 내려가는 계단
    s.fill(s.poly([(276, 75), (400, 75), (390, H), (262, H)]), hexc('0e1428')); [s.fill(s.poly([(275 - i * 2.2, 76 + i * 5), (400 - i * 2, 76 + i * 5), (399 - i * 2, 79 + i * 5), (274 - i * 2.2, 79 + i * 5)]), hexc('6a6c86') * (1 - i * .14)) for i in range(5)]
    s.fill(s.line([(272, 58), (260, 92)], 2) | s.line([(402, 58), (396, 92)], 2) | s.line([(272, 58), (402, 58)], 2), hexc(BRZ)); s.fill(s.rect(300, 18, 374, 56), hexc('1a2038')); s.fill(s.rect(304, 22, 370, 56), hexc(BRZ2)); s.fill(s.rect(304, 22, 336, 56), hexc(BRZ) * .9); s.fill(s.rect(336, 22, 337.4, 56), hexc('1a2038')); stampm(s, 337, 38, 8, 'e8c060'); s.fill(s.rect(304, 22, 370, 24), hexc('d8a860')); r = rnd(1123); [s.fill(s.disc(r.uniform(306, 368), r.uniform(25, 55), r.uniform(.8, 2)), hexc(PAT), .7) for _ in range(16)]
    lantern(s, 292, 34, 3.6, 'ff9a3a', 1, 60); lantern(s, 384, 34, 3.6, 'ff9a3a', 1, 60)
    # 귤 좌판
    s.fill(s.rect(96, 26, 98, 88) | s.rect(196, 26, 198, 88), hexc('5a4038')); [s.fill(s.poly([(90 + i * 11.4, 20), (101.4 + i * 11.4, 20), (102.6 + i * 11.4, 32), (89 + i * 11.4, 32)]), hexc('f08a3a' if i % 2 else 'fff0d4')) for i in range(10)]; lin(s, 148, 90, 3.0); mask_(s, 148, 90, 3.0, 'monkey')
    s.fill(s.rect(92, 74, 202, 78), hexc('b8905a')); s.fill(s.rect(94, 78, 200, 94), hexc('6a4a38')); r = rnd(1124)
    for j in range(3):
        for i in range(9 - j): [s.fill(s.disc(x0 + i * 5 + j * 2.5, 72 - j * 4.2, 2.6), hexc(['f08a3a', 'f8a850', 'e87a2a'][int(r.integers(3))])) for x0 in (98, 160)]
    s.fill(s.rect(126, 82, 170, 91), hexc('fff4dc')); num(s, '1', 146, 84, 1.1, 'c83a2a'); lantern(s, 112, 44, 3.2, 'ffb850', 1, 50); lantern(s, 184, 44, 3.2, 'ffb850', 1, 50)
    pig(s, 226, 98, 3.05); rabbit(s, 44, 98, 3.1); return s

@scene
def sh_store():
    """강 밑의 밑, 창고: 구름 도장이 찍힌 나무 상자 스물둘. 물방울이 떨어지고 손전등 하나"""
    s = Scene('shmk', 1131); s.t = dict(s.t, amb=.6); s.fill(np.ones((H, W), bool), hexc('2c3a5c')); s.fill(s.rect(0, 0, W, 8), hexc('16203c')); [s.fill(s.rect(x, 0, x + 7, 74), hexc('223052')) for x in range(18, W, 62)]; [s.fill(s.rect(x, 0, x + 2, 74), hexc('3c4c74')) for x in range(18, W, 62)]
    s.fill(s.rect(0, 72, W, H), hexc('3a4058')); [s.fill(s.rect(0, y, W, y + 1), hexc('2a3048')) for y in (76, 83, 92)]; r = rnd(1132); [s.fill((((s.X - x) / 22) ** 2 + ((s.Y - y) / 2.2) ** 2) < 1, hexc('4a8a9a'), .55, lit=False) for x, y in ((70, 96), (250, 90), (366, 97))]
    def crate(x, y, w=26, h=17):
        s.fill(s.rect(x, y - h, x + w, y), hexc('9a7448')); s.fill(s.rect(x + w * .82, y - h, x + w, y), hexc('6e5030')); [s.fill(s.rect(x, y - h + j * h / 3, x + w, y - h + j * h / 3 + 1), hexc('5e4428')) for j in (1, 2)]; s.fill(s.rect(x, y - h, x + w, y - h + 1.6), hexc('c89a60')); s.fill(s.rect(x + 1, y - h, x + 3, y) | s.rect(x + w - 5, y - h, x + w - 3, y), hexc('7a5a36'))
        cx, cy = x + w * .46, y - h * .5; s.fill(s.disc(cx - 3.4, cy + .8, 2.4) | s.disc(cx, cy - .8, 3.2) | s.disc(cx + 3.6, cy + .8, 2.4) | s.rect(cx - 5, cy + 1, cx + 5, cy + 3), hexc('3a5a9a'))
    for row, (y, xs) in enumerate(((56, (150, 178, 206, 234)), (74, (122, 150, 178, 206, 234, 262)), (39, (178, 206)), (90, (290, 318, 346, 374)), (73, (304, 332, 360)), (56, (318, 346)), (90, (4,)))): [crate(x, y) for x in xs]
    s.glowfill(s.rect(362, 12, 392, 15), hexc(TEAL), .8); s.lamps += [(376, 26, 70, hexc('5af0e0'), .5), (190, 60, 130, hexc('ffe0a0'), .85)]; s.rgb += (s.poly([(88, 78), (150, 30), (270, 30), (270, 82), (150, 84)]) * .13)[..., None] * hexc('ffe8b0')
    pig(s, 78, 98, 3.1); s.fill(s.line([(82, 80), (89, 78)], 2), hexc('2a2a34')); s.glowfill(s.disc(90, 78, 1.8), hexc('fff4c8'), 1.3); rabbit(s, 48, 97, 3.1); return s

@scene
def sh_scale():
    """두 번째 문: 문 대신 서 있는 청동 저울. 두 접시가 사람 하나씩을 기다린다"""
    s = Scene('shmk', 1141); s.t = dict(s.t, amb=.7); s.fill(np.ones((H, W), bool), hexc('2a385c')); [s.fill(s.rect(0, y, W, y + 1), hexc('1e2a4a')) for y in range(6, 76, 10)]; s.fill(s.rect(0, 76, W, H), hexc('3c425a')); s.fill(s.rect(0, 75, W, 77), hexc('5a6078'))
    s.fill(s.rect(158, 6, 252, 76), hexc('141a30')); s.fill(s.rect(162, 10, 248, 76), hexc(BRZ2)); s.fill(s.rect(162, 10, 205, 76), hexc(BRZ) * .82); s.fill(s.rect(204.4, 10, 205.8, 76), hexc('141a30')); [s.fill(s.disc(x, y, 1.4), hexc('e8c060')) for x in (166, 200, 210, 244) for y in range(14, 76, 9)]; stampm(s, 205, 24, 9, 'f0c860')
    s.fill(s.rect(202, 16, 208, 92), hexc('c8904a')); s.fill(s.rect(206, 16, 208, 92), hexc('7a5228')); s.fill(s.poly([(186, 96), (192, 88), (218, 88), (224, 96)]), hexc('a8783c')); s.fill(s.disc(205, 15, 5), hexc('e8b860'))
    s.fill(s.line([(92, 30), (318, 22)], 4), hexc('d8a050')); s.fill(s.line([(92, 32), (318, 24)], 1), hexc('7a5228'))
    for x, y0, y1 in ((94, 30, 72), (316, 22, 64)):
        [s.fill(s.line([(x, y0), (x + a, y1)], 1), hexc('e8c880')) for a in (-26, 0, 26)]; s.fill(((s.X - x) / 30) ** 2 + ((s.Y - y1) / 9) ** 2 < 1, hexc('b07c3c')); s.fill((((s.X - x) / 30) ** 2 + ((s.Y - y1) / 9) ** 2 < 1) & (s.Y < y1), hexc('2a385c') * .0 + hexc('5e3f20')); s.fill(((s.X - x) / 30) ** 2 + ((s.Y - y1) / 2.6) ** 2 < 1, hexc('e0b060'))
    r = rnd(1142); [s.fill(s.disc(r.uniform(164, 246), r.uniform(34, 74), r.uniform(1, 2.6)), hexc(PAT), .7) for _ in range(20)]; s.lamps += [(205, 30, 130, hexc('ffc870'), .7), (94, 60, 60, hexc('ffd890'), .4), (316, 54, 60, hexc('ffd890'), .4)]
    lantern(s, 140, 26, 3.4, 'ff9a3a', 1, 46); lantern(s, 270, 24, 3.4, 'ff9a3a', 1, 46); pig(s, 138, 99, 3.05); rabbit(s, 268, 99, 3.1); return s

def vaultroom(s, seed, opened):
    s.t = dict(s.t, amb=.78, ambc=(1.02, .98, .96)); s.fill(np.ones((H, W), bool), hexc('2a2430')); drawers(s, 0, 0, 132, 76, 9, 6.2, seed, opened); drawers(s, 278, 0, W, 76, 9, 6.2, seed + 1, opened); drawers(s, 132, 0, 278, 62, 7, 5, seed + 2, opened, '5a4030')
    s.fill(s.rect(0, 74, W, H), hexc('4a4654')); s.fill(s.poly([(132, 60), (278, 60), (320, 76), (90, 76)]), hexc('433f4e')); [s.fill(s.line([(205 + i * 20, 62), (205 + i * 48, H)], 1), hexc('2e2a3a'), .8) for i in range(-7, 8)]; [s.fill(s.rect(0, y, W, y + 1), hexc('2e2a3a'), .8) for y in (68, 76, 86, 97)]; s.fill(s.rect(130, 0, 133, 62) | s.rect(277, 0, 280, 62), hexc('c89040'))

@scene
def sh_vault():
    """장부의 방: 서랍 구천 개, 한가운데 앉은 청동 문지기, 그 뒤 유리장 속의 장부"""
    s = Scene('shmk', 1151); vaultroom(s, 1151, .06)
    s.fill(s.rect(182, 34, 228, 62), hexc('4a3020')); s.glowfill(s.rect(186, 26, 224, 46), hexc('ffe8a8') * .8, .5); s.fill(s.rect(186, 26, 224, 46) & ~s.rect(188, 28, 222, 45), hexc('d8a840')); s.fill(s.poly([(192, 42), (205, 39), (218, 42), (218, 36), (205, 34), (192, 36)]), hexc('fff8e0')); s.lamps += [(205, 40, 110, hexc('ffd890'), .9), (60, 20, 80, hexc('ffb860'), .4), (350, 20, 80, hexc('ffb860'), .4)]
    # 앉은 문지기
    x, y = 205, 96; B = lambda m, k=1.0: s.fill(m, hexc(BRZ) * k)
    B(s.rect(x - 24, y - 12, x + 24, y), .8); B(s.poly([(x - 19, y - 12), (x - 15, y - 36), (x + 15, y - 36), (x + 19, y - 12)])); B(s.poly([(x + 6, y - 12), (x + 7, y - 36), (x + 15, y - 36), (x + 19, y - 12)]), .72); B(s.poly([(x - 26, y - 6), (x - 24, y - 32), (x - 15, y - 36), (x - 17, y - 8)]), .9); B(s.poly([(x + 26, y - 6), (x + 24, y - 32), (x + 15, y - 36), (x + 17, y - 8)]), .66); B(s.rect(x - 9, y - 54, x + 9, y - 37), 1.1); stampm(s, x, y - 45.5, 7, 'ffdc80'); [s.fill(s.rect(x - 11 + j * 8, y - 30 + i * 6, x - 5 + j * 8, y - 26 + i * 6), hexc('6e4c28')) for i in range(3) for j in range(3)]
    r = rnd(1152); [s.fill(s.disc(x + r.uniform(-22, 22), y - r.uniform(2, 34), r.uniform(.8, 2.4)), hexc(PAT), .8) for _ in range(24)]; B(s.rect(x + 28, y - 30, x + 33, y), 1.0); B(s.rect(x + 22, y - 6, x + 39, y), .8); s.fill(s.rect(x + 22, y - 2, x + 39, y), hexc('c83a2a'))
    lantern(s, 146, 16, 3.2, 'ff9a3a', 1, 46); lantern(s, 264, 16, 3.2, 'ff9a3a', 1, 46); pig(s, 122, 99, 3.05); rabbit(s, 292, 99, 3.1); return s

@scene
def sh_ledger():
    """갚음 칸이 없는 장부: 유리장이 열리고 두루마리처럼 긴 장부가 탁자에 펼쳐진다"""
    s = Scene('shmk', 1161); vaultroom(s, 1161, .22)
    s.fill(s.poly([(96, 70), (314, 70), (336, 86), (74, 86)]), hexc('7a5238')); s.fill(s.poly([(74, 86), (336, 86), (334, 91), (76, 91)]), hexc('4e3424')); s.fill(s.rect(86, 91, 92, H) | s.rect(318, 91, 324, H), hexc('4e3424'))
    s.fill(s.poly([(104, 72), (306, 72), (322, 84), (88, 84)]), hexc('f8eed0')); [s.fill(s.line([(104 + i * 16.8, 72), (88 + i * 19.5, 84)], 1), hexc('c8a868')) for i in range(1, 12)]; r = rnd(1162)
    for i in range(12): [s.fill(s.rect(100 + i * 18.2 + r.uniform(0, 2) - (y - 72) * .3 * (1 - i / 6), y, 108 + i * 18.2 - (y - 72) * .3 * (1 - i / 6), y + 1), hexc('3a2a2a')) for y in (74, 76.6, 79.2, 81.6)]
    s.fill(s.disc(304, 76, 3.4) | s.disc(310, 78, 3.4), hexc('e0cc9c')); stampm(s, 262, 78, 4, 'c83a2a'); s.lamps += [(205, 74, 150, hexc('ffe0a0'), 1.0)]; lantern(s, 205, 40, 5, 'ffc060', 1.1, 110)
    s.fill(s.rect(170, 30, 171, 62) | s.rect(240, 30, 241, 62), hexc('d8a840')); [s.fill(s.poly([(x, 60), (x + 6, 58), (x + 5, 62)]), hexc('b8e8e8'), .8, lit=False) for x in (176, 190, 218, 230)]
    pig(s, 150, 100, 3.05); rabbit(s, 254, 100, 3.1); return s

@scene
def sh_chase():
    """강변도로, 새벽 두 시: 드론 삼백 대가 하늘에 커다란 눈을 그린다. 세 사람이 뛴다"""
    s = Scene('shyn', 1171); s.sky(horizon=60, cloud_y=(6, 20)); city(s, 60, 44, 1171, 160, .4); pudong(s, 40, 60, .7, .3, 1172); tower(s, 92, 18, -4, 60); cloud_cap(s, 92, 16, 3, .9, 1173); river(s, 60, 68, .5)
    s.fill(s.rect(0, 67, W, H), hexc('3a4058')); s.fill(s.rect(0, 66, W, 68.4), hexc('6a7290')); [s.fill(s.rect(x, 60, x + 1.4, 67), hexc('56608a')) for x in range(4, W, 13)]; s.fill(s.rect(0, 59.4, W, 60.8), hexc('6a7290')); [s.fill(s.rect(x, 90, x + 22, 91.6), hexc('e8d890')) for x in range(6, W, 46)]
    # 별자리 눈
    cx, cy = 262, 26; r = rnd(1174); pts = []
    for i in range(78): t = i / 78 * 2 * np.pi; pts.append((cx + 74 * np.cos(t), cy + 20 * np.sin(t) * (1 - .25 * np.cos(t) ** 2)))
    for i in range(40): t = i / 40 * 2 * np.pi; pts.append((cx - 8 + 15 * np.cos(t), cy + 1 + 14 * np.sin(t)))
    for i in range(26): a, b = r.uniform(0, 2 * np.pi), r.uniform(0, 6); pts.append((cx - 8 + b * np.cos(a), cy + 1 + b * np.sin(a)))
    for i, (x, y) in enumerate(pts): s.fill(s.rect(x - 1.6, y - .8, x + 1.8, y), hexc('56688a'), .9, lit=False); s.glowfill(s.rect(x - .6, y, x + .7, y + 1.3), hexc('ff5a4a' if i >= 118 else TEAL), 1.0)
    for x0, xa, xb in ((210, 118, 150), (246, 178, 214), (300, 316, 350)): s.rgb += (s.poly([(x0, 46), (x0 + 3, 46), (xb, H), (xa, H)]) * .20)[..., None] * hexc('d8fff8'); s.fill((((s.X - (xa + xb) / 2) / ((xb - xa) * .62)) ** 2 + ((s.Y - 96) / 4) ** 2) < 1, hexc('c8f0ec'), .35, lit=False)
    for x, y, k in ((60, 30, 1.1), (150, 20, .9), (372, 44, 1.2), (330, 62, 1.0)): drone(s, x, y, k, -1)
    for x, y, col in ((196, 96, TAE), (236, 95, HAN)): fig(s, x, y, 3.0, **col, **({'sword': True} if col is TAE else {})); s.fill(s.line([(x - 2, y - 3), (x + 7, y + 1)], 2), hexc('17181f'))
    lin(s, 160, 97, 3.0, -1.0); [s.fill(s.disc(x, y, 1.9), hexc('f08a3a')) for x, y in ((276, 86), (296, 78), (316, 88))]; return s

@scene
def sh_tunnel():
    """강변 아래 배수로: 둥근 벽돌 굴, 발목까지 오는 물, 저 끝의 푸른 새벽. 비녀 꽂은 사람 하나가 등을 돌리고 섰다"""
    s = Scene('shyn', 1181); s.t = dict(s.t, amb=.6); s.fill(np.ones((H, W), bool), hexc('141d36')); cx, cy = 262, 52
    for i, (rx, ry, c) in enumerate(((330, 108, '223056'), (240, 82, '2c3c66'), (170, 60, '364a78'), (112, 42, '40588a'), (68, 27, '4c6a9e'), (38, 16, '7aa0c8'))): m = ((s.X - cx) / rx) ** 2 + ((s.Y - cy) / ry) ** 2 < 1; s.fill(m, hexc(c)); s.fill(m & (((s.X - cx) / (rx - 3)) ** 2 + ((s.Y - cy) / (ry - 1.6)) ** 2 > 1), hexc('121a30'))
    ang = np.arctan2(s.Y - cy, s.X - cx); s.fill((np.abs((ang * 11) % 1 - .5) < .03) & (((s.X - cx) / 40) ** 2 + ((s.Y - cy) / 17) ** 2 > 1), hexc('1a2442'), .7)
    s.glowfill(((s.X - cx) / 25) ** 2 + ((s.Y - cy) / 11) ** 2 < 1, hexc('c8e4f4'), .8); s.fill((((s.X - cx) / 25) ** 2 + ((s.Y - cy) / 11) ** 2 < 1) & (s.Y > cy + 3), hexc('f0c8a0'), lit=False)
    s.fill(s.poly([(cx - 26, 64), (cx + 26, 64), (W + 40, H), (0, H)]), hexc('2a5a72')); s.fill(s.poly([(cx - 10, 64), (cx + 10, 64), (cx + 60, H), (cx - 70, H)]) & (s.noise(12, 1, 2, seed=1182) > .5), hexc('c8e4f4'), .5, lit=False); s.lamps += [(cx, cy, 130, hexc('b8d8f0'), .9)]
    s.fill(s.line([(0, 14), (180, 40)], 3), hexc('4a5878')); eye(s, 128, 36, 2.6); s.fill(s.rect(121, 40, 135, 44), hexc('b85a7a'))
    su(s, 300, 82, 2.4); fig(s, 150, 99, 3.05, **TAE, sword=True); fig(s, 192, 99, 3.1, **HAN); lin(s, 106, 98, 3.0); [s.fill((((s.X - x) / 9) ** 2 + ((s.Y - 99) / 1.4) ** 2 < 1) & (s.Y > 98.6), hexc('8ac0d0'), .7, lit=False) for x in (106, 150, 192)]; return s

@scene
def sh_bund_dawn():
    """와이탄의 새벽: 해 뜨기 전의 강, 팔을 든 노인들, 성젠바오 수레에서 오르는 김"""
    s = Scene('shdw', 1191); view(s, 50, 1191, 236, 28, (330, 128), .7, 22); s.fill(s.poly([(0, 74), (W, 71), (W, H), (0, H)]), hexc('9a8c8c')); s.fill(s.poly([(0, 74), (W, 71), (W, 73.4), (0, 76.4)]), hexc('d8c4b0')); [s.fill(s.line([(205 + i * 24, 73), (205 + i * 52, H)], 1), hexc('7e7076'), .6) for i in range(-9, 10)]
    for x in range(4, W, 15): s.fill(s.rect(x, 63.6, x + 1.5, 73), hexc('4a5a78'))
    s.fill(s.rect(0, 63, W, 64.4) | s.rect(0, 67.4, W, 68.4), hexc('4a5a78'))
    for j, (y, k, n0) in enumerate(((82, 1.55, 14), (89, 1.85, 12))):
        for i in range(n0): x = 158 + (i + (j % 2) * .5) * 250 / n0; fig(s, x, y, k, hair='e8e8e4' if (i + j) % 3 else 'b0b0b4', coat=['f0ece4', 'd8e4ec', 'e8c8c0', 'c8d8c8'][(i + j) % 4], arm='up'); s.fill(s.line([(x - 1.4 * k, y - 6.4 * k), (x - 2.6 * k, y - 9.4 * k)], 1), hexc('e0dcd4'))
    s.fill(s.rect(18, 76, 84, 92), hexc('b84a3a')); s.fill(s.rect(18, 76, 84, 78.4), hexc('e8c060')); s.fill(s.rect(12, 44, 14, 90) | s.rect(88, 44, 90, 90), hexc('5a4038')); [s.fill(s.poly([(8 + i * 9.6, 38), (17.6 + i * 9.6, 38), (18.4 + i * 9.6, 48), (7.4 + i * 9.6, 48)]), hexc('d8483a' if i % 2 else 'fff0d8')) for i in range(9)]
    s.fill(s.disc(28, 95, 5) | s.disc(74, 95, 5), hexc('2c2a34')); s.fill(((s.X - 40) / 15) ** 2 + ((s.Y - 75) / 3.4) ** 2 < 1, hexc('2c2a34')); [s.fill(s.disc(29 + i * 4.4, 73.6, 2.2), hexc('fff4dc')) for i in range(6)]; steam_(s, 34, 60, 8, .6); steam_(s, 46, 56, 8, .5); fig(s, 68, 77, 2.3, coat='f4f0e4', hair='3a3032'); s.fill(s.rect(18, 76, 84, 82), hexc('b84a3a'))
    s.lamps += [(50, 66, 60, hexc('ffd890'), .5)]; fig(s, 112, 98, 3.05, **TAE, sword=True); fig(s, 142, 98, 3.1, **HAN); eye(s, 100, 40, 2); s.fill(s.rect(99.4, 42, 100.8, 78), hexc('2c3a58')); return s

@scene
def sh_plane():
    """관리국 관용기: 둥근 창 밖의 구름, 접이식 탁자 위의 장부 사본, 만두 상자"""
    s = Scene('shy', 1201); s.fill(np.ones((H, W), bool), hexc('d8d4cc')); s.fill(s.rect(0, 0, W, 10), hexc('b0aca8')); s.fill(s.rect(0, 9, W, 11), hexc('8a8890')); s.fill(s.rect(0, 58, W, H), hexc('6a7088')); s.fill(s.rect(0, 57, W, 59), hexc('d8a840')); s.fill(s.rect(0, 84, W, H), hexc('46506e'))
    for i in range(7):
        x = 32 + i * 58; m = ((s.X - x) / 15) ** 4 + ((s.Y - 33) / 17) ** 4 < 1; s.fill(((s.X - x) / 18) ** 4 + ((s.Y - 33) / 20) ** 4 < 1, hexc('a8a4a4')); s.fill(m, s.vgrad([(16, hexc('6a9ac8')), (36, hexc('b8d4e4')), (50, hexc('f8ecd0'))]), lit=False); s.fill(m & (s.noise(20, 5, 3, seed=1202 + i) * 1.0 + (s.Y - 33) / 40 > .72), hexc('ffffff'), .95, lit=False)
        s.rgb += (s.poly([(x - 14, 52), (x + 14, 52), (x + 2, H), (x - 40, H)]) * .07)[..., None] * hexc('fff0c8')
    def seat(x, d): s.fill(s.poly([(x, 92), (x, 50), (x + d * 12, 48), (x + d * 15, 78), (x + d * 34, 78), (x + d * 34, 92)]), hexc('34446a')); s.fill(s.poly([(x + d * 12, 48), (x + d * 15, 78), (x + d * 34, 78), (x + d * 34, 81), (x + d * 12, 81), (x + d * 9, 49)]), hexc('4a5e8c')); s.fill(s.rect(min(x, x + d * 12), 48, max(x, x + d * 12), 54), hexc('e8e4d8'))
    seat(118, 1); seat(292, -1); seat(20, 1); seat(394, -1)
    fig(s, 140, 92, 3.0, **TAE); fig(s, 270, 92, 3.05, **HAN); s.fill(s.rect(158, 72, 252, 75.6), hexc('f0ece0')); s.fill(s.rect(158, 75.6, 252, 77.4), hexc('a8a4a0')); s.fill(s.rect(202, 77, 208, 94), hexc('8a8890'))
    s.fill(s.poly([(172, 72), (204, 72), (200, 67), (176, 67)]), hexc('fff8e0')); [s.fill(s.rect(178, y, 199, y + .9), hexc('4a3a3a')) for y in (68.2, 70)]; stampm(s, 194, 69.6, 0, 'c83a2a'); s.fill(s.rect(216, 62, 240, 72), hexc('d8b070')); s.fill(s.rect(216, 62, 240, 64), hexc('f0d8a0')); s.fill(s.rect(225, 62, 231, 72), hexc('c84a3a')); steam_(s, 222, 56, 4, .4)
    s.lamps += [(205, 40, 200, hexc('fff4d8'), .4)]; return s

# ---------------------------------------------------------------- 일상 지도의 장소들 (혼자 가는 곳이라 두 사람을 그리지 않는다)
@scene
def sh_masks():
    """성황묘 뒤 가면 골목: 벽에 걸린 얼굴 사백 개, 돋보기 쓴 노인의 작업대"""
    s = Scene('teah', 1211); s.fill(np.ones((H, W), bool), hexc('6a4a38')); [s.fill(s.rect(0, y, W, y + 1), hexc('4a3226')) for y in range(4, 72, 13)]; r = rnd(1212); KN = ['fox', 'frog', 'baby', 'old', 'dragon', 'rabbit', 'pig', 'monkey']
    for j in range(5):
        for i in range(33): x = 8 + i * 12.6 + (j % 2) * 5; y = 24 + j * 13; mask_(s, x, y, 1.75, KN[int(r.integers(8))])
    s.fill(s.rect(0, 72, W, H), hexc('5a4032')); s.fill(s.rect(0, 71, W, 73), hexc('2c1e1a')); [s.fill(s.rect(0, y, W, y + 1), hexc('42302a')) for y in (79, 89)]
    s.fill(s.rect(330, 6, 404, 88), hexc('2a1c18')); s.fill(s.rect(335, 10, 399, 88), s.vgrad([(10, hexc('dfc794')), (88, hexc('b8a078'))]), lit=False); s.fill(s.rect(335, 40, 352, 88), hexc('a89068'), lit=False); [s.fill(s.rect(x, 10, x + 7, 34 + (i % 2) * 4), hexc('2a4a7a' if i % 2 else '34588e'), .95) for i, x in enumerate(range(336, 398, 8))]
    fig(s, 206, 90, 2.9, hair='e8e4dc', coat='7a6a5a'); s.fill(s.disc(203.6, 66.4, 1.8) | s.disc(208.6, 66.4, 1.8), hexc('d8f0f0'), lit=False); s.fill(s.poly([(150, 80), (262, 80), (268, 86), (144, 86)]), hexc('9a6e48')); s.fill(s.rect(146, 86, 266, 100), hexc('6a4632')); mask_(s, 206, 100.5, 2.6, 'rabbit')
    [s.fill(s.rect(158 + i * 7, 74, 162 + i * 7, 80), hexc(c)) for i, c in enumerate(('d83a3a', 'f0c050', '2a9a96', 'f4f0e4'))]; [s.fill(s.line([(238 + i * 4, 80), (240 + i * 4, 69 + i)], 1), hexc('d8b078')) for i in range(4)]; lantern(s, 206, 22, 5, 'ffc060', 1.1, 120); s.lamps += [(366, 60, 90, hexc('fff0c0'), .5)]; return s

@scene
def sh_pier_day():
    """십육포 나루, 한낮: 자전거와 배추 자루를 싣는 나룻배, 노란 크레인"""
    s = Scene('shy', 1221); view(s, 48, 1221, 246, 26, (356, 180), .66, 6); water(s, 54, H, 1222, .4); s.fill(s.poly([(0, 72), (150, 76), (142, H), (0, H)]), hexc('9a9080')); s.fill(s.poly([(0, 72), (150, 76), (150, 78.4), (0, 74.4)]), hexc('c8bca0')); [s.fill(s.rect(x, 78, x + 5, H), hexc('5a5450')) for x in (120, 142)]
    s.fill(s.rect(20, 10, 25, 74) | s.rect(44, 10, 49, 74), hexc('d8a030')); [s.fill(s.line([(22, 14 + i * 12), (47, 26 + i * 12)], 1), hexc('b88020')) for i in range(5)]; s.fill(s.poly([(6, 12), (110, 6), (110, 10), (6, 17)]), hexc('e8b840')); s.fill(s.rect(100, 9, 101, 40), hexc('4a4a54')); s.fill(s.rect(90, 40, 112, 50), hexc('2a6a9a')); [s.fill(s.rect(x, 40, x + 1, 50), hexc('1e4e76')) for x in range(93, 112, 4)]
    [s.fill(s.rect(x, y, x + 24, y + 11), hexc(c)) for x, y, c in ((60, 62, 'b84a3a'), (86, 64, '2a8a82'), (62, 51, '3a5a9a'))]
    s.fill(s.poly([(168, 78), (186, 88), (350, 88), (378, 74), (362, 98), (182, 98)]), hexc('7a5238')); s.fill(s.poly([(168, 78), (186, 88), (350, 88), (378, 74), (376, 78), (351, 91), (185, 91), (169, 82)]), hexc('b88a5a')); s.fill(s.rect(182, 97, 362, 99), hexc('4a6470'))
    def bike(x, y, c): [s.fill((np.abs(np.hypot(s.X - a, s.Y - y + 4) - 4) < .8), hexc('2c2a34')) for a in (x - 6, x + 6)]; s.fill(s.line([(x - 6, y - 4), (x - 1, y - 10), (x + 6, y - 4), (x, y - 4), (x - 1, y - 10), (x + 5, y - 11)], 1), hexc(c))
    [bike(x, 88, c) for x, c in ((204, 'c84a3a'), (226, '2a8a82'), (246, 'd8a030'))]; [s.fill(s.disc(x, y, 3.8), hexc(c)) for x, y, c in ((270, 84, '8ab060'), (277, 85, 'a8c878'), (273, 79, '9abc6c'))]
    crowd(s, [(214, 87, 2.0), (236, 87, 2.1), (290, 87, 2.1), (302, 87, 2.0), (314, 87, 2.2), (328, 86, 2.0)], seed=1223); fig(s, 360, 82, 2.6, hair='f0f0ea', coat='5a6a7a'); s.fill(s.poly([(352, 63), (360, 56), (368, 63)]), hexc('d8b070')); s.fill(s.line([(364, 72), (392, 98)], 2), hexc('c89a60')); eye(s, 132, 66, 2); s.fill(s.rect(131.4, 68, 132.8, 78), hexc('2c3a58')); return s

@scene
def sh_park():
    """인민공원: 비도 안 오는데 펼쳐진 우산 이백 개, 우산마다 붙은 종이"""
    s = Scene('shy', 1231); s.sky(horizon=46, cloud_y=(8, 24)); city(s, 46, 28, 1231, 0, .6); tower(s, 356, 13, -4, 46, ring=False); cloud_cap(s, 356, 12, 3, .9, 1232); r = rnd(1233)
    for i in range(24): x = i * 18 + r.uniform(-4, 4); s.fill(s.disc(x, 46 + r.uniform(-3, 3), r.uniform(8, 12)), hexc(['5a8a6a', '6a9a72', '4a7a60'][i % 3]))
    s.fill(s.rect(0, 52, W, H), hexc('b8a888')); s.fill(s.rect(0, 51, W, 54), hexc('8a9a6a')); UM = ['d84a4a', '2a8a9a', 'e8b840', '5a5a9a', 'e88aa0', '4a9a6a', 'f0ece0', '8a5a9a']
    def umb(x, y, k, c):
        m = (((s.X - x) / (9 * k)) ** 2 + ((s.Y - y) / (6.4 * k)) ** 2 < 1) & (s.Y < y); s.fill(m, hexc(c)); s.fill(m & (np.abs(((s.X - x) / (3 * k)) % 1 - .5) < .1), hexc(c) * .75); s.fill(m & (s.X > x + 4 * k), hexc(c) * .82); s.fill(s.rect(x - .5, y - 7.6 * k, x + .5, y - 6 * k), hexc('4a4038')); s.fill(s.rect(x - 2.6 * k, y - 4 * k, x + 2.6 * k, y - .6 * k), hexc('fffaf0')); [s.fill(s.rect(x - 1.8 * k, y - (3.2 - j * 1.1) * k, x + 1.8 * k, y - (2.7 - j * 1.1) * k), hexc('5a5a6a')) for j in range(3)]
    for j, (y, k, n) in enumerate(((60, .62, 30), (67, .8, 23), (76, 1.05, 17), (87, 1.4, 12))):
        for i in range(n):
            x = (i + .5 + (j % 2) * .4) * W / n + r.uniform(-2, 2); umb(x, y, k, UM[int(r.integers(8))])
            if i % 3 == 0: fig(s, x + 8 * k, y + 5 * k, 1.5 * k, hair='d8d4cc', coat=['8a5a6a', '4a6a7a', '7a6a4a'][i % 3])
    umb(196, 99, 1.8, 'f0a0b0'); [s.fill(s.disc(196 + a, 99 - b, 1.5), hexc('fff0d0')) for a, b in ((-11, 4), (-7, 8), (9, 6), (12, 2))]; fig(s, 220, 100, 2.7, hair='e8e4dc', coat='a85a7a'); eye(s, 292, 34, 2.4); s.fill(s.rect(291.4, 36, 292.8, 60), hexc('2c3a58')); return s

@scene
def sh_nightmarket():
    """야시장: 등불 줄, 꼬치 연기, 짝퉁 피규어 좌판, 유리알 밑에 쌓인 귤"""
    s = Scene('shyn', 1241); s.t = dict(s.t, amb=.82); s.sky(horizon=44, cloud_y=(6, 20)); city(s, 44, 26, 1241, 200, .4); tower(s, 300, 16, -4, 44, ring=False); cloud_cap(s, 300, 14, 3, .9, 1242); s.fill(s.rect(0, 44, W, H), hexc('3a4058')); [s.fill(s.rect(0, y, W, y + 1), hexc('2c3248')) for y in (70, 80, 92)]
    for x0, y0, x1, y1 in ((0, 14, 205, 24), (205, 24, 410, 12), (0, 30, 205, 36), (205, 36, 410, 28)):
        s.fill(s.line([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 + 5), (x1, y1)], 1), hexc('1c2440')); [lantern(s, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + 5 * (1 - (2 * t - 1) ** 2) + 5, 2.5, ['ff7a3a', 'ffb850', 'ff5a4a'][i % 3], .9, 26 if i % 2 else 0) for i, t in enumerate(np.linspace(.08, .92, 8))]
    r = rnd(1243); crowd(s, [(150 + i * 9 + r.uniform(-2, 2), 70 + r.uniform(0, 3), 1.4) for i in range(16)], seed=1244)
    stall(s, 12, 88, 74, 'fig', 'c84a4a', 1); stall(s, 100, 82, 50, 'stick', '2a9a96', 2); stall(s, 300, 88, 96, 'box', 'd8a840', 3)
    s.fill(s.rect(206, 74, 268, 78), hexc('5a5a66')); s.fill(s.rect(208, 78, 266, 90), hexc('3a3a46')); s.glowfill(s.rect(210, 75, 264, 77), hexc('ff7a3a'), 1.2); [s.fill(s.line([(212 + i * 6, 76), (214 + i * 6, 69)], 1) | s.rect(211.6 + i * 6, 70, 215 + i * 6, 74), hexc('a85a3a')) for i in range(9)]; [steam_(s, 216 + i * 9, 58 - (i % 3) * 5, 9, .5) for i in range(6)]; s.lamps.append((237, 74, 80, hexc('ff9a50'), .9)); fig(s, 276, 90, 2.6, coat='e8e4d8', hair='2a2020')
    s.fill(s.rect(180, 40, 181.6, 92), hexc('2c3a58')); eye(s, 181, 38, 3); [s.fill(s.disc(x, y, 2), hexc('f08a3a')) for x, y in ((175, 93), (180, 94), (185, 93), (178, 90), (183, 90), (180.5, 87))]
    for x, c in ((130, '7a5a8a'), (60, '5a7a6a'), (340, '8a4a4a'), (372, '4a5a8a')): fig(s, x, 99, 2.3, coat=c)
    return s

@scene
def sh_files():
    """시민 기록 열람실: 천장까지 닿는 서류 상자, 초록 갓 등, 자기 파일을 읽는 사람들"""
    s = Scene('shy', 1251); s.fill(np.ones((H, W), bool), hexc('b0a488')); r = rnd(1252)
    for j in range(8):
        y = 2 + j * 8; s.fill(s.rect(0, y + 7, W, y + 8), hexc('5a5048'))
        for i in range(50): x = i * 8.3; c = hexc(['c8b890', '8a9ab0', 'b0a480', '6a84a0', 'd8c8a0'][int(r.integers(5))]); s.fill(s.rect(x, y + 1, x + 7.2, y + 7), c); s.fill(s.rect(x + 2, y + 3, x + 5.2, y + 5), hexc('f8f4e4'))
    s.fill(s.rect(156, 4, 256, 60), hexc('5a6a80')); s.fill(s.rect(160, 8, 252, 58), s.vgrad([(8, hexc('d8c89c')), (58, hexc('f8ecc8'))]), lit=False); s.fill(s.rect(214, 8, 224, 58), hexc('fbfaf4'), lit=False); [s.fill(s.rect(x, 8, x + 1.4, 58), hexc('5a6a80')) for x in (182, 205, 229)]; s.fill(s.rect(160, 32, 252, 33.4), hexc('5a6a80'))
    s.fill(s.rect(0, 66, W, H), hexc('7a7468')); s.fill(s.rect(0, 65, W, 67), hexc('4a4640')); [s.fill(s.rect(0, y, W, y + 1), hexc('68625a')) for y in (74, 86)]
    for x0, x1, y in ((20, 130, 78), (280, 392, 78), (120, 292, 90)):
        for i in range(3): x = x0 + (i + .5) * (x1 - x0) / 3; fig(s, x, y + 2, 2.0 if y < 85 else 2.4, hair=['2a2a30', 'd8d4cc', '4a3a34'][(i + int(x0)) % 3], coat=['8a5a5a', '4a6a8a', '6a7a5a'][(i + int(y)) % 3])
        s.fill(s.rect(x0, y - 4, x1, y - 1), hexc('9a7048')); s.fill(s.rect(x0 + 2, y - 1, x1 - 2, y + 8), hexc('6a4a34'))
        for i in range(3): x = x0 + (i + .5) * (x1 - x0) / 3; s.fill(s.poly([(x - 7, y - 4), (x + 7, y - 4), (x + 5, y - 7), (x - 5, y - 7)]), hexc('fffaf0')); s.fill(s.poly([(x + 9, y - 13), (x + 18, y - 13), (x + 20, y - 9), (x + 7, y - 9)]), hexc('2a8a6a')); s.glowfill(s.rect(x + 8, y - 9, x + 19, y - 8.2), hexc('fff0b0'), .9); s.fill(s.rect(x + 13, y - 9, x + 14, y - 4), hexc('c8a040')); s.lamps.append((x + 13, y - 6, 30, hexc('fff0c0'), .4))
    eye(s, 205, 63, 2.4); num(s, '214', 190, 68, 1.0, 'c8483a'); return s

@scene
def sh_plaza():
    """탑 앞 광장: 하늘 끝까지 올라간 흰 벽, 65라는 숫자, 두 동강 나기 쉬운 화강암 탁자"""
    s = Scene('shy', 1261); s.sky(horizon=60, cloud_y=(8, 26)); city(s, 60, 38, 1261, 0, .5); pudong(s, 52, 60, .9, .3, 1262); pudong(s, 362, 60, .8, .3, 1263); tower(s, 214, 78, -4, 66, ring=False); cloud_cap(s, 214, 44, 3, .95, 1264)
    s.fill(s.rect(204, 40, 224, 66), hexc('2c3a58')); s.fill(s.rect(207, 43, 221, 66), hexc('0c1a38')); s.glowfill(s.rect(213.4, 43, 214.8, 66), hexc(TEAL), .9)
    s.fill(s.rect(258, 14, 322, 46), hexc('1c2848')); s.fill(s.rect(261, 17, 319, 43), hexc('0a1430'), lit=False); num(s, '65', 268, 19, 4.4, TEAL, 1.0); s.fill(s.rect(266, 46, 269, 66) | s.rect(311, 46, 314, 66), hexc('2c3a58'))
    s.fill(s.rect(0, 64, W, H), hexc('a89e8c')); s.fill(s.rect(0, 63, W, 65.4), hexc('d8ceb4')); [s.fill(s.line([(205 + i * 22, 65), (205 + i * 58, H)], 1), hexc('8e8474'), .8) for i in range(-10, 11)]; [s.fill(s.rect(0, y, W, y + 1), hexc('8e8474'), .7) for y in (69, 76, 86)]
    s.fill(s.rect(96, 80, 142, 85), hexc('c4c0b8')); s.fill(s.rect(96, 85, 142, 87), hexc('8a867e')); s.fill(s.rect(106, 87, 132, 98), hexc('a09c94'))
    for i in range(12): fig(s, 300 + i * 8.4, 74 + (i % 2) * 3, 1.7, coat='24386a')
    crowd(s, [(30, 82, 2.0), (46, 84, 2.1), (76, 78, 1.8), (170, 74, 1.6), (246, 73, 1.6)], seed=1265); drone(s, 150, 24, 1.3); drone(s, 340, 12, 1.0, -1); eye(s, 290, 11, 2.2); return s

@scene
def sh_clinic():
    """강변 시립병원 응급실: 문 두 개와 같은 의자, 파란 십자, 꼬치 가시를 든 사람"""
    s = Scene('shy', 1271); s.fill(np.ones((H, W), bool), hexc('dce4e0')); s.fill(s.rect(0, 0, W, 8), hexc('f4f8f4')); [s.glowfill(s.rect(x, 3, x + 34, 5.4), hexc('ffffff'), .8) for x in (30, 120, 210, 300)]; s.fill(s.rect(0, 46, W, 50), hexc('3a9a96')); s.fill(s.rect(0, 50, W, 72), hexc('c0d0cc')); s.fill(s.rect(0, 71, W, 73), hexc('7a8a8a')); s.fill(s.rect(0, 73, W, H), hexc('98a4a4')); [s.fill(s.rect(0, y, W, y + 1), hexc('828e90')) for y in (80, 90)]
    for x, c in ((66, '2a7a9a'), (300, 'c84a3a')):
        s.fill(s.rect(x, 18, x + 50, 74), hexc('8a9a9a')); s.fill(s.rect(x + 3, 21, x + 47, 74), hexc('eef4f0')); s.fill(s.rect(x + 24.4, 21, x + 25.8, 74), hexc('8a9a9a')); s.fill(s.rect(x + 9, 30, x + 20, 44) | s.rect(x + 30, 30, x + 41, 44), hexc('8ac0c8')); s.glowfill(s.rect(x, 10, x + 50, 17), hexc(c), .5); s.fill(s.rect(x + 23, 11, x + 27, 16) | s.rect(x + 20.6, 12.6, x + 29.4, 14.6), hexc('ffffff'), lit=False)
    s.fill(s.rect(134, 14, 274, 42), hexc('5a7a8a')); s.fill(s.rect(137, 17, 271, 40), s.vgrad([(17, hexc('d8c89c')), (40, hexc('f4e8c4'))]), lit=False); s.fill(s.rect(230, 17, 240, 40), hexc('fbfaf4'), lit=False); [s.fill(s.rect(x, 17, x + 1.4, 40), hexc('5a7a8a')) for x in (170, 204, 238)]
    for i in range(9): x = 126 + i * 18; s.fill(s.rect(x, 72, x + 14, 76), hexc('3a8ab0')); s.fill(s.rect(x, 60, x + 14, 70), hexc('4a9ac0')); s.fill(s.rect(x + 6, 76, x + 8, 86), hexc('6a7a80'))
    for x, c, h in ((133, 'a85a4a', '2a2a30'), (169, '5a7a5a', 'd8d4cc'), (205, 'c8904a', '1c1a20'), (259, '6a5a8a', '4a3a34')): fig(s, x, 84, 2.3, coat=c, hair=h)
    s.fill(s.line([(138, 68), (146, 72)], 3), hexc('fbfbf6')); s.fill(s.line([(262, 66), (270, 62)], 1), hexc('d8b078')); fig(s, 40, 94, 2.8, coat='f4f8f8', hair='2a2428', legs='c8d4d4'); s.fill(s.rect(36, 62.6, 44.4, 66), hexc('ffffff')); s.fill(s.rect(372, 70, 398, 74), hexc('f0f4f0')); s.fill(s.rect(374, 74, 376, 90) | s.rect(394, 74, 396, 90), hexc('8a9a9a')); s.fill(s.rect(392, 34, 393.4, 72), hexc('8a9a9a')); s.fill(s.rect(388, 36, 394, 46), hexc('d8f0f0')); eye(s, 286, 12, 2); return s

def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(S7); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); S7[n]().finish(os.path.join(out, n + '.png'), ncolors=128); print('ok', n)
if __name__ == '__main__': main()
