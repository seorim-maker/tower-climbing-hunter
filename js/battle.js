// 마스레이드 전투: 9x9 좌표 맵(A~I, 1~9), 한 칸 최대 2명, 민첩 순 턴제.
// 이동, 공격, 스킬은 각자 사거리가 있고, 사거리를 벗어난 행동은 번복할 수 없이 무효가 된다.
// 거리는 가로·세로·대각선 모두 1칸으로 센다.
import { GRADES, SKILL_TYPES, combatStat, COND } from './rules.js';
import { skillOf } from './skills.js';
import { koFix } from './ko.js';
import { eqFx } from './daily.js';

export const COLS = 'ABCDEFGHI';
export const SIZE = 9;
export const cellName = (x, y) => `${COLS[x]}${y + 1}`;
export function parseCell(name) {
  const m = /^([A-I])([1-9])$/.exec(String(name || '').toUpperCase());
  return m ? { x: COLS.indexOf(m[1]), y: Number(m[2]) - 1 } : null;
}
export const dist = (a, b) => Math.max(Math.abs(a.x - b.x), Math.abs(a.y - b.y));

const POTION_HEAL = 10;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

export function playerCombat(c) {
  const st = Object.fromEntries(Object.entries(c.stats).map(([k, v]) => [k, combatStat(v)]));
  const g = GRADES[c.grade];
  const melee = ['tank', 'dealer'].includes(c.position);
  return {
    move: 2 + Math.floor(st.agi / 3),
    range: c.combat?.range ?? { tank: 1, dealer: 1, healer: 3, supporter: 4 }[c.position],
    def: 8 + Math.floor(st.agi / 2) + g.bonus,
    mdef: 8 + Math.floor(st.mind / 2) + g.bonus,
    hit: (melee ? st.str : st.agi) + g.bonus,
    main: st[SKILL_TYPES[c.skillType].stat],
    agi: st.agi + g.bonus,
    power: g.power,
    melee,
  };
}

// 범위 모양: square(정사각), cross(십자), row(가로줄), col(세로줄), all(맵 전체)
export function areaCells(shape, center, r = 1) {
  const out = [];
  for (let x = 0; x < SIZE; x++) {
    for (let y = 0; y < SIZE; y++) {
      const dx = Math.abs(x - center.x);
      const dy = Math.abs(y - center.y);
      let inside = false;
      if (shape === 'square') inside = dx <= r && dy <= r;
      else if (shape === 'cross') inside = (dx === 0 && dy <= r) || (dy === 0 && dx <= r);
      else if (shape === 'row') inside = dy === 0;
      else if (shape === 'col') inside = dx === 0;
      else if (shape === 'all') inside = true;
      if (inside) out.push(cellName(x, y));
    }
  }
  return out;
}

export class Battle {
  constructor(host) {
    this.host = host; // GameHost: roll(), s, emit(), players
  }

  get b() {
    return this.host.s.battle;
  }

  roll(n) {
    return this.host.roll(n);
  }

  line(t) {
    if (typeof t === 'string') t = koFix(t);
    else if (t && typeof t.t === 'string' && !t.k) t = { ...t, t: koFix(t.t) };
    this.b.lines.push(t);
    if (this.b.lines.length > 400) this.b.lines.shift();
    // 쓰러짐·파괴 같은 결과 줄은 그 원인이 된 공격 줄 바로 뒤에 붙인다
    if (this.pending?.length) { const q = this.pending; this.pending = []; for (const x of q) this.line(x); }
  }

  later(t) {
    (this.pending = this.pending || []).push(t);
  }

  flushLater() {
    if (this.pending?.length) { const q = this.pending; this.pending = []; for (const x of q) this.line(x); }
  }

  // 맵 위에 잠깐 떠오르는 글자 (피해 숫자, 회피, 스킬 이름, 말풍선). to가 있으면 그 사람에게만.
  pop(u, text, kind = 'dmg', to = null) {
    const b = this.b;
    if (!b || !u) return;
    b.fxN = (b.fxN || 0) + 1;
    b.fx = (b.fx || []).concat({ id: b.fxN, x: u.x, y: u.y, text: String(text), kind, to }).slice(-30);
  }

  // 맵 위에 크게 띄우는 글은 나레이션뿐이다 (적의 움직임 묘사, 국면 전환, 이야기 행동의 결과).
  // 플레이어가 고른 행동은 전투 기록에만 남긴다.
  announce(u, text) {
    const b = this.b;
    b.fxN = (b.fxN || 0) + 1;
    b.feed = { id: b.fxN, who: this.nm(u), side: u.side, kind: u.kind, text };
  }

  narrate(text) {
    const b = this.b;
    const t = [].concat(text).filter(Boolean).map((x) => String(x).replace(/^→\s*/, '')).join(' ');
    if (!t) return;
    b.fxN = (b.fxN || 0) + 1;
    b.feed = { id: b.fxN, who: '', side: 'narr', kind: 'narr', text: t };
  }

  // 임하루의 필살기 같은 한 턴짜리 강화(boon)·약화(bane)
  // 음식: 아주 맛있음은 3턴 강화(feast), 천상의 맛은 5턴 큰 강화(divine), 상한 것은 약화(sick)
  // 장비: 피해 배율(eqDmg)
  // 컨디션(좋음·나쁨)은 전투 내내
  hitMod(u) { return (u.status.boon ? 6 : 0) - (u.status.bane ? 6 : 0) + (u.status.feast ? 3 : 0) + (u.status.divine ? 5 : 0) - (u.status.sick ? 3 : 0) + (u.cond?.hit || 0); }
  defMod(u) { return (u.status.boon ? 6 : 0) - (u.status.bane ? 6 : 0) + (u.status.divine ? 3 : 0) - (u.status.sick ? 2 : 0) + (u.cond?.def || 0); }
  dmgMod(u) { return (u.status.boon ? 2 : 1) * (u.status.bane ? 0.5 : 1) * (u.status.feast ? 1.2 : 1) * (u.status.divine ? 1.5 : 1) * (u.eqDmg || 1) * (u.cond?.dmg || 1); }

  // 중요한 줄(보스 등장, 필살기, 음식 기운)은 전투 기록에서 형광펜으로 칠한다
  // 줄 종류: § 안내 상자(필살기·컨디션·음식 기운), ¶ 묘사(굵게 + 파란 형광펜)
  mark(t) { this.line(`§${t}`); }
  desc(t) { const x = String(t ?? ''); if (x) this.line(x.startsWith('¶') ? x : `¶${x.replace(/^→\s*/, '')}`); }
  foodLines(units) {
    for (const u of units) {
      if (u.cond?.key === 'good') this.mark(`${u.name}: 컨디션 좋음${u.cond.why ? ` (${u.cond.why})` : ''}. 명중 +2, 방어 +1, 주는 피해 1.1배.`);
      else if (u.cond?.key === 'bad') this.mark(`${u.name}: 컨디션 나쁨${u.cond.why ? ` (${u.cond.why})` : ''}. 명중 -2, 방어 -2, 주는 피해 0.9배.`);
    }
    for (const u of units) {
      if (u.status.divine) this.mark(`${u.name}: 천상의 맛 기운이 온몸에 돈다. 5턴 동안 명중 +5, 방어 +3, 주는 피해 1.5배.`);
      else if (u.status.feast) this.mark(`${u.name}: 든든하게 먹은 덕에 몸이 가볍다. 3턴 동안 명중 +3, 주는 피해 1.2배.`);
      else if (u.status.sick) this.mark(`${u.name}: 먹은 것이 탈이 났다. 3턴 동안 명중 -3, 방어 -2.`);
    }
  }

