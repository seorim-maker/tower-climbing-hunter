// 일상 메뉴, 프로필 창(장비·버프·칭호), 선물 알림
import { el, $, put, itemIcon, faceSrc, hasFace } from './dom.js';
import { fmtG } from './ko.js';
import { other, fillText, clockLabel, meets, ctxFor, haveItem, checkLabel, HUNGRY, FOOD_MAX } from './game.js';
import { rollView, chapOf, chatLog, noteTyping } from './game-ui.js';
import {
  absH, partOf, isOpen, hubNode, hubOptions, eqFx, fxText, emptyEquip, equippedIds, SLOT_NAMES, MEALS,
  canFloor, auctionOpenDay, auctionLot, nextAuctionDay, gateEventOf, spotOf, mapOf, smithTrust, smithGiftOf, orderFee,
} from './daily.js';
import { POSITIONS, STAT_MAX, COND } from './rules.js';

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
// 다음 이야기가 탑 안(열악한 곳)으로 이어지면 미리 알려 준다: 인벤토리가 잠기기 전에 주머니를 챙기게
export function prepAhead(ch, fromId) {
  let id = fromId;
  for (let i = 0; i < 4 && id; i += 1) {
    const n = ch.nodes[id];
    if (!n) return null;
    // 정비 알림은 미리 안내된 탑 층(워프 홀 장면의 prep)에만. 돌발 게이트는 알리지 않는다 (스포일러)
    if (n.prep) return typeof n.prep === 'string' ? n.prep : null;
    if (n.harsh ?? chapOf(ch, n)?.harsh) return null;
    id = typeof n.next === 'string' ? n.next : null;
  }
  return null;
}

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
  const prep = node.prep || prepAhead(ch, node.next);
  if (prep) out.push(el('div', { class: 'prep-warn' }, el('b', {}, '정비 알림 '), prep, el('button', { type: 'button', class: 'ghost', on: { click: () => goTab('inv') } }, '아이템 창 열기')));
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

// ---------- 일상 메뉴: 서울 지도 ----------
// 화면에만 쓰는 상태 (고른 분류·장소, 백화점에서 열어 둔 층)
const dui = { cat: 'home', spot: null, floors: new Set(), floorsInit: null, rerender: null };
const CATS = [['home', '집'], ['out', '외출'], ['work', '헌터 일']];

// 지도 바탕: 한강과 그 한가운데 선 흰 탑. 좌표는 100 x 62
const MAP_SVG = `<svg viewBox="0 0 100 62" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs>
 <linearGradient id="mp-land" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9edf6"/><stop offset="1" stop-color="#dfe5f1"/></linearGradient>
 <linearGradient id="mp-tower" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.25" stop-color="#fff" stop-opacity="0.9"/><stop offset="1" stop-color="#fff"/></linearGradient>
 <radialGradient id="mp-glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff" stop-opacity="0.95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
 <pattern id="mp-grid" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M4 0H0V4" fill="none" stroke="#cfd7e8" stroke-width="0.12"/></pattern>
</defs>
<rect width="100" height="62" fill="url(#mp-land)"/>
<rect width="100" height="62" fill="url(#mp-grid)"/>
<g fill="none" stroke="#fff" stroke-linecap="round" opacity="0.9">
 <path d="M4 14 L30 20 L56 20 L80 17 L98 22" stroke-width="0.9"/>
 <path d="M2 26 L22 27 L44 28 L66 26 L98 30" stroke-width="0.7"/>
 <path d="M10 52 L34 48 L58 50 L82 46 L98 50" stroke-width="0.8"/>
 <path d="M26 6 L25 30 M54 4 L55 30 M72 6 L70 31 M40 44 L41 60 M66 42 L64 60 M86 40 L88 60" stroke-width="0.6"/>
</g>
<path d="M-2 33 C 12 36, 22 31, 34 34 S 52 40, 64 38 S 86 33, 102 37" fill="none" stroke="#a9c7e8" stroke-width="7" stroke-linecap="round"/>
<path d="M-2 33 C 12 36, 22 31, 34 34 S 52 40, 64 38 S 86 33, 102 37" fill="none" stroke="#c3d8ef" stroke-width="4.6" stroke-linecap="round"/>
<ellipse cx="34" cy="39.6" rx="7" ry="2.6" fill="#e3e8f3" stroke="#b9c9e2" stroke-width="0.3"/>
<ellipse cx="46.5" cy="38.4" rx="1.8" ry="0.8" fill="#e3e8f3" stroke="#b9c9e2" stroke-width="0.3"/>
<g stroke="#f7f9fd" stroke-width="0.9" opacity="0.95">
 <path d="M22 29.5 L23 37"/><path d="M41 31.5 L42 41"/><path d="M58 33.5 L58.5 42.5"/><path d="M74 32 L74.5 41"/><path d="M88 31 L88.5 40"/>
</g>
<g font-size="2.2" fill="#9aa6c2" font-family="sans-serif" letter-spacing="0.4">
 <text x="8" y="9">상암</text><text x="18" y="22">마포</text><text x="60" y="15">용산</text><text x="83" y="13">성동</text>
 <text x="22" y="56">영등포</text><text x="56" y="58">서초</text><text x="83" y="56">강남</text>
</g>
<ellipse cx="50" cy="37" rx="6" ry="3" fill="url(#mp-glow)"/>
<rect x="48.9" y="0" width="2.2" height="37.6" fill="url(#mp-tower)"/>
<rect x="49.6" y="0" width="0.5" height="37.6" fill="#e8eefc" opacity="0.8"/>
<ellipse cx="50" cy="37.6" rx="2.4" ry="0.7" fill="#fff" stroke="#c8d4ee" stroke-width="0.2"/>
</svg>`;

