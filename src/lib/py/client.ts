import { packagesIn } from './packages';
import type { Job } from './py.worker';

/** Python chạy trong một luồng riêng. Vòng lặp vô hạn thì tắt luồng đó, trang không bị treo. */
/** Tính cho từng test. Code mẫu của bài có dùng NumPy, scikit-learn thì được lâu hơn, vì điện thoại chạy chậm */
export const TIME_LIMIT = 5000, SAMPLE_LIMIT = 40_000;
export type Status = 'loading' | 'running';
export class TimeoutError extends Error { constructor(public test: string, /** Vì sao code này có thể chạy mãi */ public lap = '') { super('timeout'); } }

let worker: Worker | null = null;
let nextId = 1;
let queue: Promise<unknown> = Promise.resolve();

export function runPython<T>(job: Job, onStatus: (s: Status) => void = () => {}): Promise<T> {
  const next = queue.then(() => run<T>(job, onStatus));
  queue = next.catch(() => {});
  return next;
}

function run<T>(job: Job, onStatus: (s: Status) => void): Promise<T> {
  worker ??= new Worker(new URL('./py.worker.ts', import.meta.url), { type: 'module' });
  const w = worker, id = nextId++;
  const base = new URL(`${import.meta.env.BASE_URL.replace(/\/?$/, '/')}pyodide/`, location.origin).href;
  onStatus('loading');
  return new Promise<T>((resolve, reject) => {
    let timer: ReturnType<typeof setTimeout> | undefined, test = '', lap = '';
    const limit = job.kind === 'run' && packagesIn(job.code).length ? SAMPLE_LIMIT : TIME_LIMIT, wind = () => { clearTimeout(timer); timer = setTimeout(() => { stop(); kill(); reject(new TimeoutError(test, lap)); }, limit); };
    const stop = () => { clearTimeout(timer); w.removeEventListener('message', onMessage); w.removeEventListener('error', onError); };
    const kill = () => { w.terminate(); if (worker === w) worker = null; };
    const onError = (e: Event) => { stop(); kill(); reject(new Error((e as ErrorEvent).message || 'Không tải được Python')); };
    const onMessage = ({ data }: MessageEvent) => {
      if (data.id !== id) return;
      if (data.type === 'lap') lap = data.text;
      else if (data.type === 'start') { onStatus('running'); wind(); }
      else if (data.type === 'test') { test = data.name; wind(); }
      else if (data.type === 'done') { stop(); resolve(data.value as T); }
      else { stop(); kill(); reject(new Error(data.message)); }
    };
    w.addEventListener('message', onMessage);
    w.addEventListener('error', onError);
    w.postMessage({ id, base, job });
  });
}
