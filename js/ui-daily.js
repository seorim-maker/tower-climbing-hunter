// 일상 메뉴, 프로필 창(장비·버프·칭호), 선물 알림
import { el, $, put, itemIcon } from './dom.js';
import { fmtG } from './ko.js';
import { other, fillText, clockLabel, meets, ctxFor, haveItem, checkLabel, HUNGRY, FOOD_MAX } from './game.js';
import { rollView } from './game-ui.js';
import {
  absH, partOf, isOpen, hubNode, hubOptions, eqFx, fxText, emptyEquip, equippedIds, SLOT_NAMES, MEALS,
  canFloor, auctionOpenDay, auctionLot, nextAuctionDay, BID_LEVELS,
} from './daily.js';
import { POSITIONS, STAT_MAX } from './rules.js';

const GROUPS = [['home', '집'], ['out', '밖으로'], ['work', '헌터 일']];
const hm = (ck) => { const l = clockLabel({ day: ck.day, hour: ck.hour ?? ck.h }); return `${l.date} ${l.time}`; };
const goTab = (t) => document.querySelector(`#tabs [data-tab="${t}"]`)?.click();

function hoursText(o) {
  if (o.sleep != null) return `다음 날 아침 ${o.sleep}시까지`;
  return `${o.hours ?? 2}시간`;
}
function openText(o) {
  if (!o.open) return '';
  const [a, b] = o.open;
  return `${a}시~${b === 24 ? '자정' : `${b}시`}`;
}

// 다음 이야기 안내와 '이야기 진행' 버튼 (스토리 메뉴와 일상 메뉴 둘 다)
export function hubGoCard(s, me, ch, act, { compact = false } = {}) {
  const p = s.players[me];
  const q = s.players[other(me)];
  const node = hubNode(ch, p);
  if (!node || p.stage !== 'hub') return null;
  const out = [];
  if (node.endless) {
    out.push(el('p', { class: 'hub-next' }, el('b', {}, node.nextLabel || '다음 이야기는 준비 중')));
    return el('div', { class: 'hub-go endless' }, out);
  }
  const left = absH(node.until) - absH(p.clock);
  out.push(el('p', { class: 'hub-next' }, '다음 이야기 · ', el('b', {}, node.nextLabel || '이야기'), ` · ${hm(node.until)}`));
  if (p.hub?.forced) out.push(el('p', { class: 'urgent-line' }, '긴급 호출을 받았다. 이야기로 돌아갈 시간이다.'));
  else out.push(el('p', { class: 'hint' }, `그때까지 ${left}시간 남았다. 그 시각이 되면 긴급 호출로 이야기가 이어진다. 둘 다 ‘이야기 진행’을 누르면 바로 넘어간다.`));
  const partnerTxt = q.dead ? '' : q.stage !== 'hub' ? `${q.char.name}은(는) 아직 이야기 속에 있다.` : q.hub?.ready ? `${q.char.name}은(는) 이야기로 돌아갈 준비가 됐다.` : `${q.char.name}은(는) 아직 일상을 보내는 중이다. (${hm(q.clock)})`;
  if (partnerTxt) out.push(el('p', { class: 'status-line' }, partnerTxt));
  const ready = p.hub?.ready;
  if (!p.hub?.forced) {
    out.push(el('div', { class: 'row' },
      el('button', { type: 'button', class: ready ? '' : 'primary', disabled: Boolean(p.hub?.place || p.hub?.busy), on: { click: () => act({ type: 'hub-ready', on: !ready }) } },
        ready ? '준비 취소 (일상으로)' : '이야기 진행하기'),
      compact ? null : el('button', { type: 'button', on: { click: () => goTab('daily') } }, '일상 메뉴로')));
    if (p.hub?.place) out.push(el('p', { class: 'hint' }, '지금 있는 곳에서 먼저 나와야 한다.'));
  }
  return el('div', { class: `hub-go${p.hub?.forced ? ' forced' : ''}` }, out);
}

