// 전투 (제미나이 제작 패키지 01 「3전선 · 동시 공명 · 과부하 브레이크」)
// 전장은 숫자 1~5번 칸 (유림 결정 12-19). 문서의 3전선은 칸을 묶어 쓴다:
//   근접 전선 = 1·2번 칸, 중거리 전선 = 3번 칸, 원거리 전선 = 4·5번 칸
// 라운드: ① 비대칭 예고 (두 사람 중 한 명의 예고는 위조) → ② 이동 + 행동 1개 동시 확정
//        → ③ 실행 (민첩 높은 순, 동률이면 한도연 먼저) · 공명 연쇄 · 과부하 브레이크 → ④ 보스 반격 · 침식/페이즈 정산
import { koFix } from './ko.js';

export const ZONES = ['1', '2', '3', '4', '5'];
export const ZMAX = ZONES.length - 1;
export const LANES = ['near', 'mid', 'far'];
export const LANE_NAME = { near: '근접 전선 (1·2번)', mid: '중거리 전선 (3번)', far: '원거리 전선 (4·5번)' };
export const LANE_SHORT = { near: '근접', mid: '중거리', far: '원거리' };
export const laneOf = (z) => (z <= 1 ? 'near' : z === 2 ? 'mid' : 'far');
export const laneZones = (l) => (l === 'near' ? [0, 1] : l === 'mid' ? [2] : [3, 4]);
const LANE_EDGE = { near: 0, mid: 2, far: 4 };

// 과부하 0~5단계 (01 표 그대로)
export const OVER = [
  { name: '안정', power: 1, drain: 0, sign: '이상 없음' },
  { name: '미열', power: 1.05, drain: 0, sign: '손끝 떨림, 목 뒤 열감' },
  { name: '가속', power: 1.15, drain: 4, chainVeil: 1, sign: '가벼운 이명, 맥박 가속' },
  { name: '임계', power: 1.3, drain: 9, pierce: 0.2, check: -2, sign: '코피·안구 충혈, 시야 가장자리 백화/암전' },
  { name: '붕괴 직전', power: 1.45, drain: 16, overcharge: true, sign: '손 떨림으로 호흡 곤란, 청력 저하, 출혈' },
  { name: '과부하 폭주', power: 1.45, drain: 0, sign: '쓰러짐/경련 (치유·진정제 없으면 사망 위험!)' },
];
export const VEIL_MUL = 0.35; // 장막이 1칸 이상 남으면 HP 피해 ×0.35
export const BREAK_MUL = 1.55; // 브레이크(무방비) ×1.55
export const CHAIN_PER_MARK = 0.18; // 표식 1개당 +18%
export const CHAIN_VEIL_CAP = 2; // 공명 장막 추가 감소는 라운드당 2회까지
export const GAUGE_CHAIN = 25;
export const FREE_DC = 22; // 자유 행동: 어려움
export const FORE_DC = 22; // 위조 예고 간파
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

export function kitOf(char) { return char?.kit || []; }
export function mainStatOf(char) { return Number(char?.stats?.[char?.combat?.main || 'mind']) || 0; }
const statOf = (char, k) => Number(char?.stats?.[k] ?? (char?.free?.key === k ? char.free.value : 0)) || 0;

// 스킬의 사거리 문구 (화면용)
export function rangeText(sk, char) {
  if (!sk) return '';
  if (sk.target === 'all') return '사거리: 전 전선 전체';
  if (sk.target === 'lane') return '사거리: 고른 전선 하나 (적 + 받치는 물체)';
  if (sk.target === 'ally') return '사거리: 아군 1명 (거리 무관)';
  if (sk.target === 'self' || sk.guard) return '사거리: 자신';
  if (sk.target === 'none') return '사거리: 전장 전체 (예고)';
  if (char?.id === 'doyeon') return '사거리: 보스 어디서나 · 물체는 근접 전선에서만 피해 (중·원거리에선 표식만)';
  return '사거리: 보스 어디서나 · 물체는 같은 전선이나 바로 옆 전선';
}

export class Battle {
  constructor(host) { this.host = host; }
  get b() { return this.host.s.battle; }
  roll(n) { return this.host.roll(n); }

  // ---------- 기록 ----------
  line(t) {
    if (typeof t === 'string') t = koFix(t);
    else if (t && typeof t.t === 'string' && !t.k) t = { ...t, t: koFix(t.t) };
    this.b.lines.push(t);
    if (this.b.lines.length > 600) this.b.lines.shift();
  }
  mark(t) { this.line(`§${t}`); }
  desc(t) { const x = String(t ?? ''); if (x) this.line(x.startsWith('¶') ? x : `¶${x}`); }
  lineTo(role, t) { this.line({ k: 'priv', to: role, t: koFix(t) }); }
  pop(u, text, kind = 'dmg', to = null) {
    const b = this.b;
    if (!b || !u) return;
    b.fxN = (b.fxN || 0) + 1;
    b.fx = (b.fx || []).concat({ id: b.fxN, unit: u.id, text: String(text), kind, to }).slice(-30);
  }
  narrate(text, who = '', side = 'narr') {
    const b = this.b;
    const t = [].concat(text).filter(Boolean).map((x) => String(x).replace(/^[→¶§]\s*/, '')).join(' ');
    if (!t) return;
    b.fxN = (b.fxN || 0) + 1;
    b.feed = { id: b.fxN, who, side, kind: 'narr', text: koFix(t) };
  }

  // ---------- 조회 ----------
  unit(id) { return this.b.units.find((u) => u.id === id); }
  players() { return this.b.units.filter((x) => x.kind === 'player'); }
  able() { return this.players().filter((x) => !x.dead && !x.down); } // 움직일 수 있는 사람
  standing() { return this.players().filter((x) => !x.dead); } // 쓰러졌어도(빈사) 아직 살아 있는 사람
  foes() { return this.b.units.filter((x) => x.side === 'enemy' && !x.dead); }
  boss() { return this.b.units.find((x) => x.kind === 'boss'); }
  actor() { return this.foes().find((x) => x.kind === 'boss') || this.foes().find((x) => x.kind === 'minion') || null; }
  partnerOf(u) { return this.players().find((x) => x.id !== u.id && !x.dead) || null; }
  pl(u) { return this.host.s.players[u.id]; }
  skill(u, id) { return kitOf(this.pl(u).char).find((k) => k.id === id) || null; }
  lethal() { return !this.b.nonLethal && !this.host.s.test; }

