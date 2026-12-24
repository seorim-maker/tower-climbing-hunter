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


def rubble_keeper():
    """청운동 게이트, 잔해를 모으는 것: 공중에 멈춘 잔해가 모여 선 거인. 몸에 박힌 멈춘 시계 셋"""
    s = SC.S['atrium'](); s.t = dict(s.t, amb=.55)
    cx = 205; r = np.random.default_rng(14)
    body = s.poly([(cx - 46, H), (cx - 40, 44), (cx - 26, 18), (cx + 26, 18), (cx + 40, 44), (cx + 46, H)])
    for _ in range(900):
        x, y = cx + r.normal(0, 30), r.uniform(10, H)
        if body[min(int(y), H - 1), min(max(int(x), 0), W - 1)]:
            w = r.integers(2, 6); h = r.integers(1, 4)
            s.fill(s.rect(x, y, x + w, y + h), hexc(['6a6a68', '8a8a86', '4a4a48', 'a8a8a2'][_ % 4]))
    for sg in (-1, 1):  # 철근 팔
        s.fill(s.line([(cx + sg * 34, 34), (cx + sg * 64, 52), (cx + sg * 80, 82)], 2), hexc('5a4a42'))
        for k in range(6): s.fill(s.rect(cx + sg * (60 + k * 3), 50 + k * 5, cx + sg * (60 + k * 3) + 4, 52 + k * 5), hexc('7a7a76'))
    for k in range(4):  # 몸에 이어 붙인 간판과 셔터 조각
        x, y = cx - 30 + k * 16, 40 + (k % 2) * 18
        s.fill(s.rect(x, y, x + 14, y + 6), hexc(['c8c8c4', '9a9a96', 'b0b0ac', '8a8a88'][k])); s.fill(s.rect(x + 2, y + 2, x + 10, y + 3), hexc('5a5a58'), lit=False)
    s.fill(s.rect(cx - 6, 64, cx + 6, 90) & (s.Y.astype(int) % 4 == 0), hexc('a8a8a4'))  # 계단 조각
    SC.clockface(s, cx, 12, 11, 2.2, rim='2a2a2a', face='e8e8e0')  # 머리: 상가 중앙의 둥근 시계 (앞으로 간다)
    s.lamps.append((cx, 12, 40, hexc('f4f4ee'), .4))
    SC.debris(s, 80, cx, 40, 70, 30, 21, '5a5a58')
    return s


def executioner():
    """74층 밤의 집행인: 두건 쓴 키 큰 것. 얼굴 자리는 그늘. 쇠사슬 끝에 종"""
    s = SC.S['night_square'](); s.t = dict(s.t, amb=.62)
    cx = 205
    s.rgb += (np.clip(1 - np.hypot((s.X - cx) / 1.6, s.Y - 44) / 90, 0, 1) ** 1.5)[..., None] * hexc('8a7a6a') * .55  # 등 뒤 마지막 등불의 안개
    cloak = s.poly([(cx - 30, H), (cx - 16, 34), (cx - 12, 22), (cx + 12, 22), (cx + 16, 34), (cx + 30, H)])
    s.fill(cloak, hexc('0c0c12'), lit=False)
    s.fill(cloak & (s.X < cx - 6), hexc('15151d'), lit=False)  # 왼쪽 주름에만 등불 빛
    n = s.noise(3, 1, 3, seed=5)
    s.fill(cloak & (n > .64), hexc('1c1c26'), .7, lit=False)
    for k in range(10):  # 바닥으로 흘러내리는 검은 물결 자락
        x = cx - 40 + k * 9; s.fill(s.line([(x, 80), (x - 6 + k, H)], 2), hexc('020203'), lit=False)
    hood = s.poly([(cx, -2), (cx + 14, 14), (cx + 15, 28), (cx - 15, 28), (cx - 14, 14)])
    s.fill(hood, hexc('101018'), lit=False)
    s.fill(hood & (s.X < cx - 8), hexc('1e1e2a'), lit=False)
    s.fill(s.line([(cx, -2), (cx - 14, 14), (cx - 15, 28)]), hexc('2a2a38'), .8, lit=False)  # 두건 가장자리
    face = s.poly([(cx - 8, 12), (cx + 8, 12), (cx + 9, 22), (cx, 27), (cx - 9, 22)])
    s.fill(face, hexc('000000'), lit=False)  # 얼굴 자리는 그늘
    s.fill(face & (s.Y > 19) & (s.Y < 22) & (np.abs(s.X - cx) < 4), hexc('06060a'), lit=False)
    s.fill(s.line([(cx - 14, 36), (cx - 24, 58), (cx - 20, 76)], 3), hexc('0c0c12'), lit=False)  # 늘어뜨린 왼팔
    arm = s.poly([(cx + 12, 32), (cx + 18, 30), (cx + 34, 44), (cx + 40, 42), (cx + 40, 48), (cx + 32, 52), (cx + 14, 42)])
    s.fill(arm, hexc('0c0c12'), lit=False)  # 사슬을 쥔 오른팔, 넓은 소매
    pts = [(cx + 40 + i * 1.5, 48 + i * 2.6 + (i * (12 - i)) * .1) for i in range(13)]
    for i, (x, y) in enumerate(pts):  # 쇠사슬 고리
        s.fill(s.rect(x - 1, y - 1, x + 1, y + 1.5), hexc('7a7a88') if i % 2 else hexc('4a4a56'), lit=False)
    bx, by = pts[-1][0], pts[-1][1] + 2
    s.fill(s.disc(bx, by + 3, 3), hexc('4a3818'), lit=False)
    bell = s.poly([(bx - 3, by + 3), (bx + 3, by + 3), (bx + 6, by + 11), (bx - 6, by + 11)])
    s.fill(bell, hexc('4a3818'), lit=False)
    s.fill((bell | s.disc(bx, by + 3, 3)) & (s.X < bx - 1) & (s.X > bx - 4), hexc('7a5c24'), lit=False)
    s.fill(s.rect(bx - 7, by + 11, bx + 7, by + 12), hexc('2e2410'), lit=False)
    s.fill(s.disc(bx, by + 13, 1.2), hexc('1a160e'), lit=False)
    return s


def osben():
    """74층 판관 오스벤: 사 미터의 판관. 스무 개 넘는 팔이 같은 판결문을 쓴다. 흰 가면 아래로 300년 치 종이"""
    s = SC.S['judge_house'](); s.t = dict(s.t, amb=.5)
    cx = 205
    robe = s.poly([(cx - 60, H), (cx - 34, 40), (cx - 20, 22), (cx + 20, 22), (cx + 34, 40), (cx + 60, H)])
    s.fill(robe, hexc('1e1a18')); s.fill(robe & (s.X > cx + 8), hexc('16120f'))
    s.fill(s.poly([(cx - 4, 22), (cx + 4, 22), (cx + 2, H), (cx - 2, H)]), hexc('e8dcbc'), .9)  # 가슴에서 흘러내리는 판결문
    for y in range(28, H, 5): s.fill(s.rect(cx - 1.5, y, cx + 1.5, y + 1), hexc('6a5a48'), .7, lit=False)
    s.fill(s.disc(cx, 14, 10), hexc('1e1a18'))
    mask = s.poly([(cx - 7, 5), (cx + 7, 5), (cx + 7, 18), (cx, 24), (cx - 7, 18)]); s.fill(mask, hexc('f4f2ec'), lit=False)
    s.fill(s.rect(cx - 4, 11, cx - 1, 12) | s.rect(cx + 1, 11, cx + 4, 12), hexc('1a1a1a'), lit=False)
    s.fill(s.line([(cx - 5, 16), (cx - 5, 22)]) | s.line([(cx + 5, 16), (cx + 5, 22)]), hexc('8a8478'), .8, lit=False)  # 가면의 금 (눈물 자국)
    for i in range(24):  # 팔 스물넷, 팔마다 펜과 종이
        side = -1 if i % 2 else 1; j = i // 2
        x0, y0 = cx + side * 18, 28 + j * 3
        ex, ey = cx + side * (44 + j * 9), 24 + j * 4
        x1, y1 = cx + side * (40 + j * 11), 50 + j * 4
        s.fill(s.line([(x0, y0), (ex, ey)]) | s.line([(ex, ey), (x1, y1)]), hexc('2a2420'))
        s.fill(s.rect(x1 - 4, y1, x1 + 4, y1 + 3), hexc('f0e8d0')); s.fill(s.line([(x1, y1), (x1 + side * 2, y1 - 5)]), hexc('1a1a1a'), lit=False)
    for x in (cx - 90, cx + 90): s.glowfill(s.disc(x, 40, 3), hexc('ffc468'), 1.0); s.lamps.append((x, 40, 70, hexc('ffb050'), .8))
    return s


def _lizard(s, x, y, k=1.0, flip=1, seed=0):
    # 변이 화염도마뱀: 낮게 엎드린 붉은 몸, 등에서 솟는 불꽃 줄기
    body = s.poly([(x - 16 * k * flip, y), (x - 6 * k * flip, y - 6 * k), (x + 10 * k * flip, y - 7 * k), (x + 18 * k * flip, y - 3 * k), (x + 20 * k * flip, y + 1), (x - 4 * k * flip, y + 2)])
    s.fill(body, hexc('7a2a1a')); s.fill(body & (s.Y < y - 3 * k), hexc('a83a20'))
    hx = x + 22 * k * flip; head = s.poly([(x + 16 * k * flip, y - 6 * k), (hx + 6 * k * flip, y - 3 * k), (hx + 7 * k * flip, y), (x + 16 * k * flip, y + 1)])
    s.fill(head, hexc('8a2e1c')); s.fill(s.line([(hx, y), (hx + 7 * k * flip, y)]), hexc('2a0a06'))  # 머리와 입
    s.fill(s.line([(x - 16 * k * flip, y), (x - 30 * k * flip, y + 3), (x - 36 * k * flip, y - 2)], max(1, int(2 * k))), hexc('6a2216'))  # 꼬리
    for dx in (-8, 6):
        s.fill(s.line([(x + dx * k * flip, y), (x + (dx - 3) * k * flip, y + 5 * k)], max(1, int(k))), hexc('4a1a10'))
    s.glowfill(s.disc(x + 24 * k * flip, y - 3 * k, .8 * k), hexc('ffe060'), 1.2)  # 눈
    for j in range(5):  # 등 불꽃
        fx = x + (-8 + j * 4) * k * flip; h = (2 + (j * 7 + seed) % 3) * k
        s.glowfill(s.poly([(fx - 2 * k, y - 6 * k), (fx + 2 * k, y - 6 * k), (fx + flip * k, y - 6 * k - h)]), hexc('ff8a2a'), 1.0)
    s.lamps.append((x, y - 8 * k, 40 * k, hexc('ff7a2a'), .7))


def lizard_pack():
    """1장 성북구 게이트 공터: 폐차 더미를 기어 넘는 변이 화염도마뱀 무리, 불꽃이 하나로 이어진 장막"""
    s = SC.S['seongbuk_lot'](); s.t = dict(s.t, amb=.7)
    for x0, y0 in ((130, 70), (250, 72)):  # 폐차 더미
        s.fill(s.rect(x0, y0, x0 + 40, y0 + 10), hexc('4a4a52')); s.fill(s.rect(x0 + 6, y0 - 6, x0 + 30, y0), hexc('3a3a44')); s.fill(s.rect(x0 + 9, y0 - 5, x0 + 27, y0 - 2), hexc('6a7a8a'), .7)
    s.rgb += (np.clip(1 - np.abs(s.Y - 62) / 14, 0, 1) * (np.abs(s.X - 205) < 150))[..., None] * hexc('ff6a2a') * .35  # 이어진 불꽃 장막
    for x, y, k, f in ((140, 70, 1.6, 1), (280, 72, 1.6, -1), (195, 90, 2.2, 1), (80, 92, 1.3, 1), (330, 94, 1.3, -1)):
        _lizard(s, x, y, k, f, seed=x)
    return s


