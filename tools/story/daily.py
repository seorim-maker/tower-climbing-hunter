"""일상 메뉴 (제미나이 패키지 05_일상_서울지도_게이트이벤트 그대로). common.py가 불러 쓴다.

- 일상 메뉴는 서울 지도다. 분류(집 / 외출 / 헌터 일)를 고르고, 핀(spot)을 누르면 그곳에서 할 일이 뜬다.
- 각자 따로 이동. 같은 날 같은 곳에 시간이 겹치게 가면 마주친다 (대화는 플레이어 자유).
- 상대 집 방문 가능 (문 열기 여부는 상대가 정한다).
- PC의 말·감정·행동은 쓰지 않는다. 장소와 다른 사람만 쓴다.
- 달력: 1일째 = 2026년 11월 9일 월요일. 4일째 = 11월 12일 목요일(일상 2일차), 5일째 = 11월 13일 금요일(일상 3일차).
- 국밥 금지 규칙: 05의 한강변 포장마차 「국밥·어묵」은 「어묵」으로 넣는다.
"""
from h import ch

MEET = "(우연히 마주쳤다. 아는 척할지, 무슨 말을 할지는 두 사람이 대화로 정한다. 대사칸의 ‘말하기’가 서로에게 들린다.)"

# ---------------------------------------------------------------- 지도 (100 x 62)
MAP = {
    "homes": {"siheon": "siheonHome", "doyeon": "doyeonHome"},
    "spots": {
        "siheonHome": {"name": "한남동 안전가옥", "cat": "home", "x": 66, "y": 30, "bg": "backgrounds/bg_han_river_memorial", "bgm": "bgm_01_normal_seoul",
                       "desc": "백시헌 안전가옥 (한남동 관리국 지정 구역). 방음 완벽, 냉장고에 관리국이 채워 둔 식재료. 창밖으로 탑의 희미한 윤곽."},
        "doyeonHome": {"name": "연남동 오피스텔", "cat": "home", "x": 28, "y": 14, "bg": "backgrounds/bg_han_river_memorial", "bgm": "bgm_01_normal_seoul",
                       "desc": "한도연 자취방 (연남동 구형 오피스텔). 책상 위에 게이트연구원 구형 파일과 빨간 펜, 창가에 마른 화분 하나."},
        "memorial": {"name": "한강변 탑 광장 추모비", "cat": "out", "x": 50, "y": 37, "bg": "backgrounds/bg_han_river_memorial", "bgm": "bgm_06_sorrow_memory",
                     "desc": "차가운 강바람, 봄 추모일 이후에도 놓인 국화와 하얀 꽃."},
        "clinic": {"name": "각성자 전문의료원 (신촌)", "cat": "out", "x": 36, "y": 21, "bg": "backgrounds/bg_medical_clinic", "bgm": "bgm_01_normal_seoul",
                   "desc": "소독약과 진한 믹스커피 냄새, 24시간 깜빡이는 민트색 상태 모니터. 상주: 류하린 (24세, 레지던트)."},
        "forge": {"name": "한강변 공방 「무쇳집」", "cat": "out", "x": 41, "y": 35, "bg": "backgrounds/bg_blacksmith_forge", "bgm": "bgm_08_daily_market",
                  "desc": "뜨거운 주황 화덕 빛, 벽면에 걸린 옛 공략대 수선 명부, 망치 두드리는 소리. 상주: 오태경 (53세, 독립 대장장이)."},
        "market": {"name": "반짝임 상회 (여의도 지하)", "cat": "out", "x": 35, "y": 47, "bg": "backgrounds/bg_market_yeouido", "bgm": "bgm_08_daily_market",
                   "desc": "여의도 헌터 전용 백화점 지하. 밝은 간판 6개 아래 마석 시세판, 오래된 유품과 배지 가득한 유리 진열대. 상주: 고은별 (19세, 정보상/브로커)."},
        "dabang": {"name": "망원동 다방 「종점」", "cat": "out", "x": 20, "y": 27, "bg": "backgrounds/bg_han_river_memorial", "bgm": "bgm_01_normal_seoul",
                   "desc": "빗방울 맺힌 창문, 낡은 레코드판 소리, 진한 쌍화차와 버터 토스트."},
        "bureau": {"name": "대한헌터관리국 특별전략실", "cat": "work", "x": 42, "y": 52, "bg": "backgrounds/bg_hunter_bureau", "bgm": "bgm_02_tension_investigation",
                   "desc": "여의도. 상주: 차윤서 (41세, 특별전략실장)."},
        "mapoCmd": {"name": "마포 임시 지휘소", "cat": "work", "x": 27, "y": 33, "bg": "backgrounds/bg_gate_mapo_post", "bgm": "bgm_02_tension_investigation",
                    "desc": "이상재난대응본부 마포 임시 지휘소. 상주: 강재호 (34세)."},
        "mapoGate": {"name": "마포 외곽 잔류 게이트", "cat": "work", "x": 23, "y": 37, "bg": "backgrounds/bg_gate_mapo_post", "bgm": "bgm_02_tension_investigation",
                     "desc": "전조 소동으로 열린 소규모 균열들."},
        "substation": {"name": "서대문구 폐변전소", "cat": "work", "x": 40, "y": 12, "bg": "backgrounds/bg_seoul_sky_rift", "bgm": "bgm_02_tension_investigation",
                       "desc": "4일 전부터 관측된 B급 균열 확장. 전자기기 오작동 보고."},
        "tower": {"name": "서울 탑", "cat": "story", "x": 50, "y": 42, "desc": "한강변에 선 흰 탑. 74층에서 2년째 멈춰 있다."},
    },
}

