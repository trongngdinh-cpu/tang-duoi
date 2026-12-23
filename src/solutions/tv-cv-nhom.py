from sklearn.model_selection import GroupKFold, cross_val_score
def diem(mo_hinh, X, y, nhom, k=5):
    d = cross_val_score(mo_hinh, X, y, groups=nhom, cv=GroupKFold(k))  #: `GroupKFold` giữ mọi dòng của một khách ở cùng một phần. Mô hình học thuộc khách sẽ không còn chỗ ăn gian.
    return round(float(d.mean()), 4), round(float(d.std()), 4)  #: Luôn báo kèm độ lệch: 0,81 ± 0,02 khác hẳn 0,81 ± 0,15.
