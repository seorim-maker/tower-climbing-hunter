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
 # 관리국·하란
 'jihwan': ('석지환', dict(skin='warm', hair='2a2a30', style='slick', iris=('1a1a22', '3a3a4a', '7a7a8a'), eyes='narrow', brows='straight', mouth='neutral', outfit='uniform', colors=('2a3040', 'f4f4f8', BLUE), wrinkles=1)),
 'eunseo': ('도은서', dict(skin='fair', hair='4a3428', style='bun', iris=('2a1a14', '5a3a2a', '9a6a4a'), eyes='round', brows='raised', mouth='open', glasses='3a3a3a', glass_shape='round', pin='3a5ab0', outfit='shirt', colors=('c8b090', 'f4f0e8'))),
 'heojin': ('허진', dict(skin='warm', hair='8a8a8a', style='short', iris=('1a1a1a', '3a3a3a', '7a7a7a'), eyes='narrow', brows='straight', mouth='smirk', glasses='6a6a6a', outfit='coat', colors=('f4f4f8', 'c8d8e8', 'e0e4ec'), wrinkles=1)),
 'grandma': ('할머니', dict(skin='old', hair='c8c8cc', style='bun', iris=('2a1a14', '5a3a2a', '9a7a5a'), eyes='old', brows='soft', mouth='neutral', outfit='apron', colors=('6a7a9a', 'f0ece4'), age='old', wrinkles=1)),
 # 청운 길드
 'taeyun': ('기태윤', dict(skin='warm', hair='1a1a22', style='messy', iris=('1a1414', '4a3a3a', '8a7a7a'), eyes='sharp', brows='angry', mouth='grin', outfit='coat', colors=('f0f0f4', '4a7a9a', 'c8d0d8'))),
 'ryeong': ('채이령', dict(skin='pale', hair='2a2a3a', style='long_straight', iris=('1a1a2a', '3a4a6a', '8a9ac0'), eyes='narrow', brows='straight', mouth='small', outfit='coat', colors=('f0f0f4', '8ac0d8', 'c8d0d8'))),
 'namgung': ('남궁혁', dict(skin='warm', hair='e8e8ec', style='buzz', iris=('1a1a1a', '3a3a3a', '6a6a6a'), eyes='sharp', brows='straight', mouth='neutral', scar=[(40, 27), (43, 33)], outfit='shirt', colors=('f4f4f8', 'e0e0e8'), wrinkles=1, age='big')),
 # 77층 열차
 'orhen': ('오르헨', dict(skin='old', hair='e8e8ec', style='slick', iris=('2a2a3a', '4a4a6a', '8a8aa8'), eyes='old', brows='thick', mouth='neutral', beard='short', beard_col='f0f0f4', outfit='uniform', colors=('1a1a24', 'd8d8e0', 'a8a8b8'), age='old')),
 'bella': ('벨라도나', dict(skin='pale', hair='e0e0e8', style='bun', iris=('2a1a2a', '5a3a5a', '9a7a9a'), eyes='old', brows='soft', mouth='small', lip='9a5a6a', outfit='dress', colors=('1a1420', 'e0dce8'), age='old', wrinkles=1)),
 'boro': ('보로', dict(skin='tan', hair='3a2a20', style='buzz', iris=('2a1a10', '5a3a20', '9a6a40'), eyes='round', brows='thick', mouth='grin', stubble=1, outfit='apron', colors=('f0ece4', 'c8c0b0'), age='big')),
 'misha': ('미샤', dict(skin='fair', hair='e0c890', style='bob', iris=('1a2a3a', '3a5a7a', '7aa0c8'), eyes='child', brows='soft', mouth='smile', blush=1, outfit='jumper', colors=('8a4a3a', 'e8d8c0'), age='child')),
 # 78층 노을골
 'hanol': ('한올', dict(skin='old', hair='f0f0f0', style='bun', iris=('2a2020', '5a4040', '9a7a7a'), eyes='tired', brows='soft', mouth='neutral', beard='long', beard_col='f4f4f4', outfit='robe', colors=('e8e0d0', 'c8b8a0', '8a6a4a'), age='old')),
 'mujin': ('무진', dict(skin='tan', hair='1a1a1a', style='short', iris=('2a1414', '6a2a2a', 'a85a5a'), eyes='tired', brows='thick', mouth='neutral', stubble=1, outfit='shirt', colors=('5a4a3a', 'c8b8a0'), age='big')),
 'yeonhwa': ('연화', dict(skin='warm', hair='2a1a1a', style='ponytail', headband='e8e0d0', headband_y=17, iris=('2a1a10', '6a3a20', 'b06a3a'), eyes='sharp', brows='straight', mouth='frown', scar=[(24, 38), (27, 37)], outfit='apron', colors=('5a3a2a', 'c89a70'))),
 'daru': ('다루', dict(skin='warm', hair='3a2a20', style='messy', iris=('2a1a10', '5a3a20', '9a6a40'), eyes='child', brows='raised', mouth='grin', blush=1, outfit='shirt', colors=('6a5a8a', 'e8d8c0'), age='child')),
 'yeoul': ('여울 할멈', dict(skin='old', hair='d8d8d8', style='long', iris=('2a2a2a', '5a5a5a', '9a9a9a'), eyes='closed', brows='soft', mouth='smile', outfit='robe', colors=('4a3a5a', 'c8b8d8', '8a6a4a'), age='old', wrinkles=1)),
 # 79층 극장
 'enoch': ('에녹', dict(skin='grey', hair='f0f0f4', style='long', iris=('2a2a3a', '5a5a7a', '9a9ac0'), eyes='tired', brows='worried', mouth='frown', outfit='coat', colors=('4a4a5a', 'c8c8d8', '2a2a3a'))),
 'lumi': ('루미', dict(skin='pale', paint='d8b088', hair='e8d8a0', style='hime', iris=('2a1a10', '6a4a2a', 'c09a6a'), eyes='round', brows='worried', mouth='small', tear=1, outfit='dress', colors=('f4f0ec', 'e8e0d0'), age='young')),
 'prompter': ('프롬프터', dict(skin='pale', paint='f4ece0', hair='1a1a1a', style='slick', iris=('1a1a1a', '1a1a1a', '1a1a1a'), eyes='closed', brows='raised', mouth='grin', outfit='uniform', colors=('1a1a1a', 'f4f4f4', 'c83a3a'), age='child')),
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
