/** Cách viết gọn ở đầu file bài. Mỗi mục một dòng, các phần cách nhau bằng " | ":
 *    videos:  id[@giây] | tên | kênh | xem đoạn nào | vì sao | câu hỏi khi xem
 *    books:   tên | tác giả | đọc phần nào | vì sao | link
 *    sources: tên | link | dùng cho ý nào | ngày kiểm tra (không ghi thì lấy ngày dưới đây) */
export const CHECKED = '2026-12-23';
const cut = (s: string, n: number, what: string) => { const p = s.split(' | ').map((x) => x.trim()); if (p.length < n) throw new Error(`${what} thiếu phần: ${s}`); return p; };
export const video = (x: unknown) => { if (typeof x !== 'string') return x; const [id, title, channel, range, why, ask] = cut(x, 6, 'video'), [k, start] = id.split('@'); return { id: k, title, channel, range, why, ask, start: Number(start ?? 0) }; };
export const book = (x: unknown) => { if (typeof x !== 'string') return x; const [title, author, part, why, url] = cut(x, 5, 'sách'); return { title, author, part, why, url }; };
export const source = (x: unknown) => { if (typeof x !== 'string') return x; const [title, url, note, checked] = cut(x, 3, 'nguồn'); return { title, url, note, checked: checked ?? CHECKED }; };
