/** Hoa văn của 12 tầng, vẽ bằng nét mảnh trong khung 480 x 56. Chỉ chạy lúc dựng web, trình duyệt nhận sẵn hình.
    Hình nào cũng lấy từ thứ tầng đó dạy: lệnh Python thật, bit thật của một câu, đường gradient descent tính thật. */
export const W = 480, H = 56;
/** `net` nét chính, `mo` nét phụ mờ hơn, `dac` mảng tô đặc, `chu` chữ nhỏ */
export interface HoaVan { net: string; mo?: string; dac?: string; chu?: { x: number; y: number; t: string }[] }

const r = (n: number) => String(Math.round(n * 10) / 10);
const M = (x: number, y: number) => `M${r(x)} ${r(y)}`, L = (x: number, y: number) => `L${r(x)} ${r(y)}`;
const line = (a: number, b: number, c: number, d: number) => M(a, b) + L(c, d);
const dot = (x: number, y: number, q: number) => { const c = Math.round(q * 10) / 10; return `${M(x - c, y)}a${c} ${c} 0 1 0 ${r(2 * c)} 0a${c} ${c} 0 1 0 ${r(-2 * c)} 0`; };
const box = (x: number, y: number, w: number, h: number) => `${M(x, y)}h${r(w)}v${r(h)}h${r(-w)}z`;
const poly = (ps: [number, number][]) => ps.map(([x, y], i) => (i ? L : M)(x, y)).join('');
/** Số ngẫu nhiên cố định theo hạt giống, để lần dựng nào hình cũng như nhau */
const seeded = (s: number) => () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 2 ** 32; };

