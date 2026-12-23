/** Đề dài viết thành một khối thì khó đối chiếu. Tách ra: câu đầu là việc phải làm, mỗi câu sau là một luật đánh số. */
export function tachCau(s: string): string[] {
  const ra: string[] = []; let tick = false, sao = false, ngoac = 0, tu = 0;
  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (c === '`') tick = !tick;
    if (tick) continue;
    if (c === '*' && s[i + 1] === '*') { sao = !sao; i++; continue; }
    if (c === '(' || c === '[') ngoac++; if (c === ')' || c === ']') ngoac--;
    // Chỉ cắt ở dấu chấm hết câu: sau nó là dấu cách rồi tới chữ hoa, số thứ tự, chữ code hoặc chữ đậm
    if ((c === '.' || c === '?') && !sao && ngoac <= 0 && /^ (?=[\p{Lu}`*(\d⟦])/u.test(s.slice(i + 1, i + 3))) { ra.push(s.slice(tu, i + 1).trim()); tu = i + 1; }
  }
  if (s.slice(tu).trim()) ra.push(s.slice(tu).trim());
  return ra;
}
const chu = (s: string) => s.split(/\s+/).length;
/** `dau`: các đoạn mở đầu. `luat`: các luật đánh số, rỗng khi đề ngắn */
export function chiaDe(statement: string[]): { dau: string[]; luat: string[] } {
  if (chu(statement.join(' ')) <= 70) return { dau: statement, luat: [] };
  const cau = statement.flatMap(tachCau); let n = 1;
  // Câu đầu chỉ giới thiệu vài chữ thì lấy thêm câu kế để người đọc biết phải làm gì
  while (n < cau.length - 2 && chu(cau.slice(0, n).join(' ')) < 14) n++;
  return cau.length - n < 2 ? { dau: statement, luat: [] } : { dau: [cau.slice(0, n).join(' ')], luat: cau.slice(n) };
}
/** Một luật kê nhiều trường hợp cách nhau bằng dấu chấm phẩy thì tách thành danh sách con cho dễ dò */
export function tachY(s: string): { dau: string; y: string[] } {
  const m = chu(s) > 30 ? s.match(/^((?:`[^`]*`|[^:`])*):\s+(.+)$/s) : null; if (!m) return { dau: s, y: [] };
  const y: string[] = []; let tick = false, sao = false, ngoac = 0, tu = 0; const x = m[2];
  for (let i = 0; i < x.length; i++) {
    const c = x[i]; if (c === '`') tick = !tick; if (tick) continue;
    if (c === '*' && x[i + 1] === '*') { sao = !sao; i++; continue; }
    if (c === '(' || c === '[') ngoac++; if (c === ')' || c === ']') ngoac--;
    if (c === ';' && !sao && ngoac <= 0) { y.push(x.slice(tu, i).trim()); tu = i + 1; }
  }
  y.push(x.slice(tu).trim()); return y.length > 2 ? { dau: `${m[1]}:`, y: y.map((t) => t.replace(/^\(\d\) /, '')) } : { dau: s, y: [] };
}
