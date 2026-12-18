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
 # 관리국·대응본부
 'seryn': ('오세린', dict(skin='pale', hair='14141c', style='ponytail', iris=('14141c', '2a2a3a', '6a6a7a'), eyes='narrow', brows='straight', mouth='neutral', outfit='uniform', colors=('1a1c24', 'f4f4f8', '2a2c38'))),
 'taesu': ('진태수', dict(skin='warm', hair='4a4a50', style='buzz', iris=('1a1a1a', '3a3a3a', '7a7a7a'), eyes='tired', brows='straight', mouth='neutral', stubble=1, outfit='jumper', colors=('e87a2a', 'f4e0c8'), wrinkles=1)),
 # 의료원
 'eunjae': ('서은재', dict(skin='warm', hair='2a2428', style='short', iris=('1a1414', '3a2a2a', '7a6a6a'), eyes='sharp', brows='straight', mouth='neutral', outfit='shirt', colors=('f8f8fc', 'e8ecf4'))),
 'yuha': ('강유하', dict(skin='fair', hair='2a2430', style='bob', iris=('1a1a2a', '3a4a6a', '8a9ac0'), eyes='tired', brows='soft', mouth='small', outfit='shirt', colors=('c8dcec', 'e8f0f8'), wrinkles=1)),
 # 망원동
 'minji': ('구민지', dict(skin='fair', hair='6a4030', style='ponytail', iris=('2a1a14', '6a4028', 'b07a4a'), eyes='round', brows='raised', mouth='grin', blush=1, outfit='apron', colors=('f4f0e8', 'c84a4a'))),
 'taeseok': ('윤태석', dict(skin='old', hair='c8c8cc', style='slick', iris=('1a1a1a', '3a3a3a', '6a6a6a'), eyes='old', brows='soft', mouth='smile', glasses='d8b060', glass_shape='round', outfit='coat', colors=('6a6a64', '8a8a80', 'f4f0e8'), age='old', wrinkles=1)),
 # 카이로
 'nadia': ('나디아 파루크', dict(skin='deep', hair='14100e', style='long', iris=('1a100a', '4a3018', '9a7040'), eyes='sharp', brows='raised', mouth='grin', outfit='shirt', colors=('f4f0e4', 'e8e0d0'))),
 # 탑이 만든 사람들
 'scarecrow': ('허수 촌장', dict(skin='straw', hair='b8904a', style='messy', iris=('0a0a0a', '1a1a1a', '3a3a3a'), eyes='round', brows='soft', mouth='small', outfit='jumper', colors=('8a3a2a', 'e8d098'), age='old')),
 'inspector': ('검표원', dict(skin='void', hair='1e2e2a', style='buzz', iris=('0a0e0c', '0a0e0c', 'd8b060'), eyes='closed', brows='straight', mouth='neutral', outfit='uniform', colors=('1e2e2a', 'd8b060', '2a3a36'))),
 'maru': ('마루', dict(skin='fair', hair='8a5a3a', style='messy', iris=('2a1a14', '6a4028', 'b07a4a'), eyes='child', brows='raised', mouth='grin', blush=1, outfit='jumper', colors=('b83a32', 'f4e0c8'), age='child')),
 'prompter': ('프롬프터', dict(skin='old', hair='d8d8dc', style='bun', iris=('2a1a14', '5a3a2a', '9a7a5a'), eyes='old', brows='soft', mouth='small', glasses='8a6a30', glass_shape='round', outfit='robe', colors=('2a1418', '3a1e22', 'd8a848'), age='old', wrinkles=1)),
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
