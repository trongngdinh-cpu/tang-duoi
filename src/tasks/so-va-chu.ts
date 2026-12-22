import { fn, lesson } from './_make';
export default lesson('so-va-chu', [
  fn('gio-phut-giay', 'Đổi giây ra giờ phút giây', undefined, 'doi(giay)', ['Nhận số giây, trả về string dạng `giờ:phút:giây`.', 'Bài 1 bạn đã đổi giây rồi. Lần này viết thành hàm, và phút với giây luôn có 2 chữ số. Giờ thì không cần thêm số 0.'],
    [['Hơn một giờ', '3725', '"1:02:05"'], ['Không giây nào', '0', '"0:00:00"'], ['Đúng một phút', '60', '"0:01:00"'], ['Sát một giờ', '3599', '"0:59:59"'], ['Hơn một ngày', '90061', '"25:01:01"']],
    ['Một giờ có 3600 giây. Phép nào cho biết có bao nhiêu giờ trọn?', 'Phần còn lại sau khi lấy hết giờ là giay % 3600. Từ đó tính phút và giây.', 'f"{x:02}" in x với ít nhất 2 chữ số.']),
  fn('dem-chu', 'Đếm ký tự, không phân biệt hoa thường', 'Dễ', 'dem(chu, ky_tu)', ['Đếm số lần `ky_tu` xuất hiện trong `chu`. Coi chữ hoa và chữ thường là một.'],
    [['Lẫn hoa thường', '"Banana", "A"', '3'], ['Không có', '"xin", "z"', '0'], ['Chữ rỗng', '"", "a"', '0'], ['Có dấu', '"Đi đâu đó", "đ"', '3']],
    ['Đưa cả hai về cùng một kiểu chữ rồi mới so.', 'String có method lower().', 'String cũng có method count(...).']),
  fn('doi-xung', 'Đọc xuôi ngược như nhau', 'Vừa', 'doi_xung(s)', ['Trả về `True` nếu đọc từ trái sang và từ phải sang giống nhau. Bỏ qua dấu cách và hoa thường.'],
    [['Một từ', '"level"', 'True'], ['Có hoa', '"Radar"', 'True'], ['Có dấu cách', '"nurses run"', 'True'], ['Không đối xứng', '"python"', 'False'], ['Rỗng', '""', 'True']],
    ['Dọn chữ trước: bỏ dấu cách, đưa về chữ thường.', 's.replace(" ", "") trả về string mới không còn dấu cách.', 's[::-1] là string viết ngược. Bước -1 nghĩa là đi lùi.']),
  fn('gan-bang', 'So hai số thực cho đúng', 'Khó', 'gan_bang(a, b)', ['Trả về `True` nếu a và b lệch nhau không quá **một phần tỷ của số lớn hơn** (tính theo trị tuyệt đối).', 'Không dùng `math.isclose`. Bài này tự viết lại nó.'],
    [['Sai số quen thuộc', '0.30000000000000004, 0.3', 'True'], ['Bằng hẳn', '5, 5', 'True'], ['Khác thật', '1.0, 1.001', 'False'], ['Số rất lớn', '1e18, 1000000000000000100', 'True'], ['Số rất nhỏ', '1e-12, 2e-12', 'False'], ['Số âm', '-0.30000000000000004, -0.3', 'True'], ['Cùng bằng 0', '0.0, 0.0', 'True']],
    ['Khoảng cách giữa hai số là abs(a - b).', 'Vì sao không so với một số cố định như 0.000001? Thử với hai số cỡ 1e-12.', 'Ngưỡng phải lớn nhỏ theo số: một phần tỷ của max(abs(a), abs(b)). Để ý trường hợp cả hai bằng 0.']),
]);
