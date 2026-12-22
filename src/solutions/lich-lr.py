import math

def lr_tai(t, tong, dinh, am):
    if t >= tong:
        return 0.0
    if t < am:
        return dinh * (t + 1) / am
    return dinh * 0.5 * (1 + math.cos(math.pi * (t - am) / (tong - am)))