// ---------- 일상 메뉴 ----------
export function dailyTab(s, me, ch, act) {
  const p = s.players[me];
  const q = s.players[other(me)];
  const node = hubNode(ch, p);
  const ck = clockLabel(p.clock);
  const head = el('div', { class: 'daily-head' },
    el('h2', {}, '일상'),
    el('div', { class: 'daily-clock' }, `${ck.date} · ${ck.time}`),
    !q.dead ? el('div', { class: 'hint' }, `${q.char.name}의 시간: ${hm(q.clock)} (시간은 사람마다 따로 흐른다)`) : null);
  if (!node || p.stage !== 'hub') {
    return el('div', { class: 'panel daily' }, head,
      el('p', { class: 'hint' }, '지금은 이야기가 이어지는 중이다. 일상은 이야기가 쉬어 가는 날에 열린다. 스토리 메뉴에서 이야기를 따라가 주세요.'),
      el('button', { type: 'button', on: { click: () => goTab('story') } }, '스토리 메뉴로'));
  }
  const out = [head, hubGoCard(s, me, ch, act, { compact: true })];
  if (p.hub?.forced) {
    out.push(resultBox(p.hub.res, s, me, act, { urgent: true }));
    out.push(el('button', { type: 'button', class: 'primary', on: { click: () => goTab('story') } }, '스토리 메뉴로'));
    return el('div', { class: 'panel daily' }, out);
  }
  // 초대
  const inv = s.invite;
  if (inv) {
    const host = s.players[inv.from];
    if (inv.ans == null && inv.from !== me) {
      out.push(el('div', { class: 'invite-card' },
        el('div', { class: 'ic-head' }, inv.kind === 'spar' ? '대련 신청' : '초대'),
        el('p', {}, inv.kind === 'spar'
          ? `${host.char.name}이(가) 관리국 훈련장에서 대련하자고 한다. 아무도 죽지 않고, 쓰러지면 끝이다.`
          : `${host.char.name}이(가) 자기 집에 오지 않겠냐고 한다. 받으면 둘이 집에서 무엇을 할지 함께 고른다.`),
        el('p', { class: 'hint' }, `받으면 두 사람의 시간이 늦은 쪽에 맞춰진다. (${host.char.name}: ${hm(host.clock)})`),
        el('div', { class: 'row' },
          el('button', { type: 'button', class: 'primary', on: { click: () => act({ type: 'inv-ans', yes: true }) } }, '받는다'),
          el('button', { type: 'button', on: { click: () => act({ type: 'inv-ans', yes: false }) } }, '거절한다'))));
      return el('div', { class: 'panel daily' }, out);
    }
    if (inv.ans == null && inv.from === me) {
      out.push(el('div', { class: 'invite-card mine' }, el('p', {}, `${q.char.name}의 답을 기다리는 중…`),
        el('button', { type: 'button', on: { click: () => act({ type: 'inv-cancel' }) } }, '초대 취소')));
      return el('div', { class: 'panel daily' }, out);
    }
    if (inv.ans && (inv.from === me || other(inv.from) === me)) {
      out.push(togetherPanel(s, me, ch, act));
      return el('div', { class: 'panel daily' }, out);
    }
  }
  if (p.hub?.meetNote) {
    out.push(el('div', { class: 'meet-card' }, el('div', { class: 'ic-head' }, '우연한 만남'),
      el('div', { class: 'story' }, p.hub.meetNote.lines.map((t) => el('p', {}, t))),
      el('button', { type: 'button', on: { click: () => act({ type: 'res-close' }) } }, '확인')));
  }
  if (p.hub?.place) {
    out.push(resultBox(p.hub.res, s, me, act, { keep: true }));
    out.push(placePanel(s, me, ch, act));
    out.push(el('div', { class: 'row' }, el('button', { type: 'button', class: 'primary', disabled: Boolean(p.hub.busy), on: { click: () => act({ type: 'leave' }) } }, '나간다')));
    return el('div', { class: 'panel daily' }, out);
  }
  if (p.hub?.res) out.push(resultBox(p.hub.res, s, me, act, {}));
  if (p.hub?.busy) return el('div', { class: 'panel daily' }, out);
  out.push(optionsList(s, me, ch, node, act));
  return el('div', { class: 'panel daily' }, out);
}

