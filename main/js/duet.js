// 공범의 합: 상처를 나누고, 나뉜 단서로 상대의 수를 알아내 콤보를 맞추고, 가득 차면 둘이 한 박자에 넘긴다 (본 게임 25챕터). battle.js가 def.duet을 보면 켠다
// def.duet = { word:'합', start, max, cost, gain, seq:[{ foe:'erase'|'slip'|'pour', not:{캐릭터:아닌 수}, tell:{캐릭터:글} }], cut:[맞힌 수에 따라 적이 받는 피해 비율],
//   mp: 지우기에 잃는 MP, hurt: 쏟아 내리기 피해 비율, heal: 제본의 선 회복 비율, tellLabel,
//   text:{ read, hold, bind, stitch, wrong, split, poor, erase, slip, pour … [[글]…] },
//   joint:{ name, label, veil, dmg:{one,near,late}, cut, text:{one,near,late} } }
// 상태 b.duet = { pool, max, n, i, foe, shown:{캐릭터:true}, pick:{캐릭터:'hold'|'bind'|'stitch'}, eff, stop, joint:{id, off:{역할:ms}}|null, ready:{역할:true}, jn }
export const DUET = {
  hold: { name: '각주 보류', desc: '‘지우기’를 뒤로 미룬다. 이번 라운드 신한령의 ★은 횟수도 반동도 없다' },
  bind: { name: '무형의 구속', desc: '‘빠져나가기’를 붙든다. 이번 라운드 두 사람의 공격이 반드시 맞고 피해 1.2배' },
  stitch: { name: '제본의 선', desc: '‘쏟아 내리기’를 꿰맨다. 두 사람이 회복하고 이번 라운드 받는 피해 절반' },
};
export const DUET_FOE = { erase: { name: '지우기', by: 'hold', desc: 'MP와 합을 하얗게 지운다' }, slip: { name: '빠져나가기', by: 'bind', desc: '이쪽의 판정이 크게 깎이고 장막이 한 칸 찬다' }, pour: { name: '쏟아 내리기', by: 'stitch', desc: '두 사람이 크게 다친다' } };
export const BEAT_GAP = 700; // 하나, 둘, 셋, 지금

const clueOf = (q) => Object.fromEntries(Object.keys(q.not).map((c) => [c, { not: q.not[c], t: q.tell[c] }]));
export function newDuet(D) {
  return { pool: D.start ?? 4, max: D.max ?? 10, cost: D.cost ?? 2, n: 0, i: 0, foe: D.seq[0].foe, clue: clueOf(D.seq[0]), shown: {}, pick: {}, eff: null, stop: false, joint: null, ready: {}, jn: 0, word: D.word || '합', cut: D.cut || [], tell: D.tellLabel || '제 쪽에서 본 것을 말한다', jname: D.joint?.name || '합동 오의', jlabel: D.joint?.label || '둘이 같이 넘긴다' };
}
export const duetCut = (D) => (D.cut.length ? D.cut[Math.min(D.cut.length - 1, D.n)] : 1);

