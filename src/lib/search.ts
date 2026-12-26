/** Tìm kiếm toàn web. Chỉ mục dựng sẵn lúc build (pages/tim.json.ts), tải về khi mở ô tìm lần đầu. */
export type Kind = 'bai' | 'buoc' | 'project' | 'thi-nghiem' | 'sach' | 'trang' | 'tu';
export const KINDS: Record<Kind, string> = { bai: 'Bài học', buoc: 'Trong bài', project: 'Project', 'thi-nghiem': 'Minh họa', sach: 'Sách', trang: 'Trang', tu: 'Từ điển' };
/** `more` là chữ tìm được nhưng không hiện ra, ví dụ pattern và câu tóm tắt */
export interface Entry { kind: Kind; title: string; sub: string; href: string; more?: string; /** Tên bài, để mở lại bài đang học dở */ id?: string }
export interface Hit extends Entry { score: number }

/** Bỏ dấu, chữ thường, chỉ giữ chữ và số. "Vòng lặp" và "vong lap" ra cùng một chuỗi */
export const plain = (s: string) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[đĐ]/g, 'd').toLowerCase().replace(/[^a-z0-9+#]+/g, ' ').trim();
const marked = (s: string) => s.normalize('NFC').toLowerCase();

/** Mỗi chữ người học gõ phải là đầu của một chữ trong `text`. Gõ "if" không ra "different" */
const covers = (text: string, words: string[]) => { const t = ` ${text}`; return words.every((w) => t.includes(` ${w}`)); };

export interface Ready { e: Entry; title: string; all: string }
export const prepare = (entries: Entry[]): Ready[] => entries.map((e) => { const title = plain(e.title); return { e, title, all: `${title} ${plain(`${e.sub} ${e.more ?? ''}`)}` }; });

/** Giáo trình tiếng Việt gọi một kiểu, bài học gọi tên tiếng Anh. Gõ tên nào cũng ra */
export const SAME: [string, string][] = [
  ['tích vô hướng', 'dot product'], ['trị riêng', 'eigenvalue'], ['đạo hàm', 'derivative'], ['quy tắc chuỗi', 'chain rule'], ['kỳ vọng', 'expected value'], ['xác suất có điều kiện', 'conditional probability'], ['kiểm định giả thuyết', 'hypothesis testing'], ['phân phối chuẩn', 'gaussian'],
  ['ngăn xếp', 'stack'], ['hàng đợi', 'queue'], ['bảng băm', 'hash table'], ['danh sách liên kết', 'linked list'], ['cây nhị phân tìm kiếm', 'binary search tree'], ['tìm kiếm nhị phân', 'binary search'], ['hai con trỏ', 'two pointers'], ['cửa sổ trượt', 'sliding window'], ['quay lui', 'backtracking'], ['tham lam', 'greedy'], ['quy hoạch động', 'dynamic programming'], ['duyệt theo chiều rộng', 'bfs'], ['duyệt theo chiều sâu', 'dfs'], ['đường đi ngắn nhất', 'dijkstra'], ['tìm kiếm heuristic', 'a*'], ['hàm ước lượng', 'heuristic'], ['cắt tỉa', 'alpha-beta'], ['trò chơi đối kháng', 'minimax'], ['trực quan hóa', 'matplotlib'], ['biểu đồ', 'matplotlib'], ['sắp xếp topo', 'topological sort'], ['sắp xếp trộn', 'merge sort'], ['sắp xếp nhanh', 'quick sort'], ['đống', 'heap'], ['đệ quy', 'recursion'], ['độ phức tạp', 'big o'],
  ['vòng lặp vô hạn', 'infinite loop'], ['ngoại lệ', 'exception'], ['kế thừa', 'inheritance'], ['đa hình', 'polymorphism'], ['từ điển', 'dict'], ['tiến trình', 'process'], ['luồng', 'thread'], ['khóa chết', 'deadlock'], ['cơ sở dữ liệu', 'database'], ['kiểm thử', 'test'], ['gỡ lỗi', 'debug'],
  ['hồi quy tuyến tính', 'linear regression'], ['hồi quy logistic', 'logistic regression'], ['cây quyết định', 'decision tree'], ['rừng ngẫu nhiên', 'random forest'], ['quá khớp', 'overfitting'], ['chưa khớp', 'underfitting'], ['hàm mất mát', 'loss'], ['rò rỉ dữ liệu', 'data leakage'], ['ma trận nhầm lẫn', 'confusion matrix'], ['phân cụm', 'k-means'], ['kiểm chứng chéo', 'cross-validation'],
  ['mạng nơ ron', 'perceptron'], ['lan truyền ngược', 'backpropagation'], ['hàm kích hoạt', 'activation'], ['tốc độ học', 'learning rate'], ['chuẩn hóa', 'normalization'], ['tích chập', 'cnn'], ['cơ chế chú ý', 'attention'], ['nhúng từ', 'word embedding'], ['tinh chỉnh', 'fine-tuning'], ['lượng tử hóa', 'quantization'], ['ảo giác', 'hallucination'], ['truy xuất', 'retrieval'], ['gọi hàm', 'function calling'], ['bộ nhớ đệm', 'cache'], ['triển khai', 'deploy'],
];
const BONUS: Record<Kind, number> = { trang: 24, bai: 30, buoc: 0, project: 4, 'thi-nghiem': 2, sach: 1, tu: 6 };
export function search(list: Ready[], query: string, limit = 24): Hit[] {
  const q = plain(query);
  if (!q) return [];
  const asks = [query, ...SAME.flatMap(([vi, en]) => { const a = plain(vi), b = plain(en); return ` ${q} `.includes(` ${a} `) ? [q.replace(a, b)] : ` ${q} `.includes(` ${b} `) && b.length > 3 ? [q.replace(b, a)] : []; })];
  const best = new Map<string, Hit>();
  asks.forEach((x, k) => { for (const h of find(list, x)) { const key = h.href + h.title, s = h.score - (k ? 6 : 0); if ((best.get(key)?.score ?? -99) < s) best.set(key, { ...h, score: s }); } });
  // Không chỗ nào đủ mọi chữ thì lấy chỗ khớp nhiều chữ nhất, tối thiểu hai phần ba
  if (!best.size) { const n = q.split(' ').length; for (let need = n - 1; !best.size && need >= (n * 2) / 3; need--) for (const h of find(list, query, need)) best.set(h.href + h.title, h); }
  return [...best.values()].sort((a, b) => b.score - a.score).slice(0, limit);
}
function find(list: Ready[], query: string, need?: number): Hit[] {
  const q = plain(query), words = q.split(' ').filter(Boolean), exact = marked(query.trim()), min = need ?? words.length, hits: Hit[] = [];
  for (const { e, title, all } of list) {
    if ((need ? words.filter((w) => covers(all, [w])).length < min : !covers(all, words))) continue;
    // Cụm trong bài thì chính cụm đó phải khớp, chỉ khớp tên bài thôi thì đã có dòng của bài
    if (e.kind === 'buoc' && !words.some((w) => covers(title, [w]))) continue;
    let s = BONUS[e.kind];
    if (title === q) s += 100; else if (title.startsWith(q)) s += 80; else if (` ${title}`.includes(` ${q}`)) s += 64; else if (covers(title, words)) s += 48; else if (` ${all}`.includes(` ${q}`)) s += 22; else s += 8;
    // Gõ có dấu thì ưu tiên chữ khớp cả dấu: "lỗi" khác "lời"
    if (exact !== q && marked(`${e.title} ${e.sub} ${e.more ?? ''}`).includes(exact)) s += 15;
    hits.push({ ...e, score: s });
  }
  // Có chỗ khớp cả dấu thì bỏ những chỗ chỉ giống khi bỏ dấu
  const same = exact !== q && /[^\x00-\x7f]/.test(exact) ? hits.filter((h) => marked(`${h.title} ${h.sub} ${h.more ?? ''}`).includes(exact)) : [];
  return same.length ? same : hits;
}
/** Có đủ mọi chữ đã gõ, hoặc tên gọi khác của nó. Không thì chỉ là gần giống */
export const complete = (h: Hit, query: string) => { const all = plain(`${h.title} ${h.sub} ${h.more ?? ''}`), q = plain(query); return covers(all, q.split(' ')) || SAME.some(([vi, en]) => { const a = plain(vi), b = plain(en); return (q.includes(a) && covers(all, b.split(' '))) || (q.includes(b) && covers(all, a.split(' '))); }); };
/** Gom theo loại, loại nào có kết quả khớp nhất thì đứng trước */
export function group(hits: Hit[], per = 6): { kind: Kind; hits: Hit[] }[] {
  const by = new Map<Kind, Hit[]>();
  for (const h of hits) by.set(h.kind, [...(by.get(h.kind) ?? []), h]);
  return [...by].map(([kind, hs]) => ({ kind, hits: hs.slice(0, per) }));
}
/** Cắt chữ thành các mẩu, mẩu nào khớp thì đánh dấu. Khớp không dấu vẫn tô đúng chữ có dấu */
export function pieces(text: string, query: string): { t: string; on: boolean }[] {
  const words = plain(query).split(' ').filter(Boolean), out: { t: string; on: boolean }[] = [];
  for (const part of text.split(/([\p{L}\p{N}\p{M}+#]+)/u)) {
    if (!part) continue;
    const p = plain(part), w = p && words.filter((x) => p.startsWith(x)).sort((a, b) => b.length - a.length)[0];
    if (!w) { out.push({ t: part, on: false }); continue; }
    const cut = [...part.normalize('NFC')].slice(0, w.length).join('');
    out.push({ t: cut, on: true }); if (part.normalize('NFC').length > cut.length) out.push({ t: part.normalize('NFC').slice(cut.length), on: false });
  }
  return out;
}
/** Các cụm đáng tìm trong một bước: tiêu đề nhỏ, chữ đậm, chữ nghiêng */
export function terms(md: string): string[] {
  const text = md.replace(/```[\s\S]*?```/g, ''), seen = new Set<string>();
  const add = (s: string) => { const t = s.replace(/[`*$\\]/g, '').replace(/[.:,]+$/, '').trim(); if (t.length > 1 && t.length <= 60) seen.add(t); };
  for (const m of text.matchAll(/^#{2,3} (.+)$/gm)) add(m[1]);
  for (const m of text.matchAll(/\*\*([^*\n]{2,60})\*\*|(?<![*\w])\*([^*\n]{2,60})\*(?![*\w])/g)) add(m[1] ?? m[2]);
  return [...seen];
}
