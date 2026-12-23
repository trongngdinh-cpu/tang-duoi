import { tachGiang } from '../../src/lib/giang';
import { describe, expect, test } from 'vitest';
import { binarySearchFrames, parseNumbers, worstCompares, BS_STEPS } from '../../src/lib/algos/binarySearch';
import { checkPuzzle, type Op } from '../../src/lib/algos/stackPuzzle';
import { afterEach, vi } from 'vitest';
import { loopFrames, totalTime } from '../../src/lib/algos/eventLoop';
import { checkId, checksOf, parseProject } from '../../src/lib/projectFile';
import { addDay, choose, parseFeed, parseNews, phaseOf, viSentence, type Raw } from '../../src/lib/news';
import { layout, related } from '../../src/lib/roadmap';
import { group, pieces, prepare, search, terms, type Entry } from '../../src/lib/search';
import { gioPhut, minutesLeft, PHASES } from '../../src/lib/lessons';
import { coY } from '../../src/lib/yChinh';
import { khungSuon } from '../../src/lib/khung';
import { HOA_VAN, H, W, ruot, MAT, ruotMat, trongSo } from '../../src/lib/hoaVan';
import { VIEC } from '../../src/components/MatCat';
import { parseSteps } from '../../src/lib/lessonFile';
import { Syncer, readInfo } from '../../src/lib/sync';
import { ProgressStore, canOpenSolution, daQua, dueCards, duocVietLai, empty, emptyTask, levelOf, merge, parseProgress, thisWeek, type Backend, type Progress } from '../../src/lib/progress';