REST = {"hpFull": True, "mpPct": 0.7, "over": -2}

# 단서 재검토: 지금 가진 단서들 사이의 연결 (대본에 적힌 사실만)
REVIEW = [
    {"if": {"know": "receipt2y"}, "text": "영수증의 보관처는 [마포구 옛 우체국 하역장]. 마포 폐우체국 게이트와 같은 건물이다."},
    {"if": {"know": "rollCopy"}, "text": "출석부 사본 여백의 메모 [마포 폐우체국 지하 — 전조 3일째]. 2년 전 74층 공략과 지금의 마포 전조가 같은 메모 안에 있다."},
    {"if": {"know": "waveLog"}, "text": "공명 파형: 마포 지하와 74층의 철로 진동이 11분 간격으로 겹친다. 두 곳이 이어져 있다."},
    {"if": {"know": "cargoLink"}, "text": "강재호의 말: 마포 게이트는 74층 화물 하역장과 연결돼 있을 가능성이 있다."},
    {"if": {"flag": "clue_ledger"}, "text": "검은 봉투 장부: 경매장에서 날짜 지워진 검은 봉투만 사들이는 무리가 있다. 3일차 저녁 여의도 경매장에 그 봉투가 나온다."},
    {"if": {"flag": "ohJihoo"}, "text": "오태경은 민지후의 이름에 손을 멈췄다. 74층의 ‘소인’을 확인한 뒤 다시 찾아가라고 했다."},
    {"if": {"know": "keeperHint"}, "text": "민지후의 말: 두 사람의 눈에 다르게 보이는 것이 있다. 전투의 예고 중 하나는 위조다."},
]

