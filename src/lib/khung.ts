/** Khung sườn: giữ các dòng mở hàm và class, thay phần còn lại bằng lời giảng của lời giải mẫu, đúng thứ tự và đúng thụt lề.
 *  Là bậc nằm giữa gợi ý cuối và lời giải: biết phải làm gì, còn viết thế nào thì tự lo */
const GIU = /^\s*(?:async def|def|class|@\w|import|from)\b/;
export function khungSuon(loi: string): string {
  const ra: string[] = [];
  for (const l of loi.trimEnd().split('\n')) {
    const m = l.match(/^(.*?)\s*#: (.+)$/), dong = m ? m[1] : l, lui = ' '.repeat(dong.length - dong.trimStart().length);
    if (GIU.test(dong)) { ra.push(dong); if (m) ra.push(`${/^\s*(?:import|from|@)/.test(dong) ? lui : `${lui}    `}# ${sach(m[2])}`); }
    else if (m) ra.push(`${lui}# ${sach(m[2])}`);
    else if (!dong.trim() && ra.at(-1)?.trim()) ra.push('');
  }
  // Hàm nào chỉ còn ghi chú thì cần một dòng để Python đọc được. Đi từ dưới lên để vị trí phía trên không bị xê dịch
  const out = [...ra], muc = (l: string) => l.length - l.trimStart().length;
  for (let i = ra.length - 1; i >= 0; i--) {
    if (!/^\s*(?:async def|def|class)\b.*:$/.test(out[i])) continue;
    let cuoi = i, co = false;
    for (let j = i + 1; j < out.length; j++) { if (!out[j].trim()) continue; if (muc(out[j]) <= muc(out[i])) break; cuoi = j; if (!out[j].trim().startsWith('#')) co = true; }
    if (!co) out.splice(cuoi + 1, 0, `${' '.repeat(muc(out[i]) + 4)}...`);
  }
  return `${out.join('\n').trimEnd()}\n`;
}
const sach = (t: string) => t.replace(/\*\*|`/g, '');
