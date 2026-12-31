// 깃발과 종: 소리가 없는 거리에서 깃발로 말을 전한다. 이쪽이 들 깃발은 상대만 보고, 거꾸로 부는 깃대는 드는 사람만 안다 (본 게임 27챕터). battle.js가 def.pole을 보면 켠다
// def.pole = { word:'종', max:33, lens:[라운드마다 깃발 수], turns:[라운드마다 거꾸로 부는 깃대 수], allBonus, cut:[종 구간마다 상대가 받는 피해 비율],
//   gut:{ label, max, per, text:[글], pct, lose }, color:{ red:{ward}, yellow:{mul}, blue:{gut}, white:{heal} },
//   stages:[{ at, text, veil, stun }], text:{ all, some, none, open … [[글]…] }, full:{ flag, text:[글] } }
// 상태 b.pole = { n, max, i, want:{캐릭터:[들어야 할 깃발]}, turn:{캐릭터:[거꾸로 부는 깃대 번호]}, put:{캐릭터:[든 깃발]}, gut, gutMax, got:{색:수}, stage }
// 지붕의 깃발(보이는 것) = want를 거꾸로 부는 자리만 뒤집은 것. 상대에게는 지붕의 깃발만, 드는 사람에게는 거꾸로 부는 자리만 보인다
export const POLE = { red: { name: '빨강', flip: 'blue', does: '막아라' }, blue: { name: '파랑', flip: 'red', does: '물러서라' }, yellow: { name: '노랑', flip: 'white', does: '몰아라' }, white: { name: '하양', flip: 'yellow', does: '일으켜라' } };
const COLORS = Object.keys(POLE);
const pickOf = (list) => list[Math.floor(Math.random() * list.length)];
const at = (list, i, d) => (list?.length ? list[Math.min(i, list.length - 1)] : d);

function dealt(D, ids, i) {
  const len = at(D.lens, i, 3), k = at(D.turns, i, 0);
  const want = {}, turn = {};
  for (const c of ids) {
    const L = [];
    while (L.length < len) { const x = pickOf(COLORS); if (L.length < 2 || L[L.length - 1] !== x || L[L.length - 2] !== x) L.push(x); }
    want[c] = L;
    const slots = L.map((_, n) => n).sort(() => Math.random() - 0.5).slice(0, Math.min(k, len - 1));
    turn[c] = slots.sort((a, b) => a - b);
  }
  return { want, turn };
}
export function newPole(D, ids) {
  return { word: D.word || '종', max: D.max ?? 33, n: 0, i: 0, ...dealt(D, ids, 0), put: {}, gut: 0, gutMax: D.gut?.max ?? 8, gutLabel: D.gut?.label || '삼킨 소리', got: {}, last: null, stage: 0, cut: D.cut || [] };
}
export const poleCut = (p) => { const C = p?.cut || []; if (!C.length) return 1; return C[Math.min(C.length - 1, Math.floor((p.n / p.max) * C.length))]; };
// 지붕에 걸린 모양: 거꾸로 부는 깃대만 색이 뒤집혀 보인다
export const poleSeen = (p, cid) => p.want[cid].map((x, n) => (p.turn[cid].includes(n) ? POLE[x].flip : x));

