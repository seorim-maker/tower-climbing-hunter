// 일상·장비·대장간·백화점·경매·행운 줍기. GameHost에 메서드로 붙는다 (installDaily).
//
// 일상(hub): 이야기가 쉬어 가는 장면. 각자 '일상' 메뉴에서 활동을 고르면 그 사람의 시계만 흐른다.
// - 둘 다 '이야기 진행'을 누르면 다음 이야기로. 정해진 시각(until)이 되면 긴급 호출로 강제로 넘어간다.
// - 같은 날 같은 곳에 시간이 겹치게 가면 우연히 마주친다.
// - 초대(집)·대련은 상대가 받아야 한다. 받으면 두 사람의 시계를 늦은 쪽에 맞춘다.
import { putNote } from './keeps.js';
import { fmtG } from './ko.js';
import { GRADE_ORDER, statVal, checkBonus, derive } from './rules.js';

// 시계 {day, hour} 또는 장면의 시각 {day, h}를 시간 단위 하나로
export const absH = (ck) => (ck?.day ?? 1) * 24 + (ck?.hour ?? ck?.h ?? 0);
export const fromAbs = (h) => ({ day: Math.floor(h / 24), hour: h % 24 });
export const partOf = (hour) => (hour >= 6 && hour < 17 ? 'day' : hour >= 17 && hour < 20 ? 'eve' : 'night');

// 날마다 정해지는 날씨 (두 사람이 같은 날이면 같은 하늘)
export function weatherOf(day) {
  const r = seeded(day, 7);
  return r < 0.6 ? 'clear' : r < 0.85 ? 'cloud' : 'rain';
}

// 가게 여는 시간 [열기, 닫기). [18, 6]처럼 넘어가면 밤사이
export function isOpen(opt, hour) {
  if (!opt?.open) return true;
  const [a, b] = opt.open;
  return a <= b ? hour >= a && hour < b : hour >= a || hour < b;
}

export const SLOT_NAMES = { weapon: '무기', acc: '장신구', armor: '방어구' };
export const SLOT_N = { weapon: 1, acc: 3, armor: 2 };
export const FX_NAMES = { hit: '명중', dmg: '피해', range: '사거리', move: '이동', defense: '방어', mdef: '정신 방어', hp: '최대 체력', mp: '최대 MP', check: '판정' };
export function fxText(fx = {}) {
  return Object.entries(fx).filter(([, v]) => v).map(([k, v]) => (k === 'dmg' ? `피해 +${Math.round(v * 100)}%` : k === 'recoil' ? `반동 -${Math.round(v * 100)}%` : `${FX_NAMES[k] || k} ${v > 0 ? '+' : ''}${v}`)).join(' · ');
}
export function emptyEquip() { return { weapon: null, acc: [null, null, null], armor: [null, null] }; }
export function equippedIds(p) {
  const e = p.equip || emptyEquip();
  return [e.weapon, ...(e.acc || []), ...(e.armor || [])].filter(Boolean);
}
// 끼고 있는 장비 효과의 합
export function eqFx(p, ch) {
  const out = {};
  for (const id of equippedIds(p)) {
    for (const [k, v] of Object.entries(ch?.items?.[id]?.equip?.fx || {})) out[k] = (out[k] || 0) + v;
  }
  return out;
}

// 음식 기운: 한 번에 하나만 (겹치지 않는다). 더 센 것이 오면 바뀐다. 배탈은 무엇이든 덮는다.
export const MEALS = {
  divine: { rank: 3, name: '천상의 기운', hours: 48, desc: '다음 전투 5턴 동안 명중 +5, 방어 +3, 주는 피해 1.5배', good: true },
  good: { rank: 2, name: '든든함', hours: 24, desc: '다음 전투 3턴 동안 명중 +3, 주는 피해 1.2배', good: true },
  bad: { rank: -1, name: '배탈', hours: 12, desc: '다음 전투 3턴 동안 명중 -3, 방어 -2', good: false },
  dish: { rank: 2, name: '전식 기운', hours: 12, desc: '전투 전에 먹은 든든한 한 끼. 다음 전투에 효과를 가지고 들어간다', good: true },
};

export const canFloor = (grade, min) => GRADE_ORDER.indexOf(grade) >= GRADE_ORDER.indexOf(min);

// 경매가 열리는 날: auction.wd(요일 목록, 0=월)가 있으면 그 요일마다, 없으면 every일마다
const wdOf = (ch, day) => ((ch.calendar?.wd ?? 0) + day - 1) % 7;
export function auctionOpenDay(ch, day) {
  if (ch.auction?.wd) return ch.auction.wd.includes(wdOf(ch, day));
  return (day - 1) % (ch.auction?.every || 3) === 0;
}
export function auctionLot(ch, day) {
  const lots = ch.auction?.lots || [];
  if (!lots.length) return null;
  if (ch.auction?.wd) { let n = 0; for (let d = 1; d < day; d += 1) if (auctionOpenDay(ch, d)) n += 1; return lots[n % lots.length]; }
  return lots[Math.floor((day - 1) / (ch.auction?.every || 3)) % lots.length];
}
export function nextAuctionDay(ch, day) {
  let d = day + 1;
  while (!auctionOpenDay(ch, d) && d < day + 30) d += 1;
  return d;
}
export const BID_LEVELS = [1, 1.25, 1.6, 2];

export function hubNode(ch, p) {
  const n = ch.nodes[p?.at];
  return n?.type === 'hub' ? n : null;
}

// 날마다 정해지는 난수 (두 사람이 같은 날이면 같은 값)
export function seeded(day, salt = 0) {
  // 32비트 부호 없는 정수로만 계산한다 (^ 연산이 음수를 만들면 목록 순번이 어긋난다)
  let x = (Math.imul(day, 2654435761) + Math.imul(salt, 40503) + 977) >>> 0;
  x = Math.imul(x ^ (x >>> 13), 1274126177) >>> 0;
  x = (x ^ (x >>> 16)) >>> 0;
  return (x % 10000) / 10000;
}

// 일상 목록은 날마다 조금씩 바뀐다: rot 묶음에서 그날 몇 개만 문을 연다
// 21차: 고를 수 있는 것(조건·날짜가 맞는 것) 중에서 뽑는다. 예전엔 날짜가 안 맞는 돌발 이벤트가 뽑혀 하루가 텅 비곤 했다
export function rotationOf(ch, day, eligible = null) {
  const pools = {};
  for (const o of ch.daily?.options || []) if (o.rot && (!eligible || eligible.has(o.id))) (pools[o.rot] ||= []).push(o.id);
  const on = new Set();
  for (const [k, ids] of Object.entries(pools)) {
    const n = ch.daily?.rotate?.[k] ?? Math.ceil(ids.length * 0.6);
    ids.map((id, i) => [seeded(day, i * 31 + k.length * 7), id]).sort((a, b) => a[0] - b[0]).slice(0, n).forEach(([, id]) => on.add(id));
  }
  return on;
}

// 그날의 고등급 게이트 (가끔 열린다)
// 한 번 누가 닫은 게이트는 그 뒤로 다시 뜨지 않는다 (closed: s.gatesClosed)
export function gateEventOf(ch, day, closed = null) {
  const ge = ch.gateEvents;
  const all = ge?.list || [];
  const shut = closed || {};
  // 오늘 닫힌 게이트는 그날 안에서는 '닫힘'으로 보이게 남겨 둔다
  const today = all.find((x) => shut[x.id] === day);
  if (today) return today;
  // 날짜가 정해진 게이트(S급 국가 재난 등)는 그 기간에만, 무작위 목록에는 안 들어간다
  const fixed = all.find((x) => x.days && !shut[x.id] && day >= x.days[0] && day <= x.days[1]);
  if (fixed) return fixed;
  const list = all.filter((x) => !shut[x.id] && !x.days);
  if (!list.length || seeded(day, 991) > (ge.chance ?? 0.5)) return null;
  return list[Math.floor(seeded(day, 313) * list.length)];
}

// 대장간 명장이 받아 주는지: 'ok'(믿는 사람이거나 마음을 돌렸다) / 'withFav'(믿는 사람과 같이 왔다) / null
export function smithTrust(ch, p, q) {
  const tr = ch.smith?.smiths?.yoon?.trust || {};
  if (p.charId === tr.char || p.vars?.yoonOk) return 'ok';
  if (q && !q.dead && q.charId === tr.char && q.hub?.place?.id === 'smith') return 'withFav';
  return null;
}
// 의뢰비: 이야기에서 신세를 갚은 대장장이는 깎아 준다 (smiths.<id>.off = {if, pct}). ok(조건)은 부르는 쪽이 넘긴다
export function orderFee(sm, o, ok) {
  const off = sm?.off && ok(sm.off.if) ? sm.off.pct : 0;
  return Math.round((o.fee * (100 - off)) / 100);
}
// 명장 마음을 돌릴 수 있는 물건 (손으로 만든 음식 등)
export function smithGiftOf(ch, p) {
  const keys = ch.smith?.smiths?.yoon?.trust?.gifts || [];
  return Object.keys({ ...(p.items || {}), ...(p.pouch || {}) }).find((k) => keys.some((g) => k === g || (g.endsWith('_') && k.startsWith(g))) && (p.pouch?.[k] || 0) + (p.items?.[k] || 0) > 0) || null;
}

