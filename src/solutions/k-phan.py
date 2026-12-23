import numpy as np

def cv(tao, X, y, thuoc, k=5, hat=0):
    n = len(y)
    if not 2 <= k <= n:  #: Một phần thì không có gì để train.
        raise ValueError(f"k phải từ 2 tới {n}")
    phan, diem = np.array_split(np.random.default_rng(hat).permutation(n), k), []  #: Xáo vị trí rồi cắt thành `k` phần gần bằng nhau.
    for i, val in enumerate(phan):  #: Lần lượt từng phần làm đề thi.
        train = np.concatenate(phan[:i] + phan[i + 1:])  #: Ghép mọi phần còn lại.
        diem.append(float(thuoc(y[val], tao().fit(X[train], y[train]).predict(X[val]))))  #: `tao()` tạo model **mới** ở mỗi lượt. Dùng lại model cũ thì nó đã nhớ dữ liệu của lượt trước.
    return float(np.mean(diem)), float(np.std(diem)), diem  #: Trung bình, độ lệch chuẩn, và cả danh sách để người dùng nhìn tận mắt.
