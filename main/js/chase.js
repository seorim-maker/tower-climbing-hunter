// 술래잡기: 한 사람은 녹음되는 무전으로 그물을 치고, 한 사람은 그 무전을 엿들으며 빠져나간다 (본 게임 18챕터)
// node.chase = {
//   hunter:'taeha', runner:'hanryeong', how:{charId:글}, excuses:n,
//   lanes:[{id,label,sub}], doubt:{label,tip,start,max,starts:[{if,n}]}, net:{…}, words:{길:[그대로 읽히는 낱말]}, banned:[낱말],
//   styles:[{id,label,desc,doubt,net,mp,hitHp,good}],
//   turns:[{clock, place, text:{charId:[글]}, sight:길, fold:길, codes:{길:[보기]}, good:{label,text},
//           res:{hit:{charId:[글]}, fold:{…}, open:{…}}, show:글, help:글}],
//   say:{plain:글, banned:글, blind:글, lost:글}, end:[{sync,maxSync,good,net,doubt,flag,fx}] }
// 순서: hunter가 길 하나와 무전 한 줄을 정한다(order) → runner가 길과 걸음을 고른다(run) → 함께 결과를 본다
const clone = (x) => JSON.parse(JSON.stringify(x));
const start = (g, ctx, meets) => (g.starts || []).filter((x) => meets(x.if, ctx)).reduce((a, x) => a + x.n, g.start || 0);

export function newChase(node, ctx, meets) {
  const C = node.chase;
  const lim = (g) => Math.max(0, Math.min(g.max - 1, start(g, ctx, meets)));
  return { t: 1, max: C.turns.length, stage: 'order', doubt: lim(C.doubt), net: lim(C.net), sync: 0, good: 0, excuses: C.excuses ?? 2, order: null, lost: false, log: [], over: false, busy: false };
}

// 무전이 그대로 읽히는가: 길 이름이 들어 있으면 듣는 사람이 다 안다. 금지된 낱말은 더 나쁘다
export function readRadio(C, lane, text) {
  const t = String(text || '').replace(/\s+/g, '');
  const banned = (C.banned || []).find((w) => t.includes(w));
  if (banned) return { kind: 'banned', word: banned };
  const plain = (C.words?.[lane] || []).find((w) => t.includes(w));
  return plain ? { kind: 'plain', word: plain } : { kind: 'ok' };
}

