import { PHASES, stepUrl, url, type LessonInfo } from '../lib/lessons';
import { type Level, dayKey, dueCards, levelOf } from '../lib/progress';
import { useProgress } from '../lib/useProgress';
import type { ProjectInfo } from './Home';
import SyncPanel from './SyncPanel';

const LEVELS: Level[] = ['Not Started', 'Learning', 'Practicing', 'Competent', 'Mastered'];
const MEAN = ['Chưa mở', 'Đang đọc', 'Tự code qua hết test', 'Qua hết bài tập, ôn lại đúng sau vài ngày', 'Nhớ được từ 3 tuần trở lên'];
export default function Progress({ lessons, projects, titles, reviewHref }: { lessons: LessonInfo[]; projects: ProjectInfo[]; titles: Record<string, string>; reviewHref: string }) {
  const p = useProgress(), now = Date.now();
  const levels = Object.fromEntries(lessons.map((l) => [l.id, levelOf(p, l.id, l)]));
  const due = dueCards(p, now).length;
  const weeks = 16, today = new Date(now), start = new Date(today.getFullYear(), today.getMonth(), today.getDate() - ((today.getDay() + 6) % 7) - (weeks - 1) * 7);
  const days = Array.from({ length: weeks * 7 }, (_, i) => { const d = new Date(start); d.setDate(d.getDate() + i); return { k: dayKey(d.getTime()), past: d.getTime() <= now }; });
  const studied = Object.keys(p.days).length;
  const redo = lessons.flatMap((l) => Object.entries(p.lessons[l.id]?.tasks ?? {}).filter(([k, t]) => titles[k] && (t.opened || (t.attempts >= 4 && !t.passed))).map(([k, t]) => ({ k, l, why: t.opened ? 'đã xem lời giải' : `nộp ${t.attempts} lần chưa qua` })));
  const weak = Object.entries(p.cards).filter(([, c]) => c.s.lapses >= 2).map(([k]) => k.split('/')[0]);
  const weakLessons = lessons.filter((l) => weak.includes(l.id));
  return (
    <>
      <dl className="tally">{LEVELS.map((v, i) => <div key={v} data-level={v}><dt>{v}<small>{MEAN[i]}</small></dt><dd>{lessons.filter((l) => levels[l.id] === v).length}</dd></div>)}</dl>
      <section className="two">
        <div><h2>Những ngày đã học</h2>
          <div className="heat" role="img" aria-label={`Đã học ${studied} ngày`}>{days.map((d) => <span key={d.k} title={`${d.k}: ${p.days[d.k] ?? 0} lượt`} className={!d.past ? 'future' : ''} data-n={Math.min(4, Math.ceil((p.days[d.k] ?? 0) / 4))} />)}</div>
          <p className="soft">{studied} ngày trong tất cả. Mỗi cột là một tuần, càng đậm càng làm nhiều.</p></div>
        <div><h2>Nên làm tiếp</h2>
          <ul className="todo">
            {due > 0 && <li><a href={reviewHref}>Ôn {due} thẻ tới hạn</a></li>}
            {redo.slice(0, 4).map(({ k, l, why }) => <li key={k}><a href={stepUrl(l.id, k === l.mainTask ? 5 : 8)}>Làm lại bài {titles[k]}</a>, {why}</li>)}
            {weakLessons.slice(0, 3).map((l) => <li key={l.id}><a href={stepUrl(l.id, 4)}>Đọc lại {l.title}</a>, hay quên khi ôn</li>)}
            {due === 0 && redo.length === 0 && weakLessons.length === 0 && <li>Chưa có gì phải sửa. Học bài tiếp theo.</li>}
          </ul></div>
      </section>
      {PHASES.map((name, i) => ({ name, mine: lessons.filter((l) => l.phase === i + 1) })).filter((x) => x.mine.length).map(({ name, mine }) => (
        <section key={name}><h2>{name}</h2>
          <div className="scroll"><table className="levels"><thead><tr><th>Bài</th><th>Mức</th><th>Tự code</th><th>Bài tập</th><th>Thẻ nhớ được</th></tr></thead><tbody>
            {mine.map((l) => { const t = p.lessons[l.id]?.tasks ?? {}; return (
              <tr key={l.id}><td><a href={stepUrl(l.id, p.lessons[l.id]?.last ?? 1)}>{l.title}</a></td><td data-level={levels[l.id]} data-th="Mức"><b>{levels[l.id]}</b></td><td data-th="Tự code">{t[l.mainTask]?.passed ? 'đã qua' : t[l.mainTask]?.attempts ? 'đang làm' : 'chưa'}</td>
                <td data-th="Bài tập">{l.exercises.filter((x) => t[x]?.passed).length}/{l.exercises.length}</td><td data-th="Thẻ nhớ">{l.cards.filter((k) => p.cards[k]?.spaced).length}/{l.cards.length}</td></tr>); })}
          </tbody></table></div></section>
      ))}
      <section><h2>Project</h2><ul className="todo">{projects.map((x) => <li key={x.id}><a href={url(`du-an/${x.id}/`)}>{x.title}</a>, {Object.values(p.lessons[`du-an-${x.id}`]?.answers ?? {}).filter((a) => a.ok).length}/{x.checks} việc</li>)}</ul></section>
      <SyncPanel />
    </>
  );
}
