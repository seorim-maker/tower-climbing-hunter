# 본 게임 29챕터 장소 그림. 사용: python3 tools/pixel/scenes_main29.py <폴더> [이름 …]
# 색으로 묶는다: 늘 오후 4시인 꿀빛 볕 + 장밋빛 원고지 하늘. 왼쪽은 붉은 벽돌, 오른쪽은 하얀 회벽과 청록 바다. 저녁이 오면 남보라에 창불
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main28 import *
from scenes_main23 import cottage, washline, kroom
import kit
S29 = {}
def scene(f): S29[f.__name__] = f; return f
RL, BR, BR2, WH, SEA, HONEY = 'eea08c', 'c46448', 'a84c38', 'fdf8ec', '4c9ca4', 'ffd078'
for _k, _v in {
 'va': dict(sky=[(0, 'fdeccc'), (44, 'fff6e2'), (90, 'ffe2ac')], glow=(286, 22, 'fff4c8', .34), cloud=('fff4e0', 'ffffff'), haze='f8dcb4', amb=.95, ambc=(1.03, 1.0, .95), lamp='ffe0a0', win='fff0c0', sea=('4c9ca4', '88c8c4', 'fff0d0')),
 'vd': dict(sky=[(0, 'c87ca0'), (40, 'f8a088'), (70, 'ffcc80'), (90, 'ffe8b0')], glow=(286, 54, 'ffe0a0', .36), cloud=('d88c9c', 'ffc8a0'), haze='f0b090', amb=.90, ambc=(1.04, .96, .94), lamp='ffd890', win='ffe49c', sea=('5c7c98', 'c89c98', 'ffd8a0')),
 'vn': dict(sky=[(0, '2a2458'), (40, '50387c'), (70, '9c5c88'), (90, 'e89880')], glow=(286, 66, 'ffc088', .22), cloud=('3c3068', '7c5088'), haze='6c4878', amb=.80, ambc=(1.0, .96, 1.04), lamp='ffd890', win='ffe098', sea=('302c58', '6c5884', 'ffc890')),
}.items(): kit.TH[_k] = {**kit.TH['wd'], **_v}
VIL = [dict(hair='5a4438', coat='d8a04c', legs='5a4c44'), dict(hair='c8c0b8', coat='6c9cac', legs='4c5058'), dict(hair='2c2a30', coat='c86c5c', legs='3c3c4c'), dict(hair='a4603c', coat='7c9c6c', legs='544438'), dict(hair='e0d0a0', coat='e8dcc4', legs='6c5c54'), dict(hair='4c3428', coat='8c6c9c', legs='3c3444')]
POTM = dict(hair='4a4644', coat='f0e8d8', legs='4c5468'); OVEW = dict(hair='b88c6c', coat='e8b8a4', legs='7c5c50'); WASHW = dict(hair='d8d4d0', coat='7ca4b8', legs='6c5c54'); POSTM = dict(hair='6c5c50', coat='2f6a58', legs='2c3c38'); KIDW = dict(hair='3c2c28', coat='f0c04c', legs='4c6c8c')
# ---------------------------------------------------------------- 도구
def sky29(s, hz=50, seed=1, a=.62):
    s.sky(horizon=hz, cloud_y=(4, 34)); grid(s, hz, 17, a, RL if s.t['amb'] > .85 else 'd89cb0')
def sun29(s, x=286, y=24, r=9, held=False):
    s.fill(s.disc(x, y, r + 5), hexc('ffe8a8'), .4, lit=False); s.fill(s.disc(x, y, r), hexc('ffc850'), lit=False); s.fill(s.disc(x - 2, y - 2, r * .6), hexc('ffe48c'), .8, lit=False); s.lamps.append((x, y, 170, hexc('ffe4a4'), .32))
    if held: [line_(s, [(x + d * r, y - 3), (x + d * (r + 30), y + 30)], 1, '6a5a4c', .8, False) for d in (-1, 1)]
def dust29(s, n=60, seed=1, y1=H, a=.85, big=1.0):
    """지우개 가루: 돌돌 말린 부스러기"""
    r = rnd(seed)
    for _ in range(n): x, y, d, l = r.uniform(0, W), r.uniform(0, y1), r.choice([-1, 1]), r.uniform(2, 4.4) * big; c = r.choice(['8c847c', 'fffdf8', 'c8beb4']); s.fill(s.line([(x, y), (x + l * .5, y + d), (x + l, y)], 1), hexc(str(c)), a, lit=False)
def brick29(s, x0, y0, x1, y1, c=BR, seed=1):
    m = s.rect(x0, y0, x1, y1); s.fill(m, hexc(c)); row = np.floor(s.Y / 4); s.fill(m & (s.Y.astype(int) % 4 == 0), hexc(c) * .80); s.fill(m & (((s.X + (row % 2) * 4).astype(int)) % 8 == 0) & (s.Y.astype(int) % 4 != 0), hexc(c) * .84); s.fill(m & (s.noise(8, 4, 2, seed=seed) > .62), np.clip(hexc(c) * 1.14, 0, 1), .7)
def win29(s, x, y, w, h, on=True, frame='7a4a38', cross=True, c='ffe08c', k=.5):
    bar_(s, x - 1.4, y - 1.4, x + w + 1.4, y + h + 1.4, frame); (s.glowfill if on else s.fill)(s.rect(x, y, x + w, y + h), hexc(c if on else 'a8c0c8'), k if on else 1); cross and (bar_(s, x + w / 2 - .5, y, x + w / 2 + .6, y + h, frame), bar_(s, x, y + h / 2 - .4, x + w, y + h / 2 + .5, frame))
