import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from face import *
from PIL import Image, ImageDraw
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
rect = lambda x0, y0, x1, y1: (X >= x0) & (X < x1) & (Y >= y0) & (Y < y1)

def neck(p, skin, sh):
    p.fill(rect(28, 40, 36, 52), skin); p.fill(rect(28, 42, 36, 46), sh, False)

# ---------- 차이헌: S급 딜러, 청람 길드. 짧고 헝클어진 검푸른 머리, 날카로운 눈
def ihun():
    p = P(); HB, HD, HL = '262c44', '141828', '4d63ac'
    p.fill(p.ell(32, 23, 15.5, 14) & (Y < 36), HB)
    torso = p.poly([(4, 64), (9, 55), (20, 50), (28, 48), (36, 48), (44, 50), (55, 55), (60, 64)])
    p.fill(torso, '1e2234'); p.fill(torso & (X > 41), '151826', False)
    neck(p, 'f0ceb4', 'd4a48c')
    p.fill(p.poly([(22, 49), (28, 44), (29, 56), (24, 60)]) | p.poly([(42, 49), (36, 44), (35, 56), (40, 60)]), '2a3050')  # high collar
    p.fill(p.poly([(28, 46), (29, 56), (27, 57)]) | p.poly([(36, 46), (35, 56), (37, 57)]), HL, False)
    p.fill(p.poly([(29, 50), (35, 50), (32, 60)]), '0e0e16')
    p.fill(p.line([(44, 53), (52, 58)]), '3a4466', False)  # strap
    hd = face(p, 'f0ceb4', 'd4a48c', chin=45, wide=12.5)
    eye(p, 26, 29, False, ('141c34', '3a5488', '7a98d0'), sharp=True)
    eye(p, 38, 29, True, ('141c34', '3a5488', '7a98d0'), sharp=True)
    p.fill(p.line([(22, 25), (28, 27)]) | p.line([(35, 27), (41, 25)]), HD)
    p.px(33, 35, 'd09c86'); p.px(33, 36, 'c08a76')
    p.fill(p.line([(30, 40), (34, 40)]), 'a86058')
    p.fill(p.line([(36, 33), (39, 31)]), 'e8b8a4', False)  # old scar on the cheek
    bang = p.ell(32, 22, 16, 13.5) & (Y < zig([(15, 34), (17, 25), (20, 31), (23, 23), (26, 29), (28, 22), (31, 30), (34, 22), (36, 28), (39, 23), (42, 31), (44, 24), (47, 34), (49, 30)]))
    bang_shadow(p, hd, bang, 'd4a48c'); hair_shade(p, bang, HB, HD, HL, cy=10, ring=10)
    p.outline(k=0.4); return p

