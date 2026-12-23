import hashlib
from fnmatch import fnmatch

def build(lenh, file, kho, bo_qua=()):
    bam = lambda s: hashlib.sha256(s.encode()).hexdigest()
    file = {p: c for p, c in file.items() if not any(fnmatch(p, m) for m in bo_qua)}  #: Bỏ các file nằm trong `.dockerignore` trước khi tính gì.
    khoa, ra = "", []  #: Khóa của lớp trước, và danh sách lớp nào dùng lại được.
    for l in lenh:
        phan = l.split()
        them = ""
        if phan[0].upper() == "COPY" and not phan[1].startswith("--from="):  #: Chỉ `COPY` từ máy mình mới phụ thuộc vào nội dung file. `COPY --from=` lấy từ chặng trước.
            nguon = phan[1]
            ds = sorted(p for p in file if nguon == "." or p == nguon or (nguon.endswith("/") and p.startswith(nguon)))  #: Những file nằm trong nguồn được chép, xếp theo tên cho ổn định.
            if not ds:
                raise FileNotFoundError(nguon)
            them = ";".join(f"{p}:{bam(file[p])}" for p in ds)  #: Dấu vân tay của mọi file được chép vào.
        khoa = bam("\n".join((khoa, l, them)))  #: Khóa mới gồm **khóa lớp trước**, chữ của lệnh, và nội dung file. Vì vậy một lớp đổi là mọi lớp sau đổi theo.
        ra.append(khoa in kho)  #: Có trong kho rồi thì dùng lại.
        kho.add(khoa)
    return ra, khoa
