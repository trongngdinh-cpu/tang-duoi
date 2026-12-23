import numpy as np

def tra_cuu(hoi, khoa, gia_tri, k=None):
    if len(khoa) == 0:
        return np.zeros((len(hoi), gia_tri.shape[1]))
    s = hoi @ khoa.T / khoa.shape[1] ** 0.5  #: Q lấy từ câu đang viết, K và V lấy từ câu đang được đọc.
    if k is not None and k < len(khoa):
        s = np.where(s < np.partition(s, -k, axis=1)[:, [-k]], -np.inf, s)  #: Chỉ giữ k chỗ khớp nhất, còn lại đặt âm vô cực để softmax cho ra 0.
    e = np.exp(s - s.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True) @ gia_tri
