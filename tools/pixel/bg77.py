import sys, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
from pxlib import Canvas, hexc
W, H = 410, 102
c = Canvas(W, H, seed=7)
R = c.rng

# ---- sky: eternal dusk
sky = c.vgrad([(0, hexc('1d1838')), (22, hexc('3a2350')), (44, hexc('7a2f4e')), (60, hexc('c4513f')), (72, hexc('f0a05a')), (80, hexc('ffd08a'))])
c.fill(np.ones((H, W), bool), sky, lit=False)
SX, SY = 205, 62
d = np.sqrt((c.X - SX) ** 2 + ((c.Y - SY) * 1.6) ** 2)
c.rgb += (np.clip(1 - d / 150, 0, 1) ** 2)[..., None] * hexc('ff9a50') * 0.55
c.rgb += (np.clip(1 - d / 40, 0, 1) ** 2)[..., None] * hexc('fff0c0') * 0.6
# stars
for _ in range(40):
    x, y = R.integers(0, W), R.integers(0, 22)
    c.rgb[y, x] = c.rgb[y, x] * 0.4 + hexc('d8d0ff') * R.uniform(0.3, 0.7)
# clouds: long streaks lit from below
n = c.noise(70, 7, 4, seed=3)
band = np.exp(-((c.Y - 30) / 16) ** 2) + 0.7 * np.exp(-((c.Y - 52) / 6) ** 2)
dens = (n - 0.52) * 3 * band
cl = np.clip(dens, 0, 1)
under = np.clip((dens - np.roll(dens, -2, 0)) * 3, 0, 1)
near = np.clip(1 - np.abs(c.X - SX) / 260, 0.2, 1)
ccol = hexc('2b1d40') * (1 - under[..., None]) + (hexc('ff8a5a') * near[..., None] + hexc('b04a5a') * (1 - near[..., None])) * under[..., None]
c.fill(cl > 0.08, ccol, np.clip(cl * 2.2, 0, 0.95), lit=False)

hz = lambda col, t, toward=hexc('d9705a'): col * (1 - t) + toward * t

# ---- far city (two hazy planes)
def roofs(y0, ymin, seed, spires):
    r = np.random.default_rng(seed); pts = [(0, H)]; x = 0
    while x < W:
        w = r.integers(6, 16); h = r.integers(ymin, y0)
        if r.random() < 0.5:
            pts += [(x, h + 4), (x + w / 2, h), (x + w, h + 4)]
        else:
            pts += [(x, h), (x + w, h)]
        if r.random() < spires:
            sx = x + w / 2; pts += [(sx - 2, h), (sx, h - r.integers(8, 16)), (sx + 2, h)]
        x += w
    pts += [(W, H)]
    return c.poly(pts)
far = roofs(70, 58, 11, 0.25)
c.fill(far, hz(hexc('3a2648'), 0.55), lit=False)
mid = roofs(78, 66, 23, 0.18)
c.fill(mid, hz(hexc('22183a'), 0.25), lit=False)
c.rim(mid, 0, 1, hexc('c06050'), 0.6)
# windows in the mid city
for _ in range(70):
    x, y = R.integers(0, W), R.integers(68, 86)
    if mid[y, x] and mid[y - 2, x] and abs(x - 205) > 70:
        c.glowfill(c.rect(x, y, x + 1, y + 2 if R.random() < .5 else y + 1), hexc('ffb860'), 0.5)
# black flags on far spires
for x in (40, 96, 318, 372):
    top = np.argmax(mid[:, x]) if mid[:, x].any() else 70
    c.fill(c.line([(x, top), (x, top - 12)]), hexc('120c1c'), lit=False)
    c.fill(c.poly([(x + 1, top - 12), (x + 7, top - 10), (x + 6, top - 7), (x + 1, top - 8)]), hexc('120c1c'), lit=False)

# ---- cathedral (backlit)
STONE = hexc('3a3450'); SIDE = hexc('2a2540'); DARK = hexc('181428')
cat = np.zeros((H, W), bool)
def part(m, col):
    global cat
    cat |= m; c.fill(m, col)