options = [
    # ------------------------------------------------------------------ 집: 백시헌 안전가옥
    {"id": "home_rest_s", "group": "home", "spot": "home", "if": {"char": "siheon"}, "label": "수면·휴식 (4시간)", "hours": 4,
     "desc": "HP 전량, MP 70%, 과부하 -2 회복, 컨디션 ‘양호’.",
     "scenes": [{"lines": ["한남동 안전가옥. 방음이 완벽해 바깥 소리가 하나도 들어오지 않는다.", "창밖으로 탑의 희미한 윤곽."]}],
     "results": {"success": ch(["※ HP 전량, MP 70%, 과부하 -2, 컨디션 양호"], **REST, cond="good", condWhy="양호")}},
    {"id": "home_review_s", "group": "home", "spot": "home", "if": {"char": "siheon"}, "label": "단서 재검토 (2시간)", "hours": 2, "review": True,
     "desc": "보유한 비밀/단서 연결 힌트 1건 열람.",
     "scenes": [{"lines": ["책상 위에 지금까지 모은 것들을 늘어놓는다."]}],
     "results": {"success": ch([])}},
    # ------------------------------------------------------------------ 집: 한도연 자취방
    {"id": "home_proof_d", "group": "home", "spot": "home", "if": {"char": "doyeon"}, "label": "문서 교정 정리 (2시간)", "hours": 2,
     "desc": "문서 대조 판정 임시 +1 (다음 1회), MP +20.",
     "scenes": [{"lines": ["책상 위의 게이트연구원 구형 파일과 빨간 펜.", "창가의 마른 화분 하나."]}],
     "results": {"success": ch(["※ 다음 문서 대조 판정 +1, MP +20"], mp=20, set={"nextCheck": 1, "nextCheckWhy": "문서 교정 정리"})}},
    {"id": "home_rest_d", "group": "home", "spot": "home", "if": {"char": "doyeon"}, "label": "휴식 (4시간)", "hours": 4,
     "desc": "HP 전량, MP 70%, 과부하 -2 회복.",
     "scenes": [{"lines": ["연남동 구형 오피스텔. 책상 위 빨간 펜이 굴러 멈춘다."]}],
     "results": {"success": ch(["※ HP 전량, MP 70%, 과부하 -2"], **REST)}},
    # ------------------------------------------------------------------ 집: 공통
    {"id": "home_sleep", "group": "home", "spot": "home", "label": "잠자리에 든다 (다음 날 아침까지)", "sleep": 8, "open": [18, 6],
     "desc": "다음 날 아침까지 잔다. HP·MP 전부, 과부하 -2.",
     "scenes": [{"lines": ["불을 끈다. 창밖의 탑이 흐릿하게 남는다."]}],
     "results": {"success": ch(["아침."], healFull=True, over=-2)}},
    {"id": "home_cook", "group": "home", "spot": "home", "label": "집에서 밥을 해 먹는다 (2시간)", "hours": 2,
     "cook": ["kimchiStew", "doenjang", "eggRice", "kimchiRice", "springNoodle", "gyeranmari", "gukbap"],
     "desc": "그날 냉장고에 있는 것으로 한 끼 (요리 판정). 메뉴는 날마다 바뀐다.",
     "results": {"success": ch([], food=30)}},
    {"id": "home_invite", "group": "home", "spot": "home", "label": "{partner}을(를) 집으로 부른다", "invite": "home",
     "desc": "문자를 보낸다. 상대가 받으면 둘이 집에서 무엇을 할지 함께 고른다.",
     "narr": "{me}은(는) {partner}에게 문자를 보냈다."},
    {"id": "home_visit", "group": "home", "spot": "partnerHome", "label": "{partner}의 집에 찾아간다 (손님)", "invite": "visit",
     "desc": "초인종을 누른다. 문을 열지는 {partner}이(가) 정한다.",
     "narr": "{me}은(는) {partner}의 집 앞에 섰다."},

    # ------------------------------------------------------------------ 외출: 한강 추모비
    {"id": "out_memorial", "group": "out", "spot": "memorial", "label": "추모비 참배 (1시간)", "hours": 1,
     "desc": "침식 -5%, 컨디션 ‘차분함’.",
     "scenes": [{"lines": ["차가운 강바람. 검은 화강암 추모비 앞에 봄 추모일 이후에도 놓인 국화와 하얀 꽃."]},
                {"when": "night", "lines": ["밤의 한강변. 추모비 위로 탑의 흰 빛이 길게 떨어진다. 국화 몇 송이가 바람에 눕는다."]}],
     "results": {"success": ch(["※ 침식 -5%, 컨디션 차분함"], ero=-5, cond="good", condWhy="차분함")},
     "meet": ["― 추모비 앞에 {partner}이(가) 서 있다.", MEET]},
    {"id": "out_odeng", "group": "out", "spot": "memorial", "label": "한강변 포장마차 어묵 (1시간, 15 골드)", "hours": 1, "cost": 15,
     "desc": "포만도 +60, HP +25.",
     "scenes": [{"lines": ["한강변 포장마차. 어묵 국물이 김을 올린다. 꼬치가 냄비 가장자리에 줄지어 기대 있다."]}],
     "results": {"success": ch(["※ 포만도 +60, HP +25"], food=60, hp=25)},
     "meet": ["― 포장마차 천막 안, 옆자리에 {partner}이(가) 앉는다.", MEET]},

    # ------------------------------------------------------------------ 외출: 전문의료원 (신촌)
    {"id": "clinic_stable", "group": "out", "spot": "clinic", "label": "과부하 응급 안정 (2시간, 40 골드)", "hours": 2, "cost": 40,
     "desc": "HP 전량, 과부하 0 초기화, 침식 -5%.",
     "scenes": [{"lines": ["24시간 깜빡이는 민트색 상태 모니터. 링거 줄이 손등에 붙는다."]}],
     "results": {"success": ch(["※ HP 전량, 과부하 0, 침식 -5%"], hpFull=True, overTo=0, ero=-5)}},
    {"id": "talk_ryu", "group": "out", "spot": "clinic", "label": "류하린과 대화 (1시간)", "talk": "dt_ryu", "hours": 1,
     "desc": "레지던트 류하린. 2일차(11월 12일) 이후에는 2년 전 이야기도 꺼낼 수 있다.",
     "meet": ["― 대기실 의자에 {partner}이(가) 앉아 있다.", MEET]},
    {"id": "clinic_night", "group": "out", "spot": "clinic", "days": [4], "open": [21, 24], "noRepeat": True,
     "if": {"noFlag": "clue_night"}, "label": "[오늘만] 야간 당직실 방문 (밤 9시 이후)", "hours": 1, "stat": ["mind", "sense"], "dc": 15,
     "desc": "류하린과 단독 대화. 2년 전 야간 이송 기록을 일찍 볼 수 있을지도 모른다 (판정 보통 15).",
     "scenes": [{"lines": ["야간 당직실. 형광등 하나만 켜져 있다. 류하린이 캔커피를 밀어 놓으며 뺨의 밴드를 누른다."]}],
     "results": {
         "success": ch(["류하린이 잠깐 망설이다 암호가 걸린 얇은 수첩을 책상 위로 민다.",
                        "“2년 전 밤, 삭제된 응급 이송 기록이에요. ‘백시헌 S급, 타인의 기억 파편이 역류해 실신’. 그날 밤 실려 온 사람 이름은 이거 하나뿐이었어요.”",
                        "※ 핵심 단서 「야간 이송 기록」"],
                       flag="clue_night", item="nightLog", rel={"ryu": 1},
                       memo={"t": "핵심 단서 「야간 이송 기록」: 2년 전 밤 삭제된 응급 이송 기록. ‘백시헌 S급, 타인의 기억 파편이 역류해 실신’.", "imp": True}),
         "fail": ch(["류하린이 수첩 위에 손을 얹은 채 고개를 젓는다. “오늘은 안 돼요.”"])}},
    {"id": "buy_kit", "group": "out", "spot": "clinic", "label": "구급 키트 구매 (35 골드)", "hours": 0, "cost": 35,
     "desc": "HP +55.", "results": {"success": ch(["※ 구급 키트 +1"], item="firstAid")}},
    {"id": "buy_sed", "group": "out", "spot": "clinic", "label": "진정제 구매 (45 골드)", "hours": 0, "cost": 45,
     "desc": "과부하 -2.", "results": {"success": ch(["※ 진정제 +1"], item="sedative")}},
    {"id": "buy_stab_c", "group": "out", "spot": "clinic", "label": "고순도 안정제 구매 (90 골드)", "hours": 0, "cost": 90,
     "desc": "과부하 -3, HP +25.", "results": {"success": ch(["※ 고순도 안정제 +1"], item="hiStab")}},

    # ------------------------------------------------------------------ 외출: 무쇳집
    {"id": "forge_w1", "group": "out", "spot": "forge", "if": {"varMax": {"wpn": 0}}, "label": "무기 강화 +1 (2시간, 100 골드)", "hours": 2, "cost": 100,
     "desc": "주는 피해 +10%.", "scenes": [{"lines": ["망치 소리가 일정하다. 화덕 빛이 칼날 위로 흐른다."]}],
     "results": {"success": ch(["※ 무기 +1 (주는 피해 +10%)"], add={"wpn": 1})}},
    {"id": "forge_w2", "group": "out", "spot": "forge", "if": {"varMin": {"wpn": 1}, "varMax": {"wpn": 1}}, "label": "무기 강화 +2 (2시간, 140 골드)", "hours": 2, "cost": 140,
     "desc": "주는 피해 +10% 더.", "scenes": [{"lines": ["오태경이 칼날을 불빛에 비춰 보고 다시 화덕에 넣는다."]}],
     "results": {"success": ch(["※ 무기 +2 (주는 피해 +20%)"], add={"wpn": 1})}},
    {"id": "forge_w3", "group": "out", "spot": "forge", "if": {"varMin": {"wpn": 2}, "varMax": {"wpn": 2}}, "label": "무기 강화 +3 (2시간, 180 골드)", "hours": 2, "cost": 180,
     "desc": "주는 피해 +10% 더.", "scenes": [{"lines": ["모루 위에서 쇠가 운다. 오태경이 한 번 더 내리친다."]}],
     "results": {"success": ch(["※ 무기 +3 (주는 피해 +30%)"], add={"wpn": 1})}},
    {"id": "forge_a1", "group": "out", "spot": "forge", "if": {"varMax": {"arm": 0}}, "label": "방어구 강화 +1 (2시간, 100 골드)", "hours": 2, "cost": 100,
     "desc": "최대 HP +15.", "scenes": [{"lines": ["가죽 앞치마에 쇳가루가 앉는다. 방호구의 이음새를 새로 두드린다."]}],
     "results": {"success": ch(["※ 방어구 +1 (최대 HP +15)"], add={"arm": 1}, maxHp=15)}},
    {"id": "forge_a2", "group": "out", "spot": "forge", "if": {"varMin": {"arm": 1}, "varMax": {"arm": 1}}, "label": "방어구 강화 +2 (2시간, 140 골드)", "hours": 2, "cost": 140,
     "desc": "최대 HP +15 더.", "scenes": [{"lines": ["오태경이 방호구 안쪽 덧댄 판을 손끝으로 두드려 본다."]}],
     "results": {"success": ch(["※ 방어구 +2 (최대 HP +30)"], add={"arm": 1}, maxHp=15)}},
    {"id": "forge_a3", "group": "out", "spot": "forge", "if": {"varMin": {"arm": 2}, "varMax": {"arm": 2}}, "label": "방어구 강화 +3 (2시간, 180 골드)", "hours": 2, "cost": 180,
     "desc": "최대 HP +15 더.", "scenes": [{"lines": ["화덕 앞. 쇠가 식는 소리가 길다."]}],
     "results": {"success": ch(["※ 방어구 +3 (최대 HP +45)"], add={"arm": 1}, maxHp=15)}},
    {"id": "talk_oh", "group": "out", "spot": "forge", "label": "오태경과 대화 (1시간)", "talk": "dt_oh", "hours": 1,
     "desc": "74층의 소인을 확인하고 민지후의 이름을 꺼낸 적이 있다면, 무언가 내어 줄지도 모른다.",
     "meet": ["― 공방 문턱에 {partner}이(가) 서 있다.", MEET]},

    # ------------------------------------------------------------------ 외출: 반짝임 상회
    {"id": "buy_amp", "group": "out", "spot": "market", "label": "마력 앰플 구매 (55 골드)", "hours": 0, "cost": 55,
     "desc": "MP +40.", "results": {"success": ch(["※ 마력 앰플 +1"], item="manaAmp")}},
    {"id": "buy_stab_m", "group": "out", "spot": "market", "label": "고순도 안정제 구매 (90 골드)", "hours": 0, "cost": 90,
     "desc": "과부하 -3, HP +25.", "results": {"success": ch(["※ 고순도 안정제 +1"], item="hiStab")}},
    {"id": "rumor_pay", "group": "out", "spot": "market", "if": {"noFlag": "clue_ledger"}, "label": "특급 소문 거래 · 100 골드 (1시간)", "hours": 1, "cost": 100,
     "desc": "핵심 단서 「검은 봉투 장부」.",
     "scenes": [{"lines": ["고은별이 계산기를 두드리다 고글을 이마 위로 올린다."]}],
     "results": {"success": ch(["고은별이 접힌 장부 사본을 내민다.", "※ 핵심 단서 「검은 봉투 장부」"],
                               flag="clue_ledger", item="ledger", rel={"go": 1},
                               memo={"t": "핵심 단서 「검은 봉투 장부」: 경매장에서 날짜 지워진 검은 봉투만 싹쓸이한 무리의 거래 장부 사본.", "imp": True})}},
    {"id": "rumor_talk", "group": "out", "spot": "market", "if": {"noFlag": "clue_ledger"}, "label": "특급 소문 거래 · 사정을 설명한다 (1시간, 판정 15)", "hours": 1,
     "stat": ["doc", "sense"], "dc": 15,
     "desc": "판정 보통 15. 성공하면 핵심 단서 「검은 봉투 장부」.",
     "scenes": [{"lines": ["고은별이 계산기를 내려놓고 턱을 괸다."]}],
     "results": {
         "success": ch(["고은별이 장부 사본을 건넨다.", "※ 핵심 단서 「검은 봉투 장부」"],
                       flag="clue_ledger", item="ledger", rel={"go": 1},
                       memo={"t": "핵심 단서 「검은 봉투 장부」: 경매장에서 날짜 지워진 검은 봉투만 싹쓸이한 무리의 거래 장부 사본.", "imp": True}),
         "fail": ch(["고은별이 고개를 젓는다. “그건 시세가 안 맞아요.”"])}},
    {"id": "talk_go", "group": "out", "spot": "market", "label": "고은별과 대화 (1시간)", "talk": "dt_go", "hours": 1,
     "desc": "정보상 겸 브로커.",
     "meet": ["― 유리 진열대 앞에 {partner}이(가) 서 있다.", MEET]},

    # ------------------------------------------------------------------ 외출: 다방 「종점」
    {"id": "dabang_tea", "group": "out", "spot": "dabang", "label": "따뜻한 차와 식사 (1시간, 20 골드)", "hours": 1, "cost": 20,
     "desc": "포만도 +50, MP +30, 과부하 -1.",
     "scenes": [{"lines": ["빗방울 맺힌 창문. 낡은 레코드판이 돈다. 진한 쌍화차와 버터 토스트가 나온다."]}],
     "results": {"success": ch(["※ 포만도 +50, MP +30, 과부하 -1"], food=50, mp=30, over=-1)},
     "meet": ["― 창가 자리에 {partner}이(가) 앉아 있다.", MEET]},
    {"id": "dabang_memo", "group": "out", "spot": "dabang", "label": "메모장 기록 (잠깐)", "hours": 0, "memoOpen": True,
     "desc": "자유 메모 작성 (메모 탭이 열린다).",
     "scenes": [{"lines": ["레코드판이 다음 곡으로 넘어간다."]}],
     "results": {"success": ch(["(메모 탭에 자유롭게 적으세요.)"])}},

    # ------------------------------------------------------------------ 헌터 일: 관리국 특별전략실
    {"id": "bureau_report", "group": "work", "spot": "bureau", "label": "공식 보고 (1시간)", "hours": 1,
     "desc": "지금까지 확인한 것을 관리국에 보고한다.",
     "scenes": [{"lines": ["특별전략실. 창밖으로 흰 탑. 보고서 서식이 화면에 뜬다."]}],
     "results": {"success": ch(["보고가 접수됐다."])}},
    {"id": "bureau_job", "group": "work", "spot": "bureau", "label": "C~B급 보조 의뢰 수주 (2시간)", "hours": 2, "stat": ["str", "mind"], "dc": 15,
     "desc": "80~120 골드. 판정 실패 시 HP -10.",
     "scenes": [{"lines": ["의뢰 게시판. 서울 곳곳의 C급·B급 잔류 게이트 보조 요청."]}],
     "results": {"success": ch(["의뢰 완료. ※ 120 골드"], gold=120),
                 "fail": ch(["의뢰는 마쳤지만 다쳤다. ※ 80 골드, HP -10"], gold=80, hp=-10)}},
    {"id": "bureau_persuade", "group": "work", "spot": "bureau", "if": {"flags": ["clue_cover", "clue_night"], "noFlag": "gotPermit"},
     "label": "차윤서 설득 (은폐 거래 서류 + 야간 이송 기록)", "hours": 1, "stat": ["doc", "mind"], "dc": 22,
     "desc": "두 서류를 함께 내밀며 논리적으로 설득한다 (판정 어려움 22). 성공하면 「차윤서의 비상 인가증」.",
     "scenes": [{"lines": ["차윤서가 두 서류를 나란히 놓고 오래 내려다본다."]}],
     "results": {"success": ch(["차윤서가 고개를 숙이고 인가증을 건넨다.", "※ 「차윤서의 비상 인가증」 (전투 지원 카드)"], item="permit", flag="gotPermit", rel={"cha": 1}),
                 "fail": ch(["차윤서는 침묵한다."])}},
    {"id": "talk_cha", "group": "work", "spot": "bureau", "label": "차윤서와 이야기한다 (1시간)", "talk": "dt_cha", "hours": 1,
     "desc": "특별전략실장."},

    # ------------------------------------------------------------------ 헌터 일: 마포 임시 지휘소
    {"id": "mapo_measure", "group": "work", "spot": "mapoCmd", "label": "전조 계측 지원 (2시간)", "hours": 2,
     "desc": "60 골드 + 침식 대비 + 강재호 신뢰도 +1.",
     "scenes": [{"lines": ["지휘소 모니터에 마포 지하의 파형이 흐른다. 무전이 짧게 오간다."]}],
     "results": {"success": ch(["※ 60 골드, 침식 -3% (침식 대비), 강재호 신뢰도 +1"], gold=60, ero=-3, rel={"kang": 1})},
     "meet": ["― 지휘소 천막 아래 {partner}이(가) 있다.", MEET]},
    {"id": "talk_kang", "group": "work", "spot": "mapoCmd", "label": "강재호와 이야기한다 (1시간)", "talk": "dt_kang", "hours": 1,
     "desc": "현장통제팀장."},

    # ------------------------------------------------------------------ 하루짜리 특별 일
    {"id": "gate_wet", "group": "work", "spot": "mapoGate", "days": [1], "if": {"noFlag": "wetClosed"},
     "label": "[1일차] D급 잔류 게이트 「젖은 우편물 창고」 (3시간)", "hours": 3, "stat": ["str", "mind"], "dc": 15,
     "desc": "전조 소동으로 열린 소규모 균열. 토벌 + 코어 제거 (근력/정신 판정 vs 15). 한 번 닫으면 다시 안 뜬다.",
     "scenes": [{"lines": ["마포 외곽. 무너진 창고 셔터 아래로 젖은 우편물이 흘러나온다. 균열 안쪽이 희미하게 빛난다."]}],
     "results": {"success": ch(["코어를 제거했다. 균열이 닫힌다.", "※ 120 골드, 마력 앰플 ×1, 강재호 신뢰도 +1"], gold=120, item="manaAmp", rel={"kang": 1}, flag="wetClosed"),
                 "fail": ch(["코어까지 닿지 못했다. 균열은 아직 열려 있다."])}},
    {"id": "gate_sub", "group": "work", "spot": "substation", "days": [4], "open": [9, 24], "if": {"noFlag": "substationClosed"},
     "label": "[돌발] B급 균열 · 서대문구 폐변전소", "hours": 3, "stat": ["str", "mind", "sense"], "dc": 22,
     "desc": "뉴스: “서대문구 폐변전소 지하, 4일 전부터 관측된 B급 균열 확장 — 전자기기 오작동 보고.” 직접 진입해 코어 제거 (판정 어려움 22). 방치하면 5장 시작 때 침식 +5%.",
     "scenes": [{"lines": ["서대문구 폐변전소. 철조망 너머 변압기들이 저 혼자 웅웅거린다. 지하로 내려가는 계단 끝이 보랏빛이다."]}],
     "results": {"success": ch(["코어 제거. 변전소의 웅웅거림이 멎는다.", "※ 180 골드, 진정제 ×2, 서울 시민 안전도 보너스"], gold=180, item=["sedative", "sedative"], flag="substationClosed"),
                 "fail": ch(["균열이 밀어낸다. 코어까지 닿지 못했다."], hp=-10)}},
]