def bhouse(s, x, y, w, h, c=BR, on=False, seed=1, door=True, roof='flat', gate='4c7a64'):
    """붉은 벽돌집 (왼쪽 밑 x, y)"""
    brick29(s, x, y - h, x + w, y, c, seed)
    if roof == 'flat': bar_(s, x - 2, y - h - 3, x + w + 2, y - h + 1, 'd8c4a8'); [bar_(s, x + i, y - h - 9, x + i + 1, y - h - 3, '8c9ca4') for i in range(1, int(w), 7)]; bar_(s, x, y - h - 9.4, x + w, y - h - 8.4, 'a8b4b8')
    else: poly_(s, [(x - 4, y - h), (x + w + 4, y - h), (x + w - 3, y - h - 11), (x + 3, y - h - 11)], roof); s.fill(s.poly([(x - 4, y - h), (x + w + 4, y - h), (x + w - 3, y - h - 11), (x + 3, y - h - 11)]) & (s.X.astype(int) % 5 == 0), hexc(roof) * .78)
    win29(s, x + w * .12, y - h * .80, w * .26, h * .26, on); win29(s, x + w * .58, y - h * .80, w * .26, h * .26, on)
    if door: bar_(s, x + w * .60, y - h * .44, x + w * .90, y, '5a3a30'); bar_(s, x + w * .62, y - h * .42, x + w * .88, y, gate); bar_(s, x + w * .745, y - h * .42, x + w * .755, y, '2c4a3c'); bar_(s, x + w * .16, y - h * .38, x + w * .42, y - h * .20, 'fffdf6'); bar_(s, x + w * .16, y - h * .20, x + w * .42, y - h * .17, '8c7c6c')
    on and s.lamps.append((x + w * .4, y - h * .6, w * 1.4, hexc('ffdc90'), .32))
def swall(s, x0, x1, y, h=14, seed=1, c='b4ac98'):
    """돌담"""
    m = s.rect(x0, y - h, x1, y); s.fill(m, hexc(c) * .72); r = rnd(seed); j = 0; yy = y - h + 2
    while yy < y + 1:
        xx = x0 + (j % 2) * 4
        while xx < x1: w = r.uniform(6, 11); s.fill(ell(s, xx + w / 2, yy, w * .52, 2.7) & m, np.clip(hexc(c) * r.uniform(.9, 1.14), 0, 1)); xx += w + .6
        yy += 4.4; j += 1
    s.fill((s.X >= x0) & (s.X < x1) & (np.abs(s.Y - (y - h)) < 1.6 + s.noise(8, 40, 2, seed=seed + 1)), hexc('8cac5c'), .9)
def ground29(s, y=78, split=205, night=False):
    c1, c2 = ('dcb488', 'b8c078') if not night else ('8c6478', '6c7078'); poly_(s, [(0, y), (split - 8, y), (split - 20, H), (0, H)], c1); poly_(s, [(split - 8, y), (W, y - 2), (W, H), (split - 20, H)], c2)
    m = s.poly([(split - 60, y), (split + 46, y), (split + 104, H), (split - 126, H)]); s.fill(m, hexc('f4e4c4' if not night else 'a88494')); s.fill(m & (s.noise(16, 3, 2, seed=int(y) + 7) > .6), hexc('e4cea4' if not night else '947084'), .8); [line_(s, [(split - 8 - i * 1.5, y + i * 4), (split - 9 - i * 1.5, y + i * 4 + 2)], 1, 'c8a878' if not night else '7c5c74') for i in range(7)]
def sea29(s, x0, x1, y0, y1): m = s.rect(x0, y0, x1, y1); s.fill(m, s.vgrad([(y0, hexc(s.t['sea'][1])), (y1, hexc(s.t['sea'][0]))])); s.fill(m & (s.Y.astype(int) % 4 == 0) & (s.noise(9, 3, 2, seed=5) > .5), hexc(s.t['sea'][2]), .7, lit=False)
def pole29(s, x, y, h=64, ck=True):
    bar_(s, x - 1.4, y - h, x + 1.4, y, '7c7470'); bar_(s, x - 8, y - h + 5, x + 8, y - h + 6.6, '5c5450'); bar_(s, x - 6, y - h + 11, x + 6, y - h + 12.4, '5c5450')
    if ck: s.fill(s.disc(x + 7, y - h + 22, 5), hexc('4a4440')); s.fill(s.disc(x + 7, y - h + 22, 4), hexc('fffaf0'), lit=False); line_(s, [(x + 7, y - h + 22), (x + 9, y - h + 24)], 1, '3a3430', 1, False); line_(s, [(x + 7, y - h + 22), (x + 7, y - h + 19)], 1, '3a3430', 1, False)
def bench29(s, x, y, w=70, k=1.0):
    """평상: 왼쪽 다리는 나무, 오른쪽은 돌"""
    [bar_(s, x - w / 2 + a, y - 9 * k, x - w / 2 + a + 4, y, '8a5c38') for a in (3, 14)]; [s.fill(ell(s, x + w / 2 - a, y - 4 * k, 4, 5 * k), hexc('a8a494')) for a in (6, 18)]; poly_(s, [(x - w / 2, y - 9 * k), (x + w / 2, y - 9 * k), (x + w / 2 - 6, y - 15 * k), (x - w / 2 + 6, y - 15 * k)], 'c8925c'); [line_(s, [(x - w / 2 + 6 + i * (w - 12) / 6, y - 15 * k), (x - w / 2 + i * w / 6, y - 9 * k)], 1, '9c6c40') for i in range(1, 6)]; bar_(s, x - w / 2, y - 9 * k, x + w / 2, y - 7 * k, '9c6c40')
def bag29(s, x, y, k, d=1, sun=False, sad=False):
    """망태기를 멘 사람: 헌 외투, 짚 망태기, 얼굴 자리에 하얀 이름표"""
    m = ell(s, x - 3.2 * k * d, y - 5.8 * k, 2.9 * k, 3.6 * k); s.fill(m, hexc('c89c54')); s.fill(m & ((s.X + s.Y).astype(int) % 4 == 0), hexc('8c6830')); s.fill(m & ((s.X - s.Y).astype(int) % 4 == 0), hexc('e4bc70'), .7); s.fill(ell(s, x - 3.2 * k * d, y - 8.8 * k, 2.7 * k, .9 * k), hexc('fffdf6'), lit=False)
    fig(s, x, y, k, hair='4c4038', coat='6c5c50', legs='4c4440'); poly_(s, [(x - 2.2 * k, y - 1.4 * k), (x - 1.6 * k, y - 6.8 * k), (x + 1.6 * k, y - 6.8 * k), (x + 2.3 * k, y - 1.4 * k)], '6c5c50'); line_(s, [(x, y - 6.4 * k), (x, y - 1.6 * k)], 1, '4c4038'); bar_(s, x - 1.05 * k, y - 8.8 * k, x + 1.05 * k, y - 7.3 * k, 'fffef8', 1, False); line_(s, [(x - 1.5 * k * d, y - 6.8 * k), (x + 1.4 * k * d, y - 3.8 * k)], max(1, int(k * .3)), 'e4bc70')
    line_(s, [(x + 1.5 * k * d, y - 5.8 * k), (x + 3.0 * k * d, y - 4.4 * k)], max(2, int(k * .55)), '5c4c42'); [line_(s, [(x + 2.8 * k * d, y - 4.4 * k), (x + (4.6 + q) * k * d, y - .6 * k)], max(1, int(k * .22)), '8c949c') for q in (0, .7)]
