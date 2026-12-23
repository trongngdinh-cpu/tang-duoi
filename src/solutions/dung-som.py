def dung_som(losses, kien_nhan):
    tot_nhat, cho = losses[0], 0  #: Coi epoch đầu tiên là tốt nhất tính tới lúc này. `cho` đếm số epoch liền nhau không khá hơn.
    for i, loss in enumerate(losses[1:], start=1):  #: `start=1` để `i` vẫn là số thứ tự gốc, dù đã cắt bỏ phần tử đầu.
        if loss < tot_nhat:
            tot_nhat, cho = loss, 0  #: Có tiến bộ thì đếm lại từ 0.
        else:
            cho += 1
            if cho == kien_nhan:  #: Hết kiên nhẫn: trả về ngay epoch đang đứng.
                return i
    return len(losses) - 1  #: Đi hết mà chưa phải dừng.