# aisles + buttresses
for sgn in (-1, 1):
    x0 = 205 + sgn * 55; x1 = 205 + sgn * 80
    part(c.poly([(x0, 82), (x0, 52), (x1, 62), (x1, 82)]), SIDE)
    for k in range(3):
        bx = x0 + sgn * (6 + k * 7)
        part(c.poly([(bx - 1, 82), (bx - 1, 56 + k * 3), (bx + 1, 54 + k * 3), (bx + 2, 82)]), STONE)
        part(c.line([(bx, 55 + k * 3), (205 + sgn * 46, 44)], 1), SIDE)
# nave gable
part(c.poly([(176, 82), (176, 34), (205, 16), (234, 34), (234, 82)]), STONE)
# towers + spires
for tx in (150, 234):
    part(c.rect(tx, 26, tx + 26, 84), STONE)
    part(c.rect(tx if tx < 200 else tx + 21, 26, tx + 5 if tx < 200 else tx + 26, 84), SIDE)
    part(c.poly([(tx - 1, 27), (tx + 13, -6), (tx + 27, 27)]), SIDE)
    part(c.poly([(tx + 13, -6), (tx + 27, 27), (tx + 13, 27)]), DARK)
    for px in (tx - 1, tx + 24):
        part(c.poly([(px, 27), (px + 1.5, 16), (px + 3, 27)]), STONE)
    # belfry + lancets
    for wx in (tx + 7, tx + 15):
        c.fill(c.poly([(wx, 44), (wx, 36), (wx + 2, 33), (wx + 4, 36), (wx + 4, 44)]), DARK)
        lit = (wx + tx) % 3 != 0
        w2 = c.poly([(wx, 70), (wx, 54), (wx + 2, 51), (wx + 4, 54), (wx + 4, 70)])
        if lit:
            c.glowfill(w2, hexc('ffb050'), 0.7); c.fill(c.rect(wx + 2, 51, wx + 3, 70), hexc('5a3a2a'), lit=False)
            c.emis[51:70, wx + 2] = 0
        else:
            c.fill(w2, DARK)
# masonry courses
course = (c.Y.astype(int) % 4 == 0) & cat
c.fill(course, hexc('000000'), 0.18)
c.fill(cat & (c.noise(3, 2, 1, seed=9) > 0.7), hexc('6a5a7a'), 0.12)
# rose window
RX, RY = 205, 40
rose = c.disc(RX, RY, 9.5)
c.fill(c.disc(RX, RY, 11.5) & ~rose, DARK)
ang = np.arctan2(c.Y - RY, c.X - RX); rr = np.sqrt((c.X - RX) ** 2 + (c.Y - RY) ** 2)
glass = rose & ~((np.abs(((ang / (2 * np.pi) * 12) % 1) - 0.5) > 0.38) & (rr > 3)) & ~((rr > 5.5) & (rr < 6.6))
colr = np.where((rr < 3)[..., None], hexc('fff0b0'), np.where((((ang / (2 * np.pi) * 12) % 2) < 1)[..., None], hexc('ff7a40'), hexc('e04a5a')))
c.fill(rose, DARK); c.fill(glass, colr, lit=False); c.emis = np.where(glass[..., None], colr * 0.8, c.emis)
# black mourning banners
for bx in (184, 220):
    m = c.poly([(bx, 46), (bx + 6, 46), (bx + 6, 70), (bx + 3, 66), (bx, 70)])
    c.fill(m, hexc('0e0a16')); c.fill(c.rect(bx, 46, bx + 6, 47), hexc('8a7a5a'))
    c.fill(c.rect(bx + 2, 50, bx + 4, 52), hexc('d8d0c0'), 0.8)  # white mourning mark
# portal: open doors, warm interior
c.fill(c.poly([(194, 84), (194, 66), (205, 56), (216, 66), (216, 84)]), DARK)
door = c.poly([(197, 84), (197, 67), (205, 60), (213, 67), (213, 84)])
c.glowfill(door, hexc('ffc070'), 0.9)
c.fill(c.poly([(199, 84), (199, 70), (205, 64), (211, 70), (211, 84)]) & (c.Y > 74), hexc('ffe0a0'), lit=False)
# backlight rim
c.rim(cat, 0, 1, hexc('ffb070'), 0.9)
c.rim(cat, 1, 0, hexc('d07060'), 0.55); c.rim(cat, -1, 0, hexc('d07060'), 0.55)