// 그 일상 장면의 지도: 노드에 map이 있으면 그 지도(예: 카이로), 없으면 기본 서울 지도
export function mapOf(ch, node) {
  return (node?.map && ch.maps?.[node.map]) || ch.map || { spots: {} };
}

// 지금 고를 수 있는 일상 활동 (공통 + 그 장면에만 있는 것)
// 공통 활동은 maps(기본 ['seoul'])에 그 지도 이름이 있어야 뜬다. 허브에 only: [id…]가 있으면 그 활동만 남는다 (수사하는 날처럼 놀러 갈 수 없는 때)
export function hubOptions(ch, node, ctx, p) {
  const mapId = node?.map || 'seoul';
  const common = (ch.daily?.options || []).filter((o) => (o.maps || ['seoul']).includes(mapId) && (!node?.only || node.only.includes(o.id)));
  const list = [...common, ...(node?.extra || []).map((o) => ({ ...o, once: o.once ?? true, hours: o.hours ?? 4 }))];
  const day = p?.clock?.day ?? 1;
  const grade = p?.char?.grade || 'E';
  const ok = list.filter((o) => {
    if (o.if && !ctx.meets(o.if)) return false;
    if (o.days && !o.days.includes(day)) return false;
    if (o.minGrade && !canFloor(grade, o.minGrade)) return false;
    if (o.maxGrade && GRADE_ORDER.indexOf(grade) > GRADE_ORDER.indexOf(o.maxGrade)) return false;
    return true;
  });
  // 날마다 여는 묶음은 '오늘 고를 수 있는 것' 중에서 뽑는다 (한 번 한 돌발 이벤트도 그날 뽑힌 자리는 지킨다)
  const rot = rotationOf(ch, day, new Set(ok.map((o) => o.id)));
  return ok.filter((o) => !(o.once && p?.hub?.done?.[o.id]) && !(o.rot && !rot.has(o.id)));
}

// 지도: 그 활동이 어느 자리(핀)에 있는지. 'home'은 내 집, 'partnerHome'은 상대 집
export function spotOf(ch, o, p, q, node = null) {
  const m = mapOf(ch, node);
  if (o.spot === 'home') return m.homes?.[p.charId] || 'home';
  if (o.spot === 'partnerHome') return m.homes?.[q?.charId] || 'home';
  return o.spot || (o.group === 'home' ? m.homes?.[p.charId] || 'home' : o.group === 'work' ? 'bureau' : 'hangang');
}

// 그 사람의 일상 상태를 화면용으로 정리한다
export function hubState(s, ch, role) {
  const p = s.players[role];
  const node = hubNode(ch, p);
  if (!node || p.stage !== 'hub') return null;
  const left = node.until ? absH(node.until) - absH(p.clock) : null;
  return { node, left, forced: Boolean(p.hub?.forced), ready: Boolean(p.hub?.ready) };
}

const pick = (arr) => arr[Math.floor(Math.random() * arr.length)];