def tag29(s, x, y, w=8, h=5, a=0, dark=False, n=2):
    m = poly_(s, [(x, y), (x + w, y + a), (x + w - a * .5, y + h + a), (x - a * .5, y + h)], '3c3a40' if dark else 'fffdf6', 1, False); [line_(s, [(x + 1.6, y + 1.7 + i * 1.9 + a * .2), (x + w - 2, y + 1.7 + i * 1.9 + a * .6)], 1, 'fffdf6' if dark else 'd8ccc0', .95, False) for i in range(n)] if dark else line_(s, [(x + w * .4, y + .6), (x + w * .6, y + .6)], 1, 'c8605a', 1, False)
def back(s, x, y, k, w): person28(s, x, y, k, w)
def alley29(theme, seed, on=False, sun=True, hz=62, held=False):
    """골목 한가운데에서: 왼쪽 벽돌집, 오른쪽 돌담과 하얀 집"""
    s = Scene(theme, seed); sky29(s, hz + 6, seed); n = theme == 'vn'; sun and sun29(s, 286, 26 if theme == 'va' else 52, 9, held)
    sea29(s, 300, W, 56, 74); poly_(s, [(214, 74), (300, 58), (330, 62), (W, 60), (W, 84), (214, 84)], '8cac5c' if not n else '4c6468'); bhouse(s, 150, 76, 34, 26, 'd08c6c', on, seed + 5, False, '7c4c40'); bhouse(s, 96, 80, 54, 40, 'cc7858', on, seed + 4); bhouse(s, -8, 86, 96, 62, BR, on, seed + 3, True, 'flat')
    cottage(s, 344, 78, 1.0, True); swall(s, 226, 312, 80, 9, seed + 6); swall(s, 372, W, 84, 14, seed + 7); ground29(s, 78, 205, n); return s
# ================================================================ 골목
@scene
def fou_alley():
    """오후 4시의 골목: 왼쪽은 벽돌집, 오른쪽은 돌담과 바다, 원고지 하늘"""
    s = alley29('va', 9601); pole29(s, 196, 84, 74); [line_(s, [(196 + d, 16), (196 + d * 6 + (90 if d > 0 else -90), 24 + abs(d))], 1, '6c5c58', .8) for d in (-8, 8)]; washline(s, 40, 22, 118, 26, ((12, 14, 'ffffff'), (9, 10, '8cc0d8'), (12, 15, 'ffffff'), (8, 9, 'f4c0a8')), .3)
    [bar_(s, x, 88, x + 7, 95, c) or s.fill(ell(s, x + 3.5, 86, 6, 5), hexc('6ca050')) for x, c in ((100, 'c8684c'), (112, 'a85840'))]; bar_(s, 190, 56, 201, 68, 'fffdf6', 1, False); hs(s, 176, 101, 6.0); tae(s, 214, 102, 7.2); han(s, 246, 102, 7.5); yuan(s, 280, 100, 6.0); dust29(s, 46, 9602); return s
@scene
def fou_bench():
    """평상 둘레: 다리 둘은 나무 둘은 돌. 이름 없는 사람들과 둘러앉은 넷"""
    s = alley29('va', 9611); bench29(s, 205, 98, 92, 1.1); [fig(s, x, y, k, **VIL[i % 6]) for i, (x, y, k) in enumerate(((32, 95, 5.4), (56, 97, 5.8), (326, 94, 5.2), (374, 97, 5.8), (118, 90, 4.6), (290, 88, 4.4)))]; fig(s, 348, 98, 6.0, **POSTM); fig(s, 86, 99, 6.0, **WASHW); fig(s, 304, 100, 4.4, **KIDW)
    hs(s, 150, 101, 6.6); tae(s, 186, 92, 6.6); han(s, 226, 92, 6.8); yuan(s, 262, 101, 6.4, spear=False); dust29(s, 40, 9612); return s
@scene
def fou_kitchen_t():
    """벽돌집의 부엌: 동쪽 창, 파란 뚜껑의 냄비, 앞치마를 두른 낯선 등, 냉장고의 종이"""
    s = Scene('va', 9621); s.fill(ONE(), hexc('f4e4c4')); s.fill(ONE() & (s.X.astype(int) % 16 < 1) & (s.Y < 70), hexc('e4cca4')); bar_(s, 0, 46, 250, 72, 'fdf6e8'); s.fill(s.rect(0, 46, 250, 72) & ((s.X.astype(int) % 11 == 0) | (s.Y.astype(int) % 9 == 0)), hexc('d8c8b0')); bar_(s, 0, 72, W, H, 'b87c4c'); [line_(s, [(205 + i * 30, 72), (205 + i * 66, H)], 1, '945c34') for i in range(-9, 10)]
    bar_(s, 92, 8, 172, 44, '9c6a40'); s.fill(s.rect(95, 11, 169, 41), s.vgrad([(11, hexc('fff4d8')), (41, hexc('ffd898'))]), lit=False); [s.fill(s.rect(95, y, 169, y + .8), hexc(RL), .6, lit=False) for y in (18, 27, 36)]; bar_(s, 131, 8, 133.4, 44, '9c6a40'); cottage(s, 114, 41, .4, True); s.lamps.append((132, 26, 220, hexc('ffe4a0'), .42)); poly_(s, [(96, 72), (170, 72), (230, H), (130, H)], 'ffe4a8', .45, False)
    bar_(s, 0, 64, 214, 70, 'e0d0b8'); bar_(s, 0, 70, 214, 98, 'c89c6c'); [bar_(s, x, 73, x + 46, 95, 'd8b080') for x in (6, 58, 110, 162)]; bar_(s, 34, 59, 88, 64, '4c4c54'); s.glowfill(ell(s, 60, 60, 14, 2), hexc('58a0f0'), .5); bar_(s, 42, 44, 78, 59, 'c8a870'); bar_(s, 38, 48, 42, 51, '6c5440'); bar_(s, 78, 48, 82, 51, '6c5440'); s.fill(ell(s, 60, 43, 20, 4), hexc('3c74b8')); s.fill(s.disc(60, 38.6, 2), hexc('244c80')); line_(s, [(76, 43), (88, 38)], 2, 'c8d0d8'); steam_(s, 52, 34, 6, .5); steam_(s, 68, 32, 6, .5)
    back(s, 134, 101, 8.6, POTM); [line_(s, [(134 - 12 * d, 60), (134 + 2 * d, 78)], 2, '5c86a8') for d in (-1, 1)]; line_(s, [(121, 50), (100, 45)], 5, '4a4644'); line_(s, [(100, 45), (92, 40)], 2, 'b0b8c0')
    bar_(s, 262, 8, 318, 98, 'dce4e4'); bar_(s, 262, 40, 318, 41.6, 'a8b4b8'); bar_(s, 312, 22, 314.4, 36, '8c98a0'); bar_(s, 312, 46, 314.4, 62, '8c98a0'); note28(s, 274, 14, 24, 23, 'fffdf4', 5); bar_(s, 278, 34, 294, 36, 'fff2c0', 1, False); s.fill(ell(s, 286, 13, 3, 3.4), hexc('e04848')); tae(s, 352, 102, 8.2); bar_(s, 384, 20, 404, 44, 'fffdf6'); bar_(s, 384, 20, 404, 26, 'c8604c'); [s.fill(s.rect(387 + i * 4.4, 29 + j * 4.4, 389 + i * 4.4, 31 + j * 4.4), hexc('8c8478'), lit=False) for i in range(4) for j in range(3)]; line_(s, [(386, 32), (390, 28), (393, 32), (389, 34), (386, 32)], 1, 'e04848', 1, False); return s
