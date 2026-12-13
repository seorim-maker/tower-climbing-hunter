"""장비·재료·천상의 맛·백화점·대장간·경매·드랍·행운 줍기 데이터. common.py가 불러 쓴다.
돈 단위: 1 G = 1만 원. 고등급 헌터 수입 기준 (61층 공략 수당 8만 G, 74층 30만 G)."""

# ---------- 장비 ----------
# slot: weapon(1) / acc(3) / armor(2). grade 1 일반 · 2 고급 · 3 희귀 · 4 영웅 · 5 전설
# fx: hit 명중, dmg 피해 배율(+0.1 = 10%), range 사거리, move 이동, def 방어, mdef 정신 방어, hp 최대 체력, mp 최대 MP, check 이야기 판정 보정
EQUIP_GRADES = {1: "일반", 2: "고급", 3: "희귀", 4: "영웅", 5: "전설"}


def eq(name, slot, grade, desc, icon, **fx):
    return {"name": name, "desc": desc, "icon": icon, "equip": {"slot": slot, "grade": grade, "fx": fx}}


equipment = {
    # 무기
    "knife1": eq("관리국 보급 전술 나이프", "weapon", 1, "신입 헌터에게 지급되는 나이프. 손에 익으면 그럭저럭.", "knife", hit=1),
    "baton2": eq("카본 강화 진압봉", "weapon", 2, "경찰 특공대 납품용. 가볍고 단단하다.", "baton", hit=2, dmg=0.05),
    "focus2": eq("이능 집중 장갑", "weapon", 2, "손끝으로 이능을 모아 주는 장갑. 서포터·원거리형이 많이 낀다.", "glove", hit=1, mp=2),
    "riftDagger3": eq("균열강 단검", "weapon", 3, "B급 균열에서 나온 금속으로 벼린 단검. 이능이 칼날을 타고 흐른다.", "dagger", hit=3, dmg=0.1),
    "conductor3": eq("공명 지휘봉", "weapon", 3, "끝에 균열석이 박힌 짧은 지휘봉. 휘두르는 방향으로 이능이 멀리 뻗는다.", "wand", hit=2, range=1),
    "fangBlade4": eq("아귀 이빨 소검", "weapon", 4, "아귀 어미의 송곳니를 통째로 갈아 만든 소검. 닿으면 상처가 벌어진다.", "fang", hit=4, dmg=0.2),
    "saltStaff4": eq("소금결 지팡이", "weapon", 4, "61층 소금꽃을 녹여 입힌 지팡이. 꿈을 가르는 감각이 있다.", "staff", hit=3, range=1, mdef=2),
    "dawn5": eq("명장 작 「새벽」", "weapon", 5, "명장 윤석두가 십 년 만에 벼린 칼. 칼날에 새벽빛이 고여 있다.", "dawn", hit=6, dmg=0.35, range=1, move=1),
    # 방어구
    "vest1": eq("관리국 방검 조끼", "armor", 1, "보급품. 칼은 막는데 균열 짐승 이빨은 장담 못 한다.", "vest", defense=1, hp=5),
    "coat2": eq("헌터용 전술 코트", "armor", 2, "방탄 섬유를 넣은 코트. 백화점 3층 스테디셀러.", "coat", defense=2, hp=10),
    "boots2": eq("균열 지형용 전투화", "armor", 2, "미끄러지지 않는 밑창. 시장 바닥에서도.", "boots", defense=1, move=1),
    "riftLeather3": eq("균열가죽 갑옷", "armor", 3, "C급 균열 짐승 가죽을 겹겹이 무두질했다.", "leather", defense=3, hp=20),
    "saltPlate4": eq("소금결정 흉갑", "armor", 4, "소금꽃 결정을 엮은 흉갑. 정신을 갉는 것들이 미끄러진다.", "plate", defense=4, mdef=4, hp=35),
    "sleepVeil5": eq("잠의 장막", "armor", 5, "74층에서 나온 꿈 비단으로 지은 망토. 걸치면 세상이 반 박자 느려진다.", "veil", defense=5, mdef=7, hp=60),
    # 장신구
    "coin1": eq("행운의 동전", "acc", 1, "구멍 뚫린 옛날 동전. 헌터들 사이에 미신이 많다.", "coin", check=1),
    "earpiece2": eq("집중 이어피스", "acc", 2, "잡음을 걸러 주는 이어피스. 정신 공격에 조금 덜 흔들린다.", "earpiece", mdef=2, mp=2),
    "anklet3": eq("질풍 발찌", "acc", 3, "바람결 균열석을 꿴 발찌. 발이 가벼워진다.", "anklet", move=1, defense=1),
    "charm3": eq("균열석 부적", "acc", 3, "균열석에 이름을 새긴 부적. 판정이 한 끗 좋아진다.", "charm", check=2, hit=1),
    "smithRing4": eq("명장의 반지", "acc", 4, "명장 윤석두가 연습 삼아 만들었다는 반지. 연습이 이 정도다.", "ring", hit=2, defense=2, check=2),
    "towerEye5": eq("탑의 눈 목걸이", "acc", 5, "감긴 눈 모양의 펜던트. 걸면 탑이 무엇을 할지 아주 조금 먼저 보인다.", "eye", check=3, hit=3, mdef=4),
}

