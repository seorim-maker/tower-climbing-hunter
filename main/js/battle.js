// 전투 (제미나이 설계: 3전선 · 동시 공명 · 과부하 브레이크)
// 전장: 1~5번 전선 칸. 거리 = 칸 번호 차이 (0~4).
// 라운드: ① 관측·예고 → ② 동시 선언 → ③ 교차 해결(선제·지원 → 공명·공격 → 적 행동) → ④ 긴급 개입 → ⑤ 여파·페이즈
import { GRADES, SKILL_TYPES, COND, combatMax, hpScale } from './rules.js';
import { skillOf } from './skills.js';
import { koFix } from './ko.js';
import { eqFx } from './daily.js';
import { newTug, tugCut, installTug } from './tug.js';
import { newStill, installStill } from './still.js';
import { newOdds, oddsCut, installOdds } from './odds.js';
import { newDuet, duetCut, installDuet } from './duet.js';
import { newRec, recCut, installRec } from './rec.js';
import { newPole, poleCut, installPole } from './pole.js';
import { newRelay, relayCut, installRelay } from './relay.js';
import { newNames, namesCut, installNames } from './names.js';
import { newRule, ruleCut, installRule } from './rule.js';
import { newBind, bindCut, installBind } from './bind.js';
import { newEvac, evacCut, installEvac } from './evac.js';

export const ZONES = ['1', '2', '3', '4', '5'];
export const ZMAX = ZONES.length - 1;
export const zdist = (a, b) => Math.abs((a?.zone ?? 0) - (b?.zone ?? 0));
// 예전 칸 사거리(1~9)를 전선 사거리(0~4)로
export const rangeZ = (r) => (r == null ? 2 : r <= 1 ? 0 : r <= 3 ? 1 : r <= 5 ? 2 : r <= 7 ? 3 : 4);
// 예전 좌표의 줄(1~9)을 전선 칸으로: 1·2 → 1번, 3·4 → 2번, 5 → 3번, 6·7 → 4번, 8·9 → 5번
export const zoneOfCell = (cell) => {
  const m = /^[A-I]([1-9])$/i.exec(String(cell || ''));
  const row = m ? Number(m[1]) : 2;
  return Math.min(ZMAX, Math.floor(((row - 1) * 5) / 9));
};

// 수치
export const SKILL_MP = 30; // 스킬 한 번
export const MP_TURN = 10; // 라운드마다 회복
export const MP_FOCUS = 25; // 방어 집중이면 이만큼
export const BARRIER_MP = 20; // 긴급 개입 · 결계
export const OVER = [
  { name: '없음', check: 0, dmg: 1, self: 0 },
  { name: '1단계', check: 4, dmg: 1.4, self: 10 },
  { name: '2단계', check: 7, dmg: 1.8, self: 22, veil: 1, dc: 22, fail: 'cramp' },
  { name: '3단계', check: 7, dmg: 2.5, self: 35, pierce: true, dc: 28, fail: 'faint', after: true },
];
const ENEMY_HP = 20; // 예전 보스 체력 → 새 체력 배율
const ENEMY_DMG = 5; // 예전 피해 주사위 → 새 피해 배율
const ENEMY_DC = 12; // 적 방어도 = 예전 방어도 + 이것
const ENEMY_HIT = 9; // 적 명중 = 예전 명중 + 이것
const HP_MUL = 1.35; // 18차(유림 "너무 쉬움"): 적 체력 배율
const DEFAULT_VEIL = 5;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const statOf = (c, k) => Number(c.stats?.[k]) || 0;

// 플레이어 전투 수치 (능력치 0~40 그대로)
export function playerCombat(c) {
  const g = GRADES[c.grade];
  const str = statOf(c, 'str'), agi = statOf(c, 'agi'), mind = statOf(c, 'mind');
  const mainKey = c.combat?.main || SKILL_TYPES[c.skillType]?.stat || 'str';
  const main = statOf(c, mainKey);
  const rangeOld = c.combat?.range ?? { tank: 1, dealer: 1, healer: 3, supporter: 4 }[c.position];
  const range = rangeZ(rangeOld);
  return {
    maxHp: combatMax(c).hp,
    maxMp: combatMax(c).mp,
    def: 10 + Math.floor(agi / 2),
    mdef: 10 + Math.floor(mind / 2),
    checkB: Math.floor(main / 2),
    mindB: Math.floor(mind / 2),
    base: Math.floor(main * g.power / 2), // 주력 (여기에 d10)
    power: g.power,
    range,
    zone: c.combat?.zone ?? (c.position === 'tank' || c.position === 'dealer' ? 1 : 2),
    agi,
    sense: statOf(c, 'sense'),
    mind,
  };
}

// 행동 분류: 지원(먼저 처리) / 공격(나중)
const SUPPORT_FX = new Set(['guard', 'guardArea', 'aura', 'heal', 'healArea', 'empower', 'haste', 'evade', 'mark', 'shield', 'seal']);
const DAMAGE_FX = new Set(['strike', 'multi', 'charge', 'drain', 'blast']);
const PROTECT_FX = new Set(['guard', 'guardArea', 'heal', 'healArea', 'shield', 'empower']);
// 본 게임: 살리는 기술을 적에게도 쓸 수 있는 전투(def.mend)에서 대상이 되는 기술
export const MEND_FX = new Set(['annotate', 'bind']);
const TAUNT_FX = new Set(['guard', 'evade', 'charge', 'guardArea']);