  // 서로 적인가 (대련에서는 두 플레이어가 서로 적)
  foe(u, x) { return x.side !== u.side; }
  foeAt(u, c) { return c && this.living().find((e) => this.foe(u, e) && e.x === c.x && e.y === c.y && (e.kind !== 'object' || e.seen)); }
  allyAt(u, c) { return c && this.living().find((e) => !this.foe(u, e) && e.kind !== 'object' && e.x === c.x && e.y === c.y); }
  players() { return this.b.units.filter((x) => x.kind === 'player'); }

  // 정체를 숨긴 보스는 이름 대신 ???
  nm(u) {
    return u?.disguised ? '???' : u?.name;
  }

  unit(id) {
    return this.b.units.find((u) => u.id === id);
  }

  living(side) {
    return this.b.units.filter((u) => !u.dead && (!side || u.side === side));
  }

  occupancy(x, y) {
    return this.living().filter((u) => u.x === x && u.y === y).reduce((n, u) => n + (u.kind === 'boss' ? 2 : 1), 0);
  }

  // ---------- 시작 ----------

  // check(cond): 두 사람 중 누구라도 만족하면 true / checkFor(role, cond): 그 사람 기준
  // 저장해 둔 전투를 이어 갈 때: 상태는 그대로 두고 규칙만 다시 붙인다
  resume(bossDef, { check, checkFor }) {
    this.check = check;
    this.checkFor = checkFor;
    this.def = bossDef;
  }

  async setup(bossDef, { check, checkFor }) {
    this.check = check;
    this.checkFor = checkFor;
    this.def = bossDef;
    const s = this.host.s;
    const players = ['host', 'guest'].filter((r) => s.players[r].hp > 0);
    const powers = players.map((r) => GRADES[s.players[r].char.grade].power);
    const bonuses = players.map((r) => GRADES[s.players[r].char.grade].bonus);
    const avgP = powers.reduce((a, b) => a + b, 0) / powers.length;
    const avgB = Math.round(bonuses.reduce((a, b) => a + b, 0) / bonuses.length);
    const units = [];
    const pvp = Boolean(bossDef.pvp);
    const starts = { host: parseCell(bossDef.startHost || (pvp ? 'E8' : 'D8')), guest: parseCell(bossDef.startGuest || (pvp ? 'E2' : 'F8')) };
    for (const r of players) {
      const p = s.players[r];
      const cb = playerCombat(p.char);
      // 장비 효과
      const fx = eqFx(p, this.host.ch);
      cb.hit += fx.hit || 0;
      cb.def += fx.defense || 0;
      cb.mdef += fx.mdef || 0;
      cb.move += fx.move || 0;
      cb.range += fx.range || 0;
      const status = {};
      if (p.meal?.kind === 'divine') status.divine = 6;
      if (p.meal?.kind === 'good') status.feast = 4;
      if (p.meal?.kind === 'bad') status.sick = 4;
      p.meal = null;
      units.push({
        id: r, side: pvp && r === 'guest' ? 'rival' : 'party', kind: 'player', name: p.char.name, ...starts[r],
        hp: p.hp, maxHp: p.maxHp, ...cb, status, weak: [], ultLeft: p.char.ult?.uses || 0,
        eqDmg: 1 + (fx.dmg || 0), eqRange: fx.range || 0,
        cond: p.cond && p.cond !== 'normal' && COND[p.cond] ? { key: p.cond, name: COND[p.cond].name, why: p.condWhy || '', hit: COND[p.cond].hit, def: COND[p.cond].def, dmg: COND[p.cond].dmg } : null,
      });
    }
    if (pvp) {
      const tie = {};
      for (const u of units) tie[u.id] = await this.roll(20);
      const order = units.slice().sort((a, c) => c.agi - a.agi || tie[c.id] - tie[a.id]).map((u) => u.id);
      s.battle = {
        name: bossDef.name || '대련', pvp: true, round: 1, units, order, turnIdx: -1, turn: null, lines: [], mods: [].concat(bossDef.note || []),
        pattern: [], patternIdx: 0, intent: null, potionsUsed: 0, over: null, used: {}, phaseDone: {}, specials: [], survive: 0, surviveLabel: '',
        immortal: false, disguise: null, bgm: bossDef.bgm || 'boss_duel',
      };
      this.line(`행동 순서: ${order.map((id) => this.unit(id).name).join(' → ')}`);
      this.foodLines(units);
      for (const t of [].concat(bossDef.intro || '두 사람이 마주 선다. 목숨을 걸지 않는 싸움이다. 한쪽이 쓰러지면 끝난다.')) this.desc(t);
      this.narrate(bossDef.intro || '두 사람이 마주 선다.');
      await this.nextTurn();
      return;
    }
    const mk = (def, kind, id) => {
      const pos = parseCell(def.at);
      return {
        id, side: 'enemy', kind, name: def.name, x: pos.x, y: pos.y,
        hp: Math.round(def.hp * avgP), maxHp: Math.round(def.hp * avgP),
        def: def.def + avgB, mdef: def.def + avgB, hit: def.hit + avgB, agi: (def.agi || 3) + avgB,
        move: def.move || 2, range: def.range || 1, dmgN: def.dmg[0], dmgPlus: def.dmg[1],
        // 적의 피해는 등급 배율을 조금 덜 받는다 (높은 등급일수록 맞아도 버틴다)
        scale: 1 + (avgP - 1) * 0.6,
        weak: def.weak || [], status: {}, elite: Boolean(def.elite),
      };
    };
    const boss = mk(bossDef, 'boss', 'boss');
    // 정체를 숨긴 보스: 단서를 아는 사람에게만 진짜가 보인다
    if (bossDef.disguise) boss.disguised = true;
    const notes = [];
    for (const mod of bossDef.mods || []) {
      if (!check(mod.if)) continue;
      if (mod.hpPct) { boss.maxHp = Math.round(boss.maxHp * (1 + mod.hpPct / 100)); boss.hp = boss.maxHp; }
      if (mod.def) boss.def += mod.def;
      if (mod.hit) boss.hit += mod.hit;
      notes.push(mod.note);
    }
    units.push(boss);
    // 미리 처리한 졸개는 나오지 않는다 (unless: 플래그)
    (bossDef.minions || []).forEach((m, i) => {
      if (m.unless && check(m.unless)) { if (m.goneNote) notes.push(m.goneNote); return; }
      units.push(mk(m, 'minion', `m${i}`));
    });
    // 맵 위의 물체 (촛대 등): 차례가 없고, 알고 있는 사람에게만 보일 수 있다
    (bossDef.objects || []).forEach((o, i) => {
      if (o.unless && check(o.unless)) { if (o.goneNote) notes.push(o.goneNote); return; }
      const pos = parseCell(o.at);
      units.push({
        id: `o${i}`, side: 'enemy', kind: 'object', name: o.name, x: pos.x, y: pos.y,
        hp: Math.round(o.hp * avgP), maxHp: Math.round(o.hp * avgP), def: (o.def || 8) + avgB, mdef: 99, hit: 0, agi: -99,
        move: 0, range: 0, dmgN: 0, dmgPlus: 0, scale: 1, weak: [], status: {}, anchor: Boolean(o.anchor), see: o.see || null, seen: !o.see, onBreak: o.onBreak || null,
        decoy: Boolean(o.decoy), label: o.label || null,
      });
    });

    // 민첩 순 (같으면 주사위)
    const tie = {};
    for (const u of units) tie[u.id] = await this.roll(20);
    const order = units.filter((u) => u.kind !== 'object').slice().sort((a, c) => c.agi - a.agi || tie[c.id] - tie[a.id]).map((u) => u.id);

    s.battle = {
      name: bossDef.name, round: 1, units, order, turnIdx: -1, turn: null, lines: [], mods: notes,
      pattern: bossDef.pattern, patternIdx: 0, intent: null, potionsUsed: 0, over: null, used: {}, phaseDone: {},
      specials: (bossDef.specials || []).map((x) => ({ id: x.id, label: x.label, if: x.if, range: x.range ?? 9, desc: x.desc || '' })),
      survive: bossDef.survive || 0,
      surviveLabel: bossDef.surviveLabel || '',
      immortal: Boolean(bossDef.immortal),
      disguise: bossDef.disguise ? { as: bossDef.disguise.as, see: bossDef.disguise.see || null } : null,
      bgm: bossDef.bgm || 'boss',
    };
    this.line(`행동 순서: ${order.map((id) => this.nm(this.unit(id))).join(' → ')}`);
    this.foodLines(units);
    if (bossDef.intro) { for (const t of [].concat(bossDef.intro)) this.desc(t); this.narrate(bossDef.intro); }
    this.declareIntent(boss);
    await this.nextTurn();
  }

