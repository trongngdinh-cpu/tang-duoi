import { readFileSync, readdirSync } from 'node:fs';
import { beforeAll, describe, expect, test } from 'vitest';
import { loadPyodide } from 'pyodide';
import { choicesOf, parseSteps, type Block } from '../../src/lib/lessonFile';
import { packagesIn } from '../../src/lib/py/packages';
import { TASKS } from '../../src/lib/tasks';
import traces from '../../src/data/traces.json';
import type { Graded, TaskSpec, TestResult } from '../../src/lib/types';
import { pretty } from '../../src/lib/algoTypes';

const file = (p: string) => readFileSync(new URL(`../../src/${p}`, import.meta.url), 'utf8');
let py: any;
beforeAll(async () => { py = await loadPyodide({ packageCacheDir: new URL('../../vendor/pyodide/', import.meta.url).pathname });
  const all = packagesIn(Object.values(TASKS).map((t) => file(`solutions/${t.id}.py`)).join('\n') + lessons.map((l) => JSON.stringify(l.steps).replace(/\\n/g, '\n')).join('\n')); if (all.length) await py.loadPackage(all, { messageCallback: () => {} });
  py.runPython(file('lib/py/vm_trace.py')); py.runPython(file('lib/py/soi.py')); py.runPython(file('lib/py/runner.py')); }, 120000);
const lessons = readdirSync(new URL('../../src/content/bai/', import.meta.url)).filter((f) => f.endsWith('.md')).map((f) => ({ id: f.slice(0, -3), steps: parseSteps(file(`content/bai/${f}`).replace(/^---\n[\s\S]*?\n---\n/, '')) }));
const blocks = <K extends Block['type']>(type: K) => lessons.flatMap((l) => l.steps.flatMap((s) => s.blocks).filter((b): b is Extract<Block, { type: K }> => b.type === type).map((b, i) => ({ name: `${l.id} ${'id' in b ? b.id : 'title' in b ? b.title : i}`, b })));
const grade = (t: TaskSpec, code: string): TestResult[] => JSON.parse(py.globals.get('grade_json')(code, JSON.stringify(t), () => {})).results;
const cham = (t: TaskSpec, code: string): Graded => JSON.parse(py.globals.get('grade_json')(code, JSON.stringify(t), () => {}));
const trace = (s: string) => JSON.parse(py.globals.get('trace_json')(s));
const run = (code: string, stdin: string[] = []) => JSON.parse(py.globals.get('run_json')(code, JSON.stringify(stdin)));

describe('Bài tập', () => {
  test.each(Object.values(TASKS))('$id: lời giải mẫu qua hết test', (t) => {
    const r = grade(t, file(`solutions/${t.id}.py`));
    expect(r.filter((x) => !x.ok)).toEqual([]);
    expect(r).toHaveLength(t.tests.length);
  });
  test.each(Object.values(TASKS))('$id: code ban đầu chưa qua được', (t) => expect(grade(t, t.starter).some((x) => !x.ok)).toBe(true));

  test('tìm lần lượt bị chặn ở dãy một triệu số', () => {
    const r = grade(TASKS['binary-search'], 'def binary_search(a, x):\n    for i in range(len(a)):\n        if a[i] == x:\n            return i\n    return -1');
    expect(r.filter((x) => !x.ok).map((x) => x.name)).toEqual(['Một triệu số']);
  });
  test('lỗi lệch một ô bị phát hiện', () => {
    const r = grade(TASKS['binary-search'], file('solutions/binary-search.py').replace('lo <= hi', 'lo < hi'));
    expect(r.filter((x) => !x.ok).map((x) => x.name)).toContain('Một phần tử');
  });
  test('quên int() thì ra string lặp lại', () => {
    const r = grade(TASKS['gio-hoc'], 'ten = input()\ngio = input()\nngay = int(input())\nprint(f"{ten} học {gio} giờ/ngày, sau {ngay} ngày được {gio * ngay} giờ")');
    expect(r[1]).toMatchObject({ ok: false, got: 'An học 2 giờ/ngày, sau 7 ngày được 2222222 giờ' });
  });
  test('lỗi có số dòng và lời giải thích', () => {
    const [r] = grade(TASKS['binary-search'], 'def binary_search(a, x):\n    return abc');
    expect(r.error).toMatchObject({ type: 'NameError', line: 2 }); expect(r.error!.friendly).not.toBe('');
    expect(grade(TASKS['binary-search'], 'def binary_search(a, x)\n    return 1')[0].error).toMatchObject({ type: 'SyntaxError', line: 1 });
    expect(grade(TASKS['binary-search'], 'def tim(a, x):\n    return 1')[0].error!.message).toContain('binary_search');
    expect(grade(TASKS['gio-hoc'], 'input();input();input();input()')[0].error!.type).toBe('EOFError');
  });
});

