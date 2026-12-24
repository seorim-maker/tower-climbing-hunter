"""본 게임 이야기 데이터 빌더 공통 조각. 각 챕터 파일이 main/data/<id>.json을 만든다.

- T(이름, 대사) / PB(쪽 나눔) / note(안내) / sec(비밀 카드)
- pick(): 선택지 하나. label은 행동·의도만 적는다 (PC 대사·감정 금지).
  narr(기록에 남는 말)과 seen(상대 화면에 보이는 말)은 label에서 저절로 만든다. 비밀스러운 행동이면 seen을 따로 준다.
- Chapter: 장면을 모으는 상자. each(각자 고르기) / agree(같이 고르기) / solo(혼자) / say(말하기) / talk(대화) / battle / hub
"""
import json
import os
import re

PB = '---'
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
DATA = os.path.join(ROOT, 'main', 'data')
IS_T, IS_H = {"char": "taeha"}, {"char": "hanryeong"}

# 브금 이름 (파일이 오기 전에는 main/js/bgm.js가 비슷한 연주로 대신한다)
B_SPRING, B_NIGHT, B_RUSH, B_RANK, B_SMILE, B_MARGIN = ("bgm_45_spring_seoul", "bgm_46_seoul_night_lights", "bgm_47_gate_rush",
                                                         "bgm_48_rank_break", "bgm_49_smiling_calamity", "bgm_50_margin_notes")
B_BLANK, B_HAND, B_STORY, B_CURTAIN, B_QUIET = ("bgm_51_blank_page", "bgm_52_handshake", "bgm_53_storybook_city",
                                                "bgm_54_curtain_call", "bgm_55_quiet_evidence")
B_TITLE, B_END = "bgm_67_main_title", "bgm_68_main_ending"
B_STOREFRONT, B_FORGE, B_AUCTION, B_PURSUIT, B_TABLE = ("bgm_26_maneria_store", "bgm_27_forge_workshop", "bgm_28_pandora_auction",
                                                         "bgm_36_night_pursuit", "bgm_38_quiet_table")

# 막대: 한 사람 화면에만 보인다. 설명은 커서를 올렸을 때만 나온다
METER = [
    {"var": "rep", "char": "taeha", "label": "평판", "short": "📋", "max": 100, "unit": "",
     "desc": "관리국과 시민이 강태하를 보는 눈. 사람을 지키고 절차를 지키면 오르고, 다친 사람이 나오거나 약속을 어기면 내려간다.",
     "hint": "60 이상이면 관리국 시설과 상점이 조금 싸지고, 협조를 얻기 쉬워진다."},
    {"var": "mask", "char": "hanryeong", "label": "의심", "short": "🎭", "max": 100, "unit": "",
     "desc": "신한령이 감추고 있는 것을 누군가 눈치챈 정도. 수상한 짓을 들키면 오르고, 그럴듯한 이유를 만들어 두면 내려간다. 신한령에게만 보인다.",
     "hint": "높으면 관리국과 평의회 양쪽의 눈이 가까워진다. 낮을수록 움직이기 편하다."},
]


def T(who, text):
    """대사 한 줄"""
    return {"who": who, "text": text}


def note(t):
    return '※ ' + t


def ch(text, **kw):
    """선택지 결과 하나 (lines + 효과)"""
    out = {"lines": text if isinstance(text, list) else [text]}
    out.update(kw)
    return out


def sec(id_, title, text, **kw):
    """비밀 정보 (핸드아웃)"""
    out = {"id": id_, "title": title, "text": text}
    out.update(kw)
    return out


def memo(t, imp=False):
    return {"t": t, "imp": imp}


