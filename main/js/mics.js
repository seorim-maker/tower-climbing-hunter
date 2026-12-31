// 두 개의 마이크: 일곱 도시가 듣는다 (본 게임 22챕터)
// node.mics = {
//   how:{charId:글}, tags:{태그:보이는 낱말}, need:불이 켜지는 눈금, max, match:맞게 대답했을 때, miss:대답이 없을 때,
//   cities:[{id,name,start,ear:그 도시의 목소리가 들리는 charId}],
//   open:{charId:[{id,way:'hide'|'part'|'all',label,hint,text:[글],fx:{도시:수}}]},   첫 라운드: 무엇을 말할 것인가
//   asks:[[{city,tag,q:글}…]…],                                                       그다음 라운드마다 도시 몇이 묻는다
//   lines:[{id,by,tag,if,src:출처의 도시,label,text:[글],fx}],
//   boost:[{if:조건(플래그만), city, n, text}],                                     앞서 한 일 덕에 처음부터 조금 밝은 도시
//   prefix:불이 켜진 도시마다 켜는 플래그 앞머리, ways:{charId:플래그 앞머리}, end:[{min:켜진 수, flag, text:[글]}] }
// 상태 j.m = { t, mood, pick:{role:줄}, used:[줄], way:{charId}, log:[{t,rows:[{who,label,text}],move:{도시:수},missed:[도시]}], over, lit:[도시] }
export function newMics(node, ok = () => false) {
  const M = node.mics;
  const up = (M.boost || []).filter((x) => ok(x.if));
  return { boost: up.map((x) => x.text).filter(Boolean), t: 0, mood: Object.fromEntries(M.cities.map((c) => [c.id, Math.min(M.max ?? 6, (c.start || 0) + up.filter((x) => x.city === c.id).reduce((a, x) => a + x.n, 0))])), pick: {}, used: [], way: {}, log: [], over: false, lit: [] };
}
// 지금 내가 고를 수 있는 말
export function micsLines(M, m, charId, ok, alone = false) {
  if (m.t === 0) return M.open[charId] || [];
  const all = M.lines.filter((l) => (l.by === charId || alone) && ok(l.if));
  const left = all.filter((l) => !m.used.includes(l.id));
  return left.length ? left : all; // 할 말을 다 했으면 했던 말을 한 번 더 할 수 있다 (막히지 않게)
}
export function micsAsks(M, m) { return m.t > 0 ? M.asks[m.t - 1] || [] : []; }

export function installMics(GameHost, { meets, ctxFor, fillText }) {
  Object.assign(GameHost.prototype, {
    onMics(role, a) {
      const p = this.s.players[role];
      const j = this.s.joint;
      if (!j || j.node !== p.at || p.dead) return;
      const node = this.node(j.node);
      if (node.type !== 'mics') return;
      const M = node.mics;
      const m = (j.m ||= newMics(node, (c) => meets(c, ctxFor(this.s, role))));
      if (m.over) return;
      const live = this.alive();
      if (a.op === 'back') { delete m.pick[role]; return this.emit(); }
      if (a.op !== 'say') return;
      const ctx = ctxFor(this.s, role);
      const mine = micsLines(M, m, p.charId, (c) => meets(c, ctx), live.length < 2);
      if (!mine.some((l) => l.id === a.line)) return;
      m.pick[role] = a.line;
      if (!live.every((r) => m.pick[r])) return this.emit();
      this.micsResolve(node, m, live);
      return this.emit();
    },
    micsResolve(node, m, live) {
      const M = node.mics;
      const rows = [], move = {};
      const add = (c, n) => { if (n && m.mood[c] != null) move[c] = (move[c] || 0) + n; };
      const asks = micsAsks(M, m).map((q) => ({ ...q, hit: 0 }));
      for (const r of live) {
        const id = m.pick[r];
        const who = this.s.players[r].charId;
        const l = m.t === 0 ? M.open[who].find((x) => x.id === id) : M.lines.find((x) => x.id === id);
        rows.push({ who, label: l.label, text: l.text });
        for (const [c, n] of Object.entries(l.fx || {})) add(c, n);
        if (m.t === 0) { m.way[who] = l.way; if (M.ways?.[who]) this.s.flags[`${M.ways[who]}${l.way}`] = true; continue; }
        m.used.push(l.id);
        for (const q of asks) if (q.tag === l.tag) q.hit += 1;
        // 출처를 댄다: 이름까지 밝히면 더 크게 들리지만 그 사람이 곤란해질 수 있다
        if (l.src) { const named = m.way[who] === 'all'; add(l.src, named ? 2 : 1); this.s.flags[named ? 'src_named' : 'src_kept'] = true; }
        if (l.flag) this.s.flags[l.flag] = true;
      }
      const missed = [];
      for (const q of asks) { if (q.hit) add(q.city, (M.match ?? 2) + (q.hit > 1 ? 1 : 0)); else { add(q.city, M.miss ?? -1); missed.push(q.city); } }
      const real = {};
      for (const [c, n] of Object.entries(move)) { const v = Math.max(0, Math.min(M.max ?? 6, m.mood[c] + n)); real[c] = v - m.mood[c]; m.mood[c] = v; }
      m.log.push({ t: m.t, rows, move: real, missed });
      for (const r of live) this.journalLines(r, rows.flatMap((x) => x.text).map((t) => fillText(t, this.s, r)));
      m.pick = {};
      m.t += 1;
      if (m.t > M.asks.length) {
        m.over = true;
        m.lit = M.cities.filter((c) => m.mood[c.id] >= M.need).map((c) => c.id);
        for (const c of m.lit) this.s.flags[`${M.prefix || 'ans_'}${c}`] = true;
        const ways = Object.values(m.way);
        this.s.flags[ways.every((w) => w === 'all') ? 'truth_full' : ways.every((w) => w === 'hide') ? 'truth_hid' : 'truth_part'] = true;
        const e = (M.end || []).find((x) => m.lit.length >= (x.min || 0));
        if (e) {
          for (const f of [].concat(e.flag || [])) this.s.flags[f] = true;
          if (e.fx) for (const r of live) this.applyEffects(r, JSON.parse(JSON.stringify(e.fx)));
          for (const r of live) this.journalLines(r, (e.text || []).map((t) => fillText(t, this.s, r)));
        }
      }
    },
  });
}
