// 화면 흐름: 연결 → 캐릭터 고르기(또는 이어하기) → 게임 (스토리/인벤토리/기록/상태/설정)
import { npcReply, aiSettings, saveAiSettings, aiReady, testKey, DEFAULT_MODEL, MODELS } from './npc-ai.js';
import { PeerJsLink, ManualLink, normalizeRoomCode } from './net.js';
import { SharedDice } from './dice.js';
import { GameHost, applyGrown, other, swapRoles, addTestNodes, clockLabel, chatEditable } from './game.js';
import { renderGame, renderMenus, renderHud, moodFor, signalOf, portrait, keepScroll, faceId, scrollToMine, renderVoice, bindTyping, partnerTyping, paintTyping } from './game-ui.js';
import { POSITIONS, GRADES } from './rules.js';
import { bgm } from './bgm.js';
import { loadCampaign } from './campaign.js';
import { koFix } from './ko.js';
import { faceSrc, icon } from './dom.js';
import { initTips } from './tips.js';
import { applyLooks } from './cast.js';
import { SaveBox, StateSender, StateReceiver } from './saves.js';

const PROTOCOL_VERSION = 104; // 데모와 본 게임이 서로 연결되지 않게 번호를 따로 쓴다
const SAVE_KEY = 'tower-hunter-main.saves.v1'; // 본 게임 저장. 데모(tower-hunter.saves.v2)와 섞이지 않는다
const SLOTS = [['auto', '자동 저장'], ['s1', '슬롯 1'], ['s2', '슬롯 2'], ['s3', '슬롯 3']];
const $ = (id) => document.getElementById(id);
// 혼자 하는 시험 전투에서는 지금 조작하는 캐릭터가 '나'
// 전투 시험장: 적 이름이 미리 보이므로 주소 끝에 ?test 를 붙였을 때만 연다
const TEST_MODE = new URLSearchParams(location.search).has('test');
initTips();
for (const n of document.querySelectorAll('.test-only')) n.hidden = !TEST_MODE;
const myRole = () => (state.solo ? state.soloAs : state.link?.role);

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
  sender: new StateSender(), // 방장: 동료에게 어디까지 보냈는지
  receiver: new StateReceiver(), // 참가자: 지금까지 받은 것
  tab: 'story',
  lastToast: null,
  introShown: false,
};

const loadJson = (path) => fetch(path, { cache: 'no-cache' }).then((r) => {
  if (!r.ok) throw new Error(`${path}를 불러오지 못했어요 (${r.status})`);
  return r.json();
});

let campaignPromise = null;
function getCampaign() {
  if (!campaignPromise) campaignPromise = loadCampaign(loadJson).catch((err) => { campaignPromise = null; throw err; });
  return campaignPromise;
}

// ---------- 화면 ----------

let currentScreen = null;
function show(screen) {
  if (screen === currentScreen) return;
  currentScreen = screen;
  for (const s of document.querySelectorAll('.screen')) s.hidden = s.id !== `screen-${screen}`;
  const inGame = screen === 'game';
  $('hud').hidden = !inGame;
  $('tabs').hidden = !inGame;
  $('titlebar').hidden = inGame;
  $(inGame ? 'game-phone-slot' : 'room-phone-slot').append($('phone'));
  if (!inGame) bgm.play('bgm_67_main_title');   // 타이틀·방 화면 (곡이 오기 전에는 bgm.js의 대체곡)
  window.scrollTo(0, 0);
}

function setTab(tab) {
  state.tab = tab;
  for (const b of document.querySelectorAll('#tabs button')) b.classList.toggle('on', b.dataset.tab === tab);
  for (const t of ['story', 'daily', 'inv', 'memo', 'rec', 'shop', 'stat', 'set']) $(`tab-${t}`).hidden = t !== tab;
  renderGameScreen(true);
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
  el.textContent = koFix(text);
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
  $('bgm-volume-2').value = bgm.volume;
  $('bgm-vol-num').textContent = String(Math.round(bgm.volume * 100));
}
bgm.onChange(renderBgm);
renderBgm();
for (const id of ['bgm-toggle', 'bgm-toggle-2']) $(id).addEventListener('click', () => { bgm.unlock(); bgm.setMuted(!bgm.muted); });
for (const id of ['bgm-volume', 'bgm-volume-2']) $(id).addEventListener('input', (e) => { bgm.unlock(); bgm.setVolume(Number(e.target.value)); renderBgm(); });
document.addEventListener('pointerdown', () => bgm.unlock(), { once: true });

// ---------- 시작: 세계관 소개 ----------

