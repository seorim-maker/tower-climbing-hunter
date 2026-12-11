// 화면 흐름: 연결 → 캐릭터 고르기 → 게임 (스토리/메시지/인벤토리/기록/상태)
import { PeerJsLink, ManualLink, normalizeRoomCode } from './net.js';
import { SharedDice } from './dice.js';
import { GameHost, other } from './game.js';
import { renderGame, renderMenus, renderHud, moodFor, signalOf, portrait } from './game-ui.js';
import { POSITIONS, GRADES } from './rules.js';
import { bgm } from './bgm.js';

const PROTOCOL_VERSION = 2;
const $ = (id) => document.getElementById(id);

const state = {
  link: null,
  dice: null,
  chars: null, // characters.json
  chapter: null,
  myPick: null,
  partnerPick: null,
  myReady: false,
  partnerReady: false,
  game: null, // 방장만
  gameState: null,
  tab: 'story',
  unread: 0,
  lastToast: null,
};

const loadJson = (path) => fetch(path).then((r) => {
  if (!r.ok) throw new Error(`${path}를 불러오지 못했어요 (${r.status})`);
  return r.json();
});

// ---------- 화면 ----------

let currentScreen = null;
function show(screen) {
  if (screen === currentScreen) return;
  currentScreen = screen;
  for (const s of document.querySelectorAll('.screen')) s.hidden = s.id !== `screen-${screen}`;
  const inGame = screen === 'game';
  $('hud').hidden = !inGame;
  $('tabs').hidden = !inGame;
  $('hotbar').hidden = !inGame;
  $('titlebar').hidden = inGame;
  $(inGame ? 'game-phone-slot' : 'room-phone-slot').append($('phone'));
  if (!inGame) bgm.play('calm');
  window.scrollTo(0, 0);
}

function setTab(tab) {
  state.tab = tab;
  for (const b of document.querySelectorAll('#tabs button')) b.classList.toggle('on', b.dataset.tab === tab);
  for (const t of ['story', 'phone', 'inv', 'rec', 'stat']) $(`tab-${t}`).hidden = t !== tab;
  if (tab === 'phone') { state.unread = 0; renderBadge(); scrollPhone(); }
  renderGameScreen();
  window.scrollTo(0, 0);
}
for (const b of document.querySelectorAll('#tabs button')) b.addEventListener('click', () => setTab(b.dataset.tab));

function setConn(st, text) {
  $('conn-status').dataset.state = st;
  $('conn-status').title = text;
  $('conn-label').textContent = text;
}

let toastTimer = null;
function showToast(text) {
  const el = $('toast');
  el.textContent = text;
  el.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { el.hidden = true; }, 3200);
}

// ---------- 브금 ----------

function renderBgm() {
  for (const id of ['bgm-toggle', 'bgm-toggle-2']) {
    $(id).textContent = bgm.muted ? '♪̸' : '♪';
    $(id).title = bgm.muted ? '브금 꺼짐' : '브금 켜짐';
  }
  $('bgm-volume').value = bgm.volume;
}
bgm.onChange(renderBgm);
renderBgm();
for (const id of ['bgm-toggle', 'bgm-toggle-2']) $(id).addEventListener('click', () => { bgm.unlock(); bgm.setMuted(!bgm.muted); });
$('bgm-volume').addEventListener('input', (e) => { bgm.unlock(); bgm.setVolume(Number(e.target.value)); });
document.addEventListener('pointerdown', () => bgm.unlock(), { once: true });

// ---------- 시작: 세계관 소개 ----------

loadJson('data/characters.json').then((c) => {
  state.chars = c;
  $('lobby-world').replaceChildren(...c.world.map((t) => Object.assign(document.createElement('p'), { textContent: t })));
}).catch((err) => lobbyError(err.message));
show('lobby');

// ---------- 연결 ----------

