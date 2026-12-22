import type { TaskSpec } from '../lib/types';

/** Dãy giả đếm số lần bị đọc. Đọc quá nhiều thì dừng luôn, khỏi chờ. */
const COUNTER = `
class Dem:
    def __init__(self, n, gia_tri):
        self.n, self.gia_tri, self.xem = n, gia_tri, 0
    def __len__(self):
        return self.n
    def __getitem__(self, i):
        if not isinstance(i, int):
            raise TypeError("chỉ số phải là số nguyên, hãy dùng //")
        if i < 0:
            i += self.n
        if not 0 <= i < self.n:
            raise IndexError("list index out of range")
        self.xem += 1
        assert self.xem <= 200, "đã đọc hơn 200 ô, vẫn chưa bỏ được một nửa mỗi lần"
        return self.gia_tri(i)
`;

export const binarySearch: TaskSpec = {
  id: 'binary-search', lesson: 'binary-search', title: 'Tự viết Binary Search', mode: 'function', entry: 'binary_search', file: 'binary_search.py',
  statement: ['Viết hàm nhận một list tăng dần `a` và một số `x`. Trả về vị trí của `x`, hoặc `-1` nếu không có.', 'Có một test dùng dãy một triệu số và đếm số ô bạn đọc. Tìm lần lượt từng ô sẽ không qua.'],
  starter: 'def binary_search(a, x):\n    # a: list số tăng dần\n    # x: số cần tìm\n    # trả về vị trí của x, hoặc -1\n    ...\n',
  hints: [
    'Mỗi vòng cần biết vùng nào còn phải tìm. Cần mấy biến để nhớ vùng đó? Khi nào thì hết vùng?',
    'So xong ô mid rồi thì ô đó có cần ở lại trong vùng tìm nữa không?',
    'Tự chạy tay với dãy một phần tử và dãy hai phần tử. Vòng lặp có dừng không?',
  ],
  tests: [
    { name: 'Có trong dãy', show: ['[3, 8, 12, 17], 12', '2'], args: ['[3, 8, 12, 17]', '12'], expect: '2' },
    { name: 'Không có', show: ['[3, 8, 12, 17], 5', '-1'], args: ['[3, 8, 12, 17]', '5'], expect: '-1' },
    { name: 'List rỗng', show: ['[], 1', '-1'], args: ['[]', '1'], expect: '-1' },
    { name: 'Một phần tử', show: ['[7], 7', '0'], args: ['[7]', '7'], expect: '0' },
    { name: 'Hai đầu dãy', show: ['[1, 4, 9], tìm 1 và 9', '0 và 2'], check: 'got = (fn([1, 4, 9], 1), fn([1, 4, 9], 9))\nassert got == (0, 2), f"ra {got[0]} và {got[1]}"' },
    { name: 'Số trùng nhau', show: ['[2, 2, 2], 2', '0, 1 hoặc 2'], check: 'got = fn([2, 2, 2], 2)\nassert got in (0, 1, 2), f"ra {got}"' },
    { name: '500 dãy ngẫu nhiên', show: ['so với tìm lần lượt', 'khớp nhau'], check: 'import random\nr = random.Random(7)\nfor _ in range(500):\n    a = sorted(r.sample(range(30), r.randrange(0, 9)))\n    x = r.randrange(30)\n    got, want = fn(list(a), x), (a.index(x) if x in a else -1)\n    assert got == want, f"{a}, {x}: ra {got}, đúng là {want}"' },
    { name: 'Một triệu số', show: ['tìm số cuối dãy', 'đọc dưới 200 ô'], check: COUNTER + 'a = Dem(1_000_000, lambda i: i * 2)\ngot = fn(a, 1_999_998)\nassert got == 999_999, f"ra {got}"' },
  ],
  trial: 'binary_search([3, 8, 12, 17], 12)',
};