# 집으로 부르거나 찾아가 문이 열리면 둘이 함께 고르는 것
together = [
    {"id": "t_meal", "label": "같이 밥을 먹는다", "hours": 2, "cook": ["kimchiStew", "doenjang", "kimchiRice", "gyeranmari", "springNoodle"],
     "desc": "집주인이 밥을 차린다 (요리 판정). 메뉴는 날마다 다르다.",
     "lines": ["식탁에 숟가락 두 개, 밥공기 두 개.", "(둘이 한 식탁에 앉았다. 무슨 이야기를 할지는 두 사람이 대화로 정한다.)"],
     "fx": {"hpFull": True}},
    {"id": "t_talk", "label": "차를 마시며 이야기한다", "hours": 1,
     "desc": "한 시간. 아무것도 안 해도 되는 시간.",
     "lines": ["주전자에 물이 끓는다. 머그컵 두 개.", "(무슨 이야기를 할지는 두 사람이 대화로 정한다.)"],
     "fx": {"mp": 10}},
    {"id": "t_review", "label": "단서를 같이 펼쳐 본다", "hours": 2,
     "desc": "각자 가진 기록을 탁자 위에 늘어놓는다. 무엇을 보여 줄지는 각자 정한다.",
     "lines": ["탁자 위에 종이 몇 장. 빨간 펜 하나.", "(무엇을 꺼내 보일지, 무슨 이야기를 할지는 두 사람이 대화로 정한다. 비밀은 비밀 칸의 ‘공개’ 버튼으로 털어놓을 수 있다.)"],
     "fx": {}},
]

from daily_npc import TALK_OPTIONS, ASKS  # noqa: E402

options.extend(TALK_OPTIONS)
for _o in options:
    if _o["id"] in ASKS:
        _o["ask"] = ASKS[_o["id"]]

daily = {
    "options": options,
    "together": together,
    "rotate": {},
    "review": REVIEW,
    "declined": ["답장이 온다. 오늘은 어렵다고."],
    "doorShut": ["초인종 소리가 집 안에서 울리다 멎는다.", "문은 열리지 않는다."],
    "slots": {"morning": 9, "afternoon": 14, "evening": 19},
}

# 고등급 게이트 무작위 이벤트는 이번 데모에 없다 (05의 돌발 B급은 위 gate_sub로 넣었다)
GATE_EVENTS = {"chance": 0, "list": []}
GATE_BOSSES = {}
