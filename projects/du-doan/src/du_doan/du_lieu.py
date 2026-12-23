"""Đọc bảng và tìm chuyện lạ trước khi train."""
import numpy as np
import pandas as pd
from sklearn.model_selection import cross_val_predict
from sklearn.metrics import r2_score, roc_auc_score
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor


def doc(file, dich: str) -> tuple[pd.DataFrame, pd.Series]:
    df = pd.read_csv(file)
    if dich not in df:
        raise ValueError(f"không có cột {dich!r}, chỉ có {list(df.columns)}")
    df = df.dropna(subset=[dich]).reset_index(drop=True)
    if len(df) < 50:
        raise ValueError(f"còn {len(df)} dòng có nhãn, quá ít để kết luận gì")
    return df.drop(columns=dich), df[dich]


def loai(y: pd.Series) -> str:
    """'phan-lop' khi có đúng hai giá trị, 'hoi-quy' khi là số."""
    if y.nunique() == 2:
        return "phan-lop"
    if pd.api.types.is_numeric_dtype(y) and y.nunique() > 10:
        return "hoi-quy"
    raise ValueError("chỉ làm hai loại: đúng hai nhãn, hoặc một con số")


def nghi_ro_ri(X: pd.DataFrame, y: pd.Series, nguong: float = 0.98) -> list[str]:
    """Cột nào một mình mà đoán gần như trúng hết thì rất đáng ngờ: có thể nó được ghi SAU khi đã biết kết quả."""
    pl, ra = loai(y) == "phan-lop", []
    nhan = (y == sorted(y.unique())[1]).astype(int) if pl else y
    for c in X:
        x = X[c] if pd.api.types.is_numeric_dtype(X[c]) else pd.Series(pd.factorize(X[c])[0], index=X.index)
        x = x.fillna(x.min() - 1).to_numpy(float).reshape(-1, 1)
        cay = (DecisionTreeClassifier if pl else DecisionTreeRegressor)(max_depth=6, min_samples_leaf=5, random_state=0)
        if pl:
            d = roc_auc_score(nhan, cross_val_predict(cay, x, nhan, cv=5, method="predict_proba")[:, 1])
        else:
            d = r2_score(nhan, cross_val_predict(cay, x, nhan, cv=5))
        if d >= nguong:
            ra.append(c)
    return ra


def cot_ma(X: pd.DataFrame) -> list[str]:
    """Cột kiểu mã số: chữ hoặc số nguyên mà gần như dòng nào cũng khác nhau."""
    return [c for c in X if not pd.api.types.is_float_dtype(X[c]) and X[c].nunique() > 0.95 * len(X)]
