// 한국어 조사 고르기
// 받침에 맞게 조사를 고른다: 하루이(가) → 하루가, 시안은(는) → 시안은
const PAIRS = { '이(가)': ['이', '가'], '은(는)': ['은', '는'], '을(를)': ['을', '를'], '과(와)': ['과', '와'], '아(야)': ['아', '야'], '이(나)': ['이나', '나'], '(이)나': ['이나', '나'], '(이)랑': ['이랑', '랑'], '(으)로': ['으로', '로'] };
export function koFix(text) {
  return String(text ?? '').replace(/([가-힣A-Za-z0-9])([」』'"’”]?)(이\(가\)|은\(는\)|을\(를\)|과\(와\)|아\(야\)|이\(나\)|\(이\)나|\(이\)랑|\(으\)로)/g, (m, ch, q, pat) => {
    const c = ch.charCodeAt(0);
    if (c < 0xac00 || c > 0xd7a3) return m; // 한글이 아니면 그대로 둔다
    const jong = (c - 0xac00) % 28;
    const [withB, without] = PAIRS[pat];
    if (pat === '(으)로') return ch + q + (jong === 0 || jong === 8 ? without : withB);
    return ch + q + (jong ? withB : without);
  });
}

// 1 G = 1만 원 (헌터 통화). 큰 금액을 한국식으로 줄여 쓴다: 523000000 → "5억 2,300만"
export function fmtG(n) {
  n = Math.round(Number(n) || 0);
  const neg = n < 0; n = Math.abs(n);
  const c = (x) => x.toLocaleString('ko-KR');
  const jo = Math.floor(n / 1e12), eok = Math.floor((n % 1e12) / 1e8), man = Math.floor((n % 1e8) / 1e4), rest = n % 1e4;
  const parts = [];
  if (jo) parts.push(`${c(jo)}조`);
  if (eok) parts.push(`${c(eok)}억`);
  if (man) parts.push(`${c(man)}만`);
  if (rest || !parts.length) parts.push(c(rest));
  return (neg ? '-' : '') + parts.join(' ');
}
