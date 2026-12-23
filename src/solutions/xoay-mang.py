def xoay(ds, k):
    def dao(i, j):
        while i < j:
            ds[i], ds[j] = ds[j], ds[i]
            i, j = i + 1, j - 1

    n = len(ds)
    if n:
        k %= n  #: Xoay đủ một vòng là về chỗ cũ, chỉ cần phần dư.
        dao(0, n - 1)  #: Lật cả dãy: phần cuối đã nằm ở đầu, chỉ là bị ngược.
        dao(0, k - 1)  #: Lật lại từng phần cho xuôi. Ba lần lật là xong, không cần thêm mảng nào.
        dao(k, n - 1)
    return ds
