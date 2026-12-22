"""장비·재료·천상의 맛·백화점·대장간·경매·드랍·행운 줍기 데이터. common.py가 불러 쓴다.
돈 단위: 1 G = 1만 원. 고등급 헌터 수입 기준 (A급 게이트 공략 수당 3만 G, 탑 한 층 공략 수당 10만~30만 G).
세계관: 게이트 부산물(마석·몬스터 소재)은 헌터 장비관리센터에서 가공된다."""

# ---------- 장비 ----------
# slot: weapon(1) / acc(3) / armor(2). grade 1 일반 · 2 고급 · 3 희귀 · 4 영웅 · 5 전설
# fx: hit 명중, dmg 피해 배율(+0.1 = 10%), range 사거리, move 이동, def 방어, mdef 정신 방어, hp 최대 체력, mp 최대 MP, check 이야기 판정 보정
EQUIP_GRADES = {1: "일반", 2: "고급", 3: "희귀", 4: "영웅", 5: "전설"}


def eq(name, slot, grade, desc, icon, **fx):
    return {"name": name, "desc": desc, "icon": icon, "equip": {"slot": slot, "grade": grade, "fx": fx}}


equipment = {
    # 무기
    "knife1": eq("관리국 보급 전술 나이프", "weapon", 1, "헌터 자격시험 합격 때 받는 나이프. E급 게이트라면 이걸로 충분하다.", "knife", hit=1),
    "baton2": eq("카본 강화 진압봉", "weapon", 2, "이상재난대응본부 납품용. 가볍고 단단하다.", "baton", hit=2, dmg=0.05),
    "focus2": eq("마력 제어 장갑", "weapon", 2, "손끝으로 마력을 모아 주는 장갑. 장비관리센터의 스테디셀러. 과부하를 조금 늦춰 준다는 광고는 반쯤 믿는다.", "glove", hit=1, mp=2),
    "riftDagger3": eq("마석강 단검", "weapon", 3, "B급 게이트에서 캔 금속을 마석과 함께 벼린 단검. 마력이 칼날을 타고 흐른다.", "dagger", hit=3, dmg=0.1),
    "conductor3": eq("공명 지휘봉", "weapon", 3, "끝에 마석이 박힌 짧은 지휘봉. 휘두르는 방향으로 이능력이 멀리 뻗는다.", "wand", hit=2, range=1),
    "fangBlade4": eq("쇠뿔 송곳", "weapon", 4, "구로 「쇠뿔 공방」에서 벼린 송곳. 검은 쇠에 마석 가루를 먹였다. 찌르면 상대의 마력 흐름이 한 박자 엉킨다.", "fang", hit=4, dmg=0.2),
    "saltStaff4": eq("빙결 지팡이", "weapon", 4, "빙결늑대의 힘줄을 감은 지팡이. 짚을 때마다 끝에 서리가 앉는다. 정신을 흔드는 것들이 그 찬기를 싫어한다.", "staff", hit=3, mdef=3, range=1),
    "dawn5": eq("명장 작 「새벽」", "weapon", 5, "마종수가 현역 시절 마지막으로 벼린 칼. 칼날에 새벽빛이 고여 있다. 본인은 그 이야기를 꺼내면 화를 낸다.", "dawn", hit=6, dmg=0.35, range=1, move=1),
    # 방어구
    "vest1": eq("관리국 방검 조끼", "armor", 1, "보급품. 칼은 막는데 몬스터 이빨은 장담 못 한다.", "vest", defense=1, hp=5),
    "blackSuit2": eq("마나리아 블랙 라벨 정장", "armor", 2, "마나리아 강남 7층 정장형 방호구. 겉은 검은 정장, 안감은 방검 섬유. 피팅룸 거울 세 면이 다 맞다고 했다.", "suit", defense=2, mdef=1, hp=8),
    "desertCloak": eq("사막용 냉각 망토", "armor", 3, "마나리아 강남 6층 ‘사막 원정 기획전’. 모래색. 안감에 마석 냉각 섬유를 짜 넣어 낮의 열기와 밤의 냉기를 둘 다 막는다.", "cloak", defense=1, mdef=2, hp=12),
    "coat2": eq("헌터용 전술 코트", "armor", 2, "방탄 섬유를 넣은 코트. 마나리아 5층 스테디셀러.", "coat", defense=2, hp=10),
    "boots2": eq("게이트 지형용 전투화", "armor", 2, "모래, 이끼, 물웅덩이, 거꾸로 선 계단. 어디서도 미끄러지지 않는 밑창.", "boots", defense=1, move=1),
    "riftLeather3": eq("몬스터 가죽 갑옷", "armor", 3, "C급 게이트 몬스터의 가죽을 겹겹이 무두질했다. 장비관리센터 인증 각인.", "leather", defense=3, hp=20),
    "saltPlate4": eq("설철 흉갑", "armor", 4, "한강변 고등급 게이트의 설철로 짠 흉갑. 차갑고 단단하다. 정신을 갉는 것들이 표면에서 미끄러진다.", "plate", defense=4, mdef=4, hp=35),
    "sleepVeil5": eq("판도라의 망토", "armor", 5, "판도라 옥션 금고에서 나온 검은 망토. 출처는 비공개. 걸치면 시선이 미끄러진다.", "veil", defense=5, mdef=7, hp=60),
    # 장신구
    "coin1": eq("행운의 동전", "acc", 1, "구멍 뚫린 옛날 동전. 헌터들 사이에 미신이 많다.", "coin", check=1),
    "earpiece2": eq("집중 이어피스", "acc", 2, "잡음을 걸러 주는 게이트용 통신기. 정신 공격에 조금 덜 흔들린다.", "earpiece", mdef=2, mp=2),
    "anklet3": eq("질풍 발찌", "acc", 3, "바람결 마석을 꿴 발찌. 발이 가벼워진다.", "anklet", move=1, defense=1),
    "charm3": eq("마석 부적", "acc", 3, "마석에 이름을 새긴 부적. 판정이 한 끗 좋아진다.", "charm", check=2, hit=1),
    "smithRing4": eq("명장의 반지", "acc", 4, "마종수가 연습 삼아 만들었다는 반지. 연습이 이 정도다.", "ring", hit=2, defense=2, check=2),
    "towerEye5": eq("탑의 눈 목걸이", "acc", 5, "감긴 눈 모양의 펜던트. 걸면 탑이 무엇을 할지 아주 조금 먼저 보인다.", "eye", check=3, hit=3, mdef=4),
}

