import re

def soi(chu):
    lenh, noi, dau = [], "", None
    for i, d in enumerate(chu.splitlines(), 1):
        t = d.strip()
        if not t or t.startswith("#"):
            continue
        dau = dau or i
        if t.endswith("\\"):  #: Dấu `\` ở cuối dòng nối với dòng dưới, phải ghép lại thành một lệnh.
            noi += t[:-1] + " "
            continue
        ten, _, sau = (noi + t).strip().partition(" ")
        lenh.append((dau, ten.upper(), sau.strip()))
        noi, dau = "", None
    loi, chang, ten_chang = [], [], set()
    for d, l, sau in lenh:
        phan = sau.split()
        if l == "FROM":
            anh = next(p for p in phan if not p.startswith("--"))
            the = anh.rsplit("/", 1)[-1].partition(":")[2]
            if "@sha256:" not in anh and anh != "scratch" and anh not in ten_chang and the in ("", "latest"):  #: Không ghi phiên bản thì hôm nay build khác hôm qua.
                loi.append((d, 0, "ban-chung"))
            if len(phan) > 2 and phan[-2].upper() == "AS":
                ten_chang.add(phan[-1])
            chang.append([])
            chang[-1].append((d, l, sau))
            continue
        if chang:
            chang[-1].append((d, l, sau))
        if l in ("ENV", "ARG"):
            cap = [p.partition("=") for p in phan] if "=" in sau else [(phan[0], " ", " ".join(phan[1:]))]
            if any(re.search("KEY|SECRET|TOKEN|PASSWORD", k, re.I) and v for k, _, v in cap):
                loi.append((d, 1, "lo-bi-mat"))
        if l in ("COPY", "ADD") and any(p.rsplit("/", 1)[-1] == ".env" for p in phan[:-1]):
            loi.append((d, 1, "lo-bi-mat"))
        if l == "RUN" and "pip install" in sau and "--no-cache-dir" not in sau:
            loi.append((d, 3, "pip-cache"))
    for c in chang:
        cai = [i for i, (_, l, s) in enumerate(c) if l == "RUN" and re.search(r"pip install|npm install|npm ci", s)]
        for i, (d, l, s) in enumerate(c):
            if l in ("COPY", "ADD") and s.split()[0] == "." and any(j > i for j in cai):  #: Chép hết code rồi mới cài thư viện: sửa một dòng code là phải cài lại từ đầu.
                loi.append((d, 2, "chep-som"))
    if chang:
        nguoi = [s for _, l, s in chang[-1] if l == "USER"]
        if not nguoi or nguoi[-1].split(":")[0] in ("root", "0"):  #: Không đổi người dùng thì chương trình chạy bằng quyền root.
            loi.append((chang[-1][0][0], 4, "root"))
    return [(d, m) for d, _, m in sorted(loi)]
