def tron(a, m, b):
    i, j = m - 1, len(b) - 1
    for k in range(m + len(b) - 1, -1, -1):  #: Điền từ **cuối** về đầu, vì chỗ trống nằm ở cuối. Điền từ đầu thì đè mất số chưa xem của `a`.
        if j < 0:  #: `b` hết thì dừng, phần còn lại của `a` đã nằm đúng chỗ.
            break
        if i >= 0 and a[i] > b[j]:
            a[k] = a[i]
            i -= 1
        else:
            a[k] = b[j]
            j -= 1
    return a
