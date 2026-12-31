"""시간·날짜와 단위가 붙은 수를 한글 숫자로 쓴 글을 아라비아 숫자로 바꾼다
(유림 12-30: "여덟 시, 이러지 말고 8시 이렇게 숫자로" / 12-31: "~명, ~cm 이런 단위가 붙는 거는 숫자로 해. 이백육십이 명 말고 262명").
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
    (re.compile(L + NAT + r" 분 ?(?=[0-9]+초)"), lambda m: f"{nat(m[1])}분 "),
    _n("분", r"(?= (?:만에|뒤|전|늦|남|걸|동안|일찍|안에)|이[면다]|쯤|짜리)", skip=(1, 2, 3, 4)),
    _n("초", r"(?=[ ,.”’]|에|가|를|는|도)"),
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
# ---------------------------------------------------------------- 단위가 붙은 수
def big(t):
    """만·억까지. 삼만오천 → 35000"""
    n = 0
    t = t.replace(" ", "")
    for u, v in (("억", 10 ** 8), ("만", 10 ** 4)):
        if u in t:
            a, t = t.split(u, 1)
            x = sino(a) if a else 1
            if x is None or u in t:
                return None
            n += x * v
    r = sino(t) if t else 0
    return None if r is None else n + r


def show(n):
    out = []
    for v, u in ((10 ** 8, "억"), (10 ** 4, "만")):
        if n >= v:
            out.append(f"{n // v}{u}")
            n %= v
    if n or not out:
        out.append(str(n))
    return " ".join(out)


BIG = r"((?:[일이삼사오육칠팔구십백천]*[만억] )?[일이삼사오육칠팔구십백천만억]+)"
MIX = r"([일이삼사오육칠팔구십백천만억]*[백천만])" + NAT.replace("한|두|세|네)|열", "한|두|세|네)|열")
AFT = r"(?![가-힣]*[시씨])"
# 늘 숫자로 적는 단위 (고유어 수도: 세 명 → 3명)
UA = ["명", "개", "장", "권", "마리", "척", "대", "살", "층", "병", "벌", "자루", "통", "채", "송이", "켤레", "그루", "상자", "봉지", "캔", "그릇", "잔", "접시", "알", "건", "칸", "인분",
      "미터", "센티미터", "센티", "킬로미터", "킬로그램", "킬로", "밀리미터", "밀리리터", "밀리", "그램", "톤", "리터", "퍼센트", "도", "평", "포대", "꾸러미", "점", "라운드", "블록", "정거장", "팀", "포기", "줄기"]
# 10부터 숫자로 적는 단위 (두 번, 세 걸음은 그대로)
UB = ["번째", "번", "가지", "곳", "군데", "글자", "마디", "겹", "뼘", "모금", "박자", "숟갈", "숟가락", "방울", "조각", "가닥", "걸음", "줄", "바퀴", "배", "판", "쪽", "편", "곡", "자리", "부", "자", "컵", "포", "섬", "동", "문항", "문제", "표", "조항", "획", "꼬치", "덩이", "달러", "센트", "종류", "골", "보", "집", "방향", "매듭", "발", "단", "차례", "문장", "낱말", "발자국", "계단", "땀", "올", "짝", "쌍", "모", "토막", "움큼", "군단", "조", "차선", "단계", "그램", "마을", "창"]
# 한자어 수에만 붙는 단위
US = ["위", "등", "호실", "호", "원", "달러", "유로", "파운드", "엔", "위안", "루블", "볼트", "와트", "마일", "피트", "인치", "해리", "노트", "데시벨", "헤르츠", "세", "석", "표", "차", "급", "기", "동", "번지", "인승", "세기", "프로", "주년", "회", "차선", "여 명", "여 개", "여 장", "여 척", "여 미터", "여 킬로"]
AFTER = {  # 단위 뒤에 와도 되는 것: 조사·접미사. 다른 낱말의 앞머리(개나리, 명동, 도시…)를 거른다
    "도": r"(?=[ ,.”’\"·!?…:;)]|$|쯤|까지|에서|로|의|를|가|는|나|짜리|씩|만|이|도[^시])",
}
TAIL = (r"(?=['+} ,.”’\"·!?…:;)~\\\-—/「」‘“]|$|이(?![가-힣])|이[나다라면었고며네야지]|이니|가(?![가-힣])|은(?![가-힣])|는(?![가-힣])|을|를|의|에|도(?![가-힣])|만(?![가-힣])|만에|만[큼이을은의]|와(?![가-힣])|과(?![가-힣])|로|으로|쯤|씩|째|짜리|까지|부터|보다|마다|뿐|이서|권|일(?![가-힣])|이던|이죠|이올|인데|인지|인가|여야|냐|거든|래요?|죠|이거든|이래|이에|이랑|이든|이요|치(?![가-힣])|다(?![가-힣])|다[가를]|예요|였|라(?![가-힣])|라고|라서|라는|나(?![가-힣])|나 |남짓|정도|밖|들이|분(?![가-힣])|높이|길이|폭|깊이|배기|어치|요(?![가-힣])|야(?![가-힣])|네(?![가-힣])|고(?![가-힣])|며(?![가-힣])|면(?![가-힣])|지(?![가-힣])|인(?![가-힣])|입니|한테|하고|처럼|같이|안에|대로|조차|이랑|랑(?![가-힣])|은커녕|커녕|뒤|앞|위|아래|식(?![가-힣])|간(?![가-힣])|차(?![가-힣])|행|분량|여섯|반(?![가-힣]))")


def _alt(us):
    return "(" + "|".join(sorted(us, key=lambda x: -len(x))) + ")"


UNIT_RX = [
    # (정규식, 셈 함수, 고유어인가, 10 미만도 바꾸나)
    (re.compile(L + BIG + " " + _alt(UA + UB + US) + TAIL), "sino"),
    (re.compile(L + r"([일이삼사오육칠팔구십백천만]+)여 " + _alt(UA + ["번", "걸음", "줄", "쪽", "킬로"]) + TAIL), "about"),
    (re.compile(L + MIX + " " + _alt(UA + UB + ["사람"]) + TAIL), "mix"),
    (re.compile(L + APX + " " + _alt(["명", "미터", "센티미터", "센티", "킬로", "킬로미터", "살", "층"]) + TAIL), "apx"),
    (re.compile(L + NAT + " " + _alt(UA) + TAIL), "all"),
    (re.compile(L + NAT + " " + _alt(UB) + TAIL), "ten"),
    (re.compile(L + NAT + " (사람)" + TAIL), "man"),
]
MEASURE = {"명", "미터", "센티미터", "센티", "킬로미터", "킬로그램", "킬로", "밀리미터", "밀리", "그램", "톤", "리터", "퍼센트", "인분", "살"}
# ‘이 방’, ‘이 장부’, ‘이 배’처럼 가리키는 말
THIS = {"이", "만", "일", "천", "사", "오", "구", "백"}


def units(t):
    hold = []

    def keep(m):
        hold.append(m[0])
        return f"\x05{len(hold) - 1}\x06"
    for h in UHOLD:
        t = re.sub(h, keep, t)
    lone = []
    for rx, how in UNIT_RX:
        def go(m, how=how):
            a, u = m[1], m[2]
            if how == "about":
                n = big(a)
                return m[0] if n is None else f"{show(n)}여 {u}"
            if how == "apx":
                return ABOUT[a] + u
            if how == "mix":
                n, k, u = big(a), nat(m[2]), m[3]
                return m[0] if n is None or k is None or (a == "만" and k < 10) else show(n + k) + ("명" if u == "사람" else u)
            if how == "sino":
                if a == "이" and u not in ("미터", "센티", "센티미터", "킬로", "킬로미터", "킬로그램", "밀리", "퍼센트", "톤", "리터", "인분", "여 명"):
                    return m[0]
                if a == "만" and u not in ("명", "원", "개", "달러", "장", "톤", "권", "척", "마리", "번", "위안", "엔"):
                    return m[0]
                if a in ("일", "사", "오", "구", "천", "백", "삼", "육", "칠", "팔") and u in ("등", "기", "방", "모", "회", "배", "도", "세", "원", "호", "창", "단", "발", "올", "조", "대", "차") and not (a in ("백", "천") and u in ("배", "원", "대", "발", "도")) and not (u in ("배", "층", "호", "도", "등", "차") and a in ("삼", "사", "오", "육", "칠", "팔")):
                    return m[0]
                n = big(a)
                if n is None or (a in ("천", "만", "백", "십") and u in ("부", "자", "동", "표", "보", "집", "골", "방향", "섬", "절", "조각")):
                    return m[0]
                if (a[-1] == "이" and len(a) > 1 and a[-2] in "천만백" and u not in ("명", "미터", "개", "원", "층")):  # 하얀 천이 세…
                    return m[0]
                sp = " " if n >= 10000 and n % 10000 == 0 else ""
                return f"{show(n)}{sp}{u}"
            n = nat(a)
            if n is None:
                return m[0]
            if how == "man":
                return m[0] if n < 10 else f"{n}명"
            if how == "ten":
                return m[0] if n < 10 else f"{n}{u}"
            if n == 1 and u not in MEASURE:
                return m[0]
            return f"{n}{u}"
        t = rx.sub(go, t)
    # 단위 없이 적은 큰 돈·큰 수: 삼백십이억짜리, 삼십칠만 팔천
    t = re.sub(L + r"([일이삼사오육칠팔구십백천]+억)(?=짜리|이(?![가-힣])|을|에|의| |,|\.)", lambda m: show(big(m[1])) if big(m[1]) else m[0], t)
    t = re.sub(L + r"((?:[일이삼사오육칠팔구십백천]{2,}|[삼사육칠팔구십])만(?: [일이삼사오육칠팔구][천백][일이삼사오육칠팔구십백]*)?)(?=이(?![가-힣])|이라|을|에|의|다|[,.”’])", lambda m: show(big(m[1])) if big(m[1]) else m[0], t)
    # 같은 글에 숫자로 적은 같은 단위가 있으면 ‘한 장’도 맞춘다
    t = re.sub(L + "한 " + _alt(UA) + TAIL, lambda m: f"1{m[1]}" if re.search(r"[0-9]" + m[1] + "(?![가-힣]*[시씨])", t) else m[0], t)
    return re.sub("\x05(\\d+)\x06", lambda m: hold[int(m[1])], t)


UHOLD = [r"(?:하얀|녹색|푸른|붉은|검은|젖은|이|그|그런|얇은|마른|낡은) 천이? (?:방|위|세|한|두|네|장)[가-힣]*", r"천 위에", r"팔 위에", r"사 줄 [가-힣]+", r"네 건지", r"네 거", r"쉰 방", r"천이 (?:방|세|한|두|네) ?[가-힣]*", r"한 번도",r"한 명 한 명", r"한 장 한 장", r"한 칸 한 칸", r"한 대 (?:맞|때|치|쳤|얻)", r"한 잔 (?:하|해|했|할)", r"몇 [십백천만]+ [가-힣]+", r"(?<![가-힣])한 (?:개|장|마리|척|칸|층|대|권|통|벌|병|알|잔|그릇|줄|건|채)(?:도|씩|마다|뿐)[가-힣]*"]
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
    t = units(t)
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
