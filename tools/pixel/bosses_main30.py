# 본 게임 30챕터 전투 그림. 사용: python3 tools/pixel/bosses_main30.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes_main30 import *
from bosses_main24 import outline
B = {}
def boss(f): B[f.__name__] = f; return f
@boss
def marks30():
    """돼지꼬리표: 벽에서 떨어져 나온 큰 삭제 부호, 꼬리표에는 ‘뺄 것’, 둘레에 작은 부호들"""
    s = Scene('lb', 9851); s.fill(ONE(), s.vgrad([(0, hexc('fffaf0')), (H, hexc('f0d4a4'))])); gridm(s, s.Y < 80, 13, .6); typeset(s, 6, 6, 460, 74, 9852, 7, .42, cw=4); r = rnd(9853); [strike(s, x, y, x + w, 2) for x, y, w in zip(r.uniform(-10, 360, 22), r.uniform(6, 76, 22), r.uniform(30, 90, 22))]; pfloor(s, 80, 9854); s.fill(ell(s, 214, 94, 120, 8), hexc('8c3828'), .35)
    t = np.linspace(0, 1, 120); a = 1.0 + t * 2 * np.pi * 2.0; rr = 40 - 26 * t; P = [(196 + np.cos(q) * k * 1.18 + 30 * u, 50 + np.sin(q) * k) for q, k, u in zip(a, rr, t)]; P = [(40, 88), (84, 80), (130, 90), (180, 92)] + P[4:] + [(262, 58), (288, 36)]
    m0 = s.rgb.copy(); s.fill(s.line(P, 18), hexc('5c1410'), lit=False); s.fill(s.line(P, 13), hexc(RED), lit=False); s.fill(s.line([(x - 1, y - 3) for x, y in P], 3), hexc('ff9070'), lit=False); s.fill(s.line([(x + 1, y + 4) for x, y in P], 2), hexc('a82418'), lit=False)
    [s.fill(ell(s, x, y, a, b), hexc(RED), lit=False) for x, y, a, b in ((62, 95, 5, 3), (118, 98, 3, 2), (240, 92, 4, 5), (164, 97, 2.4, 2), (214, 99, 6, 2))]; line_(s, [(240, 80), (240, 92)], 2, RED, 1, False)
    tag = s.poly([(286, 34), (302, 12), (392, 4), (398, 60), (306, 66)]); s.fill(s.poly([(283, 34), (301, 9), (395, 1), (401, 63), (305, 69)]), hexc('5c3020'), lit=False); s.fill(tag, hexc('fff8e8'), lit=False); s.fill(s.disc(298, 36, 4), hexc('5c3020'), lit=False); ktext(s, '뺄', 313, 18, 2.6, RED); ktext(s, '것', 356, 15, 2.6, RED); s.glowfill(s.poly([(303, 14), (391, 6), (391, 8), (303, 16)]), hexc('ffffff'), .5)
    [hook30(s, x, y, k, 4) for x, y, k in ((22, 40, 1.8), (118, 34, 1.3))]; [arcs30(s, x, y, k, 4) for x, y, k in ((66, 62, 1.5), (360, 88, 1.3))]; curl(s, 100, 16, .8, 3, RED); curl(s, 300, 88, .8, 3, RED, -1)
    for x, y in ((186, 48), (212, 44)): s.fill(s.disc(x, y, 6), hexc('fff8e8'), lit=False); s.fill(s.disc(x + 1.4, y + 1, 2.6), hexc(INK), lit=False)
    line_(s, [(179, 40), (190, 42)], 2, '5c1410', 1, False); line_(s, [(208, 38), (219, 34)], 2, '5c1410', 1, False); s.lamps.append((200, 40, 170, hexc('ffe0c8'), .35)); return s
