// 보이려고 하는 싸움 (본 게임 26챕터). 한 사람은 칠 데와 손짓을 고르고, 한 사람은 손짓만 보고 막을 데를 고른다. 보는 눈이 있어서 너무 잘 맞아도 안 된다
// node.sham = {
//   how:{charId:글}, who:{hit:치는 캐릭터, guard:막는 캐릭터}, rounds, max:들키는 의심, hurt:맞았을 때 HP 비율,
//   spots:[{id, t, guard}], signs:[{id, t, see}] (see: 막는 사람에게 보이는 글), late:{t, desc},
//   watch:[글…] (라운드마다 보는 사람), text:{block, hit, late, streak, same, heard:[[글]…]}, perks:[{if, max, text}],
//   sway:{block, late, hit, heard, heardMax} (있으면 의심이 아니라 ‘망설임’: 막거나 말을 걸 때마다 차는 값. 가득 차면 손이 멎는다),
//   end:[{ sus:이만큼 이하, block:이만큼 이상 막음, flag, fx, text }], doneLabel }
// 상태 j.sh = { i, spot, sign, guard, sus, max, block, wound, streak, heard, log:[{spot, sign, guard, res, text}], over, end }. 이 장면에서 채팅을 하면 보는 사람에게도 들린다
export function newSham(node, ok = () => true) {
  const S = node.sham, perks = (S.perks || []).filter((x) => ok(x.if));
  return { i: 0, spot: null, sign: null, guard: null, sus: 0, max: (S.max ?? 4) + perks.reduce((n, x) => n + (x.max || 0), 0), perks: perks.map((x) => x.text), block: 0, wound: 0, streak: 0, heard: 0, log: [], over: false, end: null };
}

export function installSham(GameHost, { meets, ctxFor, fillText }) {
  const nth = (L, n) => (L?.length ? L[(n - 1 + L.length) % L.length] : []);
  Object.assign(GameHost.prototype, {
    shamState(role) {
      const p = this.s.players[role], j = this.s.joint;
      if (!j || !p || j.node !== p.at || p.dead) return null;
      const node = this.node(j.node);
      if (node?.type !== 'sham') return null;
      const m = (j.sh ||= newSham(node, (c) => meets(c, ctxFor(this.s, role))));
      return { node, S: node.sham, m, p };
    },
    onSham(role, a) {
      const st = this.shamState(role);
      if (!st || st.m.over) return;
      const { node, S, m, p } = st, live = this.alive(), alone = live.length < 2;
      if (alone) { m.over = true; return this.shamEnd(S, m, live); }
      if (a.i !== m.i) return;
      if (a.op === 'hit' && p.charId === S.who.hit) {
        if (a.k === 'spot' && S.spots.some((x) => x.id === a.id)) m.spot = m.spot === a.id ? null : a.id;
        if (a.k === 'sign' && S.signs.some((x) => x.id === a.id)) m.sign = m.sign === a.id ? null : a.id;
      }
      if (a.op === 'guard' && p.charId === S.who.guard && (a.id === 'late' || S.spots.some((x) => x.id === a.id))) m.guard = m.guard === a.id ? null : a.id;
      if (m.spot && m.sign && m.guard) this.shamClash(node, S, m, live);
      return this.emit();
    },
    shamClash(node, S, m, live) {
      const res = m.guard === 'late' ? 'late' : m.guard === m.spot ? 'block' : 'hit';
      const spot = S.spots.find((x) => x.id === m.spot);
      const text = nth(S.text[res], m.log.filter((x) => x.res === res).length + 1).map((t) => t.replaceAll('{spot}', spot.t));
      if (res === 'block') {
        m.block += 1; m.streak += 1;
        if (S.sway) { m.sus += S.sway.block ?? 1; if (m.streak >= 2) text.push(...nth(S.text.streak, m.streak - 1)); }
        else if (m.streak >= 3) { m.sus += 1; text.push(...nth(S.text.streak, m.streak - 2)); }
      } else {
        m.wound += 1; m.streak = 0; m.sus = S.sway ? m.sus + ((res === 'late' ? S.sway.late : S.sway.hit) ?? 0) : Math.max(0, m.sus - 1);
        const g = live.find((r) => this.s.players[r].charId === S.who.guard);
        if (g) { const q = this.s.players[g]; const d = Math.min(q.hp - 1, Math.round(q.maxHp * (S.hurt ?? 0.08) * (res === 'late' ? 0.5 : 1))); if (d > 0) { q.hp -= d; text.push(`§HP -${d}`); } }
      }
      if (S.sway) m.sus = Math.min(m.max, m.sus);
      else if (m.sign !== 'none' && m.log.filter((x) => x.sign === m.sign).length >= 2) { m.sus += 1; text.push(...nth(S.text.same, 1)); }
      m.log.push({ spot: m.spot, sign: m.sign, guard: m.guard, res, text });
      for (const r of live) this.journalLines(r, text.filter((t) => !t.startsWith('§')).map((t) => fillText(t, this.s, r)));
      m.spot = m.sign = m.guard = null;
      m.i += 1;
      if (m.i >= (S.rounds ?? 6) || m.sus >= m.max) { m.over = true; this.shamEnd(S, m, live); }
    },
    // 보는 사람이 있는 자리에서 소리 내어 말하면 그 사람에게도 들린다
    shamHeard(role) {
      const st = this.shamState(role);
      if (!st || st.m.over || st.m.heard >= (st.S.sway?.heardMax ?? 2)) return;
      const { S, m } = st;
      m.heard += 1;
      m.sus = S.sway ? Math.min(m.max, m.sus + (S.sway.heard ?? 1)) : m.sus + 1;
      m.said = nth(S.text.heard, m.heard);
      if (m.sus >= m.max) { m.over = true; this.shamEnd(S, m, this.alive()); }
    },
    shamEnd(S, m, live) {
      m.end = S.end.findIndex((e) => m.sus <= (e.sus ?? 99) && m.block >= (e.block ?? 0));
      const e = S.end[m.end];
      for (const f of [].concat(e?.flag || [])) this.s.flags[f] = true;
      if (e?.fx) for (const r of live) this.applyEffects(r, JSON.parse(JSON.stringify(e.fx)));
      for (const r of live) this.journalLines(r, (e?.text || []).map((x) => fillText(x, this.s, r)));
      this.emit();
    },
  });
}