@scene
def fou_kitchen_h():
    """하얀 집의 부엌: 화덕 앞의 낯선 사람, 하얀 천을 덮은 접시, 의자 셋"""
    s = kroom(9631); s.t = dict(kit.TH['va'], amb=.95); bar_(s, 34, 12, 122, 54, 'a87c4c'); s.fill(s.rect(38, 16, 118, 50), s.vgrad([(16, hexc('fff4d8')), (36, hexc('ffe0a8'))]), lit=False); [s.fill(s.rect(38, y, 118, y + .8), hexc(RL), .55, lit=False) for y in (22, 31)]; s.fill(s.rect(38, 36, 118, 50), hexc('7cb8bc'), lit=False); bhouse(s, 74, 50, 40, 24, BR, True, 9632, False); bar_(s, 77, 12, 79.4, 54, 'a87c4c'); bar_(s, 30, 53, 126, 57, 'c89a60')
    s.lamps.append((78, 30, 200, hexc('ffe4a0'), .4)); poly_(s, [(40, 72), (116, 72), (180, H), (70, H)], 'ffe4a8', .4, False); bar_(s, 312, 26, W, 74, '4a4244'); bar_(s, 306, 22, W, 28, '2c282a'); s.glowfill(s.rect(330, 44, 376, 64), hexc('ff9040'), .8); s.lamps.append((352, 54, 90, hexc('ffa858'), .7)); [s.fill(ell(s, x, 60, 8, 4.4), hexc('d89850')) for x in (343, 363)]; [line_(s, [(x - 4, 57), (x + 4, 60)], 1, '9c6028') for x in (343, 363)]; bar_(s, 346, 0, 364, 22, '3a3436'); kettle(s, 392, 21, .9)
    poly_(s, [(132, 74), (276, 74), (292, 81), (116, 81)], 'c89058'); bar_(s, 116, 81, 292, 84, '8a5c34'); [bar_(s, x, 84, x + 4, H, '7a5030') for x in (126, 278)]; s.fill(ell(s, 172, 77, 19, 3.4), hexc('e8e4e0')); poly_(s, [(154, 77), (160, 66), (174, 63), (188, 68), (191, 77)], 'fffffc', 1, False); line_(s, [(164, 67), (162, 76)], 1, 'd8d4d8', 1, False); line_(s, [(178, 65), (182, 76)], 1, 'd8d4d8', 1, False)
    [(bar_(s, x - 7, 88, x + 7, 91, 'b87c48'), bar_(s, x - 7, 72 - q, x - 5, 101, '9c6438'), bar_(s, x + 5, 72 - q, x + 7, 101, '9c6438'), bar_(s, x - 7, 74 - q, x + 7, 77 - q, 'b87c48')) for x, q in ((160, 0), (206, 0), (250, 8))]; back(s, 296, 101, 8.4, OVEW); [line_(s, [(296 - 10 * d, 60), (296 + 3 * d, 78)], 2, 'fff8ec') for d in (-1, 1)]; line_(s, [(309, 48), (326, 52)], 5, 'f0ccb0'); han(s, 60, 102, 8.5); return s
@scene
def fou_paper():
    """평상 위에 펼친 신문 두 장: 하나의 낱말판, 연필, 잼 자국"""
    s = Scene('va', 9641); s.t = dict(s.t, amb=.94); s.fill(ONE(), hexc('c08850')); s.fill(ONE() & (s.X.astype(int) % 52 < 2), hexc('8c5c34')); s.fill(ONE() & (s.noise(40, 3, 2, seed=9642) > .58), hexc('d09c64'), .8); s.fill(ell(s, 205, 64, 190, 42), hexc('5c3820'), .22)
    poly_(s, [(28, 10), (204, 14), (204, 98), (16, 94)], 'f4ead4', 1, False); poly_(s, [(206, 14), (384, 8), (396, 92), (206, 98)], 'fbf4e4', 1, False); line_(s, [(205, 14), (205, 98)], 1, 'b8a888', 1, False)
    [line_(s, [(36 - i * .8, 34 + i * 5), (96 + (i * 13) % 9, 35 + i * 5)], 1, '8c8478', .8, False) for i in range(11)]; [line_(s, [(318 + (i * 7) % 5, 34 + i * 5), (382, 32 + i * 5)], 1, '9c9488', .8, False) for i in range(11)]; ktext(s, '일요일', 40, 13, 1.0, '4a3c34'); ktext(s, '토요일', 328, 12, 1.0, '4a3c34')
    G = ('.###....#.', '..#.....#.', '###....###', '.#.....#..', '#####.###.', '....#.#...', '....#.#...', '....###...', '.####.....')
    for j, row in enumerate(G):
        for i, c in enumerate(row): x, y = 120 + i * 17.2, 14 + j * 9.0; s.fill(s.rect(x, y, x + 15.6, y + 8), hexc('fffefa' if c == '#' else 'c8b498'), 1, lit=False); c == '#' and line_(s, [(x, y), (x + 15.6, y), (x + 15.6, y + 8), (x, y + 8), (x, y)], 1, '4a4038', 1, False)
    [ktext(s, t, x, y, .5, '3a3040') for t, x, y in ()]; line_(s, [(300, 92), (356, 66)], 4, 'e8a83c'); line_(s, [(290, 97), (300, 92)], 3, 'e8c8a0'); line_(s, [(287, 98), (291, 96)], 1, '2c2830'); line_(s, [(353, 67), (360, 64)], 4, 'e07c7c'); s.fill(s.disc(352, 52, 5), hexc('b83c48'), .5, lit=False); s.fill(s.disc(358, 57, 2), hexc('b83c48'), .5, lit=False); line_(s, [(64, 14), (60, 95)], 1, 'dccdb0', 1, False); s.lamps.append((205, 20, 260, hexc('ffeab8'), .3)); dust29(s, 24, 9643); return s
