// 탑 진행 엔진. 방장 브라우저가 게임 상태를 들고 있고, 바뀔 때마다 참가자에게 보낸다.
// 장면(이야기/선택) → 보스 전투 → 층 클리어 → 야영지(매점, 승급) → 다음 층.
import { GRADES, GRADE_ORDER, STATS, STAT_KEYS, SKILL_TYPES, derive } from './rules.js';
import { seededRandom } from './dice.js';

export const ROLES = ['host', 'guest'];
export const other = (role) => (role === 'host' ? 'guest' : 'host');
export const LAST_FLOOR = 3;

const FORCE_PENALTY = 2;
const HELP_BONUS = 2;
export const SHOP = {
  potion: { name: '회복약', price: 2, desc: '전투 중 HP 2d6 회복 (파티 공용)' },
  ether: { name: '마력석', price: 2, desc: '산 사람의 MP를 모두 회복' },
  stone: { name: '각성의 돌', price: 5, desc: '산 사람의 주 능력치 +1 (최대치 무시)' },
};

// ---------- 조건 ----------

export function meets(cond, c, flags = {}) {
  if (!cond) return true;
  if (cond.any) return cond.any.some((sub) => meets(sub, c, flags));
  if (cond.flag && !flags[cond.flag]) return false;
  if (cond.noFlag && flags[cond.noFlag]) return false;
  if (!c) return !(cond.gradeMin || cond.position || cond.skillType || cond.ageMin || cond.ageMax || cond.statMin);
  if (cond.gradeMin && GRADE_ORDER.indexOf(c.grade) < GRADE_ORDER.indexOf(cond.gradeMin)) return false;
  if (cond.position && c.position !== cond.position) return false;
  if (cond.skillType && c.skillType !== cond.skillType) return false;
  if (cond.ageMin && c.age < cond.ageMin) return false;
  if (cond.ageMax && c.age > cond.ageMax) return false;
  if (cond.statMin) {
    for (const [k, v] of Object.entries(cond.statMin)) if ((c.stats[k] ?? 0) < v) return false;
  }
  return true;
}

export const visibleChoices = (scene, c, flags) => (scene.choices || []).filter((ch) => meets(ch.if, c, flags));
export const privateViews = (scene, c, flags) => (scene.views || []).filter((v) => meets(v.if, c, flags)).map((v) => v.text);

export function checkLabel(choice) {
  if (!choice.stat) return '판정 없음';
  return `${STATS[choice.stat].name} 판정 · 난이도 ${choice.dc}`;
}

// 대사 한 줄의 {me} {partner} {bio} 등을 보는 사람 기준으로 바꾼다.
export function fillText(text, s, me) {
  const mine = s.players[me].char;
  const theirs = s.players[other(me)].char;
  return String(text)
    .replaceAll('{me}', mine.name)
    .replaceAll('{partner}', theirs.name)
    .replaceAll('{bio}', mine.bio || '평범한 사람')
    .replaceAll('{ability}', mine.abilityName)
    .replaceAll('{skill}', mine.skillName)
    .replaceAll('{p1}', s.players.host.char.name)
    .replaceAll('{p2}', s.players.guest.char.name);
}

// ---------- 방장 쪽 진행기 ----------

export class GameHost {
  // loadFloor(n): 층 데이터를 돌려주는 함수. chars: {host, guest}. publish: 상태를 알리는 함수
  constructor(loadFloor, chars, dice, publish) {
    this.loadFloor = loadFloor;
    this.dice = dice;
    this.publish = publish;
    this.rollCount = 0;
    this.busy = false;
    const players = {};
    for (const r of ROLES) players[r] = this.makePlayer(chars[r]);
    this.s = {
      floor: 1,
      phase: 'starting',
      order: [],
      idx: -1,
      players,
      stones: 0,
      potions: 1,
      flags: {},
      picks: { host: null, guest: null },
      result: null,
      next: { host: false, guest: false },
      battle: null,
      camp: null,
      log: [],
      notice: '',
      toast: null,
    };
  }

  makePlayer(char) {
    const c = structuredClone(char);
    const d = derive(c);
    return { char: c, hp: d.maxHp, maxHp: d.maxHp, mp: d.maxMp, maxMp: d.maxMp, uniqueLeft: d.uniqueUses, titles: [] };
  }

