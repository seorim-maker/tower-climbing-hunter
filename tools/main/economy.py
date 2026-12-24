"""본 게임 장비·재료·오벨리스크 프라자·흑철방·에이펙스 옥션·드랍·주변 살피기. common.py가 불러 쓴다.
돈 단위: 1 G = 1만 원 (A급 게이트 수당이 3만 G 안팎)."""

EQUIP_GRADES = {1: "일반", 2: "고급", 3: "희귀", 4: "영웅", 5: "전설"}


def eq(name, slot, grade, desc, icon, **fx):
    """fx: hit 명중, dmg 피해 배율(+0.1 = 10%), range 사거리, move 이동, defense 방어, mdef 정신 방어, hp·mp 최대치, check 이야기 판정"""
    return {"name": name, "desc": desc, "icon": icon, "equip": {"slot": slot, "grade": grade, "fx": fx}}


equipment = {
    # 무기
    "knife1": eq("관리국 다용도 나이프", "weapon", 1, "헌터 자격시험 합격 때 받는 나이프. 택배 상자를 뜯는 데 제일 많이 쓴다.", "knife", hit=1),
    "tickleDagger": eq("간지럼 단검", "weapon", 1, "거꾸로 벼려진 실패작. 베이면 아프지 않고 몹시 간지럽다. 이상하게 정이 간다.", "tickle", hit=1, mdef=1),
    "baton2": eq("강화 합금 장검", "weapon", 2, "이상재난대응본부 납품용. 가볍고, 이가 잘 나가지 않는다.", "longsword", hit=2, dmg=0.05),
    "focus2": eq("마력 제어 장갑", "weapon", 2, "서울산 제어 칩이 손목에 들어 있다. 손끝으로 마력을 모으기 쉽다.", "glove", hit=1, mp=2),
    "riftDagger3": eq("마석강 단검", "weapon", 3, "B급 게이트에서 캔 금속을 마석과 함께 벼렸다. 마력이 칼날을 타고 흐른다.", "dagger", hit=3, dmg=0.1),
    "conductor3": eq("공명 지휘봉", "weapon", 3, "끝에 마석이 박힌 짧은 지휘봉. 휘두르는 쪽으로 이능력이 멀리 뻗는다.", "wand", hit=2, range=1),
    "ironBaton4": eq("흑철 장검 「묵묵」", "weapon", 4, "고철민이 벼린 검은 장검. 장식이 하나도 없다. 부딪쳐도 소리가 나지 않는다.", "blackSword", hit=4, dmg=0.2),
    "threadGlove4": eq("무형실 장갑", "weapon", 4, "상하이 마력 비단실로 짠 얇은 장갑. 낀 줄도 모르게 손에 붙는다.", "glove", hit=3, mdef=3, range=1),
    "firstIron5": eq("명장 작 「첫쇠」", "weapon", 5, "개탑 첫해, 고철민이 마석강이라는 걸 처음 만져 보고 벼린 칼. 본인은 부끄러운 물건이라고 한다.", "dawn", hit=6, dmg=0.35, range=1, move=1),
    # 방어구
    "vest1": eq("관리국 방검 조끼", "armor", 1, "보급품. 칼은 막는데 몬스터 이빨은 장담 못 한다.", "vest", defense=1, hp=5),
    "coat2": eq("전술 코트", "armor", 2, "방탄 섬유를 넣은 코트. 오벨리스크 32층 스테디셀러.", "coat", defense=2, hp=10),
    "suit2": eq("방호 정장", "armor", 2, "겉은 정장, 안감은 방검 섬유. 만찬장과 게이트를 같은 옷으로 갈 수 있다.", "suit", defense=2, mdef=1, hp=8),
    "boots2": eq("게이트 지형용 전투화", "armor", 2, "모래, 이끼, 물웅덩이, 거꾸로 선 계단. 어디서도 미끄러지지 않는 밑창.", "boots", defense=1, move=1),
    "riftLeather3": eq("몬스터 가죽 갑옷", "armor", 3, "C급 게이트 몬스터의 가죽을 겹겹이 무두질했다. 장비관리센터 인증 각인.", "leather", defense=3, hp=20),
    "coldPlate4": eq("모스크바 합금 흉갑", "armor", 4, "극한 합금으로 짠 흉갑. 여름에도 서리가 앉는다. 수입 허가를 받는 데 넉 달이 걸린다.", "plate", defense=4, mdef=4, hp=35),
    "greyVeil5": eq("흐린 날의 망토", "armor", 5, "에이펙스 옥션 지하 금고에서 나온 회색 망토. 걸치면 시선이 미끄러진다. 출처는 비공개.", "veil", defense=5, mdef=7, hp=60),
    # 장신구
    "coin1": eq("구멍 뚫린 동전", "acc", 1, "헌터들 사이에 미신이 많다. 이건 그중 제일 싼 미신이다.", "coin", check=1),
    "earpiece2": eq("집중 이어피스", "acc", 2, "잡음을 걸러 주는 게이트용 통신기. 정신 공격에 조금 덜 흔들린다.", "earpiece", mdef=2, mp=2),
    "anklet3": eq("질풍 발찌", "acc", 3, "바람결 마석을 꿴 발찌. 발이 가벼워진다.", "anklet", move=1, defense=1),
    "charm3": eq("마석 부적", "acc", 3, "마석에 이름을 새긴 부적. 판정이 한 끗 좋아진다.", "charm", check=2, hit=1),
    "smithRing4": eq("고철민의 연습 반지", "acc", 4, "연습 삼아 만들었다는 반지. 연습이 이 정도다.", "ring", hit=2, defense=2, check=2),
    "towerEye5": eq("탑의 눈 목걸이", "acc", 5, "감긴 눈 모양의 펜던트. 걸면 다음에 올 것이 아주 조금 먼저 보인다.", "eye", check=3, hit=3, mdef=4),
}

