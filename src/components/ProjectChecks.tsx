import { checkId } from '../lib/projectFile';
import { store, useProgress } from '../lib/useProgress';
import { Rich } from './rich';
export function Checks({ project, items }: { project: string; items: string[] }) {
  const a = useProgress().lessons[`du-an-${project}`]?.answers ?? {};
  return <div className="checks">{items.map((t) => { const k = checkId(t), on = !!a[k]?.ok; return <label key={k}><input type="checkbox" checked={on} onChange={() => store.answer(`du-an-${project}`, k, on ? '' : 'xong', !on)} /><span><Rich text={t} /></span></label>; })}</div>;
}
export function Tally({ project, all }: { project: string; all: string[] }) {
  const a = useProgress().lessons[`du-an-${project}`]?.answers ?? {}, n = all.filter((t) => a[checkId(t)]?.ok).length;
  return <p className="project-tally" role="status"><b>{n}/{all.length}</b> việc đã xong<progress max={all.length} value={n} aria-label="Tiến độ project" /></p>;
}
export function FileBox({ path, text }: { path: string; text: string }) {
  const name = path.split('/').pop()!;
  const save = () => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type: 'text/plain' })); a.download = name; a.click(); URL.revokeObjectURL(a.href); };
  return (
    <details className="file-box"><summary><span className="mono">{path}</span><span>{text.trimEnd().split('\n').length} dòng</span></summary>
      <div className="row"><button type="button" className="btn-quiet" onClick={() => navigator.clipboard?.writeText(text)}>Chép</button><button type="button" className="btn-quiet" onClick={save}>Tải file</button></div>
      <pre tabIndex={0} aria-label={`Nội dung ${name}`}>{text}</pre></details>
  );
}