  refreshDerived(r) {
    const p = this.s.players[r];
    const d = derive(p.char);
    p.maxHp = d.maxHp;
    p.maxMp = d.maxMp;
    p.hp = Math.min(p.hp, p.maxHp);
    p.mp = Math.min(p.mp, p.maxMp);
  }

  emit() {
    this.publish(structuredClone(this.s));
    this.s.toast = null;
  }

  log(text) {
    this.s.log.push(text);
    if (this.s.log.length > 80) this.s.log.shift();
  }

  toast(text) {
    this.s.toast = { id: `${Date.now()}-${Math.random()}`, text };
    this.log(text);
  }

  grantTitle(role, title) {
    const p = this.s.players[role];
    if (p.titles.includes(title)) return;
    p.titles.push(title);
    this.toast(`[탑의 목소리] ${p.char.name}에게 칭호 「${title}」이(가) 주어졌다.`);
  }

  async roll(sides) {
    this.rollCount += 1;
    return this.dice.roll(`r${this.rollCount}`, sides);
  }

  get fl() {
    return this.floorData;
  }

  async start() {
    await this.enterFloor(1);
  }

  async enterFloor(n) {
    this.s.phase = 'starting';
    this.s.floor = n;
    this.s.battle = null;
    this.s.camp = null;
    this.emit();
    this.floorData = await this.loadFloor(n);
    for (const r of ROLES) this.s.players[r].uniqueLeft = derive(this.s.players[r].char).uniqueUses;
    // 공동 주사위 하나로 이번 층의 장면 순서를 정한다.
    const rand = seededRandom(await this.roll(1_000_000_000));
    const order = [];
    for (const entry of this.fl.flow) {
      if (typeof entry === 'string') order.push({ id: entry });
      else if (entry.from) {
        const ids = entry.from.slice();
        for (let i = ids.length - 1; i > 0; i--) {
          const j = Math.floor(rand() * (i + 1));
          [ids[i], ids[j]] = [ids[j], ids[i]];
        }
        for (const id of ids.slice(0, entry.pick)) order.push({ id });
      } else order.push({ id: entry.scene, if: entry.if });
    }
    this.s.order = order;
    this.s.idx = -1;
    this.log(`── ${n}층 「${this.fl.world}」 ──`);
    this.advance();
  }

  scene() {
    return this.fl.scenes.find((sc) => sc.id === this.s.order[this.s.idx]?.id);
  }

  alive() {
    return ROLES.filter((r) => this.s.players[r].hp > 0);
  }

  act(role, a) {
    if (!ROLES.includes(role) || !a || typeof a !== 'object' || this.busy) return;
    switch (a.type) {
      case 'next': return this.onNext(role);
      case 'pick': return this.onPick(role, a);
      case 'battle': return this.onBattleAction(role, a);
      case 'buy': return this.onBuy(role, a.item);
      case 'retry': return this.onRetry();
      default:
    }
  }

  // ---------- 장면 진행 ----------

  onNext(role) {
    if (!['scene', 'result', 'battle-intro', 'battle-result', 'clear', 'camp', 'over'].includes(this.s.phase)) return;
    this.s.next[role] = true;
    if (!ROLES.every((r) => this.s.next[r])) return this.emit();
    this.s.next = { host: false, guest: false };
    const ph = this.s.phase;
    if (ph === 'battle-intro') return this.startBattle();
    if (ph === 'battle-result') return this.afterBattleRound();
    if (ph === 'clear') return this.openCamp();
    if (ph === 'camp') return this.leaveCamp();
    if (ph === 'over') return this.onRetry();
    this.advance();
  }

  advance() {
    this.s.picks = { host: null, guest: null };
    this.s.result = null;
    this.s.notice = '';
    if (this.alive().length === 0) {
      this.s.phase = 'over';
      this.log('파티가 전멸했다.');
      return this.emit();
    }
    // 조건이 맞지 않는 장면은 건너뛴다.
    do {
      this.s.idx += 1;
    } while (this.s.idx < this.s.order.length && !meets(this.s.order[this.s.idx].if, null, this.s.flags));

    if (this.s.idx >= this.s.order.length) {
      this.s.phase = 'battle-intro';
      this.log(`${this.fl.boss.name} 출현.`);
      return this.emit();
    }
    const sc = this.scene();
    this.s.phase = sc.type === 'story' ? 'scene' : 'choose';
    if (sc.type === 'story') this.applyEffects(null, sc.effects);
    this.log(`장면: ${sc.title}`);
    this.emit();
  }

