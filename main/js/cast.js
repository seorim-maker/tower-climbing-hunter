// 본 게임 출연진: 이름 → 두상 그림 id, 신뢰도 열쇠, 좋아하는 물건.
// 그림이 아직 없는 사람은 assets.js의 PORTRAITS에 없으므로 이름만 보인다.
import { PORTRAITS } from './assets.js';

const PEOPLE = {
  taeha: ['강태하', '태하'],
  hanryeong: ['신한령', '한령'],
  haesung: ['맹해성', '해성'],
  yuan: ['차유안', '유안'],
  verity: ['베러티 로빈', '베러티'],
  erines: ['에리네스'],
  mesha: ['메샤 레뎀', '메샤'],
  aslan: ['아슬란 포르티스', '아슬란'],
  hanjw: ['한정우', '한정우 국장'],
  somi: ['박소미', '소미'],
  gocm: ['고철민'],
  linxiao: ['린샤오'],
  baekdh: ['백도현'],
  seohy: ['서하연'],
  kangdy: ['강도윤', '강도윤 박사'],
  seraphina: ['세라피나 조', '세라피나'],
  hwangkj: ['황금주'],
  yunjh: ['윤재호'],
  sumei: ['쑤메이'],
  maskman: ['강무진', '흰 가면'],
  f65_gatekeeper: ['문지기'],
  f65_clockmaker: ['시계공'],
  f65_clown: ['광대'],
  f65_master: ['극단장', '가짜 극단장'],
  f65_king: ['마왕'],
};
// 이름(별칭 포함) → 두상 id. 그림이 있는 사람만
export const FACES = Object.fromEntries(Object.entries(PEOPLE).filter(([id]) => PORTRAITS.has(id)).flatMap(([id, names]) => names.map((n) => [n, id])));
// 신뢰도 이름표 (상태 창)
export const NPC_NAMES = Object.fromEntries(Object.entries(PEOPLE).filter(([id]) => !['taeha', 'hanryeong'].includes(id)).map(([id, names]) => [id, names[0]]));
// 선물: NPC 이름 → 신뢰도(p.rel, 캐릭터마다) 열쇠
export const NPC_REL_KEY = Object.fromEntries(Object.entries(PEOPLE).filter(([id]) => !['taeha', 'hanryeong'].includes(id)).flatMap(([id, names]) => names.map((n) => [n, id])));
// 선물: 그 NPC가 특히 좋아하는 물건 (이름에 이 낱말이 들어가면)
export const NPC_LIKE_RE = {
  haesung: /된장|찌개|도시락|수건|김밥|삼각/i,
  yuan: /숟돌|숫돌|딸기|떡볶이|리본|핫초코/i,
  verity: /홍차|위장약|만년필|수첩|규정/i,
  erines: /독|와인|장갑|허브|사탕/i,
  hanjw: /녹차|커피|바둑|감자|된장|반찬/i,
  somi: /커피|마카롱|초콜릿|볼펜|크림빵/i,
  gocm: /국밥|막걸리|도시락|찌개|숯|광석/i,
  linxiao: /차|만두|월병|책/i,
  baekdh: /홍삼|도라지|국밥|커피/i,
  seohy: /커피|안대|초콜릿/i,
  kangdy: /커피|드립|에너지|초콜릿/i,
  seraphina: /꽃|홍차|향수|엽서/i,
  hwangkj: /부채|향|와인|비단/i,
  yunjh: /국밥|커피|핫팩|무전/i,
  sumei: /차|꽃|안경/i,
};
