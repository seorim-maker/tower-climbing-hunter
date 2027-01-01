// 탑 진행 엔진 (2판). 방장 브라우저가 상태를 들고 있고, 바뀔 때마다 참가자에게 보낸다.
//
// 캐릭터마다 자기 길(노드)을 따라 따로 진행한다.
// - 혼자 있는 장면: 내가 고르면 바로 다음으로 넘어간다. 동료를 기다리지 않는다.
// - 함께 있는 장면(joint): 둘 다 그 장면에 도착해야 시작하고, 둘 다 넘겨야 끝난다.
//   선택은 기본적으로 '각자'(서로 다른 곳을 살피고 각자 결과를 받음)이고,
//   갈등 장면(mode: agree)에서만 의견을 맞추거나 강행해야 한다.
// - 대화(talk): NPC에게 직접 쓴 말로 말을 건다. 핵심어와 건넨 물건으로 반응하고, 설득할 수 있다.
// - 기록: 각자 본 장면, 고른 행동, 직접 쓴 대사가 일지에 쌓이고, 층(챕터)이 끝날 때 한 장으로 묶인다.
import { koFix, fmtG } from './ko.js';
export { koFix };
import { GRADES, derive, statVal, statName, checkBonus, dcName, COND, hpScale } from './rules.js';
import { Battle } from './battle.js';
import { installDaily, absH, weatherOf, eqFx, emptyEquip, equippedIds, MEALS } from './daily.js';
import { giftReaction } from './gifts.js';
import { pickFrom, pullNote, putNote, trimGifts, fixOldGifts } from './keeps.js';
import { installFronts } from './fronts.js';
import { installChase } from './chase.js';
import { installRelic } from './relic.js';
import { installMics } from './mics.js';
import { installSail } from './sail.js';
import { installLedger } from './ledger.js';
import { installVow } from './vow.js';
import { installTea } from './tea.js';
import { installSham } from './sham.js';
import { installDials } from './dials.js';
import { installDispatch } from './dispatch.js';
import { installCross } from './cross.js';
import { installNameMask } from './names.js';
import { installSign } from './sign.js';
import { installToss } from './toss.js';
import { installPages, newPages } from './pages.js';
import { NPC_NAMES, NPC_REL_KEY, NPC_LIKE_RE, renameSaved } from './cast.js';

export { NPC_NAMES };

export const ROLES = ['host', 'guest'];
// 전식 효과 한 줄 (battle.js dishText와 같은 내용, 순환 import를 피해 따로)
export function dishNote(d) {
  const o = [];
  if (d.atkPct) o.push(`공격력 +${Math.round(d.atkPct * 100)}%`);
  if (d.maxMp) o.push(`최대 MP +${d.maxMp}`);
  if (d.mpRegen) o.push(`라운드마다 MP +${d.mpRegen}`);
  if (d.eroHalf) o.push('침식 쌓임 절반');
  if (d.noCramp) o.push('과부하 경련 면제');
  if (d.fireRes) o.push('화상 저항');
  if (d.coldRes) o.push('냉기 저항');
  return o.join(', ') + (d.rounds && d.rounds < 90 ? ` · ${d.rounds}라운드` : '');
}
export const other = (role) => (role === 'host' ? 'guest' : 'host');

const FORCE_PENALTY = 4;
export const OVER_NAMES = ['안정', '미열', '가속', '임계', '붕괴 직전', '과부하 폭주'];
// 과부하 후유증 (전투가 과부하 상태로 끝나면 남는다)
export const AFTER_NAMES = ['', '회로 열감', '경련', '회로 손상'];
export const AFTER_DESC = ['',
  '마력 40% 잃음. 다음 전투 명중 −2, 최대 MP −15%, 과부하 반동 1.5배',
  '마력 70%·체력 12% 잃음, 컨디션 나쁨. 다음 전투 2번 명중 −4, 최대 MP −30%, 반동 2배',
  '마력 전부·체력 25% 잃음, 컨디션 나쁨. 다음 전투 3번 명중 −6, 최대 MP −45%, 반동 2.5배, 과부하 3단계 못 씀'];
const HELP_BONUS = 3;
export const SAY_MAX = 500; // 대사 한 번에 쓸 수 있는 글자 수
export const POUCH_MAX = 6; // 주머니에 넣을 수 있는 물건 수 (인벤토리는 무한)
export const FOOD_MAX = 100;
export const HUNGRY = 50; // 포만도가 이 값 이하면 쉬어도 체력이 돌아오지 않는다
const FOOD_PER_HOUR = 2;
// 음식 등급: 5 천상의 맛 > 4 아주 맛있음 > 3 맛있음 > 2 먹을만함 > 1 맛없음
export const FOOD_TIERS = { 5: '천상의 맛', 4: '아주 맛있음', 3: '맛있음', 2: '먹을만함', 1: '맛없음' };
export { COND };
const PAGE_BREAK = '---';

// ---------- 조건 ----------
// ctx: { flags, know, items, charId, char }
export function meets(cond, ctx) {
  if (!cond) return true;
  if (cond.any && !cond.any.some((sub) => meets(sub, ctx))) return false;
  if (cond.all && !cond.all.every((sub) => meets(sub, ctx))) return false;
  if (cond.not && meets(cond.not, ctx)) return false;
  if (cond.flag && !ctx.flags?.[cond.flag]) return false;
  if (cond.noFlag && ctx.flags?.[cond.noFlag]) return false;
  if (cond.know && !ctx.know?.[cond.know]) return false;
  if (cond.noKnow && ctx.know?.[cond.noKnow]) return false;
  if (cond.item && !(ctx.items?.[cond.item] > 0)) return false;
  if (cond.noItem && ctx.items?.[cond.noItem] > 0) return false;
  // 플래그 여러 개 가운데 몇 개나 켜졌는가: flagMin {of:[…], n}
  if (cond.flagMin && cond.flagMin.of.filter((f) => ctx.flags?.[f]).length < cond.flagMin.n) return false;
  if (cond.varMin) for (const [k, v] of Object.entries(cond.varMin)) if ((ctx.vars?.[k] ?? 0) < v) return false;
  if (cond.varMax) for (const [k, v] of Object.entries(cond.varMax)) if ((ctx.vars?.[k] ?? 0) > v) return false;
  if (cond.char && ctx.charId !== cond.char) return false;
  if (cond.relMin) for (const [k, v] of Object.entries(cond.relMin)) if ((ctx.rel?.[k] ?? 0) < v) return false;
  if (cond.flags && !cond.flags.every((f) => ctx.flags?.[f])) return false;
  if (cond.partnerDead && !ctx.partnerDead) return false;
  if (cond.partnerAlive && ctx.partnerDead) return false;
  if (cond.statMin && ctx.char) {
    for (const [k, v] of Object.entries(cond.statMin)) if (statVal(ctx.char, k) < v) return false;
  }
  if (cond.goldMin != null && (ctx.gold ?? 0) < cond.goldMin) return false;
  if (cond.foodMax != null && (ctx.food ?? 100) > cond.foodMax) return false;
  if (cond.hintOk && !ctx.hintOk) return false;
  if (cond.title && !ctx.titles?.includes(cond.title)) return false;
  if (cond.dayMin != null && (ctx.day ?? 1) < cond.dayMin) return false;
  if (cond.dayMax != null && (ctx.day ?? 1) > cond.dayMax) return false;
  // 요일 (0=월 … 6=일)
  if (cond.wd && !cond.wd.includes((CAL.wd + (ctx.day ?? 1) - 1) % 7)) return false;
  // 두 사람 중 누구든 침식이 이만큼 (엔딩 D)
  if (cond.eroMin != null && (ctx.eroMax ?? ctx.vars?.ero ?? 0) < cond.eroMin) return false;
  return true;
}

export function ctxFor(s, role) {
  const p = s.players[role];
  return {
    flags: s.flags, rel: p.rel || {}, know: p.know, items: heldItems(p), vars: p.vars || {}, charId: p.charId, char: p.char, partnerDead: s.players[other(role)].dead,
    titles: p.titles || [], gold: p.gold ?? 0, food: p.food ?? 100, hintOk: Boolean(p.hints?.[p.at]?.ok), day: p.clock?.day ?? s.clock?.day ?? 1,
    eroMax: Math.max(...ROLES.map((r) => s.players[r].vars?.ero || 0)),
  };
}

// 주머니 + 인벤토리
export function allItems(p) {
  const out = { ...(p.items || {}) };
  for (const [k, v] of Object.entries(p.pouch || {})) out[k] = (out[k] || 0) + v;
  return out;
}
// 이야기 조건의 item: 몸에 찬 장비도 가진 것으로 친다 (장착하면 인벤토리에서 빠지니까)
export function heldItems(p) {
  const out = allItems(p);
  const e = p.equip;
  if (e) for (const id of [e.weapon, ...(e.acc || []), ...(e.armor || [])]) if (id) out[id] = (out[id] || 0) + 1;
  return out;
}
// 자란 능력을 캐릭터에 입힌다. char.grow = { id: { stats:{…}, int, kit:{기술:{…}}, ult:{…}, told } }
export function applyGrown(char, ids) {
  let told = '';
  for (const id of ids || []) {
    const g = char.grow?.[id];
    if (!g) continue;
    for (const [k, v] of Object.entries(g.stats || {})) char.stats[k] = (char.stats[k] || 0) + v;
    if (g.int) char.int = (char.int || 0) + g.int;
    for (const k of char.kit || []) if (g.kit?.[k.id]) Object.assign(k, g.kit[k.id]);
    if (g.ult && char.ult) Object.assign(char.ult, g.ult);
    if (g.passiveText) char.passiveText = g.passiveText;
    if (g.passiveAdd) char.passiveText = [char.passiveText, g.passiveAdd].filter(Boolean).join(' ');
    told = g.told || told;
  }
  return told;
}
export const haveItem = (p, id) => (p.pouch?.[id] || 0) + (p.items?.[id] || 0);
export const pouchCount = (p) => Object.values(p.pouch || {}).reduce((a, b) => a + b, 0);

// 게임 안의 달력: 1일째가 언제인지는 캠페인이 정한다 (calendar: {m, d, wd}, wd 0=월)
const MONTH_DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
const CAL = { m: 2, d: 3, wd: 0, y: 0 };
export function setCalendar(c) {
  if (!c) return;
  CAL.m = (c.m ?? 3) - 1;
  CAL.d = c.d ?? 1;
  CAL.wd = c.wd ?? 0;
  CAL.y = c.y ?? 0; // 윤년(2월 29일)을 세려면 해가 있어야 한다
}
// 상점은 게임 속 한 주(7일)마다 물건이 바뀐다. 늘 파는 것 + 이번 주에 들어온 것
export function shopWeekOf(s, role) { const ck = (role && s.players?.[role]?.clock) || s.clock; return Math.floor(((ck?.day ?? 1) - 1) / 7); }
export function shopFor(s, ch, role) {
  const all = ch.shop || [];
  const week = shopWeekOf(s, role);
  const pool = all.filter((x) => x.week);
  // 주 번호로 정해지는 섞기 (두 사람 화면이 같도록)
  let seed = 9301 + week * 49297;
  const rnd = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
  const order = pool.map((x) => [rnd(), x]).sort((a, b) => a[0] - b[0]).map(([, x]) => x);
  const picked = new Set(order.slice(0, ch.shopWeek || 9).map((x) => x.item));
  return all.filter((x) => !x.week || picked.has(x.item));
}

export function clockLabel(c) {
  const day = c?.day ?? 1;
  const exact = c?.hour ?? 9, mins = Math.round((exact % 1) * 12) * 5;  // 10.1 → 10시 5분 (5분 단위)
  const hour = Math.floor(exact) + (mins === 60 ? 1 : 0), min = mins % 60;
  let m = CAL.m, d = CAL.d + day - 1, y = CAL.y;
  const len = () => (m === 1 && y && y % 4 === 0 ? 29 : MONTH_DAYS[m]);
  while (d > len()) { d -= len(); m = (m + 1) % 12; if (!m && y) y += 1; }
  const wd = '월화수목금토일'[(CAL.wd + day - 1) % 7];
  const part = hour < 5 ? '새벽' : hour < 12 ? '오전' : hour < 18 ? '오후' : '밤';
  const h12 = hour % 12 === 0 ? 12 : hour % 12;
  const dn = hour >= 6 && hour < 18 ? '낮' : hour >= 18 && hour < 20 ? '저녁' : '밤';
  return { date: `${m + 1}월 ${d}일 (${wd})`, time: `${part} ${h12}시${min ? ` ${min}분` : ''}`, dn, day };
}

// 두 사람 중 누구라도 아는 것 (전투 보정 등)
export function ctxUnion(s) {
  const alive = ROLES.filter((r) => !s.players[r].dead);
  const know = {};
  const items = {};
  const vars = {};
  const rel = {};
  for (const r of alive) {
    Object.assign(know, s.players[r].know);
    for (const [k, v] of Object.entries(heldItems(s.players[r]))) items[k] = (items[k] || 0) + v;
    for (const [k, v] of Object.entries(s.players[r].vars || {})) vars[k] = Math.max(vars[k] ?? -Infinity, v);
    for (const [k, v] of Object.entries(s.players[r].rel || {})) rel[k] = Math.max(rel[k] ?? -Infinity, v);
  }
  return { flags: s.flags, rel, know, items, vars, eroMax: vars.ero || 0 };
}

export function checkLabel(choice) {
  if (!choice.stat) return '';
  return `${statName(choice.stat)} 판정 · ${dcName(choice.dc)} ${choice.dc}`;
}

// {me} {partner} 등을 보는 사람 기준으로 바꾼다.
export function fillText(text, s, me) {
  const mine = s.players[me]?.char;
  const theirs = s.players[other(me)]?.char;
  // 대사 한 줄 {who, text}: 글자로 바꿀 때 '이름 “대사”'로 (예전엔 [object Object]가 나왔다)
  if (text && typeof text === 'object') text = text.text != null ? `${text.who ? `${text.who} ` : ''}“${String(text.text).replace(/^[“"]|[”"]$/g, '')}”` : text.act || '';
  return koFix(String(text ?? '')
    .replaceAll('{me}', mine?.name ?? '')
    .replaceAll('{partner}', theirs?.name ?? '')
    .replace(/\{name:(\w+)(?:\|([^}]*))?\}/g, (_m, k, d) => s.names?.[k] || d || '')
    .replaceAll('{ability}', mine?.abilityName ?? '')
    .replaceAll('{skill}', mine?.skillName ?? ''));
}

