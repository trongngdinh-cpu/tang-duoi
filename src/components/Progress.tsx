import { useEffect, useState, type CSSProperties } from 'react';
import { PHASES, STEPS, minutesLeft, stepUrl, url, type LessonInfo } from '../lib/lessons';
import { DAYS, THE_CODE, type Level, dayKey, dueCards, duocVietLai, levelOf, thisWeek } from '../lib/progress';
import { store, useProgress } from '../lib/useProgress';
import { chuaHocBaiDau, nextUp, tren, type ProjectInfo } from './Home';
import SyncPanel from './SyncPanel';

const LEVELS: Level[] = ['Not Started', 'Learning', 'Practicing', 'Competent', 'Mastered'];
const MEAN = ['Chưa mở', 'Đang đọc', 'Tự code qua hết test, hoặc đạt bài kiểm tra', 'Qua hết bài tập, vài ngày sau vẫn nhớ và viết lại được code', 'Nhớ được từ 3 tuần trở lên'];
export default function Progress({ lessons: moiBai, projects, titles, reviewHref }: { lessons: LessonInfo[]; projects: ProjectInfo[]; titles: Record<string, string>; reviewHref: string }) {
  const p = useProgress(), lessons = tren(moiBai, p), now = Date.now(), [pick, setPick] = useState<Level | null>(null);
  const levels = Object.fromEntries(lessons.map((l) => [l.id, levelOf(p, l.id, l)]));
  const viecXong = (id: string) => Object.values(p.lessons[`du-an-${id}`]?.answers ?? {}).filter((a) => a.ok).length;
  const dem = (v: Level) => lessons.filter((l) => levels[l.id] === v).length;
  const due = dueCards(p, now).length, up = nextUp(lessons, p), boDau = chuaHocBaiDau(lessons, p, up.now);
  const weeks = 16, today = new Date(now), start = new Date(today.getFullYear(), today.getMonth(), today.getDate() - ((today.getDay() + 6) % 7) - (weeks - 1) * 7);
  const days = Array.from({ length: weeks * 7 }, (_, i) => { const d = new Date(start); d.setDate(d.getDate() + i); return { k: dayKey(d.getTime()), past: d.getTime() <= now, d }; });
  // Tên tháng đặt ở tuần đầu tiên có ngày 1 của tháng đó
  const months = Array.from({ length: weeks }, (_, w) => { const f = days.slice(w * 7, w * 7 + 7).find((x) => x.d.getDate() === 1); return w === 0 && !f ? `Th${days[0].d.getMonth() + 1}` : f ? `Th${f.d.getMonth() + 1}` : ''; });
  const studied = Object.keys(p.days).length, week = thisWeek(p, now), hit = week.filter((d) => d.n).length, togo = p.goal - hit, rest = week.filter((d) => d.future || (d.today && !d.n)).length;
  const redo = lessons.flatMap((l) => Object.entries(p.lessons[l.id]?.tasks ?? {}).filter(([k, t]) => titles[k] && (t.opened || (t.attempts >= 4 && !t.passed))).map(([k, t]) => ({ k, l, som: t.opened && !duocVietLai(t, now), why: t.opened ? (duocVietLai(t, now) ? 'đã xem lời giải, giờ tự viết lại' : 'đã xem lời giải, mai viết lại') : `nộp ${t.attempts} lần chưa qua` }))).sort((a, b) => Number(a.som) - Number(b.som));
  // Bài đã qua từ trước khi có thẻ viết lại code thì thêm thẻ cho nó
  useEffect(() => { for (const l of moiBai) if (p.lessons[l.id]?.tasks[l.mainTask]?.passed && l.cards.includes(`${l.id}/${THE_CODE}`)) store.themThe(l.id, THE_CODE); }, []);
  const notes = lessons.filter((l) => p.lessons[l.id]?.note?.trim());
  const weak = Object.entries(p.cards).filter(([, c]) => c.s.lapses >= 2).map(([k]) => k.split('/')[0]);
  const weakLessons = lessons.filter((l) => weak.includes(l.id));
  const todo = [
    ...(due > 0 ? [{ href: reviewHref, text: `Ôn ${due} thẻ tới hạn`, why: 'thẻ để quá hạn là phần dễ quên nhất', min: Math.max(1, Math.round(due * 0.5)) }] : []),
    { href: stepUrl(up.now.id, up.step), text: `${up.started ? 'Học tiếp' : 'Bắt đầu'} ${up.now.title}`, why: `bước ${up.step}: ${STEPS[up.step - 1].name}`, min: minutesLeft(up.now.phut, p.lessons[up.now.id]?.steps) },
    ...(boDau ? [{ href: stepUrl(boDau.id, 1), text: `Học từ bài đầu: ${boDau.title}`, why: 'bạn chưa học bài này', min: minutesLeft(boDau.phut) }] : []),
    ...projects.map((x) => ({ x, n: viecXong(x.id) })).filter(({ x, n }) => n > 0 && n < x.checks).map(({ x, n }) => ({ href: url(`du-an/${x.id}/`), text: `Làm tiếp project ${x.title}`, why: `đã xong ${n}/${x.checks} việc`, min: 0 })),
    ...redo.filter((x) => !x.som).slice(0, 3).map(({ k, l, why }) => ({ href: stepUrl(l.id, k === l.mainTask ? 5 : 8), text: `Làm lại bài ${titles[k]}`, why, min: 15 })),
    ...weakLessons.slice(0, 2).map((l) => ({ href: stepUrl(l.id, 4), text: `Đọc lại ${l.title}`, why: 'hay quên khi ôn', min: 10 })),
  ];
  /** Hai việc sau bài cuối của mỗi phase */
  const CuoiPhase = ({ n }: { n: number }) => {
    const t = p.thi?.[n], x = projects.find((v) => v.phase === n), xong = x ? viecXong(x.id) : 0;
    return <ul className="cuoi-phase"><li><a href={url(`kiem-tra/phase-${n}/`)}>Kiểm tra cuối phase</a><span className={t?.ok ? 'ok' : 'soft'}>{t ? `${t.ok ? 'đạt' : 'chưa đạt'}, đúng ${t.dung}/${t.cau} câu, ${t.code}/${t.bai} bài code` : 'chưa làm'}</span></li>
      {x && <li><a href={url(`du-an/${x.id}/`)}>Project: {x.title}</a><span className={xong === x.checks ? 'ok' : 'soft'}>{xong ? `xong ${xong}/${x.checks} việc` : 'chưa bắt đầu'}</span></li>}</ul>;
  };
  return (
    <>
      <section className="two dau-bang">
        <div><h2>Nên làm tiếp</h2>
          <ol className="todo viec">{todo.map((t) => <li key={t.href + t.text}><a href={t.href}>{t.text}</a><span className="soft">{t.why}</span>{t.min > 0 && <span className="soft viec-phut">{t.min} phút</span>}</li>)}</ol></div>
        <div><h2>Tuần này</h2>
          <ol className="tuan" aria-label={`Tuần này học ${hit} trên ${p.goal} ngày`}>{week.map((d, i) => <li key={d.k} className={d.n ? 'on' : d.future ? 'future' : ''} aria-current={d.today ? 'date' : undefined}><span>{DAYS[i]}</span><b>{d.n || ''}</b></li>)}</ol>
          <p>{!studied ? 'Bạn chưa học ngày nào. Làm xong một bước là ô của ngày đó được tô.' : hit >= p.goal ? `Đủ ${p.goal} ngày như đã đặt.` : togo <= rest ? `Còn ${togo} ngày nữa là đủ.` : `Tuần này không kịp ${p.goal} ngày nữa. Học được ngày nào hay ngày đó.`}</p>
          <label className="muc-tieu">Mục tiêu<select value={p.goal} onChange={(e) => store.setGoal(Number(e.target.value))}>{[1, 2, 3, 4, 5, 6, 7].map((n) => <option key={n} value={n}>{n} ngày mỗi tuần</option>)}</select></label>
          {studied > 0 && <><div className="heat-khung"><div className="heat-thang" aria-hidden="true">{months.map((m, i) => <span key={i}>{m}</span>)}</div>
            <div className="heat" role="img" aria-label={`Đã học ${studied} ngày`}>{days.map((d) => <span key={d.k} title={`${d.k.split('-').reverse().join('/')}: ${p.days[d.k] ?? 0} lượt`} className={!d.past ? 'future' : ''} data-n={Math.min(4, Math.ceil((p.days[d.k] ?? 0) / 4))} />)}</div></div>
          <p className="soft">Tất cả {studied} ngày học. Càng đậm là càng làm nhiều bài và thẻ.</p></>}</div>
      </section>
      <section><h2>Các bài đang ở mức nào</h2>{p.duong === 'ngan' && <p className="soft">Đang tính trên đường ngắn, {lessons.length} bài. Đổi đường học ở trang Bản đồ.</p>}
        <div className="muc-ds" role="group" aria-label="Chọn một mức để chỉ xem các bài ở mức đó">
          <span className="thanh-muc" aria-hidden="true">{[...LEVELS].reverse().map((v) => <i key={v} data-level={v} style={{ flexGrow: dem(v) } as CSSProperties} />)}</span>
          {LEVELS.map((v, i) => <button key={v} type="button" data-level={v} aria-pressed={pick === v} disabled={!dem(v) && pick !== v} onClick={() => setPick(pick === v ? null : v)}><i data-level={v} /><b>{v}</b><small>{MEAN[i]}</small><span>{dem(v)} bài</span></button>)}
        </div>
        {pick && <p className="soft lab-dem" role="status">Đang chỉ xem các bài ở mức {pick}. <button type="button" className="btn-chu" onClick={() => setPick(null)}>Bỏ lọc</button></p>}
        <div className="cac-phase">{PHASES.map((name, i) => { const all = lessons.filter((l) => l.phase === i + 1); return { name, n: i + 1, all, mine: all.filter((l) => !pick || levels[l.id] === pick) }; }).filter((x) => x.mine.length).map(({ name, n, all, mine }) => (
          <details key={`${n}-${pick}`} open={n === up.now.phase || (!!pick && pick !== 'Not Started')}>
            <summary><b>{n}. {name}</b><span className="thanh-muc" aria-hidden="true">{LEVELS.slice(1).reverse().map((v) => <i key={v} data-level={v} style={{ flexGrow: all.filter((l) => levels[l.id] === v).length } as CSSProperties} />)}<i style={{ flexGrow: all.filter((l) => levels[l.id] === 'Not Started').length }} /></span><span className="soft">{pick ? `${mine.length} bài` : `${all.filter((l) => !['Not Started', 'Learning'].includes(levels[l.id])).length}/${all.length} bài`}</span></summary>
            <div className="scroll"><table className="levels"><thead><tr><th>Bài</th><th>Mức</th><th>Tự code</th><th>Bài tập</th><th>Thẻ nhớ được</th></tr></thead><tbody>
              {mine.map((l) => { const t = p.lessons[l.id]?.tasks ?? {}; return (
                <tr key={l.id}><td><a href={stepUrl(l.id, p.lessons[l.id]?.last ?? 1)}>{l.title}</a></td><td data-level={levels[l.id]} data-th="Mức"><b>{levels[l.id]}</b></td><td data-th="Tự code">{t[l.mainTask]?.passed ? 'đã qua' : t[l.mainTask]?.attempts ? 'đang làm' : 'chưa'}</td>
                  <td data-th="Bài tập">{l.exercises.filter((x) => t[x]?.passed).length}/{l.exercises.length}</td><td data-th="Thẻ nhớ">{l.cards.filter((k) => p.cards[k]?.spaced).length}/{l.cards.length}</td></tr>); })}
            </tbody></table>{!pick && <CuoiPhase n={n} />}</div>
          </details>
        ))}</div>
      </section>
      {notes.length > 0 && <section><h2>Ghi chú của bạn</h2><ul className="ds-ghi">{notes.map((l) => <li key={l.id}><a href={stepUrl(l.id, 10)}>{l.title}</a><p>{p.lessons[l.id].note}</p></li>)}</ul></section>}
      <SyncPanel />
    </>
  );
}
