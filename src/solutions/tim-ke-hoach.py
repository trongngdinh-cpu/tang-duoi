from collections import deque

def tim(dau, dich, hanh_dong, max_trang_thai=10000):
    dau, dich = frozenset(dau), set(dich)
    cach, cho = {dau: []}, deque([dau])
    while cho:
        s = cho.popleft()
        if dich <= s:
            return cach[s]
        for ten in sorted(hanh_dong):
            can, them, xoa = hanh_dong[ten]
            if set(can) <= s:
                moi = (s - frozenset(xoa)) | frozenset(them)
                if moi not in cach:
                    if len(cach) >= max_trang_thai:
                        raise RuntimeError(f"quá {max_trang_thai} trạng thái")
                    cach[moi] = cach[s] + [ten]
                    cho.append(moi)
    return None
