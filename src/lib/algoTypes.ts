export type V = string | number;
export interface ViewSpec { kind: string; expr: string; title: string; opt: Record<string, string> }
export interface AlgoSpec {
  name: string; source: string; call: string; inputs: Record<string, string>; labels: Record<string, string>; views: ViewSpec[]; vars: string[];
  presets: { name: string; set: Record<string, string> }[]; check: [string, string][]; label?: string; only?: string; measure?: { setup: string; ns: number[] };
}
import type { BaseFrame } from './types';
export interface AlgoFrame extends BaseFrame { line: number; views: any[]; counts: Record<string, number>; vars: [string, string][] }
export interface AlgoRun { frames: AlgoFrame[]; value: string | null; error?: string | null }
export interface AlgoData { spec: AlgoSpec; code: string[]; /** Số dòng chuẩn bị ở đầu, không hiện ra */ skip: number; steps: [number, number, string][]; runs: AlgoRun[]; growth: [number, number][] | null }
/** Python chỉ gửi phần thay đổi. Ghép lại thành ảnh chụp đầy đủ cho từng bước */
export function unfold(frames: AlgoFrame[]): AlgoFrame[] {
  let last: any[] = [];
  return frames.map((f) => { last = f.views.map((v, i) => v ?? last[i] ?? null); return { ...f, views: last }; });
}
/** "[3, 8]" hiện cho người học là "3, 8" và chuỗi thì bỏ dấu nháy */
export const pretty = (lit: string) => { const s = lit.trim(); if (/^\[[^[\]{}()]*\]$/.test(s) && !s.includes(' ,')) return s.slice(1, -1).replace(/["']/g, ''); if (/^(["']).*\1$/.test(s)) return s.slice(1, -1); return s; };
