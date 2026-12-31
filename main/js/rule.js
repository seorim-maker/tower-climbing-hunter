// 규칙 뒤집기 (본 게임 30챕터). 라운드마다 규칙이 한 줄 적힌다. 한 사람은 덜 마른 어절을 보고 각주를 고르고, 한 사람은 그의 눈이 어디로 가는지를 보고 어절을 당긴다. 단서가 서로 상대에게 있다. battle.js가 def.rule을 보면 켠다
// def.rule = { word:'뒤집은 규칙', need, cut:[뒤집은 수마다 상대가 받는 피해 비율], full:비율(다 뒤집은 뒤), who:{ wet:각주를 다는 캐릭터, key:어절을 당기는 캐릭터 },
//   asks:[{ id, t:갈래 이름, notes:[각주 글…], tells:[눈이 가는 데…] }],
//   list:[{ id, no:'제1조', w:[어절…], flip:'뒤집힌 글', bite:{pct,mp,mul,take,line}, biteWord, biteText:[글], gain:{pct,veil,stun,heal,mp,mul,line}, gainWord, gainText:[글], if }],
//   seat:{ zone, label, words:[첫 줄의 어절…], text:[글](한 어절 적힘), full:[글], pct, mp:(앉은 사람 회복) }, text:{open, half, none, full:[[글]…]} }
// 상태 b.rule = { n, need, order:[번호], i, cur:{k, wet, ask, notes:[{ask, t}], tell}, put:{note, pull}, seat, hold, eff:{mul, take}, shown, show, calm, stage, last, log:[{no, t, res}], done }
const rand = (n) => Math.floor(Math.random() * n);
const shuffled = (L) => { const a = [...L]; for (let i = a.length - 1; i > 0; i--) { const k = rand(i + 1); [a[i], a[k]] = [a[k], a[i]]; } return a; };
const deal = (R, D) => {
  if (!R.order.length) R.order = shuffled(D.list.map((_, i) => i).filter((i) => R.pool.includes(D.list[i].id)));
  const k = R.order.shift(), ask = D.asks[rand(D.asks.length)], prev = R.cur?.ask;
  const a = ask.id === prev && rand(3) ? D.asks[(D.asks.indexOf(ask) + 1 + rand(D.asks.length - 1)) % D.asks.length] : ask;
  return { k, wet: rand(D.list[k].w.length), ask: a.id, tell: a.tells[rand(a.tells.length)], notes: shuffled(D.asks).map((x) => ({ ask: x.id, t: x.notes[rand(x.notes.length)] })) };
};
export function newRule(D, check) {
  const R = { word: D.word || '뒤집은 규칙', n: 0, need: D.need, pool: D.list.filter((x) => !x.if || check(x.if)).map((x) => x.id), order: [], i: 0, cur: null, put: {}, seat: 0, hold: null, eff: {}, shown: false, show: false, calm: false, stage: 0, last: null, log: [], done: false };
  R.cur = deal(R, D);
  return R;
}
export const ruleCut = (R, D) => (R.done ? D.full ?? 1.3 : (D.cut || [1])[Math.min((D.cut || [1]).length - 1, R.n)]);

