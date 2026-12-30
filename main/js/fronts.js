// 분산 지휘: 여러 곳이 한꺼번에 무너질 때, 두 사람이 한 턴에 한 곳씩 맡아 막는다
// node.fronts = {
//   clock:[시,분], step:분, turns, more:[{if,n,text}], notes:{charId:글}, moveCost:{charId:n}, leave:{charId:true},
//   places:[{id,label,sub,need,hold,holdName,workName, states:[0..hold], doneText, both, acts:[{id,label,desc,who,if,stat,dc,work,hold,mp,hp,ok:[[..]],bad:[[..]],best:[[..]]}],
//            starts:[{if,hold,work,text}], end:{done:{flag,when,text},lost:{..},part:{..}} }],
//   events:[{turn,if,text,place,hold,work,all}], helpers:[{id,name,desc,uses,from,if,work,hold,text:{place:[..]}}] }
import { statVal, checkBonus, statName } from './rules.js';

const clone = (x) => JSON.parse(JSON.stringify(x));

export function frontTurns(node, ctx, meets) {
  return node.fronts.turns + (node.fronts.more || []).filter((m) => meets(m.if, ctx)).reduce((a, m) => a + m.n, 0);
}

export function newFronts(node, ctx, meets) {
  const F = node.fronts;
  const f = { turn: 1, max: frontTurns(node, ctx, meets), p: {}, at: {}, picks: {}, kept: {}, used: {}, help: {}, said: {}, log: [], over: false, busy: false };
  for (const pl of F.places) {
    const st = { work: 0, hold: pl.hold };
    for (const s of pl.starts || []) if (meets(s.if, ctx)) { st.hold = Math.min(pl.hold, st.hold + (s.hold || 0)); st.work += s.work || 0; }
    f.p[pl.id] = st;
  }
  return f;
}

export const frontClock = (node, turn) => {
  const [h, m] = node.fronts.clock;
  const t = h * 60 + m + (turn - 1) * node.fronts.step;
  return `${Math.floor(t / 60) % 24}:${String(t % 60).padStart(2, '0')}`;
};

export const frontOpen = (st) => !st.done && !st.lost;

export function frontActs(pl, charId, ctx, meets) {
  return pl.acts.filter((a) => (!a.who || a.who === charId) && meets(a.if, ctx));
}

export function frontHelpers(node, f, ctx, meets) {
  return (node.fronts.helpers || []).filter((h) => meets(h.if, ctx) && f.turn >= (h.from || 1) && (f.help[h.id] || 0) < (h.uses || 1));
}