materials = {
    "riftSteel": {"name": "마석강 주괴", "desc": "게이트 금속을 마석과 녹여 부은 주괴. 대장간 의뢰의 기본 재료.", "material": True, "icon": "ingot"},
    "emberScale": {"name": "잿불 비늘", "desc": "불 속성 몬스터의 비늘. 떨어진 지 한참 됐는데 아직 미지근하다.", "material": True, "icon": "witnessShard"},
    "frostOre": {"name": "냉각 마석 원석", "desc": "모스크바에서 들어오는 흰 광석. 쥐면 손바닥에 서리가 앉는다.", "material": True, "icon": "rainSeal"},
    "manaSilk": {"name": "마력 비단실", "desc": "상하이 공방에서 뽑은 실. 눈으로는 잘 안 보이고 손으로는 만져진다.", "material": True, "icon": "silk"},
    "starCore": {"name": "별핵", "desc": "고등급 게이트 보스의 심장에서 나오는 최상급 마석. 경매에 나오면 뉴스가 된다.", "material": True, "icon": "core"},
}

divine_foods = {
    "towerHoney": {"name": "탑꿀 한 숟갈", "desc": "탑 상층 꽃에서만 모이는 꿀. 혀에 닿으면 하루가 다시 시작된다.", "food": {"tier": 5, "sat": 30}, "icon": "honey"},
}

shop_equipment = [
    {"item": "knife1", "price": 200, "week": True}, {"item": "vest1", "price": 400, "week": True}, {"item": "coin1", "price": 150, "week": True},
    {"item": "baton2", "price": 3200, "week": True}, {"item": "coat2", "price": 4000, "week": True}, {"item": "earpiece2", "price": 3000, "week": True},
]

