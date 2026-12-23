/** Mọi đề bài. Chỉ dùng lúc dựng web: trình duyệt nhận đúng đề của trang đang mở, không tải cả kho. */
import type { TaskSpec } from './types';
import { CAM, tenCam } from './cam';
const mods = import.meta.glob<{ default: TaskSpec[] }>('../tasks/*.ts', { eager: true });
const giai = import.meta.glob<string>('../solutions/*.py', { query: '?raw', import: 'default', eager: true });
/** Số dòng code thật của lời giải mẫu, không kể dòng trống và ghi chú */
const dong = (id: string) => (giai[`../solutions/${id}.py`] ?? '').split('\n').filter((l) => l.trim() && !l.trim().startsWith('#')).length;
export const TASKS: Record<string, TaskSpec> = {};
for (const [path, m] of Object.entries(mods)) for (const t of m.default ?? []) {
  if (TASKS[t.id]) throw new Error(`${path}: trùng tên bài tập ${t.id}`);
  TASKS[t.id] = CAM[t.id] ? { ...t, dong: dong(t.id), tests: [...t.tests, { name: 'Đúng luật của đề', show: ['đọc code của bạn', `không có ${tenCam(CAM[t.id])}`], cam: CAM[t.id] }] } : { ...t, dong: dong(t.id) };
}
for (const id of Object.keys(CAM)) if (!TASKS[id]) throw new Error(`cam.ts: không có bài tập ${id}`);
