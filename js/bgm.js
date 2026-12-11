// 배경음악. 음원 파일 없이 브라우저(Web Audio)에서 직접 연주한다.
// 분위기: calm(로비, 야영지), story(이야기), explore(탐색), tension(긴장), battle(전투), boss(보스), victory(승리)

const midi = (n) => 440 * 2 ** ((n - 69) / 12);
const STORAGE_KEY = 'tower-hunter.bgm';

// 코드 진행 (미디 번호)
const CHORDS = {
  calm: [[48, 55, 60, 64, 71], [45, 52, 57, 60, 67], [41, 48, 53, 57, 64], [43, 50, 55, 59, 62]],
  story: [[50, 57, 62, 65, 69], [46, 53, 58, 62, 65], [41, 48, 53, 57, 60], [48, 55, 60, 64, 67]],
  explore: [[45, 52, 57, 60, 64], [41, 48, 53, 57, 60], [43, 50, 55, 59, 62], [40, 47, 52, 56, 59]],
  tension: [[38, 45, 50, 53], [38, 44, 50, 53], [37, 44, 49, 52], [38, 45, 50, 56]],
  battle: [[45, 52, 57, 60], [41, 48, 53, 57], [43, 50, 55, 59], [44, 52, 56, 59]],
  boss: [[45, 52, 57, 60], [46, 53, 58, 61], [45, 52, 57, 60], [43, 50, 55, 58]],
  victory: [[48, 55, 60, 64, 67], [53, 57, 60, 65, 69], [55, 59, 62, 67, 71], [48, 55, 60, 64, 72]],
};

const MOODS = {
  calm: { bpm: 72, swing: 0 },
  story: { bpm: 64, swing: 0 },
  explore: { bpm: 84, swing: 0.1 },
  tension: { bpm: 66, swing: 0 },
  battle: { bpm: 152, swing: 0 },
  boss: { bpm: 164, swing: 0 },
  victory: { bpm: 120, swing: 0, once: true, then: 'calm' },
};

