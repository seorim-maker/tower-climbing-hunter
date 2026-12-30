# 본 게임 12챕터 전투 그림. 사용: python3 tools/pixel/bosses_main12.py <폴더> [이름 …]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_kit import *
from scenes_main9 import bar_, ell
from scenes_main12 import fogwall, plamp, dunes, truck, sandarm
B = {}
def boss(f): B[f.__name__] = f; return f

@boss
def cai_maw():
    """모래 아가리: 사막이 통째로 입이 되었다. 원을 그린 이빨 세 줄, 목구멍의 붉은 빛, 트럭을 문 모래 기둥"""
    s = Scene('red', 4301); s.sky(horizon=30, cloud_y=(2, 12)); fogwall(s, 34, 8, 4302, .9, .3); r = rnd(4303); m = s.rect(0, 26, W, H); s.fill(m, s.vgrad([(26, hexc('d8a468')), (H, hexc('b87c48'))])); s.fill(m & (s.noise(9, 2, 2, seed=4304) > .6), hexc('a86e3e'), .6)
    x, y, a, b = 205, 66, 176, 44; d = np.hypot((s.X - x) / a, (s.Y - y) / b); an = np.arctan2((s.Y - y) / b, (s.X - x) / a); s.fill(np.abs(d - 1.02) < .07, hexc('f0cc90')); w_ = d < 1
    for q, c in ((1.0, 'c08a54'), (.86, 'a86c40'), (.72, '8a4e32'), (.58, '6a3028'), (.42, '481820'), (.26, '240a12')): s.fill(d < q, hexc(c))
    s.fill(w_ & (np.sin(an * 7 + d * 15) > .5) & (d > .5), hexc('e4b478'), .5); s.fill(w_ & (np.sin(an * 11 + d * 9) > .7) & (d < .56) & (d > .24), hexc('a03a34'), .7); s.glowfill(d < .09, hexc('d83a30'), .5); s.lamps.append((x, y + 4, 90, hexc('ff5038'), .6))
    for q, n, l, w in ((.74, 34, 17, 5.2), (.54, 26, 13, 4.2), (.35, 18, 9, 3.2)):                               # 안쪽으로 기운 이빨 세 줄
        for i in sorted(range(n), key=lambda i: np.sin(i / n * 6.283 + q * 5)):
            t = i / n * 6.283 + q * 5; c, sn = np.cos(t), np.sin(t); px, py = x + c * a * q, y + sn * b * q; k = .75 + .4 * (sn + 1) / 2; tx, ty = px - c * l * 1.5 * k, py - sn * l * .5 * k - l * .55 * k; T = s.poly([(px - w * k * (.4 + .6 * abs(sn)), py + 2), (px + w * k * (.4 + .6 * abs(sn)), py + 2), (tx, ty)]); s.fill(T, hexc('e8d4a8')); s.fill(T & (s.X > px + (tx - px) * .3), hexc('a88860')); s.fill(s.line([(px - w * k * .3, py), (tx, ty)], 1), hexc('fff6dc'), .9)
            s.fill(ell(s, px, py + 2, w * k * 1.1, 2.2), hexc('7a3a30'))
    for px, py, k, dd, t in ((44, 58, 1.35, 1, .5), (104, 28, .85, 1, .42), (304, 26, .85, -1, .4), (368, 56, 1.35, -1, .48)): sandarm(s, px + dd * 12, py + 30 * k, px - dd * 3, py + 2, 18 * k); truck(s, px, py, k, dd, tilt=t); sandarm(s, px + dd * 22 * k, py + 24 * k, px + dd * 12 * k, py - 6 * k, 9 * k)
    for px, py in zip(r.uniform(10, 400, 90), r.uniform(16, 100, 90)): s.fill(s.line([(px, py), (px + 7, py - 2)], 1), hexc('f8dca0'), .7, lit=False)
    for t in np.linspace(0, 6.28, 26): px, py = x + np.cos(t) * a * .97, y + np.sin(t) * b * .97; (s.fill(s.line([(px, py), (px - np.cos(t) * 16, py - np.sin(t) * 4 + 4)], 2), hexc('f0cc90'), .7) if py > 34 else None)
    return s

