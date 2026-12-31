// 보정 없는 주사위 (본 게임 31챕터). 한 사람이 수를 하나 부르고, 한 사람이 던진다. 다시 굴리지 않는다. 나온 눈이 그대로 이야기에 들어간다
// node.toss = { how:{charId:글}, who:{ call:수를 부르는 캐릭터, throw:던지는 캐릭터 }, ask:{ call:글, throw:글 }, before:[부른 뒤 던지기 전의 글],
//   tiers:[{ max, text:[글], flag, fx }] (작은 수부터), hit:{ text, flag, fx } (부른 수가 나왔을 때 덧붙음), after:[글], doneLabel }
// 상태 j.ts = { call, n, tier, hit, over }. 나온 눈은 names.toss31, 부른 수는 names.call31
export const newToss = () => ({ call: null, n: null, tier: null, hit: false, over: false });

export function installToss(GameHost, { fillText }) {
  Object.assign(GameHost.prototype, {
    onToss(role, a) {
      const p = this.s.players[role], j = this.s.joint;
      if (!j || !p || j.node !== p.at || p.dead) return;
      const node = this.node(j.node);
      if (node?.type !== 'toss') return;
      const S = node.toss, t = (j.ts ||= newToss()), live = this.alive(), alone = live.length < 2;
      if (t.over) return;
      if (a.op === 'call' && (alone || p.charId === S.who.call) && Number.isInteger(a.v) && a.v >= 1 && a.v <= 20) { t.call = a.v; return this.emit(); }
      if (a.op !== 'throw' || !(alone || p.charId === S.who.throw) || t.call == null) return;
      t.n = 1 + Math.floor(Math.random() * 20);
      t.tier = S.tiers.findIndex((x) => t.n <= x.max);
      t.hit = t.n === t.call; t.over = true;
      (this.s.names ||= {}).toss31 = String(t.n);
      this.s.names.call31 = String(t.call);
      const L = [S.tiers[t.tier], t.hit ? S.hit : null].filter(Boolean);
      for (const x of L) {
        for (const f of [].concat(x.flag || [])) this.s.flags[f] = true;
        if (x.fx) for (const r of live) this.applyEffects(r, JSON.parse(JSON.stringify(x.fx)));
      }
      for (const r of live) this.journalLines(r, [...L.flatMap((x) => x.text), ...(S.after || [])].map((x) => fillText(x, this.s, r)));
      this.emit();
    },
  });
}
