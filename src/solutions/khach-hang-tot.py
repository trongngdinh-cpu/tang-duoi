import pandas as pd

def bao_cao(don, khach):
    b = khach.merge(don, on="ma_khach", how="left")  #: Ghép từ phía khách với `how="left"` để khách chưa mua gì vẫn có mặt trong báo cáo.
    r = b.groupby("hang").agg(so_khach=("ma_khach", "nunique"), so_don=("tien", "count"), tong=("tien", "sum"))  #: `count` bỏ qua ô trống nên khách không có đơn được đếm là 0. `nunique` để một khách mua nhiều lần chỉ tính một.
    return r.sort_values("tong", ascending=False)
