# 본 게임 32챕터 물건 아이콘 (16x16, 자동 외곽선). 사용: python3 tools/pixel/icons_main32.py <폴더> [이름 …]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icons_main import icon, I, render
I.clear()

icon('loan32', 'p:fff4d4 P:dcc490 l:a08c68 b:3c5ca8 r:d83c34 R:a42820 y:f8d030 Y:c89818', """
................
.pppppppppppppp.
.pbbbbbbpprrrrp.
.pppppppprpppprp
.pllllllprprrprp
.pppppppprprrprp
.pllllpprrpppprp
.pppppprrrrrrrp.
.plllppprppppRp.
.pppppprprrrpRP.
.yyyyyyrprprprP.
.YYYYYYrprrrprP.
.pppppprpppprPP.
.PPPPPPPrrrrPPP.
................
................""")

icon('candy32', 'w:ffffff W:dce8f0 b:a8c0d4 g:3c9c6c G:2c7450 r:e8e0c8 y:f4ecc8', """
................
................
.....wwwwww.....
....wwwwwwWb....
...wwWwwwWWb....
...wwwwwwwWb....
...wWwwwWwWb....
...bbbbbbbbb....
......gggggggg..
.....gyyyyyyyyg.
.....gyggyggyyG.
.....gyyyyyyyyG.
.....gyggyyggyG.
.....gyyyyyyyyG.
......GGGGGGGG..
................""")

icon('seed32', 'p:f8ecc8 P:d8bc80 g:4c9c4c G:2c6c34 w:ffffff W:dce4ec r:d84038 s:8c5c34', """
................
..pppppppppppp..
..PPPPPPPPPPPP..
..prrrrrrrrrrp..
..pppggpgpgppp..
..ppppgggggppp..
..pppppggGpppp..
..ppppwwwwpppp..
..pppwwwwwWppp..
..pppwwwwwWppp..
..ppppwwwWpppp..
..pppppwWppppp..
..ppppppWppppp..
..PPPPPPPPPPPP..
...s..s...s.....
................""")

icon('soy32', 'b:c89858 B:9c6c38 l:e8c488 d:744c24 r:ecd8a0 R:b89c60', """
.......RR.......
......R..R......
......R..R......
.......RR.......
..bbbbbrrbbbbb..
.blllllrrlllbbB.
.blbbbbrrbbdbbB.
.brrrrrrrrrrrrB.
.bRRRRRrrRRRRRB.
.bbbdbbrrbbbbbB.
.bbbbbbrrbbbbBB.
.bbdbbbrrbbdbBB.
.bbbbbbrrbbbbBB.
.BBBBBBRRBBBBBB.
..BBBBBBBBBBBB..
................""")
def main():
    out = sys.argv[1]; names = sys.argv[2:] or list(I); os.makedirs(out, exist_ok=True)
    for n in names: render(n).save(os.path.join(out, n + '.png'))
    print('ok', *names)
if __name__ == '__main__': main()
