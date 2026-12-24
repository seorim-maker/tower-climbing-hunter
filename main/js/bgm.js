// 배경음악. 음원 파일 없이 브라우저(Web Audio)에서 직접 연주한다.
// 이야기: calm, story, explore, tension, daily, horror, uncanny, sea, storm, festival, victory,
//         train(눈 덮인 열차), mystery(조사), dusk(지는 해), elegy(작별), theatre(극장),
//         home(지상의 일상), afterglow(층을 넘긴 뒤의 여운), dread(폭풍 전)
// 전투: battle(일반), boss(기본 보스), boss_king, boss_mimic, boss_duel(결투), boss_smile, boss_beast,
//       boss_white(백색), boss_firedog(불개), boss_curtain(막)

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
  daily: [[53, 57, 60, 64, 67], [52, 55, 59, 62, 65], [50, 53, 57, 60, 64], [55, 59, 62, 65, 69]],
  sea: [[50, 57, 62, 66, 69], [52, 59, 64, 68, 71], [47, 54, 59, 62, 66], [45, 52, 57, 61, 64]],
  festival: [[50, 57, 62, 66], [48, 55, 60, 64], [45, 52, 57, 60], [47, 54, 59, 62]],
};

const MOODS = {
  calm: { bpm: 72 },
  story: { bpm: 64 },
  explore: { bpm: 84, swing: 0.1 },
  tension: { bpm: 66 },
  daily: { bpm: 86, swing: 0.18 },
  horror: { bpm: 60 },
  uncanny: { bpm: 96 },
  sea: { bpm: 70 },
  storm: { bpm: 120 },
  festival: { bpm: 128 },
  battle: { bpm: 152 },
  boss: { bpm: 164 },
  boss_king: { bpm: 150 },
  boss_mimic: { bpm: 138 },
  boss_duel: { bpm: 172 },
  boss_smile: { bpm: 176 },
  boss_beast: { bpm: 146 },
  victory: { bpm: 120, once: true, then: 'calm' },
  train: { bpm: 92 },
  mystery: { bpm: 76 },
  dusk: { bpm: 66 },
  elegy: { bpm: 56 },
  theatre: { bpm: 88 },
  home: { bpm: 80, swing: 0.15 },
  afterglow: { bpm: 60 },
  dread: { bpm: 58 },
  boss_white: { bpm: 168 },
  boss_firedog: { bpm: 150 },
  boss_curtain: { bpm: 160 },
};

// 의뢰한 새 곡이 아직 없을 때 대신 틀 곡
// 음원은 데모와 같은 폴더(../bgm)를 같이 쓴다. 새 곡이 오면 그 이름으로 파일만 넣으면 된다
const BGM_FALLBACK = {
  bgm_45_spring_seoul: 'bgm_25_office_daily',
  bgm_46_seoul_night_lights: 'bgm_34_after_rain_hangang',
  bgm_47_gate_rush: 'bgm_29_gate_battle',
  bgm_48_rank_break: 'bgm_39_named_foe',
  bgm_49_smiling_calamity: 'bgm_30_white_eyed_smile',
  bgm_50_margin_notes: 'bgm_14_farewell_table',
  bgm_51_blank_page: 'bgm_32_veil_ruins',
  bgm_52_handshake: 'bgm_31_world_front',
  bgm_53_storybook_city: 'bgm_16_floor74_banquet',
  bgm_54_curtain_call: 'bgm_17_final_boss',
  bgm_55_quiet_evidence: 'bgm_20_three_stamps',
  bgm_56_fog_sea: 'bgm_32_veil_ruins',
  bgm_57_neon_river: 'bgm_36_night_pursuit',
  bgm_58_harbour_sun: 'bgm_26_maneria_store',
  bgm_59_red_border: 'bgm_12_sand_labyrinth',
  bgm_60_winter_rail: 'bgm_36_night_pursuit',
  bgm_61_unsent_words: 'bgm_14_farewell_table',
  bgm_62_fog_island: 'bgm_35_white_garden',
  bgm_63_perfect_tea: 'bgm_28_pandora_auction',
  bgm_64_seven_banners: 'bgm_33_last_battle',
  bgm_65_lullaby_village: 'bgm_35_white_garden',
  bgm_66_last_page: 'bgm_33_last_battle',
  bgm_67_main_title: 'bgm_31_world_front',
  bgm_68_main_ending: 'bgm_34_after_rain_hangang',
};
const BGM_MISSING = new Set();
// wav가 아닌 곡 (긴 가사 곡은 스테레오 mp3가 더 작고 좋다)
const BGM_EXT = { bgm_67_main_title: 'mp3' };

