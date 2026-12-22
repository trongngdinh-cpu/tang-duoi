import AxeBuilder from '@axe-core/playwright';
import { expect, test, type Page } from '@playwright/test';

import { LESSONS, OTHERS, history, steps } from './lib';

/** Test không phụ thuộc vào mạng thật */
const noNews = (page: Page) => page.route('https://raw.githubusercontent.com/**', (r) => r.fulfill({ headers: { 'access-control-allow-origin': '*' }, json: { updated: '2026-12-23', days: [{ date: '2026-12-23', items: [{ title: 'Một paper về agent', url: 'https://arxiv.org/abs/1', time: 1, source: 'arXiv', kind: 'paper', phase: 9, what: 'Một câu tóm tắt.', vi: true }] }] } }));
const all = [...OTHERS, ...LESSONS.flatMap(steps)];
/** Trang nào cũng dùng chung khuôn, nên phần tương phản chỉ cần soát hai bài trọn vẹn và bước 4 của mọi bài */
const some = [...OTHERS, ...steps('python-chay-code'), ...steps('dict-set'), ...LESSONS.map((l) => `bai/${l}/4/`)];

for (const width of [360, 768, 1440]) test(`không tràn ngang, không lỗi ở ${width}px`, async ({ page }) => {
  test.setTimeout(400_000);
  const errors: string[] = [];
  page.on('pageerror', (e) => errors.push(e.message)); page.on('console', (m) => m.type() === 'error' && errors.push(m.text())); page.on('response', (r) => r.status() >= 400 && errors.push(`${r.status()} ${r.url()}`));
  await page.setViewportSize({ width, height: 800 });
  await noNews(page); await page.addInitScript((p) => localStorage.setItem('tang-duoi:progress', p), history());
  for (const p of all) {
    await page.goto(p); await page.waitForTimeout(p.endsWith('/4/') ? 250 : 80);
    expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth), p).toBeLessThanOrEqual(0);
  }
  expect(errors).toEqual([]);
});

for (const colorScheme of ['light', 'dark'] as const) test(`tương phản và nhãn cho trình đọc màn hình, nền ${colorScheme}`, async ({ browser, baseURL }) => {
  test.setTimeout(400_000);
  const page = await (await browser.newContext({ colorScheme, baseURL })).newPage();
  await noNews(page); await page.addInitScript((p) => localStorage.setItem('tang-duoi:progress', p), history());
  const found: string[] = [];
  for (const p of some) {
    await page.goto(p); await page.waitForLoadState('networkidle');
    const { violations } = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
    found.push(...violations.map((v) => `${p} ${v.id}: ${v.nodes.slice(0, 3).map((n) => n.target.join(' ')).join(' | ')}`));
  }
  expect(found).toEqual([]);
});

test('tương phản khi đang chạy minh họa và khi có kết quả', async ({ page }) => {
  test.setTimeout(120_000);
  const found: string[] = [];
  const scan = async (name: string) => {
    const { violations } = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
    found.push(...violations.map((v) => `${name} ${v.id}: ${v.nodes.slice(0, 3).map((n) => n.target.join(' ')).join(' | ')}`));
  };
  for (const lab of ['binary-search', 'may-ao-python', 'event-loop', 'bo-nho']) {
    await page.goto(`thi-nghiem/${lab}/`); await page.getByLabel('Đoán trước khi chạy').uncheck();
    const last = Number(await page.getByLabel('Bước đang xem').getAttribute('max'));
    for (let i = 1; i <= last; i++) { await page.getByRole('button', { name: 'Tiến', exact: true }).click(); if (lab !== 'may-ao-python' || i % 3 === 0 || i > 14) { await page.waitForTimeout(220); await scan(`${lab} bước ${i + 1}`); } }
  }
  await page.goto('bai/binary-search/1/');
  for (const l of await page.locator('.choice').all()) await l.locator('input').first().check();
  await scan('câu trả lời');
  await page.goto('bai/python-chay-code/5/'); await page.locator('.cm-content').click(); await page.keyboard.type('print(x)');
  await page.getByRole('button', { name: 'Nộp bài' }).click(); await expect(page.locator('.tests .no').first()).toBeVisible({ timeout: 40_000 }); await scan('nộp sai');
  expect(found).toEqual([]);
});

test('mọi link nội bộ đều mở được', async ({ page, request }) => {
  const seen = new Set<string>();
  test.setTimeout(200_000);
  for (const p of all) { await page.goto(p, { waitUntil: 'domcontentloaded' }); for (const h of await page.locator('a[href]').evaluateAll((a) => a.map((x) => (x as HTMLAnchorElement).href))) if (h.startsWith('http://localhost')) seen.add(h.split('#')[0]); }
  expect(seen.size).toBeGreaterThan(250);
  for (const h of seen) expect((await request.get(h)).status(), h).toBe(200);
});
