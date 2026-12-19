"""공통 데이터: 소지품, 음식, 상점, 요리법, 하루 고르기, 대련. data/common.json"""
from h import T, ch, dump

items = {
    # 회복: 헌터 장비관리센터가 마석으로 만든다. 등급이 오를수록 값이 뛴다
    "potion1": {"name": "하급 회복제", "short": "하급 HP", "grade": 1, "gradeName": "하급", "desc": "편의점에도 파는 E급 마석 회복제. 베인 상처가 겨우 아문다. (HP 소량)", "use": {"hp": 4}, "icon": "potion"},
    "potion": {"name": "회복제", "short": "HP", "grade": 2, "gradeName": "중급", "desc": "관리국 보급 회복 앰플. C급 마석을 녹였다. 체력을 되돌린다. (HP)", "use": {"hp": 10}},
    "potion3": {"name": "상급 회복제", "short": "상급 HP", "grade": 3, "gradeName": "상급", "desc": "B급 마석에 치유계 각성자의 마력을 입힌 앰플. 뼈가 붙는 소리가 들린다. (HP 많이)", "use": {"hp": 18}, "icon": "potion"},
    "potion4": {"name": "최상급 회복제 「백야」", "short": "백야", "grade": 4, "gradeName": "최상급", "desc": "별핵 가루와 S급 치유계의 피 한 방울. 한 해에 백 병도 안 나온다. 몸이 통째로 처음으로 돌아간다. (HP·MP 전부, 컨디션 나쁨도 회복)", "use": {"full": True}, "icon": "potion"},
    "mp1": {"name": "하급 마력 앰플", "short": "하급 MP", "grade": 1, "gradeName": "하급", "desc": "푸른빛이 희미한 앰플. 두통이 조금 가신다. (MP 소량)", "use": {"mp": 3}, "icon": "mpPotion"},
    "mpPotion": {"name": "마력 앰플", "short": "MP", "grade": 2, "gradeName": "중급", "desc": "파란 앰플. 이능력을 쓸 힘(MP)을 되돌린다. 과부하 직전에 마시면 안 된다고 설명서에 굵게 쓰여 있다.", "use": {"mp": 6}},
    "mp3": {"name": "상급 마력 앰플", "short": "상급 MP", "grade": 3, "gradeName": "상급", "desc": "B급 게이트 심층 샘물로 만든 앰플. 텅 빈 마력이 반쯤 찬다. (MP 많이)", "use": {"mp": 12}, "icon": "mpPotion"},
    "mp4": {"name": "최상급 마력 앰플 「심연수」", "short": "심연수", "grade": 4, "gradeName": "최상급", "desc": "S급 게이트 바닥에서 길어 올린 물. 마시면 마력이 끝까지 찬다. 끝이 어딘지 잠깐 보인다. (MP 전부)", "use": {"mpFull": True}, "icon": "mpPotion"},
    # 파는 음식
    "coffee": {"name": "캔커피", "desc": "편의점 캔커피. 따뜻한 쪽. 손에 쥐면 겨울이 조금 덜 춥다. 선물로 건네기 좋다.", "food": {"tier": 2, "sat": 3}, "gift": True},
    "candy": {"name": "딸기 사탕", "desc": "편의점 계산대 옆 사탕. 배는 안 부르다. 입이 심심할 때.", "food": {"tier": 2, "sat": 5}},
    "onigiri": {"name": "삼각김밥", "desc": "편의점 참치마요. 실패가 없는 맛.", "food": {"tier": 2, "sat": 25}},
    "cupRamen": {"name": "컵라면", "desc": "뜨거운 물만 있으면 된다. 탑 안에서는 귀한 맛.", "food": {"tier": 2, "sat": 30}},
    "energyBar": {"name": "헌터용 영양바", "desc": "관리국 보급품. 영양은 완벽하고 맛은 모래 같다.", "food": {"tier": 1, "sat": 35}},
    "ration": {"name": "전투식량", "desc": "물을 부으면 비빔밥이 된다고 쓰여 있다. 된다고 쓰여만 있다.", "food": {"tier": 1, "sat": 55}},
    "sandwich": {"name": "수제 샌드위치", "desc": "연남동 샌드위치 가게. 계란이 두툼하다.", "food": {"tier": 3, "sat": 35}},
    "saltBread": {"name": "소금빵", "desc": "연남동에서 줄 서서 사는 소금빵. 버터 냄새가 미쳤다. 그래도 빵은 빵이다.", "food": {"tier": 3, "sat": 25}},
    # 아주 맛있음: 게이트·탑 재료로 만든 음식. 일반 재료로는 나오지 않는다
    "goldEelBox": {"name": "게이트산 황금장어 도시락", "desc": "B급 게이트 안쪽 늪에서만 잡히는 황금장어. 한 마리가 집 한 채 값이다. 먹으면 피가 뜨거워진다.", "food": {"tier": 4, "sat": 60}, "icon": "campStew"},
    "starBeef": {"name": "A급 게이트 별소 등심", "desc": "A급 게이트 초원에서 사는 별무늬 소. 전 세계 유통량 한 해 이백 킬로그램.", "food": {"tier": 4, "sat": 70}, "icon": "pork"},
    "mysteryCan": {"name": "라벨 없는 통조림", "desc": "게이트 통제선 근처 노점에서 떨이로 판다. 흔들면 소리가 이상하다.", "food": {"bad": True, "tier": 1, "sat": 30}},
    # 선물용 (상점). 먹거나 쓸 수는 없고, 주고받는 물건
    "bouquet": {"name": "꽃다발", "desc": "동네 꽃집의 작은 꽃다발. 11월이라 장미에 유칼립투스와 소국이 섞였다.", "gift": True},
    "perfume": {"name": "향수", "desc": "성수동 조향 공방의 작은 병. 비 온 뒤 흙 냄새가 난다.", "gift": True},
    "scarf": {"name": "캐시미어 머플러", "desc": "도톰한 겨울 머플러. 낙엽 색. 11월 한강 바람에 딱 좋다.", "gift": True},
    "plush": {"name": "곰 인형", "desc": "손바닥만 한 곰. 눈이 조금 비뚤다. 그게 귀엽다.", "gift": True},
    "fountainPen": {"name": "만년필", "desc": "각인 서비스가 되는 만년필. 계약서에 서명할 때 쓰면 손이 덜 떨린다고 한다.", "gift": True},
    "watch": {"name": "헌터용 손목시계", "desc": "관리국 게이트 경보와 연동되는 시계. 마력 변동이 감지되면 진동한다. S급 조작계가 던져도 안 깨진다고 광고한다.", "gift": True},
    "riftNecklace": {"name": "마석 목걸이", "desc": "C급 게이트에서 나온 보랏빛 마석을 세공한 목걸이. 어둠 속에서 아주 희미하게 빛난다.", "gift": True},
    "photocard": {"name": "S급 헌터 포토카드", "desc": "관리국 공식 굿즈. 무작위로 한 장. 채도희 카드는 없다. 본인이 초상권 계약서를 돌려보냈다.", "gift": True},
    # 주마다 바뀌는 상점 물건 (선물용·간식)
    "wine": {"name": "게이트산 포도주", "desc": "D급 게이트 포도밭에서 난 포도로 담갔다. 헌터들 사이에서 축하 선물로 유명하다.", "gift": True},
    "candle": {"name": "향초", "desc": "무화과 향. 불을 붙이면 방이 조금 덜 조용해진다.", "gift": True},
    "mug": {"name": "관리국 굿즈 머그컵", "desc": "‘오늘도 무사히 퇴근’이라고 쓰여 있다. 관리국 직원들이 제일 많이 산다.", "gift": True},
    "riftRing": {"name": "마석 반지", "desc": "B급 마석을 깎아 만든 반지. 손가락에 끼면 아주 미세하게 따뜻하다.", "gift": True},
    "towerMini": {"name": "흰 탑 미니어처", "desc": "서울 탑 10만분의 1 모형. 꼭대기는 일부러 안 만들었다. 아무도 모르니까.", "gift": True},
    "hairpin": {"name": "방울 머리핀", "desc": "작은 은방울이 달린 머리핀. 흔들면 딸랑 소리가 난다.", "gift": True},
    "cake": {"name": "밤 몽블랑 케이크", "desc": "연남동 케이크 가게. 가을 한정 밤 크림. 축하할 일이 없어도 산다.", "food": {"tier": 3, "sat": 40}, "gift": True},
    "macaron": {"name": "마카롱 세트", "desc": "여섯 개들이. 하나씩 색이 다르다. 11월에는 군고구마 맛이 하나 들어 있다.", "food": {"tier": 3, "sat": 20}, "gift": True},
    # 재료
    "rice": {"name": "쌀 한 봉", "desc": "밥 두어 공기 분량.", "ingredient": True},
    "egg": {"name": "달걀", "desc": "남구로시장 달걀집. 노른자가 탱탱하다.", "ingredient": True},
    "kimchi": {"name": "김장 김치", "desc": "시장 반찬가게에서 산 김치 한 통. 찌개에 넣기 좋게 잘 익었다.", "ingredient": True},
    "pork": {"name": "돼지고기", "desc": "앞다리살 한 근.", "ingredient": True},
    "tofu": {"name": "두부", "desc": "시장 두부집 손두부. 아직 따뜻하다.", "ingredient": True},
    "greens": {"name": "시금치", "desc": "노지 시금치 한 단. 11월이라 달다.", "ingredient": True},
    "noodles": {"name": "소면", "desc": "한 단.", "ingredient": True},
    # 희귀 재료: 게이트·탑에서 나온다. 요리에 하나 넣으면 '아주 맛있음'까지 나올 수 있다
    "agwiLiver": {"name": "게이트 몬스터의 간", "desc": "B급 게이트 몬스터 부산물. 장비관리센터 감정: 식용 가능, 마력 함량 높음. 요리에 넣으면 맛이 달라진다.", "ingredient": True, "rare": True},
    "saltFlower": {"name": "72층 등대 소금", "desc": "72층 등대 난간에 맺힌 바닷물을 말린 소금. 혀에 대면 오래 기다린 냄새가 번진다. 탑 재료.", "ingredient": True, "rare": True},
    "riftPepper": {"name": "게이트 흑후추", "desc": "C급 이상 게이트에서만 자라는 후추. 한 알에 국 한 솥이 바뀐다.", "ingredient": True, "rare": True},
}

