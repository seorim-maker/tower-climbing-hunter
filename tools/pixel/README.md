# 픽셀 그림 생성기

파이썬(numpy, Pillow)으로 게임의 모든 그림을 다시 그린다. 렌더는 몇 초.

```sh
cd tools/pixel
python3 scenes.py ../../img/scenes          # 장소 배경 36장 (410x102, 화면에선 2배)
python3 bosses.py ../../img/bosses          # 보스 5장 (서리 먹는 것, 흰 것, 불개, 흑기사, 막)
python3 people.py ../../img/portraits       # 두상 21명 (64x64)
python3 icons.py ../../img/items            # 소지품 아이콘 14개 (16x16)
python3 sheet.py OUTDIR sheet.png a b c     # 여러 장을 한 장에 모아 보기
```

- `kit.py`: 층별 테마(색과 시간대)와 배경 도구(하늘, 스카이라인, 거리, 방, 창문, 등불, 눈, 사람 실루엣)
  - 하란: 밤 / 77층 「종착역」: 눈 내리는 밤의 열차 (`snow77`) / 지상 막간·에필로그: 봄 낮
  - 78층 「마지막 노을」: 멈춘 노을 (`dusk78`), 마지막 장면만 첫 밤 (`night78`)
  - 79층 「앙코르」: 진홍과 금빛의 극장 실내 (`theatre`)
- `scenes.py`: 장소 하나에 함수 하나. 어느 장소가 어느 그림을 쓰는지는 js/game-ui.js의 SCENE_RULES. 노드에 `art`를 주고 PX_ART에 넣으면 장소 규칙보다 먼저 쓴다
- `face2.py` + `people.py`: 두상. 인물 하나는 사양 한 줄(피부, 머리 모양과 색, 눈, 표정, 옷). 대사의 이름이 js/game-ui.js의 FACES에 있으면 대사 옆에 뜬다
- `bosses.py`: 보스전 배너. 파일 이름이 보스 id와 같아야 하고 PX_BOSS에 넣는다
- `icons.py`: 문자 그림으로 그린 아이콘. 새 아이템은 ITEM_ICONS에 넣는다

이야기 데이터(data/*.json)는 `tools/story/*.py`로 만든다. `python3 check.py`가 링크·조건·도달 가능성을 검사한다.
