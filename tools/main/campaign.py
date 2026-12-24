"""본 게임 캠페인 → main/data/campaign.json. 1일째 = 2027년 3월 8일 월요일.
python3 campaign.py [c1,c2,...] (안 주면 만들어 둔 챕터 전부)"""
import json
import os
import sys
from h import DATA

HERE = os.path.dirname(os.path.abspath(__file__))
made = [f'c{i}' for i in range(1, 33) if os.path.exists(os.path.join(HERE, f'c{i}.py'))]
CH = sys.argv[1].split(',') if len(sys.argv) > 1 else made
camp = {
    "id": "main1",
    "title": "백층의 서약",
    "common": "common",
    "news": "news",
    "chapters": CH,
    "start": {"taeha": "t01", "hanryeong": "h01"},
    "calendar": {"m": 3, "d": 8, "wd": 0},
    "demo": "Part 1",
    "part1End": "c5_end",
}
json.dump(camp, open(os.path.join(DATA, 'campaign.json'), 'w'), ensure_ascii=False, indent=1)
print('campaign', CH)
