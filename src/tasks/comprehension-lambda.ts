import { fn, lesson } from './_make';
export default lesson('comprehension-lambda', [
  fn('loc-diem', 'Lọc người đạt', undefined, 'loc(sv, moc)', ['`sv` là list các tuple `(tên, điểm)`. Trả về list tên viết hoa của những người có điểm từ `moc` trở lên, giữ thứ tự gốc.'],
    [['Như mẫu', '[("An", 7), ("Bình", 4), ("Chi", 9)], 5', '["AN", "CHI"]'], ['Không ai đạt', '[("An", 1)], 5', '[]'], ['Đúng mốc', '[("An", 5)], 5', '["AN"]'], ['Rỗng', '[], 5', '[]']],
    ['Trong for có thể tách tuple luôn: for ten, diem in sv.', 'Phần if đứng ở cuối comprehension.', 'ten.upper() trả về chữ hoa.']),
  fn('chan-binh-phuong', 'Bình phương các số chẵn', 'Dễ', 'binh_phuong(ds)', ['Trả về list bình phương của các số chẵn. Viết trong một dòng.'],
    [['Như mẫu', '[1, 2, 3, 4]', '[4, 16]'], ['Không có số chẵn', '[1, 3]', '[]'], ['Có số 0 và số âm', '[0, -2]', '[0, 4]']],
    ['Lọc theo x, không theo x bình phương.', 'x ** 2 là bình phương.', 'Đặt điều kiện sau phần for.']),
  fn('xep-hang', 'Bảng xếp hạng', 'Vừa', 'xep_hang(diem)', ['`diem` là dict từ tên tới điểm. Trả về list tên: điểm cao đứng trước, bằng điểm thì theo thứ tự chữ cái.'],
    [['Có bằng điểm', '{"Chi": 8, "An": 8, "Bình": 9}', '["Bình", "An", "Chi"]'], ['Rỗng', '{}', '[]'], ['Điểm âm', '{"a": -1, "b": 0}', '["b", "a"]']],
    ['sorted(diem) đi qua các key, tức là tên.', 'key trả về tuple thì Python so phần đầu trước, bằng nhau mới so phần sau.', 'Điểm cần giảm dần còn tên cần tăng dần. Đổi dấu điểm là xong.']),
  fn('chuyen-vi', 'Chuyển vị ma trận', 'Khó', 'chuyen_vi(m)', ['Đổi hàng thành cột. `m` là list các hàng dài bằng nhau.', 'Không dùng NumPy và không dùng `zip`. Mỗi hàng của kết quả phải là một list riêng.'],
    [['2 hàng 3 cột', '[[1, 2, 3], [4, 5, 6]]', '[[1, 4], [2, 5], [3, 6]]'], ['Một hàng', '[[1, 2]]', '[[1], [2]]'], ['Một cột', '[[1], [2]]', '[[1, 2]]'], ['Rỗng', '[]', '[]'],
      ['Các hàng riêng nhau', 'sửa một hàng của kết quả', 'hàng khác không đổi', 'r = fn([[1, 2], [3, 4]])\nr[0][0] = 99\nassert r == [[99, 3], [2, 4]], f"ra {r}"']],
    ['Hàng thứ j của kết quả gồm những phần tử nào của m?', '[hang[j] for hang in m] là cột thứ j.', 'Bọc thêm một comprehension đi qua mọi j. Số cột là len(m[0]), nhưng m có thể rỗng.']),
]);
