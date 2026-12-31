// 증언과 서기: 상대가 한 일이 라운드마다 하나씩 지워진다. 한 사람이 본 것은 다른 한 사람이 적어야 남는다 (본 게임 26챕터). battle.js가 def.rec을 보면 켠다
// def.rec = { word:'기록', max, tellLabel, kinds:{ 종류:{ label, ask, opts:[{id,t}] } }, seq:[{ see:{캐릭터:종류}, fake:캐릭터|null, tell:{캐릭터:'…{v}…'} }],
//   cut:[기록 구간마다 상대가 받는 피해 비율], gain:{two,one}, stages:[{ at, text:[글] }], text:{ told, two, one, none, open … [[글]…] }, full:{ flag, text:[글] } }
// 상태 b.rec = { n, max, i, cur:{seen:{캐릭터:{k,v}}, told:{캐릭터:true}}, prev:{seen, told, fake:{캐릭터:거짓 값}}|null, fill:{캐릭터:값}, right, stage }
// fill[캐릭터]는 그 캐릭터가 적은 것(= 상대가 본 것). 혼자 남으면 제가 본 것을 제가 적는다
const pickOf = (list) => list[Math.floor(Math.random() * list.length)];

export function newRec(R) {
  const r = { word: R.word || '기록', max: R.max ?? 12, n: 0, i: 0, cur: null, prev: null, fill: {}, right: 0, stage: 0, last: null, tell: R.tellLabel || '본 것을 말해 둔다', kinds: R.kinds, cut: R.cut || [] };
  r.cur = traceOf(R, 0);
  return r;
}
function traceOf(R, i) {
  const q = R.seq[i % R.seq.length];
  const seen = {}, fake = {};
  for (const [c, k] of Object.entries(q.see)) {
    const o = R.kinds[k].opts, v = pickOf(o).id;
    seen[c] = { k, v };
    if (q.fake === c || q.fake === 'both') fake[c] = pickOf(o.filter((x) => x.id !== v)).id;
  }
  return { seen, fake, told: {} };
}
export const recWord = (rec, k, v) => rec.kinds[k].opts.find((o) => o.id === v)?.t || '';
export const recCut = (rec, D) => { const C = D?.cut || []; if (!C.length) return 1; return C[Math.min(C.length - 1, Math.floor((rec.n / rec.max) * C.length))]; };
// 누구의 것을 적나: 둘이면 상대가 본 것, 혼자면 제가 본 것
export const recOf = (rec, cid, alone) => alone ? cid : Object.keys(rec.prev?.seen || {}).find((c) => c !== cid) || cid;