// 카이로 지도: 남북으로 흐르는 나일, 강 가운데 섬(게지라)에 선 탑, 서쪽은 사막
const CAIRO_SVG = `<svg viewBox="0 0 100 62" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs>
 <linearGradient id="cm-land" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ecd9b0"/><stop offset="0.3" stop-color="#efe2c4"/><stop offset="1" stop-color="#f3eadb"/></linearGradient>
 <linearGradient id="cm-tower" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff8e8" stop-opacity="0"/><stop offset="0.25" stop-color="#fff8e8" stop-opacity="0.9"/><stop offset="1" stop-color="#fffaf0"/></linearGradient>
 <radialGradient id="cm-glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff6dc" stop-opacity="0.95"/><stop offset="1" stop-color="#fff6dc" stop-opacity="0"/></radialGradient>
 <pattern id="cm-grid" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M4 0H0V4" fill="none" stroke="#e2cfa6" stroke-width="0.12"/></pattern>
</defs>
<rect width="100" height="62" fill="url(#cm-land)"/>
<rect x="34" width="66" height="62" fill="url(#cm-grid)"/>
<g fill="none" stroke="#e0c58f" stroke-width="0.5" opacity="0.8">
 <path d="M0 12 C 6 10, 10 14, 16 12 S 26 10, 30 13"/><path d="M0 30 C 5 28, 11 32, 18 29"/><path d="M2 46 C 8 44, 14 48, 22 45"/><path d="M8 58 C 14 56, 20 59, 28 57"/>
</g>
<g fill="#d9bd85" opacity="0.85">
 <path d="M10 56 L14 49 L18 56 Z"/><path d="M16 57 L19.5 51 L23 57 Z"/><path d="M5 58 L7.5 54 L10 58 Z"/>
</g>
<g fill="none" stroke="#fffaf0" stroke-linecap="round" opacity="0.9">
 <path d="M50 4 L52 30 L56 60 M60 8 L78 14 L98 12 M52 30 L74 34 L98 32 M48 44 L70 46 L96 52 M64 20 L66 60 M80 6 L84 60" stroke-width="0.6"/>
 <path d="M30 8 L24 36 L26 60 M24 36 L4 38" stroke-width="0.5" opacity="0.7"/>
</g>
<path d="M45 -2 C 43 10, 46 18, 43 28 S 41 44, 45 52 S 47 60, 46 64" fill="none" stroke="#9cc6c8" stroke-width="7" stroke-linecap="round"/>
<path d="M45 -2 C 43 10, 46 18, 43 28 S 41 44, 45 52 S 47 60, 46 64" fill="none" stroke="#b9d9d6" stroke-width="4.4" stroke-linecap="round"/>
<ellipse cx="41.6" cy="28" rx="2.2" ry="6.2" fill="#ece0c4" stroke="#c9b48a" stroke-width="0.3"/>
<g font-size="2.2" fill="#a88c5c" font-family="sans-serif" letter-spacing="0.4">
 <text x="4" y="8">서쪽 사막</text><text x="12" y="62">기자</text><text x="31" y="21">자말렉</text><text x="64" y="10">이슬람 지구</text><text x="62" y="58">올드 카이로</text>
</g>
<ellipse cx="41.6" cy="27.4" rx="5" ry="2.6" fill="url(#cm-glow)"/>
<rect x="40.5" y="0" width="2.2" height="27.8" fill="url(#cm-tower)"/>
<rect x="41.2" y="0" width="0.5" height="27.8" fill="#fff4dc" opacity="0.8"/>
<ellipse cx="41.6" cy="27.8" rx="2" ry="0.6" fill="#fffaf0" stroke="#d8c296" stroke-width="0.2"/>
</svg>`;
const MAP_SVGS = { cairo: CAIRO_SVG };

// 지도 위 핀: 분류마다 모양이 다르다
const PIN_MARK = { home: '⌂', out: '●', work: '◆', story: '▲', gate: '!' };

function whyNot(o, s, me, ch) {
  const p = s.players[me];
  const q = s.players[other(me)];
  const hour = p.clock.hour;
  if (!isOpen(o, hour)) return o.sleep != null ? '저녁 6시부터' : `지금은 닫았다 (${openText(o)})`;
  if (o.cost && (p.gold || 0) < o.cost) return '돈이 모자라다';
  if (o.invite && q.dead) return `${q.char.name}은(는) 이제 없다`;
  if (o.invite && (q.stage !== 'hub' || q.at !== p.at)) return `${q.char.name}은(는) 아직 이야기 속에 있다`;
  if (o.invite && (q.hub?.forced || q.hub?.place || q.hub?.busy)) return `${q.char.name}은(는) 지금 바쁘다`;
  if (o.place === 'auction' && !auctionOpenDay(ch, p.clock.day)) return `오늘은 경매가 없다 (다음: ${clockLabel({ day: nextAuctionDay(ch, p.clock.day), hour: 13 }).date})`;
  return '';
}

function optBtn(o, s, me, ch, act, { today = false } = {}) {
  const why = whyNot(o, s, me, ch);
  const tags = [today ? '오늘만' : null, o.talk ? '자유 대화' : null, (o.ask || o.asks) ? '고를 거리 있음' : null, o.invite ? '상대가 받아야 함' : hoursText(o), o.cost ? `${fmtG(o.cost)} G` : null, o.stat ? checkLabel(o) : null, o.open && o.sleep == null ? openText(o) : null].filter(Boolean);
  return el('button', { type: 'button', class: `day-opt${today ? ' today' : ''}`, disabled: Boolean(why), on: { click: () => { act({ type: 'daily', id: o.id }); if (o.talk) setTimeout(() => goTab('story'), 150); } } },
    el('span', { class: 'do-label' }, fillText(o.label, s, me)),
    el('span', { class: 'do-tags' }, tags.map((t, i) => el('span', { class: `ck${today && i === 0 ? ' today' : ''}` }, t))),
    o.desc ? el('span', { class: 'do-desc' }, fillText(o.desc, s, me)) : null,
    why ? el('span', { class: 'do-why' }, why) : null);
}