  // ---------- 턴 진행 ----------

  async nextTurn() {
    const b = this.b;
    if (this.stopped || !b) return;
    this.flushLater();
    if (this.checkEnd()) return;
    for (let guard = 0; guard < 50; guard++) {
      b.turnIdx += 1;
      if (b.turnIdx >= b.order.length) {
        b.turnIdx = 0;
        b.round += 1;
        this.line(`── 라운드 ${b.round} ──`);
        if (this.def.reveal && b.round === this.def.reveal.round) {
          let any = false;
          for (const o of b.units) if (o.kind === 'object' && !o.dead && !o.seen) { o.seen = true; any = true; }
          if (any) { this.desc(this.def.reveal.text); this.narrate(this.def.reveal.text); }
        }
      }
      const u = this.unit(b.order[b.turnIdx]);
      if (!u || u.dead) continue;
      this.tickStatus(u);
      if (u.kind === 'player') {
        const haste = u.status.haste ? 3 : 0;
        b.turn = { unitId: u.id, moved: false, actions: 1 + (u.status.haste ? 1 : 0), bonusMove: haste };
        delete u.status.haste;
        this.host.s.phase = 'battle';
        this.host.emit();
        return;
      }
      b.turn = { unitId: u.id, moved: false, actions: 1 };
      this.host.s.phase = 'battle-enemy';
      this.host.emit();
      await sleep(650);
      if (this.stopped) return;
      if (u.status.stun) {
        u.status.stun -= 1;
        if (u.status.stun <= 0) delete u.status.stun;
        this.line(`${this.nm(u)}: 움직이지 못한다.`);
      } else await this.enemyAct(u);
      this.syncPlayers();
      this.host.emit();
      await sleep(500);
      if (this.stopped) return;
      if (this.checkEnd()) return;
    }
  }

  // 자기 턴이 돌아오면 지난 턴에 건 효과 중 일부가 풀린다.
  tickStatus(u) {
    const st = u.status;
    for (const k of ['guard', 'evade', 'mark', 'root', 'seal', 'taunt', 'aura', 'boon', 'bane', 'feast', 'divine', 'sick']) {
      if (st[k]) {
        st[k] -= 1;
        if (st[k] <= 0) delete st[k];
      }
    }
  }

  checkEnd() {
    this.flushLater();
    const b = this.b;
    if (b.over) return true;
    if (b.pvp) {
      const down = this.players().find((x) => x.dead);
      if (!down) return false;
      const win = this.players().find((x) => !x.dead);
      b.over = 'pvp';
      b.winner = win?.id || null;
      this.line(`${down.name}이(가) 쓰러져 정신을 잃었다. ${win ? `${win.name}의 승리.` : ''}`);
      this.narrate(`${down.name}이(가) 쓰러졌다. 대련 끝.`);
      this.syncPlayers();
      this.host.battleOver('pvp');
      return true;
    }
    if (b.survive && b.round > b.survive && this.living('party').length) {
      b.over = 'win';
      for (const t of [].concat(this.def.surviveText || '버텨 냈다.')) this.desc(t);
      this.narrate(this.def.surviveText || '버텨 냈다.');
      this.syncPlayers();
      this.host.battleOver('win');
      return true;
    }
    const boss = this.unit('boss');
    if (boss.dead) {
      b.over = 'win';
      for (const m of this.living('enemy')) m.dead = true;
      this.desc(this.def.winText || `${boss.name} 토벌 완료.`);
      this.narrate(this.def.winText || `${boss.name} 토벌 완료.`);
      this.syncPlayers();
      this.host.battleOver('win');
      return true;
    }
    if (this.living('party').length === 0) {
      b.over = 'lose';
      this.syncPlayers();
      this.host.battleOver('lose');
      return true;
    }
    return false;
  }

  syncPlayers() {
    for (const u of this.players()) {
      const p = this.host.s.players[u.id];
      p.hp = u.down ? 1 : Math.max(0, u.hp);
    }
  }

  // ---------- 플레이어 행동 ----------

