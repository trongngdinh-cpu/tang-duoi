def so_nguoi(gpu, model, L, hk, dk, T, byte=2):
    return max(0, int((0.9 * gpu - model) * 1e9 / (2 * L * hk * dk * T * byte)))  #: Mỗi người dùng cần chỗ cho K và V, ở mọi lớp, mọi token. Chừa lại 10% để máy khỏi tràn.
