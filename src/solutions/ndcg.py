import math

def ndcg(ds, lien_quan, k):
    dcg = lambda r: sum((2 ** x - 1) / math.log2(i) for i, x in enumerate(r, 2))
    tot = dcg(sorted(lien_quan.values(), reverse=True)[:k])
    return round(dcg([lien_quan.get(d, 0) for d in ds[:k]]) / tot, 4) if tot else 0.0
