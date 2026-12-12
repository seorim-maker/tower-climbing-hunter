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
    "saltBread": {"name": "소금빵", "desc": "망원동에서 줄 서서 사는 소금빵. 버터 냄새가 미쳤다.", "food": {"tier": 5, "sat": 25}},
    "mysteryCan": {"name": "라벨 없는 통조림", "desc": "균열 근처 노점에서 떨이로 판다. 흔들면 소리가 이상하다.", "food": {"tier": 1, "sat": 30}},
    # 재료
    "rice": {"name": "쌀 한 봉", "desc": "밥 두어 공기 분량.", "ingredient": True},
    "egg": {"name": "달걀", "desc": "망원시장 달걀집. 노른자가 탱탱하다.", "ingredient": True},
    "kimchi": {"name": "묵은지", "desc": "하루식당 김치냉장고 맨 아래 칸. 아버지가 담근 마지막 해 것.", "ingredient": True},
    "pork": {"name": "돼지고기", "desc": "앞다리살 한 근.", "ingredient": True},
    "tofu": {"name": "두부", "desc": "시장 두부집 손두부. 아직 따뜻하다.", "ingredient": True},
    "greens": {"name": "봄나물", "desc": "냉이랑 달래. 3월의 맛.", "ingredient": True},
    "noodles": {"name": "소면", "desc": "한 단.", "ingredient": True},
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

shop = [
    {"item": "potion", "price": 60}, {"item": "mpPotion", "price": 50},
    {"item": "onigiri", "price": 4}, {"item": "cupRamen", "price": 5}, {"item": "energyBar", "price": 8}, {"item": "ration", "price": 12},
    {"item": "sandwich", "price": 15}, {"item": "saltBread", "price": 22},
    {"item": "rice", "price": 6}, {"item": "egg", "price": 3}, {"item": "pork", "price": 14}, {"item": "tofu", "price": 4},
    {"item": "greens", "price": 7}, {"item": "noodles", "price": 5},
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
         "혼자 먹는 밥이다. 그래도 숟가락을 두 개 꺼냈다가, 하나를 도로 넣는다.",
     ], healFull=True)}},
    {"id": "home_invite", "group": "home", "label": "{partner}을(를) 집으로 초대한다", "desc": "초대장을 보낸다. 상대가 거절할 수도 있다. 받으면 내가 밥을 한다.",
     "invite": "home", "narr": "{me}은(는) {partner}에게 집으로 오라고 문자를 보냈다."},
    {"id": "out_food", "group": "out", "label": "연남동 맛집에 간다", "desc": "줄 서는 파스타집. 30 G. 맛있는 걸 먹으면 다음 전투에 힘이 난다.", "cost": 30,
     "narr": "{me}은(는) 연남동 파스타집에 갔다.",
     "results": {"success": ch([
         "사십 분을 줄 선다. 앞사람이 헌터 커뮤니티를 보고 있다. 어제 일 이야기다. 모르는 척한다.",
         "트러플 크림 파스타. 한 입 먹고 눈을 감는다. 이거지. 사람은 이거 먹으려고 사는 거지.",
     ], food=55, healFull=True, meal="good")},
     "meet": ["― 그런데.", "옆 테이블에 아는 얼굴이 앉는다. {partner}이다. 서로 포크를 든 채로 굳는다.",
              "직원이 웃으며 묻는다. ‘두 분 일행이세요? 합석하시겠어요?’ 대답하기 전에 {partner}의 파스타가 이쪽 테이블로 옮겨 온다.",
              "그날 저녁, 둘은 메뉴판에 있는 디저트를 전부 시켰다. 계산은 가위바위보로 정했다."]},
    {"id": "out_movie", "group": "out", "label": "영화를 보러 간다", "desc": "망원동 작은 극장. 15 G. 행운 판정: 경품 추첨이 있다.", "cost": 15,
     "stat": "luck", "dc": 22, "narr": "{me}은(는) 망원동 작은 극장에서 영화를 봤다.",
     "results": {
         "success": ch(["오래된 극장. 좌석이 삐걱거린다. 상영작은 「S급 헌터의 첫사랑」. 제목부터 글렀다. 그런데 울었다.",
                        "나오는 길에 경품 추첨. 번호가 불린다. 이쪽 번호다. 극장 매점 1년 팝콘 이용권, 그리고 상품권 봉투.",
                        "‘…와. 진짜로?’"], gold=60, food=15),
         "fail": ch(["오래된 극장. 상영작은 「S급 헌터의 첫사랑」. 고증이 엉망이다. 균열이 그렇게 열릴 리가 없다. 그런데 울었다.",
                     "경품 추첨은 꽝. 팝콘만 남았다."], food=15)},
     "meet": ["― 불이 켜진다. 두 칸 옆자리에서 누군가 코를 훌쩍인다. {partner}이다.",
              "서로 눈이 마주친다. 둘 다 눈이 빨갛다. 한동안 아무도 아무 말을 하지 않는다.",
              "극장 앞 포장마차에서 어묵을 먹으며, 결말이 말이 되느냐 마느냐로 한 시간을 싸웠다. 끝까지 결판이 안 났다."]},
    {"id": "out_river", "group": "out", "label": "한강 공원을 걷는다", "desc": "공짜. 바람 쐬기. 행운 판정: 뭔가 주울지도.",
     "stat": "luck", "dc": 22, "narr": "{me}은(는) 망원 한강 공원을 걸었다.",
     "results": {
         "success": ch(["강바람이 차다. 강 한가운데 흰 탑이 하늘을 꿰뚫고 서 있다. 꼭대기는 오늘도 안 보인다.",
                        "벤치 밑에서 무언가 반짝인다. 봉투다. ‘균열 피해 성금 추첨 당첨권 ― 수령 기한 오늘까지’. 근처 부스에 가져가니 진짜로 돈을 준다."], gold=40, hp=8),
         "fail": ch(["강바람이 차다. 강 한가운데 흰 탑이 하늘을 꿰뚫고 서 있다.",
                     "비둘기가 신발에 똥을 쌌다. 오늘은 그런 날이다."], hp=4)},
     "meet": ["― 돌아서는데, 강변 계단에 앉아 탑을 보는 사람이 있다. {partner}이다.",
              "아무 말 없이 옆에 앉는다. 둘이서 한참 탑을 본다. 바람이 분다. 누가 먼저랄 것도 없이 편의점 컵라면을 사 왔다.",
              "물이 다 식을 때까지 이야기를 했다. 무슨 이야기였는지는 둘만 안다."]},
    {"id": "out_market", "group": "out", "label": "망원시장에서 장을 본다", "desc": "재료가 싸다. 요리 판정: 좋은 재료를 알아보면 덤을 받는다.",
     "stat": "cook", "dc": 22, "narr": "{me}은(는) 망원시장에 장을 보러 갔다.",
     "results": {
         "success": ch(["두부집 아주머니가 이쪽 눈썰미를 보고 웃는다. ‘이 집 두부 알아보는 사람 오랜만이네.’",
                        "돼지고기, 두부, 달걀. 덤으로 묵은지 한 포기까지. 시장이 다시 문을 연 지 사흘째다."], item=["pork", "tofu", "egg", "kimchi"]),
         "fail": ch(["시장을 한 바퀴 돈다. 뭘 사야 할지 모르겠다. 결국 달걀 한 판."], item=["egg"])},
     "meet": ["― 정육점 앞에서 누가 고기 부위를 묻고 있다. 앞다리랑 뒷다리가 뭐가 다르냐고. {partner}이다.",
              "정육점 사장님이 둘을 번갈아 본다. ‘아, 두 분 같이 오셨구나.’ 아니라고 말하기도 전에 고기가 한 봉지로 묶인다."]},
    {"id": "work_train", "group": "work", "label": "관리국 훈련장에서 혼자 훈련한다", "desc": "정신 판정. 성공하면 힘을 다루는 감각이 는다.",
     "stat": "mind", "dc": 28, "narr": "{me}은(는) 관리국 훈련장에서 하루 종일 훈련했다.",
     "results": {
         "success": ch(["훈련장 표적이 하나씩 부서진다. 오후가 되자 힘이 손끝까지 고르게 돈다.",
                        "관리 직원이 기록판을 보고 고개를 갸웃한다. ‘어제보다 수치가 올랐는데요.’"], flag="trained", food=-20, mp=99),
         "fail": ch(["표적이 잘 안 맞는다. 땀만 흘린다. 배만 고프다."], food=-25)}},
    {"id": "work_rift", "group": "work", "label": "소형 균열 처리 의뢰를 받는다", "desc": "E급 균열 청소. 120 G. 감각 판정에 따라 다친다.",
     "stat": "sense", "dc": 22, "narr": "{me}은(는) 관리국 앱으로 소형 균열 처리 의뢰를 받았다.",
     "results": {
         "success": ch(["E급 균열. 쥐만 한 것들이 열몇 마리 기어 나온다. 한 시간 만에 끝낸다.",
                        "같이 나온 D급 헌터들이 사진을 찍어도 되느냐고 묻는다. 의뢰비가 들어온다."], gold=120, food=-15),
         "fail": ch(["E급 균열인데 하나가 발목을 문다. 생각보다 아프다.", "그래도 의뢰비는 들어온다."], gold=120, hp=-6, food=-15)}},
    {"id": "spar", "group": "work", "label": "{partner}에게 대련을 신청한다", "desc": "관리국 훈련장. 상대가 받아야 한다. 아무도 죽지 않는다. 쓰러지면 끝.",
     "invite": "spar", "narr": "{me}은(는) {partner}에게 대련을 신청했다."},
]