  async playerAct(role, a) {
    const b = this.b;
    const t = b.turn;
    if (!t || t.unitId !== role) return;
    const u = this.unit(role);
    const p = this.host.s.players[role];

    if (a.type === 'b-move') {
      if (t.moved) return;
      t.moved = true;
      const to = parseCell(a.cell);
      if (!to) return;
      const d = dist(u, to);
      const max = u.move + (t.bonusMove || 0);
      if (u.status.root || u.status.seal || u.status.bane) this.line(`${u.name}: 묶여 있어 움직일 수 없다. 이동 무효.`);
      else if (d > max) this.line(`${u.name}: ${a.cell}까지 ${d}칸. 이동 거리 ${max}칸을 넘어 이동 무효.`);
      else if (d > 0 && this.occupancy(to.x, to.y) >= 2) this.line(`${u.name}: ${a.cell}은(는) 이미 꽉 찼다. 이동 무효.`);
      else {
        this.line(`${u.name}: ${cellName(u.x, u.y)} → ${a.cell} 이동.`);
        u.x = to.x;
        u.y = to.y;
      }
      this.host.emit();
      return;
    }

    if (a.type === 'b-act') {
      if (t.actions <= 0) return;
      t.actions -= 1;
      this.host.busy = true;
      try {
        await this.resolveAction(u, p, a);
      } catch (err) {
        // 한 행동이 망가져도 턴이 멈추지 않게 한다
        console.error(err);
        this.line(`${u.name}: 행동이 제대로 처리되지 않았다. (오류)`);
      } finally {
        this.host.busy = false;
      }
      this.syncPlayers();
      if (this.checkEnd()) return;
      if (t.actions > 0) return this.host.emit();
      return this.nextTurn();
    }

    if (a.type === 'b-end') {
      t.actions = 0;
      this.line(`${u.name}: 턴을 넘긴다.`);
      return this.nextTurn();
    }
  }

  async resolveAction(u, p, a) {
    const target = parseCell(a.cell);
    const here = target ? this.living().filter((x) => x.x === target.x && x.y === target.y) : [];
    const who = here.find((x) => this.foe(u, x) && a.kind !== 'item') || here[0] || null;
    const tName = who ? (who.id === u.id ? '자신' : who.name) : a.cell;
    void tName;
    if (a.kind === 'skill') this.pop(u, `「${p.char.skillName}」`, 'skill');
    else if (a.kind === 'special') {
      const sp = (this.def.specials || []).find((x) => x.id === a.id);
      if (sp) this.pop(u, `✦ ${sp.label}`, 'skill');
    }
    if (a.kind === 'defend') {
      u.status.guard = 1;
      this.line(`${u.name}: 방어 자세. 다음 턴까지 받는 피해 절반.`);
      this.pop(u, '방어', 'buff');
      return;
    }
    if (a.kind === 'item') {
      // 전투 중에는 주머니에 든 회복약만 꺼낼 수 있다 (등급별로 여러 가지)
      const items = this.host.ch.items || {};
      const pid = a.item && items[a.item]?.use ? a.item : Object.keys(p.pouch || {}).find((k) => items[k]?.use?.hp && p.pouch[k] > 0) || 'potion';
      const it = items[pid] || { name: '회복약', use: { hp: POTION_HEAL } };
      if (!(p.pouch?.[pid] > 0)) return this.line(`${u.name}: 주머니에 「${it.name}」이(가) 없다.`);
      const ally = target && this.living().find((x) => !this.foe(u, x) && x.kind === 'player' && x.x === target.x && x.y === target.y && dist(u, x) <= 1);
      if (!ally) return this.line(`${u.name}: 「${it.name}」은(는) 자신이나 바로 옆 동료에게만 쓸 수 있다. 무효.`);
      p.pouch[pid] -= 1;
      if (!p.pouch[pid]) delete p.pouch[pid];
      const ap = this.host.s.players[ally.id];
      const use = it.use || {};
      const parts = [];
      if (use.full || use.hp) {
        const heal = use.full ? ally.maxHp - ally.hp : Math.round((use.hp ?? POTION_HEAL) * u.power);
        ally.hp = Math.min(ally.maxHp, ally.hp + heal);
        this.pop(ally, `+${heal}`, 'heal');
        parts.push(`HP +${heal}`);
      }
      if (ap && (use.full || use.mpFull || use.mp)) {
        const before = ap.mp;
        ap.mp = use.full || use.mpFull ? ap.maxMp : Math.min(ap.maxMp, ap.mp + Math.round(use.mp * u.power / 2));
        parts.push(`MP +${ap.mp - before}`);
        if (!use.hp && !use.full) this.pop(ally, `MP +${ap.mp - before}`, 'buff');
      }
      if (use.full && ally.status.sick) delete ally.status.sick;
      this.line(`${u.name}: ${ally.id === u.id ? `「${it.name}」을(를) 들이켰다` : `${ally.name}에게 「${it.name}」을(를) 먹였다`}. ${parts.join(', ')}.`);
      return;
    }
    if (a.kind === 'attack') {
      const reach = u.range + (u.status.empower?.reach || 0);
      const enemy = this.foeAt(u, target);
      if (!enemy) return this.line(`${u.name}: ${a.cell || '?'}에 공격할 적이 없다. 공격 무효.`);
      if (dist(u, enemy) > reach) return this.line(`${u.name}: ${a.cell}까지 ${dist(u, enemy)}칸. 사거리 ${reach}칸 밖이라 공격 무효.`);
      // 잡몹은 사거리 안에 있는 것을 한꺼번에 친다 (보스·준보스 제외)
      if (enemy.kind === 'minion' && !enemy.elite) return this.sweep(u, reach, { mult: 1 });
      await this.attack(u, enemy, { mult: 1 });
      return;
    }
    if (a.kind === 'skill') return this.useSkill(u, p, target, a.cell);
    if (a.kind === 'special') return this.useSpecial(u, a.id, target);
    if (a.kind === 'ult') return this.useUlt(u, p, target, a.cell, a.mode);
  }

  // 이야기에서 얻은 정보·물건으로 생기는 특수 행동
  async useSpecial(u, id, target) {
    const b = this.b;
    const sp = (this.def.specials || []).find((x) => x.id === id);
    if (!sp || b.used[id] || !this.checkFor(u.id, sp.if)) return this.line(`${u.name}: 지금은 할 수 없다.`);
    const boss = this.unit('boss');
    if (dist(u, boss) > (sp.range ?? 9)) return this.line(`${u.name}: 「${sp.label}」 거리가 너무 멀다 (${sp.range}칸 이내). 무효.`);
    b.used[id] = true;
    const fx = sp.fx || {};
    for (const t of [].concat(sp.text || [])) this.desc(t.replaceAll('{me}', u.name));
    this.narrate([].concat(sp.narr || sp.text || []).map((t) => t.replaceAll('{me}', u.name)));
    if (fx.stun) { boss.status.stun = (boss.status.stun || 0) + fx.stun; this.pop(boss, '정지!', 'buff'); }
    if (fx.def) { boss.def += fx.def; }
    if (fx.hit) { boss.hit += fx.hit; }
    if (fx.dmgPct) { const d = Math.round(boss.maxHp * fx.dmgPct / 100); this.damage(boss, d, true); this.line(`→ ${boss.name}에게 ${d} 피해.`); }
    if (fx.healParty) for (const x of this.living('party')) { const h = Math.round(fx.healParty * u.power); x.hp = Math.min(x.maxHp, x.hp + h); this.pop(x, `+${h}`, 'heal'); }
    if (fx.revealAll) for (const o of b.units) if (o.kind === 'object') o.seen = true;
    if (fx.unmask && boss.disguised) {
      boss.disguised = false;
      for (const t of [].concat(this.def.disguise?.unmask || `${boss.name}의 정체가 드러났다!`)) this.desc(t);
      this.narrate(this.def.disguise?.unmask || `${boss.name}의 정체가 드러났다!`);
      this.pop(boss, '정체 발각!', 'ko');
    }
    if (fx.note) b.mods.push(fx.note);
  }

