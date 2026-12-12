// 탑 진행 엔진 (2판). 방장 브라우저가 상태를 들고 있고, 바뀔 때마다 참가자에게 보낸다.
//
// 캐릭터마다 자기 길(노드)을 따라 따로 진행한다.
// - 혼자 있는 장면: 내가 고르면 바로 다음으로 넘어간다. 동료를 기다리지 않는다.
// - 함께 있는 장면(joint): 둘 다 그 장면에 도착해야 시작하고, 둘 다 넘겨야 끝난다.
//   선택은 기본적으로 '각자'(서로 다른 곳을 살피고 각자 결과를 받음)이고,
//   갈등 장면(mode: agree)에서만 의견을 맞추거나 강행해야 한다.
// - 대화(talk): NPC에게 직접 쓴 말로 말을 건다. 핵심어와 건넨 물건으로 반응하고, 설득할 수 있다.
// - 기록: 각자 본 장면, 고른 행동, 직접 쓴 대사가 일지에 쌓이고, 층(챕터)이 끝날 때 한 장으로 묶인다.
import { GRADES, STATS, derive } from './rules.js';
import { Battle } from './battle.js';

export const ROLES = ['host', 'guest'];
export const other = (role) => (role === 'host' ? 'guest' : 'host');

const FORCE_PENALTY = 2;
const HELP_BONUS = 2;
const PAGE_BREAK = '---';

// ---------- 조건 ----------
// ctx: { flags, know, items, charId, char }
export function meets(cond, ctx) {
  if (!cond) return true;
  if (cond.any && !cond.any.some((sub) => meets(sub, ctx))) return false;
  if (cond.all && !cond.all.every((sub) => meets(sub, ctx))) return false;
  if (cond.flag && !ctx.flags?.[cond.flag]) return false;
  if (cond.noFlag && ctx.flags?.[cond.noFlag]) return false;
  if (cond.know && !ctx.know?.[cond.know]) return false;
  if (cond.noKnow && ctx.know?.[cond.noKnow]) return false;
  if (cond.item && !(ctx.items?.[cond.item] > 0)) return false;
  if (cond.noItem && ctx.items?.[cond.noItem] > 0) return false;
  if (cond.varMin) for (const [k, v] of Object.entries(cond.varMin)) if ((ctx.vars?.[k] ?? 0) < v) return false;
  if (cond.varMax) for (const [k, v] of Object.entries(cond.varMax)) if ((ctx.vars?.[k] ?? 0) > v) return false;
  if (cond.char && ctx.charId !== cond.char) return false;
  if (cond.partnerDead && !ctx.partnerDead) return false;
  if (cond.partnerAlive && ctx.partnerDead) return false;
  if (cond.statMin && ctx.char) {
    for (const [k, v] of Object.entries(cond.statMin)) if ((ctx.char.stats[k] ?? 0) < v) return false;
  }
  return true;
}

export function ctxFor(s, role) {
  const p = s.players[role];
  return { flags: s.flags, know: p.know, items: p.items, vars: p.vars || {}, charId: p.charId, char: p.char, partnerDead: s.players[other(role)].dead };
}

// 두 사람 중 누구라도 아는 것 (전투 보정 등)
export function ctxUnion(s) {
  const alive = ROLES.filter((r) => !s.players[r].dead);
  const know = {};
  const items = {};
  const vars = {};
  for (const r of alive) {
    Object.assign(know, s.players[r].know);
    for (const [k, v] of Object.entries(s.players[r].items)) items[k] = (items[k] || 0) + v;
    for (const [k, v] of Object.entries(s.players[r].vars || {})) vars[k] = Math.max(vars[k] ?? -Infinity, v);
  }
  return { flags: s.flags, know, items, vars };
}

export function checkLabel(choice) {
  if (!choice.stat) return '';
  return `${STATS[choice.stat].name} 판정 · 난이도 ${choice.dc}`;
}

// {me} {partner} 등을 보는 사람 기준으로 바꾼다.
export function fillText(text, s, me) {
  const mine = s.players[me]?.char;
  const theirs = s.players[other(me)]?.char;
  return String(text ?? '')
    .replaceAll('{me}', mine?.name ?? '')
    .replaceAll('{partner}', theirs?.name ?? '')
    .replaceAll('{ability}', mine?.abilityName ?? '')
    .replaceAll('{skill}', mine?.skillName ?? '');
}

const norm = (t) => String(t || '').replace(/\s+/g, '').toLowerCase();

// 노드의 본문 + 조건이 맞는 묘사를 페이지 배열로 만든다. (각 페이지는 문자열/대사 객체 배열)
export function pagesOf(lines, views, ctx) {
  const pages = [[]];
  for (const item of lines || []) {
    if (item === PAGE_BREAK) pages.push([]);
    else pages.at(-1).push(item);
  }
  for (const v of views || []) {
    if (!meets(v.if, ctx)) continue;
    const i = Math.min(v.page ?? pages.length - 1, pages.length - 1);
    if (Number.isInteger(v.line)) pages[i].splice(v.line, 0, v.text);
    else pages[i].push(v.text);
  }
  return pages.filter((pg) => pg.length);
}

// 지금 장면에서 쓸 수 있는 힌트 (장면 힌트가 없으면 층 전체 힌트). 없으면 null
// node.hint: 문자열 | [문자열 또는 {if, text}] | {if, text, dc}
export const HINT_DC = 15;
export function hintFor(ch, nodeId, ctx) {
  const node = ch.nodes[nodeId];
  if (!node) return null;
  const pick = (h) => {
    if (!h) return null;
    if (typeof h === 'string') return { text: [h] };
    if (Array.isArray(h)) {
      const lines = h.filter((x) => typeof x === 'string' || meets(x.if, ctx)).map((x) => (typeof x === 'string' ? x : x.text));
      return lines.length ? { text: lines } : null;
    }
    if (h.if && !meets(h.if, ctx)) return null;
    return { text: [].concat(h.text), dc: h.dc };
  };
  const own = pick(node.hint);
  if (own) return { ...own, dc: own.dc ?? node.hintDc };
  const chap = node.chap ? ch.chapters?.[node.chap] : null;
  for (const h of chap?.hints || []) if (meets(h.if, ctx)) return { text: [].concat(h.text), dc: h.dc };
  return null;
}

