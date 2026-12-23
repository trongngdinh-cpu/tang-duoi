import { readFileSync } from 'node:fs';
import { expect, it } from 'vitest';
import { chay, maHoa, nap, phanPhoi, rut } from '../../src/lib/algos/gpt';

const m = nap(JSON.parse(readFileSync('public/mo-hinh/kieu.json', 'utf8'))), mau = JSON.parse(readFileSync('tests/unit/kieu-mau.json', 'utf8')) as { cau: string; logits: number[] };
it('mini GPT bằng TypeScript ra đúng logits của PyTorch', () => {
  const { logits, chuY } = chay(m, maHoa(m, mau.cau));
  mau.logits.forEach((v, i) => expect(Math.abs(v - logits[i])).toBeLessThan(0.002));
  expect(chuY.length).toBe(m.lop); expect(chuY[0].length).toBe(m.dau);
  const t = mau.cau.length; for (let i = 0; i < t; i++) expect(chuY[1][2].slice(i * t, i * t + t).reduce((a, b) => a + b, 0)).toBeCloseTo(1, 4);
});
it('phân phối cộng lại bằng 1, top-k đúng số lượng, rút được cả hai đầu', () => {
  const p = phanPhoi([1, 3, 2, 0], 0.5, 2);
  expect(p.map(([i]) => i)).toEqual([1, 2]); expect(p[0][1] + p[1][1]).toBeCloseTo(1); expect(rut(p, 0)).toBe(1); expect(rut(p, 0.9999)).toBe(2);
});
