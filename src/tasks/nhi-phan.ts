import { fn, lesson, rnd } from './_make';
export default lesson('nhi-phan', [
  fn('doi-nhi-phan', 'Đổi sang nhị phân', undefined, 'nhi_phan(n)', ['Trả về string nhị phân của số nguyên không âm `n`. Không dùng `bin`, `format` hay f-string dạng `{n:b}`.'],
    [['Như mẫu', '13', '"1101"'], ['Số 0', '0', '"0"'], ['Số 1', '1', '"1"'], ['Lũy thừa của 2', '16', '"10000"'], rnd('(r.randrange(100000),)', 'format(x[0], "b")')],
    ['n % 2 cho biết điều gì về bit cuối cùng?', 'n // 2 bỏ bit cuối đi. Lặp tới khi n về 0.', 'Bit tìm được trước nằm bên phải, nên phải ghép vào phía trước. Đừng quên n = 0.']),
  fn('tu-nhi-phan', 'Từ nhị phân về thập phân', 'Dễ', 've_thap_phan(s)', ['Nhận string gồm `0` và `1`, trả về số nguyên. Không dùng `int(s, 2)`.'],
    [['Như mẫu', '"1101"', '13'], ['Số 0 ở đầu', '"0010"', '2'], ['Một bit', '"0"', '0'], rnd('("".join(r.choice("01") for _ in range(r.randrange(1, 20))),)', 'int(x[0], 2)')],
    ['Đọc từ trái sang. Thêm một chữ số vào bên phải thì số cũ thay đổi thế nào?', 'Trong hệ thập phân, thêm chữ số d vào sau n thì được 10n + d.', 'Trong hệ nhị phân là 2n + d.']),
  fn('dem-bit-khac', 'Khoảng cách Hamming', 'Vừa', 'khac_bit(a, b)', ['Đếm số vị trí bit khác nhau giữa hai số nguyên không âm. Không đổi sang string.', 'Python có `^`: bit nào khác nhau thì ra 1, giống nhau thì ra 0.'],
    [['Như mẫu', '1, 4', '2'], ['Giống nhau', '7, 7', '0'], ['Với số 0', '0, 255', '8'], rnd('(r.randrange(5000), r.randrange(5000))', 'bin(x[0] ^ x[1]).count("1")')],
    ['a ^ b là số có bit 1 ở đúng những chỗ khác nhau.', 'Vậy chỉ cần đếm số bit 1 của một số.', 'x % 2 lấy bit cuối, x // 2 bỏ nó đi.']),
  fn('nen-int8', 'Nén trọng số về int8', 'Khó', 'nen(ws)', ['Nhận list số thực. Lấy `buoc = max(|w|) / 127`, đổi mỗi số thành `round(w / buoc)`. Trả về `(buoc, list số nguyên, sai số lớn nhất)`, trong đó sai số là `|w - q * buoc|`.', 'List rỗng hoặc toàn số 0 thì `buoc` là `1.0` và sai số là `0.0`.'],
    [['Như mẫu', '[1.27, -0.64, 0.0]', '(0.01, [127, -64, 0], 0.0)'], ['Toàn số 0', '[0.0, 0.0]', '(1.0, [0, 0], 0.0)'], ['Rỗng', '[]', '(1.0, [], 0.0)'], ['Có sai số', '[12.7, 0.04]', '(0.1, [127, 0], 0.04)'], ['Sai số luôn nhỏ hơn nửa bước', '200 list ngẫu nhiên', 'sai số ≤ buoc / 2', 'import random\nr = random.Random(1)\nfor _ in range(200):\n    ws = [r.uniform(-3, 3) for _ in range(r.randrange(1, 9))]\n    b, q, s = fn(ws)\n    assert all(-127 <= v <= 127 and isinstance(v, int) for v in q), f"{q} có số ngoài -127 tới 127"\n    assert s <= b / 2 + 1e-9 and abs(s - max(abs(w - v * b) for w, v in zip(ws, q))) < 1e-9, f"sai số {s}, bước {b}"']],
    ['Tìm số có trị tuyệt đối lớn nhất trước. max có tham số default cho list rỗng.', 'Nếu số lớn nhất là 0 thì không chia được, trả về luôn.', 'Mở nén lại bằng q * buoc rồi so với số gốc.']),
]);
