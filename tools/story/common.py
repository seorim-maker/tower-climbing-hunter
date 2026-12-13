"""공통 데이터: 소지품, 음식, 상점, 요리법, 하루 고르기, 대련. data/common.json"""
from h import T, ch, dump

items = {
    # 회복
    "potion": {"name": "회복약", "desc": "관리국 보급 회복 앰플. 체력을 되돌린다.", "use": {"hp": 10}},
    "mpPotion": {"name": "마나 앰플", "desc": "파란 앰플. 이능력을 쓸 힘(MP)을 되돌린다.", "use": {"mp": 6}},
    # 파는 음식
    "candy": {"name": "딸기 사탕", "desc": "류시안의 주머니에 늘 있는 사탕. 배는 안 부르다.", "food": {"tier": 2, "sat": 5}},
    "onigiri": {"name": "삼각김밥", "desc": "편의점 참치마요. 실패가 없는 맛.", "food": {"tier": 2, "sat": 25}},
    "cupRamen": {"name": "컵라면", "desc": "뜨거운 물만 있으면 된다. 탑 안에서는 귀한 맛.", "food": {"tier": 2, "sat": 30}},
    "energyBar": {"name": "헌터용 영양바", "desc": "관리국 보급품. 영양은 완벽하고 맛은 모래 같다.", "food": {"tier": 1, "sat": 35}},
    "ration": {"name": "전투식량", "desc": "물을 부으면 비빔밥이 된다고 쓰여 있다. 된다고 쓰여만 있다.", "food": {"tier": 1, "sat": 55}},
    "sandwich": {"name": "수제 샌드위치", "desc": "연남동 샌드위치 가게. 계란이 두툼하다.", "food": {"tier": 3, "sat": 35}},
    "saltBread": {"name": "소금빵", "desc": "망원동에서 줄 서서 사는 소금빵. 버터 냄새가 미쳤다. 그래도 빵은 빵이다.", "food": {"tier": 3, "sat": 25}},
    # 아주 맛있음: 균열·탑 재료로 만든 음식. 일반 재료로는 나오지 않는다
    "goldEelBox": {"name": "균열산 황금장어 도시락", "desc": "B급 균열 안쪽 늪에서만 잡히는 황금장어. 한 마리가 집 한 채 값이다. 먹으면 피가 뜨거워진다.", "food": {"tier": 4, "sat": 60}, "icon": "campStew"},
    "starBeef": {"name": "심층 균열 별소 등심", "desc": "A급 균열의 초원에서 사는 별무늬 소. 전 세계 유통량 한 해 이백 킬로그램.", "food": {"tier": 4, "sat": 70}, "icon": "pork"},
    "mysteryCan": {"name": "라벨 없는 통조림", "desc": "균열 근처 노점에서 떨이로 판다. 흔들면 소리가 이상하다.", "food": {"bad": True, "tier": 1, "sat": 30}},
    # 선물용 (상점). 먹거나 쓸 수는 없고, 주고받는 물건
    "bouquet": {"name": "꽃다발", "desc": "망원동 꽃집의 작은 꽃다발. 3월이라 프리지어가 많다.", "gift": True},
    "perfume": {"name": "향수", "desc": "성수동 조향 공방의 작은 병. 비 온 뒤 흙 냄새가 난다.", "gift": True},
    "scarf": {"name": "캐시미어 목도리", "desc": "빨간 목도리. 3월 바람에 딱 좋다.", "gift": True},
    "plush": {"name": "곰 인형", "desc": "손바닥만 한 곰. 눈이 조금 비뚤다. 그게 귀엽다.", "gift": True},
    "fountainPen": {"name": "만년필", "desc": "각인 서비스가 되는 만년필. 계약서에 서명할 때 쓰면 손이 덜 떨린다고 한다.", "gift": True},
    "watch": {"name": "헌터용 손목시계", "desc": "균열 경보와 연동되는 시계. 충격에 강하다. S급 염력으로 던져도 안 깨진다고 광고한다.", "gift": True},
    "riftNecklace": {"name": "균열석 목걸이", "desc": "C급 균열에서 나온 보랏빛 결정을 세공한 목걸이. 어둠 속에서 아주 희미하게 빛난다.", "gift": True},
    "photocard": {"name": "S급 헌터 포토카드", "desc": "관리국 공식 굿즈. 무작위로 한 장. 류시안 카드가 제일 잘 팔린다.", "gift": True},
    # 주마다 바뀌는 상점 물건 (선물용·간식)
    "wine": {"name": "균열산 포도주", "desc": "D급 균열 포도밭에서 난 포도로 담갔다. 헌터들 사이에서 축하 선물로 유명하다.", "gift": True},
    "candle": {"name": "향초", "desc": "무화과 향. 불을 붙이면 방이 조금 덜 조용해진다.", "gift": True},
    "mug": {"name": "관리국 굿즈 머그컵", "desc": "‘오늘도 무사히 퇴근’이라고 쓰여 있다. 관리국 직원들이 제일 많이 산다.", "gift": True},
    "riftRing": {"name": "균열석 반지", "desc": "B급 균열석을 깎아 만든 반지. 손가락에 끼면 아주 미세하게 따뜻하다.", "gift": True},
    "towerMini": {"name": "탑 미니어처", "desc": "서울 탑 10만분의 1 모형. 꼭대기는 일부러 안 만들었다. 아무도 모르니까.", "gift": True},
    "hairpin": {"name": "방울 머리핀", "desc": "작은 은방울이 달린 머리핀. 흔들면 딸랑 소리가 난다.", "gift": True},
    "cake": {"name": "딸기 생크림 케이크", "desc": "연남동 케이크 가게. 3월 한정 딸기. 축하할 일이 없어도 산다.", "food": {"tier": 3, "sat": 40}, "gift": True},
    "macaron": {"name": "마카롱 세트", "desc": "여섯 개들이. 하나씩 색이 다르다.", "food": {"tier": 3, "sat": 20}, "gift": True},
    # 재료
    "rice": {"name": "쌀 한 봉", "desc": "밥 두어 공기 분량.", "ingredient": True},
    "egg": {"name": "달걀", "desc": "망원시장 달걀집. 노른자가 탱탱하다.", "ingredient": True},
    "kimchi": {"name": "묵은지", "desc": "하루식당 김치냉장고 맨 아래 칸. 아버지가 담근 마지막 해 것.", "ingredient": True},
    "pork": {"name": "돼지고기", "desc": "앞다리살 한 근.", "ingredient": True},
    "tofu": {"name": "두부", "desc": "시장 두부집 손두부. 아직 따뜻하다.", "ingredient": True},
    "greens": {"name": "봄나물", "desc": "냉이랑 달래. 3월의 맛.", "ingredient": True},
    "noodles": {"name": "소면", "desc": "한 단.", "ingredient": True},
    # 희귀 재료: 균열·탑에서 나온다. 요리에 하나 넣으면 '아주 맛있음'까지 나올 수 있다
    "agwiLiver": {"name": "아귀 어미의 간", "desc": "B급 균열 보스의 간. 관리국 감정: 식용 가능, 마력 함량 높음. 요리에 넣으면 맛이 달라진다.", "ingredient": True, "rare": True},
    "saltFlower": {"name": "61층 소금꽃", "desc": "소금 정원 울타리에서 꺾은 꽃. 혀에 대면 꿈처럼 단맛이 번진다. 탑 재료.", "ingredient": True, "rare": True},
    "riftPepper": {"name": "균열산 흑후추", "desc": "C급 이상 균열에서만 자라는 후추. 한 알에 국 한 솥이 바뀐다.", "ingredient": True, "rare": True},
}

