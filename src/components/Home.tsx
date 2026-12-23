import { useEffect, useRef, useState, type CSSProperties } from 'react';
import { PHASES, STEPS, minutesLeft, stepUrl, url, type LessonInfo } from '../lib/lessons';
import { dueCards, levelOf, thisWeek, type Progress } from '../lib/progress';
import { useProgress } from '../lib/useProgress';
import { Loc, PhasePicker, usePhase } from './Loc';
import RoadMap from './RoadMap';

export interface ProjectInfo { id: string; title: string; phase: number; hours: string; summary: string; checks: number }
const DONE = ['Practicing', 'Competent', 'Mastered'];
type State = 'all' | 'new' | 'open' | 'done';
const stateOf = (p: Progress, l: LessonInfo): State => { const v = levelOf(p, l.id, l); return v === 'Not Started' ? 'new' : v === 'Learning' ? 'open' : 'done'; };
const missing = (steps: Record<string, number> = {}) => STEPS.filter((s) => !steps[s.n]).map((s) => s.n);
/** Bài và bước nên học lúc này. Bước vừa đọc đã xong thì nhảy tới bước đầu tiên còn thiếu */
export function nextUp(lessons: LessonInfo[], p: Progress) {
  const open = lessons.filter((l) => missing(p.lessons[l.id]?.steps).length);
  const now = open.find((l) => l.id === p.current) ?? open.filter((l) => p.lessons[l.id]?.at).sort((a, b) => p.lessons[b.id].at - p.lessons[a.id].at)[0] ?? open[0] ?? lessons[0];
  const rec = p.lessons[now.id], left = missing(rec?.steps), last = rec?.last ?? 1;
  // Bước đang mở đã xong thì sang bước kế còn thiếu. Tới bước cuối mà phía trước còn bỏ dở thì quay về đó
  const step = rec?.steps[last] || (last === 10 && left.length > 1) ? left.find((n) => n > last) ?? left[0] ?? last : last;
  return { now, step, left, started: !!rec?.at };
}

