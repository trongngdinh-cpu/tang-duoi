import { useEffect, useRef, useState } from 'react';
import { MIN_THINKING, THE_CODE, TU_NGHI, canOpenSolution, duocVietLai, soLanThu, thieuTu } from '../lib/progress';
import { khungSuon } from '../lib/khung';
import { chiaDe, tachY } from '../lib/de';
import { TimeoutError, runPython } from '../lib/py/client';
import { loadSolution } from '../lib/solutions';
import type { Graded, PyError, RunResult, TaskSpec, TestResult } from '../lib/types';
import { store, useTask } from '../lib/useProgress';
import { tachGiang } from '../lib/giang';
import CodeEditor from './CodeEditor';
import DocCode from './DocCode';
import HinhVe from './HinhVe';
import { Rich } from './rich';

const Problem = ({ e }: { e: PyError }) => (
  <div className="problem" role="alert">
    <p><b>{e.type}</b>{e.line ? ` ở dòng ${e.line}` : ''}: <span className="mono">{e.message}</span></p>
    {e.friendly && <p>{e.friendly}</p>}
  </div>
);

/** Đề dài thì câu đầu là việc phải làm, các đoạn sau là luật, đánh số để đối chiếu từng cái */
const De = ({ task }: { task: TaskSpec }) => {
  const { dau, luat } = chiaDe(task.statement);
  return (
    <>{dau.map((s) => <p key={s}><Rich text={s} /></p>)}
      {luat.length > 0 && <ol className="luat">{luat.map(tachY).map((l) => <li key={l.dau + l.y[0]}><Rich text={l.dau} />{l.y.length > 0 && <ul>{l.y.map((t) => <li key={t}><Rich text={t} /></li>)}</ul>}</li>)}</ol>}
      {(task.dong ?? 0) >= 18 && <p className="cach-lam"><b>Bài dài, đừng viết hết một lượt.</b> Lời giải mẫu khoảng {task.dong} dòng. Viết vừa đủ cho test "{task.tests[0].name}" qua, nộp, rồi mới tới test kế.</p>}</>
  );
};

