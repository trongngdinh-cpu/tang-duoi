import re

def soi(log, nguong=5):
    dem = {}
    for yc, sql, ms in log:
        s = re.sub(r"'[^']*'", "?", sql)  #: Thay mọi giá trị bằng `?`, để hai câu chỉ khác con số được coi là cùng một câu.
        s = re.sub(r"\b\d+(\.\d+)?\b", "?", s)
        s = " ".join(s.split())
        s = re.sub(r"\bIN \(\?(?: ?, ?\?)*\)", "IN (?)", s, flags=re.I)
        o = dem.setdefault((s, yc), [0, 0])  #: Đếm theo từng yêu cầu: cùng một câu chạy 50 lần trong **một** lần tải trang là dấu hiệu của N+1.
        o[0] += 1
        o[1] += ms
    ra = {}
    for (s, _), (n, ms) in dem.items():
        if n >= nguong:
            a = ra.setdefault(s, [0, 0, 0])
            a[0] += 1
            a[1] = max(a[1], n)
            a[2] += ms
    return sorted(((s, *a) for s, a in ra.items()), key=lambda t: (-t[3], t[0]))  #: Xếp theo tổng thời gian, chỗ tốn nhất lên đầu.
