def du_phong(khoi, bat=(Exception,), kiem=None):
    def goi(x):
        nhat_ky, cuoi = [], None
        for f in khoi:
            try:
                kq = f(x)
            except tuple(bat) as e:  #: Chỉ bắt các loại lỗi đã khai báo. Lỗi do viết sai code thì phải để nổ ra.
                cuoi = e
                nhat_ky.append(f"{f.__name__}: {type(e).__name__}")
                continue
            if kiem is None or kiem(kq):  #: Không lỗi nhưng kết quả không đạt cũng tính là hỏng.
                return kq
            nhat_ky.append(f"{f.__name__}: không đạt")
        raise RuntimeError("; ".join(nhat_ky)) from cuoi  #: Hết đường thì báo đủ cả danh sách đã thử những gì.
    return goi