@scene
def fou_shadow():
    """길어진 그림자들과 혼자 거꾸로 누운 그림자: 담벼락의 분필 금"""
    s = Scene('va', 9651); sky29(s, 40, 9651); sun29(s, 330, 16, 10, True); bar_(s, 0, 32, W, 76, 'fbf4e4'); s.fill(s.rect(0, 32, W, 76) & (s.noise(20, 14, 2, seed=9652) > .6), hexc('ecdfc4')); bar_(s, 0, 30, W, 34, 'b06448'); s.fill(s.rect(0, 30, W, 34) & (s.X.astype(int) % 9 == 0), hexc('80402c')); poly_(s, [(0, 76), (W, 76), (W, H), (0, H)], 'ecd4a4'); s.fill((s.Y > 76) & (s.noise(26, 3, 2, seed=9653) > .58), hexc('dcbc88'), .8)
    for g in range(4): [line_(s, [(60 + g * 24 + i * 4, 46), (60 + g * 24 + i * 4, 58)], 1, 'c0605c', 1, False) for i in range(4)]; line_(s, [(57 + g * 24, 57), (76 + g * 24, 47)], 1, 'c0605c', 1, False)
    [poly_(s, [(x - 3, 98), (x + 3, 98), (x - 40 + 6, 78), (x - 48, 78)], '8c6c58', .55) for x in (182, 214)]; m = ell(s, 316, 42, 8, 8) | s.poly([(304, 76), (308, 50), (326, 50), (332, 76)]) | ell(s, 334, 56, 13, 15); s.fill(m, hexc('6c5468'), .62); line_(s, [(306, 54), (290, 72)], 3, '6c5468', .62); line_(s, [(328, 52), (344, 34), (336, 18)], 2, '6c5468', .5)
    tae(s, 182, 101, 7.4); han(s, 214, 101, 7.7); hs(s, 146, 100, 6.2); yuan(s, 252, 100, 6.2); dust29(s, 34, 9654); return s
@scene
def fou_crumbs():
    """전봇대만 한 지우개 가루 덩어리가 골목에서 일어선다"""
    s = alley29('va', 9661); r = rnd(9662); m = ell(s, 212, 60, 44, 34) | ell(s, 190, 82, 46, 16) | ell(s, 246, 36, 20, 16) | ell(s, 176, 40, 15, 14); s.fill(m, hexc('6c645c')); s.fill(m & (s.noise(9, 7, 3, seed=9663) > .5), hexc('8c847a')); s.fill(m & (s.noise(7, 5, 3, seed=9664) > .66), hexc('b8aea2'))
    [s.fill(s.line([(x, y), (x + 5, y + d), (x + 10, y)], 2), hexc(c), .95) for x, y, d, c in zip(r.uniform(160, 252, 46), r.uniform(26, 92, 46), r.choice([-2, 2], 46), r.choice(['4c443e', 'd8d0c4', '9c948a'], 46))]; [ktext(s, c, x, y, 1.0, 'fff8ec', a=.9) for c, x, y in (('ㅎ', 196, 44), ('ㄹ', 224, 58), ('ㅁ', 176, 68), ('ㅇ', 236, 34))]; s.fill(ell(s, 292, 74, 34, 8) & (s.noise(7, 4, 2, seed=9665) > .42), hexc('fffdf8'), .95, lit=False)
    tae(s, 96, 101, 7.6); han(s, 326, 101, 7.9); hs(s, 58, 100, 6.0); yuan(s, 364, 100, 6.2); dust29(s, 110, 9666, big=1.3); return s
@scene
def fou_bagman():
    """골목 한가운데의 망태기를 멘 사람: 얼굴 자리에 하얀 이름표, 깊은 인사"""
    s = alley29('va', 9671, held=True); bag29(s, 205, 98, 8.6); [fig(s, x, y, 4.6, **VIL[i]) for i, (x, y) in enumerate(((22, 94), (44, 96), (382, 95), (360, 97)))]; tae(s, 98, 102, 7.4); han(s, 316, 102, 7.7); hs(s, 70, 101, 6.0); yuan(s, 344, 101, 6.0); [tag29(s, x, y, 8, 5, a) for x, y, a in ((166, 88, 1), (238, 92, -1), (252, 84, 1))]; dust29(s, 40, 9672); return s
@scene
def fou_bagman2():
    """해가 한 뼘 내려앉고 망태기가 벌어진다: 이름표가 솟구친다"""
    s = alley29('vd', 9681, held=True); m = s.poly([(90, H), (320, H), (250, 70), (170, 70)]); s.fill(m, hexc('5c3c50'), .35); bag29(s, 205, 98, 10.0); r = rnd(9682); [tag29(s, x, y, w, w * .6, a, d) for x, y, w, a, d in zip(np.r_[r.uniform(120, 200, 16), r.uniform(200, 330, 14)], r.uniform(4, 60, 30), r.uniform(7, 12, 30), r.uniform(-2, 2, 30), r.random(30) < .25)]
    tae(s, 96, 102, 8.0); han(s, 330, 102, 8.3); s.lamps.append((174, 26, 60, hexc('ffffff'), .4)); dust29(s, 50, 9683); return s
