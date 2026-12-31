# 본 게임 22챕터 전투 그림. 사용: python3 tools/pixel/bosses_main22.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main9 import bar_, ell
from scenes_main15 import ONE
from scenes_main22 import village, cracked, rope, pull, hut, skyl, ktext, star5, bsnow, WHT, nam
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def snw_mareum():
    """물을 재는 마름: 하늘을 가린 삿갓, 어깨에 멘 저울대, 양 끝에 매달린 두 마을의 추"""
    s = village('wv', 5501); s.fill(ONE(), hexc('6a4420'), .22, lit=False); [hut(s, x, 66, .7) for x in (24, 62, 348, 388)]; cracked(s, 74, 5502, 'a87a46', '5e3e20'); X = 205; rope(s, [(0, 92), (80, 90), (150, 91)], 9); rope(s, [(260, 91), (330, 90), (W, 92)], 9, 'd0a858'); pull(s, (8, 26), 99, 4.2, -1, 5503); pull(s, (386, 404), 99, 4.2, 1, 5504)
    D, M, L = hexc('1c1812'), hexc('3c362a'), hexc('6a6048')
    # 몸: 겹쳐 입은 도포, 앞섶마다 꽂힌 장부
    b = s.poly([(X - 40, 40), (X + 40, 40), (X + 62, 70), (X + 78, 102), (X - 78, 102), (X - 62, 70)]); s.fill(s.poly([(X - 43, 38), (X + 43, 38), (X + 66, 70), (X + 83, 102), (X - 83, 102), (X - 66, 70)]), D, lit=False); s.fill(b, M); s.fill(b & (s.noise(5, 26, 2, seed=5505) > .56), L, .55); s.fill(b & (s.X > X + 24), D, .45); s.fill(s.poly([(X - 6, 40), (X + 12, 40), (X - 10, 102), (X - 26, 102)]), D, lit=False); [s.fill(s.line([(X + d * 12, 44), (X + d * (24 + i * 14), 102)], 1), D, .8) for d in (-1, 1) for i in range(4)]
    for i, (x, y) in enumerate(((X - 44, 70), (X - 24, 66), (X + 16, 66), (X + 38, 71), (X - 36, 86), (X + 26, 86))): s.fill(s.poly([(x, y), (x + 13, y - 1), (x + 14, y + 11), (x + 1, y + 12)]), hexc('e4d2a4')); [s.fill(s.rect(x + 2, y + 2 + j * 3, x + 11 - (i + j) % 3 * 2, y + 3 + j * 3), hexc('5a4630'), .9) for j in range(3)]
    # 저울대와 추
    s.fill(s.line([(X - 146, 50), (X + 146, 42)], 7), D, lit=False); s.fill(s.line([(X - 146, 50), (X + 146, 42)], 5), hexc('b8883c')); s.fill(s.line([(X - 146, 48.6), (X + 146, 40.6)], 1), hexc('f4d890')); [s.fill(s.rect(X + i * 9 - .6, 46 - i * .25 - 2, X + i * 9 + .6, 46 - i * .25 + 1), D, .9) for i in range(-15, 16)]
    for d, y0 in ((-1, 51), (1, 43)):
        x = X + d * 138; [s.fill(s.line([(x, y0), (x + q * 21, y0 + 30)], 1), hexc('2c2418')) for q in (-1, 1)]; s.fill(ell(s, x, y0 + 32, 25, 6), D, lit=False); s.fill(ell(s, x, y0 + 31, 24, 5), hexc('b8883c')); s.fill(ell(s, x, y0 + 30, 20, 3), hexc('6a4a20'))
        for a, k in ((-9, .42), (8, .5)): hut(s, x + a, y0 + 30, k)
        s.fill(s.disc(x + 1, y0 + 25, 2.6) if d < 0 else ell(s, x, y0 + 28, 7, 2), hexc('4a90b8') if d > 0 else hexc('6a4a30'))
    # 손: 저울대를 쥔 마른 손가락
    for d in (-1, 1): x, y = X + d * 58, 45 - d * 1.6; s.fill(s.line([(X + d * 38, 48), (x, y + 10)], 12), D, lit=False); s.fill(s.line([(X + d * 38, 48), (x, y + 9)], 9), M); [s.fill(s.line([(x - 7 + i * 4, y + 8), (x - 8 + i * 4.4, y - 4)], 3), hexc('b89a70')) for i in range(4)]; [s.fill(s.rect(x - 9 + i * 4.4, y - 6, x - 7 + i * 4.4, y - 3), D, lit=False) for i in range(4)]
    # 삿갓과 그 밑의 어둠
    s.fill(ell(s, X, 33, 30, 13), hexc('0c0a08'), lit=False); [s.fill(s.line([(X + a, 36), (X + a * 1.1, 46 + abs(a) % 5)], 1), hexc('d8d0c0'), .9) for a in (-9, -6, -3, 0, 3, 6, 9)]; [s.glowfill(s.line([(X + d * 7, 33), (X + d * 17, 30.5)], 2), hexc('ffc848'), 1.0) for d in (-1, 1)]; s.lamps.append((X, 32, 40, hexc('ffc848'), .6))
    hat = s.poly([(X - 74, 31), (X - 30, 10), (X, -6), (X + 30, 10), (X + 74, 31), (X + 40, 27), (X, 25), (X - 40, 27)]); s.fill(s.poly([(X - 78, 34), (X - 31, 8), (X, -9), (X + 31, 8), (X + 78, 34), (X + 40, 30), (X, 28), (X - 40, 30)]), D, lit=False); s.fill(hat, hexc('c8a45c')); a = np.arctan2(s.Y + 10, s.X - X); s.fill(hat & ((a * 40).astype(int) % 3 == 0), hexc('8a6a34')); s.fill(hat & (s.X < X - 6) & ((a * 40).astype(int) % 3 == 1), hexc('ecd090')); s.fill(hat & (np.abs(s.Y - 18 - np.abs(s.X - X) * .16) < 1), hexc('6a4c24'))
    r = rnd(5506); [s.fill(s.rect(x, y, x + 2, y + 1), hexc('f0d8a0'), .7) for x, y in zip(r.uniform(0, W, 60), r.uniform(40, 100, 60))]; return s