# 장비 재료 (대장간 의뢰용)
materials = {
    "riftSteel": {"name": "균열강 주괴", "desc": "B급 이상 균열에서 나온 금속. 대장간 의뢰의 기본 재료.", "material": True, "icon": "ingot"},
    "agwiFang": {"name": "아귀 어미의 송곳니", "desc": "B급 균열 보스의 송곳니. 아직도 날이 서 있다.", "material": True, "icon": "fang"},
    "dreamSilk": {"name": "꿈 비단", "desc": "74층 잠든 것의 꿈이 굳어 실이 된 것. 세상에 몇 필 없다.", "material": True, "icon": "silk"},
    "starCore": {"name": "별핵", "desc": "S급 균열 보스의 심장에서 나오는 결정. 경매에 나오면 뉴스가 된다.", "material": True, "icon": "core"},
}

# 천상의 맛: 드랍·대성공 요리·경매로만
divine_foods = {
    "towerHoney": {"name": "탑꿀 한 숟갈", "desc": "탑 상층 꽃에서만 모이는 꿀. 혀에 닿으면 하루가 다시 시작된다.", "food": {"tier": 5, "sat": 30}, "icon": "honey"},
    "starTartare": {"name": "별소 육회", "desc": "심층 균열 별소를 그날 잡아 그날 낸 육회. 먹는 동안 별이 보인다.", "food": {"tier": 5, "sat": 50}, "icon": "pork"},
}

# ---------- 가격 (특별한 물건만 크게 올린다) ----------
# 평범한 물건(컵라면, 곰 인형 등)은 그대로. 균열·탑에서 난 것, 귀한 것만
special_prices = {
    "goldEelBox": 25000, "starBeef": 60000, "riftPepper": 8000,
    "riftNecklace": 30000, "riftRing": 15000, "wine": 1500, "watch": 3000,
}

# 상점에 새로 들이는 장비 (주간 입고). 일반·고급만. 희귀 이상은 대장간·백화점
shop_equipment = [
    {"item": "knife1", "price": 300, "week": True}, {"item": "vest1", "price": 400, "week": True},
    {"item": "coin1", "price": 200, "week": True}, {"item": "baton2", "price": 3500, "week": True},
    {"item": "coat2", "price": 4000, "week": True}, {"item": "earpiece2", "price": 3000, "week": True},
]

# ---------- 헌터 전용 백화점 ----------
# 층마다 들어갈 수 있는 등급. 최상층은 A·S급만 (동행인은 함께 들어갈 수 있다)
dept = {
    "name": "헌터 전용 백화점 「아크」",
    "desc": "여의도 헌터관리국 옆 12층 건물. 입구에서 헌터 카드를 찍어야 들어간다. 층이 높을수록 등급 제한이 걸린다.",
    "floors": [
        {"floor": 1, "name": "1층 · 생활관", "min": "E", "desc": "헌터 굿즈, 선물, 간식. 관광객처럼 보이는 E급들이 많다.",
         "goods": [{"item": "photocard", "price": 1}, {"item": "mug", "price": 2}, {"item": "bouquet", "price": 8}, {"item": "cake", "price": 5}, {"item": "perfume", "price": 35}, {"item": "scarf", "price": 25}]},
        {"floor": 3, "name": "3층 · 장비관", "min": "C", "desc": "중견 길드 헌터들이 장비를 고른다. 시착실 앞에 줄이 있다.",
         "goods": [{"item": "coat2", "price": 4200}, {"item": "boots2", "price": 3800}, {"item": "focus2", "price": 3600}, {"item": "earpiece2", "price": 3100}, {"item": "potion", "price": 160}]},
        {"floor": 7, "name": "7층 · 균열 소재관", "min": "B", "desc": "균열에서 나온 재료와 희귀 장비. 유리 진열장마다 경비가 서 있다.",
         "goods": [{"item": "riftSteel", "price": 20000}, {"item": "riftLeather3", "price": 52000}, {"item": "anklet3", "price": 33000}, {"item": "riftPepper", "price": 8500}, {"item": "goldEelBox", "price": 26000}]},
        {"floor": 12, "name": "12층 · 라운지 「정점」", "min": "A", "desc": "A·S급 전용 층. 창밖으로 한강 탑이 정면으로 보인다. 직원이 이름을 먼저 부른다.",
         "goods": [{"item": "charm3", "price": 38000}, {"item": "conductor3", "price": 48000}, {"item": "starBeef", "price": 62000}, {"item": "riftNecklace", "price": 30000}]},
    ],
}

