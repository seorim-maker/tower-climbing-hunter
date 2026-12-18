import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Scene, W, H, VX, VY
from pxlib import hexc
import scenes as SC   # 배경 장면과 도구(탑, 막, 의자 줄)를 빌려 쓴다
OUT = sys.argv[1]


def static_witness():
    """망원유수지 게이트, 그날 밤을 보는 것: 물 위에 선 얼굴 없는 회사원, 얼굴은 잡음 화면"""
    s = SC.S['night20'](); s.t = dict(s.t, amb=.5)
    cx = 150
    body = s.poly([(cx - 16, 96), (cx - 12, 40), (cx - 20, 34), (cx + 20, 34), (cx + 12, 40), (cx + 16, 96)])
    s.fill(body, hexc('1a1c28')); s.fill(body & (s.X > cx + 3), hexc('12141e'))
    s.fill(s.poly([(cx - 3, 34), (cx + 3, 34), (cx, 52)]), hexc('e8e8f0')); s.fill(s.poly([(cx - 1, 36), (cx + 1, 36), (cx + 1.5, 50), (cx - 1.5, 50)]), hexc('4a2a3a'))  # 셔츠와 넥타이
    for sg in (-1, 1):  # 너무 긴 팔
        s.fill(s.line([(cx + sg * 18, 38), (cx + sg * 34, 60), (cx + sg * 40, 84)], 3), hexc('1a1c28'))
        s.fill(s.disc(cx + sg * 40, 86, 3), hexc('c8c8d0'))
    scr = s.rect(cx - 13, 8, cx + 13, 32); s.fill(s.rect(cx - 15, 6, cx + 15, 34), hexc('2a2a30'))
    n = s.noise(60, 60, 1, seed=4)
    s.fill(scr, hexc('8a8e9a'), lit=False); s.fill(scr & (n > .5), hexc('d8dce8'), lit=False); s.fill(scr & (n < .3), hexc('3a3e48'), lit=False)
    s.glowfill(scr, hexc('c8d0ff'), .35); s.lamps.append((cx, 20, 70, hexc('b8c4ff'), .9))
    s.fill(s.rect(cx - 5, 16, cx + 5, 24), hexc('1a1c28'), .55, lit=False)  # 화면 속에 비친 얼굴
    s.fill(((s.X - cx) / 40) ** 2 + ((s.Y - 97) / 3) ** 2 < 1, hexc('3a4a7a'), .6, lit=False)  # 물 위의 파문
    return s


def dead_letter():
    """68층 받는 이 없음: 젖은 편지 수만 통이 일어선 거인, 얼굴은 번진 주소의 봉투"""
    s = SC.S['sorting_room'](); s.t = dict(s.t, amb=.5)
    cx = 205; r = np.random.default_rng(68)
    body = s.poly([(cx - 70, H), (cx - 50, 50), (cx - 30, 30), (cx + 30, 30), (cx + 50, 50), (cx + 70, H)])
    s.fill(body, hexc('a8a090'))
    for _ in range(520):
        x, y = cx + r.normal(0, 38), r.uniform(28, H)
        if body[min(int(y), H - 1), min(max(int(x), 0), W - 1)]:
            s.fill(s.rect(x, y, x + 4, y + 2.5), hexc(['f0e8d4', 'd8d0bc', 'c8d0dc', 'e8e0c8'][_ % 4]), .95)
    for k in range(14): s.fill(s.line([(cx - 50 + k * 8, 40), (cx - 46 + k * 8, H)]) & body, hexc('2a3a6a'), .45)  # 흘러내리는 잉크
    env = s.rect(cx - 22, 6, cx + 22, 32); s.fill(env, hexc('f4ecd8')); s.fill(s.poly([(cx - 22, 6), (cx + 22, 6), (cx, 20)]), hexc('d8ccb0'))
    for k in range(3): s.fill(s.rect(cx - 14, 22 + k * 3, cx + 10 - k * 4, 23 + k * 3), hexc('2a3a7a'), .7)
    s.fill(s.poly([(cx - 8, 26), (cx + 8, 26), (cx + 4, 32), (cx - 4, 32)]), hexc('1a1010'), lit=False)  # 찢어진 입
    for sg in (-1, 1):
        s.fill(s.line([(cx + sg * 44, 50), (cx + sg * 90, 70), (cx + sg * 120, 92)], 4), hexc('c8c0ac'))
    s.lamps.append((cx, 20, 90, hexc('ffe8c0'), .7))
    return s