# ---- plaza + stairs
ground = c.rect(0, 84, W, H)
c.fill(ground, hexc('2a2438'))
c.fill(ground & (c.noise(5, 2, 2, seed=4) > 0.62), hexc('3a3048'), 0.8)
st = c.poly([(188, 84), (222, 84), (300, H), (110, H)])
c.fill(st, hexc('3c3550'))
for y in range(85, H, 2):
    c.fill(st & (c.Y == y), hexc('1c1828'), 0.75)
    c.fill(st & (c.Y == y - 1), hexc('5a4e66'), 0.6)
c.fill(c.line([(188, 84), (110, H)], 2) | c.line([(222, 84), (300, H)], 2), hexc('201a2c'))

# ---- mourners climbing the stairs (black hoods), some with candles
lamps = []
for i, (x, y) in enumerate([(160, 99), (174, 95), (238, 97), (226, 92), (196, 89), (214, 88), (150, 101), (252, 101)]):
    s = 1 if y < 93 else 1.3
    body = c.poly([(x - 2 * s, y), (x - 1.5 * s, y - 6 * s), (x, y - 8 * s), (x + 1.5 * s, y - 6 * s), (x + 2 * s, y)])
    c.fill(body, hexc('0c0912'))
    if i % 2 == 0:
        c.glowfill(c.rect(x + 2, y - 4 * s, x + 3, y - 4 * s + 1), hexc('ffd890'), 1.0); lamps.append((x + 2, y - 4 * s, 10, hexc('ffb060'), 0.6))

# ---- jangmyeong-deung (stone lanterns) beside the stairs
def lantern(x, y, s):
    sh = lambda pts: c.poly([(x + px * s, y + py * s) for px, py in pts])
    c.fill(sh([(-3, 0), (3, 0), (3, -2), (-3, -2)]), hexc('2a2434'))
    c.fill(sh([(-1, -2), (1, -2), (1, -10), (-1, -10)]), hexc('34304a'))
    c.fill(sh([(-3, -10), (3, -10), (3, -11), (-3, -11)]), hexc('3a3450'))
    c.fill(sh([(-2.5, -11), (2.5, -11), (2.5, -15), (-2.5, -15)]), hexc('34304a'))
    c.glowfill(sh([(-1.2, -11.5), (1.2, -11.5), (1.2, -14.5), (-1.2, -14.5)]), hexc('ffd080'), 1.3)
    c.fill(sh([(-4.5, -15), (4.5, -15), (2, -17.5), (-2, -17.5)]), hexc('201a2c'))
    c.fill(sh([(-0.6, -17.5), (0.6, -17.5), (0.6, -19), (-0.6, -19)]), hexc('201a2c'))
    lamps.append((x, y - 13 * s, 34 * s, hexc('ffa858'), 1.1))
lantern(104, 101, 1.9); lantern(306, 101, 1.9); lantern(184, 84, 0.7); lantern(226, 84, 0.7)
lamps.append((205, 84, 46, hexc("ffb060"), 1.0))  # the open doors

# ---- foreground: bare branches top-left, iron rail bottom-right
def branch(x, y, a, L, w, depth):
    if depth == 0 or L < 2: return
    x2, y2 = x + np.cos(a) * L, y + np.sin(a) * L
    c.fill(c.line([(x, y), (x2, y2)], max(1, int(w))), hexc('0b0810'), lit=False)
    for da in (-0.5, 0.45):
        branch(x2, y2, a + da + R.uniform(-.2, .2), L * R.uniform(.6, .78), w * .7, depth - 1)
branch(-4, 4, 0.18, 26, 4, 6); branch(-4, 30, -0.25, 20, 3, 5)
rail = c.rect(340, 92, W, 93) | c.rect(340, 99, W, 100)
for x in range(342, W, 6):
    rail |= c.rect(x, 86, x + 1, H) | c.poly([(x - 1, 87), (x + .5, 84), (x + 2, 87)])
c.fill(rail, hexc('0b0810'), lit=False)

# ---- light, bloom, falling ash
c.light(lamps, ambient=0.8, ambient_col=(0.85, 0.78, 1.0))
c.bloom(7, 0.55, 2, 0.5)
for _ in range(45):
    x, y = R.uniform(0, W), R.uniform(0, H)
    c.fill(c.rect(int(x), int(y), int(x) + 1, int(y) + 1), hexc('f0e0d8'), R.uniform(.25, .6), lit=False)
c.save('out/bg77.png', ncolors=64, scale=3)
print('done')
