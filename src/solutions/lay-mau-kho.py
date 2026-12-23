import random

def boc(dong, k, hat):
    r, giu = random.Random(hat), []
    for i, x in enumerate(dong):
        if i < k:
            giu.append(x)  #: k món đầu tiên giữ hết.
        else:
            j = r.randrange(i + 1)  #: Món thứ i + 1 được giữ với xác suất k/(i + 1).
            if j < k:
                giu[j] = x  #: Nó thay một món cũ được chọn ngẫu nhiên. Cuối cùng mọi món có cơ hội như nhau, dù không biết trước dòng dài bao nhiêu.
    return giu