  enemyAt(c) {
    return this.living('enemy').find((e) => e.x === c.x && e.y === c.y);
  }

  // 잡몹 휩쓸기: 한 번 굴린 주사위로 사거리 안의 잡몹 모두에게
  async sweep(u, reach, { mult = 1, label = '공격' } = {}) {
    const mobs = this.living().filter((e) => this.foe(u, e) && e.kind === 'minion' && !e.elite && dist(u, e) <= reach);
    const emp = u.status.empower;
    if (emp) { mult *= emp.mult; delete u.status.empower; }
    const die = await this.roll(20);
    const base = (await this.roll(6)) + u.main;
    this.line(`${u.name}: ${label} · 사거리 안의 잡몹 ${mobs.length}마리를 한꺼번에 노린다 (d20 ${die})`);
    for (const e of mobs) {
      const total = die + u.hit + this.hitMod(u);
      const edef = e.def + this.defMod(e);
      if (die === 1 || (die !== 20 && total < edef)) { this.line(`→ ${e.name}: 빗나감 (${total} vs ${edef})`); this.pop(e, 'MISS', 'miss'); continue; }
      const dmg = this.damage(e, Math.round(base * u.power * mult * this.dmgMod(u) * (die === 20 ? 2 : 1)));
      this.line(`→ ${e.name}: ${dmg} 피해. HP ${e.hp}/${e.maxHp}`);
    }
  }

  async attack(u, enemy, { mult = 1, sure = false, label = '공격' }) {
    const emp = u.status.empower;
    if (emp) {
      mult *= emp.mult;
      delete u.status.empower;
    }
    const mark = (enemy.status.mark ? 4 : 0) + this.hitMod(u);
    const die = await this.roll(20);
    const total = die + u.hit + mark;
    const edef = enemy.def + this.defMod(enemy);
    if (!sure && (die === 1 || (die !== 20 && total < edef))) {
      this.line(`${u.name}: ${label} d20 ${die} + ${u.hit + mark} = ${total} → 빗나감 (방어도 ${edef})`);
      this.pop(enemy, 'MISS', 'miss');
      return 0;
    }
    let dmg = ((await this.roll(6)) + u.main) * u.power * mult * this.dmgMod(u);
    if (enemy.status.mark) dmg *= 1.5;
    if (die === 20) { dmg *= 2; this.pop(enemy, '치명타!', 'crit'); }
    dmg = this.damage(enemy, Math.round(dmg));
    this.line(`${u.name}: ${label} ${sure ? '(필중)' : `d20 ${die} + ${u.hit + mark} = ${total}`} → ${die === 20 ? '치명타! ' : ''}${dmg} 피해. ${enemy.label || enemy.name} HP ${enemy.hp}/${enemy.maxHp}`);
    if (die === 20) this.host.grantTitle(u.id, '일격필살');
    return dmg;
  }

  // 실제로 들어간 피해를 돌려준다
  damage(target, dmg, pure = false) {
    const b = this.b;
    // 버팀목(anchor) 물체가 남아 있으면 보스는 거의 다치지 않는다
    if (!pure && target.kind === 'boss' && b.units.some((o) => o.anchor && !o.dead)) {
      dmg = Math.max(1, Math.round(dmg * (this.def.anchorMult ?? 0.25)));
      if (!b.anchorNoted) { b.anchorNoted = true; this.later(`¶${(this.def.anchorText || '무언가가 보스를 지키고 있다. 상처가 거의 나지 않는다.').replace(/^→\s*/, '')}`); }
    }
    // 대련: 목숨을 걸지 않는 싸움이라 서로 힘을 덜어 낸다 (한 방에 끝나지 않게)
    if (b.pvp && target.kind === 'player' && !pure) dmg = Math.max(1, Math.round(dmg * 0.35));
    target.hp = Math.max(0, target.hp - dmg);
    this.pop(target, `-${dmg}`, target.kind === 'player' ? 'hurt' : 'dmg');
    if (target.kind === 'boss' && target.disguised) {
      target.disguised = false;
      for (const t of [].concat(this.def.disguise?.unmask || `${target.name}의 정체가 드러났다!`)) this.later(t);
      this.narrate(this.def.disguise?.unmask || `${target.name}의 정체가 드러났다!`);
      this.pop(target, '정체 발각!', 'ko');
    }
    // 죽지 않는 보스: 쓰러져도 다시 일어난다
    if (target.kind === 'boss' && this.def.immortal && target.hp === 0) {
      const im = this.def.immortal;
      target.hp = Math.round(target.maxHp * (im.heal ?? 1));
      b.revived = (b.revived || 0) + 1;
      const said = b.revived === 1 ? (im.text || '쓰러졌던 적이 다시 일어난다.') : (im.again || im.text || '다시 일어난다.');
      for (const t of [].concat(said)) this.later(t);
      this.narrate(said);
      this.pop(target, '부활', 'ko');
      return dmg;
    }
    if (target.hp === 0 && !target.dead) {
      this.pop(target, target.kind === 'player' ? '쓰러짐' : target.kind === 'object' ? '파괴!' : '격파!', 'ko');
      target.dead = true;
      if (target.kind === 'player' && b.pvp) {
        // 대련: 절대 죽지 않는다. 잠깐 기절할 뿐
        target.hp = 0;
        target.down = true;
      } else if (target.kind === 'player' && this.def.nonLethal) {
        // 대련: 쓰러져도 죽지 않는다. 결계가 마지막 일격을 막는다.
        target.hp = 0;
        target.down = true;
        this.later(this.def.downText ? this.def.downText.replaceAll('{name}', target.name) : `${target.name}이(가) 쓰러졌다. 결계가 마지막 일격을 막는다.`);
      } else if (target.kind === 'player') {
        this.later(`${target.name}이(가) 숨을 거뒀다.`);
        this.host.playerDied(target.id);
      } else if (target.kind === 'object') {
        target.seen = true;
        this.later(`¶${target.name}이(가) 부서졌다.`);
        const ob = target.onBreak || {};
        const boss = this.unit('boss');
        for (const t of [].concat(ob.text || [])) this.later(`¶${String(t).replace(/^→\s*/, '')}`);
        if (ob.text) this.narrate(ob.text);
        if (ob.bossDef) boss.def += ob.bossDef;
        if (ob.bossHit) boss.hit += ob.bossHit;
        if (target.anchor && !b.units.some((o) => o.anchor && !o.dead)) this.later(`¶${(this.def.anchorBroken || '보스를 지키던 힘이 사라졌다!').replace(/^→\s*/, '')}`);
      } else this.later(`${target.name}이(가) 쓰러졌다.`);
    }
    if (target.kind === 'boss' && !target.dead) this.checkPhase(target);
    return dmg;
  }

