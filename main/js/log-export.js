// 엔딩 뒤에 내려받는 전체 기록 (HTML 한 장).
// 두 사람의 이야기 전부: 본 장면, 고른 행동, 판정, 직접 한 말, 속마음과 혼잣말, 비밀 정보, 힌트, 폰 메시지까지 숨김 없이.
import { ROLES } from './game.js';
import { FACES } from './game-ui.js';
import { faceSrc } from './dom.js';

const esc = (t) => String(t ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

async function dataUrl(src) {
  try {
    const res = await fetch(src);
    if (!res.ok) return null;
    const blob = await res.blob();
    return await new Promise((ok) => {
      const fr = new FileReader();
      fr.onload = () => ok(fr.result);
      fr.onerror = () => ok(null);
      fr.readAsDataURL(blob);
    });
  } catch {
    return null;
  }
}

// 기록(records)으로 묶인 장과 아직 묶이지 않은 나머지
function chaptersOf(p) {
  const out = [];
  let from = 0;
  for (const r of p.records || []) {
    out.push({ title: r.title, entries: r.entries || p.journal.slice(from, from + r.count) });
    from += r.count;
  }
  if (from < p.journal.length) out.push({ title: '마지막 장', entries: p.journal.slice(from) });
  return out;
}

const faceKey = (who, faces) => `fc${Object.keys(faces).indexOf(who)}`;

// 이미 따옴표로 감싼 대사는 한 번 더 감싸지 않는다
const quote = (t) => (/^[“"‘]/.test(String(t).trim()) ? esc(t) : `“${esc(t)}”`);

function entryHtml(e, faces) {
  // 두상은 CSS에 한 번만 넣고 줄마다 클래스로 가리킨다 (파일 크기를 줄인다)
  const face = (who) => (faces[who] ? `<i class="f ${faceKey(who, faces)}"></i>` : '');
  switch (e.k) {
    case 'scene': return `<h4 class="scene">${esc(e.t)}${e.place ? `<small>${esc(e.place)}</small>` : ''}</h4>`;
    case 'text': return `<p>${esc(e.t)}</p>`;
    case 'choice': return `<p class="choice">▶ ${esc(e.t)}</p>`;
    case 'roll': return `<p class="roll">🎲 ${esc(e.t)}</p>`;
    case 'npc': return `<div class="line">${face(e.who)}<div><b>${esc(e.who)}</b><span>${quote(e.t)}</span></div></div>`;
    case 'say': return `<div class="line pc">${face(e.who)}<div><b>${esc(e.who)}${e.alone ? ' <i>(혼잣말)</i>' : ''}</b><span>${quote(e.t)}</span></div></div>`;
    case 'heard': return `<div class="line heard">${face(e.who)}<div><b>${esc(e.who)} <i>(들은 말)</i></b><span>${quote(e.t)}</span></div></div>`;
    case 'think': return `<p class="think">(속마음) ${esc(e.t)}</p>`;
    case 'ooc': return `<p class="think">(잡담 · ${esc(e.who)}) ${esc(e.t)}</p>`;
    case 'sys': return `<p class="sys">${esc(e.t)}</p>`;
    case 'doc': return `<div class="secret"><div class="tag">보여 준 것</div><h5>${esc(e.t)}</h5>${(e.body || []).map((t) => `<p>${esc(t)}</p>`).join('')}</div>`;
    case 'secret': return `<div class="secret"><div class="tag">비밀 정보</div><h5>${esc(e.t)}</h5>${(e.body || []).map((t) => `<p>${esc(t)}</p>`).join('')}</div>`;
    case 'day': return `<h4 class="day">― ${esc(e.t)} ―</h4>`;
    case 'battle': return `<div class="battle"><div class="tag">전투 기록 · ${esc(e.t)}</div>${(e.lines || []).map((l) => {
      if (typeof l === 'string') return l.startsWith('¶') ? `<p class="desc"><span>${esc(l.slice(1))}</span></p>` : l.startsWith('§') ? `<p class="hl">${esc(l.slice(1))}</p>` : `<p${l.startsWith('──') ? ' class="rnd"' : ''}>${esc(l)}</p>`;
      if (l.k === 'say') return `<p class="bsay"><b>${esc(l.who || '')}</b> ${quote(l.t)}</p>`;
      if (l.k === 'think') return `<p class="think">(속마음${l.who ? ` · ${esc(l.who)}` : ''}) ${esc(l.t)}</p>`;
      return `<p>${esc(l.t || '')}</p>`;
    }).join('')}</div>`;
    case 'hint': return `<div class="hint${e.ok ? '' : ' fail'}"><div class="tag">지능 판정 · ${esc(e.t)}</div>${(e.body || []).map((t) => `<p>${esc(t)}</p>`).join('')}</div>`;
    default: return e.t ? `<p>${esc(e.t)}</p>` : '';
  }
}

export async function buildLogHtml(s, ch) {
  // 등장한 이름의 두상을 그림 파일에서 읽어 HTML 안에 넣는다 (파일 하나로 열리게)
  const names = new Set();
  for (const r of ROLES) {
    names.add(s.players[r].char.name);
    for (const e of s.players[r].journal) if (e.who) names.add(e.who);
  }
  const faces = {};
  await Promise.all([...names].map(async (n) => {
    const pc = ROLES.map((r) => s.players[r].char).find((c) => c.name === n);
    const id = pc?.face || FACES[n];
    if (!id) return;
    const url = await dataUrl(faceSrc(id));
    if (url) faces[n] = url;
  }));

  const date = new Date().toLocaleString('ko-KR');
  const cols = ROLES.map((r) => {
    const p = s.players[r];
    const c = p.char;
    const chapters = chaptersOf(p);
    const secrets = p.secrets || [];
    return `<section class="pc-col">
  <header class="pc-head">${faces[c.name] ? `<img src="${faces[c.name]}" alt="">` : ''}<div><h2>${esc(c.name)}의 이야기</h2>
  <p>${esc(c.grade)}급 · ${esc(c.abilityName)} · ${esc(c.title || '')}${p.dead ? ' · <b>사망</b>' : ''}</p>
  <p class="meta">칭호: ${p.titles.length ? p.titles.map(esc).join(', ') : '없음'} · 비밀 정보 ${secrets.length}개</p></div></header>
  <nav>${chapters.map((x, i) => `<a href="#${r}-${i}">${esc(x.title)}</a>`).join('')}</nav>
  ${chapters.map((x, i) => `<article id="${r}-${i}"><h3>${esc(x.title)}</h3>${x.entries.map((e) => entryHtml(e, faces)).join('\n')}</article>`).join('\n')}
  ${secrets.length ? `<article><h3>${esc(c.name)}만 알던 것 (비밀 정보 모음)</h3>${secrets.map((x) => `<div class="secret"><h5>${esc(x.title)}</h5>${x.text.map((t) => `<p>${esc(t)}</p>`).join('')}</div>`).join('')}</article>` : ''}
</section>`;
  });

  const nameOf = (role) => s.players[role]?.char.name || role;
  const chat = (s.chat || []).map((m) => {
    const who = m.from === 'npc' ? m.who : m.from === 'sys' ? '시스템' : nameOf(m.from);
    const notes = [m.ed ? '수정됨' : '', m.fail ? '전송 실패' : '', m.fake ? '가짜 메시지' : '', m.to ? `${nameOf(m.to)}에게만 보임` : ''].filter(Boolean).join(' · ');
    const t = new Date(m.ts || 0).toLocaleTimeString('ko-KR', { hour: '2-digit', minute: '2-digit' });
    return `<div class="msg"><b>${esc(who)}</b> <small>${esc(t)}${notes ? ` · ${esc(notes)}` : ''}</small><p>${esc(m.text)}</p></div>`;
  }).join('\n');

  const ending = s.over === 'clear' ? '두 사람의 이야기는 끝까지 이어졌다.' : s.over === 'dead' ? '탑은 두 사람을 돌려보내지 않았다.' : '이야기는 아직 끝나지 않았다.';

  return `<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(ch.title || '탑을 등반하는 헌터')} · 전체 기록</title>
<style>
body{margin:0;background:#eef1f8;color:#1c2233;font-family:'Apple SD Gothic Neo','Malgun Gothic',sans-serif;line-height:1.75;font-size:15px}
.top{background:#4d63ac;color:#fff;padding:22px 28px}.top h1{margin:0 0 4px;font-size:22px}.top p{margin:0;opacity:.85}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:18px;padding:18px;align-items:start}
@media(max-width:1000px){.cols{grid-template-columns:1fr}}
.pc-col{background:#fff;border:1px solid #dde2ef;border-radius:10px;padding:16px 20px}
.pc-head{display:flex;gap:14px;align-items:center;border-bottom:2px solid #4d63ac;padding-bottom:10px;margin-bottom:10px}
.pc-head img{width:72px;height:72px;image-rendering:pixelated;border:1px solid #c2cae0;border-radius:6px}
.pc-head h2{margin:0;color:#121730}.pc-head p{margin:0}.meta{font-size:12px;color:#6a7290}
nav{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 14px}nav a{font-size:12px;background:#e4e9f7;color:#3a4d8c;border-radius:999px;padding:1px 10px;text-decoration:none}
article{border-top:1px solid #dde2ef;padding-top:8px;margin-top:14px}article h3{color:#3a4d8c;margin:6px 0}
h4.scene{margin:18px 0 6px;color:#121730;font-size:15px}h4.scene small{display:block;font-weight:400;color:#6a7290;font-size:12px}
p{margin:0 0 8px}.choice{color:#3a4d8c;font-weight:600}.roll{font-size:12px;color:#6a7290}.sys{font-size:13px;color:#3d4459;background:#f3f5fb;border-radius:6px;padding:3px 8px}
.think{color:#6a7290;font-style:italic}
.line{display:flex;gap:8px;align-items:flex-start;margin:0 0 8px}.line .f{width:40px;height:40px;image-rendering:pixelated;border:1px solid #dde2ef;border-radius:4px;flex:none;background:#fff center/cover no-repeat}
${Object.keys(faces).map((n) => `.line .f.${faceKey(n, faces)}{background-image:url(${faces[n]})}`).join('\n')}
.line b{display:block;font-size:12px;color:#3a4d8c}.line i{font-weight:400;color:#6a7290}.line.pc span{color:#121730;font-weight:600}.line.heard{opacity:.8}
.secret{border:1px solid #4d63ac;background:linear-gradient(160deg,#e4e9f7,#fff);border-radius:8px;padding:10px 14px;margin:10px 0}
.secret h5{margin:0 0 6px;font-size:15px}.tag{font-size:11px;color:#4d63ac;font-weight:700;letter-spacing:1px}
.battle{border:1px solid #c2cae0;background:#f3f5fb;border-radius:8px;padding:8px 14px;margin:10px 0;font-size:13px}.battle p{margin:2px 0}.battle .rnd{text-align:center;color:#3a4d8c;font-weight:700;margin-top:8px}.battle .bsay b{color:#4d63ac}.battle .hl{background:#fff;border:1.5px solid #6d82c9;border-radius:6px;padding:3px 7px;margin:5px 0}.battle .desc{font-weight:700;color:#1e2a55}.battle .desc span{background:linear-gradient(180deg,transparent 40%,rgba(120,170,255,.45) 40%,rgba(120,170,255,.45) 92%,transparent 92%)}h4.day{text-align:center;color:#3a4d8c;margin:22px 0 10px}
.hint{border-left:3px solid #4d63ac;background:#f3f5fb;padding:6px 12px;margin:8px 0}.hint.fail{border-left-color:#9aa1b8;color:#6a7290}
.chat{margin:0 18px 30px;background:#fff;border:1px solid #dde2ef;border-radius:10px;padding:16px 20px}.chat h2{margin-top:0}
.msg{border-bottom:1px dashed #dde2ef;padding:6px 0}.msg small{color:#6a7290}.msg p{margin:2px 0 0}
</style></head><body>
<div class="top"><h1>${esc(ch.title || '탑을 등반하는 헌터')} · 두 사람의 전체 기록</h1><p>${esc(ending)} · ${esc(date)} 저장 · 속마음, 혼잣말, 비밀 정보를 숨기지 않은 판본</p></div>
<div class="cols">${cols.join('\n')}</div>
<div class="chat"><h2>휴대폰 메시지 전체</h2>${chat || '<p>주고받은 메시지가 없다.</p>'}</div>
</body></html>`;
}

export async function downloadLog(s, ch) {
  const html = await buildLogHtml(s, ch);
  const blob = new Blob([html], { type: 'text/html;charset=utf-8' });
  const a = document.createElement('a');
  const names = ROLES.map((r) => s.players[r].char.name).join('-');
  a.href = URL.createObjectURL(blob);
  a.download = `탑을등반하는헌터-전체기록-${names}.html`;
  document.body.append(a);
  a.click();
  setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 2000);
}
