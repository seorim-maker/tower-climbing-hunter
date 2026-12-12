// 게임 화면 그리기. 상태는 방장이 보낸 것을 그대로 받아 그린다.
import { STATS, STAT_KEYS, POSITIONS, SKILL_TYPES } from './rules.js';
import { skillOf } from './skills.js';
import { other, meets, ctxFor, pagesOf, fillText, checkLabel, hintFor, HINT_DC, assignReady, ROLES } from './game.js';
import { COLS, SIZE, cellName } from './battle.js';

const el = (tag, props = {}, ...children) => {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) {
    if (k === 'class') n.className = v;
    else if (k === 'on') for (const [ev, fn] of Object.entries(v)) n.addEventListener(ev, fn);
    else if (k === 'style') n.style.cssText = v;
    else if (k === 'value') n.value = v;
    else if (v !== undefined && v !== null && v !== false) n.setAttribute(k, v === true ? '' : v);
  }
  for (const c of children.flat()) if (c !== null && c !== undefined && c !== false) n.append(c);
  return n;
};
const $ = (id) => document.getElementById(id);
const put = (node, ...kids) => node.replaceChildren(...kids.flat().filter((k) => k !== null && k !== undefined && k !== false));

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
  if (s.phase) return s.battle?.bgm || 'boss';
  const p = s.players[me];
  const node = ch?.nodes[p.at];
  if (p.stage === 'battle-intro') return ch?.bosses?.[node?.boss]?.bgm || 'boss';
  return node?.bgm || 'explore';
}

// 캐릭터 두상 그림 id (데이터의 face, 없으면 이름으로)
export const faceId = (c) => c?.face || FACES[c?.name] || null;
const faceImg = (c) => el('img', { src: `img/portraits/${faceId(c)}.png`, alt: '', 'aria-hidden': 'true' });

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

// 픽셀 아트 장면 (img/scenes/<키>.png, 410x102). 노드의 art 키가 여기 있으면 장소 규칙보다 먼저 쓴다.
const PX_ART = new Set(['m78_starnight']);
// 보스전 장면은 보스 그림(img/bosses/<보스 id>.png)을 먼저 쓴다
const ITEM_ICONS = new Set(['aronLamp', 'bellHammer', 'cueBook', 'envelope2', 'holoCard', 'lastPage', 'logbook', 'potion', 'quenchWater', 'recorder', 'snowFeather', 'ssukTteok', 'starChart', 'ticket']);
const PX_BOSS = new Set(['frost', 'white', 'firedog', 'blackknight', 'curtain']);
// 장소 → 배경 그림. 위에서부터 처음 맞는 줄을 쓴다. [장소 정규식, 그림, 챕터(생략 가능)]
const SCENE_RULES = [
  [/관리국 본부 옥상/, 'seoul_roofday'], [/특수대응실|관리국 본부/, 'seoul_office'], [/의무실/, 'seoul_clinic'], [/추모공원/, 'seoul_memorial'],
  [/세탁소 2층/, 'seoul_room'], [/세탁소/, 'seoul_laundry'],
  [/지부 옥상|북쪽 게이트|워프 게이트/, 'haran_gate'], [/상황실/, 'haran_office'], [/헌터 숙소/, 'haran_room'], [/등불 시장/, 'haran_street'],
  [/제0역/, 't77_platform'], [/객차 사이|출입문|3호차와 4호차 사이|3호차 맨 끝/, 't77_corridor'], [/일등석/, 't77_first'], [/식당칸/, 't77_dining'],
  [/기관실/, 't77_engine'], [/삼등칸/, 't77_third'], [/화물칸/, 't77_cargo'], [/차장칸/, 't77_conductor'], [/열세 번째 표지/, 't77_marker'], [/새벽역/, 't77_dawn'],
  [/별언덕/, 'm78_starhill'], [/노을골 언덕/, 'm78_hill'], [/촌장의 집/, 'm78_house'], [/종루 아래|광장|잔치 마당/, 'm78_plaza'], [/종루/, 'm78_belltop'],
  [/대장간/, 'm78_forge'], [/달못/, 'm78_pond'],
  [/극장 로비/, 's79_lobby'], [/무대 뒤/, 's79_backstage'], [/로열 박스/, 's79_box'], [/분장실/, 's79_dressing'], [/극장 무대|앙코르 극장/, 's79_stage'],
];
function sceneArt(node) {
  if (PX_ART.has(node?.art)) return node.art;
  const place = node?.place || '';
  const hit = SCENE_RULES.find(([re, , chap]) => (!chap || chap === node?.chap) && re.test(place));
  return hit ? hit[1] : null;
}
// 말하는 사람 이름 → 두상 그림 (img/portraits/<id>.png)
export const FACES = {"차이헌": "ihun", "윤솔": "sol", "석지환": "jihwan", "도은서": "eunseo", "허진": "heojin", "할머니": "grandma", "기태윤": "taeyun", "채이령": "ryeong", "남궁혁": "namgung", "오르헨": "orhen", "벨라도나": "bella", "보로": "boro", "미샤": "misha", "한올": "hanol", "무진": "mujin", "연화": "yeonhwa", "다루": "daru", "여울 할멈": "yeoul", "에녹": "enoch", "루미": "lumi", "프롬프터": "prompter"};
const face = (who, cls = 'face') => FACES[who] ? el('img', { class: cls, src: `img/portraits/${FACES[who]}.png`, alt: '', 'aria-hidden': 'true' }) : null;


