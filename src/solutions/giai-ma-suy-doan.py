import numpy as np

def kiem(nhap, q, p, r):
    ra = []
    for i, t in enumerate(nhap):
        if r.random() >= p[i][t] / q[i][t]:  #: Model lớn thấy từ này khả dĩ ít nhất bằng model nhỏ thì nhận luôn, ít hơn thì nhận theo tỉ lệ.
            du = np.maximum(p[i] - q[i], 0)
            return ra + [r.choice(len(du), p=du / du.sum())]  #: Từ chối thì bốc lại từ phần chênh. Nhờ bước này mà kết quả **đúng hệt** phân phối của model lớn, chỉ nhanh hơn.
        ra.append(t)
    return ra + [r.choice(len(p[-1]), p=p[-1])]  #: Nhận hết thì được thêm một từ miễn phí.
