from collections import Counter

def co_so(y):
    nhan, dem = Counter(y).most_common(1)[0]
    return nhan, dem / len(y)
