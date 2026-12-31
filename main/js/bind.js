// 제본 (본 게임 31챕터). 라운드마다 책의 한 군데가 벌어진다. 바늘을 든 사람은 벌어진 장에 무엇이 적혔는지를 보고, 등을 잡은 사람은 어디가 들리는지를 손끝으로 안다.
// 바늘 자리는 앞사람이, 실은 뒷사람이 고른다. 단서가 서로 상대에게 있다. 마주 서 있어 왼쪽과 오른쪽이 바뀌고, 책이 엎어지면 위와 아래도 바뀐다. battle.js가 def.bind를 보면 켠다
// def.bind = { word:'꿰맨 땀', cut:[땀 수마다 상대가 받는 피해 비율 (0~n-1)], full:비율, tight:또렷한 땀이 이만큼이면 bind_tight, flipAt:이 땀부터 책이 엎어지기도 한다,
//   who:{ hole:바늘 자리를 고르는 캐릭터, thr:실을 고르는 캐릭터 }, feel:{ tl:[글], tr, bl, br }(잡은 쪽에서 본 자리),
//   city:[{ id, name, col, colName, from:(이 장을 꿰맬 실을 보낸 도시), page:[벌어진 장의 풍경…], say:[이 도시의 실에 실려 온 말…](이 도시가 보낸 실이 어디로 가야 하는지), if:힘이 더 실리는 조건, gain, gainWord, gain0, text:[글], late:[글] }],
//   text:{ open, half:[[글]…], none:[[글]…], full }, bite:{ pct, mp }, hold:다 꿰매기 전에는 쓰러지지 않는다는 글 }
// 상태 b.bind = { n, clean, need, queue:[id], done:[{ id, res }], cur:{ id, hole, flip, feel, page, thr:[{ from, say }] }, put:{ hole, thr }, good:[id], eff:{ mul, take }, shown, show, calm, easy, last, all }
const rand = (n) => Math.floor(Math.random() * n);
const shuffled = (L) => { const a = [...L]; for (let i = a.length - 1; i > 0; i--) { const k = rand(i + 1); [a[i], a[k]] = [a[k], a[i]]; } return a; };
export const HOLES = [['tl', '왼쪽 위'], ['tr', '오른쪽 위'], ['bl', '왼쪽 아래'], ['br', '오른쪽 아래']];
// 잡은 사람이 느끼는 자리 → 바늘 든 사람의 자리
export const across = (h, flip) => (flip ? (h[0] === 't' ? 'b' : 't') : h[0]) + (h[1] === 'l' ? 'r' : 'l');
const deal = (B, D) => {
  const c = D.city.find((x) => x.id === B.queue[0]), feels = HOLES.map((x) => x[0]).filter((x) => x !== B.cur?.at);
  const at = feels[rand(feels.length)], flip = B.n >= (D.flipAt ?? 99) && (B.cur?.flip ? rand(3) === 0 : rand(3) > 0);
  const left = shuffled(B.queue.slice(1).map((id) => D.city.find((x) => x.id === id).from)), used = shuffled(D.city.map((x) => x.id).filter((id) => id !== c.from && !left.includes(id)));
  const thr = shuffled([c.from, ...[...left, ...used].slice(0, 3)]).map((from) => { const s = D.city.find((x) => x.id === from).say; return { from, say: s[rand(s.length)] }; });
  return { id: c.id, at, hole: across(at, flip), flip, feel: D.feel[at][rand(D.feel[at].length)], page: c.page[rand(c.page.length)], thr };
};
export function newBind(D, check) {
  const B = { word: D.word || '꿰맨 땀', n: 0, clean: 0, need: D.city.length, queue: shuffled(D.city.map((x) => x.id)), done: [], cur: null, put: {}, good: D.city.filter((x) => x.if && check(x.if)).map((x) => x.id), eff: {}, shown: false, show: false, calm: 0, easy: false, last: null, all: false };
  B.cur = deal(B, D);
  return B;
}
export const bindCut = (B, D) => (B.all ? D.full ?? 1.3 : D.cut[Math.min(D.cut.length - 1, B.n)]);