# ------------------------------------------------------------ 현재형 → 과거형 ("문을 연다" → "문을 열었다")
_IRREG = [
    ("가로지른다", "가로질렀다"), ("기어오른다", "기어올랐다"), ("거스른다", "거슬렀다"),
    ("에게 묻는다", "에게 물었다"), ("묻는다", "물었다"), ("듣는다", "들었다"), ("걷는다", "걸었다"), ("싣는다", "실었다"),
    ("돕는다", "도왔다"), ("눕는다", "누웠다"), ("줍는다", "주웠다"), ("굽는다", "구웠다"), ("집는다", "집었다"),
    ("짓는다", "지었다"), ("긋는다", "그었다"), ("붓는다", "부었다"), ("잇는다", "이었다"), ("젓는다", "저었다"), ("낫는다", "나았다"),
    ("연다", "열었다"), ("만든다", "만들었다"), ("민다", "밀었다"), ("내민다", "내밀었다"), ("건다", "걸었다"), ("든다", "들었다"),
    ("판다", "팔았다"), ("푼다", "풀었다"), ("돈다", "돌았다"), ("단다", "달았다"), ("턴다", "털었다"), ("끈다", "껐다"), ("이끈다", "이끌었다"),
    ("끌고 간다", "끌고 갔다"), ("쓴다", "썼다"), ("쓸어 담는다", "쓸어 담았다"), ("간다", "갔다"), ("고른다", "골랐다"), ("오른다", "올랐다"),
    ("부른다", "불렀다"), ("누른다", "눌렀다"), ("자른다", "잘랐다"), ("두른다", "둘렀다"), ("들른다", "들렀다"), ("흐른다", "흘렀다"),
    ("가른다", "갈랐다"), ("따른다", "따랐다"), ("서두른다", "서둘렀다"), ("모른다", "몰랐다"), ("찌른다", "찔렀다"), ("문지른다", "문질렀다"),
    ("본다", "보았다"), ("온다", "왔다"), ("한다", "했다"), ("된다", "되었다"), ("둔다", "두었다"), ("준다", "주었다"), ("춘다", "추었다"),
    ("않는다", "않았다"), ("있는다", "있었다"), ("산다", "샀다"), ("논다", "놀았다"), ("쏜다", "쏘았다"), ("비운다", "비웠다"), ("세운다", "세웠다"),
    ("채운다", "채웠다"), ("태운다", "태웠다"), ("지운다", "지웠다"), ("깨운다", "깨웠다"), ("띄운다", "띄웠다"), ("끼운다", "끼웠다"),
    ("나눈다", "나누었다"), ("맞춘다", "맞추었다"), ("멈춘다", "멈추었다"), ("감춘다", "감추었다"), ("늦춘다", "늦추었다"), ("낮춘다", "낮추었다"), ("비춘다", "비추었다"),
    ("바꾼다", "바꾸었다"), ("배운다", "배웠다"), ("뛴다", "뛰었다"), ("쥔다", "쥐었다"), ("쉰다", "쉬었다"), ("띤다", "띠었다"), ("뗀다", "뗐다"),
    ("선다", "섰다"), ("편다", "폈다"), ("켠다", "켰다"), ("건넨다", "건넸다"), ("보낸다", "보냈다"), ("꺼낸다", "꺼냈다"), ("잰다", "쟀다"), ("맨다", "맸다"),
    ("흔든다", "흔들었다"), ("기운다", "기울었다"), ("기울인다", "기울였다"), ("드린다", "드렸다"), ("잠근다", "잠갔다"), ("담근다", "담갔다"), ("안는다", "안았다"),
]
_IRREG.sort(key=lambda x: -len(x[0]))


def past(label):
    s = re.sub(r'\s*\([^)]*\)\s*$', '', label.strip())
    for a, b in _IRREG:
        if s.endswith(a):
            return s[:-len(a)] + b
    if s.endswith('는다'):
        stem = s[:-2]
        v = (ord(stem[-1]) - 0xAC00) % 588 // 28
        return stem + ('았다' if v in (0, 2, 8) else '었다')
    if s.endswith('다') and len(s) > 1:
        c = ord(s[-2]) - 0xAC00
        if 0 <= c < 11172 and c % 28 == 4:  # ㄴ 받침
            lead, vow = c // 588, c % 588 // 28
            if vow == 20:  # ㅣ → 였
                return s[:-2] + chr(0xAC00 + lead * 588 + 6 * 28 + 20) + '다'
            if vow in (0, 1, 4, 5, 6):  # ㅏㅐㅓㅔㅕ
                return s[:-2] + chr(0xAC00 + lead * 588 + vow * 28 + 20) + '다'
            return s[:-2] + chr(0xAC00 + lead * 588 + vow * 28) + '었다'
    return s


NARR_LOG = []


