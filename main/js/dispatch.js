// 괜찮다는 다섯 도시 (본 게임 28챕터). 손은 셋인데 부탁하는 도시가 없다. 한 사람은 소리만, 한 사람은 화면만 보고 어디에 어떤 손을 보낼지 정한다
// node.dispatch = { how:{charId:글}, who:{ear:charId, eye:charId}, hands:[{id, name, t}],
//   cities:[{ id, name, zone, say:[{who,t}…], ear:글, eye:글, late:글(늦게 오른 도시), fit:[손…], sent:{손:[글]}, own:[글] }], end:[{ min: 맞게 보낸 수, flag, fx, text }], sendLabel, doneLabel }
// 상태 j.dp = { put:{손:도시}, ok:{역할:true}, over, end, log:[{city, hand, fit, text}] }. 깃발: send_도시, hand_도시_손, fit_도시(맞는 손), own_도시(안 보낸 도시)
export const newDispatch = () => ({ put: {}, ok: {}, over: false, end: null, log: [] });

export function installDispatch(GameHost, { fillText }) {
  Object.assign(GameHost.prototype, {
    onDispatch(role, a) {
      const p = this.s.players[role], j = this.s.joint;
      if (!j || j.node !== p.at || p.dead) return;
      const node = this.node(j.node);
      if (node.type !== 'dispatch') return;
      const D = node.dispatch, t = (j.dp ||= newDispatch());
      if (t.over) return;
      const live = this.alive();
      if (a.op === 'put') {
        if (!D.hands.some((h) => h.id === a.hand) || !D.cities.some((c) => c.id === a.city)) return;
        if (t.put[a.hand] === a.city) delete t.put[a.hand];
        else {
          for (const h of Object.keys(t.put)) if (t.put[h] === a.city) delete t.put[h];
          t.put[a.hand] = a.city;
        }
        t.ok = {};
        return this.emit();
      }
      if (a.op === 'go') {
        if (!D.hands.every((h) => t.put[h.id])) return;
        if (t.ok[role]) delete t.ok[role]; else t.ok[role] = true;
        if (live.every((r) => t.ok[r])) this.dispatchSend(D, t, live);
        return this.emit();
      }
    },
    dispatchSend(D, t, live) {
      const F = this.s.flags;
      for (const c of D.cities) {
        const h = D.hands.find((x) => t.put[x.id] === c.id);
        if (!h) { F[`own_${c.id}`] = true; t.log.push({ city: c.id, hand: null, fit: false, text: c.own }); continue; }
        const fit = c.fit.includes(h.id);
        F[`send_${c.id}`] = true;
        F[`hand_${c.id}_${h.id}`] = true;
        if (fit) F[`fit_${c.id}`] = true;
        t.log.push({ city: c.id, hand: h.id, fit, text: c.sent[h.id] });
      }
      const n = t.log.filter((x) => x.fit).length;
      t.over = true;
      t.end = D.end.findIndex((e) => n >= (e.min || 0));
      const e = D.end[t.end];
      for (const f of [].concat(e?.flag || [])) F[f] = true;
      if (e?.fx) for (const r of live) this.applyEffects(r, JSON.parse(JSON.stringify(e.fx)));
      for (const r of live) this.journalLines(r, [...t.log.flatMap((x) => x.text), ...(e?.text || [])].map((x) => fillText(x, this.s, r)));
    },
  });
}
