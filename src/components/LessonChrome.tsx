import { useEffect, useRef, useState } from 'react';
import { LEGS, STEPS, gioPhut, phutKhoang, stepUrl } from '../lib/lessons';
import { store, useProgress } from '../lib/useProgress';
import HoaVan from './HoaVan';

/** Danh sách 10 bước: cột bên trái trên màn hình rộng, dải số trên điện thoại */
export function Rail({ lesson, step, title, phase, tang, home, phut }: { lesson: string; step: number; title: string; phase: string; /** Số phase, để lấy hoa văn */ tang: number; /** Bản đồ, mở đúng phase của bài */ home: string; /** Số phút ước tính của từng bước */ phut: number[] }) {
  const done = useProgress().lessons[lesson]?.steps ?? {}, ca = phutKhoang(phut);
  useEffect(() => { store.visit(lesson, step); }, [lesson, step]);
  // Vừa qua hết test thì tín hiệu chạy một lượt qua hoa văn
  const [qua, setQua] = useState(0);
  useEffect(() => { const f = () => setQua((n) => n + 1); addEventListener('tang-duoi:qua', f); return () => removeEventListener('tang-duoi:qua', f); }, []);
  return (
    <nav className="rail" aria-label="Các bước của bài">
      <p className="rail-title">{title}</p>
      <p className="soft"><a href={home}>{phase}</a>, khoảng {gioPhut(ca)}</p>
      <div className={`rail-hv ${qua ? 'quet' : ''}`} key={qua}><HoaVan n={tang} xong={STEPS.filter((s) => done[s.n]).length / 10} /></div>
      <div className="rail-legs">{LEGS.map((leg) => (
        <div key={leg.name} className="leg">
          <p><strong>{leg.name}</strong><span>{phutKhoang(phut, leg.from, leg.to)} phút</span></p>
          <ol>{STEPS.filter((s) => s.n >= leg.from && s.n <= leg.to).map((s) => (
            <li key={s.n}><a href={stepUrl(lesson, s.n)} aria-current={s.n === step ? 'step' : undefined} className={done[s.n] ? 'done' : ''}><span className="so-thu">{s.n}</span><span className="rail-name">{s.name}</span>{done[s.n] && <span className="rail-mark">xong</span>}</a></li>
          ))}</ol>
        </div>
      ))}</div>
      <p className="soft rail-foot">Giờ là ước tính cho người mới, chưa kể bài Khó. {ca > 90 ? 'Bài này dài, nên chia hai buổi và nghỉ ở cuối chặng.' : 'Mệt thì nghỉ ở cuối chặng.'}</p>
    </nav>
  );
}

/** Nhắc khi mở một bài mà các bài nó dựa vào chưa học. Chỉ nhắc, không chặn */
export function CanTruoc({ lesson, needs }: { lesson: string; needs: { id: string; title: string; phase: number; /** Có nằm trên đường ngắn không */ ngan: boolean }[] }) {
  const p = useProgress(), [an, setAn] = useState(true), key = `tang-duoi:biet:${lesson}`;
  useEffect(() => { let v = null; try { v = localStorage.getItem(key); } catch { /* trình duyệt chặn lưu */ } setAn(!!v); }, []);
  const thieu = needs.filter((n) => { const l = p.lessons[n.id]; return !l?.biet && (p.duong !== 'ngan' || n.ngan) && (!l || Object.keys(l.steps).length < 4); });
  if (an || !thieu.length) return null;
  const cat = () => { setAn(true); try { localStorage.setItem(key, '1'); } catch { /* trình duyệt chặn lưu */ } };
  return (
    <aside className="can-truoc"><p><b>Bài này xây trên {thieu.length === 1 ? 'một bài bạn chưa học' : `${thieu.length} bài bạn chưa học`}:</b> {thieu.map((n, i) => <span key={n.id}>{i > 0 && ', '}<a href={stepUrl(n.id, 1)}>{n.title}</a> (Phase {n.phase})</span>)}. Học trước thì đỡ vướng.</p>
      <p className="row"><a className="btn-quiet" href={stepUrl(thieu[0].id, 1)}>Học {thieu[0].title} trước</a><button type="button" className="btn-chu" onClick={cat}>Tôi biết phần đó rồi</button></p></aside>
  );
}

