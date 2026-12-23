def so_nguoi(gpu, model, L, hk, dk, T, byte=2):
    return max(0, int((0.9 * gpu - model) * 1e9 / (2 * L * hk * dk * T * byte)))
