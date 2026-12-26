# 본 게임 「백층의 서약」 그림 공용 도구: 막마다 하나의 색, 공통 소품 (강 위의 흰 탑, 사람, 통유리 전망)
import numpy as np
from PIL import Image
import kit
from kit import W, H, VX, VY
from pxlib import hexc

# 1막 · 2027년 3월 서울. 낮은 옅은 물빛 + 크림, 저녁은 살구 + 연보라, 밤은 남색 + 호박 등불. 관리국은 남색, 오벨리스크는 흑금
kit.TH.update({
 'sp': dict(sky=[(0, '5f97cf'), (38, '97c1e2'), (72, 'd9e8ee'), (90, 'f7efe2')], glow=(96, 16, 'fffbe8', .26), moon=None, stars=0,
            cloud=('c4d6e4', 'fbfbfa'), haze='cfdde6', amb=1.0, ambc=(1, 1, 1), lamp='ffe6b0', win='dcedfa', sea=('4c84a6', '86b4c8', 'e0eef2'),
            b1='b3afae', b2='969ca8', b3='6a7080', ground='a7a39e', wall='ebe6dc', wall2='cec9be', floor='a98c70', ceil='f3f0e8', trim='2f4a7a'),
 'spd': dict(sky=[(0, '39407c'), (28, '7c5a8c'), (54, 'dc8672'), (76, 'f8bc88'), (90, 'ffe0b4')], glow=(110, 62, 'ffb878', .46), moon=None, stars=5,
             cloud=('64507e', 'ffb494'), haze='d89a8a', amb=.86, ambc=(1.0, .88, .84), lamp='ffc474', win='ffd494', sea=('3e3f6c', '9a6a7c', 'ffc894'),
             b1='5c4c6c', b2='4a3e5e', b3='2c2542', ground='68586a', wall='c4a89c', wall2='a28a80', floor='75615e', ceil='46384c', trim='2f4a7a'),
 'spn': dict(sky=[(0, '0a1130'), (38, '182452'), (68, '2e3a6e'), (90, '465080')], glow=(205, 66, 'e8ecff', .15), moon=(70, 14, 5), stars=34,
             cloud=('141d40', '4a568c'), haze='38447a', amb=.62, ambc=(.86, .87, 1.1), lamp='ffd394', win='ffe2a8', sea=('0c1434', '202c58', 'ffdc9c'),
             b1='2a304c', b2='20263e', b3='13172a', ground='242840', wall='4c4e66', wall2='3b3d54', floor='463e42', ceil='20243a', trim='6a78ac'),
 # C급 게이트: 물에 잠긴 폐역. 검은 물 + 이끼 낀 타일의 청록, 물속 형광등, 종이의 흰색
 'sunk': dict(sky=[(0, '04100f'), (40, '0a1e1e'), (75, '123230'), (90, '1a4240')], glow=(205, 50, 'a8f0d8', .1), moon=None, stars=0,
              cloud=('0a1a1a', '1e3c3a'), haze='14302e', amb=.56, ambc=(.84, 1.04, 1.0), lamp='d8fff0', win='c8ffe8', sea=('030c0e', '0e2c2c', '8ad8c4'),
              b1='24403e', b2='1a302e', b3='0e1c1c', ground='1e302e', wall='54746c', wall2='3e5852', floor='2a3a36', ceil='0e1a1a', trim='c8a04a'),
 # 게이트연구원 · 관리국 지하: 차가운 흰빛 + 물색 화면
 'labc': dict(sky=[(0, '5f97cf'), (38, '97c1e2'), (72, 'd9e8ee'), (90, 'f7efe2')], glow=(205, 30, 'ffffff', .1), moon=None, stars=0,
              cloud=('c4d6e4', 'fbfbfa'), haze='cfdde6', amb=.9, ambc=(.97, 1.0, 1.03), lamp='f0f8ff', win='dcedfa', sea=('4c84a6', '86b4c8', 'e0eef2'),
              b1='aab4bc', b2='88949e', b3='5a6672', ground='9aa4aa', wall='dfe5e8', wall2='bfc8ce', floor='8f989e', ceil='eef2f4', trim='3f8aa0'),
})

SWAP = {}  # 같은 장소의 저녁·밤 그림: 테마만 바꿔 다시 그린다
def Scene(theme, seed=1): return kit.Scene(SWAP.get(theme, theme), seed)
def dim(s): return s.t['amb'] < .9