class Bgm {
  constructor() {
    this.ctx = null;
    this.mood = null;
    this.wanted = 'calm';
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}'); } catch { saved = {}; }
    this.volume = typeof saved.volume === 'number' ? saved.volume : 0.5;
    this.muted = Boolean(saved.muted);
    this.step = 0;
    this.nextTime = 0;
    this.timer = null;
    this.listeners = [];
  }

  // 브라우저는 사용자가 한 번 클릭해야 소리를 낼 수 있다.
  unlock() {
    if (this.audio && this.audio.paused) { const a = this.audio; a.play().then(() => { if (this.audio !== a) a.pause(); else this.fade(a, this.muted ? 0 : this.volume, 900); }).catch(() => {}); }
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
    // 전투 곡이 커져도 찢어지지 않게
    this.comp = ctx.createDynamicsCompressor();
    this.comp.threshold.value = -14;
    this.comp.ratio.value = 4;
    this.master.connect(this.comp).connect(ctx.destination);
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
    if (!/^bgm_/.test(this.wanted || '')) this.play(this.wanted, true);
  }

  onChange(fn) {
    this.listeners.push(fn);
  }

  savePrefs() {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify({ volume: this.volume, muted: this.muted })); } catch { /* 저장 공간 없음 */ }
    for (const fn of this.listeners) fn(this);
  }

  setMuted(m) {
    this.muted = m;
    if (this.audio) this.fade(this.audio, m ? 0 : this.volume, 300);
    if (this.master) this.master.gain.setTargetAtTime(m ? 0 : this.volume * 0.5, this.ctx.currentTime, 0.1);
    this.savePrefs();
  }

  setVolume(v) {
    this.volume = v;
    if (this.audio && !this.muted) { clearInterval(this.audio._fade); this.audio.volume = v; }
    if (this.master && !this.muted) this.master.gain.setTargetAtTime(v * 0.5, this.ctx.currentTime, 0.05);
    this.savePrefs();
  }

  // 음원 파일(bgm/<이름>.wav)로 트는 곡: <audio loop>로 장면마다 바꾼다
  playFile(name) {
    // 아직 받지 못한 곡(의뢰 중)은 비슷한 곡으로 대신 튼다
    if (BGM_MISSING.has(name) && BGM_FALLBACK[name]) name = BGM_FALLBACK[name];
    this.wanted = name;
    if (this.fileName === name && this.audio && !this.audio.paused) return;
    // 합성 곡은 멈춘다
    if (this.ctx && this.mood) {
      clearInterval(this.timer);
      this.bus.gain.setTargetAtTime(0, this.ctx.currentTime, 0.3);
      this.mood = null;
    }
    const old = this.audio;
    if (old) { old._dead = true; this.fade(old, 0, 700, () => { old.pause(); old.remove?.(); }); }
    const a = new Audio(`../bgm/${name}.${BGM_EXT[name] || 'wav'}`);
    a.loop = true;
    a.preload = 'auto';
    if (BGM_FALLBACK[name]) a.addEventListener('error', () => { BGM_MISSING.add(name); if (this.audio === a) { this.fileName = null; this.playFile(BGM_FALLBACK[name]); } }, { once: true });
    a.volume = 0;
    this.audio = a;
    this.fileName = name;
    a.play().then(() => {
      // 늦게 열린 곡: 그사이 다른 곡으로 바뀌었으면 틀지 않는다 (겹쳐 들리던 문제)
      if (this.audio !== a) { a.pause(); return; }
      this.fade(a, this.muted ? 0 : this.volume, 900);
    }).catch(() => { /* 클릭 전에는 못 튼다: unlock에서 다시 */ });
  }

  fade(a, to, ms, done) {
    clearInterval(a._fade);
    const from = a.volume;
    const t0 = performance.now();
    a._fade = setInterval(() => {
      const k = Math.min(1, (performance.now() - t0) / ms);
      a.volume = Math.max(0, Math.min(1, from + (to - from) * k));
      if (k >= 1) { clearInterval(a._fade); done?.(); }
    }, 40);
  }

  play(mood, force = false) {
    if (mood && /^bgm_/.test(mood)) return this.playFile(mood);
    if (this.audio) { const a = this.audio; this.audio = null; this.fileName = null; this.fade(a, 0, 600, () => a.pause()); }
    if (!MOODS[mood]) mood = mood?.startsWith('boss') ? 'boss' : 'story';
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
      const t = this.nextTime + (s % 2 ? (m.swing || 0) * stepDur : 0);
      this[`v_${this.mood}`](s, t, stepDur);
      this.step += 1;
      this.nextTime += stepDur;
    }
  }

  // ---------- 소리 재료 ----------

  // 필살기 컷인 효과음: 쓸어 올리는 바람 + 쾅 + 금속성 울림
  stinger() {
    if (!this.ctx || this.muted) return;
    try {
      const t = this.ctx.currentTime + 0.02;
      this.noise(t, 0.5, { gain: 0.16, hp: 800, attack: 0.35 });
      this.kick(t + 0.42, 0.7, 180);
      [523.25, 783.99, 1046.5].forEach((f, i) => this.tone(f, t + 0.42 + i * 0.03, 1.2, { type: 'sawtooth', gain: 0.035, attack: 0.005, release: 0.9, cutoff: 3200, send: 0.4 }));
    } catch { /* 소리를 못 내도 화면은 뜬다 */ }
  }

  tone(freq, t, dur, { type = 'sine', gain = 0.1, attack = 0.01, release = 0.1, cutoff = 0, send = 0, detune = 0, vibrato = 0, glide = 0 } = {}) {
    const ctx = this.ctx;
    const o = ctx.createOscillator();
    o.type = type;
    o.frequency.setValueAtTime(freq, t);
    if (glide) o.frequency.exponentialRampToValueAtTime(freq * glide, t + dur);
    o.detune.value = detune;
    if (vibrato) {
      const lfo = ctx.createOscillator();
      const lg = ctx.createGain();
      lfo.frequency.value = 5.5;
      lg.gain.value = vibrato;
      lfo.connect(lg).connect(o.frequency);
      lfo.start(t);
      lfo.stop(t + dur + 0.05);
    }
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

  noise(t, dur, { gain = 0.1, hp = 2000, lp = 0, attack = 0 } = {}) {
    const ctx = this.ctx;
    const src = ctx.createBufferSource();
    src.buffer = this.noiseBuf;
    const f = ctx.createBiquadFilter();
    f.type = 'highpass';
    f.frequency.value = hp;
    const g = ctx.createGain();
    if (attack) {
      g.gain.setValueAtTime(0.0001, t);
      g.gain.linearRampToValueAtTime(gain, t + attack);
    } else g.gain.setValueAtTime(gain, t);
    g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    let node = src.connect(f);
    if (lp) {
      const l = ctx.createBiquadFilter();
      l.type = 'lowpass';
      l.frequency.value = lp;
      node = node.connect(l);
    }
    node.connect(g).connect(this.bus);
    src.start(t, Math.random() * 0.5);
    src.stop(t + dur + 0.02);
  }

  kick(t, gain = 0.5, from = 140) {
    const ctx = this.ctx;
    const o = ctx.createOscillator();
    const g = ctx.createGain();
    o.frequency.setValueAtTime(from, t);
    o.frequency.exponentialRampToValueAtTime(40, t + 0.15);
    g.gain.setValueAtTime(gain, t);
    g.gain.exponentialRampToValueAtTime(0.0001, t + 0.25);
    o.connect(g).connect(this.bus);
    o.start(t);
    o.stop(t + 0.3);
  }

  snare(t, gain = 0.14) {
    this.noise(t, 0.16, { gain, hp: 1400 });
    this.tone(190, t, 0.08, { type: 'triangle', gain: gain * 0.6, release: 0.06 });
  }

  hat(t, gain = 0.035, open = false) {
    this.noise(t, open ? 0.18 : 0.035, { gain, hp: 8000 });
  }

  tom(t, pitch = 90, gain = 0.4) {
    const ctx = this.ctx;
    const o = ctx.createOscillator();
    const g = ctx.createGain();
    o.frequency.setValueAtTime(pitch * 1.6, t);
    o.frequency.exponentialRampToValueAtTime(pitch, t + 0.12);
    g.gain.setValueAtTime(gain, t);
    g.gain.exponentialRampToValueAtTime(0.0001, t + 0.4);
    o.connect(g).connect(this.bus);
    o.start(t);
    o.stop(t + 0.45);
  }

  // 종 (어긋난 배음을 겹쳐 쇳소리를 낸다)
  bell(n, t, dur = 3, gain = 0.06) {
    const f = midi(n);
    for (const [mul, g] of [[1, 1], [2.4, 0.5], [3.01, 0.35], [4.2, 0.2], [0.5, 0.4]]) {
      this.tone(f * mul, t, dur * (g + 0.3), { type: 'sine', gain: gain * g, attack: 0.002, release: dur * 0.8, send: 0.4 });
    }
  }

  // 오르간 (옥타브를 겹친 사각파)
  organ(n, t, dur, gain = 0.03) {
    for (const [o, g] of [[0, 1], [12, 0.6], [-12, 0.5], [19, 0.25]]) {
      this.tone(midi(n + o), t, dur, { type: 'square', gain: gain * g, attack: 0.01, release: 0.05, cutoff: 2600 });
    }
  }

  // 오르골 (짧고 높은 사인 + 배음)
  box(n, t, gain = 0.05, detune = 0) {
    this.tone(midi(n), t, 0.6, { type: 'sine', gain, attack: 0.003, release: 0.55, send: 0.5, detune });
    this.tone(midi(n + 12), t, 0.3, { type: 'sine', gain: gain * 0.3, attack: 0.003, release: 0.28, detune });
  }

  brass(n, t, dur, gain = 0.05) {
    this.tone(midi(n), t, dur, { type: 'sawtooth', gain, attack: 0.08, release: 0.15, cutoff: 1400, send: 0.15 });
    this.tone(midi(n), t, dur, { type: 'sawtooth', gain: gain * 0.6, attack: 0.1, release: 0.15, cutoff: 1000, detune: 9 });
  }

  pad(chord, t, dur, gain = 0.035, type = 'triangle') {
    for (const n of chord) {
      this.tone(midi(n), t, dur, { type, gain, attack: dur * 0.3, release: dur * 0.4, cutoff: 1800, send: 0.3, detune: -6 });
      this.tone(midi(n), t, dur, { type, gain: gain * 0.6, attack: dur * 0.3, release: dur * 0.4, cutoff: 1800, detune: 7 });
    }
  }

  // 'x.x.' 같은 문자열 패턴에서 k번째 칸이 칠 차례인지
  hit(pattern, k) {
    return pattern[k % pattern.length] === 'x';
  }

  // ---------- 이야기 ----------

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

  // 탑 밖의 하루: 느슨한 일렉 피아노와 가벼운 비트
  v_daily(s, t, d) {
    const ch = CHORDS.daily[Math.floor(s / 16) % 4];
    const k = s % 16;
    if (k === 0 || k === 7) for (const n of ch.slice(1)) this.tone(midi(n), t, d * 6, { type: 'sine', gain: 0.03, attack: 0.005, release: d * 5, send: 0.25, detune: 4 });
    if (k === 0) this.tone(midi(ch[0] - 12), t, d * 7, { type: 'triangle', gain: 0.09, release: 0.3, cutoff: 700 });
    if (k === 10) this.tone(midi(ch[0] - 5), t, d * 5, { type: 'triangle', gain: 0.07, release: 0.3, cutoff: 700 });
    if (k === 0 || k === 10) this.kick(t, 0.22, 110);
    if (k === 4 || k === 12) this.noise(t, 0.09, { gain: 0.045, hp: 2200, lp: 6000 });
    if (k % 2 === 0) this.hat(t, 0.018);
    const mel = [null, null, 4, null, 3, null, null, 2, null, null, 3, null, 1, null, null, null];
    const m = mel[k];
    if (m !== null && Math.floor(s / 16) % 2 === 1) this.tone(midi(ch[m] + 12), t, d * 3, { type: 'sine', gain: 0.035, release: d * 2, send: 0.4 });
  }

  // 무서운 층: 낮은 웅웅거림, 멀리서 들리는 오르골, 가끔 삐걱
  v_horror(s, t, d) {
    if (s % 32 === 0) {
      this.tone(midi(38), t, d * 32, { type: 'sawtooth', gain: 0.04, attack: 2, release: 2, cutoff: 220 });
      this.tone(midi(39), t, d * 32, { type: 'sine', gain: 0.03, attack: 2, release: 2 });
    }
    const tune = [74, null, 71, null, 74, null, 71, null, 69, 71, 72, null, null, null, null, null];
    const k = s % 64;
    if (k >= 32 && k < 48 && tune[k - 32] !== null) this.box(tune[k - 32], t, 0.03, -35 + Math.sin(s) * 20);
    if (s % 48 === 40) this.noise(t, 0.9, { gain: 0.05, hp: 300, lp: 1200, attack: 0.4 });
    if (s % 16 === 0) this.kick(t, 0.18, 70);
  }

  // 불쾌한 층: 지나치게 밝은 오르골 왈츠가 조금씩 어긋난다
  v_uncanny(s, t, d) {
    const bar = Math.floor(s / 12);
    const k = s % 12;
    const chords = [[60, 64, 67], [60, 64, 67], [59, 65, 67], [60, 64, 66]];
    const ch = chords[bar % 4];
    if (k === 0) this.tone(midi(ch[0] - 24), t, d * 3, { type: 'triangle', gain: 0.08, release: 0.1 });
    if (k === 4 || k === 8) for (const n of ch) this.tone(midi(n - 12), t, d * 2, { type: 'triangle', gain: 0.02, release: 0.05 });
    const mel = [76, null, 79, null, 84, null, 83, null, 79, null, 76, null];
    const n = mel[k];
    if (n !== null) this.box(n + (bar % 4 === 3 && k === 4 ? 1 : 0), t, 0.04, bar % 8 >= 4 ? 25 : 0);
  }

  // 바다: 파도 소리와 느린 분산화음
  v_sea(s, t, d) {
    const ch = CHORDS.sea[Math.floor(s / 32) % 4];
    if (s % 32 === 0) {
      this.pad(ch, t, d * 32, 0.022, 'sine');
      this.tone(midi(ch[0] - 12), t, d * 32, { type: 'sine', gain: 0.07, attack: 1.5, release: 2 });
    }
    if (s % 24 === 0) this.noise(t, 3.2, { gain: 0.05, hp: 400, lp: 2500, attack: 1.4 });
    const arp = [0, 2, 4, 3, 1, 3, 4, 2];
    if (s % 4 === 0) this.tone(midi(ch[arp[(s / 4) % 8]] + 12), t, d * 6, { type: 'sine', gain: 0.035, attack: 0.02, release: d * 5, send: 0.6 });
  }

  // 폭풍: 몰아치는 바람과 낮은 현
  v_storm(s, t, d) {
    const k = s % 12;
    const roots = [38, 38, 41, 36];
    const r = roots[Math.floor(s / 24) % 4];
    if (k % 3 === 0) this.tone(midi(r - 12), t, d * 2.5, { type: 'sawtooth', gain: 0.06, release: 0.05, cutoff: 500 });
    if (k === 0) this.tom(t, 70, 0.4);
    if (k === 6) this.tom(t, 60, 0.3);
    if (s % 24 === 0) this.noise(t, 2.5, { gain: 0.07, hp: 600, lp: 3000, attack: 1 });
    if (s % 24 === 12) this.tone(midi(r + 15), t, d * 10, { type: 'sawtooth', gain: 0.025, attack: 0.3, release: 0.5, cutoff: 1800, vibrato: 4 });
  }

  // 축제: 북과 밝은 피리
  v_festival(s, t, d) {
    const ch = CHORDS.festival[Math.floor(s / 16) % 4];
    const k = s % 16;
    if (this.hit('x..x..x.x..x..x.', k)) this.tom(t, k % 8 === 0 ? 80 : 110, 0.35);
    if (k % 2 === 0) this.hat(t, 0.025);
    if (k === 0 || k === 8) this.tone(midi(ch[0] - 12), t, d * 7, { type: 'triangle', gain: 0.08, release: 0.2, cutoff: 900 });
    const mel = [3, null, 2, 3, null, 1, 2, null, 3, null, 2, 1, null, 0, null, null];
    const m = mel[k];
    if (m !== null) this.tone(midi(ch[m] + 12), t, d * 1.8, { type: 'square', gain: 0.022, release: 0.05, cutoff: 3200, vibrato: 3 });
  }

  // ---------- 전투 ----------

  v_battle(s, t, d) {
    const bar = Math.floor(s / 16) % 4;
    const ch = CHORDS.battle[bar];
    const k = s % 16;
    if (k % 2 === 0) {
      const bassSeq = [0, 0, 12, 0, 0, 10, 12, 7];
      this.tone(midi(ch[0] - 12 + bassSeq[k / 2]), t, d * 1.8, { type: 'sawtooth', gain: 0.07, release: 0.05, cutoff: 900 });
    }
    if (k === 0 || k === 6 || k === 10) this.kick(t, 0.45);
    if (k === 4 || k === 12) this.snare(t);
    if (k % 2 === 1) this.hat(t, 0.03);
    if (k === 0 || k === 3 || k === 6) for (const n of ch.slice(1)) this.tone(midi(n + 12), t, d * 1.5, { type: 'square', gain: 0.018, release: 0.05, cutoff: 2500 });
  }

  v_boss(s, t, d) {
    const bar = Math.floor(s / 16) % 4;
    const ch = CHORDS.boss[bar];
    const k = s % 16;
    const bassSeq = [0, 0, 0, 12, 0, 0, 1, 0, 0, 0, 0, 12, 0, 1, 0, 3];
    this.tone(midi(ch[0] - 12 + bassSeq[k]), t, d * 0.9, { type: 'sawtooth', gain: 0.06, release: 0.03, cutoff: 700 });
    this.tone(midi(ch[0] - 24 + bassSeq[k]), t, d * 0.9, { type: 'square', gain: 0.03, release: 0.03, cutoff: 300 });
    if (k % 4 === 0) this.kick(t, 0.55);
    if (k === 4 || k === 12) this.snare(t, 0.16);
    if (k % 2 === 1) this.hat(t, 0.035);
    if (k === 0) this.pad(ch.slice(1).map((n) => n + 12), t, d * 16, 0.02, 'sawtooth');
    if (bar % 2 === 1 && (k === 8 || k === 10 || k === 11)) this.tone(midi(ch[2] + 24), t, d * 2, { type: 'square', gain: 0.025, cutoff: 2500, send: 0.3 });
  }

  // 77층 상복의 왕: 진노의 날 선율을 오르간이 몰아치고, 마디마다 조종이 운다
  v_boss_king(s, t, d) {
    const bar = Math.floor(s / 16);
    const k = s % 16;
    const roots = [50, 50, 46, 45, 50, 50, 48, 45];
    const r = roots[bar % 8];
    // 16분음표 베이스 오스티나토
    const ost = [0, 0, 12, 0, 0, 0, 13, 0, 0, 0, 12, 0, 1, 0, 3, 0];
    this.tone(midi(r - 12 + ost[k]), t, d * 0.9, { type: 'sawtooth', gain: 0.065, release: 0.03, cutoff: 800 });
    this.tone(midi(r - 24), t, d * 0.9, { type: 'square', gain: 0.025, release: 0.03, cutoff: 250 });
    // 드럼: 행진하는 장례
    if (this.hit('x..x..x.x.x..x..', k)) this.kick(t, 0.6);
    if (k === 4 || k === 12) this.snare(t, 0.17);
    if (bar % 4 === 3 && k >= 12) this.tom(t, 140 - (k - 12) * 15, 0.35);
    if (k % 2 === 1) this.hat(t, 0.03);
    if (k === 0) this.bell(r + 24, t, 2.6, bar % 2 ? 0.035 : 0.06);
    // 진노의 날 (중세 성가 선율)
    const dies = [62, 60, 62, 58, 60, 57, 58, 55, 57, 58, 57, 55, 53, 55, 57, 50];
    if (bar % 8 >= 4 && k % 4 === 0) {
      const n = dies[((bar % 4) * 4 + k / 4) % 16];
      this.organ(n + 12, t, d * 3.6, 0.022);
    }
    if (bar % 8 < 4 && (k === 0 || k === 6 || k === 10)) for (const n of [r + 12, r + 15, r + 19]) this.tone(midi(n), t, d * 2, { type: 'sawtooth', gain: 0.018, release: 0.05, cutoff: 2200 });
  }

  // 78층 열세 번째: 7박 단위로 어긋나는 박자, 단2도 불협, 숫자를 세는 오르골
  v_boss_mimic(s, t, d) {
    const k = s % 14;
    const bar = Math.floor(s / 14);
    const root = [45, 45, 44, 46][bar % 4];
    if (this.hit('x..x..x.x..x..', k)) this.kick(t, 0.55, 120);
    if (k === 6 || k === 13) this.snare(t, 0.15);
    if (k % 2 === 0) this.hat(t, 0.028);
    const ost = [0, 1, 0, 12, 0, 1, 0, 0, 1, 0, 13, 0, 1, 6];
    this.tone(midi(root - 12 + ost[k]), t, d * 0.85, { type: 'sawtooth', gain: 0.06, release: 0.03, cutoff: 900 });
    if (k === 0) for (const n of [root + 12, root + 13, root + 18]) this.tone(midi(n), t, d * 6, { type: 'sawtooth', gain: 0.016, attack: 0.01, release: 0.3, cutoff: 3000 });
    // 하나, 둘, 셋… 오르골이 숫자를 세다가 하나를 더 센다
    const count = [81, 79, 77, 76, 74, 72, 71, 69, 67, 65, 64, 62, 60, 61];
    if (bar % 2 === 1 && k % 2 === 0) this.box(count[(k / 2 + (bar % 4 === 3 ? 7 : 0)) % 14], t, 0.035, bar % 4 === 3 ? 40 : 0);
    if (bar % 4 === 3 && k === 13) this.noise(t, 0.4, { gain: 0.08, hp: 3000 });
  }

  // 인간 헌터와의 결투: 빠른 록
  v_boss_duel(s, t, d) {
    const bar = Math.floor(s / 16);
    const k = s % 16;
    const roots = [52, 52, 48, 50];
    const r = roots[bar % 4];
    if (k % 2 === 0) this.tone(midi(r - 12 + (k === 14 ? 3 : 0)), t, d * 1.8, { type: 'sawtooth', gain: 0.07, release: 0.04, cutoff: 1000 });
    if (k % 4 === 0 || k === 7) for (const n of [r, r + 7, r + 12]) this.tone(midi(n), t, d * (k === 7 ? 1 : 3), { type: 'sawtooth', gain: 0.02, release: 0.05, cutoff: 1800 });
    if (this.hit('x.....x.x.....x.', k)) this.kick(t, 0.55);
    if (k === 4 || k === 12) this.snare(t, 0.18);
    this.hat(t, k % 2 ? 0.02 : 0.035);
    const lead = [76, null, 79, 81, null, 79, 76, null, 74, null, 76, null, 71, null, 74, null];
    if (bar % 4 >= 2 && lead[k] !== null) this.tone(midi(lead[k]), t, d * 1.8, { type: 'square', gain: 0.022, release: 0.04, cutoff: 3200, vibrato: 3 });
  }

  // 79층 미소 관리인: 너무 빠른 서커스 왈츠, 반음씩 미끄러진다
  v_boss_smile(s, t, d) {
    const bar = Math.floor(s / 12);
    const k = s % 12;
    const shift = Math.floor(bar / 4) % 3; // 네 마디마다 반음씩 올라간다
    const chords = [[60, 64, 67], [65, 69, 72], [67, 71, 74], [60, 66, 67]];
    const ch = chords[bar % 4].map((n) => n + shift);
    if (k === 0) { this.tone(midi(ch[0] - 24), t, d * 3, { type: 'triangle', gain: 0.1, release: 0.1 }); this.kick(t, 0.45); }
    if (k === 4 || k === 8) { for (const n of ch) this.tone(midi(n - 12), t, d * 2, { type: 'square', gain: 0.016, release: 0.05, cutoff: 2500 }); this.snare(t, 0.08); }
    if (k % 2 === 1) this.hat(t, 0.025);
    const mel = [84, 83, 84, 88, 86, 84, 83, 84, 79, 78, 79, 76];
    this.tone(midi(mel[k] + shift - (bar % 2 ? 12 : 0)), t, d * 0.95, { type: 'square', gain: 0.02, release: 0.03, cutoff: 3500, vibrato: 6 });
    // 웃음처럼 미끄러지는 소리
    if (bar % 4 === 3 && k === 6) this.tone(midi(84), t, d * 5, { type: 'sawtooth', gain: 0.02, cutoff: 3000, glide: 0.5 });
  }

  // 81층 거수: 낮은 북과 전쟁 나팔
  v_boss_beast(s, t, d) {
    const bar = Math.floor(s / 16);
    const k = s % 16;
    const roots = [41, 41, 44, 39];
    const r = roots[bar % 4];
    if (this.hit('x..x..x...x..x..', k)) this.tom(t, 62, 0.55);
    if (this.hit('....x.......x.x.', k)) this.tom(t, 98, 0.4);
    if (k === 0 || k === 8) this.kick(t, 0.6, 100);
    if (k % 2 === 1) this.hat(t, 0.025);
    if (k % 2 === 0) this.tone(midi(r - 12), t, d * 1.8, { type: 'sawtooth', gain: 0.065, release: 0.04, cutoff: 600 });
    if (k === 0) this.brass(r + 12, t, d * 6, 0.04);
    if (k === 8 && bar % 2 === 1) this.brass(r + 19, t, d * 4, 0.035);
    if (k === 12 && bar % 2 === 1) this.brass(r + 17, t, d * 4, 0.035);
    if (bar % 4 === 3 && k >= 8 && k % 2 === 0) this.brass(r + 12 + (k - 8), t, d * 2, 0.03);
  }

  // ---------- 2판 이야기 곡 ----------

  // 77층 열차: 레일 이음매가 덜컹거리는 박자 위로 차가운 첼레스타가 눈처럼 내린다
  v_train(s, t, d) {
    const bar = Math.floor(s / 16);
    const k = s % 16;
    const roots = [45, 41, 43, 40];
    const r = roots[bar % 4];
    if (k === 0 || k === 3 || k === 8 || k === 11) this.noise(t, 0.05, { gain: 0.05, hp: 1800, lp: 5000 });
    if (k === 0 || k === 8) this.tone(midi(r - 12), t, d * 6, { type: 'triangle', gain: 0.07, release: 0.3, cutoff: 600 });
    if (k % 4 === 2) this.tone(midi(r + 7 - 12), t, d * 1.5, { type: 'triangle', gain: 0.03, release: 0.05, cutoff: 900 });
    if (k === 0) this.pad([r, r + 3, r + 7, r + 10].map((n) => n + 12), t, d * 16, 0.018, 'sine');
    const mel = [76, null, null, 72, null, 74, null, null, 71, null, null, 69, null, 72, null, null];
    if (bar % 2 === 1 && mel[k] !== null) this.box(mel[k] + (bar % 4 === 3 ? -2 : 0), t, 0.032);
    if (s % 64 === 60) this.tone(midi(81), t, d * 8, { type: 'sine', gain: 0.02, attack: 0.5, release: 1, vibrato: 3, send: 0.6 });
  }

  // 조사: 낮은 피치카토 베이스가 걷고, 약음 종이 단서처럼 떨어진다
  v_mystery(s, t, d) {
    const bar = Math.floor(s / 16);
    const k = s % 16;
    const walk = [[45, 48, 50, 51], [44, 47, 50, 52], [43, 46, 48, 50], [44, 47, 49, 52]][bar % 4];
    if (k % 4 === 0) this.tone(midi(walk[k / 4] - 12), t, d * 1.2, { type: 'triangle', gain: 0.09, attack: 0.003, release: d, cutoff: 900 });
    if (k === 6 || k === 14) this.tone(midi(walk[0] + 15), t, d * 0.8, { type: 'sine', gain: 0.025, attack: 0.002, release: d * 0.6, send: 0.5 });
    if (bar % 4 === 3 && k === 0) this.bell(walk[0] + 24, t, 2.2, 0.03);
    if (k % 2 === 1) this.hat(t, 0.012);
  }

  // 78층 지는 해: 느린 분산화음과 오래 끄는 선율 (장조와 단조 사이)
  v_dusk(s, t, d) {
    const chords = [[48, 55, 60, 64, 67], [44, 51, 56, 60, 63], [41, 48, 53, 57, 60], [43, 50, 55, 59, 62]];
    const bar = Math.floor(s / 16);
    const ch = chords[bar % 4];
    const k = s % 16;
    if (k === 0) { this.pad(ch, t, d * 16, 0.022, 'sine'); this.tone(midi(ch[0] - 12), t, d * 16, { type: 'sine', gain: 0.06, attack: 0.5, release: 1.5 }); }
    const arp = [0, 2, 3, 4, 3, 2, 1, 2];
    if (k % 2 === 0) this.tone(midi(ch[arp[(k / 2) % 8]] + 12), t, d * 4, { type: 'triangle', gain: 0.03, attack: 0.005, release: d * 3.5, send: 0.4 });
    const mel = { 0: 79, 6: 77, 8: 76, 12: 74 };
    if (bar % 4 >= 2 && mel[k]) this.tone(midi(mel[k] - (bar % 4 === 3 ? 2 : 0)), t, d * 6, { type: 'sine', gain: 0.035, attack: 0.1, release: d * 4, vibrato: 2.5, send: 0.5 });
  }

  // 작별: 아주 느린 현과 혼자 남은 선율
  v_elegy(s, t, d) {
    const chords = [[45, 52, 57, 60, 64], [41, 48, 53, 57, 60], [48, 55, 60, 64, 67], [44, 52, 56, 59, 64]];
    const bar = Math.floor(s / 16);
    const ch = chords[bar % 4];
    const k = s % 16;
    if (k === 0) this.pad(ch, t, d * 16, 0.026, 'sawtooth');
    if (k === 0) this.tone(midi(ch[0] - 12), t, d * 16, { type: 'sine', gain: 0.07, attack: 1, release: 2 });
    const mel = [[76, 74, 72, 71], [72, 71, 69, 67], [67, 69, 72, 76], [74, 72, 71, 68]][bar % 4];
    if (k % 4 === 0) this.tone(midi(mel[k / 4]), t, d * 4.5, { type: 'sine', gain: 0.04, attack: 0.15, release: d * 2, vibrato: 3, send: 0.5 });
  }

  // 79층 극장: 단조 왈츠, 쳄발로 같은 뜯는 소리와 낮은 오르간
  v_theatre(s, t, d) {
    const bar = Math.floor(s / 12);
    const k = s % 12;
    const chords = [[50, 53, 57], [46, 50, 53], [43, 46, 50], [45, 49, 52]];
    const ch = chords[bar % 4];
    if (k === 0) { this.tone(midi(ch[0] - 12), t, d * 4, { type: 'triangle', gain: 0.09, release: 0.2, cutoff: 700 }); if (bar % 2 === 0) this.organ(ch[0], t, d * 12, 0.008); }
    if (k === 4 || k === 8) for (const n of ch) this.tone(midi(n + 12), t, d * 1.2, { type: 'sawtooth', gain: 0.012, attack: 0.002, release: d, cutoff: 3000 });
    const mel = [74, null, 77, 76, null, 74, 73, null, 74, 76, null, 69];
    if (bar % 4 !== 3 && mel[k] !== null && bar % 8 >= 4) this.tone(midi(mel[k] - (bar % 4) * 2 + 12), t, d * 2, { type: 'triangle', gain: 0.03, attack: 0.003, release: d * 1.5, send: 0.3 });
    if (bar % 4 === 3 && k === 0) this.bell(ch[0] + 24, t, 2.5, 0.025);
  }

  // 지상의 일상: 가벼운 기타 같은 뜯는 소리와 부드러운 박자
  v_home(s, t, d) {
    const chords = [[53, 57, 60, 64], [50, 53, 57, 60], [55, 58, 62, 65], [48, 52, 55, 60]];
    const bar = Math.floor(s / 16);
    const ch = chords[bar % 4];
    const k = s % 16;
    if (k === 0 || k === 10) this.tone(midi(ch[0] - 12), t, d * 5, { type: 'triangle', gain: 0.08, release: 0.2, cutoff: 700 });
    const pick = [0, 2, 1, 3, 2, 1, 3, 2];
    if (k % 2 === 0) this.tone(midi(ch[pick[(k / 2) % 8]] + 12), t, d * 2.5, { type: 'triangle', gain: 0.03, attack: 0.002, release: d * 2, cutoff: 2600 });
    if (k === 4 || k === 12) this.noise(t, 0.08, { gain: 0.03, hp: 2500, lp: 7000 });
    const mel = [null, null, 72, null, 74, null, 76, null, null, null, 74, null, 72, null, null, null];
    if (bar % 2 === 1 && mel[k]) this.tone(midi(mel[k] + (bar % 4 === 3 ? -3 : 0)), t, d * 2.5, { type: 'sine', gain: 0.03, release: d * 2, send: 0.3 });
  }

  // 여운: 층을 넘긴 뒤. 팡파르 대신 종소리와 열린 화음이 천천히 가라앉는다
  v_afterglow(s, t, d) {
    const chords = [[48, 55, 62, 64, 67], [45, 52, 59, 60, 64], [41, 48, 55, 57, 64], [43, 50, 57, 59, 62]];
    const bar = Math.floor(s / 16);
    const ch = chords[bar % 4];
    const k = s % 16;
    if (k === 0) { this.pad(ch, t, d * 16, 0.024, 'sine'); this.tone(midi(ch[0] - 12), t, d * 16, { type: 'sine', gain: 0.05, attack: 1, release: 2 }); }
    if (k === 0 || k === 6) this.bell(ch[(bar + k) % 5] + 24, t, 3.2, 0.022);
    if (k % 4 === 2) this.tone(midi(ch[(k / 2 + bar) % 5] + 12), t, d * 5, { type: 'sine', gain: 0.025, attack: 0.02, release: d * 4, send: 0.6 });
  }

  // 폭풍 전: 거의 들리지 않는 저음, 심장 박동, 가끔 금속이 긁힌다
  v_dread(s, t, d) {
    if (s % 32 === 0) {
      this.tone(midi(33), t, d * 32, { type: 'sawtooth', gain: 0.035, attack: 3, release: 3, cutoff: 180 });
      this.tone(midi(40), t, d * 32, { type: 'sine', gain: 0.025, attack: 3, release: 3 });
    }
    if (s % 16 === 0 || s % 16 === 3) this.kick(t, s % 16 ? 0.14 : 0.22, 75);
    if (s % 64 === 44) this.tone(midi(88), t, d * 10, { type: 'sawtooth', gain: 0.008, attack: 1, release: 1, cutoff: 4000, glide: 0.94 });
  }

  // ---------- 2판 보스 ----------

  // 77층 백색의 추적자: 폭주하는 기관차 박자, 얼어붙은 종, 휘몰아치는 눈보라
  v_boss_white(s, t, d) {
    const bar = Math.floor(s / 16);
    const k = s % 16;
    const roots = [45, 45, 41, 43, 45, 45, 46, 44];
    const r = roots[bar % 8];
    const ost = [0, 12, 0, 7, 0, 12, 0, 8, 0, 12, 0, 7, 0, 12, 3, 1];
    this.tone(midi(r - 12 + ost[k]), t, d * 0.85, { type: 'sawtooth', gain: 0.06, release: 0.03, cutoff: 850 });
    if (this.hit('x...x...x...x.x.', k)) this.kick(t, 0.55);
    if (k === 4 || k === 12) this.snare(t, 0.16);
    this.noise(t, 0.04, { gain: k % 2 ? 0.02 : 0.035, hp: 5000 });
    if (k === 0) this.bell(r + 24, t, 2, 0.04);
    if (bar % 4 === 2 && k === 0) this.noise(t, 2.5, { gain: 0.08, hp: 700, lp: 4000, attack: 1.2 });
    const lead = [69, null, 72, null, 76, null, 75, null, 72, null, 69, null, 68, null, 71, null];
    if (bar % 8 >= 4 && lead[k] !== null) this.tone(midi(lead[k] + (r - 45)), t, d * 1.9, { type: 'square', gain: 0.02, release: 0.05, cutoff: 3000, vibrato: 4 });
  }

  // 78층 불개: 휘몰아치는 열두 박 장단, 북과 징, 불꽃 튀는 소리
  v_boss_firedog(s, t, d) {
    const bar = Math.floor(s / 12);
    const k = s % 12;
    const roots = [45, 45, 43, 48];
    const r = roots[bar % 4];
    if (this.hit('x..x.x..x.x.', k)) this.tom(t, k === 0 ? 58 : 85, k === 0 ? 0.6 : 0.4);
    if (k === 0 && bar % 2 === 0) this.bell(r + 12, t, 3, 0.05);
    if (k % 3 === 0) this.tone(midi(r - 12), t, d * 2.5, { type: 'sawtooth', gain: 0.06, release: 0.05, cutoff: 650 });
    if (k % 2 === 1) this.noise(t, 0.06, { gain: 0.03, hp: 3500, lp: 9000 });
    const pent = [69, 72, 74, 76, 79, 81];
    const mel = [4, null, 3, 2, null, 3, 4, null, 5, 4, null, 2];
    if (bar % 4 >= 2 && mel[k] !== null) this.tone(midi(pent[mel[k]] + (r - 45)), t, d * 2.5, { type: 'sawtooth', gain: 0.02, attack: 0.02, release: 0.1, cutoff: 2600, vibrato: 7 });
  }

  // 79층 막: 빠른 단조 왈츠를 오르간이 짓누르고, 박수 소리가 끼어든다
  v_boss_curtain(s, t, d) {
    const bar = Math.floor(s / 12);
    const k = s % 12;
    const chords = [[50, 53, 57], [49, 52, 58], [46, 50, 53], [45, 49, 52]];
    const ch = chords[bar % 4];
    if (k === 0) { this.kick(t, 0.55); this.tone(midi(ch[0] - 24), t, d * 3, { type: 'sawtooth', gain: 0.07, release: 0.1, cutoff: 500 }); }
    if (k === 4 || k === 8) { this.snare(t, 0.1); for (const n of ch) this.tone(midi(n), t, d * 2, { type: 'square', gain: 0.014, release: 0.04, cutoff: 2200 }); }
    if (k % 2 === 1) this.hat(t, 0.025);
    if (k === 0 && bar % 2 === 0) for (const n of ch) this.organ(n + 12, t, d * 10, 0.007);
    const mel = [74, 76, 77, 76, 74, 73, 74, 70, 69, 70, 73, 76];
    if (bar % 8 >= 4) this.tone(midi(mel[k] + (bar % 4 === 2 ? -3 : 0)), t, d * 0.9, { type: 'sawtooth', gain: 0.016, release: 0.03, cutoff: 3200 });
    if (bar % 8 === 7 && k >= 6) this.noise(t, 0.05, { gain: 0.05, hp: 1500, lp: 6000 });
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
