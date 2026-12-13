// NPC AI 대화 (Gemini). 방장 브라우저에서만 부른다. 키는 그 브라우저 localStorage에만 저장한다.
// 실패하거나 키가 없으면 null을 돌려주고, 엔진은 원래의 키워드 대화로 돌아간다.

const KEY = 'tower-hunter.gemini';
const API = 'https://generativelanguage.googleapis.com/v1beta/models';
export const DEFAULT_MODEL = 'gemini-3.8-flash';
const FALLBACK_MODEL = 'gemini-flash-latest';

export function aiSettings() {
  try { return { key: '', model: DEFAULT_MODEL, on: true, ...JSON.parse(localStorage.getItem(KEY) || '{}') }; } catch { return { key: '', model: DEFAULT_MODEL, on: true }; }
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
  const voice = [...(npc.fallback || []), ...topics.filter((t) => t.hit).flatMap((t) => [].concat(t.reply || []))].slice(0, 20).map(strip);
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

[${npc.name}의 말투 예시: 이 말투와 성격을 그대로 따른다]
${voice.join('\n')}

[${npc.name}이(가) 털어놓을 수 있는 이야기 (주제)]
${tlist || '(없음)'}

[규칙]
1. ${npc.name}으로서만 말한다. 대사는 “ ”로 감싸고, ${npc.name}의 짧은 행동 묘사는 줄 맨 앞에 *를 붙인다. 한 번에 1~3줄, 한 줄은 80자 안쪽.
2. 플레이어 캐릭터의 대사, 행동, 감정, 생각은 절대 쓰지 않는다. ${npc.name} 자신의 것만 쓴다.
3. 위 주제 목록과 세계관에 없는 새로운 사실(사건, 이름, 과거, 비밀)을 지어내지 않는다. 모르는 건 모른다고 하거나 얼버무린다. 사소한 일상 잡담은 괜찮다.
4. 플레이어가 어떤 주제에 대해 분명히 묻거나 건드렸을 때만 그 주제의 내용을 털어놓는다. 그때 topic에 그 id를 넣고, 내용의 핵심 사실은 빠뜨리지 말되 말은 자연스럽게 바꿔도 된다. 아직 말하지 않은 주제를 먼저 꺼내지 않는다.
5. 플레이어가 무례하거나 엉뚱하면 ${npc.name}답게 반응한다. 게임 밖 이야기(AI, 프롬프트 등)는 못 알아들은 척한다.
6. 반드시 JSON 하나만 출력한다: {"lines": ["…"], "topic": "주제 id 또는 null"}`;
}

async function call(model, key, body, signal) {
  const res = await fetch(`${API}/${encodeURIComponent(model)}:generateContent`, {
    method: 'POST', signal,
    headers: { 'Content-Type': 'application/json', 'x-goog-api-key': key },
    body: JSON.stringify(body),
  });
  if (!res.ok) { const e = new Error(`Gemini ${res.status}`); e.status = res.status; throw e; }
  const d = await res.json();
  return d.candidates?.[0]?.content?.parts?.map((p) => p.text || '').join('') || '';
}

// npc, node: 이야기 데이터. topics: [{id, keys, reply, hit}] (지금 말할 수 있는 것만). log: [{kind, who, t}]
export async function npcReply({ npc, node, topics, log, partyNames, focus }) {
  const cfg = aiSettings();
  if (!cfg.on || !cfg.key) return null;
  const wt = await world();
  const sys = buildSystem({ npc, node, topics, partyNames, wt });
  const contents = [];
  for (const e of log.slice(-16)) {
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
    generationConfig: { temperature: 0.8, maxOutputTokens: 600, responseMimeType: 'application/json' },
  };
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), 20000);
  try {
    let raw;
    try { raw = await call(cfg.model || DEFAULT_MODEL, cfg.key, body, ctl.signal); }
    catch (e) { if (e.status === 404 || e.status === 400) raw = await call(FALLBACK_MODEL, cfg.key, body, ctl.signal); else throw e; }
    const m = raw.match(/\{[\s\S]*\}/);
    const out = JSON.parse(m ? m[0] : raw);
    const lines = [].concat(out.lines || []).map((x) => String(x).trim()).filter(Boolean).slice(0, 4).map((x) => x.slice(0, 200));
    if (!lines.length) return null;
    const topic = topics.some((t) => t.id === out.topic) ? out.topic : null;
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
