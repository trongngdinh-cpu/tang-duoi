import { big, fn, lesson, rnd } from './_make';
export default lesson('big-o', [
  fn('co-chung', 'Hai dãy có số chung không', undefined, 'co_chung(a, b)', ['Trả về `True` nếu có ít nhất một số nằm trong cả hai list. Hai list có thể dài tới 100 000 phần tử.'],
    [['Có một số chung', '[1, 5, 9], [2, 9]', 'True'], ['Không có', '[1, 2], [3, 4]', 'False'], ['Một bên rỗng', '[], [1]', 'False'], rnd('([r.randrange(20) for _ in range(r.randrange(6))], [r.randrange(20) for _ in range(r.randrange(6))])', 'any(p == q for p in x[0] for q in x[1])'), big('Hai dãy 100 000 số', 'không có số chung', 'got, want = fn(list(range(0, 200000, 2)), list(range(1, 200000, 2))), False')],
    ['Với mỗi số của a, bạn đang tìm nó trong b bằng cách nào? Việc đó tốn bao nhiêu?', 'Kiểu dữ liệu nào kiểm tra có mặt mà không phải dò từng ô?', 'Đổi một list thành set tốn O(n), nhưng chỉ làm một lần.']),
  fn('tong-doan-truoc', 'Tổng tích lũy', 'Dễ', 'tich_luy(ds)', ['Trả về list mà phần tử thứ i là tổng của `ds[0]` tới `ds[i]`. Phải là O(n).'],
    [['Như mẫu', '[3, 1, 4]', '[3, 4, 8]'], ['Rỗng', '[]', '[]'], ['Có số âm', '[5, -5, 2]', '[5, 0, 2]'], big('50 000 số', 'toàn số 1', 'got, want = fn([1] * 50000)[-1], 50000')],
    ['Tính sum(ds[:i+1]) cho từng i là cộng lại từ đầu mỗi lần. Phần nào bị tính lại?', 'Tổng tới i khác tổng tới i - 1 đúng một số.', 'Giữ một biến tổng, cộng thêm rồi append.']),
  fn('phan-tu-thieu', 'Số bị thiếu', 'Vừa', 'so_thieu(ds)', ['`ds` chứa n số khác nhau lấy từ 0 tới n, nên thiếu đúng một số. Tìm số đó trong O(n) thời gian và O(1) bộ nhớ thêm.'],
    [['Thiếu ở giữa', '[3, 0, 1]', '2'], ['Thiếu số cuối', '[0, 1]', '2'], ['Thiếu số 0', '[1]', '0'], ['Rỗng', '[]', '0'], big('100 000 số', 'thiếu số 77777', 'got, want = fn([i for i in range(100001) if i != 77777]), 77777')],
    ['Nếu không thiếu số nào thì tổng của dãy là bao nhiêu?', 'Tổng từ 0 tới n có công thức, không cần cộng từng số.', 'Lấy tổng đúng ra phải có trừ đi tổng thật.']),
  fn('cap-tong', 'Đếm cặp có tổng bằng k', 'Khó', 'dem_cap(ds, k)', ['Đếm số cặp vị trí `i < j` mà `ds[i] + ds[j] == k`. Phải là O(n).'],
    [['Như mẫu', '[1, 5, 7, -1, 5], 6', '3'], ['Số trùng nhau', '[2, 2, 2], 4', '3'], ['Không có', '[1, 2], 10', '0'], ['Rỗng', '[], 0', '0'], rnd('([r.randrange(-4, 5) for _ in range(r.randrange(9))], r.randrange(-5, 6))', 'sum(x[0][i] + x[0][j] == x[1] for i in range(len(x[0])) for j in range(i + 1, len(x[0])))'), big('60 000 số 1', 'tổng bằng 2', 'got, want = fn([1] * 60000, 2), 60000 * 59999 // 2')],
    ['Khi đứng ở số x, bạn cần biết điều gì về các số đã đi qua?', 'Không chỉ cần biết "có gặp chưa" mà cần "gặp mấy lần". Kiểu dữ liệu nào giữ được?', 'Đếm k - x trong dict trước, rồi mới thêm x vào dict. Làm ngược thì x tự ghép với chính nó.']),
]);
