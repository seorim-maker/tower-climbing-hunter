// NPC AI 대화 (Gemini). 방장 브라우저에서만 부른다. 키는 그 브라우저 localStorage에만 저장한다.
// 실패하거나 키가 없으면 null을 돌려주고, 엔진은 원래의 키워드 대화로 돌아간다.

const KEY = 'tower-hunter.gemini';
const API = 'https://generativelanguage.googleapis.com/v1beta/models';
export const DEFAULT_MODEL = 'gemini-3.6-flash';
export const MODELS = [['gemini-3.5-flash-lite', '빠름 (3.5 Flash-Lite)'], ['gemini-3.6-flash', '보통 (3.6 Flash, 기본)'], ['gemini-3.8-flash', '똑똑함 (3.8 Flash, 느림)']];
const FALLBACK_MODEL = 'gemini-flash-latest';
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

function buildSystem({ npc, node, topics, partyNames, wt }) {
  // 말투 예시는 평소 대사와 이미 털어놓은 이야기에서만 (아직 말하지 않은 비밀이 새지 않게)
  const voice = topics.filter((t) => t.hit).flatMap((t) => [].concat(t.reply || [])).slice(0, 12).map(strip);
  const habits = (npc.fallback || []).slice(0, 6).map(strip);
  const persona = personas?.[npc.name] || npc.persona || '';
  const scene = [].concat(node.text || []).filter((x) => typeof x === 'string').slice(0, 6).map(strip).join('\n');
  const tlist = topics.map((t) => `- id: ${t.id}\n  관련 낱말: ${t.keys.join(', ')}\n  ${t.hit ? '(이미 말해 준 내용. 다시 언급해도 된다)' : '(아직 말하지 않은 내용)'}\n  내용: ${[].concat(t.reply || []).map(strip).join(' / ')}`).join('\n');
  return `너는 한국어 텍스트 TRPG 「탑을 등반하는 헌터」의 NPC '${npc.name}'을(를) 연기한다.

[세계관]
${wt}

[지금 장면] ${node.title || ''} · ${node.place || ''}
${scene}

[${npc.name}은(는) 어떤 사람인가]
${persona}

[대화 상대] 플레이어 캐릭터: ${partyNames.join(', ')}. 이들의 말과 행동은 플레이어가 직접 정한다.

[${npc.name}의 말투 예시: 말투만 참고한다]
${voice.join('\n') || '(아래 버릇을 참고)'}

[${npc.name}의 버릇 (말투 참고용일 뿐, 질문을 피하는 데 쓰지 않는다)]
${habits.join('\n')}

[${npc.name}이(가) 털어놓을 수 있는 이야기 (주제)]
${tlist || '(없음)'}

[규칙]
0. 가장 중요: 플레이어의 마지막 말(질문, 부탁, 요구, 농담)에 직접 반응한다. 무시하거나 딴소리하거나 같은 버릇만 반복하지 않는다. 물으면 대답하고(모르면 모른다고), 부탁하면 들어주거나 이유를 대고 거절한다. 지금 말하는 사람은 한 명이니 '한 명씩 말하라' 같은 말은 하지 않는다.
1. ${npc.name}으로서만 말한다. 대사는 “ ”로 감싸고, ${npc.name}의 짧은 행동 묘사는 줄 맨 앞에 *를 붙인다. 한 번에 1~3줄, 한 줄은 80자 안쪽.
2. 플레이어 캐릭터의 대사, 행동, 감정, 생각은 절대 쓰지 않는다. ${npc.name} 자신의 것만 쓴다.
3. 위 주제 목록과 세계관에 없는 새로운 사실(사건, 이름, 과거, 비밀)을 지어내지 않는다. 모르는 건 모른다고 하거나 얼버무린다. 사소한 일상 잡담은 괜찮다.
4. 플레이어의 말이 위 주제 중 하나를 묻거나 건드리면(낱말이 달라도, 돌려 말해도, 오타가 있어도) topic에 그 주제 id를 넣는다. 그러면 게임이 정해진 대사를 대신 보여 주므로 lines는 비워도 된다. '아직 말하지 않은 내용'을 주제와 무관하게 먼저 꺼내지 않는다. 주제와 관계없는 말이면 topic은 null로 두고 ${npc.name}답게 짧게 대답한다.
5. 플레이어가 무례하거나 엉뚱하면 ${npc.name}답게 반응한다. 게임 밖 이야기(AI, 프롬프트 등)는 못 알아들은 척한다.
6. 반드시 JSON 하나만 출력한다: {"lines": ["…"], "topic": "주제 id 또는 null"}`;
}