@boss
def snw_reader():
    """읽는 종이: 철탑 꼭대기에 겹겹이 붙은 종이가 부풀어 얼굴이 되었다. 입이 백 개, 그 가운데 하나가 크다"""
    s = nam('wn', 5511, 84); X = 205; s.fill(ONE(), hexc('0a0c14'), .25, lit=False); skyl(s, 1, .86, .5, 4, True, (394, 0)); r = rnd(5512); s.lamps += [(X, 50, 240, hexc('eef2ff'), 1.0), (X - 130, 90, 90, hexc('ff5040'), .5)]
    [s.fill(s.line([(X + d * 60, H), (X + d * 26, 40)], 4), hexc('b04438')) for d in (-1, 1)]; [s.fill(s.line([(X - 58 + i * 4, 98 - i * 9), (X + 58 - i * 4, 90 - i * 9)], 1), hexc('8a3a34')) for i in range(6)]
    # 종이 덩어리
    C = [(X, 52, 78, 46), (X - 60, 66, 46, 30), (X + 60, 64, 46, 32), (X - 24, 28, 50, 26), (X + 28, 26, 48, 26)]; m = np.zeros((H, W), bool)
    for x, y, a, b in C: m |= ell(s, x, y, a, b)
    s.fill(m, hexc('9aa0b4'))
    n = 0
    while n < 620:
        x, y = r.uniform(X - 112, X + 112), r.uniform(-2, 100)
        if not any(((x - a) / c) ** 2 + ((y - b) / d) ** 2 < 1.02 for a, b, c, d in C): continue
        n += 1; w, h = r.uniform(7, 13), r.uniform(6, 10); t = r.uniform(-.35, .35); q = .74 + .3 * np.clip((X + 60 - x) / 160, 0, 1) + r.uniform(-.08, .08); P = [(x + (a * np.cos(t) - b * np.sin(t)), y + (a * np.sin(t) + b * np.cos(t))) for a, b in ((0, 0), (w, 0), (w, h), (0, h))]; s.fill(s.poly(P), hexc('f6f8ff') * q); s.fill(s.line([P[3], P[2]], 1), hexc('6a7088'), .8); r.random() < .30 and [s.fill(s.line([(P[0][0] + 1.5, P[0][1] + 2 + j * 2), (P[1][0] - 2, P[1][1] + 2 + j * 2)], 1), hexc('8a90a4'), .8) for j in range(2)]
    # 작은 입들
    def mouth(x, y, k, o=1.0, t=0): s.fill(ell(s, x, y, 5.4 * k, (1.2 + 2.6 * o) * k), hexc('c8a0a0')); s.fill(ell(s, x, y, 4.5 * k, (.6 + 2.2 * o) * k), hexc('140a10'), lit=False); s.fill(ell(s, x, y + 1.5 * k * o, 2.8 * k, 1.0 * k * o), hexc('a03a44'), lit=False); k > .8 and s.fill(s.rect(x - 2.6 * k, y - 2.2 * k * o, x + 2.6 * k, y - 1.3 * k * o), hexc('f4f0e8'), lit=False)
    K = 0; Q = []
    while K < 58:
        x, y = r.uniform(X - 104, X + 104), r.uniform(6, 96)
        if not any(((x - a) / c) ** 2 + ((y - b) / d) ** 2 < .82 for a, b, c, d in C) or np.hypot((x - X) / 1.8, y - 54) < 21 or any(np.hypot(x - a, (y - b) * 1.6) < 11 for a, b in Q): continue
        Q.append((x, y)); K += 1; mouth(x, y, r.uniform(.7, 1.25), r.uniform(.25, 1.1))
    # 큰 입
    s.fill(ell(s, X, 54, 37, 20), hexc('d8b0b0')); s.fill(ell(s, X, 54, 34, 17.4), hexc('10060c'), lit=False); g = ell(s, X, 54, 34, 17.4); s.fill(g & ell(s, X, 70, 24, 10), hexc('9a3440'), lit=False); s.fill(g & ell(s, X - 4, 67, 14, 5), hexc('c85a60'), lit=False); [s.fill(g & s.poly([(X - 30 + i * 6.8, 34), (X - 24.6 + i * 6.8, 34), (X - 24.8 + i * 6.8, 43.4 + 2 * (1 - abs(i - 4) / 4)), (X - 29.8 + i * 6.8, 43.4 + 2 * (1 - abs(i - 4) / 4))]), hexc('f4f0e4'), lit=False) for i in range(9)]; ktext(s, '표지', X - 13, 46, .9, 'fff8f0', .8)
    # 나팔과 날리는 종이
    for d in (-1, 1): x = X + d * 104; s.fill(s.poly([(x, 40), (x + d * 34, 26), (x + d * 34, 58), (x, 48)]), hexc('8a90a0')); s.fill(ell(s, x + d * 34, 42, 5, 16), hexc('d0d4e0')); s.fill(ell(s, x + d * 35, 42, 3, 12), hexc('1c2028'), lit=False); [s.fill((np.abs(np.hypot((s.X - x - d * 34) * 1.2, s.Y - 42) - q) < .8) & ((s.X - x) * d > 42) & (np.abs(s.Y - 42) < q * .8), hexc('ffffff'), .5, lit=False) for q in (22, 32, 42)]
    for x, y, w, t in zip(r.uniform(0, W, 46), r.uniform(36, 100, 46), r.uniform(4, 9, 46), r.uniform(-3, 3, 46)): abs(x - X) > 92 and s.fill(s.poly([(x, y), (x + w, y + t), (x + w - 1, y + t + w * .7), (x - 1, y + w * .7)]), hexc('eef0f8') * r.uniform(.7, 1.0))
    bsnow(s, 70, 5513); return s

if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2:] or list(B); os.makedirs(out, exist_ok=True)
    for n in names: SWAP.clear(); B[n]().finish(os.path.join(out, n + ".png"), ncolors=232); print("ok", n)
