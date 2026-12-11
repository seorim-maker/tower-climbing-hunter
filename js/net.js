// 두 브라우저를 WebRTC 데이터 채널로 직접 잇는다.
// 1) 방 코드: PeerJS 무료 공개 신호 서버로 서로를 찾는다.
// 2) 예비 연결: 신호 서버 없이 연결 코드를 복사/붙여넣기 해서 잇는다.

const ICE_SERVERS = [{ urls: 'stun:stun.l.google.com:19302' }, { urls: 'stun:stun1.l.google.com:19302' }];
const CODE_ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
const PEER_PREFIX = 'tower-hunter-v1-';

export function makeRoomCode(len = 6) {
  const bytes = crypto.getRandomValues(new Uint8Array(len));
  return Array.from(bytes, (b) => CODE_ALPHABET[b % CODE_ALPHABET.length]).join('');
}

export function normalizeRoomCode(code) {
  return String(code || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
}

// 연결 하나를 감싸서 JSON 메시지를 주고받게 한다.
class Link {
  constructor() {
    this.handlers = { open: [], message: [], close: [] };
    this.isOpen = false;
  }
  on(event, fn) {
    this.handlers[event].push(fn);
    return this;
  }
  emit(event, arg) {
    for (const fn of this.handlers[event]) fn(arg);
  }
  _opened() {
    if (this.isOpen) return;
    this.isOpen = true;
    this.emit('open');
  }
  _closed() {
    if (!this.isOpen) return;
    this.isOpen = false;
    this.emit('close');
  }
  _received(raw) {
    let msg;
    try {
      msg = typeof raw === 'string' ? JSON.parse(raw) : raw;
    } catch {
      return;
    }
    if (msg && typeof msg === 'object' && typeof msg.t === 'string') this.emit('message', msg);
  }
}

// ---------- 방 코드 (PeerJS) ----------

export class PeerJsLink extends Link {
  constructor() {
    super();
    this.peer = null;
    this.conn = null;
    this.role = null;
  }

  // 방장: 방 코드를 만들고 상대가 들어오기를 기다린다. 코드가 정해지면 onCode(code)를 부른다.
  host(onCode, onError) {
    this.role = 'host';
    const tryOpen = (attempt) => {
      const code = makeRoomCode();
      const peer = new window.Peer(PEER_PREFIX + code, { config: { iceServers: ICE_SERVERS } });
      this.peer = peer;
      peer.on('open', () => onCode(code));
      peer.on('connection', (conn) => {
        if (this.conn) {
          conn.on('open', () => {
            conn.send(JSON.stringify({ t: 'full' }));
            setTimeout(() => conn.close(), 300);
          });
          return;
        }
        this._attach(conn);
      });
      peer.on('error', (err) => {
        if (err.type === 'unavailable-id' && attempt < 3) {
          peer.destroy();
          tryOpen(attempt + 1);
        } else {
          onError(describePeerError(err));
        }
      });
    };
    tryOpen(0);
  }

  // 참가자: 방 코드로 방장에게 붙는다.
  join(code, onError) {
    this.role = 'guest';
    const peer = new window.Peer({ config: { iceServers: ICE_SERVERS } });
    this.peer = peer;
    peer.on('open', () => {
      const conn = peer.connect(PEER_PREFIX + normalizeRoomCode(code), { reliable: true });
      this._attach(conn);
    });
    peer.on('error', (err) => onError(describePeerError(err)));
  }

  _attach(conn) {
    this.conn = conn;
    conn.on('open', () => this._opened());
    conn.on('data', (d) => this._received(d));
    conn.on('close', () => this._closed());
    conn.on('error', () => this._closed());
  }

  send(msg) {
    if (this.conn && this.isOpen) this.conn.send(JSON.stringify(msg));
  }

  close() {
    this.conn?.close();
    this.peer?.destroy();
    this._closed();
  }
}

function describePeerError(err) {
  switch (err?.type) {
    case 'peer-unavailable':
      return '그 방 코드를 찾을 수 없어요. 코드를 다시 확인하거나 방장에게 새 코드를 받아 주세요.';
    case 'network':
    case 'server-error':
    case 'socket-error':
    case 'socket-closed':
      return '신호 서버에 연결하지 못했어요. 아래 "서버 없이 연결하기"로 시도해 보세요.';
    case 'browser-incompatible':
      return '이 브라우저는 WebRTC를 지원하지 않아요. 최신 Chrome, Edge, Firefox, Safari를 써 주세요.';
    default:
      return `연결 오류가 났어요 (${err?.type || '알 수 없음'}).`;
  }
}

// ---------- 예비 연결 (복사/붙여넣기) ----------

function encodeSignal(desc) {
  const json = JSON.stringify({ type: desc.type, sdp: desc.sdp });
  return btoa(unescape(encodeURIComponent(json)));
}

function decodeSignal(text, expectedType) {
  let obj;
  try {
    obj = JSON.parse(decodeURIComponent(escape(atob(String(text).trim()))));
  } catch {
    throw new Error('연결 코드 형식이 올바르지 않아요. 전체를 빠짐없이 복사했는지 확인해 주세요.');
  }
  if (obj?.type !== expectedType || typeof obj.sdp !== 'string') {
    throw new Error(expectedType === 'offer' ? '방장이 준 "초대 코드"를 붙여 넣어 주세요.' : '참가자가 준 "응답 코드"를 붙여 넣어 주세요.');
  }
  return obj;
}

function waitForIce(pc, timeoutMs = 4000) {
  if (pc.iceGatheringState === 'complete') return Promise.resolve();
  return new Promise((resolve) => {
    const done = () => {
      pc.removeEventListener('icegatheringstatechange', check);
      clearTimeout(timer);
      resolve();
    };
    const check = () => pc.iceGatheringState === 'complete' && done();
    const timer = setTimeout(done, timeoutMs);
    pc.addEventListener('icegatheringstatechange', check);
  });
}

export class ManualLink extends Link {
  constructor() {
    super();
    this.pc = new RTCPeerConnection({ iceServers: ICE_SERVERS });
    this.dc = null;
    this.role = null;
    this.pc.addEventListener('connectionstatechange', () => {
      if (['failed', 'closed', 'disconnected'].includes(this.pc.connectionState)) this._closed();
    });
  }

  _attach(dc) {
    this.dc = dc;
    dc.addEventListener('open', () => this._opened());
    dc.addEventListener('message', (e) => this._received(e.data));
    dc.addEventListener('close', () => this._closed());
  }

  // 방장 1단계: 초대 코드를 만든다.
  async createInvite() {
    this.role = 'host';
    this._attach(this.pc.createDataChannel('game', { ordered: true }));
    await this.pc.setLocalDescription(await this.pc.createOffer());
    await waitForIce(this.pc);
    return encodeSignal(this.pc.localDescription);
  }

  // 참가자: 초대 코드를 받아 응답 코드를 만든다.
  async acceptInvite(inviteCode) {
    this.role = 'guest';
    const offer = decodeSignal(inviteCode, 'offer');
    this.pc.addEventListener('datachannel', (e) => this._attach(e.channel));
    await this.pc.setRemoteDescription(offer);
    await this.pc.setLocalDescription(await this.pc.createAnswer());
    await waitForIce(this.pc);
    return encodeSignal(this.pc.localDescription);
  }

  // 방장 2단계: 응답 코드를 받아 연결을 마친다.
  async finish(answerCode) {
    await this.pc.setRemoteDescription(decodeSignal(answerCode, 'answer'));
  }

  send(msg) {
    if (this.dc && this.dc.readyState === 'open') this.dc.send(JSON.stringify(msg));
  }

  close() {
    this.dc?.close();
    this.pc.close();
    this._closed();
  }
}
