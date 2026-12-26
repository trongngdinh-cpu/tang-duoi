from functools import lru_cache

DAY = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]

def cac_nuoc(b):
    quan = "X" if b.count("X") == b.count("O") else "O"  #: X đi trước, nên hai bên bằng quân nghĩa là tới lượt X.
    return quan, [(i, b[:i] + quan + b[i + 1:]) for i in range(9) if b[i] == "."]

@lru_cache(None)  #: Nhiều thứ tự đi dẫn tới cùng một bàn cờ. Ghi lại thì chỉ phải tính vài nghìn thế.
def diem(b):
    for x, y, z in DAY:
        if b[x] != "." and b[x] == b[y] == b[z]:
            return 1 if b[x] == "X" else -1
    if "." not in b:
        return 0
    quan, ds = cac_nuoc(b)
    return (max if quan == "X" else min)(diem(m) for _, m in ds)

def nuoc_di(ban):
    quan, ds = cac_nuoc(ban)
    return (max if quan == "X" else min)(ds, key=lambda t: diem(t[1]))[0]  #: Hàm `diem` chỉ cho biết điểm. Ở gốc phải nhớ thêm **ô nào** đem lại điểm đó.