export function installDuet(Battle) {
  Object.assign(Battle.prototype, {
    duetSay(key, me) {
      const L = [].concat(this.def.duet?.text?.[key] || []);
      if (!L.length) return;
      const d = this.b.duet;
      const said = ((d.said ||= {})[key] = (d.said[key] || 0) + 1);
      const t = (Array.isArray(L[0]) ? L[(said - 1) % L.length] : L).map((x) => String(x).replaceAll('{me}', me?.name || ''));
      for (const x of t) this.desc(x);
      this.narrate(t);
    },
    duetAct(role, a) {
      const b = this.b, d = b?.duet, u = this.unit(role);
      if (!d || b.step !== 'declare' || !u || u.dead) return;
      const y = this.partnerOf(u);
      if (a.how === 'tell') {
        if (d.shown[u.charId] || !y) return;
        d.shown[u.charId] = true;
        this.duetSay('read', u);
        this.mark(`${u.name}이(가) 알려 준다: 「${DUET_FOE[d.clue[u.charId].not].name}」는 아니다`);
        return this.host.emit();
      }
      if (a.how === 'ready') {
        if (d.pool < d.max || d.joint || !y || y.dead) return;
        if (d.ready[role]) delete d.ready[role]; else d.ready[role] = true;
        if (d.ready[u.id] && d.ready[y.id]) {
          d.ready = {};
          d.joint = { id: (d.jid = (d.jid || 0) + 1), off: {} };
          const id = d.joint.id;
          // 한 사람이 못 누르고 끊겨도 싸움이 멈추지 않는다
          setTimeout(() => { if (this.b === b && d.joint?.id === id) { for (const x of this.livingPlayers()) d.joint.off[x.id] ??= 1500; this.duetJoint(); } }, 9000);
        }
        return this.host.emit();
      }
      if (a.how === 'beat') {
        if (!d.joint || a.id !== d.joint.id || d.joint.off[role] != null) return;
        d.joint.off[role] = Math.max(-1500, Math.min(1500, Math.round(Number(a.off) || 0)));
        if (this.livingPlayers().every((x) => d.joint.off[x.id] != null)) return this.duetJoint();
        return this.host.emit();
      }
      if (!DUET[a.how]) return;
      if (d.pick[u.charId] === a.how) delete d.pick[u.charId]; else d.pick[u.charId] = a.how;
      this.host.emit();
    },
    // 둘이 한 박자에 넘긴다. 어긋난 만큼 약해질 뿐 헛되지는 않는다
    duetJoint() {
      const b = this.b, d = b.duet, J = this.def.duet.joint;
      if (!d.joint || b.over) return;
      const off = Object.values(d.joint.off);
      d.joint = null;
      const gap = Math.max(...off) - Math.min(...off), worst = Math.max(...off.map(Math.abs));
      const q = gap <= 160 && worst <= 260 ? 'one' : gap <= 420 && worst <= 700 ? 'near' : 'late';
      d.pool = 0;
      d.jn += 1;
      const us = this.livingPlayers();
      b.cutin = { id: (b.cutin?.id || 0) + 1, who: us.map((u) => u.name).join(' · '), charId: us[0]?.charId, name: J.name, kind: 'blast', line: J.cut || '', at: Date.now() };
      this.mark(`합동 오의 「${J.name}」! ${{ one: '한 박자.', near: '거의 한 박자.', late: '박자가 조금 어긋났다.' }[q]} (두 손의 차이 ${(gap / 1000).toFixed(2)}초)`);
      for (const t of J.text[q]) this.desc(t);
      this.narrate(J.text[q]);
      const boss = this.unit('boss');
      if (boss && !boss.dead) {
        if (b.veil > 0 && b.broken <= 0) this.cutVeil(J.veil ?? 2, us[0]);
        const x = this.damage(boss, Math.round(boss.maxHp * J.dmg[q] / 100), true, true);
        this.line(`→ ${this.nm(boss)}에게 ${x} 피해. HP ${boss.hp}/${boss.maxHp}`);
        this.checkDown(boss);
      }
      for (const m of this.living().filter((x) => x.kind === 'minion')) { const x = this.damage(m, Math.round(m.maxHp * 0.7), true, true); this.line(`→ ${this.nm(m)}: ${x} 피해.`); this.checkDown(m); }
      this.gauge(`duet:${q}`);
      this.gauge('duet:joint');
      this.host.s.flags[`joint_${q}`] = true;
      if (this.isOver()) return this.endNow();
      this.host.emit();
    },
    // 선언이 다 모이면: 고른 콤보가 같은가, 상대의 수에 맞는가
    duetOpen() {
      const b = this.b, d = b.duet, D = this.def.duet;
      const us = this.livingPlayers();
      const picks = us.map((u) => d.pick[u.charId]);
      const how = picks[0];
      d.eff = null;
      d.stop = false;
      d.reso = b.res.length;
      if (us.length && how && picks.every((x) => x === how)) {
        const cost = d.cost + (us.length < 2 ? 1 : 0);
        if (d.pool < cost) { this.duetSay('poor'); this.line(`→ ${d.word}이(가) 모자란다 (${d.pool}/${cost})`); } else {
          d.pool -= cost;
          d.eff = how;
          d.stop = DUET_FOE[d.foe].by === how;
          this.mark(`콤보 「${DUET[how].name}」! ${d.word} -${cost} → ${d.pool}`);
          this.duetSay(how);
          if (how === 'stitch') for (const u of us) { const h = Math.min(u.maxHp - u.hp, Math.round(u.maxHp * (D.heal ?? 0.09))); if (h > 0) { u.hp += h; this.pop(u, `+${h}`, 'heal'); this.line(`→ ${u.name} HP +${h}`); } }
          if (d.stop) {
            d.n += 1;
            this.mark(`상대의 수 「${DUET_FOE[d.foe].name}」를 읽었다. 상대가 받는 피해 ${Math.round(duetCut(d) * 100)}%`);
            this.gauge('duet:right');
          } else this.duetSay('wrong');
        }
      } else if (picks.some(Boolean) && us.length > 1) { d.pool = Math.max(0, d.pool - 1); this.duetSay('split'); this.line(`→ 손이 엇갈렸다. ${d.word} -1 → ${d.pool}`); }
      if (!d.stop && d.foe === 'slip') { this.duetSay('slip'); this.line('→ 이번 라운드 두 사람의 판정 -6'); }
    },
    duetHit(u) { const d = this.b.duet; return d && u.kind === 'player' && b_open(this.b) && !d.stop && d.foe === 'slip' ? -6 : 0; },
    duetSure(u, t) { return Boolean(this.b.duet && this.b.duet.eff === 'bind' && u.kind === 'player' && t.side === 'enemy'); },
    duetMul(u) { return this.b.duet && this.b.duet.eff === 'bind' && u.kind === 'player' ? 1.2 : 1; },
    duetFree(u) { return Boolean(this.b.duet && this.b.duet.eff === 'hold' && u.kind === 'player'); },
    // 상하면 같이 문다: 한 사람이 맞은 것을 둘이 나눈다
    duetShare(t, dmg) {
      const d = this.b.duet, D = this.def.duet;
      if (d.eff === 'stitch') dmg = Math.ceil(dmg / 2);
      const y = this.partnerOf(t);
      if (!y || y.dead || dmg < 2) return dmg;
      const part = Math.min(Math.floor(dmg * (D.share ?? 0.4)), Math.max(0, y.hp - 1));
      if (part < 1) return dmg;
      y.hp -= part;
      this.pop(y, `-${part}`, 'hurt');
      this.line(`→ 같이 문다. ${y.name}이(가) ${part}을(를) 나눠 받는다. HP ${y.hp}/${y.maxHp}`);
      return dmg - part;
    },
    // 카드·동료가 합을 보태거나 상대의 수를 알려 준다
    duetFx(fx) {
      const d = this.b.duet;
      if (fx.duet) { d.pool = Math.max(0, Math.min(d.max, d.pool + fx.duet)); this.line(`→ ${d.word} ${fx.duet > 0 ? '+' : ''}${fx.duet} → ${d.pool}/${d.max}`); }
      if (fx.duetShow) { d.next = true; this.line('→ 다음 라운드에는 상대의 수가 둘 다에게 보인다'); }
    },
    duetTick() {
      const b = this.b, d = b.duet, D = this.def.duet;
      const us = this.livingPlayers();
      const boss = this.unit('boss');
      if (!d.stop && us.length && boss && !boss.dead && !(boss.status?.stun > 0)) {
        if (d.foe === 'erase') {
          this.duetSay('erase');
          for (const u of us) { const m = Math.min(u.mp, D.mp ?? 18); u.mp -= m; this.line(`→ ${u.name}: MP -${m} (${u.mp}/${u.maxMp})`); }
          d.pool = Math.max(0, d.pool - 2);
          this.line(`→ ${d.word} -2 → ${d.pool}`);
        } else if (d.foe === 'pour') {
          this.duetSay('pour');
          for (const u of us) { const x = this.damage(u, Math.max(1, Math.round(u.maxHp * (D.hurt ?? 0.09) * (d.eff === 'stitch' ? 0.5 : 1))), true, true); this.line(`→ ${u.name}: ${x} 피해. HP ${u.hp}/${u.maxHp}`); this.checkDown(u); }
        } else if (b.broken <= 0 && b.veil < b.veilMax) { b.veil += 1; this.line(`→ 장막이 한 칸 찬다. ${b.veil}/${b.veilMax}`); }
        this.gauge('duet:miss');
      }
      if (this.isOver()) return;
      const add = (this.livingPlayers().length > 1 ? D.gain ?? 2 : 1) + (d.reso ? 1 : 0) + (d.stop ? 1 : 0);
      d.pool = Math.min(d.max, d.pool + add);
      this.line(`▣ ${d.word} +${add} → ${d.pool}/${d.max}${d.pool >= d.max ? '. 합동 오의를 쓸 수 있다' : ''}`);
      d.i += 1;
      d.foe = D.seq[d.i % D.seq.length].foe;
      d.clue = clueOf(D.seq[d.i % D.seq.length]);
      d.shown = this.livingPlayers().length < 2 ? Object.fromEntries(b.units.filter((x) => x.charId).map((x) => [x.charId, true])) : {};
      if (d.next) { d.shown = Object.fromEntries(b.units.filter((x) => x.charId).map((x) => [x.charId, true])); d.next = false; }
      d.pick = {};
      d.ready = {};
      d.eff = null;
      d.stop = false;
    },
  });
}
// 선언이 끝나고 풀리는 동안에만 판정이 깎인다
const b_open = (b) => b.step !== 'declare';
