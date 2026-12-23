from bisect import bisect_left

def dai_nhat(ds):
    cuoi = []  #: `cuoi[i]` là số nhỏ nhất có thể đứng cuối một dãy tăng dài i + 1.
    for x in ds:
        i = bisect_left(cuoi, x)
        if i == len(cuoi):
            cuoi.append(x)
        else:
            cuoi[i] = x  #: Thay bằng số nhỏ hơn không làm dãy dài thêm, nhưng để lại chỗ cho các số sau. List này luôn tăng nên tìm chỗ được bằng Binary Search.
    return len(cuoi)
