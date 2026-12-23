/** Ước tính thời gian học từng bài từ chính nội dung của bài: số chữ phải đọc, số minh họa, độ dài của code phải viết.
 *  Chỉ dùng lúc dựng web. Là ước tính cho người mới, chưa đo trên người thật. */
import type { Step } from './lessonFile';
import { TASKS } from './tasks';
const chu = (t: string) => t.replace(/```[\s\S]*?```|\$\$[\s\S]*?\$\$|\$[^$\n]+\$/g, ' ').split(/\s+/).filter(Boolean).length;
const dem = (t: string, r: RegExp) => (t.match(r) ?? []).length;
/** Đọc hiểu tài liệu kỹ thuật chậm hơn đọc truyện: khoảng 130 chữ mỗi phút, mỗi công thức đứng riêng thêm nửa phút */
export const phutDoc = (t: string) => chu(t) / 130 + dem(t, /^\$\$/gm) / 4;
/** Nghĩ, viết và sửa: khoảng 1,2 phút cho mỗi dòng của lời giải mẫu, cộng thời gian đọc đề */
export const phutCode = (id: string) => { const t = TASKS[id]; return t ? 3 + chu(t.statement.join(' ')) / 100 + (t.dong ?? 10) * 1.2 : 6; };
export function phutTungBuoc(steps: Step[]): number[] {
  return steps.map((s) => Math.max(1, Math.round(s.blocks.reduce((sum, b) => sum + (
    b.type === 'md' ? phutDoc(b.text) : b.type === 'hoi' ? 0.9 : b.type === 'chay' ? 1 + b.giang.length * 0.3 : b.type === 'lab' ? b.programs.length * 1.5 : b.type === 'thuat' ? 2 + b.programs.length * 2
      : b.type === 'khung' ? 5 : b.type === 'code' ? phutCode(b.task) : b.type === 'giaithich' ? 8 : b.type === 'notebook' ? 15
        // Bài Khó là phần làm thêm, không tính vào giờ của bài
        : b.type === 'baitap' ? b.ids.filter((id) => TASKS[id]?.level !== 'Khó').reduce((a, id) => a + phutCode(id), 0) : 0), s.step === 10 ? 3 : 0.5))));
}
