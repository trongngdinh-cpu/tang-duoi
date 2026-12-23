"""So với np.linalg.svd. Trong code của bạn thì không được dùng nó."""
import ast
from pathlib import Path

import numpy as np
import pytest

import nen_anh.svd
from nen_anh.svd import svd, truc_giao

R = np.random.default_rng(0)


def test_khong_dung_linalg():
    cay = ast.parse(Path(nen_anh.svd.__file__).read_text(encoding="utf8"))
    assert not any(isinstance(n, ast.Attribute) and n.attr == "linalg" for n in ast.walk(cay))


def test_truc_giao():
    Q = truc_giao(R.normal(size=(30, 8)))
    np.testing.assert_allclose(Q.T @ Q, np.eye(8), atol=1e-10)
    A = R.normal(size=(10, 2)); Q = truc_giao(np.column_stack([A, A[:, 0] + A[:, 1]]))
    assert np.allclose(Q[:, 2], 0), "cột phụ thuộc thì thành 0, không phải thành nhiễu"


@pytest.mark.parametrize("co", [(40, 25), (25, 40), (12, 12), (50, 1)])
def test_dung_so_ky_di(co):
    A = R.normal(size=co) @ np.diag(0.9 ** np.arange(co[1]))
    U, S, Vt = svd(A, 6)
    mong = np.linalg.svd(A, compute_uv=False)[:6]
    np.testing.assert_allclose(S, mong, rtol=1e-3)
    n = len(S)
    np.testing.assert_allclose(U.T @ U, np.eye(n), atol=1e-6); np.testing.assert_allclose(Vt @ Vt.T, np.eye(n), atol=1e-6)


def test_xap_xi_tot_nhat():
    """Eckart-Young: sai số của bản hạng k bằng đúng phần đuôi bị bỏ."""
    A = R.normal(size=(30, 20)) @ np.diag(0.7 ** np.arange(20)); s = np.linalg.svd(A, compute_uv=False)
    for k in (1, 3, 8):
        U, S, Vt = svd(A, k)
        assert np.sqrt(((A - U * S @ Vt) ** 2).sum()) == pytest.approx(np.sqrt((s[k:] ** 2).sum()), rel=1e-3)


def test_hang_thap_va_so_ky_di_trung_nhau():
    A = np.outer(np.arange(1, 9), np.arange(1, 6)); U, S, Vt = svd(A, 4)
    np.testing.assert_allclose(U * S @ Vt, A, atol=1e-8); assert (S[1:] < 1e-8 * S[0]).all()
    U, S, Vt = svd(np.eye(6) * 3, 6)
    np.testing.assert_allclose(S, 3); np.testing.assert_allclose(U * S @ Vt, np.eye(6) * 3, atol=1e-8)
