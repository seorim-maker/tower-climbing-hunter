// 게임 화면 그리기. 상태는 방장이 보낸 것을 그대로 받아 그린다.
import { STATS, SKILL_TYPES, POSITIONS } from './rules.js';
import { other, visibleChoices, privateViews, checkLabel, fillText, SHOP, LAST_FLOOR } from './game.js';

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

// 지금 상황에 어울리는 브금
export function moodFor(s, floor) {
  if (!floor) return 'calm';
  switch (s.phase) {
    case 'battle-intro':
    case 'battle':
    case 'battle-rolling':
    case 'battle-result':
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
    el('div', { class: 'bar-label' }, el('span', {}, 'HP'), el('span', {}, p.hp <= 0 ? '쓰러짐' : `${p.hp} / ${p.maxHp}`)),
    bar(p.mp, p.maxMp, 'mp'),
    el('div', { class: 'bar-label' }, el('span', {}, 'MP'), el('span', {}, `${p.mp} / ${p.maxMp}`)),
    el('div', { class: 'bar-label' }, el('span', {}, `고유 스킬 「${p.char.skillName}」`), el('span', {}, `${p.uniqueLeft}회`)),
    p.titles.length ? el('div', { class: 'titles' }, p.titles.map((t) => el('span', { class: 'tag' }, t))) : null,
  );
}

// 대사 한 줄: 문자열이면 서술, {who, text}면 대사
function line(item, s, me, cls = '') {
  if (typeof item === 'string') return el('p', { class: cls }, fillText(item, s, me));
  const sys = item.who === '탑의 목소리';
  return el('p', { class: `${sys ? 'sys-line' : 'dialogue'} ${cls}` },
    el('b', { class: 'who' }, item.who),
    el('span', {}, fillText(item.text, s, me)));
}

