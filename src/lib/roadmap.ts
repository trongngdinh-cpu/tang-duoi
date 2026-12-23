/** Xếp các bài của một phase thành sơ đồ: bài cần trước nằm trên, mũi tên chỉ xuống bài cần nó */
export interface MapNode { id: string; row: number; x: number }
export interface MapEdge { from: string; to: string }
export interface MapLayout { nodes: MapNode[]; edges: MapEdge[]; rows: number }
const PER_ROW = 3;

export function layout(items: { id: string; needs: string[] }[]): MapLayout {
  const here = new Set(items.map((i) => i.id)), row = new Map<string, number>(), ancestors = new Map<string, Set<string>>(), size: number[] = [];
  const edges: MapEdge[] = [];
  for (const it of items) {
    const needs = it.needs.filter((n) => here.has(n));
    for (const n of needs) if (!row.has(n)) throw new Error(`${it.id} cần ${n}, nhưng ${n} lại đứng sau`);
    const far = new Set(needs.flatMap((n) => [...ancestors.get(n)!]));
    ancestors.set(it.id, new Set([...needs, ...far]));
    // Bỏ mũi tên thừa: đã đi qua bài khác thì không vẽ đường tắt
    for (const n of needs) if (!far.has(n)) edges.push({ from: n, to: it.id });
    let r = Math.max(-1, ...needs.map((n) => row.get(n)!)) + 1;
    while ((size[r] ?? 0) >= PER_ROW) r++;
    row.set(it.id, r); for (let k = 0; k <= r; k++) size[k] ??= 0; size[r]++;
  }
  const x = new Map<string, number>(), rows = size.length;
  for (let r = 0; r < rows; r++) {
    const mine = items.filter((i) => row.get(i.id) === r);
    const pull = new Map(mine.map((m) => { const p = edges.filter((e) => e.to === m.id).map((e) => x.get(e.from)!); return [m.id, p.length ? p.reduce((a, b) => a + b, 0) / p.length : 50]; }));
    mine.sort((a, b) => pull.get(a.id)! - pull.get(b.id)!);
    mine.forEach((m, k) => x.set(m.id, ((k + 0.5) / mine.length) * 100));
  }
  return { nodes: items.map((i) => ({ id: i.id, row: row.get(i.id)!, x: x.get(i.id)! })), edges, rows };
}
/** Bài đang soi, mọi bài phải học trước nó, và những bài nó mở ra ngay sau đó */
export function related(edges: MapEdge[], id: string): Set<string> {
  const out = new Set([id]), wait = [id];
  while (wait.length) { const k = wait.pop()!; for (const e of edges) if (e.to === k && !out.has(e.from)) { out.add(e.from); wait.push(e.from); } }
  for (const e of edges) if (e.from === id) out.add(e.to);
  return out;
}
