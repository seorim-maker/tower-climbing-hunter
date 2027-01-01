// 게임 화면 그리기. 상태는 방장이 보낸 것을 그대로 받아 그린다.
import { STATS, STAT_KEYS, POSITIONS, SKILL_TYPES, STAT_MAX, statName, statVal, checkBonus } from './rules.js';
import { skillOf } from './skills.js';
import { newFronts, frontClock, frontOpen, frontActs, frontHelpers } from './fronts.js';
import { newChase, readRadio, chaseLines } from './chase.js';
import { newRelic, relicLook } from './relic.js';
import { newMics, micsLines, micsAsks } from './mics.js';
import { giftsIn, splitGifts, GIFT_TAG } from './keeps.js';
import { TUG_WORD, tugCut } from './tug.js';
import { stillMul } from './still.js';
import { newSail, sailRadio, sailKnown } from './sail.js';
import { newLedger, ledgerSolved } from './ledger.js';
import { newVouch, newOath } from './vow.js';
import { DUET, DUET_FOE, BEAT_GAP, duetCut } from './duet.js';
import { recOf, recWord, recCut } from './rec.js';
import { newTea } from './tea.js';
import { newSham } from './sham.js';
import { newSign } from './sign.js';
import { ruleCut } from './rule.js';
import { bindCut, HOLES } from './bind.js';
import { newToss } from './toss.js';
import { evacCut, evacClock } from './evac.js';
import { by as pageBy } from './pages.js';
import { bookOf, downloadBook } from './keepsake.js';
import { newDials } from './dials.js';
import { POLE, poleCut, poleSeen } from './pole.js';
import { relayCut } from './relay.js';
import { newDispatch } from './dispatch.js';
import { newCross, crossCells, crossOpen } from './cross.js';
import { namesCut, nameOf, nameWords, maskWords, chosung } from './names.js';
import { ODDS_PICK, oddsCut, oddsChance } from './odds.js';
import { other, meets, ctxFor, pagesOf, sceneFor, fillText, checkLabel, hintFor, HINT_DC, assignReady, newBoard, boardHand, boardAsks, ctxUnion, ROLES, FOOD_TIERS, FOOD_MAX, HUNGRY, POUCH_MAX, SAY_MAX, allItems, haveItem, pouchCount, clockLabel, dayOptionsFor, shopFor, shopWeekOf, NPC_NAMES, AFTER_NAMES, AFTER_DESC } from './game.js';
import { Battle, cardLit, ZONES, zdist, rangeZ, OVER, SKILL_MP, BARRIER_MP, RESONANCE, resonanceOf, kitSkill, dishText, MEND_FX, BEAT_WORD } from './battle.js';
import { koFix, fmtG } from './ko.js';
import { el, $, put, itemIcon, icon, faceSrc, hasFace } from './dom.js';
import { dailyTab, hubGoCard, profileModal, buffList, itemTags, giftPing } from './ui-daily.js';
import { MEALS, fxText, equippedIds, eqFx as eqFxOf, mapOf } from './daily.js';
import { bgm } from './bgm.js';
import { SCENES, BOSSES, KEYS } from './assets.js';
import { FACES } from './cast.js';

const OUTCOME_WORD = { crit: '대성공!', success: '성공', fail: '실패', critFail: '대실패' };

// 화면 쪽에서만 쓰는 상태
const ui = { pageKey: null, page: 0, mode: null, voice: 'say', rec: 'me', drafts: {}, rerender: null, act: null };

// 장면이 속한 층(챕터) 정보
export function chapOf(ch, node) {
  return (node?.chap && ch?.chapters?.[node.chap]) || { floor: ch?.floor || '', title: ch?.title || '' };
}

export function signalOf(s, ch, role) {
  const p = s.players[role];
  if (!p || p.dead) return false;
  const node = ch?.nodes[p.at];
  return node?.signal !== false;
}

export function moodFor(s, me, ch) {
  if (s.over === 'dead') return 'elegy';
  const p = s.players[me];
  const node = sceneFor(ch?.nodes[p.at], p.charId);
  // 이야기 전투는 그 장면의 곡을 그대로 이어 간다 (앞 장면 분위기가 전투에서 식지 않게). 일상 게이트 전투는 보스 곡
  const sceneBgm = node?.type === 'battle' ? node.bgm : null;
  // 일상에서 만난 게이트 싸움은 허브마다 곡이 다르다 (bgm_plan.py GATES)
  const daily = node?.gateBgm && s.battle?.bgm === 'bgm_47_gate_rush' ? node.gateBgm : null;
  if (s.phase) return sceneBgm || daily || s.battle?.bgm || 'boss';
  if (p.stage === 'battle-intro') return sceneBgm || ch?.bosses?.[node?.boss]?.bgm || 'boss';
  if (p.stage === 'hub') {
    // 일상: 지금 있는 곳의 곡 (밤 곡이 따로 있으면 밤에는 그것). 철이 바뀌면 허브의 bgmSwap대로 갈아 낀다
    const spot = hubSpot(s, me, ch);
    const name = (dayPart(p) === 'night' && spot?.bgmNight) || spot?.bgm || node?.bgm || 'explore';
    return node?.bgmSwap?.[name] || name;
  }
  return node?.bgm || 'explore';
}

// 내 시계로 낮 / 해 질 녘 / 밤
function dayPart(p) {
  const hh = p?.clock?.hour ?? 12;
  return hh >= 6 && hh < 17 ? 'day' : hh < 19 && hh >= 17 ? 'eve' : 'night';
}

// 일상에서 지금 있는 장소 (그 장소의 배경 그림·음악을 쓴다)
function hubSpot(s, me, ch) {
  const h = s?.players?.[me]?.hub;
  const id = h?.spot;
  return id ? mapOf(ch, ch?.nodes?.[s.players[me].at])?.spots?.[id] : null;
}

// 캐릭터 두상 그림 id (데이터의 face, 없으면 이름으로)
export const faceId = (c) => (hasFace(c?.face) ? c.face : FACES[c?.name] || null);
const faceImg = (c) => el('img', { src: faceSrc(faceId(c)), alt: '', 'aria-hidden': 'true' });

export function portrait(c, size = '') {
  const f = faceId(c);
  return el('div', { class: `portrait ${size}${f ? ' has-img' : ''}`, title: c.name }, f ? faceImg(c) : (c.mark || c.name[0]));
}

// ---------- 장면 그림 (실루엣) ----------

const ARTS = {
  city: { sky: ['#3a4d8c', '#8fa0d8'], shapes: 'M0 70h8v-22h10v14h8v-30h12v38h6v-18h14v18h10v-26h8v26h12v-40h10v40h10v-16h12v16h8v-28h14v28h10V70z' },
  street: { sky: ['#2a3567', '#6f82c4'], shapes: 'M0 70v-22l14-10 14 10v22zm32 0v-30l16-12 16 12v30zm36 0v-20l12-8 12 8v20zm28 0v-34l18-12 18 12v34zm40 0v-24l14-10 14 10v24zm32 0v-18l10-6 10 6v18z' },
  archive: { sky: ['#1a2142', '#3a4d8c'], shapes: 'M10 70V20h40v50zm4-46v8h32v-8zm0 12v8h32v-8zm0 12v8h32v-8zm56 22V20h40v50zm4-46v8h32v-8zm0 12v8h32v-8zm0 12v8h32v-8zm56 22V20h40v50zm4-46v8h32v-8zm0 12v8h32v-8z' },
  gate: { sky: ['#4d63ac', '#c9d1ea'], shapes: 'M70 70V24h60v46h-8V32h-44v38zm-70 0h40v-6h10v-6h10v-6h10v18zm130 0v-18h10v6h10v6h10v6h40v6z' },
  dusk: { sky: ['#1a2142', '#8fa0d8'], shapes: 'M0 70v-14h20v-10h8v-16l6-10 6 10v16h8v10h40v-30l10-18 10 18v30h40v-10h8v-16l6-10 6 10v16h8v10h20v14z' },
  barracks: { sky: ['#2a3567', '#8fa0d8'], shapes: 'M10 70V36h60v34zm8-28v10h12V42zm24 0v10h12V42zm38 28V30l4-10 4 10v40zm20 0V30l4-10 4 10v40zm20 0V36h70v34zm10-28v10h12V42zm24 0v10h12V42z' },
  cathedral: { sky: ['#121730', '#4d63ac'], shapes: 'M40 70V40l10-14v-12l6-12 6 12v12l10 14v30zm32 0V30h56v40zm6-36v14h10V34zm34 0v14h10V34zm16 36V40l10-14v-12l6-12 6 12v12l10 14v30zM92 70V54h16v16z' },
  tower: { sky: ['#1a2142', '#8fa0d8'], shapes: 'M88 70V22l-6-6 18-14 18 14-6 6v48zm8-40v8h8v-8zM0 70v-8h70v8zm130 0v-8h70v8z' },
  river: { sky: ['#6f82c4', '#dfe5f5'], shapes: 'M0 70V62H200V70Z M0 62V50H8V44H18V62Z M22 62V40H34V62Z M38 62V48H48V62Z M52 62V36H62V62Z M70 62V46H82V62Z M96 62V2H104V62Z M110 62V34H120V62Z M124 62V44H136V62Z M140 62V40H150V62Z M154 62V50H162V62Z M166 62V42H178V62Z M182 62V48H192V62Z' },
  shop: { sky: ['#3a4d8c', '#c9a98f'], shapes: 'M0 70V66H200V70Z M0 66V40H30V66Z M170 66V36H200V66Z M40 66V30H160V66Z M60 66H80V44H60Z M100 56H140V40H100Z M34 34L46 22H154L166 34Z' },
  office: { sky: ['#4d63ac', '#c9d1ea'], shapes: 'M20 70V10H180V70Z M30 26H50V16H30Z M60 26H80V16H60Z M90 26H110V16H90Z M120 26H140V16H120Z M150 26H170V16H150Z M30 44H50V34H30Z M60 44H80V34H60Z M90 44H110V34H90Z M120 44H140V34H120Z M150 44H170V34H150Z M88 70H112V54H88Z' },
  school: { sky: ['#1a2142', '#6f7a96'], shapes: 'M0 70V66H200V70Z M10 66V34H86V66Z M18 50H30V40H18Z M38 50H50V40H38Z M58 50H70V40H58Z M114 66V34H190V66Z M122 50H134V40H122Z M142 50H154V40H142Z M162 50H174V40H162Z M86 66V22L100 10L114 22V66Z M96 30H104V22H96Z' },
  hall: { sky: ['#121730', '#3a4566'], shapes: 'M0 70V60H200V70Z M10 58V54H190V58Z M20 51V47H180V51Z M30 44V40H170V44Z M40 36V28H160V36Z M96 28V16H104V28Z' },
  smile: { sky: ['#e8a8c8', '#fbe3ee'], shapes: 'M0 70V56A10 10 0 0 1 20 56V70Z M24 70V44A14 14 0 0 1 52 44V70Z M60 70V50A40 40 0 0 1 140 50V70Z M84 40H92V32H84Z M108 40H116V32H108Z M84 52Q100 64 116 52Q100 58 84 52Z M148 70V40A12 12 0 0 1 172 40V70Z M176 70V52A10 10 0 0 1 196 52V70Z' },
  sea: { sky: ['#2a3567', '#e8c39e'], shapes: 'M0 70V62Q10 58 20 62T40 62T60 62T80 62T100 62T120 62T140 62T160 62T180 62T200 62V70Z M22 62L26 30H34L38 62Z M25 30V24H35V30Z M24 24L30 18L36 24Z M162 62L166 30H174L178 62Z M165 30V24H175V30Z M164 24L170 18L176 24Z' },
  lighthouse: { sky: ['#4d63ac', '#dfe5f5'], shapes: 'M0 70V62H70L80 70Z M200 70V64H140L130 70Z M88 70L94 20H106L112 70Z M92 20V12H108V20Z M90 12L100 4L110 12Z' },
  steppe: { sky: ['#8c2a2a', '#e8a07a'], shapes: 'M0 70V62H200V70Z M14 62L24 48L34 62Z M38 62L46 52L54 62Z M90 62C90 40 110 26 140 26C160 26 172 34 178 44L190 40L186 50C190 54 190 58 188 62Z M120 28L118 14H120L122 28Z M134 26L136 12H138L137 26Z M150 28L154 16H156L153 28Z' },
  arena: { sky: ['#2a3567', '#8fa0d8'], shapes: 'M0 70V64H200V70Z M0 58H200V52H0Z M0 46H200V40H0Z M0 34H200V30H0Z' },
  night: { sky: ['#0d1124', '#2a3567'], shapes: 'M0 70V54H200V70Z M0 50H200V48H0Z M10 54V48H12V54Z M40 54V48H42V54Z M70 54V48H72V54Z M100 54V48H102V54Z M130 54V48H132V54Z M150 54V36H176V54Z' },
};

// 픽셀 아트 장면 (img/scenes/<키>.png, 410x102). 노드의 art 키로 고른다
// 보스전 장면은 보스 그림(img/bosses/<보스 id>.png)을 먼저 쓴다
// 날씨별 하늘 아이콘 (낮 / 저녁 / 밤)
const WEATHER = {
  clear: { name: '맑음', icon: { day: '☀', eve: '◐', night: '☾' } },
  cloud: { name: '흐림', icon: { day: '☁', eve: '☁', night: '☁' } },
  rain: { name: '비', icon: { day: '☂', eve: '☂', night: '☂' } },
  cloudy: { name: '흐림', icon: { day: '☁', eve: '☁', night: '☁' } },
  overcast: { name: '흐림', icon: { day: '☁', eve: '☁', night: '☁' } },
  fog: { name: '안개', icon: { day: '≋', eve: '≋', night: '≋' } },
  wind: { name: '바람', icon: { day: '〰', eve: '〰', night: '〰' } },
  snow: { name: '눈', icon: { day: '❄', eve: '❄', night: '❄' } },
  tower: { name: '탑 안', icon: { day: '◈', eve: '◈', night: '◈' } },
};
// 환경이 열악한 곳: 주머니 속 물건만 쓸 수 있다
export function isHarsh(s, me, ch) {
  const node = ch.nodes[s.players[me].at];
  // 일상(hub)은 탑 안 챕터에 붙어 있어도 언제나 일상이다: 아이템·상점을 막지 않는다
  if (node?.type === 'hub' || s.players[me].stage === 'hub') return false;
  return Boolean(node?.harsh ?? chapOf(ch, node)?.harsh);
}
function usableItems(s, me, ch) {
  const p = s.players[me];
  return Object.entries(isHarsh(s, me, ch) ? (p.pouch || {}) : allItems(p)).filter(([, n]) => n > 0);
}
// 내가 말을 보낸 뒤, 화면에 내 마지막 말이 보이도록 스크롤한다 (동료의 말에는 움직이지 않는다)
function markSend() {
  ui.sendMark = { at: Date.now(), n: document.querySelectorAll('[data-mine]').length };
}
export function scrollToMine() {
  const m = ui.sendMark;
  if (!m) return;
  if (Date.now() - m.at > 6000) { ui.sendMark = null; return; }
  const all = document.querySelectorAll('[data-mine]');
  if (all.length <= m.n) return;
  ui.sendMark = null;
  const last = all[all.length - 1];
  requestAnimationFrame(() => last.scrollIntoView({ block: 'nearest' }));
}
function spotArt(bg, part) {
  if (!bg) return null;
  const dir = bg.slice(0, bg.lastIndexOf('/') + 1), base = bg.slice(dir.length).replace(/_day$/, '');
  const want = { eve: ['_dusk', '_night'], night: ['_night', '_dusk'] }[part] || [];
  const found = want.map((x) => base + x).find((n) => SCENES.has(n));
  return found ? dir + found : bg;
}
function sceneArt(node) {
  return SCENES.has(node?.art) || KEYS.has(node?.art) ? node.art : null;
}
// 말하는 사람 이름 → 두상 그림 (img/portraits/<id>.png)
// 이야기 변수 이름 (결과 표시용). '_'로 시작하는 변수는 숨긴다
const VAR_OWNER = { rep: 'taeha', mask: 'hanryeong' };
const VAR_NAMES = { rep: '평판', mask: '의심', memory: '기억', note: '각주', debt: '빚', china: '중국 우호도' };
export { FACES };
const face = (who, cls = 'face', id = null) => id || FACES[who] ? el('img', { class: cls, src: faceSrc(id || FACES[who]), alt: '', 'aria-hidden': 'true' }) : null;
// 잡담 한 줄: 두 플레이어끼리만 보는 말. 이야기 속 대사와 헷갈리지 않게 따옴표 없이 다른 색으로
const oocLine = (x, mine) => el('p', { class: `ooc${mine ? ' me' : ''}`, 'data-mine': mine ? '1' : null }, face(x.who, 'tl-face'),
  el('span', { class: 'bubble' }, el('span', { class: 'who' }, `${x.who} · 잡담`), x.t, editTail(x, mine, 'ooc')));
// 말풍선 끝: 고친 말에는 ‘수정됨’, 내가 쓴 말에는 고치기 단추
const editTail = (x, mine, mode) => [
  x.ed ? el('small', { class: 'ed-mark' }, '수정됨') : null,
  mine && x.lid ? el('button', { type: 'button', class: 'line-edit', title: '고치기', on: { click: (e) => { e.stopPropagation(); startLineEdit(x, mode); } } }, icon('pencil', '고치기')) : null,
];
// 두 사람이 나눈 말: NPC 대화창처럼 두상 + 말풍선 (내 말은 오른쪽)
export function chatLog(list, me, { cls = '', empty = null, keep = null } = {}) {
  const box = el('div', { class: `talk-log chat-log ${cls}`, 'data-keep': keep, 'data-stick': keep ? '1' : null });
  if (!list.length && empty) box.append(el('p', { class: 'act' }, empty));
  for (const x of list) {
    const mine = x.role === me || x.mine;
    if (x.think) {
      box.append(el('p', { class: `think${mine ? ' me' : ''}`, 'data-mine': mine ? '1' : null }, face(x.who, 'tl-face'),
        el('span', { class: 'bubble' }, el('span', { class: 'who' }, `${x.who} (생각)`), x.t, editTail(x, mine, 'think'))));
      continue;
    }
    box.append(el('p', { class: mine ? 'me' : '', 'data-mine': mine ? '1' : null }, face(x.who, 'tl-face'),
      el('span', { class: 'bubble' }, el('span', { class: 'who' }, x.alone ? `${x.who} (혼잣말)` : x.who), `“${String(x.t).replace(/^[“"]|[”"]$/g, '')}”`, editTail(x, mine, 'say'))));
  }
  return box;
}


function plate(node, ch, s, me) {
  const art = ARTS[node?.art] || ARTS.dusk;
  const box = $('plate');
  const bossImg = ch.bosses?.[node?.boss]?.img || node?.boss;
  const boss = node?.type === 'battle' && (BOSSES.has(bossImg) || KEYS.has(bossImg));
  // 일상은 사람마다 시간이 다르다: 내 시계에 맞춰 낮 시장 / 해 질 녘 옥상 / 밤 집
  const part = dayPart(s?.players?.[me]);
  const hubArt = node?.type === 'hub' && !SCENES.has(node?.art) ? (node.hubArt?.[part] || { day: 'seoul_spring', eve: 'seoul_spring_dusk', night: 'seoul_spring_night' }[part]) : null;
  // 일상에서 다녀온 장소의 그림: 저녁·밤 그림이 따로 있으면(이름_dusk, 이름_night) 내 시계에 맞춰 고른다
  const spotBg = node?.type === 'hub' ? spotArt(hubSpot(s, me, ch)?.bg, part) : null;
  const bgName = spotBg || node?.bgBy?.[s?.players?.[me]?.charId] || node?.bg;
  const bgFile = bgName ? `${bgName}${/\.png$/.test(bgName) ? '' : '.png'}` : null;
  const scene = boss || bgFile ? null : hubArt || sceneArt(node);
  const px = boss || !!scene || !!bgFile;
  // 가장 중요한 장면은 같은 이름의 큰 그림(img/keys)이 있으면 그것을 크게 보여 준다
  const name = bgFile ? null : boss ? ch.bosses?.[node.boss]?.img || node.boss : scene;
  const key = KEYS.has(name);
  box.classList.toggle('has-px', px);
  box.classList.toggle('key', key);
  if (key) box.innerHTML = `<img class="px-art" src="img/keys/${name}.png" alt="" aria-hidden="true">`;
  else if (px) box.innerHTML = `<img class="px-art" src="${bgFile || (boss ? `img/bosses/${ch.bosses?.[node.boss]?.img || node.boss}.png` : `img/scenes/${scene}.png`)}" alt="" aria-hidden="true">`;
  else box.innerHTML = `<svg viewBox="0 0 200 70" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${art.sky[0]}"/><stop offset="1" stop-color="${art.sky[1]}"/></linearGradient></defs><rect width="200" height="70" fill="url(#sky)"/><path d="${art.shapes}" fill="#121730" opacity="0.92"/></svg>`;
  box.append(el('div', { class: 'pl-text' },
    el('div', { class: 'pl-floor' }, (() => { const c = chapOf(ch, node); return c.kind === 'epilogue' ? `에필로그 · ${c.title}` : c.kind === 'prologue' ? `프롤로그 · ${c.title}` : c.kind === 'interlude' ? `막간 · ${c.title}` : `${c.floor} · ${c.title}`; })()),
    el('div', { class: 'pl-place' }, node?.place || '')));
  if (!signalOf(s, ch, me)) box.append(el('div', { class: 'pl-signal' }, '신호 없음'));
}

// ---------- 스크롤 유지 ----------
// 다시 그려도 내가 보던 자리를 지킨다. data-keep 이 붙은 상자는 같은 이름끼리 위치를 옮겨 주고,
// data-stick 상자는 맨 아래를 보고 있었을 때만 새 글을 따라 내려간다.
export function keepScroll(root = document) {
  const saved = {};
  for (const n of root.querySelectorAll('[data-keep]')) {
    saved[n.dataset.keep] = { top: n.scrollTop, bottom: n.scrollTop + n.clientHeight >= n.scrollHeight - 24 };
  }
  return () => {
    for (const n of root.querySelectorAll('[data-keep]')) {
      const v = saved[n.dataset.keep];
      if (!v) { if (n.dataset.stick) n.scrollTop = n.scrollHeight; continue; }
      n.scrollTop = n.dataset.stick && v.bottom ? n.scrollHeight : v.top;
    }
  };
}

// ---------- 공통 조각 ----------

// 22차 Part 2: 거짓 알림은 끝의 마침표가 떨린다
function alertText(t, shaky) {
  const txt = String(t);
  if (!shaky || !txt.endsWith('.')) return [txt];
  return [txt.slice(0, -1), el('span', { class: 'shaky-dot' }, '.')];
}

function line(item, s, me) {
  if (typeof item === 'string') {
    if (item.startsWith('※')) return el('p', { class: 'note' }, item.slice(1).trim());
    // 결과 안의 구분선(우연한 만남·돌발 앞)과 돌발 제목
    if (item === '---') return el('hr', { class: 'line-sep' });
    if (item.startsWith('⚡ 돌발')) return el('p', { class: 'surprise-head' }, fillText(item, s, me));
    return el('p', {}, fillText(item, s, me));
  }
  if (item.who === '알림') return el('p', { class: 'sys alarm' }, el('span', { class: 'who' }, '시스템 알림'), ...alertText(fillText(item.text, s, me), item.fake));
  if (item.who === '탑의 목소리') return el('p', { class: 'sys' }, el('span', { class: 'who' }, item.who), fillText(item.text, s, me));
  const f = face(item.who, 'face', item.face);
  return el('p', { class: f ? 'dlg has-face' : 'dlg' }, f, el('span', { class: 'dlg-body' }, el('span', { class: 'who' }, fillText(item.who, s, me)), el('span', { class: 'line' }, fillText(item.text, s, me))));
}

function bar(cur, max, cls = '', label = '') {
  const pct = max > 0 ? Math.max(0, Math.round((cur / max) * 100)) : 0;
  return el('div', { class: `bar ${cls}` }, el('span', { style: `width:${pct}%` }), label ? el('em', {}, label) : null);
}

// 여러 쪽짜리 본문. 마지막 쪽에서만 bottom(선택지 등)을 보여 준다.
function storyPages(key, pages, s, me, bottom) {
  if (ui.pageKey !== key) { ui.pageKey = key; ui.page = 0; }
  const page = Math.min(ui.page, Math.max(0, pages.length - 1));
  const last = page >= pages.length - 1;
  const turn = (d) => { ui.page = Math.max(0, page + d); ui.rerender?.(); window.scrollTo(0, 0); };
  const prev = page > 0 ? el('button', { type: 'button', class: 'prev-page', on: { click: () => turn(-1) } }, `◀ 이전 쪽`) : null;
  const p = s.players[me];
  const carry = page === 0 && p.carry && p.carry.at === p.at ? el('div', { class: 'carry' },
    el('div', { class: 'carry-head' }, `방금 고른 것 · ${fillText(p.carry.label || '', s, me)}`), rollView(p.carry, s, me, undefined, { label: false })) : null;
  return [
    carry,
    el('div', { class: 'story' }, (pages[page] || []).map((x) => line(x, s, me))),
    myLines(s, me),
    last ? bottom : null,
    last ? (prev ? el('div', { class: 'more' }, prev) : null) : el('div', { class: 'more' }, prev,
      el('button', { type: 'button', class: 'next-page', on: { click: () => turn(1) } },
        el('span', { class: 'arrow' }, '▼'), ` 계속 (${page + 1}/${pages.length})`)),
  ];
}

// 이 장면에서 대사칸에 쓴 말: 내 생각과 혼잣말(나에게만 보인다), 서로 나눈 말
function myLines(s, me) {
  const p = s.players[me];
  const from = p.journal.findLastIndex((e) => e.k === 'scene');
  const j = s.joint?.node === p.at ? s.joint : null;
  const mine = p.journal.slice(from + 1).filter((e) => e.k === 'think' || (e.k === 'say' && e.alone) || (!j && !e.talk && (e.k === 'say' || e.k === 'heard')));
  if (!mine.length) return null;
  return chatLog(mine.map((e) => ({ who: e.k === 'think' || e.k === 'say' ? p.char.name : e.who, t: e.t, think: e.k === 'think', alone: e.alone, mine: e.k !== 'heard', lid: e.lid, ed: e.ed })), me, { cls: 'my-lines' });
}

// 장면 제목 + 공통/개인 표시 + 직전 장면 다시 보기
// 이야기가 시작되기 전부터 알던 사람들 (캐릭터마다 다르다). 시작 장면과 상태 창에 보인다
function knownPanel(c, open = false) {
  if (!c?.known?.length) return null;
  return el('details', { class: 'known-box', open },
    el('summary', {}, `아는 사람들 · ${c.name}이(가) 이야기 시작 전부터 알던 사이`),
    el('div', { class: 'known-list' }, c.known.map((k) => {
      const f = FACES[k.name];
      return el('div', { class: 'known-row' },
        f ? el('img', { class: 'known-face', src: `img/portraits/${f}.png`, alt: '' }) : el('span', { class: 'known-face none' }, k.name.slice(0, 1)),
        el('div', {}, el('b', {}, k.name), el('p', {}, k.rel)));
    })),
    el('p', { class: 'hint' }, '상태 창의 ‘아는 사람들’에서 언제든 다시 볼 수 있어요.'));
}

function sceneHead(node, s, me, kind) {
  const p = s.players[me];
  const idx = [];
  p.journal.forEach((e, i) => { if (e.k === 'scene') idx.push(i); });
  let prev = null;
  if (idx.length >= 2) {
    const a = idx.at(-2);
    const b = idx.at(-1);
    const entries = p.journal.slice(a, b);
    const det = el('details', { class: 'prev-scene', open: ui.prevOpen === p.at },
      el('summary', {}, `◀ 직전 장면 다시 보기`),
      el('div', { class: 'prev-body', 'data-keep': `prev:${p.at}` }, recBody(entries, true)));
    det.addEventListener('toggle', () => { ui.prevOpen = det.open ? p.at : null; });
    prev = det;
  }
  const joint = kind ?? (node.joint || node.type === 'battle');
  // 정비 알림: 다음이 탑 안이면 인벤토리가 잠기기 전에 알려 준다
  const prep = node.type !== 'hub' && !node.harsh && typeof node.prep === 'string' ? node.prep : null;
  return el('div', { class: 'scene-head' },
    el('h2', {}, node.title || ''),
    el('span', { class: `kind ${node?.type === 'hub' ? 'hub' : joint ? 'joint' : 'solo'}` }, node?.type === 'hub' ? '일상' : node?.split ? '따로 장면 · 나만 보는 화면' : node?.apart ? '같은 시각 · 다른 자리' : joint ? '함께 장면' : '개인'),
    prev,
    node.showKnown ? knownPanel(p.char, true) : null,
    node.partSave ? el('div', { class: 'prep-warn part1-export' }, el('b', {}, `Part ${node.partSave} 마감 `), '지금 상태를 파일로 받아 두면, 나중에 로비의 ‘세이브 파일로 이어서 시작’에서 다음 파트부터 이어 갈 수 있어요. ',
      el('button', { type: 'button', class: 'primary', on: { click: () => window.__exportPart1?.() } }, `Part ${node.partSave} 세이브 내보내기 (JSON)`)) : null,
    prep ? el('div', { class: 'prep-warn' }, el('b', {}, '정비 알림 '), prep, el('button', { type: 'button', class: 'ghost', on: { click: () => document.querySelector('#tabs [data-tab="inv"]')?.click() } }, '아이템 창 열기')) : null);
}

// 비밀 카드: 직접 털어놓기 전에는 「공유됨」이 붙지 않는다. 공개 버튼은 한 번 더 눌러야 실행된다 (되돌릴 수 없음)
function secretCard(sec, head = '비밀 정보 · 당신에게만', { reveal = true } = {}) {
  let btn = null;
  if (reveal && !sec.shared && ui.act) {
    btn = el('button', { type: 'button', class: 'reveal-btn', on: { click: (e) => {
      const b = e.currentTarget;
      if (b.dataset.armed) { ui.act({ type: 'reveal', id: sec.id }); return; }
      b.dataset.armed = '1';
      b.classList.add('primary');
      b.textContent = '정말 털어놓기 (상대 화면에 남고 되돌릴 수 없어요)';
    } } }, '상대에게 털어놓기 (공개)');
  }
  return el('div', { class: `secret-card${sec.shared ? ' shared' : ''}` },
    el('div', { class: 'sc-head' }, head, sec.shared ? el('span', { class: 'tag ok' }, '공유됨') : null),
    el('h3', {}, sec.title), sec.text.map((t) => el('p', {}, t)), btn);
}
function heardCard(h) {
  return el('div', { class: 'secret-card heard' }, el('div', { class: 'sc-head' }, `${h.from}이(가) 털어놓은 비밀`, el('span', { class: 'tag ok' }, '공유됨')),
    el('h3', {}, h.title), (h.text || []).map((t) => el('p', {}, t)));
}

function secretCards(p, nodeId) {
  return p.secrets.filter((x) => x.at === nodeId).map((sec) => secretCard(sec));
}

// 지능 판정으로 힌트 얻기: 장면마다 한 번. 결과는 나에게만 보인다.
// 벽이 종이인 데: 방금 소리 내어 한 말이 활자로 찍혀 있다
function wallStrip(s, me, node, ch) {
  if (!chapOf(ch, node)?.wall || node.wallOff) return null;
  const L = s.wall || [];
  return el('div', { class: 'wall-print' }, el('b', {}, '벽'), L.length ? L.map((x, i) => el('span', { class: i === L.length - 1 ? 'new' : '' }, `“${x.t}”`)) : el('span', { class: 'none' }, '아직 아무 말도 안 찍혔다.'));
}
function hintStrip(s, me, ch, act) {
  const p = s.players[me];
  const got = p.hints?.[p.at];
  if (got && !got.pending) {
    return el('div', { class: `hint-card${got.ok ? '' : ' fail'}` },
      el('div', { class: 'hc-head' }, `지능 판정 · d20 ${got.die} + 지능 보너스 ${checkBonus(got.intel)} = ${got.total} / 목표 ${got.dc} → ${got.ok ? '성공' : '실패'}`),
      got.text.map((t) => el('p', {}, t)));
  }
  const h = hintFor(ch, p.at, ctxFor(s, me));
  if (!h) return null;
  return el('div', { class: 'hint-strip' },
    el('button', { type: 'button', class: 'hint-btn', disabled: Boolean(got?.pending), on: { click: () => act({ type: 'hint' }) } },
      got?.pending ? '생각하는 중…' : `힌트 찾기 · 지능 판정 (목표 ${h.dc ?? HINT_DC})`),
    el('span', { class: 'hint' }, '장면마다 한 번. 성공하면 실마리가 떠오르고, 정답에 가까운 선택지가 생기기도 합니다.'));
}

function choiceButton(c, s, me, { mine, tags = [], onClick, disabled }) {
  const ck = checkLabel(c);
  const clue = c.if?.hintOk ? el('span', { class: 'tg clue' }, '지능 판정으로 떠오른 실마리') : null;
  return el('button', { class: `choice${mine ? ' mine' : ''}${clue ? ' clue' : ''}`, type: 'button', disabled, on: { click: onClick } },
    el('span', {}, fillText(c.label, s, me), ck ? el('span', { class: 'ck' }, ck) : null, clue, tags.map((t) => el('span', { class: 'tg' }, t))));
}

export function rollView(r, s, me, who, opts = {}) {
  if (r.pending) {
    return [el('div', { class: 'roll' }, el('div', { class: 'die rolling' }, '?'),
      el('div', {}, el('div', { class: 'verdict' }, '판정 중…'), el('div', { class: 'calc' }, '두 사람의 비밀값을 합쳐 주사위를 굴리는 중')))];
  }
  const out = [];
  const rr = r.roll;
  // 고른 선택지 문구: 누른 뒤에도 무엇을 골랐는지 결과 위에 작게 남긴다
  if (opts.label !== false && rr?.label) out.push(el('div', { class: 'picked-label' }, `▶ ${fillText(rr.label, s, me)}`));
  if (rr?.auto) out.push(el('div', { class: 'roll' }, el('div', { class: 'die crit' }, '✓'), el('div', {}, el('div', { class: 'verdict success' }, `${who ? `${who} · ` : ''}자동 성공`), el('div', { class: 'calc' }, rr.auto))));
  if (rr?.stat) {
    const calc = [`d20 ${rr.die}`, `${statName(rr.stat)} ${rr.statVal} → +${(rr.bonus ?? rr.statVal) - (rr.eq || 0)}`, rr.eq ? `장비 +${rr.eq}` : null, ...(rr.extra || []).map((x) => (x.n ? `${x.why} ${x.n > 0 ? '+' : ''}${x.n}` : x.why)), rr.help ? '도움 +3' : null, rr.force ? '강행 -4' : null].filter(Boolean).join(' · ') + ` = ${rr.total} / 목표 ${rr.dc}${rr.penalty ? ` · 강행 실패 대가 HP ${rr.penalty}` : ''}`;
    // 대성공·대실패는 한눈에 다르게
    const big = rr.outcome === 'crit' ? ' big-crit' : rr.outcome === 'critFail' ? ' big-fail' : '';
    out.push(el('div', { class: `roll${big}` },
      el('div', { class: `die${rr.die === 20 || rr.die === 1 ? ' crit' : ''}` }, String(rr.die)),
      el('div', {}, el('div', { class: `verdict ${rr.outcome}` }, `${who ? `${who} · ` : ''}${OUTCOME_WORD[rr.outcome]}`), el('div', { class: 'calc' }, calc))));
  }
  out.push(el('div', { class: 'story' }, (r.lines || []).map((x) => line(x, s, me))));
  const fx = [];
  if (r.fx?.hp) fx.push(r.fx.hp >= 99 ? 'HP 전부 회복' : `HP ${r.fx.hp > 0 ? '+' : ''}${r.fx.hp}`);
  if (r.fx?.mp) fx.push(r.fx.mp >= 99 ? 'MP 전부 회복' : `MP ${r.fx.mp > 0 ? '+' : ''}${r.fx.mp}`);
  if (r.fx?.gold) fx.push(`${r.fx.gold > 0 ? '+' : ''}${fmtG(r.fx.gold)} G`);
  if (r.fx?.food) fx.push(`포만도 ${r.fx.food > 0 ? '+' : ''}${r.fx.food}`);
  // 다른 캐릭터 몫의 게이지(강태하 평판·신한령 들킴)는 그 캐릭터 화면에만 적는다. 화면에 이름이 없는 속셈용 변수는 적지 않는다
  for (const [k, v] of Object.entries(r.fx?.vars || {})) if (v && (ui.meterNames?.[k] || VAR_NAMES[k]) && !(VAR_OWNER[k] && s?.players?.[me]?.charId && VAR_OWNER[k] !== s.players[me].charId)) fx.push(`${ui.meterNames?.[k] || VAR_NAMES[k]} ${v > 0 ? '+' : ''}${v}`);
  if (fx.length) out.push(el('div', { class: 'fx' }, fx.map((t) => el('span', {}, t))));
  // 비밀을 털어놓는 선택지: 아직 공개하지 않은 내 비밀을 여기서 바로 공개할 수 있다
  if (r.openSecrets && s?.players?.[me]) {
    const mine = s.players[me].secrets || [];
    out.push(el('div', { class: 'open-secrets' }, mine.length ? mine.map((sec) => secretCard(sec, '내 비밀')) : el('p', { class: 'hint' }, '털어놓을 비밀이 없다.')));
  }
  return out;
}

