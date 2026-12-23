def xac_suat(dem, truoc, V, d=0.75):
    p = [1 / V] * V  #: Bắt đầu từ chỗ không biết gì: mọi từ như nhau.
    for m in range(min(len(dem), len(truoc) + 1)):
        c = dem[m].get(tuple(truoc[len(truoc) - m:]))
        if c:
            tong = sum(c.values())
            du = d * len(c) / tong
            p = [max(c.get(w, 0) - d, 0) / tong + du * p[w] for w in range(V)]  #: Bớt mỗi số đếm một chút, lấy phần bớt được chia theo ngữ cảnh ngắn hơn. Nhờ vậy từ chưa gặp vẫn có xác suất.
    return p
