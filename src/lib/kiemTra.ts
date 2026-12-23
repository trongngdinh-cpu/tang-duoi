import type { TaskSpec } from './types';
export interface CauThi { id: string; bai: string; q: string; code?: string; options: { t: string; ok?: boolean; why: string }[] }
export interface DeThi { bai: { id: string; title: string; href: string }[]; cau: CauThi[]; code: { bai: string; task: TaskSpec }[] }
/** Đạt khi đúng ít nhất 80% câu hỏi và qua hết bài code */
export const NGUONG = 0.8;
/** Bộ sinh số có hạt giống, để tải lại trang vẫn ra đúng đề đang làm */
export const sinh = (hat: number) => () => { hat = (hat + 0x6d2b79f5) | 0; let t = Math.imul(hat ^ (hat >>> 15), 1 | hat); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
export const xao = <T,>(a: T[], r: () => number) => { const b = [...a]; for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
/** Lấy `n` món, ưu tiên mỗi bài học một món để đề phủ rộng */
function traiDeu<T extends { bai: string }>(a: T[], n: number, r: () => number): T[] {
  const ra: T[] = [], du: T[] = [], co = new Set<string>();
  for (const x of xao(a, r)) if (co.has(x.bai)) du.push(x); else { co.add(x.bai); ra.push(x); }
  return [...ra, ...du].slice(0, n);
}
/** `daLam`: bài code người học đã tự làm được. Có bài mới thì ưu tiên bài mới, để đo chứ không phải để nhớ lại */
export function raDe(de: DeThi, hat: number, soCau: number, soCode: number, daLam: Set<string> = new Set()): { cau: CauThi[]; code: DeThi['code'] } {
  const r = sinh(hat), cau = traiDeu(de.cau, soCau, r).map((c) => ({ ...c, options: xao(c.options, r) }));
  const moi = de.code.filter((x) => !daLam.has(x.task.id)), cu = de.code.filter((x) => daLam.has(x.task.id));
  return { cau, code: [...traiDeu(moi, soCode, r), ...traiDeu(cu, soCode, r)].slice(0, soCode) };
}
