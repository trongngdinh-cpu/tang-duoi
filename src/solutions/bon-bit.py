import numpy as np

def goi(Q):
    u = (Q + 8).astype(np.uint8)  #: Dời từ khoảng -8..7 sang 0..15 để vừa nửa byte.
    if len(u) % 2:
        u = np.append(u, np.uint8(0))
    return (u[::2] | (u[1::2] << 4)).tobytes()  #: Số thứ hai đẩy sang trái 4 bit rồi ghép vào.

def mo(b, n):
    a = np.frombuffer(b, np.uint8)
    return np.stack([a & 15, a >> 4], axis=1).ravel()[:n].astype(np.int8) - np.int8(8)  #: `& 15` lấy nửa dưới, `>> 4` lấy nửa trên.
