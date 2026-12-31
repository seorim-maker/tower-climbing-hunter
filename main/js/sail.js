// 방향이 뒤바뀐 바다 (본 게임 23챕터). 한 사람은 키를 잡고(밖이 안 보인다) 한 사람은 뱃머리에 선다(키가 안 보인다)
// node.sail = {
//   helm:'taeha', look:'hanryeong', how:{charId:글}, bump: 부딪혔을 때 최대 체력 비율,
//   cmds:[{id:'fwd'|'left'|'right'|'back', label}], dirs:{N,S,W,E: 뱃머리에서 부르는 말}, speeds:[{id,n,label,desc}],
//   tide:{n, more:[{if,n,text}], label, text:[[글]…]}, luck:{dc, label, ok:[글], bad:[글]},
//   gates:[{id,name,sub,w,h,start:[x,y],exits:[x…],rocks:[[x,y,종류]…],path:[[x,y]…](발자국),map:{명령:방향},turns,radio:[{t:글,cmd}],enter:{charId:[글]},pass:[글],forced:[글],bump:[[글]…]}],
//   lostWord, end:[{max, flag, fx, text}] }
// 상태 j.sl = { g, t, x, y, lost, pick:{helm,speed}, log:[{g,cmd,n,dir,steps,bump,edge,told:{helm,look}}], known:{명령:true}, tide, luck:[관문], trail:[[x,y]], over, end }
const STEP = { N: [0, -1], S: [0, 1], W: [-1, 0], E: [1, 0] };

export function newSail(node, ok = () => false) {
  const S = node.sail;
  const G = S.gates[0];
  return { g: 0, t: 0, x: G.start[0], y: G.start[1], lost: 0, pick: {}, log: [], known: {}, tide: (S.tide?.n || 0) + (S.tide?.more || []).filter((m) => ok(m.if)).reduce((a, m) => a + m.n, 0), luck: [], trail: [[...G.start]], over: false, end: null };
}
// 라디오: 처음에 한 줄, 두 번 움직일 때마다 한 줄씩 더 들린다
export const sailRadio = (G, m) => (G.radio || []).slice(0, 1 + Math.floor(m.t / 2));
// 이 사람이 아는 것: 명령 → 방향
export function sailKnown(S, m, who, alone = false) {
  const G = S.gates[m.g];
  const out = {};
  if (!G) return out;
  for (const c of Object.keys(m.known)) out[c] = G.map[c];
  for (const e of m.log) if (e.g === m.g && e.dir && (alone || (e.told.helm && e.told.look))) out[e.cmd] = e.dir;
  if (alone || who === S.helm) for (const r of sailRadio(G, m)) if (r.cmd) out[r.cmd] = G.map[r.cmd];
  return out;
}

