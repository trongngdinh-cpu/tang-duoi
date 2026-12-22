import { fn, lesson } from './_make';
const tot = 'def tot(ds):\n    if not ds: return None\n    m = ds[0]\n    for x in ds:\n        if x > m: m = x\n    return m\n';
const bat = (ten: string, code: string, ly: string): [string, string, string, string] => [ten, ly, 'test của bạn phải trả về False', `${code}\ntry:\n    kq = fn(sai)\nexcept Exception as e:\n    raise AssertionError(f"kiem_tra báo lỗi {type(e).__name__}, phải trả về False")\nassert kq is False, "test của bạn không phát hiện ra hàm này sai"`];
export default lesson('debug-test', [
  fn('viet-test', 'Viết test cho hàm tìm số lớn nhất', undefined, 'kiem_tra(ham)', ['`ham(ds)` phải trả về số lớn nhất của list, và `None` nếu list rỗng. Hàm không được sửa list.', 'Viết `kiem_tra(ham)`: trả về `True` nếu hàm đúng, `False` nếu tìm ra trường hợp sai. Hàm được đưa vào có thể báo lỗi, khi đó cũng là sai.', 'Trang này sẽ thử test của bạn với một hàm đúng và năm hàm sai.'],
    [['Hàm đúng', 'hàm viết đúng', 'test của bạn phải trả về True', tot + 'assert fn(tot) is True, "test của bạn báo sai cho một hàm đúng"'],
      bat('Luôn lấy phần tử đầu', 'def sai(ds): return ds[0] if ds else None', 'ds[0]'),
      bat('Bắt đầu từ số 0', 'def sai(ds):\n    m = 0\n    for x in ds:\n        if x > m: m = x\n    return m if ds else None', 'm = 0 rồi so dần'),
      bat('Hỏng khi rỗng', 'def sai(ds): return max(ds)', 'max(ds)'),
      bat('Bỏ sót phần tử cuối', 'def sai(ds):\n    if not ds: return None\n    m = ds[0]\n    for i in range(len(ds) - 1):\n        if ds[i] > m: m = ds[i]\n    return m', 'range(len(ds) - 1)'),
      bat('Làm xáo trộn list', 'def sai(ds):\n    if not ds: return None\n    ds.sort()\n    return ds[-1]', 'ds.sort() rồi lấy cuối')],
    ['Lập danh sách các cặp (đầu vào, kết quả đúng), rồi lặp qua nó.', 'Mỗi hàm sai chỉ lộ ra với một kiểu dữ liệu. Toàn số âm thì lộ hàm nào? Số lớn nhất nằm cuối thì lộ hàm nào?', 'Chép ds trước khi gọi rồi so lại sau khi gọi để biết hàm có sửa list không. Bọc lời gọi trong try, có lỗi thì return False.'],
    { example: ['kiem_tra(max)', 'False, vì max([]) báo lỗi'], trial: 'kiem_tra(max)' }),
  fn('sua-dem-nguoc', 'Đếm ngược bị thiếu', 'Dễ', 'dem_nguoc(n)', ['Hàm phải trả về `[n, ..., 2, 1, 0]`. Code có sẵn bị sai. Chạy thử, tìm chỗ sai rồi sửa.'],
    [['Từ 3', '3', '[3, 2, 1, 0]'], ['Từ 0', '0', '[0]'], ['Số âm', '-1', '[]']],
    ['Chạy thử với n = 3 và so với kết quả mong đợi. Thiếu gì?', 'range dừng **trước** số thứ hai.', 'Muốn lấy cả số 0 khi đi lùi thì điểm dừng phải là bao nhiêu?'],
    { starter: 'def dem_nguoc(n):\n    ra = []\n    for i in range(n, 0, -1):\n        ra.append(i)\n    return ra\n' }),
  fn('sua-gop', 'Gộp hai list đã sắp', 'Vừa', 'gop(a, b)', ['Hai list đã tăng dần, gộp thành một list tăng dần. Code có sẵn có **hai** bug. Không dùng `sorted`.'],
    [['Xen kẽ', '[1, 4], [2, 3]', '[1, 2, 3, 4]'], ['Một bên rỗng', '[], [1]', '[1]'], ['Bên kia rỗng', '[5], []', '[5]'], ['Có số trùng', '[1, 2, 2], [2]', '[1, 2, 2, 2]'], ['Một bên dài hơn', '[1], [2, 3, 4]', '[1, 2, 3, 4]'],
      ['Không sửa đầu vào', 'a = [1], b = [2]', 'a, b giữ nguyên', 'a, b = [1, 3], [2]\nfn(a, b)\nassert (a, b) == ([1, 3], [2]), f"a, b thành {a}, {b}"']],
    ['Dán code vào trang Bộ nhớ Python với a = [1, 4], b = [2, 3] rồi xem từng bước.', 'Vòng while dừng khi một trong hai list hết. Phần còn lại của list kia đi đâu?', 'Khi lấy phần tử của b thì phải tăng chỉ số nào?'],
    { starter: 'def gop(a, b):\n    ra = []\n    i = j = 0\n    while i < len(a) and j < len(b):\n        if a[i] <= b[j]:\n            ra.append(a[i])\n            i += 1\n        else:\n            ra.append(b[j])\n            i += 1\n    return ra + a[i:]\n' }),
  fn('tim-commit-hong', 'Commit nào làm hỏng', 'Khó', 'tim_hong(n, tot)', ['Có `n` commit đánh số từ 0. `tot(i)` cho biết commit i còn chạy đúng không. Commit 0 chắc chắn tốt, commit n - 1 chắc chắn hỏng. Đã hỏng thì mọi commit sau đều hỏng.', 'Trả về commit hỏng **đầu tiên**. Mỗi lần gọi `tot` là một lần build mất 10 phút, nên gọi càng ít càng tốt. Lệnh `git bisect` làm đúng việc này.'],
    [['8 commit', 'hỏng từ commit 5', '5', 'got = fn(8, lambda i: i < 5)\nassert got == 5, f"ra {got}"'], ['Hỏng ngay commit 1', 'n = 6', '1', 'got = fn(6, lambda i: i < 1)\nassert got == 1, f"ra {got}"'], ['Chỉ commit cuối hỏng', 'n = 7', '6', 'got = fn(7, lambda i: i < 6)\nassert got == 6, f"ra {got}"'], ['Hai commit', 'n = 2', '1', 'got = fn(2, lambda i: i < 1)\nassert got == 1, f"ra {got}"'],
      ['Mọi vị trí', 'n từ 2 tới 40', 'đúng hết', 'for n in range(2, 41):\n    for h in range(1, n):\n        got = fn(n, lambda i: i < h)\n        assert got == h, f"n = {n}, hỏng từ {h}, ra {got}"'],
      ['Một triệu commit', 'đếm số lần gọi', 'không quá 20 lần', 'goi = []\ngot = fn(1000000, lambda i: goi.append(i) or i < 777777)\nassert got == 777777, f"ra {got}"\nassert len(goi) <= 20, f"đã gọi {len(goi)} lần"']],
    ['Giữ hai mốc: một commit chắc chắn tốt và một commit chắc chắn hỏng. Đáp án nằm giữa hai mốc đó.', 'Thử commit ở giữa. Tốt thì dời mốc nào? Hỏng thì dời mốc nào?', 'Dừng khi hai mốc đứng cạnh nhau. Khi đó mốc hỏng chính là đáp án. Đây là binary search, bài đầy đủ ở Phase 3.'],
    { example: ['# commit 0 tới 4 tốt, từ 5 trở đi hỏng\ntim_hong(8, tot)', '5'], trial: 'tim_hong(8, lambda i: i < 5)' }),
]);
