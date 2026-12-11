// 탑 진행 엔진. 방장 브라우저가 게임 상태를 들고 있고, 바뀔 때마다 참가자에게 보낸다.
// 장면(이야기/선택) → 보스 전투 → 층 클리어 → 야영지(매점) → 다음 층. 죽으면 끝.
import { GRADES, GRADE_ORDER, STATS, derive } from './rules.js';
import { seededRandom } from './dice.js';
import { Battle } from './battle.js';

export const ROLES = ['host', 'guest'];
export const other = (role) => (role === 'host' ? 'guest' : 'host');
export const LAST_FLOOR = 3;

const FORCE_PENALTY = 2;
const HELP_BONUS = 2;
export const SHOP = {
  potion: { name: '회복약', price: 2, desc: '전투 중 HP 2d6 회복 (파티 공용)' },
  ether: { name: '마력석', price: 2, desc: '산 사람의 MP를 모두 회복' },
};

// ---------- 조건 ----------

export function meets(cond, c, flags = {}) {
  if (!cond) return true;
  if (cond.any) return cond.any.some((sub) => meets(sub, c, flags));
  if (cond.flag && !flags[cond.flag]) return false;
  if (cond.noFlag && flags[cond.noFlag]) return false;
  if (cond.seat && flags.__seat !== cond.seat) return false;
  if (!c) return !(cond.gradeMin || cond.position || cond.skillType || cond.ageMin || cond.ageMax || cond.statMin);
  if (cond.gradeMin && GRADE_ORDER.indexOf(c.grade) < GRADE_ORDER.indexOf(cond.gradeMin)) return false;
  if (cond.gradeMax && GRADE_ORDER.indexOf(c.grade) > GRADE_ORDER.indexOf(cond.gradeMax)) return false;
  if (cond.position && c.position !== cond.position) return false;
  if (cond.skillType && c.skillType !== cond.skillType) return false;
  if (cond.ageMin && c.age < cond.ageMin) return false;
  if (cond.ageMax && c.age > cond.ageMax) return false;
  if (cond.statMin) {
    for (const [k, v] of Object.entries(cond.statMin)) if ((c.stats[k] ?? 0) < v) return false;
  }
  return true;
}

