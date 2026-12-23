import { useEffect, useMemo, useRef, useState } from 'react';
import { chay, maHoa, nap, phanPhoi, rut, type GPT } from '../lib/algos/gpt';
import { Stage } from './Player';

const hien = (c: string) => (c === '\n' ? '↵' : c === ' ' ? '␣' : c);
let kho: Promise<GPT> | undefined;
const taiMau = () => (kho ??= fetch(`${import.meta.env.BASE_URL.replace(/\/$/, '')}/mo-hinh/kieu.json`).then((r) => { if (!r.ok) throw new Error(String(r.status)); return r.json(); }).then(nap));

/** Mini GPT thật, train trên Truyện Kiều, chạy ngay trong trang. `sinh`: viết tiếp từng ký tự. `chuy`: xem bảng chú ý của từng đầu. */
export default function KieuGPT({ xem }: { xem: 'sinh' | 'chuy' }) {
  const [m, setM] = useState<GPT | null>(null), [loi, setLoi] = useState(false), [chu, setChu] = useState(xem === 'sinh' ? 'trăm năm trong cõi người ta,\n' : 'cõi người ta,\nchữ tài'), [nhiet, setNhiet] = useState(0.8), [k, setK] = useState(20), [chayTiep, setChay] = useState(false), [lop, setLop] = useState(0), [dau, setDau] = useState(0), [dong, setDong] = useState<number | null>(null), goc = useRef<HTMLDivElement>(null);
  useEffect(() => { const o = new IntersectionObserver(([e]) => { if (e.isIntersecting) { o.disconnect(); taiMau().then(setM, () => { kho = undefined; setLoi(true); }); } }, { rootMargin: '300px' }); o.observe(goc.current!); return () => o.disconnect(); }, []);
  const ids = useMemo(() => { if (!m) return []; const i = maHoa(m, chu); return (i.length ? i : maHoa(m, '\n')).slice(xem === 'sinh' ? -m.T : -26); }, [m, chu]);
  const kq = useMemo(() => (m && ids.length ? chay(m, ids) : null), [m, ids]);
  const p = useMemo(() => (kq ? phanPhoi(kq.logits, nhiet, k) : []), [kq, nhiet, k]);
  const them = () => m && setChu((c) => c + m.chu[rut(p, Math.random())]);
  useEffect(() => { if (!chayTiep) return; if (chu.length > 600) { setChay(false); return; } const t = setTimeout(them, 60); return () => clearTimeout(t); }, [chayTiep, p]);
  const t = ids.length, a = kq?.chuY[lop][dau], o = 100 / (t + 1.4), hang = dong !== null && dong < t ? dong : t - 1;
  return (
    <Stage label={xem === 'sinh' ? 'Mini GPT viết tiếp Truyện Kiều' : 'Bảng chú ý của mini GPT'} onKeyDown={() => {}}>
      <div ref={goc} className="gpt">
        {!m && <p className="stage-empty">{loi ? 'Không tải được mô hình. Kiểm tra mạng rồi mở lại trang.' : 'Đang tải mô hình, khoảng nửa MB'}</p>}
        {m && xem === 'sinh' && <>
          <label className="gpt-chu" htmlFor="gpt-chu">Câu mở đầu, sửa được<textarea id="gpt-chu" rows={7} spellCheck={false} value={chu} onChange={(e) => { setChay(false); setChu(e.target.value.slice(0, 700)); }} /></label>
          <div className="gpt-nut"><button type="button" className="btn-hot" onClick={() => setChay(!chayTiep)}>{chayTiep ? 'Dừng' : 'Viết tiếp'}</button><button type="button" className="btn-line" disabled={chayTiep} onClick={them}>Một ký tự</button><button type="button" className="btn-line" onClick={() => { setChay(false); setChu('trăm năm trong cõi người ta,\n'); }}>Về đầu</button></div>
          <div className="gpt-thanh"><label className="thanh" htmlFor="gpt-nhiet">Nhiệt độ <b className="mono">{nhiet.toFixed(1)}</b><input id="gpt-nhiet" type="range" min={0.1} max={2} step={0.1} value={nhiet} onChange={(e) => setNhiet(Number(e.target.value))} /></label><label className="thanh" htmlFor="gpt-k">Chỉ giữ top-k <b className="mono">{k}</b><input id="gpt-k" type="range" min={1} max={40} value={k} onChange={(e) => setK(Number(e.target.value))} /></label></div>
          <p className="gpt-ten">Ký tự tiếp theo, 8 lựa chọn cao nhất trong {m.chu.length}</p>
          <ol className="kg-gan gpt-p">{p.slice(0, 8).map(([i, q]) => <li key={i}><span className="mono">{hien(m.chu[i])}</span><i style={{ width: `${q * 100}%` }} /><b className="mono">{(q * 100).toFixed(1)}%</b></li>)}</ol>
        </>}
        {m && xem === 'chuy' && a && <>
          <label className="gpt-chu" htmlFor="gpt-chu2">Câu để xem, tối đa 26 ký tự cuối<textarea id="gpt-chu2" rows={2} spellCheck={false} value={chu} onChange={(e) => setChu(e.target.value.slice(0, 80))} /></label>
          <div className="presets" role="group" aria-label="Lớp và đầu">{kq!.chuY.map((ds, l) => ds.map((_, h) => <button key={`${l}${h}`} type="button" className="btn-line slim" aria-pressed={l === lop && h === dau} onClick={() => { setLop(l); setDau(h); }}>Lớp {l + 1}, đầu {h + 1}</button>))}</div>
          <svg className="gpt-bang" viewBox="0 0 100 100" role="img" aria-label={`Bảng chú ý lớp ${lop + 1} đầu ${dau + 1}`}>
            {ids.map((c, i) => <g key={i} fontSize={o * 0.72} fill={i === hang ? 'var(--hot)' : 'var(--s-soft)'} fontFamily="var(--mono)" textAnchor="middle"><text x={o * 0.6} y={(i + 2.1) * o}>{hien(m.chu[c])}</text><text x={(i + 1.9) * o} y={o}>{hien(m.chu[c])}</text></g>)}
            {ids.map((_, i) => ids.map((_, j) => j <= i && <rect key={`${i}-${j}`} x={(j + 1.4) * o} y={(i + 1.4) * o} width={o * 0.94} height={o * 0.94} fill={i === hang ? 'var(--hot)' : 'var(--zone)'} opacity={0.06 + 0.94 * a[i * t + j]} onClick={() => setDong(i)} />))}
          </svg>
          <label className="thanh" htmlFor="gpt-dong">Hàng đang xem <b className="mono">{hien(m.chu[ids[hang]])}</b><input id="gpt-dong" type="range" min={0} max={t - 1} value={hang} onChange={(e) => setDong(Number(e.target.value))} /></label>
          <p className="gpt-ten" role="status">Ký tự {hien(m.chu[ids[hang]])} ở vị trí {hang + 1} nhìn nhiều nhất vào: {Array.from({ length: hang + 1 }, (_, j) => [a[hang * t + j], j]).sort((x, y) => y[0] - x[0]).slice(0, 3).map(([v, j]) => `${hien(m.chu[ids[j]])} ở vị trí ${j + 1} (${Math.round(v * 100)}%)`).join(', ')}.</p>
        </>}
        {m && <p className="gpt-ghi">Mô hình thật: {m.thamSo.toLocaleString('vi-VN')} tham số, {m.lop} khối, {m.dau} đầu, đọc từng ký tự, chỉ học 3 258 dòng Truyện Kiều. Tính ngay trên máy của bạn, không gửi gì đi đâu.</p>}
      </div>
    </Stage>
  );
}
