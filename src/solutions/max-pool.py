import numpy as np

def pool(x, k, G=None):
    C, cao, rong = x.shape
    H, W = cao // k, rong // k
    o = x.reshape(C, H, k, W, k).transpose(0, 1, 3, 2, 4).reshape(C, H, W, k * k)  #: Gom mỗi ô vuông `k × k` thành một hàng, rồi lấy lớn nhất trên hàng đó.
    if G is None:
        return o.max(axis=-1)
    g = np.zeros_like(o)
    np.put_along_axis(g, o.argmax(axis=-1)[..., None], G[..., None], axis=-1)  #: Chỉ ô thắng nhận gradient, các ô còn lại bằng 0.
    return g.reshape(C, H, W, k, k).transpose(0, 1, 3, 2, 4).reshape(x.shape)
