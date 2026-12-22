import type { TaskSpec } from '../lib/types';

const say = (ten: string, gio: number, ngay: number) => `${ten} học ${gio} giờ/ngày, sau ${ngay} ngày được ${gio * ngay} giờ`;
const study = (name: string, ten: string, gio: number, ngay: number) => ({
  name, show: [`${ten}, ${gio}, ${ngay}`, `${gio * ngay} giờ`] as [string, string], stdin: [ten, String(gio), String(ngay)], expect: say(ten, gio, ngay),
});

export const gioHoc: TaskSpec = {
  id: 'gio-hoc', lesson: 'python-chay-code', title: 'Tính tổng giờ học', mode: 'script', file: 'study_time.py',
  statement: ['Viết chương trình hỏi lần lượt: tên, số giờ học mỗi ngày, số ngày. Sau đó in ra một câu giống hệt mẫu.'],
  example: { input: 'Trọng\n3\n30', output: say('Trọng', 3, 30) },
  starter: '# Hỏi tên, số giờ mỗi ngày, số ngày\n# rồi in ra một câu như mẫu\n',
  hints: [
    'Phải hỏi ba thứ. Vậy cần gọi input() mấy lần, và cần mấy cái tên để giữ câu trả lời?',
    'input() luôn trả về string, kể cả khi bạn gõ số. Muốn nhân được thì phải đổi kiểu. Đổi ở dòng nào, bằng hàm nào?',
    'Trong f-string, chữ thường giữ nguyên, chỗ cần thay đặt trong { }. Tính tổng trước, gắn cho nó một cái tên, rồi đưa tên đó vào { }.',
  ],
  tests: [study('Như mẫu', 'Trọng', 3, 30), study('Số khác', 'An', 2, 7), study('Không học giờ nào', 'Bình', 0, 10), study('Số lớn', 'Chi', 12, 365)],
  trial: 'Trọng\n3\n30',
};

const sum = (name: string, a: number, b: number) => ({ name, show: [`${a}, ${b}`, String(a + b)] as [string, string], stdin: [String(a), String(b)], expect: String(a + b) });
export const congHaiSo: TaskSpec = {
  id: 'cong-hai-so', lesson: 'python-chay-code', title: 'Cộng hai số', level: 'Dễ', mode: 'script', file: 'cong.py',
  statement: ['Đọc hai số nguyên, mỗi số một dòng. In ra tổng của chúng.', 'Nếu nhập 3 và 4 mà ra 34, đọc lại bảng tên trong phần minh họa: hai giá trị đó đang là kiểu gì?'],
  example: { input: '3\n4', output: '7' },
  starter: '',
  hints: ['Hai lần input(), hai cái tên.', 'Dấu + với hai string là nối chữ. Dấu + với hai số mới là cộng.', 'Đổi sang số ngay lúc đọc vào, để phần dưới không phải nghĩ về kiểu nữa.'],
  tests: [sum('Như mẫu', 3, 4), sum('Có số âm', 10, -2), sum('Số 0', 0, 0), sum('Số lớn', 123456, 654321)],
  trial: '3\n4',
};

const time = (name: string, s: number) => {
  const out = `${Math.floor(s / 3600)} giờ ${Math.floor((s % 3600) / 60)} phút ${s % 60} giây`;
  return { name, show: [String(s), out] as [string, string], stdin: [String(s)], expect: out };
};
export const doiGiay: TaskSpec = {
  id: 'doi-giay', lesson: 'python-chay-code', title: 'Đổi giây sang giờ, phút, giây', level: 'Vừa', mode: 'script', file: 'doi_giay.py',
  statement: ['Đọc một số giây. In ra số giờ, số phút và số giây còn lại, đúng dạng như mẫu.', 'Hai phép tính cần dùng: `17 // 5` ra `3` (chia lấy phần nguyên), `17 % 5` ra `2` (phần dư). Với số nguyên không âm, `//` giống phép `/` giữa hai số `int` trong C++.'],
  example: { input: '3725', output: '1 giờ 2 phút 5 giây' },
  starter: '',
  hints: ['Một giờ có 3600 giây. Lấy ra được mấy giờ trọn vẹn?', 'Lấy hết giờ ra rồi thì còn dư bao nhiêu giây? Phần dư đó mới đem chia thành phút.', 'Tính lần lượt ba tên: gio, phut, giay. Mỗi tên một dòng, thử bằng tay với 3725 trước khi nộp.'],
  tests: [time('Như mẫu', 3725), time('Chưa tới một phút', 59), time('Tròn một giờ', 3600), time('Sát một ngày', 86399), time('Không giây', 0)],
  trial: '3725',
};
export default [gioHoc, congHaiSo, doiGiay];