function plate(node, ch, s, me) {
  const art = ARTS[node?.art] || ARTS.dusk;
  const box = $('plate');
  const boss = node?.type === 'battle' && PX_BOSS.has(node.boss);
  const scene = boss ? null : sceneArt(node);
  const px = boss || !!scene;
  box.classList.toggle('has-px', px);
  if (px) box.innerHTML = `<img class="px-art" src="${boss ? `img/bosses/${node.boss}.png` : `img/scenes/${scene}.png`}" alt="" aria-hidden="true">`;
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

function line(item, s, me) {
  if (typeof item === 'string') {
    if (item.startsWith('※')) return el('p', { class: 'note' }, item.slice(1).trim());
    return el('p', {}, fillText(item, s, me));
  }
  if (item.who === '탑의 목소리') return el('p', { class: 'sys' }, el('span', { class: 'who' }, item.who), fillText(item.text, s, me));
  const f = face(item.who);
  return el('p', { class: f ? 'dlg has-face' : 'dlg' }, f, el('span', { class: 'dlg-body' }, el('span', { class: 'who' }, item.who), el('span', { class: 'line' }, fillText(item.text, s, me))));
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
    el('div', { class: 'carry-head' }, `방금 고른 것 · ${fillText(p.carry.label || '', s, me)}`), rollView(p.carry, s, me)) : null;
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

// 이 장면에서 내가 대사칸에 쓴 생각과 혼잣말 (나에게만 보인다)
function myLines(s, me) {
  const p = s.players[me];
  const from = p.journal.findLastIndex((e) => e.k === 'scene');
  const mine = p.journal.slice(from + 1).filter((e) => e.k === 'think' || (e.k === 'say' && e.alone));
  if (!mine.length) return null;
  return el('div', { class: 'story my-lines' }, mine.map((e) => el('p', { class: `${e.k === 'think' ? 'dlg my-think' : 'dlg my-say'}${FACES[p.char.name] ? ' has-face' : ''}` },
    face(p.char.name), el('span', { class: 'dlg-body' },
      el('span', { class: 'who' }, `${p.char.name} ${e.k === 'think' ? '(생각)' : '(혼잣말)'}`),
      el('span', { class: 'line' }, e.k === 'think' ? e.t : `“${e.t}”`)))));
}

// 장면 제목 + 공통/개인 표시 + 직전 장면 다시 보기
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
  return el('div', { class: 'scene-head' },
    el('h2', {}, node.title || ''),
    el('span', { class: `kind ${joint ? 'joint' : 'solo'}` }, joint ? '공통' : '개인'),
    prev);
}

function secretCard(sec, head = '비밀 정보 · 당신에게만') {
  return el('div', { class: 'secret-card' }, el('div', { class: 'sc-head' }, head), el('h3', {}, sec.title), sec.text.map((t) => el('p', {}, t)));
}

function secretCards(p, nodeId) {
  return p.secrets.filter((x) => x.at === nodeId).map((sec) => secretCard(sec));
}

// 지능 판정으로 힌트 얻기: 장면마다 한 번. 결과는 나에게만 보인다.
function hintStrip(s, me, ch, act) {
  const p = s.players[me];
  const got = p.hints?.[p.at];
  if (got && !got.pending) {
    return el('div', { class: `hint-card${got.ok ? '' : ' fail'}` },
      el('div', { class: 'hc-head' }, `지능 판정 · d20 ${got.die} + 지능 ${got.intel}${got.grade ? ` + 등급 ${got.grade}` : ''} = ${got.total} / 목표 ${got.dc} → ${got.ok ? '성공' : '실패'}`),
      got.text.map((t) => el('p', {}, t)));
  }
  const h = hintFor(ch, p.at, ctxFor(s, me));
  if (!h) return null;
  return el('div', { class: 'hint-strip' },
    el('button', { type: 'button', class: 'hint-btn', disabled: Boolean(got?.pending), on: { click: () => act({ type: 'hint' }) } },
      got?.pending ? '생각하는 중…' : `힌트 찾기 · 지능 판정 (목표 ${h.dc ?? HINT_DC})`),
    el('span', { class: 'hint' }, '장면마다 한 번. 성공하면 실마리가 떠오릅니다.'));
}

function choiceButton(c, s, me, { mine, tags = [], onClick, disabled }) {
  const ck = checkLabel(c);
  return el('button', { class: `choice${mine ? ' mine' : ''}`, type: 'button', disabled, on: { click: onClick } },
    el('span', {}, fillText(c.label, s, me), ck ? el('span', { class: 'ck' }, ck) : null, tags.map((t) => el('span', { class: 'tg' }, t))));
}

