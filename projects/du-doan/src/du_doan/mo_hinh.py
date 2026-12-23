"""Mọi bước học từ dữ liệu đều nằm TRONG pipeline, để cross-validation không rò rỉ."""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def tien_xu_ly(X: pd.DataFrame) -> ColumnTransformer:
    so = [c for c in X if pd.api.types.is_numeric_dtype(X[c])]
    chu = [c for c in X if c not in so]
    return ColumnTransformer([("so", make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler()), so),
                              ("chu", OneHotEncoder(handle_unknown="ignore", min_frequency=5, sparse_output=False), chu)])


def tao(X: pd.DataFrame, loai: str) -> dict:
    pl = loai == "phan-lop"
    return {"mốc": DummyClassifier(strategy="prior") if pl else DummyRegressor(),
            "tuyến tính": make_pipeline(tien_xu_ly(X), LogisticRegression(max_iter=2000) if pl else Ridge()),
            "gradient boosting": make_pipeline(tien_xu_ly(X), (HistGradientBoostingClassifier if pl else HistGradientBoostingRegressor)(max_iter=150, learning_rate=0.06, random_state=0))}
