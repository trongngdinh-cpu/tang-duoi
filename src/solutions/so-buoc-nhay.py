def it_nhat(ds):
    buoc = het = xa = 0
    for i in range(len(ds) - 1):
        xa = max(xa, i + ds[i])
        if i == het:
            buoc += 1
            het = xa
    return buoc
