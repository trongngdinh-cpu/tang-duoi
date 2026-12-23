import { useEffect, useState } from 'react';
import { PHASES } from '../lib/lessons';
import { useProgress } from '../lib/useProgress';

/** Một hàng nút lọc, mỗi nút kèm số mục. Nút nào ra 0 mục thì tắt, để không ai bấm vào trang trống */
export function Loc<T extends string | number>({ label, value, options, onChange }: { label: string; value: T; options: { id: T; name: string; n?: number }[]; onChange: (v: T) => void }) {
  return <div className="loc" role="group" aria-label={label}>{options.map((o) => <button key={o.id} type="button" aria-pressed={o.id === value} disabled={o.n === 0 && o.id !== value} onClick={() => onChange(o.id)}>{o.name}{o.n !== undefined && <span className="loc-n">{o.n}</span>}</button>)}</div>;
}
/** Chọn phase. Màn hình rộng là hàng nút, điện thoại là ô chọn của máy. `all` thêm mục xem tất cả, giá trị 0 */
export function PhasePicker({ value, onChange, count, all }: { value: number; onChange: (n: number) => void; count?: (n: number) => number; all?: string }) {
  const list = [...(all ? [{ n: 0, name: all }] : []), ...PHASES.map((name, i) => ({ n: i + 1, name: `${i + 1}. ${name}` }))].filter((x) => !count || x.n === 0 || count(x.n) > 0);
  const tail = (n: number) => (count ? count(n) : undefined);
  return (
    <>
      <div className="phase-tabs" role="group" aria-label="Chọn phase">{list.map(({ n, name }) => <button key={n} type="button" className="btn-quiet slim" aria-pressed={value === n} onClick={() => onChange(n)}>{name}{tail(n) !== undefined && <span className="loc-n">{tail(n)}</span>}</button>)}</div>
      <label className="phase-chon">Phase<select value={value} onChange={(e) => onChange(Number(e.target.value))}>{list.map(({ n, name }) => <option key={n} value={n}>{name}{tail(n) !== undefined && ` (${tail(n)})`}</option>)}</select></label>
    </>
  );
}
/** Phase của bài đang học dở, chưa học gì thì là 1 */
export const usePhaseNow = (phases: Record<string, number>) => { const p = useProgress(); return (p.current && phases[p.current]) || 1; };
/** Phase đang xem nằm trong địa chỉ trang (#phase-3, hoặc #tat-ca), nên bấm Quay lại hay gửi link đều về đúng chỗ */
export function usePhase(first: number): [number, (n: number) => void] {
  const [n, set] = useState<number | null>(null);
  useEffect(() => {
    const read = () => { const m = location.hash.match(/^#phase-(\d+)$/); const k = m ? Number(m[1]) : -1; set(k >= 1 && k <= 12 ? k : location.hash === '#tat-ca' ? 0 : null); };
    read(); addEventListener('hashchange', read); return () => removeEventListener('hashchange', read);
  }, []);
  return [n ?? first, (k) => { set(k); history.replaceState(history.state, '', k === first ? location.pathname : k ? `#phase-${k}` : '#tat-ca'); }];
}
