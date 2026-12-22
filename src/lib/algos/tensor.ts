import type { BaseFrame } from '../types';
/** Shape của tensor sau từng lớp. Số liệu tính bằng công thức, không ghi tay, để đổi cấu hình là shape đổi theo. */
export interface Lop { ten: string; shape: number[]; say: string }
export interface TensorFrame extends BaseFrame { at: number }
export type Mang = 'mlp' | 'cnn' | 'gpt';
export const MANG: Record<Mang, { ten: string; chieu: string[][] }> = { mlp: { ten: 'MLP đọc chữ số', chieu: [['ảnh', 'số']] }, cnn: { ten: 'CNN', chieu: [['kênh', 'cao', 'rộng'], ['số']] }, gpt: { ten: 'Một khối Transformer', chieu: [['token', 'số'], ['đầu', 'token', 'token']] } };

export function lopCua(m: Mang, n: number): Lop[] {
  if (m === 'mlp') return [
    { ten: 'Đầu vào', shape: [n, 784], say: `${n} ảnh, mỗi ảnh 28 × 28 trải phẳng thành 784 số.` },
    { ten: 'Linear', shape: [n, 128], say: `Nhân với W (784, 128). Hai số 784 gặp nhau và biến mất. Lớp này có ${784 * 128 + 128} tham số.` },
    { ten: 'ReLU', shape: [n, 128], say: 'ReLU xét từng số một: âm thì thành 0. Shape không đổi, không có tham số nào.' },
    { ten: 'Linear', shape: [n, 10], say: `Nhân với W (128, 10). Mỗi ảnh còn 10 điểm số, mỗi chữ số một điểm. Lớp này có ${128 * 10 + 10} tham số.` },
    { ten: 'Softmax', shape: [n, 10], say: 'Mỗi hàng thành 10 xác suất cộng lại bằng 1. Shape vẫn vậy.' }];
  if (m === 'cnn') { const k = n, h1 = 28 - k + 1, h2 = Math.floor(h1 / 2), h3 = h2 - k + 1, h4 = Math.floor(h3 / 2); return [
    { ten: 'Ảnh', shape: [1, 28, 28], say: 'Một ảnh xám: 1 kênh, cao 28, rộng 28.' },
    { ten: 'Conv, 8 bộ lọc', shape: [8, h1, h1], say: `Bộ lọc ${k} × ${k} trượt khắp ảnh. 28 − ${k} + 1 = ${h1}. Mỗi bộ lọc cho ra một kênh. Chỉ ${8 * (k * k + 1)} tham số.` },
    { ten: 'Max pool 2', shape: [8, h2, h2], say: `Cứ ô 2 × 2 giữ số lớn nhất: ${h1} còn ${h2}. Không có tham số.` },
    { ten: 'Conv, 16 bộ lọc', shape: [16, h3, h3], say: `Mỗi bộ lọc nhìn cả 8 kênh: ${h2} − ${k} + 1 = ${h3}. Có ${16 * (8 * k * k + 1)} tham số.` },
    { ten: 'Max pool 2', shape: [16, h4, h4], say: `Còn ${h4} × ${h4}. Ảnh nhỏ dần, số kênh tăng dần.` },
    { ten: 'Trải phẳng', shape: [16 * h4 * h4], say: `16 × ${h4} × ${h4} = ${16 * h4 * h4} số thành một hàng.` },
    { ten: 'Linear', shape: [10], say: `Mười điểm số cuối cùng. Lớp này có ${16 * h4 * h4 * 10 + 10} tham số, thường nhiều nhất cả mạng.` }]; }
  return [
    { ten: 'Embedding', shape: [n, 64], say: `${n} token, mỗi token là một vector 64 số.` },
    { ten: 'Q, K, V theo đầu', shape: [4, n, 16], say: '64 số chia cho 4 đầu, mỗi đầu 16 số.' },
    { ten: 'Bảng điểm', shape: [4, n, n], say: `Q nhân K chuyển vị: mỗi đầu một bảng ${n} × ${n}, token nào nhìn token nào. Câu dài gấp đôi thì bảng to gấp bốn.` },
    { ten: 'Trộn V', shape: [4, n, 16], say: `Bảng (${n}, ${n}) nhân V (${n}, 16). Quay lại 16 số cho mỗi token ở mỗi đầu.` },
    { ten: 'Ghép đầu', shape: [n, 64], say: '4 đầu ghép lại thành 64 số. Giống hệt shape lúc vào, nên cộng được với đường tắt.' },
    { ten: 'MLP phình ra', shape: [n, 256], say: 'Mỗi token tự xử lý riêng, phình ra gấp 4.' },
    { ten: 'MLP thu lại', shape: [n, 64], say: 'Thu về 64. Vào thế nào ra thế ấy, nên xếp chồng được hàng chục khối.' }];
}
export const chu = (s: number[]) => `(${s.join(', ')})`;
export function khung(lop: Lop[]): TensorFrame[] {
  return lop.map((l, i) => {
    const sau = lop[i + 1]; let ask: TensorFrame['ask'] = null;
    if (sau && chu(sau.shape) !== chu(l.shape)) {
      const sai = [...new Set([chu(l.shape), chu([...sau.shape].reverse()), chu(sau.shape.map((x, k) => (k ? x : x + 1)))])].filter((x) => x !== chu(sau.shape)).slice(0, 2);
      const o = [chu(sau.shape), ...sai]; if (i % 2) o.reverse();
      ask = { q: `Lớp tới là ${sau.ten}. Shape ra là gì?`, options: o.map((x) => ({ label: x, ok: x === chu(sau.shape), hint: 'Chưa đúng. Chiều nào bị nhân mất, chiều nào mới sinh ra?' })) };
    }
    return { at: i, say: `${l.ten}: ${chu(l.shape)}. ${l.say}`, ask };
  });
}