function resultBox(res, s, me, act, { urgent = false, keep = false } = {}) {
  if (!res) return null;
  if (res.pending) return el('div', { class: 'roll-box' }, rollView({ pending: true }, s, me));
  return el('div', { class: `day-res${urgent ? ' urgent' : ''}` },
    el('div', { class: 'ic-head' }, res.label || ''),
    el('div', { class: 'roll-box' }, rollView({ roll: res.roll, lines: res.lines, fx: res.fx }, s, me)),
    urgent || keep ? null : el('button', { type: 'button', on: { click: () => act({ type: 'res-close' }) } }, '확인'));
}

function optionsList(s, me, ch, node, act) {
  const p = s.players[me];
  const q = s.players[other(me)];
  const ctx = ctxFor(s, me);
  const opts = hubOptions(ch, node, { meets: (c) => meets(c, ctx) }, p);
  const hour = p.clock.hour;
  const box = el('div', { class: 'daily-opts' });
  box.append(el('p', { class: 'mode-note' }, `${partOf(hour) === 'night' ? '밤이다. 문을 닫은 곳이 많다. ' : ''}무엇을 할까. 고르면 그만큼 시간이 흐른다. 같은 날 같은 곳에 시간이 겹치면 ${q.char.name}과(와) 마주칠 수도 있다.`));
  const extraIds = new Set((node.extra || []).map((o) => o.id));
  const groups = [['today', '오늘만'], ...GROUPS];
  for (const [g, label] of groups) {
    const list = opts.filter((o) => (g === 'today' ? extraIds.has(o.id) : !extraIds.has(o.id) && (o.group || 'home') === g));
    if (!list.length) continue;
    box.append(el('h3', { class: 'day-group' }, label), el('div', { class: 'day-opts' }, list.map((o) => {
      let why = '';
      if (!isOpen(o, hour)) why = o.sleep != null ? '저녁 6시부터' : `지금은 닫았다 (${openText(o)})`;
      else if (o.cost && (p.gold || 0) < o.cost) why = '돈이 모자라다';
      else if (o.invite && (q.dead || q.stage !== 'hub' || q.at !== p.at)) why = q.dead ? '' : `${q.char.name}은(는) 아직 이야기 속에 있다`;
      else if (o.invite && (q.hub?.forced || q.hub?.place || q.hub?.busy)) why = `${q.char.name}은(는) 지금 바쁘다`;
      else if (o.place === 'auction' && !auctionOpenDay(ch, p.clock.day)) why = `오늘은 경매가 없다 (다음: ${clockLabel({ day: nextAuctionDay(ch, p.clock.day), hour: 13 }).date})`;
      const tags = [o.invite ? '상대가 받아야 함' : hoursText(o), o.cost ? `${fmtG(o.cost)} G` : null, o.stat ? checkLabel(o) : null, o.open && !o.sleep ? openText(o) : null].filter(Boolean);
      return el('button', { type: 'button', class: 'day-opt', disabled: Boolean(why), on: { click: () => act({ type: 'daily', id: o.id }) } },
        el('span', { class: 'do-label' }, fillText(o.label, s, me)),
        el('span', { class: 'do-tags' }, tags.map((t) => el('span', { class: 'ck' }, t))),
        o.desc ? el('span', { class: 'do-desc' }, fillText(o.desc, s, me)) : null,
        why ? el('span', { class: 'do-why' }, why) : null);
    })));
  }
  return box;
}

