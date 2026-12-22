import { big, fn, lesson, rnd } from './_make';
export default lesson('stack', [
  fn('ngoac-hop-le', 'Dấu ngoặc hợp lệ', undefined, 'hop_le(s)', ['`s` gồm các dấu `()[]{}`. Trả về `True` nếu mọi dấu mở được đóng đúng loại và đúng thứ tự.'],
    [['Hợp lệ', '"([]{})"', 'True'], ['Sai thứ tự', '"([)]"', 'False'], ['Thiếu dấu đóng', '"(["', 'False'], ['Đóng khi chưa mở', '")("', 'False'], ['Rỗng', '""', 'True'], big('100 000 dấu', 'lồng nhau 50 000 lớp', 'got, want = fn("(" * 50000 + ")" * 50000), True')],
    ['Gặp dấu mở thì chưa kết luận được gì, phải cất nó đi. Cất ở đâu?', 'Gặp dấu đóng thì so với dấu mở gần nhất còn đang chờ.', 'Ba cách sai: đóng khi không có gì đang chờ, đóng nhầm loại, và hết chuỗi vẫn còn dấu đang chờ.']),
  fn('bo-chu-canh-nhau', 'Xóa hai chữ giống nhau đứng cạnh', 'Dễ', 'xoa_cap(s)', ['Lặp lại: thấy hai chữ giống nhau đứng cạnh nhau thì xóa cả hai, tới khi không còn cặp nào. Trả về chuỗi còn lại. Phải là O(n).'],
    [['Như mẫu', '"abbaca"', '"ca"'], ['Xóa dây chuyền', '"abccba"', '""'], ['Không có cặp nào', '"abc"', '"abc"'], ['Ba chữ giống nhau', '"aaa"', '"a"'], ['Rỗng', '""', '""'], big('200 000 chữ', 'xóa dây chuyền hết', 'got, want = fn("ab" * 50000 + "ba" * 50000), ""')],
    ['Sau khi xóa một cặp, hai chữ ở hai bên có thể lại thành cặp mới. Cần nhìn lại chữ nào?', 'Chữ gần nhất còn sống. Đó là đỉnh của stack.', 'Chữ mới giống đỉnh thì lấy đỉnh ra, khác thì đặt lên.']),
  fn('tinh-bieu-thuc', 'Máy tính bỏ túi', 'Vừa', 'tinh(ds)', ['Tính biểu thức viết theo kiểu đặt dấu ở sau: `["2", "1", "+", "3", "*"]` nghĩa là `(2 + 1) * 3`. Có các dấu `+ - * /`, phép chia bỏ phần lẻ về phía 0.'],
    [['Như mẫu', '["2", "1", "+", "3", "*"]', '9'], ['Thứ tự khi trừ', '["5", "3", "-"]', '2'], ['Chia ra số âm', '["-7", "2", "/"]', '-3'], ['Một số', '["42"]', '42'], ['Dài hơn', '["4", "13", "5", "/", "+"]', '6']],
    ['Gặp số thì cất đi. Gặp dấu thì lấy hai số gần nhất ra tính.', 'Số lấy ra trước là số đứng sau. Quan trọng với phép trừ và chia.', '-7 // 2 ra -4. Muốn bỏ phần lẻ về phía 0 thì dùng int(a / b).']),
  fn('hinh-chu-nhat-lon-nhat', 'Hình chữ nhật lớn nhất trong biểu đồ', 'Khó', 'lon_nhat(cot)', ['Mỗi cột rộng 1, cao `cot[i]`. Tìm diện tích hình chữ nhật lớn nhất nằm gọn trong biểu đồ. Phải là O(n).'],
    [['Như mẫu', '[2, 1, 5, 6, 2, 3]', '10'], ['Một cột', '[7]', '7'], ['Rỗng', '[]', '0'], ['Bằng nhau', '[3, 3, 3]', '9'], ['Có cột 0', '[4, 0, 5]', '5'], rnd('([r.randrange(7) for _ in range(r.randrange(8))],)', 'max([min(x[0][i:j]) * (j - i) for i in range(len(x[0])) for j in range(i + 1, len(x[0]) + 1)], default=0)'), big('100 000 cột', 'cao dần', 'got, want = fn(list(range(1, 100001))), 50000 * 50001')],
    ['Với mỗi cột làm chiều cao, hình chữ nhật kéo sang hai bên tới khi gặp cột thấp hơn.', 'Cột chờ trong stack cho tới khi gặp cột thấp hơn. Lúc đó biết mép phải của nó.', 'Mép trái là cột còn nằm ngay dưới nó trong stack. Thêm một cột cao 0 ở cuối để ép mọi cột ra hết.']),
]);
