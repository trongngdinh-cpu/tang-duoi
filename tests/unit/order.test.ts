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