function togetherPanel(s, me, ch, act) {
  const inv = s.invite;
  const host = s.players[inv.from];
  const mine = inv.picks?.[me];
  const theirs = inv.picks?.[other(me)];
  const box = el('div', { class: 'invite-card together' },
    el('div', { class: 'ic-head' }, `${host.char.name}의 집`),
    el('p', {}, inv.from === me ? `${s.players[other(me)].char.name}이(가) 왔다. 둘이 무엇을 할까.` : `${host.char.name}의 집에 왔다. 둘이 무엇을 할까.`),
    el('p', { class: 'hint' }, '둘 다 고르면 시작한다. 의견이 갈리면 집주인 뜻대로 한다.'));
  if (inv.stage === 'busy') { box.append(el('p', { class: 'status-line' }, '…')); return box; }
  box.append(el('div', { class: 'day-opts' }, (ch.daily?.together || []).map((t) => el('button', {
    type: 'button', class: `day-opt${mine === t.id ? ' picked' : ''}`, on: { click: () => act({ type: 'tog', id: t.id }) },
  }, el('span', { class: 'do-label' }, t.label, theirs === t.id ? el('span', { class: 'ck partner' }, `${s.players[other(me)].char.name}이(가) 고름`) : null),
  el('span', { class: 'do-tags' }, el('span', { class: 'ck' }, `${t.hours ?? 2}시간`), t.stat ? el('span', { class: 'ck' }, '행운 판정') : null),
  el('span', { class: 'do-desc' }, t.desc || '')))));
  if (mine && !theirs) box.append(el('p', { class: 'status-line' }, `${s.players[other(me)].char.name}이(가) 고르는 중…`));
  return box;
}

// ---------- 장소: 대장간 · 백화점 · 경매장 ----------
function goodsRow(x, s, me, ch, act, { disabled = false } = {}) {
  const p = s.players[me];
  const it = ch.items[x.item] || { name: x.item };
  return el('div', { class: 'inv-item' }, itemIcon(x.item, ch, 'inv-icon') || el('span', { class: 'inv-icon' }),
    el('div', {}, el('div', { class: 'nm' }, it.name, itemTags(it, ch)),
      el('div', { class: 'ds' }, it.desc || '', it.equip ? el('div', { class: 'eq-fx' }, fxText(it.equip.fx)) : null, haveItem(p, x.item) ? ` (가진 것 ${haveItem(p, x.item)})` : '')),
    el('div', { class: 'inv-btns' }, el('button', { type: 'button', class: 'primary', disabled: disabled || (p.gold ?? 0) < x.price, on: { click: () => act({ type: 'pbuy', item: x.item }) } }, `${fmtG(x.price)} G`)));
}

export function itemTags(it, ch) {
  const out = [];
  if (it.equip) out.push(el('span', { class: `taste eq g${it.equip.grade}` }, `${ch.equipGrades?.[it.equip.grade] || ''} ${SLOT_NAMES[it.equip.slot]}`));
  if (it.material) out.push(el('span', { class: 'taste mat' }, '재료'));
  return out;
}