export function dailyTab(s, me, ch, act) {
  const p = s.players[me];
  const q = s.players[other(me)];
  const node = hubNode(ch, p);
  const ck = clockLabel(p.clock);
  dui.rerender = () => { const box = $('tab-daily'); if (box) put(box, dailyTab(s, me, ch, act)); };
  const head = el('div', { class: 'daily-head' },
    el('h2', {}, '일상'),
    el('div', { class: 'daily-clock' }, `${ck.date} · ${ck.time}`),
    !q.dead ? el('div', { class: 'hint' }, `${q.char.name}의 시간: ${hm(q.clock)} (시간은 사람마다 따로 흐른다)`) : null);
  if (p.hub?.back && p.stage !== 'hub') {
    return el('div', { class: 'panel daily' }, head,
      el('p', {}, '지금 누군가를 만나 이야기하는 중이다. 스토리 화면에서 대사칸의 ‘대사’로 대화하고, 대화 끝에 ‘인사하고 돌아선다’를 누르면 일상으로 돌아온다.'),
      el('button', { type: 'button', class: 'primary', on: { click: () => goTab('story') } }, '대화 화면으로'));
  }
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
  out.push(roomCard(s, me, act));
  // 초대 · 방문 · 게이트 동행
  const inv = s.invite;
  if (inv) {
    const host = s.players[inv.from];
    if (inv.ans == null && inv.from !== me) {
      out.push(inviteCard(inv, host, s, me, ch, act));
      return el('div', { class: 'panel daily' }, out);
    }
    if (inv.ans == null && inv.from === me) {
      const wait = { visit: `초인종을 눌렀다. 문 너머의 기척을 기다린다…`, gate: `${q.char.name}의 답을 기다리는 중… (게이트 전조는 오래 기다려 주지 않는다)` }[inv.kind] || `${q.char.name}의 답을 기다리는 중…`;
      out.push(el('div', { class: `invite-card mine${inv.kind === 'visit' ? ' door' : ''}` }, el('p', {}, wait),
        el('button', { type: 'button', on: { click: () => act({ type: 'inv-cancel' }) } }, inv.kind === 'visit' ? '돌아선다' : '취소')));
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
    const live = s.auctionLive;
    const stuck = live?.state === 'run' && live.roles.includes(me);
    out.push(el('div', { class: 'row' }, el('button', { type: 'button', class: 'primary', disabled: Boolean(p.hub.busy) || stuck, title: stuck ? '경매가 끝나야 자리를 뜰 수 있다' : '', on: { click: () => act({ type: 'leave' }) } }, stuck ? '경매가 끝날 때까지 자리를 지킨다' : '나간다')));
    return el('div', { class: 'panel daily' }, out);
  }
  if (p.hub?.res) out.push(resultBox(p.hub.res, s, me, act, {}));
  if (p.hub?.busy || p.hub?.res?.ask) return el('div', { class: 'panel daily' }, out);
  // 먼저 다음 날로 넘어왔다: 상대가 그날을 마칠 때까지 기다린다
  const qHub = !q.dead && q.hub && (q.stage === 'hub' ? q.at : q.hub.back) === p.at;
  if (p.hub?.turnDone && qHub && p.clock.day > q.clock.day) {
    const what = q.hub.back ? `${q.char.name}은(는) 누군가와 이야기하는 중이다` : q.hub.place ? `${q.char.name}은(는) 아직 ${q.hub.place.id === 'dept' ? '백화점' : q.hub.place.id === 'smith' ? '대장간' : '경매장'}에 있다` : `${q.char.name}이(가) 아직 무엇을 할지 고르는 중이다`;
    out.push(el('div', { class: 'wait-card' },
      el('div', { class: 'ic-head' }, '다음 날을 기다리는 중'),
      el('p', {}, `먼저 다음 날로 넘어왔다. ${what}. ${q.char.name}도 그날을 마치고 넘어오면 다시 움직일 수 있다.`),
      el('p', { class: 'hint' }, `내 시간 ${hm(p.clock)} · ${q.char.name}의 시간 ${hm(q.clock)}. 그동안 아이템·상점·메모는 쓸 수 있고, 찾아오면 문을 열어 줄 수도 있다.`)));
    return el('div', { class: 'panel daily' }, out);
  }
  out.push(newsPanel(s, me, ch));
  out.push(mapView(s, me, ch, node, act));
  return el('div', { class: 'panel daily' }, out);
}

// ---------- 오늘의 신문 · 세계 정세 ----------
// 접어 두면 머리기사 한 줄만 보인다
const NEWS_KIND = { main: '속보', world: '국제', life: '생활·경제', sns: '화제' };
const TOWER_ORDER = 7;
function newsPanel(s, me, ch) {
  const p = s.players[me];
  const N = ch.news;
  if (!N) return null;
  const ids = s.news?.days?.[`${p.at}:${p.clock.day}`] || [];
  const items = ids.map((id) => N.items.find((x) => x.id === id)).filter(Boolean);
  const world = (N.world || []).map((w) => {
    const ctx = ctxFor(s, me);
    const rows = (w.rows || []).filter((r) => meets(r.if, ctx) && (r.from == null || p.clock.day >= r.from));
    return rows.length ? { ...w, now: rows.at(-1), fresh: rows.length > 1 } : null;
  }).filter(Boolean);
  if (!items.length && !world.length) return null;
  const tab = dui.newsTab || null;
  const tog = (k) => { dui.newsTab = dui.newsTab === k ? null : k; dui.rerender?.(); };
  const head = items[0];
  const bar = el('div', { class: 'np-bar' },
    el('button', { type: 'button', class: `np-tab${tab === 'news' ? ' on' : ''}`, 'aria-expanded': tab === 'news' ? 'true' : 'false', on: { click: () => tog('news') } }, `오늘의 신문${items.length ? ` ${items.length}` : ''}`),
    el('button', { type: 'button', class: `np-tab${tab === 'world' ? ' on' : ''}`, 'aria-expanded': tab === 'world' ? 'true' : 'false', on: { click: () => tog('world') } }, '세계 정세'),
    !tab && head ? el('span', { class: 'np-ticker' }, fillText(head.head, s, me)) : null);
  let body = null;
  if (tab === 'news') {
    body = el('div', { class: 'np-list' }, items.length ? items.map((x) => el('article', { class: `np-item k-${x.kind}` },
      el('p', { class: 'np-meta' }, el('span', { class: 'np-kind' }, x.tag || NEWS_KIND[x.kind] || ''), x.by || ''),
      el('h4', {}, fillText(x.head, s, me)),
      (x.body || []).map((t) => el('p', {}, fillText(t, s, me))))) : el('p', { class: 'hint' }, '오늘은 새로 실린 기사가 없다.'));
  } else if (tab === 'world') {
    const towers = world.filter((w) => w.kind === 'tower').sort((a, b) => (b.now.floor || 0) - (a.now.floor || 0)).slice(0, TOWER_ORDER);
    const rest = world.filter((w) => w.kind !== 'tower');
    body = el('div', { class: 'np-world' },
      el('div', { class: 'wt-grid' }, towers.map((w) => el('div', { class: `wt-row${w.home ? ' home' : ''}` },
        el('b', { class: 'wt-name' }, w.name), el('span', { class: 'wt-floor' }, w.now.floor ? `${w.now.floor}층` : '동결'),
        el('span', { class: 'wt-s' }, w.now.s != null ? `S급 ${w.now.s}` : ''), el('span', { class: 'wt-line' }, fillText(w.now.line, s, me))))),
      rest.length ? el('div', { class: 'wo-list' }, rest.map((w) => el('p', {}, el('b', {}, w.name), ` ${fillText(w.now.line, s, me)}`))) : null);
  }
  return el('section', { class: `news-panel${tab ? ' open' : ''}`, 'aria-label': '신문과 세계 정세' }, bar, body);
}

// 초대받은 쪽: 집 초대 · 대련 · 문 앞 방문 · 게이트 동행
function inviteCard(inv, host, s, me, ch, act) {
  const ev = inv.kind === 'gate' ? (ch.gateEvents?.list || []).find((x) => x.id === inv.gate) : null;
  const text = {
    spar: [`대련 신청`, `${host.char.name}이(가) 관리국 훈련장에서 대련하자고 한다. 아무도 죽지 않고, 쓰러지면 끝이다.`, '받는다', '거절한다'],
    home: ['초대', `${host.char.name}이(가) 자기 집에 오지 않겠냐고 한다. 받으면 둘이 무엇을 할지 함께 고른다.`, '간다', '거절한다'],
    visit: ['딩동', `초인종이 울린다. 인터폰 화면에 ${host.char.name}의 얼굴이 비친다. 문을 열어 줄까?`, '문을 열어 준다', '모른 척한다'],
    gate: ['게이트 동행 요청', `${host.char.name}: ${ev ? `「${ev.label}」` : '고등급 게이트'}. 같이 가자고 한다. 받으면 바로 현장으로 가서 전투가 벌어진다 (죽지는 않지만 다칠 수 있다).`, '같이 간다', '이번엔 빠진다'],
  }[inv.kind] || ['초대', '', '받는다', '거절한다'];
  return el('div', { class: `invite-card${inv.kind === 'visit' ? ' door' : ''}${inv.kind === 'gate' ? ' gate' : ''}` },
    el('div', { class: 'ic-head' }, text[0]),
    el('p', {}, text[1]),
    ev ? el('p', { class: 'hint' }, ev.desc || '') : null,
    inv.special ? el('p', { class: 'hint' }, (ch.daily?.together || []).find((t) => t.special === inv.special)?.doorNote || '') : null,
    el('p', { class: 'hint' }, `받으면 두 사람의 시간이 늦은 쪽에 맞춰진다. (${host.char.name}: ${hm(host.clock)})`),
    el('div', { class: 'row' },
      el('button', { type: 'button', class: 'primary', on: { click: () => act({ type: 'inv-ans', yes: true }) } }, text[2]),
      el('button', { type: 'button', on: { click: () => act({ type: 'inv-ans', yes: false }) } }, text[3])));
}

// 함께 있는 자리 (우연한 만남, 집): 대사칸 '말하기'가 서로에게 들린다
function roomCard(s, me, act) {
  const rm = s.room;
  if (!rm || !rm.roles.includes(me)) return null;
  const partner = s.players[other(me)];
  const lines = rm.lines.slice(-12);
  const log = chatLog(lines, me, { cls: 'room-log', keep: 'room', empty: `아래 입력칸이나 대사칸의 ‘대사’로 말하면 ${partner.char.name}에게 들린다.` });
  // 입력칸: 다시 그려도 쓰던 말과 커서가 남는다
  const hadFocus = document.activeElement?.id === 'room-input';
  const input = el('input', { id: 'room-input', maxlength: '200', autocomplete: 'off', placeholder: `${partner.char.name}에게 말한다 (Enter)`, value: dui.roomDraft || '', on: { input: (e) => { dui.roomDraft = e.target.value; noteTyping('say', e.target.value.trim()); } } });
  const send = (e) => {
    e.preventDefault();
    const t = input.value.trim();
    if (!t) return;
    dui.roomDraft = '';
    input.value = '';
    noteTyping(null);
    act({ type: 'speak', mode: 'say', text: t });
  };
  requestAnimationFrame(() => {
    log.scrollTop = log.scrollHeight;
    if (hadFocus && input.isConnected) { input.focus(); input.setSelectionRange(input.value.length, input.value.length); }
  });
  return el('div', { class: 'room-card' },
    el('div', { class: 'ic-head' }, rm.kind === 'home' ? `${rm.label} · 함께 있다` : `${rm.label} · ${partner.char.name}과(와) 마주쳤다`),
    log,
    el('form', { class: 'room-form', on: { submit: send } }, input, el('button', { type: 'submit', class: 'primary' }, '말하기')),
    el('div', { class: 'row' },
      el('span', { class: 'hint' }, '오른쪽 대사칸의 ‘대사’로 말해도 들린다. 다른 일을 하러 가면 자리가 끝난다.'),
      el('button', { type: 'button', class: 'ghost', on: { click: () => act({ type: 'meet-end' }) } }, rm.kind === 'home' ? '이만 일어선다' : '헤어진다')));
}

// 지도: 분류(집·외출·헌터 일)를 고르면 그 핀이 밝아지고, 핀을 누르면 그곳에서 할 일이 옆에 뜬다
function mapView(s, me, ch, node, act) {
  const p = s.players[me];
  const q = s.players[other(me)];
  const ctx = ctxFor(s, me);
  const opts = hubOptions(ch, node, { meets: (c) => meets(c, ctx) }, p);
  const extraIds = new Set((node.extra || []).map((o) => o.id));
  const map = mapOf(ch, node);
  const spots = map.spots || {};
  const day = p.clock.day;
  const ev = node.map || node.noGates ? null : gateEventOf(ch, day, s.gatesClosed);
  const evOk = ev && canFloor(p.char.grade, ev.minGrade || 'B');
  // 활동을 자리별로 모은다
  const bySpot = {};
  for (const o of opts) (bySpot[spotOf(ch, o, p, q, node)] ||= []).push(o);
  const homeWord = node.map ? '방' : '집';   // 서울 밖에서는 숙소라 ‘방’으로 부른다
  const myHome = map.homes?.[p.charId];
  const theirHome = map.homes?.[q.charId];
  const catOf = (id) => (id === myHome || id === theirHome ? 'home' : spots[id]?.cat || 'out');
  const pins = Object.entries(spots).filter(([id, sp]) => sp.cat === 'story' || bySpot[id]?.length || id === myHome);
  if (!dui.spot || (!bySpot[dui.spot] && dui.spot !== 'gate' && dui.spot !== 'tower' && dui.spot !== myHome)) dui.spot = null;
  if (dui.spot === 'gate' && !evOk) dui.spot = null;
  const pick = (id, cat) => { dui.spot = id; if (cat && cat !== 'story') dui.cat = cat; dui.rerender?.(); };

  const canvas = el('div', { class: 'map-canvas' });
  canvas.innerHTML = MAP_SVGS[node.map] || ch.maps?.[node.map]?.svg || MAP_SVG;
  const pos = (x, y) => `left:${x}%;top:${(y / 62) * 100}%`;
  // 지도 가장자리 핀은 이름표가 안쪽으로 펼쳐지게 (잘리지 않게)
  const edge = (x) => (x < 22 ? ' edge-l' : x > 78 ? ' edge-r' : '');
  for (const [id, sp] of pins) {
    const cat = catOf(id);
    const list = bySpot[id] || [];
    const openNow = list.some((o) => !whyNot(o, s, me, ch));
    const today = list.some((o) => extraIds.has(o.id));
    const name = id === myHome ? `${sp.name} (내 ${homeWord})` : id === theirHome ? `${sp.name} (${q.char.name}의 ${homeWord})` : sp.name;
    canvas.append(el('button', {
      type: 'button', class: `pin ${sp.cat === 'story' ? 'story' : cat}${cat === dui.cat || sp.cat === 'story' ? ' lit' : ' dim'}${dui.spot === id ? ' on' : ''}${openNow ? '' : ' shut'}${today ? ' today' : ''}${edge(sp.x)}`,
      style: pos(sp.x, sp.y), title: sp.desc || name, 'aria-label': name,
      on: { click: () => pick(id, cat) },
    }, el('span', { class: 'pin-dot' }, PIN_MARK[sp.cat === 'story' ? 'story' : cat] || '●'), el('span', { class: 'pin-label' }, name), today ? el('span', { class: 'pin-new' }, '오늘') : null));
  }
  if (evOk) {
    const sp = spots[ev.spot] || { x: ev.x ?? 60, y: ev.y ?? 44 };
    canvas.append(el('button', {
      type: 'button', class: `pin gate lit${dui.spot === 'gate' ? ' on' : ''}${p.gateDone?.[day] || s.gatesClosed?.[ev.id] ? ' shut' : ''}${edge(ev.x ?? sp.x + 3)}`, style: pos(ev.x ?? sp.x + 3, ev.y ?? sp.y + 3),
      'aria-label': ev.label, on: { click: () => pick('gate', 'work') },
    }, el('span', { class: 'pin-dot' }, PIN_MARK.gate), el('span', { class: 'pin-label' }, `${ev.grade}급 게이트`)));
  }
  // 분류 탭
  const tabs = el('div', { class: 'map-cats', role: 'tablist' }, CATS.map(([k, label]) => el('button', {
    type: 'button', role: 'tab', class: dui.cat === k ? 'on' : '', 'aria-selected': dui.cat === k ? 'true' : 'false',
    on: { click: () => { dui.cat = k; dui.spot = null; dui.rerender?.(); } },
  }, label)));

  // 오늘의 소식: 그날만 있는 일, 고등급 게이트, 바뀐 목록
  const news = [];
  if (evOk) news.push(el('button', { type: 'button', class: 'news gate', on: { click: () => pick('gate', 'work') } }, `⚠ ${ev.news || `${ev.place || '시내'}에 ${ev.grade}급 게이트 전조. 관리국이 고등급 헌터를 찾는다.`}`));
  for (const o of opts.filter((x) => extraIds.has(x.id))) news.push(el('button', { type: 'button', class: 'news', on: { click: () => pick(spotOf(ch, o, p, q, node), catOf(spotOf(ch, o, p, q, node))) } }, `오늘만 · ${fillText(o.label, s, me)}`));
  const rotNote = Object.keys(ch.daily?.rotate || {}).length ? el('p', { class: 'hint map-note' }, '가게와 일거리는 날마다 조금씩 바뀐다. 오늘 없는 곳은 내일 열지도 모른다.') : null;

  // 옆 칸: 고른 곳에서 할 일
  let side;
  if (dui.spot === 'gate' && evOk) side = gateCard(ev, s, me, ch, act);
  else if (dui.spot && spots[dui.spot]?.cat === 'story') {
    // 이야기 장소(대합실 등)에도 그날 할 일이 있으면 먼저 보여 주고, 이야기 진행은 그 아래에
    const list = (bySpot[dui.spot] || []).slice().sort((a, b) => (extraIds.has(b.id) ? 1 : 0) - (extraIds.has(a.id) ? 1 : 0));
    side = el('div', { class: 'map-side' }, el('h3', {}, spots[dui.spot].name), el('p', { class: 'hint' }, spots[dui.spot].desc || ''),
      list.length ? el('div', { class: 'day-opts one' }, list.map((o) => optBtn(o, s, me, ch, act, { today: extraIds.has(o.id) }))) : null,
      list.length ? el('p', { class: 'hint dh' }, '할 일을 마쳤으면 이야기를 이어 간다') : null,
      hubGoCard(s, me, ch, act, { compact: true, bare: true }));
  }
  else if (dui.spot) {
    const sp = spots[dui.spot] || { name: dui.spot };
    const list = (bySpot[dui.spot] || []).slice().sort((a, b) => (extraIds.has(b.id) ? 1 : 0) - (extraIds.has(a.id) ? 1 : 0));
    const label = dui.spot === myHome ? `${sp.name} · 내 ${homeWord}` : dui.spot === theirHome ? `${sp.name} · ${q.char.name}의 ${homeWord}` : sp.name;
    side = el('div', { class: 'map-side' }, el('h3', {}, label), sp.desc ? el('p', { class: 'hint' }, sp.desc) : null,
      list.length ? el('div', { class: 'day-opts one' }, list.map((o) => optBtn(o, s, me, ch, act, { today: extraIds.has(o.id) }))) : el('p', { class: 'hint' }, '지금은 이곳에서 할 일이 없다.'),
      el('button', { type: 'button', class: 'ghost back', on: { click: () => { dui.spot = null; dui.rerender?.(); } } }, '← 지도로'));
  } else {
    const here = pins.filter(([id, sp]) => sp.cat !== 'story' && catOf(id) === dui.cat);
    side = el('div', { class: 'map-side' }, el('h3', {}, `${CATS.find(([k]) => k === dui.cat)?.[1]} · 어디로 갈까`),
      el('p', { class: 'hint' }, `${partOf(p.clock.hour) === 'night' ? '밤이다. 문을 닫은 곳이 많다. ' : ''}고르면 그만큼 시간이 흐른다. 같은 날 같은 곳에 시간이 겹치면 ${q.char.name}과(와) 마주칠 수도 있다.`),
      el('div', { class: 'spot-list' }, here.map(([id, sp]) => {
        const list = bySpot[id] || [];
        const n = list.filter((o) => !whyNot(o, s, me, ch)).length;
        const name = id === myHome ? `${sp.name} · 내 ${homeWord}` : id === theirHome ? `${sp.name} · ${q.char.name}의 ${homeWord}` : sp.name;
        return el('button', { type: 'button', class: `spot-btn${n ? '' : ' shut'}`, on: { click: () => pick(id) } },
          el('b', {}, name), el('span', { class: 'ck' }, n ? `할 일 ${n}` : '지금은 닫힘'));
      }), dui.cat === 'work' && evOk ? el('button', { type: 'button', class: 'spot-btn gate', on: { click: () => pick('gate', 'work') } }, el('b', {}, `${ev.grade}급 게이트 · ${ev.place || ''}`), el('span', { class: 'ck' }, p.gateDone?.[day] || s.gatesClosed?.[ev.id] ? '닫힘' : '긴급')) : null));
  }
  return el('div', { class: 'map-wrap' }, tabs, news.length ? el('div', { class: 'map-news' }, news) : null,
    el('div', { class: 'map-body' }, canvas, side), rotNote);
}

// 고등급 게이트 카드: 혼자 가면 판정으로, 같이 가면 실제 전투로
function gateCard(ev, s, me, ch, act) {
  const p = s.players[me];
  const q = s.players[other(me)];
  const closedBy = s.gatesClosed?.[ev.id] != null && !p.gateDone?.[p.clock.day];
  const done = p.gateDone?.[p.clock.day] || closedBy;
  const open = isOpen(ev, p.clock.hour);
  const partnerOk = !q.dead && q.stage === 'hub' && q.at === p.at && !q.hub?.forced && !q.hub?.place && !q.hub?.busy && !s.invite && canFloor(q.char.grade, ev.partnerMin || 'E');
  return el('div', { class: 'map-side gate-card' },
    el('div', { class: 'gate-head' }, el('span', { class: `gate-grade g${ev.grade}` }, `${ev.grade}급`), el('h3', {}, ev.label)),
    el('p', {}, ev.desc || ''),
    el('p', { class: 'hint' }, [ev.place, `${ev.hours ?? 3}시간`, ev.stat ? `혼자 가면 ${checkLabel(ev)}` : null, open ? null : `지금은 출입 통제 (${openText(ev)})`].filter(Boolean).join(' · ')),
    done ? el('p', { class: 'status-line' }, closedBy ? `${q.char.name}이(가) 이미 이 게이트를 닫았다.` : '오늘은 이미 게이트에 다녀왔다.') : el('div', { class: 'row' },
      el('button', { type: 'button', class: 'primary', disabled: !open, on: { click: () => act({ type: 'gate', mode: 'solo' }) } }, '혼자 간다'),
      el('button', { type: 'button', disabled: !open || !partnerOk, title: partnerOk ? '상대가 받으면 함께 들어가 실제로 싸운다' : `${q.char.name}은(는) 지금 올 수 없다`, on: { click: () => act({ type: 'gate', mode: 'call' }) } }, `${q.char.name}에게 같이 가자고 한다`)),
    el('p', { class: 'hint' }, '같이 가면 둘이 실제 전투를 치른다. 죽지는 않지만, 크게 다치면 컨디션이 나빠진다. 혼자 가면 판정 한 번으로 결판이 난다.'),
    el('button', { type: 'button', class: 'ghost back', on: { click: () => { dui.spot = null; dui.rerender?.(); } } }, '← 지도로'));
}

function resultBox(res, s, me, act, { urgent = false, keep = false } = {}) {
  if (!res) return null;
  if (res.pending) return el('div', { class: 'roll-box' }, rollView({ pending: true }, s, me));
  const p = s.players[me];
  // 결과 뒤에 한 번 더 고를 거리
  const ask = res.ask ? el('div', { class: 'day-ask' },
    el('p', { class: 'ask-q' }, res.ask.q),
    el('div', { class: 'ask-opts' }, res.ask.opts.map((o) => el('button', { type: 'button', class: 'choice', disabled: Boolean(p.hub?.busy), on: { click: () => act({ type: 'daily-ask', pick: o.id }) } }, o.label)))) : null;
  // 고른 것이 여러 번 이어지면 (고를 거리 → 다음 고를 거리) 지나온 걸음을 차례로 보여 준다
  const steps = res.trail?.length ? res.trail : res.after ? [{ picked: res.picked, ...res.after }] : [];
  const after = steps.map((st) => el('div', { class: 'day-after' },
    el('p', { class: 'ask-picked' }, `▶ ${st.picked || ''}`),
    el('div', { class: 'roll-box' }, rollView({ roll: st.roll, lines: st.lines, fx: st.fx }, s, me, undefined, { label: false }))));
  return el('div', { class: `day-res${urgent ? ' urgent' : ''}` },
    el('div', { class: 'ic-head' }, res.label || ''),
    el('div', { class: 'roll-box' }, rollView({ roll: res.roll, lines: res.lines, fx: res.fx }, s, me, undefined, { label: false })),
    ...after, ask,
    urgent || keep || res.ask ? null : el('button', { type: 'button', on: { click: () => act({ type: 'res-close' }) } }, '확인'));
}

function togetherPanel(s, me, ch, act) {
  const inv = s.invite;
  const hostRole = inv.homeOf || inv.from;
  const host = s.players[hostRole];
  const mine = inv.picks?.[me];
  const theirs = inv.picks?.[other(me)];
  const partner = s.players[other(me)];
  const box = el('div', { class: 'invite-card together' },
    el('div', { class: 'ic-head' }, `${host.char.name}의 집`),
    el('p', {}, hostRole === me ? `${partner.char.name}이(가) 집에 들어왔다. 둘이 무엇을 할까.` : `${host.char.name}의 집에 들어왔다. 둘이 무엇을 할까.`),
    el('p', { class: 'hint' }, `둘 다 고르면 시작한다. 의견이 갈리면 집주인(${host.char.name}) 뜻대로 한다. 고르는 동안에도 대사칸의 ‘대사’는 서로에게 들린다.`));
  if (inv.stage === 'busy') { box.append(el('p', { class: 'status-line' }, '…')); return box; }
  // special: 그 방문에서만 고를 수 있는 함께 할 일 (맨 앞에)
  const togs = (ch.daily?.together || []).filter((t) => (!t.only || t.only === (inv.kind === 'visit' ? 'visit' : 'home')) && (!t.special || t.special === inv.special));
  togs.sort((a, b) => Number(Boolean(b.special)) - Number(Boolean(a.special)));
  box.append(el('div', { class: 'day-opts' }, togs.map((t) => el('button', {
    type: 'button', class: `day-opt${mine === t.id ? ' picked' : ''}`, on: { click: () => act({ type: 'tog', id: t.id }) },
  }, el('span', { class: 'do-label' }, t.label, theirs === t.id ? el('span', { class: 'ck partner' }, `${partner.char.name}이(가) 고름`) : null),
  el('span', { class: 'do-tags' }, el('span', { class: 'ck' }, `${t.hours ?? 2}시간`), t.stat ? el('span', { class: 'ck' }, '행운 판정') : null),
  el('span', { class: 'do-desc' }, t.desc || '')))));
  if (mine && !theirs) box.append(el('p', { class: 'status-line' }, `${partner.char.name}이(가) 고르는 중…`));
  // 아무것도 하지 않고 이야기만 나누다 끝낼 수 있다. 누가 눌러도 바로 끝난다
  box.append(el('div', { class: 'row tog-leave' },
    el('button', { type: 'button', on: { click: () => act({ type: 'tog-leave' }) } }, hostRole === me ? '오늘은 이만하자고 한다' : '이만 일어난다'),
    el('span', { class: 'hint' }, '대사칸으로 이야기만 나누다 헤어진다. 누르면 바로 끝나요.')));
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
    // 들어올 때 한 번만: 내가 갈 수 있는 가장 높은 층을 펼쳐 둔다. 그 뒤로는 내가 닫기 전엔 안 닫힌다
    if (dui.floorsInit !== p.hub.place.t0) {
      dui.floorsInit = p.hub.place.t0;
      dui.floors = new Set();
      const top = d.floors.filter((f) => canFloor(p.char.grade, f.min)).at(-1);
      if (top) dui.floors.add(`${top.floor}`);
    }
    const withPartner = !q.dead && q.hub?.place?.id === 'dept';
    return el('div', { class: 'place dept' }, el('h3', {}, d.name), el('p', { class: 'hint' }, d.desc),
      el('p', { class: 'hint' }, `내 헌터 카드: ${p.char.grade}급.${withPartner ? ` ${q.char.name}과(와) 함께 와서 동행인으로 ${q.char.grade}급 층까지 들어갈 수 있다.` : ' 동행인은 함께 온 헌터의 등급만큼 올라갈 수 있다.'}`),
      d.floors.map((f) => {
        const ok = canFloor(p.char.grade, f.min) || (withPartner && canFloor(q.char.grade, f.min));
        const key = `${f.floor}`;
        const det = el('details', { class: `floor${ok ? '' : ' locked'}`, open: dui.floors.has(key) ? true : null, on: { toggle: (e) => { if (e.target.open) dui.floors.add(key); else dui.floors.delete(key); } } },
          el('summary', {}, `${f.name}`, el('span', { class: 'ck' }, `${f.min}급 이상`), ok ? null : el('span', { class: 'ck lock' }, '엘리베이터 버튼에 불이 안 들어온다')),
          el('p', { class: 'hint' }, f.desc),
          el('div', { class: 'inv-list' }, f.goods.map((x) => goodsRow(x, s, me, ch, act, { disabled: !ok }))));
        return det;
      }));
  }
  if (at === 'smith') {
    const sm = ch.smith;
    const trust = (who) => (who === 'yoon' ? smithTrust(ch, p, q) : 'ok');
    const giftable = smithGiftOf(ch, p);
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
          if (t === 'ok' && p.charId === w.trust.char) lines.push(el('p', { class: 'npc-line' }, w.trust.fav));
          else if (t === 'ok') lines.push(el('p', { class: 'npc-line' }, `${w.name}이(가) 고개를 끄덕인다. 고맙다는 얼굴이다.`));
          else if (t === 'withFav') lines.push(el('p', { class: 'npc-line' }, w.trust.withFav));
          else {
            lines.push(el('p', { class: 'npc-line' }, w.trust.refuse));
            lines.push(el('p', { class: 'hint' }, w.trust.hint || '명장은 아무 의뢰나 받지 않는다.'));
            if (giftable) lines.push(el('button', { type: 'button', on: { click: () => act({ type: 'yoon' }) } }, `「${ch.items[giftable]?.name}」을(를) 내민다`));
          }
        }
        const can = !w.picky || t;
        return el('div', { class: `smith-box${can ? '' : ' locked'}` }, head, lines,
          el('div', { class: 'inv-list' }, w.orders.map((o, i) => {
            const it = ch.items[o.item] || { name: o.item };
            const needs = Object.entries(o.needs || {});
            const have = needs.every(([k, n]) => haveItem(p, k) >= n);
            const fee = orderFee(w, o, (c) => meets(c, ctxFor(s, me)));
            return el('div', { class: 'inv-item' }, itemIcon(o.item, ch, 'inv-icon') || el('span', { class: 'inv-icon' }),
              el('div', {}, el('div', { class: 'nm' }, it.name, itemTags(it, ch)),
                el('div', { class: 'ds' }, it.equip ? el('div', { class: 'eq-fx' }, fxText(it.equip.fx)) : null,
                  `재료: ${needs.map(([k, n]) => `${ch.items[k]?.name || k} ${haveItem(p, k)}/${n}`).join(', ')} · 의뢰비 ${fmtG(fee)} G${fee < o.fee ? ` (원래 ${fmtG(o.fee)} G)` : ''} · ${o.days}일 걸림`)),
              el('div', { class: 'inv-btns' }, el('button', { type: 'button', class: 'primary', disabled: !can || !have || (p.gold ?? 0) < fee, on: { click: () => act({ type: 'order', smith: id, idx: i }) } }, '의뢰한다')));
          })));
      }));
  }
  if (at === 'auction') return auctionPanel(s, me, ch, act);
  return null;
}