def red_lord():
    """1장 변이된 적염 군주: 불의 망토를 편 거대한 도마뱀 군주. 머리에 뿔 왕관, 가슴에 붉은 코어"""
    s = SC.S['seongbuk_lot'](); s.t = dict(s.t, amb=.62)
    cx = 205
    cape = s.poly([(cx - 90, H), (cx - 60, 40), (cx - 20, 22), (cx + 20, 22), (cx + 60, 40), (cx + 90, H)])  # 불의 망토
    s.fill(cape, s.vgrad([(20, hexc('ffb040')), (60, hexc('e8461a')), (H, hexc('6a1410'))]), .85)
    s.fill(cape & (s.noise(4, 2, 3, seed=7) > .6), hexc('ffd060'), .5, lit=False)
    body = s.poly([(cx - 26, H), (cx - 22, 40), (cx - 12, 24), (cx + 12, 24), (cx + 22, 40), (cx + 26, H)])
    s.fill(body, hexc('5a1a12')); s.fill(body & (s.X < cx - 6), hexc('7a2618'))
    for k in range(8): s.fill(s.rect(cx - 18, 44 + k * 6, cx + 18, 45 + k * 6) & body, hexc('3a100c'), .6)  # 비늘 띠
    head = s.poly([(cx - 12, 26), (cx - 10, 12), (cx, 6), (cx + 10, 12), (cx + 12, 26), (cx, 30)])
    s.fill(head, hexc('6a2014')); s.fill(s.poly([(cx - 6, 24), (cx + 6, 24), (cx, 34)]), hexc('4a140c'))  # 주둥이
    for sg in (-1, 1):  # 뿔 왕관
        s.fill(s.poly([(cx + sg * 6, 10), (cx + sg * 10, 10), (cx + sg * 16, -2)]), hexc('2a0c08'))
        s.glowfill(s.disc(cx + sg * 5, 17, 1.4), hexc('ffe060'), 1.4)
    s.fill(s.poly([(cx - 4, 8), (cx + 4, 8), (cx, -2)]), hexc('2a0c08'))
    s.glowfill(s.disc(cx, 52, 5), hexc('ff3a1a'), 1.3); s.glowfill(s.disc(cx, 52, 2.5), hexc('ffd070'), 1.2)  # 코어
    for sg in (-1, 1):  # 팔과 발톱
        s.fill(s.line([(cx + sg * 20, 40), (cx + sg * 36, 60), (cx + sg * 34, 76)], 4), hexc('5a1a12'))
        for j in range(3): s.fill(s.line([(cx + sg * 34, 76), (cx + sg * (30 + j * 4), 82)]), hexc('e8d8b0'))
    s.lamps += [(cx, 52, 120, hexc('ff5a2a'), 1.0), (cx, 30, 80, hexc('ffa040'), .6)]
    return s


def alexandr():
    """2장 반포 임시 결투장: 알렉산드르 코르네예프. 백금발 올백, 흰 모피 깃의 순백 군복 코트, 얼음 갑주와 서리 창살"""
    s = SC.S['banpo_duel'](); s.t = dict(s.t, amb=.8)
    cx = 205
    s.fill(s.poly([(70, 96), (340, 96), (300, 72), (110, 72)]), hexc('b8d8ec'), .55)  # 얼어붙은 바닥
    s.fill(s.poly([(70, 96), (340, 96), (300, 72), (110, 72)]) & (s.noise(6, 1, 2, seed=3) > .6), hexc('f0fcff'), .6, lit=False)
    for x in (120, 150, 260, 290):  # 만년설 창살
        s.fill(s.poly([(x - 3, 96), (x + 3, 96), (x + 1, 52), (x - 1, 52)]), hexc('c8ecff'), .9); s.glowfill(s.line([(x, 54), (x, 94)]), hexc('ffffff'), .5)
    coat = s.poly([(cx - 22, 96), (cx - 16, 40), (cx - 12, 30), (cx + 12, 30), (cx + 16, 40), (cx + 22, 96)])
    s.fill(coat, hexc('f0f0f4')); s.fill(coat & (s.X > cx + 4), hexc('c8ccd8'))
    s.fill(s.rect(cx - 1, 34, cx + 1, 80), hexc('b8a060'))  # 금 단추 줄
    for y in range(40, 78, 8): s.fill(s.disc(cx - 4, y, .9) | s.disc(cx + 4, y, .9), hexc('d8b860'))
    s.fill(s.poly([(cx - 16, 34), (cx + 16, 34), (cx + 13, 28), (cx - 13, 28)]) & (s.noise(1, 1, 1, seed=2) > .2), hexc('ffffff'))  # 흰 모피 깃
    s.fill(s.rect(cx - 2, 24, cx + 2, 29), hexc('e8ccbc'))  # 목
    s.fill(s.poly([(cx - 5, 15), (cx + 5, 15), (cx + 5, 22), (cx + 2, 26), (cx - 2, 26), (cx - 5, 22)]), hexc('f0d8c8'))  # 얼굴
    s.fill(s.poly([(cx - 6, 17), (cx - 5, 12), (cx, 10), (cx + 5, 12), (cx + 6, 17), (cx + 5, 15), (cx - 5, 15)]), hexc('ecdcb0'))  # 백금발 올백
    s.fill(s.line([(cx - 4, 12), (cx + 4, 11)]), hexc('fff4d8'), .8)
    s.glowfill(s.rect(cx - 3, 21, cx - 1, 22) | s.rect(cx + 1, 21, cx + 3, 22), hexc('8ad8ff'), 1.2)  # 담청색 눈
    for sg in (-1, 1):  # 얼음 갑주 어깨, 들어 올린 오른손
        s.fill(s.poly([(cx + sg * 12, 30), (cx + sg * 22, 32), (cx + sg * 24, 40), (cx + sg * 14, 38)]), hexc('a8e0ff'), .9)
    s.fill(s.line([(cx + 16, 38), (cx + 28, 30), (cx + 32, 18)], 3), hexc('e8e8f0'))
    s.glowfill(s.disc(cx + 32, 16, 3), hexc('c8f4ff'), 1.4)
    s.fill(s.line([(cx - 16, 38), (cx - 22, 60)], 3), hexc('e8e8f0'))
    for _ in range(80):  # 눈발
        x, y = s.rng.integers(0, W), s.rng.integers(0, H); s.fill(s.rect(x, y, x + 1, y + 1), hexc('f4faff'), .8, lit=False)
    s.lamps += [(cx + 32, 16, 80, hexc('a8e8ff'), .9), (cx, 60, 60, hexc('c8f0ff'), .4)]
    return s


def crown_herald():
    """3장 흑야 옥션 무대: 탐식하는 왕관의 사자. 가면 기사가 왕관 조각을 삼켜 괴물이 됐다. 가슴의 입, 은 식기 이빨, 머리에 박힌 왕관"""
    s = SC.S['stage'](); s.t = dict(s.t, amb=.55)
    cx = 205
    s.rgb += (np.clip(1 - np.hypot((s.X - cx) / 1.8, s.Y - 46) / 80, 0, 1) ** 1.5)[..., None] * hexc('c83a3a') * .35  # 붉은 안개
    for x in (90, 320):  # 손님 구역을 막은 검은 막
        m = s.poly([(x - 26, 90), (x - 20, 20), (x + 20, 20), (x + 26, 90)])
        s.fill(m, hexc('0a0408'), .85, lit=False); s.glowfill(s.line([(x - 20, 20), (x + 20, 20)]), hexc('a03050'), .6)
    body = s.poly([(cx - 34, 96), (cx - 30, 36), (cx - 20, 22), (cx + 20, 22), (cx + 30, 36), (cx + 34, 96)])
    s.fill(body, hexc('1a1018')); s.fill(body & (s.X < cx - 10), hexc('2a1a26'))
    s.fill(body & (s.Y.astype(int) % 7 == 0), hexc('3a2a34'), .6)  # 갑옷 이음매
    mouth = ((s.X - cx) / 14) ** 2 + ((s.Y - 54) / 9) ** 2 < 1  # 가슴의 입
    s.fill(mouth, hexc('3a0610'), lit=False); s.glowfill(mouth & ((s.X - cx) ** 2 / 100 + (s.Y - 54) ** 2 / 30 < 1), hexc('ff3a4a'), .5)
    for k in range(9):  # 은 식기 이빨: 포크·나이프·숟가락
        x = cx - 12 + k * 3
        s.fill(s.poly([(x - 1, 46), (x + 1, 46), (x, 51)]), hexc('e8ecf4'), lit=False); s.fill(s.poly([(x - 1, 62), (x + 1, 62), (x, 57)]), hexc('d8dce4'), lit=False)
    mask = s.poly([(cx - 10, 22), (cx - 11, 10), (cx, 6), (cx + 11, 10), (cx + 10, 22), (cx, 26)])  # 흰 가면 머리
    s.fill(mask, hexc('f0ece4')); s.fill(mask & (s.X > cx + 3), hexc('c8c4bc'))
    s.fill(s.rect(cx - 6, 14, cx - 2, 15) | s.rect(cx + 2, 14, cx + 6, 15), hexc('0a0408'), lit=False)
    s.fill(s.line([(cx + 4, 6), (cx - 2, 26)]), hexc('6a5a50'), .8)  # 가면의 금
    for j in range(5):  # 박힌 왕관
        x = cx - 10 + j * 5; s.fill(s.poly([(x - 2, 6), (x + 2, 6), (x, 0 - (j % 2) * 2)]), hexc('d8a848'))
    s.fill(s.rect(cx - 11, 5, cx + 11, 7), hexc('b8882a')); s.glowfill(s.disc(cx, 4, 1.4), hexc('60ffd0'), 1.3)  # 왕관 핵
    for sg in (-1, 1):  # 길게 늘어난 팔, 손 대신 은 포크
        s.fill(s.line([(cx + sg * 28, 34), (cx + sg * 52, 50), (cx + sg * 60, 74)], 3), hexc('1a1018'))
        for j in range(3): s.fill(s.line([(cx + sg * (58 + j * 2), 74), (cx + sg * (58 + j * 2), 84)]), hexc('e8ecf4'))
    s.lamps += [(cx, 54, 70, hexc('ff3a4a'), .9), (cx, 4, 40, hexc('60ffd0'), .6)]
    return s


