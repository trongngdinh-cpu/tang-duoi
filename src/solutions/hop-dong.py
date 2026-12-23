def kiem(mau, that, duong="$"):
    ten = lambda x: type(x).__name__
    if mau is ...:
        return []
    if isinstance(mau, tuple):
        return [] if any(not kiem(m, that, duong) for m in mau) else [f"{duong}: không hợp mẫu nào"]
    if isinstance(mau, dict):
        if not isinstance(that, dict):
            return [f"{duong}: cần dict, có {ten(that)}"]
        ra = []
        for k, m in mau.items():
            t = k.removesuffix("?")
            if t in that:
                ra += kiem(m, that[t], f"{duong}.{t}")
            elif t == k:
                ra.append(f"{duong}.{t}: thiếu")
        return ra
    if isinstance(mau, list):
        if not isinstance(that, list):
            return [f"{duong}: cần list, có {ten(that)}"]
        return [l for i, x in enumerate(that) for l in kiem(mau[0], x, f"{duong}[{i}]")]
    if type(that) is mau or (mau is float and type(that) is int):
        return []
    return [f"{duong}: cần {mau.__name__}, có {ten(that)}"]
