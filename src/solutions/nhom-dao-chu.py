def nhom(tu):
    nhom_theo = {}
    for t in tu:
        key = "".join(sorted(t))
        if key not in nhom_theo:
            nhom_theo[key] = []
        nhom_theo[key].append(t)
    return list(nhom_theo.values())