function rollView(r, s, me, who) {
  if (r.pending) {
    return [el('div', { class: 'roll' }, el('div', { class: 'die rolling' }, '?'),
      el('div', {}, el('div', { class: 'verdict' }, '판정 중…'), el('div', { class: 'calc' }, '두 사람의 비밀값을 합쳐 주사위를 굴리는 중')))];
  }
  const out = [];
  const rr = r.roll;
  if (rr?.stat) {
    const calc = [`d20 ${rr.die}`, `${STATS[rr.stat].name} +${rr.statVal}`, rr.grade ? `등급 +${rr.grade}` : null, rr.help ? '도움 +2' : null, rr.force ? '강행 -2' : null].filter(Boolean).join(' · ') + ` = ${rr.total} / 목표 ${rr.dc}`;
    out.push(el('div', { class: 'roll' },
      el('div', { class: `die${rr.die === 20 || rr.die === 1 ? ' crit' : ''}` }, String(rr.die)),
      el('div', {}, el('div', { class: 'verdict' }, `${who ? `${who} · ` : ''}${OUTCOME_WORD[rr.outcome]}`), el('div', { class: 'calc' }, calc))));
  }
  out.push(el('div', { class: 'story' }, (r.lines || []).map((x) => line(x, s, me))));
  const fx = [];
  if (r.fx?.hp) fx.push(`HP ${r.fx.hp > 0 ? '+' : ''}${r.fx.hp}`);
  if (r.fx?.mp) fx.push(`MP ${r.fx.mp > 0 ? '+' : ''}${r.fx.mp}`);
  for (const [k, v] of Object.entries(r.fx?.vars || {})) if (v) fx.push(`${ui.meterNames?.[k] || k} ${v > 0 ? '+' : ''}${v}`);
  if (fx.length) out.push(el('div', { class: 'fx' }, fx.map((t) => el('span', {}, t))));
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
function sayBox(key, prompt, onSay, onSkip) {
  const ta = el('textarea', { id: 'say-input', maxlength: '300', rows: '3', placeholder: '여기 쓴 말이 그대로 이야기에 들어갑니다.' });
  ta.value = ui.drafts[key] || '';
  ta.addEventListener('input', () => { ui.drafts[key] = ta.value; });
  const send = () => { const t = ta.value.trim(); if (!t) return; ui.drafts[key] = ''; onSay(t); };
  return el('div', { class: 'say-box' },
    el('div', { class: 'hint' }, prompt),
    ta,
    el('div', { class: 'row' },
      onSkip ? el('button', { type: 'button', class: 'say-skip', on: { click: onSkip } }, '말하지 않는다') : null,
      el('button', { type: 'button', class: 'primary say-send', on: { click: send } }, '말한다')));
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

function talkPanel(st, s, me, ch, act, { exits, picks, npc }) {
  const p = s.players[me];
  const log = el('div', { class: 'talk-log', id: 'talk-log', 'data-keep': 'talk', 'data-stick': '1' });
  for (const e of st?.log || []) {
    if (e.kind === 'player') log.append(el('p', { class: e.role === me ? 'me' : '' }, face(e.who, 'tl-face'), el('span', { class: 'bubble' }, el('span', { class: 'who' }, e.who), e.t)));
    else if (e.kind === 'act') log.append(el('p', { class: 'act' }, e.t));
    else log.append(el('p', {}, face(e.who, 'tl-face'), el('span', { class: 'bubble' }, el('span', { class: 'who' }, e.who), fillText(e.t, s, me))));
  }
  if (!st?.log?.length) log.append(el('p', { class: 'act' }, `아래 대사칸에서 ‘말하기’로 ${npc.name}에게 말을 걸어 보세요. 무엇을 묻고 어떻게 말하느냐에 따라 대답이 달라집니다.`));
  const items = Object.entries(p.items).filter(([, n]) => n > 0);
  const gifts = items.length ? el('div', { class: 'gift-row' }, el('span', {}, '보여 주기'),
    items.map(([id]) => el('button', { type: 'button', on: { click: () => act({ type: 'give', item: id }) } }, ch.items[id]?.name || id))) : null;
  const ex = el('div', { class: 'choices' }, exits.map((e) => {
    const tags = picks && picks[other(me)]?.choice === e.id ? ['동료가 고름'] : [];
    return choiceButton(e, s, me, { mine: picks?.[me]?.choice === e.id, tags, onClick: () => act({ type: 'exit', exit: e.id }) });
  }));
  return [log, gifts, ex];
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
    const blocked = (theirs && !sl.both && !mine) || !meets(sl.if, ctx);
    return el('button', { type: 'button', class: `as-slot${mine ? ' mine' : ''}${theirs ? ' theirs' : ''}`, disabled: blocked, on: { click: () => act({ type: 'claim', slot: sl.id }) } },
      el('span', { class: 'as-label' }, fillText(sl.label, s, me), sl.both ? el('span', { class: 'ck' }, '함께 가는 길') : null),
      sl.desc ? el('span', { class: 'as-desc' }, fillText(sl.desc, s, me)) : null,
      el('span', { class: 'as-tags' },
        mine ? el('span', { class: 'as-tag mine' }, '내가 맡음') : null,
        theirs ? el('span', { class: 'as-tag' }, `${partner.char.name}이(가) 맡음`) : null));
  }));
  const ready = assignReady(node, claims, alive);
  const out = [el('p', { class: 'mode-note' }, partner.dead
    ? '갈 곳을 고르세요.'
    : '흩어질 곳을 직접 정합니다. 각자 맡을 곳을 누르고, 둘 다 ‘이대로 출발’을 누르면 갈라집니다. 다시 누르면 취소돼요.'), cards];
  if (!mineId) out.push(waitNote('맡을 곳을 골라 주세요.'));
  else if (!partner.dead && !theirsId) out.push(waitNote(`${partner.char.name}이(가) 맡을 곳을 고르는 중…`));
  else if (!ready) out.push(waitNote('배치가 맞지 않는다. 함께 가는 길은 둘 다 골라야 하고, 혼자 가는 곳은 겹칠 수 없다.'));
  if (ready) {
    out.push(goBtn('이대로 출발'));
    if (j?.done?.[other(me)] && !j?.done?.[me]) out.push(waitNote(`${partner.char.name}은(는) 이 배치로 출발할 준비가 됐다.`));
  }
  return out;
}

// ---------- 이야기 화면 ----------

