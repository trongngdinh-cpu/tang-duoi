from collections import Counter

def chia_deu_lop(y, k):
    phan, dem = [[] for _ in range(k)], Counter()
    for i, c in enumerate(y):
        phan[dem[c] % k].append(i)
        dem[c] += 1
    return phan
