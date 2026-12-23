import { useEffect, useMemo, useRef, useState, type RefObject } from 'react';
import { THE_CODE, dueCards, thieuTu } from '../lib/progress';
import type { TaskSpec } from '../lib/types';
import { coY } from '../lib/yChinh';
import type { Grade } from '../lib/srs';
import { store, useProgress } from '../lib/useProgress';
import CodeLab from './CodeLab';
import { Rich } from './rich';

export interface Card { id: string; title: string; href: string; q: string; code?: string; options?: { t: string; ok?: boolean; why: string }[]; /** Thẻ kể lại */ points?: string[]; /** Thẻ viết lại code */ task?: TaskSpec }
/** Mỗi buổi ôn nhiều nhất chừng này thẻ viết code, phần còn lại để buổi sau. Mỗi thẻ mất 5 tới 10 phút */
const CODE_MOI_BUOI = 3;
const shuffle = <T,>(a: T[]) => { const b = [...a]; for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
const when = (t: number) => { const d = Math.ceil((t - Date.now()) / 86_400_000); return d <= 0 ? 'hôm nay' : d === 1 ? 'ngày mai' : `${d} ngày nữa`; };
const GRADES: { g: Grade; name: string }[] = [{ g: 'hard', name: 'Khó khăn' }, { g: 'good', name: 'Bình thường' }, { g: 'easy', name: 'Rất dễ' }];

/** Ôn tập: mỗi lần một thẻ. Sai thì hẹn sớm, đúng thì hẹn xa dần theo FSRS. `src` là thư mục chứa thẻ của từng bài */
export default function Review({ src, home }: { src: string; home: string }) {
  const p = useProgress();
  const [state, setState] = useState<'busy' | 'ok' | 'fail'>('busy');
  const [byId, setById] = useState<Map<string, Card>>(new Map());
  const [queue, setQueue] = useState<string[]>([]);
  const [cho, setCho] = useState(0);
  const [picked, setPicked] = useState(-1);
  const [tally, setTally] = useState({ right: 0, wrong: 0 });
  const head = useRef<HTMLHeadingElement>(null);
  const load = async () => {
    setState('busy');
    const due = dueCards(store.get(), Date.now()), lessons = [...new Set(due.map((k) => k.split('/')[0]))];
    try {
      // Bài đã bỏ khỏi web thì trả 404, thẻ của nó không ôn được nữa
      const got = (await Promise.all(lessons.map(async (l) => { const r = await fetch(`${src}${l}.json`); if (!r.ok && r.status !== 404) throw r.status; return r.ok ? ((await r.json()) as Card[]) : []; }))).flat();
      const map = new Map(got.map((c) => [c.id, c])); setById(map); const co = due.filter((k) => map.has(k)), code = co.filter((k) => k.endsWith(THE_CODE)); setCho(Math.max(0, code.length - CODE_MOI_BUOI)); setQueue([...co.filter((k) => !k.endsWith(THE_CODE)), ...code.slice(0, CODE_MOI_BUOI)]); setState('ok');
    } catch { setState('fail'); }
  };
  useEffect(() => { void load(); }, []);
  const card = byId.get(queue[0]);
  const options = useMemo(() => shuffle(card?.options ?? []), [card]);
  const done = tally.right + tally.wrong, right = picked >= 0 && !!options[picked]?.ok;
  const next = (g: Grade) => { store.review(queue[0], g); setTally((t) => (g === 'again' ? { ...t, wrong: t.wrong + 1 } : { ...t, right: t.right + 1 })); setQueue((q) => q.slice(1)); setPicked(-1); setTimeout(() => head.current?.focus()); };

  // Phím số: chọn đáp án, rồi chọn mức nhớ. Enter: sang thẻ sau
  const key = useRef<(e: KeyboardEvent) => void>(() => {});
  key.current = (e) => {
    if (!card?.options || e.ctrlKey || e.metaKey || e.altKey || e.repeat || (e.target as HTMLElement).closest('input, textarea, dialog')) return;
    const n = Number(e.key) - 1, free = !(e.target as HTMLElement).closest('button, a');
    if (picked < 0) { if (n >= 0 && n < options.length) { e.preventDefault(); setPicked(n); } return; }
    if (right && n >= 0 && n < 3) { e.preventDefault(); next(GRADES[n].g); }
    else if (e.key === 'Enter' && free) { e.preventDefault(); next(right ? 'good' : 'again'); }
  };
  useEffect(() => { const f = (e: KeyboardEvent) => key.current(e); addEventListener('keydown', f); return () => removeEventListener('keydown', f); }, []);

  if (state === 'busy') return <p className="soft">Đang mở thẻ ôn</p>;
  if (state === 'fail') return <div className="review-end"><p>Không tải được thẻ ôn. Kiểm tra mạng rồi thử lại.</p><p><button type="button" className="btn-main" onClick={load}>Thử lại</button></p></div>;
  if (!card) {
    const mine = Object.values(p.cards), soon = mine.map((c) => c.s.due).filter((t) => t > Date.now()).sort((a, b) => a - b);
    return (
      <div className="review-end">
        <h2 ref={head} tabIndex={-1}>{done ? 'Hết thẻ hôm nay' : mine.length ? 'Hôm nay chưa có thẻ nào tới hạn' : 'Chưa có thẻ nào'}</h2>
        {done > 0 && <p>Đúng {tally.right}, sai {tally.wrong}. {tally.wrong > 0 && 'Thẻ sai sẽ quay lại sớm.'}</p>}
        {done > 0 && cho > 0 && <p>Còn {cho} bài viết lại code để dành buổi sau. Muốn làm luôn thì <button type="button" className="btn-chu" onClick={() => { setTally({ right: 0, wrong: 0 }); void load(); }}>ôn tiếp</button>.</p>}
        {mine.length === 0 ? <p>Mỗi câu hỏi bạn trả lời trong bài sẽ tự thành một thẻ ôn. Học một bài rồi quay lại đây vào ngày mai.</p>
          : <p>Bạn có {mine.length} thẻ. {soon.length > 0 && <>Thẻ tiếp theo tới hạn {when(soon[0])}.</>}</p>}
        <p><a className="btn-main" href={home}>Về bản đồ học</a></p>
      </div>
    );
  }
  const dau = <div className="review-dau"><p className="soft">Còn {queue.length} thẻ. Từ bài <a href={card.href}>{card.title}</a></p><progress max={done + queue.length} value={done} aria-label={`Đã ôn ${done} trên ${done + queue.length} thẻ`} /></div>;
  if (card.task || card.points) return (
    <section className="review" aria-label="Thẻ ôn" key={card.id}>{dau}
      {card.task ? <TheCode task={card.task} head={head} href={card.href} onNext={next} /> : <TheKe q={card.q} points={card.points!} head={head} onNext={next} />}</section>
  );
  return (
    <section className="review" aria-label="Thẻ ôn">
      {dau}
      <h2 ref={head} tabIndex={-1}><Rich text={card.q} /></h2>
      {card.code && <pre className="code-static">{card.code}</pre>}
      <div className="choice-options" role="group" aria-label="Đáp án">
        {options.map((o, k) => <button key={o.t} type="button" disabled={picked >= 0} className={picked < 0 ? '' : o.ok ? 'ok' : k === picked ? 'no' : ''} onClick={() => setPicked(k)}><kbd aria-hidden="true">{k + 1}</kbd><span><Rich text={o.t} /></span>{picked >= 0 && (o.ok ? <b>đáp án đúng</b> : k === picked ? <b>bạn chọn</b> : null)}</button>)}
      </div>
      <div role="status">{picked >= 0 && <p className={`why ${right ? 'ok' : 'no'}`}><b>{right ? 'Đúng.' : 'Chưa đúng.'}</b> <Rich text={options[picked].why} />{!right && <> <Rich text={options.find((o) => o.ok)!.why} /></>}</p>}</div>
      {picked >= 0 && (right
        ? <div className="row"><span>Bạn nhớ câu này</span>{GRADES.map(({ g, name }, i) => <button key={g} type="button" className={g === 'good' ? 'btn-main' : 'btn-quiet'} onClick={() => next(g)}>{name}<kbd aria-hidden="true">{i + 1}</kbd></button>)}</div>
        : <div className="row"><button type="button" className="btn-main" onClick={() => next('again')}>Thẻ tiếp theo<kbd aria-hidden="true">Enter</kbd></button></div>)}
      <p className="tiny co-phim">Dùng phím số để chọn đáp án và mức nhớ, <kbd>Enter</kbd> để sang thẻ sau.</p>
    </section>
  );
}

/** Kể lại bằng lời mà không nhìn bài. Viết xong mới thấy các ý, rồi tự chấm theo số ý đã có */
function TheKe({ q, points, head, onNext }: { q: string; points: string[]; head: RefObject<HTMLHeadingElement | null>; onNext: (g: Grade) => void }) {
  const [text, setText] = useState(''), [xem, setXem] = useState(false), co = points.map((t) => coY(text, t).length > 0), n = co.filter(Boolean).length, tu = thieuTu(text, 10);
  return (
    <><h2 ref={head} tabIndex={-1}><Rich text={q} /></h2>
      <textarea className="ke-lai" rows={6} aria-label="Kể lại bằng lời của bạn" placeholder="Viết như đang nói cho bạn cùng lớp. Đừng mở lại bài." value={text} readOnly={xem} onChange={(e) => setText(e.target.value)} />
      {!xem ? <div className="row"><button type="button" className="btn-main" disabled={tu > 0} onClick={() => setXem(true)}>So với các ý cần có</button><button type="button" className="btn-chu" onClick={() => setXem(true)}>Không nhớ gì cả</button></div>
        : <><ul className="ke-y" role="status">{points.map((t, k) => <li key={t} className={co[k] ? 'co' : 'thieu'}><b>{co[k] ? 'Có nhắc' : 'Chưa thấy'}</b><span><Rich text={t} /></span></li>)}</ul>
          <div className="row"><span>Bạn nhắc tới {n} trên {points.length} ý. Đọc lại xem ý đó đúng chưa.</span>{n * 2 < points.length ? <button type="button" className="btn-main" onClick={() => onNext('again')}>Hẹn ôn lại sớm</button> : <><button type="button" className={n < points.length ? 'btn-main' : 'btn-quiet'} onClick={() => onNext('hard')}>Nhớ lơ mơ</button><button type="button" className={n < points.length ? 'btn-quiet' : 'btn-main'} onClick={() => onNext('good')}>Nhớ rõ</button></>}</div></>}</>
  );
}

/** Viết lại code chính từ ô trống. Không gợi ý, không lời giải. Qua ngay lần đầu thì hẹn xa, nộp nhiều lần mới qua thì hẹn gần */
function TheCode({ task, head, href, onNext }: { task: TaskSpec; head: RefObject<HTMLHeadingElement | null>; href: string; onNext: (g: Grade) => void }) {
  const [lan, setLan] = useState(0), [ok, setOk] = useState(false);
  return (
    <><h2 ref={head} tabIndex={-1}>Viết lại từ ô trống: {task.title}</h2>
      <CodeLab task={task} onDone={(r) => { if (!ok) setLan(lan + 1); if (r) setOk(true); }} />
      <div className="row the-code">{ok ? <><span>{lan === 1 ? 'Qua ngay lần nộp đầu.' : `Qua ở lần nộp thứ ${lan}.`}</span><button type="button" className="btn-main" onClick={() => onNext(lan === 1 ? 'good' : 'hard')}>Thẻ tiếp theo</button></>
        : <><button type="button" className="btn-quiet" onClick={() => onNext('again')}>Không nhớ cách làm, hẹn lại sớm</button><a href={href.replace(/1\/$/, '4/')}>Xem lại nó chạy ở bước 4</a></>}</div></>
  );
}
