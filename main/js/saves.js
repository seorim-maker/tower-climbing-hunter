// 저장 창고. 이야기가 길어지면 저장 하나가 몇 MB가 되어 localStorage(주소 하나에 5MB, 데모와 같이 씀)에 다 들어가지 않는다.
// 그래서 IndexedDB에 두고, 화면은 메모리에 읽어 둔 것(cache)을 본다. IndexedDB를 못 쓰는 브라우저에서는 예전처럼 localStorage에 쓴다.
const DB = 'tower-hunter-main', STORE = 'saves';

const open = () => new Promise((resolve, reject) => {
  const q = indexedDB.open(DB, 1);
  q.onupgradeneeded = () => q.result.createObjectStore(STORE);
  q.onsuccess = () => resolve(q.result);
  q.onerror = () => reject(q.error);
  q.onblocked = () => reject(new Error('blocked'));
});
const run = (db, mode, fn) => new Promise((resolve, reject) => {
  const tx = db.transaction(STORE, mode), out = fn(tx.objectStore(STORE));
  tx.oncomplete = () => resolve(out?.result);
  tx.onerror = tx.onabort = () => reject(tx.error);
});

export class SaveBox {
  constructor(key, slots) { this.key = key; this.slots = slots; this.cache = {}; this.db = null; this.busy = {}; this.again = {}; this.onFail = null; }

  readLocal() { try { return JSON.parse(localStorage.getItem(this.key)) || {}; } catch { return {}; } }

  // 처음 한 번: 창고를 열고, localStorage에 있던 예전 저장을 옮긴다. 옮긴 것이 확인된 뒤에만 예전 자리를 비운다.
  async init() {
    const old = this.readLocal();
    this.cache = { ...old };
    try {
      this.db = await open();
      for (const k of this.slots) {
        const v = await run(this.db, 'readonly', (st) => st.get(k));
        if (v && !((old[k]?.at || 0) > (v.at || 0))) this.cache[k] = v;
      }
      const moved = this.slots.filter((k) => old[k]);
      if (moved.length) {
        for (const k of moved) await run(this.db, 'readwrite', (st) => st.put(this.cache[k], k));
        const back = await Promise.all(moved.map((k) => run(this.db, 'readonly', (st) => st.get(k))));
        if (back.every((v, i) => v?.at === this.cache[moved[i]].at)) localStorage.removeItem(this.key);
      }
    } catch (e) {
      console.warn('저장 창고를 열지 못해 예전 자리에 저장해요', e);
      this.db = null;
    }
    return this;
  }

  all() { return this.cache; }

  put(slot, save) { this.cache[slot] = save; this.flush(slot); }

  del(slot) { delete this.cache[slot]; this.flush(slot); }

  // 쓰는 도중에 또 바뀌면, 다 쓴 다음에 마지막 것만 한 번 더 쓴다
  async flush(slot) {
    if (!this.db) return this.flushLocal();
    if (this.busy[slot]) { this.again[slot] = true; return; }
    this.busy[slot] = true;
    try {
      do {
        this.again[slot] = false;
        const v = this.cache[slot];
        await run(this.db, 'readwrite', (st) => (v ? st.put(v, slot) : st.delete(slot)));
      } while (this.again[slot]);
    } catch (e) {
      console.warn('저장하지 못했어요', e);
      this.onFail?.();
    }
    this.busy[slot] = false;
  }

  flushLocal() { try { localStorage.setItem(this.key, JSON.stringify(this.cache)); } catch { this.onFail?.(); } }
}

// ---------- 동료에게 보내는 상태: 지난번과 달라진 칸만 ----------
// 일지(journal)는 거의 덧붙기만 하므로 늘어난 부분만(고친 줄이 있으면 rewrite로 그 줄부터), 나머지 칸은 글자로 바꿔 견주어 달라진 것만 보낸다.
const ROLES = ['host', 'guest'];

export class StateSender {
  constructor() { this.reset(); }
  reset() { this.last = null; this.seq = 0; }
  // 이미 보낸 일지 한 줄이 고쳐졌다: 다음에는 그 줄부터 다시 보낸다
  rewrite(role, idx) { if (this.last) this.last.j[role] = Math.min(this.last.j[role], idx); }
  pack(s) {
    const full = !this.last;
    if (full) this.last = { s: {}, host: {}, guest: {}, j: { host: 0, guest: 0 } };
    const L = this.last;
    const diff = (obj, seen, skip) => {
      const set = {}, del = [];
      for (const [k, v] of Object.entries(obj)) {
        if (k === skip || v === undefined) continue;
        const str = JSON.stringify(v);
        if (str === seen[k]) continue;
        seen[k] = str; set[k] = v;
      }
      for (const k of Object.keys(seen)) if (obj[k] === undefined) { delete seen[k]; del.push(k); }
      return del.length ? { set, del } : { set };
    };
    const out = { t: 'state', full, seq: ++this.seq, s: diff(s, L.s, 'players'), p: {}, jt: {} };
    for (const r of ROLES) {
      out.p[r] = diff(s.players[r], L[r], 'journal');
      const n = s.players[r].journal.length, from = L.j[r] <= n ? L.j[r] : 0;
      out.jt[r] = { from, add: s.players[r].journal.slice(from) };
      L.j[r] = n;
    }
    return out;
  }
}

export class StateReceiver {
  constructor() { this.cur = null; this.seq = 0; }
  // 앞의 것이 하나라도 비면 null (처음부터 다시 받는다)
  unpack(m) {
    if (!m.full && (!this.cur || m.seq !== this.seq + 1)) return null;
    const base = m.full ? { players: { host: {}, guest: {} } } : this.cur;
    const put = (old, d) => { const o = { ...old, ...d.set }; for (const k of d.del || []) delete o[k]; return o; };
    const next = put(base, m.s);
    next.players = {};
    for (const r of ROLES) {
      const mine = base.players[r].journal || [], d = m.jt[r];
      if (d.from > mine.length) return null;
      next.players[r] = put(base.players[r], m.p[r]);
      next.players[r].journal = d.from === mine.length ? mine.concat(d.add) : mine.slice(0, d.from).concat(d.add);
    }
    this.cur = next; this.seq = m.seq;
    return next;
  }
}
