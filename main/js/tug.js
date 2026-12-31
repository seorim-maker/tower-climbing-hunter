// 줄다리기: 두 사람이 줄의 양 끝에 선다 (본 게임 22챕터). battle.js가 def.tug를 보면 켠다
// def.tug = { ends:{east:캐릭터, west:캐릭터}, names:{east:'동편', west:'서편'}, goal: 팽팽함의 끝, edge: 몇 칸 끌려가면 넘어가나,
//   loads:[{side:1|-1, w:0|1|2}] (1 = 동편으로 기운다. 라운드마다 차례로), sees:{캐릭터:'side'|'weight'}, read:{side:{'1':글,'-1':글}, weight:{0:글,1:글,2:글}},
//   cut:[팽팽함에 따라 적이 받는 피해 비율], hurt: 끌려갔을 때 최대 체력 비율, tell:{label, text:[[글]…]},
//   even|lean|drag:[[글]…], awake:{text, dmgPct, broken, heal, ally, mark}, after:{heal, text} }
// 상태 b.tug = { pos, ten, goal, edge, i, load, pick:{캐릭터:'pull'|'hold'|'loose'}, shown:{side,weight}, awake, cut, names, ends, sees, read, tell }
export const TUG_WORD = { pull: '당긴다', hold: '버틴다', loose: '푼다' };
const GAIN = { pull: 2, hold: 1, loose: 0 };

export function newTug(D) {
  return { pos: 0, ten: 0, goal: D.goal || 10, edge: D.edge || 3, i: 0, load: { ...D.loads[0] }, pick: {}, shown: {}, awake: false,
    cut: D.cut || [], names: D.names || { east: '동편', west: '서편' }, ends: D.ends, sees: D.sees, read: D.read, tell: D.tell?.label || '줄로 알린다' };
}
// 팽팽한 만큼 상대가 받는 피해가 커진다
export function tugCut(T) { return T.awake || !T.cut.length ? 1 : T.cut[Math.min(T.cut.length - 1, Math.floor((T.ten / T.goal) * T.cut.length))]; }