def scorpion_swarm():
    """5장 모래 회랑: 모래 전갈 떼. 모래에서 솟는 사암빛 전갈들, 가운데 큰 놈 꼬리 끝이 호박색으로 빛난다"""
    s = SC.S['sand_corridor'](); s.t = dict(s.t, amb=.5)
    def scorp(cx, cy, sc, big=False):
        col = hexc('2e1c0e') if not big else hexc('1e1008')
        s.fill(((s.X - cx) / (9 * sc)) ** 2 + ((s.Y - cy) / (4 * sc)) ** 2 < 1, col)
        s.fill((((s.X - cx) / (9 * sc)) ** 2 + ((s.Y - cy) / (4 * sc)) ** 2 < 1) & ((s.X - cx).astype(int) % max(2, int(3 * sc)) == 0), col * .7)
        for sg in (-1, 1):
            for j in range(3): s.fill(s.line([(cx + sg * (2 + j * 3) * sc, cy + 2 * sc), (cx + sg * (5 + j * 3) * sc, cy + 6 * sc)]), col * .8)
            s.fill(s.line([(cx + sg * 7 * sc, cy - 1 * sc), (cx + sg * 12 * sc, cy - 3 * sc)], max(1, int(sc))), col)
            s.fill(s.disc(cx + sg * 13 * sc, cy - 3 * sc, 2 * sc), col * 1.1)  # 집게
        tail = [(cx - 8 * sc, cy), (cx - 13 * sc, cy - 6 * sc), (cx - 12 * sc, cy - 13 * sc), (cx - 6 * sc, cy - 16 * sc)]
        s.fill(s.line(tail, max(1, int(1.6 * sc))), col)
        s.glowfill(s.disc(tail[-1][0] + 1 * sc, tail[-1][1] + 1, 1.4 * sc), hexc('ffb040'), 1.2 if big else .8)
        s.fill((((s.X - cx) / (9 * sc)) ** 2 + ((s.Y - cy + 1.5 * sc) / (3 * sc)) ** 2 < 1) & (s.Y < cy - 2 * sc), hexc('c8904a'), .55, lit=False)  # 등껍질 윤
        if big: s.lamps.append((tail[-1][0], tail[-1][1], 50, hexc('ffb040'), .8))
    for k, (x, y, sc) in enumerate(((90, 88, 1.4), (140, 80, 1.0), (300, 86, 1.4), (350, 94, 1.6), (255, 78, .9), (50, 96, 1.5), (375, 78, 1.0))):
        scorp(x, y, sc)
    scorp(205, 74, 3.0, big=True)
    s.fill(s.rect(0, 92, W, H) & (s.noise(30, 2, 2, seed=8) > .45), hexc('d8b070'), .6)  # 솟구친 모래
    for _ in range(60):
        x, y = s.rng.integers(0, W), s.rng.integers(50, 100); s.fill(s.rect(x, y, x + 1, y + 1), hexc('e8c88a'), .7, lit=False)
    return s


def oblivion_scribe():
    """5장 서고: 망각의 서기관. 키 큰 마른 형체, 얼굴 대신 빈 석판, 양손 깃펜이 공중의 이름을 지운다"""
    s = SC.S['scribe_library'](); s.t = dict(s.t, amb=.48)
    cx = 205
    robe = s.poly([(cx - 22, 100), (cx - 14, 30), (cx - 8, 22), (cx + 8, 22), (cx + 14, 30), (cx + 22, 100)])
    s.fill(robe, hexc('d8c8a0')); s.fill(robe & (s.X > cx + 4), hexc('b8a47c'))
    s.fill(robe & (s.Y.astype(int) % 9 == 0), hexc('8a7a5a'), .6)  # 붕대처럼 감긴 천
    glyphs = SC.glyphs; glyphs(s, cx - 10, 40, cx + 10, 90, col='5a4020', seed=31, k=.5)
    face = s.rect(cx - 8, 2, cx + 8, 22); s.fill(face, hexc('a8885a')); s.fill(s.rect(cx - 7, 3, cx + 7, 21), hexc('c8a870'))  # 빈 석판 얼굴
    s.fill(s.line([(cx - 5, 8), (cx + 5, 16)]) | s.line([(cx + 5, 8), (cx - 5, 16)]), hexc('6a4a24'), .5)  # 지워진 자국
    for sg in (-1, 1):  # 너무 긴 팔과 깃펜
        s.fill(s.line([(cx + sg * 12, 30), (cx + sg * 34, 40), (cx + sg * 48, 30)], 2), hexc('d8c8a0'))
        s.fill(s.line([(cx + sg * 48, 30), (cx + sg * 56, 14)], 1), hexc('f4f0e8')); s.fill(s.poly([(cx + sg * 54, 18), (cx + sg * 60, 8), (cx + sg * 57, 20)]), hexc('f4f0e8'))
    for k in range(14):  # 공중에서 지워지는 이름들
        x = cx - 70 + k * 10 + (k % 3) * 2; y = 10 + (k * 7) % 26
        if abs(x - cx) < 20: continue
        a = .9 - (abs(x - cx) / 90)
        s.glowfill(s.rect(x, y, x + 6, y + 1), hexc('ffd890'), max(.2, a))
        s.fill(s.rect(x + 3, y, x + 6, y + 1), hexc('2a1a0a'), .6, lit=False)
    for x in (110, 300):  # 닻: 이름이 적힌 두루마리 기둥
        s.fill(s.rect(x - 6, 40, x + 6, 96), hexc('e8d8b0')); s.fill(s.rect(x - 8, 36, x + 8, 40) | s.rect(x - 8, 94, x + 8, 98), hexc('8a6a3a'))
        glyphs(s, x - 5, 44, x + 5, 92, col='3a2410', seed=x, k=.7); s.glowfill(s.rect(x - 6, 40, x + 6, 96), hexc('ffd890'), .2)
        s.lamps.append((x, 60, 40, hexc('ffd890'), .5))
    s.lamps += [(cx, 12, 60, hexc('ffe0a0'), .6)]
    return s


def aged_heart():
    """6장 시식실: 숙성된 미궁의 심장. 벽에 박힌 거대한 심장, 숙성 옹기 관이 두 줄로 꽂혀 박동한다"""
    s = SC.S['tasting_room'](); s.t = dict(s.t, amb=.45)
    cx, cy = 205, 44
    heart = ((s.X - cx) / 40) ** 2 + ((s.Y - cy) / 34) ** 2 < 1
    s.fill(heart, hexc('5a1012')); s.fill(heart & (s.noise(6, 6, 3, seed=4) > .52), hexc('8a2a1e'), .9)
    s.fill(heart & (s.noise(10, 10, 2, seed=7) > .7), hexc('c84a2a'), .7)
    for k in range(6):  # 혈관
        a = -2.6 + k * .5; s.fill(s.line([(cx + np.cos(a) * 10, cy + np.sin(a) * 8), (cx + np.cos(a) * 36, cy + np.sin(a) * 30)], 1), hexc('2a0606'), .8)
    s.glowfill(((s.X - cx) / 12) ** 2 + ((s.Y - cy - 2) / 10) ** 2 < 1, hexc('ffb040'), .9)  # 호박색 핵
    for sg in (-1, 1):  # 닻: 옹기에서 뻗은 관 둘
        x = cx + sg * 120
        SC.jar(s, x, 96, 26, '6a3a20')
        s.fill(s.line([(x, 68), (x - sg * 30, 40), (cx + sg * 38, cy)], 3), hexc('8a5a2a'))
        s.glowfill(s.line([(x, 68), (x - sg * 30, 40), (cx + sg * 38, cy)], 1), hexc('ffa040'), .6)
        s.lamps.append((x, 80, 40, hexc('ff9040'), .6))
    s.fill(s.poly([(cx - 30, 70), (cx + 30, 70), (cx + 16, 82), (cx - 16, 82)]), hexc('3a0a0a'))  # 아래로 열린 입
    for k in range(7): x = cx - 18 + k * 6; s.fill(s.poly([(x - 2, 70), (x + 2, 70), (x, 76)]), hexc('e8dcc0'))
    s.lamps += [(cx, cy, 110, hexc('ff8040'), 1.0)]
    return s


def sous_chef():
    """7장 인천항 보세 창고: 흰 가면 수셰프. 반쪽 가면, 높은 조리모, 허리에 식칼 여섯, 양손에 식칼"""
    s = SC.S['warehouse'](); s.t = dict(s.t, amb=.42)
    cx = 205
    body = s.poly([(cx - 20, 98), (cx - 16, 44), (cx - 22, 38), (cx + 22, 38), (cx + 16, 44), (cx + 20, 98)])
    s.fill(body, hexc('e8e6e0')); s.fill(body & (s.X > cx + 6), hexc('c8c6c0'))
    s.fill(s.poly([(cx - 14, 52), (cx + 14, 52), (cx + 18, 98), (cx - 18, 98)]), hexc('f4f2ec'))  # 긴 앞치마
    s.fill(s.poly([(cx - 14, 52), (cx + 14, 52), (cx + 18, 98), (cx - 18, 98)]) & (s.noise(5, 5, 2, seed=3) > .66), hexc('1a1a20'), .7)  # 검은 얼룩
    for k in range(6): x = cx - 15 + k * 6; s.fill(s.rect(x, 50, x + 1, 58), hexc('b8c0c8')); s.fill(s.rect(x - .5, 46, x + 1.5, 50), hexc('2a2a30'))  # 허리 칼
    s.fill(s.disc(cx, 30, 9), hexc('e8c8a8'))  # 얼굴
    s.fill(s.rect(cx - 9, 21, cx + 9, 31), hexc('f8f8f4'))  # 반쪽 가면 (눈까지)
    s.fill(s.rect(cx - 6, 26, cx - 2, 28) | s.rect(cx + 2, 26, cx + 6, 28), hexc('0a0a10'))
    s.fill(s.rect(cx - 3, 34, cx + 3, 35), hexc('8a3a2a'))  # 웃는 입
    s.fill(s.rect(cx - 8, 6, cx + 8, 21), hexc('f8f8f4')); s.fill(s.disc(cx - 5, 7, 4) | s.disc(cx + 5, 7, 4) | s.disc(cx, 5, 4), hexc('f8f8f4'))  # 조리모
    for sg in (-1, 1):
        s.fill(s.line([(cx + sg * 20, 42), (cx + sg * 34, 58), (cx + sg * 44, 50)], 3), hexc('e8e6e0'))
        s.fill(s.line([(cx + sg * 44, 50), (cx + sg * 60, 34)], 2), hexc('d8e0e8')); s.glowfill(s.line([(cx + sg * 46, 48), (cx + sg * 60, 34)]), hexc('ffffff'), .6)
        s.fill(s.line([(cx + sg * 58, 36), (cx + sg * 60, 34)]), hexc('0a0a10'), .9)  # 칼끝의 검은 가루
    for x in (110, 300, 150, 260): s.people([(x, 98, 1.4)], col='e0e0e6'); s.fill(s.disc(x, 86, 2), hexc('f8f8f8'))  # 흰 가면들
    s.lamps += [(cx, 20, 80, hexc('e8f8f0'), .8)]
    return s


def spilled_course():
    """8장 여의도: 흘러내린 전채. 저절로 일어선 흰 식탁보, 이빨 같은 레이스, 매달린 은 접시들"""
    s = SC.S['festival'](); s.t = dict(s.t, amb=.5)
    cx = 205
    n = s.noise(4, 8, 2, seed=8)
    cloth = s.poly([(cx - 26, 22), (cx + 26, 22), (cx + 44, 96), (cx - 44, 96)]) & ~((s.Y > 90) & (n > .5))
    s.fill(cloth, s.vgrad([(20, hexc('f4f4fa')), (96, hexc('b8b8c8'))]))
    for k in range(6): x = cx - 30 + k * 12; s.fill(s.line([(cx - 20 + k * 8, 24), (x, 96)]) & cloth, hexc('9a9aac'), .5)  # 주름
    s.fill(s.rect(cx - 26, 20, cx + 26, 24), hexc('e8e8f0'))
    for x in range(int(cx - 44), int(cx + 44), 4): s.fill(s.poly([(x, 94), (x + 4, 94), (x + 2, 99)]), hexc('f4f4fa'))  # 이빨 레이스
    s.fill(((s.X - cx) / 12) ** 2 + ((s.Y - 40) / 6) ** 2 < 1, hexc('12121c'))  # 식탁보 한가운데 어두운 구멍
    for k in range(8):  # 매달린 은 접시
        a = k / 8 * 2 * np.pi; x = cx + np.cos(a) * 62; y = 50 + np.sin(a) * 22
        s.fill(s.line([(cx + np.cos(a) * 26, 50 + np.sin(a) * 10), (x, y)]), hexc('e0e0e8'), .6, lit=False)
        s.fill(((s.X - x) / 7) ** 2 + ((s.Y - y) / 3) ** 2 < 1, hexc('c8ccd8')); s.fill(((s.X - x) / 4) ** 2 + ((s.Y - y) / 1.6) ** 2 < 1, hexc(['6a8a5a', 'f0d060', 'f4f4f8', 'e8a040'][k % 4]))
        s.glowfill(s.disc(x - 3, y - 1, .8), hexc('ffffff'), .8)
    s.lamps += [(cx, 50, 110, hexc('e8ecff'), .7)]
    return s


