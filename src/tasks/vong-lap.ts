import { fn, lesson } from './_make';
export default lesson('vong-lap', [
  fn('tong-chan', 'Tổng các số chẵn', undefined, 'tong_chan(ds)', ['Cộng mọi số chẵn trong list. Không dùng hàm `sum`.'],
    [['Trộn lẫn', '[1, 2, 3, 4]', '6'], ['Không có số chẵn', '[1, 3]', '0'], ['List rỗng', '[]', '0'], ['Có số âm và 0', '[-2, 0, 5]', '-2']],
    ['Cần một biến giữ tổng tạm. Lúc đầu nó bằng bao nhiêu?', 'Đi qua từng số. Số nào chẵn thì mới cộng.', 'return đặt ở đâu? Nếu đặt trong vòng lặp thì hàm dừng ngay ở lượt đầu.']),
  fn('tong-chu-so', 'Tổng các chữ số', 'Dễ', 'tong_chu_so(n)', ['Cộng các chữ số của số nguyên không âm `n`. Làm bằng `%` và `//`, không đổi sang chữ.'],
    [['Ba chữ số', '472', '13'], ['Một chữ số', '7', '7'], ['Số 0', '0', '0'], ['Có số 0 ở giữa', '1002', '3']],
    ['n % 10 cho chữ số cuối cùng.', 'n // 10 bỏ chữ số cuối đi.', 'Lặp tới khi không còn chữ số nào, tức là n bằng 0.']),
  fn('fizzbuzz', 'FizzBuzz', 'Vừa', 'fizzbuzz(n)', ['Trả về list từ 1 tới n. Số chia hết cho 3 thay bằng `"Fizz"`, chia hết cho 5 thay bằng `"Buzz"`, chia hết cho cả hai thì `"FizzBuzz"`.', '`ds.append(x)` thêm x vào cuối list.'],
    [['Tới 5', '5', '[1, 2, "Fizz", 4, "Buzz"]'], ['Có 15', '15', '[1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, 14, "FizzBuzz"]'], ['Không có gì', '0', '[]']],
    ['range nào cho các số từ 1 tới n?', 'Số 15 thỏa cả ba điều kiện. Phải hỏi điều kiện nào trước?', 'Chia hết cho cả 3 và 5 cũng là chia hết cho 15.']),
  fn('dung-som', 'Dừng train đúng lúc', 'Khó', 'dung_som(losses, kien_nhan)', ['Khi train, model xem đi xem lại dữ liệu nhiều lượt. Mỗi lượt gọi là một **epoch**. Sau mỗi epoch, người ta đo **loss**: con số cho biết model đang sai nhiều hay ít, càng nhỏ càng tốt. `losses[i]` là loss sau epoch thứ i (đếm từ 0). ', 'Dừng khi loss **không tốt hơn mức thấp nhất từng có** trong `kien_nhan` epoch liên tiếp.', 'Trả về số thứ tự của epoch dừng lại. Nếu không bao giờ phải dừng thì trả về epoch cuối. Kỹ thuật này tên là early stopping.'],
    [['Hết tốt lên', '[5, 4, 3, 3, 3], 2', '4'], ['Tăng rồi lại giảm', '[5, 4, 6, 3, 2], 2', '4'], ['Dừng giữa chừng', '[5, 3, 4, 4, 1], 2', '3'], ['Luôn tốt lên', '[5, 4, 3], 1', '2'], ['Kiên nhẫn 1', '[2, 2, 1], 1', '1'], ['Một epoch', '[7], 3', '0']],
    ['Phải nhớ hai thứ qua từng lượt: loss thấp nhất tới giờ, và đã bao nhiêu epoch chưa tốt lên.', 'Loss tốt hơn mức thấp nhất thì cập nhật mức đó và đếm lại từ 0.', 'Bằng mức thấp nhất không phải là tốt hơn. Dùng enumerate để có số thứ tự.']),
]);
