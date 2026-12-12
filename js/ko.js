// 한국어 조사 고르기
// 받침에 맞게 조사를 고른다: 하루이(가) → 하루가, 시안은(는) → 시안은
const PAIRS = { '이(가)': ['이', '가'], '은(는)': ['은', '는'], '을(를)': ['을', '를'], '과(와)': ['과', '와'], '아(야)': ['아', '야'], '이(나)': ['이나', '나'], '(이)나': ['이나', '나'], '(이)랑': ['이랑', '랑'], '(으)로': ['으로', '로'] };
export function koFix(text) {
  return String(text ?? '').replace(/([가-힣A-Za-z0-9])([」』'"]?)(이\(가\)|은\(는\)|을\(를\)|과\(와\)|아\(야\)|이\(나\)|\(이\)나|\(이\)랑|\(으\)로)/g, (m, ch, q, pat) => {
    const c = ch.charCodeAt(0);
    if (c < 0xac00 || c > 0xd7a3) return m; // 한글이 아니면 그대로 둔다
    const jong = (c - 0xac00) % 28;
    const [withB, without] = PAIRS[pat];
    if (pat === '(으)로') return ch + q + (jong === 0 || jong === 8 ? without : withB);
    return ch + q + (jong ? withB : without);
  });
}
