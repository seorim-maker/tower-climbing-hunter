import {
  STATS, STAT_KEYS, GRADES, GRADE_ORDER, POSITIONS, SKILL_TYPES,
  newCharacter, statTotal, fitStatsToGrade, derive, validate,
} from './rules.js';
import { PeerJsLink, ManualLink, normalizeRoomCode } from './net.js';
import { SharedDice } from './dice.js';
import { GameHost } from './game.js';
import { skillOf } from './skills.js';
import { renderGame, moodFor } from './game-ui.js';
import { bgm } from './bgm.js';

const PROTOCOL_VERSION = 1;
const STORAGE_KEY = 'tower-hunter.character';

const $ = (id) => document.getElementById(id);

const state = {
  me: loadCharacter() || newCharacter(),
  link: null,
  partner: null,
  myReady: false,
  partnerReady: false,
  dice: null,
  game: null, // 방장만 가진다
  gameState: null,
  floor: null,
};

const floorCache = new Map();
async function loadFloor(n) {
  if (!floorCache.has(n)) {
    floorCache.set(n, fetch(`data/floor${n}.json`).then((r) => {
      if (!r.ok) throw new Error(`층 데이터를 불러오지 못했어요 (${r.status})`);
      return r.json();
    }));
  }
  return floorCache.get(n);
}

// ---------- 화면 전환 ----------

let currentScreen = null;
function show(screen) {
  if (screen === currentScreen) return;
  currentScreen = screen;
  for (const s of document.querySelectorAll('.screen')) s.hidden = s.id !== `screen-${screen}`;
  const slot = screen === 'game' ? 'game-chat-slot' : 'room-chat-slot';
  $(slot).append($('chat-panel'));
  if (screen !== 'game') bgm.play('calm');
  window.scrollTo(0, 0);
}

// ---------- 브금 ----------

function renderBgmCtl() {
  $('bgm-toggle').textContent = bgm.muted ? '브금 꺼짐' : '브금 켜짐';
  $('bgm-volume').value = bgm.volume;
}
bgm.onChange(renderBgmCtl);
renderBgmCtl();
$('bgm-toggle').addEventListener('click', () => {
  bgm.unlock();
  bgm.setMuted(!bgm.muted);
});
$('bgm-volume').addEventListener('input', (e) => {
  bgm.unlock();
  bgm.setVolume(Number(e.target.value));
});
// 브라우저는 첫 클릭 전에는 소리를 못 낸다.
document.addEventListener('pointerdown', () => bgm.unlock(), { once: true });
document.addEventListener('keydown', () => bgm.unlock(), { once: true });

let toastTimer = null;
let lastToast = null;
function showToast(t) {
  if (!t || t.id === lastToast) return;
  lastToast = t.id;
  const box = $('toast');
  box.textContent = t.text;
  box.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { box.hidden = true; }, 3500);
}

function setConn(stateName, text) {
  const el = $('conn-status');
  el.dataset.state = stateName;
  el.textContent = text;
}

// ---------- 저장 ----------

function loadCharacter() {
  try {
    const c = JSON.parse(localStorage.getItem(STORAGE_KEY));
    return c && validate(c).length === 0 ? c : null;
  } catch {
    return null;
  }
}

function saveCharacter(c) {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(c));
  } catch {
    /* 저장 공간이 막혀 있어도 게임은 계속한다 */
  }
}

// ---------- 상태창 ----------

function renderStatus(c, { ready = false } = {}) {
  const node = $('status-template').content.firstElementChild.cloneNode(true);
  const d = derive(c);
  const pos = POSITIONS[c.position];
  const skill = SKILL_TYPES[c.skillType];
  node.querySelector('.sw-grade').textContent = `${c.grade}급`;
  node.querySelector('.sw-name').textContent = c.name || '(이름 없음)';
  if (ready) {
    const badge = document.createElement('span');
    badge.className = 'ready-badge';
    badge.textContent = '준비 완료';
    node.querySelector('.sw-head').append(badge);
  }
  node.querySelector('.sw-sub').textContent = `${c.age}세 · ${pos.name} (${pos.row})`;
  node.querySelector('.sw-hp').textContent = `${d.maxHp} / ${d.maxHp}`;
  node.querySelector('.sw-mp').textContent = `${d.maxMp} / ${d.maxMp}`;

  const stats = node.querySelector('.sw-stats');
  for (const k of STAT_KEYS) {
    const dt = document.createElement('dt');
    dt.textContent = STATS[k].name;
    const dd = document.createElement('dd');
    dd.textContent = c.stats[k];
    if (k === d.mainStat) dd.className = 'main';
    stats.append(dt, dd);
  }

  const ability = node.querySelector('.sw-ability');
  ability.append('이능력 ');
  const ab = document.createElement('b');
  ab.textContent = c.abilityName || '(미정)';
  ability.append(ab, ` · 판정 보너스 +${d.checkBonus}`);

  const sk = node.querySelector('.sw-skill');
  sk.append(`고유 스킬 [${skill.name}] `);
  const sb = document.createElement('b');
  sb.textContent = c.skillName || '(미정)';
  const small = document.createElement('small');
  const own = skillOf(c);
  small.textContent = `${own.name}: ${own.desc} 층당 ${d.uniqueUses}회`;
  sk.append(sb, small);

  node.querySelector('.sw-bio').textContent = c.bio ? `"${c.bio}"` : '';
  return node;
}

