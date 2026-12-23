import { useEffect, useRef, useState } from 'react';
import { THE_KE, thieuTu } from '../lib/progress';
import { coY } from '../lib/yChinh';
import { store, useProgress } from '../lib/useProgress';
import { Rich } from './rich';

const MIN = 80, TU = 14;
/** Tự giải thích bằng lời, xong mới được xem các ý cần có để tự chấm. Ý nào chưa thấy trong bài viết thì chưa tick được */
export default function Explain({ lesson, id, q, points, finishes }: { lesson: string; id: string; q: string; points: string[]; finishes?: number }) {
  const saved = useProgress().lessons[lesson]?.answers[id];
  const [text, setText] = useState('');
  const [shown, setShown] = useState(false);
  const [ticks, setTicks] = useState<boolean[]>(points.map(() => false));
  const loaded = useRef(false);
  useEffect(() => { if (saved && !loaded.current) { loaded.current = true; setText(saved.value); } }, [saved]);
  const left = MIN - text.trim().length, tu = thieuTu(text, TU), co = points.map((t) => coY(text, t));
  const reveal = () => { loaded.current = true; setShown(true); store.answer(lesson, id, text, false); };
  const tick = (k: number) => { const n = ticks.map((v, i) => (i === k ? !v : v)); setTicks(n); store.answer(lesson, id, text, n.every(Boolean)); if (finishes && n.filter(Boolean).length * 2 >= n.length) { store.finishStep(lesson, finishes); store.themThe(lesson, THE_KE); } };
  const missing = points.length - ticks.filter(Boolean).length;
  return (
    <section className="explain">
      <label htmlFor={`${id}-text`}><Rich text={q} /></label>
      <textarea id={`${id}-text`} rows={6} value={text} readOnly={shown} onChange={(e) => setText(e.target.value)} />
      {!shown ? (
        <div className="row"><button type="button" className="btn-main" disabled={left > 0 || tu > 0} onClick={reveal}>So với các ý cần có</button>{left > 0 ? <span className="soft">Viết thêm {left} ký tự nữa</span> : tu > 0 && <span className="soft">Viết thành câu có nghĩa, cần thêm {tu} từ khác nhau</span>}</div>
      ) : (
        <div className="rubric">
          <h3>Bài của bạn đã có ý nào?</h3>
          {points.map((t, k) => <label key={t} className={co[k].length ? '' : 'chua-co'}><input type="checkbox" checked={ticks[k]} disabled={!co[k].length} onChange={() => tick(k)} /><span><Rich text={t} /><small>{co[k].length ? `Bạn có nhắc: ${co[k].slice(0, 4).join(', ')}` : 'Chưa thấy ý này trong bài bạn viết.'}</small></span></label>)}
          <p role="status">{missing === 0 ? 'Đủ ý. Vài ngày nữa thẻ ôn sẽ bảo bạn kể lại một lần, không nhìn gì cả.' : `Còn thiếu ${missing} ý. Đọc lại phần đó ở bước 3, rồi bấm Viết lại và thêm bằng lời của bạn.`}</p>
          <button type="button" className="btn-quiet" onClick={() => { setShown(false); setTicks(points.map(() => false)); }}>Viết lại</button>
        </div>
      )}
    </section>
  );
}
