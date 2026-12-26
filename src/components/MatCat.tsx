import { useEffect, useRef, useState, type CSSProperties } from 'react';
import HoaVan from './HoaVan';

export interface Tang { n: number; name: string; all: number; ok: number }
/** Việc xảy ra ở mỗi tầng khi một câu hỏi đi qua, tầng 1 đứng đầu */
export const VIEC = [
  'Code điều phối là Python, và nó cũng bị dịch ra từng lệnh nhỏ.',
  'Mọi con số nằm trong bộ nhớ dưới dạng bit.',
  'Hash table đổi mảnh chữ thành số, hàng đợi xếp lượt cho GPU.',
  'Mỗi lớp mạng là nhân ma trận: rất nhiều phép nhân rồi cộng.',
  'Các con số trong mạng được học từ dữ liệu, không ai viết tay.',
  'Mỗi token là một vector, đi qua hàng chục lớp mạng xếp chồng.',
  'Câu bị cắt thành token. Attention tính token nào cần nhìn token nào.',
  'Lời dặn hệ thống, lịch sử chat và câu hỏi ghép thành một danh sách.',
  'Agent quyết định: gọi thêm tool, hay đã đủ để trả lời.',
  'Tìm vài đoạn tài liệu gần với câu hỏi nhất rồi kẹp vào prompt.',
  'Bản đang chạy đã qua bộ câu hỏi chấm. Bản trượt không được lên đây.',
  'Máy chủ nhận request, kiểm tra quyền và hạn mức, rồi ghi log.',
];
const HOI = 'Vì sao trời xanh?', DAP = ['Vì', ' ánh', ' sáng', ' xanh', ' tán', ' xạ', ' mạnh', ' hơn', '.'], NHIP = 3000;
type Luc = 'nghi' | 'xuong' | 'dung' | 'len' | 'xong';

/** Khối 12 tấm. Lúc đầu xếp khít, cuộn xuống thì tách ra từng tấm. Trỏ vào tầng nào thì tầng đó mở mặt ra.
 *  Gửi một câu hỏi thì tín hiệu đi từ tầng 12 xuống tầng 1 rồi quay lên */
