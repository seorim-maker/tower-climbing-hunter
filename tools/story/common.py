"""공통 데이터: 소지품, 음식, 상점, 요리법, 하루 고르기, 대련. data/common.json"""
from h import T, ch, dump

items = {
    # 회복
    "potion": {"name": "회복약", "desc": "관리국 보급 회복 앰플. 체력을 되돌린다.", "use": {"hp": 10}},
    "mpPotion": {"name": "마나 앰플", "desc": "파란 앰플. 이능력을 쓸 힘(MP)을 되돌린다.", "use": {"mp": 6}},
    # 파는 음식
    "candy": {"name": "딸기 사탕", "desc": "류시안의 주머니에 늘 있는 사탕. 배는 안 부르다.", "food": {"tier": 3, "sat": 5}},
    "onigiri": {"name": "삼각김밥", "desc": "편의점 참치마요. 실패가 없는 맛.", "food": {"tier": 3, "sat": 25}},
    "cupRamen": {"name": "컵라면", "desc": "뜨거운 물만 있으면 된다. 탑 안에서는 귀한 맛.", "food": {"tier": 3, "sat": 30}},
    "energyBar": {"name": "헌터용 영양바", "desc": "관리국 보급품. 영양은 완벽하고 맛은 모래 같다.", "food": {"tier": 2, "sat": 35}},
    "ration": {"name": "전투식량", "desc": "물을 부으면 비빔밥이 된다고 쓰여 있다. 된다고 쓰여만 있다.", "food": {"tier": 2, "sat": 55}},
    "sandwich": {"name": "수제 샌드위치", "desc": "연남동 샌드위치 가게. 계란이 두툼하다.", "food": {"tier": 4, "sat": 35}},
    "saltBread": {"name": "소금빵", "desc": "망원동에서 줄 서서 사는 소금빵. 버터 냄새가 미쳤다. 그래도 빵은 빵이다.", "food": {"tier": 4, "sat": 25}},
    # 아주 맛있음: 균열·탑 재료로 만든 음식. 일반 재료로는 나오지 않는다
    "goldEelBox": {"name": "균열산 황금장어 도시락", "desc": "B급 균열 안쪽 늪에서만 잡히는 황금장어. 한 마리가 차 한 대 값이다. 먹으면 피가 뜨거워진다.", "food": {"tier": 5, "sat": 60}, "icon": "campStew"},
    "starBeef": {"name": "심층 균열 별소 등심", "desc": "A급 균열의 초원에서 사는 별무늬 소. 전 세계 유통량 한 해 이백 킬로그램.", "food": {"tier": 5, "sat": 70}, "icon": "pork"},
    "mysteryCan": {"name": "라벨 없는 통조림", "desc": "균열 근처 노점에서 떨이로 판다. 흔들면 소리가 이상하다.", "food": {"tier": 1, "sat": 30}},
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
    "cake": {"name": "딸기 생크림 케이크", "desc": "연남동 케이크 가게. 3월 한정 딸기. 축하할 일이 없어도 산다.", "food": {"tier": 4, "sat": 40}, "gift": True},
    "macaron": {"name": "마카롱 세트", "desc": "여섯 개들이. 하나씩 색이 다르다.", "food": {"tier": 4, "sat": 20}, "gift": True},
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
                "names": {5: "인생 간장계란밥", 4: "고소한 간장계란밥", 3: "간장계란밥", 2: "짠 간장계란밥", 1: "새카만 계란밥"}},
    "kimchiStew": {"name": "김치찌개", "needs": {"kimchi": 1, "pork": 1, "tofu": 1}, "dc": 22, "makes": 2, "sat": 50,
                   "names": {5: "아버지 맛 김치찌개", 4: "얼큰한 김치찌개", 3: "김치찌개", 2: "맹탕 김치찌개", 1: "탄내 나는 김치찌개"}},
    "gukbap": {"name": "돼지국밥", "needs": {"pork": 1, "rice": 1}, "dc": 22, "makes": 2, "sat": 60,
               "names": {5: "하루식당 국밥 특", 4: "뽀얀 돼지국밥", 3: "돼지국밥", 2: "누린내 나는 국밥", 1: "회색 국물"}},
    "springNoodle": {"name": "냉이 잔치국수", "needs": {"noodles": 1, "greens": 1}, "dc": 28, "makes": 2, "sat": 40,
                     "names": {5: "봄이 오는 잔치국수", 4: "향긋한 잔치국수", 3: "잔치국수", 2: "불어 터진 국수", 1: "풀 맛 나는 덩어리"}},
    "campStew": {"name": "탑 안 꿀꿀이죽", "needs": {}, "dc": 22, "makes": 2, "sat": 45,
                 "names": {5: "기적의 꿀꿀이죽", 4: "먹을 만한 꿀꿀이죽", 3: "꿀꿀이죽", 2: "정체불명의 죽", 1: "쓰레기"}},
}
TASTE = {5: "아주 맛있음", 4: "맛있음", 3: "먹을만함", 2: "맛없음", 1: "쓰레기"}
for rid, rc in recipes.items():
    for t in range(1, 6):
        items[f"{rid}_{t}"] = {"name": rc["names"][t], "desc": f"직접 만든 {rc['name']}. 맛: {TASTE[t]}.", "food": {"tier": t, "sat": rc["sat"] + (t - 3) * 5}, "icon": rid}
    rc.pop("names")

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

