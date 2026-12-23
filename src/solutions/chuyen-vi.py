def chuyen_vi(m):
    if not m:  #: Ma trận rỗng thì `m[0]` sẽ báo lỗi, nên trả về sớm.
        return []
    return [[hang[j] for hang in m] for j in range(len(m[0]))]  #: Vòng ngoài đi qua số cột, vòng trong nhặt phần tử thứ `j` của từng hàng. Cột của ma trận cũ thành hàng của ma trận mới.