// 흩어지기 배치가 끝났는가: 살아 있는 사람이 모두 골랐고, 혼자 가는 자리는 겹치지 않으며, 함께 가는 자리(both)는 모두가 골랐다
export function assignReady(node, claims, alive) {
  if (!alive.length || !alive.every((r) => claims[r])) return false;
  const picked = alive.map((r) => claims[r]);
  for (const id of new Set(picked)) {
    const sl = (node.slots || []).find((x) => x.id === id);
    if (!sl) return false;
    const n = picked.filter((x) => x === id).length;
    if (sl.both ? n !== alive.length : n > 1) return false;
  }
  return true;
}

// 저장된 상태에서 두 사람의 자리(방장/참가자)를 맞바꾼다
export function swapRoles(value) {
  const sw = (x) => (x === 'host' ? 'guest' : x === 'guest' ? 'host' : x);
  const walk = (v) => {
    if (Array.isArray(v)) return v.map(walk);
    if (v && typeof v === 'object') {
      const out = {};
      for (const [k, x] of Object.entries(v)) out[sw(k)] = walk(x);
      return out;
    }
    return sw(v);
  };
  return walk(value);
}

// ---------- 방장 쪽 진행기 ----------

export class GameHost {
  // chapter: 챕터 데이터, chars: {host, guest} 캐릭터 데이터, dice: 공동 주사위, publish: 상태 알리기
  constructor(chapter, chars, dice, publish) {
    this.ch = chapter;
    this.dice = dice;
    this.publish = publish;
    this.rollCount = 0;
    this.queue = Promise.resolve();
    const players = {};
    for (const r of ROLES) players[r] = this.makePlayer(chars[r]);
    this.s = {
      ver: 2,
      chapter: chapter.id,
      players,
      flags: {},
      joint: null,
      battle: null,
      phase: null, // 전투 중에만 'battle' | 'battle-enemy'
      log: [],
      toast: null,
      over: null, // 'dead' | 'clear'
      chat: [], // 폰 메시지 (이어하기 때도 남는다)
    };
  }

  makePlayer(c) {
    const char = structuredClone(c);
    const d = derive(char);
    return {
      charId: char.id, char,
      hp: d.maxHp, maxHp: d.maxHp, mp: d.maxMp, maxMp: d.maxMp,
      uniqueLeft: d.uniqueUses, forceLeft: 2, dead: false, titles: [],
      items: { ...(char.items || {}) }, know: {},
      at: null, stage: 'read', result: null,
      journal: [], records: [], secrets: [],
      talk: {}, said: 0, vars: {}, codeTries: {}, codeMsg: null, hints: {},
    };
  }

  emit() {
    this.publish(structuredClone(this.s));
    this.s.toast = null;
  }

  log(text) {
    this.s.log.push(text);
    if (this.s.log.length > 80) this.s.log.shift();
  }

  toast(text, to) {
    this.s.toast = { id: `${Date.now()}-${Math.random()}`, text, to: to || null };
  }

  grantTitle(role, title) {
    const p = this.s.players[role];
    if (p.titles.includes(title)) return;
    p.titles.push(title);
    this.journal(role, { k: 'sys', t: `칭호 「${title}」을(를) 얻었다.` });
    this.toast(`칭호 「${title}」`, role);
  }

  async roll(sides) {
    this.rollCount += 1;
    return this.dice.roll(`r${this.rollCount}`, sides);
  }

  node(id) {
    return this.ch.nodes[id];
  }

  chapOf(id) {
    const n = this.node(id);
    return n?.chap ? this.ch.chapters?.[n.chap] : null;
  }

  recordTitle(chapId) {
    const c = this.ch.chapters?.[chapId];
    if (!c) return '기록';
    if (c.kind === 'epilogue') return `에필로그 · ${c.title}`;
    if (c.kind === 'prologue') return `프롤로그 · ${c.title}`;
    return c.kind === 'interlude' ? `막간 · ${c.title}` : `${c.floor} 「${c.title}」`;
  }

  // 지금 있는 곳에 신호가 잡히는가
  signal(role) {
    const p = this.s.players[role];
    if (!p || p.dead) return false;
    return this.node(p.at)?.signal !== false;
  }

  // ---------- 폰 메시지 ----------

  pushChat(m) {
    this.s.chat.push({ id: (this.s.chatN = (this.s.chatN || 0) + 1), ts: Date.now(), ...m });
    if (this.s.chat.length > 1000) this.s.chat.shift();
  }

  onChat(role, text, ts) {
    const t = String(text || '').trim().slice(0, 200);
    if (!t) return;
    // 두 사람 모두 신호가 있어야 간다. 실패한 메시지는 보낸 사람에게만 남는다.
    const ok = this.signal(role) && this.signal(other(role));
    this.pushChat({ from: role, text: t, ts: ts || Date.now(), fail: !ok, to: ok ? null : role });
    // 감시당하는 통신망: 금지된 말을 쓰면 게이지가 깎인다 (79층)
    const watch = this.chapOf(this.s.players[role].at)?.chatWatch;
    if (ok && watch && !this.s.players[role].dead) {
      const n = norm(t);
      const hit = (watch.words || []).find((w) => n.includes(norm(w)));
      if (hit) {
        this.applyEffects(role, { add: watch.add });
        this.pushChat({ from: 'npc', who: watch.who || '통신 관리', to: role, text: fillText(String(watch.text || '').replaceAll('{word}', hit), this.s, role), ts: (ts || Date.now()) + 1 });
      }
    }
    this.emit();
  }

  // 대기실에서 나눈 메시지를 게임 기록으로 옮긴다
  seedChat(list) {
    for (const m of list || []) this.pushChat({ from: m.from, text: m.text, ts: m.ts });
  }

  ctx(role) {
    return ctxFor(this.s, role);
  }

  alive() {
    return ROLES.filter((r) => !this.s.players[r].dead);
  }

  journal(role, entry) {
    this.s.players[role].journal.push(entry);
  }

  // 화면에 보인 글을 일지에 옮긴다 (보는 사람 기준으로 이름을 채워서)
  journalLines(role, lines) {
    for (const item of lines) {
      if (item === PAGE_BREAK) continue;
      if (typeof item === 'string') this.journal(role, { k: 'text', t: fillText(item, this.s, role) });
      else this.journal(role, { k: item.who === '탑의 목소리' ? 'sys' : 'npc', who: item.who, t: fillText(item.text, this.s, role) });
    }
  }

  // ---------- 시작 ----------

  async start() {
    for (const r of ROLES) {
      const p = this.s.players[r];
      this.enter(r, this.ch.start[p.charId]);
    }
    this.emit();
  }