// ---------- 캐릭터 생성 화면 ----------

const form = $('char-form');

function chipGroup(containerId, entries, current, onPick) {
  const box = $(containerId);
  box.replaceChildren();
  for (const [key, label] of entries) {
    const b = document.createElement('button');
    b.type = 'button';
    b.textContent = label;
    b.setAttribute('aria-pressed', String(key === current));
    b.addEventListener('click', () => onPick(key));
    box.append(b);
  }
}

function renderForm() {
  const c = state.me;
  const g = GRADES[c.grade];

  chipGroup('grade-options', GRADE_ORDER.map((k) => [k, `${k}급`]), c.grade, (k) => {
    c.grade = k;
    c.stats = fitStatsToGrade(c.stats, k);
    renderForm();
  });
  $('grade-info').textContent =
    `능력치 ${g.points}점 (각 최대 ${g.max}) · HP +${g.hp} · MP +${g.mp} · 모든 판정 +${g.bonus} · 스킬 위력 x${g.power} · 고유 스킬 층당 ${g.unique}회`;

  chipGroup('position-options', Object.entries(POSITIONS).map(([k, p]) => [k, p.name]), c.position, (k) => {
    c.position = k;
    renderForm();
  });
  $('position-info').textContent = `${POSITIONS[c.position].row} · ${POSITIONS[c.position].desc}`;

  chipGroup('skill-options', Object.entries(SKILL_TYPES).map(([k, s]) => [k, s.name]), c.skillType, (k) => {
    c.skillType = k;
    renderForm();
  });
  const st = SKILL_TYPES[c.skillType];
  const own = skillOf(c);
  $('skill-info').textContent = `주 능력치 ${STATS[st.stat].name} · ${POSITIONS[c.position].name}용 스킬 「${own.name}」: ${own.desc}`;

  const rows = $('stat-rows');
  rows.replaceChildren();
  const left = g.points - statTotal(c.stats);
  for (const k of STAT_KEYS) {
    const row = document.createElement('div');
    row.className = 'stat-row';
    const name = document.createElement('span');
    name.textContent = STATS[k].name;
    const minus = document.createElement('button');
    minus.type = 'button';
    minus.textContent = '−';
    minus.setAttribute('aria-label', `${STATS[k].name} 내리기`);
    minus.disabled = c.stats[k] <= 1;
    minus.addEventListener('click', () => { c.stats[k] -= 1; renderForm(); });
    const val = document.createElement('span');
    val.className = 'val';
    val.textContent = c.stats[k];
    const plus = document.createElement('button');
    plus.type = 'button';
    plus.textContent = '+';
    plus.setAttribute('aria-label', `${STATS[k].name} 올리기`);
    plus.disabled = c.stats[k] >= g.max || left <= 0;
    plus.addEventListener('click', () => { c.stats[k] += 1; renderForm(); });
    const desc = document.createElement('span');
    desc.className = 'desc';
    desc.textContent = STATS[k].desc;
    row.append(name, minus, val, plus, desc);
    rows.append(row);
  }
  $('points-left').textContent = left === 0 ? '배분 완료' : `남은 포인트 ${left}`;

  renderPreview();
}

function readTextFields() {
  const c = state.me;
  c.name = form.name.value.trim();
  c.age = Number(form.age.value);
  c.abilityName = form.abilityName.value.trim();
  c.skillName = form.skillName.value.trim();
  c.bio = form.bio.value.trim();
}

function fillTextFields() {
  const c = state.me;
  form.name.value = c.name;
  form.age.value = c.age;
  form.abilityName.value = c.abilityName;
  form.skillName.value = c.skillName;
  form.bio.value = c.bio;
}

function renderPreview() {
  $('my-preview').replaceChildren(renderStatus(state.me));
}

form.addEventListener('input', () => {
  readTextFields();
  renderPreview();
});

