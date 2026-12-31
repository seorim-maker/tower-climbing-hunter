// 기록 맞추기: 번진 기록 네 줄에 물건을 하나씩 끼우고 일어난 차례대로 놓는다 (본 게임 21챕터)
// node.relic = {
//   how:{charId:글}, items:[{id,by,name,look:글,more:[{if,text}]}],
//   lines:[{id,fit:정답 물건,reads:{charId:글}}], 글 안의 [ ]가 빈칸. reads에 없는 사람에게는 번져 보인다
//   answer:[줄 id를 차례대로], start:[처음 놓인 순서], mark:몇 번 틀리면 맞은 줄을 알려 주나, skip:몇 번 틀리면 그냥 이어 읽을 수 있나,
//   say:{miss:[글…], mark:글, skip:글}, solved:{줄:[글]}, all:[글], end:[{max:틀린 횟수, flag, fx}] }
// 상태 j.r = { order, put:{줄:물건}, ready:{role}, tries, log:[{items,order}], right:[줄], over }
const clone = (x) => JSON.parse(JSON.stringify(x));

export function newRelic(node) {
  const R = node.relic;
  return { order: [...(R.start || R.lines.map((l) => l.id))], put: {}, ready: {}, tries: 0, log: [], right: [], over: false, skipped: false };
}
const itemOk = (R, r, id) => r.put[id] === R.lines.find((l) => l.id === id).fit;
const spotOk = (R, r, id) => r.order.indexOf(id) === R.answer.indexOf(id);
// 물건에서 내가 읽는 글
export function relicLook(it, ctx, meets) { return [it.look, ...(it.more || []).filter((m) => meets(m.if, ctx)).map((m) => m.text)]; }

export function installRelic(GameHost, { meets, ctxUnion, fillText }) {
  Object.assign(GameHost.prototype, {
    relicOf(j, node) { return (j.r ||= newRelic(node)); },
    onRelic(role, a) {
      const p = this.s.players[role];
      const j = this.s.joint;
      if (!j || j.node !== p.at || p.dead) return;
      const node = this.node(j.node);
      if (node.type !== 'relic') return;
      const R = node.relic;
      const r = this.relicOf(j, node);
      if (r.over) return;
      const alone = this.alive().length < 2;
      const line = R.lines.find((l) => l.id === a.line);
      const locked = (id) => r.right.includes(id);
      if (a.op === 'move') {
        if (!line || locked(line.id)) return;
        const free = r.order.filter((id) => !locked(id)); // 맞은 줄은 제자리에 두고 나머지끼리만 자리를 바꾼다
        const i = free.indexOf(line.id), k = i + (a.dir < 0 ? -1 : 1);
        if (k < 0 || k >= free.length) return;
        const x = r.order.indexOf(free[i]), y = r.order.indexOf(free[k]);
        [r.order[x], r.order[y]] = [r.order[y], r.order[x]];
        r.ready = {};
        return this.emit();
      }
      if (a.op === 'put') {
        const it = R.items.find((x) => x.id === a.item);
        if (!it || !line || (it.by !== p.charId && !alone)) return;
        if (locked(line.id) || Object.entries(r.put).some(([l, i]) => i === it.id && locked(l))) return;
        const had = r.put[line.id] === it.id;
        for (const k of Object.keys(r.put)) if (r.put[k] === it.id) delete r.put[k];
        if (!had) r.put[line.id] = it.id;
        r.ready = {};
        return this.emit();
      }
      if (a.op === 'check') {
        if (Object.keys(r.put).length < R.lines.length) return;
        r.ready[role] = !r.ready[role];
        if (!this.alive().every((x) => r.ready[x])) return this.emit();
        r.ready = {};
        const items = R.lines.filter((l) => itemOk(R, r, l.id)).length;
        const order = R.lines.filter((l) => spotOk(R, r, l.id)).length;
        if (items === R.lines.length && order === R.lines.length) { this.relicEnd(R, r, node); return this.emit(); }
        r.tries += 1;
        r.log.push({ items, order, text: R.say?.miss?.[(r.tries - 1) % R.say.miss.length] || '' });
        if (r.tries >= (R.mark ?? 2)) r.right = R.lines.filter((l) => itemOk(R, r, l.id) && spotOk(R, r, l.id)).map((l) => l.id);
        return this.emit();
      }
      if (a.op === 'skip') {
        if (r.tries < (R.skip ?? 4)) return;
        r.skipped = true;
        r.order = [...R.answer];
        for (const l of R.lines) r.put[l.id] = l.fit;
        this.relicEnd(R, r, node);
        return this.emit();
      }
    },
    relicEnd(R, r) {
      r.over = true;
      r.right = [...R.answer];
      for (const role of this.alive()) this.journalLines(role, [...R.answer.flatMap((id) => R.solved?.[id] || []), ...(R.all || [])].map((t) => fillText(t, this.s, role)));
      for (const x of R.end || []) {
        if (r.skipped && !x.skip) continue;
        if (x.max != null && r.tries > x.max) continue;
        for (const fl of [].concat(x.flag || [])) this.s.flags[fl] = true;
        if (x.fx) for (const role of this.alive()) { const f = x.fx[this.s.players[role].charId] || (x.fx.taeha || x.fx.hanryeong ? null : x.fx); if (f) this.applyEffects(role, clone(f)); }
        break;
      }
    },
  });
}