@boss
def cai_fogwall():
    """안개벽: 붉은 벽의 속은 하얗고, 그 안을 다섯 발로 걷는 것. 양쪽의 등에는 검은 모래가 쌓인다"""
    s = Scene('redn', 4311); fogwall(s, 84, -14, 4312, 1.0, .35); n = s.noise(30, 12, 4, seed=4313); g = np.exp(-(((s.X - 205) / 92) ** 2 + ((s.Y - 46) / 40) ** 2) * 1.2); s.fill(np.ones((H, W), bool), hexc('f0dcd0'), np.clip(g * 1.35 - (1 - n) * .55, 0, 1) * .92, lit=False); s.fill(np.ones((H, W), bool), hexc('ffffff'), np.clip(g * 1.5 - .95 - (1 - n) * .3, 0, 1), lit=False)
    c = hexc('2a0c14'); P = lambda pts, w: s.fill(s.line(pts, w), c, .92, lit=False)
    # 걸어 다니는 것: 몸은 작고 다리만 길다. 다섯 번째 다리는 앞으로 내민 손일지도 모른다
    s.fill(ell(s, 206, 26, 23, 9), c, .92, lit=False); s.fill(ell(s, 190, 23, 12, 7), c, .92, lit=False)
    for pts in ([(188, 28), (164, 14), (152, 52), (156, 86)], [(196, 30), (184, 20), (178, 58), (184, 88)], [(212, 30), (222, 16), (230, 56), (224, 88)], [(222, 28), (250, 12), (258, 50), (252, 86)]): P(pts[:2], 5); P(pts[1:3], 4); P(pts[2:], 3)
    P([(184, 24), (160, 34), (138, 30), (118, 46)], 4); [P([(118, 46), (118 + a, 46 + b)], 2) for a, b in ((-9, 3), (-8, 8), (-3, 11), (3, 10))]; s.fill(s.line([(186, 18), (172, 4), (166, 6)], 3) | s.line([(192, 16), (186, 0), (190, -4)], 3), c, .92, lit=False)
    [s.glowfill(s.disc(x, y, q), hexc('ff4a3a'), 1.1) for x, y, q in ((183, 22, 1.8), (190, 20, 1.4), (196, 23, 1.2))]; s.fill(np.ones((H, W), bool), hexc('a82c30'), np.clip((s.noise(26, 8, 4, seed=4314) - .55) * 3, 0, 1) * (s.Y < 90) * .75, lit=False)
    r = rnd(4315)
    for x, w, h, d in ((60, 18, 22, 1), (352, 18, 20, -1), (300, 12, 14, -1), (108, 12, 13, 1)):                                                                 # 안개 짐승
        s.fill(ell(s, x, 84 - h * .5, w, h * .32), hexc('1a0a10'), .95, lit=False); s.fill(s.disc(x + d * w * .95, 84 - h * .62, h * .26), hexc('1a0a10'), .95, lit=False); [s.fill(s.line([(x + a * w, 84 - h * .4), (x + a * w * 1.15 + d * 2, 86)], 2), hexc('1a0a10'), .95, lit=False) for a in (-.7, -.3, .3, .7)]; s.glowfill(s.disc(x + d * w * 1.05, 84 - h * .66, 1), hexc('ffb060'), 1.0)
    m = s.rect(0, 84, W, H); s.fill(m, s.vgrad([(84, hexc('8a6c4a')), (H, hexc('6a5238'))])); s.fill(m & (s.noise(7, 1.8, 2, seed=4316) > .6), hexc('58432e'), .6); [s.fill(ell(s, 6 + i * 14, 84.6 + (i % 2), 7.6, 3), hexc('a08864' if i % 2 else '8a7454')) for i in range(30)]
    plamp(s, 26, 98, 2.0, cover=.25); plamp(s, 384, 98, 2.0, cover=.25)
    for x in (26, 384): s.fill(s.poly([(x - 19, 28), (x - 9, 15), (x + 5, 11), (x + 19, 27), (x + 13, 35), (x + 7, 31), (x - 2, 40), (x - 9, 33)]), hexc('120e14')); [s.fill(s.disc(x + a, b, 1), hexc('120e14'), lit=False) for a, b in zip(r.uniform(-16, 16, 14), r.uniform(38, 70, 14))]
    [s.fill(s.rect(x, y, x + 1.6, y + 1), hexc('0e0a10'), .9, lit=False) for x, y in zip(r.uniform(0, W, 150), r.uniform(0, 96, 150))]; return s

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[2:] or list(B): SWAP.clear(); B[n]().finish(os.path.join(out, n + '.png'), ncolors=128); print('ok', n)
if __name__ == '__main__': main()
