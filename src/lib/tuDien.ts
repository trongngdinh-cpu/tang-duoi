import { TU_DIEN, type Tu } from '../data/tu-dien';
/** Đánh dấu thuật ngữ: chữ trong bài đổi thành ⟦chữ|mã⟧, chỗ hiện ra (html() và Rich) đổi tiếp thành nút bấm. */
export const DAU = /⟦([^|⟧]+)\|([a-z0-9-]+)⟧/;
const esc = (s: string) => s.replace(/[.*+?^${}()|[\]\\/]/g, '\\$&');
const dang = new Map<string, Tu>(); for (const t of TU_DIEN) for (const k of [t.ten, ...t.khac]) dang.set(k.toLowerCase(), t);
// Từ dài đứng trước, để "context manager" không bị nhận nhầm thành "context"
const TIM = new RegExp(`(?<![\\p{L}\\p{N}_⟦|/.-])(${[...dang.keys()].sort((a, b) => b.length - a.length).map(esc).join('|')})(?![\\p{L}\\p{N}_⟧|/-])`, 'giu');
/** Không đụng vào code, công thức, liên kết, đề mục và chữ đã in nghiêng (thường là chỗ đang định nghĩa) */
const BO = /(```[\s\S]*?```|`[^`\n]*`|\$\$[\s\S]*?\$\$|\$[^$\n]+\$|!?\[[^\]]*\]\([^)]*\)|^#{1,6} .*$|(?<!\*)\*[^*\s][^*\n]*\*(?!\*)|<[^>]+>|https?:\S+)/m;
/** Trả về hàm đánh dấu cho một trang: mỗi từ trong `cho` chỉ được đánh dấu ở lần đầu nó xuất hiện */
export function danhDau(cho: Set<string>) {
  const da = new Set<string>();
  const f = (text: string) => (cho.size ? text.split(BO).map((s, i) => (i % 2 ? s : s.replace(TIM, (w) => { const t = dang.get(w.toLowerCase()); if (!t || !cho.has(t.ma) || da.has(t.ma)) return w; da.add(t.ma); return `⟦${w}|${t.ma}⟧`; }))).join('') : text);
  return Object.assign(f, { da });
}
/** Các từ chưa được dạy tính tới bài này. `thu` cho biết bài đứng thứ mấy trong lộ trình */
/** Trong các bài này chữ đó mang nghĩa khác với nghĩa trong từ điển */
const KHAC: Record<string, string[]> = { 'tien-trinh': ['heap'] };
export const chuaDay = (bai: string, thu: Map<string, number>) => new Set(TU_DIEN.filter((t) => !KHAC[bai]?.includes(t.ma) && (thu.get(t.bai) ?? -1) > thu.get(bai)!).map((t) => t.ma));