# ---------- 윤솔: A급 서포터, 관리국 기록관. 갈색 단발, 안경, 부드러운 눈
def sol():
    p = P(); HB, HD, HL = '6a4232', '442a22', 'b07a52'
    back = p.ell(32, 25, 17, 16) | p.poly([(15, 25), (49, 25), (51, 47), (46, 50), (18, 50), (13, 47)])
    hair_shade(p, back, HB, HD, HL, cy=12, ring=13)
    torso = p.poly([(5, 64), (10, 56), (20, 51), (28, 49), (36, 49), (44, 51), (54, 56), (59, 64)])
    p.fill(torso, '2e3a6a'); p.fill(torso & (X > 41), '222c52', False)
    neck(p, 'f6d6c0', 'dcac96')
    p.fill(p.poly([(27, 48), (32, 56), (37, 48), (39, 52), (32, 60), (25, 52)]), 'f2f2f6')
    p.fill(p.poly([(29, 50), (35, 50), (32, 56)]), 'f6d6c0')
    p.fill(rect(41, 56, 44, 58), 'd8b860'); p.px(42, 56, 'fff0b0')  # badge
    hd = face(p, 'f6d6c0', 'dcac96', chin=45, wide=12.5)
    eye(p, 26, 29, False, ('3a2018', '8a5028', 'd49a5c'))
    eye(p, 38, 29, True, ('3a2018', '8a5028', 'd49a5c'))
    p.fill(p.line([(22, 25), (25, 24), (28, 25)]) | p.line([(35, 25), (38, 24), (41, 25)]), '5a3a2c')
    for x0 in (21, 33):   # glasses
        fr = rect(x0, 27, x0 + 10, 36) & ~rect(x0 + 1, 28, x0 + 9, 35)
        p.fill(fr, '5a3a32', False); p.px(x0 + 1, 29, 'ffffff'); p.px(x0 + 2, 28, 'ffffff')
    p.fill(rect(31, 29, 33, 30), '5a3a32', False)
    p.px(32, 36, 'd8a08c')
    for x, y in [(30, 40), (31, 41), (32, 41), (33, 40)]: p.px(x, y, 'c06e6e')
    for x in (23, 24, 39, 40): p.px(x, 38, 'f2aaa0')
    bang = p.ell(32, 23, 17, 14.5) & (Y < zig([(14, 38), (16, 26), (19, 30), (22, 25), (26, 29), (30, 23), (34, 27), (38, 23), (42, 28), (45, 24), (48, 30), (50, 38)]))
    side = p.poly([(14, 26), (20, 26), (21, 42), (18, 47), (13, 42)]) | p.poly([(50, 26), (44, 26), (43, 42), (46, 47), (51, 42)])
    bang_shadow(p, hd, bang | side, 'dcac96'); hair_shade(p, bang | side, HB, HD, HL, cy=12, ring=13)
    p.fill(p.line([(43, 22), (46, 21)], 2), 'e8ecf8', False)  # hairpin
    p.outline(k=0.4); return p

# ---------- 리세: 77층 공주. 은빛 긴 머리, 검은 상복 베일, 붉게 운 눈
def rise():
    p = P(); HB, HD, HL = 'e6dcc6', 'b8aa92', 'fffaf0'; VEIL = '1c1624'
    p.fill(p.poly([(10, 18), (54, 18), (61, 64), (3, 64)]), VEIL)
    lace = p.poly([(10, 18), (54, 18), (61, 64), (3, 64)]) & ((((X + Y) % 4) == 0) & ((X % 2) == 0)) & (Y > 40)
    p.fill(lace, '3a3046', False)
    back = p.ell(32, 25, 16, 15) | p.poly([(16, 25), (48, 25), (52, 64), (12, 64)])
    hair_shade(p, back, HB, HD, HL, cy=12, ring=12)
    torso = p.poly([(8, 64), (13, 56), (22, 52), (28, 50), (36, 50), (42, 52), (51, 56), (56, 64)])
    p.fill(torso, '201a28'); p.fill(torso & (X > 40), '16121e', False)
    neck(p, 'f8e2d6', 'e0b8a8')
    p.fill(rect(28, 47, 36, 52), '201a28'); p.fill(rect(28, 47, 36, 48) & ((X % 2) == 0), 'e8e4ec')  # lace collar
    p.fill(p.poly([(30, 54), (34, 54), (33, 60), (32, 58), (31, 60)]), 'f0ecf4')  # white mourning ribbon
    hd = face(p, 'f8e2d6', 'e0b8a8', chin=44, wide=12)
    eye(p, 26, 30, False, ('4a0c18', 'a82434', 'f07282'), tear=True)
    eye(p, 38, 30, True, ('4a0c18', 'a82434', 'f07282'))
    for x in (23, 24, 25, 38, 39, 40): p.px(x, 36, 'f0b4b0')    # eyes red from crying
    p.fill(p.line([(23, 27), (28, 26)]) | p.line([(35, 26), (40, 27)]), 'c8b498')
    p.px(32, 37, 'e4b4a4')
    p.fill(rect(31, 41, 33, 42), 'b87878')
    bang = p.ell(32, 23, 16, 14) & (Y < zig([(16, 30), (18, 28), (22, 29), (26, 28), (30, 29), (34, 28), (38, 29), (42, 28), (46, 29), (48, 30)]))
    hime = rect(17, 26, 21, 47) | rect(43, 26, 47, 47)
    bang_shadow(p, hd, bang | hime, 'e0b8a8'); hair_shade(p, bang | hime, HB, HD, HL, cy=12, ring=12)
    cap = p.ell(32, 23, 18, 15) & (Y < 21 - np.abs(X - 32) * 0.15)
    p.fill(cap, VEIL); p.fill(cap & (Y >= 19.5 - np.abs(X - 32) * 0.15) & ((X % 2) == 0), '4a3e58', False)
    p.outline(k=0.35); return p

