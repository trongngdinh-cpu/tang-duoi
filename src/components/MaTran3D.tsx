import { useMemo, useState } from 'react';
import Canh3D from './Canh3D';
import { Stage } from './Player';

const MAU: Record<string, number[][]> = {
  'Giữ nguyên': [[1, 0, 0], [0, 1, 0], [0, 0, 1]], 'Phóng to theo x': [[2, 0, 0], [0, 1, 0], [0, 0, 1]], 'Quay 90° quanh z': [[0, -1, 0], [1, 0, 0], [0, 0, 1]],
  'Kéo nghiêng': [[1, 0, 1], [0, 1, 0], [0, 0, 1]], 'Lật gương': [[-1, 0, 0], [0, 1, 0], [0, 0, 1]], 'Ép dẹt': [[1, 0, 0], [0, 1, 0], [0, 0, 0]], 'Ép dẹt, khó thấy': [[1, 1, 2], [0, 1, 1], [1, 0, 1]],
};
export const det3 = (m: number[][]) => m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
const vi = (n: number) => String(Number(n.toFixed(2))).replace('.', ',').replace('-', '−');
/** Bản 2D: nhìn thẳng từ trên xuống mặt phẳng xy */
function Phang({ m }: { m: number[][] }) {
  const P = (x: number, y: number) => `${150 + (m[0][0] * x + m[0][1] * y) * 42},${150 - (m[1][0] * x + m[1][1] * y) * 42}`, D = [-3, -2, -1, 0, 1, 2, 3];
  return (
    <svg className="ban-do" viewBox="0 0 300 300" role="img" aria-label="Lưới ô vuông trên mặt phẳng xy sau khi nhân với ma trận">
      {D.map((k) => <g key={k} stroke="var(--s-line)"><path d={`M${150 + k * 42} 0V300M0 ${150 + k * 42}H300`} /></g>)}
      {D.map((k) => <g key={'m' + k} stroke="var(--zone)" opacity=".55" fill="none"><polyline points={`${P(k, -3)} ${P(k, 3)}`} /><polyline points={`${P(-3, k)} ${P(3, k)}`} /></g>)}
      <polygon points={`${P(0, 0)} ${P(1, 0)} ${P(1, 1)} ${P(0, 1)}`} fill="var(--zone)" opacity=".35" />
      <polyline points={`${P(0, 0)} ${P(1, 0)}`} stroke="var(--hot)" strokeWidth="4" /><polyline points={`${P(0, 0)} ${P(0, 1)}`} stroke="#fff" strokeWidth="4" />
    </svg>
  );
}

export default function MaTran3D() {
  const [m, setM] = useState(MAU['Phóng to theo x']), [t, setT] = useState(1), [chu, setChu] = useState(m.map((r) => r.map(String)));
  const nay = useMemo(() => m.map((r, i) => r.map((x, j) => (i === j ? 1 : 0) * (1 - t) + x * t)), [m, t]), d = det3(m);
  const dat = (x: number[][]) => { setM(x); setChu(x.map((r) => r.map(String))); };
  const go = (i: number, j: number, v: string) => { const c = chu.map((r) => [...r]); c[i][j] = v; setChu(c); const n = Number(v.replace(',', '.')); if (v.trim() && Number.isFinite(n) && Math.abs(n) <= 5) setM(m.map((r, a) => r.map((x, b) => (a === i && b === j ? n : x)))); };
  return (
    <Stage label="Ma trận biến đổi không gian" onKeyDown={() => {}}>
      <div className="stage-data"><div className="presets" role="group" aria-label="Ma trận mẫu">{Object.entries(MAU).map(([k, v]) => <button key={k} type="button" className="btn-line slim" aria-pressed={v.every((r, i) => r.every((x, j) => x === m[i][j]))} onClick={() => dat(v)}>{k}</button>)}</div></div>
      <div className="stage-body">
        <div className="stage-view"><Canh3D tai={() => import('./canh/maTran').then((x) => x.tao)} s={nay} label="Khối lập phương đơn vị sau khi nhân với ma trận" phang={<Phang m={nay} />} /></div>
        <div className="stage-side">
          <fieldset className="ma-tran"><legend>Ma trận, mỗi cột là nơi một trục đi tới</legend>{['x', 'y', 'z'].map((k, i) => <b key={k} className={`c${i}`}>{k}</b>)}{chu.flatMap((r, i) => r.map((v, j) => <input key={`${i}${j}`} className="mono" aria-label={`Hàng ${i + 1}, cột ${j + 1}`} inputMode="decimal" value={v} onChange={(e) => go(i, j, e.target.value)} />))}</fieldset>
          <label className="thanh" htmlFor="mt-t">Đi từ lúc đầu tới kết quả<input id="mt-t" type="range" min={0} max={1} step={0.02} value={t} onChange={(e) => setT(Number(e.target.value))} aria-valuetext={`${Math.round(t * 100)}%`} /></label>
          <dl className="vars"><div className="hot"><dt>det</dt><dd>{vi(d)}</dd></div></dl>
          <p aria-live="polite">{Math.abs(d) < 1e-9 ? 'Khối bị ép dẹt, thể tích bằng 0. Hai điểm khác nhau có thể rơi vào cùng một chỗ nên không quay ngược lại được.' : `Thể tích khối gấp ${vi(Math.abs(d))} lần lúc đầu.${d < 0 ? ' Dấu âm nghĩa là không gian bị lật như soi gương.' : ''}`}</p>
        </div>
      </div>
    </Stage>
  );
}
