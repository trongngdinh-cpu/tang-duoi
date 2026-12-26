import { readFileSync } from 'node:fs';
import { expect, test as base, type Page } from '@playwright/test';
import { history } from './lib';
import { choicesOf, parseSteps } from '../../src/lib/lessonFile';

/** Đợi trang chạy được rồi mới bấm. Máy chậm có thể bấm trước khi JavaScript tải xong */
const ready = (page: Page) => page.waitForFunction(() => !document.querySelector('astro-island[ssr][client=load]'));
const patient = (page: Page) => { const go = page.goto.bind(page); page.goto = async (...a) => { const r = await go(...a); await ready(page); return r; }; return page; };
const test = base.extend({ page: async ({ page }, use) => { await use(patient(page)); } });

const file = (id: string) => readFileSync(new URL(`../../src/solutions/${id}.py`, import.meta.url), 'utf8');
/** Dán code vào ô soạn thảo như người dùng */
async function write(page: Page, code: string) {
  const box = page.locator('.code-box .cm-content').first();
  await box.click(); await page.keyboard.press('ControlOrMeta+a'); await page.keyboard.press('Delete');
  await box.evaluate((el, text) => { const d = new DataTransfer(); d.setData('text/plain', text); el.dispatchEvent(new ClipboardEvent('paste', { clipboardData: d, bubbles: true, cancelable: true })); }, code);
}
const submit = (page: Page) => page.getByRole('button', { name: 'Nộp bài' }).click();
const THINK = 'Mình giữ một vùng còn phải tìm, mỗi vòng so ô giữa rồi bỏ đi một nửa.';

test('minh họa: tiến, đoán sai, đoán đúng, lùi về đúng trạng thái cũ', async ({ page }) => {
  await page.goto('bai/binary-search/4/');
  const pos = page.getByTestId('pos'), stage = page.locator('.stage'), next = page.getByRole('button', { name: 'Tiến', exact: true });
  await next.click();
  await expect(pos).toHaveText('2/9'); await expect(next).toBeDisabled();
  await page.getByRole('button', { name: 'Bỏ nửa phải' }).click();
  await expect(page.locator('.ask-hint')).toContainText('Chưa đúng'); await expect(pos).toHaveText('2/9');
  const before = await stage.locator('.cells').innerHTML();
  await page.getByRole('button', { name: 'Bỏ nửa trái' }).click();
  await expect(pos).toHaveText('3/9'); await expect(stage.locator('[data-state=off]')).toHaveCount(6);
  await page.getByRole('button', { name: 'Lùi' }).click();
  await expect(pos).toHaveText('2/9'); expect(await stage.locator('.cells').innerHTML()).toBe(before);
});

test('minh họa: dữ liệu của người học và trường hợp ở mép', async ({ page }) => {
  await page.goto('thi-nghiem/binary-search/');
  await page.getByLabel('Đoán trước khi chạy').uncheck();
  const end = async () => { const s = page.getByLabel('Bước đang xem'); await s.focus(); await page.keyboard.press('End'); return page.locator('.say p').innerText(); };
  await page.getByLabel('Dãy số của bạn').fill('9, 1, 5'); await page.getByLabel('Số cần tìm').fill('9');
  await expect(page.locator('.stage-note')).toContainText('sắp lại'); expect(await end()).toContain('9 đúng là số cần tìm, nằm ở ô 2');
  await page.getByRole('button', { name: 'Xấu nhất' }).click(); expect(await end()).toContain('sau 4 lần');
  await page.getByRole('button', { name: 'Rỗng' }).click(); expect(await end()).toContain('không có trong dãy');
  await expect(page.getByText('không có ô nào để vẽ')).toBeVisible();
  await page.getByRole('button', { name: 'Trùng nhau' }).click(); expect(await end()).toContain('4 đúng là số cần tìm');
});

test('lời giải khóa cho tới khi vừa nộp vừa viết cách nghĩ, kể cả ở phòng thí nghiệm', async ({ page }) => {
  await page.goto('thi-nghiem/binary-search/');
  await page.getByRole('tab', { name: 'Python' }).click();
  await expect(page.locator('.locked')).toBeVisible(); expect(await page.content()).not.toContain('mid + 1');

  await page.goto('bai/binary-search/7/'); await expect(page.locator('.locked-box')).toHaveCount(3);

  await page.goto('bai/binary-search/5/');
  const see = page.getByRole('button', { name: 'Xem lời giải' });
  await expect(see).toBeDisabled();
  await submit(page); await expect(page.getByText('Bạn chưa viết gì thêm')).toBeVisible();
  await page.getByLabel('Cách nghĩ của bạn').fill(THINK); await expect(see).toBeDisabled();
  // Nộp cho có thì không tính là một lần thử
  await write(page, 'def binary_search(a, x):\n    return -1'); await submit(page);
  await expect(page.getByText('không tính là một lần thử')).toBeVisible({ timeout: 40_000 }); await expect(see).toBeDisabled();
  await write(page, 'def binary_search(a, x):\n    lo = 0\n    if a and a[lo] == x:\n        return lo\n    return -1'); await submit(page);
  await expect(page.locator('.tests .no').first()).toBeVisible({ timeout: 40_000 });
  await expect(see).toBeEnabled(); expect(await page.content()).not.toContain('lo = mid + 1');
  await see.click(); await expect(page.locator('.solution')).toContainText('lo = mid + 1');
  // Dán lời giải vào thì qua test nhưng bài chưa được tính. Hôm sau viết lại từ ô trống mới tính, và việc đó mất khỏi trang Tiến độ
  await write(page, file('binary-search')); await submit(page); await expect(page.getByText('vừa xem lời giải nên chưa tính')).toBeVisible({ timeout: 40_000 });
  await page.evaluate(() => { const k = 'tang-duoi:progress', p = JSON.parse(localStorage.getItem(k)!); p.lessons['binary-search'].tasks['binary-search'].openedAt -= 13 * 3_600_000; localStorage.setItem(k, JSON.stringify(p)); });
  await page.goto('tien-do/'); await expect(page.locator('.todo').first()).toContainText('giờ tự viết lại');
  await page.goto('bai/binary-search/5/'); await page.getByRole('button', { name: 'Viết lại từ ô trống' }).click(); await expect(page.locator('.cm-content')).not.toContainText('mid');
  await write(page, file('binary-search')); await submit(page); await expect(page.getByText('Giờ thử giải thích lại')).toBeVisible({ timeout: 40_000 });
  await page.goto('tien-do/'); await expect(page.locator('.todo').first()).not.toContainText('viết lại');

  await page.goto('thi-nghiem/binary-search/'); await page.getByRole('tab', { name: 'Python' }).click();
  await expect(page.locator('.lines.code .now')).toContainText('lo, hi = 0');
});

test('nộp bài: vòng lặp vô hạn bị dừng, sửa đúng thì qua, tải lại trang vẫn còn', async ({ page }) => {
  await page.goto('bai/binary-search/5/');
  await write(page, file('binary-search').replace('lo = mid + 1', 'lo = mid')); await submit(page);
  await expect(page.getByText('Chạy quá 5 giây')).toBeVisible({ timeout: 40_000 });
  await write(page, file('binary-search')); await submit(page);
  await expect(page.getByText('Qua hết 8 test')).toBeVisible({ timeout: 40_000 });
  await page.reload();
  await expect(page.locator('.code-box header')).toContainText('Đã nộp 2 lần');
  await expect(page.locator('.cm-content')).toContainText('lo = mid + 1');
  await page.goto('');
  await expect(page.locator('.phase-list li', { has: page.locator('a[href*="/bai/binary-search/"]') }).locator('.level')).toHaveText('Practicing');
  await expect(page.getByRole('link', { name: 'Học tiếp', exact: true })).toHaveAttribute('href', /binary-search\/6\/$/);
});

