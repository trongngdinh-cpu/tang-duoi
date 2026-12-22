import { useMemo, useState, type MouseEvent } from 'react';
import { descent, METHODS, SURFACES, type Method, type Surface } from '../lib/algos/descent';
import Canh3D from './Canh3D';
import { Narration, Stage, Transport, usePlayer } from './Player';

const at = (v: number) => ((v + 3) / 6) * 300, vi = (n: number, d = 2) => String(Number(n.toFixed(d))).replace('.', ',').replace('-', '−');
/** Bản đồ nhìn từ trên xuống: ô càng sáng thì loss càng cao. Bấm vào để chọn chỗ xuất phát. */
function BanDo({ s, path, pick }: { s: Surface; path: [number, number, number][]; pick: (p: [number, number]) => void }) {
  const o = useMemo(() => { const v = Array.from({ length: 900 }, (_, k) => s.f(-2.9 + (k % 30) * 0.2, 2.9 - Math.floor(k / 30) * 0.2)), lo = Math.min(...v), hi = Math.max(...v); return v.map((z) => Math.floor(Math.sqrt((z - lo) / (hi - lo)) * 9) / 9); }, [s]);
  const click = (e: MouseEvent<SVGSVGElement>) => { const r = e.currentTarget.getBoundingClientRect(); pick([Number((((e.clientX - r.left) / r.width) * 6 - 3).toFixed(1)), Number((3 - ((e.clientY - r.top) / r.height) * 6).toFixed(1))]); };
  return (
    <svg className="ban-do" viewBox="0 0 300 300" role="img" aria-label="Bản đồ loss nhìn từ trên xuống, chỗ tối là đáy" onClick={click}>
      {o.map((a, k) => <rect key={k} x={(k % 30) * 10} y={Math.floor(k / 30) * 10} width="10.3" height="10.3" fill="var(--zone)" opacity={0.08 + a * 0.75} />)}
      <polyline points={path.map(([x, y]) => `${at(x)},${300 - at(y)}`).join(' ')} fill="none" stroke="#fff" strokeWidth="2" />
      {path.map(([x, y], i) => <circle key={i} cx={at(x)} cy={300 - at(y)} r={i === path.length - 1 ? 7 : 3} fill={i === path.length - 1 ? 'var(--hot)' : '#fff'} stroke="var(--dark)" />)}
    </svg>
  );
}

export default function MatLoss({ methods = false }: { methods?: boolean }) {
  const [k, setK] = useState(methods ? 'hep' : 'bat'), s = SURFACES[k], [lr, setLr] = useState(s.lr), [m, setM] = useState<Method>('gd'), [from, setFrom] = useState(s.from);
  const frames = useMemo(() => descent(s, m, lr, from), [s, m, lr, from]), p = usePlayer(frames), f = p.frame, state = useMemo(() => ({ s, path: f.path }), [s, f]);
  const chon = (x: string) => { setK(x); setLr(SURFACES[x].lr); setFrom(SURFACES[x].from); };
  return (
    <Stage label="Mặt loss và viên bi lăn xuống" onKeyDown={p.onKeyDown}>
      <div className="stage-data">
        <div className="presets" role="group" aria-label="Mặt loss">{Object.entries(SURFACES).map(([x, v]) => <button key={x} type="button" className="btn-line slim" aria-pressed={x === k} onClick={() => chon(x)}>{v.ten}</button>)}<button type="button" className="btn-line slim" onClick={() => { chon('bat'); setLr(1.05); }}>Learning rate quá lớn</button></div>
        {methods && <div className="presets" role="group" aria-label="Cách đi">{Object.entries(METHODS).map(([x, v]) => <button key={x} type="button" className="btn-line slim" aria-pressed={x === m} onClick={() => setM(x as Method)}>{v}</button>)}</div>}
        <label className="thanh" htmlFor="ml-lr">Learning rate <b className="mono">{vi(lr)}</b><input id="ml-lr" type="range" min={0.01} max={1.1} step={0.01} value={lr} onChange={(e) => setLr(Number(e.target.value))} /></label>
        {([0, 1] as const).map((i) => <label key={i} className="thanh" htmlFor={`ml-${i}`}>{i ? 'y' : 'x'} lúc đầu <b className="mono">{vi(from[i], 2)}</b><input id={`ml-${i}`} type="range" min={-3} max={3} step={0.1} value={from[i]} onChange={(e) => setFrom(i ? [from[0], Number(e.target.value)] : [Number(e.target.value), from[1]])} /></label>)}
      </div>
      <div className="stage-body">
        <div className="stage-view"><Canh3D tai={() => import('./canh/loss').then((x) => x.tao)} s={state} label={`Mặt loss ${s.ten}`} phang={<BanDo s={s} path={f.path} pick={setFrom} />} /></div>
        <div className="stage-side">
          <p className="stage-caption">loss(x, y) = {s.cong}</p>
          <dl className="vars">{([['x', f.x], ['y', f.y], ['loss', f.z]] as const).map(([a, b]) => <div key={a} className={a === 'loss' ? 'hot' : ''}><dt>{a}</dt><dd>{Math.abs(b) > 999 ? b.toExponential(1) : vi(b)}</dd></div>)}</dl>
          <p className="stage-caption">Loss qua từng bước</p>
          <div className="cot-loss" aria-hidden="true">{frames.map((x, i) => <span key={i} className={i === p.at ? 'now' : i < p.at ? '' : 'sau'} style={{ height: `${Math.max(2, Math.min(100, (x.z / Math.max(frames[0].z, 1e-9)) * 70))}%` }} />)}</div>
        </div>
      </div>
      <Narration p={p} /><Transport p={p} id="ml" />
    </Stage>
  );
}
