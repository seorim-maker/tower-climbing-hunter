# 본 게임 31챕터 물건 아이콘 (16x16, 자동 외곽선). 사용: python3 tools/pixel/icons_main31.py <폴더> [이름 …]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icons_main import icon, I, render
I.clear()

icon('plainDie', 'w:ffffff W:d8e0f0 b:a8b8dc B:7c90c4 r:e04838', """
................
.......ww.......
.....wwwwWW.....
...wwwwwWWWWb...
..wwwwwwWWWbbb..
..wBBBBBBBBBBb..
..wwBwwrwwwBbb..
..wwBwwrrwwBbb..
..wWwBwwrwBWbb..
..WWwBwwrwBWbB..
..WWWwBwrBWbbB..
..WWWWwBBWbbBB..
...WWWWwbbbBB...
.....WWbbBB.....
.......bB.......
................""")

icon('openLoan', 'p:fff4d4 P:dcc490 l:a08c68 b:3c5ca8 r:d83c34 R:a42820 g:4c9e5c', """
................
................
.pppppppppppppp.
.pbbbbbbpppprrp.
.pppppppppprpPr.
.pllllllllprrPr.
.ppppppppppprrp.
.plllllpppppppP.
.pppprrrrrrppPP.
.plllrppppprpPP.
.ppprrrrrrrrpPP.
.pgggggggggppPP.
.pppppppppppPPP.
.PPPPPPPPPPPPPP.
................
................""")
def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(I); os.makedirs(out, exist_ok=True)
    for n in names: render(n).save(os.path.join(out, n + '.png'))
    print('ok', *names)
if __name__ == '__main__': main()
