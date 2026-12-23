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

it('trắc nghiệm: không đoán được đáp án bằng cách chọn câu dài nhất', async () => {
  const { choicesOf, parseSteps } = await import('../../src/lib/lessonFile'), dai = (t: string) => t.replace(/[`$*]/g, '').length;
  let tong = 0, nhat = 0; const lech: string[] = [];
  for (const f of readdirSync('src/content/bai')) for (const c of choicesOf(parseSteps(readFileSync(`src/content/bai/${f}`, 'utf8').replace(/^---\n[\s\S]*?\n---\n/, '')))) {
    const dung = dai(c.options.find((o) => o.ok)!.t), sai = Math.max(...c.options.filter((o) => !o.ok).map((o) => dai(o.t)));
    if (Math.max(dung, sai) < 20) continue;
    tong++; if (dung > sai) nhat++; if (dung > 40 && dung > sai * 2) lech.push(`${f} ${c.id}`);
  }
  // Ba phương án mà chọn bừa thì trúng 33%. Cao quá là lộ, thấp quá thì "câu dài nhất luôn sai" cũng là lộ
  expect(nhat / tong).toBeGreaterThan(.22); expect(nhat / tong).toBeLessThan(.4); expect(lech.length, lech.join(', ')).toBeLessThan(12);
});

it('từ điển: bài dạy có thật, không trùng, không nhận nhầm từ', async () => {
  const { TU_DIEN } = await import('../../src/data/tu-dien'), { chuaDay, danhDau } = await import('../../src/lib/tuDien');
  const bai = new Set(readdirSync('src/content/bai').map((f) => f.slice(0, -3)));
  for (const t of TU_DIEN) { expect(bai, t.ten).toContain(t.bai); expect(t.nghia.length, t.ten).toBeLessThan(260); }
  expect(new Set(TU_DIEN.map((t) => t.ma)).size).toBe(TU_DIEN.length);
  const thu = new Map([['vong-lap', 1], ...TU_DIEN.map((t, i) => [t.bai, t.bai === 'bien' ? 0 : i + 2] as [string, number])]), d = danhDau(chuaDay('vong-lap', thu));
  expect(d('Sau mỗi epoch, `epoch` đo loss. Epoch sau, context manager đóng file.')).toBe('Sau mỗi ⟦epoch|epoch⟧, `epoch` đo ⟦loss|loss⟧. Epoch sau, ⟦context manager|context-manager⟧ đóng file.');
  expect(d('Một object và gloss.')).toBe('Một object và gloss.');
});

it('đề dài được tách thành việc phải làm và các luật đánh số, không mất chữ nào', async () => {
  const { TASKS } = await import('../../src/lib/tasks'), { chiaDe, tachY } = await import('../../src/lib/de'), gon = (s: string) => s.replace(/[\s;]|\(\d\)/g, '');
  for (const t of Object.values(TASKS)) {
    const { dau, luat } = chiaDe(t.statement); expect(gon([...dau, ...luat].join('')), t.id).toBe(gon(t.statement.join('')));
    for (const l of luat) { const { dau: d, y } = tachY(l); expect(gon(d + y.join('')), t.id).toBe(gon(l)); expect((l.match(/`/g) ?? []).length % 2, `${t.id}: ${l}`).toBe(0); }
  }
  expect(chiaDe(['Trả về tổng.']).luat).toEqual([]);
});

it('lời dẫn bước Bài tập nói "bài giữa" thì phải thật sự có một bài ở giữa', () => {
  const sai = readdirSync('src/content/bai').filter((f) => { const b = readFileSync(`src/content/bai/${f}`, 'utf8').split('\n# 8.')[1]?.split('\n# 9.')[0] ?? '';
    return /[Bb]ài giữa/.test(b.split(':::baitap')[0]) && b.match(/:::baitap ([^\n]*)/)![1].trim().split(/\s+/).length % 2 === 0; });
  expect(sai).toEqual([]);
});