export default function Home({ lessons, projects, reviewHref, progressHref }: { lessons: LessonInfo[]; projects: ProjectInfo[]; reviewHref: string; progressHref: string }) {
  const p = useProgress();
  const [ready, setReady] = useState(false);
  const due = dueCards(p, Date.now()).length, { now, step, left, started } = nextUp(lessons, p);
  const [phase, setPhase] = usePhase(now.phase), mine = lessons.filter((l) => l.phase === phase), section = useRef<HTMLElement>(null);
  const [view, setView] = useState<'' | 'map' | 'list'>(''), [state, setState] = useState<State>('all');
  // Màn hình hẹp thì sơ đồ quá chật, nên mặc định là danh sách. Trước khi JavaScript chạy, CSS chọn hộ
  useEffect(() => { let v = ''; try { v = localStorage.getItem('tang-duoi:ban-do') ?? ''; } catch { /* trình duyệt chặn lưu */ } setView(v === 'map' || v === 'list' ? v : matchMedia('(max-width: 900px)').matches ? 'list' : 'map'); setReady(true); }, []);
  const look = (v: 'map' | 'list') => { setView(v); try { localStorage.setItem('tang-duoi:ban-do', v); } catch { /* trình duyệt chặn lưu */ } };
  const pick = (n: number) => { setPhase(n); setState('all'); };
  const count = (n: number) => { const all = lessons.filter((l) => l.phase === n); return { all: all.length, ok: all.filter((l) => DONE.includes(levelOf(p, l.id, l))).length }; };
  const n = (s: State) => mine.filter((l) => s === 'all' || stateOf(p, l) === s).length, shown = mine.filter((l) => state === 'all' || stateOf(p, l) === state);
  const week = thisWeek(p, Date.now()), days = week.filter((d) => d.n).length;
  return (
    <>
      <section className="hero">
        <div className="hero-text">
          <h1>Xây từ tầng dưới cùng lên</h1>
          {!started && <p>Mỗi tầng dựa vào tầng bên dưới. Hiểu Python chạy thế nào rồi mới dùng thư viện, tự viết được rồi mới gọi hàm có sẵn.</p>}
          <div className="continue">
            <p className="soft">{started ? 'Bạn đang dở' : 'Bắt đầu từ đây'}</p>
            <p className="continue-title">{now.title}</p>
            <p>Bước {step}: {STEPS[step - 1].name}{started && left.length > 0 && `. Còn ${left.length} bước, khoảng ${minutesLeft(p.lessons[now.id]?.steps)} phút`}</p>
            {started && <div className="ticks" role="img" aria-label={`Xong ${10 - left.length} trên 10 bước`}>{STEPS.map((s) => <span key={s.n} className={p.lessons[now.id]?.steps[s.n] ? 'on' : ''} />)}</div>}
            <div className="row"><a className="btn-main big" href={stepUrl(now.id, step)}>{started ? 'Học tiếp' : 'Vào học'}</a>{due > 0 && <a className="btn-quiet" href={reviewHref}>Ôn {due} thẻ tới hạn</a>}</div>
            {ready && Object.keys(p.days).length > 0 && <p className="hero-tuan"><a href={progressHref}>Tuần này học {days}/{p.goal} ngày</a></p>}
          </div>
        </div>
        <ol className="strata" reversed aria-label="12 phase, xếp từ trên xuống. Học từ tầng dưới cùng lên.">
          {PHASES.map((name, i) => ({ name, n: i + 1, ...count(i + 1) })).reverse().map(({ name, n, all, ok }) => (
            <li key={n} className={`${all ? 'open' : ''} ${now.phase === n ? 'here' : ''}`} style={{ '--k': n, '--xong': all ? ok / all : 0 } as CSSProperties}>
              <span className="mono">{n}</span>{all ? <button type="button" className="strata-name" onClick={() => { pick(n); section.current?.scrollIntoView({ block: 'start' }); }}>{name}</button> : <span className="strata-name">{name}</span>}
              {all > 0 && <span className="strata-count">{ok}/{all} bài</span>}
            </li>
          ))}
        </ol>
      </section>

      <section className="lessons" aria-labelledby="lessons-h" ref={section}>
        <h2 id="lessons-h">Phase {phase}: {PHASES[phase - 1]}</h2>
        <PhasePicker value={phase} onChange={pick} />
        <div className="xem">
          <div className="xem-kieu" role="group" aria-label="Kiểu xem"><button type="button" aria-pressed={view === 'map'} onClick={() => look('map')}>Sơ đồ</button><button type="button" aria-pressed={view === 'list'} onClick={() => look('list')}>Danh sách</button></div>
          <div className="chi-ds" data-view={view}><Loc label="Lọc bài theo tình trạng" value={state} onChange={setState} options={[{ id: 'all', name: 'Tất cả', n: n('all') }, { id: 'new', name: 'Chưa mở', n: n('new') }, { id: 'open', name: 'Đang học', n: n('open') }, { id: 'done', name: 'Đã tự code', n: n('done') }]} /></div>
          <p className="soft chi-sd" data-view={view}>Mũi tên chỉ từ bài cần học trước sang bài cần nó. Trỏ vào một bài để chỉ thấy các bài dính tới nó.</p>
        </div>
        <div className="chi-sd" data-view={view}><RoadMap lessons={mine} p={p} now={now.id} /></div>
        <div className="chi-ds" data-view={view}>
          <ol className="phase-list">{shown.map((l) => {
            const r = p.lessons[l.id], k = STEPS.filter((s) => r?.steps[s.n]).length, level = levelOf(p, l.id, l);
            return (
              <li key={l.id}>
                <div><h3><span className="mono">{mine.indexOf(l) + 1}</span><a href={stepUrl(l.id, r?.last ?? 1)}>{l.title}</a></h3><p>{l.summary}</p>{l.outside.length > 0 && <p className="soft">Cần từ phase trước: {l.outside.join(', ')}.</p>}</div>
                <div className="lesson-state">{level === 'Not Started' ? <p className="soft">Chưa mở</p> : <p className="level" data-level={level}>{level}</p>}<div className="ticks" role="img" aria-label={`Xong ${k} trên 10 bước`}>{STEPS.map((s) => <span key={s.n} className={r?.steps[s.n] ? 'on' : ''} />)}</div></div>
              </li>
            );
          })}</ol>
        </div>
        {projects.filter((x) => x.phase === phase).map((x) => {
          const a = p.lessons[`du-an-${x.id}`]?.answers ?? {}, done = Object.values(a).filter((v) => v.ok).length;
          return <a key={x.id} className="project-link" href={url(`du-an/${x.id}/`)}><span>Project cuối phase, {x.hours}</span><b>{x.title}</b><p>{x.summary}</p><small>{done ? `Đã xong ${done}/${x.checks} việc` : 'Chưa bắt đầu'}</small></a>;
        })}
      </section>
    </>
  );
}