def false_table():
    """9장 첫눈: 한강 위의 거짓된 식탁. 흰 식탁보를 두른 얼굴 없는 형상, 얼굴 자리에 은 쟁반, 그 위에 금빛으로 익는 눈"""
    s = SC.S['false_table_river'](); s.t = dict(s.t, amb=.5); s.nosnow = False
    cx = 205
    body = s.poly([(cx - 40, 92), (cx - 24, 34), (cx - 14, 26), (cx + 14, 26), (cx + 24, 34), (cx + 40, 92)])
    s.fill(body, s.vgrad([(26, hexc('f4f2f8')), (92, hexc('c8c4d4'))]))
    for k in range(7): s.fill(s.line([(cx - 14 + k * 5, 30), (cx - 36 + k * 12, 92)]) & body, hexc('a8a4b8'), .5)
    for sg in (-1, 1):  # 식탁보 소매 같은 팔, 끝에 포크와 나이프
        s.fill(s.line([(cx + sg * 22, 40), (cx + sg * 50, 56), (cx + sg * 66, 48)], 4), hexc('e8e6f0'))
        s.fill(s.line([(cx + sg * 66, 48), (cx + sg * 76, 26)], 2), hexc('d8dce8'))
        if sg < 0:
            for d in (-2, 0, 2): s.fill(s.line([(cx - 76 + d, 26), (cx - 77 + d, 20)]), hexc('d8dce8'))  # 포크
        else: s.fill(s.poly([(cx + 74, 28), (cx + 78, 28), (cx + 80, 16), (cx + 76, 18)]), hexc('e8ecf4'))  # 나이프
    tray = ((s.X - cx) / 18) ** 2 + ((s.Y - 20) / 7) ** 2 < 1  # 얼굴 자리의 은 쟁반
    s.fill(tray, hexc('c8ccd8')); s.fill(((s.X - cx) / 15) ** 2 + ((s.Y - 20) / 5) ** 2 < 1, hexc('e0e4ec'))
    s.fill(tray & (s.noise(30, 30, 1, seed=6) > .5) & (s.Y < 20), hexc('ffd060'), .9)  # 금빛으로 익는 눈
    s.glowfill(((s.X - cx) / 10) ** 2 + ((s.Y - 18) / 3) ** 2 < 1, hexc('ffd070'), .7)
    for k in range(12):  # 줄지은 의자들이 이쪽을 본다
        t = k / 12; x = 40 + t * 330; y = 74 + abs(t - .5) * 16
        if abs(x - cx) > 46: s.fill(s.rect(x - 3, y - 7, x + 3, y), hexc('d8d4e0')); s.fill(s.rect(x - 3, y - 2, x + 3, y), hexc('a8a4b8'))
    s.lamps += [(cx, 20, 120, hexc('ffd070'), .9)]
    return s


def zero_hunger():
    """10장 가슴 안쪽 부엌: 제0의 허기. 바닥에 고인 검은 국물이 일어선 입, 이빨 일곱 줄"""
    s = SC.S['heart_table'](); s.t = dict(s.t, amb=.55)
    cx = 205
    n = s.noise(6, 4, 2, seed=11)
    blob = (((s.X - cx) / 70) ** 2 + ((s.Y - 70) / 30) ** 2 + (n - .5) * .5 < 1) & (s.Y < 99)
    s.fill(blob, hexc('0c0a10')); s.fill(blob & (n > .62), hexc('2a1e2a'), .8)
    mouth = ((s.X - cx) / 46) ** 2 + ((s.Y - 66) / 14) ** 2 < 1
    s.fill(mouth, hexc('3a0e16'))
    for row in range(7):  # 이빨 일곱 줄
        y0 = 53 + row * 3.6; w = 44 - abs(row - 3) * 5
        for x in range(int(cx - w), int(cx + w), 5):
            up = row < 4
            tri = s.poly([(x, y0), (x + 4, y0), (x + 2, y0 + (3 if up else -3))])
            s.fill(tri & mouth, hexc('f0e8dc'))
    s.glowfill(s.disc(cx, 66, 4), hexc('ff4060'), .4)
    for k in range(5): s.fill(s.line([(cx - 60 + k * 30, 96), (cx - 50 + k * 26, 84)], 2), hexc('0c0a10'), .9)  # 흘러내린 국물 발
    s.lamps += [(cx, 66, 60, hexc('ff6070'), .4)]
    return s


def stair_maitre():
    """11장 여섯 번째 층참: 흰 장갑의 급사장. 검은 연미복, 냅킨 얼굴, 칼날 같은 은 쟁반, 시종 둘"""
    s = SC.S['stair_marble'](); s.t = dict(s.t, amb=.8)
    cx = 205
    body = s.poly([(cx - 14, 98), (cx - 12, 40), (cx - 18, 34), (cx + 18, 34), (cx + 12, 40), (cx + 14, 98)])
    s.fill(body, hexc('121216')); s.fill(s.poly([(cx - 3, 34), (cx + 3, 34), (cx, 60)]), hexc('f4f4f8'))  # 셔츠
    s.fill(s.poly([(cx - 12, 70), (cx - 18, 99), (cx - 8, 99)]) | s.poly([(cx + 12, 70), (cx + 18, 99), (cx + 8, 99)]), hexc('121216'))  # 연미복 꼬리
    s.fill(s.rect(cx - 2, 36, cx + 2, 38), hexc('121216'))  # 나비넥타이
    s.fill(s.rect(cx - 8, 14, cx + 8, 32), hexc('f4f4f8')); s.fill(s.poly([(cx - 9, 14), (cx + 9, 14), (cx, 8)]), hexc('ffffff'))  # 접힌 냅킨 얼굴
    s.fill(s.line([(cx - 6, 20), (cx + 6, 26)]), hexc('c8c8d4'), .7)
    s.fill(s.line([(cx - 16, 40), (cx - 30, 54), (cx - 24, 66)], 3), hexc('121216')); s.fill(s.disc(cx - 24, 68, 3), hexc('ffffff'))  # 흰 장갑
    s.fill(s.line([(cx + 16, 40), (cx + 34, 48)], 3), hexc('121216')); s.fill(s.disc(cx + 36, 48, 3), hexc('ffffff'))
    tray = ((s.X - (cx + 52)) / 22) ** 2 + ((s.Y - 44) / 4) ** 2 < 1
    s.fill(tray, hexc('c8ccd8')); s.glowfill(tray & (s.Y > 45), hexc('ffffff'), .9)
    for x in (130, 290): s.people([(x, 98, 1.8)], col='16161a'); s.fill(s.disc(x, 83, 2.6), hexc('f4f4f8')); s.fill(s.rect(x + 3, 88, x + 12, 89), hexc('d8dce8'))
    s.lamps += [(cx + 52, 44, 70, hexc('f0f4ff'), .6)]
    return s


def sommelier():
    """12장 연회장: 소믈리에 마르셀 오베르. 검은 조끼, 은 포도송이 배지, 공중에 선 포도주 칼날"""
    s = SC.S['banquet_hall'](); s.t = dict(s.t, amb=.55)
    cx = 205
    body = s.poly([(cx - 14, 98), (cx - 12, 44), (cx - 16, 38), (cx + 16, 38), (cx + 12, 44), (cx + 14, 98)])
    s.fill(body, hexc('f0ece4')); s.fill(s.poly([(cx - 12, 44), (cx + 12, 44), (cx + 11, 80), (cx - 11, 80)]), hexc('1a1418'))  # 검은 조끼
    s.fill(s.rect(cx - 14, 80, cx + 14, 98), hexc('1a1418'))  # 긴 앞치마
    s.fill(s.disc(cx - 6, 52, 1.6) | s.disc(cx - 4, 54, 1.4) | s.disc(cx - 8, 54, 1.4), hexc('d8dce8'))  # 은 포도송이
    s.fill(s.disc(cx, 28, 8), hexc('e4c4a4')); s.fill(s.poly([(cx - 9, 24), (cx + 9, 24), (cx + 8, 18), (cx, 16), (cx - 8, 18)]), hexc('3a2a20'))  # 얼굴, 넘긴 머리
    s.fill(s.rect(cx - 5, 27, cx - 2, 28) | s.rect(cx + 2, 27, cx + 5, 28), hexc('1a1418')); s.fill(s.line([(cx - 3, 32), (cx + 3, 31)]), hexc('8a3a3a'))
    s.fill(s.line([(cx - 14, 44), (cx - 28, 56), (cx - 26, 40)], 3), hexc('f0ece4')); s.fill(s.disc(cx - 26, 38, 2.6), hexc('ffffff'))  # 흰 장갑
    s.fill(s.rect(cx - 28, 24, cx - 24, 38), hexc('2a4a2a')); s.fill(s.rect(cx - 27, 20, cx - 25, 24), hexc('2a4a2a'))  # 병
    s.fill(s.line([(cx + 14, 44), (cx + 30, 52)], 3), hexc('f0ece4')); s.fill(s.disc(cx + 31, 52, 2.4), hexc('e4c4a4'))  # 맨손
    blade = s.poly([(cx + 34, 50), (cx + 40, 46), (cx + 92, 14), (cx + 86, 22)])
    s.fill(blade, hexc('8a0e1e')); s.glowfill(blade & (s.noise(20, 20, 1, seed=3) > .6), hexc('ff4050'), .6)  # 포도주 칼날
    for k in range(9): s.fill(s.disc(cx + 40 + k * 6, 60 + (k % 3) * 3, 1), hexc('a8101e'), .9)
    s.lamps += [(cx + 60, 32, 80, hexc('ff5060'), .5)]
    return s


