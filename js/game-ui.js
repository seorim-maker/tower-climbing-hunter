// 게임 화면 그리기. 상태는 방장이 보낸 것을 그대로 받아 그린다.
import { STATS, POSITIONS } from './rules.js';
import { skillOf } from './skills.js';
import { other, visibleChoices, privateViews, checkLabel, fillText, SHOP, LAST_FLOOR, ctxFor, partFor } from './game.js';
import { COLS, SIZE, cellName, playerCombat } from './battle.js';

const el = (tag, props = {}, ...children) => {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) {
    if (k === 'class') n.className = v;
    else if (k === 'on') for (const [ev, fn] of Object.entries(v)) n.addEventListener(ev, fn);
    else if (k === 'style') n.style.cssText = v;
    else if (v !== undefined && v !== null && v !== false) n.setAttribute(k, v === true ? '' : v);
  }
  for (const c of children.flat()) if (c !== null && c !== undefined && c !== false) n.append(c);
  return n;
};

const OUTCOME_WORD = { crit: '대성공!', success: '성공', fail: '실패', critFail: '대실패' };
const stripTag = (label) => label.replace(/^\[[^\]]+\]\s*/, '');
const PAGE_BREAK = '---';

// 화면 쪽에서만 쓰는 상태 (페이지 넘김, 전투 조작 모드)
const ui = { pageKey: null, page: 0, mode: null, rerender: null };

// 지금 상황에 어울리는 브금
export function moodFor(s, floor) {
  if (!floor) return 'calm';
  switch (s.phase) {
    case 'battle-intro':
    case 'battle':
    case 'battle-enemy':
      return floor.boss.bgm || 'boss';
    case 'clear':
      return 'victory';
    case 'camp':
      return 'calm';
    case 'end':
      return 'story';
    case 'over':
      return 'tension';
    case 'scene':
    case 'choose':
    case 'rolling':
    case 'result': {
      const sc = floor.scenes.find((x) => x.id === s.order[s.idx]?.id);
      return sc?.bgm || floor.bgm || 'explore';
    }
    default:
      return floor.bgm || 'explore';
  }
}

function bar(cur, max, cls) {
  const pct = max > 0 ? Math.max(0, Math.round((cur / max) * 100)) : 0;
  return el('div', { class: `bar ${cls}` }, el('span', { style: `width:${pct}%` }));
}

function partyMini(p, label) {
  return el('div', { class: `party-mini${p.hp <= 0 ? ' down' : ''}` },
    el('div', { class: 'pm-name' }, `${p.char.grade}급 ${p.char.name}`, el('small', {}, `${label} · ${POSITIONS[p.char.position].name}`)),
    bar(p.hp, p.maxHp, 'hp'),
    el('div', { class: 'bar-label' }, el('span', {}, 'HP'), el('span', {}, p.dead || p.hp <= 0 ? '사망' : `${p.hp} / ${p.maxHp}`)),
    bar(p.mp, p.maxMp, 'mp'),
    el('div', { class: 'bar-label' }, el('span', {}, 'MP'), el('span', {}, `${p.mp} / ${p.maxMp}`)),
    el('div', { class: 'bar-label' }, el('span', {}, `「${p.char.skillName}」`), el('span', {}, `${p.uniqueLeft}회 · 강행 ${p.forceLeft ?? 0}회`)),
    p.titles.length ? el('div', { class: 'titles' }, p.titles.map((t) => el('span', { class: 'tag' }, t))) : null,
  );
}

// 대사 한 줄: 문자열이면 서술, {who, text}면 대사
function line(item, s, me) {
  if (typeof item === 'string') return el('p', {}, fillText(item, s, me));
  const sys = item.who === '탑의 목소리';
  return el('p', { class: sys ? 'sys-line' : 'dialogue' }, el('b', { class: 'who' }, item.who), el('span', {}, fillText(item.text, s, me)));
}