const lines = (arr, s, me) => (arr || []).map((x) => line(x, s, me));
const privateLines = (views, c, flags, s, me) => (views || [])
  .filter((v) => !v.if || privateViews({ views: [v] }, c, flags).length)
  .map((v) => el('p', { class: 'private' }, fillText(v.text, s, me)));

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
  const myP = s.players[me];
  const theirP = s.players[other(me)];

  root.querySelector('#game-party').replaceChildren(
    partyMini(myP, '나'),
    partyMini(theirP, '동료'),
    el('div', { class: 'stones' }, `마석 ${s.stones}개 · 회복약 ${s.potions}개`),
  );
  root.querySelector('#game-log').replaceChildren(...s.log.slice().reverse().map((t) => el('p', {}, t)));
  root.querySelector('#game-floor').replaceChildren(
    el('span', { class: 'floor' }, floor ? `${s.floor}층 · ${floor.world}` : `${s.floor}층`),
    el('span', { class: 'progress' }, floor ? `미션: ${floor.mission}` : ''),
  );

  const card = root.querySelector('#game-scene');
  const nextButton = (label = '다음으로') => {
    const waiting = s.next[me];
    const partnerWaiting = s.next[other(me)];
    return el('div', { class: 'pick-actions' },
      el('button', { class: 'primary', disabled: waiting, on: { click: () => act({ type: 'next' }) } }, waiting ? '동료 기다리는 중…' : label),
      el('span', { class: 'pick-status' }, partnerWaiting && !waiting ? '동료는 넘어갈 준비가 됐어요.' : ''),
    );
  };

  if (!floor || s.phase === 'starting') {
    card.replaceChildren(el('p', { class: 'sys-line' }, el('b', { class: 'who' }, '탑의 목소리'), el('span', {}, '다음 층의 문을 연다… (공동 주사위로 장면을 고르는 중)')));
    return;
  }

  const phase = s.phase;
  // 같은 장면을 다시 그릴 때는 글자가 다시 떠오르지 않게 한다.
  const animKey = `${s.floor}:${s.idx}:${phase.replace(/^(choose|rolling|result)$/, 'scene-choice').replace(/^battle.*/, 'battle')}`;
  card.classList.toggle('no-anim', card.dataset.animKey === animKey);
  card.dataset.animKey = animKey;
  const scene = floor.scenes.find((sc) => sc.id === s.order[s.idx]?.id);
  const boss = floor.boss;

  // ---------- 이야기 장면 ----------
  if (phase === 'scene') {
    card.replaceChildren(
      el('h2', {}, scene.title),
      el('div', { class: 'story' },
        lines(scene.lines, s, me),
        privateLines(scene.views, myP.char, s.flags, s, me),
        lines(scene.after, s, me)),
      nextButton(),
    );
    return;
  }

  // ---------- 선택 장면 ----------
  if (['choose', 'rolling', 'result'].includes(phase)) {
    const mine = s.picks[me];
    const theirs = s.picks[other(me)];
    const together = scene.mode !== 'each';
    const myChoices = visibleChoices(scene, myP.char, s.flags);
    const parts = [
      el('h2', {}, scene.title),
      el('div', { class: 'story' }, lines(scene.text, s, me), privateLines(scene.views, myP.char, s.flags, s, me)),
      el('p', { class: 'mode-note' }, together
        ? '함께 행동: 같은 선택이면 능력치가 높은 쪽이 굴리고 동료가 +2. 의견이 갈리면 강행(-2)할 수 있어요.'
        : '각자 행동: 각자 고르고 각자 굴려요.'),
    ];
    if (phase === 'choose') {
      if (myP.hp <= 0) {
        parts.push(el('p', { class: 'private' }, '쓰러져 있어 행동할 수 없다. 동료를 믿고 기다리자.'));
      } else {
        const list = el('div', { class: 'choices' });
        for (const ch of myChoices) {
          const tags = [];
          if (ch.hidden) tags.push(el('span', { class: 'tag solid' }, '나에게만 보이는 선택지'));
          if (together && theirs?.choice === ch.id) tags.push(el('span', { class: 'tag' }, '동료도 이것을 골랐어요'));
          list.append(el('button', {
            class: `choice${mine?.choice === ch.id ? ' mine' : ''}${ch.hidden ? ' hidden-piece' : ''}`,
            on: { click: () => act({ type: 'pick', choice: ch.id }) },
          }, el('div', {}, ch.label, tags.length ? el('div', { class: 'tags' }, tags) : null), el('span', { class: 'check' }, checkLabel(ch))));
        }
        parts.push(list);
        const status = [];
        const theirLabel = theirs ? scene.choices.find((c) => c.id === theirs.choice)?.label : null;
        if (together && theirs && !myChoices.some((c) => c.id === theirs.choice)) status.push('동료는 나에게 안 보이는 선택지를 골랐어요.');
        else if (together && theirLabel) status.push(`동료의 선택: ${theirLabel}`);
        else if (theirs) status.push('동료는 선택을 마쳤어요.');
        else if (theirP.hp > 0) status.push('동료가 고르는 중…');
        if (s.notice) status.push(s.notice);
        const actions = el('div', { class: 'pick-actions' });
        if (together && mine && theirs && mine.choice !== theirs.choice) {
          actions.append(el('button', { class: 'primary', on: { click: () => act({ type: 'pick', choice: mine.choice, force: true }) } }, '내 선택으로 강행하기 (판정 -2)'));
        }
        actions.append(el('span', { class: 'pick-status' }, status.join(' ')));
        parts.push(actions);
      }
    } else {
      const box = el('div', { class: 'roll-box' });
      for (const r of s.result.rolls) {
        const p = s.players[r.role];
        const who = r.role === me ? '나' : '동료';
        if (r.pending) {
          box.append(el('div', { class: 'roll' }, el('div', { class: 'die rolling' }, '?'),
            el('div', {}, el('div', { class: 'verdict' }, `${p.char.name}(${who}) 판정 중…`), el('div', { class: 'calc' }, '두 사람의 비밀값을 합쳐 굴리는 중'))));
          continue;
        }
        const calc = r.stat
          ? [`d20 ${r.die}`, `${STATS[r.stat].name} +${r.statVal}`, r.grade ? `등급 +${r.grade}` : null, r.help ? '동료 도움 +2' : null, r.force ? '강행 -2' : null]
            .filter(Boolean).join(' · ') + ` = ${r.total} (난이도 ${r.dc})`
          : '판정 없이 진행';
        box.append(el('div', { class: 'roll' },
          el('div', { class: `die${r.die === 20 || r.die === 1 ? ' crit' : ''}` }, r.stat ? String(r.die) : '-'),
          el('div', {}, el('div', { class: 'verdict' }, `${p.char.name}(${who}) · ${stripTag(r.label)} → ${OUTCOME_WORD[r.outcome]}`), el('div', { class: 'calc' }, calc))));
        box.append(el('div', { class: 'result-text' }, el('p', {}, fillText(r.effect.text, s, me), fxText(r.effect))));
      }
      parts.push(box);
      if (phase === 'result') parts.push(nextButton());
    }
    card.replaceChildren(...parts);
    return;
  }

  // ---------- 보스 등장 ----------
  if (phase === 'battle-intro') {
    card.replaceChildren(
      el('h2', {}, boss.name),
      el('div', { class: 'story' }, lines(boss.intro, s, me)),
      nextButton('전투 시작'),
    );
    return;
  }

  // ---------- 전투 ----------
  if (phase.startsWith('battle') && s.battle) {
    const b = s.battle;
    const canSee = myP.char.skillType === 'sensing' || myP.char.position === 'supporter';
    const parts = [
      el('div', { class: 'enemy' },
        el('div', { class: 'enemy-head' }, el('h2', {}, b.name), el('span', { class: 'progress' }, `라운드 ${b.round}`)),
        bar(b.hp, b.maxHp, 'hp boss'),
        el('div', { class: 'bar-label' }, el('span', {}, `HP ${b.hp} / ${b.maxHp}`), el('span', {}, `방어도 ${b.def} · 공격값 ${b.atk}`)),
        el('div', { class: 'enemy-meta' },
          el('span', {}, '약점: ', canSee ? b.weak.map((w) => SKILL_TYPES[w].name).join(', ') : '??? (감지형·서포터만 보임)'),
          b.charged ? el('span', { class: 'tag solid' }, '힘을 모으는 중') : null),
        b.mods?.length ? el('div', { class: 'mods' }, b.mods.map((m) => el('span', { class: 'tag' }, m))) : null,
        b.intent && phase !== 'battle-result' ? el('p', { class: 'intent' }, `다음 행동 예고: ${b.intent.tell}`) : null,
      ),
    ];

    if (b.lines.length) parts.push(el('div', { class: 'battle-lines' }, b.lines.map((t) => el('p', {}, t))));
    if (phase === 'battle-rolling') parts.push(el('div', { class: 'roll' }, el('div', { class: 'die rolling' }, '?'), el('div', { class: 'calc' }, '공동 주사위를 굴리는 중…')));

    if (phase === 'battle') {
      if (myP.hp <= 0) {
        parts.push(el('p', { class: 'private' }, '쓰러져 있다. 동료가 부축해 주기를 기다린다.'));
      } else {
        const mine = b.actions[me];
        const st = SKILL_TYPES[myP.char.skillType];
        const opts = [
          ['attack', '공격', `${['tank', 'dealer'].includes(myP.char.position) ? '근력' : '민첩'} 명중 판정, d6 + 주 능력치 피해`],
          ['skill', `「${myP.char.skillName}」`, myP.uniqueLeft > 0 ? `${st.unique} · 남은 ${myP.uniqueLeft}회` : `${st.unique} · MP 2 사용`, myP.uniqueLeft <= 0 && myP.mp < 2],
          ['defend', '방어', myP.char.position === 'tank' ? '받는 피해 절반, 동료 대신 맞기' : '받는 피해 절반'],
          ['combo', '연계', '동료도 연계를 고르면 두 공격을 합쳐 피해 1.5배', theirP.hp <= 0],
          ['item', `회복약 (${s.potions})`, 'HP 2d6 회복 (HP가 낮은 쪽에게)', s.potions <= 0],
        ];
        if (theirP.hp <= 0) opts.push(['revive', '부축', `쓰러진 ${theirP.char.name}을(를) HP 1로 일으킨다`]);
        const list = el('div', { class: 'choices actions' });
        for (const [id, label, desc, disabled] of opts) {
          list.append(el('button', {
            class: `choice${mine?.action === id ? ' mine' : ''}`,
            disabled: Boolean(disabled),
            on: { click: () => act({ type: 'battle', action: id }) },
          }, el('div', {}, label), el('span', { class: 'check' }, desc)));
        }
        parts.push(list);
        parts.push(el('p', { class: 'pick-status' }, theirP.hp <= 0 ? '동료가 쓰러져 있다.' : b.actions[other(me)] ? '동료: 선택 완료 (연계하려면 채팅으로 맞추세요)' : '동료가 고르는 중…'));
      }
    }
    if (phase === 'battle-result') {
      const end = b.hp <= 0 ? '승리!' : Object.values(s.players).every((p) => p.hp <= 0) ? '전멸…' : '다음 라운드';
      parts.push(nextButton(end));
    }
    card.replaceChildren(...parts);
    return;
  }

  // ---------- 층 클리어 ----------
  if (phase === 'clear') {
    const info = s.clearInfo || { promotions: [] };
    const promo = info.promotions.map((pr) => {
      const p = s.players[pr.role];
      const added = Object.entries(pr.added).map(([k, v]) => `${STATS[k].name} +${v}`).join(', ');
      return el('li', {}, `${p.char.name}: ${pr.from}급 → ${pr.to}급${added ? ` (${added})` : ''}`);
    });
    card.replaceChildren(
      el('h2', {}, `${s.floor}층 클리어`),
      el('div', { class: 'story' }, lines(boss.victory, s, me), privateLines(boss.victoryViews, myP.char, s.flags, s, me)),
      el('div', { class: 'reward' }, el('h3', {}, '보상'), el('ul', {}, el('li', {}, `마석 +${info.stones}`), promo)),
      nextButton(s.floor >= LAST_FLOOR ? '엔딩으로' : '야영지로'),
    );
    return;
  }

  // ---------- 야영지 ----------
  if (phase === 'camp') {
    const shop = el('div', { class: 'choices' });
    for (const [id, it] of Object.entries(SHOP)) {
      shop.append(el('button', { class: 'choice', disabled: s.stones < it.price, on: { click: () => act({ type: 'buy', item: id }) } },
        el('div', {}, it.name), el('span', { class: 'check' }, `${it.price}마석 · ${it.desc}`)));
    }
    card.replaceChildren(
      el('h2', {}, '야영지 · 관리국 매점'),
      el('p', {}, '계단참에 관리국이 세운 작은 야영지가 있다. 모닥불 대신 형광등이, 매점 대신 자판기가 있다. HP와 MP가 모두 회복됐다.'),
      el('p', { class: 'mode-note' }, `파티 마석 ${s.stones}개. 산 물건은 바로 적용돼요.`),
      shop,
      s.camp?.bought.length ? el('p', { class: 'pick-status' }, `구입: ${s.camp.bought.join(', ')}`) : null,
      nextButton(`${s.floor + 1}층으로`),
    );
    return;
  }

  // ---------- 엔딩 ----------
  if (phase === 'end') {
    card.replaceChildren(
      el('h2', {}, '에필로그'),
      el('div', { class: 'story' }, lines(boss.ending, s, me)),
      el('div', { class: 'reward' }, el('h3', {}, '획득한 칭호'),
        el('ul', {}, Object.values(s.players).map((p) => el('li', {}, `${p.char.grade}급 ${p.char.name}: ${p.titles.join(', ') || '없음'}`)))),
    );
    return;
  }

  // ---------- 전멸 ----------
  if (phase === 'over') {
    card.replaceChildren(
      el('h2', {}, '전멸'),
      el('div', { class: 'story' },
        line({ who: '탑의 목소리', text: '도전자 전원 행동 불능. 로비로 귀환시킨다.' }, s, me),
        line('눈을 뜨니 익숙한 플라스틱 의자다. 무언가 중요한 걸 잊어버린 기분이 든다.', s, me)),
      nextButton(`${s.floor}층 다시 도전`),
    );
  }
}