  act(role, a) {
    if (!ROLES.includes(role) || !a || typeof a !== 'object') return;
    this.queue = this.queue.then(() => this.handle(role, a)).catch((err) => console.error(err));
  }

  async handle(role, a) {
    const p = this.s.players[role];
    if (this.s.over && a.type !== 'speak' && a.type !== 'chat') return;
    switch (a.type) {
      case 'go': return this.onGo(role);
      case 'choose': return this.onChoose(role, a.choice);
      case 'say': return this.onSay(role, a.text);
      case 'speak': return this.onSpeak(role, a.mode, a.text);
      case 'give': return this.onGive(role, a.item);
      case 'use': return this.onUse(role, a.item);
      case 'exit': return this.onExit(role, a.exit);
      case 'jpick': return this.onJointPick(role, a.choice, Boolean(a.force));
      case 'jgo': return this.onJointGo(role);
      case 'claim': return this.onClaim(role, a.slot);
      case 'hint': return this.onHint(role);
      case 'code': return this.onCode(role, a.text);
      case 'chat': return this.onChat(role, a.text, a.ts);
      case 'b-move':
      case 'b-act':
      case 'b-end':
        if (this.s.phase === 'battle' && this.battle && !p.dead) await this.battle.playerAct(role, a);
        return;
      default:
    }
  }

  // ---------- 노드 이동 ----------

  resolveNext(next, role) {
    if (!next) return null;
    if (typeof next === 'string') return next;
    if (Array.isArray(next)) {
      const ctx = this.ctx(role);
      return next.find((n) => meets(n.if, ctx))?.to ?? null;
    }
    if (typeof next === 'object') return this.resolveNext(next[this.s.players[role].charId], role);
    return null;
  }

  enter(role, id) {
    const p = this.s.players[role];
    const node = this.node(id);
    if (!node) throw new Error(`없는 장면: ${id}`);
    // 층(챕터)이 바뀌면 지난 층의 기록을 한 장으로 묶고, 강행 횟수를 되돌린다
    const prev = p.at ? this.node(p.at) : null;
    if (node.chap && (!prev || prev.chap !== node.chap)) {
      if (prev?.chap) this.compileRecord(role, this.recordTitle(prev.chap));
      p.forceLeft = 2;
      const chap = this.ch.chapters?.[node.chap];
      if (chap?.init) Object.assign(p.vars, chap.init);
    }
    p.at = id;
    p.result = null;
    p.carry = null;
    p.stage = 'read';
    const ctx = this.ctx(role);
    if (node.checkpoint) this.compileRecord(role, node.checkpoint);
    if (node.effects) this.applyEffects(role, node.effects);
    // 조건부 효과 (그 캐릭터만, 그 조건일 때만)
    for (const e of node.effectsIf || []) if (meets(e.if, this.ctx(role))) this.applyEffects(role, e);
    // 일지: 본문 + 조건 묘사
    if (node.title) this.journal(role, { k: 'scene', t: node.title, place: node.place || '' });
    this.journalLines(role, pagesOf(node.text, node.views, ctx).flat());
    // 은닉 정보 (각자에게만)
    for (const sec of [].concat(node.secret || [])) {
      if (!meets(sec.if, ctx) || p.secrets.some((x) => x.id === sec.id)) continue;
      p.secrets.push({ id: sec.id, title: sec.title, text: sec.text.map((t) => fillText(t, this.s, role)), at: id });
      this.journal(role, { k: 'secret', t: sec.title, body: sec.text.map((t) => fillText(t, this.s, role)) });
      this.toast(`비밀 정보: ${sec.title}`, role);
    }
    if (node.end) {
      this.compileRecord(role, node.end === true ? this.recordTitle(node.chap) : node.end);
      p.stage = 'end';
      if (this.alive().every((r) => this.s.players[r].stage === 'end')) this.s.over = 'clear';
      return;
    }
    if (node.joint || node.type === 'battle') {
      p.stage = 'wait';
      this.tryStartJoint(id);
    }
  }

  // 분기점: 지금까지의 일지를 한 장으로 묶는다
  compileRecord(role, title) {
    const p = this.s.players[role];
    const from = p.records.reduce((n, r) => n + r.count, 0);
    const count = p.journal.length - from;
    if (count <= 0) return;
    // 내용은 일지(journal)에 이미 있으므로 범위만 적어 둔다 (상태 크기를 절반으로)
    p.records.push({ title, count });
  }

  onGo(role) {
    const p = this.s.players[role];
    if (p.dead || !['read', 'result'].includes(p.stage)) return;
    const node = this.node(p.at);
    if (node.joint || node.type === 'battle') return;
    if (p.stage === 'read' && (node.choices?.length || node.type === 'say' || node.type === 'talk')) {
      // 말하기 장면은 대사를 써야 넘어간다 (빈칸이면 침묵으로 기록)
      if (node.type === 'say') this.journal(role, { k: 'choice', t: fillText(node.silent || '{me}은(는) 아무 말도 하지 않았다.', this.s, role) });
      else return;
    }
    const to = this.resolveNext((p.stage === 'result' && p.result?.to) || node.next, role);
    if (!to) return;
    this.enter(role, to);
    this.emit();
  }

  // ---------- 혼자 고르는 선택 ----------

  async onChoose(role, choiceId) {
    const p = this.s.players[role];
    if (p.dead || p.stage !== 'read') return;
    const node = this.node(p.at);
    if (node.joint) return;
    const choice = (node.choices || []).find((c) => c.id === choiceId && meets(c.if, this.ctx(role)));
    if (!choice) return;
    p.stage = 'rolling';
    this.emit();
    const r = await this.resolveChoice(role, choice, {});
    if (p.dead) { p.stage = 'dead'; return this.emit(); }
    // 고르면 바로 다음 장면으로 넘어간다. 판정과 결과 문장은 다음 장면 맨 위에 붙여 보여 준다.
    const to = this.resolveNext(r.to || node.next, role);
    if (!to) { p.result = r; p.stage = 'result'; return this.emit(); }
    this.enter(role, to);
    if (r.roll.stat || r.lines.length || r.fx.hp || r.fx.mp) p.carry = { ...r, at: to, label: r.roll.label };
    this.emit();
  }