/** 1. Lệnh máy ảo Python 3.14 sinh ra từ: gia = 25 rồi print(gia * 2) */
const python = (): HoaVan => {
  const ops = ['RESUME', 'LOAD_SMALL_INT', 'STORE_NAME', 'LOAD_NAME', 'PUSH_NULL', 'LOAD_NAME', 'LOAD_SMALL_INT', 'BINARY_OP', 'CALL', 'POP_TOP', 'LOAD_CONST', 'RETURN_VALUE'];
  // Độ cao của stack sau mỗi lệnh, tính từ tác dụng của từng lệnh
  const effect: Record<string, number> = { RESUME: 0, LOAD_SMALL_INT: 1, STORE_NAME: -1, LOAD_NAME: 1, PUSH_NULL: 1, BINARY_OP: -1, CALL: -2, POP_TOP: -1, LOAD_CONST: 1, RETURN_VALUE: -1 };
  let depth = 0, net = '', mo = '', dac = ''; const chu: HoaVan['chu'] = [], w = W / ops.length;
  ops.forEach((o, i) => { depth += effect[o]; const x = i * w + 4; for (let k = 0; k < 4; k++) { if (k < depth) dac += box(x, 34 - k * 7.5, w - 8, 5.5); else mo += box(x, 34 - k * 7.5, w - 8, 5.5); } net += line(x, 43, x + w - 8, 43); chu.push({ x, y: 50.5, t: o.replace('SMALL_', '').slice(0, 10) }); });
  return { net, mo, dac, chu };
};
/** 2. Từng bit của một câu tiếng Việt trong UTF-8, mỗi cột là một byte */
const bits = (): HoaVan => {
  const bytes = [...new TextEncoder().encode('Máy tính chỉ thấy hai thứ: có điện và không có điện.')].slice(0, 60); let dac = '', mo = '';
  bytes.forEach((b, i) => { for (let k = 0; k < 8; k++) { const x = i * 8 + 1, y = k * 6.6 + 2; if ((b >> (7 - k)) & 1) dac += box(x, y, 5.2, 4.6); else mo += box(x + 1.6, y + 1.8, 2, 1); } });
  return { net: '', mo, dac };
};
/** 3. Cây nhị phân tìm kiếm có 31 nút, nét đậm là đường tìm một số */
const tree = (): HoaVan => {
  let net = '', mo = '', dac = ''; const X = (l: number) => 24 + l * 106, Y = (l: number, i: number) => ((i + .5) * H) / 2 ** l, path = [0, 1, 2, 5, 10];
  for (let l = 0; l < 5; l++) for (let i = 0; i < 2 ** l; i++) {
    const hot = path[l] === i; if (hot) dac += dot(X(l), Y(l, i), 3.4 - l * .3); else net += dot(X(l), Y(l, i), 2.6 - l * .35);
    if (l < 4) for (const c of [2 * i, 2 * i + 1]) { const s = line(X(l) + 4, Y(l, i), X(l + 1) - 4, Y(l + 1, c)); if (hot && path[l + 1] === c) net += s; else mo += s; }
  }
  return { net, mo, dac };
};
/** 4. Đường đồng mức của một hàm loss hình thung lũng, và đường gradient descent đi xuống */
const contour = (): HoaVan => {
  const cx = 350, cy = 30, A = .0011, B = .02, tilt = .1; let mo = '';
  const f = (x: number, y: number) => { const u = x - cx + (y - cy) * tilt * 8, v = y - cy - (x - cx) * tilt * .4; return { gx: 2 * A * u - 2 * B * v * tilt * .4, gy: 2 * A * u * tilt * 8 + 2 * B * v }; };
  for (const c of [.35, 1.4, 3.4, 6.6, 11, 17, 25, 36, 52, 74, 104]) {
    const ps: [number, number][] = []; for (let k = 0; k <= 72; k++) { const a = (k / 72) * 2 * Math.PI, u = Math.sqrt(c / A) * Math.cos(a), v = Math.sqrt(c / B) * Math.sin(a), k1 = tilt * 8, k2 = tilt * .4, dy = (v + k2 * u) / (1 + k1 * k2), dx = u - k1 * dy; ps.push([cx + dx, cy + dy]); } mo += poly(ps);
  }
  const ps: [number, number][] = [[40, 6]]; let dac = '';
  for (let k = 0; k < 26; k++) { const [x, y] = ps[ps.length - 1], g = f(x, y); ps.push([x - g.gx * 46, y - g.gy * 46]); }
  ps.forEach(([x, y], i) => { dac += dot(x, y, i === 0 ? 3 : 1.7); });
  return { net: poly(ps), mo, dac };
};
/** 5. Hai nhóm điểm và đường phân chia mà hồi quy logistic học được từ chính các điểm này */
const scatter = (): HoaVan => {
  const rnd = seeded(7), g = () => Math.sqrt(-2 * Math.log(rnd() + 1e-9)) * Math.cos(2 * Math.PI * rnd()); let net = '', dac = '';
  const pts = Array.from({ length: 96 }, (_, i) => { const c = i % 2; return { x: Math.min(474, Math.max(6, (c ? 325 : 150) + g() * 78)), y: Math.min(51, Math.max(5, (c ? 34 : 22) + g() * 11)), c }; });
  let a = 0, b = 0, c = 0; for (let k = 0; k < 4000; k++) { let da = 0, db = 0, dc = 0; for (const p of pts) { const u = (p.x - 240) / 100, v = (p.y - 28) / 14, e = 1 / (1 + Math.exp(-(a * u + b * v + c))) - p.c; da += e * u; db += e * v; dc += e; } a -= da * .01; b -= db * .01; c -= dc * .01; }
  for (const p of pts) if (p.c) dac += dot(p.x, p.y, 2.2); else net += line(p.x - 2.2, p.y - 2.2, p.x + 2.2, p.y + 2.2) + line(p.x - 2.2, p.y + 2.2, p.x + 2.2, p.y - 2.2);
  const X = (y: number) => 240 + ((-c - b * ((y - 28) / 14)) / a) * 100;
  return { net: net + line(X(0), 0, X(H), H), dac, mo: line(X(0) - 26, 0, X(H) - 26, H) + line(X(0) + 26, 0, X(H) + 26, H) };
};
/** 6. Mạng nhiều lớp, nối đủ giữa hai lớp kề nhau */
const network = (): HoaVan => {
  const sizes = [3, 5, 6, 6, 6, 6, 5, 4, 2], rnd = seeded(3); let net = '', mo = '', dac = ''; const X = (l: number) => 14 + l * 56.5, Y = (l: number, i: number) => H / 2 + (i - (sizes[l] - 1) / 2) * 9.4;
  sizes.forEach((n, l) => { for (let i = 0; i < n; i++) { if (rnd() > .45) dac += dot(X(l), Y(l, i), 2.7); else net += dot(X(l), Y(l, i), 2.5); if (l + 1 < sizes.length) for (let j = 0; j < sizes[l + 1]; j++) { const s = line(X(l) + 3, Y(l, i), X(l + 1) - 3, Y(l + 1, j)); if (rnd() > .86) net += s; else mo += s; } } });
  return { net, mo, dac };
};
/** 7. Attention nhân quả: mỗi token chỉ nhìn các token đứng trước. "nó" nhìn về "mèo" mạnh nhất */
const attention = (): HoaVan => {
  const words = ['con', 'mèo', 'không', 'qua', 'đường', 'vì', 'nó', 'đang', 'buồn', 'ngủ'], w = W / words.length, X = (i: number) => i * w + w / 2; let net = '', mo = '';
  const arc = (a: number, b: number, k: number) => { const h = Math.min(41, 9 + (a - b) * 5.4) + k; return `${M(X(a) - 2, 44)}C${r(X(a) - 2)} ${r(44 - h * 1.32)} ${r(X(b) + 2)} ${r(44 - h * 1.32)} ${r(X(b) + 2)} 44`; };
  const strong = [[6, 1], [9, 6], [4, 3], [8, 6], [9, 1]]; for (let a = 1; a < words.length; a++) for (let b = 0; b < a; b++) { const s = arc(a, b, 0); if (strong.some(([x, y]) => x === a && y === b)) net += s + arc(a, b, 1.3); else mo += s; }
  return { net, mo, chu: words.map((t, i) => ({ x: X(i), y: 53, t })) };
};
/** 8. Một cuộc gọi API: ba dòng system, user, assistant bị cắt thành token. Dòng assistant đang được sinh dần */
const messages = (): HoaVan => {
  const rnd = seeded(21); let net = '', mo = '', dac = '';
  [300, 210, 474].forEach((end, k) => { const y = 5 + k * 17; let x = 3; while (x < end) { const w = 6 + rnd() * 26; if (x + w > 476) break; if (k === 2) { if (x < 330) dac += box(x, y, w, 12); else if (x < 380) net += box(x, y, w, 12); else mo += box(x, y, w, 12); } else net += box(x, y, w, 12); x += w + 3; } });
  return { net, mo, dac };
};
/** 9. Vòng lặp của agent: nghĩ, gọi tool, đọc kết quả, rồi lại nghĩ. Đủ thông tin thì dừng */
const loops = (): HoaVan => {
  const n = 7, step = 53, R = 18, ps: [number, number][] = []; let dac = '', net = '';
  for (let k = 0; k <= n * 48; k++) { const a = (k / 48) * 2 * Math.PI; ps.push([34 + (a / (2 * Math.PI)) * step - R * Math.sin(a) * 1.25, 30 + R * Math.cos(a) - 2]); }
  for (let i = 0; i < n; i++) { const c = 34 + (i + .5) * step; dac += dot(c, 28 - R, 2.8); net += dot(c, 28 + R * .1, 1.2); }
  net += line(34 + n * step, 46, 432, 46) + box(432, 40, 12, 12); dac += box(435, 43, 6, 6);
  return { net: poly(ps) + net, dac };
};
/** 10. Tài liệu bị cắt thành đoạn. Vài đoạn khớp câu hỏi được kéo ra */
const chunks = (): HoaVan => {
  const rnd = seeded(11), pick = [2, 6, 7]; let net = '', mo = '', dac = '';
  for (let i = 0; i < 12; i++) { const x = 4 + i * 29, hot = pick.includes(i); const n = 7; for (let k = 0; k < n; k++) { const w = k === n - 1 ? 8 + rnd() * 6 : 17 + rnd() * 4, y = 9 + k * 6.4; if (hot && k > 1 && k < 5) dac += box(x + 2, y - .8, w - 1, 1.8); else mo += line(x + 2, y, x + 2 + w, y); }
    if (hot) { net += box(x - 1, 18, 25, 21); net += `${M(x + 11.5, 18)}C${r(x + 11.5)} ${r(-4 + (i % 2) * 4)} ${r(408)} ${r(-6 + (i % 3) * 5)} 426 28`; } mo += box(x - 1, 3, 25, 50); }
  return { net: net + dot(432, 28, 9), mo, dac: dac + dot(432, 28, 4) };
};
/** 11. Bộ câu hỏi chấm: gạch là qua, chéo là trượt */
const checks = (): HoaVan => {
  const rnd = seeded(5); let net = '', dac = '', mo = '';
  for (let i = 0; i < 30; i++) for (let k = 0; k < 4; k++) { const x = 5 + i * 16, y = 3 + k * 13.4, bad = rnd() < .09 - i * .002; if (bad) dac += box(x, y, 10, 10); else { net += poly([[x + 2, y + 5.4], [x + 4.3, y + 7.6], [x + 8.4, y + 2.6]]); mo += box(x, y, 10, 10); } }
  return { net, mo, dac };
};
/** 12. Dấu vết của một request: mỗi thanh là một việc, việc con nằm trong việc cha */
const trace = (): HoaVan => {
  const spans = [[0, 474], [6, 58], [66, 152], [72, 104], [108, 148], [160, 440], [166, 210], [216, 430], [444, 470]], rows = [0, 1, 1, 2, 2, 1, 2, 2, 1]; let net = '', dac = '', mo = '';
  for (let x = 0; x <= 480; x += 40) mo += line(x + 2, 0, x + 2, H);
  spans.forEach(([a, b], i) => { const y = 6 + rows[i] * 12; if (i === 7 || i === 3) dac += box(a + 2, y, b - a, 7.5); else net += box(a + 2, y, b - a, 7.5); });
  const rnd = seeded(9); let up = ''; for (let i = 0; i <= 78; i++) { const y = 52 - (i > 45 && i < 50 ? 8 : 0) - rnd() * 4; up += (i ? L : M)(2 + i * 6, y); }
  return { net: net + up, mo, dac };
};
export const HOA_VAN: HoaVan[] = [python(), bits(), tree(), contour(), scatter(), network(), attention(), messages(), loops(), chunks(), checks(), trace()];
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
/** Ruột của thẻ symbol. Màu và độ dày nét lấy từ CSS của chỗ dùng */
export const ruot = ({ net, mo, dac, chu }: HoaVan, giua = false) => [mo && `<path d="${mo}" fill="none" stroke="currentColor" vector-effect="non-scaling-stroke" opacity=".42"/>`, net && `<path d="${net}" fill="none" stroke="currentColor" vector-effect="non-scaling-stroke"/>`, dac && `<path d="${dac}" fill="currentColor"/>`, chu && `<g fill="currentColor" font-size="${giua ? 8.5 : 5.2}"${giua ? ' text-anchor="middle"' : ''}>${chu.map((c) => `<text x="${r(c.x)}" y="${r(c.y)}">${esc(c.t)}</text>`).join('')}</g>`].filter(Boolean).join('');

