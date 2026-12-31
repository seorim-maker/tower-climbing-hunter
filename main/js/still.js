// 멈춘 땅: 한 사람의 둘레에서만 시간이 흐른다 (본 게임 23챕터). battle.js가 def.still을 보면 켠다
// def.still = { who:캐릭터, r:몇 칸 안까지 흐르나, name:{live:'흐르는 칸', still:'멈춘 칸'}, people:[사람들이 서 있는 칸], peopleWord,
//   grow: 멈춘 라운드마다 커지는 배율, max: 배율의 끝(더하는 값), cap: 쌓일 수 있는 피해(최대 체력 비율),
//   tell: 멈춰 있을 때의 예고, yawn: 갓 깨어나 아무것도 못 할 때,
//   freeze|wake|hold|release|full|crowd:[[글]…] }
// 상태 b.still = { who, r, swing: 쳐들다 멎은 행동, people, names }. 적마다 st(멈춤), bank(쌓인 피해), bankVeil, stN(멈춘 라운드 수)
export function newStill(D) {
  return { who: D.who, r: D.r ?? 1, swing: null, people: D.people || [], peopleWord: D.peopleWord || '', names: { live: D.name?.live || '흐르는 칸', still: D.name?.still || '멈춘 칸' }, grow: D.grow ?? 0.15, max: D.max ?? 0.6 };
}
// 지금 깨우면 쌓인 피해에 곱해지는 값
export const stillMul = (S, u) => 1 + Math.min(S.max, S.grow * (u.stN || 0));

export function installStill(Battle) {
  Object.assign(Battle.prototype, {
    stillSay(key, u) {
      const L = [].concat(this.def.still?.[key] || []);
      if (!L.length) return;
      const S = this.b.still;
      const said = ((S.said ||= {})[key] = (S.said[key] || 0) + 1);
      const t = (Array.isArray(L[0]) ? L[(said - 1) % L.length] : L).map((x) => String(x).replaceAll('{foe}', this.nm(u)));
      for (const x of t) this.desc(x);
      this.narrate(t);
    },
    // 시간이 닿지 않는 자리에 있는가
    isStill(u) {
      const S = this.b?.still;
      if (!S || !u || u.side !== 'enemy' || u.kind === 'object') return false;
      const w = this.b.units.find((x) => x.charId === S.who);
      if (!w || w.dead) return false;
      return Math.abs(w.zone - u.zone) > S.r;
    },
    // 누가 움직였으면 멈춘 것과 흐르는 것을 다시 본다
    stillCheck() {
      const b = this.b, S = b.still;
      if (!S) return;
      for (const u of b.units) {
        if (u.side !== 'enemy' || u.kind === 'object' || u.dead) continue;
        const now = this.isStill(u);
        if (u.st === undefined) { u.st = now; u.bank = 0; u.bankVeil = 0; u.stN = 0; continue; }
        if (u.st === now) continue;
        u.st = now;
        if (now) {
          u.stN = 0;
          if (u.kind === 'boss') this.stillSay('freeze', u);
          this.line(`◌ ${this.nm(u)}: 시간이 닿지 않는다. 멈췄다.`);
          this.pop(u, '멈춤', 'buff');
        } else this.stillWake(u);
      }
    },
    // 멈춘 것을 치면 칼자국만 쌓인다
    stillBank(u, dmg) {
      const cap = Math.round(u.maxHp * (this.def.still.cap ?? 0.28));
      const add = Math.max(0, Math.min(cap - (u.bank || 0), dmg));
      u.bank = (u.bank || 0) + add;
      this.pop(u, add ? `쌓임 ${add}` : '더 못 쌓음', add ? 'buff' : 'miss');
      if (!add) this.stillSay('full', u);
      this.line(`◌ ${this.nm(u)}은(는) 멈춰 있다. 쌓인 피해 ${u.bank}${add < dmg ? ` (더는 안 쌓인다. 시간이 닿아야 한다)` : ''}`);
      return add;
    },
    stillWake(u) {
      const S = this.b.still;
      const mul = stillMul(S, u);
      const all = Math.round((u.bank || 0) * mul), cut = u.bankVeil || 0;
      u.bank = 0; u.bankVeil = 0; u.stN = 0;
      if (u.kind === 'boss') this.stillSay('wake', u);
      this.pop(u, '깨어남', 'crit');
      this.mark(`● ${this.nm(u)}에게 시간이 닿았다.${all ? ` 쌓였던 피해가 한꺼번에 들어간다 (×${mul.toFixed(2)})` : ''}`);
      if (all) { const d = this.damage(u, all, true, true); this.line(`→ ${this.nm(u)}에게 ${d} 피해. HP ${u.hp}/${u.maxHp}`); }
      this.checkDown(u);
      if (cut && u.kind === 'boss' && !u.dead) this.cutVeil(cut, null);
      if (u.kind === 'boss') this.gauge('still:wake');
      this.host.emit();
    },
    stillIntent(boss) {
      const S = this.b.still, D = this.def.still;
      return { type: 'none', hold: true, tell: S.swing ? `쳐든 채로 멈춰 있다. 시간이 닿으면 마저 내려온다: ${S.swing.tell || S.swing.text}` : D.tell || '멈춰 있다. 이쪽을 보지 못한다.', text: '', by: boss.id };
    },
    // 보스 차례: 멈췄으면 쳐들던 것이 허공에 남고, 방금 깨어났으면 남아 있던 것이 마저 내려온다. true면 이번 차례는 끝
    stillAct(boss) {
      const b = this.b, S = b.still;
      const it = b.intent;
      if (this.isStill(boss)) {
        if (it && it.type !== 'none' && !it.canceled && !(b.broken > 0)) { S.swing = it; this.stillSay('hold', boss); this.line(`◌ ${this.nm(boss)}: 하려던 것이 허공에 멎어 있다.`); }
        else this.line(`◌ ${this.nm(boss)}: 멈춰 있다.`);
        return true;
      }
      if (!it?.hold || b.broken > 0) return false;
      if (!S.swing || it.canceled) { S.swing = null; this.line(`${this.nm(boss)}: ${this.def.still.yawn || '이제 막 깨어났다. 한 박자 늦다.'}`); return true; }
      b.intent = S.swing;
      S.swing = null;
      this.stillSay('release', boss);
      return false;
    },
    stillTick() {
      const b = this.b, S = b.still;
      this.stillCheck();
      for (const u of b.units) if (u.side === 'enemy' && !u.dead && u.st) u.stN = (u.stN || 0) + 1;
      const boss = this.unit('boss'), w = b.units.find((x) => x.charId === S.who);
      if (boss && !boss.dead) this.gauge(boss.st ? 'still:boss' : 'live:boss');
      if (w && !w.dead) {
        const woke = S.people.some((z) => Math.abs(z - w.zone) <= S.r);
        if (woke) this.stillSay('crowd', boss);
        this.gauge(woke ? 'people:awake' : 'people:still');
      }
    },
  });
}
