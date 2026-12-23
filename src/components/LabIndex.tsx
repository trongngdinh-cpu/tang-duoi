import { useState, type CSSProperties } from 'react';
import { PHASES } from '../lib/lessons';
import { plain } from '../lib/search';
import HoaVan from './HoaVan';
import { PhasePicker, usePhase, usePhaseNow } from './Loc';
export interface LabInfo { href: string; title: string; pattern: string; phase: number; text: string; lesson?: string; lessonHref?: string }
/** Mở ra thấy minh họa của phase đang học. Gõ vào ô tìm thì tìm trong mọi phase */
export default function LabIndex({ labs, phases }: { labs: LabInfo[]; phases: Record<string, number> }) {
  const first = usePhaseNow(phases), [q, setQ] = useState(''), [phase, setPhase] = usePhase(first);
  const type = (v: string) => { if (v.trim() && !q.trim()) setPhase(0); setQ(v); };
  const match = labs.filter((l) => plain(`${l.title} ${l.pattern} ${PHASES[l.phase - 1]} ${l.text} ${l.lesson ?? ''}`).includes(plain(q)));
  const hit = match.filter((l) => !phase || l.phase === phase), narrowed = !!q.trim();
  return (
    <>
      <div className="search"><label htmlFor="lab-q">Tìm theo tên hoặc pattern</label><input id="lab-q" type="search" value={q} onChange={(e) => type(e.target.value)} placeholder="chia đôi, stack, DSA" /></div>
      <PhasePicker value={phase} onChange={setPhase} all="Tất cả" count={(n) => (n ? match.filter((l) => l.phase === n) : match).length} />
      <p role="status" className="soft lab-dem">{hit.length === 0 ? match.length ? 'Phase này không có minh họa nào khớp. Chọn Tất cả để xem các phase khác.' : 'Chưa có minh họa nào khớp.' : `${hit.length} minh họa.`}{narrowed && <> <button type="button" className="btn-chu" onClick={() => { setQ(''); setPhase(first); }}>Xóa chữ đang tìm</button></>}</p>
      {PHASES.map((name, i) => ({ name, n: i + 1, mine: hit.filter((l) => l.phase === i + 1) })).filter((x) => x.mine.length).map(({ name, n, mine }) => (
        <section key={n} className="lab-nhom"><div className="bia thap" style={{ '--k': n } as CSSProperties}><HoaVan n={n} xong={1} /><h2>Phase {n}: {name}</h2></div>
          <ul className="lab-list">{mine.map((l) => (
            <li key={l.href + l.title}><h3><a href={l.href}>{l.title}</a></h3><p>{l.text}</p><p className="soft">{l.pattern}.{l.lesson && l.lessonHref !== l.href && <> Thuộc bài <a href={l.lessonHref}>{l.lesson}</a></>}</p></li>
          ))}</ul></section>
      ))}
    </>
  );
}