/* ---- Mặt trên của 12 tấm trong khối 3D ở trang chủ: khung vuông 480 x 480, cùng ý với hoa văn dải ở trên ---- */
export const V = 480;
const khoiLenh = (): HoaVan => {
  const ops = [['RESUME', ''], ['LOAD_SMALL_INT', '25'], ['STORE_NAME', 'gia'], ['LOAD_NAME', 'print'], ['PUSH_NULL', ''], ['LOAD_NAME', 'gia'], ['LOAD_SMALL_INT', '2'], ['BINARY_OP', '*'], ['CALL', '1'], ['POP_TOP', ''], ['LOAD_CONST', 'None'], ['RETURN_VALUE', '']];
  return { net: line(74, 20, 74, 460), chu: ops.flatMap(([a, b], i) => [{ x: 26, y: 48 + i * 37, t: String(i * 2) }, { x: 96, y: 48 + i * 37, t: a }, { x: 366, y: 48 + i * 37, t: b }]) };
};
const khoiBit = (): HoaVan => {
  const bytes = [...new TextEncoder().encode('Máy tính chỉ thấy hai thứ: có điện và không có điện.')].slice(0, 50); let dac = '', mo = '';
  bytes.forEach((b, i) => { for (let k = 0; k < 8; k++) { const n = i * 8 + k, x = 26 + (n % 20) * 21.6, y = 26 + Math.floor(n / 20) * 21.6; if ((b >> (7 - k)) & 1) dac += box(x, y, 16, 16); else mo += box(x, y, 16, 16); } });
  return { net: '', mo, dac };
};
const khoiCay = (): HoaVan => {
  let net = '', mo = '', dac = ''; const path = [0, 1, 2, 5, 10], X = (l: number, i: number) => 20 + ((i + .5) * 440) / 2 ** l, Y = (l: number) => 48 + l * 96;
  for (let l = 0; l < 5; l++) for (let i = 0; i < 2 ** l; i++) { const hot = path[l] === i, q = 13 - l * 1.7; if (hot) dac += dot(X(l, i), Y(l), q); else net += dot(X(l, i), Y(l), q); if (l < 4) for (const c of [2 * i, 2 * i + 1]) { const s = line(X(l, i), Y(l) + q, X(l + 1, c), Y(l + 1) - q + 1.7); if (hot && path[l + 1] === c) net += s + line(X(l, i) + 1, Y(l) + q, X(l + 1, c) + 1, Y(l + 1) - q + 1.7); else mo += s; } }
  return { net, mo, dac };
};
const khoiLoss = (): HoaVan => {
  const cx = 290, cy = 270, A = .0016, B = .0125, c = Math.cos(.5), s = Math.sin(.5); let mo = '', dac = '';
  for (const v of [2, 8, 18, 34, 56, 86, 124, 172, 232, 306, 396]) { const ps: [number, number][] = []; for (let k = 0; k <= 80; k++) { const a = (k / 80) * 2 * Math.PI, u = Math.sqrt(v / A) * Math.cos(a), w = Math.sqrt(v / B) * Math.sin(a); ps.push([cx + u * c - w * s, cy + u * s + w * c]); } mo += poly(ps); }
  const ps: [number, number][] = [[52, 60]]; for (let k = 0; k < 24; k++) { const [x, y] = ps[ps.length - 1], u = (x - cx) * c + (y - cy) * s, w = -(x - cx) * s + (y - cy) * c, gu = 2 * A * u * 72, gw = 2 * B * w * 72; ps.push([x - gu * c + gw * s, y - gu * s - gw * c]); }
  ps.forEach(([x, y], i) => { dac += dot(x, y, i ? 5 : 9); }); return { net: poly(ps), mo, dac };
};
const khoiDiem = (): HoaVan => {
  const rnd = seeded(12), g = () => Math.sqrt(-2 * Math.log(rnd() + 1e-9)) * Math.cos(2 * Math.PI * rnd()); let net = '', dac = '';
  for (let i = 0; i < 110; i++) { const k = i % 2, x = (k ? 320 : 160) + g() * 66, y = (k ? 300 : 175) + g() * 66; if (x < 22 || y < 22 || x > 458 || y > 458) continue; if (k) dac += dot(x, y, 6.5); else net += line(x - 6, y - 6, x + 6, y + 6) + line(x - 6, y + 6, x + 6, y - 6); }
  return { net: net + line(38, 458, 442, 22), mo: line(8, 420, 400, 0) + line(78, 480, 480, 60), dac };
};
const khoiMang = (): HoaVan => {
  const sizes = [4, 7, 7, 7, 3], rnd = seeded(8); let net = '', mo = '', dac = ''; const X = (l: number) => 48 + l * 96, Y = (l: number, i: number) => 240 + (i - (sizes[l] - 1) / 2) * 60;
  sizes.forEach((n, l) => { for (let i = 0; i < n; i++) { if (rnd() > .5) dac += dot(X(l), Y(l, i), 11); else net += dot(X(l), Y(l, i), 11); if (l + 1 < sizes.length) for (let j = 0; j < sizes[l + 1]; j++) { const s = line(X(l) + 12, Y(l, i), X(l + 1) - 12, Y(l + 1, j)); if (rnd() > .85) net += s; else mo += s; } } }); return { net, mo, dac };
};
/** Ma trận attention nhân quả 12 x 12: hàng là token đang đọc, cột là token được nhìn, ô càng to càng chú ý. Mỗi hàng cộng lại bằng 1 */
export const trongSo = (() => { const rnd = seeded(31); return Array.from({ length: 12 }, (_, a) => { const e = Array.from({ length: a + 1 }, (_, b) => Math.exp(rnd() * 3 + (a === b ? .8 : 0))), t = e.reduce((x, y) => x + y); return e.map((x) => x / t); }); })();
const khoiAttention = (): HoaVan => { let dac = '', mo = ''; for (let a = 0; a < 12; a++) for (let b = 0; b < 12; b++) { const x = 24 + b * 36, y = 24 + a * 36; mo += box(x, y, 36, 36); if (b <= a) { const s = Math.max(5, 32 * Math.sqrt(trongSo[a][b])); dac += box(x + 18 - s / 2, y + 18 - s / 2, s, s); } } return { net: '', mo, dac }; };
const khoiMessage = (): HoaVan => {
  const rnd = seeded(4); let net = '', mo = '', dac = '';
  for (let k = 0; k < 11; k++) { const y = 26 + k * 40, role = k < 3 ? 0 : k < 5 ? 1 : 2, end = [440, 400, 452, 452, 260, 452, 452, 452, 452, 452, 300][k]; let x = 26; while (x < end) { const w = Math.min(26 + rnd() * 70, 456 - x); if (w < 14) break; if (role === 2 && k < 9) dac += box(x, y, w, 26); else if (role === 2) mo += box(x, y, w, 26); else net += box(x, y, w, 26); x += w + 7; } }
  return { net, mo, dac };
};
const khoiVong = (): HoaVan => {
  const ps: [number, number][] = [], n = 4; let net = '', dac = '', mo = ''; const at = (a: number): [number, number] => { const q = 205 - (a / (2 * Math.PI * n)) * 165; return [240 + q * Math.sin(a), 240 - q * Math.cos(a)]; };
  for (let k = 0; k <= n * 60; k++) ps.push(at((k / 60) * 2 * Math.PI));
  for (let k = 0; k < n * 3; k++) { const [x, y] = at((k * 2 * Math.PI) / 3); if (k % 3 === 0) dac += dot(x, y, 10); else net += dot(x, y, 8); }
  for (let k = 0; k < 3; k++) { const a = (k * 2 * Math.PI) / 3; mo += line(240, 240, 240 + 225 * Math.sin(a), 240 - 225 * Math.cos(a)); } return { net: poly(ps) + net, mo, dac: dac + box(228, 188, 24, 24) };
};
const khoiTaiLieu = (): HoaVan => {
  const rnd = seeded(17), pick = [1, 8, 15]; let net = '', mo = '', dac = '';
  for (let i = 0; i < 20; i++) { const x = 26 + (i % 5) * 88, y = 24 + Math.floor(i / 5) * 112, hot = pick.includes(i); if (hot) net += box(x, y, 72, 94) + box(x + 2, y + 2, 68, 90); else mo += box(x, y, 72, 94); for (let k = 0; k < 6; k++) { const w = (k === 5 ? 20 : 40) + rnd() * 14, yy = y + 15 + k * 13; if (hot) dac += box(x + 10, yy, w, 5); else mo += line(x + 10, yy + 2, x + 10 + w, yy + 2); } }
  return { net, mo, dac };
};
const khoiCham = (): HoaVan => { const rnd = seeded(5); let net = '', dac = '', mo = ''; for (let i = 0; i < 100; i++) { const x = 27 + (i % 10) * 43, y = 27 + Math.floor(i / 10) * 43; if (rnd() < .09) dac += box(x, y, 34, 34); else { net += poly([[x + 8, y + 18], [x + 15, y + 25], [x + 27, y + 10]]); mo += box(x, y, 34, 34); } } return { net, mo, dac }; };
const khoiVet = (): HoaVan => {
  const spans = [[24, 456], [30, 96], [104, 210], [112, 160], [164, 204], [218, 420], [226, 268], [274, 408], [280, 330], [336, 402], [426, 452]]; let net = '', mo = '', dac = '';
  for (let k = 0; k < 10; k++) mo += line(24 + k * 48, 20, 24 + k * 48, 460); spans.forEach(([a, b], i) => { const y = 28 + i * 30; if ([3, 7, 9].includes(i)) dac += box(a, y, b - a, 19); else net += box(a, y, b - a, 19); });
  const rnd = seeded(9); let up = ''; for (let i = 0; i <= 54; i++) up += (i ? L : M)(24 + i * 8, 446 - (i > 30 && i < 35 ? 48 : 0) - rnd() * 22); return { net: net + up, mo, dac };
};
export const MAT: HoaVan[] = [khoiLenh(), khoiBit(), khoiCay(), khoiLoss(), khoiDiem(), khoiMang(), khoiAttention(), khoiMessage(), khoiVong(), khoiTaiLieu(), khoiCham(), khoiVet()];
export const ruotMat = ({ net, mo, dac, chu }: HoaVan) => [mo && `<path d="${mo}" fill="none" stroke="currentColor" opacity=".45"/>`, net && `<path d="${net}" fill="none" stroke="currentColor"/>`, dac && `<path d="${dac}" fill="currentColor"/>`, chu && `<g fill="currentColor" font-size="25">${chu.map((c) => `<text x="${r(c.x)}" y="${r(c.y)}">${esc(c.t)}</text>`).join('')}</g>`].filter(Boolean).join('');
