def nhi_phan(n):
    s = ""  #: Gom các bit thành chữ.
    while n:  #: Số 0 bị coi là sai, nên vòng lặp dừng khi `n` về 0.
        s = str(n % 2) + s  #: `n % 2` là bit thấp nhất. Đặt nó **trước** phần đã có, vì ta lấy bit từ phải sang trái.
        n //= 2  #: Bỏ bit vừa lấy đi. Mỗi lượt số bit giảm một.
    return s or "0"  #: `n = 0` thì vòng lặp không chạy, `s` rỗng, `or` thay bằng `"0"`.
