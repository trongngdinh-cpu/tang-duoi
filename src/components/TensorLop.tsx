import { useMemo, useState } from 'react';
import { chu, khung, lopCua, MANG, type Lop, type Mang } from '../lib/algos/tensor';
import Canh3D from './Canh3D';
import { Narration, Stage, Transport, usePlayer } from './Player';

const dai = (n: number) => 14 + Math.log2(Math.max(1, n)) * 11;
const Phang = ({ lop, at }: { lop: Lop[]; at: number }) => <div className="tensor-2d" role="img" aria-label={`Shape qua ${lop.length} lớp, đang ở ${lop[at].ten} ${chu(lop[at].shape)}`}>{lop.map((l, i) => <div key={i} className={i === at ? 'now' : i < at ? 'qua' : ''}><span style={{ width: dai(l.shape.at(-2) ?? 1) * 0.6, height: dai(l.shape.at(-1)!), boxShadow: l.shape.length === 3 ? '3px -3px 0 var(--s-panel), 4px -4px 0 currentColor, 7px -7px 0 var(--s-panel), 8px -8px 0 currentColor' : undefined }} /></div>)}</div>;
const THANH: Record<Mang, [string, number, number, number]> = { mlp: ['Số ảnh mỗi batch', 1, 128, 32], cnn: ['Cỡ bộ lọc', 1, 7, 3], gpt: ['Số token', 1, 64, 10] };

/** Tensor đi qua từng lớp của ba loại mạng. Đoán shape trước khi bước tới. */
export default function TensorLop({ mang = 'mlp' }: { mang?: Mang }) {
  const [m, setM] = useState<Mang>(mang), [n, setN] = useState(THANH[mang][3]), lop = useMemo(() => lopCua(m, n), [m, n]), frames = useMemo(() => khung(lop), [lop]), p = usePlayer(frames), at = Math.min(p.frame.at, lop.length - 1), state = useMemo(() => ({ lop, at }), [lop, at]), [nhan, lo, hi] = THANH[m];
  return (
    <Stage label="Tensor đi qua các lớp" onKeyDown={p.onKeyDown}>
      <div className="stage-data">
        <div className="presets" role="group" aria-label="Loại mạng">{(Object.keys(MANG) as Mang[]).map((k) => <button key={k} type="button" className="btn-line slim" aria-pressed={k === m} onClick={() => { setM(k); setN(THANH[k][3]); }}>{MANG[k].ten}</button>)}</div>
        <label className="thanh" htmlFor="tl-n">{nhan} <b className="mono">{n}</b><input id="tl-n" type="range" min={lo} max={hi} value={n} onChange={(e) => setN(Number(e.target.value))} /></label>
      </div>
      <div className="stage-body">
        <div className="stage-view"><Canh3D tai={() => import('./canh/tensor').then((x) => x.tao)} s={state} label={`Các tensor của ${MANG[m].ten}`} phang={<Phang lop={lop} at={at} />} /></div>
        <div className="stage-side"><ol className="lines shapes">{lop.map((l, i) => <li key={i} className={i === at ? 'now' : ''} aria-current={i === at ? 'step' : undefined}><span>{l.ten}</span><code>{i <= at ? chu(l.shape) : '?'}</code></li>)}</ol></div>
      </div>
      <Narration p={p} /><Transport p={p} id="tl" />
    </Stage>
  );
}
