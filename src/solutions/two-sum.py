def two_sum(a, x):
    da_qua = {}
    for j, so in enumerate(a):
        can = x - so
        if can in da_qua:
            return da_qua[can], j
        da_qua[so] = j
    return None