class Bgm {
  constructor() {
    this.ctx = null;
    this.mood = null;
    this.wanted = 'calm';
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}');
    this.volume = typeof saved.volume === 'number' ? saved.volume : 0.5;
    this.muted = Boolean(saved.muted);
    this.step = 0;
    this.nextTime = 0;
    this.timer = null;
    this.listeners = [];
  }

  // 브라우저는 사용자가 한 번 클릭해야 소리를 낼 수 있다.
  unlock() {
    if (this.ctx) {
      if (this.ctx.state === 'suspended') this.ctx.resume();
      return;
    }
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return;
    this.ctx = new AC();
    const ctx = this.ctx;
    this.master = ctx.createGain();
    this.master.gain.value = this.muted ? 0 : this.volume * 0.5;
    this.master.connect(ctx.destination);
    this.bus = ctx.createGain();
    this.bus.connect(this.master);
    // 공간감을 주는 딜레이
    this.delay = ctx.createDelay(1);
    this.delay.delayTime.value = 0.33;
    const fb = ctx.createGain();
    fb.gain.value = 0.28;
    const wet = ctx.createGain();
    wet.gain.value = 0.25;
    this.delay.connect(fb).connect(this.delay);
    this.delay.connect(wet).connect(this.master);
    this.noiseBuf = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate);
    const d = this.noiseBuf.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    this.play(this.wanted, true);
  }

  onChange(fn) {
    this.listeners.push(fn);
  }

  savePrefs() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify({ volume: this.volume, muted: this.muted }));
    for (const fn of this.listeners) fn(this);
  }

  setMuted(m) {
    this.muted = m;
    if (this.master) this.master.gain.setTargetAtTime(m ? 0 : this.volume * 0.5, this.ctx.currentTime, 0.1);
    this.savePrefs();
  }

  setVolume(v) {
    this.volume = v;
    if (this.master && !this.muted) this.master.gain.setTargetAtTime(v * 0.5, this.ctx.currentTime, 0.05);
    this.savePrefs();
  }

  play(mood, force = false) {
    if (!MOODS[mood]) return;
    this.wanted = mood;
    if (!this.ctx || (mood === this.mood && !force)) return;
    const ctx = this.ctx;
    // 이전 곡은 페이드아웃
    const old = this.bus;
    old.gain.setTargetAtTime(0, ctx.currentTime, 0.4);
    setTimeout(() => old.disconnect(), 2500);
    this.bus = ctx.createGain();
    this.bus.gain.value = 0;
    this.bus.gain.setTargetAtTime(1, ctx.currentTime + 0.2, 0.5);
    this.bus.connect(this.master);
    this.mood = mood;
    this.step = 0;
    this.nextTime = ctx.currentTime + 0.25;
    clearInterval(this.timer);
    this.timer = setInterval(() => this.schedule(), 25);
  }

  schedule() {
    const ctx = this.ctx;
    const m = MOODS[this.mood];
    const stepDur = 60 / m.bpm / 4; // 16분음표
    while (this.nextTime < ctx.currentTime + 0.12) {
      const s = this.step;
      if (m.once && s >= 64) {
        this.play(m.then);
        return;
      }
      const t = this.nextTime + (s % 2 ? m.swing * stepDur : 0);
      this[`v_${this.mood}`](s, t, stepDur);
      this.step += 1;
      this.nextTime += stepDur;
    }
  }

  // ---------- 소리 재료 ----------

  tone(freq, t, dur, { type = 'sine', gain = 0.1, attack = 0.01, release = 0.1, cutoff = 0, send = 0, detune = 0 } = {}) {
    const ctx = this.ctx;
    const o = ctx.createOscillator();
    o.type = type;
    o.frequency.value = freq;
    o.detune.value = detune;
    const g = ctx.createGain();
    g.gain.setValueAtTime(0, t);
    g.gain.linearRampToValueAtTime(gain, t + attack);
    g.gain.setValueAtTime(gain, t + Math.max(attack, dur - release));
    g.gain.linearRampToValueAtTime(0, t + dur);
    let node = o;
    if (cutoff) {
      const f = ctx.createBiquadFilter();
      f.type = 'lowpass';
      f.frequency.value = cutoff;
      o.connect(f);
      node = f;
    }
    node.connect(g).connect(this.bus);
    if (send) {
      const sg = ctx.createGain();
      sg.gain.value = send;
      g.connect(sg).connect(this.delay);
    }
    o.start(t);
    o.stop(t + dur + 0.05);
  }

  noise(t, dur, { gain = 0.1, hp = 2000, lp = 0 } = {}) {
    const ctx = this.ctx;
    const src = ctx.createBufferSource();
    src.buffer = this.noiseBuf;
    const f = ctx.createBiquadFilter();
    f.type = 'highpass';
    f.frequency.value = hp;
    const g = ctx.createGain();
    g.gain.setValueAtTime(gain, t);
    g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    let node = src.connect(f);
    if (lp) {
      const l = ctx.createBiquadFilter();
      l.type = 'lowpass';
      l.frequency.value = lp;
      node = node.connect(l);
    }
    node.connect(g).connect(this.bus);
    src.start(t);
    src.stop(t + dur + 0.02);
  }

  kick(t, gain = 0.5) {
    const ctx = this.ctx;
    const o = ctx.createOscillator();
    const g = ctx.createGain();
    o.frequency.setValueAtTime(140, t);
    o.frequency.exponentialRampToValueAtTime(40, t + 0.15);
    g.gain.setValueAtTime(gain, t);
    g.gain.exponentialRampToValueAtTime(0.0001, t + 0.25);
    o.connect(g).connect(this.bus);
    o.start(t);
    o.stop(t + 0.3);
  }

  pad(chord, t, dur, gain = 0.035, type = 'triangle') {
    for (const n of chord) {
      this.tone(midi(n), t, dur, { type, gain, attack: dur * 0.3, release: dur * 0.4, cutoff: 1800, send: 0.3, detune: -6 });
      this.tone(midi(n), t, dur, { type, gain: gain * 0.6, attack: dur * 0.3, release: dur * 0.4, cutoff: 1800, detune: 7 });
    }
  }

  // ---------- 분위기별 연주 (s: 16분음표 번호, t: 시각, d: 16분음표 길이) ----------

  v_calm(s, t, d) {
    const ch = CHORDS.calm[Math.floor(s / 16) % 4];
    if (s % 16 === 0) this.pad(ch, t, d * 16, 0.03);
    if (s % 2 === 0) {
      const seq = [0, 2, 4, 3, 1, 4, 2, 3];
      this.tone(midi(ch[seq[(s / 2) % 8]] + 12), t, d * 3, { gain: 0.05, release: d * 2, send: 0.5 });
    }
  }

  v_story(s, t, d) {
    const ch = CHORDS.story[Math.floor(s / 16) % 4];
    if (s % 16 === 0) {
      this.pad(ch, t, d * 16, 0.035, 'sine');
      this.tone(midi(ch[0] - 12), t, d * 16, { type: 'sine', gain: 0.08, attack: 0.5, release: 1 });
    }
    if (s % 16 === 4 || s % 16 === 10) this.tone(midi(ch[3] + 12), t, d * 6, { type: 'sine', gain: 0.035, attack: 0.05, release: d * 4, send: 0.6 });
  }

  v_explore(s, t, d) {
    const ch = CHORDS.explore[Math.floor(s / 16) % 4];
    if (s % 16 === 0) {
      this.pad(ch.slice(1), t, d * 16, 0.022);
      this.tone(midi(ch[0] - 12), t, d * 14, { type: 'triangle', gain: 0.1, attack: 0.02, release: 0.4, cutoff: 600 });
    }
    const arp = [0, 2, 3, 4, 3, 2, 1, 2];
    if (s % 2 === 0) this.tone(midi(ch[arp[(s / 2) % 8]] + 12), t, d * 2, { type: 'triangle', gain: 0.045, release: d, send: 0.45 });
    if (s % 8 === 4) this.noise(t, 0.05, { gain: 0.02, hp: 6000 });
  }

  v_tension(s, t, d) {
    const ch = CHORDS.tension[Math.floor(s / 16) % 4];
    if (s % 16 === 0) {
      this.tone(midi(ch[0] - 12), t, d * 16, { type: 'sawtooth', gain: 0.05, attack: 0.8, release: 1, cutoff: 300 });
      this.pad(ch.slice(1), t, d * 16, 0.018, 'sine');
    }
    // 심장 박동
    if (s % 8 === 0) this.kick(t, 0.35);
    if (s % 8 === 2) this.kick(t, 0.2);
    if (s % 32 === 22) this.tone(midi(ch[3] + 24), t, d * 3, { type: 'sine', gain: 0.03, send: 0.7 });
  }

  v_battle(s, t, d) {
    const bar = Math.floor(s / 16) % 4;
    const ch = CHORDS.battle[bar];
    const k = s % 16;
    // 베이스: 8분음표로 몰아치기
    if (k % 2 === 0) {
      const bassSeq = [0, 0, 12, 0, 0, 10, 12, 7];
      this.tone(midi(ch[0] - 12 + bassSeq[k / 2]), t, d * 1.8, { type: 'sawtooth', gain: 0.07, release: 0.05, cutoff: 900 });
    }
    // 드럼
    if (k === 0 || k === 6 || k === 10) this.kick(t, 0.45);
    if (k === 4 || k === 12) this.noise(t, 0.12, { gain: 0.12, hp: 1500 });
    if (k % 2 === 1) this.noise(t, 0.03, { gain: 0.03, hp: 7000 });
    // 리드 스탭
    if (k === 0 || k === 3 || k === 6) for (const n of ch.slice(1)) this.tone(midi(n + 12), t, d * 1.5, { type: 'square', gain: 0.018, release: 0.05, cutoff: 2500 });
    if (bar === 3 && k >= 12 && k % 1 === 0) this.tone(midi(ch[3] + 12 + (k - 12) * 2), t, d, { type: 'square', gain: 0.02, cutoff: 3000 });
  }

  v_boss(s, t, d) {
    const bar = Math.floor(s / 16) % 4;
    const ch = CHORDS.boss[bar];
    const k = s % 16;
    // 베이스: 16분음표, 무거운 톱니파
    const bassSeq = [0, 0, 0, 12, 0, 0, 1, 0, 0, 0, 0, 12, 0, 1, 0, 3];
    this.tone(midi(ch[0] - 12 + bassSeq[k]), t, d * 0.9, { type: 'sawtooth', gain: 0.06, release: 0.03, cutoff: 700 });
    this.tone(midi(ch[0] - 24 + bassSeq[k]), t, d * 0.9, { type: 'square', gain: 0.03, release: 0.03, cutoff: 300 });
    // 드럼
    if (k % 4 === 0) this.kick(t, 0.55);
    if (k === 4 || k === 12) this.noise(t, 0.18, { gain: 0.15, hp: 1200 });
    if (k % 2 === 1) this.noise(t, 0.03, { gain: 0.035, hp: 8000 });
    // 불길한 코드
    if (k === 0) this.pad(ch.slice(1).map((n) => n + 12), t, d * 16, 0.02, 'sawtooth');
    if (bar % 2 === 1 && (k === 8 || k === 10 || k === 11)) this.tone(midi(ch[2] + 24), t, d * 2, { type: 'square', gain: 0.025, cutoff: 2500, send: 0.3 });
  }

  v_victory(s, t, d) {
    const ch = CHORDS.victory[Math.floor(s / 16) % 4];
    const k = s % 16;
    const fanfare = [0, null, null, 1, 2, null, 3, null, 4, null, null, null, 3, 4, null, null];
    const idx = fanfare[k];
    if (idx !== null && idx !== undefined) this.tone(midi(ch[idx] + 12), t, d * 3, { type: 'square', gain: 0.035, release: d * 2, cutoff: 3500, send: 0.3 });
    if (k === 0) {
      this.pad(ch, t, d * 16, 0.03);
      this.kick(t, 0.4);
    }
    if (k === 8) this.noise(t, 0.3, { gain: 0.06, hp: 4000 });
  }
}

export const bgm = new Bgm();
