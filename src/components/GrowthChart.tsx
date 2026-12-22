import { useState } from 'react';
import { worstCompares } from '../lib/algos/binarySearch';

const X = (x: number) => 40 + (x / 64) * 468, Y = (y: number) => 206 - (y / 64) * 194;
const curve = (fn: (x: number) => number, to: number) => Array.from({ length: 49 }, (_, i) => 1 + (i * (to - 1)) / 48)
  .map((x, i) => `${i ? 'L' : 'M'}${X(x).toFixed(1)} ${Y(Math.min(64, fn(x))).toFixed(1)}`).join('');
const D = { log: curve((x) => Math.log2(x) + 1, 64), n: curve((x) => x, 64), nlog: curve((x) => x * Math.log2(x), 16), sq: curve((x) => x * x, 8) };
const fmt = (x: number) => String(x).replace(/\B(?=(\d{3})+(?!\d))/g, '\u00a0');

export default function GrowthChart({ n }: { n: number }) {
  const [pow, setPow] = useState(6);
  const big = 10 ** pow;
  return (
    <section className="growth">
      <div>
        <h2>Dãy dài thêm, số lần so sánh gần như đứng yên</h2>
        <svg viewBox="0 0 520 236" role="img" aria-label="Số phép toán theo n, từ 1 đến 64. Đường O(log n) gần như nằm ngang, O(n) tăng đều, O(n log n) và O(n²) dốc đứng.">
          <path d="M40 12V206H508" className="g-axis" />
          <path d={D.sq} className="g-other" /><path d={D.nlog} className="g-other dash" />
          <path d={D.n} className="g-n" /><path d={D.log} className="g-log" />
          {n > 0 && <path d={`M${X(n)} 206V${Y(n)}`} className="g-mark" />}
          <g className="g-text"><text x="103" y="24">O(n²)</text><text x="176" y="24">O(n log n)</text><text x="4" y="22">64</text><text x="22" y="211">0</text><text x="508" y="228" textAnchor="end">n = 64</text></g>
          <text x="418" y="80" className="g-text n">O(n)</text><text x="508" y="176" textAnchor="end" className="g-text log">O(log n)</text>
          {n > 0 && <text x={Math.max(X(n), 96)} y="228" textAnchor="middle" className="g-text now">dãy ở trên: {n}</text>}
        </svg>
      </div>
      <div>
        <label htmlFor="g-big">Nếu dãy có <b className="mono">{fmt(big)}</b> số</label>
        <input id="g-big" type="range" min={1} max={9} value={pow} onChange={(e) => setPow(Number(e.target.value))} aria-valuetext={`${fmt(big)} số`} />
        <p className="g-row"><span>Tìm lần lượt, nhiều nhất</span><b className="mono n">{fmt(big)}</b></p>
        <p className="g-row"><span>Binary Search, nhiều nhất</span><b className="mono log">{worstCompares(big)}</b></p>
        <p className="soft">Dãy dài gấp đôi thì chỉ tốn thêm đúng một lần so sánh. Vì sao? Bước 9 sẽ hỏi lại.</p>
      </div>
    </section>
  );
}