test('bài đầu tiên: chạy thử, báo lỗi dễ hiểu, qua test', async ({ page }) => {
  await page.goto('bai/python-chay-code/5/');
  await write(page, 'ten = input()\nprint(tenn)'); await page.getByRole('button', { name: 'Chạy thử' }).click();
  await expect(page.locator('.trial .problem')).toContainText('NameError ở dòng 2', { timeout: 40_000 });
  await write(page, file('gio-hoc')); await submit(page);
  await expect(page.getByText('Qua hết 4 test')).toBeVisible({ timeout: 40_000 });
});

test('máy ảo Python: đi hết chương trình mẫu và code tự gõ', async ({ page }) => {
  await page.goto('bai/python-chay-code/4/');
  await page.getByLabel('Đoán trước khi chạy').uncheck();
  const end = async () => { await page.getByLabel('Bước đang xem').focus(); await page.keyboard.press('End'); };
  await end(); await expect(page.locator('.vm .out')).toHaveText(/^90\s*$/);
  await page.getByRole('button', { name: 'Lỗi giữa chừng' }).click(); await end();
  await expect(page.locator('.vm .out')).toHaveText(/^5\s*$/); await expect(page.locator('.say')).toContainText('TypeError');
  await page.getByRole('button', { name: 'Dùng code của tôi' }).click();
  await page.getByLabel(/Tối đa 12 dòng/).fill('a = 17\nprint(a // 5, a % 5)'); await page.getByRole('button', { name: 'Dịch code này' }).click();
  await expect(page.locator('.vm')).toContainText('a = 17', { timeout: 40_000 }); await end(); await expect(page.locator('.vm .out')).toHaveText(/^3 2\s*$/);
});

test('bài xếp lệnh làm được hoàn toàn bằng bàn phím', async ({ page }) => {
  await page.goto('bai/python-chay-code/8/');
  await page.getByRole('tab', { name: /Làm compiler/ }).click();
  const want = ['LOAD_NAME x', 'LOAD_SMALL_INT 2', 'BINARY_OP *', 'LOAD_SMALL_INT 1', 'BINARY_OP +', 'STORE_NAME y'];
  await page.getByRole('button', { name: 'Chạy thứ tự này' }).click(); await expect(page.locator('.puzzle .notice')).toHaveClass(/bad/);
  for (let i = 0; i < want.length; i++) for (;;) {
    const at = (await page.locator('.puzzle li .mono').allInnerTexts()).indexOf(want[i]);
    if (at === i) break;
    await page.getByRole('button', { name: `Đưa ${want[i]} lên`, exact: true }).focus(); await page.keyboard.press('Enter');
  }
  await page.getByRole('button', { name: 'Chạy thứ tự này' }).focus(); await page.keyboard.press('Enter');
  await expect(page.locator('.puzzle .notice')).toHaveClass(/good/);
});

test('ý cần có chỉ hiện sau khi tự viết', async ({ page }) => {
  await page.goto('bai/binary-search/9/');
  const b = page.getByRole('button', { name: 'So với các ý cần có' });
  await expect(b).toBeDisabled(); await expect(page.locator('.rubric')).toHaveCount(0);
  await page.locator('#giai-thich-text').fill('Vì dãy tăng dần nên ô giữa nhỏ hơn thì mọi ô bên trái cũng nhỏ hơn, bỏ được cả nửa đó.');
  await b.click(); await expect(page.locator('.rubric input')).toHaveCount(5); await expect(page.locator('.rubric')).toContainText('Bạn có nhắc'); await expect(page.locator('.rubric input:disabled').first()).toBeVisible();
  // Gõ bừa cho đủ số ký tự thì không so được
  await page.goto('bai/bien/9/'); await page.locator('.explain textarea').fill('b'.repeat(90)); await expect(page.getByRole('button', { name: 'So với các ý cần có' })).toBeDisabled();
});

test('xuất tiến độ ở máy này, nhập ở máy khác', async ({ page, browser }) => {
  await page.goto('bai/python-chay-code/3/'); await page.getByRole('link', { name: /Bước 4/ }).last().click(); await page.waitForURL(/\/4\/$/);
  await expect.poll(() => page.evaluate(() => JSON.parse(localStorage.getItem('tang-duoi:progress') ?? '{}').lessons?.['python-chay-code']?.last)).toBe(4);
  await page.goto('tien-do/');
  const [dl] = await Promise.all([page.waitForEvent('download'), page.getByRole('button', { name: 'Xuất file' }).click()]);
  const other = await (await browser.newContext()).newPage();
  const level = other.locator('.levels tbody tr').first().locator('[data-level]');
  await other.goto(page.url()); await expect(level).toHaveText('Not Started');
  await other.locator('input[type=file]').setInputFiles({ name: 'x.json', mimeType: 'application/json', buffer: Buffer.from('{"a":1}') });
  await expect(other.getByText('Chưa có gì thay đổi')).toBeVisible();
  await other.locator('input[type=file]').setInputFiles(await dl.path());
  await expect(level).toHaveText('Learning');
  await other.goto(new URL('../', page.url()).href);
  await expect(other.getByRole('link', { name: 'Học tiếp', exact: true })).toHaveAttribute('href', /python-chay-code\/4\/$/);
});

test('video chỉ tải khi bấm, tìm kiếm không cần dấu', async ({ page }) => {
  await page.goto('bai/binary-search/10/');
  await expect(page.locator('iframe')).toHaveCount(0);
  await page.route('**youtube-nocookie.com/**', (r) => r.fulfill({ body: 'ok' }));
  await page.getByRole('button', { name: /Mở video/ }).click();
  await expect(page.locator('iframe')).toHaveAttribute('src', /youtube-nocookie\.com\/embed\/s4DPM8ct1pI\?start=58/);
  await page.goto('thi-nghiem/'); await page.getByRole('button', { name: /^Tất cả/ }).click(); const all = await page.locator('.lab-list li').count(); await page.getByLabel('Tìm theo tên hoặc pattern').fill('chia doi');
  await expect(page.locator('.lab-list').last()).toContainText('Binary Search'); expect(await page.locator('.lab-list li').count()).toBeLessThan(all / 2);
});

