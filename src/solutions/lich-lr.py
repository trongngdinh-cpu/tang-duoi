import math

def lr_tai(t, tong, dinh, am):
    if t >= tong:
        return 0.0
    if t < am:
        return dinh * (t + 1) / am  #: Khởi động: tăng dần từ gần 0, vì lúc đầu trọng số còn ngẫu nhiên và gradient chưa đáng tin.
    return dinh * 0.5 * (1 + math.cos(math.pi * (t - am) / (tong - am)))  #: Rồi hạ theo nửa hình cosine: lúc đầu hạ chậm, giữa hạ nhanh, cuối êm lại để đậu xuống đáy.
