export const STEPS = [
  { n: 1, name: 'Đoán thử' }, { n: 2, name: 'Trực giác' }, { n: 3, name: 'Lý thuyết' }, { n: 4, name: 'Xem nó chạy' },
  { n: 5, name: 'Tự code' }, { n: 6, name: 'Dùng trong AI' }, { n: 7, name: 'Lỗi hay gặp' }, { n: 8, name: 'Bài tập' },
  { n: 9, name: 'Kiểm tra' }, { n: 10, name: 'Đọc và xem thêm' },
] as const;
export const LEGS = [
  { name: 'Chặng 1: Hiểu', from: 1, to: 4 },
  { name: 'Chặng 2: Làm', from: 5, to: 8 },
  { name: 'Chặng 3: Nhớ', from: 9, to: 10 },
] as const;
const tron = (n: number) => Math.max(5, Math.round(n / 5) * 5);
/** `phut` là số phút ước tính của từng bước, tính lúc dựng web (thoiGian.ts) */
export const phutKhoang = (phut: number[], from = 1, to = 10) => tron(phut.slice(from - 1, to).reduce((a, b) => a + b, 0));
export const minutesLeft = (phut: number[], done: Record<string, number> = {}) => tron(phut.reduce((t, m, i) => t + (done[i + 1] ? 0 : m), 0));
/** 95 thành "1 giờ 35 phút" */
export const gioPhut = (n: number) => (n < 60 ? `${n} phút` : `${Math.floor(n / 60)} giờ${n % 60 ? ` ${n % 60} phút` : ''}`);
export const PHASES = [
  'Python', 'CS fundamentals', 'DSA', 'Toán cho AI', 'Machine Learning', 'Deep Learning',
  'NLP và LLM', 'LLM applications', 'AI agents', 'RAG', 'Evaluation', 'Production',
] as const;
/** Ghép đường dẫn với base, để trang chạy đúng cả ở tên-miền/tang-duoi/ */
export const url = (path = '') => `${import.meta.env.BASE_URL.replace(/\/$/, '')}/${path.replace(/^\//, '')}`;
export const stepUrl = (lesson: string, step: number) => url(`bai/${lesson}/${step}/`);
export interface LessonInfo { /** Có nằm trên đường ngắn tới thực tập không */ ngan: boolean; id: string; title: string; phase: number; order: number; mainTask: string; phut: number[]; summary: string; /** Tên các bài cần trước ở phase khác */ needs: string[]; outside: string[]; exercises: string[]; cards: string[] }
