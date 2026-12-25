"""main/img 폴더에 실제로 있는 그림 목록을 main/js/assets.js로 만든다.
그림을 새로 넣거나 지운 뒤 다시 돌린다. 목록에 없는 그림은 화면에서 이름·기본 실루엣으로 대신한다."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2] / "main"


def names(sub):
    return sorted(p.stem for p in (ROOT / "img" / sub).glob("*.png"))


def main():
    out = ["// tools/main/assets.py가 만든 파일. 손으로 고치지 않는다."]
    for const, sub in (("SCENES", "scenes"), ("BOSSES", "bosses"), ("PORTRAITS", "portraits"), ("ITEM_ICONS", "items"), ("KEYS", "keys")):
        out.append(f"export const {const} = new Set({names(sub)});".replace('"', "'"))
    (ROOT / "js" / "assets.js").write_text("\n".join(out) + "\n", encoding="utf-8")
    print({sub: len(names(sub)) for sub in ("scenes", "bosses", "portraits", "items", "keys")})


if __name__ == "__main__":
    main()