  onPick(role, a) {
    if (this.s.phase !== 'choose') return;
    const sc = this.scene();
    const me = this.s.players[role];
    if (me.hp <= 0) return;
    const choice = visibleChoices(sc, me.char, this.s.flags).find((ch) => ch.id === a.choice);
    if (!choice) return;
    const force = Boolean(a.force) && sc.mode !== 'each';
    if (force && this.s.picks[other(role)]?.force) return;
    this.s.picks[role] = { choice: choice.id, force };
    this.tryResolve();
  }

  tryResolve() {
    const sc = this.scene();
    const alive = this.alive();
    const picks = this.s.picks;
    let plan = null;

    if (sc.mode === 'each') {
      if (alive.every((r) => picks[r])) plan = alive.map((r) => ({ role: r, choiceId: picks[r].choice }));
    } else {
      const forcer = alive.find((r) => picks[r]?.force);
      if (forcer) {
        plan = [{ role: forcer, choiceId: picks[forcer].choice, force: true }];
        this.log(`${this.s.players[forcer].char.name}이(가) 상의를 무시하고 행동을 강행했다.`);
      } else if (alive.every((r) => picks[r])) {
        const ids = new Set(alive.map((r) => picks[r].choice));
        if (ids.size === 1) {
          const choiceId = picks[alive[0]].choice;
          const choice = sc.choices.find((ch) => ch.id === choiceId);
          const score = (r) => (choice.stat ? this.s.players[r].char.stats[choice.stat] + GRADES[this.s.players[r].char.grade].bonus : 0);
          const actor = alive.reduce((x, y) => (score(y) > score(x) ? y : x));
          plan = [{ role: actor, choiceId, help: alive.length > 1 }];
        } else {
          this.s.notice = '의견이 갈렸다. 한쪽이 선택을 바꾸거나, 강행할 수 있다.';
        }
      }
    }
    if (!plan) return this.emit();
    this.resolve(plan);
  }

  async resolve(plan) {
    this.busy = true;
    const sc = this.scene();
    this.s.phase = 'rolling';
    this.s.notice = '';
    this.s.result = { rolls: plan.map((p) => ({ role: p.role, choiceId: p.choiceId, pending: true })) };
    this.emit();

    const rolls = [];
    for (const p of plan) {
      const choice = sc.choices.find((ch) => ch.id === p.choiceId);
      const pl = this.s.players[p.role];
      const roll = { role: p.role, choiceId: choice.id, label: choice.label, help: Boolean(p.help), force: Boolean(p.force) };
      if (!choice.stat) {
        roll.outcome = 'success';
      } else {
        const die = await this.roll(20);
        const statVal = pl.char.stats[choice.stat];
        const grade = GRADES[pl.char.grade].bonus;
        const total = die + statVal + grade + (p.help ? HELP_BONUS : 0) - (p.force ? FORCE_PENALTY : 0);
        Object.assign(roll, { stat: choice.stat, die, statVal, grade, total, dc: choice.dc });
        if (die === 20) roll.outcome = 'crit';
        else if (die === 1) roll.outcome = 'critFail';
        else roll.outcome = total >= choice.dc ? 'success' : 'fail';
      }
      roll.effect = this.applyOutcome(p.role, choice, roll.outcome);
      rolls.push(roll);
    }
    this.s.result = { rolls };
    this.s.phase = 'result';
    this.busy = false;
    this.emit();
  }

  applyOutcome(role, choice, outcome) {
    const res = choice.results;
    let r;
    if (outcome === 'crit') r = { ...res.success, stones: (res.success.stones || 0) + 1 };
    else if (outcome === 'critFail') r = res.critFail ? { ...res.critFail } : { ...res.fail, hp: (res.fail.hp || 0) - 2 };
    else r = { ...(outcome === 'success' ? res.success : res.fail) };
    this.applyEffects(role, r);
    if (outcome === 'crit') this.grantTitle(role, '주사위의 총아');
    const name = this.s.players[role].char.name;
    const word = { crit: '대성공', success: '성공', fail: '실패', critFail: '대실패' }[outcome];
    this.log(`${name}: ${choice.label.replace(/^\[[^\]]+\]\s*/, '')} → ${word}`);
    return { text: r.text, lines: r.lines || null, hp: r.hp || 0, mp: r.mp || 0, stones: r.stones || 0, party: r.target === 'party' || !role };
  }

