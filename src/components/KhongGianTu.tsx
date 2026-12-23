import { useMemo, useState } from 'react';
import data from '../data/khong-gian-tu.json';
import Canh3D from './Canh3D';
import { Stage } from './Player';

interface Diem { tu: string; nhom: number; x: number[]; gan: [string, number][] }
const diem = data.diem as unknown as Diem[], MAU = ['#8cc8ff', '#ffd27a', '#b9a7ff', '#8fe0b0', '#f2a7c3', '#ff9d7a'];
const Phang = ({ chon, gan }: { chon: number; gan: number[] }) => <svg className="tu-2d" viewBox="-1.25 -1.15 2.5 2.3" role="img" aria-label="Các từ nhìn từ trên xuống">
  {gan.map((j) => <line key={j} x1={diem[chon].x[0]} y1={-diem[chon].x[1]} x2={diem[j].x[0]} y2={-diem[j].x[1]} stroke="var(--hot)" strokeWidth="0.008" />)}
  {diem.map((d, i) => <g key={d.tu} fill={i === chon ? 'var(--hot)' : MAU[d.nhom]}><circle cx={d.x[0]} cy={-d.x[1]} r={i === chon ? 0.04 : 0.02} /><text x={d.x[0]} y={-d.x[1] - 0.04} fontSize={i === chon ? 0.09 : 0.06} textAnchor="middle">{d.tu}</text></g>)}
</svg>;

/** Không gian embedding tính từ chính các bài học của web. Chọn một từ, xem hàng xóm, đoán xem hai từ gần nhau tới mức nào. */
export default function KhongGianTu() {
  const [chon, setChon] = useState(() => diem.findIndex((d) => d.tu === 'queue')), [voi, setVoi] = useState<number | null>(null), [doan, setDoan] = useState<number | null>(null);
  const cos = data.cos[chon], d = diem[chon];
  const gan = useMemo(() => cos.map((c, i) => [c, i]).filter(([, i]) => i !== chon).sort((a, b) => b[0] - a[0]).slice(0, 4).map(([, i]) => i), [chon]);
  const state = useMemo(() => ({ diem, chon, gan, mau: MAU }), [chon, gan]);
  // Câu đoán: một hàng xóm thật và hai từ ở xa, xáo theo vị trí của từ đang chọn
  const cau = useMemo(() => { const xa = cos.map((c, i) => [c, i]).filter(([, i]) => i !== chon).sort((a, b) => a[0] - b[0]), o = [gan[0], xa[0][1], xa[6][1]]; return [o[chon % 3], o[(chon + 1) % 3], o[(chon + 2) % 3]]; }, [chon, gan]);
  const doi = (i: number) => { setChon(i); setDoan(null); if (i === voi) setVoi(null); };
  return (
    <Stage label="Không gian embedding" onKeyDown={() => {}}>
      <div className="stage-data"><p className="plot-key">{data.nhom.map((n, k) => <span key={n} style={{ color: MAU[k] }}>● {n}</span>)}</p></div>
      <div className="stage-body">
        <div className="stage-view"><Canh3D tai={() => import('./canh/khongGian').then((x) => x.tao)} s={state} label={`${diem.length} từ trong không gian 3 chiều, đang chọn ${d.tu}`} phang={<Phang chon={chon} gan={gan} />} /></div>
        <div className="stage-side">
          <label className="chon-tu" htmlFor="kg-tu">Từ đang xem <select id="kg-tu" value={chon} onChange={(e) => doi(Number(e.target.value))}>{data.nhom.map((n, k) => <optgroup key={n} label={n}>{diem.map((x, i) => x.nhom === k && <option key={x.tu} value={i}>{x.tu}</option>)}</optgroup>)}</select></label>
          {doan === null ? <div className="kg-doan"><p><b>Đoán trước:</b> từ nào gần “{d.tu}” nhất?</p>{cau.map((i) => <button key={i} type="button" className="btn-light" onClick={() => setDoan(i)}>{diem[i].tu}</button>)}</div> : <>
            <p role="status">{doan === gan[0] ? 'Đúng.' : `Chưa đúng, “${diem[doan].tu}” chỉ được ${cos[doan]}.`} Gần “{d.tu}” nhất trong cả bảng {data.tu} từ:</p>
            <ol className="kg-gan">{d.gan.map(([t, c]) => <li key={t}><span>{t}</span><i style={{ width: `${Math.max(2, c * 100)}%` }} /><b className="mono">{c}</b></li>)}</ol></>}
          <label className="chon-tu" htmlFor="kg-voi">Đo với <select id="kg-voi" value={voi ?? ''} onChange={(e) => setVoi(e.target.value === '' ? null : Number(e.target.value))}><option value="">chọn một từ</option>{diem.map((x, i) => i !== chon && <option key={x.tu} value={i}>{x.tu}</option>)}</select></label>
          {voi !== null && <p role="status">cosine({d.tu}, {diem[voi].tu}) = <b className="mono">{cos[voi]}</b></p>}
        </div>
      </div>
      <div className="say"><p>Vector tính từ {data.cau.toLocaleString('vi-VN')} câu trong chính các bài học của web này, mỗi từ 64 số. Ba chiều bạn thấy chỉ giữ được {Math.round(data.giu * 100)}% thông tin, nên hai từ trông gần trên hình chưa chắc gần thật. Danh sách bên cạnh đo bằng đủ 64 chiều.</p></div>
    </Stage>
  );
}