const rand = (seed: number) => () => ((seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff);

describe('Danh sách bước của Binary Search', () => {
  test('khớp với tìm lần lượt trên 5000 dãy ngẫu nhiên, có cả rỗng và số trùng', () => {
    const r = rand(42);
    for (let k = 0; k < 5000; k++) {
      const a = Array.from({ length: Math.floor(r() * 17) }, () => Math.floor(r() * 25)).sort((p, q) => p - q);
      const x = Math.floor(r() * 27) - 1;
      const f = binarySearchFrames(a, x), end = f.at(-1)!;
      expect(end.found).toBe(a.includes(x));
      if (end.found) expect(a[end.mid!]).toBe(x);
      expect(end.compares).toBeLessThanOrEqual(worstCompares(a.length));
      expect(f.every((s) => s.line >= 1 && s.line <= BS_STEPS.length)).toBe(true);
      // Số cần tìm không bao giờ bị loại khỏi vùng đang xét
      if (a.includes(x)) for (const s of f) expect(a.slice(s.lo, s.hi + 1)).toContain(x);
      for (const s of f) if (s.ask) expect(s.ask.options.filter((o) => o.ok)).toHaveLength(1);
    }
  });
  test('trường hợp ở mép', () => {
    expect(binarySearchFrames([], 5).at(-1)).toMatchObject({ found: false, compares: 0 });
    expect(binarySearchFrames([7], 7).at(-1)).toMatchObject({ found: true, mid: 0, compares: 1 });
    expect(binarySearchFrames([2, 2, 2], 2).at(-1)).toMatchObject({ found: true, mid: 1 });
  });
  test('mỗi bước là một ảnh chụp riêng, lùi lại ra đúng trạng thái cũ', () => {
    const a = [3, 8, 12, 17, 21, 26, 34, 41], once = JSON.stringify(binarySearchFrames(a, 41));
    const f = binarySearchFrames(a, 41);
    for (let i = f.length - 1; i >= 0; i--) JSON.stringify(f[i]);
    expect(JSON.stringify(f)).toBe(once);
    expect(new Set(f.map((s) => s.rounds)).size).toBeGreaterThan(1);
  });
  test('số lần so sánh nhiều nhất', () => expect([0, 1, 2, 3, 4, 1e6, 1e9].map(worstCompares)).toEqual([0, 1, 2, 2, 3, 20, 30]));
  test('đọc dãy số người học gõ', () => {
    expect(parseNumbers('5, 1; 3')).toEqual({ values: [1, 3, 5], note: expect.stringContaining('tăng dần') });
    expect(parseNumbers('1 2 abc').note).toContain('không phải số');
    expect(parseNumbers('').values).toEqual([]);
    expect(parseNumbers(Array.from({ length: 30 }, (_, i) => i).join(',')).values).toHaveLength(16);
  });
});

describe('Bài xếp lệnh', () => {
  const x: Op = { op: 'LOAD_NAME', arg: 'x' }, two: Op = { op: 'LOAD_SMALL_INT', arg: '2', val: 2 }, one: Op = { op: 'LOAD_SMALL_INT', arg: '1', val: 1 };
  const mul: Op = { op: 'BINARY_OP', arg: '*' }, plus: Op = { op: 'BINARY_OP', arg: '+' }, y: Op = { op: 'STORE_NAME', arg: 'y' };
  const fn = (v: number) => v * 2 + 1;
  test('nhận mọi thứ tự ra đúng kết quả', () => {
    expect(checkPuzzle([x, two, mul, one, plus, y], fn).ok).toBe(true);
    expect(checkPuzzle([one, x, two, mul, plus, y], fn).ok).toBe(true);
  });
  test('báo đúng chỗ sai', () => {
    expect(checkPuzzle([mul, x, two, one, plus, y], fn).message).toContain('cần 2 giá trị');
    expect(checkPuzzle([x, two, plus, one, mul, y], fn).message).toContain('đúng ra phải là');
    expect(checkPuzzle([x, y, two, mul, one, plus], fn).ok).toBe(false);
  });
});

describe('Tiến độ', () => {
  const memory = (): Backend & { text: string | null } => ({ text: null, load() { return this.text ? parseProgress(JSON.parse(this.text)) : null; }, save(p) { this.text = JSON.stringify(p); return true; } });
  const make = () => { let t = 100; const b = memory(); return { b, s: new ProgressStore(b, () => ++t) }; };
  test('ghi rồi mở lại vẫn còn', () => {
    const { b, s } = make();
    s.visit('binary-search', 4); s.task('binary-search', 'binary-search', { attempts: 1, code: 'x' });
    const again = new ProgressStore(b).get();
    expect(again).toMatchObject({ current: 'binary-search', lessons: { 'binary-search': { last: 4, tasks: { 'binary-search': { attempts: 1, code: 'x' } } } } });
  });
  const need = { mainTask: 't', exercises: ['b1', 'b2'], cards: ['a/c1', 'a/c2', 'a/c3'] }, DAY = 86_400_000;
  test('đọc hết bài không tăng mức, làm được và nhớ được mới tăng', () => {
    let t = Date.UTC(2026, 11, 1); const b = memory(), s = new ProgressStore(b, () => ++t), level = () => levelOf(s.get(), 'a', need);
    expect(level()).toBe('Not Started');
    for (let i = 1; i <= 10; i++) s.finishStep('a', i);
    for (const c of ['c1', 'c2', 'c3']) s.answer('a', c, '0', true, true);
    expect(level()).toBe('Learning');
    s.task('a', 't', { passed: true }); expect(level()).toBe('Practicing');
    s.task('a', 'b1', { passed: true }); s.task('a', 'b2', { passed: true }); expect(level()).toBe('Practicing');
    // Ôn ngay trong ngày không tính là nhớ
    for (const k of need.cards) s.review(k, 'good'); expect(level()).toBe('Practicing');
    t += 4 * DAY; for (const k of need.cards) s.review(k, 'good'); expect(level()).toBe('Competent');
    for (let n = 0; n < 8 && level() !== 'Mastered'; n++) { t = Math.max(...need.cards.map((k) => s.get().cards[k].s.due)) + 1; for (const k of need.cards) s.review(k, 'good'); }
    expect(level()).toBe('Mastered');
    // Quên thì tụt mức
    s.review('a/c1', 'again'); expect(level()).toBe('Competent');
  });
  test('thẻ ôn: trả lời sai thì gặp lại sớm hơn, chỉ lần đầu trong bài mới tính', () => {
    let t = 1000; const s = new ProgressStore(memory(), () => t);
    s.answer('a', 'dung', '0', true, true); s.answer('a', 'sai', '1', false, true); s.answer('a', 'thuong', '1', false);
    const { cards } = s.get();
    expect(Object.keys(cards)).toEqual(['a/dung', 'a/sai']);
    expect(cards['a/sai'].s.due).toBeLessThan(cards['a/dung'].s.due);
    s.answer('a', 'sai', '0', true, true); expect(s.get().cards['a/sai']).toEqual(cards['a/sai']);
    expect(dueCards(s.get(), t)).toEqual([]);
    t = cards['a/sai'].s.due; expect(dueCards(s.get(), t)).toEqual(['a/sai']);
  });
  test('lời giải cần cả hai điều kiện', () => {
    const long = 'Mình giữ một vùng còn phải tìm rồi bỏ dần đi một nửa';
    expect(canOpenSolution(undefined)).toBe(false);
    expect(canOpenSolution({ ...emptyTask(), attempts: 1 })).toBe(false);
    expect(canOpenSolution({ ...emptyTask(), thinking: long })).toBe(false);
    expect(canOpenSolution({ ...emptyTask(), attempts: 1, thinking: ' '.repeat(50) })).toBe(false);
    expect(canOpenSolution({ ...emptyTask(), attempts: 1, thinking: long })).toBe(true);
    // Gõ cho đủ số ký tự, hoặc nộp cho có, thì không mở được
    for (const bua of ['a'.repeat(60), 'abc '.repeat(20), 'không biết '.repeat(8)]) expect(canOpenSolution({ ...emptyTask(), attempts: 1, thinking: bua }), bua).toBe(false);
    expect(canOpenSolution({ ...emptyTask(), attempts: 3, tries: 0, thinking: long })).toBe(false); expect(canOpenSolution({ ...emptyTask(), passed: true })).toBe(true);
  });
  test('xem lời giải rồi thì hôm sau mới được viết lại để tính, và hẹn đó mất đi khi đã tự làm được', () => {
    const { s } = make(), T = 3_600_000, l = { mainTask: 't', exercises: ['z'], cards: [] };
    s.task('l', 't', { attempts: 1, opened: true, openedAt: 1000 }); s.task('l', 't', { chep: true }); const t = () => s.get().lessons.l.tasks.t;
    expect(levelOf(s.get(), 'l', l)).toBe('Learning'); expect(daQua(t())).toBe(true); expect(duocVietLai(t(), 1000 + 11 * T)).toBe(false); expect(duocVietLai(t(), 1000 + 12 * T)).toBe(true);
    const cu = structuredClone(s.get()); s.task('l', 't', { passed: true, opened: false, chep: false });
    expect(levelOf(s.get(), 'l', l)).toBe('Practicing'); expect(duocVietLai(t(), 1e13)).toBe(false);
    // Máy kia còn giữ bản cũ: gộp lại không được làm hẹn sống dậy
    expect(merge(cu, s.get()).lessons.l.tasks.t).toMatchObject({ passed: true, opened: false }); expect(merge(s.get(), cu).lessons.l.tasks.t).toMatchObject({ passed: true, opened: false });
  });
  test('ghi chú: gộp hai máy thì giữ bản viết sau, đọc lại từ file vẫn còn', () => {
    const a = make().s, b = make().s; a.ghiChu('l', 'cũ'); b.visit('l', 1); b.visit('l', 1); b.ghiChu('l', 'mới');
    expect(merge(a.get(), b.get()).lessons.l.note).toBe('mới'); expect(merge(b.get(), a.get()).lessons.l.note).toBe('mới'); expect(parseProgress(JSON.parse(b.exportText()))!.lessons.l.note).toBe('mới');
  });
  test('so bài tự viết với ý cần có: có nhắc thì ra từ chính, viết lạc đề thì không', () => {
    expect(coY('vì hai nhãn cùng chỉ tới một object nên sửa thì cả hai cùng thấy', 'Trong Python, tên là nhãn chỉ tới một object, không phải ô chứa giá trị.')).toContain('object');
    expect(coY('b'.repeat(80), 'Trong Python, tên là nhãn chỉ tới một object.')).toEqual([]); expect(coY('hôm nay trời đẹp quá đi chơi thôi các bạn ơi', '`append` sửa chính object đó.')).toEqual([]);
  });
  test('khung sườn giữ tên hàm, bỏ code, còn lời giảng', () => {
    const k = khungSuon('import math\n\ndef f(a):\n    t = 0  #: Chỗ **gom** kết quả.\n    for x in a:  #: Đi qua từng số.\n        t += x\n    return t\n');
    expect(k).toBe('import math\n\ndef f(a):\n    # Chỗ gom kết quả.\n    # Đi qua từng số.\n    ...\n');
  });
  test('gộp hai máy không làm mất việc đã xong', () => {
    const a = make().s, b = make().s;
    a.task('l', 't', { attempts: 3, passed: true, code: 'cũ' });
    b.visit('l', 1); b.visit('l', 2); b.task('l', 't', { attempts: 1, code: 'mới' }); b.finishStep('l', 2);
    const m = merge(a.get(), b.get());
    expect(m.lessons.l.tasks.t).toMatchObject({ attempts: 3, passed: true, code: 'mới' });
    expect(m.lessons.l.steps['2']).toBeGreaterThan(0);
    expect(merge(m, m)).toEqual(m);
    expect(merge(empty(), m)).toEqual(m);
  });
  test('mục tiêu tuần: bản cũ chưa có thì là 5, số lạ thì kéo về từ 1 tới 7, gộp thì lấy bản mới hơn', () => {
    const { b, s } = make(); s.setGoal(3); expect(new ProgressStore(b).get().goal).toBe(3);
    expect([undefined, 0, 99, 'x', 4].map((goal) => parseProgress({ v: 1, lessons: {}, goal })!.goal)).toEqual([5, 1, 7, 5, 4]);
    expect(merge(empty(), s.get()).goal).toBe(3);
  });
  test('tuần này bắt đầu từ thứ hai, chủ nhật vẫn thuộc tuần cũ', () => {
    const p = { ...empty(), days: { '2026-12-21': 4, '2026-12-27': 1, '2026-12-28': 9 } };
    for (const day of [21, 24, 27]) { const w = thisWeek(p, new Date(2026, 11, day, 23, 30).getTime()); expect(w.map((d) => d.k)).toEqual([21, 22, 23, 24, 25, 26, 27].map((d) => `2026-12-${d}`)); expect(w.filter((d) => d.n)).toHaveLength(2); expect(w.filter((d) => d.today)).toHaveLength(1); expect(w.filter((d) => d.future)).toHaveLength(27 - day); }
  });
  test('thời gian còn lại giảm dần theo bước đã xong', () => {
    const phut = [2, 1, 6, 7, 15, 4, 3, 20, 9, 3]; expect(minutesLeft(phut)).toBe(70); expect(minutesLeft(phut, { 1: 1, 2: 1, 3: 1, 4: 1 })).toBe(55); expect(minutesLeft(phut, Object.fromEntries(Array.from({ length: 10 }, (_, i) => [i + 1, 1])))).toBe(5); expect([45, 60, 95].map(gioPhut)).toEqual(['45 phút', '1 giờ', '1 giờ 35 phút']);
  });
  test('file lạ bị từ chối, không làm hỏng dữ liệu', () => {
    const { s } = make(); s.visit('l', 3); const before = s.exportText();
    for (const bad of ['', 'abc', '[]', '{"v":2}', '{"v":1}']) expect(s.importText(bad)).toBe(false);
    expect(s.exportText()).toBe(before);
    expect(parseProgress({ v: 1, lessons: { l: { last: 99, tasks: { t: { attempts: 'x', code: 5 } }, steps: { 1: 'a' } } } }) as Progress).toMatchObject({ lessons: { l: { last: 10, tasks: { t: { attempts: 0, code: '' } }, steps: {} } } });
  });
});

describe('Đường ngắn, bài kiểm tra, thẻ viết lại code', () => {
  const mem = () => { let v: Progress | null = null; return { load: () => v, save: (p: Progress) => { v = structuredClone(p); return true; } }; };
  test('mọi bài trên đường ngắn đều có thật, bài cần trước nằm ngoài đường thì phải được ghi rõ là bỏ qua', async () => {
    const { readFileSync, readdirSync } = await import('node:fs'), { parse } = await import('yaml'), { BO_QUA, DUONG_NGAN } = await import('../../src/data/duong-ngan');
    const needs = new Map(readdirSync('src/content/bai').map((f) => [f.slice(0, -3), (parse(readFileSync(`src/content/bai/${f}`, 'utf8').split(/^---$/m)[1]).needs ?? []) as string[]]));
    for (const id of DUONG_NGAN) expect(needs.has(id), id).toBe(true);
    expect(new Set(DUONG_NGAN).size).toBe(DUONG_NGAN.length);
    const ngoai = new Set(DUONG_NGAN.flatMap((id) => needs.get(id)!.filter((n) => !DUONG_NGAN.includes(n)))); expect([...ngoai].sort()).toEqual([...BO_QUA].sort());
  });
  test('đề kiểm tra: cùng hạt giống thì cùng đề, mỗi bài một câu trước, ưu tiên bài code chưa làm', async () => {
    const { raDe } = await import('../../src/lib/kiemTra');
    const cau = Array.from({ length: 30 }, (_, i) => ({ id: `b${i % 12}/k${i}`, bai: `b${i % 12}`, q: 'q', options: [{ t: 'a', ok: true, why: '' }, { t: 'b', why: '' }, { t: 'c', why: '' }] }));
    const code = Array.from({ length: 6 }, (_, i) => ({ bai: `b${i}`, task: { id: `t${i}` } as never }));
    const de = { bai: [], cau, code }, a = raDe(de, 7, 10, 2, new Set(['t0', 't1', 't2', 't3'])), b = raDe(de, 7, 10, 2, new Set(['t0', 't1', 't2', 't3']));
    expect(a).toEqual(b); expect(new Set(a.cau.map((c) => c.bai)).size).toBe(10); expect(a.code.map((x) => (x.task as { id: string }).id).sort()).toEqual(['t4', 't5']);
    expect(raDe(de, 8, 10, 2).cau.map((c) => c.id)).not.toEqual(a.cau.map((c) => c.id)); expect(raDe(de, 1, 10, 2, new Set(code.map((_, i) => `t${i}`))).code).toHaveLength(2);
  });
  test('đánh dấu đã biết và kết quả kiểm tra: gộp hai máy không mất, đọc lại từ file được', () => {
    let t = Date.UTC(2026, 11, 1); const s = new ProgressStore(mem(), () => ++t), need = { mainTask: 'x', exercises: [], cards: ['a/@code'] };
    s.thi('1', { dung: 9, cau: 10, code: 2, bai: 2, ok: true }); s.thi('1', { dung: 3, cau: 10, code: 0, bai: 2, ok: false }); s.biet(['a']); s.setDuong('ngan');
    expect(s.get().thi!['1']).toMatchObject({ dung: 3, ok: true, lan: 2 }); expect(levelOf(s.get(), 'a', need)).toBe('Practicing');
    const doc = parseProgress(JSON.parse(s.exportText()))!; expect(doc.lessons.a.biet).toBe(s.get().lessons.a.biet); expect(doc.duong).toBe('ngan'); expect(doc.thi).toEqual(s.get().thi);
    const gop = merge(empty(), s.get()); expect(gop.lessons.a.biet).toBeTruthy(); expect(gop.thi!['1'].ok).toBe(true); expect(gop.duong).toBe('ngan');
  });
  test('mức Competent cần viết lại được code sau vài ngày, không chỉ trắc nghiệm', () => {
    let t = Date.UTC(2026, 11, 1); const s = new ProgressStore(mem(), () => ++t), cards = ['a/1', 'a/2', 'a/3', 'a/4', 'a/@code'], need = { mainTask: 'x', exercises: [], cards };
    s.task('a', 'x', { passed: true }); for (const k of cards) s.themThe('a', k.split('/')[1]);
    t += 4 * 86_400_000; for (const k of cards.slice(0, 4)) s.review(k, 'good'); expect(levelOf(s.get(), 'a', need)).toBe('Practicing');
    s.review('a/@code', 'good'); expect(levelOf(s.get(), 'a', need)).toBe('Competent');
  });
});

describe('Đồng bộ qua gist', () => {
  /** GitHub giả, giữ nội dung gist trong bộ nhớ */
  const github = () => {
    const g = { files: {} as Record<string, string>, calls: [] as string[], fail: 0 };
    vi.stubGlobal('fetch', async (url: string, init: RequestInit = {}) => {
      const path = url.replace('https://api.github.com', ''), method = init.method ?? 'GET', json = (x: unknown, status = 200) => new Response(JSON.stringify(x), { status });
      g.calls.push(`${method} ${path}`);
      if (g.fail) return json({}, g.fail);
      if ((init.headers as Record<string, string>).Authorization !== 'Bearer tok') return json({}, 401);
      const show = (id: string) => ({ id, files: { 'tang-duoi.json': { content: g.files[id], truncated: false } } });
      if (method === 'GET' && path.startsWith('/gists?')) return json(Object.keys(g.files).map(show));
      if (method === 'POST') { const b = JSON.parse(String(init.body)); expect(b.public).toBe(false); g.files.g1 = b.files['tang-duoi.json'].content; return json(show('g1'), 201); }
      const id = path.split('/')[2]; if (!(id in g.files)) return json({}, 404);
      if (method === 'PATCH') g.files[id] = JSON.parse(String(init.body)).files['tang-duoi.json'].content;
      return json(show(id));
    });
    return g;
  };
  const machine = (start: number) => { let t = start, text: string | null = null; const local: Record<string, string> = {}; const store = new ProgressStore({ load: () => (text ? parseProgress(JSON.parse(text)) : null), save: (p) => { text = JSON.stringify(p); return true; } }, () => ++t);
    return { store, sync: new Syncer(store, 5), use: () => vi.stubGlobal('localStorage', { getItem: (k: string) => local[k] ?? null, setItem: (k: string, v: string) => { local[k] = v; }, removeItem: (k: string) => { delete local[k]; } }) }; };
  afterEach(() => vi.unstubAllGlobals());
  test('hai máy học khác nhau, nối vào rồi cả hai có đủ', async () => {
    const g = github(), a = machine(1000), b = machine(2000);
    a.store.task('l', 't', { passed: true, attempts: 2 }); b.store.answer('m', 'c', '0', true, true);
    a.use(); await a.sync.connect(' tok '); expect(a.sync.status.state).toBe('ok');
    b.use(); await b.sync.connect('tok'); expect(b.sync.status.state).toBe('ok');
    expect(Object.keys(g.files)).toEqual(['g1']);
    a.use(); await a.sync.now();
    expect(a.store.get()).toEqual(b.store.get());
    expect(a.store.get()).toMatchObject({ lessons: { l: { tasks: { t: { passed: true } } }, m: {} }, cards: { 'm/c': {} } });
    // Không có gì mới thì không ghi
    g.calls.length = 0; await a.sync.now(); expect(g.calls).toEqual(['GET /gists/g1']);
  });
  test('token sai, mất mạng, file hỏng: báo rõ và không mất gì', async () => {
    const g = github(), a = machine(1000); a.use(); a.store.visit('l', 3); const before = a.store.exportText();
    await a.sync.connect('sai'); expect(a.sync.status).toMatchObject({ state: 'error', message: expect.stringContaining('không nhận token') }); expect(readInfo()).toBeNull();
    await a.sync.connect('tok');
    g.files.g1 = '{hỏng'; await a.sync.now(); expect(a.sync.status.message).toContain('Chưa ghi đè'); expect(g.files.g1).toBe('{hỏng');
    g.fail = 403; await a.sync.now(); expect(a.sync.status.message).toContain('quyền Gists');
    vi.stubGlobal('fetch', async () => { throw new TypeError(); }); await a.sync.now(); expect(a.sync.status.message).toContain('Kiểm tra mạng');
    expect(a.store.exportText()).toBe(before);
    a.sync.disconnect(); expect(readInfo()).toBeNull(); expect(a.sync.status.state).toBe('off');
  });
});

describe('Event loop', () => {
  test('gather không lâu hơn chạy lần lượt, và không việc nào chạy cùng lúc trên một luồng', () => {
    const r = rand(7);
    for (let k = 0; k < 500; k++) {
      const w = Array.from({ length: 1 + Math.floor(r() * 5) }, () => 1 + Math.floor(r() * 50)), f = loopFrames(w, true), end = f.at(-1)!;
      expect(end.t).toBeLessThanOrEqual(totalTime(w, false)); expect(end.done).toBe(w.length);
      const run = end.bars.filter((b) => b.kind === 'run').sort((a, b) => a.from - b.from);
      expect(run).toHaveLength(w.length * 2);
      for (let i = 1; i < run.length; i++) expect(run[i].from).toBeGreaterThanOrEqual(run[i - 1].to);
      w.forEach((x, i) => { const wait = end.bars.find((b) => b.task === i && b.kind === 'wait')!; expect(wait.to - wait.from).toBeGreaterThanOrEqual(x); });
      expect(f[0].ask!.options.filter((o) => o.ok).map((o) => o.label)).toEqual([`khoảng ${(end.t / 10).toFixed(1)} giây`]);
    }
  });
});

describe('Sơ đồ bản đồ học', () => {
  const n = (id: string, ...needs: string[]) => ({ id, needs });
  test('bài cần trước luôn nằm trên, không quá ba bài một hàng, bỏ mũi tên thừa', () => {
    const m = layout([n('a'), n('b', 'a'), n('c', 'a', 'b', 'phase-khac'), n('d', 'a'), n('e', 'a'), n('f', 'a')]), row = (id: string) => m.nodes.find((x) => x.id === id)!.row;
    for (const e of m.edges) expect(row(e.from)).toBeLessThan(row(e.to));
    expect(m.edges).not.toContainEqual({ from: 'a', to: 'c' }); expect(m.edges).toHaveLength(5);
    for (let r = 0; r < m.rows; r++) { const xs = m.nodes.filter((x) => x.row === r).map((x) => x.x); expect(xs.length).toBeGreaterThan(0); expect(xs.length).toBeLessThanOrEqual(3); expect(new Set(xs).size).toBe(xs.length); }
  });
  test('cần một bài đứng sau thì báo lỗi', () => expect(() => layout([n('a', 'b'), n('b')])).toThrow('đứng sau'));
  test('soi một bài: mọi bài phải học trước nó và bài nó mở ra, không kéo theo bài khác', () => {
    const { edges } = layout([n('a'), n('b', 'a'), n('c', 'a'), n('d', 'b'), n('e', 'd'), n('f', 'c')]);
    expect([...related(edges, 'd')].sort()).toEqual(['a', 'b', 'd', 'e']);
  });
});

describe('Tin mới', () => {
  const now = Date.UTC(2026, 11, 23), raw = (o: Partial<Raw>): Raw => ({ title: 'New LLM', url: 'https://a.vn/' + Math.random(), time: now - 3600_000, text: '', source: 'x', kind: 'lab', ...o });
  test('đọc được RSS và Atom, bỏ mục thiếu link, giải mã ký tự', () => {
    const rss = '<rss><item><title><![CDATA[A &amp; B]]></title><link>https://a.vn/1</link><pubDate>Tue, 22 Dec 2026 10:00:00 GMT</pubDate><description>&lt;p&gt;Xin &#39;chào&#39;&lt;/p&gt;</description></item><item><title>thiếu link</title></item></rss>';
    expect(parseFeed(rss, 's', 'lab')).toEqual([{ title: 'A & B', url: 'https://a.vn/1', time: Date.UTC(2026, 11, 22, 10), text: "Xin 'chào'", source: 's', kind: 'lab' }]);
    expect(parseFeed('<feed><entry><title type="html">v2</title><link rel="alternate" href="https://b.vn"/><updated>2026-12-22T00:00:00Z</updated></entry></feed>', 's', 'release')[0]).toMatchObject({ title: 'v2', url: 'https://b.vn' });
  });
  test('nhiều nhất 5 tin, không lặp, bỏ tin cũ, bản thử và tin không liên quan', () => {
    const many = Array.from({ length: 30 }, (_, i) => raw({ title: `${['LLM', 'Agent', 'RAG'][i % 3]} số ${i}`, kind: (['lab', 'paper', 'video', 'release'] as const)[i % 4] }));
    const c = choose(many, now, new Set()); expect(c).toHaveLength(5); expect(c.filter((x) => x.kind === 'video').length).toBeLessThanOrEqual(1);
    const seen = raw({}); expect(choose([seen, raw({ time: now - 20 * 86_400_000 }), raw({ title: 'Python 3.16.0a3' }), raw({ title: 'Quarterly results' })], now, new Set([seen.url]))).toEqual([]);
  });
  test.each([['Agentic coding with LLMs', 9], ['A better RAG benchmark', 10], ['Python 3.15.2 is released', 1], ['Attention is all you need', 7], ['Weather today', 0]])('%s thuộc phase %i', (title, n) => expect(phaseOf({ title, text: '' })).toBe(n));
  test('một chủ đề không chiếm quá 2 tin', () => expect(choose(Array.from({ length: 9 }, (_, i) => raw({ title: `Agent số ${i}`, kind: (['lab', 'paper', 'video'] as const)[i % 3] })), now, new Set())).toHaveLength(2));
  test('chỉ nhận câu tiếng Việt gọn từ model', () => { expect(viSentence('"Google công bố một model mới cho robot."')).toBe('Google công bố một model mới cho robot.'); for (const x of ['OK', 'This is an English sentence about agents.', 'Dòng một rất là dài đấy nhé\nDòng hai', '']) expect(viSentence(x)).toBeNull(); });
  test('chạy lại trong ngày thì thay, ngày không có tin thì giữ tin cũ', () => {
    const it = { title: 'a', url: 'https://a.vn', time: 1, source: 's', kind: 'lab' as const, phase: 7, what: '', vi: false };
    let f = addDay(null, '2026-12-22', [it]); f = addDay(f, '2026-12-23', []); expect(f).toMatchObject({ updated: '2026-12-23', days: [{ date: '2026-12-22' }] });
    f = addDay(addDay(f, '2026-12-23', [it]), '2026-12-23', [it, it]); expect(f.days.map((d) => d.items.length)).toEqual([2, 1]);
    expect(parseNews(JSON.parse(JSON.stringify(f)))).toEqual(f); for (const bad of [null, {}, { updated: 'x', days: [{ date: 'y', items: [{ title: 'a', url: 'javascript:alert(1)' }] }] }]) expect(parseNews(bad)).toBeNull();
  });
});

describe('File project', () => {
  test('gom việc liền nhau, bỏ qua dấu trong khối code', () => {
    const b = parseProject('Mở đầu\n\n- [ ] một\n- [ ] hai\n\n```\n- [ ] không tính\n```\n:::file tests/a.py\n- [ ] ba');
    expect(b.map((x) => x.type)).toEqual(['md', 'checks', 'md', 'file', 'checks']); expect(checksOf(b)).toEqual(['một', 'hai', 'ba']); expect(checkId('một')).not.toBe(checkId('hai'));
  });
});

describe('Định dạng bài học', () => {
  const steps = (mid: string) => Array.from({ length: 9 }, (_, i) => `# ${i + 1}. Bước\n> Dẫn\n${i === 0 ? mid : 'chữ'}`).join('\n');
  test('đọc đúng khối và tự thêm bước 10', () => {
    const s = parseSteps(steps(':::hoi a after=x tay\nHỏi?\n- [x] đúng :: vì\n- [ ] sai :: vì\n:::'));
    expect(s).toHaveLength(10); expect(s[0]).toMatchObject({ lead: 'Dẫn', blocks: [{ type: 'hoi', id: 'a', after: 'x', tay: true, q: 'Hỏi?' }] });
  });
  test.each([[':::hoi a\nHỏi?\n- [ ] một :: vì\n- [ ] hai :: vì\n:::', 'đúng 1 đáp án đúng'], [':::hoi a\nHỏi?\n- [x] một\n- [ ] hai :: vì\n:::', 'thiếu " :: "'], [':::lab\n## A', 'chưa đóng'], [':::la\n:::', 'không có khối']])('báo lỗi rõ: %j', (mid, msg) => expect(() => parseSteps(steps(mid))).toThrow(msg));
  test('thiếu bước thì không dựng được', () => expect(() => parseSteps('# 1. A\nchữ')).toThrow('đủ 10 bước'));
});

describe('Đọc code từng dòng', () => {
  const { code, giang } = tachGiang('import os\nx = 1  #: Gán.\ny = 2\n\ndef f(a):\n    b = a\n    return b  #: Trả về.\nprint(f(x))');
  test('ô code sạch, không còn dấu giảng', () => expect(code).not.toContain('#:'));
  test('dòng mở khối mới đi với lời giảng kế tiếp', () => expect(giang.map((g) => [g.tu, g.dong.length, g.moc])).toEqual([[1, 3, 1], [5, 4, 2]]));
  test('mỗi dòng code chỉ nằm trong một nhóm', () => expect(giang.flatMap((g) => g.dong).join('\n')).toBe(code.replace('\n\n', '\n')));
});

describe('Tìm kiếm', () => {
  const e = (kind: Entry['kind'], title: string, sub = '', more = ''): Entry => ({ kind, title, sub, more, href: `/${kind}/${title}` });
  const list = prepare([e('bai', 'Vòng lặp', 'Phase 1: Python', 'for, while'), e('bai', 'Rẽ nhánh với if', 'Phase 1'), e('buoc', 'infinite loop', 'Vòng lặp, bước 4'), e('buoc', 'Ngã ba', 'Rẽ nhánh với if, bước 2'), e('bai', 'Lỗi và exception', 'Phase 1'), e('buoc', 'Lõi', 'Clean code, bước 2'), e('bai', 'Dot product', 'Phase 4'), e('bai', 'Hash table', 'Phase 3', 'different'), e('sach', 'AI Engineering', 'Chip Huyen')]);
  const names = (q: string) => search(list, q).map((h) => h.title);
  test('gõ không dấu, gõ dở, gõ hoa đều ra', () => { for (const q of ['Vòng lặp', 'vong lap', 'VONG', 'vòng lặ']) expect(names(q)[0], q).toBe('Vòng lặp'); });
  test('gõ có dấu thì không lẫn chữ khác dấu', () => { expect(names('lỗi')).toEqual(['Lỗi và exception']); expect(names('loi')).toHaveLength(2); });
  test('chữ ngắn chỉ khớp đầu từ, và tên bài không kéo theo mọi mục trong bài', () => expect(names('if')).toEqual(['Rẽ nhánh với if']));
  test('tên tiếng Việt trong giáo trình ra đúng bài tên tiếng Anh', () => { expect(names('tích vô hướng')).toEqual(['Dot product']); expect(names('bang bam')).toEqual(['Hash table']); expect(names('vòng lặp vô hạn')).toEqual(['infinite loop']); });
  test('thừa một chữ thì vẫn ra chỗ gần nhất, không liên quan thì không bịa', () => { expect(names('chip huyen sach')).toEqual(['AI Engineering']); expect(names('zzz')).toEqual([]); expect(names('  ')).toEqual([]); });
  test('gom theo loại, loại khớp nhất đứng trước', () => expect(group(search(list, 'vong lap')).map((g) => g.kind)).toEqual(['bai']));
  test('tô đúng phần khớp, kể cả khi gõ không dấu', () => { expect(pieces('Vòng lặp này', 'vong la')).toEqual([{ t: 'Vòng', on: true }, { t: ' ', on: false }, { t: 'lặ', on: true }, { t: 'p', on: false }, { t: ' ', on: false }, { t: 'này', on: false }]); expect(pieces('a<b>', 'x').map((p) => p.t).join('')).toBe('a<b>'); });
  test('lấy cụm đáng tìm, bỏ phần trong khối code', () => expect(terms('## Khi nào dừng\nGọi là *infinite loop*, hay **vòng lặp vô hạn**. 2 * 3 * 4\n```\n## không\n```')).toEqual(['Khi nào dừng', 'infinite loop', 'vòng lặp vô hạn']));
});

describe('Hoa văn 12 tầng', () => {
  test('tầng nào cũng có hình và lời giải thích ngắn', () => { expect(HOA_VAN).toHaveLength(PHASES.length); expect(VIEC).toHaveLength(PHASES.length); for (const v of VIEC) expect(v.length, v).toBeLessThanOrEqual(70); for (const h of HOA_VAN) { expect(h.net + (h.dac ?? '')).toMatch(/^M/); expect(ruot(h)).not.toMatch(/NaN|undefined|Infinity/); } });
  test('hoa văn tầng 1 đúng với lệnh thật: stack cao nhất 4 ô, chạy xong thì rỗng', () => { const cot = HOA_VAN[0].dac!.split('z').filter(Boolean).map((b) => Number(b.match(/^M([\d.]+)/)![1])), cao = HOA_VAN[0].chu!.map((c) => cot.filter((x) => Math.abs(x - c.x) < 1).length); expect(cao).toEqual([0, 1, 0, 1, 2, 3, 4, 3, 1, 0, 1, 0]); });
  test('hoa văn tầng 2 đọc ngược lại ra đúng câu gốc', () => {
    const on = new Set(HOA_VAN[1].dac!.split('z').filter(Boolean).map((b) => { const [, x, y] = b.match(/^M([\d.]+) ([\d.]+)/)!; return `${Math.round((+x - 1) / 8)},${Math.round((+y - 2) / 6.6)}`; }));
    const bytes = Array.from({ length: 60 }, (_, i) => Array.from({ length: 8 }, (_, k) => (on.has(`${i},${k}`) ? 1 << (7 - k) : 0)).reduce((a, b) => a + b)); expect(new TextDecoder().decode(new Uint8Array(bytes))).toMatch(/^Máy tính chỉ thấy hai thứ: có điện/);
  });
  test('mặt tấm trong khối 3D: đủ 12 hình, không có tọa độ hỏng, bit đọc ngược lại ra đúng câu gốc', () => {
    expect(MAT).toHaveLength(PHASES.length); for (const h of MAT) { expect(ruotMat(h).length).toBeGreaterThan(300); expect(ruotMat(h)).not.toMatch(/NaN|undefined|Infinity/); }
    const on = new Set(MAT[1].dac!.split('z').filter(Boolean).map((b) => { const [, x, y] = b.match(/^M([\d.]+) ([\d.]+)/)!; return Math.round((+y - 26) / 21.6) * 20 + Math.round((+x - 26) / 21.6); }));
    const bytes = Array.from({ length: 50 }, (_, i) => Array.from({ length: 8 }, (_, k) => (on.has(i * 8 + k) ? 1 << (7 - k) : 0)).reduce((a, b) => a + b)); expect(new TextDecoder().decode(new Uint8Array(bytes))).toMatch(/^Máy tính chỉ thấy hai thứ/);
  });
  test('ma trận attention nhân quả: mỗi hàng cộng lại bằng 1, không token nào nhìn được token phía sau', () => { expect(trongSo).toHaveLength(12); trongSo.forEach((h, i) => { expect(h).toHaveLength(i + 1); expect(h.reduce((a, b) => a + b)).toBeCloseTo(1); }); });
  test('đường gradient descent thật sự đi về đáy, không ra khỏi khung', () => { const ps = [...HOA_VAN[3].net.matchAll(/[ML]([\d.-]+) ([\d.-]+)/g)].map((m) => [+m[1], +m[2]]); for (const [x, y] of ps) { expect(x).toBeGreaterThan(0); expect(x).toBeLessThan(W); expect(y).toBeGreaterThanOrEqual(0); expect(y).toBeLessThanOrEqual(H); } expect(Math.abs(ps.at(-1)![0] - 350)).toBeLessThan(40); });
});

describe('lời giải nào cũng có lời giảng', () => {
  const tep = import.meta.glob('../../src/solutions/*.py', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;
  test('không file nào thiếu', () => expect(Object.entries(tep).filter(([, s]) => !tachGiang(s).giang.length).map(([f]) => f)).toEqual([]));
  test('lời giảng không quá dài để đọc cạnh code', () => expect(Object.entries(tep).flatMap(([f, s]) => tachGiang(s).giang.filter((g) => g.loi.length > 320).map(() => f))).toEqual([]));
});