def veil_warden():
    """노들섬 게이트 막지기: 객석 위로 펼쳐진 흰 천, 아래로 나온 여덟 개의 손과 바늘"""
    s = SC.S['endless_seats'](); s.t = dict(s.t, amb=.55)
    cx = 205
    cloth = s.poly([(cx - 110, 96), (cx - 60, 50), (cx - 24, 22), (cx, 14), (cx + 24, 22), (cx + 60, 50), (cx + 110, 96)])
    ph = np.sin((s.X - cx) / 6)
    s.fill(cloth, hexc('f0ecf4')); s.fill(cloth & (ph > .5), hexc('ffffff')); s.fill(cloth & (ph < -.5), hexc('c8c0d4'))
    s.glowfill(cloth & (s.Y < 40), hexc('ffffff'), .3); s.lamps.append((cx, 30, 120, hexc('f0e8ff'), .7))
    s.fill(s.disc(cx, 24, 9), hexc('ffffff')); s.fill(s.disc(cx, 24, 9) & (s.X > cx + 3), hexc('dcd4e4'))  # 얼굴 없는 머리
    for k in range(8):  # 여덟 손, 바늘
        a = -2.6 + k * .74; x0 = cx + np.cos(a) * 30; y0 = 60 + np.sin(a) * 10
        x1 = cx + np.cos(a) * 80; y1 = 66 + np.sin(a) * 26 + 10
        s.fill(s.line([(x0, y0), ((x0 + x1) / 2, y0 + 6), (x1, y1)], 1), hexc('e8e0ec'))
        s.fill(s.line([(x1, y1), (x1 + np.cos(a) * 8, y1 - 8)]), hexc('d8d8e0'), lit=False); s.glowfill(s.rect(x1 + np.cos(a) * 8, y1 - 9, x1 + np.cos(a) * 8 + 1, y1 - 8), hexc('ffffff'), 1.0)
    for k in range(12): s.fill(s.line([(cx - 60 + k * 10, 92), (cx - 56 + k * 10, 70)]), hexc('ffffff'), .5, lit=False)  # 흰 실
    return s


def audience():
    """74층 막 너머의 관객: 안에서 밀려 나오는 수만 개의 얼굴 윤곽, 아랫단 아래로 너무 긴 손들"""
    s = SC.S['stage'](); s.t = dict(s.t, amb=.5)
    r = np.random.default_rng(74)
    for _ in range(70):  # 막을 밀어 내는 얼굴들
        x, y = r.uniform(10, 400), r.uniform(10, 66); rr = r.uniform(4, 9)
        f = ((s.X - x) / rr) ** 2 + ((s.Y - y) / (rr * 1.2)) ** 2 < 1
        s.fill(f & (s.Y < 72), hexc('c8304a'), .55); s.fill(f & (s.X > x + rr * .3) & (s.Y < 72), hexc('5a0a18'), .6)
        s.fill(s.rect(x - rr * .4, y - rr * .2, x - rr * .2, y) | s.rect(x + rr * .2, y - rr * .2, x + rr * .4, y), hexc('4a0814'), .7)
    s.glowfill(s.rect(0, 68, W, 76), hexc('ffd890'), .6)
    for k in range(9):  # 아랫단 아래 손
        x = 30 + k * 44 + r.integers(-8, 8)
        pts = [(x, 74), (x + r.integers(-10, 10), 84), (x + r.integers(-20, 20), 96)]
        s.fill(s.line(pts, 1), hexc('0a0408'), lit=False)
        fx, fy = pts[-1]
        for j in range(4): s.fill(s.line([(fx, fy), (fx - 6 + j * 4, fy + 5)]), hexc('0a0408'), lit=False)
    return s


def scale_merchant():
    """망원시장 게이트 눈금 없는 상인: 머리 대신 눈금 없는 저울판을 단 키 큰 상인, 손마다 놋쇠 추"""
    s = SC.S['night_market'](); s.t = dict(s.t, amb=.45)
    cx = 205
    coat = s.poly([(cx - 30, 100), (cx - 18, 40), (cx + 18, 40), (cx + 30, 100)])
    s.fill(coat, hexc('2a1e1a')); s.fill(coat & (s.X > cx + 4), hexc('1a1210'))
    s.fill(s.rect(cx - 2, 40, cx + 2, 100), hexc('8a6a3a'), .6)  # 앞섶 단추 줄
    face = s.disc(cx, 26, 15); s.fill(face, hexc('e8d8a8')); s.fill(face & ~s.disc(cx, 26, 13), hexc('b8904a'))  # 눈금 없는 저울판
    s.fill(s.line([(cx, 26), (cx + 9, 18)], 1), hexc('2a1a10'), lit=False); s.glowfill(s.disc(cx, 26, 1.5), hexc('ffd080'), 1.0)
    s.lamps.append((cx, 26, 90, hexc('ffd080'), .8))
    for sg in (-1, 1):
        s.fill(s.line([(cx + sg * 18, 44), (cx + sg * 44, 62), (cx + sg * 52, 80)], 3), hexc('2a1e1a'))
        s.fill(s.line([(cx + sg * 52, 80), (cx + sg * 52, 88)]), hexc('8a7a5a'))
        s.fill(s.poly([(cx + sg * 52 - 5, 88), (cx + sg * 52 + 5, 88), (cx + sg * 52 + 7, 98), (cx + sg * 52 - 7, 98)]), hexc('b8904a'))
    for k in range(5): SC.price_tag(s, cx - 24 + k * 11, 50 + (k % 2) * 8)
    return s