export function renderGame(root, s, me, ch, act) {
  ui.rerender = () => renderGame(root, s, me, ch, act);
  ui.act = act;
  const p = s.players[me];
  const partner = s.players[other(me)];
  const node = ch.nodes[p.at];
  const ctx = ctxFor(s, me);
  const card = $('story');
  const focusId = document.activeElement?.id;
  const focused = focusId === 'say-input' || focusId === 'code-input';
  const key = `${p.at}:${p.stage}`;
  plate(node, ch, s, me);
  renderHere(s, me, ch);
  renderVoice(s, me, ch);
  if (!(p.stage === 'battle' && s.battle)) $('side-log').hidden = true;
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
      line('※ 기록 메뉴에서 동료의 이야기가 이어지는 것을 볼 수 있습니다.', s, me)));
    return;
  }

  // ----- 만날 곳에 먼저 도착해 기다리는 중 -----
  if (p.stage === 'wait') {
    const carry = p.carry && p.carry.at === p.at ? el('div', { class: 'carry' },
      el('div', { class: 'carry-head' }, `방금 고른 것 · ${fillText(p.carry.label || '', s, me)}`), rollView(p.carry, s, me)) : null;
    put(card, sceneHead(node, s, me), carry, el('div', { class: 'wait-card' },
      el('div', { class: 'big' }, '⋯'),
      el('p', {}, `여기서 ${partner.char.name}와(과) 합류한다. 동료가 도착하기를 기다리는 중…`),
      el('p', { class: 'hint' }, '기다리는 동안 메시지를 보내거나 기록을 읽어 보세요. 신호가 없는 곳에서는 메시지가 가지 않습니다.')));
    return;
  }

  // ----- 이야기의 끝 -----
  if (p.stage === 'end') {
    const pages = pagesOf(node.text, node.views, ctx);
    put(card, sceneHead(node, s, me), ...storyPages(key, pages, s, me, el('div', {},
      partner.stage !== 'end' && !partner.dead ? el('p', { class: 'status-line' }, `${partner.char.name}의 이야기는 아직 이어지는 중이다.`) : null,
      s.over === 'clear' ? logButton(s, ch) : null,
      el('p', { class: 'note' }, '데모는 여기까지입니다. 위의 ‘기록’ 메뉴에서 두 사람의 이야기를 처음부터 읽을 수 있어요.'),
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
      bottom.append(sayBox(key, fillText(node.prompt || '할 말을 직접 써 주세요.', s, me), (t) => act({ type: 'say', text: t }), () => act({ type: 'go' })));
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
    put(card, sceneHead(node, s, me), hintStrip(s, me, ch, act), ...storyPages(key, pages, s, me, bottom));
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
      bottom.append(el('div', { class: 'story said' }, j.said.map((x) => el('p', { class: `dlg${x.role === me ? ' mine-line' : ''}` },
        el('span', { class: 'who' }, x.who), el('span', { class: 'line' }, `“${x.t}”`)))));
    }
    const doneMe = j?.done?.[me];
    const waitNote = (txt) => el('p', { class: 'status-line' }, txt);
    const goBtn = (label = '계속') => continueBtn(doneMe ? '동료를 기다리는 중…' : label, () => act({ type: 'jgo' }), doneMe);
    if (p.stage === 'battle-intro') {
      bottom.append(goBtn('전투 시작'));
    } else if (node.type === 'talk') {
      const npc = npcOf(node, ch);
      const exits = (npc.exits || []).filter((e) => meets(e.if, ctx));
      bottom.append(el('p', { class: 'mode-note' }, `함께 하는 대화: 두 사람의 말이 모두 ${npc.name}에게 들립니다. 대화를 끝내려면 둘 다 같은 행동을 골라야 해요.`));
      bottom.append(...talkPanel(j?.talk, s, me, ch, act, { exits, picks: j?.picks, npc }));
    } else if (node.type === 'say') {
      if (!j?.saidBy?.[me]) {
        bottom.append(sayBox(key, fillText(node.prompt || '할 말을 직접 써 주세요.', s, me), (t) => act({ type: 'say', text: t }), () => act({ type: 'jgo' })));
      } else {
        bottom.append(el('p', { class: 'note' }, '더 할 말이 있으면 아래 대사칸의 ‘말하기’로 이어서 말할 수 있어요.'));
        bottom.append(goBtn());
      }
    } else if (node.type === 'assign') {
      bottom.append(...assignPanel(node, j, s, me, ctx, act, goBtn, waitNote));
    } else if (node.choices?.length) {
      const agree = node.mode === 'agree';
      bottom.append(el('p', { class: 'mode-note' }, agree
        ? '함께 정하는 선택: 같은 것을 골라야 진행됩니다. 의견이 갈리면 한쪽이 강행할 수 있어요 (층마다 2회, 판정 -2).'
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
            }, p.forceLeft > 0 ? `내 선택으로 강행하기 (판정 -2 · 남은 ${p.forceLeft}회)` : '이번 층 강행 횟수를 다 썼다')));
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
        if (!partner.dead) bottom.append(waitNote(theirs && !theirs.pending ? theirs.public : `${partner.char.name}은(는) 아직 무엇을 할지 고르는 중이다.`));
        if (mine && !mine.pending) bottom.append(goBtn());
      }
    } else {
      bottom.append(goBtn());
    }
    put(card, sceneHead(node, s, me), p.stage === 'joint' ? hintStrip(s, me, ch, act) : null, ...storyPages(key, pages, s, me, bottom));
    if (focused) refocus();
    return;
  }

  // ----- 전투 -----
  if (p.stage === 'battle' && s.battle) {
    put(card, ...battleView(s, me, ch, act));
    renderSideLog(s, me);
    spawnPops(s.battle, me);
    return;
  }
  put(card, el('p', { class: 'hint' }, '잠시 기다리는 중…'));
}