  // 판정하고 결과를 적용한다. 결과 객체를 돌려준다 (화면용)
  async resolveChoice(role, choice, { help = false, force = false } = {}) {
    const p = this.s.players[role];
    const roll = { label: fillText(choice.label, this.s, role) };
    let outcome = 'success';
    if (choice.stat) {
      const die = await this.roll(20);
      const statVal = p.char.stats[choice.stat];
      const grade = GRADES[p.char.grade].bonus;
      const total = die + statVal + grade + (help ? HELP_BONUS : 0) - (force ? FORCE_PENALTY : 0);
      Object.assign(roll, { stat: choice.stat, die, statVal, grade, total, dc: choice.dc, help, force });
      if (die === 20) outcome = 'crit';
      else if (die === 1) outcome = 'critFail';
      else outcome = total >= choice.dc ? 'success' : 'fail';
    }
    roll.outcome = outcome;
    const res = choice.results || {};
    let r;
    if (outcome === 'crit') r = { ...(res.success || {}) };
    else if (outcome === 'critFail') r = res.critFail ? { ...res.critFail } : { ...(res.fail || res.success || {}), hp: ((res.fail || {}).hp || 0) - 2 };
    else r = { ...((outcome === 'success' ? res.success : res.fail) || res.success || {}) };
    if (choice.narr) this.journal(role, { k: 'choice', t: fillText(choice.narr, this.s, role) });
    if (roll.stat) this.journal(role, { k: 'roll', t: `${STATS[roll.stat].name} 판정 ${roll.total} / ${roll.dc} → ${{ crit: '대성공', success: '성공', fail: '실패', critFail: '대실패' }[outcome]}` });
    const lines = r.lines || (r.text ? [r.text] : []);
    this.journalLines(role, lines);
    this.applyEffects(role, r);
    if (outcome === 'crit') this.grantTitle(role, '주사위의 총아');
    // 결과에 붙은 은닉 정보
    for (const sec of [].concat(r.secret || [])) {
      if (!meets(sec.if, this.ctx(role)) || p.secrets.some((x) => x.id === sec.id)) continue;
      p.secrets.push({ id: sec.id, title: sec.title, text: sec.text.map((t) => fillText(t, this.s, role)), at: p.at });
      this.journal(role, { k: 'secret', t: sec.title, body: sec.text.map((t) => fillText(t, this.s, role)) });
      this.toast(`비밀 정보: ${sec.title}`, role);
    }
    return { roll, lines, fx: { hp: r.hp || 0, mp: r.mp || 0, item: r.item || null, vars: r.add || r.addBoth || null }, to: r.to || null, choiceId: choice.id };
  }

  // 효과: hp, mp, flag, know, item(들), take, title
  applyEffects(role, r) {
    if (!r) return;
    const p = this.s.players[role];
    // 이야기 속 부상으로는 죽지 않는다 (1은 남긴다). 목숨이 걸린 결과만 lethal로 표시한다.
    if (r.hp) p.hp = Math.min(p.maxHp, Math.max(r.lethal ? 0 : Math.min(1, p.hp), p.hp + r.hp));
    if (r.mp) p.mp = Math.max(0, Math.min(p.maxMp, p.mp + r.mp));
    for (const f of [].concat(r.flag || [])) this.s.flags[f] = true;
    for (const k of [].concat(r.know || [])) p.know[k] = true;
    for (const it of [].concat(r.item || [])) {
      p.items[it] = (p.items[it] || 0) + 1;
      const name = this.ch.items?.[it]?.name || it;
      this.journal(role, { k: 'sys', t: `「${name}」을(를) 얻었다.` });
      this.toast(`획득: ${name}`, role);
    }
    for (const it of [].concat(r.take || [])) if (p.items[it]) p.items[it] -= 1;
    if (r.title) this.grantTitle(role, r.title);
    if (r.healFull) { p.hp = p.maxHp; p.mp = p.maxMp; }
    if (r.set) Object.assign(p.vars, r.set);
    if (r.add) {
      const meter = this.chapOf(p.at)?.meter;
      for (const [k, v] of Object.entries(r.add)) {
        let n = (p.vars[k] || 0) + v;
        if (meter && meter.var === k) n = Math.max(0, Math.min(meter.max ?? 100, n));
        p.vars[k] = n;
      }
    }
    if (r.addBoth) {
      const meter = this.chapOf(p.at)?.meter;
      for (const rr of this.alive()) {
        const vars = this.s.players[rr].vars;
        for (const [k, v] of Object.entries(r.addBoth)) {
          let n = (vars[k] || 0) + v;
          if (meter && meter.var === k) n = Math.max(0, Math.min(meter.max ?? 100, n));
          vars[k] = n;
        }
      }
    }
    // 누군가 동료인 척 보낸 메시지 (받는 사람에게만 보인다)
    if (r.fakeMsg) this.pushChat({ from: other(role), to: role, text: fillText(r.fakeMsg, this.s, role), fake: true });
    if (r.sysMsg) this.pushChat({ from: 'sys', to: role, text: fillText(r.sysMsg, this.s, role) });
    // 동료가 아닌 사람에게서 온 문자 (엄마, 관리국 등)
    for (const m of [].concat(r.npcMsg || [])) this.pushChat({ from: 'npc', who: m.who, to: role, text: fillText(m.text, this.s, role) });
    if (p.hp === 0 && !p.dead) this.kill(role);
  }

  kill(role) {
    const p = this.s.players[role];
    p.dead = true;
    p.hp = 0;
    p.stage = 'dead';
    this.journal(role, { k: 'sys', t: `${p.char.name}은(는) 여기서 숨을 거뒀다.` });
    this.compileRecord(role, `${this.recordTitle(this.node(p.at)?.chap)} · 마지막 장`);
    this.log(`${p.char.name} 사망.`);
    this.toast(`${p.char.name}이(가) 숨을 거뒀다.`);
    if (!this.alive().length) this.s.over = 'dead';
    // 동료가 함께하는 장면에서 나를 기다리고 있었다면 풀어 준다
    const partner = this.s.players[other(role)];
    if (!partner.dead && partner.stage === 'wait') this.tryStartJoint(partner.at);
  }

  // ---------- 암호 입력 ----------

