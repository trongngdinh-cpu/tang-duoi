"""Tính vector từ từ chính các bài học của web này, rồi xuất 3 chiều cho minh họa không gian embedding.

    python scripts/khong_gian_tu.py
Cách làm đúng như bài Word embedding: đếm từ đứng gần nhau, PPMI, SVD. Từ ghép hay đi với nhau thì gộp thành một từ.
"""
import json
import re
from collections import Counter
from pathlib import Path

import numpy as np

GOC = Path(__file__).parent.parent
CUA_SO, CHIEU = 5, 64
# Các từ được vẽ, xếp theo nhóm để tô màu. Vector thì tính cho mọi từ xuất hiện đủ nhiều.
NHOM = {
    "Python": "list dict tuple set string hàm class module file biến",
    "Dữ liệu và thuật toán": "stack queue heap cây đồ_thị mảng nút cạnh bfs dfs",
    "Toán": "vector ma_trận gradient đạo_hàm xác_suất phương_sai trung_bình tổng",
    "Học máy": "model train val test loss neuron relu softmax dữ_liệu learning_rate",
    "Hệ thống": "server http api database cache bộ_nhớ ram cpu gpu tiến_trình",
    "LLM và agent": "llm prompt token attention embedding agent công_cụ context trích_dẫn giám_khảo",
}


def cau() -> list[list[str]]:
    ra = []
    for f in sorted((GOC / "src/content/bai").glob("*.md")):
        t = f.read_text(encoding="utf8").split("---\n", 2)[-1].lower()
        t = re.sub(r"\$\$.*?\$\$|\$[^$\n]*\$", " ", t, flags=re.S)
        for dong in re.split(r"[.?!:\n]", t):
            tu = re.findall(r"[a-zà-ỹđ]+", dong)
            if len(tu) > 2:
                ra.append(tu)
    return ra


def gop(cs: list[list[str]], it_nhat=12, nguong=6.0) -> list[list[str]]:
    """Hai từ đi liền nhau nhiều hơn hẳn mức tình cờ thì gộp: 'ma trận' thành 'ma_trận'."""
    don, doi = Counter(t for c in cs for t in c), Counter(p for c in cs for p in zip(c, c[1:]))
    n = sum(don.values())
    tot = {p for p, k in doi.items() if k >= it_nhat and np.log2(k * n / don[p[0]] / don[p[1]]) > nguong}
    ra = []
    for c in cs:
        moi, i = [], 0
        while i < len(c):
            hai = i + 1 < len(c) and (c[i], c[i + 1]) in tot
            moi.append("_".join(c[i:i + 2]) if hai else c[i])
            i += 1 + hai
        ra.append(moi)
    return ra


def main() -> None:
    cs = gop(cau())
    dem = Counter(t for c in cs for t in c)
    tu = [t for t, k in dem.most_common() if k >= 12]
    so = {t: i for i, t in enumerate(tu)}
    M = np.zeros((len(tu), len(tu)))
    for c in cs:
        ids = [so.get(t) for t in c]
        for i, a in enumerate(ids):
            for j in range(max(0, i - CUA_SO), min(len(ids), i + CUA_SO + 1)):
                if a is not None and j != i and ids[j] is not None:
                    M[a, ids[j]] += 1 / abs(i - j)
    tong = M.sum()
    nen = M.sum(0) ** 0.75
    P = np.maximum(np.log(np.maximum(M * nen.sum(), 1e-12) / np.maximum(M.sum(1, keepdims=True) * nen, 1e-12)), 0)
    U, S, _ = np.linalg.svd(P, full_matrices=False)
    E = U[:, :CHIEU] * S[:CHIEU] ** 0.5
    E /= np.linalg.norm(E, axis=1, keepdims=True)
    ve = [(t, k) for k, (_, ds) in enumerate(NHOM.items()) for t in ds.split()]
    print("thiếu:", [t for t, _ in ve if t not in so])
    ve = [(t, k) for t, k in ve if t in so]
    V = E[[so[t] for t, _ in ve]]
    C = V - V.mean(0)
    _, s, Vt = np.linalg.svd(C, full_matrices=False)
    X = C @ Vt[:3].T
    X /= np.abs(X).max()
    print(f"{len(cs)} câu, {sum(dem.values())} từ, bảng {len(tu)} từ, 3 chiều giữ {np.sum(s[:3] ** 2) / np.sum(s ** 2):.0%} phương sai của nhóm được vẽ")
    # hàng xóm tìm trong CẢ bảng từ, bằng đủ 64 chiều
    bo = {t for t, k in dem.items() if k > 900}
    diem = []
    for (t, k), x, v in zip(ve, X, V):
        c = E @ v
        gan = [(tu[i], round(float(c[i]), 2)) for i in np.argsort(-c) if tu[i] != t and tu[i] not in bo and len(tu[i]) > 1][:6]
        diem.append({"tu": t.replace("_", " "), "nhom": k, "x": [round(float(a), 3) for a in x], "gan": [[a.replace("_", " "), b] for a, b in gan]})
        print(f"{t:14}", ", ".join(f"{a} {b}" for a, b in gan))
    cos = np.round(V @ V.T, 2)
    (GOC / "src/data/khong-gian-tu.json").write_text(json.dumps({"nhom": list(NHOM), "cau": len(cs), "tu": len(tu), "giu": round(float(np.sum(s[:3] ** 2) / np.sum(s ** 2)), 2), "diem": diem, "cos": cos.tolist()}, ensure_ascii=False, separators=(",", ":")), encoding="utf8")


main()