const norm = (t) => String(t || '').replace(/\s+/g, '').toLowerCase();
// AI가 없을 때 쓰는 낱말 찾기. 두 글자 이상 낱말은 말 속에 있으면 맞고,
// 한 글자 낱말('웃', '밥')은 그 글자로 시작하는 낱말 뒤에 조사·어미만 붙었을 때만 맞는다 (웃어른·웃음 ≠ 웃)
const JOSA = /^(은|는|이|가|을|를|에|에서|에게|께|도|만|랑|이랑|하고|와|과|의|로|으로|요|야|이야|이에요|예요|이요|지|죠|어|었|었어|어요|었어요|고|게|을까|ㄹ까|네|나|니|냐|다|던|든|라|래|자)?[?!.,~…]*$/;
function keyHit(text, key) {
  const k = String(key).toLowerCase().replace(/\s+/g, '');
  if (!k) return false;
  if (k.length >= 2) return norm(text).includes(k);
  return String(text).toLowerCase().split(/[\s,.!?~…'"“”‘’()]+/).some((w) => w.startsWith(k) && JOSA.test(w.slice(k.length)));
}

// 같은 시각, 다른 자리 (본 게임 11챕터): node.apart = { taeha: {title, place, art, bgm, text, views, here, effects…}, hanryeong: {…} }
// 함께 넘어가는 장면이지만 두 사람은 서로 다른 곳에 있다. 자기 자리의 글만 보이고, 상대가 고른 것과 하는 말은 보이지 않는다.
export function sceneFor(node, charId) {
  const mine = node?.apart?.[charId];
  return mine ? { ...node, ...mine } : node;
}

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
export const HINT_DC = 20;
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
// 하루 고르기에서 고를 수 있는 일 (돈이 모자라면 빠진다)
export function dayOptionsFor(ch, node, ctx) {
  const all = ch.daily?.options || [];
  const ids = node.options || all.map((o) => o.id);
  const list = ids.map((id) => all.find((o) => o.id === id) || (node.extra || []).find((o) => o.id === id)).filter(Boolean);
  for (const o of node.extra || []) if (!list.includes(o)) list.push(o);
  return list.filter((o) => meets(o.if, ctx) && (o.cost ? (ctx.gold || 0) >= o.cost : true));
}

// 맞대어 보기 판의 처음 상태 / 아직 손에 쥔 단서 / 지금 물을 수 있는 질문
// 고칠 수 있는 폰 메시지: 내가 손으로 써서 보낸 것 (이야기 속 자동 문자와 송금 알림은 빼고)
export const chatEditable = (m, role) => m.from === role && !m.npc && !m.pay && !m.fake;
export const newBoard = () => ({ laid: [], sel: [], q: null, solved: {}, miss: 0, note: null });
export const boardHand = (node, b, charId, ctx) => node.board.cards.filter((c) => c.by === charId && !b.laid.includes(c.id) && meets(c.if, ctx));
export const boardAsks = (node, ctx) => node.board.asks.filter((q) => meets(q.if, ctx));

export function assignReady(node, claims, alive, ctxOf) {
  if (!alive.length || !alive.every((r) => claims[r])) return false;
  const picked = alive.map((r) => claims[r]);
  for (const id of new Set(picked)) {
    const sl = (node.slots || []).find((x) => x.id === id);
    if (!sl) return false;
    const n = picked.filter((x) => x === id).length;
    // soloIf: 혼자 맡을 때는 조건을 갖춘 사람만 (예: B급 균열 입구는 함께, 또는 류시안 혼자)
    if (sl.soloIf && n === 1 && alive.length > 1 && ctxOf) {
      const who = alive.find((r) => claims[r] === id);
      if (!meets(sl.soloIf, ctxOf(who))) return false;
    }
    if (sl.open) continue;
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

// 요리 맛 등급. 평범한 재료로는 '맛있음'(3)까지. 희귀 재료를 넣어야 '아주 맛있음'(4),
// 희귀 재료에 대성공(또는 목표를 12 이상 넘김)이면 '천상의 맛'(5)
export function cookTier(die, margin, rare) {
  if (die === 1) return 1;
  if (!rare) return die === 20 || margin >= 0 ? 3 : margin >= -6 ? 2 : 1;
  if (die === 20 || margin >= 12) return 5;
  return margin >= 0 ? 4 : margin >= -6 ? 3 : margin >= -12 ? 2 : 1;
}

// NPC 대답 한 줄을 묘사와 대사로 나눈다
export function splitTalkLine(raw, npcName = '') {
  let t = String(raw || '').trim();
  if (!t) return [];
  const nm = String(npcName || '');
  // '이름: “…”' 같은 머리표는 뗀다
  if (nm && t.startsWith(nm + ':')) t = t.slice(nm.length + 1).trim();
  t = t.replace(/^[가-힣A-Za-z ]{1,10}:\s*(?=[“"*])/, '');
  const out = [];
  const re = /“([^”]*)”|"([^"]*)"/g;
  let last = 0, m, quoted = false;
  const pushAct = (x) => { const v = x.replace(/\*/g, '').trim(); if (v && !/^[.,·…\s]+$/.test(v)) out.push({ act: true, t: v }); };
  while ((m = re.exec(t))) {
    quoted = true;
    pushAct(t.slice(last, m.index));
    const v = (m[1] ?? m[2] ?? '').trim();
    if (v) out.push({ act: false, t: `“${v}”` });
    last = re.lastIndex;
  }
  if (quoted) { pushAct(t.slice(last)); return out; }
  if (t.startsWith('*')) return [{ act: true, t: t.replace(/\*/g, '').trim() }];
  if (/^[‘'…]/.test(t)) return [{ act: false, t }];
  // 따옴표도 *도 없는 줄: 그 사람이 주어인 서술(‘서은재가 …한다.’)만 묘사로, 나머지는 대사로 본다
  const given = nm.length > 2 ? nm.slice(-2) : nm;
  const subj = new RegExp(`^(${[nm, given].filter(Boolean).map((x) => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')}|그|그녀)(이|가|은|는|의)\\s`);
  if (subj.test(t) && /[다]\.?$/.test(t)) return [{ act: true, t }];
  return [{ act: false, t: `“${t}”` }];
}

// 20차: 게이지 변수의 상한 (장의 meter에 없을 때도 지킨다)
const VAR_MAX = { rep: 100, mask: 100 };
export class GameHost {
  // chapter: 챕터 데이터, chars: {host, guest} 캐릭터 데이터, dice: 공동 주사위, publish: 상태 알리기
  constructor(chapter, chars, dice, publish) {
    this.ch = chapter;
    setCalendar(chapter.calendar);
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
      chatRead: {}, // 역할 → 동료와의 대화방을 마지막으로 읽은 시각 (카톡 '1')
      clock: { day: 1, hour: 7 }, weather: 'clear', // 예전 저장용. 이제 시계와 날씨는 사람마다 (players[r].clock)
      clockDone: {},
      dayFlash: null,
      invite: null, // 일상: 초대·대련 신청
      visits: [], // 일상: 누가 언제 어디에 갔는지 (우연한 만남)
      cleared: false, // 데모 이야기를 끝까지 봤다
      giftPing: null, // 선물 알림 (효과음·큰 문구)
    };
  }

  makePlayer(c) {
    const char = structuredClone(c);
    const d = derive(char);
    return {
      charId: char.id, char,
      hp: d.maxHp, maxHp: d.maxHp, mp: d.maxMp, maxMp: d.maxMp, hpScale: 2,
      uniqueLeft: d.uniqueUses, forceLeft: 2, dead: false, titles: [],
      items: { ...(char.bag || {}) }, pouch: { ...(char.items || {}) }, know: {},
      gold: char.gold ?? 0, food: 80, memos: [], meal: null,
      at: null, stage: 'read', result: null,
      journal: [], records: [], secrets: [],
      talk: {}, said: 0, vars: {}, rel: {}, codeTries: {}, codeMsg: null, hints: {},
      clock: { day: 1, hour: 7 }, weather: 'clear', clockDone: {}, dayFlash: null,
      equip: emptyEquip(), mainTitle: null, orders: [], auctions: {}, hub: null,
      cond: 'normal', condWhy: '', condUntil: null, // 컨디션: good / normal / bad
    };
  }

  emit() {
    for (const r of ROLES) { const p = this.s.players[r]; if (p?.giftNotes) trimGifts(p, equippedIds(p)); }
    this.publish(structuredClone(this.s));
    this.s.toast = null;
    this.s.toastFor = null;
    this.s.giftPing = null;
  }

  log(text) {
    this.s.log.push(text);
    if (this.s.log.length > 80) this.s.log.shift();
  }

  toast(text, to) {
    const t = { id: `${Date.now()}-${Math.random()}`, text, to: to || null };
    // 받는 사람마다 칸을 따로 둔다 (한 번에 두 사람에게 다른 알림을 보내면 앞의 것이 덮이던 문제)
    if (to) { this.s.toastFor = this.s.toastFor || {}; this.s.toastFor[to] = t; } else this.s.toast = t;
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
    // 게임 속 날짜도 적어 둔다 (채팅창에서 날짜별로 나눠 보여 준다)
    // 채팅 시각은 게임 속 시간. 두 사람 시계가 다르면 더 늦은(앞선) 쪽 시계에 맞춘다
    const abs = (c) => (c?.day ?? 1) * 24 + (c?.hour ?? 0);
    const late = ['host', 'guest'].map((r) => this.s.players[r]?.clock).filter(Boolean).reduce((a, b) => (!a || abs(b) > abs(a) ? b : a), null);
    const day = m.day ?? late?.day ?? null;
    const gh = m.gh ?? (m.day != null ? null : late?.hour ?? null);
    this.s.chat.push({ id: (this.s.chatN = (this.s.chatN || 0) + 1), ts: Date.now(), day, gh, ...m });
    if (this.s.chat.length > 1000) this.s.chat.shift();
  }

  onChat(role, text, ts, room = null) {
    let t = String(text || '').trim().slice(0, 300);
    if (!t) return;
    if (this.s.battle?.names) t = this.maskSay(role, t);
    // 단체방: 두 사람 다 보는 방에 남긴다
    if (room) {
      if (!this.s.groups?.[room]) return;
      const okG = this.signal(role);
      this.pushChat({ from: role, room, text: t, ts: ts || Date.now(), fail: !okG, to: okG ? null : role });
      return this.emit();
    }
    // 두 사람 모두 신호가 있어야 간다. 실패한 메시지는 보낸 사람에게만 남는다.
    const ok = this.signal(role) && this.signal(other(role));
    this.pushChat({ from: role, text: t, ts: ts || Date.now(), fail: !ok, to: ok ? null : role });
    if (ok) { this.wallPrint(role, t); this.signHeard(role); } // 말이 벽에 찍히는 데 (본 게임 30챕터)
    if (ok) this.shamHeard(role); // 보는 눈이 있는 자리에서 한 말은 그 사람에게도 들린다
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

  // 보낸 메시지 고치기: 내가 직접 쓴 것만. 보낸 시각과 순서는 그대로 두고 ‘수정됨’ 표시가 붙는다
  onChatEdit(role, id, text) {
    const t = this.maskSay(role, String(text || '').trim().slice(0, 300));
    const m = this.s.chat.find((x) => x.id === id);
    if (!t || !m || !chatEditable(m, role) || m.text === t) return;
    m.text = t;
    m.ed = (m.ed || 0) + 1;
    this.emit();
  }

  // 대사·잡담·생각 고치기: 같은 말이 적힌 곳(내 기록, 상대 기록, 함께 보는 창, 전투 창)을 모두 고친다.
  // 이미 일어난 일(판정, 인물의 대답)은 바뀌지 않는다
  onLineEdit(role, lid, text) {
    const t = this.maskSay(role, String(text || '').trim().slice(0, SAY_MAX));
    const own = Number.isInteger(lid) && this.s.players[role].journal.findLast((e) => e.lid === lid);
    if (!t || !own || !(own.k === 'say' || own.k === 'think' || (own.k === 'ooc' && own.role === role)) || own.t === koFix(t)) return;
    const fix = (e) => { e.t = koFix(t); e.ed = (e.ed || 0) + 1; };
    for (const r of ROLES) {
      const list = this.s.players[r].journal;
      const i = list.findLastIndex((e) => e.lid === lid);
      if (i < 0) continue;
      fix(list[i]);
      this.onRewrite?.(r, i); // 일지는 늘어난 부분만 보내므로, 고친 자리부터 다시 보내게 한다
    }
    for (const list of [this.s.joint?.said, this.s.room?.lines, this.s.battle?.lines]) list?.filter((e) => e.lid === lid).forEach(fix);
    this.emit();
  }
  // 플레이어가 쓴 말마다 붙이는 번호
  lineId() { return (this.s.lineN = (this.s.lineN || 0) + 1); }

  // 동료와의 대화방을 읽었다 (상대 화면의 '1'이 지워진다)
  onRead(role, ts) {
    const t = Number(ts) || 0;
    if (t <= (this.s.chatRead[role] || 0)) return;
    this.s.chatRead[role] = t;
    this.emit();
  }

  // 대기실에서 나눈 메시지를 게임 기록으로 옮긴다
  seedChat(list) {
    for (const m of list || []) this.pushChat({ from: m.from, text: m.text, ts: m.ts, ed: m.ed });
  }

  ctx(role) {
    return ctxFor(this.s, role);
  }

  alive() {
    return ROLES.filter((r) => !this.s.players[r].dead);
  }

  journal(role, entry) {
    if (typeof entry.t === 'string') entry.t = koFix(entry.t);
    if (Array.isArray(entry.body)) entry.body = entry.body.map((x) => (typeof x === 'string' ? koFix(x) : x));
    this.s.players[role].journal.push(entry);
  }

  // 화면에 보인 글을 일지에 옮긴다 (보는 사람 기준으로 이름을 채워서)
  journalLines(role, lines) {
    for (const item of lines) {
      if (item === PAGE_BREAK) continue;
      if (typeof item === 'string') this.journal(role, { k: 'text', t: fillText(item, this.s, role) });
      else this.journal(role, { k: item.who === '탑의 목소리' ? 'sys' : 'npc', who: fillText(item.who, this.s, role), t: fillText(item.text, this.s, role) });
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

  // Part 2(4장)부터 시작: Part 1 세이브(내보낸 JSON의 s)를 그대로 잇거나, 없으면 캠페인의 기본 프리셋
  // Part 2 세이브(6장 끝에서 받은 파일)면 Part 3(7장)부터, Part 3 세이브(9장 끝)면 Part 4(10장)부터
  async startPart2(saved = null) {
    const p4 = saved?.partDone >= 3 && this.ch.part4 && this.node(this.ch.part4);
    const p3 = p4 || (saved?.partDone >= 2 && this.ch.part3 && this.node(this.ch.part3));
    const to = p4 ? this.ch.part4 : p3 ? this.ch.part3 : this.ch.part2;
    if (!to || !this.node(to)) throw new Error('Part 2 시작 장면이 없어요.');
    if (saved?.players) {
      const s = structuredClone(saved);
      // 내 캐릭터 자리가 바뀌었으면 맞춘다
      for (const r of ROLES) if (s.players[r].charId !== this.s.players[r].charId) { const t = s.players.host; s.players.host = s.players.guest; s.players.guest = t; break; }
      s.battle = null; s.phase = null; s.joint = null; s.over = null;
      this.load(s);
    } else {
      const pre = this.ch.preset2 || {};
      for (const f of pre.flags || []) this.s.flags[f] = true;
      for (const r of ROLES) {
        const p = this.s.players[r];
        p.rel = { ...(p.rel || this.s.rel || {}), ...(pre.rel || {}) };
        const by = pre.by?.[p.charId] || {};
        p.gold = by.gold ?? p.gold;
        for (const [k, v] of Object.entries(by.items || {})) p.items[k] = (p.items[k] || 0) + v;
        for (const k of by.know || []) p.know[k] = true;
        p.vars.ero = by.ero || 0;
        p.vars.over = 0;
        Object.assign(p.vars, pre.vars || {}, by.vars || {});
        if (by.equip) { p.equip = { ...emptyEquip(), ...structuredClone(by.equip) }; this.refreshMax?.(r); }
        for (const m of by.memos || []) p.memos.push({ ...m, day: pre.clock?.day || 3 });
        // 시작·중간 비밀 (아직 아무에게도 말하지 않은 상태)
        for (const nid of pre.secretsFrom || []) {
          for (const sec of [].concat(this.node(nid)?.secret || [])) {
            if (!meets(sec.if, this.ctx(r)) || p.secrets.some((x) => x.id === sec.id)) continue;
            p.secrets.push({ id: sec.id, title: sec.title, text: sec.text.map((t) => fillText(t, this.s, r)), at: nid });
            p.memos.push({ t: `[비밀] ${sec.title}`, imp: true, at: nid, sec: sec.id, day: pre.clock?.day || 3 });
          }
        }
        if (pre.clock) this.advanceClock(r, pre.clock);
        p.food = 80;
        this.journal(r, { k: 'sys', t: `Part 2 기본 프리셋으로 시작했다. ${pre.note || ''}` });
      }
    }
    this.s.part2 = true;
    if (p3) this.s.part3 = true;
    if (p4) this.s.part4 = true;
    for (const r of ROLES) {
      const p = this.s.players[r];
      if (p.dead) continue;
      p.hub = null;
      this.enter(r, to);
    }
    this.emit();
  }

  // Part 1 마감 장면에서 내보내는 세이브 (상태 그대로)
  part1Export() {
    const s = structuredClone(this.s);
    s.battle = null; s.phase = null; s.joint = null;
    // 몇 부 마감에서 받은 파일인지 (Part 2 파일이면 불러올 때 7장부터)
    const part = Math.max(0, ...ROLES.map((r) => this.node(s.players[r]?.at)?.partSave || 0));
    s.partDone = part;
    return { kind: 'tower-hunter-part1', camp: this.ch.id, at: Date.now(), part, s };
  }

  act(role, a) {
    if (!ROLES.includes(role) || !a || typeof a !== 'object') return;
    this.queue = this.queue.then(() => this.handle(role, a)).catch((err) => console.error(err));
  }

  async handle(role, a) {
    const p = this.s.players[role];
    if (this.s.over && !['speak', 'line-edit', 'chat', 'chat-edit', 'read', 'memo', 'memo-del', 'rewind'].includes(a.type)) return;
    switch (a.type) {
      case 'go': return this.onGo(role);
      case 'choose': return this.onChoose(role, a.choice);
      case 'say': return this.onSay(role, a.text);
      case 'name': return this.onNaming(role, a.text);
      case 'rewind': return this.onRewind(role);
      case 'speak': return this.onSpeak(role, a.mode, a.text);
      case 'give': return this.onGive(role, a.item);
      case 'npc-gift': return this.onNpcGift(role, a.item, a.gift === true);
      case 'use': return this.onUse(role, a.item, a.from, a.gift);
      case 'exit': return this.onExit(role, a.exit);
      case 'jpick': return this.onJointPick(role, a.choice, Boolean(a.force));
      case 'jsplit': return this.onJointSplit(role);
      case 'jgo': return this.onJointGo(role);
      case 'claim': return this.onClaim(role, a.slot);
      case 'board': return this.onBoard(role, a.op, a.id);
      case 'fronts': return this.onFronts(role, a);
      case 'chase': return this.onChase(role, a);
      case 'relic': return this.onRelic(role, a);
      case 'sail': return this.onSail(role, a);
      case 'ledger': return this.onLedger(role, a);
      case 'vouch': return this.onVouch(role, a);
      case 'oath': return this.onOath(role, a);
      case 'tea': return this.onTea(role, a);
      case 'sham': return this.onSham(role, a);
      case 'sign': return this.onSign(role, a);
      case 'toss': return this.onToss(role, a);
      case 'pages': return this.onPages(role, a);
      case 'dials': return this.onDials(role, a);
      case 'dispatch': return this.onDispatch(role, a);
      case 'cross': return this.onCross(role, a);
      case 'mics': return this.onMics(role, a);
      case 'hint': return this.onHint(role);
      case 'code': return this.onCode(role, a.text);
      case 'chat': return this.onChat(role, a.text, a.ts, a.room || null);
      case 'chat-edit': return this.onChatEdit(role, a.id, a.text);
      case 'line-edit': return this.onLineEdit(role, a.lid, a.text);
      case 'read': return this.onRead(role, a.ts);
      case 'stow': return this.onStow(role, a.item, a.to, a.gift);
      case 'gift': return this.onGift(role, a.item, a.msg, a.from, a.gift);
      case 'pay': return this.onPay(role, a.amount, a.msg);
      case 'buy': return this.onBuy(role, a.item);
      case 'cook': return this.onCook(role, a.recipe, a.rare);
      case 'memo': return this.onMemo(role, a.text, a.imp);
      case 'reveal': return this.onReveal(role, a.id);
      case 'memo-del': return this.onMemoDel(role, a.idx);
      case 'dpick': return this.onDayPick(role, a.pick);
      case 'dans': return this.onDayAnswer(role, Boolean(a.yes));
      case 'b-close': return this.onBattleClose(role);
      // 일상
      case 'daily': return this.onDaily(role, a.id);
      case 'daily-ask': return this.onDailyAsk(role, a.pick);
      case 'leave': return this.onLeave(role);
      case 'hub-ready': return this.onHubReady(role, Boolean(a.on));
      case 'res-close': return this.onCloseRes(role);
      case 'inv-ans': return this.onInviteAnswer(role, Boolean(a.yes));
      case 'inv-cancel': return this.onInviteCancel(role);
      case 'tog': return this.onTogether(role, a.id);
      case 'tog-leave': return this.onTogetherLeave(role);
      case 'pbuy': return this.onPlaceBuy(role, a.item);
      case 'order': return this.onOrder(role, a.smith, a.idx);
      case 'pickup': return this.onPickup(role, a.idx);
      case 'yoon': return this.onYoonGift(role);
      case 'bid': return this.onBid(role, a.level);
      case 'auc-start': return this.onAuctionStart(role);
      case 'abid': return this.onAuctionBid(role, a.n);
      case 'meet-end': return this.onRoomEnd(role);
      case 'gate': return this.onGateEvent(role, a.mode);
      case 'luck': return this.onLuck(role);
      // 장비·칭호·버리기
      case 'equip': return this.onEquip(role, a.item, a.idx, a.from, a.gift);
      case 'unequip': return this.onUnequip(role, a.slot, a.idx);
      case 'drop': return this.onDrop(role, a.item, a.from, a.gift);
      case 'title': return this.onMainTitle(role, a.t);
      case 'b-decl':
      case 'b-share':
      case 'b-alert':
      case 'b-ally':
      case 'b-undo':
      case 'b-beat':
      case 'b-tug':
      case 'b-odds':
      case 'b-duet':
      case 'b-rec':
      case 'b-pole':
      case 'b-relay':
      case 'b-name':
      case 'b-rule':
      case 'b-bind':
      case 'b-evac':
      case 'b-cut':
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
    const node = sceneFor(this.node(id), p.charId);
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
    if (node.checkpoint) this.compileRecord(role, node.checkpoint === true ? `${this.recordTitle(node.chap)} · 「${node.title || '다음 장면'}」 전까지` : node.checkpoint);
    // 장면의 시각 (사람마다 자기 시계. 한 장면에 한 번)
    p.clockDone ||= {};
    if (node.clock && !p.clockDone[id]) { p.clockDone[id] = true; this.advanceClock(role, node.clock); }
    // 날씨: 장면이 정한 날씨, 탑 안이면 하늘이 없다, 일상은 그날의 날씨, 아니면 맑음
    p.weather = node.weather || (node.harsh || /^\d+층/.test(node.place || '') ? 'tower' : node.type === 'hub' ? weatherOf(p.clock.day) : 'clear');
    if (node.effects) this.applyEffects(role, node.effects);
    // 조건부 효과 (그 캐릭터만, 그 조건일 때만)
    for (const e of node.effectsIf || []) if (meets(e.if, this.ctx(role))) this.applyEffects(role, e.effects || e);
    // 한 번만 (두 사람 중 누구든 조건이 맞으면, 처음 들어올 때 한 번): 플래그·신뢰도는 한 번, 메모·지식은 두 사람 모두
    (node.once || []).forEach((e, i) => {
      const key = `${id}#${i}`;
      this.s.onceDone ||= {};
      if (this.s.onceDone[key] || !meets(e.if, ctxUnion(this.s))) return;
      this.s.onceDone[key] = true;
      const { if: _c, memo, know, lines, rel, ...rest } = e;
      this.applyEffects(role, rest);
      for (const rr of this.alive()) {
        if (memo || know || rel) this.applyEffects(rr, { memo, know, rel });
        if (lines) this.journalLines(rr, lines);
      }
    });
    // 일지: 본문 + 조건 묘사
    if (node.title) this.journal(role, { k: 'scene', t: node.title, place: node.place || '' });
    this.journalLines(role, pagesOf(node.text, node.views, ctx).flat());
    // 은닉 정보 (각자에게만)
    for (const sec of [].concat(node.secret || [])) {
      if (!meets(sec.if, ctx) || p.secrets.some((x) => x.id === sec.id)) continue;
      p.secrets.push({ id: sec.id, title: sec.title, text: sec.text.map((t) => fillText(t, this.s, role)), at: id });
      this.journal(role, { k: 'secret', t: sec.title, body: sec.text.map((t) => fillText(t, this.s, role)) });
      this.toast(`비밀 정보: ${sec.title}`, role);
      p.memos.push({ t: `[비밀] ${sec.title}`, imp: true, at: p.at, sec: sec.id, day: p.clock?.day ?? 1 });
    }
    if (node.type === 'hub') {
      if (node.endless) this.compileRecord(role, this.recordTitle(node.chap));
      return this.hubEnter(role, node);
    }
    if (node.end) {
      this.compileRecord(role, node.end === true ? this.recordTitle(node.chap) : node.end);
      p.stage = 'end';
      if (this.alive().every((r) => this.s.players[r].stage === 'end')) this.s.over = 'clear';
      return;
    }
    if (node.joint || node.type === 'battle' || node.type === 'day') {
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
    if (node.joint || node.type === 'battle' || node.type === 'day') return;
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
    if (r.roll.stat || r.lines.length || r.fx.hp || r.fx.mp || r.fx.gold) p.carry = { ...r, at: to, label: r.roll.label };
    this.emit();
  }

  // 판정하고 결과를 적용한다. 결과 객체를 돌려준다 (화면용)
  async resolveChoice(role, choice, { help = false, force = false } = {}) {
    const p = this.s.players[role];
    const roll = { label: fillText(choice.label, this.s, role) };
    let outcome = 'success';
    // 조건을 채웠으면 굴리지 않고 자동 성공 (예: 강성구 신뢰도 2 이상, 역폭주 차단코드)
    const auto = choice.stat && choice.autoIf && meets(choice.autoIf, this.ctx(role));
    if (auto) { roll.auto = choice.autoWhy || '조건 충족'; this.journal(role, { k: 'roll', t: `자동 성공 (${roll.auto})` }); }
    if (choice.stat && !auto) {
      const die = await this.roll(20);
      // stat이 여럿이면 (예: 감각 또는 정신) 그중 높은 쪽으로 판정한다
      const keys = [].concat(choice.stat);
      const stat = keys.reduce((a, k) => (statVal(p.char, k) > statVal(p.char, a) ? k : a), keys[0]);
      const sv = statVal(p.char, stat);
      const eq = eqFx(p, this.ch).check || 0; // 장비의 판정 보정
      const bonus = checkBonus(sv) + eq;
      const ctx = this.ctx(role);
      // 상황 보정: 물건·플래그(bonusIf), 같은 선택 도움(helpNext), 공유된 비밀 수(sharedBonus), 과부하 3단계 이상 -2
      const extra = [];
      for (const b of choice.bonusIf || []) if (meets(b.if, ctx)) extra.push({ n: b.n, why: b.why || '' });
      if (p.vars.helpNext) { extra.push({ n: p.vars.helpNext, why: '같은 선택 · 도움' }); delete p.vars.helpNext; }
      if (choice.sharedBonus) {
        const n = Object.keys(this.s.flags).filter((k) => k.startsWith('shared_') && this.s.flags[k]).length;
        if (n) extra.push({ n: n * choice.sharedBonus, why: `공유된 비밀 ${n}장` });
      }
      if ((p.vars.over || 0) >= 3) extra.push({ n: -2, why: '과부하 임계' });
      if (p.vars.afterOver?.lv) extra.push({ n: -p.vars.afterOver.lv, why: `과부하 후유증 「${AFTER_NAMES[p.vars.afterOver.lv]}」` });
      if (p.vars.nextCheck) { extra.push({ n: p.vars.nextCheck, why: p.vars.nextCheckWhy || '준비' }); delete p.vars.nextCheck; delete p.vars.nextCheckWhy; }
      let dc = choice.dc;
      for (const d of choice.dcIf || []) if (meets(d.if, ctx)) { dc += d.n; extra.push({ n: 0, why: `${d.why || '조건'}: 난이도 ${d.n > 0 ? '+' : ''}${d.n}` }); }
      const plus = extra.reduce((a, x) => a + x.n, 0);
      const total = die + bonus + plus + (help ? HELP_BONUS : 0) - (force ? FORCE_PENALTY : 0);
      Object.assign(roll, { stat, die, statVal: sv, bonus, eq, total, dc, help, force, extra: extra.filter((x) => x.why) });
      if (die === 20) outcome = 'crit';
      else if (die === 1) outcome = 'critFail';
      else outcome = total >= dc ? 'success' : 'fail';
    }
    roll.outcome = outcome;
    const res = choice.results || {};
    let r;
    // 대성공·대실패: 이야기에 따로 적힌 결과가 없으면 성공·실패와 같은 결과 (대본에 없는 보상·대가는 붙이지 않는다)
    const extra = [];
    if (outcome === 'crit') r = res.crit ? { ...res.crit } : { ...(res.success || {}) };
    else if (outcome === 'critFail') r = res.critFail ? { ...res.critFail } : { ...(res.fail || res.success || {}) };
    else r = { ...((outcome === 'success' ? res.success : res.fail) || res.success || {}) };
    r = r || {};
    // 여러 결과 중 하나 (같은 일상을 다시 해도 보상이 달라진다)
    if (Array.isArray(r.oneOf)) {
      const ctx0 = this.ctx(role);
      const pool = r.oneOf.filter((v) => !v.if || meets(v.if, ctx0));
      const v = pool[Math.floor(Math.random() * pool.length)] || {};
      const { if: _drop, ...rest } = v;
      r = { ...rest };
    }
    if (choice.narr) this.journal(role, { k: 'choice', t: fillText(choice.narr, this.s, role) });
    if (roll.stat) this.journal(role, { k: 'roll', t: `${statName(roll.stat)} 판정 d20(${roll.die}) + ${roll.bonus}${(roll.extra || []).filter((x) => x.n).map((x) => ` ${x.n > 0 ? '+' : ''}${x.n}(${x.why})`).join('')}${roll.help ? ` +${HELP_BONUS}(도움)` : ''}${roll.force ? ` -${FORCE_PENALTY}(강행)` : ''} = ${roll.total} / ${roll.dc} → ${{ crit: '대성공', success: '성공', fail: '실패', critFail: '대실패' }[outcome]}` });
    const lines = [...(r.lines || (r.text ? [r.text] : []))];
    if (r.linesBy?.[p.charId]) lines.push(...[].concat(r.linesBy[p.charId]));
    lines.push(...extra);
    // 강행했다가 실패하면 무리한 대가를 치른다
    if (force && (outcome === 'fail' || outcome === 'critFail')) {
      const pen = choice.forceFail || { hp: -Math.max(4, Math.round(p.maxHp * 0.15)), food: -10, lines: ['의견을 꺾고 밀어붙인 결과다. 무리한 만큼 몸이 대가를 치른다.'] };
      lines.push(...[].concat(pen.lines || []));
      r = { ...r, hp: (r.hp || 0) + (pen.hp || 0), food: (r.food || 0) + (pen.food || 0), flag: [].concat(r.flag || [], pen.flag || []) };
      roll.penalty = pen.hp || 0;
    }
    // 조건부 효과(when)는 효과를 주기 전 상태로 따지고, 그 줄을 결과에 보여 준다
    if (r.when) {
      const wctx = this.ctx(role);
      const hits = r.when.filter((w) => meets(w.if, wctx));
      for (const w of hits) if (w.lines) lines.push(...[].concat(w.lines));
      r = { ...r, when: hits.map(({ if: _c, lines: _l, ...fx }) => fx) };
    }
    this.journalLines(role, lines);
    this.applyEffects(role, r);
    if (outcome === 'crit') this.grantTitle(role, '주사위의 총아');
    // 결과에 붙은 은닉 정보
    for (const sec of [].concat(r.secret || [])) {
      if (!meets(sec.if, this.ctx(role)) || p.secrets.some((x) => x.id === sec.id)) continue;
      p.secrets.push({ id: sec.id, title: sec.title, text: sec.text.map((t) => fillText(t, this.s, role)), at: p.at });
      this.journal(role, { k: 'secret', t: sec.title, body: sec.text.map((t) => fillText(t, this.s, role)) });
      this.toast(`비밀 정보: ${sec.title}`, role);
      p.memos.push({ t: `[비밀] ${sec.title}`, imp: true, at: p.at, sec: sec.id, day: p.clock?.day ?? 1 });
    }
    return { roll, lines, fx: { hp: r.hp || 0, mp: r.mp || 0, gold: r.gold || 0, food: r.food || 0, item: r.item || null, vars: r.add || r.addBoth ? { ...(r.addBoth || {}), ...(r.add || {}) } : null }, to: r.to || null, choiceId: choice.id, openSecrets: Boolean(r.openSecrets) };
  }

  // 효과: hp, mp, flag, know, item(들), take, title
  applyEffects(role, r) {
    if (!r) return;
    const p = this.s.players[role];
    // 털어놓기: 아직 말하지 않은 비밀을 모두 동료에게 보여 준다
    if (r.revealAll) for (const sec of (p.secrets || []).filter((x) => !x.shared)) this.onReveal(role, sec.id);
    // 결과 안의 조건부 효과: when [{if, lines, ...효과}] (그 사람 기준으로 따진다)
    if (r.when) {
      const ctx = this.ctx(role);
      const hits = r.when.filter((w) => meets(w.if, ctx));
      r = { ...r, when: null };
      for (const w of hits) {
        const { if: _c, lines, ...fx } = w;
        if (lines) this.journalLines(role, lines);
        this.applyEffects(role, fx);
      }
    }
    // 이야기 속 부상으로는 죽지 않는다 (1은 남긴다). 목숨이 걸린 결과만 lethal로 표시한다.
    // 이야기의 hp·mp 수치는 예전 눈금으로 적혀 있다 → 지금 눈금(전투와 같은)으로 늘려서 적용
    const K = hpScale(p.char);
    if (r.hp) p.hp = Math.min(p.maxHp, Math.max(r.lethal ? 0 : Math.min(1, p.hp), p.hp + Math.round(r.hp * K.hp)));
    if (r.mp) p.mp = Math.max(0, Math.min(p.maxMp, p.mp + Math.round(r.mp * K.mp)));
    // 본 게임: 능력이 자란다 (characters.json의 grow 표). 저장에 남고, 이어하기에서도 다시 입혀진다
    if (r.grow && !(p.grown ||= []).includes(r.grow)) {
      p.grown.push(r.grow);
      const told = applyGrown(p.char, [r.grow]);
      this.refreshMax?.(role);
      if (told) { this.journal(role, { k: 'sys', t: `능력이 자랐다. ${told}` }); this.toast(`능력이 자랐다: ${told}`, role); }
    }
    if (r.hpTo != null) p.hp = Math.max(0, Math.min(p.maxHp, r.hpTo));
    if (r.maxHp) { const d = Math.round(r.maxHp * K.hp); p.maxHp += d; p.hp += d; }
    if (r.hpFull) p.hp = p.maxHp;
    if (r.hpPct) p.hp = Math.max(p.hp, Math.round(p.maxHp * r.hpPct)); // 적어도 이만큼은 돌아온다 (싸움에서 진 뒤의 장면 등)
    if (r.mpPct) p.mp = Math.max(0, Math.min(p.maxMp, Math.max(p.mp, Math.round(p.maxMp * r.mpPct))));
    // 과부하 0~5단계 · 침식 0~100% (전투 밖에서도 남는다)
    if (r.over) this.addOver(role, r.over);
    if (r.easeAfter) this.easeAftermath(role, '의료원 진료');
    if (r.overTo != null) p.vars.over = Math.max(0, Math.min(5, r.overTo));
    if (r.ero) this.addEro(role, r.ero);
    // NPC 신뢰도 (캐릭터마다 따로 쌓인다)
    if (r.rel) {
      const me = this.s.players[role];
      me.rel ||= {};
      for (const [k, v] of Object.entries(r.rel)) {
        me.rel[k] = (me.rel[k] || 0) + v;
        const nm = NPC_NAMES[k] || k;
        this.journal(role, { k: 'sys', t: `${me.char.name}에 대한 ${nm} 신뢰도 ${v > 0 ? '+' : ''}${v} (지금 ${me.rel[k]})` });
      }
    }
    // 두 사람 모두에게 (예: '두 PC 모두 침식 +20%')
    if (r.both) for (const rr of this.alive()) this.applyEffects(rr, { ...r.both });
    // 플래그 이름의 {char}는 그 일을 한 사람의 id로 바뀐다 (한 사람 몫의 표시)
    for (const f of [].concat(r.flag || [])) this.s.flags[String(f).replace('{char}', p.charId)] = true;
    for (const k of [].concat(r.know || [])) p.know[k] = true;
    for (const it of [].concat(r.item || [])) {
      this.addItem(role, it, 1);
      const name = this.itemName(it);
      this.journal(role, { k: 'sys', t: `「${name}」을(를) 얻었다.` });
      this.toast(`획득: ${name}`, role);
    }
    for (const it of [].concat(r.take || [])) this.takeItem(p, it);
    // 동료에게 건넨다 (내게 있을 때만)
    for (const it of [].concat(r.give || [])) {
      const o = other(role);
      if (this.s.players[o].dead || !(haveItem(p, it) > 0)) continue;
      this.takeItem(p, it);
      this.addItem(o, it, 1);
      this.toast(`${p.char.name}에게서: ${this.itemName(it)}`, o);
    }
    if (r.gold) {
      p.gold = Math.max(0, (p.gold || 0) + r.gold);
      this.journal(role, { k: 'sys', t: r.gold > 0 ? `${fmtG(r.gold)} G를 받았다. (소지금 ${fmtG(p.gold)} G)` : `${fmtG(-r.gold)} G를 썼다. (소지금 ${fmtG(p.gold)} G)` });
      if (r.gold > 0) this.toast(`+${fmtG(r.gold)} G`, role);
    }
    if (r.food) p.food = Math.max(0, Math.min(FOOD_MAX, (p.food ?? 0) + r.food));
    if (r.food > 0 && p.restOwed && p.food > HUNGRY && !(r.healFull || r.rest)) {
      if (p.restOwed === 'full') { p.hp = p.maxHp; p.mp = p.maxMp; } else { p.hp = Math.min(p.maxHp, p.hp + Math.round(p.maxHp / 2)); p.mp = Math.min(p.maxMp, p.mp + Math.round(p.maxMp / 2)); }
      p.restOwed = null;
      this.journal(role, { k: 'sys', t: '배가 차니 미뤄 둔 휴식이 몸에 돈다. 체력이 돌아왔다.' });
    }
    for (const m of [].concat(r.memo || [])) this.addMemo(role, m);
    if (r.title) this.grantTitle(role, r.title);
    if (r.healFull || r.rest) {
      // 배가 고프면(포만도 50 이하) 쉬어도 체력이 돌아오지 않는다
      if ((p.food ?? 100) <= HUNGRY) {
        p.mp = r.healFull ? p.maxMp : Math.min(p.maxMp, p.mp + Math.round(p.maxMp / 2));
        p.restOwed = r.healFull ? 'full' : (p.restOwed || 'half');
        this.journal(role, { k: 'sys', t: `배가 고파서 몸이 회복되지 않는다. (포만도 ${Math.round(p.food)} / ${FOOD_MAX}) 뭘 먹고 배가 차면 그때 몸이 풀린다.` });
        this.toast('배가 고파 체력이 회복되지 않는다. 뭘 좀 먹자', role);
      } else if (r.healFull) { p.hp = p.maxHp; p.mp = p.maxMp; p.restOwed = null; }
      else { p.hp = Math.min(p.maxHp, p.hp + Math.round(p.maxHp / 2)); p.mp = Math.min(p.maxMp, p.mp + Math.round(p.maxMp / 2)); }
    }
    if (r.meal) this.setMeal(role, r.meal, r.meal === 'good' ? '맛있는 한 끼' : '이상한 것');
    // 컨디션: 큰 사건(정신적으로 몰리는 일)은 나쁨, 좋은 일은 좋음. cond: 'bad' | 'good' | 'normal' (condWhy로 까닭)
    if (r.cond) this.setCond(role, r.cond, r.condWhy || '');
    if (r.clock) this.advanceClock(role, r.clock);
    for (const d of [].concat(r.drop || [])) this.dropLoot(role, d);
    if (r.set) Object.assign(p.vars, r.set);
    // 게이지 변수(주목도·흥미도 등)는 0~최댓값 안에서만 움직인다. 일상(공통 장)에서 오를 때도 같다
    const meters = [].concat(this.chapOf(p.at)?.meter || []);
    const clampVar = (k, n) => {
      const m = meters.find((x) => x.var === k);
      const max = m ? (m.max ?? 100) : VAR_MAX[k];
      return max != null ? Math.max(0, Math.min(max, n)) : n;
    };
    if (r.add) for (const [k, v] of Object.entries(r.add)) p.vars[k] = clampVar(k, (p.vars[k] || 0) + v);
    if (r.addBoth) {
      for (const rr of this.alive()) {
        const vars = this.s.players[rr].vars;
        for (const [k, v] of Object.entries(r.addBoth)) vars[k] = clampVar(k, (vars[k] || 0) + v);
      }
    }
    // 누군가 동료인 척 보낸 메시지 (받는 사람에게만 보인다)
    if (r.fakeMsg) this.pushChat({ from: other(role), to: role, text: fillText(r.fakeMsg, this.s, role), fake: true });
    if (r.sysMsg) this.pushChat({ from: 'sys', to: role, text: fillText(r.sysMsg, this.s, role) });
    // 동료가 아닌 사람에게서 온 문자 (엄마, 관리국 등)
    // mine: true면 내가 그 사람에게 보낸 문자 (그 사람과의 대화방에 내 말풍선으로 남는다)
    for (const m of [].concat(r.npcMsg || [])) {
      if (m.mine) this.pushChat({ from: role, npc: m.who, to: role, text: fillText(m.text, this.s, role) });
      else this.pushChat({ from: 'npc', who: m.who, to: role, text: fillText(m.text, this.s, role) });
    }
    // 이야기 속에서 생긴 단체 대화방: 채팅 목록에 방이 생기고, 두 사람 다 그 방에 말할 수 있다
    // group: {id, name, members:[이름], msgs:[{who, t}]}  (두 사람에게 한 번만 쌓인다)
    if (r.group?.id) {
      const g = ((this.s.groups ||= {})[r.group.id] ||= { name: r.group.name || '단체방', members: r.group.members || [], seeded: {} });
      if (r.group.name) g.name = r.group.name;
      if (r.group.members) g.members = r.group.members;
      const sig = JSON.stringify(r.group.msgs || []);
      if (!g.seeded[sig]) {
        g.seeded[sig] = true;
        for (const m of r.group.msgs || []) this.pushChat({ from: 'npc', who: m.who, room: r.group.id, text: fillText(m.t, this.s, role) });
      }
    }
    if (p.hp === 0 && !p.dead) this.kill(role);
  }

  // 비밀 공개: 상대 화면에 그 비밀이 「공유됨」으로 남는다. 직접 누르기 전에는 절대 붙지 않는다
  onReveal(role, id) {
    const p = this.s.players[role];
    const sec = p.secrets.find((x) => x.id === id);
    if (!sec || sec.shared || p.dead) return;
    const o = other(role);
    const q = this.s.players[o];
    sec.shared = true;
    sec.sharedAt = p.at;
    this.s.flags[`shared_${id}`] = true;
    q.heard ||= [];
    if (!q.heard.some((x) => x.id === id)) q.heard.push({ id, title: sec.title, text: sec.text, from: p.char.name, at: q.at });
    this.journal(role, { k: 'sys', t: `비밀 「${sec.title}」을(를) ${q.char.name}에게 털어놓았다. (공유됨)` });
    if (!q.dead) {
      q.memos.push({ t: `[공유됨] ${p.char.name}이(가) 털어놓은 비밀 「${sec.title}」`, imp: true, at: q.at, heard: id, day: q.clock?.day ?? 1 });
      this.journal(o, { k: 'secret', t: `${p.char.name}이(가) 털어놓은 비밀 · ${sec.title}`, body: sec.text });
      this.toast(`${p.char.name}이(가) 비밀을 털어놓았다: ${sec.title}`, o);
    }
    this.emit();
  }

  // 전투가 과부하 상태로 끝났을 때. 1단계 열감, 2단계 경련, 3단계 회로 손상
  overAftermath(role, lv) {
    const p = this.s.players[role];
    const cur = p.vars.afterOver;
    const nlv = Math.min(3, Math.max(cur?.lv || 0, lv) + (cur ? 1 : 0));
    const left = { 1: 1, 2: 2, 3: 3 }[nlv];
    p.vars.afterOver = { lv: nlv, left: Math.max(left, cur?.left || 0) };
    const name = AFTER_NAMES[nlv];
    if (nlv === 1) {
      p.mp = Math.round(p.mp * 0.6);
    } else if (nlv === 2) {
      p.mp = Math.round(p.mp * 0.3);
      p.hp = Math.max(1, p.hp - Math.round(p.maxHp * 0.12));
      this.setCond(role, 'bad', '과부하 후유증 (경련)');
    } else {
      p.mp = 0;
      p.hp = Math.max(1, p.hp - Math.round(p.maxHp * 0.25));
      p.vars.strain = (p.vars.strain || 0) + 1;
      this.setCond(role, 'bad', '과부하 후유증 (회로 손상)');
    }
    this.journal(role, { k: 'sys', t: `과부하 ${lv}단계로 전투가 끝났다. 후유증 「${name}」: ${AFTER_DESC[nlv]} (다음 전투 ${p.vars.afterOver.left}번까지. 「백야」 회복제나 의료원 진료로 한 단계 낫는다)` });
    this.toast(`후유증 「${name}」`, role);
  }

  // 후유증 한 단계 낫기 (백야 회복제·의료원)
  easeAftermath(role, why) {
    const p = this.s.players[role];
    const a = p.vars.afterOver;
    if (!a) return;
    a.lv -= 1;
    if (a.lv <= 0) { delete p.vars.afterOver; this.journal(role, { k: 'sys', t: `${why}: 과부하 후유증이 나았다.` }); }
    else this.journal(role, { k: 'sys', t: `${why}: 과부하 후유증이 「${AFTER_NAMES[a.lv]}」(으)로 가벼워졌다.` });
  }

  addOver(role, n) {
    const p = this.s.players[role];
    const before = p.vars.over || 0;
    p.vars.over = Math.max(0, Math.min(5, before + n));
    if (p.vars.over !== before) this.journal(role, { k: 'sys', t: `과부하 ${before} → ${p.vars.over}단계 (${OVER_NAMES[p.vars.over]})` });
  }

  addEro(role, n) {
    const p = this.s.players[role];
    const before = p.vars.ero || 0;
    p.vars.ero = Math.max(0, Math.min(100, before + n));
    if (p.vars.ero !== before) this.journal(role, { k: 'sys', t: `침식 ${before}% → ${p.vars.ero}%` });
  }

  // 컨디션 바꾸기: 좋음은 하루(24시간) 가고, 나쁨은 푹 자거나 좋은 일이 있어야 풀린다
  setCond(role, cond, why = '') {
    const p = this.s.players[role];
    if (!COND[cond] || p.dead) return;
    const before = p.cond || 'normal';
    p.cond = cond;
    p.condWhy = why;
    p.condUntil = cond === 'good' ? absH(p.clock) + 24 : null;
    if (before !== cond) {
      this.journal(role, { k: 'sys', t: `컨디션: ${COND[cond].name}${why ? ` (${why})` : ''}` });
      this.toast(`컨디션 ${COND[cond].name}${why ? ` · ${why}` : ''}`, role);
    }
  }

  // 푹 자고 일어났다: 나쁜 컨디션은 풀리고, 가끔 아주 좋은 날이 있다 (행운이 높을수록 자주)
  async wakeUp(role) {
    const p = this.s.players[role];
    if (p.dead) return;
    if (p.cond === 'bad') {
      if (p.hp >= p.maxHp * 0.6) this.setCond(role, 'normal', '푹 자고 나니 한결 낫다');
      return;
    }
    const die = await this.roll(100);
    const chance = 12 + checkBonus(statVal(p.char, 'luck'));
    if (die <= chance) this.setCond(role, 'good', '아침부터 몸이 가볍다');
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
    const t = String(text || '').trim().slice(0, SAY_MAX);
    if (p.dead) return;
    // node.keep: 적은 글을 이름표처럼 남겨 둔다. 뒤의 글에서 {name:열쇠_캐릭터|기본}으로 꺼낸다
    if (node.type === 'say' && node.keep && t) this.s.names = { ...(this.s.names || {}), [`${node.keep}_${p.char.id}`]: t.replace(/[\s{}<>|]+/g, ' ').trim().slice(0, node.keepMax || 60) };
    if (node.type === 'say' && p.stage === 'read' && !node.joint) {
      if (t) this.journal(role, { k: 'say', who: p.char.name, t, lid: this.lineId() });
      else this.journal(role, { k: 'choice', t: fillText(node.silent || '{me}은(는) 아무 말도 하지 않았다.', this.s, role) });
      // 말했을 때와 말하지 않았을 때의 결과가 다른 장면 (74층의 문 등)
      const fx = t ? node.onSaid : node.onSilent;
      const to = this.resolveNext(node.next, role);
      if (fx) {
        const lines = [].concat(fx.lines || []).map((x) => fillText(x, this.s, role));
        this.journalLines(role, lines);
        this.applyEffects(role, fx);
        p.carry = { roll: {}, lines, fx: { hp: fx.hp || 0 }, at: to, label: t ? '말했다' : '말하지 않았다' };
      }
      if (to) this.enter(role, to);
      return this.emit();
    }
    // 함께 있는 장면의 말하기 칸
    if (this.s.joint?.node === p.at && node.type === 'say' && t) {
      this.sayJoint(role, t);
      // 함께 말하는 장면에서도 말했을 때의 결과(고백 등)를 처음 한 번만 적용한다
      if (!this.s.joint.saidBy[role] && node.onSaid) this.jointSayFx(role, node.onSaid);
      this.s.joint.saidBy[role] = true;
      return this.emit();
    }
  }

  // 'naming' 장면: 두 사람이 같은 이름을 적으면 그 이름이 이야기에 남는다 ({name:열쇠}로 본문에 들어간다)
  onNaming(role, text) {
    const p = this.s.players[role];
    const j = this.s.joint;
    if (!j || j.node !== p.at || p.dead || j.named) return;
    const node = this.node(j.node);
    if (node.type !== 'naming') return;
    const t = String(text || '').replace(/[\s{}<>]+/g, ' ').trim().slice(0, node.max || 10);
    if (!t) return;
    j.names = { ...(j.names || {}), [role]: t };
    const alive = this.alive();
    if (alive.every((r) => j.names[r] === t)) {
      this.s.names = { ...(this.s.names || {}), [node.key]: t };
      j.named = t;
      for (const r of alive) this.journal(r, { k: 'choice', t: fillText(node.okNarr || '두 사람이 이름을 적었다.', this.s, r) });
    }
    this.emit();
  }

  // 엔딩에서 마지막 선택으로 되돌아가기: 두 사람이 모두 누르면 그 장면부터 다시 (node.rewind = {to, clock, clear, take})
  onRewind(role) {
    const p = this.s.players[role];
    const R = this.node(p.at)?.rewind;
    if (!R || p.stage !== 'end') return;
    this.s.rewind = { ...(this.s.rewind || {}), [role]: true };
    const alive = this.alive();
    if (!alive.every((r) => this.s.rewind[r] && this.s.players[r].stage === 'end')) return this.emit();
    this.s.rewind = null;
    this.s.over = null;
    this.s.joint = null;
    for (const f of R.clear || []) delete this.s.flags[f];
    for (const r of alive) {
      const q = this.s.players[r];
      for (const it of R.take || []) { delete q.items[it]; }
      q.clock = { ...q.clock, ...R.clock };
      // 고른 뒤의 장면들은 처음 보는 것처럼 다시 흐른다
      for (const k of Object.keys(q.clockDone || {})) if ((R.again || []).some((x) => k.startsWith(x))) delete q.clockDone[k];
      this.journal(r, { k: 'sys', t: '마지막 장의 잉크가 마르기 전으로 돌아왔다.' });
    }
    for (const r of alive) this.enter(r, R.to);
    this.emit();
  }

  jointSayFx(role, fx) {
    const lines = [].concat(fx.lines || []).map((x) => fillText(x, this.s, role));
    this.journalLines(role, lines);
    this.applyEffects(role, fx);
  }

  sayJoint(role, t) {
    const p = this.s.players[role];
    const lid = this.lineId();
    this.s.joint.said.push({ role, who: p.char.name, t, lid });
    this.journal(role, { k: 'say', who: p.char.name, t, lid });
    const o = other(role);
    if (!this.s.players[o].dead) this.journal(o, { k: 'heard', who: p.char.name, t, lid });
  }

  // 잡담: 두 플레이어끼리만 보는 말. 어디에 있든 상대에게 가고, NPC(AI 포함)와 이야기에는 아무 영향이 없다
  onBanter(role, t) {
    const who = this.s.players[role].char.name;
    const lid = this.lineId();
    for (const r of ROLES) this.journal(r, { k: 'ooc', role, who, t, lid });
    this.emit();
  }

  // 벽이 종이인 데 (본 게임 30챕터, 챕터의 wall): 소리 내어 한 말은 벽에 활자로 찍힌다. 두 사람의 이름은 문틀에서 벗겨져 찍히지 않는다
  wallPrint(role, t) {
    const p = this.s.players[role];
    if (p.dead || !this.chapOf(p.at)?.wall || this.node(p.at)?.wallOff) return;
    const out = t.replace(/강태하|신한령/g, '□□□').replace(/태하|한령/g, '□□').slice(0, 80);
    this.s.wall = [...(this.s.wall || []), { r: role, t: out }].slice(-6);
  }

  // 대사칸: 대사(say) / 잡담(ooc) / 생각(think)
  onSpeak(role, mode, text) {
    const p = this.s.players[role];
    let t = String(text || '').trim().slice(0, SAY_MAX);
    if (!t) return;
    if (this.s.battle?.names && mode !== 'think') t = this.maskSay(role, t);
    if (mode === 'ooc') return this.onBanter(role, t);
    if (mode !== 'think') this.wallPrint(role, t);
    // 전투 중: 말은 동료에게 들리고(전투 기록과 말풍선), 생각은 나만 본다
    if (this.s.battle && p.stage === 'battle' && !p.dead) {
      const b = this.s.battle;
      const u = b.units.find((x) => x.id === role);
      const lid = this.lineId();
      if (mode === 'think') {
        this.journal(role, { k: 'think', t, lid });
        const loud = this.chapOf(p.at)?.thoughtsLoud;
        b.lines.push({ k: 'think', to: loud ? undefined : role, who: p.char.name, role, t, lid });
        this.battle?.pop(u, t, 'think', role);
      } else {
        this.journal(role, { k: 'say', who: p.char.name, t, lid });
        const o = other(role);
        if (!this.s.players[o].dead) this.journal(o, { k: 'heard', who: p.char.name, t, lid });
        b.lines.push({ k: 'say', who: p.char.name, role, t, lid });
        this.battle?.pop(u, t, 'say');
      }
      if (b.lines.length > 400) b.lines.shift();
      return this.emit();
    }
    if (mode === 'think' || p.dead) {
      const lid = this.lineId();
      this.journal(role, { k: 'think', t, lid });
      // 숨긴 말이 소리를 내는 곳: 속마음이 동료에게 들린다
      const loud = !p.dead && this.chapOf(p.at)?.thoughtsLoud;
      const o = other(role);
      if (loud && !this.s.players[o].dead) {
        this.journal(o, { k: 'heard', who: `${p.char.name}의 속마음`, t, lid });
        this.toast(`들려온 속마음 · ${p.char.name}: ${t.slice(0, 40)}`, o);
        const meter = [].concat(this.chapOf(p.at)?.meter || [])[0];
        if (meter?.thinkAdd) this.applyEffects(role, { addBoth: { [meter.var]: meter.thinkAdd } });
      }
      return this.emit();
    }
    const node = this.node(p.at);
    if (node?.type === 'talk' && this.talkActive(role)) return this.talkSay(role, t);
    if (this.s.joint?.node === p.at && !node?.apart) {
      this.sayJoint(role, t);
      this.signHeard(role);
      return this.emit();
    }
    // 일상에서 함께 있는 자리 (우연한 만남, 집): 서로에게 들린다
    if (this.roomSay?.(role, t)) return this.emit();
    // 같은 엔딩 화면에 나란히 있을 때도 서로에게 들린다
    const o = other(role), q = this.s.players[o];
    if (p.stage === 'end' && q.stage === 'end' && q.at === p.at && !q.dead) {
      const lid = this.lineId();
      this.journal(role, { k: 'say', who: p.char.name, t, lid });
      this.journal(o, { k: 'heard', who: p.char.name, t, lid });
      this.toast(`${p.char.name}: ${t.slice(0, 80)}`, o);
      return this.emit();
    }
    // 혼자 있을 때 소리 내어 한 말
    this.journal(role, { k: 'say', who: p.char.name, t, alone: true, lid: this.lineId() });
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
    const pair = this.talkPair(role);
    if (pair) {
      // 일상에서 두 사람이 비슷한 때 같은 NPC를 만나면 대화를 함께 쓴다
      const o = this.s.players[pair];
      p.talk = p.talk || {}; o.talk = o.talk || {};
      if (!p.talk[p.at] || p.talk[p.at] !== o.talk[p.at]) {
        const a = p.talk[p.at], b = o.talk[p.at];
        const st = (a?.log.length || 0) >= (b?.log.length || 0) ? (a || b) : b;
        p.talk[p.at] = o.talk[p.at] = st || this.newTalk(node);
      }
      return p.talk[p.at];
    }
    p.talk = p.talk || {};
    if (!p.talk[p.at]) p.talk[p.at] = this.newTalk(node);
    return p.talk[p.at];
  }

  // 일상 NPC 대화에 동료가 함께 있는가 (같은 NPC, 3시간 안쪽)
  talkPair(role) {
    const p = this.s.players[role];
    if (!p.hub?.back || p.stage !== 'read') return null;
    const r2 = other(role);
    const o = this.s.players[r2];
    if (!o || o.dead || o.at !== p.at || o.stage !== 'read' || !o.hub?.back) return null;
    if (Math.abs(absH(p.clock) - absH(o.clock)) > 3) return null;
    return r2;
  }

  newTalk(node) {
    return { log: [], trust: 0, hit: {}, fb: 0, persuaded: false, shown: {} };
  }

  // 대화 상대에게 들리는 쪽 (함께 있는 대화면 두 사람 모두)
  talkAudience(role) {
    const node = this.node(this.s.players[role].at);
    if (node.joint) return this.alive();
    const pair = this.talkPair(role);
    return pair ? [role, pair] : [role];
  }

  talkPush(role, entry) {
    const st = this.talkState(role);
    st.log.push(entry);
    // NPC의 기억: 이 NPC와 나눈 말을 장면을 넘어 남긴다 (다른 날 다른 곳에서 만나도 이어진다)
    if (entry.kind === 'player' || entry.kind === 'npc') {
      const p = this.s.players[role];
      const npcName = this.npcOf(this.node(p.at))?.name;
      if (npcName) {
        const m = this.npcMemOf(npcName);
        m.recent.push({ who: entry.who, t: String(entry.t).slice(0, 160), at: p.at, when: clockLabel(p.clock).date });
        if (m.recent.length > 16) m.recent.splice(0, m.recent.length - 16);
      }
    }
    for (const r of this.talkAudience(role)) {
      if (entry.who === '__me') continue;
      if (entry.kind === 'act') this.journal(r, { k: 'text', t: fillText(entry.t, this.s, r) });
      else if (entry.kind === 'doc') this.journal(r, { k: 'doc', t: `${entry.who}이(가) 보여 준 것 · ${entry.title}`, body: entry.lines || [] });
      else this.journal(r, entry.kind === 'player'
        ? { k: r === role ? 'say' : 'heard', who: entry.who, t: entry.t, talk: true }
        : { k: 'npc', who: entry.who, t: fillText(entry.t, this.s, r) });
    }
  }

  // NPC 대답 한 줄: {who, text}는 그 사람의 말, '*'로 시작하는 부분은 행동 묘사(나레이션), 따옴표 안은 대사.
  // AI가 '*고개를 끄덕인다.* “그래.”'처럼 한 줄에 섞어 써도 묘사와 대사를 나눠 보여 준다.
  talkReply(role, line, npcName) {
    if (line && typeof line === 'object') {
      if (line.act) return this.talkPush(role, { kind: 'act', who: '', t: line.act });
      return this.talkPush(role, { kind: 'npc', who: line.who || npcName, t: line.text });
    }
    for (const seg of splitTalkLine(String(line ?? ''), npcName)) {
      if (seg.act) this.talkPush(role, { kind: 'act', who: '', t: seg.t });
      else this.talkPush(role, { kind: 'npc', who: npcName, t: seg.t });
    }
  }

  talkSay(role, text) {
    const p = this.s.players[role];
    const node = this.node(p.at);
    const npc = this.npcOf(node);
    const st = this.talkState(role);
    this.talkPush(role, { kind: 'player', role, who: p.char.name, t: text });
    const ctx = this.ctx(role);
    this.aiBusy = this.aiBusy || new Set();
    // AI가 있으면 언제나 AI가 대답한다. 주제(털어놓을 이야기)는 AI가 말의 뜻을 보고 알아챈다
    // (낱말 한 글자가 겹쳤다고 정해진 대사를 내밀지 않는다)
    if (this.npcAI && !npc.noAI && this.aiAvail?.() !== false) {
      // 이미 대답을 기다리는 중이면 이 말도 이어서 듣게 한다 (따로 엉뚱한 대답을 하지 않는다)
      if (this.aiBusy.has(st)) { st.aiMore = true; return this.emit(); }
      this.askAI(role, st, node, npc);
      return this.emit();
    }
    // AI가 없을 때만 낱말로 주제를 찾는다. 낱말은 말 속의 한 단어로 쓰였을 때만 맞는다
    let kw = null, again = null;
    for (const tp of npc.topics || []) {
      if (!tp.keys.some((k) => keyHit(text, k))) continue;
      if (!meets(tp.if, ctx)) continue;
      if (tp.once !== false && st.hit[tp.id]) { if (tp.again) { again = tp.again; break; } continue; }
      kw = tp; break;
    }
    if (kw?.price) {
      // AI 없이 파는 정보를 물으면: 값이 있으면 받고 털어놓는다
      const p2 = this.s.players[role];
      if ((p2.gold ?? 0) < kw.price) return this.talkFinish(role, st, null, [`“그 얘긴 ${kw.price} G예요. 준비되면 다시 물어봐 주세요.”`]);
      p2.gold -= kw.price;
      this.talkPush(role, { kind: 'act', who: '', t: `${p2.char.name}이(가) ${npc.name}에게 ${kw.price} G를 건넸다. (남은 돈 ${p2.gold} G)` });
    }
    if (kw) return this.talkFinish(role, st, kw, null);
    if (again) return this.talkFinish(role, st, null, again);
    return this.talkFinish(role, st, null, null);
  }

  askAI(role, st, node, npc, tries = 0) {
    this.aiBusy.add(st);
    st.thinking = npc.name;
    st.aiMore = false;
    const ctx = this.ctx(role);
    const topics = (npc.topics || []).filter((tp) => meets(tp.if, ctx)).map((tp) => ({ id: tp.id, keys: tp.keys, reply: tp.reply, hit: Boolean(st.hit[tp.id]), price: tp.price || 0 }));
    const shop = Object.entries(npc.sells || {}).map(([id, price]) => ({ id, name: this.ch.items?.[id]?.name || id, price }));
    const partyNames = this.talkAudience(role).map((r) => this.s.players[r].char.name);
    const memory = this.npcMemory(npc.name, this.s.players[role].at);
    // 건넬 물건은 마지막으로 말한 사람 기준 (talkHand가 그 사람에게 넣는다)
    const speaker = [...(st.log || [])].reverse().find((e) => e.kind === 'player')?.role || role;
    const hands = this.npcHands(speaker, npc);
    Promise.resolve(this.npcAI({ npc, node, topics, log: st.log, partyNames, memory, scene: st.scene || null, shop, hands, day: ctx.day })).catch((e) => ({ fail: e?.message || '오류' })).then((ai) => {
      this.queue = this.queue.then(() => {
        if (!this.talkStillHere(role, st, node)) { this.aiBusy.delete(st); st.thinking = null; return this.emit(); }
        // 잠깐 끊긴 것이면 한 번 더 묻는다 (키가 없거나 거부된 건 다시 물어도 같다)
        const hard = !ai || ai.fail === 'nokey' || /키가 거부|한도/.test(ai.fail || '');
        if (ai?.fail && !hard && tries < 1) return this.askAI(role, st, node, npc, tries + 1);
        this.aiBusy.delete(st);
        st.thinking = null;
        // 물건을 건넸다는 기억은 실제로 건넸을 때만 게임이 적는다 (말로만 줬다고 기억하면 나중에 '이미 줬다'고 우긴다)
        const remember = (ai?.remember || []).filter((x) => !/건네|건넸|줬|주었|챙겨 ?줬|받아 ?갔/.test(String(x)));
        if (remember.length) this.npcRemember(npc.name, remember);
        // 보여 준 문서·메모, 받은 돈은 대사 뒤에 처리한다
        let tp = ai?.topic ? (npc.topics || []).find((x) => x.id === ai.topic && meets(x.if, this.ctx(role))) : null;
        const fresh = tp && !st.hit[tp.id];
        // 파는 정보: 값을 치르기로 하지 않았으면 털어놓은 것으로 치지 않는다
        const paidInfo = tp?.price && fresh ? ai?.charge >= tp.price : true;
        if (!paidInfo) tp = null;
        // 돈은 실제로 건넨 것(물건·새 정보)이 있을 때만 받는다. 건넬 게 없으면 돈이 오가지 않는다
        const after = () => {
          if (ai?.show) this.talkShow(role, npc, ai.show);
          if (ai?.hand) this.talkHand(role, st, npc, ai.hand);
          if (ai?.give && npc.sells?.[ai.give] != null) this.talkSell(role, st, npc, ai.give, npc.sells[ai.give]);
          else if (ai?.charge > 0) {
            if (tp && fresh) this.talkCharge(role, st, npc, tp.price || ai.charge);
            else if (ai?.show) this.talkCharge(role, st, npc, ai.charge);
            else this.talkPush(role, { kind: 'act', who: '', t: `(${npc.name}에게 건네받을 물건이나 새 정보가 없어서 돈은 오가지 않았다)` });
          }
          if (ai?.show || ai?.charge > 0 || ai?.give || ai?.hand) this.emit();
        };
        // AI가 주제를 알아챘으면 AI 자신의 말로 털어놓는다. 주제의 효과(메모·신뢰 등)만 게임이 붙인다.
        // AI가 말을 비워 두었을 때만 정해진 대사를 쓴다
        if (tp && ai?.lines?.length) this.talkFinish(role, st, tp, ai.lines);
        else if (tp) this.talkFinish(role, st, tp, null);
        else if (ai?.lines?.length) this.talkFinish(role, st, null, ai.lines);
        else {
          const why = !ai || ai.fail === 'nokey' ? 'AI 키가 없어요. 설정 메뉴에서 Gemini 키를 넣으면 자유롭게 대화할 수 있어요' : ai.fail;
          this.talkFinish(role, st, null, [...(npc.fallback?.length ? [npc.fallback[Math.floor(Math.random() * npc.fallback.length)]] : [`*${npc.name}이(가) 잠깐 말을 고른다.`]), `(AI 대답 실패: ${why})`]);
        }
        after();
        // 기다리는 사이에 또 말했으면 이어서 대답한다
        if (st.aiMore && this.talkActive(role)) { this.askAI(role, st, node, npc); this.emit(); }
      }).catch((err) => console.error(err));
    });
  }

  // NPC가 보여 준 문서·메모·기록: 대화창에 내용 그대로 띄우고, 메모의 ‘보관한 문서’에서 다시 볼 수 있다
  talkShow(role, npc, show) {
    const text = [].concat(show.text || []).map((t) => String(t));
    if (!text.length) return;
    const title = String(show.title || '보여 준 것');
    this.talkPush(role, { kind: 'doc', who: npc.name, title, t: text.join('\n'), lines: text });
    for (const r of this.talkAudience(role)) {
      const q = this.s.players[r];
      q.docs ||= [];
      if (!q.docs.some((d) => d.title === title && d.text.join('|') === text.join('|'))) q.docs.push({ title, text, from: npc.name, day: q.clock?.day ?? 1 });
      if (q.docs.length > 40) q.docs.shift();
    }
  }

  // 값을 치르기로 한 정보·물건: 말한 사람의 돈에서 뺀다
  talkCharge(role, st, npc, g) {
    const payer = [...(st.log || [])].reverse().find((e) => e.kind === 'player')?.role || role;
    const p = this.s.players[payer];
    if (!p) return;
    if ((p.gold ?? 0) < g) {
      this.talkPush(role, { kind: 'act', who: '', t: `(돈이 모자란다. ${npc.name}에게 줄 ${g} G가 없다. 지금 가진 돈 ${p.gold ?? 0} G)` });
      return;
    }
    p.gold -= g;
    this.talkPush(role, { kind: 'act', who: '', t: `${p.char.name}이(가) ${npc.name}에게 ${g} G를 건넸다. (남은 돈 ${p.gold} G)` });
  }

  // NPC가 공짜로 건넬 수 있는 물건과 이 캐릭터에게 남은 개수
  npcHands(role, npc) {
    const p = this.s.players[role];
    const got = p.vars?.npcHand?.[npc.name] || {};
    return Object.entries(npc.hands || {}).filter(([id]) => this.ch.items?.[id]).map(([id, h]) => ({ id, name: this.ch.items[id].name, left: Math.max(0, (h.max ?? 1) - (got[id] || 0)) }));
  }

  // NPC가 건넨 물건: 말만이 아니라 실제로 아이템 창에 넣는다 (캐릭터마다 개수 제한)
  talkHand(role, st, npc, itemId) {
    const taker = [...(st.log || [])].reverse().find((e) => e.kind === 'player')?.role || role;
    const p = this.s.players[taker];
    const it = this.ch.items?.[itemId];
    const h = npc.hands?.[itemId];
    if (!p || !it || !h) return;
    p.vars ||= {};
    const got = ((p.vars.npcHand ||= {})[npc.name] ||= {});
    if ((got[itemId] || 0) >= (h.max ?? 1)) return;
    got[itemId] = (got[itemId] || 0) + 1;
    p.items[itemId] = (p.items[itemId] || 0) + 1;
    this.talkPush(role, { kind: 'act', who: '', t: `${p.char.name}이(가) ${npc.name}에게서 「${it.name}」을(를) 받았다. (아이템 창에 들어갔다)` });
    this.npcRemember(npc.name, [`${p.char.name}에게 「${it.name}」을(를) 실제로 건넸다`]);
    this.toast(`「${it.name}」 받음`, taker);
  }

  // NPC가 파는 물건: 목록의 값을 받고 물건을 건넨다 (값은 게임이 정한다)
  talkSell(role, st, npc, itemId, price) {
    const payer = [...(st.log || [])].reverse().find((e) => e.kind === 'player')?.role || role;
    const p = this.s.players[payer];
    const it = this.ch.items?.[itemId];
    if (!p || !it) return;
    if ((p.gold ?? 0) < price) {
      this.talkPush(role, { kind: 'act', who: '', t: `(돈이 모자란다. 「${it.name}」은(는) ${price} G. 지금 가진 돈 ${p.gold ?? 0} G)` });
      return;
    }
    p.gold -= price;
    p.items[itemId] = (p.items[itemId] || 0) + 1;
    this.talkPush(role, { kind: 'act', who: '', t: `${p.char.name}이(가) ${npc.name}에게 ${price} G를 건네고 「${it.name}」을(를) 받았다. (남은 돈 ${p.gold} G)` });
  }

  npcMemOf(name) {
    const all = (this.s.npcMem ||= {});
    return (all[name] ||= { facts: [], recent: [] });
  }

  // AI에게 줄 기억: 따로 적어 둔 사실 + 다른 장면에서 나눈 최근 대화
  npcMemory(name, nodeId) {
    const m = this.s.npcMem?.[name];
    if (!m) return [];
    const recent = m.recent.filter((x) => x.at !== nodeId).slice(-8).map((x) => ({ who: x.who, t: x.t, when: `${x.when}에 나눈 말` }));
    return [...m.facts, ...recent];
  }

  npcRemember(name, list) {
    const m = this.npcMemOf(name);
    const day = clockLabel(this.s.players.host.clock || { day: 1 }).date;
    for (const t of list) {
      const x = String(t).trim();
      if (!x || m.facts.some((f) => f.t === x)) continue;
      m.facts.push({ t: x, when: day });
    }
    if (m.facts.length > 24) m.facts.splice(0, m.facts.length - 24);
  }

  talkStillHere(role, st, node) {
    return this.node(this.s.players[role].at) === node;
  }

  talkFinish(role, st, tp, lines) {
    const npc = this.npcOf(this.node(this.s.players[role].at));
    let reply = lines;
    if (tp) {
      const first = !st.hit[tp.id];
      st.hit[tp.id] = true;
      reply = lines || tp.reply;
      if (!first) { for (const line of [].concat(reply)) this.talkReply(role, line, npc.name); return this.emit(); }
      if (tp.trust) st.trust += tp.trust;
      if (tp.fx) this.applyEffects(role, tp.fx);
      for (const r of this.talkAudience(role)) this.applyEffects(r, { know: tp.know, memo: tp.memo });
      if (tp.flag) this.applyEffects(role, { flag: tp.flag });
      if (tp.item) this.applyEffects(role, { item: tp.item });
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
    if (node?.type !== 'talk' || !this.talkActive(role) || !this.usable(role, itemId)) return;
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
      if (g.fx) this.applyEffects(role, g.fx);
      for (const line of g.reply) this.talkReply(role, line, npc.name);
      if (g.keep) this.applyEffects(role, { take: itemId });
      if (g.gold) this.applyEffects(role, { gold: g.gold });
      if (g.memo) this.applyEffects(role, { memo: g.memo });
      for (const r of this.talkAudience(role)) this.applyEffects(r, { know: g.know });
      if (g.flag) this.applyEffects(role, { flag: g.flag });
    }
    this.checkPersuade(role);
    this.emit();
  }

  // 대화 중 물건을 NPC에게 아예 선물한다. 물건은 내 손을 떠난다
  // 좋아하는 물건이면 신뢰도 +2, 아니면 +1 (같은 NPC에게는 하루 한 번만 오른다). 반응은 사람마다 다르고(gifts.js),
  // 적이나 속을 알 수 없는 사람은 무엇을 받아도 신뢰도가 오르지 않는다. 따로 적어 둔 대답(npc.gifts)이 먼저다
  onNpcGift(role, itemId, gift) {
    const p = this.s.players[role];
    const node = this.node(p.at);
    const it = this.ch.items?.[itemId];
    if (node?.type !== 'talk' || !this.talkActive(role) || !this.usable(role, itemId) || !it || it.key || it.noGift) return;
    const st = this.talkState(role);
    const npc = this.npcOf(node);
    const name = it.name || itemId;
    const g = npc.gifts?.[itemId] || Object.entries(npc.gifts || {}).find(([k]) => k.endsWith('_') && itemId.startsWith(k))?.[1];
    const key = NPC_REL_KEY[npc.name] || null;
    const likes = Boolean(g) || Boolean(key && NPC_LIKE_RE[key]?.test(name));
    const way = giftReaction(npc.name, name, { likes, food: Boolean(it.food) });
    if (g || !way.refuse) this.takeRow(role, itemId, undefined, gift);
    this.talkPush(role, { kind: 'act', who: '', t: `${p.char.name}이(가) 「${name}」을(를) ${npc.name}에게 선물로 건넨다.` });
    if (g) {
      for (const line of g.reply) this.talkReply(role, line, npc.name);
      if (g.fx) this.applyEffects(role, g.fx);
    } else {
      this.talkReply(role, way.text, npc.name);
      if (way.cold) return this.emit();
    }
    st.trust += likes ? 2 : 1;
    const day = p.clock?.day ?? 1;
    p.vars.giftDay = p.vars.giftDay || {};
    if (key && p.vars.giftDay[key] !== day) {
      p.vars.giftDay[key] = day;
      p.rel ||= {};
      p.rel[key] = (p.rel[key] || 0) + (likes ? 2 : 1);
      this.toast(`${NPC_NAMES[key] || npc.name} 신뢰도 +${likes ? 2 : 1}`, role);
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
      // 일상에서 만난 NPC와 헤어지면 일상으로 돌아간다
      if (ex.to === '@hub' && p.hub?.back) return this.hubTalkEnd?.(role);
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

  // ---------- 물건: 주머니(한정) · 인벤토리(무한) ----------

  itemName(id) {
    return this.ch.items?.[id]?.name || id;
  }

  // 환경이 열악한 곳: 인벤토리와 상점을 못 쓰고 주머니에 든 것만 쓸 수 있다
  harsh(role) {
    const p = this.s.players[role];
    const node = this.node(p.at);
    if (node?.type === 'hub' || p.stage === 'hub') return false;
    return Boolean(node?.harsh ?? this.chapOf(p.at)?.harsh);
  }

  // 얻은 물건은 주머니에 자리가 있으면 주머니로, 없으면 인벤토리로 (열악한 곳에서는 주머니에 억지로 넣는다)
  addItem(role, id, n = 1) {
    const p = this.s.players[role];
    for (let i = 0; i < n; i++) {
      if (pouchCount(p) < POUCH_MAX || this.harsh(role)) p.pouch[id] = (p.pouch[id] || 0) + 1;
      else p.items[id] = (p.items[id] || 0) + 1;
    }
  }

  // 하나를 꺼낸다. 선물받은 것은 콕 집었을 때(gift)나 그것밖에 없을 때만 나간다. 나간 선물의 쪽지는 this.pulled
  takeItem(p, id, from, gift = false) {
    const k = pickFrom(p, id, from, gift);
    this.pulled = null;
    if (!k) return false;
    const box = k.w === 'pouch' ? p.pouch : p.items;
    box[id] -= 1;
    if (!box[id]) delete box[id];
    if (k.gift) this.pulled = pullNote(p, id, k.w);
    return true;
  }
  // 화면에서 고른 줄 그대로 꺼내되, 열악한 곳에서는 주머니만
  takeRow(role, id, from, gift) {
    const p = this.s.players[role];
    const w = this.harsh(role) ? 'pouch' : ['bag', 'pouch'].includes(from) && (from === 'bag' ? p.items : p.pouch)?.[id] > 0 ? from : undefined;
    return this.takeItem(p, id, w, gift === true);
  }

  // 지금 쓸 수 있는 물건인가 (열악한 곳에서는 주머니만)
  usable(role, id) {
    const p = this.s.players[role];
    return this.harsh(role) ? (p.pouch[id] || 0) > 0 : haveItem(p, id) > 0;
  }

  onStow(role, id, to, gift) {
    const p = this.s.players[role];
    if (p.dead || this.s.phase || this.harsh(role)) return;
    if (to === 'pouch') {
      if (!(p.items[id] > 0) || pouchCount(p) >= POUCH_MAX) return;
      this.takeItem(p, id, 'bag', gift === true);
      p.pouch[id] = (p.pouch[id] || 0) + 1;
      if (this.pulled) putNote(p, id, this.pulled, 'pouch');
    } else {
      if (!(p.pouch[id] > 0)) return;
      this.takeItem(p, id, 'pouch', gift === true);
      p.items[id] = (p.items[id] || 0) + 1;
      if (this.pulled) putNote(p, id, this.pulled, 'bag');
    }
    this.emit();
  }

  // 동료에게 물건 선물
  onGift(role, id, msg, from, gift) {
    const p = this.s.players[role];
    const o = other(role);
    const q = this.s.players[o];
    if (p.dead || q.dead || this.s.phase || !this.usable(role, id)) return;
    if (this.ch.items?.[id]?.noGift) return;
    this.takeRow(role, id, from, gift);
    q.items[id] = (q.items[id] || 0) + 1;
    const name = this.itemName(id);
    const text = String(msg || '').trim().slice(0, 200);
    putNote(q, id, { from: p.char.name, msg: text, date: clockLabel(p.clock || this.s.clock).date }, 'bag');
    this.s.giftPing = { id: `${Date.now()}-${Math.random()}`, to: o, from: p.char.name, item: name, itemId: id, msg: text };
    this.journal(role, { k: 'sys', t: `${q.char.name}에게 「${name}」을(를) 선물했다.${text ? ` 메시지: “${text}”` : ''}` });
    this.journal(o, { k: 'sys', t: `${p.char.name}에게서 「${name}」을(를) 선물받았다. (인벤토리)${text ? ` 메시지: “${text}”` : ''}` });
    this.toast(`${p.char.name}의 선물: ${name}${text ? ` · “${text.slice(0, 30)}”` : ''}`, o);
    this.emit();
  }

  // 동료에게 돈 보내기
  onPay(role, amount, msg) {
    const p = this.s.players[role];
    const o = other(role);
    const q = this.s.players[o];
    const n = Math.floor(Number(amount) || 0);
    if (p.dead || !q || q.dead || n <= 0 || n > (p.gold || 0)) return;
    p.gold -= n;
    q.gold = (q.gold || 0) + n;
    const text = String(msg || '').trim().slice(0, 100);
    this.journal(role, { k: 'sys', t: `${q.char.name}에게 ${fmtG(n)} G를 보냈다. (남은 돈 ${fmtG(p.gold)} G)${text ? ` 메모: “${text}”` : ''}` });
    this.journal(o, { k: 'sys', t: `${p.char.name}에게서 ${fmtG(n)} G가 들어왔다. (가진 돈 ${fmtG(q.gold)} G)${text ? ` 메모: “${text}”` : ''}` });
    this.toast(`${p.char.name}이(가) ${fmtG(n)} G를 보냈어요${text ? ` · “${text.slice(0, 30)}”` : ''}`, o);
    this.toast(`${q.char.name}에게 ${fmtG(n)} G를 보냈어요`, role);
    // 받는 쪽에 선물처럼 큰 알림 + 효과음, 그리고 대화방에 송금 말풍선을 남긴다 (신호와 상관없이 돈은 들어간다)
    this.s.giftPing = { id: `${Date.now()}-${Math.random()}`, to: o, from: p.char.name, item: `${fmtG(n)} G`, itemId: 'coin', msg: text, pay: true };
    this.pushChat({ from: role, text: `💸 ${fmtG(n)} G를 보냈습니다.${text ? ` “${text}”` : ''}`, pay: n });
    this.emit();
  }

  onBuy(role, id) {
    const p = this.s.players[role];
    const entry = shopFor(this.s, this.ch, role).find((x) => x.item === id);
    if (p.dead || !entry || this.s.phase || this.harsh(role)) return;
    if ((p.gold || 0) < entry.price) return;
    p.gold -= entry.price;
    p.items[id] = (p.items[id] || 0) + 1;
    this.journal(role, { k: 'sys', t: `상점에서 「${this.itemName(id)}」을(를) ${fmtG(entry.price)} G에 샀다. (남은 돈 ${fmtG(p.gold)} G)` });
    this.emit();
  }

  // 회복약·음식 등 소모품 (전투 밖)
  onUse(role, itemId, from, gift) {
    const p = this.s.players[role];
    const it = this.ch.items?.[itemId];
    if (p.dead || !it || this.s.phase || !this.usable(role, itemId)) return;
    if (it.food) return this.eat(role, itemId, from, gift);
    if (!it.use) return;
    this.takeRow(role, itemId, from, gift);
    if (it.use.abs) {
      // 적힌 수치 그대로 (제작 패키지 소모품)
      if (it.use.hp) p.hp = Math.min(p.maxHp, p.hp + Math.round(it.use.hp * hpScale(p.char).hp));
      if (it.use.mp) p.mp = Math.min(p.maxMp, p.mp + Math.round(it.use.mp * hpScale(p.char).mp));
      if (it.use.over) this.addOver(role, it.use.over);
      if (it.use.ero) this.addEro(role, it.use.ero);
      this.journal(role, { k: 'sys', t: `「${it.name}」을(를) 썼다. (${it.desc})` });
      return this.emit();
    }
    const K = hpScale(p.char);
    if (it.use.hp) p.hp = Math.min(p.maxHp, p.hp + Math.round(it.use.hp * GRADES[p.char.grade].power * K.hp));
    if (it.use.mp) p.mp = Math.min(p.maxMp, p.mp + Math.round(it.use.mp * GRADES[p.char.grade].power / 2 * K.mp));
    // 최상급: 몸을 통째로 되돌린다 (컨디션까지)
    if (it.use.full) { p.hp = p.maxHp; p.mp = p.maxMp; if (p.cond === 'bad') this.setCond(role, 'normal', `「${it.name}」`); this.easeAftermath(role, `「${it.name}」`); }
    if (it.use.mpFull) p.mp = p.maxMp;
    if (it.use.food) p.food = Math.min(FOOD_MAX, (p.food || 0) + it.use.food);
    this.journal(role, { k: 'sys', t: `「${it.name}」을(를) 썼다.` });
    this.emit();
  }

  // 음식 기운: 한 번에 하나만. 더 센 것이 오면 바뀌고, 약하거나 같으면 그대로. 배탈은 무엇이든 덮는다.
  setMeal(role, kind, name) {
    const p = this.s.players[role];
    const m = MEALS[kind];
    if (!m) return '';
    const cur = p.meal && MEALS[p.meal.kind] ? p.meal : null;
    if (kind !== 'bad' && cur && cur.kind !== 'bad' && MEALS[cur.kind].rank >= m.rank) return `이미 「${MEALS[cur.kind].name}」 기운이 돌고 있다. 음식 효과는 겹치지 않는다`;
    const note = cur && cur.kind !== 'bad' && kind === 'bad' ? ` (「${MEALS[cur.kind].name}」 기운이 날아갔다)` : cur && kind !== 'bad' ? ` (「${MEALS[cur.kind].name}」 대신)` : '';
    p.meal = { kind, name, until: absH(p.clock) + m.hours };
    return `${m.name}: ${m.desc}${note}`;
  }

  // 음식 먹기: 포만도를 채우고, 맛에 따라 다음 전투에 짧은 강화/약화가 붙는다
  eat(role, itemId, from, gift) {
    const p = this.s.players[role];
    const it = this.ch.items[itemId];
    const f = it.food;
    this.takeRow(role, itemId, from, gift);
    p.food = Math.min(FOOD_MAX, (p.food || 0) + (f.sat || 20));
    const tier = f.tier || 3;
    const pw = GRADES[p.char.grade].power * hpScale(p.char).hp;
    const notes = [];
    const heal = { 5: 20, 4: 8, 3: 3 }[tier];
    if (heal) { const h = Math.round(heal * pw); p.hp = Math.min(p.maxHp, p.hp + h); notes.push(`체력 +${h}`); }
    if (tier === 5) { const m = Math.round(4 * GRADES[p.char.grade].power * hpScale(p.char).mp); p.mp = Math.min(p.maxMp, p.mp + m); notes.push(`MP +${m}`); }
    if (f.bad) { const h = Math.round(3 * pw); p.hp = Math.max(1, p.hp - h); notes.push(`체력 -${h}`); }
    const kind = tier === 5 ? 'divine' : tier === 4 ? 'good' : f.bad ? 'bad' : null;
    if (it.dish) {
      // 전식: 다음 전투에 기운을 가지고 들어간다 (12시간)
      p.meal = { kind: 'dish', name: it.name, dish: it.dish, until: absH(p.clock || { day: 1, hour: 7 }) + 12 };
      notes.push(`전식 기운: 다음 전투에서 ${dishNote(it.dish)} (12시간 안에)`);
    } else if (kind) notes.push(this.setMeal(role, kind, it.name));
    const taste = { 5: '천상의 맛이다. 혀끝에서 온몸으로 빛이 번진다!', 4: '아주 맛있다!', 3: '맛있다.', 2: '먹을 만하다.', 1: f.bad ? '이건 음식이 아니다. 속이 뒤집힌다.' : '맛이 없다…' }[tier];
    if (p.restOwed && p.food > HUNGRY) {
      if (p.restOwed === 'full') { p.hp = p.maxHp; p.mp = p.maxMp; } else { p.hp = Math.min(p.maxHp, p.hp + Math.round(p.maxHp / 2)); p.mp = Math.min(p.maxMp, p.mp + Math.round(p.maxMp / 2)); }
      notes.push('배가 차니 미뤄 둔 휴식이 몸에 돈다 (체력 회복)');
      p.restOwed = null;
    }
    this.journal(role, { k: 'sys', t: `「${it.name}」을(를) 먹었다. ${taste} 포만도 ${Math.round(p.food)}${notes.length ? ` · ${notes.join(' · ')}` : ''}` });
    this.toast(`${it.name}: ${taste}`, role);
    this.emit();
  }

  // 요리: 요리 판정 결과에 따라 음식의 맛(등급)이 정해진다
  async onCook(role, recipeId, rareId) {
    const p = this.s.players[role];
    const rc = this.ch.recipes?.[recipeId];
    const node = this.node(p.at);
    if (p.dead || !rc || this.s.phase || !(node?.kitchen || this.s.joint?.kitchen?.[role]) || p.hub?.place) return;
    if ((p.cooked?.[p.at] || 0) >= (node?.kitchen?.max ?? 2)) return;
    for (const [id, n] of Object.entries(rc.needs || {})) if (haveItem(p, id) < n) return;
    // 균열·탑에서 난 희귀 재료를 넣어야만 '아주 맛있음'이 나올 수 있다
    const rare = rareId && this.ch.items?.[rareId]?.rare && haveItem(p, rareId) > 0 ? rareId : null;
    for (const [id, n] of Object.entries(rc.needs || {})) for (let i = 0; i < n; i++) this.takeItem(p, id);
    if (rare) this.takeItem(p, rare);
    p.cooked = p.cooked || {};
    p.cooked[p.at] = (p.cooked[p.at] || 0) + 1;
    const die = await this.roll(20);
    const total = die + checkBonus(statVal(p.char, 'cook')) + (eqFx(p, this.ch).check || 0);
    const m = total - (rc.dc ?? 20);
    const tier = cookTier(die, m, Boolean(rare));
    // 전식: 일반 · 상급 · 특급 · 신화급 (주사위 20이면 신화급)
    const g = rc.dish ? (die === 20 ? 3 : m >= 13 ? 2 : m >= 7 ? 1 : 0) : null;
    const id = rc.dish ? `${recipeId}_g${g}` : `${recipeId}_${tier}`;
    const made = rc.makes || 1;
    for (let i = 0; i < made; i++) p.items[id] = (p.items[id] || 0) + 1;
    const name = this.itemName(id);
    this.journal(role, { k: 'roll', t: `요리 판정 d20(${die}) + ${total - die} = ${total} / ${rc.dc ?? 20} → ${rc.dish ? ['일반', '상급', '특급', '신화급'][g] : FOOD_TIERS[tier]}${rare ? ` (희귀 재료: ${this.itemName(rare)})` : ''}` });
    this.journal(role, { k: 'sys', t: `「${name}」 ${made}인분을 만들었다. (인벤토리)` });
    this.toast(`요리 완성: ${name}${rc.dish ? '' : ` (${FOOD_TIERS[tier]})`}`, role);
    this.emit();
  }

  // ---------- 메모 ----------

  addMemo(role, m) {
    const p = this.s.players[role];
    const t = fillText(typeof m === 'string' ? m : m.t, this.s, role);
    if (!t || p.memos.some((x) => x.t === t)) return;
    p.memos.push({ t, imp: Boolean(m.imp), at: p.at, own: Boolean(m.own), day: p.clock?.day ?? 1 });
    if (!m.own) this.toast(m.imp ? '메모에 중요한 정보가 추가됐다' : '메모에 정보가 추가됐다', role);
  }

  onMemo(role, text, imp) {
    const t = String(text || '').trim().slice(0, 200);
    if (!t) return;
    this.addMemo(role, { t, imp: Boolean(imp), own: true });
    this.emit();
  }

  onMemoDel(role, idx) {
    const p = this.s.players[role];
    if (!p.memos[idx]?.own) return;
    p.memos.splice(idx, 1);
    this.emit();
  }

  // ---------- 시계 ----------

  // {h: +3} 몇 시간 뒤 / {day: 2, h: 9} 그날 그 시각 / {next: 8} 다음 날 아침 8시
  // 시계는 사람마다 따로 흐른다. 상대가 하루를 넘겨도 나는 아직 밤일 수 있다.
  advanceClock(role, c) {
    const p = this.s.players[role];
    const ck = (p.clock ||= { day: 1, hour: 7 });
    const before = ck.day * 24 + ck.hour;
    let day = ck.day, hour = ck.hour;
    if (c.next != null) {
      // 잠: 자정을 넘겨 새벽에 누우면 같은 날 아침에 깬다 (7시간쯤 자고, 일어나는 시각보다 이르지는 않게)
      if (ck.hour < 12) hour = Math.min(13, Math.max(c.next, ck.hour + 7));
      else { day += 1; hour = c.next; }
    } else if (c.day != null) { day = Math.max(day, c.day); hour = c.h ?? hour; if (day === ck.day && hour < ck.hour) hour = ck.hour; } else if (c.h) { hour += c.h; while (hour >= 24) { hour -= 24; day += 1; } }
    if (c.days) day += c.days;
    const hours = Math.max(0, day * 24 + hour - before);
    ck.day = day;
    ck.hour = hour;
    // 시간이 지나면 배가 고파진다 (자는 동안은 덜)
    if (!p.dead) p.food = Math.max(0, (p.food ?? 0) - Math.min(hours, 14) * FOOD_PER_HOUR - Math.max(0, hours - 14) * 0.5);
    // 며칠을 건너뛰는 이야기에서는 그동안 밥을 챙겨 먹은 것으로 본다
    if (!p.dead && (c.fed || hours >= 48)) p.food = Math.max(p.food, 70);
    // 좋은 컨디션은 하루쯤 간다
    if (p.cond === 'good' && p.condUntil && absH(ck) >= p.condUntil) {
      p.cond = 'normal'; p.condWhy = ''; p.condUntil = null;
      this.journal(role, { k: 'sys', t: '컨디션: 보통으로 돌아왔다.' });
    }
    // 음식 기운은 시간이 지나면 빠진다
    if (p.meal?.until && absH(ck) >= p.meal.until) {
      this.journal(role, { k: 'sys', t: `「${MEALS[p.meal.kind]?.name || '음식'}」 기운이 다 빠졌다.` });
      p.meal = null;
    }
    if (day > Math.floor(before / 24)) {
      const lb = clockLabel(ck);
      p.dayFlash = { id: `${day}-${Date.now()}`, ...lb };
      this.journal(role, { k: 'day', t: lb.date });
      // 일상에서는 날마다 날씨가 바뀐다
      const node = this.node(p.at);
      if (node?.type === 'hub' && !node.weather) p.weather = weatherOf(day);
      if (node?.endless && p.stage === 'hub') this.compileRecord(role, `일상 · ${clockLabel({ day: day - 1, hour: 9 }).date}`);
      // 대장간에 맡긴 물건이 다 됐다
      for (const o of p.orders || []) {
        if (o.told || day < o.ready) continue;
        o.told = true;
        const who = this.ch.smith?.smiths?.[o.smith]?.name || '대장간';
        this.pushChat({ from: 'npc', who, to: role, text: `맡기신 「${this.itemName(o.item)}」 다 됐습니다. 대장간으로 찾으러 오십시오.` });
        this.toast(`대장간: 「${this.itemName(o.item)}」 완성`, role);
      }
    }
  }

  // ---------- 함께 있는 장면 ----------

  tryStartJoint(id) {
    const alive = this.alive();
    if (!alive.length) return;
    if (!alive.every((r) => this.s.players[r].at === id && this.s.players[r].stage === 'wait')) return;
    const node = this.node(id);
    // 함께 있는 장면이 시작되면 두 사람의 시계를 늦은 쪽에 맞춘다
    const mx = Math.max(...alive.map((r) => absH(this.s.players[r].clock)));
    for (const r of alive) { const d = mx - absH(this.s.players[r].clock); if (d > 0) this.advanceClock(r, { h: d }); }
    this.s.joint = { node: id, picks: {}, res: {}, done: {}, said: [], saidBy: {}, talk: null, notice: '' };
    if (this.node(id)?.type === 'pages') this.s.joint.pg = newPages(this.node(id), this.s.names, this.alive().map((r) => this.s.players[r].charId));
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

  // 합의 결렬: 의견이 갈린 채로 두 사람이 모두 '결렬'을 누르면 node.splitChoice로 끝난다 (6-4 → 엔딩 C)
  onJointSplit(role) {
    const j = this.s.joint;
    const node = j && this.node(j.node);
    if (!node?.splitChoice || j.shared || this.s.players[role].dead) return;
    const alive = this.alive();
    if (!alive.every((r) => j.picks[r]) || new Set(alive.map((r) => j.picks[r].choice)).size < 2) return;
    j.splitBy = { ...(j.splitBy || {}), [role]: true };
    if (!alive.every((r) => j.splitBy[r])) return this.emit();
    for (const r of alive) { j.picks[r] = { choice: node.splitChoice }; this.journal(r, { k: 'sys', t: '합의가 결렬됐다.' }); }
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
    // 둘이 같은 것을 골랐으면 다음 판정에 도움 (sameBonus)
    const node = this.node(j.node);
    const o = other(role);
    if (node.sameBonus && this.s.joint === j && j.picks[o]?.choice === choice.id && !j.sameGiven) {
      j.sameGiven = true;
      for (const rr of this.alive()) {
        this.s.players[rr].vars.helpNext = node.sameBonus;
        this.journal(rr, { k: 'sys', t: `두 사람이 같은 것을 골랐다. 다음 판정에 도움 +${node.sameBonus}.` });
      }
      j.sameNote = `두 사람이 같은 것을 골랐다 · 다음 판정 +${node.sameBonus}`;
    }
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
        const score = (r) => (choice.stat ? Math.max(...[].concat(choice.stat).map((k) => statVal(this.s.players[r].char, k))) : 0);
        const able = alive.filter((r) => meets(choice.if, this.ctx(r)));
        const actor = (able.length ? able : alive).reduce((x, y) => (score(y) > score(x) ? y : x));
        plan = { role: actor, choiceId: choice.id, help: alive.length > 1 && Boolean(choice.stat) && !node.noHelp };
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
      if (sharedFx.know || sharedFx.rel || sharedFx.memo) this.applyEffects(o, { know: sharedFx.know, rel: sharedFx.rel, memo: sharedFx.memo });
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
    if (node.type === 'naming' && !j.named) return;
    if (node.type === 'fronts' && !j.f?.over) return;
    if (node.type === 'chase' && !j.c?.over) return;
    if (node.type === 'relic' && !j.r?.over) return;
    if (node.type === 'sail' && !j.sl?.over) return;
    if (node.type === 'ledger' && !j.lg?.over) return;
    if (node.type === 'vouch' && !j.v?.over) return;
    if (node.type === 'oath' && !j.o?.over) return;
    if (node.type === 'tea' && !j.t?.over) return;
    if (node.type === 'sham' && !j.sh?.over) return;
    if (node.type === 'sign' && !j.sg?.over) return;
    if (node.type === 'toss' && !j.ts?.over) return;
    if (node.type === 'pages' && !j.pg?.over) return;
    if (node.type === 'dials' && !j.dl?.over) return;
    if (node.type === 'dispatch' && !j.dp?.over) return;
    if (node.type === 'cross' && !j.cx?.over) return;
    if (node.type === 'mics' && !j.m?.over) return;
    if (node.type === 'assign') return this.assignGo(role);
    if (node.type === 'day' && (!j.res[role] || j.res[role].pending)) return;
    if (node.type === 'say' && !j.saidBy[role]) {
      j.saidBy[role] = true;
      this.journal(role, { k: 'choice', t: fillText(node.silent || '{me}은(는) 아무 말도 하지 않았다.', this.s, role) });
      if (node.onSilent) this.jointSayFx(role, node.onSilent);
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


  // ---------- 하루 고르기: 일이 없는 날 무엇을 하며 보낼지 ----------

  dayOptions(role, node) {
    return dayOptionsFor(this.ch, node, this.ctx(role));
  }

  onDayPick(role, pickId) {
    const p = this.s.players[role];
    const j = this.s.joint;
    if (!j || j.node !== p.at || p.dead) return;
    const node = this.node(j.node);
    if (node.type !== 'day' || j.res[role]) return;
    const o = other(role);
    const solo = this.s.players[o].dead;
    const opt = this.dayOptions(role, node).find((x) => x.id === pickId);
    if (!opt) return;
    if (opt.invite && solo) return;
    // 이미 받은 초대가 있으면 새로 고를 수 없다 (먼저 답한다)
    if (j.invite && j.invite.from === o && j.invite.ans == null) return;
    j.dpicks = j.dpicks || {};
    j.dpicks[role] = pickId;
    if (opt.invite) {
      // 둘이 동시에 서로 초대하면 그냥 성사된다
      if (j.invite?.from === o && j.invite.kind === opt.invite) j.invite.ans = true;
      else j.invite = { from: role, kind: opt.invite, ans: null, opt: opt.id };
      this.toast(opt.invite === 'spar' ? `${p.char.name}의 대련 신청이 왔다` : `${p.char.name}에게서 초대장이 왔다`, o);
    }
    return this.tryResolveDay();
  }

  onDayAnswer(role, yes) {
    const j = this.s.joint;
    const p = this.s.players[role];
    if (!j?.invite || j.invite.from === role || j.invite.ans != null || j.node !== p.at) return;
    j.invite.ans = yes;
    j.dpicks = j.dpicks || {};
    if (yes) j.dpicks[role] = `accept:${j.invite.opt}`;
    else this.journal(role, { k: 'choice', t: `${this.s.players[j.invite.from].char.name}의 ${j.invite.kind === 'spar' ? '대련 신청' : '초대'}을(를) 거절했다.` });
    return this.tryResolveDay();
  }

  async tryResolveDay() {
    const j = this.s.joint;
    const node = this.node(j.node);
    const alive = this.alive();
    const picks = j.dpicks || {};
    if (j.invite && j.invite.ans == null) return this.emit();
    if (!alive.every((r) => picks[r])) return this.emit();
    if (j.dayResolving) return;
    j.dayResolving = true;
    const inv = j.invite;
    const opts = (id) => (this.ch.daily?.options || []).concat(node.extra || []).find((o) => o.id === id);
    // 대련: 바로 전투를 연다
    if (inv?.ans && inv.kind === 'spar') {
      for (const r of alive) this.journal(r, { k: 'choice', t: `${this.s.players[inv.from].char.name}의 대련 신청. 두 사람이 관리국 훈련장에 마주 섰다.` });
      this.s.duelReturn = Object.fromEntries(alive.map((r) => [r, this.resolveNext(node.next, r)]));
      const spar = this.ch.bosses?.spar || { pvp: true, name: '대련' };
      this.s.battleNode = j.node;
      return this.startBattle(j.node, spar);
    }
    for (const r of alive) j.res[r] = { pending: true };
    this.emit();
    const sameOut = alive.length === 2 && picks.host === picks.guest && opts(picks.host)?.group === 'out';
    for (const r of alive) {
      let id = picks[r];
      let opt = opts(id);
      // 초대가 성사됐으면 초대한 쪽과 받은 쪽 모두 같은 장면, 거절됐으면 초대한 쪽은 혼자 집에서 쉰다
      if (inv && inv.kind === 'home') {
        if (inv.ans) opt = { ...(this.ch.daily?.invite || {}), id: 'invite', label: '집으로 초대', host: inv.from };
        else if (r === inv.from) opt = this.ch.daily?.declined || opts('home_rest');
      }
      if (id.startsWith('accept:') && !inv?.ans) opt = opts('home_rest');
      const choice = { ...opt, results: structuredClone(opt.results || { success: { lines: opt.lines || [] } }) };
      if (opt.id === 'invite') {
        const hostName = this.s.players[inv.from].char.name;
        choice.narr = r === inv.from ? '{partner}을(를) 집으로 불렀다.' : `${hostName}의 집에 갔다.`;
        // 초대한 사람이 요리한다
        if (opt.cook) await this.cookAt(inv.from, opt.cook, alive);
      } else if (opt.cook) await this.cookAt(r, opt.cook, [r]);
      if (opt.cost) for (const k of Object.keys(choice.results)) choice.results[k] = { ...choice.results[k], gold: (choice.results[k].gold || 0) - opt.cost };
      const res = await this.resolveChoice(r, choice, {});
      if (sameOut && opt.meet) {
        const meet = [].concat(opt.meet).map((t) => fillText(t, this.s, r));
        res.lines = [...res.lines, '---', ...meet];
        this.journalLines(r, meet);
        this.s.players[r].vars.met = (this.s.players[r].vars.met || 0) + 1;
      }
      if (inv && !inv.ans && r === inv.from) res.lines = [`${this.s.players[other(r)].char.name}은(는) 오늘 초대를 받지 않았다.`, ...res.lines];
      res.public = '';
      j.res[r] = res;
    }
    j.dayResolving = false;
    this.emit();
  }

  // 요리 판정으로 끼니를 만들어 먹인다 (eaters 각자 한 그릇씩, 남으면 요리한 사람 인벤토리로)
  async cookAt(cook, recipeId, eaters) {
    const p = this.s.players[cook];
    const rc = this.ch.recipes?.[recipeId];
    if (!rc) return;
    const die = await this.roll(20);
    const total = die + checkBonus(statVal(p.char, 'cook'));
    const m = total - (rc.dc ?? 20);
    const tier = cookTier(die, m, false); // 하루 고르기의 요리는 평범한 재료만 쓴다
    const id = rc.dish ? `${recipeId}_g${die === 20 ? 3 : m >= 13 ? 2 : m >= 7 ? 1 : 0}` : `${recipeId}_${tier}`;
    for (const r of eaters) this.journal(r, { k: 'roll', t: `${p.char.name}의 요리 판정 ${total} / ${rc.dc ?? 20} → ${rc.dish ? this.itemName(id) : FOOD_TIERS[tier]}` });
    const made = Math.max(rc.makes || 1, eaters.length);
    p.items[id] = (p.items[id] || 0) + made;
    for (const r of eaters) {
      if (r !== cook) { this.takeItem(p, id, 'bag'); this.s.players[r].items[id] = (this.s.players[r].items[id] || 0) + 1; }
      const q = this.s.players[r];
      if (haveItem(q, id) > 0) this.eat(r, id);
    }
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
      if (!sl.both && !sl.open && j.claims[o] === slotId && !this.s.players[o].dead) return;
      j.claims[role] = slotId;
    }
    j.done = {};
    this.emit();
  }

  assignGo(role) {
    const j = this.s.joint;
    const node = this.node(j.node);
    j.claims = j.claims || {};
    if (!assignReady(node, j.claims, this.alive(), (r) => this.ctx(r))) return;
    j.done[role] = true;
    const alive = this.alive();
    if (!alive.every((r) => j.done[r])) return this.emit();
    this.s.joint = null;
    const names = Object.fromEntries(alive.map((r) => [r, this.s.players[r].char.name]));
    for (const r of alive) {
      const sl = node.slots.find((x) => x.id === j.claims[r]);
      for (const rr of alive) {
        const sl2 = node.slots.find((x) => x.id === j.claims[rr]);
        const together = (sl2.both || sl2.open) && alive.every((x) => j.claims[x] === sl2.id) && alive.length > 1;
        this.journal(r, { k: 'choice', t: `${names[rr]}은(는) ${sl2.label}${together ? '. 함께 간다.' : '을(를) 맡았다.'}` });
      }
      if (sl.effects) this.applyEffects(r, sl.effects);
      this.enter(r, this.resolveNext(sl.to, r));
    }
    this.emit();
  }

  // ---------- 맞대어 보기: 각자 쥔 단서를 탁자에 내려놓고, 질문 하나에 2장을 맞대어 답을 찾는다 ----------
  // node.board = { cards: [{id, by, name, text, if?, warn?, fx?, onLay?}], asks: [{id, q, pairs: [[a, b]], text, fx, near?, wrong?, if?}], clean?: {max, flag} }
  // 한 번 내려놓은 단서는 도로 가져갈 수 없다 (들은 말은 잊히지 않으니까). 안 내려놓은 단서는 상대가 있는 줄도 모른다

  onBoard(role, op, id) {
    const p = this.s.players[role];
    const j = this.s.joint;
    if (!j || j.node !== p.at || p.dead) return;
    const node = this.node(j.node);
    if (node.type !== 'board') return;
    const b = (j.board ||= newBoard());
    const ask = node.board.asks.find((x) => x.id === b.q);
    if (op === 'lay') {
      const c = boardHand(node, b, p.charId, this.ctx(role)).find((x) => x.id === id);
      if (!c) return;
      b.laid.push(c.id);
      b.note = null;
      this.s.flags[`laid_${c.id}`] = true;
      const o = other(role);
      for (const r of this.alive()) this.journal(r, { k: 'choice', t: `${p.char.name}이(가) 단서를 내려놓았다: ${c.name}` });
      if (c.fx) this.applyEffects(role, c.fx);
      if (c.onLay && !this.s.players[o].dead) this.applyEffects(o, c.onLay);
    } else if (op === 'ask') {
      const q = boardAsks(node, ctxUnion(this.s)).find((x) => x.id === id);
      if (!q || b.solved[q.id]) return;
      b.q = b.q === id ? null : id;
      b.note = null;
    } else if (op === 'sel') {
      if (!b.laid.includes(id)) return;
      b.sel = b.sel.includes(id) ? b.sel.filter((x) => x !== id) : [...b.sel, id].slice(-2);
      b.note = null;
    } else if (op === 'try') {
      if (!ask || b.sel.length !== 2 || b.solved[ask.id]) return;
      const hit = ask.pairs.some((pr) => pr.every((x) => b.sel.includes(x)));
      if (hit) {
        b.solved[ask.id] = true;
        b.note = { ok: true, ask: ask.id };
        for (const r of this.alive()) {
          this.journal(r, { k: 'choice', t: `두 단서가 맞물렸다: ${ask.q}` });
          this.journalLines(r, ask.text);
          this.applyEffects(r, ask.fx || {});
        }
        const clean = node.board.clean;
        if (clean && b.miss <= clean.max && boardAsks(node, ctxUnion(this.s)).every((x) => b.solved[x.id])) this.s.flags[clean.flag] = true;
        b.q = null;
      } else {
        b.miss += 1;
        const near = b.sel.map((x) => ask.near?.[x]).find(Boolean);
        const half = ask.pairs.some((pr) => pr.some((x) => b.sel.includes(x)));
        b.note = { ok: false, ask: ask.id, lines: [].concat(near || (half ? '1장은 맞는 자리에 놓인 것 같다. 다른 1장이 겉돈다.' : ask.wrong || '2장이 서로를 모르는 척한다. 이 질문의 답은 아닌 것 같다.')) };
      }
      b.sel = [];
    } else return;
    j.done = {};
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
    const total = die + checkBonus(intel);
    const ok = die === 20 || (die !== 1 && total >= dc);
    const text = ok ? h.text.map((t) => fillText(t, this.s, role)) : [fillText(p.char.hintFail || '생각을 정리해 보지만, 지금은 실마리가 잡히지 않는다.', this.s, role)];
    p.hints[p.at] = { ok, die, intel, grade, total, dc, text };
    this.journal(role, { k: 'hint', t: `지능 판정 ${total} / ${dc} → ${ok ? '성공' : '실패'}`, body: text, ok });
    if (ok) for (const t of text) this.addMemo(role, { t, imp: false });
    this.emit();
  }

  // ---------- 전투 ----------

  async startBattle(nodeId, bossOverride) {
    const node = this.node(nodeId);
    const boss = bossOverride || this.ch.bosses[node.boss];
    this.s.duelDef = boss.pvp ? boss : null;
    this.s.battleDef = bossOverride && !boss.pvp ? boss : null;
    this.s.joint = null;
    for (const r of this.alive()) this.s.players[r].stage = 'battle';
    this.s.battleNode = nodeId;
    this.s.phase = 'battle-enemy';
    this.emit();
    this.battle = new Battle(this);
    await this.battle.setup(boss.img || boss.pvp ? boss : { ...boss, img: node.boss }, this.battleChecks());
  }

  // 전투가 끝났다: 두 사람이 모두 '전투 종료'를 눌러야 다음으로 넘어간다
  battleOver(result) {
    const b = this.s.battle;
    b.result = result;
    b.closed = {};
    this.s.phase = 'battle-over';
    // 둘 다 쓰러졌으면 '전투 종료'를 누를 사람이 없다: 바로 끝낸다
    if (!b.pvp && !this.alive().length) return this.battleEnded(result);
    this.emit();
  }

  onBattleClose(role) {
    const b = this.s.battle;
    if (!b?.over || this.s.phase !== 'battle-over') return;
    b.closed[role] = true;
    const need = b.pvp ? ROLES.filter((r) => !this.s.players[r].dead) : this.alive();
    if (need.length && !need.every((r) => b.closed[r])) return this.emit();
    this.battleEnded(b.result);
  }

  // 전투 기록(우리가 나눈 말 포함)을 일지에 남긴다. 생각은 그 사람 것만
  archiveBattle() {
    const b = this.s.battle;
    if (!b) return;
    for (const r of ROLES) {
      if (this.s.players[r].dead && !b.units.some((u) => u.id === r)) continue;
      const lines = b.lines.filter((l) => !(l && typeof l === 'object' && l.to && l.to !== r)).map((l) => (typeof l === 'string' ? l : { k: l.k, who: l.who, t: l.t }));
      this.journal(r, { k: 'battle', t: b.name, lines });
    }
  }

  // 전투가 끝난 몸: 크게 다쳤으면 컨디션 나쁨, 필살기를 쓴 만큼 과부하(strain)가 쌓이는 캐릭터도 있다
  afterBattleBody() {
    const b = this.s.battle;
    for (const r of this.alive()) {
      const p = this.s.players[r];
      const u = b?.units?.find((x) => x.id === r);
      if (u && p.char.ult?.strain) {
        const used = (p.char.ult.uses || 0) - (u.ultLeft || 0);
        if (used > 0) {
          p.vars.strain = (p.vars.strain || 0) + used;
          this.journal(r, { k: 'sys', t: `전력을 쓴 만큼 몸 안쪽이 상했다. (과부하 누적 ${p.vars.strain})` });
        }
      }
      // 과부하 후유증: 전투가 끝난 순간의 과부하 단계만큼 몸에 남는다. 다음 전투들까지 이어진다
      const endOver = Math.max(u?.over || 0, p.vars.overAfter ? 3 : 0);
      delete p.vars.overAfter;
      const prev = p.vars.afterOver;
      if (prev) { prev.left -= 1; if (prev.left <= 0) { delete p.vars.afterOver; this.journal(r, { k: 'sys', t: '과부하 후유증이 가라앉았다.' }); } }
      if (endOver > 0) this.overAftermath(r, endOver);
      else if (p.hp < p.maxHp * 0.35) this.setCond(r, 'bad', '큰 부상');
    }
  }

  battleEnded(result) {
    const nodeId = this.s.battleNode;
    const node = this.node(nodeId);
    this.archiveBattle();
    this.s.phase = null;
    if (result === 'pvp') {
      const b = this.s.battle;
      for (const r of ROLES) {
        const p = this.s.players[r];
        if (p.dead) continue;
        p.hp = Math.max(p.hp, Math.round(p.maxHp * 0.25));
        p.stage = 'read';
        p.vars.duels = (p.vars.duels || 0) + 1;
        if (b.winner === r) { p.vars.duelWins = (p.vars.duelWins || 0) + 1; this.journal(r, { k: 'sys', t: '대련에서 이겼다.' }); }
        else this.journal(r, { k: 'sys', t: '대련에서 졌다. 잠깐 정신을 잃었다가 깨어났다.' });
      }
      this.s.flags[`duelWin_${this.s.players[b.winner]?.charId}`] = true;
      // 이야기 속 대련: 누가 이겼는지 그 장면의 플래그로 남긴다 (예: duel61_haru)
      if (node?.duelFlag && b.winner) this.s.flags[`${node.duelFlag}_${this.s.players[b.winner].charId}`] = true;
      this.s.battleLast = b;
      this.s.battle = null;
      const back = this.s.duelReturn;
      this.s.duelReturn = null;
      for (const r of this.alive()) {
        if (back?.[r] === '@hub') {
          // 일상에서 한 대련: 일상으로 돌아간다 (2시간이 흐른다)
          const p = this.s.players[r];
          p.stage = 'hub';
          p.hub = { ...(p.hub || {}), ready: false, busy: false, place: null, res: { label: '대련', lines: [b.winner === r ? '대련에서 이겼다.' : '대련에서 졌다. 잠깐 정신을 잃었다가 깨어났다.'] } };
          this.hubAdvance(r, { h: 2 });
          this.hubCheck(r);
          if (p.hub) p.hub.turnDone = true;
        } else this.enter(r, back?.[r] || this.resolveNext(node?.next || node?.win, r));
      }
      this.hubSync?.();
      this.hubTryGo();
      return this.emit();
    }
    this.afterBattleBody();
    if (result === 'win') {
      const boss = this.s.battleDef || this.ch.bosses[node.boss];
      if (this.s.gateRun) return this.gateRunEnd('win');
      // 22차 Part 2: 두 사람이 함께 있어야 하는 이야기 전투(node.revive)는 이긴 뒤 쓰러진 사람도 구조되어 함께 간다
      if (node.revive) for (const r of ROLES) {
        const p = this.s.players[r];
        if (p.dead || this.s.battle?.units?.some((u) => u.id === r && u.down)) { p.dead = false; p.hp = Math.max(1, Math.round(p.maxHp * 0.2)); p.stage = 'read'; this.journal(r, { k: 'sys', t: '쓰러졌다가 싸움이 끝난 뒤 동료 곁에서 정신을 차렸다.' }); }
      }
      for (const r of this.alive()) {
        this.journal(r, { k: 'sys', t: boss.winText || `${boss.name} 토벌.` });
        if (boss.title) this.grantTitle(r, boss.title);
        this.battleFx(r, boss.win);
        this.enter(r, this.resolveNext(node.win, r));
        if (boss.win?.lines) this.s.players[r].carry = { lines: boss.win.lines, at: this.s.players[r].at, label: '전투 결과' };
      }
      this.s.battleLast = this.s.battle;
      this.s.battle = null;
    } else if (this.s.gateRun) {
      return this.gateRunEnd('lose');
    } else if (node.loseAll) {
      // 두 사람 모두 쓰러져도 보여 줄 결말이 있다 (엔딩 D): 죽은 사람도 그 장면을 읽는다
      for (const r of ROLES) {
        const p = this.s.players[r];
        p.stage = 'read';
        this.enter(r, node.loseAll);
      }
      this.s.battleLast = this.s.battle;
      this.s.battle = null;
      return this.emit();
    } else if (node.lose) {
      // 대련처럼 목숨이 걸리지 않은 싸움, 또는 지면 구조대가 오는 싸움: 진 쪽도 살아서 이야기가 이어진다
      // (둘 다 쓰러져 진 경우만. 이긴 싸움에서 죽은 사람은 그대로)
      const boss = this.s.battleDef || this.ch.bosses[node.boss];
      for (const r of ROLES) {
        const p = this.s.players[r];
        if (p.dead) { p.dead = false; p.hp = 1; this.journal(r, { k: 'sys', t: '정신을 잃었다가 구조되었다.' }); }
      }
      for (const r of ROLES) {
        const p = this.s.players[r];
        p.hp = Math.max(1, p.hp);
        p.stage = 'read';
        this.journal(r, { k: 'sys', t: `${boss.name}에게 졌다.` });
        this.battleFx(r, boss.lose);
        this.enter(r, this.resolveNext(node.lose, r));
        if (boss.lose?.lines) p.carry = { lines: boss.lose.lines, at: p.at, label: '전투 결과' };
      }
      this.s.battleLast = this.s.battle;
      this.s.battle = null;
    } else {
      this.s.over = 'dead';
    }
    if (!this.alive().length) this.s.over = 'dead';
    this.emit();
  }

  // 보스 정의의 win / lose: { lines, ...효과, by: {캐릭터: 효과} }
  battleFx(role, fx) {
    if (!fx) return;
    const { lines, by, ...rest } = fx;
    if (lines) this.journalLines(role, lines);
    this.applyEffects(role, rest);
    const mine = by?.[this.s.players[role].charId];
    if (mine) this.applyEffects(role, mine);
  }

  // 저장해 둔 상태로 되돌린다. 전투 중이던 저장은 전투 직전으로 돌아간다.
  load(saved) {
    if (this.battle) this.battle.stopped = true;
    this.battle = null;
    const s = renameSaved(structuredClone(saved));
    s.toast = null;
    s.chat = s.chat || [];
    for (const r of ROLES) {
      const p = s.players[r];
      p.vars = p.vars || {};
      // 예전 저장: 바깥 HP·MP가 전투와 다른 눈금이었다 → 같은 비율로 전투 눈금에 맞춘다
      if (p.hpScale !== 2 && p.char) {
        p.rescale = { hp: p.maxHp ? (p.hp ?? 0) / p.maxHp : 1, mp: p.maxMp ? (p.mp ?? 0) / p.maxMp : 1 };
        p.hpScale = 2;
      }
      // 예전 저장: NPC 신뢰도를 둘이 함께 썼다 → 캐릭터마다 같은 값에서 출발
      p.rel = p.rel || { ...(s.rel || {}) };
      p.codeTries = p.codeTries || {};
      p.pouch = p.pouch || {};
      p.memos = p.memos || [];
      p.gold = p.gold ?? 0;
      p.food = p.food ?? 80;
      // 예전 저장: 시계·날씨가 하나였다 → 사람마다
      p.clock = p.clock || { ...(s.clock || { day: 1, hour: 7 }) };
      p.clockDone = p.clockDone || { ...(s.clockDone || {}) };
      p.weather = p.weather || s.weather || 'clear';
      p.equip = p.equip || emptyEquip();
      fixOldGifts(p, (id) => this.itemName(id), equippedIds(p));
      p.orders = p.orders || [];
      p.auctions = p.auctions || {};
      p.dayFlash = null;
      if (p.hub) { p.hub.busy = false; if (p.hub.res?.pending) p.hub.res = null; }
      // 예전 저장은 기록마다 본문을 따로 들고 있었다. 일지와 맞으면 범위만 남긴다.
      const total = (p.records || []).reduce((n, x) => n + (x.count || 0), 0);
      if (total <= (p.journal || []).length) for (const x of p.records || []) delete x.entries;
    }
    s.clock = s.clock || { day: 1, hour: 7 };
    s.clockDone = s.clockDone || {};
    s.chatRead = s.chatRead || {};
    s.dayFlash = null;
    s.visits = s.visits || [];
    s.giftPing = null;
    if (s.invite?.stage === 'busy') s.invite = null;
    // 진행 중이던 경매·게이트 출동은 이어서 할 수 없다 (경매는 다시 열 수 있다)
    if (s.auctionLive?.state === 'run') s.auctionLive = null;
    if (s.gateRun && !s.battle) s.gateRun = null;
    for (const r of ROLES) { const p = s.players[r]; p.cond = p.cond || 'normal'; }
    // 예전 저장에서 '하루 고르기'였던 장면은 이제 일상
    for (const r of ROLES) {
      const p = s.players[r];
      const node = this.node(p.at);
      if (node?.type === 'hub' && !p.dead && p.stage !== 'hub' && p.stage !== 'battle') {
        p.stage = 'hub';
        p.hub = { ready: false, forced: false, res: null, place: null, done: {}, busy: false };
        if (s.joint?.node === p.at) s.joint = null;
      }
    }
    // 예전 저장: 끝이던 장면이 이제는 다음 파트로 이어진다 (Part 1 끝 → 7장) → 함께 '계속'을 누를 수 있게 되돌린다
    let reopen = null;
    for (const r of ROLES) {
      const p = s.players[r];
      const node = this.node(p.at);
      if (p.stage === 'end' && node && !node.end && node.next && !p.dead) { p.stage = 'wait'; reopen = p.at; }
    }
    if (reopen) { s.over = null; if (s.joint?.node === reopen) s.joint = null; }
    const fighting = s.battle && !s.battle.over;
    const closing = s.battle && s.battle.over;
    if (!fighting && !closing) { s.phase = null; if (s.battle) s.battle = null; }
    if (closing) { s.phase = 'battle-over'; s.battle.closed = {}; }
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
    if (reopen) this.tryStartJoint(reopen);
    // 눈금을 바꾼 예전 저장: 최대치를 새로 계산하고 남은 비율은 그대로
    for (const r of ROLES) {
      const p = s.players[r];
      if (!p.rescale) continue;
      const k = p.rescale;
      delete p.rescale;
      p.maxHp = p.maxHp || 1; p.maxMp = p.maxMp || 1;
      this.refreshMax?.(r);
      p.hp = p.dead ? 0 : Math.max(1, Math.round(p.maxHp * k.hp));
      p.mp = Math.round(p.maxMp * k.mp);
    }
    if (closing) {
      this.battle = new Battle(this);
      this.battle.resume(s.battle.pvp ? s.duelDef : s.battleDef || this.ch.bosses[this.node(s.battleNode)?.boss], this.battleChecks());
    }
    if (fighting) {
      // 전투 도중 저장: 그 라운드부터 이어 간다
      const node = this.node(s.battleNode);
      this.battle = new Battle(this);
      this.battle.resume(s.battle.pvp ? s.duelDef : s.battleDef || this.ch.bosses[node?.boss], this.battleChecks());
      this.battle.resumeRun();
      return;
    }
    this.emit();
  }

  battleChecks() {
    // 시험 전투에서 '단서를 다 안다'를 고르면 모든 조건이 참
    if (this.s.test?.all) return { check: () => true, checkFor: () => true };
    return {
      check: (c) => meets(c, ctxUnion(this.s)),
      checkFor: (r, c) => meets(c, ctxFor(this.s, r)),
    };
  }

  // 시험 전투: 이야기 없이 보스 하나와 바로 붙는다 (저장하지 않는다)
  async startTest(bossKey, all = false) {
    const bosses = this.ch.bosses || {};
    const boss = bossKey === 'spar' ? (bosses.spar || { pvp: true, name: '대련' }) : bosses[bossKey];
    if (!boss) throw new Error(`보스 ${bossKey}를 찾지 못했어요.`);
    this.s.test = { boss: bossKey, all };
    addTestNodes(this.ch, bossKey);
    for (const r of ROLES) { const p = this.s.players[r]; p.at = 'test-battle'; p.stage = 'battle'; p.know = p.know || {}; }
    if (all) for (const r of ROLES) { const p = this.s.players[r]; for (const it of this.testItems(boss)) p.pouch[it] = (p.pouch[it] || 0) + 1; }
    await this.startBattle('test-battle', bossKey === 'spar' ? boss : null);
  }

  testItems(boss) {
    const out = [];
    const walk = (c) => { if (!c || typeof c !== 'object') return; if (c.item) out.push(c.item); for (const k of ['any', 'all']) for (const x of c[k] || []) walk(x); };
    for (const sp of boss.specials || []) walk(sp.if);
    for (const m of boss.mods || []) walk(m.if);
    // 01의 전투용 카드·소모품도 하나씩
    for (const id of ['flare', 'permit', 'firstAid', 'sedative', 'manaAmp']) if (this.ch.items?.[id]) out.push(id);
    return out;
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

// 시험 전투용 가짜 장면. 참가자 쪽 캠페인에도 같은 장면을 넣어야 화면이 그려진다
export function addTestNodes(ch, bossKey) {
  ch.nodes['test-battle'] = { type: 'battle', joint: true, boss: bossKey, win: 'test-end', lose: 'test-end', title: '시험 전투', place: '전투 시험장', text: [] };
  ch.nodes['test-end'] = { joint: true, title: '시험 끝', place: '전투 시험장', text: ['시험 전투가 끝났다. 화면 위의 ‘다시 시작’으로 다른 보스와 붙어 볼 수 있다.'] };
}

// 일상·장비·대장간·백화점·경매·행운 줍기 (js/daily.js)
installDaily(GameHost, { other, fillText, clockLabel, haveItem, meets, ROLES });
// 분산 지휘 (js/fronts.js)
installFronts(GameHost, { other, fillText, meets, ctxUnion });
// 술래잡기 (js/chase.js)
installChase(GameHost, { meets, ctxUnion, fillText });
// 기록 맞추기 (js/relic.js)
installRelic(GameHost, { meets, ctxUnion, fillText });
// 두 개의 마이크 (js/mics.js)
installMics(GameHost, { meets, ctxFor, fillText });
// 방향이 뒤바뀐 바다 (js/sail.js)
installSail(GameHost, { meets, ctxUnion, fillText });
// 겹쳐 읽는 장부 (js/ledger.js)
installLedger(GameHost, { fillText });
// 보증인 심사와 협약서 (js/vow.js)
installVow(GameHost, { meets, ctxFor, fillText });
// 세 잔의 차 (js/tea.js), 보이려고 하는 싸움 (js/sham.js)
installTea(GameHost, { meets, ctxFor, fillText });
installSham(GameHost, { meets, ctxFor, fillText });
// 일곱 시계의 전화 (js/dials.js)
installDials(GameHost, { meets, ctxFor, fillText });
// 괜찮다는 다섯 도시 (js/dispatch.js)
installDispatch(GameHost, { fillText });
// 두 집의 신문 (js/cross.js), 빼앗긴 이름의 말 가리기 (js/names.js)
installCross(GameHost, { fillText });
installNameMask(GameHost, { other });
// 손짓으로 맞추는 말 (js/sign.js)
installSign(GameHost, { fillText });
// 보정 없는 주사위 (js/toss.js)
installToss(GameHost, { fillText });
// 두 사람이 적은 책 읽기 (js/pages.js)
installPages(GameHost, { fillText });
