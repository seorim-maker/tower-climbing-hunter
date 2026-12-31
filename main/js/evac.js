// 노란 선 (본 게임 32챕터). 브레이크 앞에서 사람부터 뺀다. 한 라운드가 1분이다.
// 태하는 거리마다 몇 명이 남았는지와 길이 막힌 데를 보고, 한령은 이번 1분에 어디로 몰려오는지를 실 끝으로 안다. 단서가 서로 상대에게 있다.
// 태하는 거리 하나에서 사람을 빼고(lead), 한령은 거리 하나를 막는다(hold). 1분마다 한 도시가 와서 손을 보탠다. battle.js가 def.evac를 보면 켠다
// def.evac = { word, cut:[비운 거리 수마다 상대가 받는 피해 비율 (0~n-1)], full, who:{ lead, hold }, from:{ h, m }(시작 시각), sharp:말끔한 1분이 이만큼이면 evac_clean,
//   street:[{ id, name, n:사람 수, who:누가 있는 데인지, block:[길이 막힌 까닭…], hit:[몰려오는 낌새…], out:[글] }],
//   city:[{ id, name, col, if, gain, gainWord, gain0, text:[글], late:[글](준비 없이 왔을 때) }], bite:{ base, per100 } , rush:빈 거리로 몰렸을 때 피해 배수,
//   text:{ open, clean:[[글]…], hit:[[글]…], block:[[글]…], hurt:[[글]…], rush:[[글]…], full, seven, radio }, hold:사람이 다 나가기 전에는 못 끝낸다는 글 }
// 상태 b.evac = { min, need, left:{id:수}, out:[id], cur:{ hit:[id], block:[id], tell:{id:글} }, put:{ lead, hold }, came:[{ id, ready }], good:[id], eff:{ mul, take }, last, clean, shown, show, calm, all, allAt }
const rand = (n) => Math.floor(Math.random() * n);
const shuffled = (L) => { const a = [...L]; for (let i = a.length - 1; i > 0; i--) { const k = rand(i + 1); [a[i], a[k]] = [a[k], a[i]]; } return a; };
export const evacOver = (E, D) => Math.max(0, Object.values(E.left).reduce((a, x) => a + x, 0));
export const evacClock = (E, D) => { const m = D.from.m + E.min; return `${D.from.h + Math.floor(m / 60)}시 ${m % 60}분`; };
export const evacCut = (E, D) => (E.all ? D.full ?? 1.3 : D.cut[Math.min(D.cut.length - 1, E.out.length)]);
const deal = (E, D) => {
  const full = shuffled(D.street.filter((x) => E.left[x.id] > 0).map((x) => x.id)), empty = shuffled(E.out);
  const n = E.min <= 2 || full.length < 2 ? 1 : 2, hit = [];
  // 사람 있는 데로 더 자주 몰린다. 가끔은 이미 비운 거리로 간다
  for (let i = 0; i < n; i++) { const pool = (rand(100) < 24 && empty.length) || !full.some((x) => !hit.includes(x)) ? empty : full; const x = pool.find((y) => !hit.includes(y)); if (x) hit.push(x); }
  const free = full.filter((x) => !hit.includes(x)), block = free.length >= 2 ? free.slice(0, free.length >= 4 ? 2 : 1) : [];
  const tell = {};
  for (const s of D.street) tell[s.id] = { hit: s.hit[rand(s.hit.length)], block: s.block[rand(s.block.length)] };
  return { hit, block, tell };
};
export function newEvac(D, check) {
  const E = { word: D.word || '비운 거리', min: 1, need: D.street.length, left: Object.fromEntries(D.street.map((x) => [x.id, x.n])), out: [], cur: null, put: {}, came: [], good: D.city.filter((x) => x.if && check(x.if)).map((x) => x.id), eff: {}, last: null, clean: 0, shown: false, show: false, calm: 0, all: false, allAt: null };
  E.cur = deal(E, D);
  return E;
}