  async d20(bonus, dc) {
    const die = await this.roll(20);
    const total = die + bonus;
    return { die, total, ok: die === 20 || (die !== 1 && total >= dc), crit: die === 20 || total >= dc + 8 };
  }

  // ---------- 시작 ----------
  resume(def, { check, checkFor }) { this.check = check; this.checkFor = checkFor; this.def = def; }
  resumeRun() {
    const b = this.b;
    if (!b || b.over) return;
    if (b.step === 'resolve') { b.step = 'declare'; b.decl = {}; }
    this.host.s.phase = 'battle';
    this.host.emit();
  }

  async setup(def, { check, checkFor }) {
    this.check = check;
    this.checkFor = checkFor;
    this.def = def;
    const s = this.host.s;
    const units = [];
    for (const r of ['host', 'guest']) {
      const p = s.players[r];
      if (p.dead || p.hp <= 0) continue;
      units.push(this.makePlayer(r));
    }
    // 적: 보스 하나 또는 잡몹 여럿 + 받치는 물체
    const mods = (def.mods || []).filter((m) => check(m.if));
    const notes = mods.map((m) => m.note).filter(Boolean);
    const sum = (k) => mods.reduce((a, m) => a + (m[k] || 0), 0);
    const atkMul = 1 + sum('atkPct') / 100;
    if (def.hp) {
      const veil = Math.max(0, (def.veil ?? 5) + sum('startVeil'));
      const hp = Math.round(def.hp * (1 + sum('hpPct') / 100));
      units.push({ id: 'boss', side: 'enemy', kind: 'boss', name: def.short || def.name, hp, maxHp: hp, veil, veilMax: def.veil ?? 5, marks: 0, broken: 0, agi: def.agi || 0, atkMul, dead: false });
    }
    (def.minions || []).forEach((m, i) => {
      if (m.unless && check(m.unless)) { if (m.goneNote) notes.push(m.goneNote); return; }
      units.push({ id: `m${i}`, side: 'enemy', kind: 'minion', name: m.name, hp: m.hp, maxHp: m.hp, veil: m.veil || 0, veilMax: m.veil || 0, marks: 0, broken: 0, agi: m.agi || 0, atkMul, lane: m.lane || null, zone: m.lane ? LANE_EDGE[m.lane] : null, dead: false });
    });
    (def.objects || []).forEach((o) => {
      units.push({ id: `o:${o.id}`, side: 'enemy', kind: 'object', name: o.name, hp: o.hp, maxHp: o.hp, lane: o.lane, zone: LANE_EDGE[o.lane], marks: 0, dead: false, core: Boolean(o.core) });
    });
    s.battle = {
      name: def.name, short: def.short || def.name, round: 1, units, lines: [], mods: notes,
      step: 'declare', decl: {}, gauge: Math.min(100, sum('gauge')), od: false,
      intent: null, fore: {}, fakeFor: null, shared: {}, charging: null, patIdx: 0,
      blocks: {}, cont: {}, phase: 1, chainVeil: 0, dmgCut: 1, noEro: false,
      warnLeft: sum('warn'), foreBonus: sum('foreBonus'), objDmg: sum('objDmg'),
      p2Hp: sum('p2Hp'), p2Veil: sum('p2Veil'), stopEro: {},
      nonLethal: Boolean(def.nonLethal), bgm: def.bgm || 'bgm_04_battle_normal', art: def.art || null,
      assist: {}, ink: {}, fx: [], fxN: 0, feed: null, over: null,
    };
    for (const t of [].concat(def.intro || [])) this.desc(t);
    this.narrate(def.intro || `${def.name}이(가) 앞을 막아선다.`);
    const bs = this.boss();
    if (bs) this.mark(`${bs.name} · HP ${bs.hp} · 장막 ${bs.veil}칸. 장막이 남아 있으면 HP 피해 ×0.35, 장막을 0으로 만들면 BREAK (강공격 취소 + 무방비 ×1.55 + 두 사람 MP +15).`);
    for (const n of notes) this.mark(`단서: ${n}`);
    if (s.battle.gauge) this.line(`공명 게이지 ${s.battle.gauge}%에서 시작.`);
    this.line('── 라운드 1 ──');
    await this.forecast();
    s.phase = 'battle';
    this.host.emit();
  }

  makePlayer(r) {
    const p = this.host.s.players[r];
    const c = p.char;
    return {
      id: r, side: 'party', kind: 'player', name: c.name, charId: c.id,
      zone: c.id === 'siheon' ? 1 : 3,
      hp: Math.max(1, p.hp), maxHp: p.maxHp, mp: p.mp, maxMp: p.maxMp,
      over: p.vars.over || 0, ero: p.vars.ero || 0, wpn: p.vars.wpn || 0,
      agi: statOf(c, 'agi'), main: mainStatOf(c),
      ultUsed: 0, freeOc: 0, guard: false, evade: false, shield: 0, stun: 0, down: 0, dead: false,
    };
  }

  // ---------- ① 비대칭 예고 ----------
  patterns() {
    const b = this.b;
    const base = this.def.pattern || [];
    return b.phase >= 2 ? base.concat(this.def.phase2?.addPattern || []) : base;
  }

  laneTargets(kind) {
    const lanes = [...new Set(this.able().map((u) => laneOf(u.zone)))];
    const pickOne = () => (lanes.length ? lanes[(this.b.round + this.b.patIdx) % lanes.length] : 'near');
    if (kind === 'single') return [pickOne()];
    if (kind === 'lanes2') {
      const out = lanes.slice(0, 2);
      for (const l of LANES) if (out.length < 2 && !out.includes(l)) out.push(l);
      return out;
    }
    if (kind === 'lanesNF') return ['near', 'far'];
    if (kind === 'all' || kind === 'release') return [...LANES];
    return [];
  }

