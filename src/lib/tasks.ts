import type { TaskSpec } from './types';
const mods = import.meta.glob<{ default: TaskSpec[] }>('../tasks/*.ts', { eager: true });
export const TASKS: Record<string, TaskSpec> = {};
for (const [path, m] of Object.entries(mods)) for (const t of m.default ?? []) {
  if (TASKS[t.id]) throw new Error(`${path}: trùng tên bài tập ${t.id}`);
  TASKS[t.id] = t;
}
/** Lời giải nằm ở file riêng và chỉ được tải khi đã mở khóa */
const files = import.meta.glob<string>('../solutions/*.py', { query: '?raw', import: 'default' });
export const loadSolution = (id: string) => files[`../solutions/${id}.py`]();
