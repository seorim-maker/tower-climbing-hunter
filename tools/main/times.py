"""시간·날짜를 한글 숫자로 쓴 글을 아라비아 숫자로 바꾼다 (유림 12-30: "여덟 시, 이러지 말고 8시 이렇게 숫자로").
python3 tools/main/times.py [파일 …]   글을 고쳐 쓴다 (기본: 이 폴더의 글 파일 모두)
check.py는 spelled()로 새 글에 남은 한글 시간이 있는지 본다."""
import glob
import os
import re
import sys

SD = {"영": 0, "공": 0, "일": 1, "이": 2, "삼": 3, "사": 4, "오": 5, "육": 6, "칠": 7, "팔": 8, "구": 9}
SU = {"십": 10, "백": 100, "천": 1000}
ONES = {"한": 1, "하나": 1, "두": 2, "세": 3, "네": 4, "다섯": 5, "여섯": 6, "일곱": 7, "여덟": 8, "아홉": 9}
TENS = {"열": 10, "스물": 20, "스무": 20, "서른": 30, "마흔": 40, "쉰": 50, "예순": 60, "일흔": 70, "여든": 80, "아흔": 90}
ABOUT = {"한두": "1~2", "두세": "2~3", "두어": "2~3", "서너": "3~4", "너덧": "4~5", "네댓": "4~5", "대여섯": "5~6", "예닐곱": "6~7", "일고여덟": "7~8", "엳아홉": "8~9", "여덟아홉": "8~9"}
MONTH = {"일": 1, "이": 2, "삼": 3, "사": 4, "오": 5, "유": 6, "칠": 7, "팔": 8, "구": 9, "시": 10, "십일": 11, "십이": 12}
DAY = {"하루": 1, "이틀": 2, "사흘": 3, "나흘": 4, "닷새": 5, "엿새": 6, "이레": 7, "여드레": 8, "아흐레": 9}

L = r"(?<![가-힣0-9])"
SINO = r"([일이삼사오육칠팔구영십백천]+)"
NAT = r"((?:(?:열|스물|서른|마흔|쉰|예순|일흔|여든|아흔) ?)?(?:다섯|여섯|일곱|여덟|아홉|한|두|세|네)|열|스무|서른|마흔|쉰|예순|일흔|여든|아흔)"
APX = "(" + "|".join(ABOUT) + ")"


def sino(t):
    """한자어 수 → 정수. 셈말이 아니면 None"""
    total = cur = 0
    last = 10 ** 9
    for c in t:
        if c in SU:
            if SU[c] >= last:
                return None
            total += (cur or 1) * SU[c]
            cur, last = 0, SU[c]
        else:
            if cur:
                return None
            cur = SD[c]
    return total + cur


def nat(t):
    t = t.replace(" ", "")
    for k, v in sorted(TENS.items(), key=lambda x: -len(x[0])):
        if t.startswith(k):
            r = t[len(k):]
            return v if not r else v + ONES[r] if r in ONES else None
    return ONES.get(t)


def _s(unit, tail="", gap=" ?"):
    rx = re.compile(L + SINO + gap + "(" + unit + ")" + tail)

    def go(m):
        n = sino(m[1])
        return m[0] if n is None else f"{n}{m[2]}"
    return rx, go


def _n(unit, tail="", out=None, skip=()):
    rx = re.compile(L + NAT + " ?(" + unit + ")" + tail)

    def go(m):
        n = nat(m[1])
        return m[0] if n is None or n in skip else f"{n}{out or m[2]}"
    return rx, go


def _a(unit, tail="", out=None):
    return re.compile(L + APX + " ?(" + unit + ")" + tail), lambda m: ABOUT[m[1]] + (out or m[2])


JOSA = {"를": "을", "가": "이", "는": "은", "면": "이면", "였": "이었", "로": "으로", "다": "이다", "라": "이라", "": ""}


def _year():
    """스무 해를 → 20년을 (받침이 생기므로 조사도 바꾼다)"""
    rx = re.compile(L + NAT + r" ?해(를|가|는|면|였|로|다|라|)(?=[^가-힣]|쯤|째|의|도|만|마다|나|치|$|(?<=였)|(?<=라)|(?<=면))")

    def go(m):
        n = nat(m[1])
        return m[0] if n is None or n == 1 else f"{n}년{JOSA[m[2]]}"
    return rx, go


