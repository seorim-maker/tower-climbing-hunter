# 장면 그림 빠른 생성기

파이썬(numpy, Pillow)으로 410x102 픽셀 그림을 그린다. 게임 배너는 이걸 2배로 보여 준다.

```sh
cd tools/pixel && mkdir -p out && python3 bg77.py && python3 king.py
cp out/bg77.png ../../img/scenes/cathedral.png
cp out/king.png ../../img/bosses/king.png
```

- `pxlib.py`: 도형 채우기, 그라데이션, 노이즈 구름, 점광원, 번짐(bloom), 팔레트 고정과 디더링
- 장면 하나는 스크립트 하나. 새 장면은 기존 스크립트를 복사해서 고친다

## 두상

```sh
cd tools/pixel && python3 portraits.py ../../img/portraits
```

- `face.py`: 64x64 두상 도우미(얼굴, 눈, 앞머리 그림자, 색 외곽선). 인물 하나는 `portraits.py` 안의 함수 하나

## 소지품 아이콘

```sh
cd tools/pixel && python3 icons.py ../../img/items
```

- 16x16 글자 지도로 그리고 외곽선은 자동. 화면에선 2배. 새 아이템은 ICONS에 한 줄 추가하고 js/game-ui.js의 ITEM_ICONS에 id를 넣는다
