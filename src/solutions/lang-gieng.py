import numpy as np

def gan_nhat(X, q, k):
    X = np.asarray(X, dtype=float)
    d = ((X - np.asarray(q)) ** 2).sum(axis=1)  #: Không cần lấy căn: căn bậc hai không làm đổi thứ tự gần xa.
    return np.argsort(d, kind="stable")[:k].tolist()  #: `kind="stable"` để hai điểm cách đều nhau thì điểm đứng trước được chọn, chạy lại vẫn ra vậy.