# ---------- 15차 데모 「반송되는 편지의 역」 소모품 (제미나이 패키지 01·05 그대로) ----------
# use.abs: 등급 배율 없이 적힌 수치 그대로. over: 과부하 단계, ero: 침식 %
items.update({
    "firstAid": {"name": "구급 키트", "short": "구급 키트", "desc": "HP +55.", "use": {"abs": True, "hp": 55}, "icon": "potion", "battle": True},
    "sedative": {"name": "진정제", "short": "진정제", "desc": "과부하 -2.", "use": {"abs": True, "over": -2}, "icon": "potion", "battle": True},
    "manaAmp": {"name": "마력 앰플", "short": "마력 앰플", "desc": "MP +40.", "use": {"abs": True, "mp": 40}, "icon": "mpPotion", "battle": True},
    "hiStab": {"name": "고순도 안정제", "short": "고순도 안정제", "desc": "과부하 -3, HP +25.", "use": {"abs": True, "over": -3, "hp": 25}, "icon": "potion", "battle": True},
    "hiAmp": {"name": "고순도 마력 앰플", "short": "고순도 앰플", "desc": "MP +45, 과부하 +1.", "use": {"abs": True, "mp": 45, "over": 1}, "icon": "mpPotion", "battle": True},
    "flare": {"name": "강재호의 대피선 신호탄", "short": "신호탄", "desc": "1회 전투용 지원 카드: 아군 전체 보호막 35 & 이번 라운드 침식 증가 0.", "battleOnly": True, "battle": True, "card": "flare"},
    "permit": {"name": "차윤서의 비상 인가증", "short": "비상 인가증", "desc": "1회 전투용 지원 카드: 공명 게이지 +40% & 이번 전투 필살기 오버차지 1회 MP 소모 0.", "battleOnly": True, "battle": True, "card": "permit"},
    "compass": {"name": "마력 나침반", "desc": "오태경의 나침반 보정 (패시브). 민지후가 남기고 간, 반송 도장을 비추는 부품. 전투에서 위조 예고 간파 +3, 74층 물체 피해 +20%."},
    "stampShard": {"name": "반송 도장 파편", "desc": "마포 우편함 잔해에서 주웠다. 74층 창구 대조 판정 +3."},
    "stationTag": {"name": "민지후 사번 태그", "desc": "2년 전 1차 공략대 탐지계 민지후의 사번 태그. 낡은 우편 가방에 달려 있었다."},
    "ledger": {"name": "검은 봉투 장부", "desc": "핵심 단서. 경매장에서 날짜 지워진 검은 봉투만 싹쓸이한 무리의 거래 장부 사본."},
    "nightLog": {"name": "야간 이송 기록", "desc": "핵심 단서. 2년 전 밤 삭제된 응급 이송 기록. ‘백시헌 S급, 타인의 기억 파편이 역류해 실신’."},
    "coverDoc": {"name": "은폐 거래 서류", "desc": "핵심 단서. 2년 전 관리국과 「장막」 내통자가 주고받은 은폐 거래 서류 원본."},
    "sealedEnv": {"name": "봉인된 검은 봉투", "desc": "여의도 경매장에서 낙찰받은 검은 편지봉투 묶음. 붉은 소인이 찍혀 있다."},
    "keycard": {"name": "마포 하역장 카드키", "desc": "차윤서가 넘겨준 침입 허가 열쇠. 마포 폐우체국 지하 화물 하역장."},
})

