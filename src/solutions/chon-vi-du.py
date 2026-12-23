import re

def chon(hoi, kho, k, da_dang=0.5):
    tu = lambda s: set(re.findall(r"\w+", s.lower()))
    giong = lambda a, b: len(a & b) / len(a | b) if a | b else 0.0
    T = [tu(x) for x, _ in kho]
    g = [giong(tu(hoi), t) for t in T]
    lay = []
    for _ in range(min(k, len(kho))):
        diem = lambda i: (1 - da_dang) * g[i] - da_dang * max((giong(T[i], T[j]) for j in lay), default=0)  #: Điểm cao khi giống câu hỏi, và **không** giống các ví dụ đã chọn. Năm ví dụ y hệt nhau thì cũng chỉ bằng một.
        lay.append(max((i for i in range(len(kho)) if i not in lay), key=lambda i: (diem(i), -i)))
    return [kho[i] for i in sorted(lay, key=lambda i: (g[i], i))]  #: Ví dụ giống nhất đặt sau cùng, sát với câu hỏi.
