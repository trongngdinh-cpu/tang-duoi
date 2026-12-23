import numpy as np

def dong_goi(tai_lieu, T, het=0):
    dong = np.array([t for d in tai_lieu for t in (*d, het)], int)  #: Nối mọi tài liệu lại, sau mỗi tài liệu chèn một dấu hết.
    X = dong[:len(dong) // T * T].reshape(-1, T)  #: Cắt bỏ phần lẻ ở cuối rồi xếp thành các hàng dài đúng `T`.
    so = np.cumsum(X == het, axis=1) - (X == het)  #: Đếm số dấu hết đã gặp: mỗi token biết mình thuộc tài liệu thứ mấy. Trừ đi chính nó để dấu hết vẫn thuộc tài liệu nó kết thúc.
    nhin = (so[:, :, None] == so[:, None, :]) & np.tril(np.ones((T, T), bool))  #: Được nhìn khi **cùng tài liệu** và không phải tương lai. `tril` là nửa dưới của bảng.
    return X, nhin.sum(axis=-1) - 1, nhin  #: Đếm số token cùng tài liệu đứng trước mình, ra vị trí bắt đầu lại từ 0 ở mỗi tài liệu.