# 장비 재료 (대장간 의뢰용)
materials = {
    "riftSteel": {"name": "마석강 주괴", "desc": "B급 이상 게이트에서 캔 금속을 마석과 녹여 부은 주괴. 대장간 의뢰의 기본 재료.", "material": True, "icon": "ingot"},
    "witnessShard": {"name": "적염 군주의 비늘", "desc": "변이 마물의 붉은 비늘. 아직 미지근하다. 대장간에서 좋은 재료로 친다.", "material": True, "icon": "fang"},
    "rainSeal": {"name": "설철(雪鐵) 광석", "desc": "한강변 고등급 게이트에서 나오는 흰 광석. 손에 쥐면 손바닥에 서리가 앉는다.", "material": True, "icon": "ingot"},
    "curtainVelvet": {"name": "빙결늑대 힘줄", "desc": "빙결늑대의 다리 힘줄. 마른 뒤에도 차갑다. 칼자루 감개나 활시위로 쓴다.", "material": True, "icon": "silk"},
    "starCore": {"name": "별핵", "desc": "S급 게이트 보스의 심장에서 나오는 최상급 마석. 경매에 나오면 뉴스가 된다.", "material": True, "icon": "core"},
}

# 천상의 맛: 드랍·대성공 요리·경매로만
divine_foods = {
    "towerHoney": {"name": "탑꿀 한 숟갈", "desc": "탑 상층 꽃에서만 모이는 꿀. 혀에 닿으면 하루가 다시 시작된다.", "food": {"tier": 5, "sat": 30}, "icon": "honey"},
    "glacierSalmon": {"name": "북부연합 빙하 연어", "desc": "북극해 빙하 아래 게이트에서 잡은 연어. 살이 투명할 만큼 맑다. 러시아에서 상자째 들어온다.", "ingredient": True, "rare": True, "icon": "salmon"},
    "starTartare": {"name": "별소 육회", "desc": "A급 게이트 초원의 별소를 그날 잡아 그날 낸 육회. 먹는 동안 별이 보인다.", "food": {"tier": 5, "sat": 50}, "icon": "pork"},
}