# ---------- 하루 고르기 ----------
# group: home(집에서) / out(밖으로) / work(헌터 일). meet: 둘이 같은 곳을 고르면 덧붙는 우연한 만남.
options = [
    {"id": "home_rest", "group": "home", "label": "집에서 푹 쉰다", "desc": "하루 종일 이불 속. 배가 부르면 체력이 다 돌아온다.",
     "narr": "{me}은(는) 하루 종일 집에서 쉬었다.",
     "results": {"success": ch([
         "알람을 끈다. 다시 잔다. 일어나니 오후 두 시다. 천장 무늬를 세어 본다. 스물세 개.",
         "휴대폰으로 헌터 커뮤니티를 본다. 어제 일이 벌써 짤로 돌아다닌다. 끈다. 다시 잔다.",
     ], healFull=True, mp=99)}},
    {"id": "home_cook", "group": "home", "label": "집에서 밥을 해 먹는다", "desc": "냉장고에 있는 걸로 국밥을 끓인다. 요리 판정. 배가 차고, 맛있으면 몸도 풀린다.",
     "cook": "gukbap", "narr": "{me}은(는) 집에서 국밥을 끓여 먹었다.",
     "results": {"success": ch([
         "냉장고를 연다. 뭐가 있나 본다. 뼈를 우리는 냄새가 온 집 안에 밴다.",
         "국물이 뽀얗게 우러난다. 혼자 먹기엔 조금 많은 양이다.",
     ], healFull=True)}},
    {"id": "home_invite", "group": "home", "label": "{partner}을(를) 집으로 초대한다", "desc": "초대장을 보낸다. 상대가 거절할 수도 있다. 받으면 내가 밥을 한다.",
     "invite": "home", "narr": "{me}은(는) {partner}에게 집으로 오라고 문자를 보냈다."},
    {"id": "out_food", "group": "out", "label": "연남동 맛집에 간다", "desc": "줄 서는 파스타집. 4 G. 잘 먹으면 몸이 풀린다.", "cost": 4,
     "narr": "{me}은(는) 연남동 파스타집에 갔다.",
     "results": {"success": ch([
         "사십 분을 줄 선다. 앞사람이 헌터 커뮤니티를 보고 있다. 어제 일 이야기다. 모르는 척한다.",
         "트러플 크림 파스타. 한 입 먹고 눈을 감는다. 이거지. 사람은 이거 먹으려고 사는 거지.",
     ], food=55, healFull=True)},
     "meet": ["― 그런데.", "옆 테이블에 아는 얼굴이 앉는다. {partner}이다.",
              "직원이 두 사람을 번갈아 보며 묻는다. ‘혹시 일행이세요? 자리 붙여 드릴까요?’",
              "(우연히 마주쳤다. 합석할지, 무슨 말을 할지는 두 사람이 대화로 정한다.)"]},
    {"id": "out_movie", "group": "out", "label": "영화를 보러 간다", "desc": "망원동 작은 극장. 2 G. 행운 판정: 경품 추첨이 있다.", "cost": 2,
     "stat": "luck", "dc": 22, "narr": "{me}은(는) 망원동 작은 극장에서 영화를 봤다.",
     "results": {
         "success": ch(["오래된 극장. 좌석이 삐걱거린다. 상영작은 「S급 헌터의 첫사랑」. 제목은 유치한데, 마지막 장면에서 객석 여기저기서 코 훌쩍이는 소리가 난다.",
                        "나오는 길에 경품 추첨. 번호가 불린다. 이쪽 번호다. 극장 매점 1년 팝콘 이용권, 그리고 상품권 봉투."], gold=50, food=15),
         "fail": ch(["오래된 극장. 상영작은 「S급 헌터의 첫사랑」. 고증이 엉망이다. 균열이 그렇게 열릴 리가 없다. 그래도 마지막 장면은 묘하게 남는다.",
                     "경품 추첨은 꽝. 팝콘만 남았다."], food=15)},
     "meet": ["― 불이 켜진다. 두 칸 옆자리에 아는 얼굴이 앉아 있다. {partner}이다.",
              "극장 앞에는 어묵 포장마차가 김을 올리고 있다.",
              "(우연히 마주쳤다. 아는 척할지, 무슨 말을 할지는 두 사람이 대화로 정한다.)"]},
    {"id": "out_river", "group": "out", "label": "한강 공원을 걷는다", "desc": "공짜. 바람 쐬기. 행운 판정: 뭔가 주울지도.",
     "stat": "luck", "dc": 22, "narr": "{me}은(는) 망원 한강 공원을 걸었다.",
     "results": {
         "success": ch(["강바람이 차다. 강 한가운데 흰 탑이 하늘을 꿰뚫고 서 있다. 꼭대기는 오늘도 안 보인다.",
                        "벤치 밑에서 무언가 반짝인다. 봉투다. ‘균열 피해 성금 추첨 당첨권 ― 수령 기한 오늘까지’. 근처 부스에 가져가니 진짜로 돈을 준다."], gold=30, hp=8),
         "fail": ch(["강바람이 차다. 강 한가운데 흰 탑이 하늘을 꿰뚫고 서 있다.",
                     "비둘기가 신발 위에 볼일을 보고 날아간다. 오늘은 그런 날이다."], hp=4)},
     "meet": ["― 돌아서는데, 강변 계단에 앉아 탑을 보는 사람이 있다. {partner}이다.",
              "계단 위 편의점 불빛이 켜진다. 강바람이 분다.",
              "(우연히 마주쳤다. 다가갈지, 무슨 말을 할지는 두 사람이 대화로 정한다.)"]},
    {"id": "out_market", "group": "out", "label": "망원시장에서 장을 본다", "desc": "재료가 싸다. 요리 판정: 좋은 재료를 알아보면 덤을 받는다.",
     "stat": "cook", "dc": 22, "narr": "{me}은(는) 망원시장에 장을 보러 갔다.",
     "results": {
         "success": ch(["두부집 아주머니가 웃는다. ‘이 집 두부 알아보는 사람 오랜만이네.’",
                        "돼지고기, 두부, 달걀. 덤으로 묵은지 한 포기까지. 시장이 다시 문을 연 지 사흘째다."], item=["pork", "tofu", "egg", "kimchi"]),
         "fail": ch(["시장을 한 바퀴 돈다. 좋은 물건은 벌써 다 나갔다. 달걀 한 판."], item=["egg"])},
     "meet": ["― 정육점 앞에 아는 얼굴이 서 있다. {partner}이다.",
              "정육점 사장님이 둘을 번갈아 본다. ‘아, 두 분 같이 오셨나?’",
              "(우연히 마주쳤다. 무슨 말을 할지는 두 사람이 대화로 정한다.)"]},
    {"id": "work_train", "group": "work", "label": "관리국 훈련장에서 혼자 훈련한다", "desc": "정신 판정. 성공하면 힘을 다루는 감각이 는다.",
     "stat": "mind", "dc": 28, "narr": "{me}은(는) 관리국 훈련장에서 하루 종일 훈련했다.",
     "results": {
         "success": ch(["훈련장 표적이 하나씩 부서진다. 오후가 되자 힘이 손끝까지 고르게 돈다.",
                        "관리 직원이 기록판을 보고 고개를 갸웃한다. ‘어제보다 수치가 올랐는데요.’"], flag="trained", food=-20, mp=99),
         "fail": ch(["표적이 잘 안 맞는다. 오늘은 감이 오지 않는다. 배만 고프다."], food=-25)}},
    {"id": "work_rift", "group": "work", "label": "소형 균열 처리 의뢰를 받는다", "desc": "E급 균열 청소. 고등급 헌터 지명 수당 500 G. 판정 없음.",
     "narr": "{me}은(는) 관리국 앱으로 소형 균열 처리 의뢰를 받았다.",
     "results": {
         "success": ch(["E급 균열. 쥐만 한 것들이 열몇 마리 기어 나온다. 손을 한 번 쓰니 끝난다. 십 분.",
                        "같이 나온 D급 헌터들이 사진을 찍어도 되느냐고 묻는다. 관리국 앱에 의뢰비가 들어온다."], gold=500, food=-10)}},
    {"id": "spar", "group": "work", "label": "{partner}에게 대련을 신청한다", "desc": "관리국 훈련장. 상대가 받아야 한다. 아무도 죽지 않는다. 쓰러지면 끝.",
     "invite": "spar", "narr": "{me}은(는) {partner}에게 대련을 신청했다."},
]

