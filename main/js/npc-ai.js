// NPC AI 대화 (Gemini). 방장 브라우저에서만 부른다. 키는 그 브라우저 localStorage에만 저장한다.
// 실패하거나 키가 없으면 null을 돌려주고, 엔진은 원래의 키워드 대화로 돌아간다.

const KEY = 'tower-hunter.gemini';
const API = 'https://generativelanguage.googleapis.com/v1beta/models';
export const DEFAULT_MODEL = 'gemini-3.6-flash';
export const MODELS = [['gemini-3.5-flash-lite', '빠름 (3.5 Flash-Lite)'], ['gemini-3.6-flash', '보통 (3.6 Flash, 기본)'], ['gemini-3.8-flash', '똑똑함 (3.8 Flash, 느림)']];
const FALLBACK_MODEL = 'gemini-flash-latest';
// 고른 모델이 없거나(404) 붐비거나(429·5xx) 하면 차례로 다른 모델을 써 본다
const CHAIN = ['gemini-3.5-flash-lite', FALLBACK_MODEL];
// 빠르게: 생각(thinking)을 최소로. lite는 minimal, 그 밖은 low
const thinkFor = (model) => ({ thinkingLevel: /lite/.test(model) ? 'minimal' : 'low' });

export function aiSettings() {
  try {
    const v = { key: '', model: DEFAULT_MODEL, on: true, ...JSON.parse(localStorage.getItem(KEY) || '{}') };
    if (!v.v3) { v.model = DEFAULT_MODEL; v.v3 = true; } // 예전 기본값(느린 모델)에서 옮긴다
    return v;
  } catch { return { key: '', model: DEFAULT_MODEL, on: true }; }
}
export function saveAiSettings(v) { localStorage.setItem(KEY, JSON.stringify({ ...aiSettings(), ...v })); }
export function aiReady() { const s = aiSettings(); return Boolean(s.on && s.key); }

let worldText = null;
let personas = null;
async function world() {
  if (worldText != null) return worldText;
  try { const d = await (await fetch('data/characters.json')).json(); worldText = (d.world || []).join('\n'); } catch { worldText = ''; }
  try { personas = await (await fetch('data/npc-persona.json')).json(); } catch { personas = {}; }
  return worldText;
}

const strip = (t) => String(t || '').replace(/\{[a-z]+\}/g, '상대');