/** Đề bài, ô code, bài chấm, gợi ý và lời giải có khóa. `onDone` dùng khi bài nằm trong trang ôn hoặc bài kiểm tra: không gợi ý, không lời giải */
export default function CodeLab({ task, finishes, onDone }: { task: TaskSpec; finishes?: number; onDone?: (ok: boolean, code: string) => void }) {
  const id = task.id, thi = !!onDone;
  const rec = useTask(task.lesson, id);
  const [code, setCode] = useState(task.starter);
  const [thinking, setThinking] = useState('');
  const [trial, setTrial] = useState(task.trial);
  const [busy, setBusy] = useState('');
  const [results, setResults] = useState<TestResult[] | null>(null);
  const [message, setMessage] = useState('');
  /** Lời nhắc dựa vào đúng chỗ sai của lần nộp này */
  const [meo, setMeo] = useState<string[]>([]);
  const [output, setOutput] = useState<RunResult | null>(null);
  const [solution, setSolution] = useState('');
  const [khung, setKhung] = useState('');
  /** Đang viết lại từ ô trống sau khi đã xem lời giải hôm trước */
  const [lai, setLai] = useState(false);
  /** Code vừa bị xóa khi bấm Viết lại từ đầu, để lấy lại được */
  const [old, setOld] = useState('');
  const loaded = useRef(thi), result = useRef<HTMLDivElement>(null), lanTruoc = useRef('');
  const save = (change: Parameters<typeof store.task>[2]) => { if (!thi) store.task(task.lesson, id, change); };

  // Lấy lại code và cách nghĩ đã lưu
  useEffect(() => {
    if (loaded.current || !rec) return;
    loaded.current = true;
    if (rec.code) setCode(rec.code);
    if (rec.thinking) setThinking(rec.thinking);
  }, [rec]);
  // Gõ xong nửa giây thì lưu
  useEffect(() => {
    if (thi || code === (rec?.code || task.starter) && thinking === (rec?.thinking ?? '')) return;
    const t = setTimeout(() => { loaded.current = true; save({ code, thinking }); }, 500);
    return () => clearTimeout(t);
  }, [code, thinking]);

  const status = (s: string) => setBusy(s === 'loading' ? 'Đang tải Python, lần đầu hơi lâu' : 'Đang chạy');
  const attempt = async (work: () => Promise<void>) => {
    setMessage(''); setOutput(null); setMeo([]);
    try { await work(); } catch (e) {
      if (e instanceof TimeoutError) { setMessage(`Chạy quá 5 giây chưa xong${e.test ? ` ở test "${e.test}"` : ''}.`); setMeo(e.lap ? [e.lap] : []); }
      else setMessage('Không tải được Python. Kiểm tra mạng rồi thử lại.');
    }
    setBusy('');
  };
  const submit = () => attempt(async () => {
    if (code.trim() === task.starter.trim() || !code.trim()) { setMessage('Bạn chưa viết gì thêm. Viết thử vài dòng rồi nộp, sai cũng được.'); return; }
    setResults(null);
    const thu = soLanThu(rec), moi = code.trim() !== lanTruoc.current;
    save({ attempts: (rec?.attempts ?? 0) + 1, tries: thu, code, thinking });
    let g: Graded;
    // Code chạy mãi vẫn là một lần thử thật
    try { g = await runPython<Graded>({ kind: 'grade', code, spec: JSON.stringify(task) }, status); } catch (e) { if (e instanceof TimeoutError && moi) { lanTruoc.current = code.trim(); save({ tries: thu + 1 }); } throw e; }
    const r = g.results, ok = r.every((x) => x.ok);
    setResults(r); setMeo(ok ? [] : g.meo);
    if (g.that && moi) { lanTruoc.current = code.trim(); save({ tries: thu + 1 }); }
    if (!ok && !g.that) setMessage('Lần này chưa có gì để chấm nên không tính là một lần thử.');
    if (thi) { onDone(ok, code); return; }
    if (!ok) return;
    if (rec?.opened && !lai) save({ chep: true }); else { save({ passed: true, opened: false, chep: false }); setLai(false); }
    if (finishes) { store.finishStep(task.lesson, finishes); if (!rec?.opened || lai) store.themThe(task.lesson, THE_CODE); }
  });
  const run = () => attempt(async () => {
    const job = task.mode === 'script' ? { code, stdin: trial.split('\n') } : { code: `${code}\nprint(${trial})${/\bmatplotlib\b/.test(code) ? '\nimport matplotlib.pyplot as _ve\n_ve.show()' : ''}`, stdin: [] };
    setOutput(await runPython({ kind: 'run', code: job.code, stdin: JSON.stringify(job.stdin) }, status));
  });

  useEffect(() => { if (passed && finishes) window.dispatchEvent(new Event('tang-duoi:qua')); }, [results]);
  // Kết quả nằm dưới mép màn hình thì cuộn vừa đủ để thấy
  useEffect(() => { if (message || results) result.current?.scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }, [message, results]);

  const hints = rec?.hints ?? 0, conKyTu = MIN_THINKING - thinking.trim().length, conTu = thieuTu(thinking, TU_NGHI), enough = conKyTu <= 0 && !conTu, thu = soLanThu(rec);
  const open = canOpenSolution(rec && { ...rec, thinking });
  const failed = results?.filter((r) => !r.ok) ?? [];
  const firstError = failed.find((r) => r.error)?.error;
  const passed = !!results && failed.length === 0, qua = results?.filter((r) => r.ok).length ?? 0;
  const hen = !thi && !!rec?.opened && !lai, denHen = hen && duocVietLai(rec!, Date.now());
  const vietLai = () => { setLai(true); setSolution(''); setKhung(''); setResults(null); setMessage(''); setMeo([]); setCode(task.starter); save({ code: task.starter }); };

  return (
    <div className="codelab">
      <div className="codelab-main">
        <De task={task} />
        {task.example && (
          <div className="example"><div><span>{task.mode === 'script' ? 'Nhập vào' : 'Gọi'}</span><pre>{task.example.input}</pre></div><div><span>{task.mode === 'script' ? 'In ra' : 'Trả về'}</span><pre>{task.example.output}</pre></div></div>
        )}
        {hen && <div className="hen"><p>{denHen ? 'Hôm trước bạn đã xem lời giải bài này. Giờ viết lại từ ô trống, qua hết test thì bài mới được tính.' : 'Bạn đã xem lời giải. Cứ sửa và chạy cho hiểu, nhưng bài chỉ được tính khi bạn tự viết lại từ ô trống vào ngày mai.'}</p>{denHen && <button type="button" className="btn-main" onClick={vietLai}>Viết lại từ ô trống</button>}</div>}
        <section className="code-box" aria-label={`Ô code: ${task.title}`}>
          <header><span className="mono">{task.file}</span>
            {old ? <button type="button" className="btn-chu" onClick={() => { setCode(old); setOld(''); }}>Lấy lại code vừa xóa</button>
              : code.trim() !== task.starter.trim() && <button type="button" className="btn-chu" onClick={() => { setOld(code); setCode(task.starter); setResults(null); setMessage(''); }}>Viết lại từ đầu</button>}
            {!thi && <span>{rec?.attempts ? `Đã nộp ${rec.attempts} lần` : 'Chưa nộp lần nào'}</span>}</header>
          <CodeEditor value={code} onChange={(v) => { setCode(v); if (old && v !== task.starter && v !== old) setOld(''); }} onSubmit={() => !busy && submit()} label={`Code Python cho bài ${task.title}`} rows={task.mode === 'script' ? 7 : 11} />
          <div className="code-actions">
            <button type="button" className="btn-hot" disabled={!!busy} onClick={submit}>Nộp bài</button>
            <button type="button" className="btn-line" disabled={!!busy} onClick={run}>Chạy thử</button>
            <span role="status">{busy}</span>
          </div>
          {(message || results) && <div className="ket-qua" data-ok={passed} ref={result}>
            {message && <p role="alert">{message}</p>}
            {passed && <p role="status"><b>Qua hết {results.length} test.</b> {hen ? 'Nhưng bạn vừa xem lời giải nên chưa tính. Mai quay lại viết từ ô trống, trang Tiến độ sẽ nhắc.' : 'Giờ thử giải thích lại bằng lời, không nhìn code.'}</p>}
            {failed.length > 0 && <p role="status"><b>{qua === 0 ? `Cả ${failed.length} test đều sai.` : `Qua ${qua} trong ${results!.length} test.`}</b> {!firstError && <>Làm cho qua "{failed[0].name}" trước. </>}<a href={`#${id}-test`}>Xem bảng test</a></p>}
            {firstError && <Problem e={firstError} />}
            {meo.length > 0 && <ul className="meo">{meo.map((m) => <li key={m}><Rich text={m} /></li>)}</ul>}
          </div>}
          <div className="trial">
            <label htmlFor={`${id}-trial`}>{task.mode === 'script' ? 'Chạy thử với các dòng nhập này' : 'Chạy thử lời gọi này'}</label>
            <textarea id={`${id}-trial`} className="mono" rows={task.mode === 'script' ? trial.split('\n').length : 1} spellCheck={false} value={trial} onChange={(e) => setTrial(e.target.value)} />
            {output && <pre className="out" aria-label="Kết quả chạy thử">{output.out || (output.error ? '' : 'Không in ra gì.')}</pre>}
            {output && <HinhVe res={output} />}
            {output?.error && <Problem e={output.error} />}
          </div>
        </section>
        <p className="tiny co-phim">Nhấn <kbd>Ctrl</kbd> <kbd>Enter</kbd> để nộp, máy Mac là <kbd>Cmd</kbd> <kbd>Enter</kbd>. Muốn dùng phím Tab để ra khỏi ô code thì nhấn <kbd>Esc</kbd> trước.</p>

        <h2 id={`${id}-test`}>Test case</h2>
        <div className="scroll"><table className="tests">
          <thead><tr><th>Kiểm tra gì</th><th>Đầu vào</th><th>Phải ra</th><th>Kết quả</th></tr></thead>
          <tbody>{task.tests.map((t) => {
            const r = results?.find((x) => x.name === t.name);
            return <tr key={t.name}><td>{t.name}</td><td className="mono">{t.show[0]}</td><td className="mono">{t.show[1]}</td>
              <td className={r ? (r.ok ? 'ok' : 'no') : ''}>{!r ? 'chưa chạy' : r.ok ? 'đúng' : <>sai<br /><span className="got">{r.got}</span></>}</td></tr>;
          })}</tbody>
        </table></div>
      </div>

      {!thi && <div className="codelab-side">
        <section>
          <label className="h2" htmlFor={`${id}-think`}>Cách nghĩ của bạn</label>
          <p id={`${id}-think-note`} className="soft">Viết như đang giảng cho bạn cùng lớp. Sai cũng được.</p>
          <textarea id={`${id}-think`} aria-describedby={`${id}-think-note`} rows={5} value={thinking} onChange={(e) => setThinking(e.target.value)} />
        </section>
        <section>
          <h2>Gợi ý</h2>
          <p className="soft">Nộp thử trước đã: web đọc code rồi nhắc đúng chỗ sai. Vẫn kẹt sau 5 phút thì mở từng cái.</p>
          <ol className="hints">{task.hints.map((h, k) => (
            <li key={h}><div><strong>Gợi ý {k + 1}</strong>{k >= hints && <button type="button" className="btn-quiet" disabled={k > hints} onClick={() => save({ hints: k + 1 })}>Mở<span className="sr"> gợi ý {k + 1}</span></button>}</div>{k < hints && <p><Rich text={h} /></p>}</li>
          ))}
            {hints >= 3 && <li><div><strong>Khung sườn</strong>{!khung && <button type="button" className="btn-quiet" onClick={async () => setKhung(khungSuon(await loadSolution(id)))}>Mở<span className="sr"> khung sườn</span></button>}</div>
              {khung && <><p>Các bước của lời giải, để trống phần code. Viết code dưới từng dòng ghi chú.</p><pre className="solution" tabIndex={0}>{khung}</pre><button type="button" className="btn-chu" onClick={() => { setOld(code); setCode(khung); }}>Đưa khung này vào ô code</button></>}</li>}
          </ol>
        </section>
        <section className="gate">
          <h2>{open ? 'Lời giải đã mở khóa' : 'Lời giải đang khóa'}</h2>
          {!rec?.passed && <><p><span>Thử thật ít nhất một lần</span><b className={thu ? 'ok' : 'no'}>{thu ? 'xong' : 'chưa'}</b></p>
          <p><span>Viết cách nghĩ thành câu</span><b className={enough ? 'ok' : 'no'}>{enough ? 'xong' : conKyTu > 0 ? `còn ${conKyTu} ký tự` : `thêm ${conTu} từ khác nhau`}</b></p></>}
          {rec?.passed ? <p className="soft">Bạn đã tự làm được. Mở ra để so cách viết.</p> : !rec?.opened && open && <p className="soft">Mở xong thì hôm nay bài chưa được tính. Mai bạn viết lại từ ô trống.</p>}
          {!solution && <button type="button" className="btn-main" disabled={!open} onClick={async () => { setSolution(await loadSolution(id)); if (!rec?.passed) { setLai(false); save({ opened: true, openedAt: Date.now(), thinking }); } }}>Xem lời giải</button>}
          {solution && <><pre className="solution" tabIndex={0}>{tachGiang(solution.trimEnd()).code}</pre>{tachGiang(solution.trimEnd()).giang.length > 0 && <DocCode giang={tachGiang(solution.trimEnd()).giang} />}<p className="soft">So từng dòng với code của bạn. Chỗ nào khác, tự hỏi khác đó có làm kết quả khác không.</p></>}
        </section>
      </div>}
    </div>
  );
}