function placePanel(s, me, ch, act) {
  const p = s.players[me];
  const q = s.players[other(me)];
  const at = p.hub.place.id;
  if (at === 'dept') {
    const d = ch.dept;
    const withPartner = !q.dead && q.hub?.place?.id === 'dept';
    return el('div', { class: 'place dept' }, el('h3', {}, d.name), el('p', { class: 'hint' }, d.desc),
      el('p', { class: 'hint' }, `내 헌터 카드: ${p.char.grade}급.${withPartner ? ` ${q.char.name}과(와) 함께 와서 동행인으로 ${q.char.grade}급 층까지 들어갈 수 있다.` : ' 동행인은 함께 온 헌터의 등급만큼 올라갈 수 있다.'}`),
      d.floors.map((f) => {
        const ok = canFloor(p.char.grade, f.min) || (withPartner && canFloor(q.char.grade, f.min));
        return el('details', { class: `floor${ok ? '' : ' locked'}`, open: ok && f.floor >= 7 ? true : null },
          el('summary', {}, `${f.name}`, el('span', { class: 'ck' }, `${f.min}급 이상`), ok ? null : el('span', { class: 'ck lock' }, '엘리베이터 버튼에 불이 안 들어온다')),
          el('p', { class: 'hint' }, f.desc),
          el('div', { class: 'inv-list' }, f.goods.map((x) => goodsRow(x, s, me, ch, act, { disabled: !ok }))));
      }));
  }
  if (at === 'smith') {
    const sm = ch.smith;
    const trust = (who) => (who === 'yoon' ? (p.charId === 'haru' || p.vars?.yoonOk ? 'ok' : (!q.dead && q.charId === 'haru' && q.hub?.place?.id === 'smith') ? 'withHaru' : null) : 'ok');
    const giftable = Object.keys({ ...p.items, ...p.pouch }).find((k) => (/^gukbap_\d$/.test(k) || k === 'soupCoupon') && haveItem(p, k));
    const orders = (p.orders || []).map((o, i) => ({ ...o, i }));
    return el('div', { class: 'place smith' }, el('h3', {}, sm.name), el('p', { class: 'hint' }, sm.desc),
      orders.length ? el('div', { class: 'orders' }, el('h4', {}, '맡긴 물건'), orders.map((o) => el('div', { class: 'inv-item' }, itemIcon(o.item, ch, 'inv-icon') || el('span', { class: 'inv-icon' }),
        el('div', {}, el('div', { class: 'nm' }, ch.items[o.item]?.name || o.item), el('div', { class: 'ds' }, `${sm.smiths[o.smith]?.name} · ${clockLabel({ day: o.ready, hour: 10 }).date}부터`)),
        el('div', { class: 'inv-btns' }, el('button', { type: 'button', class: 'primary', disabled: p.clock.day < o.ready, on: { click: () => act({ type: 'pickup', idx: o.i }) } }, p.clock.day < o.ready ? '아직' : '찾아간다'))))) : null,
      el('h4', {}, '진열대'),
      el('div', { class: 'inv-list' }, sm.goods.map((x) => goodsRow(x, s, me, ch, act))),
      Object.entries(sm.smiths).map(([id, w]) => {
        const t = trust(id);
        const head = el('div', { class: 'smith-head' }, el('b', {}, w.name), el('span', { class: 'hint' }, ` · ${w.title}`));
        const lines = [el('p', { class: 'hint' }, w.desc)];
        if (w.picky) {
          if (t === 'ok' && p.charId === 'haru') lines.push(el('p', { class: 'npc-line' }, w.trust.haru));
          else if (t === 'ok') lines.push(el('p', { class: 'npc-line' }, '윤석두가 고개를 끄덕인다. 국밥 값은 했다는 얼굴이다.'));
          else if (t === 'withHaru') lines.push(el('p', { class: 'npc-line' }, w.trust.withHaru));
          else {
            lines.push(el('p', { class: 'npc-line' }, w.trust.refuse));
            lines.push(el('p', { class: 'hint' }, '명장은 아무 의뢰나 받지 않는다. 그가 아끼는 사람과 함께 오거나, 그 사람이 끓인 것을 들고 오면 마음이 바뀔지도.'));
            if (giftable) lines.push(el('button', { type: 'button', on: { click: () => act({ type: 'yoon' }) } }, `「${ch.items[giftable]?.name}」을(를) 내민다`));
          }
        }
        const can = !w.picky || t;
        return el('div', { class: `smith-box${can ? '' : ' locked'}` }, head, lines,
          el('div', { class: 'inv-list' }, w.orders.map((o, i) => {
            const it = ch.items[o.item] || { name: o.item };
            const needs = Object.entries(o.needs || {});
            const have = needs.every(([k, n]) => haveItem(p, k) >= n);
            return el('div', { class: 'inv-item' }, itemIcon(o.item, ch, 'inv-icon') || el('span', { class: 'inv-icon' }),
              el('div', {}, el('div', { class: 'nm' }, it.name, itemTags(it, ch)),
                el('div', { class: 'ds' }, it.equip ? el('div', { class: 'eq-fx' }, fxText(it.equip.fx)) : null,
                  `재료: ${needs.map(([k, n]) => `${ch.items[k]?.name || k} ${haveItem(p, k)}/${n}`).join(', ')} · 의뢰비 ${fmtG(o.fee)} G · ${o.days}일 걸림`)),
              el('div', { class: 'inv-btns' }, el('button', { type: 'button', class: 'primary', disabled: !can || !have || (p.gold ?? 0) < o.fee, on: { click: () => act({ type: 'order', smith: id, idx: i }) } }, '의뢰한다')));
          })));
      }));
  }
  if (at === 'auction') {
    const a = ch.auction;
    const day = p.clock.day;
    const lot = auctionLot(ch, day);
    const done = p.auctions?.[day];
    const it = lot ? ch.items[lot.item] || { name: lot.item } : null;
    return el('div', { class: 'place auction' }, el('h3', {}, a.name), el('p', { class: 'hint' }, a.desc),
      lot ? el('div', { class: 'lot' }, el('div', { class: 'inv-item' }, itemIcon(lot.item, ch, 'inv-icon') || el('span', { class: 'inv-icon' }),
        el('div', {}, el('div', { class: 'nm' }, `오늘의 물건 · ${it.name}`, itemTags(it, ch), it.food ? el('span', { class: 'taste t5' }, '천상의 맛') : null),
          el('div', { class: 'ds' }, it.desc || '', it.equip ? el('div', { class: 'eq-fx' }, fxText(it.equip.fx)) : null),
          el('p', { class: 'hint' }, `${lot.lore} 시작가 ${fmtG(lot.base)} G.`)))) : null,
      done ? el('p', { class: 'status-line' }, done.won ? `오늘은 ${fmtG(done.price)} G에 낙찰받았다.` : '오늘 경매는 놓쳤다. 다음 경매를 기다리자.')
        : lot ? el('div', {}, el('p', { class: 'hint' }, '어디까지 부를지 정한다. 경쟁자가 그보다 낮게 멈추면, 경쟁자 마지막 호가보다 조금 높은 값에 낙찰된다. 행운 판정이 좋으면 경쟁자가 일찍 물러선다.'),
          el('div', { class: 'row bids' }, BID_LEVELS.map((m, i) => el('button', { type: 'button', class: i === BID_LEVELS.length - 1 ? 'primary' : '', disabled: Boolean(p.hub.busy) || (p.gold ?? 0) < Math.round(lot.base * m), on: { click: () => act({ type: 'bid', level: i }) } }, `최대 ${fmtG(Math.round(lot.base * m))} G`)))) : null,
      el('p', { class: 'hint' }, `경매는 사흘에 한 번 열린다. 다음 경매: ${clockLabel({ day: nextAuctionDay(ch, day), hour: 13 }).date}`));
  }
  return null;
}