describe('Nói đúng chỗ sai', () => {
  const chan = (code: string) => { const r = cham(TASKS['tong-chan'], code); return [r.results.find((x) => x.error)?.error?.friendly ?? '', ...r.meo].join(' '); };
  const than = (t: string) => `def tong_chan(ds):\n    tong = 0\n${t}`;
  test.each([
    ['i++', than('    i = 0\n    while i < len(ds):\n        i++\n    return tong'), '`i += 1`'],
    ['&&', than('    for x in ds:\n        if x > 0 && x % 2 == 0:\n            tong += x\n    return tong'), '`and`'],
    ['else if', than('    for x in ds:\n        if x > 0:\n            pass\n        else if x < 0:\n            pass\n    return tong'), '`elif`'],
    ['khai báo kiểu', 'def tong_chan(ds):\n    int tong = 0\n    return tong', 'không ghi kiểu'],
    ['ngoặc nhọn', than('    for x in ds {\n        tong += x\n    }\n    return tong'), '`{ }`'],
    ['for của C++', than('    for (int i = 0; i < 3; i++):\n        tong += i\n    return tong'), '`for i in range(n):`'],
    ['thiếu hai chấm', than('    for x in ds\n        tong += x\n    return tong'), 'dấu hai chấm'],
    ['gán trong điều kiện', than('    for x in ds:\n        if x % 2 = 0:\n            tong += x\n    return tong'), '`==`'],
    ['quên đóng ngoặc', than('    print((tong\n    return tong'), 'chưa đóng'],
    ['true', 'def tong_chan(ds):\n    a = true\n    return a', '`True`'],
    ['push_back', 'def tong_chan(ds):\n    a = []\n    a.push_back(1)\n    return a', '`append`'],
    ['size', 'def tong_chan(ds):\n    return ds.size()', '`len(...)`'],
    ['gõ sai tên', than('    for x in ds:\n        tonh += x\n    return tong').replace('tonh +=', 'tong = tonh +'), '`tong`'],
    ['lặp qua số', 'def tong_chan(ds):\n    for i in len(ds):\n        pass', '`for i in range(n):`'],
    ['quên gán trước', 'def tong_chan(ds):\n    for x in ds:\n        tong += x\n    return tong', 'trước vòng lặp'],
    ['in thay vì trả về', than('    for x in ds:\n        if x % 2 == 0:\n            tong += x\n    print(tong)'), 'không **trả về**'],
    ['return trong vòng lặp', than('    for x in ds:\n        if x % 2 == 0:\n            tong += x\n            return tong'), '**trong** vòng lặp'],
    ['trả về chữ', than('    for x in ds:\n        if x % 2 == 0:\n            tong += x\n    return str(tong)'), '**chữ**'],
    ['gán kết quả của append', 'def tong_chan(ds):\n    a = []\n    a = a.append(1)\n    return 5', 'sửa list tại chỗ'],
    ['tham số bỏ quên', 'def tong_chan(ds):\n    return 1 + 2', 'chưa được dùng'],
  ])('%s', (_, code, noi) => expect(chan(code)).toContain(noi));
  test('chia lấy phần nguyên và chữ có dấu // trong chuỗi không bị hiểu nhầm là ghi chú kiểu C++', () => { expect(chan('def tong_chan(ds):\n    x = "http://a.vn"\n    return 7 // 2 +')).not.toContain('Ghi chú'); });
  test('vòng lặp mãi: chỉ đúng biến không đổi, biến chỉ đổi trong if, và while True không có lối ra', () => {
    const soi = (c: string) => py.globals.get('soi_lap')(c) as string;
    expect(soi('i = 0\nwhile i < 3:\n    print(i)')).toContain('không có dòng nào đổi'); expect(soi('i = 0\nwhile i < 3:\n    if i % 2 == 0:\n        i += 1')).toContain('bên trong `if`'); expect(soi('while True:\n    x = 1')).toContain('không có `break`');
    expect(soi('i = 0\nwhile i < 3:\n    i += 0')).toContain('ba lượt đầu'); expect(soi('for i in range(9):\n    pass')).toContain('không có `while`');
  });
  test('đề nào có câu không dùng thì máy bắt được, và nộp cho có thì không tính là một lần thử', () => {
    for (const t of Object.values(TASKS)) if (/[Kk]hông dùng (hàm )?`|[Kk]hông dùng (NumPy|scikit|asyncio|dict|class)/.test(t.statement.join(' ')) && !['tim-top-k'].includes(t.id)) expect(t.tests.at(-1), t.id).toHaveProperty('cam');
    const lach: Record<string, string> = { 'merge-sort': 'return sorted(a)', 'luy-thua': 'return a ** n', 'doi-nhi-phan': 'return bin(n)[2:]', 'tu-nhi-phan': 'return int(s, 2)', 'giai-thua': 'import math\n    return math.factorial(n)', 'tong-chan': 'return sum(x for x in ds if x % 2 == 0)' };
    for (const [id, than] of Object.entries(lach)) { const t = TASKS[id], r = cham(t, `${t.starter.split('\n').find((l) => l.startsWith('def '))}\n    ${than}`); expect(r.results.at(-1), id).toMatchObject({ ok: false, luat: true }); }
    expect(cham(TASKS['tong-chan'], 'x = 1').that).toBe(false); expect(cham(TASKS['tong-chan'], 'def tong_chan(ds):\n    return 0').that).toBe(false); expect(cham(TASKS['tong-chan'], than('    for x in ds:\n        tong += x\n    return tong')).that).toBe(true);
  });
});

describe('import file vừa ghi ra', () => {
  test('ghi file rồi import ngay thì lúc nào cũng thấy, kể cả khi vừa tìm hụt trong cùng mili giây', () => {
    const r = run('hong = 0\nfor i in range(1500):\n    try:\n        __import__(f"khong_co_{i}")\n    except ImportError:\n        pass\n    open(f"thu_{i}.py", "w").write("dem = 0")\n    try:\n        __import__(f"thu_{i}")\n    except ImportError:\n        hong += 1\nprint(hong)');
    expect(r).toEqual({ out: '0\n', error: null });
  });
  test('chạy lại lần hai ra đúng như lần đầu, sửa file thì lấy bản mới, module không có thật thì vẫn báo lỗi', () => {
    const code = 'open("may.py", "w").write("dem = 0")\nimport may\nfrom may import dem\nmay.dem = 5\nprint(dem)';
    for (let i = 0; i < 3; i++) expect(run(code)).toEqual({ out: '0\n', error: null });
    expect(run(code.replace('dem = 0', 'dem = 7')).out).toBe('7\n'); expect(run('import khong_co_that').error.type).toBe('ModuleNotFoundError');
  });
});

describe('Vẽ bằng Matplotlib', () => {
  const kich = (b: string) => { const x = Buffer.from(b, 'base64'); expect(x.subarray(1, 4).toString()).toBe('PNG'); return [x.readUInt32BE(16), x.readUInt32BE(20)]; };
  test('plt.show() gửi ảnh PNG ra trang, mỗi hình một ảnh, lần sau không dính hình cũ', () => {
    const r = run('import matplotlib.pyplot as plt\nfor k in (4, 8):\n    fig, ax = plt.subplots(figsize=(k, 3))\n    ax.plot([1, 2], [3, 4])\nplt.show()\nprint("xong", len(plt.get_fignums()))');
    expect(r.error).toBeNull(); expect(r.out).toBe('xong 0\n'); expect(r.anh).toHaveLength(2); expect(kich(r.anh[1])[0]).toBeGreaterThan(kich(r.anh[0])[0] * 1.5);
    expect(run('import matplotlib.pyplot as plt\nprint(len(plt.get_fignums()))')).toEqual({ out: '0\n', error: null });
  });
  test('quên plt.show() thì nhắc, code không vẽ thì không có gì thêm', () => {
    expect(run('import matplotlib.pyplot as plt\nplt.plot([1, 2])').nhac).toContain('plt.show()'); expect(run('print(1)')).toEqual({ out: '1\n', error: null });
  });
  test('chữ có dấu hiện được, không có cảnh báo thiếu chữ', () => { expect(run('import matplotlib.pyplot as plt\nplt.title("Ngữ cảnh ở tầng dưới, đậm nhạt ẵ ộ ữ ỵ Đ")\nplt.show()').out).toBe(''); });
});

describe('Code mẫu trong bài', () => {
  test.each(blocks('chay'))('$name chạy được', ({ b }) => {
    const r = run(b.code);
    expect(r.error).toBeNull(); expect(r.out.trim() || r.anh?.length).toBeTruthy(); expect(r.nhac).toBeUndefined();
  });
  // Đáp án đúng phải khớp với thứ Python thật in ra. Câu có dấu `tay` là câu không hỏi về chữ in ra.
  test.each(blocks('hoi').filter(({ b }) => b.code && !b.tay))('câu hỏi $name: đáp án đúng khớp với Python thật', ({ b }) => {
    const r = run(b.code!), right = b.options.find((o) => o.ok)!.t, flat = (x: string) => x.replace(/`|rồi|,|\s/g, '');
    if (r.error) { expect(right).toMatch(/lỗi|Báo /); const name = right.match(/\w+(Error|Iteration)/)?.[0]; if (name) expect(r.error.type).toBe(name); } else expect(flat(right)).toBe(flat(r.out));
    for (const o of b.options) if (!o.ok && !r.error) expect(flat(o.t)).not.toBe(flat(r.out));
  });
  test('vị trí đáp án đúng không thành mẹo', () => {
    const at = [0, 0, 0]; for (const { b } of blocks('hoi')) if (b.options.length === 3) at[b.options.findIndex((o) => o.ok)]++;
    const n = at[0] + at[1] + at[2]; for (const x of at) expect(x / n, at.join(', ')).toBeGreaterThan(0.24);
  });
  test('mọi bài đều có đủ câu đoán, lỗi hay gặp và câu kiểm tra', () => {
    for (const l of lessons) { const at = (n: number) => choicesOf(l.steps.filter((s) => s.step === n)).length; expect(at(1), l.id).toBeGreaterThan(0); expect(at(7), l.id).toBeGreaterThan(0); expect(at(9), l.id).toBeGreaterThan(0); }
  });
  test('hai câu đoán ở bước 1 đúng như Python thật', () => {
    expect(run('a = 5\nprint(a)\nprint(a + "5")\nprint("xong")')).toMatchObject({ out: '5\n', error: { type: 'TypeError', line: 3 } });
    expect(run('a = 5\nprint(a)\nprint("xong"')).toMatchObject({ out: '', error: { type: 'SyntaxError' } });
  });
  test('các câu ở bước Lỗi hay gặp', () => {
    expect(run('gio = input()\nprint(gio * 2)', ['3']).out).toBe('33\n');
    const bs = file('solutions/binary-search.py');
    expect(run(`${bs.replace('lo <= hi', 'lo < hi')}\nprint(binary_search([7], 7), binary_search([], 7), binary_search([1, 7, 9], 7))`).out).toBe('-1 -1 1\n');
    expect(run(`${bs}\nprint(binary_search([9, 2, 7, 1], 9))`).out).toBe('-1\n');
    expect(run(`${bs.replace('//', '/')}\nbinary_search([1, 2], 1)`).error).toMatchObject({ type: 'TypeError', message: 'list indices must be integers or slices, not float' });
  });
});

