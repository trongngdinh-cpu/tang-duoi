// Sinh sẵn danh sách bước cho mọi chương trình mẫu, bằng Python thật (Pyodide).
//   src/data/traces.json       máy ảo bytecode
//   src/data/mem/<bài>.json    minh họa bộ nhớ, lấy từ các khối :::lab trong bài
import { mkdir, readFile, readdir, writeFile } from 'node:fs/promises';
import { loadPyodide } from 'pyodide';
import { parseSteps } from '../src/lib/lessonFile.ts';
const at = (p) => new URL(`../src/${p}`, import.meta.url), read = (p) => readFile(at(p), 'utf8');
const py = await loadPyodide();
py.runPython(await read('lib/py/vm_trace.py'));
const mem = await read('lib/py/mem_trace.py');
const trace = py.globals.get('trace_json');
const out = JSON.parse(await read('data/programs.json')).map((p) => ({ ...p, trace: JSON.parse(trace(p.source)) }));
for (const p of out) if (p.trace.error) throw new Error(`${p.name}: ${p.trace.error}`);
await writeFile(at('data/traces.json'), JSON.stringify(out));

await mkdir(at('data/mem/'), { recursive: true });
let programs = 0, steps = 0;
for (const f of (await readdir(at('content/bai/'))).filter((x) => x.endsWith('.md'))) {
  const id = f.slice(0, -3), labs = parseSteps((await read(`content/bai/${f}`)).replace(/^---\n[\s\S]*?\n---\n/, '')).flatMap((s) => s.blocks).filter((b) => b.type === 'lab');
  if (!labs.length) continue;
  const data = labs.map((l) => l.programs.map((p) => {
    // Mỗi chương trình chạy trong một không gian tên mới để số thứ tự object luôn bắt đầu từ 1
    const ns = py.runPython('{}');
    ns.set('src', mem); py.runPython('exec(src, globals())', { globals: ns });
    const t = JSON.parse(ns.get('mem_json')(p.source, JSON.stringify(p.asks)));
    if (t.error) throw new Error(`${id}, ${p.name}: ${t.error}`);
    if (t.frames.filter((x) => x.ask).length !== p.asks.length) throw new Error(`${id}, ${p.name}: có câu đoán đặt ở dòng không bao giờ chạy tới`);
    for (const x of t.frames) if (x.ask && x.ask.options.length < 2) throw new Error(`${id}, ${p.name}: câu đoán không còn đáp án sai nào`);
    programs++; steps += t.frames.length;
    return { name: p.name, source: p.source, trace: t };
  }));
  await writeFile(at(`data/mem/${id}.json`), JSON.stringify(data));
}
console.log(`${out.length} chương trình bytecode, ${programs} chương trình bộ nhớ, ${steps} bước`);