def rian():
    """13장 최종전: 만찬의 설계자 리안 드 발루아. 은백발, 순백 연미복, 진홍 크라바트, 가느다란 은 검. 등 뒤로 검은 입이 피어오른다"""
    s = SC.S['banquet_hall'](); s.t = dict(s.t, amb=.5)
    cx = 205
    n = s.noise(5, 5, 2, seed=21)
    void = (((s.X - cx) / 120) ** 2 + ((s.Y - 30) / 40) ** 2 + (n - .5) * .6 < 1) & (s.Y < 70)
    s.fill(void, hexc('08060c'), .9, lit=False)
    vm = ((s.X - cx) / 80) ** 2 + ((s.Y - 22) / 10) ** 2 < 1
    s.fill(vm, hexc('2a0a14'), .9)
    for x in range(int(cx - 74), int(cx + 74), 6):
        s.fill(s.poly([(x, 13), (x + 5, 13), (x + 2.5, 19)]) & vm, hexc('e8e0d4'), .8); s.fill(s.poly([(x + 2, 31), (x + 7, 31), (x + 4.5, 25)]) & vm, hexc('e8e0d4'), .8)
    body = s.poly([(cx - 13, 98), (cx - 11, 46), (cx - 16, 40), (cx + 16, 40), (cx + 11, 46), (cx + 13, 98)])
    s.fill(body, hexc('f8f6f2')); s.fill(body & (s.X > cx + 4), hexc('dcd8d2'))
    s.fill(s.poly([(cx - 11, 72), (cx - 20, 99), (cx - 8, 99)]) | s.poly([(cx + 11, 72), (cx + 20, 99), (cx + 8, 99)]), hexc('f0ece6'))  # 연미복 꼬리
    s.fill(s.poly([(cx - 4, 40), (cx + 4, 40), (cx + 2, 50), (cx - 2, 50)]), hexc('b01828'))  # 진홍 크라바트
    s.fill(s.disc(cx + 6, 46, 1.4), hexc('ffd060'))  # 금 문장
    s.fill(s.disc(cx, 30, 8), hexc('f0dcc8'))
    hair = s.poly([(cx - 10, 26), (cx - 9, 20), (cx, 17), (cx + 9, 20), (cx + 10, 26), (cx + 12, 42), (cx + 8, 40), (cx + 7, 28), (cx - 7, 28), (cx - 8, 40), (cx - 12, 42)])
    s.fill(hair, hexc('e8e8f0')); s.glowfill(hair & (s.X < cx), hexc('ffffff'), .3)
    s.fill(s.rect(cx - 5, 29, cx - 2, 30) | s.rect(cx + 2, 29, cx + 5, 30), hexc('c01020')); s.glowfill(s.rect(cx - 5, 29, cx - 2, 30) | s.rect(cx + 2, 29, cx + 5, 30), hexc('ff2030'), .6)  # 적안
    s.fill(s.line([(cx + 3, 34), (cx + 1, 35)]), hexc('a85858'))
    s.fill(s.line([(cx + 15, 44), (cx + 30, 56)], 3), hexc('f8f6f2')); s.fill(s.disc(cx + 31, 57, 2.4), hexc('ffffff'))
    s.fill(s.line([(cx + 32, 57), (cx + 86, 54)], 1), hexc('e8ecf4')); s.glowfill(s.line([(cx + 40, 57), (cx + 86, 54)]), hexc('ffffff'), .7)  # 은 검
    s.fill(s.line([(cx - 15, 44), (cx - 24, 62), (cx - 18, 74)], 3), hexc('f8f6f2')); s.fill(s.rect(cx - 20, 74, cx - 16, 96), hexc('c8ccd8'))  # 은 칼집
    s.lamps += [(cx, 40, 60, hexc('ffe8d0'), .25), (cx, 22, 90, hexc('ff3040'), .35)]
    return s


# ===== 20차 새 데모 Part 1 =====
def beetle_king():
    """1장 마나리아 지하 주차장: 흰 껍질의 갑충왕, 왕관 같은 뿔"""
    s = SC.S['parking_b3'](); s.t = dict(s.t, amb=.5)
    cx = 205
    shell = ((s.X - cx) / 70) ** 2 + ((s.Y - 70) / 30) ** 2 < 1
    s.fill(shell & (s.Y < 92), hexc('e8e4dc')); s.fill(shell & (s.Y < 92) & (s.X > cx + 2), hexc('c8c0b4'))
    s.fill(s.rect(cx - 1, 42, cx + 1, 92) & shell, hexc('8a8478'))
    s.fill(s.rect(cx - 66, 70, cx + 66, 72) & shell, hexc('a8a094'), .6)
    head = ((s.X - cx) / 22) ** 2 + ((s.Y - 40) / 12) ** 2 < 1; s.fill(head, hexc('d8d0c4'))
    for dx, h in ((-14, 18), (-6, 26), (0, 32), (6, 26), (14, 18)): s.fill(s.poly([(cx + dx - 3, 34), (cx + dx, 34 - h), (cx + dx + 3, 34)]), hexc('f4f0e8'))  # 왕관 뿔
    s.fill(s.disc(cx - 9, 42, 2.5) | s.disc(cx + 9, 42, 2.5), hexc('1a0a0a')); s.glowfill(s.disc(cx - 9, 42, 1.2) | s.disc(cx + 9, 42, 1.2), hexc('ff4040'), .9)
    for sg in (-1, 1):
        for k in range(3): s.fill(s.line([(cx + sg * 50, 74 + k * 6), (cx + sg * (78 + k * 6), 82 + k * 4), (cx + sg * (88 + k * 6), 96)], 2), hexc('6a6258'))
    s.fill(s.rect(cx - 8, 56, cx + 8, 60), hexc('1a1a1a')); s.fill(s.rect(cx - 6, 57, cx - 1, 59), hexc('f4f4f4')); s.fill(s.rect(cx + 1, 57, cx + 6, 59), hexc('1a1a1a'))  # 흑백 인장
    s.lamps.append((cx, 50, 90, hexc('e8f0ff'), .5))
    return s


def veil_raiders():
    """2장 판도라 옥션: 흑백 가면의 습격조 조장과 둘"""
    s = SC.S['auction_hall'](); s.t = dict(s.t, amb=.75)
    for cx, k, mk in ((140, .8, 0), (270, .8, 1), (205, 1.0, 2)):
        b = s.poly([(cx - 16 * k, 96), (cx - 12 * k, 50), (cx - 18 * k, 44), (cx + 18 * k, 44), (cx + 12 * k, 50), (cx + 16 * k, 96)])
        s.fill(b, hexc('16161c')); s.fill(b & (s.X > cx + 4), hexc('0e0e12'))
        hy = 44 - 12 * k; s.fill(s.disc(cx, hy, 9 * k), hexc('16161c'))
        m = s.disc(cx, hy + 1, 7 * k); s.fill(m & (s.X < cx), hexc('f4f4f0')); s.fill(m & (s.X >= cx), hexc('1a1a1a'))
        s.fill(s.disc(cx - 3 * k, hy, 1.2) | s.disc(cx + 3 * k, hy, 1.2), hexc('c83030'))
        if mk == 2:
            s.fill(s.line([(cx + 16, 52), (cx + 40, 66), (cx + 60, 60)], 2), hexc('16161c')); s.fill(s.line([(cx + 60, 60), (cx + 84, 44)], 1), hexc('d8dce8'))
            s.fill(s.poly([(cx - 22, 40), (cx + 22, 40), (cx + 30, 96), (cx - 30, 96)]) & ~b, hexc('2a2a34'), .55)  # 망토
    s.lamps.append((205, 30, 80, hexc('ffd0a0'), .5))
    return s


def marcus_sun():
    """3장 한강 시범 공략 무대: 폭주하는 태양, 둘레의 닻 드론 셋"""
    s = SC.S['nodeul'](); s.t = dict(s.t, amb=.9)
    cx, cy = 205, 34
    s.glowfill(s.disc(cx, cy, 30), hexc('ffb040'), .8); s.fill(s.disc(cx, cy, 20), hexc('fff0b0')); s.glowfill(s.disc(cx, cy, 14), hexc('ffffff'), 1.4)
    for k in range(16):
        a = k * np.pi / 8; s.fill(s.line([(cx + np.cos(a) * 22, cy + np.sin(a) * 22), (cx + np.cos(a) * (34 + (k % 2) * 10), cy + np.sin(a) * (34 + (k % 2) * 10))], 1), hexc('ffd060'), .9)
    s.fill(s.poly([(cx - 3, cy + 6), (cx - 2, cy - 4), (cx + 2, cy - 4), (cx + 3, cy + 6)]), hexc('3a2010'), .6)  # 빛 속 사람 실루엣
    s.fill(s.disc(cx, cy - 7, 2.4), hexc('3a2010'), .6)
    for x, y in ((110, 24), (300, 22), (205, 76)):
        s.fill(s.rect(x - 8, y - 2, x + 8, y + 2), hexc('3a3e4a')); s.fill(s.rect(x - 12, y - 4, x - 6, y - 3) | s.rect(x + 6, y - 4, x + 12, y - 3), hexc('8a8e9a'))
        s.glowfill(s.disc(x, y + 3, 1.5), hexc('ff4040'), .9); s.fill(s.line([(x, y), (cx, cy)]), hexc('ffd890'), .35, lit=False)
    s.lamps.append((cx, cy, 200, hexc('ffd070'), 1.3))
    return s


def twin_colossus():
    """4장 쌍둥이 게이트: 반은 물, 반은 거울인 두 얼굴의 거인"""
    s = SC.S['mirror_city'](); s.t = dict(s.t, amb=.8)
    cx = 205
    body = s.poly([(cx - 60, 100), (cx - 44, 40), (cx - 30, 26), (cx + 30, 26), (cx + 44, 40), (cx + 60, 100)])
    s.fill(body & (s.X < cx), hexc('3a7ab0'), .9); s.fill(body & (s.X >= cx), hexc('c8dcec'))
    s.fill(body & (s.X < cx) & (np.sin(s.Y / 3 + s.X / 9) > .4), hexc('8ac8f0'), .6)
    s.fill(body & (s.X >= cx) & ((s.X.astype(int) + s.Y.astype(int)) % 9 == 0), hexc('ffffff'), .8)
    for sg, col in ((-1, '2a6aa0'), (1, 'b4c8d8')):
        f = s.disc(cx + sg * 12, 18, 11); s.fill(f, hexc(col))
        s.fill(s.disc(cx + sg * 15, 16, 1.6), hexc('ffffff')); s.glowfill(s.disc(cx + sg * 15, 16, 1), hexc('8ae0ff'), 1.0)
        s.fill(s.line([(cx + sg * 50, 44), (cx + sg * 90, 64), (cx + sg * 100, 90)], 5), hexc(col))
    s.fill(s.rect(cx - 1, 8, cx + 1, 100), hexc('e8f4ff'), .8, lit=False)
    for x in (cx - 80, cx + 80): s.glowfill(s.disc(x, 30, 5), hexc('8ae0ff'), 1.2); s.lamps.append((x, 30, 40, hexc('8ae0ff'), .7))  # 두 코어
    return s


def red_mane():
    """5장 콩고 경계선: 불 갈기 자칼 우두머리, 목의 흑백 띠"""
    s = SC.S['congo_border'](); s.t = dict(s.t, amb=.86)
    cx = 205
    body = ((s.X - cx) / 52) ** 2 + ((s.Y - 66) / 16) ** 2 < 1; s.fill(body, hexc('8a4a2a')); s.fill(body & (s.Y > 70), hexc('6a3420'))
    for x in (cx - 36, cx - 20, cx + 22, cx + 38): s.fill(s.rect(x - 3, 74, x + 3, 96), hexc('6a3420'))
    head = s.poly([(cx + 40, 56), (cx + 54, 38), (cx + 82, 44), (cx + 90, 50), (cx + 66, 62)]); s.fill(head, hexc('8a4a2a'))
    s.fill(s.poly([(cx + 54, 38), (cx + 58, 26), (cx + 62, 40)]), hexc('8a4a2a'))
    s.fill(s.disc(cx + 66, 46, 1.5), hexc('ffe060')); s.glowfill(s.disc(cx + 66, 46, 1), hexc('ffd040'), 1.0)
    s.fill(s.poly([(cx + 80, 50), (cx + 90, 50), (cx + 84, 54)]), hexc('f4f0e8'))
    mane = s.poly([(cx - 10, 52), (cx + 10, 30), (cx + 30, 24), (cx + 50, 30), (cx + 52, 46), (cx + 30, 56)])
    s.glowfill(mane, hexc('ff6a20'), 1.1); s.fill(mane & (s.noise(10, 10, 2, seed=3) > .5), hexc('ffd060'), .8)
    s.fill(s.poly([(cx + 36, 52), (cx + 50, 46), (cx + 54, 52), (cx + 40, 58)]), hexc('1a1a1a')); s.fill(s.poly([(cx + 40, 51), (cx + 47, 48), (cx + 49, 52), (cx + 42, 55)]), hexc('f4f4f0'))
    s.fill(s.poly([(cx - 50, 62), (cx - 80, 50), (cx - 84, 56), (cx - 52, 68)]), hexc('8a4a2a'))
    s.lamps.append((cx + 30, 40, 90, hexc('ff7a30'), 1.0))
    return s


