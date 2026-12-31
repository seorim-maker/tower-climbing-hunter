// 빼앗긴 이름: 라운드마다 두 사람이 저마다 이름을 하나씩 빼앗긴다. 잃은 쪽은 □만 보이고 옆 사람만 그 이름을 읽는다 (본 게임 29챕터). battle.js가 def.names를 보면 켠다
// def.names = { word:'돌아온 이름', need:돌아와야 할 수, cut:[돌아온 구간마다 상대가 받는 피해 비율], full:비율(다 돌아온 뒤),
//   pool:[{ id, name 또는 key(s.names 열쇠), alt:[다른 부름], kind:갈래, ban:[금칙어], cue:기억의 단서, if }],
//   last:{ left: 남은 수가 이만큼이면 서로의 이름, name:{charId:{name, alt, ban, cue}}, text:[글], back:{charId:[글]} },
//   hold: 몇 라운드 안에 못 찾으면 망태기로, bag:{ label, max, per:적 피해 +비율, text, pct, burst:[글] }, tries, hint:{mp}, back:{veil, heal, mul}, why:{ask, mp, mul}, text:{open, steal, back, wrong, full} }
// 상태 b.names = { n, need, list:[이름들], left:[번호], cur:{역할:{k, t, tries, hint}|null}, bag:[번호], bagMax, got:{역할:수}, ask:{역할:번호}, why:{역할:true}, log:[{by, name}], stage, done }
const plain = (t) => String(t || '').replace(/[^\p{L}\p{N}]/gu, '');
const CHO = [...'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'];
export const chosung = (t) => [...String(t || '')].map((c) => { const n = c.charCodeAt(0) - 0xac00; return n >= 0 && n < 11172 ? CHO[Math.floor(n / 588)] : c === ' ' ? ' ' : c; }).join('');
const shuffled = (L) => { const a = [...L]; for (let i = a.length - 1; i > 0; i--) { const k = Math.floor(Math.random() * (i + 1)); [a[i], a[k]] = [a[k], a[i]]; } return a; };
// 가릴 말: 이름과 다른 부름, 금칙어. 글자 사이에 점이나 빈칸을 끼워도 걸린다
export const nameWords = (q, ban = true) => [q.name, ...(q.alt || []), ...(ban ? q.ban || [] : [])].filter(Boolean).sort((a, b) => b.length - a.length);
export function maskWords(text, words) {
  let out = String(text ?? '');
  for (const w of words) {
    const cs = [...plain(w)];
    if (cs.length < 1) continue;
    const re = new RegExp(cs.map((c) => c.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('[^\\p{L}\\p{N}□]*'), 'giu');
    out = out.replace(re, '□'.repeat(cs.length));
  }
  return out;
}

export function newNames(D, s, units, check) {
  const pls = units.filter((x) => x.charId);
  const list = D.pool.filter((q) => !q.if || check(q.if)).map((q) => ({ id: q.id, name: q.key ? s.names?.[q.key] : q.name, alt: q.alt || [], kind: q.kind, ban: q.ban || [], cue: q.cue || '' }))
    .filter((q) => q.name && plain(q.name).length >= 2 && plain(q.name).length <= 9).map((q) => ({ ...q, name: String(q.name) }));
  const N = { word: D.word || '돌아온 이름', n: 0, need: D.need, list, left: shuffled(list.map((_, i) => i)), cur: {}, bag: [], bagMax: D.bag?.max ?? 5, bagLabel: D.bag?.label || '망태기', got: {}, ask: {}, why: {}, log: [], stage: 0, done: false };
  for (const u of pls) N.cur[u.id] = null;
  return N;
}
export const namesCut = (N, D) => { if (!N) return 1; if (N.done) return D?.full ?? 1.2; const C = D?.cut || [1]; return C[Math.min(C.length - 1, Math.floor((N.n / N.need) * C.length))]; };
export const nameOf = (N, D, s, c) => (!c ? null : c.k === 'last' ? { ...D.last.name[c.char], id: 'last', kind: '사람' } : N.list[c.k]);

export function installNames(Battle) {
  Object.assign(Battle.prototype, {
    namesSay(key) {
      const L = [].concat(this.def.names?.text?.[key] || []);
      if (!L.length) return;
      const N = this.b.names;
      const said = ((N.said ||= {})[key] = (N.said[key] || 0) + 1);
      const t = Array.isArray(L[0]) ? L[(said - 1) % L.length] : L;
      for (const x of t) this.desc(x);
      this.narrate(t);
    },
    nameNow(role) { return nameOf(this.b.names, this.def.names, this.host.s, this.b.names?.cur[role]); },
    namesSteal() {
      const b = this.b, N = b.names, D = this.def.names;
      if (N.done || b.over) return;
      const us = this.livingPlayers();
      const need = N.need - N.n;
      if (D.last && us.length > 1 && need <= (D.last.left ?? 2) && !us.some((u) => N.cur[u.id])) {
        // 마지막에는 옆 사람의 이름이다
        for (const u of us.slice(0, need)) { const o = us.find((x) => x !== u); N.cur[u.id] = { k: 'last', char: o.charId, t: 0, tries: 0, hint: 0 }; }
        if (!N.lastSaid) { N.lastSaid = true; for (const x of D.last.text || []) this.desc(x); this.narrate(D.last.text || []); }
        this.mark('두 사람이 서로의 이름을 빼앗겼다');
        return;
      }
      const room = need - us.filter((u) => N.cur[u.id]).length - (D.last && us.length > 1 ? D.last.left ?? 2 : 0);
      let n = 0;
      for (const u of us) {
        if (N.cur[u.id] || n >= room) continue;
        if (!N.left.length) { if (!N.bag.length) break; N.left = shuffled(N.bag.splice(0)); }
        N.cur[u.id] = { k: N.left.shift(), t: 0, tries: 0, hint: us.length < 2 ? 2 : 0 };
        n += 1;
        this.line(`→ ${u.name}의 머릿속에서 이름 하나가 빠져나간다. ${N.list[N.cur[u.id].k].kind}, ${plain(N.list[N.cur[u.id].k].name).length}글자`);
      }
      if (n) this.namesSay('steal');
    },
    nameAct(role, a) {
      const b = this.b, N = b?.names, D = this.def.names, u = this.unit(role);
      if (!N || !u || u.dead) return;
      if (a.how === 'why') { // 왜 소중한지 한 줄: 다음 이야기에 남는다
        const k = N.ask[role];
        const t = String(a.text || '').replace(/[\s{}<>]+/g, ' ').trim().slice(0, D.why?.max || 60);
        if (k == null) return;
        delete N.ask[role];
        if (t) {
          const S = (this.host.s.names ||= {});
          S[`why29_${u.charId}`] = t; S[`whyOf29_${u.charId}`] = k;
          N.why[role] = (N.why[role] || 0) + 1;
          u.mp = Math.min(u.maxMp, u.mp + (D.why?.mp ?? 6));
          (N.up ||= {})[role] = true;
          this.host.s.flags[`why29_${u.charId}`] = true;
          this.mark(`${u.name} · 「${k}」. ${t}`);
          this.line(`→ 부를 까닭이 있는 이름은 안 떨어진다. ${u.name}: MP +${D.why?.mp ?? 6}, 이번 라운드 피해 +${Math.round((D.why?.mul ?? 0.15) * 100)}%`);
        }
        return this.host.emit();
      }
      const c = N.cur[role];
      if (!c || b.step !== 'declare') return;
      const q = this.nameNow(role);
      if (a.how === 'hint') {
        const cost = D.hint?.mp ?? 5;
        if (c.hint >= 2 || u.mp < cost) return;
        u.mp -= cost; c.hint += 1;
        return this.host.emit();
      }
      if (a.how !== 'say' || c.tries >= (D.tries ?? 3)) return;
      const t = plain(a.text).slice(0, 20);
      if (!t) return;
      if (![q.name, ...(q.alt || [])].some((w) => plain(w).toLowerCase() === t.toLowerCase())) {
        c.tries += 1;
        this.line(`${u.name}: 「${t}」. 아니다. 그 이름은 대답하지 않는다. (${c.tries}/${D.tries ?? 3})`);
        if (c.tries === (D.tries ?? 3)) this.namesSay('wrong');
        return this.host.emit();
      }
      // 돌아왔다
      N.cur[role] = null;
      N.n += 1;
      N.got[role] = (N.got[role] || 0) + 1;
      N.log.push({ by: role, name: q.name });
      this.mark(`「${q.name}」이(가) 돌아왔다. ${N.word} ${N.n}/${N.need}`);
      if (c.k === 'last') { const L = D.last.back?.[c.char] || []; for (const x of L) this.desc(x); this.narrate(L); this.host.s.flags[`called29_${u.charId}`] = true; } else { this.namesSay('back'); N.ask[role] = q.name; }
      const B = D.back || {};
      if (B.veil && b.veil > 0 && b.broken <= 0) this.cutVeil(B.veil, u);
      if (B.heal) for (const x of this.livingPlayers()) { const h = Math.min(x.maxHp - x.hp, Math.round(x.maxHp * B.heal)); if (h > 0) { x.hp += h; this.pop(x, `+${h}`, 'heal'); this.line(`→ ${x.name} HP +${h} (${x.hp}/${x.maxHp})`); } }
      this.gauge('names:back');
      if (N.n >= N.need) this.namesFull();
      return this.host.emit();
    },
    namesFull() {
      const N = this.b.names, D = this.def.names, boss = this.unit('boss');
      if (N.done) return;
      N.done = true; N.bag = [];
      for (const r of Object.keys(N.cur)) N.cur[r] = null;
      this.host.s.flags.names_all = true;
      this.namesSay('full');
      if (this.b.veil > 0 && this.b.broken <= 0) this.cutVeil(this.b.veil, this.livingPlayers()[0]);
      if (boss && !boss.dead) boss.status.stun = Math.max(boss.status.stun || 0, 1);
      this.mark(`${N.word} ${N.n}/${N.need}. ${N.bagLabel}가 가벼워졌다. 상대가 받는 피해 ×${D.full ?? 1.2}`);
    },
    namesMul(u) { const N = this.b.names, D = this.def.names; return N && u.kind === 'player' ? 1 + (N.got[u.id] || 0) * (D.back?.mul ?? 0.2) + (N.up?.[u.id] ? D.why?.mul ?? 0.15 : 0) : 1; },
    namesWard(dmg) { const N = this.b.names, D = this.def.names; return Math.round(dmg * (1 + N.bag.length * (D.bag?.per ?? 0.06))); },
    // 카드·동료 기술: 이름 하나를 도로 주거나, 단서를 열거나, 망태기를 덜거나
    namesFx(fx) {
      const b = this.b, N = b.names, D = this.def.names;
      if (N.done) return;
      if (fx.nameHint) { for (const r of Object.keys(N.cur)) if (N.cur[r]) N.cur[r].hint = 2; this.line('→ 빼앗긴 이름의 단서와 초성이 보인다'); }
      if (fx.nameBag) { const out = N.bag.splice(0, fx.nameBag); N.left.push(...out); if (out.length) this.line(`→ ${N.bagLabel}에서 이름 ${out.length}개가 도로 떨어진다 (${N.bag.length}/${N.bagMax})`); }
      if (fx.nameTry) { for (const r of Object.keys(N.cur)) if (N.cur[r]) { N.cur[r].tries = 0; N.cur[r].t = 0; } this.line('→ 이름을 다시 부를 틈이 생겼다'); }
    },
    namesTick() {
      const b = this.b, N = b.names, D = this.def.names, G = D.bag || {};
      N.got = {}; N.up = {};
      if (N.done) return;
      let fell = 0;
      for (const u of this.livingPlayers()) {
        const c = N.cur[u.id];
        if (!c) continue;
        c.t += 1; c.tries = 0;
        if (c.k !== 'last' && c.t >= (D.hold ?? 2)) { N.bag.push(c.k); N.cur[u.id] = null; fell += 1; this.line(`▣ ${u.name}이(가) 못 찾은 이름이 ${N.bagLabel}에 담긴다 → ${N.bag.length}/${N.bagMax}`); }
        else if (c.k === 'last' && c.hint < 2) c.hint += 1;
      }
      for (const r of Object.keys(N.cur)) if (N.cur[r] && !this.livingPlayers().some((u) => u.id === r)) N.cur[r] = null;
      if (fell) for (const x of [].concat(G.text || [])) this.desc(x);
      if (N.bag.length >= N.bagMax) {
        for (const x of G.burst || []) this.desc(x);
        this.narrate(G.burst || []);
        for (const u of this.livingPlayers()) { const d = this.damage(u, Math.max(1, Math.round(u.maxHp * (G.pct ?? 0.2))), false, true); this.line(`→ ${u.name}: ${d} 피해. HP ${u.hp}/${u.maxHp}`); this.checkDown(u); }
        N.left.push(...shuffled(N.bag.splice(0)));
        if (this.isOver()) return;
      }
      this.namesSteal();
    },
  });
}

// 말 가리기: 싸움 중에 옆 사람이 잃은 이름과 금칙어는 말에서도 문자에서도 지워진다
export function installNameMask(GameHost, { other }) {
  Object.assign(GameHost.prototype, {
    maskSay(role, text) {
      const N = this.s.battle?.names, D = this.battle?.def?.names;
      const c = N?.cur?.[other(role)];
      if (!N || !D || !c || N.done) return text;
      const out = maskWords(text, nameWords(nameOf(N, D, this.s, c)));
      if (out !== text) this.toast?.(`${N.bagLabel}의 집게가 그 말을 집어 갔다. 다르게 말해 준다.`, role);
      return out;
    },
  });
}
