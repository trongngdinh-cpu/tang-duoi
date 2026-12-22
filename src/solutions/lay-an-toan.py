def lay(ds, i, mac_dinh=None):
    try:
        return ds[i]
    except (IndexError, KeyError):
        return mac_dinh
