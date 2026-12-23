from math import log

def kham(train, val, so_lop):
    if any(x != x for x in train + val) or train[-1] > 2 * train[0]:  #: `x != x` chỉ đúng với `nan`. Loss to gấp đôi lúc đầu thì cũng là nổ.
        return "no"
    if train[0] > 2 * log(so_lop):  #: Đoán bừa đều giữa các lớp có loss bằng log(số lớp). Cao hơn hẳn nghĩa là khởi tạo sai.
        return "khoi tao"
    if train[-1] > 0.95 * train[0]:
        return "khong hoc"
    if val[-1] > 1.1 * min(val) and train[-1] < train[-2]:  #: Train còn giảm mà val đã tăng: đang học vẹt.
        return "overfit"
    if val[-1] == min(val):  #: Điểm val tốt nhất nằm ở epoch cuối thì còn train tiếp được.
        return "chua xong"
    return "on"
