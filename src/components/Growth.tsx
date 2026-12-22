/** Số phép toán đếm được khi chạy thật, đặt cạnh bốn đường tăng quen thuộc */
const CURVES: [string, (n: number) => number][] = [['O(n²)', (n) => n * n], ['O(n log n)', (n) => n * Math.log2(Math.max(n, 1))], ['O(n)', (n) => n], ['O(log n)', (n) => Math.log2(Math.max(n, 1)) + 1]];
const fmt = (x: number) => String(x).replace(/\B(?=(\d{3})+(?!\d))/g, '\u00a0');
export default function Growth({ points, now }: { points: [number, number][]; now?: [number, number] }) {
  const N = points.at(-1)![0], peak = Math.max(...points.map((p) => p[1]), 4), top = [N, N * Math.log2(N) * 1.5, N * N].find((t) => t >= peak * 0.98) ?? peak;
  const X = (x: number) => 52 + (x / N) * 372, Y = (y: number) => 206 - (Math.min(y, top) / top) * 190;
  const labels = CURVES.map(([name, f]) => { let x = N; if (f(N) > top) { let a = 1, b = N; for (let i = 0; i < 40; i++) { const m = (a + b) / 2; if (f(m) > top) b = m; else a = m; } x = a; } return { name, x, y: Y(f(x)), cut: f(N) > top }; });
  const side = labels.filter((l) => !l.cut).sort((a, b) => a.y - b.y); for (let i = side.length - 2; i >= 0; i--) side[i].y = Math.min(side[i].y, side[i + 1].y - 17);
  let last = 999; const tops = labels.filter((l) => l.cut).sort((a, b) => b.x - a.x).map((l) => { const x = Math.min(X(l.x) - 4, last - 8); last = x - l.name.length * 8; return { ...l, tx: Math.max(x, l.name.length * 8 + 52) }; });
  return (
    <section className="growth">
      <div><h2>Đếm thật: dữ liệu dài thêm thì tốn thêm bao nhiêu</h2>
        <svg viewBox="0 0 520 236" role="img" aria-label={`Số phép toán theo n: ${points.map(([n, c]) => `n = ${n} thì ${c}`).join(', ')}`}>
          <path d="M52 12V206H424" className="g-axis" />
          {CURVES.map(([name, f]) => { const l = labels.find((q) => q.name === name)!; return <path key={name} className={name === 'O(n log n)' ? 'g-other dash' : 'g-other'} d={Array.from({ length: 60 }, (_, i) => 1 + (i / 59) * (l.x - 1)).map((x, i) => `${i ? 'L' : 'M'}${X(x).toFixed(1)} ${Y(f(x)).toFixed(1)}`).join('')} />; })}
          <path className="g-n" d={points.map(([n, c], i) => `${i ? 'L' : 'M'}${X(n).toFixed(1)} ${Y(c).toFixed(1)}`).join('')} />{points.map(([n, c]) => <circle key={n} cx={X(n)} cy={Y(c)} r="4" className="g-dot" />)}
          {now && now[0] <= N && now[0] > 0 && <path d={`M${X(now[0])} 206V${Y(now[1])}`} className="g-mark" />}
          <g className="g-text">{side.map((l) => <text key={l.name} x="430" y={Math.max(l.y, 16) + 4}>{l.name}</text>)}{tops.map((l) => <text key={l.name} x={l.tx} y="10" textAnchor="end">{l.name}</text>)}<text x="46" y="24" textAnchor="end">{fmt(Math.round(top))}</text><text x="46" y="210" textAnchor="end">0</text><text x="424" y="226" textAnchor="end">n = {N}</text></g>
        </svg>
      </div>
      <div><p className="soft">Đường đậm là số phép toán đếm được khi chạy đúng đoạn code trên với dữ liệu xấu nhất. Bốn đường mảnh là mốc để so.</p>
        <table className="double"><thead><tr><th scope="col">n</th><th scope="col">Số phép toán</th><th scope="col">So với dòng trên</th></tr></thead><tbody>{points.slice(-5).map(([n, c], i, a) => <tr key={n}><td>{n}</td><td>{fmt(c)}</td><td>{i && a[i - 1][1] ? `gấp ${(c / a[i - 1][1]).toFixed(1).replace('.', ',')}` : ''}</td></tr>)}</tbody></table>
      </div>
    </section>
  );
}
