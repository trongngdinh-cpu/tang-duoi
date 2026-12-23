def bao_cao(that, du_doan):
    if len(that) != len(du_doan) or not that:  #: Hai dãy lệch độ dài thì `zip` âm thầm bỏ phần thừa, nên phải kiểm trước.
        raise ValueError("hai dãy phải dài bằng nhau và không rỗng")
    n = len(that)
    e = [d - t for t, d in zip(that, du_doan)]  #: Đoán trừ thật: dương nghĩa là đoán cao.
    du, tb = sum(x * x for x in e), sum(that) / n  #: Tổng bình phương sai số, và trung bình thật.
    tong = sum((t - tb) ** 2 for t in that)  #: Tổng bình phương quanh trung bình, tức là mức sai của người chỉ biết đoán trung bình.
    r2 = 1 - du / tong if tong else float(du == 0)  #: Mọi giá trị thật bằng nhau thì `tong` là 0, không chia được. Khi đó đoán đúng hết là 1, còn lại là 0.
    return {"mae": sum(map(abs, e)) / n, "rmse": (du / n) ** 0.5, "r2": r2, "lech": sum(e) / n}  #: `map(abs, e)` lấy giá trị tuyệt đối từng số.
