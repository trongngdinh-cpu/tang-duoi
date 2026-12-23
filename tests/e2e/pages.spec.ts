import AxeBuilder from '@axe-core/playwright';
import { expect, test, type Page } from '@playwright/test';

import { LESSONS, OTHERS, history, steps } from './lib';

/** Test không phụ thuộc vào mạng thật */
const noNews = (page: Page) => page.route('https://raw.githubusercontent.com/**', (r) => r.fulfill({ headers: { 'access-control-allow-origin': '*' }, json: { updated: '2026-12-23', days: [{ date: '2026-12-23', items: [{ title: 'Một paper về agent', url: 'https://arxiv.org/abs/1', time: 1, source: 'arXiv', kind: 'paper', phase: 9, what: 'Một câu tóm tắt.', vi: true }] }] } }));
/** Đợi chuyển động ngắn xong rồi mới đo, đang mờ dần thì độ tương phản nào cũng thấp */
const settle = (page: Page) => page.evaluate(() => Promise.all(document.getAnimations().filter((a) => a.effect?.getComputedTiming().iterations !== Infinity).map((a) => a.finished.catch(() => null))));
/** Trang nào cũng dùng chung khuôn, nên phần tương phản chỉ cần soát hai bài trọn vẹn và bước 4 của mọi bài */
const some = [...OTHERS, ...steps('python-chay-code'), ...steps('dict-set'), ...LESSONS.map((l) => `bai/${l}/4/`)];

/** Mọi trang ở 360px. Hai cỡ còn lại chỉ cần các bước có minh họa, ô code và bảng */
const groups = [{ name: 'trang chung', pages: OTHERS }, ...Array.from({ length: Math.ceil(LESSONS.length / 12) }, (_, i) => ({ name: `bài ${i * 12 + 1} tới ${Math.min(LESSONS.length, i * 12 + 12)}`, pages: LESSONS.slice(i * 12, i * 12 + 12).flatMap(steps) }))];
for (const { name, pages } of groups) test(`không tràn ngang, không lỗi: ${name}`, async ({ page }) => {
  test.setTimeout(400_000);
  const errors: string[] = [];
  page.on('pageerror', (e) => errors.push(e.message)); page.on('console', (m) => m.type() === 'error' && errors.push(m.text())); page.on('response', (r) => r.status() >= 400 && errors.push(`${r.status()} ${r.url()}`));
  await noNews(page); await page.addInitScript((p) => localStorage.setItem('tang-duoi:progress', p), history());
  for (const width of [360, 768, 1440]) {
    await page.setViewportSize({ width, height: 800 });
    for (const p of pages) if (width === 360 || !/\/(1|2|3|6|7|9|10)\/$/.test(p)) {
      await page.goto(p); await page.waitForTimeout(p.endsWith('/4/') ? 250 : 50);
      expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth), `${p} ở ${width}px`).toBeLessThanOrEqual(0);
    }
  }
  expect(errors).toEqual([]);
});

for (const colorScheme of ['light', 'dark'] as const) test(`tương phản và nhãn cho trình đọc màn hình, nền ${colorScheme}`, async ({ browser, baseURL }) => {
  test.setTimeout(400_000);
  const page = await (await browser.newContext({ colorScheme, baseURL })).newPage();
  await noNews(page); await page.addInitScript((p) => localStorage.setItem('tang-duoi:progress', p), history());
  const found: string[] = [];
  for (const p of some) {
    await page.goto(p); await page.waitForLoadState('networkidle'); await settle(page);
    const { violations } = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
    found.push(...violations.map((v) => `${p} ${v.id}: ${v.nodes.slice(0, 3).map((n) => n.target.join(' ')).join(' | ')}`));
  }
  expect(found).toEqual([]);
});

test('tương phản khi đang chạy minh họa và khi có kết quả', async ({ page }) => {
  test.setTimeout(400_000);
  const found: string[] = [];
  const scan = async (name: string) => {
    await settle(page);
    const { violations } = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
    found.push(...violations.map((v) => `${name} ${v.id}: ${v.nodes.slice(0, 3).map((n) => n.target.join(' ')).join(' | ')}`));
  };
  await page.goto(''); await page.waitForFunction(() => !document.querySelector('astro-island[ssr][client=load]')); await page.evaluate(() => { const k = document.querySelector('.khoi')!; scrollTo({ top: k.getBoundingClientRect().top + scrollY + innerHeight * .62, behavior: 'instant' }); });
  await expect(page.locator('.mat-cat')).toHaveAttribute('data-tach', 'true'); await page.waitForTimeout(700); await scan('trang chủ, khối đã tách'); await page.locator('.lenh').getByRole('button', { name: 'Gửi' }).click(); await page.waitForTimeout(1500); await scan('trang chủ, câu hỏi đang đi xuống');
  for (const lab of ['binary-search', 'may-ao-python', 'event-loop', 'bo-nho']) {
    await page.goto(`thi-nghiem/${lab}/`); await page.waitForFunction(() => !document.querySelector('astro-island[ssr][client=load]')); await page.getByLabel('Đoán trước khi chạy').uncheck();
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
  test.setTimeout(400_000);
  for (const p of [...OTHERS, ...LESSONS.flatMap((l) => [`bai/${l}/1/`, `bai/${l}/10/`])]) { await page.goto(p, { waitUntil: 'domcontentloaded' }); for (const h of await page.locator('a[href]').evaluateAll((a) => a.map((x) => (x as HTMLAnchorElement).href))) if (h.startsWith('http://localhost')) seen.add(h.split('#')[0]); }
  expect(seen.size).toBeGreaterThan(250);
  for (const h of seen) expect((await request.get(h)).status(), h).toBe(200);
});
