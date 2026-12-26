// 눈금 설명 말풍선 ([data-tip]). 스크롤되는 칸 안에서도 잘리지 않게 화면 맨 위 층에 따로 띄우고, 화면 밖으로 나가지 않게 자리를 잡는다.
const GAP = 8, EDGE = 8;
let pop, owner = null, viaFocus = false, px = 0, py = 0;

const tipOf = (n) => n?.closest?.('[data-tip]') || null;

function place() {
  const r = owner.getBoundingClientRect(), w = pop.offsetWidth, h = pop.offsetHeight;
  const vw = document.documentElement.clientWidth, vh = window.innerHeight;
  const above = r.top - GAP - h, below = r.bottom + GAP;
  const y = above >= EDGE ? above : below + h <= vh - EDGE ? below : Math.max(EDGE, vh - EDGE - h);
  pop.style.left = `${Math.max(EDGE, Math.min(r.left, vw - EDGE - w))}px`;
  pop.style.top = `${y}px`;
}
function hide() { owner = null; pop.hidden = true; }
function show(n, focus = false) {
  if (!n?.dataset.tip) return hide();
  const first = !owner;
  owner = n; viaFocus = focus;
  if (pop.textContent !== n.dataset.tip) pop.textContent = n.dataset.tip;
  pop.hidden = false; place();
  if (first) requestAnimationFrame(follow);
}
// 떠 있는 동안 화면이 다시 그려지거나 스크롤되면 따라간다
function follow() {
  if (!owner) return;
  if (!owner.isConnected || !owner.getClientRects().length) {
    const again = viaFocus ? null : tipOf(document.elementFromPoint(px, py));
    if (!again) return hide();
    owner = again; pop.textContent = again.dataset.tip;
  }
  place(); requestAnimationFrame(follow);
}

export function initTips() {
  pop = document.createElement('div');
  pop.className = 'tip-pop'; pop.hidden = true; pop.setAttribute('aria-hidden', 'true');
  document.body.append(pop);
  document.addEventListener('pointerover', (e) => { px = e.clientX; py = e.clientY; const n = tipOf(e.target); if (n) show(n); else if (owner && !viaFocus) hide(); });
  // 눌러서 띄운 것도 마우스를 실제로 다른 데로 옮기면 닫는다 (터치 뒤에 따라오는 가짜 마우스 신호는 무시)
  document.addEventListener('pointermove', (e) => { px = e.clientX; py = e.clientY; if (owner && viaFocus && e.pointerType === 'mouse' && tipOf(e.target) !== owner) hide(); }, { passive: true });
  document.documentElement.addEventListener('pointerleave', () => { if (owner && !viaFocus) hide(); });
  document.addEventListener('focusin', (e) => { const n = tipOf(e.target); if (n) show(n, true); });
  document.addEventListener('focusout', () => { if (owner) hide(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && owner) hide(); });
}