function refocus() {
  const ta = $('say-input') || $('code-input');
  if (ta) { ta.focus(); ta.setSelectionRange(ta.value.length, ta.value.length); }
}

// ---------- 같은 장소에 있는 사람들 ----------
// 장면의 here(이름 목록)가 있으면 그것을, 없으면 챕터의 places[장소 이름]을 쓴다. 설명은 챕터의 people.
function renderHere(s, me, ch) {
  const box = $('here');
  const p = s.players[me];
  const node = ch.nodes[p.at];
  const chap = chapOf(ch, node);
  const names = (p.stage === 'battle' && s.battle) ? [] : (node?.here || chap.places?.[node?.place] || []);
  const partner = s.players[other(me)];
  const withPartner = !partner.dead && partner.at === p.at && (node?.joint || node?.type === 'battle');
  const list = [...(withPartner ? [partner.char.name] : []), ...names];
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

// ---------- 나만 보는 대사칸 ----------

function renderVoice(s, me, ch) {
  const box = $('voice');
  if (!box.dataset.built) {
    box.dataset.built = '1';
    const input = el('input', { id: 'voice-input', maxlength: '300', autocomplete: 'off' });
    const form = el('form', { id: 'voice-form', on: { submit: (e) => {
      e.preventDefault();
      const t = input.value.trim();
      if (!t) return;
      input.value = '';
      ui.act?.({ type: 'speak', mode: ui.voice, text: t });
    } } }, input, el('button', { type: 'submit', class: 'primary' }, '보내기'));
    box.append(
      el('div', { class: 'voice-head' }, el('b', {}, '대사칸'), el('span', { class: 'hint' }, ' · 동료 화면에는 보이지 않아요'),
        el('div', { class: 'voice-modes' },
          el('button', { type: 'button', id: 'vm-say', on: { click: () => { ui.voice = 'say'; ui.voiceRefresh?.(); } } }, '말하기'),
          el('button', { type: 'button', id: 'vm-think', on: { click: () => { ui.voice = 'think'; ui.voiceRefresh?.(); } } }, '생각'))),
      form,
      el('div', { class: 'voice-hint', id: 'voice-hint' }));
  }
  ui.voiceRefresh = () => renderVoice(s, me, ch);
  const p = s.players[me];
  const node = ch.nodes[p.at];
  $('vm-say').classList.toggle('on', ui.voice === 'say');
  $('vm-think').classList.toggle('on', ui.voice === 'think');
  const inJoint = s.joint && s.joint.node === p.at;
  const talking = node?.type === 'talk' && (node.joint ? inJoint : p.stage === 'read');
  let hint;
  const fighting = p.stage === 'battle' && s.battle;
  if (ui.voice === 'think') hint = fighting ? '생각: 내 화면에만 말풍선으로 떠오르고 기록에 남습니다.' : '생각: 아무에게도 들리지 않고 내 기록에만 남습니다.';
  else if (fighting) hint = `말하기: 전장에서 외칩니다. ${s.players[other(me)].char.name}에게 들리고 말풍선이 떠오릅니다.`;
  else if (talking) hint = `말하기: ${npcOf(node, ch).name}에게 들립니다.${node.joint ? ' 동료도 함께 듣습니다.' : ''}`;
  else if (inJoint) hint = `말하기: 곁에 있는 ${s.players[other(me)].char.name}에게 들립니다.`;
  else hint = '말하기: 혼자 소리 내어 말합니다. 내 기록에 남아요.';
  $('voice-hint').textContent = hint;
  const input = $('voice-input');
  input.placeholder = ui.voice === 'think' ? '속으로 생각하기…' : '소리 내어 말하기…';
  input.disabled = p.dead || s.over === 'dead';
}

// ---------- 상단과 하단 ----------

export function renderHud(s, me, ch) {
  const p = s.players[me];
  const c = p.char;
  const node = ch.nodes[p.at];
  $('hud-portrait').classList.toggle('has-img', Boolean(faceId(c)));
  put($('hud-portrait'), faceId(c) ? faceImg(c) : (c.mark || c.name[0]));
  $('hud-name').textContent = c.name;
  $('hud-sub').textContent = `${c.grade}급 ${POSITIONS[c.position].name} · ${c.title}`;
  const chap = chapOf(ch, node);
  $('hud-place').textContent = `◆ ${node?.place || chap.floor}`;
  put($('hud-stats'), STAT_KEYS.map((k) => el('div', { class: 'stat-chip', title: STATS[k].name }, el('b', {}, STATS[k].name[0]), String(c.stats[k]))),
    el('div', { class: 'stat-chip int', title: '지능 (전투와 상관없는 판단력. 힌트 판정에 쓴다)' }, el('b', {}, '지'), String(c.int ?? 5)));
  const potions = p.items.potion || 0;
  const meter = chap.meter;
  if (meter) ui.meterNames = { ...(ui.meterNames || {}), [meter.var]: meter.label };
  const mv = meter ? (p.vars?.[meter.var] ?? 0) : 0;
  put($('hotbar'),
    el('div', { class: 'bars' },
      el('div', { class: 'bar-row' }, el('span', {}, 'HP'), bar(p.hp, p.maxHp, '', `${p.hp} / ${p.maxHp}`)),
      el('div', { class: 'bar-row' }, el('span', {}, 'MP'), bar(p.mp, p.maxMp, 'mp', `${p.mp} / ${p.maxMp}`)),
      meter ? el('div', { class: 'bar-row meter-row', title: meter.desc || '' }, el('span', {}, meter.short || '◇'),
        bar(mv, meter.max ?? 100, `meter${meter.low != null && mv <= meter.low ? ' low' : ''}`, `${meter.label} ${mv}${meter.unit || ''}`)) : null),
    el('div', { class: 'slots' },
      el('button', {
        class: 'slot', type: 'button', title: '회복약 (전투 밖에서 바로 사용)',
        disabled: !potions || s.phase || p.dead || p.hp >= p.maxHp, on: { click: () => ui.act?.({ type: 'use', item: 'potion' }) },
      }, '회복약', el('b', {}, String(potions))),
      el('div', { class: 'slot', title: '고유 스킬 남은 횟수' }, '스킬', el('b', {}, String(p.uniqueLeft))),
      el('div', { class: 'slot', title: '이번 층 강행 남은 횟수' }, '강행', el('b', {}, String(p.forceLeft)))));
}

// ---------- 메뉴: 인벤토리 / 기록 / 상태 ----------

export function renderMenus(tab, s, me, ch, act) {
  ui.act = act;
  const p = s.players[me];
  if (tab === 'inv') {
    const items = Object.entries(p.items).filter(([, n]) => n > 0);
    put($('tab-inv'), el('div', { class: 'panel' }, el('h2', {}, '인벤토리'),
      items.length ? el('div', { class: 'inv-list' }, items.map(([id, n]) => {
        const it = ch.items[id] || { name: id, desc: '' };
        return el('div', { class: 'inv-item' },
          ITEM_ICONS.has(id) ? el('img', { class: 'inv-icon', src: `img/items/${id}.png`, alt: '', 'aria-hidden': 'true' }) : el('span', { class: 'inv-icon' }),
          el('div', {}, el('div', { class: 'nm' }, it.name, el('span', { class: 'ct' }, ` ×${n}`)), el('div', { class: 'ds' }, it.desc || '')),
          it.use ? el('button', { type: 'button', disabled: s.phase || p.dead || p.hp >= p.maxHp, on: { click: () => act({ type: 'use', item: id }) } }, '사용') : null);
      })) : el('p', { class: 'hint' }, '가진 것이 없다.'),
      el('h3', {}, '칭호'),
      p.titles.length ? el('div', {}, p.titles.map((t) => el('span', { class: 'tag' }, t))) : el('p', { class: 'hint' }, '아직 없다.')));
    return;
  }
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
    const sk = skillOf(c);
    put($('tab-stat'),
      el('div', { class: 'panel sheet' },
        el('div', { class: 'sheet-head' }, portrait(c), el('div', {}, el('div', { class: 'nameplate' }, c.name), el('div', { class: 'hint' }, `${c.age}세 · ${c.title}`))),
        el('dl', {},
          el('dt', {}, '등급'), el('dd', {}, `${c.grade}급`),
          el('dt', {}, '포지션'), el('dd', {}, POSITIONS[c.position].name),
          el('dt', {}, '이능력'), el('dd', {}, `「${c.abilityName}」 · ${SKILL_TYPES[c.skillType].name}`),
          el('dt', {}, '고유 스킬'), el('dd', {}, `「${c.skillName}」 ${sk.name}. ${sk.desc}`),
          c.ult ? el('dt', {}, '필살기') : null, c.ult ? el('dd', {}, `「${c.ult.name}」 전투마다 ${c.ult.uses}회. ${c.ult.desc}`) : null,
          el('dt', {}, 'HP / MP'), el('dd', {}, `${p.hp}/${p.maxHp} · ${p.mp}/${p.maxMp}`)),
        el('div', { class: 'stats4' }, STAT_KEYS.map((k) => el('div', {}, el('b', {}, String(c.stats[k])), STATS[k].name))),
        el('p', { class: 'hint' }, `지능 ${c.int ?? 5} · 전투 능력치와 따로 쓰는 판단력. 이야기 화면의 ‘힌트 찾기’ 판정에 쓴다 (d20 + 지능, 목표 보통 15. 전투 등급은 상관없다).`),
        p.titles.length ? el('div', {}, p.titles.map((t) => el('span', { class: 'tag' }, t))) : null),
      el('div', { class: 'panel' }, el('h3', {}, '지나온 이야기'), (c.backstory || []).map((t) => el('p', {}, t))),
      p.secrets.length ? el('div', { class: 'panel' }, el('h3', {}, '나만 아는 것'), p.secrets.map((sec) => secretCard(sec, '비밀 정보'))) : null);
  }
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
      case 'roll': break; // 소설에는 주사위 숫자를 싣지 않는다
      case 'hint': if (mineView && e.ok) body.append(el('div', { class: 'hint-card' }, el('div', { class: 'hc-head' }, '떠올린 실마리'), (e.body || []).map((t) => el('p', {}, t)))); break;
      case 'sys': body.append(el('p', { class: 'r-sys' }, e.t)); break;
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
};