export function installEvac(Battle) {
  Object.assign(Battle.prototype, {
    evacSay(key, sub = {}) {
      const L = [].concat(this.def.evac?.text?.[key] || []), E = this.b.evac;
      if (!L.length) return;
      const said = ((E.said ||= {})[key] = (E.said[key] || 0) + 1), t = Array.isArray(L[0]) ? L[(said - 1) % L.length] : L;
      const T = t.map((x) => Object.entries(sub).reduce((a, [k, v]) => a.replaceAll(`{${k}}`, v), x));
      for (const x of T) this.desc(x);
      this.narrate(T);
    },
    evacAct(role, a) {
      const b = this.b, E = b?.evac, D = this.def.evac, u = this.unit(role);
      if (!E || !u || u.dead || E.all || b.step !== 'declare' || !(E.left[a.v] > 0 || a.how === 'hold')) return;
      if (!D.street.some((x) => x.id === a.v)) return;
      const alone = this.livingPlayers().length < 2;
      for (const k of ['lead', 'hold']) if (a.how === k && (alone || u.charId === D.who[k])) E.put[k] = E.put[k] === a.v ? null : a.v;
      return this.host.emit();
    },
    evacGain(fx) {
      const b = this.b, E = b.evac, boss = this.unit('boss'), us = this.livingPlayers();
      if (!fx) return;
      if (fx.veil && b.veil > 0 && b.broken <= 0) this.cutVeil(fx.veil, us[0]);
      if (fx.stun && boss && !boss.dead) { boss.status.stun = Math.max(boss.status.stun || 0, 1); this.line(`→ ${this.nm(boss)}이(가) 발이 묶인다.`); }
      if (fx.pct && boss && !boss.dead) { const d = this.damage(boss, Math.round(boss.maxHp * fx.pct), true); this.line(`→ ${this.nm(boss)}에게 ${d} 피해.`); }
      if (fx.heal) for (const x of us) { const h = Math.min(x.maxHp - x.hp, Math.round(x.maxHp * fx.heal)); if (h > 0) { x.hp += h; this.pop(x, `+${h}`, 'heal'); this.line(`→ ${x.name} HP +${h} (${x.hp}/${x.maxHp})`); } }
      if (fx.mp) { for (const x of us) x.mp = Math.min(x.maxMp, x.mp + fx.mp); this.line(`→ 두 사람 MP +${fx.mp}`); }
      if (fx.mul) { E.eff.mul = (E.eff.mul || 1) * fx.mul; this.line(`→ 이번 라운드 두 사람의 피해 ${fx.mul}배`); }
      if (fx.take) { E.eff.take = fx.take; this.line(`→ 이번 라운드 두 사람이 받는 피해 ${fx.take}배`); }
      if (fx.calm) { E.calm += fx.calm; this.line('→ 다음에 못 막은 거리는 이 도시가 막아 준다'); }
      if (fx.see) { E.shown = true; this.line('→ 이번 1분은 막힌 길과 몰려오는 데가 둘 다에게 보인다'); }
      if (fx.out && !E.all) { const x = this.def.evac.street.filter((y) => E.left[y.id] > 0 && !E.cur.hit.includes(y.id)).sort((p, q) => E.left[p.id] - E.left[q.id])[0]; if (x) { this.evacEmpty(x); if (!E.all && E.out.length >= E.need) this.evacDone(); } }
    },
    // 거리 하나가 비었다
    evacEmpty(st) {
      const E = this.b.evac, n = E.left[st.id];
      E.left[st.id] = 0; E.out.push(st.id);
      E.cur.block = E.cur.block.filter((x) => x !== st.id);
      this.mark(`${st.name}에서 ${n}명이 노란 선 밖으로 나간다. ${E.word} ${E.out.length}/${E.need}`);
      for (const x of st.out) this.desc(x);
      this.narrate(st.out);
    },
    // 1분마다 한 도시
    evacCity() {
      const E = this.b.evac, D = this.def.evac, c = D.city[E.came.length];
      if (!c) return;
      const ready = E.good.includes(c.id);
      E.came.push({ id: c.id, ready });
      const T = ready ? c.text : c.late || c.text;
      this.mark(`${evacClock(E, D)}. ${c.name}`);
      for (const x of T) this.desc(x);
      this.narrate(T);
      this.evacGain(ready ? c.gain : c.gain0 || c.gain);
    },
    evacDone() {
      const b = this.b, E = b.evac, D = this.def.evac, F = this.host.s.flags, boss = this.unit('boss');
      E.all = true; E.allAt = E.min;
      F.evac_all = true;
      F[E.min <= 7 ? 'evac_seven' : 'evac_late'] = true;
      if (E.clean >= (D.sharp ?? 4)) F.evac_clean = true;
      this.evacSay('full');
      if (b.veil > 0 && b.broken <= 0) this.cutVeil(b.veil, this.livingPlayers()[0]);
      if (boss && !boss.dead) boss.status.stun = Math.max(boss.status.stun || 0, 1);
      this.mark(`${E.word} ${E.need}/${E.need}. 선 안에 아무도 없다. 상대가 받는 피해 ×${D.full ?? 1.3}`);
    },
    evacOpen() {
      const E = this.b.evac, D = this.def.evac;
      if (E.all) return;
      const us = this.livingPlayers(), st = (id) => D.street.find((x) => x.id === id), { lead, hold } = E.put, C = E.cur;
      const L = lead ? st(lead) : null, H = hold ? st(hold) : null;
      const isHit = L && C.hit.includes(L.id) && hold !== L.id, isBlock = L && C.block.includes(L.id) && hold !== L.id, ok = L && !isHit && !isBlock;
      this.line(`${evacClock(E, D)} · 빼는 거리 ${L ? `${L.name} ${ok ? '○' : '✕'}` : '없음'} · 막는 거리 ${H ? `${H.name}${C.hit.includes(H.id) ? ' ○' : C.block.includes(H.id) && hold === lead ? ' (길을 텄다)' : ''}` : '없음'}`);
      E.last = { lead: L?.name || null, hold: H?.name || null, res: !L ? 'none' : ok ? 'ok' : isHit ? 'hit' : 'block', hit: C.hit.map((x) => st(x).name), open: [] };
      if (isHit) this.evacSay('hit', { at: L.name }); else if (isBlock) this.evacSay('block', { at: L.name, why: C.tell[L.id].block });
      // 못 막은 거리: 사람은 안 다친다. 앞을 막아 선 쪽이 다친다
      const open = C.hit.filter((x) => x !== hold && E.left[x] > 0), rush = C.hit.some((x) => !(E.left[x] > 0));
      for (const id of open) {
        const s = st(id);
        E.last.open.push(s.name);
        if (E.calm > 0) { E.calm -= 1; this.line(`→ ${s.name}은(는) 먼저 와 있던 사람들이 막아 준다.`); continue; }
        this.evacSay('hurt', { at: s.name });
        const pct = (D.bite.base ?? 0.03) + (D.bite.per100 ?? 0.04) * E.left[id] / 100;
        for (const u of this.livingPlayers()) { const x = this.damage(u, Math.max(1, Math.round(u.maxHp * pct)), false, true); this.line(`→ ${u.name}: ${x} 피해. HP ${u.hp}/${u.maxHp}`); this.checkDown(u); }
      }
      if (rush) { this.evacSay('rush'); E.eff.mul = (E.eff.mul || 1) * (D.rush ?? 1.35); this.line(`→ 이번 라운드 두 사람의 피해 ${D.rush ?? 1.35}배`); }
      if (ok) {
        this.evacEmpty(L);
        if (!open.length) { E.clean += 1; if (!us.some((u) => u.dead)) this.evacSay('clean'); this.gauge('evac:clean'); }
      }
      if (E.out.length >= E.need) this.evacDone();
    },
    evacMul(u) { const E = this.b.evac; return E && u.kind === 'player' ? E.eff.mul || 1 : 1; },
    evacWard(dmg) { return Math.round(dmg * (this.b.evac.eff.take || 1)); },
    // 사람이 다 나가기 전에는 끝낼 수 없다
    evacHold(t, dmg) {
      const E = this.b.evac;
      if (E.all || t.hp - dmg >= 1) return dmg;
      if (!E.heldSaid) { E.heldSaid = true; this.mark(this.def.evac.hold); }
      return Math.max(0, t.hp - 1);
    },
    evacFx(fx) {
      const E = this.b.evac;
      if (E.all) return;
      if (fx.evacShow) { E.show = true; this.line('→ 다음 1분에는 막힌 길과 몰려오는 데가 둘 다에게 보인다'); }
      if (fx.evacCalm) { E.calm += fx.evacCalm; this.line('→ 다음에 못 막은 거리는 다른 사람들이 막아 준다'); }
    },
    evacTick() {
      const E = this.b.evac, D = this.def.evac;
      E.eff = {}; E.put = {};
      E.min += 1;
      if (E.min === 8) { this.evacSay('seven'); const N = this.host.s.names || {}, R = Object.entries(D.radio || {}).map(([c, t]) => (N[`${D.keep}_${c}`] ? t.replace('{t}', N[`${D.keep}_${c}`]) : null)).filter(Boolean); for (const x of R) this.desc(x); if (R.length) this.narrate(R); }
      if (!E.all) { E.cur = deal(E, D); E.shown = E.show; E.show = false; }
      this.evacCity();
    },
  });
}
