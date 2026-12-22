import { useEffect, useRef, useState } from 'react';
import { store, useProgress } from '../lib/useProgress';
import { Rich } from './rich';

const MIN = 80;
/** Tự giải thích bằng lời, xong mới được xem các ý cần có để tự chấm */
export default function Explain({ lesson, id, q, points, finishes }: { lesson: string; id: string; q: string; points: string[]; finishes?: number }) {
  const saved = useProgress().lessons[lesson]?.answers[id];
  const [text, setText] = useState('');
  const [shown, setShown] = useState(false);
  const [ticks, setTicks] = useState<boolean[]>(points.map(() => false));
  const loaded = useRef(false);
  useEffect(() => { if (saved && !loaded.current) { loaded.current = true; setText(saved.value); } }, [saved]);
  const left = MIN - text.trim().length;
  const reveal = () => { loaded.current = true; setShown(true); store.answer(lesson, id, text, false); if (finishes) store.finishStep(lesson, finishes); };
  const tick = (k: number) => { const n = ticks.map((v, i) => (i === k ? !v : v)); setTicks(n); store.answer(lesson, id, text, n.every(Boolean)); };
  const missing = points.length - ticks.filter(Boolean).length;
  return (
    <section className="explain">
      <label htmlFor={`${id}-text`}><Rich text={q} /></label>
      <textarea id={`${id}-text`} rows={6} value={text} readOnly={shown} onChange={(e) => setText(e.target.value)} />
      {!shown ? (
        <div className="row"><button type="button" className="btn-main" disabled={left > 0} onClick={reveal}>So với các ý cần có</button>{left > 0 && <span className="soft">Viết thêm {left} ký tự nữa</span>}</div>
      ) : (
        <div className="rubric">
          <h3>Bài của bạn đã có ý nào?</h3>
          {points.map((t, k) => <label key={t}><input type="checkbox" checked={ticks[k]} onChange={() => tick(k)} /><span><Rich text={t} /></span></label>)}
          <p role="status">{missing === 0 ? 'Đủ ý. Mai thử nói lại một lần, không nhìn gì cả.' : `Còn thiếu ${missing} ý. Đọc lại phần đó ở bước 4, rồi viết lại từ đầu.`}</p>
          <button type="button" className="btn-quiet" onClick={() => { setShown(false); setTicks(points.map(() => false)); }}>Viết lại</button>
        </div>
      )}
    </section>
  );
}