# 요리법: 요리 판정 결과에 따라 <id>_<등급> 음식이 생긴다
recipes = {
    "eggRice": {"name": "간장계란밥", "needs": {"rice": 1, "egg": 1}, "dc": 15, "makes": 1, "sat": 35,
                "names": {5: "인생 간장계란밥", 4: "고소한 간장계란밥", 3: "간장계란밥", 2: "짠 간장계란밥", 1: "새카만 계란밥"}, "divine": "별빛 간장계란밥",
                "scene": ["갓 지은 밥 위에 달걀 프라이를 올린다. 간장 한 숟갈, 참기름 몇 방울.", "노른자를 터뜨려 비빈다."]},
    "kimchiStew": {"name": "김치찌개", "needs": {"kimchi": 1, "pork": 1, "tofu": 1}, "dc": 22, "makes": 2, "sat": 50,
                   "names": {5: "집밥 맛 김치찌개", 4: "얼큰한 김치찌개", 3: "김치찌개", 2: "맹탕 김치찌개", 1: "탄내 나는 김치찌개"}, "divine": "꿈에서 먹은 김치찌개",
                   "scene": ["냄비에 김치와 돼지고기를 볶다가 물을 붓는다. 두부를 숭덩숭덩 썰어 넣는다.", "끓어오르는 냄새가 방 안을 채운다."]},
    "gukbap": {"name": "제육 백반", "needs": {"pork": 1, "rice": 1}, "dc": 22, "makes": 2, "sat": 60,
               "names": {5: "기사식당 제육 백반", 4: "윤기 도는 제육 백반", 3: "제육 백반", 2: "짠 제육 백반", 1: "탄 제육"}, "divine": "전설의 기사식당 백반",
               "scene": ["고기에 고추장 양념을 버무린다. 팬이 달아오르면 집 안 공기가 바뀐다.", "양파를 썬다. 밥솥이 김을 뿜는다."]},
    "doenjang": {"name": "된장찌개", "needs": {"tofu": 1}, "dc": 15, "makes": 2, "sat": 50,
                 "names": {5: "집 된장찌개", 4: "구수한 된장찌개", 3: "된장찌개", 2: "싱거운 된장찌개", 1: "짠 된장물"}, "divine": "어머니의 된장찌개",
                 "scene": ["뚝배기에 멸치 육수를 낸다. 된장을 풀고 두부를 깍둑 썬다.", "애호박과 양파가 끓는 국물 속에서 숨이 죽는다."]},
    "kimchiRice": {"name": "김치볶음밥", "needs": {"kimchi": 1, "rice": 1}, "dc": 15, "makes": 1, "sat": 45,
                   "names": {5: "불맛 김치볶음밥", 4: "고소한 김치볶음밥", 3: "김치볶음밥", 2: "눅눅한 김치볶음밥", 1: "탄 볶음밥"}, "divine": "전설의 김치볶음밥",
                   "scene": ["잘 익은 김치를 송송 썬다. 팬에 기름을 두르고 김치부터 볶는다.", "찬밥을 넣고 주걱으로 누른다. 위에 달걀 프라이 하나."]},
    "gyeranmari": {"name": "계란말이 정식", "needs": {"egg": 1, "rice": 1}, "dc": 15, "makes": 1, "sat": 40,
                   "names": {5: "도톰한 계란말이 정식", 4: "폭신한 계란말이 정식", 3: "계란말이 정식", 2: "찢어진 계란말이", 1: "스크램블"}, "divine": "구름 계란말이",
                   "scene": ["달걀 세 개에 쪽파를 썰어 넣는다. 약불의 팬에 얇게 부어 돌돌 만다.", "밥 한 공기, 김 몇 장, 계란말이 한 줄."]},
    "springNoodle": {"name": "시금치 잔치국수", "needs": {"noodles": 1, "greens": 1}, "dc": 28, "makes": 2, "sat": 40,
                     "names": {5: "늦가을 잔치국수", 4: "따끈한 잔치국수", 3: "잔치국수", 2: "불어 터진 국수", 1: "풀 맛 나는 덩어리"}, "divine": "탑 위의 가을 국수",
                     "scene": ["멸치 육수가 끓는다. 소면을 삶아 찬물에 헹군다.", "데친 시금치와 김 가루를 얹는다."]},
    "campStew": {"name": "탑 안 꿀꿀이죽", "needs": {}, "dc": 22, "makes": 2, "sat": 45,
                 "names": {5: "기적의 꿀꿀이죽", 4: "먹을 만한 꿀꿀이죽", 3: "꿀꿀이죽", 2: "정체불명의 죽", 1: "쓰레기"}, "divine": "전설의 꿀꿀이죽"},
}
# 맛 등급 (높은 순): 천상의 맛 > 아주 맛있음 > 맛있음 > 먹을만함 > 맛없음
# 천상의 맛(5)은 희귀 재료 + 대성공 요리, 탑·게이트 드랍, 경매로만 얻는다
TASTE = {5: "천상의 맛", 4: "아주 맛있음", 3: "맛있음", 2: "먹을만함", 1: "맛없음"}
for rid, rc in recipes.items():
    # 예전 이름표(5 아주 맛있음 … 1 쓰레기)를 한 칸씩 내리고, 맨 위에 천상의 맛 이름을 붙인다
    old = rc.pop("names")
    names = {5: rc.pop("divine"), 4: old[5], 3: old[4], 2: old[3], 1: old[2]}
    for t in range(1, 6):
        items[f"{rid}_{t}"] = {"name": names[t], "desc": f"직접 만든 {rc['name']}. 맛: {TASTE[t]}.", "food": {"tier": t, "sat": rc["sat"] + (t - 3) * 5}, "icon": rid}

