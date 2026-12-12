import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Scene, W, H, VX, VY
from pxlib import hexc
import scenes as SC   # 배경 장면과 눈꺼풀 도구를 빌려 쓴다
OUT = sys.argv[1]

def agwi():
    """망원시장 균열의 아귀 어미: 골목을 메운 입, 이마의 등불, 이빨의 숲"""
    s = SC.S['market_rift'](); s.t = dict(s.t, amb=.55)
    cx, cy = 205, 60
    body = (((s.X - cx) / 120) ** 2 + ((s.Y - cy) / 38) ** 2 < 1) & (s.Y > 30)
    s.fill(body, hexc('2a1a24')); s.fill(body & (s.noise(4, 3, 3, seed=2) > .55), hexc('3a2430')); s.fill(body & (s.Y < cy - 20), hexc('4a3040'), .7)
    mouth = (((s.X - cx) / 96) ** 2 + ((s.Y - cy - 10) / 20) ** 2 < 1)
    s.fill(mouth, hexc('0a0408'), lit=False); s.fill(mouth & (s.Y > cy + 14), hexc('5a1a2a'), .6, lit=False)
    for x in range(cx - 88, cx + 89, 7):
        top = cy - 10 + abs(x - cx) * .1; s.fill(s.poly([(x - 2, top), (x + 2, top), (x, top + 9 + (x * 7 % 5))]), hexc('e8dcc8'))
        bot = cy + 30 - abs(x - cx) * .1; s.fill(s.poly([(x + 1, bot), (x + 5, bot), (x + 3, bot - 7 - (x * 3 % 4))]), hexc('d8ccb8'))
    s.fill(s.line([(cx, cy - 34), (cx + 6, cy - 50), (cx + 18, cy - 46)], 1), hexc('4a3040'))
    s.glowfill(s.disc(cx + 18, cy - 44, 4), hexc('c8ffe0'), 1.2); s.lamps.append((cx + 18, cy - 44, 90, hexc('a8ffd0'), 1.0))
    for x, y in [(cx - 70, cy - 20), (cx + 74, cy - 18), (cx - 40, cy - 28), (cx + 44, cy - 26)]:
        s.fill(s.disc(x, y, 2.6), hexc('e8e070'), lit=False); s.fill(s.rect(x - .5, y - 2, x + .5, y + 2), hexc('0a0408'), lit=False)
    for x in (60, 100, 320, 350):  # 새끼들
        b = s.disc(x, 92, 6) & (s.Y < 94); s.fill(b, hexc('2a1a24')); s.fill(s.rect(x - 4, 90, x + 4, 91), hexc('e8dcc8'))
    return s

def shepherd():
    """61층 소금 목자: 얼굴 자리에 구멍이 난 키 큰 형체와 소금 양 떼"""
    s = SC.S['salt_plain'](); s.t = dict(s.t, amb=.95)
    cx = 205
    robe = s.poly([(cx - 30, 100), (cx - 14, 30), (cx, 14), (cx + 14, 30), (cx + 30, 100)])
    s.fill(robe, hexc('e8e6f2')); s.fill(robe & (s.X > cx + 4), hexc('c8c4dc')); s.fill(robe & (s.X.astype(int) % 7 == 0) & (s.Y > 40), hexc('b8b4d0'), .6)
    hood = s.disc(cx, 22, 11); s.fill(hood, hexc('f4f2f8')); s.fill(hood & (s.X > cx + 3), hexc('d8d4e8'))
    hole = (((s.X - cx) / 5.5) ** 2 + ((s.Y - 23) / 7) ** 2 < 1); s.fill(hole, hexc('0a0612'), lit=False)
    for k in range(5): s.fill(s.disc(cx + np.sin(k) * 1.5, 22 - k * 4 - 6, 1.6 + k * .6), hexc('0a0612'), .25 + k * .05, lit=False)
    s.fill(s.line([(cx + 34, 100), (cx + 40, 6)], 2), hexc('8a7a64')); s.fill(s.line([(cx + 40, 6), (cx + 48, 2), (cx + 50, 10)], 2), hexc('8a7a64'))
    for x, y in [(90, 92), (120, 86), (150, 96), (270, 94), (300, 86), (334, 92), (360, 98)]:
        b = s.disc(x, y, 7) | s.disc(x + 5, y - 2, 6) | s.disc(x - 5, y - 1, 5)
        s.fill(b, hexc('ffffff')); s.fill(b & (s.Y > y + 2), hexc('d8d4e8')); s.fill(s.disc(x + 8, y - 4, 3), hexc('c8c4dc')); s.fill(s.disc(x + 9, y - 5, .9), hexc('0a0612'), lit=False)
        s.fill(s.rect(x - 4, y + 5, x - 3, y + 9) | s.rect(x + 3, y + 5, x + 4, y + 9), hexc('a8a4c4'))
    return s

