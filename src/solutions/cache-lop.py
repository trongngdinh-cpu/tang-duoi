import hashlib
from fnmatch import fnmatch

def build(lenh, file, kho, bo_qua=()):
    bam = lambda s: hashlib.sha256(s.encode()).hexdigest()
    file = {p: c for p, c in file.items() if not any(fnmatch(p, m) for m in bo_qua)}
    khoa, ra = "", []
    for l in lenh:
        phan = l.split()
        them = ""
        if phan[0].upper() == "COPY" and not phan[1].startswith("--from="):
            nguon = phan[1]
            ds = sorted(p for p in file if nguon == "." or p == nguon or (nguon.endswith("/") and p.startswith(nguon)))
            if not ds:
                raise FileNotFoundError(nguon)
            them = ";".join(f"{p}:{bam(file[p])}" for p in ds)
        khoa = bam("\n".join((khoa, l, them)))
        ra.append(khoa in kho)
        kho.add(khoa)
    return ra, khoa
