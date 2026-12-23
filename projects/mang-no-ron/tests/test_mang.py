import numpy as np
import pytest

from mang_no_ron.chu_so import du_lieu, train
from mang_no_ron.lop import Day, Dropout, Linear, ReLU, luu, nap
from mang_no_ron.tensor import Tensor
from mang_no_ron.toi_uu import SGD, Adam


def test_xor():
    r = np.random.default_rng(1); X, y = np.array([[0, 0], [0, 1], [1, 0], [1, 1.0]]), np.array([0, 1, 1, 0])
    m = Day(Linear(2, 16, r), ReLU(), Linear(16, 2, r)); opt = SGD(m.tham_so(), 0.2, 0.9)
    for _ in range(300):
        L = m(Tensor(X)).cross_entropy(y); opt.ve_khong(); L.backward(); opt.buoc()
    assert (m(Tensor(X)).x.argmax(1) == y).all() and L.x < 0.05


def test_adam_buoc_dau_dung_bang_lr():
    t = Tensor(np.array([1.0, -2.0])); t.g = np.array([1e-3, -500.0]); Adam([t], 0.1).buoc()
    np.testing.assert_allclose(t.x, [0.9, -1.9], rtol=1e-4)


def test_dropout():
    d = Dropout(0.4, np.random.default_rng(0)); x = Tensor(np.ones((200, 200))); a = d(x).x
    assert abs((a == 0).mean() - 0.4) < 0.02 and abs(a.mean() - 1) < 0.02
    d.che_do(False); np.testing.assert_array_equal(d(x).x, x.x)


def test_khoi_tao_giu_do_lon():
    r = np.random.default_rng(0); x = Tensor(r.normal(size=(500, 256)))
    for _ in range(8):
        x = Linear(256, 256, r)(x).relu()
    assert 0.3 < x.x.std() < 1.5


def test_chu_so_va_luu_nap(tmp_path):
    r = np.random.default_rng(0); (X, y), (Xv, yv), (Xt, yt) = du_lieu(); tao = lambda: Day(Linear(64, 64, r), ReLU(), Dropout(0.2, r), Linear(64, 10, r))
    m = tao(); nk = train(m, X, y, Xv, yv, vong=25)
    dung = (m(Tensor(Xt)).x.argmax(1) == yt).mean()
    assert dung > 0.95, f"mới đúng {dung:.1%}"
    assert nk[-1][0] < nk[0][0] / 5
    luu(m, tmp_path / "a.npz"); n = tao(); n.che_do(False); nap(n, tmp_path / "a.npz"); np.testing.assert_array_equal(n(Tensor(Xt)).x, m(Tensor(Xt)).x)
    with pytest.raises(ValueError):
        nap(Day(Linear(3, 3, r)), tmp_path / "a.npz")