export function installRule(Battle) {
  Object.assign(Battle.prototype, {
    ruleSay(key) {
      const L = [].concat(this.def.rule?.text?.[key] || []);
      if (!L.length) return;
      const R = this.b.rule, said = ((R.said ||= {})[key] = (R.said[key] || 0) + 1);
      const t = Array.isArray(L[0]) ? L[(said - 1) % L.length] : L;
      for (const x of t) this.desc(x);
      this.narrate(t);
    },
    ruleAct(role, a) {
      const b = this.b, R = b?.rule, D = this.def.rule, u = this.unit(role);
      if (!R || !u || u.dead || R.done || b.step !== 'declare') return;
      const alone = this.livingPlayers().length < 2;
      if (a.how === 'note' && (alone || u.charId === D.who.wet) && R.cur.notes.some((x) => x.ask === a.v)) R.put.note = R.put.note === a.v ? null : a.v;
      if (a.how === 'pull' && (alone || u.charId === D.who.key) && D.list[R.cur.k].w[a.v] != null) R.put.pull = R.put.pull === a.v ? null : a.v;
      return this.host.emit();
    },
    ruleGain(fx, L) {
      const b = this.b, boss = this.unit('boss'), us = this.livingPlayers();
      if (!fx) return;
      if (fx.veil && b.veil > 0 && b.broken <= 0) this.cutVeil(fx.veil, us[0]);
      if (fx.stun && boss && !boss.dead) { boss.status.stun = Math.max(boss.status.stun || 0, 1); this.line(`→ ${this.nm(boss)}이(가) 제 규칙에 걸려 멈춘다.`); }
      if (fx.pct && boss && !boss.dead) { const d = this.damage(boss, Math.round(boss.maxHp * fx.pct), true); this.line(`→ ${this.nm(boss)}에게 ${d} 피해.`); }
      if (fx.heal) for (const x of us) { const h = Math.min(x.maxHp - x.hp, Math.round(x.maxHp * fx.heal)); if (h > 0) { x.hp += h; this.pop(x, `+${h}`, 'heal'); this.line(`→ ${x.name} HP +${h} (${x.hp}/${x.maxHp})`); } }
      if (fx.mp) for (const x of us) x.mp = Math.min(x.maxMp, x.mp + fx.mp);
      if (fx.mp) this.line(`→ 두 사람 MP +${fx.mp}`);
      if (fx.line) { const n = Math.min(b.rule.seat, fx.line); if (n) { b.rule.seat -= n; this.line(`→ 첫 줄에서 ${n}어절이 지워진다`); } }
      if (fx.mul) { b.rule.eff.mul = fx.mul; this.line(`→ 이번 라운드 두 사람의 피해 ${fx.mul}배`); }
      if (fx.take) { b.rule.eff.take = fx.take; this.line(`→ 이번 라운드 두 사람이 받는 피해 ${fx.take}배`); }
    },
    ruleOpen() {
      const b = this.b, R = b.rule, D = this.def.rule;
      R.eff = {};
      if (R.done) return;
      const q = D.list[R.cur.k], ok1 = R.put.note === R.cur.ask, ok2 = R.put.pull === R.cur.wet;
      const us = this.livingPlayers();
      const res = ok1 && ok2 ? 'flip' : ok1 || ok2 ? 'half' : 'none';
      R.last = { k: R.cur.k, res, note: ok1, pull: ok2, wet: q.w[R.cur.wet], ask: D.asks.find((x) => x.id === R.cur.ask).t };
      R.log.push({ no: q.no, t: res === 'flip' ? q.flip : q.w.join(' '), res });
      this.line(`${q.no}. 「${q.w.join(' ')}」 · 각주 ${R.put.note ? (ok1 ? '○' : '✕') : '없음'} · 당긴 어절 ${R.put.pull != null ? `「${q.w[R.put.pull]}」 ${ok2 ? '○' : '✕'}` : '없음'}`);
      if (res === 'flip') {
        R.n += 1;
        this.mark(`규칙이 뒤집힌다. 「${q.flip}」 ${R.word} ${R.n}/${R.need}`);
        for (const x of q.gainText || []) this.desc(x);
        this.narrate(q.gainText || []);
        this.ruleGain(q.gain);
        this.gauge('rule:flip');
      } else if (res === 'half') {
        this.ruleSay('half');
        this.line('→ 획이 번져 못 읽게 되었다. 이번 규칙은 아무도 묶지 못한다.');
      } else if (R.calm) {
        this.line('→ 규칙이 적히다 만다. 이번에는 아무도 안 묶인다.');
      } else {
        this.mark(`${q.no}이(가) 두 사람을 묶는다. ${q.biteWord || ''}`);
        for (const x of q.biteText || []) this.desc(x);
        this.narrate(q.biteText || []);
        const B = q.bite || {};
        if (B.pct) for (const u of us) { const x = this.damage(u, Math.max(1, Math.round(u.maxHp * B.pct)), false, true); this.line(`→ ${u.name}: ${x} 피해. HP ${u.hp}/${u.maxHp}`); this.checkDown(u); }
        if (B.mp) for (const u of us) { const x = Math.min(u.mp, B.mp); u.mp -= x; this.line(`→ ${u.name}: MP -${x}`); }
        if (B.mul) { R.eff.mul = B.mul; this.line(`→ 이번 라운드 두 사람의 피해 ${B.mul}배`); }
        if (B.take) { R.eff.take = B.take; this.line(`→ 이번 라운드 두 사람이 받는 피해 ${B.take}배`); }
        if (B.line) this.ruleLine(B.line);
      }
      R.calm = false;
      if (R.n >= R.need) {
        R.done = true;
        const boss = this.unit('boss');
        this.ruleSay('full');
        if (b.veil > 0 && b.broken <= 0) this.cutVeil(b.veil, us[0]);
        if (boss && !boss.dead) boss.status.stun = Math.max(boss.status.stun || 0, 1);
        this.host.s.flags.rule_all = true;
        this.mark(`${R.word} ${R.n}/${R.need}. 이제 그의 규칙이 그를 묶는다. 상대가 받는 피해 ×${D.full ?? 1.3}`);
      }
    },
    ruleLine(n) {
      const R = this.b.rule, S = this.def.rule.seat;
      R.seat += n;
      this.mark(`첫 줄이 적힌다. 「${S.words.slice(0, R.seat).join(' ')}」`);
      for (const x of S.text || []) this.desc(x);
      if (R.seat < S.words.length) return;
      for (const x of S.full || []) this.desc(x);
      this.narrate(S.full || []);
      for (const u of this.livingPlayers()) { const x = this.damage(u, Math.max(1, Math.round(u.maxHp * (S.pct ?? 0.2))), false, true); this.line(`→ ${u.name}: ${x} 피해. HP ${u.hp}/${u.maxHp}`); this.checkDown(u); }
      R.seat = 0;
      this.host.s.flags.first_line_burnt = true;
    },
    ruleMul(u) { const R = this.b.rule; return R && u.kind === 'player' ? R.eff.mul || 1 : 1; },
    ruleWard(dmg) { return Math.round(dmg * (this.b.rule.eff.take || 1)); },
    // 카드·동료: 단서를 둘 다 보게 하거나, 규칙 하나를 못 쓰게 하거나, 첫 줄을 지우거나, 하나를 그냥 뒤집거나
    ruleFx(fx) {
      const R = this.b.rule;
      if (R.done) return;
      if (fx.ruleShow) { R.show = true; this.line('→ 다음 라운드에는 덜 마른 어절과 그의 눈이 둘 다에게 보인다'); }
      if (fx.ruleCalm) { R.calm = true; this.line('→ 다음 규칙은 틀려도 묶지 못한다'); }
      if (fx.ruleLine) { const n = Math.min(R.seat, fx.ruleLine); R.seat -= n; this.line(n ? `→ 첫 줄에서 ${n}어절이 지워진다` : '→ 첫 줄은 아직 비어 있다'); }
      if (fx.ruleFlip) { R.n = Math.min(R.need - 1, R.n + fx.ruleFlip); this.line(`→ ${R.word} ${R.n}/${R.need}`); }
    },
    ruleTick() {
      const b = this.b, R = b.rule, D = this.def.rule, S = D.seat;
      const us = this.livingPlayers();
      const sit = us.find((u) => u.zone === S.zone && !(u.status?.down));
      R.hold = sit ? sit.id : null;
      if (sit) { if (S.mp) sit.mp = Math.min(sit.maxMp, sit.mp + S.mp); this.line(`▣ ${S.label}에 ${sit.name}이(가) 있다. 첫 줄은 아무도 못 쓴다`); } else if (us.length) { this.line(`▣ ${S.label}가 비었다`); this.ruleLine(1); if (this.isOver()) return; }
      if (R.done) return;
      R.i += 1;
      R.cur = deal(R, D);
      R.put = {};
      R.shown = R.show; R.show = false;
    },
  });
}
