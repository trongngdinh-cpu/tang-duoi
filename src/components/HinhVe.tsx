import type { RunResult } from '../lib/types';
import { Rich } from './rich';
/** Hình do plt.show() gửi ra */
export default function HinhVe({ res }: { res: RunResult }) {
  return <>{res.anh?.map((b, i) => <img key={i} className="hinh-ve" src={`data:image/png;base64,${b}`} alt={`Biểu đồ${res.anh!.length > 1 ? ` ${i + 1}` : ''} do đoạn code này vẽ ra`} />)}{res.nhac && <p className="soft"><Rich text={res.nhac} /></p>}</>;
}
