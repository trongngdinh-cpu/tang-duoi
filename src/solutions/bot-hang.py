import numpy as np

def nen(A, giu):
    U, s, Vt = np.linalg.svd(np.asarray(A, dtype=float), full_matrices=False)  #: SVD tách ma trận thành các lớp, xếp từ quan trọng nhất tới ít quan trọng nhất.
    tong = (s ** 2).sum()
    k = 1 if tong == 0 else min(len(s), int(np.searchsorted(np.cumsum(s ** 2) / tong, giu - 1e-12)) + 1)  #: Cộng dồn phần thông tin, lấy tới khi đủ tỉ lệ cần giữ. Trừ `1e-12` để sai số làm tròn không khiến ta lấy thừa một lớp.
    return U[:, :k] * s[:k], Vt[:k]  #: Hai ma trận nhỏ thay cho một ma trận lớn. LoRA dựa trên đúng ý này.
