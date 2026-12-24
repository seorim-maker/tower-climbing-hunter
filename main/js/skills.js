// 고유 스킬: 이능력 계열 x 포지션마다 다르다. 위력은 등급 배율(power)을 곱한다.
// target: self(자신) | ally(자신 또는 동료 1명) | enemy(적 1체) | cell(좌표 하나, 범위 효과)
// range: 사거리(칸), area: 범위 반경(칸), fx: 전투 엔진이 처리하는 효과 종류

export const SKILLS = {
  attune: {
    dealer: { name: '역파장', target: 'enemy', range: 2, fx: 'strike', mult: 1, desc: '상대 마력의 파동을 거꾸로 되튕긴다.' },
    tank: { name: '완충 장막', target: 'self', range: 0, fx: 'guard', turns: 1, desc: '얇은 막으로 충격을 흩는다.' },
    healer: { name: '맥박 조율', target: 'ally', range: 3, fx: 'heal', base: 7, desc: '들뜬 마력 파동을 고른다.' },
    supporter: { name: '맥박 조율', target: 'ally', range: 3, fx: 'heal', base: 7, desc: '들뜬 마력 파동을 고른다.' },
  },
  umbra: {
    dealer: { name: '그림자 칼날', target: 'enemy', range: 2, fx: 'strike', mult: 1.5, desc: '빛을 반사하지 않는 단면으로 벤다.' },
    tank: { name: '무음 암전', target: 'self', range: 0, fx: 'evade', turns: 1, desc: '빛과 소리를 지운다.' },
    healer: { name: '그림자 칼날', target: 'enemy', range: 2, fx: 'strike', mult: 1.2, desc: '빛을 반사하지 않는 단면으로 벤다.' },
    supporter: { name: '그림자 박리', target: 'enemy', range: 3, fx: 'seal', turns: 2, desc: '그림자를 바닥에서 떼어 묶는다.' },
  },
  strengthen: {
    dealer: { name: '폭주 강화', target: 'enemy', range: 1, fx: 'strike', mult: 2, desc: '자신의 몸만 극한까지 강화해 근접 일격. 피해 2배.' },
    tank: { name: '강철 피부', target: 'self', range: 0, fx: 'guard', turns: 2, taunt: true, desc: '자신을 강화해 2턴 동안 받는 피해 절반, 적의 시선을 끈다.' },
    healer: { name: '활력 주입', target: 'ally', range: 3, fx: 'heal', base: 6, extra: 'guard', desc: '자신 또는 동료 1명을 강화. 회복하고 다음 턴까지 받는 피해 절반.' },
    supporter: { name: '힘의 부여', target: 'ally', range: 3, fx: 'empower', mult: 2, desc: '자신 또는 동료 1명을 강화. 다음 공격 피해 2배.' },
  },
  element: {
    dealer: { name: '원소 폭발', target: 'cell', range: 4, area: 1, fx: 'blast', mult: 1.5, desc: '좌표 하나를 중심으로 3x3 범위 폭발. 범위 안 모든 적에게 피해.' },
    tank: { name: '원소 갑주', target: 'self', range: 0, area: 1, fx: 'aura', mult: 1, turns: 2, desc: '몸에 원소를 두른다. 2턴 동안 피해 절반, 붙어 있는 적에게 피해.' },
    healer: { name: '정화의 비', target: 'cell', range: 4, area: 1, fx: 'healArea', base: 5, desc: '좌표 하나를 중심으로 3x3 범위의 아군을 회복.' },
    supporter: { name: '원소 부여', target: 'ally', range: 3, fx: 'empower', mult: 1.5, reach: 2, desc: '자신 또는 동료 1명의 다음 공격에 원소를 실어 피해 1.5배, 사거리 +2.' },
  },
  speed: {
    dealer: { name: '연속 베기', target: 'enemy', range: 2, fx: 'multi', hits: 2, desc: '순식간에 거리를 좁혀 두 번 공격. 사거리 2.' },
    tank: { name: '돌진', target: 'enemy', range: 4, fx: 'charge', mult: 1.2, taunt: true, desc: '적에게 곧장 돌진해 옆 칸으로 이동하고 공격. 적의 시선을 끈다.' },
    healer: { name: '긴급 구호', target: 'ally', range: 5, fx: 'heal', base: 5, dash: true, desc: '동료 곁으로 순간 이동해 회복. 사거리 5.' },
    supporter: { name: '가속', target: 'ally', range: 3, fx: 'haste', desc: '자신 또는 동료 1명의 다음 턴 이동 거리 +3, 행동 1회 추가.' },
  },
  sensing: {
    dealer: { name: '약점 간파', target: 'enemy', range: 4, fx: 'strike', mult: 1.5, sure: true, desc: '약점을 꿰뚫어 반드시 명중. 피해 1.5배, 사거리 4.' },
    tank: { name: '예측 방어', target: 'self', range: 0, fx: 'evade', turns: 1, taunt: true, desc: '다음 적 공격을 미리 읽고 전부 피한다. 적의 시선을 끈다.' },
    healer: { name: '생명 감지', target: 'ally', range: 4, fx: 'heal', base: 4, extra: 'reveal', desc: '자신 또는 동료 1명을 회복하고, 적의 다음 공격 범위를 정확히 알아낸다.' },
    supporter: { name: '표적 지정', target: 'enemy', range: 6, fx: 'mark', turns: 2, desc: '적 1체를 표적으로 지정. 2턴 동안 그 적을 향한 공격 명중 +4, 피해 1.5배.' },
  },
  healing: {
    dealer: { name: '흡혈 일격', target: 'enemy', range: 1, fx: 'drain', mult: 1.2, desc: '근접 공격하고 입힌 피해의 절반만큼 자신을 회복.' },
    tank: { name: '재생', target: 'self', range: 0, fx: 'heal', base: 8, extra: 'guard', desc: '자신을 크게 회복하고 다음 턴까지 받는 피해 절반.' },
    healer: { name: '치유', target: 'ally', range: 4, fx: 'heal', base: 9, desc: '자신 또는 동료 1명을 크게 회복.' },
    supporter: { name: '회복의 장', target: 'self', range: 0, area: 2, fx: 'healArea', base: 5, desc: '자신 주변 5x5 범위의 아군을 회복.' },
  },
  barrier: {
    dealer: { name: '결계 칼날', target: 'enemy', range: 3, fx: 'strike', mult: 1.3, root: true, desc: '결계를 칼날처럼 날려 공격하고, 적을 1턴 동안 묶는다. 사거리 3.' },
    tank: { name: '수호 결계', target: 'self', range: 0, area: 1, fx: 'guardArea', turns: 1, taunt: true, desc: '자신과 3x3 범위의 아군이 다음 턴까지 받는 피해 절반.' },
    healer: { name: '보호막', target: 'ally', range: 4, fx: 'shield', base: 6, desc: '자신 또는 동료 1명에게 피해를 흡수하는 보호막.' },
    supporter: { name: '봉쇄 결계', target: 'enemy', range: 4, fx: 'seal', turns: 2, desc: '적 1체를 2턴 동안 묶고 명중을 떨어뜨린다.' },
  },
  telekinesis: {
    dealer: { name: '염동 압궤', target: 'enemy', range: 4, fx: 'strike', mult: 1.4, root: true, desc: '보이지 않는 손으로 적을 짓눌러 공격하고 1턴 동안 묶는다. 사거리 4.' },
    tank: { name: '염동 방벽', target: 'self', range: 0, area: 1, fx: 'guardArea', turns: 1, taunt: true, desc: '공기를 굳혀 자신과 3x3 범위의 아군이 받는 피해 절반.' },
    healer: { name: '염동 지혈', target: 'ally', range: 4, fx: 'heal', base: 5, extra: 'guard', desc: '상처를 힘으로 눌러 막는다. 회복하고 다음 턴까지 받는 피해 절반.' },
    supporter: { name: '염동 견인', target: 'enemy', range: 5, fx: 'seal', turns: 1, desc: '적을 붙잡아 1턴 동안 묶고 명중을 떨어뜨린다.' },
  },
  support: {
    dealer: { name: '자기 조율', target: 'self', range: 0, fx: 'empower', mult: 2, desc: '자신의 힘을 끌어올려 다음 공격 피해 2배.' },
    tank: { name: '역조율', target: 'self', range: 0, fx: 'guard', turns: 2, taunt: true, desc: '날아드는 힘을 깎아 2턴 동안 받는 피해 절반. 적의 시선을 끈다.' },
    healer: { name: '회복 증폭', target: 'ally', range: 4, fx: 'heal', base: 7, desc: '몸이 스스로 낫는 힘을 끌어올려 크게 회복.' },
    supporter: { name: '공명 증폭', target: 'ally', range: 4, fx: 'empower', mult: 1.8, reach: 1, desc: '자신 또는 동료 1명의 이능력을 끌어올린다. 다음 공격 피해 1.8배, 사거리 +1.' },
  },
};

export const skillOf = (c) => SKILLS[c.skillType][c.position];