SHOP_WEEK = 9  # 한 주에 들어오는 "week" 물건 수
shop = [
    # 헌터 전용 앱 상점 (1 G = 1만 원). 배달 프리미엄이 붙는다
    # 회복: 하급은 싸고, 최상급은 집 한 채 값
    {"item": "potion1", "price": 20}, {"item": "potion", "price": 150}, {"item": "potion3", "price": 1500}, {"item": "potion4", "price": 80000},
    {"item": "mp1", "price": 15}, {"item": "mpPotion", "price": 120}, {"item": "mp3", "price": 1200}, {"item": "mp4", "price": 60000},
    {"item": "onigiri", "price": 1}, {"item": "coffee", "price": 1}, {"item": "cupRamen", "price": 1}, {"item": "energyBar", "price": 2}, {"item": "ration", "price": 2},
    {"item": "sandwich", "price": 3, "week": True}, {"item": "saltBread", "price": 1, "week": True},
    {"item": "goldEelBox", "price": 1800, "week": True}, {"item": "starBeef", "price": 4500, "week": True},
    {"item": "rice", "price": 2}, {"item": "egg", "price": 1}, {"item": "pork", "price": 3}, {"item": "tofu", "price": 1},
    {"item": "greens", "price": 1}, {"item": "noodles", "price": 1}, {"item": "riftPepper", "price": 800, "week": True},
    # 주마다 바뀌는 물건: "week": True. 게임 속 한 주(7일)마다 이 중 일부만 들어온다
    {"item": "photocard", "price": 1, "week": True}, {"item": "plush", "price": 6, "week": True}, {"item": "bouquet", "price": 8, "week": True},
    {"item": "scarf", "price": 25, "week": True}, {"item": "perfume", "price": 35, "week": True}, {"item": "fountainPen", "price": 60, "week": True},
    {"item": "watch", "price": 900, "week": True}, {"item": "riftNecklace", "price": 3000, "week": True},
    {"item": "wine", "price": 120, "week": True}, {"item": "candle", "price": 4, "week": True}, {"item": "mug", "price": 2, "week": True},
    {"item": "riftRing", "price": 1500, "week": True}, {"item": "towerMini", "price": 15, "week": True}, {"item": "hairpin", "price": 5, "week": True},
    {"item": "cake", "price": 5, "week": True}, {"item": "macaron", "price": 3, "week": True},
]