def wisp(s, x, y, h=12, k=.55):
    """가느다란 김 한 줄"""
    for i in range(int(h)): s.fill(s.rect(x + round(1.4 * np.sin(i / 2.1)), y - i, x + 1 + round(1.4 * np.sin(i / 2.1)) + (i % 5 == 0), y - i + 1), hexc('ffffff'), k * (1 - i / h), lit=False)

def rnd(seed): return np.random.default_rng(seed)

def tower(s, x, w=14, top=-4, base=62, glow=.35, ring=True):
    """강 한가운데 흰 탑. 꼭대기는 늘 구름 속, 물에 닿는 자리에 흰 물결 고리"""
    night = s.t['amb'] < .8
    d = np.abs(s.X - x)
    s.rgb += (np.clip(1 - d / (w * 3.2), 0, 1) ** 2 * (s.Y < base))[..., None] * hexc('ffffff' if not night else 'c8d4ff') * glow * .5
    m = s.poly([(x - w * .5, base), (x - w * .42, top), (x + w * .42, top), (x + w * .5, base)])
    s.fill(m, hexc('f6f7fb' if not night else 'dfe6ff'), lit=False)
    s.fill(m & (s.X > x + w * .16), hexc('d3d9e6' if not night else '9aa8d8'), .85, lit=False)
    for y in range(int(max(top, 0)) + 3, int(base), 6): s.fill(m & (s.Y.astype(int) == y), hexc('c2cad8' if not night else '8896cc'), .55, lit=False)
    if night: s.emis = np.where(m[..., None], hexc('c8d4ff') * .45, s.emis)
    if ring:
        for k, a in ((1.5, .8), (2.3, .45)): s.fill(np.abs(np.hypot((s.X - x) / (w * k), (s.Y - base) / 2.4) - 1) < .16, hexc('ffffff'), a, lit=False)

def cloud_cap(s, x, w=22, y=3, k=.9, seed=3, clip=None):
    """탑 꼭대기를 가리는 낮은 구름 (둥근 덩어리 여럿)"""
    r = rnd(seed); m = np.zeros((H, W), bool); hi = np.zeros((H, W), bool)
    for i in range(13):
        dx = r.normal(0, w * 1.5); rr = max(2.0, (1 - abs(dx) / (w * 4.4)) * w * .30); cy = y + r.uniform(-2, 2)
        m |= (np.hypot((s.X - x - dx) / 2.1, s.Y - cy) < rr); hi |= (np.hypot((s.X - x - dx) / 2.1, s.Y - cy + 1.4) < rr * .8)
    if clip is not None: m &= clip; hi &= clip
    s.fill(m, s.C(s.t['cloud'][0]), k, lit=False); s.fill(m & hi, s.C(s.t['cloud'][1]), k, lit=False)

def river(s, y0, y1, glints=.6):
    a, b, c = s.t['sea']; m = s.rect(0, y0, W, y1)
    s.fill(m, s.vgrad([(y0, hexc(b)), (y1, hexc(a))]), lit=False)
    s.fill(m & (s.noise(14, 1, 2, seed=11) > .6) & (s.Y.astype(int) % 2 == 0), hexc(c), glints, lit=False)

_finish = kit.Scene.finish
def finish(s, path, **kw):
    """색 수를 줄일 때 사라지는 작은 색(녹색 머리)을 마지막에 되살린다"""
    keep = [(m & np.isclose(s.rgb, c, atol=.004).all(-1), c) for m, c in getattr(s, 'keep', [])]
    out = _finish(s, path, **kw)
    if keep:
        a = np.array(out)
        for m, c in keep: a[m] = (np.clip(c, 0, 1) * 255).astype(np.uint8)
        Image.fromarray(a).save(path)
    return out
kit.Scene.finish = finish

