import math

def ra_pixel(diem, gioi_han, co, log_y=False):
    x, y = diem
    x0, x1, y0, y1 = gioi_han
    if log_y:
        y, y0, y1 = math.log10(y), math.log10(y0), math.log10(y1)  #: Thang log chỉ là lấy log của cả ba số trước, rồi tính như trục thường.
    ngang = (x - x0) / (x1 - x0)  #: Đi được bao nhiêu phần của trục: 0 là mép trái, 1 là mép phải.
    doc = (y - y0) / (y1 - y0)
    return ngang * co[0], (1 - doc) * co[1]  #: Hàng điểm ảnh đếm từ trên xuống, còn giá trị thì tăng lên trên. Vì vậy phải lấy 1 trừ đi.