form.addEventListener('submit', (e) => {
  e.preventDefault();
  readTextFields();
  const errors = validate(state.me);
  const list = $('form-errors');
  list.replaceChildren(...errors.map((msg) => Object.assign(document.createElement('li'), { textContent: msg })));
  if (errors.length) return;
  saveCharacter(state.me);
  if (state.link?.isOpen) {
    enterRoom();
  } else {
    show('lobby');
  }
});

// ---------- 연결 화면 ----------

function lobbyError(msg) {
  const el = $('lobby-error');
  el.textContent = msg || '';
  el.hidden = !msg;
}

function resetLink() {
  state.link?.close();
  state.link = null;
}

function useLink(link) {
  state.link = link;
  link.on('open', () => {
    setConn('open', '연결됨');
    state.dice = new SharedDice((m) => link.send(m), link.role);
    enterRoom();
  });
  link.on('message', onMessage);
  link.on('close', () => {
    setConn('none', '연결 끊김');
    state.partnerReady = false;
    sysChat('동료와의 연결이 끊겼어요. 새로고침해서 다시 연결해 주세요.');
    $('btn-ready').disabled = true;
  });
}

$('btn-host').addEventListener('click', () => {
  if (!window.Peer) return lobbyError('연결 라이브러리를 불러오지 못했어요. 새로고침해 주세요.');
  resetLink();
  lobbyError('');
  const link = new PeerJsLink();
  useLink(link);
  setConn('wait', '방 여는 중…');
  $('btn-host').disabled = true;
  link.host(
    (code) => {
      $('host-code').textContent = code;
      $('host-code-box').hidden = false;
      setConn('wait', '상대 기다리는 중');
    },
    (msg) => {
      $('btn-host').disabled = false;
      setConn('none', '연결 안 됨');
      lobbyError(msg);
    },
  );
});

$('btn-copy-code').addEventListener('click', () => {
  navigator.clipboard?.writeText($('host-code').textContent);
});

$('btn-join').addEventListener('click', () => {
  const code = normalizeRoomCode($('join-code').value);
  if (code.length < 4) return lobbyError('방 코드를 입력해 주세요.');
  if (!window.Peer) return lobbyError('연결 라이브러리를 불러오지 못했어요. 새로고침해 주세요.');
  resetLink();
  lobbyError('');
  const link = new PeerJsLink();
  useLink(link);
  setConn('wait', '방 찾는 중…');
  link.join(code, (msg) => {
    setConn('none', '연결 안 됨');
    lobbyError(msg);
  });
});

$('btn-manual-host').addEventListener('click', async () => {
  resetLink();
  lobbyError('');
  const link = new ManualLink();
  useLink(link);
  $('manual-offer-out').value = '초대 코드 만드는 중…';
  try {
    $('manual-offer-out').value = await link.createInvite();
    setConn('wait', '응답 코드 기다리는 중');
  } catch (err) {
    lobbyError(err.message);
  }
});

$('btn-manual-finish').addEventListener('click', async () => {
  if (!(state.link instanceof ManualLink) || state.link.role !== 'host') return lobbyError('먼저 "초대 코드 만들기"를 눌러 주세요.');
  try {
    await state.link.finish($('manual-answer-in').value);
    setConn('wait', '연결 중…');
  } catch (err) {
    lobbyError(err.message);
  }
});

$('btn-manual-join').addEventListener('click', async () => {
  resetLink();
  lobbyError('');
  const link = new ManualLink();
  useLink(link);
  $('manual-answer-out').value = '응답 코드 만드는 중…';
  try {
    $('manual-answer-out').value = await link.acceptInvite($('manual-offer-in').value);
    setConn('wait', '방장이 연결하기를 기다리는 중');
  } catch (err) {
    $('manual-answer-out').value = '';
    lobbyError(err.message);
  }
});

for (const id of ['manual-offer-out', 'manual-answer-out']) {
  $(id).addEventListener('focus', (e) => e.target.select());
}

$('btn-edit-char').addEventListener('click', () => {
  fillTextFields();
  renderForm();
  show('create');
});

// ---------- 파티 대기실 ----------

function enterRoom() {
  state.myReady = false;
  state.link.send({ t: 'hello', v: PROTOCOL_VERSION, character: state.me });
  renderRoom();
  show('room');
}

