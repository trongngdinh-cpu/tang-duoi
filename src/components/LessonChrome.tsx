import { useEffect } from 'react';
import { LEGS, STEPS, stepUrl } from '../lib/lessons';
import { store, useProgress } from '../lib/useProgress';

/** Danh sách 10 bước: cột bên trái trên màn hình rộng, dải số trên điện thoại */
export function Rail({ lesson, step, title, phase }: { lesson: string; step: number; title: string; phase: string }) {
  const done = useProgress().lessons[lesson]?.steps ?? {};
  useEffect(() => { store.visit(lesson, step); }, [lesson, step]);
  return (
    <nav className="rail" aria-label="Các bước của bài">
      <p className="soft">{phase}, khoảng 70 phút</p>
      <p className="rail-title">{title}</p>
      <div className="rail-legs">{LEGS.map((leg) => (
        <div key={leg.name} className="leg">
          <p><strong>{leg.name}</strong><span>{leg.time}</span></p>
          <ol>{STEPS.filter((s) => s.n >= leg.from && s.n <= leg.to).map((s) => (
            <li key={s.n}><a href={stepUrl(lesson, s.n)} aria-current={s.n === step ? 'step' : undefined} className={done[s.n] ? 'done' : ''}><span className="mono">{s.n}</span><span className="rail-name">{s.name}</span>{done[s.n] && <span className="rail-mark">xong</span>}</a></li>
          ))}</ol>
        </div>
      ))}</div>
      <p className="soft rail-foot">Mệt thì nghỉ ở cuối chặng. Nút Học tiếp ở trang Bản đồ sẽ mở lại đúng chỗ này.</p>
    </nav>
  );
}

/** Bước chỉ có đọc (`reading`) thì bấm sang bước sau là xong. Bước có bài thì phải làm. */
export function StepNav({ lesson, step, home, next, reading }: { lesson: string; step: number; home: string; reading: boolean; next?: { href: string; title: string } }) {
  const finish = () => { if (reading) store.finishStep(lesson, step); };
  const prev = STEPS[step - 2], following = STEPS[step];
  const leg = LEGS.find((l) => l.to === step);
  return (
    <nav className="step-nav" aria-label="Chuyển bước">
      {prev ? <a href={stepUrl(lesson, prev.n)}>Về bước {prev.n}: {prev.name}</a> : <a href={home}>Về bản đồ</a>}
      {leg && step < 10 && <span className="soft">Hết {leg.name.split(':')[0].toLowerCase()}. Nghỉ được rồi đấy.</span>}
      {following ? <a className="btn-main" href={stepUrl(lesson, following.n)} onClick={finish}>Bước {following.n}: {following.name}</a>
        : next ? <a className="btn-main" href={next.href} onClick={finish}>Bài tiếp: {next.title}</a> : <a className="btn-main" href={home} onClick={finish}>Về bản đồ học</a>}
    </nav>
  );
}
