import type { BaseFrame } from '../types';
export interface Bar { task: number; from: number; to: number; kind: 'run' | 'wait' }
export interface LoopFrame extends BaseFrame { t: number; bars: Bar[]; state: string[]; done: number }
const NAMES = 'ABCDEF';

/** Mỗi việc: gửi request (tốn chút CPU), chờ mạng, rồi xử lý kết quả. Đơn vị là 0,1 giây. */
export function loopFrames(waits: number[], together: boolean): LoopFrame[] {
  const out: LoopFrame[] = [], bars: Bar[] = [], state = waits.map(() => 'chưa bắt đầu');
  let t = 0, done = 0;
  const add = (say: string, ask?: BaseFrame['ask']) => out.push({ t, say, ask, bars: bars.map((b) => ({ ...b })), state: [...state], done });
  const run = (k: number) => { bars.push({ task: k, from: t, to: t + 1, kind: 'run' }); t += 1; };
  const total = together ? Math.max(...waits.map((w, k) => k + 1 + w)) : waits.reduce((a, w) => a + w + 2, 0);
  const near = [waits.reduce((a, w) => a + w + 2, 0), Math.max(...waits), total + 5].map((x) => `khoảng ${(x / 10).toFixed(1)} giây`);
  const right = `khoảng ${((together ? finish(waits) : total) / 10).toFixed(1)} giây`;
  const wrong = near.filter((x) => x !== right).slice(0, 2);
  add(together ? 'Có một luồng duy nhất. asyncio.gather nhận cả ba việc cùng lúc.' : 'Có một luồng duy nhất. Làm xong hẳn việc này mới sang việc kia.',
    { q: 'Tổng cộng mất bao lâu?', options: [wrong[0], right, wrong[1]].filter(Boolean).map((label) => ({ label, ok: label === right, hint: together ? 'Chưa đúng. Trong lúc việc A chờ mạng, luồng có rảnh để làm việc khác không?' : 'Chưa đúng. Cộng thời gian của cả ba việc.' })) });
  if (!together) {
    waits.forEach((w, k) => {
      state[k] = 'đang gửi'; run(k); add(`Việc ${NAMES[k]} gửi request.`);
      bars.push({ task: k, from: t, to: t + w, kind: 'wait' }); t += w; state[k] = 'chờ mạng'; add(`Cả chương trình đứng yên ${(w / 10).toFixed(1)} giây chờ việc ${NAMES[k]}. Không ai làm gì cả.`);
      run(k); done++; state[k] = 'xong'; add(`Việc ${NAMES[k]} có kết quả. Giờ mới tới lượt việc sau.`);
    });
    add(`Xong hết sau ${(t / 10).toFixed(1)} giây.`);
    return out;
  }
  const back: { k: number; at: number }[] = [];
  waits.forEach((w, k) => {
    state[k] = 'đang gửi'; run(k); bars.push({ task: k, from: t, to: t + w, kind: 'wait' }); back.push({ k, at: t + w }); state[k] = 'chờ mạng';
    add(`Việc ${NAMES[k]} gửi request rồi gặp await. Nó nhường luồng cho event loop.`);
  });
  back.sort((a, b) => a.at - b.at || a.k - b.k);
  for (const { k, at } of back) {
    if (at > t) { t = at; }
    const bar = bars.find((b) => b.task === k && b.kind === 'wait')!; bar.to = t;
    run(k); done++; state[k] = 'xong';
    add(`Mạng trả lời việc ${NAMES[k]}. Event loop gọi nó dậy, chạy tiếp từ sau await.`);
  }
  add(`Xong hết sau ${(t / 10).toFixed(1)} giây, dù vẫn chỉ có một luồng.`);
  return out;
}
function finish(waits: number[]) {
  let t = waits.length;
  for (const at of waits.map((w, k) => k + 1 + w).sort((a, b) => a - b)) t = Math.max(t, at) + 1;
  return t;
}
export const totalTime = (waits: number[], together: boolean) => loopFrames(waits, together).at(-1)!.t;