// ---------- 프로필 창 ----------
const MEAL_STATUS = { divine: 'divine', feast: 'good', sick: 'bad' };
export function buffList(p, ch, s, me) {
  const out = [];
  // 전투 중: 먹은 기운은 전투 상태로 옮겨 가 있다. 남은 턴과 함께 보여 준다
  const u = s?.battle && !s.battle.over ? s.battle.units?.find((x) => x.id === me) : null;
  for (const [st, kind] of Object.entries(MEAL_STATUS)) {
    if (!u?.status?.[st]) continue;
    const m = MEALS[kind];
    out.push({ good: m.good, name: m.name, desc: `${m.desc.replace('다음 전투 ', '이번 전투 ')} (지금 걸려 있음)`, food: true });
  }
  if (p.meal && MEALS[p.meal.kind]) {
    const m = MEALS[p.meal.kind];
    out.push({ good: m.good, name: m.name, desc: `${m.desc} · 「${p.meal.name}」${p.meal.until ? ` · ${hm({ day: Math.floor(p.meal.until / 24), hour: p.meal.until % 24 })}까지` : ''}`, food: true });
  }
  if ((p.food ?? 100) <= HUNGRY) out.push({ good: false, name: '배고픔', desc: `포만도 ${Math.round(p.food)} / ${FOOD_MAX}. 쉬어도 체력이 돌아오지 않는다.` });
  if (p.restOwed) out.push({ good: false, name: '미뤄 둔 휴식', desc: '배가 차면 그때 체력이 돌아온다.' });
  const fx = eqFx(p, ch);
  if (Object.keys(fx).length) out.push({ good: true, name: '장비 효과', desc: fxText(fx) });
  return out;
}