def gleaner():
    """73층 이삭 줍는 것: 짚과 놋쇠로 된 거대한 허리 굽은 형체, 긴 갈퀴 팔, 등에 이삭 자루"""
    s = SC.S['harvest_field'](); s.t = dict(s.t, amb=.8)
    cx = 205
    body = s.poly([(cx - 46, 96), (cx - 40, 50), (cx - 10, 26), (cx + 30, 30), (cx + 44, 56), (cx + 40, 96)])
    s.fill(body, hexc('5a4024')); s.fill(body & (s.noise(1, 3, 1, seed=9) > .55), hexc('7a5a2e')); s.fill(body & (s.X > cx + 18), hexc('3a2816'), .7)
    s.rim(body, 0, 1, hexc('ffd890'), .6)
    s.fill(s.disc(cx + 26, 50, 22) & (s.Y < 60), hexc('6a3a24'))  # 자루
    head = s.disc(cx - 18, 34, 10); s.fill(head, hexc('b8904a')); s.fill(head & (s.X > cx - 14), hexc('8a6a30'))
    for ex in (-22, -14): s.glowfill(s.disc(cx + ex, 33, 1.6), hexc('fff0a0'), 1.0)
    s.lamps.append((cx - 18, 33, 60, hexc('ffe8a0'), .6))
    for sg, ln in ((-1, 70), (1, 40)):
        x0 = cx - 30 if sg < 0 else cx + 30
        s.fill(s.line([(x0, 56), (x0 + sg * ln * .6, 74), (x0 + sg * ln, 92)], 2), hexc('8a6a3a'))
        for j in range(5): s.fill(s.line([(x0 + sg * ln - 6 + j * 3, 92), (x0 + sg * ln - 7 + j * 3, 99)]), hexc('b8904a'))
    return s


def inspector():
    """74층 검표원: 얼굴 없는 역무원 모자, 긴 놋쇠 집게, 등 뒤로 기우는 거대한 저울"""
    s = SC.S['station_hall'](); s.t = dict(s.t, amb=.45)
    cx = 205
    coat = s.poly([(cx - 26, 100), (cx - 16, 34), (cx + 16, 34), (cx + 26, 100)])
    s.fill(coat, hexc('1e2e2a')); s.fill(coat & (s.X > cx + 4), hexc('14201e'))
    for y in range(44, 96, 9): s.fill(s.disc(cx - 3, y, 1.2) | s.disc(cx + 3, y, 1.2), hexc('d8b060'))
    s.fill(s.rect(cx - 9, 22, cx + 9, 34), hexc('0a0e0c'), lit=False)  # 얼굴 없는 그늘
    s.fill(s.rect(cx - 14, 18, cx + 14, 22), hexc('1e2e2a')); s.fill(s.rect(cx - 10, 10, cx + 10, 18), hexc('2a3a36'))
    s.fill(s.rect(cx - 10, 16, cx + 10, 18), hexc('b8904a')); s.glowfill(s.disc(cx, 13, 2), hexc('ffd890'), .9)
    for sg in (-1, 1):
        s.fill(s.line([(cx + sg * 16, 40), (cx + sg * 34, 58), (cx + sg * 40, 72)], 2), hexc('1e2e2a'))
    s.fill(s.line([(cx + 40, 72), (cx + 60, 60)], 1), hexc('d8b060')); s.fill(s.line([(cx + 40, 72), (cx + 62, 66)], 1), hexc('d8b060'))  # 집게
    s.glowfill(s.disc(cx + 62, 62, 1.5), hexc('fff0c0'), 1.0); s.lamps.append((cx + 60, 62, 50, hexc('fff0c0'), .7))
    return s


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    import sys as _s
    sel = _s.argv[2:]
    for f in (static_witness, dead_letter, veil_warden, audience, scale_merchant, gleaner, inspector):
        if sel and f.__name__ not in sel: continue
        f().finish(f'{OUT}/{f.__name__}.png')
    print('ok')
