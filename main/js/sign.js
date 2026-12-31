// 손짓으로 맞추는 말 (본 게임 30챕터). 소리 내어 말하면 읽히는 데서 한 사람은 손짓을 고르고, 한 사람은 그 손짓만 보고 무슨 말인지 고른다
// node.sign = { how:{charId:글}, max:들키는 말, tries:한 말마다 해 볼 수,
//   turns:[{ from:charId, ask:[보내는 사람에게만 보이는 글], gests:[{ id, t:단추 글, see:[받는 사람에게 보이는 글], loud:눈에 띄는 손짓, if }], means:[{ id, t }], right, flag, ok:[글], bad:[글] (다시), lost:[글] (끝내 못 맞춤) }],
//   text:{ heard:[[글]…], loud:[[글]…] }, end:[{ got:맞춘 수, flag, fx, text }], doneLabel }
// 상태 j.sg = { i, t, gest, used:[id], sus, max, heard, said, got, log:[{ i, gest, mean, ok }], last:[글], over, end }
export const newSign = (node) => ({ i: 0, t: 0, gest: null, used: [], sus: 0, max: node.sign.max ?? 4, heard: 0, got: 0, log: [], last: null, over: false, end: null });

export function installSign(GameHost, { fillText }) {
  const nth = (L, n) => (L?.length ? L[(n - 1 + L.length) % L.length] : []);
  Object.assign(GameHost.prototype, {
    signState(role) {
      const p = this.s.players[role], j = this.s.joint;
      if (!j || !p || j.node !== p.at || p.dead) return null;
      const node = this.node(j.node);
      if (node?.type !== 'sign') return null;
      return { S: node.sign, m: (j.sg ||= newSign(node)), p };
    },
    onSign(role, a) {
      const st = this.signState(role);
      if (!st || st.m.over) return;
      const { S, m, p } = st, live = this.alive(), q = S.turns[m.i];
      if (live.length < 2) { m.over = true; return this.signEnd(S, m, live); }
      if (a.i !== m.i || a.t !== m.t) return;
      if (a.op === 'gest' && p.charId === q.from && !m.gest) {
        const g = q.gests.find((x) => x.id === a.id);
        if (!g || m.used.includes(g.id)) return;
        m.gest = g.id; m.used.push(g.id); m.said = null;
        if (g.loud) { m.sus += 1; m.said = nth(S.text.loud, m.log.length + 1); if (m.sus >= m.max) return this.signCaught(S, m, live); }
        return this.emit();
      }
      if (a.op === 'mean' && p.charId !== q.from && m.gest && q.means.some((x) => x.id === a.id)) {
        const ok = a.id === q.right;
        m.log.push({ i: m.i, gest: m.gest, mean: a.id, ok });
        const more = !ok && m.t + 1 < (S.tries ?? 2) && m.used.length < q.gests.length;
        m.last = ok ? q.ok : more ? q.bad : q.lost;
        if (ok) { m.got += 1; for (const f of [].concat(q.flag || [])) this.s.flags[f] = true; }
        if (!more) for (const r of live) this.journalLines(r, m.last.map((x) => fillText(x, this.s, r)));
        m.gest = null;
        if (more) m.t += 1; else { m.i += 1; m.t = 0; m.used = []; }
        if (m.i >= S.turns.length) { m.over = true; return this.signEnd(S, m, live); }
        return this.emit();
      }
    },
    // 소리 내어 말하면 벽에 찍힌다
    signHeard(role) {
      const st = this.signState(role);
      if (!st || st.m.over || st.m.heard >= 3) return;
      const { S, m } = st;
      m.heard += 1; m.sus += 1;
      m.said = nth(S.text.heard, m.heard);
      if (m.sus >= m.max) this.signCaught(S, m, this.alive());
    },
    signCaught(S, m, live) { m.over = true; m.caught = true; this.s.flags.sign_caught = true; return this.signEnd(S, m, live); },
    signEnd(S, m, live) {
      m.end = S.end.findIndex((e) => m.got >= (e.got ?? 0) && (e.caught == null || e.caught === Boolean(m.caught)));
      const e = S.end[m.end];
      for (const f of [].concat(e?.flag || [])) this.s.flags[f] = true;
      if (e?.fx) for (const r of live) this.applyEffects(r, JSON.parse(JSON.stringify(e.fx)));
      for (const r of live) this.journalLines(r, (e?.text || []).map((x) => fillText(x, this.s, r)));
      this.emit();
    },
  });
}
