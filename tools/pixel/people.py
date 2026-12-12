import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from face2 import portrait, P, X, Y, rect, sh
from PIL import Image, ImageDraw
import numpy as np
OUT = sys.argv[1]
BLUE = '4d63ac'
PEOPLE = {
 # 플레이어
 'ihun': ('차이헌', dict(skin='warm', hair='262c44', style='messy', iris=('141c34', '3a5488', '7a98d0'), eyes='sharp', brows='straight', mouth='neutral', scar=[(36, 33), (39, 31)], outfit='coat', colors=('1e2234', BLUE, '0e0e16'))),
 'sol': ('윤솔', dict(skin='fair', hair='6a4232', style='bob', iris=('3a2018', '8a5028', 'd49a5c'), eyes='soft', brows='soft', mouth='smile', blush=1, glasses='5a3a32', pin='e8ecf8', outfit='uniform', colors=('2e3a6a', 'f2f2f6', BLUE))),
 # 77층
 'rise': ('리세', dict(skin='pale', hair='e6dcc6', style='hime', iris=('4a0c18', 'a82434', 'f07282'), eyes='round', brows='worried', mouth='small', lip='b87878', tear=1, veil='1c1624', outfit='dress', colors=('201a28', 'f0ecf4'), age='young')),
 'kael': ('카엘', dict(skin='fair', hair='8a6a48', style='short', iris=('2a2a1a', '5a6a3a', '9aaa6a'), eyes='tired', brows='worried', mouth='neutral', outfit='armor', colors=('2a2838', '8a8aa8'), age='young')),
 'oren': ('오렌', dict(skin='old', hair='e8e4dc', style='slick', iris=('2a2030', '5a4a70', '9a8ab0'), eyes='old', brows='thick', mouth='neutral', beard='long', beard_col='ece8e0', outfit='robe', colors=('2a2030', 'f0ecf0', '6a3a8a'), age='old')),
 # 하란·관리국·청람
 'seojin': ('한서진', dict(skin='old', hair='7a7a80', style='bun', iris=('1a2030', '3a4a6a', '7a8aaa'), eyes='narrow', brows='straight', mouth='smirk', outfit='coat', colors=('2a3458', BLUE, 'e8e8f0'), wrinkles=1)),
 'baekmun': ('백문', dict(skin='old', hair='d8d8d8', style='slick', iris=('2a2420', '5a4a3a', '9a8a7a'), eyes='old', brows='soft', mouth='smile', glasses='8a7a50', glass_shape='round', outfit='shirt', colors=('6a6a5a', 'e8e4d8'), age='old')),
 'mirae': ('정미래', dict(skin='fair', hair='1a1a24', style='ponytail', iris=('141420', '3a3a5a', '7a7aa0'), eyes='sharp', brows='straight', mouth='neutral', outfit='uniform', colors=('1e2440', 'f4f4f8', '1e2440'))),
 'ina': ('서이나', dict(skin='fair', hair='5a3a2a', style='long', iris=('3a2018', '7a4a2a', 'c08a5a'), eyes='round', brows='soft', mouth='smile', blush=1, dimple=1, outfit='uniform', colors=('e8ecf4', 'ffffff', '5a9ad0'), age='young')),
 'hajun': ('백하준', dict(skin='warm', hair='3a2a22', style='short', iris=('2a1a12', '5a3a22', '9a6a42'), eyes='round', brows='raised', mouth='grin', outfit='jumper', colors=(BLUE, 'e8ecf8'), age='young')),
 # 흑린
 'doyun': ('마도윤', dict(skin='tan', hair='14161a', style='buzz', iris=('1a1410', '4a3a2a', '8a6a4a'), eyes='sharp', brows='angry', mouth='frown', stubble=1, scar=[(39, 29), (42, 32)], outfit='jumper', colors=('16181e', '2a3a3a'), age='big')),
 'seungjae': ('오승재', dict(skin='warm', hair='2a2a2e', style='swept', iris=('1a1a1a', '3a3a3a', '7a7a7a'), eyes='narrow', brows='straight', mouth='neutral', outfit='jumper', colors=('16181e', '2a3a3a'), bandage=1)),
 'hanbyeol': ('한별', dict(skin='fair', hair='3a3048', style='short', iris=('2a2038', '5a4a78', '9a8ac0'), eyes='round', brows='soft', mouth='small', outfit='jumper', colors=('16181e', '2a3a3a'), age='young')),
 # 해운·백야·무소속
 'ryugang': ('류강', dict(skin='tan', hair='2a2220', style='short', iris=('1a1410', '4a3a2a', '8a6a4a'), eyes='soft', brows='thick', mouth='grin', stubble=1, outfit='jumper', colors=('2a5a6a', 'e8f0f0'), age='big')),
 'jia': ('문지아', dict(skin='warm', hair='4a3020', style='ponytail', iris=('2a1a10', '6a4a2a', 'a88050'), eyes='round', brows='worried', mouth='small', blush=1, outfit='jumper', colors=('3a7a8a', 'f0f0f0'), age='young')),
 'taeo': ('권태오', dict(skin='warm', hair='4a4448', style='swept', iris=('201a1a', '4a3a3a', '8a7a7a'), eyes='tired', brows='straight', mouth='smirk', stubble=1, outfit='coat', colors=('4a4038', '8a7a5a', '2a2420'), wrinkles=1)),
 'selin': ('진세린', dict(skin='pale', hair='d8dce8', style='long_straight', iris=('1a2a3a', '4a7a9a', '9ac8e0'), eyes='narrow', brows='straight', mouth='neutral', outfit='coat', colors=('e8ecf4', '9ac8e0', 'c8d0e0'))),
 'hayul': ('진하율', dict(skin='pale', hair='f0f2f8', style='long', iris=('1a2a3a', '4a7a9a', '9ac8e0'), eyes='sharp', brows='straight', mouth='neutral', outfit='coat', colors=('f4f6fa', '9ac8e0', 'd8dce8'))),
 # 지상
 'mom': ('어머니', dict(skin='old', hair='3a2a2a', style='bun', iris=('2a1a14', '5a3a2a', '9a7a5a'), eyes='old', brows='soft', mouth='smile', outfit='apron', colors=('c86a5a', 'f4f0e8'), age='old', blush=1)),
 'yunseo': ('오윤서', dict(skin='fair', hair='1e1a1e', style='long_straight', iris=('1a1418', '3a2a30', '7a6a70'), eyes='tired', brows='worried', mouth='frown', outfit='shirt', colors=('1a1a1e', 'f0f0f0'))),
 'photographer': ('사진관 주인', dict(skin='old', hair='c8c4c0', style='swept', iris=('2a2420', '5a4a3a', '9a8a7a'), eyes='old', brows='soft', mouth='smile', glasses='3a3a3a', outfit='shirt', colors=('8a6a4a', 'f0ece4'), age='old')),
 # 79층
 'gyeol': ('한결', dict(skin='fair', hair='f0a8c0', style='slick', iris=('3a1a2a', 'c04070', 'ff90b8'), eyes='closed', brows='raised', mouth='grin', outfit='uniform', colors=('ffffff', 'ffe0ec', 'f080a8'))),
 'gatekeeper': ('문지기', dict(skin='fair', hair='e8c890', style='short', iris=('3a2a1a', '6a4a2a', 'a07a4a'), eyes='round', brows='raised', mouth='grin', outfit='uniform', colors=('f4a8c4', 'ffffff', 'ffe070'))),
 'iul': ('이울', dict(skin='fair', hair='4a3a2a', style='short', iris=('2a1a14', '5a3a2a', '9a6a4a'), eyes='child', brows='worried', mouth='frown', blush=1, tear=1, outfit='shirt', colors=('f0a8c0', 'ffffff'), age='child')),
 # 80층
 'dallae': ('달래', dict(skin='old', hair='e8e8ec', style='bun', iris=('2a2a2a', '5a5a5a', '9a9a9a'), eyes='closed', brows='soft', mouth='smile', outfit='shirt', colors=('2a3458', 'c8d0e0'), age='old', wrinkles=1)),
 'haesu': ('해수', dict(skin='tan', hair='e0dcd4', style='buzz', iris=('2a2420', '5a4a3a', '9a8a7a'), eyes='old', brows='thick', mouth='neutral', beard='short', beard_col='e8e4dc', outfit='shirt', colors=('3a6a8a', 'e8e4d8'), age='old')),
 # 81층
 'barkan': ('바르칸', dict(skin='tan', hair='f0ece4', style='long', iris=('2a1a10', '5a3a20', '9a7040'), eyes='old', brows='thick', mouth='neutral', beard='long', beard_col='f4f0e8', hat='fur', outfit='felt', colors=('8a2a2a', 'd8b060'), age='old')),
 'ulan': ('울란', dict(skin='tan', hair='1a1418', style='long', iris=('2a1a10', '6a4a2a', 'c09050'), eyes='narrow', brows='straight', mouth='small', paint='f0ece8', hat='shaman', outfit='felt', colors=('3a3a6a', 'd8b060'), age='young')),
}

