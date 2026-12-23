import { fn, lesson } from './_make';
export default lesson('ham-dau-tien', [
  fn('tong-tien', 'Tổng tiền một đơn hàng', undefined, 'tong_tien(gia, so_luong, ship)', ['Nhận giá một món, số lượng và phí ship. Trả về tổng số tiền phải trả.', 'Phí ship chỉ tính một lần cho cả đơn.'],
    [['Như mẫu', '25, 3, 15', '90'], ['Miễn phí ship', '100, 2, 0', '200'], ['Một món', '40, 1, 20', '60'], ['Không mua gì', '30, 0, 0', '0']],
    ['Số tiền hàng là giá nhân số lượng. Ship cộng vào lúc nào?', 'Đặt tên cho kết quả giữa chừng, ví dụ `tien_hang = ...`, rồi mới cộng ship.', 'Nhớ `return`, không phải `print`. Máy chấm chỉ nhìn thứ hàm đưa ra.']),
  fn('doi-do', 'Đổi độ C sang độ F', 'Dễ', 'doi_do(c)', ['Trả về nhiệt độ theo độ F. Công thức: lấy độ C nhân 9, chia 5, rồi cộng 32.'],
    [['Nước đóng băng', '0', '32.0'], ['Nước sôi', '100', '212.0'], ['Bằng nhau ở -40', '-40', '-40.0'], ['Có số lẻ', '37.5', '99.5']],
    ['Viết công thức ra giấy trước, thay c bằng 100 xem có ra 212 không.', 'Trong Python nhân là `*`, chia thường là `/`.', 'Nhân chia làm trước cộng trừ, nên không cần thêm ngoặc.']),
  fn('chia-deu-keo', 'Chia kẹo đều', 'Vừa', 'chia_keo(keo, ban)', ['Có `keo` cái kẹo chia đều cho `ban` người, không bẻ kẹo. Trả về **hai** giá trị: mỗi người được mấy cái, và còn thừa mấy cái.', 'Viết `return x, y` là đưa ra cả hai cùng lúc.'],
    [['Còn thừa', '17, 5', '(3, 2)'], ['Chia hết', '12, 4', '(3, 0)'], ['Ít kẹo hơn người', '3, 5', '(0, 3)'], ['Một người', '7, 1', '(7, 0)']],
    ['Bài trước có hai phép tính: `//` lấy phần nguyên và `%` lấy phần dư. Phép nào cho câu nào?', 'Đặt hai cái tên cho hai kết quả rồi mới trả về.', 'Thứ tự trong `return` phải đúng như đề: mỗi người được bao nhiêu đứng trước.']),
  fn('gia-cuoi', 'Giá cuối cùng sau giảm giá và thuế', 'Khó', 'gia_cuoi(gia, giam, thue)', ['Giảm `giam` phần trăm trước, rồi cộng thêm `thue` phần trăm **tính trên giá đã giảm**.', 'Trả về số tiền làm tròn thành số nguyên bằng hàm có sẵn `round(x)`.', 'Nên viết thêm một hàm phụ ở trên rồi gọi nó hai lần, nhưng không bắt buộc.'],
    [['Như mẫu', '200000, 10, 8', '194400'], ['Không giảm', '100000, 0, 10', '110000'], ['Không thuế', '50000, 20, 0', '40000'], ['Giảm hết', '99000, 100, 8', '0'], ['Phải làm tròn', '33333, 15, 8', '30600']],
    ['Giảm 10% nghĩa là còn lại bao nhiêu phần trăm?', 'Lấy p phần trăm của x là `x * p / 100`. Tính giá sau giảm trước, đặt tên cho nó.', 'Thuế tính trên cái tên vừa đặt, không phải trên `gia`. Làm tròn ở bước cuối cùng, đừng làm tròn giữa chừng.']),
]);