  checkPhase(boss) {
    const b = this.b;
    (this.def.phases || []).forEach((ph, i) => {
      if (b.phaseDone[i] || boss.hp / boss.maxHp > ph.at) return;
      b.phaseDone[i] = true;
      for (const t of [].concat(ph.text || [])) this.desc(t);
      if (ph.text) this.narrate(ph.text);
      if (ph.pattern) { b.pattern = ph.pattern; b.patternIdx = 0; }
      if (ph.hit) boss.hit += ph.hit;
      if (ph.def) boss.def += ph.def;
      if (ph.move) boss.move = ph.move;
      if (ph.range) boss.range = ph.range;
    });
  }

  async useSkill(u, p, target, cellLabel) {
    const sk = skillOf(p.char);
    if (p.uniqueLeft > 0) p.uniqueLeft -= 1;
    else if (p.mp >= 2) p.mp -= 2;
    else return this.line(`${u.name}: 스킬 횟수와 MP가 모두 부족하다.`);
    const tag = `${u.name}의 「${p.char.skillName}」(${sk.name})`;
    const pw = u.power;
    const allyAt = (c) => this.allyAt(u, c);
    const range = sk.range + (u.eqRange || 0); // 장비의 사거리 보정
    const inRange = (c) => c && dist(u, c) <= range;

    let tgtUnit = null;
    if (sk.target === 'self') tgtUnit = u;
    else if (sk.target === 'ally') {
      tgtUnit = allyAt(target);
      if (!tgtUnit || !inRange(tgtUnit)) return this.line(`${tag}: ${cellLabel || '?'}에 사거리 ${range}칸 안의 아군이 없다. 스킬 무효.`);
    } else if (sk.target === 'enemy') {
      tgtUnit = this.foeAt(u, target);
      if (!tgtUnit || !inRange(tgtUnit)) return this.line(`${tag}: ${cellLabel || '?'}에 사거리 ${range}칸 안의 적이 없다. 스킬 무효.`);
    } else if (sk.target === 'cell') {
      if (!inRange(target)) return this.line(`${tag}: ${cellLabel || '?'}은(는) 사거리 ${range}칸 밖. 스킬 무효.`);
    }
    const heal = async (x, base) => {
      const h = Math.round(((await this.roll(6)) + base) * pw);
      x.hp = Math.min(x.maxHp, x.hp + h);
      this.pop(x, `+${h}`, 'heal');
      return h;
    };
    const weakMult = (enemy) => ((enemy.weak || []).includes(p.char.skillType) ? 1.5 : 1);

    switch (sk.fx) {
      case 'strike': {
        this.line(`${tag}!`);
        if (tgtUnit.kind === 'minion' && !tgtUnit.elite) { await this.sweep(u, range, { mult: sk.mult, label: sk.name }); break; }
        await this.attack(u, tgtUnit, { mult: sk.mult * weakMult(tgtUnit), sure: sk.sure, label: sk.name });
        if (sk.root && !tgtUnit.dead) { tgtUnit.status.root = 2; this.line(`→ ${tgtUnit.name}이(가) 묶였다. 한 턴 동안 움직이지 못한다.`); }
        break;
      }
      case 'multi':
        this.line(`${tag}!`);
        for (let i = 0; i < sk.hits && !tgtUnit.dead; i++) await this.attack(u, tgtUnit, { mult: weakMult(tgtUnit), label: `${i + 1}연격` });
        break;
      case 'charge': {
        // 적 옆 칸으로 이동한 뒤 공격
        const spots = [];
        for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) {
          const x = tgtUnit.x + dx, y = tgtUnit.y + dy;
          if ((dx || dy) && x >= 0 && y >= 0 && x < 9 && y < 9 && this.occupancy(x, y) < 2) spots.push({ x, y });
        }
        spots.sort((a, c) => dist(u, a) - dist(u, c));
        if (spots[0]) { u.x = spots[0].x; u.y = spots[0].y; }
        this.line(`${tag}! ${cellName(u.x, u.y)}까지 돌진.`);
        await this.attack(u, tgtUnit, { mult: sk.mult * weakMult(tgtUnit), label: sk.name });
        u.status.taunt = 2;
        break;
      }
      case 'drain': {
        this.line(`${tag}!`);
        const d = await this.attack(u, tgtUnit, { mult: sk.mult * weakMult(tgtUnit), label: sk.name });
        if (d) { const h = Math.round(d / 2); u.hp = Math.min(u.maxHp, u.hp + h); this.pop(u, `+${h}`, 'heal'); this.line(`→ ${u.name} HP +${h}`); }
        break;
      }
      case 'blast': {
        const cells = areaCells('square', target, sk.area);
        const hit = this.living('enemy').filter((e) => cells.includes(cellName(e.x, e.y)));
        this.line(`${tag}! ${cellLabel} 중심 폭발.`);
        if (!hit.length) this.line('→ 범위 안에 적이 없었다.');
        for (const e of hit) {
          const dmg = this.damage(e, Math.round(((await this.roll(6)) + u.main) * pw * sk.mult * weakMult(e) * this.dmgMod(u)));
          this.line(`→ ${e.name}에게 ${dmg} 피해. HP ${e.hp}/${e.maxHp}`);
        }
        break;
      }
      case 'aura':
        u.status.guard = sk.turns;
        u.status.aura = sk.turns;
        this.line(`${tag}! 원소가 몸을 감싼다. 받는 피해 절반, 붙은 적에게 반격.`);
        break;
      case 'guard':
        u.status.guard = sk.turns;
        if (sk.taunt) u.status.taunt = sk.turns;
        this.line(`${tag}! ${sk.turns}턴 동안 받는 피해 절반.${sk.taunt ? ' 적의 시선이 쏠린다.' : ''}`);
        break;
      case 'guardArea': {
        const cells = areaCells('square', u, sk.area);
        for (const x of this.living('party')) if (cells.includes(cellName(x.x, x.y))) x.status.guard = 1;
        u.status.taunt = 1;
        this.line(`${tag}! 주변 아군이 다음 턴까지 받는 피해 절반.`);
        break;
      }
      case 'heal': {
        if (sk.dash && tgtUnit.id !== u.id) {
          for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) {
            const x = tgtUnit.x + dx, y = tgtUnit.y + dy;
            if (x >= 0 && y >= 0 && x < 9 && y < 9 && this.occupancy(x, y) < 2 && (u.x !== tgtUnit.x || u.y !== tgtUnit.y)) { u.x = x; u.y = y; dx = 2; break; }
          }
        }
        const h = await heal(tgtUnit, sk.base);
        this.line(`${tag}! ${tgtUnit.name} HP +${h}.`);
        if (sk.extra === 'guard') tgtUnit.status.guard = 1;
        if (sk.extra === 'reveal') { for (const x of this.living('party')) x.status.evade = Math.max(x.status.evade || 0, 0); this.b.revealed = true; this.line('→ 적의 다음 공격이 손에 잡힐 듯 보인다. 아군 회피 +5.'); }
        break;
      }
      case 'healArea': {
        const cells = areaCells('square', sk.target === 'self' ? u : target, sk.area);
        const hit = this.living('party').filter((x) => cells.includes(cellName(x.x, x.y)));
        this.line(`${tag}!`);
        for (const x of hit) { const h = await heal(x, sk.base); this.line(`→ ${x.name} HP +${h}`); }
        if (!hit.length) this.line('→ 범위 안에 아군이 없었다.');
        break;
      }
      case 'empower':
        tgtUnit.status.empower = { mult: sk.mult, reach: sk.reach || 0 };
        this.line(`${tag}! ${tgtUnit.name}의 다음 공격 피해 ${sk.mult}배${sk.reach ? `, 사거리 +${sk.reach}` : ''}.`);
        break;
      case 'haste':
        tgtUnit.status.haste = 1;
        this.pop(tgtUnit, '가속', 'buff');
        this.line(`${tag}! ${tgtUnit.name}의 다음 턴 이동 +3, 행동 1회 추가.`);
        break;
      case 'evade':
        u.status.evade = 1;
        u.status.taunt = 1;
        this.line(`${tag}! 다음 적 공격을 전부 읽어 낸다.`);
        break;
      case 'mark':
        tgtUnit.status.mark = sk.turns + 1;
        this.pop(tgtUnit, '표적', 'buff');
        this.line(`${tag}! ${tgtUnit.name}을(를) 표적으로 지정. 명중 +4, 피해 1.5배.`);
        break;
      case 'shield': {
        const amt = Math.round(sk.base * 2 * pw);
        tgtUnit.status.shield = (tgtUnit.status.shield || 0) + amt;
        this.pop(tgtUnit, `보호막 ${amt}`, 'buff');
        this.line(`${tag}! ${tgtUnit.name}에게 보호막 ${amt}.`);
        break;
      }
      case 'seal':
        tgtUnit.status.seal = sk.turns + 1;
        this.pop(tgtUnit, '봉쇄', 'buff');
        this.line(`${tag}! ${tgtUnit.name}이(가) 묶였다. 이동 불가, 명중 -4.`);
        break;
      default:
    }
  }

  // ---------- 필살기 (전투마다 정해진 횟수) ----------
  // blast: 적 하나에 반드시 맞는 폭발 피해. 들어간 피해의 일부(recoil)를 자신이 받는다 (체력 1은 남는다).
  // boon: 맵 위의 누구에게든 (자신, 동료, 적) 한 턴 동안 강한 강화(buff) 또는 약화(debuff)
  async useUlt(u, p, target, cellLabel, mode) {
    const ult = p.char.ult;
    if (!ult || !(u.ultLeft > 0)) return this.line(`${u.name}: 필살기를 더 쓸 수 없다.`);
    const tag = `${u.name}의 필살기 「${ult.name}」`;
    // 필살기를 쓰면 두 사람 화면에 컷인이 뜬다 (UI가 cutin.id가 바뀐 것을 보고 띄운다)
    const countUse = () => {
      const v = this.host.s.players[u.id].vars; v.ultUsed = (v.ultUsed || 0) + 1;
      this.b.cutin = { id: (this.b.cutin?.id || 0) + 1, who: u.name, charId: p.charId, name: ult.name, kind: ult.kind === 'blast' ? 'blast' : mode === 'debuff' ? 'debuff' : 'buff', line: ult.cut || ult.line || '', at: Date.now() };
    };
    const here = target ? this.living().filter((x) => x.x === target.x && x.y === target.y && (x.kind !== 'object' || x.seen)) : [];
    if (ult.kind === 'blast') {
      const enemy = here.find((x) => this.foe(u, x));
      if (!enemy) return this.line(`${tag}: ${cellLabel || '?'}에 적이 없다. 무효 (횟수는 남는다).`);
      const reachU = (ult.range ?? 5) + (u.eqRange || 0);
      if (dist(u, enemy) > reachU) return this.line(`${tag}: ${cellLabel}까지 ${dist(u, enemy)}칸. 사거리 ${reachU}칸 밖이라 무효 (횟수는 남는다).`);
      u.ultLeft -= 1;
      countUse();
      this.pop(u, `「${ult.name}」`, 'skill');
      let base = 0;
      for (let i = 0; i < (ult.dice ?? 2); i++) base += await this.roll(6);
      const raw = Math.round((base + u.main) * u.power * (ult.mult ?? 1.8) * this.dmgMod(u) * ((enemy.weak || []).includes(p.char.skillType) ? 1.5 : 1));
      const hpBefore = enemy.hp;
      const dealt = this.damage(enemy, raw);
      this.mark(`${tag}! ${enemy.label || enemy.name}에게 ${dealt} 피해 (필중). HP ${enemy.hp}/${enemy.maxHp}`);
      if (ult.line) this.desc(ult.line.replaceAll('{me}', u.name));
      // 반동은 적이 실제로 잃은 체력 기준 (막타로 쓰면 반동이 줄어든다)
      // 반동: 실제로 들어간 피해의 1/3, 단 최대체력의 절반을 넘지 않는다
      const back = Math.max(1, Math.min(Math.floor(u.maxHp / 2), Math.round(Math.min(dealt, hpBefore) * (ult.recoil ?? 1 / 3))));
      const before = u.hp;
      u.hp = Math.max(1, u.hp - back);
      this.pop(u, `-${before - u.hp}`, 'hurt');
      this.line(`→ 반동. ${u.name}이(가) ${before - u.hp} 피해를 받았다. HP ${u.hp}/${u.maxHp}${u.hp === 1 ? ' (간신히 버텼다)' : ''}`);
      return;
    }
    if (ult.kind === 'boon') {
      const debuff = mode === 'debuff';
      const tgt = debuff ? (here.find((x) => this.foe(u, x)) || here[0]) : (here.find((x) => !this.foe(u, x)) || here[0]);
      if (!tgt) return this.line(`${tag}: ${cellLabel || '?'}에 대상이 없다. 무효 (횟수는 남는다).`);
      if (dist(u, tgt) > (ult.range ?? 9) + (u.eqRange || 0)) return this.line(`${tag}: 사거리 ${(ult.range ?? 9) + (u.eqRange || 0)}칸 밖이라 무효 (횟수는 남는다).`);
      u.ultLeft -= 1;
      countUse();
      this.pop(u, `「${ult.name}」`, 'skill');
      const who = tgt.id === u.id ? '자신' : (tgt.label || this.nm(tgt));
      if (debuff) {
        delete tgt.status.boon;
        tgt.status.bane = 2;
        this.pop(tgt, '약화!', 'buff');
        this.mark(`${tag} · 약화! ${who}: 한 턴 동안 명중 -6, 방어 -6, 주는 피해 절반, 움직일 수 없다.`);
      } else {
        delete tgt.status.bane;
        tgt.status.boon = 2;
        this.pop(tgt, '강화!', 'buff');
        this.mark(`${tag} · 강화! ${who}: 한 턴 동안 명중 +6, 방어 +6, 주는 피해 2배.`);
      }
    }
  }

  // ---------- 적 행동 ----------

  aggroTarget(e) {
    const party = this.living('party');
    const taunter = party.find((x) => x.status.taunt);
    if (taunter) return taunter;
    return party.slice().sort((a, c) => dist(e, a) - dist(e, c) || a.hp - c.hp)[0];
  }

  stepToward(e, target, steps) {
    if (e.status.root || e.status.seal || e.status.bane) return;
    for (let i = 0; i < steps; i++) {
      if (dist(e, target) <= e.range) return;
      let best = null;
      for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) {
        const x = e.x + dx, y = e.y + dy;
        if ((!dx && !dy) || x < 0 || y < 0 || x >= 9 || y >= 9) continue;
        const need = e.kind === 'boss' ? 0 : 1;
        if (this.occupancy(x, y) > need) continue;
        if (this.living().some((o) => o !== e && o.x === x && o.y === y && (o.kind === 'boss' || e.kind === 'boss'))) continue;
        const d = dist({ x, y }, target);
        if (!best || d < best.d) best = { x, y, d };
      }
      if (!best || best.d >= dist(e, target)) return;
      e.x = best.x;
      e.y = best.y;
    }
  }

  declareIntent(boss) {
    const b = this.b;
    const pat = b.pattern[b.patternIdx % b.pattern.length];
    b.patternIdx += 1;
    const target = this.aggroTarget(boss);
    const intent = { ...pat, cells: [] };
    if (pat.shape && target) {
      const center = pat.from === 'self' ? boss : target;
      intent.cells = areaCells(pat.shape, center, pat.r ?? 1);
      intent.center = cellName(center.x, center.y);
    }
    b.intent = intent;
    if (b.revealed) b.revealed = false;
  }

  async enemyAct(e) {
    const b = this.b;
    if (e.kind === 'boss') this.announce(e, b.intent?.text || '공격');
    if (e.kind === 'minion') {
      const t = this.aggroTarget(e);
      if (!t) return;
      const before = cellName(e.x, e.y);
      this.stepToward(e, t, e.move);
      if (before !== cellName(e.x, e.y)) this.line(`${e.name}: ${before} → ${cellName(e.x, e.y)} 이동.`);
      if (dist(e, t) <= e.range) await this.enemyHit(e, t, 1, 'def');
      else this.line(`${e.name}: 아직 닿지 않는다.`);
      return;
    }
    // 보스: 예고한 행동을 실행하고 다음 행동을 예고한다.
    const it = b.intent;
    const mult = e.status.charged ? 2 : 1;
    if (it.type === 'charge') {
      e.status.charged = true;
      this.line(`${this.nm(e)}: ${it.text}`);
    } else if (it.shape) {
      this.line(`${this.nm(e)}: ${it.text}${it.shape === 'all' ? '' : ` (${it.center} 중심)`}`);
      delete e.status.charged;
      const victims = this.living('party').filter((x) => it.cells.includes(cellName(x.x, x.y)));
      if (!victims.length) this.line('→ 범위 안에 아무도 없었다. 모두 피했다!');
      for (const v of victims) await this.enemyHit(e, v, mult, it.save || 'def');
    } else {
      const t = this.aggroTarget(e);
      const before = cellName(e.x, e.y);
      this.stepToward(e, t, e.move);
      if (before !== cellName(e.x, e.y)) this.line(e.disguised ? '무언가가 사이에 섞여 자리를 옮겼다.' : `${e.name}: ${before} → ${cellName(e.x, e.y)} 이동.`);
      if (t && dist(e, t) <= e.range) {
        this.line(`${this.nm(e)}: ${it.text}`);
        delete e.status.charged;
        await this.enemyHit(e, t, mult, 'def');
      } else this.line(`${this.nm(e)}: 공격이 닿지 않았다.`);
    }
    // 원소 갑주: 붙어 있는 적에게 반격 피해
    for (const x of this.living('party')) {
      if (x.status.aura && dist(x, e) <= 1 && !e.dead) {
        const d = this.damage(e, Math.round(((await this.roll(6)) + x.main) * x.power * 0.6));
        this.line(`→ ${x.name}의 원소 갑주가 ${e.name}에게 ${d} 피해.`);
      }
    }
    if (!e.dead) this.declareIntent(e);
  }

  async enemyHit(e, v, mult, save) {
    if (v.status.evade) {
      this.pop(v, '회피', 'miss');
      this.line(`→ ${v.name}: 예측대로 피했다.`);
      return;
    }
    const die = await this.roll(20);
    const hitB = e.hit - (e.status.seal ? 4 : 0) + this.hitMod(e);
    const total = die + hitB;
    const defense = (save === 'mdef' ? v.mdef : v.def) + (this.b.revealed ? 5 : 0) + this.defMod(v);
    if (die === 1 || (die !== 20 && total < defense)) {
      this.pop(v, '회피', 'miss');
      this.line(`→ ${v.name}: ${this.nm(e)}의 공격 ${total} vs ${save === 'mdef' ? '정신 ' : ''}방어 ${defense} → 피했다`);
      return;
    }
    let dmg = 0;
    for (let i = 0; i < e.dmgN; i++) dmg += await this.roll(6);
    dmg = Math.round((dmg + e.dmgPlus) * e.scale * mult * this.dmgMod(e));
    if (v.status.guard) dmg = Math.ceil(dmg / 2);
    if (v.status.shield) {
      const ab = Math.min(v.status.shield, dmg);
      v.status.shield -= ab;
      dmg -= ab;
      if (v.status.shield <= 0) delete v.status.shield;
      if (ab) this.line(`→ 보호막이 ${ab} 흡수.`);
    }
    this.damage(v, dmg);
    this.line(`→ ${v.name}: ${this.nm(e)}의 공격 ${total} vs ${save === 'mdef' ? '정신 ' : ''}방어 ${defense} → ${dmg} 피해. HP ${v.hp}/${v.maxHp}`);
  }
}
