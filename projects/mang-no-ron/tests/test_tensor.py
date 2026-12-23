"""So gradient của bạn với cách đo chậm mà chắc: nhích từng số một."""
import numpy as np
import pytest

from mang_no_ron.tensor import Tensor

R = np.random.default_rng(0)


def kiem(f, *cac_mang, eps=1e-6):
    ts = [Tensor(a.copy()) for a in cac_mang]
    f(*ts).backward()
    for k, a in enumerate(cac_mang):
        for i in np.ndindex(a.shape):
            v = []
            for d in (eps, -eps):
                b = [x.copy() for x in cac_mang]; b[k][i] += d; v.append(float(f(*map(Tensor, b)).x))
            assert ts[k].g[i] == pytest.approx((v[0] - v[1]) / (2 * eps), abs=1e-5), f"đầu vào {k}, ô {i}"


A, B, C = R.normal(size=(3, 4)), R.normal(size=(3, 4)), R.normal(size=(4, 2))


@pytest.mark.parametrize("ten,f,vao", [
    ("cộng nhân", lambda a, b: ((a + b) * a - b / 2).sum(), (A, B)),
    ("nhân ma trận", lambda a, c: (a @ c).tanh().sum(), (A, C)),
    ("lũy thừa, chia", lambda a, b: (a / (b ** 2 + 1)).mean(), (A, B)),
    ("relu", lambda a: (a.relu() * 3).sum(), (A,)),
    ("broadcast cột", lambda a, b: ((a + b) * b).sum(), (A, R.normal(size=4))),
    ("broadcast hàng", lambda a, b: (a * b).tanh().sum(), (A, R.normal(size=(3, 1)))),
    ("broadcast số", lambda a, b: (a * b).sum(), (A, np.array(0.7))),
    ("cộng theo trục", lambda a: (a.sum(0) ** 2).sum() + (a.sum(1) ** 3).sum(), (A,)),
    ("dùng lại nhiều lần", lambda a: (a * a * a + a).sum(), (A,)),
    ("trừ ngược", lambda a: ((1 - a) ** 2).sum(), (A,)),
])
def test_gradient(ten, f, vao):
    kiem(f, *vao)


def test_cross_entropy():
    y = np.array([1, 0, 3]); kiem(lambda a: a.cross_entropy(y), A)
    assert float(Tensor(np.zeros((5, 10))).cross_entropy(np.arange(5)).x) == pytest.approx(np.log(10))
    L = Tensor(np.array([[1000.0, 0], [0, 1000.0]])); z = L.cross_entropy(np.array([0, 0])); z.backward()
    assert np.isfinite(z.x) and np.isfinite(L.g).all(), "số to không được ra nan"


def test_nhanh_re_roi_gop_lai():
    a = Tensor(np.array(2.0)); b = a * 3; c = b * b + b; c.backward()
    assert a.g == 3 * (2 * 6 + 1)


def test_mang_rat_sau():
    a = Tensor(np.array(1.0)); x = a
    for _ in range(5000):
        x = x + 1
    x.backward(); assert a.g == 1
