import math

def vach(lo, hi, toi_da):
    mu = math.floor(math.log10((hi - lo) / toi_da)) - 1  #: Bắt đầu từ một khoảng cách chắc chắn quá nhỏ, rồi tăng dần.
    while True:
        for m in (1, 2, 5):
            buoc = m * 10.0 ** mu
            dau = math.ceil(lo / buoc - 1e-9)  #: Vạch thứ mấy là vạch đầu tiên không nằm trước `lo`. Trừ `1e-9` để `0.6 / 0.2` không bị lệch.
            cuoi = math.floor(hi / buoc + 1e-9)
            if cuoi - dau + 1 <= toi_da:
                return [round(i * buoc, max(0, -mu)) for i in range(dau, cuoi + 1)]  #: Nhân số thứ tự với khoảng cách, đừng cộng dồn, vì cộng dồn làm sai số tích lại. Làm tròn để ra 0.6 chứ không phải 0.6000000000000001.
        mu += 1
