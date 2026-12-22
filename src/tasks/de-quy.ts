import { fn, lesson } from './_make';
export default lesson('de-quy', [
  fn('giai-thua', 'Giai thừa', undefined, 'giai_thua(n)', ['`n! = n × (n - 1) × ... × 1`, và `0! = 1`. Viết bằng đệ quy, không dùng vòng lặp.'],
    [['5!', '5', '120'], ['1!', '1', '1'], ['0!', '0', '1'], ['Số lớn', '20', '2432902008176640000'],
      ['Đúng là đệ quy', 'đếm số lần hàm gọi chính nó', 'có gọi lại', 'import dis\nassert any(i.argval == "giai_thua" for i in dis.get_instructions(fn)), "không thấy hàm gọi lại giai_thua"']],
    ['Với n nào thì biết ngay đáp án, không cần tính?', 'Nếu đã có giai_thua(n - 1) thì làm gì để ra giai_thua(n)?', 'Đừng quên return ở cả hai nhánh.']),
  fn('luy-thua', 'Lũy thừa nhanh', 'Dễ', 'luy_thua(a, n)', ['Tính a mũ n với n là số nguyên không âm. Không dùng `**` hay `pow`.', 'Có test n = 10.000. Mỗi lần gọi chỉ giảm n đi 1 thì sẽ quá giới hạn đệ quy.'],
    [['2 mũ 10', '2, 10', '1024'], ['Mũ 0', '7, 0', '1'], ['Mũ lẻ', '3, 5', '243'], ['Số âm', '-2, 3', '-8'],
      ['Mũ 10.000', '2, 10000', 'có 3011 chữ số', 'got = fn(2, 10000)\nassert got == 1 << 10000, "sai giá trị"']],
    ['a mũ 10 bằng (a mũ 5) nhân (a mũ 5). Tính một lần rồi dùng hai lần.', 'n lẻ thì nhân thêm một a nữa.', 'nua = luy_thua(a, n // 2). Đừng gọi hàm hai lần, hãy giữ kết quả vào một tên.']),
  fn('tong-long', 'Tổng của list lồng nhiều tầng', 'Vừa', 'tong(ds)', ['`ds` chứa số hoặc list, list bên trong lại chứa số hoặc list. Cộng tất cả các số.', '`isinstance(x, list)` cho biết x có phải list không.'],
    [['Hai tầng', '[1, [2, 3], 4]', '10'], ['Ba tầng', '[[1, [2]], [[3]]]', '6'], ['Phẳng', '[1, 2]', '3'], ['Có list rỗng', '[[], 5, [[]]]', '5'], ['Rỗng', '[]', '0']],
    ['Gặp số thì cộng. Gặp list thì cần gì?', 'Tổng của list con chính là bài toán ban đầu với list nhỏ hơn.', 'Trường hợp dừng nằm sẵn ở đây: list rỗng thì vòng lặp không chạy và trả về 0.']),
  fn('cau-thang', 'Leo cầu thang', 'Khó', 'so_cach(n)', ['Cầu thang có `n` bậc. Mỗi lần bước 1 hoặc 2 bậc. Có bao nhiêu cách leo lên tới đỉnh?', 'Có test n = 90. Đệ quy thẳng sẽ chạy hàng thế kỷ.'],
    [['3 bậc', '3', '3'], ['1 bậc', '1', '1'], ['2 bậc', '2', '2'], ['Không có bậc nào', '0', '1'], ['10 bậc', '10', '89'], ['90 bậc', '90', '4660046610375530309']],
    ['Bước cuối cùng của bạn là 1 bậc hoặc 2 bậc. Trước đó bạn đứng ở đâu?', 'so_cach(n) = so_cach(n - 1) + so_cach(n - 2). Trường hợp dừng là gì?', 'Cùng một n bị tính lại rất nhiều lần. Cất kết quả vào dict, có rồi thì lấy ra. Hoặc đi từ 0 lên bằng vòng lặp.']),
]);
