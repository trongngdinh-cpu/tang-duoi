def cat(token, N, O):
    if not 0 <= O < N:  #: Chồng mà bằng cỡ thì cửa sổ không nhích đi được.
        raise ValueError("cần 0 <= chồng < cỡ")
    if not token:
        return []
    ra, i = [], 0
    while True:
        ra.append((i, token[i:i + N]))
        if i + N >= len(token):  #: Đã chạm cuối thì dừng, nếu không sẽ có thêm một đoạn chỉ gồm phần chồng.
            return ra
        i += N - O
