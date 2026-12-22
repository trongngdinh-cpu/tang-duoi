import { useEffect, useMemo, useRef, useState } from 'react';
import { dueCards } from '../lib/progress';
import type { Grade } from '../lib/srs';
import { store, useProgress } from '../lib/useProgress';
import { Rich } from './rich';

export interface Card { id: string; lesson: string; title: string; href: string; q: string; code?: string; options: { t: string; ok?: boolean; why: string }[] }
const shuffle = <T,>(a: T[]) => { const b = [...a]; for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
const when = (t: number) => { const d = Math.ceil((t - Date.now()) / 86_400_000); return d <= 0 ? 'hôm nay' : d === 1 ? 'ngày mai' : `${d} ngày nữa`; };

/** Ôn tập: mỗi lần một thẻ. Sai thì hẹn sớm, đúng thì hẹn xa dần theo FSRS. */
export default function Review({ cards }: { cards: Card[] }) {
  const p = useProgress();
  const [ready, setReady] = useState(false);
  const [queue, setQueue] = useState<string[]>([]);
  const [picked, setPicked] = useState(-1);
  const [tally, setTally] = useState({ right: 0, wrong: 0 });
  const head = useRef<HTMLHeadingElement>(null);
  const byId = useMemo(() => new Map(cards.map((c) => [c.id, c])), [cards]);
  useEffect(() => { setQueue(dueCards(store.get(), Date.now()).filter((k) => byId.has(k))); setReady(true); }, []);
  const card = byId.get(queue[0]);
  const options = useMemo(() => shuffle(card?.options ?? []), [card]);
  const done = tally.right + tally.wrong, mine = Object.entries(p.cards).filter(([k]) => byId.has(k));
  const next = (g: Grade) => { store.review(queue[0], g); setTally((t) => (g === 'again' ? { ...t, wrong: t.wrong + 1 } : { ...t, right: t.right + 1 })); setQueue((q) => q.slice(1)); setPicked(-1); setTimeout(() => head.current?.focus()); };

  if (!ready) return <p className="soft">Đang mở thẻ ôn</p>;
  if (!card) {
    const soon = mine.map(([, c]) => c.s.due).filter((t) => t > Date.now()).sort((a, b) => a - b);
    return (
      <div className="review-end">
        <h2 ref={head} tabIndex={-1}>{done ? 'Hết thẻ hôm nay' : mine.length ? 'Hôm nay chưa có thẻ nào tới hạn' : 'Chưa có thẻ nào'}</h2>
        {done > 0 && <p>Đúng {tally.right}, sai {tally.wrong}. Thẻ sai sẽ quay lại sớm.</p>}
        {mine.length === 0 ? <p>Mỗi câu hỏi bạn trả lời trong bài sẽ tự thành một thẻ ôn. Học một bài rồi quay lại đây vào ngày mai.</p>
          : <p>Bạn có {mine.length} thẻ. {soon.length > 0 && <>Thẻ tiếp theo tới hạn {when(soon[0])}.</>}</p>}
      </div>
    );
  }
  const right = picked >= 0 && options[picked].ok;
  return (
    <section className="review" aria-label="Thẻ ôn">
      <p className="soft">Còn {queue.length} thẻ. Từ bài <a href={card.href}>{card.title}</a></p>
      <h2 ref={head} tabIndex={-1}><Rich text={card.q} /></h2>
      {card.code && <pre className="code-static">{card.code}</pre>}
      <div className="choice-options" role="group" aria-label="Đáp án">
        {options.map((o, k) => <button key={o.t} type="button" disabled={picked >= 0} className={picked < 0 ? '' : o.ok ? 'ok' : k === picked ? 'no' : ''} onClick={() => setPicked(k)}><Rich text={o.t} />{picked >= 0 && (o.ok ? <b>đáp án đúng</b> : k === picked ? <b>bạn chọn</b> : null)}</button>)}
      </div>
      <div role="status">{picked >= 0 && <p className={`why ${right ? 'ok' : 'no'}`}><b>{right ? 'Đúng.' : 'Chưa đúng.'}</b> <Rich text={options[picked].why} />{!right && <> <Rich text={options.find((o) => o.ok)!.why} /></>}</p>}</div>
      {picked >= 0 && (right
        ? <div className="row"><span>Bạn nhớ câu này</span><button type="button" className="btn-quiet" onClick={() => next('hard')}>Khó khăn</button><button type="button" className="btn-main" onClick={() => next('good')}>Bình thường</button><button type="button" className="btn-quiet" onClick={() => next('easy')}>Rất dễ</button></div>
        : <button type="button" className="btn-main" onClick={() => next('again')}>Thẻ tiếp theo</button>)}
    </section>
  );
}
