def fibo():
    a, b = 0, 1
    while True:  #: Vòng lặp vô hạn mà không treo, vì mỗi lần hỏi chỉ chạy tới `yield` kế tiếp.
        yield a
        a, b = b, a + b  #: Vế phải tính xong mới gán, nên `b` mới vẫn dùng đúng `a` cũ.


def lay(n, it):
    it = iter(it)  #: `iter` để hàm nhận được cả list lẫn generator.
    ra = []
    for _ in range(n):
        try:
            ra.append(next(it))
        except StopIteration:  #: Luồng hết sớm thì trả về những gì đã lấy được.
            break
    return ra
