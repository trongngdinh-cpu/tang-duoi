import pandas as pd

def bao_cao(don, khach):
    b = khach.merge(don, on="ma_khach", how="left")
    r = b.groupby("hang").agg(so_khach=("ma_khach", "nunique"), so_don=("tien", "count"), tong=("tien", "sum"))
    return r.sort_values("tong", ascending=False)
