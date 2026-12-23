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
    "coffee": {"name": "캔커피", "desc": "편의점 캔커피. 차가운 쪽. 봄볕 아래 손에 쥐면 딱 좋다. 선물로 건네기 좋다.", "food": {"tier": 2, "sat": 3}, "gift": True},
    "orange": {"name": "귤 한 알", "desc": "정류장 벤치의 할머니가 아무 말 없이 쥐여 준 귤. 껍질이 얇다.", "food": {"tier": 2, "sat": 6}},
    "candy": {"name": "딸기 사탕", "desc": "편의점 계산대 옆 사탕. 배는 안 부르다. 입이 심심할 때.", "food": {"tier": 2, "sat": 5}},
    "onigiri": {"name": "삼각김밥", "desc": "편의점 참치마요. 실패가 없는 맛.", "food": {"tier": 2, "sat": 25}},
    "cupRamen": {"name": "컵라면", "desc": "뜨거운 물만 있으면 된다. 탑 안에서는 귀한 맛.", "food": {"tier": 2, "sat": 30}},
    "energyBar": {"name": "헌터용 영양바", "desc": "관리국 보급품. 영양은 완벽하고 맛은 모래 같다.", "food": {"tier": 1, "sat": 35}},
    "ration": {"name": "전투식량", "desc": "물을 부으면 비빔밥이 된다고 쓰여 있다. 된다고 쓰여만 있다.", "food": {"tier": 1, "sat": 55}},
    "sandwich": {"name": "수제 샌드위치", "desc": "공덕역 앞 샌드위치 가게. 계란이 두툼하다.", "food": {"tier": 3, "sat": 35}},
    "saltBread": {"name": "소금빵", "desc": "망원동에서 줄 서서 사는 소금빵. 버터 냄새가 미쳤다. 그래도 빵은 빵이다.", "food": {"tier": 3, "sat": 25}},
    # 아주 맛있음: 게이트·탑 재료로 만든 음식. 일반 재료로는 나오지 않는다
    "goldEelBox": {"name": "게이트산 황금장어 도시락", "desc": "B급 게이트 안쪽 늪에서만 잡히는 황금장어. 한 마리가 집 한 채 값이다. 먹으면 피가 뜨거워진다.", "food": {"tier": 4, "sat": 60}, "icon": "campStew"},
    "starBeef": {"name": "A급 게이트 별소 등심", "desc": "A급 게이트 초원에서 사는 별무늬 소. 전 세계 유통량 한 해 이백 킬로그램. 요리 재료(주방에서 「별소 등심 스테이크」).", "ingredient": True, "rare": True, "icon": "steak"},
    "mysteryCan": {"name": "라벨 없는 통조림", "desc": "게이트 통제선 근처 노점에서 떨이로 판다. 흔들면 소리가 이상하다.", "food": {"bad": True, "tier": 1, "sat": 30}},
    # 선물용 (상점). 먹거나 쓸 수는 없고, 주고받는 물건
    "bouquet": {"name": "꽃다발", "desc": "동네 꽃집의 작은 꽃다발. 4월이라 프리지어와 튤립이 섞였다.", "gift": True},
    "perfume": {"name": "향수", "desc": "성수동 조향 공방의 작은 병. 비 온 뒤 흙 냄새가 난다.", "gift": True},
    "scarf": {"name": "실크 스카프", "desc": "얇은 봄 스카프. 연한 하늘색. 4월 한강 바람에 딱 좋다.", "gift": True},
    "plush": {"name": "곰 인형", "desc": "손바닥만 한 곰. 눈이 조금 비뚤다. 그게 귀엽다.", "gift": True},
    "fountainPen": {"name": "만년필", "desc": "각인 서비스가 되는 만년필. 계약서에 서명할 때 쓰면 손이 덜 떨린다고 한다.", "gift": True},
    "watch": {"name": "헌터용 손목시계", "desc": "관리국 게이트 경보와 연동되는 시계. 마력 변동이 감지되면 진동한다. S급 조작계가 던져도 안 깨진다고 광고한다.", "gift": True},
    "riftNecklace": {"name": "마석 목걸이", "desc": "C급 게이트에서 나온 보랏빛 마석을 세공한 목걸이. 어둠 속에서 아주 희미하게 빛난다.", "gift": True},
    "photocard": {"name": "S급 헌터 포토카드", "desc": "관리국 공식 굿즈. 무작위로 한 장. 『흑소』 카드는 귀하다. 본인이 사진 촬영에 한 번도 나오지 않았다.", "gift": True},
    # 주마다 바뀌는 상점 물건 (선물용·간식)
    "wine": {"name": "게이트산 포도주", "desc": "D급 게이트 포도밭에서 난 포도로 담갔다. 헌터들 사이에서 축하 선물로 유명하다.", "gift": True},
    "candle": {"name": "향초", "desc": "무화과 향. 불을 붙이면 방이 조금 덜 조용해진다.", "gift": True},
    "mug": {"name": "관리국 굿즈 머그컵", "desc": "‘오늘도 무사히 퇴근’이라고 쓰여 있다. 관리국 직원들이 제일 많이 산다.", "gift": True},
    "riftRing": {"name": "마석 반지", "desc": "B급 마석을 깎아 만든 반지. 손가락에 끼면 아주 미세하게 따뜻하다.", "gift": True},
    "towerMini": {"name": "흰 탑 미니어처", "desc": "서울 탑 10만분의 1 모형. 꼭대기는 일부러 안 만들었다. 아무도 모르니까.", "gift": True},
    "hairpin": {"name": "방울 머리핀", "desc": "작은 은방울이 달린 머리핀. 흔들면 딸랑 소리가 난다.", "gift": True},
    "cake": {"name": "딸기 생크림 케이크", "desc": "마포 케이크 가게. 봄 한정 딸기. 축하할 일이 없어도 산다.", "food": {"tier": 3, "sat": 40}, "gift": True},
    "beer": {"name": "캔맥주", "desc": "편의점 캔맥주. 한강에서 마시면 맛이 두 배가 된다는 말이 있다.", "food": {"tier": 2, "sat": 5}, "gift": True},
    "soju": {"name": "소주", "desc": "초록 병 소주. 포차의 공용어.", "food": {"tier": 2, "sat": 3}, "gift": True},
    "chinaTea": {"name": "상하이 보이차", "desc": "붉은 비단 끈으로 묶은 보이차 덩이. 흙과 바다 냄새가 동시에 난다. 진소하가 보냈다.", "food": {"tier": 4, "sat": 5}, "gift": True},
    "macaron": {"name": "마카롱 세트", "desc": "여섯 개들이. 하나씩 색이 다르다. 4월에는 벚꽃 맛이 하나 들어 있다.", "food": {"tier": 3, "sat": 20}, "gift": True},
    # 재료
    "rice": {"name": "쌀 한 봉", "desc": "밥 두어 공기 분량.", "ingredient": True},
    "egg": {"name": "달걀", "desc": "마포농수산시장 달걀집. 노른자가 탱탱하다.", "ingredient": True},
    "beef": {"name": "한우 양지", "desc": "국물 내기 좋은 양지 한 덩이.", "ingredient": True},
    "kimchi": {"name": "김장 김치", "desc": "시장 반찬가게에서 산 김치 한 통. 찌개에 넣기 좋게 잘 익었다.", "ingredient": True},
    "pork": {"name": "돼지고기", "desc": "앞다리살 한 근.", "ingredient": True},
    "tofu": {"name": "두부", "desc": "시장 두부집 손두부. 아직 따뜻하다.", "ingredient": True},
    "greens": {"name": "봄동", "desc": "봄동 한 포기. 4월이라 달다.", "ingredient": True},
    "noodles": {"name": "소면", "desc": "한 단.", "ingredient": True},
    # 희귀 재료: 게이트·탑에서 나온다. 요리에 하나 넣으면 '아주 맛있음'까지 나올 수 있다
    "agwiLiver": {"name": "게이트 몬스터의 간", "desc": "B급 게이트 몬스터 부산물. 장비관리센터 감정: 식용 가능, 마력 함량 높음. 요리에 넣으면 맛이 달라진다.", "ingredient": True, "rare": True},
    "saltFlower": {"name": "게이트 섬 소금", "desc": "서해 게이트 섬의 바위에 맺힌 바닷물을 말린 소금. 혀에 대면 오래 기다린 냄새가 번진다. 게이트 재료.", "ingredient": True, "rare": True},
    "riftPepper": {"name": "게이트 흑후추", "desc": "C급 이상 게이트에서만 자라는 후추. 한 알에 국 한 솥이 바뀐다.", "ingredient": True, "rare": True},
    # 마물 식재료 (전식 재료): 게이트와 던전에서 나온다
    "lizardTail": {"name": "화염도마뱀 꼬리", "desc": "변이 화염도마뱀의 꼬리. 잘린 뒤에도 한참 뜨겁다. 껍질을 벗기면 살이 희다.", "ingredient": True, "monster": True},
    "wolfBone": {"name": "빙결늑대 사골", "desc": "빙결늑대의 다리뼈. 냉동고에 넣지 않아도 얼어 있다. 오래 고면 국물이 뽀얗게 우러난다.", "ingredient": True, "monster": True},
    "abyssLotus": {"name": "어비스 연근", "desc": "검은 물속에서 자란 연근. 구멍마다 빛이 고여 있다. 손질하는 법을 아는 사람이 드물다.", "ingredient": True, "monster": True},
}