describe('Máy ảo minh họa', () => {
  test('chương trình mẫu: chữ in ra và bảng tên khớp với Python thật', () => {
    const programs = [...traces.map((t) => t.source), 'a = 7\nb = 2\nprint(a // b, a % b, a / b)', 'x = "3"\nprint(x * 4)', 'a = -5\nb = abs(a)\nprint(str(b) + "!")', 'print(len("abc"))\nprint(10 - 3 - 2)', 'print(khong_co)'];
    for (const source of programs) {
      const t = trace(source);
      if (t.error) continue;
      const real = run(source), end = t.frames.at(-1);
      expect(end.out).toBe(real.out);
      expect(end.error).toBe(real.error !== null);
      if (real.error) expect(end.say).toContain(real.error.type);
      else expect(end.stack).toEqual([]);
      for (const f of t.frames) if (f.ask) expect(f.ask.options.filter((o: any) => o.ok)).toHaveLength(1);
    }
  });
  test('dữ liệu sinh sẵn còn khớp với compiler đang dùng', () => { for (const t of traces) expect(trace(t.source)).toEqual(t.trace); });
  test('từ chối nhẹ nhàng khi gặp thứ chưa hỗ trợ', () => {
    expect(trace('for i in range(3):\n    print(i)').error).toContain('chưa có range');
    expect(trace('x = 3\nif x:\n    print(x)').error).toContain('sẽ học ở bài sau');
    expect(trace('x = = 3').error).toContain('Compiler dừng ở dòng 1');
    expect(trace('x = input()').error).toContain('input()');
    expect(trace('print("a" * 999999)').error).toContain('quá dài');
    expect(trace('a = "x"\nprint(a + 999999999)').frames.at(-1).error).toBe(true);
  });
});

