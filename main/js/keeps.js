// 선물받은 물건 (유림 2027-01-01): 같은 물건이라도 내가 산 것과 따로 센다.
// p.giftNotes[물건] = [{ from, msg, date, w }] 한 칸이 선물받은 것 하나. w = 'bag' 인벤토리 | 'pouch' 주머니 | 'on' 장착 중
// 개수는 전과 같이 p.items / p.pouch에 함께 들어 있고, 그 가운데 몇 개가 선물인지만 여기서 안다
export const GIFT_TAG = '(선물받은 것)';
const held = (p, id, w) => (w === 'pouch' ? p.pouch?.[id] : p.items?.[id]) || 0;
export const giftsIn = (p, id, w) => (p.giftNotes?.[id] || []).filter((g) => (g.w || 'bag') === w);
export const giftN = (p, id, w) => Math.min(held(p, id, w), giftsIn(p, id, w).length);

// 목록 한 줄을 둘로: 내 것 [id, n, false] 과 선물받은 것 [id, n, true]
export function splitGifts(p, list, w) {
  return list.flatMap(([id, n]) => {
    const g = w === 'any' ? Math.min(n, giftN(p, id, 'bag') + giftN(p, id, 'pouch')) : giftN(p, id, w);
    return [n - g > 0 ? [id, n - g, false] : null, g > 0 ? [id, g, true] : null].filter(Boolean);
  });
}

// 하나를 꺼낼 데: 선물을 콕 집지 않았으면 내가 산 것부터, 선물받은 것은 맨 나중에
export function pickFrom(p, id, from, gift) {
  const ws = from ? [from] : ['pouch', 'bag'];
  const own = ws.find((w) => held(p, id, w) - giftN(p, id, w) > 0);
  const got = ws.find((w) => giftN(p, id, w) > 0);
  return gift ? (got ? { w: got, gift: true } : own ? { w: own } : null) : own ? { w: own } : got ? { w: got, gift: true } : null;
}
export function pullNote(p, id, w) {
  const list = p.giftNotes?.[id];
  const i = list ? list.findIndex((g) => (g.w || 'bag') === w) : -1;
  if (i < 0) return null;
  const [note] = list.splice(i, 1);
  if (!list.length) delete p.giftNotes[id];
  return note;
}
export function putNote(p, id, note, w) {
  p.giftNotes = p.giftNotes || {};
  (p.giftNotes[id] = p.giftNotes[id] || []).push({ ...note, w });
}

// 다 쓴 선물의 표시를 지운다 (요리 재료·전투처럼 개수만 줄이는 데가 많아서, 화면을 새로 그릴 때마다 맞춘다)
export function trimGifts(p, worn = []) {
  for (const id of Object.keys(p.giftNotes || {})) {
    const on = worn.filter((x) => x === id).length;
    while (giftsIn(p, id, 'on').length > on) { const n = pullNote(p, id, 'on'); if (held(p, id, 'bag') > giftsIn(p, id, 'bag').length) putNote(p, id, n, 'bag'); } // 벗은 장비는 인벤토리로
    for (const w of ['bag', 'pouch']) while (giftsIn(p, id, w).length > held(p, id, w)) pullNote(p, id, w);
  }
}

// 예전 저장: 먹은 뒤에도 표시가 남아 있었다 → 받은 뒤에 쓴 만큼 지우고, 남은 것이 어디에 있는지 적는다
const JOSA = /^(을\(를\)|을|를) 선물받았다/;
export function fixOldGifts(p, nameOf, worn = []) {
  for (const id of Object.keys(p.giftNotes || {})) {
    const list = p.giftNotes[id];
    if (!Array.isArray(list) || list.every((g) => g.w)) continue;
    const name = `「${nameOf(id)}」`, log = (p.journal || []).filter((e) => typeof e.t === 'string' && e.t.includes(name));
    const first = log.findIndex((e) => JOSA.test(e.t.slice(e.t.indexOf(name) + name.length)));
    const used = log.slice(first + 1).filter((e) => /^(을\(를\)|을|를) (먹었다|썼다|선물했다)|^ 하나를 버렸다/.test(e.t.slice(e.t.indexOf(name) + name.length))).length;
    const left = list.slice(Math.min(list.length, used)).map((g) => ({ from: g.from, msg: g.msg, date: g.date }));
    delete p.giftNotes[id];
    let on = worn.filter((x) => x === id).length;
    for (const g of left) {
      if (on > 0) { on -= 1; putNote(p, id, g, 'on'); }
      else if (held(p, id, 'bag') > giftsIn(p, id, 'bag').length) putNote(p, id, g, 'bag');
      else if (held(p, id, 'pouch') > giftsIn(p, id, 'pouch').length) putNote(p, id, g, 'pouch');
    }
  }
}
