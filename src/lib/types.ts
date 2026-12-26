export interface Ask { q: string; options: { label: string; ok: boolean; hint?: string }[] }
/** Mọi thuật toán đều sinh ra danh sách bước theo dạng này. Bộ điều khiển chỉ cần biết chừng đó. */
export interface BaseFrame { say: string; ask?: Ask | null }

export type TestCase = {
  name: string;
  /** Cột "đầu vào" và "phải ra" hiện trong bảng test */
  show: [input: string, expect: string];
} & ({ args: string[] | string; expect: string } | { check: string } | { stdin: string[]; expect: string } | { /** Những thứ đề không cho dùng, xem tim_cam trong soi.py */ cam: string[] });

export interface TaskSpec {
  id: string;
  lesson: string;
  title: string;
  level?: 'Dễ' | 'Vừa' | 'Khó' | 'Thư viện';
  /** Mỗi phần tử là một đoạn. Chữ trong dấu `...` hiện dạng code */
  statement: string[];
  example?: { input: string; output: string };
  mode: 'function' | 'script';
  entry?: string;
  file: string;
  starter: string;
  hints: [string, string, string];
  tests: TestCase[];
  /** Lời giải mẫu dài bao nhiêu dòng, tính lúc dựng web */
  dong?: number;
  /** Dữ liệu mẫu cho nút Chạy thử */
  trial: string;
}
export interface PyError { type: string; message: string; line: number | null; friendly: string }
/** Kết quả một lần bấm Chạy. `anh` là các hình PNG do plt.show() gửi ra, dạng base64 */
export interface RunResult { out: string; error: PyError | null; anh?: string[]; nhac?: string }
export interface TestResult { name: string; ok: boolean; got: string; error: PyError | null; /** Test về luật của đề, không phải về kết quả */ luat?: boolean }
/** `meo`: lời nhắc dựa vào chỗ sai. `that`: có phải một lần thử thật không */
export interface Graded { results: TestResult[]; out: string; meo: string[]; that: boolean }