daily = {
    "options": options,
    # 초대가 성사되었을 때 (초대한 사람이 김치찌개를 끓인다). PC의 말·행동은 쓰지 않는다: 장면만 깔고 대화는 플레이어에게
    "invite": {"cook": "kimchiStew", "results": {"success": ch([
        "저녁 일곱 시. 초인종이 울린다.",
        "좁은 부엌. 냄비에서 김치찌개가 끓는다. 식탁에 숟가락 두 개, 밥공기 두 개.",
        "텔레비전에서 어제 뉴스가 흘러나온다.",
        "(둘이 한 식탁에 앉았다. 무슨 이야기를 할지는 두 사람이 대화로 정한다.)",
    ], healFull=True, add={"bond": 1})}},
    "declined": {"id": "home_rest", "results": {"success": ch([
        "혼자 저녁을 먹는다. 집이 조용하다.",
    ], healFull=True)}},
}

bosses = {
    "spar": {"pvp": True, "name": "대련", "bgm": "boss_duel",
             "intro": "관리국 지하 훈련장. 두 사람이 마주 선다. 목숨을 걸지 않는 싸움이다. 한쪽이 쓰러지면 끝난다."},
}

data = {"id": "common", "items": items, "shop": shop, "shopWeek": SHOP_WEEK, "recipes": recipes, "daily": daily, "bosses": bosses, "nodes": {}}
dump('common', data)
