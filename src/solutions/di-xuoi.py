import numpy as np

HAM = {"relu": lambda z: np.maximum(z, 0), "tanh": np.tanh, "sigmoid": lambda z: 1 / (1 + np.exp(-np.clip(z, -500, 500)))}  #: Bảng tra tên sang hàm. `clip` trong sigmoid để `exp` không tràn.

def xuoi(x, lop, kich_hoat="relu"):
    if kich_hoat not in HAM:  #: Sai tên thì báo ngay, đừng để lỗi nổ ở giữa.
        raise ValueError(f"không có hàm {kich_hoat}")
    ra = [x]  #: Lưu đầu vào và đầu ra của mọi lớp.
    for i, (W, b) in enumerate(lop):
        if ra[-1].shape[1] != W.shape[0]:  #: Số cột đầu vào phải bằng số hàng của `W`. Báo rõ sai ở lớp nào.
            raise ValueError(f"lớp {i}: đầu vào {ra[-1].shape} không khớp W {W.shape}")
        z = ra[-1] @ W + b  #: Phần tuyến tính.
        ra.append(HAM[kich_hoat](z) if i < len(lop) - 1 else z)  #: Lớp cuối **không** dùng hàm kích hoạt: nó trả ra điểm thô, việc đổi thành xác suất để cho loss lo.
    return ra
