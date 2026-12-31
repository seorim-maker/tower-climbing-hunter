// 두 사람이 적은 책 읽기 (본 게임 32챕터). 여태 두 사람이 직접 적은 글이 한 줄씩 나온다.
// 책을 든 사람은 옆 사람이 적은 글을 보고 소리 내어 읽어 준다. 적은 사람은 글은 못 보고, 그 글을 어디서 적었는지 자리를 고른다. 둘이 번갈아 한다
// node.pages = { how:{ read:글, wrote:글 }, max:쪽 수, src:[{ key:이름표 열쇠, ch, at:자리 이름 | {charId:글}, note:[맞힌 뒤에 보이는 글] | {charId:[글]} }] (중요한 것부터),
//   ok:[[글]…], no:[[글]…], end:[{ min:맞힌 수, flag, fx, text }], none:[글](적은 글이 없을 때), doneLabel }
// 상태 j.pg = { list:[{ key, by, opts:[key…] }], i, log:[{ i, pick, ok }], shown, hit, over, end }
const rand = (n) => Math.floor(Math.random() * n);
const shuffled = (L) => { const a = [...L]; for (let i = a.length - 1; i > 0; i--) { const k = rand(i + 1); [a[i], a[k]] = [a[k], a[i]]; } return a; };
export const by = (v, c) => (v && typeof v === 'object' && !Array.isArray(v) ? v[c] : v);
export function newPages(node, names, chars) {
  const D = node.pages, N = names || {}, max = D.max || 8, own = {};
  for (const c of chars) own[c] = D.src.filter((x) => (N[`${x.key}_${c}`] || '').trim().length > 1 && by(x.at, c)).slice(0, Math.ceil(max / chars.length)).sort((a, b) => a.ch - b.ch);
  const list = [];
  for (let i = 0; i < max; i++) for (const c of chars) {
    const x = own[c][i];
    if (!x || list.length >= max) continue;
    const near = shuffled(D.src.filter((y) => y.key !== x.key && by(y.at, c) && by(y.at, c) !== by(x.at, c))).slice(0, 2).map((y) => y.key);
    list.push({ key: x.key, by: c, opts: shuffled([x.key, ...near]) });
  }
  return { list, i: 0, log: [], shown: false, hit: 0, over: !list.length, end: null };
}

export function installPages(GameHost, { fillText }) {
  Object.assign(GameHost.prototype, {
    onPages(role, a) {
      const p = this.s.players[role], j = this.s.joint;
      if (!j || !p || j.node !== p.at || p.dead) return;
      const node = this.node(j.node);
      if (node?.type !== 'pages') return;
      const D = node.pages, live = this.alive(), m = (j.pg ||= newPages(node, this.s.names, live.map((r) => this.s.players[r].charId))), q = m.list[m.i];
      if (m.over) return;
      if (a.i !== m.i) return;
      if (a.op === 'pick' && !m.shown && (live.length < 2 || p.charId === q.by) && q.opts.includes(a.v)) {
        const ok = a.v === q.key, src = D.src.find((x) => x.key === q.key);
        m.log.push({ i: m.i, pick: a.v, ok }); m.shown = true; if (ok) m.hit += 1;
        const who = live.map((r) => this.s.players[r]).find((x) => x.charId === q.by)?.char.name || '';
        for (const r of live) this.journalLines(r, [`${who}의 글. ‘${this.s.names[`${q.key}_${q.by}`]}’ ${by(src.at, q.by)}.`]);
        return this.emit();
      }
      if (a.op === 'turn' && m.shown) {
        m.shown = false; m.i += 1;
        if (m.i >= m.list.length) {
          m.over = true;
          m.end = D.end.findIndex((e) => m.hit >= (e.min ?? 0));
          const e = D.end[m.end];
          for (const f of [].concat(e?.flag || [])) this.s.flags[f] = true;
          if (e?.fx) for (const r of live) this.applyEffects(r, JSON.parse(JSON.stringify(e.fx)));
          for (const r of live) this.journalLines(r, (e?.text || []).map((x) => fillText(x, this.s, r)));
        }
        return this.emit();
      }
    },
  });
}
