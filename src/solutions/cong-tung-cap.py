def giam(a, phep):
    nhip = 0
    while len(a) > 1:
        a = [phep(a[i], a[i + 1]) if i + 1 < len(a) else a[i] for i in range(0, len(a), 2)]  #: Mỗi nhịp, mọi cặp được cộng **cùng lúc**, số phần tử còn một nửa. Phần tử lẻ ở cuối chờ sang nhịp sau.
        nhip += 1
    return a[0], nhip  #: Một tỉ số cũng chỉ cần khoảng 30 nhịp, nếu có đủ nhân để làm các cặp cùng lúc.