  forecast() {
    const b = this.b;
    b.fore = {};
    b.shared = {};
    b.fakeFor = null;
    b.chainVeil = 0;
    b.dmgCut = 1;
    b.noEro = false;
    const actor = this.actor();
    let it = null;
    if (!actor) it = null;
    else if (actor.broken > 0) it = { kind: 'none', name: '무방비', tell: '장막이 무너졌다. 아무것도 하지 못한다.', lanes: [] };
    else if (b.charging) {
      const c = b.charging;
      it = { ...c, kind: 'release', lanes: [...LANES], tell: `${c.tell} — 모아 둔 힘이 터진다! 전 전선.` };
    } else {
      const pats = this.patterns();
      const pat = pats[b.patIdx % pats.length];
      b.patIdx += 1;
      if (pat.kind === 'charge') it = { ...pat, kind: 'gather', lanes: [], tell: `${pat.tell} (힘을 모은다 · 다음 라운드 전 전선)` };
      else it = { ...pat, lanes: this.laneTargets(pat.kind) };
    }
    b.intent = it;
    const alive = this.able();
    for (const u of this.standing()) b.fore[u.id] = it ? { tell: it.tell, lanes: it.lanes, name: it.name, fake: false } : null;
    // 매 라운드 두 사람 중 한 명의 예고는 위조 (둘 다 서 있을 때만)
    if (it && it.kind !== 'none' && alive.length === 2) {
      const fakeU = alive[(b.round + b.patIdx) % 2];
      b.fakeFor = fakeU.id;
      const pats = this.patterns().filter((x) => x.id !== it.id && x.kind !== 'charge');
      const other = pats.length ? pats[b.round % pats.length] : it;
      const shift = { near: 'far', mid: 'near', far: 'mid' };
      let lanes = it.lanes.length ? it.lanes.map((l) => shift[l]) : [laneOf(this.partnerOf(fakeU)?.zone ?? 0)];
      if (it.kind === 'release') lanes = [laneOf(fakeU.zone) === 'near' ? 'far' : 'near'];
      lanes = [...new Set(lanes)];
      b.fore[fakeU.id] = { tell: other.tell, lanes, name: other.name, fake: true };
    }
    this.host.emit();
    return this.spotFake();
  }

  // 위조 예고 간파: 위조를 받은 사람이 d20 + 감각/2 (+나침반 3) vs 22. 민지후의 경고가 남아 있으면 자동
  async spotFake() {
    const b = this.b;
    if (!b.fakeFor) return;
    const u = this.unit(b.fakeFor);
    const f = b.fore[u.id];
    if (b.warnLeft > 0) {
      b.warnLeft -= 1;
      f.warned = 'auto';
      this.lineTo(u.id, '민지후의 경고가 떠오른다: 이 예고는 어딘가 어긋나 있다. (위조 경고)');
      return;
    }
    const sense = statOf(this.pl(u).char, 'sense');
    const r = await this.d20(Math.floor(sense / 2) + b.foreBonus + (OVER[u.over]?.check || 0), FORE_DC);
    if (r.ok) { f.warned = true; this.lineTo(u.id, `예고 간파 판정 ${r.total}/${FORE_DC} 성공: 이 예고는 어딘가 어긋나 보인다. (위조 의심)`); }
  }

  // ---------- ② 동시 확정 ----------
  async playerAct(role, a) {
    const b = this.b;
    if (!b || b.over) return;
    const u = this.unit(role);
    if (!u || u.dead) return;
    if (a.type === 'b-share' && b.step === 'declare') {
      if (b.shared[role] || !b.fore[role]) return;
      b.shared[role] = true;
      const f = b.fore[role];
      this.line(`[${u.name} 화면의 예고] ${f.tell} · 위험: ${f.lanes.length ? f.lanes.map((l) => LANE_NAME[l]).join(', ') : '없음'}${f.warned ? ' · (위조 의심)' : ''}${f.fixed ? ' · (교정됨)' : ''}`);
      return this.host.emit();
    }
    if (a.type === 'b-decl' && b.step === 'declare') {
      if (u.down || u.stun) return;
      const d = this.cleanDecl(u, a.decl || {});
      if (!d) return;
      b.decl[role] = d;
      // 오탈자 색출: 확정하는 순간 위조 예고가 양쪽 화면에서 지워진다 (그래서 그 뒤로는 고칠 수 없다)
      if (d.kind === 'skill' && this.skill(u, d.id)?.typo && b.fakeFor) {
        this.fixFake(`${u.name}의 「오탈자 색출」`);
        d.locked = true;
      }
      this.host.emit();
      return this.tryResolve();
    }
    if (a.type === 'b-undo' && b.step === 'declare') {
      if (b.decl[role]?.locked) return;
      delete b.decl[role];
      return this.host.emit();
    }
  }

  fixFake(by) {
    const b = this.b;
    if (!b.fakeFor) return;
    const it = b.intent;
    b.fore[b.fakeFor] = { tell: it.tell, lanes: it.lanes, name: it.name, fake: false, fixed: true };
    this.mark(`${by}: 위조 예고가 두 사람의 화면에서 지워졌다. 진짜 예고 · ${it.tell}`);
    b.fakeFor = null;
  }

  async tryResolve() {
    const b = this.b;
    const need = this.able().filter((x) => !x.stun).map((x) => x.id);
    if (!need.every((id) => b.decl[id])) return;
    this.host.busy = true;
    try { await this.resolveRound(); } catch (err) { console.error(err); this.line('전투 처리 중 오류가 났다. 다음 라운드로 넘어간다.'); await this.endRound(); } finally { this.host.busy = false; }
  }

  cleanDecl(u, d) {
    const kind = ['skill', 'item', 'free', 'wait'].includes(d.kind) ? d.kind : 'wait';
    const out = { kind, id: d.id || null, target: d.target || null, lane: LANES.includes(d.lane) ? d.lane : null, move: Math.max(-2, Math.min(2, Number(d.move) || 0)), od: Boolean(d.od) && this.b.gauge >= 100 };
    if (kind === 'skill') {
      const sk = this.skill(u, d.id);
      if (!sk) return null;
      if (!this.canUse(u, sk).ok) return null;
      if (Math.abs(out.move) > (sk.guard ? 2 : 1)) out.move = Math.sign(out.move) * (sk.guard ? 2 : 1);
    } else if (Math.abs(out.move) > 1) out.move = Math.sign(out.move);
    if (kind === 'free') { out.text = String(d.text || '').slice(0, 160); out.stat = d.stat || 'mind'; out.effect = ['dmg', 'veil', 'evade'].includes(d.effect) ? d.effect : 'dmg'; }
    if (kind === 'item') { const p = this.pl(u); if (!((p.pouch?.[out.id] || 0) + (p.items?.[out.id] || 0) > 0)) return null; }
    return out;
  }

