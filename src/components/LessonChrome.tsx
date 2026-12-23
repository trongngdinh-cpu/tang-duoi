import { useEffect, useRef, useState } from 'react';
import { LEGS, STEPS, stepUrl } from '../lib/lessons';
import { store, useProgress } from '../lib/useProgress';
import HoaVan from './HoaVan';

/** Danh sách 10 bước: cột bên trái trên màn hình rộng, dải số trên điện thoại */
export function Rail({ lesson, step, title, phase, tang, home }: { lesson: string; step: number; title: string; phase: string; /** Số phase, để lấy hoa văn */ tang: number; /** Bản đồ, mở đúng phase của bài */ home: string }) {
  const done = useProgress().lessons[lesson]?.steps ?? {};
  useEffect(() => { store.visit(lesson, step); }, [lesson, step]);
  // Vừa qua hết test thì tín hiệu chạy một lượt qua hoa văn
  const [qua, setQua] = useState(0);
  useEffect(() => { const f = () => setQua((n) => n + 1); addEventListener('tang-duoi:qua', f); return () => removeEventListener('tang-duoi:qua', f); }, []);
  return (
    <nav className="rail" aria-label="Các bước của bài">
      <p className="soft"><a href={home}>{phase}</a>, khoảng 70 phút</p>
      <p className="rail-title">{title}</p>
      <div className={`rail-hv ${qua ? 'quet' : ''}`} key={qua}><HoaVan n={tang} xong={STEPS.filter((s) => done[s.n]).length / 10} /></div>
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
  const done = useProgress().lessons[lesson]?.steps ?? {}, back = useRef<HTMLAnchorElement>(null), on = useRef<HTMLAnchorElement>(null);
  const left = step === 10 ? STEPS.filter((s) => s.n < 10 && !done[s.n]) : [];
  // Phím mũi tên qua lại giữa các bước, chỉ khi không đang ở ô nhập, nút hay thanh kéo nào
  useEffect(() => {
    const f = (e: KeyboardEvent) => { if (e.defaultPrevented || e.ctrlKey || e.metaKey || e.altKey || e.shiftKey || e.target !== document.body) return; if (e.key === 'ArrowRight') on.current?.click(); if (e.key === 'ArrowLeft') back.current?.click(); };
    addEventListener('keydown', f); return () => removeEventListener('keydown', f);
  }, []);
  const prev = STEPS[step - 2], following = STEPS[step];
  const leg = LEGS.find((l) => l.to === step);
  return (
    <>{left.length > 0 && <p className="con-buoc">Bài này còn {left.length} bước chưa xong: {left.map((s, k) => <span key={s.n}>{k > 0 && ', '}<a href={stepUrl(lesson, s.n)}>{s.n}. {s.name}</a></span>)}.</p>}
    <nav className="step-nav" aria-label="Chuyển bước">
      {prev ? <a ref={back} href={stepUrl(lesson, prev.n)}>Về bước {prev.n}: {prev.name}</a> : <a ref={back} href={home}>Về bản đồ</a>}
      {leg && step < 10 && <span className="soft">Hết {leg.name.split(':')[0].toLowerCase()}. Nghỉ được rồi đấy.</span>}
      {following ? <a ref={on} className="btn-main" href={stepUrl(lesson, following.n)} onClick={finish}>Bước {following.n}: {following.name}</a>
        : next ? <a ref={on} className="btn-main" href={next.href} onClick={finish}>Bài tiếp: {next.title}</a> : <a className="btn-main" href={home} onClick={finish}>Về bản đồ học</a>}
    </nav></>
  );
}