# ---------- 대장간 ----------
# 명장 윤석두: 아무 의뢰나 받지 않는다. 임하루는 아버지 대부터 하루식당 단골이라 받아 준다.
# 류시안은 혼자 오면 거절 (무기를 안 쓰는 염력 헌터를 싫어한다). 임하루와 함께 오거나 하루식당 국밥을 들고 오면 받는다.
smith = {
    "name": "망원동 「쇠와 불」 대장간",
    "desc": "망원시장 뒷골목. 간판 대신 문 앞에 모루가 놓여 있다. 안쪽 화덕은 이십 년째 꺼진 적이 없다.",
    "goods": [{"item": "riftDagger3", "price": 42000}, {"item": "conductor3", "price": 46000}, {"item": "riftLeather3", "price": 50000},
              {"item": "anklet3", "price": 31000}, {"item": "baton2", "price": 3300}, {"item": "boots2", "price": 3600}],
    "smiths": {
        "oh": {"name": "오태식", "title": "대장장이 · B급 생산계", "desc": "팔뚝에 화상 자국이 가득한 사십 대. 말수는 적고 일은 빠르다. 아무 의뢰나 받는다. 돈만 맞으면.",
               "orders": [
                   {"item": "fangBlade4", "needs": {"agwiFang": 1, "riftSteel": 1}, "fee": 30000, "days": 2},
                   {"item": "saltStaff4", "needs": {"saltFlower": 1, "riftSteel": 1}, "fee": 35000, "days": 3},
                   {"item": "saltPlate4", "needs": {"saltFlower": 1, "riftSteel": 2}, "fee": 45000, "days": 3},
               ]},
        "yoon": {"name": "윤석두", "title": "명장 · 국내 셋뿐인 S급 장비 제작자", "desc": "일흔이 넘은 노인. 앞치마에 국밥 국물 자국. 마음에 안 드는 손님에게는 망치도 안 든다.",
                 "picky": True,
                 "orders": [
                     {"item": "dawn5", "needs": {"riftSteel": 2, "saltFlower": 1, "starCore": 1}, "fee": 200000, "days": 5},
                     {"item": "sleepVeil5", "needs": {"dreamSilk": 2}, "fee": 300000, "days": 7},
                     {"item": "smithRing4", "needs": {"riftSteel": 1}, "fee": 60000, "days": 2},
                     {"item": "towerEye5", "needs": {"dreamSilk": 1, "starCore": 1}, "fee": 250000, "days": 6},
                 ],
                 "trust": {"haru": "“정호 아들 왔냐. 국밥은? …됐다, 말해 봐. 뭘 만들어 줄까.”",
                           "refuse": "“염력 쓰는 놈들은 칼을 안 들어. 칼 안 드는 놈한테 칼 만들어 줄 이유가 없지.” 윤석두가 화덕으로 돌아선다. 망치도 들지 않는다.",
                           "withHaru": "“…정호 아들이 데려왔으니 봐준다. 이번만이다.”",
                           "gukbap": "윤석두가 국밥 봉지를 받아 냄새를 맡는다. 한참. “…하루식당 거구만. 앉아. 들어나 보자.”"}},
    },
}

