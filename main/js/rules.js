// 게임 규칙 데이터. 설계서(docs/game-design.md)의 표를 그대로 옮긴 것.

export const STATS = {
  str: { name: '근력', desc: '근접 공격, 버티기, 부수기' },
  agi: { name: '민첩', desc: '회피, 원거리 공격, 잠입' },
  mind: { name: '정신', desc: '이능력 위력, 정신 공격 저항' },
  sense: { name: '감각', desc: '함정 찾기, 수수께끼, 선제 행동' },
};
export const STAT_KEYS = Object.keys(STATS);

// 능력치는 0~40. 일반인 평균 1, E 2, D 6, C 12, B 20, A 28, S 38 (고등급일수록 같은 등급 안에서도 편차가 크다).
export const STAT_MAX = 40;
// 판정에 쓰는 이름 (전투 능력치 + 지능 + 캐릭터마다 하나씩 있는 자유 능력치)
export const STAT_NAMES = { str: '근력', agi: '민첩', mind: '정신', sense: '감각', int: '지능', cook: '요리', luck: '행운', insight: '통찰', trace: '흔적 해석', doc: '문서 대조' };
export function statName(key) { return Array.isArray(key) ? key.map((k) => STAT_NAMES[k] || k).join(' 또는 ') : STAT_NAMES[key] || key; }
// 캐릭터의 능력치 값 (없는 자유 능력치는 0)
export function statVal(c, key) {
  if (!c) return 0;
  if (key in (c.stats || {})) return c.stats[key];
  if (key === 'int') return c.int ?? 0;
  if (c.free?.key === key) return c.free.value;
  if (c.extra && key in c.extra) return c.extra[key];
  return 0;
}
// 판정: d20 + 능력치의 절반 (내림). 난이도 기준(제작 패키지): 보통 15 · 어려움 22 · 매우 어려움 28 · 극한 33
export const checkBonus = (v) => Math.floor((Number(v) || 0) / 2);
export const DC_NAMES = [[33, '극한'], [28, '매우 어려움'], [22, '어려움'], [0, '보통']];
export const dcName = (dc) => DC_NAMES.find(([n]) => dc >= n)[1];
// 전투 계산은 예전 0~15 눈금으로 줄여서 쓴다 (40 → 15)
export const combatStat = (v) => Math.round((Number(v) || 0) * 0.375);

// 등급이 높을수록 모든 면에서 유리하고, 위로 갈수록 격차가 더 벌어진다. 등급은 평생 바뀌지 않는다.
// power: 스킬과 공격 피해 배율
export const GRADES = {
  E: { points: 14, max: 6, hp: 0, mp: 0, bonus: 0, unique: 1, power: 1.0 },
  D: { points: 17, max: 7, hp: 4, mp: 1, bonus: 1, unique: 2, power: 1.3 },
  C: { points: 21, max: 8, hp: 10, mp: 2, bonus: 2, unique: 2, power: 1.7 },
  B: { points: 26, max: 10, hp: 18, mp: 4, bonus: 4, unique: 3, power: 2.3 },
  A: { points: 33, max: 12, hp: 30, mp: 7, bonus: 7, unique: 4, power: 3.2 },
  S: { points: 42, max: 15, hp: 50, mp: 12, bonus: 11, unique: 5, power: 4.5 },
};
export const GRADE_ORDER = ['E', 'D', 'C', 'B', 'A', 'S'];

export const POSITIONS = {
  tank: { name: '탱커', row: '전열', desc: '적의 공격을 받아 내고 동료를 지킨다' },
  dealer: { name: '딜러', row: '전열', desc: '가장 큰 피해를 넣어 전투를 끝낸다' },
  healer: { name: '힐러', row: '후열', desc: '동료의 HP를 회복하고 쓰러진 동료를 일으킨다' },
  supporter: { name: '서포터', row: '후열', desc: '정보를 모으고 판정과 연계를 돕는다' },
};

export const SKILL_TYPES = {
  strengthen: { name: '강화형', stat: 'str', unique: '몸을 강화해 다음 공격 피해 2배' },
  element: { name: '원소형', stat: 'mind', unique: '적 전체에 d6 + 정신 피해' },
  speed: { name: '속도형', stat: 'agi', unique: '이번 라운드에 행동 2번' },
  sensing: { name: '감지형', stat: 'sense', unique: '숨은 선택지 하나를 공개하거나 적의 다음 행동을 미리 봄' },
  healing: { name: '치유형', stat: 'mind', unique: '아군 하나 HP를 2d6 회복' },
  barrier: { name: '결계형', stat: 'mind', unique: '다음 라운드에 아군이 받는 피해 절반' },
  telekinesis: { name: '염력형', stat: 'mind', unique: '보이지 않는 힘으로 적을 짓눌러 묶는다' },
  support: { name: '서포팅형', stat: 'sense', unique: '남의 이능력을 끌어올리거나 깎아 낸다' },
  attune: { name: '조율형 (방어·치유·특수)', stat: 'mind', unique: '마력 파동을 고르고 과부하를 누른다' },
  umbra: { name: '어둠형 (조작·공간·방출)', stat: 'agi', unique: '빛과 소리, 그림자의 단면을 다룬다' },
};

export const LIMITS = { name: 12, abilityName: 20, skillName: 20, bio: 60, ageMin: 15, ageMax: 60 };