export const viTriChen: TaskSpec = {
  id: 'vi-tri-chen', lesson: 'binary-search', title: 'Vị trí chèn', level: 'Dễ', mode: 'function', entry: 'vi_tri_chen', file: 'vi_tri_chen.py',
  statement: ['Dãy `a` tăng dần. Trả về vị trí đầu tiên có giá trị lớn hơn hoặc bằng `x`. Nếu mọi số đều nhỏ hơn `x` thì trả về `len(a)`.', 'Đây là chỗ cần chèn `x` vào để dãy vẫn tăng dần.'],
  example: { input: 'vi_tri_chen([10, 20, 30], 25)', output: '2' },
  starter: 'def vi_tri_chen(a, x):\n    ...\n',
  hints: ['Không còn khái niệm "không tìm thấy" nữa. Câu hỏi giờ là: ô nào là ô đầu tiên đủ lớn?', 'Khi a[mid] đã đủ lớn, mid có thể chính là đáp án. Bỏ phần nào thì không làm mất đáp án?', 'Khi vòng lặp dừng, lo đang đứng ở đâu? Thử với [10, 20, 30] và 25, 5, 35.'],
  tests: [
    { name: 'Chèn vào giữa', show: ['[10, 20, 30], 25', '2'], args: ['[10, 20, 30]', '25'], expect: '2' },
    { name: 'Đã có sẵn', show: ['[10, 20, 30], 20', '1'], args: ['[10, 20, 30]', '20'], expect: '1' },
    { name: 'Nhỏ hơn tất cả', show: ['[10, 20, 30], 5', '0'], args: ['[10, 20, 30]', '5'], expect: '0' },
    { name: 'Lớn hơn tất cả', show: ['[10, 20, 30], 35', '3'], args: ['[10, 20, 30]', '35'], expect: '3' },
    { name: 'List rỗng', show: ['[], 1', '0'], args: ['[]', '1'], expect: '0' },
    { name: 'Số trùng nhau', show: ['[4, 4, 4], 4', '0'], args: ['[4, 4, 4]', '4'], expect: '0' },
    { name: '500 dãy ngẫu nhiên', show: ['so với bisect_left', 'khớp nhau'], check: 'import random, bisect\nr = random.Random(3)\nfor _ in range(500):\n    a = sorted(r.choices(range(12), k=r.randrange(0, 9)))\n    x = r.randrange(-1, 13)\n    got, want = fn(list(a), x), bisect.bisect_left(a, x)\n    assert got == want, f"{a}, {x}: ra {got}, đúng là {want}"' },
    { name: 'Một triệu số', show: ['dãy dài', 'đọc dưới 200 ô'], check: COUNTER + 'a = Dem(1_000_000, lambda i: i * 2)\ngot = fn(a, 777_777)\nassert got == 388_889, f"ra {got}"' },
  ],
  trial: 'vi_tri_chen([10, 20, 30], 25)',
};

export const demSoLan: TaskSpec = {
  id: 'dem-so-lan', lesson: 'binary-search', title: 'Đếm số lần xuất hiện', level: 'Vừa', mode: 'function', entry: 'dem_so_lan', file: 'dem_so_lan.py',
  statement: ['Dãy `a` tăng dần và có thể có số trùng nhau. Trả về số lần `x` xuất hiện.', 'Có một test là dãy một triệu số giống hệt nhau. Tìm thấy một số rồi đếm lan ra hai bên sẽ không qua.'],
  example: { input: 'dem_so_lan([1, 2, 2, 2, 5], 2)', output: '3' },
  starter: 'def dem_so_lan(a, x):\n    ...\n',
  hints: ['Các số bằng x nằm liền nhau. Biết hai đầu mút của đoạn đó thì có cần đếm từng ô không?', 'Bài Vị trí chèn đã cho bạn đầu trái. Đầu phải là vị trí đầu tiên có giá trị lớn hơn hẳn x.', 'Viết một hàm phụ rồi gọi hai lần. Với số nguyên, "lớn hơn x" cũng là "lớn hơn hoặc bằng x + 1".'],
  tests: [
    { name: 'Như mẫu', show: ['[1, 2, 2, 2, 5], 2', '3'], args: ['[1, 2, 2, 2, 5]', '2'], expect: '3' },
    { name: 'Không có', show: ['[1, 2, 5], 3', '0'], args: ['[1, 2, 5]', '3'], expect: '0' },
    { name: 'List rỗng', show: ['[], 1', '0'], args: ['[]', '1'], expect: '0' },
    { name: 'Cả dãy giống nhau', show: ['[7, 7, 7, 7], 7', '4'], args: ['[7, 7, 7, 7]', '7'], expect: '4' },
    { name: '500 dãy ngẫu nhiên', show: ['so với a.count(x)', 'khớp nhau'], check: 'import random\nr = random.Random(5)\nfor _ in range(500):\n    a = sorted(r.choices(range(6), k=r.randrange(0, 12)))\n    x = r.randrange(-1, 7)\n    got = fn(list(a), x)\n    assert got == a.count(x), f"{a}, {x}: ra {got}, đúng là {a.count(x)}"' },
    { name: 'Một triệu số 7', show: ['đếm số 7', 'đọc dưới 200 ô'], check: COUNTER + 'a = Dem(1_000_000, lambda i: 7)\ngot = fn(a, 7)\nassert got == 1_000_000, f"ra {got}"' },
  ],
  trial: 'dem_so_lan([1, 2, 2, 2, 5], 2)',
};

