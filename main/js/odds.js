// 외상 장부: 이쪽 편을 들던 운이 외상으로 쌓이고, 한도를 넘으면 될 일이 안 되고 안 될 일이 된다 (본 게임 24챕터). battle.js가 def.odds를 보면 켠다
// def.odds = { word:'외상', rates:[{캐릭터:이자}] (라운드마다 차례로), limits:[한도] (정산할 때마다 차례로), sees:{캐릭터:'rate'|'limit'},
//   wild: 무모하게 칠 때 깎이는 판정, wildMul: 뒤집혔을 때 무모한 것의 피해 배수, pay: 본인 부담 HP 비율, payOff: 본인 부담으로 줄어드는 외상, hurt: 추심 HP 비율,
//   cut:[정산한 횟수에 따라 적이 받는 피해 비율], settle:{dmgPct, veil, heal, just:{dmgPct}}, tell:{label,text}, 글: over|flip|unflip|even|pay|wild|help … [[글]…] }
// 상태 b.odds = { debt, limit, rate, inv, n, i, li, pick:{캐릭터:'plain'|'wild'|'pay'}, shown:{rate,limit}, won:{역할:true}, ... }
export const ODDS_PICK = { plain: '제대로', wild: '무모하게', pay: '내가 낸다' };

export function newOdds(D) {
  return { debt: 0, limit: D.limits[0], rate: { ...D.rates[0] }, inv: false, n: 0, i: 0, li: 0, pick: {}, shown: {}, won: {}, word: D.word || '외상', sees: D.sees, wild: D.wild ?? 12, pay: D.pay ?? 0.07, payOff: D.payOff ?? 2,
    cut: D.cut || [], max: Math.max(...D.limits) + 3, tell: D.tell?.label || '장부를 읽어 준다' };
}
export const oddsCut = (O) => (O.cut.length ? O.cut[Math.min(O.cut.length - 1, O.n)] : 1);
// 화면에 보여 줄 확률: 이 자세로 쳤을 때 맞을 비율(%)
export function oddsChance(O, bonus, dc, how) {
  const need = dc - bonus + (how === 'wild' ? O.wild : 0);
  const hit = Math.max(1, Math.min(19, 21 - need)) / 20; // 자연 1은 늘 빗나가고 자연 20은 늘 맞는다
  return Math.round((O.inv ? 1 - hit : hit) * 100);
}
const FLIP = { crit: 'fumble', hit: 'miss', miss: 'hit', fumble: 'crit' };