// ---------- 경매장: 실시간 ----------
function auctionPanel(s, me, ch, act) {
  const p = s.players[me];
  const a0 = ch.auction;
  const day = p.clock.day;
  const lot = auctionLot(ch, day);
  const done = p.auctions?.[day];
  const it = lot ? ch.items[lot.item] || { name: lot.item } : null;
  const live = s.auctionLive && s.auctionLive.day === day && s.auctionLive.lot === lot?.item ? s.auctionLive : null;
  const seated = live?.roles.includes(me);
  const out = [el('h3', {}, a0.name), el('p', { class: 'hint' }, a0.desc)];
  if (lot) {
    out.push(el('div', { class: 'lot' }, el('div', { class: 'inv-item' }, itemIcon(lot.item, ch, 'inv-icon') || el('span', { class: 'inv-icon' }),
      el('div', {}, el('div', { class: 'nm' }, `오늘의 물건 · ${it.name}`, itemTags(it, ch), it.food?.tier === 5 ? el('span', { class: 'taste t5' }, '천상의 맛') : null),
        el('div', { class: 'ds' }, it.desc || '', it.equip ? el('div', { class: 'eq-fx' }, fxText(it.equip.fx)) : null),
        el('p', { class: 'hint' }, `${lot.lore} 시작가 ${fmtG(lot.base)} G.`)))));
  }
  if (live && seated) {
    const lead = live.leader === me ? 'me' : live.leader && s.players[live.leader] ? 'partner' : live.leader ? 'rival' : 'none';
    const leadName = live.leader ? (lead === 'me' ? `나 (${p.char.name})` : live.leaderName) : '아직 아무도';
    const callWord = live.state !== 'run' ? '' : live.call === 2 ? '둘…' : live.call === 1 ? '하나…' : '';
    const nextPrice = (n) => (live.leader ? live.price : live.price - live.step) + live.step * n;
    const log = el('div', { class: 'auc-log' }, live.log.slice(-14).map((x) => el('p', { class: `al-${x.who === 'sys' ? 'sys' : x.who === 'rival' ? 'rival' : x.who === me ? 'me' : 'partner'}` }, x.t)));
    requestAnimationFrame(() => { log.scrollTop = log.scrollHeight; });
    out.push(el('div', { class: `auc-live ${live.state}` },
      el('div', { class: 'auc-board' },
        el('div', { class: 'auc-price' }, el('span', { class: 'lbl' }, live.state === 'run' ? '현재가' : '낙찰가'), el('b', { key: `${live.price}` }, `${fmtG(live.price)} G`)),
        el('div', { class: `auc-lead ${lead}` }, el('span', { class: 'lbl' }, '최고 호가'), el('b', {}, leadName)),
        el('div', { class: 'auc-call' }, live.state === 'run'
          ? [el('span', { class: 'lbl' }, '경매사'), el('b', { class: callWord ? 'hot' : '' }, callWord || '호가 받는 중'), el('span', { class: 'auc-timer' }, Array.from({ length: 7 }, (_, i) => el('i', { class: i < live.left ? 'on' : '' })))]
          : [el('span', { class: 'lbl' }, '결과'), el('b', {}, live.sold?.to ? (live.sold.to === me ? '낙찰!' : `${s.players[live.sold.to]?.char.name || live.sold.to} 낙찰`) : '유찰')])),
      log,
      live.state === 'run' ? el('div', { class: 'auc-bids' },
        el('span', { class: 'hint' }, `호가 단위 ${fmtG(live.step)} G · 가진 돈 ${fmtG(p.gold ?? 0)} G`),
        [1, 2, 5].map((n) => el('button', { type: 'button', class: n === 1 ? 'primary' : '', disabled: live.leader === me || (p.gold ?? 0) < nextPrice(n), on: { click: () => act({ type: 'abid', n }) } },
          el('span', { class: 'bn' }, n === 1 ? '번호판을 든다' : `+${n}호가`), el('span', { class: 'bp' }, `${fmtG(nextPrice(n))} G`))),
        live.leader === me ? el('span', { class: 'status-line' }, '지금 최고가는 나다. 누가 올리는지 지켜본다.') : null) : null));
  } else if (done) {
    out.push(el('p', { class: 'status-line' }, done.won ? `오늘은 ${fmtG(done.price)} G에 낙찰받았다.` : '오늘 경매는 놓쳤다. 다음 경매를 기다리자.'));
  } else if (lot) {
    out.push(el('p', { class: 'hint' }, '번호판을 받고 앉으면 경매가 시작된다. 길드 대리인과 해외 바이어가 실시간으로 값을 올린다. 한 번 앉으면 망치가 내려칠 때까지 자리를 뜰 수 없다. 객석에 앉을 때 행운 판정을 해서, 운이 좋으면 경쟁자 주머니가 가벼워진다.'),
      el('button', { type: 'button', class: 'primary', disabled: Boolean(p.hub.busy), on: { click: () => act({ type: 'auc-start' }) } }, live ? '객석에 합류한다' : '번호판을 받고 앉는다'));
  }
  out.push(el('p', { class: 'hint' }, `경매는 사흘에 한 번 열린다. 다음 경매: ${clockLabel({ day: nextAuctionDay(ch, day), hour: 13 }).date}`));
  return el('div', { class: 'place auction' }, out);
}

