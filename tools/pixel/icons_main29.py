# 본 게임 29챕터 물건 아이콘 (16x16, 자동 외곽선). 사용: python3 tools/pixel/icons_main29.py <폴더> [이름 …]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icons_main import icon, I, render
I.clear()

icon('sixthLine', 'w:fffdf4 W:d8ccb4 k:8c94a4 b:3c3a44 r:e04848 g:4c9c54 y:ffffff', """
......gg........
.....rrrr.......
..wwwwrrwwwww...
..wwwwwwwwwwww..
..wkkkkkkkwwwW..
..wwwwwwwwwwwW..
..wkkkkkwwwwwW..
..wwwwwwwwwwwW..
..wkkkkkkkkwwW..
..wwwwwwwwwwwW..
..bbbbbbbbbbbW..
..byybyyybyybW..
..bbbbbbbbbbbW..
..wwwwwwwwwwwW..
...WWWWWWWWWWW..
................""")

icon('pencil29', 'y:f4b83c Y:c88820 w:ffe08c p:e87c7c P:b85458 s:b8c0c8 t:f0d0a8 T:c8a078 k:2c2830', """
................
...........pp...
..........pppP..
.........ssppP..
........yssPP...
.......wyyss....
......wyyYs.....
.....wyyYY......
....wyyYY.......
...wyyYY........
..twyYY.........
..ttYY..........
..ktT...........
..kk............
................
................""")

icon('tagHan', 'w:fffef8 W:d4ccc4 k:23242e r:c8504c s:e8ecf4 b:8c94a4', """
................
......rr........
.....rbbr.......
..wwwwrrwwwwww..
.wwwwwwwwwwwwwW.
.wwkwwkwkwkkkwW.
.wkwkwkwkwwwkwW.
.wkwkwkwkwkkkwW.
.wwwwwwwwwkwwwW.
.wkkwwkkwwkkkwW.
.wwwwwwwwwwwwwW.
.wwbbbbbbbbbwwW.
.wwwwwwwwwwwwwW.
..WWWWWWWWWWWW..
................
................""")

icon('tagTae', 'w:fffef8 W:d4ccc4 k:2c3f66 r:3c9c5c b:8cb89c', """
................
......rr........
.....rbbr.......
..wwwwrrwwwwww..
.wwwwwwwwwwwwwW.
.wkkkwkkkwwkwwW.
.wwwkwkwwwkkkwW.
.wwwkwkkkwwkwwW.
.wwkwwkwwwkwkwW.
.wwkwwkkkwwkwwW.
.wwwwwwwwwwwwwW.
.wwbbbbbbbbbwwW.
.wwwwwwwwwwwwwW.
..WWWWWWWWWWWW..
................
................""")

def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(I); os.makedirs(out, exist_ok=True)
    for n in names: render(n).save(os.path.join(out, n + '.png'))
    print('ok', *names)
if __name__ == '__main__': main()