# 요리법: 요리 판정 결과에 따라 <id>_<등급> 음식이 생긴다
recipes = {
    "eggRice": {"name": "간장계란밥", "needs": {"rice": 1, "egg": 1}, "dc": 12, "makes": 1, "sat": 35,
                "names": {5: "인생 간장계란밥", 4: "고소한 간장계란밥", 3: "간장계란밥", 2: "짠 간장계란밥", 1: "새카만 계란밥"}, "divine": "별빛 간장계란밥"},
    "kimchiStew": {"name": "김치찌개", "needs": {"kimchi": 1, "pork": 1, "tofu": 1}, "dc": 19, "makes": 2, "sat": 50,
                   "names": {5: "집밥 맛 김치찌개", 4: "얼큰한 김치찌개", 3: "김치찌개", 2: "맹탕 김치찌개", 1: "탄내 나는 김치찌개"}, "divine": "꿈에서 먹은 김치찌개"},
    "jeyuk": {"name": "제육 백반", "needs": {"pork": 1, "rice": 1}, "dc": 18, "makes": 2, "sat": 60,
              "names": {5: "기사식당 제육 백반", 4: "윤기 도는 제육 백반", 3: "제육 백반", 2: "짠 제육 백반", 1: "탄 제육"}, "divine": "전설의 기사식당 백반"},
    "gukbap": {"name": "소고기 국밥", "needs": {"beef": 1, "rice": 1}, "dc": 20, "makes": 2, "sat": 60,
               "names": {5: "새벽 장터 국밥", 4: "뜨끈한 소고기 국밥", 3: "소고기 국밥", 2: "싱거운 국밥", 1: "뼈만 남은 국물"}, "divine": "첫 숟가락에 멎는 국밥"},
    "doenjang": {"name": "된장찌개 계란말이 정식", "needs": {"tofu": 1, "egg": 1, "rice": 1}, "dc": 20, "makes": 2, "sat": 55,
                 "names": {5: "할머니 손맛 된장 정식", 4: "구수한 된장 정식", 3: "된장찌개 계란말이 정식", 2: "짠 된장 정식", 1: "탄 계란말이"}, "divine": "집으로 돌아온 맛 된장 정식"},
    "springNoodle": {"name": "봄동 잔치국수", "needs": {"noodles": 1, "greens": 1}, "dc": 16, "makes": 2, "sat": 40,
                     "names": {5: "봄날 잔치국수", 4: "따끈한 잔치국수", 3: "잔치국수", 2: "불어 터진 국수", 1: "풀 맛 나는 덩어리"}, "divine": "탑 위의 봄 국수"},
    "campStew": {"name": "야영 꿀꿀이죽", "needs": {}, "dc": 16, "makes": 2, "sat": 45,
                 "names": {5: "기적의 꿀꿀이죽", 4: "먹을 만한 꿀꿀이죽", 3: "꿀꿀이죽", 2: "정체불명의 죽", 1: "쓰레기"}, "divine": "전설의 꿀꿀이죽"},
}
# 전식(戰食): 마물 식재료로 만드는 전투용 요리. 요리 판정에 따라 일반·상급·특급·신화급 (<id>_g0~g3)
dish_recipes = {
    "lizardSkewer": {"name": "화염도마뱀 숯불 꼬치", "needs": {"lizardTail": 1}, "dc": 18, "makes": 2, "sat": 30,
                     "dish": {"atkPct": 0.2, "rounds": 3, "fireRes": True}, "icon": "skewer",
                     "desc": "숯불에 구운 화염도마뱀 꼬리살. 씹으면 입안이 화끈하고 손끝까지 피가 돈다."},
    "wolfSoup": {"name": "빙결늑대 설렁탕", "needs": {"wolfBone": 1, "rice": 1}, "dc": 22, "makes": 2, "sat": 60,
                 "dish": {"maxMp": 25, "mpRegen": 8, "rounds": 5, "coldRes": True}, "icon": "soup",
                 "desc": "빙결늑대 사골을 오래 곤 뽀얀 국물. 김이 서린 그릇을 쥐면 손끝의 냉기가 녹는다."},
    "starSteak": {"name": "별소 등심 스테이크", "needs": {"starBeef": 1}, "dc": 24, "makes": 2, "sat": 65,
                  "dish": {"atkPct": 0.15, "check": 2, "rounds": 4}, "icon": "steak",
                  "desc": "A급 게이트 별소 등심을 센 불에 굽고 소금만 쳤다. 칼이 들어가는 소리부터 다르다."},
    "salmonBowl": {"name": "빙하 연어 덮밥", "needs": {"glacierSalmon": 1, "rice": 1}, "dc": 22, "makes": 2, "sat": 55,
                   "dish": {"maxMp": 15, "mpRegen": 5, "rounds": 4, "coldRes": True}, "icon": "salmon",
                   "desc": "러시아 빙하 연어를 두툼하게 썰어 밥 위에 얹었다. 입안이 서늘하게 맑아진다."},
    "lotusHotpot": {"name": "어비스 연근 전골", "needs": {"abyssLotus": 1, "beef": 1}, "dc": 26, "makes": 2, "sat": 55,
                    "dish": {"eroHalf": True, "noCramp": True, "rounds": 99}, "icon": "hotpot",
                    "desc": "검은 연근을 얇게 저며 양지 육수에 끓인 전골. 국물을 삼키면 머릿속이 조용해진다."},
}
import cairo  # noqa: E402
dish_recipes.update(cairo.dish_recipes)
items.update(cairo.items)
DISH_GRADES = [("일반", 1), ("상급", 1.25), ("특급", 1.5), ("신화급", 2)]
for rid, rc in dish_recipes.items():
    for g, (gname, mul) in enumerate(DISH_GRADES):
        dish = {k: (round(v * mul, 2) if isinstance(v, (int, float)) and not isinstance(v, bool) and k != "rounds" else v) for k, v in rc["dish"].items()}
        if isinstance(dish.get("maxMp"), float): dish["maxMp"] = int(round(dish["maxMp"]))
        if isinstance(dish.get("mpRegen"), float): dish["mpRegen"] = int(round(dish["mpRegen"]))
        items[f"{rid}_g{g}"] = {"name": f"{gname} {rc['name']}", "desc": f"직접 만든 전식. {rc['desc']} 등급: {gname}.", "food": {"tier": 3 + min(g, 2), "sat": rc["sat"]}, "dish": dish, "battle": True, "icon": rc["icon"]}
