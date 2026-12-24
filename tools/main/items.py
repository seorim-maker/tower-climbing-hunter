"""본 게임 소지품·요리법·상점. common.py가 불러 쓴다.
돈 단위: 1 G = 1만 원. 회복제·마석 제품은 어느 나라 물건인지 설명에 적는다 (탑을 가진 나라마다 잘 만드는 것이 다르다).
요리는 강태하의 취미일 뿐이라 전투용 요리(전식)는 없다."""

items = {
    # ------------------------------------------------------------ 회복제·안정제
    "potion1": {"name": "하급 회복제", "short": "하급 HP", "grade": 1, "gradeName": "하급", "icon": "potion", "use": {"hp": 4},
                "desc": "상하이에서 대량으로 찍어 낸 저가 회복제. 베인 상처가 겨우 아문다. 성분표 글씨가 너무 작다. (HP 소량)"},
    "potion": {"name": "회복제", "short": "HP", "grade": 2, "gradeName": "중급", "use": {"hp": 10},
               "desc": "관리국 보급 회복 앰플. 서울산 마력 안정제를 섞어 울렁거림이 덜하다. (HP)"},
    "potion3": {"name": "상급 회복제", "short": "상급 HP", "grade": 3, "gradeName": "상급", "icon": "potion", "use": {"hp": 18},
                "desc": "시드니 청정 결정을 녹인 앰플. 마시면 바다 냄새가 난다. 뼈가 붙는 소리가 들린다. (HP 많이)"},
    "potion4": {"name": "최상급 회복제 「딥블루」", "short": "딥블루", "grade": 4, "gradeName": "최상급", "icon": "potion", "use": {"full": True},
                "desc": "시드니 앞바다 해저 게이트에서만 나오는 결정으로 만든다. 한 해 백 병 남짓. 관세가 절반이다. (HP·MP 전부, 컨디션 나쁨도 회복)"},
    "mp1": {"name": "하급 마력 앰플", "short": "하급 MP", "grade": 1, "gradeName": "하급", "icon": "mpPotion", "use": {"mp": 3},
            "desc": "편의점 냉장고 맨 아래 칸에 있다. 두통이 조금 가신다. (MP 소량)"},
    "mpPotion": {"name": "마력 앰플", "short": "MP", "grade": 2, "gradeName": "중급", "use": {"mp": 6},
                 "desc": "파란 앰플. 과부하 직전에 마시지 말라고 설명서에 굵게 쓰여 있다. (MP)"},
    "mp3": {"name": "서울산 마력 안정제", "short": "상급 MP", "grade": 3, "gradeName": "상급", "icon": "mpPotion", "use": {"mp": 12},
            "desc": "한국이 전 세계에 파는 효자 상품. 떨리던 마력이 결대로 가라앉는다. 수출 상자에는 다섯 나라 말이 찍혀 있다. (MP 많이)"},
    "mp4": {"name": "최상급 안정제 「한강 영도」", "short": "한강 영도", "grade": 4, "gradeName": "최상급", "icon": "mpPotion", "use": {"mpFull": True},
            "desc": "모스크바 냉각 마석으로 식혀 가며 만든 안정제. 두 나라가 사이가 좋은 달에만 생산된다. (MP 전부)"},
    "mintPotion": {"name": "민트초코 맛 회복제", "short": "민초 HP", "grade": 2, "gradeName": "시제품", "use": {"hp": 8},
                   "desc": "라파엘 메디컬 시제품. 쓴맛은 확실히 잡혔다. 대신 혀가 십 분쯤 파랗게 빛난다. (HP)"},
    # ------------------------------------------------------------ 음식
    "coffee": {"name": "캔커피", "desc": "관리국 복도 자판기에서도 나오는 흔한 캔커피. 건네기 좋다.", "food": {"tier": 2, "sat": 3}, "gift": True},
    "orange": {"name": "귤 한 알", "desc": "누가 쥐여 준 귤. 껍질이 얇다.", "food": {"tier": 2, "sat": 6}, "gift": True},
    "candy": {"name": "버찌 사탕", "desc": "투명한 봉지에 하나씩 싼 사탕. 입에 넣으면 달고, 조금 시다.", "food": {"tier": 2, "sat": 4}, "gift": True},
    "onigiri": {"name": "삼각김밥", "desc": "참치마요. 실패가 없는 맛.", "food": {"tier": 2, "sat": 25}},
    "cupRamen": {"name": "컵라면", "desc": "뜨거운 물만 있으면 된다.", "food": {"tier": 2, "sat": 30}},
    "energyBar": {"name": "헌터용 영양바", "desc": "관리국 보급품. 영양은 완벽하고 맛은 모래 같다.", "food": {"tier": 1, "sat": 35}},
    "ration": {"name": "전투식량", "desc": "물을 부으면 비빔밥이 된다고 쓰여 있다. 쓰여만 있다.", "food": {"tier": 1, "sat": 55}},
    "sandwich": {"name": "달걀 샌드위치", "desc": "여의도 지하상가 샌드위치. 달걀이 두툼하다.", "food": {"tier": 3, "sat": 35}},
    "saltBread": {"name": "소금빵", "desc": "망원동 골목에서 줄 서서 사는 소금빵. 바닥이 바삭하다.", "food": {"tier": 3, "sat": 25}, "gift": True},
    "bungeo": {"name": "붕어빵 한 봉지", "desc": "팥 둘, 슈크림 하나. 3월이 끝나면 노점도 끝난다.", "food": {"tier": 3, "sat": 20}, "gift": True},
    "tteokbokki": {"name": "떡볶이 한 컵", "desc": "망원시장 분식집. 매운 단계가 다섯 개 있다. 이건 두 번째.", "food": {"tier": 3, "sat": 30}, "gift": True},
    "macaron": {"name": "오벨리스크 마카롱 세트", "desc": "98층 디저트 살롱의 여섯 개들이. 색마다 이름이 있다.", "food": {"tier": 3, "sat": 15}, "gift": True},
    "cake": {"name": "생크림 딸기 케이크", "desc": "오벨리스크 지하 식품관. 축하할 일이 없어도 산다.", "food": {"tier": 3, "sat": 40}, "gift": True},
    "chocoTart": {"name": "연남동 초콜릿 타르트", "desc": "한 조각이 손바닥만 하다. 위에 소금이 세 알 올라가 있다.", "food": {"tier": 4, "sat": 20}, "gift": True},
    "beer": {"name": "캔맥주", "desc": "한강에서 마시면 맛이 두 배가 된다는 말이 있다.", "food": {"tier": 2, "sat": 5}, "gift": True},
    "chinaTea": {"name": "상하이 암차", "desc": "붉은 종이에 싼 찻잎 덩이. 바위 냄새가 난다. 선물용 포장지가 차보다 두껍다.", "food": {"tier": 4, "sat": 5}, "gift": True},
    "blackTea": {"name": "얼그레이 홍차 틴", "desc": "감귤 향이 나는 홍차. 뚜껑 안쪽에 우리는 시간이 초 단위로 적혀 있다.", "food": {"tier": 3, "sat": 3}, "gift": True, "icon": "teaTin"},
    "eelBox": {"name": "헌터 도시락 「장어」", "desc": "C급 게이트 늪에서 잡히는 황금장어를 구워 올렸다. 든든하다.", "food": {"tier": 4, "sat": 60}, "icon": "goldEelBox"},
    "mysteryCan": {"name": "라벨 없는 통조림", "desc": "야시장 떨이. 흔들면 소리가 이상하다.", "food": {"bad": True, "tier": 1, "sat": 30}},
    # ------------------------------------------------------------ 선물
    "bouquet": {"name": "꽃다발", "desc": "동네 꽃집의 작은 꽃다발. 3월이라 프리지어다.", "gift": True},
    "perfume": {"name": "향수", "desc": "성수동 조향 공방의 작은 병. 비 온 뒤 흙 냄새가 난다.", "gift": True},
    "scarf": {"name": "얇은 봄 스카프", "desc": "한강 바람이 아직 찰 때 두르기 좋다.", "gift": True},
    "plush": {"name": "인형뽑기 곰", "desc": "눈이 조금 비뚤다. 그게 귀엽다.", "gift": True},
    "fountainPen": {"name": "만년필", "desc": "보고서를 손으로 쓰는 사람은 이제 드물다. 그래서 더 좋은 선물이 된다.", "gift": True},
    "mug": {"name": "관리국 머그컵", "desc": "‘오늘도 무사히 퇴근’. 직원들이 제일 많이 산다.", "gift": True},
    "photocard": {"name": "헌터 포토카드", "desc": "무작위 한 장. 이번 달 표지는 태산 길드장 백승욱이다.", "gift": True},
    "towerMini": {"name": "20주년 흰 탑 모형", "desc": "개탑 20주년 기념품. 꼭대기는 일부러 안 만들었다고 한다.", "gift": True},
    "candle": {"name": "무화과 향초", "desc": "불을 붙이면 방이 조금 덜 조용해진다.", "gift": True},
    "wine": {"name": "포도주", "desc": "D급 게이트 언덕에서 난 포도로 담갔다. 축하 선물로 유명하다.", "gift": True},
    "whetstone": {"name": "잉걸 숫돌", "desc": "불 속성 마력에 닿으면 붉게 달아오르는 숫돌. 날을 갈면서 덥힐 수 있다.", "gift": True},
    "stomachMed": {"name": "라파엘 위장약", "desc": "공무원 사이에서 제일 많이 팔리는 약. 두 번째는 두통약이다.", "gift": True},
    "gibo": {"name": "낡은 기보집", "desc": "손때 묻은 바둑 기보집. 군데군데 누가 연필로 수를 적어 두었다.", "gift": True},
    "handWarmer": {"name": "마석 핫팩", "desc": "여섯 시간 간다. 야간 통제선에 서는 사람들은 이걸 상자째 산다.", "gift": True},
    "silkFan": {"name": "비단 부채", "desc": "종로 골목의 비단 부채. 펴면 소리가 난다.", "gift": True},
    "dripBag": {"name": "드립 커피 열 봉", "desc": "연구실 사람들이 좋아하는 산미 강한 원두.", "gift": True},
    "ribbon": {"name": "붉은 리본", "desc": "불에 그을리지 않게 짠 리본. 창끝에 묶는 사람이 있다고 한다.", "gift": True},
    "musicBox": {"name": "시끄러운 오르골", "desc": "뚜껑을 열면 노래가 나온다. 뚜껑을 닫아도 나온다.", "gift": True},
    # ------------------------------------------------------------ 기념품 (일상에서 생긴다)
    "frogBadge": {"name": "준법 개구리 배지", "desc": "신호를 지키던 그 개구리를 기념하는 배지. 강남구청이 이틀 만에 만들었다.", "gift": True},
    "convCoupon": {"name": "편의점 1+1 쿠폰", "desc": "알바생이 손글씨로 ‘평생 유효’라고 덧붙였다. 점장은 아직 모른다.", "gift": True, "icon": "coupon"},
    "fourCut": {"name": "네 컷 사진", "desc": "네 칸 가운데 세 칸이 흔들렸다.", "gift": True},
    "kidDrawing": {"name": "크레파스 그림", "desc": "흰 탑, 강, 그리고 손을 흔드는 사람 둘. 이름은 안 적혀 있다.", "gift": True},
    "oldMap": {"name": "안내 골렘의 옛 지도", "desc": "탑이 서기 전의 서울 지도. 강에 아무것도 없다.", "gift": True},
    "keyring": {"name": "비공식 키링", "desc": "누가 봐도 그 사람인데 이름은 안 적혀 있다. 무표정까지 똑같다.", "gift": True},
    # ------------------------------------------------------------ 재료
    "rice": {"name": "쌀 한 봉", "desc": "밥 두어 공기 분량.", "ingredient": True},
    "egg": {"name": "달걀", "desc": "망원시장 달걀집. 노른자가 탱탱하다.", "ingredient": True},
    "beef": {"name": "한우 양지", "desc": "국물 내기 좋은 한 덩이.", "ingredient": True},
    "kimchi": {"name": "묵은 김치", "desc": "반찬가게에서 산 김치 한 통. 찌개에 넣기 좋게 익었다.", "ingredient": True},
    "pork": {"name": "돼지고기", "desc": "앞다리살 한 근.", "ingredient": True},
    "tofu": {"name": "손두부", "desc": "시장 두부집에서 막 나온 것. 아직 따뜻하다.", "ingredient": True},
    "greens": {"name": "냉이와 달래", "desc": "3월 한 철. 흙을 털면 봄 냄새가 난다.", "ingredient": True},
    "noodles": {"name": "소면", "desc": "한 단.", "ingredient": True},
    "riftPepper": {"name": "게이트 후추", "desc": "C급 이상 게이트에서만 자란다. 한 알에 국 한 솥이 바뀐다.", "ingredient": True, "rare": True},
    "saltFlower": {"name": "황해 소금꽃", "desc": "서해 게이트 섬 바위에 맺힌 소금. 한국산과 중국산이 서로 원조라고 싸운다.", "ingredient": True, "rare": True},
}

