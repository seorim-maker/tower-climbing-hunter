// 게임 화면 그리기. 상태는 방장이 보낸 것을 그대로 받아 그린다.
import { STATS } from './rules.js';
import { ROLES, other, visibleChoices, privateViews, checkLabel } from './game.js';

const el = (tag, props = {}, ...children) => {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) {
    if (k === 'class') n.className = v;
    else if (k === 'on') for (const [ev, fn] of Object.entries(v)) n.addEventListener(ev, fn);
    else if (v !== undefined && v !== null && v !== false) n.setAttribute(k, v === true ? '' : v);
  }
  for (const c of children.flat()) if (c !== null && c !== undefined && c !== false) n.append(c);
  return n;
};

const OUTCOME_WORD = { crit: '대성공!', success: '성공', fail: '실패', critFail: '대실패' };

function bar(cur, max, cls) {
  const pct = max > 0 ? Math.round((cur / max) * 100) : 0;
  const fill = el('span');
  fill.style.width = `${pct}%`;
  return el('div', { class: `bar ${cls}` }, fill);
}

function partyMini(p, label) {
  return el('div', { class: `party-mini${p.hp <= 0 ? ' down' : ''}` },
    el('div', { class: 'pm-name' }, `${p.char.grade}급 ${p.char.name}`, el('small', {}, label)),
    bar(p.hp, p.maxHp, 'hp'),
    el('div', { class: 'bar-label' }, el('span', {}, 'HP'), el('span', {}, p.hp <= 0 ? '쓰러짐' : `${p.hp} / ${p.maxHp}`)),
    bar(p.mp, p.maxMp, 'mp'),
    el('div', { class: 'bar-label' }, el('span', {}, 'MP'), el('span', {}, `${p.mp} / ${p.maxMp}`)),
  );
}

function fxText(fx) {
  const parts = [];
  if (fx.hp) parts.push(`HP ${fx.hp > 0 ? '+' : ''}${fx.hp}`);
  if (fx.mp) parts.push(`MP ${fx.mp > 0 ? '+' : ''}${fx.mp}`);
  if (fx.stones) parts.push(`마석 +${fx.stones}`);
  if (!parts.length) return null;
  return el('span', { class: 'fx' }, ` (${fx.party ? '파티 전원 ' : ''}${parts.join(', ')})`);
}

