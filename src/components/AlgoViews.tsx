import type { CSSProperties, ReactNode } from 'react';
import type { V, ViewSpec } from '../lib/algoTypes';
/** Phần vẽ của AlgoLab. Mỗi kiểu dữ liệu một cách vẽ, chỉ đọc số liệu có sẵn trong từng bước. */
const has = (xs: V[] | undefined, x: V) => !!xs?.includes(x);
const Empty = ({ children }: { children: ReactNode }) => <p className="stage-empty">{children}</p>;
const kindOf = (v: any, k: number) => (has(v.off, k) ? 'off' : has(v.hot, k) ? 'mid' : has(v.done, k) ? 'found' : v.on ? (k >= v.on[0] && k <= v.on[1] ? 'on' : 'off') : 'idle');

function Row({ v, bars }: { v: any; bars: boolean }) {
  const n = v.a.length, tags = (k: number) => v.p.filter(([, i]: [string, number]) => i === k).map(([s]: [string]) => s);
  if (!n) return <Empty>rỗng</Empty>;
  const nums = v.a.map(Number), top = Math.max(1, ...nums.map(Math.abs)), low = bars ? Math.max(0, ...nums.map((x: number) => -x)) / top * 60 : 0, high = low ? 60 : 96, out = v.p.filter(([, i]: [string, number]) => i < 0 || i >= n);
  return (
    <>
      <div className={`cells ${bars ? 'bars' : ''} ${n > 16 ? 'many' : ''}`} style={{ '--n': n } as CSSProperties}>
        {v.a.map((x: V, k: number) => { const kind = kindOf(v, k), t = tags(k); return (
          <div className="cell" key={k}>
            <span className={`cell-box ${kind}`} data-state={kind} style={bars ? { height: 24 + (Math.abs(nums[k]) / top) * high, ...(low && { marginBottom: nums[k] < 0 ? low - (Math.abs(nums[k]) / top) * high : low + 24 }) } : undefined}>{x}</span>
            <span className="cell-i">{k}</span><span className="cell-tag">{t.join(' ')}</span>
          </div>); })}
      </div>
      {out.length > 0 && <p className="stage-out">{out.map(([s, i]: [string, number]) => `${s} = ${i}, ngoài dãy`).join('. ')}</p>}
    </>
  );
}

function Grid({ v, heat }: { v: any; heat: boolean }) {
  if (!v.m.length) return <Empty>rỗng</Empty>;
  const flat = v.m.flat().map(Number).filter(Number.isFinite), hi = Math.max(...flat), lo = Math.min(...flat);
  const at = (l: number[][], r: number, c: number) => l.some(([a, b]) => a === r && b === c);
  return (
    <div className="grid-wrap" tabIndex={0} role="group" aria-label="Bảng"><table className="grid">
      {v.cols.length > 0 && <thead><tr>{v.rows.length > 0 && <td />}{v.cols.map((c: string, i: number) => <th key={i} scope="col">{c}</th>)}</tr></thead>}
      <tbody>{v.m.map((row: V[], r: number) => <tr key={r}>{v.rows.length > 0 && <th scope="row">{v.rows[r]}</th>}{row.map((x, c) => {
        const s = v.o && v.o[0] === r && v.o[1] === c ? 'mid' : at(v.from, r, c) ? 'on' : at(v.done, r, c) ? 'found' : '';
        const a = heat && typeof x === 'number' ? (lo < 0 ? Math.abs(x) / Math.max(Math.abs(hi), Math.abs(lo), 1e-9) : hi > lo ? (x - lo) / (hi - lo) : 0.5) : 0;
        return <td key={c} className={s} style={heat && !s ? { background: `color-mix(in srgb, ${Number(x) < 0 ? 'var(--hot)' : 'var(--zone)'} ${Math.round(a * 78)}%, var(--dark))`, color: Math.round(a * 78) > (Number(x) < 0 ? 60 : 55) ? '#000' : '#fff' } : undefined}>{x === 'None' ? '' : x}</td>;
      })}</tr>)}</tbody>
    </table></div>
  );
}

