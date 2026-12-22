def phang(cay, dau=""):
    ra = {}
    for k, v in cay.items():
        ra |= phang(v, f"{dau}{k}.") if isinstance(v, dict) else {dau + k: v}
    return ra

def nap(mo_hinh, file):
    m = phang(mo_hinh)
    if file and all(k.startswith("module.") for k in file) and not all(k.startswith("module.") for k in m):
        file = {k.removeprefix("module."): v for k, v in file.items()}
    return sorted(m.keys() - file.keys()), sorted(file.keys() - m.keys()), sorted(k for k in m.keys() & file.keys() if m[k] != file[k])
