def k_nho(ds, k):
    a = list(ds)
    for i in range(k):
        nho = i
        for j in range(i + 1, len(a)):
            if a[j] < a[nho]:
                nho = j
        a[i], a[nho] = a[nho], a[i]
    return a[:k]