// 본문 + 나에게 해당하는 묘사(라벨 없이 자연스럽게 섞음)를 페이지로 나눈다.
// 묘사 항목에 page가 있으면 그 페이지 끝에 붙고, 없으면 마지막 페이지에 붙는다.
function pagesOf(body, views, after, c, ctx) {
  const pages = [[]];
  for (const item of body || []) {
    if (item === PAGE_BREAK) pages.push([]);
    else pages.at(-1).push(item);
  }
  for (const v of views || []) {
    if (v.if && !privateViews({ views: [v] }, c, ctx).length) continue;
    const i = Math.min(v.page ?? pages.length - 1, pages.length - 1);
    pages[i].push(v.text);
  }
  for (const item of after || []) {
    if (item === PAGE_BREAK) pages.push([]);
    else pages.at(-1).push(item);
  }
  return pages.filter((pg) => pg.length);
}

// 여러 페이지짜리 이야기. 마지막 페이지에서만 bottom(선택지/다음 버튼)을 보여 준다.
function storyBlock(key, pages, s, me, bottom) {
  if (ui.pageKey !== key) {
    ui.pageKey = key;
    ui.page = 0;
  }
  const page = Math.min(ui.page, Math.max(0, pages.length - 1));
  const last = page >= pages.length - 1;
  return [
    el('div', { class: 'story' }, (pages[page] || []).map((x) => line(x, s, me))),
    last ? bottom : el('div', { class: 'pick-actions' },
      el('button', { class: 'primary', on: { click: () => { ui.page += 1; ui.rerender?.(); } } }, '계속'),
      el('span', { class: 'pick-status' }, `${page + 1} / ${pages.length}`)),
  ];
}

function fxText(fx) {
  const parts = [];
  if (fx.hp) parts.push(`HP ${fx.hp > 0 ? '+' : ''}${fx.hp}`);
  if (fx.mp) parts.push(`MP ${fx.mp > 0 ? '+' : ''}${fx.mp}`);
  if (fx.stones) parts.push(`마석 ${fx.stones > 0 ? '+' : ''}${fx.stones}`);
  if (!parts.length) return null;
  return el('span', { class: 'fx' }, ` (${fx.party ? '파티 ' : ''}${parts.join(', ')})`);
}

