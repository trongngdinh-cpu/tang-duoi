import vm from './vm_trace.py?raw';
import mem from './mem_trace.py?raw';
import algo from './algo_trace.py?raw';
import runner from './runner.py?raw';
import soi from './soi.py?raw';

import { modulesIn, packagesIn } from './packages';

export type Job =
  | { kind: 'grade'; code: string; spec: string }
  | { kind: 'run'; code: string; stdin: string }
  | { kind: 'mem'; code: string }
  | { kind: 'algo'; spec: string; texts: string }
  | { kind: 'trace'; code: string };

let ready: Promise<any> | null = null;
const boot = (base: string) => (ready ??= (async () => {
  const { loadPyodide } = await import(/* @vite-ignore */ `${base}pyodide.mjs`);
  const py = await loadPyodide({ indexURL: base });
  py.runPython(vm);
  py.runPython(soi);
  py.runPython(runner);
  // Có hàm trùng tên với vm_trace nên để trong không gian tên riêng
  py.globals.set('mem_ns', py.runPython('{}'));
  py.runPython(mem, { globals: py.globals.get('mem_ns') });
  py.globals.set('algo_ns', py.runPython('{}'));
  py.runPython(algo, { globals: py.globals.get('algo_ns') });
  return py;
})());

self.onmessage = async ({ data }: MessageEvent<{ id: number; base: string; job: Job }>) => {
  const { id, base, job } = data;
  try {
    const py = await boot(base);
    const text0 = JSON.stringify(job).replace(/\\\\n/g, '\n').replace(/\\n/g, '\n'), need = packagesIn(text0);
    if (need.length) {
      await py.loadPackage(need, { messageCallback: () => {}, checkIntegrity: true });
      // Import scikit-learn lần đầu mất vài giây. Làm trước khi bấm giờ, để người học không bị trừ oan
      py.globals.set('_can_nap', py.toPy(modulesIn(text0)));
      py.runPython('import importlib, contextlib\nfor _m in _can_nap:\n    with contextlib.suppress(ImportError):\n        importlib.import_module(_m)');
    }
    // Tính sẵn vì sao code có thể lặp mãi: lúc đã treo thì không hỏi được nữa
    if (job.kind === 'grade' || job.kind === 'run') postMessage({ id, type: 'lap', text: py.globals.get('soi_lap')(job.code) });
    postMessage({ id, type: 'start' });
    const call = (name: string, ...args: unknown[]) => py.globals.get(name)(...args) as string;
    const text =
      job.kind === 'grade' ? call('grade_json', job.code, job.spec, (name: string) => postMessage({ id, type: 'test', name }))
      : job.kind === 'run' ? call('run_json', job.code, job.stdin)
      : job.kind === 'mem' ? (py.globals.get('mem_ns').get('mem_json')(job.code) as string)
      : job.kind === 'algo' ? (py.globals.get('algo_ns').get('algo_json')(job.spec, job.texts) as string)
      : call('trace_json', job.code);
    postMessage({ id, type: 'done', value: JSON.parse(text) });
  } catch (e) {
    postMessage({ id, type: 'fail', message: e instanceof Error ? e.message : String(e) });
  }
};
