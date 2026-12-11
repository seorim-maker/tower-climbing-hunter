// 두 사람이 함께 굴리는 주사위. 어느 쪽도 결과를 미리 알거나 바꿀 수 없다.
// 1) 각자 비밀값을 만들고 그 해시(약속)만 먼저 보낸다.
// 2) 상대의 약속을 받은 뒤에 비밀값을 공개한다.
// 3) 상대의 비밀값이 약속과 맞는지 확인하고, 두 비밀값을 합쳐 결과를 만든다.
// 방장이 굴림을 시작하면 참가자는 자동으로 함께 굴린다.

const enc = new TextEncoder();

function hex(buf) {
  return Array.from(new Uint8Array(buf), (b) => b.toString(16).padStart(2, '0')).join('');
}

async function sha256(text) {
  return hex(await crypto.subtle.digest('SHA-256', enc.encode(text)));
}

export class SharedDice {
  // send: 상대에게 메시지를 보내는 함수. role: 'host' | 'guest'
  constructor(send, role) {
    this.send = send;
    this.role = role;
    this.rolls = new Map();
    this.onAutoRoll = null; // 참가자가 방장의 굴림에 자동으로 참여할 때 알림
  }

  _entry(id) {
    if (!this.rolls.has(id)) {
      let resolve, reject;
      const promise = new Promise((res, rej) => { resolve = res; reject = rej; });
      this.rolls.set(id, { id, promise, resolve, reject, started: false });
    }
    return this.rolls.get(id);
  }

  // 굴림 하나를 시작하거나 참여한다. 1~sides 사이 정수를 돌려준다.
  async roll(id, sides) {
    const e = this._entry(id);
    if (e.started) return e.promise;
    e.started = true;
    e.sides = sides;
    e.secret = hex(crypto.getRandomValues(new Uint8Array(32)));
    e.myHash = await sha256(e.secret);
    this.send({ t: 'dice-c', id, sides, hash: e.myHash });
    this._maybeReveal(e);
    this._maybeFinish(e);
    return e.promise;
  }

  async handle(msg) {
    if (msg.t === 'dice-c') {
      if (typeof msg.id !== 'string' || typeof msg.hash !== 'string') return;
      const e = this._entry(msg.id);
      if (e.theirHash) return;
      e.theirHash = msg.hash;
      if (!e.started && this.role === 'guest') {
        this.onAutoRoll?.(msg.id, msg.sides);
        this.roll(msg.id, msg.sides);
        return;
      }
      this._maybeReveal(e);
    } else if (msg.t === 'dice-r') {
      const e = this._entry(msg.id);
      if (e.theirSecret || typeof msg.secret !== 'string') return;
      e.theirSecret = msg.secret;
      this._maybeFinish(e);
    }
  }

  _maybeReveal(e) {
    if (e.started && e.myHash && e.theirHash && !e.revealed) {
      e.revealed = true;
      this.send({ t: 'dice-r', id: e.id, secret: e.secret });
    }
  }

  async _maybeFinish(e) {
    if (!e.revealed || !e.theirSecret || e.done) return;
    e.done = true;
    if ((await sha256(e.theirSecret)) !== e.theirHash) {
      e.reject(new Error('상대의 주사위 값이 약속과 달라요. 조작이 의심됩니다.'));
      return;
    }
    // 순서가 같도록 방장 비밀값을 앞에 둔다.
    const [a, b] = this.role === 'host' ? [e.secret, e.theirSecret] : [e.theirSecret, e.secret];
    const digest = await sha256(`${a}:${b}:${e.id}`);
    const n = parseInt(digest.slice(0, 12), 16);
    e.resolve((n % e.sides) + 1);
  }
}

// 공동 주사위로 얻은 씨앗값으로 돌리는 작은 난수 생성기 (장면 순서 섞기용)
export function seededRandom(seed) {
  let t = seed >>> 0;
  return () => {
    t += 0x6d2b79f5;
    let r = Math.imul(t ^ (t >>> 15), 1 | t);
    r ^= r + Math.imul(r ^ (r >>> 7), 61 | r);
    return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
  };
}
