import { fn, lesson } from './_make';
const np = 'import numpy as np\n';
const cay = `import numpy as np

class Cay:
    """Cây đơn giản. cot: mỗi lần chia chỉ xem chừng đó cột ngẫu nhiên. r: np.random.Generator"""
    def __init__(self, sau, cot, r):
        self.sau, self.cot, self.r = sau, cot, r

    def fit(self, X, y):
        self.goc = self._dung(X, y, 0)
        return self

    def _dung(self, X, y, sau):
        la, tot = int(np.bincount(y).argmax()), (np.inf, None, None)
        if sau == self.sau or (y == y[0]).all():
            return la
        for j in self.r.choice(X.shape[1], self.cot, replace=False):
            tt = np.argsort(X[:, j]); v, L = X[tt, j], np.eye(y.max() + 1)[y[tt]].cumsum(axis=0)
            n = np.arange(1, len(y)); g = len(y) - (L[:-1] ** 2).sum(1) / n - ((L[-1] - L[:-1]) ** 2).sum(1) / (len(y) - n)
            g[v[1:] == v[:-1]] = np.inf
            k = int(g.argmin())
            if g[k] < tot[0]:
                tot = (g[k], j, (v[k] + v[k + 1]) / 2)
        if tot[1] is None:
            return la
        _, j, t = tot
        L = X[:, j] <= t
        return j, t, self._dung(X[L], y[L], sau + 1), self._dung(X[~L], y[~L], sau + 1)

    def predict(self, X):
        ra = np.empty(len(X), dtype=int)
        def di(n, i):
            if isinstance(n, tuple):
                L = X[i, n[0]] <= n[1]; di(n[2], i[L]); di(n[3], i[~L])
            else:
                ra[i] = n
        di(self.goc, np.arange(len(X)))
        return ra


class Rung:
    def __init__(self, so_cay=50, sau=8, cot=None, hat=0):
        self.so_cay, self.sau, self.cot, self.hat = so_cay, sau, cot, hat

    def fit(self, X, y):
        ...
        return self

    def predict(self, X):
        ...
`;
export default lesson('random-forest', [
  fn('rung', 'Random forest', undefined, 'Rung(so_cay=50, sau=8, cot=None, hat=0)', ['Class `Cay` đã có sẵn. Viết `fit` và `predict` của `Rung`. Mỗi cây train trên `n` dòng bốc **có hoàn lại**; `cot` mặc định là `max(1, int(√d))`. Dùng một `np.random.default_rng(hat)` cho mọi việc. `predict` lấy lớp nhiều phiếu nhất, hòa thì lớp nhỏ hơn.', 'Tính thêm `self.oob`: tỉ lệ đúng khi mỗi dòng chỉ được các cây **chưa thấy nó** bỏ phiếu; dòng nào cây nào cũng đã thấy thì bỏ qua. `y` là mảng số nguyên không âm.'],
    [['Chia được hai cụm', '2 lớp', 'đúng hết', np + 'r = np.random.default_rng(0)\nX = np.r_[r.normal(0, 1, (40, 2)), r.normal(8, 1, (40, 2))]; y = np.repeat([0, 1], 40)\nm = fn(15).fit(X, y)\nassert np.asarray(m.predict(np.array([[0.0, 0], [8, 8]]))).tolist() == [0, 1]'], ['Thắng một cây', 'dữ liệu nhiễu, 12 cột', 'cao hơn ít nhất 3%', np + 'r = np.random.default_rng(1)\nX = r.normal(size=(900, 12)); y = ((X[:, 0] + X[:, 1] + X[:, 2] * X[:, 3] + r.normal(size=900)) > 0).astype(int)\nm = fn(60).fit(X[:300], y[:300]); mot = Cay(30, 12, np.random.default_rng(0)).fit(X[:300], y[:300])\na, b = (m.predict(X[300:]) == y[300:]).mean(), (mot.predict(X[300:]) == y[300:]).mean()\nassert a > b + 0.03, f"rừng {a:.1%}, một cây {b:.1%}"\nassert abs(m.oob - a) < 0.07, f"OOB {m.oob:.1%} lệch xa điểm thật {a:.1%}"'.replace('mot = Cay(', 'mot = ns["Cay"](')], ['OOB không được gian', 'nhãn ngẫu nhiên', 'quanh 50%', np + 'r = np.random.default_rng(2)\nX, y = r.normal(size=(300, 5)), r.integers(0, 2, 300)\nm = fn(40, 20).fit(X, y)\nassert 0.35 < m.oob < 0.65, f"OOB {m.oob:.1%} trên nhãn ngẫu nhiên. Có cây đang được chấm bằng dòng nó đã thấy"\nassert (m.predict(X) == y).mean() > 0.95'], ['Ba lớp', 'hoa iris', 'OOB trên 90%', np + 'from sklearn.datasets import load_iris\nX, y = load_iris(return_X_y=True)\nassert fn(40).fit(X, y).oob > 0.9'], ['Lặp lại được', 'cùng hạt giống', 'giống hệt', np + 'r = np.random.default_rng(3)\nX, y = r.normal(size=(60, 4)), r.integers(0, 2, 60)\nassert (fn(5, hat=7).fit(X, y).predict(X) == fn(5, hat=7).fit(X, y).predict(X)).all()']],
    ['i = r.integers(0, n, n) là các dòng cây này thấy. Các dòng chưa thấy: np.setdiff1d(np.arange(n), i).', 'Bảng phiếu (n, số lớp): phieu[dong, du_doan] += 1. np.add.at an toàn khi có dòng trùng.', 'oob: chỉ xét các dòng có tổng phiếu lớn hơn 0.'],
    { starter: cay, trial: 'Rung.__name__', example: ['Rung(60).fit(X, y).oob', '0.81'] }),
  fn('ngoai-tui', '37% bị bỏ lại', 'Dễ', 'bo_lai(n)', ['Bốc `n` lần có hoàn lại từ `n` dòng. Trả về xác suất một dòng cho trước **không** được bốc lần nào. Khi n lớn, con số này tiến tới 1/e.'],
    [['Hai dòng', '2', '0.25'], ['Một dòng', '1', '0.0'], ['Mười dòng', '10', '0.3486784401'], ['Rất lớn', '1000000', '0.36787925722488617']],
    ['Mỗi lần bốc, xác suất trượt dòng đó là 1 - 1/n.', 'Các lần bốc độc lập nên nhân lại.', '(1 - 1 / n) ** n.']),
  fn('dam-dong', 'Đám đông đúng bao nhiêu', 'Vừa', 'da_so(n, p)', ['`n` người (số lẻ) độc lập, mỗi người đúng với xác suất `p`. Trả về xác suất **đa số** đúng. Đây là định lý Condorcet, năm 1785.'],
    [['Một người', '1, 0.7', '0.7'], ['Ba người', '3, 0.6', '0.648'], ['Đông người', '101, 0.6', 'trên 97%', 'got = fn(101, 0.6)\nassert 0.97 < got < 0.99, f"ra {got}"'], ['Kém hơn đoán bừa', '101, 0.4', 'dưới 3%', 'got = fn(101, 0.4)\nassert got < 0.03, f"ra {got}"'], ['Đúng một nửa', '51, 0.5', '0.5']],
    ['Đa số đúng nghĩa là có ít nhất (n + 1) / 2 người đúng.', 'Bài Bà uống trà ở Phase 4 đã tính tổng kiểu này.', 'sum(comb(n, k) * p**k * (1-p)**(n-k) for k in range(n // 2 + 1, n + 1)).']),
  fn('xao-cot', 'Permutation importance', 'Khó', 'quan_trong(predict, X, y, lan=10, hat=0)', ['`predict` là hàm nhận mảng, trả về nhãn. Với mỗi cột: xáo riêng cột đó `lan` lần (các cột khác giữ nguyên), đo tỉ lệ đúng, lấy điểm gốc trừ trung bình các điểm đó. Trả về mảng `d` số. Không được sửa `X`. Dùng `np.random.default_rng(hat)`.'],
    [['Cột vô dụng thì bằng 0', 'mô hình chỉ nhìn cột 1', '[0, lớn, 0]', np + 'X = np.random.default_rng(0).normal(size=(400, 3)); y = (X[:, 1] > 0).astype(int)\ngot = np.asarray(fn(lambda A: (A[:, 1] > 0).astype(int), X, y))\nassert got[0] == 0 and got[2] == 0 and 0.4 < got[1] < 0.6, f"ra {got}"'], ['X không đổi', 'so trước và sau', 'như cũ', np + 'X = np.random.default_rng(1).normal(size=(50, 2)); cu = X.copy()\nfn(lambda A: (A[:, 0] > 0).astype(int), X, np.zeros(50, dtype=int))\nassert (X == cu).all()'], ['Xáo chứ không thay số', 'phân phối cột giữ nguyên', 'cùng các giá trị', np + 'X = np.arange(20.0).reshape(10, 2); thay = []\ndef p(A): thay.append((sorted(A[:, 0]), sorted(A[:, 1]))); return np.zeros(10, dtype=int)\nfn(p, X, np.zeros(10, dtype=int), 3)\nassert all(a == sorted(X[:, 0]) and b == sorted(X[:, 1]) for a, b in thay)']],
    ['Mỗi lần: A = X.copy(), rồi A[:, j] = r.permutation(A[:, j]).', 'Điểm gốc chỉ cần tính một lần.', 'Đo trên tập val, không phải train: cột bị học thuộc sẽ trông rất quan trọng trên train.'],
    { starter: 'import numpy as np\n\ndef quan_trong(predict, X, y, lan=10, hat=0):\n    ...\n', trial: 'quan_trong.__name__', example: ['mô hình chỉ nhìn cột 1', '[0.0, 0.5, 0.0]'] }),
]);
