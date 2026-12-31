// 끝에 남는 책 한 권 (본 게임 32챕터). 두 사람이 한 해 동안 직접 적은 글만 모아 한 권으로 보여 주고, 파일 한 장으로 내려받게 한다
// node.book = { title:{ key, char, def }, vol:글, by:글, first:{ key, char, def, label }, lines:[{ key, ch, at:글 | {charId:글} }], tail:글, save:단추 글 }
import { by } from './pages.js';
const esc = (t) => String(t ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
export function bookOf(node, s) {
  const B = node.book, N = s.names || {}, P = Object.values(s.players), nm = (c) => P.find((x) => x.charId === c)?.char.name || '';
  const get = (q) => (N[`${q.key}_${q.char}`] || '').trim() || q.def;
  const rows = [];
  for (const x of B.lines) for (const c of ['taeha', 'hanryeong']) { const t = (N[`${x.key}_${c}`] || '').trim(), at = by(x.at, c); if (t && at) rows.push({ ch: x.ch, at, who: nm(c), t }); }
  return { title: get(B.title), vol: B.vol, by: B.by, first: get(B.first), firstLabel: B.first.label, firstBy: nm(B.first.char), rows, tail: B.tail };
}
export function bookHtml(node, s) {
  const b = bookOf(node, s);
  return `<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(b.title)} ${esc(b.vol)}</title><style>
body{margin:0;background:#dfe3ee;color:#23263a;font-family:'Noto Serif KR','Nanum Myeongjo','Apple SD Gothic Neo','Malgun Gothic',serif;line-height:1.9}
main{max-width:640px;margin:28px auto;background:#fffdf6;border-left:14px solid #27305c;border-radius:4px 10px 10px 4px;padding:44px 40px;box-sizing:border-box}
@media(max-width:560px){main{margin:0;border-radius:0;padding:30px 22px}}
h1{font-size:30px;margin:20px 0 2px;line-height:1.4;overflow-wrap:anywhere}.vol{color:#b0302a;font-weight:700;margin:0 0 26px}.by{color:#5d6380;margin:0 0 44px}
.row{border-top:1px solid #e4dfcf;padding:12px 0}.row small{display:block;color:#7a7f98;font-size:13px}.row p{margin:2px 0 0;font-size:17px;overflow-wrap:anywhere}
.first{margin-top:40px;border:1px dashed #b9b4a2;padding:22px;background:#fff}.first small{color:#7a7f98}.first p{font-size:20px;margin:6px 0 0;overflow-wrap:anywhere}.tail{margin-top:26px;color:#5d6380}
</style></head><body><main><h1>${esc(b.title)}</h1><p class="vol">${esc(b.vol)}</p><p class="by">${esc(b.by)}</p>
${b.rows.map((r) => `<div class="row"><small>${esc(r.ch)}챕터 · ${esc(r.at)} · ${esc(r.who)}</small><p>${esc(r.t)}</p></div>`).join('\n')}
<div class="first"><small>${esc(b.firstLabel)} · ${esc(b.firstBy)}</small><p>${esc(b.first)}</p></div><p class="tail">${esc(b.tail)}</p></main></body></html>`;
}
export function downloadBook(node, s) {
  const a = document.createElement('a'), b = bookOf(node, s);
  a.href = URL.createObjectURL(new Blob([bookHtml(node, s)], { type: 'text/html;charset=utf-8' }));
  a.download = `${b.title.replace(/[\\/:*?"<>|.]+/g, ' ').trim().slice(0, 40) || '책'} ${b.vol}.html`;
  document.body.append(a); a.click();
  setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 2000);
}