test('minh họa bộ nhớ: đoán, mũi tên đúng đích, và code của người học', async ({ page }) => {
  await page.goto('bai/bien/4/');
  const next = page.getByRole('button', { name: 'Tiến', exact: true }), stage = page.locator('.stage');
  await page.getByRole('button', { name: 'List', exact: true }).click();
  for (let i = 0; i < 3; i++) await next.click();
  await expect(next).toBeDisabled(); await expect(stage.locator('.obj')).toHaveCount(1);
  await expect(stage.locator('.arrows > path')).toHaveCount(2); await expect(stage.locator('.ptr')).toHaveText(['#1', '#1']);
  await stage.getByRole('button', { name: '[1, 2]', exact: true }).click(); await expect(stage.locator('.ask-hint')).toContainText('Chưa đúng');
  await stage.getByRole('button', { name: '[1, 2, 3]', exact: true }).click(); await expect(stage.locator('.out')).toHaveText(/^\[1, 2, 3\]\s*$/);

  await page.goto('thi-nghiem/bo-nho/');
  await page.getByRole('button', { name: 'Dùng code của tôi' }).click();
  const box = page.getByLabel(/Tối đa 45 dòng/), run = page.getByRole('button', { name: 'Chạy từng dòng' });
  await box.fill('x = input()'); await run.click(); await expect(page.locator('.stage-note.bad')).toContainText('input()', { timeout: 40_000 });
  await box.fill('while True:\n    pass'); await run.click(); await expect(page.locator('.stage-note.bad')).toContainText('220 bước', { timeout: 40_000 });
  await box.fill('def f(n):\n    return 1 if n == 0 else n * f(n - 1)\nprint(f(3))'); await run.click();
  await expect(page.getByRole('heading', { name: 'Code của bạn' })).toBeVisible({ timeout: 40_000 });
  await page.getByLabel('Bước đang xem').focus(); await page.keyboard.press('End'); await expect(stage.locator('.out')).toHaveText(/^6\s*$/);
});

test('ôn tập: sai thì gặp lại sớm, đúng thì hẹn xa, xong thì báo ngày tới hạn', async ({ page }) => {
  await page.goto('on-tap/'); await expect(page.getByText('Chưa có thẻ nào')).toBeVisible();
  await page.evaluate((p) => localStorage.setItem('tang-duoi:progress', p), history());
  await page.reload();
  await expect(page.getByText('Còn 2 thẻ')).toBeVisible(); await expect(page.locator('.why')).toHaveCount(0);
  await page.getByRole('button', { name: '7', exact: true }).click();
  await expect(page.locator('.why')).toContainText('Chưa đúng'); await expect(page.getByRole('button', { name: 'Bình thường' })).toHaveCount(0);
  await page.getByRole('button', { name: 'Thẻ tiếp theo' }).click();
  await page.getByRole('button', { name: '3', exact: true }).click(); await page.getByRole('button', { name: 'Bình thường' }).click();
  await expect(page.getByText('Đúng 1, sai 1')).toBeVisible(); await expect(page.getByText(/tới hạn (ngày mai|hôm nay|\d+ ngày nữa)/)).toBeVisible();
  const due = await page.evaluate(() => { const c = JSON.parse(localStorage.getItem('tang-duoi:progress')!).cards; return [c['bien/doan-1'].s.due, c['bien/loi-1'].s.due, c['bien/loi-1'].spaced]; });
  expect(due[0]).toBeLessThan(due[1]); expect(due[0]).toBeGreaterThan(Date.now()); expect(due[2]).toBe(true);
});

test('trả lời câu hỏi trong bài thì thành thẻ ôn, trang Tiến độ chỉ đúng chỗ yếu', async ({ page }) => {
  await page.goto('bai/vong-lap/1/');
  for (const c of await page.locator('.choice').all()) await c.locator('input').first().check();
  await expect.poll(() => page.evaluate(() => Object.keys(JSON.parse(localStorage.getItem('tang-duoi:progress')!).cards))).toEqual(['vong-lap/doan-1', 'vong-lap/nhac-1']);
  await expect(page.locator('.rail li a.done')).toHaveCount(1);
  await page.evaluate((p) => localStorage.setItem('tang-duoi:progress', p), history());
  await page.goto('tien-do/');
  const todo = page.locator('.todo').first();
  await expect(todo).toContainText('Ôn 2 thẻ'); await expect(todo).toContainText('nộp 5 lần chưa qua'); await expect(todo).toContainText('đã xem lời giải'); await expect(todo).toContainText('hay quên khi ôn');
  await expect(page.locator('.heat [data-n]:not([data-n="0"])')).toHaveCount(2);
  await expect(page.locator('.levels tr', { hasText: 'Biến là nhãn dán' })).toContainText('Practicing');
  await page.goto(''); await expect(page.getByRole('link', { name: 'Ôn 2 thẻ tới hạn', exact: true })).toBeVisible();
});