// s: 상태, me: 'host'|'guest', floor: 층 데이터, act: 행동 보내기 함수
export function renderGame(root, s, me, floor, act) {
  const myP = s.players[me];
  const theirP = s.players[other(me)];
  const scene = s.idx >= 0 ? floor.scenes.find((sc) => sc.id === s.order[s.idx]) : null;

  // 오른쪽: 파티 상태
  const side = root.querySelector('#game-party');
  side.replaceChildren(
    partyMini(myP, '나'),
    partyMini(theirP, '동료'),
    el('div', { class: 'stones' }, `파티 마석 ${s.stones}개`),
  );
  root.querySelector('#game-log').replaceChildren(...s.log.slice().reverse().map((t) => el('p', {}, t)));

  // 위: 층 정보
  root.querySelector('#game-floor').replaceChildren(
    el('span', { class: 'floor' }, `${s.floor}층 · ${floor.world}`),
    el('span', { class: 'progress' }, s.order.length ? `미션: ${floor.mission} · 장면 ${Math.max(0, s.idx + 1)} / ${s.order.length}` : ''),
  );

  const card = root.querySelector('#game-scene');
  const nextButton = () => {
    const waiting = s.next[me];
    const partnerWaiting = s.next[other(me)];
    return el('div', { class: 'pick-actions' },
      el('button', { class: 'primary', disabled: waiting, on: { click: () => act({ type: 'next' }) } }, waiting ? '동료 기다리는 중…' : '다음으로'),
      el('span', { class: 'pick-status' }, partnerWaiting && !waiting ? '동료는 넘어갈 준비가 됐어요.' : ''),
    );
  };

  if (s.phase === 'starting') {
    card.replaceChildren(el('p', {}, '[탑의 목소리] 공동 주사위로 이번 층의 장면을 고르는 중…'));
    return;
  }

  if (s.phase === 'intro') {
    card.replaceChildren(
      el('h2', {}, `${s.floor}층 「${floor.world}」`),
      ...floor.intro.map((t) => el('p', {}, t)),
      nextButton(),
    );
    return;
  }

  if (s.phase === 'boss') {
    card.replaceChildren(
      el('h2', {}, floor.boss.name),
      ...floor.boss.intro.map((t) => el('p', {}, t)),
      el('p', { class: 'mode-note' }, '보스 전투는 다음 단계(4단계)에서 이어집니다.'),
    );
    return;
  }

  if (s.phase === 'over') {
    card.replaceChildren(
      el('h2', {}, '전멸'),
      el('p', {}, '[탑의 목소리] 도전자 전원 행동 불능. 1층 로비로 귀환시킨다.'),
    );
    return;
  }

  // 장면 (choose / rolling / result)
  const mine = s.picks[me];
  const theirs = s.picks[other(me)];
  const together = scene.mode !== 'each';
  const myChoices = visibleChoices(scene, myP.char);
  const theirChoiceLabel = theirs ? scene.choices.find((c) => c.id === theirs.choice)?.label : null;
  const iAmDown = myP.hp <= 0;

  const parts = [
    el('h2', {}, scene.title),
    ...scene.text.map((t) => el('p', {}, t)),
    ...privateViews(scene, myP.char).map((t) => el('p', { class: 'private' }, t)),
    el('p', { class: 'mode-note' }, together
      ? '함께 행동: 둘이 같은 선택을 하면 능력치가 높은 쪽이 굴리고 동료가 +2를 보태요. 강행하면 상의 없이 바로 굴리지만 -2를 받아요.'
      : '각자 행동: 각자 고르고 각자 굴려요.'),
  ];

  if (s.phase === 'choose') {
    if (iAmDown) {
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
        },
        el('div', {}, ch.label, tags.length ? el('div', { class: 'tags' }, tags) : null),
        el('span', { class: 'check' }, checkLabel(ch))));
      }
      parts.push(list);

      const status = [];
      if (together && theirs && !myChoices.some((c) => c.id === theirs.choice)) status.push('동료는 나에게 안 보이는 선택지를 골랐어요.');
      else if (together && theirChoiceLabel) status.push(`동료의 선택: ${theirChoiceLabel}`);
      else if (theirs) status.push('동료는 선택을 마쳤어요.');
      else if (theirP.hp > 0) status.push('동료가 고르는 중…');
      if (s.notice) status.push(s.notice);

      const actions = el('div', { class: 'pick-actions' });
      if (together && mine && theirs && mine.choice !== theirs.choice) {
        actions.append(el('button', {
          class: 'primary',
          on: { click: () => act({ type: 'pick', choice: mine.choice, force: true }) },
        }, '내 선택으로 강행하기 (판정 -2)'));
      }
      actions.append(el('span', { class: 'pick-status' }, status.join(' ')));
      parts.push(actions);
    }
  }

  if (s.phase === 'rolling' || s.phase === 'result') {
    const box = el('div', { class: 'roll-box' });
    for (const r of s.result.rolls) {
      const p = s.players[r.role];
      const who = r.role === me ? '나' : '동료';
      if (r.pending) {
        box.append(el('div', { class: 'roll' },
          el('div', { class: 'die rolling' }, '?'),
          el('div', {}, el('div', { class: 'verdict' }, `${p.char.name}(${who}) 판정 중…`), el('div', { class: 'calc' }, '두 사람의 비밀값을 합쳐 굴리는 중'))));
        continue;
      }
      const calc = r.stat
        ? [`d20 ${r.die}`, `${STATS[r.stat].name} +${r.statVal}`, r.grade ? `등급 +${r.grade}` : null, r.help ? '동료 도움 +2' : null, r.force ? '강행 -2' : null]
          .filter(Boolean).join(' · ') + ` = ${r.total} (난이도 ${r.dc})`
        : '판정 없이 진행';
      box.append(el('div', { class: 'roll' },
        el('div', { class: `die${r.die === 20 || r.die === 1 ? ' crit' : ''}` }, r.stat ? String(r.die) : '-'),
        el('div', {},
          el('div', { class: 'verdict' }, `${p.char.name}(${who}) · ${r.label.replace(/^\[[^\]]+\]\s*/, '')} → ${OUTCOME_WORD[r.outcome]}`),
          el('div', { class: 'calc' }, calc))));
      box.append(el('div', { class: 'result-text' }, el('p', {}, r.effect.text, fxText(r.effect))));
    }
    parts.push(box);
    if (s.phase === 'result') parts.push(nextButton());
  }

  card.replaceChildren(...parts);
}

export { ROLES };