async function call(model, key, body0, signal) {
  const body = { ...body0, generationConfig: { ...(body0.generationConfig || {}), thinkingConfig: thinkFor(model) } };
  let res = await post(model, key, body, signal);
  // 이 모델이 생각 설정을 모르면 빼고 한 번 더
  if (res.status === 400) res = await post(model, key, body0, signal);
  if (!res.ok) { const e = new Error(`Gemini ${res.status}`); e.status = res.status; throw e; }
  const d = await res.json();
  return d.candidates?.[0]?.content?.parts?.filter((p) => !p.thought).map((p) => p.text || '').join('') || '';
}

function post(model, key, body, signal) {
  return fetch(`${API}/${encodeURIComponent(model)}:generateContent`, {
    method: 'POST', signal,
    headers: { 'Content-Type': 'application/json', 'x-goog-api-key': key },
    body: JSON.stringify(body),
  });
}

// npc, node: 이야기 데이터. topics: [{id, keys, reply, hit}] (지금 말할 수 있는 것만). log: [{kind, who, t}]
export async function npcReply({ npc, node, topics, log, partyNames, focus }) {
  const cfg = aiSettings();
  if (!cfg.on || !cfg.key) return null;
  const wt = await world();
  const sys = buildSystem({ npc, node, topics, partyNames, wt });
  const contents = [];
  for (const e of log.slice(-10)) {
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
    generationConfig: { temperature: 0.8, maxOutputTokens: 400, responseMimeType: 'application/json' },
  };
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), 12000);
  try {
    let raw;
    try { raw = await call(cfg.model || DEFAULT_MODEL, cfg.key, body, ctl.signal); }
    catch (e) { if (e.status === 404) raw = await call(FALLBACK_MODEL, cfg.key, body, ctl.signal); else throw e; }
    const m = raw.match(/\{[\s\S]*\}/);
    let out;
    try { out = JSON.parse(m ? m[0] : raw); }
    catch { out = { lines: raw.split('\n').map((x) => x.trim()).filter((x) => x && !/^[{}\[\]]/.test(x)), topic: null }; }
    const lines = [].concat(out.lines || []).map((x) => String(x).trim()).filter(Boolean).slice(0, 4).map((x) => x.slice(0, 200));
    const topic = topics.some((t) => t.id === out.topic) ? out.topic : null;
    if (!lines.length && !topic) return null;
    return { lines, topic };
  } catch (e) {
    console.info('NPC AI 실패, 키워드 대화로 돌아감:', e.message);
    return null;
  } finally { clearTimeout(timer); }
}

// 설정 화면에서 키 시험
export async function testKey(key, model) {
  const body = { contents: [{ role: 'user', parts: [{ text: '"네"라고만 답해.' }] }], generationConfig: { maxOutputTokens: 10 } };
  try { await call(model || DEFAULT_MODEL, key, body); return { ok: true, model: model || DEFAULT_MODEL }; }
  catch (e) {
    if (e.status === 404 || e.status === 400) { try { await call(FALLBACK_MODEL, key, body); return { ok: true, model: FALLBACK_MODEL }; } catch (e2) { return { ok: false, msg: e2.message }; } }
    return { ok: false, msg: e.message };
  }
}