export default function MatCat({ tang, here, onPick }: { tang: Tang[]; here: number; onPick: (n: number) => void }) {
  const [mo, setMo] = useState<number | null>(null), [luc, setLuc] = useState<Luc>('nghi'), [at, setAt] = useState(0), [chu, setChu] = useState(0), [tach, setTach] = useState(false);
  const khung = useRef<HTMLDivElement>(null), dinh = useRef<HTMLDivElement>(null), cho = useRef(0), open = at || (mo ?? here), chay = luc === 'xuong' || luc === 'dung' || luc === 'len';
  const xongLuot = () => { setAt(0); setMo(null); setLuc('xong'); };
  // --e chạy từ 0 (khít) tới 1 (tách hẳn) theo vị trí cuộn. CSS tính chỗ của từng tấm từ con số này
  useEffect(() => {
    const k = khung.current!, d = dinh.current!, tinh = matchMedia('(prefers-reduced-motion: reduce)'); let hen = 0;
    const dat = () => {
      hen = 0; const r = k.getBoundingClientRect(), dau = r.top + scrollY, du = k.offsetHeight - d.offsetHeight;
      // Bắt đầu tách khi khối đã lên được nửa đường tới mép trên, tách xong ở nửa quãng ghim, để cuộn một màn hình là thấy đủ nhãn
      const t = tinh.matches ? 1 : Math.min(1, Math.max(0, (scrollY - dau * .45) / (dau * .55 + du * .52))), e = t * t * (3 - 2 * t);
      d.style.setProperty('--e', e.toFixed(4)); setTach(e > .9);
    };
    const goi = () => { hen ||= requestAnimationFrame(dat); };
    dat(); addEventListener('scroll', goi, { passive: true }); addEventListener('resize', goi); tinh.addEventListener('change', goi);
    return () => { cancelAnimationFrame(hen); removeEventListener('scroll', goi); removeEventListener('resize', goi); tinh.removeEventListener('change', goi); };
  }, []);
  /** Cuộn tới chỗ khối vừa tách xong */
  const toiKhoi = () => { const k = khung.current!, d = dinh.current!; scrollTo({ top: k.getBoundingClientRect().top + scrollY + (k.offsetHeight - d.offsetHeight) * .8, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); };
  useEffect(() => {
    if (luc === 'xuong') { const t = setTimeout(() => { if (at > 1) setAt(at - 1); else setLuc('len'); }, NHIP); return () => clearTimeout(t); }
    if (luc === 'len') { const t = setTimeout(xongLuot, 1100); return () => clearTimeout(t); }
    if (luc === 'xong' && chu < DAP.length) { const t = setTimeout(() => setChu(chu + 1), 130); return () => clearTimeout(t); }
  }, [luc, at, chu]);
  const gui = () => {
    if (luc === 'xuong') return setLuc('dung');
    if (luc === 'dung') return setLuc('xuong');
    if (luc === 'len') return xongLuot();
    setChu(0); setAt(12); setLuc('xuong');
  };
  // Đợi một nhịp ngắn, để rê chuột ngang qua thì các tầng không nhảy loạn
  const xem = (n: number, doi = 90) => { clearTimeout(cho.current); if (!chay) cho.current = window.setTimeout(() => setMo(n), doi); };
  return (
    <div className="khoi" ref={khung}>
      <div className="mat-cat" data-luc={luc} data-tach={tach} ref={dinh} onFocus={() => !tach && toiKhoi()}>
        <div className="lenh">
          <h2>Hỏi một câu, rồi xem nó đi qua cả 12 tầng</h2>
          <div className="lenh-o"><p className="lenh-hoi">{HOI}</p><button type="button" className="btn-hot" onClick={gui}>{luc === 'nghi' ? 'Gửi' : luc === 'xong' ? 'Gửi lại' : luc === 'dung' ? 'Tiếp' : 'Dừng'}</button></div>
          {luc === 'xong' && <p className="lenh-dap">{DAP.slice(0, chu).map((t, i) => <span key={i}>{t}</span>)}</p>}
          <p className="lenh-ghi" role="status">{luc === 'nghi' ? 'Gửi câu này cho chatbot thì bên dưới xảy ra chuyện gì?' : luc === 'xong' ? 'Mỗi token là một lượt đi xuống. Câu trả lời này viết sẵn để minh họa.' : luc === 'len' ? 'Token đầu tiên đang quay lên' : <>Tầng {at}<span className="sr">, {tang.find((t) => t.n === at)?.name}: {VIEC[at - 1]}</span></>}</p>
        </div>
        <ol className="strata" reversed aria-label="12 phase, xếp từ trên xuống. Học từ tầng dưới cùng lên." onPointerLeave={() => clearTimeout(cho.current)}>
          {[...tang].reverse().map(({ n, name, all, ok }) => (
            <li key={n} className={[here === n && 'here', open === n && 'mo', at === n && 'tin', chay && n > at && 'qua'].filter(Boolean).join(' ')} style={{ '--k': n, '--ha': n <= open ? 1 : 0 } as CSSProperties}>
              <span className="tam" aria-hidden="true" onClick={() => (tach ? xem(n, 0) : toiKhoi())}><i className="tam-trai" /><i className="tam-phai" /><i className="tam-mat"><HoaVan n={n} kho="mat" xong={all ? ok / all : 0} /></i></span>
              <div className="nhan" onPointerEnter={(e) => e.pointerType === 'mouse' && xem(n)}>
                <span className="so-thu">{n}</span><button type="button" className="strata-name" onFocus={() => xem(n)} onClick={() => onPick(n)}>{name}</button><span className="strata-count">{ok}/{all}<i> bài</i></span>
                <p className="ke">{VIEC[n - 1]}</p>
              </div>
            </li>
          ))}
        </ol>
      </div>
    </div>
  );
}
