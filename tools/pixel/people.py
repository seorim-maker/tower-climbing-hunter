import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from face2 import portrait, P, X, Y, rect, sh
from PIL import Image, ImageDraw
import numpy as np
OUT = sys.argv[1]
BLUE = '4d63ac'
PEOPLE = {
 # 플레이어 (14차 판결이 나지 않는 도시)
 'dohee': ('채도희', dict(skin='warm', hair='16161c', style='short', iris=('14141a', '3a3438', '7a6a6a'), eyes='tired', brows='straight', mouth='neutral', scar=[(36, 43), (39, 42)], outfit='coat', colors=('1c1c22', '9a9aa4', '2a2a30'))),
 'eungyeol': ('문은결', dict(skin='pale', hair='4a3428', style='swept', iris=('1e1814', '4a3a2e', '8a7a6a'), eyes='soft', brows='soft', mouth='small', glasses='c8ccd4', outfit='coat', colors=('7a7a82', 'c8c8cc', '5a5a62'))),
 # 관리국·경찰
 'namgung': ('남궁현', dict(skin='warm', hair='34343a', style='slick', iris=('14141a', '2a2a32', '6a6a72'), eyes='narrow', brows='straight', mouth='smile', outfit='uniform', colors=('5a5e68', 'f4f4f8', '2a3a6a'), wrinkles=1)),
 'jinju': ('피진주', dict(skin='fair', hair='6a4030', style='ponytail', iris=('2a1a14', '6a4028', 'b07a4a'), eyes='round', brows='raised', mouth='grin', blush=1, outfit='shirt', colors=('f4f4f8', 'e0e4ec'))),
 'narae': ('지나래', dict(skin='fair', hair='1a1a22', style='bob', iris=('1a1a22', '3a3a4a', '7a7a8a'), eyes='soft', brows='straight', mouth='small', outfit='shirt', colors=('8a7a6a', 'f0ece4'))),
 'kwak': ('곽만석', dict(skin='old', hair='8a8a8e', style='buzz', iris=('1a1a1a', '3a3a3a', '6a6a6a'), eyes='tired', brows='thick', mouth='frown', stubble=1, outfit='jumper', colors=('5a4e40', 'e8e0d0'), age='old', wrinkles=1)),
 # 의료원
 'eunsu': ('나은수', dict(skin='warm', hair='2a2224', style='bob', iris=('1a1414', '3a2a2a', '7a6a6a'), eyes='soft', brows='soft', mouth='smile', masktop=1, outfit='shirt', colors=('b8c8d8', 'e8f0f8'))),
 'kyungmin': ('도경민', dict(skin='fair', hair='3a2a22', style='messy', iris=('1a1414', '3a2a2a', '7a6a6a'), eyes='tired', brows='worried', mouth='small', outfit='shirt', colors=('c8d4e0', 'e8f0f8'))),
 'minhoMom': ('한민호의 어머니', dict(skin='old', hair='5a5258', style='bun', iris=('1a1414', '3a2a2a', '6a5a5a'), eyes='old', brows='worried', mouth='small', outfit='shirt', colors=('6a6a7a', 'e0dcd4'), age='old', wrinkles=1)),
 'seoyun': ('김서윤', dict(skin='fair', hair='2a1e1a', style='ponytail', iris=('1a1414', '4a3428', '9a7a5a'), eyes='child', brows='raised', mouth='small', blush=1, outfit='jumper', colors=('e8a040', 'f4f0e8'), age='child')),
 # 74층 판결이 나지 않는 도시: 모두 흰 가면
 'osben': ('판관 오스벤', dict(skin='grey', hair='1a1816', style='slick', eyes='closed', mouth='neutral', mask='f4f2ec', mask_crack=[(26, 34), (25, 40)], outfit='robe', colors=('1e1a18', '2a2420', 'e8dcbc'), age='old')),
 'thea': ('테아', dict(skin='fair', hair='8a6a4a', style='long', eyes='closed', mouth='small', mask='f4f2ec', outfit='robe', colors=('7a7268', '5a5248', 'c8a050'))),
 'boro': ('보로', dict(skin='old', hair='d8d4cc', style='buzz', eyes='closed', mouth='neutral', mask='ece8e0', beard='short', beard_col='d8d4cc', outfit='apron', colors=('6a5a48', '8a7a5a'), age='old')),
 'has': ('원로 하스', dict(skin='old', hair='c8c4bc', style='bun', eyes='closed', mouth='neutral', mask='f0ece4', outfit='robe', colors=('4a4440', '3a3430', 'c8c8c8'), age='old')),
 'gatekeeper': ('성문지기', dict(skin='warm', hair='4a4038', style='buzz', eyes='closed', mouth='neutral', mask='f4f2ec', outfit='armor', colors=('8a8478', 'a89e8e', '6a6458'), age='big')),
 'maid': ('하녀', dict(skin='fair', hair='5a4a3a', style='bun', eyes='closed', mouth='neutral', mask='f4f2ec', outfit='apron', colors=('6a6a70', 'e8e4dc'))),
 'citizen': ('시민', dict(skin='warm', hair='6a5a48', style='short', eyes='closed', mouth='neutral', mask='f4f2ec', outfit='shirt', colors=('8a8478', 'a8a296'))),
}

os.makedirs(OUT, exist_ok=True)
names = {}
for pid, (name, spec) in PEOPLE.items():
    portrait(spec).save(f'{OUT}/{pid}.png'); names[pid] = name
ids = list(names)
cols = 10; rows = (len(ids) + cols - 1) // cols
sheet = Image.new('RGBA', (cols * 140 + 10, rows * 140 + 10), (238, 240, 246, 255))
for i, pid in enumerate(ids):
    im = Image.open(f'{OUT}/{pid}.png').resize((128, 128), Image.NEAREST)
    x, y = 10 + (i % cols) * 140, 10 + (i // cols) * 140
    ImageDraw.Draw(sheet).rectangle([x, y, x + 127, y + 127], fill=(222, 227, 242, 255)); sheet.alpha_composite(im, (x, y))
if 'img' not in OUT: sheet.convert('RGB').save(os.path.join(os.path.dirname(os.path.abspath(OUT)), 'people-sheet.png'))
print(len(ids))
