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

/** Mặt cắt 12 tầng. Trỏ vào tầng nào thì tầng đó mở ra. Gửi một câu hỏi thì tín hiệu đi từ tầng 12 xuống tầng 1 rồi quay lên */
export default function MatCat({ tang, here, onPick }: { tang: Tang[]; here: number; onPick: (n: number) => void }) {
  const [mo, setMo] = useState<number | null>(null), [luc, setLuc] = useState<Luc>('nghi'), [at, setAt] = useState(0), [chu, setChu] = useState(0);
  const khung = useRef<HTMLDivElement>(null), cho = useRef(0), open = at || (mo ?? here), chay = luc === 'xuong' || luc === 'dung' || luc === 'len';
  const xongLuot = () => { setAt(0); setMo(null); setLuc('xong'); };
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
    const k = khung.current!.getBoundingClientRect();
    if (k.bottom > innerHeight || k.top < 0) khung.current!.scrollIntoView({ block: k.height > innerHeight ? 'start' : 'end', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  };
  // Đợi một nhịp ngắn, để rê chuột ngang qua thì các tầng không nhảy loạn
  const xem = (n: number) => { clearTimeout(cho.current); if (!chay) cho.current = window.setTimeout(() => setMo(n), 90); };
  return (
    <div className="mat-cat" data-luc={luc} ref={khung}>
      <div className="lenh">
        <div><p className="lenh-hoi">{HOI}{luc === 'xong' && <span className="lenh-dap"> {DAP.slice(0, chu).map((t, i) => <span key={i}>{t}</span>)}</span>}</p>
          <p className="lenh-ghi" role="status">{luc === 'nghi' ? 'Gửi câu này cho chatbot thì bên dưới xảy ra chuyện gì?' : luc === 'xong' ? 'Mỗi token là một lượt đi xuống. Câu trả lời này viết sẵn để minh họa.' : luc === 'len' ? 'Token đầu tiên đang quay lên' : <>Tầng {at}<span className="sr">, {tang.find((t) => t.n === at)?.name}: {VIEC[at - 1]}</span></>}</p></div>
        <button type="button" className="btn-hot" onClick={gui}>{luc === 'nghi' ? 'Gửi' : luc === 'xong' ? 'Gửi lại' : luc === 'dung' ? 'Tiếp' : 'Dừng'}</button>
      </div>
      <ol className="strata" reversed aria-label="12 phase, xếp từ trên xuống. Học từ tầng dưới cùng lên." onPointerLeave={() => clearTimeout(cho.current)}>
        {[...tang].reverse().map(({ n, name, all, ok }) => (
          <li key={n} className={[here === n && 'here', open === n && 'mo', at === n && 'tin', chay && n > at && 'qua'].filter(Boolean).join(' ')} style={{ '--k': n } as CSSProperties} onPointerEnter={(e) => e.pointerType === 'mouse' && xem(n)}>
            <HoaVan n={n} xong={all ? ok / all : 0} />
            <span className="mono">{n}</span><button type="button" className="strata-name" onFocus={() => xem(n)} onClick={() => onPick(n)}>{name}</button>
            <span className="strata-count">{ok}/{all} bài</span>
            <div className="ke"><p>{VIEC[n - 1]}</p></div>
          </li>
        ))}
      </ol>
    </div>
  );
}
