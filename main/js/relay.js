// 온 손들: 한 몸에 겹쳐 찍힌 문지기 속에서 층마다 한 사람씩 나와 부탁을 한다. 들어주면 그 층의 이야기가 끝난다 (본 게임 28챕터). battle.js가 def.relay를 보면 켠다
// def.relay = { word:'끝난 이야기', max:28, who:{now:charId, next:charId}, posts:[{id,name}] (자리 셋), kinds:{id:{name, does, ward|mul|show|heal|calm}},
//   pleas:[{floor, who, kind, ask:글, end:글}] (max개), crew:[{id, name, side:charId, kinds:[…], more:[{if, kind}], if, note}], late:[{at, crew, text:[글]}],
//   allBonus, loose:{ per:체력 비율, text } (벤 만큼 한 사람씩 풀려난다), cut:[끝난 이야기 구간마다 상대가 받는 피해 비율], grudge:{ label, max, per, text:[글], pct, lose }, stages:[{ at, text, veil, stun }], text:{ all, some, none, open … [[글]…] }, full:{ flag, text } }
// 상태 b.relay = { n, max, i, deck:[남은 층], now:[층|null ×3], next:[층|null ×3], done:[층], crew:[{id,name,side,kinds,note}], put:{자리:사람}, rest:{사람:쉬는 라운드}, grudge, grudgeMax, got:{종류:수}, last, stage, shown }
// 이번 라운드의 부탁은 who.now만, 다음 라운드의 부탁은 who.next만 읽는다. 저마다 제 쪽 사람만 세운다. 한 번 선 사람은 다음 라운드에 쉰다
const shuffled = (L) => { const a = [...L]; for (let i = a.length - 1; i > 0; i--) { const k = Math.floor(Math.random() * (i + 1)); [a[i], a[k]] = [a[k], a[i]]; } return a; };
const crewOf = (c, check) => ({ id: c.id, name: c.name, side: c.side, note: c.note || '', kinds: [...new Set([...c.kinds, ...(c.more || []).filter((m) => check(m.if)).map((m) => m.kind)])] });
const draw = (R) => [0, 1, 2].map(() => (R.deck.length ? R.deck.shift() : null));

export function newRelay(D, check) {
  const R = {
    word: D.word || '끝난 이야기', max: D.pleas.length, n: 0, i: 0, deck: shuffled(D.pleas.map((_, i) => i)), done: [], who: D.who, cut: D.cut || [],
    crew: D.crew.filter((c) => !c.if || check(c.if)).map((c) => crewOf(c, check)), put: {}, rest: {}, grudge: 0, grudgeMax: D.grudge?.max ?? 6, grudgeLabel: D.grudge?.label || '못 들어준 부탁', got: {}, last: [], stage: 0, came: 0, shown: false,
  };
  R.now = draw(R);
  R.next = draw(R);
  return R;
}
export const relayCut = (R) => { const C = R?.cut || []; if (!C.length) return 1; return C[Math.min(C.length - 1, Math.floor((R.n / R.max) * C.length))]; };

