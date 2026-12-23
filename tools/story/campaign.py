"""data/campaign.json: 20차 새 데모 「백탑의 자물쇠와 검은 웃음」 Part 1 (1~6장) + Part 2 (7~12장, 22차~).
1일째 = 2027년 4월 12일 월요일. Part 1 끝 = 6장 마지막 장면(c6_end, 세이브를 받고 '계속'하면 7장).
Part 2 세이브 없이 시작하면 preset2(1~6장을 무난하게 지나온 상태)로 7장부터."""
import json, os, sys
CH = sys.argv[1].split(',') if len(sys.argv) > 1 else ['c1', 'c2', 'c3', 'c4', 'c5', 'c6']
camp = {
    "id": "demo20",
    "title": "탑을 등반하는 헌터",
    "common": "common",
    "chapters": CH,
    "start": {"minseok": "m01", "iheon": "i01"},
    "calendar": {"m": 4, "d": 12, "wd": 0},
    "demo": "백탑의 자물쇠와 검은 웃음 · Part 1~2",
    "part1End": "c6_end",
}
if 'c7' in CH:
    camp["part2"] = "c7_01"
    camp["preset2"] = {
        "note": "(1~6장을 무난하게 지나온 상태. 판도라의 밤은 조용히 끝났고, 서해 선원은 구했고, 카이로 사진은 넘기지 않았고, 아일랜드 등대에서 2년 전 기억이 돌아왔다.)",
        "clock": {"day": 52, "h": 1},
        "flags": ["c1_피해0", "c2_은폐", "송기철_7층", "마종수_정직", "잭슨_정보", "c3_서아_휴전", "c3_차트보류", "c3_회담",
                  "c4_선원구출", "c4_병저지", "c4_물음", "중국_우호", "c5_사진안줌", "c5_스튜", "c5_웨이브구출",
                  "c6_클레르구출", "c6_제1자물쇠", "c6_기억폭발", "c6_오태성잠적", "두사람_기억해금"],
        "rel": {"parkcm": 3, "daeun": 3, "songkc": 2, "jihye": 2, "yuri": 1, "jongsu": 2, "daesung": 2, "seoa": 2, "muhyuk": 1,
                "jackson": 2, "soha": 2, "amira": 3, "viktor": 2, "claire": 3, "dogyeom": 1},
        "vars": {"memory": 3},
        "secretsFrom": ["m01", "i01"],
        "by": {
            "minseok": {"gold": 1800, "items": {"tuneRing": 1, "logHalf": 1, "whiteShard": 1, "sampleKit": 1, "potion": 2},
                        "equip": {"acc": ["bufferWatch", None, None]},
                        "vars": {"att": 45, "seal": 1},
                        "know": ["watchLock", "signMatch", "yuriNote", "parkDrawer", "nyBurn", "elenaSigned", "shardTwo", "ohCairo"],
                        "memos": [{"t": "[프리셋] 판도라 옥션에서 회색 코트 습격조를 조용히 막았다. 곽진호의 코트 태그는 도이헌이 가지고 있다.", "imp": True},
                                  {"t": "[프리셋] 의료원 3층 검진 그래프(동기화 시 과부하 0.00%)는 서지혜가 사본을 보류했다. 그런데 그날 저녁 오태성이 단말기에서 무언가를 뽑아 갔다.", "imp": True},
                                  {"t": "[프리셋] 아일랜드 하우스 곶 등대: 2년 전 74층의 기억이 돌아왔다. 그날 그 흰 계단에서 목줄을 묶은 손이 내 손이었다.", "imp": True}]},
            "iheon": {"gold": 3200, "items": {"jinhoTag": 1, "potion": 2},
                      "equip": {"weapon": "mutedDagger"},
                      "vars": {"interest": 62},
                      "know": ["jinhoTag", "ohSmile", "stagePlan", "shardTwo"],
                      "memos": [{"t": "[프리셋] 판도라의 밤, 곽진호의 회색 코트 안쪽에서 태그를 뜯었다. ‘SEOUL T-74 / 2025 / 지원조’.", "imp": True},
                                {"t": "[프리셋] 아일랜드 하우스 곶 등대: 2년 전 74층 흰 계단에서 날 살린 사람이 이 감독관이었다.", "imp": True}]},
        },
    }
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'campaign.json')
json.dump(camp, open(out, 'w'), ensure_ascii=False, indent=1)
print('campaign', CH)
