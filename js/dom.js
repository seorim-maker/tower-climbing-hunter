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
export const $ = (id) => document.getElementById(id);
export const put = (node, ...kids) => node.replaceChildren(...kids.flat().filter((k) => k !== null && k !== undefined && k !== false));


export const ITEM_ICONS = new Set(['agwiLiver', 'anklet', 'baton', 'boots', 'bouquet', 'cake', 'campStew', 'candle', 'candy', 'charm', 'coat', 'coin', 'core', 'cupRamen', 'dagger', 'dahwiLog', 'dasomCharm', 'dawn', 'dreamRice', 'earpiece', 'egg', 'eggRice', 'energyBar', 'eye', 'fang', 'fountainPen', 'friedSnack', 'glove', 'greens', 'gukbap', 'hairTie', 'hairpin', 'honey', 'ingot', 'injeolmi', 'kimchi', 'kimchiStew', 'knife', 'leather', 'macaron', 'mpPotion', 'mug', 'mysteryCan', 'nameBook', 'noodles', 'onigiri', 'perfume', 'photocard', 'plate', 'plush', 'pork', 'potion', 'ration', 'rice', 'riftNecklace', 'riftPepper', 'riftRing', 'ring', 'saltBread', 'saltFlower', 'saltLetter', 'saltRice', 'sandwich', 'scarf', 'silk', 'soupCoupon', 'springNoodle', 'staff', 'tofu', 'towerMini', 'veil', 'vest', 'wand', 'watch', 'wine']);
// 소지품 그림: 요리 결과물(이름_등급)은 기본 그림을 같이 쓴다
export function iconKey(id, ch) {
  const k = ch?.items?.[id]?.icon || String(id).replace(/_\d$/, '');
  return ITEM_ICONS.has(k) ? k : null;
}
export function itemIcon(id, ch, cls = 'mini-icon') {
  const k = iconKey(id, ch);
  return k ? el('img', { class: cls, src: `img/items/${k}.png`, alt: '', 'aria-hidden': 'true' }) : null;
}