@boss
def ash30():
    """규칙을 적는 신사: 반듯한 정장, 비뚤어진 넥타이, 허공에 댄 만년필, 둘레를 도는 규칙의 줄"""
    s = room30('ld', 9861, top=24, floor=74); s.fill(ONE(), hexc('241c30'), .30); X = 205; r = rnd(9862)
    for i, (x, y, w, tilt, sd) in enumerate(((-6, 14, 128, 6, 1), (8, 44, 112, 3, 2), (-4, 72, 120, -2, 3), (292, 10, 124, -6, 4), (300, 42, 116, -3, 5), (286, 72, 130, 2, 6))):
        poly_(s, [(x, y), (x + w, y + tilt), (x + w, y + tilt + 19), (x, y + 19)], 'fffaf0', .96, False); poly_(s, [(x, y + 18), (x + w, y + tilt + 18), (x + w, y + tilt + 20), (x, y + 20)], 'd8b890', 1, False); typeset(s, x + 6, y + 5 + tilt * .4, x + w + 24, y + 14, 40 + sd, 8, .95, INK, cw=5)
        q = x + 14 + (i * 23) % 70; s.fill(s.rect(q, y + 3 + tilt * .4, q + 24, y + 13 + tilt * .4), hexc('2f64c0'), .38, lit=False)
    hchair(s, X - 62, 104, 1.7)
    def body():
        poly_(s, [(X - 46, H + 2), (X - 40, 66), (X - 22, 52), (X + 22, 52), (X + 40, 66), (X + 46, H + 2)], '24242e'); poly_(s, [(X + 26, 56), (X + 42, 58), (X + 66, 36), (X + 60, 22), (X + 44, 30), (X + 30, 46)], '24242e'); poly_(s, [(X + 56, 26), (X + 66, 34), (X + 72, 26), (X + 64, 18)], 'f8f4ec')
        bar_(s, X - 7, 42, X + 7, 54, 'dcb8a0'); s.fill(ell(s, X, 28, 16.5, 19), hexc('ecd0ba')); poly_(s, [(X + 62, 20), (X + 71, 26), (X + 78, 18), (X + 74, 10), (X + 66, 10)], 'ecd0ba')
    outline(s, body, '16141c'); s.fill(s.poly([(X + 6, 54), (X + 22, 52), (X + 40, 66), (X + 46, H), (X + 10, H)]), hexc('181820'), .8); poly_(s, [(X - 12, 51), (X + 12, 51), (X, 84)], 'fdfaf4', 1, False); poly_(s, [(X - 22, 52), (X - 9, 49), (X - 2, 82), (X - 12, 74)], '34343f'); poly_(s, [(X + 22, 52), (X + 9, 49), (X + 2, 82), (X + 12, 74)], '2a2a34')
    poly_(s, [(X - 2, 53), (X + 5, 54), (X + 4, 59), (X - 1, 58)], '3c5080', 1, False); poly_(s, [(X - 1, 58), (X + 4, 59), (X + 9, 78), (X + 5, 83), (X, 77)], '4c64a0', 1, False); [s.fill(s.disc(X - 22 + d, 68, 1), hexc('8c8c98'), lit=False) for d in (0, 5)]
    poly_(s, [(X - 17, 30), (X - 19, 16), (X - 12, 6), (X + 2, 3), (X + 14, 7), (X + 19, 18), (X + 17, 30), (X + 13, 20), (X + 4, 14), (X - 8, 15), (X - 14, 21)], 'a8acb6'); [line_(s, [(X - 14 + i * 6, 14 - i % 2), (X - 8 + i * 6, 6)], 1, 'd4d8e0') for i in range(5)]; poly_(s, [(X + 8, 6), (X + 14, 7), (X + 19, 18), (X + 17, 30), (X + 14, 20)], '848894')
    for d in (-1, 1): line_(s, [(X + d * 4, 25), (X + d * 11, 24)], 1, '7c808c'); s.fill(ell(s, X + d * 7.4, 29.6, 3.2, 1.6), hexc('fdfaf4')); s.fill(s.disc(X + d * 7.4 + 1.4, 29.6, 1.4), hexc('5c6c84')); line_(s, [(X + d * 4, 28), (X + d * 11, 28)], 1, '5c4c48')
    line_(s, [(X + 1, 29), (X + 2, 36), (X - 1, 36.6)], 1, 'c89c88'); line_(s, [(X - 4, 41.4), (X + 4, 41)], 1, 'a0685c'); [line_(s, [(X + d * 12, 34), (X + d * 10, 39)], 1, 'd8b09c') for d in (-1, 1)]
    line_(s, [(X + 76, 18), (X + 92, 2)], 5, '16141c'); line_(s, [(X + 70, 23), (X + 76, 18)], 3, 'e8c468'); line_(s, [(X + 65, 27), (X + 70, 23)], 2, 'f8ecc8', 1, False); s.glowfill(s.disc(X + 64, 28, 2), hexc('fff4c8'), 1.4); s.lamps += [(X + 72, 20, 80, hexc('ffeab0'), .5), (X, 30, 90, hexc('ffe8d0'), .08)]
    s.fill(s.line([(X + 64, 28), (X + 56, 36), (X + 78, 40), (X + 86, 34)], 1), hexc('ffffff'), .9, lit=False); [poly_(s, [(x, y), (x + 9, y - 3), (x + 12, y + 2), (x + 3, y + 5)], 'fffdf6', .95, False) for x, y in zip(r.uniform(120, 290, 12), r.uniform(80, 98, 12))]; return s
if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); finish28(B[n](), os.path.join(out, n + ".png")); print("ok", n)
