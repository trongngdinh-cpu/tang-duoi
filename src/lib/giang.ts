/** Lời giảng viết ngay cuối dòng code, sau dấu "#:". Tách ra để ô code sạch còn lời giảng hiện riêng.
 *  Dòng không có "#:" đi cùng dòng được giảng ở phía trên nó. Riêng dòng mở một khối mới (def, class, vòng lặp
 *  lùi ra ngoài) thì đi cùng dòng được giảng kế tiếp. `moc` là vị trí của dòng được giảng trong nhóm. */
export interface Giang { tu: number; dong: string[]; moc: number; loi: string }
const lui = (d: string) => d.length - d.trimStart().length;
const moKhoi = (d: string, moc: string) => (/^\s*(async def|def|class|@\w)/.test(d) && lui(d) <= lui(moc)) || (/^\s*(async for|async with|for|while|with|if|try)\b/.test(d) && lui(d) < lui(moc));
export function tachGiang(text: string): { code: string; giang: Giang[] } {
  const code: string[] = [], giang: Giang[] = [], cho: string[] = [];
  text.split('\n').forEach((l, i) => {
    const m = l.match(/^(.*?)\s*#: (.+)$/), dong = m ? m[1] : l, cuoi = giang.at(-1);
    code.push(dong);
    if (m) giang.push({ tu: i + 1 - cho.length, moc: cho.length, dong: [...cho.splice(0), dong], loi: m[2].trim() });
    else if (!cuoi || cho.length || moKhoi(dong, cuoi.dong[cuoi.moc])) cho.push(dong);
    else cuoi.dong.push(dong);
  });
  giang.at(-1)?.dong.push(...cho);
  for (const g of giang) { while (g.moc && !g.dong[0].trim()) { g.dong.shift(); g.tu++; g.moc--; } while (g.dong.length > g.moc + 1 && !g.dong.at(-1)!.trim()) g.dong.pop(); }
  return { code: code.join('\n'), giang };
}
