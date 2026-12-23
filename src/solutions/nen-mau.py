import numpy as np

def nen(anh, bang_mau):
    a, b = anh.astype(float), bang_mau.astype(float)  #: Đổi sang số thực trước. Kiểu `uint8` mà trừ ra số âm thì bị quay vòng thành số lớn.
    i = ((a[:, :, None] - b) ** 2).sum(-1).argmin(-1)  #: Mỗi điểm ảnh chọn màu gần nhất trong bảng. Chỉ cần lưu số thứ tự của màu thay vì ba con số.
    return i, bang_mau[i]
