def uoc(N, D, so_gpu, flops, hieu_suat):
    c = 6 * N * D
    return c, round(c / (so_gpu * flops * hieu_suat) / 86400, 1)