# ---------- 가격 (특별한 물건만 크게 올린다) ----------
# 평범한 물건(컵라면, 곰 인형 등)은 그대로. 게이트·탑에서 난 것, 귀한 것만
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
    "name": "테헤란로 「마나리아 강남」",
    "desc": "헌터 전용 백화점. 회전문에서 헌터 자격증을 찍어야 들어간다. 1~3층 홍보관·카페, 4~6층 B·C급 장비관, 7~9층 A·S급 전용관. 총지배인 하연우.",
    "floors": [
        {"floor": 1, "name": "1~3층 · 홍보관·식재료·카페", "min": "E", "desc": "길드 홍보관, 고급 식재료관, 선물 코너. 3층 카페에서는 신인 헌터들이 스카우트를 기다린다.",
         "goods": [{"item": "beef", "price": 6}, {"item": "riftPepper", "price": 8500}, {"item": "bouquet", "price": 8}, {"item": "cake", "price": 5}, {"item": "perfume", "price": 35}, {"item": "scarf", "price": 25}]},
        {"floor": 4, "name": "4~6층 · B·C급 장비관", "min": "B", "desc": "전술 코트, 이능력 제어 장갑, 고등급 회복제. 5층에서는 대기업 길드 헌터들이 신인을 깔본다.",
         "goods": [{"item": "coat2", "price": 4200}, {"item": "focus2", "price": 3600}, {"item": "riftLeather3", "price": 52000}, {"item": "anklet3", "price": 33000}, {"item": "potion3", "price": 1600}, {"item": "mp3", "price": 1300}, {"item": "desertCloak", "price": 28000}]},
        {"floor": 7, "name": "7~9층 · A·S급 전용관", "min": "A", "desc": "A·S급 전용. 무광 신소재, 정장형 방호구, 최상급 회복제. 9층 라운지는 블랙 카드 고객 전용. 직원이 이름을 먼저 부른다.",
         "goods": [{"item": "blackSuit2", "price": 9000}, {"item": "charm3", "price": 38000}, {"item": "conductor3", "price": 48000}, {"item": "starBeef", "price": 62000}, {"item": "riftNecklace", "price": 30000}, {"item": "potion4", "price": 82000}, {"item": "mp4", "price": 62000}]},
    ],
}

