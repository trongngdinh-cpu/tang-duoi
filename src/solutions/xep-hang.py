def xep_hang(diem):
    return sorted(diem, key=lambda ten: (-diem[ten], ten))  #: Key là một cặp: Python so số đầu trước, bằng nhau mới so tới tên. Đổi dấu điểm để điểm cao lên trước mà tên vẫn theo bảng chữ cái.