# ------------------------------------------------------------ 오벨리스크 프라자 (한강뷰 100층)
dept = {
    "name": "헌터 전용 백화점 「오벨리스크 프라자」",
    "desc": "한강이 내려다보이는 백 층짜리 타워. 1~50층은 누구나, 51~90층은 A·B급 헌터만, 91층부터는 S급과 VIP만 들어간다. 엘리베이터가 헌터 카드를 먼저 읽는다.",
    "floors": [
        {"floor": 1, "name": "지하~50층 · 일반관", "min": "E", "desc": "장비 체험장, 식품관, 선물 코너. 주말이면 헌터보다 구경 온 사람이 더 많다.",
         "goods": [{"item": "potion1", "price": 14}, {"item": "cake", "price": 5}, {"item": "bouquet", "price": 7}, {"item": "perfume", "price": 35}, {"item": "scarf", "price": 24},
                   {"item": "coat2", "price": 4100}, {"item": "suit2", "price": 5200}, {"item": "towerMini", "price": 5}, {"item": "eelBox", "price": 850}]},
        {"floor": 51, "name": "51~90층 · 고등급 부티크", "min": "B", "desc": "A·B급 전용 매장과 훈련장. 점원이 물건보다 사람의 걸음걸이를 먼저 본다.",
         "goods": [{"item": "focus2", "price": 3600}, {"item": "boots2", "price": 3800}, {"item": "conductor3", "price": 48000}, {"item": "riftLeather3", "price": 52000},
                   {"item": "anklet3", "price": 33000}, {"item": "charm3", "price": 38000}, {"item": "potion3", "price": 1550}, {"item": "mp3", "price": 1150}, {"item": "whetstone", "price": 40}]},
        {"floor": 91, "name": "91~100층 · VIP 라운지", "min": "S", "desc": "S급과 최상위 고객만 들어간다. 98층 디저트 살롱의 점장은 VIP 컨시어지 세라피나 조. 메뉴판에 값이 안 적혀 있다.",
         "goods": [{"item": "macaron", "price": 12}, {"item": "strawMille", "price": 18}, {"item": "chocoTart", "price": 9}, {"item": "potion4", "price": 79000}, {"item": "mp4", "price": 59000},
                   {"item": "coldPlate4", "price": 180000}, {"item": "wine", "price": 1200}, {"item": "blackTea", "price": 9}]},
    ],
}

