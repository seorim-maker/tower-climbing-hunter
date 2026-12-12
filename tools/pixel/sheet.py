import sys, os
from PIL import Image
d = sys.argv[1]; out = sys.argv[2]; names = sys.argv[3:] or sorted(f[:-4] for f in os.listdir(d) if f.endswith('.png'))
cols = 2; rows = (len(names) + cols - 1) // cols
sh = Image.new('RGB', (cols * 414, rows * 106), (255, 255, 255))
for i, n in enumerate(names):
    sh.paste(Image.open(f'{d}/{n}.png').convert('RGB'), ((i % cols) * 414, (i // cols) * 106))
sh.save(out)