  // 스킬을 쓸 수 있는지 (MP·필살기 횟수·오버차지 조건)
  canUse(u, sk) {
    if (sk.ult) {
      if (u.ultUsed === 0) return { ok: u.mp >= sk.mp, why: u.mp >= sk.mp ? '' : 'MP 부족' };
      if (u.ultUsed >= 3) return { ok: false, why: '오버차지까지 다 썼다' };
      if (u.over < 4) return { ok: false, why: '오버차지는 과부하 4단계(붕괴 직전)에서만' };
      const free = u.freeOc > 0;
      return { ok: free || u.mp >= sk.mp, why: free ? '' : u.mp >= sk.mp ? '' : 'MP 부족', overcharge: true, free };
    }
    return { ok: u.mp >= (sk.mp || 0), why: u.mp >= (sk.mp || 0) ? '' : 'MP 부족' };
  }

  // ---------- ③ 실행 ----------
  async resolveRound() {
    const b = this.b;
    b.step = 'resolve';
    this.host.s.phase = 'battle-enemy';
    const order = this.able().slice().sort((x, y) => y.agi - x.agi || (x.charId === 'doyeon' ? -1 : y.charId === 'doyeon' ? 1 : 0));
    for (const u of order) { u.guard = false; u.evade = false; }
    // 합동 오버드라이브
    if (b.gauge >= 100 && order.some((u) => b.decl[u.id]?.od)) {
      b.od = true;
      b.gauge = 0;
      this.mark('합동 오버드라이브! 두 사람의 스킬이 한꺼번에 터진다. 장막 2칸 선제 파쇄 · 백시헌 스킬 피해 ×1.6 · 과부하 상승 -1.');
      this.narrate('합동 오버드라이브!', '', 'party');
      const t = this.actor();
      if (t) await this.cutVeil(t, 2, '오버드라이브');
    }
    this.host.emit();
    await sleep(350);
    for (const u of order) {
      if (u.dead || u.down) continue;
      if (u.stun) { this.line(`${u.name}: 과부하 폭주로 움직이지 못한다.`); continue; }
      const d = b.decl[u.id] || { kind: 'wait', move: 0 };
      this.doMove(u, d.move);
      await this.doAction(u, d);
      this.host.emit();
      if (this.checkOver()) return this.endNow();
      await sleep(300);
    }
    await this.enemyTurn();
    if (this.checkOver()) return this.endNow();
    await this.endRound();
  }

  doMove(u, dir) {
    if (!dir) return;
    const b = this.b;
    const to = Math.max(0, Math.min(ZMAX, u.zone + dir));
    if (to === u.zone) return;
    const from = laneOf(u.zone);
    const dest = laneOf(to);
    if (from !== dest && (b.blocks[from] > 0 || b.blocks[dest] > 0)) {
      this.line(`${u.name}: ${LANE_SHORT[b.blocks[from] > 0 ? from : dest]} 전선이 봉쇄돼 움직이지 못했다.`);
      return;
    }
    u.zone = to;
    this.line(`${u.name}: ${ZONES[to]}번 칸으로 이동 (${LANE_SHORT[dest]}).`);
  }

  overCost(u, n) {
    if (n > 0 && this.b.od) n = Math.max(0, n - 1);
    return n;
  }

  async raiseOver(u, n) {
    if (!n) return;
    const before = u.over;
    u.over = Math.max(0, Math.min(5, u.over + n));
    if (u.over === before) return;
    this.line(`${u.name}: 과부하 ${before} → ${u.over}단계 (${OVER[u.over].name}${u.over >= 2 ? ` · ${OVER[u.over].sign}` : ''})`);
    if (u.over === 5 && before < 5) {
      u.stun = 2; // 이번 라운드 끝 → 다음 라운드 행동 불능 → 그 라운드 끝에 과부하가 그대로면 빈사
      const lost = Math.ceil(u.maxHp * 0.25);
      u.hp = Math.max(1, u.hp - lost);
      this.mark(`${u.name}: 과부하 폭주! 다음 라운드 행동 불능, HP -${lost}. 그 라운드가 끝날 때까지 과부하가 내려가지 않으면 쓰러진다 (회로 교정·진정제).`);
      this.pop(u, '폭주!', 'bad');
    }
  }

