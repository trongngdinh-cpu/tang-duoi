import { useEffect, useMemo, useRef, useState } from 'react';
import { dueCards } from '../lib/progress';
import type { Grade } from '../lib/srs';
import { store, useProgress } from '../lib/useProgress';
import { Rich } from './rich';

export interface Card { id: string; title: string; href: string; q: string; code?: string; options: { t: string; ok?: boolean; why: string }[] }
const shuffle = <T,>(a: T[]) => { const b = [...a]; for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
const when = (t: number) => { const d = Math.ceil((t - Date.now()) / 86_400_000); return d <= 0 ? 'hôm nay' : d === 1 ? 'ngày mai' : `${d} ngày nữa`; };
const GRADES: { g: Grade; name: string }[] = [{ g: 'hard', name: 'Khó khăn' }, { g: 'good', name: 'Bình thường' }, { g: 'easy', name: 'Rất dễ' }];

/** Ôn tập: mỗi lần một thẻ. Sai thì hẹn sớm, đúng thì hẹn xa dần theo FSRS. `src` là thư mục chứa thẻ của từng bài */
export default function Review({ src, home }: { src: string; home: string }) {
  const p = useProgress();
  const [state, setState] = useState<'busy' | 'ok' | 'fail'>('busy');
  const [byId, setById] = useState<Map<string, Card>>(new Map());
  const [queue, setQueue] = useState<string[]>([]);
  const [picked, setPicked] = useState(-1);
  const [tally, setTally] = useState({ right: 0, wrong: 0 });
  const head = useRef<HTMLHeadingElement>(null);
  const load = async () => {
    setState('busy');
    const due = dueCards(store.get(), Date.now()), lessons = [...new Set(due.map((k) => k.split('/')[0]))];
    try {
      // Bài đã bỏ khỏi web thì trả 404, thẻ của nó không ôn được nữa
      const got = (await Promise.all(lessons.map(async (l) => { const r = await fetch(`${src}${l}.json`); if (!r.ok && r.status !== 404) throw r.status; return r.ok ? ((await r.json()) as Card[]) : []; }))).flat();
      const map = new Map(got.map((c) => [c.id, c])); setById(map); setQueue(due.filter((k) => map.has(k))); setState('ok');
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
    if (!card || e.ctrlKey || e.metaKey || e.altKey || e.repeat || (e.target as HTMLElement).closest('input, textarea, dialog')) return;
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
        {mine.length === 0 ? <p>Mỗi câu hỏi bạn trả lời trong bài sẽ tự thành một thẻ ôn. Học một bài rồi quay lại đây vào ngày mai.</p>
          : <p>Bạn có {mine.length} thẻ. {soon.length > 0 && <>Thẻ tiếp theo tới hạn {when(soon[0])}.</>}</p>}
        <p><a className="btn-main" href={home}>Về bản đồ học</a></p>
      </div>
    );
  }
  return (
    <section className="review" aria-label="Thẻ ôn">
      <div className="review-dau"><p className="soft">Còn {queue.length} thẻ. Từ bài <a href={card.href}>{card.title}</a></p><progress max={done + queue.length} value={done} aria-label={`Đã ôn ${done} trên ${done + queue.length} thẻ`} /></div>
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