@scene
def fou_tags():
    """평상에 둘러앉아 이름표를 연필로 문지르는 사람들: 까만 종이에 하얀 이름, 켜지기 시작하는 창"""
    s = alley29('vd', 9691, True); bench29(s, 205, 96, 130, 1.0); r = rnd(9692); [tag29(s, x, y, 9, 5.6, a, d) for x, y, a, d in zip(r.uniform(140, 262, 22), r.uniform(80, 85, 22), r.uniform(-1, 1, 22), r.random(22) < .6)]; [tag29(s, x, y, 8, 5, a, d) for x, y, a, d in zip(r.uniform(20, 390, 30), r.uniform(92, 99, 30), r.uniform(-1, 1, 30), r.random(30) < .5)]
    [fig(s, x, y, k, **VIL[i % 6]) for i, (x, y, k) in enumerate(((20, 92, 5.0), (42, 95, 5.4), (118, 90, 5.0), (292, 90, 5.0), (338, 93, 5.2), (390, 96, 5.6)))]; fig(s, 66, 99, 6.4, **POTM); fig(s, 362, 99, 6.4, **OVEW); fig(s, 138, 94, 5.4, **WASHW); fig(s, 270, 96, 4.6, **KIDW); fig(s, 316, 98, 6.0, **POSTM); yuan(s, 164, 78, 5.8, spear=False); poly_(s, [(172, 34), (188, 28), (188, 42)], 'f0f0ec'); hs(s, 246, 78, 5.8); tae(s, 96, 102, 7.2); han(s, 240, 103, 7.2); return s
@scene
def fou_last():
    """마지막 이름표를 문지르는 자리: 하얀 종이 하나, 연필, 둘러선 불빛"""
    s = Scene('vd', 9701); s.t = dict(s.t, amb=.92); s.fill(ONE(), hexc('b87c4c')); s.fill(ONE() & (s.X.astype(int) % 58 < 2), hexc('8c5830')); s.fill(ONE() & (s.noise(44, 3, 2, seed=9702) > .58), hexc('cc9460'), .8); s.fill(ell(s, 205, 58, 120, 44), hexc('4c2c1c'), .28)
    poly_(s, [(112, 18), (300, 14), (306, 82), (106, 86)], 'fffdf6', 1, False); s.fill(s.poly([(112, 18), (300, 14), (306, 82), (106, 86)]) & (s.noise(26, 3, 3, seed=9703, ) > .42) & (np.hypot((s.X - 205) / 1.8, s.Y - 50) < 44), hexc('6c6870'), .75, lit=False); s.fill(s.disc(205, 21, 3), hexc('b87c4c'), lit=False); [line_(s, [(a, 21), (b, 2)], 1, 'd8b070', 1, False) for a, b in ((205, 196), (206, 214))]
    r = rnd(9704); [tag29(s, x, y, 34, 19, a, True, 0) or ktext(s, t, x + 3, y + 3, .8, 'fffdf6') for t, x, y, a in (('오만석', 18, 12, 1), ('오딜', 30, 62, -2), ('다온', 356, 16, 2), ('순임', 348, 66, -1))]; line_(s, [(286, 96), (352, 50)], 6, 'e8a83c'); line_(s, [(352, 50), (362, 43)], 6, 'e07c7c'); line_(s, [(276, 103), (287, 95)], 4, 'e8c8a0'); s.lamps += [(205, 50, 170, hexc('ffeab8'), .45)]; return s
@scene
def fou_supper():
    """저녁: 창 아흔아홉 개에 불, 평상 위의 찌개와 빵, 다 나와서 먹는 골목"""
    s = alley29('vn', 9711, True, False); r = rnd(9712); [s.glowfill(s.rect(x, y, x + 3, y + 3.4), hexc('ffdc80'), .5) for x, y in zip(r.uniform(214, W, 40), r.uniform(56, 74, 40))]; s.skyline(66, 10, 9713, .3, 'b1', .02, wins=0) if 0 else None; pole29(s, 196, 80, 74, False); s.glowfill(ell(s, 196, 12, 7, 4), hexc('fff0b8'), .9); s.lamps.append((196, 20, 130, hexc('ffe0a0'), .6)); bench29(s, 205, 98, 150, 1.0)
    for x, c in ((172, 'e8c070'), (234, '8c6c5c')): bar_(s, x - 13, 70, x + 13, 85, c); bar_(s, x + 6, 70, x + 13, 85, tuple(hexc(c) * .8)); bar_(s, x - 17, 73, x - 13, 76, '4c3830'); bar_(s, x + 13, 73, x + 17, 76, '4c3830'); s.fill(ell(s, x, 70, 13, 3), hexc('f0a848'), lit=False); [bar_(s, x + a, 69, x + a + 4, 71, 'fffbe8', 1, False) for a in (-7, 1)]; steam_(s, x - 4, 62, 8, .7); steam_(s, x + 5, 60, 8, .7)
    s.fill(ell(s, 203, 81, 13, 5), hexc('e0a050')); line_(s, [(194, 79), (212, 83)], 1, '8c5828'); line_(s, [(206, 76), (200, 86)], 1, '8c5828'); [s.fill(ell(s, x, 86, 5, 2.4), hexc('fff8ec')) for x in (146, 192, 214, 256)]
    [fig(s, x, y, k, **VIL[i % 6]) for i, (x, y, k) in enumerate(((16, 96, 5.6), (36, 99, 6.0), (300, 90, 5.0), (318, 93, 5.4), (380, 97, 5.8), (398, 99, 6.0), (110, 90, 4.8)))]; fig(s, 60, 100, 6.6, **POTM); fig(s, 354, 100, 6.4, **OVEW); hs(s, 92, 101, 6.6); yuan(s, 330, 101, 6.4, spear=False); fig(s, 298, 101, 4.8, **KIDW); tae(s, 124, 101, 7.2); han(s, 270, 101, 7.5); fig(s, 204, 76, 5.4, hair='4c4038', coat='8c7864', legs='4c4440'); return s