# ------------------------------------------------------------ 요리 (강태하의 취미. 다섯 가지면 충분하다)
recipes = {
    "eggRice": {"name": "간장달걀밥", "needs": {"rice": 1, "egg": 1}, "dc": 12, "makes": 1, "sat": 35,
                "names": {5: "별빛 간장달걀밥", 4: "인생 간장달걀밥", 3: "고소한 간장달걀밥", 2: "짭짤한 달걀밥", 1: "새카만 달걀밥"}},
    "doenjang": {"name": "된장찌개 정식", "needs": {"tofu": 1, "greens": 1, "rice": 1}, "dc": 18, "makes": 2, "sat": 55,
                 "names": {5: "집으로 돌아온 맛 된장찌개", 4: "냉이 된장찌개 한 상", 3: "구수한 된장찌개", 2: "조금 짠 된장찌개", 1: "된장 물"}},
    "kimchiStew": {"name": "김치찌개", "needs": {"kimchi": 1, "pork": 1, "tofu": 1}, "dc": 19, "makes": 2, "sat": 50,
                   "names": {5: "꿈에서 먹은 김치찌개", 4: "이틀 끓인 김치찌개", 3: "얼큰한 김치찌개", 2: "맹한 김치찌개", 1: "탄내 나는 냄비"}},
    "gukbap": {"name": "소고기 국밥", "needs": {"beef": 1, "rice": 1}, "dc": 20, "makes": 2, "sat": 60,
               "names": {5: "첫 숟가락에 멎는 국밥", 4: "새벽 장터 국밥", 3: "뜨끈한 국밥", 2: "싱거운 국밥", 1: "뼈만 남은 국물"}},
    "springNoodle": {"name": "봄나물 비빔국수", "needs": {"noodles": 1, "greens": 1}, "dc": 16, "makes": 2, "sat": 40,
                     "names": {5: "탑 위의 봄 국수", 4: "새콤한 달래국수", 3: "봄나물 국수", 2: "불어 터진 국수", 1: "풀 맛 나는 덩어리"}},
}
TASTE = {5: "천상의 맛", 4: "아주 맛있음", 3: "맛있음", 2: "먹을만함", 1: "맛없음"}
for _rid, _rc in recipes.items():
    _names = _rc.pop("names")
    for _t in range(1, 6):
        items[f"{_rid}_{_t}"] = {"name": _names[_t], "desc": f"직접 만든 {_rc['name']}. 맛: {TASTE[_t]}.",
                                 "food": {"tier": _t, "sat": _rc["sat"] + (_t - 3) * 5}, "icon": _rid, "gift": True}