function battleView(s, me, ch, act) {
  const b = s.battle;
  const t = b.turn;
  const myTurn = s.phase === 'battle' && t?.unitId === me;
  const actor = b.units.find((u) => u.id === t?.unitId);
  const meU = b.units.find((u) => u.id === me);
  const p = s.players[me];
  const ctx = ctxFor(s, me);
  if (!myTurn) ui.mode = null;
  const visible = (u) => u.kind !== 'object' || u.seen || meets(u.see, ctx);
  // 정체를 숨긴 보스: 단서를 아는 사람에게는 진짜가 보인다
  const knowsBoss = !b.disguise || meets(b.disguise.see, ctx);
  const masked = (u) => u.kind === 'boss' && u.disguised;
  const tokName = (u) => (masked(u) ? (knowsBoss ? `${b.disguise.as}?` : b.disguise.as) : u.kind === 'object' ? (u.label || u.name) : u.name);
  const tokClass = (u) => (masked(u) ? `enemy object${knowsBoss ? ' marked' : ''}` : `${u.side} ${u.kind}`);

  const pick = (name) => {
    if (!myTurn || !ui.mode) return;
    const m = ui.mode;
    ui.mode = null;
    if (m === 'move') act({ type: 'b-move', cell: name });
    else if (m.startsWith('ult')) act({ type: 'b-act', kind: 'ult', cell: name, mode: m === 'ult-debuff' ? 'debuff' : 'buff' });
    else act({ type: 'b-act', kind: m, cell: name });
  };

  const intentCells = new Set(b.intent?.cells || []);
  const grid = el('div', { class: `grid${myTurn && ui.mode ? ' picking' : ''}` });
  grid.append(el('div', { class: 'gh' }));
  for (let x = 0; x < SIZE; x++) grid.append(el('div', { class: 'gh' }, COLS[x]));
  for (let y = 0; y < SIZE; y++) {
    grid.append(el('div', { class: 'gh' }, String(y + 1)));
    for (let x = 0; x < SIZE; x++) {
      const name = cellName(x, y);
      const here = b.units.filter((u) => !u.dead && u.x === x && u.y === y && visible(u));
      const cls = ['cell'];
      if (intentCells.has(name) && b.intent?.shape !== 'all') cls.push('danger');
      if (here.some((u) => u.id === t?.unitId)) cls.push('active');
      grid.append(el('button', { class: cls.join(' '), type: 'button', title: name, 'aria-label': name, 'data-cell': name, on: { click: () => pick(name) } },
        here.map((u) => el('span', { class: `tok ${tokClass(u)}${u.id === me ? ' me' : ''}`, title: tokName(u) }, tokName(u)))));
    }
  }
  const boss = b.units.find((u) => u.kind === 'boss');
  const bossShown = boss && !masked(boss);
  const units = el('div', { class: 'units' }, b.units.filter((u) => u.kind !== 'boss' && visible(u)).map((u) => el('div', { class: `unit-row${u.dead ? ' dead' : ''}${u.id === t?.unitId ? ' active' : ''}` },
    el('div', {}, el('b', {}, u.name), el('span', { class: 'calc' }, ` ${u.dead ? (u.side === 'party' && !u.down ? '사망' : '쓰러짐') : cellName(u.x, u.y)}`)),
    bar(u.hp, u.maxHp),
    el('div', { class: 'calc' }, `HP ${u.hp}/${u.maxHp}${u.side === 'party' ? ` · 이동 ${u.move} · 사거리 ${u.range}` : ''}${Object.keys(u.status).length ? ` · ${Object.keys(u.status).map((k) => STATUS_WORD[k] || k).join(', ')}` : ''}`))));

  const order = el('div', { class: 'order' }, el('span', { class: 'hint' }, '순서 '), b.order.map((id) => {
    const u = b.units.find((x) => x.id === id);
    return el('span', { class: `tag${id === t?.unitId ? ' now' : ''}${u.dead ? ' gone' : ''}` }, masked(u) ? '???' : u.name);
  }));

  const panel = [];
  if (myTurn && meU) {
    const sk = skillOf(p.char);
    const canSkill = p.uniqueLeft > 0 || p.mp >= 2;
    const modeBtn = (m, label, disabled) => el('button', {
      class: ui.mode === m ? 'on' : '', type: 'button', disabled, 'data-mode': m,
      on: { click: () => { ui.mode = ui.mode === m ? null : m; ui.rerender?.(); } },
    }, label);
    const skillBtn = sk.target === 'self'
      ? el('button', { type: 'button', 'data-mode': 'skill-self', disabled: t.actions <= 0 || !canSkill, on: { click: () => act({ type: 'b-act', kind: 'skill', cell: cellName(meU.x, meU.y) }) } }, `「${p.char.skillName}」`)
      : modeBtn('skill', `「${p.char.skillName}」 ${sk.range}칸`, t.actions <= 0 || !canSkill);
    const specials = (b.specials || []).filter((x) => !b.used[x.id] && meets(x.if, ctx));
    panel.push(el('p', { class: 'intent-line mine' }, `▶ 내 차례 · ${cellName(meU.x, meU.y)} · 행동 ${t.actions}회${t.moved ? ' · 이동 끝' : ''}`));
    panel.push(el('div', { class: 'battle-actions' },
      modeBtn('move', `이동 ${meU.move + (t.bonusMove || 0)}칸`, t.moved),
      modeBtn('attack', `공격 ${meU.range + (meU.status.empower?.reach || 0)}칸`, t.actions <= 0),
      skillBtn,
      modeBtn('item', `회복약 ${p.items.potion || 0}`, t.actions <= 0 || !(p.items.potion > 0)),
      el('button', { type: 'button', 'data-mode': 'defend', disabled: t.actions <= 0, on: { click: () => act({ type: 'b-act', kind: 'defend' }) } }, '방어'),
      el('button', { type: 'button', 'data-mode': 'end', on: { click: () => act({ type: 'b-end' }) } }, '턴 종료')));
    const ult = p.char.ult;
    if (ult) {
      const left = meU.ultLeft || 0;
      const off = t.actions <= 0 || left <= 0;
      panel.push(el('div', { class: 'battle-actions ults' },
        ult.kind === 'boon'
          ? [modeBtn('ult-buff', `★ 「${ult.name}」 버프 (${left}/${ult.uses})`, off), modeBtn('ult-debuff', `★ 「${ult.name}」 디버프 (${left}/${ult.uses})`, off)]
          : modeBtn('ult', `★ 필살기 「${ult.name}」 ${ult.range ?? 5}칸 (${left}/${ult.uses})`, off)));
    }
    if (specials.length) {
      panel.push(el('div', { class: 'battle-actions specials' }, specials.map((x) => el('button', {
        class: 'special', type: 'button', disabled: t.actions <= 0, title: x.desc, 'data-special': x.id,
        on: { click: () => act({ type: 'b-act', kind: 'special', id: x.id }) },
      }, `✦ ${x.label}`, x.desc ? el('small', {}, ` ${x.desc}`) : null))));
    }
    panel.push(el('p', { class: 'mode-note' }, ui.mode
      ? (ui.mode.startsWith('ult')
        ? `필살기 「${ult.name}」: ${ult.desc} 대상이 있는 칸을 맵에서 고르세요.`
        : `${{ move: '이동할', attack: '공격할', skill: '스킬을 쓸', item: '회복약을 쓸' }[ui.mode]} 칸을 맵에서 고르세요. 사거리를 벗어나면 번복 없이 무효입니다.`)
      : `「${p.char.skillName}」 ${sk.name}: ${sk.desc} (남은 ${p.uniqueLeft}회, 다 쓰면 MP 2)${specials.length ? ' · ✦ 는 이야기에서 알아낸 것으로만 할 수 있는 행동입니다. 전투마다 한 번.' : ''}`));
  } else {
    const an = actor && masked(actor) ? '???' : actor?.name;
    panel.push(el('p', { class: 'intent-line' }, actor ? (s.phase === 'battle' ? `${an}의 차례. 기다리는 중…` : `${an}이(가) 움직인다…`) : ''));
  }

  // 방금 누가 무엇을 했는지 (두 사람 화면에 똑같이)
  const feed = b.feed;
  const isNew = feed && feed.id !== ui.lastFeed;
  if (feed) ui.lastFeed = feed.id;
  const banner = el('div', { class: `battle-banner ${feed?.side || 'narr'}${isNew ? ' new' : ''}` },
    feed ? [feed.who ? el('span', { class: 'bn-who' }, feed.who) : null, el('span', { class: 'bn-text' }, feed.text)] : el('span', { class: 'bn-text' }, `${b.name}이(가) 앞을 막아선다.`));

  return [
    el('div', { class: 'scene-head' }, el('h2', {}, b.name), el('span', { class: 'kind joint' }, '공통'), el('span', { class: 'hint', style: 'margin-left:auto' }, `라운드 ${b.round}`)),
    boss ? el('div', { class: 'boss-bar' }, bar(bossShown ? boss.hp : boss.maxHp, boss.maxHp, 'boss', bossShown
      ? `${boss.name} ${boss.hp}/${boss.maxHp}${boss.status.stun ? ' · 정지' : ''}${b.immortal && b.revived ? ' · 죽지 않는다' : ''}`
      : `??? · ${knowsBoss ? `단서를 아는 당신에게는 ‘${b.disguise.as}?’ 하나가 다르게 보인다` : '어딘가에 숨어 있다'}`)) : null,
    b.survive ? el('p', { class: 'survive-line' }, `${b.surviveLabel || '버텨야 할 라운드'}: ${Math.min(b.round, b.survive)} / ${b.survive}`) : null,
    banner,
    b.intent ? el('p', { class: 'warn' }, `${bossShown ? boss.name : '???'}의 예고: ${b.intent.tell}${b.intent.shape === 'all' ? ' (피할 수 없음)' : ''}`) : null,
    b.mods?.length ? el('div', { class: 'mods' }, b.mods.map((m) => el('span', { class: 'tag' }, m))) : null,
    order,
    el('div', { class: 'battle-board' },
      el('div', {}, grid),
      el('div', {}, ...panel, units)),
  ];
}

