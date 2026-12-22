def dem_truot(doc, dong, cho):
    cache, truot = {}, 0
    for a in doc:
        d = a // dong
        if d in cache:
            del cache[d]
        else:
            truot += 1
            if len(cache) == cho:
                del cache[next(iter(cache))]
        cache[d] = True
    return truot
