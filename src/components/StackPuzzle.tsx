import { useState } from 'react';
import { checkPuzzle, type Op, type PuzzleResult } from '../lib/algos/stackPuzzle';
import { store, useTask } from '../lib/useProgress';

const START: Op[] = [
  { op: 'BINARY_OP', arg: '+' }, { op: 'LOAD_SMALL_INT', arg: '2', val: 2 }, { op: 'STORE_NAME', arg: 'y' },
  { op: 'LOAD_NAME', arg: 'x' }, { op: 'BINARY_OP', arg: '*' }, { op: 'LOAD_SMALL_INT', arg: '1', val: 1 },
];
const label = (o: Op) => `${o.op} ${o.arg}`;

export default function StackPuzzle({ lesson }: { lesson: string }) {
  const [ops, setOps] = useState(START);
  const [result, setResult] = useState<PuzzleResult | null>(null);
  const rec = useTask(lesson, 'xep-bytecode');
  const move = (i: number, d: number) => { const n = [...ops]; [n[i], n[i + d]] = [n[i + d], n[i]]; setOps(n); setResult(null); };
  const check = () => {
    const r = checkPuzzle(ops, (x) => x * 2 + 1);
    setResult(r);
    store.task(lesson, 'xep-bytecode', { attempts: (rec?.attempts ?? 0) + 1, passed: r.ok || !!rec?.passed });
  };
  return (
    <div className="puzzle">
      <p>Bạn làm compiler. Xếp 6 lệnh dưới đây để máy ảo chạy đúng dòng <code>y = x * 2 + 1</code>. Bài chấm đem thứ tự của bạn đi chạy thật với 4 giá trị <code>x</code>, nên có thể có nhiều đáp án đúng.</p>
      <ol>{ops.map((o, i) => (
        <li key={label(o)}><span className="mono">{label(o)}</span>
          <button type="button" className="btn-line slim" disabled={i === 0} aria-label={`Đưa ${label(o)} lên`} onClick={() => move(i, -1)}>Lên</button>
          <button type="button" className="btn-line slim" disabled={i === ops.length - 1} aria-label={`Đưa ${label(o)} xuống`} onClick={() => move(i, 1)}>Xuống</button></li>
      ))}</ol>
      <button type="button" className="btn-main" onClick={check}>Chạy thứ tự này</button>
      <p className={`notice ${result ? (result.ok ? 'good' : 'bad') : 'none'}`} role="status">{result?.message}</p>
    </div>
  );
}