@scene
def fou_frame():
    """골목 끝의 하얀 문틀: 안쪽으로 세 칸의 계단, 문을 잡은 사람들, 서로 바꾸어 든 이름표"""
    s = alley29('vn', 9721, True, False); bar_(s, 146, 0, 264, 84, 'f0ece4', 1, False); bar_(s, 156, 4, 254, 84, 'c8c0c8', 1, False); m = s.rect(160, 8, 250, 84); s.fill(m, s.vgrad([(8, hexc('ffffff')), (84, hexc('f4f0f4'))]), lit=False); [bar_(s, 166 + i * 8, 76 - i * 9, 244 - i * 8, 85 - i * 9, ('dcd8e0', 'e8e4ea', 'f4f0f6')[i], 1, False) for i in range(3)]; [line_(s, [(160, y), (250, y)], 1, 'e8d0d4', .5, False) for y in (18, 30, 42)]; s.lamps.append((205, 44, 170, hexc('ffffff'), .5)); ktext(s, '100층', 186, -2, 1.0, '4a4058')
    back(s, 186, 101, 7.6, TAE); back(s, 226, 101, 7.9, HAN); tag29(s, 197, 58, 9, 6, 1, True); tag29(s, 207, 62, 9, 6, -1, True); fig(s, 134, 99, 7.0, **POTM); line_(s, [(144, 55), (152, 48)], 4, 'e0d8c8'); hs(s, 104, 101, 6.8); yuan(s, 288, 101, 6.6); poly_(s, [(296, 50), (314, 43), (314, 59)], 'f0f0ec'); [fig(s, x, y, k, **VIL[i % 6]) for i, (x, y, k) in enumerate(((26, 98, 5.8), (50, 96, 5.4), (74, 99, 5.8), (336, 97, 5.6), (362, 99, 5.8), (390, 97, 5.6)))]; return s
# ================================================================ 지도의 자리들
@scene
def fou_shopkid():
    """문방구 앞: 연필 그림만 있는 간판, 분필 네모 안의 출석 놀이"""
    s = Scene('va', 9731); sky29(s, 40, 9731); brick29(s, 0, 16, W, 78, 'cc7858', 9732); bar_(s, 60, 20, 240, 36, 'f4c04c'); bar_(s, 60, 20, 240, 22, 'c8903c'); line_(s, [(84, 30), (130, 26)], 4, 'fffdf6', 1, False); poly_(s, [(130, 24), (138, 25), (130, 29)], 'e8c8a0', 1, False); bar_(s, 154, 25, 226, 32, 'fffdf4', 1, False); bar_(s, 70, 38, 230, 78, '5c4438'); s.fill(s.rect(74, 42, 226, 78), hexc('8c6c54'))
    r = rnd(9733); [bar_(s, 78 + i * 9.4, 45 + j * 11, 85 + i * 9.4, 53 + j * 11, str(c)) for (i, j), c in zip([(i, j) for i in range(15) for j in range(3)], r.choice(['e86c5c', 'f4c04c', '6cb0c8', '8cb86c', 'fff4e0', 'b87ca8'], 45))]; win29(s, 268, 34, 40, 24, False); win29(s, 336, 34, 40, 24, False); poly_(s, [(0, 78), (W, 78), (W, H), (0, H)], 'ecd4a4')
    line_(s, [(150, 84), (372, 84), (388, 100), (134, 100), (150, 84)], 1, 'ffffff', 1, False); fig(s, 96, 98, 5.4, **KIDW); note28(s, 104, 66, 9, 12, 'fffdf4', 4); [fig(s, x, 97, k, **VIL[i % 6]) for i, (x, k) in enumerate(((176, 4.4), (202, 4.8), (228, 4.2), (254, 4.6), (280, 4.4)))]; fig(s, 306, 97, 4.8, hair='3c2c28', coat='6cb0c8', arm='up'); dust29(s, 30, 9734); return s
@scene
def fou_wash():
    """빨래터: 세 줄의 빨랫줄, 이불보를 비트는 부부, 떨어지는 물방울"""
    s = Scene('va', 9741); sky29(s, 56, 9741); sun29(s, 330, 20, 9); sea29(s, 240, W, 50, 62); poly_(s, [(0, 62), (W, 58), (W, H), (0, H)], 'a8b86c'); s.fill((s.Y > 60) & (s.noise(12, 4, 2, seed=9742) > .6), hexc('c0cc84'), .8); swall(s, 0, 160, 66, 12, 9743); swall(s, 300, W, 66, 10, 9744)
    washline(s, 18, 22, 196, 18, ((26, 26, 'd4e4f0'), (13, 15, '6cacd0'), (26, 28, 'f0dcc4'), (12, 14, 'f0a088'), (22, 24, 'd4e4f0')), 1.1); washline(s, 226, 20, 392, 26, ((14, 17, 'f0c858'), (30, 28, 'd4e4f0'), (13, 15, '88c094'), (28, 26, 'e4d4e4')), 1.1); [s.fill(s.rect(x, y, x + 1, y + 3), hexc('6cb0d0'), .9, lit=False) for x, y in ((40, 56), (74, 48), (98, 60), (140, 50), (170, 58), (262, 60), (290, 66), (352, 60))]
    s.fill(ell(s, 206, 94, 26, 7), hexc('b08c5c')); s.fill(ell(s, 206, 92, 23, 5), hexc('8cc8dc'), lit=False); fig(s, 150, 100, 7.2, **WASHW); fig(s, 262, 100, 7.2, hair='c8c4c0', coat='8c7c64', legs='5c5044'); line_(s, [(160, 62), (190, 70), (222, 66), (252, 62)], 6, 'ffffff'); [line_(s, [(172 + i * 14, 62 + i % 2), (178 + i * 14, 72)], 1, 'c8d0dc') for i in range(6)]; return s
@scene
def fou_post():
    """입이 막힌 빨간 우체통과 모자를 벗은 우체부, 무릎 위의 편지 네 통"""
    s = Scene('va', 9751); sky29(s, 44, 9751); brick29(s, 0, 20, 230, 80, BR, 9752); bar_(s, 0, 17, 230, 21, 'd8c4a8'); swall(s, 230, W, 80, 28, 9753); cottage(s, 340, 56, .8, True); poly_(s, [(0, 80), (W, 80), (W, H), (0, H)], 'ecd4a4'); win29(s, 26, 34, 30, 22, True); win29(s, 84, 34, 30, 22, False)
    bar_(s, 150, 48, 178, 94, 'd8443c'); s.fill(ell(s, 164, 48, 14, 9), hexc('d8443c')); bar_(s, 147, 48, 181, 51, 'a82c28'); bar_(s, 154, 56, 174, 60, '4c1c1c'); bar_(s, 152, 57, 176, 59.4, 'fff4dc'); bar_(s, 156, 68, 172, 80, 'fff8ec'); bar_(s, 146, 94, 182, 98, '7c2420')
    s.fill(ell(s, 236, 94, 16, 7), hexc('a8a494')); fig(s, 236, 94, 7.4, **POSTM); bar_(s, 250, 88, 264, 94, '2f6a58'); [note28(s, x, y, 14, 9, c, 0, a) or line_(s, [(x, y), (x + 7, y + 5), (x + 14, y)], 1, 'c8bca8', 1, False) for x, y, c, a in ((206, 90, 'fffdf4', 1), (222, 92, 'f8ecd4', -1), (240, 90, 'fffdf4', 1), (274, 92, 'f0e4e8', 0))]; bar_(s, 284, 80, 304, 96, '9c6c40'); line_(s, [(284, 80), (294, 70), (304, 80)], 2, '7c5030'); dust29(s, 30, 9754); return s
