/** Mini GPT chạy thẳng trong trang: 3 khối, 4 đầu, 96 chiều, theo ký tự, train trên Truyện Kiều (scripts/train_kieu.py).
 *  Viết từng bước như trong bài để đọc được, không tối ưu. Trọng số lưu 8 bit, mỗi hàng một hệ số. */
export interface TrongSo { bang: string; D: number; dau: number; lop: number; T: number; val: number; w: Record<string, { co: number[]; s: number[]; b: string }> }
type M = Float32Array;
export interface GPT { chu: string[]; so: Map<string, number>; D: number; dau: number; lop: number; T: number; val: number; w: Record<string, M>; thamSo: number }

export function nap(j: TrongSo): GPT {
  const w: Record<string, M> = {}; let thamSo = 0;
  for (const [k, { s, b }] of Object.entries(j.w)) {
    const raw = atob(b), n = raw.length, cot = n / s.length, ra = new Float32Array(n);
    for (let i = 0; i < n; i++) { const v = raw.charCodeAt(i); ra[i] = (v > 127 ? v - 256 : v) * s[Math.floor(i / cot)]; }
    w[k] = ra; thamSo += n;
  }
  const chu = [...j.bang];
  return { chu, so: new Map(chu.map((c, i) => [c, i])), D: j.D, dau: j.dau, lop: j.lop, T: j.T, val: j.val, w, thamSo };
}
/** x (t, vao) nhân với trọng số PyTorch W (ra, vao), cộng b */
function linear(x: M, vao: number, W: M, b?: M): M {
  const t = x.length / vao, ra = W.length / vao, y = new Float32Array(t * ra);
  for (let i = 0; i < t; i++) for (let j = 0; j < ra; j++) { let s = b ? b[j] : 0; for (let k = 0; k < vao; k++) s += x[i * vao + k] * W[j * vao + k]; y[i * ra + j] = s; }
  return y;
}
function norm(x: M, D: number, g: M, b: M): M {
  const y = new Float32Array(x.length);
  for (let i = 0; i < x.length; i += D) {
    let m = 0, v = 0; for (let k = 0; k < D; k++) m += x[i + k]; m /= D;
    for (let k = 0; k < D; k++) v += (x[i + k] - m) ** 2; const s = Math.sqrt(v / D + 1e-5);
    for (let k = 0; k < D; k++) y[i + k] = ((x[i + k] - m) / s) * g[k] + b[k];
  }
  return y;
}
/** Trả về logits của vị trí cuối, và bảng chú ý [lớp][đầu] cỡ t × t */
export function chay(m: GPT, ids: number[]): { logits: M; chuY: M[][] } {
  const { D, dau, w } = m, t = ids.length, d = D / dau, chuY: M[][] = [];
  let x: M = new Float32Array(t * D);
  for (let i = 0; i < t; i++) for (let k = 0; k < D; k++) x[i * D + k] = w['tu.weight'][ids[i] * D + k] + w['vt.weight'][i * D + k];
  for (let l = 0; l < m.lop; l++) {
    const p = `khoi.${l}.`, qkv = linear(norm(x, D, w[p + 'n1.weight'], w[p + 'n1.bias']), D, w[p + 'qkv.weight']), tron = new Float32Array(t * D), bang: M[] = [];
    for (let h = 0; h < dau; h++) {
      const a = new Float32Array(t * t);
      for (let i = 0; i < t; i++) {
        let lon = -Infinity, tong = 0;
        for (let j = 0; j <= i; j++) { let s = 0; for (let k = 0; k < d; k++) s += qkv[i * 3 * D + h * d + k] * qkv[j * 3 * D + D + h * d + k]; a[i * t + j] = s / Math.sqrt(d); lon = Math.max(lon, a[i * t + j]); }
        for (let j = 0; j <= i; j++) tong += a[i * t + j] = Math.exp(a[i * t + j] - lon);
        for (let j = 0; j <= i; j++) { a[i * t + j] /= tong; for (let k = 0; k < d; k++) tron[i * D + h * d + k] += a[i * t + j] * qkv[j * 3 * D + 2 * D + h * d + k]; }
      }
      bang.push(a);
    }
    chuY.push(bang);
    const ra = linear(tron, D, w[p + 'ra.weight']); x = x.map((v, i) => v + ra[i]);
    const len = linear(norm(x, D, w[p + 'n2.weight'], w[p + 'n2.bias']), D, w[p + 'len.weight'], w[p + 'len.bias']).map((v) => Math.max(0, v)), xuong = linear(len, 4 * D, w[p + 'xuong.weight'], w[p + 'xuong.bias']);
    x = x.map((v, i) => v + xuong[i]);
  }
  const cuoi = norm(x.slice((t - 1) * D), D, w['n.weight'], w['n.bias']);
  return { logits: linear(cuoi, D, w['tu.weight']), chuY };
}
/** Xác suất sau khi chia nhiệt độ rồi chỉ giữ k lựa chọn cao nhất */
export function phanPhoi(logits: ArrayLike<number>, nhiet: number, k: number): [number, number][] {
  const s = Array.from(logits, (v, i) => [i, v] as [number, number]).sort((a, b) => b[1] - a[1]).slice(0, k), e = s.map(([, v]) => Math.exp((v - s[0][1]) / Math.max(nhiet, 1e-3))), tong = e.reduce((a, b) => a + b, 0);
  return s.map(([i], j) => [i, e[j] / tong]);
}
export const rut = (p: [number, number][], u: number) => { for (const [i, q] of p) { if ((u -= q) < 0) return i; } return p.at(-1)![0]; };
/** Đổi chữ người dùng gõ thành id, ký tự lạ thì bỏ */
export const maHoa = (m: GPT, s: string) => [...s.normalize('NFC').toLowerCase()].flatMap((c) => m.so.get(c) ?? []);