function renderRoom() {
  $('room-me').replaceChildren(renderStatus(state.me, { ready: state.myReady }));
  if (state.partner) {
    $('room-partner').replaceChildren(renderStatus(state.partner, { ready: state.partnerReady }));
  }
  const btn = $('btn-ready');
  btn.disabled = !state.partner || !state.link?.isOpen;
  btn.textContent = state.myReady ? '준비 취소' : '준비 완료';
  const both = state.myReady && state.partnerReady;
  $('ready-state').textContent = both
    ? '둘 다 준비 완료!'
    : state.myReady ? '동료가 준비하기를 기다리는 중…' : state.partnerReady ? '동료는 준비를 마쳤어요.' : '';
  if (both) {
    $('room-msg').textContent = '[탑의 목소리] 탑의 문이 열린다.';
    if (state.link?.role === 'host' && !state.game) startGame();
  } else {
    $('room-msg').textContent = '[탑의 목소리] 파티가 결성되었다. 준비되면 탑의 문 앞에 서라.';
  }
}

$('btn-ready').addEventListener('click', () => {
  if (state.game || state.gameState) return;
  state.myReady = !state.myReady;
  state.link?.send({ t: 'ready', value: state.myReady });
  renderRoom();
});

function chatLine(who, text, cls) {
  const p = document.createElement('p');
  if (who) {
    const w = document.createElement('span');
    w.className = 'who';
    w.textContent = who;
    p.append(w);
  }
  const t = document.createElement('span');
  if (cls) t.className = cls;
  t.textContent = text;
  p.append(t);
  const log = $('chat-log');
  log.append(p);
  log.scrollTop = log.scrollHeight;
}
const sysChat = (text) => chatLine('', text, 'sys');

$('chat-form').addEventListener('submit', (e) => {
  e.preventDefault();
  const input = $('chat-input');
  const text = input.value.trim().slice(0, 200);
  if (!text || !state.link?.isOpen) return;
  state.link.send({ t: 'chat', text });
  chatLine(state.me.name, text);
  input.value = '';
});

// ---------- 탑 진행 ----------

async function startGame() {
  state.game = new GameHost(loadFloor, { host: state.me, guest: state.partner }, state.dice, (s) => {
    state.gameState = s;
    state.link?.send({ t: 'state', s });
    renderGameScreen();
  });
  state.game.start().catch((err) => sysChat(err.message));
}

function gameAct(a) {
  if (a.type === 'local-reset') {
    // 영구 사망: 저장된 캐릭터를 지우고 처음부터
    localStorage.removeItem(STORAGE_KEY);
    location.reload();
    return;
  }
  if (state.link?.role === 'host') state.game?.act('host', a);
  else state.link?.send({ t: 'act', a });
}

function renderGameScreen() {
  const s = state.gameState;
  if (!s) return;
  show('game');
  showToast(s.toast);
  if (state.floor?.floor !== s.floor) {
    state.floor = null;
    loadFloor(s.floor).then((f) => {
      state.floor = f;
      renderGameScreen();
    }).catch((err) => sysChat(err.message));
  }
  renderGame($('screen-game'), s, state.link.role, state.floor, gameAct);
  bgm.play(state.floor ? moodFor(s, state.floor) : 'explore');
}

// ---------- 메시지 처리 ----------

function onMessage(msg) {
  switch (msg.t) {
    case 'hello': {
      if (msg.v !== PROTOCOL_VERSION) {
        sysChat('동료의 게임 버전이 달라요. 둘 다 새로고침해 주세요.');
        return;
      }
      const errors = validate(msg.character);
      if (errors.length) {
        sysChat('동료의 캐릭터 정보가 올바르지 않아요.');
        return;
      }
      const isNew = !state.partner;
      state.partner = msg.character;
      state.partnerReady = false;
      if (isNew) sysChat(`${state.partner.name}(${state.partner.grade}급 ${POSITIONS[state.partner.position].name})이(가) 파티에 합류했다.`);
      else sysChat(`${state.partner.name}의 상태창이 갱신되었다.`);
      renderRoom();
      break;
    }
    case 'ready':
      state.partnerReady = Boolean(msg.value);
      renderRoom();
      break;
    case 'chat':
      if (state.partner && typeof msg.text === 'string') chatLine(state.partner.name, msg.text.slice(0, 200));
      break;
    case 'dice-c':
    case 'dice-r':
      state.dice?.handle(msg).catch?.((err) => sysChat(err.message));
      break;
    case 'state':
      if (state.link?.role !== 'guest' || !msg.s) return;
      state.gameState = msg.s;
      renderGameScreen();
      break;
    case 'act':
      if (state.link?.role === 'host') state.game?.act('guest', msg.a);
      break;
    case 'full':
      resetLink();
      show('lobby');
      lobbyError('그 방은 이미 두 명이 차 있어요.');
      setConn('none', '연결 안 됨');
      break;
    default:
      break;
  }
}

// ---------- 시작 ----------

fillTextFields();
renderForm();
show(loadCharacter() ? 'lobby' : 'create');