describe('Minh họa bộ nhớ', () => {
  let ns: any;
  beforeAll(() => { ns = py.runPython('{}'); py.runPython(file('lib/py/mem_trace.py'), { globals: ns }); });
  const mem = (source: string) => JSON.parse(ns.get('mem_json')(source));
  const labs = blocks('lab').flatMap(({ name, b }) => b.programs.map((p) => ({ name: `${name} ${p.name}`, source: p.source })));
  test.each(labs)('$name: chữ in ra khớp với Python thật', ({ source }) => {
    const t = mem(source), real = run(source), end = t.frames.at(-1);
    expect(t.error).toBeNull(); expect(end.out).toBe(real.out); if (real.error) expect(end.say).toContain(real.error.type);
    // Mũi tên nào cũng phải có đích
    for (const f of t.frames) for (const m of JSON.stringify(f).matchAll(/"r": ?(\d+)/g)) expect(f.heap).toHaveProperty(m[1]);
  });
  test('dữ liệu sinh sẵn còn khớp với bài đang viết', () => {
    // Hỏng ở đây nghĩa là đã sửa khối :::lab mà quên chạy npm run gen:traces
    for (const l of lessons) {
      const mine = l.steps.flatMap((s) => s.blocks).filter((b) => b.type === 'lab');
      if (mine.length) expect(JSON.parse(file(`data/mem/${l.id}.json`)).map((x: any) => x.map((p: any) => [p.name, p.source, p.trace.frames.filter((f: any) => f.ask).length])), l.id).toEqual(mine.map((b) => b.programs.map((p) => [p.name, p.source, p.asks.length])));
    }
  });
  test('hai tên chung một list, và đệ quy chồng lên nhau', () => {
    const vars = mem('a = [1]\nb = a\nc = [1]').frames.at(-1).calls[0].vars;
    expect(vars[0][1]).toEqual(vars[1][1]); expect(vars[2][1]).not.toEqual(vars[0][1]);
    expect(Math.max(...mem('def f(n):\n    return 0 if n == 0 else f(n - 1)\nf(3)').frames.map((f: any) => f.calls.length))).toBe(5);
  });
  test('code lạ bị từ chối nhẹ nhàng', () => {
    for (const bad of ['x = = 1', 'input()', 'while True:\n    pass', '\n'.repeat(60) + 'x = 1']) { const t = mem(bad); expect(t.error || t.frames.at(-1).say).toBeTruthy(); }
  });
});

