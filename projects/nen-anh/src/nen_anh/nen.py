"""File nén: 'SVD1' | cao, rộng, k (uint16) | trung bình (float32) | S (float32) | U rồi V, mỗi cột 8 bit kèm một hệ số."""
import struct

import numpy as np

from .svd import svd


def chon_k(S: np.ndarray, giu: float) -> int:
    """Số bộ ít nhất để giữ được phần `giu` năng lượng (tổng bình phương)."""
    nl = np.cumsum(S ** 2)
    if nl[-1] == 0:
        return 1
    return int(np.searchsorted(nl, giu * nl[-1] * (1 - 1e-12)) + 1)


def _tam_bit(M: np.ndarray) -> bytes:
    s = np.maximum(np.abs(M).max(0), 1e-12) / 127
    return s.astype("<f4").tobytes() + np.rint(M / s).astype(np.int8).tobytes()


def nen(a: np.ndarray, k: int) -> bytes:
    tb = float(a.mean())
    U, S, Vt = svd(a - tb, k)
    k = len(S)
    return b"SVD1" + struct.pack("<HHHf", *a.shape, k, tb) + S.astype("<f4").tobytes() + _tam_bit(U) + _tam_bit(Vt.T)


def giai(b: bytes) -> np.ndarray:
    if b[:4] != b"SVD1":
        raise ValueError("không phải file SVD1")
    cao, rong, k, tb = struct.unpack_from("<HHHf", b, 4)
    if len(b) != 14 + 4 * k + sum(4 * k + n * k for n in (cao, rong)):
        raise ValueError("file bị cắt")
    i, M = 14 + 4 * k, []
    S = np.frombuffer(b, "<f4", k, 14)
    for n in (cao, rong):
        s = np.frombuffer(b, "<f4", k, i)
        M.append(np.frombuffer(b, np.int8, n * k, i + 4 * k).reshape(n, k) * s)
        i += 4 * k + n * k
    return np.clip(np.rint(M[0] * S @ M[1].T + tb), 0, 255).astype(np.uint8)


def psnr(a: np.ndarray, b: np.ndarray) -> float:
    mse = np.mean((a.astype(float) - b) ** 2)
    return float("inf") if mse == 0 else float(10 * np.log10(255 ** 2 / mse))