def king():
    p = P()
    for cx in (12, 52):
        for k, (r, col) in enumerate([(13, '2a2838'), (10, '3c3a52'), (7, '22202e')]):
            p.fill(p.ell(cx, 60 + k * 2, r, 7) & (Y < 64), col)
    p.fill(p.poly([(22, 50), (42, 50), (46, 64), (18, 64)]), '262434'); p.fill(p.line([(32, 51), (32, 64)]), 'f4f4ff', False)
    hood = p.poly([(17, 14), (47, 14), (50, 40), (44, 52), (20, 52), (14, 40)])
    p.fill(hood, 'b0a68e'); p.fill(hood & ((((X + Y) % 4) == 0) | (((X - Y) % 4) == 0)), '948a72', False); p.fill(hood & (X > 40), '7a7260', False)
    helm = p.poly([(20, 15), (44, 15), (46, 23), (46, 43), (41, 50), (32, 53), (23, 50), (18, 43), (18, 23)])
    p.fill(helm, '2e2c40'); p.fill(helm & (X < 25), '4a4664', False); p.fill(helm & (X > 40), '1c1a28', False)
    p.fill(p.line([(32, 15), (32, 26)]), '5a5678', False)
    p.fill(rect(21, 28, 44, 30), 'ffffff', False); p.fill(rect(23, 30, 42, 31), 'c8ccff', False)
    p.fill(rect(31, 32, 33, 44), 'd8dcff', False)
    for y in (36, 40):
        for x in (25, 27, 37, 39): p.px(x, y, 'b0b4f0')
    p.fill(p.line([(19, 44), (24, 49)]) | p.line([(45, 44), (40, 49)]), 'e8ecff', False)
    cr = p.poly([(18, 15), (18, 7), (21, 11), (24, 3), (27, 10), (32, 0), (37, 10), (40, 3), (43, 11), (46, 7), (46, 15)])
    p.fill(cr, '9a8a5a'); p.fill(cr & (X > 36), '6a5a3a', False); p.fill(cr & (X < 24) & (Y > 9), 'c8b47a', False)
    band = rect(17, 13, 48, 16); p.fill(band, 'c8b080'); p.fill(band & (((X + Y) % 2) == 0), '7a6238', False)
    p.outline(k=.3); return p

os.makedirs(OUT, exist_ok=True)
names = {}
for pid, (name, spec) in PEOPLE.items():
    portrait(spec).save(f'{OUT}/{pid}.png'); names[pid] = name
king().save(f'{OUT}/king.png'); names['king'] = '상복의 왕'
ids = list(names)
cols = 10; rows = (len(ids) + cols - 1) // cols
sheet = Image.new('RGBA', (cols * 140 + 10, rows * 140 + 10), (238, 240, 246, 255))
for i, pid in enumerate(ids):
    im = Image.open(f'{OUT}/{pid}.png').resize((128, 128), Image.NEAREST)
    x, y = 10 + (i % cols) * 140, 10 + (i // cols) * 140
    ImageDraw.Draw(sheet).rectangle([x, y, x + 127, y + 127], fill=(222, 227, 242, 255)); sheet.alpha_composite(im, (x, y))
sheet.convert('RGB').save(os.path.join(os.path.dirname(os.path.abspath(OUT)), 'people-sheet.png'))
import json; json.dump(names, open(os.path.join(os.path.dirname(os.path.abspath(OUT)), 'people.json'), 'w'), ensure_ascii=False)
print(len(ids))