export function installTug(Battle) {
  Object.assign(Battle.prototype, {
    tugSay(key, list, me) {
      const L = [].concat(list || []);
      if (!L.length) return;
      const T = this.b.tug;
      const said = ((T.said ||= {})[key] = (T.said[key] || 0) + 1);
      const t = (Array.isArray(L[0]) ? L[(said - 1) % L.length] : L).map((x) => String(x).replaceAll('{me}', me?.name || ''));
      for (const x of t) this.desc(x);
      this.narrate(t);
    },
    // 줄을 어떻게 할지 고른다 (주 행동·보조 행동과 따로, 선언하는 동안 언제든 바꿀 수 있다)
    tugPick(role, how) {
      const b = this.b, T = b?.tug, u = this.unit(role);
      if (!T || T.awake || b.step !== 'declare' || !u || u.dead || !TUG_WORD[how]) return;
      T.pick[u.charId] = how;
      this.host.emit();
    },
    // 제가 아는 반쪽(기우는 쪽·실린 무게)을 상대에게 알린다
    tugCall(role) {
      const b = this.b, T = b?.tug, u = this.unit(role), y = u && this.partnerOf(u);
      const what = T && u && T.sees[u.charId];
      if (!what || T.awake || b.step !== 'declare' || u.dead || !y || T.shown[what]) return;
      T.shown[what] = true;
      this.tugSay('tell', this.def.tug.tell?.text, u);
      this.mark(`${u.name}이(가) 줄로 알린다: ${this.tugRead(what)}`);
      this.host.emit();
    },
    tugRead(what) { const T = this.b.tug; return T.read[what][String(T.load[what === 'side' ? 'side' : 'w'])]; },
    tugTick() {
      const b = this.b, T = b.tug, D = this.def.tug;
      if (!T) return;
      const us = this.livingPlayers();
      const heal = (u, pct) => { const h = Math.min(u.maxHp - u.hp, Math.round(u.maxHp * pct)); if (h > 0) { u.hp += h; this.pop(u, `+${h}`, 'heal'); this.line(`→ ${u.name}: 비를 맞는다. HP +${h}`); } };
      if (T.awake) {
        this.tugSay('after', D.after?.text);
        for (const u of us) heal(u, D.after?.heal ?? 0.05);
        return;
      }
      const how = (id) => (us.some((u) => u.charId === id) ? T.pick[id] || 'hold' : 'hold');
      const e = how(T.ends.east), w = how(T.ends.west);
      const push = { pull: 1, hold: 0, loose: -1 };
      const load = T.load.side * T.load.w;
      const was = T.pos;
      T.pos += load + push[e] - push[w];
      const nm = (id) => b.units.find((x) => x.charId === id)?.name || '';
      this.line(`⇄ 저울추가 ${load ? `${load > 0 ? T.names.east : T.names.west}으로 ${Math.abs(load)}칸` : '제자리에서 흔들렸다'}. ${nm(T.ends.east)}: ${TUG_WORD[e]}, ${nm(T.ends.west)}: ${TUG_WORD[w]}`);
      const gain = GAIN[e] + GAIN[w];
      const off = Math.abs(T.pos);
      const side = T.pos > 0 ? T.names.east : T.names.west;
      if (off >= T.edge) {
        T.ten = Math.max(0, T.ten - 2);
        this.tugSay('drag', D.drag);
        this.mark(`줄이 ${side}으로 넘어갔다. 팽팽함 ${T.ten}/${T.goal}`);
        for (const u of us) { const d = this.damage(u, Math.max(1, Math.round(u.maxHp * (D.hurt ?? 0.08))), true, true); this.line(`→ ${u.name}: 줄에 끌려갔다. ${d} 피해. HP ${u.hp}/${u.maxHp}`); this.checkDown(u); }
        T.pos = Math.sign(T.pos);
        this.gauge('tug:drag');
      } else if (off <= 1) {
        T.ten = Math.min(T.goal, T.ten + gain);
        this.tugSay('even', D.even);
        this.mark(`매듭이 가운데에 있다. 팽팽함 +${gain} → ${T.ten}/${T.goal}. 상대가 받는 피해 ${Math.round(tugCut(T) * 100)}%`);
        this.gauge('tug:even');
      } else {
        const g = Math.floor(gain / 2);
        T.ten = Math.min(T.goal, T.ten + g);
        this.tugSay('lean', D.lean);
        this.mark(`매듭이 ${side}으로 ${off}칸 기울었다${off > Math.abs(was) ? '. 한 칸만 더 가면 넘어간다' : ''}. 팽팽함 +${g} → ${T.ten}/${T.goal}`);
        this.gauge('tug:lean');
      }
      if (this.isOver()) return;
      if (T.ten >= T.goal) return this.tugAwake();
      T.i += 1;
      T.load = { ...D.loads[T.i % D.loads.length] };
      T.pick = {};
      T.shown = {};
      if (this.livingPlayers().length < 2) { T.load.w = Math.min(1, T.load.w); T.shown = { side: true, weight: true }; }
    },
    tugAwake() {
      const b = this.b, T = b.tug, A = this.def.tug.awake || {};
      T.awake = true;
      T.pos = 0;
      const boss = this.unit('boss');
      this.tugSay('awake', A.text);
      for (const u of this.livingPlayers()) { const h = Math.min(u.maxHp - u.hp, Math.round(u.maxHp * (A.heal ?? 0.2))); if (h > 0) { u.hp += h; this.pop(u, `+${h}`, 'heal'); this.line(`→ ${u.name} HP +${h}`); } }
      if (boss && !boss.dead) {
        b.veil = 0;
        b.broken = A.broken ?? 2;
        this.pop(boss, 'BREAK!', 'crit');
        this.mark(A.mark || `${this.nm(boss)}의 장막이 깨졌다. BREAK!`);
        if (A.dmgPct) { const d = this.damage(boss, Math.round(boss.maxHp * A.dmgPct / 100), true, true); this.line(`→ ${this.nm(boss)}에게 ${d} 피해. HP ${boss.hp}/${boss.maxHp}`); this.checkDown(boss); }
      }
      const al = A.ally && this.allyDef(A.ally);
      if (al && !b.allies.some((x) => x.id === al.id)) b.allies.push({ id: al.id, name: al.name, note: al.note || '', plan: null, by: null, turn: 0, cool: {}, acts: al.acts.map((x) => ({ id: x.id, label: x.label, desc: x.desc || '' })) });
      this.gauge('tug:all');
    },
  });
}
