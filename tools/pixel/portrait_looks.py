"""이야기 도중 겉모습이 바뀐 사람의 두상. 유림이 준 원래 두상을 바탕으로 바뀐 데만 고쳐 그린다.
python3 tools/pixel/portrait_looks.py [OUTDIR]  (기본 main/img/portraits)  → 그 뒤 tools/main/assets.py
어느 장면부터 바뀌는지는 main/js/cast.js의 LOOKS."""
import colorsys
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', '..', 'main', 'img', 'portraits')
OUT = sys.argv[1] if len(sys.argv) > 1 else SRC


def ramp(cols, v, lo, hi):
    """밝기 v를 lo~hi 사이에서 색 사다리로 옮긴다"""
    k = min(1, max(0, (v - lo) / (hi - lo)))
    return cols[min(len(cols) - 1, int(k * len(cols)))]


def load(name):
    im = Image.open(os.path.join(SRC, name + '.png')).convert('RGBA')
    return im, im.load()


def hsv(p):
    h, s, v = colorsys.rgb_to_hsv(p[0] / 255, p[1] / 255, p[2] / 255)
    return h * 360, s, v


# 펑하오: 붉은 외투를 벗어 주고 셔츠 바람
def penghao_shirt():
    im, px = load('penghao')
    shirt = [(74, 82, 104), (128, 138, 160), (176, 186, 204), (212, 220, 232), (238, 242, 247)]
    for y in range(116, im.height):
        for x in range(im.width):
            p = px[x, y]
            if not p[3]:
                continue
            h, s, v = hsv(p)
            if (h < 16 or h > 330) and s > 0.5 and v > 0.16 and not (x > 130 and y < 132 and s < 0.6):
                px[x, y] = (*ramp(shirt, v, 0.16, 0.62), 255)
    im.save(os.path.join(OUT, 'penghao_shirt.png'))


# 마왕: 거꾸로 쓰고 있던 검은 뿔 왕관을 바로 쓰니 금관이다
def king_crown():
    im, px = load('f65_king')
    hair = (30, 28, 34, 255)
    base = Image.new('RGBA', im.size, (0, 0, 0, 0))
    base.paste(im)
    bp = base.load()
    gold = [(96, 62, 22), (168, 112, 34), (218, 160, 52), (246, 206, 96), (255, 238, 170)]
    # 뿔(머리 위로 솟은 것)을 지우고 정수리를 머리카락으로 메운다
    for y in range(0, 62):
        for x in range(im.width):
            if y < 30:
                bp[x, y] = (0, 0, 0, 0)
    u = 3  # 원래 그림의 한 칸
    def cell(cx, cy, c):
        for yy in range(cy * u, cy * u + u):
            for xx in range(cx * u, cx * u + u):
                if 0 <= xx < im.width and 0 <= yy < im.height:
                    bp[xx, yy] = (*c, 255) if len(c) == 3 else c
    dark = (44, 26, 12)
    # 금관: 바닥 띠 + 뾰족한 끝 다섯, 양 끝이 조금 낮다
    left, right, top, bot = 19, 45, 11, 17
    for cx in range(left, right + 1):
        for cy in range(top, bot + 1):
            edge = cx in (left, right) or cy == bot
            c = dark if edge else ramp(gold, 1 - abs((cx - 28) / 20) - (cy - top) * 0.07, 0, 1)
            cell(cx, cy, c)
    for i, (px0, h) in enumerate([(21, 4), (26, 6), (32, 8), (38, 6), (43, 4)]):
        for k in range(h):
            half = max(0, int((h - k) * 0.42))
            for cx in range(px0 - half - 1, px0 + half + 2):
                e = abs(cx - px0) == half + 1
                cell(cx, top - 1 - k, dark if e else ramp(gold, 0.95 - abs(cx - 28) / 24 - (0.12 if cx > px0 else 0), 0, 1))
        cell(px0, top - 1 - h, dark)
        cell(px0, top - h, (255, 244, 200))
    for cx, c in ((25, (188, 52, 60)), (32, (74, 122, 196)), (39, (188, 52, 60))):
        for dx, dy, cc in ((0, 0, c), (1, 0, c), (0, 1, c), (1, 1, tuple(int(v * .7) for v in c)), (0, 0, tuple(min(255, v + 70) for v in c))):
            cell(cx + dx, 13 + dy, cc)
    # 아직 덜 닦인 검은 칠
    for cx, cy in ((22, 15), (23, 15), (22, 16), (42, 13), (43, 14), (35, 16), (36, 16)):
        cell(cx, cy, (58, 44, 40))
    _ = hair
    base.save(os.path.join(OUT, 'f65_king_gold.png'))


# 가짜 극단장: 분이 반쯤 벗겨진 얼굴
def master_peeled():
    im, px = load('f65_master')
    for y in range(66, 128):
        for x in range(im.width):
            p = px[x, y]
            if not p[3]:
                continue
            h, s, v = hsv(p)
            if 5 < h < 40 and v > 0.7 and s < 0.5 and x < 150:
                jag = 96 + ((y // 3 * 7) % 5 - 2) * 3
                if x > jag:   # 분이 벗겨진 쪽: 핏기 없는 잿빛
                    px[x, y] = (int(p[0] * .80), int(p[1] * .82), int(p[2] * .86), 255)
                else:         # 분이 남은 쪽: 하얗게
                    px[x, y] = (min(255, int(p[0] * .4 + 152)), min(255, int(p[1] * .4 + 150)), min(255, int(p[2] * .4 + 148)), 255)
    im.save(os.path.join(OUT, 'f65_master_peeled.png'))


# 베러티 로빈: 테가 콧등에서 잘려 안경이 반쪽
def verity_half():
    im, _ = load('verity')
    im = im.resize((64, 64), Image.NEAREST)
    px = im.load()
    skin, hair, dark = (254, 240, 232, 255), (163, 160, 167, 255), (79, 77, 90, 255)
    for y in range(27, 35):
        for x in range(31, 47):
            r, g, b = px[x, y][:3]
            if not (50 < r < 72 and 30 < g < 50 and 28 < b < 46):   # 갈색 테만 지운다
                continue
            px[x, y] = hair if x >= 45 else dark if x == 44 else skin
    im.resize((192, 192), Image.NEAREST).save(os.path.join(OUT, 'verity_half.png'))


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in (penghao_shirt, king_crown, master_peeled, verity_half):
        f()
        print(f.__name__)


if __name__ == '__main__':
    main()