def pick(id_, label, ok, who=None, stat=None, dc=None, bad=None, best=None, worst=None, cond=None, narr=None, seen=None,
         fx=None, badfx=None, bestfx=None, worstfx=None, **kw):
    """선택지 하나. who: 'T' 태하만 / 'H' 한령만. ok·bad·best·worst는 결과 글(줄 목록), *fx는 효과"""
    out = {"id": id_, "label": label}
    conds = []
    if who:
        conds.append(IS_T if who == 'T' else IS_H)
    if cond:
        conds.append(cond)
    if conds:
        out["if"] = conds[0] if len(conds) == 1 else {"all": conds}
    out["narr"] = narr or "{me}은(는) " + past(label) + "."
    out["seen"] = seen or "{me}이(가) " + re.sub(r'\s*\([^)]*\)\s*$', '', label) + "."
    if not narr:
        NARR_LOG.append(out["narr"])
    if stat:
        out["stat"], out["dc"] = stat, dc
    fx = fx or {}
    res = {"success": ch(ok, **fx)}
    if bad is not None:
        res["fail"] = ch(bad, **(badfx or {}))
    if best is not None:
        res["crit"] = ch(best, **(bestfx if bestfx is not None else fx))
    if worst is not None:
        res["critFail"] = ch(worst, **(worstfx if worstfx is not None else (badfx or {})))
    out["results"] = res
    out.update(kw)
    return out


class Chapter:
    """장면 상자"""

    def __init__(self):
        self.nodes = {}

    def _put(self, nid, n, nxt, kw):
        assert nid not in self.nodes, nid
        if nxt:
            n["next"] = nxt
        n.update(kw)
        self.nodes[nid] = n
        return n

    def _base(self, title, place, bgm, day, h, text):
        n = {"title": title, "place": place, "bgm": bgm}
        if day is not None:
            n["clock"] = {"day": day, "h": h}
        n["text"] = text
        return n

    def each(self, nid, title, place, bgm, day, h, text, choices, nxt, **kw):
        """둘이 같은 자리에서 각자 하나씩 고른다"""
        n = {"joint": True, "mode": "each", **self._base(title, place, bgm, day, h, text)}
        if choices:
            n["choices"] = choices
        return self._put(nid, n, nxt, kw)

    def agree(self, nid, title, place, bgm, day, h, text, choices, nxt=None, **kw):
        """둘이 같은 것을 골라야 넘어간다"""
        n = {"joint": True, "mode": "agree", **self._base(title, place, bgm, day, h, text), "choices": choices}
        return self._put(nid, n, nxt, kw)

    def solo(self, nid, title, place, bgm, day, h, text, choices, nxt, **kw):
        """혼자 있는 장면"""
        n = {"split": True, **self._base(title, place, bgm, day, h, text)}
        if choices:
            n["choices"] = choices
        return self._put(nid, n, nxt, kw)

    def say(self, nid, title, place, bgm, day, h, text, nxt, prompt, silent, joint=True, **kw):
        n = {("joint" if joint else "split"): True, "type": "say", **self._base(title, place, bgm, day, h, text), "prompt": prompt, "silent": silent}
        return self._put(nid, n, nxt, kw)

    def talk(self, nid, npc, title, place, bgm, day, h, text, joint=True, **kw):
        n = {("joint" if joint else "split"): True, "type": "talk", "npc": npc, **self._base(title, place, bgm, day, h, text)}
        return self._put(nid, n, None, kw)

    def battle(self, nid, boss, title, place, bgm, day, h, text, win, lose, **kw):
        n = {"joint": True, "type": "battle", "revive": True, "boss": boss, **self._base(title, place, bgm, day, h, text), "win": win, "lose": lose}
        return self._put(nid, n, None, kw)

    def hub(self, nid, title, place, bgm, day, h, until, text, nxt, label, **kw):
        n = {"type": "hub", **self._base(title, place, bgm, day, h, text), "kitchen": {"max": 3}, "until": {"day": until[0], "h": until[1]}, "nextLabel": label}
        return self._put(nid, n, nxt, kw)


def split_views(data):
    """한 묘사에 문단(빈 줄)이 여럿이면 문단마다 따로 넣는다"""
    for n in data.get('nodes', {}).values():
        out = []
        for v in n.get('views') or []:
            parts = [x.strip() for x in v['text'].split('\n\n') if x.strip()]
            for i, t in enumerate(parts):
                w = dict(v, text=t)
                if isinstance(v.get('line'), int):
                    w['line'] = v['line'] + i
                out.append(w)
        if out:
            n['views'] = out


def dump(name, data):
    split_views(data)
    os.makedirs(DATA, exist_ok=True)
    path = os.path.join(DATA, name + '.json')
    with open(path, 'w') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(name, len(data.get('nodes', {})), 'nodes', os.path.getsize(path), 'bytes')
    if os.environ.get('NARR'):
        for x in NARR_LOG:
            print('  ', x)
