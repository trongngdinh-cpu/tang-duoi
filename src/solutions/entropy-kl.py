import math

def do(p, q):
    h = -sum(a * math.log2(a) for a in p if a > 0)  #: Số bit trung bình nếu bạn biết đúng phân phối thật.
    c = sum(a * (-math.log2(b) if b > 0 else math.inf) for a, b in zip(p, q) if a > 0)  #: Số bit phải trả khi dùng phân phối `q` để đoán dữ liệu của `p`. Không bao giờ ít hơn entropy.
    return h + 0.0, c, c - h  #: Phần trả thừa chính là KL.
