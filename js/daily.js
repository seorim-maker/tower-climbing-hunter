// 일상·장비·대장간·백화점·경매·행운 줍기. GameHost에 메서드로 붙는다 (installDaily).
//
// 일상(hub): 이야기가 쉬어 가는 장면. 각자 '일상' 메뉴에서 활동을 고르면 그 사람의 시계만 흐른다.
// - 둘 다 '이야기 진행'을 누르면 다음 이야기로. 정해진 시각(until)이 되면 긴급 호출로 강제로 넘어간다.
// - 같은 날 같은 곳에 시간이 겹치게 가면 우연히 마주친다.
// - 초대(집)·대련은 상대가 받아야 한다. 받으면 두 사람의 시계를 늦은 쪽에 맞춘다.
import { fmtG } from './ko.js';
import { GRADE_ORDER, statVal, checkBonus, derive } from './rules.js';

// 시계 {day, hour} 또는 장면의 시각 {day, h}를 시간 단위 하나로
export const absH = (ck) => (ck?.day ?? 1) * 24 + (ck?.hour ?? ck?.h ?? 0);
export const fromAbs = (h) => ({ day: Math.floor(h / 24), hour: h % 24 });
export const partOf = (hour) => (hour >= 6 && hour < 17 ? 'day' : hour >= 17 && hour < 20 ? 'eve' : 'night');

// 날마다 정해지는 날씨 (두 사람이 같은 날이면 같은 하늘)
export function weatherOf(day) {
  let x = (day * 2654435761) % 4294967296;
  x = (x ^ (x >>> 13)) * 1274126177 % 4294967296;
  const r = (x % 100) / 100;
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
  return Object.entries(fx).filter(([, v]) => v).map(([k, v]) => (k === 'dmg' ? `피해 +${Math.round(v * 100)}%` : `${FX_NAMES[k] || k} ${v > 0 ? '+' : ''}${v}`)).join(' · ');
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
};

export const canFloor = (grade, min) => GRADE_ORDER.indexOf(grade) >= GRADE_ORDER.indexOf(min);

export function auctionOpenDay(ch, day) { return (day - 1) % (ch.auction?.every || 3) === 0; }
export function auctionLot(ch, day) {
  const lots = ch.auction?.lots || [];
  if (!lots.length) return null;
  return lots[Math.floor((day - 1) / (ch.auction?.every || 3)) % lots.length];
}
export function nextAuctionDay(ch, day) {
  const ev = ch.auction?.every || 3;
  let d = day + 1;
  while ((d - 1) % ev !== 0) d += 1;
  return d;
}
export const BID_LEVELS = [1, 1.25, 1.6, 2];

export function hubNode(ch, p) {
  const n = ch.nodes[p?.at];
  return n?.type === 'hub' ? n : null;
}