/** Ở bước 1: ai đã biết bài này thì thử vượt, khỏi đi đủ 10 bước */
export function VuotBai({ lesson, href }: { lesson: string; href: string }) {
  const l = useProgress().lessons[lesson], xong = l && Object.keys(l.steps).length >= 5;
  if (xong && !l.biet) return null;
  return <p className="vuot soft">{l?.biet ? 'Bạn đã chứng minh là biết bài này. Học lại để nhớ kỹ hơn cũng được.' : <>Đã biết phần này? <a href={href}>Thử vượt bài</a>: làm bài code chính và vài câu hỏi, không gợi ý, khoảng 15 phút.</>}</p>;
}

/** Ghi chú riêng của bài. Lưu cùng tiến độ nên cũng được đồng bộ sang máy khác */
export function GhiChu({ lesson, mo = false }: { lesson: string; mo?: boolean }) {
  const saved = useProgress().lessons[lesson]?.note ?? '', [text, setText] = useState(''), da = useRef(false);
  useEffect(() => { if (saved && !da.current) { da.current = true; setText(saved); } }, [saved]);
  useEffect(() => { if (text === saved) return; const t = setTimeout(() => { da.current = true; store.ghiChu(lesson, text); }, 500); return () => clearTimeout(t); }, [text]);
  return (
    <details className="ghi-chu" open={mo || undefined}><summary>Ghi chú của bạn cho bài này{saved.trim() && !mo ? `: ${saved.trim().split('\n')[0].slice(0, 60)}` : ''}</summary>
      <textarea aria-label="Ghi chú của bạn cho bài này" rows={4} value={text} placeholder="Chỗ nào hay quên, câu nào muốn hỏi lại" onChange={(e) => setText(e.target.value)} /><p className="soft">Tự lưu. Xem mọi ghi chú ở trang Tiến độ.</p></details>
  );
}

/** Tóm tắt cuối bài. Mở sau khi đã tự kể lại ở bước 9, để không đọc trước rồi chép */
export function TomTat({ lesson, y }: { lesson: string; y: string[] }) {
  const xong = !!useProgress().lessons[lesson]?.steps[9];
  return (
    <section className="tom-tat"><h2>Cả bài gói lại</h2>
      {xong ? <ul>{y.map((x) => <li key={x} dangerouslySetInnerHTML={{ __html: x }} />)}</ul> : <p className="soft">Phần này mở sau khi bạn tự kể lại ở <a href={stepUrl(lesson, 9)}>bước 9</a>. Đọc trước thì bạn chỉ chép lại nó.</p>}</section>
  );
}

/** Bước chỉ có đọc (`reading`) thì bấm sang bước sau là xong. Bước có bài thì phải làm. */
export function StepNav({ lesson, step, home, next: du, nextNgan, reading }: { lesson: string; step: number; home: string; reading: boolean; next?: { href: string; title: string }; /** Bài kế trên đường ngắn */ nextNgan?: { href: string; title: string } }) {
  const finish = () => { if (reading) store.finishStep(lesson, step); };
  const p = useProgress(), next = p.duong === 'ngan' ? nextNgan : du;
  const done = p.lessons[lesson]?.steps ?? {}, back = useRef<HTMLAnchorElement>(null), on = useRef<HTMLAnchorElement>(null);
  const left = step === 10 ? STEPS.filter((s) => s.n < 10 && !done[s.n]) : [];
  // Phím mũi tên qua lại giữa các bước, chỉ khi không đang ở ô nhập, nút hay thanh kéo nào
  useEffect(() => {
    const f = (e: KeyboardEvent) => { if (e.defaultPrevented || e.ctrlKey || e.metaKey || e.altKey || e.shiftKey || e.target !== document.body) return; const a = e.key === 'ArrowRight' ? on.current : e.key === 'ArrowLeft' ? back.current : null; if (a) { document.documentElement.dataset.phim = ''; a.click(); } };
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
