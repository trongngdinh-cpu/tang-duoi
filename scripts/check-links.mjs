// Kiểm tra mọi link và video trong bài học, sách, project. Chạy mỗi tháng trên GitHub Actions, hoặc: npm run check:links
// In ra bảng Markdown các chỗ hỏng. Có biến LINK_REPORT thì ghi thêm ra file đó.
import { readFile, readdir, writeFile } from 'node:fs/promises';
import { parse } from 'yaml';
import { book, source, video } from '../src/lib/front.ts';
const root = new URL('../src/content/', import.meta.url), found = new Map(), videos = new Map();
const add = (u, where) => found.set(u, [...(found.get(u) ?? []), where]);
for (const dir of ['bai/', 'du-an/', 'sach/']) for (const f of await readdir(new URL(dir, root)).catch(() => [])) {
  const text = await readFile(new URL(dir + f, root), 'utf8'), at = dir + f, head = f.endsWith('.md') ? parse(text.split('\n---\n')[0].slice(4)) : parse(text);
  for (const [k, f] of [['videos', video], ['books', book], ['sources', source]]) if (head[k]) head[k] = head[k].map(f);
  const walk = (x) => { if (typeof x === 'string') { if (/^https?:\/\//.test(x)) add(x, at); } else if (Array.isArray(x)) x.forEach(walk); else if (x && typeof x === 'object') Object.values(x).forEach(walk); };
  walk(head);
  for (const v of head.videos ?? []) videos.set(v.id, { ...v, channel: v.channel ?? 'Corey Schafer', at });
}
const get = async (u) => {
  for (let i = 0; ; i++) {
    try { const r = await fetch(u, { redirect: 'follow', signal: AbortSignal.timeout(20_000), headers: { 'user-agent': 'Mozilla/5.0 (compatible; tang-duoi-link-check)' } }); if (r.status !== 429 && r.status < 500 || i === 2) return r; } catch (e) { if (i === 2) return { status: String(e.cause?.code ?? e.name) }; }
    await new Promise((r) => setTimeout(r, 3000 * (i + 1)));
  }
};
const bad = [], unsure = [];
const pool = async (items, n, fn) => { const q = [...items]; await Promise.all(Array.from({ length: n }, async () => { while (q.length) await fn(q.shift()); })); };
await pool(found, 8, async ([u, where]) => { const r = await get(u); if (r.status === 200) return; ([202, 403, 429, 'TimeoutError', 'UND_ERR_CONNECT_TIMEOUT'].includes(r.status) ? unsure : bad).push([u, r.status, where.join(', ')]); });
const plain = (s) => s.toLowerCase().replace(/&amp;/g, '&').replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
await pool(videos, 6, async ([id, v]) => {
  const r = await get(`https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=${id}`);
  if (r.status !== 200) return void bad.push([`youtube ${id}`, r.status, v.at]);
  const j = await r.json();
  if (plain(j.title) !== plain(v.title) || plain(j.author_name) !== plain(v.channel)) bad.push([`youtube ${id}`, `ghi "${v.title}" của ${v.channel}, thật ra là "${j.title}" của ${j.author_name}`, v.at]);
});
const table = (rows) => rows.sort((a, b) => a[2].localeCompare(b[2])).map((r) => `| ${r[2]} | ${r[0]} | ${r[1]} |`).join('\n');
const out = `Đã kiểm tra ${found.size} link và ${videos.size} video.\n` + (bad.length ? `\n## Cần sửa\n\n| Ở đâu | Link | Vấn đề |\n|---|---|---|\n${table(bad)}\n` : '\nKhông có link nào hỏng.\n') + (unsure.length ? `\n## Trang chặn máy, cần mở bằng tay\n\n| Ở đâu | Link | Mã |\n|---|---|---|\n${table(unsure)}\n` : '');
console.log(out);
if (process.env.LINK_REPORT) await writeFile(process.env.LINK_REPORT, out);
if (bad.length) process.exitCode = 1;