END = r"(?=[^가-힣]|$|에|까지|가[^가-힣]|다[^가-힣]|의[^가-힣]|쯤|를|을|이[^가-힣]|면|마다|라[고서]|이?라|입니|예요|이에요|야[^가-힣]|는[^가-힣]|은[^가-힣]|부터|인[데지 ]|도[^가-힣]|로[^가-힣]|만[^가-힣]|만에|정각|이[다나면었던]|였|째|짜리|보다|간|치[^가-힣]|에요|요[^가-힣]|씩|이[^가-힣])"
RULES = [
    # 소수: 영 점 팔 초, 사 점 칠
    (re.compile(L + SINO + r" 점 ([일이삼사오육칠팔구영]+)(?=[ ,.”’\"]|$|초)"), lambda m: m[0] if sino(m[1]) is None else f"{sino(m[1])}." + "".join(str(SD[c]) for c in m[2])),
    (re.compile(r"(?<=[0-9]\.[0-9]) (초|분|시간|년|미터|센티|킬로|도|배|퍼센트)"), lambda m: m[1]),
    (re.compile(L + r"영시(?=의|에|까지)"), lambda m: "0시"),
    _a("시간"), _a("시", END), _a("달", r"(?!라)" + END), _a("해", r"(?= (?:전|뒤|동안|만|째)|[,.])", "년"),
    _n("시간"),
    _n("시", END),
    _s("시간", gap=" "), _s("시", r"(?= (?:[일이삼사오육칠팔구십]+ 분|정각))", gap=" "),
    _s("분", r"(?!의 ?[일이삼사오육칠팔구][^가-힣]|의 ?[일이삼사오육칠팔구](?:을|를|이|가|은|는|로|만|도|쯤|이다|박|밖|입)|들|이 누구)", gap=" "),
    _s("초", r"(?!아[가의라에를도는]|대)", gap=" "),
    _s("년", r"(?!필)", gap=" "),
    _s("주년", gap=" "), _s("주", r"(?=[ ,.”’\"]|일|째|가[^가-힣]|차|짜리|만|동)", gap=" "),
    _n("주", r"(?= (?:전|뒤|동안|만|사이|째)|쯤|째)", skip=(1,)), _s("개월", gap=" "),
    (re.compile(L + r"(십일|십이|일|이|삼|사|오|유|칠|팔|구|시)월(?=[ ,.’”\"】]|$|에|의|이|은|을|까|부|도|마|입|인)"), lambda m: f"{MONTH[m[1]]}월"),
    (re.compile(r"(?<=[0-9]월) " + SINO + r" ?일(?!요일)"), lambda m: m[0] if sino(m[1]) is None else f" {sino(m[1])}일"),
    (re.compile(r"(?<=[0-9]월) (초|열|스무)?(하룻|이틀|이튿|사흗|나흗|닷샛|엿샛|이렛|여드렛|아흐렛)날"), lambda m: " %d일" % ({"초": 0, "열": 10, "스무": 20}.get(m[1], 0) + {"하룻": 1, "이틀": 2, "이튿": 2, "사흗": 3, "나흗": 4, "닷샛": 5, "엿샛": 6, "이렛": 7, "여드렛": 8, "아흐렛": 9}[m[2]])),
    (re.compile(L + r"(열|스무) ?(하루|이틀|사흘|나흘|닷새|엿새|이레|여드레|아흐레)(?![가-힣]*날)"), lambda m: f"{TENS[m[1]] + DAY[m[2]]}일"),
    _n("날", r"(?= (?:전|뒤|동안|만|넘)|째|치|이 [가-힣]|을|\.)", "일", skip=(1, 2, 3, 4, 5, 6, 7, 8, 9)),
    _s("일", r"(?=[ ,.”’\"]|째|이[^가-힣]|만|뒤|전|동|자|짜|까|이다|이었)", gap=" "),
    (re.compile(L + r"이삼 ?일(?=[ 이만])"), lambda m: "2~3일"),
    _year(),
    (re.compile(L + r"석 달"), lambda m: "3달"), (re.compile(L + r"넉 달"), lambda m: "4달"),
    _n("달", END, "달", skip=(1,)),
]
# '이 일을 시작했다'처럼 셈말이 아닌 '이'
NOT2 = re.compile(L + r"이 (시간|일|주(?! (?:전|뒤|사이|동안|만))|월|시|주년)(?![0-9])")
HOLD = [r"두시(는|던|겠|려|고|면)", r"천이 분홍", r"이 분이 누구", r"이 분, 아프지는", r"부터 쉰 날이"]
KEYS = re.compile(r"""(["']keys["']: ?\[)([^\]]*)(\])""")


def convert(t):
    keep = []

    def hold(m):
        keep.append(m[0])
        return f"\x01{len(keep) - 1}\x02"
    for h in HOLD:
        t = re.sub(h, hold, t)
    t = NOT2.sub(hold, t)
    for rx, go in RULES:
        t = rx.sub(go, t)
    return re.sub("\x01(\\d+)\x02", lambda m: keep[int(m[1])], t)


def convert_source(t):
    """파이썬 원고 한 벌. 열쇠말(keys)은 원래 말을 두고 숫자로 쓴 말을 더한다"""
    keep = []

    def keys(m):
        items = re.findall(r'"[^"]*"', m[2])
        more = [c for c in (convert(k) for k in items) if c not in items]
        keep.append(m[1] + m[2] + "".join(", " + c for c in dict.fromkeys(more)) + m[3])
        return f"\x03{len(keep) - 1}\x04"
    out = []
    for line in KEYS.sub(keys, t).split("\n"):
        out.append(line if line.lstrip().startswith("#") else convert(line))
    return re.sub("\x03(\\d+)\x04", lambda m: keep[int(m[1])], "\n".join(out))


def spelled(t):
    """한글로 쓴 시간이 남아 있으면 그 말들을 돌려준다"""
    found = []
    c = convert(t)
    if c != t:
        for a, b in zip(t.split(" "), c.split(" ")):
            if a != b:
                found.append(a)
                break
    return found


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    skip = {"times.py", "check.py", "assets.py", "h.py", "campaign.py", "bgm_plan.py"}
    files = sys.argv[1:] or [f for f in sorted(glob.glob(os.path.join(here, "*.py"))) if os.path.basename(f) not in skip]
    for f in files:
        a = open(f, encoding="utf-8").read()
        b = convert_source(a)
        if a != b:
            open(f, "w", encoding="utf-8").write(b)
            print("고침", os.path.basename(f))