  // 효과: hp, mp, stones, potions, flag, title, target('actor'|'party')
  applyEffects(role, r) {
    if (!r) return;
    const targets = r.target === 'party' || !role ? this.alive() : [role];
    for (const t of targets) {
      const p = this.s.players[t];
      if (r.hp) p.hp = Math.max(0, Math.min(p.maxHp, p.hp + r.hp));
      if (r.mp) p.mp = Math.max(0, Math.min(p.maxMp, p.mp + r.mp));
      if (p.hp === 0) this.log(`${p.char.name}이(가) 쓰러졌다.`);
    }
    if (r.stones) this.s.stones = Math.max(0, this.s.stones + r.stones);
    if (r.potions) this.s.potions += r.potions;
    if (r.flag) this.s.flags[r.flag] = true;
    if (r.title) for (const t of role ? [role] : ROLES) this.grantTitle(t, r.title);
  }

  // ---------- 전투 ----------

  async startBattle() {
    this.busy = true;
    const b = this.fl.boss;
    this.s.battle = {
      name: b.name,
      hp: b.hp,
      maxHp: b.hp,
      def: b.def,
      atk: b.atk,
      dmg: b.dmg,
      weak: b.weak || [],
      pattern: b.pattern,
      patternIdx: 0,
      round: 1,
      charged: false,
      order: [],
      actions: { host: null, guest: null },
      lines: [],
      intent: null,
      initiative: {},
    };
    // 장면에서 얻은 단서가 보스를 약하게 만든다.
    const notes = [];
    for (const [flag, mod] of Object.entries(b.flagMods || {})) {
      if (!this.s.flags[flag]) continue;
      const bt = this.s.battle;
      if (mod.hp) { bt.hp += mod.hp; bt.maxHp += mod.hp; }
      if (mod.def) bt.def += mod.def;
      if (mod.atk) bt.atk += mod.atk;
      notes.push(mod.note);
    }
    this.s.battle.mods = notes;
    this.s.phase = 'battle-rolling';
    this.emit();
    // 선제 판정: d20 + 감각
    const init = {};
    for (const r of this.alive()) init[r] = (await this.roll(20)) + this.s.players[r].char.stats.sense;
    this.s.battle.initiative = init;
    this.s.battle.order = Object.keys(init).sort((x, y) => init[y] - init[x]);
    this.s.battle.lines = [`선제 판정: ${this.s.battle.order.map((r) => `${this.s.players[r].char.name} ${init[r]}`).join(', ')}`];
    this.s.battle.intent = this.currentIntent();
    this.s.phase = 'battle';
    this.busy = false;
    this.emit();
  }

  currentIntent() {
    const b = this.s.battle;
    return b.pattern[b.patternIdx % b.pattern.length];
  }

  onBattleAction(role, a) {
    if (this.s.phase !== 'battle') return;
    const p = this.s.players[role];
    if (p.hp <= 0) return;
    const partner = this.s.players[other(role)];
    const ok = {
      attack: true,
      skill: p.uniqueLeft > 0 || p.mp >= 2,
      defend: true,
      item: this.s.potions > 0,
      combo: partner.hp > 0,
      revive: partner.hp <= 0,
    };
    if (!ok[a.action]) return;
    this.s.battle.actions[role] = { action: a.action };
    if (this.alive().every((r) => this.s.battle.actions[r])) this.resolveRound();
    else this.emit();
  }

