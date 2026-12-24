# 본 게임 9챕터 전투 그림. 사용: python3 tools/pixel/bosses_main9.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main9 import steelroom, bar_, ell, sky_ny, nytower, gargoyle, guests, GD
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def ny_target4():
    """표준 위협 4형: 네모난 강철 몸, 둥근 과녁 얼굴, 가슴의 명찰, 규정이 뜨는 전광판을 두른 두 팔"""
    s = steelroom(2601); cx = 205; s.fill(ell(s, cx, 94, 92, 7), hexc('3a444e'), .8)
    [s.fill(s.poly([(cx - 62 + i * 12, 86), (cx - 56 + i * 12, 86), (cx - 62 + i * 13, 100), (cx - 69 + i * 13, 100)]), hexc('e0b04c'), .7) for i in range(11)]
    for d in (-1, 1):
        bar_(s, cx + d * 17 - 9, 72, cx + d * 17 + 9, 96, '3a424e'); bar_(s, cx + d * 17 - 9, 72, cx + d * 17 - 5, 96, '5a6672'); bar_(s, cx + d * 17 - 12, 92, cx + d * 17 + 12, 98, '2a323c')
        X = cx + d * 58; s.fill(s.line([(cx + d * 34, 42), (X, 46)], 9), hexc('4a5662')); s.fill(s.disc(cx + d * 38, 42, 8), hexc('6a7682')); s.fill(s.disc(cx + d * 38, 42, 4), hexc('e0b04c')); bar_(s, X - 11, 40, X + 11, 78, '6a7682'); bar_(s, X - 11, 40, X - 6, 78, '8a96a2'); bar_(s, X - 8, 46, X + 8, 62, '10141c'); [s.fill(s.rect(X - 6, 49 + j * 4, X + 6 - (j * 5 % 7), 50.6 + j * 4), hexc('ff9a40'), lit=False) for j in range(3)]; [s.fill(s.poly([(X - 9 + q * 7, 78), (X - 4 + q * 7, 78), (X - 6.5 + q * 7, 88)]), hexc('4a5662')) for q in range(3)]
        s.fill(s.line([(cx + d * 20, 34), (cx + d * 30, 8), (cx + d * 24, 0)], 2), hexc('2a323c'))
    bar_(s, cx - 34, 30, cx + 34, 76, 'e0d8c4'); bar_(s, cx + 18, 30, cx + 34, 76, 'b8b09a'); bar_(s, cx - 34, 30, cx + 34, 33, 'f8f2e2'); bar_(s, cx - 34, 70, cx + 34, 76, 'a09882'); [s.fill(s.disc(cx + a, b, 1.6), hexc('8a8470')) for a in (-30, 30) for b in (37, 66)]
    bar_(s, cx - 24, 50, cx + 24, 68, 'ffffff'); bar_(s, cx - 24, 50, cx + 24, 54, '3a6cb0'); [bar_(s, cx - 19, y, cx + 19 - q, y + 1.8, '3a3a48') for y, q in ((57, 0), (61, 10), (64.4, 20))]; bar_(s, cx - 2, 46, cx + 2, 51, 'c0c4cc')
    bar_(s, cx - 5, 26, cx + 5, 33, '5a6672'); [s.fill(ell(s, cx, 21, q * 1.02, q), hexc(c)) for q, c in ((21.5, '7a1c24'), (20.4, 'd8343c'), (16.4, 'fbf6e8'), (12.2, 'd8343c'), (8, 'fbf6e8'))]; s.glowfill(s.disc(cx, 21, 4), hexc('ff5a4a'), 1.0); s.fill(ell(s, cx - 8, 12, 6, 3), hexc('ffffff'), .45, lit=False); [s.fill(s.line([(cx + a, b), (cx + a + 3, b + 5), (cx + a + 1, b + 9)], 1), hexc('8a7a6a')) for a, b in ((10, 8), (-15, 24))]
    s.lamps += [(cx, 24, 70, hexc('ff9a80'), .35), (cx, 60, 130, hexc('f0f8ff'), .5)]
    for x in (40, 370): bar_(s, x - 24, 12, x + 24, 40, '2a2e38'); bar_(s, x - 22, 14, x + 22, 38, '10141c'); [s.fill(s.rect(x - 18, 18 + i * 4.6, x + 18 - (i * 7 % 13), 19.8 + i * 4.6), hexc('ff9a40' if i != 1 else 'fff0c0'), .9, lit=False) for i in range(4)]
    return s