# 요리법: 요리 판정 결과에 따라 <id>_<등급> 음식이 생긴다
recipes = {
    "eggRice": {"name": "간장계란밥", "needs": {"rice": 1, "egg": 1}, "dc": 15, "makes": 1, "sat": 35,
                "names": {5: "인생 간장계란밥", 4: "고소한 간장계란밥", 3: "간장계란밥", 2: "짠 간장계란밥", 1: "새카만 계란밥"}, "divine": "별빛 간장계란밥"},
    "kimchiStew": {"name": "김치찌개", "needs": {"kimchi": 1, "pork": 1, "tofu": 1}, "dc": 22, "makes": 2, "sat": 50,
                   "names": {5: "아버지 맛 김치찌개", 4: "얼큰한 김치찌개", 3: "김치찌개", 2: "맹탕 김치찌개", 1: "탄내 나는 김치찌개"}, "divine": "꿈에서 먹은 김치찌개"},
    "gukbap": {"name": "돼지국밥", "needs": {"pork": 1, "rice": 1}, "dc": 22, "makes": 2, "sat": 60,
               "names": {5: "하루식당 국밥 특", 4: "뽀얀 돼지국밥", 3: "돼지국밥", 2: "누린내 나는 국밥", 1: "회색 국물"}, "divine": "정호식당 그 국밥"},
    "springNoodle": {"name": "냉이 잔치국수", "needs": {"noodles": 1, "greens": 1}, "dc": 28, "makes": 2, "sat": 40,
                     "names": {5: "봄이 오는 잔치국수", 4: "향긋한 잔치국수", 3: "잔치국수", 2: "불어 터진 국수", 1: "풀 맛 나는 덩어리"}, "divine": "탑 위의 봄 국수"},
    "campStew": {"name": "탑 안 꿀꿀이죽", "needs": {}, "dc": 22, "makes": 2, "sat": 45,
                 "names": {5: "기적의 꿀꿀이죽", 4: "먹을 만한 꿀꿀이죽", 3: "꿀꿀이죽", 2: "정체불명의 죽", 1: "쓰레기"}, "divine": "전설의 꿀꿀이죽"},
}
# 맛 등급 (높은 순): 천상의 맛 > 아주 맛있음 > 맛있음 > 먹을만함 > 맛없음
# 천상의 맛(5)은 희귀 재료 + 대성공 요리, 탑·균열 드랍, 경매로만 얻는다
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
    {"item": "potion", "price": 150}, {"item": "mpPotion", "price": 120},
    {"item": "onigiri", "price": 1}, {"item": "cupRamen", "price": 1}, {"item": "energyBar", "price": 2}, {"item": "ration", "price": 2},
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
from daily import daily  # noqa: E402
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

data = {"id": "common", "items": items, "shop": shop, "shopWeek": SHOP_WEEK, "recipes": recipes, "daily": daily, "bosses": bosses, "nodes": {},
        "equipGrades": eco.EQUIP_GRADES, "dept": eco.dept, "smith": eco.smith, "auction": eco.auction, "drops": eco.drops, "luck": eco.luck}
dump('common', data)
