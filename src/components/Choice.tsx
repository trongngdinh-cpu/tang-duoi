import { useEffect } from 'react';
import { soLanThu } from '../lib/progress';
import { store, useProgress } from '../lib/useProgress';
import { Rich } from './rich';

interface Props { lesson: string; id: string; q: string; code?: string; options: { t: string; ok?: boolean; why: string }[]; finishes?: number; /** Cần trả lời đủ các câu này thì bước mới xong */ needs?: string[]; /** Câu hỏi có nhắc tới code lời giải: chỉ mở khi đã nộp thử bài này */ after?: string }
/** Câu hỏi chọn đáp án. Chọn rồi mới hiện giải thích, chọn lại được. */
export default function Choice({ lesson, id, q, code, options, finishes, needs, after }: Props) {
  const rec = useProgress().lessons[lesson];
  const answers = rec?.answers ?? {};
  const picked = answers[id] ? Number(answers[id].value) : -1;
  const all = (needs ?? [id]).every((k) => answers[k]);
  useEffect(() => { if (finishes && all) store.finishStep(lesson, finishes); }, [all]);
  if (after && !soLanThu(rec?.tasks[after])) return <p className="locked-box">Câu này nhắc tới code của bài. Nó mở sau khi bạn thử thật một lần ở bước 5.</p>;
  return (
    <fieldset className="choice">
      <legend><Rich text={q} /></legend>
      {code && <pre className="code-static">{code}</pre>}
      <div className="choice-options">
        {options.map((o, k) => (
          <label key={o.t} className={k === picked ? (o.ok ? 'ok' : 'no') : ''}>
            <input type="radio" name={`${lesson}-${id}`} checked={k === picked} onChange={() => store.answer(lesson, id, String(k), !!o.ok, true)} />
            <span><Rich text={o.t} /></span>
          </label>
        ))}
      </div>
      <div role="status">{picked >= 0 && options[picked] && <p className={`why ${options[picked].ok ? 'ok' : 'no'}`}><b>{options[picked].ok ? 'Đúng.' : 'Chưa đúng.'}</b> <Rich text={options[picked].why} /></p>}</div>
    </fieldset>
  );
}