  // 'code' 장면: 정답(동료가 본 것일 때가 많다)을 직접 입력한다
  onCode(role, text) {
    const p = this.s.players[role];
    const node = this.node(p.at);
    if (p.dead || node?.type !== 'code' || p.stage !== 'read') return;
    const t = norm(text);
    if (!t) return;
    const ok = (node.answers || []).some((a) => t.includes(norm(a)));
    if (ok) {
      p.codeMsg = null;
      this.journal(role, { k: 'choice', t: fillText(node.okNarr || `{me}은(는) 「${String(text).trim()}」라고 답했다.`, this.s, role) });
      this.enter(role, this.resolveNext(node.ok || node.next, role));
      return this.emit();
    }
    p.codeTries[p.at] = (p.codeTries[p.at] || 0) + 1;
    const left = (node.tries || 0) - p.codeTries[p.at];
    if (node.tries && left <= 0 && node.fail) {
      p.codeMsg = null;
      this.journal(role, { k: 'choice', t: fillText(node.failNarr || '{me}은(는) 끝내 답을 찾지 못했다.', this.s, role) });
      this.enter(role, this.resolveNext(node.fail, role));
      return this.emit();
    }
    p.codeMsg = { t: String(text).trim().slice(0, 40), left: node.tries ? left : null, hint: fillText(node.wrong || '아무 일도 일어나지 않는다.', this.s, role) };
    this.emit();
  }

  // ---------- 말하기 ----------

  // 'say' 장면: 직접 쓴 대사를 남기고 다음으로
  onSay(role, text) {
    const p = this.s.players[role];
    const node = this.node(p.at);
    const t = String(text || '').trim().slice(0, 300);
    if (p.dead) return;
    if (node.type === 'say' && p.stage === 'read' && !node.joint) {
      if (t) this.journal(role, { k: 'say', who: p.char.name, t });
      else this.journal(role, { k: 'choice', t: fillText(node.silent || '{me}은(는) 아무 말도 하지 않았다.', this.s, role) });
      const to = this.resolveNext(node.next, role);
      if (to) this.enter(role, to);
      return this.emit();
    }
    // 함께 있는 장면의 말하기 칸
    if (this.s.joint?.node === p.at && node.type === 'say' && t) {
      this.sayJoint(role, t);
      this.s.joint.saidBy[role] = true;
      return this.emit();
    }
  }

  sayJoint(role, t) {
    const p = this.s.players[role];
    this.s.joint.said.push({ role, who: p.char.name, t });
    this.journal(role, { k: 'say', who: p.char.name, t });
    const o = other(role);
    if (!this.s.players[o].dead) this.journal(o, { k: 'heard', who: p.char.name, t });
  }

  // 나만 보는 대사칸: 생각(think) 또는 말하기(say)
  onSpeak(role, mode, text) {
    const p = this.s.players[role];
    const t = String(text || '').trim().slice(0, 300);
    if (!t) return;
    // 전투 중: 말은 동료에게 들리고(전투 기록과 말풍선), 생각은 나만 본다
    if (this.s.battle && p.stage === 'battle' && !p.dead) {
      const b = this.s.battle;
      const u = b.units.find((x) => x.id === role);
      if (mode === 'think') {
        this.journal(role, { k: 'think', t });
        b.lines.push({ k: 'think', to: role, t: `(${p.char.name}의 생각) ${t}` });
        this.battle?.pop(u, t, 'think', role);
      } else {
        this.journal(role, { k: 'say', who: p.char.name, t });
        const o = other(role);
        if (!this.s.players[o].dead) this.journal(o, { k: 'heard', who: p.char.name, t });
        b.lines.push({ k: 'say', t: `${p.char.name}: “${t}”` });
        this.battle?.pop(u, t, 'say');
      }
      if (b.lines.length > 400) b.lines.shift();
      return this.emit();
    }
    if (mode === 'think' || p.dead) {
      this.journal(role, { k: 'think', t });
      return this.emit();
    }
    const node = this.node(p.at);
    if (node?.type === 'talk' && this.talkActive(role)) return this.talkSay(role, t);
    if (this.s.joint?.node === p.at) {
      this.sayJoint(role, t);
      return this.emit();
    }
    // 혼자 있을 때 소리 내어 한 말
    this.journal(role, { k: 'say', who: p.char.name, t, alone: true });
    this.emit();
  }

  // ---------- NPC 자유 대화 ----------

  npcOf(node) {
    return typeof node.npc === 'string' ? this.ch.npcs[node.npc] : node.npc;
  }

  talkActive(role) {
    const p = this.s.players[role];
    const node = this.node(p.at);
    if (node?.type !== 'talk') return false;
    if (node.joint) return this.s.joint?.node === p.at;
    return p.stage === 'read';
  }

  talkState(role) {
    const p = this.s.players[role];
    const node = this.node(p.at);
    if (node.joint) {
      if (!this.s.joint.talk) this.s.joint.talk = this.newTalk(node);
      return this.s.joint.talk;
    }
    if (!p.talk[p.at]) p.talk[p.at] = this.newTalk(node);
    return p.talk[p.at];
  }

  newTalk(node) {
    return { log: [], trust: 0, hit: {}, fb: 0, persuaded: false, shown: {} };
  }

  // 대화 상대에게 들리는 쪽 (함께 있는 대화면 두 사람 모두)
  talkAudience(role) {
    const node = this.node(this.s.players[role].at);
    return node.joint ? this.alive() : [role];
  }

  talkPush(role, entry) {
    const st = this.talkState(role);
    st.log.push(entry);
    for (const r of this.talkAudience(role)) {
      if (entry.who === '__me') continue;
      if (entry.kind === 'act') this.journal(r, { k: 'text', t: fillText(entry.t, this.s, r) });
      else this.journal(r, entry.kind === 'player'
        ? { k: r === role ? 'say' : 'heard', who: entry.who, t: entry.t }
        : { k: 'npc', who: entry.who, t: fillText(entry.t, this.s, r) });
    }
  }