// 엔딩 뒤: 두 사람의 이야기 전체를 HTML 한 장으로 내려받는다 (비밀, 속마음, 혼잣말 포함)
function logButton(s, ch) {
  const btn = el('button', { type: 'button', class: 'primary log-dl', on: { click: async () => {
    btn.disabled = true;
    btn.textContent = '기록을 묶는 중…';
    try { const m = await import('./log-export.js'); await m.downloadLog(s, ch); } finally { btn.disabled = false; btn.textContent = '전체 기록 내려받기 (HTML)'; }
  } } }, '전체 기록 내려받기 (HTML)');
  return el('div', { class: 'log-box' }, el('p', {}, '두 사람이 본 장면, 고른 행동, 직접 쓴 말, 속마음과 혼잣말, 각자만 알던 비밀 정보까지 전부 한 장에 담았습니다. 이제는 숨길 것이 없어요.'), btn);
}

function continueBtn(label, onClick, disabled = false) {
  return el('div', { class: 'more' }, el('button', { type: 'button', class: 'go-btn', disabled, on: { click: onClick } }, el('span', { class: 'arrow' }, '▶'), ` ${label}`));
}

// 'say' 장면: 대사를 직접 쓴다
function sayBox(key, prompt, onSay, onSkip, max = SAY_MAX) {
  const ta = el('textarea', { id: 'say-input', maxlength: String(max), rows: '3', placeholder: '여기 쓴 말이 그대로 이야기에 들어갑니다. (Enter로 보내기, Shift+Enter로 줄 바꿈)' });
  ta.value = ui.drafts[key] || '';
  const count = el('span', { class: 'say-count' }, `(${ta.value.length})/(${max})`);
  ta.addEventListener('input', () => { ui.drafts[key] = ta.value; noteTyping('say', ta.value.trim()); count.textContent = `(${ta.value.length})/(${max})`; });
  const send = () => { const t = ta.value.trim(); if (!t) return; ui.drafts[key] = ''; noteTyping(null); markSend(); onSay(t); };
  // Enter로 보내고, Shift+Enter로 줄을 바꾼다
  ta.addEventListener('keydown', (e) => { if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); send(); } });
  return el('div', { class: 'say-box' },
    el('div', { class: 'hint' }, prompt),
    ta,
    el('div', { class: 'row' },
      count,
      onSkip ? el('button', { type: 'button', class: 'say-skip', on: { click: onSkip } }, '말하지 않는다') : null,
      el('button', { type: 'button', class: 'primary say-send', on: { click: send } }, '말한다')));
}

// 'naming' 장면: 두 사람이 같은 이름을 적어야 정해진다
function namingBox(node, j, s, me, act) {
  const dk = `naming:${j?.node}`;
  const mine = j?.names?.[me], theirs = j?.names?.[other(me)];
  const them = s.players[other(me)].char.name;
  const input = el('input', { id: 'name-input', maxlength: String(node.max || 10), autocomplete: 'off', placeholder: node.placeholder || '이름' });
  input.value = ui.drafts[dk] ?? mine ?? '';
  input.addEventListener('input', () => { ui.drafts[dk] = input.value; });
  const send = (e) => { e?.preventDefault(); const t = input.value.trim(); if (t) act({ type: 'name', text: t }); };
  return el('div', { class: 'code-box naming-box' },
    el('div', { class: 'hint' }, fillText(node.prompt || '이름을 적어 주세요.', s, me)),
    el('form', { on: { submit: send } }, input, el('button', { type: 'submit', class: 'primary' }, mine ? '다시 적는다' : '적는다')),
    mine ? el('p', { class: 'status-line' }, `내가 적은 이름: 「${mine}」`) : null,
    theirs ? el('p', { class: 'status-line' }, `${them}이(가) 적은 이름: 「${theirs}」 `, theirs !== mine ? el('button', { type: 'button', class: 'primary', on: { click: () => { ui.drafts[dk] = theirs; act({ type: 'name', text: theirs }); } } }, '이 이름으로 한다') : null) : el('p', { class: 'status-line' }, `${them}은(는) 아직 적지 않았다.`),
    el('p', { class: 'hint' }, '두 사람이 같은 이름을 적으면 정해집니다. 대사칸의 ‘대사’로 의논할 수 있어요.'));
}

// 'code' 장면: 답을 직접 입력한다 (답은 대개 동료 쪽에 있다)
function codeBox(node, p, s, me, act) {
  const dk = `code:${p.at}`;
  const input = el('input', { id: 'code-input', maxlength: '40', autocomplete: 'off', placeholder: node.placeholder || '답을 입력' });
  input.value = ui.drafts[dk] || '';
  input.addEventListener('input', () => { ui.drafts[dk] = input.value; });
  const send = (e) => { e?.preventDefault(); const t = input.value.trim(); if (t) { ui.drafts[dk] = ''; act({ type: 'code', text: t }); } };
  const msg = p.codeMsg;
  return el('div', { class: 'code-box' },
    el('div', { class: 'hint' }, fillText(node.prompt || '답을 입력하세요.', s, me)),
    el('form', { on: { submit: send } }, input, el('button', { type: 'submit', class: 'primary' }, '확인')),
    msg ? el('p', { class: 'code-wrong' }, `「${msg.t}」 ${msg.hint}${msg.left != null ? ` (남은 기회 ${msg.left})` : ''}`) : null);
}

function npcOf(node, ch) {
  return typeof node.npc === 'string' ? ch.npcs[node.npc] : node.npc;
}

// 문서·메모 카드 (NPC가 보여 준 것을 그대로)
export function docCard(title, lines, head = '문서') {
  return el('div', { class: 'doc-card' }, el('div', { class: 'dc-head' }, head), el('h4', {}, title), [].concat(lines || []).map((t) => el('p', {}, t)));
}

function talkPanel(st, s, me, ch, act, { exits, picks, npc }) {
  const p = s.players[me];
  const log = el('div', { class: 'talk-log', id: 'talk-log', 'data-keep': 'talk', 'data-stick': '1' });
  for (const e of st?.log || []) {
    if (e.kind === 'player') log.append(el('p', { class: e.role === me ? 'me' : '', 'data-mine': e.role === me ? '1' : null }, face(e.who, 'tl-face'), el('span', { class: 'bubble' }, el('span', { class: 'who' }, e.who), e.t)));
    else if (e.kind === 'act') log.append(el('p', { class: 'act' }, e.t));
    else if (e.kind === 'doc') log.append(docCard(e.title, e.lines || String(e.t).split('\n'), `${e.who}이(가) 보여 준 것`));
    else log.append(el('p', {}, face(e.who, 'tl-face'), el('span', { class: 'bubble' }, el('span', { class: 'who' }, e.who), fillText(e.t, s, me))));
  }
  if (st?.thinking) log.append(el('p', { class: 'typing' }, face(st.thinking, 'tl-face'), el('span', { class: 'bubble' }, el('span', { class: 'who' }, st.thinking), el('span', { class: 'dots' }, '···'))));
  if (!st?.log?.length) log.append(el('p', { class: 'act' }, `아래 대사칸에서 ‘대사’로 ${npc.name}에게 말을 걸어 보세요. 무엇을 묻고 어떻게 말하느냐에 따라 대답이 달라집니다.`));
  const items = usableItems(s, me, ch).filter(([id]) => !ch.items[id]?.equip || !Object.values(s.players[me].equip || {}).flat().includes(id));
  // 열어 둔 상태를 기억한다 (채팅이 와서 다시 그려도 닫히지 않게)
  // 보여 주기: 물건은 내 손에 남는다 / 선물하기: NPC에게 아예 준다 (좋아하는 물건이면 신뢰가 오른다)
  const gifts = items.length ? el('details', { class: 'gift-row', open: ui.giftRowOpen || null, on: { toggle: (e) => { ui.giftRowOpen = e.target.open; } } }, el('summary', {}, '물건 꺼내기 (보여 주기 · 선물하기)'),
    el('div', { class: 'gift-items' }, splitGifts(s.players[me], items, isHarsh(s, me, ch) ? 'pouch' : 'any').map(([id, n, g]) => el('span', { class: 'gift-item' }, itemIcon(id, ch), el('span', { class: 'gi-name' }, `${ch.items[id]?.name || id}${g ? ` ${GIFT_TAG}` : ''}${n > 1 ? ` ×${n}` : ''}`),
      el('button', { type: 'button', class: 'mini', on: { click: () => act({ type: 'give', item: id }) } }, '보여 주기'),
      ch.items[id]?.noGift ? null : el('button', { type: 'button', class: 'mini primary', on: { click: () => act({ type: 'npc-gift', item: id, gift: g }) } }, '선물하기'))))) : null;
  // 지능 판정에 성공하면 아직 꺼내지 않은 화제가 ‘떠오른 말’로 보인다
  const ctx = ctxFor(s, me);
  const hk = ctx.hintOk ? (npc.hintKeys || (npc.topics || []).filter((tp) => !st?.hit?.[tp.id] && meets(tp.if, ctx)).map((tp) => tp.keys[0])).slice(0, 4) : [];
  const keys = hk.length ? el('div', { class: 'hint-keys' }, el('span', {}, '떠오른 말'),
    hk.map((k) => el('button', { type: 'button', on: { click: () => { const i = $('voice-input'); if (i) { i.value = k; i.focus(); } } } }, k))) : null;
  const ex = el('div', { class: 'choices' }, exits.map((e) => {
    const tags = picks && picks[other(me)]?.choice === e.id ? ['동료가 고름'] : [];
    return choiceButton(e, s, me, { mine: picks?.[me]?.choice === e.id, tags, onClick: () => act({ type: 'exit', exit: e.id }) });
  }));
  return [log, keys, gifts, ex].filter(Boolean);
}

// 흩어지기: 각자 맡을 곳을 고른다. 동료가 맡은 곳은 비어 있지 않다고 표시된다.
function assignPanel(node, j, s, me, ctx, act, goBtn, waitNote) {
  const partner = s.players[other(me)];
  const claims = j?.claims || {};
  const mineId = claims[me];
  const theirsId = partner.dead ? null : claims[other(me)];
  const alive = ROLES.filter((r) => !s.players[r].dead);
  const slots = (node.slots || []).filter((sl) => meets(sl.if, ctx) || sl.id === theirsId);
  const cards = el('div', { class: 'assign' }, slots.map((sl) => {
    const mine = mineId === sl.id;
    const theirs = theirsId === sl.id;
    const blocked = (theirs && !sl.both && !sl.open && !mine) || !meets(sl.if, ctx);
    return el('button', { type: 'button', class: `as-slot${mine ? ' mine' : ''}${theirs ? ' theirs' : ''}`, disabled: blocked, on: { click: () => act({ type: 'claim', slot: sl.id }) } },
      el('span', { class: 'as-label' }, fillText(sl.label, s, me), sl.both ? el('span', { class: 'ck' }, '함께 가는 길') : sl.soloIf ? el('span', { class: 'ck' }, '함께, 또는 정해진 사람 혼자') : sl.open ? el('span', { class: 'ck' }, '혼자도 함께도') : null),
      sl.desc ? el('span', { class: 'as-desc' }, fillText(sl.desc, s, me)) : null,
      el('span', { class: 'as-tags' },
        mine ? el('span', { class: 'as-tag mine' }, '내가 맡음') : null,
        theirs ? el('span', { class: 'as-tag' }, `${partner.char.name}이(가) 맡음`) : null));
  }));
  const ready = assignReady(node, claims, alive, (r) => ctxFor(s, r));
  const out = [el('p', { class: 'mode-note' }, partner.dead
    ? '갈 곳을 고르세요.'
    : '흩어질 곳을 직접 정합니다. 각자 맡을 곳을 누르고, 둘 다 ‘이대로 출발’을 누르면 갈라집니다. 다시 누르면 취소돼요.'), cards];
  if (!mineId) out.push(waitNote('맡을 곳을 골라 주세요.'));
  else if (!partner.dead && !theirsId) out.push(waitNote(`${partner.char.name}이(가) 맡을 곳을 고르는 중…`));
  else if (!ready) out.push(waitNote('배치가 맞지 않는다. 함께 가는 길은 둘 다 골라야 하고, 혼자 가는 곳은 겹칠 수 없다. 혼자 맡을 수 있는 사람이 정해진 곳도 있다.'));
  if (ready) {
    out.push(goBtn('이대로 출발'));
    if (j?.done?.[other(me)] && !j?.done?.[me]) out.push(waitNote(`${partner.char.name}은(는) 이 배치로 출발할 준비가 됐다.`));
  }
  return out;
}

// 분산 지휘: 세 곳의 형편을 한눈에 보고, 이번 턴에 맡을 곳과 할 일을 고른다. 두 사람이 다 정하면 함께 굴린다
function frontsPanel(node, j, s, me, ctx, act, goBtn, waitNote) {
  const F = node.fronts;
  const cu = ctxUnion(s);
  const f = j?.f || newFronts(node, cu, meets);
  const mine = s.players[me];
  const partner = s.players[other(me)];
  const send = (op, x = {}) => act({ type: 'fronts', op, ...x });
  const name = (r) => s.players[r].char.name;
  const myPick = f.picks[me];
  const theirs = partner.dead ? null : f.picks[other(me)];
  const pips = (n, max, cls) => el('span', { class: `fr-pips ${cls}` }, Array.from({ length: max }, (_, i) => el('i', { class: i < n ? 'on' : '' })));
  const shown = f.log.filter((e) => e.turn >= Math.max(1, f.turn - 1) - (f.over ? 1 : 0));
  const sign = (e) => [e.work ? `진행 +${e.work}` : null, e.hold ? `버팀 ${e.hold > 0 ? '+' : ''}${e.hold}` : null].filter(Boolean).join(' · ');
  const logBox = shown.length ? el('div', { class: 'fr-log' }, shown.map((e) => {
    const pl = F.places.find((x) => x.id === e.place);
    return el('div', { class: `fr-line k-${e.k}${e.by === me ? ' mine' : ''}` },
      el('div', { class: 'fr-lh' }, el('b', {}, `${frontClock(node, e.turn)}${pl ? ` ${pl.label}` : ''}`), ` ${e.who && e.k !== 'event' ? `${e.who}: ` : ''}${e.label}`,
        e.roll ? el('span', { class: `fr-roll ${e.roll.out}` }, `${e.roll.stat} ${e.roll.total} / ${e.roll.dc} ${{ crit: '대성공', success: '성공', fail: '실패' }[e.roll.out]}`) : null,
        sign(e) ? el('span', { class: 'fr-gain' }, sign(e)) : null),
      e.text.map((t) => el('p', {}, fillText(t, s, me))));
  })) : null;

  const cards = el('div', { class: 'fronts' }, F.places.map((pl) => {
    const st = f.p[pl.id];
    const open = frontOpen(st);
    const who = ROLES.filter((r) => f.at[r] === pl.id && !s.players[r].dead).map(name);
    const fell = (f.fell || []).find((x) => x.id === pl.id);
    const acts = open && !f.over ? frontActs(pl, mine.charId, ctx, meets) : [];
    return el('section', { class: `fr-card${st.done ? ' done' : ''}${st.lost ? ' lost' : ''}${myPick?.p === pl.id ? ' mine' : ''}${theirs?.p === pl.id ? ' theirs' : ''}` },
      el('h4', {}, pl.label, el('span', { class: 'fr-sub' }, pl.sub || '')),
      el('div', { class: 'fr-bar', 'data-tip': pl.holdTip || '아무도 없는 턴마다 한 칸씩 준다. 다 없어지면 그곳은 무너진다.' }, el('span', { class: 'fr-k' }, pl.holdName), pips(st.hold, pl.hold, 'hold')),
      el('div', { class: 'fr-bar', 'data-tip': pl.workTip || '다 채우면 그곳은 마무리된다. 더는 지키지 않아도 된다.' }, el('span', { class: 'fr-k' }, pl.workName), pips(st.work, pl.need, 'work')),
      el('p', { class: 'fr-state' }, fillText(st.done ? (pl.doneState || '마무리되었다.') : st.lost ? (pl.lostState || '무너졌다.') : pl.states[Math.max(0, Math.min(pl.states.length - 1, st.hold))], s, me)),
      el('div', { class: 'fr-tags' },
        who.length ? el('span', { class: 'fr-tag' }, `지금 여기: ${who.join(', ')}`) : null,
        fell && open ? el('span', { class: `fr-tag ${fell.kept ? 'kept' : 'fell'}` }, fell.kept ? '세워 둔 줄이 버텼다' : '비어 있는 동안 한 칸 밀렸다') : null,
        f.kept[pl.id] && open && f.at[me] !== pl.id && f.at[other(me)] !== pl.id ? el('span', { class: 'fr-tag kept' }, '줄이 서 있다') : null,
        theirs?.p === pl.id ? el('span', { class: 'fr-tag theirs' }, `${partner.char.name}: ${fillText(pl.acts.find((x) => x.id === theirs.a)?.label || '', s, me)}`) : null),
      acts.length ? el('div', { class: 'fr-acts' }, acts.map((a) => el('button', { type: 'button', class: `fr-act${myPick?.p === pl.id && myPick.a === a.id ? ' on' : ''}`, disabled: f.busy, on: { click: () => send('pick', { place: pl.id, act: a.id }) } },
        el('span', { class: 'fr-al' }, fillText(a.label, s, me)),
        el('span', { class: 'fr-ad' }, [a.stat ? checkLabel(a) : null, a.work ? `진행 +${a.work}` : null, a.hold ? `버팀 +${a.hold}` : null, a.mp ? `MP ${a.mp}` : null, a.desc].filter(Boolean).join(' · '))))) : null);
  }));

  const helps = f.over ? [] : frontHelpers(node, f, cu, meets);
  const helpBox = helps.length ? el('div', { class: 'fr-helps' }, helps.map((h) => el('div', { class: 'fr-help' },
    el('span', { class: 'fr-hn' }, `${h.name} · ${h.desc}`),
    F.places.filter((pl) => frontOpen(f.p[pl.id])).map((pl) => el('button', { type: 'button', disabled: f.busy, on: { click: () => send('help', { id: h.id, place: pl.id }) } }, pl.label))))) : null;

  const left = Math.max(0, f.max - f.turn + 1);
  return [
    el('p', { class: 'mode-note' }, F.how || '한 턴에 한 사람이 한 곳을 맡습니다. 두 사람이 모두 정하면 함께 움직여요.'),
    F.notes?.[mine.charId] ? el('p', { class: 'fr-note' }, F.notes[mine.charId]) : null,
    logBox,
    el('div', { class: 'fr-head' }, el('b', {}, f.over ? '끝났다' : `${frontClock(node, f.turn)}`), f.over ? null : el('span', { class: 'fr-turns' }, Array.from({ length: f.max }, (_, i) => el('i', { class: i < f.turn - 1 ? 'past' : i === f.turn - 1 ? 'now' : '' })), ` 남은 턴 ${left}`)),
    cards, helpBox,
    f.over ? goBtn(F.doneLabel || '다음으로')
      : el('div', { class: 'more' }, el('button', { type: 'button', class: 'primary', disabled: !myPick || f.busy || Boolean(f.ready?.[me]), on: { click: () => send('go') } },
        f.busy ? '움직이는 중…' : !myPick ? '이번 턴에 맡을 일을 고르세요' : f.ready?.[me] ? `${partner.char.name}을(를) 기다리는 중` : '이대로 움직인다')),
    !f.over && !partner.dead && f.ready?.[other(me)] && !f.ready?.[me] ? waitNote(`${partner.char.name}은(는) 정했다.`) : null,
  ].filter(Boolean);
}

// 술래잡기: 한 사람은 무전으로 그물을 치고, 한 사람은 그 무전을 엿듣고 길을 고른다
function chasePanel(node, j, s, me, ctx, act, goBtn, waitNote) {
  const C = node.chase;
  const c = j?.c || newChase(node, ctxUnion(s), meets);
  const mine = s.players[me];
  const partner = s.players[other(me)];
  const hunter = mine.charId === C.hunter;
  const alone = partner.dead;
  const turn = C.turns[Math.min(c.t, c.max) - 1];
  const send = (op, x = {}) => act({ type: 'chase', op, ...x });
  const laneOf = (id) => C.lanes.find((l) => l.id === id);
  const key = `chase:${s.players[me].at}:${c.t}`;
  const st = ui.chase?.key === key ? ui.chase : (ui.chase = { key, lane: null, style: 'swift', excuse: false });
  const gauge = (g, n, cls) => el('div', { class: `ch-gauge ${cls}`, 'data-tip': g.tip }, el('span', { class: 'fr-k' }, g.label), el('span', { class: `fr-pips ${cls}` }, Array.from({ length: g.max }, (_, i) => el('i', { class: i < n ? 'on' : '' }))));
  const kindName = { hit: '번개와 마주쳤다', fold: '접힌 길에 들었다', open: '빠져나갔다' };
  const log = c.log.slice(c.over ? -2 : -1).map((e) => el('div', { class: `ch-res ${e.kind}` },
    el('div', { class: 'fr-lh' }, el('b', {}, `${C.turns[e.t - 1].clock} ${C.turns[e.t - 1].place}`), ` 무전 “${e.radio}”`),
    el('div', { class: 'ch-sum' }, el('span', { class: `ch-kind ${e.kind}` }, kindName[e.kind]),
      ` 번개는 ${laneOf(e.sent).label}, ${s.players[ROLES.find((r) => s.players[r].charId === C.runner)]?.char.name || ''}은(는) ${laneOf(e.lane).label}`,
      el('span', { class: 'fr-gain' }, [e.d ? `${C.doubt.label} ${e.d > 0 ? '+' : ''}${e.d}` : null, e.n ? `${C.net.label} ${e.n > 0 ? '+' : ''}${e.n}` : null].filter(Boolean).join(' · '))),
    ...(hunter ? e.notes : []).map((t) => el('p', { class: 'ch-warn' }, t)),
    ...chaseLines(C, e, mine.charId).map((t) => el('p', {}, fillText(t, s, me)))));
  const head = [
    el('p', { class: 'mode-note' }, C.how[mine.charId]),
    log.length ? el('div', { class: 'fr-log ch-log' }, log) : null,
    el('div', { class: 'ch-top' }, el('b', {}, c.over ? '술래잡기가 끝났다' : `${turn.clock} · ${turn.place}`), gauge(C.doubt, c.doubt, 'doubt'), gauge(C.net, c.net, 'net'),
      c.over ? null : el('span', { class: 'fr-turns' }, Array.from({ length: c.max }, (_, i) => el('i', { class: i < c.t - 1 ? 'past' : i === c.t - 1 ? 'now' : '' })))),
  ];
  if (c.over) return [...head, goBtn(C.doneLabel || '계속')].filter(Boolean);
  const story = (turn.text[mine.charId] || []).map((t) => el('p', { class: 'ch-text' }, fillText(t, s, me)));
  const lanes = (pick, tagsOf) => el('div', { class: 'ch-lanes' }, C.lanes.map((l) => el('button', { type: 'button', class: `ch-lane${st.lane === l.id ? ' on' : ''}`, disabled: !pick, on: { click: () => { st.lane = l.id; redrawChase(); } } },
    el('b', {}, l.label), el('span', { class: 'fr-sub' }, l.sub), el('span', { class: 'fr-tags' }, tagsOf(l)))));
  const redrawChase = () => ui.rerender?.();
  const tag = (t, cls = '') => el('span', { class: `fr-tag ${cls}` }, t);

  if (c.stage === 'order' && (hunter || alone)) {
    const lane = c.lost ? turn.sight : st.lane;
    const ta = el('input', { id: 'chase-input', type: 'text', class: 'ch-radio', maxlength: '40', placeholder: '무전에 실을 한 줄 (40자까지, 녹음됩니다)' });
    ta.value = ui.drafts[key] || '';
    const warn = el('p', { class: 'ch-warn' }, '');
    const look = () => { const r = readRadio(C, lane, ta.value); warn.textContent = !lane || r.kind === 'ok' ? '' : r.kind === 'banned' ? `‘${r.word}’ — 이 말이 나오면 지휘부가 크게 의심합니다.` : `‘${r.word}’ — 길 이름이 그대로 들립니다. 듣는 사람이 다 압니다.`; };
    ta.addEventListener('input', () => { ui.drafts[key] = ta.value; look(); });
    look();
    const codes = (lane && turn.codes[lane]) || [];
    const go = () => { const t = ta.value.trim(); if (!lane || !t) return; ui.drafts[key] = ''; send('order', { lane, text: t, excuse: st.excuse }); };
    ta.addEventListener('keydown', (e) => { if (e.key === 'Enter' && !e.isComposing) { e.preventDefault(); go(); } });
    return [...head, ...story,
      el('p', { class: 'ch-ask' }, c.lost ? C.say.lost : '번개를 어디로 보낼까요?'),
      lanes(!c.lost, (l) => [l.id === turn.sight ? tag('신고가 들어온 길', 'fell') : null, lane === l.id ? tag('번개가 간다', 'theirs') : null]),
      lane && !c.lost && lane !== turn.sight ? el('label', { class: 'ch-excuse' }, el('input', { type: 'checkbox', checked: st.excuse && c.excuses > 0, disabled: !c.excuses, on: { change: (e) => { st.excuse = e.target.checked; } } }), ` 신고와 다른 곳으로 보내는 핑계를 댄다 (남은 핑계 ${c.excuses})`) : null,
      lane ? el('div', { class: 'ch-say' }, ta, codes.length ? el('div', { class: 'ch-codes' }, el('span', { class: 'fr-sub' }, '이렇게 말할 수도 있다:'), codes.map((t) => el('button', { type: 'button', on: { click: () => { ta.value = t; ui.drafts[key] = t; look(); } } }, t))) : null, warn) : null,
      el('div', { class: 'more' }, el('button', { type: 'button', class: 'primary', disabled: !lane, on: { click: go } }, lane ? '무전을 넣는다' : '먼저 길을 하나 고르세요'))].filter(Boolean);
  }
  if (c.stage === 'run' && (!hunter || alone)) {
    const styles = C.styles.map((x) => el('button', { type: 'button', class: `ch-style${st.style === x.id ? ' on' : ''}`, on: { click: () => { st.style = x.id; redrawChase(); } } }, el('b', {}, x.good ? turn.good.label : x.label), el('span', { class: 'fr-ad' }, x.desc)));
    return [...head, ...story,
      el('div', { class: 'ch-heard' }, el('span', { class: 'fr-sub' }, '엿들은 무전'), el('p', {}, `“${c.order.text}”`)),
      lanes(true, (l) => [l.id === turn.fold ? tag('길이 접혀 있다', 'fell') : null]),
      el('div', { class: 'ch-styles' }, styles),
      el('div', { class: 'more' }, el('button', { type: 'button', class: 'primary', disabled: !st.lane, on: { click: () => send('run', { lane: st.lane, style: st.style }) } }, st.lane ? `${laneOf(st.lane).label}로 간다` : '갈 길을 고르세요'))].filter(Boolean);
  }
  return [...head, ...story,
    c.stage === 'run' && c.order ? el('div', { class: 'ch-heard' }, el('span', { class: 'fr-sub' }, '방금 넣은 무전'), el('p', {}, `“${c.order.text}”`), ...c.order.notes.map((t) => el('p', { class: 'ch-warn' }, t))) : null,
    waitNote(hunter ? '번개가 달려가는 중이다. 저쪽이 어느 길로 갈지 기다린다.' : '무전기가 지직거린다. 저쪽의 목소리를 기다린다.')].filter(Boolean);
}

// 기록 맞추기: 번진 네 줄에 물건을 끼우고 차례대로 놓는다. 줄도 물건도 읽을 수 있는 사람이 나뉘어 있다
function relicPanel(node, j, s, me, ctx, act, goBtn, waitNote) {
  const R = node.relic;
  const r = j?.r || newRelic(node);
  const mine = s.players[me];
  const partner = s.players[other(me)];
  const alone = partner.dead;
  const send = (op, x = {}) => act({ type: 'relic', op, ...x });
  const itemOf = (id) => R.items.find((x) => x.id === id);
  const my = (it) => alone || it.by === mine.charId;
  if (ui.relic && (ui.relic.key !== mine.at || !itemOf(ui.relic.item))) ui.relic = null;
  const held = ui.relic?.item || null;
  const full = Object.keys(r.put).length === R.lines.length;
  const lines = r.order.map((id, i) => {
    const l = R.lines.find((x) => x.id === id);
    const ok = r.right.includes(id);
    const text = l.reads[mine.charId] || (alone ? Object.values(l.reads)[0] : null);
    const it = r.put[id] ? itemOf(r.put[id]) : null;
    const slot = el('button', { type: 'button', class: `rl-slot${it ? ' full' : ''}${held && !ok ? ' can' : ''}`, disabled: r.over || ok || (!held && !(it && my(it))),
      title: held ? '고른 물건을 이 빈칸에 놓는다' : it && my(it) ? '도로 집는다' : '아래에서 내 물건을 먼저 고르세요',
      on: { click: () => { if (held) { ui.relic = null; send('put', { line: id, item: held }); } else if (it && my(it)) send('put', { line: id, item: it.id }); } } }, it ? it.name : '빈칸');
    const parts = text ? fillText(text, s, me).split('[ ]') : null;
    return el('div', { class: `rl-line${ok ? ' ok' : ''}${parts ? '' : ' blur'}` },
      el('span', { class: 'rl-no' }, ok ? '✓' : String(i + 1)),
      el('div', { class: 'rl-text' }, parts ? [parts[0], slot, parts[1] || ''] : [slot, el('span', { class: 'rl-smear' }, ` 번져서 이쪽 눈에는 읽히지 않는다. ${partner.char.name}에게는 읽히는 줄이다.`)]),
      r.over || ok ? null : el('div', { class: 'rl-move' },
        el('button', { type: 'button', title: '앞으로', disabled: i === 0, on: { click: () => send('move', { line: id, dir: -1 }) } }, '▲'),
        el('button', { type: 'button', title: '뒤로', disabled: i === R.lines.length - 1, on: { click: () => send('move', { line: id, dir: 1 }) } }, '▼')));
  });
  const last = r.log[r.log.length - 1];
  const head = [
    r.over ? null : el('p', { class: 'mode-note' }, R.how[mine.charId]),
    last && !r.over ? el('div', { class: 'rl-res' }, el('b', {}, `맞춰 본 결과: 물건 ${last.items}/${R.lines.length} · 차례 ${last.order}/${R.lines.length}`), last.text ? el('p', {}, last.text) : null, r.right.length && R.say?.mark ? el('p', { class: 'hint' }, R.say.mark) : null) : null,
    el('div', { class: 'rl-box' }, el('div', { class: 'rl-cap' }, '먼저 일어난 일'), lines, el('div', { class: 'rl-cap' }, '나중에 일어난 일')),
  ];
  if (r.over) return [...head, ...R.answer.flatMap((id) => R.solved?.[id] || []).concat(R.all || []).map((t) => el('p', { class: 'ch-text' }, fillText(t, s, me))), goBtn(R.doneLabel || '계속')].filter(Boolean);
  const hand = el('div', { class: 'rl-items' }, R.items.map((it) => {
    const at = Object.entries(r.put).find(([, i]) => i === it.id)?.[0];
    const done = at && r.right.includes(at);
    return el('button', { type: 'button', class: `rl-item${held === it.id ? ' on' : ''}${my(it) ? '' : ' theirs'}${at ? ' placed' : ''}`, disabled: !my(it) || done,
      on: { click: () => { ui.relic = held === it.id ? null : { key: mine.at, item: it.id }; ui.rerender?.(); } } },
    el('b', {}, it.name, at ? el('small', {}, done ? ' · 맞았다' : ' · 놓았다') : null),
    ...(my(it) ? relicLook(it, ctx, meets).map((t) => el('span', { class: 'fr-sub' }, fillText(t, s, me))) : [el('span', { class: 'fr-sub' }, `${partner.char.name}의 손에 있다. 무엇이 보이는지 물어보세요.`)]));
  }));
  return [...head, el('p', { class: 'ch-ask' }, held ? `「${itemOf(held).name}」을(를) 어느 빈칸에 놓을까요?` : '내 물건을 고른 뒤 빈칸을 누르세요. ▲▼로 차례를 바꿉니다.'), hand,
    el('div', { class: 'more' }, el('button', { type: 'button', class: 'primary', disabled: !full, on: { click: () => send('check') } }, !full ? '네 물건을 모두 놓으면 맞춰 볼 수 있어요' : r.ready[me] ? '맞춰 보기 취소' : '이대로 맞춰 본다'),
      r.tries >= (R.skip ?? 4) ? el('button', { type: 'button', on: { click: () => send('skip') } }, R.say?.skip || '이어진 데까지 읽는다') : null),
    !alone && r.ready?.[other(me)] && !r.ready?.[me] ? waitNote(`${partner.char.name}은(는) 이대로 맞춰 보자고 한다.`) : null,
  ].filter(Boolean);
}

// 방향이 뒤바뀐 바다: 한 사람은 키를 잡고 라디오를 듣고, 한 사람은 뱃머리에서 바깥을 본다. 서로에게 말해 주어야 어느 키가 어느 쪽인지 안다
function sailPanel(node, j, s, me, ctx, act, goBtn, waitNote) {
  const S = node.sail;
  const m = j?.sl || newSail(node, (c) => meets(c, ctxUnion(s)));
  const mine = s.players[me];
  const partner = s.players[other(me)];
  const alone = partner.dead;
  const isHelm = alone || mine.charId === S.helm, isLook = alone || mine.charId === S.look;
  const nameOf = (id) => s.players[ROLES.find((r) => s.players[r].charId === id)]?.char.name || '';
  const send = (op, x = {}) => act({ type: 'sail', op, ...x });
  const cmdName = (id) => S.cmds.find((c) => c.id === id)?.label || id;
  const late = el('span', { class: 'sl-late' }, m.lost ? `${S.lostWord} ${m.lost}` : `${S.lostWord} 없음`);
  if (m.over) {
    const e = S.end?.[m.end];
    return [el('div', { class: 'sl-top' }, el('b', {}, S.doneTitle || '바다를 건넜다'), late), ...(S.gates[S.gates.length - 1].pass && !m.log[m.log.length - 1].forced ? [].concat(S.gates[S.gates.length - 1].pass) : [].concat(S.gates[S.gates.length - 1].forced)).map((t) => el('p', { class: 'ch-text' }, fillText(t, s, me))), ...(e?.text || []).map((t) => el('p', { class: 'ch-text' }, fillText(t, s, me))), goBtn(S.doneLabel || '키를 놓는다')];
  }
  const G = S.gates[m.g];
  const here = m.log.filter((e) => e.g === m.g);
  const last = here[here.length - 1];
  const prev = !here.length && m.g ? m.log[m.log.length - 1] : null;
  const known = sailKnown(S, m, mine.charId, alone);
  const head = [
    el('p', { class: 'mode-note' }, S.how[alone ? S.helm : mine.charId]),
    prev ? el('div', { class: 'fr-log' }, [].concat(prev.forced ? S.gates[m.g - 1].forced : S.gates[m.g - 1].pass).map((t) => el('p', {}, fillText(t, s, me)))) : null,
    el('div', { class: 'sl-top' }, el('b', {}, `${m.g + 1}/${S.gates.length} ${G.name}`), el('span', { class: 'fr-turns', 'data-tip': `${G.turns}번 안에 빠져나가지 못하면 물에 떠밀려 나간다` }, Array.from({ length: G.turns }, (_, i) => el('i', { class: i < m.t ? 'past' : i === m.t ? 'now' : '' }))), late),
  ];
  const says = !here.length ? (G.enter[mine.charId] || []).map((t) => el('p', { class: 'ch-text' }, fillText(t, s, me))) : [];
  // 방금 일
  let note = null;
  if (last) {
    const cmd = last.told.helm || isHelm ? `「${cmdName(last.cmd)}」` : null;
    const dir = !last.dir ? null : last.told.look || isLook ? S.dirs[last.dir] : null;
    const bump = last.bump ? [].concat(G.bump?.[(last.said - 1) % G.bump.length] || []) : [];
    note = el('div', { class: `sl-note${last.bump ? ' bump' : ''}` },
      el('p', {}, !last.dir ? '닻을 내리고 숨을 골랐다. 라디오가 이어진다.' : [cmd ? `키를 ${cmd} 돌렸다. ` : '키가 돌아갔다. ', last.bump ? (dir ? `배가 ${dir}으로 가다가 부딪쳤다.` : '배가 무언가에 부딪쳤다.') : last.edge && !last.steps ? (dir ? `${dir}은 안개가 벽처럼 굳어 있어 나아가지 못했다.` : '배가 나아가지 못했다.') : dir ? `배는 ${dir}으로 ${last.steps}칸 갔다.` : '배가 움직였다. 어느 쪽인지는 뱃머리에서만 보인다.']),
      ...bump.map((t) => el('p', {}, fillText(t, s, me))),
      last.bump ? el('p', { class: 'ch-warn' }, `두 사람 다 HP -${last.hurt}. ${S.lostWord} +1`) : null,
      !alone && last.dir && !(isHelm ? last.told.helm : last.told.look) ? el('button', { type: 'button', class: 'sl-call', on: { click: () => send('call') } }, isHelm ? '방금 키를 어디로 돌렸는지 소리친다' : '방금 배가 어느 쪽으로 갔는지 소리친다') : null);
  }
  const said = m.said ? el('div', { class: 'sl-note said' },
    m.said.kind === 'luck' ? el('p', { class: 'fr-sub' }, `행운 판정 ${m.said.roll} → ${m.said.ok ? '성공' : '실패'}`) : null,
    ...(m.said.kind === 'luck' ? (m.said.ok ? S.luck.ok : S.luck.bad) : S.tide.text[(m.said.n - 1) % S.tide.text.length]).map((t) => el('p', {}, fillText(t.replaceAll('{cmd}', cmdName(m.said.cmd)).replaceAll('{dir}', S.dirs[m.said.dir]), s, me)))) : null;
  // 아는 것
  const table = el('div', { class: 'sl-known' }, el('span', { class: 'fr-sub' }, '키의 표'), S.cmds.map((c) => el('span', { class: known[c.id] ? 'on' : '' }, `${c.label} → ${known[c.id] ? S.dirs[known[c.id]] : '?'}`)));
  const box = [];
  if (isLook) {
    const at = (x, y) => (G.rocks || []).find((r) => r[0] === x && r[1] === y);
    const cells = [];
    for (let x = 0; x < G.w; x += 1) cells.push(el('div', { class: `sl-cell gate${G.exits.includes(x) ? ' open' : ''}`, title: G.exits.includes(x) ? '빠져나갈 틈' : '막혔다' }, G.exits.includes(x) ? '틈' : ''));
    for (let y = 0; y < G.h; y += 1) for (let x = 0; x < G.w; x += 1) {
      const r = at(x, y), ship = m.x === x && m.y === y;
      cells.push(el('div', { class: `sl-cell${r ? ` rock ${r[2] || 'rock'}` : ''}${ship ? ' ship' : m.trail.some((q) => q[0] === x && q[1] === y) ? ' trail' : ''}${(G.path || []).some((q) => q[0] === x && q[1] === y) ? ' foot' : ''}` }));
    }
    box.push(el('div', { class: 'sl-look' },
      el('div', { class: 'sl-dir' }, `▲ ${S.dirs.N}`), el('div', { class: 'sl-mid' }, el('span', { class: 'sl-side' }, S.dirs.W), el('div', { class: 'sl-map', style: `grid-template-columns: repeat(${G.w}, minmax(0, 1fr))`, role: 'img', 'aria-label': `배는 왼쪽에서 ${m.x + 1}번째, 아래에서 ${G.h - m.y}번째 칸에 있다` }, cells), el('span', { class: 'sl-side' }, S.dirs.E)), el('div', { class: 'sl-dir' }, `▼ ${S.dirs.S}`),
      el('p', { class: 'hint' }, G.sub || '')));
    box.push(el('p', { class: 'ch-ask' }, '얼마나 갈까요?'), el('div', { class: 'sl-picks' }, S.speeds.map((x) => el('button', { type: 'button', class: m.pick.speed === x.id ? 'on' : '', on: { click: () => send(m.pick.speed === x.id ? 'back' : 'speed', { id: x.id }) } }, el('b', {}, x.label), el('span', { class: 'fr-sub' }, x.desc)))),
      S.luck && !m.luck.includes(m.g) ? el('button', { type: 'button', class: 'sl-help', on: { click: () => send('luck') } }, `${S.luck.label} (이 관문에서 한 번)`) : null);
  }
  if (isHelm) {
    const spin = (m.t * 137 + m.g * 71) % 360;
    box.push(el('div', { class: 'sl-helm' },
      el('div', { class: 'sl-compass', title: '나침반' }, el('i', { style: `transform: rotate(${spin}deg)` }), el('span', {}, '북')),
      el('div', { class: 'sl-radio' }, el('span', { class: 'fr-sub' }, '라디오'), sailRadio(G, m).map((r) => el('p', {}, r.t)), sailRadio(G, m).length < (G.radio || []).length ? el('p', { class: 'fr-sub' }, '지직거린다. 조금 더 가면 다음 줄이 들릴 것 같다.') : null)));
    box.push(el('p', { class: 'ch-ask' }, '키를 어디로 돌릴까요?'), el('div', { class: 'sl-picks helm' }, S.cmds.map((c) => el('button', { type: 'button', class: m.pick.helm === c.id ? 'on' : '', on: { click: () => send(m.pick.helm === c.id ? 'back' : 'helm', { cmd: c.id }) } }, el('b', {}, c.label), el('span', { class: 'fr-sub' }, known[c.id] ? `${S.dirs[known[c.id]]}` : '모른다')))),
      m.tide > 0 && S.cmds.some((c) => !known[c.id]) ? el('button', { type: 'button', class: 'sl-help', on: { click: () => send('tide') } }, `${S.tide.label} (남은 횟수 ${m.tide})`) : null);
  }
  const wait = !alone && (isHelm ? m.pick.helm : m.pick.speed) ? waitNote(`${partner.char.name}이(가) 고르기를 기다린다. 다시 누르면 무를 수 있다.`) : !alone && (isHelm ? m.pick.speed : m.pick.helm) ? waitNote(`${partner.char.name}은(는) 정했다.`) : null;
  return [...head, ...says, note, said, table, ...box, wait].filter(Boolean);
}