def red_lion():
    """5장 침식 게이트: 붉은 사자 은가. 흉터 문양, 황금 동공, 갈기 같은 마력"""
    s = SC.S['red_rift'](); s.t = dict(s.t, amb=.66)
    cx = 205
    aura = ((s.X - cx) / 60) ** 2 + ((s.Y - 40) / 44) ** 2 < 1
    s.fill(aura & (s.noise(6, 6, 2, seed=7) > .45), hexc('ff5a20'), .45, lit=False); s.glowfill(aura & (s.Y < 30), hexc('ff8a30'), .4)
    body = s.poly([(cx - 22, 100), (cx - 18, 50), (cx - 28, 42), (cx + 28, 42), (cx + 18, 50), (cx + 22, 100)])
    s.fill(body, hexc('6a3a24')); s.fill(body & (s.X > cx + 5), hexc('5a2e1c'))
    s.fill(s.poly([(cx - 16, 60), (cx + 16, 60), (cx + 18, 100), (cx - 18, 100)]), hexc('7a3a22'))  # 전투복
    s.fill(s.disc(cx, 32, 10), hexc('8a4a30')); s.fill(s.disc(cx, 28, 10) & (s.Y < 25), hexc('5a2e1c'))  # 민 머리
    for k in range(9):  # 흉터 문양
        y = 36 + k * 6; s.fill(s.line([(cx - 14 + (k % 3) * 4, y), (cx + 2 + (k % 2) * 6, y + 3), (cx + 14, y - 1)]) & (body | s.disc(cx, 32, 10)), hexc('c85a3a'), .9)
    s.fill(s.rect(cx - 6, 30, cx - 2, 32) | s.rect(cx + 2, 30, cx + 6, 32), hexc('ffd040')); s.glowfill(s.rect(cx - 6, 30, cx - 2, 32) | s.rect(cx + 2, 30, cx + 6, 32), hexc('ffe060'), 1.0)
    s.fill(s.rect(cx - 10, 42, cx + 10, 45), hexc('1a1a1a')); s.fill(s.rect(cx - 8, 43, cx, 44), hexc('f4f4f0'))  # 흑백 띠
    for sg in (-1, 1):
        s.fill(s.line([(cx + sg * 26, 46), (cx + sg * 44, 66), (cx + sg * 50, 80)], 4), hexc('6a3a24'))
        for k in range(3): s.fill(s.line([(cx + sg * 50, 80), (cx + sg * (54 + k * 3), 88 + k)]), hexc('f4e8d0'))  # 발톱
    s.lamps += [(cx, 30, 80, hexc('ffd060'), .6), (cx, 60, 120, hexc('ff6a30'), .7)]
    return s


def false_core():
    """6장 등대 꼭대기: 흰 판과 검은 금속으로 엮은 인공 균열 장치, 붉은 코어 넷, 렌즈 옆의 가면"""
    s = SC.S['lighthouse_top'](); s.t = dict(s.t, amb=.5)
    cx = 205
    s.fill(s.rect(cx - 40, 10, cx + 40, 76), hexc('1a1c22'))
    r = np.random.default_rng(6)
    for _ in range(14):
        x, y = cx + r.integers(-36, 30), r.integers(12, 68); s.fill(s.rect(x, y, x + r.integers(6, 12), y + r.integers(4, 9)), hexc('f0f0f4'))
    s.fill(s.disc(cx, 42, 10), hexc('0a0408')); s.glowfill(s.disc(cx, 42, 6), hexc('ff3030'), 1.3)
    for k, x in enumerate((90, 150, 260, 320)):
        s.fill(s.disc(x, 50 + (k % 2) * 6, 7), hexc('8a1a1a')); s.glowfill(s.disc(x, 50 + (k % 2) * 6, 4), hexc('ff4a3a'), 1.1)
        s.fill(s.line([(x, 50 + (k % 2) * 6), (cx, 42)]), hexc('ff4a3a'), .35, lit=False)
    s.lamps += [(cx, 42, 140, hexc('ff3030'), .9)]
    lx = 370  # 렌즈 옆의 가면 사내
    b = s.poly([(lx - 12, 98), (lx - 9, 52), (lx - 14, 46), (lx + 14, 46), (lx + 9, 52), (lx + 12, 98)]); s.fill(b, hexc('1a1a22'))
    s.fill(s.disc(lx, 38, 7), hexc('c8b8a8')); s.fill(s.disc(lx, 38, 7) & (s.X < lx + 1), hexc('f8f8f4'))  # 얼굴 절반 흰 가면
    s.fill(s.disc(lx + 3, 37, 1), hexc('4ac08a'))
    return s


def grey_coats():
    """7장 과천 표본 보관실: 회색 코트 추격조 조장과 둘, 초록 고글, 은색 막대 끝의 회색 연기"""
    s = SC.S['lab_freezer'](); s.t = dict(s.t, amb=.5)
    for cx, k, lead in ((130, .8, False), (285, .8, False), (205, 1.0, True)):
        b = s.poly([(cx - 22 * k, 96), (cx - 13 * k, 52), (cx - 15 * k, 40), (cx - 6 * k, 36), (cx + 6 * k, 36), (cx + 15 * k, 40), (cx + 13 * k, 52), (cx + 22 * k, 96)])
        s.fill(b, hexc('6a6e74')); s.fill(b & (s.X > cx + 4), hexc('4a4e54')); s.fill(s.line([(cx, 40), (cx, 96)]) & b, hexc('3a3e44'))
        for sg in (-1, 1): s.fill(s.line([(cx + sg * 14 * k, 42), (cx + sg * 20 * k, 62), (cx + sg * 16 * k, 72)], 2), hexc('5a5e64'))  # 팔
        hy = 30 - 4 * k; s.fill(s.disc(cx, hy, 6 * k), hexc('3a3a40'))
        s.fill(s.rect(cx - 7 * k, hy - 2 * k, cx + 7 * k, hy + 2 * k), hexc('1a1a1e')); s.glowfill(s.disc(cx - 3.5 * k, hy, 1.6 * k) | s.disc(cx + 3.5 * k, hy, 1.6 * k), hexc('5aff7a'), 1.2)
        s.lamps.append((cx, hy, 26, hexc('5aff7a'), .35))
        if lead:
            s.fill(s.line([(cx + 14, 54), (cx + 34, 66)], 2), hexc('6a6e74')); s.fill(s.line([(cx + 34, 66), (cx + 56, 50)], 1), hexc('d8dce8'))
            for i in range(6): s.fill(s.disc(cx + 58 + i * 3, 46 - i * 4, 3 + i), hexc('9a9ea4'), .45 - i * .05, lit=False)  # 회색 연기
            s.fill(s.rect(cx - 6, hy + 4, cx - 2, hy + 5), hexc('f4f4f4')); s.fill(s.rect(cx - 2, hy + 4, cx + 2, hy + 5), hexc('1a1a1a'))  # 눈 밑 흑백 문신
    s.fill((s.Y > 78) & (s.noise(10, 2, 2, seed=8) > .45), hexc('b8bcc2'), .3, lit=False)
    return s


def seoa_duel():
    """7장 빗속 고가도로: 빛으로 비를 흩는 백은의 사수, 시위에 걸린 화살 셋"""
    s = SC.S['overpass_rain'](); s.t = dict(s.t, amb=.62)
    s.lamps = [l for l in s.lamps if not (abs(l[0] - 200) < 5 and abs(l[1] - 62) < 5)]
    cx = 205
    b = s.poly([(cx - 10, 92), (cx - 8, 52), (cx - 12, 46), (cx + 12, 46), (cx + 8, 52), (cx + 10, 92)])
    s.fill(b, hexc('d8dce8')); s.fill(b & (s.X > cx + 3), hexc('a8b0c4')); s.fill(s.rect(cx - 10, 60, cx + 10, 62), hexc('8a96b8'))
    s.fill(s.disc(cx, 38, 7), hexc('f0dcc8')); s.fill(s.disc(cx, 36, 7) & (s.Y < 37), hexc('2a2228')); s.fill(s.poly([(cx + 4, 34), (cx + 12, 46), (cx + 7, 46)]), hexc('2a2228'))  # 젖은 머리
    bow = (np.abs(np.hypot(s.X - (cx - 30), s.Y - 50) - 30) < 1.2) & (s.X > cx - 6)
    s.glowfill(bow, hexc('f4f8ff'), 1.3); s.fill(s.line([(cx - 4, 22), (cx - 4, 78)]), hexc('ffffff'), .8, lit=False)
    for dy in (-6, 0, 6): s.glowfill(s.line([(cx - 4, 50 + dy), (cx - 60, 46 + dy * 2)]), hexc('ffffff'), 1.2)  # 화살 셋
    for _ in range(120):  # 몸에 닿기 전에 흩어지는 빗방울
        a = s.rng.uniform(0, 2 * np.pi); rr = s.rng.uniform(16, 30); x, y = cx + np.cos(a) * rr, 56 + np.sin(a) * rr * 1.3
        s.glowfill(s.rect(x, y, x + 1, y + 1), hexc('f0f4ff'), .6)
    s.lamps.append((cx - 30, 50, 70, hexc('e8f0ff'), .5))
    return s


