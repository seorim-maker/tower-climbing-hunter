// 스토리 진행과 판정. 방장 브라우저가 게임 상태를 들고 있고, 바뀔 때마다 참가자에게 보낸다.
import { GRADES, GRADE_ORDER, STATS, derive } from './rules.js';
import { seededRandom } from './dice.js';

export const ROLES = ['host', 'guest'];
export const other = (role) => (role === 'host' ? 'guest' : 'host');

const FORCE_PENALTY = 2;
const HELP_BONUS = 2;

// ---------- 조건 ----------

// 조건 하나가 캐릭터에 맞는지 본다. 조건이 없으면 항상 참.
export function meets(cond, c) {
  if (!cond) return true;
  if (cond.any) return cond.any.some((sub) => meets(sub, c));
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

export const visibleChoices = (scene, c) => scene.choices.filter((ch) => meets(ch.if, c));
export const privateViews = (scene, c) => (scene.views || []).filter((v) => meets(v.if, c)).map((v) => v.text);

export function checkLabel(choice) {
  if (!choice.stat) return '판정 없음';
  return `${STATS[choice.stat].name} 판정 · 난이도 ${choice.dc}`;
}

// ---------- 방장 쪽 진행기 ----------

export class GameHost {
  // floor: 층 데이터, chars: {host, guest}, dice: SharedDice, publish: 상태를 화면과 참가자에게 알리는 함수
  constructor(floor, chars, dice, publish) {
    this.floor = floor;
    this.dice = dice;
    this.publish = publish;
    this.rollCount = 0;
    const players = {};
    for (const r of ROLES) {
      const d = derive(chars[r]);
      players[r] = { char: chars[r], hp: d.maxHp, maxHp: d.maxHp, mp: d.maxMp, maxMp: d.maxMp };
    }
    this.s = {
      floor: floor.floor,
      phase: 'starting',
      order: [],
      idx: -1,
      players,
      stones: 0,
      picks: { host: null, guest: null },
      result: null,
      next: { host: false, guest: false },
      log: [],
      notice: '',
    };
  }

  emit() {
    this.publish(structuredClone(this.s));
  }

  log(text) {
    this.s.log.push(text);
    if (this.s.log.length > 60) this.s.log.shift();
  }

  async start() {
    this.emit();
    const seed = await this.dice.roll('seed', 1_000_000_000);
    const rand = seededRandom(seed);
    const ids = this.floor.scenes.map((sc) => sc.id);
    for (let i = ids.length - 1; i > 0; i--) {
      const j = Math.floor(rand() * (i + 1));
      [ids[i], ids[j]] = [ids[j], ids[i]];
    }
    this.s.order = ids.slice(0, this.floor.pick);
    this.s.phase = 'intro';
    this.log(`${this.floor.floor}층 「${this.floor.world}」에 들어섰다.`);
    this.emit();
  }

  scene() {
    return this.floor.scenes.find((sc) => sc.id === this.s.order[this.s.idx]);
  }

  alive() {
    return ROLES.filter((r) => this.s.players[r].hp > 0);
  }

  act(role, a) {
    if (!ROLES.includes(role) || !a || typeof a !== 'object') return;
    if (a.type === 'next') return this.onNext(role);
    if (a.type === 'pick') return this.onPick(role, a);
  }

  onNext(role) {
    if (!['intro', 'result'].includes(this.s.phase)) return;
    this.s.next[role] = true;
    if (ROLES.every((r) => this.s.next[r])) this.advance();
    else this.emit();
  }

  advance() {
    this.s.next = { host: false, guest: false };
    this.s.picks = { host: null, guest: null };
    this.s.result = null;
    this.s.notice = '';
    if (this.alive().length === 0) {
      this.s.phase = 'over';
      this.log('파티가 전멸했다. 1층 로비로 튕겨 나간다.');
    } else if (this.s.idx + 1 >= this.s.order.length) {
      this.s.phase = 'boss';
      this.log(`${this.floor.boss.name}이(가) 깨어났다.`);
    } else {
      this.s.idx += 1;
      this.s.phase = 'choose';
      this.log(`장면: ${this.scene().title}`);
    }
    this.emit();
  }

  onPick(role, a) {
    if (this.s.phase !== 'choose') return;
    const sc = this.scene();
    const me = this.s.players[role];
    if (me.hp <= 0) return;
    const choice = visibleChoices(sc, me.char).find((ch) => ch.id === a.choice);
    if (!choice) return;
    const force = Boolean(a.force) && sc.mode !== 'each';
    if (force && this.s.picks[other(role)]?.force) return; // 먼저 강행한 쪽이 우선
    this.s.picks[role] = { choice: choice.id, force };
    this.tryResolve();
  }

  tryResolve() {
    const sc = this.scene();
    const alive = this.alive();
    const picks = this.s.picks;
    let plan = null; // [{role, choiceId, help, force}]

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
          // 같은 선택이면 그 능력치가 더 높은 사람이 굴리고 동료가 돕는다.
          const score = (r) => (choice.stat ? this.s.players[r].char.stats[choice.stat] + GRADES[this.s.players[r].char.grade].bonus : 0);
          const actor = alive.reduce((a, b) => (score(b) > score(a) ? b : a));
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
        this.rollCount += 1;
        const die = await this.dice.roll(`r${this.rollCount}`, 20);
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
    this.emit();
  }

  applyOutcome(role, choice, outcome) {
    const res = choice.results;
    let r;
    if (outcome === 'crit') r = { ...res.success, stones: (res.success.stones || 0) + 1, crit: true };
    else if (outcome === 'critFail') r = res.critFail ? { ...res.critFail } : { ...res.fail, hp: (res.fail.hp || 0) - 2 };
    else r = { ...(outcome === 'success' ? res.success : res.fail) };

    const targets = r.target === 'party' ? this.alive() : [role];
    for (const t of targets) {
      const p = this.s.players[t];
      if (r.hp) p.hp = Math.max(0, Math.min(p.maxHp, p.hp + r.hp));
      if (r.mp) p.mp = Math.max(0, Math.min(p.maxMp, p.mp + r.mp));
      if (p.hp === 0) this.log(`${p.char.name}이(가) 쓰러졌다.`);
    }
    if (r.stones) this.s.stones += r.stones;

    const name = this.s.players[role].char.name;
    const word = { crit: '대성공', success: '성공', fail: '실패', critFail: '대실패' }[outcome];
    this.log(`${name}: ${choice.label.replace(/^\[[^\]]+\]\s*/, '')} → ${word}`);
    return { text: r.text, hp: r.hp || 0, mp: r.mp || 0, stones: r.stones || 0, party: r.target === 'party' };
  }
}
