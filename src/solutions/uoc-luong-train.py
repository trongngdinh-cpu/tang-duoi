def uoc(N, D, so_gpu, flops, hieu_suat):
    c = 6 * N * D  #: Cách tính nhẩm quen thuộc: 6 phép tính cho mỗi tham số, mỗi token.
    return c, round(c / (so_gpu * flops * hieu_suat) / 86400, 1)  #: Chia cho sức máy và cho hiệu suất thật, vì không GPU nào chạy hết công suất.
