"""SVD bằng lặp lũy thừa theo khối. Không dùng np.linalg."""
import numpy as np


def truc_giao(A: np.ndarray) -> np.ndarray:
    """Gram-Schmidt trừ hai lần cho chắc. Cột nào gần như phụ thuộc các cột trước thì thành cột 0."""
    Q = np.zeros_like(A)
    for j in range(A.shape[1]):
        v = A[:, j].copy()
        dai = np.sqrt(v @ v)
        for _ in range(2):
            v -= Q[:, :j] @ (Q[:, :j].T @ v)
        n = np.sqrt(v @ v)
        if n > 1e-10 * max(dai, 1e-300):
            Q[:, j] = v / n
    return Q


def svd(A: np.ndarray, k: int, vong: int = 60, hat: int = 0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """k bộ số kỳ dị lớn nhất: A gần bằng U @ diag(S) @ Vt."""
    A = np.asarray(A, float)
    k = min(k, *A.shape)
    du = min(k + 8, *A.shape)  # mang thêm vài cột cho mau hội tụ
    V = truc_giao(np.random.default_rng(hat).normal(size=(A.shape[1], du)))
    for _ in range(vong):
        U = truc_giao(A @ V)
        V = truc_giao(A.T @ U)
    B = A @ V
    S = np.sqrt((B * B).sum(0))
    # trong nhóm số kỳ dị sát nhau, lặp lũy thừa trộn các cột: quay lại cho vuông góc bằng Jacobi
    for _ in range(30):
        lech = 0.0
        for p in range(du):
            for q in range(p + 1, du):
                a, b, c = B[:, p] @ B[:, p], B[:, q] @ B[:, q], B[:, p] @ B[:, q]
                if abs(c) <= 1e-13 * np.sqrt(a * b) or c == 0:
                    continue
                lech = max(lech, abs(c) / np.sqrt(a * b))
                z = (b - a) / (2 * c)
                t = np.copysign(1, z) / (abs(z) + np.sqrt(1 + z * z)) if z else 1.0
                co = 1 / np.sqrt(1 + t * t)
                xoay = np.array([[co, t * co], [-t * co, co]])
                B[:, [p, q]] = B[:, [p, q]] @ xoay
                V[:, [p, q]] = V[:, [p, q]] @ xoay
        if lech < 1e-12:
            break
    S = np.sqrt((B * B).sum(0))
    thu_tu = np.argsort(-S, kind="stable")[:k]
    S, V, B = S[thu_tu], V[:, thu_tu], B[:, thu_tu]
    U = np.divide(B, S, out=np.zeros_like(B), where=S > 1e-12 * max(S[0], 1e-300))
    return U, S, V.T
