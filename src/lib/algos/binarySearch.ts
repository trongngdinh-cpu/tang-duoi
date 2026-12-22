import type { BaseFrame } from '../types';

export interface BsFrame extends BaseFrame {
  /** 1 đến 7, khớp với BS_STEPS và BS_PY_LINES */
  line: number;
  lo: number;
  hi: number;
  mid: number | null;
  moved: '' | 'lo' | 'hi';
  compares: number;
  /** Vùng còn phải tìm ở đầu mỗi vòng lặp */
  rounds: [number, number][];
  found: boolean;
}

export const BS_STEPS = [
  'Đặt lo ở ô đầu, hi ở ô cuối',
  'Còn ô để tìm thì lặp lại:',
  'Lấy mid là ô ở giữa',
  'Bằng số cần tìm: xong',
  'Nhỏ hơn: bỏ nửa trái',
  'Lớn hơn: bỏ nửa phải',
  'Hết ô: số đó không có',
];

/** Dãy phải tăng dần. Hàm chỉ sinh ra các bước, không đụng gì tới giao diện. */
export function binarySearchFrames(a: number[], x: number): BsFrame[] {
  const out: BsFrame[] = [];
  let lo = 0, hi = a.length - 1, compares = 0;
  let rounds: [number, number][] = [];
  const add = (f: Partial<BsFrame> & { line: number; say: string }) =>
    out.push({ lo, hi, compares, rounds, mid: null, moved: '', found: false, ...f });

  add({ line: 1, say: a.length ? `Chưa biết gì cả: ${x} có thể nằm ở bất kỳ ô nào trong ${a.length} ô.` : 'Dãy rỗng nên không có ô nào để tìm.' });
  while (lo <= hi) {
    rounds = [...rounds, [lo, hi]];
    const mid = Math.floor((lo + hi) / 2);
    const v = a[mid];
    const answer = v === x ? 'hit' : v < x ? 'left' : 'right';
    const hint = `Chưa đúng. So ${v} với ${x}: phía nào chắc chắn không chứa ${x}?`;
    add({
      line: 3, mid,
      say: `Lấy ô giữa: (${lo} + ${hi}) chia 2, bỏ phần lẻ, được ${mid}. Ô ${mid} chứa ${v}. So ${v} với ${x}.`,
      ask: {
        q: 'Bước tiếp theo là gì?',
        options: [
          { label: 'Bỏ nửa trái', ok: answer === 'left', hint },
          { label: 'Bỏ nửa phải', ok: answer === 'right', hint },
          { label: 'Đã tìm thấy', ok: answer === 'hit', hint },
        ],
      },
    });
    compares++;
    if (answer === 'hit') {
      add({ line: 4, mid, found: true, say: `${v} đúng là số cần tìm, nằm ở ô ${mid}. Xong sau ${compares} lần so sánh.` });
      return out;
    }
    if (answer === 'left') {
      lo = mid + 1;
      add({ line: 5, moved: 'lo', say: `${v} nhỏ hơn ${x}. Dãy tăng dần nên mọi ô bên trái cũng nhỏ hơn ${x}. Bỏ hết, lo nhảy sang ô ${lo}.` });
    } else {
      hi = mid - 1;
      add({ line: 6, moved: 'hi', say: `${v} lớn hơn ${x}. Dãy tăng dần nên mọi ô bên phải cũng lớn hơn ${x}. Bỏ hết, hi lùi về ${hi < 0 ? 'trước ô 0' : 'ô ' + hi}.` });
    }
  }
  add({ line: 7, say: `Không còn ô nào để tìm. ${x} không có trong dãy, kết luận sau ${compares} lần so sánh.` });
  return out;
}

/** Số lần so sánh nhiều nhất với dãy n phần tử */
export const worstCompares = (n: number) => (n < 1 ? 0 : Math.floor(Math.log2(n)) + 1);

export const MAX_CELLS = 16;
/** Đọc dãy số người học gõ vào. Trả về cả lời nhắn nếu phải chỉnh lại dữ liệu. */
export function parseNumbers(text: string): { values: number[]; note: string } {
  const parts = text.split(/[,;\s]+/).filter(Boolean);
  const nums = parts.map(Number).filter((n) => Number.isFinite(n));
  const cut = nums.slice(0, MAX_CELLS);
  const sorted = [...cut].sort((p, q) => p - q);
  const notes: string[] = [];
  if (nums.length < parts.length) notes.push('Đã bỏ qua phần không phải số.');
  if (nums.length > MAX_CELLS) notes.push(`Chỉ vẽ ${MAX_CELLS} số đầu.`);
  if (cut.some((v, i) => v !== sorted[i])) notes.push('Đã sắp lại cho tăng dần, vì Binary Search cần điều này.');
  return { values: sorted, note: notes.join(' ') };
}