export function installOdds(Battle) {
  Object.assign(Battle.prototype, {
    oddsSay(key, me) {
      const L = [].concat(this.def.odds?.[key] || []);
      if (!L.length) return;
      const O = this.b.odds;
      const said = ((O.said ||= {})[key] = (O.said[key] || 0) + 1);
      const t = (Array.isArray(L[0]) ? L[(said - 1) % L.length] : L).map((x) => String(x).replaceAll('{me}', me?.name || ''));
      for (const x of t) this.desc(x);
      this.narrate(t);
    },
    oddsPick(role, how) {
      const b = this.b, O = b?.odds, u = this.unit(role);
      if (!O || b.step !== 'declare' || !u || u.dead || !ODDS_PICK[how]) return;
      O.pick[u.charId] = how;
      this.host.emit();
    },
    oddsCall(role) {
      const b = this.b, O = b?.odds, u = this.unit(role), y = u && this.partnerOf(u);
      const what = O && u && O.sees[u.charId];
      if (!what || b.step !== 'declare' || u.dead || !y || O.shown[what]) return;
      O.shown[what] = true;
      this.oddsSay('read', u);
      this.mark(`${u.name}이(가) 읽어 준다: ${this.oddsRead(what)}`);
      this.host.emit();
    },
    oddsRead(what) {
      const O = this.b.odds;
      if (what === 'limit') return `한도 ${O.limit}`;
      return `이번 라운드 이자 ${this.b.units.filter((x) => x.kind === 'player').map((x) => `${x.name} ${O.rate[x.charId] || 1}`).join(' · ')}`;
    },
    // 판정 앞: 자세에 따라 깎인다
    oddsBonus(u) { const O = this.b.odds; return O && u.kind === 'player' && O.pick[u.charId] === 'wild' ? -O.wild : 0; },
    // 판정 뒤: 뒤집혔으면 결과가 거꾸로다. 반드시 맞는 것은 뒤집히지 않는다
    oddsFlip(u, r) {
      const O = this.b.odds;
      if (!O || u.kind !== 'player' || !O.inv) return r;
      const res = FLIP[r.res];
      return { ...r, res, ok: res === 'crit' || res === 'hit', flipped: true };
    },
    oddsMul(u) { const O = this.b.odds; return O && O.inv && u.kind === 'player' && O.pick[u.charId] === 'wild' ? this.def.odds.wildMul ?? 1.4 : 1; },
    // 빗나가지 않은 행동은 모두 ‘된 일’로 센다 (주사위를 안 굴리는 것도 외상에 달린다)
    oddsDid(u) { const O = this.b.odds; if (O && u.kind === 'player') { O.did ||= {}; O.did[u.charId] = true; } },
    oddsMiss(u) { const O = this.b.odds; if (O && u.kind === 'player') { O.miss ||= {}; O.miss[u.charId] = true; } },
    oddsWon(u) { const O = this.b.odds; if (O && u.kind === 'player') O.won[u.charId] = true; },
    // 카드·동료가 장부를 건드린다
    oddsFx(fx) {
      const O = this.b?.odds;
      if (!O) return;
      if (fx.debt) { O.debt = Math.max(0, O.debt + fx.debt); this.line(`→ ${O.word} ${fx.debt > 0 ? '+' : ''}${fx.debt} → ${O.debt}`); }
      if (fx.oddsShow) { O.shown = { rate: true, limit: true }; this.line(`→ 장부가 다 보인다: ${this.oddsRead('rate')}, ${this.oddsRead('limit')}`); }
    },
    oddsTick() {
      const b = this.b, O = b.odds, D = this.def.odds;
      if (!O) return;
      const us = this.livingPlayers();
      const wasInv = O.inv;
      let add = 0, off = 0;
      for (const u of us) {
        const how = O.pick[u.charId] || 'plain';
        const won = O.won[u.charId];
        if (how === 'pay') {
          const d = this.damage(u, Math.max(1, Math.round(u.maxHp * O.pay)), true, true);
          off += O.payOff;
          this.pop(u, '본인 부담', 'hurt');
          this.line(`→ ${u.name}: 본인 부담. ${d} 피해. HP ${u.hp}/${u.maxHp}`);
          this.gauge('odds:pay');
          this.checkDown(u);
        } else if (wasInv) {
          if (won && how === 'wild') off += 2; // 안 될 일을 해냈다
          else if (!won) off += 1; // 되어야 할 일이 안 됐다. 그것도 갚은 것이다
        } else if (won || (O.did?.[u.charId] && !O.miss?.[u.charId])) add += O.rate[u.charId] || 1;
      }
      if (us.some((u) => (O.pick[u.charId] || 'plain') === 'pay')) this.oddsSay('paid');
      O.won = {};
      O.did = {};
      O.miss = {};
      O.debt = Math.max(0, O.debt + add - off);
      this.line(`▤ ${O.word} ${add ? `+${add}` : ''}${off ? ` -${off}` : ''}${add || off ? ' → ' : ''}${O.debt}${O.shown.limit || !us.some((u) => O.sees[u.charId] !== 'limit') ? ` / 한도 ${O.limit}` : ''}`);
      if (this.isOver()) return;
      if (wasInv) {
        if (O.debt <= 0) this.oddsSettle(false);
        else this.oddsSay('stay');
      } else if (O.debt === O.limit) this.oddsSettle(true);
      else if (O.debt > O.limit) {
        O.inv = true;
        this.oddsSay('over');
        this.mark(`${O.word}이(가) 한도를 넘었다 (${O.debt}/${O.limit}). 이제 될 일이 안 되고, 안 될 일이 된다`);
        for (const u of us) { const d = this.damage(u, Math.max(1, Math.round(u.maxHp * (D.hurt ?? 0.06))), true, true); this.line(`→ ${u.name}: 밀린 불운이 한꺼번에 온다. ${d} 피해. HP ${u.hp}/${u.maxHp}`); this.checkDown(u); }
        this.gauge('odds:over');
      } else if (add) this.oddsSay('grow');
      if (this.isOver()) return;
      O.i += 1;
      O.rate = { ...D.rates[O.i % D.rates.length] };
      O.shown = O.inv ? { rate: true, limit: true } : {};
      for (const k of Object.keys(O.pick)) if (O.pick[k] === 'pay') O.pick[k] = 'plain';
      if (this.livingPlayers().length < 2) O.shown = { rate: true, limit: true };
    },
    // 장부가 맞았다. just면 한도에 딱 맞게 떨어진 것
    oddsSettle(just) {
      const b = this.b, O = b.odds, D = this.def.odds, S = D.settle || {};
      O.inv = false;
      O.debt = 0;
      O.n += 1;
      O.li += 1;
      O.limit = D.limits[O.li % D.limits.length];
      this.oddsSay(just ? 'even' : 'cleared');
      const boss = this.unit('boss');
      this.mark(`${just ? '한도에 딱 맞았다.' : '밀린 것을 다 갚았다.'} 정산 ${O.n}번째. 상대가 받는 피해 ${Math.round(oddsCut(O) * 100)}%`);
      for (const u of this.livingPlayers()) { const h = Math.min(u.maxHp - u.hp, Math.round(u.maxHp * (S.heal ?? 0.08))); if (h > 0) { u.hp += h; this.pop(u, `+${h}`, 'heal'); this.line(`→ ${u.name} HP +${h}`); } }
      if (boss && !boss.dead) {
        const pct = (S.dmgPct ?? 6) + (just ? S.just?.dmgPct ?? 4 : 0);
        const d = this.damage(boss, Math.round(boss.maxHp * pct / 100), true, true);
        this.line(`→ ${this.nm(boss)}에게 ${d} 피해. HP ${boss.hp}/${boss.maxHp}`);
        this.checkDown(boss);
        if (!boss.dead && b.veil > 0) this.cutVeil((S.veil ?? 1) + (just ? 1 : 0), null);
      }
      this.gauge(just ? 'odds:just' : 'odds:clear');
      this.host.emit();
    },
  });
}