recipes.update(dish_recipes)

# 맛 등급 (높은 순): 천상의 맛 > 아주 맛있음 > 맛있음 > 먹을만함 > 맛없음
# 천상의 맛(5)은 희귀 재료 + 대성공 요리, 탑·게이트 드랍, 경매로만 얻는다
TASTE = {5: "천상의 맛", 4: "아주 맛있음", 3: "맛있음", 2: "먹을만함", 1: "맛없음"}
for rid, rc in recipes.items():
    if rc.get("dish"):
        continue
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
    {"item": "rice", "price": 2}, {"item": "egg", "price": 1}, {"item": "beef", "price": 6}, {"item": "pork", "price": 3}, {"item": "tofu", "price": 1},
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
TALK_NPCS = {**TALK_NPCS, **cairo.TALK_NPCS}
# 19차: NPC가 대화 중에 공짜로 건넬 수 있는 물건 (캐릭터마다 max개까지, 하루 한 번). 건넨다고 말하면 실제로 아이템 창에 들어온다
HANDS = {
    "d_parkcm": {"coffee": {"max": 3}, "potion3": {"max": 1}},
    "d_daeun": {"candy": {"max": 3}, "coffee": {"max": 2}},
    "d_jihye": {"potion3": {"max": 2}, "mp3": {"max": 2}},
    "d_jongsu": {"riftSteel": {"max": 1}},
    "d_yeonwoo": {"coffee": {"max": 2}, "maneriaCoupon": {"max": 1}},
    "d_daesung": {"soju": {"max": 3}},
    "d_yuri": {"mp1": {"max": 3}, "coffee": {"max": 2}},
    "d_choiyj": {"ration": {"max": 2}},
    "d_amira": {"sunDate": {"max": 3}, "potion3": {"max": 1}},
    "d_viktor": {"potion3": {"max": 1}},
}
for _k, _v in HANDS.items():
    if _k in TALK_NPCS:
        TALK_NPCS[_k]["hands"] = _v