# ---------- 대장간 ----------
smith = {
    "name": "구로 「쇠뿔 공방」",
    "desc": "구로 외곽 공장지대 골목 안쪽. 함석 문에 쇠뿔 모양 손잡이. 헌터 장비관리센터 공인 특급 대장간. 전직 B급 강화계 장인 마종수의 공방. 냉차는 공짜.",
    "goods": [{"item": "riftDagger3", "price": 42000}, {"item": "conductor3", "price": 46000}, {"item": "riftLeather3", "price": 50000},
              {"item": "anklet3", "price": 31000}, {"item": "baton2", "price": 3300}, {"item": "boots2", "price": 3600}],
    "smiths": {
        "oh": {"name": "공방 막내", "title": "쇠뿔 공방 · C급 강화계 견습", "desc": "마종수 밑에서 3년째 망치를 드는 이십 대. 손이 빠르고 말이 많다. 웬만한 주문은 이 사람이 받는다.",
               "took": "막내가 재료를 받아 작업대에 올린다. ‘날짜 되면 오세요! 사장님이 마무리 보시니까 하루도 안 늦어요.’",
               "handed": "막내가 물건을 두 손으로 내민다. 뒤에서 마종수가 고개를 한 번 끄덕인다.",
               "orders": [
                   {"item": "fangBlade4", "needs": {"witnessShard": 1, "riftSteel": 1}, "fee": 30000, "days": 2},
                   {"item": "saltStaff4", "needs": {"curtainVelvet": 1, "riftSteel": 1}, "fee": 35000, "days": 3},
                   {"item": "saltPlate4", "needs": {"rainSeal": 1, "riftSteel": 2}, "fee": 45000, "days": 3},
               ]},
        "yoon": {"name": "마종수", "title": "장인 · 전직 B급 강화계, 헌터 장비관리센터 공인 특급", "desc": "그을음 묻은 가죽 앞치마, 팔뚝의 마력 화상 흉터, 텁수룩한 수염. 관리국을 욕한다. 쇠가 내는 소리로 사람을 읽는다. 마음에 안 드는 손님은 받지 않는다.",
                 "picky": True,
                 "took": "마종수가 재료를 손바닥에 올려 무게를 잰다. 한참. ‘…날짜 맞춰 와.’",
                 "handed": "마종수가 천으로 싼 것을 내민다. 풀어 보기 전에 한마디 한다. ‘함부로 쓰지 마.’",
                 "orders": [
                     {"item": "dawn5", "needs": {"riftSteel": 2, "rainSeal": 1, "starCore": 1}, "fee": 200000, "days": 5},
                     {"item": "smithRing4", "needs": {"riftSteel": 1}, "fee": 60000, "days": 2},
                     {"item": "sleepVeil5", "needs": {"curtainVelvet": 2, "starCore": 1}, "fee": 300000, "days": 7},
                     {"item": "towerEye5", "needs": {"rainSeal": 1, "starCore": 1}, "fee": 250000, "days": 6},
                 ],
                 "trust": {"char": "minseok",
                           "fav": "“관리국 놈 왔냐. 그래도 너는 쇠 소리를 듣는 놈이지. …됐어, 말해 봐.”",
                           "refuse": "“S급이면 다야? 쇠는 등급을 몰라.” 마종수가 화덕으로 돌아선다. 망치도 들지 않는다.",
                           "withFav": "“…차가 놈이 데려왔으니 봐준다. 이번만이다.”",
                           "gift": "마종수가 통 뚜껑을 열고 냄새를 맡는다. 한참. “…손으로 끓인 거구먼. 앉아. 들어나 보자.”",
                           "hint": "마종수는 아무 의뢰나 받지 않는다. 그가 아는 사람과 함께 오거나, 손으로 직접 만든 음식을 들고 오면 마음이 바뀔지도.",
                           "gifts": ["gukbap_", "kimchiStew_", "doenjang_", "wolfSoup_", "lizardSkewer_", "lotusHotpot_", "jeyuk_"]}},
    },
}

# ---------- 경매 ----------
# 매주 금·토 자정. 상점·백화점에서 팔지 않는 최상급 장비·재료·천상의 맛. 실시간으로 값이 오른다. 가면 필수
auction = {
    "name": "이태원 지하 「판도라 옥션」",
    "desc": "이태원 폐지하철역 아래. 가면 필수, 실명 금지, 무력 금지. 샹들리에 아래 가면 쓴 손님들. 희귀 마석, 고대 유물, 탑 문서, 출처 없는 물건이 오른다. 수석 경매사 진도겸이 판을 이끈다.",
    "every": 7,
    "wd": [4, 5],  # 금·토 (0=월)
    "tickMs": 1100,
    "rivals": [
        {"name": "금빛 사자 가면 (12번)", "deep": True, "eager": 0.6},
        {"name": "장비관리센터 구매팀 (4번)", "eager": 0.4},
        {"name": "붉은 학 가면 (31번)", "deep": True, "eager": 0.5},
        {"name": "은빛 나비 가면 (8번)", "eager": 0.3},
    ],
    "lots": [
        {"item": "starCore", "base": 120000, "lore": "지난달 인도네시아 S급 게이트에서 나온 별핵. 이번 분기 국내에 풀리는 유일한 물량."},
        {"item": "towerEye5", "base": 400000, "lore": "뉴욕 77층 공략 중 실종된 랭커의 유품이라는 소문. 출처는 비공개."},
        {"item": "curtainVelvet", "base": 9000, "lore": "러시아에서 들여온 빙결늑대 힘줄. 국내에 도는 물량이 거의 없다."},
        {"item": "towerHoney", "base": 15000, "lore": "뉴욕 탑 70층대에서 채집된 꿀. 한 숟갈 분량. 천상의 맛."},
        {"item": "dawn5", "base": 900000, "lore": "마종수가 현역 시절 벼린 칼. 주인이 은퇴하며 내놓았다. 마종수는 이 출품을 모른다."},
        {"item": "starTartare", "base": 12000, "lore": "오늘 아침 도축된 별소. 경매 직후 바로 조리해 준다. 천상의 맛."},
        {"item": "potion4", "base": 70000, "lore": "장비관리센터 한정 생산분 「백야」. 정가보다 싸게 시작하지만, 싸게 끝난 적은 없다."},
    ],
}

