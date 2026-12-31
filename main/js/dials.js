// 일곱 시계의 전화 (본 게임 27챕터). 도시마다 자정이 다르다. 전화 한 통에 두 가지를 말한다: 무슨 일을 한 사람인가(deed), 무엇을 부탁하는가(plea).
// 무엇이 맞는지 알 수 있는 단서는 서로 상대의 화면에 있다
// node.dials = { how:{charId:글}, who:{deed:charId, plea:charId}, faces:[{id, name, h, m, zone, state:'done'|null, up:조건}] (위에 거는 시계들),
//   calls:[{ id, name, at, text:[글], deed:{ask, clue, right, opts:[{id,t}]}, plea:{ask, clue, right, opts:[{id,t}]}, boost:[{if, text}], out:{both, deed, plea, none: [글]}, up:[글], late:[글] }],
//   end:[{ min:세게 오른 깃발 수, flag, fx, text }], doneLabel }
// 상태 j.dl = { i, pick:{deed, plea}, ok:{역할:true}, log:[{id, deed, plea, n, up, text}], over, end }. 세게 오르면 flag_<도시>, 아니면 late_<도시>
export const newDials = () => ({ i: 0, pick: {}, ok: {}, log: [], over: false, end: null });

export function installDials(GameHost, { meets, ctxFor, fillText }) {
  Object.assign(GameHost.prototype, {
    onDials(role, a) {
      const p = this.s.players[role], j = this.s.joint;
      if (!j || j.node !== p.at || p.dead) return;
      const node = this.node(j.node);
      if (node.type !== 'dials') return;
      const D = node.dials, t = (j.dl ||= newDials());
      const call = D.calls[t.i];
      if (t.over || !call || a.i !== t.i) return;
      const live = this.alive(), alone = live.length < 2;
      if (a.op === 'pick') {
        if (!['deed', 'plea'].includes(a.k) || (!alone && p.charId !== D.who[a.k]) || !call[a.k].opts.some((o) => o.id === a.id)) return;
        if (t.pick[a.k] === a.id) delete t.pick[a.k]; else t.pick[a.k] = a.id;
        t.ok = {};
        return this.emit();
      }
      if (a.op === 'go') {
        if (!t.pick.deed || !t.pick.plea) return;
        if (t.ok[role]) delete t.ok[role]; else t.ok[role] = true;
        if (live.every((r) => t.ok[r])) this.dialsRing(D, t, call, live);
        return this.emit();
      }
    },
    dialsRing(D, t, call, live) {
      const deed = t.pick.deed === call.deed.right, plea = t.pick.plea === call.plea.right;
      const ctx = ctxFor(this.s, live[0]);
      const extra = (call.boost || []).filter((x) => meets(x.if, ctx));
      const n = Number(deed) + Number(plea) + Math.min(1, extra.length);
      const up = n >= 2;
      this.s.flags[`${up ? 'flag' : 'late'}_${call.id}`] = true;
      const text = [...call.out[deed && plea ? 'both' : deed ? 'deed' : plea ? 'plea' : 'none'], ...(extra.length ? [extra[0].text] : []), ...(up ? call.up : call.late)];
      t.log.push({ id: call.id, deed, plea, n, up, text });
      for (const r of live) this.journalLines(r, text.map((x) => fillText(x, this.s, r)));
      t.pick = {};
      t.ok = {};
      t.i += 1;
      if (t.i < D.calls.length) return;
      t.over = true;
      const c = t.log.filter((x) => x.up).length;
      t.end = D.end.findIndex((e) => c >= (e.min || 0));
      const e = D.end[t.end];
      for (const f of [].concat(e?.flag || [])) this.s.flags[f] = true;
      if (e?.fx) for (const r of live) this.applyEffects(r, JSON.parse(JSON.stringify(e.fx)));
      for (const r of live) this.journalLines(r, (e?.text || []).map((x) => fillText(x, this.s, r)));
    },
  });
}
