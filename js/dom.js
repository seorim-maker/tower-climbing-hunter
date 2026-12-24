// 화면 조각을 만드는 작은 도구들 (game-ui.js, ui-daily.js가 같이 쓴다)
import { koFix } from './ko.js';

export const el = (tag, props = {}, ...children) => {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) {
    if (k === 'class') n.className = v;
    else if (k === 'on') for (const [ev, fn] of Object.entries(v)) n.addEventListener(ev, fn);
    else if (k === 'style') n.style.cssText = v;
    else if (k === 'value') n.value = v;
    else if (v !== undefined && v !== null && v !== false) n.setAttribute(k, v === true ? '' : v);
  }
  for (const c of children.flat()) if (c !== null && c !== undefined && c !== false) n.append(typeof c === 'string' ? koFix(c) : c);
  return n;
};
// 두상 그림 경로. 제작 패키지의 초상화(./portraits/*.png)는 이름표로 찾고, 나머지는 img/portraits
// (제작 패키지 초상화가 오면 여기에 id → 파일 이름. 지금은 직접 그린 두상 img/portraits를 쓴다)
export const PKG_FACES = {};
export const faceSrc = (id) => (PKG_FACES[id] ? `portraits/${PKG_FACES[id]}.png` : `img/portraits/${id}.png`);
export const $ = (id) => document.getElementById(id);
export const put = (node, ...kids) => node.replaceChildren(...kids.flat().filter((k) => k !== null && k !== undefined && k !== false));


export const ITEM_ICONS = new Set(['abyssLotus', 'agwiLiver', 'anklet', 'badge', 'baton', 'beef', 'boots', 'bouquet', 'cake', 'campStew', 'candle', 'candy', 'charm', 'cloak', 'coat', 'coffee', 'coin', 'core', 'cupRamen', 'dagger', 'dahwiLog', 'dasomCharm', 'dawn', 'doenjang', 'dreamRice', 'earpiece', 'egg', 'eggRice', 'energyBar', 'eye', 'fang', 'fountainPen', 'friedSnack', 'glove', 'greens', 'gukbap', 'hairTie', 'hairpin', 'honey', 'hotpot', 'ingot', 'injeolmi', 'jeyuk', 'kimchi', 'kimchiStew', 'knife', 'koshari', 'leather', 'letter', 'lid', 'lizardTail', 'macaron', 'mpPotion', 'mug', 'mysteryCan', 'nameBook', 'noodles', 'onigiri', 'perfume', 'photocard', 'plate', 'plush', 'pork', 'potion', 'ration', 'rice', 'riftNecklace', 'riftPepper', 'riftRing', 'ring', 'salmon', 'saltBread', 'saltFlower', 'saltLetter', 'saltRice', 'sandwich', 'scarf', 'silk', 'skewer', 'soup', 'soupCoupon', 'spoon', 'file', 'springNoodle', 'staff', 'steak', 'suit', 'tofu', 'towerMini', 'veil', 'vest', 'wand', 'watch', 'wine', 'wolfBone', 'jar', 'armband', 'redStew', 'goldEelBox', 'starTartare', 'redShell', 'spiceBag', 'sunDate', 'towerHoney', 'starBeef', 'glacierSalmon', 'rainSeal', 'witnessShard', 'mutedDagger', 'beer', 'soju', 'chinaTea', 'blackCard', 'maneriaCoupon', 'veilShard', 'apologyForm', 'logHalf', 'jinhoTag', 'pandoraCode', 'jacksonCard', 'congoSample', 'cnMemo', 'sampleKit', 'viktorFlask', 'whiteShard', 'hatchKey', 'usbYuri', 'otpCard', 'serverCopy', 'ohSleeve', 'tunerWatch', 'blackScalpel', 'jinwooKnife', 'scriptPage', 'newPage', 'grayCord', 'jongsuVest', 'orange', 'ohGlasses', 'zeroPact', 'nameClause', 'returnLine', 'lionBand', 'paperMask', 'whiteEdge', 'exPrint', 'tuneRing']);
// 소지품 그림: 요리 결과물(이름_등급)은 기본 그림을 같이 쓴다
export function iconKey(id, ch) {
  const k = ch?.items?.[id]?.icon || String(id).replace(/_\d$/, '');
  return ITEM_ICONS.has(k) ? k : null;
}
export function itemIcon(id, ch, cls = 'mini-icon') {
  const k = iconKey(id, ch);
  return k ? el('img', { class: cls, src: `img/items/${k}.png`, alt: '', 'aria-hidden': 'true' }) : null;
}

// 작은 선 그림 아이콘 (글자 대신 쓰는 버튼용)
const ICON_PATHS = {
  trash: '<path d="M4 7h16M9 7V4.5h6V7M6.5 7l1 13h9l1-13M10 11v6M14 11v6"/>',
  door: '<path d="M6 21V3h12v18M3 21h18M14.5 12.5h.01"/>',
  bell: '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 20a2 2 0 0 0 4 0"/>',
  hammer: '<path d="M14 4l6 6-3 3-6-6zM11 7l-8 8 3 3 8-8"/>',
};
export function icon(name, label) {
  const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  s.setAttribute('viewBox', '0 0 24 24');
  s.setAttribute('class', `ico ico-${name}`);
  s.setAttribute('aria-hidden', 'true');
  s.innerHTML = ICON_PATHS[name] || '';
  if (!label) return s;
  const w = document.createElement('span');
  w.className = 'sr-only';
  w.textContent = label;
  const f = document.createDocumentFragment();
  f.append(s, w);
  return f;
}