export function installSail(GameHost, { meets, ctxUnion, fillText }) {
  Object.assign(GameHost.prototype, {
    onSail(role, a) {
      const p = this.s.players[role];
      const j = this.s.joint;
      if (!j || j.node !== p.at || p.dead) return;
      const node = this.node(j.node);
      if (node.type !== 'sail') return;
      const S = node.sail;
      const m = (j.sl ||= newSail(node, (c) => meets(c, ctxUnion(this.s))));
      if (m.over) return;
      const live = this.alive();
      const alone = live.length < 2;
      const isHelm = alone || p.charId === S.helm, isLook = alone || p.charId === S.look;
      const G = S.gates[m.g];
      const last = m.log.filter((e) => e.g === m.g).pop();
      if (a.op === 'back') { if (isHelm) delete m.pick.helm; if (isLook) delete m.pick.speed; return this.emit(); }
      if (a.op === 'call') { // 방금 돌린 키 / 방금 배가 간 쪽을 소리친다
        if (!last || !last.dir) return;
        if (isHelm) last.told.helm = true;
        if (isLook) last.told.look = true;
        return this.emit();
      }
      if (a.op === 'tide' && isHelm && m.tide > 0) {
        const know = sailKnown(S, m, S.helm, alone);
        const c = S.cmds.find((x) => !know[x.id]) || S.cmds.find((x) => !m.known[x.id]);
        if (!c) return;
        m.tide -= 1;
        m.known[c.id] = true;
        m.said = { kind: 'tide', cmd: c.id, dir: G.map[c.id], n: (m.tides = (m.tides || 0) + 1) };
        return this.emit();
      }
      if (a.op === 'luck' && isLook && S.luck && !m.luck.includes(m.g)) {
        m.luck.push(m.g);
        const lk = live.map((r) => this.s.players[r]).find((q) => alone || q.charId === S.look);
        const die = 1 + Math.floor(Math.random() * 20), bonus = Math.round((lk.char.stats?.luck ?? lk.char.extra?.luck ?? 20) / 5);
        const ok = die === 20 || (die !== 1 && die + bonus >= S.luck.dc);
        const c = S.cmds.find((x) => G.map[x.id] === 'N');
        if (ok) m.known[c.id] = true;
        m.said = { kind: 'luck', ok, cmd: c.id, dir: 'N', roll: `d20(${die}) + ${bonus} = ${die + bonus} / ${S.luck.dc}` };
        return this.emit();
      }
      if (a.op === 'helm' && isHelm && S.cmds.some((c) => c.id === a.cmd)) m.pick.helm = a.cmd;
      else if (a.op === 'speed' && isLook && S.speeds.some((x) => x.id === a.id)) m.pick.speed = a.id;
      else return;
      if (m.pick.helm && m.pick.speed) this.sailMove(node, m, live);
      return this.emit();
    },
    sailMove(node, m, live) {
      const S = node.sail, G = S.gates[m.g];
      const n = S.speeds.find((x) => x.id === m.pick.speed).n;
      const dir = G.map[m.pick.helm];
      const e = { g: m.g, cmd: m.pick.helm, sp: m.pick.speed, n, dir: n ? dir : null, steps: 0, bump: false, edge: false, told: { helm: false, look: false } };
      m.pick = {};
      m.said = null;
      let pass = false;
      const hurt = (pct) => { for (const r of live) { const q = this.s.players[r]; const d = Math.min(Math.max(0, q.hp - 1), Math.max(1, Math.round((q.maxHp || 100) * pct))); q.hp -= d; e.hurt = Math.max(e.hurt || 0, d); } };
      for (let i = 0; i < n; i += 1) {
        const [dx, dy] = STEP[dir];
        const x = m.x + dx, y = m.y + dy;
        if (y < 0 && G.exits.includes(m.x)) { pass = true; e.steps += 1; break; }
        const rock = (G.rocks || []).find((r) => r[0] === x && r[1] === y);
        if (rock) { e.bump = rock[2] || 'rock'; m.lost += 1; m.bumps = (m.bumps || 0) + 1; hurt(S.bump ?? 0.05); break; }
        if (x < 0 || x >= G.w || y < 0 || y >= G.h) { e.edge = true; break; }
        m.x = x; m.y = y; e.steps += 1;
        m.trail.push([x, y]);
      }
      m.t += 1;
      if (e.bump) e.said = m.bumps;
      if (!pass && m.t >= G.turns) { e.forced = true; m.lost += 2; hurt((S.bump ?? 0.05) * 0.8); pass = true; }
      e.pass = pass;
      m.log.push(e);
      if (!pass) return;
      const said = e.forced ? G.forced : G.pass;
      for (const r of live) this.journalLines(r, [].concat(said || []).map((t) => fillText(t, this.s, r)));
      m.g += 1;
      m.t = 0;
      m.known = {};
      const N = S.gates[m.g];
      if (N) { m.x = N.start[0]; m.y = N.start[1]; m.trail = [[...N.start]]; return; }
      m.over = true;
      const i = (S.end || []).findIndex((x) => m.lost <= (x.max ?? 99));
      const end = S.end?.[i];
      m.end = i;
      if (!end) return;
      for (const f of [].concat(end.flag || [])) this.s.flags[f] = true;
      if (end.fx) for (const r of live) this.applyEffects(r, JSON.parse(JSON.stringify(end.fx)));
      for (const r of live) this.journalLines(r, (end.text || []).map((t) => fillText(t, this.s, r)));
    },
  });
}