export function installPole(Battle) {
  Object.assign(Battle.prototype, {
    poleSay(key, me) {
      const L = [].concat(this.def.pole?.text?.[key] || []);
      if (!L.length) return;
      const p = this.b.pole;
      const said = ((p.said ||= {})[key] = (p.said[key] || 0) + 1);
      const t = (Array.isArray(L[0]) ? L[(said - 1) % L.length] : L).map((x) => String(x).replaceAll('{me}', me?.name || ''));
      for (const x of t) this.desc(x);
      this.narrate(t);
    },
    poleAct(role, a) {
      const b = this.b, p = b?.pole, u = this.unit(role);
      if (!p || b.step !== 'declare' || !u || u.dead) return;
      const mine = (p.put[u.charId] ||= []);
      if (a.how === 'up') {
        if (!POLE[a.v] || mine.length >= p.want[u.charId].length) return;
        mine.push(a.v);
      } else if (a.how === 'back') mine.pop();
      else if (a.how === 'clear') p.put[u.charId] = [];
      else return;
      return this.host.emit();
    },
    // 선언이 다 모이면: 깃발이 맞게 올라갔나. 맞은 깃발 하나에 종이 한 번 울린다
    poleOpen() {
      const b = this.b, p = b.pole, D = this.def.pole;
      const us = this.livingPlayers();
      if (!us.length) return;
      p.got = {};
      let hit = 0, all = true, miss = 0;
      for (const u of us) {
        const want = p.want[u.charId], put = p.put[u.charId] || [];
        const ok = want.map((x, n) => put[n] === x);
        const n = ok.filter(Boolean).length;
        hit += n;
        miss += want.length - n;
        if (n < want.length) all = false;
        want.forEach((x, k) => { if (ok[k]) p.got[x] = (p.got[x] || 0) + 1; });
        this.line(`${u.name}이(가) 드는 깃발: ${want.map((x, k) => `${put[k] ? POLE[put[k]].name : '빈손'}${ok[k] ? '○' : `✕(${POLE[x].name})`}`).join(' ')}`);
      }
      const C = D.color || {};
      const add = hit + (all ? D.allBonus ?? 1 : 0);
      p.last = all ? 'all' : hit ? 'some' : 'none';
      if (add) { p.n = Math.min(p.max, p.n + add); this.mark(`종이 ${add}번 울린다 → ${p.n}/${p.max}번${all ? ' (깃발이 전부 맞았다)' : ''}`); }
      this.poleSay(p.last, us[0]);
      if (p.got.red) this.line(`→ 빨강 ${p.got.red}개: 방패가 선다. 이번 라운드 받는 피해 -${Math.round(Math.min(C.red?.max ?? 0.45, p.got.red * (C.red?.ward ?? 0.08)) * 100)}%`);
      if (p.got.yellow) this.line(`→ 노랑 ${p.got.yellow}개: 거리마다 헌터들이 몰아넣는다. 이번 라운드 두 사람의 피해 +${Math.round(p.got.yellow * (C.yellow?.mul ?? 0.08) * 100)}%`);
      if (p.got.blue) { const d = Math.min(p.gut, p.got.blue * (C.blue?.gut ?? 1)); p.gut -= d; this.line(`→ 파랑 ${p.got.blue}개: 사람들이 물러선다. ${p.gutLabel} -${d} → ${p.gut}/${p.gutMax}`); }
      if (p.got.white) for (const u of us) { const h = Math.min(u.maxHp - u.hp, Math.round(u.maxHp * p.got.white * (C.white?.heal ?? 0.025))); if (h > 0) { u.hp += h; this.pop(u, `+${h}`, 'heal'); this.line(`→ 하양 ${p.got.white}개: ${u.name} HP +${h} (${u.hp}/${u.maxHp})`); } }
      p.miss = miss;
      if (all) this.gauge('pole:all');
      const st = (D.stages || [])[p.stage];
      if (st && p.n >= st.at) { p.stage += 1; for (const x of st.text) this.desc(x); this.narrate(st.text); if (st.veil) this.cutVeil(st.veil, us[0]); if (st.stun) { const boss = this.unit('boss'); if (boss && !boss.dead) boss.status.stun = Math.max(boss.status.stun || 0, 1); } }
      if (p.n >= p.max && D.full && !b.over) {
        for (const f of [].concat(D.full.flag || [])) this.host.s.flags[f] = true;
        b.over = 'win';
        for (const m of this.living('enemy')) m.dead = true;
        for (const x of D.full.text) this.desc(x);
        this.narrate(D.full.text);
      }
    },
    poleMul(u) { const p = this.b.pole, C = this.def.pole?.color || {}; return p && u.kind === 'player' ? 1 + (p.got.yellow || 0) * (C.yellow?.mul ?? 0.08) : 1; },
    poleWard(dmg) { const p = this.b.pole, C = this.def.pole?.color || {}; return Math.round(dmg * (1 - Math.min(C.red?.max ?? 0.45, (p.got.red || 0) * (C.red?.ward ?? 0.08)))); },
    // 카드·동료: 종을 보태거나, 삼킨 소리를 덜거나, 거꾸로 부는 깃대를 바로 세우거나, 지붕의 깃발을 둘 다 보게 하거나
    poleFx(fx) {
      const p = this.b.pole;
      if (fx.bell) { const top = p.max - 1; p.n = Math.max(0, Math.min(Math.max(top, p.n), p.n + fx.bell)); this.line(`→ ${p.word} ${fx.bell > 0 ? '+' : ''}${fx.bell}번 → ${p.n}/${p.max}번`); }
      if (fx.gut) { p.gut = Math.max(0, Math.min(p.gutMax, p.gut + fx.gut)); this.line(`→ ${p.gutLabel} ${fx.gut > 0 ? '+' : ''}${fx.gut} → ${p.gut}/${p.gutMax}`); }
      if (fx.windStill) { p.calm = true; this.line('→ 다음 라운드에는 거꾸로 부는 깃대가 없다'); }
      if (fx.poleShow) { p.show = true; this.line('→ 다음 라운드에는 지붕의 깃발이 둘 다에게 보인다'); }
    },
    poleTick() {
      const b = this.b, p = b.pole, D = this.def.pole, G = D.gut || {};
      const boss = this.unit('boss');
      const up = (G.per ?? 2) + Math.floor((p.miss || 0) / (G.missPer ?? 3));
      p.gut = Math.min(p.gutMax, p.gut + up);
      this.line(`▣ ${p.gutLabel} +${up} → ${p.gut}/${p.gutMax}`);
      if (p.gut >= p.gutMax && boss && !boss.dead && !(boss.status?.stun > 0)) {
        for (const x of G.text || []) this.desc(x);
        this.narrate(G.text || []);
        for (const u of this.livingPlayers()) { const x = this.damage(u, Math.max(1, Math.round(u.maxHp * (G.pct ?? 0.2))), false, true); this.line(`→ ${u.name}: ${x} 피해. HP ${u.hp}/${u.maxHp}`); this.checkDown(u); }
        const lose = Math.min(G.lose ?? 2, p.n);
        if (lose) { p.n -= lose; this.line(`→ 울린 종 ${lose}번이 묻힌다 → ${p.n}/${p.max}번`); }
        p.gut = 0;
      }
      if (this.isOver()) return;
      p.i += 1;
      Object.assign(p, dealt(D, Object.keys(p.want), p.i));
      if (p.calm) { p.turn = Object.fromEntries(Object.keys(p.turn).map((c) => [c, []])); p.calm = false; }
      p.shown = Boolean(p.show);
      p.show = false;
      p.put = {};
      p.got = {};
      p.miss = 0;
      if (p.i === 1) this.poleSay('open');
    },
  });
}