export function installDaily(GameHost, { other, fillText, clockLabel, haveItem, meets, ROLES }) {
  Object.assign(GameHost.prototype, {
    // ---------- 일상 들어가기 / 나가기 ----------
    hubEnter(role, node) {
      const p = this.s.players[role];
      p.stage = 'hub';
      p.hub = { ready: false, forced: false, res: null, place: null, done: {}, busy: false };
      p.weather = node.weather || weatherOf(p.clock.day);
      if (node.endless) this.s.cleared = true;
      this.newsRoll(role);
      this.hubCheck(role);
      this.hubTryGo();
    },

    // 오늘의 신문: 같은 허브·같은 날이면 두 사람이 같은 신문을 본다. 한 번 실린 기사는 다시 나오지 않는다.
    // ch.news.items = [{ id, kind: main|world|life|sns, head, by, body, if?, hubs?, from?, to?, w? }]
    newsRoll(role) {
      const p = this.s.players[role];
      const all = this.ch.news?.items || [];
      const hub = p.stage === 'hub' ? p.at : p.hub?.back;
      if (!all.length || !hub) return;
      const day = p.clock?.day ?? 1;
      const nv = (this.s.news ||= { seen: {}, days: {} });
      const key = `${hub}:${day}`;
      if (nv.days[key]) return;
      const ctx = this.ctx(role);
      const out = [];
      for (const [kind, n] of Object.entries(this.ch.news.perDay || { main: 1, world: 1, life: 1, sns: 1 })) {
        const fit = all.filter((x) => x.kind === kind && !nv.seen[x.id] && (!x.hubs || x.hubs.includes(hub)) && meets(x.if, ctx)
          && (x.from == null || day >= x.from) && (x.to == null || day <= x.to));
        fit.map((x, i) => [-(x.w || 0) + seeded(day, i * 17 + 5), x]).sort((a, b) => a[0] - b[0]).slice(0, n).forEach(([, x]) => out.push(x.id));
      }
      for (const id of out) nv.seen[id] = true;
      nv.days[key] = out;
    },

    hubNodeOf(role) {
      const p = this.s.players[role];
      return p.stage === 'hub' ? hubNode(this.ch, p) : null;
    },

    // 정해진 시각이 되면 긴급 호출: 일상은 잠기고 이야기로 넘어갈 준비가 된다
    hubCheck(role) {
      const p = this.s.players[role];
      const node = this.hubNodeOf(role);
      if (!node?.until || p.hub.forced) return;
      if (absH(p.clock) < absH(node.until)) return;
      p.hub.forced = true;
      p.hub.ready = true;
      p.hub.place = null;
      this.roomEnd(role);
      const lines = (node.urgent || ['긴급 호출. 이야기로 돌아간다.']).map((t) => fillText(t, this.s, role));
      this.journal(role, { k: 'sys', t: '긴급 호출' });
      this.journalLines(role, lines);
      p.hub.res = { label: '긴급 호출', lines, urgent: true };
      this.toast('긴급 호출: 스토리로 돌아갑니다', role);
      const inv = this.s.invite;
      if (inv && (inv.from === role || inv.ans == null)) this.s.invite = null;
      this.hubTryGo();
    },

    // 두 사람이 모두 준비되면 다음 이야기로
    hubTryGo() {
      const alive = this.alive();
      if (!alive.length) return;
      const ps = alive.map((r) => this.s.players[r]);
      if (!ps.every((p) => p.stage === 'hub' && p.hub?.ready && p.at === ps[0].at)) return;
      const node = this.node(ps[0].at);
      if (node.endless || !node.next) return;
      this.s.invite = null;
      this.s.room = null;
      if (this.s.auctionLive?.state !== 'run') this.s.auctionLive = null;
      const mx = Math.max(...ps.map((p) => absH(p.clock)));
      for (const r of alive) {
        const d = mx - absH(this.s.players[r].clock);
        if (d > 0) this.advanceClock(r, { h: d });
      }
      for (const r of alive) {
        this.s.players[r].hub = null;
        this.enter(r, this.resolveNext(node.next, r));
      }
    },

    onHubReady(role, on) {
      const p = this.s.players[role];
      if (!this.hubNodeOf(role) || p.dead || p.hub.forced || p.hub.busy) return;
      if (on && (p.hub.place || this.s.invite?.ans === true)) return;
      p.hub.ready = Boolean(on);
      if (on && this.s.invite && this.s.invite.from === role && this.s.invite.ans == null) this.s.invite = null;
      if (on) this.hubSync();
      this.hubTryGo();
      this.emit();
    },

    // 시계를 움직이되 일상의 마감 시각(until)을 넘기지 않는다
    hubAdvance(role, c) {
      const p = this.s.players[role];
      const node = this.hubNodeOf(role);
      const before = absH(p.clock);
      this.advanceClock(role, c);
      if (node?.until && absH(p.clock) > absH(node.until)) {
        const back = fromAbs(absH(node.until));
        p.clock.day = back.day;
        p.clock.hour = back.hour;
      }
      this.newsRoll(role);
      return absH(p.clock) - before;
    },

    // ---------- 날이 바뀔 때만 기다린다 ----------
    // 같은 날 안에서는 각자 자유롭게 움직인다. 먼저 다음 날로 넘어간 사람은 상대가 그날을 마칠 때까지 기다린다.
    // (날짜가 어긋나 4월 3일의 사람이 4월 2일의 사람 집에 찾아가는 일은 없다)
    // 일상에 있는가 (일상에서 NPC를 만나러 간 사람도 일상에 있는 것으로 친다)
    hubAt(role) {
      const p = this.s.players[role];
      if (p.dead || !p.hub) return null;
      if (p.stage === 'hub') return p.at;
      return p.hub.back || null;
    },
    hubPair(role) {
      const a = this.hubAt(role);
      const b = this.hubAt(other(role));
      return a && b && a === b ? other(role) : null;
    },
    hubWaiting(role) {
      const p = this.s.players[role];
      // 날짜가 앞선 사람만 기다린다 (남아 있던 기다림 표시 때문에 뒤처진 사람이 멈추지 않게)
      const q = this.s.players[other(role)];
      return Boolean(p.hub?.turnDone && this.hubPair(role) && p.clock.day > q.clock.day);
    },
    hubTurnEnd(roles) {
      for (const r of [].concat(roles)) { const h = this.s.players[r].hub; if (h) h.turnDone = true; }
      this.hubSync();
    },
    hubSync() {
      const inHub = this.alive().filter((r) => this.hubAt(r));
      const pair = inHub.length === 2 && this.hubAt(inHub[0]) === this.hubAt(inHub[1]);
      if (!pair) { for (const r of inHub) this.s.players[r].hub.turnDone = false; return; }
      const day = (r) => this.s.players[r].clock.day;
      // 함께 하는 일·실시간 경매 중에도 '기다림'은 풀어 준다 (상대가 경매 중이라 내 기다림이 안 풀리던 문제).
      // 앞선 사람만 기다리고, 날짜가 같거나 뒤처진 사람은 늘 움직일 수 있다.
      if (this.s.invite?.ans === true || this.s.auctionLive?.state === 'run') {
        for (const r of inHub) if (day(r) <= day(other(r))) this.s.players[r].hub.turnDone = false;
        return;
      }
      for (const r of inHub) {
        const p = this.s.players[r];
        const ahead = day(r) > day(other(r)) && !this.s.players[other(r)].hub.forced && !this.s.players[other(r)].hub.ready;
        if (ahead && !p.hub.turnDone) {
          this.journal(r, { k: 'sys', t: `${clockLabel(p.clock).date}. ${this.s.players[other(r)].char.name}이(가) 그 전날을 마칠 때까지 기다린다.` });
        }
        p.hub.turnDone = ahead;
      }
      // 마감 시각 확인은 맨 뒤에 (긴급 호출이 나면 일상이 끝나 hub가 사라진다)
      for (const r of inHub) if (this.s.players[r].hub && this.s.players[r].stage === 'hub') this.hubCheck(r);
      this.hubTryGo();
    },

    busyInvite(role) {
      const inv = this.s.invite;
      return Boolean(inv && (inv.from === role || inv.ans === true || (inv.ans == null && other(inv.from) === role)));
    },

    // ---------- 활동 하나 ----------
    async onDaily(role, id) {
      const p = this.s.players[role];
      const node = this.hubNodeOf(role);
      if (!node || p.dead || p.hub.forced || p.hub.place || p.hub.busy || this.busyInvite(role) || this.hubWaiting(role)) return;
      const ctx = this.ctx(role);
      const opt = hubOptions(this.ch, node, { meets: (c) => meets(c, ctx) }, p).find((o) => o.id === id);
      if (!opt || !isOpen(opt, p.clock.hour)) return;
      if (opt.cost && (p.gold || 0) < opt.cost) return;
      // 상대가 함께하는 일(초대·방문): 상대 화면에 알림이 가고, 상대가 받아야 시작한다. special은 그 방문에서만 고를 수 있는 함께 할 일
      if (opt.invite) return this.onInvite(role, opt.invite, { special: opt.special || null, optId: opt.id });
      this.roomEnd(role);
      if (opt.place === 'auction' && !auctionOpenDay(this.ch, p.clock.day)) return;
      const label = fillText(opt.label, this.s, role);
      // 지금 있는 지도 장소 (배경 그림·음악용)
      const homes = mapOf(this.ch, node).homes || {};
      p.hub.spot = opt.spot === 'home' ? homes[p.charId] : opt.spot === 'partnerHome' ? homes[this.s.players[other(role)]?.charId] : opt.spot || null;
      p.hub.ready = false;
      p.hub.busy = true;
      p.hub.res = { pending: true, label };
      this.emit();
      const ck = clockLabel(p.clock);
      this.journal(role, { k: 'scene', t: label, place: `${ck.date} ${ck.time}` });
      if (opt.narr) this.journal(role, { k: 'choice', t: fillText(opt.narr, this.s, role) });
      // 그 장소에 가는 장면: 시간대·날씨에 맞는 것 중 하나
      const part = partOf(p.clock.hour);
      const fits = (opt.scenes || []).filter((v) => !v.if || meets(v.if, ctx)).filter((v) => !v.when || v.when === part || (v.when === 'rain' && p.weather === 'rain'));
      const rainy = fits.filter((v) => v.when === 'rain');
      const timed = fits.filter((v) => v.when && v.when !== 'rain');
      const pool = rainy.length && Math.random() < 0.7 ? rainy : timed.length && Math.random() < 0.6 ? timed : fits.filter((v) => v.when !== 'rain');
      // 집밥: 메뉴가 날마다 바뀐다 (요리법 목록 중 하나). 장면도 그 요리의 장면으로
      let cookId = opt.cook;
      if (Array.isArray(cookId)) {
        p.vars.cookN = (p.vars.cookN || 0) + 1;
        cookId = cookId[(p.clock.day * 3 + p.vars.cookN + (role === 'guest' ? 2 : 0)) % cookId.length];
      }
      const cookScene = cookId ? this.ch.recipes?.[cookId]?.scene : null;
      // 장면은 아직 안 본 것부터. 다 봤으면 scenesDone(있으면), 없으면 처음부터 다시
      const seenSc = ((p.vars.scSeen ||= {})[opt.id] ||= []);
      const idxOf = (v) => (opt.scenes || []).indexOf(v);
      let fresh = pool.filter((v) => !seenSc.includes(idxOf(v)));
      if (!fresh.length) fresh = fits.filter((v) => !seenSc.includes(idxOf(v)));
      if (!fresh.length && opt.scenesDone) fresh = [{ lines: opt.scenesDone }];
      if (!fresh.length) { seenSc.length = 0; fresh = pool.length ? pool : fits; }
      const chosen = fresh.length ? pick(fresh) : null;
      if (chosen && !cookScene && idxOf(chosen) >= 0) seenSc.push(idxOf(chosen));
      let scene = cookScene || chosen?.lines || [];
      // 단서 재검토: 가진 단서 사이의 연결 힌트 한 건 (본 것은 빼고)
      if (opt.review) {
        const ctx2 = this.ctx(role);
        p.vars.reviewed ||= 0;
        const seen = p.reviewSeen ||= [];
        const h = (this.ch.daily?.review || []).find((x, i) => !seen.includes(i) && meets(x.if, ctx2));
        if (h) { seen.push(this.ch.daily.review.indexOf(h)); scene = [...scene, `※ 연결 힌트: ${h.text}`]; this.addMemo(role, { t: `연결 힌트: ${h.text}` }); }
        else scene = [...scene, '※ 지금 가진 것들로는 새로 이어지는 것이 없다.'];
      }
      const sceneLines = scene.map((t) => fillText(t, this.s, role));
      this.journalLines(role, sceneLines);
      const from = absH(p.clock);
      const hours = opt.hours ?? 2;
      if (opt.talk && this.node(opt.talk)) {
        // NPC를 만나러 간다: 대화 장면으로 들어갔다가 '헤어진다'로 일상에 돌아온다
        this.hubAdvance(role, { h: hours });
        const meet = this.meetCheck(role, opt, from, from + hours);
        p.hub.back = p.at;
        p.hub.busy = false;
        p.hub.res = null;
        p.hub.talkLabel = label;
        p.hub.talkMeet = meet || null;
        if (opt.once || node.extra?.some((x) => x.id === opt.id)) p.hub.done[opt.id] = true;
        this.enter(role, opt.talk);
        const pair = this.talkPair?.(role);
        if (pair) {
          this.talkState(role);
          const me = p.char.name, you = this.s.players[pair].char.name;
          this.talkPush(role, { kind: 'act', who: '', t: `${me}도 자리에 합류했다. 지금부터 ${you}와 함께 이야기한다.` });
          this.toast(`${me}이(가) 대화에 합류했어요`, pair);
        }
        return this.emit();
      }
      if (opt.place) {
        p.hub.place = { id: opt.place, opt: opt.id, t0: from };
        const meet = this.meetCheck(role, opt, from, from + hours);
        p.hub.res = { label, lines: [...sceneLines, ...(meet || [])], place: opt.place };
        p.hub.busy = false;
        return this.emit();
      }
      if (cookId) await this.cookAt(role, cookId, [role]);
      const choice = { ...opt, narr: null, label, results: structuredClone(opt.results || { success: { lines: [] } }) };
      if (opt.cost) for (const k of Object.keys(choice.results)) choice.results[k] = { ...choice.results[k], gold: (choice.results[k].gold || 0) - opt.cost };
      const r = await this.resolveChoice(role, choice, {});
      if (opt.sleep != null) { this.hubAdvance(role, { next: opt.sleep }); await this.wakeUp(role); }
      else this.hubAdvance(role, { h: hours });
      const meet = this.meetCheck(role, opt, from, from + hours);
      if (opt.once || node.extra?.some((x) => x.id === opt.id)) p.hub.done[opt.id] = true;
      let ask = this.askFor(role, opt);
      // 예고 없는 돌발 (22차): 일을 마친 뒤 갑자기 끼어든다. 고르기 전에는 넘어갈 수 없다
      let sv = null;
      if (!ask && p.hub) { sv = this.surpriseFor(role, node); if (sv) ask = sv.ask; }
      p.hub.res = { label, lines: [...sceneLines, ...r.lines, ...(meet ? ['---', ...meet] : []), ...(sv ? ['---', `⚡ 돌발 · ${sv.label}`, ...sv.lines] : [])], roll: r.roll, fx: r.fx, ask, surprise: Boolean(sv) };
      p.hub.busy = false;
      this.hubCheck(role);
      // 고를 거리가 남았으면 그걸 고른 뒤에 차례가 끝난다
      if (p.hub && !p.hub.res?.ask) this.hubTurnEnd(role);
      this.hubTryGo();
      this.emit();
    },

    // 예고 없는 돌발: 일상 활동을 마칠 때 확률로 끼어든다. 하루에 한 번, 같은 돌발은 다시 안 나온다.
    // ch.daily.surprises = [{ id, label, hubs?, if?, hours?: [from, to], lines, ask: { q, opts } }]
    surpriseFor(role, node) {
      const p = this.s.players[role];
      const list = this.ch.daily?.surprises || [];
      if (!list.length || node?.noSurprise) return null;
      const v = p.vars;
      if (v.svDay === p.clock.day) return null;
      v.svActs = (v.svActDay === p.clock.day ? v.svActs || 0 : 0) + 1;
      v.svActDay = p.clock.day;
      const ctx = this.ctx(role);
      const seen = (v.svSeen ||= {});
      const h = p.clock.hour;
      const pool = list.filter((x) => !seen[x.id] && (!x.hubs || x.hubs.includes(p.at)) && meets(x.if, ctx)
        && (!x.hours || (h >= x.hours[0] && h < x.hours[1])));
      if (!pool.length) return null;
      // 그날 두 번째 활동부터 확률이 오른다 (첫 활동 50%, 다음 70%, 그다음 90%)
      const chance = node.surprise ?? [0.5, 0.7, 0.9][Math.min(2, v.svActs - 1)];
      if (Math.random() > chance) return null;
      const x = pool[Math.floor(Math.random() * pool.length)];
      seen[x.id] = true;
      v.svDay = p.clock.day;
      const lines = (x.lines || []).map((t) => fillText(t, this.s, role));
      this.journal(role, { k: 'sys', t: `⚡ 돌발 · ${fillText(x.label, this.s, role)}` });
      this.journalLines(role, lines);
      const ask = this.askView(role, x.id, 0, [], x.ask);
      return ask ? { label: fillText(x.label, this.s, role), lines, ask } : null;
    },

    // 일상 속 고를 거리: 결과를 본 뒤 한 번 더 고른다 (모든 일상에 있는 건 아니다)
    // opt.ask = { q, chance?, if?, opts: [{ id, label, if?, stat?, dc?, results | lines + fx }] }
    askFor(role, opt) {
      // opt.asks: 여러 장면 중 하나 (아직 안 본 것부터). 예전 opt.ask 하나도 된다
      const pool = opt.asks || (opt.ask ? [opt.ask] : []);
      const ctx = this.ctx(role);
      const p = this.s.players[role];
      const ok = pool.map((a, i) => [a, i]).filter(([a]) => meets(a.if, ctx));
      if (!ok.length) return null;
      const seen = ((p.vars.askSeen ||= {})[opt.id] ||= []);
      let fresh = ok.filter(([, i]) => !seen.includes(i));
      if (!fresh.length) { seen.length = 0; fresh = ok; }
      const [a, idx] = fresh[Math.floor(Math.random() * fresh.length)];
      if (Math.random() > (a.chance ?? 1)) return null;
      seen.push(idx);
      return this.askView(role, opt.id, idx, [], a);
    },

    askView(role, optId, idx, path, a) {
      const ctx = this.ctx(role);
      const opts = a.opts.filter((o) => meets(o.if, ctx)).map((o) => ({ id: o.id, label: fillText(o.label, this.s, role), hint: o.stat ? `${o.stat}` : null }));
      return opts.length ? { opt: optId, idx, path, q: fillText(a.q, this.s, role), opts } : null;
    },

    askOf(opt, ask) {
      let a = (opt?.asks || (opt?.ask ? [opt.ask] : []))[ask.idx ?? 0];
      for (const id of ask.path || []) { const c = a?.opts.find((o) => o.id === id); a = c?.next || c?.nextOk || c?.nextFail; }
      return a;
    },

    async onDailyAsk(role, pickId) {
      const p = this.s.players[role];
      const ask = p.hub?.res?.ask;
      if (!ask || p.hub.busy) return;
      const opt = (this.ch.daily?.options || []).find((o) => o.id === ask.opt) || (this.hubNodeOf(role)?.extra || []).find((o) => o.id === ask.opt)
        || (this.ch.daily?.surprises || []).find((o) => o.id === ask.opt);
      const a = this.askOf(opt, ask);
      const c = a?.opts.find((o) => o.id === pickId);
      if (!c) {
        // 저장해 둔 사이에 내용이 바뀌어 사라진 일이면 고르기를 건너뛴다 (화면이 멈추지 않게)
        if (!a?.opts.some((o) => ask.opts?.some((x) => x.id === o.id))) {
          p.hub.res.ask = null;
          this.hubCheck(role);
          if (p.hub) this.hubTurnEnd(role);
          this.hubTryGo();
          this.emit();
        }
        return;
      }
      p.hub.busy = true;
      this.emit();
      this.journal(role, { k: 'choice', t: c.label ? fillText(c.label, this.s, role) : '' });
      let lines;
      let roll = null;
      let fx = null;
      if (c.stat || c.results) {
        const r = await this.resolveChoice(role, { id: `${opt.id}_${c.id}`, label: c.label, stat: c.stat, dc: c.dc, results: structuredClone(c.results || { success: { lines: c.lines || [], ...(c.fx || {}) } }) }, {});
        lines = r.lines; roll = r.roll; fx = r.fx;
      } else {
        lines = (c.lines || []).map((t) => fillText(t, this.s, role));
        this.journalLines(role, lines);
        if (c.fx) this.applyEffects(role, c.fx);
        fx = c.fx ? { hp: c.fx.hp || 0, mp: c.fx.mp || 0, gold: c.fx.gold || 0, food: c.fx.food || 0, item: c.fx.item || null } : null;
      }
      if (c.hours) this.hubAdvance(role, { h: c.hours });
      const picked = fillText(c.label, this.s, role);
      const good = !roll || roll.outcome === 'success' || roll.outcome === 'crit';
      // 이어지는 고를 거리: next(늘), nextOk(성공했을 때), nextFail(실패했을 때)
      const nx = c.next || (good ? c.nextOk : c.nextFail);
      const trail = [...(p.hub.res.trail || []), { picked, lines, roll, fx }];
      const nextAsk = nx ? this.askView(role, ask.opt, ask.idx, [...(ask.path || []), c.id], nx) : null;
      p.hub.res = { ...p.hub.res, ask: nextAsk, picked, after: { lines, roll, fx }, trail };
      p.hub.busy = false;
      if (nextAsk) { this.emit(); return; }
      this.hubCheck(role);
      if (p.hub) this.hubTurnEnd(role);
      this.hubTryGo();
      this.emit();
    },

    // 같은 날 같은 곳, 시간이 겹치면 우연히 마주친다
    meetCheck(role, opt, from, to) {
      const visits = (this.s.visits ||= []);
      visits.push({ role, place: opt.id, from, to });
      if (visits.length > 40) visits.splice(0, visits.length - 40);
      if (!opt.meet) return null;
      const o = other(role);
      const p = this.s.players[role];
      const q = this.s.players[o];
      if (q.dead || q.stage !== 'hub' || q.at !== p.at) return null;
      const v = visits.find((x) => x.role === o && x.place === opt.id && !x.met && x.from < to && from < x.to);
      if (!v) return null;
      v.met = true;
      const mine = opt.meet.map((t) => fillText(t, this.s, role));
      const theirs = opt.meet.map((t) => fillText(t, this.s, o));
      this.journalLines(role, mine);
      this.journal(o, { k: 'sys', t: `그 시각, 같은 곳에서 ${p.char.name}과(와) 마주쳤다.` });
      this.journalLines(o, theirs);
      if (q.hub) q.hub.meetNote = { label: fillText(opt.label, this.s, o), lines: theirs };
      this.toast(`${p.char.name}과(와) 우연히 마주쳤다. 대사칸의 ‘대사’가 서로에게 들린다`, o);
      this.roomOpen('meet', [role, o], fillText(opt.label, this.s, role).replace(/에 간다$|을 걷는다$|를 본다$/, ''));
      p.vars.met = (p.vars.met || 0) + 1;
      q.vars.met = (q.vars.met || 0) + 1;
      return mine;
    },

    // 장소(대장간·백화점·경매장)에서 나온다: 머문 시간만큼 시계가 흐른다
    onLeave(role) {
      const p = this.s.players[role];
      if (!this.hubNodeOf(role) || !p.hub.place) return;
      // 경매가 진행 중이면 자리를 뜰 수 없다 (낙찰이 나야 나간다)
      if (this.s.auctionLive?.roles?.includes(role) && this.s.auctionLive.state === 'run') return;
      const opt = (this.ch.daily?.options || []).find((o) => o.id === p.hub.place.opt);
      this.hubAdvance(role, { h: opt?.hours ?? 2 });
      this.roomEnd(role);
      p.hub.place = null;
      p.hub.res = null;
      this.hubCheck(role);
      if (p.hub) this.hubTurnEnd(role);
      this.emit();
    },

    // 일상에서 만난 NPC와 헤어져 일상으로 돌아온다
    hubTalkEnd(role) {
      const p = this.s.players[role];
      const back = p.hub?.back;
      if (!back) return;
      const node = this.node(p.at);
      p.at = back;
      p.stage = 'hub';
      p.hub.back = null;
      p.weather = this.node(back)?.weather || weatherOf(p.clock.day);
      p.hub.res = { label: p.hub.talkLabel || node?.title || '만남', lines: [`${node?.title || ''}. 인사하고 돌아섰다.`, ...(p.hub.talkMeet ? ['---', ...p.hub.talkMeet] : [])] };
      p.hub.talkLabel = null;
      p.hub.talkMeet = null;
      this.hubCheck(role);
      if (p.hub) this.hubTurnEnd(role);
      this.hubTryGo();
      this.emit();
    },

    onCloseRes(role) {
      const p = this.s.players[role];
      if (!p.hub || p.hub.res?.ask) return;
      p.hub.res = null;
      p.hub.meetNote = null;
      this.emit();
    },

    // ---------- 초대 · 대련 ----------
    onInvite(role, kind, extra) {
      const p = this.s.players[role];
      const o = other(role);
      const q = this.s.players[o];
      if (this.s.invite || q.dead || q.stage !== 'hub' || q.at !== p.at || q.hub?.forced || q.hub?.place || q.hub?.busy || q.clock.day !== p.clock.day) return;
      if (p.hub.forced || p.hub.place || p.hub.busy || this.hubWaiting(role)) return;
      p.hub.ready = false;
      this.roomEnd(role);
      this.s.invite = { from: role, kind, ans: null, picks: {}, id: `${Date.now()}`, gate: extra?.gate || null, special: extra?.special || null, optId: extra?.optId || null };
      const sent = { spar: `${q.char.name}에게 대련을 신청했다.`, home: `${q.char.name}에게 집으로 오라고 문자를 보냈다.`, visit: `${q.char.name}의 집 앞에 섰다. 초인종을 누른다.`, gate: `${q.char.name}에게 함께 게이트에 가자고 연락했다.` }[kind];
      const got = { spar: `${p.char.name}의 대련 신청이 왔다 (일상 메뉴)`, home: `${p.char.name}에게서 초대가 왔다 (일상 메뉴)`, visit: `딩동. ${p.char.name}이(가) 집 앞에 왔다 (일상 메뉴)`, gate: `${p.char.name}: 고등급 게이트에 같이 가자 (일상 메뉴)` }[kind];
      this.journal(role, { k: 'choice', t: sent });
      this.toast(got, o);
      this.emit();
    },

    onInviteCancel(role) {
      const inv = this.s.invite;
      if (!inv || inv.from !== role || inv.ans != null) return;
      this.s.invite = null;
      this.emit();
    },

    async onInviteAnswer(role, yes) {
      const inv = this.s.invite;
      const p = this.s.players[role];
      if (!inv || inv.from === role || inv.ans != null || !this.hubNodeOf(role)) return;
      const host = inv.from;
      const h = this.s.players[host];
      if (!yes) {
        this.s.invite = null;
        const what = { spar: '대련 신청', home: '초대', visit: '방문', gate: '게이트 동행 요청' }[inv.kind];
        this.journal(role, { k: 'choice', t: inv.kind === 'visit' ? '초인종이 울렸지만 문을 열지 않았다.' : `${h.char.name}의 ${what}을(를) 거절했다.` });
        let lines;
        if (inv.kind === 'spar') lines = [`${p.char.name}은(는) 오늘 대련을 받지 않았다.`];
        else if (inv.kind === 'visit') lines = (this.ch.daily?.doorShut || ['문은 열리지 않는다.']).map((t) => fillText(t, this.s, host));
        else if (inv.kind === 'gate') lines = [`${p.char.name}은(는) 이번에는 함께 가지 않는다고 했다. 혼자 가거나, 다음을 기약한다.`];
        else lines = (this.ch.daily?.declined || []).map((t) => fillText(t, this.s, host));
        this.journalLines(host, lines);
        if (h.hub) h.hub.res = { label: what, lines };
        if (inv.kind === 'visit') { this.hubAdvance(host, { h: 1 }); this.hubTurnEnd(host); } else this.hubSync();
        this.toast(inv.kind === 'visit' ? '문이 열리지 않았다' : `${p.char.name}이(가) 거절했다`, host);
        return this.emit();
      }
      inv.ans = true;
      p.hub.ready = false;
      h.hub.ready = false;
      // 받으면 두 사람의 시계를 늦은 쪽에 맞춘다
      const mx = Math.max(absH(p.clock), absH(h.clock));
      for (const r of [role, host]) {
        const d = mx - absH(this.s.players[r].clock);
        if (d > 0) this.advanceClock(r, { h: d });
      }
      if (inv.kind === 'gate') {
        this.s.invite = null;
        return this.gateRunStart(host, [host, role], inv.gate);
      }
      if (inv.kind === 'spar') {
        this.s.invite = null;
        for (const r of [role, host]) this.journal(r, { k: 'choice', t: `${h.char.name}의 대련 신청. 두 사람이 관리국 훈련장에 마주 섰다.` });
        this.s.duelReturn = { host: '@hub', guest: '@hub' };
        const spar = this.ch.bosses?.spar || { pvp: true, name: '대련' };
        return this.startBattle(p.at, spar);
      }
      inv.stage = 'pick';
      // 한 번뿐인 그날의 방문(이야기 일상 extra)은 문이 열리면 다 한 것으로 친다
      const hn = this.hubNodeOf(host);
      if (inv.optId && hn?.extra?.some((x) => x.id === inv.optId)) (h.hub.done ||= {})[inv.optId] = true;
      // 집 찾아가기: 문을 연 사람이 집주인
      inv.homeOf = inv.kind === 'visit' ? role : host;
      if (inv.kind === 'visit') {
        for (const r of [role, host]) this.journal(r, { k: 'choice', t: r === role ? `문을 열었다. ${h.char.name}이(가) 서 있다.` : `문이 열렸다. ${p.char.name}의 집에 들어갔다.` });
        this.toast(`${p.char.name}이(가) 문을 열어 줬다. 함께 할 일을 고르세요`, host);
      } else {
        for (const r of [role, host]) this.journal(r, { k: 'choice', t: r === host ? `${p.char.name}이(가) 초대에 응했다. 초인종이 울린다.` : `${h.char.name}의 집에 갔다.` });
        this.toast(`${p.char.name}이(가) 초대에 응했다. 함께 할 일을 고르세요`, host);
      }
      this.roomOpen('home', [host, role], `${this.s.players[inv.homeOf].char.name}의 집`);
      this.emit();
    },

    async onTogether(role, id) {
      const inv = this.s.invite;
      if (!inv?.ans || inv.stage !== 'pick' || !(this.ch.daily?.together || []).some((t) => t.id === id)) return;
      if (role !== inv.from && role !== other(inv.from)) return;
      inv.picks[role] = id;
      const host = inv.homeOf || inv.from;
      const guest = other(host);
      if (!inv.picks[host] || !inv.picks[guest]) return this.emit();
      inv.stage = 'busy';
      this.emit();
      const differ = inv.picks[host] !== inv.picks[guest];
      const t = this.ch.daily.together.find((x) => x.id === inv.picks[host]);
      let tc = t.cook;
      if (Array.isArray(tc)) tc = tc[(this.s.players[host].clock.day + (this.s.players[host].vars.cookN = (this.s.players[host].vars.cookN || 0) + 1)) % tc.length];
      const variant = [...(tc && this.ch.recipes?.[tc]?.scene ? this.ch.recipes[tc].scene : []), ...(t.variants ? pick(t.variants) : t.lines || [])];
      if (tc) await this.cookAt(host, tc, [host, guest]);
      // 보드게임: 두 사람이 행운 판정을 굴려 높은 쪽이 이긴다
      let winner = null;
      const rolls = {};
      if (t.stat) {
        for (const r of [host, guest]) {
          const q = this.s.players[r];
          const die = await this.roll(20);
          rolls[r] = die + checkBonus(statVal(q.char, t.stat)) + (eqFx(q, this.ch).check || 0);
        }
        winner = rolls[guest] > rolls[host] ? guest : host;
      }
      for (const r of [host, guest]) {
        const q = this.s.players[r];
        const lines = [];
        if (differ) lines.push(`의견이 갈렸다. 집주인 ${this.s.players[host].char.name}의 뜻대로, 「${t.label}」.`);
        lines.push(...variant.map((x) => fillText(x, this.s, r)));
        if (t.stat) {
          lines.push(`행운 판정: ${this.s.players[host].char.name} ${rolls[host]} · ${this.s.players[guest].char.name} ${rolls[guest]}`);
          lines.push(...(winner === r ? t.win : t.lose).map((x) => fillText(x, this.s, r)));
        }
        this.journal(r, { k: 'scene', t: t.label, place: `${clockLabel(q.clock).date} ${clockLabel(q.clock).time}` });
        this.journalLines(r, lines);
        this.applyEffects(r, t.fx || {});
        q.hub.res = { label: t.label, lines, together: true };
      }
      for (const r of [host, guest]) this.hubAdvance(r, { h: t.hours ?? 2 });
      this.s.invite = null;
      for (const r of [host, guest]) this.hubCheck(r);
      this.hubTurnEnd([host, guest].filter((r) => this.s.players[r].hub));
      this.hubTryGo();
      this.emit();
    },

    // 집에서 함께 할 일을 고르지 않고 이야기만 나누다 헤어진다 ('이만 일어난다'). 누가 눌러도 바로 끝난다
    onTogetherLeave(role) {
      const inv = this.s.invite;
      if (!inv?.ans || inv.stage !== 'pick') return;
      const host = inv.homeOf || inv.from;
      const guest = other(host);
      if (role !== host && role !== guest) return;
      const hn = this.s.players[host].char.name;
      const gn = this.s.players[guest].char.name;
      const talked = (this.s.room?.lines || []).length;
      const hours = talked >= 8 ? 2 : 1;
      for (const r of [host, guest]) {
        const q = this.s.players[r];
        const lines = [
          role === guest ? `${gn}이(가) 이만 일어난다고 했다.` : `${hn}이(가) 오늘은 이만하자고 했다.`,
          r === host ? `현관문이 닫힌다. 집이 다시 조용해진다.` : `${hn}의 집을 나섰다. 계단을 내려가는 발소리가 길게 울린다.`,
          `(${hours}시간쯤 이야기를 나누었다.)`,
        ];
        this.journal(r, { k: 'scene', t: '이만 일어난다', place: `${clockLabel(q.clock).date} ${clockLabel(q.clock).time}` });
        this.journalLines(r, lines);
        q.hub.res = { label: '이만 일어난다', lines, together: true };
      }
      this.s.invite = null;
      this.roomEnd(role);
      for (const r of [host, guest]) this.hubAdvance(r, { h: hours });
      for (const r of [host, guest]) this.hubCheck(r);
      this.hubTurnEnd([host, guest].filter((r) => this.s.players[r].hub));
      this.hubTryGo();
      this.emit();
    },

    // ---------- 함께 있는 자리의 대화 (우연한 만남, 집) ----------
    // 대사칸의 '말하기'가 서로에게 들린다. 둘 중 누가 다른 일을 하거나 '헤어진다'를 누르면 끝.
    roomOpen(kind, roles, label) {
      this.s.room = { kind, roles, label, lines: [], id: `${Date.now()}` };
    },

    roomEnd(role) {
      const rm = this.s.room;
      if (!rm || (role && !rm.roles.includes(role))) return;
      this.s.room = null;
      for (const r of rm.roles) {
        if (this.s.players[r].dead) continue;
        this.journal(r, { k: 'sys', t: rm.kind === 'home' ? '각자의 일상으로 돌아갔다.' : '헤어졌다.' });
      }
    },

    onRoomEnd(role) {
      this.roomEnd(role);
      const p = this.s.players[role];
      if (p.hub) p.hub.meetNote = null;
      const q = this.s.players[other(role)];
      if (q.hub) q.hub.meetNote = null;
      this.emit();
    },

    // 대사칸 '말하기'를 자리의 대화로 (onSpeak에서 부른다). 처리했으면 true
    roomSay(role, t) {
      const rm = this.s.room;
      if (!rm || !rm.roles.includes(role)) return false;
      const p = this.s.players[role];
      if (p.stage !== 'hub') return false;
      const lid = this.lineId();
      rm.lines.push({ role, who: p.char.name, t, lid });
      if (rm.lines.length > 200) rm.lines.shift();
      this.journal(role, { k: 'say', who: p.char.name, t, lid });
      const o = other(role);
      if (!this.s.players[o].dead) {
        this.journal(o, { k: 'heard', who: p.char.name, t, lid });
      }
      return true;
    },

    // ---------- 실시간 경매 ----------
    // 경매사가 값을 부르고, 경쟁자(길드 대리인 등)가 번호판을 든다. 플레이어도 언제든 한 단계씩 올린다.
    // 마지막 호가에서 아무도 안 올리면 '하나, 둘, 셋' 뒤 낙찰.
    async onAuctionStart(role) {
      const p = this.s.players[role];
      const day = p.clock.day;
      const lot = auctionLot(this.ch, day);
      if (p.hub?.place?.id !== 'auction' || !lot || !auctionOpenDay(this.ch, day) || p.auctions?.[day]) return;
      const live = this.s.auctionLive;
      if (live && live.state === 'run') {
        // 같은 날 같은 경매에 함께 앉는다
        if (live.day === day && !live.roles.includes(role)) { live.roles.push(role); this.auctionLog(`${p.char.name}이(가) 객석에 앉아 번호판을 받는다.`); }
        return this.emit();
      }
      const rivals = (this.ch.auction?.rivals || [{ name: '길드 대리인' }]).map((r, i) => ({
        name: r.name, max: Math.round(lot.base * (1.15 + seeded(day, 50 + i) * (r.deep ? 1.6 : 0.9))), eager: r.eager ?? 0.5,
      }));
      const step = Math.max(1, Math.round(lot.base * 0.04));
      this.s.auctionLive = {
        id: `${Date.now()}`, day, lot: lot.item, base: lot.base, price: lot.base, step, leader: null, leaderName: '', log: [],
        roles: [role], rivals, left: 9, state: 'run', sold: null, call: 0, lore: lot.lore,
      };
      const q = this.s.players[other(role)];
      if (!q.dead && q.hub?.place?.id === 'auction' && q.clock.day === day && !q.auctions?.[day]) this.s.auctionLive.roles.push(other(role));
      this.auctionLog(`경매사: 「${this.itemName(lot.item)}」. 시작가 ${fmtG(lot.base)} G에서 시작합니다. 호가 단위 ${fmtG(step)} G.`);
      this.emit();
      await this.auctionLuck();
      this.auctionLoop(this.s.auctionLive.id);
    },

    auctionLog(t, who = 'sys') {
      const a = this.s.auctionLive;
      if (!a) return;
      a.log.push({ t, who, n: a.log.length });
      if (a.log.length > 60) a.log.shift();
    },

    // 행운: 객석에 앉은 사람들의 운이 경쟁자의 주머니를 바꾼다
    async auctionLuck() {
      const a = this.s.auctionLive;
      for (const r of a.roles) {
        const q = this.s.players[r];
        const die = await this.roll(20);
        const total = die + checkBonus(statVal(q.char, 'luck')) + (eqFx(q, this.ch).check || 0);
        if (die === 20) { const rv = a.rivals.reduce((m, x) => (x.max > m.max ? x : m)); rv.max = Math.round(a.base * 1.05); this.auctionLog(`(${q.char.name} 행운 대성공) ${rv.name}이(가) 전화를 받더니 얼굴이 하얘진다. 오래 버티지는 못할 것 같다.`); }
        else if (die === 1) { a.rivals.push({ name: '뒷줄의 해외 바이어', max: Math.round(a.base * 2.4), eager: 0.6 }); this.auctionLog(`(${q.char.name} 행운 대실패) 뒷줄에서 처음 보는 해외 바이어가 번호판을 고쳐 쥔다. 손을 내릴 생각이 없어 보인다.`); }
        else if (total >= 22) { for (const rv of a.rivals) rv.max = Math.round(rv.max * 0.9); this.auctionLog(`(${q.char.name} 행운 ${total}) 객석이 오늘따라 조용하다. 다들 주머니 사정을 재는 눈치다.`); }
      }
      this.emit();
    },

    auctionLoop(id) {
      setTimeout(() => {
        this.queue = this.queue.then(() => this.auctionTick(id)).catch((err) => console.error(err));
      }, this.ch.auction?.tickMs ?? 1100);
    },

    auctionTick(id) {
      const a = this.s.auctionLive;
      if (!a || a.id !== id || a.state !== 'run') return;
      // 경쟁자가 올릴까: 아직 주머니에 여유가 있고, 지금 최고가가 자기가 아니면
      const next = a.price + a.step;
      const can = a.rivals.filter((r) => r.max >= next && a.leader !== r.name);
      const room = can.length ? Math.min(1, (can[0].max - a.price) / (a.base * 0.6)) : 0;
      if (can.length && Math.random() < 0.35 + room * 0.45) {
        const r = can[Math.floor(Math.random() * can.length)];
        const jump = Math.random() < 0.2 ? 2 : 1;
        a.price = Math.min(r.max, a.price + a.step * jump);
        a.leader = r.name;
        a.leaderName = r.name;
        a.left = 7;
        a.call = 0;
        this.auctionLog(`${r.name}: ${fmtG(a.price)} G!`, 'rival');
      } else {
        a.left -= 1;
        if (a.left === 4 && a.call === 0) { a.call = 1; this.auctionLog(`경매사: ${fmtG(a.price)} G, 하나…`); }
        else if (a.left === 2 && a.call === 1) { a.call = 2; this.auctionLog(`경매사: ${fmtG(a.price)} G, 둘…`); }
        else if (a.left <= 0) return this.auctionHammer();
      }
      this.emit();
      this.auctionLoop(id);
    },

    onAuctionBid(role, n) {
      const a = this.s.auctionLive;
      const p = this.s.players[role];
      if (!a || a.state !== 'run' || !a.roles.includes(role) || a.leader === role) return;
      const k = [1, 2, 5].includes(n) ? n : 1;
      const price = (a.leader ? a.price : a.price - a.step) + a.step * k;
      if ((p.gold || 0) < price) return;
      a.price = price;
      a.leader = role;
      a.leaderName = p.char.name;
      a.left = 7;
      a.call = 0;
      this.auctionLog(`${p.char.name} (77번): ${fmtG(price)} G!`, role);
      this.emit();
    },

    auctionHammer() {
      const a = this.s.auctionLive;
      a.state = 'sold';
      const name = this.itemName(a.lot);
      if (!a.leader) {
        this.auctionLog('경매사: 아무도 손을 들지 않는군요. 유찰입니다.');
        a.sold = { to: null };
      } else if (ROLES.includes(a.leader)) {
        const p = this.s.players[a.leader];
        p.gold -= a.price;
        p.items[a.lot] = (p.items[a.lot] || 0) + 1;
        this.auctionLog(`경매사: 셋! 탕. ${fmtG(a.price)} G, 77번 ${p.char.name} 님 낙찰입니다.`);
        this.journal(a.leader, { k: 'sys', t: `경매에서 「${name}」을(를) ${fmtG(a.price)} G에 낙찰받았다. (남은 돈 ${fmtG(p.gold)} G)` });
        this.toast(`낙찰: ${name} (${fmtG(a.price)} G)`, a.leader);
        a.sold = { to: a.leader, price: a.price };
      } else {
        this.auctionLog(`경매사: 셋! 탕. ${fmtG(a.price)} G, ${a.leader} 낙찰입니다.`);
        a.sold = { to: a.leader, price: a.price };
      }
      for (const r of a.roles) {
        const q = this.s.players[r];
        (q.auctions ||= {})[a.day] = { item: a.lot, won: a.leader === r, price: a.leader === r ? a.price : 0 };
        this.journalLines(r, a.log.filter((x) => x.who !== 'sys' || /낙찰|유찰/.test(x.t)).slice(-6).map((x) => x.t));
      }
      this.emit();
    },

    // ---------- 고등급 게이트 (헌터 일 이벤트) ----------
    // mode: 'solo' 혼자 간다 (판정으로 끝) · 'call' 상대에게 같이 가자고 한다 (받으면 진짜 전투)
    async onGateEvent(role, mode) {
      const p = this.s.players[role];
      const node = this.hubNodeOf(role);
      const ev = node?.map || node?.noGates ? null : gateEventOf(this.ch, p.clock.day, this.s.gatesClosed);
      if (!node || !ev || p.dead || p.hub.forced || p.hub.place || p.hub.busy || this.busyInvite(role) || this.hubWaiting(role)) return;
      if (!canFloor(p.char.grade, ev.minGrade || 'B') || p.gateDone?.[p.clock.day] || this.s.gatesClosed?.[ev.id] || !isOpen(ev, p.clock.hour)) return;
      if (mode === 'call') return this.onInvite(role, 'gate', { gate: ev.id });
      this.roomEnd(role);
      (p.gateDone ||= {})[p.clock.day] = true;
      (this.s.gatesClosed ||= {})[ev.id] = p.clock.day;
      p.hub.busy = true;
      p.hub.res = { pending: true, label: ev.label };
      this.emit();
      const ck = clockLabel(p.clock);
      this.journal(role, { k: 'scene', t: ev.label, place: `${ck.date} ${ck.time}` });
      const sceneLines = (ev.scene || []).map((t) => fillText(t, this.s, role));
      this.journalLines(role, sceneLines);
      const r = await this.resolveChoice(role, { id: ev.id, label: ev.label, stat: ev.stat, dc: ev.dc, results: structuredClone(ev.solo) }, {});
      this.hubAdvance(role, { h: ev.hours ?? 3 });
      p.hub.res = { label: ev.label, lines: [...sceneLines, ...r.lines], roll: r.roll, fx: r.fx };
      p.hub.busy = false;
      this.hubCheck(role);
      if (p.hub) this.hubTurnEnd(role);
      this.hubTryGo();
      this.emit();
    },

    gateRunStart(leader, roles, evId) {
      const ev = (this.ch.gateEvents?.list || []).find((x) => x.id === evId);
      const boss = ev && this.ch.bosses?.[ev.boss];
      if (!ev || !boss) return this.emit();
      for (const r of roles) {
        const q = this.s.players[r];
        (q.gateDone ||= {})[q.clock.day] = true;
        const ck = clockLabel(q.clock);
        this.journal(r, { k: 'scene', t: ev.label, place: `${ck.date} ${ck.time}` });
        this.journalLines(r, [...(ev.scene || []), ...(ev.together || [])].map((t) => fillText(t, this.s, r)));
      }
      (this.s.gatesClosed ||= {})[ev.id] = this.s.players[leader].clock.day;
      this.s.gateRun = { id: ev.id, roles };
      return this.startBattle(this.s.players[leader].at, { ...boss, nonLethal: true });
    },

    gateRunEnd(result) {
      const run = this.s.gateRun;
      const ev = (this.ch.gateEvents?.list || []).find((x) => x.id === run.id);
      const b = this.s.battle;
      this.s.gateRun = null;
      this.s.battleLast = b;
      this.s.battle = null;
      for (const r of this.alive()) {
        const p = this.s.players[r];
        p.hp = Math.max(p.hp, 1);
        p.stage = 'hub';
        const fx = result === 'win' ? ev.win : ev.lose;
        const lines = (fx?.lines || []).map((t) => fillText(t, this.s, r));
        this.journalLines(r, lines);
        this.applyEffects(r, { ...fx, lines: undefined });
        if (result === 'win' && ev.title) this.grantTitle(r, ev.title);
        p.hub = { ...(p.hub || {}), ready: false, busy: false, place: null, res: { label: ev.label, lines, fx: { gold: fx?.gold || 0, hp: 0 } } };
        this.hubAdvance(r, { h: ev.hours ?? 3 });
        this.hubCheck(r);
      }
      this.hubTurnEnd(this.alive().filter((r) => this.s.players[r].hub));
      this.hubTryGo();
      this.emit();
    },

    // ---------- 장소: 사기 ----------
    placeGoods(role) {
      const p = this.s.players[role];
      const at = p.hub?.place?.id;
      if (at === 'smith') return this.ch.smith?.goods || [];
      if (at === 'dept') {
        const q = this.s.players[other(role)];
        const withPartner = !q.dead && q.hub?.place?.id === 'dept';
        return (this.ch.dept?.floors || []).filter((f) => canFloor(p.char.grade, f.min) || (withPartner && canFloor(q.char.grade, f.min))).flatMap((f) => f.goods);
      }
      return [];
    },

    onPlaceBuy(role, id) {
      const p = this.s.players[role];
      if (!p.hub?.place) return;
      const g = this.placeGoods(role).find((x) => x.item === id);
      if (!g || (p.gold || 0) < g.price) return;
      p.gold -= g.price;
      p.items[id] = (p.items[id] || 0) + 1;
      const where = p.hub.place.id === 'smith' ? this.ch.smith.name : this.ch.dept.name;
      this.journal(role, { k: 'sys', t: `${where}에서 「${this.itemName(id)}」을(를) ${fmtG(g.price)} G에 샀다. (남은 돈 ${fmtG(p.gold)} G)` });
      this.toast(`구입: ${this.itemName(id)}`, role);
      this.emit();
    },

    // ---------- 대장간 의뢰 ----------
    yoonTrust(role) {
      return smithTrust(this.ch, this.s.players[role], this.s.players[other(role)]);
    },

    onYoonGift(role) {
      const p = this.s.players[role];
      if (p.hub?.place?.id !== 'smith' || this.yoonTrust(role)) return;
      const id = smithGiftOf(this.ch, p);
      if (!id) return;
      this.takeItem(p, id);
      p.vars.yoonOk = 1;
      const t = this.ch.smith.smiths.yoon.trust.gift;
      this.journal(role, { k: 'text', t });
      const nm = this.ch.smith.smiths.yoon.name;
      p.hub.res = { label: `명장 ${nm}`, lines: [t] };
      this.toast(`명장 ${nm}이(가) 의뢰를 받아 주기로 했다`, role);
      this.emit();
    },

    onOrder(role, smithId, idx) {
      const p = this.s.players[role];
      const sm = this.ch.smith?.smiths?.[smithId];
      const o = sm?.orders?.[idx];
      if (p.hub?.place?.id !== 'smith' || !o) return;
      if (sm.picky && !this.yoonTrust(role)) return;
      for (const [id, n] of Object.entries(o.needs || {})) if (haveItem(p, id) < n) return;
      const fee = orderFee(sm, o, (c) => meets(c, this.ctx(role)));
      if ((p.gold || 0) < fee) return;
      for (const [id, n] of Object.entries(o.needs || {})) for (let i = 0; i < n; i++) this.takeItem(p, id);
      p.gold -= fee;
      const ready = p.clock.day + o.days;
      (p.orders ||= []).push({ item: o.item, smith: smithId, ready, told: false });
      const name = this.itemName(o.item);
      const when = clockLabel({ day: ready, hour: 10 }).date;
      this.journal(role, { k: 'sys', t: `${sm.name}에게 「${name}」을(를) 맡겼다. 의뢰비 ${fmtG(fee)} G. ${when}부터 찾을 수 있다.` });
      p.hub.res = { label: `${sm.name}에게 의뢰`, lines: [sm.took || `${sm.name}이(가) 재료를 받아 작업대에 올린다.`, `「${name}」 · ${when}부터 수령`] };
      this.toast(`의뢰 완료: ${name} (${when})`, role);
      this.emit();
    },

    onPickup(role, idx) {
      const p = this.s.players[role];
      const o = p.orders?.[idx];
      if (p.hub?.place?.id !== 'smith' || !o || p.clock.day < o.ready) return;
      p.orders.splice(idx, 1);
      p.items[o.item] = (p.items[o.item] || 0) + 1;
      const name = this.itemName(o.item);
      this.journal(role, { k: 'sys', t: `대장간에서 「${name}」을(를) 찾았다.` });
      p.hub.res = { label: '의뢰한 장비', lines: [this.ch.smith.smiths[o.smith]?.handed || '천으로 싼 것을 내민다.', `「${name}」을(를) 받았다. (인벤토리)`] };
      this.toast(`장비 수령: ${name}`, role);
      this.emit();
    },

    // ---------- 경매 ----------
    async onBid(role, level) {
      const p = this.s.players[role];
      const day = p.clock.day;
      const lot = auctionLot(this.ch, day);
      const mult = BID_LEVELS[level];
      if (p.hub?.place?.id !== 'auction' || !lot || !mult || !auctionOpenDay(this.ch, day) || p.auctions?.[day] || p.hub.busy) return;
      const bid = Math.round(lot.base * mult);
      if ((p.gold || 0) < bid) return;
      p.hub.busy = true;
      this.emit();
      const name = this.itemName(lot.item);
      const lines = [lot.lore, `경매사가 망치를 든다. 「${name}」. 시작가 ${fmtG(lot.base)} G.`];
      let rival = lot.base * (1.05 + (await this.roll(20)) / 16);
      // 행운: 경쟁자가 일찍 손을 내릴 수도 있다
      const die = await this.roll(20);
      const total = die + checkBonus(statVal(p.char, 'luck')) + (eqFx(p, this.ch).check || 0);
      const dc = 22;
      let luckLine;
      if (die === 20) { rival *= 0.7; luckLine = '경쟁하던 길드 대리인이 전화를 받더니 얼굴이 하얘져 뛰어나간다. 번호판이 객석에 떨어져 있다.'; }
      else if (die === 1) { rival *= 1.15; luckLine = '뒷줄에서 낯선 해외 바이어가 번호판을 든다. 오늘 처음 보는 얼굴이다. 손을 내릴 생각이 없어 보인다.'; }
      else if (total >= dc) { rival *= 0.85; luckLine = '경쟁자 하나가 망설인다. 손이 반쯤 올라갔다가 내려간다.'; }
      else luckLine = '경쟁 길드 대리인들이 번호판을 들었다 놨다 한다. 아무도 쉽게 물러서지 않는다.';
      rival = Math.round(rival);
      lines.push(`(행운 판정 ${total} / ${dc}${die === 20 ? ' · 대성공' : die === 1 ? ' · 대실패' : ''})`, luckLine);
      lines.push(`번호판을 든다. 최대 ${fmtG(bid)} G까지.`);
      let won = false;
      let price = 0;
      if (bid >= rival) {
        won = true;
        price = Math.min(bid, Math.max(lot.base, Math.round(rival * 1.02)));
        p.gold -= price;
        p.items[lot.item] = (p.items[lot.item] || 0) + 1;
        lines.push(`호가가 오른다. ${fmtG(Math.round(rival * 0.9))}… ${fmtG(rival)}… 마지막 경쟁자가 번호판을 내린다.`, `망치가 떨어진다. 77번 낙찰. ${fmtG(price)} G.`, `「${name}」을(를) 손에 넣었다. (인벤토리)`);
        this.toast(`낙찰: ${name} (${fmtG(price)} G)`, role);
      } else {
        lines.push(`호가가 ${fmtG(bid)} G를 넘는다. 번호판을 내린다.`, `「${name}」은(는) ${fmtG(rival)} G에 다른 사람에게 낙찰됐다.`);
      }
      (p.auctions ||= {})[day] = { item: lot.item, won, price };
      this.journalLines(role, lines);
      if (won) this.journal(role, { k: 'sys', t: `경매에서 「${name}」을(를) ${fmtG(price)} G에 낙찰받았다. (남은 돈 ${fmtG(p.gold)} G)` });
      p.hub.res = { label: '경매', lines, won };
      p.hub.busy = false;
      this.emit();
    },

    // ---------- 행운: 길 가다 뭐 줍기 (하루 한 번) ----------
    async onLuck(role) {
      const p = this.s.players[role];
      if (p.dead || this.s.phase || p.luckDay === p.clock.day) return;
      const lk = this.ch.luck;
      if (!lk) return;
      const node = this.node(p.at);
      const tower = this.harsh(role) || p.weather === 'tower' || /층/.test(node?.place || '');
      const table = tower ? lk.tower : lk.city;
      p.luckDay = p.clock.day;
      const die = await this.roll(20);
      const bonus = checkBonus(statVal(p.char, 'luck'));
      const eq = eqFx(p, this.ch).check || 0;
      const total = die + bonus + eq;
      const outcome = die === 20 ? 'crit' : die === 1 ? 'critFail' : total >= lk.dc ? 'success' : 'fail';
      const r = outcome === 'success' ? pick(table.success) : table[outcome];
      const lines = (r.lines || []).map((t) => fillText(t, this.s, role));
      this.journal(role, { k: 'roll', t: `행운 판정 (주변 살피기) ${total} / ${lk.dc} → ${{ crit: '대성공', success: '성공', fail: '실패', critFail: '대실패' }[outcome]}` });
      this.journalLines(role, lines);
      this.applyEffects(role, { ...r, lines: undefined });
      p.luckRes = { day: p.clock.day, lines, roll: { stat: 'luck', die, statVal: statVal(p.char, 'luck'), bonus: bonus + eq, total, dc: lk.dc, outcome }, fx: { hp: r.hp || 0, gold: r.gold || 0, food: r.food || 0 } };
      this.emit();
    },

    // ---------- 장비 ----------
    refreshMax(role) {
      const p = this.s.players[role];
      const d = derive(p.char);
      const fx = eqFx(p, this.ch);
      // 장비의 '최대 체력 +N'은 적힌 그대로 (바깥·전투 같은 눈금)
      const hp = d.maxHp + (fx.hp || 0);
      const mp = d.maxMp + (fx.mp || 0);
      const dh = hp - p.maxHp;
      const dm = mp - p.maxMp;
      p.maxHp = hp;
      p.maxMp = mp;
      p.hp = Math.max(1, Math.min(hp, p.hp + dh));
      p.mp = Math.max(0, Math.min(mp, p.mp + dm));
    },

    onEquip(role, id, idx, from, gift) {
      const p = this.s.players[role];
      const it = this.ch.items?.[id];
      if (p.dead || this.s.phase || !it?.equip || !this.usable(role, id)) return;
      p.equip ||= emptyEquip();
      const slot = it.equip.slot;
      this.takeRow(role, id, from, gift);
      if (this.pulled) putNote(p, id, this.pulled, 'on');
      let old = null;
      if (slot === 'weapon') { old = p.equip.weapon; p.equip.weapon = id; }
      else {
        const arr = p.equip[slot];
        let i = Number.isInteger(idx) && idx >= 0 && idx < arr.length ? idx : arr.findIndex((x) => !x);
        if (i < 0) i = 0;
        old = arr[i];
        arr[i] = id;
      }
      if (old) p.items[old] = (p.items[old] || 0) + 1;
      this.refreshMax(role);
      this.journal(role, { k: 'sys', t: `「${it.name}」을(를) 장착했다.${old ? ` (「${this.itemName(old)}」은(는) 인벤토리로)` : ''}` });
      this.emit();
    },

    onUnequip(role, slot, idx) {
      const p = this.s.players[role];
      if (p.dead || this.s.phase || !p.equip) return;
      let id = null;
      if (slot === 'weapon') { id = p.equip.weapon; p.equip.weapon = null; }
      else if (p.equip[slot]?.[idx]) { id = p.equip[slot][idx]; p.equip[slot][idx] = null; }
      if (!id) return;
      p.items[id] = (p.items[id] || 0) + 1;
      this.refreshMax(role);
      this.journal(role, { k: 'sys', t: `「${this.itemName(id)}」을(를) 벗었다.` });
      this.emit();
    },

    onDrop(role, id, from, gift) {
      const p = this.s.players[role];
      if (p.dead || this.s.phase) return;
      if (from === 'bag' && this.harsh(role)) return;
      if (!this.takeItem(p, id, from, gift === true)) return;
      this.journal(role, { k: 'sys', t: `「${this.itemName(id)}」 하나를 버렸다.` });
      this.toast(`버림: ${this.itemName(id)}`, role);
      this.emit();
    },

    onMainTitle(role, t) {
      const p = this.s.players[role];
      if (t && !p.titles.includes(t)) return;
      p.mainTitle = t || null;
      this.emit();
    },

    // ---------- 전리품: 고등급 게이트·탑을 클리어하면 가끔 ----------
    dropLoot(role, key) {
      const d = this.ch.drops?.[key];
      if (!d || Math.random() >= (d.chance ?? 1)) return;
      const total = d.pool.reduce((n, [, w]) => n + w, 0);
      let x = Math.random() * total;
      const id = (d.pool.find(([, w]) => (x -= w) < 0) || d.pool[0])[0];
      this.addItem(role, id, 1);
      const it = this.ch.items?.[id];
      const grade = it?.equip ? ` · ${this.ch.equipGrades?.[it.equip.grade] || ''} 장비` : '';
      this.journal(role, { k: 'sys', t: `전리품: 「${this.itemName(id)}」${grade}` });
      this.toast(`전리품: ${this.itemName(id)}`, role);
    },
  });
  return { ROLES };
}
