# Scene kit: themes (one per floor: palette + time of day) and three builders (outdoor, street, room).
import numpy as np
from pxlib import Canvas, hexc
W, H = 410, 102
VX, VY = 205, 46

TH = {
 # 70층 하란: 늘 밤인 종착도시. 깊은 남색 + 호박색 등불
 'haran': dict(sky=[(0, '080e26'), (34, '17224e'), (64, '33427a'), (90, '4a5890')], glow=(300, 70, 'ffb070', .12), moon=(352, 14, 6), stars=70,
               cloud=('18204a', '3a4a86'), haze='33427a', amb=.62, ambc=(.8, .85, 1.1), lamp='ffb860', win='ffc070',
               b1='2c3458', b2='222844', b3='161c34', ground='232a44', wall='3c4262', wall2='2c3150', floor='3a3448', ceil='1c2038', trim='5a6490'),
 # 77층 흑종성: 끝나지 않는 노을. 진홍 + 보라
 'k77': dict(sky=[(0, '1d1838'), (22, '3a2350'), (44, '7a2f4e'), (62, 'c4513f'), (78, 'f0a05a'), (90, 'ffd08a')], glow=(205, 66, 'ff9a50', .5), moon=None, stars=30,
             cloud=('2b1d40', 'ff8a5a'), haze='d9705a', amb=.78, ambc=(.9, .78, 1.0), lamp='ffa858', win='ffb050',
             b1='3a3450', b2='2a2540', b3='181428', ground='2a2438', wall='3e3448', wall2='2c2436', floor='3a2a30', ceil='1c1424', trim='8a5a4a'),
 # 지상 서울(막간1, 에필로그): 맑은 봄 낮
 'seoul': dict(sky=[(0, '5a9ae0'), (40, '8cc0f0'), (75, 'd4ecfa'), (90, 'eef8ff')], glow=(90, 14, 'fffbe8', .25), moon=None, stars=0,
               cloud=('c8dcf0', 'ffffff'), haze='c8e0f4', amb=1.0, ambc=(1, 1, 1), lamp='ffe8b0', win='d8ecff',
               b1='b8b4b0', b2='9a96a0', b3='7a7888', ground='a8a4a0', wall='e8e2d6', wall2='cfc8ba', floor='b89070', ceil='f2eee6', trim='6a7aa8'),
 # 지상 서울 막간3: 불꽃놀이 밤
 'seoulnight': dict(sky=[(0, '0a1028'), (40, '1c2450'), (70, '3a3a6a'), (90, '5a4a70')], glow=(205, 60, 'ff9ac0', .15), moon=None, stars=40,
                    cloud=('1a2040', '6a5a90'), haze='4a4a7a', amb=.66, ambc=(.85, .85, 1.1), lamp='ffd090', win='ffe0a0',
                    b1='2a2c48', b2='20223a', b3='14162a', ground='22243a', wall='3a3c58', wall2='2c2e48', floor='3a3444', ceil='1c1e30', trim='6a70a0'),
 # 78층 해송 기숙학교: 비 오는 흐린 저녁. 회청록
 'school': dict(sky=[(0, '2a3436'), (40, '465452'), (75, '6a7670'), (90, '7a847c')], glow=(120, 60, 'a8b49a', .1), moon=None, stars=0,
                cloud=('323c3c', '5a6662'), haze='5e6a66', amb=.74, ambc=(.85, .95, .92), lamp='e8e4a0', win='d8d890', rain=True,
                b1='5a6660', b2='48524e', b3='343c3a', ground='3e4644', wall='7a8478', wall2='5e685e', floor='5a5244', ceil='4a524c', trim='3a4a48'),
 # 79층 라온: 지나치게 밝은 파스텔 낮
 'raon': dict(sky=[(0, 'ffb8d8'), (40, 'ffd4e4'), (75, 'fff0d0'), (90, 'fff8e8')], glow=(205, 30, 'fff8d0', .35), moon=None, stars=0,
              cloud=('ffe4f0', 'ffffff'), haze='ffe8f0', amb=1.0, ambc=(1, 1, 1), lamp='fff0b0', win='fff8e0',
              b1='f4a8c4', b2='a8e0d0', b3='ffe08a', ground='f0d8d0', wall='fff0f4', wall2='f4d8e4', floor='f0c8d4', ceil='fff8fa', trim='f080a8'),
 # 80층 낮섬: 한낮의 금빛 바다
 'day80': dict(sky=[(0, '4aa0e0'), (40, '8ccaf0'), (70, 'e0f0f0'), (90, 'fff4d8')], glow=(300, 12, 'ffffff', .35), moon=None, stars=0,
               cloud=('d8ecf8', 'ffffff'), haze='d8ecf4', amb=1.0, ambc=(1, 1, .96), lamp='fff0c0', win='e0f4ff', sea=('2a8ab0', '5ac0d8', 'c8f0f0'),
               b1='e8d8b8', b2='c8b890', b3='8a7a5a', ground='e8d4a0', wall='f4ecdc', wall2='dcd0b8', floor='b89068', ceil='f8f2e6', trim='c84a3a'),
 # 80층 밤섬: 달밤의 깊은 파랑
 'night80': dict(sky=[(0, '040a20'), (40, '0e1c48'), (70, '1e3266'), (90, '2a4078')], glow=(120, 16, 'c8d8ff', .2), moon=(120, 16, 9), stars=110,
                 cloud=('0e1838', '3a4a80'), haze='22346a', amb=.6, ambc=(.75, .85, 1.15), lamp='ffd890', win='ffe0a0', sea=('061430', '16306a', '8aa8e0'),
                 b1='2a3458', b2='1e2644', b3='121832', ground='2a3050', wall='36405e', wall2='283048', floor='2e2c3c', ceil='181e34', trim='5a6a9a'),
 # 77층 북행 제7열차: 눈 내리는 남색 밤 + 노란 객차 불빛. 실내는 낡은 나무와 놋쇠
 'snow77': dict(sky=[(0, '050a1c'), (36, '0c1636'), (70, '1c2a58'), (90, '2c3c6c')], glow=(205, 70, '8aa0e0', .12), moon=None, stars=12,
                cloud=('0c1430', '3a4a7a'), haze='2a3866', amb=.62, ambc=(.8, .88, 1.15), lamp='ffd080', win='ffd890', snow=True,
                b1='2a3052', b2='1e2442', b3='10142a', ground='b8c4e0', wall='6a3e34', wall2='4a2c28', floor='3a2a24', ceil='2a1c1a', trim='c8a060'),
 # 78층 노을골: 끝나지 않는 노을 (예전 k77 팔레트). 첫 밤은 night78
 'dusk78': dict(sky=[(0, '1d1838'), (22, '3a2350'), (44, '7a2f4e'), (62, 'c4513f'), (78, 'f0a05a'), (90, 'ffd08a')], glow=(205, 66, 'ff9a50', .5), moon=None, stars=20,
             cloud=('2b1d40', 'ff8a5a'), haze='d9705a', amb=.8, ambc=(.95, .8, 1.0), lamp='ffa858', win='ffb050',
             b1='3a3050', b2='2a2440', b3='181428', ground='4a3442', wall='c8a888', wall2='a08068', floor='6a4a3a', ceil='3a2a2a', trim='7a3a3a'),
 'night78': dict(sky=[(0, '06061a'), (34, '141438'), (66, '2a2a5a'), (90, '3a3a6a')], glow=(300, 70, 'c8d0ff', .15), moon=None, stars=170,
                 cloud=('101030', '3a3a6a'), haze='2a2a5a', amb=.58, ambc=(.8, .82, 1.15), lamp='ffc070', win='ffc878',
                 b1='22223e', b2='1a1a32', b3='101024', ground='1e2436', wall='3a3448', wall2='2a2638', floor='2a2230', ceil='181424', trim='4a3a5a'),
 # 79층 앙코르 극장: 진홍 벨벳 + 금박, 어두운 실내
 'theatre': dict(sky=[(0, '12060c'), (40, '2a0c18'), (75, '4a1422'), (90, '5a1a28')], glow=(205, 40, 'ffc870', .2), moon=None, stars=0,
                 cloud=('2a0c18', '5a1a28'), haze='3a0e1a', amb=.6, ambc=(1.05, .86, .8), lamp='ffd890', win='ffe0a0',
                 b1='3a0e18', b2='2a0a12', b3='16060a', ground='2a0e14', wall='6a1a26', wall2='4a1018', floor='3a1418', ceil='1e080c', trim='d8a848'),
 # 81층 대사냥제: 백야의 초원. 낮게 뜬 해, 연보라와 금빛
 'steppe': dict(sky=[(0, '9a96c8'), (36, 'c8c0e0'), (66, 'f0dcd0'), (82, 'ffe8c0')], glow=(80, 60, 'fff0c0', .4), moon=None, stars=8,
                cloud=('b0a8d0', 'fff0d8'), haze='e8d8d8', amb=.95, ambc=(1, .96, .94), lamp='ffc870', win='ffe0a0',
                b1='8a8aa8', b2='6a7a6a', b3='4a5a48', ground='9a9a5a', wall='c8b08a', wall2='a8906a', floor='8a6a4a', ceil='b89a72', trim='b03a3a'),
 # ===== 새 데모 (3월 서울 · 61층 · 74층) =====
 # 3월 초 서울 낮: 아직 꽃 없는 옅은 하늘, 맨가지
 'march': dict(sky=[(0, '6a9ad0'), (40, '9cc0e4'), (75, 'd8e6f0'), (90, 'eef2f4')], glow=(90, 14, 'fffbe8', .22), moon=None, stars=0,
               cloud=('c8d4e0', 'f4f8fc'), haze='ccd8e4', amb=1.0, ambc=(1, 1, 1), lamp='ffe8b0', win='d8ecff',
               b1='b4b0ac', b2='989aa4', b3='70727e', ground='a4a09c', wall='ece6da', wall2='d2cabc', floor='b89070', ceil='f4f0e8', trim='4d63ac'),
 # 3월 서울 밤
 'marchnight': dict(sky=[(0, '0a1028'), (40, '18224a'), (70, '2e3866'), (90, '444a78')], glow=(205, 70, 'ffb070', .12), moon=(330, 16, 5), stars=30,
                    cloud=('141c3c', '4a5288'), haze='3a4272', amb=.62, ambc=(.85, .85, 1.1), lamp='ffd090', win='ffe0a0',
                    b1='2a2e4a', b2='20243c', b3='14162a', ground='24263a', wall='4a4a62', wall2='3a3a52', floor='4a3e3e', ceil='22223a', trim='6a74a8'),
 # 옥상의 저녁
 'marchdusk': dict(sky=[(0, '3a3a78'), (30, '7a5a8a'), (56, 'e08a6a'), (78, 'ffc490'), (90, 'ffe4b8')], glow=(300, 66, 'ffb070', .45), moon=None, stars=6,
                   cloud=('6a4a7a', 'ffb090'), haze='e0a088', amb=.86, ambc=(1.0, .86, .82), lamp='ffc070', win='ffd090',
                   b1='5a4a6a', b2='4a3c5a', b3='2e2440', ground='6a5a6a', wall='c8a898', wall2='a88878', floor='7a6a6a', ceil='4a3a4a', trim='4d63ac'),
 # 61층 소금 정원: 해 없는 흰 하늘, 눈부신 소금. 연보라 그림자
 'salt61': dict(sky=[(0, 'b8b8d4'), (36, 'd8d6e8'), (70, 'f2f0f6'), (90, 'ffffff')], glow=(205, 40, 'ffffff', .3), moon=None, stars=0,
                cloud=('d0cee2', 'ffffff'), haze='e8e6f2', amb=1.02, ambc=(.98, .98, 1.04), lamp='fff4e0', win='ffffff',
                b1='c8c4dc', b2='a8a4c4', b3='7a76a0', ground='ecebf2', wall='b8a890', wall2='988870', floor='8a7a64', ceil='5a4a3a', trim='7a76a0'),
 # ===== 목요일의 손님 (4월 서울 · 68층 · 74층) =====
 # 4월 초 서울 낮: 벚꽃 핀 옅은 봄 하늘
 'april': dict(sky=[(0, '6aa0d8'), (40, 'a4c8ea'), (75, 'e6ecf2'), (90, 'f6f0f2')], glow=(90, 14, 'fffbe8', .24), moon=None, stars=0,
               cloud=('ccd8e4', 'f8f8fc'), haze='d4dce6', amb=1.0, ambc=(1, 1, 1), lamp='ffe8b0', win='d8ecff',
               b1='b4b0ae', b2='989aa6', b3='70727e', ground='a4a09c', wall='ece6da', wall2='d2cabc', floor='b89070', ceil='f4f0e8', trim='4d63ac'),
 # 이십 년 전 개탑일 밤: 서울 전체 정전, 지나치게 많은 별, 은빛
 'night20': dict(sky=[(0, '02040e'), (36, '0a1028'), (66, '18224a'), (90, '263256')], glow=(250, 70, 'e8ecff', .16), moon=None, stars=230,
                 cloud=('0a1028', '2a3660'), haze='1e2a50', amb=.5, ambc=(.8, .86, 1.15), lamp='e8ecff', win='1a2040',
                 b1='141a30', b2='101426', b3='0a0c1a', ground='161a2a', wall='2a3044', wall2='20263a', floor='2a2a36', ceil='14182a', trim='4a5478'),
 # 68층 비 내리는 우체국: 해 없는 회청색, 끝없는 비, 따뜻한 창구 불빛
 'rain68': dict(sky=[(0, '323c48'), (40, '4c5864'), (75, '6e7a82'), (90, '7e888e')], glow=(205, 50, 'c8d4dc', .08), moon=None, stars=0,
                cloud=('3a4450', '64707a'), haze='5e6a74', amb=.72, ambc=(.86, .94, 1.0), lamp='ffd890', win='ffd890', rain=True,
                b1='5a5e66', b2='464a54', b3='30343c', ground='3e444a', wall='8a7a68', wall2='6a5c4e', floor='5a4a3c', ceil='3a3028', trim='b83a32'),
 # ===== 편도 (13차: 73층 들판 · 74층 무게의 역) =====
 # 73층 추수가 끝난 들판: 낮게 깔린 늦은 오후 금빛, 짚 색 땅
 'field73': dict(sky=[(0, '6a8ab8'), (34, 'b8b8c0'), (62, 'f0c890'), (84, 'ffe0a8'), (90, 'fff0c8')], glow=(320, 62, 'ffd890', .45), moon=None, stars=0,
                 cloud=('c8a8a0', 'fff0d0'), haze='f0d0a0', amb=.94, ambc=(1.04, .96, .86), lamp='ffc870', win='ffd890',
                 b1='9a8a6a', b2='7a6a4a', b3='5a4a32', ground='c8a860', wall='a8804e', wall2='8a6440', floor='9a7a4a', ceil='5a4028', trim='8a4a2a'),
 # 74층 무게의 역: 해 없는 지하. 녹슨 놋쇠와 창백한 형광등, 청록 그림자
 'station74': dict(sky=[(0, '0a1414'), (40, '14201e'), (75, '1e2c2a'), (90, '263432')], glow=(205, 40, 'd8f0e0', .12), moon=None, stars=0,
                   cloud=('101a1a', '2a3a38'), haze='1e2c2a', amb=.62, ambc=(.86, 1.0, .96), lamp='e8f8e8', win='c8e8d8',
                   b1='2a3432', b2='1e2826', b3='121a18', ground='2a2e2a', wall='5a6a62', wall2='44524c', floor='3a3a34', ceil='1a2220', trim='b8904a'),
 # 74층 끝없는 집: 꺼져 가는 노란 전등, 바랜 벽지, 바깥은 감긴 눈꺼풀의 보라
 'dream74': dict(sky=[(0, '0e0618'), (30, '24103a'), (60, '4a1e50'), (90, '6a3060')], glow=(205, 30, 'c890ff', .2), moon=None, stars=0,
                 cloud=('1c0c2a', '5a2a60'), haze='3a1a44', amb=.5, ambc=(.95, .9, 1.0), lamp='e8d890', win='a870c8',
                 b1='2a1a34', b2='1e1228', b3='120a1a', ground='2a2030', wall='6a6448', wall2='4e4a36', floor='3e3026', ceil='1e1a16', trim='8a7a5a'),

 # ===== 판결이 나지 않는 도시 (14차: 11월 서울 · 청운동 게이트 · 74층) =====
 # 11월 초 서울 낮: 맑고 차가운 하늘, 낮게 뜬 해, 은행잎
 'nov': dict(sky=[(0, '5e8fc8'), (40, '93b8e0'), (75, 'd6e2ec'), (90, 'efe8dc')], glow=(330, 30, 'fff0d0', .3), moon=None, stars=0,
             cloud=('c4d0dc', 'f6f4f0'), haze='d0d8e2', amb=1.0, ambc=(1.02, 1, .96), lamp='ffe2a8', win='d8e8fa',
             b1='b0aca8', b2='94949e', b3='6c6e7a', ground='a49e96', wall='ebe4d8', wall2='d0c6b6', floor='a8865e', ceil='f2eee6', trim='5a6a96'),
 # 11월 저녁: 다섯 시 반에 지는 해. 주황에서 남색으로 빨리
 'novdusk': dict(sky=[(0, '2a3060'), (32, '5a4a78'), (58, 'c8705a'), (78, 'f0a868'), (90, 'f8d0a0')], glow=(70, 66, 'ffa060', .45), moon=None, stars=4,
                 cloud=('4a3c60', 'f09a70'), haze='c88878', amb=.84, ambc=(1.0, .86, .8), lamp='ffc070', win='ffd090',
                 b1='4e4460', b2='3e3652', b3='262036', ground='5a4c58', wall='b89c8c', wall2='98806e', floor='6a5a58', ceil='3a2e3a', trim='5a6a96'),
 # 11월 밤: 맑고 찬 밤. 탑 빛이 북쪽 하늘을 희게
 'novnight': dict(sky=[(0, '080c22'), (40, '141c40'), (70, '2a3260'), (90, '3c4270')], glow=(205, 70, 'e0e8ff', .14), moon=(360, 14, 5), stars=40,
                  cloud=('10183a', '3a4480'), haze='343c6c', amb=.62, ambc=(.85, .86, 1.1), lamp='ffd090', win='ffe0a0',
                  b1='282c48', b2='1e2238', b3='121428', ground='22263a', wall='4a4a60', wall2='3a3a50', floor='4a3e3c', ceil='20203a', trim='6a74a8'),
 # 청운동 게이트: 3년 전 무너지기 직전의 상가를 베낀 곳. 색이 다 빠진 사진. 잿빛, 형광등만 희다
 'ash': dict(sky=[(0, '2a2a2e'), (40, '3e3e42'), (75, '56565a'), (90, '606064')], glow=(205, 40, 'e8e8e8', .1), moon=None, stars=0,
             cloud=('343438', '5a5a5e'), haze='4a4a4e', amb=.7, ambc=(.96, .96, 1.0), lamp='f0f0e8', win='c8c8c4',
             b1='6a6a6c', b2='545456', b3='3a3a3c', ground='5a5a5a', wall='8a8a88', wall2='6e6e6c', floor='5e5c5a', ceil='3e3e40', trim='9a9a96'),
 # 74층 판결이 나지 않는 도시: 해 없는 은빛 하늘, 창백한 석회암, 흰 가면, 등불의 호박색
 'city74': dict(sky=[(0, '8a909c'), (40, 'aeb2ba'), (75, 'd2d2d4'), (90, 'e2e0dc')], glow=(205, 30, 'f4f2ec', .25), moon=None, stars=0,
                cloud=('a4a8b0', 'e8e8e8'), haze='c4c6ca', amb=.92, ambc=(.98, .98, 1.02), lamp='ffc468', win='ffd890',
                b1='c8c0b2', b2='aaa296', b3='847c72', ground='b8b0a2', wall='d8d0c0', wall2='bab2a2', floor='9a9282', ceil='6a6458', trim='4a4a52'),
 # 74층 밤: 꺼진 등불 자리로 검은 물결이 넘어온다. 거의 흑백, 등불만 호박색
 'city74n': dict(sky=[(0, '06060a'), (40, '101016'), (75, '1c1c24'), (90, '24242c')], glow=(205, 60, 'ffb050', .08), moon=None, stars=0,
                 cloud=('0e0e14', '2a2a32'), haze='1c1c24', amb=.5, ambc=(.9, .9, 1.0), lamp='ffb050', win='ffc070',
                 b1='3a3834', b2='2c2a28', b3='1a1918', ground='2a2826', wall='4a4640', wall2='3a3632', floor='2e2a26', ceil='141210', trim='1a1a20'),
 # ===== 탑의 만찬 Part 2 (17차: 카이로 · 망각의 모래미궁) =====
 # 12월 카이로 낮: 먼지 낀 옅은 하늘, 황토와 금빛
 'cairo': dict(sky=[(0, '7aa4c8'), (40, 'b4c8d4'), (72, 'ecdcbc'), (90, 'f6e8cc')], glow=(320, 22, 'fff4d8', .35), moon=None, stars=0,
               cloud=('d8ccb4', 'fff8ea'), haze='e8d8b8', amb=1.0, ambc=(1.04, 1, .92), lamp='ffd890', win='fff0c8',
               b1='c8a878', b2='aa8a60', b3='7a6040', ground='d8bc88', wall='e8d4b0', wall2='ccb48a', floor='a8805a', ceil='f0e2c8', trim='2a7a8a'),
 # 카이로 저녁: 모래 먼지가 노을을 짙게 만든다
 'cairodusk': dict(sky=[(0, '3a3a6a'), (30, '8a5a6a'), (56, 'e08a4a'), (78, 'ffb860'), (90, 'ffd890')], glow=(80, 64, 'ffa040', .5), moon=None, stars=4,
                   cloud=('7a4a5a', 'ffb070'), haze='e09a68', amb=.84, ambc=(1.04, .86, .76), lamp='ffc060', win='ffd080',
                   b1='6a4a4a', b2='543a3e', b3='34242a', ground='a8784e', wall='c8986a', wall2='a87a52', floor='6a4a32', ceil='3a2a22', trim='2a7a8a'),
 # 망각의 모래미궁: 해 없는 지하. 짙은 금빛 사암, 호박색 빛, 그림자는 검은 갈색
 'sand': dict(sky=[(0, '120c06'), (40, '24180c'), (75, '3a2814'), (90, '4a341a')], glow=(205, 40, 'ffd890', .15), moon=None, stars=0,
              cloud=('1e1408', '4a341a'), haze='3a2814', amb=.56, ambc=(1.06, .92, .74), lamp='ffc060', win='ffd890',
              b1='5a4428', b2='443220', b3='2a1e12', ground='7a5a34', wall='9a7a4a', wall2='7a5c36', floor='6a4e2e', ceil='2a1e10', trim='d8b060'),
 # ===== 18차 Part 3: 서울 12월 (첫눈 전, 낮게 깔린 회청색 구름) =====
 'dec': dict(sky=[(0, '7a8494'), (40, '9aa2ae'), (75, 'c4c8cc'), (90, 'd8d8d6')], glow=(300, 30, 'f4f0e6', .18), moon=None, stars=0,
             cloud=('8a92a0', 'd0d2d6'), haze='b8bcc2', amb=.94, ambc=(.98, 1, 1.04), lamp='ffd890', win='e0e6ee',
             b1='9a989a', b2='7e7e86', b3='585a66', ground='8e8a86', wall='d8d2c8', wall2='bcb4a8', floor='8a7860', ceil='e8e4de', trim='4a5a7e'),
 'decdusk': dict(sky=[(0, '3a3e54'), (36, '5a5a6e'), (62, '9a7a78'), (80, 'c89a84'), (90, 'd8b49a')], glow=(80, 62, 'ffb080', .3), moon=None, stars=0,
                 cloud=('4a4c60', 'b8928a'), haze='8a7c84', amb=.8, ambc=(1.0, .9, .88), lamp='ffc478', win='ffd498',
                 b1='4c4a5a', b2='3c3a4c', b3='282634', ground='5a5258', wall='a8968c', wall2='8a786e', floor='5e5250', ceil='3a3440', trim='4a5a7e'),
 'decnight': dict(sky=[(0, '0e1020'), (40, '1a1e34'), (70, '2c3048'), (90, '3a3c54')], glow=(205, 66, 'd8dcf0', .16), moon=None, stars=0,
                  cloud=('1c2034', '4a4e68'), haze='3a3e56', amb=.6, ambc=(.88, .88, 1.08), lamp='ffcc80', win='ffd898',
                  b1='2a2c40', b2='202234', b3='141626', ground='2a2a38', wall='4c4a5a', wall2='3a3848', floor='4a3e3a', ceil='1e1e30', trim='6a74a8'),
 # 첫눈 밤: 구름이 빛을 받아 보랏빛 회색, 눈
 'snownight': dict(sky=[(0, '1a1a2e'), (40, '2e2c44'), (70, '4a4660'), (90, '5c5872')], glow=(205, 40, 'f0e8ff', .2), moon=None, stars=0,
                   cloud=('2a2840', '6a6684'), haze='4e4a66', amb=.66, ambc=(.92, .9, 1.08), lamp='ffd080', win='ffe0a0', snow=True,
                   b1='2e2c42', b2='242236', b3='161626', ground='e4e6f0', wall='5a5868', wall2='484656', floor='4a4448', ceil='22202e', trim='8a84b0'),
 # ===== 19차 Part 4 =====
 # 가슴 안쪽 식탁: 작은 부엌, 창밖이 하얀 막
 'heart': dict(sky=[(0, 'f4f2ee'), (90, 'ffffff')], glow=(205, 40, 'fff4e0', .2), moon=None, stars=0,
               cloud=('f0eee8', 'ffffff'), haze='f4f0e8', amb=.82, ambc=(1.06, .98, .9), lamp='ffcc80', win='fff8e8',
               b1='5a4a40', b2='4a3c34', b3='2a2220', ground='6a5040', wall='c8a888', wall2='a88a6c', floor='6a4c36', ceil='4a3a30', trim='8a5a3a'),
 # 눈 계단: 구름 위 높은 하늘. 새벽은 분홍·금, 그림자는 청회색
 'stairsky': dict(sky=[(0, '3a5084'), (30, '6a84b4'), (58, 'c8b4c8'), (76, 'f4d4bc'), (90, 'fff0dc')], glow=(70, 70, 'ffe0b0', .4), moon=None, stars=0,
                  cloud=('c8c8dc', 'fff4ec'), haze='e0d8e4', amb=1.0, ambc=(1.0, .98, 1.04), lamp='ffd890', win='fff0d8',
                  b1='2a2a36', b2='20202c', b3='14141c', ground='f2f2f8', wall='1c1c26', wall2='14141c', floor='e8e8f0', ceil='2a2a36', trim='9aa4c8'),
 # 계단 끝 저녁·밤: 별이 많은 남보라
 'stairdusk': dict(sky=[(0, '141634'), (34, '2e2e5a'), (60, '6a5a84'), (78, 'd89a8a'), (90, 'f4c0a0')], glow=(330, 74, 'ffb090', .35), moon=None, stars=40,
                   cloud=('4a4a72', 'e8b0a0'), haze='7a6a8a', amb=.78, ambc=(.96, .9, 1.06), lamp='ffd080', win='ffe0b0',
                   b1='24243a', b2='1c1c30', b3='101020', ground='d8d8ec', wall='1c1c2a', wall2='14141e', floor='c8c8dc', ceil='1a1a28', trim='b8c0e0'),
 # 74층 거짓된 왕의 연회장: 끝없는 흰 대리석, 촛불 금빛, 천장은 어둠과 눈송이 샹들리에
 'feast74': dict(sky=[(0, '0c0a10'), (40, '18141c'), (75, '2a2228'), (90, '3a2e30')], glow=(205, 40, 'ffe0a0', .25), moon=None, stars=0,
                 cloud=('18141c', '3a2e30'), haze='2a2228', amb=.62, ambc=(1.08, .98, .86), lamp='ffd070', win='ffe8b0',
                 b1='3a3034', b2='2a2226', b3='161214', ground='e8e4e0', wall='d8d2cc', wall2='b8b0a8', floor='e4e0dc', ceil='0c0a10', trim='c8a050'),
 # ===== 20차 새 데모 「탑을 등반하는 헌터」 Part 1 =====
 # 4월 서울 밤 (강변): 옅은 남색, 벚꽃, 흰 탑 빛
 'aprilnight': dict(sky=[(0, '0c1230'), (40, '1a2452'), (70, '30386a'), (90, '464c7c')], glow=(205, 66, 'e8ecff', .16), moon=(80, 14, 5), stars=24,
                    cloud=('141c3c', '4a5288'), haze='3a4272', amb=.64, ambc=(.86, .86, 1.1), lamp='ffd8a0', win='ffe4b0',
                    b1='2a2e4a', b2='20243c', b3='14162a', ground='26283c', wall='4a4a62', wall2='3a3a52', floor='4a3e3e', ceil='22223a', trim='6a74a8'),
 # 5월 서해: 바다 안개 낮. 회청색 하늘, 짙은 청록 바다
 'seafog': dict(sky=[(0, '7a8c9c'), (40, 'a4b2bc'), (70, 'c8d0d4'), (90, 'd8dcdc')], glow=(120, 30, 'f4f4ec', .2), moon=None, stars=0,
                cloud=('a8b4bc', 'e4e8e8'), haze='c4ccd0', amb=.92, ambc=(.96, 1, 1.02), lamp='ffe0a8', win='e8f0f4', sea=('2a4a58', '4a6a76', 'a8bcc0'),
                b1='8a949c', b2='6e7880', b3='4a5258', ground='5a646a', wall='c8ccd0', wall2='a8aeb4', floor='6a7074', ceil='3a4044', trim='c83a3a'),
 # 쌍둥이 게이트 안: 끝없는 수면 거울, 은청색 안개
 'mirror': dict(sky=[(0, '4a6a8a'), (40, '7a98b4'), (70, 'b4c8d8'), (90, 'd8e4ec')], glow=(205, 40, 'f0f8ff', .3), moon=None, stars=0,
                cloud=('8aa4bc', 'e8f0f8'), haze='b8ccdc', amb=.94, ambc=(.94, 1, 1.06), lamp='c8f0ff', win='e0f4ff', sea=('6a8aa8', 'a4bcd0', 'e8f4fc'),
                b1='7a90a8', b2='5a7088', b3='3a4c60', ground='a4bccc', wall='8aa4bc', wall2='6a849c', floor='9ab4c8', ceil='4a6078', trim='e8f4ff'),
 # 서해 귀항 저녁
 'seadusk': dict(sky=[(0, '2a2e5a'), (30, '6a4a6e'), (56, 'd0705a'), (78, 'f4a86a'), (90, 'ffd49a')], glow=(70, 66, 'ffa060', .5), moon=None, stars=4,
                 cloud=('5a3e60', 'f0a070'), haze='d08a74', amb=.84, ambc=(1.0, .86, .8), lamp='ffc070', win='ffd090', sea=('2a2a44', '6a4a5a', 'f0a070'),
                 b1='4a3e54', b2='3a3046', b3='242030', ground='4a4048', wall='a89088', wall2='887068', floor='5a4a48', ceil='2a2230', trim='c83a3a'),
 # 콩고 경계선: 황토 낮, 남쪽 지평선이 붉다
 'congo': dict(sky=[(0, '8aa8c4'), (40, 'c4c4b8'), (64, 'e8c8a0'), (80, 'd88a6a'), (90, 'b85a4a')], glow=(300, 20, 'fff4d8', .35), moon=None, stars=0,
               cloud=('d8c8b0', 'fff4e4'), haze='e0b898', amb=1.0, ambc=(1.04, .98, .9), lamp='ffd890', win='fff0c8',
               b1='a88a68', b2='8a6c50', b3='5a4430', ground='c8a070', wall='d8c4a0', wall2='b8a07a', floor='9a7854', ceil='e8d8b8', trim='4a6a3a'),
 # 고대 공간 침식 게이트: 하늘도 땅도 붉은 모래
 'redrift': dict(sky=[(0, '3a0e0c'), (30, '6a1e16'), (60, 'a83a22'), (80, 'd8683a'), (90, 'e88a4a')], glow=(205, 30, 'ffb060', .4), moon=None, stars=0,
                 cloud=('5a1a14', 'c85a34'), haze='a83a24', amb=.8, ambc=(1.1, .86, .76), lamp='ffb060', win='ffc070',
                 b1='5a1a14', b2='42120e', b3='2a0a08', ground='b84a2a', wall='8a2a1a', wall2='6a1e14', floor='9a3a22', ceil='2a0a08', trim='f0c060'),
 # 브르타뉴 봉쇄선: 흐린 오후 바다 절벽, 거센 바람
 'brittany': dict(sky=[(0, '5a6878'), (40, '8a96a0'), (70, 'b8bec0'), (90, 'cccfcc')], glow=(80, 40, 'f0f0e8', .15), moon=None, stars=0,
                  cloud=('6a7682', 'd0d4d4'), haze='a8b0b4', amb=.88, ambc=(.96, 1, 1.02), lamp='ffe0a8', win='f0e8c8', sea=('2a3a48', '48606c', 'c0ccd0'),
                  b1='6a7068', b2='545a52', b3='3a3e38', ground='6a7a58', wall='8a8a84', wall2='6a6a66', floor='5a5854', ceil='3a3a38', trim='3a5aa8'),
 # 아일랜드 동기화 폐허: 비 없는 마른 황혼, 초록 덩굴 빛
 'ruin': dict(sky=[(0, '1a2a30'), (30, '2e4a48'), (58, '5a7a6a'), (80, 'a8b48a'), (90, 'd0c89a')], glow=(320, 60, 'd8f0b0', .3), moon=None, stars=6,
              cloud=('2a3c3c', '8aa888'), haze='6a8a78', amb=.78, ambc=(.9, 1.04, .94), lamp='ffe0a0', win='d8f0b0',
              b1='4a5450', b2='3a4440', b3='242c2a', ground='6a6a5a', wall='7a7a6e', wall2='5e5e54', floor='5a5448', ceil='2a2e2a', trim='5ad08a'),
 # 등대의 밤: 남색, 노란 등명기, 북쪽 초록빛
 'lighthouse': dict(sky=[(0, '060c1a'), (34, '0e1a34'), (64, '1a3048'), (90, '2a4a50')], glow=(205, 20, 'ffe8a0', .25), moon=None, stars=90,
                    cloud=('0e1a2c', '3a6a5a'), haze='1e3440', amb=.58, ambc=(.85, .95, 1.05), lamp='ffd870', win='ffe8a0', sea=('040a14', '0e2030', '5a8a7a'),
                    b1='1e2a34', b2='161e28', b3='0c1018', ground='2a2e30', wall='3a4048', wall2='2a3038', floor='3a3a3a', ceil='141820', trim='c8a050'),
 # ===== 20차 새 데모 Part 2 · 7장 (6월 장마 서울) =====
 # 브레스트 새벽 비: 회청 새벽, 지평선만 엷은 분홍
 'brestdawn': dict(sky=[(0, '2a3448'), (36, '4a566a'), (66, '7a8494'), (84, 'b8a8a8'), (90, 'c8b0a8')], glow=(60, 70, 'f0c0b0', .2), moon=None, stars=0,
                   cloud=('3a4456', '8a94a0'), haze='6a7484', amb=.7, ambc=(.9, .95, 1.06), lamp='ffd8a0', win='ffe0b0', rain=True,
                   b1='4a5260', b2='3a4250', b3='262c38', ground='3a4048', wall='6a7078', wall2='50565e', floor='4a4e54', ceil='2a2e36', trim='3a5aa8'),
 # 6월 서울 낮: 장마철 습한 흐린 하늘, 짙은 초록
 'june': dict(sky=[(0, '8a9cac'), (40, 'aab8c2'), (72, 'd2d8d8'), (90, 'e4e6e0')], glow=(120, 20, 'fffbe8', .22), moon=None, stars=0,
              cloud=('a4b0b8', 'eef0ec'), haze='c4ccce', amb=.96, ambc=(.98, 1, 1), lamp='ffe8b0', win='e0ecf0',
              b1='a8aaa8', b2='8c9098', b3='686c76', ground='8a8c8a', wall='e4e0d4', wall2='cac4b6', floor='a88a6a', ceil='eeeae2', trim='4d63ac'),
 # 6월 서울 비 오는 밤: 검푸른 하늘, 젖은 노란 가로등
 'junenight': dict(sky=[(0, '080c1c'), (40, '141c34'), (70, '24304a'), (90, '34405a')], glow=(205, 70, 'c8d0ff', .12), moon=None, stars=0,
                   cloud=('101828', '3a4660'), haze='2a3448', amb=.6, ambc=(.84, .9, 1.1), lamp='ffd890', win='ffe0a0', rain=True,
                   b1='262c40', b2='1c2234', b3='121624', ground='1e2232', wall='3a3e52', wall2='2c3042', floor='3a3638', ceil='1a1c2a', trim='5a6a9a'),
 # 6월 장마 저녁: 보랏빛 회색 구름 사이 주황 틈
 'junedusk': dict(sky=[(0, '3a3e5a'), (30, '6a6278'), (56, 'b8806a'), (76, 'e8a878'), (90, 'f4cc9c')], glow=(300, 64, 'ffb070', .38), moon=None, stars=0,
                  cloud=('5a5670', 'e8a888'), haze='b08a80', amb=.84, ambc=(1.0, .9, .86), lamp='ffc070', win='ffd090',
                  b1='5a5468', b2='48445a', b3='2e2c40', ground='5a5a62', wall='b8a49a', wall2='98847a', floor='6a6262', ceil='4a4050', trim='4d63ac'),
 # 22차 8장 · 6월 새벽 베이스캠프: 옅은 청회색, 강 위 분홍 틈
 'junedawn': dict(sky=[(0, '5a6a86'), (36, '8a96ac'), (64, 'c8bcc0'), (80, 'e8c8b8'), (90, 'f0d8c8')], glow=(90, 66, 'ffd8c0', .3), moon=None, stars=0,
                  cloud=('7a849c', 'e0c8c4'), haze='a8a8b4', amb=.82, ambc=(.96, .96, 1.04), lamp='ffe0b0', win='ffe8c8',
                  b1='7a7e8c', b2='646878', b3='4a4e5e', ground='6a6c74', wall='c8c4c0', wall2='a8a4a4', floor='7a7470', ceil='5a5a66', trim='3a5aa8'),
 # 8장 · 73층 구름 위 아침: 맑고 차가운 하늘, 발밑 구름 바다
 'sky73': dict(sky=[(0, '3a6aa8'), (34, '6a9ac8'), (60, 'a8c8e0'), (80, 'dce8f0'), (90, 'f0f4f8')], glow=(330, 18, 'fffbe8', .4), moon=None, stars=0,
               cloud=('c8d4e0', 'ffffff'), haze='b8cce0', amb=1.0, ambc=(1, 1, 1.02), lamp='ffe8c0', win='e8f0ff',
               b1='8a8e98', b2='70747e', b3='50545e', ground='8a8a8c', wall='e8e8ec', wall2='c8ccd4', floor='9a9aa0', ceil='e0e0e6', trim='3a5aa8'),
 # 8장 · 74층 백지의 정원: 종이 흰색, 연필 회색, 아주 옅은 먹. 하늘은 큰 종이의 뒷면
 'paper74': dict(sky=[(0, 'c8c4bc'), (40, 'dcd8d0'), (76, 'ece8e0'), (90, 'f2efe8')], glow=(205, 40, 'fffcf4', .25), moon=None, stars=0,
                 cloud=('d4d0c8', 'f4f2ec'), haze='e4e0d8', amb=.98, ambc=(1.0, .99, .97), lamp='fff4dc', win='fffaf0',
                 b1='b8b4ac', b2='a8a49c', b3='8a8680', ground='e2ded6', wall='e8e4dc', wall2='d0ccc4', floor='d8d4cc', ceil='c8c4bc', trim='6a6660'),
 # 8장 · 기억의 연극: 흑백 무대 (색이 빠진다)
 'stage74': dict(sky=[(0, '0c0c0c'), (40, '1a1a1a'), (76, '2a2a2a'), (90, '3a3a3a')], glow=(205, 30, 'f0f0f0', .3), moon=None, stars=0,
                 cloud=('202020', '404040'), haze='2a2a2a', amb=.55, ambc=(1, 1, 1), lamp='f4f4f4', win='e8e8e8',
                 b1='3a3a3a', b2='2a2a2a', b3='1a1a1a', ground='4a4a4a', wall='5a5a5a', wall2='3a3a3a', floor='6a6a6a', ceil='1a1a1a', trim='a0a0a0'),
 # 8장 · 74층 클리어 뒤: 종이에 색이 돈다. 6월의 파랑과 초록
 'garden74': dict(sky=[(0, '4a7ab8'), (36, '7aa4d0'), (66, 'b8d4e8'), (90, 'e8f0f0')], glow=(205, 30, 'fffbe8', .4), moon=None, stars=0,
                  cloud=('c8d8e8', 'ffffff'), haze='c8d8e0', amb=1.0, ambc=(1, 1, 1), lamp='fff0c8', win='fffaf0',
                  b1='8aa07a', b2='6a8a64', b3='4a6a4a', ground='c8d4b0', wall='e8e4dc', wall2='d0ccc4', floor='b8c4a0', ceil='c8c4bc', trim='6a6660'),
 # 8장 끝 ~ 9장 · 금 간 서울 하늘 (낮 / 저녁 / 밤). 금은 빛깔 없는 흰 줄
 'crackday': dict(sky=[(0, '6a8cb0'), (40, '94b0c8'), (72, 'c8d4dc'), (90, 'dce2e4')], glow=(205, 16, 'ffffff', .3), moon=None, stars=0,
                  cloud=('a8b4c0', 'eef0f2'), haze='b8c4cc', amb=.92, ambc=(.98, .99, 1.02), lamp='ffe8b0', win='e0ecf0',
                  b1='9a9ca0', b2='80848e', b3='5e626c', ground='84868a', wall='e0dcd4', wall2='c6c0b4', floor='a08a70', ceil='eae6de', trim='4d63ac'),
 'crackdusk': dict(sky=[(0, '3a3450'), (30, '6a5470'), (56, 'b87468'), (76, 'e89c70'), (90, 'f4c494')], glow=(300, 64, 'ffb070', .36), moon=None, stars=0,
                   cloud=('544a66', 'e89c80'), haze='a88078', amb=.82, ambc=(1.0, .9, .86), lamp='ffc070', win='ffd090',
                   b1='54506a', b2='44405a', b3='2c2a40', ground='585660', wall='b8a49a', wall2='98847a', floor='6a6262', ceil='4a4050', trim='4d63ac'),
 'gatenight': dict(sky=[(0, '0a0c1c'), (30, '1a2036'), (60, '2a3450'), (90, '343e5a')], glow=(205, 18, 'f4f8ff', .45), moon=None, stars=4,
                   cloud=('141a2e', '3a4866'), haze='2a3450', amb=.62, ambc=(.9, .94, 1.12), lamp='ffd890', win='ffe0a0',
                   b1='242c44', b2='1c2238', b3='121626', ground='1e2232', wall='3a3e52', wall2='2c3042', floor='3a383a', ceil='1a1c2a', trim='6a7aaa'),
 'tidewhite': dict(sky=[(0, 'f4f4f2'), (40, 'eceae6'), (70, 'd8d8dc'), (90, 'b8bcc8')], glow=(205, 10, 'ffffff', .5), moon=None, stars=0,
                   cloud=('e8e8ea', 'ffffff'), haze='d8dade', amb=.9, ambc=(1.0, 1.0, 1.02), lamp='ffffff', win='ffffff',
                   b1='8a8e9a', b2='6a6e7c', b3='4a4e5c', ground='5a5c66', wall='8a8c94', wall2='70727c', floor='6a6a70', ceil='9a9ca4', trim='b8bcc8'),
 # 11장 · 돌입하는 날의 회색 새벽 / 거짓 100층 회랑: 하얀 천장 아래 이어 붙인 세 기억 (붉은 땅 · 젖은 더블린 · 종이)
 'greydawn': dict(sky=[(0, '6a7484'), (34, '8c96a4'), (64, 'b4bac2'), (90, 'ccd0d4')], glow=(205, 20, 'f4f6fa', .3), moon=None, stars=0,
                  cloud=('7a8494', 'c4cad2'), haze='a4acb8', amb=.86, ambc=(.98, 1.0, 1.04), lamp='ffe0a8', win='ffe8b8',
                  b1='7a828e', b2='626a78', b3='464e5c', ground='8a9098', wall='c8ccd0', wall2='aab0b8', floor='8a7c70', ceil='d4d8dc', trim='6a6258'),
 'corrwhite': dict(sky=[(0, 'f6f5f2'), (40, 'eeece8'), (76, 'dedcd8'), (90, 'd0ceca')], glow=(205, 20, 'ffffff', .4), moon=None, stars=0,
                   cloud=('e6e4e0', 'ffffff'), haze='e2e0dc', amb=.94, ambc=(1.0, 1.0, 1.0), lamp='fff8e8', win='ffffff',
                   b1='b8b6b0', b2='9c9a96', b3='74726e', ground='d8d6d0', wall='e8e6e0', wall2='d0cec8', floor='d4d2cc', ceil='f4f2ee', trim='8a8680'),
 'corrred': dict(sky=[(0, 'f2ece6'), (22, 'e8b8a0'), (50, 'c86a4a'), (76, 'a8462e'), (90, '9a3c26')], glow=(205, 60, 'ff9a6a', .25), moon=None, stars=0,
                 cloud=('b85a3e', 'e8a080'), haze='c87a5a', amb=.86, ambc=(1.05, .95, .9), lamp='ffd090', win='ffb070',
                 b1='8a4630', b2='6e3424', b3='4a2218', ground='9a4a30', wall='a85a3e', wall2='8a4630', floor='9a4a30', ceil='f2ece6', trim='6a3422'),
 'corrdublin': dict(sky=[(0, 'ecebe6'), (20, 'a8b0ae'), (54, '8a9694'), (90, '9aa6a2')], glow=(205, 20, 'e8f0ec', .2), moon=None, stars=0,
                    cloud=('7a8684', 'a8b2ae'), haze='94a09c', amb=.74, ambc=(.96, 1.02, 1.0), lamp='ffd890', win='ffd078',
                    b1='7a6a5e', b2='5e524a', b3='3e3834', ground='6a706c', wall='8a7a6a', wall2='6e6256', floor='5a5e5a', ceil='4a4640', trim='4a6a5a', rain=1),
 # 12장 · 새벽의 여백 (하양과 옅은 남보라) / 일곱 기둥의 교차점 (별이 있는 남색) / 귀임하는 저녁 / 늦가을 / 흑백
 'margin': dict(sky=[(0, 'eef0f8'), (40, 'e6e8f4'), (70, 'dcdff0'), (90, 'd2d6ea')], glow=(205, 30, 'ffffff', .4), moon=None, stars=0,
                cloud=('e2e4f0', 'ffffff'), haze='e4e6f2', amb=.96, ambc=(.99, .99, 1.03), lamp='fff4dc', win='ffffff',
                b1='b0b4cc', b2='9296b4', b3='5e628a', ground='e6e8f2', wall='eceef6', wall2='d6d9ea', floor='dfe2ee', ceil='f4f5fb', trim='7a80a8'),
 'cross': dict(sky=[(0, '0e1230'), (40, '1a2150'), (70, '2c3a78'), (90, '4a62a8')], glow=(205, 24, 'dfe6ff', .3), moon=None, stars=90,
               cloud=('1a2148', '4a5a94'), haze='2c3a78', amb=.92, ambc=(.96, .98, 1.08), lamp='fff0c8', win='ffe8b0',
               b1='5a6aa4', b2='3c4a84', b3='1e2654', ground='c8cde2', wall='dfe3f2', wall2='b4badA', floor='c8cde2', ceil='1a2150', trim='8a94c4'),
 'homecoming': dict(sky=[(0, '4a7ab8'), (34, '8ab0d8'), (58, 'f4d8b0'), (80, 'ffc890'), (90, 'ffd8a8')], glow=(300, 52, 'fff0c8', .5), moon=None, stars=0,
                    cloud=('d8b8a8', 'fff4e0'), haze='f0d0b0', amb=.96, ambc=(1.03, .98, .93), lamp='ffe0a0', win='ffe8b8',
                    b1='a89088', b2='8a7672', b3='5a4e56', ground='a89a90', wall='e0d4c8', wall2='c0b2a6', floor='a08e80', ceil='ece2d8', trim='6a5e6a'),
 'autumn': dict(sky=[(0, '5a90c8'), (40, '9ac0de'), (72, 'dce6e4'), (90, 'f0ead8')], glow=(90, 26, 'fff4d8', .35), moon=None, stars=0,
                cloud=('d0d8e0', 'ffffff'), haze='d8dcd4', amb=.96, ambc=(1.02, .99, .95), lamp='ffe4a8', win='ffeec8',
                b1='b09a84', b2='94806e', b3='64564e', ground='a89c8a', wall='e4d8c4', wall2='c8b8a0', floor='a8886a', ceil='f0e8da', trim='8a6a4a'),
 'autumneve': dict(sky=[(0, '10142c'), (34, '1e2648'), (62, '3a3e64'), (90, '5e5470')], glow=(205, 20, 'dfe6ff', .25), moon=None, stars=46,
                   cloud=('1a1e3a', '4a4a6e'), haze='34365a', amb=.6, ambc=(1.0, .95, 1.0), lamp='ffd48a', win='ffd890',
                   b1='4a4258', b2='383248', b3='221e30', ground='3e3a48', wall='b89a7c', wall2='967a60', floor='7e5e46', ceil='6a5644', trim='6a4a34'),
 'mono': dict(sky=[(0, '1c1c1e'), (34, '56565a'), (66, 'b0b0b4'), (90, 'e6e6e8')], glow=(205, 60, 'ffffff', .35), moon=None, stars=0,
              cloud=('3a3a3e', 'c8c8cc'), haze='9a9a9e', amb=.92, ambc=(1.0, 1.0, 1.0), lamp='ffffff', win='ffffff',
              b1='6e6e72', b2='4a4a4e', b3='1e1e20', ground='8a8a8e', wall='d8d8dc', wall2='a8a8ac', floor='5a5a5e', ceil='ececee', trim='2a2a2c'),
 # 10장 · 정상회담의 7월 아침 (맑은 파랑 + 흰 대리석) / 뉴욕 탑 78층 (붉은 하늘의 폐허) / 맨해튼의 아침 (구리빛)
 'summitday': dict(sky=[(0, '4a86c4'), (40, '86b6e0'), (74, 'cfe4f0'), (90, 'e8f2f6')], glow=(205, 14, 'ffffff', .3), moon=None, stars=0,
                   cloud=('b8cce0', 'fafcff'), haze='c4d8e6', amb=.96, ambc=(1.0, 1.0, 1.01), lamp='ffecc0', win='e0f0fa',
                   b1='a4aab4', b2='8890a0', b3='646c7e', ground='b0b4bc', wall='eef0f4', wall2='d4d8e2', floor='c8ccd8', ceil='f4f6fa', trim='3a5a9a'),
 'ny78red': dict(sky=[(0, '1c0c14'), (28, '4a141c'), (58, '9a2c24'), (78, 'd0603a'), (90, 'e88a54')], glow=(205, 30, 'ff6a40', .35), moon=None, stars=0,
                 cloud=('2a0e16', 'c0482e'), haze='8a3228', amb=.72, ambc=(1.1, .84, .8), lamp='ffd070', win='ffb060',
                 b1='4a2a30', b2='341c24', b3='1c1016', ground='3a2228', wall='6a4a48', wall2='503634', floor='4a3230', ceil='2a1820', trim='a86a4a'),
 'nymorning': dict(sky=[(0, '6a94c4'), (34, 'a8c0d4'), (62, 'f0d4b0'), (82, 'ffdca0'), (90, 'ffe8c4')], glow=(300, 44, 'fff0c8', .5), moon=None, stars=0,
                   cloud=('c0b8b8', 'fff0d8'), haze='e8d0b8', amb=.94, ambc=(1.02, .97, .92), lamp='ffe0a0', win='ffe8b8',
                   b1='a08a80', b2='82706c', b3='5a4e52', ground='8a7a74', wall='d8ccc0', wall2='b8aca2', floor='8a7a70', ceil='e4dcd2', trim='6a5a54'),
 'cracknight': dict(sky=[(0, '06081a'), (40, '101830'), (70, '1e2a44'), (90, '2c3854')], glow=(205, 20, 'e8f0ff', .22), moon=None, stars=8,
                    cloud=('0e1426', '30405a'), haze='243048', amb=.58, ambc=(.86, .9, 1.1), lamp='ffd890', win='ffe0a0',
                    b1='222a40', b2='1a2034', b3='101422', ground='1c2030', wall='383c50', wall2='2a2e40', floor='363436', ceil='181a28', trim='5a6a9a'),
}