@scene
def fou_bus():
    """버스 안 오는 정류장: 글씨 없는 표지판, 의자 둘, 동그라미 다섯 개의 노선도"""
    s = Scene('va', 9761); sky29(s, 50, 9761); s.skyline(60, 30, 9762, .4, 'b1', .03, wins=0); brick29(s, 0, 40, 110, 76, 'd08c6c', 9763); bar_(s, 0, 37, 110, 41, 'd8c4a8'); bar_(s, 0, 74, W, 78, 'c8b898'); poly_(s, [(0, 78), (W, 78), (W, H), (0, H)], '9c948c'); [bar_(s, x, 90, x + 24, 92, 'f4ecd8', .9) for x in range(10, W, 50)]
    bar_(s, 150, 14, 152, 80, '8c98a0'); bar_(s, 300, 14, 302, 80, '8c98a0'); poly_(s, [(142, 14), (310, 14), (304, 8), (148, 8)], '4c8c7c'); s.fill(s.rect(154, 20, 298, 58), hexc('d8f0ec'), .4); bar_(s, 186, 24, 276, 46, 'fffdf6'); line_(s, [(196, 35), (266, 35)], 2, '4c8c7c', 1, False); [(s.fill(s.disc(196 + i * 17.5, 35, 3.6), hexc('4c8c7c'), lit=False), s.fill(s.disc(196 + i * 17.5, 35, 2.2), hexc('fffdf6'), lit=False)) for i in range(5)]
    [(bar_(s, x, 64, x + 28, 68, 'e8944c'), bar_(s, x, 52, x + 28, 62, 'e8944c'), bar_(s, x + 4, 68, x + 6, 78, '6c7478'), bar_(s, x + 22, 68, x + 24, 78, '6c7478')) for x in (180, 226)]; bar_(s, 338, 18, 340.4, 82, '8c98a0'); s.fill(s.disc(339, 20, 10), hexc('4c8c7c')); s.fill(s.disc(339, 20, 7.6), hexc('fffdf6'), lit=False); tae(s, 372, 101, 7.4); sun29(s, 60, 22, 8); dust29(s, 30, 9764); return s
@scene
def fou_sea():
    """돌담 끝: 한 번 치고 멎은 파도, 안 보이는 종, 수평선의 작은 불 하나"""
    s = Scene('va', 9771); sky29(s, 46, 9771); sun29(s, 300, 22, 10); sea29(s, 0, W, 44, 84); [s.fill((np.abs(s.Y - (y + 2.4 * np.sin(s.X / 19 + p))) < 1.2), hexc('ffffff'), .85, lit=False) for y, p in ((62, 0), (74, 1.4))]; s.glowfill(s.disc(76, 42, 2), hexc('ffd070'), .9); bar_(s, 68, 43, 84, 45, '4c6c84'); s.lamps.append((76, 42, 40, hexc('ffd890'), .5)); [line_(s, [(76 - 4 + i, 47 + i * 5), (76 + 4 - i, 47 + i * 5)], 1, 'ffe8b0', .9, False) for i in range(4)]
    poly_(s, [(0, 84), (W, 80), (W, H), (0, H)], 'ecdcb0'); swall(s, 230, W, 92, 22, 9772); poly_(s, [(230, 70), (252, 70), (244, 92), (214, 92)], 'a8a08c'); han(s, 276, 72, 6.8) ; s.fill(ell(s, 150, 92, 4, 2.6), hexc('fff4ec')); [line_(s, [(150, 94), (146 + i * 2, 90)], 1, 'd8a898') for i in range(5)]; [gull(s, x, y, 1.0) for x, y in ((130, 20), (170, 28))]; return s
@scene
def fou_crumbs2():
    """가루가 모이는 모퉁이: 무릎까지 쌓인 부스러기, 자루 셋, 빗자루"""
    s = Scene('va', 9781); sky29(s, 34, 9781); brick29(s, 0, 14, 260, 80, 'bd6a4c', 9782); brick29(s, 260, 22, W, 80, 'd08c6c', 9783); bar_(s, 258, 14, 262, 80, '8c4c38'); bar_(s, 0, 11, 262, 15, 'd8c4a8'); poly_(s, [(0, 80), (W, 80), (W, H), (0, H)], 'ecd4a4'); win29(s, 40, 30, 32, 22, False); win29(s, 300, 36, 32, 20, True)
    m = (s.Y > 88 - 26 * np.exp(-((s.X - 250) / 62.0) ** 2) - 2 * s.noise(14, 5, 2, seed=9784)) & (s.Y < 98); s.fill(m, hexc('f4efe6'), lit=False); s.fill(m & (s.noise(6, 3, 3, seed=9785) > .58), hexc('a89e92')); r = rnd(9786); [s.fill(s.line([(x, y), (x + 4, y + d), (x + 8, y)], 1), hexc(c), 1) for x, y, d, c in zip(r.uniform(180, 320, 60), r.uniform(70, 96, 60), r.choice([-1.5, 1.5], 60), r.choice(['5c544c', 'ffffff', '8c8278'], 60))]; ktext(s, '엄', 262, 66, 1.0, '4c443c')
    [(s.fill(ell(s, x, 90, 12, 9), hexc('d8b888')), s.fill(ell(s, x + 4, 91, 7, 8), hexc('b8946a')), poly_(s, [(x - 5, 78), (x + 5, 78), (x + 3, 83), (x - 3, 83)], 'd8b888'), bar_(s, x - 4, 82, x + 4, 84, '8c5c38')) for x in (104, 134, 164)]; line_(s, [(336, 96), (356, 40)], 2, 'b08050'); poly_(s, [(326, 98), (342, 98), (340, 82), (332, 82)], 'e0b858'); dust29(s, 90, 9787, big=1.2); return s
if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(S29); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); finish28(S29[n](), os.path.join(out, n + ".png")); print("ok", n)