  async doAction(u, d) {
    const p = this.pl(u);
    if (d.kind === 'wait') { this.line(`${u.name}: 대기.`); return; }
    if (d.kind === 'item') return this.useItem(u, d.id);
    if (d.kind === 'free') return this.freeAction(u, d);
    const sk = this.skill(u, d.id);
    if (!sk) return;
    const can = this.canUse(u, sk);
    if (!can.ok) { this.line(`${u.name}: 「${sk.name}」 — ${can.why}. 아무것도 하지 못했다.`); return; }
    // 비용
    if (sk.ult && can.overcharge && can.free) { u.freeOc -= 1; this.line(`비상 인가증: 오버차지 MP 소모 0.`); } else u.mp -= sk.mp || 0;
    if (sk.ult) u.ultUsed += 1;
    this.narrate(`「${sk.name}」${sk.ult && can.overcharge ? ' (오버차지)' : ''}`, u.name, 'party');
    this.mark(`${u.name}: 「${sk.name}」${sk.ult && can.overcharge ? ' · 오버차지' : ''}`);
    this.pop(u, sk.name, 'skill');
    if (sk.ult) this.b.cutin = { id: (this.b.cutin?.id || 0) + 1, who: u.name, charId: u.charId, name: sk.name, kind: 'blast', at: this.b.round };
    const overBefore = u.over;
    if (sk.guard) {
      u.guard = true;
      if (sk.assist) { const q = this.partnerOf(u); if (q) { this.b.nextAssist = this.b.nextAssist || {}; this.b.nextAssist[q.id] = sk.assist; this.line(`→ 다음 라운드 ${q.name}의 판정 +${sk.assist}.`); } }
      this.line(`→ 이번 라운드 받는 피해 50% 감소.`);
    }
    if (sk.mpGain) u.mp = Math.min(u.maxMp, u.mp + sk.mpGain);
    const foe = d.target ? this.unit(d.target) : null;
    const isDoyeon = u.charId === 'doyeon';
    const farInk = isDoyeon && laneOf(u.zone) !== 'near';
    // 피해
    if (sk.mult) {
      if (sk.target === 'all') {
        for (const t of this.foes()) await this.hit(u, t, sk, { ult: Boolean(sk.ult), overBefore });
      } else if (sk.target === 'lane') {
        const lane = d.lane || laneOf(u.zone);
        const act = this.actor();
        if (act) await this.hit(u, act, sk, { overBefore });
        for (const o of this.foes().filter((x) => x.kind === 'object' && x.lane === lane)) await this.hit(u, o, sk, { overBefore, objVeil: sk.objVeil });
      } else if (foe && !foe.dead && foe.side === 'enemy') {
        if (foe.kind === 'object' && !this.canHitObject(u, foe)) {
          if (isDoyeon) this.line(`→ ${foe.name}: 중·원거리에서는 직접 피해를 줄 수 없다. 표식만 남긴다.`);
          else this.line(`→ ${foe.name}: 너무 멀다 (같은 전선이나 바로 옆 전선까지).`);
        } else await this.hit(u, foe, sk, { overBefore });
      }
    }
    // 장막 해체 (한도연)
    if (sk.redact) {
      const t = foe && foe.veil != null && !foe.dead ? foe : this.actor();
      if (t && t.veil > 0) await this.cutVeil(t, this.ink(u, sk.redact, farInk), `「${sk.name}」`);
    }
    // 교정 표식
    if (sk.mark && foe && !foe.dead) this.addMarks(u, foe, this.ink(u, sk.mark, farInk));
    if (sk.gauge) this.addGauge(sk.gauge);
    // 오염 제거
    if (sk.cleanse) { const l = laneOf(u.zone); if (this.b.cont[l] > 0) { this.b.cont[l] -= 1; this.line(`→ ${LANE_SHORT[l]} 전선 오염 1개 제거.`); } }
    if (sk.cleanseAll) {
      this.b.cont = {};
      if (this.b.fakeFor) this.fixFake(`「${sk.name}」`);
      this.line('→ 모든 전선의 오염·허상 태그를 지웠다.');
    }
    // 경계 절단: 봉쇄된 전선이 있으면 강제 개방, 없으면 이번 보스 강공격 -40%
    if (sk.border) {
      const blocked = LANES.filter((l) => this.b.blocks[l] > 0);
      if (blocked.length) { for (const l of blocked) this.b.blocks[l] = 0; this.line(`→ 봉쇄된 전선(${blocked.map((l) => LANE_SHORT[l]).join(', ')})을 강제로 열었다.`); }
      else { this.b.dmgCut = 0.6; this.line('→ 보스의 다음 강공격 위력 -40%.'); }
    }
    // 아군 지원
    if (sk.heal || sk.overDown || sk.mpGive) {
      const ally = sk.target === 'ally' ? (foe && foe.kind === 'player' ? foe : u) : (d.target ? this.unit(d.target) : null) || u;
      if (ally && ally.kind === 'player' && !ally.dead) {
        if (sk.heal) {
          const was = ally.down;
          ally.hp = Math.min(ally.maxHp, ally.hp + sk.heal);
          if (was) { ally.down = 0; this.mark(`${ally.name}이(가) 빈사에서 깨어났다!`); }
          this.pop(ally, `+${sk.heal}`, 'heal');
        }
        if (sk.overDown) ally.over = Math.max(0, ally.over - sk.overDown);
        if (sk.mpGive) ally.mp = Math.min(ally.maxMp, ally.mp + sk.mpGive);
        this.line(`→ ${ally.name}: ${[sk.heal ? `HP +${sk.heal}` : '', sk.overDown ? `과부하 -${sk.overDown} (지금 ${ally.over})` : '', sk.mpGive ? `MP +${sk.mpGive}` : ''].filter(Boolean).join(', ')}.`);
      }
    }
    // 과부하
    let oc = sk.over || 0;
    if (sk.guard) oc = -1;
    if (oc > 0) await this.raiseOver(u, this.overCost(u, oc));
    else if (oc < 0) { const bf = u.over; u.over = Math.max(0, u.over + oc); if (u.over !== bf) this.line(`${u.name}: 과부하 ${bf} → ${u.over}단계 (호흡 정리).`); }
  }

  ink(u, n, far) {
    if (!far) return n;
    const b = this.b;
    b.ink[u.id] = (b.ink[u.id] || 0) + n * 0.2;
    let extra = 0;
    while (b.ink[u.id] >= 1) { b.ink[u.id] -= 1; extra += 1; }
    if (extra) this.line(`→ 중·원거리 교정 효율 +20%: 1 더.`);
    return n + extra;
  }

  canHitObject(u, o) {
    const ul = LANES.indexOf(laneOf(u.zone));
    const ol = LANES.indexOf(o.lane);
    if (u.charId === 'doyeon') return ul === 0 && ol === 0 ? true : laneOf(u.zone) === 'near';
    return Math.abs(ul - ol) <= 1;
  }

  addMarks(u, t, n) {
    t.marks = Math.min(3, (t.marks || 0) + n);
    this.line(`→ ${t.name}에 교정 표식 ${n}개 (지금 ${t.marks}/3).`);
    this.pop(t, `표식 ${t.marks}`, 'buff');
  }

  addGauge(n) {
    const b = this.b;
    const before = b.gauge;
    b.gauge = Math.min(100, b.gauge + n);
    if (b.gauge !== before) this.line(`공명 게이지 ${before}% → ${b.gauge}%${b.gauge >= 100 ? ' · 합동 오버드라이브 가능!' : ''}`);
  }

