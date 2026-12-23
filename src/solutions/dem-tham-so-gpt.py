def gpt(V, T, d, L):
    mlp = L * (8 * d * d + 5 * d)
    tong = V * d + T * d + L * (4 * d * d + 4 * d + 4 * d) + mlp + 2 * d
    return tong, round(100 * mlp / tong, 1)
