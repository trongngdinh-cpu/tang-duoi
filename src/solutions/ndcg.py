import math

def ndcg(ds, lien_quan, k):
    dcg = lambda r: sum((2 ** x - 1) / math.log2(i) for i, x in enumerate(r, 2))  #: Càng xuống dưới thì điểm càng bị chia nhiều. `2 ** x - 1` làm bài rất liên quan đáng giá hơn hẳn bài hơi liên quan.
    tot = dcg(sorted(lien_quan.values(), reverse=True)[:k])
    return round(dcg([lien_quan.get(d, 0) for d in ds[:k]]) / tot, 4) if tot else 0.0  #: Chia cho điểm của cách xếp hoàn hảo, nên kết quả luôn nằm giữa 0 và 1.
