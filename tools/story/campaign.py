"""data/campaign.json: 20차 새 데모 「백탑의 자물쇠와 검은 웃음」 Part 1 (1~6장).
1일째 = 2027년 4월 12일 월요일. Part 1 끝 = 6장 마지막 장면."""
import json, os, sys
CH = sys.argv[1].split(',') if len(sys.argv) > 1 else ['c1', 'c2', 'c3', 'c4', 'c5', 'c6']
camp = {
    "id": "demo20",
    "title": "탑을 등반하는 헌터",
    "common": "common",
    "chapters": CH,
    "start": {"minseok": "m01", "iheon": "i01"},
    "calendar": {"m": 4, "d": 12, "wd": 0},
    "demo": "백탑의 자물쇠와 검은 웃음 · Part 1",
    "part1End": "c6_end",
}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'campaign.json')
json.dump(camp, open(out, 'w'), ensure_ascii=False, indent=1)
print('campaign', CH)
