# 픽셀 그림 생성기

파이썬(numpy, Pillow)으로 게임의 모든 그림을 다시 그린다. 렌더는 몇 초.

```sh
cd tools/pixel
python3 scenes.py ../../img/scenes          # 장소 배경 41장 (410x102, 화면에선 2배)
python3 bosses.py ../../img/bosses          # 보스 4장 (상복의 왕은 king.py)
python3 people.py ../../img/portraits       # 두상 29명 (64x64)
python3 icons.py ../../img/items            # 소지품 아이콘 (16x16)
```

- `kit.py`: 층별 테마(색과 시간대)와 배경 도구(하늘, 스카이라인, 거리, 방, 창문, 등불, 사람 실루엣)
  - 하란: 밤 / 77층: 노을 / 지상 막간1·에필로그: 봄 낮 / 막간3: 불꽃놀이 밤 / 78층: 비 오는 저녁
  - 79층: 파스텔 낮 / 80층: 낮섬 한낮, 밤섬 달밤 / 81층: 백야
- `scenes.py`: 장소 하나에 함수 하나. 어느 장소가 어느 그림을 쓰는지는 js/game-ui.js의 SCENE_RULES
- `face2.py` + `people.py`: 두상. 인물 하나는 사양 한 줄(피부, 머리 모양과 색, 눈, 표정, 옷). 대사의 이름이 js/game-ui.js의 FACES에 있으면 대사 옆에 뜬다
- `bg77.py`, `king.py`: 첫 견본 (77층 대성당 정문, 상복의 왕)
