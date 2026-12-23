import math
from collections import defaultdict

def mo_phong(khoa, ttl, xe, giay, rng):
    xo = defaultdict(list)
    for k in range(khoa):
        xo[ttl + rng.randint(0, xe)].append(k)  #: Cộng thêm một khoảng ngẫu nhiên, để các khóa tạo cùng lúc không hết hạn cùng lúc.
    dinh = tong = 0
    for t in range(1, giay + 1):
        ds = sorted(xo.pop(t, []))
        dinh, tong = max(dinh, len(ds)), tong + len(ds)  #: Con số đáng sợ là đỉnh: bao nhiêu khóa hết hạn trong cùng một giây.
        for k in ds:
            xo[t + ttl + rng.randint(0, xe)].append(k)
    return dinh, tong


def nap_som(con_lai, lau, beta, u):
    return -lau * beta * math.log(u) >= con_lai  #: Càng gần hết hạn thì càng dễ làm mới sớm. Mỗi người tung xúc xắc riêng nên thường chỉ có một người đi làm mới.