// ---------- 프로필 창 ----------
const MEAL_STATUS = { divine: 'divine', feast: 'good', sick: 'bad' };
export function buffList(p, ch, s, me) {
  const out = [];
  // 컨디션: 늘 맨 앞에 (좋음·보통·나쁨)
  const ck = COND[p.cond] ? p.cond : 'normal';
  const cd = COND[ck];
  const left = ck === 'good' && p.condUntil ? ` · ${hm({ day: Math.floor(p.condUntil / 24), hour: p.condUntil % 24 })}까지` : '';
  out.push({ cond: ck, good: ck === 'good', name: `컨디션 ${cd.name}`, desc: `${cd.desc}${p.condWhy && ck !== 'normal' ? ` · 까닭: ${p.condWhy}` : ''}${left}` });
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
        hasFace(p.charId) ? el('img', { class: 'pf-face', src: faceSrc(p.charId), alt: '' }) : el('span', { class: 'known-face none' }, c.name.slice(0, 1)),
        el('div', {}, el('div', { class: 'nameplate' }, c.name, p.mainTitle ? el('span', { class: 'title-tag' }, `「${p.mainTitle}」`) : null),
          el('div', { class: 'hint' }, c.title?.startsWith(`${c.grade}급`) ? c.title : `${c.grade}급 ${POSITIONS[c.position].name} · ${c.title}`),
          el('div', { class: 'hint' }, `HP ${p.hp}/${p.maxHp} · MP ${p.mp}/${p.maxMp} · ${fmtG(p.gold ?? 0)} G`))),
      el('h3', {}, '적용 중인 효과'),
      el('div', { class: 'buffs' }, buffs.map((b) => el('div', { class: `buff ${b.cond ? `cond ${b.cond}` : b.good ? 'good' : 'bad'}` }, el('b', {}, b.name), el('span', {}, b.desc)))),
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
      }))] : el('p', { class: 'hint' }, '가진 장비가 없다. 상점, 대장간, 백화점, 경매, 고등급 게이트와 탑에서 구할 수 있다.'),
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
    el('div', { class: 'gb-head' }, g.pay ? '송금 도착!' : '선물 도착!'),
    el('div', { class: 'gb-body' }, g.pay ? `${g.from}이(가) ${g.item}를 보냈다.` : `${g.from}이(가) 「${g.item}」을(를) 보냈다.`),
    g.msg ? el('div', { class: 'gb-msg' }, `“${g.msg}”`) : null,
    el('div', { class: 'gb-foot' }, g.pay ? '가진 돈에 바로 들어왔어요 · 눌러서 닫기' : '아이템 메뉴 › 인벤토리에서 확인 · 눌러서 닫기')));
  box.hidden = false;
  box.classList.remove('go');
  void box.offsetWidth;
  box.classList.add('go');
  clearTimeout(giftPing.t);
  giftPing.t = setTimeout(() => { box.hidden = true; }, 6500);
}