export function installFronts(GameHost, { meets, ctxUnion, fillText, other }) {
  Object.assign(GameHost.prototype, {
    frontsOf(j, node) {
      return (j.f ||= newFronts(node, ctxUnion(this.s), meets));
    },

    async onFronts(role, a) {
      const p = this.s.players[role];
      const j = this.s.joint;
      if (!j || j.node !== p.at || p.dead) return;
      const node = this.node(j.node);
      if (node.type !== 'fronts') return;
      const f = this.frontsOf(j, node);
      if (f.over || f.busy) return;
      const F = node.fronts;
      if (a.op === 'pick') {
        const pl = F.places.find((x) => x.id === a.place);
        const act = pl && frontActs(pl, p.charId, this.ctx(role), meets).find((x) => x.id === a.act);
        if (!act || !frontOpen(f.p[pl.id])) return;
        const cur = f.picks[role];
        if (cur && cur.p === pl.id && cur.a === act.id) delete f.picks[role];
        else f.picks[role] = { p: pl.id, a: act.id };
        if (cur) f.ready = {}; // 정한 것을 바꾸면 상대도 다시 확인한다. 처음 고를 때는 상대의 결정을 그대로 둔다
        else if (f.ready) delete f.ready[role];
        return this.emit();
      }
      if (a.op === 'help') {
        const h = frontHelpers(node, f, ctxUnion(this.s), meets).find((x) => x.id === a.id);
        const pl = F.places.find((x) => x.id === a.place);
        if (!h || !pl || !frontOpen(f.p[pl.id])) return;
        f.help[h.id] = (f.help[h.id] || 0) + 1;
        const st = f.p[pl.id];
        st.hold = Math.min(pl.hold, st.hold + (h.hold || 0));
        st.work = Math.min(pl.need, st.work + (h.work || 0));
        this.frontLog(f, { k: 'help', place: pl.id, who: h.name, label: h.act || h.name, text: [].concat(h.text?.[pl.id] || h.text?.any || []), work: h.work || 0, hold: h.hold || 0 });
        if (h.flag) this.s.flags[h.flag.replace('{place}', pl.id)] = true;
        this.frontCheck(node, f);
        for (const r of Object.keys(f.picks)) if (!frontOpen(f.p[f.picks[r].p])) delete f.picks[r];
        return this.emit();
      }
      if (a.op !== 'go') return;
      const alive = this.alive();
      if (!f.picks[role]) return;
      (f.ready ||= {})[role] = true;
      if (!alive.every((r) => f.ready[r] && f.picks[r])) return this.emit();
      f.busy = true;
      this.emit();
      await this.frontTurn(node, f, alive);
      f.busy = false;
      j.done = {};
      this.emit();
    },

    frontLog(f, e) {
      e.turn = f.turn;
      e.text = (e.text || []).map((t) => (typeof t === 'string' ? t : t.t));
      f.log.push(e);
      if (f.log.length > 24) f.log.shift();
      for (const r of this.alive()) {
        this.journal(r, { k: 'choice', t: `${e.head || (e.who ? `${e.who}: ${e.label}` : e.label)}` });
        if (e.text.length) this.journalLines(r, e.text);
      }
    },

    async frontTurn(node, f, alive) {
      const F = node.fronts;
      const name = (r) => this.s.players[r].char.name;
      const here = {};
      for (const r of alive) (here[f.picks[r].p] ||= []).push(r);
      const next = {};
      for (const r of alive) {
        const p = this.s.players[r];
        const pk = f.picks[r];
        const pl = F.places.find((x) => x.id === pk.p);
        const act = pl.acts.find((x) => x.id === pk.a);
        const st = f.p[pl.id];
        const moved = f.at[r] && f.at[r] !== pl.id;
        let out = 'success';
        let roll = null;
        if (act.stat) {
          const keys = [].concat(act.stat);
          const stat = keys.reduce((a, k) => (statVal(p.char, k) > statVal(p.char, a) ? k : a), keys[0]);
          const die = await this.roll(20);
          const bonus = checkBonus(statVal(p.char, stat));
          const total = die + bonus;
          out = die === 20 ? 'crit' : die === 1 ? 'fail' : total >= act.dc ? 'success' : 'fail';
          roll = { stat: statName(stat), die, bonus, total, dc: act.dc, out };
        }
        const cost = moved ? F.moveCost?.[p.charId] || 0 : 0;
        const together = here[pl.id].length > 1 && here[pl.id][0] === r ? 1 : 0;
        let work = 0;
        let hold = 0;
        if (out === 'fail') work = Math.max(0, (act.work || 0) - 1 - cost);
        else {
          work = Math.max(0, (act.work || 0) + (out === 'crit' ? 1 : 0) + together - cost);
          hold = act.hold || 0;
        }
        st.work = Math.min(pl.need, st.work + work);
        st.hold = Math.min(pl.hold, st.hold + hold);
        const kind = out === 'fail' ? 'bad' : out === 'crit' && act.best ? 'best' : 'ok';
        const key = `${pl.id}/${act.id}/${kind}`;
        const pool = act[kind] || act.ok;
        const n = f.said[key] || 0;
        f.said[key] = n + 1;
        const text = [].concat(pool[n % pool.length]).map((t) => fillText(t, this.s, r));
        if (moved && cost && F.moveText?.[p.charId]) text.unshift(F.moveText[p.charId][(f.moves = (f.moves || 0) + 1) % F.moveText[p.charId].length]);
        if (together && pl.both?.length) text.push(fillText(pl.both[(f.pair = (f.pair || 0) + 1) % pl.both.length], this.s, r));
        this.applyEffects(r, { mp: act.mp || 0, hp: (act.hp || 0) + (out === 'fail' ? act.failHp ?? -3 : 0) });
        if (act.flag && out !== 'fail') this.s.flags[act.flag] = true;
        this.frontLog(f, { k: 'act', place: pl.id, by: r, who: name(r), label: fillText(act.label, this.s, r), roll, text, work, hold });
        f.at[r] = pl.id;
        if (F.leave?.[p.charId]) next[pl.id] = true;
      }
      // 아무도 없는 곳은 한 칸씩 무너진다. 줄을 세워 두고 떠난 곳은 한 번 버틴다
      const fell = [];
      for (const pl of F.places) {
        const st = f.p[pl.id];
        if (!frontOpen(st) || here[pl.id]) continue;
        if (st.work >= pl.need) continue;
        if (f.kept[pl.id]) { f.kept[pl.id] = false; fell.push({ id: pl.id, kept: true }); continue; }
        st.hold -= 1;
        fell.push({ id: pl.id });
      }
      for (const id of Object.keys(next)) f.kept[id] = true;
      f.fell = fell;
      this.frontCheck(node, f);
      f.picks = {};
      f.ready = {};
      f.turn += 1;
      if (!f.over && f.turn <= f.max) {
        const ctx = ctxUnion(this.s);
        for (const ev of F.events || []) {
          if (ev.turn !== f.turn || (ev.if && !meets(ev.if, ctx))) continue;
          for (const pl of F.places) {
            if (!ev.all && ev.place !== pl.id) continue;
            const st = f.p[pl.id];
            if (!frontOpen(st)) continue;
            st.hold = Math.min(pl.hold, st.hold + (ev.hold || 0));
            st.work = Math.min(pl.need, st.work + (ev.work || 0));
          }
          this.frontLog(f, { k: 'event', label: ev.label || '무전', head: ev.label || '무전', place: ev.place, text: ev.text, work: ev.work || 0, hold: ev.hold || 0 });
        }
        this.frontCheck(node, f);
      }
      if (!f.over && (f.turn > f.max || F.places.every((pl) => !frontOpen(f.p[pl.id])))) this.frontEnd(node, f);
    },

    // 다 해낸 곳과 무너진 곳을 가른다
    frontCheck(node, f) {
      for (const pl of node.fronts.places) {
        const st = f.p[pl.id];
        if (!frontOpen(st)) continue;
        if (st.work >= pl.need) { st.done = f.turn; this.frontLog(f, { k: 'done', place: pl.id, label: `${pl.label}: ${pl.workName} 완료`, text: [].concat(pl.doneText || []) }); }
        else if (st.hold <= 0) { st.hold = 0; st.lost = f.turn; this.frontLog(f, { k: 'lost', place: pl.id, label: `${pl.label}: ${pl.holdName}이(가) 다했다`, text: [].concat(pl.lostText || []) }); }
      }
      if (!f.over && node.fronts.places.every((pl) => !frontOpen(f.p[pl.id]))) this.frontEnd(node, f);
    },

    frontEnd(node, f) {
      if (f.over) return;
      f.over = true;
      for (const pl of node.fronts.places) {
        const st = f.p[pl.id];
        const kind = st.done ? 'done' : st.lost ? 'lost' : 'part';
        const e = pl.end?.[kind];
        for (const x of [e, ...(pl.end?.also || []).filter((y) => st.hold >= (y.minHold ?? -9) && st.hold <= (y.maxHold ?? 99))].filter(Boolean)) {
          for (const fl of [].concat(x.flag || [])) this.s.flags[fl] = true;
          if (x.fx) for (const r of this.alive()) this.applyEffects(r, clone(x.fx));
        }
      }
    },
  });
  void other;
}