  async resolveRound() {
    this.busy = true;
    const b = this.s.battle;
    this.s.phase = 'battle-rolling';
    b.lines = [];
    this.emit();

    const fx = { half: new Set(), foresee: false, barrier: false, cover: null };
    const acts = b.actions;
    const name = (r) => this.s.players[r].char.name;
    const comboBoth = this.alive().length === 2 && ROLES.every((r) => acts[r]?.action === 'combo');
    let comboDamage = 0;

    // 방어와 결계는 먼저 적용된다.
    for (const r of b.order) {
      const act = acts[r];
      if (!act || this.s.players[r].hp <= 0) continue;
      if (act.action === 'defend') {
        fx.half.add(r);
        if (this.s.players[r].char.position === 'tank' && this.s.players[other(r)].hp > 0) fx.cover = r;
        b.lines.push(`${name(r)}: 방어 자세. ${fx.cover === r ? '동료 앞을 막아선다.' : '받는 피해가 절반이 된다.'}`);
      }
    }

    for (const r of b.order) {
      const act = acts[r];
      const p = this.s.players[r];
      if (!act || p.hp <= 0 || act.action === 'defend') continue;
      if (b.hp <= 0) break;
      const stat = p.char.stats;
      const gb = GRADES[p.char.grade].bonus;

      if (act.action === 'attack' || act.action === 'combo') {
        const dmg = await this.attackRoll(r, 1);
        if (act.action === 'combo' && comboBoth) {
          comboDamage += dmg;
        } else {
          if (act.action === 'combo') b.lines.push(`${name(r)}: 연계 신호를 보냈지만 동료가 받지 못했다. 일반 공격으로.`);
          this.damageEnemy(dmg);
        }
      } else if (act.action === 'skill') {
        const useMp = p.uniqueLeft <= 0;
        if (useMp) p.mp -= 2;
        else p.uniqueLeft -= 1;
        const st = p.char.skillType;
        const tag = `${name(r)}의 「${p.char.skillName}」!`;
        const weak = b.weak.includes(st);
        if (st === 'strengthen') {
          b.lines.push(`${tag} 근육이 터질 듯 부풀어 오른다.`);
          this.damageEnemy(await this.attackRoll(r, weak ? 4 : 2));
        } else if (st === 'element') {
          const d = (await this.roll(6)) + stat.mind + gb;
          const dmg = weak ? d * 2 : d;
          b.lines.push(`${tag} 이능이 폭발하며 ${dmg}의 피해${weak ? ' (약점!)' : ''}.`);
          this.damageEnemy(dmg);
        } else if (st === 'speed') {
          b.lines.push(`${tag} 잔상이 남을 만큼 빠르다.`);
          this.damageEnemy(await this.attackRoll(r, weak ? 2 : 1));
          if (b.hp > 0) this.damageEnemy(await this.attackRoll(r, weak ? 2 : 1));
        } else if (st === 'sensing') {
          fx.foresee = true;
          b.lines.push(`${tag} 적의 움직임이 한 박자 먼저 보인다. 이번 라운드 적의 공격을 모두 피한다.`);
          if (weak) this.damageEnemy(await this.attackRoll(r, 2));
        } else if (st === 'healing') {
          const target = this.s.players[other(r)].hp > 0 && this.s.players[other(r)].hp / this.s.players[other(r)].maxHp < p.hp / p.maxHp ? other(r) : r;
          const heal = (await this.roll(6)) + (await this.roll(6)) + gb;
          const t = this.s.players[target];
          t.hp = Math.min(t.maxHp, t.hp + heal);
          b.lines.push(`${tag} ${t.char.name}의 상처가 아문다. HP +${heal}.`);
        } else if (st === 'barrier') {
          fx.barrier = true;
          b.lines.push(`${tag} 반투명한 막이 파티를 감싼다. 이번 라운드 받는 피해 절반.`);
        }
        if (useMp) b.lines.push(`(고유 스킬 횟수를 다 써서 MP 2를 대신 썼다)`);
      } else if (act.action === 'item') {
        this.s.potions -= 1;
        const heal = (await this.roll(6)) + (await this.roll(6));
        const target = this.s.players[other(r)].hp > 0 && this.s.players[other(r)].hp < p.hp ? other(r) : r;
        const t = this.s.players[target];
        t.hp = Math.min(t.maxHp, t.hp + heal);
        b.lines.push(`${name(r)}: 회복약을 ${target === r ? '들이켰다' : `${t.char.name}에게 먹였다`}. HP +${heal}.`);
      } else if (act.action === 'revive') {
        const t = this.s.players[other(r)];
        if (t.hp <= 0) {
          t.hp = 1;
          b.lines.push(`${name(r)}: 쓰러진 ${t.char.name}을(를) 일으켜 세웠다. HP 1.`);
        }
      }
    }

    if (comboBoth && b.hp > 0) {
      const total = Math.round(comboDamage * 1.5);
      b.lines.push(`연계 공격! 두 사람의 공격이 겹쳐 ${total}의 피해.`);
      this.damageEnemy(total);
      if (total > 0) for (const r of ROLES) this.grantTitle(r, '호흡이 맞는 파트너');
    }

    if (b.hp <= 0) {
      b.hp = 0;
      b.lines.push(`${b.name}이(가) 쓰러졌다!`);
    } else {
      await this.enemyTurn(fx);
    }

    b.actions = { host: null, guest: null };
    this.s.phase = 'battle-result';
    this.busy = false;
    this.emit();
  }