  // 한 대상에게 피해
  async hit(u, t, sk, { ult = false, overBefore = 0, objVeil = 0 } = {}) {
    if (!t || t.dead) return;
    const b = this.b;
    const isSi = u.charId === 'siheon';
    let mult = sk.mult;
    const parts = [];
    // 공명 연쇄: 백시헌이 표식 찍힌 대상을 치면 표식이 터진다
    let chain = 0;
    if (isSi && t.marks > 0) {
      chain = t.marks;
      t.marks = 0;
      this.mark(`공명 연쇄! 표식 ${chain}개 폭발 · 피해 +${Math.round(chain * CHAIN_PER_MARK * 100)}%`);
      this.narrate('공명 연쇄!', '', 'party');
      this.pop(t, '공명!', 'buff');
      this.addGauge(GAUGE_CHAIN);
    }
    let dmg = u.main * mult;
    if (chain) dmg *= 1 + chain * CHAIN_PER_MARK;
    dmg *= OVER[u.over]?.power || 1;
    if (u.over) parts.push(`과부하 ×${OVER[u.over].power}`);
    if (isSi && !ult && laneOf(u.zone) !== 'far') { dmg *= 1.15; parts.push('근·중거리 +15%'); }
    if (u.wpn) { dmg *= 1 + 0.1 * u.wpn; parts.push(`무기 +${u.wpn * 10}%`); }
    if (isSi && b.od) { dmg *= 1.6; parts.push('오버드라이브 ×1.6'); }
    if (t.kind === 'object' && b.objDmg) { dmg *= 1 + b.objDmg; parts.push(`나침반 물체 +${Math.round(b.objDmg * 100)}%`); }
    if (t.veil != null && t.kind !== 'object') {
      if (t.veil > 0) {
        let vm = VEIL_MUL;
        if (ult && overBefore >= 3) vm = VEIL_MUL + (1 - VEIL_MUL) * 0.5;
        else if (u.over >= 3) vm = VEIL_MUL + (1 - VEIL_MUL) * (OVER[3].pierce || 0);
        dmg *= vm;
        parts.push(`장막 ×${Math.round(vm * 100) / 100}`);
      } else if (t.broken > 0) { dmg *= BREAK_MUL; parts.push('무방비 ×1.55'); }
    }
    dmg = Math.max(1, Math.floor(dmg));
    const dealt = this.damage(t, dmg);
    this.line(`→ ${t.name}: ${dealt} 피해${parts.length ? ` (${parts.join(' · ')})` : ''}. ${t.dead ? (t.kind === 'object' ? '부서졌다!' : '쓰러졌다!') : `HP ${t.hp}/${t.maxHp}`}`);
    this.pop(t, `-${dealt}`, 'dmg');
    // 이중 단절: 표식 보유 대상 추가 타격
    if (sk.markExtra && chain && !t.dead) {
      const ex = Math.max(1, Math.floor(u.main * sk.markExtra * (OVER[u.over]?.power || 1) * (t.veil > 0 && t.kind !== 'object' ? VEIL_MUL : t.broken > 0 ? BREAK_MUL : 1)));
      const d2 = this.damage(t, ex);
      this.line(`→ 추가 타격 ${d2}.`);
    }
    // 장막 깎기
    if (t.kind !== 'object' && !t.dead) {
      let v = sk.veil || 0;
      if (chain) {
        const room = Math.max(0, CHAIN_VEIL_CAP - b.chainVeil);
        const add = Math.min(room, chain) + (OVER[u.over]?.chainVeil || 0);
        b.chainVeil += Math.min(room, chain);
        v += add;
      }
      if (v) await this.cutVeil(t, v, `「${sk.name}」`);
    }
    if (t.dead && t.kind === 'object') await this.breakObject(t, objVeil);
    if (t.kind !== 'object' && !t.dead) await this.checkPhase(t);
  }

  damage(t, dmg) {
    // 2페이즈 컷선: 페이즈 전환선 아래로는 한 번에 내려가지 않는다
    const b = this.b;
    if (t.kind === 'boss' && b.phase === 1 && this.def.phase2) {
      const line = Math.floor(t.maxHp * (this.def.phase2.at ?? 0.5));
      if (t.hp > line && t.hp - dmg < line) dmg = t.hp - line;
    }
    const d = Math.min(t.hp, dmg);
    t.hp -= d;
    if (t.hp <= 0) { t.hp = 0; t.dead = true; }
    return d;
  }

  async cutVeil(t, n, by) {
    if (!t || t.dead || t.veil == null || t.veil <= 0 || n <= 0) return;
    const before = t.veil;
    t.veil = Math.max(0, t.veil - n);
    this.line(`→ ${t.name}의 장막 ${before} → ${t.veil}칸 (${by}).`);
    if (t.veil === 0) await this.triggerBreak(t);
  }

  async triggerBreak(t) {
    const b = this.b;
    t.broken = 2; // 이번 라운드 + 다음 라운드 끝까지 무방비
    this.mark(`BREAK! ${t.name}의 장막이 무너졌다. 이번 라운드 강공격 취소 · 다음 라운드 끝까지 무방비 (받는 피해 ×1.55) · 두 사람 MP +15.`);
    this.narrate('BREAK!', '', 'party');
    this.pop(t, 'BREAK', 'bad');
    if (this.actor() === t || t.kind === 'boss') {
      if (b.intent && b.intent.kind !== 'none') this.line('→ 보스의 강공격이 취소됐다.');
      b.intent = { kind: 'none', name: 'BREAK', tell: '장막이 무너졌다.', lanes: [] };
      if (b.charging) { b.charging = null; this.line('→ 모으던 힘이 흩어졌다.'); }
    }
    for (const u of this.able()) u.mp = Math.min(u.maxMp, u.mp + 15);
  }

  async breakObject(o, objVeil) {
    const b = this.b;
    const def = (this.def.objects || []).find((x) => `o:${x.id}` === o.id) || {};
    const fx = def.onBreak || {};
    this.mark(def.breakText || `${o.name}이(가) 부서졌다.`);
    const act = this.boss() && !this.boss().dead ? this.boss() : this.actor();
    const veil = -(fx.veil || 0) + (objVeil || 0);
    if (veil > 0 && act) await this.cutVeil(act, veil, o.name);
    if (fx.unblock) { b.blocks[fx.unblock] = 0; }
    if (fx.stopEro) b.stopEro[o.id] = true;
    if (fx.clearCont) { b.cont = {}; this.line('→ 오염 장판 해제.'); }
    if (fx.atkPct && act) act.atkMul *= 1 + fx.atkPct / 100;
    if (fx.stopP2Ero) b.stopP2Ero = true;
  }

  async checkPhase(t) {
    const b = this.b;
    const p2 = this.def.phase2;
    if (!p2 || t.kind !== 'boss' || b.phase >= 2) return;
    if (t.hp > Math.floor(t.maxHp * (p2.at ?? 0.5))) return;
    b.phase = 2;
    this.mark('2페이즈!');
    for (const x of [].concat(p2.text || [])) this.desc(x);
    this.narrate(p2.text || '2페이즈!');
    if (b.p2Hp) { t.maxHp = Math.max(1, t.maxHp + b.p2Hp); t.hp = Math.max(1, t.hp + b.p2Hp); this.line(`→ 단서: 보스 최대 HP ${b.p2Hp} (지금 ${t.hp}/${t.maxHp}).`); }
    const v = Math.max(0, (p2.veil ?? t.veilMax) + b.p2Veil);
    t.veil = v;
    t.broken = 0;
    t.marks = 0;
    this.line(`→ 장막 ${v}칸 재전개${b.p2Veil ? ` (단서 ${b.p2Veil})` : ''}.`);
    if (p2.contaminate) {
      const lanes = [...new Set(this.able().map((u) => laneOf(u.zone)))].concat(LANES);
      const picked = [...new Set(lanes)].slice(0, p2.contaminate);
      for (const l of picked) b.cont[l] = (b.cont[l] || 0) + 1;
      this.line(`→ 오염 재배치: ${picked.map((l) => LANE_SHORT[l]).join(', ')} 전선.`);
    }
    if (p2.absorb) this.line(`→ 분실물 흡수: 남은 물체 1개당 매 라운드 보스 HP +${p2.absorb}.`);
    // 진행 중이던 예고는 그대로, 다음 라운드부터 새 패턴이 섞인다
    if (b.intent?.kind === 'none' && t.broken === 0 && !b.over) b.intent = null;
  }