// 보는 사람 기준의 조건 문맥 (플래그 + 이번 층에서 맡은 자리 a/b)
export const ctxFor = (s, role) => ({ ...s.flags, __seat: s.seats?.[role] });
// 갈라지는 장면이면 내 자리(a/b)의 장면을 돌려준다.
export const partFor = (scene, s, role) => (scene.mode === 'split' ? scene.parts[s.seats?.[role] || 'a'] : scene);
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
    return { char: c, hp: d.maxHp, maxHp: d.maxHp, mp: d.maxMp, maxMp: d.maxMp, uniqueLeft: d.uniqueUses, forceLeft: 2, dead: false, titles: [] };
  }

  emit() {
    this.publish(structuredClone(this.s));
    this.s.toast = null;
  }

  // to를 주면 그 사람에게만 보이는 기록 (흩어진 장면의 행동은 동료에게 숨긴다)
  log(text, to) {
    this.s.log.push(to ? { t: text, to } : text);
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
    for (const r of ROLES) {
      this.s.players[r].uniqueLeft = derive(this.s.players[r].char).uniqueUses;
      this.s.players[r].forceLeft = 2;
    }
    // 공동 주사위 하나로 이번 층의 장면 순서를 정한다.
    const rand = seededRandom(await this.roll(1_000_000_000));
    // 갈라지는 장면에서 누가 어느 쪽으로 가는지 (a/b)
    const swap = rand() < 0.5;
    this.s.seats = { host: swap ? 'b' : 'a', guest: swap ? 'a' : 'b' };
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
      case 'b-move':
      case 'b-act':
      case 'b-end': return this.onBattleAction(role, a);
      case 'buy': return this.onBuy(role, a.item);
      default:
    }
  }

  // ---------- 장면 진행 ----------

  onNext(role) {
    if (!['scene', 'result', 'battle-intro', 'clear', 'camp'].includes(this.s.phase)) return;
    this.s.next[role] = true;
    if (!ROLES.every((r) => this.s.next[r] || this.s.players[r].dead)) return this.emit();
    this.s.next = { host: false, guest: false };
    const ph = this.s.phase;
    if (ph === 'battle-intro') return this.startBattle();
    if (ph === 'clear') return this.openCamp();
    if (ph === 'camp') return this.leaveCamp();
    this.advance();
  }

  advance() {
    this.s.picks = { host: null, guest: null };
    this.s.result = null;
    this.s.notice = '';
    if (this.alive().length === 0) {
      this.s.phase = 'over';
      this.log('파티 전원 사망.');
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
    const part = partFor(sc, this.s, role);
    const together = sc.mode !== 'each' && sc.mode !== 'split';
    // 동료만 떠올린 방법이라도, 동료가 고른 것이면 따를 수 있다.
    const choice = visibleChoices(part, me.char, ctxFor(this.s, role)).find((ch) => ch.id === a.choice)
      || (together && this.s.picks[other(role)]?.choice === a.choice ? (part.choices || []).find((ch) => ch.id === a.choice) : null);
    if (!choice) return;
    let force = Boolean(a.force) && together;
    if (force && (me.forceLeft <= 0 || this.s.picks[other(role)]?.force)) force = false;
    this.s.picks[role] = { choice: choice.id, force };
    this.tryResolve();
  }

  tryResolve() {
    const sc = this.scene();
    const alive = this.alive();
    const picks = this.s.picks;
    let plan = null;

    if (sc.mode === 'each' || sc.mode === 'split') {
      if (alive.every((r) => picks[r])) plan = alive.map((r) => ({ role: r, choiceId: picks[r].choice }));
    } else {
      const forcer = alive.find((r) => picks[r]?.force);
      if (forcer) {
        this.s.players[forcer].forceLeft -= 1;
        plan = [{ role: forcer, choiceId: picks[forcer].choice, force: true }];
        this.log(`${this.s.players[forcer].char.name}이(가) 상의를 무시하고 행동을 강행했다. (이번 층 남은 강행 ${this.s.players[forcer].forceLeft}회)`);
      } else if (alive.every((r) => picks[r])) {
        const ids = new Set(alive.map((r) => picks[r].choice));
        if (ids.size === 1) {
          const choiceId = picks[alive[0]].choice;
          const choice = sc.choices.find((ch) => ch.id === choiceId);
          const score = (r) => (choice.stat ? this.s.players[r].char.stats[choice.stat] + GRADES[this.s.players[r].char.grade].bonus : 0);
          const able = alive.filter((r) => meets(choice.if, this.s.players[r].char, ctxFor(this.s, r)));
          const actor = (able.length ? able : alive).reduce((x, y) => (score(y) > score(x) ? y : x));
          plan = [{ role: actor, choiceId, help: alive.length > 1 && Boolean(choice.stat) }];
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
      const choice = partFor(sc, this.s, p.role).choices.find((ch) => ch.id === p.choiceId);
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
    this.log(`${name}: ${fillText(choice.label.replace(/^\[[^\]]+\]\s*/, ''), this.s, role)} → ${word}`, this.scene()?.mode === 'split' ? role : undefined);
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
      if (p.hp === 0 && !p.dead) {
        p.dead = true;
        this.log(`${p.char.name} 사망.`);
        this.toast(`${p.char.name}이(가) 숨을 거뒀다.`);
      }
    }
    if (r.stones) this.s.stones = Math.max(0, this.s.stones + r.stones);
    if (r.potions) this.s.potions += r.potions;
    if (r.flag) this.s.flags[r.flag] = true;
    if (r.title) for (const t of role ? [role] : ROLES) this.grantTitle(t, r.title);
  }

  // ---------- 전투 (마스레이드) ----------

  async startBattle() {
    this.busy = true;
    this.s.phase = 'battle-enemy';
    this.emit();
    this.battleEngine = new Battle(this);
    try {
      await this.battleEngine.setup(this.fl.boss, this.s.flags);
    } finally {
      this.busy = false;
    }
  }

  async onBattleAction(role, a) {
    if (this.s.phase !== 'battle' || !this.battleEngine) return;
    await this.battleEngine.playerAct(role, a);
  }

  battleEnded(result) {
    if (result === 'win') {
      this.s.phase = 'clear';
      this.applyClearRewards();
    } else {
      this.s.phase = 'over';
      this.log('파티 전원 사망.');
    }
    this.emit();
  }

  playerDied(role) {
    const p = this.s.players[role];
    p.hp = 0;
    p.dead = true;
    this.log(`${p.char.name} 사망.`);
  }

  applyClearRewards() {
    const reward = this.fl.boss.reward || 3;
    this.s.stones += reward;
    this.log(`${this.fl.boss.name} 토벌. 마석 +${reward}.`);
    this.s.clearInfo = { stones: reward };
    if (this.fl.boss.title) for (const r of this.alive()) this.grantTitle(r, this.fl.boss.title);
  }

  // ---------- 야영지 ----------

  openCamp() {
    for (const r of this.alive()) {
      const p = this.s.players[r];
      p.hp = p.maxHp;
      p.mp = p.maxMp;
    }
    this.s.phase = this.s.floor >= LAST_FLOOR ? 'end' : 'camp';
    this.s.camp = { bought: [] };
    this.log(this.s.phase === 'end' ? '데모의 마지막 층을 돌파했다.' : '야영지에서 하룻밤을 보냈다. 살아 있는 자의 HP와 MP가 모두 회복됐다.');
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
    this.s.camp.bought.push(`${p.char.name}: ${it.name}`);
    this.log(`${p.char.name}이(가) ${it.name}을(를) 샀다.`);
    this.emit();
  }

  leaveCamp() {
    this.enterFloor(this.s.floor + 1);
  }
}
