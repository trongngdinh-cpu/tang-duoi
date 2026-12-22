import type { CSSProperties } from 'react';
import { PHASES, STEPS, stepUrl, type LessonInfo } from '../lib/lessons';
import { dueCards, levelOf } from '../lib/progress';
import { useProgress } from '../lib/useProgress';

export default function Home({ lessons, reviewHref }: { lessons: LessonInfo[]; reviewHref: string }) {
  const p = useProgress();
  const due = dueCards(p, Date.now()).length;
  const finished = (id: string) => STEPS.every((s) => p.lessons[id]?.steps[s.n]);
  const now = lessons.find((l) => l.id === p.current && !finished(l.id)) ?? lessons.find((l) => !finished(l.id)) ?? lessons[0];
  const rec = p.lessons[now.id], step = rec?.last ?? 1, started = !!rec?.at;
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
          {PHASES.map((name, i) => ({ name, n: i + 1 })).reverse().map(({ name, n }) => {
            const mine = lessons.filter((l) => l.phase === n);
            return (
              <li key={n} className={`${mine.length ? 'open' : ''} ${now.phase === n ? 'here' : ''}`} style={{ '--k': n } as CSSProperties}>
                <span className="mono">{n}</span><span className="strata-name">{name}</span>
                {mine.length > 0 && <span className="strata-count">{mine.filter((l) => !['Not Started', 'Learning'].includes(levelOf(p, l.id, l))).length}/{mine.length} bài</span>}
              </li>
            );
          })}
        </ol>
      </section>

      <section className="lessons" aria-labelledby="lessons-h">
        <h2 id="lessons-h">Bài đã có</h2>
        {PHASES.map((name, i) => ({ name, n: i + 1, mine: lessons.filter((l) => l.phase === i + 1) })).filter((x) => x.mine.length).map(({ name, n, mine }) => (
          <div key={n} className="phase"><h3>Phase {n}: {name}</h3>
            <ol>{mine.map((l, k) => {
              const r = p.lessons[l.id], count = STEPS.filter((s) => r?.steps[s.n]).length, level = levelOf(p, l.id, l);
              return (
                <li key={l.id}>
                  <div><h4><span className="mono">{k + 1}</span><a href={stepUrl(l.id, r?.last ?? 1)}>{l.title}</a></h4><p>{l.summary}</p>{l.needs.length > 0 && <p className="soft">Cần trước: {l.needs.join(', ')}.</p>}{l.note && <p className="soft">{l.note}</p>}</div>
                  <div className="lesson-state"><p className="level" data-level={level}>{level}</p><div className="ticks" role="img" aria-label={`Xong ${count} trên 10 bước`}>{STEPS.map((s) => <span key={s.n} className={r?.steps[s.n] ? 'on' : ''} />)}</div></div>
                </li>
              );
            })}</ol></div>
        ))}
      </section>
    </>
  );
}

