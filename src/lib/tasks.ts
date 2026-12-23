/** Mọi đề bài. Chỉ dùng lúc dựng web: trình duyệt nhận đúng đề của trang đang mở, không tải cả kho. */
import type { TaskSpec } from './types';
const mods = import.meta.glob<{ default: TaskSpec[] }>('../tasks/*.ts', { eager: true });
export const TASKS: Record<string, TaskSpec> = {};
for (const [path, m] of Object.entries(mods)) for (const t of m.default ?? []) {
  if (TASKS[t.id]) throw new Error(`${path}: trùng tên bài tập ${t.id}`);
  TASKS[t.id] = t;
}