// 카드: 이야기에서 얻은 단서·물건 → 전용 액션 카드
export function cardsOf(def) {
  const out = [];
  for (const sp of def?.specials || []) out.push({ id: sp.id, label: sp.label, if: sp.if || null, range: rangeZ(sp.range ?? 9), desc: sp.desc || '', fx: sp.fx || {}, text: sp.text || [], narr: sp.narr || null, ...(sp.spot ? { spot: sp.spot, cut: sp.cut || '', low: sp.low || 1 } : {}) });
  (def?.mods || []).forEach((m, i) => {
    const fx = {};
    const parts = [];
    // 19차 상향: 고생해서 얻은 단서는 스킬 못지않게. 보조 칸으로도 쓸 수 있다
    if (m.def) { fx.veil = -3; fx.expose = 2; parts.push('장막 -3, 약점 노출 2라운드 (명중 +4·피해 1.5배)'); }
    if (m.hit) { fx.weaken = 2; parts.push('2라운드 동안 보스 공격 피해 절반·명중 -3'); }
    if (m.hpPct) { fx.dmgPct = Math.max(10, Math.abs(m.hpPct) * 2); parts.push(`보스 체력 ${fx.dmgPct}% 피해`); }
    fx.share = 3; parts.push('다음 라운드 아군 판정 +3');
    const head = String(m.note || '단서').split(/[:(]/)[0].trim();
    out.push({ id: `clue${i}`, label: `단서 · ${head}`, if: m.if || null, range: 2, desc: parts.join(', '), fx, text: [`¶{me}이(가) 알아낸 것을 들이민다. ${m.note || ''}`], clue: true });
  });
  return out;
}

// 결정적인 순간의 카드(spot)는 상대가 그만큼 밀린 뒤에 켜진다
export const cardLit = (c, b) => !c.low || (b.units || []).some((u) => u.id === 'boss' && u.hp <= u.maxHp * c.low);
const isDamagingCard = (c) => Boolean(c?.fx?.dmgPct || c?.fx?.mend);
const isDismantleCard = (c) => Boolean(c?.fx?.veil || c?.fx?.def);

// 캐릭터마다 스킬 여러 개 (kit). 없으면 예전처럼 이능력 계열 × 포지션의 고유 스킬 하나
export const kitSkill = (c, id) => (c?.kit ? c.kit.find((k) => k.id === id) || null : null);
const KIT_DAMAGE = new Set(['strike', 'pierce', 'pry', 'crush']);
export const BEAT_WORD = { hit: '쿵 (친다)', rest: '쉼 (거들거나 쉰다)', any: '아무거나' };
const KIT_SUPPORT = new Set(['feed', 'sear', 'dissect', 'gravity', 'pulse', 'buffer', 'erase', 'cap', 'blackout', 'annotate', 'proof', 'bind', 'net']);
// 20차: 폭주 눈금 이름 (기본은 침식. 어둠을 품은 캐릭터는 char.eroLabel)
const eroName = (u) => u.eroLabel || '침식';
// 전식(戰食): 요리 등급에 따라 효과가 커진다
export const DISH_GRADES = [{ name: '일반', mul: 1 }, { name: '상급', mul: 1.25 }, { name: '특급', mul: 1.5 }, { name: '신화급', mul: 2 }];
export function dishText(d) {
  if (!d) return '';
  const out = [];
  if (d.atkPct) out.push(`공격력 +${Math.round(d.atkPct * 100)}%`);
  if (d.check) out.push(`판정 +${d.check}`);
  if (d.maxMp) out.push(`최대 MP +${d.maxMp}`);
  if (d.mpRegen) out.push(`라운드마다 MP +${d.mpRegen}`);
  if (d.eroHalf) out.push('침식 쌓임 절반');
  if (d.noCramp) out.push('과부하 경련 면제');
  if (d.fireRes) out.push('화상 저항');
  if (d.coldRes) out.push('냉기 해제·저항');
  if (d.veilCut) out.push(`장막 ${d.veilCut}칸 추가 파괴`);
  return `${out.join(', ')}${d.rounds ? ` (${d.rounds}라운드)` : ''}`;
}

// 선언에서 공명 꼬리표를 뽑는다
function tagsOf(bt, u, d) {
  const t = { id: u.id, markT: null, strikeT: null, protectT: null, over: false, lure: false, snipe: false, dismantle: false, execute: false };
  if (!d) return t;
  t.over = Boolean(d.over) || (u.over || 0) > 0;
  if (d.sub?.kind === 'lure') t.lure = true;
  if (d.sub?.kind === 'tune' && d.sub.dir > 0) { const x = bt.partnerOf(u); if (x) t.protectT = x.id; }
  if (d.sub?.kind === 'cover') t.protectT = d.sub.target || bt.partnerOf(u)?.id || null;
  const m = d.main || {};
  const tgt = m.target ? bt.unit(m.target) : null;
  const hitEnemy = tgt && bt.foe(u, tgt);
  const damaging = (kind) => {
    if (!hitEnemy) return;
    t.strikeT = tgt.id;
    if (zdist(bt.unitZone(u, d), tgt) >= 2) t.snipe = true;
    if (tgt.kind === 'object') t.dismantle = true;
    if (tgt.kind === 'boss') t.execute = true;
    void kind;
  };
  if (m.kind === 'attack') damaging('attack');
  const kit = m.kind === 'skill' ? kitSkill(bt.host.s.players[u.id].char, m.id) : null;
  if (kit) {
    if (KIT_DAMAGE.has(kit.fx)) damaging('skill');
    if (kit.mark) t.markT = tgt?.id || null;
    if (kit.fx === 'dissect' || kit.fx === 'gravity') t.dismantle = true;
    // 본 게임: 오탈자 교정·무형의 그물이 적을 향하면 해체, 아군을 향하면 보호로 친다. 보강 주석·여백의 연결은 늘 보호
    if ((kit.fx === 'proof' || kit.fx === 'net') && tgt) { if (bt.foe(u, tgt)) t.dismantle = true; else if (tgt.id !== u.id) t.protectT = tgt.id; }
    if ((kit.fx === 'annotate' || kit.fx === 'bind') && tgt && !bt.foe(u, tgt) && tgt.id !== u.id) t.protectT = tgt.id;
    if (kit.fx === 'net' && hitEnemy) t.markT = tgt.id;
    if (bt.b?.mend && MEND_FX.has(kit.fx) && hitEnemy) { t.strikeT = tgt.id; t.execute = true; } // 살려서 무너뜨리는 상대: 묶기와 함께하면 공명
    if ((kit.fx === 'feed' || kit.fx === 'sear') && tgt && !bt.foe(u, tgt) && tgt.id !== u.id) t.protectT = tgt.id;
    if (kit.fx === 'sear' && tgt?.id === u.id) t.over = true;
  } else if (m.kind === 'skill') {
    const sk = skillOf(bt.host.s.players[u.id].char);
    if (DAMAGE_FX.has(sk.fx)) damaging('skill');
    if (sk.fx === 'mark' || sk.fx === 'seal') t.markT = tgt?.id || null;
    if (PROTECT_FX.has(sk.fx) && tgt && !bt.foe(u, tgt) && tgt.id !== u.id) t.protectT = tgt.id;
    if (sk.fx === 'guardArea') t.protectT = bt.partnerOf(u)?.id || null;
    if (TAUNT_FX.has(sk.fx) || sk.taunt) t.lure = true;
  }
  if (m.kind === 'ult') {
    const ult = bt.host.s.players[u.id].char.ult;
    if (ult?.kind === 'blast') damaging('ult');
    if (ult?.kind === 'undo') t.protectT = bt.partnerOf(u)?.id || null;
    if (ult?.kind === 'feast') { t.dismantle = true; t.protectT = bt.partnerOf(u)?.id || null; }
    if (ult?.kind === 'boon' && m.mode === 'debuff') t.markT = tgt?.id || null;
    if (ult?.kind === 'boon' && m.mode !== 'debuff' && tgt && tgt.id !== u.id && !bt.foe(u, tgt)) t.protectT = tgt.id;
  }
  if (m.kind === 'card') {
    const c = bt.cards().find((x) => x.id === m.id);
    if (isDismantleCard(c)) t.dismantle = true;
    if (isDamagingCard(c)) t.execute = true;
  }
  if (m.kind === 'impulse') { const boss = bt.unit('boss'); if (boss) { t.strikeT = 'boss'; t.execute = true; } }
  return t;
}

export const RESONANCE = {
  mark: { name: '표적 + 강타', desc: '표시한 적을 동료가 친다: 피해 1.5배, 장막 하나 더 깎음' },
  guard: { name: '보호 + 과부하', desc: '과부하한 동료를 지킨다: 과부하 반동 절반, 판정 +5, 피해 1.3배' },
  lure: { name: '유인 + 저격', desc: '한쪽이 시선을 끄는 사이 원거리에서 저격: 무조건 대성공' },
  break: { name: '해체 + 처형', desc: '한쪽이 장막을 해체하는 사이 보스를 친다: 장막 무시' },
};

// 두 선언에서 공명을 찾는다 (은밀 선언이 하나라도 있으면 없음)
export function resonanceOf(bt, decl) {
  const out = [];
  const ps = bt.livingPlayers();
  if (ps.length < 2 || bt.b.pvp) return out;
  const [a, c] = ps;
  const da = decl[a.id], dc = decl[c.id];
  if (!da || !dc || da.secret || dc.secret) return out;
  const ta = tagsOf(bt, a, da), tc = tagsOf(bt, c, dc);
  for (const [x, y] of [[ta, tc], [tc, ta]]) {
    if (x.markT && y.strikeT === x.markT) out.push({ type: 'mark', from: x.id, to: y.id });
    if (x.protectT === y.id && y.over) out.push({ type: 'guard', from: x.id, to: y.id });
    if (x.lure && y.snipe) out.push({ type: 'lure', from: x.id, to: y.id });
    if (x.dismantle && y.execute) out.push({ type: 'break', from: x.id, to: y.id });
  }
  return out;
}

export class Battle {
  constructor(host) {
    this.host = host;
  }

  get b() { return this.host.s.battle; }
  roll(n) { return this.host.roll(n); }

  // ---------- 기록 ----------
  line(t) {
    if (typeof t === 'string') t = koFix(t);
    else if (t && typeof t.t === 'string' && !t.k) t = { ...t, t: koFix(t.t) };
    this.b.lines.push(t);
    if (this.b.lines.length > 500) this.b.lines.shift();
  }
  mark(t) { this.line(`§${t}`); }
  // 이야기에서 두 사람이 지은 이름·적어 준 글: {name:키|없을 때}
  names(t) { return String(t ?? '').replace(/\{name:(\w+)(?:\|([^}]*))?\}/g, (_m, k, d) => this.host.s.names?.[k] || d || ''); }
  desc(t) { const x = this.names(t); if (x) this.line(x.startsWith('¶') ? x : `¶${x.replace(/^→\s*/, '')}`); }
  pop(u, text, kind = 'dmg', to = null) {
    const b = this.b;
    if (!b || !u) return;
    b.fxN = (b.fxN || 0) + 1;
    b.fx = (b.fx || []).concat({ id: b.fxN, unit: u.id, text: String(text), kind, to }).slice(-30);
  }
  narrate(text) {
    const b = this.b;
    const t = [].concat(text).filter(Boolean).map((x) => this.names(x).replace(/^[→¶§]\s*/, '')).join(' ');
    if (!t) return;
    b.fxN = (b.fxN || 0) + 1;
    b.feed = { id: b.fxN, who: '', side: 'narr', kind: 'narr', text: koFix(t) };
  }
  announce(u, text) {
    const b = this.b;
    b.fxN = (b.fxN || 0) + 1;
    b.feed = { id: b.fxN, who: this.nm(u), side: u.side, kind: u.kind, text: koFix(text) };
  }

  // ---------- 조회 ----------
  nm(u) { return u?.disguised ? '???' : (u?.label || u?.name); }
  unit(id) { return this.b.units.find((u) => u.id === id); }
  living(side) { return this.b.units.filter((u) => !u.dead && (!side || u.side === side)); }
  players() { return this.b.units.filter((x) => x.kind === 'player'); }
  livingPlayers() { return this.players().filter((x) => !x.dead); }
  partnerOf(u) { return this.players().find((x) => x.id !== u.id && !x.dead && !this.foe(u, x)); }
  foe(u, x) { return x.side !== u.side; }
  enemiesOf(u) { return this.living().filter((x) => this.foe(u, x) && (x.kind !== 'object' || x.seen)); }
  cards() { return this.b.cardDefs || []; }
  // 이동을 선언했으면 공명 계산 때는 옮긴 뒤 자리로 본다
  unitZone(u, d) {
    let z = u.zone;
    if (d?.move) z = Math.max(0, Math.min(this.zmax(), z + d.move));
    if (d?.sub?.kind === 'leap') z = Math.max(0, Math.min(this.zmax(), z + (d.sub.dir || 0)));
    return { zone: z };
  }

  // ---------- 본 게임: 뒤 칸부터 떨어져 나가는 기차 ----------
  // def.train = { cars: [앞칸(1번)부터 이름 다섯], every: 몇 라운드마다, cold: 떨어지는 칸에 있던 사람의 피해(최대 체력 비율), min: 끝까지 남는 칸,
  //   cut: { 칸: [글…] }, hold: { label, max: 한 칸에 몇 번까지, text: [[글]…] }, kick: [글], bare: { pct, text } 다 떨어진 뒤 라운드마다의 추위 }
  // 상태 b.train = { cars, tail: 지금 맨 뒤 칸, left: 몇 라운드 뒤에 떨어지나, held, every, min, hold }
  zmax() { return this.b?.train ? this.b.train.tail : ZMAX; }
  // 맨 뒤 칸에 서서 보조 행동으로 연결 고리를 붙들면 한 라운드를 번다
  holdCar(u) {
    const T = this.b.train, H = this.def.train?.hold;
    if (!T || !H) return;
    if (u.zone !== T.tail) return this.line(`${u.name}: 연결 고리는 맨 뒤 칸(${ZONES[T.tail]}번)에서만 붙들 수 있다.`);
    if (T.tail <= T.min) return this.line(`${u.name}: 이 뒤로는 떨어질 칸이 없다.`);
    if (T.held >= (H.max ?? 1)) return this.line(`${u.name}: 이 칸의 고리는 더 버티지 못한다. 앞칸으로 가야 한다.`);
    T.held += 1;
    T.left += 1;
    const S = H.text || [];
    if (S.length) { const t = [].concat(S[(T.saidH || 0) % S.length]); T.saidH = (T.saidH || 0) + 1; for (const x of t) this.desc(String(x).replaceAll('{me}', u.name)); }
    this.mark(`${u.name}: ${H.label || '연결 고리를 붙든다'}. 「${T.cars[T.tail]}」이(가) 한 라운드 더 버틴다`);
    this.pop(u, '고리를 붙든다', 'buff');
    this.gauge('train:hold');
  }
  cutCar(kick = false) {
    const b = this.b, T = b.train, D = this.def.train;
    if (!T || T.tail <= T.min) return;
    const z = T.tail;
    for (const t of [].concat((kick && D.kick) || D.cut?.[z] || [])) this.desc(t);
    this.narrate([].concat((kick && D.kick) || D.cut?.[z] || []));
    T.tail = z - 1;
    T.left = T.every;
    T.held = 0;
    this.mark(`${ZONES[z]}번 칸 「${T.cars[z]}」이(가) 떨어져 나갔다. 이제 맨 뒤는 ${ZONES[T.tail]}번 칸 「${T.cars[T.tail]}」`);
    for (const m of b.units) if (m.zone >= z && m.side === 'enemy' && m.kind !== 'boss' && !m.dead) { m.dead = true; this.line(`→ ${m.name}: 칸과 함께 뒤로 멀어진다.`); this.gauge('train:shed'); }
    const caught = this.livingPlayers().filter((u) => u.zone >= z);
    for (const u of caught) {
      u.zone = T.tail;
      const d = this.damage(u, Math.max(1, Math.round(u.maxHp * (D.cold ?? 0.12))), true, true);
      this.line(`→ ${u.name}: 떨어지는 칸에서 앞칸으로 뛴다. 한파 ${d} 피해. HP ${u.hp}/${u.maxHp}`);
      this.checkDown(u);
    }
    for (const u of this.players()) if (u.zone > T.tail) u.zone = T.tail; // 쓰러진 사람도 안고 온다
    this.gauge(kick ? 'train:kick' : 'train:cut');
  }
  trainTick() {
    const T = this.b.train, D = this.def.train;
    if (!T) return;
    if (T.tail <= T.min) {
      if (!D.bare) return;
      for (const t of [].concat(D.bare.text || [])) this.desc(t);
      for (const u of this.livingPlayers()) { const d = this.damage(u, Math.max(1, Math.round(u.maxHp * (D.bare.pct ?? 0.08))), true, true); this.line(`→ ${u.name}: 한파 ${d} 피해. HP ${u.hp}/${u.maxHp}`); this.checkDown(u); }
      return;
    }
    T.left -= 1;
    if (T.left <= 0) this.cutCar();
    else this.line(`(맨 뒤의 ${ZONES[T.tail]}번 칸은 ${T.left}라운드 뒤에 떨어진다)`);
  }

  // ---------- 본 게임: 한쪽으로만 가는 줄 ----------
  // def.link = { to: 받는 사람 이름, gauge: 그 사람의 눈금, share: 한쪽 줄일 때 이쪽이 받는 비율, drain: 넘어간 피해 1%당 눈금, both: 고친 줄일 때 이쪽이 받는 비율, heal: 고친 줄의 라운드마다 회복(최대 체력 비율),
  //   cut: [고친 줄 수에 따라 적이 받는 피해 비율], dc: 줄을 고치는 판정, lines: [{ id, who?: 캐릭터, name, done, need?: 몇 번 이어 적어야 하나, pull?: 고치기 전까지 라운드마다 당겨지는 글, flip: [글] }],
  //   pen: { 캐릭터: { label, text: [[글]…] } }, smear: [[글]…], miss: [[글]…], snap: { label, desc, text, hurt }, awake: { text, dmgPct, broken, ally: 뒤늦게 끼어드는 allies의 id } }
  // 상태 b.link = { to, lines: [{ id, who, name, done, n, need, st: { by, round } | null }], n, pen, snap, awake }
  linkCut() { const L = this.b?.link, B = this.b?.beat; return this.b?.evac ? evacCut(this.b.evac, this.def.evac) : this.b?.bind ? bindCut(this.b.bind, this.def.bind) : this.b?.rule ? ruleCut(this.b.rule, this.def.rule) : this.b?.names ? namesCut(this.b.names, this.def.names) : this.b?.relay ? relayCut(this.b.relay) : this.b?.pole ? poleCut(this.b.pole) : this.b?.rec ? recCut(this.b.rec, this.def.rec) : this.b?.duet ? duetCut(this.b.duet) : this.b?.odds ? oddsCut(this.b.odds) : this.b?.tug ? tugCut(this.b.tug) : L ? (this.def.link.cut || [])[L.n] ?? 1 : B ? (B.awake ? 1 : (this.def.beat.cut || [])[B.n] ?? 1) : 1; }
  linkSay(key, list, me) {
    const T = [].concat(list || []);
    if (!T.length) return;
    const said = ((this.b.link.said ||= {})[key] = (this.b.link.said[key] || 0) + 1);
    const t = Array.isArray(T[0]) ? T[(said - 1) % T.length] : T;
    for (const x of t) this.desc(String(x).replaceAll('{me}', me?.name || ''));
    this.narrate(t.map((x) => String(x).replaceAll('{me}', me?.name || '')));
  }
  // 맞은 피해가 줄을 타고 간다
  linkShare(t, dmg) {
    const L = this.b.link, D = this.def.link;
    const l = L.lines.find((x) => x.who === t.charId);
    if (!l || dmg <= 0) return dmg;
    if (l.done) {
      const keep = Math.max(1, Math.round(dmg * (D.both ?? 0.75)));
      this.line(`→ 서로 이어진 줄이 ${dmg - keep}을(를) 나눠 든다.`);
      return keep;
    }
    const keep = Math.max(1, Math.round(dmg * (D.share ?? 0.5)));
    const loss = Math.max(1, Math.round(((dmg - keep) / t.maxHp) * 100 * (D.drain ?? 1)));
    this.line(`→ ${t.name}이(가) 맞은 것의 나머지가 줄을 타고 ${L.to}에게 두 배로 간다.`);
    this.gaugeAdd(D.gauge, -loss);
    return keep;
  }
  // 보조 행동: 한 사람이 지우고 다른 한 사람이 이어 적으면 줄이 ‘서로’로 바뀐다. 이어지지 않으면 다음 라운드 끝에 번진다
  async penLine(u, id) {
    const b = this.b, L = b.link, D = this.def.link;
    const l = L?.lines.find((x) => x.id === id);
    if (!l) return;
    if (l.done) return this.line(`${u.name}: 「${l.name}」은(는) 이미 서로 이어졌다.`);
    const P = D.pen?.[u.charId] || {};
    const boss = this.unit('boss');
    const r = await this.d20(u.checkB, D.dc ?? boss?.dc ?? 20, u);
    if (!r.ok) {
      this.linkSay(`miss${u.charId}`, D.miss, u);
      this.pop(u, '글씨가 번졌다', 'miss');
      return this.line(`${u.name}: ${P.label || '줄을 고친다'} 「${l.name}」 판정 ${r.total} / ${D.dc ?? boss?.dc ?? 20} 실패.`);
    }
    this.linkSay(`pen${u.charId}`, P.text, u);
    const alone = !this.partnerOf(u);
    if (l.st && (l.st.by !== u.id || (alone && l.st.round < b.round))) return this.flipLine(l, u);
    l.st = { by: u.id, name: u.name, round: b.round };
    this.pop(u, '반쪽을 고쳤다', 'buff');
    this.mark(`${u.name}: 「${l.name}」의 반쪽을 고쳤다. ${alone ? '다음 라운드에 한 번 더 이으면 고쳐진다' : `다음 라운드가 끝나기 전에 ${this.partnerOf(u).name}이(가) 같은 줄을 이으면 고쳐진다`}`);
  }
  flipLine(l, u) {
    const b = this.b, L = b.link, D = this.def.link;
    const S = (D.lines || []).find((x) => x.id === l.id) || {};
    l.st = null;
    l.n += 1;
    if (l.n < l.need) { this.linkSay(`half${l.id}`, S.half); this.mark(`「${l.name}」 ${l.n}/${l.need}. 한 번 더 이어 적으면 고쳐진다`); this.gauge('link:half'); return; }
    l.done = true;
    L.n += 1;
    this.linkSay(`flip${l.id}`, S.flip, u);
    this.pop(u, '서로 이어졌다', 'buff');
    this.mark(`「${l.name}」이(가) 「${S.done || l.name}」이(가) 되었다. 고친 줄 ${L.n}/${L.lines.length}. 상대가 받는 피해 ${Math.round(this.linkCut() * 100)}%`);
    this.gauge('link:flip');
    if (L.n >= L.lines.length) this.linkAwake();
  }
  linkAwake() {
    const b = this.b, L = b.link, A = this.def.link.awake || {};
    if (L.awake) return;
    L.awake = true;
    const boss = this.unit('boss');
    this.linkSay('awake', A.text);
    if (boss && !boss.dead) {
      b.veil = 0;
      b.broken = A.broken ?? 2;
      this.pop(boss, 'BREAK!', 'crit');
      this.mark(A.mark || `${this.nm(boss)}의 장막이 깨졌다. BREAK!`);
      if (A.dmgPct) { const d = this.damage(boss, Math.round(boss.maxHp * A.dmgPct / 100), true, true); this.line(`→ ${this.nm(boss)}에게 ${d} 피해. HP ${boss.hp}/${boss.maxHp}`); this.checkDown(boss); }
    }
    const al = A.ally && this.allyDef(A.ally);
    if (al && !b.allies.some((x) => x.id === al.id)) {
      b.allies.push({ id: al.id, name: al.name, note: al.note || '', plan: null, by: null, turn: 0, cool: {}, acts: al.acts.map((x) => ({ id: x.id, label: x.label, desc: x.desc || '' })) });
    }
    this.gauge('link:all');
  }
  // 줄을 그냥 끊는다: 길은 바로 열리지만 반동이 온다 (한 번)
  snapLine(u) {
    const b = this.b, L = b.link, S = this.def.link.snap;
    if (!L || !S || L.snapped || L.awake) return;
    L.snapped = true;
    this.linkSay('snap', S.text, u);
    const boss = this.unit('boss');
    if (boss && !boss.dead) { b.veil = 0; b.broken = Math.max(b.broken, 2); this.mark(`${u.name}: ${S.label}. ${this.nm(boss)}의 장막이 찢어진다`); }
    for (const x of this.livingPlayers()) { const d = this.damage(x, Math.max(1, Math.round(x.maxHp * (S.hurt ?? 0.12))), true, true); this.line(`→ ${x.name}: 끊긴 줄의 반동 ${d} 피해. HP ${x.hp}/${x.maxHp}`); this.checkDown(x); }
    this.gauge('link:snap');
  }
  linkTick() {
    const b = this.b, L = b.link, D = this.def.link;
    if (!L) return;
    for (const l of L.lines) {
      if (l.st && l.st.round < b.round) { l.st = null; this.linkSay('smear', D.smear); this.mark(`「${l.name}」의 반쪽 글씨가 번져서 도로 한쪽이 되었다`); this.gauge('link:smear'); }
      const S = (D.lines || []).find((x) => x.id === l.id) || {};
      if (!l.done && S.pull) { this.linkSay(`pull${l.id}`, S.pull); this.gauge('link:pull'); }
      if (l.done && l.who) {
        const u = this.livingPlayers().find((x) => x.charId === l.who);
        const h = u ? Math.min(u.maxHp - u.hp, Math.round(u.maxHp * (D.heal ?? 0.04))) : 0;
        if (h > 0) { u.hp += h; this.pop(u, `+${h}`, 'heal'); this.line(`→ 서로 이어진 줄로 온기가 온다. ${u.name} HP +${h}`); }
      }
    }
  }

  // ---------- 본 게임: 서로의 박자를 듣는 심장 ----------
  // def.beat = { who: 심장 임자, goal: 몇 땀, pairs: [{ 캐릭터: 'hit'|'rest'|'any' }], cut: [땀 수에 따라 적이 받는 피해 비율], heal: 맞았을 때 임자의 회복(최대 체력 비율),
  //   tell: { label, text: [[글]…] }, both|one|none: [[글]…], awake: { text, dmgPct, broken, heal, ally, mark }, after: { both: 매 라운드 두 사람 회복 비율 } }
  // 'hit'(쿵) = 치는 행동, 'rest'(쉼) = 거들거나 쉬는 행동. 제 박자는 상대만 듣는다. b.beat.shown[캐릭터]가 켜지면 본인도 안다
  beatSay(key, list, me) {
    const T = [].concat(list || []);
    if (!T.length) return;
    const B = this.b.beat;
    const said = ((B.said ||= {})[key] = (B.said[key] || 0) + 1);
    const t = Array.isArray(T[0]) ? T[(said - 1) % T.length] : T;
    for (const x of t) this.desc(String(x).replaceAll('{me}', me?.name || ''));
    this.narrate(t.map((x) => String(x).replaceAll('{me}', me?.name || '')));
  }
  beatCall(role) {
    const b = this.b, B = b?.beat, u = this.unit(role), y = u && this.partnerOf(u);
    if (!B || b.step !== 'declare' || !u || u.dead || !y || B.shown[y.charId]) return;
    B.shown[y.charId] = true;
    this.beatSay('tell', this.def.beat.tell?.text, u);
    this.mark(`${u.name}이(가) 박자를 불러 준다: ${y.name}은(는) 이번에 「${BEAT_WORD[B.now[y.charId]]}」`);
    this.host.emit();
  }
  beatShowAll() { const B = this.b.beat; if (B) for (const k of Object.keys(B.now)) B.shown[k] = true; }
  beatTick() {
    const b = this.b, B = b.beat, D = this.def.beat;
    if (!B) return;
    const us = this.livingPlayers();
    const ok = us.filter((u) => { const w = B.now[u.charId] || 'any'; return w === 'any' || (w === 'rest') === Boolean(this.isSupportMain(u, b.decl[u.id])); });
    const off = us.filter((u) => !ok.includes(u));
    const own = us.find((u) => u.charId === D.who);
    const heal = (u, pct) => { const h = Math.min(u.maxHp - u.hp, Math.round(u.maxHp * pct)); if (h > 0) { u.hp += h; this.pop(u, `+${h}`, 'heal'); this.line(`→ ${u.name}: 맥이 고르게 돈다. HP +${h}`); } };
    if (us.length && !off.length) {
      if (!B.awake) B.n += 1;
      this.beatSay('both', B.awake ? (D.after?.text || D.both) : D.both);
      this.mark(B.awake ? '두 박자가 맞았다' : `두 박자가 맞았다. 심장에 한 땀 ${B.n}/${B.goal}. 상대가 받는 피해 ${Math.round(this.linkCut() * 100)}%`);
      if (B.awake) for (const u of us) heal(u, D.after?.both ?? 0.04); else if (own) heal(own, D.heal ?? 0.05);
      this.gauge('beat:both');
      if (!B.awake && B.n >= B.goal) this.beatAwake();
    } else if (ok.length) {
      this.beatSay('one', D.one, off[0]);
      this.mark(`${off.map((u) => u.name).join(', ')}의 박자가 어긋났다 (이번 박자: 「${off.map((u) => BEAT_WORD[B.now[u.charId]]).join(', ')}」)`);
      this.gauge('beat:one');
    } else if (us.length) {
      this.beatSay('none', D.none);
      if (!B.awake && B.n > 0) { B.n -= 1; this.mark(`박자가 모두 어긋났다. 한 땀이 풀린다 ${B.n}/${B.goal}`); } else this.mark('박자가 모두 어긋났다');
      this.gauge('beat:none');
    }
    if (this.isOver()) return;
    B.i += 1;
    B.now = { ...D.pairs[B.i % D.pairs.length] };
    B.shown = {};
    if (B.awake || B.next || us.length < 2) this.beatShowAll();
    B.next = false;
  }
  beatAwake() {
    const b = this.b, B = b.beat, A = this.def.beat.awake || {};
    B.awake = true;
    const boss = this.unit('boss');
    this.beatSay('awake', A.text);
    for (const u of this.livingPlayers()) { const h = Math.min(u.maxHp - u.hp, Math.round(u.maxHp * (A.heal ?? 0.2))); if (h > 0) { u.hp += h; this.pop(u, `+${h}`, 'heal'); this.line(`→ ${u.name} HP +${h}`); } }
    if (boss && !boss.dead) {
      b.veil = 0;
      b.broken = A.broken ?? 2;
      this.pop(boss, 'BREAK!', 'crit');
      this.mark(A.mark || `${this.nm(boss)}의 장막이 깨졌다. BREAK!`);
      if (A.dmgPct) { const d = this.damage(boss, Math.round(boss.maxHp * A.dmgPct / 100), true, true); this.line(`→ ${this.nm(boss)}에게 ${d} 피해. HP ${boss.hp}/${boss.maxHp}`); this.checkDown(boss); }
    }
    const al = A.ally && this.allyDef(A.ally);
    if (al && !b.allies.some((x) => x.id === al.id)) {
      b.allies.push({ id: al.id, name: al.name, note: al.note || '', plan: null, by: null, turn: 0, cool: {}, acts: al.acts.map((x) => ({ id: x.id, label: x.label, desc: x.desc || '' })) });
    }
    this.gauge('beat:all');
  }

  // ---------- 20차: 게이지 ----------
  gauge(evt) {
    const b = this.b;
    if (!b?.gauges?.length) return;
    const rules = this.def.gaugeRules || {};
    // `사건@법칙id`가 있으면 그 법칙이 살아 있는 라운드에는 그 값을 쓴다 ({}면 오르내리지 않음)
    const rule = (b.law?.id && !b.lawCut && rules[`${evt}@${b.law.id}`]) || rules[evt];
    if (!rule) return;
    for (const [id, d] of Object.entries(rule)) this.gaugeAdd(id, d);
  }
  gaugeAdd(id, d) {
    const g = (this.b.gauges || []).find((x) => x.id === id);
    if (!g || !d) return;
    const before = g.v;
    g.v = Math.max(0, Math.min(g.max, g.v + d));
    if (g.v !== before) this.mark(g.eye ? `${g.label}: ${d > 0 ? (d >= 25 ? '크게 오른다' : '오른다') : (d <= -25 ? '크게 내려간다' : '내려간다')}` : `${g.label} ${d > 0 ? '+' : ''}${g.v - before} → ${g.v}${g.max === 100 ? '%' : ''}`);
  }
  // 눈금이 정해진 선에 닿으면 한 번 터지는 일 (승급 폭주, 증원 도착 등)
  // def.gaugeBurst = [{ id, min?, max?, text, fx: { hit, dmgPlus, charge, veil, hurt(최대 체력 비율), gauge, share, stun } }]
  gaugeBursts() {
    const b = this.b;
    (this.def.gaugeBurst || []).forEach((g, i) => {
      b.burst ||= {};
      if (b.burst[i] && !g.repeat) return; // repeat: 눈금이 다시 차면 또 터진다
      const v = this.gaugeOf(g.id);
      if (v == null || (g.min != null && v < g.min) || (g.max != null && v > g.max)) return;
      if ((g.fx?.veil || 0) < 0 && (b.broken > 0 || (this.def.layers && b.layers <= 0))) return; // 이미 벗겨진 장막은 또 터뜨릴 수 없다. 다시 덮일 때까지 눈금을 쥐고 기다린다
      b.burst[i] = true;
      const boss = this.unit('boss');
      const fx = g.fx || {};
      for (const t of [].concat(g.text || [])) this.desc(t);
      if (g.text) this.narrate(g.text);
      if (boss && !boss.dead) {
        if (fx.hit) boss.hit += fx.hit;
        if (fx.dmgPlus) boss.dmgPlus += fx.dmgPlus;
        if (fx.charge) boss.status.charged = 1;
        if (fx.stun) { boss.status.stun = 2; }
        if (fx.veil > 0) { b.veilMax += fx.veil; if (b.broken <= 0) b.veil = Math.min(b.veilMax, b.veil + fx.veil); }
        if (fx.veil < 0) this.cutVeil(-fx.veil, null);
        if (fx.bossHurt) { const d = this.damage(boss, Math.round(boss.maxHp * fx.bossHurt), true); this.line(`→ ${this.nm(boss)}: ${d} 피해. HP ${boss.hp}/${boss.maxHp}`); this.checkDown(boss); }
      }
      if (fx.hurt) for (const x of this.livingPlayers()) { const d = this.damage(x, Math.round(x.maxHp * fx.hurt), true); this.line(`→ ${x.name}: ${d} 피해. HP ${x.hp}/${x.maxHp}`); this.checkDown(x); }
      if (fx.share) for (const x of this.livingPlayers()) x.status.intel = 2;
      for (const [gid, d] of Object.entries(fx.gauge || {})) { const q = b.gauges.find((y) => y.id === gid); if (q) { q.v = Math.max(0, Math.min(q.max, q.v + d)); if (q.eye) continue; this.mark(`${q.label} ${d > 0 ? '+' : ''}${d} → ${q.v}${q.max === 100 ? '%' : ''}`); } }
      if (g.note) this.mark(g.note);
      if (g.flag) this.host.s.flags[g.flag] = true;
    });
  }
  gaugeOf(id) { return this.b?.gauges?.find((x) => x.id === id)?.v ?? null; }
  lawFx() { return this.b?.lawCut ? {} : this.b?.law?.fx || {}; }

  // 본 게임: 지문을 읽는 적. 법칙(law)에 by가 있으면, 맞는 기술을 쓴 사람이 그 라운드의 법칙을 지운다
  // law.by = { 기술 fx: '지울 때 나오는 글' }
  cutLaw(decl, order) {
    const b = this.b;
    const by = b.law?.by;
    if (!by || b.lawCut) return;
    for (const u of order) {
      const m = decl[u.id]?.main;
      const fx = m?.kind === 'skill' && !m.gone ? kitSkill(this.host.s.players[u.id].char, m.id)?.fx : m?.kind === 'ult' ? this.host.s.players[u.id].char.ult?.kind : null;
      if (!fx || !by[fx]) continue;
      b.lawCut = u.id;
      this.mark(`${this.def.lawWord || '법칙'} 「${b.law.name}」을(를) ${u.name}이(가) 지운다. 이번 라운드 효과 없음.`);
      this.desc(by[fx]);
      if (this.def.lawCutVeil && this.unit('boss') && !this.unit('boss').dead) this.cutVeil(this.def.lawCutVeil, u);
      this.gauge('law:cut');
      if (b.law.fx?.rewind) for (const x of this.livingPlayers()) this.rewindClose(x);
      return;
    }
  }

  // 본 게임: 거꾸로 흐르는 모래. law.fx.rewind = { pct(최대 체력 비율), text(상처가 먼저 날 때 글) }
  // 라운드가 시작될 때 상처가 먼저 난다. 그 라운드에 적의 공격을 맞으면 피해 대신 상처가 닫히고, 피하면 남는다
  rewindStart() {
    const b = this.b;
    for (const u of this.players()) u.rw = null;
    const R = this.lawFx().rewind;
    if (!R || b.broken > 0 || this.unit('boss')?.dead) return;
    for (const t of [].concat(R.text || [])) this.desc(t);
    for (const u of this.livingPlayers()) {
      const d = Math.max(0, Math.min(u.hp - 1, Math.round(u.maxHp * (R.pct ?? 0.1))));
      u.hp -= d;
      u.rw = d;
      if (d) { this.pop(u, `-${d}`, 'hurt'); this.line(`→ ${u.name}: 아직 맞지 않은 상처가 먼저 난다. HP ${u.hp}/${u.maxHp} (-${d})`); }
    }
  }
  rewindClose(v, hit = false) {
    const back = Math.min(v.maxHp - v.hp, v.rw || 0);
    const had = v.rw > 0;
    if (v.rw == null) return;
    v.hp += back;
    v.rw = 0;
    if (had) { this.pop(v, `+${back}`, 'heal'); this.line(`→ ${v.name}: ${hit ? '맞은 자리에서 ' : ''}상처가 거꾸로 닫힌다. HP ${v.hp}/${v.maxHp} (+${back})`); if (hit) this.gauge('rewind:closed'); }
    else if (hit) this.line(`→ ${v.name}: 이미 닫힌 상처다. 아무 일도 없다.`);
  }

  // ---------- 보정 ----------
  hitMod(u) {
    const s = u.status;
    return (u.well ? 1 : 0) + (s.steady ? 2 : 0) + (s.night ? 4 : 0) + (s.boon ? 6 : 0) - (s.bane ? 6 : 0) + (s.intel ? 3 : 0) + (s.feast ? 3 : 0) + (s.divine ? 5 : 0) - (s.sick ? 3 : 0) + (u.cond?.hit || 0) - (s.chill ? 3 : 0) + (s.inherit ? 3 : 0) + (s.noted ? 3 : 0) - (s.drowsy ? 3 : 0) - (s.unlucky ? 4 : 0) + (u.eqHit || 0) + (u.dish?.rounds > 0 ? u.dish.check || 0 : 0);
  }
  defMod(u) {
    const s = u.status;
    return (s.boon ? 6 : 0) - (s.bane ? 6 : 0) + (s.divine ? 3 : 0) - (s.sick ? 2 : 0) + (u.cond?.def || 0) + (u.eqDef || 0);
  }
  dmgMod(u) {
    const s = u.status;
    return (s.boon ? 2 : 1) * (s.bane ? 0.5 : 1) * (s.feast ? 1.2 : 1) * (s.divine ? 1.5 : 1) * (u.eqDmg || 1) * (u.cond?.dmg || 1) * (s.inherit ? 1.3 : 1) * (s.noted ? 1.3 : 1) * (u.dish?.rounds > 0 ? 1 + (u.dish.atkPct || 0) : 1);
  }

  // 본 게임 25챕터 뒤: 서로의 보증인. 둘 다 서 있으면 피해 1.06배, 혼자 남으면 0.85배
  vowMul(u) {
    if (u.kind !== 'player' || this.b.pvp || !this.host.s.flags?.vow_signed) return 1;
    const y = this.partnerOf(u);
    return y && !y.dead ? 1.06 : 0.85;
  }

  // 판정: d20 + floor(능력치/2) + 보정. 자연 20이나 8 이상 넘기면 대성공, 자연 1이나 8 이상 모자라면 대실패
  async d20(bonus, dc, u = null) {
    let die = await this.roll(20);
    if (u) die = await this.fate(u, die);
    const total = die + bonus;
    const res = die === 20 || total >= dc + 8 ? 'crit' : die === 1 || total <= dc - 8 ? 'fumble' : total >= dc ? 'hit' : 'miss';
    return { die, total, res, ok: res === 'crit' || res === 'hit' };
  }

  // 행운(패시브): 라운드마다 한 번, 눈이 7 이하로 나오면 다시 굴려 높은 쪽을 쓴다.
  // 불운(필살기 반동): 눈이 14 이상이면 다시 굴려 낮은 쪽을 쓴다
  async fate(u, die) {
    if (u.status?.unlucky) {
      if (die < 14) return die;
      const again = await this.roll(20);
      this.line(`→ 불운: ${u.name}의 주사위 ${die}이(가) 발밑의 돌부리에 걸린다. 다시 굴려 ${again}. 낮은 쪽 ${Math.min(die, again)}을(를) 쓴다.`);
      return Math.min(die, again);
    }
    const F = this.host.s.flags || {};
    if (this.b.odds?.inv) return die; // 뒤집힌 방에서는 바람이 방향을 안 바꾼다
    if (F.luck_spent) {
      // 31챕터 뒤: 다시 굴리지 않는다. 낮은 눈이 나오면 숨을 고른다 (라운드마다 한 번)
      if (u.passive !== 'luck' || die > 7 || u.luckRound === this.b.round) return die;
      u.luckRound = this.b.round;
      u.mp = Math.min(u.maxMp, u.mp + 8);
      u.status.steady = Math.max(u.status.steady || 0, 2);
      this.line(`→ 제 주사위: ${u.name}의 눈은 ${die}. 나온 대로 받는다. 숨을 고른다. (MP +8, 다음 라운드까지 판정 안정)`);
      return die;
    }
    const half = F.luck_half && u.kind === 'player';
    if ((u.passive !== 'luck' && !half) || die > (u.passive === 'luck' ? 7 : 5)) return die;
    if (u.luckRound !== this.b.round) { u.luckRound = this.b.round; u.luckN = 0; }
    if (u.luckN >= (F.luck_self && u.passive === 'luck' ? 2 : 1)) return die;
    u.luckN += 1;
    const again = await this.roll(20);
    if (F.luck_self || half) {
      // 24챕터의 정산 뒤로는 값이 이쪽으로 온다
      const who = half ? this.livingPlayers() : [u], pct = half ? 0.015 : 0.03;
      const cost = who.map((x) => { const c = Math.min(x.hp - 1, Math.max(1, Math.round(x.maxHp * pct))); x.hp -= Math.max(0, c); return `${x.name} HP -${Math.max(0, c)}`; });
      this.line(`→ 행운: ${u.name}의 주사위 ${die}. 다시 굴려 ${again}. 높은 쪽 ${Math.max(die, again)}을(를) 쓴다. ${half ? '둘이 나누어 낸다' : '본인 부담'} (${cost.join(', ')})`);
      return Math.max(die, again);
    }
    this.line(`→ 행운: ${u.name}의 주사위 ${die}. 바람이 한 번 방향을 바꾼다. 다시 굴려 ${again}. 높은 쪽 ${Math.max(die, again)}을(를) 쓴다.`);
    return Math.max(die, again);
  }

  // ---------- 시작 ----------
  resume(bossDef, { check, checkFor }) {
    this.check = check;
    this.checkFor = checkFor;
    this.def = bossDef;
  }

  // 저장에서 이어 갈 때: 해결 도중이었으면 그 라운드 선언부터 다시
  resumeRun() {
    const b = this.b;
    if (!b || b.over) return;
    if (b.step === 'resolve') { b.step = 'declare'; b.decl = {}; }
    this.host.s.phase = 'battle';
    this.host.emit();
  }

  async setup(bossDef, { check, checkFor }) {
    this.check = check;
    this.checkFor = checkFor;
    this.def = bossDef;
    const s = this.host.s;
    const roles = ['host', 'guest'].filter((r) => s.players[r].hp > 0 && !s.players[r].dead);
    const pvp = Boolean(bossDef.pvp);
    // 본 게임: 이겨도 져도 이야기가 이어지는 싸움에서는 죽지 않고 쓰러진다 (남은 사람이 싸우는 것을 끝까지 본다)
    const node = this.host.node(s.battleNode);
    this.rescue = !pvp && Boolean(node?.revive || node?.lose);
    const units = [];
    for (const r of roles) units.push(this.makePlayerUnit(r, pvp));
    if (pvp) { units[0].zone = 1; if (units[1]) units[1].zone = 2; }
    let notes = [];
    if (!pvp) {
      // 17차(유림): 전투 전체 체력을 높이고 난이도를 조금 올렸다. 적 명중 +1
      // 18차(유림 "너무 쉬움"): 적 체력 ×1.35, 적 명중 +2, 적 피해 ×1.15
      const mk = (def, kind, id) => this.makeFoe(def, kind, id);
      const boss = mk(bossDef, 'boss', 'boss');
      if (bossDef.disguise) boss.disguised = true;
      units.push(boss);
      (bossDef.minions || []).forEach((m, i) => {
        if (m.unless && check(m.unless)) { if (m.goneNote) notes.push(m.goneNote); return; }
        units.push(mk(m, 'minion', `m${i}`));
      });
      (bossDef.objects || []).forEach((o, i) => {
        if (o.unless && check(o.unless)) { if (o.goneNote) notes.push(o.goneNote); return; }
        units.push({
          id: `o${i}`, side: 'enemy', kind: 'object', name: o.name, zone: zoneOfCell(o.at),
          hp: o.hpRaw ?? Math.round(o.hp * ENEMY_HP), maxHp: o.hpRaw ?? Math.round(o.hp * ENEMY_HP), dc: (o.def || 8) + ENEMY_DC, hit: 0, agi: -99,
          range: 0, move: 0, dmgN: 0, dmgPlus: 0, status: {}, anchor: Boolean(o.anchor), see: o.see || null, seen: !o.see,
          onBreak: o.onBreak || null, decoy: Boolean(o.decoy), label: o.label || null, twin: Boolean(o.twin), hold: Boolean(o.hold), fuse: Boolean(o.fuse),
        });
      });
    }
    const veil = pvp ? 0 : (bossDef.veil ?? DEFAULT_VEIL);
    s.battle = {
      name: bossDef.name || '대련', pvp, round: 1, units, lines: [], mods: notes.concat(bossDef.note ? [].concat(bossDef.note) : []),
      step: 'declare', decl: {}, res: [], pending: [], cut: null,
      pattern: pvp ? [] : (bossDef.pattern || [{ type: 'attack', tell: '공격해 온다', text: '공격!' }]), patternIdx: 0, intent: null,
      veil, veilMax: veil, broken: 0, phaseDone: {}, phaseHold: null,
      erosion: pvp ? null : (bossDef.erosion || null),
      used: {}, cardDefs: pvp ? [] : cardsOf(bossDef),
      mend: Boolean(!pvp && bossDef.mend), survive: bossDef.survive || 0, surviveLabel: bossDef.surviveLabel || '',
      immortal: Boolean(bossDef.immortal),
      train: !pvp && bossDef.train ? { cars: bossDef.train.cars, tail: ZMAX, left: bossDef.train.every || 2, every: bossDef.train.every || 2, held: 0, min: bossDef.train.min ?? 1, hold: bossDef.train.hold ? { label: bossDef.train.hold.label, desc: bossDef.train.hold.desc || '', max: bossDef.train.hold.max ?? 1 } : null } : null,
      link: !pvp && bossDef.link ? {
        to: bossDef.link.to, n: 0, awake: false, snapped: false,
        lines: bossDef.link.lines.filter((l) => !l.if || check(l.if)).map((l) => ({ id: l.id, who: l.who || null, name: l.name, doneName: l.done || l.name, done: false, n: 0, need: l.need || 1, st: null })),
        pen: Object.fromEntries(Object.entries(bossDef.link.pen || {}).map(([k, v]) => [k, v.label])), penDesc: bossDef.link.penDesc || '',
        snap: bossDef.link.snap ? { label: bossDef.link.snap.label, desc: bossDef.link.snap.desc || '' } : null,
        cut: bossDef.link.cut || [], share: bossDef.link.share ?? 0.5,
      } : null,
      beat: !pvp && bossDef.beat ? { who: bossDef.beat.who, n: 0, goal: bossDef.beat.goal || 6, i: 0, now: { ...bossDef.beat.pairs[0] }, shown: {}, awake: false, cut: bossDef.beat.cut || [], label: bossDef.beat.label || '심장', tell: bossDef.beat.tell?.label || '박자를 불러 준다' } : null,
      tug: !pvp && bossDef.tug ? newTug(bossDef.tug) : null, // 줄다리기 (js/tug.js)
      still: !pvp && bossDef.still ? newStill(bossDef.still) : null, // 멈춘 땅 (js/still.js)
      odds: !pvp && bossDef.odds ? newOdds(bossDef.odds) : null, // 외상 장부 (js/odds.js)
      duet: !pvp && bossDef.duet ? newDuet(bossDef.duet) : null, // 공범의 합 (js/duet.js)
      rec: !pvp && bossDef.rec ? newRec(bossDef.rec) : null, // 증언과 서기 (js/rec.js)
      pole: !pvp && bossDef.pole ? newPole(bossDef.pole, units.filter((x) => x.charId).map((x) => x.charId)) : null, // 깃발과 종 (js/pole.js)
      relay: !pvp && bossDef.relay ? newRelay(bossDef.relay, check) : null, // 온 손들 (js/relay.js)
      names: !pvp && bossDef.names ? newNames(bossDef.names, s, units, check) : null, // 빼앗긴 이름 (js/names.js)
      rule: !pvp && bossDef.rule ? newRule(bossDef.rule, check) : null, // 규칙 뒤집기 (js/rule.js)
      bind: !pvp && bossDef.bind ? newBind(bossDef.bind, check) : null, // 제본 (js/bind.js)
      evac: !pvp && bossDef.evac ? newEvac(bossDef.evac, check) : null, // 노란 선 (js/evac.js)
      layers: pvp ? 0 : bossDef.layers || 0, // 여러 겹 장막: BREAK마다 한 겹씩 벗겨지고, 다 벗겨지면 다시 덮이지 않는다
      disguise: bossDef.disguise ? { as: bossDef.disguise.as, see: bossDef.disguise.see || null } : null,
      bgm: bossDef.bgm || (pvp ? 'boss_duel' : 'boss'), obs: {}, over: null, img: bossDef.img || null,
      // 20차: 전투 게이지 (대피율·안전도·여론·정체 은폐도 등), 라운드마다 바뀌는 법칙
      gauges: pvp ? [] : (bossDef.gauges || []).map((g) => ({ id: g.id, label: g.label, v: g.start ?? 0, max: g.max ?? 100, good: g.good || 'up', hint: g.hint || null, eye: g.eye || null })),
      law: null, lawNext: null, lawIdx: 0, lawCut: null, lawWord: bossDef.lawWord || null, lawEar: bossDef.lawEar || null, // lawEar: 다음 법칙을 그 캐릭터만 듣는다. gauges[].eye: 그 눈금을 그 캐릭터만 본다
      // 20차: 갈라진 시야 — 동료 선언이 보이지 않고(blind), 라운드마다 감각 신호 하나만 보낸다(signals)
      blind: !pvp && Boolean(bossDef.blind), signals: pvp ? null : (bossDef.signals || null), sigLog: [],
      // 22차 Part 2: 거짓 알림(lies) · 소거와 덮어쓰기(erase)
      alert: null, alertStreak: 0, erased: [], eraseMode: !pvp && Boolean(bossDef.erase),
      // 본 게임: 함께 싸우는 사람 (allies) — 라운드마다 하나씩 움직이고, 무엇을 할지는 두 사람이 부탁할 수 있다
      allies: pvp ? [] : (bossDef.allies || []).filter((a) => !a.late && (!a.if || check(a.if))).map((a) => ({
        id: a.id, name: a.name, note: a.note || '', plan: null, by: null, turn: 0, cool: {},
        acts: a.acts.filter((x) => !x.if || check(x.if)).map((x) => ({ id: x.id, label: x.label, desc: x.desc || '' })),
      })),
    };
    if (s.battle.train) for (const u of units) if (u.kind === 'player') u.zone = ZMAX; // 맨 뒤 칸에서 시작한다
    if (!pvp && bossDef.laws?.length) { s.battle.law = bossDef.laws[0]; s.battle.lawNext = bossDef.laws[1 % bossDef.laws.length]; s.battle.lawIdx = 0; }
    this.foodLines(units);
    // 20차: 시작 효과 (이야기에서 미리 준비한 것)
    for (const f of (pvp ? [] : bossDef.startFx || [])) {
      const who = units.filter((x) => x.kind === 'player' && (!f.char || x.charId === f.char) && check(f.if));
      if (!who.length) continue;
      for (const x of who) Object.assign(x.status, f.status || {});
      for (const [gid, d] of Object.entries(f.gauge || {})) { const g = s.battle.gauges.find((y) => y.id === gid); if (g) g.v = Math.max(0, Math.min(g.max, g.v + d)); }
      if (f.veil) s.battle.veil = Math.max(0, s.battle.veil - f.veil);
      if (s.battle.odds && f.debt) s.battle.odds.debt = Math.max(0, s.battle.odds.debt + f.debt);
      if (s.battle.odds && f.oddsShow) s.battle.odds.shown = { rate: true, limit: true };
      if (s.battle.duet && f.duet) s.battle.duet.pool = Math.max(0, Math.min(s.battle.duet.max, s.battle.duet.pool + f.duet));
      if (s.battle.duet && f.duetShow) s.battle.duet.shown = Object.fromEntries(units.filter((x) => x.charId).map((x) => [x.charId, true]));
      if (s.battle.rec && f.rec) s.battle.rec.n = Math.max(0, Math.min(s.battle.rec.max - 1, s.battle.rec.n + f.rec));
      if (s.battle.pole && f.bell) s.battle.pole.n = Math.max(0, Math.min(s.battle.pole.max - 1, s.battle.pole.n + f.bell));
      if (s.battle.pole && f.windStill) s.battle.pole.turn = Object.fromEntries(Object.keys(s.battle.pole.turn).map((c) => [c, []]));
      if (s.battle.pole && f.poleShow) s.battle.pole.shown = true;
      if (s.battle.relay && f.relayShow) s.battle.relay.shown = true;
      if (s.battle.relay && f.tale) this.relayMore(f.tale);
      if (s.battle.rule && f.ruleShow) s.battle.rule.shown = true;
      if (s.battle.rule && f.ruleCalm) s.battle.rule.calm = true;
      if (s.battle.bind && f.bindShow) s.battle.bind.shown = true;
      if (s.battle.bind && f.bindCalm) s.battle.bind.calm += f.bindCalm;
      if (s.battle.bind && f.bindEasy) s.battle.bind.easy = true;
      if (s.battle.evac && f.evacShow) s.battle.evac.shown = true;
      if (s.battle.evac && f.evacCalm) s.battle.evac.calm += f.evacCalm;
      if (s.battle.names && f.nameBack) s.battle.names.n = Math.min(s.battle.names.need - 2, s.battle.names.n + f.nameBack);
      if (s.battle.rec && f.recTold) for (const c of Object.keys(s.battle.rec.cur.seen)) s.battle.rec.cur.told[c] = true;
      if (f.text) this.mark(f.text);
    }
    if (pvp) {
      for (const t of [].concat(bossDef.intro || '두 사람이 마주 선다. 목숨을 걸지 않는 싸움이다. 한쪽이 쓰러지면 끝난다.')) this.desc(t);
      this.narrate(bossDef.intro || '두 사람이 마주 선다.');
      this.mark('대련: 서로의 선언은 보이지 않는다 (은밀 선언).');
    } else {
      if (bossDef.intro) { for (const t of [].concat(bossDef.intro)) this.desc(t); this.narrate(bossDef.intro); }
      this.mark(`${bossDef.name}의 장막 ${veil}칸${bossDef.layers ? ` × ${bossDef.layers}겹` : ''}. 장막이 남아 있으면 받는 피해가 ${bossDef.veilCut ? `${Math.round(bossDef.veilCut * 100)}%로 준다` : '절반이다'}. 장막을 다 깎으면 BREAK.${bossDef.layers ? ' 겹을 다 벗기면 다시 덮이지 않는다.' : ''}`);
      if (s.battle.erosion) this.mark('이 적은 정신을 갉아먹는다. 침식이 쌓이면 헛것이 보이고, 가득 차면 공황에 빠질 수 있다.');
    }
    if (s.battle.names) { this.namesSay('open'); this.namesSteal(); }
    if (s.battle.rule) this.ruleSay('open');
    if (s.battle.bind) this.bindSay('open');
    if (s.battle.evac) { this.evacSay('open'); this.evacCity(); }
    this.line(`── 라운드 1 ──`);
    this.observe();
    this.host.s.phase = 'battle';
    this.host.emit();
  }

  makeFoe(def, kind, id) {
    const hp = Math.round((def.hpRaw ?? def.hp * ENEMY_HP) * HP_MUL);
    return {
      id, side: 'enemy', kind, name: def.name, zone: zoneOfCell(def.at), hp, maxHp: hp,
      dc: (def.def ?? 10) + ENEMY_DC, tags: def.tags || [], hit: (def.hit ?? 4) + ENEMY_HIT + 2, agi: def.agi ?? 3,
      range: rangeZ(def.range ?? 1), move: def.move ? 1 : 0, dmgN: def.dmg?.[0] ?? 1, dmgPlus: def.dmg?.[1] ?? 0,
      weak: def.weak || [], status: {}, elite: Boolean(def.elite),
    };
  }

  makePlayerUnit(r, pvp) {
    const s = this.host.s;
    const p = s.players[r];
    const cb = playerCombat(p.char);
    const fx = eqFx(p, this.host.ch);
    const status = {};
    if (p.meal?.kind === 'divine') status.divine = 5;
    if (p.meal?.kind === 'good') status.feast = 3;
    if (p.meal?.kind === 'bad') status.sick = 3;
    // 전식(戰食): 먹어 둔 요리 기운을 전투에 가지고 들어간다
    const dish = p.meal?.kind === 'dish' && p.meal.dish ? { ...p.meal.dish, name: p.meal.name, rounds: p.meal.dish.rounds || 99 } : null;
    p.meal = null;
    // 바깥과 같은 눈금: 장비로 늘어난 최대 체력·마력까지 그대로 가지고 들어간다
    const maxHp = p.maxHp || cb.maxHp;
    // 과부하 후유증: 지난 전투를 끝낸 과부하 단계만큼 다음 전투들에 남는다
    const resid = Math.max(0, Math.min(3, p.vars?.afterOver?.lv || 0));
    const maxMp = Math.round((p.maxMp || cb.maxMp) * (1 - 0.15 * resid)) + (dish?.maxMp || 0);
    return {
      id: r, side: pvp && r === 'guest' ? 'rival' : 'party', kind: 'player', name: p.char.name, dish, passive: p.char.passive || null, well: p.char.passive === 'hearty' && (p.food ?? 0) >= 70,
      zone: cb.zone, hp: Math.max(1, Math.min(maxHp, Math.round(p.hp ?? maxHp))), maxHp,
      mp: Math.min(maxMp, Math.round(p.mp ?? p.maxMp ?? cb.maxMp) + (dish?.maxMp || 0)), maxMp,
      def: cb.def + (fx.defense || 0), mdef: cb.mdef + (fx.mdef || 0), checkB: cb.checkB, mindB: cb.mindB,
      base: cb.base, power: cb.power, range: Math.min(ZMAX, cb.range + ((fx.range || 0) >= 2 ? 1 : 0)), agi: cb.agi, sense: cb.sense, mind: cb.mind,
      status, over: 0, ero: 0, cutUsed: false, ultLeft: (!pvp && this.def?.ultPlus?.[p.char.id]?.uses) || p.char.ult?.uses || 0, resid, darkCore: Boolean(p.char.darkCore), eroLabel: p.char.eroLabel || null, charId: p.char.id,
      eqDmg: 1 + (fx.dmg || 0), eqHit: (fx.hit || 0) - resid * 2, eqDef: 0,
      eqRecoil: Math.max(0, Math.min(0.9, fx.recoil || 0)), // 장비: 과부하·필살기 반동을 이 비율만큼 덜 받는다
      cond: p.cond && p.cond !== 'normal' && COND[p.cond] ? { key: p.cond, name: COND[p.cond].name, why: p.condWhy || '', hit: COND[p.cond].hit, def: COND[p.cond].def, dmg: COND[p.cond].dmg } : null,
    };
  }

  foodLines(units) {
    for (const u of units) {
      if (u.cond?.key === 'good') this.mark(`${u.name}: 컨디션 좋음${u.cond.why ? ` (${u.cond.why})` : ''}. 판정 +2, 방어 +1, 주는 피해 1.1배.`);
      else if (u.cond?.key === 'bad') this.mark(`${u.name}: 컨디션 나쁨${u.cond.why ? ` (${u.cond.why})` : ''}. 판정 -2, 방어 -2, 주는 피해 0.9배.`);
      if (u.dish) this.mark(`${u.name}: 전식 「${u.dish.name}」 기운. ${dishText(u.dish)}.`);
      if (u.status?.divine) this.mark(`${u.name}: 천상의 맛 기운. 5라운드 동안 판정 +5, 방어 +3, 피해 1.5배.`);
      else if (u.status?.feast) this.mark(`${u.name}: 든든하게 먹었다. 3라운드 동안 판정 +3, 피해 1.2배.`);
      else if (u.status?.sick) this.mark(`${u.name}: 먹은 것이 탈이 났다. 3라운드 동안 판정 -3, 방어 -2.`);
    }
  }

  // ---------- ① 관측·예고 ----------
  // 보스가 다음에 할 일을 정하고, 사람마다 다르게 보이는 예고 문장을 만든다
  observe() {
    const b = this.b;
    const boss = this.unit('boss');
    b.obs = {};
    b.intent = null;
    // 되돌리기 필살기용: 라운드가 시작될 때의 체력을 적어 둔다
    b.snaps = (b.snaps || []).concat(Object.fromEntries(this.players().map((x) => [x.id, { hp: x.hp }]))).slice(-4);
    this.rollAlert();
    this.rollErase();
    this.planAllies();
    if (!b.pvp && boss && !boss.dead) {
      if (b.still && b.units.some((x) => x.st === undefined)) this.stillCheck();
      if (b.still && this.isStill(boss)) {
        b.intent = this.stillIntent(boss);
      } else if (b.broken > 0) {
        b.intent = { type: 'none', tell: '장막이 무너졌다. 아무것도 하지 못한다.', text: '' };
      } else {
        const pat = b.pattern[b.patternIdx % b.pattern.length];
        b.patternIdx += 1;
        const target = this.aggroTarget(boss);
        const it = { ...pat, target: target?.id || null };
        if (pat.type === 'area') it.zone = pat.shape === 'all' ? null : (pat.from === 'self' ? boss.zone : target?.zone ?? 0);
        if (boss.status.stun) it.stunned = true;
        b.intent = it;
      }
    }
    for (const u of this.livingPlayers()) {
      const lines = [];
      const it = b.intent;
      if (it) {
        lines.push({ t: it.tell || it.text || '…', kind: 'tell' });
        // 비대칭 예고: 그 캐릭터 화면에만 보이는 한 줄
        const own = it.tellBy?.[this.host.s.players[u.id]?.char?.id];
        if (own) lines.push({ t: own, kind: 'tell', own: true });
        if (it.type === 'area') lines.push({ t: it.zone == null ? '전장 전체가 범위다. 피할 곳이 없다.' : `범위: ${ZONES[it.zone]}번 칸`, kind: 'zone' });
        const tgt = it.target ? this.unit(it.target) : null;
        if (tgt && it.type !== 'area' && it.type !== 'none' && it.type !== 'charge') {
          // 감각이 날카롭거나 감지형이면 누구를 노리는지 보인다
          const sharp = u.sense >= 30 || this.host.s.players[u.id].char.skillType === 'sensing';
          if (sharp) lines.push({ t: `노리는 쪽: ${tgt.id === u.id ? '나' : tgt.name}`, kind: 'aim' });
          else if (tgt.id === u.id && u.mind >= 30) lines.push({ t: '등줄기가 서늘하다. 나를 노린다.', kind: 'aim' });
        }
        // 침식 50% 이상: 헛것 예고가 섞인다
        if (u.ero >= 50 && b.pattern.length > 1 && it.type !== 'none') {
          const fake = b.pattern.find((x) => x.tell !== it.tell);
          if (fake) {
            const f = { t: fake.tell, kind: 'tell' };
            if ((b.round + u.id.length) % 2) lines.unshift(f); else lines.push(f);
          }
        }
      }
      const law = b.law;
      if (law) {
        lines.unshift({ t: `지금 ${this.def.lawWord || '법칙'}: 「${law.name}」 ${law.text || ''}${law.how ? ` ${law.how}` : ''}`, kind: 'zone' });
        const ear = this.def.lawEar;
        if (ear && b.lawNext && this.host.s.players[u.id]?.char?.id !== ear) lines.push({ t: `다음 ${this.def.lawWord || '법칙'}은(는) ${this.players().find((x) => x.charId === ear)?.name || '동료'}에게만 들린다. 대사칸으로 물어보자.`, kind: 'zone' });
        else if (b.lawNext && (b.lawNext !== law || ear)) lines.push({ t: `다음 라운드 ${this.def.lawWord || '법칙'} 예고: 「${b.lawNext.name}」 ${b.lawNext.tell || ''}`, kind: 'zone' });
      }
      // 20차: 그 캐릭터 눈에만 보이는 것 (sightBy {charId: [{if, t}]})
      for (const sgt of [].concat(this.def.sightBy?.[this.host.s.players[u.id]?.char?.id] || [])) {
        const it2 = typeof sgt === 'string' ? { t: sgt } : sgt;
        if (it2.if && !this.checkFor(u.id, it2.if)) continue;
        if (it2.alive && !b.units.some((o) => o.name === it2.alive && !o.dead)) continue;
        lines.push({ t: it2.t, kind: 'tell', own: true });
      }
      // 22차 Part 2: 감각이 지워진 사람은 예고를 못 본다 (동료에게 물어봐야 한다)
      const blindBy = this.erasedOf(u.id, 'sense');
      b.obs[u.id] = blindBy ? [{ t: `${blindBy.label}이(가) 하얗게 지워졌다. 이번 예고는 내 화면에 보이지 않는다. 동료에게 물어보자.`, kind: 'zone' }] : lines;
    }
  }

  // ---------- 본 게임: 함께 싸우는 사람 ----------
  allyDef(id) { return (this.def.allies || []).find((a) => a.id === id) || null; }

  // 부탁이 없으면 정해진 순서(order)대로, 쉬는 중인 행동은 건너뛴다
  // def.allies[].needs = { id: 눈금, min, lost, mark, back }: 눈금이 min 밑이면 그 사람은 이번 라운드에 움직이지 못하고, 카드에는 lost가 뜬다
  planAllies() {
    const b = this.b;
    for (const a of b.allies || []) {
      const need = this.allyDef(a.id)?.needs;
      const lost = need && (this.gaugeOf(need.id) ?? need.min) < need.min;
      if (lost && !a.lost) { a.lost = need.lost; this.mark(need.mark || `${a.name}: 이번 라운드에는 움직이지 못한다`); }
      else if (!lost && a.lost) { a.lost = null; if (need.back) this.mark(need.back); }
      if (lost) { a.plan = null; a.by = null; continue; }
      const ready = a.acts.filter((x) => (a.cool[x.id] || 0) <= b.round);
      const order = (this.allyDef(a.id)?.order || a.acts.map((x) => x.id)).filter((id) => ready.some((x) => x.id === id));
      a.plan = order.length ? order[a.turn % order.length] : (ready[0]?.id || null);
      a.by = null;
    }
  }

  async alliesAct() {
    const b = this.b;
    for (const a of b.allies || []) {
      const act = this.allyDef(a.id)?.acts.find((x) => x.id === a.plan);
      const boss = this.unit('boss');
      if (!act || !boss || boss.dead) continue;
      a.turn += 1;
      a.cool[act.id] = b.round + 1 + (act.wait ?? 1);
      this.mark(`${a.name}: ${act.label}`);
      const nth = ((a.said ||= {})[act.id] = (a.said[act.id] || 0) + 1); // 같은 행동을 몇 번째 하는지 (말이 되풀이되지 않게)
      const says = Array.isArray(act.text?.[0]) ? act.text[(nth - 1) % act.text.length] : [].concat(act.text || []);
      for (const t of says) this.desc(t);
      this.narrate(says);
      const fx = act.fx || {};
      const foes = b.units.filter((x) => x.kind === 'minion' && !x.dead);
      if (fx.sweep) for (const m of foes) { const d = this.damage(m, fx.sweep); this.line(`→ ${m.name}에게 ${d} 피해.`); }
      if (fx.pin && foes.length) { foes[0].status.stun = 1; this.line(`→ ${foes[0].name}은(는) 이번 라운드에 움직이지 못한다.`); }
      if (fx.dmg && !boss.dead) { const d = this.damage(boss, b.veil > 0 && b.broken <= 0 ? fx.dmg * (this.def.veilCut ?? 0.5) : fx.dmg * (b.broken > 0 ? 2 : 1)); this.line(`→ ${this.nm(boss)}에게 ${d} 피해.`); }
      if (fx.veil && !boss.dead) this.cutVeil(fx.veil, null);
      if (fx.mend && !boss.dead) this.mend(boss, fx.mend, { by: a.name });
      if (fx.boost && !boss.dead) { b.mendBoost = fx.boost; this.line(`→ 다음 치료 한 번이 ${fx.boost}배가 된다.`); }
      if (fx.weaken && !boss.dead) { boss.status.weak = Math.max(boss.status.weak || 0, 1); this.line(`→ ${this.nm(boss)}의 공격이 무뎌진다 (이번 라운드 명중 -3, 피해 절반).`); }
      if (fx.expose && !boss.dead) { boss.status.mark = Math.max(boss.status.mark || 0, 2); this.line(`→ ${this.nm(boss)}의 약점이 드러났다. 다음 라운드까지 명중 +4, 피해 1.5배.`); }
      if (fx.cover) { for (const x of this.livingPlayers()) x.status.cover = 1; this.line('→ 이번 라운드 두 사람이 받는 피해 0.7배.'); }
      if (fx.heal) for (const x of this.livingPlayers()) { const h = Math.min(fx.heal, x.maxHp - x.hp); if (h > 0) { x.hp += h; this.pop(x, `+${h}`, 'heal'); this.line(`→ ${x.name} HP +${h}`); } }
      if (fx.reveal) { for (const o of b.units) if (o.kind === 'object') o.seen = true; this.line('→ 숨어 있던 것이 모두 드러났다.'); }
      if (fx.tug && b.tug && !b.tug.awake) { b.tug.ten = Math.min(b.tug.goal, b.tug.ten + fx.tug); this.line(`→ 줄이 팽팽해진다. 팽팽함 ${b.tug.ten}/${b.tug.goal}`); }
      if (fx.tugShow && b.tug && !b.tug.awake) { b.tug.shown = { side: true, weight: true }; this.line(`→ 저울추가 보인다: ${this.tugRead('side')} ${this.tugRead('weight')}`); }
      if (b.odds && (fx.debt || fx.oddsShow)) this.oddsFx(fx);
      if (b.duet && (fx.duet || fx.duetShow)) this.duetFx(fx);
      if (b.rec && (fx.rec || fx.recTold || fx.recTrue)) this.recFx(fx);
      if (b.pole && (fx.bell || fx.gut || fx.windStill || fx.poleShow)) this.poleFx(fx);
      if (b.relay && (fx.tale || fx.wake || fx.grudge || fx.relayShow)) this.relayFx(fx);
      if (b.names && (fx.nameHint || fx.nameBag || fx.nameTry)) this.namesFx(fx);
      if (b.rule && (fx.ruleShow || fx.ruleCalm || fx.ruleLine || fx.ruleFlip)) this.ruleFx(fx);
      if (b.bind && (fx.bindShow || fx.bindCalm || fx.bindEasy)) this.bindFx(fx);
      if (b.evac && (fx.evacShow || fx.evacCalm)) this.evacFx(fx);
      if (fx.beat && b.beat && !b.beat.awake) { b.beat.next = true; this.line('→ 다음 라운드에는 두 사람 다 제 박자를 안다.'); }
      this.gauge(`ally:${act.id}`);
      this.host.emit();
      await sleep(300);
    }
  }

  // ---------- 22차 Part 2: 거짓 알림 ----------
  // 라운드마다 알림이 한 줄 뜬다. 진짜는 지금 전투 상태 그대로, 가짜는 마음을 흔드는 거짓말이다.
  // 가짜는 끝의 마침표가 떨린다. 2페이즈부터는 그 떨림이 한 사람 화면에만 보인다.
  rollAlert() {
    const b = this.b;
    const L = this.def.lies;
    b.alert = null;
    const boss = this.unit('boss');
    if (!L || b.pvp || !boss || boss.dead) return;
    const alive = this.livingPlayers();
    const by = (id) => alive.find((x) => x.charId === id);
    const run = b.alertStreak || 0;
    let fake = Math.random() < (L.rate ?? 0.65);
    if (b.round === 1 || run <= -1) fake = true;
    else if (run >= 3) fake = false;
    b.alertStreak = fake ? Math.max(0, run) + 1 : Math.min(0, run) - 1;
    const hard = b.round >= (L.hardFrom || 99) || Object.values(b.phaseDone || {}).some(Boolean);
    if (hard && !b.alertHard) { b.alertHard = true; if (L.hardText) { this.desc(L.hardText); this.narrate(L.hardText); } }
    const M = by('taeha');
    const I = by('hanryeong');
    let t = '';
    if (fake) {
      const seen = b.alertSeen = b.alertSeen || [];
      const pool = (L.fakes || []).filter((f) => !seen.includes(f) && (!/\{m\}/.test(f) || M) && (!/\{i\}/.test(f) || I));
      t = pool.length ? pool[Math.floor(Math.random() * pool.length)] : `{boss}의 장막이 ${b.veil === b.veilMax ? 0 : b.veilMax + 1}칸 남았습니다.`;
      seen.push(t);
    } else {
      const reals = [`{boss}의 장막이 ${b.veil}칸 남았습니다.`, `지금은 ${b.round}라운드입니다.`];
      if (M) reals.push(`{m}의 MP가 ${M.mp}입니다.`);
      if (I) reals.push(`{i}의 HP가 ${I.hp}입니다.`);
      t = reals[Math.floor(Math.random() * reals.length)];
    }
    t = t.replaceAll('{boss}', this.nm(boss)).replaceAll('{m}', M?.name || '').replaceAll('{i}', I?.name || '');
    let tell = null;
    if (fake) tell = !hard || alive.length < 2 ? 'dot' : (b.round % 2 ? 'hanryeong' : 'taeha');
    b.alert = { n: b.round, t, fake, tell, hard, votes: {} };
  }

  // 두 사람이 고른 대로 알림을 푼다 (선언 공개 직후)
  resolveAlert(decl) {
    const b = this.b;
    const a = b.alert;
    if (!a) return;
    const alive = this.livingPlayers();
    const wipers = alive.filter((x) => a.votes[x.id] === 'wipe');
    // 강태하의 「오탈자 교정」은 거짓만 골라 닦는다
    const eraser = a.fake ? alive.find((x) => !wipers.includes(x) && decl[x.id]?.main?.kind === 'skill' && ['erase', 'proof'].includes(kitSkill(this.host.s.players[x.id].char, decl[x.id].main.id)?.fx)) : null;
    if (eraser) wipers.push(eraser);
    const boss = this.unit('boss');
    if (a.fake && wipers.length) {
      const both = alive.length > 1 && wipers.length >= 2;
      this.mark(`알림 「${a.t}」을(를) 닦아 지운다. 거짓이었다. ${both ? '두 사람의 손이 같은 자리를 짚었다.' : `${wipers[0].name}이(가) 알아챘다.`}`);
      this.desc([].concat(this.def.lies.broken || '환상이 유리처럼 깨진다.')[0]);
      const d = this.damage(boss, Math.round(boss.maxHp * (both ? 0.06 : 0.035)), true);
      this.line(`→ 깨진 조각이 ${this.nm(boss)}에게 박힌다. ${d} 피해.`);
      this.cutVeil(1, wipers[0]);
      if (both) { boss.status.mark = Math.max(boss.status.mark || 0, 1); this.line('→ 이번 라운드 약점 노출.'); }
      this.gauge(both ? 'alert:both' : 'alert:caught');
    } else if (a.fake) {
      this.mark(`알림 「${a.t}」 거짓이었다. 아무도 지우지 않았다. 거짓이 한 겹 더 쌓인다.`);
      for (const u of alive) { const n = Math.min(u.mp, 8); u.mp -= n; this.line(`→ ${u.name}: 숨이 흐트러진다. MP -${n}.`); }
      this.gauge('alert:believed');
    } else if (wipers.length) {
      this.mark(`알림 「${a.t}」 진짜였다. 진짜를 지웠다.`);
      for (const u of wipers) { const d = this.damage(u, Math.max(3, Math.round(u.maxHp * 0.05)), true); this.line(`→ ${u.name}: 지운 자리만큼 살갗이 하얘진다. ${d} 피해.`); }
      this.gauge('alert:wrong');
    } else {
      this.mark(`알림 「${a.t}」 진짜였다. 믿을 것을 믿었다. 이번 라운드 아군 판정 +2.`);
      for (const u of alive) u.status.steady = Math.max(u.status.steady || 0, 1);
      this.gauge('alert:trusted');
    }
    b.alert = null;
  }

  // ---------- 22차 Part 2: 소거 · 덧칠 · 덮어쓰기 ----------
  erasedOf(role, kind, key) {
    return (this.b.erased || []).find((x) => x.who === role && x.kind === kind && (key == null || x.key === key)) || null;
  }

  // 보스가 라운드마다 하나를 하얗게 지운다: 스킬 · 감각 · 장비
  rollErase(force = false) {
    const b = this.b;
    const E = this.def.erase;
    const boss = this.unit('boss');
    if (!E || b.pvp || !boss || boss.dead || (!force && (b.broken > 0 || b.round < (E.from || 1)))) return;
    if (b.erased.length >= (E.max || 3)) return;
    const alive = this.livingPlayers();
    if (!alive.length) return;
    // 번갈아 노린다
    const order = alive.slice().sort((x, y) => b.erased.filter((e) => e.who === x.id).length - b.erased.filter((e) => e.who === y.id).length || ((b.round + (x.id === 'host' ? 0 : 1)) % 2 ? 1 : -1));
    const u = order[0];
    const kit = (this.host.s.players[u.id].char.kit || []).filter((k) => !['strike', 'leap'].includes(k.fx) && !this.erasedOf(u.id, 'skill', k.id));
    const opts = kit.map((k) => ({ kind: 'skill', key: k.id, label: `「${k.name}」` }));
    if (alive.length > 1 && !b.erased.some((e) => e.kind === 'sense')) opts.push({ kind: 'sense', key: 'sense', label: ['소리', '색', '거리'][b.round % 3] });
    if ((u.eqDmg > 1 || u.eqHit > 0) && !this.erasedOf(u.id, 'gear')) opts.push({ kind: 'gear', key: 'gear', label: '장비의 힘' });
    if (!opts.length) return;
    const o = opts[Math.floor(Math.random() * opts.length)];
    const e = { ...o, who: u.id, name: u.name, round: b.round };
    if (o.kind === 'gear') { e.eqDmg = u.eqDmg; e.eqHit = u.eqHit; u.eqDmg = 1; u.eqHit = Math.min(0, u.eqHit); }
    b.erased.push(e);
    this.mark(`소거: ${u.name}의 ${o.label}이(가) 하얗게 지워졌다.`);
    const says = [].concat(E.text || []);
    if (says.length) this.desc(says[(b.round - 1) % says.length]);
  }

  restoreErased(list) {
    const b = this.b;
    for (const e of list) {
      if (e.kind === 'gear') { const u = this.unit(e.who); if (u) { u.eqDmg = e.eqDmg; u.eqHit = e.eqHit; } }
      b.erased = b.erased.filter((x) => x !== e);
    }
  }

  // 같은 라운드에 신한령의 힘(붙들기)과 강태하의 조율(다시 쓰기)이 만나면 지워진 것이 전부 더 진하게 돌아온다
  resolveRewrite(decl) {
    const b = this.b;
    if (!this.def.erase) return;
    const boss = this.unit('boss');
    if (!boss || boss.dead) return;
    const fxOf = (u) => { const m = decl[u.id]?.main; if (!m) return null; if (m.kind === 'ult') return this.host.s.players[u.id].char.ult?.kind; return m.kind === 'skill' && !m.gone ? kitSkill(this.host.s.players[u.id].char, m.id)?.fx : null; };
    const alive = this.livingPlayers();
    const I = alive.find((u) => u.charId === 'hanryeong' && ['strike', 'crush', 'net', 'zero'].includes(fxOf(u)));
    const M = alive.find((u) => u.charId === 'taeha' && ['pry', 'annotate', 'proof', 'bind', 'undo'].includes(fxOf(u)));
    if (I && M) {
      const back = b.erased.slice();
      this.mark(`이중 공명! ${I.name}의 힘이 빈 여백을 붙들고, ${M.name}의 손이 그 위에 다시 쓴다.`);
      const says = [].concat(this.def.erase.rewrite || '지워졌던 것이 더 진한 글씨로 돌아온다.');
      this.desc(says[(b.round - 1) % says.length]);
      if (back.length) this.line(`→ 되찾음: ${back.map((e) => `${e.name}의 ${e.label}`).join(', ')}`);
      this.restoreErased(back);
      I.status.empower = { mult: 1.5 };
      M.status.steady = Math.max(M.status.steady || 0, 2);
      this.line(`→ ${I.name}: 다음 공격 피해 1.5배. ${M.name}: 다음 라운드 판정 +2, MP +10.`);
      M.mp = Math.min(M.maxMp, M.mp + 10);
      boss.status.mark = Math.max(boss.status.mark || 0, 2);
      this.cutVeil(1, M);
      this.gauge('rewrite');
    } else if (I) {
      this.line('→ 붙듦: 눌린 자리 아래로 여백의 상처가 드러난다. 다음 라운드 약점 노출. (손질이 함께였다면 지워진 것도 돌아왔을 것이다)');
      boss.status.mark = Math.max(boss.status.mark || 0, 2);
      this.gauge('paint');
    } else if (M && b.erased.length) {
      const e = b.erased[b.erased.length - 1];
      this.restoreErased([e]);
      this.line(`→ 덮어쓰기: ${e.name}의 ${e.label}이(가) 흐릿하게 돌아온다. (같은 라운드에 보이지 않는 힘이 함께 붙들었다면 전부 더 진하게 돌아왔을 것이다)`);
      this.gauge('restore');
    }
  }

  aggroTarget(e, lured = []) {
    let party = this.living().filter((x) => x.kind === 'player' && x.side === 'party');
    // 잔향 소거로 기척을 지운 사람은 다른 사람이 있으면 노리지 않는다
    if (party.some((x) => !x.status.hidden)) party = party.filter((x) => !x.status.hidden);
    const pick = lured.find((x) => party.includes(x)) || party.find((x) => x.status.taunt);
    if (pick) return pick;
    return party.slice().sort((a, c) => zdist(e, a) - zdist(e, c) || a.hp - c.hp)[0];
  }

  // ---------- ② 동시 선언 ----------
  async playerAct(role, a) {
    const b = this.b;
    if (!b || b.over) return;
    const u = this.unit(role);
    if (!u || u.dead) return;
    if (a.type === 'b-decl' && b.step === 'declare') {
      b.decl[role] = this.cleanDecl(u, a.decl || {});
      this.host.emit();
      const need = this.livingPlayers().map((x) => x.id);
      if (need.every((id) => b.decl[id])) {
        this.host.busy = true;
        try { await this.resolveRound(); } catch (err) { console.error(err); this.line('전투 처리 중 오류가 났다. 다음 라운드로 넘어간다.'); await this.finishRound(); } finally { this.host.busy = false; }
      }
      return;
    }
    if (a.type === 'b-alert' && b.step === 'declare' && b.alert) {
      b.alert.votes[role] = a.wipe ? 'wipe' : 'keep';
      return this.host.emit();
    }
    if (a.type === 'b-ally' && b.step === 'declare') {
      const al = (b.allies || []).find((x) => x.id === a.ally);
      if (!al || al.lost || !al.acts.some((x) => x.id === a.act) || (al.cool[a.act] || 0) > b.round) return;
      al.plan = a.act;
      al.by = role;
      return this.host.emit();
    }
    if (a.type === 'b-beat') return this.beatCall(role);
    if (a.type === 'b-odds') return a.how === 'tell' ? this.oddsCall(role) : this.oddsPick(role, a.how);
    if (a.type === 'b-duet') return this.duetAct(role, a);
    if (a.type === 'b-pole') return this.poleAct(role, a);
    if (a.type === 'b-relay') return this.relayAct(role, a);
    if (a.type === 'b-name') return this.nameAct(role, a);
    if (a.type === 'b-rule') return this.ruleAct(role, a);
    if (a.type === 'b-bind') return this.bindAct(role, a);
    if (a.type === 'b-evac') return this.evacAct(role, a);
    if (a.type === 'b-rec') return this.recAct(role, a);
    if (a.type === 'b-tug') return a.how === 'tell' ? this.tugCall(role) : this.tugPick(role, a.how);
    if (a.type === 'b-undo' && b.step === 'declare') {
      delete b.decl[role];
      return this.host.emit();
    }
    if (a.type === 'b-cut' && b.step === 'cut' && b.cut?.by === role) {
      this.host.busy = true;
      try { await this.applyCut(role, a.choice); } catch (err) { console.error(err); } finally { this.host.busy = false; }
    }
  }

  cleanDecl(u, d) {
    const main = d.main && typeof d.main === 'object' ? { kind: String(d.main.kind || 'wait'), target: d.main.target || null, id: d.main.id || null, mode: d.main.mode === 'debuff' ? 'debuff' : 'buff' } : { kind: 'wait' };
    const sub = d.sub && typeof d.sub === 'object' ? { kind: String(d.sub.kind || 'none'), dir: Number(d.sub.dir) || 0, item: d.sub.item || null, target: d.sub.target || null, recipe: d.sub.recipe || null, id: d.sub.id || null } : { kind: 'none' };
    // 예전 보조 이동(sub.move)은 이동 칸으로 옮긴다
    let move = Math.max(-1, Math.min(1, Math.round(Number(d.move) || 0)));
    if (sub.kind === 'move') { move = sub.dir < 0 ? -1 : 1; sub.kind = 'none'; }
    return { move, main, sub, over: Boolean(d.over) && (u.over || 0) < 3, secret: this.b.pvp || this.b.blind ? true : Boolean(d.secret) };
  }

  // ---------- ③ 교차 해결 ----------
  async resolveRound() {
    const b = this.b;
    b.step = 'resolve';
    this.host.s.phase = 'battle-enemy';
    const decl = b.decl;
    const order = this.livingPlayers().slice().sort((x, y) => y.agi - x.agi);
    // 선언 공개
    if (b.blind) this.line('(거울에 갈려 서로의 선언이 보이지 않는다. 보낸 신호만 건너간다.)');
    else for (const u of order) this.line(`${u.name}의 선언: ${this.declText(u, decl[u.id])}`);
    this.resolveAlert(decl);
    this.cutLaw(decl, order);
    if (this.isOver()) return this.endNow();
    // 하얗게 지워진 기술은 손이 기억하지 못한다
    for (const u of order) {
      const m = decl[u.id]?.main;
      const e = m?.kind === 'skill' ? this.erasedOf(u.id, 'skill', m.id) : null;
      if (e) { m.gone = true; m.kind = 'wait'; this.line(`${u.name}: ${e.label}을(를) 쓰려 하지만 손이 그 동작을 기억하지 못한다. 하얗다.`); }
    }
    b.res = resonanceOf(this, decl);
    for (const r of b.res) this.mark(`공명! ${RESONANCE[r.type].name} · ${this.unit(r.from).name} → ${this.unit(r.to).name}`);
    for (const r of b.res) { this.gauge('resonance'); this.gauge(`resonance:${r.type}`); }
    { const fb = this.def.forge && this.unit('boss');
      if (b.res.length && fb?.status?.forged) { this.mark(String(this.def.forge.tear || '공명이 위조된 「{skill}」을 찢는다.').replaceAll('{skill}', fb.status.forged)); delete fb.status.forged; } }
    if (b.res.length) this.pop(this.unit(b.res[0].to), '공명!', 'buff');
    if (b.duet) { this.duetOpen(); if (this.isOver()) return this.endNow(); }
    if (b.rec) { this.recOpen(); if (this.isOver()) return this.endNow(); }
    if (b.pole) { this.poleOpen(); if (this.isOver()) return this.endNow(); }
    if (b.relay) { this.relayOpen(); if (this.isOver()) return this.endNow(); }
    if (b.rule) { this.ruleOpen(); if (this.isOver()) return this.endNow(); }
    if (b.bind) { this.bindOpen(); if (this.isOver()) return this.endNow(); }
    if (b.evac) { this.evacOpen(); if (this.isOver()) return this.endNow(); }
    this.host.emit();
    await sleep(450);
    const resFor = (id, type) => b.res.some((r) => r.to === id && r.type === type);

    // (가) 선제·지원: 과부하 단계 올리기 → 보조 행동 → 지원 행동
    for (const u of order) await this.stepOver(u, decl[u.id], resFor(u.id, 'guard'));
    for (const u of order) if (!u.dead) this.doMove(u, decl[u.id]);
    if (b.still) { this.stillCheck(); if (this.isOver()) return this.endNow(); }
    // 살려서 무너뜨리는 상대(def.mend)에게는 묶는 손이 먼저 움직인다. 그래야 같은 라운드의 치료가 묶인 채로 들어간다
    const early = new Set();
    if (this.def.mend) for (const u of order) {
      const m = decl[u.id]?.main;
      if (u.dead || m?.kind !== 'skill' || m.target !== 'boss' || kitSkill(this.host.s.players[u.id].char, m.id)?.fx !== 'net') continue;
      await this.doMain(u, decl[u.id], resFor);
      early.add(u.id);
    }
    for (const u of order) if (!u.dead) await this.doSub(u, decl[u.id]);
    if (b.still) this.stillCheck();
    if (this.isOver()) return this.endNow();
    for (const u of order) if (!u.dead && !early.has(u.id) && this.isSupportMain(u, decl[u.id])) await this.doMain(u, decl[u.id], resFor);
    this.host.emit();
    await sleep(350);
    // (나) 공명 체크 & 공격
    for (const u of order) {
      if (u.dead || early.has(u.id) || this.isSupportMain(u, decl[u.id])) continue;
      await this.doMain(u, decl[u.id], resFor);
      if (this.isOver()) return this.endNow();
      if (u.status.haste && !u.dead) {
        const d = decl[u.id];
        const t = d?.main?.target ? this.unit(d.main.target) : null;
        if (t && !t.dead && this.foe(u, t)) { this.line(`${u.name}: 가속! 한 번 더 친다.`); await this.hitWith(u, t, { mult: 1, label: '추가 공격' }); }
        delete u.status.haste;
      }
      this.host.emit();
      await sleep(300);
    }
    if (this.isOver()) return this.endNow();
    this.resolveRewrite(decl);
    if (this.isOver()) return this.endNow();
    // 대련: 적 행동 없음
    if (b.pvp) return this.finishRound();
    await this.alliesAct();
    if (this.isOver()) return this.endNow();
    // (다) 보스·잡몹 행동 → 맞을 피해는 미뤄 둔다 (긴급 개입 뒤에 들어간다)
    b.pending = [];
    const lured = order.filter((u) => decl[u.id]?.sub?.kind === 'lure' && !u.dead);
    await this.bossAct(lured);
    for (const m of this.living().filter((x) => x.kind === 'minion')) await this.minionAct(m, lured);
    this.host.emit();
    await sleep(350);
    // ④ 긴급 개입
    for (const u of this.livingPlayers()) u.cutUsed = false;
    b.cutQueue = this.livingPlayers().filter((y) => {
      const x = this.partnerOf(y);
      return x && b.pending.some((h) => h.to === x.id);
    }).map((y) => y.id);
    return this.nextCut();
  }

  isSupportMain(u, d) {
    const m = d?.main || {};
    if (['focus', 'wait'].includes(m.kind)) return true;
    const kit = m.kind === 'skill' ? kitSkill(this.host.s.players[u.id].char, m.id) : null;
    if (kit) return KIT_SUPPORT.has(kit.fx);
    if (m.kind === 'skill') return SUPPORT_FX.has(skillOf(this.host.s.players[u.id].char).fx);
    if (m.kind === 'ult') return ['boon', 'feast', 'equalize', 'undo'].includes(this.host.s.players[u.id].char.ult?.kind);
    if (m.kind === 'card') return !isDamagingCard(this.cards().find((c) => c.id === m.id));
    return false;
  }

  declText(u, d) {
    if (!d) return '아무것도 하지 않는다';
    const p = this.host.s.players[u.id];
    const tn = (id) => { const t = id ? this.unit(id) : null; return t ? (t.id === u.id ? '자신' : this.nm(t)) : ''; };
    const m = d.main || {};
    const main = {
      attack: `공격 → ${tn(m.target)}`,
      skill: `「${kitSkill(p.char, m.id)?.name || p.char.skillName}」 → ${tn(m.target) || '자신'}`,
      ult: `★ 「${p.char.ult?.name}」${p.char.ult?.kind === 'boon' ? (m.mode === 'debuff' ? ' 약화' : ' 강화') : ''} → ${tn(m.target)}`,
      card: `✦ ${this.cards().find((c) => c.id === m.id)?.label || '카드'}`,
      focus: '방어 집중',
      impulse: '충동',
      wait: '대기',
    }[m.kind] || '대기';
    const sub = { item: `${this.host.ch.items?.[d.sub.item]?.name || '회복약'}`, lure: '시선 끌기', cover: '엄호', hold: this.b.train?.hold?.label || '고리를 붙든다', pen: `${this.b.link?.pen?.[u.charId] || '줄을 고친다'} 「${this.b.link?.lines.find((x) => x.id === d.sub.id)?.name || ''}」`, snap: this.b.link?.snap?.label || '줄을 끊는다', tune: d.sub.dir < 0 ? '동료 과부하 낮추기' : '동료 과부하 올리기', leap: `「틈새 도약」 ${d.sub.dir < 0 ? '앞으로' : '뒤로'} 2칸`, cook: `즉석 조리 「${this.host.ch.recipes?.[d.sub.recipe]?.name || '요리'}」`, clue: `✦ ${this.cards().find((c) => c.id === d.sub?.id)?.label || '단서'}`, signal: `📶 신호 「${(this.b.signals || []).find((x) => x.id === d.sub?.id)?.label || ''}」` }[d.sub?.kind];
    const mv = d.move ? `이동: ${d.move < 0 ? '앞으로' : '뒤로'} 1칸 · ` : '';
    return `${mv}${main}${sub ? ` · 보조: ${sub}` : ''}${d.over ? ' · 과부하 +1' : ''}${d.secret && !this.b.pvp ? ' · 은밀' : ''}`;
  }

  // 과부하: 단계를 올리는 순간 반동을 받고, 2·3단계는 판정
  async stepOver(u, d, guarded) {
    if (!d || u.dead) return;
    const p = this.host.s.players[u.id];
    let up = d.over ? 1 : 0;
    // MP가 모자란데 스킬을 밀어붙이면 저절로 한 단계
    const kit = d.main?.kind === 'skill' ? kitSkill(p.char, d.main.id) : null;
    const need = kit ? kit.mp || 0 : SKILL_MP;
    const lf = this.lawFx();
    const needX = Math.round(need * (lf.mpMul || 1));
    if (d.main?.kind === 'skill' && u.mp < needX && !up && u.over < 3) { up = 1; this.line(`${u.name}: 마력이 모자라 몸을 태워 스킬을 밀어붙인다. (과부하 자동 +1)`); }
    // 마력 과열 법칙: 스킬을 쓰면 과부하가 저절로 오른다 (적정선 유지를 받은 사람은 예외)
    if (lf.overOnSkill && d.main?.kind === 'skill' && !up && u.over < 3) {
      if (u.status.cap) this.line(`${u.name}: 마력 과열 — 하지만 적정선에 묶인 출력이 넘치지 않는다.`);
      else { up = 1; this.line(`${u.name}: 마력 과열! 스킬을 쓰자 회로가 달아오른다. (과부하 자동 +1)`); }
    }
    void p;
    const cap = u.resid >= 3 ? 2 : 3;
    if (up && u.over >= cap && cap < 3) { this.line(`${u.name}: 지난 과부하로 상한 마력 회로가 버티지 못한다. 3단계로 올릴 수 없다. (후유증)`); return; }
    if (!up || u.over >= 3) return;
    await this.raiseOver(u, guarded);
  }

  async raiseOver(u, guarded = false) {
    u.over = Math.min(3, (u.over || 0) + 1);
    const o = OVER[u.over];
    let self = o.self;
    if (guarded) self = Math.ceil(self / 2);
    // 후유증이 남아 있으면 반동이 더 크다
    if (u.resid) self = Math.round(self * (1 + 0.5 * u.resid));
    if (u.eqRecoil) self = Math.round(self * (1 - u.eqRecoil));
    // 제0의 잔향: 과부하 1단계 반동 면역 / 가열 조리: 이번 라운드 반동 0
    if (u.passive === 'zeroEcho' && u.over === 1) self = 0;
    if (u.status.sear) self = 0;
    // 적정선·여백의 연결: 반동 없음
    if (u.status.cap) self = 0;
    u.hp = Math.max(1, u.hp - self);
    this.pop(u, `과부하 ${u.over}`, 'hurt');
    this.mark(`${u.name}: 과부하 ${o.name}! 판정 +${o.check}, 피해 ${o.dmg}배${o.veil ? ', 장막 하나 더' : ''}${o.pierce ? ', 장막 무시' : ''}. 반동 ${self}. HP ${u.hp}/${u.maxHp}`);
    if (o.dc) {
      const immune = o.fail === 'cramp' && u.dish?.rounds > 0 && u.dish.noCramp;
      const r = immune ? { ok: true, total: '경련 면제' } : await this.d20(u.mindB + (guarded ? 5 : 0), o.dc);
      if (immune) this.line(`→ 전식 「${u.dish.name}」 덕에 근육이 굳지 않는다. (경련 면제)`);
      else if (!r.ok) {
        u.status[o.fail] = 2;
        this.line(`→ 정신 판정 ${r.total} / ${o.dc} 실패. ${o.fail === 'cramp' ? '근육이 경련한다. 다음 라운드 보조 행동 불가.' : '시야가 하얘진다. 다음 라운드 기절 (주 행동 불가).'}`);
      } else if (!immune) this.line(`→ 정신 판정 ${r.total} / ${o.dc} 성공. 버텨 낸다.`);
    }
    if (o.after) u.after = true;
    if (this.b.erosion) this.addEro(u, 5);
    // 어둠 핵: 과부하를 올릴 때마다 검은 소음이 커진다
    if (u.darkCore && !u.status.cap) this.addEro(u, u.over >= 2 ? 12 : 6);
  }

  lowerOver(u, n = 1) {
    if (!u.over) return;
    u.over = Math.max(0, u.over - n);
    this.line(`→ ${u.name}의 과부하가 ${OVER[u.over].name}(으)로 내려간다.`);
  }

  async doSub(u, d) {
    const s = d?.sub;
    if (!s || s.kind === 'none') return;
    if (u.status.cramp === 1) return this.line(`${u.name}: 경련 때문에 보조 행동을 하지 못한다.`);
    if (this.lawFx().noSub) return this.line(`${u.name}: 시간이 끈적하게 늘어진다. 보조 행동이 따라오지 못한다. (시간 지연)`);
    const p = this.host.s.players[u.id];
    if (s.kind === 'leap') {
      const sk = (p.char.kit || []).find((k) => k.fx === 'leap');
      if (!sk) return;
      if (u.mp < (sk.mp || 0)) return this.line(`${u.name}: 마력이 모자라 「${sk.name}」을(를) 쓰지 못한다.`);
      if (u.status.seal || u.status.root || u.status.bane) return this.line(`${u.name}: 묶여 있어 움직이지 못한다.`);
      u.mp -= sk.mp || 0;
      const z = Math.max(0, Math.min(this.zmax(), u.zone + (s.dir < 0 ? -2 : 2)));
      this.line(`${u.name}의 「${sk.name}」! ${ZONES[u.zone]}번 → ${ZONES[z]}번 칸. 다음 공격 판정 +${sk.check || 3}.`);
      u.zone = z;
      u.status.leap = sk.check || 3;
      this.pop(u, `「${sk.name}」`, 'skill');
      return;
    }
    if (s.kind === 'cook') return this.cookNow(u, p, s);
    if (s.kind === 'hold') return this.holdCar(u);
    if (s.kind === 'pen') return this.penLine(u, s.id);
    if (s.kind === 'snap') return this.snapLine(u);
    if (s.kind === 'signal') {
      const sg = (this.b.signals || []).find((x) => x.id === s.id);
      if (!sg) return;
      this.mark(`📶 ${u.name} 쪽 거울에서 신호: ${sg.label}`);
      if (sg.text) this.desc(sg.text.replace('{who}', u.name));
      this.b.sigLog.push({ round: this.b.round, from: u.id, id: sg.id });
      this.pop(u, '신호', 'buff');
      return;
    }
    if (s.kind === 'clue') { const c = this.cards().find((x) => x.id === s.id && x.clue); if (c) return this.useCard(u, c.id); return; }
    if (s.kind === 'lure') {
      u.status.taunt = 1;
      this.line(`${u.name}: 적의 시선을 끈다.`);
      this.pop(u, '시선 끌기', 'buff');
      return;
    }
    if (s.kind === 'cover') {
      const x = this.partnerOf(u);
      if (!x) return;
      x.status.cover = 1;
      this.line(`${u.name}: ${x.name}을(를) 엄호한다. (이번 라운드 받는 피해 0.7배)`);
      return;
    }
    if (s.kind === 'tune') {
      if (p.char.position !== 'supporter') return this.line(`${u.name}: 과부하 조율은 서포터만 할 수 있다.`);
      const x = this.partnerOf(u);
      if (!x) return;
      if (s.dir < 0) { if (x.over) { this.line(`${u.name}: ${x.name}의 이능력 흐름을 눌러 가라앉힌다.`); this.lowerOver(x); } }
      else if (x.over < 3) { this.line(`${u.name}: ${x.name}의 이능력을 한계 너머로 끌어올린다.`); await this.raiseOver(x); }
      return;
    }
    if (s.kind === 'item') return this.useItem(u, p, s);
  }

  // 이동: 한 턴에 1칸 (이동 · 행동 · 보조는 따로)
  doMove(u, d) {
    if (!d?.move) return;
    if (u.status.seal || u.status.root || u.status.bane) return this.line(`${u.name}: 묶여 있어 움직이지 못한다.`);
    const z = Math.max(0, Math.min(this.zmax(), u.zone + (d.move < 0 ? -1 : 1)));
    if (z !== u.zone) { this.line(`${u.name}: ${ZONES[u.zone]}번 → ${ZONES[z]}번 칸`); u.zone = z; }
  }

  // 전식 기운을 몸에 올린다 (먹은 사람)
  giveDish(x, dish, name) {
    if (!x || x.dead || !dish) return;
    x.dish = { ...dish, name, rounds: dish.rounds || 3 };
    if (dish.maxMp) { x.maxMp += dish.maxMp; x.mp = Math.min(x.maxMp, x.mp + dish.maxMp); }
    if (dish.coldRes && x.status.chill) delete x.status.chill;
    if (dish.veilCut) this.cutVeil(dish.veilCut, x);
    this.pop(x, `「${name}」`, 'buff');
    this.mark(`${x.name}: 전식 「${name}」! ${dishText(x.dish)}.`);
  }

  // 즉석 조리: 요리 능력치로 판정해 그 자리에서 전식을 만들어 같은 칸이나 옆 칸 동료(또는 자신)에게 먹인다. 전투마다 한 번
  async cookNow(u, p, s) {
    const rc = this.host.ch.recipes?.[s.recipe];
    if (!rc?.dish) return this.line(`${u.name}: 만들 요리가 없다.`);
    if (this.b.cooked?.[u.id]) return this.line(`${u.name}: 이번 전투에서는 이미 불을 썼다.`);
    const cook = this.host.statOf ? this.host.statOf(p.char, 'cook') : (p.char.free?.key === 'cook' ? p.char.free.value : 0);
    if (!cook) return this.line(`${u.name}: 요리를 할 줄 모른다.`);
    const have = (id) => (p.pouch?.[id] || 0) + (p.items?.[id] || 0);
    for (const [id, n] of Object.entries(rc.needs || {})) if (have(id) < n) return this.line(`${u.name}: 재료(${this.host.ch.items?.[id]?.name || id})가 없다.`);
    const tgt = s.target ? this.unit(s.target) : u;
    if (!tgt || tgt.dead || this.foe(u, tgt) || zdist(u, tgt) > 1) return this.line(`${u.name}: 그릇을 건넬 수 있는 거리가 아니다 (같은 칸이나 옆 칸). 무효.`);
    for (const [id, n] of Object.entries(rc.needs || {})) for (let i = 0; i < n; i++) { if (p.pouch?.[id] > 0) { p.pouch[id] -= 1; if (!p.pouch[id]) delete p.pouch[id]; } else { p.items[id] -= 1; if (!p.items[id]) delete p.items[id]; } }
    (this.b.cooked ||= {})[u.id] = true;
    const r = await this.d20(Math.floor(cook / 2), rc.dc ?? 15);
    const g = r.die === 20 ? 3 : !r.ok ? 0 : r.total >= (rc.dc ?? 15) + 13 ? 2 : r.total >= (rc.dc ?? 15) + 7 ? 1 : 0;
    const G = DISH_GRADES[g];
    const dish = {};
    for (const [k, v] of Object.entries(rc.dish)) dish[k] = typeof v === 'number' && k !== 'rounds' ? Math.round(v * G.mul * (r.ok ? 1 : 0.6) * 100) / 100 : v;
    this.line(`${u.name}: 즉석 조리 「${rc.name}」 요리 판정 d20 ${r.die} + ${Math.floor(cook / 2)} = ${r.total} / ${rc.dc ?? 15} → ${r.ok ? G.name : '설익음'}`);
    this.giveDish(tgt, dish, `${G.name} ${rc.name}`);
  }

  useItem(u, p, s) {
    const items = this.host.ch.items || {};
    const pid = s.item && (items[s.item]?.use || items[s.item]?.dish) ? s.item : Object.keys(p.pouch || {}).find((k) => items[k]?.use?.hp && p.pouch[k] > 0);
    const it = items[pid];
    if (!pid || !it || !(p.pouch?.[pid] > 0)) return this.line(`${u.name}: 주머니에 쓸 약이 없다.`);
    const ally = s.target && s.target !== u.id ? this.unit(s.target) : u;
    if (this.def.mend && ally?.kind === 'boss' && !ally.dead && it.use?.hp) {
      p.pouch[pid] -= 1;
      if (!p.pouch[pid]) delete p.pouch[pid];
      const ap = this.host.s.players[u.id];
      return this.mend(ally, Math.round(it.use.hp * (ap?.char ? hpScale(ap.char).hp : 2) * (this.def.mend.potion || 1.5)), { by: `${u.name}: 「${it.name}」` });
    }
    if (!ally || ally.dead || this.foe(u, ally) || zdist(u, ally) > 0) return this.line(`${u.name}: 「${it.name}」은(는) 자신이나 같은 칸의 동료에게만 쓸 수 있다. 무효.`);
    p.pouch[pid] -= 1;
    if (!p.pouch[pid]) delete p.pouch[pid];
    if (it.dish) {
      // 먹은 사람의 배도 찬다 (전투 밖 포만도)
      const fp = this.host.s.players[ally.id];
      const sat = it.food?.sat || 0;
      if (fp && sat) fp.food = Math.min(100, (fp.food || 0) + sat);
      this.line(`${u.name}: ${ally.id === u.id ? `「${it.name}」을(를) 먹었다` : `${ally.name}에게 「${it.name}」을(를) 먹였다`}.${fp && sat ? ` 포만도 +${sat}.` : ''}`);
      return this.giveDish(ally, it.dish, it.name);
    }
    const use = it.use || {};
    const ap = this.host.s.players[ally.id];
    const parts = [];
    // 바깥 체력 눈금을 전투 눈금으로
    const scale = ap?.char ? hpScale(ap.char).hp : 2;
    if (use.full || use.hp) {
      const heal = use.full ? ally.maxHp - ally.hp : Math.round(use.hp * scale);
      ally.hp = Math.min(ally.maxHp, ally.hp + heal);
      this.pop(ally, `+${heal}`, 'heal');
      parts.push(`HP +${heal}`);
    }
    if (use.full || use.mpFull || use.mp) {
      const before = ally.mp;
      ally.mp = use.full || use.mpFull ? ally.maxMp : Math.min(ally.maxMp, ally.mp + Math.round(use.mp * 10));
      parts.push(`MP +${ally.mp - before}`);
    }
    if (use.full && ally.status.sick) delete ally.status.sick;
    this.line(`${u.name}: ${ally.id === u.id ? `「${it.name}」을(를) 들이켰다` : `${ally.name}에게 「${it.name}」을(를) 먹였다`}. ${parts.join(', ')}.`);
  }

  async doMain(u, d, resFor) {
    if (this.b.odds && d?.main && d.main.kind !== 'wait') this.oddsDid(u);
    const b = this.b;
    const m = d?.main || { kind: 'wait' };
    const p = this.host.s.players[u.id];
    if (u.status.faint === 1) return this.line(`${u.name}: 기절해 있다. 아무것도 하지 못한다.`);
    if (u.status.panic === 1) { this.line(`${u.name}: 공황에 빠져 손이 말을 듣지 않는다.`); return; }
    const tgt = m.target ? this.unit(m.target) : null;
    const bonus = {
      mark: resFor(u.id, 'mark'), guard: resFor(u.id, 'guard'), lure: resFor(u.id, 'lure'), pierce: resFor(u.id, 'break'),
    };
    if (m.kind === 'wait') return this.line(`${u.name}: 숨을 고르며 기다린다.`);
    if (m.kind === 'focus') {
      u.status.guard = 1;
      u.status.focus = 1;
      this.line(`${u.name}: 방어 집중. 이번 라운드 받는 피해 절반, 마력 회복 +${MP_FOCUS}.`);
      if (u.over) this.lowerOver(u);
      if (b.erosion && u.ero) this.addEro(u, -15);
      this.pop(u, '방어 집중', 'buff');
      return;
    }
    if (m.kind === 'attack') {
      if (!tgt || tgt.dead || !this.foe(u, tgt)) return this.line(`${u.name}: 공격할 대상이 없다. 무효.`);
      if (tgt.kind === 'object' && !tgt.seen) { if (!this.checkFor(u.id, tgt.see)) return this.line(`${u.name}: 그곳엔 아무것도 보이지 않는다. 무효.`); tgt.seen = true; }
      if (zdist(u, tgt) > u.range) return this.line(`${u.name}: ${this.nm(tgt)}까지 ${zdist(u, tgt)}칸. 사거리 ${u.range} 밖이라 무효.`);
      return this.hitWith(u, tgt, { mult: 1, label: '공격', bonus });
    }
    if (m.kind === 'skill' && p.char.kit) return this.useKit(u, p, kitSkill(p.char, m.id), tgt, bonus);
    if (m.kind === 'skill') return this.useSkill(u, p, tgt, bonus);
    if (m.kind === 'ult') return this.useUlt(u, p, tgt, m.mode, bonus);
    if (m.kind === 'card') return this.useCard(u, m.id);
    if (m.kind === 'impulse') {
      const boss = this.unit('boss');
      if (!boss || boss.dead) return;
      this.desc(`${u.name}이(가) 무언가에 이끌리듯 맨몸으로 ${this.nm(boss)}에게 파고든다.`);
      u.zone = boss.zone;
      await this.hitWith(u, boss, { mult: 1.5, label: '충동', bonus });
      u.hp = Math.max(1, u.hp - 15);
      this.addEro(u, 10);
      this.line(`→ ${u.name}: 반동 15. 침식 +10.`);
    }
  }

  // PC가 적 하나를 친다. 최종 피해 = floor(주력 × 스킬 × 장막 × 공명 × 과부하 × 치명)
  async hitWith(u, t, { mult = 1, label = '공격', bonus = {}, sure = false, ignoreVeil = false } = {}) {
    const b = this.b;
    if (!t || t.dead) return 0;
    // 20차: 가짜 코어 — 치는 순간 허상이 터지며 되튄다
    if (t.kind === 'object' && t.decoy && u.kind === 'player') return this.popDecoy(u, t);
    const o = OVER[u.over || 0];
    const emp = u.status.empower;
    if (emp) { mult *= emp.mult; delete u.status.empower; }
    const markB = t.status.mark ? 4 : 0;
    const dc = (t.kind === 'player' ? t.def + this.defMod(t) : (t.dc ?? 20) - (t.status.bane ? 6 : 0));
    const leapB = u.status.leap || 0;
    if (leapB) delete u.status.leap;
    const chkB = u.checkB + o.check + this.hitMod(u) + markB + (bonus.guard ? 5 : 0) + leapB + (this.lawFx().hitRanged && (u.range || 0) >= 2 ? this.lawFx().hitRanged : 0) + this.oddsBonus(u) + this.duetHit(u);
    let r;
    if (sure || bonus.lure || this.duetSure(u, t)) {
      const die = await this.roll(20);
      r = { die, total: die + chkB, res: bonus.lure ? 'crit' : 'hit', ok: true };
    } else r = this.oddsFlip(u, await this.d20(chkB, dc, u.kind === 'player' ? u : null));
    // 가열 조리: 치명타 확률 대폭 상승 (주사위 15 이상이면 대성공)
    if (u.status.sear && r.ok && r.res !== 'crit' && r.die >= 15) r.res = 'crit';
    if (!r.ok) {
      if (b.odds && t.kind === 'boss') this.oddsMiss(u);
      this.line(`${u.name}: ${label} d20 ${r.die} + ${chkB} = ${r.total} vs ${dc} → ${r.flipped ? '뒤집혔다. 맞을 것이 ' : ''}${r.res === 'fumble' ? '대실패!' : '빗나감'}`);
      this.pop(t, r.res === 'fumble' ? '대실패' : 'MISS', 'miss');
      return 0;
    }
    const roll = await this.roll(10);
    const main = u.base + roll;
    const crit = r.res === 'crit' ? 1.5 : 1;
    const isBoss = t.kind === 'boss';
    const pierce = ignoreVeil || o.pierce || bonus.pierce;
    const veilF = isBoss ? (b.broken > 0 ? 2 : (b.veil > 0 && !pierce ? this.def.veilCut ?? 0.5 : 1)) : 1; // veilCut: 장막이 있는 동안 받는 피해 비율 (기본 절반)
    const resF = (bonus.mark ? 1.5 : bonus.guard ? 1.3 : 1) + ((bonus.mark || bonus.guard || bonus.lure || bonus.pierce) && this.b.feastRes > 0 ? 0.25 : 0);
    const lf = this.lawFx();
    const lawF = (u.darkCore && lf.darkDmg ? lf.darkDmg : 1) * (lf.spot ? (u.charId === lf.spot ? 1.3 : 0.6) : 1) * (isBoss && b.broken <= 0 ? lf.dealt || 1 : 1);
    const blunt = isBoss && this.def.mend && b.broken <= 0 ? lf.blunt ?? this.def.mend.blunt ?? 0.4 : 1; // 때려서는 잘 안 줄어드는 상대
    let dmg = Math.floor(main * mult * blunt * veilF * resF * o.dmg * crit * this.dmgMod(u) * (t.status.mark ? 1.5 : 1) * (t.status.peeled ? 1.25 : 1) * lawF * this.oddsMul(u) * this.duetMul(u) * this.poleMul(u) * this.relayMul(u) * (b.names ? this.namesMul(u) : 1) * (b.rule ? this.ruleMul(u) * this.bindMul(u) * this.evacMul(u) : 1) * this.vowMul(u));
    if ((t.weak || []).includes(this.host.s.players[u.id]?.char.skillType)) dmg = Math.floor(dmg * 1.5);
    const dealt = this.damage(t, dmg, false, true);
    const held = isBoss && dealt < (b.link || b.beat || b.tug || b.odds || b.duet || b.rec || b.pole || b.relay || b.names || b.rule || b.bind || b.evac ? Math.round(dmg * this.linkCut()) : dmg) && b.phaseHold != null && !(b.still && t.st);
    const tags = [r.flipped ? '뒤집혀서 맞았다' : '', b.still && t.st ? '멈춰 있어 쌓인다' : '', r.res === 'crit' ? '대성공!' : '', veilF < 1 ? '장막' : veilF === 2 ? 'BREAK ×2' : '', isBoss && (b.link || b.beat || b.tug || b.odds || b.duet || b.rec || b.pole || b.relay || b.names || b.rule || b.bind) && this.linkCut() < 1 ? `${b.rule ? '그가 쓴 규칙' : b.names ? '무거운 망태기' : b.relay ? '겹쳐 찍힌 몸' : b.pole ? '깃이 삼킨 소리' : b.odds ? '덜 맞은 장부' : b.tug ? '느슨한 줄' : b.link ? '한쪽 줄' : '어긋난 박자'} ×${this.linkCut()}` : '', o.dmg > 1 ? `과부하 ×${o.dmg}` : '', resF > 1 ? `공명 ×${resF}` : '', blunt < 1 ? `${this.def.mend.bluntWord || '무뎌짐'} ×${blunt}` : '', held ? '페이즈 전환선에 막힘' : ''].filter(Boolean).join(' · ');
    this.line(`${u.name}: ${label} d20 ${r.die} + ${chkB} = ${r.total} vs ${dc} → ${dealt} 피해${tags ? ` (${tags})` : ''}. ${this.nm(t)} HP ${t.hp}/${t.maxHp}`);
    if (u.kind === 'player') { this.gauge(`hit:${t.kind}`); this.gauge(`hit:${t.kind}:${u.charId}`); }
    if (b.odds && isBoss) this.oddsWon(u);
    this.checkDown(t);
    if (r.res === 'crit') { this.pop(t, '대성공!', 'crit'); if (r.die === 20) this.host.grantTitle(u.id, '일격필살'); }
    // 장막 깎기
    if (isBoss && b.veil > 0 && b.broken <= 0) {
      let cut = 1 + (r.res === 'crit' ? 1 : 0) + (o.veil || 0) + (bonus.mark ? 1 : 0);
      this.cutVeil(cut, u);
    }
    if (b.pvp && t.kind === 'player') this.checkDown(t);
    return dealt;
  }

  // 본 게임: 살려서 무너뜨리는 상대. def.mend = { kit:{annotate,bind}, potion, held(묶였을 때 배수), blunt(때렸을 때 배수), bluntWord, text:{foe:[],held:[]} }
  // 묶여 있으면(무형의 그물) held배, 공명이면 1.5배, law.fx.mend가 있으면 그만큼 더 곱한다. 눈금 사건은 mend:foe / mend:held
  mend(t, amt, { by = '', reso = false } = {}) {
    const b = this.b, M = this.def.mend;
    if (!M || !t || t.dead) return;
    const held = (t.status.root || 0) > 0;
    const lawM = this.lawFx().mend ?? 1, boost = b.mendBoost || 1;
    b.mendBoost = 0;
    const k = held ? 'held' : 'foe';
    const T = [].concat(M.text?.[k] || []);
    b.mendN = (b.mendN || 0) + 1;
    if (T.length) this.desc(T[(b.mendN - 1) % T.length]);
    const d = this.damage(t, amt * (held ? M.held || 2 : 1) * (reso ? 1.5 : 1) * lawM * boost, true);
    const tags = [held ? `묶인 채로 ×${M.held || 2}` : '', reso ? '공명 ×1.5' : '', lawM !== 1 ? `${b.law?.name || ''} ×${lawM}` : '', boost !== 1 ? `이자 ×${boost}` : ''].filter(Boolean).join(' · ');
    this.line(`${by ? `${by} ` : ''}→ ${this.nm(t)}을(를) 살린다. 살아난 만큼 찢어진다: ${d} 피해${tags ? ` (${tags})` : ''}. HP ${t.hp}/${t.maxHp}`);
    this.gauge(held ? 'mend:held' : 'mend:foe');
    this.cutVeil(1, null);
    this.checkDown(t);
  }

  popDecoy(u, t) {
    const b = this.b;
    t.hp = 0; t.dead = true; t.seen = true;
    this.pop(t, '허상!', 'ko');
    this.gauge('decoy'); // 본 게임: 가짜를 깨면 움직이는 눈금
    for (const x of [].concat(this.def.decoyText || `${t.label || t.name}은(는) 허상이었다. 깨지는 순간 균열이 되튄다!`)) this.desc(x.replaceAll('{name}', t.label || t.name).replaceAll('{who}', u.name));
    const back = Math.max(1, Math.round(u.maxHp * (this.def.decoyBack ?? 0.12)));
    this.damage(u, back, true);
    this.line(`→ ${u.name}: 되튄 균열에 HP -${back}`);
    if (b.broken <= 0 && b.veil < b.veilMax) { b.veil += 1; this.line(`→ 장치가 허상의 틈으로 숨을 돌린다. 장막 +1 (${b.veil}/${b.veilMax})`); }
    return 0;
  }

  cutVeil(n, by) {
    const b = this.b;
    if (b.veil <= 0 || b.broken > 0 || n <= 0) return;
    if (b.still) { const bs = this.unit('boss'); if (bs?.st && this.isStill(bs)) { bs.bankVeil = Math.min(b.veil, (bs.bankVeil || 0) + n); this.line(`◌ 장막에 간 금이 멈춰 있다. 시간이 닿으면 ${bs.bankVeil}칸이 떨어진다.`); return; } }
    b.veil = Math.max(0, b.veil - n);
    this.line(`→ 장막 -${n}. 남은 장막 ${b.veil}/${b.veilMax}`);
    if (b.veil === 0) this.triggerBreak(by);
  }

  triggerBreak() {
    const b = this.b;
    const boss = this.unit('boss');
    b.broken = 2; // 이번 라운드와 다음 라운드
    if (b.intent) b.intent = { ...b.intent, canceled: true };
    this.pop(boss, 'BREAK!', 'crit');
    this.mark(`BREAK! ${this.nm(boss)}의 장막이 무너졌다. 예고가 취소되고, 다음 라운드까지 아무것도 하지 못하며 받는 피해 2배.`);
    const bt = this.def.breakText;
    if (this.def.layers) {
      const n = this.def.layers - b.layers; // 몇 번째 겹인가 (0부터)
      b.layers = Math.max(0, b.layers - 1);
      this.mark(b.layers ? `한 겹이 벗겨졌다. 남은 장막 ${b.layers}겹.` : '마지막 겹이 벗겨졌다. 이제 장막이 다시 덮이지 않는다.');
      this.narrate((Array.isArray(bt) ? bt[Math.min(n, bt.length - 1)] : bt) || `${this.nm(boss)}의 장막이 한 겹 벗겨진다!`);
    } else this.narrate(bt || `${this.nm(boss)}의 장막이 찢어진다!`);
  }

  // 실제로 들어간 피해
  damage(t, dmg, pure = false, defer = false) {
    const b = this.b;
    dmg = Math.max(0, Math.round(dmg));
    if (b.pvp && t.kind === 'player' && !pure) dmg = Math.max(1, Math.round(dmg * 0.35));
    if (b.still && t.side === 'enemy' && t.st && this.isStill(t)) return this.stillBank(t, dmg);
    if (b.link && t.kind === 'player' && !pure) dmg = this.linkShare(t, dmg);
    if (b.duet && t.kind === 'player' && !pure) dmg = this.duetShare(t, dmg);
    if (b.pole && t.kind === 'player' && !pure) dmg = this.poleWard(dmg);
    if (b.relay && t.kind === 'player' && !pure) dmg = this.relayWard(dmg);
    if (b.names && t.kind === 'player' && !pure) dmg = this.namesWard(dmg);
    if (b.rule && t.kind === 'player' && !pure) dmg = this.ruleWard(dmg);
    if (b.bind && t.kind === 'player' && !pure) dmg = this.bindWard(dmg);
    if (b.evac && t.kind === 'player' && !pure) dmg = this.evacWard(dmg);
    if ((b.link || b.beat || b.tug || b.odds || b.duet || b.rec || b.pole || b.relay || b.names || b.rule || b.bind || b.evac) && t.kind === 'boss') dmg = Math.round(dmg * this.linkCut());
    // 페이즈 컷 보호: 한 번에 전환선을 뚫고 내려가지 않는다
    if (t.kind === 'boss' && !this.def.immortal) {
      (this.def.phases || []).forEach((ph, i) => {
        if (b.phaseDone[i]) return;
        const line = Math.floor(t.maxHp * ph.at);
        if (t.hp - dmg < line) { dmg = Math.max(0, t.hp - line); b.phaseHold = i; }
      });
    }
    // 20차: 쌍둥이 코어가 남아 있으면 보스는 절반 아래로 내려가지 않는다 (거울 너머 반쪽이 받친다)
    if (t.kind === 'boss' && !b.twinDone && b.units.some((o) => o.kind === 'object' && o.twin)) {
      const floor = Math.floor(t.maxHp * (this.def.twinFloor ?? 0.5));
      if (t.hp - dmg < floor) {
        dmg = Math.max(0, t.hp - floor);
        if (!b.twinHoldSaid) { b.twinHoldSaid = true; this.mark(this.def.twinHold || '거울 너머 반쪽이 남은 몸을 받친다. 두 코어를 같은 라운드에 깨야 한다.'); }
      }
    }
    // 20차: 진짜 코어(hold)가 남아 있으면 보스는 정해진 선 아래로 내려가지 않는다
    if (t.kind === 'boss' && b.units.some((o) => o.kind === 'object' && o.hold && !o.dead)) {
      const floor = Math.floor(t.maxHp * (this.def.holdFloor ?? 0.5));
      if (t.hp - dmg < floor) {
        dmg = Math.max(0, t.hp - floor);
        if (!b.holdSaid) { b.holdSaid = true; this.mark(this.def.holdText || '진짜 코어가 남아 있는 한 장치는 무너지지 않는다.'); }
      }
    }
    if (b.bind && t.kind === 'boss') dmg = this.bindHold(t, dmg);
    if (b.evac && t.kind === 'boss') dmg = this.evacHold(t, dmg);
    t.hp = Math.max(0, t.hp - dmg);
    this.pop(t, `-${dmg}`, t.kind === 'player' ? 'hurt' : 'dmg');
    if (t.kind === 'boss' && t.disguised) {
      t.disguised = false;
      const um = this.def.disguise?.unmask || `${t.name}의 정체가 드러났다!`;
      for (const x of [].concat(um)) this.desc(x);
      this.narrate(um);
    }
    if (t.kind === 'boss' && this.def.immortal && t.hp === 0) {
      const im = this.def.immortal;
      t.hp = Math.round(t.maxHp * (im.heal ?? 1));
      b.revived = (b.revived || 0) + 1;
      const said = b.revived === 1 ? (im.text || '쓰러졌던 적이 다시 일어난다.') : (im.again || im.text || '다시 일어난다.');
      for (const x of [].concat(said)) this.desc(x);
      this.narrate(said);
      for (const [gid, d] of Object.entries(im.gauge || {})) this.gaugeAdd(gid, d); // 쓰러뜨릴 때마다 눈금이 움직인다
      if (im.stun) t.status.stun = 2;
      if (im.note) this.mark(im.note);
      return dmg;
    }
    if (t.hp === 0 && !t.dead && !defer) this.kill(t);
    return dmg;
  }

  checkDown(t) {
    if (t.hp === 0 && !t.dead) this.kill(t);
  }

  kill(t) {
    const b = this.b;
    t.dead = true;
    this.pop(t, t.kind === 'player' ? '쓰러짐' : t.kind === 'object' ? '파괴!' : '격파!', 'ko');
    if (t.kind === 'player' && (b.pvp || this.def.nonLethal)) {
      t.down = true;
      this.line(b.pvp ? `${t.name}이(가) 쓰러져 정신을 잃었다.` : (this.def.downText ? this.def.downText.replaceAll('{name}', t.name) : `${t.name}이(가) 쓰러졌다. 결계가 마지막 일격을 막는다.`));
    } else if (t.kind === 'player') {
      if (this.rescue) {
        t.down = true;
        this.line(`${t.name}이(가) 쓰러졌다. 숨은 붙어 있다.`);
      } else if (this.host.s.test) {
        t.down = true; // 시험 전투: 실제로 죽지는 않는다
        this.line(`${t.name}이(가) 숨을 거뒀다. (시험 전투라 실제로 죽지는 않는다)`);
      } else {
        this.line(`${t.name}이(가) 숨을 거뒀다.`);
        this.host.playerDied(t.id);
      }
      const x = this.players().find((y) => !y.dead);
      if (x && !b.pvp) {
        x.status.inherit = 999;
        this.mark(`계승: ${x.name}이(가) ${t.name}의 몫까지 짊어진다. 판정 +3, 주는 피해 1.3배.`);
      }
    } else if (t.kind === 'object') {
      t.seen = true;
      this.desc(`${t.label || t.name}이(가) 부서졌다.`);
      if (t.hold && !b.units.some((o) => o.kind === 'object' && o.hold && !o.dead)) {
        for (const x of [].concat(this.def.holdBreak || '진짜 코어가 부서졌다!')) this.desc(x);
        this.narrate(this.def.holdBreak || '진짜 코어가 부서졌다!');
        const bs = this.unit('boss');
        if (bs && !bs.dead) { bs.hp = Math.max(1, Math.floor(bs.hp * 0.5)); this.mark(`→ ${this.nm(bs)}의 심장이 비었다. HP ${bs.hp}/${bs.maxHp}.`); if (b.veil > 0 && b.broken <= 0) this.cutVeil(b.veil, null); }
      }
      const ob = t.onBreak || {};
      t.brokeAt = b.round;
      if (ob.gauge) { for (const [gid, d] of Object.entries(ob.gauge)) { const g = b.gauges?.find((x) => x.id === gid); if (g) { const bf = g.v; g.v = Math.max(0, Math.min(g.max, g.v + d)); this.mark(`${g.label} ${d > 0 ? '+' : ''}${g.v - bf} → ${g.v}%`); } } }
      for (const x of [].concat(ob.text || [])) this.desc(x);
      if (ob.text) this.narrate(ob.text);
      if (t.anchor) {
        this.cutVeil(2);
        if (!b.units.some((o) => o.anchor && !o.dead)) {
          this.desc(this.def.anchorBroken || '보스를 지키던 힘이 사라졌다!');
          b.veilMax = Math.max(1, b.veilMax - 2);
          this.mark(`받치던 것이 모두 부서져 장막이 얇아졌다. 장막 최대 ${b.veilMax}칸.`);
        }
      }
    } else this.line(`${t.name}이(가) 쓰러졌다.`);
  }

  // ---------- 스킬 ----------
  async useSkill(u, p, tgt, bonus) {
    const sk = skillOf(p.char);
    const tag = `${u.name}의 「${p.char.skillName}」(${sk.name})`;
    if (u.mp >= SKILL_MP) u.mp -= SKILL_MP;
    else u.mp = 0; // 모자라면 과부하로 이미 밀어붙였다
    this.pop(u, `「${p.char.skillName}」`, 'skill');
    const range = rangeZ(sk.range);
    const needT = sk.target === 'enemy' || sk.target === 'ally' || sk.target === 'cell';
    let t = sk.target === 'self' ? u : tgt;
    if (needT && (!t || t.dead)) return this.line(`${tag}: 대상이 없다. 무효.`);
    if (sk.target === 'enemy' && !this.foe(u, t)) return this.line(`${tag}: 적에게만 쓸 수 있다. 무효.`);
    if (sk.target === 'ally' && this.foe(u, t)) return this.line(`${tag}: 아군에게만 쓸 수 있다. 무효.`);
    if (t && t !== u && zdist(u, t) > range) return this.line(`${tag}: ${this.nm(t)}까지 ${zdist(u, t)}칸. 사거리 ${range} 밖이라 무효.`);
    const healAmt = async (base) => Math.round((base * 3 + (await this.roll(10))) * u.power);
    switch (sk.fx) {
      case 'strike': {
        this.line(`${tag}!`);
        await this.hitWith(u, t, { mult: sk.mult || 1.5, label: sk.name, bonus, sure: sk.sure });
        if (sk.root && !t.dead) { t.status.root = 2; this.line(`→ ${this.nm(t)}이(가) 묶였다. 다음 공격 명중 -4.`); }
        break;
      }
      case 'multi':
        this.line(`${tag}!`);
        for (let i = 0; i < (sk.hits || 2) && !t.dead; i++) await this.hitWith(u, t, { mult: 0.8, label: `${i + 1}연격`, bonus });
        break;
      case 'charge':
        u.zone = t.zone;
        this.line(`${tag}! ${ZONES[u.zone]}번 칸까지 돌진.`);
        await this.hitWith(u, t, { mult: sk.mult || 1.2, label: sk.name, bonus });
        u.status.taunt = 1;
        break;
      case 'drain': {
        this.line(`${tag}!`);
        const d = await this.hitWith(u, t, { mult: sk.mult || 1.2, label: sk.name, bonus });
        if (d) { const h = Math.round(d / 2); u.hp = Math.min(u.maxHp, u.hp + h); this.pop(u, `+${h}`, 'heal'); this.line(`→ ${u.name} HP +${h}`); }
        break;
      }
      case 'blast': {
        const z = t.zone;
        const hit = this.enemiesOf(u).filter((e) => e.zone === z);
        this.line(`${tag}! ${ZONES[z]}번 칸 폭발.`);
        for (const e of hit) await this.hitWith(u, e, { mult: sk.mult || 1.5, label: sk.name, bonus: e.kind === 'boss' ? bonus : {} });
        break;
      }
      case 'aura': u.status.guard = 2; u.status.aura = 2; this.line(`${tag}! 받는 피해 절반, 붙은 적에게 반격.`); break;
      case 'guard': u.status.guard = sk.turns || 1; if (sk.taunt) u.status.taunt = sk.turns || 1; this.line(`${tag}! 받는 피해 절반.${sk.taunt ? ' 적의 시선이 쏠린다.' : ''}`); break;
      case 'guardArea':
        for (const x of this.livingPlayers()) if (!this.foe(u, x) && x.zone === u.zone) x.status.guard = 1;
        u.status.taunt = 1;
        this.line(`${tag}! 같은 칸 아군이 받는 피해 절반.`);
        break;
      case 'heal': {
        const h = await healAmt(sk.base || 6);
        t.hp = Math.min(t.maxHp, t.hp + h);
        this.pop(t, `+${h}`, 'heal');
        this.line(`${tag}! ${t.name} HP +${h}.`);
        if (sk.extra === 'guard') t.status.guard = 1;
        if (sk.extra === 'reveal') this.revealAim();
        break;
      }
      case 'healArea': {
        const z = sk.target === 'self' ? u.zone : t.zone;
        this.line(`${tag}!`);
        for (const x of this.livingPlayers().filter((y) => !this.foe(u, y) && Math.abs(y.zone - z) <= (sk.area >= 2 ? 1 : 0))) {
          const h = await healAmt(sk.base || 5);
          x.hp = Math.min(x.maxHp, x.hp + h);
          this.pop(x, `+${h}`, 'heal');
          this.line(`→ ${x.name} HP +${h}`);
        }
        break;
      }
      case 'empower': t.status.empower = { mult: sk.mult || 1.5 }; this.line(`${tag}! ${t.name}의 다음 공격 피해 ${sk.mult}배.`); break;
      case 'haste': t.status.haste = 1; this.pop(t, '가속', 'buff'); this.line(`${tag}! ${t.name}이(가) 이번 라운드에 한 번 더 친다.`); break;
      case 'evade': u.status.evade = 1; u.status.taunt = 1; this.line(`${tag}! 다음 공격을 미리 읽는다.`); break;
      case 'mark': t.status.mark = (sk.turns || 2); this.pop(t, '표적', 'buff'); this.line(`${tag}! ${this.nm(t)}을(를) 표적으로. 명중 +4, 피해 1.5배.`); break;
      case 'shield': {
        const amt = Math.round((sk.base || 6) * 6 * u.power / 2);
        t.status.shield = (t.status.shield || 0) + amt;
        this.pop(t, `보호막 ${amt}`, 'buff');
        this.line(`${tag}! ${t.name}에게 보호막 ${amt}.`);
        break;
      }
      case 'seal': t.status.seal = (sk.turns || 2); this.pop(t, '봉쇄', 'buff'); this.line(`${tag}! ${this.nm(t)}이(가) 묶였다. 명중 -4.`); break;
      default: this.line(`${tag}!`);
    }
  }

  // 캐릭터 전용 스킬 (kit)
  async useKit(u, p, sk, tgt, bonus) {
    if (!sk) return this.line(`${u.name}: 그 스킬을 쓸 수 없다.`);
    const tag = `${u.name}의 「${sk.name}」`;
    if (sk.fx === 'leap') return this.line(`${tag}: 보조 행동으로 쓰는 기술이다.`);
    const need = sk.mp || 0;
    let t = sk.target === 'self' ? u : tgt;
    const needT = ['enemy', 'ally', 'any'].includes(sk.target);
    if (needT && (!t || t.dead)) return this.line(`${tag}: 대상이 없다. 무효.`);
    if (sk.target === 'enemy' && !this.foe(u, t)) return this.line(`${tag}: 적에게만 쓸 수 있다. 무효.`);
    const mending = Boolean(this.def.mend && MEND_FX.has(sk.fx) && this.foe(u, t) && t.kind === 'boss');
    if (sk.target === 'ally' && this.foe(u, t) && !mending) return this.line(`${tag}: 아군에게만 쓸 수 있다. 무효.`);
    const range = sk.range ?? 1;
    if (t && t !== u && zdist(u, t) > range) return this.line(`${tag}: ${this.nm(t)}까지 ${zdist(u, t)}칸. 사거리 ${range} 밖이라 무효.`);
    const needM = Math.round(need * (this.lawFx().mpMul || 1));
    if (needM) { if (u.mp >= needM) u.mp -= needM; else u.mp = 0; }
    if (needM) this.pop(u, `「${sk.name}」`, 'skill');
    const b = this.b;
    if (mending) {
      this.mend(t, this.def.mend.kit?.[sk.fx] || 50, { by: tag, reso: Boolean(bonus.mark || bonus.pierce) });
      this.gauge(`skill:${sk.fx}`);
      return undefined;
    }
    switch (sk.fx) {
      case 'strike': {
        if (need) this.line(`${tag}!`);
        await this.hitWith(u, t, { mult: sk.mult || 1, label: sk.name, bonus });
        if (sk.veil && t.kind === 'boss') this.cutVeil(sk.veil, u);
        break;
      }
      case 'pierce': {
        // 관통: 대상과 같은 칸의 적을 모두 꿰뚫는다. 장막이 있어도 장막 1칸은 반드시 끊는다
        this.line(`${tag}! ${ZONES[t.zone]}번 칸을 관통한다.`);
        const line = this.enemiesOf(u).filter((e) => e.zone === t.zone && e.kind !== 'object');
        const veilBefore = b.veil;
        for (const e of [t, ...line.filter((e) => e !== t)]) await this.hitWith(u, e, { mult: sk.mult || 1.5, label: sk.name, bonus: e.kind === 'boss' ? bonus : {} });
        if (sk.sureVeil && b.veil === veilBefore && b.veil > 0 && b.broken <= 0 && this.unit('boss') && !this.unit('boss').dead) this.cutVeil(1, u);
        break;
      }
      case 'pry': {
        // 행간 파고들기: 갑옷의 띄어쓰기를 파고든다. 피해 + 덧입은 힘 벗김 + 장막 1 + 2라운드 받는 피해 1.25배
        this.line(`${tag}!`);
        this.desc(sk.narr || '단단해 보이던 갑옷에 한 칸 비어 있는 자리가 있다. 손이 그 칸으로 들어간다.');
        const got = await this.hitWith(u, t, { mult: sk.mult || 1.1, label: sk.name, bonus });
        if (got && !t.dead) {
          for (const k of ['guard', 'aura', 'boon', 'charged']) delete t.status[k];
          if (t.kind === 'boss' && sk.veil) this.cutVeil(sk.veil, u);
          t.status.peeled = sk.turns || 2;
          this.pop(t, '틈', 'buff');
          this.line(`→ ${this.nm(t)}: 덧입은 힘이 벗겨진다. ${sk.turns || 2}라운드 동안 받는 피해 1.25배.`);
        }
        break;
      }
      case 'crush': {
        // 중력 붕괴: 대상과 그 칸의 적을 모두 짓누르고, 옆 칸에도 절반이 튄다
        this.line(`${tag}! ${ZONES[t.zone]}번 칸이 통째로 가라앉는다.`);
        this.desc(sk.narr || '보이지 않는 추가 떨어진다. 바닥이 둥글게 꺼지고, 그 원 안의 것들이 한꺼번에 무릎을 꿇는다.');
        const z = t.zone;
        const all = this.enemiesOf(u).filter((e) => e.kind !== 'object' || e === t);
        for (const e of [t, ...all.filter((x) => x !== t && x.zone === z)]) await this.hitWith(u, e, { mult: sk.mult || 1.2, label: sk.name, bonus: e.kind === 'boss' ? bonus : {} });
        for (const e of all.filter((x) => !x.dead && Math.abs(x.zone - z) === 1)) await this.hitWith(u, e, { mult: (sk.mult || 1.2) * 0.5, label: `${sk.name} (여파)` });
        break;
      }
      case 'net': {
        // 무형의 그물: 적이면 관절을 묶고(이동 불가·명중 하락), 아군이면 낚아채 위험에서 빼낸다
        if (this.foe(u, t)) {
          this.line(`${tag}! 보이지 않는 실 수백 가닥이 ${this.nm(t)}의 관절에 감긴다.`);
          t.status.root = Math.max(t.status.root || 0, sk.turns || 2);
          t.status.weak = Math.max(t.status.weak || 0, 1);
          t.status.mark = Math.max(t.status.mark || 0, 1);
          if (t.kind === 'boss') this.cutVeil(sk.veil || 1, u);
          this.pop(t, '결박', 'buff');
          this.line(`→ ${this.nm(t)}: ${sk.turns || 2}라운드 동안 움직이지 못하고 명중 -4. 이번 라운드 공격 피해 절반, 아군이 때리면 피해 1.5배.`);
          this.revealAim();
        } else {
          this.line(`${tag}! ${t.id === u.id ? '자신' : t.name}의 옷깃을 실이 낚아챈다.`);
          for (const k of ['root', 'seal']) delete t.status[k];
          t.status.evade = 1;
          t.status.shield = (t.status.shield || 0) + (sk.shield || 20);
          this.pop(t, '낚아챔', 'buff');
          this.line(`→ ${t.name}: 이번 라운드 첫 공격을 피한다. 보호막 ${sk.shield || 20}.`);
        }
        break;
      }
      case 'annotate': {
        // 보강 주석: 2라운드 동안 판정 +3, 피해 1.3배, MP 회복, 나쁜 상태 하나 막음
        this.line(`${tag}! ${t.id === u.id ? '자신' : t.name}의 다음 동작 옆에 작은 글씨 한 줄이 붙는다.`);
        t.status.noted = sk.turns || 2;
        const give = sk.give || 15;
        t.mp = Math.min(t.maxMp, t.mp + give);
        for (const k of ['weak', 'chill', 'sick']) if (t.status[k]) { delete t.status[k]; break; }
        this.pop(t, '주석', 'buff');
        this.line(`→ ${t.name}: ${sk.turns || 2}라운드 동안 판정 +3, 주는 피해 1.3배. MP +${give}.`);
        break;
      }
      case 'proof': {
        // 오탈자 교정: 적이면 하려던 짓을 한 박자 어긋나게, 아군이면 저주·이상을 바로잡는다
        if (this.foe(u, t)) {
          this.line(`${tag}! ${this.nm(t)}의 움직임에서 틀린 자리 하나를 짚는다.`);
          for (const k of ['guard', 'aura', 'boon', 'charged']) delete t.status[k];
          t.status.weak = Math.max(t.status.weak || 0, sk.turns || 1);
          if (t.kind === 'boss') this.cutVeil(sk.veil || 1, u);
          if (t.kind === 'object') await this.hitWith(u, t, { mult: 1.2, label: sk.name, sure: true });
          this.pop(t, '교정', 'buff');
          if (t.kind !== 'object') this.line(`→ ${this.nm(t)}: 덧입은 힘이 풀리고 이번 라운드 명중 -3, 피해 절반.`);
          this.revealAim();
        } else {
          for (const k of ['sick', 'weak', 'seal', 'root', 'cramp', 'panic', 'faint', 'chill', 'bane', 'unlucky']) delete t.status[k];
          if (t.ero) this.addEro(t, -(sk.ero || 25));
          t.status.steady = 2;
          this.pop(t, '교정', 'heal');
          this.line(`${tag}! ${t.id === u.id ? '자신' : t.name}에게 잘못 붙은 것들을 떼어 낸다. 나쁜 상태 해제, 2라운드 동안 판정 +2.`);
        }
        break;
      }
      case 'bind': {
        // 여백의 연결: 두 사람의 회로를 잇는다. 2라운드 과부하 반동 보류 + 받는 피해를 둘이 나눈다
        t.status.cap = 2;
        t.status.linked = 2;
        t.capCut = sk.capCut ?? 0.5; // 묶인 동안 필살기 반동을 이만큼만 받는다 (연결이 자라면 작아진다)
        const h = (sk.heal || 14) + Math.floor((u.mind || 0) * 0.4);
        t.hp = Math.min(t.maxHp, t.hp + h);
        if (t.over) this.lowerOver(t, 1);
        if (t.status.unlucky) t.status.unlucky = 1;
        this.pop(t, '연결', 'buff');
        this.line(`${tag}! ${t.id === u.id ? '자신' : t.name}의 회로와 가는 실 하나로 이어진다. HP +${h}. 2라운드 동안 과부하 반동 없음${t.id !== u.id ? ', 받는 피해의 1/3을 나눠 받는다' : ''}.`);
        break;
      }
      case 'gravity': {
        // S급 마력 압박: 장막 1칸 균열, 이번 라운드 그 적의 공격이 무뎌진다
        this.line(`${tag}! 공기가 무거워진다.`);
        this.desc(sk.narr || '보이지 않는 무게가 위에서 내리누른다.');
        if (t.kind === 'boss') this.cutVeil(sk.veil || 1, u);
        t.status.weak = 1;
        t.status.heavy = 1;
        this.line(`→ ${this.nm(t)}: 이번 라운드 명중 -4.`);
        break;
      }
      case 'dissect': {
        // 해체: 장막 2칸 + 표식 (피해 없음)
        this.line(`${tag}! ${this.nm(t)}의 마력 매듭을 손질 부위처럼 짚어 낸다.`);
        if (t.kind === 'boss') this.cutVeil(sk.veil || 2, u);
        else if (t.kind === 'object') await this.hitWith(u, t, { mult: 0.8, label: sk.name });
        t.status.mark = sk.turns || 2;
        this.pop(t, '표식', 'buff');
        this.line(`→ ${this.nm(t)}에 표식. ${sk.turns || 2}라운드 동안 명중 +4, 피해 1.5배.`);
        break;
      }
      case 'feed': {
        // 긴급 급식: 회복 + 과부하 -1 + 침식 -15
        const cook = p.char.free?.key === 'cook' ? p.char.free.value : 0;
        const h = (sk.heal || 25) + Math.floor(cook * (sk.cookMul || 1.4));
        t.hp = Math.min(t.maxHp, t.hp + h);
        this.pop(t, `+${h}`, 'heal');
        this.line(`${tag}! ${t.name} HP +${h}.`);
        if (t.over) this.lowerOver(t, 1);
        if (t.ero) { this.addEro(t, -(sk.ero || 15)); this.line(`→ ${t.name} 침식 -${sk.ero || 15}%.`); }
        break;
      }
      case 'sear': {
        // 가열 조리: 대상 과부하 +1을 강제로 걸되 이번 라운드 반동 0, 치명타 확률 대폭 상승
        this.line(`${tag}! ${t.name}의 마력에 불을 붙인다.`);
        t.status.sear = 1;
        if ((t.over || 0) < 3) await this.raiseOver(t, false);
        this.line(`→ ${t.name}: 이번 라운드 과부하 반동 없음, 주사위 15 이상이면 대성공.`);
        break;
      }
      case 'pulse': {
        // 맥박 조율: 회복 + 과부하 -1 + 폭주 눈금 -N + 2라운드 판정 +2
        const h = (sk.heal || 18) + Math.floor((u.mind || 0) * (sk.mindMul || 0.6));
        t.hp = Math.min(t.maxHp, t.hp + h);
        this.pop(t, `+${h}`, 'heal');
        this.line(`${tag}! ${t.id === u.id ? '자신' : t.name}의 마력 박동을 고른다. HP +${h}.`);
        if (t.over) this.lowerOver(t, 1);
        if (t.ero) { this.addEro(t, -(sk.ero || 20)); this.line(`→ ${t.name} ${eroName(t)} -${sk.ero || 20}%.`); }
        t.status.steady = 2;
        t.status.tuned = 1;
        this.line(`→ ${t.name}: 2라운드 동안 판정 +2. 흔들리던 손끝이 고정된다.`);
        break;
      }
      case 'buffer': {
        // 완충 장막: 아군 전원 보호막 + 이번 라운드 범위 공격의 주변 피해를 막는다
        const amt = (sk.shield || 28) + Math.floor((u.mind || 0) * (sk.mindMul || 0.5));
        this.line(`${tag}! 투명한 막이 전장에 얇게 펼쳐진다.`);
        this.desc(sk.narr || '소리 없는 막이 사람과 기둥 사이에 내려앉는다. 충격이 닿는 순간 물결처럼 퍼져 흩어진다.');
        for (const x of this.livingPlayers().filter((y) => !this.foe(u, y))) {
          x.status.shield = (x.status.shield || 0) + amt;
          this.pop(x, `보호막 ${amt}`, 'buff');
        }
        b.buffered = b.round;
        this.line(`→ 아군 전원 보호막 ${amt}. 이번 라운드 주변으로 튀는 충격이 흩어진다.`);
        break;
      }
      case 'erase': {
        // 잔향 소거: 아군이면 나쁜 상태·폭주 눈금을 지우고 기척을 감춘다, 적이면 덧입은 힘을 벗긴다
        if (!this.foe(u, t)) {
          for (const k of ['sick', 'weak', 'seal', 'root', 'cramp', 'panic', 'faint', 'chill', 'bane']) delete t.status[k];
          if (t.ero) this.addEro(t, -(sk.ero || 15));
          t.status.hidden = 1;
          this.line(`${tag}! ${t.id === u.id ? '자신' : t.name}에게 묻은 잔재를 닦아 낸다. 나쁜 상태 해제${t.ero != null ? `, ${eroName(t)} -${sk.ero || 15}%` : ''}, 이번 라운드 기척이 사라진다.`);
        } else {
          for (const k of ['guard', 'aura', 'boon', 'charged']) delete t.status[k];
          if (t.kind === 'boss') this.cutVeil(sk.veil || 1, u);
          this.line(`${tag}! ${this.nm(t)}이(가) 덧입은 힘을 벗겨 낸다.`);
          this.revealAim();
        }
        break;
      }
      case 'cap': {
        // 적정선 유지: 출력 상한을 안전선에 고정 (2라운드 과부하 반동 0, 과열 면제, 어둠 핵 잠잠) + 마력 나눠 주기
        t.status.cap = 2;
        t.status.tuned = 1;
        const give = Math.min(sk.give || 15, Math.max(0, u.mp));
        if (t !== u && give) { t.mp = Math.min(t.maxMp, t.mp + give); }
        this.pop(t, '적정선', 'buff');
        this.line(`${tag}! ${t.id === u.id ? '자신' : t.name}의 출력 상한을 안전선에 묶는다. 2라운드 동안 과부하 반동 없음${t !== u && give ? `, MP +${give}` : ''}.`);
        break;
      }
      case 'peel': {
        // 그림자 박리: 그림자를 바닥에서 떼어 묶는다. 피해 + 묶임(이동 불가·명중 -4) + 받는 피해 1.25배
        this.line(`${tag}! ${this.nm(t)}의 그림자가 바닥에서 벗겨진다.`);
        await this.hitWith(u, t, { mult: sk.mult || 0.8, label: sk.name, bonus });
        if (!t.dead) {
          t.status.root = Math.max(t.status.root || 0, sk.turns || 2);
          t.status.peeled = sk.turns || 2;
          this.pop(t, '그림자 박리', 'buff');
          this.line(`→ ${this.nm(t)}: ${sk.turns || 2}라운드 동안 움직이지 못하고 명중 -4, 받는 피해 1.25배 (그림자로 전이).`);
        }
        break;
      }
      case 'blackout': {
        // 무음 암전: 빛과 소리를 지운다. 적 전체 이번 라운드 명중 -4, 보스 장막 1칸, 쓴 사람 판정 +4
        this.line(`${tag}! 빛과 소리가 한꺼번에 꺼진다.`);
        this.desc(sk.narr || '어둠이 내려앉는 소리조차 없다. 그 안에서 흰 눈동자 한 쌍만 마력의 윤곽과 심장 박동을 또렷하게 본다.');
        for (const e of this.enemiesOf(u)) { e.status.weak = Math.max(e.status.weak || 0, 1); e.status.heavy = 1; }
        const boss = this.unit('boss');
        if (boss && !boss.dead) this.cutVeil(sk.veil || 1, u);
        u.status.night = 1;
        this.line(`→ 적 전체 이번 라운드 명중 -4, 피해 절반. ${u.name} 판정 +4.`);
        break;
      }
      default: this.line(`${tag}!`);
    }
    this.gauge(`skill:${sk.fx}`);
    if (t?.kind === 'player' && t.id !== u.id) this.gauge('aid'); // 옆 사람을 대놓고 돕는 기술
    // 22차 9장: 같은 사람이 같은 기술을 연달아 쓰면 'skill:repeat', 아니면 'skill:fresh'. forge 보스는 연달아 쓴 기술을 베껴 다음 공격에 싣는다
    b.lastSk ||= {};
    const rep = b.lastSk[u.id] === sk.id;
    b.lastSk[u.id] = sk.id;
    this.gauge(rep ? 'skill:repeat' : 'skill:fresh');
    const fb = this.def.forge && this.unit('boss');
    if (rep && fb && !fb.dead) {
      fb.status.forged = sk.name;
      this.mark(String(this.def.forge.text || '{boss}이(가) 「{skill}」의 기록을 베낀다.').replaceAll('{skill}', sk.name).replaceAll('{boss}', this.nm(fb)));
    }
  }

  revealAim() {
    const b = this.b;
    const tg = b.intent?.target ? this.unit(b.intent.target) : null;
    for (const x of this.livingPlayers()) {
      b.obs[x.id] = (b.obs[x.id] || []).filter((l) => l.kind !== 'tell' || l.t === b.intent?.tell);
      if (tg) b.obs[x.id].push({ t: `노리는 쪽: ${tg.id === x.id ? '나' : tg.name}`, kind: 'aim' });
    }
    this.line('→ 적의 다음 움직임이 정확히 보인다.');
  }

  // ---------- 필살기 ----------
  async useUlt(u, p, tgt, mode, bonus) {
    const ult = p.char.ult;
    if (!ult || !(u.ultLeft > 0)) return this.line(`${u.name}: 필살기를 더 쓸 수 없다.`);
    const tag = `${u.name}의 필살기 「${ult.name}」`;
    if ((!tgt || tgt.dead) && !['feast', 'equalize', 'maw', 'undo', 'zero'].includes(ult.kind)) return this.line(`${tag}: 대상이 없다. 무효 (횟수는 남는다).`);
    if ((u.ultFrom || 0) > this.b.round) return this.line(`${tag}: 아직 다음 장을 넘길 수 없다. ${u.ultFrom}라운드부터 쓸 수 있다 (횟수는 남는다).`);
    const countUse = () => {
      u.ultLeft -= 1;
      const rest = this.def.ultPlus?.[u.charId]?.wait; // 한 번 쓰면 이만큼 쉬어야 다음 장을 넘긴다
      if (rest) u.ultFrom = this.b.round + 1 + rest;
      const v = this.host.s.players[u.id].vars; v.ultUsed = (v.ultUsed || 0) + 1;
      this.b.cutin = { id: (this.b.cutin?.id || 0) + 1, who: u.name, charId: p.charId, name: ult.name, kind: ['blast', 'zero', 'maw'].includes(ult.kind) ? 'blast' : ['feast', 'undo'].includes(ult.kind) ? 'buff' : mode === 'debuff' ? 'debuff' : 'buff', line: ult.cut || ult.line || '', at: Date.now() };
      this.pop(u, `「${ult.name}」`, 'skill');
      this.gauge(`ult:${ult.kind}`);
    };
    if (ult.kind === 'equalize') {
      // 강제 평형: 전장의 모든 출력을 평균치로. 적은 예고 취소·약화, 아군은 과부하 0·마력 회복·폭주 눈금 크게 내림
      countUse();
      this.mark(`${tag}! 소리도 빛도 없다. 전장의 모든 출력이 한 줄로 고르게 눌린다.`);
      this.desc(ult.narr || '투명한 결계가 무음으로 닫힌다. 날뛰던 마력이 수평선처럼 평평해진다.');
      for (const e of this.enemiesOf(u)) {
        if (e.kind === 'object') continue;
        for (const k of ['guard', 'aura', 'boon', 'charged']) delete e.status[k];
        e.status.weak = Math.max(e.status.weak || 0, ult.turns || 2);
        if (e.kind === 'boss') { e.status.stun = 1; if (this.b.intent) this.b.intent = { ...this.b.intent, canceled: true }; }
      }
      const boss = this.unit('boss');
      if (boss && !boss.dead) this.cutVeil(ult.veil || 2, u);
      for (const x of this.livingPlayers().filter((y) => !this.foe(u, y))) {
        if (x.over) { x.over = 0; this.line(`→ ${x.name}: 과부하 0.`); }
        x.mp = Math.min(x.maxMp, x.mp + (ult.mp || 20));
        if (x.ero) this.addEro(x, -(ult.ero || 40));
        x.status.tuned = 1;
      }
      this.line(`→ 적 예고 취소, ${ult.turns || 2}라운드 동안 적 공격 약화(명중 -3, 피해 절반). 아군 과부하 0, MP +${ult.mp || 20}.`);
      return;
    }
    if (ult.kind === 'undo') {
      // 미완의 한 줄: 아군의 피해·상태이상·과부하를 직전 라운드 처음으로 되돌리고, 적의 이번 행동도 쓰이기 전으로 돌린다. 쓴 사람은 졸리고 배고프다
      countUse();
      this.mark(`${tag}! 방금 있었던 한 줄이 지워지기 직전으로 돌아간다.`);
      this.desc(ult.narr || '공기 위에 가는 취소선이 그어졌다가 사라진다. 깨진 것들이 깨지기 전의 자리를 기억해 낸다.');
      const snaps = this.b.snaps || [];
      const old = snaps[Math.max(0, snaps.length - (ult.back || 2))] || {};
      for (const x of this.livingPlayers().filter((y) => !this.foe(u, y))) {
        const w = old[x.id];
        const hp = Math.max(x.hp, w?.hp ?? x.hp, Math.round(x.maxHp * (ult.floor ?? 0.6)));
        const up = Math.min(x.maxHp, hp) - x.hp;
        x.hp += up;
        x.mp = Math.min(x.maxMp, x.mp + (ult.mp || 20));
        if (x.over) x.over = 0;
        for (const k of ['sick', 'weak', 'seal', 'root', 'cramp', 'panic', 'faint', 'chill', 'bane', 'stun', 'unlucky', 'drowsy']) delete x.status[k];
        if (x.ero) this.addEro(x, -(ult.ero || 40));
        if (up) this.pop(x, `+${up}`, 'heal');
        this.line(`→ ${x.name}: HP +${up}, 과부하 0, 나쁜 상태 해제, MP +${ult.mp || 20}.`);
      }
      const boss = this.unit('boss');
      if (boss && !boss.dead) {
        if (this.b.intent && this.b.intent.type !== 'none') { this.b.intent = { ...this.b.intent, canceled: true }; this.line(`→ ${this.nm(boss)}: 하려던 행동이 쓰이기 전으로 돌아간다. 이번 라운드 행동 취소.`); }
        for (const k of ['guard', 'aura', 'boon', 'charged']) delete boss.status[k];
        this.cutVeil(ult.veil || 1, u);
      }
      u.status.drowsy = 3;
      const me = this.host.s.players[u.id];
      if (me) me.food = Math.max(5, (me.food ?? 100) - (ult.hunger || 30));
      this.mark(`→ ${u.name}: 눈꺼풀이 무거워지고 배 속이 텅 빈다. 2라운드 동안 판정 -3, 포만도 -${ult.hunger || 30}.`);
      return;
    }
    if (ult.kind === 'zero') {
      // 무음의 재앙: 적 전체를 소리 없이 지운다 (필중, 장막 2칸). 반동 + 과부하 + 불운. 여백의 연결을 받는 동안이면 반동 절반·불운 한 라운드
      countUse();
      const tied = Boolean(u.status.cap);
      const free = this.duetFree(u); // 각주 보류: 값이 뒤로 미뤄진다
      if (free) u.ultLeft += 1;
      // 본 게임: def.ultPlus = { 캐릭터: { uses, grow, names:[…], text:[[…],…] } } 이 전투에서만 여러 번, 쓸 때마다 세진다
      const plus = this.def.ultPlus?.[u.charId];
      const nth = plus ? (u.ultN = (u.ultN || 0) + 1) : 1;
      const grow = plus ? (plus.grow || 1) ** (nth - 1) : 1;
      this.mark(`${tag}${plus?.names?.[nth - 1] ? ` ${plus.names[nth - 1]}` : ''}! 소리가 먼저 사라진다.${grow > 1 ? ` (위력 ×${Math.round(grow * 100) / 100})` : ''}`);
      const own = plus?.text?.[nth - 1];
      if (own) for (const t of [].concat(own)) this.desc(t);
      else this.desc(ult.narr || '바람도, 물소리도, 숨소리도 없다. 눈에 보이지 않는 한 장이 전장 위로 덮였다가 걷힌다. 걷힌 자리에는 아무것도 없다.');
      let total = 0;
      for (const e of this.enemiesOf(u).filter((x) => !x.dead && (x.kind !== 'object' || (x.seen !== false && !x.anchor)))) {
        total += await this.hitWith(u, e, { mult: (ult.mult ?? 1.5) * 2 * grow, label: `★ ${ult.name}`, bonus: e.kind === 'boss' ? bonus : {}, sure: true });
      }
      const boss = this.unit('boss');
      if (boss && !boss.dead) this.cutVeil(ult.veil || 2, u);
      if (free) { this.mark('→ 각주가 값을 붙들어 둔다. 반동도, 불운도, 줄어드는 횟수도 없다.'); this.gauge('ult:zero:tied'); return; }
      let back = Math.min(Math.floor(u.maxHp * 0.35), Math.round(total * (ult.recoil ?? 0.18)));
      back = Math.max(1, Math.round(back * (tied ? u.capCut ?? 0.5 : 1) * (1 - (u.eqRecoil || 0))));
      const hb = u.hp;
      u.hp = Math.max(1, u.hp - back);
      this.pop(u, `-${hb - u.hp}`, 'hurt');
      this.line(`→ 반동. ${u.name} HP -${hb - u.hp} → ${u.hp}/${u.maxHp}${tied ? ` (여백의 연결이 ${(u.capCut ?? 0.5) <= 0.3 ? '거의 다' : '절반을'} 붙들어 둔다)` : ''}`);
      if (!tied && (u.over || 0) < 3) await this.raiseOver(u, false);
      u.status.unlucky = tied ? 2 : 3;
      this.gauge(tied ? 'ult:zero:tied' : 'ult:zero:raw');
      if (plus) this.gauge(`ult:zero:${nth}${tied ? ':tied' : ':raw'}`);
      this.mark(`→ ${u.name}: 운이 등을 돌린다. ${tied ? '한' : '두'} 라운드 동안 판정 -4, 높은 눈이 나오면 다시 굴려 낮은 쪽.`);
      return;
    }
    if (ult.kind === 'maw') {
      // 밤의 식도: 적 전체를 칠흑으로 삼킨다 (필중). 반동과 어둠 폭주 — 조율을 받은 라운드면 부작용 없음
      countUse();
      const tuned = u.status.tuned || u.status.cap;
      this.mark(`${tag}! 해도 법칙도 없는 칠흑이 전방을 삼킨다.`);
      let total = 0;
      for (const e of this.enemiesOf(u).filter((x) => !x.dead && (x.kind !== 'object' || x.seen !== false))) {
        total += await this.hitWith(u, e, { mult: (ult.mult ?? 1.4) * 2, label: `★ ${ult.name}`, bonus: e.kind === 'boss' ? bonus : {}, sure: true });
      }
      this.gauge(tuned ? 'ult:maw:tuned' : 'ult:maw:raw');
      if (tuned) {
        this.mark(`→ 조율과 맞물렸다. 반동도, 검은 소음도 없다.`);
      } else {
        const back = Math.max(1, Math.round(Math.min(Math.floor(u.maxHp / 3), Math.round(total * (ult.recoil ?? 0.15))) * (1 - (u.eqRecoil || 0))));
        const hb = u.hp;
        u.hp = Math.max(1, u.hp - back);
        this.pop(u, `-${hb - u.hp}`, 'hurt');
        this.line(`→ 반동. ${u.name} HP -${hb - u.hp} → ${u.hp}/${u.maxHp}`);
        if ((u.over || 0) < 3) await this.raiseOver(u, false);
        this.addEro(u, ult.ero || 35);
        this.mark(`→ ${u.name}: 몸 안의 검은 핵이 깨어난다. ${eroName(u)} ${u.ero}%.`);
      }
      return;
    }
    if (ult.kind === 'blast') {
      if (!this.foe(u, tgt)) return this.line(`${tag}: 적에게만 쓸 수 있다. 무효.`);
      if (zdist(u, tgt) > rangeZ(ult.range ?? 5)) return this.line(`${tag}: 사거리 밖이라 무효 (횟수는 남는다).`);
      countUse();
      const before = tgt.hp;
      const dealt = await this.hitWith(u, tgt, { mult: (ult.mult ?? 1.8) * 2, label: `★ ${ult.name}`, bonus, sure: true });
      this.mark(`${tag}! ${this.nm(tgt)}에게 ${dealt} 피해 (필중).`);
      const back = Math.max(1, Math.round(Math.min(Math.floor(u.maxHp / 2), Math.round(Math.min(dealt, before) * (ult.recoil ?? 1 / 3))) * (1 - (u.eqRecoil || 0))));
      const hb = u.hp;
      u.hp = Math.max(1, u.hp - back);
      this.pop(u, `-${hb - u.hp}`, 'hurt');
      this.line(`→ 반동. ${u.name} HP -${hb - u.hp} → ${u.hp}/${u.maxHp}`);
      return;
    }
    if (ult.kind === 'feast') {
      countUse();
      this.mark(`${tag}! 식탁이 차려진다.`);
      const cook = p.char.free?.key === 'cook' ? p.char.free.value : 0;
      for (const x of this.livingPlayers().filter((y) => !this.foe(u, y))) {
        const h = Math.round((ult.heal || 40) + cook * 1.5);
        x.hp = Math.min(x.maxHp, x.hp + h);
        x.status.shield = (x.status.shield || 0) + (ult.shield || 60);
        this.pop(x, `+${h}`, 'heal');
        this.line(`→ ${x.name} HP +${h}, 보호막 ${ult.shield || 60}.`);
      }
      const boss = this.unit('boss');
      if (boss && !boss.dead) this.cutVeil(ult.veil || 2, u);
      this.b.feastRes = 2;
      this.line('→ 2라운드 동안 공명 배율 +0.25.');
      return;
    }
    if (ult.kind === 'boon') {
      countUse();
      const who = tgt.id === u.id ? '자신' : this.nm(tgt);
      if (mode === 'debuff') {
        delete tgt.status.boon;
        tgt.status.bane = 1;
        this.pop(tgt, '약화!', 'buff');
        this.mark(`${tag} · 약화! ${who}: 이번 라운드 명중 -6, 방어 -6, 주는 피해 절반, 움직일 수 없다.`);
      } else {
        delete tgt.status.bane;
        tgt.status.boon = 1;
        this.pop(tgt, '강화!', 'buff');
        this.mark(`${tag} · 강화! ${who}: 이번 라운드 판정 +6, 방어 +6, 주는 피해 2배.`);
      }
    }
  }

  // ---------- 카드 (단서·물건) ----------
  async useCard(u, id) {
    const b = this.b;
    const c = this.cards().find((x) => x.id === id);
    if (!c || b.used[id] || !this.checkFor(u.id, c.if) || !cardLit(c, b)) return this.line(`${u.name}: 지금은 그 카드를 쓸 수 없다.`);
    const boss = this.unit('boss');
    if (!boss || boss.dead) return;
    if (zdist(u, boss) > c.range) return this.line(`${u.name}: 「${c.label}」 거리가 멀다 (${c.range}칸 이내). 무효.`);
    b.used[id] = true;
    this.gauge(`card:${id}`);
    if (c.spot) this.b.cutin = { id: (this.b.cutin?.id || 0) + 1, who: u.name, charId: this.host.s.players[u.id]?.charId, name: c.spot, kind: 'spot', line: c.cut, at: Date.now() };
    this.pop(u, `✦ ${c.spot || c.label}`, 'skill');
    for (const t of [].concat(c.text || [])) this.desc(String(t).replaceAll('{me}', u.name));
    this.narrate([].concat(c.narr || c.text || []).map((t) => String(t).replaceAll('{me}', u.name)));
    const fx = c.fx || {};
    if (fx.stun) { boss.status.stun = 1; if (b.intent) b.intent = { ...b.intent, canceled: true }; this.line(`→ ${this.nm(boss)}이(가) 멈춘다. 이번 라운드 행동 취소.`); }
    if (fx.def) this.cutVeil(Math.abs(fx.def), u);
    if (fx.veil) this.cutVeil(Math.abs(fx.veil), u);
    if (fx.hit || fx.weaken) { const n = typeof fx.weaken === 'number' ? fx.weaken : 1; boss.status.weak = Math.max(boss.status.weak || 0, n); this.line(`→ ${this.nm(boss)}의 공격이 무뎌진다 (명중 -3, 피해 절반${n > 1 ? `, ${n}라운드` : ''}).`); }
    if (fx.expose) { boss.status.mark = Math.max(boss.status.mark || 0, fx.expose); this.pop(boss, '약점 노출', 'buff'); this.line(`→ ${this.nm(boss)}의 약점이 드러났다. ${fx.expose}라운드 동안 명중 +4, 피해 1.5배.`); }
    if (fx.share) for (const x of this.livingPlayers()) if (x.side === u.side) { x.status.intel = 2; }
    if (fx.share) this.line(`→ 알아낸 것을 나눈다. 다음 라운드 아군 판정 +${fx.share}.`);
    if (fx.dmgPct) { const d = this.damage(boss, Math.round(boss.maxHp * fx.dmgPct / 100), true); this.line(`→ ${this.nm(boss)}에게 ${d} 피해.`); }
    if (fx.mend) this.mend(boss, fx.mend, { by: u.name });
    for (const [gid, d] of Object.entries(fx.gauge || {})) this.gaugeAdd(gid, d);
    if (fx.healParty) for (const x of this.livingPlayers()) { const h = Math.round(fx.healParty * 4 * u.power); x.hp = Math.min(x.maxHp, x.hp + h); this.pop(x, `+${h}`, 'heal'); }
    if (fx.revealAll) { for (const o of b.units) if (o.kind === 'object') o.seen = true; this.line('→ 숨어 있던 것이 모두 드러났다.'); }
    if (fx.unmask && boss.disguised) { boss.disguised = false; this.desc(this.def.disguise?.unmask || `${boss.name}의 정체가 드러났다!`); }
    if (fx.unerase && b.erased.length) { const back = b.erased.slice(); this.restoreErased(back); this.line(`→ 되찾음: ${back.map((e) => `${e.name}의 ${e.label}`).join(', ')}`); }
    if (fx.tug && b.tug && !b.tug.awake) { b.tug.ten = Math.min(b.tug.goal, b.tug.ten + fx.tug); this.line(`→ 줄이 팽팽해진다. 팽팽함 ${b.tug.ten}/${b.tug.goal}`); }
    if (b.odds && (fx.debt || fx.oddsShow)) this.oddsFx(fx);
    if (b.duet && (fx.duet || fx.duetShow)) this.duetFx(fx);
    if (b.rec && (fx.rec || fx.recTold || fx.recTrue)) this.recFx(fx);
    if (b.pole && (fx.bell || fx.gut || fx.windStill || fx.poleShow)) this.poleFx(fx);
      if (b.relay && (fx.tale || fx.wake || fx.grudge || fx.relayShow)) this.relayFx(fx);
      if (b.names && (fx.nameHint || fx.nameBag || fx.nameTry)) this.namesFx(fx);
      if (b.rule && (fx.ruleShow || fx.ruleCalm || fx.ruleLine || fx.ruleFlip)) this.ruleFx(fx);
      if (b.bind && (fx.bindShow || fx.bindCalm || fx.bindEasy)) this.bindFx(fx);
      if (b.evac && (fx.evacShow || fx.evacCalm)) this.evacFx(fx);
    if (fx.uncouple) this.cutCar(true); // 본 게임: 맨 뒤 칸을 일부러 떼어 낸다 (그 칸의 적이 함께 떨어진다)
    if (fx.note) b.mods.push(fx.note);
  }

  // ---------- 적 행동 (피해는 미뤄 둔다) ----------
  async bossAct(lured) {
    const b = this.b;
    const boss = this.unit('boss');
    if (!boss || boss.dead) return;
    if (b.still && this.stillAct(boss)) return;
    const it = b.intent;
    if (!it || it.type === 'none' || it.canceled || b.broken > 0) {
      this.line(`${this.nm(boss)}: ${b.broken > 0 ? '장막이 무너져 움직이지 못한다.' : '행동이 취소됐다.'}`);
      return;
    }
    if (boss.status.stun) { this.line(`${this.nm(boss)}: 움직이지 못한다.`); return; }
    this.announce(boss, it.text || '공격');
    const forged = it.type !== 'charge' && this.def.forge && boss.status.forged;
    const mult = (boss.status.charged ? 2 : 1) * (forged ? (this.def.forge.mult || 1.5) : 1);
    if (forged) { this.line(`${this.nm(boss)}: 위조된 「${boss.status.forged}」이(가) 실려 있다! (피해 ${this.def.forge.mult || 1.5}배)`); delete boss.status.forged; }
    if (it.type === 'charge') { boss.status.charged = 1; this.line(`${this.nm(boss)}: ${it.text || '힘을 모은다'}`); return; }
    if (it.type === 'area') {
      delete boss.status.charged;
      const victims = this.livingPlayers().filter((x) => x.side === 'party' && (it.zone == null || x.zone === it.zone));
      this.line(`${this.nm(boss)}: ${it.text}${it.zone == null ? '' : ` (${ZONES[it.zone]}번 칸)`}`);
      if (!victims.length) this.line('→ 범위 안에 아무도 없었다. 모두 피했다!');
      for (const v of victims) await this.enemyHit(boss, v, mult, it.save || 'def', true);
      this.gauge(b.buffered === b.round ? 'boss:area:buffered' : 'boss:area');
      return;
    }
    // 단일 공격: 시선을 끈 사람이 있으면 그쪽으로
    let t = it.target ? this.unit(it.target) : null;
    const lureT = this.aggroTarget(boss, lured);
    if (lured.length && lureT) t = lureT;
    if (!t || t.dead) t = this.aggroTarget(boss);
    if (!t) return;
    if (t.status.hidden && !lured.includes(t)) {
      const alt = this.aggroTarget(boss);
      if (alt && alt !== t) { this.line(`${this.nm(boss)}: ${t.name}의 기척을 놓친다. 시선이 ${alt.name}에게로 돌아간다.`); t = alt; }
    }
    if (zdist(boss, t) > boss.range && boss.move && !boss.status.root && !boss.status.seal) {
      const z = boss.zone + (t.zone > boss.zone ? 1 : -1);
      this.line(`${this.nm(boss)}: ${ZONES[boss.zone]}번 → ${ZONES[z]}번 칸`);
      boss.zone = z;
    }
    if (zdist(boss, t) > boss.range) { this.line(`${this.nm(boss)}: 공격이 닿지 않았다.`); return; }
    this.line(`${this.nm(boss)}: ${it.text || '공격'} → ${t.name}`);
    this.gauge(b.buffered === b.round ? 'boss:attack:buffered' : 'boss:attack');
    delete boss.status.charged;
    await this.enemyHit(boss, t, mult, 'def');
  }

  async minionAct(m, lured) {
    if (this.b.still && this.isStill(m)) return;
    const t = this.aggroTarget(m, lured);
    if (!t) return;
    if (m.status.stun) { delete m.status.stun; return this.line(`${m.name}: 움직이지 못한다.`); }
    if (zdist(m, t) > m.range && m.move !== 0 && !m.status.seal && !m.status.root) {
      const z = m.zone + (t.zone > m.zone ? 1 : -1);
      this.line(`${m.name}: ${ZONES[m.zone]}번 → ${ZONES[z]}번 칸`);
      m.zone = z;
    }
    if (zdist(m, t) > m.range) return this.line(`${m.name}: 아직 닿지 않는다.`);
    await this.enemyHit(m, t, 1, 'def');
  }

  async enemyHit(e, v, mult, save, area = false) {
    const b = this.b;
    if (v.status.evade) {
      delete v.status.evade;
      this.pop(v, '회피', 'miss');
      return this.line(`→ ${v.name}: 예측대로 피했다.${this.lawFx().rewind && v.rw > 0 ? ' 피한 만큼 상처는 그대로 남는다.' : ''}`);
    }
    if (this.lawFx().rewind && v.rw != null) return this.rewindClose(v, true);
    const die = await this.roll(20);
    const hitB = e.hit - (e.status.seal ? 4 : 0) - (e.status.root ? 4 : 0) - (e.status.weak ? 3 : 0) - (e.status.bane ? 6 : 0) - (e.status.heavy ? 1 : 0);
    const total = die + hitB;
    const defense = (save === 'mdef' ? v.mdef : v.def) + this.defMod(v);
    if (die === 1 || (die !== 20 && total < defense)) {
      this.pop(v, '회피', 'miss');
      return this.line(`→ ${v.name}: ${this.nm(e)}의 공격 ${total} vs ${save === 'mdef' ? '정신 ' : ''}방어 ${defense} → 피했다`);
    }
    let raw = 0;
    for (let i = 0; i < e.dmgN; i++) raw += await this.roll(6);
    let dmg = Math.round((raw + e.dmgPlus) * ENEMY_DMG * (b.pvp ? 1 : 1.15) * mult * (e.status.weak ? 0.5 : 1) * (e.status.bane ? 0.5 : 1) * (this.lawFx().foeDmg || 1));
    // 원소 피해와 전식 저항 (화상 · 냉기)
    const elem = this.b.intent?.elem || (e.tags || []).find((t) => t === 'fire' || t === 'cold');
    if (elem === 'fire' && v.dish?.rounds > 0 && v.dish.fireRes) dmg = Math.round(dmg * 0.6);
    if (elem === 'cold' && v.dish?.rounds > 0 && v.dish.coldRes) dmg = Math.round(dmg * 0.6);
    else if (elem === 'cold' && e.kind === 'boss' && !v.dead) v.status.chill = 2;
    if (die === 20) dmg = Math.round(dmg * 1.5);
    b.pending.push({ from: e.id, to: v.id, dmg, save, area, text: `${this.nm(e)}의 공격 ${total} vs ${save === 'mdef' ? '정신 ' : ''}방어 ${defense}${die === 20 ? ' (치명)' : ''}` });
    this.line(`→ ${v.name}: ${this.nm(e)}의 공격이 들어온다 (${total} vs ${defense}). 피해 ${dmg} 예정.`);
  }

  // ---------- ④ 긴급 개입 ----------
  nextCut() {
    const b = this.b;
    while (b.cutQueue?.length) {
      const by = b.cutQueue.shift();
      const y = this.unit(by);
      const x = y && this.partnerOf(y);
      if (!y || y.dead || y.cutUsed || !x || y.status.faint === 1) continue;
      const hits = b.pending.filter((h) => h.to === x.id && !h.took);
      if (!hits.length) continue;
      b.step = 'cut';
      b.cut = { by, to: x.id, total: hits.reduce((n, h) => n + h.dmg, 0), canBarrier: y.mp >= BARRIER_MP };
      this.host.s.phase = 'battle';
      this.line(`④ 긴급 개입: ${y.name}, ${x.name}에게 ${b.cut.total} 피해가 들어온다.`);
      this.host.emit();
      return;
    }
    b.cut = null;
    return this.finishRound();
  }

  async applyCut(role, choice) {
    const b = this.b;
    const y = this.unit(role);
    const x = this.unit(b.cut.to);
    y.cutUsed = true;
    if (choice === 'take') {
      for (const h of b.pending) if (h.to === x.id && !h.took) { h.to = y.id; h.took = true; }
      this.line(`${y.name}: ${x.name}의 앞을 막아선다. 대신 맞는다!`);
      this.pop(y, '대신 맞기', 'buff');
      this.narrate(`${y.name}이(가) ${x.name}의 앞을 막아선다.`);
    } else if (choice === 'barrier' && y.mp >= BARRIER_MP) {
      y.mp -= BARRIER_MP;
      for (const h of b.pending) if (h.to === x.id) h.dmg = Math.ceil(h.dmg / 2);
      this.line(`${y.name}: ${x.name}의 앞에 결계를 친다. 들어오는 피해 절반. (MP -${BARRIER_MP})`);
      this.pop(x, '결계', 'buff');
    } else {
      this.line(`${y.name}: 외면한다.`);
    }
    b.cut = null;
    b.step = 'resolve';
    this.host.s.phase = 'battle-enemy';
    this.host.emit();
    return this.nextCut();
  }

  // ---------- ⑤ 여파·페이즈 ----------
  async finishRound() {
    const b = this.b;
    b.step = 'resolve';
    this.host.s.phase = 'battle-enemy';
    // 미뤄 둔 피해
    for (const h of b.pending || []) {
      const v = this.unit(h.to);
      if (!v || v.dead) continue;
      let dmg = h.dmg;
      if (v.status.guard) dmg = Math.ceil(dmg / 2);
      if (v.status.cover) dmg = Math.ceil(dmg * 0.7);
      if (v.status.shield) {
        const ab = Math.min(v.status.shield, dmg);
        v.status.shield -= ab;
        dmg -= ab;
        if (v.status.shield <= 0) delete v.status.shield;
        if (ab) this.line(`→ 보호막이 ${ab} 흡수.`);
      }
      // 여백의 연결: 이어진 두 사람이 피해를 나눈다
      const tie = v.status.linked && dmg > 0 ? this.livingPlayers().find((x) => x !== v && !this.foe(v, x)) : null;
      if (tie) {
        const part = Math.min(Math.floor(dmg / 3), Math.max(0, tie.hp - 1));
        if (part > 0) { dmg -= part; tie.hp -= part; this.pop(tie, `-${part}`, 'hurt'); this.line(`→ 이어진 실을 타고 ${tie.name}이(가) ${part}을(를) 나눠 받는다. HP ${tie.hp}/${tie.maxHp}`); }
      }
      const dealt = this.damage(v, dmg, false, true);
      this.line(`→ ${v.name}: ${dealt} 피해${h.took ? ' (대신 맞음)' : ''}. HP ${v.hp}/${v.maxHp}`);
      this.checkDown(v);
      if (b.erosion && h.save === 'mdef' && !v.dead) this.addEro(v, 10);
      // 원소 갑주 반격
      const e = this.unit(h.from);
      if (v.status.aura && e && !e.dead && zdist(v, e) === 0) {
        const d = this.damage(e, Math.round((v.base + (await this.roll(10))) * 0.6));
        this.line(`→ ${v.name}의 갑주가 ${this.nm(e)}에게 ${d} 반격.`);
      }
    }
    b.pending = [];
    this.host.emit();
    if (this.isOver()) return this.endNow();
    // 침식
    if (b.erosion) {
      for (const u of this.livingPlayers()) {
        this.addEro(u, b.erosion.perRound ?? 8);
        if (u.ero >= 100) {
          const r = await this.d20(u.mindB, 28);
          if (!r.ok) { u.status.panic = 2; u.ero = 70; this.mark(`${u.name}: 침식 100%. 정신 판정 ${r.total}/28 실패. 공황! 다음 라운드 주 행동 불가.`); }
          else { u.ero = 85; this.line(`${u.name}: 침식 100%. 정신 판정 ${r.total}/28 성공. 간신히 정신을 붙든다.`); }
        }
      }
    }
    // 20차: 어둠 핵 — 어둠 증폭 법칙이면 눈금이 오르고, 100이면 폭주 판정
    for (const u of this.livingPlayers().filter((x) => x.darkCore)) {
      if (this.lawFx().darkEro) this.addEro(u, this.lawFx().darkEro);
      if (u.ero >= 100) {
        const r = await this.d20(u.mindB, 26);
        if (!r.ok) { u.status.panic = 2; u.ero = 75; this.mark(`${u.name}: ${eroName(u)} 100%. 정신 판정 ${r.total}/26 실패. 흰 눈동자가 탁해진다. 다음 라운드 주 행동 불가.`); }
        else { u.ero = 85; this.line(`${u.name}: ${eroName(u)} 100%. 정신 판정 ${r.total}/26 성공. 검은 소음을 억지로 누른다.`); }
      }
    }
    // 20차: 쌍둥이 코어 — 같은 라운드에 둘 다 부수지 않으면 부서진 쪽이 다시 붙는다
    const twins = b.units.filter((o) => o.kind === 'object' && o.twin);
    if (twins.length && !b.twinDone) {
      const dead = twins.filter((o) => o.dead);
      if (dead.length === twins.length) {
        b.twinDone = true;
        this.desc(this.def.twinBreak || '두 코어가 같은 순간에 부서졌다.');
        this.narrate(this.def.twinBreak || '두 코어가 같은 순간에 부서졌다.');
        const bs = this.unit('boss');
        if (bs && !bs.dead) { bs.hp = Math.max(1, Math.floor(bs.hp * 0.45)); this.mark(`→ ${this.nm(bs)}의 몸이 반으로 갈라진다. HP ${bs.hp}/${bs.maxHp}.`); if (b.veil > 0 && b.broken <= 0) this.cutVeil(b.veil, null); }
      } else if (dead.length) {
        for (const o of dead) { o.dead = false; o.hp = Math.max(1, Math.round(o.maxHp * 0.5)); this.pop(o, '재생', 'buff'); }
        this.mark(this.def.twinRegen || `한쪽 코어만 부서졌다. 맞은편 거울에서 물결이 건너와 다시 붙는다. (${dead.map((o) => o.name).join(', ')} HP 절반으로 재생)`);
      }
    }
    // 본 게임: 물때·붉은 구역. law.fx.sink = { dry: [안전한 칸], pct(최대 체력 비율), hit: 다칠 때 글, safe: 다 피했을 때 글 }
    const sink = this.lawFx().sink;
    if (sink) {
      const wet = this.livingPlayers().filter((u) => !(sink.dry || []).includes(u.zone));
      if (wet.length && sink.hit) this.desc(sink.hit);
      for (const u of wet) {
        const d = this.damage(u, Math.max(1, Math.round(u.maxHp * (sink.pct ?? 0.08))), true, true);
        this.line(`→ ${u.name}: ${b.law.name} ${d} 피해. HP ${u.hp}/${u.maxHp}`);
        this.checkDown(u);
      }
      if (!wet.length && sink.safe) this.desc(sink.safe);
      this.gauge(wet.length ? 'sink:wet' : 'sink:dry');
      if (this.isOver()) return this.endNow();
    }
    // 본 게임: 적 편의 치유사. def.nurse = { pct(최대 체력 비율), gauge, mul, text:[…] } 라운드 끝마다 잃은 체력을 고치고, 고친 만큼 눈금이 오른다
    const N = this.def.nurse, nb = this.unit('boss');
    if (N && nb && !nb.dead) {
      const h = Math.min(nb.maxHp - nb.hp, Math.round(nb.maxHp * N.pct));
      if (h > 0) {
        const T = [].concat(N.text || []);
        if (T.length) this.desc(T[(b.round - 1) % T.length]);
        nb.hp += h;
        this.pop(nb, `+${h}`, 'heal');
        this.line(`→ ${this.nm(nb)}: ${N.note || '치료를 받는다'}. HP +${h} (${nb.hp}/${nb.maxHp})`);
        if (N.gauge) this.gaugeAdd(N.gauge, Math.round((h / nb.maxHp) * 100 * (N.mul || 1)));
      }
    }
    if (b.train) { this.trainTick(); if (this.isOver()) return this.endNow(); }
    if (b.link) { this.linkTick(); if (this.isOver()) return this.endNow(); }
    if (b.beat) { this.beatTick(); if (this.isOver()) return this.endNow(); }
    if (b.tug) { this.tugTick(); if (this.isOver()) return this.endNow(); }
    if (b.still) { this.stillTick(); if (this.isOver()) return this.endNow(); }
    if (b.odds) { this.oddsTick(); if (this.isOver()) return this.endNow(); }
    if (b.duet) { this.duetTick(); if (this.isOver()) return this.endNow(); }
    if (b.rec) { this.recTick(); if (this.isOver()) return this.endNow(); }
    if (b.pole) { this.poleTick(); if (this.isOver()) return this.endNow(); }
    if (b.relay) { this.relayTick(); if (this.isOver()) return this.endNow(); }
    if (b.names) { this.namesTick(); if (this.isOver()) return this.endNow(); }
    if (b.rule) { this.ruleTick(); if (this.isOver()) return this.endNow(); }
    if (b.bind) this.bindTick();
    if (b.evac) this.evacTick();
    this.gauge('round');
    // 본 게임: 서 있는 졸개 하나마다 (상자를 노리거나 사람을 위협한다)
    for (const m of b.units) if (m.kind === 'minion' && !m.dead) this.gauge('round:minion');
    // 본 게임: 도화선(fuse) 물건이 남아 있는 동안만 오르는 눈금, 다 떼어 내면 'round:clear'
    if (b.units.some((x) => x.kind === 'object' && x.fuse)) this.gauge(b.units.some((x) => x.kind === 'object' && x.fuse && !x.dead) ? 'round:fuse' : 'round:clear');
    this.gaugeBursts();
    if (this.isOver()) return this.endNow();
    // 마력 회복
    for (const u of this.livingPlayers()) {
      const add = (u.status.focus ? MP_FOCUS : MP_TURN) + (u.dish?.rounds > 0 ? u.dish.mpRegen || 0 : 0);
      u.mp = Math.min(u.maxMp, u.mp + add);
      if (u.dish?.rounds > 0 && u.dish.rounds < 90) { u.dish.rounds -= 1; if (u.dish.rounds === 0) this.line(`${u.name}: 「${u.dish.name}」 기운이 다 빠졌다.`); }
    }
    // 페이즈
    const boss = this.unit('boss');
    if (boss && !boss.dead) this.checkPhase(boss);
    // BREAK
    if (b.broken > 0 && !(b.still && boss?.st)) {
      b.broken -= 1;
      if (b.broken === 0) {
        if (this.def.layers && b.layers <= 0) { b.veilMax = 0; b.veil = 0; }
        else { b.veil = b.veilMax; this.mark(`${this.nm(boss)}의 장막이 다시 덮인다. 장막 ${b.veil}칸${b.layers ? ` (남은 ${b.layers}겹)` : ''}.`); }
      }
    }
    if (b.feastRes > 0) b.feastRes -= 1;
    // 상태 줄이기
    for (const u of this.living()) this.tickStatus(u);
    this.syncPlayers();
    if (this.isOver()) return this.endNow();
    // 다음 라운드
    b.round += 1;
    if (b.survive && b.round > b.survive && this.livingPlayers().length) {
      b.over = 'win';
      for (const t of [].concat(this.def.surviveText || '버텨 냈다.')) this.desc(t);
      this.narrate(this.def.surviveText || '버텨 냈다.');
      return this.endNow();
    }
    this.line(`── 라운드 ${b.round} ──`);
    // 물결(waves): 정해진 라운드가 되면 부순 물체가 되돌아오고 작은 적이 더 나온다
    for (const w of this.def.waves || []) {
      if (!w.at.includes(b.round) || this.unit('boss')?.dead) continue;
      for (const t of [].concat(w.text || [])) this.desc(t);
      if (w.text) this.narrate(w.text);
      for (const o of b.units) if (o.dead && (w.back || []).includes(o.name)) { o.dead = false; o.hp = o.maxHp; o.status = {}; this.line(`→ ${o.name}: ${w.backNote || '다시 나타났다'}.`); }
      for (const m of w.spawn || []) { const f = this.makeFoe(m, 'minion', `m${b.units.length}`); f.zone = Math.min(this.zmax(), f.zone); b.units.push(f); }
    }
    // 든든한 체질(패시브): 라운드마다 조금씩 기운을 되찾는다
    for (const u of this.players()) if (u.passive === 'hearty' && !u.dead && u.hp > 0 && u.hp < u.maxHp) { const h = Math.min(6, u.maxHp - u.hp); u.hp += h; this.line(`→ 든든한 체질: ${u.name} 체력 +${h}`); }
    if (this.def.laws?.length) {
      if (!b.lawCut) this.gauge('law:kept');
      b.lawCut = null;
      b.lawIdx = (b.lawIdx || 0) + 1;
      b.law = this.def.laws[b.lawIdx % this.def.laws.length];
      b.lawNext = this.def.laws[(b.lawIdx + 1) % this.def.laws.length];
      this.mark(`${this.def.lawWord ? `다음 ${this.def.lawWord}` : '법칙이 바뀐다'}: 「${b.law.name}」 ${b.law.text || ''}`);
      if (b.law.narr) this.desc(b.law.narr);
    }
    this.rewindStart();
    if (this.def.reveal && b.round === this.def.reveal.round) {
      let any = false;
      for (const o of b.units) if (o.kind === 'object' && !o.dead && !o.seen) { o.seen = true; any = true; }
      if (any) { this.desc(this.def.reveal.text); this.narrate(this.def.reveal.text); }
    }
    b.decl = {};
    b.res = [];
    b.step = 'declare';
    this.observe();
    this.host.s.phase = 'battle';
    this.host.emit();
  }

  addEro(u, n) {
    if (n > 0 && u.dish?.rounds > 0 && u.dish.eroHalf) n = Math.ceil(n / 2);
    const before = u.ero || 0;
    u.ero = Math.max(0, Math.min(100, before + n));
    // 제0의 잔향: 침식 50% 이상이면 코어 폭주 경고 (한 번)
    if (u.passive === 'zeroEcho' && before < 50 && u.ero >= 50 && !u.zeroWarned) {
      u.zeroWarned = true;
      this.mark(`${u.name}: 가슴 안쪽에서 찬 쇳소리가 난다. 코어 폭주 경고 (침식 ${u.ero}%). 「긴급 급식」이나 요리로 진정시킬 수 있다.`);
    }
  }

  checkPhase(boss) {
    const b = this.b;
    if (!b.spotSaid && this.cards().some((c) => c.spot && cardLit(c, b))) {
      b.spotSaid = true;
      this.mark('✹ 상대가 흔들린다. 두 사람에게 결정적인 순간이 한 번씩 열렸다');
    }
    (this.def.phases || []).forEach((ph, i) => {
      if (b.phaseDone[i] || boss.hp / boss.maxHp > ph.at) return;
      b.phaseDone[i] = true;
      b.phaseHold = null;
      this.mark(`페이즈 전환! ${this.nm(boss)}의 모습이 바뀐다.`);
      for (const t of [].concat(ph.text || [])) this.desc(t);
      if (ph.text) this.narrate(ph.text);
      if (ph.pattern) { b.pattern = ph.pattern; b.patternIdx = 0; }
      for (const m of ph.spawn || []) {
        if (m.unless && this.checkFor('host', m.unless)) { if (m.goneNote) this.line(m.goneNote); continue; }
        b.units.push(this.makeFoe(m, 'minion', `m${b.units.length}`));
      }
      if (ph.erosion) { b.erosion = ph.erosion; this.mark('정신을 갉는 기운이 번진다. 이제부터 라운드마다 침식이 쌓인다.'); }
      if (ph.hit) boss.hit += ph.hit;
      if (ph.def) boss.dc += ph.def;
      if (ph.range) boss.range = rangeZ(ph.range);
      if (ph.veil != null) { b.veilMax = ph.veil; b.veil = ph.veil; }
      else if (b.broken <= 0 && b.veilMax > 0) { b.veil = b.veilMax; this.line(`→ 장막이 다시 ${b.veil}칸으로.`); }
    });
  }

  tickStatus(u) {
    const st = u.status;
    for (const k of ['guard', 'mark', 'root', 'seal', 'taunt', 'aura', 'boon', 'bane', 'feast', 'divine', 'sick', 'cover', 'focus', 'weak', 'cramp', 'faint', 'panic', 'stun', 'sear', 'heavy', 'chill', 'intel', 'steady', 'tuned', 'cap', 'night', 'hidden', 'peeled', 'noted', 'drowsy', 'unlucky', 'linked']) {
      if (st[k]) { st[k] -= 1; if (st[k] <= 0) delete st[k]; }
    }
  }

  isOver() {
    const b = this.b;
    if (b.over) return true;
    if (b.pvp) {
      const down = this.players().find((x) => x.dead);
      if (!down) return false;
      const win = this.players().find((x) => !x.dead);
      b.over = 'pvp';
      b.winner = win?.id || null;
      this.narrate(`${down.name}이(가) 쓰러졌다. 대련 끝.`);
      return true;
    }
    // 22차: 게이지가 다 차면 쓰러뜨리지 않고 끝난다 (설득 등)
    for (const gw of this.def.gaugeWin || []) {
      const v = this.gaugeOf(gw.id);
      if (v == null || v < gw.min) continue;
      b.over = 'win';
      for (const m of this.living('enemy')) m.dead = true;
      const t = [].concat(gw.text || this.def.winText || '전투가 끝났다.');
      for (const x of t) this.desc(x);
      this.narrate(t);
      if (gw.flag) this.host.s.flags[gw.flag] = true;
      return true;
    }
    const boss = this.unit('boss');
    if (boss?.dead) {
      b.over = 'win';
      for (const m of this.living('enemy')) m.dead = true;
      this.desc(this.def.winText || `${boss.name} 토벌 완료.`);
      this.narrate(this.def.winText || `${boss.name} 토벌 완료.`);
      return true;
    }
    if (!this.living('party').length) { b.over = 'lose'; return true; }
    return false;
  }

  endNow() {
    const b = this.b;
    if (!b.over) this.isOver();
    // 20차: 게이지 결과를 이야기 플래그·변수로
    for (const g of b.gauges || []) for (const r of ['host', 'guest']) { const p = this.host.s.players[r]; if (p) { p.vars = p.vars || {}; p.vars[`g_${g.id}`] = g.v; } }
    for (const f of this.def.gaugeFlags || []) {
      const v = this.gaugeOf(f.id);
      if (v == null || (f.win && b.over !== 'win')) continue; // win: 이겼을 때만
      // over: 다른 눈금보다 by만큼 넘게 앞설 때 / near: 다른 눈금과 by 안쪽으로 비슷할 때
      const w = f.over || f.near ? this.gaugeOf(f.over || f.near) : null;
      if (f.over && (w == null || v - w <= (f.by ?? 0))) continue;
      if (f.near && (w == null || Math.abs(v - w) > (f.by ?? 0))) continue;
      if ((f.min == null || v >= f.min) && (f.max == null || v <= f.max)) this.host.s.flags[f.flag] = true;
    }
    b.step = 'over';
    this.syncPlayers();
    this.host.battleOver(b.over === 'pvp' ? 'pvp' : b.over);
  }

  // 전투 눈금 → 바깥 체력·마력 눈금
  syncPlayers() {
    for (const u of this.players()) {
      const p = this.host.s.players[u.id];
      if (!p) continue;
      if (u.down) p.hp = 1;
      else if (u.dead) p.hp = 0;
      else p.hp = Math.max(1, Math.min(p.maxHp, Math.round(u.hp)));
      if (p.maxMp) p.mp = Math.max(0, Math.min(p.maxMp, Math.round(u.mp)));
      if (u.after) p.vars.overAfter = true;
    }
  }
}
installTug(Battle);
installStill(Battle);
installOdds(Battle);
installDuet(Battle);
installRec(Battle);
installPole(Battle);
installRelay(Battle);
installNames(Battle);
installRule(Battle);
installBind(Battle);
installEvac(Battle);
