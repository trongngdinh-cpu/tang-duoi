"""python -m mang_no_ron.chu_so: nhận diện chữ số viết tay 8x8, 1797 ảnh có sẵn trong scikit-learn."""
import numpy as np
from sklearn.datasets import load_digits

from .lop import Day, Dropout, Linear, ReLU
from .tensor import Tensor
from .toi_uu import Adam


def train(m, X, y, Xv, yv, vong=30, lo=64, lr=3e-3, wd=1e-2, hat=0):
    r, opt, nk, tot = np.random.default_rng(hat), Adam(m.tham_so(), lr, wd=wd), [], (-1, None)
    for v in range(vong):
        m.che_do(True); tong = 0
        for i in np.array_split(r.permutation(len(X)), max(1, len(X) // lo)):
            L = m(Tensor(X[i])).cross_entropy(y[i]); opt.ve_khong(); L.backward(); opt.buoc(); tong += float(L.x) * len(i)
        m.che_do(False); dung = float((m(Tensor(Xv)).x.argmax(1) == yv).mean()); nk.append((tong / len(X), dung))
        if dung > tot[0]:
            tot = dung, [t.x.copy() for t in m.tham_so()]
    for t, x in zip(m.tham_so(), tot[1]):
        t.x[...] = x
    return nk


def du_lieu(hat=0):
    X, y = load_digits(return_X_y=True); i = np.random.default_rng(hat).permutation(len(X)); X, y = X[i] / 16, y[i]
    return (X[:1200], y[:1200]), (X[1200:1500], y[1200:1500]), (X[1500:], y[1500:])


def main():
    r = np.random.default_rng(0); (X, y), (Xv, yv), (Xt, yt) = du_lieu(); m = Day(Linear(64, 64, r), ReLU(), Dropout(0.2, r), Linear(64, 10, r))
    for i, (l, d) in enumerate(train(m, X, y, Xv, yv)):
        if i % 5 == 4: print(f"vòng {i + 1:3}: loss {l:.3f}, validation {d:.1%}")
    print(f"test {(m(Tensor(Xt)).x.argmax(1) == yt).mean():.1%}")


if __name__ == "__main__":
    main()