  // 공격 판정. 명중하면 피해를 돌려준다.
  async attackRoll(r, mult) {
    const p = this.s.players[r];
    const b = this.s.battle;
    const st = p.char.stats;
    const melee = ['tank', 'dealer'].includes(p.char.position);
    const hitStat = melee ? st.str : st.agi;
    const gb = GRADES[p.char.grade].bonus;
    const die = await this.roll(20);
    const total = die + hitStat + gb;
    const main = st[SKILL_TYPES[p.char.skillType].stat];
    const name = p.char.name;
    if (die === 1 || (die !== 20 && total < b.def)) {
      b.lines.push(`${name}: ${melee ? '공격' : '원거리 공격'} d20 ${die} + ${hitStat + gb} = ${total} → 빗나감 (방어도 ${b.def})`);
      return 0;
    }
    let dmg = ((await this.roll(6)) + main + gb) * mult;
    if (die === 20) {
      dmg *= 2;
      this.grantTitle(r, '일격필살');
    }
    b.lines.push(`${name}: d20 ${die} + ${hitStat + gb} = ${total} → ${die === 20 ? '치명타! ' : '명중, '}${dmg}의 피해`);
    return dmg;
  }

  damageEnemy(dmg) {
    this.s.battle.hp = Math.max(0, this.s.battle.hp - dmg);
  }

  async enemyTurn(fx) {
    const b = this.s.battle;
    const intent = this.currentIntent();
    b.patternIdx += 1;
    const alive = this.alive();
    const front = alive.filter((r) => ['tank', 'dealer'].includes(this.s.players[r].char.position));

    if (intent.type === 'charge') {
      b.charged = true;
      b.lines.push(`${b.name}: ${intent.text}`);
    } else {
      let targets;
      if (intent.type === 'aoe') targets = alive;
      else {
        const pool = front.length ? front : alive;
        targets = [pool[(await this.roll(pool.length)) - 1]];
      }
      if (fx.cover && targets.includes(other(fx.cover)) && this.s.players[fx.cover].hp > 0) {
        targets = targets.filter((t) => t !== other(fx.cover));
        if (!targets.includes(fx.cover)) targets.push(fx.cover);
        b.lines.push(`${this.s.players[fx.cover].char.name}이(가) 동료 대신 공격을 받아 낸다!`);
      }
      b.lines.push(`${b.name}: ${intent.text}`);
      const mult = b.charged ? 2 : 1;
      b.charged = false;
      for (const t of targets) {
        const p = this.s.players[t];
        if (fx.foresee) {
          b.lines.push(`→ ${p.char.name}: 예지한 대로 몸을 비켰다.`);
          continue;
        }
        const evStat = intent.type === 'mind' ? 'mind' : 'agi';
        const die = await this.roll(20);
        const total = die + p.char.stats[evStat] + GRADES[p.char.grade].bonus;
        if (die === 20 || (die !== 1 && total >= b.atk)) {
          b.lines.push(`→ ${p.char.name}: ${STATS[evStat].name} 회피 ${total} (공격값 ${b.atk}) → 피했다`);
          continue;
        }
        let dmg = 0;
        const [n, plus] = b.dmg;
        for (let i = 0; i < n; i++) dmg += await this.roll(6);
        dmg = (dmg + plus) * mult;
        if (fx.half.has(t)) dmg = Math.ceil(dmg / 2);
        if (fx.barrier) dmg = Math.ceil(dmg / 2);
        p.hp = Math.max(0, p.hp - dmg);
        b.lines.push(`→ ${p.char.name}: 회피 ${total} (공격값 ${b.atk}) → ${dmg}의 피해${p.hp === 0 ? '. 쓰러졌다!' : ''}`);
      }
    }
    b.intent = this.currentIntent();
  }