// s: 상태, me: 'host'|'guest', floor: 층 데이터, act: 행동 보내기 함수
export function renderGame(root, s, me, floor, act) {
  ui.rerender = () => renderGame(root, s, me, floor, act);
  const myP = s.players[me];
  const theirP = s.players[other(me)];
  const ctx = ctxFor(s, me);

  root.querySelector('#game-party').replaceChildren(
    partyMini(myP, '나'),
    partyMini(theirP, '동료'),
    el('div', { class: 'stones' }, `마석 ${s.stones}개 · 회복약 ${s.potions}개`),
  );
  root.querySelector('#game-log').replaceChildren(...s.log.filter((x) => typeof x === 'string' || x.to === me).reverse().map((x) => el('p', {}, x.t ?? x)));
  root.querySelector('#game-floor').replaceChildren(
    el('span', { class: 'floor' }, floor ? `${s.floor}층 · ${floor.world}` : `${s.floor}층`),
    el('span', { class: 'progress' }, floor ? `의뢰: ${floor.mission}` : ''),
  );

  const card = root.querySelector('#game-scene');
  // null/false는 빼고 붙인다 (그대로 넘기면 'null' 글자가 찍힌다)
  const put = (...nodes) => card.replaceChildren(...nodes.filter((n) => n !== null && n !== undefined && n !== false));
  root.classList.toggle('wide', s.phase === 'battle' || s.phase === 'battle-enemy');
  const nextButton = (label = '다음으로') => {
    const waiting = s.next[me];
    const partnerWaiting = s.next[other(me)];
    return el('div', { class: 'pick-actions' },
      el('button', { class: 'primary', disabled: waiting, on: { click: () => act({ type: 'next' }) } }, waiting ? '동료 기다리는 중…' : label),
      el('span', { class: 'pick-status' }, partnerWaiting && !waiting ? '동료는 넘어갈 준비가 됐어요.' : ''),
    );
  };

  if (!floor || s.phase === 'starting') {
    put(el('p', { class: 'sys-line' }, el('b', { class: 'who' }, '탑의 목소리'), el('span', {}, '다음 층의 문이 열린다…')));
    return;
  }

  const phase = s.phase;
  const animKey = `${s.floor}:${s.idx}:${phase.replace(/^(choose|rolling|result)$/, 'scene-choice').replace(/^battle.*/, 'battle')}`;
  card.classList.toggle('no-anim', card.dataset.animKey === animKey && card.dataset.page === String(ui.page));
  card.dataset.animKey = animKey;
  card.dataset.page = String(ui.pageKey === animKey ? ui.page : 0);
  const scene = floor.scenes.find((sc) => sc.id === s.order[s.idx]?.id);
  const boss = floor.boss;
  const deadNote = myP.dead ? el('p', { class: 'dead-note' }, '당신은 이미 숨을 거뒀다. 남은 동료의 이야기를 지켜본다.') : null;

  // ---------- 이야기 장면 ----------
  if (phase === 'scene') {
    const pages = pagesOf(scene.lines, scene.views, scene.after, myP.char, ctx);
    put(el('h2', {}, scene.title), deadNote, ...storyBlock(animKey, pages, s, me, nextButton()));
    return;
  }

  // ---------- 선택 장면 ----------
  if (['choose', 'rolling', 'result'].includes(phase)) {
    const part = partFor(scene, s, me);
    const split = scene.mode === 'split';
    const together = scene.mode !== 'each' && !split;
    const mine = s.picks[me];
    const theirs = s.picks[other(me)];
    const myChoices = visibleChoices(part, myP.char, ctx);
    const pages = pagesOf(part.text, part.views, null, myP.char, ctx);
    const parts = [el('h2', {}, part.title || scene.title), deadNote];

    const bottom = [];
    bottom.push(el('p', { class: 'mode-note' }, split
      ? '흩어진 상태: 동료는 지금 다른 곳에 있다. 서로의 상황은 채팅으로만 알 수 있다.'
      : together
        ? '함께 행동: 같은 선택이면 능력치가 높은 쪽이 맡고, 판정이 있으면 동료가 +2를 보탠다. 의견이 갈리면 강행(층마다 2회, 판정 -2).'
        : '각자 행동: 각자 고르고 각자 결과를 받는다.'));

    if (phase === 'choose') {
      if (myP.hp <= 0) {
        bottom.push(el('p', { class: 'dead-note' }, '움직일 몸이 없다.'));
      } else {
        const list = el('div', { class: 'choices' });
        for (const ch of myChoices) {
          const tags = [];
          if (together && theirs?.choice === ch.id) tags.push(el('span', { class: 'tag' }, '동료도 이것을 골랐어요'));
          list.append(el('button', {
            class: `choice${mine?.choice === ch.id ? ' mine' : ''}`,
            on: { click: () => act({ type: 'pick', choice: ch.id }) },
          }, el('div', {}, fillText(ch.label, s, me), tags.length ? el('div', { class: 'tags' }, tags) : null), el('span', { class: 'check' }, checkLabel(ch))));
        }
        bottom.push(list);
        const status = [];
        if (together) {
          const theirLabel = theirs ? scene.choices.find((c) => c.id === theirs.choice)?.label : null;
          if (theirs && !myChoices.some((c) => c.id === theirs.choice)) {
            status.push('동료는 당신이 떠올리지 못한 방법을 골랐다.');
            if (mine?.choice !== theirs.choice) {
              list.append(el('button', { class: 'choice', on: { click: () => act({ type: 'pick', choice: theirs.choice }) } },
                el('div', {}, `동료의 방법을 따른다: ${fillText(theirLabel, s, other(me))}`), el('span', { class: 'check' }, '동료에게 맡김')));
            }
          }
          else if (theirLabel) status.push(`동료의 선택: ${fillText(theirLabel, s, other(me))}`);
          else if (theirP.hp > 0) status.push('동료가 고르는 중…');
        } else if (theirP.hp > 0 && theirs) status.push('동료도 무언가를 정한 것 같다.');
        if (s.notice) status.push(s.notice);
        const actions = el('div', { class: 'pick-actions' });
        if (together && mine && theirs && mine.choice !== theirs.choice) {
          actions.append(el('button', {
            class: 'primary', disabled: myP.forceLeft <= 0,
            on: { click: () => act({ type: 'pick', choice: mine.choice, force: true }) },
          }, myP.forceLeft > 0 ? `내 선택으로 강행하기 (판정 -2, 남은 ${myP.forceLeft}회)` : '이번 층 강행 횟수를 다 썼다'));
        }
        actions.append(el('span', { class: 'pick-status' }, status.join(' ')));
        bottom.push(actions);
      }
    } else {
      const box = el('div', { class: 'roll-box' });
      for (const r of s.result.rolls) {
        const p = s.players[r.role];
        const mineRoll = r.role === me;
        if (split && !mineRoll) {
          box.append(el('p', { class: 'mode-note' }, '동료가 어떻게 됐는지는 알 수 없다.'));
          continue;
        }
        if (r.pending) {
          box.append(el('div', { class: 'roll' }, el('div', { class: 'die rolling' }, '?'),
            el('div', {}, el('div', { class: 'verdict' }, `${p.char.name} 판정 중…`), el('div', { class: 'calc' }, '두 사람의 비밀값을 합쳐 굴리는 중'))));
          continue;
        }
        const who = mineRoll ? '나' : '동료';
        if (r.stat) {
          const calc = [`d20 ${r.die}`, `${STATS[r.stat].name} +${r.statVal}`, r.grade ? `등급 +${r.grade}` : null, r.help ? '동료 도움 +2' : null, r.force ? '강행 -2' : null]
            .filter(Boolean).join(' · ') + ` = ${r.total} (난이도 ${r.dc})`;
          box.append(el('div', { class: 'roll' },
            el('div', { class: `die${r.die === 20 || r.die === 1 ? ' crit' : ''}` }, String(r.die)),
            el('div', {}, el('div', { class: 'verdict' }, `${p.char.name}(${who}) · ${fillText(stripTag(r.label), s, r.role)} → ${OUTCOME_WORD[r.outcome]}`), el('div', { class: 'calc' }, calc))));
        }
        const resText = Array.isArray(r.effect.lines) ? r.effect.lines : [r.effect.text];
        box.append(el('div', { class: 'result-text story' }, resText.map((tx, i) => {
          const n = line(tx, s, me);
          if (i === resText.length - 1) { const fx = fxText(r.effect); if (fx) n.append(fx); }
          return n;
        })));
      }
      bottom.push(box);
      if (phase === 'result') bottom.push(nextButton());
    }
    parts.push(...storyBlock(animKey, pages, s, me, el('div', {}, bottom)));
    put(...parts);
    return;
  }

  // ---------- 보스 등장 ----------
  if (phase === 'battle-intro') {
    const pages = pagesOf(boss.intro, boss.introViews, null, myP.char, ctx);
    put(el('h2', {}, boss.name), ...storyBlock(animKey, pages, s, me, nextButton('전투 시작')));
    return;
  }

  // ---------- 전투 ----------
  if ((phase === 'battle' || phase === 'battle-enemy') && s.battle) {
    put(...battleView(s, me, act));
    return;
  }

  // ---------- 층 클리어 ----------
  if (phase === 'clear') {
    const pages = pagesOf(boss.victory, boss.victoryViews, null, myP.char, ctx);
    const bottom = el('div', {},
      el('div', { class: 'reward' }, el('h3', {}, '토벌 보상'), el('ul', {}, el('li', {}, `마석 +${s.clearInfo?.stones ?? 0}`))),
      nextButton(s.floor >= LAST_FLOOR ? '에필로그로' : '야영지로'));
    put(el('h2', {}, `${s.floor}층 토벌 완료`), ...storyBlock(animKey, pages, s, me, bottom));
    return;
  }

  // ---------- 야영지 ----------
  if (phase === 'camp') {
    const shop = el('div', { class: 'choices' });
    for (const [id, it] of Object.entries(SHOP)) {
      shop.append(el('button', { class: 'choice', disabled: s.stones < it.price || myP.dead, on: { click: () => act({ type: 'buy', item: id }) } },
        el('div', {}, it.name), el('span', { class: 'check' }, `${it.price}마석 · ${it.desc}`)));
    }
    const pages = pagesOf(floor.camp || ['계단참에 관리국이 세워 둔 작은 야영지가 있다. 형광등 하나, 낡은 침낭 두 개, 그리고 자판기.'], floor.campViews, null, myP.char, ctx);
    put(
      el('h2', {}, '야영지'),
      ...storyBlock(animKey, pages, s, me, el('div', {},
        el('p', { class: 'mode-note' }, `살아 있는 사람의 HP와 MP가 모두 회복됐다. 파티 마석 ${s.stones}개.`),
        shop,
        s.camp?.bought.length ? el('p', { class: 'pick-status' }, `구입: ${s.camp.bought.join(', ')}`) : null,
        nextButton(`${s.floor + 1}층으로`))),
    );
    return;
  }

  // ---------- 엔딩 ----------
  if (phase === 'end') {
    const pages = pagesOf(boss.ending, boss.endingViews, null, myP.char, ctx);
    put(el('h2', {}, '에필로그'), ...storyBlock(animKey, pages, s, me, el('div', { class: 'reward' }, el('h3', {}, '칭호'),
      el('ul', {}, Object.values(s.players).map((p) => el('li', {}, `${p.char.grade}급 ${p.char.name}${p.dead ? ' (사망)' : ''}: ${p.titles.join(', ') || '없음'}`))))));
    return;
  }

  // ---------- 전멸 ----------
  if (phase === 'over') {
    put(
      el('h2', {}, 'GAME OVER'),
      el('div', { class: 'story' },
        line('탑은 아무 일도 없었다는 듯 조용하다. 관리국 기록에는 두 줄이 추가될 것이다. 이름, 등급, 그리고 "탑 내부에서 사망".', s, me),
        line({ who: '탑의 목소리', text: '이야기가 끝났다. 기록하겠다.' }, s, me)),
      el('div', { class: 'pick-actions' }, el('button', { class: 'primary', on: { click: () => act({ type: 'local-reset' }) } }, '새 캐릭터로 처음부터')),
    );
  }
}