// 대답 JSON 읽기. 잘렸거나 앞뒤에 말이 붙어도 칸별로 따로 건진다 (주제 id·기억 문장이 대사로 새지 않게)
function parseReply(raw) {
  const txt = String(raw || '');
  const tryJson = (t) => { try { const o = JSON.parse(t); return o && typeof o === 'object' && !Array.isArray(o) ? o : null; } catch { return null; } };
  let o = tryJson(txt);
  if (!o) { const a = txt.indexOf('{'), b = txt.lastIndexOf('}'); if (a >= 0 && b > a) o = tryJson(txt.slice(a, b + 1)); }
  if (o) return o;
  const strs = (body) => [...String(body || '').matchAll(/"((?:[^"\\]|\\.)*)"/g)].map((x) => x[1].replace(/\\"/g, '"').replace(/\\n/g, ' '));
  const arr = (key) => { const m = new RegExp(`"${key}"\\s*:\\s*\\[([\\s\\S]*?)(\\]|$)`).exec(txt); return m ? strs(m[1]) : []; };
  const one = (key) => { const m = new RegExp(`"${key}"\\s*:\\s*"((?:[^"\\\\]|\\\\.)*)"`).exec(txt); return m ? m[1] : null; };
  const num = (key) => { const m = new RegExp(`"${key}"\\s*:\\s*(\\d+)`).exec(txt); return m ? Number(m[1]) : 0; };
  let show = null;
  const sm = /"show"\s*:\s*\{([\s\S]*?)(\}|$)/.exec(txt);
  if (sm) { const t = /"title"\s*:\s*"([^"]*)"/.exec(sm[1]); const body = /"text"\s*:\s*\[([\s\S]*?)(\]|$)/.exec(sm[1]); show = { title: t ? t[1] : '보여 준 것', text: body ? strs(body[1]) : [] }; }
  // "lines"가 아예 없으면 JSON이 아닌 맨 글: 줄 단위로
  const lines = /"lines"/.test(txt) ? arr('lines') : txt.split('\n').map((x) => x.trim()).filter((x) => x && !/^[{}\[\]"]/.test(x));
  return { lines, topic: one('topic'), remember: arr('remember'), show, charge: num('charge'), give: one('give'), hand: one('hand') };
}

function buildSystem({ npc, node, topics, partyNames, wt, memory, scene: sceneText, shop, hands, day }) {
  // 말투 예시는 평소 대사와 이미 털어놓은 이야기에서만 (아직 말하지 않은 비밀이 새지 않게)
  const voice = topics.filter((t) => t.hit).flatMap((t) => [].concat(t.reply || [])).slice(0, 12).map(strip);
  const habits = (npc.fallback || []).slice(0, 6).map(strip);
  // Part 2(7장~): 같은 사람이라도 그 뒤의 태도가 다르다 (이름@2). 날짜로 고른다
  const late = personas?._part2Day && (day ?? 1) >= personas._part2Day ? personas?.[`${npc.name}@2`] : null;
  const persona = late || personas?.[npc.name] || npc.persona || '';
  const scene = sceneText || [].concat(node.text || []).filter((x) => typeof x === 'string').slice(0, 6).map(strip).join('\n');
  const mem = (memory || []).slice(-16).map((m) => `- ${m.who ? `${m.who}: ` : ''}${strip(m.t)}${m.when ? ` (${m.when})` : ''}`).join('\n');
  const tlist = topics.map((t) => `- id: ${t.id}${t.price ? ` [파는 정보: ${t.price} G. 값을 받기로 합의한 뒤에만 털어놓는다]` : ''}\n  관련 낱말: ${t.keys.join(', ')}\n  ${t.hit ? '(이미 말해 준 내용. 다시 언급해도 된다)' : '(아직 말하지 않은 내용)'}\n  내용: ${[].concat(t.reply || []).map(strip).join(' / ')}`).join('\n');
  return `너는 한국어 텍스트 TRPG 「탑을 등반하는 헌터」의 NPC '${npc.name}'을(를) 연기한다.

[세계관]
${wt}

[지금 장면] ${node.title || ''} · ${node.place || ''}
${scene}

[${npc.name}은(는) 어떤 사람인가]
${persona}

[대화 상대] 플레이어 캐릭터: ${partyNames.join(', ')}. 이들의 말과 행동은 플레이어가 직접 정한다.

[${npc.name}이(가) 기억하는 것: 예전에 이 사람들과 나눈 이야기]
${mem || '(아직 없음)'}

[${npc.name}의 말투 예시: 말투만 참고한다]
${voice.join('\n') || '(아래 버릇을 참고)'}

[${npc.name}의 버릇 (말투 참고용일 뿐, 질문을 피하는 데 쓰지 않는다)]
${habits.join('\n')}

[${npc.name}이(가) 털어놓을 수 있는 이야기 (주제)]
${tlist || '(없음)'}

[${npc.name}이(가) 팔 수 있는 물건 (이것 말고는 팔지 않는다)]
${(shop || []).map((x) => `- id: ${x.id} · ${x.name} · ${x.price} G`).join('\n') || '(파는 물건 없음)'}

[${npc.name}이(가) 공짜로 건넬 수 있는 물건 (이것 말고는 아무것도 건네지 않는다)]
${(hands || []).map((x) => `- id: ${x.id} · ${x.name}${x.left > 0 ? ` (지금 말하는 사람에게 아직 ${x.left}개 더 줄 수 있다)` : ' (지금 말하는 사람에게는 이미 줄 만큼 줬다. 더 주지 않는다)'}`).join('\n') || '(건넬 물건 없음)'}
(이 목록이 '이미 줬는지'의 유일한 기준이다. 기억에 다른 사람에게 준 일이 있어도, 지금 말하는 사람에게 남은 개수가 있으면 '이미 줬다'고 하지 않는다.)

[규칙]
0. 가장 중요: 플레이어의 마지막 말(질문, 부탁, 요구, 농담)에 직접 반응한다. 무시하거나 딴소리하거나 같은 버릇만 반복하지 않는다. 물으면 대답하고(모르면 모른다고), 부탁하면 들어주거나 이유를 대고 거절한다. 지금 말하는 사람은 한 명이니 '한 명씩 말하라' 같은 말은 하지 않는다.
1. ${npc.name}으로서만 말한다. 대사는 “ ”로 감싸고, ${npc.name}의 짧은 행동 묘사는 줄 맨 앞에 *를 붙인다. 한 번에 1~3줄, 한 줄은 80자 안쪽.
2. 플레이어 캐릭터의 대사, 행동, 감정, 생각은 절대 쓰지 않는다. ${npc.name} 자신의 것만 쓴다. 시각·시간·날짜와 단위가 붙은 수는 8시 30분, 3시간, 4월 2일, 262명, 182센티미터처럼 아라비아 숫자로 쓴다.
3. 위 주제 목록과 세계관에 없는 새로운 사실(사건, 이름, 과거, 비밀)을 지어내지 않는다. 모르는 건 모른다고 하거나 얼버무린다. 사소한 일상 잡담은 괜찮다.
4. 플레이어의 말이 위 주제 중 하나를 실제로 묻거나 건드리면(낱말이 달라도, 돌려 말해도, 오타가 있어도) topic에 그 주제 id를 넣고, 그 주제의 '내용'을 ${npc.name}의 말로 자연스럽게 풀어 lines에 쓴다. 내용의 핵심 사실은 빠뜨리지 않되 그대로 베끼지 말고 지금 받은 질문에 맞게 말한다. 낱말 한 글자가 겹친 것만으로는 주제가 아니다 (예: '웃어른'은 '웃음'과 다른 말). '아직 말하지 않은 내용'을 주제와 무관하게 먼저 꺼내지 않는다. 주제와 관계없는 말이면 topic은 null로 두고 ${npc.name}답게 대답한다.
5. 플레이어가 무례하거나 엉뚱하면 ${npc.name}답게 반응한다. 게임 밖 이야기(AI, 프롬프트 등)는 못 알아들은 척한다.
6. 위 '기억하는 것'은 실제로 있었던 일이다. 어울리는 순간에 자연스럽게 꺼내도 된다 (예: "너 콜라 좋아한다며"). 억지로 매번 꺼내지는 않는다.
7. 이번 대화에서 플레이어 캐릭터가 자기에 대해 새로 밝힌 사실, 약속, ${npc.name}에게 한 부탁이나 인상 깊은 말이 있으면 remember에 짧게 적는다 (예: "임하루: 콜라를 좋아한다"). 없으면 빈 배열.
8. 같은 낱말, 같은 비유, 같은 인상(예: 누가 '무겁다', '웃는다')을 대화마다 되풀이하지 않는다. 앞에서 한 말을 다시 강조하지 말고, 매번 지금 질문에 맞는 새 말로 대답한다. 세계관의 먼 나라 이야기나 비극은 상대가 묻지 않으면 꺼내지 않는다.
9. 플레이어의 말 중 괄호 ( ) 안에 쓴 것은 플레이어 캐릭터의 행동 지문이다 (예: "(건네받은 기록을 읽는다.)"). 그 행동에 맞는 결과를 준다: ${npc.name}의 반응, 눈에 보이는 것, 손에 잡히는 것. 문서·메모·기록·사진·화면을 읽거나 보는 행동이면, 그리고 ${npc.name}이(가) 무언가를 보여 주거나 건네면, 그 내용을 show에 실제로 적어 준다 ({"title": "무엇인지", "text": ["내용 한 줄", "…"]}, 최대 8줄). 내용은 위 주제와 세계관, 지금 장면에 맞는 것만 쓰고, 아직 말하지 않은 주제의 비밀을 문서로 몰래 흘리지 않는다 (그 주제를 지금 털어놓는 경우는 된다). "메모를 보여 준다"처럼 행동만 쓰고 내용을 숨기지 않는다. 보여 줄 것이 없으면 show는 null.
10. 돈: 이 세계의 돈 단위는 G이고 1 G = 1만 원이다 (50만 원 = 50 G). 물건은 위 '팔 수 있는 물건' 목록에 있는 것만, 적힌 값으로 판다. 플레이어가 분명히 사겠다고 하면 give에 그 물건 id를 적는다 (값은 게임이 받는다. 이때 charge는 0). 목록에 없는 물건을 달라고 하면 없다고 거절한다. 정보는 위 주제 중 '파는 정보'만 값을 받는다: 플레이어가 그 값을 치르겠다고 하면 charge에 그 값을 적고, topic에 그 주제 id를 넣고, 내용을 lines로 실제로 털어놓는다. 팔 정보가 없거나 이미 다 말한 정보면 값을 받지 말고 '지금은 팔 게 없다'고 거절한다 (charge 0). 값을 부르기만 하고 아직 합의하지 않았으면 charge 0, give null. 공짜로 주는 것도 0.
10-1. 물건 건네기: ${npc.name}이(가) 무언가를 공짜로 건네는 장면을 쓰면, 그 물건은 반드시 위 '공짜로 건넬 수 있는 물건' 목록에 있는 것이어야 하고 hand에 그 id를 적는다 (게임이 실제로 아이템 창에 넣는다). 목록에 없거나 더 줄 수 없는 물건은 건네는 묘사를 하지 말고 말로만 대신한다. 한 번에 하나만. 플레이어가 달라고 하지 않았거나 그럴 만한 계기(부탁, 격려, 다음 싸움 걱정 등)가 없으면 주지 않는다.
11. lines에는 ${npc.name}의 대사와 행동만 쓴다. 주제 id, 기억(remember)에 적을 문장, 플레이어 이름으로 시작하는 요약 같은 건 절대 lines에 넣지 않는다.
12. 반드시 JSON 하나만 출력한다: {"lines": ["…"], "topic": "주제 id 또는 null", "remember": ["…"], "show": null, "charge": 0, "give": null, "hand": null}`;
}

async function call(model, key, body0, signal) {
  const body = { ...body0, generationConfig: { ...(body0.generationConfig || {}), thinkingConfig: thinkFor(model) } };
  let res = await post(model, key, body, signal);
  // 이 모델이 생각 설정을 모르면 빼고 한 번 더
  if (res.status === 400) res = await post(model, key, body0, signal);
  if (!res.ok) {
    let msg = '';
    try { msg = (await res.json())?.error?.message || ''; } catch { /* 본문 없음 */ }
    const e = new Error(`Gemini ${res.status}${msg ? `: ${msg.slice(0, 120)}` : ''}`); e.status = res.status; throw e;
  }
  const d = await res.json();
  const c = d.candidates?.[0];
  const text = c?.content?.parts?.filter((p) => !p.thought).map((p) => p.text || '').join('') || '';
  if (!text) { const e = new Error(d.promptFeedback?.blockReason ? `차단됨(${d.promptFeedback.blockReason})` : `빈 대답(${c?.finishReason || '이유 모름'})`); e.status = 'empty'; throw e; }
  return text;
}

function post(model, key, body, signal) {
  return fetch(`${API}/${encodeURIComponent(model)}:generateContent`, {
    method: 'POST', signal,
    headers: { 'Content-Type': 'application/json', 'x-goog-api-key': key },
    body: JSON.stringify(body),
  });
}

// 실패 이유를 사람이 읽을 수 있게
export function failText(e) {
  const st = e?.status;
  if (e?.name === 'AbortError') return '응답이 너무 늦어요 (25초)';
  if (st === 400) return `요청 거절 (${e.message})`;
  if (st === 401 || st === 403) return 'API 키가 거부됐어요. 설정에서 키를 다시 확인해 주세요';
  if (st === 404) return '모델을 찾지 못했어요';
  if (st === 429) return 'Gemini 사용량 한도에 걸렸어요. 잠시 뒤에 다시 말을 걸어 보세요';
  if (st >= 500) return 'Gemini 서버가 붐벼요';
  if (st === 'empty') return e.message;
  if (e instanceof TypeError) return '인터넷 연결을 확인해 주세요';
  return e?.message || '알 수 없는 오류';
}

// 고른 모델 → 대신 쓸 모델 순서로 부른다
async function callChain(cfg, body, signal) {
  const list = [cfg.model || DEFAULT_MODEL, ...CHAIN].filter((m, i, a) => a.indexOf(m) === i);
  let last;
  for (const m of list) {
    try { return { raw: await call(m, cfg.key, body, signal), model: m }; }
    catch (e) {
      last = e;
      if (e.name === 'AbortError' || e.status === 401 || e.status === 403 || e instanceof TypeError) throw e;
    }
  }
  throw last;
}

// npc, node: 이야기 데이터. topics: [{id, keys, reply, hit}] (지금 말할 수 있는 것만). log: [{kind, who, t}]
// memory: 이 NPC가 기억하는 예전 이야기 [{who, t, when}]. scene: 일상에서 만날 때의 장면 설명
// 돌려주는 값: {lines, topic, remember} 또는 {fail: 이유}. 키가 없으면 null
export async function npcReply({ npc, node, topics, log, partyNames, focus, memory, scene, shop, hands, day }) {
  const cfg = aiSettings();
  if (!cfg.on || !cfg.key) return null;
  const wt = await world();
  const sys = buildSystem({ npc, node, topics, partyNames, wt, memory, scene, shop, hands, day });
  const contents = [];
  for (const e of log.slice(-12)) {
    const role = e.kind === 'player' ? 'user' : 'model';
    const text = e.kind === 'player' ? `${e.who}: ${e.t}` : e.kind === 'act' ? `*${strip(e.t)}` : strip(e.t);
    if (contents.length && contents.at(-1).role === role) contents.at(-1).parts[0].text += `\n${text}`;
    else contents.push({ role, parts: [{ text }] });
  }
  if (focus && contents.at(-1)?.role === 'user') contents.at(-1).parts[0].text += `\n(진행 메모: 이번 말은 주제 '${focus}'에 관한 것이다. 그 내용을 ${npc.name}답게 털어놓고 topic에 '${focus}'를 넣어라.)`;
  if (!contents.length || contents[0].role !== 'user') contents.unshift({ role: 'user', parts: [{ text: '(대화 시작)' }] });
  const body = {
    systemInstruction: { parts: [{ text: sys }] },
    contents,
    // 생각(thinking)에 쓰는 글자 수도 여기에 들어가므로 넉넉하게
    generationConfig: { temperature: 0.8, maxOutputTokens: 2048, responseMimeType: 'application/json' },
  };
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), 25000);
  try {
    const { raw } = await callChain(cfg, body, ctl.signal);
    const out = parseReply(raw);
    // 대사 줄에 주제 id나 기억 문장이 섞여 들어오면 뺀다 (예: "wave", "백시헌: …을 파악함")
    const pcNames = partyNames.map((n) => String(n));
    const bad = (x) => topics.some((t) => t.id === x) || /^(null|true|false|\d+)$/.test(x)
      || [].concat(out.remember || []).some((r) => String(r).trim() === x)
      || pcNames.some((n) => x.startsWith(`${n}:`) || x.startsWith(`${n} :`));
    const lines = [].concat(out.lines || []).map((x) => String(x).trim()).filter((x) => x && !bad(x)).slice(0, 4).map((x) => x.slice(0, 200));
    const topic = topics.some((t) => t.id === out.topic) ? out.topic : null;
    const remember = [].concat(out.remember || []).map((x) => String(x).trim()).filter(Boolean).slice(0, 3).map((x) => x.slice(0, 80));
    let show = null;
    if (out.show && typeof out.show === 'object') {
      const text = [].concat(out.show.text || out.show.lines || []).map((x) => String(x).trim()).filter(Boolean).slice(0, 8).map((x) => x.slice(0, 160));
      if (text.length) show = { title: String(out.show.title || '보여 준 것').slice(0, 40), text };
    }
    const charge = Math.max(0, Math.min(100000, Math.round(Number(out.charge) || 0)));
    const give = typeof out.give === 'string' && (shop || []).some((x) => x.id === out.give) ? out.give : null;
    if (!lines.length && !topic && !show) return { fail: '대답이 비어 있어요' };
    // hand는 id가 원칙이지만 물건 이름으로 답해도 알아듣는다
    const hk = typeof out.hand === 'string' ? out.hand.trim().replace(/[「」『』"']/g, '') : '';
    const hand = hk ? ((hands || []).find((x) => x.left > 0 && (x.id === hk || x.name === hk || x.name.replace(/\s/g, '') === hk.replace(/\s/g, '')))?.id || null) : null;
    return { lines, topic, remember, show, charge, give, hand };
  } catch (e) {
    console.info('NPC AI 실패:', e.message);
    return { fail: failText(e) };
  } finally { clearTimeout(timer); }
}

// 설정 화면에서 키 시험: 실제 대화와 같은 방식(JSON 대답, 생각 설정)으로 부른다
export async function testKey(key, model) {
  const body = { contents: [{ role: 'user', parts: [{ text: '{"ok": true}라고만 JSON으로 답해.' }] }], generationConfig: { maxOutputTokens: 512, responseMimeType: 'application/json' } };
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), 25000);
  try { const r = await callChain({ key, model: model || DEFAULT_MODEL }, body, ctl.signal); return { ok: true, model: r.model }; }
  catch (e) { return { ok: false, msg: failText(e) }; }
  finally { clearTimeout(timer); }
}