// 지금 고를 수 있는 일상 활동 (공통 + 그 장면에만 있는 것)
export function hubOptions(ch, node, ctx, p) {
  const list = [...(ch.daily?.options || []), ...(node?.extra || []).map((o) => ({ ...o, once: o.once ?? true, hours: o.hours ?? 4 }))];
  return list.filter((o) => {
    if (o.if && !ctx.meets(o.if)) return false;
    if (o.once && p?.hub?.done?.[o.id]) return false;
    return true;
  });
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
      this.hubCheck(role);
      this.hubTryGo();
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
      return absH(p.clock) - before;
    },

    busyInvite(role) {
      const inv = this.s.invite;
      return Boolean(inv && (inv.from === role || inv.ans === true || (inv.ans == null && other(inv.from) === role)));
    },

    // ---------- 활동 하나 ----------
    async onDaily(role, id) {
      const p = this.s.players[role];
      const node = this.hubNodeOf(role);
      if (!node || p.dead || p.hub.forced || p.hub.place || p.hub.busy || this.busyInvite(role)) return;
      const ctx = this.ctx(role);
      const opt = hubOptions(this.ch, node, { meets: (c) => meets(c, ctx) }, p).find((o) => o.id === id);
      if (!opt || !isOpen(opt, p.clock.hour)) return;
      if (opt.cost && (p.gold || 0) < opt.cost) return;
      if (opt.invite) return this.onInvite(role, opt.invite);
      if (opt.place === 'auction' && !auctionOpenDay(this.ch, p.clock.day)) return;
      const label = fillText(opt.label, this.s, role);
      p.hub.ready = false;
      p.hub.busy = true;
      p.hub.res = { pending: true, label };
      this.emit();
      const ck = clockLabel(p.clock);
      this.journal(role, { k: 'scene', t: label, place: `${ck.date} ${ck.time}` });
      if (opt.narr) this.journal(role, { k: 'choice', t: fillText(opt.narr, this.s, role) });
      // 그 장소에 가는 장면: 시간대·날씨에 맞는 것 중 하나
      const part = partOf(p.clock.hour);
      const fits = (opt.scenes || []).filter((v) => !v.when || v.when === part || (v.when === 'rain' && p.weather === 'rain'));
      const rainy = fits.filter((v) => v.when === 'rain');
      const timed = fits.filter((v) => v.when && v.when !== 'rain');
      const pool = rainy.length && Math.random() < 0.7 ? rainy : timed.length && Math.random() < 0.6 ? timed : fits.filter((v) => v.when !== 'rain');
      const scene = (pool.length ? pick(pool) : fits[0])?.lines || [];
      const sceneLines = scene.map((t) => fillText(t, this.s, role));
      this.journalLines(role, sceneLines);
      const from = absH(p.clock);
      const hours = opt.hours ?? 2;
      if (opt.place) {
        p.hub.place = { id: opt.place, opt: opt.id, t0: from };
        const meet = this.meetCheck(role, opt, from, from + hours);
        p.hub.res = { label, lines: [...sceneLines, ...(meet || [])], place: opt.place };
        p.hub.busy = false;
        return this.emit();
      }
      if (opt.cook) await this.cookAt(role, opt.cook, [role]);
      const choice = { ...opt, narr: null, label, results: structuredClone(opt.results || { success: { lines: [] } }) };
      if (opt.cost) for (const k of Object.keys(choice.results)) choice.results[k] = { ...choice.results[k], gold: (choice.results[k].gold || 0) - opt.cost };
      const r = await this.resolveChoice(role, choice, {});
      if (opt.sleep != null) this.hubAdvance(role, { next: opt.sleep });
      else this.hubAdvance(role, { h: hours });
      const meet = this.meetCheck(role, opt, from, from + hours);
      if (node.extra?.some((x) => x.id === opt.id)) p.hub.done[opt.id] = true;
      p.hub.res = { label, lines: [...sceneLines, ...r.lines, ...(meet ? ['---', ...meet] : [])], roll: r.roll, fx: r.fx };
      p.hub.busy = false;
      this.hubCheck(role);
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
      this.toast(`${p.char.name}과(와) 우연히 마주쳤다`, o);
      p.vars.met = (p.vars.met || 0) + 1;
      q.vars.met = (q.vars.met || 0) + 1;
      return mine;
    },

    // 장소(대장간·백화점·경매장)에서 나온다: 머문 시간만큼 시계가 흐른다
    onLeave(role) {
      const p = this.s.players[role];
      if (!this.hubNodeOf(role) || !p.hub.place) return;
      const opt = (this.ch.daily?.options || []).find((o) => o.id === p.hub.place.opt);
      this.hubAdvance(role, { h: opt?.hours ?? 2 });
      p.hub.place = null;
      p.hub.res = null;
      this.hubCheck(role);
      this.emit();
    },

    onCloseRes(role) {
      const p = this.s.players[role];
      if (!p.hub) return;
      p.hub.res = null;
      p.hub.meetNote = null;
      this.emit();
    },

    // ---------- 초대 · 대련 ----------
    onInvite(role, kind) {
      const p = this.s.players[role];
      const o = other(role);
      const q = this.s.players[o];
      if (this.s.invite || q.dead || q.stage !== 'hub' || q.at !== p.at || q.hub?.forced || q.hub?.place || q.hub?.busy) return;
      if (p.hub.forced || p.hub.place || p.hub.busy) return;
      p.hub.ready = false;
      this.s.invite = { from: role, kind, ans: null, picks: {}, id: `${Date.now()}` };
      this.journal(role, { k: 'choice', t: kind === 'spar' ? `${q.char.name}에게 대련을 신청했다.` : `${q.char.name}에게 집으로 오라고 문자를 보냈다.` });
      this.toast(kind === 'spar' ? `${p.char.name}의 대련 신청이 왔다 (일상 메뉴)` : `${p.char.name}에게서 초대가 왔다 (일상 메뉴)`, o);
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
        this.journal(role, { k: 'choice', t: `${h.char.name}의 ${inv.kind === 'spar' ? '대련 신청' : '초대'}을(를) 거절했다.` });
        const lines = inv.kind === 'spar' ? [`${p.char.name}은(는) 오늘 대련을 받지 않았다.`] : (this.ch.daily?.declined || []).map((t) => fillText(t, this.s, host));
        this.journalLines(host, lines);
        if (h.hub) h.hub.res = { label: inv.kind === 'spar' ? '대련 신청' : '초대', lines };
        this.toast(`${p.char.name}이(가) 거절했다`, host);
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
      if (inv.kind === 'spar') {
        this.s.invite = null;
        for (const r of [role, host]) this.journal(r, { k: 'choice', t: `${h.char.name}의 대련 신청. 두 사람이 관리국 훈련장에 마주 섰다.` });
        this.s.duelReturn = { host: '@hub', guest: '@hub' };
        const spar = this.ch.bosses?.spar || { pvp: true, name: '대련' };
        return this.startBattle(p.at, spar);
      }
      inv.stage = 'pick';
      for (const r of [role, host]) this.journal(r, { k: 'choice', t: r === host ? `${p.char.name}이(가) 초대에 응했다. 초인종이 울린다.` : `${h.char.name}의 집에 갔다.` });
      this.toast(`${p.char.name}이(가) 초대에 응했다. 함께 할 일을 고르세요`, host);
      this.emit();
    },

    async onTogether(role, id) {
      const inv = this.s.invite;
      if (!inv?.ans || inv.stage !== 'pick' || !(this.ch.daily?.together || []).some((t) => t.id === id)) return;
      if (role !== inv.from && role !== other(inv.from)) return;
      inv.picks[role] = id;
      const host = inv.from;
      const guest = other(host);
      if (!inv.picks[host] || !inv.picks[guest]) return this.emit();
      inv.stage = 'busy';
      this.emit();
      const differ = inv.picks[host] !== inv.picks[guest];
      const t = this.ch.daily.together.find((x) => x.id === inv.picks[host]);
      const variant = t.variants ? pick(t.variants) : t.lines || [];
      if (t.cook) await this.cookAt(host, t.cook, [host, guest]);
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
      const p = this.s.players[role];
      const q = this.s.players[other(role)];
      if (p.charId === 'haru' || p.vars.yoonOk) return 'ok';
      if (!q.dead && q.charId === 'haru' && q.hub?.place?.id === 'smith') return 'withHaru';
      return null;
    },

    onYoonGift(role) {
      const p = this.s.players[role];
      if (p.hub?.place?.id !== 'smith' || this.yoonTrust(role)) return;
      const id = Object.keys({ ...p.items, ...p.pouch }).find((k) => /^gukbap_\d$/.test(k) || k === 'soupCoupon');
      if (!id || !haveItem(p, id)) return;
      this.takeItem(p, id);
      p.vars.yoonOk = 1;
      const t = this.ch.smith.smiths.yoon.trust.gukbap;
      this.journal(role, { k: 'text', t });
      p.hub.res = { label: '명장 윤석두', lines: [t] };
      this.toast('명장 윤석두가 의뢰를 받아 주기로 했다', role);
      this.emit();
    },

    onOrder(role, smithId, idx) {
      const p = this.s.players[role];
      const sm = this.ch.smith?.smiths?.[smithId];
      const o = sm?.orders?.[idx];
      if (p.hub?.place?.id !== 'smith' || !o) return;
      if (sm.picky && !this.yoonTrust(role)) return;
      for (const [id, n] of Object.entries(o.needs || {})) if (haveItem(p, id) < n) return;
      if ((p.gold || 0) < o.fee) return;
      for (const [id, n] of Object.entries(o.needs || {})) for (let i = 0; i < n; i++) this.takeItem(p, id);
      p.gold -= o.fee;
      const ready = p.clock.day + o.days;
      (p.orders ||= []).push({ item: o.item, smith: smithId, ready, told: false });
      const name = this.itemName(o.item);
      const when = clockLabel({ day: ready, hour: 10 }).date;
      this.journal(role, { k: 'sys', t: `${sm.name}에게 「${name}」을(를) 맡겼다. 의뢰비 ${fmtG(o.fee)} G. ${when}부터 찾을 수 있다.` });
      p.hub.res = { label: `${sm.name}에게 의뢰`, lines: [smithId === 'yoon' ? '윤석두가 재료를 손바닥에 올려 무게를 잰다. 한참. ‘…날짜 맞춰 와.’' : '오태식이 재료를 받아 작업대에 올린다. ‘날짜 되면 오소. 하루도 안 늦어.’', `「${name}」 · ${when}부터 수령`] };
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
      p.hub.res = { label: '의뢰한 장비', lines: [o.smith === 'yoon' ? '윤석두가 천으로 싼 것을 내민다. 풀어 보기 전에 손을 한 번 붙잡는다. ‘함부로 쓰지 마라.’' : '오태식이 물건을 내밀고 바로 화덕으로 돌아선다. 마무리가 깔끔하다.', `「${name}」을(를) 받았다. (인벤토리)`] };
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
      const hp = d.maxHp + (fx.hp || 0);
      const mp = d.maxMp + (fx.mp || 0);
      const dh = hp - p.maxHp;
      const dm = mp - p.maxMp;
      p.maxHp = hp;
      p.maxMp = mp;
      p.hp = Math.max(1, Math.min(hp, p.hp + dh));
      p.mp = Math.max(0, Math.min(mp, p.mp + dm));
    },

    onEquip(role, id, idx) {
      const p = this.s.players[role];
      const it = this.ch.items?.[id];
      if (p.dead || this.s.phase || !it?.equip || !this.usable(role, id)) return;
      p.equip ||= emptyEquip();
      const slot = it.equip.slot;
      this.takeItem(p, id, this.harsh(role) ? 'pouch' : undefined);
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

    onDrop(role, id, from) {
      const p = this.s.players[role];
      if (p.dead || this.s.phase) return;
      if (from === 'bag' && this.harsh(role)) return;
      if (!this.takeItem(p, id, from)) return;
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

    // ---------- 전리품: 고등급 균열·탑을 클리어하면 가끔 ----------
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