export function newCharacter() {
  return {
    name: '',
    age: 20,
    grade: 'E',
    position: 'dealer',
    abilityName: '',
    skillType: 'strengthen',
    skillName: '',
    stats: { str: 4, agi: 4, mind: 3, sense: 3 },
    bio: '',
  };
}

export function statTotal(stats) {
  return STAT_KEYS.reduce((sum, k) => sum + (Number(stats[k]) || 0), 0);
}

// 등급이 바뀌었을 때 능력치를 그 등급의 최대값과 총 포인트 안으로 줄인다.
export function fitStatsToGrade(stats, gradeKey) {
  const g = GRADES[gradeKey];
  const out = {};
  for (const k of STAT_KEYS) out[k] = Math.min(Math.max(1, Number(stats[k]) || 1), g.max);
  while (statTotal(out) > g.points) {
    const top = STAT_KEYS.reduce((a, b) => (out[b] > out[a] ? b : a));
    out[top] -= 1;
  }
  return out;
}

// 예전 바깥 체력·마력 눈금 (이야기 효과·물약 수치가 이 눈금으로 적혀 있다)
export function legacyMax(c) {
  const g = GRADES[c.grade];
  return { hp: c.maxHp ?? 14 + combatStat(c.stats.str) * 2 + g.hp, mp: c.maxMp ?? 3 + combatStat(c.stats.mind) + g.mp };
}
// 전투 체력·마력 (19차부터 바깥에서도 이 눈금 하나만 쓴다)
export function combatMax(c) {
  const st = (k) => Number(c.stats?.[k]) || 0;
  return {
    hp: c.combat?.maxHp ?? 50 + st('str') * 2 + Math.floor(st('mind') * 1.5) + ({ tank: 30, dealer: 10 }[c.position] || 0),
    mp: c.combat?.maxMp ?? 60 + st('mind') * 2,
  };
}
// 예전 눈금 수치 → 지금 눈금 (이야기의 hp -20 같은 수치에 곱한다)
export function hpScale(c) { const a = combatMax(c), b = legacyMax(c); return { hp: a.hp / b.hp, mp: a.mp / b.mp }; }

export function derive(c) {
  const g = GRADES[c.grade];
  const cm = combatMax(c);
  return {
    // 바깥 HP·MP = 전투 HP·MP (같은 눈금)
    maxHp: cm.hp,
    maxMp: cm.mp,
    checkBonus: g.bonus,
    uniqueUses: g.unique,
    mainStat: SKILL_TYPES[c.skillType].stat,
  };
}

export function validate(c) {
  const errors = [];
  const g = GRADES[c?.grade];
  if (!c || typeof c !== 'object') return ['캐릭터 정보가 없습니다.'];
  const name = String(c.name ?? '').trim();
  if (!name) errors.push('이름을 입력하세요.');
  if (name.length > LIMITS.name) errors.push(`이름은 ${LIMITS.name}자 이하로 입력하세요.`);
  const age = Number(c.age);
  if (!Number.isInteger(age) || age < LIMITS.ageMin || age > LIMITS.ageMax)
    errors.push(`나이는 ${LIMITS.ageMin}~${LIMITS.ageMax} 사이 숫자로 입력하세요.`);
  if (!g) errors.push('등급을 고르세요.');
  if (!POSITIONS[c.position]) errors.push('포지션을 고르세요.');
  if (!SKILL_TYPES[c.skillType]) errors.push('스킬 계열을 고르세요.');
  if (!String(c.abilityName ?? '').trim()) errors.push('이능력 이름을 입력하세요.');
  if (String(c.abilityName ?? '').length > LIMITS.abilityName) errors.push(`이능력 이름은 ${LIMITS.abilityName}자 이하로 입력하세요.`);
  if (!String(c.skillName ?? '').trim()) errors.push('스킬 이름을 입력하세요.');
  if (String(c.skillName ?? '').length > LIMITS.skillName) errors.push(`스킬 이름은 ${LIMITS.skillName}자 이하로 입력하세요.`);
  if (String(c.bio ?? '').length > LIMITS.bio) errors.push(`한 줄 설정은 ${LIMITS.bio}자 이하로 입력하세요.`);
  if (g && c.stats) {
    for (const k of STAT_KEYS) {
      const v = c.stats[k];
      if (!Number.isInteger(v) || v < 1 || v > g.max) errors.push(`${STATS[k].name}은 1~${g.max} 사이여야 합니다.`);
    }
    const total = statTotal(c.stats);
    if (total !== g.points) errors.push(`능력치 포인트를 정확히 ${g.points}점 써야 합니다 (지금 ${total}점).`);
  } else {
    errors.push('능력치를 배분하세요.');
  }
  return errors;
}

// 컨디션: 전투 보정 (명중·방어·주는 피해)
export const COND = {
  good: { name: '좋음', hit: 2, def: 1, dmg: 1.1, desc: '몸이 가볍다. 전투에서 명중 +2, 방어 +1, 주는 피해 1.1배' },
  normal: { name: '보통', hit: 0, def: 0, dmg: 1, desc: '평소대로' },
  bad: { name: '나쁨', hit: -2, def: -2, dmg: 0.9, desc: '몸과 마음이 무겁다. 전투에서 명중 -2, 방어 -2, 주는 피해 0.9배' },
};
