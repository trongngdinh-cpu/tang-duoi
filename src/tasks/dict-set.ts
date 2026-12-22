import { fn, lesson } from './_make';
export default lesson('dict-set', [
  fn('dem-tu', 'Đếm số lần mỗi từ xuất hiện', undefined, 'dem_tu(cau)', ['Trả về dict từ tới số lần xuất hiện. Không phân biệt hoa thường. Các từ cách nhau bằng khoảng trắng.'],
    [['Như mẫu', '"mèo ngủ Mèo ăn"', '{"mèo": 2, "ngủ": 1, "ăn": 1}'], ['Rỗng', '""', '{}'], ['Thừa khoảng trắng', '"  a   a "', '{"a": 2}'], ['Một từ', '"AI"', '{"ai": 1}']],
    ['cau.split() cắt chữ theo khoảng trắng và tự bỏ khoảng trắng thừa.', 'Gặp từ lần đầu thì chưa có trong dict. Lấy ra bằng cách nào để không bị KeyError?', 'dem.get(tu, 0) cho 0 khi chưa có.']),
  fn('phan-chung', 'Môn học chung', 'Dễ', 'chung(a, b)', ['Nhận hai list, trả về list các giá trị có ở cả hai, không trùng, xếp tăng dần.'],
    [['Có chung', '[3, 1, 2], [2, 3, 5]', '[2, 3]'], ['Không chung', '[1], [2]', '[]'], ['Có trùng', '[1, 1, 2], [1, 1]', '[1]'], ['Rỗng', '[], [1]', '[]']],
    ['Đổi cả hai sang set.', 'Dấu nào lấy phần chung của hai set?', 'sorted(...) nhận set và trả về list đã sắp.']),
  fn('two-sum', 'Hai số có tổng bằng x', 'Vừa', 'two_sum(a, x)', ['Trả về tuple hai **vị trí** `(i, j)` với `i < j` và `a[i] + a[j] == x`. Luôn có nhiều nhất một cặp. Không có thì trả về `None`.', 'Có một test 20.000 số, hai vòng lặp lồng nhau sẽ quá chậm.'],
    [['Như mẫu', '[2, 7, 11, 15], 9', '(0, 1)'], ['Hai số giống nhau', '[3, 3], 6', '(0, 1)'], ['Không dùng một số hai lần', '[3, 2, 4], 6', '(1, 2)'], ['Không có', '[1, 2], 9', 'None'], ['Có số âm', '[-1, 5, 6], 5', '(0, 2)'],
      ['20.000 số', '20.000 số chẵn và một cặp lẻ', 'xong dưới 1 giây', 'import time\na = [2 * i for i in range(20000)] + [1]\nt = time.perf_counter()\ngot = fn(a, 39999)\nd = time.perf_counter() - t\nassert got == (19999, 20000), f"ra {got}"\nassert d < 1, f"đúng nhưng mất {d:.1f} giây"']],
    ['Đứng ở số a[j], bạn đang cần tìm đúng một số khác. Số đó bằng bao nhiêu?', 'Làm sao biết ngay số cần tìm đã đi qua chưa, và ở vị trí nào?', 'Giữ một dict từ giá trị tới vị trí của những số đã đi qua. Tra trước, rồi mới thêm số hiện tại vào.']),
  fn('nhom-dao-chu', 'Nhóm các từ đảo chữ', 'Khó', 'nhom(tu)', ['Hai từ là đảo chữ của nhau nếu dùng đúng các chữ cái giống nhau, ví dụ `listen` và `silent`. Trả về list các nhóm.', 'Nhóm nào gặp trước đứng trước. Trong nhóm giữ thứ tự gốc.'],
    [['Như mẫu', '["eat", "tea", "tan", "ate", "nat", "bat"]', '[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]'], ['Rỗng', '[]', '[]'], ['Một từ rỗng', '[""]', '[[""]]'], ['Khác số lần', '["aab", "abb"]', '[["aab"], ["abb"]]']],
    ['Cần một thứ giống hệt nhau cho mọi từ cùng nhóm, để làm key.', 'sorted("tea") cho list các chữ cái đã xếp. Nhưng list không làm key được.', '"".join(...) nối list chữ cái lại thành string. Dict giữ thứ tự thêm vào nên nhóm nào gặp trước sẽ đứng trước.']),
]);
