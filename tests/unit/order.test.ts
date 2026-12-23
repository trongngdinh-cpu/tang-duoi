import { readFileSync, readdirSync } from 'node:fs';
import { expect, it } from 'vitest';
import { parse } from 'yaml';

/** Trang web cũng kiểm tra điều này lúc dựng. Kiểm tra ở đây để biết sớm hơn. */
it('bài cần trước phải tồn tại và đứng trước, số thứ tự không trùng', () => {
  const dir = 'src/content/bai/', all = readdirSync(dir).filter((f) => f.endsWith('.md')).map((f) => ({ id: f.slice(0, -3), ...parse(readFileSync(dir + f, 'utf8').split(/^---$/m)[1]) }));
  const at = new Map(all.map((l) => [l.id, l.phase * 1000 + l.order])), bad: string[] = [];
  for (const l of all) for (const n of l.needs ?? []) if (!((at.get(n) ?? Infinity) < at.get(l.id)!)) bad.push(`${l.id} cần ${n}`);
  expect(bad).toEqual([]);
  expect(new Set(at.values()).size).toBe(all.length);
});

it('chương sách đọc kèm: đúng mã sách, đúng mã bài, không gợi ý trùng', async () => {
  const { CHUONG } = await import('../../src/data/chuong-sach');
  const bai = new Set(readdirSync('src/content/bai').map((f) => f.slice(0, -3))), sach = new Set(readdirSync('src/content/sach').map((f) => f.slice(0, -5)));
  for (const c of CHUONG) { expect(sach, c.sach).toContain(c.sach); for (const b of c.bai) expect(bai, `${c.sach}: ${b}`).toContain(b); }
  for (const b of bai) { const co = CHUONG.filter((c) => c.bai.includes(b)); expect(co.length, b).toBeLessThan(3); expect(new Set(co.map((c) => c.sach)).size, b).toBe(co.length); }
});
