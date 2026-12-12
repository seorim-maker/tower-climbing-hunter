import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from face2 import portrait, P, X, Y, rect, sh
from PIL import Image, ImageDraw
import numpy as np
OUT = sys.argv[1]
BLUE = '4d63ac'
PEOPLE = {
 # 플레이어
 'haru': ('임하루', dict(skin='fair', hair='5a3a2a', style='messy', iris=('2a1a14', '6a4028', 'b07a4a'), eyes='round', brows='worried', mouth='small', blush=1, outfit='apron', colors=('f4f0e8', BLUE))),
 'sian': ('류시안', dict(skin='fair', hair='1e2438', style='swept', iris=('141c34', '3a5488', '8aa8e0'), eyes='closed', brows='soft', mouth='smile', outfit='coat', colors=('f2f2f6', BLUE, 'c8d0e0'))),
 # 관리국
 'myeongwoo': ('차명우', dict(skin='warm', hair='3a3a40', style='slick', iris=('1a1a22', '3a3a4a', '7a7a8a'), eyes='tired', brows='straight', mouth='neutral', stubble=1, outfit='uniform', colors=('2a3040', 'f4f4f8', BLUE), wrinkles=1)),
 'daon': ('서다온', dict(skin='fair', hair='2a2028', style='bob', iris=('2a1a14', '5a3a2a', '9a6a4a'), eyes='round', brows='straight', mouth='neutral', glasses='2a2a3a', glass_shape='round', pin='e8ecf8', outfit='shirt', colors=('e8ecf4', 'f4f4f8'))),
 'dohyeon': ('박도현', dict(skin='warm', hair='2a2a30', style='short', iris=('1a1a1a', '3a3a3a', '7a7a7a'), eyes='round', brows='worried', mouth='open', outfit='jumper', colors=('e87a2a', 'f4e0c8'))),
 # 망원동
 'dasom': ('임다솜', dict(skin='fair', hair='4a2e24', style='ponytail', iris=('2a1a14', '6a4028', 'b07a4a'), eyes='sharp', brows='raised', mouth='grin', outfit='shirt', colors=('c84a4a', 'f4f0e8'))),
 'boksun': ('복순 할머니', dict(skin='old', hair='d8d8dc', style='bun', iris=('2a1a14', '5a3a2a', '9a7a5a'), eyes='old', brows='soft', mouth='smile', outfit='apron', colors=('8a5a6a', 'f0ece4'), age='old', wrinkles=1)),
 # 헌터들
 'hajin': ('백하진', dict(skin='tan', hair='2a2420', style='buzz', iris=('1a1414', '4a3a3a', '8a7a7a'), eyes='sharp', brows='angry', mouth='frown', scar=[(38, 34), (42, 30)], stubble=1, outfit='coat', colors=('3a3a34', '6a6a5a', '1e1e1a'), age='big')),
 'caleb': ('케일럽 웨스트', dict(skin='pale', hair='e8c878', style='swept', iris=('1a2a3a', '3a6a9a', '8ac0e8'), eyes='sharp', brows='straight', mouth='grin', outfit='coat', colors=('1e1e24', 'c83a3a', 'f4f4f8'))),
 'yuchae': ('한유채', dict(skin='fair', hair='2a2a3a', style='ponytail', headband='c84a5a', headband_y=17, iris=('1a1a2a', '3a4a6a', '8a9ac0'), eyes='soft', brows='soft', mouth='smile', outfit='jumper', colors=('e87a2a', 'f4f0e8'))),
 # 탑과 문지기회
 'gardener': ('소금지기', dict(skin='old', hair='f4f4f8', style='long', iris=('2a2a3a', '5a5a6a', '9a9aaa'), eyes='closed', brows='soft', mouth='neutral', beard='long', beard_col='ffffff', outfit='robe', colors=('d8d4e4', 'f4f2f8', '8a86a4'), age='old', wrinkles=1)),
 'director': ('재단 사무국장', dict(skin='pale', hair='c8c8cc', style='slick', iris=('1a1a1a', '2a2a2a', '5a5a5a'), eyes='narrow', brows='straight', mouth='smirk', glasses='8a8a8a', outfit='uniform', colors=('f4f4f4', 'e8e8ec', 'c8c8d0'), wrinkles=1)),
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
