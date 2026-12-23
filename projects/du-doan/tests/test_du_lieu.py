import numpy as np
import pandas as pd
import pytest

from du_doan.du_lieu import cot_ma, doc, loai, nghi_ro_ri


def test_doc(tmp_path):
    f = tmp_path / "a.csv"
    pd.DataFrame({"x": range(60), "gia": [None if i < 5 else i * 1.5 for i in range(60)]}).to_csv(f, index=False)
    X, y = doc(f, "gia")
    assert len(X) == len(y) == 55 and "gia" not in X and list(X.index) == list(range(55))
    with pytest.raises(ValueError, match="gía"):
        doc(f, "gía")
    pd.DataFrame({"x": [1, 2], "gia": [1, 2]}).to_csv(f, index=False)
    with pytest.raises(ValueError):
        doc(f, "gia")


def test_loai():
    assert loai(pd.Series(["có", "không"] * 30)) == "phan-lop" and loai(pd.Series(range(50))) == "hoi-quy"
    with pytest.raises(ValueError):
        loai(pd.Series(list("abc") * 20))


def test_phat_hien_cot_ro_ri():
    """'ngay_thu_tien' chỉ có khi khách đã trả nợ. Đưa nó vào thì điểm cao ngất và vô dụng."""
    r = np.random.default_rng(0); y = pd.Series(r.random(400) < 0.4)
    X = pd.DataFrame({"tuoi": r.integers(18, 70, 400), "ngay_thu_tien": np.where(y, r.integers(1, 30, 400), np.nan), "nghe": r.choice(list("abc"), 400)})
    assert nghi_ro_ri(X, y) == ["ngay_thu_tien"]
    y2 = pd.Series(r.normal(size=400)); X2 = pd.DataFrame({"a": r.normal(size=400), "gia_usd": y2 / 25000})
    assert nghi_ro_ri(X2, y2) == ["gia_usd"]


def test_cot_ma():
    r = np.random.default_rng(0)
    assert cot_ma(pd.DataFrame({"ma": range(100), "ten": [f"kh{i}" for i in range(100)], "cao": r.normal(size=100), "tang": r.integers(1, 9, 100)})) == ["ma", "ten"]
