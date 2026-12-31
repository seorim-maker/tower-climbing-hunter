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
  hanjw: ['한기수', '한기수 국장'],
  somi: ['박소미', '소미'],
  gocm: ['고철웅'],
  linxiao: ['린샤오'],
  baekdh: ['백승욱'],
  seohy: ['탁이진'],
  kangdy: ['강인섭', '강인섭 박사'],
  seraphina: ['세라피나 조', '세라피나'],
  hwangkj: ['황금주'],
  yunjh: ['윤성구'],
  sumei: ['쑤메이'],
  maskman: ['표상근', '흰 가면'],
  penghao: ['펑하오'],
  jinmj: ['진무극'],
  olivia: ['올리비아 하트', '올리비아'],
  liamc: ['딜런 머서', '딜런'],
  noah: ['노아 스털링', '노아'],
  norman: ['노먼 헤일', '노먼'],
  marcus2: ['브래디 홀든', '브래디'],
  elenac: ['나오미 웰스', '나오미'],
  jaden: ['제이든 루', '제이든'],
  karim: ['나세르 엘바디', '나세르'],
  almaz: ['알마즈 카다르', '알마즈'],
  shadow: ['칼릭스', '그림자 남자'],
  ezekiel: ['에제키엘 음봉고', '에제키엘'],
  gentleman: ['영국 신사', '레지널드 애시포드', '레지널드', '애시포드'],
  alexei: ['스테판 그로모프', '스테판'],
  ivan: ['이반 오를로프', '이반'],
  katarina: ['카타리나 로렌츠', '카타리나'],
  dosh: ['방세주'],
  vasily: ['바실리 크로닌', '바실리'],
  tariq: ['타리크 살레', '타리크'],
  ravi: ['라비 샤르마', '라비'],
  f65_gatekeeper: ['문지기'],
  f65_clockmaker: ['시계공'],
  f65_clown: ['광대'],
  f65_master_peeled: ['가짜 극단장'],
  f65_master: ['극단장'],
  f65_king: ['마왕'],
};
// 이름(별칭 포함) → 두상 id. 그림이 있는 사람만
export const FACES = Object.fromEntries(Object.entries(PEOPLE).filter(([id]) => PORTRAITS.has(id)).flatMap(([id, names]) => names.map((n) => [n, id])));
// 이야기 도중 겉모습이 바뀐 사람: 플래그가 켜지면 그때부터 새 두상으로 (img가 아직 없으면 원래 두상 그대로).
// 그림은 tools/pixel/portrait_looks.py. 장면 안에서 한 줄만 바꿀 때는 대사에 face를 적는다 (h.py T(..., face=))
const LOOKS = [
  { id: 'penghao', img: 'penghao_shirt', flags: ['coat_given', 'c6_done'] },
  { id: 'f65_king', img: 'f65_king_gold', flags: ['crown_right'] },
  { id: 'f65_master', img: 'f65_master_peeled', flags: ['caught_fake'] },
  { id: 'verity', img: 'verity_half', flags: ['ver_half'], until: ['ver_glasses'] },
  { id: 'shadow', img: 'shadow_face', flags: ['kal_face'], bare: true }, // bare: 새 그림이 아직 없으면 옛 두상도 쓰지 않는다
];
export function applyLooks(flags = {}) {
  for (const [id, names] of Object.entries(PEOPLE)) {
    const look = LOOKS.findLast((l) => l.id === id && PORTRAITS.has(l.img) && l.flags.some((f) => flags[f]) && !l.until?.some((f) => flags[f]));
    if (look || PORTRAITS.has(id)) for (const n of names) FACES[n] = look ? look.img : id;
    if (!look && LOOKS.some((l) => l.id === id && l.bare && !PORTRAITS.has(l.img) && l.flags.some((f) => flags[f]))) for (const n of names) delete FACES[n];
  }
}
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
  aslan: /파이|라면|김밥|저금통|떡볶이/i,
  mesha: /사탕|꿀|대추|빵|목도리/i,
  tariq: /빵|대추|붕대|장갑|차|커피/i,
  karim: /빵|차|소금|등|커피/i,
  olivia: /파이|커피|나침반|밧줄/i,
  liamc: /파이|맥주|조개|고기/i,
  noah: /커피|핫도그|블루스|하모니카/i,
  penghao: /술|만두|조개|국밥/i,
};
// 12-24에 이름이 바뀐 사람들. 그 전에 저장한 판을 불러오면 글과 기억 속 이름도 함께 바꾼다
const RENAMED = [['강도윤', '강인섭'], ['강무진', '표상근'], ['강민혁', '강선묵'], ['고철민', '고철웅'], ['백도현', '백승욱'], ['서하연', '탁이진'], ['윤재호', '윤성구'], ['한정우', '한기수'], ['도성호', '방세주']];
export const renameSaved = (s) => {
  let t = JSON.stringify(s);
  if (!RENAMED.some(([a]) => t.includes(a))) return s;
  for (const [a, b] of RENAMED) t = t.replaceAll(a, b);
  return JSON.parse(t);
};