test('đồng bộ: hai máy cùng một tài khoản, tự gửi và tự nhận', async ({ browser, baseURL }) => {
  // GitHub giả dùng chung cho hai máy
  let gist: string | null = null; const seen: string[] = [];
  const machine = async () => {
    const c = await browser.newContext({ baseURL }), page = patient(await c.newPage());
    await page.route('https://api.github.com/**', async (r) => {
      const q = r.request(), m = q.method(), json = (x: unknown, status = 200) => r.fulfill({ status, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify(x) });
      if (m === 'OPTIONS') return r.fulfill({ status: 204, headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*' } });
      seen.push(m); if (q.headers().authorization !== 'Bearer tok') return json({}, 401);
      const show = () => ({ id: 'g1', files: { 'tang-duoi.json': { content: gist, truncated: false } } });
      if (q.url().includes('?')) return json(gist ? [show()] : []);
      if (m !== 'GET') gist = JSON.parse(q.postData()!).files['tang-duoi.json'].content;
      return json(show());
    });
    return page;
  };
  const connect = async (p: Page, token: string) => { await p.goto('tien-do/'); await p.getByLabel('Token GitHub').fill(token); await p.getByRole('button', { name: 'Bật đồng bộ' }).click(); };
  const a = await machine(), b = await machine();
  await connect(a, 'sai'); await expect(a.getByRole('alert')).toContainText('không nhận token');
  await connect(a, 'tok'); await expect(a.getByText('Đang bật')).toBeVisible(); await expect(a.getByLabel('Token GitHub')).toHaveCount(0);
  // Máy A học, vài giây sau tự gửi
  await a.goto('bai/bien/1/'); await a.locator('.choice input').first().check();
  await expect.poll(() => gist?.includes('bien/doan-1'), { timeout: 15_000 }).toBe(true);
  // Máy B nối vào thì có ngay
  await connect(b, 'tok'); await expect(b.locator('.levels tr', { hasText: 'Biến là nhãn dán' })).toContainText('Learning');
  // Token không bao giờ nằm trong dữ liệu gửi đi hay file xuất ra
  expect(gist).not.toContain('tok"');
  await b.getByRole('button', { name: 'Tắt trên máy này' }).click(); await expect(b.getByLabel('Token GitHub')).toBeVisible();
  const n = seen.length; await b.reload(); await b.waitForTimeout(400); expect(seen.length).toBe(n);
});

test('dán token trước khi trang tải xong vẫn dùng được', async ({ browser, baseURL }) => {
  const page = await (await browser.newContext({ baseURL })).newPage();
  let release = () => {}; const gate = new Promise<void>((r) => { release = r; });
  await page.route('**/_astro/*.js', async (r) => { await gate; await r.continue(); });
  await page.route('https://api.github.com/**', (r) => r.fulfill({ status: 401, headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*' }, body: '{}' }));
  await page.goto('tien-do/', { waitUntil: 'commit' }); await page.getByLabel('Token GitHub').fill('sai');
  release(); await ready(page); await expect(page.getByLabel('Token GitHub')).toHaveValue('sai');
  await page.getByRole('button', { name: 'Bật đồng bộ' }).click(); await expect(page.getByRole('alert')).toContainText('không nhận token');
});

test('bản đồ: đổi phase, sơ đồ có mũi tên, bấm vào nút thì tới bài', async ({ page }) => {
  await page.goto('');
  await expect(page.locator('.map li')).toHaveCount(25); expect(await page.locator('.map path').count()).toBeGreaterThan(23);
  await expect(page.locator('.map li.next')).toContainText('học tiếp ở đây');
  await toiKhoi(page); await page.locator('.strata').getByRole('button', { name: 'DSA' }).click(); await expect(page.locator('#lessons-h')).toHaveText('Phase 3: DSA');
  await page.locator('.map').locator('a[href$="/bai/binary-search/1/"]').click(); await page.waitForURL(/binary-search\/1\/$/);
});

test('project: đánh dấu việc đã xong, tải lại vẫn còn, hiện ở trang Tiến độ', async ({ page }) => {
  await page.goto(''); await page.locator('.project-link').click(); await page.waitForURL(/du-an\/ban-tin\/$/); await ready(page);
  await page.getByLabel('Commit đầu tiên').check(); await expect(page.locator('.project-tally')).toContainText('1/');
  await page.reload(); await expect(page.getByLabel('Commit đầu tiên')).toBeChecked();
  await page.locator('.file-box summary').first().click(); await expect(page.locator('.file-box pre').first()).toContainText('requires-python');
  await page.goto('tien-do/'); await expect(page.locator('.viec li', { hasText: 'Làm tiếp project Bản tin công nghệ mỗi ngày' })).toContainText('đã xong 1/'); await expect(page.locator('.cuoi-phase').first()).toContainText('xong 1/');
  await page.goto(''); await expect(page.getByRole('link', { name: 'Vào bài đầu tiên' })).toHaveAttribute('href', /python-chay-code\/1\/$/);
});

test('minh họa thuật toán: đoán, đổi dữ liệu mẫu, tự nhập dữ liệu, khóa lời giải', async ({ page }) => {
  await page.goto('bai/merge-sort/4/'); const st = page.locator('.stage').first(), pos = st.getByTestId('pos');
  await expect(pos).toHaveText(/^1\/\d+$/); await st.getByRole('button', { name: 'Tiến', exact: true }).click(); await expect(pos).toHaveText(/^2\//);
  await st.getByRole('tab', { name: 'Python' }).click(); await expect(st.locator('.locked')).toBeVisible();
  await st.getByRole('button', { name: 'Một phần tử' }).click(); await expect(pos).toHaveText('1/1'); await expect(st.locator('.say')).toContainText('4 đứng một mình');
  await st.getByLabel('Dãy số').fill('3, 1'); await st.getByRole('button', { name: 'Dùng dữ liệu này' }).click();
  await expect(st.locator('.say')).toContainText('Chia [3, 1]', { timeout: 40_000 }); await st.getByLabel('Đoán trước khi chạy').uncheck();
  await st.getByLabel('Bước đang xem').fill(String(await st.getByLabel('Bước đang xem').getAttribute('max'))); await expect(st.locator('.say')).toContainText('[1, 3]');
  await st.getByLabel('Dãy số').fill('a, b'); await st.getByRole('button', { name: 'Dùng dữ liệu này' }).click(); await expect(st.locator('.say')).toContainText('b');
  await st.getByLabel('Dãy số').fill(''); await st.getByRole('button', { name: 'Dùng dữ liệu này' }).click(); await expect(st.getByRole('alert')).toContainText('từ 1 tới 10 số');
  await expect(page.locator('.growth')).toContainText('gấp');
});

test('kho sách: mỗi phase một sách chính', async ({ page }) => {
  await page.goto('sach/');
  for (let i = 1; i <= 12; i++) { await page.locator('.phase-tabs button').nth(i).click(); await expect(page.locator('.main-book')).toHaveCount(1); await expect(page.locator('.shelf article').first().locator('.tag')).toBeVisible(); }
  await page.goto('sach/#phase-7'); await page.reload(); await expect(page.locator('.shelf-h')).toHaveText('Phase 7: NLP và LLM');
});

test('tin mới: gắn với phase đang học, mất mạng thì vẫn hiện bản cũ', async ({ page }) => {
  const item = (phase: number, title: string) => ({ title, url: 'https://a.vn/' + phase, time: 1, source: 'X', kind: 'lab', phase, what: 'Một câu.', vi: true });
  await page.route('https://raw.githubusercontent.com/**', (r) => r.fulfill({ headers: { 'access-control-allow-origin': '*' }, json: { updated: new Date().toISOString().slice(0, 10), days: [{ date: '2026-12-23', items: [item(1, 'Python mới'), item(9, 'Agent mới')] }] } }));
  await page.goto('tin-moi/'); await expect(page.locator('.news-day li').nth(0)).toContainText('Nên xem'); await expect(page.locator('.news-day li').nth(1)).toContainText('Chưa cần');
  await page.unroute('https://raw.githubusercontent.com/**'); await page.route('https://raw.githubusercontent.com/**', (r) => r.abort());
  await page.goto('tin-moi/'); await expect(page.getByRole('status')).toContainText('Không tải được tin mới nhất');
});

test('asyncio chạy thật trong trang', async ({ page }) => {
  await page.goto('bai/asyncio/6/'); await page.getByRole('button', { name: 'Chạy', exact: true }).click();
  await expect(page.locator('.trial .out')).toContainText('xong cả 6 câu', { timeout: 40_000 });
  await page.goto('bai/asyncio/5/'); await write(page, file('goi-cung-luc')); await submit(page);
  await expect(page.getByText('Qua hết 4 test')).toBeVisible({ timeout: 40_000 });
});

test('bài dùng scikit-learn: tải thư viện, chấm đủ mọi test', async ({ page }) => {
  test.setTimeout(150_000);
  await page.goto('bai/decision-tree/5/');
  await page.locator('.cm-content').click(); await page.keyboard.press('ControlOrMeta+A');
  await page.keyboard.insertText(readFileSync('src/solutions/cay-quyet-dinh.py', 'utf8'));
  await page.getByRole('button', { name: 'Nộp bài' }).click();
  await expect(page.locator('.tests')).not.toContainText('chưa chạy', { timeout: 120_000 });
  await expect(page.locator('.tests .no')).toHaveCount(0);
});

const seed = (page: Page, days = 6) => page.addInitScript((p) => { if (!localStorage.getItem('tang-duoi:progress')) localStorage.setItem('tang-duoi:progress', p); }, history(days));

test('tìm kiếm: phím tắt, gõ không dấu, mở đúng bước, Esc một lần là đóng', async ({ page }) => {
  await seed(page); await page.goto('sach/');
  const box = page.getByRole('dialog', { name: 'Tìm trong web' }), input = page.getByRole('combobox', { name: /Tìm bài/ });
  await page.keyboard.press('/'); await expect(box).toBeVisible(); await expect(input).toBeFocused();
  await expect(box.getByRole('option').first()).toContainText('Biến là nhãn dán');
  await input.fill('vong lap'); await expect(box.getByRole('option').first()).toContainText('Vòng lặp');
  await page.keyboard.press('Escape'); await expect(box).toBeHidden();
  await page.keyboard.press('ControlOrMeta+k'); await input.fill('zzzz'); await expect(page.locator('#tim-noi')).toContainText('Không có gì khớp');
  await input.fill('infinite loop'); await expect(box.getByRole('option').first()).toContainText('infinite loop'); await page.keyboard.press('Enter'); await page.waitForURL(/bai\/vong-lap\/4\//);
  // Đang gõ code thì dấu / là dấu chia, không mở ô tìm
  await page.goto('bai/vong-lap/5/'); await page.locator('.cm-content').first().click(); await page.keyboard.type('a / b'); await expect(box).toBeHidden(); await expect(page.locator('.cm-content').first()).toContainText('a / b');
});

test('tìm kiếm khi mất mạng: báo rõ, có mạng lại thì dùng được', async ({ page }) => {
  await page.goto(''); await page.route('**/tim.json', (r) => r.abort());
  await page.getByRole('button', { name: /^Tìm/ }).click(); await expect(page.locator('#tim-noi')).toContainText('Không tải được danh mục');
  await page.unroute('**/tim.json'); await page.keyboard.press('Escape'); await page.getByRole('button', { name: /^Tìm/ }).click();
  await page.getByRole('combobox', { name: /Tìm bài/ }).fill('self attention'); await expect(page.getByRole('option').first()).toContainText('Self-attention');
});

test('điện thoại: menu mở ra đủ bảy trang, số thẻ tới hạn đúng', async ({ page }) => {
  await seed(page); await page.setViewportSize({ width: 360, height: 740 }); await page.goto('tien-do/');
  const nav = page.getByRole('navigation', { name: 'Trang chính' }); await expect(nav).toBeHidden();
  await page.getByRole('button', { name: 'Menu' }).click(); await expect(nav.getByRole('link')).toHaveCount(7); for (const l of await nav.getByRole('link').all()) await expect(l).toBeInViewport();
  await expect(nav.getByRole('link', { name: /Ôn tập/ })).toHaveText(/2 thẻ tới hạn/);
  await nav.getByRole('link', { name: 'Tin mới' }).click(); await page.waitForURL(/tin-moi/);
});

test('bản đồ: nhớ phase khi quay lại, đổi sang danh sách và lọc theo tình trạng, soi mũi tên', async ({ page }) => {
  await seed(page); await page.goto('');
  await page.getByRole('group', { name: 'Kiểu xem' }).getByRole('button', { name: 'Danh sách' }).click(); await expect(page.locator('.map')).toBeHidden();
  const f = page.getByRole('group', { name: 'Lọc bài theo tình trạng' }); await expect(f.getByRole('button', { name: /Đang học/ })).toBeDisabled();
  await f.getByRole('button', { name: /Đã tự code/ }).click(); await expect(page.locator('.phase-list li')).toHaveCount(2);
  await page.getByRole('group', { name: 'Chọn phase' }).getByRole('button', { name: /DSA/ }).click(); await expect(page.locator('.phase-list li')).toHaveCount(28);
  await page.locator('.phase-list a').first().click(); await page.waitForURL(/bai\//); await page.goBack(); await expect(page.locator('#lessons-h')).toHaveText('Phase 3: DSA'); await expect(page.locator('.phase-list')).toBeVisible();
  await page.getByRole('group', { name: 'Kiểu xem' }).getByRole('button', { name: 'Sơ đồ' }).click();
  await page.locator('.map a[href*="/bai/heap/"]').focus(); await expect(page.locator('.map path.on').first()).toBeAttached(); expect(await page.locator('.map li.on').count()).toBeLessThan(28);
});

test('tiến độ: mục tiêu tuần được lưu, bấm một mức thì chỉ còn bài ở mức đó', async ({ page }) => {
  await seed(page); await page.goto('tien-do/');
  await expect(page.locator('.viec li').nth(1)).toContainText('Học tiếp Biến là nhãn dán'); await expect(page.locator('.viec li').nth(1)).toContainText('phút');
  await page.getByLabel('Mục tiêu').selectOption('3'); await page.reload(); await expect(page.getByLabel('Mục tiêu')).toHaveValue('3');
  await expect(page.locator('.cac-phase details')).toHaveCount(12); await page.getByRole('button', { name: /Practicing/ }).click();
  await expect(page.locator('.cac-phase details')).toHaveCount(1); await expect(page.locator('.levels tbody tr')).toHaveCount(2); await expect(page.locator('.levels').first()).toBeVisible();
  await page.getByRole('button', { name: 'Bỏ lọc' }).click(); await expect(page.locator('.cac-phase details')).toHaveCount(12);
});

test('ôn thẻ chỉ bằng bàn phím', async ({ page }) => {
  await seed(page); await page.goto('on-tap/'); await expect(page.getByText('Còn 2 thẻ')).toBeVisible();
  for (let i = 0; i < 2; i++) { await page.keyboard.press('2'); await expect(page.locator('.why')).toBeVisible(); await page.keyboard.press('Enter'); await expect(page.locator('.why')).toHaveCount(0); }
  await expect(page.getByRole('heading', { name: 'Hết thẻ hôm nay' })).toBeVisible();
});

test('ôn tập khi mất mạng: có nút thử lại', async ({ page }) => {
  await seed(page); await page.route('**/on-tap/*.json', (r) => r.abort()); await page.goto('on-tap/'); await expect(page.getByText('Không tải được thẻ ôn')).toBeVisible();
  await page.unroute('**/on-tap/*.json'); await page.getByRole('button', { name: 'Thử lại' }).click(); await expect(page.getByText('Còn 2 thẻ')).toBeVisible();
});

test('ô code: Ctrl Enter để nộp, kết quả hiện ngay trong màn hình, viết lại từ đầu rồi lấy lại được', async ({ page }) => {
  await page.setViewportSize({ width: 1366, height: 768 }); await page.goto('bai/python-chay-code/5/');
  await write(page, 'ten = input()\nprint(ten)'); await page.keyboard.press('ControlOrMeta+Enter');
  const out = page.locator('.ket-qua'); await expect(out).toContainText('test', { timeout: 40_000 }); await expect(out).toBeInViewport({ ratio: 1 });
  await page.getByRole('button', { name: 'Viết lại từ đầu' }).click(); await expect(page.locator('.cm-content').first()).not.toContainText('print(ten)');
  await page.getByRole('button', { name: 'Lấy lại code vừa xóa' }).click(); await expect(page.locator('.cm-content').first()).toContainText('print(ten)');
});

test('phím mũi tên qua lại giữa các bước, bước 10 nhắc bước còn thiếu', async ({ page }) => {
  // Phím được gắn ngay sau khi trang vẽ xong một nhịp
  await page.goto('bai/bien/2/'); await page.waitForTimeout(200); await page.keyboard.press('ArrowRight'); await page.waitForURL(/bien\/3\/$/); await ready(page); await page.waitForTimeout(200); await page.keyboard.press('ArrowLeft'); await page.waitForURL(/bien\/2\/$/);
  await page.goto('bai/bien/10/'); await expect(page.locator('.con-buoc')).toContainText('còn 8 bước chưa xong'); await expect(page.locator('.con-buoc a').first()).toHaveAttribute('href', /bien\/1\/$/);
});

test('trang chỉ tải đề của bài đang mở', async ({ page }) => {
  let bytes = 0; page.on('response', async (r) => { if (r.url().includes('/_astro/') && r.url().endsWith('.js')) bytes += (await r.body().catch(() => Buffer.alloc(0))).length; });
  await page.goto('bai/vong-lap/5/'); await page.waitForLoadState('networkidle'); expect(bytes).toBeGreaterThan(200_000); expect(bytes).toBeLessThan(1_000_000);
  const html = await (await page.request.get('on-tap/')).text(); expect(html.length).toBeLessThan(40_000);
});

test('phòng thí nghiệm và kho sách lọc theo phase đang học, địa chỉ trang giữ lựa chọn', async ({ page }) => {
  await page.goto('thi-nghiem/'); await expect(page.locator('.lab-nhom h2')).toHaveText(['Phase 1: Python']);
  await page.getByLabel('Tìm theo tên hoặc pattern').fill('attention'); await expect(page.locator('.lab-nhom h2').first()).not.toHaveText('Phase 1: Python');
  await page.goto('sach/#tat-ca'); await page.reload(); await ready(page); await expect(page.locator('.shelf.gon')).toBeVisible(); const all = await page.locator('.shelf article').count(); expect(all).toBeGreaterThan(20);
  await page.getByLabel(/Chỉ cuốn đọc được miễn phí/).check(); const free = await page.locator('.shelf article').count(); expect(free).toBeGreaterThan(0); expect(free).toBeLessThan(all); await expect(page.getByRole('link', { name: 'Đọc miễn phí' })).toHaveCount(free);
  await page.setViewportSize({ width: 360, height: 740 }); for (const x of await page.locator('.shelf.gon summary').all()) expect((await x.boundingBox())!.width).toBeGreaterThan(200);
});

test('đổi bước: bấm chuột thì mờ nhanh, bấm phím mũi tên thì đổi ngay, máy tắt chuyển động thì không có gì', async ({ page, browser, baseURL }) => {
  const watch = (p: Page) => p.addInitScript(() => addEventListener('pagereveal', (e) => { const t = (e as unknown as { viewTransition?: object }).viewTransition; setTimeout(() => { document.documentElement.dataset.mo = t ? 'co' : 'khong'; }); }));
  await watch(page); await page.goto('bai/bien/2/'); await page.locator('.step-nav .btn-main').click(); await page.waitForURL(/bien\/3\/$/); await expect(page.locator('html')).toHaveAttribute('data-mo', 'co');
  await ready(page); await page.waitForTimeout(300); await page.keyboard.press('ArrowLeft'); await page.waitForURL(/bien\/2\/$/); await expect(page.locator('html')).toHaveAttribute('data-mo', 'khong');
  // Sau một lần bấm phím, bấm chuột vẫn mờ như thường
  await ready(page); await page.locator('.step-nav .btn-main').click(); await page.waitForURL(/bien\/3\/$/); await expect(page.locator('html')).toHaveAttribute('data-mo', 'co');
  const calm = await (await browser.newContext({ baseURL, reducedMotion: 'reduce' })).newPage(); await watch(calm);
  await calm.goto('bai/bien/2/'); await ready(calm); await calm.locator('.step-nav .btn-main').click(); await calm.waitForURL(/bien\/3\/$/); await expect(calm.locator('html')).toHaveAttribute('data-mo', 'khong');
});

test('đổi trang thì tiêu đề đứng nguyên một chỗ', async ({ page }) => {
  await page.setViewportSize({ width: 1366, height: 768 }); const x = new Set<number>();
  for (const p of ['thi-nghiem/', 'on-tap/', 'tien-do/', 'sach/', 'tu-dien/', 'tin-moi/', 'du-an/ban-tin/']) { await page.goto(p); x.add(Math.round((await page.locator('h1').boundingBox())!.x)); }
  expect([...x]).toHaveLength(1);
});

test('mới bấm xem thử một bài ở xa: vẫn được mời học từ bài đầu, chưa học ngày nào thì không hiện lịch trống', async ({ page }) => {
  await page.goto('bai/debug-test/4/'); await ready(page); await expect.poll(() => page.evaluate(() => localStorage.getItem('tang-duoi:progress') ?? '')).toContain('debug-test');
  await page.goto('tien-do/'); await ready(page); await expect(page.locator('.viec li')).toHaveCount(2); await expect(page.locator('.viec li').nth(1).getByRole('link', { name: /Học từ bài đầu/ })).toHaveAttribute('href', /python-chay-code\/1\/$/);
  await expect(page.locator('.heat')).toHaveCount(0); await expect(page.getByText('Bạn chưa học ngày nào')).toBeVisible();
  await page.goto(''); await expect(page.getByRole('link', { name: 'Học từ bài đầu' })).toBeVisible();
});

/** Cuộn tới chỗ khối 12 tấm đã tách ra */
async function toiKhoi(page: Page) {
  await ready(page); await page.evaluate(() => { const k = document.querySelector('.khoi')!; scrollTo({ top: k.getBoundingClientRect().top + scrollY + innerHeight * .62, behavior: 'instant' }); });
}

test('khối 12 tầng: gửi câu hỏi thì đi từ tầng 12 xuống tầng 1, dừng được, xong thì hiện câu trả lời', async ({ page }) => {
  await page.clock.install(); await page.goto(''); await toiKhoi(page); await page.clock.runFor(1200); const bar = page.locator('.lenh'), note = bar.getByRole('status');
  await expect(page.locator('.mat-cat')).toHaveAttribute('data-tach', 'true');
  await page.locator('.strata .nhan').nth(4).hover(); await page.clock.runFor(200); await expect(page.locator('.strata li').nth(4)).toHaveClass(/mo/); await expect(page.locator('.strata .mo')).toHaveCount(1);
  await bar.getByRole('button', { name: 'Gửi' }).click(); await expect(note).toContainText('Tầng 12'); await page.clock.runFor(3100); await expect(note).toContainText('Tầng 11'); await expect(page.locator('.strata .qua')).toHaveCount(1);
  await bar.getByRole('button', { name: 'Dừng' }).click(); await page.clock.runFor(20_000); await expect(note).toContainText('Tầng 11');
  await bar.getByRole('button', { name: 'Tiếp' }).click(); for (let i = 0; i < 11; i++) await page.clock.runFor(3050); await expect(note).toContainText('quay lên'); await page.clock.runFor(1200); for (let i = 0; i < 9; i++) await page.clock.runFor(140);
  await expect(bar).toContainText('Vì ánh sáng xanh tán xạ mạnh hơn.'); await expect(note).toContainText('viết sẵn'); await expect(page.locator('.strata .tin, .strata .qua')).toHaveCount(0);
});

test('khối 12 tầng: các tấm cách đều nhau, chữ không đè lên hình, ở mọi cỡ màn hình', async ({ page }) => {
  await seed(page);
  const tops = () => page.evaluate(() => [...document.querySelectorAll('.tam')].map((e) => e.getBoundingClientRect().top));
  const steps = (y: number[]) => y.slice(1).map((v, i) => v - y[i]);
  for (const [width, height] of [[360, 640], [390, 844], [768, 1024], [920, 700], [1366, 690], [1920, 1080]]) {
    const size = `${width}x${height}`; await page.setViewportSize({ width, height }); await page.goto(''); await ready(page); await page.waitForTimeout(1300);
    const khit = steps(await tops()); for (const d of khit) expect(Math.abs(d - khit[0]), size).toBeLessThan(.6);
    expect(await page.evaluate(() => document.querySelector('.hero-text')!.getBoundingClientRect().bottom <= document.querySelector('.khoi')!.getBoundingClientRect().top + 1), size).toBe(true);
    // Dừng cuộn ở chỗ nào thì các nhãn đang hiện cũng không được đè lên nhau
    const de = await page.evaluate(async () => {
      const k = document.querySelector<HTMLElement>('.khoi')!, dau = k.getBoundingClientRect().top + scrollY, out: string[] = []; let hien = 0;
      for (let y = 0; y <= dau + innerHeight * .8; y += 12) {
        scrollTo({ top: y, behavior: 'instant' }); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
        if (document.querySelector<HTMLElement>('.mat-cat')!.dataset.tach !== 'true') continue;
        hien++; const o = [...document.querySelectorAll('.nhan')].map((e) => e.getBoundingClientRect()), mo = document.querySelector('.mo .nhan')!, ke = mo.querySelector('.ke')!.getBoundingClientRect();
        o.slice(1).forEach((b, i) => { if (b.top < o[i].bottom - 1) out.push(`cuộn ${y}: nhãn ${12 - i} đè ${11 - i}`); if (b.height < 21) out.push(`cuộn ${y}: nhãn ${11 - i} quá thấp`); });
        [...document.querySelectorAll('.tam')].forEach((t, i) => { if (t.getBoundingClientRect().right > o[i].left + 1.5) out.push(`cuộn ${y}: tấm ${12 - i} che nhãn`); });
        if (ke.bottom > mo.getBoundingClientRect().bottom + 1) out.push(`cuộn ${y}: giải thích bị cắt`);
      }
      return hien > 5 ? out : ['khối không tách ra'];
    });
    expect(de.slice(0, 5), size).toEqual([]);
    await toiKhoi(page); await expect(page.locator('.mat-cat')).toHaveAttribute('data-tach', 'true'); await page.waitForTimeout(700);
    // Bài đang học ở tầng 1, nên chỉ khoảng giữa tầng 2 và tầng 1 được phép rộng hơn
    const tach = steps(await tops()); for (const d of tach.slice(0, 10)) expect(Math.abs(d - tach[0]), size).toBeLessThan(.6); expect(tach[0], size).toBeGreaterThanOrEqual(23.9); expect(tach[10], size).toBeGreaterThan(tach[0] + 60);
    const loi = await page.evaluate(() => {
      const box = (e: Element) => e.getBoundingClientRect(), out: string[] = [], tam = [...document.querySelectorAll('.tam')].map(box), lenh = box(document.querySelector('.lenh')!), mo = box(document.querySelector('.mo .nhan')!), hang = box(document.querySelector('.strata li:not(.mo) .nhan')!);
      if (tam.some((t) => lenh.right > t.left && lenh.left < t.right && lenh.bottom > t.top && lenh.top < t.bottom)) out.push('ô gửi đè lên khối');
      if (lenh.top < 0 || lenh.bottom > innerHeight || tam[11].bottom > innerHeight + 1) out.push('khối tràn khỏi màn hình');
      for (const n of document.querySelectorAll('.nhan')) { const ten = box(n.querySelector('.strata-name')!), so = box(n.querySelector('.strata-count')!), ke = box(n.querySelector('.ke')!); if (ten.right > so.left) out.push(`tên đè lên số: ${n.textContent}`); if (ke.height > mo.height - hang.height) out.push(`giải thích bị cắt: ${n.textContent}`); }
      if (document.documentElement.scrollWidth > innerWidth) out.push('tràn ngang'); return out;
    });
    expect(loi, size).toEqual([]);
  }
});

test('khối 12 tầng: tới bằng phím Tab thì khối tự tách ra, tắt chuyển động thì tách sẵn, link có #phase-3 thì xuống thẳng danh sách bài', async ({ page, browser, baseURL }) => {
  await page.goto(''); await ready(page); await expect(page.locator('.mat-cat')).toHaveAttribute('data-tach', 'false');
  for (const [width, height] of [[1366, 690], [1920, 1080]]) { await page.setViewportSize({ width, height }); await page.goto(''); await page.keyboard.press('PageDown'); await expect(page.locator('.mat-cat')).toHaveAttribute('data-tach', 'true'); }
  await page.goto(''); await page.locator('.hero-phu').focus(); await page.keyboard.press('Tab'); await expect(page.locator('.mat-cat')).toHaveAttribute('data-tach', 'true');
  const calm = await (await browser.newContext({ baseURL, reducedMotion: 'reduce' })).newPage(); await calm.goto(''); await ready(calm); await expect(calm.locator('.mat-cat')).toHaveAttribute('data-tach', 'true');
  await calm.goto('bai/binary-search/1/'); await ready(calm); await calm.locator('.rail a[href*="#phase-3"]').first().click(); await expect(calm.locator('#lessons-h')).toHaveText('Phase 3: DSA'); await expect(calm.locator('#lessons-h')).toBeInViewport();
});

test('hoa văn sáng dần theo số bước đã xong, trang 404 tìm hộ trang gần giống', async ({ page }) => {
  await seed(page); await page.goto('bai/bien/1/'); await expect(page.locator('.bia')).toContainText('Biến là nhãn dán'); expect(await page.locator('.rail-hv .hv').evaluate((e) => Number(getComputedStyle(e).getPropertyValue('--xong')))).toBeGreaterThan(0);
  await expect(page.locator('.byte span').first()).toHaveText('B42');
  await page.goto('bai/self-atention/'); await expect(page.locator('#doc-byte')).toContainText('Segmentation fault'); await page.goto('bai/vong_lap/'); await page.getByRole('button', { name: 'Tìm trang gần giống' }).click(); await expect(page.getByRole('option').first()).toContainText('Vòng lặp');
});

test('bài học: nhắc bài cần học trước, giờ học tính theo từng bài, ghi chú còn sau khi tải lại, tóm tắt mở sau khi tự kể', async ({ page }) => {
  await page.goto('bai/debug-test/1/'); const nhac = page.locator('.can-truoc'); await expect(nhac).toContainText('chưa học'); await nhac.getByRole('button', { name: 'Tôi biết phần đó rồi' }).click(); await expect(nhac).toHaveCount(0); await page.reload(); await ready(page); await expect(nhac).toHaveCount(0);
  const gio = async (u: string) => { await page.goto(u); return page.locator('.rail > .soft').first().innerText(); }; expect(await gio('bai/bien/1/')).not.toBe(await gio('bai/fastapi/1/'));
  await page.goto('bai/bien/10/'); await expect(page.locator('.tom-tat')).toContainText('mở sau khi'); await page.locator('.ghi-chu textarea').fill('is khác =='); await page.waitForTimeout(800); await page.goto('tien-do/'); await expect(page.locator('.ds-ghi')).toContainText('is khác ==');
});

test('minh họa: ở màn hình 1366x690, hình, lời kể và nút điều khiển luôn cùng nằm trong tầm mắt', async ({ page }) => {
  await page.setViewportSize({ width: 1366, height: 690 });
  for (const u of ['bai/binary-search/4/', 'bai/self-attention/4/', 'bai/backprop-mlp/4/', 'bai/bien/4/', 'bai/python-chay-code/4/', 'bai/gradient-descent/2/', 'bai/dp-2d/4/', 'bai/dijkstra/4/']) {
    await page.goto(u); await expect(page.locator('.dock').first()).toBeVisible(); const cao = await page.locator('.dock').first().evaluate((d) => { const v = d.parentElement!.querySelector('.stage-view, .vm, .mem')!; scrollTo({ top: v.getBoundingClientRect().top + scrollY - 8, behavior: 'instant' }); const r = d.getBoundingClientRect(); return { duoi: r.bottom, hinh: r.top }; });
    expect(cao.duoi, u).toBeLessThanOrEqual(691); expect(cao.hinh, u).toBeGreaterThan(300);
  }
});

test('từ chưa dạy: bấm vào gạch chân thì hiện nghĩa, Esc đóng, từ điển lọc được', async ({ page }) => {
  await page.goto('bai/ham-dau-tien/6/'); await ready(page);
  const tu = page.locator('.tn').first(), hop = page.locator('.tn-hop'); await expect(tu).toHaveText('model');
  await tu.click(); await expect(hop).toContainText('Một hàm có nhiều con số chỉnh được'); await expect(hop.getByRole('link')).toHaveAttribute('href', /ml-la-gi\/1\/$/);
  await page.keyboard.press('Escape'); await expect(hop).toBeHidden(); await expect(tu).toBeFocused();
  await page.goto('tu-dien/'); await page.getByLabel('Lọc theo từ hoặc nghĩa').fill('hoc vet'); await expect(page.locator('#td-noi')).toHaveText('Có 1 từ'); await expect(page.locator('.td dt:visible')).toContainText('overfitting');
});

const giai = (id: string) => readFileSync(new URL(`../../src/solutions/${id}.py`, import.meta.url), 'utf8').replace(/\s*#: .*$/gm, '');
test('thử vượt bài: đúng hết thì bài thành đã biết, sai thì chỉ ra chỗ hổng', async ({ page }) => {
  test.setTimeout(90_000); await page.goto('bai/bien/1/'); await ready(page); await page.getByRole('link', { name: 'Thử vượt bài' }).click(); await page.waitForURL(/kiem-tra\/bai\/#bien$/);
  await page.getByRole('button', { name: 'Bắt đầu làm' }).click();
  const de = parseSteps(readFileSync(new URL('../../src/content/bai/bien.md', import.meta.url), 'utf8').replace(/^---\n[\s\S]*?\n---\n/, '')), dung = new Map(choicesOf(de).map((c) => [c.id, c.options.findIndex((o) => o.ok)]));
  const chon = async (sai: boolean) => { for (const [id, k] of dung) { const o = page.locator(`input[name="bien/${id}"]`); if (!(await o.count())) continue; const t = choicesOf(de).find((c) => c.id === id)!.options[sai ? (k + 1) % 3 : k].t.replace(/[`*]/g, ''); await page.locator('fieldset', { has: o.first() }).locator('label').filter({ hasText: t }).first().click(); } };
  await chon(true); await page.locator('.thi-code .cm-content').fill(giai('hoan-doi')); await page.getByRole('button', { name: 'Nộp bài' }).first().click(); await expect(page.locator('.thi-code h3')).toContainText('đã qua', { timeout: 60_000 });
  await page.reload(); await expect(page.locator('.thi-code h3')).toContainText('đã qua'); await page.locator('.thi-nop button').click();
  await expect(page.locator('.thi-kq h2')).toContainText('Chưa đạt'); await expect(page.locator('.thi-sai')).toHaveCount(3);
  await page.getByRole('button', { name: 'Làm đề khác' }).click(); await page.getByRole('button', { name: 'Bắt đầu làm' }).click(); await chon(false);
  await page.locator('.thi-code .cm-content').fill(giai('hoan-doi')); await page.getByRole('button', { name: 'Nộp bài' }).first().click(); await expect(page.locator('.thi-code h3')).toContainText('đã qua', { timeout: 60_000 }); await page.locator('.thi-nop button').click();
  await expect(page.locator('.thi-kq h2')).toContainText(/^Đạt/); await page.goto('bai/bien/1/'); await expect(page.locator('.vuot')).toContainText('đã chứng minh là biết bài này');
});

test('kiểm tra phase: có luật rõ ràng, nộp khi chưa làm hết vẫn ra danh sách bài nên xem lại', async ({ page }) => {
  await page.goto('kiem-tra/phase-3/'); await expect(page.locator('.thi-luat')).toContainText('80%'); await page.getByRole('button', { name: 'Bắt đầu làm' }).click();
  await expect(page.locator('.thi-lam fieldset')).toHaveCount(10); await expect(page.locator('.thi-code')).toHaveCount(2); await expect(page.locator('.thi-nop')).toContainText('Còn 10 câu chưa chọn, 2 bài code chưa qua');
  await page.getByRole('button', { name: 'Nộp luôn' }).click(); await expect(page.locator('.thi-kq h2')).toHaveText('Chưa đạt: đúng 0/10 câu, qua 0/2 bài code'); expect(await page.locator('.thi-kq li a').count()).toBeGreaterThan(9);
  await page.goto('tien-do/'); await expect(page.locator('.cuoi-phase').nth(2)).toContainText('chưa đạt, đúng 0/10 câu');
});

test('đường ngắn: ẩn bớt bài, bài tiếp theo nhảy đúng, đổi lại được', async ({ page }) => {
  await page.goto(''); await toiKhoi(page); const ngan = page.getByRole('button', { name: /Đường ngắn tới thực tập AI/ }); await ngan.click(); await expect(ngan).toHaveAttribute('aria-pressed', 'true');
  await expect(page.locator('.map li')).toHaveCount(22); await expect(page.locator('.duong-chu')).toContainText('đang ẩn 3 bài');
  await page.goto('bai/ke-thua/10/'); await ready(page); await expect(page.locator('.step-nav .btn-main')).toHaveText('Bài tiếp: Decorator');
  await page.goto(''); await toiKhoi(page); await page.getByRole('button', { name: /Đường đầy đủ/ }).click(); await expect(page.locator('.map li')).toHaveCount(25);
});

test('ôn tập: thẻ kể lại và thẻ viết lại code', async ({ page }) => {
  test.setTimeout(90_000); const now = Date.now(), t = now - 5 * 86_400_000, s = { due: now - 1000, stability: 4, difficulty: 5, elapsed: 0, scheduled: 4, steps: 0, reps: 2, lapses: 0, state: 2, last: t }, the = { s, first: t, spaced: false, at: t };
  await page.addInitScript((p) => { if (!localStorage.getItem('tang-duoi:progress')) localStorage.setItem('tang-duoi:progress', p); }, JSON.stringify({ v: 1, current: 'bien', at: t, goal: 5, days: {}, lessons: {}, cards: { 'bien/@code': the, 'bien/@ke': the } }));
  await page.goto('on-tap/'); await page.getByLabel('Kể lại bằng lời của bạn').fill('Tên chỉ là nhãn trỏ tới một object. Gán b = a không chép gì, append sửa chính object đó nên tên nào cũng thấy.');
  await page.getByRole('button', { name: 'So với các ý cần có' }).click(); await expect(page.locator('.ke-y li')).toHaveCount(4); await page.getByRole('button', { name: /Nhớ/ }).last().click();
  await expect(page.locator('.review h2').first()).toHaveText('Viết lại từ ô trống: Hoán đổi'); await page.locator('.cm-content').fill(giai('hoan-doi')); await page.getByRole('button', { name: 'Nộp bài' }).click();
  await expect(page.locator('.the-code')).toContainText('Qua ngay lần nộp đầu', { timeout: 60_000 }); await page.getByRole('button', { name: 'Thẻ tiếp theo' }).click(); await expect(page.locator('.review-end h2')).toHaveText('Hết thẻ hôm nay');
});

test('Matplotlib: bấm Chạy thì biểu đồ hiện ngay trong trang, vừa màn hình điện thoại', async ({ page }) => {
  await page.setViewportSize({ width: 360, height: 740 }); await seed(page); await page.goto('bai/matplotlib/3/');
  await page.getByRole('button', { name: 'Chạy', exact: true }).first().click();
  const hinh = page.getByRole('img', { name: /Biểu đồ/ }); await expect(hinh).toBeVisible({ timeout: 90000 });
  const { rong, that } = await hinh.evaluate((e: HTMLImageElement) => ({ rong: e.getBoundingClientRect().width, that: e.naturalWidth }));
  expect(rong).toBeLessThanOrEqual(360); expect(that).toBeGreaterThan(500); expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(360);
});