daily = {
    "options": options,
    # 초대가 성사되었을 때 (초대한 사람이 김치찌개를 끓인다)
    "invite": {"cook": "kimchiStew", "results": {"success": ch([
        "초인종. 문을 연다. 손에 귤 한 봉지.",
        "좁은 부엌. 냄비에서 김치찌개가 끓는다. 숟가락 두 개, 밥공기 두 개.",
        "밥을 먹는 동안 텔레비전에서 어제 뉴스가 나온다. 둘 다 채널을 돌리지 않고, 둘 다 화면을 보지 않는다.",
        "설거지를 누가 할지로 조금 싸웠다. 결국 같이 했다.",
    ], healFull=True, add={"bond": 1})}},
    "declined": {"id": "home_rest", "results": {"success": ch([
        "답장이 왔다. 오늘은 안 되겠다고.",
        "끓여 둔 찌개를 혼자 먹는다. 둘이 먹을 양이다. 남은 건 통에 담아 냉장고에 넣는다.",
    ], healFull=True)}},
}

bosses = {
    "spar": {"pvp": True, "name": "대련", "bgm": "boss_duel",
             "intro": "관리국 지하 훈련장. 두 사람이 마주 선다. 목숨을 걸지 않는 싸움이다. 한쪽이 쓰러지면 끝난다."},
}

data = {"id": "common", "items": items, "shop": shop, "recipes": recipes, "daily": daily, "bosses": bosses, "nodes": {}}
dump('common', data)
