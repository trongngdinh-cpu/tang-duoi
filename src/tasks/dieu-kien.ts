import { fn, lesson } from './_make';
export default lesson('dieu-kien', [
  fn('xep-loai', 'Xếp loại điểm', undefined, 'xep_loai(diem)', ['Từ 8 trở lên là `"giỏi"`, từ 6.5 là `"khá"`, từ 5 là `"đạt"`, còn lại `"học lại"`.', 'Điểm nhỏ hơn 0 hoặc lớn hơn 10 thì trả về `None`.'],
    [['Khá', '7', '"khá"'], ['Đúng mốc 8', '8', '"giỏi"'], ['Đúng mốc 6.5', '6.5', '"khá"'], ['Đúng mốc 5', '5', '"đạt"'], ['Sát dưới 5', '4.9', '"học lại"'], ['Điểm 0', '0', '"học lại"'], ['Quá 10', '11', 'None'], ['Số âm', '-1', 'None']],
    ['Loại điểm sai ra ngay từ đầu bằng một if có return.', 'Hỏi mốc cao nhất trước.', 'Đã return ở nhánh trên thì xuống tới dưới nghĩa là điểm chắc chắn nhỏ hơn mốc đó. Không cần hỏi lại.']),
  fn('nam-nhuan', 'Năm nhuận', 'Dễ', 'nhuan(nam)', ['Năm nhuận là năm chia hết cho 4, trừ những năm chia hết cho 100. Nhưng năm chia hết cho 400 thì vẫn nhuận.'],
    [['Chia hết cho 4', '2024', 'True'], ['Năm thường', '2025', 'False'], ['Chia hết cho 100', '1900', 'False'], ['Chia hết cho 400', '2000', 'True']],
    ['Chia hết nghĩa là phần dư bằng 0.', 'Trường hợp nào đặc biệt nhất? Hỏi nó trước.', 'So sánh đã cho ra True hoặc False rồi, có thể return thẳng.']),
  fn('tam-giac', 'Loại tam giác', 'Vừa', 'loai(a, b, c)', ['Trả về `"đều"`, `"cân"`, `"thường"`, hoặc `"không phải"` nếu ba cạnh không tạo thành tam giác.', 'Ba cạnh tạo thành tam giác khi tổng hai cạnh bất kỳ lớn hơn cạnh còn lại.'],
    [['Đều', '3, 3, 3', '"đều"'], ['Cân ở cuối', '5, 3, 3', '"cân"'], ['Cân ở đầu', '3, 3, 5', '"cân"'], ['Thường', '3, 4, 5', '"thường"'], ['Thẳng hàng', '1, 2, 3', '"không phải"'], ['Cạnh bằng 0', '0, 0, 0', '"không phải"'], ['Cân nhưng không khép', '1, 1, 5', '"không phải"']],
    ['Kiểm tra có phải tam giác không trước mọi thứ khác.', 'sorted([a, b, c]) xếp ba cạnh tăng dần. Khi đó chỉ cần so một lần.', 'Tam giác đều cũng thỏa điều kiện cân. Hỏi cái nào trước?']),
  fn('trung-lich', 'Hai cuộc hẹn có đụng nhau không', 'Khó', 'dung_nhau(a, b)', ['Mỗi cuộc hẹn là một cặp `(bắt đầu, kết thúc)`. Trả về `True` nếu có lúc nào cả hai cùng diễn ra.', 'Lấy giờ bắt đầu bằng `a[0]`, giờ kết thúc bằng `a[1]`.', 'Cuộc này kết thúc đúng lúc cuộc kia bắt đầu thì không tính là đụng.'],
    [['Đụng một phần', '(9, 11), (10, 12)', 'True'], ['Nằm trong nhau', '(9, 17), (10, 11)', 'True'], ['Tách rời', '(9, 10), (11, 12)', 'False'], ['Nối đuôi', '(9, 10), (10, 11)', 'False'], ['Đảo thứ tự', '(11, 12), (9, 10)', 'False'], ['Trùng hẳn', '(9, 10), (9, 10)', 'True']],
    ['Liệt kê các kiểu đụng nhau thì có nhiều. Các kiểu không đụng thì chỉ có hai.', 'Không đụng khi cuộc này xong trước khi cuộc kia bắt đầu, hoặc ngược lại.', 'Viết điều kiện không đụng trước, rồi lấy ngược lại.']),
]);