def blank_moth():
    """8장 백지의 정원: 글자를 갉아 먹는 흰 좀의 여왕. 날개에 거꾸로 비친 글줄, 입가에 떨어지는 검은 글자 부스러기"""
    s = SC.S['paper_garden'](); s.t = dict(s.t, amb=.62)
    cx, cy = 205, 46
    for sg in (-1, 1):  # 날개 넷
        up = s.poly([(cx, cy), (cx + sg * 30, cy - 34), (cx + sg * 86, cy - 30), (cx + sg * 96, cy - 6), (cx + sg * 40, cy + 6)])
        lo = s.poly([(cx, cy + 4), (cx + sg * 56, cy + 10), (cx + sg * 70, cy + 34), (cx + sg * 36, cy + 42), (cx + sg * 8, cy + 20)])
        for pts in (((cx, cy), (cx + sg * 30, cy - 34), (cx + sg * 86, cy - 30), (cx + sg * 96, cy - 6), (cx + sg * 40, cy + 6)), ((cx, cy + 4), (cx + sg * 56, cy + 10), (cx + sg * 70, cy + 34), (cx + sg * 36, cy + 42), (cx + sg * 8, cy + 20))):
            s.fill(s.poly([(cx + (x - cx) * 1.04 + sg * 1, cy + (y - cy) * 1.06 + 1) for x, y in pts]), hexc('5a564e'))  # 테두리 그림자
        for m, c in ((up, 'f6f4ee'), (lo, 'e8e4da')):
            s.fill(m, hexc(c)); s.fill(m & (s.Y.astype(int) % 4 == 0) & (s.noise(2, 1, 1, seed=sg + 5) > .35), hexc('7a766e'), .55)  # 글줄
            s.fill(m & (np.hypot(s.X - (cx + sg * 64), s.Y - (cy - 16)) < 7), hexc('1a1a1a'))  # 눈알 무늬
        s.fill(s.disc(cx + sg * 64, cy - 16, 3), hexc('f6f4ee'))
    body = ((s.X - cx) / 7) ** 2 + ((s.Y - (cy + 12)) / 26) ** 2 < 1; s.fill(body, hexc('d8d4ca'))
    for k in range(8): s.fill(body & (np.abs(s.Y - (cy - 6 + k * 5)) < .6), hexc('9a968e'))
    s.fill(s.disc(cx, cy - 16, 7), hexc('ece8e0'))
    s.glowfill(s.disc(cx - 3, cy - 17, 1.5) | s.disc(cx + 3, cy - 17, 1.5), hexc('ffffff'), 1.0); s.fill(s.disc(cx - 3, cy - 17, .7) | s.disc(cx + 3, cy - 17, .7), hexc('2a2a2a'))
    for sg in (-1, 1): s.fill(s.line([(cx + sg * 3, cy - 22), (cx + sg * 14, cy - 40), (cx + sg * 22, cy - 42)]), hexc('8a867e'))  # 더듬이
    r = np.random.default_rng(81)
    for _ in range(40):  # 입에서 떨어지는 글자 부스러기
        x, y = cx + r.normal(0, 6), cy - 8 + r.random() * 60
        s.fill(s.rect(x, y, x + 1 + r.integers(0, 2), y + 1), hexc('1a1a1a'), .8, lit=False)
    for x0 in (96, 316):  # 작은 좀들
        for k in range(2):
            x, y = x0 + k * 18, 66 + k * 8
            for sg in (-1, 1): s.fill(s.poly([(x, y), (x + sg * 9, y - 6), (x + sg * 10, y + 2)]), hexc('ece8e0'))
            s.fill(s.disc(x, y, 1.6), hexc('9a968e'))
    s.lamps.append((cx, cy, 120, hexc('fffcf0'), .5))
    return s


def jinho_duel():
    """8장 시계탑 앞: 더 베일 실행대장. 찢어진 입꼬리 흉터, 짙은 회색 코트, 칼 한 자루와 몸에서 뿜는 회색 파동"""
    s = SC.S['clock_tower'](); s.t = dict(s.t, amb=.56)
    cx = 288
    for k in range(4):  # 방출 파동
        ring = np.abs(np.hypot(s.X - cx, (s.Y - 56) * 1.2) - (22 + k * 9)) < .7
        s.fill(ring & (s.noise(3, 3, 1, seed=k) > .4), hexc('5a5a62'), .55 - k * .1, lit=False)
    b = s.poly([(cx - 20, 98), (cx - 12, 52), (cx - 15, 42), (cx - 6, 38), (cx + 6, 38), (cx + 15, 42), (cx + 12, 52), (cx + 22, 98)])
    s.fill(b, hexc('4a4c52')); s.fill(b & (s.X > cx + 3), hexc('3a3c42')); s.fill(s.line([(cx - 1, 42), (cx - 3, 98)]) & b, hexc('2a2c32'))
    s.fill(s.poly([(cx - 20, 98), (cx - 26, 98), (cx - 16, 70)]), hexc('4a4c52'))  # 펄럭이는 코트 자락
    s.fill(s.disc(cx, 30, 7), hexc('d8bca4')); s.fill(s.disc(cx, 27, 7) & (s.Y < 28), hexc('1a1a1e'))
    s.fill(s.poly([(cx - 7, 27), (cx - 9, 34), (cx - 6, 30)]), hexc('1a1a1e'))
    s.fill(s.rect(cx - 4, 29, cx - 2, 30) | s.rect(cx + 2, 29, cx + 4, 30), hexc('2a2a2a'))
    s.fill(s.line([(cx - 3, 34), (cx + 2, 34), (cx + 5, 32)]), hexc('6a2a2a'))  # 비웃는 입
    s.fill(s.line([(cx + 5, 32), (cx + 7, 30)]), hexc('a85a5a'))  # 찢어진 입꼬리 흉터
    s.fill(s.line([(cx - 13, 44), (cx - 26, 60), (cx - 36, 58)], 2), hexc('4a4c52'))
    s.fill(s.line([(cx - 36, 58), (cx - 62, 52)]), hexc('d8dce4')); s.glowfill(s.line([(cx - 40, 57), (cx - 62, 52)]), hexc('f0f4ff'), .7)  # 칼
    s.fill(s.line([(cx + 13, 44), (cx + 20, 62), (cx + 16, 74)], 2), hexc('3a3c42'))
    for k in range(5): s.fill(s.disc(cx + 18 + k * 4, 76 - k * 5, 1.2 + k * .5), hexc('7a7a84'), .4 - k * .06, lit=False)  # 손에서 피는 회색 기운
    return s


def echo_tide():
    """9장 원효대교: 탑의 메아리. 딱정벌레 껍질, 똑같은 팔 둘, 붉은 갈기, 깜박이는 거짓 코어가 한 덩어리"""
    s = SC.S['bridge_night'](); s.t = dict(s.t, amb=.6)
    cx = 205
    s.fill(((s.X - cx) / 43) ** 2 + ((s.Y - 62) / 33) ** 2 < 1, hexc('120e10'))
    body = ((s.X - cx) / 40) ** 2 + ((s.Y - 62) / 30) ** 2 < 1; s.fill(body, hexc('3a3230'))
    shell = body & (s.Y < 60) & (((s.X - cx) / 38) ** 2 + ((s.Y - 50) / 20) ** 2 < 1)
    s.fill(shell, hexc('5a4a2a')); s.fill(shell & (np.abs(s.X - cx) < 1), hexc('2a2218')); s.fill(shell & (s.noise(4, 3, 2, seed=3) > .6), hexc('8a6a3a'), .7)  # 갑충 껍질
    for sg in (-1, 1):  # 똑같은 팔 둘
        s.fill(s.line([(cx + sg * 34, 58), (cx + sg * 56, 40), (cx + sg * 64, 22)], 4), hexc('a8a8b0'))
        s.fill(s.disc(cx + sg * 64, 20, 5), hexc('c8c8d0'))
    mane = (np.hypot(s.X - cx, (s.Y - 46) * 1.3) < 46) & ~body & (s.Y < 62) & (s.noise(6, 4, 2, seed=8) > .45)
    s.fill(mane, hexc('c8401a'), .75); s.glowfill(mane & (s.Y < 30), hexc('ff7a30'), .5)  # 붉은 갈기
    s.fill(s.disc(cx, 66, 7), hexc('2a0a0a')); s.glowfill(s.disc(cx, 66, 4), hexc('ff3a3a'), 1.2)  # 거짓 코어
    for k in range(4):
        x = cx + (k - 1.5) * 18; s.fill(s.disc(x, 80, 2), hexc('f4f4f2'), .7, lit=False)  # 종이 부스러기
    s.lamps += [(cx, 66, 70, hexc('ff5a3a'), .8), (cx, 30, 80, hexc('ff8a40'), .5)]
    return s


def oh_forger():
    """9장 75층 문턱: 기록 위조자 오태성. 안경을 벗은 눈, 반쯤 종이가 된 몸, 피부 위를 기는 남의 글씨, 허공에 쓰는 손가락"""
    s = SC.S['spire_top'](); s.t = dict(s.t, amb=.6)
    cx = 262
    sil = s.poly([(cx - 18, 93), (cx - 14, 52), (cx - 18, 42), (cx + 18, 42), (cx + 14, 52), (cx + 18, 93)]) | s.disc(cx, 35, 9)
    s.fill(sil, hexc('1a1c28'))  # 어두운 테두리 (하얀 하늘과 떨어지게)
    s.fill(s.line([(cx - 12, 50), (cx - 26, 40), (cx - 30, 28)], 4), hexc('1a1c28'))
    b = s.poly([(cx - 16, 92), (cx - 12, 52), (cx - 16, 44), (cx + 16, 44), (cx + 12, 52), (cx + 16, 92)])
    s.fill(b, hexc('6a6a70')); s.fill(b & (s.X > cx), hexc('e8e6e0'))  # 반쯤 종이가 된 몸
    for y in range(48, 92, 3): s.fill(b & (np.abs(s.Y - y) < .5) & (s.noise(2, 1, 1, seed=y) > .4), hexc('2a2a30'), .6)  # 남의 글씨
    s.fill(s.disc(cx, 36, 7), hexc('d8c4b0')); s.fill(s.disc(cx, 36, 7) & (s.X > cx + 1), hexc('ece8e0'))
    s.fill(s.disc(cx, 31, 7) & (s.Y < 32), hexc('c8c8cc'))  # 백발 섞인 머리
    s.fill(s.rect(cx - 4, 35, cx - 2, 36) | s.rect(cx + 2, 35, cx + 4, 36), hexc('2a2a2a'))  # 안경 없는 눈
    s.fill(s.line([(cx - 12, 50), (cx - 26, 40), (cx - 30, 28)], 2), hexc('6a6a70'))
    s.glowfill(s.disc(cx - 30, 27, 1.5), hexc('ffffff'), 1.4)  # 허공에 쓰는 손끝
    r = np.random.default_rng(91)
    for i in range(7):  # 허공의 위조 문장
        y = 20 + i * 6; x0 = cx - 120 + r.integers(0, 20)
        s.glowfill(s.rect(x0, y, x0 + r.integers(30, 70), y + 1) & (s.noise(3, 1, 1, seed=i) > .35), hexc('e8f0ff'), .7)
    s.fill(s.line([(cx + 12, 52), (cx + 18, 70), (cx + 14, 80)], 2), hexc('e8e6e0'))
    s.fill(s.rect(cx + 12, 76, cx + 17, 79), hexc('f4f4f4'))  # 붕대
    s.fill(s.disc(cx - 40, 90, 3) | s.disc(cx - 34, 90, 3), hexc('1a1a1e'), .9); s.fill(s.rect(cx - 37, 89, cx - 37, 90), hexc('1a1a1e'))  # 떨어진 안경
    s.lamps.append((cx - 30, 27, 60, hexc('f4f8ff'), .7))
    return s