TALK_NODES = {**TALK_NODES, **cairo.TALK_NODES}
import economy as eco  # noqa: E402

items.update(eco.equipment)
items.update(eco.materials)
items.update(eco.divine_foods)
# 특별한 물건만 값을 크게 올린다 (컵라면·곰 인형 같은 평범한 건 그대로)
for x in shop:
    if x["item"] in eco.special_prices:
        x["price"] = eco.special_prices[x["item"]]
shop.extend(eco.shop_equipment)

bosses = {
    "spar": {"pvp": True, "name": "대련", "bgm": "boss_duel",
             "intro": "관리국 지하 훈련장. 두 사람이 마주 선다. 목숨을 걸지 않는 싸움이다. 한쪽이 쓰러지면 끝난다."},
}
bosses.update(GATE_BOSSES)

# 21차 (유림: 같은 아이콘으로 때우지 말 것): 아이콘을 남과 같이 쓰던 재료·요리에 제 그림 (요리 등급 _g0~3 포함)
import re as _re  # noqa: E402
OWN_ICON = {"redStew", "goldEelBox", "starTartare", "redShell", "spiceBag", "sunDate", "towerHoney", "starBeef", "glacierSalmon", "rainSeal", "witnessShard"}
for _id, _it in items.items():
    if _re.sub(r"_(g?\d)$", "", _id) in OWN_ICON:
        _it["icon"] = _re.sub(r"_(g?\d)$", "", _id)
# 22차: 예고 없는 필수 참여 돌발 (daily.js surpriseFor)
import surprise  # noqa: E402
daily["surprises"] = surprise.SURPRISES

data = {"id": "common", "items": items, "shop": shop, "shopWeek": SHOP_WEEK, "recipes": recipes, "daily": daily, "bosses": bosses, "nodes": TALK_NODES, "npcs": TALK_NPCS,
        "equipGrades": eco.EQUIP_GRADES, "dept": eco.dept, "smith": eco.smith, "auction": eco.auction, "drops": eco.drops, "luck": eco.luck,
        "map": MAP, "maps": {"cairo": cairo.CAIRO_MAP}, "gateEvents": GATE_EVENTS}
dump('common', data)