  // NPC 대답 한 줄: {who, text}는 그 사람의 말, '*'로 시작하는 줄은 행동 묘사(나레이션), 나머지는 상대의 말
  talkReply(role, line, npcName) {
    if (line && typeof line === 'object') {
      if (line.act) return this.talkPush(role, { kind: 'act', who: '', t: line.act });
      return this.talkPush(role, { kind: 'npc', who: line.who || npcName, t: line.text });
    }
    const t = String(line ?? '');
    if (t.startsWith('*')) return this.talkPush(role, { kind: 'act', who: '', t: t.slice(1).trim() });
    // 따옴표로 시작하는 말만 대사다. 나머지(‘누가 무엇을 한다’)는 나레이션으로 보여 준다.
    if (!/^[“"‘'…]/.test(t.trim())) return this.talkPush(role, { kind: 'act', who: '', t });
    return this.talkPush(role, { kind: 'npc', who: npcName, t });
  }

  talkSay(role, text) {
    const p = this.s.players[role];
    const node = this.node(p.at);
    const npc = this.npcOf(node);
    const st = this.talkState(role);
    this.talkPush(role, { kind: 'player', role, who: p.char.name, t: text });
    const n = norm(text);
    const ctx = this.ctx(role);
    let reply = null;
    for (const tp of npc.topics || []) {
      if (!tp.keys.some((k) => n.includes(norm(k)))) continue;
      if (!meets(tp.if, ctx)) continue;
      if (tp.once !== false && st.hit[tp.id]) { reply = tp.again || null; if (reply) break; continue; }
      st.hit[tp.id] = true;
      reply = tp.reply;
      if (tp.trust) st.trust += tp.trust;
      for (const r of this.talkAudience(role)) this.applyEffects(r, { know: tp.know });
      if (tp.flag) this.applyEffects(role, { flag: tp.flag });
      if (tp.item) this.applyEffects(role, { item: tp.item });
      break;
    }
    if (!reply) {
      const fb = npc.fallback || ['…….'];
      reply = [fb[st.fb % fb.length]];
      st.fb += 1;
    }
    for (const line of [].concat(reply)) this.talkReply(role, line, npc.name);
    this.checkPersuade(role);
    this.emit();
  }

  checkPersuade(role) {
    const node = this.node(this.s.players[role].at);
    const npc = this.npcOf(node);
    const per = npc.persuade;
    const st = this.talkState(role);
    if (!per || st.persuaded) return;
    if (st.trust < (per.trust || 0)) return;
    const ok = this.talkAudience(role).some((r) => meets(per.if, this.ctx(r)));
    if (!ok) return;
    st.persuaded = true;
    for (const line of per.success) this.talkReply(role, line, npc.name);
    if (per.flag) this.applyEffects(role, { flag: per.flag });
    if (per.item) this.applyEffects(role, { item: per.item });
    if (per.know) for (const r of this.talkAudience(role)) this.applyEffects(r, { know: per.know });
    if (per.title) for (const r of this.talkAudience(role)) this.grantTitle(r, per.title);
  }

  // 대화 중 물건을 보여 주거나 건넨다
  onGive(role, itemId) {
    const p = this.s.players[role];
    const node = this.node(p.at);
    if (node?.type !== 'talk' || !this.talkActive(role) || !(p.items[itemId] > 0)) return;
    const st = this.talkState(role);
    const npc = this.npcOf(node);
    const g = npc.gifts?.[itemId];
    const name = this.ch.items?.[itemId]?.name || itemId;
    this.talkPush(role, { kind: 'act', who: '', t: `${p.char.name}이(가) 「${name}」을(를) 내민다.` });
    if (!g || st.shown[itemId]) {
      // 관심 없는 물건: 대사로 되묻지 않고 반응만 묘사한다
      const plain = [`*${npc.name}은(는) 「${name}」을(를) 힐끗 볼 뿐, 별다른 반응이 없다.`, `*${npc.name}이(가) 잠깐 눈길을 주었다가 다시 이쪽 얼굴을 본다. 그것보다 할 말이 있느냐는 표정이다.`, `*${npc.name}은(는) 고개를 한 번 끄덕이고 만다. 그 물건에 대해서는 아는 게 없는 모양이다.`];
      const pick = st.shown[itemId] ? `*${npc.name}은(는) 이미 본 물건이라는 듯 고개를 끄덕인다.` : (npc.noGift || plain[(st.fb + Object.keys(st.shown).length) % plain.length]);
      this.talkReply(role, pick, npc.name);
      st.shown[itemId] = st.shown[itemId] || 'plain';
    } else {
      st.shown[itemId] = true;
      if (g.trust) st.trust += g.trust;
      for (const line of g.reply) this.talkReply(role, line, npc.name);
      if (g.keep) this.applyEffects(role, { take: itemId });
      for (const r of this.talkAudience(role)) this.applyEffects(r, { know: g.know });
      if (g.flag) this.applyEffects(role, { flag: g.flag });
    }
    this.checkPersuade(role);
    this.emit();
  }

  // 대화를 끝내고 나가는 길 (혼자일 때 바로, 함께일 때는 둘이 같은 길을 골라야)
  onExit(role, exitId) {
    const p = this.s.players[role];
    const node = this.node(p.at);
    if (node?.type !== 'talk' || !this.talkActive(role)) return;
    const ex = (this.npcOf(node).exits || []).find((e) => e.id === exitId && meets(e.if, this.ctx(role)));
    if (!ex) return;
    if (!node.joint) {
      if (ex.narr) this.journal(role, { k: 'choice', t: fillText(ex.narr, this.s, role) });
      if (ex.flag || ex.effects) this.applyEffects(role, { ...(ex.effects || {}), flag: [].concat(ex.flag || [], ex.effects?.flag || []) });
      this.enter(role, this.resolveNext(ex.to, role));
      return this.emit();
    }
    const j = this.s.joint;
    j.picks[role] = { choice: exitId };
    const alive = this.alive();
    if (alive.every((r) => j.picks[r]?.choice === exitId)) {
      const to = ex.to;
      this.s.joint = null;
      for (const r of alive) {
        if (ex.narr) this.journal(r, { k: 'choice', t: fillText(ex.narr, this.s, r) });
        if (ex.flag || ex.effects) this.applyEffects(r, { ...(ex.effects || {}), flag: [].concat(ex.flag || [], ex.effects?.flag || []) });
        this.enter(r, this.resolveNext(to, r));
      }
    }
    this.emit();
  }

  // 회복약 등 소모품 (전투 밖)
  onUse(role, itemId) {
    const p = this.s.players[role];
    const it = this.ch.items?.[itemId];
    if (p.dead || !it?.use || !(p.items[itemId] > 0) || this.s.phase) return;
    p.items[itemId] -= 1;
    if (it.use.hp) p.hp = Math.min(p.maxHp, p.hp + Math.round(it.use.hp * GRADES[p.char.grade].power));
    if (it.use.mp) p.mp = Math.min(p.maxMp, p.mp + it.use.mp);
    this.journal(role, { k: 'sys', t: `「${it.name}」을(를) 썼다.` });
    this.emit();
  }

  // ---------- 함께 있는 장면 ----------

  tryStartJoint(id) {
    const alive = this.alive();
    if (!alive.length) return;
    if (!alive.every((r) => this.s.players[r].at === id && this.s.players[r].stage === 'wait')) return;
    const node = this.node(id);
    this.s.joint = { node: id, picks: {}, res: {}, done: {}, said: [], saidBy: {}, talk: null, notice: '' };
    for (const r of alive) this.s.players[r].stage = node.type === 'battle' ? 'battle-intro' : 'joint';
  }

  onJointPick(role, choiceId, force) {
    const p = this.s.players[role];
    const j = this.s.joint;
    if (!j || j.node !== p.at || p.dead) return;
    const node = this.node(j.node);
    if (!node.choices?.length || j.res[role] || j.shared) return;
    const ctx = this.ctx(role);
    const agree = node.mode === 'agree';
    // 동료만 떠올린 방법이라도, 동료가 고른 것이면 따를 수 있다
    const theirs = j.picks[other(role)]?.choice;
    const choice = node.choices.find((c) => c.id === choiceId && (meets(c.if, ctx) || (agree && theirs === c.id)));
    if (!choice) return;
    if (!agree) {
      j.picks[role] = { choice: choiceId };
      return this.resolveJointEach(role, choice);
    }
    if (force && (p.forceLeft <= 0 || j.picks[other(role)]?.force)) force = false;
    j.picks[role] = { choice: choiceId, force };
    return this.tryResolveAgree();
  }

  async resolveJointEach(role, choice) {
    const j = this.s.joint;
    j.res[role] = { pending: true };
    this.emit();
    const r = await this.resolveChoice(role, choice, {});
    // 동료에게 보이는 한 줄 (무엇을 하러 갔는지만, 결과는 숨긴다)
    r.public = fillText(choice.seen || choice.narr || choice.label, this.s, role);
    if (this.s.joint === j) j.res[role] = r;
    this.emit();
  }

  async tryResolveAgree() {
    const j = this.s.joint;
    const node = this.node(j.node);
    const alive = this.alive();
    const picks = j.picks;
    let plan = null;
    const forcer = alive.find((r) => picks[r]?.force);
    if (forcer) {
      this.s.players[forcer].forceLeft -= 1;
      plan = { role: forcer, choiceId: picks[forcer].choice, force: true };
      for (const r of alive) this.journal(r, { k: 'sys', t: `${this.s.players[forcer].char.name}이(가) 의견을 무시하고 강행했다.` });
    } else if (alive.every((r) => picks[r])) {
      const ids = new Set(alive.map((r) => picks[r].choice));
      if (ids.size === 1) {
        const choice = node.choices.find((c) => c.id === picks[alive[0]].choice);
        const score = (r) => (choice.stat ? this.s.players[r].char.stats[choice.stat] + GRADES[this.s.players[r].char.grade].bonus : 0);
        const able = alive.filter((r) => meets(choice.if, this.ctx(r)));
        const actor = (able.length ? able : alive).reduce((x, y) => (score(y) > score(x) ? y : x));
        plan = { role: actor, choiceId: choice.id, help: alive.length > 1 && Boolean(choice.stat) };
      } else {
        j.notice = '의견이 갈렸다. 한쪽이 생각을 바꾸거나, 강행해야 한다.';
      }
    }
    if (!plan) return this.emit();
    j.notice = '';
    j.shared = { pending: true, role: plan.role };
    this.emit();
    const choice = node.choices.find((c) => c.id === plan.choiceId);
    const r = await this.resolveChoice(plan.role, choice, { help: plan.help, force: plan.force });
    // 같은 결과를 함께 겪는다
    const o = other(plan.role);
    if (!this.s.players[o].dead) {
      if (choice.narr) this.journal(o, { k: 'choice', t: fillText(choice.narr, this.s, o) });
      this.journalLines(o, r.lines);
      const sharedFx = choice.results?.[r.roll.outcome === 'fail' || r.roll.outcome === 'critFail' ? 'fail' : 'success'] || {};
      if (sharedFx.flag || sharedFx.know) this.applyEffects(o, { know: sharedFx.know });
    }
    r.actor = plan.role;
    j.shared = r;
    this.emit();
  }

  onJointGo(role) {
    const p = this.s.players[role];
    const j = this.s.joint;
    if (!j || j.node !== p.at || p.dead) return;
    const node = this.node(j.node);
    if (node.type === 'battle') {
      j.done[role] = true;
      if (this.alive().every((r) => j.done[r])) return this.startBattle(j.node);
      return this.emit();
    }
    if (node.type === 'talk') return;
    if (node.type === 'assign') return this.assignGo(role);
    if (node.type === 'say' && !j.saidBy[role]) {
      j.saidBy[role] = true;
      this.journal(role, { k: 'choice', t: fillText(node.silent || '{me}은(는) 아무 말도 하지 않았다.', this.s, role) });
    }
    if (node.choices?.length) {
      if (node.mode === 'agree' ? !j.shared || j.shared.pending : !j.res[role] || j.res[role].pending) return;
    }
    j.done[role] = true;
    const alive = this.alive();
    if (!alive.every((r) => j.done[r])) return this.emit();
    this.s.joint = null;
    for (const r of alive) {
      let to;
      // 결과의 to는 문자열·조건 배열·{캐릭터별} 객체 모두 허용
      if (node.mode === 'agree' && j.shared) to = this.resolveNext(j.shared.to || node.next, r);
      else to = this.resolveNext(j.res[r]?.to || node.next, r);
      this.enter(r, to);
    }
    this.emit();
  }


  // ---------- 흩어지기: 누가 어디로 갈지 직접 정한다 ----------

  slotsFor(role, node) {
    return (node.slots || []).filter((sl) => meets(sl.if, this.ctx(role)));
  }

  onClaim(role, slotId) {
    const p = this.s.players[role];
    const j = this.s.joint;
    if (!j || j.node !== p.at || p.dead) return;
    const node = this.node(j.node);
    if (node.type !== 'assign') return;
    j.claims = j.claims || {};
    if (j.claims[role] === slotId) delete j.claims[role];
    else {
      const sl = this.slotsFor(role, node).find((x) => x.id === slotId);
      if (!sl) return;
      const o = other(role);
      // 동료가 이미 맡은 곳은 고를 수 없다 (함께 가는 자리는 예외)
      if (!sl.both && j.claims[o] === slotId && !this.s.players[o].dead) return;
      j.claims[role] = slotId;
    }
    j.done = {};
    this.emit();
  }

  assignGo(role) {
    const j = this.s.joint;
    const node = this.node(j.node);
    j.claims = j.claims || {};
    if (!assignReady(node, j.claims, this.alive())) return;
    j.done[role] = true;
    const alive = this.alive();
    if (!alive.every((r) => j.done[r])) return this.emit();
    this.s.joint = null;
    const names = Object.fromEntries(alive.map((r) => [r, this.s.players[r].char.name]));
    for (const r of alive) {
      const sl = node.slots.find((x) => x.id === j.claims[r]);
      for (const rr of alive) {
        const sl2 = node.slots.find((x) => x.id === j.claims[rr]);
        this.journal(r, { k: 'choice', t: `${names[rr]}은(는) ${sl2.label}${sl2.both ? '. 함께 간다.' : '을(를) 맡았다.'}` });
      }
      if (sl.effects) this.applyEffects(r, sl.effects);
      this.enter(r, this.resolveNext(sl.to, r));
    }
    this.emit();
  }

  // ---------- 지능 판정으로 힌트 얻기 ----------

  hintOf(role) {
    const p = this.s.players[role];
    return hintFor(this.ch, p.at, this.ctx(role));
  }

  async onHint(role) {
    const p = this.s.players[role];
    if (p.dead || !p.at) return;
    p.hints = p.hints || {};
    if (p.hints[p.at]) return;
    const h = this.hintOf(role);
    if (!h) return;
    // 지능 판정은 전투 등급과 상관없이 d20 + 지능만 쓴다
    const intel = p.char.int ?? 5;
    const grade = 0;
    const dc = h.dc ?? HINT_DC;
    p.hints[p.at] = { pending: true };
    this.emit();
    const die = await this.roll(20);
    const total = die + intel + grade;
    const ok = die === 20 || (die !== 1 && total >= dc);
    const text = ok ? h.text.map((t) => fillText(t, this.s, role)) : [fillText(p.char.hintFail || '생각을 정리해 보지만, 지금은 실마리가 잡히지 않는다.', this.s, role)];
    p.hints[p.at] = { ok, die, intel, grade, total, dc, text };
    this.journal(role, { k: 'hint', t: `지능 판정 ${total} / ${dc} → ${ok ? '성공' : '실패'}`, body: text, ok });
    this.emit();
  }

  // ---------- 전투 ----------

  async startBattle(nodeId) {
    const node = this.node(nodeId);
    const boss = this.ch.bosses[node.boss];
    this.s.joint = null;
    for (const r of this.alive()) this.s.players[r].stage = 'battle';
    this.s.battleNode = nodeId;
    this.s.phase = 'battle-enemy';
    this.emit();
    this.battle = new Battle(this);
    await this.battle.setup(boss, this.battleChecks());
  }

  battleEnded(result) {
    const nodeId = this.s.battleNode;
    const node = this.node(nodeId);
    this.s.phase = null;
    if (result === 'win') {
      const boss = this.ch.bosses[node.boss];
      for (const r of this.alive()) {
        this.journal(r, { k: 'sys', t: boss.winText || `${boss.name} 토벌.` });
        if (boss.title) this.grantTitle(r, boss.title);
        this.enter(r, this.resolveNext(node.win, r));
      }
      this.s.battleLast = this.s.battle;
      this.s.battle = null;
    } else if (node.lose) {
      // 대련처럼 목숨이 걸리지 않은 싸움: 진 쪽도 살아서 이야기가 이어진다
      for (const r of ROLES) {
        const p = this.s.players[r];
        if (p.dead) continue;
        p.hp = Math.max(1, p.hp);
        p.stage = 'read';
        this.journal(r, { k: 'sys', t: `${this.ch.bosses[node.boss].name}에게 졌다.` });
        this.enter(r, this.resolveNext(node.lose, r));
      }
      this.s.battleLast = this.s.battle;
      this.s.battle = null;
    } else {
      this.s.over = 'dead';
    }
    this.emit();
  }

  // 저장해 둔 상태로 되돌린다. 전투 중이던 저장은 전투 직전으로 돌아간다.
  load(saved) {
    if (this.battle) this.battle.stopped = true;
    this.battle = null;
    const s = structuredClone(saved);
    s.toast = null;
    s.chat = s.chat || [];
    for (const r of ROLES) {
      const p = s.players[r];
      p.vars = p.vars || {};
      p.codeTries = p.codeTries || {};
      // 예전 저장은 기록마다 본문을 따로 들고 있었다. 일지와 맞으면 범위만 남긴다.
      const total = (p.records || []).reduce((n, x) => n + (x.count || 0), 0);
      if (total <= (p.journal || []).length) for (const x of p.records || []) delete x.entries;
    }
    const fighting = s.battle && !s.battle.over;
    if (!fighting) { s.phase = null; if (s.battle) s.battle = null; }
    for (const r of ROLES) {
      const p = s.players[r];
      if (p.stage === 'rolling') { p.stage = 'read'; p.result = null; }
      for (const [k, v] of Object.entries(p.hints || {})) if (v.pending) delete p.hints[k];
    }
    const j = s.joint;
    if (j) {
      for (const r of ROLES) if (j.res?.[r]?.pending) { delete j.res[r]; delete j.picks[r]; }
      if (j.shared?.pending) { j.shared = null; j.picks = {}; }
      j.done = {};
    }
    this.s = s;
    if (fighting) {
      // 전투 도중 저장: 그 턴부터 그대로 이어 간다
      const node = this.node(s.battleNode);
      this.battle = new Battle(this);
      this.battle.resume(this.ch.bosses[node.boss], this.battleChecks());
      const b = s.battle;
      const cur = b.units.find((u) => u.id === b.turn?.unitId);
      if (cur && cur.side === 'party' && !cur.dead) {
        s.phase = 'battle';
        this.emit();
      } else {
        b.turnIdx = Math.max(-1, b.turnIdx - 1);
        if (b.turnIdx < 0) { b.turnIdx = b.order.length - 1; b.round -= 1; }
        s.phase = 'battle-enemy';
        this.emit();
        this.queue = this.queue.then(() => this.battle?.nextTurn()).catch((err) => console.error(err));
      }
      return;
    }
    this.emit();
  }

  battleChecks() {
    return {
      check: (c) => meets(c, ctxUnion(this.s)),
      checkFor: (r, c) => meets(c, ctxFor(this.s, r)),
    };
  }

  playerDied(role) {
    const p = this.s.players[role];
    if (p.dead) return;
    p.dead = true;
    p.hp = 0;
    p.stage = 'dead';
    this.journal(role, { k: 'sys', t: `${p.char.name}은(는) 전투 중에 숨을 거뒀다.` });
    this.compileRecord(role, `${this.recordTitle(this.node(p.at)?.chap)} · 마지막 장`);
    this.log(`${p.char.name} 사망.`);
  }
}
