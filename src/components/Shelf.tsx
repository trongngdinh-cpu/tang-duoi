import { useState } from 'react';
import { PHASES } from '../lib/lessons';
import { PhasePicker, usePhase, usePhaseNow } from './Loc';
export interface Book { id: string; title: string; author: string; edition: string; url: string; verdict: string; main: number[]; who: string; before: string; good: string[]; bad: string[]; skip: string; instead: string; read: { phase: number; part: string }[]; free?: { url: string; text: string }; checked: string }
const order = (n: number) => (a: Book, b: Book) => Number(b.main.includes(n)) - Number(a.main.includes(n)) || a.title.localeCompare(b.title);
const Review = ({ b }: { b: Book }) => <dl><div><dt>Dành cho ai</dt><dd>{b.who}</dd></div><div><dt>Cần biết trước</dt><dd>{b.before}</dd></div><div><dt>Điểm mạnh</dt><dd><ul>{b.good.map((x) => <li key={x}>{x}</li>)}</ul></dd></div><div><dt>Điểm yếu</dt><dd><ul>{b.bad.map((x) => <li key={x}>{x}</li>)}</ul></dd></div><div><dt>Nên bỏ qua khi</dt><dd>{b.skip}</dd></div><div><dt>Thay bằng</dt><dd>{b.instead}</dd></div></dl>;
/** Kho sách: chọn phase đang học, sách chính đứng đầu. "Tất cả" là bảng gọn để so các cuốn với nhau */
export default function Shelf({ books, phases }: { books: Book[]; phases: Record<string, number> }) {
  const [phase, setPhase] = usePhase(usePhaseNow(phases)), [free, setFree] = useState(false);
  const inPhase = (n: number) => books.filter((b) => !n || b.read.some((r) => r.phase === n));
  const all = inPhase(phase), mine = all.filter((b) => !free || b.free).sort(order(phase)), nFree = all.filter((b) => b.free).length;
  return (
    <div>
      <PhasePicker value={phase} onChange={setPhase} all="Tất cả" count={(n) => inPhase(n).length} />
      <label className="bat"><input type="checkbox" checked={free} disabled={!nFree && !free} onChange={(e) => setFree(e.target.checked)} />Chỉ cuốn đọc được miễn phí ({nFree})</label>
      <h2 className="shelf-h">{phase ? `Phase ${phase}: ${PHASES[phase - 1]}` : 'Mọi cuốn trong kho'}</h2>
      {mine.length === 0 && <p className="soft" role="status">Phase này chưa có cuốn nào miễn phí. <button type="button" className="btn-chu" onClick={() => setFree(false)}>Bỏ lọc</button></p>}
      <div className={phase ? 'shelf' : 'shelf gon'}>{mine.map((b) => (
        <article key={b.id} className={b.main.includes(phase) ? 'main-book' : ''}>
          <header><h3><a href={b.url}>{b.title}</a></h3><p className="soft">{b.author}. {b.edition}</p>{b.main.includes(phase) && <p className="tag">Sách chính của phase này</p>}<p className="verdict" data-v={b.verdict}>{b.verdict}</p>{b.free && <p><a href={b.free.url}>Đọc miễn phí</a>{phase > 0 && <><br /><span className="soft">{b.free.text}</span></>}</p>}</header>
          {phase ? <div>
            <p className="read"><b>Đọc gì ở phase này:</b> {b.read.filter((r) => r.phase === phase).map((r) => r.part).join(' ')}</p>
            <Review b={b} />
            {b.read.length > 1 && <p className="soft">Cũng dùng ở: {b.read.filter((r) => r.phase !== phase).map((r) => `Phase ${r.phase}`).join(', ')}.</p>}
          </div> : <div>
            <p>{b.who}</p><p className="soft">Dùng ở {b.read.map((r) => `phase ${r.phase}`).join(', ')}.{b.main.length > 0 && ` Sách chính của phase ${b.main.join(', ')}.`}</p>
            <details><summary>Xem nhận xét đầy đủ</summary><Review b={b} /></details>
          </div>}
        </article>
      ))}</div>
    </div>
  );
}