  async useItem(u, id) {
    const p = this.pl(u);
    const it = this.host.ch.items?.[id];
    if (!it) return;
    if ((p.pouch?.[id] || 0) > 0) { p.pouch[id] -= 1; if (!p.pouch[id]) delete p.pouch[id]; } else if ((p.items?.[id] || 0) > 0) { p.items[id] -= 1; if (!p.items[id]) delete p.items[id]; } else return;
    this.mark(`${u.name}: 「${it.name}」 사용.`);
    const use = it.use || {};
    if (use.hp) { u.hp = Math.min(u.maxHp, u.hp + use.hp); this.pop(u, `+${use.hp}`, 'heal'); }
    if (use.mp) u.mp = Math.min(u.maxMp, u.mp + use.mp);
    if (use.over) { if (use.over > 0) await this.raiseOver(u, use.over); else { const bf = u.over; u.over = Math.max(0, u.over + use.over); this.line(`→ 과부하 ${bf} → ${u.over}단계.`); } }
    if (it.card === 'flare') {
      for (const x of this.able()) x.shield = (x.shield || 0) + 35;
      this.b.noEro = true;
      this.line('→ 아군 전체 보호막 35 · 이번 라운드 침식 증가 0.');
    }
    if (it.card === 'permit') {
      this.addGauge(40);
      u.freeOc += 1;
      this.line('→ 이번 전투 필살기 오버차지 1회 MP 소모 0.');
    }
    if (use.hp || use.mp) this.line(`→ ${u.name}: HP ${u.hp}/${u.maxHp} · MP ${u.mp}/${u.maxMp}.`);
  }

  // 자유 행동: 플레이어가 직접 쓴 전략 → d20 + 능력치/2 vs 어려움 22 → 피해 / 장막 / 회피
  async freeAction(u, d) {
    const b = this.b;
    const c = this.pl(u).char;
    const stat = d.stat;
    const sv = statOf(c, stat);
    const bonus = Math.floor(sv / 2) + (b.assist[u.id] || 0) + (OVER[u.over]?.check || 0);
    const r = await this.d20(bonus, FREE_DC);
    this.line({ k: 'say', who: u.name, role: u.id, t: `(자유 행동) ${d.text || '…'}` });
    this.line(`${u.name}의 자유 행동 판정: d20(${r.die}) + ${bonus} = ${r.total} / ${FREE_DC} → ${r.crit && r.ok ? '대성공' : r.ok ? '성공' : '실패'}`);
    if (!r.ok) { this.line('→ 효과 없음.'); return; }
    const t = this.actor();
    if (d.effect === 'dmg' && t) await this.hit(u, t, { mult: r.crit ? 1.6 : 1, name: '자유 행동' }, {});
    if (d.effect === 'veil' && t) await this.cutVeil(t, r.crit ? 2 : 1, '자유 행동');
    if (d.effect === 'evade') { u.evade = true; this.line(`→ ${u.name}: 이번 라운드 보스 공격을 피한다.`); }
  }

  // ---------- ④ 보스 반격 ----------
  async enemyTurn() {
    const b = this.b;
    const actor = this.actor();
    const it = b.intent;
    if (!actor || !it) return;
    if (it.kind === 'none') { this.line(`${actor.name}: ${it.tell}`); return; }
    if (it.kind === 'gather') {
      b.charging = { ...this.patterns().find((x) => x.id === it.id) };
      this.desc(`${actor.name}: ${it.tell}`);
      this.narrate(it.tell, actor.name, 'enemy');
      return;
    }
    if (it.kind === 'release') b.charging = null;
    this.desc(`${actor.name}의 「${it.name}」: ${it.tell}`);
    this.narrate(`「${it.name}」`, actor.name, 'enemy');
    this.mark(`${actor.name}의 「${it.name}」 → ${it.lanes.map((l) => LANE_SHORT[l]).join(' · ')} 전선`);
    let hitAny = false;
    for (const u of this.standing()) {
      const lane = laneOf(u.zone);
      if (!it.lanes.includes(lane)) { if (b.fore[u.id]?.fake) this.line(`${u.name}: 위조 예고 쪽은 비었다. 공격이 비껴 간다.`); continue; }
      if (u.evade) { this.line(`${u.name}: 피했다!`); this.pop(u, '회피', 'buff'); continue; }
      hitAny = true;
      let dmg = it.dmg * (actor.atkMul || 1) * b.dmgCut;
      const why = [];
      if (b.dmgCut < 1) why.push('경계 절단 -40%');
      if (u.guard) { dmg *= 0.5; why.push('수비 ½'); }
      if (u.charId === 'siheon' && lane === 'far') { dmg *= 0.8; why.push('원거리 -20%'); }
      if (it.save && !u.down) {
        const sv = statOf(this.pl(u).char, it.save.stat);
        const r = await this.d20(Math.floor(sv / 2) + (b.assist[u.id] || 0) + (OVER[u.over]?.check || 0), it.save.dc);
        this.line(`${u.name}: 정신 판정 ${r.total}/${it.save.dc} ${r.ok ? '성공 · 피해 절반' : '실패'}`);
        if (r.ok) { dmg *= 0.5; why.push('판정 ½'); }
      }
      dmg = Math.round(dmg);
      if (u.shield) { const ab = Math.min(u.shield, dmg); u.shield -= ab; dmg -= ab; if (ab) why.push(`보호막 ${ab} 흡수`); }
      u.hp = Math.max(0, u.hp - dmg);
      this.line(`→ ${u.name}: ${dmg} 피해${why.length ? ` (${why.join(' · ')})` : ''}. HP ${u.hp}/${u.maxHp}`);
      this.pop(u, `-${dmg}`, 'dmg');
      if (it.mp) { u.mp = Math.max(0, u.mp + it.mp); this.line(`→ ${u.name}: MP ${it.mp}.`); }
      if (it.ero && !b.noEro) this.addEro(u, it.ero);
      if (it.over) await this.raiseOver(u, it.over);
      if (u.hp <= 0 && !u.down) this.goDown(u);
      if (it.block) b.blocks[lane] = 2;
    }
    if (it.block && hitAny) this.line(`→ 다음 라운드 ${it.lanes.map((l) => LANE_SHORT[l]).join(', ')} 전선 봉쇄 (해제 전 이동 불가).`);
    this.host.emit();
    await sleep(350);
  }