export function installChase(GameHost, { meets, ctxUnion, fillText }) {
  Object.assign(GameHost.prototype, {
    chaseOf(j, node) {
      return (j.c ||= newChase(node, ctxUnion(this.s), meets));
    },

    onChase(role, a) {
      const p = this.s.players[role];
      const j = this.s.joint;
      if (!j || j.node !== p.at || p.dead) return;
      const node = this.node(j.node);
      if (node.type !== 'chase') return;
      const C = node.chase;
      const c = this.chaseOf(j, node);
      if (c.over || c.busy) return;
      const alone = this.alive().length < 2;
      const turn = C.turns[c.t - 1];
      const isLane = (id) => C.lanes.some((l) => l.id === id);
      if (a.op === 'order') {
        if (c.stage !== 'order' || (p.charId !== C.hunter && !alone)) return;
        const lane = c.lost ? turn.sight : a.lane;
        if (!isLane(lane)) return;
        const text = String(a.text || '').replace(/\s+/g, ' ').trim().slice(0, 40) || '…이상.';
        const read = readRadio(C, lane, text);
        const excuse = !c.lost && lane !== turn.sight && a.excuse && c.excuses > 0;
        if (excuse) c.excuses -= 1;
        const notes = [];
        let d = 0;
        if (read.kind === 'plain') { d += 1; notes.push(C.say.plain); }
        if (read.kind === 'banned') { d += 2; notes.push(C.say.banned); }
        if (lane !== turn.sight && !excuse) { d += 1; notes.push(C.say.blind); }
        c.order = { lane, text, excuse: Boolean(excuse), d, notes: notes.filter(Boolean) };
        this.chaseAdd(C, c, d, 0);
        c.stage = 'run';
        this.journal(role, { k: 'choice', t: `무전: “${text}”` });
        return this.emit();
      }
      if (a.op === 'run') {
        if (c.stage !== 'run' || (p.charId !== C.runner && !alone)) return;
        const style = C.styles.find((x) => x.id === a.style) || C.styles[0];
        if (!isLane(a.lane)) return;
        const kind = a.lane === c.order.lane ? 'hit' : a.lane === turn.fold ? 'fold' : 'open';
        const base = { hit: { doubt: -1, net: 1 }, fold: { doubt: 0, net: 1 }, open: { doubt: 1, net: 0 } }[kind];
        if (kind === 'open') c.sync += 1;
        if (style.good) c.good += 1;
        const before = { doubt: c.doubt, net: c.net };
        this.chaseAdd(C, c, base.doubt + (style.doubt || 0), base.net + (style.net || 0));
        const fx = {};
        if (kind === 'hit') fx.hp = style.hitHp ?? C.hitHp ?? -12;
        if (kind === 'fold') fx.mp = C.foldMp ?? -4;
        if (style.mp) fx.mp = (fx.mp || 0) + style.mp;
        if (Object.keys(fx).length) this.applyEffects(role, fx);
        const e = { t: c.t, lane: a.lane, sent: c.order.lane, radio: c.order.text, notes: c.order.notes, kind, style: style.id, styleLabel: style.good ? turn.good?.label || style.label : style.label,
          d: c.doubt - before.doubt + c.order.d, n: c.net - before.net, fx };
        c.log.push(e);
        for (const r of this.alive()) {
          const id = this.s.players[r].charId;
          const name = (x) => C.lanes.find((l) => l.id === x)?.label || x;
          this.journal(r, { k: 'choice', t: id === C.runner ? `${turn.place}: ${name(a.lane)} · ${e.styleLabel}` : `${turn.place}: ${name(c.order.lane)}(으)로 보냈다` });
          this.journalLines(r, chaseLines(C, e, id).map((t) => fillText(t, this.s, r)));
        }
        c.order = null;
        c.stage = 'order';
        c.t += 1;
        if (c.doubt >= C.doubt.max && !c.lost) c.lost = c.t - 1;
        if (c.net >= C.net.max || c.t > c.max) this.chaseEnd(C, c);
        return this.emit();
      }
    },

    chaseAdd(C, c, d, n) {
      c.doubt = Math.max(0, Math.min(C.doubt.max, c.doubt + d));
      c.net = Math.max(0, Math.min(C.net.max, c.net + n));
    },

    chaseEnd(C, c) {
      c.over = true;
      for (const x of C.end || []) {
        const ok = (x.sync == null || c.sync >= x.sync) && (x.maxSync == null || c.sync <= x.maxSync) && (x.good == null || c.good >= x.good)
          && (x.net == null || c.net >= x.net) && (x.doubt == null || c.doubt >= x.doubt) && (!x.clean || (c.net < C.net.max && c.doubt < C.doubt.max));
        if (!ok) continue;
        for (const fl of [].concat(x.flag || [])) this.s.flags[fl] = true;
        if (x.fx) for (const r of this.alive()) { const f = x.fx[this.s.players[r].charId] || (x.fx.taeha || x.fx.hanryeong ? null : x.fx); if (f) this.applyEffects(r, clone(f)); }
      }
    },
  });
}

// 한 턴의 결과 글: 자기 자리에서 본 것만
export function chaseLines(C, e, charId) {
  const turn = C.turns[e.t - 1];
  const out = [...(turn.res[e.kind]?.[charId] || [])];
  const s = e.style === 'swift' ? null : turn[e.style];
  if (s?.[charId]) out.push(...[].concat(s[charId]));
  return out;
}
