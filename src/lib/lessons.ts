export const STEPS = [
  { n: 1, name: 'Đoán thử' }, { n: 2, name: 'Trực giác' }, { n: 3, name: 'Vì sao cần' }, { n: 4, name: 'Cơ chế' },
  { n: 5, name: 'Tự code' }, { n: 6, name: 'Dùng trong AI' }, { n: 7, name: 'Lỗi hay gặp' }, { n: 8, name: 'Bài tập' },
  { n: 9, name: 'Kiểm tra' }, { n: 10, name: 'Đọc và xem thêm' },
] as const;
export const LEGS = [
  { name: 'Chặng 1: Hiểu', time: '25 phút', from: 1, to: 4 },
  { name: 'Chặng 2: Làm', time: '30 phút', from: 5, to: 8 },
  { name: 'Chặng 3: Nhớ', time: '15 phút', from: 9, to: 10 },
] as const;
/** Số phút còn lại của một bài, chia đều thời gian mỗi chặng cho các bước, làm tròn 5 phút */
export const minutesLeft = (done: Record<string, number> = {}) => Math.max(5, Math.round(STEPS.filter((s) => !done[s.n]).reduce((t, s) => { const l = LEGS.find((x) => s.n <= x.to)!; return t + parseInt(l.time) / (l.to - l.from + 1); }, 0) / 5) * 5);
export const PHASES = [
  'Python', 'CS fundamentals', 'DSA', 'Toán cho AI', 'Machine Learning', 'Deep Learning',
  'NLP và LLM', 'LLM applications', 'AI agents', 'RAG', 'Evaluation', 'Production',
] as const;
/** Ghép đường dẫn với base, để trang chạy đúng cả ở tên-miền/tang-duoi/ */
export const url = (path = '') => `${import.meta.env.BASE_URL.replace(/\/$/, '')}/${path.replace(/^\//, '')}`;
export const stepUrl = (lesson: string, step: number) => url(`bai/${lesson}/${step}/`);
export interface LessonInfo { id: string; title: string; phase: number; order: number; mainTask: string; minutes: number; summary: string; /** Tên các bài cần trước ở phase khác */ needs: string[]; outside: string[]; exercises: string[]; cards: string[] }