// ---------- 전투 화면 ----------

const STATUS_WORD = {
  guard: '방어', evade: '예측', mark: '표적', root: '묶임', seal: '봉쇄', taunt: '도발', aura: '갑주',
  empower: '강화', haste: '가속', shield: '보호막', charged: '힘 모음',
};

function battleView(s, me, act) {
  const b = s.battle;
  const t = b.turn;
  const myTurn = s.phase === 'battle' && t?.unitId === me;
  const actor = b.units.find((u) => u.id === t?.unitId);
  const meU = b.units.find((u) => u.id === me);
  const p = s.players[me];
  if (!myTurn) ui.mode = null;

  const choose = (name) => {
    if (!myTurn || !ui.mode) return;
    const m = ui.mode;
    ui.mode = null;
    act(m === 'move' ? { type: 'b-move', cell: name } : { type: 'b-act', kind: m, cell: name });
  };

  const intentCells = new Set(b.intent?.cells || []);
  const grid = el('div', { class: `grid${myTurn && ui.mode ? ' picking' : ''}` });
  grid.append(el('div', { class: 'gh' }));
  for (let x = 0; x < SIZE; x++) grid.append(el('div', { class: 'gh' }, COLS[x]));
  for (let y = 0; y < SIZE; y++) {
    grid.append(el('div', { class: 'gh' }, String(y + 1)));
    for (let x = 0; x < SIZE; x++) {
      const name = cellName(x, y);
      const here = b.units.filter((u) => !u.dead && u.x === x && u.y === y);
      const cls = ['cell'];
      if (intentCells.has(name)) cls.push('danger');
      if (here.some((u) => u.id === t?.unitId)) cls.push('active');
      grid.append(el('button', { class: cls.join(' '), title: name, 'aria-label': name, on: { click: () => choose(name) } },
        here.map((u) => el('span', { class: `tok ${u.side} ${u.kind}${u.id === me ? ' me' : ''}` }, u.kind === 'boss' ? '보스' : u.name.slice(0, 2)))));
    }
  }

  const unitRow = (u) => el('div', { class: `unit-row${u.dead ? ' dead' : ''}${u.id === t?.unitId ? ' active' : ''}` },
    el('div', {}, el('b', {}, u.name), el('span', { class: 'calc' }, ` ${u.dead ? '사망' : cellName(u.x, u.y)}`)),
    bar(u.hp, u.maxHp, u.side === 'party' ? 'hp' : 'hp boss'),
    el('div', { class: 'calc' }, `HP ${u.hp}/${u.maxHp} · 방어 ${u.def}${u.side === 'party' ? ` · 이동 ${u.move} · 사거리 ${u.range}` : ''}${Object.keys(u.status).length ? ` · ${Object.keys(u.status).map((k) => STATUS_WORD[k] || k).join(', ')}` : ''}`));

  const order = el('div', { class: 'order' }, el('span', { class: 'calc' }, '순서 '), b.order.map((id) => {
    const u = b.units.find((x) => x.id === id);
    return el('span', { class: `tag${id === t?.unitId ? ' solid' : ''}${u.dead ? ' gone' : ''}` }, u.name);
  }));

  const panel = [];
  if (myTurn && meU) {
    const sk = skillOf(p.char);
    const canSkill = p.uniqueLeft > 0 || p.mp >= 2;
    const modeBtn = (m, label, disabled) => el('button', {
      class: `choice${ui.mode === m ? ' mine' : ''}`, disabled,
      on: { click: () => { ui.mode = ui.mode === m ? null : m; ui.rerender?.(); } },
    }, label);
    const skillBtn = sk.target === 'self'
      ? el('button', { class: 'choice', disabled: t.actions <= 0 || !canSkill, on: { click: () => act({ type: 'b-act', kind: 'skill', cell: cellName(meU.x, meU.y) }) } }, `「${p.char.skillName}」 (자신)`)
      : modeBtn('skill', `「${p.char.skillName}」 (사거리 ${sk.range})`, t.actions <= 0 || !canSkill);
    panel.push(el('p', { class: 'intent' }, `내 차례 · ${cellName(meU.x, meU.y)} · 행동 ${t.actions}회 남음${t.moved ? ' · 이동 끝' : ''}`));
    panel.push(el('div', { class: 'battle-actions' },
      modeBtn('move', `이동 (${meU.move + (t.bonusMove || 0)}칸)`, t.moved),
      modeBtn('attack', `공격 (사거리 ${meU.range + (meU.status.empower?.reach || 0)})`, t.actions <= 0),
      skillBtn,
      modeBtn('item', `회복약 ${s.potions}개 (자신/옆칸)`, t.actions <= 0 || s.potions <= 0),
      el('button', { class: 'choice', disabled: t.actions <= 0, on: { click: () => act({ type: 'b-act', kind: 'defend' }) } }, '방어'),
      el('button', { class: 'choice', on: { click: () => act({ type: 'b-end' }) } }, '턴 종료'),
    ));
    panel.push(el('p', { class: 'mode-note' }, ui.mode
      ? `${{ move: '이동할', attack: '공격할', skill: '스킬을 쓸', item: '회복약을 쓸' }[ui.mode]} 좌표를 맵에서 고르세요. 사거리를 벗어나면 번복 없이 무효가 됩니다.`
      : `「${p.char.skillName}」 ${sk.name}: ${sk.desc} 남은 ${p.uniqueLeft}회 (다 쓰면 MP 2).`));
  } else {
    panel.push(el('p', { class: 'intent' }, actor ? (s.phase === 'battle' ? `${actor.name}의 차례. 기다리는 중…` : `${actor.name}이(가) 움직인다…`) : ''));
  }

  return [
    el('div', { class: 'enemy-head' }, el('h2', {}, b.name), el('span', { class: 'progress' }, `라운드 ${b.round}`)),
    b.mods?.length ? el('div', { class: 'mods' }, b.mods.map((m) => el('span', { class: 'tag' }, m))) : null,
    b.intent ? el('p', { class: 'warn' }, `보스 예고: ${b.intent.tell}${b.intent.shape === 'all' ? ' · 맵 전체 (피할 수 없음, 정신 방어로 버팀)' : b.intent.cells?.length ? ` · 빗금 친 ${b.intent.cells.length}칸이 위험` : ''}`) : null,
    order,
    el('div', { class: 'battle-layout' }, grid, el('div', { class: 'battle-side' }, b.units.map(unitRow))),
    ...panel,
    el('div', { class: 'battle-lines' }, b.lines.slice(-10).map((x) => el('p', {}, x))),
  ];
}