export function installRec(Battle) {
  Object.assign(Battle.prototype, {
    recSay(key, me) {
      const L = [].concat(this.def.rec?.text?.[key] || []);
      if (!L.length) return;
      const r = this.b.rec;
      const said = ((r.said ||= {})[key] = (r.said[key] || 0) + 1);
      const t = (Array.isArray(L[0]) ? L[(said - 1) % L.length] : L).map((x) => String(x).replaceAll('{me}', me?.name || ''));
      for (const x of t) this.desc(x);
      this.narrate(t);
    },
    recAct(role, a) {
      const b = this.b, r = b?.rec, u = this.unit(role);
      if (!r || b.step !== 'declare' || !u || u.dead) return;
      const y = this.partnerOf(u);
      if (a.how === 'tell') {
        const s = r.cur?.seen[u.charId];
        if (!s || r.cur.told[u.charId] || !y || y.dead) return;
        r.cur.told[u.charId] = true;
        if ((r.said?.told || 0) < 2) this.recSay('told', u);
        this.mark(`${u.name}이(가) 말해 둔다: ${r.kinds[s.k].label} 「${recWord(r, s.k, s.v)}」`);
        return this.host.emit();
      }
      if (a.how === 'fill') {
        if (!r.prev) return;
        const c = recOf(r, u.charId, !y || y.dead), s = r.prev.seen[c];
        if (!s || !r.kinds[s.k].opts.some((o) => o.id === a.v)) return;
        if (r.fill[u.charId] === a.v) delete r.fill[u.charId]; else r.fill[u.charId] = a.v;
        return this.host.emit();
      }
    },
    // 선언이 다 모이면: 지워진 라운드를 두 사람이 바르게 적었나
    recOpen() {
      const b = this.b, r = b.rec, D = this.def.rec;
      if (!r.prev) return;
      const us = this.livingPlayers();
      if (!us.length) return;
      const alone = us.length < 2;
      const got = us.map((u) => { const c = recOf(r, u.charId, alone); return { u, c, ok: r.fill[u.charId] === r.prev.seen[c].v, blank: r.fill[u.charId] == null }; });
      const n = got.filter((x) => x.ok).length;
      for (const g of got) { const s = r.prev.seen[g.c]; this.line(`${g.u.name}이(가) 적는다: ${r.kinds[s.k].label} ${g.blank ? '(빈칸)' : `「${recWord(r, s.k, r.fill[g.u.charId])}」`} ${g.ok ? '○' : `✕ 사실은 「${recWord(r, s.k, s.v)}」`}`); }
      const all = n === got.length;
      const add = all ? (alone ? 1 : D.gain?.two ?? 2) : n ? D.gain?.one ?? 1 : 0;
      r.last = all ? 'two' : n ? 'one' : 'none';
      r.right += n;
      if (all) this.gauge('rec:two');
      if (add) { r.n = Math.min(r.max, r.n + add); this.mark(`${r.word} +${add} → ${r.n}/${r.max}`); }
      this.recSay(r.last);
      if (r.last === 'none') this.rollErase(true);
      if (all && b.erased?.length) { const e = b.erased[b.erased.length - 1]; this.restoreErased([e]); this.line(`→ 적어 둔 덕에 돌아온다: ${e.name}의 ${e.label}`); }
      const st = (D.stages || [])[r.stage];
      if (st && r.n >= st.at) { r.stage += 1; for (const x of st.text) this.desc(x); this.narrate(st.text); if (st.veil) this.cutVeil(st.veil, us[0]); if (st.stun) { const boss = this.unit('boss'); if (boss && !boss.dead) boss.status.stun = Math.max(boss.status.stun || 0, 1); } }
      if (r.n >= r.max && D.full && !b.over) {
        for (const f of [].concat(D.full.flag || [])) this.host.s.flags[f] = true;
        b.over = 'win';
        for (const m of this.living('enemy')) m.dead = true;
        for (const x of D.full.text) this.desc(x);
        this.narrate(D.full.text);
      }
    },
    // 카드·동료: 기록을 보태거나, 지금 본 것을 둘 다 들리게 하거나
    recFx(fx) {
      const r = this.b.rec, D = this.def.rec;
      if (fx.rec) { const top = r.max - 1; r.n = Math.max(0, Math.min(Math.max(top, r.n), r.n + fx.rec)); this.line(`→ ${r.word} ${fx.rec > 0 ? '+' : ''}${fx.rec} → ${r.n}/${r.max}`); }
      if (fx.recTold && r.cur) { for (const c of Object.keys(r.cur.seen)) r.cur.told[c] = true; this.line('→ 이번 라운드의 일이 둘 다에게 보인다. 다음 라운드에도 안 지워진다'); }
      if (D && fx.recTrue && r.prev) { r.prev.fake = {}; this.line('→ 흐려진 기억이 바로 선다'); }
    },
    recTick() {
      const b = this.b, r = b.rec, D = this.def.rec;
      r.prev = r.cur;
      r.i += 1;
      r.cur = traceOf(D, r.i);
      r.fill = {};
      if (r.i === 1) this.recSay('open');
      this.line('▣ 방금 라운드의 일이 하얗게 지워진다. 말해 둔 것만 남았다');
    },
  });
}