  afterBattleRound() {
    const b = this.s.battle;
    if (b.hp <= 0) {
      this.s.phase = 'clear';
      this.applyClearRewards();
      return this.emit();
    }
    if (this.alive().length === 0) {
      this.s.phase = 'over';
      this.log('파티가 전멸했다.');
      return this.emit();
    }
    b.round += 1;
    b.lines = [];
    this.s.phase = 'battle';
    this.emit();
  }

  applyClearRewards() {
    const reward = this.fl.boss.reward || 3;
    this.s.stones += reward;
    this.log(`${this.fl.boss.name} 처치. 마석 +${reward}.`);
    this.s.clearInfo = { stones: reward, promotions: [] };
    for (const r of ROLES) {
      const p = this.s.players[r];
      if (p.hp <= 0) p.hp = 1;
      const oldGrade = p.char.grade;
      const gi = GRADE_ORDER.indexOf(oldGrade);
      if (gi < GRADE_ORDER.length - 1) {
        const ng = GRADE_ORDER[gi + 1];
        const gained = GRADES[ng].points - GRADES[oldGrade].points;
        p.char.grade = ng;
        const added = this.addStatPoints(p.char, gained, GRADES[ng].max);
        this.s.clearInfo.promotions.push({ role: r, from: oldGrade, to: ng, added });
      } else {
        const added = this.addStatPoints(p.char, 1, 99);
        p.char.bonusHp = (p.char.bonusHp || 0) + 3;
        this.s.clearInfo.promotions.push({ role: r, from: 'S', to: 'S', added });
      }
      this.refreshDerived(r);
      this.log(`${p.char.name}: ${oldGrade}급 → ${p.char.grade}급`);
    }
    if (this.fl.boss.title) for (const r of ROLES) this.grantTitle(r, this.fl.boss.title);
  }

  // 늘어난 포인트를 주 능력치부터 채운다.
  addStatPoints(c, n, max) {
    const main = SKILL_TYPES[c.skillType].stat;
    const order = [main, ...STAT_KEYS.filter((k) => k !== main).sort((a, b) => c.stats[a] - c.stats[b])];
    const added = {};
    let left = n;
    while (left > 0) {
      const k = order.find((key) => c.stats[key] < max);
      if (!k) break;
      c.stats[k] += 1;
      added[k] = (added[k] || 0) + 1;
      left -= 1;
      order.push(order.shift());
    }
    return added;
  }

  // ---------- 야영지 ----------

  openCamp() {
    for (const r of ROLES) {
      const p = this.s.players[r];
      p.hp = p.maxHp;
      p.mp = p.maxMp;
    }
    this.s.phase = this.s.floor >= LAST_FLOOR ? 'end' : 'camp';
    this.s.camp = { bought: [] };
    this.log(this.s.phase === 'end' ? '데모의 마지막 층을 돌파했다.' : '야영지에서 몸을 추슬렀다. HP와 MP가 모두 회복됐다.');
    this.emit();
  }

  onBuy(role, item) {
    if (this.s.phase !== 'camp') return;
    const it = SHOP[item];
    if (!it || this.s.stones < it.price) return;
    const p = this.s.players[role];
    this.s.stones -= it.price;
    if (item === 'potion') this.s.potions += 1;
    if (item === 'ether') p.mp = p.maxMp;
    if (item === 'stone') {
      const k = SKILL_TYPES[p.char.skillType].stat;
      p.char.stats[k] += 1;
      this.refreshDerived(role);
      p.hp = p.maxHp;
      p.mp = p.maxMp;
    }
    this.s.camp.bought.push(`${p.char.name}: ${it.name}`);
    this.log(`${p.char.name}이(가) ${it.name}을(를) 샀다.`);
    this.emit();
  }

  leaveCamp() {
    this.enterFloor(this.s.floor + 1);
  }

  onRetry() {
    if (this.s.phase !== 'over') return;
    // 이 층 처음부터 다시. HP와 MP는 모두 회복.
    for (const r of ROLES) {
      const p = this.s.players[r];
      p.hp = p.maxHp;
      p.mp = p.maxMp;
    }
    this.s.next = { host: false, guest: false };
    this.log('[탑의 목소리] 패배는 기록되었다. 다시 오르라.');
    this.enterFloor(this.s.floor);
  }
}
