from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
def chuan_bi(X, y, hat=0):
    a, b, c, d = train_test_split(X, y, test_size=0.2, stratify=y, random_state=hat)  #: `stratify=y` bắt mỗi bên có cùng tỉ lệ lớp. Quên nó thì với lớp hiếm, tập test có khi không có mẫu nào của lớp đó.
    s = StandardScaler().fit(a)  #: `fit` là học trung bình và độ lệch. Chỉ được nhìn train.
    return s.transform(a), s.transform(b), c, d  #: Test dùng con số của train. Gọi `fit_transform` cho test là rò rỉ.
