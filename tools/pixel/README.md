# 장면 그림 빠른 생성기

파이썬(numpy, Pillow)으로 410x102 픽셀 그림을 그린다. 게임 배너는 이걸 2배로 보여 준다.

```sh
cd tools/pixel && mkdir -p out && python3 bg77.py && python3 king.py
cp out/bg77.png ../../img/scenes/cathedral.png
cp out/king.png ../../img/bosses/king.png
```

- `pxlib.py`: 도형 채우기, 그라데이션, 노이즈 구름, 점광원, 번짐(bloom), 팔레트 고정과 디더링
- 장면 하나는 스크립트 하나. 새 장면은 기존 스크립트를 복사해서 고친다