export function installBind(Battle) {
  Object.assign(Battle.prototype, {
    bindSay(key) {
      const L = [].concat(this.def.bind?.text?.[key] || []), B = this.b.bind;
      if (!L.length) return;
      const said = ((B.said ||= {})[key] = (B.said[key] || 0) + 1), t = Array.isArray(L[0]) ? L[(said - 1) % L.length] : L;
      for (const x of t) this.desc(x);
      this.narrate(t);
    },
    bindAct(role, a) {
      const b = this.b, B = b?.bind, D = this.def.bind, u = this.unit(role);
      if (!B || !u || u.dead || B.all || b.step !== 'declare') return;
      const alone = this.livingPlayers().length < 2;
      if (a.how === 'hole' && (alone || u.charId === D.who.hole) && HOLES.some((x) => x[0] === a.v)) B.put.hole = B.put.hole === a.v ? null : a.v;
      if (a.how === 'thr' && (alone || u.charId === D.who.thr) && B.cur.thr.some((x) => x.from === a.v)) B.put.thr = B.put.thr === a.v ? null : a.v;
      return this.host.emit();
    },
    bindGain(fx) {
      const b = this.b, boss = this.unit('boss'), us = this.livingPlayers();
      if (!fx) return;
      if (fx.veil && b.veil > 0 && b.broken <= 0) this.cutVeil(fx.veil, us[0]);
      if (fx.stun && boss && !boss.dead) { boss.status.stun = Math.max(boss.status.stun || 0, 1); this.line(`→ ${this.nm(boss)}이(가) 실에 걸려 멈춘다.`); }
      if (fx.pct && boss && !boss.dead) { const d = this.damage(boss, Math.round(boss.maxHp * fx.pct), true); this.line(`→ ${this.nm(boss)}에게 ${d} 피해.`); }
      if (fx.heal) for (const x of us) { const h = Math.min(x.maxHp - x.hp, Math.round(x.maxHp * fx.heal)); if (h > 0) { x.hp += h; this.pop(x, `+${h}`, 'heal'); this.line(`→ ${x.name} HP +${h} (${x.hp}/${x.maxHp})`); } }
      if (fx.mp) { for (const x of us) x.mp = Math.min(x.maxMp, x.mp + fx.mp); this.line(`→ 두 사람 MP +${fx.mp}`); }
      if (fx.mul) { b.bind.eff.mul = fx.mul; this.line(`→ 이번 라운드 두 사람의 피해 ${fx.mul}배`); }
      if (fx.take) { b.bind.eff.take = fx.take; this.line(`→ 이번 라운드 두 사람이 받는 피해 ${fx.take}배`); }
    },
    bindOpen() {
      const b = this.b, B = b.bind, D = this.def.bind;
      B.eff = {};
      if (B.all) return;
      const c = D.city.find((x) => x.id === B.cur.id), src = D.city.find((x) => x.id === c.from), us = this.livingPlayers();
      const ok1 = B.put.hole === B.cur.hole, ok2 = B.put.thr === c.from, easy = B.easy && (ok1 || ok2);
      const res = (ok1 && ok2) || easy ? 'tight' : ok1 || ok2 ? 'loose' : 'none';
      const hn = (h) => HOLES.find((x) => x[0] === h)?.[1];
      B.last = { id: c.id, name: c.name, res, hole: ok1, thr: ok2, was: hn(B.cur.hole), src: src.name, srcCol: src.colName };
      this.line(`${c.name}의 장 · 바늘 자리 ${B.put.hole ? `${hn(B.put.hole)} ${ok1 ? '○' : '✕'}` : '없음'} · 실 ${B.put.thr ? `${D.city.find((x) => x.id === B.put.thr).name}의 ${D.city.find((x) => x.id === B.put.thr).colName} ${ok2 ? '○' : '✕'}` : '없음'}`);
      if (res === 'none') {
        B.queue.push(B.queue.shift());
        if (B.calm > 0) { B.calm -= 1; this.line('→ 벌어진 데를 여럿이 눌러 준다. 이번에는 하얀 것이 못 들어온다.'); return; }
        this.bindSay('none');
        const T = D.bite || {};
        if (T.pct) for (const u of us) { const x = this.damage(u, Math.max(1, Math.round(u.maxHp * T.pct)), false, true); this.line(`→ ${u.name}: ${x} 피해. HP ${u.hp}/${u.maxHp}`); this.checkDown(u); }
        if (T.mp) for (const u of us) { const x = Math.min(u.mp, T.mp); u.mp -= x; this.line(`→ ${u.name}: MP -${x}`); }
        return;
      }
      B.queue.shift(); B.n += 1; B.easy = false;
      B.done.push({ id: c.id, res });
      if (B.n >= 3) this.host.s.flags.bind_3 = true;
      if (res === 'tight') {
        B.clean += 1;
        this.mark(`${src.name}의 ${src.colName}이 ${c.name}의 장을 꿴다. ${B.word} ${B.n}/${B.need}`);
        for (const x of src.text) this.desc(x);
        this.narrate(src.text);
        this.bindGain(B.good.includes(src.id) ? src.gain : src.gain0 || src.gain);
        this.gauge('bind:tight');
      } else {
        this.mark(`느슨한 땀이다. ${B.word} ${B.n}/${B.need}`);
        this.bindSay('half');
      }
      if (B.n >= B.need) {
        B.all = true;
        const boss = this.unit('boss');
        this.bindSay('full');
        if (b.veil > 0 && b.broken <= 0) this.cutVeil(b.veil, us[0]);
        if (boss && !boss.dead) boss.status.stun = Math.max(boss.status.stun || 0, 1);
        this.host.s.flags.bind_all = true;
        this.host.s.flags[B.clean >= (D.tight ?? 5) ? 'bind_tight' : 'bind_loose'] = true;
        this.mark(`${B.word} ${B.n}/${B.need}. 또렷한 땀 ${B.clean}. 상대가 받는 피해 ×${D.full ?? 1.3}`);
      }
    },
    bindMul(u) { const B = this.b.bind; return B && u.kind === 'player' ? B.eff.mul || 1 : 1; },
    bindWard(dmg) { return Math.round(dmg * (this.b.bind.eff.take || 1)); },
    // 다 꿰매기 전에는 쓰러지지 않는다
    bindHold(t, dmg) {
      const B = this.b.bind;
      if (B.all || t.hp - dmg >= 1) return dmg;
      if (!B.heldSaid) { B.heldSaid = true; this.mark(this.def.bind.hold); }
      return Math.max(0, t.hp - 1);
    },
    // 카드·동료: 단서를 둘 다 보게 하거나, 빗나가도 안 젖게 하거나, 하나만 맞아도 또렷하게 하거나
    bindFx(fx) {
      const B = this.b.bind;
      if (B.all) return;
      if (fx.bindShow) { B.show = true; this.line('→ 다음 라운드에는 벌어진 장과 들리는 자리가 둘 다에게 보인다'); }
      if (fx.bindCalm) { B.calm += fx.bindCalm; this.line('→ 다음에 빗나가도 하얀 것이 못 들어온다'); }
      if (fx.bindEasy) { B.easy = true; this.line('→ 다음 땀은 하나만 맞아도 또렷하다'); }
    },
    bindTick() {
      const B = this.b.bind;
      if (B.all) return;
      B.cur = deal(B, this.def.bind);
      B.put = {};
      B.shown = B.show; B.show = false;
    },
  });
}