loadJson('data/characters.json').then((c) => {
  state.chars = c;
  const para = (t) => Object.assign(document.createElement('p'), { textContent: t });
  const more = document.createElement('details');
  more.append(Object.assign(document.createElement('summary'), { textContent: '세계 이야기 더 보기' }), ...c.world.slice(1).map(para));
  const art = Object.assign(document.createElement('img'), { src: 'img/scenes/title_main.png', alt: '', className: 'title-art' });
  $('lobby-world').replaceChildren(art, para(c.world[0]), more);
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
    ? '이야기가 시작됩니다…'
    : state.myReady ? '동료를 기다리는 중…' : state.partnerReady ? '동료는 준비를 마쳤어요.' : !state.partnerPick ? '동료가 고르는 중…' : '';
  if (ok && state.myReady && state.partnerReady && state.link?.role === 'host' && !state.game) startGame();
  const rt = $('btn-room-test');
  const p2 = $('btn-p2-preset');
  // Part 2가 아직 없는 데모(20차 Part 1)에서는 이어 시작하는 칸을 숨긴다
  const pb = $('part2-box');
  if (pb) pb.hidden = !state.chapter?.part2;
  if (p2) {
    const can = ok && state.link?.role === 'host' && state.link?.isOpen && !state.game;
    p2.disabled = !can;
    $('p2-file-label').classList.toggle('off', !can);
    $('p2-file').disabled = !can;
    $('p2-note').textContent = state.link?.role !== 'host' ? '방장이 시작할 수 있어요.' : ok ? '' : '두 사람이 캐릭터를 다 고르면 눌러져요.';
  }
  if (rt) { rt.disabled = !ok || state.link?.role !== 'host' || !state.link?.isOpen || Boolean(state.game); $('room-test-note').textContent = state.link?.role !== 'host' ? '방장이 시작할 수 있어요.' : ok ? '' : '두 사람이 캐릭터를 다 고르면 눌러져요.'; }
  renderResume();
}

// ---------- 저장 / 불러오기 ----------

const saveBox = new SaveBox(SAVE_KEY, SLOTS.map(([k]) => k));
saveBox.onFail = () => { if (saveBox.warned) return; saveBox.warned = true; showToast('저장 공간이 가득 차서 자동 저장을 못 했어요. 설정에서 안 쓰는 슬롯을 지워 주세요.'); };
saveBox.init().then(() => renderResume());
const readSaves = () => saveBox.all();

// 실수로 누르지 않게 한 번 더 묻는 확인창 (브라우저 confirm 대신 게임 안 창)
function askConfirm(title, text, okLabel, danger = false) {
  return new Promise((resolve) => {
    const host = document.createElement('div');
    host.className = 'profile-modal confirm-modal';
    const done = (v) => { host.remove(); document.removeEventListener('keydown', onKey); resolve(v); };
    const onKey = (e) => { if (e.key === 'Escape') done(false); };
    const back = document.createElement('div');
    back.className = 'modal-back';
    back.addEventListener('click', (e) => { if (e.target === back) done(false); });
    const box = document.createElement('div');
    box.className = 'modal confirm';
    box.setAttribute('role', 'dialog');
    const h = document.createElement('h3'); h.textContent = title;
    const p = document.createElement('p'); p.textContent = text;
    const row = document.createElement('div'); row.className = 'confirm-row';
    const no = btn('취소', () => done(false));
    const ok = btn(okLabel, () => done(true), false, danger ? 'danger' : 'primary');
    row.append(no, ok);
    box.append(h, p, row); back.append(box); host.append(back);
    document.body.append(host);
    document.addEventListener('keydown', onKey);
    no.focus();
  });
}
function makeSave(s) {
  const me = myRole();
  const p = s.players[me];
  const node = state.chapter?.nodes[p.at];
  return {
    at: Date.now(),
    mine: p.charId,
    label: `${p.char.name} · ${node?.title || ''}`,
    partner: s.players[other(me)].char.name,
    s,
  };
}
function saveInfo(sv) {
  if (!sv) return '비어 있음';
  const d = new Date(sv.at);
  return `${sv.label} (동료 ${sv.partner})`;
}
function saveTime(sv) {
  if (!sv) return '';
  const d = new Date(sv.at);
  return `${d.getMonth() + 1}/${d.getDate()} ${hhmm(sv.at)}`;
}

// 상태가 바뀔 때마다 자동 저장 (전투 도중도 그대로)
function autosave(s) {
  if (s.over === 'dead' || s.test) return;
  saveBox.put('auto', makeSave(s));
}

function saveRow(slot, name, sv, buttons) {
  const row = document.createElement('div');
  row.className = 'save-row';
  const nm = document.createElement('div');
  nm.className = 'sv-name';
  nm.textContent = name;
  const info = document.createElement('div');
  info.className = 'sv-info';
  info.textContent = saveInfo(sv);
  const sm = document.createElement('small');
  sm.textContent = saveTime(sv);
  info.append(sm);
  row.append(nm, info, ...buttons);
  return row;
}
function btn(text, onClick, disabled = false, cls = '') {
  const b = document.createElement('button');
  b.type = 'button';
  b.textContent = text;
  b.disabled = disabled;
  if (cls) b.className = cls;
  b.addEventListener('click', onClick);
  return b;
}

function renderResume() {
  const saves = readSaves();
  const any = SLOTS.some(([k]) => saves[k]);
  $('resume-box').hidden = !any || Boolean(state.gameState);
  if (!any) return;
  const open = Boolean(state.link?.isOpen);
  $('resume-list').replaceChildren(...SLOTS.filter(([k]) => saves[k]).map(([k, name]) =>
    saveRow(k, name, saves[k], [btn('이어하기', async () => {
      if (await askConfirm(`${name}에서 이어할까요?`, '이 저장 시점부터 동료와 함께 이어서 해요.', '이어하기')) requestLoad(saves[k]);
    }, !open, 'primary'), delBtn(k, name, saves[k], renderResume)])));
}

// 불러오기: 방장이 처리한다. 참가자는 저장을 방장에게 보낸다.
function requestLoad(save) {
  if (!state.link?.isOpen || !save?.s) return;
  if (state.link.role === 'host') loadGame(save, 'host');
  else state.link.send({ t: 'load', save });
}

async function loadGame(save, requester) {
  let s = structuredClone(save.s); // 저장해 둔 것은 그대로 두고 베껴서 이어 간다
  if (s.players[requester]?.charId !== save.mine) s = swapRoles(s);
  if (!state.chapter) state.chapter = await getCampaign();
  // 이전 데모의 저장: 지금 이야기에 없는 장면이면 불러오지 않는다
  const lost = ['host', 'guest'].some((r) => s.players?.[r]?.at && !state.chapter.nodes?.[s.players[r].at]);
  if (lost) {
    phoneLine({ sys: true, text: '이전 데모의 저장이라 이어할 수 없어요. 새 이야기로 시작해 주세요.' });
    state.link?.send({ t: 'chat', sys: true, text: '이전 데모의 저장이라 이어할 수 없어요. 새 이야기로 시작해 주세요.' });
    return;
  }
  // 예전 저장에도 지금의 능력치·스킬 설명·필살기·추가 능력치(요리 등)·전투 체력을 입힌다
  if (!state.chars) state.chars = await loadJson('data/characters.json');
  for (const r of ['host', 'guest']) {
    const p = s.players[r];
    const fresh = state.chars.list.find((c) => c.id === p?.charId);
    if (!fresh || !p.char) continue;
    for (const k of ['stats', 'int', 'kit', 'ult', 'extra', 'combat', 'passiveText', 'passive', 'grow']) if (fresh[k] !== undefined) p.char[k] = structuredClone(fresh[k]);
    applyGrown(p.char, p.grown); // 이야기에서 자란 만큼 다시 입힌다
  }
  if (!state.game) {
    state.game = new GameHost(state.chapter, { host: s.players.host.char, guest: s.players.guest.char }, state.dice, publishState);
    state.game.npcAI = hostAI;
    state.game.aiAvail = () => aiReady() || Boolean(state.partnerAI);
    state.game.onRewrite = (r, i) => state.sender.rewrite(r, i);
  }
  state.introShown = true;
  state.sender.reset();
  state.game.load(s);
  state.link?.send({ t: 'loaded', who: requester });
  markPhoneRead();
}

function renderSettings() {
  const box = $('tab-set');
  const saves = readSaves();
  const s = state.gameState;
  const inBattle = Boolean(s?.battle);
  const wrap = document.createElement('div');
  wrap.className = 'panel';
  const h = document.createElement('h2');
  h.textContent = '저장 / 불러오기';
  const hint = document.createElement('p');
  hint.className = 'hint';
  hint.textContent = '무언가 바뀔 때마다 자동 저장돼요. 게임을 닫았다가 다시 연결해도 방에서 ‘이어하기’로 계속할 수 있어요. 메시지, 기록, 전투 중인 맵까지 그대로 돌아옵니다. 불러오면 두 사람 모두 그 시점으로 돌아가요.';
  const list = document.createElement('div');
  list.className = 'save-list';
  for (const [k, name] of SLOTS) {
    const buttons = [];
    if (k !== 'auto') {
      buttons.push(btn('저장', async () => {
        if (!s) return showToast('아직 저장할 수 있는 시점이 없어요.');
        if (!await askConfirm(`${name}에 저장할까요?`, saves[k] ? `지금 들어 있는 저장(${saveInfo(saves[k])})을 덮어써요.` : '지금 시점을 이 슬롯에 저장해요.', '저장')) return;
        saveBox.put(k, structuredClone(makeSave(s)));
        showToast(`${name}에 저장했어요.`);
        renderSettings();
      }));
    } else buttons.push(document.createElement('span'));
    buttons.push(btn('불러오기', async () => {
      if (!await askConfirm(`${name}을 불러올까요?`, '지금 진행 중인 곳에서 그 저장 시점으로 돌아가요. 동료도 함께 돌아가요.', '불러오기')) return;
      requestLoad(saves[k]);
    }, !saves[k] || !state.link?.isOpen));
    buttons.push(delBtn(k, name, saves[k], renderSettings));
    list.append(saveRow(k, name, saves[k], buttons));
  }
  wrap.append(h, hint, list);

  const snd = document.createElement('div');
  snd.className = 'panel';
  const h2 = document.createElement('h2');
  h2.textContent = '소리';
  const row = document.createElement('div');
  row.className = 'set-row';
  const vol = document.createElement('input');
  vol.type = 'range'; vol.min = '0'; vol.max = '1'; vol.step = '0.05'; vol.value = bgm.volume;
  vol.addEventListener('input', () => { bgm.unlock(); bgm.setVolume(Number(vol.value)); });
  row.append(btn(bgm.muted ? '배경음악 켜기' : '배경음악 끄기', () => { bgm.unlock(); bgm.setMuted(!bgm.muted); renderSettings(); }), vol);
  snd.append(h2, row);

  const help = document.createElement('div');
  help.className = 'panel';
  const h3 = document.createElement('h2');
  h3.textContent = '세계관 다시 보기';
  help.append(h3, btn('세계관 안내 열기', () => showIntro()));
  box.replaceChildren(wrap, snd, aiPanel(), help);
}
function delBtn(k, name, sv, after) {
  return btn('지우기', async () => {
    if (!await askConfirm(`${name}을 지울까요?`, `${saveInfo(sv)} 저장이 사라지고 되돌릴 수 없어요.`, '지우기', true)) return;
    saveBox.del(k);
    showToast(`${name}을 비웠어요.`);
    after();
  }, !sv, 'danger');
}

// ---------- NPC AI (Gemini) ----------
// 방장만 Gemini를 부른다. 키는 이 브라우저에만 저장되고, 동료에게도 보내지 않는다.
// 방장에게 키가 없으면 키가 있는 동료 브라우저에 대신 물어본다 (키는 어느 쪽에서도 밖으로 나가지 않는다)
const aiWait = new Map();
let aiSeq = 0;
function hostAI(args) {
  if (aiReady()) return npcReply(args);
  if (state.partnerAI && state.link?.isOpen) {
    const id = ++aiSeq;
    return new Promise((resolve) => {
      const t = setTimeout(() => { aiWait.delete(id); resolve({ fail: '동료 쪽 AI 응답이 너무 늦어요' }); }, 40000);
      aiWait.set(id, (out) => { clearTimeout(t); resolve(out); });
      state.link.send({ t: 'ai-req', id, args: JSON.parse(JSON.stringify(args)) });
    });
  }
  return Promise.resolve({ fail: 'nokey' });
}
// 내 브라우저에 AI 키가 있는지 동료에게 알린다 (키 자체는 보내지 않는다)
function announceAI() { state.link?.send({ t: 'ai-on', v: aiReady() }); }

function aiPanel() {
  const cfg = aiSettings();
  const box = document.createElement('div');
  box.className = 'panel';
  const h = document.createElement('h2');
  h.textContent = 'NPC AI 대화 (Gemini)';
  const hint = document.createElement('p');
  hint.className = 'hint';
  hint.textContent = 'Gemini API 키를 넣으면 NPC가 정해진 키워드 대신 자유롭게 대답해요. 둘 중 한 사람만 넣어도 두 사람 대화가 모두 돌아가요 (방장 키가 먼저). 키는 이 브라우저에만 저장되고 동료에게는 보내지 않아요. 실패하면 NPC 대답 칸에 이유가 나와요.';
  const status = document.createElement('p');
  status.className = 'hint';
  status.textContent = cfg.key ? `키 저장됨 (끝 4자리 ${cfg.key.slice(-4)}) · 모델 ${cfg.model} · ${cfg.on ? '켜짐' : '꺼짐'}` : '키 없음 · 키워드 대화로 진행';
  const row = document.createElement('div');
  row.className = 'set-row ai-row';
  const key = document.createElement('input');
  key.type = 'password'; key.placeholder = 'Gemini API 키 (AIza…)'; key.autocomplete = 'off';
  const model = document.createElement('select');
  model.title = '모델';
  const opts = MODELS.some(([id]) => id === cfg.model) ? MODELS : [...MODELS, [cfg.model, cfg.model]];
  for (const [id, label] of opts) { const o = document.createElement('option'); o.value = id; o.textContent = label; if (id === (cfg.model || DEFAULT_MODEL)) o.selected = true; model.append(o); }
  model.addEventListener('change', () => { if (cfg.key) { saveAiSettings({ model: model.value }); showToast(`모델을 바꿨어요: ${model.value}`); } });
  row.append(key, model,
    btn('저장하고 시험', async () => {
      const k = key.value.trim() || cfg.key;
      if (!k) return showToast('키를 넣어 주세요.');
      showToast('Gemini에 연결해 보는 중…');
      const r = await testKey(k, model.value.trim());
      if (!r.ok) return showToast(`연결 실패: ${r.msg}. 키를 확인해 주세요.`);
      saveAiSettings({ key: k, model: r.model, on: true });
      announceAI();
      showToast(`연결됐어요. 이제 NPC가 AI로 대답해요. (${r.model})`);
      renderSettings();
    }),
    btn(cfg.on ? 'AI 끄기' : 'AI 켜기', () => { saveAiSettings({ on: !cfg.on }); announceAI(); renderSettings(); }, !cfg.key),
    btn('키 지우기', () => { saveAiSettings({ key: '' }); announceAI(); renderSettings(); }, !cfg.key));
  const note = document.createElement('p');
  note.className = 'hint';
  note.innerHTML = '키는 <a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener">Google AI Studio</a>에서 무료로 만들 수 있어요.';
  box.append(h, hint, status, row, note);
  return box;
}

// ---------- 세계관 안내 ----------

function showIntro() {
  const body = $('intro-body');
  body.replaceChildren();
  for (const t of state.chars?.world || []) {
    const p = document.createElement('p');
    p.textContent = t;
    body.append(p);
  }
  const ul = document.createElement('ul');
  for (const t of [
    '두 사람은 각자의 이야기에서 시작합니다. 제목 옆 ‘개인’은 나만 보는 장면, ‘공통’은 동료와 함께 있는 장면이에요.',
    '캐릭터의 말은 게임이 정하지 않아요. 오른쪽 대사칸에 직접 쓰세요. ‘잡담’은 두 사람끼리만 보는 이야기라 인물들은 듣지 못하고, ‘생각’은 동료에게도 보이지 않습니다.',
    '떨어져 있을 때는 메시지로만 서로의 상황을 알 수 있어요. 신호가 없는 곳도 있습니다.',
    '탑 안에서 죽은 사람은 돌아오지 않습니다.',
  ]) {
    const li = document.createElement('li');
    li.textContent = t;
    ul.append(li);
  }
  body.append(ul);
  $('intro').hidden = false;
}
$('intro-close').addEventListener('click', () => { $('intro').hidden = true; });

$('btn-ready').addEventListener('click', () => {
  if (state.game || state.gameState) return;
  state.myReady = !state.myReady;
  state.link?.send({ t: 'ready', value: state.myReady });
  renderRoom();
});

// ---------- 폰 메시지 ----------

const phoneMsgs = []; // 게임 전 대기실 메시지와 연결 알림
function hhmm(ts) {
  const d = new Date(ts);
  return `${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`;
}
// 게임 속 시각 (채팅 말풍선 옆): 오후 3:00
function gameHM(h) {
  const hh = Math.floor(h), mm = Math.round((h - hh) * 60) % 60;
  const part = hh < 12 ? '오전' : '오후';
  const h12 = hh % 12 === 0 ? 12 : hh % 12;
  return `${part} ${h12}:${String(mm).padStart(2, '0')}`;
}
const msgTime = (m) => (m.gh != null ? gameHM(m.gh) : hhmm(m.ts || Date.now()));
// 대기실에서는 내가 보낸 시각(ts)으로, 게임 중에는 번호(id)로 고칠 메시지를 가리킨다
function phoneLine(m) {
  m = { ts: Date.now(), ...m };
  if (m.me) m.edit = { ts: m.ts };
  phoneMsgs.push(m);
  if (state.gameState) return renderPhone();
  $('phone-log').append(phoneEl(m));
  scrollPhone();
}
function phoneEl(m) {
  const el = document.createElement('div');
  el.className = `msg${m.me ? ' me' : ''}${m.fail ? ' fail' : ''}${m.sys ? ' sys' : ''}${m.who ? ' npc' : ''}`;
  if (m.who) {
    const b = document.createElement('b');
    b.className = 'msg-who';
    b.textContent = m.who;
    el.append(b);
  }
  el.append(document.createTextNode(m.text));
  if (!m.sys) {
    const t = document.createElement('time');
    t.textContent = `${m.ed ? '수정됨 · ' : ''}${m.fail ? '전송 실패 · 신호 없음' : msgTime(m)}`;
    if (m.unread) { const one = document.createElement('i'); one.className = 'msg-one'; one.textContent = '1'; t.prepend(one); }
    if (m.edit) {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'line-edit'; b.title = '고치기';
      b.append(icon('pencil', '고치기'));
      b.addEventListener('click', () => startChatEdit(m));
      t.append(b);
    }
    el.append(t);
  }
  return el;
}
// 게임 중: 카톡 목록처럼 대화 상대마다 방이 따로 있다. 목록에서 프로필을 누르면 그 사람과의 대화가 열린다.
// 동료 방에는 동료와 주고받은 메시지와 알림이, NPC 방에는 그 사람이 보낸 문자가 모인다.
let phoneShown = '';
state.phoneRoom = null;
state.phoneSeen = {};
function phoneRooms(s, me) {
  const partner = s.players[other(me)];
  const rooms = new Map();
  rooms.set('partner', { key: 'partner', name: partner.char.name, face: faceId(partner.char), msgs: [] });
  const seen = s.chatRead?.[other(me)] || 0;
  for (const m of s.chat || []) {
    if (m.to && m.to !== me) continue;
    const msg = { ts: m.ts, day: m.day ?? null, gh: m.gh ?? null, text: m.text, me: m.from === me, fail: m.fail, sys: m.from === 'sys', ed: m.ed, edit: m.id && chatEditable(m, me) ? { id: m.id } : null };
    // 단체방: 이야기 속에서 생긴 방. 보낸 사람 이름을 말풍선 위에
    if (m.room) {
      const g = s.groups?.[m.room];
      const key = `grp:${m.room}`;
      if (!rooms.has(key)) rooms.set(key, { key, room: m.room, name: g?.name || '단체방', sub: g?.members?.length ? `${g.members.length}명` : '', msgs: [] });
      if (m.from === 'npc') msg.who = m.who;
      else if (!msg.me && s.players[m.from]) msg.who = s.players[m.from].char.name;
      rooms.get(key).msgs.push(msg);
      continue;
    }
    // NPC 방: 그 사람이 보낸 문자와, 이야기 속에서 내가 그 사람에게 보낸 문자
    const npc = m.from === 'npc' ? m.who : m.npc;
    if (npc) {
      const key = `npc:${npc}`;
      if (!rooms.has(key)) rooms.set(key, { key, name: npc, face: faceId({ name: npc }), msgs: [], readOnly: true });
      rooms.get(key).msgs.push(msg);
    } else {
      // 카톡처럼: 동료가 아직 읽지 않은 내 메시지 옆에 '1'
      if (msg.me && !msg.fail && !partner.dead && m.ts > seen) msg.unread = true;
      rooms.get('partner').msgs.push(msg);
    }
  }
  for (const m of phoneMsgs) if (m.sys && m.ts > (state.gameStartTs || 0)) rooms.get('partner').msgs.push(m);
  for (const r of rooms.values()) r.msgs.sort((a, b) => a.ts - b.ts);
  // 카톡처럼 최근에 말이 오간 방이 위로
  const lastTs = (r) => r.msgs.filter((m) => !m.sys).at(-1)?.ts || 0;
  return [...rooms.values()].sort((a, b) => lastTs(b) - lastTs(a));
}
function avatar(r) {
  const d = document.createElement('div');
  d.className = 'ph-avatar';
  if (r.face) { const i = document.createElement('img'); i.src = faceSrc(r.face); i.alt = ''; d.append(i); } else d.textContent = r.room ? '👥' : r.name[0];
  return d;
}
function renderPhone() {
  const s = state.gameState;
  const me = myRole();
  if (!s || !me) return;
  const rooms = phoneRooms(s, me);
  const room = rooms.find((r) => r.key === state.phoneRoom);
  if (room) state.phoneSeen[room.key] = room.msgs.at(-1)?.ts || 0;
  // 동료 방을 열어 두고 있으면 읽음 표시를 보낸다 (동료 화면의 '1'이 지워진다)
  if (room?.key === 'partner' && !document.hidden) {
    const last = Math.max(0, ...room.msgs.filter((m) => !m.sys).map((m) => m.ts || 0));
    if (last > (s.chatRead?.[me] || 0) && last !== state.readSent) { state.readSent = last; gameAct({ type: 'read', ts: last }); }
  }
  const unread = (r) => r.msgs.filter((m) => !m.me && !m.sys && m.ts > (state.phoneSeen[r.key] || 0)).length;
  const key = `${state.phoneRoom}|${s.chatRead?.[other(me)] || 0}|${rooms.map((r) => `${r.key}:${r.msgs.length}:${r.msgs.at(-1)?.ts}:${unread(r)}:${r.msgs.reduce((n, m) => n + (m.ed || 0), 0)}`).join('|')}`;
  if (key === phoneShown) return;
  phoneShown = key;
  const listMode = !room;
  $('phone-list').hidden = !listMode;
  $('phone-log').hidden = listMode;
  $('phone-back').hidden = listMode;
  $('phone-form').hidden = listMode || room.readOnly;
  if (state.phoneEdit && state.phoneEdit.room !== state.phoneRoom) endChatEdit();
  renderSignal();
  if (listMode) {
    const total = rooms.reduce((n, r) => n + unread(r), 0);
    $('phone-who').textContent = total ? `채팅 · 안 읽음 ${total}` : '채팅';
    $('phone-list').replaceChildren(...rooms.map((r) => {
      const last = r.msgs.filter((m) => !m.sys).at(-1);
      const row = document.createElement('button');
      row.type = 'button';
      row.className = 'ph-row';
      const info = document.createElement('div');
      info.className = 'ph-info';
      const nm = document.createElement('b'); nm.textContent = r.sub ? `${r.name} ${r.sub}` : r.name;
      const pv = document.createElement('span'); pv.textContent = last ? last.text : '아직 대화가 없어요';
      info.append(nm, pv);
      const side = document.createElement('div');
      side.className = 'ph-side';
      const tm = document.createElement('time'); tm.textContent = last ? msgTime(last) : '';
      side.append(tm);
      const n = unread(r);
      if (n) { const bd = document.createElement('i'); bd.className = 'ph-badge'; bd.textContent = String(n); side.append(bd); }
      row.append(avatar(r), info, side);
      row.addEventListener('click', () => { state.phoneRoom = r.key; phoneShown = ''; renderPhone(); const l = $('phone-log'); l.scrollTop = l.scrollHeight; });
      return row;
    }));
    return;
  }
  $('phone-who').textContent = room.name;
  const log = $('phone-log');
  const atBottom = log.scrollTop + log.clientHeight >= log.scrollHeight - 24;
  const top = log.scrollTop;
  // 날짜가 바뀌는 곳마다 구분선 (게임 속 날짜. 예전 메시지는 실제 날짜)
  const dayKey = (m) => (m.day != null ? `d${m.day}` : new Date(m.ts || 0).toDateString());
  const dayName = (m) => (m.day != null ? clockLabel({ day: m.day, hour: 9 }).date : new Date(m.ts || 0).toLocaleDateString('ko-KR', { month: 'long', day: 'numeric', weekday: 'short' }));
  const nodes = [];
  let lastKey = null;
  for (const m of room.msgs) {
    const k = dayKey(m);
    if (k !== lastKey) { const d = document.createElement('div'); d.className = 'msg-day'; d.textContent = dayName(m); nodes.push(d); lastKey = k; }
    nodes.push(phoneEl(m));
  }
  log.replaceChildren(...nodes);
  if (!room.msgs.length) { const e = document.createElement('div'); e.className = 'msg sys'; e.textContent = room.readOnly ? '받은 문자가 없어요.' : '메시지를 보내 보세요.'; log.append(e); }
  const sent = room.msgs.length !== state.phoneLen && room.msgs.at(-1)?.me; // 내가 막 보냈을 때만 맨 아래로 (고쳤을 때는 보던 자리)
  state.phoneLen = room.msgs.length;
  log.scrollTop = atBottom || sent ? log.scrollHeight : top;
}
// 이어하기: 저장 속 채팅은 저장할 때 이미 읽은 것이다. 방마다 마지막 메시지까지 읽음으로 두고 안 읽음 배지를 지운다
function markPhoneRead() {
  const s = state.gameState;
  const me = myRole();
  if (!s || !me || !s.players?.[me]) return;
  state.markReadNext = 0;
  for (const r of phoneRooms(s, me)) state.phoneSeen[r.key] = Math.max(state.phoneSeen[r.key] || 0, ...r.msgs.map((m) => m.ts || 0));
  phoneShown = '';
  renderPhone();
}
function scrollPhone() {
  const log = $('phone-log');
  log.scrollTop = log.scrollHeight;
}
$('phone-back').addEventListener('click', () => { state.phoneRoom = null; phoneShown = ''; renderPhone(); });
function renderSignal() {
  const s = state.gameState;
  const me = myRole();
  const partner = s ? s.players[other(me)] : null;
  if (!s) $('phone-who').textContent = partner ? partner.char.name : (charById(state.partnerPick)?.name || '동료');
  const ok = !s || signalOf(s, state.chapter, me);
  $('phone-signal').textContent = ok ? '▂▄▆ 신호' : '신호 없음';
  $('phone-signal').classList.toggle('off', !ok);
}

// 보낸 메시지 고치기: 입력칸에 그 메시지를 불러온다. 쓰던 말은 따로 두었다가 끝나면 돌려놓는다
function startChatEdit(m) {
  const input = $('phone-input');
  state.phoneEdit = { ...m.edit, room: state.phoneRoom, draft: state.phoneEdit ? state.phoneEdit.draft : input.value };
  input.value = m.text;
  $('phone-edit').hidden = false;
  $('phone-send').textContent = '고치기';
  input.focus();
  input.setSelectionRange(input.value.length, input.value.length);
}
function endChatEdit() {
  if (!state.phoneEdit) return;
  $('phone-input').value = state.phoneEdit.draft;
  state.phoneEdit = null;
  $('phone-edit').hidden = true;
  $('phone-send').textContent = '전송';
}
// 대기실에서 주고받은 메시지를 고친다 (게임 중에는 방장이 기록을 고친다)
function editLobbyLine(from, ts, text) {
  const m = phoneMsgs.find((x) => !x.sys && x.from === from && x.ts === ts);
  if (!m || !text) return;
  m.text = text;
  m.ed = (m.ed || 0) + 1;
  if (!state.gameState) $('phone-log').replaceChildren(...phoneMsgs.map(phoneEl));
}
$('phone-edit-off').addEventListener('click', endChatEdit);
$('phone-input').addEventListener('keydown', (e) => { if (e.key === 'Escape' && state.phoneEdit) { e.preventDefault(); endChatEdit(); } });

$('phone-form').addEventListener('submit', (e) => {
  e.preventDefault();
  const input = $('phone-input');
  const text = input.value.trim().slice(0, 300);
  if (!text || !state.link?.isOpen) return;
  const ed = state.phoneEdit;
  if (ed) {
    endChatEdit();
    if (ed.id) return gameAct({ type: 'chat-edit', id: ed.id, text });
    if (state.gameState) return; // 고치는 사이에 게임이 시작됐다: 대기실 메시지는 이미 게임 기록으로 옮겨졌다
    state.link.send({ t: 'chat-edit', ts: ed.ts, text });
    return editLobbyLine(state.link.role, ed.ts, text);
  }
  input.value = '';
  const ts = Date.now();
  // 게임 중이면 방장이 기록하고 신호를 확인한다 (저장·이어하기 때도 남는다)
  if (state.gameState) return gameAct({ type: 'chat', text, ts, room: state.phoneRoom?.startsWith('grp:') ? state.phoneRoom.slice(4) : null });
  state.link.send({ t: 'chat', text, ts });
  phoneLine({ me: true, text, ts, from: state.link.role });
});

// ---------- 게임 ----------

async function startGame(test = null, part2 = undefined) {
  const chapter = await getCampaign();
  state.chapter = chapter;
  const chars = { host: charById(state.myPick), guest: charById(state.partnerPick) };
  state.sender.reset();
  state.game = new GameHost(chapter, chars, state.dice, publishState);
  state.game.npcAI = hostAI;
  state.game.aiAvail = () => aiReady() || Boolean(state.partnerAI);
  state.game.onRewrite = (r, i) => state.sender.rewrite(r, i);
  state.game.seedChat(phoneMsgs.filter((m) => !m.sys && m.from).map((m) => ({ from: m.from, text: m.text, ts: m.ts, ed: m.ed })));
  state.introShown = Boolean(test);
  if (test) return state.game.startTest(test.boss, test.all).catch((err) => phoneLine({ sys: true, text: err.message }));
  if (part2 !== undefined) { state.introShown = true; return state.game.startPart2(part2).catch((err) => phoneLine({ sys: true, text: err.message })); }
  state.game.start().catch((err) => phoneLine({ sys: true, text: err.message }));
}

// ---------- 시험 전투 ----------
// 혼자: 두 캐릭터를 번갈아 조작한다. 둘이: 방에서 방장이 시작한다. 시험 전투는 저장하지 않는다.
const localDice = { roll: async (id, sides) => 1 + Math.floor(Math.random() * sides), handle() {} };

async function testBossOptions(sel) {
  const ch = await getCampaign();
  const keep = sel.value;
  sel.replaceChildren();
  for (const [k, b] of Object.entries(ch.bosses || {})) {
    if (b.pvp || k === 'spar') continue;
    const o = document.createElement('option');
    o.value = k;
    o.textContent = b.name;
    sel.append(o);
  }
  if (keep && [...sel.options].some((x) => x.value === keep)) sel.value = keep;
}

async function startSolo(boss, all) {
  if (!state.chars) state.chars = await loadJson('data/characters.json');
  state.solo = true;
  state.soloAs = state.soloAs || 'host';
  state.link = { role: 'host', isOpen: true, send() {}, close() {}, on() {} };
  state.dice = localDice;
  state.myPick = state.myPick && charById(state.myPick) ? state.myPick : 'taeha';
  state.partnerPick = state.chars.list.find((c) => c.id !== state.myPick)?.id;
  state.game = null;
  state.gameState = null;
  state.lastSig = null;
  await startGame({ boss, all });
}

// 혼자 이야기: 두 사람 화면 전환 바 + 가림막 (상대 전용 비밀·따로 장면·위조 예고를 바로 보지 않게)
function renderSoloBar(s) {
  let bar = $('test-bar');
  if (!bar) {
    bar = document.createElement('div');
    bar.id = 'test-bar';
    bar.className = 'test-bar';
    $('main').prepend(bar);
  }
  bar.hidden = false;
  if (bar.dataset.built !== 'story') {
    bar.dataset.built = 'story';
    bar.replaceChildren();
    const title = document.createElement('b');
    title.textContent = '혼자 이야기';
    const who = document.createElement('span');
    who.className = 'test-who';
    who.id = 'test-who';
    bar.append(title, who, btn('나가기', () => location.reload()));
  }
  const who = $('test-who');
  who.replaceChildren();
  for (const r of ['host', 'guest']) {
    const p = s.players[r];
    const b = btn(`${p.char.name} 화면 보기${p.dead ? ' (사망)' : ''}`, () => { if (r !== state.soloAs) { state.cover = r; renderGameScreen(true); } }, false, state.soloAs === r ? 'primary' : '');
    who.append(b);
  }
}
function renderCover(s) {
  let box = $('solo-cover');
  if (!state.cover) { if (box) box.hidden = true; return; }
  if (!box) {
    box = document.createElement('div');
    box.id = 'solo-cover';
    box.className = 'solo-cover';
    document.body.append(box);
  }
  const to = s.players[state.cover];
  const from = s.players[other(state.cover)];
  box.replaceChildren();
  const inner = document.createElement('div');
  inner.className = 'sc-inner';
  const h = document.createElement('h2');
  h.textContent = `${to.char.name} 화면으로 넘어갑니다`;
  const p1 = document.createElement('p');
  p1.textContent = `${from.char.name} 플레이어는 화면에서 눈을 떼 주세요. ${to.char.name} 전용 비밀·따로 장면·예고가 보입니다.`;
  inner.append(h, p1, btn(`${to.char.name} 화면 열기`, () => { state.soloAs = state.cover; state.cover = null; state.lastSig = null; renderGameScreen(true); }, false, 'primary'));
  box.append(inner);
  box.hidden = false;
}

function renderTestBar(s) {
  let bar = $('test-bar');
  if (state.soloStory && !s.test) { renderSoloBar(s); return; }
  if (!s.test) { if (bar) bar.hidden = true; return; }
  if (!bar) {
    bar = document.createElement('div');
    bar.id = 'test-bar';
    bar.className = 'test-bar';
    $('main').prepend(bar);
  }
  bar.hidden = false;
  if (bar.dataset.built !== String(Boolean(state.solo))) {
    bar.dataset.built = String(Boolean(state.solo));
    bar.replaceChildren();
    const title = document.createElement('b');
    title.textContent = '시험 전투';
    const sel = document.createElement('select');
    sel.id = 'test-boss';
    testBossOptions(sel).then(() => { sel.value = state.gameState?.test?.boss || sel.value; });
    const allBox = document.createElement('label');
    allBox.innerHTML = '<input type="checkbox" id="test-all"> 단서·물건 다 가진 상태';
    const again = btn('다시 시작', () => {
      const boss = $('test-boss').value;
      const all = $('test-all').checked;
      if (state.solo) startSolo(boss, all);
      else if (state.link?.role === 'host') { state.game = null; startGame({ boss, all }); }
    }, !state.solo && state.link?.role !== 'host');
    const out = btn('나가기', () => location.reload());
    bar.append(title, sel, allBox, again);
    if (state.solo) {
      const who = document.createElement('span');
      who.className = 'test-who';
      who.id = 'test-who';
      bar.append(who);
    }
    bar.append(out);
  }
  $('test-all').checked = Boolean(s.test.all);
  if (state.solo) {
    const who = $('test-who');
    who.replaceChildren(document.createTextNode('조작: '));
    for (const r of ['host', 'guest']) {
      const p = s.players[r];
      const decl = s.battle?.decl?.[r];
      const b = btn(`${p.char.name}${s.battle?.step === 'declare' ? (decl ? ' ✓' : ' …') : ''}`, () => { state.soloAs = r; state.lastSig = null; renderGameScreen(true); }, false, state.soloAs === r ? 'primary' : '');
      who.append(b);
    }
  }
}

$('btn-solo-test')?.addEventListener('click', () => startSolo($('solo-boss').value, $('solo-all').checked));

// ---------- 혼자 이야기 · Part 2 ----------
async function startSoloStory(part2) {
  if (!state.chars) state.chars = await loadJson('data/characters.json');
  state.solo = true;
  state.soloStory = true;
  state.soloAs = 'host';
  state.cover = null;
  state.link = { role: 'host', isOpen: true, send() {}, close() {}, on() {} };
  state.dice = localDice;
  state.myPick = 'taeha';
  state.partnerPick = 'hanryeong';
  state.game = null;
  state.gameState = null;
  state.lastSig = null;
  await startGame(null, part2);
}
// Part 1 세이브 파일 읽기 (내보낸 JSON)
function readPart1File(input, then) {
  const f = input.files?.[0];
  input.value = '';
  if (!f) return;
  f.text().then(async (t) => {
    let j = null;
    try { j = JSON.parse(t); } catch { /* 아래에서 알림 */ }
    if (!j?.s?.players) { lobbyError('Part 1·2 세이브 파일이 아니에요.'); return; }
    if (j.part && !j.s.partDone) j.s.partDone = j.part;
    // 예전에 받은 파일에도 지금의 스킬 설명·필살기·추가 능력치·전투 체력을 입힌다
    if (!state.chars) state.chars = await loadJson('data/characters.json');
    for (const r of ['host', 'guest']) {
      const p = j.s.players[r];
      const fresh = state.chars.list.find((c) => c.id === p?.charId);
      if (!fresh || !p.char) continue;
      for (const k of ['stats', 'int', 'kit', 'ult', 'extra', 'combat', 'passiveText', 'passive', 'grow']) if (fresh[k] !== undefined) p.char[k] = structuredClone(fresh[k]);
      applyGrown(p.char, p.grown); // 이야기에서 자란 만큼 다시 입힌다
    }
    then(j.s);
  });
}
$('btn-solo-story')?.addEventListener('click', () => startSoloStory(undefined));
$('btn-solo-p2')?.addEventListener('click', () => startSoloStory(null));
$('solo-p2-file')?.addEventListener('change', (e) => readPart1File(e.target, (s) => startSoloStory(s)));
$('btn-p2-preset')?.addEventListener('click', () => {
  if (state.link?.role !== 'host' || !state.myPick || !state.partnerPick || state.game) return;
  startGame(null, null);
});
$('p2-file')?.addEventListener('change', (e) => readPart1File(e.target, (s) => {
  if (state.link?.role !== 'host' || !state.myPick || !state.partnerPick || state.game) return;
  startGame(null, s);
}));

// Part 1 마감 장면: 상태를 파일로 받는다
export function exportPart1() {
  const data = state.game ? state.game.part1Export() : { kind: 'tower-hunter-part1', at: Date.now(), s: state.gameState };
  const blob = new Blob([JSON.stringify(data)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  const d = new Date();
  a.download = `탑을등반하는헌터_Part${data.part || data.s?.partDone || 1}_${d.getMonth() + 1}${String(d.getDate()).padStart(2, '0')}_${String(d.getHours()).padStart(2, '0')}${String(d.getMinutes()).padStart(2, '0')}.json`;
  document.body.append(a);
  a.click();
  setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
}
window.__exportPart1 = exportPart1;
$('btn-room-test')?.addEventListener('click', () => {
  if (state.link?.role !== 'host' || !state.myPick || !state.partnerPick || state.game) return;
  startGame({ boss: $('room-boss').value, all: $('room-all').checked });
});
for (const id of ['solo-boss', 'room-boss']) { const sel = $(id); if (sel) testBossOptions(sel).catch(() => {}); }

function publishState(s) {
  state.gameState = s;
  if (state.link?.isOpen) state.link.send(state.sender.pack(s));
  renderGameScreen();
}

function gameAct(a) {
  if (a.type === 'reload') return location.reload();
  if (state.solo) return state.game?.act(state.soloAs, a);
  if (state.link?.role === 'host') state.game?.act('host', a);
  else state.link?.send({ t: 'act', a });
}

async function renderGameScreen(force = false) {
  const s = state.gameState;
  if (!s) return;
  if (!state.chapter) {
    state.chapter = await getCampaign();
  }
  if (s.test && !state.chapter.nodes['test-battle']) addTestNodes(state.chapter, s.test.boss);
  show('game');
  if (state.solo) {
    // 혼자: 아직 확정하지 않은 사람, 전투 종료를 누르지 않은 사람으로 넘어간다 (이야기 모드는 가림막을 거쳐서)
    const b = s.battle;
    const alive = ['host', 'guest'].filter((r) => !s.players[r].dead);
    let want = state.soloAs;
    if (b?.step === 'cut' && b.cut?.by) want = b.cut.by;
    else if (s.phase === 'battle-over' && b?.closed?.[state.soloAs]) want = ['host', 'guest'].find((r) => !b.closed[r] && !s.players[r].dead) || want;
    else if (b?.step === 'declare' && b.decl?.[state.soloAs]) want = alive.find((r) => !b.decl[r] && !b.units?.find((u) => u.id === r)?.stun && !b.units?.find((u) => u.id === r)?.down) || want;
    if (!alive.includes(want) && alive[0]) want = alive[0];
    if (want !== state.soloAs) {
      if (state.soloStory && alive.includes(state.soloAs)) { if (!state.cover) state.cover = want; } else state.soloAs = want;
    }
  }
  const me = myRole();
  renderTestBar(s);
  renderCover(s);
  autosave(s);
  if (!state.introShown) {
    state.introShown = true;
    const p0 = s.players[me];
    if (p0.records.length === 0 && p0.at === state.chapter.start?.[p0.charId] && p0.journal.length < 20) showIntro();
  }
  // 알림: 두 사람 모두에게 가는 것(s.toast)과 나에게만 오는 것(s.toastFor[나])을 따로 본다
  state.seenToast = state.seenToast || {};
  for (const t of [s.toast, s.toastFor?.[me]]) {
    if (!t || state.seenToast[t.id] || (t.to && t.to !== me)) continue;
    state.seenToast[t.id] = true;
    if (t.id !== state.lastToast) { state.lastToast = t.id; showToast(t.text); }
  }
  // 일상 메뉴에 있다가 이야기가 이어지거나 긴급 호출이 오면 스토리 메뉴로 옮긴다
  const pme = s.players[me];
  const st = `${pme?.stage}${pme?.hub?.forced ? ':forced' : ''}`;
  const prevSt = state.prevSt;
  state.prevSt = st;
  if (state.tab === 'daily' && prevSt && prevSt !== st && (pme.stage !== 'hub' || pme.hub?.forced)) { setTab('story'); return; }
  applyLooks(s.flags);
  renderHud(s, me, state.chapter);
  renderSignal();
  renderPhone();
  // 메시지만 바뀌었으면 본문은 다시 그리지 않는다 (읽던 자리와 펼친 기록을 지킨다)
  const sig = `${state.tab}|${me}|${JSON.stringify(s, (k, v) => (k === 'chat' || k === 'toast' || k === 'toastFor' || k === 'chatN' || k === 'chatRead' ? undefined : v))}`;
  if (sig !== state.lastSig || force) {
    state.lastSig = sig;
    const at = s.players[me]?.at;
    const y = window.scrollY;
    const restore = keepScroll(document);
    if (state.tab === 'story') renderGame(document.body, s, me, state.chapter, gameAct);
    else if (state.tab === 'set') renderSettings();
    else renderMenus(state.tab, s, me, state.chapter, gameAct);
    restore();
    if (state.lastAt === at) window.scrollTo(0, y);
    state.lastAt = at;
  }
  if (state.tab !== 'story') renderVoice(s, me, state.chapter); // 다른 메뉴를 보고 있어도 잡담은 바로 보이게
  paintTyping();
  scrollToMine();
  bgm.play(moodFor(s, me, state.chapter));
}

// ---------- 메시지 처리 ----------

// 상대에게 '치는 중' 알리기 (대사·잡담만)
bindTyping((m) => { if (!state.solo) state.link?.send({ t: 'typing', m }); }, (t) => showToast(t));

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
      announceAI();
      break;
    case 'ai-on':
      state.partnerAI = Boolean(msg.v);
      break;
    case 'ai-req':
      // 방장이 부탁한 NPC 대답을 내 키로 만들어 돌려준다
      if (state.link?.role === 'guest' && msg.args) {
        (aiReady() ? npcReply(msg.args) : Promise.resolve({ fail: 'nokey' })).catch((e) => ({ fail: e.message })).then((out) => state.link?.send({ t: 'ai-res', id: msg.id, out }));
      }
      break;
    case 'ai-res':
      if (state.link?.role === 'host') { const f = aiWait.get(msg.id); if (f) { aiWait.delete(msg.id); f(msg.out || null); } }
      break;
    case 'typing':
      if (state.gameState) partnerTyping(msg.m, state.gameState.players[other(state.link.role)]?.char.name || '');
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
      if (msg.sys) phoneLine({ sys: true, text: String(msg.text || '').slice(0, 300) });
      else phoneLine({ text: String(msg.text || '').slice(0, 300), ts: msg.ts, from: other(state.link.role) });
      break;
    case 'chat-edit':
      editLobbyLine(other(state.link.role), msg.ts, String(msg.text || '').trim().slice(0, 300));
      break;
    case 'state': {
      if (state.link?.role !== 'guest') return;
      const s = state.receiver.unpack(msg);
      if (!s) { state.link.send({ t: 'resync' }); break; }
      state.gameState = s;
      renderGameScreen();
      if (state.markReadNext && Date.now() < state.markReadNext) markPhoneRead();
      break;
    }
    case 'resync':
      if (state.link?.role === 'host' && state.gameState) { state.sender.reset(); publishState(state.gameState); }
      break;
    case 'act':
      if (state.link?.role === 'host') state.game?.act('guest', msg.a);
      break;
    case 'load':
      if (state.link?.role === 'host' && msg.save?.s) loadGame(msg.save, 'guest');
      break;
    case 'loaded':
      state.introShown = true;
      // 불러온 저장 속 채팅은 이미 읽은 것 (새 상태가 아직 안 왔으면 받는 대로 읽음 처리)
      markPhoneRead();
      state.markReadNext = Date.now() + 3000;
      break;
    case 'full':
      lobbyError('이미 두 명이 들어간 방이에요.');
      break;
    default:
  }
}

// 창으로 돌아오면 열린 대화방을 읽은 것으로 한다
document.addEventListener('visibilitychange', () => { if (!document.hidden) { phoneShown = ''; renderPhone(); } });