# ---------- 드랍 ----------
# 고등급 게이트·탑 층을 클리어하면 가끔 장비·재료가 떨어진다
drops = {
    "gateA": {"chance": 0.6, "pool": [["riftLeather3", 3], ["riftDagger3", 3], ["anklet3", 2], ["riftSteel", 4], ["rainSeal", 2], ["curtainVelvet", 1], ["potion3", 3]]},
    # S급 게이트: 보스 심장에서 별핵이 나올 수 있다
    "gateS": {"chance": 1.0, "pool": [["starCore", 3], ["riftSteel", 3], ["rainSeal", 2], ["potion4", 1]]},
    "gateSeongbuk": {"chance": 1.0, "pool": [["witnessShard", 5], ["riftSteel", 3], ["charm3", 2], ["potion3", 2]]},
    "floor74": {"chance": 1.0, "pool": [["curtainVelvet", 4], ["sleepVeil5", 1], ["towerEye5", 1], ["smithRing4", 2], ["towerHoney", 2]]},
    "gateCongo": {"chance": 1.0, "pool": [["witnessShard", 4], ["riftSteel", 3], ["charm3", 2], ["potion3", 2], ["redShell", 3]]},
}

# ---------- 행운: 주변 살피기 ----------
# 하루에 한 번. 행운 판정. 탑 안에서는 탑 재료를 줍는다
luck = {
    "dc": 18,
    "city": {
        "crit": {"lines": ["보도블록 틈에 보랏빛이 반짝인다. 마석 조각이다. 게이트가 닫힌 자리에 가끔 남는다고 들었다. 이 정도면 마나리아 7층에서 산다."], "item": ["riftSteel"]},
        "success": [
            {"lines": ["자판기 아래로 손을 넣어 본다. 동전 몇 개… 그리고 접힌 지폐. 헌터 앱에 충전한다."], "gold": 3},
            {"lines": ["벤치 위에 누가 두고 간 포토카드가 있다. 주인을 찾는 쪽지도 없다."], "item": ["photocard"]},
            {"lines": ["편의점 행사 경품 응모권을 줍는다. 긁어 보니 당첨. 삼각김밥 한 개."], "item": ["onigiri"]},
            {"lines": ["철쭉 화단 옆 벤치. 꽃잎 사이에 은방울이 달린 머리핀이 떨어져 있다."], "item": ["hairpin"]},
            {"lines": ["관리국 홍보 부스에서 나눠 주는 하급 회복제 샘플을 하나 받는다. ‘시험 삼아 써 보세요!’"], "item": ["potion1"]},
        ],
        "fail": {"lines": ["두리번거린다. 비둘기가 같이 두리번거린다. 아무것도 없다."]},
        "critFail": {"lines": ["뭔가를 밟았다. 껌이다. 신발을 닦다가 지나가던 사람과 부딪혀 커피를 뒤집어쓴다."], "food": -5},
    },
    "tower": {
        "crit": {"lines": ["바닥 틈에서 꿀처럼 진한 빛이 배어 나온다. 탑꿀이다. 손가락 끝에 한 숟갈이 맺힌다."], "item": ["towerHoney"]},
        "success": [
            {"lines": ["무너진 벽 틈에 금속이 박혀 있다. 비틀어 빼낸다. 마석강이다."], "item": ["riftSteel"]},
            {"lines": ["누군가 두고 간 보급 상자. 회복제 하나가 남아 있다."], "item": ["potion"]},
            {"lines": ["바닥에 굴러다니는 앰플 하나. 마력 앰플이다. 유통기한이 아직 남았다."], "item": ["mpPotion"]},
        ],
        "fail": {"lines": ["둘러봐도 탑의 바닥은 탑의 바닥일 뿐이다."]},
        "critFail": {"lines": ["손을 넣은 틈이 갑자기 좁아진다. 간신히 뺐다. 손등이 쓸렸다."], "hp": -4},
    },
}