// 겹쳐 읽는 장부: 같은 일을 적은 두 줄이 두 사람의 종이에 나뉘어 있다
function ledgerPanel(node, j, s, me, ctx, act, goBtn, waitNote) {
  const L = node.ledger;
  const m = j?.lg || newLedger();
  const mine = s.players[me], partner = s.players[other(me)];
  const alone = partner.dead;
  const ids = Object.keys(L.lists);
  const oth = ids.find((k) => k !== L.first);
  const send = (op, x = {}) => act({ type: 'ledger', op, ...x });
  const lineOf = (who, id) => L.lists[who].find((x) => x.id === id);
  const top = el('div', { class: 'sl-top' }, el('b', {}, m.over ? L.doneTitle || '다 맞췄다' : `맞춘 짝 ${m.ok.length}/${L.pairs.length}`), el('span', { class: 'sl-late' }, `${L.unit || '어긋남'} ${m.miss}`));
  // 맞춘 짝은 두 줄이 나란히 붙어 모두에게 보인다
  const paired = m.ok.map((i) => {
    const q = L.pairs[i], a = lineOf(L.first, q.a), b = lineOf(oth, q.b);
    return el('div', { class: 'lg-pair' }, el('div', { class: 'lg-two' }, el('p', {}, el('b', {}, a.no), a.t), el('p', {}, el('b', {}, b.no), b.t)), el('div', { class: 'lg-say' }, (q.text || []).map((t) => el('p', {}, fillText(t, s, me)))));
  });
  if (m.over) {
    const e = L.end?.[m.end];
    return [top, ...paired, ...(m.skipped ? (L.skip?.text || []) : []).map((t) => el('p', { class: 'ch-text' }, fillText(t, s, me))), ...(e?.text || []).map((t) => el('p', { class: 'ch-text' }, fillText(t, s, me))), goBtn(L.doneLabel || '장부를 덮는다')];
  }
  const missT = m.last && !m.last.ok ? [].concat(L.miss[(m.last.n - 1) % L.miss.length]) : null;
  const sheet = (who) => el('div', { class: `lg-sheet ${who === L.first ? 'a' : 'b'}` },
    el('div', { class: 'lg-head' }, el('b', {}, L.heads[who].title), el('span', { class: 'fr-sub' }, L.heads[who].sub || '')),
    L.lists[who].filter((x) => !ledgerSolved(L, m, who, x.id)).map((x) => el('button', { type: 'button', class: `lg-line${m.pick[who] === x.id ? ' on' : ''}`, 'aria-pressed': String(m.pick[who] === x.id), on: { click: () => send('pick', { id: x.id, who }) } }, el('b', {}, x.no), el('span', {}, x.t))));
  const need = (L.hint?.after ?? 2) * (m.hints.length + 1);
  const open = m.hints.filter((i) => !m.ok.includes(i));
  return [
    el('p', { class: 'mode-note' }, alone ? L.both || L.how[mine.charId] : L.how[mine.charId]),
    top, ...paired.slice(-1), m.ok.length > 1 ? el('p', { class: 'hint' }, `앞서 맞춘 짝 ${m.ok.length - 1}개는 기록 탭에 있습니다.`) : null,
    missT ? el('div', { class: 'sl-note bump' }, missT.map((t) => el('p', {}, fillText(t, s, me)))) : null,
    open.length ? el('div', { class: 'sl-note said' }, open.map((i) => el('p', {}, fillText(L.pairs[i].hint, s, me)))) : null,
    ...(alone ? ids : [mine.charId]).map(sheet),
    el('div', { class: 'sl-picks' },
      L.hint && m.miss >= need && L.pairs.some((_, k) => !m.ok.includes(k) && !m.hints.includes(k)) ? el('button', { type: 'button', class: 'sl-help', on: { click: () => send('hint') } }, L.hint.label) : null,
      L.skip && m.miss >= L.skip.after ? el('button', { type: 'button', class: 'sl-help', on: { click: () => send('skip') } }, L.skip.label) : null),
    !alone && m.pick[mine.charId] ? waitNote(`${partner.char.name}이(가) 고르기를 기다린다. 다시 누르면 무를 수 있다.`) : !alone && m.pick[partner.charId] ? waitNote(`${partner.char.name}은(는) 한 줄을 짚었다. 어느 줄인지는 물어보아야 안다.`) : null,
  ].filter(Boolean);
}

// 합동 오의의 박자: 하나, 둘, 셋, 지금. 저마다 제 화면의 박자에 맞춰 누르고, 어긋난 만큼만 보낸다
const beatT = { id: 0, t0: 0, sent: false, timer: null };
function beatPanel(du, me, act) {
  const J = du.joint;
  const key = `${J.id}:${du.jn}`;
  const send = () => { if (beatT.sent) return; beatT.sent = true; clearTimeout(beatT.timer); act({ type: 'b-duet', how: 'beat', id: J.id, off: Math.round(performance.now() - (beatT.t0 + BEAT_GAP * 3)) }); };
  if (beatT.id !== key) {
    Object.assign(beatT, { id: key, t0: performance.now() + 500, sent: false });
    clearTimeout(beatT.timer);
    beatT.timer = setTimeout(send, 500 + BEAT_GAP * 3 + 1500);
  }
  const past = performance.now() - beatT.t0;
  const done = beatT.sent || J.off[me] != null;
  const btn = el('button', { type: 'button', class: 'du-now', disabled: done, on: { pointerdown: (e) => { e.preventDefault(); send(); e.currentTarget.disabled = true; }, keydown: (e) => { if ([' ', 'Enter'].includes(e.key)) { e.preventDefault(); send(); e.currentTarget.disabled = true; } }, click: send } }, done ? '넘겼다' : '넘긴다');
  if (!done) setTimeout(() => btn.isConnected && btn.focus({ preventScroll: true }), 0);
  return el('div', { class: 'du-beat' }, el('p', {}, '네 번째 박자에 누르세요. 저쪽도 같은 박자를 듣고 있습니다.'),
    el('div', { class: 'du-dots' }, ['하나', '둘', '셋', '지금'].map((t, i) => el('i', { style: `animation-delay:${Math.round(i * BEAT_GAP - past)}ms` }, t))), btn);
}

// 보증인 심사: 한 사람은 제 답을, 다른 한 사람은 그 사람의 답일 것 같은 것을 고른다
function vouchPanel(node, j, s, me, ctx, act, goBtn, waitNote) {
  const V = node.vouch, v = j?.v || newVouch();
  const mine = s.players[me], partner = s.players[other(me)];
  const alone = partner.dead;
  const nameOf = (id) => s.players[ROLES.find((r) => s.players[r].charId === id)]?.char.name || '';
  const top = el('div', { class: 'sl-top' }, el('b', {}, v.over ? V.doneTitle || '심사가 끝났다' : `물음 ${v.i + 1}/${V.qs.length}`),
    el('span', { class: 'vc-stamps', role: 'img', 'aria-label': `맞힌 것 ${v.ok}` }, V.qs.map((_, i) => el('i', { class: v.log[i] ? (v.log[i].ok ? 'ok' : 'no') : '' }, v.log[i] ? (v.log[i].ok ? '적격' : '보류') : ''))));
  const said = (l) => {
    const q = V.qs.find((x) => x.id === l.id), T = (id) => q.opts.find((o) => o.id === id)?.t || '';
    return el('div', { class: `vc-log ${l.ok ? 'ok' : 'no'}` }, el('p', { class: 'vc-q' }, el('b', {}, nameOf(q.about)), el('span', {}, l.ok ? T(l.a) : `본인: ${T(l.a)} · ${nameOf(Object.values(s.players).map((x) => x.charId).find((c) => c !== q.about))}: ${T(l.b)}`)),
      (l.ok ? q.hit : q.miss).map((t) => el('p', {}, fillText(String(t).replaceAll('{a}', T(l.a)).replaceAll('{b}', T(l.b)), s, me))));
  };
  if (v.over) {
    const e = V.end?.[v.end];
    return [top, ...v.log.slice(-1).map(said), ...(e?.text || []).map((t) => el('p', { class: 'ch-text' }, fillText(t, s, me))), goBtn(V.doneLabel || '창구를 떠난다')];
  }
  const q = V.qs[v.i], own = mine.charId === q.about;
  return [
    el('p', { class: 'mode-note' }, V.how[mine.charId]),
    top, ...v.log.slice(-1).map(said),
    el('div', { class: `vc-card${own ? ' own' : ''}` },
      el('div', { class: 'lg-head' }, el('b', {}, own ? '본인에게 묻는다' : `${nameOf(q.about)}에 대해 묻는다`), el('span', { class: 'fr-sub' }, own ? '있는 그대로 고르세요' : '저 사람이 고를 답을 맞혀 보세요')),
      el('p', { class: 'vc-ask' }, fillText(own ? q.self : q.other, s, me)),
      el('div', { class: 'vc-opts' }, q.opts.map((o) => el('button', { type: 'button', class: v.pick[me] === o.id ? 'on' : '', 'aria-pressed': String(v.pick[me] === o.id), on: { click: () => act({ type: 'vouch', op: 'pick', i: v.i, id: o.id }) } }, o.t)))),
    !alone && v.pick[me] ? waitNote(`${partner.char.name}이(가) 고르기를 기다린다. 다시 누르면 무를 수 있다.`) : !alone && v.pick[other(me)] ? waitNote(`${partner.char.name}은(는) 적어 냈다.`) : null,
  ].filter(Boolean);
}

// 기한 지난 협약서: 한 조씩, 두 사람이 같은 문장을 골라야 적힌다
function oathPanel(node, j, s, me, ctx, act, goBtn, waitNote) {
  const O = node.oath, o = j?.o || newOath(node, (c) => meets(c, ctx));
  const partner = s.players[other(me)];
  const alone = partner.dead;
  const row = (c) => { const x = c.opts.find((q) => q.id === o.got[c.id]); return el('div', { class: `oa-row${x.strike ? ' strike' : ''}` }, el('b', {}, c.no), el('span', {}, fillText(x.t, s, me))); };
  const done = o.list.slice(0, o.i).map((i) => O.clauses[i]);
  const last = done[done.length - 1];
  const lastT = last ? last.opts.find((q) => q.id === o.got[last.id]).ok || [] : [];
  const paper = el('div', { class: 'oa-paper' }, el('div', { class: 'oa-title' }, O.title), O.sub ? el('p', { class: 'oa-sub' }, O.sub) : null, ...done.map(row), o.over && O.seal ? el('div', { class: 'oa-seal' }, O.seal) : null);
  const says = lastT.length ? el('div', { class: 'sl-note said' }, lastT.map((t) => el('p', {}, fillText(t, s, me)))) : null;
  if (o.over) return [paper, says, ...(O.end?.text || []).map((t) => el('p', { class: 'ch-text' }, fillText(t, s, me))), goBtn(O.doneLabel || '도장을 찍는다')].filter(Boolean);
  const c = O.clauses[o.list[o.i]];
  const mineP = o.pick[me], yours = o.pick[other(me)];
  const split = mineP && yours && mineP !== yours;
  return [
    el('p', { class: 'mode-note' }, O.how), paper, says,
    el('div', { class: 'oa-now' }, el('div', { class: 'lg-head' }, el('b', {}, `${c.no} · ${c.head}`), el('span', { class: 'fr-sub' }, `${o.i + 1}/${o.list.length}`)),
      c.old ? el('p', { class: 'oa-old' }, fillText(c.old, s, me)) : null,
      c.opts.map((x) => el('button', { type: 'button', class: `oa-opt${mineP === x.id ? ' on' : ''}${yours === x.id ? ' yours' : ''}`, 'aria-pressed': String(mineP === x.id), on: { click: () => act({ type: 'oath', op: 'pick', i: o.i, id: x.id }) } }, el('span', {}, fillText(x.label || x.t, s, me)), yours === x.id ? el('small', {}, `${partner.char.name}의 손가락`) : null))),
    split ? el('div', { class: 'sl-note bump' }, [].concat(O.split[(Math.max(1, o.split) - 1) % O.split.length]).map((t) => el('p', {}, fillText(t, s, me)))) : null,
    split && O.coin && o.split >= (O.coin.after ?? 3) ? el('div', { class: 'sl-picks' }, el('button', { type: 'button', class: 'sl-help', on: { click: () => act({ type: 'oath', op: 'coin' }) } }, O.coin.label)) : null,
    split ? null : !alone && mineP ? waitNote(`${partner.char.name}이(가) 고르기를 기다린다. 같은 문장을 골라야 적힌다.`) : !alone && yours ? waitNote(`${partner.char.name}은(는) 한 문장을 짚었다.`) : null,
  ].filter(Boolean);
}

// 세 잔의 차: 한 사람은 어느 말이 약한지 보고, 한 사람은 눈이 어디를 피하는지 본다. 서로 말해 주어야 맞는다
function teaPanel(node, j, s, me, ctx, act, goBtn, waitNote) {
  const V = node.tea, t = j?.t || newTea();
  const mine = s.players[me], partner = s.players[other(me)], alone = partner.dead;
  const nameOf = (id) => s.players[ROLES.find((r) => s.players[r].charId === id)]?.char.name || '';
  const cups = el('div', { class: 'sl-top' }, el('b', {}, t.over ? '세 잔이 비었다' : V.cups[t.i].title),
    el('span', { class: 'tea-cups', role: 'img', 'aria-label': `흔든 말 ${t.sway}, 짚은 곳 ${t.piece}` }, V.cups.map((_, i) => { const l = t.log[i]; return el('i', { class: l ? `${l.talk ? 'talk ' : ''}${l.seek ? 'seek' : ''}` : '' }, l ? `${l.talk ? '말' : '·'}${l.seek ? '손' : '·'}` : '잔'); })));
  const last = t.log[t.log.length - 1];
  const said = last ? el('div', { class: `vc-log ${last.talk && last.seek ? 'ok' : 'no'}` }, last.text.map((x) => el('p', {}, fillText(x, s, me)))) : null;
  if (t.over) return [cups, said, ...(V.end[t.end]?.text || []).map((x) => el('p', { class: 'ch-text' }, fillText(x, s, me))), goBtn(V.doneLabel || '잔을 내려놓는다')].filter(Boolean);
  const cup = V.cups[t.i], talker = alone || mine.charId === V.who.talk, seeker = alone || mine.charId === V.who.seek;
  const send = (k, id) => act({ type: 'tea', op: 'pick', i: t.i, k, id });
  const opt = (k, o, cls = '') => el('button', { type: 'button', class: `${cls}${t.pick[k] === o.id ? ' on' : ''}`, 'aria-pressed': String(t.pick[k] === o.id), on: { click: () => send(k, o.id) } }, fillText(o.t, s, me));
  const seen = (id) => el('div', { class: 'tea-seen' }, el('b', {}, alone ? '보이는 것' : '이쪽에만 보이는 것'), el('p', {}, fillText(cup.tell[id === V.who.talk ? 'talk' : 'seek'], s, me)));
  const says = V.says.filter((x) => meets(x.if, ctx) && !t.used.includes(x.id));
  const lineT = cup.lines.find((x) => x.id === t.pick.line)?.t, sayT = V.says.find((x) => x.id === t.pick.say)?.t, placeT = V.places.find((x) => x.id === t.pick.place)?.t;
  const ready = t.pick.line && t.pick.say && t.pick.place;
  return [
    el('p', { class: 'mode-note' }, V.how[mine.charId]), cups, said,
    ...cup.text.map((x) => el('p', { class: 'ch-text' }, fillText(x, s, me))),
    el('div', { class: 'tea-lines' }, cup.lines.map((o) => talker ? opt('line', o, 'tea-line') : el('p', { class: `tea-line${t.pick.line === o.id ? ' on' : ''}` }, fillText(o.t, s, me)))),
    talker ? seen(V.who.talk) : null, seeker ? seen(V.who.seek) : null,
    talker ? el('div', { class: 'tea-pick' }, el('b', {}, '짚은 줄에 무엇으로 대답할까'), el('div', { class: 'vc-opts' }, says.map((o) => opt('say', o)))) : null,
    seeker ? el('div', { class: 'tea-pick' }, el('b', {}, '실을 어디로 보낼까'), el('div', { class: 'tea-places' }, V.places.map((o) => opt('place', o)))) : null,
    el('p', { class: 'hint' }, `${nameOf(V.who.talk)}: ${lineT ? `‘${lineT}’` : '줄을 고르는 중'} · ${sayT || '대답을 고르는 중'} / ${nameOf(V.who.seek)}: ${placeT || '짚을 데를 고르는 중'}`),
    ready ? el('button', { type: 'button', class: `primary${t.ok[me] ? ' on' : ''}`, on: { click: () => act({ type: 'tea', op: 'go', i: t.i }) } }, t.ok[me] ? '기다린다 (다시 누르면 무른다)' : '이 잔을 비운다') : null,
    ready && !alone && t.ok[other(me)] && !t.ok[me] ? waitNote(`${partner.char.name}은(는) 준비됐다.`) : null,
  ].filter(Boolean);
}

// 보이려고 하는 싸움: 치는 사람은 칠 데와 손짓을, 막는 사람은 손짓만 보고 막을 데를 고른다
function shamPanel(node, j, s, me, ctx, act, goBtn, waitNote) {
  const S = node.sham, m = j?.sh || newSham(node, (c) => meets(c, ctx));
  const mine = s.players[me], partner = s.players[other(me)], alone = partner.dead;
  const top = el('div', { class: 'sl-top' }, el('b', {}, m.over ? '칼이 멎었다' : `${m.i + 1}합 / ${S.rounds}합`),
    el('span', { class: 'sh-sus', role: 'img', 'aria-label': `${S.meter || '의심'} ${m.sus} / ${m.max}` }, `${S.meter || '의심'} `, Array.from({ length: m.max }, (_, i) => el('i', { class: i < m.sus ? 'on' : '' }))));
  const rows = m.log.length ? el('div', { class: 'sh-log' }, m.log.map((l, i) => { const sp = S.spots.find((x) => x.id === l.spot), sg = S.signs.find((x) => x.id === l.sign); return el('div', { class: `sh-row ${l.res}` }, el('b', {}, `${i + 1}합`), el('span', {}, sg?.short || sg?.t || ''), el('span', {}, `→ ${sp.t}`), el('em', {}, { block: '막음', hit: '맞음', late: '맞아 줌' }[l.res])); })) : null;
  const last = m.log[m.log.length - 1];
  const said = last ? el('div', { class: 'sl-note said' }, last.text.map((x) => el('p', {}, fillText(x.replace(/^§/, ''), s, me)))) : null;
  if (m.over) return [top, rows, said, ...(S.end[m.end]?.text || []).map((x) => el('p', { class: 'ch-text' }, fillText(x, s, me))), goBtn(S.doneLabel || '한 걸음 물러선다')].filter(Boolean);
  const hitter = mine.charId === S.who.hit, w = S.watch[m.i % S.watch.length];
  const btn = (cls, on, label, sub, click) => el('button', { type: 'button', class: `${cls}${on ? ' on' : ''}`, 'aria-pressed': String(on), on: { click } }, label, sub ? el('small', {}, sub) : null);
  if (alone) return [top, el('button', { type: 'button', class: 'primary', on: { click: () => act({ type: 'sham', i: m.i }) } }, '칼을 거둔다')];
  const sg = S.signs.find((x) => x.id === m.sign);
  return [
    el('p', { class: 'mode-note' }, S.how[mine.charId]), top, ...(m.i === 0 ? m.perks.map((x) => el('p', { class: 'hint' }, x)) : []), rows, said,
    m.said ? el('div', { class: 'sl-note bump' }, m.said.map((x) => el('p', {}, fillText(x, s, me)))) : null,
    el('p', { class: 'ch-text' }, fillText(w, s, me)),
    hitter ? el('div', { class: 'tea-pick' }, el('b', {}, '어디를 칠까'), el('div', { class: 'tea-places' }, S.spots.map((o) => btn('', m.spot === o.id, o.t, null, () => act({ type: 'sham', op: 'hit', i: m.i, k: 'spot', id: o.id })))),
      el('b', {}, '치기 전에 무엇을 할까'), el('div', { class: 'vc-opts' }, S.signs.map((o) => btn('', m.sign === o.id, o.t, null, () => act({ type: 'sham', op: 'hit', i: m.i, k: 'sign', id: o.id }))))) : null,
    !hitter ? el('div', { class: 'tea-seen' }, el('b', {}, '눈에 들어온 것'), el('p', {}, m.spot && sg ? fillText(sg.see, s, me) : S.idle || '아직 움직이지 않는다. 숨을 고르는 어깨만 보인다.')) : null,
    !hitter ? el('div', { class: 'tea-pick' }, el('b', {}, '어디를 막을까'), el('div', { class: 'tea-places' }, S.spots.map((o) => btn('', m.guard === o.id, o.guard, null, () => act({ type: 'sham', op: 'guard', i: m.i, id: o.id }))), btn('late', m.guard === 'late', S.late.t, S.late.desc, () => act({ type: 'sham', op: 'guard', i: m.i, id: 'late' })))) : null,
    hitter && m.spot && m.sign ? waitNote(`${partner.char.name}이(가) 막을 데를 고르기를 기다린다.`) : !hitter && m.guard ? waitNote(`${partner.char.name}이(가) 움직이기를 기다린다.`) : null,
  ].filter(Boolean);
}

// 손짓으로 맞추는 말: 보내는 사람은 전할 말과 손짓을, 받는 사람은 손짓만 본다
function signPanel(node, j, s, me, ctx, act, goBtn, waitNote) {
  const S = node.sign, m = j?.sg || newSign(node);
  const mine = s.players[me], partner = s.players[other(me)], alone = partner.dead;
  const top = el('div', { class: 'sl-top' }, el('b', {}, m.over ? '손이 멎었다' : `손짓 ${m.i + 1}/${S.turns.length}`),
    el('span', { class: 'sh-sus', role: 'img', 'aria-label': `벽에 찍힌 말 ${m.sus} / ${m.max}` }, '벽에 찍힌 말 ', Array.from({ length: m.max }, (_, i) => el('i', { class: i < m.sus ? 'on' : '' }))));
  const done = S.turns.map((q, i) => { const L = m.log.filter((x) => x.i === i); if (!L.length || (i === m.i && !m.over)) return null; const z = L[L.length - 1]; const g = q.gests.find((x) => x.id === z.gest), a = q.means.find((x) => x.id === z.mean);
    return el('div', { class: `sg-row${z.ok ? ' ok' : ''}` }, el('b', {}, s.players[Object.keys(s.players).find((r) => s.players[r].charId === q.from)]?.char.name || ''), el('span', {}, g.short || g.t), el('span', {}, `→ ${a.t}`), el('em', {}, z.ok ? '통했다' : '엇갈렸다')); }).filter(Boolean);
  const rows = done.length ? el('div', { class: 'sh-log' }, done) : null;
  const last = m.last ? el('div', { class: 'sl-note said' }, m.last.map((x) => el('p', {}, fillText(x, s, me)))) : null;
  const said = m.said ? el('div', { class: 'sl-note bump' }, m.said.map((x) => el('p', {}, fillText(x, s, me)))) : null;
  if (m.over) return [top, rows, last, said, ...(S.end[m.end]?.text || []).map((x) => el('p', { class: 'ch-text' }, fillText(x, s, me))), goBtn(S.doneLabel || '손을 거둔다')].filter(Boolean);
  if (alone) return [top, el('button', { type: 'button', class: 'primary', on: { click: () => act({ type: 'sign', i: m.i, t: m.t }) } }, '손을 거둔다')];
  const q = S.turns[m.i], from = q.from === mine.charId, g = q.gests.find((x) => x.id === m.gest);
  const pick = (op, o, on, off) => el('button', { type: 'button', class: on ? 'on' : '', 'aria-pressed': String(on), disabled: off, on: { click: () => act({ type: 'sign', op, i: m.i, t: m.t, id: o.id }) } }, o.t, o.loud ? el('small', {}, '눈에 띈다') : null);
  return [
    el('p', { class: 'mode-note' }, S.how[mine.charId]), top, rows, last, said,
    from ? el('div', { class: 'tea-seen' }, el('b', {}, `${partner.char.name}에게 전할 말 (이쪽만 안다)`), q.ask.map((x) => el('p', {}, fillText(x, s, me)))) : null,
    from ? el('div', { class: 'tea-pick' }, el('b', {}, m.t ? '다른 손짓으로 다시' : '어떤 손짓을 할까'), el('div', { class: 'vc-opts' }, q.gests.filter((x) => !x.if || meets(x.if, ctx)).map((x) => pick('gest', x, m.gest === x.id, Boolean(m.gest) || m.used.includes(x.id))))) : null,
    !from ? el('div', { class: 'tea-seen' }, el('b', {}, '눈에 들어온 것'), (g ? g.see : ['아직 손이 안 움직인다. 이쪽을 보고 있다.']).map((x) => el('p', {}, fillText(x, s, me)))) : null,
    !from && g ? el('div', { class: 'tea-pick' }, el('b', {}, '무슨 말일까'), el('div', { class: 'vc-opts' }, q.means.map((x) => pick('mean', x, false, false)))) : null,
    from && m.gest ? waitNote(`${partner.char.name}이(가) 손짓을 읽고 있다.`) : null,
  ].filter(Boolean);
}

// 끝에 남는 책 한 권
function bookView(node, s) {
  const b = bookOf(node, s);
  return el('section', { class: 'ks-book', 'aria-label': '두 사람이 적은 책' },
    el('h3', {}, b.title), el('p', { class: 'ks-vol' }, b.vol), el('p', { class: 'ks-by' }, b.by),
    b.rows.length ? el('div', { class: 'ks-rows', tabindex: '0' }, b.rows.map((r) => el('div', {}, el('small', {}, `${r.ch}챕터 · ${r.at} · ${r.who}`), el('p', {}, r.t)))) : null,
    el('div', { class: 'ks-first' }, el('small', {}, `${b.firstLabel} · ${b.firstBy}`), el('p', {}, b.first)),
    el('p', { class: 'hint' }, b.tail),
    el('button', { type: 'button', on: { click: () => downloadBook(node, s) } }, node.book.save || '이 책을 내려받는다'));
}
// 두 사람이 적은 책 읽기: 든 사람은 글을 보고, 적은 사람은 어디서 적었는지 고른다
function pagesPanel(node, j, s, me, act, goBtn, waitNote) {
  const D = node.pages, t = j?.pg, mine = s.players[me], partner = s.players[other(me)], alone = partner.dead;
  if (!t) return [waitNote('책장을 넘기는 중')];
  const src = (k) => D.src.find((x) => x.key === k), txt = (q) => s.names?.[`${q.key}_${q.by}`] || '', name = (c) => [mine, partner].find((x) => x.charId === c)?.char.name || '';
  const para = (L) => (L || []).map((x) => lineEl(x, s, me));
  const done = t.log.length ? el('div', { class: 'pg-done' }, t.log.map((l) => { const q = t.list[l.i]; return el('i', { class: l.ok ? 'ok' : 'no', title: pageBy(src(q.key).at, q.by) }, `${src(q.key).ch}`); }), el('span', {}, `어디서 적었는지 맞힌 쪽 ${t.hit}/${t.list.length}`)) : null;
  if (t.over) return [done, ...(t.list.length ? para(D.end[t.end]?.text) : para(D.none)), goBtn(D.doneLabel || '책장을 넘긴다')].filter(Boolean);
  const q = t.list[t.i], x = src(q.key), wrote = q.by === mine.charId, last = t.log[t.log.length - 1];
  const sheet = (body) => el('div', { class: 'pg-sheet' }, el('small', {}, `${t.i + 1}/${t.list.length}쪽 · ${name(q.by)}의 글씨`), body);
  if (t.shown) return [done,
    sheet([el('p', { class: 'pg-text' }, txt(q)), el('p', { class: 'pg-at' }, `${pageBy(x.at, q.by)} (${x.ch}챕터)`)]),
    ...para((last.ok ? D.ok : D.no)[t.i % (last.ok ? D.ok : D.no).length]), ...para(pageBy(x.note, q.by)),
    el('div', { class: 'pg-turn' }, el('button', { type: 'button', class: 'primary', on: { click: () => act({ type: 'pages', op: 'turn', i: t.i }) } }, t.i + 1 >= t.list.length ? '책을 무릎에 내려놓는다' : '다음 쪽으로 넘긴다'))].filter(Boolean);
  return [done,
    el('p', { class: 'mode-note' }, alone ? D.how.wrote : wrote ? D.how.wrote : D.how.read),
    wrote && !alone ? sheet(el('p', { class: 'pg-hid' }, `글은 ${partner.char.name}에게만 보인다. 읽어 달라고 하면 된다.`)) : sheet([el('p', { class: 'pg-text' }, txt(q)), alone ? null : el('p', { class: 'hint' }, `${partner.char.name}에게 소리 내어 읽어 준다. 채팅으로 옮겨 적어도 되고, 흉내를 내도 된다.`)]),
    wrote || alone ? el('div', { class: 'pg-opts' }, el('b', {}, '어디서 적은 글인가'), q.opts.map((k) => el('button', { type: 'button', on: { click: () => act({ type: 'pages', op: 'pick', i: t.i, v: k }) } }, pageBy(src(k).at, q.by)))) : waitNote(`${partner.char.name}이(가) 어디서 적은 글인지 떠올리는 중이다.`),
  ].filter(Boolean);
}

// 보정 없는 주사위: 한 사람이 수를 부르고 한 사람이 던진다. 나온 눈이 그대로 남는다
function tossPanel(node, j, s, me, act, goBtn, waitNote) {
  const S = node.toss, t = j?.ts || newToss();
  const mine = s.players[me], partner = s.players[other(me)], alone = partner.dead;
  const caller = alone || mine.charId === S.who.call, thrower = alone || mine.charId === S.who.throw;
  const T = S.tiers[t.tier], para = (L) => (L || []).map((x) => lineEl(x, s, me));
  if (t.over) return [
    el('div', { class: `ts-roll${t.hit ? ' hit' : ''}` }, el('div', { class: 'die ts-die' }, String(t.n)), el('div', {}, el('b', {}, `부른 수 ${t.call}`), el('p', { class: 'hint' }, '보정 없음. 다시 굴리지 않음.'))),
    ...para(T.text), ...(t.hit ? para(S.hit.text) : []), ...para(S.after), goBtn(S.doneLabel || '주사위를 줍는다')].filter(Boolean);
  return [
    el('p', { class: 'mode-note' }, S.how[mine.charId]),
    caller ? el('div', { class: 'ts-call' }, el('b', {}, S.ask.call), el('div', { class: 'ts-nums' }, Array.from({ length: 20 }, (_, i) => el('button', { type: 'button', class: t.call === i + 1 ? 'on' : '', 'aria-pressed': String(t.call === i + 1), 'aria-label': `${i + 1}을(를) 부른다`, on: { click: () => act({ type: 'toss', op: 'call', v: i + 1 }) } }, String(i + 1))))) : null,
    t.call != null ? el('div', { class: 'sl-note said' }, el('p', {}, `부른 수는 ${t.call}이다.`), ...para(S.before)) : !caller ? waitNote(`${partner.char.name}이(가) 수를 고르고 있다.`) : null,
    thrower ? el('div', { class: 'ts-throw' }, el('button', { type: 'button', class: 'primary', disabled: t.call == null, on: { click: () => act({ type: 'toss', op: 'throw' }) } }, S.ask.throw)) : t.call != null ? waitNote(`${partner.char.name}이(가) 던지려고 한다. 그 전까지는 수를 바꿀 수 있다.`) : null,
  ].filter(Boolean);
}

