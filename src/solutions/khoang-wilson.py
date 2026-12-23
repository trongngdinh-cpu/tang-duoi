import math
import statistics

def _wilson(k, n, z):
    p, m = k / n, 1 + z * z / n
    tam = (p + z * z / (2 * n)) / m  #: Tâm của khoảng, bị kéo một chút về phía 50%. Nhờ vậy 20/20 không ra khoảng [100%, 100%].
    bk = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / m  #: Nửa bề rộng.
    return max(0.0, tam - bk), min(1.0, tam + bk)


def wilson(k, n, z=1.96):
    if n == 0:  #: Chưa có dữ liệu thì chưa biết gì: từ 0 tới 1.
        return 0.0, 1.0
    d, t = _wilson(k, n, z)
    return round(d, 3), round(t, 3)


def bao_cao(cu, moi, z=1.96):
    n = len(cu)
    if n < 2 or n != len(moi):
        raise ValueError("cần hai list cùng độ dài, ít nhất 2 câu")
    hieu = [m - c for c, m in zip(cu, moi)]  #: Hiệu từng câu: 1 là mới sửa được, −1 là mới làm hỏng, 0 là như nhau.
    d, bk = sum(hieu) / n, z * statistics.stdev(hieu) / math.sqrt(n)  #: Trung bình của hiệu và khoảng của nó. So theo cặp nằm ở đây.
    return {"cu": (round(sum(cu) / n, 3), *wilson(sum(cu), n, z)), "moi": (round(sum(moi) / n, 3), *wilson(sum(moi), n, z)),
            "chenh": (round(d, 3), round(d - bk, 3), round(d + bk, 3)),
            "ket_luan": "mới tốt hơn" if d - bk > 0 else "mới tệ hơn" if d + bk < 0 else "chưa phân biệt được"}  #: Chỉ kết luận khi cả khoảng nằm về một phía của số 0.