# ------------------------------------------------------------ 헌터 앱 상점
SHOP_WEEK = 9  # 한 주에 들어오는 "week" 물건 수
shop = [
    {"item": "potion1", "price": 15}, {"item": "potion", "price": 150}, {"item": "potion3", "price": 1500}, {"item": "potion4", "price": 80000},
    {"item": "mp1", "price": 15}, {"item": "mpPotion", "price": 120}, {"item": "mp3", "price": 1200}, {"item": "mp4", "price": 60000},
    {"item": "onigiri", "price": 1}, {"item": "coffee", "price": 1}, {"item": "cupRamen", "price": 1}, {"item": "energyBar", "price": 2}, {"item": "ration", "price": 2},
    {"item": "eelBox", "price": 900, "week": True}, {"item": "sandwich", "price": 1}, {"item": "beer", "price": 1},
    {"item": "rice", "price": 2}, {"item": "egg", "price": 1}, {"item": "beef", "price": 6}, {"item": "pork", "price": 3}, {"item": "tofu", "price": 1},
    {"item": "greens", "price": 1}, {"item": "noodles", "price": 1}, {"item": "kimchi", "price": 2}, {"item": "riftPepper", "price": 6000, "week": True},
    {"item": "photocard", "price": 1, "week": True}, {"item": "bouquet", "price": 6, "week": True}, {"item": "scarf", "price": 25, "week": True},
    {"item": "fountainPen", "price": 60, "week": True}, {"item": "mug", "price": 2, "week": True}, {"item": "candle", "price": 4, "week": True},
    {"item": "towerMini", "price": 5, "week": True}, {"item": "stomachMed", "price": 1, "week": True}, {"item": "handWarmer", "price": 2, "week": True},
    {"item": "gibo", "price": 12, "week": True}, {"item": "dripBag", "price": 3, "week": True}, {"item": "blackTea", "price": 7, "week": True},
    {"item": "wine", "price": 900, "week": True}, {"item": "cake", "price": 5, "week": True},
]
