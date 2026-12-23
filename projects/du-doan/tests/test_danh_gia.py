"""Phần quan trọng nhất của project: không được tự lừa mình."""
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, ClassifierMixin

from du_doan.danh_gia import bang, chon, du_doan_cheo
from du_doan.mo_hinh import tao


class Ro(ClassifierMixin, BaseEstimator):
    """Mô hình học thuộc: nhớ mọi dòng đã thấy. Nếu bị hỏi lại dòng cũ thì trúng 100%."""
    def fit(self, X, y): self.nho = dict(zip(X.index, y)); self.classes_ = np.array([0, 1]); return self
    def predict_proba(self, X): p = np.array([self.nho.get(i, 0.5) for i in X.index], float); return np.c_[1 - p, p]


def nha(n=500, hat=0):
    r = np.random.default_rng(hat)
    X = pd.DataFrame({"dien_tich": r.uniform(20, 120, n), "quan": r.choice(["A", "B", "C"], n), "tang": r.integers(1, 20, n).astype(float)})
    X.loc[r.random(n) < 0.1, "tang"] = np.nan
    return X, pd.Series(X["dien_tich"] * X["quan"].map({"A": 90, "B": 60, "C": 30}) + r.normal(0, 400, n))


def test_khong_ai_duoc_hoi_lai_dong_da_hoc():
    X = pd.DataFrame({"a": range(100)}); y = pd.Series([0, 1] * 50)
    assert (du_doan_cheo({"ro": Ro()}, X, y, "phan-lop")["ro"] == 0.5).all()


def test_mo_hinh_that_hon_moc_va_cay_hon_duong_thang():
    X, y = nha(); p = du_doan_cheo(tao(X, "hoi-quy"), X, y, "hoi-quy"); b = bang(y, p, "hoi-quy").set_index("mô hình")
    assert b.loc["mốc", "giảm"] == 0 and not b.loc["mốc", "hơn mốc"] and b.loc["tuyến tính", "hơn mốc"] and b.loc["gradient boosting", "hơn mốc"]
    assert (b["từ"] <= b["giảm"]).all() and (b["giảm"] <= b["tới"]).all()
    assert chon(b, y, p, "hoi-quy") == "gradient boosting"


def test_nhan_ngau_nhien_thi_phai_nhan_la_khong_doan_duoc():
    r = np.random.default_rng(1); dem = 0
    for i in range(5):
        X = pd.DataFrame(r.normal(size=(200, 4)), columns=list("abcd")); y = pd.Series(r.integers(0, 2, 200))
        p = du_doan_cheo(tao(X, "phan-lop"), X, y, "phan-lop"); dem += chon(bang(y, p, "phan-lop"), y, p, "phan-lop") != "mốc"
    assert dem <= 1


def test_quan_he_thang_thi_chon_mo_hinh_don_gian():
    r = np.random.default_rng(2); X = pd.DataFrame(r.normal(size=(400, 3)), columns=list("abc")); y = pd.Series(3 * X["a"] - X["b"] + r.normal(0, 1, 400))
    p = du_doan_cheo(tao(X, "hoi-quy"), X, y, "hoi-quy"); assert chon(bang(y, p, "hoi-quy"), y, p, "hoi-quy") == "tuyến tính"


def test_lap_lai_duoc():
    X, y = nha(200); f = lambda: bang(y, du_doan_cheo(tao(X, "hoi-quy"), X, y, "hoi-quy"), "hoi-quy")
    pd.testing.assert_frame_equal(f(), f())


def test_gia_tri_la_luc_dung_that():
    """Quận chưa từng thấy, tầng bị trống: không được sập."""
    X, y = nha(200); m = tao(X, "hoi-quy")["gradient boosting"].fit(X, y)
    assert np.isfinite(m.predict(pd.DataFrame({"dien_tich": [50.0], "quan": ["Z"], "tang": [np.nan]}))).all()