export function profileModal(s, me, ch, act, close) {
  const p = s.players[me];
  const c = p.char;
  const e = p.equip || emptyEquip();
  const busy = Boolean(s.phase) || p.dead;
  const slot = (kind, id, idx) => {
    const it = id ? ch.items[id] : null;
    return el('div', { class: `eq-slot${id ? '' : ' empty'}` },
      el('span', { class: 'eq-kind' }, SLOT_NAMES[kind]),
      id ? itemIcon(id, ch, 'inv-icon') : el('span', { class: 'inv-icon' }),
      el('div', {}, el('div', { class: 'nm' }, it ? it.name : '비어 있음', it ? itemTags(it, ch) : null), it ? el('div', { class: 'eq-fx' }, fxText(it.equip.fx)) : null),
      id ? el('button', { type: 'button', disabled: busy, on: { click: () => act({ type: 'unequip', slot: kind, idx }) } }, '벗기') : null);
  };
  const owned = Object.keys({ ...p.items, ...p.pouch }).filter((k) => ch.items[k]?.equip && haveItem(p, k) > 0);
  const buffs = buffList(p, ch, s, me);
  const titles = p.titles || [];
  return el('div', { class: 'modal-back', on: { click: (ev) => { if (ev.target === ev.currentTarget) close(); } } },
    el('div', { class: 'modal profile', role: 'dialog', 'aria-label': '프로필' },
      el('button', { type: 'button', class: 'modal-x', 'aria-label': '닫기', on: { click: close } }, '×'),
      el('div', { class: 'pf-head' },
        el('img', { class: 'pf-face', src: `img/portraits/${p.charId}.png`, alt: '' }),
        el('div', {}, el('div', { class: 'nameplate' }, c.name, p.mainTitle ? el('span', { class: 'title-tag' }, `「${p.mainTitle}」`) : null),
          el('div', { class: 'hint' }, c.title?.startsWith(`${c.grade}급`) ? c.title : `${c.grade}급 ${POSITIONS[c.position].name} · ${c.title}`),
          el('div', { class: 'hint' }, `HP ${p.hp}/${p.maxHp} · MP ${p.mp}/${p.maxMp} · ${fmtG(p.gold ?? 0)} G`))),
      el('h3', {}, '적용 중인 효과'),
      buffs.length ? el('div', { class: 'buffs' }, buffs.map((b) => el('div', { class: `buff ${b.good ? 'good' : 'bad'}` }, el('b', {}, b.name), el('span', {}, b.desc)))) : el('p', { class: 'hint' }, '없음.'),
      el('h3', {}, '장비'),
      el('p', { class: 'hint' }, `무기 하나, 장신구 셋, 방어구 둘. 장비 효과는 전투(명중·방어·사거리·이동·피해·체력)와 이야기 판정(판정 보정)에 붙는다.${busy ? ' 전투 중에는 바꿀 수 없다.' : ''}`),
      el('div', { class: 'eq-grid' }, slot('weapon', e.weapon, 0), ...e.acc.map((id, i) => slot('acc', id, i)), ...e.armor.map((id, i) => slot('armor', id, i))),
      owned.length ? [el('h4', {}, '가진 장비'), el('div', { class: 'inv-list' }, owned.map((id) => {
        const it = ch.items[id];
        const kind = it.equip.slot;
        const full = kind === 'weapon' ? Boolean(e.weapon) : e[kind].every(Boolean);
        const btns = kind === 'weapon' || !full
          ? [el('button', { type: 'button', class: 'primary', disabled: busy, on: { click: () => act({ type: 'equip', item: id }) } }, full ? '바꿔 끼기' : '장착')]
          : e[kind].map((_, i) => el('button', { type: 'button', disabled: busy, on: { click: () => act({ type: 'equip', item: id, idx: i }) } }, `${i + 1}번 자리와 바꾸기`));
        return el('div', { class: 'inv-item' }, itemIcon(id, ch, 'inv-icon') || el('span', { class: 'inv-icon' }),
          el('div', {}, el('div', { class: 'nm' }, it.name, el('span', { class: 'ct' }, ` ×${haveItem(p, id)}`), itemTags(it, ch)), el('div', { class: 'eq-fx' }, fxText(it.equip.fx))),
          el('div', { class: 'inv-btns' }, btns));
      }))] : el('p', { class: 'hint' }, '가진 장비가 없다. 상점, 대장간, 백화점, 경매, 고등급 균열과 탑에서 구할 수 있다.'),
      el('h3', {}, '칭호'),
      titles.length ? [el('p', { class: 'hint' }, '누르면 메인 칭호가 된다. 메인 칭호만 화면 위 이름 옆에 보인다.'),
        el('div', { class: 'title-list' }, titles.map((t) => el('button', { type: 'button', class: `title-pick${p.mainTitle === t ? ' on' : ''}`, on: { click: () => act({ type: 'title', t: p.mainTitle === t ? null : t }) } }, `「${t}」`)))]
        : el('p', { class: 'hint' }, '아직 없다.'),
      el('p', { class: 'hint' }, `능력치 최대 ${STAT_MAX}. 자세한 능력치는 ‘상태’ 메뉴에.`)));
}