# ---------- 상복의 왕: 투구 틈의 흰빛, 수질 두른 왕관, 삼베 두건
def king():
    p = P(); HEMP, HEMPD = 'cfc6b0', '9c927c'
    hood = p.poly([(13, 14), (51, 14), (61, 64), (3, 64)])
    p.fill(hood, HEMP); p.fill(hood & ((((X + Y) % 4) == 0) | (((X - Y) % 4) == 0)), 'b4aa92', False); p.fill(hood & (X > 40), HEMPD, False)
    p.fill(hood & (np.sin(X * 0.9) > 0.8) & (Y > 40), '9a8c70', False)
    for cx in (12, 52):
        for k, (r, col) in enumerate([(13, '2a2838'), (10, '3c3a52'), (7, '22202e')]):
            p.fill(p.ell(cx, 60 + k * 2, r, 7) & (Y < 64), col)
    p.fill(p.poly([(22, 50), (42, 50), (46, 64), (18, 64)]), '262434'); p.fill(p.line([(32, 51), (32, 64)]), 'f4f4ff', False)
    helm = p.poly([(20, 15), (44, 15), (47, 23), (47, 43), (41, 50), (32, 53), (23, 50), (17, 43), (17, 23)])
    p.fill(helm, '2e2c40'); p.fill(helm & (X < 25), '4a4664', False); p.fill(helm & (X > 40), '1c1a28', False)
    p.fill(p.line([(32, 15), (32, 26)]), '5a5678', False)
    p.fill(rect(20, 28, 45, 30), 'ffffff', False); p.fill(rect(22, 30, 43, 31), 'c8ccff', False)  # visor light
    p.fill(rect(31, 32, 33, 44), 'd8dcff', False)
    for y in (36, 40): 
        for x in (25, 27, 37, 39): p.px(x, y, 'b0b4f0')
    cr = p.poly([(18, 15), (18, 7), (21, 11), (24, 3), (27, 10), (32, 0), (37, 10), (40, 3), (43, 11), (46, 7), (46, 15)])
    p.fill(cr, '9a8a5a'); p.fill(cr & (X > 36), '6a5a3a', False); p.fill(cr & (X < 24) & (Y > 9), 'c8b47a', False)
    band = rect(17, 13, 48, 16); p.fill(band, 'c8b080'); p.fill(band & (((X + Y) % 2) == 0), '7a6238', False)  # suji
    p.fill(p.poly([(17, 16), (12, 30), (8, 46), (14, 36), (17, 26)]) | p.poly([(47, 16), (52, 30), (56, 46), (50, 36), (47, 26)]), HEMP)
    p.outline('0c0a12'); return p

os.makedirs(OUT, exist_ok=True)
sheet = Image.new('RGBA', (4 * 64 * 3 + 5 * 12, 64 * 3 + 24), (238, 240, 246, 255))
for i, (name, fn) in enumerate([('ihun', ihun), ('sol', sol), ('rise', rise), ('king', king)]):
    img = fn().save(f'{OUT}/{name}.png')
    big = img.resize((192, 192), Image.NEAREST)
    x = 12 + i * (192 + 12); ImageDraw.Draw(sheet).rectangle([x - 2, 10, x + 193, 205], fill=(220, 225, 240, 255))
    sheet.alpha_composite(big, (x, 12))
sheet.convert('RGB').save(f'{OUT}/portraits-sheet.png')
print('ok')