# ---------- 일상 (daily.py) · 장비·백화점·대장간·경매 (economy.py) ----------
from daily import daily, MAP, GATE_EVENTS, GATE_BOSSES  # noqa: E402
from daily_npc import TALK_NPCS, TALK_NODES  # noqa: E402
import economy as eco  # noqa: E402

items.update(eco.equipment)
items.update(eco.materials)
items.update(eco.divine_foods)
# 특별한 물건만 값을 크게 올린다 (컵라면·곰 인형 같은 평범한 건 그대로)
for x in shop:
    if x["item"] in eco.special_prices:
        x["price"] = eco.special_prices[x["item"]]
# 15차: 회복약·장비는 일상 지도의 의료원·상회·무쇳집에서만 (패키지 05의 값). 앱 상점은 먹을 것·재료·선물만
shop[:] = [x for x in shop if not x["item"].startswith(("potion", "mp")) and x["price"] <= 60]

bosses = {}
bosses.update(GATE_BOSSES)

data = {"id": "common", "items": items, "shop": shop, "shopWeek": SHOP_WEEK, "recipes": recipes, "daily": daily, "bosses": bosses, "nodes": TALK_NODES, "npcs": TALK_NPCS,
        "equipGrades": eco.EQUIP_GRADES, "dept": eco.dept, "smith": eco.smith, "auction": eco.auction, "drops": eco.drops, "luck": eco.luck,
        "map": MAP, "gateEvents": GATE_EVENTS}
dump('common', data)
