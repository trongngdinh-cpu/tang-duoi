import { useMemo, useState } from 'react';
import { stepUrl, type LessonInfo } from '../lib/lessons';
import { levelOf, type Progress } from '../lib/progress';
import { layout, related } from '../lib/roadmap';

const STATE: Record<string, string> = { 'Not Started': '', Learning: 'đang học', Practicing: 'đã tự code', Competent: 'vững', Mastered: 'nhớ lâu' };
/** Sơ đồ một phase. Đọc từ trên xuống, mũi tên là "cần học trước". Trỏ vào một bài thì chỉ còn những bài dính tới nó */
export default function RoadMap({ lessons, p, now }: { lessons: LessonInfo[]; p: Progress; now: string }) {
  const map = useMemo(() => layout(lessons), [lessons]);
  const [on, setOn] = useState<string | null>(null);
  const near = useMemo(() => (on ? related(map.edges, on) : null), [map, on]);
  const at = new Map(map.nodes.map((n) => [n.id, n])), info = new Map(lessons.map((l) => [l.id, l]));
  const ROW = 100, H = map.rows * ROW, box = 66;
  return (
    <div className="map" style={{ height: H }} data-soi={!!near} onPointerLeave={() => setOn(null)}>
      <svg viewBox={`0 0 100 ${H}`} preserveAspectRatio="none" aria-hidden="true">
        {map.edges.map((e) => { const a = at.get(e.from)!, b = at.get(e.to)!, y1 = a.row * ROW + box, y2 = b.row * ROW, m = Math.min(28, (y2 - y1) / 2); return <path key={e.from + e.to} className={near?.has(e.from) && near.has(e.to) ? 'on' : undefined} d={`M${a.x} ${y1}C${a.x} ${y1 + m} ${b.x} ${y2 - m} ${b.x} ${y2}`} />; })}
      </svg>
      <ol>{map.nodes.map((n, k) => {
        const l = info.get(n.id)!, level = levelOf(p, l.id, l), needs = map.edges.filter((e) => e.to === n.id).map((e) => info.get(e.from)!.title);
        return (
          <li key={n.id} style={{ left: `${n.x}%`, top: n.row * ROW, height: box }} data-level={level} className={`${n.id === now ? 'next' : ''} ${near?.has(n.id) ? 'on' : ''}`} onPointerEnter={(e) => e.pointerType === 'mouse' && setOn(n.id)} onFocus={() => setOn(n.id)} onBlur={() => setOn(null)}>
            {needs.length > 0 && <i aria-hidden="true" />}
            <a href={stepUrl(l.id, p.lessons[l.id]?.last ?? 1)}><b><span className="map-n">{k + 1}</span> {l.title}</b>{(n.id === now || STATE[level]) && <small>{n.id === now ? 'học tiếp ở đây' : STATE[level]}</small>}{needs.length > 0 && <span className="sr">. Cần học trước: {needs.join(', ')}</span>}</a>
          </li>
        );
      })}</ol>
    </div>
  );
}
