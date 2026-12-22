import { fn, lesson, rnd, type T } from './_make';
const nhu = (name: string, args: string, want: string): T => [name, args, `${want}, thứ tự nào cũng được`, `got, want = fn(${args}), ${want}\nassert sorted(map(sorted, got)) == sorted(map(sorted, want)), f"ra {got}, đúng là {want}"`];
export default lesson('backtracking', [
  fn('tap-con', 'Mọi tập con', undefined, 'tap_con(ds)', ['Trả về list mọi tập con của `ds`, mỗi tập là một list. Các phần tử của `ds` khác nhau. Thứ tự không quan trọng. Không dùng `itertools`.'],
    [nhu('Hai phần tử', '[1, 2]', '[[], [1], [2], [1, 2]]'), nhu('Rỗng', '[]', '[[]]'), ['Đủ số lượng, không trùng', '10 phần tử', '1 024 tập khác nhau', 'r = fn(list(range(10)))\nassert len(r) == 1024 and len({tuple(sorted(t)) for t in r}) == 1024, f"có {len(r)} tập, {len({tuple(sorted(t)) for t in r})} tập khác nhau"'], ['Không sửa dữ liệu vào', '[1, 2]', 'ds còn nguyên', 'a = [1, 2]\nfn(a)\nassert a == [1, 2]']],
    ['Với mỗi phần tử có hai khả năng: có nó, hoặc không có nó.', 'Hàm phụ nhận vị trí đang xét. Hết phần tử thì ghi lại.', 'Ghi một bản sao dang[:], và nhớ pop() trước khi thử khả năng còn lại.'],
    { example: ['tap_con([1, 2])', '[[1, 2], [1], [2], []]'], trial: 'tap_con([1, 2, 3])' }),
  fn('hoan-vi', 'Mọi hoán vị', 'Dễ', 'hoan_vi(ds)', ['Trả về mọi cách sắp thứ tự các phần tử khác nhau của `ds`. Thứ tự các kết quả không quan trọng. Không dùng `itertools`.'],
    [['Ba phần tử', '[1, 2, 3]', '6 hoán vị', 'import itertools\ngot = fn([1, 2, 3])\nassert sorted(got) == [list(p) for p in itertools.permutations([1, 2, 3])], f"ra {got}"'], ['Một phần tử', '[5]', '[[5]]'], ['Rỗng', '[]', '[[]]'], ['6 phần tử', '720 hoán vị', 'đủ và không trùng', 'r = fn(list(range(6)))\nassert len(r) == 720 and len(set(map(tuple, r))) == 720']],
    ['Ở mỗi vị trí, có thể đặt bất kỳ phần tử nào chưa dùng.', 'Cần nhớ phần tử nào đã dùng.', 'Chọn: thêm vào dang và đánh dấu. Bỏ chọn: làm ngược lại cả hai việc.'],
    { example: ['hoan_vi([1, 2])', '[[1, 2], [2, 1]]'], trial: 'hoan_vi([1, 2, 3])' }),
  fn('sinh-ngoac', 'Sinh dấu ngoặc hợp lệ', 'Vừa', 'sinh(n)', ['Trả về list mọi chuỗi hợp lệ gồm `n` cặp ngoặc tròn, xếp theo thứ tự chữ (dấu `(` đứng trước `)`).'],
    [['n = 1', '1', '["()"]'], ['n = 3', '3', '["((()))", "(()())", "(())()", "()(())", "()()()"]'], ['n = 0', '0', '[""]'], ['n = 8', '1 430 chuỗi', 'đủ và đúng thứ tự', 'r = fn(8)\nassert len(r) == 1430 and r == sorted(set(r)), f"có {len(r)} chuỗi"']],
    ['Sinh hết 2^(2n) chuỗi rồi lọc thì phí. Khi nào thì được đặt dấu mở? Dấu đóng?', 'Còn dấu mở thì đặt được. Dấu đóng chỉ đặt được khi đang có dấu mở chưa đóng.', 'Hàm phụ nhận số dấu mở và số dấu đóng đã dùng. Thử dấu mở trước để có đúng thứ tự.']),
  fn('n-hau', 'Đặt n con hậu', 'Khó', 'dem_cach(n)', ['Đếm số cách đặt `n` con hậu trên bàn n × n sao cho không con nào ăn con nào: không cùng hàng, cột, đường chéo.'],
    [['n = 4', '4', '2'], ['n = 1', '1', '1'], ['Không có cách', '3', '0'], ['n = 8', '8', '92'], ['n = 9', '9', '352']],
    ['Mỗi hàng đúng một con hậu. Vậy chỉ cần chọn cột cho từng hàng.', 'Hai ô cùng đường chéo thì có gì giống nhau? Thử tính hàng + cột và hàng − cột.', 'Giữ ba set: các cột, các tổng, các hiệu đã dùng. Kiểm tra mỗi ô chỉ tốn O(1).']),
]);
