import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from face2 import portrait, P, X, Y, rect, sh
from PIL import Image, ImageDraw
import numpy as np
OUT = sys.argv[1]
BLUE = '4d63ac'
PEOPLE = {
 # 16차 「탑의 만찬」 임시 두상 (기획서의 96x96 초상화가 오면 교체)
 'taeo': ('진태오', dict(skin='fair', hair='141418', style='messy', iris=('1a1a22', '6a6e7a', 'b8bcc8'), eyes='tired', brows='straight', mouth='neutral', outfit='coat', colors=('16161a', '2a2a30', '101014'))),
 'yujin': ('서유진', dict(skin='fair', hair='7a4a30', style='long', iris=('103a2a', '2a8a6a', '7ad0b0'), eyes='round', brows='soft', mouth='smile', pin='e8c040', outfit='uniform', colors=('243a6a', 'f4f4f8', 'd8b050'))),
 'baek': ('백도현', dict(skin='warm', hair='a8a4a0', style='slick', iris=('14141a', '3a3a42', '7a7a82'), eyes='narrow', brows='thick', mouth='grin', scar=[(21, 22), (25, 24)], outfit='armor', colors=('2a3a6a', 'c8a040', '1a2a4a'), age='big', wrinkles=1)),
 'alex': ('알렉산드르 코르네예프', dict(skin='pale', hair='f0e8d0', style='slick', iris=('1a3a5a', '6ab0e0', 'd0f0ff'), eyes='sharp', brows='straight', mouth='smirk', outfit='coat', colors=('f4f4f8', 'ffffff', 'd8dce4'))),
 'song': ('송만석', dict(skin='old', hair='b8b4ac', style='messy', iris=('1a1a1a', '3a3a3a', '6a6a6a'), eyes='old', brows='thick', mouth='frown', beard='short', beard_col='c8c4bc', outfit='apron', colors=('6a4a30', '3a3434'), age='old', wrinkles=1)),
 'charin': ('차린', dict(skin='fair', hair='6a1a2a', style='bob', iris=('3a2010', 'c08030', 'f0c060'), eyes='round', brows='raised', mouth='grin', blush=1, outfit='uniform', colors=('1a1a1e', 'f4f4f8', 'c82a3a'))),
 'jaemin': ('도재민', dict(skin='warm', hair='6a6a6e', style='slick', iris=('14141a', '2a2a32', '6a6a72'), eyes='narrow', brows='straight', mouth='neutral', glasses='c8ccd4', outfit='uniform', colors=('3a3e48', 'f4f4f8', 'c8a040'), wrinkles=1)),
 'rian': ('리안 드 발루아', dict(skin='pale', hair='e8e8f0', style='long_straight', iris=('3a0a10', 'c8202a', 'f06060'), eyes='sharp', brows='soft', mouth='smirk', outfit='uniform', colors=('f8f8fc', 'ffffff', 'b0102a'))),
 'haneul': ('강하늘', dict(skin='fair', hair='6a7a88', style='ponytail', iris=('1a1a22', '3a3a4a', '7a7a8a'), eyes='tired', brows='soft', mouth='small', glasses='d8b050', glass_shape='round', outfit='coat', colors=('f4f4f8', '2a8a8a', 'e8ecf0'))),
 'woojin': ('권우진', dict(skin='warm', hair='e8c040', style='messy', iris=('2a1a14', '6a4028', 'b07a4a'), eyes='sharp', brows='angry', mouth='smirk', outfit='coat', colors=('b0202a', 'e8c040', '7a1018'))),
 # 17차 Part 2 카이로 (Claude 픽셀 두상)
 'layla': ('라일라 하산', dict(skin='tan', hair='1e2a4a', style='long', iris=('2a1a10', '5a3a20', '9a6a40'), eyes='round', brows='straight', mouth='small', outfit='coat', colors=('6a6e78', 'f4f4f8', '2a7a8a'))),
 'karim': ('카림 엘사예드', dict(skin='deep', hair='4a4a4a', style='buzz', iris=('1a1410', '3a2a1a', '6a5030'), eyes='narrow', brows='thick', mouth='neutral', beard='short', beard_col='8a8a88', outfit='armor', colors=('8a7a5a', 'c8b088', '5a4a34'), age='big', wrinkles=1)),
 'aubert': ('마르셀 오베르', dict(skin='pale', hair='c8c0b0', style='slick', iris=('2a3a2a', '5a7a5a', 'a8c8a0'), eyes='narrow', brows='straight', mouth='smirk', glasses='d8b050', glass_shape='round', outfit='coat', colors=('3a2a22', 'f4f0e8', 'c8a040'), age='old', wrinkles=1)),
 'eunseo': ('우은서', dict(skin='warm', hair='2a2a30', style='buzz', iris=('1a1a1e', '3a3a40', '7a7a80'), eyes='sharp', brows='straight', mouth='neutral', outfit='coat', colors=('f4f4f8', 'ffffff', 'e8ecf0'))),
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