const Tip = ({ id }: { id: string }) => <defs>{['', '-hot'].map((k) => <marker key={k} id={id + k} viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" className={`tip${k}`} /></marker>)}</defs>;
const cut = (x: V, n = 7) => { const s = String(x); return s.length > n ? s.slice(0, n - 1) + '…' : s; };

function Graph({ v, id }: { v: any; id: string }) {
  const n = v.n.length;
  if (!n) return <Empty>đồ thị rỗng</Empty>;
  // Tên dài hơn 5 chữ thì mọi đỉnh thành viên thuốc cho đủ chỗ, ngắn thì giữ hình tròn
  const len = (k: V) => String(cut(k, 14)).length, wide = v.n.some((k: V) => len(k) > 5), half = (k: V) => (wide ? Math.max(20, len(k) * 4.6 + 11) : 20), most = Math.max(...v.n.map(half));
  const off = (k: V, ux: number, uy: number) => (wide ? Math.min(half(k) / Math.max(Math.abs(ux), 1e-6), 20 / Math.max(Math.abs(uy), 1e-6)) : 20);
  const R = Math.max(78, n * 21), auto = new Map<V, [number, number]>(v.n.map((k: V, i: number) => [k, [Math.cos((i / n) * 2 * Math.PI - Math.PI / 2) * (wide ? Math.max(R * 1.45, most * 2.4) : R * 1.45), Math.sin((i / n) * 2 * Math.PI - Math.PI / 2) * R]]));
  const pos = v.pos ? new Map<V, [number, number]>(v.pos.map(([k, p]: [V, number[]]) => [k, [p[0] * (wide ? most * 2 + 44 : 92), p[1] * 78]])) : auto, P = (k: V) => pos.get(k) ?? auto.get(k)!;
  const xs = v.n.map((k: V) => P(k)[0]), ys = v.n.map((k: V) => P(k)[1]), x0 = Math.min(...xs) - most - 24, y0 = Math.min(...ys) - 40, w = Math.max(...xs) - x0 + most + 24, h = Math.max(...ys) - y0 + 46, lab = new Map<V, V>(v.lab);
  const back = (a: V, b: V) => v.dir && v.e.some(([x, y]: V[]) => x === b && y === a);
  return (
    <svg className="net" viewBox={`${x0} ${y0} ${w} ${h}`} style={{ maxWidth: w * 1.25 }} role="img" aria-label={`Đồ thị ${n} đỉnh, ${v.e.length} cạnh`}><Tip id={id} />
      {v.e.map(([a, b, wt]: V[], i: number) => {
        const [x1, y1] = P(a), [x2, y2] = P(b), d = Math.hypot(x2 - x1, y2 - y1) || 1, ux = (x2 - x1) / d, uy = (y2 - y1) / d, s = back(a, b) ? 7 : 0;
        const on = v.ce && ((v.ce[0] === a && v.ce[1] === b) || (!v.dir && v.ce[0] === b && v.ce[1] === a)), tr = v.tree.some(([p, q]: V[]) => (p === a && q === b) || (!v.dir && p === b && q === a));
        const mx = (x1 + x2) / 2 - uy * s, my = (y1 + y2) / 2 + ux * s, p = off(a, ux, uy) + 1, q = off(b, ux, uy) + 3;
        return <g key={i} className={on ? 'e on' : tr ? 'e tree' : 'e'}><path d={`M${x1 + ux * p - uy * s} ${y1 + uy * p + ux * s}L${x2 - ux * q - uy * s} ${y2 - uy * q + ux * s}`} markerEnd={v.dir ? `url(#${id}${on ? '-hot' : ''})` : undefined} />{wt !== null && <><rect x={mx - 4 - String(wt).length * 4} y={my - 10} width={8 + String(wt).length * 8} height={19} /><text x={mx} y={my + 5}>{wt}</text></>}</g>;
      })}
      {v.n.map((k: V) => { const [x, y] = P(k), s = has(v.cur, k) ? 'mid' : has(v.done, k) ? 'found' : has(v.wait, k) ? 'on' : 'idle'; return <g key={k} className={`nd ${s}`} data-state={s}>{wide ? <rect x={x - half(k)} y={y - 20} width={half(k) * 2} height={40} rx={20} /> : <circle cx={x} cy={y} r="20" />}<text x={x} y={y + 5}>{cut(k, wide ? 14 : 5)}</text>{lab.has(k) && <text x={x} y={y + 37} className="lab">{cut(lab.get(k)!, 9)}</text>}</g>; })}
    </svg>
  );
}

type TNode = [number, V, (number | null)[], string];
function Tree({ nodes, root, bin, p = [], hot = [], done = [], small = {}, id }: { nodes: TNode[]; root: number | null; bin: boolean; p?: [string, number][]; hot?: number[]; done?: number[]; small?: Record<number, string>; id: string }) {
  if (root === null) return <Empty>cây rỗng</Empty>;
  const by = new Map(nodes.map((n) => [n[0], n])), at = new Map<number, [number, number]>();
  const wide = Math.max(1, ...nodes.map((n) => String(cut(n[1], 14)).length)), W = Math.max(40, wide * 9 + 22);
  let next = 0, deep = 0;
  const walk = (k: number, d: number): number => {
    const kids = by.get(k)![2]; deep = Math.max(deep, d); let x: number;
    if (bin) { if (kids[0] != null) walk(kids[0], d + 1); x = next++; if (kids[1] != null) walk(kids[1], d + 1); }
    else { const xs = kids.filter((c): c is number => c != null).map((c) => walk(c, d + 1)); x = xs.length ? (xs[0] + xs.at(-1)!) / 2 : next++; }
    at.set(k, [x * W + W / 2, d * 66 + 24]); return x;
  };
  walk(root, 0);
  const w = Math.max(next * W, 120), h = deep * 66 + (Object.keys(small).length ? 68 : 58);
  return (
    <svg className="net" viewBox={`0 0 ${w} ${h}`} style={{ maxWidth: Math.max(w * 1.15, 160) }} role="img" aria-label={`Cây có ${nodes.length} nút`} data-id={id}>
      {nodes.flatMap(([k, , kids]) => kids.filter((c): c is number => c != null && at.has(c)).map((c) => { const [x1, y1] = at.get(k)!, [x2, y2] = at.get(c)!, t = by.get(c)![3]; return <g key={c} className="e"><path d={`M${x1} ${y1 + 16}L${x2} ${y2 - 16}`} />{t && <><rect x={(x1 + x2) / 2 - 9} y={(y1 + y2) / 2 - 11} width={18} height={20} /><text x={(x1 + x2) / 2} y={(y1 + y2) / 2 + 5}>{t}</text></>}</g>; }))}
      {nodes.filter((n) => at.has(n[0])).map(([k, l]) => { const [x, y] = at.get(k)!, s = has(hot, k) ? 'mid' : has(done, k) ? 'found' : 'idle', tags = p.filter(([, i]) => i === k).map(([t]) => t).join(' '), bw = Math.max(32, String(cut(l, 14)).length * 9 + 14); return <g key={k} className={`nd ${s}`} data-state={s}><rect x={x - bw / 2} y={y - 16} width={bw} height={32} rx={16} /><text x={x} y={y + 5}>{cut(l, 14)}</text>{tags && <text x={x} y={y + 32} className="tag">{tags}</text>}{small[k] && <text x={x} y={y + 31} className="lab">{small[k]}</text>}</g>; })}
    </svg>
  );
}

function Linked({ v, id }: { v: any; id: string }) {
  if (!v.n.length) return <Empty>danh sách rỗng</Empty>;
  const W = 84, x = (k: number) => k * W + 14, w = v.n.length * W + 40, none = v.p.filter(([, k]: [string, number | null]) => k === null);
  return (
    <><svg className="net" viewBox={`0 0 ${w} 128`} style={{ maxWidth: w * 1.2 }} role="img" aria-label={`Danh sách liên kết ${v.n.length} nút`}><Tip id={id} />
      {v.n.map(([l, to]: [V, number | null], k: number) => { const tags = v.p.filter(([, i]: [string, number]) => i === k).map(([t]: [string]) => t); return (
        <g key={k} className={`nd ${tags.length ? 'on' : 'idle'}`}><rect x={x(k)} y={44} width={48} height={34} /><text x={x(k) + 24} y={66}>{cut(l, 5)}</text><text x={x(k) + 24} y={98} className="tag">{tags.slice(0, 2).join(' ')}</text><text x={x(k) + 24} y={116} className="tag">{tags.slice(2).join(' ')}</text>
          <g className="e">{to === null ? <text x={x(k) + 62} y={67}>∅</text> : to === k + 1 ? <path d={`M${x(k) + 48} 61H${x(to) - 2}`} markerEnd={`url(#${id})`} /> : <path d={`M${x(k) + 24} 44C${x(k) + 24} ${12} ${x(to) + 24} ${12} ${x(to) + 24} 42`} markerEnd={`url(#${id})`} />}</g></g>); })}
    </svg>{none.length > 0 && <p className="stage-out">{none.map(([t]: [string]) => `${t} = None`).join(', ')}</p>}</>
  );
}

const PAL = ['var(--zone)', 'var(--hot)', '#fff', '#b9a7ff'];
const ticks = (lo: number, hi: number) => [lo, (lo + hi) / 2, hi].map((t) => Number(t.toPrecision(3)));
function Plot({ v, points }: { v: any; points: boolean }) {
  const X: number[] = [], Y: number[] = [];
  const nums = (a: V[]) => a.map(Number), key = (items: [string, number, string][]) => items.length > 0 && <p className="plot-key">{items.map(([t, i, m]) => <span key={t} style={{ color: PAL[i % 4] }}>{m} {t}</span>)}</p>;
  if (points) { for (const [x, y] of v.pts) { X.push(Number(x)); Y.push(Number(y)); } for (const [x, y] of v.c) { X.push(Number(x)); Y.push(Number(y)); } }
  else for (const [, ys] of v.s as [string, V[]][]) { nums(ys).forEach((y, i) => { X.push(v.x.length ? Number(v.x[i]) : i); if (Number.isFinite(y)) Y.push(y); }); }
  if (!X.length) return <Empty>chưa có điểm nào</Empty>;
  let [x0, x1, y0, y1] = v.box ? nums(v.box) : [Math.min(...X), Math.max(...X), Math.min(...Y), Math.max(...Y)];
  if (x1 - x0 < 1e-9) x1 = x0 + 1; if (y1 - y0 < 1e-9) { y1 += 0.5; y0 -= 0.5; }
  if (points && !v.box) { const px = (x1 - x0) * 0.07, py = (y1 - y0) * 0.09; x0 -= px; x1 += px; y0 -= py; y1 += py; } else if (!points && y0 > 0 && y0 < y1 * 0.5) y0 = 0;
  const sx = (x: number) => 44 + ((x - x0) / (x1 - x0)) * 440, sy = (y: number) => 206 - ((Math.max(y0, Math.min(y1, y)) - y0) / (y1 - y0)) * 190, cls = [...new Set(v.pts?.map((p: V[]) => p[2]).filter((c: V) => c !== undefined))] as V[];
  const line = (a: number, b: number) => { const f = (x: number) => a * x + b; let l = x0, r = x1; if (a) { const p = (y0 - b) / a, q = (y1 - b) / a; l = Math.max(x0, Math.min(p, q)); r = Math.min(x1, Math.max(p, q)); } return l < r ? `M${sx(l)} ${sy(f(l))}L${sx(r)} ${sy(f(r))}` : ''; };
 return (<>
    {points ? key(cls.length > 1 ? cls.map((c, i) => [String(c), i, ['●', '■', '▲'][i % 3]]) : []) : key((v.s as [string, V[]][]).map(([name, ys], k) => { const z = nums(ys).filter(Number.isFinite).at(-1); return [`${name}${z === undefined ? '' : `: ${Number(z.toPrecision(3))}`}`, k, k ? '- -' : '—']; }))}
    <svg className="plot" viewBox="-12 0 520 236" role="img" aria-label="Biểu đồ của bước này">
      <path d="M44 12V206H488" className="axis" />
      {ticks(y0, y1).map((t) => <text key={'y' + t} x="38" y={sy(t) + 4} textAnchor="end">{t}</text>)}{ticks(x0, x1).map((t) => <text key={'x' + t} x={sx(t)} y="224" textAnchor="middle">{t}</text>)}
      {points ? <>
        {v.seg.map(([a, b, c, d]: number[], i: number) => <path key={i} d={`M${sx(a)} ${sy(b)}L${sx(c)} ${sy(d)}`} className="seg" />)}
        {v.lines.map(([a, b]: number[], i: number) => <path key={i} d={line(Number(a), Number(b))} className={`fit ${i ? 'dash' : ''}`} />)}
        {v.pts.map((p: V[], i: number) => { const x = sx(Number(p[0])), y = sy(Number(p[1])), k = Math.max(0, cls.indexOf(p[2])), hot = has(v.hot, i), st = { fill: hot ? '#fff' : PAL[k % 4], stroke: hot ? 'var(--hot)' : 'var(--s-bg)' }; return k % 3 === 0 ? <circle key={i} cx={x} cy={y} r={hot ? 8 : 5.5} style={st} strokeWidth={hot ? 4 : 1} /> : k % 3 === 1 ? <rect key={i} x={x - 5} y={y - 5} width={hot ? 14 : 10} height={hot ? 14 : 10} style={st} strokeWidth={hot ? 4 : 1} /> : <path key={i} d={`M${x} ${y - 7}L${x + 7} ${y + 5}H${x - 7}Z`} style={st} strokeWidth={hot ? 4 : 1} />; })}
        {v.c.map(([x, y]: number[], i: number) => <path key={i} d={`M${sx(x) - 9} ${sy(y)}H${sx(x) + 9}M${sx(x)} ${sy(y) - 9}V${sy(y) + 9}`} style={{ stroke: PAL[i % 4] }} className="cross" />)}
      </> : (v.s as [string, V[]][]).map(([name, ys], k) => { const ps = nums(ys).map((y, i) => [v.x.length ? Number(v.x[i]) : i, y]).filter((p) => Number.isFinite(p[1])); return <g key={name}><path d={ps.map(([x, y], i) => `${i ? 'L' : 'M'}${sx(x).toFixed(1)} ${sy(y).toFixed(1)}`).join('')} className="curve" style={{ stroke: PAL[k % 4], strokeDasharray: k ? `${8 - k * 2} 5` : undefined }} />{ps.length === 1 && <circle cx={sx(ps[0][0])} cy={sy(ps[0][1])} r="4" style={{ fill: PAL[k % 4] }} />}</g>; })}
    </svg></>
  );
}

/** Mặt phẳng có các mũi tên. Mỗi vector là [x, y, tên] hoặc [từ x, từ y, tới x, tới y, tên]. Hai trục cùng tỉ lệ để góc nhìn đúng. */
function Arrows({ v, id }: { v: any; id: string }) {
  const R = Number(v.r), k = 150 / R, X = (x: number) => 170 + x * k, Y = (y: number) => 160 - y * k, step = R > 12 ? 5 : R > 6 ? 2 : 1, lines = Array.from({ length: 2 * Math.floor(R / step) + 1 }, (_, i) => (i - Math.floor(R / step)) * step), m = v.m, M = (x: number, y: number) => `${X(m[0][0] * x + m[0][1] * y)} ${Y(m[1][0] * x + m[1][1] * y)}`;
  const ar = v.v.map((a: V[]) => (a.length >= 4 ? a : [0, 0, ...a])) as V[][];
  return (
    <svg className="net arrows2" viewBox="0 0 340 320" style={{ maxWidth: 520 }} role="img" aria-label={`Mặt phẳng có ${ar.length} vector: ${ar.map((a) => `${a[4] ?? ''} (${a[2]}, ${a[3]})`).join(', ')}`}>
      <defs>{PAL.map((c, i) => <marker key={i} id={`${id}m${i}`} viewBox="0 0 8 8" refX="6.5" refY="4" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M0 0L8 4L0 8z" style={{ fill: c }} /></marker>)}<clipPath id={`${id}c`}><rect x="10" y="0" width="320" height="320" /></clipPath></defs>
      <g clipPath={`url(#${id}c)`}>
        {lines.map((t) => <path key={t} d={`M${X(t)} 0V320M10 ${Y(t)}H330`} className={t ? 'g0' : 'g0 ax'} />)}
        {m && lines.map((t) => <path key={'m' + t} d={`M${M(t, -R)}L${M(t, R)}M${M(-R, t)}L${M(R, t)}`} className="g1" />)}
        {v.seg.map(([a, b, c, d]: number[], i: number) => <path key={i} d={`M${X(Number(a))} ${Y(Number(b))}L${X(Number(c))} ${Y(Number(d))}`} className="dash" />)}
        {v.pts.map((p: V[], i: number) => <circle key={i} cx={X(Number(p[0]))} cy={Y(Number(p[1]))} r="4.5" style={{ fill: PAL[p[2] === undefined ? 0 : Number(p[2]) % 4] }} />)}
        {ar.map((a, i) => { const [x1, y1, x2, y2] = a.slice(0, 4).map(Number), d = Math.hypot(x2 - x1, y2 - y1) || 1, hot = !v.hot.length || has(v.hot, i); return <g key={i} opacity={hot ? 1 : 0.45}><path d={`M${X(x1)} ${Y(y1)}L${X(x2)} ${Y(y2)}`} style={{ stroke: PAL[i % 4] }} className="vec" markerEnd={d * k > 6 ? `url(#${id}m${i % 4})` : undefined} /><text x={X(x2) + ((x2 - x1) / d) * 14} y={Y(y2) - ((y2 - y1) / d) * 14 + 5} style={{ fill: PAL[i % 4] }}>{a[4]}</text></g>; })}
      </g>
      <text x={330} y={Y(0) - 5} className="lab" textAnchor="end">{lines.at(-1)}</text>
    </svg>
  );
}

function Spans({ v }: { v: any }) {
  const all = [...v.iv, ...v.res].flatMap((x: V[]) => [Number(x[0]), Number(x[1])]);
  if (!all.length) return <Empty>chưa có khoảng nào</Empty>;
  const lo = Math.min(...all), hi = Math.max(...all, lo + 1), at = (x: number) => ((x - lo) / (hi - lo)) * 100;
  const bar = (x: V[], k: string, s: string) => <div key={k} className="span-row"><span className={`cell-box ${s}`} data-state={s} style={{ left: `${at(Number(x[0]))}%`, width: `${Math.max(at(Number(x[1])) - at(Number(x[0])), 1)}%` }}>{x[2] ?? `${x[0]}–${x[1]}`}</span></div>;
  return <div className="spans">{v.iv.map((x: V[], i: number) => bar(x, 'a' + i, has(v.hot, i) ? 'mid' : has(v.done, i) ? 'off' : 'on'))}{v.res.length > 0 && <><p className="stage-caption">Kết quả tới giờ</p>{v.res.map((x: V[], i: number) => bar(x, 'r' + i, 'found'))}</>}</div>;
}

export function AlgoView({ spec, v, id }: { spec: ViewSpec; v: any; id: string }) {
  const body = !v || v.an ? <Empty>chưa có</Empty>
    : spec.kind === 'day' || spec.kind === 'cot' ? <Row v={v} bars={spec.kind === 'cot'} />
    : spec.kind === 'bang' || spec.kind === 'nhiet' ? <Grid v={v} heat={spec.kind === 'nhiet'} />
    : spec.kind === 'chong' ? <div className="stack">{v.a.length ? v.a.map((x: V, i: number) => <span key={i} className={i === v.a.length - 1 ? 'top' : ''}>{x}</span>) : <span className="stage-empty">rỗng</span>}</div>
    : spec.kind === 'goi' ? <div className="stack">{v.calls.length ? v.calls.map((x: V, i: number) => <span key={i} className={i === v.calls.length - 1 ? 'top' : ''}>{x}</span>) : <span className="stage-empty">không còn lần gọi nào</span>}</div>
    : spec.kind === 'hang' ? <div className="queue">{v.a.length ? v.a.map((x: V, i: number) => <span key={i} className={(v.chon ? has(v.hot, i) : !i) ? 'top' : ''}>{x}</span>) : <span className="stage-empty">rỗng</span>}</div>
    : spec.kind === 'tu' ? (v.kv.length ? <dl className="kv">{v.kv.map(([k, x]: any[]) => <div key={k} className={has(v.hot, k) ? 'mid' : ''}><dt>{k}</dt><dd>{Array.isArray(x) ? (x.length ? x.map((y: V, i: number) => <i key={i}>{y}</i>) : <span className="stage-empty">rỗng</span>) : x}</dd></div>)}{v.more > 0 && <div><dt>còn</dt><dd>{v.more}</dd></div>}</dl> : <Empty>rỗng</Empty>)
    : spec.kind === 'dt' ? <Graph v={v} id={id} />
    : spec.kind === 'cay' || spec.kind === 'vun' ? <Tree nodes={v.n} root={v.root} bin={v.bin} p={v.p} hot={v.hot} done={v.done} id={id} />
    : spec.kind === 'caygoi' ? (() => { const kids = new Map<number, number[]>(); for (const c of v.nodes) if (c.p !== null) kids.set(c.p, [...(kids.get(c.p) ?? []), c.i]); const live = v.nodes.filter((c: any) => c.s === 'on').map((c: any) => c.i); return <Tree id={id} bin={false} root={v.nodes.length ? v.nodes[0].i : null} nodes={v.nodes.map((c: any) => [c.i, c.l, kids.get(c.i) ?? [], ''])} hot={live.slice(-1)} done={v.nodes.filter((c: any) => c.s === 'done').map((c: any) => c.i)} small={Object.fromEntries(v.nodes.filter((c: any) => c.r !== null).map((c: any) => [c.i, '→ ' + cut(c.r, 9)]))} />; })()
    : spec.kind === 'lk' ? <Linked v={v} id={id} />
    : spec.kind === 'duong' || spec.kind === 'diem' ? <Plot v={v} points={spec.kind === 'diem'} />
    : spec.kind === 'mui' ? <Arrows v={v} id={id} />
    : spec.kind === 'dai' ? <Spans v={v} />
    : spec.kind === 'thu' ? <ol className="chat">{v.m.map(([r, c]: string[], i: number) => <li key={i} data-role={r} className={i === v.m.length - 1 ? 'new' : ''}><b>{r}</b><span>{c}</span></li>)}</ol>
    : <pre className="out">{v.t || ' '}</pre>;
  return <div className={`aview aview-${spec.kind}`}>{spec.title && <p className="stage-caption">{spec.title}</p>}{body}</div>;
}
