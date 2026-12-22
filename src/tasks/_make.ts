import type { TaskSpec, TestCase } from '../lib/types';
type Level = TaskSpec['level'];
/** Test dạng [tên, đối số, kết quả] hoặc [tên, chữ hiện ở cột đầu vào, chữ hiện ở cột phải ra, đoạn Python kiểm tra] */
export type T = [string, string, string] | [string, string, string, string];
interface Extra { example?: [string, string]; starter?: string; trial?: string; file?: string }

/** Bài viết hàm hoặc class. `sig` là phần đầu hàm, ví dụ "dem(a, x)" */
export function fn(id: string, title: string, level: Level, sig: string, statement: string[], tests: T[], hints: [string, string, string], x: Extra = {}): Omit<TaskSpec, 'lesson'> {
  const entry = sig.split('(')[0].trim(), first = tests.find((t) => t.length === 3);
  return {
    id, title, level, mode: 'function', entry, statement, hints, file: x.file ?? `${entry.toLowerCase()}.py`,
    ...(x.example ? { example: { input: x.example[0], output: x.example[1] } } : first && { example: { input: `${entry}(${first[1]})`, output: first[2] } }),
    starter: x.starter ?? `def ${sig}:\n    ...\n`,
    trial: x.trial ?? (first ? `${entry}(${first[1]})` : `${entry}`),
    tests: tests.map((t): TestCase => (t.length === 3 ? { name: t[0], show: [t[1] || 'không có gì', t[2]], args: t[1], expect: t[2] } : { name: t[0], show: [t[1], t[2]], check: t[3] })),
  };
}
/** Bài viết cả chương trình, đọc input() và in ra. Kết quả nhiều dòng thì so tất cả các dòng */
export function script(id: string, title: string, level: Level, file: string, statement: string[], tests: [string, string, string][], hints: [string, string, string], starter = ''): Omit<TaskSpec, 'lesson'> {
  return {
    id, title, level, mode: 'script', file, statement, hints, starter, example: { input: tests[0][1], output: tests[0][2] }, trial: tests[0][1],
    tests: tests.map(([name, input, expect]): TestCase => ({ name, show: [input.split('\n').join(', ') || 'không nhập gì', expect.split('\n').join(' ⏎ ')], stdin: input.split('\n'), expect })),
  };
}
export const lesson = (id: string, tasks: Omit<TaskSpec, 'lesson'>[]): TaskSpec[] => tasks.map((t) => ({ ...t, lesson: id }));
/** Test ngẫu nhiên: `args` là biểu thức Python cho ra tuple đối số (dùng r), `want` là cách làm chậm mà chắc, đọc đối số từ x */
export const rnd = (args: string, want: string, times = 300, pre = ''): T => [`${times} bộ dữ liệu ngẫu nhiên`, 'so với cách làm chậm mà chắc', 'khớp nhau',
  `import random, copy\n${pre}r = random.Random(11)\nfor _ in range(${times}):\n    x = ${args}\n    got, want = fn(*copy.deepcopy(x)), ${want}\n    assert got == want, f"{str(x)[1:-1].rstrip(',')}: ra {got}, đúng là {want}"`];
/** Test dữ liệu lớn: `code` phải gán got và want. Cách làm chậm sẽ quá 5 giây và bị dừng */
export const big = (name: string, show: string, code: string): T => [name, show, 'xong trong 5 giây', `${code}\nassert got == want, f"ra {got}, đúng là {want}"`];
