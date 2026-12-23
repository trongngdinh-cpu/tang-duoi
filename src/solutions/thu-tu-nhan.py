from functools import lru_cache

def it_nhat(d):
    @lru_cache(None)  #: Nhớ lại kết quả của từng đoạn, vì cùng một đoạn được hỏi rất nhiều lần.
    def f(i, j):
        if i == j:
            return 0
        return min(f(i, k) + f(k + 1, j) + d[i] * d[k + 1] * d[j + 1] for k in range(i, j))  #: Thử mọi chỗ cho phép nhân **cuối cùng**: bên trái, bên phải, cộng tiền nhân hai kết quả lại.
    return f(0, len(d) - 2)
