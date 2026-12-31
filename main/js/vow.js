// 보증인 심사와 기한 지난 협약서 (본 게임 25챕터)
// ① 서로 맞히기: node.vouch = {
//   how:{charId:글}, qs:[{ id, about:charId, self:본인에게 묻는 글, other:상대에게 묻는 글, opts:[{id,t}], hit:[글], miss:[글] }],
//   end:[{min:맞은 수, flag, fx, text:[글]}], doneTitle, doneLabel }  글 안의 {a}는 본인의 답, {b}는 상대가 짚은 답
//   상태 j.v = { i, pick:{role:답}, log:[{id, a, b, ok}], ok, over, end }. 본인의 답은 플래그 vq_<문항>_<답>으로 남는다
// ② 조항 고르기: node.oath = {
//   how, clauses:[{ id, no, head, if, opts:[{id, t, flag, fx, ok:[글]}] }], split:[[글]…], coin:{after, label, text:[글]}, end:{flag, fx, text:[글]}, doneTitle, doneLabel }
//   상태 j.o = { list:[조항 번호], i, pick:{role:답}, got:{조항:답}, split, over }. 고른 것은 플래그 oath_<조항>_<답>으로 남는다
export const newVouch = () => ({ i: 0, pick: {}, log: [], ok: 0, over: false, end: null });
export const newOath = (node, ok = () => true) => ({ list: node.oath.clauses.map((c, i) => (ok(c.if) ? i : -1)).filter((i) => i >= 0), i: 0, pick: {}, got: {}, split: 0, over: false });

export function installVow(GameHost, { meets, ctxFor, fillText }) {
  const end = (host, e, live) => {
    if (!e) return;
    for (const f of [].concat(e.flag || [])) host.s.flags[f] = true;
    if (e.fx) for (const r of live) host.applyEffects(r, JSON.parse(JSON.stringify(e.fx)));
    for (const r of live) host.journalLines(r, (e.text || []).map((t) => fillText(t, host.s, r)));
  };
  Object.assign(GameHost.prototype, {
    onVouch(role, a) {
      const p = this.s.players[role], j = this.s.joint;
      if (!j || j.node !== p.at || p.dead) return;
      const node = this.node(j.node);
      if (node.type !== 'vouch' || a.op !== 'pick') return;
      const V = node.vouch, v = (j.v ||= newVouch());
      const q = V.qs[v.i];
      if (v.over || !q || a.i !== v.i || !q.opts.some((o) => o.id === a.id)) return;
      if (v.pick[role] === a.id) delete v.pick[role]; else v.pick[role] = a.id;
      const live = this.alive();
      if (!live.every((r) => v.pick[r])) return this.emit();
      const own = live.find((r) => this.s.players[r].charId === q.about), oth = live.find((r) => r !== own);
      const A = v.pick[own ?? oth], B = v.pick[oth ?? own];
      const ok = A === B;
      v.log.push({ id: q.id, a: A, b: B, ok });
      if (ok) v.ok += 1;
      this.s.flags[`vq_${q.id}_${A}`] = true;
      const T = (id) => q.opts.find((o) => o.id === id).t;
      for (const r of live) this.journalLines(r, (ok ? q.hit : q.miss).map((t) => fillText(String(t).replaceAll('{a}', T(A)).replaceAll('{b}', T(B)), this.s, r)));
      v.pick = {};
      v.i += 1;
      if (v.i >= V.qs.length) {
        v.over = true;
        v.end = V.end.findIndex((x) => v.ok >= (x.min || 0));
        end(this, V.end[v.end], live);
      }
      return this.emit();
    },
    onOath(role, a) {
      const p = this.s.players[role], j = this.s.joint;
      if (!j || j.node !== p.at || p.dead) return;
      const node = this.node(j.node);
      if (node.type !== 'oath') return;
      const O = node.oath, o = (j.o ||= newOath(node, (c) => meets(c, ctxFor(this.s, role))));
      const c = O.clauses[o.list[o.i]];
      if (o.over || !c) return;
      const live = this.alive();
      if (a.op === 'pick') {
        if (a.i !== o.i || !c.opts.some((x) => x.id === a.id)) return;
        if (o.pick[role] === a.id) delete o.pick[role]; else o.pick[role] = a.id;
        if (!live.every((r) => o.pick[r])) return this.emit();
        const picks = live.map((r) => o.pick[r]);
        if (!picks.every((x) => x === picks[0])) { o.split += 1; return this.emit(); }
        this.oathWrite(node, o, c, picks[0], live);
        return this.emit();
      }
      if (a.op === 'coin' && O.coin && o.split >= (O.coin.after ?? 3) && live.every((r) => o.pick[r])) {
        const picks = live.map((r) => o.pick[r]);
        for (const r of live) this.journalLines(r, (O.coin.text || []).map((t) => fillText(t, this.s, r)));
        this.oathWrite(node, o, c, picks[Math.floor(Math.random() * picks.length)], live);
        return this.emit();
      }
    },
    oathWrite(node, o, c, id, live) {
      const O = node.oath, x = c.opts.find((q) => q.id === id);
      o.got[c.id] = id;
      this.s.flags[`oath_${c.id}_${id}`] = true;
      for (const f of [].concat(x.flag || [])) this.s.flags[f] = true;
      if (x.fx) for (const r of live) this.applyEffects(r, JSON.parse(JSON.stringify(x.fx)));
      for (const r of live) this.journalLines(r, [`${c.no}. ${x.t}`, ...(x.ok || [])].map((t) => fillText(t, this.s, r)));
      o.pick = {};
      o.split = 0;
      o.i += 1;
      if (o.i >= o.list.length) { o.over = true; end(this, O.end, live); }
    },
  });
}