def fig(s, x, y, k=2.0, hair='2a2a34', coat='3a4256', legs='23242e', skin='e6c6ac', bag=None, arm=None, vivid=False, sword=False):
    """작은 사람 (색 있는 옷과 머리). y는 발끝. vivid: 머리색이 붉은 조명에 묻히지 않게 한다"""
    h = 9.5 * k
    s.fill(s.rect(x - 1.25 * k, y - 3.8 * k, x - .1 * k, y) | s.rect(x + .15 * k, y - 3.8 * k, x + 1.3 * k, y), hexc(legs))
    s.fill(s.poly([(x - 1.9 * k, y - 3.2 * k), (x - 1.6 * k, y - 6.9 * k), (x + 1.6 * k, y - 6.9 * k), (x + 1.9 * k, y - 3.2 * k)]), hexc(coat))
    s.fill(s.poly([(x + .5 * k, y - 3.2 * k), (x + .6 * k, y - 6.9 * k), (x + 1.6 * k, y - 6.9 * k), (x + 1.9 * k, y - 3.2 * k)]), hexc(coat) * .8)
    if sword:  # 허리에 찬 장검 (강태하)
        s.fill(s.line([(x - .6 * k, y - 4.9 * k), (x - 3.6 * k, y - 1.7 * k)], max(1, int(k * .5))), hexc('2a2a34')); s.fill(s.line([(x - .6 * k, y - 4.9 * k), (x + .5 * k, y - 6.1 * k)], max(1, int(k * .5))), hexc('b8865a'))
    if arm == 'up': s.fill(s.line([(x + 1.4 * k, y - 6.4 * k), (x + 2.6 * k, y - 9.4 * k)], max(1, int(k * .6))), hexc(coat) * .9)
    if arm == 'out': s.fill(s.line([(x + 1.4 * k, y - 6.2 * k), (x + 3.4 * k, y - 6.0 * k)], max(1, int(k * .6))), hexc(coat) * .9)
    s.fill(s.disc(x, y - 8.1 * k, 1.25 * k), hexc(skin))
    glow = (hair[0] == 'f' and hair[2] == 'f') or vivid  # 백발과 녹색 머리는 어떤 조명에서도 제 색으로 보인다
    top = (s.disc(x, y - 8.5 * k, 1.35 * k) & (s.Y < y - 8.2 * k)) | s.rect(x - 1.35 * k, y - 8.8 * k, x - .7 * k, y - 7.4 * k)
    c = hexc(hair) * (max(.62, min(1, s.t['amb'] * 1.35)) if vivid else 1); s.fill(top, c, lit=not glow)
    if glow: s.__dict__.setdefault('keep', []).append((top, c))
    if bag: s.fill(s.rect(x + 1.6 * k, y - 4.2 * k, x + 2.9 * k, y - 2.6 * k), hexc(bag))

TAE = dict(hair='4a9e68', coat='2c3f66', legs='20242e', vivid=True)           # 녹색 머리, 관리국 점퍼
HAN = dict(hair='f2f2f6', coat='23242e', legs='17181f', skin='f0dccb')  # 백발, 검은 코트

YUAN = dict(hair='84847f', coat='3a6480', legs='2a2a36')                   # 차유안: 잿빛 양갈래, 청색 길드 재킷

def twin(s, x, y, k, col=YUAN['hair'], tie='2a3a6a'):
    """양갈래로 묶은 머리: fig 위에 덧그린다"""
    for d in (-1, 1):
        hx, hy = x + 1.35 * k * d, y - 9.2 * k
        s.fill(s.poly([(hx - .3 * k * d, hy), (hx + .7 * k * d, hy - .2 * k), (hx + 1.35 * k * d, hy + 1.8 * k), (hx + 1.0 * k * d, hy + 4.2 * k), (hx + .35 * k * d, hy + 3.2 * k)]), hexc(col))
        s.fill(s.rect(hx - .3 * k, hy - .1 * k, hx + .3 * k, hy + .7 * k), hexc(tie), lit=False)

def crowd(s, spots, cols=('8a4a4a', '4a5a8a', '5a7a5a', 'b8904a', '6a4a6a', 'c8c0b4', '3a4a5a'), seed=1):
    r = rnd(seed)
    for x, y, k in spots: fig(s, x, y, k, hair=['1c1a20', '3a2a22', '5a4030', '26262e'][int(r.integers(4))], coat=cols[int(r.integers(len(cols)))])

def lit_windows(s, m, n, seed=1, k=.5):
    r = rnd(seed); ys, xs = np.where(m)
    for i in r.integers(0, len(xs), n): s.glowfill(s.rect(xs[i], ys[i], xs[i] + 1, ys[i] + 2), s.C('win'), k)

