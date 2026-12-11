// 게임 규칙 데이터. 설계서(docs/game-design.md)의 표를 그대로 옮긴 것.

export const STATS = {
  str: { name: '근력', desc: '근접 공격, 버티기, 부수기' },
  agi: { name: '민첩', desc: '회피, 원거리 공격, 잠입' },
  mind: { name: '정신', desc: '이능력 위력, 정신 공격 저항' },
  sense: { name: '감각', desc: '함정 찾기, 수수께끼, 선제 행동' },
};
export const STAT_KEYS = Object.keys(STATS);

// 등급이 높을수록 모든 면에서 유리하다 (공정성보다 고등급의 맛 우선).
export const GRADES = {
  E: { points: 10, max: 5, hp: 0, mp: 0, bonus: 0, unique: 2 },
  D: { points: 11, max: 5, hp: 2, mp: 1, bonus: 0, unique: 2 },
  C: { points: 12, max: 5, hp: 4, mp: 1, bonus: 1, unique: 2 },
  B: { points: 13, max: 6, hp: 6, mp: 2, bonus: 1, unique: 3 },
  A: { points: 14, max: 6, hp: 8, mp: 2, bonus: 2, unique: 3 },
  S: { points: 16, max: 7, hp: 10, mp: 3, bonus: 3, unique: 4 },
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
    stats: { str: 3, agi: 3, mind: 2, sense: 2 },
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

export function derive(c) {
  const g = GRADES[c.grade];
  return {
    maxHp: 10 + c.stats.str * 2 + g.hp + (c.bonusHp || 0),
    maxMp: 3 + c.stats.mind + g.mp,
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
