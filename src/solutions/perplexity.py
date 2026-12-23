from math import exp, log

def perplexity(p):
    if min(p) <= 0:  #: Gặp một thứ bị cho xác suất 0 thì cả bài hỏng.
        return float("inf")
    return round(exp(-sum(map(log, p)) / len(p)), 4)  #: Trung bình log rồi mới `exp`. Đọc là: model phân vân giữa bao nhiêu từ ngang nhau ở mỗi bước.
