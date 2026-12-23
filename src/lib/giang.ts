/** Lời giảng viết ngay cuối dòng code, sau dấu "#:". Tách ra để ô code sạch còn lời giảng hiện riêng.
 *  Dòng không có "#:" thì đi cùng dòng được giảng ở phía trên nó. */
export interface Giang { tu: number; dong: string[]; loi: string }
export function tachGiang(text: string): { code: string; giang: Giang[] } {
  const code: string[] = [], giang: Giang[] = [], cho: string[] = [];
  text.split('\n').forEach((l, i) => {
    const m = l.match(/^(.*?)\s*#: (.+)$/), dong = m ? m[1] : l;
    code.push(dong);
    if (m) giang.push({ tu: i + 1 - cho.length, dong: [...cho.splice(0), dong], loi: m[2].trim() });
    else if (giang.length) giang.at(-1)!.dong.push(dong);
    else cho.push(dong);
  });
  for (const g of giang) { while (g.dong.length > 1 && !g.dong[0].trim()) { g.dong.shift(); g.tu++; } while (g.dong.length > 1 && !g.dong.at(-1)!.trim()) g.dong.pop(); }
  return { code: code.join('\n'), giang };
}