const VRAM = 'goi = 0\ndef thu(gioi_han, toi_da):\n    global goi\n    goi = 0\n    def vua(b):\n        global goi\n        goi += 1\n        assert 1 <= b <= toi_da, f"gọi vua({b}), nằm ngoài 1 đến {toi_da}"\n        assert goi <= 40, "gọi vua() hơn 40 lần, mỗi lần gọi là một lần chạy thử model"\n        return b <= gioi_han\n    return fn(vua, toi_da)\n';
const batch = (name: string, g: number, m: number) => ({ name, show: [`vừa tới ${g}, tối đa ${m}`, String(Math.min(g, m))] as [string, string], check: VRAM + `got = thu(${g}, ${m})\nassert got == ${Math.min(g, m)}, f"ra {got}"` });
export const batchLonNhat: TaskSpec = {
  id: 'batch-lon-nhat', lesson: 'binary-search', title: 'Batch size lớn nhất vừa bộ nhớ GPU', level: 'Khó', mode: 'function', entry: 'batch_lon_nhat', file: 'batch_size.py',
  statement: ['Hàm `vua(b)` chạy thử model với batch size `b`, trả về `True` nếu đủ bộ nhớ GPU. Nếu `b` vừa thì mọi số nhỏ hơn `b` cũng vừa.', 'Trả về batch size lớn nhất trong khoảng 1 đến `toi_da` mà vẫn vừa, hoặc `0` nếu không số nào vừa. Mỗi lần gọi `vua` rất tốn thời gian, nên bài chấm giới hạn số lần gọi.', 'Lần này không có list nào cả. Dãy tăng dần đang nằm ở đâu?'],
  example: { input: 'batch_lon_nhat(lambda b: b <= 100, 512)', output: '100' },
  starter: 'def batch_lon_nhat(vua, toi_da):\n    ...\n',
  hints: ['Viết ra kết quả vua(1), vua(2), vua(3)... Dãy đó trông thế nào? Bạn đang tìm điểm nào trên dãy?', 'Khi vua(mid) là True, mid là một đáp án tạm. Nhớ nó lại rồi thử số lớn hơn.', 'Kiểm tra hai trường hợp ở mép: không số nào vừa, và mọi số đều vừa.'],
  tests: [batch('Như mẫu', 100, 512), batch('Không số nào vừa', 0, 512), batch('Số nào cũng vừa', 9999, 512), batch('Chỉ thử được 1', 1, 1),
    { name: 'Mọi giới hạn 0 đến 70', show: ['tối đa 64', 'đúng hết'], check: VRAM + 'for g in range(71):\n    got = thu(g, 64)\n    assert got == min(g, 64), f"vừa tới {g}: ra {got}, đúng là {min(g, 64)}"\n    assert goi <= 8, f"gọi vua() {goi} lần, chỉ cần khoảng 7"' },
    batch('Khoảng rất rộng', 123456, 1000000)],
  trial: 'batch_lon_nhat(lambda b: b <= 100, 512)',
};
export default [binarySearch, viTriChen, demSoLan, batchLonNhat];
