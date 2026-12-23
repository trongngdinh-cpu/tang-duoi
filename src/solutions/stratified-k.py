from collections import Counter

def chia_deu_lop(y, k):
    phan, dem = [[] for _ in range(k)], Counter()
    for i, c in enumerate(y):
        phan[dem[c] % k].append(i)  #: Chia bài lần lượt cho k phần, nhưng đếm riêng từng lớp. Nhờ vậy phần nào cũng có tỉ lệ lớp như nhau.
        dem[c] += 1
    return phan
