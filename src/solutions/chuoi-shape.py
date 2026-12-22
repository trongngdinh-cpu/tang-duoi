def di_theo(ds):
    for i in range(len(ds) - 1):
        if ds[i][1] != ds[i + 1][0]:
            return i
    return ds[0][0], ds[-1][1]
