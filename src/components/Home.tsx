import { useRef, useState, type CSSProperties } from 'react';
import { PHASES, STEPS, stepUrl, url, type LessonInfo } from '../lib/lessons';
import { dueCards, levelOf } from '../lib/progress';
import { useProgress } from '../lib/useProgress';
import RoadMap from './RoadMap';

export interface ProjectInfo { id: string; title: string; phase: number; hours: string; summary: string; checks: number }
export default function Home({ lessons, projects, reviewHref }: { lessons: LessonInfo[]; projects: ProjectInfo[]; reviewHref: string }) {
  const p = useProgress();
  const due = dueCards(p, Date.now()).length;
  const finished = (id: string) => STEPS.every((s) => p.lessons[id]?.steps[s.n]);
  const open = lessons.filter((l) => !finished(l.id));
  const now = open.find((l) => l.id === p.current) ?? open.filter((l) => p.lessons[l.id]?.at).sort((a, b) => p.lessons[b.id].at - p.lessons[a.id].at)[0] ?? open[0] ?? lessons[0];
  const rec = p.lessons[now.id], step = rec?.last ?? 1, started = !!rec?.at;
  const [picked, setPicked] = useState<number | null>(null);
  const phase = picked ?? now.phase, mine = lessons.filter((l) => l.phase === phase), section = useRef<HTMLElement>(null);
  const pick = (n: number) => { setPicked(n); section.current?.scrollIntoView({ block: 'start' }); };
  const count = (n: number) => { const all = lessons.filter((l) => l.phase === n); return { all: all.length, ok: all.filter((l) => !['Not Started', 'Learning'].includes(levelOf(p, l.id, l))).length }; };
  return (
    <>
      <section className="hero">
        <div className="hero-text">
          <h1>Xây từ tầng dưới cùng lên</h1>
          <p>Mỗi tầng dựa vào tầng bên dưới. Hiểu Python chạy thế nào rồi mới dùng thư viện, tự viết được rồi mới gọi hàm có sẵn.</p>
          <div className="continue">
            <p className="soft">{started ? 'Bạn đang dở' : 'Bắt đầu từ đây'}</p>
            <p className="continue-title">{now.title}</p>
            <p>Bước {step}: {STEPS[step - 1].name}</p>
            <div className="row"><a className="btn-main big" href={stepUrl(now.id, step)}>{started ? 'Học tiếp' : 'Vào học'}</a>{due > 0 && <a className="btn-quiet" href={reviewHref}>Ôn {due} thẻ tới hạn</a>}</div>
          </div>
        </div>
        <ol className="strata" reversed aria-label="12 phase, xếp từ trên xuống. Học từ tầng dưới cùng lên.">
          {PHASES.map((name, i) => ({ name, n: i + 1, ...count(i + 1) })).reverse().map(({ name, n, all, ok }) => (
            <li key={n} className={`${all ? 'open' : ''} ${now.phase === n ? 'here' : ''}`} style={{ '--k': n } as CSSProperties}>
              <span className="mono">{n}</span>{all ? <button type="button" className="strata-name" onClick={() => pick(n)}>{name}</button> : <span className="strata-name">{name}</span>}
              {all > 0 && <span className="strata-count">{ok}/{all} bài</span>}
            </li>
          ))}
        </ol>
      </section>

      <section className="lessons" aria-labelledby="lessons-h" ref={section}>
        <h2 id="lessons-h">Phase {phase}: {PHASES[phase - 1]}</h2>
        <div className="phase-tabs" role="group" aria-label="Chọn phase">{PHASES.map((name, i) => count(i + 1).all > 0 && <button key={name} type="button" className="btn-quiet slim" aria-pressed={phase === i + 1} onClick={() => setPicked(i + 1)}>{i + 1}<span className="phase-tab-name">. {name}</span></button>)}</div>
        <p className="soft">Đọc từ trên xuống. Mũi tên chỉ từ bài cần học trước sang bài cần nó. Hai bài ngang hàng thì học bài nào trước cũng được.</p>
        <RoadMap lessons={mine} p={p} now={now.id} />
        {projects.filter((x) => x.phase === phase).map((x) => {
          const done = Object.keys(p.lessons[`du-an-${x.id}`]?.answers ?? {}).filter((k) => p.lessons[`du-an-${x.id}`].answers[k].ok).length;
          return <a key={x.id} className="project-link" href={url(`du-an/${x.id}/`)}><span>Project cuối phase, {x.hours}</span><b>{x.title}</b><p>{x.summary}</p><small>{done ? `Đã xong ${done}/${x.checks} việc` : 'Chưa bắt đầu'}</small></a>;
        })}
        <h3>Các bài trong phase này</h3>
        <ol className="phase-list">{mine.map((l, k) => {
          const r = p.lessons[l.id], n = STEPS.filter((s) => r?.steps[s.n]).length, level = levelOf(p, l.id, l);
          return (
            <li key={l.id}>
              <div><h4><span className="mono">{k + 1}</span><a href={stepUrl(l.id, r?.last ?? 1)}>{l.title}</a></h4><p>{l.summary}</p>{l.outside.length > 0 && <p className="soft">Cần từ phase trước: {l.outside.join(', ')}.</p>}</div>
              <div className="lesson-state"><p className="level" data-level={level}>{level}</p><div className="ticks" role="img" aria-label={`Xong ${n} trên 10 bước`}>{STEPS.map((s) => <span key={s.n} className={r?.steps[s.n] ? 'on' : ''} />)}</div></div>
            </li>
          );
        })}</ol>
      </section>
    </>
  );
}