def glass_wall(s, x0, y0, x1, y1, n=5, tower_x=None, horizon=None, seed=5, frame='3a4048', night=None):
    """통유리: 하늘 + 강 건너 도시 + 흰 탑. 창틀은 세로 n칸"""
    m = s.rect(x0, y0, x1, y1); hz = horizon or y0 + (y1 - y0) * .62; night = s.t['amb'] < .8 if night is None else night
    keep = s.rgb.copy(), s.emis.copy(), s.lit.copy()
    st = s.t['sky']; s.fill(m, s.vgrad([(y0 + (hz - y0) * (y / 90), hexc(c)) for y, c in st]), lit=False)
    n2 = s.noise(46, 5, 3, seed=seed); s.fill(m & (n2 > .58) & (s.Y < hz - 6), s.C(s.t['cloud'][1]), .55, lit=False)
    r = rnd(seed); x = x0
    while x < x1:
        w = int(r.integers(5, 13)); h = int(r.integers(4, max(5, int((hz - y0) * .42))))
        b = m & s.rect(x, hz - h, x + w, hz); s.fill(b, s.haze(.45)('b2'), lit=False)
        if night:
            for _ in range(3): xx, yy = x + int(r.integers(0, w)), hz - int(r.integers(1, h + 1)); s.glowfill(m & s.rect(xx, yy, xx + 1, yy + 1), s.C('win'), .4)
        x += w
    a, b2, c = s.t['sea']; rv = m & (s.Y >= hz); s.fill(rv, s.vgrad([(hz, hexc(b2)), (y1, hexc(a))]), lit=False)
    s.fill(rv & (s.noise(12, 1, 2, seed=seed + 1) > .62) & (s.Y.astype(int) % 2 == 0), hexc(c), .55, lit=False)
    if tower_x:
        w = max(4, (y1 - y0) * .16); t = m & s.rect(tower_x - w / 2, y0, tower_x + w / 2, hz + 2)
        s.fill(t, hexc('f6f7fb' if not night else 'dfe6ff'), lit=False); s.fill(t & (s.X > tower_x + w * .15), hexc('cdd5e4' if not night else '9aa8d8'), lit=False)
        if night: s.emis = np.where(t[..., None], hexc('c8d4ff') * .4, s.emis)
        cloud_cap(s, tower_x, w * 1.3, y0 + 1, .9, seed, m)
    for i in range(n + 1): xx = x0 + (x1 - x0) * i / n; s.fill(s.rect(xx - .5, y0, xx + 1, y1), hexc(frame), lit=False)
    s.fill(s.rect(x0, y0 - 1, x1 + 1, y0 + 1) | s.rect(x0, y1 - 1, x1 + 1, y1 + 1), hexc(frame), lit=False)
    return m

def desk(s, x0, x1, y, h=12, top='c8b094', side='8a7258', mon=(), papers=True, seed=1):
    s.fill(s.rect(x0, y, x1, y + h), hexc(side)); s.fill(s.rect(x0 - 1, y - 2, x1 + 1, y + 1), hexc(top))
    for mx in mon:
        s.fill(s.rect(mx - 6, y - 12, mx + 6, y - 4), hexc('1e222c')); s.glowfill(s.rect(mx - 5, y - 11, mx + 5, y - 5), hexc('6a9ad0'), .35); s.fill(s.rect(mx - 1, y - 4, mx + 1, y - 2), hexc('2a2e38'))
        s.fill(s.rect(mx - 4, y - 10, mx + 2, y - 9) | s.rect(mx - 4, y - 8, mx + 3, y - 7), hexc('e4f0ff'), .7, lit=False)
    if papers:
        r = rnd(seed)
        for _ in range(2): px = r.integers(int(x0) + 1, max(int(x0) + 2, int(x1) - 7)); n = int(r.integers(1, 4)); s.fill(s.rect(px, y - 2 - n, px + 6, y - 2), hexc('f2efe6')); s.fill(s.rect(px, y - 2 - n, px + 6, y - 1 - n), hexc('ffffff'))

def neon(s, x0, y0, x1, y1, col, k=1.0, r=30):
    s.fill(s.rect(x0 - 1, y0 - 1, x1 + 1, y1 + 1), hexc('1c1a24')); s.glowfill(s.rect(x0, y0, x1, y1), hexc(col), .8 * k); s.lamps.append(((x0 + x1) / 2, (y0 + y1) / 2, r, hexc(col), .5 * k))

def scraps(s, n, box, seed=1, col='ffffff', size=1):
    """흰 종이 부스러기"""
    r = rnd(seed); x0, y0, x1, y1 = box
    for _ in range(n): x, y = r.uniform(x0, x1), r.uniform(y0, y1); s.fill(s.rect(x, y, x + 1 + size * (r.random() < .5), y + 1), hexc(col), .95, lit=False)