@boss
def ny_foreman():
    """열두 마리의 배심원: 돌 망치를 쥔 우두머리 이무기와 난간의 열한 마리, 갈라진 빛"""
    s = Scene('nyn', 2611); s.t = dict(s.t, amb=.66); s.sky(horizon=66, cloud_y=(12, 28)); sky_ny(s, 92, 2612, .4, .6, 220); s.rgb += (np.clip(1 - np.hypot(s.X - 205, s.Y - 34) / 150, 0, 1) ** 1.6)[..., None] * hexc('6aa0f0') * .3
    cr = s.poly([(196, 0), (184, 14), (192, 30), (172, 48), (180, 66), (232, 66), (240, 46), (226, 30), (236, 12), (222, 0)]); s.fill(cr, hexc('b8dcff'), lit=False); s.emis = np.where(cr[..., None], hexc('a8d4ff') * .5, s.emis); s.lamps.append((205, 20, 190, hexc('a8d0ff'), .55))
    s.fill(s.rect(0, 84, W, H), hexc('8a8c98')); bar_(s, 0, 83, W, 86, 'c0c4d0'); [bar_(s, x, 86, x + 1, H, '6a6c78') for x in range(12, W, 26)]
    [gargoyle(s, x, 85, k, d, True, False, '9aa2b2') for x, k, d in ((18, 1.0, 1), (50, 1.05, 1), (82, 1.1, 1), (112, 1.15, 1), (298, 1.15, -1), (328, 1.1, -1), (360, 1.05, -1), (392, 1.0, -1))]; [gargoyle(s, x, 86, .8, d, True, False, '7c8494') for x, d in ((134, 1), (276, -1), (344, -1))]
    c = hexc('8c93a4'); d_, l_ = c * .62, c * 1.24; P = s.poly
    for d in (-1, 1): s.fill(P([(205 + d * 20, 44), (205 + d * 44, 12), (205 + d * 84, 2), (205 + d * 74, 18), (205 + d * 80, 30), (205 + d * 64, 34), (205 + d * 62, 48), (205 + d * 44, 48), (205 + d * 30, 66)]), d_); [s.fill(s.line([(205 + d * 26, 46), (205 + d * a, b)], 2), c) for a, b in ((82, 3), (78, 29), (60, 47))]
    s.fill(P([(166, 98), (172, 62), (184, 42), (226, 42), (238, 62), (244, 98)]), c); s.fill(P([(214, 42), (226, 42), (238, 62), (244, 98), (222, 98)]), c * .78); [s.fill(s.line([(188, 58 + i * 8), (205, 62 + i * 8), (222, 58 + i * 8)], 2), d_) for i in range(4)]
    s.fill(P([(160, 98), (156, 82), (168, 70), (184, 78), (186, 98)]), l_ * .92); s.fill(P([(250, 98), (254, 82), (242, 70), (226, 78), (224, 98)]), c * .86); [s.fill(P([(x, 98), (x + 6, 98), (x + 3, 92)]), hexc('e4e8f0')) for x in (158, 166, 174, 230, 238, 246)]
    s.fill(ell(s, 205, 30, 21, 17), c); s.fill(ell(s, 211, 32, 15, 14), c * .86); s.fill(P([(188, 36), (222, 36), (226, 48), (205, 56), (184, 48)]), l_ * .95); s.fill(P([(190, 46), (220, 46), (214, 52), (196, 52)]), hexc('2a3040')); [s.fill(P([(x, 45.6), (x + 4, 45.6), (x + 2, 50)]), hexc('f0f4f8')) for x in (191, 198, 206, 214)]
    for d in (-1, 1): s.fill(P([(205 + d * 10, 18), (205 + d * 22, 2), (205 + d * 32, -2), (205 + d * 26, 12), (205 + d * 18, 24)]), l_); s.fill(P([(205 + d * 19, 28), (205 + d * 34, 22), (205 + d * 22, 36)]), c * .9); s.fill(P([(205 + d * 3, 24), (205 + d * 16, 19), (205 + d * 16, 23), (205 + d * 4, 28)]), d_); s.glowfill(ell(s, 205 + d * 9, 28.6, 4, 2.4), hexc('8ae0ff'), 1.2)
    s.fill(s.disc(200, 40, 1.4) | s.disc(210, 40, 1.4), hexc('2a3040')); [s.fill(P([(186 + i * 6.4, 12 + abs(i - 3) * 2.2), (190 + i * 6.4, 5 + abs(i - 3) * 2.4), (194 + i * 6.4, 12 + abs(i - 3) * 2.2)]), l_ * .95) for i in range(6)]
    s.fill(s.line([(232, 66), (262, 58), (268, 46)], 9), c); s.fill(s.line([(262, 78), (278, 16)], 5), hexc('7a6450')); s.fill(P([(252, 8), (300, 18), (296, 38), (248, 28)]), c * 1.1); s.fill(P([(252, 8), (300, 18), (299, 23), (251, 13)]), l_ * 1.1); s.fill(P([(286, 15), (300, 18), (296, 38), (282, 35)]), c * .7); [s.fill(s.disc(x, y, 3), c * 1.15) for x, y in ((264, 52), (268, 49), (266, 57))]; s.fill(s.line([(178, 66), (158, 74), (152, 84)], 8), c * .95)
    r = rnd(2613); [s.fill(s.rect(x, y, x + q, y + q), hexc('d8ecff'), .9, lit=False) for x, y, q in zip(r.normal(205, 70, 40), r.uniform(4, 84, 40), r.uniform(.8, 2, 40))]; s.lamps += [(205, 60, 110, hexc('d8ecff'), .2)]; return s

def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); B[n]().finish(os.path.join(out, n + '.png'), ncolors=128); print('ok', n)
if __name__ == '__main__': main()