function renderSideLog(s, me) {
  const box = $('side-log');
  box.hidden = false;
  const b = s.battle;
  const lines = b.lines.filter((x) => typeof x === 'string' || !x.to || x.to === me);
  const keep = keepScroll(box);
  put(box, el('h3', {}, '전투 기록'), el('div', { class: 'battle-lines', id: 'battle-lines', 'data-keep': 'blines', 'data-stick': '1' }, lines.map((x) => {
    if (typeof x !== 'string') return el('p', { class: x.k }, x.t);
    return el('p', { class: x.startsWith('──') ? 'rnd' : '' }, x);
  })));
  keep();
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
    const cell = document.querySelector(`#story .grid [data-cell="${cellName(f.x, f.y)}"]`);
    if (!cell) continue;
    const r = cell.getBoundingClientRect();
    const k = `${f.x},${f.y}`;
    const n = stack[k] = (stack[k] || 0) + 1;
    const pop = el('div', { class: `pop ${f.kind}`, style: `left:${r.left + r.width / 2}px;top:${r.top + r.height / 2 - (n - 1) * 22}px;animation-delay:${(n - 1) * 0.18}s` }, f.text);
    layer.append(pop);
    setTimeout(() => pop.remove(), f.kind === 'say' || f.kind === 'think' ? 3600 : 2000);
  }
}
