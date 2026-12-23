def two_sum(a, x):
    da_qua = {}  #: Sổ ghi "đã gặp số nào, ở chỗ nào".
    for j, so in enumerate(a):
        can = x - so  #: Thay vì thử từng cặp, hỏi ngược lại: đang cầm `so` thì cần số nào nữa?
        if can in da_qua:
            return da_qua[can], j
        da_qua[so] = j  #: Ghi vào sổ **sau** khi đã tra, để một số không tự ghép với chính nó.
    return None
