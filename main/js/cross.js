// 두 집의 신문: 가로 열쇠는 한 사람의 신문에만, 세로 열쇠는 다른 사람의 신문에만 남아 있다. 칸은 함께 채운다 (본 게임 29챕터)
// node.cross = { title, w, h, who:{a:charId(가로), d:charId(세로)}, words:[{id, no, dir:'a'|'d', x, y, a:답, clue:글, note:맞힌 뒤에 보이는 글}],
//   peek:{ mp }, end:[{ max: 틀리고 들춘 수, flag, fx, text }], goLabel, doneLabel }
// 상태 j.cx = { got:{낱말:역할}, open:{'x,y':true}, miss, peeks, last:{id, text, ok, by}, over, end }
export const newCross = () => ({ got: {}, open: {}, miss: 0, peeks: 0, last: null, over: false, end: null });
export const crossCells = (w) => [...w.a].map((c, i) => ({ c, x: w.x + (w.dir === 'a' ? i : 0), y: w.y + (w.dir === 'd' ? i : 0) }));
const plain = (t) => String(t || '').replace(/[^\p{L}\p{N}]/gu, '');
// 지금 읽을 수 있는 칸: { 'x,y': 글자 }
export function crossOpen(D, t) {
  const out = {};
  for (const w of D.words) for (const c of crossCells(w)) { const k = `${c.x},${c.y}`; if (t.got[w.id] || t.open[k]) out[k] = c.c; }
  return out;
}

export function installCross(GameHost, { fillText }) {
  Object.assign(GameHost.prototype, {
    onCross(role, a) {
      const p = this.s.players[role], j = this.s.joint;
      if (!j || j.node !== p.at || p.dead) return;
      const node = this.node(j.node);
      if (node.type !== 'cross') return;
      const D = node.cross, t = (j.cx ||= newCross());
      const w = D.words.find((x) => x.id === a.id);
      if (t.over || !w || t.got[w.id]) return;
      if (a.op === 'peek') {
        const cost = D.peek?.mp ?? 5, seen = crossOpen(D, t);
        const hid = crossCells(w).filter((c) => !seen[`${c.x},${c.y}`]);
        if (!hid.length || p.mp < cost) return;
        p.mp -= cost;
        t.peeks += 1;
        const c = hid[Math.floor(Math.random() * hid.length)];
        t.open[`${c.x},${c.y}`] = true;
        t.last = { id: w.id, peek: true, by: role };
      } else if (a.op === 'put') {
        const text = plain(a.text).slice(0, 12);
        if (!text) return;
        const ok = text === plain(w.a);
        t.last = { id: w.id, text, ok, by: role };
        if (!ok) t.miss += 1;
        else { t.got[w.id] = role; if (w.note) for (const r of this.alive()) this.journalLines(r, [fillText(w.note, this.s, r)]); }
      } else return;
      // 글자가 다 드러난 낱말은 저절로 채워진다
      const seen = crossOpen(D, t);
      for (const x of D.words) if (!t.got[x.id] && crossCells(x).every((c) => seen[`${c.x},${c.y}`])) { t.got[x.id] = role; if (x.note) for (const r of this.alive()) this.journalLines(r, [fillText(x.note, this.s, r)]); }
      if (D.words.every((x) => t.got[x.id])) {
        t.over = true;
        const bad = t.miss + t.peeks;
        t.end = D.end.findIndex((e) => bad <= (e.max ?? 999));
        const e = D.end[t.end];
        for (const f of [].concat(e?.flag || [])) this.s.flags[f] = true;
        for (const r of this.alive()) { if (e?.fx) this.applyEffects(r, JSON.parse(JSON.stringify(e.fx))); this.journalLines(r, (e?.text || []).map((x) => fillText(x, this.s, r))); }
      }
      return this.emit();
    },
  });
}