# ------------------------------------------------------------ 흑철방 (종로 철과 마석의 골목)
smith = {
    "name": "종로 「흑철방」",
    "desc": "신식 장비센터 뒤편, 용광로 열기가 골목까지 새는 장인 거리의 맨 안쪽. 간판 대신 검은 쇳덩이 하나가 걸려 있다. 줄을 서도 못 사는 곳으로 유명하다.",
    "goods": [{"item": "riftDagger3", "price": 41000}, {"item": "conductor3", "price": 45000}, {"item": "riftLeather3", "price": 49000},
              {"item": "anklet3", "price": 31000}, {"item": "baton2", "price": 3000}, {"item": "boots2", "price": 3500}, {"item": "whetstone", "price": 30}],
    "smiths": {
        "oh": {"name": "흑철방 막내", "title": "견습 2년 차", "desc": "고철민 밑에서 풀무를 맡는 스물두 살. 웬만한 주문은 이 사람이 받는다. 손보다 말이 먼저 나온다.",
               "took": "막내가 재료를 받아 저울에 올린다. ‘날짜 맞춰 오세요! 하루 늦으면 사장님이 두 분 다 혼내요. 저랑 손님이랑요.’",
               "handed": "막내가 천으로 싼 물건을 두 손으로 내민다. 안쪽에서 망치 소리가 잠깐 멎는다. 고철민이 듣고 있다.",
               "orders": [
                   {"item": "ironBaton4", "needs": {"emberScale": 1, "riftSteel": 1}, "fee": 30000, "days": 2},
                   {"item": "threadGlove4", "needs": {"manaSilk": 1, "riftSteel": 1}, "fee": 35000, "days": 3},
                   {"item": "coldPlate4", "needs": {"frostOre": 1, "riftSteel": 2}, "fee": 45000, "days": 3},
               ]},
        "yoon": {"name": "고철민", "title": "흑철방 주인 · 종로 명장", "desc": "쉰넷. 팔뚝에 화상 자국, 말수가 적고 빗자루를 잘 휘두른다. 물건을 팔 때보다 안 팔 때가 더 많다.",
                 "picky": True, "off": {"if": {"flag": "ev3_done"}, "pct": 20},
                 "took": "고철민이 재료를 손바닥에 올려 무게를 잰다. 한참. “…날짜 맞춰 와.”",
                 "handed": "고철민이 천으로 싼 것을 작업대에 올린다. “쓰다 부러지면 가져와. 버리지 말고.”",
                 "orders": [
                     {"item": "firstIron5", "needs": {"riftSteel": 2, "emberScale": 1, "starCore": 1}, "fee": 200000, "days": 5},
                     {"item": "smithRing4", "needs": {"riftSteel": 1}, "fee": 60000, "days": 2},
                     {"item": "towerEye5", "needs": {"frostOre": 1, "starCore": 1}, "fee": 250000, "days": 6},
                 ],
                 "trust": {"char": "taeha",
                           "fav": "“관리국 놈 왔냐. 이번엔 또 뭘 부숴 먹었어.” 고철민이 의자 하나를 발로 밀어 준다.",
                           "refuse": "“안 팔아.” 고철민이 돌아본다. 손, 어깨, 발. 다시 손. “댁은 무기가 필요한 사람이 아니야. 딴 데 가 봐.”",
                           "withFav": "고철민이 강태하를 한 번, 그 옆을 한 번 본다. “…저놈이 데려왔으니 듣기는 한다. 듣기만.”",
                           "gift": "고철민이 뚜껑을 열고 냄새부터 맡는다. 의자를 하나 끌어온다. “…앉아. 식기 전에 먹고 얘기해.”",
                           "hint": "고철민은 아무 주문이나 받지 않는다. 그가 아는 사람과 함께 가거나, 손으로 만든 따뜻한 음식을 들고 가면 이야기는 들어 준다.",
                           "gifts": ["gukbap_", "kimchiStew_", "doenjang_", "springNoodle_"]}},
    },
}

# ------------------------------------------------------------ 에이펙스 옥션 (금요일 밤)
auction = {
    "name": "청담 「에이펙스 옥션」",
    "desc": "각국 길드와 기업이 모이는 합법 경매장. 매주 금요일 밤 특별 경매가 열린다. 지하에는 초대받은 사람만 내려가는 층이 하나 더 있다. 망치는 총괄 경매사 황금주가 쥔다.",
    "every": 7,
    "wd": [4],  # 금 (0=월)
    "tickMs": 1100,
    "rivals": [
        {"name": "뉴욕에서 온 대리인 (12번)", "deep": True, "eager": 0.6},
        {"name": "태산 길드 구매팀 (8번)", "eager": 0.4},
        {"name": "상하이 무역상 (31번)", "deep": True, "eager": 0.5},
        {"name": "얼굴을 안 보이는 전화 입찰 (77번)", "eager": 0.3},
    ],
    "lots": [
        {"item": "starCore", "base": 120000, "lore": "지난달 태평양 게이트에서 나온 별핵. 이번 분기 국내에 풀리는 유일한 물량이다."},
        {"item": "towerEye5", "base": 400000, "lore": "뉴욕 탑 60층대에서 나온 목걸이. 전 주인의 이름은 묻지 말아 달라는 조건이 붙어 있다."},
        {"item": "manaSilk", "base": 9000, "lore": "상하이 공방의 마력 비단실. 지난주부터 통관이 까다로워져 물량이 줄었다."},
        {"item": "frostOre", "base": 11000, "lore": "모스크바산 냉각 마석. 원산지 증명서가 다섯 장이다."},
        {"item": "towerHoney", "base": 15000, "lore": "탑 상층에서 채집한 꿀. 한 숟갈 분량. 병이 꿀보다 비싸 보인다."},
        {"item": "firstIron5", "base": 900000, "lore": "종로 명장 고철민이 개탑 첫해에 벼린 칼. 본인은 이 출품을 모른다. 알면 달려올 것이다."},
        {"item": "potion4", "base": 70000, "lore": "시드니 한정 생산 「딥블루」. 싸게 시작하지만 싸게 끝난 적은 없다."},
    ],
}