// 일곱 시계의 전화: 한 사람은 무슨 일을 한 사람인지, 한 사람은 무엇을 부탁할지 고른다. 단서는 서로 상대에게 있다
const dialFace = (h, m) => {
  const hand = (a, len, w) => { const r = (a - 90) * Math.PI / 180; return `<line x1="20" y1="20" x2="${(20 + Math.cos(r) * len).toFixed(1)}" y2="${(20 + Math.sin(r) * len).toFixed(1)}" stroke="#2c2f45" stroke-width="${w}" stroke-linecap="round"/>`; };
  const ticks = Array.from({ length: 12 }, (_, i) => { const r = i * Math.PI / 6; return `<circle cx="${(20 + Math.cos(r) * 15.4).toFixed(1)}" cy="${(20 + Math.sin(r) * 15.4).toFixed(1)}" r="${i % 3 ? 0.7 : 1.2}" fill="#8b8fa8"/>`; }).join('');
  return `<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="18.4" fill="#fffdf6" stroke="#4b4f6b" stroke-width="2"/>${ticks}${hand((h % 12) * 30 + m / 2, 9, 2.6)}${hand(m * 6, 14, 1.6)}<circle cx="20" cy="20" r="1.8" fill="#b0302a"/></svg>`;
};
function dialsPanel(node, j, s, me, ctx, act, goBtn, waitNote) {
  const D = node.dials, t = j?.dl || newDials();
  const mine = s.players[me], partner = s.players[other(me)], alone = partner.dead;
  const call = D.calls[t.i];
  const strip = el('div', { class: 'dl-strip', role: 'list' }, D.faces.map((f) => {
    const n = D.calls.findIndex((c) => c.id === f.id), l = t.log.find((x) => x.id === f.id);
    const up = l ? (l.up ? 'up' : 'late') : meets(f.up, ctx) && f.up ? 'up' : f.done ? 'late' : '';
    const box = el('div', { class: `dl-face ${up}${call && call.id === f.id ? ' now' : ''}`, role: 'listitem' });
    const pic = el('span', { class: 'dl-dial' }); pic.innerHTML = dialFace(f.h, f.m);
    box.append(pic, el('b', {}, f.name), el('small', {}, f.zone), el('em', {}, up === 'up' ? '⚑ 올랐다' : up === 'late' ? (l ? '늦게 오른다' : f.done) : call && call.id === f.id ? '통화 중' : n > t.i ? '아직' : f.wait || '아직'));
    return box;
  }));
  if (D.facesNote) strip.append(el('p', { class: 'hint dl-note' }, D.facesNote));
  const last = t.log[t.log.length - 1];
  const said = last ? el('div', { class: `vc-log ${last.up ? 'ok' : 'no'}` }, last.text.map((x) => lineEl(x, s, me))) : null;
  if (t.over) return [strip, said, ...(D.end[t.end]?.text || []).map((x) => el('p', { class: 'ch-text' }, fillText(x, s, me))), goBtn(D.doneLabel || '수화기를 내려놓는다')].filter(Boolean);
  const part = (k) => {
    const own = alone || mine.charId === D.who[k], Q = call[k], pick = Q.opts.find((o) => o.id === t.pick[k]);
    return el('div', { class: `dl-part${own ? ' mine' : ''}` },
      own ? el('div', { class: 'tea-pick' }, el('b', {}, Q.ask), el('div', { class: 'vc-opts' }, Q.opts.map((o) => el('button', { type: 'button', class: t.pick[k] === o.id ? 'on' : '', 'aria-pressed': String(t.pick[k] === o.id), on: { click: () => act({ type: 'dials', op: 'pick', i: t.i, k, id: o.id }) } }, fillText(o.t, s, me))))) : null,
      !own || alone ? el('div', { class: 'tea-seen' }, el('b', {}, alone ? '눈과 귀에 들어온 것' : k === 'deed' ? '이쪽에만 보이는 것' : '이쪽에만 들리는 것'), el('p', {}, fillText(Q.clue, s, me)), !alone ? el('p', { class: 'hint' }, `${partner.char.name}이(가) 고르는 중: ${Q.ask}${pick ? ` → ${pick.t}` : ''}`) : null) : null);
  };
  const ready = t.pick.deed && t.pick.plea;
  const order = mine.charId === D.who.deed ? ['plea', 'deed'] : ['deed', 'plea'];
  return [
    t.i === 0 ? el('p', { class: 'mode-note' }, D.how[mine.charId]) : null, strip, said,
    el('div', { class: 'sl-top' }, el('b', {}, `${call.name} · ${call.at}`), el('span', {}, `${t.i + 1}번째 전화 / ${D.calls.length}통`)),
    ...call.text.map((x) => lineEl(x, s, me)),
    ...order.map(part),
    ready ? el('button', { type: 'button', class: `primary${t.ok[me] ? ' on' : ''}`, on: { click: () => act({ type: 'dials', op: 'go', i: t.i }) } }, t.ok[me] ? '기다린다 (다시 누르면 무른다)' : '수화기에 대고 말한다') : null,
    ready && !alone && t.ok[other(me)] && !t.ok[me] ? waitNote(`${partner.char.name}은(는) 준비됐다.`) : null,
  ].filter(Boolean);
}
// 괜찮다는 다섯 도시: 손 셋을 어디에 보낼지. 한 사람은 소리만, 한 사람은 화면만 받는다
function dispatchPanel(node, j, s, me, act, goBtn, waitNote) {
  const D = node.dispatch, t = j?.dp || newDispatch();
  const mine = s.players[me], partner = s.players[other(me)], alone = partner.dead;
  const handOf = (c) => D.hands.find((h) => t.put[h.id] === c.id);
  if (t.over) {
    return [el('div', { class: 'dp-list' }, t.log.map((l) => {
      const c = D.cities.find((x) => x.id === l.city), h = D.hands.find((x) => x.id === l.hand);
      return el('div', { class: `dp-city done${l.hand ? ' sent' : ''}` }, el('div', { class: 'dp-top' }, el('b', {}, c.name), el('small', {}, c.zone), el('em', {}, h ? `← ${h.name}` : '제 손으로')), l.text.map((x) => lineEl(x, s, me)));
    })), ...(D.end[t.end]?.text || []).map((x) => el('p', { class: 'ch-text' }, fillText(x, s, me))), goBtn(D.doneLabel || '일어선다')];
  }
  const ear = alone || mine.charId === D.who.ear, eye = alone || mine.charId === D.who.eye;
  const left = D.hands.filter((h) => !t.put[h.id]);
  return [
    el('p', { class: 'mode-note' }, D.how[mine.charId]),
    el('div', { class: 'dp-hands' }, D.hands.map((h) => { const c = D.cities.find((x) => x.id === t.put[h.id]); return el('div', { class: `dp-hand${c ? ' set' : ''}` }, el('b', {}, h.name), el('span', {}, h.t), el('em', {}, c ? `→ ${c.name}` : '아직 서울에 있다')); })),
    el('div', { class: 'dp-list' }, D.cities.map((c) => {
      const h = handOf(c);
      return el('div', { class: `dp-city${h ? ' sent' : ''}` },
        el('div', { class: 'dp-top' }, el('b', {}, c.name), el('small', {}, c.zone), h ? el('em', {}, `← ${h.name}`) : null),
        ...c.say.map((x) => lineEl(x, s, me)),
        s.flags[`late_${c.id}`] && c.late ? el('p', { class: 'hint' }, c.late) : null,
        ear ? el('p', { class: 'dp-clue' }, el('b', {}, '소리 '), fillText(c.ear, s, me)) : null,
        eye ? el('p', { class: 'dp-clue eye' }, el('b', {}, '화면 '), fillText(c.eye, s, me)) : null,
        el('div', { class: 'dp-send' }, D.hands.map((x) => el('button', { type: 'button', class: h?.id === x.id ? 'on' : '', 'aria-pressed': String(h?.id === x.id), on: { click: () => act({ type: 'dispatch', op: 'put', hand: x.id, city: c.id }) } }, x.name))));
    })),
    left.length ? el('p', { class: 'hint' }, `아직 갈 데를 못 정한 손: ${left.map((h) => h.name).join(', ')}`)
      : el('button', { type: 'button', class: `primary${t.ok[me] ? ' on' : ''}`, on: { click: () => act({ type: 'dispatch', op: 'go' }) } }, t.ok[me] ? '기다린다 (다시 누르면 무른다)' : D.sendLabel || '이대로 보낸다'),
    !left.length && !alone && t.ok[other(me)] && !t.ok[me] ? waitNote(`${partner.char.name}은(는) 이대로 보내자고 한다.`) : null,
  ].filter(Boolean);
}
// 두 집의 신문: 가로 열쇠는 한 사람, 세로 열쇠는 다른 사람만 읽는다. 칸은 함께 채운다
function crossPanel(node, j, s, me, act, goBtn, waitNote) {
  const D = node.cross, t = j?.cx || newCross();
  const mine = s.players[me], partner = s.players[other(me)], alone = partner.dead;
  const own = (w) => alone || D.who[w.dir] === mine.charId;
  const seen = crossOpen(D, t), at = {}, no = {};
  for (const w of D.words) crossCells(w).forEach((c, i) => { const k = `${c.x},${c.y}`; (at[k] ||= []).push(w); if (!i) no[k] = w.no; });
  const sk = `cross:${j?.node}`;
  let sel = D.words.find((w) => w.id === ui.crossSel?.[sk]);
  if (!sel || t.got[sel.id]) sel = t.over ? null : D.words.find((w) => !t.got[w.id] && own(w)) || D.words.find((w) => !t.got[w.id]);
  const pick = (id) => { (ui.crossSel ||= {})[sk] = id; ui.rerender?.(); setTimeout(() => $('cross-input')?.focus({ preventScroll: true }), 0); };
  const inSel = new Set(sel ? crossCells(sel).map((c) => `${c.x},${c.y}`) : []);
  const cells = [];
  for (let y = 0; y < D.h; y++) for (let x = 0; x < D.w; x++) {
    const k = `${x},${y}`, ws = at[k];
    if (!ws) { cells.push(el('i', { class: 'cx-none' })); continue; }
    const next = ws.find((w) => !t.got[w.id] && own(w)) || ws.find((w) => !t.got[w.id]);
    cells.push(el('button', { type: 'button', class: `cx-cell${inSel.has(k) ? ' on' : ''}${seen[k] ? ' set' : ''}${t.open[k] && !ws.some((w) => t.got[w.id]) ? ' peek' : ''}`, disabled: !next || t.over, 'aria-label': `${y + 1}째 줄 ${x + 1}째 칸 ${seen[k] || '빈칸'}`, on: { click: () => next && pick(next.id) } }, no[k] ? el('small', {}, no[k]) : null, seen[k] || ''));
  }
  const grid = el('div', { class: 'cx-grid', style: `--cx:${D.w}` }, cells);
  if (t.over) return [grid, ...(D.end[t.end]?.text || []).map((x) => el('p', { class: 'ch-text' }, fillText(x, s, me))), goBtn(D.doneLabel || '신문을 접는다')];
  const dk = `cross:${sel?.id}`;
  const input = el('input', { id: 'cross-input', maxlength: '12', autocomplete: 'off', placeholder: `${[...(sel?.a || '')].length}글자` });
  input.value = ui.drafts[dk] || '';
  input.addEventListener('input', () => { ui.drafts[dk] = input.value; });
  const put_ = (e) => { e?.preventDefault(); const v = input.value.trim(); if (v) { ui.drafts[dk] = ''; act({ type: 'cross', op: 'put', id: sel.id, text: v }); } };
  const name = (w) => `${w.dir === 'a' ? '가로' : '세로'} ${w.no}`;
  const L = t.last, lw = L && D.words.find((w) => w.id === L.id);
  const cost = D.peek?.mp ?? 5;
  const shape = (w) => crossCells(w).map((c) => seen[`${c.x},${c.y}`] || '□').join('');
  const clue = (w) => el('button', { type: 'button', class: `cx-clue${sel?.id === w.id ? ' on' : ''}${t.got[w.id] ? ' done' : ''}`, disabled: Boolean(t.got[w.id]), on: { click: () => pick(w.id) } }, el('b', {}, name(w)), el('span', {}, own(w) ? fillText(w.clue, s, me) : `열쇠는 ${partner.char.name}의 신문에 있다.`), el('em', {}, t.got[w.id] ? w.a : shape(w)));
  const byNo = (a, b) => a.no - b.no, A = D.words.filter(own).sort(byNo), B = D.words.filter((w) => !own(w)).sort(byNo);
  return [
    el('p', { class: 'mode-note' }, D.how[mine.charId]),
    grid,
    lw ? el('p', { class: `cx-last${L.peek ? '' : L.ok ? ' ok' : ' bad'}` }, L.peek ? `${s.players[L.by].char.name}이(가) ${name(lw)}의 한 칸을 들추었다.` : L.ok ? `${name(lw)} 「${lw.a}」. 맞다. ${lw.note ? fillText(lw.note, s, me) : ''}` : `${name(lw)} 「${L.text}」. 칸이 글씨를 도로 뱉는다.`) : null,
    sel ? el('div', { class: 'cx-put' }, el('p', {}, el('b', {}, `${name(sel)} · ${[...sel.a].length}글자 `), own(sel) ? fillText(sel.clue, s, me) : `열쇠는 ${partner.char.name}의 신문에 있다. 물어보고 적는다.`, el('em', {}, ` ${shape(sel)}`)),
      el('form', { on: { submit: put_ } }, input, el('button', { type: 'submit', class: 'primary' }, '적는다'), el('button', { type: 'button', disabled: mine.mp < cost, on: { click: () => act({ type: 'cross', op: 'peek', id: sel.id }) } }, `한 칸 들추기 (MP ${cost})`))) : null,
    el('div', { class: 'cx-lists' }, el('div', { class: 'cx-list' }, el('span', { class: 'rl-cap' }, alone ? '두 신문의 열쇠' : `내 신문의 ${A[0]?.dir === 'a' ? '가로' : '세로'} 열쇠`), A.map(clue)),
      B.length ? el('div', { class: 'cx-list' }, el('span', { class: 'rl-cap' }, `${partner.char.name}의 신문에 있는 열쇠`), B.map(clue)) : null),
  ].filter(Boolean);
}
// 빼앗긴 이름: 잃은 사람의 화면에서는 어디에 적혀 있든 그 이름이 □로 보인다
function maskLost(root, s, me, ch) {
  const N = s.battle?.names, D = ch.bosses?.[ch.nodes[s.battleNode]?.boss]?.names, c = N?.cur?.[me];
  if (!root || !D || !c) return;
  const words = nameWords(nameOf(N, D, s, c), false);
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) { const t = maskWords(n.nodeValue, words); if (t !== n.nodeValue) n.nodeValue = t; }
}
// 글 한 줄. {who, t} 꼴이면 말한 사람을 붙인다
const lineEl = (x, s, me) => typeof x === 'string' ? el('p', { class: 'ch-text' }, fillText(x, s, me)) : el('p', { class: 'ch-text dl-say' }, el('b', {}, x.who), ' ', fillText(x.t, s, me));

// 두 개의 마이크: 일곱 도시가 듣는다. 도시마다 목소리가 한 사람에게만 들리고, 대답은 두 사람의 손에 나뉘어 있다
function micsPanel(node, j, s, me, ctx, act, goBtn, waitNote) {
  const M = node.mics;
  const m = j?.m || newMics(node, (c) => meets(c, ctx));
  const mine = s.players[me];
  const partner = s.players[other(me)];
  const alone = partner.dead;
  const nameOf = (id) => s.players[ROLES.find((r) => s.players[r].charId === id)]?.char.name || '';
  const cityName = (id) => M.cities.find((c) => c.id === id)?.name || id;
  const send = (op, x = {}) => act({ type: 'mics', op, ...x });
  const last = m.log[m.log.length - 1];
  const asks = micsAsks(M, m);
  const heard = (c) => alone || m.over || c.ear === mine.charId;
  const map = el('div', { class: 'mc-map' }, M.cities.map((c) => {
    const v = m.mood[c.id];
    const q = !m.over && asks.find((x) => x.city === c.id);
    const lit = v >= M.need;
    const d = last?.move?.[c.id];
    return el('div', { class: `mc-city${heard(c) ? (lit ? ' lit' : '') : ' far'}${q ? ' ask' : ''}` },
      el('div', { class: 'mc-top' }, el('b', {}, c.name),
        heard(c) ? el('span', { class: 'mc-pips', 'data-tip': `${c.name}: 불이 켜지려면 ${M.need}칸` }, Array.from({ length: M.max || 6 }, (_, i) => el('i', { class: `${i < v ? 'on' : ''}${i === M.need - 1 ? ' need' : ''}` }))) : el('small', {}, `${nameOf(c.ear)}에게 들린다`),
        d && heard(c) ? el('small', { class: `mc-d ${d > 0 ? 'up' : 'down'}` }, d > 0 ? `+${d}` : String(d)) : null),
      q ? el('p', {}, heard(c) ? q.q : '무언가를 묻고 있다. 이쪽 귀에는 안 들린다.') : null);
  }));
  const log = last ? el('div', { class: 'fr-log mc-log' }, last.rows.map((r) => el('div', { class: `mc-row ${r.who}` }, el('b', {}, `${nameOf(r.who)}의 마이크 · ${r.label}`), r.text.map((t) => el('p', {}, fillText(t, s, me))))),
    last.missed.length ? el('p', { class: 'ch-warn' }, `대답을 못 들은 도시: ${last.missed.map(cityName).join(', ')}`) : null) : null;
  const head = [el('p', { class: 'mode-note' }, M.how[mine.charId]), m.t === 0 && m.boost?.length ? el('p', { class: 'hint' }, `벌써 귀를 기울이는 곳이 있다: ${m.boost.join(' ')}`) : null, log, map].filter(Boolean);
  if (m.over) {
    const e = (M.end || []).find((x) => m.lit.length >= (x.min || 0));
    return [...head, el('p', { class: 'ch-ask' }, `불이 켜진 도시 ${m.lit.length}/${M.cities.length}${m.lit.length ? `: ${m.lit.map(cityName).join(', ')}` : ''}`), ...(e?.text || []).map((t) => el('p', { class: 'ch-text' }, fillText(t, s, me))), goBtn(M.doneLabel || '마이크에서 물러선다')].filter(Boolean);
  }
  const lines = micsLines(M, m, mine.charId, (c) => meets(c, ctx), alone);
  const picked = m.pick[me];
  const theirs = m.pick[other(me)];
  const theirLine = theirs && (m.t === 0 ? M.open[partner.charId] : M.lines).find((l) => l.id === theirs);
  return [...head,
    el('p', { class: 'ch-ask' }, m.t === 0 ? '마이크가 켜졌다. 무엇을 말할까요?' : `${m.t}/${M.asks.length}번째 말. 어느 물음에 대답할까요?`),
    el('div', { class: 'mc-lines' }, lines.map((l) => el('button', { type: 'button', class: `mc-line${picked === l.id ? ' on' : ''}${l.src ? ' src' : ''}`, on: { click: () => (picked === l.id ? send('back') : send('say', { line: l.id })) } },
      l.tag ? el('span', { class: `mc-tag ${l.tag}` }, M.tags[l.tag]) : null, el('b', {}, l.label), l.hint ? el('span', { class: 'fr-sub' }, l.hint) : null, l.src ? el('span', { class: 'fr-sub' }, `출처: ${cityName(l.src)}`) : null))),
    picked ? waitNote(`${partner.char.name}이(가) 말을 고르기를 기다린다. 다시 누르면 무를 수 있다.`) : theirs ? waitNote(`${partner.char.name}은(는) 정했다: ${theirLine?.tag ? `「${M.tags[theirLine.tag]}」 ` : ''}${theirLine?.label || ''}`) : null,
  ].filter(Boolean);
}

// 맞대어 보기: 위에 질문, 가운데 탁자(두 사람 모두에게 보임), 아래에 내 손에 쥔 단서(나에게만 보임)
function boardPanel(node, j, s, me, ctx, act, goBtn, waitNote) {
  const b = j?.board || newBoard();
  const partner = s.players[other(me)];
  const mine = s.players[me];
  const send = (op, id) => act({ type: 'board', op, id });
  const cardOf = (id) => node.board.cards.find((c) => c.id === id);
  const asks = boardAsks(node, ctxUnion(s));
  const ready = b.q && b.sel.length === 2;
  const doneN = asks.filter((q) => b.solved[q.id]).length;
  const cardBody = (c) => [el('span', { class: 'bd-name' }, c.name), el('span', { class: 'bd-text' }, fillText(c.text, s, me))];

  const questions = el('div', { class: 'bd-asks' }, asks.map((q) => (b.solved[q.id]
    ? el('div', { class: 'bd-ask solved' }, el('span', { class: 'bd-q' }, `✓ ${q.q}`), [].concat(q.text).map((t) => el('p', {}, fillText(t, s, me))))
    : el('button', { type: 'button', class: `bd-ask${b.q === q.id ? ' on' : ''}`, on: { click: () => send('ask', q.id) } }, el('span', { class: 'bd-q' }, `? ${q.q}`)))));

  const table = el('div', { class: 'bd-table' }, b.laid.length
    ? b.laid.map((id) => {
      const c = cardOf(id);
      const owner = c.by === mine.charId ? mine : partner;
      return el('button', { type: 'button', class: `bd-card${b.sel.includes(id) ? ' on' : ''}${owner === mine ? ' mine' : ''}`, on: { click: () => send('sel', id) } },
        el('span', { class: 'bd-by' }, owner.char.name), ...cardBody(c));
    })
    : el('p', { class: 'hint' }, '아직 비어 있다. 아래에서 내 단서를 골라 내려놓으면 두 사람 모두에게 보인다.'));

  const hand = boardHand(node, b, mine.charId, ctx);
  const open = ui.boardOpen;
  const handBox = el('div', { class: 'bd-hand' }, hand.map((c) => el('div', { class: `bd-card hand${open === c.id ? ' on' : ''}` },
    el('button', { type: 'button', class: 'bd-flip', on: { click: () => { ui.boardOpen = open === c.id ? null : c.id; ui.rerender?.(); } } }, ...cardBody(c)),
    open === c.id ? el('div', { class: 'bd-lay' },
      c.warn ? el('p', { class: 'bd-warn' }, fillText(c.warn, s, me)) : null,
      el('button', { type: 'button', class: 'primary', on: { click: () => { ui.boardOpen = null; send('lay', c.id); } } }, '탁자에 내려놓는다')) : null)));

  return [
    el('p', { class: 'mode-note' }, '맞대어 보기: 단서를 내려놓고, 질문 하나와 단서 2장을 고른 뒤 맞대어 보세요. 내려놓지 않은 단서는 상대에게 보이지 않습니다. 한 번 내려놓으면 도로 가져올 수 없어요.'),
    questions,
    el('div', { class: 'bd-head' }, '탁자 위'), table,
    b.note && !b.note.ok ? el('div', { class: 'bd-note' }, b.note.lines.map((t) => el('p', {}, fillText(t, s, me)))) : null,
    el('div', { class: 'more' }, el('button', { type: 'button', class: 'primary', disabled: !ready, on: { click: () => send('try') } },
      ready ? '2장을 맞대어 본다' : !b.q ? '질문을 하나 고르세요' : `단서를 2장 고르세요 (${b.sel.length} / 2)`)),
    hand.length ? el('div', { class: 'bd-head' }, `내 손에 있는 단서 ${hand.length}장 (나에게만 보인다)`) : null, hand.length ? handBox : null,
    goBtn(doneN === asks.length ? '탁자를 정리한다' : `여기까지만 맞춰 보고 정리한다 (${doneN} / ${asks.length})`),
    j?.done?.[other(me)] && !j?.done?.[me] ? waitNote(`${partner.char.name}은(는) 이쯤에서 정리하고 싶어 한다.`) : null,
  ].filter(Boolean);
}

// 하루 고르기: 일이 없는 날, 각자 어떻게 보낼지 고른다. 초대는 받는 쪽이 거절할 수 있다.
const DAY_GROUPS = [['home', '집에서'], ['out', '밖으로'], ['work', '헌터 일']];
function dayPanel(node, j, s, me, ch, ctx, act, goBtn, waitNote) {
  const partner = s.players[other(me)];
  const out = [];
  const mine = j?.res?.[me];
  if (mine) {
    out.push(el('div', { class: 'roll-box' }, rollView(mine, s, me)));
    if (!mine.pending) out.push(goBtn('하루를 마친다'));
    return out;
  }
  const inv = j?.invite;
  if (inv && inv.from !== me && inv.ans == null) {
    out.push(el('div', { class: 'invite-card' },
      el('div', { class: 'ic-head' }, inv.kind === 'spar' ? '대련 신청' : '초대'),
      el('p', {}, inv.kind === 'spar'
        ? `${partner.char.name}이(가) 관리국 훈련장에서 대련하자고 한다. 받으면 오늘은 대련으로 보낸다. 아무도 죽지 않고, 쓰러지면 끝이다.`
        : `${partner.char.name}이(가) 오늘 자기 집에 오지 않겠냐고 물어 왔다. 받으면 오늘은 그 집에서 보낸다.`),
      el('div', { class: 'row' },
        el('button', { type: 'button', class: 'primary', on: { click: () => act({ type: 'dans', yes: true }) } }, '받는다'),
        el('button', { type: 'button', on: { click: () => act({ type: 'dans', yes: false }) } }, '거절한다'))));
    return out;
  }
  const picked = j?.dpicks?.[me];
  if (picked) {
    if (inv && inv.from === me && inv.ans == null) out.push(waitNote(`${partner.char.name}의 답을 기다리는 중…`));
    else out.push(waitNote(partner.dead ? '하루가 흘러간다…' : `${partner.char.name}이(가) 오늘 할 일을 고르는 중…`));
    return out;
  }
  const opts = dayOptionsFor(ch, node, ctx).filter((o) => !(o.invite && partner.dead));
  out.push(el('p', { class: 'mode-note' }, node.prompt || '오늘 하루를 어떻게 보낼지 고르세요. 동료가 무엇을 골랐는지는 하루가 끝나야 압니다. 같은 곳에 가면 우연히 마주칠지도 몰라요.'));
  const groups = [...DAY_GROUPS, ['etc', '그 밖']];
  for (const [g, label] of groups) {
    const list = opts.filter((o) => (o.group || 'etc') === g || (g === 'etc' && !DAY_GROUPS.some(([k]) => k === o.group)));
    if (!list.length) continue;
    out.push(el('h3', { class: 'day-group' }, label), el('div', { class: 'day-opts' }, list.map((o) => el('button', {
      type: 'button', class: 'day-opt', on: { click: () => act({ type: 'dpick', pick: o.id }) },
    }, el('span', { class: 'do-label' }, fillText(o.label, s, me), o.cost ? el('span', { class: 'ck' }, `${fmtG(o.cost)} G`) : null, o.stat ? el('span', { class: 'ck' }, checkLabel(o)) : null),
    o.desc ? el('span', { class: 'do-desc' }, fillText(o.desc, s, me)) : null))));
  }
  return out;
}

// ---------- 돈 보내기: 골드를 누르면 동료에게 이체하는 창 ----------
function payModal(s, me) {
  const modal = $('pay-modal');
  if (!modal) return;
  const p = s.players[me];
  const q = s.players[other(me)];
  if (!ui.pay) { if (!modal.hidden) { modal.hidden = true; put(modal); } return; }
  const close = () => { ui.pay = false; modal.hidden = true; put(modal); };
  const gold = p.gold || 0;
  const amt = () => Math.floor(Number(String(ui.payAmt || '').replace(/[^0-9]/g, '')) || 0);
  const can = () => q && !q.dead && amt() > 0 && amt() <= gold && !p.dead;
  const send = () => { if (!can()) return; ui.act?.({ type: 'pay', amount: amt(), msg: (ui.payMsg || '').trim().slice(0, 100) }); ui.payMsg = ''; close(); };
  const quick = (n) => el('button', { type: 'button', on: { click: () => { ui.payAmt = String(Math.min(gold, amt() + n)); payModal(s, me); } } }, `+${fmtG(n)}`);
  const input = el('input', { type: 'text', inputmode: 'numeric', id: 'pay-amt', value: ui.payAmt || '', placeholder: '보낼 금액 (G)', on: { input: (e) => { ui.payAmt = e.target.value; const ok = can(); $('pay-go').disabled = !ok; $('pay-won').textContent = amt() ? `= ${(amt() * 10000).toLocaleString('ko-KR')}원` : ''; }, keydown: (e) => { if (e.key === 'Enter' && !e.isComposing) { e.preventDefault(); send(); } } } });
  put(modal, el('div', { class: 'modal-back', on: { click: (ev) => { if (ev.target === ev.currentTarget) close(); } } },
    el('div', { class: 'modal pay', role: 'dialog', 'aria-label': '돈 보내기' },
      el('button', { type: 'button', class: 'modal-x', 'aria-label': '닫기', on: { click: close } }, '×'),
      el('h3', {}, `${q?.char?.name || '동료'}에게 돈 보내기`),
      el('p', { class: 'hint' }, `내 돈 ${fmtG(gold)} G (1 G = 1만 원). 보내면 바로 상대 지갑에 들어가고 기록에 남는다.${q?.dead ? ' 동료가 쓰러져 보낼 수 없다.' : ''}`),
      el('div', { class: 'pay-row' }, input, el('span', { class: 'hint', id: 'pay-won' }, amt() ? `= ${(amt() * 10000).toLocaleString('ko-KR')}원` : '')),
      el('div', { class: 'pay-quick' }, [1, 10, 100, 1000, 10000].map(quick), el('button', { type: 'button', on: { click: () => { ui.payAmt = String(gold); payModal(s, me); } } }, '전부')),
      el('input', { type: 'text', maxlength: 100, placeholder: '메모 (안 써도 돼요)', value: ui.payMsg || '', on: { input: (e) => { ui.payMsg = e.target.value; }, keydown: (e) => { if (e.key === 'Enter' && !e.isComposing) { e.preventDefault(); send(); } } } }),
      el('div', { class: 'inv-btns' }, el('button', { type: 'button', class: 'primary', id: 'pay-go', disabled: !can(), on: { click: send } }, '보내기'), el('button', { type: 'button', on: { click: close } }, '취소')))));
  modal.hidden = false;
  setTimeout(() => { const i = $('pay-amt'); if (i && document.activeElement?.tagName !== 'INPUT') i.focus(); }, 0);
}

// ---------- 이야기 화면 ----------