class Scene(Canvas):
    def __init__(s, theme, seed=1):
        super().__init__(W, H, seed); s.t = TH[theme]; s.lamps = []
    def C(s, k): return hexc(s.t[k]) if k in s.t else hexc(k)
    def mix(s, a, b, t): return s.C(a) * (1 - t) + s.C(b) * t

    # ---------- sky
    def sky(s, horizon=70, clouds=True, cloud_y=(26, 48)):
        t = s.t
        s.fill(np.ones((H, W), bool), s.vgrad([(y, hexc(c)) for y, c in t['sky']]), lit=False)
        gx, gy, gc, gk = t['glow']
        d = np.sqrt((s.X - gx) ** 2 + ((s.Y - gy) * 1.6) ** 2)
        s.rgb += (np.clip(1 - d / 170, 0, 1) ** 2)[..., None] * hexc(gc) * gk
        for _ in range(t['stars']):
            x, y = s.rng.integers(0, W), s.rng.integers(0, 40)
            s.rgb[y, x] = s.rgb[y, x] * .4 + hexc('e0e4ff') * s.rng.uniform(.3, .8)
        if t['moon']:
            mx, my, mr = t['moon']
            s.rgb += (np.clip(1 - np.hypot(s.X - mx, s.Y - my) / (mr * 4), 0, 1) ** 2)[..., None] * hexc('a0b0e0') * .4
            s.glowfill(s.disc(mx, my, mr), hexc('f4f0e0'), .5); s.fill(s.disc(mx + 2, my - 1, mr * .35), hexc('d8d4c8'), .6, lit=False)
        if clouds:
            n = s.noise(70, 7, 4, seed=s.rng.integers(99))
            band = np.exp(-((s.Y - cloud_y[0]) / 12) ** 2) + .7 * np.exp(-((s.Y - cloud_y[1]) / 6) ** 2)
            dens = (n - .52) * 3 * band; cl = np.clip(dens, 0, 1)
            under = np.clip((dens - np.roll(dens, -2, 0)) * 3, 0, 1)
            col = s.C(s.t['cloud'][0]) * (1 - under[..., None]) + s.C(s.t['cloud'][1]) * under[..., None]
            s.fill(cl > .08, col, np.clip(cl * 2.2, 0, .9), lit=False)

    def haze(s, k): return lambda col: s.C(col) * (1 - k) + s.C('haze') * k

    def skyline(s, base, top, seed, haze=.5, color='b2', spires=.2, wins=0, rim=None, x0=0, x1=W, roofs=True):
        r = np.random.default_rng(seed); pts = [(x0, H)]; x = x0
        while x < x1:
            w = r.integers(6, 18); h = r.integers(top, base)
            if roofs and r.random() < .45: pts += [(x, h + 4), (x + w / 2, h), (x + w, h + 4)]
            else: pts += [(x, h), (x + w, h)]
            if r.random() < spires: sx = x + w / 2; pts += [(sx - 1.5, h), (sx, h - r.integers(6, 14)), (sx + 1.5, h)]
            x += w
        pts += [(x1, H)]; m = s.poly(pts)
        s.fill(m, s.haze(haze)(color), lit=False)
        if rim: s.rim(m, 0, 1, s.C(rim), .5)
        for _ in range(wins):
            x, y = r.integers(x0, x1), r.integers(top, H)
            if m[min(y, H - 1), min(x, W - 1)] and m[max(y - 3, 0), min(x, W - 1)]:
                s.glowfill(s.rect(x, y, x + 1, y + 1 + (r.random() < .4)), s.C('win') * (1 - haze * .5), .45)
        return m

    def ground(s, y, color='ground', tex=True):
        m = s.rect(0, y, W, H); s.fill(m, s.C(color))
        if tex: s.fill(m & (s.noise(6, 2, 2, seed=4) > .62), s.C(color) * 1.18, .8)
        return m

    def sea(s, y):
        a, b, c = s.t['sea']; m = s.rect(0, y, W, H)
        s.fill(m, s.vgrad([(y, hexc(b)), (H, hexc(a))]), lit=False)
        n = s.noise(12, 1.5, 2, seed=7)
        s.fill(m & (n > .62) & (s.Y % 2 == 0), hexc(c), .55, lit=False)
        return m

    def rain(s, k=.35):
        for _ in range(260):
            x, y = s.rng.integers(0, W), s.rng.integers(0, H)
            s.fill(s.line([(x, y), (x - 1, y + 4)]), hexc('b8c8c4'), k, lit=False)

    def snow(s, n=420, k=.8):
        for _ in range(n):
            x, y = s.rng.integers(0, W), s.rng.integers(0, H)
            big = s.rng.random() < .18
            s.fill(s.rect(x, y, x + 1 + big, y + 1 + big), hexc('eef2ff'), k * s.rng.uniform(.5, 1), lit=False)

    def lamp(s, x, y, r=30, k=1.0, post=True, scale=1.0, col=None):
        col = s.C(col or 'lamp')
        if post:
            s.fill(s.rect(x - .5 * scale, y, x + .5 * scale + 1, y + 22 * scale), s.C('b3'))
            s.fill(s.rect(x - 1.5 * scale, y - 4 * scale, x + 1.5 * scale + 1, y), s.C('b3'))
        s.glowfill(s.rect(x - scale, y - 3 * scale, x + scale + 1, y - scale + 1), col, 1.2)
        s.lamps.append((x, y - 2 * scale, r, col, k))

    def people(s, spots, col='0c0a12', carry=None):
        for x, y, sc in spots:
            b = s.poly([(x - 2 * sc, y), (x - 1.5 * sc, y - 6 * sc), (x - .8 * sc, y - 7 * sc), (x, y - 8.5 * sc), (x + .8 * sc, y - 7 * sc), (x + 1.5 * sc, y - 6 * sc), (x + 2 * sc, y)])
            s.fill(b | s.disc(x, y - 8.5 * sc, 1.3 * sc), hexc(col))

    def finish(s, path, amb_mul=1.0, bloom=(7, .5, 2, .5), ncolors=72):
        s.light(s.lamps, ambient=s.t['amb'] * amb_mul, ambient_col=s.t['ambc'])
        s.bloom(*bloom)
        if s.t.get('rain') and not getattr(s, 'indoor', False): s.rain()
        if s.t.get('snow') and not getattr(s, 'indoor', False) and not getattr(s, 'nosnow', False): s.snow()
        return s.save(path, ncolors=ncolors)

    # ---------- room in one-point perspective
    def room(s, bx0=118, by0=12, bx1=292, by1=72, wall=None, floor_kind='planks', windows=3, win_y=(20, 52), win_kind='arch'):
        wall = wall or 'wall'
        L = s.poly([(0, 0), (bx0, by0), (bx0, by1), (0, H)]); R = s.poly([(W, 0), (bx1, by0), (bx1, by1), (W, H)])
        Cm = s.poly([(0, 0), (W, 0), (bx1, by0), (bx0, by0)]); F = s.poly([(0, H), (bx0, by1), (bx1, by1), (W, H)])
        B = s.rect(bx0, by0, bx1 + 1, by1 + 1)
        s.fill(B, s.C(wall)); s.fill(L, s.C('wall2')); s.fill(R, s.C('wall2') * .85); s.fill(Cm, s.C('ceil')); s.fill(F, s.C('floor'))
        s.fill(B & (s.Y > by1 - 6), s.C('trim'), .5)
        s.fill((L | R) & (s.X.astype(int) % 14 == 0), s.C('wall2') * .9, .6); s.indoor = True
        # floor pattern
        if floor_kind == 'planks':
            for k in range(-20, 21):
                s.fill(s.line([(VX + k * 4.4, by1), (VX + k * 26, H)]) & F, s.C('floor') * .72, .8)
        elif floor_kind == 'tiles':
            u = (s.X - VX) / np.maximum(s.Y - VY, 1) * 9; v = 110 / np.maximum(s.Y - VY, 1)
            s.fill(F & ((np.floor(u) + np.floor(v * 2)) % 2 == 0), s.C('floor') * 1.18, .9)
        elif floor_kind == 'carpet':
            s.fill(F & (np.abs(s.X - VX) < (s.Y - VY) * 1.2), s.C('trim') * .8, .9)
        s.fill(s.line([(bx0, by1), (bx1, by1)]), s.C('floor') * .5)
        s.fill(s.line([(0, 0), (bx0, by0)]) | s.line([(W, 0), (bx1, by0)]) | s.line([(0, H), (bx0, by1)]) | s.line([(W, H), (bx1, by1)]), s.C('ceil') * .7, .7)
        s.wins = []
        if windows:
            span = (bx1 - bx0) / windows
            for i in range(windows):
                cx = bx0 + span * (i + .5); w = min(span * .5, 22)
                s.window(cx - w / 2, win_y[0], cx + w / 2, win_y[1], win_kind)
        s.box = (bx0, by0, bx1, by1, L, R, F)
        return s

    def window(s, x0, y0, x1, y1, kind='arch', city=True):
        if kind == 'arch':
            m = s.poly([(x0, y1), (x0, y0 + (x1 - x0) / 2), ((x0 + x1) / 2, y0), (x1, y0 + (x1 - x0) / 2), (x1, y1)])
        elif kind == 'round':
            m = s.rect(x0, y0 + (x1 - x0) / 2, x1, y1) | s.disc((x0 + x1) / 2, y0 + (x1 - x0) / 2, (x1 - x0) / 2)
        else:
            m = s.rect(x0, y0, x1, y1)
        sky = s.vgrad([(y0, hexc(s.t['sky'][1][1])), (y1, hexc(s.t['sky'][-2][1]))])
        s.fill(m, sky, lit=False)
        s.emis = np.where(m[..., None], sky * .25, s.emis)
        if city:
            r = np.random.default_rng(int(x0)); xs = np.arange(int(x0), int(x1) + 1)
            for x in xs:
                hgt = y1 - r.integers(2, max(3, int((y1 - y0) * .35)))
                s.fill(m & (s.X == x) & (s.Y >= hgt), s.haze(.4)('b2'), lit=False)
        fr = s.C('trim') * .6
        s.fill(s.rect((x0 + x1) / 2 - .5, y0, (x0 + x1) / 2 + .5, y1) & m, fr, lit=False)
        s.fill(s.rect(x0, (y0 + y1) / 2, x1, (y0 + y1) / 2 + 1) & m, fr, lit=False)
        edge = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1))
        s.fill(edge, fr * .8, lit=False)
        # light falling on the floor below
        bx0, by0, bx1, by1 = getattr(s, 'box', (118, 12, 292, 72, None, None, None))[:4]
        p = s.poly([(x0, by1), (x1, by1), (x1 + (x1 - VX) * .5 + 6, by1 + 18), (x0 + (x0 - VX) * .5 - 6, by1 + 18)])
        s.rgb += (p * .12)[..., None] * hexc(s.t['sky'][-1][1])
        s.wins.append((x0, y0, x1, y1))
        return m

    def pendant(s, x, y, len_=8, r=36, k=.8):
        s.fill(s.line([(x, 0), (x, y)]), s.C('ceil') * .5)
        s.fill(s.poly([(x - 3, y + 2), (x + 3, y + 2), (x + 1.5, y), (x - 1.5, y)]), s.C('b3'))
        s.glowfill(s.rect(x - 1, y + 2, x + 2, y + 3), s.C('lamp'), 1.1)
        s.lamps.append((x, y + 3, r, s.C('lamp'), k))

    def shelves(s, side, color='6a4a3a', books=True):
        bx0, by0, bx1, by1 = s.box[:4]
        for k in range(5):
            t0, t1 = k / 5, (k + .8) / 5
            if side < 0:
                xa, xb = t0 * bx0, t1 * bx0
                ya0, ya1 = by0 * t0 + 4 * (1 - t0), by1 * t0 + H * (1 - t0)
                yb0, yb1 = by0 * t1 + 4 * (1 - t1), by1 * t1 + H * (1 - t1)
            else:
                xa, xb = W - t0 * (W - bx1), W - t1 * (W - bx1)
                ya0, ya1 = by0 * t0 + 4 * (1 - t0), by1 * t0 + H * (1 - t0)
                yb0, yb1 = by0 * t1 + 4 * (1 - t1), by1 * t1 + H * (1 - t1)
            m = s.poly([(xa, ya0), (xb, yb0), (xb, yb1), (xa, ya1)]); s.fill(m, hexc(color))
            if books:
                n = s.noise(1.2, 30, 1, seed=k + (side > 0) * 9)
                rows = ((s.Y - ya0) / max(1, (ya1 - ya0)) * 6) % 1
                bk = m & (rows > .2) & (rows < .9)
                pal = [hexc('8a3a3a'), hexc('3a4a7a'), hexc('6a6a3a'), hexc('d8cfb8'), hexc('3a2a2a')]
                for i, c in enumerate(pal):
                    s.fill(bk & (n >= i / 5) & (n < (i + 1) / 5), c * .85)

    def desk_row(s, n, y, w, h, color='6a5040', top=None, gap=1.0):
        top = top or color
        for i in range(n):
            x = VX + (i - (n - 1) / 2) * w * (1 + gap)
            s.fill(s.rect(x - w / 2, y, x + w / 2, y + h), hexc(color))
            s.fill(s.rect(x - w / 2, y, x + w / 2, y + 1.5), hexc(top) * 1.3)
            s.fill(s.rect(x - w / 2 + 1, y + h, x - w / 2 + 2, y + h + 3) | s.rect(x + w / 2 - 2, y + h, x + w / 2 - 1, y + h + 3), hexc(color) * .6)

    # ---------- street in one-point perspective
    def street(s, side_h=(70, 14), wins=.5, banners=None, signs=None, road='ground', awnings=None):
        s.sky(); s.skyline(66, 40, 3, haze=.55, color='b1', x0=150, x1=260, wins=12)
        GX = 150; GY = 70
        top = lambda d, j: (2 + j) + d * (30 - (2 + j)) / GX
        bot = lambda d: H - d * (H - GY) / GX
        for sgn in (-1, 1):
            r = np.random.default_rng(10 + sgn); x = 0; segs = []
            while x < GX - 4:
                w = max(5, r.integers(18, 40) * (1 - x / 190)); segs.append((x, min(GX, x + w))); x += w
            for j, (a, b) in enumerate(segs):
                jit = r.integers(-6, 14)
                X0 = a if sgn < 0 else W - a; X1 = b if sgn < 0 else W - b
                ta, tb, ba, bb = top(a, jit), top(b, jit), bot(a), bot(b)
                m = s.poly([(X0, ta), (X1, tb), (X1, bb), (X0, ba)])
                base = [s.C('b1'), s.C('b2'), s.C('b1') * .92 + s.C('trim') * .08][j % 3]
                s.fill(m, base)
                s.fill(m & (s.Y.astype(int) % 4 == 0), base * .9, .5)
                # cornice and ground-floor band
                s.fill(s.poly([(X0, ta), (X1, tb), (X1, tb + 2.2 * (1 - b / 200)), (X0, ta + 2.5 * (1 - a / 200))]), base * 1.25)
                fl = lambda u, v: (X0 + (X1 - X0) * u, (ta + (tb - ta) * u) * (1 - v) + (ba + (bb - ba) * u) * v)
                nu = max(1, int(abs(b - a) / 7)); nv = max(1, int((ba - ta) / 10))
                for iu in range(nu):
                    for iv in range(nv - 1):
                        u0, u1 = (iu + .25) / nu, (iu + .7) / nu; v0, v1 = (iv + .3) / nv, (iv + .75) / nv
                        q = s.poly([fl(u0, v0), fl(u1, v0), fl(u1, v1), fl(u0, v1)])
                        if r.random() < wins: s.glowfill(q & m, s.C('win'), .45)
                        else: s.fill(q & m, base * .5); s.fill(q & m & (s.Y.astype(int) % 3 == 0), base * .75)
                v0 = (nv - 1 + .1) / nv
                shop = s.poly([fl(0, v0), fl(1, v0), fl(1, 1), fl(0, 1)])
                s.fill(shop & m, base * .7)
                if signs and r.random() < .7:
                    sg = s.poly([fl(.1, v0 - .06), fl(.9, v0 - .06), fl(.9, v0 + .02), fl(.1, v0 + .02)])
                    s.glowfill(sg & m, hexc(r.choice(signs)), .55)
                if awnings and r.random() < .6:
                    aw = s.poly([fl(.05, v0 + .04), fl(.95, v0 + .04), fl(.95, v0 + .14), fl(.05, v0 + .14)])
                    s.fill(aw, hexc(r.choice(awnings))); s.fill(aw & (s.X.astype(int) % 4 < 2), hexc('ffffff'), .35)
                dr = s.poly([fl(.35, v0 + .3), fl(.6, v0 + .3), fl(.6, 1), fl(.35, 1)])
                if r.random() < .5: s.glowfill(dr & m, s.C('win') * .8, .35)
                else: s.fill(dr & m, base * .4)
                if banners and r.random() < .6:
                    bx, by = fl(.5, .05)
                    s.fill(s.poly([(bx - 2, by), (bx + 2, by), (bx + 2, by + 14), (bx, by + 11), (bx - 2, by + 14)]), hexc(banners))
                s.fill(s.line([(X1, tb), (X1, bb)]), base * .6)
        F = s.poly([(GX, GY), (W - GX, GY), (W, H), (0, H)]); s.fill(F, s.C(road))
        s.fill(F & (s.noise(5, 1.5, 2, seed=8) > .62), s.C(road) * 1.2, .8)
        side = s.poly([(GX, GY), (GX + 12, GY), (60, H), (0, H)]) | s.poly([(W - GX, GY), (W - GX - 12, GY), (W - 60, H), (W, H)])
        s.fill(side, s.C(road) * 1.25); s.fill(s.line([(GX + 12, GY), (60, H)]) | s.line([(W - GX - 12, GY), (W - 60, H)]), s.C(road) * .7)
        s.fill(s.line([(205, 70), (205, H)], 2) & (s.Y.astype(int) % 6 < 3), s.C(road) * 1.5, .5)
        return F
