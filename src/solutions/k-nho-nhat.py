def k_nho(ds, k):
    a = list(ds)
    for i in range(k):  #: Chỉ chạy k lượt, không xếp cả dãy. K nhỏ thì rẻ hơn xếp hết.
        nho = i
        for j in range(i + 1, len(a)):  #: Mỗi lượt tìm số nhỏ nhất trong phần còn lại, đưa về đúng chỗ.
            if a[j] < a[nho]:
                nho = j
        a[i], a[nho] = a[nho], a[i]
    return a[:k]