describe('Minh họa thuật toán', () => {
  const all = lessons.flatMap((l) => { const mine = l.steps.flatMap((s) => s.blocks).filter((b) => b.type === 'thuat'); return mine.length ? [{ id: l.id, mine, data: JSON.parse(file(`data/algo/${l.id}.json`)) as any[][] }] : []; });
  test('dữ liệu sinh sẵn còn khớp với bài đang viết', () => { for (const { id, mine, data } of all) expect(data.map((x) => x.map((p) => p.spec)), id).toEqual(mine.map((b) => b.programs)); });
  test('mỗi câu đoán có đúng một đáp án đúng, mỗi bước có lời kể, bước cuối nằm trong code', () => {
    for (const { id, data } of all) for (const p of data.flat()) for (const r of p.runs) {
      expect(r.frames.length, `${id} ${p.spec.name}`).toBeGreaterThan(0);
      for (const f of r.frames) { expect(f.say, id).toMatch(/\S/); expect(f.say, `${id} ${p.spec.name}`).not.toMatch(/[{}]\w*\(|undefined/); expect(f.line).toBeLessThanOrEqual(p.code.length); if (f.ask) { expect(f.ask.options.filter((o: any) => o.ok), id).toHaveLength(1); expect(f.ask.options.length).toBeGreaterThan(1); } }
      // Mỗi hình phải vẽ được ít nhất một lần
      p.spec.views.forEach((v: any, i: number) => { if (r === p.runs[0]) expect(r.frames.some((f: any) => f.views[i]), `${id} ${p.spec.name}: ${v.kind} ${v.expr} không bao giờ vẽ được`).toBe(true); });
    }
  });
  test('chạy lại bằng dữ liệu người học gõ vào ra đúng như bản sinh sẵn', () => {
    const ns = py.runPython('{}'); py.runPython(file('lib/py/algo_trace.py'), { globals: ns });
    for (const { id, data } of all) for (const p of data.flat()) {
      const texts = Object.fromEntries(Object.entries(p.spec.inputs as Record<string, string>).map(([k, v]) => [k, pretty(v)])), r = JSON.parse(ns.get('algo_json')(JSON.stringify(p.spec), JSON.stringify(texts)));
      expect(r.error, `${id} ${p.spec.name}`).toBeNull(); expect(r.frames.length, `${id} ${p.spec.name}`).toBe(p.runs[0].frames.length);
    }
  });
});

describe('asyncio trong trang', () => {
  test('gather chạy xen kẽ thật, và trả về theo thứ tự gọi', () => {
    const r = run('import asyncio, time\nasync def viec(t):\n    await asyncio.sleep(t)\n    print(t)\n    return t\nasync def main():\n    return await asyncio.gather(viec(0.2), viec(0.1))\nt = time.perf_counter()\nprint(asyncio.run(main()))\nprint(time.perf_counter() - t < 0.28)');
    expect(r).toEqual({ out: '0.1\n0.2\n[0.2, 0.1]\nTrue\n', error: null });
  });
});
