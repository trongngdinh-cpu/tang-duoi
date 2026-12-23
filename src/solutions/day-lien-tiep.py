def dai_nhat(ds):
    co, tot = set(ds), 0
    for x in co:
        if x - 1 not in co:  #: Chỉ bắt đầu đếm từ số **không có** số đứng ngay trước nó, tức là đầu của một dãy.
            k = 1
            while x + k in co:  #: Nhờ dòng trên, mỗi số chỉ bị vòng `while` đi qua một lần. Trông như hai vòng lồng nhau mà vẫn là O(n).
                k += 1
            tot = max(tot, k)
    return tot
