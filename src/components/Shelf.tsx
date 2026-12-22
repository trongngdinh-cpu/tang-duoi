import { useEffect, useState } from 'react';
import { PHASES } from '../lib/lessons';
export interface Book { id: string; title: string; author: string; edition: string; url: string; verdict: string; main: number[]; who: string; before: string; good: string[]; bad: string[]; skip: string; instead: string; read: { phase: number; part: string }[]; free?: { url: string; text: string }; checked: string }
const order = (n: number) => (a: Book, b: Book) => Number(b.main.includes(n)) - Number(a.main.includes(n)) || a.title.localeCompare(b.title);
/** Kho sách: chọn phase đang học, sách chính đứng đầu */
export default function Shelf({ books }: { books: Book[] }) {
  const [phase, setPhase] = useState(1);
  useEffect(() => { const n = Number(location.hash.slice(7)); if (n >= 1 && n <= 12) setPhase(n); }, []);
  const mine = books.filter((b) => b.read.some((r) => r.phase === phase)).sort(order(phase));
  return (
    <div>
      <div className="phase-tabs" role="group" aria-label="Chọn phase">{PHASES.map((name, i) => <button key={name} type="button" className="btn-quiet slim" aria-pressed={phase === i + 1} onClick={() => { setPhase(i + 1); history.replaceState(null, '', `#phase-${i + 1}`); }}>{i + 1}<span className="phase-tab-name">. {name}</span></button>)}</div>
      <h2 className="shelf-h">Phase {phase}: {PHASES[phase - 1]}</h2>
      <div className="shelf">{mine.map((b) => (
        <article key={b.id} className={b.main.includes(phase) ? 'main-book' : ''}>
          <header>{b.main.includes(phase) && <p className="tag">Sách chính của phase này</p>}<h3><a href={b.url}>{b.title}</a></h3><p className="soft">{b.author}. {b.edition}</p><p className="verdict" data-v={b.verdict}>{b.verdict}</p>{b.free && <p><a href={b.free.url}>Đọc miễn phí</a><br /><span className="soft">{b.free.text}</span></p>}</header>
          <div>
            <p className="read"><b>Đọc gì ở phase này:</b> {b.read.filter((r) => r.phase === phase).map((r) => r.part).join(' ')}</p>
            <dl><div><dt>Dành cho ai</dt><dd>{b.who}</dd></div><div><dt>Cần biết trước</dt><dd>{b.before}</dd></div><div><dt>Điểm mạnh</dt><dd><ul>{b.good.map((x) => <li key={x}>{x}</li>)}</ul></dd></div><div><dt>Điểm yếu</dt><dd><ul>{b.bad.map((x) => <li key={x}>{x}</li>)}</ul></dd></div><div><dt>Nên bỏ qua khi</dt><dd>{b.skip}</dd></div><div><dt>Thay bằng</dt><dd>{b.instead}</dd></div></dl>
            {b.read.length > 1 && <p className="soft">Cũng dùng ở: {b.read.filter((r) => r.phase !== phase).map((r) => `Phase ${r.phase}`).join(', ')}.</p>}
          </div>
        </article>
      ))}</div>
    </div>
  );
}
