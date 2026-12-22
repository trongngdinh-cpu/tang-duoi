import { useState } from 'react';
export interface LabInfo { href: string; title: string; pattern: string; phase: string; text: string; lesson?: string; lessonHref?: string }
const plain = (s: string) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'd').toLowerCase();
export default function LabIndex({ labs }: { labs: LabInfo[] }) {
  const [q, setQ] = useState('');
  const hit = labs.filter((l) => plain(`${l.title} ${l.pattern} ${l.phase} ${l.text}`).includes(plain(q.trim())));
  return (
    <>
      <div className="search"><label htmlFor="lab-q">Tìm theo tên hoặc pattern</label><input id="lab-q" type="search" value={q} onChange={(e) => setQ(e.target.value)} placeholder="chia đôi, stack, DSA" /></div>
      <ul className="lab-list">{hit.map((l) => (
        <li key={l.href + l.title}><h2><a href={l.href}>{l.title}</a></h2><p>{l.text}</p><p className="soft">{l.phase}. Pattern: {l.pattern}.{l.lesson && l.lessonHref !== l.href && <> Thuộc bài <a href={l.lessonHref}>{l.lesson}</a></>}</p></li>
      ))}</ul>
      <p role="status" className="soft">{hit.length === 0 ? 'Chưa có minh họa nào khớp. Thử từ khác.' : ''}</p>
    </>
  );
}
