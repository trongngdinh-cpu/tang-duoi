/** File project: markdown thường, thêm hai thứ. "- [ ] việc" thành ô đánh dấu, ":::file <đường dẫn>" nhúng một file có sẵn trong projects/ */
export type ProjectBlock = { type: 'md'; text: string } | { type: 'checks'; items: string[] } | { type: 'file'; path: string };
export function parseProject(text: string): ProjectBlock[] {
  const out: ProjectBlock[] = []; let md: string[] = [], fence = false;
  const flush = () => { const t = md.join('\n').trim(); if (t) out.push({ type: 'md', text: t }); md = []; };
  for (const l of text.replace(/\r/g, '').split('\n')) {
    if (l.startsWith('```')) fence = !fence;
    const c = !fence && l.match(/^- \[ \] (.+)$/), f = !fence && l.match(/^:::file (\S+)$/);
    if (c) { flush(); const last = out.at(-1); if (last?.type === 'checks') last.items.push(c[1]); else out.push({ type: 'checks', items: [c[1]] }); }
    else if (f) { flush(); out.push({ type: 'file', path: f[1] }); }
    else md.push(l);
  }
  flush();
  return out;
}
export const checksOf = (b: ProjectBlock[]) => b.flatMap((x) => (x.type === 'checks' ? x.items : []));
/** Tên cố định cho mỗi việc, để sửa thứ tự không làm mất dấu đã đánh */
export const checkId = (s: string) => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.codePointAt(0)!, 16777619); return (h >>> 0).toString(36); };
