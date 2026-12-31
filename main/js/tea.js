// 세 잔의 차 (본 게임 26챕터). 마주 앉은 사람의 말 가운데 어느 줄이 약한지는 한 사람만 보고, 눈이 어디를 피하는지는 다른 한 사람만 본다
// node.tea = {
//   how:{charId:글}, who:{talk:대답하는 캐릭터, seek:찾는 캐릭터}, says:[{id, t, if}] (증언. 한 번 쓰면 없어진다), places:[{id, t}],
//   cups:[{ id, title, text:[글], lines:[{id, t}], weak:줄, fit:{증언:[글]}, tell:{talk:눈길을 적은 글, seek:손버릇을 적은 글}, place:곳, found:[글] }],
//   off:[[글]…] (줄이나 증언이 어긋남), miss:[[글]…] (엉뚱한 데를 짚음), caught:[[글]…] (대답이 빗나간 사이 손이 들킴),
//   end:[{ min:흔든 수+찾은 수, flag, fx, text }], doneLabel }
// 상태 j.t = { i, pick:{line, say, place}, ok:{역할:true}, used:[], sway, piece, sus, log:[{cup, talk, seek}], over, end }. 해낸 것은 플래그 tea_<잔>_talk · tea_<잔>_seek
export const newTea = () => ({ i: 0, pick: {}, ok: {}, used: [], sway: 0, piece: 0, sus: 0, log: [], over: false, end: null });
export const teaReady = (t) => Boolean(t.pick.line && t.pick.say && t.pick.place);

export function installTea(GameHost, { meets, ctxFor, fillText }) {
  Object.assign(GameHost.prototype, {
    onTea(role, a) {
      const p = this.s.players[role], j = this.s.joint;
      if (!j || j.node !== p.at || p.dead) return;
      const node = this.node(j.node);
      if (node.type !== 'tea') return;
      const V = node.tea, t = (j.t ||= newTea());
      const cup = V.cups[t.i];
      if (t.over || !cup || a.i !== t.i) return;
      const live = this.alive(), alone = live.length < 2;
      if (a.op === 'pick') {
        const mine = a.k === 'place' ? V.who.seek : V.who.talk;
        if (!alone && p.charId !== mine) return;
        const list = a.k === 'line' ? cup.lines : a.k === 'say' ? V.says : a.k === 'place' ? V.places : null;
        const x = list?.find((o) => o.id === a.id);
        if (!x) return;
        if (a.k === 'say' && (t.used.includes(a.id) || !meets(x.if, ctxFor(this.s, role)))) return;
        if (t.pick[a.k] === a.id) delete t.pick[a.k]; else t.pick[a.k] = a.id;
        t.ok = {};
        return this.emit();
      }
      if (a.op === 'go') {
        if (!teaReady(t)) return;
        if (t.ok[role]) delete t.ok[role]; else t.ok[role] = true;
        if (live.every((r) => t.ok[r])) this.teaPour(V, t, cup, live);
        return this.emit();
      }
    },
    teaPour(V, t, cup, live) {
      const { line, say, place } = t.pick;
      const talk = line === cup.weak && Boolean(cup.fit[say]);
      const seek = place === cup.place;
      const of = (L, n) => (L?.length ? L[n % L.length] : []);
      const text = [];
      text.push(...(talk ? cup.fit[say] : of(V.off, t.i)));
      if (seek) text.push(...cup.found); else if (talk) text.push(...of(V.miss, t.i)); else { text.push(...of(V.caught, t.i)); t.sus += 1; }
      if (talk) { t.sway += 1; this.s.flags[`tea_${cup.id}_talk`] = true; }
      if (seek) { t.piece += 1; this.s.flags[`tea_${cup.id}_seek`] = true; }
      this.s.flags[`tea_say_${say}`] = true;
      t.used.push(say);
      t.log.push({ cup: t.i, talk, seek, text });
      for (const r of live) this.journalLines(r, text.map((x) => fillText(x, this.s, r)));
      t.pick = {};
      t.ok = {};
      t.i += 1;
      if (t.i < V.cups.length) return;
      t.over = true;
      t.end = V.end.findIndex((e) => t.sway + t.piece >= (e.min || 0));
      const e = V.end[t.end];
      for (const f of [].concat(e?.flag || [])) this.s.flags[f] = true;
      if (e?.fx) for (const r of live) this.applyEffects(r, JSON.parse(JSON.stringify(e.fx)));
      for (const r of live) this.journalLines(r, (e?.text || []).map((x) => fillText(x, this.s, r)));
    },
  });
}