def gatekeepers():
    """한강 기도회의 문지기: 길고 얼굴 없는 것, 가슴에 감긴 눈 하나"""
    s = SC.S['hangang_night'](); s.t = dict(s.t, amb=.55)
    cx = 205
    body = s.poly([(cx - 16, 92), (cx - 12, 30), (cx - 6, 8), (cx, 2), (cx + 6, 8), (cx + 12, 30), (cx + 16, 92)])
    s.fill(body, hexc('0c0a14'), lit=False); s.fill(body & (s.X > cx + 4), hexc('16121e'), lit=False)
    for sg in (-1, 1):
        arm = s.line([(cx + sg * 10, 34), (cx + sg * 44, 52), (cx + sg * 70, 86), (cx + sg * 74, 98)], 3); s.fill(arm, hexc('0c0a14'), lit=False)
        for k in range(4): s.fill(s.line([(cx + sg * 74, 98), (cx + sg * (78 + k * 3), 100 - k)], 1), hexc('0c0a14'), lit=False)
    eye = (((s.X - cx) / 9) ** 2 + ((s.Y - 44) / 5) ** 2 < 1); s.fill(eye, hexc('3a1a3c'), lit=False)
    s.fill((np.abs(s.Y - 45) < 1) & (np.abs(s.X - cx) < 8.5), hexc('f0c0e0'), .9, lit=False)
    for k in range(-4, 5): s.fill(s.line([(cx + k * 2, 46), (cx + k * 2.6, 50)]), hexc('0a0610'), lit=False)
    s.lamps.append((cx, 46, 70, hexc('c890ff'), .7))
    return s

def dreamer():
    """74층 잠든 것의 그림자: 하늘을 덮은 겹겹의 눈꺼풀과 손가락이 너무 긴 팔"""
    s = SC.S['eyelid_sky'](); s.t = dict(s.t, amb=.45)
    for k, (y, rx) in enumerate([(14, 120), (40, 90)]):
        SC.eyelid(s, 205 + (k * 2 - 1) * 60, y, rx * .5, 10, open_=.6 if k == 1 else 0)
    r = np.random.default_rng(74)
    for _ in range(14):  # 하늘 가득 작은 눈꺼풀들, 몇 개는 실눈을 떴다
        x, y = r.integers(10, 400), r.integers(4, 60); rx = r.integers(6, 16)
        SC.eyelid(s, x, y, rx, rx * .4, open_=.7 if r.random() < .4 else 0)
    cx = 205
    for sg in (-1, 1):
        pts = [(cx + sg * 30, 30), (cx + sg * 70, 50), (cx + sg * 100, 76)]
        s.fill(s.line(pts, 3), hexc('08040c'), lit=False)
        for k in range(5):
            fx = cx + sg * 100; fy = 76
            s.fill(s.line([(fx, fy), (fx + sg * (10 + k * 6), fy + 4 + k * 4), (fx + sg * (14 + k * 8), fy + 16 + k * 2)], 1), hexc('08040c'), lit=False)
    s.lamps.append((205, 40, 140, hexc('c890ff'), .6))
    return s

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for f in (agwi, shepherd, gatekeepers, dreamer):
        f().finish(f'{OUT}/{f.__name__}.png')
    print('ok')
