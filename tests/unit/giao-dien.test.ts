import { readFileSync } from 'node:fs';
import { expect, test } from 'vitest';

/** Luật giao diện rút từ ba skill: Emil Kowalski (chuyển động), Impeccable (dấu hiệu làm bằng máy), Taste. Giữ ở đây để lần sửa sau không quay lại lối cũ */
const css = ['global', 'trang-chu'].map((f) => readFileSync(`src/styles/${f}.css`, 'utf8')).join('\n').replace(/\/\*[\s\S]*?\*\//g, '');
const luat = [...css.matchAll(/([^{}]+)\{([^{}]*)\}/g)].map((m) => ({ ten: m[1].trim(), than: m[2] }));
const giay = (x: string) => [...x.matchAll(/(?<![\w.-])(\d*\.?\d+)(ms|s)\b/g)].map((m) => Number(m[1]) * (m[2] === 'ms' ? .001 : 1));

test('không có vạch màu chạy dọc một bên khối', () => {
  // Con trỏ trong ô code và các mũi tên tam giác vẽ bằng viền là chuyện khác
  const vach = luat.filter((l) => /border-(left|right|inline-start|inline-end):\s*[2-9]px solid/.test(l.than) && !/cm-cursor|::before/.test(l.ten));
  expect(vach.map((l) => l.ten)).toEqual([]);
});

test('chuyển động ngắn, không lặp vô tận, không áp cho mọi thuộc tính', () => {
  expect(css).not.toMatch(/transition:\s*all|\binfinite\b/);
  for (const l of luat) for (const m of l.than.matchAll(/transition:([^;]*)/g)) for (const phan of m[1].split(/,(?![^(]*\))/)) expect(giay(phan)[0] ?? 0, `${l.ten}: ${phan}`).toBeLessThanOrEqual(.3);
  // Thứ bật tắt theo thao tác thì không được đổi kích thước hay vị trí bằng thuộc tính bắt trình duyệt xếp lại trang
  expect(css).not.toMatch(/transition:[^;]*\b(width|height|left|top|margin|padding)\b/);
});

test('máy bật giảm chuyển động thì bỏ phần di chuyển, không tắt sạch cả đổi màu', () => {
  expect(css).toMatch(/prefers-reduced-motion: reduce/); expect(css).not.toMatch(/\*[^{}]*\{[^{}]*transition:\s*none !important/);
});