# ---------- 경매 ----------
# 며칠에 한 번 열린다. 상점·백화점에서 팔지 않는 최상급 장비·재료·천상의 맛
auction = {
    "name": "헌터관리국 공인 경매장",
    "desc": "관리국 지하 3층 원형 홀. 번호판을 든 길드 대리인들이 빼곡하다. 조명은 경매대 위 물건에만 떨어진다.",
    "every": 3,  # 게임 속 사흘에 한 번 (1일, 4일, 7일, …)
    "lots": [
        {"item": "starCore", "base": 120000, "lore": "지난달 인도네시아 S급 균열에서 나온 별핵. 이번 시즌 국내에 풀리는 유일한 물량."},
        {"item": "towerEye5", "base": 400000, "lore": "실종된 뉴욕 랭커의 유품이라는 소문. 출처는 비공개."},
        {"item": "dreamSilk", "base": 90000, "lore": "74층 공략 이전에 밀반출된 꿈 비단 한 필. 관리국이 압수해 공매로 넘겼다."},
        {"item": "towerHoney", "base": 15000, "lore": "뉴욕 탑 70층대에서 채집된 꿀. 한 숟갈 분량. 천상의 맛."},
        {"item": "dawn5", "base": 900000, "lore": "명장 윤석두의 옛 작품. 주인이 은퇴하며 내놓았다."},
        {"item": "starTartare", "base": 12000, "lore": "오늘 아침 도축된 별소. 경매 직후 바로 조리해 준다. 천상의 맛."},
    ],
}

# ---------- 드랍 ----------
# 고등급 균열·탑 층을 클리어하면 가끔 장비·재료가 떨어진다
drops = {
    "riftB": {"chance": 0.45, "pool": [["riftLeather3", 3], ["riftDagger3", 3], ["anklet3", 2], ["riftSteel", 4]]},
    "floor61": {"chance": 0.6, "pool": [["saltStaff4", 2], ["saltPlate4", 1], ["charm3", 3], ["riftSteel", 4], ["towerHoney", 2]]},
    "floor74": {"chance": 1.0, "pool": [["dreamSilk", 4], ["sleepVeil5", 1], ["towerEye5", 1], ["smithRing4", 2], ["towerHoney", 2]]},
}

# ---------- 행운: 주변 살피기 ----------
# 하루에 한 번. 행운 판정. 탑 안에서는 탑 재료를 줍는다
luck = {
    "dc": 18,
    "city": {
        "crit": {"lines": ["보도블록 틈에 보랏빛이 반짝인다. 균열석 조각이다. 이 정도면 백화점 7층에서 산다."], "item": ["riftSteel"]},
        "success": [
            {"lines": ["자판기 아래로 손을 넣어 본다. 동전 몇 개… 그리고 접힌 지폐. 헌터 앱에 충전한다."], "gold": 3},
            {"lines": ["벤치 위에 누가 두고 간 포토카드가 있다. 주인을 찾는 쪽지도 없다."], "item": ["photocard"]},
            {"lines": ["편의점 행사 경품 응모권을 줍는다. 긁어 보니 당첨. 삼각김밥 한 개."], "item": ["onigiri"]},
            {"lines": ["골목 화분 옆에 은방울이 달린 머리핀이 떨어져 있다. 반짝반짝하다."], "item": ["hairpin"]},
        ],
        "fail": {"lines": ["두리번거린다. 비둘기가 같이 두리번거린다. 아무것도 없다."]},
        "critFail": {"lines": ["뭔가를 밟았다. 껌이다. 신발을 닦다가 지나가던 사람과 부딪혀 커피를 뒤집어쓴다."], "food": -5},
    },
    "tower": {
        "crit": {"lines": ["바닥 틈에서 꿀처럼 진한 빛이 배어 나온다. 탑꿀이다. 손가락 끝에 한 숟갈이 맺힌다."], "item": ["towerHoney"]},
        "success": [
            {"lines": ["무너진 벽 틈에 금속이 박혀 있다. 비틀어 빼낸다. 균열강이다."], "item": ["riftSteel"]},
            {"lines": ["누군가 두고 간 보급 상자. 회복약 하나가 남아 있다."], "item": ["potion"]},
        ],
        "fail": {"lines": ["둘러봐도 탑의 바닥은 탑의 바닥일 뿐이다."]},
        "critFail": {"lines": ["손을 넣은 틈이 갑자기 좁아진다. 간신히 뺐다. 손등이 쓸렸다."], "hp": -4},
    },
}
