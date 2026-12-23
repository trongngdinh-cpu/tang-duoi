from collections import deque

def tim(dau, dich, hanh_dong, max_trang_thai=10000):
    dau, dich = frozenset(dau), set(dich)  #: `frozenset` để trạng thái làm được khóa của dict.
    cach, cho = {dau: []}, deque([dau])
    while cho:
        s = cho.popleft()
        if dich <= s:  #: Mọi thứ cần có đều đã có.
            return cach[s]
        for ten in sorted(hanh_dong):
            can, them, xoa = hanh_dong[ten]
            if set(can) <= s:  #: Chỉ làm được hành động khi đủ điều kiện.
                moi = (s - frozenset(xoa)) | frozenset(them)  #: Sau khi làm thì mất vài thứ, được vài thứ. BFS bảo đảm kế hoạch tìm được là ngắn nhất.
                if moi not in cach:
                    if len(cach) >= max_trang_thai:
                        raise RuntimeError(f"quá {max_trang_thai} trạng thái")
                    cach[moi] = cach[s] + [ten]
                    cho.append(moi)
    return None
