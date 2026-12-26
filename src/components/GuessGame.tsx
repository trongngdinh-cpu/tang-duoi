import { useState } from 'react';
import { worstCompares } from '../lib/algos/binarySearch';

const N = 100;
/** Trò đoán số, để tự tìm ra cách bỏ đi một nửa */
export default function GuessGame() {
  const [secret, setSecret] = useState(() => 73);
  const [log, setLog] = useState<{ g: number; r: 'thấp' | 'cao' | 'đúng' }[]>([]);
  const [v, setV] = useState('');
  const lo = Math.max(0, ...log.filter((l) => l.r === 'thấp').map((l) => l.g)) + 1;
  const hi = Math.min(N + 1, ...log.filter((l) => l.r === 'cao').map((l) => l.g)) - 1;
  const won = log.at(-1)?.r === 'đúng';
  const g = Number(v), ok = Number.isInteger(g) && g >= 1 && g <= N && v !== '';
  const guess = () => { if (!ok || won) return; setLog([...log, { g, r: g < secret ? 'thấp' : g > secret ? 'cao' : 'đúng' }]); setV(''); };
  const again = () => { setSecret(1 + Math.floor(Math.random() * N)); setLog([]); setV(''); };
  const best = worstCompares(N);
  return (
    <section className="game" aria-label="Trò đoán số">
      <p>Tôi giữ một số từ 1 đến {N}. Bạn đoán, tôi chỉ nói cao hay thấp.</p>
      <div className="game-bar" aria-hidden="true"><span style={{ clipPath: `inset(0 ${(100 * (N - hi)) / N}% 0 ${(100 * (lo - 1)) / N}%)` }} /></div>
      <p className="soft">{won ? `Trúng số ${secret}.` : `Số đó nằm trong khoảng ${lo} đến ${hi}, còn ${hi - lo + 1} khả năng.`}</p>
      <form onSubmit={(e) => { e.preventDefault(); guess(); }}>
        <label htmlFor="guess">Số bạn đoán</label>
        <input id="guess" className="mono" inputMode="numeric" autoComplete="off" value={v} disabled={won} onChange={(e) => setV(e.target.value)} />
        {won ? <button type="button" className="btn-main" onClick={again}>Chơi lại</button> : <button type="submit" className="btn-main" disabled={!ok}>Đoán</button>}
      </form>
      <p role="status">{won ? (log.length <= best ? `${log.length} lần. Nếu luôn đoán số ở giữa, bạn không bao giờ cần quá ${best} lần.` : `${log.length} lần. Thử ván nữa, lần này luôn đoán số ở giữa khoảng còn lại.`)
        : log.length ? `Số ${log.at(-1)!.g} ${log.at(-1)!.r} quá.` : ''}</p>
      {log.length > 0 && <ol className="game-log">{log.map((l, i) => <li key={i}><b className="mono">{l.g}</b> {l.r}</li>)}</ol>}
    </section>
  );
}
