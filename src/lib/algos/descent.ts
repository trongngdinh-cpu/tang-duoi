import type { BaseFrame } from '../types';
/** Vài mặt loss hai biến, kèm gradient tính bằng tay. Miền vẽ là [-3, 3] x [-3, 3]. */
type F2 = (x: number, y: number) => number;
export interface Surface { ten: string; cong: string; f: F2; gx: F2; gy: F2; from: [number, number]; lr: number }
const g = (x: number, y: number, a: number, b: number, k: number, s: number) => k * Math.exp(-((x - a) ** 2 + (y - b) ** 2) / s);
export const SURFACES: Record<string, Surface> = {
  bat: { ten: 'Bát tròn', cong: 'x² + y²', f: (x, y) => x * x + y * y, gx: (x) => 2 * x, gy: (_, y) => 2 * y, from: [2.4, -1.8], lr: 0.1 },
  hep: { ten: 'Thung lũng hẹp', cong: '0,2x² + 3y²', f: (x, y) => 0.2 * x * x + 3 * y * y, gx: (x) => 0.4 * x, gy: (_, y) => 6 * y, from: [-2.6, 1.6], lr: 0.28 },
  ho: { ten: 'Hai cái hố', cong: 'hố nông bên phải, hố sâu bên trái', f: (x, y) => 0.25 * (x * x + y * y) - g(x, y, 1.6, 0.6, 2.2, 1) - g(x, y, -1.5, -0.8, 4, 1.2) + 4, gx: (x, y) => 0.5 * x + 2 * (x - 1.6) * g(x, y, 1.6, 0.6, 2.2, 1) + (2 / 1.2) * (x + 1.5) * g(x, y, -1.5, -0.8, 4, 1.2), gy: (x, y) => 0.5 * y + 2 * (y - 0.6) * g(x, y, 1.6, 0.6, 2.2, 1) + (2 / 1.2) * (y + 0.8) * g(x, y, -1.5, -0.8, 4, 1.2), from: [2.6, 1.9], lr: 0.12 },
  yen: { ten: 'Yên ngựa', cong: 'x² − y² + 0,1y⁴', f: (x, y) => x * x - y * y + 0.1 * y ** 4 + 2.5, gx: (x) => 2 * x, gy: (_, y) => -2 * y + 0.4 * y ** 3, from: [2.4, 0.02], lr: 0.1 },
};
export const METHODS = { gd: 'Gradient descent', momentum: 'Có đà (momentum)', adam: 'Adam' } as const;
export type Method = keyof typeof METHODS;
export interface DescentFrame extends BaseFrame { x: number; y: number; z: number; gx: number; gy: number; path: [number, number, number][] }
const n2 = (v: number) => (Math.abs(v) >= 1000 ? v.toExponential(1) : String(Number(v.toFixed(2)))).replace('.', ',').replace('-', '−');

export function descent(s: Surface, method: Method, lr: number, from: [number, number], steps = 40): DescentFrame[] {
  const out: DescentFrame[] = [], path: [number, number, number][] = [];
  let [x, y] = from, vx = 0, vy = 0, mx = 0, my = 0;
  for (let t = 0; t <= steps; t++) {
    const z = s.f(x, y), gx = s.gx(x, y), gy = s.gy(x, y), len = Math.hypot(gx, gy), prev = path.at(-1), up = prev && z > prev[2] + 1e-9;
    path.push([x, y, z]);
    const far = Math.abs(x) > 3.4 || Math.abs(y) > 3.4, flat = len < 0.02, end = far || flat || t === steps;
    out.push({
      x, y, z, gx, gy, path: [...path],
      say: far ? `Bước ${t}: văng ra ngoài, loss ${n2(z)}. Learning rate quá lớn nên mỗi bước nhảy qua đáy rồi lên cao hơn.`
        : flat ? `Bước ${t}: gradient gần bằng 0, loss ${n2(z)}. Hết dốc nên dừng ở đây${s === SURFACES.ho && x > 0 ? ', dù bên trái còn hố sâu hơn' : ''}.`
        : t === 0 ? `Bắt đầu ở (${n2(x)}; ${n2(y)}), loss ${n2(z)}. Gradient (${n2(gx)}; ${n2(gy)}) chỉ hướng lên dốc.`
        : `Bước ${t}: loss ${n2(z)}, ${up ? 'cao hơn bước trước' : 'thấp hơn bước trước'}. Gradient (${n2(gx)}; ${n2(gy)}).`,
      ask: !end && (t === 0 || t === 3) && Math.abs(gx) > 0.05 ? { q: `Gradient theo x là ${n2(gx)}. Bước tới x sẽ thế nào?`, options: [{ label: 'Tăng', ok: false }, { label: 'Giảm', ok: false }] } : null,
    });
    if (end) break;
    let dx = -lr * gx, dy = -lr * gy;
    if (method === 'momentum') { vx = 0.85 * vx + dx; vy = 0.85 * vy + dy; dx = vx; dy = vy; }
    if (method === 'adam') { const b1 = 0.9, b2 = 0.999, k = t + 1; mx = b1 * mx + (1 - b1) * gx; my = b1 * my + (1 - b1) * gy; vx = b2 * vx + (1 - b2) * gx * gx; vy = b2 * vy + (1 - b2) * gy * gy; const c1 = 1 - b1 ** k, c2 = 1 - b2 ** k; dx = (-lr * mx) / c1 / (Math.sqrt(vx / c2) + 1e-8); dy = (-lr * my) / c1 / (Math.sqrt(vy / c2) + 1e-8); }
    const a = out.at(-1)!.ask; if (a) a.options = [{ label: 'Tăng', ok: dx > 0, hint: 'Ta đi ngược dấu gradient, để xuống dốc.' }, { label: 'Giảm', ok: dx < 0, hint: 'Ta đi ngược dấu gradient, để xuống dốc.' }];
    x += dx; y += dy;
  }
  return out;
}
