# 픽셀 그림 생성기

파이썬(numpy, Pillow)으로 게임의 모든 그림을 다시 그린다. 렌더는 몇 초.

```sh
cd tools/pixel
python3 scenes.py ../../img/scenes          # 장소 배경 27장 (410x102, 화면에선 2배)
python3 bosses.py ../../img/bosses          # 보스 4장 (아귀 어미, 소금 목자, 문지기, 잠든 것의 그림자)
python3 people.py ../../img/portraits       # 두상 12명 (64x64)
python3 icons.py ../../img/items            # 소지품·음식 아이콘 32개 (16x16, 요리는 등급과 상관없이 한 장)
python3 sheet.py OUTDIR sheet.png a b c     # 여러 장을 한 장에 모아 보기
```

- `kit.py`: 장마다 테마(색과 시간대)와 배경 도구(하늘, 스카이라인, 거리, 방, 창문, 등불, 사람 실루엣)
  - 서울 3월 초: 낮 `march`, 밤 `marchnight`, 마지막 옥상만 저녁 `marchdusk`
  - 61층 소금 정원: 해 없는 흰 낮 `salt61` / 74층 끝없는 집: 꺼져 가는 전등과 보랏빛 눈꺼풀 `dream74`
- `scenes.py`: 장소 하나에 함수 하나. 어느 장소가 어느 그림을 쓰는지는 js/game-ui.js의 SCENE_RULES. 노드에 `art`를 주고 PX_ART에 넣으면 장소 규칙보다 먼저 쓴다
- `face2.py` + `people.py`: 두상. 인물 하나는 사양 한 줄(피부, 머리 모양과 색, 눈, 표정, 옷). 대사의 이름이 js/game-ui.js의 FACES에 있으면 대사 옆에 뜬다
- `bosses.py`: 보스전 배너. 파일 이름이 보스 id와 같아야 하고 PX_BOSS에 넣는다
- `icons.py`: 문자 그림으로 그린 아이콘. 새 아이템은 ITEM_ICONS에 넣는다

이야기 데이터(data/*.json)는 `tools/story/*.py`로 만든다. `python3 check.py`가 링크·조건·도달 가능성을 검사한다.