function lobbyError(msg) {
  $('lobby-error').textContent = msg || '';
  $('lobby-error').hidden = !msg;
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
    link.send({ t: 'hello', v: PROTOCOL_VERSION });
    enterRoom();
  });
  link.on('message', onMessage);
  link.on('close', () => {
    setConn('none', '연결 끊김');
    phoneLine({ sys: true, text: '동료와의 연결이 끊겼어요. 새로고침해서 다시 연결해 주세요.' });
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
    (code) => { $('host-code').textContent = code; $('host-code-box').hidden = false; setConn('wait', '상대 기다리는 중'); },
    (msg) => { $('btn-host').disabled = false; setConn('none', '연결 안 됨'); lobbyError(msg); },
  );
});
$('btn-copy-code').addEventListener('click', () => navigator.clipboard?.writeText($('host-code').textContent));
$('btn-join').addEventListener('click', () => {
  const code = normalizeRoomCode($('join-code').value);
  if (code.length < 4) return lobbyError('방 코드를 입력해 주세요.');
  if (!window.Peer) return lobbyError('연결 라이브러리를 불러오지 못했어요. 새로고침해 주세요.');
  resetLink();
  lobbyError('');
  const link = new PeerJsLink();
  useLink(link);
  setConn('wait', '방 찾는 중…');
  link.join(code, (msg) => { setConn('none', '연결 안 됨'); lobbyError(msg); });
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
  } catch (err) { lobbyError(err.message); }
});
$('btn-manual-finish').addEventListener('click', async () => {
  if (!(state.link instanceof ManualLink) || state.link.role !== 'host') return lobbyError('먼저 "초대 코드 만들기"를 눌러 주세요.');
  try { await state.link.finish($('manual-answer-in').value); setConn('wait', '연결 중…'); } catch (err) { lobbyError(err.message); }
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
  } catch (err) { $('manual-answer-out').value = ''; lobbyError(err.message); }
});
for (const id of ['manual-offer-out', 'manual-answer-out']) $(id).addEventListener('focus', (e) => e.target.select());

// ---------- 캐릭터 고르기 ----------

function enterRoom() {
  state.myReady = false;
  renderRoom();
  show('room');
}

function charById(id) {
  return state.chars?.list.find((c) => c.id === id);
}

function renderRoom() {
  if (!state.chars) return;
  const box = $('char-cards');
  box.replaceChildren();
  for (const c of state.chars.list) {
    const mine = state.myPick === c.id;
    const theirs = state.partnerPick === c.id;
    const card = document.createElement('div');
    card.className = `char-card${mine ? ' mine' : ''}${theirs ? ' taken' : ''}`;
    const head = document.createElement('div');
    head.className = 'cc-head';
    const info = document.createElement('div');
    info.innerHTML = '<div class="cc-name"></div><div class="cc-sub"></div>';
    info.querySelector('.cc-name').textContent = c.name;
    info.querySelector('.cc-sub').textContent = `${c.grade}급 ${POSITIONS[c.position].name} · ${c.age}세`;
    head.append(portrait(c, 'small'), info);
    const bio = document.createElement('div');
    bio.className = 'cc-bio';
    bio.textContent = `${c.title}. ${c.bio}.`;
    const ab = document.createElement('div');
    ab.className = 'hint';
    ab.textContent = `이능력 「${c.abilityName}」 · 스킬 「${c.skillName}」 · 위력 x${GRADES[c.grade].power}`;
    const who = document.createElement('div');
    who.className = 'cc-who';
    who.textContent = mine ? '내가 고름' : theirs ? '동료가 고름' : '';
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.textContent = mine ? '선택 취소' : '이 캐릭터로';
    btn.disabled = theirs || state.myReady || !state.link?.isOpen;
    btn.addEventListener('click', () => {
      state.myPick = mine ? null : c.id;
      state.link?.send({ t: 'pick', id: state.myPick });
      renderRoom();
    });
    card.append(head, bio, ab, who, btn);
    box.append(card);
  }
  const ok = state.myPick && state.partnerPick && state.myPick !== state.partnerPick;
  const btn = $('btn-ready');
  btn.disabled = !ok || !state.link?.isOpen;
  btn.textContent = state.myReady ? '준비 취소' : '준비 완료';
  $('ready-state').textContent = state.myReady && state.partnerReady
    ? '77층으로 들어갑니다…'
    : state.myReady ? '동료를 기다리는 중…' : state.partnerReady ? '동료는 준비를 마쳤어요.' : !state.partnerPick ? '동료가 고르는 중…' : '';
  if (ok && state.myReady && state.partnerReady && state.link?.role === 'host' && !state.game) startGame();
}

$('btn-ready').addEventListener('click', () => {
  if (state.game || state.gameState) return;
  state.myReady = !state.myReady;
  state.link?.send({ t: 'ready', value: state.myReady });
  renderRoom();
});

// ---------- 폰 메시지 ----------