drops = {
    "gateB": {"chance": 0.7, "pool": [["riftSteel", 4], ["emberScale", 2], ["potion3", 3], ["focus2", 2], ["boots2", 2]]},
    "gateA": {"chance": 0.8, "pool": [["riftLeather3", 3], ["riftDagger3", 3], ["anklet3", 2], ["riftSteel", 3], ["frostOre", 2], ["manaSilk", 2], ["emberScale", 2]]},
    "floor65": {"chance": 1.0, "pool": [["charm3", 3], ["starCore", 1], ["towerHoney", 3], ["conductor3", 2], ["manaSilk", 2]]},
}

# ------------------------------------------------------------ 주변 살피기 (하루 한 번)
luck = {
    "dc": 18,
    "city": {
        "crit": {"lines": ["보도블록 틈에서 보랏빛이 반짝인다. 마석강 조각이다. 게이트가 닫힌 자리에 가끔 이런 것이 남는다."], "item": ["riftSteel"]},
        "success": [
            {"lines": ["자판기 반환구에 동전이 가득하다. 앞사람이 거스름돈을 안 챙겼다. 주인은 이미 안 보인다."], "gold": 2},
            {"lines": ["벤치 위에 포토카드 한 장. ‘중복입니다 가져가세요’라는 쪽지가 붙어 있다."], "item": ["photocard"]},
            {"lines": ["편의점 계산대에서 백 번째 손님이라며 삼각김밥을 하나 더 준다. 구십구 번째 손님이 뒤돌아본다."], "item": ["onigiri"]},
            {"lines": ["20주년 홍보 부스에서 회복제 견본을 나눠 준다. 상하이산이다. 홍보 문구는 ‘국산 못지않은’."], "item": ["potion1"]},
            {"lines": ["노점 할머니가 팔다 남은 붕어빵 봉지를 접어 내민다. 오늘은 일찍 들어간다고 한다."], "item": ["bungeo"]},
            {"lines": ["골목 화단 옆에 버찌 사탕 하나가 떨어져 있다. 포장은 멀쩡하다."], "item": ["candy"]},
        ],
        "fail": {"lines": ["두리번거린다. 비둘기도 같이 두리번거린다. 아무것도 없다."]},
        "critFail": {"lines": ["뭔가를 밟았다. 껌이다. 신발을 닦는 사이 버스 두 대가 지나간다."], "food": -5},
    },
    "tower": {
        "crit": {"lines": ["무대 장치 틈에서 꿀처럼 진한 빛이 배어 나온다. 탑꿀이다. 손가락 끝에 한 숟갈이 맺힌다."], "item": ["towerHoney"]},
        "success": [
            {"lines": ["소품 상자 바닥에 금속 조각이 깔려 있다. 하나는 진짜 마석강이다."], "item": ["riftSteel"]},
            {"lines": ["누군가 두고 간 보급 가방. 회복제 하나가 남아 있다. 몇 년 전 유효기간이다. 이틀 남았다."], "item": ["potion"]},
            {"lines": ["골목 모퉁이 우편함에서 마력 앰플 하나가 나온다. 받는 사람 칸이 비어 있다."], "item": ["mpPotion"]},
        ],
        "fail": {"lines": ["둘러본다. 벽돌은 그림이고, 창문은 스티커다."]},
        "critFail": {"lines": ["손을 넣은 상자가 저절로 닫힌다. 간신히 뺐다. 손등이 쓸렸다."], "hp": -4},
    },
}
