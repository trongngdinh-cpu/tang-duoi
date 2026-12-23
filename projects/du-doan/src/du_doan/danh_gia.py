"""So các mô hình trên cùng các fold, rồi hỏi: hơn mốc là thật hay may?"""
import numpy as np
import pandas as pd
from sklearn.model_selection import KFold, StratifiedKFold


def _loi(y, p, pl):
    """Sai số từng dòng: log loss cho phân lớp, sai số tuyệt đối cho hồi quy. Nhỏ là tốt."""
    if pl:
        p = np.clip(p, 1e-6, 1 - 1e-6)
        return -np.where(y == 1, np.log(p), np.log(1 - p))
    return np.abs(y - p)


def du_doan_cheo(mh: dict, X: pd.DataFrame, y: pd.Series, loai: str, k: int = 5, hat: int = 0) -> dict[str, np.ndarray]:
    """Mỗi dòng được đoán bởi mô hình chưa từng thấy nó. Mọi mô hình dùng chung cách chia."""
    pl = loai == "phan-lop"
    chia = list((StratifiedKFold if pl else KFold)(k, shuffle=True, random_state=hat).split(X, y))
    ra = {}
    for ten, m in mh.items():
        p = np.empty(len(X))
        for tr, te in chia:
            m.fit(X.iloc[tr], y.iloc[tr])
            p[te] = m.predict_proba(X.iloc[te])[:, 1] if pl else m.predict(X.iloc[te])
        ra[ten] = p
    return ra


def bang(y, du_doan: dict, loai: str, moc: str = "mốc", lan: int = 2000, hat: int = 0) -> pd.DataFrame:
    """Mỗi mô hình: sai số, giảm được bao nhiêu so với mốc, khoảng tin cậy 95% của mức giảm đó (paired bootstrap)."""
    y, pl, r = np.asarray(y), loai == "phan-lop", np.random.default_rng(hat)
    goc = _loi(y, du_doan[moc], pl)
    chon = r.integers(0, len(y), (lan, len(y)))
    dong = []
    for ten, p in du_doan.items():
        l = _loi(y, p, pl); d = goc - l
        a, b = np.percentile(d[chon].mean(1), [2.5, 97.5])
        dong.append({"mô hình": ten, "sai số": l.mean(), "giảm": d.mean(), "từ": a, "tới": b, "hơn mốc": bool(a > 0)})
    return pd.DataFrame(dong)


def chon(b: pd.DataFrame, y, du_doan: dict, loai: str) -> str:
    """Mô hình đơn giản nhất mà không ai hơn nó một cách chắc chắn. Thứ tự trong bảng là từ đơn giản tới phức tạp."""
    ds = list(du_doan)
    tot = ds[0]
    for ten in ds[1:]:
        c = bang(y, {tot: du_doan[tot], ten: du_doan[ten]}, loai, moc=tot)
        if c.iloc[1]["hơn mốc"]:
            tot = ten
    return tot
