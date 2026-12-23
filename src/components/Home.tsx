import { useEffect, useRef, useState, type CSSProperties } from 'react';
import { PHASES, STEPS, gioPhut, minutesLeft, phutKhoang, stepUrl, url, type LessonInfo } from '../lib/lessons';
import { dueCards, levelOf, thisWeek, type Progress } from '../lib/progress';
import { useProgress } from '../lib/useProgress';
import { Loc, PhasePicker, usePhase } from './Loc';
import HoaVan from './HoaVan';
import MatCat from './MatCat';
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
  const due = dueCards(p, Date.now()).length, { now, step, left, started } = nextUp(lessons, p);
  const [phase, setPhase] = usePhase(now.phase), mine = lessons.filter((l) => l.phase === phase), section = useRef<HTMLElement>(null);
  const [view, setView] = useState<'' | 'map' | 'list'>(''), [state, setState] = useState<State>('all');
  // Màn hình hẹp thì sơ đồ quá chật, nên mặc định là danh sách. Trước khi JavaScript chạy, CSS chọn hộ
  useEffect(() => { let v = ''; try { v = localStorage.getItem('tang-duoi:ban-do') ?? ''; } catch { /* trình duyệt chặn lưu */ } setView(v === 'map' || v === 'list' ? v : matchMedia('(max-width: 900px)').matches ? 'list' : 'map'); }, []);
  // Tới từ một bài học (địa chỉ có #phase-3) thì xuống thẳng danh sách bài của phase đó. Bấm Quay lại thì để trình duyệt tự trả về chỗ cũ
  useEffect(() => { const nav = performance.getEntriesByType('navigation')[0] as PerformanceNavigationTiming | undefined; if (/^#phase-\d+$/.test(location.hash) && scrollY < 10 && nav?.type !== 'back_forward') section.current?.scrollIntoView({ block: 'start' }); }, []);
  const look = (v: 'map' | 'list') => { setView(v); try { localStorage.setItem('tang-duoi:ban-do', v); } catch { /* trình duyệt chặn lưu */ } };
  const pick = (n: number) => { setPhase(n); setState('all'); };
  const count = (n: number) => { const all = lessons.filter((l) => l.phase === n); return { all: all.length, ok: all.filter((l) => DONE.includes(levelOf(p, l.id, l))).length }; };
  const n = (s: State) => mine.filter((l) => s === 'all' || stateOf(p, l) === s).length, shown = mine.filter((l) => state === 'all' || stateOf(p, l) === state);
  const toiBai = (n: number) => { pick(n); section.current?.scrollIntoView({ block: 'start' }); };
  const week = thisWeek(p, Date.now()), days = week.filter((d) => d.n).length;
  return (
    <>
      <section className="hero">
        <div className="hero-text">
          <h1>Xây từ tầng dưới cùng lên</h1>
          {started
            ? <p>Bạn đang dở bài <b>{now.title}</b>, bước {step}: {STEPS[step - 1].name.toLowerCase()}. {left.length > 0 && `Còn ${left.length} bước, khoảng ${gioPhut(minutesLeft(now.phut, p.lessons[now.id]?.steps))}.`}</p>
            : <p>{PHASES.length} tầng, {lessons.length} bài. Hiểu Python chạy thế nào rồi mới dùng thư viện, tự viết được rồi mới gọi hàm có sẵn.</p>}
          <div className="hero-nut"><a className="btn-main big" href={stepUrl(now.id, step)}>{started ? 'Học tiếp' : 'Vào bài đầu tiên'}</a>{due > 0 ? <a className="hero-phu" href={reviewHref}>Ôn {due} thẻ tới hạn</a> : <a className="hero-phu" href={`#phase-${now.phase}`} onClick={(e) => { e.preventDefault(); toiBai(now.phase); }}>Xem các bài Phase {now.phase}</a>}</div>
        </div>
        <MatCat tang={PHASES.map((name, i) => ({ name, n: i + 1, ...count(i + 1) }))} here={now.phase} onPick={toiBai} />
      </section>

      <section className="lessons" aria-labelledby="lessons-h" ref={section}>
        <div className="bia ve" key={phase} style={{ '--k': phase } as CSSProperties}><HoaVan n={phase} xong={count(phase).ok / count(phase).all} /><h2 id="lessons-h">Phase {phase}: {PHASES[phase - 1]}</h2></div>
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

      <section className="o-khac" aria-label="Các góc khác của web">
        <a className="o o-lab" href={url('thi-nghiem/')}><h2>Phòng thí nghiệm</h2><p>Mọi minh họa ở một chỗ. Đưa dữ liệu của bạn vào rồi xem từng bước chạy.</p><span className="o-tam" aria-hidden="true"><i><HoaVan n={7} kho="mat" xong={1} /></i></span></a>
        <a className="o o-so" href={progressHref}><h2>Tuần này</h2><p className="so-to">{days}<small>/{p.goal}</small></p><span className="tuan-cham" aria-hidden="true">{week.map((d, i) => <i key={i} className={d.n ? 'on' : ''} />)}</span><p>ngày có học</p></a>
        <a className="o o-so" href={reviewHref}><h2>Ôn tập</h2><p className="so-to">{due}</p><p>{due ? 'thẻ tới hạn' : 'thẻ tới hạn. Thẻ hiện ra khi bạn sắp quên.'}</p></a>
        <a className="o o-sach" href={url('sach/')}><h2>Kho sách</h2><p>Mỗi phase một sách chính. Có ghi rõ chương nào nên đọc, chương nào bỏ.</p><span className="o-tam" aria-hidden="true"><i><HoaVan n={10} kho="mat" xong={1} /></i></span></a>
      </section>
    </>
  );
}