  goDown(u) {
    u.down = 2;
    u.hp = 0;
    this.mark(`${u.name}: 빈사! 다음 라운드가 끝날 때까지 회복하지 못하면 ${this.lethal() ? '숨을 거둔다' : '전투에서 물러난다'}.`);
    this.pop(u, '빈사', 'bad');
  }

  addEro(u, n) {
    const before = u.ero;
    u.ero = Math.max(0, Math.min(100, u.ero + n));
    if (u.ero !== before) this.line(`→ ${u.name}: 침식 ${before}% → ${u.ero}%`);
  }

  // ---------- 라운드 끝 정산 ----------
  async endRound() {
    const b = this.b;
    const actor = this.boss() && !this.boss().dead ? this.boss() : this.actor();
    // 물체의 침식 (오염된 수취함 등)
    if (!b.noEro) {
      for (const o of b.units.filter((x) => x.kind === 'object' && !x.dead)) {
        const def = (this.def.objects || []).find((x) => `o:${x.id}` === o.id);
        if (def?.ero && !b.stopEro[o.id]) { this.line(`${o.name}: 침식 +${def.ero}%`); for (const u of this.standing()) this.addEro(u, def.ero); }
      }
      // 2페이즈 침식 폭증 (붉은 소인의 종이 서 있으면)
      if (b.phase >= 2 && this.def.phase2?.eroSurge && !b.stopP2Ero) {
        this.line(`침식 폭증 +${this.def.phase2.eroSurge}%`);
        for (const u of this.standing()) this.addEro(u, this.def.phase2.eroSurge);
      }
      // 전선 오염
      for (const u of this.standing()) {
        const n = b.cont[laneOf(u.zone)] || 0;
        if (n) { this.line(`${u.name}: ${LANE_SHORT[laneOf(u.zone)]} 전선 오염 위에 서 있다.`); this.addEro(u, 3 * n); }
      }
    }
    // 분실물 흡수
    if (b.phase >= 2 && this.def.phase2?.absorb && actor && !actor.dead) {
      const n = b.units.filter((x) => x.kind === 'object' && !x.dead).length;
      if (n) { const heal = n * this.def.phase2.absorb; actor.hp = Math.min(actor.maxHp, actor.hp + heal); this.line(`분실물 흡수: ${actor.name} HP +${heal} (남은 물체 ${n}개).`); }
    }
    // 과부하: 매 턴 HP 감소, 폭주 뒤 정산
    for (const u of this.standing()) {
      if (u.down) continue;
      const dr = OVER[u.over]?.drain || 0;
      if (dr) { u.hp = Math.max(1, u.hp - dr); this.line(`${u.name}: 과부하 ${u.over}단계 · HP -${dr} (${OVER[u.over].sign}).`); }
      if (u.stun) {
        u.stun -= 1;
        if (!u.stun && u.over >= 5) { u.over = 4; u.hp = 0; this.goDown(u); }
      }
    }
    // 빈사 → 사망 (또는 물러남)
    for (const u of this.players()) {
      if (!u.down || u.dead) continue;
      u.down -= 1;
      if (u.down <= 0) {
        if (u.hp > 0) continue;
        if (this.lethal()) {
          u.dead = true;
          this.mark(`${u.name}이(가) 숨을 거뒀다. 탑 안도 현실이다.`);
          this.syncOne(u);
          this.host.playerDied(u.id);
        } else { u.down = 99; this.line(`${u.name}: 쓰러진 채 일어나지 못한다.`); }
      }
    }
    if (this.checkOver()) return this.endNow();
    // 무방비·봉쇄 시간
    for (const f of this.foes()) if (f.broken > 0) { f.broken -= 1; if (f.broken === 0) this.line(`${f.name}: 무방비가 끝났다.`); }
    for (const l of LANES) if (b.blocks[l] > 0) b.blocks[l] -= 1;
    b.assist = Object.fromEntries(Object.entries(b.nextAssist || {}));
    b.nextAssist = {};
    for (const [k, v] of Object.entries(b.assist)) if (!v) delete b.assist[k];
    b.od = false;
    for (const u of this.players()) { u.shield = 0; u.guard = false; u.evade = false; }
    this.syncPlayers();
    b.round += 1;
    b.decl = {};
    b.step = 'declare';
    this.line(`── 라운드 ${b.round} ──`);
    await this.forecast();
    this.host.s.phase = 'battle';
    this.host.emit();
    // 두 사람 다 과부하 폭주로 움직이지 못하면 그냥 다음 실행으로
    if (this.able().length && !this.able().some((x) => !x.stun)) return this.tryResolve();
  }

  checkOver() {
    const b = this.b;
    if (b.over) return true;
    const def = this.def;
    const coreDown = b.units.some((x) => x.kind === 'object' && x.core && x.dead);
    const bossDown = this.boss() ? this.boss().dead : !b.units.some((x) => x.kind === 'minion' && !x.dead);
    if (bossDown || coreDown) {
      b.over = 'win';
      for (const f of this.foes()) f.dead = true;
      this.desc(def.winText || `${def.name} 격파.`);
      this.narrate(def.winText || `${def.name} 격파.`);
      return true;
    }
    if (!this.able().length) { b.over = 'lose'; this.mark('두 사람 모두 쓰러졌다.'); return true; }
    return false;
  }

  endNow() {
    const b = this.b;
    if (!b.over) this.checkOver();
    b.step = 'over';
    this.syncPlayers();
    this.host.battleOver(b.over);
  }

  syncOne(u) {
    const p = this.host.s.players[u.id];
    if (!p) return;
    p.hp = u.dead ? 0 : Math.max(u.down ? 1 : 0, u.hp);
    if (!u.dead && p.hp < 1) p.hp = 1;
    p.mp = Math.max(0, Math.min(p.maxMp, u.mp));
    p.vars.over = u.over;
    p.vars.ero = u.ero;
  }

  syncPlayers() { for (const u of this.players()) this.syncOne(u); }
}
