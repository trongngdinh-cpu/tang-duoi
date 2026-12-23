import { useCallback, useEffect, useRef, useState, type KeyboardEvent, type ReactNode } from 'react';
import type { BaseFrame } from '../lib/types';

/** Bộ điều khiển dùng chung cho mọi minh họa: chạy, dừng, tiến, lùi, tua, đoán trước. */
export function usePlayer<F extends BaseFrame>(frames: F[]) {
  const [i, setI] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [speed, setSpeed] = useState(2);
  const [guess, setGuess] = useState(true);
  const [feedback, setFeedback] = useState('');
  const last = Math.max(0, frames.length - 1);
  const at = Math.min(i, last);
  const frame = frames[at];
  const asking = guess && !!frame?.ask;

  const seen = useRef(frames);
  if (seen.current !== frames) { seen.current = frames; setI(0); setPlaying(false); setFeedback(''); }

  const go = useCallback((k: number) => { setI(Math.max(0, Math.min(last, k))); setFeedback(''); setPlaying(false); }, [last]);
  useEffect(() => {
    if (!playing) return;
    if (at >= last || asking) { setPlaying(false); return; }
    const t = setTimeout(() => { setI(at + 1); setFeedback(''); }, 2600 / speed);
    return () => clearTimeout(t);
  }, [playing, at, last, asking, speed]);

  const answer = (k: number) => {
    const o = frame.ask!.options[k];
    if (o.ok) go(at + 1); else setFeedback(o.hint || 'Chưa đúng, thử lại.');
  };
  const toggle = () => { if (playing) return setPlaying(false); setFeedback(''); if (at === last) setI(0); setPlaying(true); };
  const onKeyDown = (e: KeyboardEvent) => {
    if (/^(INPUT|TEXTAREA|SELECT)$/.test((e.target as HTMLElement).tagName) || e.altKey || e.ctrlKey || e.metaKey) return;
    if (e.key === 'ArrowLeft') { e.preventDefault(); go(at - 1); }
    if (e.key === 'ArrowRight' && !asking) { e.preventDefault(); go(at + 1); }
  };
  return { frame, at, last, playing, speed, setSpeed, guess, setGuess: (g: boolean) => { setGuess(g); setFeedback(''); }, feedback, asking, go, answer, toggle, onKeyDown };
}
type P = ReturnType<typeof usePlayer>;

export function Narration({ p }: { p: P }) {
  return (
    <div className="say">
      <p aria-live="polite">{p.frame.say}</p>
      {p.asking && (
        <div className="ask">
          <strong>{p.frame.ask!.q}</strong>
          <div className="ask-options">
            {p.frame.ask!.options.map((o, k) => <button key={o.label} type="button" className="btn-light" onClick={() => p.answer(k)}>{o.label}</button>)}
          </div>
          <span className="ask-hint" role="status">{p.feedback}</span>
        </div>
      )}
    </div>
  );
}

export function Transport({ p, id }: { p: P; id: string }) {
  return (
    <div className="transport-wrap"><div className="transport">
      <div className="transport-main">
        <button type="button" className="btn-line" disabled={p.at === 0} onClick={() => p.go(p.at - 1)}>Lùi</button>
        <button type="button" className="btn-hot" onClick={p.toggle}>{p.playing ? 'Dừng' : 'Chạy'}</button>
        <button type="button" className="btn-line" disabled={p.at === p.last || p.asking} onClick={() => p.go(p.at + 1)}>Tiến</button>
      </div>
      <div className="transport-seek">
        <input type="range" aria-label="Bước đang xem" min={0} max={p.last} value={p.at} onChange={(e) => p.go(Number(e.target.value))} />
        <span className="mono" data-testid="pos">{p.at + 1}/{p.last + 1}</span>
      </div>
 </div><div className="transport-options">
      <label className="transport-speed" htmlFor={`${id}-speed`}>Tốc độ<input id={`${id}-speed`} type="range" min={1} max={5} value={p.speed} onChange={(e) => p.setSpeed(Number(e.target.value))} /></label>
      <label className="transport-guess"><input type="checkbox" checked={p.guess} onChange={(e) => p.setGuess(e.target.checked)} />Đoán trước khi chạy</label>
    </div></div>
  );
}

/** Lời kể và nút điều khiển đi cùng nhau, dính ở đáy màn hình: hình cao tới đâu cũng vừa xem vừa đọc được */
export const Dock = ({ p, id }: { p: P; id: string }) => <div className="dock"><Narration p={p} /><Transport p={p} id={id} /></div>;

export const Stage = ({ label, onKeyDown, children }: { label: string; onKeyDown: (e: KeyboardEvent) => void; children: ReactNode }) => (
  <section className="stage" aria-label={label} onKeyDown={onKeyDown}>{children}</section>
);
