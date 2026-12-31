// 겹쳐 읽는 장부 (본 게임 24챕터). 같은 일을 적은 두 줄이 두 사람의 종이에 나뉘어 있다. 서로 읽어 주고 짝을 찾는다
// node.ledger = {
//   heads:{charId:{title, sub}}, how:{charId:글}, both: 혼자 남았을 때의 안내,
//   lists:{charId:[{id, no, t}]} (두 사람의 줄. 짝이 없는 미끼도 섞인다), pairs:[{a:줄, b:줄, text:[글], hint:글}] (a는 first의 줄, b는 다른 사람의 줄), first:charId,
//   miss:[[글]…], hint:{after, label}, skip:{after, label, text:[글]}, unit: 틀린 횟수를 부르는 말, doneTitle, end:[{max, flag, fx, text}] }
// 상태 j.lg = { pick:{charId:줄}, ok:[짝 번호], miss, last:{ok, i, a, b, n}, hints:[짝 번호], skipped, over, end }
export function newLedger() { return { pick: {}, ok: [], miss: 0, last: null, hints: [], over: false, end: null }; }
export const ledgerSolved = (L, m, who, id) => m.ok.some((i) => L.pairs[i][who === L.first ? 'a' : 'b'] === id);

export function installLedger(GameHost, { fillText }) {
  Object.assign(GameHost.prototype, {
    onLedger(role, a) {
      const p = this.s.players[role];
      const j = this.s.joint;
      if (!j || j.node !== p.at || p.dead) return;
      const node = this.node(j.node);
      if (node.type !== 'ledger') return;
      const L = node.ledger;
      const m = (j.lg ||= newLedger());
      if (m.over) return;
      const live = this.alive();
      const alone = live.length < 2;
      const ids = Object.keys(L.lists);
      if (a.op === 'pick') {
        const who = alone && ids.includes(a.who) ? a.who : p.charId;
        if (!L.lists[who]?.some((x) => x.id === a.id) || ledgerSolved(L, m, who, a.id)) return;
        if (m.pick[who] === a.id) delete m.pick[who]; else m.pick[who] = a.id;
        if (ids.every((k) => m.pick[k])) this.ledgerLay(node, m, live);
        return this.emit();
      }
      if (a.op === 'hint' && L.hint && m.miss >= (L.hint.after ?? 2) * (m.hints.length + 1)) {
        const i = L.pairs.findIndex((_, k) => !m.ok.includes(k) && !m.hints.includes(k));
        if (i < 0) return;
        m.hints.push(i);
        return this.emit();
      }
      if (a.op === 'skip' && L.skip && m.miss >= (L.skip.after ?? 8)) {
        m.skipped = true;
        const rest = L.pairs.map((_, k) => k).filter((k) => !m.ok.includes(k));
        m.ok.push(...rest);
        for (const r of live) this.journalLines(r, (L.skip.text || []).map((t) => fillText(t, this.s, r)));
        this.ledgerEnd(node, m, live);
        return this.emit();
      }
    },
    // 두 줄을 겹쳐 본다
    ledgerLay(node, m, live) {
      const L = node.ledger;
      const other = Object.keys(L.lists).find((k) => k !== L.first);
      const x = m.pick[L.first], y = m.pick[other];
      const i = L.pairs.findIndex((q) => q.a === x && q.b === y);
      m.pick = {};
      if (i < 0) { m.miss += 1; m.last = { ok: false, a: x, b: y, n: m.miss }; return; }
      m.ok.push(i);
      m.last = { ok: true, i, a: x, b: y };
      for (const r of live) this.journalLines(r, (L.pairs[i].text || []).map((t) => fillText(t, this.s, r)));
      if (m.ok.length >= L.pairs.length) this.ledgerEnd(node, m, live);
    },
    ledgerEnd(node, m, live) {
      const L = node.ledger;
      m.over = true;
      const i = (L.end || []).findIndex((x) => m.miss <= (x.max ?? 99));
      m.end = i;
      const end = L.end?.[i];
      if (!end) return;
      for (const f of [].concat(end.flag || [])) this.s.flags[f] = true;
      if (end.fx) for (const r of live) this.applyEffects(r, JSON.parse(JSON.stringify(end.fx)));
      for (const r of live) this.journalLines(r, (end.text || []).map((t) => fillText(t, this.s, r)));
    },
  });
}