export function installRelay(Battle) {
  Object.assign(Battle.prototype, {
    relaySay(key) {
      const L = [].concat(this.def.relay?.text?.[key] || []);
      if (!L.length) return;
      const R = this.b.relay;
      const said = ((R.said ||= {})[key] = (R.said[key] || 0) + 1);
      const t = Array.isArray(L[0]) ? L[(said - 1) % L.length] : L;
      for (const x of t) this.desc(x);
      this.narrate(t);
    },
    relayAct(role, a) {
      const b = this.b, R = b?.relay, u = this.unit(role);
      if (!R || b.step !== 'declare' || !u || u.dead) return;
      const alone = this.livingPlayers().length < 2;
      const mine = (c) => alone || c?.side === u.charId;
      if (a.how === 'off') {
        if (!mine(R.crew.find((c) => c.id === R.put[a.post]))) return;
        delete R.put[a.post];
        return this.host.emit();
      }
      const i = this.def.relay.posts.findIndex((p) => p.id === a.post), c = R.crew.find((x) => x.id === a.v);
      if (a.how !== 'put' || i < 0 || R.now[i] == null || !c || !mine(c) || R.rest[c.id]) return;
      const had = R.crew.find((x) => x.id === R.put[a.post]);
      if (had && !mine(had)) return; // 저쪽 사람이 선 자리는 저쪽이 비켜 준다
      for (const k of Object.keys(R.put)) if (R.put[k] === c.id) delete R.put[k];
      R.put[a.post] = c.id;
      return this.host.emit();
    },
    relayEnd(R, k) { if (!R.done.includes(k)) { R.done.push(k); R.deck = R.deck.filter((x) => x !== k); R.n = R.done.length; return true; } return false; },
    // 옆 층 사람이 보고 저도 제 이야기를 덮는다
    relayMore(n) {
      const R = this.b.relay, D = this.def.relay;
      const got = [];
      for (let i = 0; i < n && R.deck.length; i++) { const k = R.deck[R.deck.length - 1]; if (this.relayEnd(R, k)) got.push(`${D.pleas[k].floor}층 ${D.pleas[k].who}`); }
      return got;
    },
    // 선언이 다 모이면: 자리마다 선 사람이 부탁을 들어줄 수 있나
    relayOpen() {
      const b = this.b, R = b.relay, D = this.def.relay, K = D.kinds;
      const us = this.livingPlayers();
      if (!us.length) return;
      R.got = {}; R.last = [];
      let hit = 0, asked = 0;
      D.posts.forEach((p, i) => {
        const k = R.now[i];
        if (k == null) return;
        asked += 1;
        const q = D.pleas[k], c = R.crew.find((x) => x.id === R.put[p.id]);
        const ok = Boolean(c?.kinds.includes(q.kind));
        R.last.push({ post: p.id, k, crew: c?.id || null, ok });
        if (ok) {
          hit += 1;
          R.got[q.kind] = (R.got[q.kind] || 0) + 1;
          this.relayEnd(R, k);
          this.line(`${p.name} · ${q.floor}층 ${q.who}: ${c.name} (${K[q.kind].name}) ○`);
          this.desc(q.end);
          this.narrate([q.end]);
        } else {
          R.deck.push(k); // 못 들은 부탁은 나중에 다시 온다
          this.line(`${p.name} · ${q.floor}층 ${q.who}: ${c ? `${c.name}이(가) 섰지만` : '아무도 서지 않았고'} ${K[q.kind].name}가 있어야 했다 ✕`);
        }
      });
      const all = asked > 0 && hit === asked;
      const more = all ? this.relayMore(D.allBonus ?? 1) : [];
      R.miss = asked - hit;
      if (hit) this.mark(`${R.word} ${R.n}/${R.max}${more.length ? ` (${more.join(', ')}도 보고 있다가 제 이야기를 덮는다)` : ''}`);
      this.relaySay(all ? 'all' : hit ? 'some' : 'none');
      const G = R.got;
      if (G.guard) this.line(`→ ${K.guard.name}: 앞이 막힌다. 이번 라운드 받는 피해 -${Math.round(Math.min(0.45, G.guard * (K.guard.ward ?? 0.15)) * 100)}%`);
      if (G.thrust) this.line(`→ ${K.thrust.name}: 틈이 벌어진다. 이번 라운드 두 사람의 피해 +${Math.round(G.thrust * (K.thrust.mul ?? 0.15) * 100)}%`);
      if (G.light) { R.show = true; this.line(`→ ${K.light.name}: 줄 뒤쪽까지 환하다. 다음 라운드의 부탁이 둘 다에게 보인다`); }
      if (G.tie) for (const u of us) { const h = Math.min(u.maxHp - u.hp, Math.round(u.maxHp * G.tie * (K.tie.heal ?? 0.05))); if (h > 0) { u.hp += h; this.pop(u, `+${h}`, 'heal'); this.line(`→ ${K.tie.name}: ${u.name} HP +${h} (${u.hp}/${u.maxHp})`); } }
      if (G.count) { const d = Math.min(R.grudge, G.count * (K.count.calm ?? 1)); if (d) { R.grudge -= d; this.line(`→ ${K.count.name}: 빠진 사람이 없다. ${R.grudgeLabel} -${d} → ${R.grudge}/${R.grudgeMax}`); } }
      if (all) this.gauge('relay:all');
      const st = (D.stages || [])[R.stage];
      if (st && R.n >= st.at) { R.stage += 1; for (const x of st.text) this.desc(x); this.narrate(st.text); if (st.veil) this.cutVeil(st.veil, us[0]); if (st.stun) { const boss = this.unit('boss'); if (boss && !boss.dead) boss.status.stun = Math.max(boss.status.stun || 0, 1); } }
      this.relayFull();
    },
    relayFull() {
      const b = this.b, R = b.relay, D = this.def.relay;
      if (R.n < R.max || b.over) return;
      if (D.full) { for (const f of [].concat(D.full.flag || [])) this.host.s.flags[f] = true; for (const x of D.full.text) this.desc(x); this.narrate(D.full.text); }
      b.over = 'win';
      for (const m of this.living('enemy')) m.dead = true;
    },
    relayMul(u) { const R = this.b.relay, K = this.def.relay?.kinds; return R && u.kind === 'player' ? 1 + (R.got.thrust || 0) * (K.thrust.mul ?? 0.15) : 1; },
    relayWard(dmg) { const R = this.b.relay, K = this.def.relay?.kinds; return Math.round(dmg * (1 - Math.min(0.45, (R.got.guard || 0) * (K.guard.ward ?? 0.15)))); },
    // 카드: 이야기를 하나 끝내 주거나, 쉬는 사람을 일으키거나, 못 들어준 부탁을 덜거나, 줄을 둘 다 보게 하거나
    relayFx(fx) {
      const R = this.b.relay;
      if (fx.tale > 0) { const got = this.relayMore(Math.min(fx.tale, Math.max(0, R.max - 1 - R.n))); if (got.length) this.line(`→ ${got.join(', ')}의 이야기가 끝난다. ${R.word} ${R.n}/${R.max}`); }
      if (fx.wake) { R.rest = {}; R.fresh = true; this.line('→ 쉬던 사람이 다 일어난다. 이번에 선 사람도 다음 라운드에 쉬지 않는다'); }
      if (fx.grudge) { R.grudge = Math.max(0, Math.min(R.grudgeMax, R.grudge + fx.grudge)); this.line(`→ ${R.grudgeLabel} ${fx.grudge > 0 ? '+' : ''}${fx.grudge} → ${R.grudge}/${R.grudgeMax}`); }
      if (fx.relayShow) { R.show = true; this.line('→ 다음 라운드의 부탁이 둘 다에게 보인다'); }
    },
    relayTick() {
      const b = this.b, R = b.relay, D = this.def.relay, G = D.grudge || {};
      const boss = this.unit('boss');
      const up = (R.miss || 0) * (G.per ?? 1);
      if (up) { R.grudge = Math.min(R.grudgeMax, R.grudge + up); this.line(`▣ ${R.grudgeLabel} +${up} → ${R.grudge}/${R.grudgeMax}`); }
      if (R.grudge >= R.grudgeMax && boss && !boss.dead && !(boss.status?.stun > 0)) {
        for (const x of G.text || []) this.desc(x);
        this.narrate(G.text || []);
        for (const u of this.livingPlayers()) { const x = this.damage(u, Math.max(1, Math.round(u.maxHp * (G.pct ?? 0.2))), false, true); this.line(`→ ${u.name}: ${x} 피해. HP ${u.hp}/${u.maxHp}`); this.checkDown(u); }
        const back = R.done.splice(Math.max(0, R.done.length - (G.lose ?? 2)));
        if (back.length) { R.deck.push(...back); R.n = R.done.length; this.line(`→ 끝났던 이야기 ${back.length}장이 도로 눌린다 → ${R.n}/${R.max}`); }
        R.grudge = 0;
      }
      if (this.isOver()) return;
      const used = Object.values(R.put);
      R.rest = R.fresh ? {} : Object.fromEntries(used.map((c) => [c, 1]));
      R.fresh = false;
      R.put = {}; R.got = {}; R.miss = 0;
      R.i += 1;
      // 벤 만큼 겹친 데가 벗겨져 한 사람씩 풀려난다
      if (D.loose && boss) {
        const step = Math.floor((1 - Math.max(0, boss.hp) / boss.maxHp) / D.loose.per + 1e-9);
        if (step > (R.loose || 0)) { const got = this.relayMore(step - (R.loose || 0)); R.loose = step; if (got.length) this.mark(`${D.loose.text} ${got.join(', ')}. ${R.word} ${R.n}/${R.max}`); this.relayFull(); if (this.isOver()) return; }
      }
      R.now = R.next.map((k) => (k != null && !R.done.includes(k) ? k : R.deck.length ? R.deck.shift() : null));
      R.deck = R.deck.filter((k) => !R.now.includes(k));
      R.next = draw(R);
      R.shown = Boolean(R.show);
      R.show = false;
      const L = (D.late || [])[R.came];
      if (L && R.n >= L.at) {
        R.came += 1;
        for (const c of [].concat(L.crew)) R.crew.push(crewOf(c, () => true));
        for (const x of L.text) this.desc(x);
        this.narrate(L.text);
        this.mark(`${[].concat(L.crew).map((c) => c.name).join(', ')}이(가) 자리에 설 수 있다`);
      }
      if (R.i === 1) this.relaySay('open');
    },
  });
}