const phoneMsgs = [];
function hhmm(ts) {
  const d = new Date(ts);
  return `${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`;
}
function phoneLine(m) {
  phoneMsgs.push(m);
  const el = document.createElement('div');
  el.className = `msg${m.me ? ' me' : ''}${m.fail ? ' fail' : ''}${m.sys ? ' sys' : ''}`;
  el.textContent = m.text;
  if (!m.sys) {
    const t = document.createElement('time');
    t.textContent = m.fail ? '전송 실패 · 신호 없음' : hhmm(m.ts || Date.now());
    el.append(t);
  }
  $('phone-log').append(el);
  scrollPhone();
  if (!m.me && !m.sys && currentScreen === 'game' && state.tab !== 'phone') {
    state.unread += 1;
    renderBadge();
  }
}
function scrollPhone() {
  const log = $('phone-log');
  log.scrollTop = log.scrollHeight;
}
function renderBadge() {
  $('phone-badge').hidden = !state.unread;
  $('phone-badge').textContent = state.unread;
}
function renderSignal() {
  const s = state.gameState;
  const me = state.link?.role;
  const partner = s ? s.players[other(me)] : null;
  $('phone-who').textContent = partner ? partner.char.name : (charById(state.partnerPick)?.name || '동료');
  const ok = !s || signalOf(s, state.chapter, me);
  $('phone-signal').textContent = ok ? '▂▄▆ 신호' : '신호 없음';
  $('phone-signal').classList.toggle('off', !ok);
}

$('phone-form').addEventListener('submit', (e) => {
  e.preventDefault();
  const input = $('phone-input');
  const text = input.value.trim().slice(0, 200);
  if (!text || !state.link?.isOpen) return;
  input.value = '';
  const s = state.gameState;
  const me = state.link.role;
  // 두 사람 모두 신호가 있어야 전송된다
  const ok = !s || (signalOf(s, state.chapter, me) && signalOf(s, state.chapter, other(me)));
  if (!ok) return phoneLine({ me: true, fail: true, text });
  const ts = Date.now();
  state.link.send({ t: 'chat', text, ts });
  phoneLine({ me: true, text, ts });
});

// ---------- 게임 ----------

async function startGame() {
  const chapter = await loadJson('data/chapter77.json');
  state.chapter = chapter;
  const chars = { host: charById(state.myPick), guest: charById(state.partnerPick) };
  state.game = new GameHost(chapter, chars, state.dice, (s) => {
    state.gameState = s;
    state.link?.send({ t: 'state', s });
    renderGameScreen();
  });
  state.game.start().catch((err) => phoneLine({ sys: true, text: err.message }));
}

function gameAct(a) {
  if (a.type === 'reload') return location.reload();
  if (state.link?.role === 'host') state.game?.act('host', a);
  else state.link?.send({ t: 'act', a });
}

async function renderGameScreen() {
  const s = state.gameState;
  if (!s) return;
  if (!state.chapter) {
    state.chapter = await loadJson('data/chapter77.json');
  }
  show('game');
  const me = state.link.role;
  if (s.toast && s.toast.id !== state.lastToast && (!s.toast.to || s.toast.to === me)) {
    state.lastToast = s.toast.id;
    showToast(s.toast.text);
  }
  renderHud(s, me, state.chapter);
  renderSignal();
  if (state.tab === 'story') renderGame(document.body, s, me, state.chapter, gameAct);
  else renderMenus(state.tab, s, me, state.chapter, gameAct);
  bgm.play(moodFor(s, me, state.chapter));
}

// ---------- 메시지 처리 ----------

function onMessage(msg) {
  if (!msg || typeof msg !== 'object') return;
  switch (msg.t) {
    case 'dice-c':
    case 'dice-r':
      state.dice?.handle(msg);
      break;
    case 'hello':
      if (msg.v !== PROTOCOL_VERSION) phoneLine({ sys: true, text: '동료와 게임 버전이 달라요. 둘 다 새로고침해 주세요.' });
      if (state.myPick) state.link.send({ t: 'pick', id: state.myPick });
      break;
    case 'pick':
      state.partnerPick = typeof msg.id === 'string' ? msg.id : null;
      if (state.partnerPick && state.partnerPick === state.myPick) state.myPick = null;
      state.partnerReady = false;
      renderRoom();
      break;
    case 'ready':
      state.partnerReady = Boolean(msg.value);
      renderRoom();
      break;
    case 'chat':
      phoneLine({ text: String(msg.text || '').slice(0, 200), ts: msg.ts });
      break;
    case 'state':
      if (state.link?.role !== 'guest') return;
      state.gameState = msg.s;
      renderGameScreen();
      break;
    case 'act':
      if (state.link?.role === 'host') state.game?.act('guest', msg.a);
      break;
    case 'full':
      lobbyError('이미 두 명이 들어간 방이에요.');
      break;
    default:
  }
}