def sky_legion():
    """10장 뉴욕 탑 78층: 찢어진 하늘에서 쏟아지는 떼. 날개·턱·창다리가 구름처럼 뭉친 한 덩어리, 속에 켜진 눈들"""
    s = SC.S['ny78_ruin'](); s.t = dict(s.t, amb=.66)
    r = np.random.default_rng(101); cx = 205
    cloud = ((s.X - cx) / 120) ** 2 + ((s.Y - 40) / 30) ** 2 + (s.noise(12, 8, 3, seed=5) - .5) * 1.5 < 1
    s.fill(cloud, hexc('140a12'), lit=False); s.fill(cloud & (s.noise(5, 3, 2, seed=6) > .58), hexc('3a1820'), lit=False)
    for _ in range(70):  # 가장자리의 날개
        a = r.uniform(0, 2 * np.pi); x, y = cx + np.cos(a) * r.uniform(90, 140), 40 + np.sin(a) * r.uniform(20, 36); w = r.uniform(4, 9)
        for sg in (-1, 1): s.fill(s.poly([(x, y), (x + sg * w, y - w * .6), (x + sg * w * .7, y + 1)]), hexc('1e0e16'), lit=False)
    for k in range(13):  # 창 같은 다리
        x = cx - 96 + k * 16 + r.uniform(-4, 4); y = 58 + r.uniform(-4, 6)
        pts = [(x, y - 14), (x + r.uniform(-8, 8), y + 6), (x + r.uniform(-6, 6), y + 26)]
        s.fill(s.line(pts, 2), hexc('241018'), lit=False); s.fill(s.line([(pts[1][0] + 1, pts[1][1]), (pts[2][0] + 1, pts[2][1])]), hexc('8a3a34'), .7, lit=False)
    for x0, y0, w in ((cx, 48, 34), (cx - 66, 40, 18), (cx + 70, 38, 20)):  # 턱
        s.fill(s.poly([(x0 - w, y0 - 6), (x0 + w, y0 - 6), (x0 + w * .6, y0 + 10), (x0 - w * .6, y0 + 10)]), hexc('5a1418'), lit=False)
        for i in range(int(w / 3)):
            xx = x0 - w + 3 + i * 6
            s.fill(s.poly([(xx, y0 - 6), (xx + 4, y0 - 6), (xx + 2, y0 + 1)]), hexc('e8d8c8'), lit=False); s.fill(s.poly([(xx * .7 + x0 * .3, y0 + 10), (xx * .7 + x0 * .3 + 3, y0 + 10), (xx * .7 + x0 * .3 + 1.5, y0 + 4)]), hexc('c8b4a4'), lit=False)
    for _ in range(46):  # 켜진 눈들
        x, y = cx + r.normal(0, 50), 28 + r.normal(0, 9)
        if ((x - cx) / 112) ** 2 + ((y - 40) / 26) ** 2 < 1: s.glowfill(s.rect(int(x), int(y), int(x) + 2, int(y) + 1), hexc('ffb040'), 1.1)
    return s


def nga_last():
    """11장 콩고의 붉은 대지: 쉰둘의 돌무더기를 등진 붉은 사자. 흑백 띠를 풀었다. 갈기 같은 불"""
    s = SC.S['corr_congo'](); s.t = dict(s.t, amb=.74)
    cx = 205
    s.fill(s.rect(0, 84, W, H), hexc('8a4028'), .55)
    aura = ((s.X - cx) / 66) ** 2 + ((s.Y - 38) / 42) ** 2 < 1
    s.fill(aura & (s.noise(6, 6, 2, seed=11) > .46), hexc('ff5a20'), .55, lit=False)
    for k in range(17):  # 갈기
        a = np.pi * (1.02 + k * .058); L = 25 + (k % 3) * 7
        s.fill(s.poly([(cx + np.cos(a - .1) * 11, 31 + np.sin(a - .1) * 11), (cx + np.cos(a) * L, 31 + np.sin(a) * L), (cx + np.cos(a + .1) * 11, 31 + np.sin(a + .1) * 11)]), hexc('e84a1c' if k % 2 else 'ff8a30'), lit=False)
    body = s.poly([(cx - 24, 100), (cx - 17, 54), (cx - 28, 44), (cx - 8, 40), (cx + 8, 40), (cx + 28, 44), (cx + 17, 54), (cx + 24, 100)])
    s.fill(body, hexc('7a4028')); s.fill(body & (s.X > cx + 4), hexc('5e2e1c'))
    s.fill(s.poly([(cx - 17, 72), (cx + 17, 72), (cx + 25, 100), (cx - 25, 100)]), hexc('4a2a20'))
    s.fill(s.disc(cx, 31, 10.5), hexc('94523a')); s.fill(s.disc(cx, 27, 10.5) & (s.Y < 24), hexc('5e2e1c'))
    for k in range(10):  # 타오르는 흉터
        y = 35 + k * 5; s.fill(s.line([(cx - 15 + (k % 3) * 4, y), (cx + 1 + (k % 2) * 6, y + 3), (cx + 15, y - 1)]) & (body | s.disc(cx, 31, 10.5)) & (s.Y < 74), hexc('ff8a4a'), lit=False)
    e = s.rect(cx - 7, 29, cx - 2, 31) | s.rect(cx + 2, 29, cx + 7, 31); s.fill(e, hexc('ffe060'), lit=False); s.fill(s.rect(cx - 5, 29, cx - 4, 31) | s.rect(cx + 4, 29, cx + 5, 31), hexc('3a1a10'), lit=False)
    s.fill(s.line([(cx - 4, 37), (cx + 4, 37)]), hexc('3a1a10'))
    for sg in (-1, 1):
        s.fill(s.line([(cx + sg * 26, 47), (cx + sg * 42, 64), (cx + sg * 40, 80)], 5), hexc('7a4028' if sg < 0 else '5e2e1c'))
        for k in range(4): s.fill(s.line([(cx + sg * (36 + k * 3), 80), (cx + sg * (35 + k * 5), 92 - abs(k - 1))], 1), hexc('fff0d8'), lit=False)
    s.lamps += [(cx, 30, 90, hexc('ffb060'), .7)]
    return s


def liam_prophet():
    """11장 흰 계단 꼭대기: 가면을 벗은 선지자. 반쪽은 온전하고 반쪽은 하얗게 덴 얼굴. 손끝의 흰 실이 알림을 쓴다"""
    s = SC.S['corr_summit'](); s.t = dict(s.t, amb=.8)
    s.fill(np.ones((H, W), bool), hexc('8a92a0'), .34)
    cx = 205; r = np.random.default_rng(1111)
    for k in range(26):  # 눈처럼 내리는 알림
        x, y = int(r.integers(4, W - 60)), int(r.integers(3, 80)); w = int(r.integers(26, 54))
        if abs(x + w / 2 - cx) < 50 and y > 12: continue
        s.fill(s.rect(x, y, x + w, y + 7), hexc('1d2540'), .9, lit=False); s.fill(s.rect(x, y, x + 2, y + 7), hexc('e2574c'), lit=False)
        xx = x + 5
        while xx < x + w - 7: ww = int(r.integers(2, 7)); s.fill(s.rect(xx, y + 3, min(xx + ww, x + w - 6), y + 5), hexc('e8ecf8'), lit=False); xx += ww + 2
        s.fill(s.rect(x + w - 4, y + 4, x + w - 3, y + 5), hexc('ff9a90'), lit=False)
    b = s.poly([(cx - 26, 100), (cx - 15, 58), (cx - 21, 48), (cx - 7, 43), (cx + 7, 43), (cx + 21, 48), (cx + 15, 58), (cx + 26, 100)])
    s.fill(b, hexc('3e4c46'), lit=False); s.fill(b & (s.X > cx + 2), hexc('2c3833'), lit=False)
    s.fill(s.poly([(cx - 5, 43), (cx + 5, 43), (cx, 62)]), hexc('e4e0d6'), lit=False)
    for i, y in enumerate((60, 69, 78)): s.fill(s.disc(cx + 1, y, 1.3), hexc('c89a60' if i == 1 else '8a9a90'), lit=False)  # 두 번째 단추
    f = ((s.X - cx) / 9) ** 2 + ((s.Y - 32) / 11) ** 2 < 1
    s.fill(f, hexc('dcb698'), lit=False); s.fill(f & (s.X < cx), hexc('f6f2ee'), lit=False); s.fill(f & (s.X < cx) & (s.noise(3, 3, 1, seed=5) > .6), hexc('d8c4bc'), lit=False)  # 덴 자국
    s.fill((((s.X - cx) / 10.5) ** 2 + ((s.Y - 28) / 11) ** 2 < 1) & (s.Y < 25), hexc('26262c'), lit=False); s.fill(s.poly([(cx + 10, 24), (cx + 10, 35), (cx + 7, 27)]), hexc('26262c'), lit=False)
    s.fill(s.rect(cx + 2, 28, cx + 6, 29), hexc('26262c'), lit=False)
    for x in (cx - 6, cx + 3): s.fill(s.rect(x, 31, x + 4, 33), hexc('ffffff'), lit=False); s.fill(s.rect(x + 1, 31, x + 3, 33), hexc('2f9a5a'), lit=False)
    s.fill(s.line([(cx - 4, 34), (cx - 4, 41)]), hexc('6ab4e8'), lit=False)  # 닫히지 않는 눈물
    s.fill(s.line([(cx - 3, 39), (cx + 2, 39)]), hexc('8a5a4a'), lit=False)
    for sg in (-1, 1):
        hx, hy = cx + sg * 46, 50; s.fill(s.line([(cx + sg * 18, 50), (cx + sg * 32, 62), (hx, hy)], 4), hexc('3e4c46' if sg < 0 else '2c3833'), lit=False); s.fill(s.disc(hx, hy - 1, 2.6), hexc('dcb698'), lit=False)
        for k in range(4):  # 손끝의 흰 실
            pts = [(hx, hy - 2)] + [(hx + sg * j * 13, hy - 6 - j * (3 + k * 3) + np.sin(j * 1.7 + k) * 5) for j in range(1, 9)]; s.fill(s.line(pts), hexc('ffffff'), lit=False)
    return s


def blank_tide12():
    """12장 허백의 화신: 정해진 모양이 없는 하얀 소용돌이. 가운데에 이름 없는 심장, 가장자리에서 지워지는 것들"""
    s = SC.Scene('cross', 1201); s.sky(horizon=70, clouds=False); SC.vortex(s, 205, 44, reach=205, core=15, k=.07, squash=1.7, arms=5)
    r = np.random.default_rng(1201)
    for k in range(9):  # 뻗어 내려오는 가닥
        x0 = 205 + (k - 4) * 30; pts = [(x0, 60)]
        for j in range(1, 6): pts.append((x0 + (k - 4) * j * 5 + np.sin(j * 1.7 + k) * 6, 60 + j * 8))
        m = s.line(pts); s.fill(m | np.roll(m, 1, 1) | np.roll(m, -1, 1), hexc('f4f6fd'), lit=False); s.fill(np.roll(m, 2, 1), hexc('9aa4cc'), .8, lit=False)
    for k in range(60):  # 지워지는 조각들 (탑·창·글자)
        a = r.uniform(0, 6.28); d = r.uniform(95, 200); x, y = 205 + np.cos(a) * d, 44 + np.sin(a) * d * .5; w = r.uniform(1, 5)
        s.fill(s.rect(x, y, x + w, y + w * .7), hexc(['1a2150', '6a78b8', 'ffd890', '8ac8f0'][k % 4]), r.uniform(.4, .95), lit=False)
    s.lamps.append((205, 44, 120, hexc('ffffff'), .8)); s.fill(s.disc(205, 44, 15), hexc('ffffff'), lit=False); s.fill(np.abs(np.hypot(s.X - 205, s.Y - 44) - 15) < 1, hexc('b4bce0'), lit=False)
    s.fill(s.rect(196, 43, 215, 45), hexc('c4cae6'), lit=False)  # 이름 자리: 빈칸
    s.fill(s.poly([(150, 96), (260, 96), (270, H), (140, H)]), hexc('c8cde2')); s.people([(190, 98, 1.5), (220, 98, 1.5)], col='0c0f20')
    return s


_NEW20 = (beetle_king, veil_raiders, marcus_sun, twin_colossus, red_mane, red_lion, false_core, grey_coats, seoa_duel, blank_moth, jinho_duel, echo_tide, oh_forger, sky_legion, nga_last, liam_prophet, blank_tide12)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    import sys as _s
    sel = _s.argv[2:]
    for f in (static_witness, dead_letter, veil_warden, audience, scale_merchant, gleaner, inspector, rubble_keeper, executioner, osben, lizard_pack, red_lord, alexandr, crown_herald, scorpion_swarm, oblivion_scribe, aged_heart, sous_chef, spilled_course, false_table, zero_hunger, stair_maitre, sommelier, rian) + _NEW20:
        if sel and f.__name__ not in sel: continue
        f().finish(f'{OUT}/{f.__name__}.png')
    print('ok')
