import { useEffect, useRef, useState } from 'react';
import { MIN_THINKING, canOpenSolution } from '../lib/progress';
import { TimeoutError, runPython } from '../lib/py/client';
import { TASKS, loadSolution } from '../lib/tasks';
import type { PyError, TestResult } from '../lib/types';
import { store, useTask } from '../lib/useProgress';
import { tachGiang } from '../lib/giang';
import CodeEditor from './CodeEditor';
import DocCode from './DocCode';
import { Rich } from './rich';

const Problem = ({ e }: { e: PyError }) => (
  <div className="problem" role="alert">
    <p><b>{e.type}</b>{e.line ? ` ở dòng ${e.line}` : ''}: <span className="mono">{e.message}</span></p>
    {e.friendly && <p>{e.friendly}</p>}
  </div>
);

/** Đề bài, ô code, bài chấm, gợi ý và lời giải có khóa */
export default function CodeLab({ task: id, finishes }: { task: string; finishes?: number }) {
  const task = TASKS[id];
  const rec = useTask(task.lesson, id);
  const [code, setCode] = useState(task.starter);
  const [thinking, setThinking] = useState('');
  const [trial, setTrial] = useState(task.trial);
  const [busy, setBusy] = useState('');
  const [results, setResults] = useState<TestResult[] | null>(null);
  const [message, setMessage] = useState('');
  const [output, setOutput] = useState<{ out: string; error: PyError | null } | null>(null);
  const [solution, setSolution] = useState('');
  const loaded = useRef(false);
  const save = (change: Parameters<typeof store.task>[2]) => store.task(task.lesson, id, change);

  // Lấy lại code và cách nghĩ đã lưu
  useEffect(() => {
    if (loaded.current || !rec) return;
    loaded.current = true;
    if (rec.code) setCode(rec.code);
    if (rec.thinking) setThinking(rec.thinking);
  }, [rec]);
  // Gõ xong nửa giây thì lưu
  useEffect(() => {
    if (code === (rec?.code || task.starter) && thinking === (rec?.thinking ?? '')) return;
    const t = setTimeout(() => { loaded.current = true; save({ code, thinking }); }, 500);
    return () => clearTimeout(t);
  }, [code, thinking]);

  const status = (s: string) => setBusy(s === 'loading' ? 'Đang tải Python, lần đầu hơi lâu' : 'Đang chạy');
  const attempt = async (work: () => Promise<void>) => {
    setMessage(''); setOutput(null);
    try { await work(); } catch (e) {
      setMessage(e instanceof TimeoutError
        ? `Chạy quá 5 giây chưa xong${e.test ? ` ở test "${e.test}"` : ''}. Khả năng cao là vòng lặp không bao giờ dừng: sau mỗi vòng, vùng tìm có chắc chắn nhỏ đi không?`
        : 'Không tải được Python. Kiểm tra mạng rồi thử lại.');
    }
    setBusy('');
  };
  const submit = () => attempt(async () => {
    if (code.trim() === task.starter.trim() || !code.trim()) { setMessage('Bạn chưa viết gì thêm. Viết thử vài dòng rồi nộp, sai cũng được.'); return; }
    setResults(null);
    save({ attempts: (rec?.attempts ?? 0) + 1, code, thinking });
    const { results: r } = await runPython<{ results: TestResult[] }>({ kind: 'grade', code, spec: JSON.stringify(task) }, status);
    setResults(r);
    if (r.every((x) => x.ok)) { save({ passed: true }); if (finishes) store.finishStep(task.lesson, finishes); }
  });
  const run = () => attempt(async () => {
    const job = task.mode === 'script' ? { code, stdin: trial.split('\n') } : { code: `${code}\nprint(${trial})`, stdin: [] };
    setOutput(await runPython({ kind: 'run', code: job.code, stdin: JSON.stringify(job.stdin) }, status));
  });

  const hints = rec?.hints ?? 0, enough = thinking.trim().length >= MIN_THINKING;
  const open = canOpenSolution(rec && { ...rec, thinking });
  const failed = results?.filter((r) => !r.ok) ?? [];
  const firstError = failed.find((r) => r.error)?.error;
  const passed = !!results && failed.length === 0;

  return (
    <div className="codelab">
      <div className="codelab-main">
        {task.statement.map((s) => <p key={s}><Rich text={s} /></p>)}
        {task.example && (
          <div className="example"><div><span>{task.mode === 'script' ? 'Nhập vào' : 'Gọi'}</span><pre>{task.example.input}</pre></div><div><span>{task.mode === 'script' ? 'In ra' : 'Trả về'}</span><pre>{task.example.output}</pre></div></div>
        )}
        <section className="code-box" aria-label={`Ô code: ${task.title}`}>
          <header><span className="mono">{task.file}</span><span>{rec?.attempts ? `Đã nộp ${rec.attempts} lần` : 'Chưa nộp lần nào'}</span></header>
          <CodeEditor value={code} onChange={setCode} label={`Code Python cho bài ${task.title}`} rows={task.mode === 'script' ? 7 : 11} />
          <div className="code-actions">
            <button type="button" className="btn-hot" disabled={!!busy} onClick={submit}>Nộp bài</button>
            <button type="button" className="btn-line" disabled={!!busy} onClick={run}>Chạy thử</button>
            <span role="status">{busy}</span>
          </div>
          <div className="trial">
            <label htmlFor={`${id}-trial`}>{task.mode === 'script' ? 'Chạy thử với các dòng nhập này' : 'Chạy thử lời gọi này'}</label>
            <textarea id={`${id}-trial`} className="mono" rows={task.mode === 'script' ? trial.split('\n').length : 1} spellCheck={false} value={trial} onChange={(e) => setTrial(e.target.value)} />
            {output && <pre className="out" aria-label="Kết quả chạy thử">{output.out || (output.error ? '' : 'Không in ra gì.')}</pre>}
            {output?.error && <Problem e={output.error} />}
          </div>
        </section>
        <p className="tiny">Đang gõ trong ô code mà muốn dùng phím Tab để ra ngoài thì nhấn Esc trước.</p>

        {message && <p className="notice bad" role="alert">{message}</p>}
        {passed && <p className="notice good" role="status">Qua hết {results.length} test. Giờ thử giải thích lại bằng lời, không nhìn code.</p>}
        {firstError && <Problem e={firstError} />}

        <h2>Test case</h2>
        <div className="scroll"><table className="tests">
          <thead><tr><th>Kiểm tra gì</th><th>Đầu vào</th><th>Phải ra</th><th>Kết quả</th></tr></thead>
          <tbody>{task.tests.map((t) => {
            const r = results?.find((x) => x.name === t.name);
            return <tr key={t.name}><td>{t.name}</td><td className="mono">{t.show[0]}</td><td className="mono">{t.show[1]}</td>
              <td className={r ? (r.ok ? 'ok' : 'no') : ''}>{!r ? 'chưa chạy' : r.ok ? 'đúng' : <>sai<br /><span className="got">{r.got}</span></>}</td></tr>;
          })}</tbody>
        </table></div>
      </div>

      <div className="codelab-side">
        <section>
          <label className="h2" htmlFor={`${id}-think`}>Cách nghĩ của bạn</label>
          <p id={`${id}-think-note`} className="soft">Viết như đang giảng cho bạn cùng lớp. Sai cũng được.</p>
          <textarea id={`${id}-think`} aria-describedby={`${id}-think-note`} rows={5} value={thinking} onChange={(e) => setThinking(e.target.value)} />
        </section>
        <section>
          <h2>Gợi ý</h2>
          <p className="soft">Thử ít nhất 5 phút rồi mới mở cái tiếp theo.</p>
          <ol className="hints">{task.hints.map((h, k) => (
            <li key={h}><div><strong>Gợi ý {k + 1}</strong>{k >= hints && <button type="button" className="btn-quiet" disabled={k > hints} onClick={() => save({ hints: k + 1 })}>Mở<span className="sr"> gợi ý {k + 1}</span></button>}</div>{k < hints && <p><Rich text={h} /></p>}</li>
          ))}</ol>
        </section>
        <section className="gate">
          <h2>{open ? 'Lời giải đã mở khóa' : 'Lời giải đang khóa'}</h2>
          <p><span>Nộp ít nhất một lần thử</span><b className={rec?.attempts ? 'ok' : 'no'}>{rec?.attempts ? 'xong' : 'chưa'}</b></p>
          <p><span>Viết cách nghĩ, từ {MIN_THINKING} ký tự</span><b className={enough ? 'ok' : 'no'}>{enough ? 'xong' : `còn ${MIN_THINKING - thinking.trim().length}`}</b></p>
          {!solution && <button type="button" className="btn-main" disabled={!open} onClick={async () => { setSolution(await loadSolution(id)); save({ opened: true, thinking }); }}>Xem lời giải</button>}
          {solution && <><pre className="solution">{tachGiang(solution.trimEnd()).code}</pre>{tachGiang(solution.trimEnd()).giang.length > 0 && <DocCode giang={tachGiang(solution.trimEnd()).giang} />}<p className="soft">So từng dòng với code của bạn. Chỗ nào khác, tự hỏi khác đó có làm kết quả khác không.</p></>}
        </section>
      </div>
    </div>
  );
}