// ---------- 선물 알림: 효과음 + 큰 문구 ----------
let lastGift = null;
let audio = null;
function chime() {
  try {
    audio ||= new (window.AudioContext || window.webkitAudioContext)();
    const t0 = audio.currentTime + 0.02;
    [[880, 0], [1175, 0.12], [1568, 0.24]].forEach(([f, d]) => {
      const o = audio.createOscillator();
      const g = audio.createGain();
      o.type = 'sine';
      o.frequency.value = f;
      g.gain.setValueAtTime(0, t0 + d);
      g.gain.linearRampToValueAtTime(0.22, t0 + d + 0.02);
      g.gain.exponentialRampToValueAtTime(0.001, t0 + d + 0.9);
      o.connect(g).connect(audio.destination);
      o.start(t0 + d);
      o.stop(t0 + d + 1);
    });
  } catch { /* 소리를 못 내도 문구는 뜬다 */ }
}
export function giftPing(s, me, ch) {
  const g = s.giftPing;
  if (!g || g.to !== me || g.id === lastGift) return;
  lastGift = g.id;
  chime();
  const box = $('gift-banner');
  if (!box) return;
  put(box, el('div', { class: 'gb-card', on: { click: () => { box.hidden = true; } } },
    itemIcon(g.itemId, ch, 'gb-icon'),
    el('div', { class: 'gb-head' }, '선물 도착!'),
    el('div', { class: 'gb-body' }, `${g.from}이(가) 「${g.item}」을(를) 보냈다.`),
    g.msg ? el('div', { class: 'gb-msg' }, `“${g.msg}”`) : null,
    el('div', { class: 'gb-foot' }, '아이템 메뉴 › 인벤토리에서 확인 · 눌러서 닫기')));
  box.hidden = false;
  box.classList.remove('go');
  void box.offsetWidth;
  box.classList.add('go');
  clearTimeout(giftPing.t);
  giftPing.t = setTimeout(() => { box.hidden = true; }, 6500);
}