export function renderGame(root, s, me, ch, act) {
  ui.rerender = () => renderGame(root, s, me, ch, act);
  ui.act = act;
  const p = s.players[me];
  const partner = s.players[other(me)];
  const node = sceneFor(ch.nodes[p.at], p.charId);
  const ctx = ctxFor(s, me);
  const card = $('story');
  const focusId = document.activeElement?.id;
  const focused = focusId === 'say-input' || focusId === 'code-input' || focusId === 'chase-input';
  const key = `${p.at}:${p.stage}`;
  plate(node, ch, s, me);
  renderHere(s, me, ch);
  renderVoice(s, me, ch);
  if (!(p.stage === 'battle' && s.battle)) hideBattleSide();
  $('plate').hidden = Boolean(p.stage === 'battle' && s.battle);

  if (s.over === 'dead') {
    put(card, el('h2', {}, 'GAME OVER'), el('div', { class: 'story' },
      line('탑은 아무 일도 없었다는 듯 조용하다. 관리국 기록보관소에 헌터 카드 두 장이 새로 꽂힐 것이다.', s, me),
      line('※ 기록 메뉴에서 두 사람의 마지막 이야기를 읽을 수 있습니다.', s, me)),
    logButton(s, ch),
    continueBtn('처음부터', () => act({ type: 'reload' })));
    return;
  }
  if (p.dead) {
    put(card, el('h2', {}, '숨을 거두다'), el('div', { class: 'story' },
      line(`${p.char.name}의 이야기는 여기서 끝났다.`, s, me),
      line(`${partner.char.name}은(는) 아직 탑 안에 있다. 메시지는 더 이상 닿지 않는다.`, s, me),
      line(s.over === 'clear' ? `※ ${partner.char.name}이(가) 이야기를 끝까지 마쳤습니다. 아래에서 전체 기록을 내려받을 수 있습니다.` : '※ 기록 메뉴에서 동료의 이야기가 이어지는 것을 볼 수 있습니다.', s, me)),
      s.over ? logButton(s, ch) : null);
    return;
  }

  // ----- 만날 곳에 먼저 도착해 기다리는 중 -----
  if (p.stage === 'wait') {
    const carry = p.carry && p.carry.at === p.at ? el('div', { class: 'carry' },
      el('div', { class: 'carry-head' }, `방금 고른 것 · ${fillText(p.carry.label || '', s, me)}`), rollView(p.carry, s, me, undefined, { label: false })) : null;
    put(card, sceneHead(node, s, me), carry, el('div', { class: 'wait-card' },
      el('div', { class: 'big' }, '⋯'),
      el('p', {}, node.apart ? `${partner.char.name}은(는) 다른 자리에 있다. 저쪽의 시각이 따라오면 이어진다…` : `여기서 ${partner.char.name}와(과) 합류한다. 동료가 도착하기를 기다리는 중…`),
      el('p', { class: 'hint' }, '기다리는 동안 메시지를 보내거나 기록을 읽어 보세요. 신호가 없는 곳에서는 메시지가 가지 않습니다.')));
    return;
  }

  // ----- 일상: 이야기가 쉬어 가는 곳 -----
  if (p.stage === 'hub') {
    const pages = pagesOf(node.text, node.views, ctx);
    const bottom = el('div', {});
    if (p.hub?.forced && p.hub.res) bottom.append(el('div', { class: 'day-res urgent' }, el('div', { class: 'ic-head' }, '긴급 호출'), el('div', { class: 'story' }, p.hub.res.lines.map((x) => line(x, s, me)))));
    const wall = wallStrip(s, me, node, ch);
    if (wall) bottom.append(wall);
    bottom.append(hubGoCard(s, me, ch, act));
    if (node.endless) bottom.append(logButton(s, ch), continueBtn('처음부터 다시', () => act({ type: 'reload' })));
    put(card, sceneHead(node, s, me), ...storyPages(key, pages, s, me, bottom));
    return;
  }

  // ----- 이야기의 끝 -----
  if (p.stage === 'end') {
    const pages = pagesOf(node.text, node.views, ctx);
    put(card, sceneHead(node, s, me), ...storyPages(key, pages, s, me, el('div', {},
      partner.stage !== 'end' && !partner.dead ? el('p', { class: 'status-line' }, `${partner.char.name}의 이야기는 아직 이어지는 중이다.`) : null,
      node.book ? bookView(node, s) : null,
      s.over === 'clear' ? logButton(s, ch) : null,
      el('p', { class: 'note' }, node.endNote || '데모는 여기까지입니다. 위의 ‘기록’ 메뉴에서 두 사람의 이야기를 처음부터 읽을 수 있어요.'),
      node.rewind ? el('div', {}, continueBtn(s.rewind?.[me] ? '동료를 기다리는 중…' : (node.rewind.label || '마지막 선택으로 돌아간다'), () => act({ type: 'rewind' }), Boolean(s.rewind?.[me])),
        s.rewind?.[other(me)] && !s.rewind?.[me] ? el('p', { class: 'status-line' }, `${partner.char.name}이(가) 마지막 선택으로 돌아가고 싶어 한다.`) : null) : null,
      continueBtn('처음부터 다시', () => act({ type: 'reload' })))));
    return;
  }

  // ----- 혼자 있는 장면 -----
  if (p.stage === 'rolling' || p.stage === 'result') {
    put(card, sceneHead(node, s, me), el('div', { class: 'roll-box' }, rollView(p.stage === 'rolling' ? { pending: true } : p.result, s, me)),
      p.stage === 'result' ? continueBtn('계속', () => act({ type: 'go' })) : null);
    return;
  }
  if (p.stage === 'read') {
    const pages = pagesOf(node.text, node.views, ctx);
    const bottom = el('div', {});
    bottom.append(...secretCards(p, p.at));
    if (p.stage === 'rolling') {
      bottom.append(el('div', { class: 'roll-box' }, rollView({ pending: true }, s, me)));
    } else if (p.stage === 'result') {
      bottom.append(el('div', { class: 'roll-box' }, rollView(p.result, s, me)));
      bottom.append(continueBtn('계속', () => act({ type: 'go' })));
    } else if (node.type === 'say') {
      bottom.append(sayBox(key, fillText(node.prompt || '할 말을 직접 써 주세요.', s, me), (t) => act({ type: 'say', text: t }), () => act({ type: 'go' }), node.keep ? (node.keepMax || 60) : undefined));
    } else if (node.type === 'code') {
      bottom.append(codeBox(node, p, s, me, act));
    } else if (node.type === 'talk') {
      const npc = npcOf(node, ch);
      const exits = (npc.exits || []).filter((e) => meets(e.if, ctx));
      bottom.append(...talkPanel(p.talk[p.at], s, me, ch, act, { exits, npc }));
    } else if (node.choices?.length) {
      bottom.append(el('div', { class: 'choices' }, node.choices.filter((c) => meets(c.if, ctx))
        .map((c) => choiceButton(c, s, me, { onClick: () => act({ type: 'choose', choice: c.id }) }))));
    } else {
      bottom.append(continueBtn('계속', () => act({ type: 'go' })));
    }
    put(card, sceneHead(node, s, me), hintStrip(s, me, ch, act), wallStrip(s, me, node, ch), ...storyPages(key, pages, s, me, bottom));
    if (focused) refocus();
    return;
  }

  // ----- 함께 있는 장면 -----
  if (p.stage === 'joint' || p.stage === 'battle-intro') {
    const j = s.joint;
    const pages = pagesOf(node.text, node.views, ctx);
    const bottom = el('div', {});
    bottom.append(...secretCards(p, p.at));
    if (j?.said?.length) {
      bottom.append(chatLog(j.said, me, { cls: 'said', keep: `said:${p.at}` }));
    }
    const doneMe = j?.done?.[me];
    const waitNote = (txt) => el('p', { class: 'status-line' }, txt);
    const goBtn = (label = '계속') => continueBtn(doneMe ? (node.apart ? '저쪽의 시각이 따라오기를 기다리는 중…' : '동료를 기다리는 중…') : label, () => act({ type: 'jgo' }), doneMe);
    if (p.at === 'test-end') {
      bottom.append(el('p', { class: 'note' }, '위쪽 막대에서 보스를 고르고 ‘다시 시작’을 누르면 한 번 더 붙어 볼 수 있어요.'));
    } else if (p.stage === 'battle-intro') {
      bottom.append(goBtn('전투 시작'));
    } else if (node.type === 'talk') {
      const npc = npcOf(node, ch);
      const exits = (npc.exits || []).filter((e) => meets(e.if, ctx));
      bottom.append(el('p', { class: 'mode-note' }, `함께 하는 대화: 두 사람의 말이 모두 ${npc.name}에게 들립니다. 대화를 끝내려면 둘 다 같은 행동을 골라야 해요.`));
      bottom.append(...talkPanel(j?.talk, s, me, ch, act, { exits, picks: j?.picks, npc }));
    } else if (node.type === 'say') {
      if (!j?.saidBy?.[me]) {
        bottom.append(sayBox(key, fillText(node.prompt || '할 말을 직접 써 주세요.', s, me), (t) => act({ type: 'say', text: t }), () => act({ type: 'jgo' }), node.keep ? (node.keepMax || 60) : undefined));
      } else {
        bottom.append(el('p', { class: 'note' }, '더 할 말이 있으면 아래 대사칸의 ‘대사’로 이어서 말할 수 있어요.'));
        bottom.append(goBtn());
      }
    } else if (node.type === 'naming') {
      if (!j?.named) bottom.append(namingBox(node, j, s, me, act));
      else bottom.append(el('p', { class: 'status-line' }, `정해진 이름: 「${j.named}」`), goBtn());
    } else if (node.type === 'assign') {
      bottom.append(...assignPanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.type === 'fronts') {
      bottom.append(...frontsPanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.type === 'chase') {
      bottom.append(...chasePanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.type === 'relic') {
      bottom.append(...relicPanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.type === 'mics') {
      bottom.append(...micsPanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.type === 'sail') {
      bottom.append(...sailPanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.type === 'ledger') {
      bottom.append(...ledgerPanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.type === 'vouch') {
      bottom.append(...vouchPanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.type === 'oath') {
      bottom.append(...oathPanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.type === 'tea') {
      bottom.append(...teaPanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.type === 'sham') {
      bottom.append(...shamPanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.type === 'sign') {
      bottom.append(...signPanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.type === 'toss') {
      bottom.append(...tossPanel(node, j, s, me, act, goBtn, waitNote));
    } else if (node.type === 'pages') {
      bottom.append(...pagesPanel(node, j, s, me, act, goBtn, waitNote));
    } else if (node.type === 'dials') {
      bottom.append(...dialsPanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.type === 'cross') {
      bottom.append(...crossPanel(node, j, s, me, act, goBtn, waitNote));
    } else if (node.type === 'dispatch') {
      bottom.append(...dispatchPanel(node, j, s, me, act, goBtn, waitNote));
    } else if (node.type === 'board') {
      bottom.append(...boardPanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.type === 'day') {
      bottom.append(...dayPanel(node, j, s, me, ch, ctx, act, goBtn, waitNote));
    } else if (node.choices?.length) {
      const agree = node.mode === 'agree';
      bottom.append(el('p', { class: 'mode-note' }, agree
        ? '함께 정하는 선택: 같은 것을 골라야 진행됩니다. 의견이 갈리면 한쪽이 강행할 수 있어요 (층마다 2회, 판정 -4).'
        : node.apart ? '같은 시각, 다른 자리: 상대가 무엇을 보고 고르는지 보이지 않습니다. 대신 여기서 낸 소리와 불빛이 저쪽에 닿기도 합니다.'
          : '각자 고르는 선택: 서로 다른 것을 골라도 됩니다. 결과는 각자에게만 보입니다.'));
      const myPick = j?.picks?.[me];
      const theirPick = j?.picks?.[other(me)];
      if (agree) {
        if (!j.shared) {
          bottom.append(el('div', { class: 'choices' }, node.choices.filter((c) => meets(c.if, ctx) || theirPick?.choice === c.id).map((c) => choiceButton(c, s, me, {
            mine: myPick?.choice === c.id, tags: theirPick?.choice === c.id ? ['동료가 고름'] : [], onClick: () => act({ type: 'jpick', choice: c.id }),
          }))));
          if (j.notice) bottom.append(waitNote(j.notice));
          else if (myPick && !theirPick) bottom.append(waitNote(`${partner.char.name}이(가) 고르는 중…`));
          if (myPick && theirPick && myPick.choice !== theirPick.choice) {
            bottom.append(el('div', { class: 'more' }, el('button', {
              type: 'button', class: 'primary force-btn', disabled: p.forceLeft <= 0,
              on: { click: () => act({ type: 'jpick', choice: myPick.choice, force: true }) },
            }, p.forceLeft > 0 ? `내 선택으로 강행하기 (판정 -4 · 남은 ${p.forceLeft}회)` : '이번 층 강행 횟수를 다 썼다'),
              node.splitChoice ? el('button', { type: 'button', class: 'force-btn', disabled: Boolean(j.splitBy?.[me]), on: { click: () => act({ type: 'jsplit' }) } },
                j.splitBy?.[me] ? `${partner.char.name}의 답을 기다리는 중 (둘 다 누르면 결렬)` : '이대로 합의 결렬') : null));
          }
        } else {
          const actor = s.players[j.shared.actor || j.shared.role];
          bottom.append(el('div', { class: 'roll-box' }, rollView(j.shared, s, me, actor?.char.name)));
          if (!j.shared.pending) bottom.append(goBtn());
        }
      } else {
        const mine = j?.res?.[me];
        if (!mine) {
          bottom.append(el('div', { class: 'choices' }, node.choices.filter((c) => meets(c.if, ctx))
            .map((c) => choiceButton(c, s, me, { onClick: () => act({ type: 'jpick', choice: c.id }) }))));
        } else {
          bottom.append(el('div', { class: 'roll-box' }, rollView(mine, s, me)));
        }
        const theirs = j?.res?.[other(me)];
        if (!partner.dead) bottom.append(waitNote(node.apart ? '저쪽에서도 같은 시각이 흐르고 있다.' : theirs && !theirs.pending ? theirs.public : `${partner.char.name}은(는) 아직 무엇을 할지 고르는 중이다.`));
        if (mine && !mine.pending) bottom.append(goBtn());
      }
    } else {
      bottom.append(goBtn());
    }
    put(card, sceneHead(node, s, me), p.stage === 'joint' ? hintStrip(s, me, ch, act) : null, wallStrip(s, me, node, ch), ...storyPages(key, pages, s, me, bottom));
    if (focused) refocus();
    return;
  }

  // ----- 전투 -----
  if (p.stage === 'battle' && s.battle) {
    put(card, ...battleView(s, me, ch, act));
    renderSideLog(s, me);
    maskLost(card, s, me, ch);
    maskLost($('side-log'), s, me, ch);
    spawnPops(s.battle, me);
    return;
  }
  put(card, el('p', { class: 'hint' }, '잠시 기다리는 중…'));
}

function refocus() {
  const ta = $('say-input') || $('code-input') || $('chase-input');
  if (ta) { ta.focus(); ta.setSelectionRange(ta.value.length, ta.value.length); }
}

// ---------- 같은 장소에 있는 사람들 ----------
// 장면의 here(이름 목록)가 있으면 그것을, 없으면 챕터의 places[장소 이름]을 쓴다. 설명은 챕터의 people.
function renderHere(s, me, ch) {
  const box = $('here');
  const p = s.players[me];
  const node = sceneFor(ch.nodes[p.at], p.charId);
  const chap = chapOf(ch, node);
  const names = (p.stage === 'battle' && s.battle) ? [] : (node?.hereBy?.[p.charId] || node?.here || chap.places?.[node?.place] || []);
  const partner = s.players[other(me)];
  const withPartner = !partner.dead && partner.at === p.at && !node?.apart && (node?.joint || node?.type === 'battle');
  const list = [...(withPartner ? [partner.char.name] : []), ...names.filter((n) => n !== p.char.name && n !== partner.char.name)];
  box.hidden = !list.length;
  if (!list.length) return;
  const key = `${p.at}|${list.join(',')}`;
  if (box.dataset.key === key) return;
  box.dataset.key = key;
  put(box, el('h3', {}, '이 장소에 있는 사람'), el('div', { class: 'here-list' }, list.map((n) => {
    const desc = n === partner.char.name ? '동료' : (chap.people?.[n] || ch.people?.[n] || '');
    return el('div', { class: 'here-row' }, face(n, 'here-face') || el('span', { class: 'here-face blank' }, n[0]),
      el('div', {}, el('b', {}, n), desc ? el('span', {}, desc) : null));
  })));
}

// ---------- 대사칸: 대사 / 잡담 / 생각 ----------

// 상대가 치는 중이면 카톡처럼 말풍선에 … 을 띄운다. 게임 상태가 아니라 가벼운 신호로만 오간다.
// 생각칸은 비밀이므로 치고 있다는 것도 알리지 않는다.
const TYPING_KEEP = 6000; // 마지막 신호 뒤 이만큼 지나면 … 을 거둔다
const TYPING_EVERY = 2500; // 계속 치는 동안 다시 알리는 간격
let typedMode = null;
let typedAt = 0;
export function bindTyping(tell, toast) { ui.tellTyping = tell; ui.toast = toast; }
export function noteTyping(mode, text) {
  const m = text && mode !== 'think' ? mode : null;
  if (m === typedMode && (!m || Date.now() - typedAt < TYPING_EVERY)) return;
  typedMode = m;
  typedAt = Date.now();
  ui.tellTyping?.(m);
}
export function partnerTyping(mode, who) {
  clearTimeout(ui.typingOff);
  ui.typing = mode === 'say' || mode === 'ooc' ? { mode, who } : null;
  if (ui.typing) ui.typingOff = setTimeout(() => partnerTyping(null), TYPING_KEEP);
  paintTyping();
}
// 화면을 다시 그릴 때마다 부른다. 대사는 두 사람이 이야기하는 창 끝에, 잡담은 잡담 창 끝에, 그런 창이 없으면 대사칸 위에
export function paintTyping() {
  document.querySelectorAll('.typing-now').forEach((n) => n.remove());
  const t = ui.typing;
  if (!t) return;
  const seen = (n) => n && n.offsetParent !== null;
  const log = t.mode === 'ooc' ? $('ooc-log') : [...document.querySelectorAll('.room-log, .said, #battle-lines')].filter(seen).at(-1);
  const box = seen(log) ? log : $('voice-live');
  if (!box) return;
  const stuck = box.scrollHeight - box.scrollTop - box.clientHeight < 40;
  box.append(el('p', { class: `typing-now ${t.mode}`, 'aria-label': `${t.who}이(가) 쓰는 중` }, face(t.who, 'tl-face'),
    el('span', { class: 'bubble' }, el('span', { class: 'who' }, t.mode === 'ooc' ? `${t.who} · 잡담` : t.who), el('span', { class: 'dots3' }, el('i'), el('i'), el('i')))));
  if (stuck) box.scrollTop = box.scrollHeight;
}

// 잡담 기록: 일지에서 뒤에서부터 모은다
function oocList(p, max = 60) {
  const out = [];
  for (let i = p.journal.length - 1; i >= 0 && out.length < max; i -= 1) if (p.journal[i].k === 'ooc') out.unshift(p.journal[i]);
  return out;
}
// 쓴 말 고치기: 대사칸에 그 말을 불러와 고친다. 쓰던 말은 따로 두었다가 끝나면 돌려놓는다
function startLineEdit(x, mode) {
  const input = $('voice-input');
  if (!input) return;
  const draft = ui.lineEdit ? ui.lineEdit.draft : input.value;
  ui.lineEdit = { lid: x.lid, draft };
  ui.voice = mode;
  noteTyping(null);
  input.value = x.t;
  input.dispatchEvent(new Event('input'));
  ui.voiceRefresh?.();
  $('voice').scrollIntoView({ block: 'nearest' });
  input.focus();
  input.setSelectionRange(input.value.length, input.value.length);
}
function endLineEdit() {
  if (!ui.lineEdit) return;
  const input = $('voice-input');
  input.value = ui.lineEdit.draft;
  ui.lineEdit = null;
  input.dispatchEvent(new Event('input'));
  ui.voiceRefresh?.();
}
function setVoice(mode) {
  endLineEdit();
  ui.voice = mode;
  noteTyping(mode, $('voice-input')?.value.trim());
  ui.voiceRefresh?.();
  $('voice-input')?.focus();
}

export function renderVoice(s, me, ch) {
  const box = $('voice');
  if (!box.dataset.built) {
    box.dataset.built = '1';
    const input = el('textarea', { id: 'voice-input', maxlength: String(SAY_MAX), rows: '2', autocomplete: 'off' });
    const count = el('span', { class: 'say-count', id: 'voice-count' }, `(0)/(${SAY_MAX})`);
    const sendVoice = () => {
      const t = input.value.trim();
      if (!t) return;
      if (ui.lineEdit) {
        ui.act?.({ type: 'line-edit', lid: ui.lineEdit.lid, text: t });
        return endLineEdit();
      }
      input.value = '';
      count.textContent = `(0)/(${SAY_MAX})`;
      noteTyping(null);
      if (ui.voice !== 'ooc') markSend();
      ui.act?.({ type: 'speak', mode: ui.voice, text: t });
    };
    input.addEventListener('input', () => { count.textContent = `(${input.value.length})/(${SAY_MAX})`; if (!ui.lineEdit) noteTyping(ui.voice, input.value.trim()); });
    // Enter로 보내고, Shift+Enter로 줄을 바꾼다
    input.addEventListener('keydown', (e) => { if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); sendVoice(); } else if (e.key === 'Escape' && ui.lineEdit) { e.preventDefault(); endLineEdit(); } });
    const form = el('form', { id: 'voice-form', on: { submit: (e) => { e.preventDefault(); sendVoice(); } } }, input,
      el('div', { class: 'voice-send' }, count, el('button', { type: 'submit', class: 'primary', id: 'voice-send' }, '보내기')));
    box.append(
      el('div', { class: 'voice-head' }, el('b', {}, '대사칸'),
        el('div', { class: 'voice-modes' },
          el('button', { type: 'button', id: 'vm-say', on: { click: () => setVoice('say') } }, '대사'),
          el('button', { type: 'button', id: 'vm-ooc', on: { click: () => setVoice('ooc') } }, '잡담', el('span', { id: 'ooc-badge', class: 'ooc-badge', hidden: true })),
          el('button', { type: 'button', id: 'vm-think', on: { click: () => setVoice('think') } }, '생각'))),
      el('div', { id: 'voice-live', class: 'voice-live chat-log' }),
      el('div', { id: 'voice-edit', class: 'edit-bar', hidden: true }, el('span', {}, '쓴 말을 고치는 중'), el('button', { type: 'button', on: { click: endLineEdit } }, '취소')),
      form,
      el('div', { class: 'voice-hint', id: 'voice-hint' }));
  }
  ui.voiceRefresh = () => renderVoice(s, me, ch);
  const p = s.players[me];
  const node = ch.nodes[p.at];
  $('voice-edit').hidden = !ui.lineEdit;
  $('voice-send').textContent = ui.lineEdit ? '고치기' : '보내기';
  $('vm-say').classList.toggle('on', ui.voice === 'say');
  $('vm-ooc').classList.toggle('on', ui.voice === 'ooc');
  $('vm-think').classList.toggle('on', ui.voice === 'think');
  // 잡담 창: 잡담 탭에서는 전부, 다른 탭에서는 아직 못 읽은 마지막 한 줄만 (누르면 잡담 탭으로)
  const ooc = oocList(p);
  const heard = ooc.filter((e) => e.role !== me).length;
  if (ui.oocSeen === undefined || ui.voice === 'ooc') ui.oocSeen = heard;
  const fresh = Math.max(0, heard - ui.oocSeen);
  const oocKey = `${ui.voice === 'ooc'}|${ooc.length}|${ooc.at(-1)?.t || ''}|${ooc.reduce((n, e) => n + (e.ed || 0), 0)}|${fresh}`;
  const live = $('voice-live');
  // 대사칸이 화면 밖에 있으면(작은 화면) 알림으로도 알린다
  if (fresh > (ui.oocFresh || 0) && box.getBoundingClientRect().top > window.innerHeight) {
    const x = ooc.findLast((e) => e.role !== me);
    ui.toast?.(`잡담 · ${x.who}: ${x.t.slice(0, 60)}`);
  }
  ui.oocFresh = fresh;
  if (live.dataset.key !== oocKey) {
    live.dataset.key = oocKey;
    const last = ooc.findLast((e) => e.role !== me);
    if (ui.voice === 'ooc') {
      const log = el('div', { id: 'ooc-log', class: 'ooc-log' }, ooc.length ? ooc.map((e) => oocLine(e, e.role === me)) : el('p', { class: 'act' }, '아직 나눈 잡담이 없어요.'));
      put(live, log);
      log.scrollTop = log.scrollHeight;
    } else if (fresh && last) {
      const row = oocLine(last, false);
      row.classList.add('peek');
      row.title = '누르면 잡담 탭으로';
      row.addEventListener('click', () => setVoice('ooc'));
      put(live, row);
    } else put(live);
  }
  $('ooc-badge').hidden = !fresh;
  $('ooc-badge').textContent = String(fresh);
  const inJoint = s.joint && s.joint.node === p.at && !node?.apart;
  const talking = node?.type === 'talk' && (node.joint ? inJoint : p.stage === 'read');
  let hint;
  const fighting = p.stage === 'battle' && s.battle;
  const loud = chapOf(ch, node)?.thoughtsLoud;
  if (ui.voice === 'ooc') hint = '잡담: 두 사람 화면에만 보여요. 떨어져 있어도 전해지고, 이야기 속 인물(NPC)은 듣지 못합니다.';
  else if (ui.voice === 'think' && loud) hint = '생각: 이 층에서는 숨긴 말이 소리를 냅니다. 속마음이 동료에게 들려요.';
  else if (ui.voice === 'think') hint = fighting ? '생각: 내 화면에만 말풍선으로 떠오르고 기록에 남습니다.' : '생각: 아무에게도 들리지 않고 내 기록에만 남습니다.';
  else if (fighting) hint = `대사: 전장에서 외칩니다. ${s.players[other(me)].char.name}에게 들리고 말풍선이 떠오릅니다.`;
  else if (talking) hint = `대사: ${npcOf(node, ch).name}에게 들립니다.${node.joint ? ' 동료도 함께 듣습니다.' : ''}`;
  else if (inJoint || (p.stage === 'end' && s.players[other(me)].stage === 'end' && s.players[other(me)].at === p.at)) hint = `대사: 곁에 있는 ${s.players[other(me)].char.name}에게 들립니다.`;
  else if (s.room?.roles?.includes(me) && s.players[me].stage === 'hub') hint = `대사: ${s.room.label}. 곁에 있는 ${s.players[other(me)].char.name}에게 들립니다.`;
  else hint = '대사: 혼자 소리 내어 말합니다. 내 기록에 남아요.';
  $('voice-hint').textContent = hint;
  const input = $('voice-input');
  input.placeholder = { think: '속으로 생각하기…', ooc: '동료와 잡담하기…' }[ui.voice] || '소리 내어 말하기…';
  input.disabled = ui.voice !== 'ooc' && (p.dead || s.over === 'dead');
}

// ---------- 상단과 하단 ----------

// 주머니에 든 회복약 (HP·MP), 약한 것부터
export function pouchPotions(p, ch) {
  const rank = (it) => (it.use.full ? 1000 : it.use.mpFull ? 900 : 0) + (it.use.hp || 0) + (it.use.mp || 0) / 2 + (it.use.mp && !it.use.hp ? 500 : 0);
  return Object.entries(p.pouch || {})
    .map(([id, n]) => [id, n, ch.items[id]])
    .filter(([, n, it]) => n > 0 && it?.use && (it.use.hp || it.use.mp || it.use.full || it.use.mpFull))
    .sort((a, b) => rank(a[2]) - rank(b[2]));
}
export const potShort = (it) => it.short || it.name.replace(/ ?회복(약|제)$/, '');

export function renderHud(s, me, ch) {
  const p = s.players[me];
  const c = p.char;
  const node = ch.nodes[p.at];
  $('hud-portrait').classList.toggle('has-img', Boolean(faceId(c)));
  put($('hud-portrait'), faceId(c) ? faceImg(c) : (c.mark || c.name[0]));
  // 프로필 창: 얼굴이나 이름을 누르면 장비·버프·칭호
  const openProfile = () => { ui.profile = true; renderHud(s, me, ch); };
  $('hud-portrait').onclick = openProfile;
  $('hud-portrait').title = '프로필 (장비 · 버프 · 칭호)';
  // 메인 칭호 하나만 이름 옆에 (나머지는 프로필에서)
  put($('hud-name'), el('button', { type: 'button', class: 'name-btn', title: '프로필 (장비 · 버프 · 칭호)', on: { click: openProfile } }, c.name),
    p.mainTitle ? el('span', { class: 'title-tag main', title: `칭호 ${p.titles.length}개 · 눌러서 프로필 보기`, on: { click: openProfile } }, `「${p.mainTitle}」`)
      : p.titles.length ? el('button', { type: 'button', class: 'title-tag more', title: '메인 칭호 고르기', on: { click: openProfile } }, `칭호 ${p.titles.length}개`) : null);
  const modal = $('profile-modal');
  if (ui.profile) {
    const close = () => { ui.profile = false; modal.hidden = true; put(modal); };
    put(modal, profileModal(s, me, ch, ui.act || (() => {}), close));
    modal.hidden = false;
  } else if (modal && !modal.hidden) { modal.hidden = true; put(modal); }
  payModal(s, me);
  giftPing(s, me, ch);
  $('hud-sub').textContent = c.title?.startsWith(`${c.grade}급`) ? c.title : `${c.grade}급 ${POSITIONS[c.position].name} · ${c.title}`;
  const chap = chapOf(ch, node);
  // 일상에서는 시간이 사람마다 흐르므로 장면에 적힌 날짜 대신 내 시계의 날짜를 쓴다
  const placeText = node?.place || chap.floor;
  $('hud-place').textContent = `◆ ${p.stage === 'hub' && node?.type === 'hub' && p.clock ? `${placeText.split(' · ')[0]} · ${clockLabel(p.clock).date}` : placeText}`;
  const chip = (label, v, title, cls = '') => el('div', { class: `stat-chip ${cls}`, title }, el('b', {}, label), String(v));
  put($('hud-stats'),
    STAT_KEYS.map((k) => chip(STATS[k].name[0], c.stats[k], `${STATS[k].name} ${c.stats[k]} / ${STAT_MAX}`)),
    chip('지', c.int ?? 5, `지능 ${c.int ?? 5} / ${STAT_MAX} (힌트 판정)`, 'int'),
    c.free ? chip(c.free.name[0], c.free.value, `${c.free.name} ${c.free.value} / ${STAT_MAX} (자유 스탯)`, 'free') : null,
    el('button', { type: 'button', class: 'stat-chip gold', title: `가진 돈 ${(p.gold ?? 0).toLocaleString('ko-KR')} G (1 G = 1만 원) · 눌러서 동료에게 보내기`, on: { click: () => { ui.pay = true; ui.payAmt = ''; renderHud(s, me, ch); } } }, el('b', {}, 'G'), fmtG(p.gold ?? 0)),
    // 음식 기운 등 버프·디버프 (누르면 프로필)
    buffList(p, ch, s, me).filter((b) => b.name !== '장비 효과').map((b) => el('button', { type: 'button', class: `stat-chip buff ${b.cond ? `cond ${b.cond}` : b.good ? 'good' : 'bad'}`, title: b.desc, on: { click: openProfile } }, b.cond ? { good: '▲ ', normal: '― ', bad: '▼ ' }[b.cond] : '', b.food ? (b.good ? '🍱 ' : '🤢 ') : '', b.name)));
  // 게임 속 날짜와 시각 (사람마다 따로 흐른다)
  const myClock = p.clock || s.clock || { day: 1, hour: 7 };
  const myWx = p.weather || s.weather || 'clear';
  const ck = clockLabel(myClock);
  // 본 게임: 해가 멎은 데 (node.clockAs = '오후 4시'). 진짜 시각은 뒤에 붙는다
  if (node?.clockAs) { ck.time = `${node.clockAs} (문밖은 ${ck.time.replace(/^(새벽|오전|오후|밤) /, '')})`; ck.dn = '낮'; }
  const wx = WEATHER[myWx] || WEATHER.clear;
  const tod = ck.dn === '밤' ? 'night' : ck.dn === '저녁' ? 'eve' : 'day';
  put($('hud-clock'), el('div', { class: `clock-dn ${tod} wx-${myWx}`, title: `${wx.name} · ${ck.dn}` }, wx.icon[tod]),
    el('div', {}, el('div', { class: 'clock-date' }, ck.date), el('div', { class: 'clock-time' }, `${ck.dn} · ${wx.name} · ${ck.time}`)));
  dayFlash(p);
  ultCutin(s);
  // 빠른 칸: 주머니의 HP 회복약 중 가장 약한 것부터 (비싼 건 아껴 둔다)
  const hpPots = pouchPotions(p, ch).filter(([, , it]) => it.use.hp || it.use.full);
  const quick = hpPots[0];
  const potTotal = hpPots.reduce((n, [, k]) => n + k, 0);
  // 게이지: 장의 meter (하나 또는 여럿). char가 있으면 그 캐릭터 화면에만 보인다
  const meters = [].concat(chap.meter || []);
  for (const m of meters) ui.meterNames = { ...(ui.meterNames || {}), [m.var]: m.label };
  const meterCtx = ctxFor(s, me);
  const myMeters = meters.filter((m) => (!m.char || m.char === p.charId) && meets(m.if, meterCtx));
  const food = Math.round(p.food ?? FOOD_MAX);
  // 전투 중에는 전투 수치(새 공식)를 보여 준다
  const bu = s.phase && s.battle?.units?.find((u) => u.id === me);
  const hv = bu ? [bu.hp, bu.maxHp, bu.mp, bu.maxMp] : [p.hp, p.maxHp, p.mp, p.maxMp];
  put($('hotbar'),
    el('div', { class: 'bars' },
      el('div', { class: 'bar-row' }, el('span', {}, 'HP'), bar(hv[0], hv[1], '', `${hv[0]} / ${hv[1]}`)),
      el('div', { class: 'bar-row' }, el('span', {}, 'MP'), bar(hv[2], hv[3], 'mp', `${hv[2]} / ${hv[3]}`)),
      el('div', { class: 'bar-row food-row', tabindex: '0', 'data-tip': `포만도 ${HUNGRY} 이하면 쉬어도 체력이 돌아오지 않는다` }, el('span', {}, '포만도'),
        bar(food, FOOD_MAX, `food${food <= HUNGRY ? ' low' : ''}`, `${food} / ${FOOD_MAX}${food <= HUNGRY ? ' · 배고픔' : ''}`)),
      ...myMeters.flatMap((m) => {
        // 예전 저장(상한 전)에 100을 넘은 값이 남아 있어도 게이지는 0~최댓값으로 보여 준다
        const mv = m.flags ? m.flags.filter((f) => s.flags[f]).length : Math.max(0, Math.min(m.max ?? 100, p.vars?.[m.var] ?? 0));
        const tip = [m.desc, m.hint].filter(Boolean).join('\n');
        return [
          el('div', { class: 'bar-row meter-row', 'data-tip': tip || null, tabindex: tip ? '0' : null, 'aria-label': tip ? `${m.label} ${mv}. ${tip}` : null }, el('span', {}, m.short || '◇'),
            bar(mv, m.max ?? 100, `meter${m.low != null && mv <= m.low ? ' low' : ''}`, `${m.label} ${mv}${m.unit || ''}`)),
        ];
      })),
    el('div', { class: 'slots' },
      el('button', {
        class: 'slot', type: 'button', title: quick ? `주머니의 「${quick[2].name}」을(를) 바로 쓴다 (전투 밖). 다른 등급은 아이템 창에서` : '주머니에 HP 회복약이 없다',
        disabled: !quick || s.phase || p.dead || p.hp >= p.maxHp, on: { click: () => ui.act?.({ type: 'use', item: quick[0] }) },
      }, quick ? potShort(quick[2]) : '회복약', el('b', {}, String(potTotal))),
      el('div', { class: 'slot', title: '고유 스킬 남은 횟수' }, '스킬', el('b', {}, String(p.uniqueLeft))),
      el('div', { class: 'slot', title: '이번 층 강행 남은 횟수' }, '강행', el('b', {}, String(p.forceLeft)))));
}

// 필살기 컷인: 화면을 가로지르는 띠, 큰 얼굴, 기술 이름. 두 사람 화면에 함께 뜬다
function ultCutin(s) {
  const c = s.battle?.cutin;
  const key = c ? `${s.battle.name}#${c.id}#${c.at || 0}` : null;
  // 처음 받은 상태에 이미 있던 컷인(불러오기·다시 연결)은 띄우지 않는다.
  // 두 컴퓨터의 시계가 달라서 시각으로 거르면 한쪽에만 뜨므로, '처음 본 것인지'로만 고른다
  if (ui.cutSeen === undefined) { ui.cutSeen = key; return; }
  if (!c || ui.cutSeen === key) return;
  ui.cutSeen = key;
  const box = $('ult-cutin');
  if (!box) return;
  const sub = { blast: '필 살 기', buff: '필살기 · 강화', debuff: '필살기 · 약화', spot: '결정적인 순간' }[c.kind] || '필 살 기';
  put(box, el('div', { class: 'uc-flash' }),
    el('div', { class: 'uc-band' },
      el('div', { class: 'uc-lines' }),
      hasFace(c.charId) ? el('img', { class: 'uc-face', src: faceSrc(c.charId), alt: '' }) : null,
      el('div', { class: 'uc-text' },
        el('div', { class: 'uc-sub' }, `${c.who} · ${sub}`),
        el('div', { class: 'uc-name' }, `「${c.name}」`),
        c.line ? el('div', { class: 'uc-line' }, String(c.line).replaceAll('{me}', c.who)) : null)));
  box.className = `ult-cutin k-${c.kind}`;
  box.hidden = false;
  void box.offsetWidth;
  box.classList.add('go');
  bgm.stinger?.();
  clearTimeout(ui.cutT);
  ui.cutT = setTimeout(() => { box.hidden = true; box.classList.remove('go'); }, 2700);
}

// 하루가 넘어가면 화면이 잠깐 어두워지며 날짜가 뜬다 (깜빡이지 않고 한 번 천천히)
function dayFlash(p) {
  const f = p.dayFlash;
  if (!f) { ui.flashSeen ??= null; return; }
  if (ui.flashSeen === f.id) return;
  const first = ui.flashSeen === undefined;
  ui.flashSeen = f.id;
  if (first) return; // 불러오기 직후에는 띄우지 않는다
  const box = $('day-flash');
  put(box, el('div', { class: 'df-date' }, f.date), el('div', { class: 'df-sub' }, `${f.dn} · ${f.time}`));
  box.hidden = false;
  box.classList.remove('go');
  void box.offsetWidth;
  box.classList.add('go');
  clearTimeout(ui.flashT);
  ui.flashT = setTimeout(() => { box.hidden = true; }, 2600);
}

// ---------- 메뉴: 인벤토리 / 기록 / 상태 ----------

export function renderMenus(tab, s, me, ch, act) {
  ui.act = act;
  // 어느 메뉴든 다시 그리기는 지금 열린 메뉴를 다시 그린다 (상점 분류 탭이 안 눌리던 문제)
  ui.rerenderMenus = () => renderMenus(tab, s, me, ch, act);
  const p = s.players[me];
  if (tab === 'inv') {
    const typing = document.activeElement?.id === 'gift-msg';
    ui.rerenderMenus = () => renderMenus(tab, s, me, ch, act);
    put($('tab-inv'), itemsTab(s, me, ch, act));
    if (typing) { const t = $('gift-msg'); if (t) { t.focus(); t.setSelectionRange(t.value.length, t.value.length); } }
    return;
  }
  if (tab === 'memo') { put($('tab-memo'), memoTab(s, me, ch, act)); return; }
  if (tab === 'daily') { put($('tab-daily'), dailyTab(s, me, ch, act)); return; }
  if (tab === 'shop') { put($('tab-shop'), shopTab(s, me, ch, act)); return; }
  if (tab === 'rec') {
    const who = ui.rec === 'me' ? me : other(me);
    const q = s.players[who];
    const mineView = who === me;
    const rerender = () => renderMenus(tab, s, me, ch, act);
    const tabs = el('div', { class: 'rec-tabs' },
      el('button', { type: 'button', class: mineView ? 'on' : '', on: { click: () => { ui.rec = 'me'; rerender(); } } }, `${p.char.name}의 이야기`),
      el('button', { type: 'button', class: mineView ? '' : 'on', on: { click: () => { ui.rec = 'partner'; rerender(); } } }, `${s.players[other(me)].char.name}의 이야기`));
    let from = 0;
    const chapters = q.records.map((r, i) => {
      const entries = r.entries || q.journal.slice(from, from + r.count);
      from += r.count;
      const k = `${who}:${i}`;
      const open = ui.recOpen?.[k] ?? (!mineView && i === q.records.length - 1);
      const d = recChapter(r.title, entries, mineView, open);
      d.addEventListener('toggle', () => { (ui.recOpen ||= {})[k] = d.open; });
      return d;
    });

    put($('tab-rec'), el('div', { class: 'panel' }, el('h2', {}, '기록'),
      el('p', { class: 'hint' }, mineView
        ? '한 층이나 탑 밖의 이야기 한 편이 끝날 때마다, 그동안 본 장면과 고른 행동, 직접 한 말과 생각이 한 장의 소설로 묶입니다. 지금 진행 중인 이야기는 끝나야 여기에 실려요. 방금 지나온 장면은 이야기 화면의 ‘직전 장면 다시 보기’로 볼 수 있습니다.'
        : '동료의 이야기도 한 층이 끝나야 읽을 수 있어요. 속마음과 비밀 정보는 보이지 않습니다.'),
      tabs,
      chapters.length ? chapters : el('p', { class: 'hint' }, '아직 끝난 이야기가 없다. 첫 층이 끝나면 여기에 실린다.'),
      s.over ? logButton(s, ch) : null));
    return;
  }
  if (tab === 'stat') {
    const c = p.char;
    const sk = c.kit ? null : skillOf(c);
    put($('tab-stat'),
      el('div', { class: 'panel sheet' },
        el('div', { class: 'sheet-head' }, portrait(c), el('div', {}, el('div', { class: 'nameplate' }, c.name), el('div', { class: 'hint' }, `${c.age}세 · ${c.title}`))),
        el('dl', {},
          el('dt', {}, '등급'), el('dd', {}, `${c.grade}급`),
          el('dt', {}, '포지션'), el('dd', {}, POSITIONS[c.position]?.name || c.position),
          el('dt', {}, '이능력'), el('dd', {}, `「${c.abilityName}」${SKILL_TYPES[c.skillType] ? ` · ${SKILL_TYPES[c.skillType].name}` : ''}`),
          ...(c.kit ? [...c.kit.flatMap((k) => [el('dt', {}, k.tag), el('dd', {}, el('b', {}, `「${k.name}」`), ` ${k.kind ? `[${k.kind}] ` : ''}MP ${k.mp || 0}${k.range != null ? ` · 사거리 ${k.range}칸` : ''}. ${k.desc}`)]),
              c.ult ? el('dt', {}, '필살기') : null, c.ult ? el('dd', {}, el('b', {}, `★ 「${c.ult.name}」`), ` ${c.ult.desc}`) : null,
              c.passiveText ? el('dt', {}, '패시브') : null, c.passiveText ? el('dd', {}, c.passiveText) : null]
            : [el('dt', {}, '고유 스킬'), el('dd', {}, `「${c.skillName}」 ${sk.name}. ${sk.desc}`),
              c.ult ? el('dt', {}, '필살기') : null, c.ult ? el('dd', {}, `「${c.ult.name}」 전투마다 ${c.ult.uses}회. ${c.ult.desc}`) : null]),
          el('dt', {}, 'HP / MP'), el('dd', {}, `${p.hp}/${p.maxHp} · ${p.mp}/${p.maxMp}`)),
        el('div', { class: 'stats4' }, STAT_KEYS.map((k) => el('div', {}, el('b', {}, String(c.stats[k])), STATS[k].name)),
          el('div', {}, el('b', {}, String(c.int ?? 5)), '지능'),
          c.free ? el('div', { class: 'free' }, el('b', {}, String(c.free.value)), `${c.free.name} (자유)`) : null,
          ...Object.entries(c.extra || {}).filter(([k]) => k !== c.free?.key).map(([k, v]) => el('div', {}, el('b', {}, String(v)), k === 'cook' ? '요리' : k))),
        el('p', { class: 'hint' }, `능력치는 최대 ${STAT_MAX}. 판정은 d20 + 능력치의 절반. 목표는 보통 15 · 어려움 22 · 매우 어려움 28 · 극한 33. 지능은 ‘힌트 찾기’에, 자유 스탯은 그 능력이 쓰이는 이야기 속 판정에 쓴다. 참고로 같은 등급 헌터의 평균은 E 2 · D 6 · C 12 · B 20 · A 28 · S 38, 일반인은 1이다.`),
        el('dl', {}, el('dt', {}, '돈'), el('dd', {}, `${fmtG(p.gold ?? 0)} G (1 G = 1만 원)`), el('dt', {}, '포만도'), el('dd', {}, `${Math.round(p.food ?? 100)} / ${FOOD_MAX}${(p.food ?? 100) <= HUNGRY ? ' · 배가 고파 쉬어도 체력이 돌아오지 않는다' : ''}`),
          p.vars?.afterOver ? el('dt', {}, '과부하 후유증') : null, p.vars?.afterOver ? el('dd', { class: 'warn' }, `「${AFTER_NAMES[p.vars.afterOver.lv]}」 · 다음 전투 ${p.vars.afterOver.left}번까지 · ${AFTER_DESC[p.vars.afterOver.lv].split('. ').slice(1).join('. ')}`) : null,
          p.meal ? el('dt', {}, '음식 기운') : null, p.meal ? el('dd', {}, `${MEALS[p.meal.kind]?.name || ''} (${p.meal.name}): ${MEALS[p.meal.kind]?.desc || ''}`) : null,
          el('dt', {}, '장비'), el('dd', {}, equippedIds(p).length ? `${equippedIds(p).map((id) => ch.items[id]?.name || id).join(', ')} · ${fxText(eqFxOf(p, ch))}` : '없음 (얼굴이나 이름을 누르면 프로필 창에서 장착)')),
        Object.keys(p.rel || {}).length ? el('h3', {}, `NPC 신뢰도 (${p.char.name})`) : null,
        Object.keys(p.rel || {}).length ? el('div', { class: 'rel-list' }, Object.entries(p.rel).map(([k, v]) => el('span', { class: 'tag' }, `${NPC_NAMES[k] || k} ${v > 0 ? '+' : ''}${v}`))) : null,
        el('h3', {}, '칭호'),
        p.titles.length ? el('div', {}, p.titles.map((t) => el('span', { class: `tag${p.mainTitle === t ? ' main' : ''}` }, t))) : el('p', { class: 'hint' }, '아직 없다.')),
      el('div', { class: 'panel' }, el('h3', {}, '지나온 이야기'), (c.backstory || []).map((t) => el('p', {}, t))),
      c.known?.length ? el('div', { class: 'panel' }, el('h3', {}, '아는 사람들'), knownPanel(c, true)) : null,
      p.secrets.length ? el('div', { class: 'panel' }, el('h3', {}, '나만 아는 것'),
        el('p', { class: 'hint' }, '털어놓고 싶을 때 ‘공개’를 누르면 상대 화면에 「공유됨」으로 남습니다. 대사칸으로 직접 말해도 됩니다.'),
        p.secrets.map((sec) => secretCard(sec, '비밀 정보'))) : null,
      p.heard?.length ? el('div', { class: 'panel' }, el('h3', {}, '동료가 털어놓은 것'), p.heard.map(heardCard)) : null);
  }
}

// ---------- 아이템: 주머니(한정) · 인벤토리(무한) ----------

// gift: 선물받은 것만 모은 줄 (같은 물건이라도 내가 산 것과 따로 보인다)
function itemRow(id, n, gift, where, s, me, ch, act) {
  const p = s.players[me];
  const it = ch.items[id] || { name: id, desc: '' };
  const harsh = isHarsh(s, me, ch);
  const busy = Boolean(s.phase) || p.dead;
  const canUse = !busy && (!harsh || where === 'pouch');
  const partner = s.players[other(me)];
  const btns = [];
  if (it.food) btns.push(el('button', { type: 'button', class: 'primary', disabled: !canUse, title: s.battle && it.dish ? '전투 중에는 ③ 보조의 「전식」으로 먹어요 (주머니에 있어야 해요)' : '', on: { click: () => act({ type: 'use', item: id, from: where, gift }) } }, '먹기'));
  else if (it.use) btns.push(el('button', { type: 'button', disabled: !canUse, on: { click: () => act({ type: 'use', item: id, from: where, gift }) } }, '사용'));
  else if (it.equip) btns.push(el('button', { type: 'button', class: 'primary', disabled: !canUse, title: '프로필 창에서 자리를 골라 바꿀 수도 있다', on: { click: () => act({ type: 'equip', item: id, from: where, gift }) } }, '장착'));
  if (where === 'pouch') btns.push(el('button', { type: 'button', disabled: busy || harsh, on: { click: () => act({ type: 'stow', item: id, to: 'bag', gift }) } }, '인벤토리로'));
  else btns.push(el('button', { type: 'button', disabled: busy || harsh || pouchCount(p) >= POUCH_MAX, on: { click: () => act({ type: 'stow', item: id, to: 'pouch', gift }) } }, '주머니로'));
  const gkey = `${where}:${id}${gift ? ':g' : ''}`;
  if (!partner.dead && !it.noGift) btns.push(el('button', { type: 'button', class: ui.giftFor === gkey ? 'on' : '', disabled: !canUse, title: `${partner.char.name}에게 준다`, on: { click: () => { ui.giftFor = ui.giftFor === gkey ? null : gkey; ui.rerenderMenus?.(); } } }, '선물'));
  const tier = it.food?.tier;
  // 선물받은 물건: 표시를 누르면 받은 메시지를 다시 본다
  const notes = gift ? giftsIn(p, id, where) : [];
  const giftTag = notes.length ? el('button', { type: 'button', class: 'gift-tag', title: '선물받은 물건. 눌러서 메시지 보기', on: { click: () => { ui.giftOpen = ui.giftOpen === gkey ? null : gkey; ui.rerenderMenus?.(); } } }, `🎁 ${notes.at(-1).from}`) : null;
  const giftBox = ui.giftFor === gkey ? el('form', { class: 'gift-form', on: { submit: (e) => {
    e.preventDefault();
    const msg = (ui.giftMsg || '').trim().slice(0, 200);
    act({ type: 'gift', item: id, msg, from: where, gift }); ui.giftFor = null; ui.giftMsg = '';
  } } },
    el('textarea', { id: 'gift-msg', rows: 2, maxlength: 200, placeholder: `${partner.char.name}에게 보낼 메시지 (안 써도 돼요)`, value: ui.giftMsg || '', on: { input: (e) => { ui.giftMsg = e.target.value; }, keydown: (e) => { if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); e.target.form?.requestSubmit(); } } } }),
    el('button', { type: 'submit', class: 'primary' }, `${partner.char.name}에게 보내기`)) : null;
  // 버리기: 실수로 버리지 않게 한 번 더 묻는다
  const dkey = gkey;
  if (ui.dropAsk === dkey) {
    btns.length = 0;
    btns.push(el('span', { class: 'drop-ask' }, `「${it.name}」 하나를 정말 버릴까?`),
      el('button', { type: 'button', class: 'danger', on: { click: () => { ui.dropAsk = null; act({ type: 'drop', item: id, from: where, gift }); } } }, '버린다'),
      el('button', { type: 'button', on: { click: () => { ui.dropAsk = null; ui.rerenderMenus?.(); } } }, '취소'));
  } else btns.push(el('button', { type: 'button', class: 'ghost icon-btn trash', disabled: busy || (harsh && where === 'bag'), title: '버리기', 'aria-label': '버리기', on: { click: () => { ui.dropAsk = dkey; ui.rerenderMenus?.(); } } }, icon('trash')));
  const noteBox = ui.giftOpen === gkey && notes.length ? el('div', { class: 'gift-notes' }, notes.map((g) => el('p', {}, el('b', {}, `${g.from}${g.date ? ` · ${g.date}` : ''}`), g.msg ? ` ${g.msg}` : ' (메시지 없이 보냈다)'))) : null;
  return el('div', { class: `inv-item${harsh && where === 'bag' ? ' locked' : ''}` },
    itemIcon(id, ch, 'inv-icon') || el('span', { class: 'inv-icon' }),
    el('div', {},
      el('div', { class: 'nm' }, it.name, gift ? el('span', { class: 'gift-mark' }, ` ${GIFT_TAG}`) : null, el('span', { class: 'ct' }, ` ×${n}`), tier ? el('span', { class: `taste t${tier}` }, FOOD_TIERS[tier]) : null, itemTags(it, ch), giftTag),
      el('div', { class: 'ds' }, it.desc || '', it.food ? ` (포만도 +${it.food.sat || 20})` : '', it.equip ? el('div', { class: 'eq-fx' }, fxText(it.equip.fx)) : null),
      noteBox, giftBox),
    el('div', { class: 'inv-btns' }, btns));
}

function itemsTab(s, me, ch, act) {
  const p = s.players[me];
  const harsh = isHarsh(s, me, ch);
  const node = ch.nodes[p.at];
  const pouch = Object.entries(p.pouch || {}).filter(([, n]) => n > 0);
  const bag = Object.entries(p.items || {}).filter(([, n]) => n > 0);
  const out = [el('h2', {}, '아이템')];
  if (harsh) out.push(el('p', { class: 'warn' }, '이곳은 환경이 열악하다. 인벤토리는 꺼낼 수 없고, 주머니에 든 것만 쓸 수 있다.'));
  // 행운: 주변 살피기 (하루 한 번)
  const lk = ch.luck;
  if (lk) {
    const usedToday = p.luckDay === (p.clock?.day ?? 1);
    const res = p.luckRes && p.luckRes.day === p.clock?.day ? p.luckRes : null;
    out.push(el('div', { class: 'luck-box' },
      el('div', { class: 'luck-head' }, el('b', {}, '주변 살피기'), el('span', { class: 'ck' }, `행운 판정 · 목표 ${lk.dc} · 하루 한 번`)),
      el('p', { class: 'hint' }, `길을 가다, 혹은 탑 안에서 발밑을 살핀다. 행운이 좋으면 뭔가 주울지도. (내 행운 보너스 +${checkBonus(statVal(p.char, 'luck'))})`),
      res ? el('div', { class: 'roll-box' }, rollView(res, s, me, undefined, { label: false })) : null,
      el('button', { type: 'button', class: 'primary', disabled: usedToday || Boolean(s.phase) || p.dead, on: { click: () => act({ type: 'luck' }) } }, usedToday ? '오늘은 이미 살펴봤다' : '두리번거린다')));
  }
  if (s.phase === 'battle') out.push(el('p', { class: 'hint' }, '전투 중에는 전투 화면의 버튼으로 주머니의 회복약만 쓸 수 있다.'));
  out.push(el('h3', {}, `주머니 ${pouchCount(p)} / ${POUCH_MAX}`),
    el('p', { class: 'hint' }, '몸에 지니는 물건. 전투 중이나 열악한 곳에서도 쓸 수 있다.'),
    pouch.length ? el('div', { class: 'inv-list' }, splitGifts(p, pouch, 'pouch').map(([id, n, g]) => itemRow(id, n, g, 'pouch', s, me, ch, act))) : el('p', { class: 'hint' }, '비어 있다.'));
  // 인벤토리는 상점처럼 종류별로 본다 (주머니는 그대로)
  const icat = ui.invCat || 'all';
  const icount = (k) => (k === 'all' ? bag.length : bag.filter(([id]) => invCat(ch.items[id]) === k).length);
  if (icat !== 'all' && !icount(icat)) ui.invCat = 'all';
  const icat2 = ui.invCat || 'all';
  const itabs = el('div', { class: 'shop-cats', role: 'tablist' }, INV_CATS.map(([k, name]) => el('button', {
    type: 'button', role: 'tab', class: icat2 === k ? 'on' : '', 'aria-selected': icat2 === k ? 'true' : 'false', disabled: !icount(k),
    on: { click: () => { ui.invCat = k; ui.rerenderMenus?.(); } },
  }, name, el('span', { class: 'ct' }, ` ${icount(k)}`))));
  const ishown = bag.filter(([id]) => icat2 === 'all' || invCat(ch.items[id]) === icat2)
    .sort(([a], [b]) => INV_CATS.findIndex(([k]) => k === invCat(ch.items[a])) - INV_CATS.findIndex(([k]) => k === invCat(ch.items[b])));
  out.push(el('h3', {}, '인벤토리'),
    el('p', { class: 'hint' }, '얼마든지 넣어 둘 수 있는 짐. 주머니가 차면 새로 얻은 물건은 여기로 간다.'),
    bag.length ? itabs : null,
    bag.length ? el('div', { class: 'inv-list' }, splitGifts(p, ishown, 'bag').map(([id, n, g]) => itemRow(id, n, g, 'bag', s, me, ch, act))) : el('p', { class: 'hint' }, '비어 있다.'));
  // 부엌이 있는 곳에서는 요리할 수 있다
  if (node?.kitchen && !harsh) {
    const ids = node.kitchen.recipes || Object.keys(ch.recipes || {});
    const used = p.cooked?.[p.at] || 0;
    const max = node.kitchen.max ?? 2;
    const rares = Object.keys(allItems(p)).filter((id) => ch.items[id]?.rare && haveItem(p, id) > 0);
    if (ui.rare && !rares.includes(ui.rare)) ui.rare = '';
    out.push(el('h3', {}, `요리 · 이곳에서 ${max - used}번 더`),
      el('p', { class: 'hint' }, `요리 판정(d20 + 요리 보너스 ${checkBonus(statVal(p.char, 'cook'))})의 결과로 맛이 정해진다. 평범한 재료로는 ‘맛있음’까지. ‘아주 맛있음’은 게이트나 탑에서 난 희귀 재료를 넣어야 나오고, 희귀 재료에 대성공이 겹치면 ‘천상의 맛’이 된다.`),
      rares.length ? el('label', { class: 'rare-pick' }, '희귀 재료 ',
        el('select', { on: { change: (e) => { ui.rare = e.target.value; } } },
          el('option', { value: '' }, '넣지 않는다'),
          rares.map((id) => { const o = el('option', { value: id }, `${ch.items[id].name} (${haveItem(p, id)})`); if (ui.rare === id) o.selected = true; return o; }))) : null,
      el('div', { class: 'inv-list' }, ids.map((rid) => {
        const rc = ch.recipes[rid];
        if (!rc) return null;
        const needs = Object.entries(rc.needs || {});
        const ok = needs.every(([id, n]) => haveItem(p, id) >= n) && used < max && !s.phase;
        return el('div', { class: 'inv-item' }, itemIcon(`${rid}_3`, ch, 'inv-icon') || itemIcon(`${rid}_g0`, ch, 'inv-icon') || (rc.icon ? itemIcon(rc.icon, ch, 'inv-icon') : null) || el('span', { class: 'inv-icon' }),
          el('div', {}, el('div', { class: 'nm' }, rc.name || ch.items[`${rid}_3`]?.name || rid, el('span', { class: 'ct' }, ` 목표 ${rc.dc ?? 20}`)),
            el('div', { class: 'ds' }, needs.length ? `재료: ${needs.map(([id, n]) => `${ch.items[id]?.name || id} ${haveItem(p, id)}/${n}`).join(', ')}` : '재료 필요 없음')),
          el('div', { class: 'inv-btns' }, el('button', { type: 'button', class: 'primary', disabled: !ok, on: { click: () => act({ type: 'cook', recipe: rid, rare: ui.rare || undefined }) } }, '요리하기')));
      })));
  }
  return el('div', { class: 'panel' }, out);
}

// ---------- 메모: 알게 된 것 ----------

function memoTab(s, me, ch, act) {
  const p = s.players[me];
  const memos = p.memos || [];
  const input = el('input', { maxlength: '200', placeholder: '직접 적어 두기', id: 'memo-input' });
  const star = el('input', { type: 'checkbox', id: 'memo-star' });
  const form = el('form', { class: 'memo-form', on: { submit: (e) => {
    e.preventDefault();
    const t = input.value.trim();
    if (!t) return;
    act({ type: 'memo', text: t, imp: star.checked });
    input.value = '';
  } } }, input, el('label', { class: 'memo-star' }, star, ' 중요'), el('button', { type: 'submit', class: 'primary' }, '적기'));
  const row = (m, i) => el('li', { class: `memo${m.imp ? ' imp' : ''}${m.own ? ' own' : ''}` },
    el('span', { class: 'memo-day' }, clockLabel({ day: m.day || 1, hour: 9 }).date.replace(/ \(.\)/, '')),
    el('span', { class: 'memo-t' }, m.imp ? '★ ' : '', m.t),
    m.own ? el('button', { type: 'button', class: 'memo-del', title: '지우기', on: { click: () => act({ type: 'memo-del', idx: i }) } }, '×') : null);
  // 적힌 장면으로 챕터를 찾는다. 어느 챕터에도 속하지 않는 일상 메모는 바로 앞 메모의 챕터를 따른다
  let last = null;
  const withChap = memos.map((m, i) => { last = ch.nodes[m.at]?.chap || last; return { m, i, chap: last }; });
  // 최신순 (방금 알게 된 것이 맨 위). 지금 챕터의 것만 펼쳐 두고, 지난 챕터의 것은 챕터별로 접어 둔다
  const group = (keep) => {
    const list = withChap.filter(({ m }) => keep(m)).reverse();
    const now = list.filter((x) => x.chap === last);
    const past = [...new Set(list.filter((x) => x.chap !== last).map((x) => x.chap))];
    const ul = (xs) => el('ul', { class: 'memo-list' }, xs.map(({ m, i }) => row(m, i)));
    return [now.length ? ul(now) : null, ...past.map((c) => {
      const xs = list.filter((x) => x.chap === c);
      const id = `${c}:${keep({ imp: true }) ? 'imp' : 'rest'}`;
      return el('details', { class: 'memo-past', open: ui.memoOpen?.[id] ? '' : null, on: { toggle: (e) => { (ui.memoOpen ||= {})[id] = e.target.open; } } },
        el('summary', {}, `${ch.chapters?.[c]?.floor || '지난 이야기'} · ${xs.length}개`), ul(xs));
    })].filter(Boolean);
  };
  const imp = memos.some((m) => m.imp);
  const rest = memos.some((m) => !m.imp);
  return el('div', { class: 'panel' }, el('h2', {}, '메모'),
    el('p', { class: 'hint' }, '이야기에서 알게 된 정보가 저절로 적힌다. 최신순. 지난 챕터에서 적은 것은 챕터 이름을 누르면 펼쳐진다. ★ 중요한 정보에는 핵심 단서와 비밀만 올라간다. 직접 적어 둘 수도 있다 (내가 쓴 메모만 지울 수 있다).'),
    form,
    imp ? [el('h3', {}, '★ 중요한 정보'), ...group((m) => m.imp)] : null,
    (p.docs || []).length ? [el('h3', {}, '보관한 문서 (NPC가 보여 준 것)'), el('div', { class: 'doc-list' }, [...p.docs].reverse().map((d) =>
      el('details', { class: 'doc-item' }, el('summary', {}, `${d.title} · ${d.from}`), docCard(d.title, d.text, `${d.from}이(가) 보여 준 것`))))] : null,
    el('h3', {}, '알게 된 것'),
    rest ? group((m) => !m.imp) : el('p', { class: 'hint' }, '아직 없다.'));
}

// ---------- 상점 ----------

// 상점 분류: 회복(HP·MP) / 음식 / 장비 / 기타
export const SHOP_CATS = [['all', '전체'], ['heal', '회복'], ['food', '음식'], ['equip', '장비'], ['etc', '기타']];
export function shopCat(it) {
  if (it?.cat) return it.cat;
  const u = it?.use || {};
  if (u.hp || u.mp || u.full || u.mpFull || u.cure) return 'heal';
  if (it?.food) return 'food';
  if (it?.equip) return 'equip';
  return 'etc';
}

// 인벤토리 분류: 회복 / 음식 / 장비 / 재료 / 단서·기념품
export const INV_CATS = [['all', '전체'], ['heal', '회복'], ['food', '음식'], ['equip', '장비'], ['mat', '재료'], ['etc', '단서·기타']];
export function invCat(it) {
  if (it?.material || it?.rare) return it?.food ? 'food' : 'mat';
  return shopCat(it);
}

function shopTab(s, me, ch, act) {
  const p = s.players[me];
  const harsh = isHarsh(s, me, ch);
  const closed = harsh || Boolean(s.phase) || p.dead;
  const list = shopFor(s, ch, me);
  const wk = shopWeekOf(s, me);
  const next = clockLabel({ day: (wk + 1) * 7 + 1, hour: 9 }).date;
  const fresh = list.filter((x) => x.week);
  const cat = ui.shopCat || 'all';
  const count = (k) => (k === 'all' ? list.length : list.filter((x) => shopCat(ch.items[x.item]) === k).length);
  const tabs = el('div', { class: 'shop-cats', role: 'tablist' }, SHOP_CATS.map(([k, name]) => el('button', {
    type: 'button', role: 'tab', class: cat === k ? 'on' : '', 'aria-selected': cat === k ? 'true' : 'false', disabled: !count(k),
    on: { click: () => { ui.shopCat = k; ui.rerenderMenus?.(); } },
  }, name, el('span', { class: 'ct' }, ` ${count(k)}`))));
  const shown = list.filter((x) => cat === 'all' || shopCat(ch.items[x.item]) === cat)
    // 회복약은 싼 것부터, 나머지는 이번 주 입고가 먼저
    .sort((a, b) => (cat === 'heal' ? a.price - b.price : (b.week ? 1 : 0) - (a.week ? 1 : 0)));
  const row = (x) => {
    const it = ch.items[x.item] || { name: x.item };
    const tier = it.food?.tier;
    return el('div', { class: 'inv-item' }, itemIcon(x.item, ch, 'inv-icon') || el('span', { class: 'inv-icon' }),
      el('div', {}, el('div', { class: 'nm' }, it.name, x.week ? el('span', { class: 'taste wk' }, '이번 주') : null, it.grade ? el('span', { class: `taste pg pg${it.grade}` }, it.gradeName || '') : null, tier ? el('span', { class: `taste t${tier}` }, FOOD_TIERS[tier]) : null, it.gift ? el('span', { class: 'taste gift' }, '선물용') : null, itemTags(it, ch)),
        el('div', { class: 'ds' }, it.desc || '', it.equip ? el('div', { class: 'eq-fx' }, fxText(it.equip.fx)) : null, haveItem(p, x.item) ? ` (가진 것 ${haveItem(p, x.item)})` : '')),
      el('div', { class: 'inv-btns' }, el('button', { type: 'button', class: 'primary', disabled: closed || (p.gold ?? 0) < x.price, on: { click: () => act({ type: 'buy', item: x.item }) } }, `${fmtG(x.price)} G`)));
  };
  return el('div', { class: 'panel' }, el('h2', {}, '상점'),
    el('p', { class: 'shop-week' }, `이번 주 입고 ${fresh.length}가지 · 다음 입고 ${next}`),
    el('p', { class: 'hint' }, `헌터 전용 앱 상점. 산 물건은 인벤토리로 배달된다. 가진 돈 ${fmtG(p.gold ?? 0)} G (1 G = 1만 원)`),
    harsh ? el('p', { class: 'warn' }, '이곳에서는 배달이 닿지 않는다. 상점을 쓸 수 없다.') : null,
    s.phase === 'battle' ? el('p', { class: 'warn' }, '전투 중에는 살 수 없다.') : null,
    tabs,
    shown.length ? el('div', { class: 'inv-list' }, shown.map(row)) : el('p', { class: 'hint' }, '이 분류에는 지금 파는 것이 없다.'));
}

function recChapter(title, entries, mineView, open) {
  return el('details', { class: 'rec-chapter', open }, el('summary', {}, title), recBody(entries, mineView));
}

function recBody(entries, mineView) {
  const body = el('div', { class: 'rec-body' });
  for (const e of entries) {
    if (!mineView && (e.k === 'think' || e.k === 'secret')) continue;
    switch (e.k) {
      case 'scene': body.append(el('p', { class: 'r-scene' }, `― ${e.t} ―`)); break;
      case 'text': case 'choice': body.append(el('p', {}, e.t)); break;
      case 'npc': body.append(el('p', { class: 'r-npc' }, el('span', { class: 'who' }, e.who), ` “${e.t}”`)); break;
      case 'say': case 'heard': body.append(el('p', { class: 'r-say' }, `“${e.t}”`, el('span', { class: 'hint' }, ` ― ${e.who}${e.alone ? ', 혼잣말' : ''}`))); break;
      case 'think': body.append(el('p', { class: 'r-think' }, `(${e.t})`)); break;
      case 'ooc': break; // 잡담은 소설에 싣지 않는다 (잡담 탭에 남는다)
      case 'roll': break; // 소설에는 주사위 숫자를 싣지 않는다
      case 'hint': if (mineView && e.ok) body.append(el('div', { class: 'hint-card' }, el('div', { class: 'hc-head' }, '떠올린 실마리'), (e.body || []).map((t) => el('p', {}, t)))); break;
      case 'sys': body.append(el('p', { class: 'r-sys' }, e.t)); break;
      case 'day': body.append(el('p', { class: 'r-day' }, `· ${e.t} ·`)); break;
      case 'battle': {
        const d = el('details', { class: 'r-battle' }, el('summary', {}, `전투 기록 · ${e.t}`));
        d.append(battleLines((e.lines || []).filter((l) => mineView || typeof l === 'string' || l.k !== 'think'), null));
        body.append(d);
        break;
      }
      case 'doc': body.append(docCard(e.t, e.body || [], '보여 준 것')); break;
      case 'secret': body.append(el('div', { class: 'secret-card' }, el('div', { class: 'sc-head' }, '비밀 정보'), el('h3', {}, e.t), (e.body || []).map((t) => el('p', {}, t)))); break;
      default:
    }
  }
  return body;
}

// ---------- 전투 화면 ----------

const STATUS_WORD = {
  guard: '방어', evade: '예측', mark: '표적', root: '묶임', seal: '봉쇄', taunt: '도발', aura: '갑주',
  empower: '강화', haste: '가속', shield: '보호막', charged: '힘 모음', stun: '정지', boon: '버프', bane: '디버프',
  feast: '든든함', divine: '천상의 기운', sick: '배탈', cover: '엄호', focus: '집중', weak: '무뎌짐', cramp: '경련', faint: '기절', panic: '공황', inherit: '계승',
  sear: '가열', heavy: '중압', chill: '냉기', leap: '도약',
  steady: '조율', tuned: '맞물림', cap: '적정선', night: '암전 시야', hidden: '기척 없음', peeled: '틈 벌어짐', forged: '위조본', noted: '주석', drowsy: '졸음', unlucky: '불운', linked: '이어짐',
};

function battleView(s, me, ch, act) {
  const b = s.battle;
  const p = s.players[me];
  const meU = b.units.find((u) => u.id === me);
  const ctx = ctxFor(s, me);
  const bt = new Battle({ s, ch });
  const visible = (u) => u.kind !== 'object' || u.seen || meets(u.see, ctx);
  const knowsBoss = !b.disguise || meets(b.disguise.see, ctx);
  const masked = (u) => u.kind === 'boss' && u.disguised;
  const nm = (u) => (masked(u) ? (knowsBoss ? `${b.disguise.as}?` : b.disguise.as) : u.label || u.name);
  const boss = b.units.find((u) => u.kind === 'boss');
  const bossShown = boss && !masked(boss);
  const partnerU = b.units.find((u) => u.kind === 'player' && u.id !== me);

  // 선언 초안 (라운드가 바뀌면 새로)
  const key = `${b.round}:${me}`;
  if (ui.declKey !== key) {
    ui.declKey = key;
    const tgt = bossShown && boss && !boss.dead ? boss.id : (b.units.find((u) => !u.dead && u.side !== meU?.side && u.kind !== 'object')?.id || null);
    ui.decl = { move: 0, main: { kind: 'attack', target: tgt, mode: 'buff' }, sub: { kind: 'none' }, over: false, secret: false };
  }
  const D = ui.decl;
  const redraw = () => ui.rerender?.();

  // ----- 위쪽: 보스 · 장막 · 예고 -----
  const veilPips = boss && !b.pvp ? el('span', { class: 'veil-pips', title: '장막' }, b.layers ? `장막 ${b.layers}겹 ` : '장막 ', ...Array.from({ length: b.veilMax }, (_, i) => el('i', { class: i < b.veil ? 'on' : '' })), b.broken > 0 ? el('b', { class: 'break-tag' }, 'BREAK') : null) : null;
  const head = [
    el('div', { class: 'scene-head' }, el('h2', {}, b.name), el('span', { class: 'kind joint' }, b.pvp ? '대련' : '공통'), el('span', { class: 'hint', style: 'margin-left:auto' }, `라운드 ${b.round}${b.survive ? ` · ${b.surviveLabel || '버티기'} ${Math.min(b.round, b.survive)}/${b.survive}` : ''}`)),
    boss ? el('div', { class: 'boss-bar' }, bar(bossShown ? boss.hp : boss.maxHp, boss.maxHp, 'boss', bossShown
      ? `${boss.name} ${boss.hp}/${boss.maxHp}${Object.values(b.phaseDone || {}).some(Boolean) ? ' · 2페이즈' : ''}${b.immortal && b.revived ? ' · 죽지 않는다' : ''}`
      : `??? · ${knowsBoss ? `단서를 아는 당신에게는 ‘${b.disguise.as}?’ 하나가 다르게 보인다` : '어딘가에 숨어 있다'}`), veilPips) : null,
  ];
  const feed = b.feed;
  const isNew = feed && feed.id !== ui.lastFeed;
  if (feed) ui.lastFeed = feed.id;
  head.push(el('div', { class: `battle-banner ${feed?.side || 'narr'}${isNew ? ' new' : ''}` },
    feed ? [feed.who ? el('span', { class: 'bn-who' }, feed.who) : null, el('span', { class: 'bn-text' }, feed.text)] : el('span', { class: 'bn-text' }, `${b.name}이(가) 앞을 막아선다.`)));
  const obs = b.obs?.[me] || [];
  if (obs.length) head.push(el('div', { class: 'obs-box' }, el('b', {}, '① 관측 · 예고'), obs.map((o) => el('p', { class: `obs o-${o.kind}` }, o.kind === 'tell' ? `${bossShown ? boss.name : '???'}: ${o.t}` : o.t))));
  // 22차 Part 2: 거짓 알림 — 각자 지울지 둘지 고른다
  if (b.alert && b.step === 'declare') {
    const a = b.alert;
    const myChar = p.char.id;
    const vote = a.votes?.[me];
    const pv2 = partnerU && !partnerU.dead ? a.votes?.[partnerU.id] : null;
    const vb = (wipe, label) => el('button', { type: 'button', class: `small${vote === (wipe ? 'wipe' : 'keep') ? ' on' : ''}`, disabled: !meU || meU.dead, on: { click: () => act({ type: 'b-alert', wipe }) } }, label);
    head.push(el('div', { class: 'alert-box' },
      el('p', { class: 'sys alarm' }, el('span', { class: 'who' }, '시스템 알림'), ...alertText(a.t, a.tell === 'dot' || (a.tell === 'hanryeong' && myChar === 'hanryeong'))),
      a.tell === 'taeha' && myChar === 'taeha' ? el('p', { class: 'hint' }, '이 문장에는 띄어쓰기가 하나 많다.') : null,
      el('div', { class: 'battle-actions' }, vb(true, '슥 닦아 지운다'), vb(false, '그대로 둔다')),
      el('p', { class: 'hint' }, `${a.hard ? '이제 한 사람 화면에만 수상한 점이 보일 때가 있습니다. 동료와 말을 맞춰 보세요.' : '진짜면 두고, 거짓이면 지우세요. 끝의 마침표가 떨리면 거짓입니다.'} 고르지 않으면 그대로 둡니다.${pv2 ? ` · ${partnerU.name}: ${pv2 === 'wipe' ? '지운다' : '둔다'}` : ''}`)));
  }
  // 22차 Part 2: 소거된 것
  if (b.eraseMode) head.push(el('div', { class: 'erase-box' }, el('b', {}, '소거'),
    b.erased?.length ? b.erased.map((e) => el('span', { class: 'erased' }, `${e.name} · ${e.label}`)) : el('span', { class: 'hint' }, '지워진 것이 없다'),
    el('p', { class: 'hint' }, '같은 라운드에 신한령의 스킬과 강태하의 스킬이 함께 나가면 전부 더 강하게 돌아옵니다.')));
  if (b.mods?.length) head.push(el('div', { class: 'mods' }, b.mods.map((m) => el('span', { class: 'tag' }, m))));
  // 20차: 전투 게이지 · 지금 법칙
  if (b.gauges?.length) head.push(el('div', { class: 'gauges' }, b.gauges.map((g) => el('div', { class: `gauge ${g.good === 'down' ? 'down' : 'up'}`, 'data-tip': g.hint || null, tabindex: g.hint ? '0' : null },
    el('span', { class: 'g-label' }, g.label), g.eye && p?.char?.id !== g.eye ? el('small', { class: 'hint' }, `${Object.values(s.players).find((x) => x.char?.id === g.eye)?.char?.name || '동료'}에게만 보인다`) : [el('span', { class: 'g-bar' }, el('i', { style: `width:${Math.round((g.v / (g.max || 100)) * 100)}%` })), el('b', {}, `${g.v}${(g.max || 100) === 100 ? '%' : ''}`)]))));
  // 본 게임: 함께 싸우는 사람 — 이번 라운드에 무엇을 할지 부탁한다
  for (const a of b.allies || []) {
    const now = a.acts.find((x) => x.id === a.plan);
    const can = b.step === 'declare' && meU && !meU.dead && !b.over;
    if (a.lost) { head.push(el('div', { class: 'ally-box lost' }, el('span', { class: 'ally-face', 'aria-hidden': 'true' }, '?'), el('div', { class: 'ally-body' }, el('p', {}, el('b', {}, '□□□'), el('span', { class: 'hint' }, ` ${a.lost}`))))); continue; }
    head.push(el('div', { class: 'ally-box' }, face(a.name, 'ally-face'),
      el('div', { class: 'ally-body' },
        el('p', {}, el('b', {}, a.name), a.note ? el('span', { class: 'hint' }, ` ${a.note}`) : null, el('span', { class: 'ally-now' }, ` 이번 라운드: ${now ? now.label : '숨을 고른다'}`), el('span', { class: 'hint' }, a.by ? ` (${s.players[a.by]?.char?.name || ''}의 부탁)` : ' (스스로 판단)')),
        el('div', { class: 'battle-actions ally-acts' }, a.acts.map((x) => {
          const rest = (a.cool?.[x.id] || 0) > b.round;
          return el('button', { type: 'button', class: `small${a.plan === x.id ? ' on' : ''}`, disabled: !can || rest, title: rest ? '방금 했다. 한 라운드 쉬어야 한다.' : x.desc, on: { click: () => act({ type: 'b-ally', ally: a.id, act: x.id }) } }, x.label, x.desc ? el('small', {}, ` ${x.desc}${rest ? ' · 쉬는 중' : ''}`) : null);
        })))));
  }
  if (b.law) head.push(el('div', { class: `law-box${b.lawCut ? ' cut' : ''}` }, el('b', {}, `${b.lawWord || '법칙'} 「${b.law.name}」`), el('span', {}, ` ${b.law.text || ''}`), b.law.how ? el('em', {}, ` ${b.law.how}`) : null, b.lawNext && b.lawNext !== b.law && (!b.lawEar || p?.char?.id === b.lawEar) ? el('span', { class: 'hint' }, ` · 다음: 「${b.lawNext.name}」`) : null));

  // ----- 전선 (1~5번 칸) -----
  const unitCard = (u) => {
    const st = Object.keys(u.status || {}).filter((k) => STATUS_WORD[k]).map((k) => STATUS_WORD[k]);
    const isP = u.kind === 'player';
    const tip = `${nm(u)}${u.dead ? '' : ` · HP ${u.hp}/${u.maxHp}${isP ? ` · MP ${u.mp}/${u.maxMp}` : ''}`}${st.length ? ` · ${st.join(', ')}` : ''}`;
    return el('div', { class: `zu ${u.side} ${u.kind}${u.id === me ? ' me' : ''}${u.dead ? ' dead' : ''}${u.st ? ' st' : ''}`, 'data-unit': u.id, title: tip },
      tokenIcon(u, s), el('span', { class: 'zu-name' }, nm(u)), isP && u.over ? el('span', { class: `over-tag o${u.over}` }, u.over) : null, u.st && u.bank ? el('span', { class: 'bank-tag' }, u.bank) : null);
  };
  const intentZone = b.intent?.type === 'area' ? b.intent.zone : undefined;
  const sink = b.law && !b.lawCut ? b.law.fx?.sink : null;
  const wet = (z) => Boolean(sink) && !(sink.dry || []).includes(z);
  const rew = Boolean(b.law && !b.lawCut && b.law.fx?.rewind); // 거꾸로 흐르는 모래: 맞는 칸이 낫는 칸
  const aimed = (z) => b.intent?.type === 'area' && (intentZone === z || intentZone == null);
  // 본 게임: 뒤 칸부터 떨어져 나가는 기차
  const train = b.train || null;
  const zmax = train ? train.tail : ZONES.length - 1;
  const carNote = (z) => el('small', { class: `zone-note car${z === zmax && z > train.min ? ' tail' : ''}` }, train.cars[z] || '', z > zmax ? el('br', {}) : null, z > zmax ? '떨어져 나감' : z === zmax && z > train.min ? el('b', {}, train.left <= 1 ? '이번 라운드 끝에 떨어짐' : `${train.left}라운드 뒤 떨어짐`) : null);
  // 본 게임: 한쪽으로만 가는 줄 (고친 줄 수만큼 상대가 받는 피해가 커진다)
  const lk = b.link || null;
  if (lk) head.push(el('div', { class: `link-box${lk.awake ? ' awake' : ''}` },
    el('div', { class: 'link-head' }, el('b', {}, `줄 ${lk.n}/${lk.lines.length}`), el('span', {}, lk.awake ? ` · 모두 서로 이어졌다` : ` · 상대가 받는 피해 ${Math.round((lk.cut[lk.n] ?? 1) * 100)}%`)),
    lk.lines.map((l) => el('div', { class: `link-line${l.done ? ' done' : l.st ? ' half' : ''}${l.who && p?.char?.id === l.who ? ' mine' : ''}`, 'data-tip': l.done ? '서로 이어진 줄. 맞은 것을 나눠 들고, 라운드마다 온기가 돌아온다.' : l.who ? `한쪽으로만 가는 줄. 이 사람이 맞으면 절반만 아프고, 나머지는 ${lk.to}에게 두 배로 간다.` : '라운드마다 저쪽에서 당긴다. 고치면 멎는다.', tabindex: 0 },
      el('span', { class: 'link-name' }, l.done ? l.doneName : l.name),
      el('span', { class: 'link-st' }, l.done ? '서로' : l.st ? `${l.st.name}: 반쪽 고침` : l.need > 1 && l.n ? `${l.n}/${l.need}` : '한쪽')))));
  // 본 게임: 서로의 박자를 듣는 심장. 제 박자는 상대에게만 들린다
  const bz = b.beat || null;
  const beatWord = (role, d) => (bt.isSupportMain({ id: role }, d) ? 'rest' : 'hit');
  if (bz && p) {
    const prt = s.players[other(me)];
    const row = (q, mineRow) => { const w = bz.now[q.char.id] || 'any'; const see = !mineRow || bz.shown[q.char.id]; return el('div', { class: `beat-row${mineRow ? ' mine' : ''}` }, el('span', { class: 'beat-who' }, q.char.name), el('b', { class: `beat-word ${see ? w : 'none'}` }, see ? BEAT_WORD[w] : `? (${prt.char.name}에게만 들린다)`)); };
    head.push(el('div', { class: `beat-box${bz.awake ? ' awake' : ''}` },
      el('div', { class: 'link-head' }, el('b', {}, `${bz.label} `), el('span', { class: 'beat-pips' }, Array.from({ length: bz.goal }, (_, i) => el('i', { class: bz.awake || i < bz.n ? 'on' : '' }))), el('span', {}, bz.awake ? ' · 제 힘으로 뛴다' : ` ${bz.n}/${bz.goal}땀 · 상대가 받는 피해 ${Math.round((bz.cut[bz.n] ?? 1) * 100)}%`)),
      row(p, true), prt && !prt.dead ? row(prt, false) : null,
      prt && !prt.dead && !bz.awake && b.step === 'declare' && !bz.shown[prt.char.id] ? el('button', { type: 'button', class: 'beat-call', on: { click: () => act({ type: 'b-beat' }) } }, `♪ ${bz.tell}`) : null));
  }
  // 본 게임: 줄다리기. 저울추가 기우는 쪽은 한 사람만, 실린 무게는 다른 한 사람만 안다
  const tg = b.tug || null;
  if (tg && p) {
    const prt = s.players[other(me)];
    const mineKey = tg.sees[p.char.id], theirKey = mineKey === 'side' ? 'weight' : 'side';
    const readOf = (k) => tg.read[k][String(tg.load[k === 'side' ? 'side' : 'w'])];
    const LBL = { side: '기우는 쪽', weight: '실린 무게' };
    const know = (k, own) => el('div', { class: `tug-know${own ? ' mine' : ''}` }, el('span', {}, LBL[k]), el('b', {}, own || tg.shown[k] || prt?.dead ? readOf(k) : `? (${prt.char.name}만 안다)`));
    const pick = tg.pick[p.char.id] || 'hold';
    const isE = tg.ends.east === p.char.id;
    head.push(el('div', { class: `tug-box${tg.awake ? ' awake' : ''}` },
      el('div', { class: 'link-head' }, el('b', {}, '팽팽함 '), el('span', { class: 'beat-pips' }, Array.from({ length: tg.goal }, (_, i) => el('i', { class: tg.awake || i < tg.ten ? 'on' : '' }))), el('span', {}, tg.awake ? ' · 줄이 깨어났다' : ` ${tg.ten}/${tg.goal} · 상대가 받는 피해 ${Math.round(tugCut(tg) * 100)}%`)),
      tg.awake ? null : el('div', { class: 'tug-rope', role: 'img', 'aria-label': `매듭 위치 ${tg.pos}` },
        el('span', { class: `tug-end${!isE ? ' me' : ''}` }, `${tg.names.west} · ${s.players[ROLES.find((r) => s.players[r].charId === tg.ends.west)]?.char.name || ''}`),
        el('span', { class: 'tug-line' }, Array.from({ length: tg.edge * 2 + 1 }, (_, i) => i - tg.edge).map((x) => el('i', { class: `${x === tg.pos ? 'knot' : ''}${Math.abs(x) <= 1 ? ' mid' : ''}${Math.abs(x) === tg.edge ? ' edge' : ''}` }))),
        el('span', { class: `tug-end${isE ? ' me' : ''}` }, `${tg.names.east} · ${s.players[ROLES.find((r) => s.players[r].charId === tg.ends.east)]?.char.name || ''}`)),
      tg.awake ? null : el('div', { class: 'tug-knows' }, know(mineKey, true), know(theirKey, false)),
      tg.awake || b.step !== 'declare' || p.dead ? null : el('div', { class: 'tug-picks' }, ['pull', 'hold', 'loose'].map((k) => el('button', { type: 'button', class: pick === k ? 'on' : '', title: { pull: '매듭이 내 쪽으로 1칸 온다. 팽팽함 +2', hold: '매듭은 그대로. 팽팽함 +1', loose: '매듭이 저쪽으로 1칸 간다. 팽팽함 +0' }[k], on: { click: () => act({ type: 'b-tug', how: k }) } }, TUG_WORD[k])),
        prt && !prt.dead && !tg.shown[mineKey] ? el('button', { type: 'button', class: 'tug-tell', on: { click: () => act({ type: 'b-tug', how: 'tell' }) } }, `〰 ${tg.tell}`) : null),
      tg.awake ? null : el('p', { class: 'hint' }, prt && !prt.dead && tg.pick[prt.char.id] ? `${prt.char.name}은(는) 「${TUG_WORD[tg.pick[prt.char.id]]}」. 매듭이 가운데 세 칸 안에 있어야 줄이 팽팽해집니다.` : '줄은 주 행동과 따로 고릅니다. 매듭이 가운데 세 칸 안에 있어야 줄이 팽팽해집니다.')));
  }
  // 본 게임: 외상 장부. 이자는 한 사람만, 한도는 다른 한 사람만 안다
  const od = b.odds || null;
  if (od && p) {
    const prt = s.players[other(me)];
    const mineKey = od.sees[p.char.id], theirKey = mineKey === 'rate' ? 'limit' : 'rate';
    const LBL = { rate: '이번 라운드 이자', limit: '한도' };
    const readOf = (k) => (k === 'limit' ? `${od.limit}` : b.units.filter((x) => x.kind === 'player').map((x) => `${x.name} +${od.rate[x.charId] || 1}`).join(' · '));
    const seen = (k, own) => own || od.shown[k] || prt?.dead;
    const know = (k, own) => el('div', { class: `tug-know${own ? ' mine' : ''}` }, el('span', {}, LBL[k]), el('b', {}, seen(k, own) ? readOf(k) : `? (${prt.char.name}만 안다)`));
    const pick = od.pick[p.char.id] || 'plain';
    const bs = b.units.find((x) => x.id === 'boss');
    const chance = (how) => (meU && bs ? oddsChance(od, meU.checkB || 0, bs.dc ?? 20, how) : 0);
    const limShown = seen('limit', mineKey === 'limit');
    const TIP = od.inv ? { plain: '실력대로 치면 어긋난다. 어긋난 만큼 외상이 1 준다', wild: '안 될 자세로 친다. 되면 피해가 커지고 외상이 2 준다', pay: `내 HP로 갚는다. 외상 -${od.payOff}` }
      : { plain: '맞으면 이번 라운드 이자만큼 외상이 쌓인다', wild: `판정 -${od.wild}. 빗나가면 외상이 안 쌓인다`, pay: `내 HP로 갚는다. 외상 -${od.payOff}. 맞아도 이자가 안 붙는다` };
    head.push(el('div', { class: `odds-box${od.inv ? ' inv' : ''}` },
      el('div', { class: 'link-head' }, el('b', {}, `${od.word} ${od.debt}`), el('span', { class: 'odds-pips', role: 'img', 'aria-label': `${od.word} ${od.debt}` }, Array.from({ length: od.max }, (_, i) => el('i', { class: `${i < od.debt ? 'on' : ''}${limShown && i === od.limit - 1 ? ' lim' : ''}` }))), el('span', {}, `정산 ${od.n}번 · 상대가 받는 피해 ${Math.round(oddsCut(od) * 100)}%`)),
      od.inv ? el('p', { class: 'odds-inv' }, `뒤집혀 있습니다. 맞을 것이 빗나가고, 빗나갈 것이 맞습니다. ${od.word}이 0이 되면 돌아옵니다.`) : null,
      el('div', { class: 'tug-knows' }, know(mineKey, true), know(theirKey, false)),
      b.step !== 'declare' || p.dead ? null : el('div', { class: 'tug-picks' }, ['plain', 'wild', 'pay'].map((k) => el('button', { type: 'button', class: pick === k ? 'on' : '', title: TIP[k], on: { click: () => act({ type: 'b-odds', how: k }) } }, ODDS_PICK[k], el('small', {}, k === 'pay' ? `HP -${Math.max(1, Math.round((meU?.maxHp || 100) * od.pay))}` : `명중 ${chance(k)}%`))),
        prt && !prt.dead && !od.shown[mineKey] && !od.inv ? el('button', { type: 'button', class: 'tug-tell', on: { click: () => act({ type: 'b-odds', how: 'tell' }) } }, `▤ ${od.tell}`) : null),
      el('p', { class: 'hint' }, `${prt && !prt.dead && od.pick[prt.char.id] ? `${prt.char.name}은(는) 「${ODDS_PICK[od.pick[prt.char.id]]}」. ` : ''}${TIP[pick]}.`)));
  }
  // 본 게임: 공범의 합. 단서가 둘로 나뉘어 있고, 같은 콤보를 골라야 나간다
  const du = b.duet || null;
  if (du && p) {
    const prt = s.players[other(me)], cid = p.char.id, pid = prt?.char.id;
    const live = prt && !prt.dead;
    const clueBox = (id, own) => { const c = du.clue[id]; const open = own || du.shown[id]; return el('div', { class: `tug-know${own ? ' mine' : ''}` }, el('span', {}, own ? '내가 본 것' : `${prt.char.name}이(가) 본 것`), open ? el('span', { class: 'du-clue' }, c.t, el('b', {}, ` 「${DUET_FOE[c.not].name}」는 아니다.`)) : el('b', {}, `? (${prt.char.name}만 안다)`)); };
    const outs = new Set([cid, pid].filter((x) => x && (x === cid || du.shown[x])).map((x) => du.clue[x].not));
    const canPick = b.step === 'declare' && !p.dead && !du.joint;
    head.push(el('div', { class: `odds-box duet-box${du.joint ? ' beat' : ''}` },
      el('div', { class: 'link-head' }, el('b', {}, `${du.word} ${du.pool}/${du.max}`), el('span', { class: 'odds-pips', role: 'img', 'aria-label': `${du.word} ${du.pool}` }, Array.from({ length: du.max }, (_, i) => el('i', { class: i < du.pool ? 'on' : '' }))), el('span', {}, `읽은 수 ${du.n}번 · 상대가 받는 피해 ${Math.round(duetCut(du) * 100)}%`)),
      du.joint ? beatPanel(du, me, act) : [
        el('p', { class: 'du-foe' }, '상대가 이번에 할 일: ', ['erase', 'slip', 'pour'].map((k) => el('span', { class: `du-kind${outs.has(k) ? ' out' : ''}`, title: DUET_FOE[k].desc }, DUET_FOE[k].name))),
        el('div', { class: 'tug-knows' }, clueBox(cid, true), pid ? clueBox(pid, false) : null),
        canPick ? el('div', { class: 'tug-picks' }, ['hold', 'bind', 'stitch'].map((k) => el('button', { type: 'button', class: `${du.pick[cid] === k ? 'on' : ''}${live && du.pick[pid] === k ? ' yours' : ''}`, title: DUET[k].desc, 'aria-pressed': String(du.pick[cid] === k), on: { click: () => act({ type: 'b-duet', how: k }) } }, DUET[k].name, el('small', {}, `${DUET_FOE[{ hold: 'erase', bind: 'slip', stitch: 'pour' }[k]].name}를 막는다`))),
          live && !du.shown[cid] ? el('button', { type: 'button', class: 'tug-tell', on: { click: () => act({ type: 'b-duet', how: 'tell' }) } }, `❝ ${du.tell}`) : null) : null,
        el('p', { class: 'hint' }, `${live && du.pick[pid] ? `${prt.char.name}은(는) 「${DUET[du.pick[pid]].name}」. ` : ''}${du.pick[cid] ? `${DUET[du.pick[cid]].desc}. ${du.word} -${du.cost}.` : `콤보는 주 행동과 따로 고릅니다. 둘이 같은 것을 골라야 나갑니다 (${du.word} -${du.cost}).`}`),
        canPick && live && du.pool >= du.max ? el('button', { type: 'button', class: `du-joint${du.ready[me] ? ' on' : ''}`, on: { click: () => act({ type: 'b-duet', how: 'ready' }) } }, el('b', {}, `★ 합동 오의 「${du.jname}」`), el('small', {}, du.ready[me] ? `${prt.char.name}을(를) 기다린다` : du.ready[other(me)] ? `${prt.char.name}은(는) 준비됐다. 누르면 바로 시작한다` : `${du.jlabel}. 라운드를 쓰지 않는다`)) : null]));
  }
  // 본 게임: 증언과 서기. 이번 라운드에 본 것은 다음 라운드에 지워지고, 상대가 본 것을 이쪽이 적어야 남는다
  const rc = b.rec || null;
  if (rc && p) {
    const prt = s.players[other(me)], cid = p.char.id, live = prt && !prt.dead;
    const canPick = b.step === 'declare' && !p.dead;
    const nowMine = rc.cur?.seen[cid], theirs = live ? rc.cur?.seen[prt.char.id] : null;
    const nowBox = (seen, own, told) => !seen ? null : el('div', { class: `tug-know${own ? ' mine' : ''}` }, el('span', {}, own ? '지금 내가 보는 것' : `지금 ${prt.char.name}이(가) 보는 것`),
      own || told ? el('span', { class: 'du-clue' }, `${rc.kinds[seen.k].label} `, el('b', {}, `「${recWord(rc, seen.k, seen.v)}」`)) : el('b', {}, `? (${prt.char.name}만 본다)`));
    const c = rc.prev ? recOf(rc, cid, !live) : null, q = c ? rc.prev.seen[c] : null, mineOld = rc.prev && live ? rc.prev.seen[cid] : null;
    const oldTold = q && (rc.prev.told[c] || !live);
    head.push(el('div', { class: 'odds-box rec-box' },
      el('div', { class: 'link-head' }, el('b', {}, `${rc.word} ${rc.n}/${rc.max}`), el('span', { class: 'odds-pips', role: 'img', 'aria-label': `${rc.word} ${rc.n}` }, Array.from({ length: rc.max }, (_, i) => el('i', { class: i < rc.n ? 'on' : '' }))), el('span', {}, `상대가 받는 피해 ${Math.round(recCut(rc, { cut: rc.cut }) * 100)}%`)),
      el('div', { class: 'tug-knows' }, nowBox(nowMine, true), nowBox(theirs, false, live && rc.cur.told[prt.char.id])),
      canPick && live && !rc.cur.told[cid] ? el('div', { class: 'tug-picks one' }, el('button', { type: 'button', class: 'tug-tell', on: { click: () => act({ type: 'b-rec', how: 'tell' }) } }, `❝ ${rc.tell}`)) : null,
      q ? el('div', { class: 'rec-fill' },
        el('p', { class: 'rec-ask' }, el('b', {}, '지난 라운드 '), `${rc.kinds[q.k].ask} `, el('span', {}, live ? `${prt.char.name}이(가) 본 것을 적는다` : '본 것을 적는다')),
        oldTold ? el('p', { class: 'hint' }, live ? `${prt.char.name}이(가) 말해 둔 것: 「${recWord(rc, q.k, q.v)}」` : `적어 둔 것: 「${recWord(rc, q.k, q.v)}」`) : null,
        canPick ? el('div', { class: 'rec-opts' }, rc.kinds[q.k].opts.map((o) => el('button', { type: 'button', class: rc.fill[cid] === o.id ? 'on' : '', 'aria-pressed': String(rc.fill[cid] === o.id), on: { click: () => act({ type: 'b-rec', how: 'fill', v: o.id }) } }, o.t))) : null,
        mineOld ? el('p', { class: 'hint rec-old' }, rc.prev.told[cid] ? `내가 말해 둔 것: ${rc.kinds[mineOld.k].label} 「${recWord(rc, mineOld.k, mineOld.v)}」` : `지난 라운드에 내가 본 것: ${rc.kinds[mineOld.k].label} 「${recWord(rc, mineOld.k, rc.prev.fake[cid] || mineOld.v)}」 (흐릿하다. 확실하지 않다)`) : null)
        : el('p', { class: 'hint' }, '이번 라운드가 끝나면 지금 보이는 것이 지워집니다. 채팅이나 단추로 옆 사람에게 말해 두세요. 다음 라운드에 서로가 본 것을 적습니다.')));
  }
  // 본 게임: 깃발과 종. 이쪽이 들 깃발은 상대만 보고, 거꾸로 부는 깃대는 드는 사람만 안다
  const pl = b.pole || null;
  if (pl && p) {
    const prt = s.players[other(me)], cid = p.char.id, pid = prt && !prt.dead ? prt.char.id : null;
    const canPick = b.step === 'declare' && !p.dead;
    const flag = (c, x = {}) => el('span', { class: `pf ${c || 'none'}${x.turn ? ' turn' : ''}`, title: c ? `${POLE[c].name}: ${POLE[c].does}` : '빈 깃대' }, c ? POLE[c].name : `${x.n}`);
    const mine = pl.put[cid] || [], len = pl.want[cid].length;
    const roof = (c) => el('div', { class: 'pf-row' }, poleSeen(pl, c).map((x) => flag(x)));
    head.push(el('div', { class: 'odds-box pole-box' },
      el('div', { class: 'link-head' }, el('b', {}, `${pl.word} ${pl.n}/${pl.max}번`), el('span', { class: 'pole-bar', role: 'img', 'aria-label': `${pl.word} ${pl.n}번` }, el('i', { style: `width:${Math.round(pl.n / pl.max * 100)}%` })), el('span', {}, `상대가 받는 피해 ${Math.round(poleCut(pl) * 100)}%`),
        el('span', { class: `pole-gut${pl.gut >= pl.gutMax - 2 ? ' warn' : ''}` }, `${pl.gutLabel} ${pl.gut}/${pl.gutMax}`)),
      pid ? el('div', { class: 'tug-know mine' }, el('span', {}, `지붕의 깃발 (${prt.char.name}이(가) 들어야 할 것. 이쪽에만 보인다)`), roof(pid)) : null,
      !pid || pl.shown ? el('div', { class: 'tug-know mine' }, el('span', {}, '지붕의 깃발 (내가 들어야 할 것)'), roof(cid)) : null,
      el('div', { class: 'tug-know mine' }, el('span', {}, '내가 드는 깃발'), el('div', { class: 'pf-row' }, Array.from({ length: len }, (_, n) => flag(mine[n], { n: n + 1, turn: pl.turn[cid].includes(n) })))),
      pl.turn[cid].length ? el('p', { class: 'hint pf-wind' }, `바람이 거꾸로 부는 깃대: ${pl.turn[cid].map((n) => `${n + 1}번째`).join(', ')}. 지붕에 보이는 색을 뒤집어서 든다 (빨강↔파랑, 노랑↔하양). ${pid ? `${prt.char.name}은(는) 이것을 모른다.` : ''}`) : null,
      canPick ? el('div', { class: 'tug-picks pf-picks' }, Object.keys(POLE).map((c) => el('button', { type: 'button', class: `pf-btn ${c}`, disabled: mine.length >= len, on: { click: () => act({ type: 'b-pole', how: 'up', v: c }) } }, POLE[c].name, el('small', {}, POLE[c].does))), el('button', { type: 'button', disabled: !mine.length, on: { click: () => act({ type: 'b-pole', how: 'back' }) } }, '내리기')) : null,
      el('p', { class: 'hint' }, pid ? `${prt.char.name}에게 보이는 색을 차례대로 말해 주고, 이쪽이 들 색은 들어서 채운다. 깃발은 주 행동과 따로 든다.` : '보이는 색을 차례대로 든다. 깃발은 주 행동과 따로 든다.')));
  }
  // 본 게임: 온 손들. 이번 부탁은 한 사람만, 다음 부탁은 다른 한 사람만 읽는다. 저마다 제 쪽 사람을 세운다
  const rl = b.relay || null, rlD = rl ? ch.bosses?.[ch.nodes[s.battleNode]?.boss]?.relay || null : null;
  if (rl && rlD && p) {
    const prt = s.players[other(me)], cid = p.char.id, live = prt && !prt.dead, K = rlD.kinds;
    const canPick = b.step === 'declare' && !p.dead;
    const seesNow = !live || cid === rl.who.now || rl.shown, seesNext = !live || cid === rl.who.next || rl.shown;
    const sel = (ui.relaySel ||= { v: null });
    const crewMine = rl.crew.filter((c) => !live || c.side === cid), crewTheirs = live ? rl.crew.filter((c) => c.side !== cid) : [];
    if (sel.v && (!canPick || rl.rest[sel.v] || !crewMine.some((c) => c.id === sel.v))) sel.v = null;
    const kindTag = (k) => el('span', { class: `rk ${k}`, title: K[k].does || '' }, K[k].name);
    const plea = (k, see) => k == null ? el('p', { class: 'hint' }, '아무도 없다.') : see ? el('p', { class: 'rl-ask' }, el('b', {}, `${rlD.pleas[k].floor}층 ${rlD.pleas[k].who} `), rlD.pleas[k].ask) : el('p', { class: 'hint' }, `${rlD.pleas[k].floor}층에서 온 사람. 부탁은 ${prt.char.name}에게 들린다.`);
    const post = (q, i) => {
      const c = rl.crew.find((x) => x.id === rl.put[q.id]);
      const mineC = c && (!live || c.side === cid), open = canPick && rl.now[i] != null;
      return el('div', { class: `rl-post${c ? ' set' : ''}` }, el('div', { class: 'rl-name' }, el('b', {}, q.name), c ? el('span', {}, c.name, ...c.kinds.map(kindTag)) : el('span', { class: 'hint' }, '비어 있다')), plea(rl.now[i], seesNow),
        open && sel.v && (!c || mineC) ? el('button', { type: 'button', class: 'rl-put', on: { click: () => { const v = sel.v; sel.v = null; act({ type: 'b-relay', how: 'put', post: q.id, v }); } } }, `${rl.crew.find((x) => x.id === sel.v)?.name}을(를) 여기 세운다`)
          : open && c && mineC ? el('button', { type: 'button', class: 'rl-put off', on: { click: () => act({ type: 'b-relay', how: 'off', post: q.id }) } }, '도로 부른다') : null);
    };
    const crewBtn = (c, own) => {
      const at = rlD.posts.find((q) => rl.put[q.id] === c.id), rest = rl.rest[c.id];
      const kids = [el('b', {}, c.name), el('span', { class: 'rl-kinds' }, c.kinds.map(kindTag)), el('small', {}, rest ? '숨을 고른다' : at ? `${at.name}에 섰다` : own ? '설 수 있다' : '기다린다')];
      return own ? el('button', { type: 'button', class: `rl-crew${sel.v === c.id ? ' on' : ''}${at ? ' at' : ''}`, disabled: Boolean(rest) || !canPick, 'aria-pressed': String(sel.v === c.id), on: { click: () => { sel.v = sel.v === c.id ? null : c.id; redraw(); } } }, ...kids) : el('div', { class: `rl-crew${rest ? ' rest' : ''}${at ? ' at' : ''}` }, ...kids);
    };
    head.push(el('div', { class: 'odds-box pole-box relay-box' },
      el('div', { class: 'link-head' }, el('b', {}, `${rl.word} ${rl.n}/${rl.max}`), el('span', { class: 'pole-bar', role: 'img', 'aria-label': `${rl.word} ${rl.n}` }, el('i', { style: `width:${Math.round(rl.n / rl.max * 100)}%` })), el('span', {}, `상대가 받는 피해 ${Math.round(relayCut(rl) * 100)}%`),
        el('span', { class: `pole-gut${rl.grudge >= rl.grudgeMax - 2 ? ' warn' : ''}` }, `${rl.grudgeLabel} ${rl.grudge}/${rl.grudgeMax}`)),
      el('div', { class: 'rl-posts' }, rlD.posts.map(post)),
      el('div', { class: 'rl-side' }, el('span', { class: 'rl-cap' }, live ? '이쪽 사람' : '설 수 있는 사람'), el('div', { class: 'rl-crews' }, crewMine.map((c) => crewBtn(c, true)))),
      crewTheirs.length ? el('div', { class: 'rl-side' }, el('span', { class: 'rl-cap' }, `${prt.char.name} 쪽 사람`), el('div', { class: 'rl-crews' }, crewTheirs.map((c) => crewBtn(c, false)))) : null,
      seesNext ? el('div', { class: 'rl-next' }, el('span', { class: 'rl-cap' }, `다음 라운드에 올 사람${live && !rl.shown ? ' (이쪽에만 보인다)' : ''}`), rl.next.map((k) => plea(k, true))) : null,
      el('div', { class: 'rl-key' }, Object.keys(K).map((k) => el('span', {}, kindTag(k), ` ${K[k].does}`))),
      el('p', { class: 'hint' }, live ? (seesNow && seesNext ? '이번 부탁과 다음 부탁이 둘 다 보인다. ' : seesNow ? `이번 부탁은 이쪽에만 들린다. ${prt.char.name}에게 말해 준다. ` : `이번 부탁은 ${prt.char.name}에게 물어보고, 다음에 올 부탁은 이쪽에서 말해 준다. `) : '', `사람을 누르고 자리를 누르면 선다. 선 사람은 다음 라운드에 쉰다. 주 행동과 따로 한다.${rlD.loose ? ` 상대의 체력을 ${Math.round(rlD.loose.per * 100)}% 깎을 때마다 이야기가 하나 더 풀린다.` : ''}`)));
  }
  // 본 게임: 빼앗긴 이름. 잃은 쪽은 □만, 옆 사람만 그 이름을 읽는다
  const nmz = b.names || null, nmD = nmz ? ch.bosses?.[ch.nodes[s.battleNode]?.boss]?.names || null : null;
  if (nmz && nmD && p) {
    const prt = s.players[other(me)], live = prt && !prt.dead, open = b.step === 'declare' && !p.dead;
    const lost = nmz.cur[me], q = nameOf(nmz, nmD, s, lost), theirs = live ? nmz.cur[other(me)] : null, tq = nameOf(nmz, nmD, s, theirs);
    const count = (x) => [...String(x.name).replace(/\s/g, '')].length;
    const box = [];
    if (q) {
      const dk = `bname:${b.id || s.battleNode}:${q.id}`, tries = (nmD.tries ?? 3) - lost.tries, cost = nmD.hint?.mp ?? 5;
      const input = el('input', { id: 'bname-input', maxlength: '20', autocomplete: 'off', disabled: !open || tries <= 0, placeholder: '떠오른 이름을 적는다' });
      input.value = ui.drafts[dk] || '';
      input.addEventListener('input', () => { ui.drafts[dk] = input.value; });
      const send = (e) => { e?.preventDefault(); const v = input.value.trim(); if (v) { ui.drafts[dk] = ''; act({ type: 'b-name', how: 'say', text: v }); } };
      box.push(el('div', { class: 'nm-lost' }, el('span', { class: 'rl-cap' }, lost.k === 'last' ? '내가 잃은 이름. 옆에 있는 사람이다' : '내가 잃은 이름'),
        el('div', { class: 'nm-blank' }, [...String(q.name)].map((c) => (c === ' ' ? el('i', { class: 'sp' }) : el('i', {}, lost.hint >= 2 ? chosung(c) : '')))),
        el('p', { class: 'hint' }, `${q.kind} · ${count(q)}글자 · 남은 기회 ${Math.max(0, tries)}번${lost.k !== 'last' ? ` · ${Math.max(1, (nmD.hold ?? 2) - lost.t)}라운드 안에 못 찾으면 ${nmz.bagLabel}에 담긴다` : ''}`),
        lost.hint >= 1 && q.cue ? el('p', { class: 'nm-cue' }, el('b', {}, '남은 기억 '), q.cue) : null,
        el('form', { on: { submit: send } }, input, el('button', { type: 'submit', class: 'primary', disabled: !open || tries <= 0 }, '부른다'),
          lost.hint < 2 ? el('button', { type: 'button', disabled: !open || (b.units.find((u) => u.id === me)?.mp ?? 0) < cost, on: { click: () => act({ type: 'b-name', how: 'hint' }) } }, `${lost.hint ? '초성을' : '기억을'} 더듬는다 (MP ${cost})`) : null)));
    } else if (nmz.ask[me]) {
      const dk = `bwhy:${nmz.ask[me]}`;
      const input = el('input', { id: 'bwhy-input', maxlength: String(nmD.why?.max || 60), autocomplete: 'off', placeholder: nmD.why?.ask || '이 이름이 왜 소중한가 (한 줄)' });
      input.value = ui.drafts[dk] || '';
      input.addEventListener('input', () => { ui.drafts[dk] = input.value; });
      const send = (e) => { e?.preventDefault(); ui.drafts[dk] = ''; act({ type: 'b-name', how: 'why', text: input.value }); };
      box.push(el('div', { class: 'nm-lost back' }, el('span', { class: 'rl-cap' }, '돌아온 이름'), el('div', { class: 'nm-got' }, `「${nmz.ask[me]}」`),
        el('p', { class: 'hint' }, `왜 잃으면 안 되는지 한 줄 적으면 다시 안 떨어진다. (MP +${nmD.why?.mp ?? 6}, 이번 라운드 피해 +${Math.round((nmD.why?.mul ?? 0.15) * 100)}%. 안 적어도 된다)`),
        el('form', { on: { submit: send } }, input, el('button', { type: 'submit', class: 'primary' }, '적는다'))));
    }
    if (tq) box.push(el('div', { class: 'nm-theirs' }, el('span', { class: 'rl-cap' }, `${prt.char.name}이(가) 잃은 이름 (이쪽에만 보인다)`), el('div', { class: 'nm-got' }, `「${tq.name}」`),
      el('p', { class: 'nm-ban' }, el('b', {}, '이 말들은 집게가 집어 간다 '), nameWords(tq).map((w) => el('span', {}, w))),
      el('p', { class: 'hint' }, theirs.k === 'last' ? `${prt.char.name}이(가) 이쪽의 이름을 잃었다. 내가 누구인지 이름 없이 알려 준다.` : `대사나 문자로 돌려 말해 준다. 위의 말을 쓰면 □로 가려진다.`)));
    if (!box.length) box.push(el('p', { class: 'hint' }, nmz.done ? `${nmz.bagLabel}가 비었다. 더 빼앗기는 이름은 없다.` : live ? '지금은 잃은 이름이 없다.' : '지금은 잃은 이름이 없다.'));
    head.push(el('div', { class: `odds-box pole-box name-box${nmz.done ? ' done' : ''}` },
      el('div', { class: 'link-head' }, el('b', {}, `${nmz.word} ${nmz.n}/${nmz.need}`), el('span', { class: 'pole-bar', role: 'img', 'aria-label': `${nmz.word} ${nmz.n}` }, el('i', { style: `width:${Math.round(nmz.n / nmz.need * 100)}%` })), el('span', {}, `상대가 받는 피해 ${Math.round(namesCut(nmz, nmD) * 100)}%`),
        el('span', { class: `pole-gut${nmz.bag.length >= nmz.bagMax - 1 ? ' warn' : ''}` }, `${nmz.bagLabel} ${nmz.bag.length}/${nmz.bagMax}`)),
      el('div', { class: 'nm-row' }, box),
      nmz.log.length ? el('p', { class: 'nm-log' }, nmz.log.map((x) => el('span', {}, x.name))) : null));
  }
  // 본 게임: 규칙 뒤집기. 한 사람은 덜 마른 어절을, 한 사람은 그의 눈이 가는 데를 본다
  const rlz = b.rule || null, rzD = rlz ? ch.bosses?.[ch.nodes[s.battleNode]?.boss]?.rule || null : null;
  if (rlz && rzD && p) {
    const prt = s.players[other(me)], live = prt && !prt.dead, open = b.step === 'declare' && !p.dead;
    const isWet = p.charId === rzD.who.wet, isKey = p.charId === rzD.who.key;
    const seeWet = isWet || !live || rlz.shown, seeKey = isKey || !live || rlz.shown, canNote = isWet || !live, canPull = isKey || !live;
    const q = rzD.list[rlz.cur.k], askT = (id) => rzD.asks.find((x) => x.id === id)?.t;
    const S = rzD.seat, sitter = b.units.find((u) => u.kind === 'player' && !u.dead && u.zone === S.zone);
    const L = rlz.last ? rzD.list[rlz.last.k] : null;
    head.push(el('div', { class: `odds-box pole-box rule-box${rlz.done ? ' done' : ''}` },
      el('div', { class: 'link-head' }, el('b', {}, `${rlz.word} ${rlz.n}/${rlz.need}`), el('span', { class: 'pole-bar', role: 'img', 'aria-label': `${rlz.word} ${rlz.n}` }, el('i', { style: `width:${Math.round(rlz.n / rlz.need * 100)}%` })), el('span', {}, `상대가 받는 피해 ${Math.round(ruleCut(rlz, rzD) * 100)}%`)),
      L ? el('p', { class: `ru-last ${rlz.last.res}` }, el('b', {}, `${L.no} `), rlz.last.res === 'flip' ? `뒤집혔다. ‘${L.flip}’` : rlz.last.res === 'half' ? `번졌다. 각주는 ${rlz.last.note ? '맞았고' : `‘${rlz.last.ask}’을(를) 물어야 했고`} 당긴 데는 ${rlz.last.pull ? '맞았다' : `‘${rlz.last.wet}’이(가) 덜 말라 있었다`}.` : `묶였다. ‘${rlz.last.ask}’을(를) 물었어야 했고 ‘${rlz.last.wet}’이(가) 덜 말라 있었다.`) : null,
      rlz.done ? el('p', { class: 'hint' }, '이제 그의 규칙이 그를 묶는다. 새 규칙은 적히지 않는다.') : [
        el('div', { class: 'ru-line' }, el('b', {}, `${q.no} `), q.w.map((w, i) => canPull
          ? el('button', { type: 'button', class: `ru-w${rlz.put.pull === i ? ' on' : ''}${seeWet && rlz.cur.wet === i ? ' wet' : ''}`, 'aria-pressed': String(rlz.put.pull === i), disabled: !open, on: { click: () => act({ type: 'b-rule', how: 'pull', v: i }) } }, w)
          : el('span', { class: `ru-w${rlz.put.pull === i ? ' on' : ''}${seeWet && rlz.cur.wet === i ? ' wet' : ''}` }, w))),
        el('p', { class: 'ru-what' }, el('span', { class: 'bad' }, `그대로 두면: ${q.biteWord}`), el('span', { class: 'good' }, `뒤집으면: ${q.gainWord}`)),
        seeWet ? el('p', { class: 'hint' }, `덜 마른 어절은 ‘${q.w[rlz.cur.wet]}’이다.${live && !rlz.shown ? ` 이쪽에만 보인다. ${prt.char.name}에게 말해 준다.` : ''}`) : null,
        seeKey ? el('div', { class: 'ru-tell' }, el('b', {}, '그의 눈 '), rlz.cur.tell, live && !rlz.shown ? el('span', { class: 'hint' }, ` 이쪽에만 보인다. 무엇을 물어야 멈출지 ${prt.char.name}에게 말해 준다.`) : null) : null,
        canNote ? el('div', { class: 'ru-notes' }, el('b', {}, '달 각주'), rlz.cur.notes.map((x) => el('button', { type: 'button', class: rlz.put.note === x.ask ? 'on' : '', 'aria-pressed': String(rlz.put.note === x.ask), disabled: !open, on: { click: () => act({ type: 'b-rule', how: 'note', v: x.ask }) } }, `¹ ${x.t}`)))
          : el('p', { class: 'hint' }, rlz.put.note ? `${prt.char.name}이(가) 단 각주: ‘${rlz.cur.notes.find((x) => x.ask === rlz.put.note)?.t}’` : `각주는 ${prt.char.name}이(가) 단다.`),
        !canPull ? el('p', { class: 'hint' }, rlz.put.pull != null ? `${prt.char.name}이(가) 당기려는 어절: ‘${q.w[rlz.put.pull]}’` : `어절은 ${prt.char.name}이(가) 당긴다.`) : el('p', { class: 'hint' }, '덜 마른 어절을 누르면 당긴다. 각주와 어절이 둘 다 맞으면 뒤집히고, 하나만 맞으면 번진다. 주 행동과 따로 한다.'),
      ],
      el('div', { class: `ru-seat${sitter ? '' : ' warn'}` }, el('b', {}, `${S.label} (${ZONES[S.zone]}번 칸)`), el('span', {}, sitter ? `${sitter.name}이(가) 맡고 있다` : '비었다. 이대로 끝나면 첫 줄이 한 어절 적힌다'),
        el('span', { class: 'ru-first' }, S.words.map((w, i) => el('i', { class: i < rlz.seat ? 'on' : '' }, i < rlz.seat ? w : ' '))))));
  }
  // 본 게임: 제본. 한 사람은 벌어진 장을, 한 사람은 들리는 자리를 안다
  const bdz = b.bind || null, bdD = bdz ? ch.bosses?.[ch.nodes[s.battleNode]?.boss]?.bind || null : null;
  if (bdz && bdD && p) {
    const prt = s.players[other(me)], live = prt && !prt.dead, open = b.step === 'declare' && !p.dead;
    const isHole = p.charId === bdD.who.hole, isThr = p.charId === bdD.who.thr, both = !live || bdz.shown;
    const canHole = isHole || !live, canThr = isThr || !live, C = bdz.cur, L = bdz.last;
    const city = (id) => bdD.city.find((x) => x.id === id), hn = (h) => HOLES.find((x) => x[0] === h)[1];
    const strip = el('div', { class: 'bd-spine', role: 'img', 'aria-label': `${bdz.word} ${bdz.n} / ${bdz.need}` }, bdD.city.map((_, i) => { const x = bdz.done[i]; return el('i', { class: x ? x.res : i === bdz.n ? 'now' : '', style: x ? `--c:${city(city(x.id).from).col}` : '' }, x ? el('small', {}, city(x.id).name) : null); }));
    head.push(el('div', { class: `odds-box pole-box bind-box${bdz.all ? ' done' : ''}` },
      el('div', { class: 'link-head' }, el('b', {}, `${bdz.word} ${bdz.n}/${bdz.need}`), el('span', {}, `또렷한 땀 ${bdz.clean}`), el('span', {}, `상대가 받는 피해 ${Math.round(bindCut(bdz, bdD) * 100)}%`)),
      strip,
      L ? el('p', { class: `ru-last ${L.res === 'tight' ? 'flip' : L.res}` }, el('b', {}, `${L.name}의 장 `), L.res === 'tight' ? `또렷하게 꿰맸다. ${L.src}의 ${L.srcCol}.` : `${L.res === 'loose' ? '느슨하게 걸렸다.' : '못 꿰맸다. 뒤에 다시 벌어진다.'} 바늘 자리는 ${L.hole ? '맞았고' : `‘${L.was}’였고`} 실은 ${L.thr ? '맞았다' : L.res === 'loose' ? `${L.src}의 ${L.srcCol}이었다` : '달랐다'}.`) : null,
      bdz.all ? el('p', { class: 'hint' }, '다 꿰맸다. 이제 하얀 것이 쪽 사이로 못 들어온다.') : [
        el('div', { class: `bd-book${C.flip ? ' flip' : ''}` }, el('b', {}, C.flip ? '책이 엎어져 있다 ' : '책이 펴져 있다 '), el('span', { class: 'hint' }, C.flip ? '마주 서 있으니 왼쪽과 오른쪽이 바뀌고, 엎어졌으니 위와 아래도 바뀐다.' : '두 사람이 책을 사이에 두고 마주 서 있다. 왼쪽과 오른쪽이 서로 바뀐다.')),
        canHole || both ? el('div', { class: 'ru-tell' }, el('b', {}, '벌어진 장 '), C.page, live && !bdz.shown ? el('span', { class: 'hint' }, ` 이쪽에만 보인다. 어느 도시인지 ${prt.char.name}에게 말해 준다.`) : null) : null,
        canThr || both ? el('div', { class: 'ru-tell' }, el('b', {}, '손끝 '), C.feel, live && !bdz.shown ? el('span', { class: 'hint' }, ` 이쪽 손에만 느껴진다. 이쪽에서 본 자리다. ${prt.char.name}에게 말해 준다.`) : null) : null,
        canHole ? el('div', { class: 'bd-holes' }, el('b', {}, '바늘을 넣을 자리'), HOLES.map(([h, t]) => el('button', { type: 'button', class: `bd-${h}${bdz.put.hole === h ? ' on' : ''}`, 'aria-pressed': String(bdz.put.hole === h), disabled: !open, on: { click: () => act({ type: 'b-bind', how: 'hole', v: h }) } }, t)))
          : el('p', { class: 'hint' }, bdz.put.hole ? `${prt.char.name}이(가) 바늘을 댄 자리: ${prt.char.name} 쪽에서 본 ${hn(bdz.put.hole)}` : `바늘은 ${prt.char.name}이(가) 넣는다.`),
        canThr ? el('div', { class: 'bd-thr' }, el('b', {}, '건네줄 실'), C.thr.map((x) => el('button', { type: 'button', class: bdz.put.thr === x.from ? 'on' : '', 'aria-pressed': String(bdz.put.thr === x.from), disabled: !open, style: `--c:${city(x.from).col}`, on: { click: () => act({ type: 'b-bind', how: 'thr', v: x.from }) } }, el('i', {}), el('span', {}, el('b', {}, `${city(x.from).name} · ${city(x.from).colName}`), ` ${x.say}`, el('small', {}, `또렷하면: ${city(x.from).gainWord}`)))))
          : el('p', { class: 'hint' }, bdz.put.thr ? `${prt.char.name}이(가) 고른 실: ${city(bdz.put.thr).name}의 ${city(bdz.put.thr).colName}` : `실은 ${prt.char.name}이(가) 고른다.`),
        el('p', { class: 'hint' }, '자리와 실이 둘 다 맞으면 또렷한 땀, 하나만 맞으면 느슨한 땀이다. 주 행동과 따로 한다.'),
      ]));
  }
  // 본 게임: 노란 선. 한 사람은 남은 사람 수와 막힌 길을, 한 사람은 몰려오는 데를 안다
  const evz = b.evac || null, evD = evz ? ch.bosses?.[ch.nodes[s.battleNode]?.boss]?.evac || null : null;
  if (evz && evD && p) {
    const prt = s.players[other(me)], live = prt && !prt.dead, open = b.step === 'declare' && !p.dead;
    const isL = p.charId === evD.who.lead, isH = p.charId === evD.who.hold, both = !live || evz.shown, seeL = isL || both, seeH = isH || both, canL = isL || !live, canH = isH || !live;
    const L = evz.last, all = evD.street.reduce((a, x) => a + (evz.left[x.id] || 0), 0);
    head.push(el('div', { class: `odds-box pole-box evac-box${evz.all ? ' done' : ''}` },
      el('div', { class: 'link-head' }, el('b', {}, evacClock(evz, evD)), el('span', {}, `${evz.word} ${evz.out.length}/${evz.need}`), seeL ? el('span', {}, `남은 사람 ${all}명`) : null, el('span', {}, `상대가 받는 피해 ${Math.round(evacCut(evz, evD) * 100)}%`)),
      el('div', { class: 'ev-city', role: 'list', 'aria-label': '와 준 도시' }, evD.city.map((c, i) => { const x = evz.came[i]; return el('i', { role: 'listitem', class: x ? (x.ready ? 'on ready' : 'on') : '', style: `--c:${c.col}` }, c.name); })),
      L && !evz.all ? el('p', { class: `ru-last ${L.res === 'ok' && !L.open.length ? 'flip' : L.res === 'ok' ? 'loose' : 'none'}` }, el('b', {}, '지난 1분 '), L.res === 'ok' ? `${L.lead}이(가) 비었다.` : L.res === 'none' ? '아무 거리도 못 뺐다.' : L.res === 'hit' ? `${L.lead}(으)로 몰려와서 못 뺐다.` : `${L.lead}은(는) 길이 막혀 있었다.`, L.open.length ? ` ${L.open.join(', ')} 앞을 몸으로 막았다.` : '') : null,
      evz.all ? el('p', { class: 'hint' }, '노란 선 안에 두 사람과 저것뿐이다.') : [
        el('p', { class: 'hint' }, both ? (live ? '이번 1분은 막힌 길과 몰려오는 데가 둘 다에게 보인다.' : '막힌 길과 몰려오는 데가 다 보인다.') : isL ? `이쪽에는 사람 수와 막힌 길이 보인다. 어디로 몰려오는지는 ${prt.char.name}의 실에만 걸린다.` : `이쪽 실에는 어디로 몰려오는지가 걸린다. 사람 수와 막힌 길은 ${prt.char.name}에게만 보인다.`),
        el('div', { class: 'ev-grid' }, evD.street.map((x) => {
          const n = evz.left[x.id] || 0, blk = evz.cur.block.includes(x.id), hit = evz.cur.hit.includes(x.id), tell = evz.cur.tell[x.id] || {};
          return el('div', { class: `ev-st${n ? '' : ' out'}${seeH && hit ? ' hit' : ''}${seeL && blk ? ' blk' : ''}` },
            el('div', { class: 'ev-name' }, el('b', {}, x.name), el('span', {}, !n ? '비었다' : seeL ? `${n}명` : '사람 있음')),
            n ? el('small', {}, x.who) : null,
            seeL && blk ? el('p', { class: 'ev-note blk' }, tell.block) : null, seeH && hit ? el('p', { class: 'ev-note hit' }, tell.hit) : null,
            el('div', { class: 'ev-btns' },
              n && canL ? el('button', { type: 'button', class: evz.put.lead === x.id ? 'on' : '', 'aria-pressed': String(evz.put.lead === x.id), disabled: !open, on: { click: () => act({ type: 'b-evac', how: 'lead', v: x.id }) } }, '사람을 뺀다') : evz.put.lead === x.id ? el('em', {}, `${prt.char.name}이(가) 뺀다`) : null,
              canH ? el('button', { type: 'button', class: evz.put.hold === x.id ? 'on' : '', 'aria-pressed': String(evz.put.hold === x.id), disabled: !open, on: { click: () => act({ type: 'b-evac', how: 'hold', v: x.id }) } }, '앞을 맡는다') : evz.put.hold === x.id ? el('em', {}, `${prt.char.name}이(가) 맡는다`) : null));
        })),
        el('p', { class: 'hint' }, '몰려오는 거리나 막힌 거리는 못 뺀다. 둘이 같은 거리를 고르면 막힌 길도 트고 몰려오는 것도 막으면서 뺄 수 있다. 주 행동과 따로 한다.'),
      ]));
  }
  // 본 게임: 멈춘 땅. 한 사람의 둘레에서만 시간이 흐른다
  const sti = b.still || null;
  const stW = sti ? b.units.find((x) => x.charId === sti.who && !x.dead) : null;
  const flows = (z) => !stW || Math.abs(stW.zone - z) <= sti.r;
  if (sti) {
    const bs = b.units.find((x) => x.id === 'boss');
    head.push(el('div', { class: 'still-box' }, el('b', {}, '시간 '), stW ? `${stW.name}에게서 ${sti.r}칸 안에서만 흐릅니다.` : '모든 칸에서 흐릅니다.',
      bs && !bs.dead ? el('span', { class: `still-st${bs.st ? ' on' : ''}` }, bs.st ? `${nm(bs)}: 멈춰 있음 · 쌓인 피해 ${bs.bank || 0}${bs.bank ? ` (지금 깨우면 ×${stillMul(sti, bs).toFixed(2)})` : ''}${bs.bankVeil ? ` · 장막 ${bs.bankVeil}칸` : ''}` : `${nm(bs)}: 움직이고 있음`) : null,
      sti.swing ? el('span', { class: 'still-st swing' }, `쳐든 채: ${sti.swing.tell || ''}`) : null));
  }
  const board = el('div', { class: `zones${train ? ' train' : ''}` }, ZONES.map((zn, z) => el('div', { class: `zone${train && z > zmax ? ' gone' : ''}${sti ? (flows(z) ? ' flow' : ' frozen') : ''}${train && z === zmax && z > train.min ? ' tail' : ''}${wet(z) ? ` wet ${sink.look || 'water'}` : ''}${intentZone === z || (b.intent?.type === 'area' && intentZone == null) ? ' danger' : ''}${meU && meU.zone === z ? ' mine' : ''}` },
    el('div', { class: 'zone-name' }, zn, train ? carNote(z) : null, sti ? el('small', { class: 'zone-note still' }, flows(z) ? sti.names.live : sti.names.still, sti.people.includes(z) ? el('b', {}, ` ${sti.peopleWord}`) : null) : null, sink ? el('small', { class: 'zone-note' }, wet(z) ? sink.wetWord || '물' : sink.dryWord || '마른 칸') : rew && aimed(z) ? el('small', { class: 'zone-note mend' }, '맞으면 낫는 칸') : null),
    b.units.filter((u) => u.zone === z && visible(u) && !(u.dead && u.kind !== 'player')).map(unitCard))));

  // ----- 아래: 선언 / 개입 / 결과 -----
  const panel = [];
  const alive = meU && !meU.dead;
  const pDecl = partnerU ? b.decl?.[partnerU.id] : null;
  const declLine = (u, d) => {
    if (!d) return '';
    if (d.secret && u.id !== me) return b.blind ? '[거울 너머 · 보이지 않음]' : '[???] (은밀 선언)';
    const up = s.players[u.id];
    const tn = (id) => { const t = b.units.find((x) => x.id === id); return t ? (t.id === u.id ? '자신' : nm(t)) : ''; };
    const m = d.main || {};
    const mm = { attack: `공격 → ${tn(m.target)}`, skill: `「${kitSkill(up.char, m.id)?.name || up.char.skillName}」 → ${tn(m.target) || '자신'}`, ult: `★ 「${up.char.ult?.name}」${up.char.ult?.kind === 'boon' ? (m.mode === 'debuff' ? ' 약화' : ' 강화') : ''} → ${tn(m.target)}`, card: `✦ ${(b.cardDefs || []).find((c) => c.id === m.id)?.label || ''}`, focus: '방어 집중', wait: '대기', impulse: '충동' }[m.kind] || '대기';
    const sub = { item: ch.items[d.sub?.item]?.name || '물건', lure: '시선 끌기', cover: '엄호', hold: b.train?.hold?.label || '고리를 붙든다', pen: `${b.link?.pen?.[up.char.id] || '줄을 고친다'} 「${b.link?.lines.find((x) => x.id === d.sub?.id)?.name || ''}」`, snap: b.link?.snap?.label || '줄을 끊는다', tune: d.sub?.dir < 0 ? '동료 과부하 ↓' : '동료 과부하 ↑', leap: `허공 보행 ${d.sub?.dir < 0 ? '←' : '→'}2칸`, cook: `즉석 조리 ${ch.recipes?.[d.sub?.recipe]?.name || ''}`, clue: '✦ 단서', signal: `📶 신호 ${(b.signals || []).find((x) => x.id === d.sub?.id)?.label || ''}` }[d.sub?.kind];
    const mv = d.move ? `이동 ${d.move < 0 ? '←' : '→'} · ` : '';
    return `${mv}${mm}${sub ? ` · 보조: ${sub}` : ''}${d.over ? ' · 과부하 +1' : ''}${d.secret ? ' · 은밀' : ''}`;
  };

  if (s.phase === 'battle-over' || b.over) {
    const closed = b.closed?.[me];
    const partner = s.players[other(me)];
    const word = b.over === 'pvp' ? (b.winner ? `${b.units.find((u) => u.id === b.winner)?.name}의 승리. 아무도 죽지 않았다.` : '무승부.') : b.over === 'win' ? '전투에서 이겼다.' : '전투가 끝났다.';
    panel.push(el('div', { class: 'battle-over' }, el('p', { class: 'bo-word' }, word),
      el('p', { class: 'hint' }, '숨을 고르고, 하고 싶은 말이 있으면 대사칸에 남기세요. 두 사람이 모두 ‘전투 종료’를 눌러야 이야기가 이어집니다.'),
      el('button', { type: 'button', class: 'primary b-close', disabled: closed, on: { click: () => act({ type: 'b-close' }) } }, closed ? `${partner.char.name}을(를) 기다리는 중…` : '전투 종료')));
  } else if (b.step === 'cut') {
    const c = b.cut;
    const x = b.units.find((u) => u.id === c.to);
    if (c.by === me) {
      panel.push(el('div', { class: 'cut-box' }, el('b', {}, '④ 긴급 개입'),
        el('p', {}, `${x.name}에게 ${c.total} 피해가 들어온다. 이번 라운드 대응권 한 번.`),
        el('div', { class: 'battle-actions' },
          el('button', { type: 'button', class: 'primary', on: { click: () => act({ type: 'b-cut', choice: 'take' }) } }, `대신 맞기 (내가 ${c.total})`),
          el('button', { type: 'button', disabled: !c.canBarrier, on: { click: () => act({ type: 'b-cut', choice: 'barrier' }) } }, `결계 · 피해 절반 (MP ${BARRIER_MP})`),
          el('button', { type: 'button', on: { click: () => act({ type: 'b-cut', choice: 'ignore' }) } }, '외면'))));
    } else panel.push(el('p', { class: 'intent-line' }, `④ 긴급 개입: ${s.players[c.by].char.name}이(가) 고르는 중…`));
  } else if (b.step === 'declare' && alive) {
    const mine = b.decl?.[me];
    if (mine) {
      panel.push(el('div', { class: 'decl-done' }, el('p', { class: 'intent-line mine' }, `② 선언함: ${declLine(meU, mine)}`),
        el('button', { type: 'button', on: { click: () => act({ type: 'b-undo' }) } }, '선언 고치기')));
    } else panel.push(declForm());
    if (partnerU && !partnerU.dead) panel.push(el('p', { class: 'hint partner-decl' }, `${partnerU.name}: ${pDecl ? `선언 완료 · ${b.pvp ? '[???]' : declLine(partnerU, pDecl)}` : '고르는 중…'}`));
  } else if (!alive) {
    panel.push(el('p', { class: 'intent-line' }, '쓰러져 있다.'), meU?.down && !b.pvp ? el('p', { class: 'hint' }, '숨은 붙어 있다. 동료가 이기면 함께 일어나고, 지더라도 이야기는 이어진다.') : null);
  } else panel.push(el('p', { class: 'intent-line' }, '③ 해결 중…'));
  if (b.res?.length && b.step !== 'declare') panel.push(el('div', { class: 'res-line' }, b.res.map((r) => el('span', { class: 'tag res' }, `공명 ${RESONANCE[r.type].name}`))));

  function declForm() {
    const up = p;
    const kit = up.char.kit || null;
    const sk = kit ? null : skillOf(up.char);
    const ult = up.char.ult;
    const cards = (b.cardDefs || []).filter((c) => !b.used?.[c.id] && meets(c.if, ctx) && cardLit(c, b));
    const m = D.main;
    const pick = (kind, extra = {}) => { D.main = { ...D.main, kind, id: null, ...extra }; redraw(); };
    const kb = (kind, label, opts = {}) => el('button', { type: 'button', class: `${m.kind === kind && (!opts.id || m.id === opts.id) && (!opts.mode || m.mode === opts.mode) ? 'on' : ''}${opts.cls ? ` ${opts.cls}` : ''}`, disabled: opts.disabled, title: opts.title || '', on: { click: () => pick(kind, opts.extra || {}) } }, label);
    const rangeWord = (r) => (r === 0 ? '같은 칸' : `${r}칸`);
    const mainRow = el('div', { class: 'battle-actions' },
      kb('attack', `기본 공격 (사거리 ${rangeWord(meU.range)})`),
      kit ? kit.filter((k) => k.fx !== 'leap').map((k) => (b.erased || []).some((e) => e.who === me && e.kind === 'skill' && e.key === k.id) ? el('button', { type: 'button', class: 'gone', disabled: true, title: '하얗게 지워졌다. 이중 공명이나 덮어쓰기로 되찾는다.' }, '＿＿＿＿＿') : kb('skill', `${k.kind ? `[${k.kind}] ` : ''}「${k.name}」 (${k.target === 'self' ? '자신' : `사거리 ${rangeWord(k.range ?? 1)}`}) MP ${k.mp || 0}${meU.mp < (k.mp || 0) ? ' · 부족' : ''}`, { id: k.id, extra: { id: k.id }, title: `${k.desc}${meU.mp < (k.mp || 0) ? ' (마력이 모자라면 과부하가 저절로 한 단계 오른다)' : ''}` }))
        : kb('skill', `「${up.char.skillName}」 (사거리 ${sk.target === 'self' ? '자신' : rangeZ(sk.range)}) MP ${SKILL_MP}${meU.mp < SKILL_MP ? ' · 부족' : ''}`, { title: sk.desc }),
      ult ? (ult.kind === 'boon'
        ? [kb('ult', `★ ${ult.name} 강화 (사거리 2 · ${meU.ultLeft}회)`, { disabled: !meU.ultLeft, mode: 'buff', extra: { mode: 'buff' }, title: ult.desc }), kb('ult', `★ ${ult.name} 약화 (사거리 2 · ${meU.ultLeft}회)`, { disabled: !meU.ultLeft, mode: 'debuff', extra: { mode: 'debuff' }, title: ult.desc })]
        : kb('ult', `★ ${ult.name} (${ult.kind === 'feast' || ult.kind === 'equalize' ? '전장 전체' : ult.kind === 'undo' ? '아군 전체 되돌림' : ult.kind === 'maw' || ult.kind === 'zero' ? '적 전체' : `사거리 ${rangeWord(rangeZ(ult.range ?? 5))}`} · ${meU.ultLeft}회${(meU.ultFrom || 0) > b.round ? ` · ${meU.ultFrom}라운드부터` : ''})`, { disabled: !meU.ultLeft || (meU.ultFrom || 0) > b.round, title: ult.desc, cls: 'ult' })) : null,
      kb('focus', '방어 집중 (자신)', { title: `받는 피해 절반, MP +${25}, 과부하 한 단계 내림${b.erosion ? ', 침식 -15' : ''}` }),
      kb('wait', '대기 (자신)'),
      meU.ero >= 80 ? kb('impulse', '충동 · 맨몸으로 파고든다 (같은 칸까지 돌진)', { title: '피해 1.5배로 보스를 친다. 반동 15, 침식 +10. 고르지 않아도 된다.' }) : null);
    const cardRow = cards.length ? el('div', { class: 'battle-actions specials' }, cards.map((c) => el('button', {
      type: 'button', class: `special${c.spot ? ' spot' : ''}${m.kind === 'card' && m.id === c.id ? ' on' : ''}`, title: c.desc,
      on: { click: () => pick('card', { id: c.id }) },
    }, `${c.spot ? '✹' : '✦'} ${c.label} (사거리 ${rangeWord(c.range)})`, c.desc ? el('small', {}, ` ${c.desc}`) : null))) : null;
    // 대상 고르기
    let tgtRow = null;
    const ksel = m.kind === 'skill' ? kitSkill(up.char, m.id) : null;
    const needTarget = m.kind === 'attack' || (m.kind === 'ult' && !['feast', 'equalize', 'maw', 'undo', 'zero'].includes(ult?.kind)) || (m.kind === 'skill' && (ksel ? ksel.target !== 'self' : sk?.target !== 'self'));
    if (needTarget) {
      let range = meU.range;
      let pool = b.units.filter((u) => !u.dead && visible(u));
      if (m.kind === 'attack') pool = pool.filter((u) => u.side !== meU.side);
      if (m.kind === 'skill' && ksel) { range = ksel.range ?? 1; pool = pool.filter((u) => (ksel.target === 'ally' ? (u.side === meU.side && u.kind === 'player') || (b.mend && MEND_FX.has(ksel.fx) && u.kind === 'boss') : ksel.target === 'enemy' ? u.side !== meU.side : true)); }
      else if (m.kind === 'skill') { range = rangeZ(sk.range); pool = pool.filter((u) => (sk.target === 'ally' ? u.side === meU.side && u.kind === 'player' : sk.target === 'enemy' || sk.target === 'cell' ? u.side !== meU.side : true)); }
      if (m.kind === 'ult') { range = ult.kind === 'blast' ? rangeZ(ult.range ?? 5) : 2; pool = pool.filter((u) => (ult.kind === 'blast' || m.mode === 'debuff' ? u.side !== meU.side : u.side === meU.side && u.kind === 'player')); }
      const myZ = bt.unitZone(meU, D).zone;
      tgtRow = el('div', { class: 'tgt-row' }, el('span', { class: 'hint' }, '대상 '), pool.length ? pool.map((u) => {
        const d = Math.abs(u.zone - myZ);
        const off = d > range && u.id !== me;
        return el('button', { type: 'button', class: `chip${m.target === u.id ? ' on' : ''}${off ? ' off' : ''}`, title: off ? `${d}칸 떨어짐 (사거리 ${range}). 무효가 된다` : '', on: { click: () => { D.main = { ...D.main, target: u.id }; redraw(); } } }, `${u.id === me ? '자신' : nm(u)} · ${ZONES[u.zone]}번${off ? ' ✕' : ''}`);
      }) : el('span', { class: 'hint' }, '고를 대상이 없다'));
    }
    // 이동 (1칸)
    const mvb = (dir, label, dis) => el('button', { type: 'button', disabled: dis, class: (D.move || 0) === dir ? 'on' : '', on: { click: () => { D.move = dir; redraw(); } } }, label);
    const moveRow = el('div', { class: 'battle-actions move' },
      mvb(0, '제자리'),
      mvb(-1, `← ${meU.zone > 0 ? `${ZONES[meU.zone - 1]}번 칸으로` : '앞으로'} (1칸)`, meU.zone === 0),
      mvb(1, `${meU.zone < ZONES.length - 1 ? `${ZONES[meU.zone + 1]}번 칸으로` : '뒤로'} → (1칸)`, meU.zone >= zmax));
    // 보조
    const sb = (kind, label, extra = {}, opts = {}) => el('button', { type: 'button', disabled: opts.disabled, title: opts.title || '', class: D.sub.kind === kind && (extra.dir == null || D.sub.dir === extra.dir) && (extra.item == null || D.sub.item === extra.item) && (extra.recipe == null || D.sub.recipe === extra.recipe) && (extra.target == null || D.sub.target === extra.target) && (extra.id == null || D.sub.id === extra.id) ? 'on' : '', on: { click: () => { D.sub = { kind, ...extra }; redraw(); } } }, label);
    const pots = pouchPotions(up, ch);
    const dishes = Object.entries(up.pouch || {}).filter(([id, n]) => n > 0 && ch.items[id]?.dish);
    const leap = (kit || []).find((k) => k.fx === 'leap');
    const cookable = up.char.free?.key === 'cook' && !b.cooked?.[me] ? Object.entries(ch.recipes || {}).filter(([, rc]) => rc.dish && Object.entries(rc.needs || {}).every(([id, n]) => (up.pouch?.[id] || 0) + (up.items?.[id] || 0) >= n)) : [];
    const subRow = el('div', { class: 'battle-actions sub' },
      sb('none', '보조 없음'),
      leap ? [sb('leap', `「${leap.name}」 ← 2칸 (MP ${leap.mp})`, { dir: -1 }, { disabled: meU.zone === 0 || meU.mp < leap.mp, title: leap.desc }), sb('leap', `「${leap.name}」 2칸 → (MP ${leap.mp})`, { dir: 1 }, { disabled: meU.zone >= zmax || meU.mp < leap.mp, title: leap.desc })] : null,
      train?.hold && zmax > train.min ? sb('hold', `${train.hold.label} (${ZONES[zmax]}번 칸에서만)`, {}, { disabled: (meU.zone !== zmax && Math.max(0, meU.zone + (D.move || 0)) !== zmax) || train.held >= train.hold.max, title: train.held >= train.hold.max ? '이 칸의 고리는 더 버티지 못한다' : train.hold.desc || '맨 뒤 칸이 떨어지는 때를 한 라운드 늦춘다' }) : null,
      b.link && !b.link.awake && b.link.pen[p.char.id] ? b.link.lines.filter((l) => !l.done).map((l) => sb('pen', `✎ ${b.link.pen[p.char.id] || '줄을 고친다'} 「${l.name}」${l.st ? (l.st.by === me ? ' · 내가 고친 반쪽' : ' · 지금 이으면 고쳐진다') : ''}`, { id: l.id }, { title: b.link.penDesc || '두 사람이 이번 라운드나 다음 라운드 안에 같은 줄을 이어 고쳐야 한다' })) : null,
      b.link?.snap && !b.link.snapped && !b.link.awake ? sb('snap', `✂ ${b.link.snap.label}`, {}, { title: b.link.snap.desc }) : null,
      pots.map(([id, n, it]) => sb('item', `${potShort(it)} ×${n} (자신)`, { item: id, target: me })),
      b.mend ? pots.filter(([, , it]) => it.use?.hp).map(([id, n, it]) => sb('item', `${potShort(it)} ×${n} → ${nm(b.units.find((u) => u.kind === 'boss'))} (거리 무관)`, { item: id, target: 'boss' }, { title: '적을 살려서 무너뜨린다. 묶여 있으면 두 배' })) : null,
      dishes.map(([id, n]) => sb('item', `전식 「${ch.items[id].name}」 ×${n} (자신)`, { item: id, target: me }, { title: dishText(ch.items[id].dish) })),
      partnerU && !partnerU.dead ? dishes.map(([id, n]) => sb('item', `전식 「${ch.items[id].name}」 → ${partnerU.name} (같은 칸)`, { item: `${id}`, target: partnerU.id }, { disabled: partnerU.zone !== meU.zone, title: dishText(ch.items[id].dish) })) : null,
      cards.filter((c) => c.clue && !b.used?.[c.id]).map((c) => sb('clue', `✦ ${c.label} (보조 · 사거리 ${rangeWord(c.range)})`, { id: c.id }, { title: c.desc })),
      (b.signals || []).map((sg) => sb('signal', `📶 신호: ${sg.label}`, { id: sg.id }, { title: sg.hint || '거울 너머 동료에게 이 감각 하나만 건너간다. 무슨 뜻인지는 미리 약속해 두세요.' })),
      cookable.map(([rid, rc]) => sb('cook', `즉석 조리 「${rc.name}」 → ${partnerU && !partnerU.dead ? partnerU.name : '자신'} (옆 칸까지 · 전투마다 1번)`, { recipe: rid, target: partnerU && !partnerU.dead ? partnerU.id : me }, { title: `요리 판정. ${dishText(rc.dish)}` })),
      !b.pvp ? sb('lure', '시선 끌기 (자신)', {}, { title: '이번 라운드 적의 단일 공격을 내게로 (공명: 유인)' }) : null,
      partnerU && !partnerU.dead && !b.pvp ? sb('cover', '엄호 (동료 · 거리 무관)', { target: partnerU.id }, { title: '동료가 이번 라운드 받는 피해 0.7배 (공명: 보호)' }) : null,
      up.char.position === 'supporter' && partnerU && !partnerU.dead && !b.pvp ? [sb('tune', '동료 과부하 ↓ (거리 무관)', { dir: -1 }, { disabled: !partnerU.over }), sb('tune', '동료 과부하 ↑ (거리 무관)', { dir: 1 }, { disabled: partnerU.over >= 3 })] : null);
    const next = OVER[Math.min(3, (meU.over || 0) + 1)];
    const zeroOne = meU.passive === 'zeroEcho' && (meU.over || 0) === 0;
    const toggles = el('div', { class: 'battle-actions toggles' },
      el('label', { class: `tog${D.over ? ' on' : ''}${meU.over >= 3 ? ' off' : ''}` }, el('input', { type: 'checkbox', checked: D.over, disabled: meU.over >= 3, on: { change: (e) => { D.over = e.target.checked; redraw(); } } }),
        ` 과부하 +1 → ${next.name} (판정 +${next.check}, 피해 ×${next.dmg}${next.veil ? ', 장막 +1' : ''}${next.pierce ? ', 장막 무시' : ''} · 반동 ${zeroOne ? '0 (제0의 잔향)' : next.self}${next.dc ? `, 정신 판정 ${next.dc}` : ''})`),
      b.pvp ? el('span', { class: 'hint' }, '대련: 선언은 늘 은밀') : b.blind ? el('span', { class: 'hint' }, '거울에 갈려 동료의 선언이 보이지 않는다. ③ 보조의 📶 신호 하나만 건너간다.') : el('label', { class: `tog${D.secret ? ' on' : ''}` }, el('input', { type: 'checkbox', checked: D.secret, on: { change: (e) => { D.secret = e.target.checked; redraw(); } } }), ' 은밀 선언 (동료에게 [???], 공명 없음)'));
    // 공명 미리보기
    const pv = resonanceOf(bt, { ...(b.decl || {}), [me]: D });
    const resRow = b.pvp ? null : el('div', { class: 'res-preview' }, pv.length
      ? pv.map((r) => el('span', { class: 'tag res' }, `공명 예상: ${RESONANCE[r.type].name}`))
      : el('span', { class: 'hint' }, pDecl ? '공명 없음' : '동료 선언을 기다리는 중 · 공명: 표적+강타, 보호+과부하, 유인+저격, 해체+처형'));
    const pw = bz && partnerU && !partnerU.dead ? bz.now[partnerU.charId] : null;
    const beatRow = bz ? el('div', { class: 'res-preview beat-preview' },
      el('span', { class: `tag beat-${beatWord(me, D)}` }, `이 행동은 「${BEAT_WORD[beatWord(me, D)]}」`),
      bz.shown[p.char.id] && bz.now[p.char.id] !== 'any' ? el('span', { class: 'hint' }, bz.now[p.char.id] === beatWord(me, D) ? ' 내 박자와 맞는다' : ' 내 박자와 어긋난다') : null,
      pw && pDecl && !pDecl.secret ? el('span', { class: 'hint' }, pw === 'any' || beatWord(partnerU.id, pDecl) === pw ? ` · ${partnerU.name}의 선언은 박자에 맞는다` : ` · ${partnerU.name}의 선언은 박자와 어긋난다. 알려 주면 고쳐 선언할 수 있다`) : null) : null;
    return el('div', { class: 'decl-form' }, el('b', {}, '② 동시 선언'),
      el('p', { class: 'hint' }, `한 턴에 이동 · 행동 · 보조를 하나씩. 내 자리: ${ZONES[meU.zone]}번 칸 · MP ${meU.mp}/${meU.maxMp}${meU.over ? ` · 과부하 ${OVER[meU.over].name}` : ''}${meU.dish?.rounds > 0 ? ` · 전식 「${meU.dish.name}」` : ''}`),
      el('p', { class: 'hint dh' }, '① 이동'), moveRow,
      el('p', { class: 'hint dh' }, '② 행동'), mainRow,
      (() => { const t = m.kind === 'skill' ? ksel?.desc : m.kind === 'ult' ? ult?.desc : m.kind === 'attack' ? '능력치 판정으로 명중하면 기본 위력만큼 피해. 보스에게 맞으면 장막 1칸이 깎인다.' : m.kind === 'focus' ? '이번 라운드 받는 피해 절반, MP +25, 과부하 한 단계 내림.' : null; return t ? el('p', { class: 'hint skill-desc' }, t) : null; })(),
      cardRow, tgtRow,
      el('p', { class: 'hint dh' }, '③ 보조'), subRow, toggles, resRow, beatRow,
      el('button', { type: 'button', class: 'primary decl-go', on: { click: () => act({ type: 'b-decl', decl: D }) } }, '선언'));
  }

  return [...head, el('div', { class: 'battle-board z3' }, board, el('div', { class: 'decl-side' }, ...panel))];
}

// 전투 기록과 전투 중 나눈 말: 왼쪽 전투 전용 창. 대화창처럼 말은 말풍선으로, 내 말은 오른쪽에.
function battleLines(lines, me) {
  const box = el('div', { class: 'battle-lines' });
  for (const x of lines) {
    // §: 안내 상자(필살기·컨디션·음식 기운), ¶: 묘사(굵게 + 파란 형광펜)
    if (typeof x === 'string') {
      if (x.startsWith('¶')) { box.append(el('p', { class: 'desc' }, el('span', {}, x.slice(1)))); continue; }
      const hl = x.startsWith('§');
      box.append(el('p', { class: hl ? 'hl' : x.startsWith('──') ? 'rnd' : '' }, hl ? x.slice(1) : x));
      continue;
    }
    if (x.k === 'say' && x.who) {
      const mine = me && x.role === me;
      box.append(el('p', { class: `b-say${mine ? ' me' : ''}`, 'data-mine': mine ? '1' : null }, face(x.who, 'tl-face'),
        el('span', { class: 'bubble' }, el('span', { class: 'who' }, x.who), x.t, editTail(x, mine, 'say'))));
    } else if (x.k === 'think') {
      box.append(el('p', { class: 'b-think', 'data-mine': me ? '1' : null }, x.who ? `(${x.who}의 생각) ${x.t}` : x.t, editTail(x, me && x.role === me, 'think')));
    } else box.append(el('p', { class: x.k || '' }, x.t));
  }
  return box;
}

function renderSideLog(s, me) {
  renderBattleStatus(s, me);
  const box = $('battle-side');
  box.hidden = false;
  $('screen-game').classList.add('fighting');
  const b = s.battle;
  const lines = b.lines.filter((x) => typeof x === 'string' || !x.to || x.to === me);
  const keep = keepScroll(box);
  const list = battleLines(lines, me);
  list.id = 'battle-lines';
  list.dataset.keep = 'blines';
  list.dataset.stick = '1';
  put(box, el('h3', {}, '전투 기록 · 대화'), list);
  keep();
}

export function hideBattleSide() {
  const box = $('battle-side');
  if (box && !box.hidden) { box.hidden = true; $('screen-game').classList.remove('fighting'); }
  const st = $('battle-status');
  if (st && !st.hidden) { st.hidden = true; $('game-phone-slot').hidden = false; }
}

// 전투 중에는 오른쪽 문자 메시지 자리에 참가자 상태창을 띄운다
function renderBattleStatus(s, me) {
  const box = $('battle-status');
  if (!box) return;
  box.hidden = false;
  $('game-phone-slot').hidden = true;
  const b = s.battle;
  const ctx = ctxFor(s, me);
  const visible = (u) => u.kind !== 'object' || u.seen || meets(u.see, ctx);
  const knowsBoss = !b.disguise || meets(b.disguise.see, ctx);
  const nm = (u) => (u.kind === 'boss' && u.disguised ? (knowsBoss ? `${b.disguise.as}?` : '???') : u.label || u.name);
  const row = (u) => {
    const isP = u.kind === 'player';
    const st = Object.keys(u.status || {}).filter((k) => STATUS_WORD[k]).map((k) => STATUS_WORD[k]);
    const dead = u.dead ? (u.down ? '쓰러짐' : u.kind === 'object' ? '부서짐' : isP ? '사망' : '격파') : '';
    return el('div', { class: `bs-row ${u.side} ${u.kind}${u.id === me ? ' me' : ''}${u.dead ? ' dead' : ''}` },
      el('div', { class: 'bs-name' }, tokenIcon(u, s), el('b', {}, nm(u)), el('span', { class: 'bs-z' }, `${ZONES[u.zone]}번 칸`),
        isP && u.over ? el('span', { class: `over-tag o${u.over}` }, `과부하 ${u.over}`) : null),
      bar(u.kind === 'boss' && u.disguised ? u.maxHp : u.hp, u.maxHp, isP ? '' : 'boss', dead || `HP ${u.hp}/${u.maxHp}`),
      isP ? bar(u.mp, u.maxMp, 'mp', `MP ${u.mp}/${u.maxMp}`) : null,
      isP && (b.erosion || u.darkCore) ? el('div', { class: `ero${u.ero >= 80 ? ' hi' : u.ero >= 50 ? ' mid' : ''}` }, `${u.eroLabel || '침식'} ${u.ero}%`) : null,
      st.length ? el('div', { class: 'zu-st' }, st.join(' · ')) : null);
  };
  const shown = b.units.filter((u) => visible(u) && !(u.dead && u.kind !== 'player' && u.kind !== 'boss'));
  const party = shown.filter((u) => u.kind === 'player');
  const foes = shown.filter((u) => u.kind !== 'player');
  put(box, el('h3', {}, '전투 상태'), ...party.map(row), foes.length ? el('div', { class: 'bs-sep' }, b.pvp ? '' : '적') : null, ...foes.map(row));
}

// 전선 칸에 놓는 작은 아이콘: 사람은 두상, 보스·잡몹·물체는 글자 표시
function tokenIcon(u, s) {
  if (u.kind === 'player') {
    const c = s.players[u.id]?.char;
    const f = faceId(c);
    return f ? el('img', { class: 'tk-face', src: faceSrc(f), alt: '' }) : el('i', { class: 'tk-mark player' }, c?.mark || '●');
  }
  return el('i', { class: `tk-mark ${u.kind}` }, u.kind === 'boss' ? '◆' : u.kind === 'object' ? '▣' : '●');
}

// 새로 생긴 피해 숫자, 스킬 이름, 말풍선을 맵 위에 띄운다
function spawnPops(b, me) {
  const fx = b.fx || [];
  const maxId = b.fxN || 0;
  if (ui.lastFx == null || maxId < ui.lastFx) { ui.lastFx = maxId; return; }
  const layer = $('pop-layer');
  const fresh = fx.filter((f) => f.id > ui.lastFx && (!f.to || f.to === me));
  ui.lastFx = maxId;
  const stack = {};
  for (const f of fresh) {
    const cell = document.querySelector(`#story .zones [data-unit="${f.unit}"]`);
    if (!cell) continue;
    const r = cell.getBoundingClientRect();
    const k = f.unit;
    const n = stack[k] = (stack[k] || 0) + 1;
    const pop = el('div', { class: `pop ${f.kind}`, style: `left:${r.left + r.width / 2}px;top:${r.top + r.height / 2 - (n - 1) * 22}px;animation-delay:${(n - 1) * 0.18}s` }, f.text);
    layer.append(pop);
    setTimeout(() => pop.remove(), f.kind === 'say' || f.kind === 'think' ? 6200 : 2000);
  }
}
